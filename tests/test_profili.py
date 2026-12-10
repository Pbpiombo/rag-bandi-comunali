"""Profili degli interruttori (giro F1, docs/piano-verso-la-demo.md, parte F).

Una sola variabile d'ambiente, RAG_PROFILO, sceglie un profilo di
src/config.py (PROFILI). Senza profilo, o con un valore non riconosciuto,
gli interruttori valgono come su main. I test che leggono l'ambiente lo
fanno in un sottoprocesso con un ambiente costruito qui: non dipendono
dalle variabili della macchina.
"""

import json
import logging
import os
import subprocess
import sys
from pathlib import Path

import pytest

import src.config
from src import registro_domande as rd

RADICE = Path(__file__).resolve().parents[1]

# I valori di main al 10/12/2026, senza profilo
VALORI_DI_MAIN = {
    "ORDINE_C_LR": False,
    "MOTORE_SU_POSTGRES": False,
    "FILTRO_PER_BANDO": False,
    "SPOSTAMENTI_VICINI": (),
    "AVVISO_PROTOTIPO": False,
    "DIAGNOSI_ONLINE": False,
    "PROVA_ORDINI": False,
    "SELEZIONE_BANDI": False,
    "SALVA_DOMANDE": False,
}

# I valori del ramo prova-fermata-5 al 10/12/2026, letti da
# git show prova-fermata-5:src/config.py e scritti qui uno per uno
VALORI_DEL_RAMO = {
    "ORDINE_C_LR": True,
    "MOTORE_SU_POSTGRES": True,
    "FILTRO_PER_BANDO": True,
    "SPOSTAMENTI_VICINI": (-1, 1),
    "AVVISO_PROTOTIPO": True,
    "DIAGNOSI_ONLINE": True,
    "PROVA_ORDINI": False,
    "SELEZIONE_BANDI": True,
    "SALVA_DOMANDE": True,
}

SOLA_PROVA = ("DIAGNOSI_ONLINE", "PROVA_ORDINI")

VALORI_SBAGLIATI = (
    "",
    " ",
    "Prova",
    "PROVA",
    " prova",
    "prova ",
    "prova\n",
    "Ufficiale",
    "ufficiale ",
    "demo",
    "1",
    "true",
)

# Il codice del sottoprocesso: importa src.config e stampa profilo e valori.
# PRIMA, se c'è, si esegue prima dell'import (per simulare un .env).
IMPORTA = """
import json, sys
sys.path.insert(0, {radice!r})
{prima}
import src.config as c
valori = {{n: getattr(c, n) for n in c.INTERRUTTORI_DEI_PROFILI}}
valori = {{n: list(v) if isinstance(v, tuple) else v for n, v in valori.items()}}
print(json.dumps({{"profilo": c.PROFILO, "valori": valori}}))
"""


def importa_config(profilo: str | None, prima: str = "") -> tuple[dict, str]:
    """Profilo e valori di src.config in un processo nuovo, e il suo stderr.

    L'ambiente è quello del processo dei test senza RAG_PROFILO, con una
    chiave finta del modello; RAG_PROFILO solo se profilo non è None.
    """
    ambiente = {k: v for k, v in os.environ.items() if k != "RAG_PROFILO"}
    ambiente["ANTHROPIC_API_KEY"] = "chiave-finta-test-profili"
    if profilo is not None:
        ambiente["RAG_PROFILO"] = profilo
    codice = IMPORTA.format(radice=str(RADICE), prima=prima)
    esito = subprocess.run(
        [sys.executable, "-I", "-X", "utf8", "-c", codice],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=RADICE,
        env=ambiente,
        check=True,
        timeout=60,
    )
    uscita = json.loads(esito.stdout.strip().splitlines()[-1])
    valori = {
        n: tuple(v) if isinstance(v, list) else v for n, v in uscita["valori"].items()
    }
    return {"profilo": uscita["profilo"], "valori": valori}, esito.stderr


# --- T1: senza profilo, i valori di main ---


def test_senza_profilo_i_valori_di_main():
    letto, errori = importa_config(None)
    assert letto == {"profilo": None, "valori": VALORI_DI_MAIN}
    assert "RAG_PROFILO" not in errori


def test_gli_interruttori_dei_profili_sono_quelli_di_main():
    assert set(src.config.INTERRUTTORI_DEI_PROFILI) == set(VALORI_DI_MAIN)
    assert "FILTRO_SUI_GEMELLI" not in src.config.INTERRUTTORI_DEI_PROFILI


# --- T2: il profilo prova è il ramo, valore per valore ---


@pytest.mark.parametrize("nome", sorted(VALORI_DEL_RAMO))
def test_profilo_prova_uguale_al_ramo(nome):
    assert src.config.PROFILI["prova"][nome] == VALORI_DEL_RAMO[nome]


def test_import_con_profilo_prova_da_i_valori_del_ramo():
    letto, _ = importa_config("prova")
    assert letto == {"profilo": "prova", "valori": VALORI_DEL_RAMO}


# --- T3: un profilo sconosciuto non accende niente e lascia la riga ---


@pytest.mark.parametrize("valore", VALORI_SBAGLIATI)
def test_profilo_non_riconosciuto(valore, caplog):
    with caplog.at_level(logging.WARNING, logger="src.config"):
        assert src.config.scegli_profilo(valore) is None
    righe = [r.getMessage() for r in caplog.records if r.name == "src.config"]
    assert len(righe) == 1
    assert "profilo non riconosciuto" in righe[0]
    if valore.strip():
        assert valore.strip() not in righe[0]


def test_senza_variabile_nessuna_riga(caplog):
    with caplog.at_level(logging.WARNING, logger="src.config"):
        assert src.config.scegli_profilo(None) is None
    assert not [r for r in caplog.records if r.name == "src.config"]


@pytest.mark.parametrize("valore", ["Prova", "prova ", ""])
def test_import_con_profilo_sbagliato_da_i_valori_di_main(valore):
    letto, errori = importa_config(valore)
    assert letto == {"profilo": None, "valori": VALORI_DI_MAIN}
    assert "profilo non riconosciuto" in errori
    if valore.strip():
        assert valore.strip() not in errori


# --- T4: il profilo ufficiale ---


def test_profilo_ufficiale_spegne_gli_interruttori_di_sola_prova():
    ufficiale = src.config.PROFILI["ufficiale"]
    for nome in SOLA_PROVA:
        assert ufficiale[nome] is False, nome
    for nome in set(VALORI_DI_MAIN) - set(SOLA_PROVA):
        assert ufficiale[nome] == VALORI_DEL_RAMO[nome], nome
        assert ufficiale[nome] not in (False, ()), nome


def test_import_con_profilo_ufficiale():
    letto, _ = importa_config("ufficiale")
    assert letto["profilo"] == "ufficiale"
    assert letto["valori"] == dict(src.config.PROFILI["ufficiale"])


# --- T5: ogni profilo ha tutti gli interruttori, con il tipo di main ---


@pytest.mark.parametrize("profilo", sorted(src.config.PROFILI))
def test_profilo_completo_e_con_i_tipi_di_main(profilo):
    valori = src.config.PROFILI[profilo]
    assert set(valori) == set(VALORI_DI_MAIN)
    for nome, valore in valori.items():
        assert type(valore) is type(VALORI_DI_MAIN[nome]), nome


def test_solo_i_profili_previsti():
    assert set(src.config.PROFILI) == {"prova", "ufficiale"}


# --- T6: un .env non sceglie il profilo ---


def test_un_env_non_sceglie_il_profilo():
    # load_dotenv sostituito da una funzione che fa quello che farebbe un .env
    # con RAG_PROFILO=prova
    prima = (
        "import os, dotenv\n"
        "def finto(*_a, **_o):\n"
        "    os.environ['RAG_PROFILO'] = 'prova'\n"
        "    return True\n"
        "dotenv.load_dotenv = finto"
    )
    letto, _ = importa_config(None, prima=prima)
    assert letto == {"profilo": None, "valori": VALORI_DI_MAIN}


# --- T7: la suite gira senza profilo ---


def test_la_suite_gira_senza_profilo():
    assert src.config.PROFILO is None
    for nome, valore in VALORI_DI_MAIN.items():
        assert getattr(src.config, nome) == valore, nome


# --- T8: il profilo nelle versioni del registro delle domande ---


def test_profilo_nelle_versioni(monkeypatch):
    assert rd.configurazione()["profilo"] is None
    monkeypatch.setattr(src.config, "PROFILO", "prova")
    assert rd.configurazione()["profilo"] == "prova"


# --- T9: la riga all'avvio con un profilo riconosciuto ---


@pytest.mark.parametrize("profilo", sorted(src.config.PROFILI))
def test_riga_all_avvio_con_il_profilo(profilo):
    _, errori = importa_config(profilo)
    attesa = src.config.riga_del_profilo(profilo)
    assert attesa in errori.splitlines()
    for nome, valore in src.config.PROFILI[profilo].items():
        assert f"{nome}={valore!r}" in attesa


def test_riga_del_profilo_solo_nomi_e_valori():
    assert src.config.riga_del_profilo("prova") == (
        "RAG_PROFILO=prova: ORDINE_C_LR=True, MOTORE_SU_POSTGRES=True, "
        "FILTRO_PER_BANDO=True, SPOSTAMENTI_VICINI=(-1, 1), "
        "AVVISO_PROTOTIPO=True, DIAGNOSI_ONLINE=True, PROVA_ORDINI=False, "
        "SELEZIONE_BANDI=True, SALVA_DOMANDE=True"
    )
