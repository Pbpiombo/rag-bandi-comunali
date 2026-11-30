"""Filtro per bando, sotto-fermate 2.1 e 2.2 del 19e (docs/piano-fermata-2.md, sezione 13).

2.1: il bando trovato per nome (bando_per_nome di dettaglio_bando, regola
stretta), i gemelli per titolo e la funzione che decide su cosa filtrare
(bando_del_filtro). 2.2: la ricerca ristretta a un insieme di bandi
(cerca_nei_bandi), recupera_nel_bando e il ramo di prepara, che filtra solo
con FILTRO_PER_BANDO e ORDINE_C_LR accesi. 30/11/2026: FILTRO_SUI_GEMELLI,
spento, toglie il filtro quando il bando trovato ha un gemello; i test sulla
coppia lo accendono. Nessun modello vero.
"""

import json
import logging
import sqlite3
from dataclasses import replace
from fractions import Fraction

import numpy as np
import pytest
from langchain_core.documents import Document
from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

from src import motore as mo
from src.chains import rag
from src.chains.rag import bando_del_filtro
from src.chains.router import formatta_dati
from src.config import FILTRO_PER_BANDO, FILTRO_SUI_GEMELLI, SOGLIA_GEMELLI
from src.database import interrogazioni_bandi as ib
from src.database.modelli import Risultato
from src.motore import Frammenti, Motore
from src.recupero_documenti import bandi_con_avvisi
from tests.test_interrogazioni_bandi import BASE, DataFissa, bando
from tests.test_motore import EmbeddingsFinti, meta, unitario
from tests.test_vicini import db_con_ente  # noqa: F401 - fixture


@pytest.fixture
def db(conn, monkeypatch):
    """Il database di prova con una fonte e nessun bando, al 11/11/2026.

    Come `db` di tests/test_interrogazioni_bandi.py, senza l'Unione.
    """
    monkeypatch.setattr(ib, "date", DataFissa)
    conn.execute(
        "INSERT INTO fonti (codice, nome, url_base, schema_link, fonte, "
        "verificato_il) VALUES ('regione-toscana', 'Toscana', ?, '^/-/', 'prova', "
        "'2026-11-11')",
        (BASE,),
    )
    return conn


# Titoli veri dell'archivio al 30/11/2026 (data/processed/bandi.csv)
PMI_50 = "bando-2026-pmi-sovvenzioni-per-abbattere-interessi-e-7057d9"
PMI_EU = "bando-2026-pmi-sovvenzioni-per-abbattere-interessi-e-8cd3ac"
TITOLI_VERI = {
    PMI_50: "Bando 2026 Pmi: sovvenzioni per abbattere interessi e commissioni di "
    "garanzia su finanziamenti fino 50 mila euro",
    PMI_EU: "Bando 2026 Pmi: sovvenzioni per abbattere interessi e costi di garanzia "
    "su finanziamenti bancari EU-Blending",
    "cultura-missione-comune-2026": "Cultura Missione Comune 2026",
    "sport-missione-comune-2026": "Bando Sport Missione Comune 2026",
    "fondo-strade-piccoli-comuni-2026": "Fondo investimenti stradali nei piccoli "
    "Comuni - Avviso pubblico 2026",
    "parcheggi-2026": "Bando parcheggi 2026",
    "mercati-rionali-2026": "Avviso pubblico / Bando per la presentazione di "
    "progetti di investimento per la concessione di contributi a comuni su cui "
    "insistono mercati rionali",
}


def con_titoli_veri(conn) -> None:
    for id_bando, titolo in TITOLI_VERI.items():
        bando(conn, id_bando, titolo=titolo)


def esito(bando_per_nome, nome="dettaglio_bando"):
    return (nome, Risultato("testo", bando_per_nome=bando_per_nome))


def nessun_gemello(_id):
    return []


# --- l'interruttore ---


def test_interruttore_spento():
    assert FILTRO_PER_BANDO is False


def test_interruttore_dei_gemelli_spento():
    # decisione del 30/11/2026 (docs/piano-fermata-2.md, sezione 13.8)
    assert FILTRO_SUI_GEMELLI is False


# --- il passo della ricerca per nome ---


def test_il_passo_per_ciascun_passo(db):
    bando(db, "b-parcheggi", titolo="Bando parcheggi 2026")
    assert ib.trova_bandi_con_passo(db, "b-parcheggi")[0] == ib.PASSO_ID
    assert ib.trova_bandi_con_passo(db, "parcheggi 2026")[0] == ib.PASSO_TITOLO_INTERO
    assert ib.trova_bandi_con_passo(db, "2026 parcheggio")[0] == ib.PASSO_TITOLO_PAROLE
    assert ib.trova_bandi_con_passo(db, "piscine") == (None, [])
    for cercato in ("b-parcheggi", "parcheggi 2026", "2026 parcheggio", "piscine"):
        assert ib.trova_bandi(db, cercato) == ib.trova_bandi_con_passo(db, cercato)[1]


# --- bando_per_nome: solo con la regola stretta ---


def test_bando_per_nome_con_i_tre_passi_del_titolo(db):
    bando(db, "b-parcheggi", titolo="Bando parcheggi 2026")
    for cercato in ("b-parcheggi", "parcheggi 2026", "2026 parcheggio"):
        assert ib.dettaglio_bando(db, cercato).bando_per_nome == "b-parcheggi"


def test_bando_per_nome_vuoto_con_il_testo_dei_beneficiari(db):
    bando(
        db,
        "b-parcheggi",
        [("comune", None, "Comuni con un mutuo")],
        titolo="Bando parcheggi 2026",
    )
    r = ib.dettaglio_bando(db, "mutuo")
    assert r.trovato and "nei beneficiari o negli interventi" in r.testo
    assert r.bando_per_nome is None


def test_bando_per_nome_vuoto_con_la_corrispondenza_parziale(db):
    bando(db, "b-strade", titolo="Fondo investimenti stradali nei piccoli Comuni")
    r = ib.dettaglio_bando(db, "fondo strade MIT piccoli comuni")
    assert r.testo.startswith("Corrispondenza parziale")
    assert r.bando_per_nome is None


def test_bando_per_nome_vuoto_con_i_candidati_del_ripiego(db):
    # "sport" nel titolo, "mutuo" nei beneficiari: nessun passo trova un
    # bando, il ripiego del testo unito lo dà come candidato
    bando(
        db,
        "b-sport",
        [("comune", None, "Comuni con un mutuo")],
        titolo="Bando Sport 2026",
    )
    r = ib.dettaglio_bando(db, "sport mutuo")
    assert "Candidati tra i bandi non scaduti" in r.testo
    assert r.bando_per_nome is None


def test_bando_per_nome_vuoto_con_il_blocco_dei_candidati_aperti(db):
    bando(db, "b-caldaie-2021", titolo="Avviso caldaie 2021", scadenza="2021-06-30")
    bando(db, "b-energia", [("comune", None, "Comuni con una caldaia")])
    r = ib.dettaglio_bando(db, "caldaie")
    assert "sono tutti scaduti. Candidati" in r.testo
    assert r.bando_per_nome is None


def test_bando_per_nome_su_un_bando_scaduto_senza_candidati(db):
    bando(db, "b-musica", titolo="Educazione musicale 2026", scadenza="2026-10-01")
    r = ib.dettaglio_bando(db, "educazione musicale")
    assert r.testo.startswith("[#1] stato: scaduto il 2026-10-01")
    assert r.bando_per_nome == "b-musica"


def test_bando_per_nome_vuoto_con_una_natura_diversa_da_bando(db):
    bando(
        db,
        "b-musei",
        titolo="Bando Sistemi museali 2026",
        natura="non_bando",
        natura_motivo="contributo a enti già individuati",
    )
    r = ib.dettaglio_bando(db, "sistemi museali")
    assert r.trovato and "non e' un bando" in r.testo
    assert r.bando_per_nome is None


def test_bando_per_nome_vuoto_con_due_o_tre_bandi(db):
    bando(db, "b-neve-1", titolo="Bando Neve Spese di Funzionamento 2026")
    bando(db, "b-neve-2", titolo="Bando Neve Spese di Investimento 2026")
    r = ib.dettaglio_bando(db, "neve")
    assert r.trovato and r.testo.startswith("Più bandi corrispondono a 'neve' (2)")
    assert r.bando_per_nome is None


def test_il_campo_non_arriva_nel_testo_dato_al_modello(db):
    bando(db, "b-parcheggi", titolo="Bando parcheggi 2026")
    r = ib.dettaglio_bando(db, "parcheggi")
    assert r.bando_per_nome == "b-parcheggi"
    senza = replace(r, bando_per_nome=None)
    assert formatta_dati([("dettaglio_bando", r)]) == formatta_dati(
        [("dettaglio_bando", senza)]
    )


# --- gemelli per titolo ---


def test_i_due_pmi_sono_gemelli_esattamente_sulla_soglia(db):
    con_titoli_veri(db)
    quota = ib.quota_titoli(TITOLI_VERI[PMI_50], TITOLI_VERI[PMI_EU])
    assert quota == Fraction(7, 10) == SOGLIA_GEMELLI
    assert ib.gemelli_per_titolo(db, PMI_50) == [PMI_EU]
    assert ib.gemelli_per_titolo(db, PMI_EU) == [PMI_50]


def test_il_confronto_con_la_soglia_non_dipende_da_un_arrotondamento():
    # 0,1 * 7 in virgola mobile è 0,7000000000000001: una soglia calcolata
    # così lascerebbe fuori i Pmi, che stanno a 7/10 esatti
    assert isinstance(SOGLIA_GEMELLI, Fraction)
    quota = ib.quota_titoli(TITOLI_VERI[PMI_50], TITOLI_VERI[PMI_EU])
    assert isinstance(quota, Fraction)
    assert quota >= Fraction(1, 10) * 7


def test_cultura_e_sport_sono_gemelli(db):
    con_titoli_veri(db)
    assert ib.gemelli_per_titolo(db, "cultura-missione-comune-2026") == [
        "sport-missione-comune-2026"
    ]
    assert ib.gemelli_per_titolo(db, "sport-missione-comune-2026") == [
        "cultura-missione-comune-2026"
    ]


def test_il_fondo_strade_non_ha_gemelli(db):
    con_titoli_veri(db)
    assert ib.gemelli_per_titolo(db, "fondo-strade-piccoli-comuni-2026") == []
    assert ib.gemelli_per_titolo(db, "bando-che-non-c-e") == []


def test_i_gemelli_sono_simmetrici(db):
    # un titolo corto contenuto in uno lungo: una sola direzione arriva a 1
    con_titoli_veri(db)
    bando(db, "b-corto", titolo="Conciliazione vita-lavoro")
    bando(
        db,
        "b-lungo",
        titolo="Sostegno della conciliazione vita-lavoro: contributo per "
        "l'assunzione della lavoratrice indipendente",
    )
    ids = [r["id"] for r in db.execute("SELECT id FROM bandi")]
    for a in ids:
        for b in ib.gemelli_per_titolo(db, a):
            assert a in ib.gemelli_per_titolo(db, b)
    assert ib.gemelli_per_titolo(db, "b-corto") == ["b-lungo"]
    assert ib.gemelli_per_titolo(db, "b-lungo") == ["b-corto"]


# --- bando_del_filtro: una riga per ogni caso della regola ---


def test_un_bando_solo_con_avvisi_filtra_su_quello():
    filtro = bando_del_filtro([esito("A")], {"A", "B"}, nessun_gemello)
    assert filtro == {"A"}


def test_bando_con_gemello_tutti_e_due_con_avvisi_filtra_sulla_coppia():
    filtro = bando_del_filtro(
        [esito("A")], {"A", "B"}, lambda i: ["B"], sui_gemelli=True
    )
    assert filtro == {"A", "B"}


def test_gemello_senza_avvisi_nessun_filtro():
    filtro = bando_del_filtro([esito("A")], {"A"}, lambda i: ["B"], sui_gemelli=True)
    assert filtro == frozenset()


def test_due_o_tre_bandi_trovati_nessun_filtro(db):
    bando(db, "b-neve-1", titolo="Bando Neve Spese di Funzionamento 2026")
    bando(db, "b-neve-2", titolo="Bando Neve Spese di Investimento 2026")
    esiti = [("dettaglio_bando", ib.dettaglio_bando(db, "neve"))]
    con_avvisi = {"b-neve-1", "b-neve-2"}
    assert bando_del_filtro(esiti, con_avvisi, nessun_gemello) == frozenset()


def test_nessun_bando_nessun_filtro():
    assert bando_del_filtro([], {"A"}, nessun_gemello) == frozenset()
    assert bando_del_filtro([esito(None)], {"A"}, nessun_gemello) == frozenset()


def test_bando_senza_avvisi_nessun_filtro():
    assert bando_del_filtro([esito("A")], {"B"}, nessun_gemello) == frozenset()


def test_contano_solo_gli_esiti_di_dettaglio_bando():
    altri = [esito("A", nome="bandi_per_tema"), esito("A", nome="popolazione")]
    assert bando_del_filtro(altri, {"A"}, nessun_gemello) == frozenset()


def test_piu_chiamate_filtrano_solo_se_danno_lo_stesso_bando():
    con_avvisi = {"A", "B"}
    stesso = [esito("A"), esito("A")]
    assert bando_del_filtro(stesso, con_avvisi, nessun_gemello) == {"A"}
    diversi = [esito("A"), esito("B")]
    assert bando_del_filtro(diversi, con_avvisi, nessun_gemello) == frozenset()
    con_vuoto = [esito("A"), esito(None)]
    assert bando_del_filtro(con_vuoto, con_avvisi, nessun_gemello) == frozenset()


def test_gemelli_non_transitivi_solo_quelli_diretti():
    # A gemello di B, B di C, A non di C
    gemelli = {"A": ["B"], "B": ["A", "C"], "C": ["B"]}

    def filtro(bando, con_avvisi):
        return bando_del_filtro(
            [esito(bando)], con_avvisi, gemelli.get, sui_gemelli=True
        )

    con_avvisi = {"A", "B", "C"}
    assert filtro("A", con_avvisi) == {"A", "B"}
    assert filtro("B", con_avvisi) == {"A", "B", "C"}
    assert filtro("C", con_avvisi) == {"B", "C"}
    # se C non ha avvisi, cercando B nessun filtro; cercando A sì
    solo_ab = {"A", "B"}
    assert filtro("B", solo_ab) == frozenset()
    assert filtro("A", solo_ab) == {"A", "B"}


def test_i_pmi_filtrano_sulla_coppia(db):
    con_titoli_veri(db)
    esiti = [("dettaglio_bando", ib.dettaglio_bando(db, "fino 50 mila euro"))]
    assert esiti[0][1].bando_per_nome == PMI_50
    filtro = bando_del_filtro(
        esiti,
        {PMI_50, PMI_EU},
        lambda i: ib.gemelli_per_titolo(db, i),
        sui_gemelli=True,
    )
    assert filtro == {PMI_50, PMI_EU}


# --- FILTRO_SUI_GEMELLI spento (decisione del 30/11/2026, sezione 13.8) ---


def test_gemelli_con_l_interruttore_spento_nessun_filtro():
    # di default e con sui_gemelli=False: nessun filtro, anche con tutti e
    # due i bandi con avvisi
    assert bando_del_filtro([esito("A")], {"A", "B"}, lambda i: ["B"]) == frozenset()
    spento = bando_del_filtro(
        [esito("A")], {"A", "B"}, lambda i: ["B"], sui_gemelli=False
    )
    assert spento == frozenset()


def test_senza_gemelli_l_interruttore_non_cambia_il_filtro():
    for sui_gemelli in (False, True):
        filtro = bando_del_filtro(
            [esito("A")], {"A", "B"}, nessun_gemello, sui_gemelli=sui_gemelli
        )
        assert filtro == {"A"}


def test_i_pmi_e_cultura_con_l_interruttore_spento_nessun_filtro(db):
    con_titoli_veri(db)
    con_avvisi = {
        PMI_50,
        PMI_EU,
        "cultura-missione-comune-2026",
        "sport-missione-comune-2026",
    }
    for cercato, atteso in (
        ("fino 50 mila euro", PMI_50),
        ("EU-Blending", PMI_EU),
        ("Cultura Missione Comune 2026", "cultura-missione-comune-2026"),
        ("Sport Missione Comune 2026", "sport-missione-comune-2026"),
    ):
        r = ib.dettaglio_bando(db, cercato)
        assert r.bando_per_nome == atteso
        filtro = bando_del_filtro(
            [("dettaglio_bando", r)], con_avvisi, lambda i: ib.gemelli_per_titolo(db, i)
        )
        assert filtro == frozenset()


# --- quali bandi hanno avvisi: sha256, mai id_bando da solo ---

METADATI = [
    meta("avviso.pdf", 1, id_bando="parcheggi-2026", sha256="x"),
    meta("avviso.pdf", 2, id_bando="parcheggi-2026", sha256="x"),
    meta("mercati.pdf", 1, id_bando="mercati-rionali-2026"),
    meta("sempre.pdf", 1),
]


def test_bandi_con_avvisi_dal_metadato_sha256():
    assert bandi_con_avvisi(METADATI) == {"parcheggi-2026"}


def test_il_motore_calcola_i_bandi_con_avvisi_al_caricamento():
    frammenti = Frammenti.da_righe(
        ["a1", "a2", "m1", "s1"],
        ["alfa", "beta", "gamma", "delta"],
        METADATI,
        [unitario(1, 0, 0), unitario(0, 1, 0), unitario(0, 0, 1), unitario(1, 1, 0)],
    )
    motore = Motore(frammenti, EmbeddingsFinti({}, unitario(1, 0, 0)))
    assert motore.bandi_con_avvisi == {"parcheggi-2026"}


def test_i_mercati_rionali_non_si_filtrano_mai(db):
    con_titoli_veri(db)
    r = ib.dettaglio_bando(db, "mercati rionali")
    assert r.bando_per_nome == "mercati-rionali-2026"
    filtro = bando_del_filtro(
        [("dettaglio_bando", r)],
        bandi_con_avvisi(METADATI),
        lambda i: ib.gemelli_per_titolo(db, i),
    )
    assert filtro == frozenset()


# --- 2.2: la ricerca ristretta a un insieme di bandi ---

# Tre bandi con avvisi (cultura e sport gemelli per titolo, parcheggi no), un
# documento di sempre con id_bando senza sha256 (come mercati-rionali-2026)
# e frammenti senza bando
TITOLI_FINTI = {
    "cultura-2026": "Cultura Missione Comune 2026",
    "sport-2026": "Bando Sport Missione Comune 2026",
    "parcheggi-2026": "Bando parcheggi 2026",
}
SEGRETO = "987.654"
RIGHE_FINTE = [
    ("cultura-2026", "cultura.pdf", "x", ["cultura teatro spese", "cultura musei", "cultura spese ammesse"]),
    ("sport-2026", "sport.pdf", "y", ["sport palestre spese", "sport campi", "sport spese ammesse"]),
    ("parcheggi-2026", "parcheggi.pdf", "z", ["parcheggi spese", "parcheggi aree", "parcheggi spese ammesse"]),
    ("mercati-2026", "mercati.pdf", None, ["mercati spese", "mercati banchi"]),
    (None, "sempre.pdf", None, [f"spese comuni {n}" for n in range(6)]),
]  # fmt: skip


def motore_con_tre_bandi(contesti=None, pari_merito=False) -> mo.Motore:
    """pari_merito: tutti i vettori uguali, quindi la ricerca per significato
    ordina solo per id."""
    righe = []
    asse = 0
    for id_bando, fonte, sha, frasi in RIGHE_FINTE:
        for n, frase in enumerate(frasi, start=1):
            altro = {}
            if id_bando:
                altro["id_bando"] = id_bando
            if sha:
                altro["sha256"] = sha
            if id_bando in TITOLI_FINTI:
                altro["titolo"] = TITOLI_FINTI[id_bando]
            asse += 1
            vettore = (
                unitario(1.0, 0.0, 0.0)
                if pari_merito
                else unitario(1.0, 0.1 * (asse % 7), 0.05 * asse)
            )
            righe.append((f"{fonte}-{n:02d}", frase, meta(fonte, n, **altro), vettore))
    righe.sort(key=lambda r: r[0])
    frammenti = Frammenti.da_righe(
        [r[0] for r in righe],
        [r[1] for r in righe],
        [r[2] for r in righe],
        [r[3] for r in righe],
        contesti,
    )
    return Motore(frammenti, EmbeddingsFinti({}, unitario(1.0, 0.3, 0.2)))


def chiavi(risultati) -> list:
    return [(d.metadata["fonte"], d.metadata["chunk_num"]) for d, _, _ in risultati]


@pytest.mark.parametrize("domanda", ["spese ammesse", "cultura teatro", "palestre", ""])
@pytest.mark.parametrize("id_bando", ["cultura-2026", "sport-2026", "mercati-2026"])
def test_un_bando_solo_uguale_a_cerca_nel_bando(domanda, id_bando):
    motore = motore_con_tre_bandi()
    for k, ampiezza in ((30, mo.AMPIEZZA), (2, 1)):
        atteso = motore.cerca_nel_bando(domanda, id_bando, k, ampiezza)
        assert motore.cerca_nei_bandi(domanda, {id_bando}, k, ampiezza) == atteso


@pytest.mark.parametrize("id_bando", ["cultura-2026", "sport-2026"])
def test_a_pari_merito_lo_stesso_ordine_di_cerca_nel_bando(id_bando):
    # vettori tutti uguali e nessuna parola in comune: decide solo il pari
    # merito della ricerca per significato, che va per id
    motore = motore_con_tre_bandi(pari_merito=True)
    for ampiezza in (mo.AMPIEZZA, 2):
        atteso = motore.cerca_nel_bando("xyz", id_bando, 30, ampiezza)
        assert len(atteso) == min(3, ampiezza)
        assert motore.cerca_nei_bandi("xyz", {id_bando}, 30, ampiezza) == atteso


def test_la_coppia_da_frammenti_di_tutti_e_due_e_di_nessun_altro():
    motore = motore_con_tre_bandi()
    coppia = {"cultura-2026", "sport-2026"}
    risultati = motore.cerca_nei_bandi("spese ammesse", coppia, 30)
    assert {d.metadata.get("id_bando") for d, _, _ in risultati} == coppia
    assert len(risultati) == 6


# --- 2.2: recupera_nel_bando ---


class MotoreRegistrato:
    """Registra le richieste a cerca_nei_bandi; dà due frammenti per bando."""

    def __init__(self) -> None:
        self.richieste: list = []
        self.contesti = {("c.pdf", 1): "contesto"}

    def cerca_nei_bandi(self, domanda, id_bandi, k):
        self.richieste.append((domanda, frozenset(id_bandi), k))
        return [
            (
                Document(
                    page_content=f"{b} {n}",
                    metadata={"fonte": f"{b}.pdf", "chunk_num": n},
                ),
                1.0,
                [f"densa #{n}"],
            )
            for b in sorted(id_bandi)
            for n in (1, 2)
        ]


class RiordinoRegistrato:
    """Rovescia l'ordine dei candidati; registra domanda, candidati e contesti."""

    def __init__(self) -> None:
        self.chiamate: list = []

    def riordina_candidati(self, domanda, candidati, contesti, k):
        self.chiamate.append((domanda, list(candidati), contesti, k))
        rovesciati = list(reversed(candidati))[:k]
        return [
            (d, 0.5, [*o, f"riordino #{n}"])
            for n, (d, _, o) in enumerate(rovesciati, start=1)
        ]


def test_recupera_nel_bando_chiama_la_ricerca_ristretta_sulla_domanda_ripulita():
    motore, riordino = MotoreRegistrato(), RiordinoRegistrato()
    uscita = rag.recupera_nel_bando(
        motore,
        riordino,
        "Il bando  parcheggi 2026 chiede un progetto",
        {"parcheggi-2026"},
        {"parcheggi-2026": "Bando parcheggi 2026"},
        k=10,
    )
    ripulita = "Il chiede un progetto?"
    assert motore.richieste == [(ripulita, {"parcheggi-2026"}, rag.CANDIDATI_RIORDINO)]
    [(domanda, candidati, contesti, k)] = riordino.chiamate
    assert (domanda, k) == (ripulita, 10)
    assert contesti == motore.contesti
    assert all(o[0].startswith("bando: ") for _, _, o in candidati)
    assert uscita[0][2] == ["bando: densa #2", "riordino #1"]


def test_recupera_nel_bando_sulla_coppia_ripulisce_con_i_due_titoli():
    motore, riordino = MotoreRegistrato(), RiordinoRegistrato()
    rag.recupera_nel_bando(
        motore,
        riordino,
        "Il bando Sport Missione Comune 2026: spese ammesse",
        {"cultura-2026", "sport-2026"},
        TITOLI_FINTI,
        k=10,
    )
    [(domanda, bandi, _)] = motore.richieste
    assert bandi == {"cultura-2026", "sport-2026"}
    # con le sole parole del titolo di cultura il tratto resterebbe intero
    assert domanda == "Il : spese ammesse?"


# --- 2.2: il ramo di prepara ---


@pytest.fixture
def db_con_bandi(db_con_ente):  # noqa: F811
    c = sqlite3.connect(db_con_ente)
    for id_bando, titolo in TITOLI_FINTI.items():
        bando(c, id_bando, titolo=titolo, scadenza="2027-12-31")
    bando(c, "mercati-2026", titolo="Bando mercati rionali 2026", scadenza="2027-12-31")
    c.commit()
    c.close()
    return db_con_ente


def test_titoli_dei_bandi_da_sqlite(db_con_bandi):
    assert rag.titoli_dei_bandi({"cultura-2026", "parcheggi-2026"}) == {
        "cultura-2026": "Cultura Missione Comune 2026",
        "parcheggi-2026": "Bando parcheggi 2026",
    }


def router_dettaglio(*id_bandi) -> str:
    return json.dumps(
        {
            "documenti": True,
            "interrogazioni": [
                {"nome": "dettaglio_bando", "parametri": {"id_bando": i}}
                for i in id_bandi
            ],
        }
    )


def catena_finta(
    monkeypatch, router, *, ordine, filtro, gemelli=False, motore=None, riordino=None
):
    """La catena con router fisso, modello finto e gli interruttori dati."""
    ricevuti: list = []

    def modello(valore):
        ricevuti.append(valore.to_string())
        return AIMessage(content="ok")

    monkeypatch.setattr(
        rag, "costruisci_router", lambda: RunnableLambda(lambda _e: router)
    )
    monkeypatch.setattr(rag, "ChatAnthropic", lambda **_: RunnableLambda(modello))
    monkeypatch.setattr(rag, "ORDINE_C_LR", ordine)
    monkeypatch.setattr(rag, "FILTRO_PER_BANDO", filtro)
    monkeypatch.setattr(rag, "FILTRO_SUI_GEMELLI", gemelli)
    catena = rag.costruisci_catena(
        "11111111111",
        recupero=motore or motore_con_tre_bandi(),
        riordino=riordino or RiordinoRegistrato(),
    )
    return catena, ricevuti


def test_filtro_acceso_cerca_solo_nel_bando_trovato(db_con_bandi, monkeypatch):
    catena, _ = catena_finta(
        monkeypatch, router_dettaglio("parcheggi-2026"), ordine=True, filtro=True
    )
    esito = catena.invoke("Quali spese sono ammesse?")
    assert esito["filtro_bando"] == ["parcheggi-2026"]
    assert {d.metadata["id_bando"] for d in esito["documenti"]} == {"parcheggi-2026"}
    assert all(o[0].startswith("bando: ") for o in esito["origini"])
    assert all(o[-1].startswith("riordino #") for o in esito["origini"])


def test_filtro_acceso_su_un_gemello_cerca_nella_coppia(db_con_bandi, monkeypatch):
    catena, _ = catena_finta(
        monkeypatch,
        router_dettaglio("cultura-2026"),
        ordine=True,
        filtro=True,
        gemelli=True,
    )
    esito = catena.invoke("Quali spese sono ammesse?")
    assert esito["filtro_bando"] == ["cultura-2026", "sport-2026"]
    assert {d.metadata["id_bando"] for d in esito["documenti"]} == {
        "cultura-2026",
        "sport-2026",
    }


def test_filtro_acceso_gemelli_spento_su_un_gemello_cerca_in_tutto(
    db_con_bandi, monkeypatch
):
    monkeypatch.setattr(rag, "recupera_nel_bando", vietata("recupera_nel_bando"))
    chiamate: list = []
    riordinati_veri = rag.recupera_riordinati

    def riordinati_registrati(*a, **o):
        chiamate.append(1)
        return riordinati_veri(*a, **o)

    monkeypatch.setattr(rag, "recupera_riordinati", riordinati_registrati)
    catena, _ = catena_finta(
        monkeypatch, router_dettaglio("cultura-2026"), ordine=True, filtro=True
    )
    esito = catena.invoke("Quali spese sono ammesse?")
    assert chiamate == [1]
    assert esito["filtro_bando"] is None
    assert not any(o[0].startswith("bando: ") for o in esito["origini"])
    assert any(
        d.metadata.get("id_bando") not in {"cultura-2026", "sport-2026"}
        for d in esito["documenti"]
    )


def test_filtro_acceso_mai_sui_bandi_senza_avvisi(db_con_bandi, monkeypatch):
    catena, _ = catena_finta(
        monkeypatch, router_dettaglio("mercati-2026"), ordine=True, filtro=True
    )
    esito = catena.invoke("Quali spese sono ammesse?")
    assert esito["filtro_bando"] is None
    assert not any(o[0].startswith("bando: ") for o in esito["origini"])


def test_filtro_acceso_i_vicini_vengono_dopo_il_riordino(db_con_bandi, monkeypatch):
    dati_ai_vicini: list = []
    vicini_veri = rag.con_vicini

    def vicini_registrati(risultati, frammento, spostamenti):
        dati_ai_vicini.append(chiavi(risultati))
        return vicini_veri(risultati, frammento, spostamenti)

    usciti: list = []
    nel_bando_vero = rag.recupera_nel_bando

    def nel_bando_registrato(*a, **o):
        risultati = nel_bando_vero(*a, **o)
        usciti.append(chiavi(risultati))
        return risultati

    monkeypatch.setattr(rag, "con_vicini", vicini_registrati)
    monkeypatch.setattr(rag, "recupera_nel_bando", nel_bando_registrato)
    catena, _ = catena_finta(
        monkeypatch, router_dettaglio("parcheggi-2026"), ordine=True, filtro=True
    )
    esito = catena.invoke("Quali spese sono ammesse?")
    assert usciti != []
    assert dati_ai_vicini == usciti
    documenti = [
        (d.metadata["fonte"], d.metadata["chunk_num"]) for d in esito["documenti"]
    ]
    assert documenti == usciti[0]


def vietata(nome):
    def _(*_a, **_o):
        raise AssertionError(f"{nome} chiamata")

    return _


def test_interruttore_del_filtro_spento_prepara_come_prima(db_con_bandi, monkeypatch):
    monkeypatch.setattr(rag, "recupera_nel_bando", vietata("recupera_nel_bando"))
    monkeypatch.setattr(rag, "bandi_da_filtrare", vietata("bandi_da_filtrare"))
    chiamate: list = []
    riordinati_veri = rag.recupera_riordinati

    def riordinati_registrati(*a, **o):
        chiamate.append(1)
        return riordinati_veri(*a, **o)

    monkeypatch.setattr(rag, "recupera_riordinati", riordinati_registrati)
    catena, _ = catena_finta(
        monkeypatch, router_dettaglio("parcheggi-2026"), ordine=True, filtro=False
    )
    esito = catena.invoke("Quali spese sono ammesse?")
    assert chiamate == [1]
    assert esito["filtro_bando"] is None
    assert any(
        d.metadata.get("id_bando") != "parcheggi-2026" for d in esito["documenti"]
    )


def test_ordine_c_lr_spento_nessun_filtro_e_lo_dice_il_registro(
    db_con_bandi, monkeypatch, caplog
):
    monkeypatch.setattr(rag, "recupera_nel_bando", vietata("recupera_nel_bando"))
    monkeypatch.setattr(rag, "bandi_da_filtrare", vietata("bandi_da_filtrare"))
    chiamate: list = []
    recupera_vera = rag.recupera

    def recupera_registrata(recupero, domanda, k=10):
        chiamate.append(k)
        return recupera_vera(recupero, domanda, k=k)

    monkeypatch.setattr(rag, "recupera", recupera_registrata)
    with caplog.at_level(logging.WARNING, logger="src.chains.rag"):
        catena, _ = catena_finta(
            monkeypatch, router_dettaglio("parcheggi-2026"), ordine=False, filtro=True
        )
    esito = catena.invoke("Quali spese sono ammesse?")
    assert chiamate == [10]
    assert esito["filtro_bando"] is None
    assert "FILTRO_PER_BANDO acceso senza l'ordine c-LR" in caplog.text


class RiordinatoreSegreto:
    """Voto alto alle coppie che contengono il segreto, poi in ordine di arrivo."""

    def __init__(self) -> None:
        self.coppie: list = []

    def predict(self, coppie, show_progress_bar=False):
        self.coppie.append(list(coppie))
        return np.asarray(
            [
                [0.0, 1.0 if SEGRETO in t else -0.01 * i]
                for i, (_, t) in enumerate(coppie)
            ]
        )


def test_il_contesto_non_esce_sul_percorso_filtrato(db_con_bandi, monkeypatch):
    from src.verification.controllo import verifica

    motore = motore_con_tre_bandi(
        contesti={("parcheggi.pdf", 2): f"Contributo massimo {SEGRETO} euro"}
    )
    riordinatore = RiordinatoreSegreto()
    catena, ricevuti = catena_finta(
        monkeypatch,
        router_dettaglio("parcheggi-2026"),
        ordine=True,
        filtro=True,
        motore=motore,
        riordino=mo.Riordino(riordinatore),
    )
    esito = catena.invoke("Qual è il contributo massimo?")
    assert esito["filtro_bando"] == ["parcheggi-2026"]
    # il contesto è arrivato al riordino, e il suo frammento è il primo
    assert any(SEGRETO in t for _, t in riordinatore.coppie[0])
    primo = esito["documenti"][0].metadata
    assert (primo["fonte"], primo["chunk_num"]) == ("parcheggi.pdf", 2)
    # ma non al modello, né nel contesto, né nei documenti, né al verificatore
    assert len(ricevuti) == 1
    assert SEGRETO not in ricevuti[0]
    assert SEGRETO not in esito["contesto"]
    for d in esito["documenti"]:
        assert SEGRETO not in d.page_content
        assert SEGRETO not in repr(d.metadata)
    risposta = (
        f"Il contributo massimo è di {SEGRETO} euro (fonte: [1], ente, atto, pag. 1)."
    )
    esiti = verifica(risposta, esito["documenti"], esito["esiti_dati"])
    [dato] = [e for e in esiti if e.valore.startswith("987")]
    assert dato.stato == "non_trovato"
