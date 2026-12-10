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

Carico con lo scambio dei nomi (giro A2 del 10/12/2026,
docs/piano-verso-la-demo.md, A.9.5; decisioni V21 e V22):
  --tabella NOME     per --stato, --scrivi, --controlla, --togli,
                     --copia-motore e --proteggi: la tabella su cui agire
                     (predefinita chunk_motore), sempre attraverso
                     tabella_sicura, che rifiuta chunk.
  --copia-motore     sola lettura della tabella; scrive una copia di
                     sicurezza in ..\\dati-grezzi\\backup\\<data>\\
                     (<tabella>.jsonl, <tabella>_vettori.npy,
                     impronte_<tabella>.txt). Non sovrascrive i suoi file.
  --proteggi         sulla tabella nuova, prima dello scambio, in una
                     transazione: protezione per righe accesa, tolti tutti i
                     permessi a PUBLIC, anon e authenticated, SELECT e la
                     regola di lettura per il solo --ruolo-lettura. Rifiuta
                     chunk e chunk_motore. Ricontrolla prima di confermare.
  --scambia          con --righe-attese N: blocco esclusivo; ricontrolla
                     protezione, regola e permessi della tabella nuova e le
                     sue righe; chunk_motore diventa chunk_motore_prima e
                     chunk_motore_nuova diventa chunk_motore, indici della
                     chiave primaria compresi; a chunk_motore_prima
                     protezione accesa e nessun permesso. Una transazione.
  --scambia --indietro
                     il contrario: chunk_motore torna chunk_motore_nuova e
                     chunk_motore_prima torna chunk_motore, che riceve di
                     nuovo protezione, regola e SELECT per --ruolo-lettura;
                     ricontrolla prima di confermare. Una transazione.
  --mostra-sql       con --proteggi o --scambia: stampa il testo SQL
                     completo, senza eseguirlo e senza collegarsi.
  --ruolo-lettura    il ruolo di sola lettura dell'app di prova. Il ruolo e
                     la sua parola d'ordine li crea chi mantiene il progetto
                     nell'editor SQL; lo script fa solo protezione, regola,
                     GRANT e REVOKE sulle tabelle dell'archivio (eccezione
                     decisa il 10/12/2026, CLAUDE.md). Il nome non si scrive
                     nel repository.
  --stato --ruolo-lettura NOME
                     in più: per la tabella, regola di lettura e permessi
                     del ruolo, di PUBLIC, anon e authenticated.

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


def stato(
    connetti, frammenti, tabella: str = TABELLA_MOTORE, scrivi=print, ruolo=None
) -> int:
    """Sola lettura: Chroma e Postgres, protezione per righe compresa; con il
    ruolo di lettura, anche regola e permessi della tabella."""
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
        if ruolo and presente:
            stato_protezione(conn, tabella, ruolo, scrivi)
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


# --- carico con lo scambio dei nomi (giro A2, A.9.5) ---

# La tabella nuova di un carico e quella di prima dopo lo scambio
TABELLA_NUOVA = f"{TABELLA_MOTORE}_nuova"
TABELLA_PRIMA = f"{TABELLA_MOTORE}_prima"
# La regola di lettura per il ruolo dell'app (protezione per righe)
REGOLA = "lettura_archivio"
# I ruoli che non devono avere alcun permesso sulle tabelle dell'archivio:
# PUBLIC e i due ruoli dell'API di Supabase
RUOLI_SENZA_PERMESSI = ("public", "anon", "authenticated")
TUTTI_I_PRIVILEGI = "SELECT, INSERT, UPDATE, DELETE, TRUNCATE, REFERENCES, TRIGGER"
SCRITTURE = "INSERT, UPDATE, DELETE, TRUNCATE, REFERENCES, TRIGGER"


def ruolo_sicuro(nome: str | None) -> str:
    """Il ruolo di lettura: nome semplice, mai uno dei ruoli senza permessi."""
    if not nome or not all(c.islower() or c.isdigit() or c == "_" for c in nome):
        raise ValueError("serve --ruolo-lettura con un nome semplice")
    if nome in RUOLI_SENZA_PERMESSI:
        raise ValueError(f"il ruolo di lettura non può essere {nome}")
    return nome


def indice_di(tabella: str) -> str:
    """L'indice della chiave primaria, con il nome che Postgres gli dà."""
    return f"{tabella}_pkey"


def sql_blocca(tabella: str):
    from psycopg import sql

    return sql.SQL("LOCK TABLE {} IN ACCESS EXCLUSIVE MODE").format(
        sql.Identifier(mt.tabella_sicura(tabella))
    )


def sql_rinomina(da: str, a: str) -> list:
    """Tabella e indice della chiave primaria: senza l'indice, il carico dopo
    non potrebbe creare di nuovo la tabella nuova (il nome dell'indice
    resterebbe occupato)."""
    from psycopg import sql

    da, a = mt.tabella_sicura(da), mt.tabella_sicura(a)
    return [
        sql.SQL("ALTER TABLE {} RENAME TO {}").format(
            sql.Identifier(da), sql.Identifier(a)
        ),
        sql.SQL("ALTER INDEX {} RENAME TO {}").format(
            sql.Identifier(indice_di(da)), sql.Identifier(indice_di(a))
        ),
    ]


def sql_togli_permessi(tabella: str, ruolo: str) -> list:
    """Protezione per righe accesa e nessun permesso, ruolo dell'app compreso."""
    from psycopg import sql

    t = sql.Identifier(mt.tabella_sicura(tabella))
    return [
        sql.SQL("ALTER TABLE {} ENABLE ROW LEVEL SECURITY").format(t),
        sql.SQL("REVOKE ALL ON TABLE {} FROM PUBLIC, {}, {}, {}").format(
            t,
            sql.Identifier("anon"),
            sql.Identifier("authenticated"),
            sql.Identifier(ruolo_sicuro(ruolo)),
        ),
    ]


def sql_protezione(tabella: str, ruolo: str) -> list:
    """Protezione per righe, nessun permesso agli altri, SELECT e regola di
    lettura per il solo ruolo dell'app."""
    from psycopg import sql

    t = sql.Identifier(mt.tabella_sicura(tabella))
    r = sql.Identifier(ruolo_sicuro(ruolo))
    regola = sql.Identifier(REGOLA)
    return [
        *sql_togli_permessi(tabella, ruolo),
        sql.SQL("GRANT SELECT ON TABLE {} TO {}").format(t, r),
        sql.SQL("DROP POLICY IF EXISTS {} ON {}").format(regola, t),
        sql.SQL(
            "CREATE POLICY {} ON {} AS PERMISSIVE FOR SELECT TO {} USING (true)"
        ).format(regola, t, r),
    ]


def sql_protezione_accesa(tabella: str):
    from psycopg import sql

    return sql.SQL(
        "SELECT c.relrowsecurity FROM pg_class c JOIN pg_namespace n "
        "ON n.oid = c.relnamespace WHERE n.nspname = current_schema() "
        "AND c.relkind = 'r' AND c.relname = {}"
    ).format(sql.Literal(tabella))


def sql_regole(tabella: str):
    from psycopg import sql

    return sql.SQL(
        "SELECT policyname, cmd, roles::text[], qual FROM pg_policies "
        "WHERE schemaname = current_schema() AND tablename = {}"
    ).format(sql.Literal(tabella))


def sql_permesso(ruolo: str, tabella: str, privilegi: str):
    """Vero se il ruolo ha almeno uno dei privilegi sulla tabella."""
    from psycopg import sql

    return sql.SQL("SELECT has_table_privilege({}, {}, {})").format(
        sql.Literal(ruolo), sql.Literal(tabella), sql.Literal(privilegi)
    )


def controlli_di_protezione(tabella: str, ruolo: str) -> list:
    """Le letture con cui si controlla la protezione di una tabella, in ordine."""
    return [
        sql_protezione_accesa(tabella),
        sql_regole(tabella),
        sql_permesso(ruolo, tabella, "SELECT"),
        sql_permesso(ruolo, tabella, SCRITTURE),
        *(sql_permesso(r, tabella, TUTTI_I_PRIVILEGI) for r in RUOLI_SENZA_PERMESSI),
    ]


def problemi_di_protezione(conn, tabella: str, ruolo: str) -> list[str]:
    """Che cosa manca alla protezione della tabella per il ruolo; vuoto se va."""
    letture = controlli_di_protezione(tabella, ruolo)
    accesa = conn.execute(letture[0]).fetchone()
    regole = conn.execute(letture[1]).fetchall()
    problemi = []
    if not (accesa and accesa[0]):
        problemi.append("protezione per righe spenta")
    if not any(
        cmd == "SELECT" and ruolo in (ruoli or []) and qual == "true"
        for _nome, cmd, ruoli, qual in regole
    ):
        problemi.append("manca la regola di lettura per il ruolo")
    if not conn.execute(letture[2]).fetchone()[0]:
        problemi.append("il ruolo non ha SELECT")
    if conn.execute(letture[3]).fetchone()[0]:
        problemi.append("il ruolo ha permessi oltre SELECT")
    for r, lettura in zip(RUOLI_SENZA_PERMESSI, letture[4:], strict=True):
        if conn.execute(lettura).fetchone()[0]:
            problemi.append(f"{r} ha permessi")
    return problemi


def testo_sql(istruzioni: list) -> str:
    """Il testo SQL completo, senza connessione (i controlli segnati come tali)."""
    righe = []
    for voce in istruzioni:
        if isinstance(voce, str):
            righe.append(f"-- {voce}")
        else:
            righe.append(voce.as_string(None) + ";")
    return "\n".join(righe)


def istruzioni_proteggi(tabella: str, ruolo: str) -> list:
    return [
        *sql_protezione(tabella, ruolo),
        "controlli prima di confermare:",
        *controlli_di_protezione(tabella, ruolo),
    ]


def istruzioni_scambia(ruolo: str, righe_attese: int) -> list:
    return [
        sql_blocca(TABELLA_MOTORE),
        sql_blocca(TABELLA_NUOVA),
        f"controlli su {TABELLA_NUOVA} ({righe_attese} righe attese):",
        sql_conta(TABELLA_NUOVA),
        *controlli_di_protezione(TABELLA_NUOVA, ruolo),
        *sql_rinomina(TABELLA_MOTORE, TABELLA_PRIMA),
        *sql_rinomina(TABELLA_NUOVA, TABELLA_MOTORE),
        *sql_togli_permessi(TABELLA_PRIMA, ruolo),
        f"controlli prima di confermare ({righe_attese} righe attese):",
        sql_conta(TABELLA_MOTORE),
        *controlli_di_protezione(TABELLA_MOTORE, ruolo),
        sql_permesso(ruolo, TABELLA_PRIMA, TUTTI_I_PRIVILEGI),
    ]


def istruzioni_indietro(ruolo: str) -> list:
    return [
        sql_blocca(TABELLA_MOTORE),
        sql_blocca(TABELLA_PRIMA),
        *sql_rinomina(TABELLA_MOTORE, TABELLA_NUOVA),
        *sql_rinomina(TABELLA_PRIMA, TABELLA_MOTORE),
        *sql_protezione(TABELLA_MOTORE, ruolo),
        "controlli prima di confermare:",
        sql_conta(TABELLA_MOTORE),
        *controlli_di_protezione(TABELLA_MOTORE, ruolo),
    ]


def esegui_scritture(conn, istruzioni: list) -> None:
    """Esegue le istruzioni che non sono letture di controllo (né commenti)."""
    for voce in istruzioni:
        if isinstance(voce, str):
            continue
        testo = voce.as_string(None)
        if testo.startswith("SELECT"):
            continue
        conn.execute(voce)


def _richiedi(conn, condizioni: list[tuple[bool, str]]) -> None:
    mancano = [messaggio for vero, messaggio in condizioni if not vero]
    if mancano:
        raise Fermata("; ".join(mancano))


def copia_motore(
    connetti,
    tabella: str = TABELLA_MOTORE,
    cartella_base: Path = BACKUP_DIR,
    oggi=None,
    scrivi=print,
) -> int:
    """Sola lettura della tabella del motore; la copia in cartella_base/<data>/."""
    tabella = mt.tabella_sicura(tabella)
    cartella = Path(cartella_base) / (oggi or oggi_a_roma()).isoformat()
    testi = cartella / f"{tabella}.jsonl"
    vettori = cartella / f"{tabella}_vettori.npy"
    impronte = cartella / f"impronte_{tabella}.txt"
    esistenti = [p.name for p in (testi, vettori, impronte) if p.exists()]
    if esistenti:
        raise Fermata(f"la copia di oggi esiste già: {', '.join(esistenti)}")
    conn = connetti(sola_lettura=True)
    try:
        with conn.cursor(binary=True) as cursore:
            cursore.execute(mt.sql_lettura(tabella))
            righe = cursore.fetchall()
        conn.rollback()
    finally:
        conn.close()
    cartella.mkdir(parents=True, exist_ok=True)
    with testi.open("w", encoding="utf-8", newline="\n") as f:
        for id_, testo, metadati, _v, contesto, impronta in righe:
            f.write(
                json.dumps(
                    {
                        "id_chroma": id_,
                        "testo": testo,
                        "metadati": metadati,
                        "contesto": contesto,
                        "impronta_testo": impronta,
                    },
                    ensure_ascii=False,
                )
                + "\n"
            )
    np.save(vettori, mt.matrice_di([r[3] for r in righe]))
    elenco = [
        f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}"
        for p in (testi, vettori)
    ]
    impronte.write_text(
        f"righe {len(righe)}\n" + "\n".join(elenco) + "\n", encoding="utf-8"
    )
    scrivi(f"Copia di {tabella}: {len(righe)} righe in {cartella}")
    return 0


def proteggi(
    connetti,
    tabella: str,
    ruolo: str | None,
    chiedi: Callable[[str], str] = input,
    scrivi=print,
    mostra: bool = False,
) -> int:
    """Protezione, regola e permessi sulla tabella nuova, in una transazione."""
    tabella = mt.tabella_sicura(tabella)
    if tabella == TABELLA_MOTORE:
        raise ValueError(
            f"{TABELLA_MOTORE} è la tabella che l'app legge: --proteggi agisce "
            "solo sulla tabella nuova, prima dello scambio"
        )
    ruolo = ruolo_sicuro(ruolo)
    istruzioni = istruzioni_proteggi(tabella, ruolo)
    if mostra:
        scrivi(testo_sql(istruzioni))
        return 0
    conn = connetti(sola_lettura=False)
    try:
        _richiedi(conn, [(esiste(conn, tabella), f"la tabella {tabella} non esiste")])
        conn.rollback()
        scrivi(
            f"Proteggerò {tabella}: protezione per righe, nessun permesso a "
            f"PUBLIC, anon e authenticated, SELECT e regola di lettura per il "
            f"ruolo dato. Le altre tabelle non si toccano."
        )
        if not chiedi_conferma(tabella, chiedi, scrivi):
            return 1
        with conn.transaction():
            esegui_scritture(conn, istruzioni)
            problemi = problemi_di_protezione(conn, tabella, ruolo)
            if problemi:
                raise Fermata("protezione annullata: " + "; ".join(problemi))
        scrivi(f"Protetta {tabella}. Ora --stato --tabella {tabella} --ruolo-lettura.")
    finally:
        conn.close()
    return 0


def scambia(
    connetti,
    ruolo: str | None,
    righe_attese: int | None,
    chiedi: Callable[[str], str] = input,
    scrivi=print,
    mostra: bool = False,
) -> int:
    """chunk_motore -> chunk_motore_prima, chunk_motore_nuova -> chunk_motore."""
    ruolo = ruolo_sicuro(ruolo)
    if righe_attese is None or righe_attese <= 0:
        raise ValueError("serve --righe-attese, maggiore di zero")
    istruzioni = istruzioni_scambia(ruolo, righe_attese)
    if mostra:
        scrivi(testo_sql(istruzioni))
        return 0
    conn = connetti(sola_lettura=False)
    try:
        _richiedi(
            conn,
            [
                (esiste(conn, TABELLA_MOTORE), f"{TABELLA_MOTORE} non esiste"),
                (esiste(conn, TABELLA_NUOVA), f"{TABELLA_NUOVA} non esiste"),
                (not esiste(conn, TABELLA_PRIMA), f"{TABELLA_PRIMA} esiste già"),
            ],
        )
        _controlla_nuova(conn, ruolo, righe_attese)
        conn.rollback()
        scrivi(
            f"Scambierò i nomi: {TABELLA_MOTORE} diventa {TABELLA_PRIMA} (senza "
            f"permessi), {TABELLA_NUOVA} ({righe_attese} righe) diventa "
            f"{TABELLA_MOTORE}. La tabella {mt.TABELLA_DEMO} non si tocca."
        )
        if not chiedi_conferma(TABELLA_MOTORE, chiedi, scrivi):
            return 1
        with conn.transaction():
            for blocco in istruzioni[:2]:
                conn.execute(blocco)
            _controlla_nuova(conn, ruolo, righe_attese)
            esegui_scritture(conn, istruzioni[2:])
            _controlla_dopo(conn, ruolo, righe_attese)
        scrivi(f"Scambio fatto. Ora --stato e --controlla su {TABELLA_MOTORE}.")
    finally:
        conn.close()
    return 0


def _controlla_nuova(conn, ruolo: str, righe_attese: int) -> None:
    righe = conta(conn, TABELLA_NUOVA)
    problemi = problemi_di_protezione(conn, TABELLA_NUOVA, ruolo)
    if righe != righe_attese:
        problemi.append(f"{righe} righe invece di {righe_attese}")
    if problemi:
        raise Fermata(f"{TABELLA_NUOVA}: " + "; ".join(problemi))


def _controlla_dopo(conn, ruolo: str, righe_attese: int | None) -> None:
    problemi = problemi_di_protezione(conn, TABELLA_MOTORE, ruolo)
    righe = conta(conn, TABELLA_MOTORE)
    if righe_attese is not None and righe != righe_attese:
        problemi.append(f"{righe} righe invece di {righe_attese}")
    if (
        righe_attese is not None
        and conn.execute(
            sql_permesso(ruolo, TABELLA_PRIMA, TUTTI_I_PRIVILEGI)
        ).fetchone()[0]
    ):
        problemi.append(f"il ruolo ha ancora permessi su {TABELLA_PRIMA}")
    if problemi:
        raise Fermata(f"annullato, {TABELLA_MOTORE}: " + "; ".join(problemi))


def indietro(
    connetti,
    ruolo: str | None,
    chiedi: Callable[[str], str] = input,
    scrivi=print,
    mostra: bool = False,
) -> int:
    """Lo scambio all'indietro, con protezione, regola e SELECT ridati."""
    ruolo = ruolo_sicuro(ruolo)
    istruzioni = istruzioni_indietro(ruolo)
    if mostra:
        scrivi(testo_sql(istruzioni))
        return 0
    conn = connetti(sola_lettura=False)
    try:
        _richiedi(
            conn,
            [
                (esiste(conn, TABELLA_MOTORE), f"{TABELLA_MOTORE} non esiste"),
                (esiste(conn, TABELLA_PRIMA), f"{TABELLA_PRIMA} non esiste"),
                (not esiste(conn, TABELLA_NUOVA), f"{TABELLA_NUOVA} esiste già"),
            ],
        )
        righe = conta(conn, TABELLA_PRIMA)
        conn.rollback()
        scrivi(
            f"Tornerò indietro: {TABELLA_MOTORE} diventa {TABELLA_NUOVA}, "
            f"{TABELLA_PRIMA} ({righe} righe) torna {TABELLA_MOTORE} con "
            "protezione, regola e SELECT per il ruolo."
        )
        if not chiedi_conferma(TABELLA_MOTORE, chiedi, scrivi):
            return 1
        with conn.transaction():
            esegui_scritture(conn, istruzioni)
            _controlla_dopo(conn, ruolo, None)
        scrivi(f"Indietro fatto. Ora --stato e --controlla su {TABELLA_MOTORE}.")
    finally:
        conn.close()
    return 0


def stato_protezione(conn, tabella: str, ruolo: str, scrivi=print) -> None:
    """Le righe di --stato su regola e permessi (con --ruolo-lettura)."""
    ruolo = ruolo_sicuro(ruolo)
    problemi = problemi_di_protezione(conn, tabella, ruolo)
    scrivi(
        f"  {tabella}, ruolo di lettura: "
        + (
            "protezione, regola e permessi a posto"
            if not problemi
            else "; ".join(problemi)
        )
    )


def principale(argv: list[str] | None = None, connetti=None, frammenti=None) -> int:
    """`connetti` e `frammenti` (una funzione senza argomenti) si passano nei test."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    gruppo = parser.add_mutually_exclusive_group(required=True)
    for nome in (
        "--stato",
        "--copia-chunk",
        "--scrivi",
        "--controlla",
        "--togli",
        "--copia-motore",
        "--proteggi",
        "--scambia",
    ):
        gruppo.add_argument(nome, action="store_true")
    parser.add_argument("--tabella", default=TABELLA_MOTORE)
    parser.add_argument("--ruolo-lettura")
    parser.add_argument("--righe-attese", type=int)
    parser.add_argument("--indietro", action="store_true")
    parser.add_argument("--mostra-sql", action="store_true")
    args = parser.parse_args(argv)
    if args.indietro and not args.scambia:
        parser.error("--indietro vale solo con --scambia")
    if args.mostra_sql and not (args.proteggi or args.scambia):
        parser.error("--mostra-sql vale solo con --proteggi o --scambia")
    if (args.scambia or args.copia_chunk) and args.tabella != TABELLA_MOTORE:
        parser.error("--tabella non vale con --scambia o --copia-chunk")
    if args.ruolo_lettura and not (args.stato or args.proteggi or args.scambia):
        parser.error("--ruolo-lettura vale con --stato, --proteggi o --scambia")
    try:
        tabella = mt.tabella_sicura(args.tabella)
    except ValueError as errore:
        print(f"Fermo: {errore}")
        return 1
    connetti = connetti or mt.connetti_postgres
    frammenti = frammenti or frammenti_dal_chroma

    import psycopg

    try:
        if args.proteggi:
            return proteggi(
                connetti, tabella, args.ruolo_lettura, mostra=args.mostra_sql
            )
        if args.scambia and args.indietro:
            return indietro(connetti, args.ruolo_lettura, mostra=args.mostra_sql)
        if args.scambia:
            return scambia(
                connetti,
                args.ruolo_lettura,
                args.righe_attese,
                mostra=args.mostra_sql,
            )
        if args.stato:
            return stato(connetti, frammenti(), tabella, ruolo=args.ruolo_lettura)
        if args.copia_chunk:
            return copia_chunk(connetti)
        if args.copia_motore:
            return copia_motore(connetti, tabella)
        if args.scrivi:
            return scrivi_tabella(connetti, frammenti(), tabella)
        if args.controlla:
            return controlla(connetti, frammenti(), tabella)
        return togli(connetti, tabella)
    except (Fermata, ValueError) as fermata:
        print(f"Fermo: {fermata}")
        return 1
    except psycopg.Error as errore:
        # solo il tipo: il messaggio potrebbe contenere dettagli della connessione
        print(f"Errore di Postgres: {type(errore).__name__}")
        return 2


if __name__ == "__main__":
    sys.exit(principale())
