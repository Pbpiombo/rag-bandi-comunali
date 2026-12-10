"""Passo 20, giro 1: le righe da salvare e la scrittura (docs/piano-passo-20.md).

Funzioni pure di src/registro_domande.py e la scrittura con una connessione
finta: nessun Postgres, nessuna rete, nessun modello. Domande e risposte
sono inventate (gli esiti finti di tests/test_prova_insieme.py).
"""

import json
import logging

import psycopg
import pytest
from langchain_core.documents import Document
from langchain_core.messages import AIMessage

import src.config
from src import registro_domande as rd
from src.chains import rag
from src.motore import impronta_testo as impronta_del_motore
from src.serializza import documenti_da_json, esiti_dati_da_json
from src.verification.controllo import giudizio, verifica
from tests.test_prova_insieme import RISPOSTA_FINTA, documenti_finti, esiti_finti

VERSIONI = {"impronta_istruzioni": "03472bc0", "commit": None}


def esito_finto(**altro) -> dict:
    return {
        "domanda": "Domanda inventata sul fondo strade?",
        "risposta": RISPOSTA_FINTA,
        "stop_reason_risposta": "end_turn",
        "documenti": documenti_finti(),
        "origini": [["densa #1", "lessicale #2"]],
        "decisione": {"documenti": True, "interrogazioni": [{"nome": "bandi"}]},
        "esiti_dati": esiti_finti(),
        "filtro_bando": None,
        "contesto": "[1] ente: Regione | ...",
        "dati": "Bandi aperti ...",
        "profilo": "Comune inventato",
        "bandi_scelti": ("b1",),
        "candidati": (),
        "selezione_ignorata": False,
        **altro,
    }


def riga_finta(esito=None, **altro) -> dict:
    esito = esito or esito_finto()
    esiti = verifica(esito["risposta"], esito["documenti"], esito["esiti_dati"])
    livello, messaggio = giudizio(esiti)
    argomenti = {
        "id_risposta": "r1",
        "id_sessione": "s1",
        "creato_il": "2026-12-10T10:00:00.000+00:00",
        "ente": "11111111111",
        "provenienza": "selezionati",
        "id_risposta_origine": None,
        "proposti": (),
        "tempo_totale": 12.5,
        "verifica": (livello, messaggio, esiti),
        "bandi_citati": [],
        "scelti_senza_avviso": ["b1"],
        "versioni": VERSIONI,
        **altro,
    }
    return rd.riga_della_domanda(esito, **argomenti)


# --- T10: elenco chiuso dei campi ---


def test_t10_la_riga_della_domanda_ha_tutti_e_soli_i_campi():
    riga = riga_finta()
    assert tuple(riga) == rd.CAMPI_DOMANDA
    assert riga["domanda"] == "Domanda inventata sul fondo strade?"
    assert riga["bandi_scelti"] == ["b1"]
    assert riga["richiesta"] == {
        "profilo": "Comune inventato",
        "contesto": "[1] ente: Regione | ...",
        "dati": "Bandi aperti ...",
    }
    assert riga["errore"] is None
    [frammento] = riga["frammenti"]
    assert frammento["posizione"] == 1
    assert frammento["origini"] == ["densa #1", "lessicale #2"]
    assert frammento["page_content"] == "Il contributo massimo è di 80.000 euro."
    assert frammento["metadata"]["riferimento_atto"] == "Decreto 9"


def test_t10_nessun_dato_dell_utente_tra_i_campi():
    vietati = {"ip", "indirizzo", "user_agent", "browser", "nome", "email", "cookie"}
    for campi in (rd.CAMPI_DOMANDA, rd.CAMPI_SEGNALE):
        assert not vietati & {c.lower() for c in campi}


def test_t10_t15_la_riga_dell_errore_ha_gli_stessi_campi_e_solo_il_tipo():
    riga = rd.riga_dell_errore(
        id_risposta="r2",
        id_sessione="s1",
        creato_il="2026-12-10T10:00:00.000+00:00",
        ente="11111111111",
        provenienza="domanda",
        domanda="Domanda inventata",
        errore="APIConnectionError",
        versioni=VERSIONI,
    )
    assert tuple(riga) == rd.CAMPI_DOMANDA
    assert riga["errore"] == "APIConnectionError"
    assert riga["risposta"] is None
    assert riga["frammenti"] is None


def test_t10_il_segnale_ha_tutti_e_soli_i_campi():
    riga = rd.segnale(
        "seleziona",
        id_risposta="r1",
        id_sessione="s1",
        creato_il="2026-12-10T10:00:00.000+00:00",
        ente="11111111111",
        id_bando="b1",
        senza_avviso=True,
    )
    assert tuple(riga) == rd.CAMPI_SEGNALE
    assert riga["tipo"] == "seleziona"
    assert riga["senza_avviso"] is True


def test_segnale_tipo_o_categoria_sconosciuti():
    base = {"id_risposta": "r1", "id_sessione": "s1", "creato_il": "x", "ente": None}
    with pytest.raises(ValueError, match="tipo"):
        rd.segnale("giusta", **base)
    with pytest.raises(ValueError, match="categoria"):
        rd.segnale("errore", categoria="altro", **base)


# --- T14: la nota ---


def test_t14_la_nota_si_tronca_e_vuota_diventa_none():
    base = {"id_risposta": "r1", "id_sessione": "s1", "creato_il": "x", "ente": None}
    lunga = rd.segnale("errore", nota="a" * 1500, **base)
    assert len(lunga["nota"]) == src.config.NOTA_MASSIMA == 1000
    assert rd.segnale("errore", nota="   ", **base)["nota"] is None
    assert rd.segnale("errore", **base)["categoria"] is None


# --- T11p: bandi senza avviso ---


def test_t11p_senza_avviso_vero_falso_e_vuoto_senza_motore():
    avvisi = frozenset({"b1"})
    assert rd.senza_avviso("b1", avvisi) is False
    assert rd.senza_avviso("b2", avvisi) is True
    assert rd.senza_avviso("b2", None) is None
    assert rd.scelti_senza_avviso(("b1", "b2"), avvisi) == ["b2"]
    assert rd.scelti_senza_avviso(("b1", "b2"), None) is None


def test_provenienza_e_domanda_dell_entrata():
    assert rd.provenienza_dell_entrata("domanda") == "domanda"
    assert rd.provenienza_dell_entrata({"domanda": "d", "bandi_scelti": ("a",)}) == (
        "selezionati"
    )
    entrata = {"domanda": "d", "bandi_scelti": ("a",), "proposti": ("a", "b")}
    assert rd.provenienza_dell_entrata(entrata) == "riquadro"
    assert rd.domanda_dell_entrata(entrata) == "d"
    assert rd.domanda_dell_entrata("d") == "d"


# --- T9: andata e ritorno, la riga si riverifica ---


def test_t9_dalla_riga_salvata_il_verificatore_da_lo_stesso_livello():
    riga = json.loads(json.dumps(riga_finta()))
    documenti = documenti_da_json(
        [
            {"page_content": f["page_content"], "metadata": f["metadata"]}
            for f in riga["frammenti"]
        ]
    )
    esiti_dati = esiti_dati_da_json(riga["esiti_dati"])
    assert documenti == documenti_finti()
    assert esiti_dati == esiti_finti()
    livello, messaggio = giudizio(verifica(riga["risposta"], documenti, esiti_dati))
    assert (livello, messaggio) == (
        riga["verifica_livello"],
        riga["verifica_messaggio"],
    )
    assert livello == "rosso"


def test_impronta_uguale_a_quella_del_motore():
    for testo in ("", "Il contributo è di 80.000 euro.", "àèìòù €"):
        assert rd.impronta_testo(testo) == impronta_del_motore(testo)


def test_impronta_archivio_cambia_con_un_testo():
    prima = rd.impronta_archivio(["a", "b"], ["uno", "due"])
    assert prima == rd.impronta_archivio(["a", "b"], ["uno", "due"])
    assert prima != rd.impronta_archivio(["a", "b"], ["uno", "tre"])


def test_in_json_tuple_in_liste():
    assert rd.in_json({"a": ("x", "y"), "b": {"c": (1,)}}) == {
        "a": ["x", "y"],
        "b": {"c": [1]},
    }


# --- commit del codice ---


def test_commit_senza_variabile_e_senza_git_resta_vuoto_e_la_riga_si_salva(
    tmp_path, monkeypatch
):
    monkeypatch.delenv("COMMIT_APP", raising=False)
    assert rd.commit_del_codice(tmp_path) is None
    riga = riga_finta(versioni={**VERSIONI, "commit": rd.commit_del_codice(tmp_path)})
    assert tuple(riga) == rd.CAMPI_DOMANDA
    assert riga["versioni"]["commit"] is None
    registro = rd.RegistroPostgres(connetti=lambda: ConnessioneFinta())
    registro.salva_domanda(riga)


def test_commit_dalla_variabile_poi_dalla_cartella_git(tmp_path, monkeypatch):
    monkeypatch.setenv("COMMIT_APP", " abc123 ")
    assert rd.commit_del_codice(tmp_path) == "abc123"
    monkeypatch.delenv("COMMIT_APP")
    git = tmp_path / ".git"
    (git / "refs" / "heads").mkdir(parents=True)
    (git / "HEAD").write_text("ref: refs/heads/main\n", encoding="utf-8")
    assert rd.commit_del_codice(tmp_path) is None
    (git / "packed-refs").write_text(
        "# pack-refs with: peeled\nfff000 refs/heads/main\n", encoding="utf-8"
    )
    assert rd.commit_del_codice(tmp_path) == "fff000"
    (git / "refs" / "heads" / "main").write_text("aaa111\n", encoding="utf-8")
    assert rd.commit_del_codice(tmp_path) == "aaa111"
    (git / "HEAD").write_text("bbb222\n", encoding="utf-8")
    assert rd.commit_del_codice(tmp_path) == "bbb222"


# --- T12: la scrittura su Postgres, con una connessione finta ---


class CursoreFinto:
    def __init__(self, connessione) -> None:
        self.connessione = connessione

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False

    def execute(self, istruzione, parametri=None):
        testo = (
            istruzione if isinstance(istruzione, str) else istruzione.as_string(None)
        )
        if self.connessione.errore and testo.startswith("INSERT"):
            raise self.connessione.errore
        self.connessione.eseguite.append((testo, parametri))


class ConnessioneFinta:
    def __init__(self, errore=None) -> None:
        self.errore = errore
        self.eseguite: list = []
        self.confermata = False
        self.chiusa = False

    def cursor(self):
        return CursoreFinto(self)

    def commit(self):
        self.confermata = True

    def close(self):
        self.chiusa = True


def test_t12_solo_insert_nello_schema_registro_con_parametri():
    from psycopg.types.json import Jsonb

    connessioni = []

    def connetti():
        connessioni.append(ConnessioneFinta())
        return connessioni[-1]

    registro = rd.RegistroPostgres(connetti=connetti)
    riga = riga_finta()
    registro.salva_domanda(riga)
    registro.salva_segnale(
        rd.segnale(
            "togli_tutti", id_risposta="r1", id_sessione="s1", creato_il="x", ente=None
        )
    )
    assert len(connessioni) == 2
    for connessione, tabella, campi in zip(
        connessioni,
        ("domande", "segnali"),
        (rd.CAMPI_DOMANDA, rd.CAMPI_SEGNALE),
        strict=True,
    ):
        (impostazione, _), (inserimento, parametri) = connessione.eseguite
        assert impostazione == "SET LOCAL statement_timeout = '3s'"
        assert inserimento.startswith(f'INSERT INTO "registro"."{tabella}" (')
        for parola in ("RETURNING", "SELECT", "UPDATE", "DELETE"):
            assert parola not in inserimento
        assert inserimento.count("%s") == len(campi) == len(parametri)
        assert connessione.confermata and connessione.chiusa
    parametri = connessioni[0].eseguite[1][1]
    valore = dict(zip(rd.CAMPI_DOMANDA, parametri, strict=True))
    assert isinstance(valore["frammenti"], Jsonb)
    assert isinstance(valore["versioni"], Jsonb)
    assert valore["domanda"] == riga["domanda"]


def test_t12_la_connessione_si_chiude_anche_con_un_errore():
    connessione = ConnessioneFinta(errore=psycopg.OperationalError("tempo scaduto"))
    registro = rd.RegistroPostgres(connetti=lambda: connessione)
    with pytest.raises(psycopg.OperationalError):
        registro.salva_domanda(riga_finta())
    assert connessione.chiusa and not connessione.confermata


def test_valori_rifiuta_una_riga_con_campi_diversi():
    riga = {**riga_finta(), "indirizzo_ip": "x"}
    with pytest.raises(ValueError, match="campi"):
        rd.valori(riga, rd.CAMPI_DOMANDA)


def test_connetti_registro_non_mostra_mai_l_indirizzo(monkeypatch):
    monkeypatch.delenv(rd.VARIABILE_INDIRIZZO, raising=False)
    with pytest.raises(psycopg.OperationalError, match="mancante"):
        rd.connetti_registro()
    monkeypatch.setenv(rd.VARIABILE_INDIRIZZO, "indirizzo-segreto-finto")

    def rifiuta(indirizzo, **opzioni):
        assert opzioni == {"connect_timeout": 3}
        raise psycopg.OperationalError(f"non raggiungibile: {indirizzo}")

    monkeypatch.setattr(psycopg, "connect", rifiuta)
    with pytest.raises(psycopg.OperationalError) as errore:
        rd.connetti_registro()
    assert "segreto" not in str(errore.value)
    assert "OperationalError" in str(errore.value)


def test_registro_dell_app_senza_indirizzo_rifiuta_ogni_scrittura(monkeypatch, caplog):
    monkeypatch.delenv(rd.VARIABILE_INDIRIZZO, raising=False)
    with caplog.at_level(logging.WARNING):
        registro = rd.registro_dell_app()
    assert isinstance(registro, rd.RegistroNullo)
    assert rd.VARIABILE_INDIRIZZO in caplog.text
    with pytest.raises(rd.RegistroNonConfigurato):
        registro.salva_domanda({})
    with pytest.raises(rd.RegistroNonConfigurato):
        registro.salva_segnale({})
    monkeypatch.setenv(rd.VARIABILE_INDIRIZZO, "indirizzo-finto")
    assert isinstance(rd.registro_dell_app(), rd.RegistroPostgres)


def test_salva_senza_fermare_scrive_solo_il_tipo(caplog):
    def guasta():
        raise RuntimeError("testo dell'errore con la domanda dentro")

    with caplog.at_level(logging.ERROR):
        assert rd.salva_senza_fermare(guasta) is False
    assert "RuntimeError" in caplog.text
    assert "domanda dentro" not in caplog.text
    assert rd.salva_senza_fermare(lambda: None) is True


# --- T16: i token d'uso, solo a interruttore acceso (D7) ---


def messaggio_finto() -> AIMessage:
    return AIMessage(
        content="Risposta inventata.",
        response_metadata={"stop_reason": "end_turn"},
        usage_metadata={
            "input_tokens": 1200,
            "output_tokens": 300,
            "total_tokens": 1500,
        },
    )


def test_t16_uso_solo_a_interruttore_acceso(monkeypatch):
    monkeypatch.setattr(src.config, "SALVA_DOMANDE", False)
    spento = rag.con_testo_della_risposta(
        {"domanda": "d", "messaggio": messaggio_finto()}
    )
    assert spento == {
        "domanda": "d",
        "risposta": "Risposta inventata.",
        "stop_reason_risposta": "end_turn",
    }
    monkeypatch.setattr(src.config, "SALVA_DOMANDE", True)
    acceso = rag.con_testo_della_risposta(
        {"domanda": "d", "messaggio": messaggio_finto()}
    )
    assert acceso["uso"] == {
        "input_tokens": 1200,
        "output_tokens": 300,
        "total_tokens": 1500,
    }
    assert {k: v for k, v in acceso.items() if k != "uso"} == spento


def test_t16_uso_vuoto_senza_metadati(monkeypatch):
    monkeypatch.setattr(src.config, "SALVA_DOMANDE", True)
    esito = rag.con_testo_della_risposta(
        {"messaggio": AIMessage(content="x", response_metadata={})}
    )
    assert esito["uso"] is None


def test_frammenti_senza_origini():
    documenti = [
        Document(page_content="uno", metadata={}),
        Document(page_content="due"),
    ]
    frammenti = rd.frammenti_della_risposta(documenti, [])
    assert [f["origini"] for f in frammenti] == [[], []]
    assert [f["posizione"] for f in frammenti] == [1, 2]
