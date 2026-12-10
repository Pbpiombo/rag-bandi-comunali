"""Il registro dei PDF degli avvisi non arriva all'app (giro A2, 10/12/2026).

data/processed/documenti_bandi.csv dice che cosa carica_avvisi caricherà;
che un bando abbia l'avviso in archivio lo decide solo l'archivio che l'app
legge (bandi_con_avvisi sui metadati dei frammenti, src/recupero_documenti.py).
Così registrare un file senza averlo caricato non cambia l'app: nessun file
di src/ o app/ nomina il registro o il suo script, tranne il nome nella
costante CSV_FUORI_DATABASE di src/database/schema.py (copia congelata dei
CSV, nessuna lettura).
"""

import re
from pathlib import Path

RADICE = Path(__file__).resolve().parents[1]
SEGNI = re.compile(r"documenti_bandi|registra_avvisi")
# Le sole righe ammesse: il nome nella costante e il suo commento
AMMESSE = {
    (
        "src/database/schema.py",
        'CSV_FUORI_DATABASE = ("testo_ricerca", "documenti_bandi")',
    ),
    (
        "src/database/schema.py",
        "# documenti_bandi: il registro dei PDF degli avvisi scaricati, una riga per",
    ),
    (
        "src/database/schema.py",
        "# impronta del file (passo 19, scripts/ingestione/registra_avvisi.py).",
    ),
}


def righe_che_nominano_il_registro() -> list[tuple[str, str]]:
    trovate = []
    for cartella in ("src", "app"):
        for percorso in sorted((RADICE / cartella).rglob("*.py")):
            relativo = percorso.relative_to(RADICE).as_posix()
            for riga in percorso.read_text(encoding="utf-8").splitlines():
                if SEGNI.search(riga):
                    trovate.append((relativo, riga.strip()))
    return trovate


def test_ne_src_ne_app_leggono_il_registro_degli_avvisi():
    assert set(righe_che_nominano_il_registro()) <= AMMESSE


def test_la_guardia_vede_le_righe_ammesse():
    # se la costante cambiasse posto o forma, la guardia non guarderebbe più niente
    assert set(righe_che_nominano_il_registro()) == AMMESSE
