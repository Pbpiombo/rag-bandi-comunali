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
from dataclasses import replace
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


# --- Giro 3, fetta B: selezione da un elenco (T15-T17, decisione 18) ---
#
# Il tasto "Seleziona" o "Selezionato · Togli" al posto della casella
# (decisione 17 del 09/12/2026): l'unica fonte è la Selezione in sessione.

CULTURA, SPORT = "cultura-2026", "sport-2026"
ELENCATI = (PMI_50, PMI_EU, CULTURA, SPORT)


def esito_con_elenco(risposta: str, ids=ELENCATI, **altro) -> dict:
    """Un esito con un blocco di dati che elenca i bandi dati, tutti citati."""
    from src.database.modelli import Risultato, VoceBando
    from tests.test_interrogazioni_bandi import BASE

    voci = [
        VoceBando(
            f"riga {i}",
            "prova",
            titolo=BANDI_DI_PROVA[i]["titolo"],
            url=BASE + i,
            id_bando=i,
        )
        for i in ids
    ]
    testo = "\n".join(f"[#{k}] riga {i}" for k, i in enumerate(ids, start=1))
    citazioni = " ".join(f"[D1.{k}]" for k in range(1, len(ids) + 1))
    valori = {
        "bandi_scelti": (),
        "candidati": (),
        "selezione_ignorata": False,
        **altro,
    }
    return esito(
        f"{risposta} {citazioni}",
        esiti_dati=[("bandi_per_tema", Risultato(testo, voci=voci))],
        **valori,
    )


ELENCO = esito_con_elenco("Elenco dei bandi.")
SUI_SELEZIONATI = esito_con_elenco(
    "Risposta sui selezionati.",
    ids=(PMI_50, PMI_EU),
    bandi_scelti=(PMI_50, PMI_EU),
    filtro_bando=[PMI_50, PMI_EU],
)
SUI_SELEZIONATI_SENZA_FILTRO = esito_con_elenco(
    "Risposta sui selezionati, senza filtro.",
    ids=(PMI_50, CULTURA),
    bandi_scelti=(PMI_50, CULTURA),
    filtro_bando=None,
)
# D5 con dei selezionati: la domanda nomina un altro bando, che ha un gemello
IGNORATA_CON_CANDIDATI = esito(
    "Risposta sul bando nominato.",
    bandi_scelti=(),
    candidati=(PMI_50, PMI_EU),
    selezione_ignorata=True,
    filtro_bando=None,
)
IGNORATA_SENZA_CANDIDATI = esito(
    "Risposta sul bando nominato, senza gemelli.",
    bandi_scelti=(),
    candidati=(),
    selezione_ignorata=True,
    filtro_bando=None,
)


@pytest.fixture
def db_tutti(db_su_file, monkeypatch):
    c = sqlite3.connect(db_su_file)
    c.execute("PRAGMA foreign_keys = ON")
    for id_bando, campi in BANDI_DI_PROVA.items():
        bando(c, id_bando, **campi)
    c.commit()
    c.close()
    monkeypatch.setattr(ib, "_DATA_FISSA", date(2026, 12, 7))
    return db_su_file


def chiedi(pagina: AppTest) -> None:
    [tasto] = [b for b in pagina.button if b.label == "Chiedi"]
    tasto.click().run()
    assert not pagina.exception, pagina.exception


def clic(pagina: AppTest, chiave: str) -> None:
    pagina.button(key=chiave).click().run()
    assert not pagina.exception, pagina.exception


def selezionati(pagina: AppTest) -> tuple:
    selezione = pagina.session_state["selezione_bandi"]
    return selezione.bandi


def chiavi(pagina: AppTest, inizio: str) -> list[str]:
    return [b.key for b in pagina.button if b.key and b.key.startswith(inizio)]


def intestazione(n: int) -> str:
    from app.app import TITOLO_SELEZIONATI

    return f"**{TITOLO_SELEZIONATI.format(n=n, massimo=3)}**"


def test_t15a_tasto_seleziona_sui_bandi_citati(db_tutti, monkeypatch):
    from app.app import RIGA_PROSSIME_DOMANDE, TASTO_SELEZIONA, TASTO_SELEZIONATO

    catena = CatenaRegistrata(ELENCO)
    pagina = apri(monkeypatch, catena, acceso=True)
    assert chiavi(pagina, "seleziona_bando_") == [
        f"seleziona_bando_{i}" for i in ELENCATI
    ]
    assert {pagina.button(key=f"seleziona_bando_{i}").label for i in ELENCATI} == {
        TASTO_SELEZIONA
    }
    assert intestazione(1) not in mostrati_nella_pagina(pagina)

    clic(pagina, f"seleziona_bando_{PMI_50}")
    # nessuna chiamata, la risposta resta
    assert catena.entrate == [DOMANDA]
    mostrati = mostrati_nella_pagina(pagina)
    assert any(t.startswith("Elenco dei bandi.") for t in mostrati)
    assert selezionati(pagina) == (PMI_50,)
    assert pagina.session_state["selezione_bandi"].origine == {PMI_50: "elenco"}
    assert intestazione(1) in mostrati
    assert RIGA_PROSSIME_DOMANDE in mostrati
    assert chiavi(pagina, "togli_bando_") == [f"togli_bando_{PMI_50}"]
    # accanto al bando selezionato il tasto per toglierlo
    assert pagina.button(key=f"togli_citato_{PMI_50}").label == TASTO_SELEZIONATO
    assert chiavi(pagina, "seleziona_bando_") == [
        f"seleziona_bando_{i}" for i in ELENCATI if i != PMI_50
    ]


def test_t15b_chiedi_con_dei_selezionati(db_tutti, monkeypatch):
    from app.app import RIGA_BANDI_SELEZIONATI, RIGA_NON_RISTRETTI

    catena = CatenaRegistrata(ELENCO, SUI_SELEZIONATI)
    pagina = apri(monkeypatch, catena, acceso=True)
    clic(pagina, f"seleziona_bando_{PMI_50}")
    clic(pagina, f"seleziona_bando_{PMI_EU}")
    chiedi(pagina)

    assert catena.entrate == [
        DOMANDA,
        {"domanda": DOMANDA, "bandi_scelti": (PMI_50, PMI_EU)},
    ]
    titoli = "; ".join(BANDI_DI_PROVA[i]["titolo"] for i in (PMI_50, PMI_EU))
    assert [i.value for i in pagina.info] == [
        RIGA_BANDI_SELEZIONATI.format(titoli=titoli)
    ]
    # filtro applicato: nessuna riga sui documenti non ristretti
    assert RIGA_NON_RISTRETTI not in mostrati_nella_pagina(pagina)
    # "Chiedi" svuota solo la proposta: i selezionati restano (decisione 14)
    assert selezionati(pagina) == (PMI_50, PMI_EU)
    assert pagina.session_state["selezione_bandi"].proposta is None
    assert intestazione(2) in mostrati_nella_pagina(pagina)
    # e valgono anche per la domanda dopo
    chiedi(pagina)
    assert catena.entrate[-1] == {"domanda": DOMANDA, "bandi_scelti": (PMI_50, PMI_EU)}


def test_t15c_togli_e_togli_tutti(db_tutti, monkeypatch):
    catena = CatenaRegistrata(ELENCO)
    pagina = apri(monkeypatch, catena, acceso=True)
    for i in (PMI_50, PMI_EU, CULTURA):
        clic(pagina, f"seleziona_bando_{i}")
    assert selezionati(pagina) == (PMI_50, PMI_EU, CULTURA)

    clic(pagina, f"togli_bando_{PMI_EU}")
    assert selezionati(pagina) == (PMI_50, CULTURA)
    # "Selezionato · Togli" accanto al bando citato
    clic(pagina, f"togli_citato_{CULTURA}")
    assert selezionati(pagina) == (PMI_50,)
    assert pagina.session_state["selezione_bandi"].origine == {PMI_50: "elenco"}
    clic(pagina, f"seleziona_bando_{SPORT}")
    clic(pagina, "togli_tutti_i_bandi")
    assert selezionati(pagina) == ()
    assert chiavi(pagina, "togli_bando_") == []
    assert not any(
        t.startswith("**Bandi selezionati") for t in mostrati_nella_pagina(pagina)
    )
    # nessuna chiamata per i clic; la risposta resta
    assert catena.entrate == [DOMANDA]
    assert any(t.startswith("Elenco dei bandi.") for t in mostrati_nella_pagina(pagina))
    # senza selezionati "Chiedi" passa la domanda, come prima
    chiedi(pagina)
    assert catena.entrate == [DOMANDA, DOMANDA]


def test_t15d_a_tetto_raggiunto_seleziona_spento(db_tutti, monkeypatch):
    from app.app import RIGA_TETTO

    catena = CatenaRegistrata(ELENCO)
    pagina = apri(monkeypatch, catena, acceso=True)
    for i in (PMI_50, PMI_EU):
        clic(pagina, f"seleziona_bando_{i}")
    assert not pagina.button(key=f"seleziona_bando_{CULTURA}").disabled
    assert RIGA_TETTO not in mostrati_nella_pagina(pagina)
    clic(pagina, f"seleziona_bando_{CULTURA}")

    assert selezionati(pagina) == (PMI_50, PMI_EU, CULTURA)
    assert intestazione(3) in mostrati_nella_pagina(pagina)
    assert pagina.button(key=f"seleziona_bando_{SPORT}").disabled
    assert RIGA_TETTO in mostrati_nella_pagina(pagina)
    # togliendone uno il tasto si riaccende
    clic(pagina, f"togli_bando_{PMI_EU}")
    assert not pagina.button(key=f"seleziona_bando_{SPORT}").disabled
    assert RIGA_TETTO not in mostrati_nella_pagina(pagina)


def test_t15e_d5_con_dei_selezionati(db_tutti, monkeypatch):
    from app.app import RIGA_ALTRO_BANDO, RIGA_NON_RISTRETTI

    catena = CatenaRegistrata(ELENCO, IGNORATA_SENZA_CANDIDATI)
    pagina = apri(monkeypatch, catena, acceso=True)
    clic(pagina, f"seleziona_bando_{CULTURA}")
    chiedi(pagina)

    assert catena.entrate[-1] == {"domanda": DOMANDA, "bandi_scelti": (CULTURA,)}
    assert [i.value for i in pagina.info] == [RIGA_ALTRO_BANDO]
    assert RIGA_NON_RISTRETTI not in mostrati_nella_pagina(pagina)
    # i selezionati restano, e il riquadro della scelta non compare
    assert selezionati(pagina) == (CULTURA,)
    assert tasti_del_riquadro(pagina) == []


def test_t15e_riquadro_dopo_d5_porta_solo_il_bando_scelto(db_tutti, monkeypatch):
    from app.app import RIGA_BANDO_SCELTO

    catena = CatenaRegistrata(ELENCO, IGNORATA_CON_CANDIDATI, SECONDA)
    pagina = apri(monkeypatch, catena, acceso=True)
    clic(pagina, f"seleziona_bando_{CULTURA}")
    chiedi(pagina)
    # D5 e candidati: il riquadro della scelta compare, i selezionati restano
    assert tasti_del_riquadro(pagina) == [
        f"scegli_bando_{PMI_50}",
        f"scegli_bando_{PMI_EU}",
        "nessuno_dei_bandi",
    ]
    assert selezionati(pagina) == (CULTURA,)

    clic(pagina, f"scegli_bando_{PMI_EU}")
    # la chiamata porta solo il bando scelto e i proposti, senza i selezionati
    assert catena.entrate[-1] == {
        "domanda": DOMANDA,
        "bandi_scelti": (PMI_EU,),
        "proposti": (PMI_50, PMI_EU),
    }
    assert [i.value for i in pagina.info] == [
        RIGA_BANDO_SCELTO.format(titolo=TITOLO_PMI_EU)
    ]
    # D2: il bando scelto entra tra i selezionati
    assert selezionati(pagina) == (CULTURA, PMI_EU)


def test_t15f_la_scelta_dal_riquadro_entra_tra_i_selezionati(db_pmi, monkeypatch):
    catena = CatenaRegistrata(PRIMA, SECONDA)
    pagina = apri(monkeypatch, catena, acceso=True)
    clic(pagina, f"scegli_bando_{PMI_EU}")

    selezione = pagina.session_state["selezione_bandi"]
    assert selezione.bandi == (PMI_EU,)
    assert selezione.origine == {PMI_EU: "scelta tra candidati"}
    assert intestazione(1) in mostrati_nella_pagina(pagina)
    assert chiavi(pagina, "togli_bando_") == [f"togli_bando_{PMI_EU}"]


def test_t15f_con_la_selezione_piena_la_scelta_non_entra(db_tutti, monkeypatch):
    from app.app import RIGA_BANDO_SCELTO, RIGA_TETTO

    catena = CatenaRegistrata(ELENCO, IGNORATA_CON_CANDIDATI, SECONDA)
    pagina = apri(monkeypatch, catena, acceso=True)
    for i in (CULTURA, SPORT, PMI_50):
        clic(pagina, f"seleziona_bando_{i}")
    chiedi(pagina)
    clic(pagina, f"scegli_bando_{PMI_EU}")

    # la risposta è sul bando scelto, che non entra tra i selezionati
    assert catena.entrate[-1] == {
        "domanda": DOMANDA,
        "bandi_scelti": (PMI_EU,),
        "proposti": (PMI_50, PMI_EU),
    }
    assert [i.value for i in pagina.info] == [
        RIGA_BANDO_SCELTO.format(titolo=TITOLO_PMI_EU)
    ]
    assert selezionati(pagina) == (CULTURA, SPORT, PMI_50)
    assert RIGA_TETTO in mostrati_nella_pagina(pagina)


# --- T16: cambio di ente ---


def test_t16_cambio_di_ente_la_selezione_resta(db_tutti, monkeypatch):
    # Giro 4: la decisione nuova sostituisce D4, la selezione non si svuota
    import src.database.enti
    from app.app import RIGA_CAMBIO_ENTE
    from src.config import ENTE_PREDEFINITO

    altro = "99999999999"
    catena = CatenaRegistrata(ELENCO)
    pagina = apri(monkeypatch, catena, acceso=True)
    monkeypatch.setattr(
        src.database.enti,
        "elenco_enti",
        lambda _c: [(ENTE_PREDEFINITO, "Ente"), (altro, "Altro ente")],
    )
    pagina.run()
    clic(pagina, f"seleziona_bando_{PMI_50}")
    assert selezionati(pagina) == (PMI_50,)
    assert pagina.session_state["selezione_bandi"].ente == ENTE_PREDEFINITO

    pagina.selectbox[0].select(altro).run()
    assert not pagina.exception, pagina.exception
    assert [i.value for i in pagina.info] == [
        RIGA_CAMBIO_ENTE.format(nome="Altro ente")
    ]
    # i selezionati restano, con l'ente nuovo; la risposta di prima sparisce
    selezione = pagina.session_state["selezione_bandi"]
    assert selezione.bandi == (PMI_50,)
    assert selezione.origine == {PMI_50: "elenco"}
    assert selezione.ente == altro
    assert selezione.proposta is None
    assert chiavi(pagina, "togli_bando_") == [f"togli_bando_{PMI_50}"]
    assert not any(
        t.startswith("Elenco dei bandi.") for t in mostrati_nella_pagina(pagina)
    )
    assert "ultimo_esito" not in pagina.session_state
    # la domanda dopo porta i bandi selezionati, e la riga non ricompare
    chiedi(pagina)
    assert catena.entrate == [
        DOMANDA,
        {"domanda": DOMANDA, "bandi_scelti": (PMI_50,)},
    ]
    assert not any(i.value.startswith("Hai cambiato ente") for i in pagina.info)


# --- T17: due pagine, due selezioni ---


def test_t17_la_selezione_di_una_pagina_non_compare_nell_altra(db_tutti, monkeypatch):
    catena = CatenaRegistrata(ELENCO)
    prima = apri(monkeypatch, catena, acceso=True)
    clic(prima, f"seleziona_bando_{PMI_50}")
    assert selezionati(prima) == (PMI_50,)

    # una seconda sessione, con la stessa catena in cache (non si svuota)
    seconda = AppTest.from_file("../app/app.py", default_timeout=30)
    seconda.run()
    assert chiavi(seconda, "togli_bando_") == []
    seconda.text_area[0].input(DOMANDA)
    chiedi(seconda)
    assert catena.entrate == [DOMANDA, DOMANDA]
    assert "selezione_bandi" not in seconda.session_state
    assert chiavi(seconda, "togli_citato_") == []
    # la prima resta com'era
    clic(prima, f"seleziona_bando_{PMI_EU}")
    assert selezionati(prima) == (PMI_50, PMI_EU)


# --- Decisione 18: i documenti non ristretti ai bandi scelti ---


def test_riga_documenti_non_ristretti_senza_filtro(db_tutti, monkeypatch):
    from app.app import RIGA_BANDI_SELEZIONATI, RIGA_NON_RISTRETTI

    catena = CatenaRegistrata(ELENCO, SUI_SELEZIONATI_SENZA_FILTRO)
    pagina = apri(monkeypatch, catena, acceso=True)
    assert RIGA_NON_RISTRETTI not in mostrati_nella_pagina(pagina)
    clic(pagina, f"seleziona_bando_{PMI_50}")
    clic(pagina, f"seleziona_bando_{CULTURA}")
    chiedi(pagina)

    assert [i.value for i in pagina.info][0].startswith(
        RIGA_BANDI_SELEZIONATI.split(":")[0]
    )
    assert RIGA_NON_RISTRETTI in [c.value for c in pagina.caption]


def test_riga_documenti_non_ristretti_dopo_la_scelta_singola(db_pmi, monkeypatch):
    from app.app import RIGA_NON_RISTRETTI

    # SECONDA non ha filtro_bando: come senza motore, o con un bando senza avvisi
    catena = CatenaRegistrata(PRIMA, SECONDA)
    pagina = apri(monkeypatch, catena, acceso=True)
    clic(pagina, f"scegli_bando_{PMI_EU}")
    assert RIGA_NON_RISTRETTI in [c.value for c in pagina.caption]


def test_riga_documenti_non_ristretti_assente_con_il_filtro(db_pmi, monkeypatch):
    from app.app import RIGA_NON_RISTRETTI

    con_filtro = {**SECONDA, "filtro_bando": [PMI_EU]}
    catena = CatenaRegistrata(PRIMA, con_filtro)
    pagina = apri(monkeypatch, catena, acceso=True)
    clic(pagina, f"scegli_bando_{PMI_EU}")
    assert "Seconda risposta, solo sul bando scelto." in mostrati_nella_pagina(pagina)
    assert RIGA_NON_RISTRETTI not in mostrati_nella_pagina(pagina)


# --- Giro 4: ritocchi dopo l'accensione (docs/piano-tappa-7.md, decisioni 20-27) ---


def test_cambio_di_ente_aggiorna_ente_funzione_pura():
    from app.app import CHIAVE_SELEZIONE, aggiorna_ente

    stato = {
        CHIAVE_SELEZIONE: Selezione(
            "a", bandi=(PMI_50,), origine={PMI_50: "elenco"}, proposta=None
        )
    }
    assert not aggiorna_ente(stato, "a")
    assert stato[CHIAVE_SELEZIONE].ente == "a"
    assert aggiorna_ente(stato, "b")
    assert stato[CHIAVE_SELEZIONE] == Selezione(
        "b", bandi=(PMI_50,), origine={PMI_50: "elenco"}
    )
    # una seconda volta con lo stesso ente: nessuna riga
    assert not aggiorna_ente(stato, "b")
    # senza bandi l'ente si aggiorna, ma nessuna riga
    vuota = {CHIAVE_SELEZIONE: Selezione("a", proposta=Proposta("d", (PMI_50,)))}
    assert not aggiorna_ente(vuota, "b")
    assert vuota[CHIAVE_SELEZIONE].ente == "b"
    assert not aggiorna_ente({}, "b")


def test_cambio_di_ente_senza_selezionati_nessuna_riga(db_tutti, monkeypatch):
    import src.database.enti
    from src.config import ENTE_PREDEFINITO

    altro = "99999999999"
    catena = CatenaRegistrata(PRIMA)
    pagina = apri(monkeypatch, catena, acceso=True)
    monkeypatch.setattr(
        src.database.enti,
        "elenco_enti",
        lambda _c: [(ENTE_PREDEFINITO, "Ente"), (altro, "Altro ente")],
    )
    pagina.run()
    # una proposta aperta e nessun selezionato
    assert tasti_del_riquadro(pagina)
    pagina.selectbox[0].select(altro).run()
    assert not pagina.exception, pagina.exception
    assert list(pagina.info) == []
    # la proposta, che era per l'ente di prima, sparisce con la risposta
    assert tasti_del_riquadro(pagina) == []
    assert "selezione_bandi" not in pagina.session_state


def test_riga_dei_documenti_non_ristretti_testo_del_giro_4():
    from app.app import RIGA_NON_RISTRETTI

    assert RIGA_NON_RISTRETTI == (
        "Di almeno uno dei bandi scelti non abbiamo in archivio il testo "
        "dell'avviso: la risposta usa i dati della scheda del bando e può citare "
        "documenti di altri bandi."
    )


def test_riga_sopra_i_tasti_dei_bandi_citati(db_tutti, monkeypatch):
    from app.app import RIGA_PUOI_SELEZIONARE

    assert RIGA_PUOI_SELEZIONARE == (
        "Puoi selezionare fino a 3 bandi: le domande successive varranno solo "
        "per quelli."
    )
    pagina = apri(monkeypatch, CatenaRegistrata(ELENCO), acceso=True)
    nella_pagina = elementi(pagina.main, [])
    citati = nella_pagina.index(("markdown", "#### Bandi citati"))
    assert nella_pagina[citati + 1] == ("caption", RIGA_PUOI_SELEZIONARE)
    assert nella_pagina.count(("caption", RIGA_PUOI_SELEZIONARE)) == 1


def test_riga_sopra_i_tasti_assente_senza_bandi_citati(db_pmi, monkeypatch):
    from app.app import RIGA_PUOI_SELEZIONARE

    pagina = apri(monkeypatch, CatenaRegistrata(PRIMA), acceso=True)
    assert RIGA_PUOI_SELEZIONARE not in mostrati_nella_pagina(pagina)


def test_riga_sopra_i_tasti_assente_se_nessun_citato_ha_un_id(db_tutti, monkeypatch):
    from app.app import RIGA_PUOI_SELEZIONARE

    senza_id = esito_con_elenco("Elenco senza id.")
    blocco = senza_id["esiti_dati"][0][1]
    voci = [replace(v, id_bando="") for v in blocco.voci]
    senza_id["esiti_dati"] = [("bandi_per_tema", replace(blocco, voci=voci))]
    pagina = apri(monkeypatch, CatenaRegistrata(senza_id), acceso=True)
    assert "#### Bandi citati" in mostrati_nella_pagina(pagina)
    assert chiavi(pagina, "seleziona_bando_") == []
    assert RIGA_PUOI_SELEZIONARE not in mostrati_nella_pagina(pagina)


def test_riga_sopra_i_tasti_assente_a_interruttore_spento(db_tutti, monkeypatch):
    pagina = apri(monkeypatch, CatenaRegistrata(ELENCO), acceso=False)
    assert not any(
        t.startswith("Puoi selezionare") for t in mostrati_nella_pagina(pagina)
    )


def test_il_tetto_nelle_righe_viene_da_massimo_bandi_selezionati(db_tutti, monkeypatch):
    import src.config

    # AppTest riesegue app.py, che rilegge la costante; piena() resta a 3
    monkeypatch.setattr(src.config, "MASSIMO_BANDI_SELEZIONATI", 4)
    pagina = apri(monkeypatch, CatenaRegistrata(ELENCO), acceso=True)
    assert (
        "Puoi selezionare fino a 4 bandi: le domande successive varranno solo "
        "per quelli."
    ) in mostrati_nella_pagina(pagina)
    for i in (PMI_50, PMI_EU, CULTURA):
        clic(pagina, f"seleziona_bando_{i}")
    tetto = "Al massimo 4 bandi: togline uno per aggiungerne un altro"
    assert tetto in mostrati_nella_pagina(pagina)
    assert pagina.button(key=f"seleziona_bando_{SPORT}").help == tetto


def test_riga_tetto_con_il_numero_della_costante():
    from app.app import RIGA_TETTO

    assert RIGA_TETTO == "Al massimo 3 bandi: togline uno per aggiungerne un altro"


def test_selezionati_nella_barra_laterale_e_una_riga_sotto_la_domanda(
    db_tutti, monkeypatch
):
    from app.app import (
        RIGA_PROSSIME_DOMANDE,
        RIGA_SOTTO_LA_DOMANDA,
        RIGA_SOTTO_LA_DOMANDA_UNO,
        TASTO_TOGLI_TUTTI,
    )

    pagina = apri(monkeypatch, CatenaRegistrata(ELENCO), acceso=True)
    nella_pagina = elementi(pagina.main, [])
    assert not any(v.startswith("Le prossime domande") for _, v in nella_pagina)

    clic(pagina, f"seleziona_bando_{PMI_50}")
    barra = elementi(pagina.sidebar, [])
    nella_pagina = elementi(pagina.main, [])
    assert ("markdown", intestazione(1)) in barra
    assert ("caption", RIGA_PROSSIME_DOMANDE) in barra
    assert ("button", TASTO_TOGLI_TUTTI) in barra
    assert [b.key for b in pagina.sidebar.button] == [
        f"togli_bando_{PMI_50}",
        "togli_tutti_i_bandi",
    ]
    # il riquadro sta subito dopo il menu dell'ente
    assert barra[1] == ("selectbox", "Ente")
    assert barra[2:4] == [("blocco", "flex_container"), ("markdown", intestazione(1))]
    # nella pagina non c'è più il riquadro, solo la riga sotto la casella
    assert ("markdown", intestazione(1)) not in nella_pagina
    assert ("button", TASTO_TOGLI_TUTTI) not in nella_pagina
    domanda = nella_pagina.index(("text_area", "Domanda"))
    assert nella_pagina[domanda + 1] == ("caption", RIGA_SOTTO_LA_DOMANDA_UNO)
    assert nella_pagina[domanda + 2] == ("button", "Chiedi")

    clic(pagina, f"seleziona_bando_{PMI_EU}")
    assert ("caption", RIGA_SOTTO_LA_DOMANDA.format(n=2)) in elementi(pagina.main, [])
    assert ("markdown", intestazione(2)) in elementi(pagina.sidebar, [])
    # "Togli" nella barra: barra e riga aggiornate nello stesso giro
    clic(pagina, f"togli_bando_{PMI_EU}")
    assert ("markdown", intestazione(1)) in elementi(pagina.sidebar, [])
    assert ("caption", RIGA_SOTTO_LA_DOMANDA_UNO) in elementi(pagina.main, [])
    clic(pagina, "togli_tutti_i_bandi")
    assert not any(
        v.startswith("Le prossime domande")
        for _, v in [*elementi(pagina.main, []), *elementi(pagina.sidebar, [])]
    )


def test_riga_sotto_la_domanda_funzione_pura():
    from app.app import riga_sotto_la_domanda

    assert riga_sotto_la_domanda(None) is None
    assert riga_sotto_la_domanda(Selezione("a")) is None
    assert (
        riga_sotto_la_domanda(Selezione("a", bandi=("x",)))
        == "Le prossime domande valgono per 1 bando selezionato"
    )
    assert (
        riga_sotto_la_domanda(Selezione("a", bandi=("x", "y")))
        == "Le prossime domande valgono per 2 bandi selezionati"
    )


def test_stato_dei_candidati_nel_riquadro(db_su_file, monkeypatch):
    from app.app import testo_letterale

    c = sqlite3.connect(db_su_file)
    c.execute("PRAGMA foreign_keys = ON")
    bando(c, PMI_50, **{**BANDI_DI_PROVA[PMI_50], "pubblicato_il": "2023-01-01"})
    bando(c, PMI_EU, **{**BANDI_DI_PROVA[PMI_EU], "pubblicato_il": "2026-05-01"})
    c.commit()
    c.close()
    monkeypatch.setattr(ib, "_DATA_FISSA", date(2026, 12, 7))

    pagina = apri(monkeypatch, CatenaRegistrata(PRIMA), acceso=True)
    stati = [t for t in mostrati_nella_pagina(pagina) if t.startswith("- stato: ")]
    assert stati == [
        "- stato: "
        + testo_letterale(
            "a sportello, verificare la disponibilità delle risorse (pubblicato "
            "il 2023-01-01) | pubblicato da oltre 2 anni: probabilmente esaurito"
        ),
        "- stato: "
        + testo_letterale(
            "a sportello, verificare la disponibilità delle risorse (pubblicato "
            "il 2026-05-01)"
        ),
    ]
    # ogni stato sta sotto il titolo del suo bando, prima del suo tasto
    nella_pagina = elementi(pagina.main, [])
    primo = nella_pagina.index(("markdown", stati[0]))
    assert nella_pagina[primo - 1][1].startswith("Bando 2026 Pmi")
    assert nella_pagina.index(("button", "Risposta solo su questo bando")) > primo


# Gli elementi della barra laterale a interruttore spento, ricavati dal
# codice di app/app.py del commit cf3275d (10/12/2026), prima del giro 4,
# con la stessa catena finta; la riga della versione si legge dal codice
def riferimento_barra_spenta() -> list:
    from app.app import riga_versione

    return [
        ("blocco", "sidebar"),
        ("selectbox", "Ente"),
        ("caption", "Vector store: Chroma"),
        ("caption", riga_versione()),
        ("header", "Archivi"),
        ("markdown", "**Dati numerici**"),
        ("code", ""),
        ("divider", "---"),
        (
            "caption",
            (
                "Il sistema rifiuta di rispondere quando i documenti non "
                "contengono l'informazione. Un rifiuto è un esito corretto."
            ),
        ),
    ]


def test_dati_numerici_a_interruttore_spento_come_oggi(db_pmi, monkeypatch):
    pagina = apri(monkeypatch, CatenaRegistrata(PRIMA), acceso=False)
    assert elementi(pagina.sidebar, []) == riferimento_barra_spenta()
    assert list(pagina.sidebar.expander) == []


def test_dati_numerici_richiudibile_e_chiuso_a_interruttore_acceso(db_pmi, monkeypatch):
    pagina = apri(monkeypatch, CatenaRegistrata(PRIMA), acceso=True)
    [riquadro] = pagina.sidebar.expander
    assert riquadro.label == "Dati numerici"
    assert not riquadro.proto.expanded
    assert [e.type for e in riquadro.children.values()] == ["code"]
    assert "**Dati numerici**" not in [m.value for m in pagina.sidebar.markdown]
