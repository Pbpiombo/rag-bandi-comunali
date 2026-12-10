"""File dei contesti per frammento (scripts/ingestione/esporta_contesti.py).

Sotto-fermata 1.3 della fermata 1 del 19e: le righe hanno i campi che il
motore legge, l'impronta del testo del frammento, e il file non si
sovrascrive con un contenuto diverso. Nessun PDF, nessun Chroma: documenti
e contesti salvati finti.
"""

import json

import pytest

from scripts.diagnostica.genera_contesti import Documento, FrammentoDaContestualizzare
from scripts.ingestione import esporta_contesti as ec
from src import motore as mo


def documenti_finti() -> list[Documento]:
    frammenti = [
        FrammentoDaContestualizzare("id-2", 2, "secondo frammento"),
        FrammentoDaContestualizzare("id-1", 1, "primo frammento"),
    ]
    return [
        Documento(
            fonte="avviso.pdf",
            id_bando="B1",
            titolo="Titolo",
            atto="",
            parte="",
            testo="primo frammento secondo frammento",
            frammenti=frammenti,
        )
    ]


def salvati_finti() -> dict:
    return {
        f.id: {"sha256_frammento": f.sha256, "impronta": "a758adc6d26c" + "0" * 52}
        for d in documenti_finti()
        for f in d.frammenti
    }


CONTESTI = {("avviso.pdf", 2): "Contesto due", ("avviso.pdf", 1): "Contesto uno"}


def test_righe_con_i_campi_del_motore_e_l_impronta_del_testo():
    righe = ec.righe_del_file(CONTESTI, documenti_finti(), salvati_finti())
    assert [(r["fonte"], r["chunk_num"]) for r in righe] == [
        ("avviso.pdf", 1),
        ("avviso.pdf", 2),
    ]
    assert all(tuple(r) == mo.CAMPI_CONTESTO for r in righe)
    assert righe[0]["sha256_testo"] == mo.impronta_testo("primo frammento")
    assert righe[0]["contesto"] == "Contesto uno"
    assert {r["origine"] for r in righe} == {"modello"}
    # il motore le legge tutte come valide
    contesti, scarti = mo.contesti_validi(
        righe,
        ["primo frammento", "secondo frammento"],
        [
            {"fonte": "avviso.pdf", "chunk_num": 1, "sha256": "x"},
            {"fonte": "avviso.pdf", "chunk_num": 2, "sha256": "x"},
        ],
    )
    assert contesti == CONTESTI
    assert scarti.totale() == 0


def test_righe_ferme_se_il_contesto_e_stato_scritto_su_un_altro_testo():
    salvati = salvati_finti()
    salvati["id-1"]["sha256_frammento"] = mo.impronta_testo("un altro testo")
    with pytest.raises(ec.ErroreEsportazione, match="impronta del testo"):
        ec.righe_del_file(CONTESTI, documenti_finti(), salvati)


def test_il_file_non_si_sovrascrive_con_un_contenuto_diverso(tmp_path):
    percorso = tmp_path / "contesti_avvisi.jsonl"
    righe = ec.righe_del_file(CONTESTI, documenti_finti(), salvati_finti())
    testo = ec.testo_del_file(righe)
    assert ec.confronta(percorso, testo)[0] is False
    assert ec.scrivi(percorso, testo).startswith("scritto")
    assert percorso.read_text(encoding="utf-8") == testo
    assert ec.scrivi(percorso, testo).startswith("niente da scrivere")
    diverso = ec.testo_del_file([{**righe[0], "contesto": "Altro"}, righe[1]])
    uguale, descrizione = ec.confronta(percorso, diverso)
    assert uguale is False
    assert "cambiate 1" in descrizione
    with pytest.raises(ec.ErroreEsportazione, match="non si sovrascrive"):
        ec.scrivi(percorso, diverso)
    assert percorso.read_text(encoding="utf-8") == testo
    assert [json.loads(r)["contesto"] for r in testo.splitlines()] == [
        "Contesto uno",
        "Contesto due",
    ]


# --- --carico (giro A2, A.9.4) ---

IMPRONTA = "a758adc6d26c" + "0" * 52


def nuovi_finti(n: int = 10) -> list[Documento]:
    frammenti = [
        FrammentoDaContestualizzare(f"nuovo::{i}", i, f"frammento nuovo {i}")
        for i in range(n)
    ]
    return [
        Documento(
            fonte="nuovo.pdf",
            id_bando="B2",
            titolo="Nuovo",
            atto="",
            parte="",
            testo=" ".join(f.testo for f in frammenti),
            frammenti=frammenti,
        )
    ]


def salvati_nuovi(documenti, impronta: str = IMPRONTA) -> dict:
    return {
        f.id: {
            "sha256_frammento": f.sha256,
            "impronta": impronta,
            "righe": {"dove": f"articolo {f.chunk_num}", "argomento": "altro"},
        }
        for d in documenti
        for f in d.frammenti
    }


def base_finta() -> str:
    return ec.testo_del_file(
        ec.righe_del_file(CONTESTI, documenti_finti(), salvati_finti())
    )


def con_violazioni(monkeypatch, scartati: set[str], visti: dict | None = None):
    from scripts.diagnostica import genera_contesti as gc

    def controlla(documenti, salvati, tutti=None, tolti=None):
        if visti is not None:
            visti["tutti"] = [d.fonte for d in tutti]
        return {i: [("contenuto", "numero")] for i in scartati}, []

    monkeypatch.setattr(gc, "controlla_tutti", controlla)
    monkeypatch.setattr(gc, "da_scartare", lambda v: bool(v))


def test_carico_lascia_le_righe_di_prima_come_prefisso_identico(monkeypatch):
    con_violazioni(monkeypatch, set())
    nuovi = nuovi_finti(3)
    contesti, _ = ec.contesti_del_carico(nuovi, nuovi, salvati_nuovi(nuovi))
    righe = ec.righe_del_file(contesti, nuovi, salvati_nuovi(nuovi))
    base = base_finta()
    testo = ec.testo_con_aggiunta(base, righe)
    assert testo.startswith(base)
    assert testo.encode("utf-8")[: len(base.encode("utf-8"))] == base.encode("utf-8")
    coda = [json.loads(r) for r in testo[len(base) :].splitlines()]
    assert [(r["fonte"], r["chunk_num"]) for r in coda] == [
        ("nuovo.pdf", 0),
        ("nuovo.pdf", 1),
        ("nuovo.pdf", 2),
    ]
    assert coda[0]["contesto"] == "articolo 0 altro"


def test_carico_si_ferma_se_una_chiave_nuova_c_e_gia():
    righe = ec.righe_del_file(CONTESTI, documenti_finti(), salvati_finti())
    with pytest.raises(ec.ErroreEsportazione, match="già nel file"):
        ec.testo_con_aggiunta(base_finta(), righe[:1])


def test_carico_si_ferma_se_l_impronta_delle_istruzioni_e_diversa(monkeypatch):
    con_violazioni(monkeypatch, set())
    nuovi = nuovi_finti(2)
    salvati = salvati_nuovi(nuovi, impronta="b" * 64)
    contesti, _ = ec.contesti_del_carico(nuovi, nuovi, salvati)
    righe = ec.righe_del_file(contesti, nuovi, salvati)
    with pytest.raises(ec.ErroreEsportazione, match="impronta delle istruzioni"):
        ec.testo_con_aggiunta(base_finta(), righe)


def test_carico_scarta_i_contesti_con_violazioni_fino_al_dieci_per_cento(monkeypatch):
    con_violazioni(monkeypatch, {"nuovo::3"})
    nuovi = nuovi_finti(10)
    contesti, scartati = ec.contesti_del_carico(nuovi, nuovi, salvati_nuovi(nuovi))
    assert set(scartati) == {"nuovo::3"}
    assert ("nuovo.pdf", 3) not in contesti
    assert len(contesti) == 9


def test_carico_si_ferma_oltre_il_dieci_per_cento_di_scartati(monkeypatch):
    con_violazioni(monkeypatch, {"nuovo::3", "nuovo::4"})
    nuovi = nuovi_finti(10)
    with pytest.raises(ec.ErroreEsportazione, match="oltre il 10%"):
        ec.contesti_del_carico(nuovi, nuovi, salvati_nuovi(nuovi))


def test_carico_cerca_gemelli_e_altri_file_fra_tutti(monkeypatch):
    visti: dict = {}
    con_violazioni(monkeypatch, set(), visti)
    nuovi = nuovi_finti(2)
    ec.contesti_del_carico(nuovi, documenti_finti() + nuovi, salvati_nuovi(nuovi))
    assert visti["tutti"] == ["avviso.pdf", "nuovo.pdf"]


def test_carico_si_ferma_se_manca_un_contesto_salvato(monkeypatch):
    con_violazioni(monkeypatch, set())
    nuovi = nuovi_finti(2)
    salvati = salvati_nuovi(nuovi)
    del salvati["nuovo::1"]
    with pytest.raises(ec.ErroreEsportazione, match="non è finita"):
        ec.contesti_del_carico(nuovi, nuovi, salvati)


def _principale_carico(monkeypatch, percorso, scrivere):
    con_violazioni(monkeypatch, set())
    nuovi = nuovi_finti(2)
    salvati = salvati_nuovi(nuovi)

    def carico():
        contesti, scartati = ec.contesti_del_carico(nuovi, nuovi, salvati)
        return nuovi, salvati, contesti, scartati

    def base():
        return documenti_finti(), salvati_finti(), CONTESTI, {}

    return ec.principale_carico(percorso, scrivere, base=base, carico=carico)


def test_principale_carico_senza_scrivi_non_tocca_il_file(tmp_path, monkeypatch):
    percorso = tmp_path / "contesti_avvisi.jsonl"
    percorso.write_text(base_finta(), encoding="utf-8")
    assert _principale_carico(monkeypatch, percorso, False) == 1
    assert percorso.read_text(encoding="utf-8") == base_finta()


def test_principale_carico_scrive_e_poi_non_rifà(tmp_path, monkeypatch):
    percorso = tmp_path / "contesti_avvisi.jsonl"
    percorso.write_text(base_finta(), encoding="utf-8")
    assert _principale_carico(monkeypatch, percorso, True) == 0
    testo = percorso.read_text(encoding="utf-8")
    assert testo.startswith(base_finta())
    assert len(testo.splitlines()) == 4
    assert _principale_carico(monkeypatch, percorso, True) == 0
    assert percorso.read_text(encoding="utf-8") == testo


def test_principale_carico_si_ferma_se_il_file_non_e_quello_del_19d(
    tmp_path, monkeypatch
):
    percorso = tmp_path / "contesti_avvisi.jsonl"
    altro = base_finta().replace("Contesto uno", "Contesto cambiato")
    percorso.write_text(altro, encoding="utf-8")
    assert _principale_carico(monkeypatch, percorso, True) == 1
    assert percorso.read_text(encoding="utf-8") == altro


def test_scrivi_aggiunta_si_ferma_se_il_file_e_cambiato_dopo_la_lettura(tmp_path):
    percorso = tmp_path / "contesti_avvisi.jsonl"
    percorso.write_text("riga cambiata\n", encoding="utf-8")
    base = base_finta()
    with pytest.raises(ec.ErroreEsportazione, match="non è il file letto"):
        ec.scrivi_aggiunta(percorso, base, base + "{}\n")
    assert percorso.read_text(encoding="utf-8") == "riga cambiata\n"
