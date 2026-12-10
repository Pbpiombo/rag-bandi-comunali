"""Tappa 7 del 19e, giro 1: scelta e selezione dei bandi senza pagina.

docs/piano-tappa-7.md, sezione 5 (T1, T2, T4-T10; T3 è il test esistente
con RIFERIMENTO_SPENTO in tests/test_fermata_5.py). Router e modello finti,
nessun modello vero, nessuna rete. Le funzioni pure sul database in memoria
(conn di tests/conftest.py); la catena, che apre SQLite da sé con
connetti(), sul database su file temporaneo (db_su_file di conftest). I
bandi di prova si aggiungono dentro i test.
"""

import hashlib
import json
import sqlite3
from datetime import date

import pytest
from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

import src.config
from src import motore as mo
from src import selezione_bandi as sb
from src.chains import rag
from src.chains.router import formatta_dati
from src.database import interrogazioni_bandi as ib
from src.database.interrogazioni_bandi import data_fissata
from src.database.modelli import Risultato
from tests.test_filtro_bando import RiordinoRegistrato
from tests.test_interrogazioni_bandi import BASE, DataFissa, bando
from tests.test_motore import EmbeddingsFinti, meta, unitario
from tests.test_vicini import db_con_ente  # noqa: F401 - fixture

ENTE = "11111111111"

# Titoli veri dell'archivio al 30/11/2026 per i due Pmi (come in
# tests/test_filtro_bando.py); gli altri bandi sono di prova
PMI_50 = "bando-2026-pmi-sovvenzioni-per-abbattere-interessi-e-7057d9"
PMI_EU = "bando-2026-pmi-sovvenzioni-per-abbattere-interessi-e-8cd3ac"
BANDI_DI_PROVA = {
    PMI_50: {
        "titolo": "Bando 2026 Pmi: sovvenzioni per abbattere interessi e "
        "commissioni di garanzia su finanziamenti fino 50 mila euro",
        "scadenza": None,
        "a_sportello": 1,
    },
    PMI_EU: {
        "titolo": "Bando 2026 Pmi: sovvenzioni per abbattere interessi e costi "
        "di garanzia su finanziamenti bancari EU-Blending",
        "scadenza": None,
        "a_sportello": 1,
    },
    "cultura-2026": {
        "titolo": "Cultura Missione Comune 2026",
        "scadenza": "2027-03-31",
        "dotazione": 5_000_000,
    },
    "sport-2026": {
        "titolo": "Bando Sport Missione Comune 2026",
        "scadenza": "2027-03-31",
        "dotazione": 42_000_000,
    },
    "parcheggi-2026": {"titolo": "Bando parcheggi 2026", "scadenza": "2027-12-31"},
}
# Frammenti del motore finto: i due Pmi, Cultura e Sport con avvisi (sha256);
# parcheggi con id_bando senza sha256, quindi senza avvisi; un documento di
# sempre senza bando
FRAMMENTI_DI_PROVA = [
    (PMI_50, "pmi50.pdf", "a", ["commissioni di garanzia ammesse", "pmi spese"]),
    (PMI_EU, "pmieu.pdf", "b", ["costi di garanzia EU-Blending", "pmi spese eu"]),
    ("cultura-2026", "cultura.pdf", "c", ["cultura spese ammesse", "cultura musei"]),
    ("sport-2026", "sport.pdf", "d", ["sport spese ammesse", "sport palestre"]),
    ("parcheggi-2026", "parcheggi.pdf", None, ["parcheggi spese"]),
    (None, "sempre.pdf", None, [f"spese comuni {n}" for n in range(4)]),
]


def con_i_bandi_di_prova(c) -> None:
    for id_bando, campi in BANDI_DI_PROVA.items():
        bando(c, id_bando, **campi)


@pytest.fixture
def db(conn, monkeypatch):
    """Il database in memoria con una fonte e i bandi di prova, al 11/11/2026."""
    monkeypatch.setattr(ib, "date", DataFissa)
    conn.execute(
        "INSERT INTO fonti (codice, nome, url_base, schema_link, fonte, "
        "verificato_il) VALUES ('regione-toscana', 'Toscana', ?, '^/-/', 'prova', "
        "'2026-11-11')",
        (BASE,),
    )
    con_i_bandi_di_prova(conn)
    return conn


@pytest.fixture
def db_catena(db_con_ente):  # noqa: F811
    """Il database su file per la catena: bandi di prova e popolazione dell'ente."""
    c = sqlite3.connect(db_con_ente)
    con_i_bandi_di_prova(c)
    c.execute(
        "INSERT INTO popolazione (codice_ente, anno, residenti, fonte) "
        "VALUES (?, 2026, 1834, 'prova')",
        (ENTE,),
    )
    c.commit()
    c.close()
    return db_con_ente


def motore_di_prova() -> mo.Motore:
    righe = []
    asse = 0
    for id_bando, fonte, sha, frasi in FRAMMENTI_DI_PROVA:
        for n, frase in enumerate(frasi, start=1):
            altro = {}
            if id_bando:
                altro["id_bando"] = id_bando
            if sha:
                altro["sha256"] = sha
            asse += 1
            vettore = unitario(1.0, 0.1 * (asse % 5), 0.05 * asse)
            righe.append((f"{fonte}-{n:02d}", frase, meta(fonte, n, **altro), vettore))
    righe.sort(key=lambda r: r[0])
    frammenti = mo.Frammenti.da_righe(
        [r[0] for r in righe],
        [r[1] for r in righe],
        [r[2] for r in righe],
        [r[3] for r in righe],
        None,
    )
    return mo.Motore(frammenti, EmbeddingsFinti({}, unitario(1.0, 0.3, 0.2)))


# Gli interruttori di main che la catena legge
SPENTI_SU_MAIN = {
    "ORDINE_C_LR": False,
    "FILTRO_PER_BANDO": False,
    "FILTRO_SUI_GEMELLI": False,
    "SPOSTAMENTI_VICINI": (),
    "DIAGNOSI_ONLINE": False,
}


def decisione(*chiamate, documenti=True) -> str:
    """Il testo del router finto: le chiamate sono (nome, parametri)."""
    return json.dumps(
        {
            "documenti": documenti,
            "interrogazioni": [{"nome": n, "parametri": p} for n, p in chiamate],
        }
    )


def dettaglio(cercato: str) -> tuple:
    return ("dettaglio_bando", {"id_bando": cercato})


def catena_registrata(monkeypatch, router: str, *, acceso: bool, ramo=False):
    """La catena con router e modello finti che registrano le richieste.

    ramo: ORDINE_C_LR e FILTRO_PER_BANDO accesi, con il motore di prova e un
    riordinatore finto (come sul ramo di prova); altrimenti gli interruttori
    di main e il motore di prova come recupero.
    """
    entrate_router: list = []
    ricevuti: list = []

    def router_finto(entrata):
        entrate_router.append(entrata)
        return router

    def modello(valore):
        ricevuti.append(valore.to_string())
        return AIMessage(content="ok")

    monkeypatch.setattr(rag, "costruisci_router", lambda: RunnableLambda(router_finto))
    monkeypatch.setattr(rag, "ChatAnthropic", lambda **_: RunnableLambda(modello))
    for nome, valore in SPENTI_SU_MAIN.items():
        monkeypatch.setattr(rag, nome, valore)
    monkeypatch.setattr(rag, "SELEZIONE_BANDI", acceso)
    if ramo:
        monkeypatch.setattr(rag, "ORDINE_C_LR", True)
        monkeypatch.setattr(rag, "FILTRO_PER_BANDO", True)
        catena = rag.costruisci_catena(
            ENTE, recupero=motore_di_prova(), riordino=RiordinoRegistrato()
        )
    else:
        catena = rag.costruisci_catena(ENTE, recupero=motore_di_prova())
    return catena, entrate_router, ricevuti


def chiedi(catena, entrata) -> dict:
    with data_fissata(date(2026, 12, 7)):
        return catena.invoke(entrata)


# --- T1: interruttore spento su main ---


def test_selezione_spenta_su_main():
    assert src.config.SELEZIONE_BANDI is False


def test_massimo_bandi_selezionati():
    # decisione 3 del 07/12/2026
    assert src.config.MASSIMO_BANDI_SELEZIONATI == 3
    assert sb.MASSIMO_BANDI_SELEZIONATI == 3


# --- T2: confine C4 ---

DOMANDA_C4 = "Il bando Pmi copre le commissioni di garanzia?"
ROUTER_C4 = decisione(
    dettaglio("Bando 2026 Pmi"), ("bandi_per_tema", {"tema": "credito"})
)
# Impronta delle richieste al router e al modello per DOMANDA_C4, calcolata
# il 07/12/2026 sul codice di prima della tappa (a70b733, rag.py non ancora
# toccato), con la domanda passata come stringa e gli interruttori di main
RIFERIMENTO_C4 = "864a9782738ef7ed"
ENTRATE_C4 = {
    "stringa": DOMANDA_C4,
    "dizionario": {"domanda": DOMANDA_C4},
    "senza scelti": {"domanda": DOMANDA_C4, "bandi_scelti": ()},
}


def impronta(entrate_router: list, ricevuti: list) -> str:
    return hashlib.sha256(
        json.dumps([entrate_router, ricevuti], ensure_ascii=False).encode("utf-8")
    ).hexdigest()[:16]


@pytest.mark.parametrize("acceso", [False, True])
@pytest.mark.parametrize("forma", list(ENTRATE_C4))
def test_confine_c4_senza_bandi_scelti_richieste_identiche(
    db_catena, monkeypatch, forma, acceso
):
    catena, entrate_router, ricevuti = catena_registrata(
        monkeypatch, ROUTER_C4, acceso=acceso
    )
    esito = chiedi(catena, ENTRATE_C4[forma])
    assert len(entrate_router) == 1
    assert len(ricevuti) == 1
    assert impronta(entrate_router, ricevuti) == RIFERIMENTO_C4
    assert esito["domanda"] == DOMANDA_C4


def test_a_interruttore_spento_l_esito_non_ha_chiavi_nuove(db_catena, monkeypatch):
    catena, _, _ = catena_registrata(monkeypatch, ROUTER_C4, acceso=False)
    esito = chiedi(catena, {"domanda": DOMANDA_C4, "bandi_scelti": (PMI_50,)})
    assert not {"bandi_scelti", "candidati", "selezione_ignorata"} & set(esito)


def test_a_interruttore_spento_i_bandi_scelti_si_ignorano(db_catena, monkeypatch):
    catena, entrate_router, ricevuti = catena_registrata(
        monkeypatch, ROUTER_C4, acceso=False
    )
    chiedi(catena, {"domanda": DOMANDA_C4, "bandi_scelti": (PMI_50,)})
    assert impronta(entrate_router, ricevuti) == RIFERIMENTO_C4


def test_a_interruttore_acceso_l_esito_ha_scelti_e_candidati(db_catena, monkeypatch):
    catena, _, _ = catena_registrata(monkeypatch, ROUTER_C4, acceso=True)
    esito = chiedi(catena, DOMANDA_C4)
    assert esito["bandi_scelti"] == ()
    assert esito["candidati"] == (PMI_50, PMI_EU)
    assert esito["selezione_ignorata"] is False


# --- T4: candidati_della_domanda ---


def r_titolo(*ids):
    return ("dettaglio_bando", Risultato("t", bandi_per_titolo=list(ids)))


def r_nome(id_bando):
    return ("dettaglio_bando", Risultato("t", bando_per_nome=id_bando))


GEMELLI = {
    "a": ["b"],
    "b": ["a"],
    "solo": [],
    "molti": ["m1", "m2", "m3"],
    "tre": ["t2", "t3"],
}


def gemelli_di(i):
    return GEMELLI.get(i, [])


def test_candidati_due_e_tre_bandi_per_titolo():
    assert sb.candidati_della_domanda([r_titolo("x", "y")], gemelli_di) == ("x", "y")
    assert sb.candidati_della_domanda([r_titolo("x", "y", "z")], gemelli_di) == (
        "x",
        "y",
        "z",
    )


def test_candidati_bando_per_nome_con_gemelli():
    assert sb.candidati_della_domanda([r_nome("a")], gemelli_di) == ("a", "b")
    assert sb.candidati_della_domanda([r_nome("tre")], gemelli_di) == (
        "tre",
        "t2",
        "t3",
    )


def test_nessun_candidato_con_un_bando_senza_gemelli():
    assert sb.candidati_della_domanda([r_nome("solo")], gemelli_di) == ()


def test_nessun_candidato_oltre_il_massimo():
    assert sb.candidati_della_domanda([r_nome("molti")], gemelli_di) == ()
    assert sb.candidati_della_domanda([r_titolo("p", "q", "r", "s")], gemelli_di) == ()
    assert sb.candidati_della_domanda([r_titolo("p", "q", "r")], gemelli_di, 2) == ()


def test_nessun_candidato_dal_ripiego_o_dal_testo_dei_beneficiari(db):
    # ripiego: nessun titolo, candidati del testo unito
    db.execute(
        "UPDATE bandi SET beneficiari = 'imprese per arnie e miele' WHERE id IN (?, ?)",
        (PMI_50, PMI_EU),
    )
    ripiego = ib.dettaglio_bando(db, "arnie miele")
    assert "nessuno è stato scelto" in ripiego.testo
    assert len(ripiego.voci) == 2
    # testo dei beneficiari: i due Pmi nominano la parola fuori dal titolo
    db.execute(
        "INSERT INTO beneficiari_bando (id_bando, tipo, soggetto, frase, origine) "
        "VALUES (?, 'altra_impresa', 'apicoltori', 'apicoltori', 'estrazione'), "
        "(?, 'altra_impresa', 'apicoltori', 'apicoltori', 'estrazione')",
        (PMI_50, PMI_EU),
    )
    nel_testo = ib.dettaglio_bando(db, "apicoltori")
    assert "nei beneficiari o negli interventi (2)" in nel_testo.testo
    for risultato in (ripiego, nel_testo):
        esiti = [("dettaglio_bando", risultato)]
        assert sb.candidati_della_domanda(esiti, gemelli_di) == ()


def test_candidati_solo_se_tutte_le_chiamate_danno_lo_stesso_insieme():
    stesso = [r_titolo("a", "b"), r_nome("a")]
    assert sb.candidati_della_domanda(stesso, gemelli_di) == ("a", "b")
    diversi = [r_titolo("x", "y"), r_nome("a")]
    assert sb.candidati_della_domanda(diversi, gemelli_di) == ()


def test_caso_misto_un_bando_per_nome_senza_candidati_toglie_il_riquadro():
    # decisioni del 07/12 e del 09/12/2026: la domanda nomina già un bando
    for per_nome in ("solo", "molti"):
        misto = [r_titolo("a", "b"), r_nome(per_nome)]
        assert sb.candidati_della_domanda(misto, gemelli_di) == ()
        assert (
            sb.candidati_della_domanda([r_nome("a"), r_nome(per_nome)], gemelli_di)
            == ()
        )
    assert (
        sb.candidati_della_domanda([r_titolo("x", "y"), r_nome("molti")], gemelli_di)
        == ()
    )
    # un bando per nome con gemelli entro il massimo resta un candidato
    assert sb.candidati_della_domanda(
        [r_titolo("a", "b"), r_nome("a")], gemelli_di
    ) == (
        "a",
        "b",
    )
    # una chiamata senza bando per nome non toglie il riquadro
    assert sb.candidati_della_domanda(
        [r_titolo("a", "b"), r_nome(None)], gemelli_di
    ) == (
        "a",
        "b",
    )


def test_candidati_solo_dalle_chiamate_dettaglio_bando():
    altro = ("bandi_per_tema", Risultato("t", bandi_per_titolo=["x", "y"]))
    assert sb.candidati_della_domanda([altro], gemelli_di) == ()
    assert sb.candidati_della_domanda([], gemelli_di) == ()


# --- T5: bandi_per_titolo di dettaglio_bando ---


def test_bandi_per_titolo_con_due_bandi_del_titolo(db):
    r = ib.dettaglio_bando(db, "Bando 2026 Pmi")
    assert r.bandi_per_titolo == [PMI_50, PMI_EU]
    assert r.bando_per_nome is None
    assert r.trovato is True
    assert r.testo.startswith(
        "Più bandi corrispondono a 'Bando 2026 Pmi' (2): ecco il dettaglio di tutti."
    )
    assert [v.url for v in r.voci] == [BASE + PMI_50, BASE + PMI_EU]


def test_bandi_per_titolo_con_tre_bandi_del_titolo(db):
    for anno in (2025, 2026, 2027):
        bando(db, f"cop-{anno}", titolo=f"Coproduzioni audiovisive {anno}")
    r = ib.dettaglio_bando(db, "coproduzioni audiovisive")
    assert r.bandi_per_titolo == ["cop-2025", "cop-2026", "cop-2027"]


def test_bandi_per_titolo_con_le_parole_simili(db):
    r = ib.dettaglio_bando(db, "missione comune")
    assert r.bandi_per_titolo == ["sport-2026", "cultura-2026"]


def test_bandi_per_titolo_vuota_negli_altri_casi(db):
    # un bando solo: bando_per_nome, non bandi_per_titolo
    assert ib.dettaglio_bando(db, "parcheggi").bandi_per_titolo == []
    # oltre tre: l'elenco breve
    for anno in (2023, 2024, 2025, 2026):
        bando(db, f"tax-{anno}", titolo=f"Tax credit {anno}")
    oltre = ib.dettaglio_bando(db, "tax credit")
    assert "nessuno è stato scelto" in oltre.testo
    assert oltre.bandi_per_titolo == []
    # una natura diversa da bando
    bando(
        db,
        "pagina-parcheggi",
        titolo="Pagina parcheggi informativa",
        natura="non_bando",
        natura_motivo="pagina informativa",
    )
    assert ib.dettaglio_bando(db, "parcheggi").bandi_per_titolo == []
    # nessun bando
    assert ib.dettaglio_bando(db, "zzz inesistente").bandi_per_titolo == []


def test_bandi_per_titolo_vuota_nel_testo_dei_beneficiari(db):
    db.execute(
        "INSERT INTO beneficiari_bando (id_bando, tipo, soggetto, frase, origine) "
        "VALUES (?, 'altra_impresa', 'apicoltori', 'apicoltori', 'estrazione'), "
        "(?, 'altra_impresa', 'apicoltori', 'apicoltori', 'estrazione')",
        (PMI_50, PMI_EU),
    )
    r = ib.dettaglio_bando(db, "apicoltori")
    assert len(r.voci) == 2
    assert r.bandi_per_titolo == []


def test_bandi_per_titolo_vuota_con_il_blocco_dei_candidati_aperti(db):
    for anno in (2020, 2021):
        bando(
            db,
            f"caldaie-{anno}",
            titolo=f"Caldaie scuole {anno}",
            scadenza=f"{anno}-06-30",
        )
    bando(db, "efficienza-2026", titolo="Efficienza energetica edifici")
    db.execute(
        "UPDATE bandi SET beneficiari = 'Comuni per caldaie delle scuole' "
        "WHERE id = 'efficienza-2026'"
    )
    r = ib.dettaglio_bando(db, "caldaie scuole")
    assert "sono tutti scaduti. Candidati" in r.testo
    assert r.bandi_per_titolo == []


def test_bandi_per_titolo_non_arriva_nel_testo_dato_al_modello(db):
    r = ib.dettaglio_bando(db, "Bando 2026 Pmi")
    assert r.bandi_per_titolo
    senza = Risultato(r.testo, r.fonti, r.trovato, r.voci, r.da_approfondire)
    assert formatta_dati([("dettaglio_bando", r)]) == formatta_dati(
        [("dettaglio_bando", senza)]
    )


# --- T6: filtro solo sul bando scelto della coppia Pmi (C3) ---


def test_scelto_un_pmi_il_filtro_e_solo_su_quello(db_catena, monkeypatch):
    assert rag.FILTRO_SUI_GEMELLI is False
    catena, _, _ = catena_registrata(monkeypatch, ROUTER_C4, acceso=True, ramo=True)
    esito = chiedi(catena, {"domanda": DOMANDA_C4, "bandi_scelti": (PMI_50,)})
    assert esito["filtro_bando"] == [PMI_50]
    assert {d.metadata["id_bando"] for d in esito["documenti"]} == {PMI_50}
    assert all(o[0].startswith("bando: ") for o in esito["origini"])


@pytest.mark.parametrize(
    "cercato", ["Bando 2026 Pmi", BANDI_DI_PROVA[PMI_50]["titolo"]]
)
def test_senza_scelta_nessun_filtro_sui_pmi_anche_a_interruttore_acceso(
    db_catena, monkeypatch, cercato
):
    catena, _, _ = catena_registrata(
        monkeypatch, decisione(dettaglio(cercato)), acceso=True, ramo=True
    )
    esito = chiedi(catena, DOMANDA_C4)
    assert esito["filtro_bando"] is None
    assert esito["candidati"] == (PMI_50, PMI_EU)
    assert not any(o[0].startswith("bando: ") for o in esito["origini"])


def test_scelto_un_bando_senza_avvisi_nessun_filtro(db_catena, monkeypatch):
    catena, _, _ = catena_registrata(monkeypatch, ROUTER_C4, acceso=True, ramo=True)
    esito = chiedi(catena, {"domanda": DOMANDA_C4, "bandi_scelti": ("parcheggi-2026",)})
    assert esito["filtro_bando"] is None
    assert esito["bandi_scelti"] == ("parcheggi-2026",)


# --- T7: D6, i dati dei bandi scelti al posto delle chiamate del router ---


def blocchi(dati: str) -> list[str]:
    """Le intestazioni dei blocchi dei DATI, senza la fonte."""
    return [
        riga.split(" | fonte:")[0]
        for riga in dati.splitlines()
        if riga.startswith("[D") and " interrogazione: " in riga
    ]


TITOLO_PMI_50 = BANDI_DI_PROVA[PMI_50]["titolo"]
TITOLO_PMI_EU = BANDI_DI_PROVA[PMI_EU]["titolo"]


def test_con_un_bando_scelto_i_dati_sono_solo_suoi(db_catena, monkeypatch):
    router = decisione(
        ("bandi_per_tema", {"tema": "credito"}),
        dettaglio("Bando 2026 Pmi"),
        ("bandi_aperti_per_ente", {}),
        # due bandi per titolo: nessun bando per nome, quindi niente D5
        dettaglio("missione comune"),
    )
    catena, _, ricevuti = catena_registrata(monkeypatch, router, acceso=True)
    esito = chiedi(catena, {"domanda": DOMANDA_C4, "bandi_scelti": (PMI_50,)})
    assert blocchi(esito["dati"]) == [
        "[D1] interrogazione: bandi_per_tema",
        "[D2] interrogazione: dettaglio_bando",
        "[D3] interrogazione: bandi_aperti_per_ente",
        "[D4] interrogazione: popolazione dell'ente (aggiunta dal programma)",
    ]
    assert TITOLO_PMI_50 in ricevuti[0]
    assert TITOLO_PMI_EU not in ricevuti[0]
    assert "Missione Comune" not in esito["dati"]
    assert esito["bandi_scelti"] == (PMI_50,)
    assert esito["candidati"] == ()


def test_senza_chiamate_del_router_i_bandi_scelti_vanno_in_testa(
    db_catena, monkeypatch
):
    router = decisione(("bandi_per_tema", {"tema": "credito"}))
    catena, _, _ = catena_registrata(monkeypatch, router, acceso=True)
    esito = chiedi(
        catena, {"domanda": DOMANDA_C4, "bandi_scelti": ("sport-2026", PMI_50)}
    )
    assert blocchi(esito["dati"]) == [
        "[D1] interrogazione: dettaglio_bando",
        "[D2] interrogazione: dettaglio_bando",
        "[D3] interrogazione: bandi_per_tema",
        "[D4] interrogazione: popolazione dell'ente (aggiunta dal programma)",
    ]
    assert esito["dati"].index("Bando Sport Missione") < esito["dati"].index(
        TITOLO_PMI_50
    )


def test_con_i_bandi_scelti_si_cerca_nei_documenti_anche_se_il_router_dice_no(
    db_catena, monkeypatch
):
    router = decisione(dettaglio("Bando 2026 Pmi"), documenti=False)
    catena, _, _ = catena_registrata(monkeypatch, router, acceso=True)
    senza = chiedi(catena, DOMANDA_C4)
    assert senza["documenti"] == []
    con = chiedi(catena, {"domanda": DOMANDA_C4, "bandi_scelti": (PMI_50,)})
    assert con["documenti"]


def test_con_i_bandi_scelti_funzione_pura():
    a = ("bandi_per_tema", Risultato("a"))
    d1 = ("dettaglio_bando", Risultato("d1"))
    b = ("bandi_aperti_per_ente", Risultato("b"))
    d2 = ("dettaglio_bando", Risultato("d2"))
    s1 = ("dettaglio_bando", Risultato("s1"))
    s2 = ("dettaglio_bando", Risultato("s2"))
    assert sb.con_i_bandi_scelti([a, d1, b, d2], [s1, s2]) == [a, s1, s2, b]
    assert sb.con_i_bandi_scelti([d1, a], [s1]) == [s1, a]
    assert sb.con_i_bandi_scelti([a, b], [s1]) == [s1, a, b]


# --- T8: D5, un altro bando nominato per nome ---


def test_un_bando_per_nome_fuori_dalla_selezione_la_fa_ignorare(db_catena, monkeypatch):
    router = decisione(dettaglio("Bando parcheggi 2026"))
    catena, _, ricevuti = catena_registrata(monkeypatch, router, acceso=True)
    esito = chiedi(catena, {"domanda": DOMANDA_C4, "bandi_scelti": (PMI_50,)})
    assert esito["selezione_ignorata"] is True
    assert esito["bandi_scelti"] == ()
    assert "Bando parcheggi 2026" in ricevuti[0]
    assert TITOLO_PMI_50 not in ricevuti[0]
    # la richiesta è quella di oggi, senza selezione
    catena_oggi, _, ricevuti_oggi = catena_registrata(monkeypatch, router, acceso=False)
    chiedi(catena_oggi, DOMANDA_C4)
    assert ricevuti == ricevuti_oggi


def test_selezione_ignorata_funzione_pura():
    assert sb.selezione_ignorata([r_nome("x")], {"a"}) is True
    assert sb.selezione_ignorata([r_nome("a")], {"a"}) is False
    # due o tre bandi per titolo non bastano, né il ripiego
    assert sb.selezione_ignorata([r_titolo("x", "y")], {"a"}) is False
    assert sb.selezione_ignorata([r_nome(None)], {"a"}) is False
    assert sb.selezione_ignorata([("bandi_per_tema", Risultato("t"))], {"a"}) is False


# --- Correzione A del 09/12/2026: la scelta di un gemello dal riquadro ---


def test_scelto_il_gemello_dal_riquadro_la_selezione_vale(db_catena, monkeypatch):
    # il router trova PMI_50 per nome; nel riquadro l'utente sceglie PMI_EU
    router = decisione(dettaglio(TITOLO_PMI_50))
    catena, _, ricevuti = catena_registrata(monkeypatch, router, acceso=True)
    esito = chiedi(
        catena,
        {
            "domanda": DOMANDA_C4,
            "bandi_scelti": (PMI_EU,),
            "proposti": (PMI_50, PMI_EU),
        },
    )
    assert esito["selezione_ignorata"] is False
    assert esito["bandi_scelti"] == (PMI_EU,)
    assert esito["candidati"] == ()
    assert TITOLO_PMI_EU in ricevuti[0]
    assert TITOLO_PMI_50 not in ricevuti[0]


def test_un_terzo_bando_fuori_dai_proposti_fa_ancora_ignorare(db_catena, monkeypatch):
    router = decisione(dettaglio("Bando parcheggi 2026"))
    catena, _, ricevuti = catena_registrata(monkeypatch, router, acceso=True)
    esito = chiedi(
        catena,
        {
            "domanda": DOMANDA_C4,
            "bandi_scelti": (PMI_EU,),
            "proposti": (PMI_50, PMI_EU),
        },
    )
    assert esito["selezione_ignorata"] is True
    assert esito["bandi_scelti"] == ()
    assert "Bando parcheggi 2026" in ricevuti[0]
    assert TITOLO_PMI_EU not in ricevuti[0]


def test_selezione_ignorata_con_i_proposti_funzione_pura():
    # un bando per nome tra i proposti non conta; fuori dai proposti sì
    assert sb.selezione_ignorata([r_nome("a")], {"b"}, ("a", "b")) is False
    assert sb.selezione_ignorata([r_nome("c")], {"b"}, ("a", "b")) is True
    # senza proposti, la regola di prima
    assert sb.selezione_ignorata([r_nome("a")], {"b"}) is True


# --- T9: filtro_dei_scelti (D7) ---


def test_filtro_dei_scelti_tutti_con_avvisi():
    assert sb.filtro_dei_scelti(("a",), {"a", "b"}) == frozenset({"a"})
    assert sb.filtro_dei_scelti(("a", "b"), {"a", "b", "c"}) == frozenset({"a", "b"})


def test_filtro_dei_scelti_uno_senza_avvisi_nessun_filtro():
    assert sb.filtro_dei_scelti(("a", "z"), {"a", "b"}) == frozenset()
    assert sb.filtro_dei_scelti(("z",), {"a"}) == frozenset()


def test_filtro_dei_scelti_senza_scelti_nessun_filtro():
    assert sb.filtro_dei_scelti((), {"a"}) == frozenset()


# --- T10: differenze ---


def test_differenze_dei_pmi_le_parole_del_titolo(db):
    d50, deu = sb.differenze(db, (PMI_50, PMI_EU))
    assert (d50.id_bando, deu.id_bando) == (PMI_50, PMI_EU)
    assert d50.parole_proprie == ("commissioni", "fino", "mila", "euro")
    assert deu.parole_proprie == ("costi", "bancari", "Blending")
    # stessi campi: nessuno compare
    assert d50.campi == ()
    assert deu.campi == ()


def test_differenze_di_cultura_e_sport_la_dotazione(db):
    cultura, sport = sb.differenze(db, ("cultura-2026", "sport-2026"))
    assert cultura.parole_proprie == ("Cultura",)
    assert sport.parole_proprie == ("Sport",)
    assert cultura.campi == (("dotazione", "5.000.000 euro"),)
    assert sport.campi == (("dotazione", "42.000.000 euro"),)


def test_differenze_ogni_riga_ha_indirizzo_e_fonte(db):
    for d in sb.differenze(db, (PMI_50, PMI_EU, "cultura-2026")):
        assert d.url == BASE + d.id_bando
        assert d.fonte == "prova (dati estratti il 2026-11-11)"


def test_differenze_la_scadenza_con_lo_stato_calcolato(db):
    bando(db, "cop-2025", titolo="Coproduzioni 2025", scadenza="2025-06-30")
    bando(
        db,
        "cop-2026",
        titolo="Coproduzioni 2026",
        scadenza="2027-06-30",
        contributo_max=100_000,
        contributo_perc=80,
    )
    vecchio, nuovo = sb.differenze(db, ("cop-2025", "cop-2026"))
    assert dict(vecchio.campi) == {
        "scadenza": "2025-06-30, scaduto",
        "contributo massimo": "non indicato",
        "percentuale del contributo": "non indicata",
    }
    assert dict(nuovo.campi) == {
        "scadenza": "2027-06-30, aperto",
        "contributo massimo": "100.000 euro",
        "percentuale del contributo": "80%",
    }
    assert vecchio.parole_proprie == ("2025",)


def test_differenze_a_sportello(db):
    bando(db, "x-1", titolo="Bando x uno", a_sportello=1, scadenza=None)
    bando(db, "x-2", titolo="Bando x due", a_sportello=0, scadenza=None)
    uno, due = sb.differenze(db, ("x-1", "x-2"))
    assert dict(uno.campi) == {"a sportello": "sì"}
    assert dict(due.campi) == {"a sportello": "no"}


def test_differenze_id_assente_si_salta(db):
    assert [d.id_bando for d in sb.differenze(db, ("zzz", PMI_50))] == [PMI_50]


# --- Giro 3, fetta B: aggiungere e togliere dalla selezione (T15g) ---


def test_aggiungi_in_ordine_con_l_origine():
    s = sb.Selezione("ente")
    s = sb.aggiungi(s, "a", "elenco")
    s = sb.aggiungi(s, "b", "scelta tra candidati")
    assert s.bandi == ("a", "b")
    assert s.origine == {"a": "elenco", "b": "scelta tra candidati"}
    assert s.ente == "ente"


def test_aggiungi_un_bando_gia_selezionato_non_cambia_niente():
    s = sb.aggiungi(sb.Selezione("ente"), "a", "scelta tra candidati")
    assert sb.aggiungi(s, "a", "elenco") == s


def test_aggiungi_con_la_selezione_piena_non_aggiunge():
    s = sb.Selezione("ente")
    for i in ("a", "b", "c"):
        s = sb.aggiungi(s, i, "elenco", massimo=3)
    assert sb.piena(s, 3)
    assert sb.aggiungi(s, "d", "elenco", massimo=3) == s
    assert not sb.piena(sb.togli(s, "b"), 3)


def test_aggiungi_origine_sconosciuta():
    with pytest.raises(ValueError):
        sb.aggiungi(sb.Selezione("ente"), "a", "altro")


def test_togli_il_bando_e_la_sua_origine():
    s = sb.Selezione("ente", proposta=sb.Proposta("d", ("a", "x")))
    for i in ("a", "b", "c"):
        s = sb.aggiungi(s, i, "elenco")
    tolta = sb.togli(s, "b")
    assert tolta.bandi == ("a", "c")
    assert tolta.origine == {"a": "elenco", "c": "elenco"}
    assert tolta.proposta == s.proposta
    # un bando non selezionato: niente cambia
    assert sb.togli(s, "z") == s


def test_togli_tutti_lascia_ente_e_proposta():
    s = sb.aggiungi(
        sb.Selezione("ente", proposta=sb.Proposta("d", ("a", "x"))), "a", "elenco"
    )
    vuota = sb.togli_tutti(s)
    assert vuota.bandi == ()
    assert vuota.origine == {}
    assert vuota.ente == "ente"
    assert vuota.proposta == s.proposta


# --- T18: id_bando di VoceBando, mai nel testo per il modello ---


def test_t18_numera_riempie_id_bando_e_i_dati_non_cambiano(db):
    import dataclasses

    esiti = [
        ("dettaglio_bando", ib.dettaglio_bando(db, "Bando 2026 Pmi")),
        ("dettaglio_bando", ib.dettaglio_bando(db, "parcheggi")),
    ]
    assert [v.id_bando for v in esiti[0][1].voci] == [PMI_50, PMI_EU]
    assert [v.id_bando for v in esiti[1][1].voci] == ["parcheggi-2026"]
    # gli stessi esiti con le voci senza id: i DATI per il modello sono
    # identici, byte per byte
    senza_id = [
        (
            nome,
            dataclasses.replace(
                r, voci=[dataclasses.replace(v, id_bando="") for v in r.voci]
            ),
        )
        for nome, r in esiti
    ]
    assert formatta_dati(esiti) == formatta_dati(senza_id)
    # e il testo del risultato non porta l'id fuori dall'indirizzo
    for _, r in esiti:
        for v in r.voci:
            assert v.id_bando not in r.testo.replace(BASE + v.id_bando, "")


# --- Giro 4: valore mancante accordato al campo (ritocco 1) ---


def test_differenze_valore_mancante_accordato_al_campo(db):
    bando(db, "vuoto-1", titolo="Bando vuoto uno", scadenza=None)
    bando(
        db,
        "pieno-2",
        titolo="Bando pieno due",
        scadenza="2027-06-30",
        dotazione=1_000_000,
        contributo_max=100_000,
        contributo_perc=80,
    )
    vuoto, _ = sb.differenze(db, ("vuoto-1", "pieno-2"))
    assert dict(vuoto.campi) == {
        "scadenza": "non indicata",
        "dotazione": "non indicata",
        "contributo massimo": "non indicato",
        "percentuale del contributo": "non indicata",
    }


# --- Giro 4: lo stato dei candidati (ritocco 2) ---

OGGI_PROVA = "2026-11-11"


def stato(db, id_bando: str) -> str:
    riga = db.execute("SELECT * FROM bandi WHERE id = ?", (id_bando,)).fetchone()
    return sb.stato_del_candidato(db, riga, OGGI_PROVA)


def test_stato_del_candidato_aperto(db):
    bando(db, "aperto", scadenza="2027-06-30")
    assert stato(db, "aperto") == "aperto"


def test_stato_del_candidato_scaduto(db):
    bando(db, "vecchio", scadenza="2025-06-30")
    assert stato(db, "vecchio") == "scaduto il 2025-06-30"


def test_stato_del_candidato_senza_scadenza_non_a_sportello(db):
    bando(db, "senza", scadenza=None, a_sportello=0)
    assert stato(db, "senza") == "scadenza non indicata"


def test_stato_del_candidato_a_sportello_con_la_regola_di_dettaglio_bando(db):
    bando(db, "sportello", scadenza=None, a_sportello=1, pubblicato_il="2026-05-01")
    riga = db.execute("SELECT * FROM bandi WHERE id = 'sportello'").fetchone()
    assert stato(db, "sportello") == ib.stato_sportello(riga, OGGI_PROVA)
    assert stato(db, "sportello").startswith("a sportello")
    assert "esaurito" not in stato(db, "sportello")


def test_stato_del_candidato_sportello_probabilmente_esaurito(db):
    bando(db, "esaurito", scadenza=None, a_sportello=1, pubblicato_il="2023-01-01")
    assert stato(db, "esaurito").startswith("a sportello")
    assert stato(db, "esaurito").endswith(
        "pubblicato da oltre 2 anni: probabilmente esaurito"
    )


def test_stato_del_candidato_sportello_con_scadenza_futura(db):
    bando(db, "fino", scadenza="2027-01-31", a_sportello=1, pubblicato_il="2023-01-01")
    assert stato(db, "fino") == (
        "a sportello fino al 2027-01-31, verificare la disponibilità delle risorse"
    )


def test_stato_del_candidato_con_le_finestre(db):
    from tests.test_interrogazioni_bandi import FINESTRE_LAUREA, scadenze

    bando(db, "laurea", scadenza="2027-07-15")
    scadenze(db, "laurea", FINESTRE_LAUREA)
    assert stato(db, "laurea").startswith("finestra aperta fino al 2026-12-11")


def test_stato_del_candidato_sospeso_prima_di_tutto(db):
    from tests.test_sospensioni import sospendi

    bando(db, "sospeso", scadenza="2027-06-30")
    sospendi(db, "sospeso", dal="2026-07-08")
    assert stato(db, "sospeso") == "sospeso"
    # anche se la scadenza è passata: il primo caso è la sospensione
    bando(db, "sospeso-scaduto", scadenza="2025-06-30")
    sospendi(db, "sospeso-scaduto", dal="2025-01-08")
    assert stato(db, "sospeso-scaduto") == "sospeso"


def test_stato_del_candidato_sospeso_in_parte_non_conta(db):
    from tests.test_sospensioni import sospendi

    bando(db, "in-parte", scadenza="2027-06-30")
    sospendi(db, "in-parte", ambito="in_parte", dal="2026-07-08")
    assert stato(db, "in-parte") == "aperto"


def test_differenze_portano_lo_stato_di_ogni_bando(db):
    bando(db, "cop-2025", titolo="Coproduzioni 2025", scadenza="2025-06-30")
    bando(db, "cop-2026", titolo="Coproduzioni 2026", scadenza="2027-06-30")
    vecchio, nuovo = sb.differenze(db, ("cop-2025", "cop-2026"))
    assert vecchio.stato == "scaduto il 2025-06-30"
    assert nuovo.stato == "aperto"
