"""genera_contesti --carico (giro A2, docs/piano-verso-la-demo.md, A.9.4).

- dai frammenti di tutto l'archivio si prendono da generare i soli file del
  carico; gemelli e altri file del bando si cercano fra tutti;
- si ferma se manca un file nuovo, se i frammenti nuovi non sono quelli
  attesi, se un file di prima è tra quelli nuovi o se i file di prima sono
  cambiati;
- scrive nella cartella del carico, mai in quella del 19d, e chiama il
  modello solo per i frammenti nuovi;
- le istruzioni sono quelle dei contesti del 21/11/2026 (stessa impronta).

Tutto inventato e in memoria: frammenti, registro, testi; client finto.
"""

from types import SimpleNamespace

import pytest

import scripts.diagnostica.genera_contesti as gc
from tests.test_genera_contesti import ClientFinto, con_cache

# L'impronta delle istruzioni dei 835 contesti di data/db/contesti_avvisi.jsonl
# (generati il 21/11/2026): i contesti del carico devono essere dello stesso tipo
IMPRONTA_DEL_21_11 = "a758adc6d26c72750b3b8828ff66f84d6f3d1bd2014d5766881d24a3d608887b"

VECCHI = [
    (
        "vecchio-a.pdf",
        "a" * 64,
        "bando-a",
        ["Primo frammento del bando A.", "Secondo."],
    ),
    ("vecchio-b.pdf", "b" * 64, "bando-b", ["Unico frammento del bando B."]),
]
NUOVI = [
    ("nuovo-c.pdf", "c" * 64, "bando-c", ["Frammento uno del bando C.", "Due."]),
    ("nuovo-d.pdf", "d" * 64, "bando-a", ["Avviso nuovo del bando A.", "Altro."]),
]


def archivio(file):
    """Frammenti (come Frammenti del motore) e righe del registro."""
    ids, testi, metadati, righe = [], [], [], []
    for fonte, sha, id_bando, pezzi in file:
        for i, testo in enumerate(pezzi):
            ids.append(f"{sha[:16]}::{i}")
            testi.append(testo)
            metadati.append(
                {
                    "fonte": fonte,
                    "sha256": sha,
                    "chunk_num": i,
                    "id_bando": id_bando,
                    "titolo": f"Bando {id_bando}",
                    "riferimento_atto": "Decreto n. 1 del 01/01/2026",
                }
            )
        righe.append({"nome_file": fonte, "sha256": sha, "parte": ""})
    # un documento di sempre, senza sha256: non è un avviso
    ids.append("documento::0")
    testi.append("Piano triennale.")
    metadati.append({"fonte": "piano.pdf", "chunk_num": 0})
    frammenti = SimpleNamespace(ids=ids, testi=testi, metadati=metadati)
    testi_dei_file = {fonte: " ".join(pezzi) for fonte, _s, _b, pezzi in file}
    return frammenti, righe, lambda riga, _meta: testi_dei_file[riga["nome_file"]]


@pytest.fixture
def carico_finto(monkeypatch, tmp_path):
    monkeypatch.setattr(gc, "SHA_DEL_CARICO", ("c" * 64, "d" * 64))
    monkeypatch.setattr(gc, "FRAMMENTI_DEL_CARICO", 4)
    monkeypatch.setattr(gc, "NUMERO_FILE", 2)
    monkeypatch.setattr(gc, "NUMERO_FRAMMENTI", 3)
    monkeypatch.setattr(gc, "CARTELLA", tmp_path / "19d")
    monkeypatch.setattr(gc, "FILE_CONTESTI", tmp_path / "19d" / "contesti.jsonl")
    monkeypatch.setattr(gc, "FILE_PROVA", tmp_path / "19d" / "contesti_prova.jsonl")
    monkeypatch.setattr(gc, "CARTELLA_CARICO", tmp_path / "carico")
    monkeypatch.setattr(gc, "FILE_CARICO", tmp_path / "carico" / "contesti.jsonl")
    monkeypatch.setattr(
        gc, "FILE_PROVA_CARICO", tmp_path / "carico" / "contesti_prova.jsonl"
    )
    return tmp_path


def test_carico_prende_da_generare_solo_i_file_nuovi(carico_finto):
    nuovi, tutti = gc.documenti_del_carico(*archivio(VECCHI + NUOVI))
    assert [d.fonte for d in nuovi] == ["nuovo-c.pdf", "nuovo-d.pdf"]
    assert [d.fonte for d in tutti] == [
        "vecchio-a.pdf",
        "vecchio-b.pdf",
        "nuovo-c.pdf",
        "nuovo-d.pdf",
    ]
    assert sum(len(d.frammenti) for d in nuovi) == 4


def test_gli_altri_file_del_bando_si_cercano_fra_tutti(carico_finto):
    nuovi, tutti = gc.documenti_del_carico(*archivio(VECCHI + NUOVI))
    nuovo_a = nuovi[1]
    assert "Primo frammento del bando A." in gc.altri_del_bando(nuovo_a, tutti)
    assert gc.altri_del_bando(nuovo_a, nuovi) == ""


def test_carico_si_ferma_se_manca_un_file_nuovo(carico_finto):
    with pytest.raises(gc.ArrestoGenerazione, match="non nell'archivio"):
        gc.documenti_del_carico(*archivio(VECCHI + NUOVI[:1]))


def test_carico_si_ferma_se_i_frammenti_nuovi_non_sono_quelli_attesi(carico_finto):
    file = [*VECCHI, NUOVI[0], (*NUOVI[1][:3], ["Avviso nuovo del bando A."])]
    with pytest.raises(gc.ArrestoGenerazione, match="3 frammenti invece di 4"):
        gc.documenti_del_carico(*archivio(file))


def test_carico_si_ferma_se_un_file_di_prima_e_tra_i_nuovi(carico_finto, monkeypatch):
    monkeypatch.setattr(gc, "SHA_DEL_CARICO", ("a" * 64, "c" * 64, "d" * 64))
    monkeypatch.setattr(gc, "FRAMMENTI_DEL_CARICO", 6)
    with pytest.raises(gc.ArrestoGenerazione, match="file di prima"):
        gc.documenti_del_carico(*archivio(VECCHI + NUOVI))


def test_carico_si_ferma_se_i_file_di_prima_sono_cambiati(carico_finto):
    file = [(*VECCHI[0][:3], ["Primo frammento del bando A."]), VECCHI[1], *NUOVI]
    with pytest.raises(gc.ArrestoGenerazione, match="file di prima"):
        gc.documenti_del_carico(*archivio(file))


def _main_del_carico(monkeypatch, argomenti):
    frammenti, righe, testo_di = archivio(VECCHI + NUOVI)

    def leggi():
        return gc.documenti_del_carico(frammenti, righe, testo_di)

    monkeypatch.setattr(gc, "leggi_documenti_del_carico", leggi)
    monkeypatch.setattr(
        gc, "leggi_documenti", lambda: pytest.fail("letti i documenti del 19d")
    )
    client = ClientFinto(con_cache)
    esito = gc.main([*argomenti, "--tetto-dollari", "0.10"], client=client)
    return esito, client


def test_main_carico_scrive_nella_cartella_del_carico_solo_i_nuovi(
    carico_finto, monkeypatch
):
    esito, client = _main_del_carico(monkeypatch, ["--carico"])
    assert esito == 0
    assert len(client.chiamate) == 4
    salvati = gc.leggi_salvati(gc.FILE_CARICO, gc.impronta_istruzioni())
    assert sorted(salvati) == [
        "cccccccccccccccc::0",
        "cccccccccccccccc::1",
        "dddddddddddddddd::0",
        "dddddddddddddddd::1",
    ]
    assert not (carico_finto / "19d").exists()


def test_main_carico_prova_su_un_file_nuovo(carico_finto, monkeypatch):
    monkeypatch.setattr(gc, "FILE_DELLA_PROVA_CARICO", "nuovo-c.pdf")
    esito, client = _main_del_carico(monkeypatch, ["--carico", "--prova"])
    assert esito == 0
    assert len(client.chiamate) == 2
    assert gc.FILE_PROVA_CARICO.exists()
    assert not gc.FILE_CARICO.exists()


def test_controlli_del_carico_nella_cartella_del_carico_con_tutti_i_file(
    carico_finto, monkeypatch
):
    _main_del_carico(monkeypatch, ["--carico"])
    visti = {}

    def controlla(documenti, salvati, tutti=None, tolti=None):
        visti["documenti"] = [d.fonte for d in documenti]
        visti["tutti"] = [d.fonte for d in tutti]
        return {}, ["rapporto finto"]

    monkeypatch.setattr(gc, "controlla_tutti", controlla)
    assert gc.main(["--carico", "--controlla"]) == 0
    assert visti["documenti"] == ["nuovo-c.pdf", "nuovo-d.pdf"]
    assert len(visti["tutti"]) == 4
    assert list((carico_finto / "carico").glob("controllo_contesti_*.txt"))
    assert not (carico_finto / "19d").exists()


def test_le_istruzioni_sono_quelle_dei_contesti_del_21_11():
    assert gc.impronta_istruzioni() == IMPRONTA_DEL_21_11


def test_costanti_del_carico():
    assert len(set(gc.SHA_DEL_CARICO)) == len(gc.SHA_DEL_CARICO) == 10
    assert gc.FRAMMENTI_DEL_CARICO == 771
    assert gc.CARTELLA_CARICO != gc.CARTELLA
    assert gc.FILE_CARICO.parent == gc.CARTELLA_CARICO
    assert gc.FILE_CONTESTI.parent == gc.CARTELLA
