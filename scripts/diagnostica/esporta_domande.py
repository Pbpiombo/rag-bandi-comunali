"""Esporta le domande salvate e i loro segnali in un file JSONL (passo 20).

docs/piano-passo-20.md, sezione 6. Legge lo schema `registro` di Postgres
con l'utente di sola lettura (DATABASE_URL_LETTURA, solo sul PC, mai
nell'app) e scrive un file sotto ..\\dati-grezzi\\registro\\, mai dentro il
repository. Una riga per risposta, con i suoi segnali; i segnali senza una
risposta esportata (un "Seleziona" prima di qualunque domanda, o una riga
della domanda che non si è scritta) escono come righe a sé.

Non stampa testi, solo conteggi. Le domande salvate non si leggono senza il
via di chi mantiene il progetto (decisione D10): per le prove, --provenienza
con le righe finte.

    python -m scripts.diagnostica.esporta_domande [--dal AAAA-MM-GG]
        [--al AAAA-MM-GG] [--ente CODICE] [--provenienza NOME] [--uscita FILE]

Le date sono giorni dell'ora italiana, estremi compresi. Con --provenienza
i segnali senza risposta non si esportano: non hanno una provenienza.
"""

import argparse
import json
import os
from datetime import UTC, date, datetime
from pathlib import Path
from uuid import UUID

from src.config import DATI_GREZZI_DIR, ROOT_DIR
from src.registro_domande import (
    CAMPI_DOMANDA,
    CAMPI_SEGNALE,
    SCHEMA,
    TABELLA_DOMANDE,
    TABELLA_SEGNALI,
    TEMPO_MASSIMO,
)

VARIABILE_LETTURA = "DATABASE_URL_LETTURA"
CARTELLA_USCITA = DATI_GREZZI_DIR / "registro"

# Il giorno nell'ora italiana, come lo mostra registro.vista_domande
GIORNO = "(creato_il AT TIME ZONE 'Europe/Rome')::date"
FILTRI = (
    f"(%(dal)s::date IS NULL OR {GIORNO} >= %(dal)s::date)",
    f"(%(al)s::date IS NULL OR {GIORNO} <= %(al)s::date)",
    "(%(ente)s::text IS NULL OR ente = %(ente)s::text)",
)


def uscita_ammessa(percorso: Path) -> Path:
    """Il file da scrivere: solo sotto dati-grezzi, fuori dal repository, nuovo."""
    assoluto = Path(percorso).resolve()
    if assoluto.is_relative_to(ROOT_DIR.resolve()):
        raise SystemExit("rifiutato: l'esportazione non va dentro il repository")
    if not assoluto.is_relative_to(DATI_GREZZI_DIR.resolve()):
        raise SystemExit("rifiutato: l'esportazione va sotto ..\\dati-grezzi\\")
    if assoluto.exists():
        raise SystemExit(f"rifiutato: {assoluto.name} esiste già")
    return assoluto


def connetti_lettura():
    """La connessione con l'utente di sola lettura, in sola lettura.

    Legge solo DATABASE_URL_LETTURA, mai DATABASE_URL. L'indirizzo non si
    stampa: un errore diventa un OperationalError con il solo tipo.
    """
    import psycopg

    indirizzo = os.getenv(VARIABILE_LETTURA)
    if not indirizzo:
        raise psycopg.OperationalError(f"{VARIABILE_LETTURA} mancante")
    try:
        conn = psycopg.connect(indirizzo, connect_timeout=TEMPO_MASSIMO)
    except psycopg.Error as errore:
        raise psycopg.OperationalError(
            f"connessione non riuscita: {type(errore).__name__}"
        ) from None
    conn.read_only = True
    return conn


def sql_domande():
    """La SELECT delle domande, con i filtri come parametri."""
    from psycopg import sql

    return sql.SQL(
        "SELECT {} FROM {}.{} WHERE "
        + " AND ".join(FILTRI)
        + " AND (%(provenienza)s::text IS NULL OR provenienza = %(provenienza)s::text)"
        + " ORDER BY creato_il"
    ).format(
        sql.SQL(", ").join(sql.Identifier(c) for c in CAMPI_DOMANDA),
        sql.Identifier(SCHEMA),
        sql.Identifier(TABELLA_DOMANDE),
    )


def sql_segnali():
    """La SELECT dei segnali: quelli delle risposte esportate e, senza
    --provenienza, quelli senza risposta esportata che passano i filtri."""
    from psycopg import sql

    return sql.SQL(
        "SELECT {} FROM {}.{} WHERE id_risposta = ANY(%(ids)s::uuid[])"
        " OR (%(provenienza)s::text IS NULL AND "
        + " AND ".join(FILTRI)
        + ") ORDER BY creato_il"
    ).format(
        sql.SQL(", ").join(sql.Identifier(c) for c in CAMPI_SEGNALE),
        sql.Identifier(SCHEMA),
        sql.Identifier(TABELLA_SEGNALI),
    )


def semplice(valore):
    """Un valore letto da Postgres in un tipo JSON: uuid e date come testo."""
    if isinstance(valore, UUID):
        return str(valore)
    if isinstance(valore, datetime | date):
        return valore.isoformat()
    return valore


def righe_esportate(domande: list[dict], segnali: list[dict]) -> list[dict]:
    """Una riga per risposta con i suoi segnali; poi i segnali senza risposta."""
    domande = [{c: semplice(d[c]) for c in CAMPI_DOMANDA} for d in domande]
    segnali = [{c: semplice(s[c]) for c in CAMPI_SEGNALE} for s in segnali]
    per_risposta = {d["id_risposta"]: [] for d in domande}
    orfani = []
    for s in segnali:
        if s["id_risposta"] in per_risposta:
            per_risposta[s["id_risposta"]].append(s)
        else:
            orfani.append(s)
    righe = [
        {"tipo_riga": "domanda", **d, "segnali": per_risposta[d["id_risposta"]]}
        for d in domande
    ]
    righe += [{"tipo_riga": "segnale_senza_risposta", **s} for s in orfani]
    return righe


def leggi(conn, parametri: dict) -> tuple[list[dict], list[dict]]:
    """Domande e segnali, come dizionari, in una transazione di sola lettura."""
    from psycopg.rows import dict_row

    with conn.cursor(row_factory=dict_row) as cursore:
        cursore.execute(sql_domande(), parametri)
        domande = cursore.fetchall()
        ids = [d["id_risposta"] for d in domande]
        cursore.execute(sql_segnali(), {**parametri, "ids": ids})
        segnali = cursore.fetchall()
    conn.rollback()
    return domande, segnali


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dal", type=date.fromisoformat)
    parser.add_argument("--al", type=date.fromisoformat)
    parser.add_argument("--ente")
    parser.add_argument("--provenienza")
    parser.add_argument("--uscita", type=Path)
    args = parser.parse_args(argv)

    adesso = datetime.now(UTC).astimezone().strftime("%Y-%m-%d_%H%M%S")
    uscita = uscita_ammessa(args.uscita or CARTELLA_USCITA / f"domande_{adesso}.jsonl")
    parametri = {
        "dal": args.dal,
        "al": args.al,
        "ente": args.ente,
        "provenienza": args.provenienza,
    }

    conn = connetti_lettura()
    try:
        domande, segnali = leggi(conn, parametri)
    finally:
        conn.close()
    righe = righe_esportate(domande, segnali)

    uscita.parent.mkdir(parents=True, exist_ok=True)
    with uscita.open("x", encoding="utf-8") as file:
        for riga in righe:
            file.write(json.dumps(riga, ensure_ascii=False) + "\n")

    orfani = sum(1 for r in righe if r["tipo_riga"] == "segnale_senza_risposta")
    print(f"Domande: {len(domande)}")
    print(f"Segnali: {len(segnali)} (senza risposta esportata: {orfani})")
    print(f"Scritto: ..\\dati-grezzi\\{uscita.relative_to(DATI_GREZZI_DIR.resolve())}")


if __name__ == "__main__":
    main()
