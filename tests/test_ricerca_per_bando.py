"""Ricerche della griglia della tappa 6b (docs/piano-tappa-6b.md, sezione 6.1).

Radici di Snowball, famiglie, colonne S (schede), P (parole) e R
(significato), concordanza. Frammenti e titoli finti; il database solo per
le famiglie lette da SQLite (in memoria, conftest).
"""

from importlib.metadata import version

import pytest

from src import ricerca_per_bando as rb
from src.database.modelli import Risultato, VoceBando
from src.database.repertorio import REPERTORIO
from tests.test_filtro_bando import db  # noqa: F401 - fixture
from tests.test_interrogazioni_bandi import bando

# --- radici fissate (attese scritte prima, decisione del 17/12/2026) ---


def test_versione_di_snowball_fissata():
    assert version("snowballstemmer") == "3.1.1"


def test_arnie_e_arnia_hanno_la_stessa_radice():
    r = rb.Radici()
    assert r.radice("arnie") == r.radice("arnia")


def test_chianina_ha_una_radice_sua():
    r = rb.Radici()
    altre = ["bovini", "bovina", "razza", "chiana", "china", "arnie", "miele"]
    assert r.radice("chianina")
    assert r.radice("chianina") not in {r.radice(p) for p in altre}


def test_le_radici_vengono_dalle_parole_di_tokenizza():
    r = rb.Radici()
    assert r.radici("Le ARNIE, l'arnia") == [
        r.radice("le"),
        r.radice("arnie"),
        r.radice("arnia"),
    ]


# --- famiglie ---

TITOLI = {
    "api-2026": "Sostegno apicoltura montana",
    "bovini-2026": "Aiuti acquisto riproduttori",
    "cultura-2026": "Cultura Missione Comune 2026",
    "sport-2026": "Bando Sport Missione Comune 2026",
    "strade-2026": "Fondo strade comunali",
    "parcheggi-2026": "Bando parcheggi 2026",
    "mercati-2026": "Mercati rionali",
}
FAMIGLIE = rb.famiglie_dai_titoli(TITOLI)


def test_famiglie_dai_titoli_gemelli_insieme():
    assert FAMIGLIE.famiglia("sport-2026") == "cultura-2026"
    assert FAMIGLIE.membri["cultura-2026"] == ("cultura-2026", "sport-2026")
    for i in set(TITOLI) - {"cultura-2026", "sport-2026"}:
        assert FAMIGLIE.membri[i] == (i,)
    assert FAMIGLIE.famiglia("sconosciuto") is None
    assert FAMIGLIE.famiglia(None) is None


def test_famiglie_componenti_connesse_anche_senza_gemello_diretto(monkeypatch):
    # a gemello di b, b di c, a non di c: una famiglia sola
    coppie = {frozenset({"A", "B"}), frozenset({"B", "C"})}
    monkeypatch.setattr(
        rb, "quota_titoli", lambda x, y: 1 if frozenset({x, y}) in coppie else 0
    )
    f = rb.famiglie_dai_titoli({"a": "A", "b": "B", "c": "C", "d": "D"})
    assert f.membri == {"a": ("a", "b", "c"), "d": ("d",)}
    assert f.famiglia("c") == "a"


def test_famiglie_dal_database_solo_natura_bando(db):  # noqa: F811
    bando(db, "cultura-2026", titolo="Cultura Missione Comune 2026")
    bando(db, "sport-2026", titolo="Bando Sport Missione Comune 2026")
    bando(db, "parcheggi-2026", titolo="Bando parcheggi 2026")
    bando(
        db,
        "pagina-2026",
        titolo="Cultura Missione Comune 2026 notizie",
        natura="non_bando",
        natura_motivo="notizia",
    )
    f = rb.famiglie_dal_database(db)
    assert f.membri == {
        "cultura-2026": ("cultura-2026", "sport-2026"),
        "parcheggi-2026": ("parcheggi-2026",),
    }
    assert f.famiglia("pagina-2026") is None


# --- P: parole negli avvisi ---


def fr(id_bando, testo, pagina=1, sha="s"):
    meta = {"fonte": f"{id_bando}.pdf", "page": pagina, "chunk_num": pagina}
    if id_bando:
        meta["id_bando"] = id_bando
    if sha:
        meta["sha256"] = sha
    return testo, meta


ARCHIVIO = [
    fr("api-2026", "contributo per arnie e miele, domanda entro marzo"),
    fr("api-2026", "spese per alveari nuovi, contributo", pagina=4),
    fr("bovini-2026", "contributo per bovini di razza chianina, domanda"),
    fr("cultura-2026", "contributo per musei, domanda"),
    fr("sport-2026", "contributo per palestre e teatro, domanda", pagina=2),
    fr("strade-2026", "contributo per strade e ponti, domanda"),
    fr("parcheggi-2026", "contributo per parcheggi e strade, domanda"),
    # id_bando senza sha256 (come i mercati rionali): non è un avviso
    fr("mercati-2026", "mercati con chianina, arnie e torri", sha=None),
    # un bando che non ha famiglia (non è di natura bando)
    fr("pagina-2026", "telescopio", sha="t"),
    # un documento di sempre
    fr(None, "teatro comunale e telescopio", sha=None),
]


def indice(archivio=ARCHIVIO, famiglie=FAMIGLIE) -> rb.IndiceParole:
    return rb.IndiceParole([t for t, _ in archivio], [m for _, m in archivio], famiglie)


def famiglie_di(proposte) -> list[str]:
    return [p.famiglia for p in proposte]


def test_radice_in_una_sola_famiglia_porta_la_famiglia():
    (p,) = indice().proponi("Ho delle arnie?")
    assert p == rb.Proposta(
        "api-2026", ("api-2026",), parole=("arnie",), fonte="api-2026.pdf", pagina=1
    )


def test_conta_solo_i_frammenti_di_avviso_dei_bandi_con_famiglia():
    ix = indice()
    # mercati-2026 ha "chianina" senza sha256: la radice resta unica
    assert ix.famiglie_per_radice[rb.Radici().radice("chianina")] == {"bovini-2026"}
    assert famiglie_di(ix.proponi("bovini di razza chianina")) == ["bovini-2026"]
    # "torri" sta solo nel frammento senza sha256, "telescopio" in un bando
    # senza famiglia e in un documento di sempre: nessuna radice indicativa
    assert ix.proponi("torri") == ()
    assert ix.proponi("telescopio") == ()


def test_radice_in_piu_di_tre_famiglie_non_e_indicativa():
    # "contributo" e "domanda" stanno negli avvisi di 5 famiglie
    assert indice().proponi("contributo domanda") == ()


def test_nessuna_radice_indicativa_niente():
    assert indice().proponi("una parola assente") == ()
    assert indice().proponi("") == ()


def test_due_gemelli_sono_una_famiglia_e_un_posto():
    ix = indice()
    r = rb.Radici()
    assert ix.famiglie_per_radice[r.radice("musei")] == {"cultura-2026"}
    assert ix.famiglie_per_radice[r.radice("teatro")] == {"cultura-2026"}
    (p,) = ix.proponi("musei e teatro")
    assert p.famiglia == "cultura-2026"
    assert p.parole == ("musei", "teatro")


def test_piu_di_tre_famiglie_con_radice_unica_P_tace():
    ix = indice()
    assert ix.proponi("arnie chianina teatro ponti") == ()
    assert sorted(famiglie_di(ix.proponi("arnie chianina teatro"))) == [
        "api-2026",
        "bovini-2026",
        "cultura-2026",
    ]


def test_le_famiglie_della_radice_unica_prima_poi_le_altre():
    # "ponti" solo strade; "strade" in strade e parcheggi
    ix = indice()
    assert famiglie_di(ix.proponi("strade e ponti")) == [
        "strade-2026",
        "parcheggi-2026",
    ]
    assert famiglie_di(ix.proponi("strade")) == ["parcheggi-2026", "strade-2026"]


TITOLI_DIVERSI = ["zebre", "giraffe", "leoni", "orsi", "lupi", "aquile", "cervi"]


def archivio_ordine(gruppi: dict[str, str]):
    """Un frammento di avviso per famiglia, titoli che non si somigliano."""
    titoli = dict(zip(gruppi, TITOLI_DIVERSI, strict=False))
    famiglie = rb.famiglie_dai_titoli(titoli)
    assert len(famiglie.membri) == len(gruppi)
    # documenti di sempre senza le parole cercate: con pochi frammenti che le
    # hanno tutti, rank_bm25 darebbe loro un peso negativo
    sempre = [fr(None, f"documento di sempre numero {n}", sha=None) for n in range(8)]
    archivio = [fr(f, testo) for f, testo in gruppi.items()] + sempre
    return indice(archivio, famiglie)


def test_ordine_prima_il_numero_di_radici_indicative():
    # a e g: due radici in 2 famiglie (somma 1); b, h e i: tre radici in 3
    # famiglie (somma 1). a ha il BM25 più alto e l'id più piccolo: i tre
    # posti vanno comunque alle famiglie con tre radici
    ix = archivio_ordine(
        {
            "a": "fiume fiume fiume ponte ponte ponte",
            "b": "torre forno grotta e altre parole lunghe del testo",
            "g": "fiume ponte",
            "h": "torre forno grotta",
            "i": "torre forno grotta",
        }
    )
    assert sorted(famiglie_di(ix.proponi("fiume ponte torre forno grotta"))) == [
        "b",
        "h",
        "i",
    ]


def test_la_radice_unica_entra_anche_se_l_ordine_la_lascerebbe_fuori():
    # u: una radice sola, unica; a, b, c, d: due radici in 2 famiglie
    # ciascuna. Per l'ordine u verrebbe dopo le quattro, fuori dai tre posti:
    # la radice unica la porta dentro, e per prima
    ix = archivio_ordine(
        {
            "a": "fiume ponte",
            "b": "fiume ponte",
            "c": "torre forno",
            "d": "torre forno",
            "u": "airone",
        }
    )
    proposte = famiglie_di(ix.proponi("airone fiume ponte torre forno"))
    assert proposte[0] == "u"
    assert len(proposte) == 3


def test_ordine_poi_la_somma_di_uno_sulle_famiglie():
    # ponte in q e r (1/2), torre in s, t e u (1/3): q e r prima di s, anche
    # se il BM25 di s, t e u (testo corto, parola ripetuta) è più alto
    ix = archivio_ordine(
        {
            "q": "ponte e molte altre parole lunghe del testo vario",
            "r": "ponte e molte altre parole lunghe del testo vario",
            "s": "torre torre torre torre",
            "t": "torre torre torre torre",
            "u": "torre torre torre torre",
        }
    )
    assert famiglie_di(ix.proponi("ponte torre")) == ["q", "r", "s"]


def test_ordine_poi_il_bm25_del_frammento_migliore():
    # una radice in w e x: x ha il BM25 più alto, w l'id più piccolo
    ix = archivio_ordine(
        {"w": "fiume e altre parole lunghe del testo", "x": "fiume fiume fiume"}
    )
    assert famiglie_di(ix.proponi("fiume")) == ["x", "w"]


def test_ordine_infine_l_id_della_famiglia():
    ix = archivio_ordine({"n": "fiume", "m": "fiume"})
    assert famiglie_di(ix.proponi("fiume")) == ["m", "n"]


def test_il_motivo_e_il_frammento_migliore_della_famiglia():
    (p,) = indice().proponi("alveari")
    assert (p.bandi, p.parole, p.fonte, p.pagina) == (
        ("api-2026",),
        ("alveari",),
        "api-2026.pdf",
        4,
    )


def test_ammesso_predefinito_sempre_vero_e_rispettato():
    assert rb.sempre_ammesso("qualunque")
    ix = indice()
    assert famiglie_di(ix.proponi("arnie")) == ["api-2026"]
    assert ix.proponi("arnie", ammesso=lambda i: i != "api-2026") == ()


# --- R: significato, prime 3 posizioni ---


def test_colonna_significato_prime_tre_posizioni_solo_avvisi_in_famiglie():
    metadati = [
        fr(None, "")[1],
        fr("mercati-2026", "", sha=None)[1],
        fr("sport-2026", "")[1],
        fr("cultura-2026", "")[1],
        fr("api-2026", "")[1],
    ]
    assert rb.colonna_significato(metadati[:3], FAMIGLIE) == (
        rb.Proposta("cultura-2026", ("sport-2026",)),
    )
    assert rb.colonna_significato(metadati[2:], FAMIGLIE) == (
        rb.Proposta("cultura-2026", ("sport-2026", "cultura-2026")),
        rb.Proposta("api-2026", ("api-2026",)),
    )
    assert rb.colonna_significato(metadati[:2], FAMIGLIE) == ()
    # api è al quarto posto: non entra
    assert rb.colonna_significato(metadati[1:], FAMIGLIE) == (
        rb.Proposta("cultura-2026", ("sport-2026", "cultura-2026")),
    )


# --- S: schede ---


def esito(nome, *ids):
    voci = [VoceBando("t", "f", id_bando=i) for i in ids]
    return (nome, Risultato("testo", voci=voci))


def test_colonna_schede_righe_di_dettaglio_bando_in_famiglie():
    esiti = [
        esito("dettaglio_bando", "sport-2026", "cultura-2026"),
        esito("dettaglio_bando", "api-2026", "pagina-2026"),
    ]
    assert rb.colonna_schede(esiti, FAMIGLIE) == (
        rb.Proposta("cultura-2026", ("sport-2026", "cultura-2026")),
        rb.Proposta("api-2026", ("api-2026",)),
    )


def test_colonna_schede_troppe_famiglie_niente():
    esiti = [
        esito("dettaglio_bando", "api-2026", "bovini-2026", "strade-2026"),
        esito("dettaglio_bando", "parcheggi-2026"),
    ]
    assert rb.colonna_schede(esiti, FAMIGLIE) == ()


def test_colonna_schede_le_liste_non_propongono():
    esiti = [
        esito("bandi_per_beneficiario", "api-2026"),
        esito("bandi_aperti_per_ente", "bovini-2026"),
    ]
    assert rb.colonna_schede(esiti, FAMIGLIE) == ()


# --- griglia e concordanza ---


def test_concordi_e_concordi_tra_gemelli():
    g = rb.Griglia(
        {
            rb.PAROLE: (rb.Proposta("cultura-2026", ("sport-2026",)),),
            rb.SIGNIFICATO: (
                rb.Proposta("cultura-2026", ("cultura-2026",)),
                rb.Proposta("api-2026", ("api-2026",)),
            ),
            rb.SCHEDE: (rb.Proposta("api-2026", ("api-2026",)),),
        },
        FAMIGLIE,
    )
    assert g.concordi() == ["api-2026", "cultura-2026"]
    assert g.concordi_tra_gemelli() == ["cultura-2026"]
    dati = g.come_dati()
    assert dati["famiglie"] == {
        "api-2026": ["api-2026"],
        "cultura-2026": ["cultura-2026", "sport-2026"],
    }
    assert dati["colonne"][rb.SCHEDE] == [
        {"famiglia": "api-2026", "bandi": ["api-2026"]}
    ]


def test_una_colonna_sola_nessun_concorde():
    g = rb.Griglia({rb.PAROLE: (rb.Proposta("api-2026", ("api-2026",)),)}, FAMIGLIE)
    assert g.concordi() == []


# --- interrogazioni sui bandi ---


def test_le_interrogazioni_sui_bandi_sono_quelle_del_repertorio():
    nomi = {v.nome for v in REPERTORIO}
    sui_bandi = {n for n in nomi if n.startswith("bandi_") or n == "dettaglio_bando"}
    assert set(rb.INTERROGAZIONI_SUI_BANDI) == sui_bandi
    assert len(rb.INTERROGAZIONI_SUI_BANDI) == 6


@pytest.mark.parametrize(
    ("nomi", "atteso"),
    [
        ([], False),
        (["popolazione_ultima"], False),
        (["popolazione_ultima", "bandi_per_tema"], True),
        (["dettaglio_bando"], True),
    ],
)
def test_chiama_i_bandi(nomi, atteso):
    assert rb.chiama_i_bandi([(n, None) for n in nomi]) is atteso
