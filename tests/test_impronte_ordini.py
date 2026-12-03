"""Impronte degli ordini (src/impronte_ordini.py, misura 2 della fermata 5).

- l'impronta di un ordine è stabile e cambia se cambia un posto; la
  complessiva cambia se cambia una domanda sola;
- il file delle domande: limiti di grandezza e di righe, rifiuto senza
  elaborare, messaggi senza testi, id_bando facoltativo;
- ordini A e B sul motore, B solo per un bando con frammenti; nessun testo
  nell'uscita;
- B costruisce la domanda ripulita come la misura del 19d;
- lo script (dal PC) e la sezione dell'app danno la stessa uscita;
- --prepara scrive solo sotto dati-grezzi, fuori dal repository, senza
  stampare testi.

Motore e riordinatore finti (test_motore), nessun modello e nessuna rete.
"""

import importlib.util
import json
from pathlib import Path

import pytest
from langchain_core.documents import Document

from scripts.diagnostica import impronte_ordini as script
from src import impronte_ordini as io
from src import motore as mo
from tests.test_motore import motore_finto

RADICE = Path(__file__).resolve().parents[1]
DOMANDA_RISERVATA = "alfa riservatissima del controllo"


class RiordinatoreInOrdine:
    """Voti decrescenti nell'ordine d'arrivo: il riordino tiene l'ordine."""

    def predict(self, coppie, show_progress_bar=False):
        return [[0.0, -float(i)] for i in range(len(coppie))]


def risultati(*chiavi):
    return [
        (Document(page_content="x", metadata={"fonte": f, "chunk_num": n}), 0.0, [])
        for f, n in chiavi
    ]


def file_di(*voci) -> bytes:
    return "".join(json.dumps(v, ensure_ascii=False) + "\n" for v in voci).encode()


# --- impronte ---


def test_impronta_stabile_e_sensibile_all_ordine():
    a = io.impronta_ordine(risultati(("f", 1), ("f", 2)))
    assert a == io.impronta_ordine(risultati(("f", 1), ("f", 2)))
    assert a != io.impronta_ordine(risultati(("f", 2), ("f", 1)))
    assert len(a) == 16


def test_impronta_solo_dei_primi_dieci():
    undici = risultati(*[("f", n) for n in range(11)])
    altro = risultati(*[("f", n) for n in range(10)], ("g", 99))
    assert io.impronta_ordine(undici) == io.impronta_ordine(altro)


def test_complessiva_cambia_con_una_domanda_sola(monkeypatch):
    motore = motore_finto()
    riordino = mo.Riordino(RiordinatoreInOrdine())
    domande = [{"domanda": "alfa", "id_bando": "B1"}, {"domanda": "beta"}]
    prima = io.impronte(motore, riordino, domande)
    assert prima == io.impronte(motore, riordino, domande)
    originale = io.ordine_b

    def b_diverso(*argomenti):
        return list(reversed(originale(*argomenti)))

    monkeypatch.setattr(io, "ordine_b", b_diverso)
    dopo = io.impronte(motore, riordino, domande)
    assert dopo.righe[0][1] == prima.righe[0][1]
    assert dopo.righe[0][2] != prima.righe[0][2]
    assert dopo.complessiva != prima.complessiva


def test_ordini_a_e_b_sul_motore_senza_testi():
    motore = motore_finto()
    riordino = mo.Riordino(RiordinatoreInOrdine())
    domande = io.leggi_domande(
        file_di(
            {"domanda": DOMANDA_RISERVATA, "id_bando": "B1"},
            {"domanda": DOMANDA_RISERVATA, "id_bando": "NESSUNO"},
            {"domanda": DOMANDA_RISERVATA},
        )
    )
    esito = io.impronte(motore, riordino, domande)
    assert [n for n, _, _ in esito.righe] == [1, 2, 3]
    assert esito.righe[0][2] != io.SENZA_BANDO
    assert esito.righe[1][2] == io.SENZA_BANDO == esito.righe[2][2]
    testo = "\n".join(esito.testo())
    for parola in ("alfa", "riservatissima", "beta", "avviso", "sempre"):
        assert parola not in testo
    assert esito.testo()[-1] == f"domande 3  complessiva {esito.complessiva}"


def test_ordine_b_nel_bando_con_la_domanda_ripulita_come_la_misura():
    from scripts.diagnostica import misura_recupero_avvisi as mr
    from src.retrieval import normalizza_domanda

    motore = motore_finto()
    chiamate: list = []
    originale = motore.cerca_nel_bando

    def registra(domanda, id_bando, k, **o):
        chiamate.append((domanda, id_bando, k))
        return originale(domanda, id_bando, k, **o)

    motore.cerca_nel_bando = registra
    titoli = io.titoli_dei_bandi(motore)
    domanda = "Nel bando Titolo avviso.pdf quanto vale alfa?"
    trovati = io.ordine_b(
        motore, mo.Riordino(RiordinatoreInOrdine()), domanda, titoli["B1"], "B1"
    )
    attesa = mr.domanda_ripulita(normalizza_domanda(domanda), titoli["B1"])
    # la pulizia toglie davvero qualcosa: il test vede se manca
    assert attesa != normalizza_domanda(domanda)
    assert chiamate == [(attesa, "B1", 30)]
    assert {d.metadata["id_bando"] for d, _, _ in trovati} == {"B1"}


# --- file delle domande ---


def test_file_oltre_i_limiti_rifiutato_senza_elaborare(monkeypatch):
    monkeypatch.setattr(io, "impronte", lambda *_a: pytest.fail("elaborato"))
    troppo_grande = b"x" * (io.LIMITE_BYTE + 1)
    with pytest.raises(io.FileNonAmmesso, match="oltre il limite"):
        io.leggi_domande(troppo_grande)
    troppe = file_di(*[{"domanda": f"d{n}"} for n in range(io.LIMITE_RIGHE + 1)])
    assert len(troppe) < io.LIMITE_BYTE
    with pytest.raises(io.FileNonAmmesso, match=f"{io.LIMITE_RIGHE + 1} righe"):
        io.leggi_domande(troppe)


def test_i_limiti_bastano_per_le_serie_del_controllo():
    # 98 domande lunghe 600 caratteri con l'id del bando stanno nei limiti
    voci = [{"domanda": "à" * 600, "id_bando": "bando-di-prova-2026"}] * 98
    assert len(io.leggi_domande(file_di(*voci))) == 98


@pytest.mark.parametrize(
    "contenuto, messaggio",
    [
        (b"", "non ha domande"),
        ("non json riservatissima\n".encode(), "riga 1: non è JSON"),
        (b'["lista"]\n', "riga 1: non è un oggetto"),
        (b'{"id_bando": "B1"}\n', "riga 1: manca la domanda"),
        (b'{"domanda": "ok"}\n{"domanda": "x", "id_bando": 3}\n', "riga 2"),
        ("{}".encode("utf-16"), "UTF-8"),
    ],
)
def test_file_malformato_messaggio_senza_testi(contenuto, messaggio):
    with pytest.raises(io.FileNonAmmesso) as info:
        io.leggi_domande(contenuto)
    assert messaggio in str(info.value)
    assert "riservatissima" not in str(info.value)


def test_id_bando_facoltativo_e_righe_vuote_saltate():
    domande = io.leggi_domande(
        b'{"domanda": "a"}\n\n{"domanda": "b", "id_bando": "B1"}\n'
    )
    assert domande == [
        {"domanda": "a", "id_bando": None},
        {"domanda": "b", "id_bando": "B1"},
    ]


# --- script e app: stessa uscita ---


@pytest.fixture
def app_modulo():
    spec = importlib.util.spec_from_file_location(
        "app_per_le_impronte", RADICE / "app" / "app.py"
    )
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def test_script_e_app_danno_la_stessa_uscita(app_modulo, monkeypatch, tmp_path, capsys):
    motore = motore_finto()
    riordino = mo.Riordino(RiordinatoreInOrdine())
    contenuto = file_di(
        {"domanda": DOMANDA_RISERVATA, "id_bando": "B1"}, {"domanda": "beta comune"}
    )
    percorso = tmp_path / "domande.jsonl"
    percorso.write_bytes(contenuto)
    monkeypatch.setattr(script, "motore_e_riordino", lambda _a: (motore, riordino))
    monkeypatch.setattr(app_modulo, "carica_recupero", lambda: (motore, riordino))
    assert script.stampa_impronte(percorso, "chroma") == 0
    dal_pc = capsys.readouterr().out.splitlines()
    dall_app = app_modulo.impronte_del_file(contenuto).testo()
    assert dal_pc == dall_app
    assert "riservatissima" not in "\n".join(dal_pc)


def test_app_senza_riordino_rifiuta(app_modulo, monkeypatch):
    monkeypatch.setattr(app_modulo, "carica_recupero", lambda: ("postgres", None))
    with pytest.raises(io.FileNonAmmesso, match="riordino"):
        app_modulo.impronte_del_file(file_di({"domanda": "a"}))


def test_app_file_oltre_i_limiti_non_carica_il_motore(app_modulo, monkeypatch):
    monkeypatch.setattr(app_modulo, "carica_recupero", lambda: pytest.fail("caricato"))
    with pytest.raises(io.FileNonAmmesso):
        app_modulo.impronte_del_file(b"x" * (io.LIMITE_BYTE + 1))


# --- --prepara ---


def test_prepara_solo_sotto_dati_grezzi_e_fuori_dal_repository(
    monkeypatch, tmp_path, capsys
):
    grezzi = tmp_path / "dati-grezzi"
    monkeypatch.setattr(script, "DATI_GREZZI_DIR", grezzi)
    monkeypatch.setattr(
        script,
        "domande_della_misura",
        lambda lato, mano: [{"domanda": DOMANDA_RISERVATA, "id_bando": "B1"}],
    )
    with pytest.raises(SystemExit, match="dentro il repository"):
        script.prepara("controllo", False, RADICE / "domande.jsonl")
    with pytest.raises(SystemExit, match="dati-grezzi"):
        script.prepara("controllo", False, tmp_path / "altrove.jsonl")
    assert not (RADICE / "domande.jsonl").exists()
    uscita = grezzi / "prova" / "domande.jsonl"
    assert script.prepara("controllo", True, uscita) == 0
    stampato = capsys.readouterr().out
    assert "riservatissima" not in stampato
    assert stampato.strip() == "scritte 1 domande in domande.jsonl"
    assert io.leggi_domande(uscita.read_bytes()) == [
        {"domanda": DOMANDA_RISERVATA, "id_bando": "B1"}
    ]
    with pytest.raises(SystemExit, match="esiste già"):
        script.prepara("controllo", True, uscita)


def test_dati_grezzi_e_fuori_dal_repository():
    from src.config import DATI_GREZZI_DIR, ROOT_DIR

    assert not DATI_GREZZI_DIR.resolve().is_relative_to(ROOT_DIR.resolve())
