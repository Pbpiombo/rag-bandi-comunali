"""scripts/ingestione/archivio_postgres.py (fermata 5 del 19e).

- ogni comando che scrive rifiuta la tabella chunk, prima di collegarsi;
- --scrivi dice quante righe scriverà, senza conferma non scrive, con la
  conferma scrive in una transazione; se la tabella esiste si ferma;
- --togli toglie solo chunk_motore, con la conferma;
- nessun comando scrive su chunk (registro delle istruzioni);
- --controlla scatta su un bit di un vettore, su un testo, su un contesto;
- --stato e --controlla si collegano in sola lettura; --stato dice la
  protezione per righe senza nomi di ruoli;
- --copia-chunk legge soltanto e non sovrascrive;
- un errore di Postgres mostra solo il tipo.

Nessun Postgres vero (PostgresFinto di test_archivio_postgres), Chroma mai
aperto (i frammenti si passano da fuori).
"""

import re

import numpy as np
import psycopg
import pytest

from scripts.ingestione import archivio_postgres as ap
from src.config import TABELLA_MOTORE
from tests.test_archivio_postgres import (
    CONTESTO_SEGRETO,
    PostgresFinto,
    db_con_tabella,
    frammenti_con_contesto,
)

# "chunk" come nome di tabella, non dentro "chunk_motore" o "chunk_num"
CHUNK = re.compile(r'(?<![\w"])"?chunk"?(?![\w"])')


def risposte(*testi):
    elenco = list(testi)
    return lambda _domanda: elenco.pop(0)


def scritture(db: PostgresFinto) -> list[str]:
    return [s for s, _ in db.registro if not s.startswith("SELECT")]


# --- rifiuto di chunk ---


@pytest.mark.parametrize("comando", ["scrivi", "togli"])
def test_i_comandi_che_scrivono_rifiutano_chunk_prima_di_collegarsi(comando):
    def connetti(**_o):
        pytest.fail("collegamento tentato")

    with pytest.raises(ValueError, match="demo"):
        if comando == "scrivi":
            ap.scrivi_tabella(
                connetti, frammenti_con_contesto(), "chunk", chiedi=risposte("chunk")
            )
        else:
            ap.togli(connetti, "chunk", chiedi=risposte("chunk"))
    with pytest.raises(ValueError):
        ap.sql_crea("chunk", 384)
    with pytest.raises(ValueError):
        ap.sql_inserisci("chunk")
    with pytest.raises(ValueError):
        ap.sql_togli("chunk")


# --- --scrivi ---


def test_scrivi_senza_conferma_non_scrive_niente():
    db = PostgresFinto()
    messaggi: list = []
    esito = ap.scrivi_tabella(
        db.connetti,
        frammenti_con_contesto(),
        chiedi=risposte("sì"),
        scrivi=messaggi.append,
    )
    assert esito == 1
    assert TABELLA_MOTORE not in db.tabelle
    assert scritture(db) == []
    assert "Scriverò 3 righe (1 con contesto)" in messaggi[0]
    assert "chunk non si tocca" in messaggi[0]
    assert messaggi[-1] == "Nessuna scrittura: conferma non data."


def test_scrivi_con_conferma_crea_e_riempie_in_una_transazione(monkeypatch):
    db = PostgresFinto()
    transazioni: list = []
    originale = type(db.connetti()).transaction

    def transazione(self):
        transazioni.append(1)
        return originale(self)

    monkeypatch.setattr(type(db.connetti()), "transaction", transazione)
    messaggi: list = []
    esito = ap.scrivi_tabella(
        db.connetti,
        frammenti_con_contesto(),
        chiedi=risposte(TABELLA_MOTORE),
        scrivi=messaggi.append,
    )
    assert esito == 0
    assert transazioni == [1]
    assert len(db.tabelle[TABELLA_MOTORE]) == 3
    assert [s.split()[0] for s in scritture(db)] == ["CREATE"] + ["INSERT"] * 3
    assert "vector(384)" not in scritture(db)[0]  # i vettori di prova hanno 3 numeri
    assert "vector(3)" in scritture(db)[0]
    assert "Protezione per righe non accesa" in messaggi[-1]
    assert not any("ROW LEVEL SECURITY" in s for s in scritture(db))


def test_scrivi_si_ferma_se_la_tabella_esiste():
    db = db_con_tabella(frammenti_con_contesto())
    prima = [list(r) for r in db.tabelle[TABELLA_MOTORE]]
    with pytest.raises(ap.Fermata, match="esiste già con 3 righe"):
        ap.scrivi_tabella(
            db.connetti,
            frammenti_con_contesto(),
            chiedi=lambda _d: pytest.fail("conferma chiesta"),
        )
    assert scritture(db) == []
    assert [r[:3] for r in db.tabelle[TABELLA_MOTORE]] == [r[:3] for r in prima]


def test_scrivi_annulla_tutto_se_un_inserimento_fallisce(monkeypatch):
    db = PostgresFinto()
    righe = ap.righe_da_scrivere(frammenti_con_contesto())
    righe[2] = (*righe[2][:3], "[non-un-numero]", *righe[2][4:])
    monkeypatch.setattr(ap, "righe_da_scrivere", lambda _f: righe)
    with pytest.raises(ValueError):
        ap.scrivi_tabella(
            db.connetti, frammenti_con_contesto(), chiedi=risposte(TABELLA_MOTORE)
        )
    assert TABELLA_MOTORE not in db.tabelle


# --- --togli ---


def test_togli_toglie_solo_la_tabella_del_motore_con_la_conferma():
    db = db_con_tabella(frammenti_con_contesto())
    db.tabelle["chunk"] = [(1, "testo della demo", {}, [0.0])]
    messaggi: list = []
    assert ap.togli(db.connetti, chiedi=risposte("no"), scrivi=messaggi.append) == 1
    assert TABELLA_MOTORE in db.tabelle
    assert "Toglierò la tabella chunk_motore con 3 righe" in messaggi[0]
    assert ap.togli(db.connetti, chiedi=risposte(TABELLA_MOTORE)) == 0
    assert TABELLA_MOTORE not in db.tabelle
    assert db.tabelle["chunk"] == [(1, "testo della demo", {}, [0.0])]
    assert scritture(db) == [f'DROP TABLE "{TABELLA_MOTORE}"']


def test_togli_senza_tabella_si_ferma():
    with pytest.raises(ap.Fermata, match="non esiste"):
        ap.togli(PostgresFinto().connetti, chiedi=risposte(TABELLA_MOTORE))


# --- nessun comando scrive su chunk ---


def test_nessun_comando_scrive_sulla_tabella_della_demo(tmp_path):
    chunk = [(1, "testo della demo", {"fonte": "d.pdf"}, [0.5, 0.5])]
    db = PostgresFinto(chunk=chunk)
    frammenti = frammenti_con_contesto()
    ap.stato(db.connetti, frammenti, scrivi=lambda _m: None)
    ap.copia_chunk(db.connetti, tmp_path, scrivi=lambda _m: None)
    ap.scrivi_tabella(
        db.connetti, frammenti, chiedi=risposte(TABELLA_MOTORE), scrivi=lambda _m: None
    )
    ap.controlla(db.connetti, frammenti, scrivi=lambda _m: None)
    ap.togli(db.connetti, chiedi=risposte(TABELLA_MOTORE), scrivi=lambda _m: None)
    sulla_demo = [s for s, _ in db.registro if CHUNK.search(s)]
    assert sulla_demo  # stato e copia la leggono
    assert all(s.startswith("SELECT") for s in sulla_demo)
    assert db.tabelle["chunk"] == chunk


# --- --controlla ---


def test_controlla_passa_su_righe_uguali():
    frammenti = frammenti_con_contesto(casuali=True)
    db = db_con_tabella(frammenti)
    messaggi: list = []
    assert ap.controlla(db.connetti, frammenti, scrivi=messaggi.append) == 0
    assert messaggi[-1] == "Allineamento: sì"


def cambia_bit(riga):
    riga[3] = riga[3].copy()
    riga[3][7] = np.nextafter(riga[3][7], np.float32(np.inf))


def cambia_testo(riga):
    riga[1] = riga[1] + " "


def cambia_contesto(riga):
    riga[4] = "un altro contesto"


@pytest.mark.parametrize("cambio", [cambia_bit, cambia_testo, cambia_contesto])
def test_controlla_scatta_su_un_bit_un_testo_un_contesto(cambio):
    frammenti = frammenti_con_contesto(casuali=True)
    db = db_con_tabella(frammenti)
    [riga] = [r for r in db.tabelle[TABELLA_MOTORE] if r[4]]
    cambio(riga)
    messaggi: list = []
    assert ap.controlla(db.connetti, frammenti, scrivi=messaggi.append) == 1
    assert messaggi[-1] == "Allineamento: NO"


def test_controlla_si_ferma_se_la_tabella_non_ha_contesti():
    frammenti = frammenti_con_contesto()
    db = db_con_tabella(frammenti)
    for riga in db.tabelle[TABELLA_MOTORE]:
        riga[4] = None
    messaggi: list = []
    assert ap.controlla(db.connetti, frammenti, scrivi=messaggi.append) == 1
    assert messaggi[-1].startswith("Allineamento: NO, nessun contesto")


# --- sola lettura e protezione per righe ---


def test_stato_e_controlla_si_collegano_in_sola_lettura():
    frammenti = frammenti_con_contesto()
    db = db_con_tabella(frammenti)
    messaggi: list = []
    ap.stato(db.connetti, frammenti, scrivi=messaggi.append)
    ap.controlla(db.connetti, frammenti, scrivi=lambda _m: None)
    assert db.aperte == [True, True]
    assert messaggi[0] == "Chroma (copia): 3 righe, 2 con sha256, 1 contesti validi"
    assert messaggi[1] == "Postgres, chunk: 0 righe"
    assert messaggi[2] == "Postgres, chunk_motore: esiste, 3 righe"
    assert messaggi[3].startswith("  chunk: protezione per righe sì")
    assert messaggi[4].startswith("  chunk_motore: protezione per righe no")
    assert "proprietaria" in messaggi[4]
    assert messaggi[5].endswith("BYPASSRLS): no")


def test_stato_senza_tabella_del_motore():
    db = PostgresFinto()
    messaggi: list = []
    ap.stato(db.connetti, frammenti_con_contesto(), scrivi=messaggi.append)
    assert messaggi[2] == "Postgres, chunk_motore: non esiste"
    assert not any(m.startswith("  chunk_motore") for m in messaggi)


# --- --copia-chunk ---


def test_copia_chunk_legge_soltanto_e_non_sovrascrive(tmp_path):
    from datetime import date

    chunk = [
        (2, "secondo", {"fonte": "d.pdf", "chunk_num": 2}, [0.25, 0.5]),
        (1, "primo", {"fonte": "d.pdf", "chunk_num": 1}, [0.5, 0.25]),
    ]
    db = PostgresFinto(chunk=chunk)
    giorno = date(2026, 12, 4)
    ap.copia_chunk(db.connetti, tmp_path, oggi=giorno, scrivi=lambda _m: None)
    cartella = tmp_path / "2026-12-04"
    righe = (cartella / "chunk.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(righe) == 2
    assert np.load(cartella / "chunk_vettori.npy").shape == (2, 2)
    assert (
        (cartella / "impronte.txt").read_text(encoding="utf-8").startswith("righe 2\n")
    )
    assert db.aperte == [True]
    assert all(s.startswith("SELECT") for s, _ in db.registro)
    with pytest.raises(ap.Fermata, match="esiste già"):
        ap.copia_chunk(db.connetti, tmp_path, oggi=giorno)


# --- errori ---


def test_un_errore_di_postgres_mostra_solo_il_tipo(capsys):
    def connetti(**_o):
        raise psycopg.OperationalError("host-segreto parolasegreta")

    esito = ap.principale(
        ["--stato"], connetti=connetti, frammenti=frammenti_con_contesto
    )
    uscita = capsys.readouterr().out
    assert esito == 2
    assert "Errore di Postgres: OperationalError" in uscita
    assert "segreto" not in uscita


def test_il_vettore_come_testo_torna_bit_per_bit():
    rng = np.random.default_rng(3)
    vettore = rng.standard_normal(384).astype(np.float32)
    testo = ap.vettore_come_testo(vettore)
    riletto = np.asarray(
        [np.float32(float(x)) for x in testo.strip("[]").split(",")], dtype=np.float32
    )
    assert riletto.tobytes() == vettore.tobytes()


def test_il_contesto_sta_solo_nella_sua_colonna():
    for riga in ap.righe_da_scrivere(frammenti_con_contesto()):
        assert CONTESTO_SEGRETO not in riga[2]
        assert CONTESTO_SEGRETO not in riga[1]
