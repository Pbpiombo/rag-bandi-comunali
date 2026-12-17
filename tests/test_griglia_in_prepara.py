"""La griglia della tappa 6b agganciata a prepara (docs/piano-tappa-6b.md, 6.2).

- RICERCHE_GRIGLIA vuoto: niente si costruisce e l'esito non ha la chiave
  "griglia" (percorso di prima);
- acceso: la richiesta al modello, i frammenti e i candidati sono identici a
  quelli a interruttore spento; la griglia c'è solo con un motore, senza una
  selezione applicata e con un'interrogazione sui bandi;
- la colonna R riusa i frammenti della ricerca di oggi quando prepara la fa;
- l'interruttore è vuoto su main e nessun profilo lo accende.

Motore, riordino, router e modello finti; database su file temporaneo.
"""

import json
import logging

import pytest

import src.config
from src.chains import rag
from src.motore import Frammenti, Motore
from tests.test_filtro_bando import (
    RiordinoRegistrato,
    catena_finta,
    db_con_bandi,  # noqa: F401 - fixture
    motore_con_tre_bandi,
    router_dettaglio,
)
from tests.test_motore import EmbeddingsFinti, unitario
from tests.test_vicini import db_con_ente  # noqa: F401 - fixture

TUTTE = ("schede", "parole", "significato")
SENZA_BANDI = '{"documenti": true, "interrogazioni": []}'
LISTA_SENZA_TESTI = json.dumps(
    {
        "documenti": False,
        "interrogazioni": [
            {"nome": "bandi_per_tema", "parametri": {"tema": "parcheggi"}}
        ],
    }
)
DOMANDA = "Quali spese sono ammesse per i parcheggi?"


def vietata(nome):
    def chiamata(*_a, **_o):
        raise AssertionError(f"{nome} non doveva essere chiamata")

    return chiamata


def esegui(monkeypatch, router, ricerche, entrata=DOMANDA, selezione=False, **altro):
    monkeypatch.setattr(rag, "RICERCHE_GRIGLIA", ricerche)
    monkeypatch.setattr(rag, "SELEZIONE_BANDI", selezione)
    catena, ricevuti = catena_finta(
        monkeypatch, router, ordine=True, filtro=False, **altro
    )
    return catena.invoke(entrata), ricevuti


# --- spento: il percorso di prima ---


def test_interruttore_vuoto_niente_si_costruisce_e_nessuna_griglia(
    db_con_bandi,  # noqa: F811
    monkeypatch,
):
    monkeypatch.setattr(rag, "famiglie_dal_database", vietata("famiglie"))
    monkeypatch.setattr(rag, "IndiceParole", vietata("IndiceParole"))
    monkeypatch.setattr(rag, "griglia_della_domanda", vietata("griglia"))
    esito, _ = esegui(monkeypatch, router_dettaglio("parcheggi-2026"), ())
    assert "griglia" not in esito


# --- acceso: la richiesta al modello non cambia ---


@pytest.mark.parametrize(
    "router",
    [router_dettaglio("cultura-2026"), router_dettaglio("parcheggi-2026"), SENZA_BANDI],
)
def test_acceso_richiesta_frammenti_e_candidati_identici(
    db_con_bandi,  # noqa: F811
    monkeypatch,
    router,
):
    spento, ricevuti_spento = esegui(monkeypatch, router, (), selezione=True)
    acceso, ricevuti_acceso = esegui(monkeypatch, router, TUTTE, selezione=True)
    assert ricevuti_acceso == ricevuti_spento
    assert len(ricevuti_acceso) == 1
    assert set(acceso) - set(spento) == {"griglia"}
    for chiave in spento:
        if chiave != "esiti_dati":
            assert acceso[chiave] == spento[chiave], chiave
    assert [n for n, _ in acceso["esiti_dati"]] == [n for n, _ in spento["esiti_dati"]]


def test_acceso_le_tre_colonne(db_con_bandi, monkeypatch):  # noqa: F811
    esito, _ = esegui(monkeypatch, router_dettaglio("parcheggi-2026"), TUTTE)
    griglia = esito["griglia"]
    assert list(griglia["colonne"]) == ["schede", "parole", "significato"]
    assert griglia["colonne"]["schede"] == [
        {"famiglia": "parcheggi-2026", "bandi": ["parcheggi-2026"]}
    ]
    # "parcheggi" solo nella sua famiglia, prima; "spese" e "ammesse" anche
    # negli avvisi della famiglia di cultura e sport, dopo
    p, altra = griglia["colonne"]["parole"]
    assert (p["famiglia"], p["fonte"]) == ("parcheggi-2026", "parcheggi.pdf")
    assert "parcheggi" in p["parole"]
    assert altra["famiglia"] == "cultura-2026"
    assert "parcheggi" not in altra["parole"]
    assert "parcheggi-2026" in griglia["concordi"]


def test_acceso_solo_le_colonne_accese(db_con_bandi, monkeypatch):  # noqa: F811
    monkeypatch.setattr(rag, "IndiceParole", vietata("IndiceParole"))
    esito, _ = esegui(monkeypatch, router_dettaglio("parcheggi-2026"), ("schede",))
    assert list(esito["griglia"]["colonne"]) == ["schede"]


# --- acceso: quando la griglia non si calcola ---


def test_nessuna_interrogazione_sui_bandi_nessuna_griglia(
    db_con_bandi,  # noqa: F811
    monkeypatch,
):
    esito, _ = esegui(monkeypatch, SENZA_BANDI, TUTTE)
    assert esito["griglia"] is None


def test_selezione_applicata_nessuna_griglia(db_con_bandi, monkeypatch):  # noqa: F811
    entrata = {"domanda": DOMANDA, "bandi_scelti": ("parcheggi-2026",)}
    esito, _ = esegui(
        monkeypatch,
        router_dettaglio("parcheggi-2026"),
        TUTTE,
        entrata=entrata,
        selezione=True,
    )
    assert esito["bandi_scelti"] == ("parcheggi-2026",)
    assert esito["griglia"] is None


def test_senza_motore_nessuna_griglia_e_una_riga_nel_registro(
    db_con_bandi,  # noqa: F811
    monkeypatch,
    caplog,
):
    monkeypatch.setattr(rag, "RICERCHE_GRIGLIA", TUTTE)
    monkeypatch.setattr(rag, "famiglie_dal_database", vietata("famiglie"))
    with caplog.at_level(logging.WARNING, logger="src.chains.rag"):
        catena, _ = catena_finta(
            monkeypatch, router_dettaglio("parcheggi-2026"), ordine=False, filtro=False
        )
    esito = catena.invoke(DOMANDA)
    assert esito["griglia"] is None
    assert any("RICERCHE_GRIGLIA" in r.getMessage() for r in caplog.records)


def test_una_ricerca_sconosciuta_e_un_errore(db_con_bandi, monkeypatch):  # noqa: F811
    monkeypatch.setattr(rag, "RICERCHE_GRIGLIA", ("parole", "parola"))
    with pytest.raises(ValueError, match="parola"):
        catena_finta(
            monkeypatch, router_dettaglio("parcheggi-2026"), ordine=True, filtro=False
        )


# --- la colonna R riusa i frammenti della ricerca di oggi ---


def conta_riordinati(monkeypatch) -> list:
    chiamate: list = []
    originale = rag.recupera_riordinati

    def registrata(*a, **o):
        chiamate.append(a[3])
        return originale(*a, **o)

    monkeypatch.setattr(rag, "recupera_riordinati", registrata)
    return chiamate


def test_r_riusa_i_frammenti_quando_prepara_cerca(db_con_bandi, monkeypatch):  # noqa: F811
    chiamate = conta_riordinati(monkeypatch)
    riordino = RiordinoRegistrato()
    esito, _ = esegui(
        monkeypatch, router_dettaglio("parcheggi-2026"), TUTTE, riordino=riordino
    )
    assert chiamate == [DOMANDA]
    assert len(riordino.chiamate) == 1
    primi = [
        d.metadata["id_bando"]
        for d in esito["documenti"][:3]
        if d.metadata.get("sha256")
    ]
    attese = list(dict.fromkeys(primi))
    colonna = esito["griglia"]["colonne"]["significato"]
    assert [b for p in colonna for b in p["bandi"]] == attese


def test_r_cerca_una_volta_quando_prepara_non_cerca(db_con_bandi, monkeypatch):  # noqa: F811
    chiamate = conta_riordinati(monkeypatch)
    esito, _ = esegui(monkeypatch, LISTA_SENZA_TESTI, TUTTE)
    assert esito["documenti"] == []
    assert chiamate == [DOMANDA]
    assert esito["griglia"]["colonne"]["significato"]


# --- P: solo il testo pulito, mai il contesto ---


def test_p_non_legge_il_contesto(db_con_bandi, monkeypatch):  # noqa: F811
    motore = motore_con_tre_bandi()
    f = motore.frammenti
    contesti = {("cultura.pdf", 1): "zafferano del contesto"}
    con_contesto = Motore(
        Frammenti(f.ids, f.testi, f.metadati, f.matrice, contesti),
        EmbeddingsFinti({}, unitario(1.0, 0.3, 0.2)),
    )
    esito, _ = esegui(
        monkeypatch,
        router_dettaglio("parcheggi-2026"),
        ("parole",),
        entrata="zafferano?",
        motore=con_contesto,
    )
    assert esito["griglia"]["colonne"]["parole"] == []
    esito, _ = esegui(
        monkeypatch,
        router_dettaglio("parcheggi-2026"),
        ("parole",),
        entrata="musei?",
        motore=con_contesto,
    )
    assert [p["famiglia"] for p in esito["griglia"]["colonne"]["parole"]] == [
        "cultura-2026"
    ]


# --- l'interruttore su main e nei profili ---


def test_interruttore_vuoto_su_main_e_fuori_dai_profili():
    assert src.config.RICERCHE_GRIGLIA == ()
    assert "RICERCHE_GRIGLIA" not in src.config.INTERRUTTORI_DEI_PROFILI
    for nome, valori in src.config.PROFILI.items():
        assert "RICERCHE_GRIGLIA" not in valori, nome
