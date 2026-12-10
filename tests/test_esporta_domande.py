"""Test dell'esportazione delle domande salvate (passo 20, giro 2).

Senza Postgres: percorsi, scelta dell'indirizzo e forma delle righe.
"""

from datetime import UTC, datetime
from uuid import UUID

import psycopg
import pytest

from scripts.diagnostica import esporta_domande as e
from src.config import DATI_GREZZI_DIR, ROOT_DIR
from src.registro_domande import CAMPI_DOMANDA, CAMPI_SEGNALE

ID_A = UUID("00000000-0000-4000-8000-00000000000a")
ID_B = UUID("00000000-0000-4000-8000-00000000000b")
ORA = datetime(2026, 12, 10, 11, 0, tzinfo=UTC)


def domanda(id_risposta):
    riga = dict.fromkeys(CAMPI_DOMANDA)
    riga.update(id_risposta=id_risposta, id_sessione=ID_A, creato_il=ORA)
    return riga


def segnale(id_segnale, id_risposta):
    riga = dict.fromkeys(CAMPI_SEGNALE)
    riga.update(
        id_segnale=id_segnale,
        id_risposta=id_risposta,
        id_sessione=ID_A,
        creato_il=ORA,
        tipo="seleziona",
    )
    return riga


def test_uscita_dentro_il_repository_rifiutata():
    with pytest.raises(SystemExit, match="dentro il repository"):
        e.uscita_ammessa(ROOT_DIR / "data" / "domande.jsonl")


def test_uscita_fuori_da_dati_grezzi_rifiutata(tmp_path):
    with pytest.raises(SystemExit, match="dati-grezzi"):
        e.uscita_ammessa(tmp_path / "domande.jsonl")


def test_uscita_sotto_dati_grezzi_ammessa():
    percorso = DATI_GREZZI_DIR / "registro" / "non-esiste-domande-prova.jsonl"
    assert e.uscita_ammessa(percorso) == percorso.resolve()


def test_legge_solo_l_indirizzo_di_lettura(monkeypatch):
    chiamate = []
    monkeypatch.setattr(psycopg, "connect", lambda *a, **k: chiamate.append(a))
    monkeypatch.setenv("DATABASE_URL", "postgresql://proprietario@esempio/db")
    monkeypatch.delenv("DATABASE_URL_LETTURA", raising=False)
    with pytest.raises(psycopg.OperationalError, match="DATABASE_URL_LETTURA"):
        e.connetti_lettura()
    assert chiamate == []


def test_connessione_in_sola_lettura(monkeypatch):
    class Finta:
        read_only = False

    finta = Finta()
    monkeypatch.setattr(psycopg, "connect", lambda *a, **k: finta)
    monkeypatch.setenv("DATABASE_URL_LETTURA", "postgresql://lettura@esempio/db")
    assert e.connetti_lettura().read_only is True


def test_errore_di_connessione_senza_indirizzo(monkeypatch):
    indirizzo = "postgresql://lettura:segreta@esempio/db"

    def rifiuta(*a, **k):
        raise psycopg.OperationalError(f"non raggiungibile: {indirizzo}")

    monkeypatch.setattr(psycopg, "connect", rifiuta)
    monkeypatch.setenv("DATABASE_URL_LETTURA", indirizzo)
    with pytest.raises(psycopg.OperationalError) as errore:
        e.connetti_lettura()
    assert "segreta" not in str(errore.value)
    assert errore.value.__cause__ is None


def test_righe_con_i_segnali_della_risposta_e_orfani():
    righe = e.righe_esportate(
        [domanda(ID_A)],
        [segnale(ID_B, ID_A), segnale(ID_A, None)],
    )
    assert [r["tipo_riga"] for r in righe] == ["domanda", "segnale_senza_risposta"]
    assert righe[0]["id_risposta"] == str(ID_A)
    assert righe[0]["creato_il"] == ORA.isoformat()
    assert [s["id_segnale"] for s in righe[0]["segnali"]] == [str(ID_B)]
    assert righe[1]["id_risposta"] is None
    assert set(righe[0]) == {"tipo_riga", "segnali", *CAMPI_DOMANDA}
    assert set(righe[1]) == {"tipo_riga", *CAMPI_SEGNALE}


def test_le_interrogazioni_sono_solo_select():
    for interrogazione in (e.sql_domande(), e.sql_segnali()):
        testo = interrogazione.as_string(None).upper()
        assert testo.startswith("SELECT ")
        for parola in ("INSERT", "UPDATE", "DELETE", "DROP", "ALTER", "CREATE"):
            assert parola not in testo
