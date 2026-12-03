"""La tabella del motore su Postgres (fermata 5 del 19e, docs/piano-fermata-5.md).

Copia tutte le righe del Chroma (id, testo pulito, metadati, vettore) con i
contesti validi del file dei contesti nella tabella TABELLA_MOTORE
(chunk_motore), letta dall'app di prova con ArchivioPostgres. La tabella
chunk della demo non si scrive mai: ogni nome di tabella passa da
tabella_sicura (src/motore.py), che rifiuta "chunk".

Comandi (uno per volta):
  --stato        sola lettura. Chroma (da una copia): righe, righe con sha256,
                 contesti validi. Postgres: righe di chunk, se chunk_motore
                 esiste e quante righe ha, protezione per righe (row level
                 security) su chunk e chunk_motore, e se la connessione è
                 proprietaria delle tabelle o la scavalca (senza nomi).
  --copia-chunk  sola lettura di chunk; scrive una copia di sicurezza in
                 ..\\dati-grezzi\\backup\\<data>\\ (chunk.jsonl, chunk_vettori.npy,
                 impronte.txt). Non sovrascrive una copia dello stesso giorno.
  --scrivi       crea chunk_motore e la riempie in una transazione sola. Dice
                 prima quante righe scriverà e chiede di scrivere il nome
                 della tabella per confermare; se la tabella esiste già, si
                 ferma. Non accende la protezione per righe (piano della
                 fermata 5, sezione 0, punto 11: passo da decidere al 5.2).
  --controlla    sola lettura: Chroma contro chunk_motore con
                 Frammenti.differenze (id, testi, metadati, vettori bit per
                 bit, contesti). Esce con 1 alla prima differenza.
  --togli        dice quante righe ha chunk_motore, chiede la conferma con il
                 nome e toglie la tabella. Agisce solo su chunk_motore.

Il Chroma si legge sempre da una copia in una cartella temporanea, mai
quello vero. DATABASE_URL lo legge solo connetti_postgres (src/motore.py):
non si stampa e non entra nei messaggi; un errore di Postgres mostra solo
il suo tipo.

Uso, dalla cartella del progetto:
  python -m scripts.ingestione.archivio_postgres --stato
"""

import argparse
import hashlib
import json
import shutil
import sys
import tempfile
from collections.abc import Callable
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np

from src import motore as mt
from src.config import CHROMA_DIR, DATI_GREZZI_DIR, TABELLA_MOTORE

# Copie di sicurezza di chunk, fuori dal repository
BACKUP_DIR = DATI_GREZZI_DIR / "backup"


class Fermata(Exception):
    """Il comando si ferma senza scrivere: il messaggio dice perché."""


# --- Chroma ---


def frammenti_dal_chroma(
    cartella: Path = CHROMA_DIR, file_contesti: Path | None = None
) -> mt.Frammenti:
    """I frammenti con i contesti validi, da una copia del Chroma.

    La copia sta in una cartella temporanea: il Chroma vero non si apre.
    """
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        copia = Path(tmp) / "chroma"
        shutil.copytree(cartella, copia)
        return mt.ArchivioChroma(copia, file_contesti=file_contesti).frammenti()


# --- interrogazioni ---


def sql_conta(tabella: str):
    """Le righe di una tabella; ammessa anche chunk, perché è una lettura."""
    from psycopg import sql

    return sql.SQL("SELECT count(*) FROM {}").format(sql.Identifier(tabella))


SQL_ESISTE = "SELECT to_regclass(%s) IS NOT NULL"

# Protezione per righe e diritti della connessione sulle tabelle date, senza
# nomi di ruoli: proprietaria (membro del ruolo proprietario) e scavalca
# (superutente o BYPASSRLS)
SQL_PROTEZIONE = (
    "SELECT c.relname, c.relrowsecurity, c.relforcerowsecurity, "
    "pg_has_role(current_user, c.relowner, 'MEMBER') "
    "FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace "
    "WHERE n.nspname = current_schema() AND c.relkind = 'r' "
    "AND c.relname = ANY(%s)"
)
SQL_SCAVALCA = (
    "SELECT rolsuper OR rolbypassrls FROM pg_roles WHERE rolname = current_user"
)

SQL_COPIA_CHUNK = "SELECT id, testo, metadata, embedding::real[] FROM chunk"


def sql_crea(tabella: str, dimensione: int):
    from psycopg import sql

    return sql.SQL(
        "CREATE TABLE {} (id_chroma text PRIMARY KEY, testo text NOT NULL, "
        "metadati text NOT NULL, vettore vector({}) NOT NULL, contesto text, "
        "impronta_testo text NOT NULL)"
    ).format(sql.Identifier(mt.tabella_sicura(tabella)), sql.Literal(dimensione))


def sql_inserisci(tabella: str):
    from psycopg import sql

    return sql.SQL(
        "INSERT INTO {} (id_chroma, testo, metadati, vettore, contesto, "
        "impronta_testo) VALUES (%s, %s, %s, %s::vector, %s, %s)"
    ).format(sql.Identifier(mt.tabella_sicura(tabella)))


def sql_togli(tabella: str):
    from psycopg import sql

    return sql.SQL("DROP TABLE {}").format(sql.Identifier(mt.tabella_sicura(tabella)))


def vettore_come_testo(vettore) -> str:
    """Il vettore nella forma di pgvector, con ogni numero esatto.

    repr del numero a 8 byte che vale esattamente il float32: riletto come
    numero a 4 byte torna lo stesso, bit per bit (lo controlla --controlla).
    """
    valori = np.asarray(vettore, dtype=np.float32)
    return "[" + ",".join(repr(float(v)) for v in valori) + "]"


def righe_da_scrivere(frammenti: mt.Frammenti) -> list[tuple]:
    """Le righe della tabella, con il vettore nella forma di pgvector."""
    return [
        (id_, testo, meta, vettore_come_testo(v), contesto, impronta)
        for id_, testo, meta, v, contesto, impronta in mt.righe_della_tabella(frammenti)
    ]


def esiste(conn, tabella: str) -> bool:
    return bool(conn.execute(SQL_ESISTE, (tabella,)).fetchone()[0])


def conta(conn, tabella: str) -> int:
    return int(conn.execute(sql_conta(tabella)).fetchone()[0])


def chiedi_conferma(
    tabella: str, chiedi: Callable[[str], str], scrivi: Callable[[str], None]
) -> bool:
    """Vero solo se la risposta è il nome della tabella, scritto esatto."""
    risposta = chiedi(f"Per confermare scrivi il nome della tabella ({tabella}): ")
    if risposta.strip() != tabella:
        scrivi("Nessuna scrittura: conferma non data.")
        return False
    return True


def si_no(valore) -> str:
    return "sì" if valore else "no"


# --- comandi ---


def stato(connetti, frammenti, tabella: str = TABELLA_MOTORE, scrivi=print) -> int:
    """Sola lettura: Chroma e Postgres, protezione per righe compresa."""
    tabella = mt.tabella_sicura(tabella)
    con_sha = sum(1 for m in frammenti.metadati if m.get("sha256"))
    scrivi(
        f"Chroma (copia): {len(frammenti.ids)} righe, {con_sha} con sha256, "
        f"{len(frammenti.contesti)} contesti validi"
    )
    conn = connetti(sola_lettura=True)
    try:
        scrivi(f"Postgres, {mt.TABELLA_DEMO}: {conta(conn, mt.TABELLA_DEMO)} righe")
        presente = esiste(conn, tabella)
        if presente:
            scrivi(f"Postgres, {tabella}: esiste, {conta(conn, tabella)} righe")
        else:
            scrivi(f"Postgres, {tabella}: non esiste")
        nomi = [mt.TABELLA_DEMO, *([tabella] if presente else [])]
        protezione = {
            r[0]: r[1:] for r in conn.execute(SQL_PROTEZIONE, (nomi,)).fetchall()
        }
        for nome in nomi:
            accesa, forzata, proprietaria = protezione.get(nome, (None, None, None))
            scrivi(
                f"  {nome}: protezione per righe {si_no(accesa)}, forzata anche "
                f"per il proprietario {si_no(forzata)}; la connessione è "
                f"proprietaria {si_no(proprietaria)}"
            )
        riga = conn.execute(SQL_SCAVALCA).fetchone()
        scrivi(
            "  la connessione scavalca la protezione (superutente o BYPASSRLS): "
            f"{si_no(riga and riga[0])}"
        )
        conn.rollback()
    finally:
        conn.close()
    return 0


def oggi_a_roma() -> date:
    """La data di oggi in Italia, per il nome della cartella della copia."""
    return datetime.now(ZoneInfo("Europe/Rome")).date()


def copia_chunk(connetti, cartella_base: Path = BACKUP_DIR, oggi=None, scrivi=print):
    """Sola lettura di chunk; la copia in cartella_base/<data>/."""
    cartella = Path(cartella_base) / (oggi or oggi_a_roma()).isoformat()
    if cartella.exists():
        raise Fermata(f"la copia di oggi esiste già: {cartella.name}")
    conn = connetti(sola_lettura=True)
    try:
        with conn.cursor(binary=True) as cursore:
            cursore.execute(SQL_COPIA_CHUNK)
            righe = cursore.fetchall()
        conn.rollback()
    finally:
        conn.close()
    cartella.mkdir(parents=True)
    testi = cartella / "chunk.jsonl"
    vettori = cartella / "chunk_vettori.npy"
    with testi.open("w", encoding="utf-8", newline="\n") as f:
        for id_, testo, metadata, _ in righe:
            f.write(
                json.dumps(
                    {"id": id_, "testo": testo, "metadata": metadata},
                    ensure_ascii=False,
                )
                + "\n"
            )
    np.save(vettori, mt.matrice_di([r[3] for r in righe]))
    impronte = [
        f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}"
        for p in (testi, vettori)
    ]
    (cartella / "impronte.txt").write_text(
        f"righe {len(righe)}\n" + "\n".join(impronte) + "\n", encoding="utf-8"
    )
    scrivi(f"Copia di {mt.TABELLA_DEMO}: {len(righe)} righe in {cartella}")
    return 0


def scrivi_tabella(
    connetti,
    frammenti: mt.Frammenti,
    tabella: str = TABELLA_MOTORE,
    chiedi: Callable[[str], str] = input,
    scrivi=print,
) -> int:
    """Crea la tabella e la riempie in una transazione, dopo la conferma."""
    tabella = mt.tabella_sicura(tabella)
    righe = righe_da_scrivere(frammenti)
    conn = connetti(sola_lettura=False)
    try:
        if esiste(conn, tabella):
            raise Fermata(
                f"la tabella {tabella} esiste già con {conta(conn, tabella)} righe: "
                "nessuna scrittura (si toglie con --togli, con il via)"
            )
        conn.rollback()
        con_contesto = sum(1 for r in righe if r[4] is not None)
        scrivi(
            f"Scriverò {len(righe)} righe ({con_contesto} con contesto) nella "
            f"tabella nuova {tabella}. La tabella {mt.TABELLA_DEMO} non si tocca."
        )
        if not chiedi_conferma(tabella, chiedi, scrivi):
            return 1
        with conn.transaction():
            conn.execute(sql_crea(tabella, frammenti.matrice.shape[1]))
            with conn.cursor() as cursore:
                cursore.executemany(sql_inserisci(tabella), righe)
        scrivi(
            f"Scritte {len(righe)} righe in {tabella}. Protezione per righe non "
            "accesa: passo da decidere al 5.2 (piano della fermata 5, sezione 0, "
            "punto 11). Ora --controlla."
        )
    finally:
        conn.close()
    return 0


def controlla(
    connetti, frammenti: mt.Frammenti, tabella: str = TABELLA_MOTORE, scrivi=print
) -> int:
    """Sola lettura: le righe del Chroma contro quelle della tabella."""
    archivio = mt.ArchivioPostgres(tabella, connetti=connetti)
    try:
        online = archivio.frammenti()
    except mt.ErroreContesti as errore:
        scrivi(f"Allineamento: NO, {errore}")
        return 1
    differenze = frammenti.differenze(online)
    scrivi(
        f"Chroma {len(frammenti.ids)} righe, {len(frammenti.contesti)} contesti; "
        f"{tabella} {len(online.ids)} righe, {len(online.contesti)} contesti"
    )
    if archivio.scarti and archivio.scarti.totale():
        scrivi(f"contesti della tabella non usati: {archivio.scarti.rapporto()}")
    for riga in differenze:
        scrivi(f"  {riga}")
    scrivi("Allineamento: " + ("sì" if not differenze else "NO"))
    return 0 if not differenze else 1


def togli(
    connetti,
    tabella: str = TABELLA_MOTORE,
    chiedi: Callable[[str], str] = input,
    scrivi=print,
) -> int:
    """Toglie la tabella del motore, dopo la conferma; mai chunk."""
    tabella = mt.tabella_sicura(tabella)
    conn = connetti(sola_lettura=False)
    try:
        if not esiste(conn, tabella):
            raise Fermata(f"la tabella {tabella} non esiste: niente da togliere")
        righe = conta(conn, tabella)
        conn.rollback()
        scrivi(
            f"Toglierò la tabella {tabella} con {righe} righe. La tabella "
            f"{mt.TABELLA_DEMO} non si tocca."
        )
        if not chiedi_conferma(tabella, chiedi, scrivi):
            return 1
        with conn.transaction():
            conn.execute(sql_togli(tabella))
        scrivi(f"Tolta la tabella {tabella}.")
    finally:
        conn.close()
    return 0


def principale(argv: list[str] | None = None, connetti=None, frammenti=None) -> int:
    """`connetti` e `frammenti` (una funzione senza argomenti) si passano nei test."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    gruppo = parser.add_mutually_exclusive_group(required=True)
    for nome in ("--stato", "--copia-chunk", "--scrivi", "--controlla", "--togli"):
        gruppo.add_argument(nome, action="store_true")
    args = parser.parse_args(argv)
    connetti = connetti or mt.connetti_postgres
    frammenti = frammenti or frammenti_dal_chroma

    import psycopg

    try:
        if args.stato:
            return stato(connetti, frammenti())
        if args.copia_chunk:
            return copia_chunk(connetti)
        if args.scrivi:
            return scrivi_tabella(connetti, frammenti())
        if args.controlla:
            return controlla(connetti, frammenti())
        return togli(connetti)
    except Fermata as fermata:
        print(f"Fermo: {fermata}")
        return 1
    except psycopg.Error as errore:
        # solo il tipo: il messaggio potrebbe contenere dettagli della connessione
        print(f"Errore di Postgres: {type(errore).__name__}")
        return 2


if __name__ == "__main__":
    sys.exit(principale())
