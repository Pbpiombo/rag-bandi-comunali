"""Fermata 5 del 19e: app di prova separata dalla demo (docs/piano-fermata-5.md).

Giro 5.1, codice spento su main:
- interruttori spenti, Postgres acceso (la demo): le stesse interrogazioni
  sulla tabella chunk e la stessa richiesta al modello del codice di prima
  della modifica (riferimento calcolato il 03/12/2026 sul commit cf184dd),
  nessuna lettura di chunk_motore;
- su main gli interruttori del ramo prova-fermata-5 sono spenti (sul ramo
  questo test è rosso apposta);
- il motore su Postgres parte solo con i tre interruttori accesi;
- riga fissa di avviso, riga di diagnosi e sezione delle impronte solo a
  interruttore acceso.

Nessun modello, nessuna rete, nessun Postgres: connessione finta, database
SQLite su file temporaneo (db_su_file di conftest).
"""

import hashlib
import importlib.util
import json
from datetime import date
from pathlib import Path

import numpy as np
import pytest
from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

import src.config
import src.pgstore
from src import motore as mo
from src.chains import rag
from src.database.interrogazioni_bandi import data_fissata
from tests.test_vicini import db_con_ente  # noqa: F401 - fixture

RADICE = Path(__file__).resolve().parents[1]
ROUTER_FISSO = '{"documenti": true, "interrogazioni": []}'

# Impronta delle interrogazioni a Postgres e della richiesta al modello con
# gli interruttori spenti, calcolata sul codice di prima della modifica
# (03/12/2026, commit cf184dd, prima di ogni file del giro 5.1)
RIFERIMENTO_SPENTO = "3dfd1f541ececc0a"


# Gli interruttori che il commit del ramo prova-fermata-5 accende, con il
# loro valore su main (docs/piano-fermata-5.md, sezione 0, punti 8 e 12)
SPENTI_SU_MAIN = {
    "ORDINE_C_LR": False,
    "FILTRO_PER_BANDO": False,
    "SPOSTAMENTI_VICINI": (),
    "MOTORE_SU_POSTGRES": False,
    "AVVISO_PROTOTIPO": False,
    "DIAGNOSI_ONLINE": False,
    "PROVA_ORDINI": False,
    "SALVA_DOMANDE": False,
}


def vietato(nome):
    def _(*_a, **_o):
        raise AssertionError(f"{nome} usato a interruttori spenti")

    return _


def spegni_tutto(app_modulo, monkeypatch) -> None:
    """Gli interruttori spenti nell'app e nella catena, qualunque sia la configurazione.

    Così i test degli interruttori spenti valgono anche sul ramo di prova.
    """
    for modulo in (app_modulo, rag):
        for nome, valore in SPENTI_SU_MAIN.items():
            if hasattr(modulo, nome):
                monkeypatch.setattr(modulo, nome, valore)
    monkeypatch.setattr(rag, "FILTRO_SUI_GEMELLI", False)


@pytest.fixture
def app_modulo():
    """app/app.py importato come modulo, senza eseguire la pagina."""
    spec = importlib.util.spec_from_file_location(
        "app_per_la_fermata_5", RADICE / "app" / "app.py"
    )
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


class EmbeddingFinto:
    """Un vettore fisso per ogni domanda: le query lo ricevono come parametro."""

    def embed_query(self, _testo):
        return [0.25] * 4


def metadati(numero: int) -> dict:
    return {
        "fonte": f"documento_{numero % 3}.pdf",
        "chunk_num": numero,
        "ente": "Ente di prova",
        "tipo_documento": "delibera",
        "riferimento_atto": f"atto {numero}",
        "titolo": f"Documento {numero % 3}",
        "page": numero + 1,
    }


class CursoreFinto:
    def __init__(self, registro: list) -> None:
        self.registro = registro
        self.righe: list = []

    def execute(self, sql, parametri=None):
        self.registro.append(registra(sql, parametri))
        if "FROM chunk" in sql and "ts_rank_cd" in sql:
            self.righe = [
                (100 + n, f"Testo lessicale {n}.", metadati(n), 1.0 / (n + 1))
                for n in range(0, 20, 2)
            ]
        elif "FROM chunk" in sql:
            self.righe = [
                (100 + n, f"Testo denso {n}.", metadati(n), n / 100) for n in range(15)
            ]
        else:
            self.righe = []
        return self

    def fetchall(self):
        return list(self.righe)


class ConnessioneFinta:
    """Al posto di psycopg.connect: registra ogni interrogazione, mai la rete."""

    def __init__(self, registro: list) -> None:
        self.registro = registro

    def __enter__(self):
        return self

    def __exit__(self, *_a):
        return False

    def cursor(self, *_a, **_o):
        return CursoreFinto(self.registro)

    def execute(self, sql, parametri=None):
        self.registro.append(registra(sql, parametri))
        cursore = CursoreFinto([])
        cursore.righe = [("documento_0.pdf", "Documento 0")]
        return cursore


def registra(sql, parametri) -> list:
    """Testo dell'interrogazione e parametri, in una forma confrontabile."""
    valori = []
    for p in parametri or ():
        valori.append(p.tolist() if isinstance(p, np.ndarray) else p)
    return [" ".join(str(sql).split()), valori]


def test_interruttori_spenti_con_postgres_come_prima(
    db_con_ente,  # noqa: F811
    app_modulo,
    monkeypatch,
):
    registro: list = []
    ricevuti: list = []

    def modello(valore):
        ricevuti.append(valore.to_string())
        return AIMessage(content="ok")

    monkeypatch.setattr(app_modulo, "USA_POSTGRES", True)
    spegni_tutto(app_modulo, monkeypatch)
    monkeypatch.setattr(mo, "carica_motore", vietato("carica_motore"))
    monkeypatch.setattr(mo, "ArchivioPostgres", vietato("ArchivioPostgres"))
    monkeypatch.setattr(src.pgstore, "crea_embeddings", EmbeddingFinto)
    monkeypatch.setattr(src.pgstore, "register_vector", lambda _c: None)
    monkeypatch.setattr(
        src.pgstore.psycopg, "connect", lambda *_a, **_o: ConnessioneFinta(registro)
    )
    monkeypatch.setattr(
        rag, "costruisci_router", lambda: RunnableLambda(lambda _e: ROUTER_FISSO)
    )
    monkeypatch.setattr(rag, "ChatAnthropic", lambda **_: RunnableLambda(modello))

    recupero, riordino = app_modulo.recupero_e_riordino()
    assert isinstance(recupero, src.pgstore.RecuperoPostgres)
    assert riordino is None
    with data_fissata(date(2026, 12, 3)):
        catena = rag.costruisci_catena(
            "11111111111", recupero=recupero, riordino=riordino
        )
        esito = catena.invoke("Quali spese sono ammesse per la manutenzione?")

    # solo la tabella chunk, mai chunk_motore
    assert registro
    assert all("FROM chunk" in sql for sql, _ in registro)
    assert not any("chunk_motore" in sql for sql, _ in registro)
    assert len(ricevuti) == 1
    # la richiesta contiene davvero i frammenti letti da chunk
    assert "Testo denso 0." in ricevuti[0]
    assert "tempo_recupero" not in esito
    impronta = hashlib.sha256(
        json.dumps([registro, ricevuti], ensure_ascii=False).encode("utf-8")
    ).hexdigest()[:16]
    assert impronta == RIFERIMENTO_SPENTO


# --- interruttori del ramo spenti su main ---


def test_interruttori_del_ramo_spenti_su_main():
    accesi = {
        nome: getattr(src.config, nome)
        for nome, valore in SPENTI_SU_MAIN.items()
        if getattr(src.config, nome) != valore
    }
    assert not accesi, (
        f"interruttori accesi: {accesi}. Sul ramo prova-fermata-5 questo test "
        "è rosso apposta: il commit del ramo li accende (docs/piano-fermata-5.md, "
        "sezione 0, punto 12). Su main è un errore: un merge dal ramo verso main?"
    )
    # FILTRO_SUI_GEMELLI resta spento ovunque, anche sul ramo
    assert src.config.FILTRO_SUI_GEMELLI is False
    assert src.config.TABELLA_MOTORE == "chunk_motore"


# --- motore su Postgres solo con i tre interruttori ---


def test_motore_su_postgres_con_i_tre_interruttori(app_modulo, monkeypatch):
    archivi: list = []

    def carica_motore(**opzioni):
        archivi.append(opzioni.get("archivio"))
        return "motore", "riordino"

    monkeypatch.setattr(mo, "carica_motore", carica_motore)
    monkeypatch.setattr(app_modulo, "RecuperoPostgres", vietato("RecuperoPostgres"))
    for nome in ("USA_POSTGRES", "ORDINE_C_LR", "MOTORE_SU_POSTGRES"):
        monkeypatch.setattr(app_modulo, nome, True)
    assert app_modulo.recupero_e_riordino() == ("motore", "riordino")
    [archivio] = archivi
    assert isinstance(archivio, mo.ArchivioPostgres)
    assert archivio.tabella == "chunk_motore"
    assert app_modulo.avviso_ordine() == (
        "ordine c-LR acceso: motore in memoria su Postgres e riordino"
    )


@pytest.mark.parametrize("spento", ["ORDINE_C_LR", "MOTORE_SU_POSTGRES"])
def test_con_postgres_senza_uno_dei_due_interruttori_come_oggi(
    app_modulo, monkeypatch, spento
):
    monkeypatch.setattr(mo, "carica_motore", vietato("carica_motore"))
    monkeypatch.setattr(app_modulo, "RecuperoPostgres", lambda: "postgres")
    for nome in ("USA_POSTGRES", "ORDINE_C_LR", "MOTORE_SU_POSTGRES"):
        monkeypatch.setattr(app_modulo, nome, nome != spento)
    assert app_modulo.recupero_e_riordino() == ("postgres", None)


# --- pagina: avviso, diagnosi, impronte ---


def pagina_con(monkeypatch, esito=None, **interruttori):
    """L'app intera con una catena finta e gli interruttori dati (gli altri spenti)."""
    import streamlit as st
    from streamlit.testing.v1 import AppTest

    import src.database.enti
    import src.database.repertorio
    import src.database.schema
    from src.config import ENTE_PREDEFINITO
    from tests.test_citazioni import CatenaFinta, ConnessioneFinta

    st.cache_resource.clear()
    monkeypatch.setenv("USA_POSTGRES", "0")
    for nome, valore in {**SPENTI_SU_MAIN, **interruttori}.items():
        monkeypatch.setattr(src.config, nome, valore)
    catena = CatenaFinta(esito or ESITO_FINTO)
    monkeypatch.setattr(rag, "costruisci_catena", lambda *_a, **_o: catena)
    monkeypatch.setattr(src.database.schema, "connetti", ConnessioneFinta)
    monkeypatch.setattr(
        src.database.enti, "elenco_enti", lambda _c: [(ENTE_PREDEFINITO, "Ente")]
    )
    monkeypatch.setattr(src.database.repertorio, "stato_archivio", lambda _c: "")
    pagina = AppTest.from_file("../app/app.py", default_timeout=30)
    pagina.run()
    return pagina


ESITO_FINTO = {
    "domanda": "domanda",
    "risposta": "Nessun dato.",
    "documenti": [],
    "origini": [],
    "decisione": {"documenti": False, "interrogazioni": []},
    "esiti_dati": [],
    "tempo_recupero": 1.234,
}


def chiedi(pagina):
    pagina.text_area[0].input("una domanda")
    [bottone] = [b for b in pagina.button if b.label == "Chiedi"]
    bottone.click().run()
    return pagina


def test_avviso_del_prototipo_solo_a_interruttore_acceso(monkeypatch):
    from app.app import AVVISO_PROTOTIPO_TESTO

    spenta = pagina_con(monkeypatch)
    assert not [e for e in spenta.info if e.value == AVVISO_PROTOTIPO_TESTO]
    accesa = pagina_con(monkeypatch, AVVISO_PROTOTIPO=True)
    [avviso] = [e for e in accesa.info if e.value == AVVISO_PROTOTIPO_TESTO]
    # una volta, sotto la didascalia e prima degli esempi
    ordine = [getattr(e, "value", None) for e in accesa.main if hasattr(e, "value")]
    assert ordine.index(AVVISO_PROTOTIPO_TESTO) < ordine.index("###### Esempi")
    assert "Prototipo in prova" in AVVISO_PROTOTIPO_TESTO
    assert "pagina ufficiale del bando" in AVVISO_PROTOTIPO_TESTO


def test_avviso_del_prototipo_non_arriva_al_modello():
    from app.app import AVVISO_PROTOTIPO_TESTO

    assert AVVISO_PROTOTIPO_TESTO not in rag.ISTRUZIONI
    assert rag.impronta_istruzioni() == "03472bc0"


def test_riga_di_diagnosi_solo_a_interruttore_acceso(monkeypatch):
    spenta = chiedi(pagina_con(monkeypatch))
    assert not [c for c in spenta.caption if c.value.startswith("diagnosi")]
    accesa = chiedi(pagina_con(monkeypatch, DIAGNOSI_ONLINE=True))
    [riga] = [c.value for c in accesa.caption if c.value.startswith("diagnosi")]
    assert "domande dall'avvio 1" in riga
    assert "recupero 1.23 s" in riga
    assert "memoria massima" in riga


def test_tempo_del_recupero_nell_esito_solo_a_interruttore_acceso(
    db_con_ente,  # noqa: F811
    monkeypatch,
):
    from tests.test_catena_c_lr import RecuperoRegistrato, con_router_e_modello

    con_router_e_modello(monkeypatch)
    for nome, valore in SPENTI_SU_MAIN.items():
        if hasattr(rag, nome):
            monkeypatch.setattr(rag, nome, valore)
    spento = rag.costruisci_catena("11111111111", recupero=RecuperoRegistrato())
    assert "tempo_recupero" not in spento.invoke("Quanto dura")
    monkeypatch.setattr(rag, "DIAGNOSI_ONLINE", True)
    acceso = rag.costruisci_catena("11111111111", recupero=RecuperoRegistrato())
    tempo = acceso.invoke("Quanto dura")["tempo_recupero"]
    assert isinstance(tempo, float) and tempo >= 0


def test_sezione_delle_impronte_solo_a_interruttore_acceso(monkeypatch):
    spenta = pagina_con(monkeypatch)
    assert not spenta.get("file_uploader")
    assert not [e for e in spenta.expander if "impronte" in e.label]
    accesa = pagina_con(monkeypatch, PROVA_ORDINI=True)
    assert len(accesa.get("file_uploader")) == 1
    assert [e for e in accesa.expander if "impronte" in e.label]


def righe_di_diagnosi(pagina) -> list[str]:
    return [c.value for c in pagina.caption if c.value.startswith("diagnosi")]


def test_il_contatore_conta_solo_le_risposte_calcolate(monkeypatch):
    """Le riesecuzioni senza una domanda nuova non contano (Streamlit riesegue
    la pagina a ogni interazione; il bottone Chiedi vale vero solo in quella
    del suo clic)."""
    pagina = chiedi(pagina_con(monkeypatch, DIAGNOSI_ONLINE=True))
    [riga] = righe_di_diagnosi(pagina)
    assert "domande dall'avvio 1 " in riga
    # due riesecuzioni senza domanda nuova: una semplice, una dal testo
    pagina.run()
    pagina.text_area[0].input("un'altra domanda, non inviata").run()
    assert righe_di_diagnosi(pagina) == []
    # la domanda successiva è la seconda, non la quarta
    [bottone] = [b for b in pagina.button if b.label == "Chiedi"]
    bottone.click().run()
    [riga] = righe_di_diagnosi(pagina)
    assert "domande dall'avvio 2 " in riga
