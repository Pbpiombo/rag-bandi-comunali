"""Tappa 7 del 19e, giro 2: la pagina della fetta A, scelta tra candidati.

docs/piano-tappa-7.md, sezioni 1, 2, 5 (T11-T14) e 8. AppTest sull'app
intera, con una catena finta che registra le entrate; database su file
temporaneo (db_su_file di conftest) con i due Pmi. L'interruttore
SELEZIONE_BANDI si accende con monkeypatch su src.config (AppTest riesegue
app.py, che lo rilegge a ogni giro), mai nel file. Nessun modello, nessuna
rete, nessun Postgres.

Doppio clic: AppTest esegue la pagina in modo sincrono e non può far
arrivare due clic dentro la stessa esecuzione. T14b prova la protezione
(segna_scelto chiude la proposta prima della chiamata), non il doppio
clic.
"""

import sqlite3
from datetime import date

import pytest
from streamlit.testing.v1 import AppTest

from src.database import interrogazioni_bandi as ib
from src.selezione_bandi import Proposta, Selezione
from tests.test_interrogazioni_bandi import bando
from tests.test_selezione_bandi import BANDI_DI_PROVA, PMI_50, PMI_EU

DOMANDA = "Il bando Pmi copre le commissioni di garanzia?"
TITOLO_PMI_EU = BANDI_DI_PROVA[PMI_EU]["titolo"]


def esito(risposta: str, **altro) -> dict:
    """Un esito della catena senza numeri nella risposta: la verifica resta neutra."""
    return {
        "domanda": DOMANDA,
        "risposta": risposta,
        "documenti": [],
        "origini": [],
        "decisione": {
            "documenti": False,
            "interrogazioni": [{"nome": "dettaglio_bando"}],
        },
        "esiti_dati": [],
        "stop_reason_risposta": "end_turn",
        **altro,
    }


PRIMA = esito(
    "Prima risposta, sui due bandi.",
    bandi_scelti=(),
    candidati=(PMI_50, PMI_EU),
    selezione_ignorata=False,
)
SECONDA = esito(
    "Seconda risposta, solo sul bando scelto.",
    bandi_scelti=(PMI_EU,),
    candidati=(),
    selezione_ignorata=False,
)
# Dopo la scelta la domanda nomina un altro bando (D5): l'esito riporta di
# nuovo dei candidati, ma il riquadro non si riapre
SECONDA_IGNORATA = esito(
    "Seconda risposta, su un altro bando.",
    bandi_scelti=(),
    candidati=(PMI_50, PMI_EU),
    selezione_ignorata=True,
)


class CatenaRegistrata:
    """Restituisce gli esiti dati, uno per chiamata (l'ultimo si ripete)."""

    def __init__(self, *esiti: dict) -> None:
        self.esiti = esiti
        self.entrate: list = []

    def invoke(self, entrata):
        self.entrate.append(entrata)
        return dict(self.esiti[min(len(self.entrate), len(self.esiti)) - 1])


@pytest.fixture
def db_pmi(db_su_file, monkeypatch):
    c = sqlite3.connect(db_su_file)
    c.execute("PRAGMA foreign_keys = ON")
    for id_bando in (PMI_50, PMI_EU):
        bando(c, id_bando, **BANDI_DI_PROVA[id_bando])
    c.commit()
    c.close()
    monkeypatch.setattr(ib, "_DATA_FISSA", date(2026, 12, 7))
    return db_su_file


def apri(monkeypatch, catena, *, acceso: bool) -> AppTest:
    """L'app intera con la domanda inviata, come app_con_catena di test_pagina_app."""
    import streamlit as st

    import src.chains.rag
    import src.config
    import src.database.enti
    import src.database.repertorio
    from src.config import ENTE_PREDEFINITO

    st.cache_resource.clear()
    monkeypatch.setenv("USA_POSTGRES", "0")
    monkeypatch.setattr(src.config, "SELEZIONE_BANDI", acceso)
    monkeypatch.setattr(src.chains.rag, "costruisci_catena", lambda *_a, **_o: catena)
    monkeypatch.setattr(
        src.database.enti, "elenco_enti", lambda _c: [(ENTE_PREDEFINITO, "Ente")]
    )
    monkeypatch.setattr(src.database.repertorio, "stato_archivio", lambda _c: "")

    pagina = AppTest.from_file("../app/app.py", default_timeout=30)
    pagina.run()
    pagina.text_area[0].input(DOMANDA)
    [chiedi] = [b for b in pagina.button if b.label == "Chiedi"]
    chiedi.click().run()
    assert not pagina.exception, pagina.exception
    return pagina


def elementi(nodo, uscita: list) -> list:
    """Gli elementi della pagina in ordine: (tipo, etichetta o valore)."""
    figli = getattr(nodo, "children", None)
    if isinstance(figli, dict):
        uscita.append(("blocco", getattr(nodo, "type", "")))
        for k in sorted(figli):
            elementi(figli[k], uscita)
        return uscita
    valore = getattr(nodo, "label", None)
    if valore is None:
        valore = getattr(nodo, "value", None)
    uscita.append((nodo.type, str(valore)))
    return uscita


def clic_su_un_esempio(pagina: AppTest) -> None:
    """Un clic su un tasto che non chiama la catena: la pagina si riesegue."""
    pagina.button[0].click().run()
    assert not pagina.exception, pagina.exception


def mostrati_nella_pagina(pagina: AppTest) -> list[str]:
    return [str(e.value) for e in [*pagina.markdown, *pagina.info, *pagina.caption]]


def tasti_del_riquadro(pagina: AppTest) -> list[str]:
    return [
        b.key
        for b in pagina.button
        if b.key and (b.key.startswith("scegli_bando_") or b.key == "nessuno_dei_bandi")
    ]


# --- T11: interruttore spento, la pagina di oggi ---

# Gli elementi della pagina ricavati dal codice di app/app.py del commit
# 43ed554 (09/12/2026), prima delle modifiche del giro 2, con la stessa
# catena finta: risposta dopo "Chiedi", poi dopo il clic su un esempio
_ESEMPI = [
    ("blocco", "main"),
    ("title", "Assistente per la programmazione territoriale"),
    (
        "caption",
        (
            "Risponde solo sulla base dei documenti e dei dati in archivio, "
            "citando la fonte di ogni dato."
        ),
    ),
    ("markdown", "###### Esempi"),
    ("blocco", "flex_container"),
    ("blocco", "column"),
    ("button", "Quali bandi sono aperti per il Comune?"),
    ("blocco", "column"),
    ("button", "Quali bandi per il Comune scadono nei prossimi 30 giorni?"),
    ("blocco", "column"),
    (
        "button",
        (
            "Chi può partecipare a Sport Missione Comune e qual è il mutuo massimo "
            "per un piccolo comune?"
        ),
    ),
    ("blocco", "column"),
    ("button", "Quali bandi aperti ci sono per le imprese turistiche?"),
    ("blocco", "flex_container"),
    ("blocco", "column"),
    ("button", "Ci sono contributi aperti per le aziende agricole e forestali?"),
    ("blocco", "column"),
    ("button", "Qual è il costo massimo giornaliero per un incarico professionale?"),
    ("blocco", "column"),
    (
        "button",
        "Quanti abitanti ha il Comune e come è cambiata la popolazione dal 2019?",
    ),
    ("blocco", "column"),
    ("text_area", "Domanda"),
    ("button", "Chiedi"),
]
RIFERIMENTO_DOPO_CHIEDI = [
    *_ESEMPI,
    ("caption", "interrogazioni: dettaglio_bando"),
    ("blocco", "flex_container"),
    ("blocco", "column"),
    ("markdown", "#### Risposta"),
    ("markdown", "Prima risposta, sui due bandi."),
    ("divider", "---"),
    ("markdown", "#### Verifica"),
    ("caption", "Nessun dato numerico da verificare in questa risposta."),
    (
        "caption",
        (
            "Il controllo riguarda numeri, date, importi e atti: dice se compaiono "
            "nella fonte citata, non se la risposta è completa."
        ),
    ),
    ("blocco", "column"),
    ("markdown", "#### Fonti"),
]
RIFERIMENTO_DOPO_ESEMPIO = _ESEMPI


def test_t11_interruttore_spento_la_pagina_e_quella_di_oggi(db_pmi, monkeypatch):
    # l'esito porta dei candidati: a interruttore spento non contano
    catena = CatenaRegistrata(PRIMA)
    pagina = apri(monkeypatch, catena, acceso=False)
    assert elementi(pagina.main, []) == RIFERIMENTO_DOPO_CHIEDI
    assert sorted(pagina.session_state.filtered_state) == ["domanda"]
    clic_su_un_esempio(pagina)
    assert elementi(pagina.main, []) == RIFERIMENTO_DOPO_ESEMPIO
    assert sorted(pagina.session_state.filtered_state) == ["domanda"]
    assert catena.entrate == [DOMANDA]


# --- T12: la scelta di un bando ---


def test_t12_riquadro_e_scelta_di_un_bando(db_pmi, monkeypatch):
    from app.app import DOMANDA_RIQUADRO, RIGA_BANDO_SCELTO

    catena = CatenaRegistrata(PRIMA, SECONDA)
    pagina = apri(monkeypatch, catena, acceso=True)

    assert tasti_del_riquadro(pagina) == [
        f"scegli_bando_{PMI_50}",
        f"scegli_bando_{PMI_EU}",
        "nessuno_dei_bandi",
    ]
    mostrati = mostrati_nella_pagina(pagina)
    assert f"**{DOMANDA_RIQUADRO}**" in mostrati
    # le parole che distinguono i due titoli in grassetto
    assert any("**commissioni**" in t for t in mostrati)
    assert any("**costi**" in t and "**Blending**" in t for t in mostrati)
    assert sum(t.startswith("fonte: ") for t in mostrati) == 2
    assert sum(t.startswith("[Pagina del bando](<") for t in mostrati) == 2
    assert "Prima risposta, sui due bandi." in mostrati

    pagina.button(key=f"scegli_bando_{PMI_EU}").click().run()
    assert not pagina.exception, pagina.exception

    assert catena.entrate == [
        DOMANDA,
        {
            "domanda": DOMANDA,
            "bandi_scelti": (PMI_EU,),
            "proposti": (PMI_50, PMI_EU),
        },
    ]
    assert [i.value for i in pagina.info] == [
        RIGA_BANDO_SCELTO.format(titolo=TITOLO_PMI_EU)
    ]
    mostrati = mostrati_nella_pagina(pagina)
    assert "Seconda risposta, solo sul bando scelto." in mostrati
    assert "Prima risposta, sui due bandi." not in mostrati
    assert tasti_del_riquadro(pagina) == []
    assert pagina.session_state["selezione_bandi"].proposta.esito == "scelto"


def test_t12_dopo_una_scelta_il_riquadro_non_si_riapre(db_pmi, monkeypatch):
    from app.app import RIGA_BANDO_SCELTO, RIGA_SELEZIONE_IGNORATA

    catena = CatenaRegistrata(PRIMA, SECONDA_IGNORATA)
    pagina = apri(monkeypatch, catena, acceso=True)
    pagina.button(key=f"scegli_bando_{PMI_EU}").click().run()
    assert not pagina.exception, pagina.exception

    # l'esito riporta dei candidati, ma la proposta è già "scelto"
    assert tasti_del_riquadro(pagina) == []
    assert [i.value for i in pagina.info] == [RIGA_SELEZIONE_IGNORATA]
    assert not any(
        RIGA_BANDO_SCELTO.split(":")[0] in t for t in mostrati_nella_pagina(pagina)
    )
    assert "Seconda risposta, su un altro bando." in mostrati_nella_pagina(pagina)
    clic_su_un_esempio(pagina)
    assert tasti_del_riquadro(pagina) == []
    assert len(catena.entrate) == 2


# --- T13: "Nessuno di questi" ---


def test_t13_nessuno_di_questi(db_pmi, monkeypatch):
    catena = CatenaRegistrata(PRIMA, SECONDA)
    pagina = apri(monkeypatch, catena, acceso=True)
    pagina.button(key="nessuno_dei_bandi").click().run()
    assert not pagina.exception, pagina.exception

    assert catena.entrate == [DOMANDA]
    assert tasti_del_riquadro(pagina) == []
    assert "Prima risposta, sui due bandi." in mostrati_nella_pagina(pagina)
    assert list(pagina.info) == []
    assert pagina.session_state["selezione_bandi"].proposta.esito == "nessuno"
    # il riquadro non si riapre alla riesecuzione
    clic_su_un_esempio(pagina)
    assert tasti_del_riquadro(pagina) == []
    assert "Prima risposta, sui due bandi." in mostrati_nella_pagina(pagina)
    assert catena.entrate == [DOMANDA]


# --- T14: una riesecuzione non richiama la catena ---


def test_t14_un_clic_qualsiasi_non_richiama_la_catena(db_pmi, monkeypatch):
    catena = CatenaRegistrata(PRIMA, SECONDA)
    pagina = apri(monkeypatch, catena, acceso=True)
    clic_su_un_esempio(pagina)
    clic_su_un_esempio(pagina)

    assert catena.entrate == [DOMANDA]
    assert "Prima risposta, sui due bandi." in mostrati_nella_pagina(pagina)
    assert tasti_del_riquadro(pagina) == [
        f"scegli_bando_{PMI_50}",
        f"scegli_bando_{PMI_EU}",
        "nessuno_dei_bandi",
    ]


# --- T14b: la protezione dal doppio clic (non il doppio clic) ---


def test_t14b_la_proposta_si_chiude_una_volta_sola():
    from app.app import CHIAVE_SELEZIONE, segna_scelto

    stato = {CHIAVE_SELEZIONE: Selezione("ente", proposta=Proposta("d", ("a", "b")))}
    assert segna_scelto(stato, "b") is True
    assert stato[CHIAVE_SELEZIONE].proposta.esito == "scelto"
    # il secondo clic trova la proposta chiusa: nessuna seconda chiamata
    assert segna_scelto(stato, "b") is False
    assert segna_scelto(stato, "a") is False
    # un bando fuori dalla proposta non la chiude
    stato = {CHIAVE_SELEZIONE: Selezione("ente", proposta=Proposta("d", ("a", "b")))}
    assert segna_scelto(stato, "c") is False
    assert stato[CHIAVE_SELEZIONE].proposta.esito == "aperta"
    assert segna_scelto({}, "a") is False
