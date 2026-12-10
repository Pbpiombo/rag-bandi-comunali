import os
import sqlite3
import sys

# Il profilo degli interruttori (RAG_PROFILO, src/config.py) si toglie prima
# di ogni import di src: la suite gira sempre con i valori di main, qualunque
# sia l'ambiente della macchina. Un .env non lo può rimettere, perché
# src/config.py legge la variabile prima di load_dotenv.
os.environ.pop("RAG_PROFILO", None)

import pytest  # noqa: E402

import src.config  # noqa: E402
from src.database.schema import DDL, TABELLE_DA_CSV, carica_csv

CON_DATI = "11111111111"
SENZA_DATI = "22222222222"

# I percorsi veri del Chroma e del file dei contesti, letti prima di ogni test
# (FILE_CONTESTI come in src/motore.py)
CHROMA_VERO = src.config.CHROMA_DIR
FILE_CONTESTI_VERO = CHROMA_VERO.parent / "contesti_avvisi.jsonl"
# I pacchetti del progetto in cui la fixture cerca le copie dei due percorsi
MODULI_DEL_PROGETTO = ("src", "scripts", "app", "tests")


@pytest.fixture(autouse=True)
def chroma_isolato(tmp_path_factory, monkeypatch):
    """Nessun test apre il Chroma vero né legge il file dei contesti vero.

    Incidente del 03/12/2026 (docs/piano-fermata-5.md): con gli interruttori
    del ramo di prova accesi, un test ha aperto data/db/chroma. Qui
    CHROMA_DIR e FILE_CONTESTI puntano a una cartella vuota, con la stessa
    forma (db/chroma e db/contesti_avvisi.jsonl), in src.config e in ogni
    modulo già importato che ne tiene una copia con il valore vero. I moduli
    importati durante il test leggono il valore finto da src.config. Non
    copre i valori predefiniti degli argomenti, fissati all'import
    (frammenti_dal_chroma, frammenti_da_copia).
    """
    finta = tmp_path_factory.mktemp("chroma_isolato") / "db"
    finta.mkdir()
    sostituti = {
        "CHROMA_DIR": (CHROMA_VERO, finta / "chroma"),
        "FILE_CONTESTI": (FILE_CONTESTI_VERO, finta / "contesti_avvisi.jsonl"),
    }
    monkeypatch.setattr(src.config, "CHROMA_DIR", finta / "chroma")
    for nome_modulo, modulo in list(sys.modules.items()):
        if nome_modulo.split(".")[0] not in MODULI_DEL_PROGETTO:
            continue
        for nome, (vero, finto) in sostituti.items():
            if getattr(modulo, nome, None) == vero:
                monkeypatch.setattr(modulo, nome, finto)
    return finta


@pytest.fixture
def conn():
    """Un database in memoria con due enti, e la popolazione di uno solo."""
    c = sqlite3.connect(":memory:")
    c.row_factory = sqlite3.Row
    c.execute("PRAGMA foreign_keys = ON")
    c.executescript(DDL)
    c.executemany(
        "INSERT INTO enti (codice_fiscale, nome, tipo, regione, provincia, fonte, verificato_il) "
        "VALUES (?, ?, 'comune', 'Toscana', 'Pistoia', 'prova', '2026-01-01')",
        [(CON_DATI, "Comune con dati"), (SENZA_DATI, "Comune senza dati")],
    )
    c.execute(
        "INSERT INTO popolazione (codice_ente, anno, residenti, fonte) VALUES (?, 2026, 1834, 'prova')",
        (CON_DATI,),
    )
    yield c
    c.close()


@pytest.fixture
def db_su_file(tmp_path, monkeypatch):
    """Un database su file temporaneo, al posto di quello vero.

    Serve al codice che apre la connessione da se' con connetti(), come
    registra() e salva(). Contiene lo schema e le fonti e gli elenchi
    veri, caricati da data/processed: i test leggono le pagine con le
    regole che usa la scansione.
    """
    percorso = tmp_path / "prova.sqlite"
    monkeypatch.setattr("src.database.schema.SQLITE_PATH", percorso)

    c = sqlite3.connect(percorso)
    c.execute("PRAGMA foreign_keys = ON")
    c.executescript(DDL)
    for tabella in ("fonti", "elenchi"):
        carica_csv(c, tabella, TABELLE_DA_CSV[tabella])
    c.close()
    return percorso
