"""Passo 20, giro 1: la pagina con le domande salvate e il giudizio.

docs/piano-passo-20.md, sezioni 1 e 7. AppTest sull'app intera, con la
catena finta di tests/test_pagina_selezione.py e un registro finto in
memoria al posto di Postgres. SALVA_DOMANDE e SELEZIONE_BANDI si accendono
con monkeypatch su src.config, mai nel file. Nessun modello, nessuna rete,
nessun Postgres; domande e risposte inventate.
"""

import psycopg
import pytest
import streamlit as st
from streamlit.testing.v1 import AppTest

import src.config
from src import registro_domande as rd
from src.chains import rag
from src.config import ENTE_PREDEFINITO
from src.database import enti, repertorio
from src.verification.controllo import verifica
from tests.test_pagina_selezione import (
    DOMANDA,
    ELENCO,
    PMI_50,
    PMI_EU,
    PRIMA,
    RIFERIMENTO_DOPO_CHIEDI,
    RIFERIMENTO_DOPO_ESEMPIO,
    CatenaRegistrata,
    apri,
    chiedi,
    clic,
    clic_su_un_esempio,
    db_pmi,  # noqa: F401 - fixture
    db_tutti,  # noqa: F401 - fixture
    elementi,
    esito,
    mostrati_nella_pagina,
)


class RegistroFinto:
    """Il registro in memoria; con `errore`, ogni scrittura lo solleva."""

    def __init__(self, errore: Exception | None = None) -> None:
        self.errore = errore
        self.domande: list[dict] = []
        self.segnali: list[dict] = []

    def salva_domanda(self, riga: dict) -> None:
        if self.errore:
            raise self.errore
        self.domande.append(riga)

    def salva_segnale(self, riga: dict) -> None:
        if self.errore:
            raise self.errore
        self.segnali.append(riga)


class CatenaGuasta:
    """Una catena che fallisce come il servizio."""

    def __init__(self) -> None:
        self.entrate: list = []

    def invoke(self, entrata):
        self.entrate.append(entrata)
        raise psycopg.OperationalError("servizio finto non disponibile")


def apri_con_registro(
    monkeypatch, catena, registro, *, salva=True, selezione=True, commit="c0ffee"
):
    monkeypatch.setattr(src.config, "SALVA_DOMANDE", salva)
    monkeypatch.setattr(rd, "registro_dell_app", lambda: registro)
    monkeypatch.setattr(rd, "commit_del_codice", lambda _radice: commit)
    return apri(monkeypatch, catena, acceso=selezione)


def etichette(pagina) -> list[str]:
    return [b.label for b in pagina.button]


def tasto(pagina, etichetta: str):
    [trovato] = [b for b in pagina.button if b.label == etichetta]
    return trovato


def premi(pagina, etichetta: str) -> None:
    tasto(pagina, etichetta).click().run()
    assert not pagina.exception, pagina.exception


# --- T1 e T2: interruttore spento, la pagina di oggi ---


def test_t1_salva_acceso_senza_selezione_la_pagina_e_quella_di_oggi(
    db_pmi,  # noqa: F811
    monkeypatch,
):
    registro = RegistroFinto()
    catena = CatenaRegistrata(PRIMA)
    pagina = apri_con_registro(monkeypatch, catena, registro, selezione=False)
    assert elementi(pagina.main, []) == RIFERIMENTO_DOPO_CHIEDI
    assert sorted(pagina.session_state.filtered_state) == ["domanda"]
    clic_su_un_esempio(pagina)
    assert elementi(pagina.main, []) == RIFERIMENTO_DOPO_ESEMPIO
    assert sorted(pagina.session_state.filtered_state) == ["domanda"]
    assert registro.domande == registro.segnali == []


def test_t2_selezione_accesa_e_passo_spento_nessun_registro(db_tutti, monkeypatch):  # noqa: F811
    from app.app import RIGA_SALVATAGGIO, TASTO_NO, TASTO_SEGNALA, TASTO_SI

    def vietato():
        raise AssertionError("registro aperto a passo 20 spento")

    monkeypatch.setattr(src.config, "SALVA_DOMANDE", False)
    monkeypatch.setattr(rd, "registro_dell_app", vietato)
    catena = CatenaRegistrata(ELENCO)
    pagina = apri(monkeypatch, catena, acceso=True)
    clic(pagina, f"seleziona_bando_{PMI_50}")
    clic(pagina, f"togli_citato_{PMI_50}")
    assert RIGA_SALVATAGGIO not in mostrati_nella_pagina(pagina)
    assert not {TASTO_SI, TASTO_NO, TASTO_SEGNALA} & set(etichette(pagina))
    stato = pagina.session_state.filtered_state
    assert not {"id_sessione", "id_risposta", "giudizi", "domanda_da_salvare"} & set(
        stato
    )


# --- T3: la riga di avviso ---


def test_t3_riga_di_avviso_tra_la_casella_e_chiedi(db_pmi, monkeypatch):  # noqa: F811
    from app.app import RIGA_SALVATAGGIO

    pagina = apri_con_registro(monkeypatch, CatenaRegistrata(PRIMA), RegistroFinto())
    assert RIGA_SALVATAGGIO == (
        "Le domande e le risposte vengono salvate per migliorare l'assistente. "
        "Non salviamo chi sei. Non scrivere nomi o dati personali."
    )
    sequenza = elementi(pagina.main, [])
    casella = sequenza.index(("text_area", "Domanda"))
    riga = sequenza.index(("caption", RIGA_SALVATAGGIO))
    chiedi_ = sequenza.index(("button", "Chiedi"))
    assert casella < riga < chiedi_


# --- T4: la riga della domanda ---


def test_t4_una_riga_per_risposta_e_la_stessa_sessione(db_pmi, monkeypatch):  # noqa: F811
    registro = RegistroFinto()
    catena = CatenaRegistrata(PRIMA)
    pagina = apri_con_registro(monkeypatch, catena, registro)
    [riga] = registro.domande
    assert tuple(riga) == rd.CAMPI_DOMANDA
    assert riga["domanda"] == DOMANDA
    assert riga["risposta"] == "Prima risposta, sui due bandi."
    assert riga["provenienza"] == "domanda"
    assert riga["candidati"] == [PMI_50, PMI_EU]
    assert riga["verifica_livello"] == "nessuno"
    assert isinstance(riga["tempo_totale"], float)
    assert riga["versioni"]["commit"] == "c0ffee"
    assert riga["versioni"]["impronta_istruzioni"] == "03472bc0"
    assert riga["versioni"]["interruttori"]["SALVA_DOMANDE"] is True
    assert riga["id_risposta"] == pagina.session_state["id_risposta"]

    chiedi(pagina)
    prima, seconda = registro.domande
    assert prima["id_sessione"] == seconda["id_sessione"]
    assert prima["id_risposta"] != seconda["id_risposta"]

    altra = apri_con_registro(monkeypatch, CatenaRegistrata(PRIMA), registro)
    assert altra.session_state["id_sessione"] != prima["id_sessione"]
    assert len(registro.domande) == 3


def test_commit_vuoto_la_riga_si_salva_lo_stesso(db_pmi, monkeypatch):  # noqa: F811
    registro = RegistroFinto()
    apri_con_registro(monkeypatch, CatenaRegistrata(PRIMA), registro, commit=None)
    [riga] = registro.domande
    assert riga["versioni"]["commit"] is None


# --- T5: i tasti non chiamano la catena e la risposta resta ---


def test_t5_si_scrive_un_segnale_e_la_risposta_resta(db_pmi, monkeypatch):  # noqa: F811
    from app.app import GRAZIE_GIUDIZIO, TASTO_SEGNALA, TASTO_SI

    registro = RegistroFinto()
    catena = CatenaRegistrata(PRIMA)
    pagina = apri_con_registro(monkeypatch, catena, registro)
    # prima del clic: nessun modulo
    assert not pagina.radio
    assert [t.label for t in pagina.text_area] == ["Domanda"]
    premi(pagina, TASTO_SI)
    [segnale] = registro.segnali
    assert segnale["tipo"] == "ha_risposto_si"
    assert segnale["id_risposta"] == registro.domande[0]["id_risposta"]
    assert catena.entrate == [DOMANDA]
    assert len(registro.domande) == 1
    mostrati = mostrati_nella_pagina(pagina)
    assert "Prima risposta, sui due bandi." in mostrati
    assert GRAZIE_GIUDIZIO in mostrati
    assert TASTO_SI not in etichette(pagina)
    assert TASTO_SEGNALA in etichette(pagina)
    assert not pagina.radio


def test_t5_no_apre_il_modulo_e_la_segnalazione_si_invia(db_pmi, monkeypatch):  # noqa: F811
    from app.app import GRAZIE_SEGNALAZIONE, TASTO_INVIA, TASTO_NO, TASTO_SEGNALA

    registro = RegistroFinto()
    catena = CatenaRegistrata(PRIMA)
    pagina = apri_con_registro(monkeypatch, catena, registro)
    premi(pagina, TASTO_NO)
    assert [s["tipo"] for s in registro.segnali] == ["ha_risposto_no"]
    [categorie] = pagina.radio
    assert categorie.options == list(rd.CATEGORIE.values())
    assert TASTO_SEGNALA not in etichette(pagina)
    categorie.set_value("bando_mancante")
    pagina.text_area[1].input("Nota inventata.")
    premi(pagina, TASTO_INVIA)
    nessuna, errore = registro.segnali
    assert errore["tipo"] == "errore"
    assert errore["categoria"] == "bando_mancante"
    assert errore["nota"] == "Nota inventata."
    assert errore["id_risposta"] == nessuna["id_risposta"]
    assert GRAZIE_SEGNALAZIONE in mostrati_nella_pagina(pagina)
    assert not pagina.radio
    assert catena.entrate == [DOMANDA]
    assert "Prima risposta, sui due bandi." in mostrati_nella_pagina(pagina)


def test_t5_segnala_apre_il_modulo_senza_scrivere(db_pmi, monkeypatch):  # noqa: F811
    from app.app import TASTO_INVIA, TASTO_NO, TASTO_SEGNALA, TASTO_SI

    registro = RegistroFinto()
    catena = CatenaRegistrata(PRIMA)
    pagina = apri_con_registro(monkeypatch, catena, registro)
    premi(pagina, TASTO_SEGNALA)
    assert registro.segnali == []
    assert pagina.radio
    # Sì e No restano
    assert {TASTO_SI, TASTO_NO} <= set(etichette(pagina))
    premi(pagina, TASTO_INVIA)
    [errore] = registro.segnali
    assert (errore["tipo"], errore["categoria"], errore["nota"]) == (
        "errore",
        None,
        None,
    )
    assert catena.entrate == [DOMANDA]


# --- T6: il salvataggio che fallisce non tocca la risposta ---


@pytest.mark.parametrize(
    "guasto", [psycopg.OperationalError("finto"), RuntimeError("finto")]
)
def test_t6_salvataggio_fallito_la_risposta_arriva(db_pmi, monkeypatch, guasto):  # noqa: F811
    from app.app import ERRORE_GIUDIZIO, GRAZIE_GIUDIZIO, TASTO_NO, TASTO_SI

    registro = RegistroFinto(errore=guasto)
    catena = CatenaRegistrata(PRIMA)
    pagina = apri_con_registro(monkeypatch, catena, registro)
    assert "Prima risposta, sui due bandi." in mostrati_nella_pagina(pagina)
    premi(pagina, TASTO_SI)
    mostrati = mostrati_nella_pagina(pagina)
    assert ERRORE_GIUDIZIO in mostrati
    assert GRAZIE_GIUDIZIO not in mostrati
    assert {TASTO_SI, TASTO_NO} <= set(etichette(pagina))
    assert "Prima risposta, sui due bandi." in mostrati
    assert catena.entrate == [DOMANDA]


def test_t6_registro_non_configurato_la_risposta_arriva(db_pmi, monkeypatch):  # noqa: F811
    monkeypatch.delenv(rd.VARIABILE_INDIRIZZO, raising=False)
    pagina = apri_con_registro(monkeypatch, CatenaRegistrata(PRIMA), rd.RegistroNullo())
    assert "Prima risposta, sui due bandi." in mostrati_nella_pagina(pagina)


# --- T7: le riesecuzioni non riscrivono la riga ---


def test_t7_seleziona_togli_ed_esempio_non_riscrivono(db_tutti, monkeypatch):  # noqa: F811
    registro = RegistroFinto()
    catena = CatenaRegistrata(ELENCO)
    pagina = apri_con_registro(monkeypatch, catena, registro)
    clic(pagina, f"seleziona_bando_{PMI_50}")
    clic(pagina, f"togli_citato_{PMI_50}")
    clic(pagina, f"seleziona_bando_{PMI_EU}")
    clic(pagina, "togli_tutti_i_bandi")
    clic_su_un_esempio(pagina)
    assert len(registro.domande) == 1
    assert catena.entrate == [DOMANDA]
    id_risposta = registro.domande[0]["id_risposta"]
    assert [(s["tipo"], s["id_bando"]) for s in registro.segnali] == [
        ("seleziona", PMI_50),
        ("togli", PMI_50),
        ("seleziona", PMI_EU),
        ("togli_tutti", None),
    ]
    assert {s["id_risposta"] for s in registro.segnali} == {id_risposta}
    # senza motore il dato non si sa: vuoto, non falso
    assert registro.segnali[0]["senza_avviso"] is None
    assert registro.domande[0]["scelti_senza_avviso"] is None


# --- T8: il livello salvato è quello del pannello ---


def test_t8_livello_ed_esiti_come_nel_pannello(db_pmi, monkeypatch):  # noqa: F811
    # Il caso di test_le_date_di_un_intervallo_rosso_restano_solo_nella_sua_riga
    # (tests/test_pagina_app.py): un intervallo rovesciato, le due date presenti
    from tests.test_pagina_app import CITA, dati_incentivi

    testo = (
        f"La finestra successiva va dal 2027-01-11 al 2027-01-10 {CITA}. "
        f"Il contributo è di 5.000 euro {CITA}."
    )
    risposta = esito(
        testo,
        esiti_dati=dati_incentivi(),
        bandi_scelti=(),
        candidati=(),
        selezione_ignorata=False,
    )
    registro = RegistroFinto()
    pagina = apri_con_registro(monkeypatch, CatenaRegistrata(risposta), registro)
    [riga] = registro.domande
    assert riga["verifica_livello"] == "rosso"
    [mostrato] = [e.value for e in pagina.error]
    assert riga["verifica_messaggio"] == mostrato
    # il verificatore da solo ha le due date tra i presenti; la riga salvata,
    # come il pannello, le ha solo nella riga rossa dell'intervallo
    grezzi = {e.valore for e in verifica(testo, [], dati_incentivi())}
    assert {"2027-01-11", "2027-01-10"} <= grezzi
    salvati = {e["valore"] for e in riga["verifica_esiti"]}
    assert not {"2027-01-11", "2027-01-10"} & salvati
    assert any(e["tipo"] == "intervallo" for e in riga["verifica_esiti"])


# --- T15: errore del servizio ---


def test_t15_errore_del_servizio_riga_ridotta(db_pmi, monkeypatch):  # noqa: F811
    registro = RegistroFinto()
    catena = CatenaGuasta()
    monkeypatch.setattr(src.config, "SALVA_DOMANDE", True)
    monkeypatch.setattr(rd, "registro_dell_app", lambda: registro)
    monkeypatch.setattr(rd, "commit_del_codice", lambda _r: "c0ffee")
    # come apri, ma la catena fallisce e "Chiedi" non deve dare una risposta
    st.cache_resource.clear()
    monkeypatch.setenv("USA_POSTGRES", "0")
    monkeypatch.setattr(src.config, "SELEZIONE_BANDI", True)
    monkeypatch.setattr(rag, "costruisci_catena", lambda *_a, **_o: catena)
    monkeypatch.setattr(enti, "elenco_enti", lambda _c: [(ENTE_PREDEFINITO, "Ente")])
    monkeypatch.setattr(repertorio, "stato_archivio", lambda _c: "")
    pagina = AppTest.from_file("../app/app.py", default_timeout=30)
    pagina.run()
    pagina.text_area[0].input(DOMANDA)
    chiedi(pagina)
    assert catena.entrate == [DOMANDA]
    [riga] = registro.domande
    assert tuple(riga) == rd.CAMPI_DOMANDA
    assert riga["errore"] == "OperationalError"
    assert riga["domanda"] == DOMANDA
    assert riga["risposta"] is None
    assert "servizio finto" not in str(riga)


# --- T17: scelta dal riquadro e "Nessuno di questi" ---


def test_t17_scelta_dal_riquadro_segnale_e_riga_con_l_origine(db_pmi, monkeypatch):  # noqa: F811
    from tests.test_pagina_selezione import SECONDA

    registro = RegistroFinto()
    catena = CatenaRegistrata(PRIMA, SECONDA)
    pagina = apri_con_registro(monkeypatch, catena, registro)
    clic(pagina, f"scegli_bando_{PMI_EU}")
    prima, seconda = registro.domande
    [scelto] = registro.segnali
    assert (scelto["tipo"], scelto["id_bando"]) == ("scelto", PMI_EU)
    assert scelto["id_risposta"] == prima["id_risposta"]
    assert seconda["provenienza"] == "riquadro"
    assert seconda["id_risposta_origine"] == prima["id_risposta"]
    assert seconda["proposti"] == [PMI_50, PMI_EU]
    assert seconda["bandi_scelti"] == [PMI_EU]


def test_t17_nessuno_di_questi_e_un_segnale(db_pmi, monkeypatch):  # noqa: F811
    registro = RegistroFinto()
    pagina = apri_con_registro(monkeypatch, CatenaRegistrata(PRIMA), registro)
    clic(pagina, "nessuno_dei_bandi")
    [nessuno] = registro.segnali
    assert nessuno["tipo"] == "nessuno"
    assert nessuno["id_risposta"] == registro.domande[0]["id_risposta"]
    assert len(registro.domande) == 1
