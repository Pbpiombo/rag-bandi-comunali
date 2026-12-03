"""ArchivioPostgres e connessione (fermata 5 del 19e, docs/piano-fermata-5.md).

- vettori da Postgres (liste di numeri, pgvector.Vector, numpy): stessi bit;
- righe in disordine: frammenti in ordine di id, e la lettura non ha ORDER BY;
- contesti dalla colonna, controllati con l'impronta del testo, mai nei
  metadati né nei documenti; senza contesti o con la tabella vuota si ferma;
- connessione in sola lettura, tabella da TABELLA_MOTORE, mai chunk;
- un errore di connessione mostra solo il tipo, mai l'indirizzo;
- giro completo: righe scritte dallo script, rilette dall'archivio, nessuna
  differenza (anche nei bit dei vettori).

Nessun Postgres vero: PostgresFinto tiene le tabelle in memoria.
"""

import copy
import re

import numpy as np
import psycopg
import pytest
from pgvector import Vector

from src import motore as mo
from src.config import TABELLA_MOTORE
from tests.test_motore import EmbeddingsFinti, get_con_avviso, unitario

# --- Postgres finto ---


def sql_di(query) -> str:
    """Il testo di una query, semplice o composta con psycopg.sql."""
    return query if isinstance(query, str) else query.as_string(None)


def nome_in(sql: str, verbo: str) -> str:
    return re.search(verbo + r' "(\w+)"', sql).group(1)


class RisultatoFinto:
    def __init__(self, righe) -> None:
        self.righe = list(righe)

    def fetchone(self):
        return self.righe[0] if self.righe else None

    def fetchall(self):
        return list(self.righe)


class PostgresFinto:
    """Le tabelle in memoria e il registro di ogni istruzione con la sua connessione.

    Le righe della tabella del motore escono in ordine inverso a quello di
    scrittura, con il vettore come lista di numeri (real[] letto in binario).
    Una scrittura su una connessione in sola lettura è un errore, come in
    Postgres.
    """

    def __init__(self, chunk=None) -> None:
        self.tabelle: dict[str, list] = {"chunk": list(chunk or [])}
        self.registro: list[tuple[str, bool]] = []
        self.aperte: list[bool] = []
        self.protezione = {"chunk": (True, False, True)}

    def connetti(self, sola_lettura: bool = True):
        self.aperte.append(sola_lettura)
        return ConnessioneFinta(self, sola_lettura)


class ConnessioneFinta:
    def __init__(self, db: PostgresFinto, sola_lettura: bool) -> None:
        self.db = db
        self.read_only = sola_lettura
        self.chiusa = False

    def cursor(self, binary=False):
        return CursoreFinto(self)

    def execute(self, query, parametri=None):
        return RisultatoFinto(esegui(self, sql_di(query), parametri))

    def transaction(self):
        return TransazioneFinta(self.db)

    def rollback(self):
        pass

    def close(self):
        self.chiusa = True


class TransazioneFinta:
    def __init__(self, db) -> None:
        self.db = db

    def __enter__(self):
        self.prima = copy.deepcopy(self.db.tabelle)
        return self

    def __exit__(self, tipo, *_a):
        if tipo is not None:
            self.db.tabelle = self.prima
        return False


class CursoreFinto:
    def __init__(self, conn) -> None:
        self.conn = conn
        self.righe: list = []

    def __enter__(self):
        return self

    def __exit__(self, *_a):
        return False

    def execute(self, query, parametri=None):
        self.righe = esegui(self.conn, sql_di(query), parametri)

    def executemany(self, query, elenco):
        for parametri in elenco:
            esegui(self.conn, sql_di(query), parametri)

    def fetchall(self):
        return list(self.righe)


def esegui(conn: ConnessioneFinta, sql: str, parametri):
    db = conn.db
    db.registro.append((sql, conn.read_only))
    scrive = sql.split()[0] in ("CREATE", "INSERT", "DROP", "ALTER", "DELETE")
    if scrive and conn.read_only:
        raise psycopg.errors.ReadOnlySqlTransaction("transazione in sola lettura")
    if "to_regclass" in sql:
        return [(parametri[0] in db.tabelle,)]
    if sql.startswith("SELECT count(*)"):
        return [(len(db.tabelle[nome_in(sql, "FROM")]),)]
    if "pg_class" in sql:
        return [(n, *db.protezione.get(n, (False, False, True))) for n in parametri[0]]
    if "pg_roles" in sql:
        return [(False,)]
    if sql.startswith("CREATE TABLE"):
        db.tabelle[nome_in(sql, "TABLE")] = []
        return []
    if sql.startswith("INSERT INTO"):
        id_, testo, meta, vettore, contesto, impronta = parametri
        # come pgvector: ogni numero del testo letto come numero a 4 byte
        numeri = np.asarray(
            [np.float32(float(x)) for x in vettore.strip("[]").split(",")],
            dtype=np.float32,
        )
        db.tabelle[nome_in(sql, "INTO")].append(
            [id_, testo, meta, numeri, contesto, impronta]
        )
        return []
    if sql.startswith("DROP TABLE"):
        del db.tabelle[nome_in(sql, "TABLE")]
        return []
    if sql.startswith("SELECT id_chroma"):
        righe = db.tabelle[nome_in(sql, "FROM")]
        return [
            (r[0], r[1], r[2], [float(x) for x in r[3]], r[4], r[5])
            for r in reversed(righe)
        ]
    if sql.startswith("SELECT id, testo, metadata"):
        return [tuple(r) for r in db.tabelle["chunk"]]
    raise AssertionError(f"istruzione non prevista: {sql}")


# --- frammenti di prova ---

CONTESTO_SEGRETO = "Contesto segreto del primo frammento"


def frammenti_con_contesto(casuali: bool = False) -> mo.Frammenti:
    """Tre frammenti (due di un avviso), un contesto; con `casuali`, vettori
    float32 a 384 numeri con tutte le cifre, per il controllo dei bit."""
    dati = get_con_avviso()
    if casuali:
        rng = np.random.default_rng(5)
        dati["embeddings"] = rng.standard_normal((3, 384)).astype(np.float32)
    return mo.frammenti_da_get(dati, {("avviso.pdf", 1): CONTESTO_SEGRETO})


def db_con_tabella(frammenti: mo.Frammenti) -> PostgresFinto:
    """Un Postgres finto con la tabella del motore scritta dallo script."""
    from scripts.ingestione import archivio_postgres as ap

    db = PostgresFinto()
    db.tabelle[TABELLA_MOTORE] = [
        [
            r[0],
            r[1],
            r[2],
            np.asarray(
                [np.float32(float(x)) for x in r[3].strip("[]").split(",")],
                dtype=np.float32,
            ),
            r[4],
            r[5],
        ]
        for r in ap.righe_da_scrivere(frammenti)
    ]
    return db


# --- 1. vettori ---


def test_vettori_come_lista_vector_o_numpy_hanno_gli_stessi_bit():
    rng = np.random.default_rng(1)
    originale = rng.standard_normal((2, 384)).astype(np.float32)
    come_lista = [[float(x) for x in riga] for riga in originale]
    come_vector = [Vector(riga) for riga in originale]
    for forma in (come_lista, come_vector, list(originale)):
        matrice = mo.matrice_di(forma)
        assert matrice.dtype == np.float32
        assert matrice.tobytes() == originale.tobytes()


# --- 2. ordine per id, senza ORDER BY ---


def test_righe_in_disordine_escono_per_id_e_la_lettura_non_ordina():
    frammenti = frammenti_con_contesto()
    db = db_con_tabella(frammenti)
    letti = mo.ArchivioPostgres(connetti=db.connetti).frammenti()
    assert letti.ids == ("a", "b", "c")
    [(sql, _)] = db.registro
    assert "ORDER BY" not in sql.upper()
    assert f'FROM "{TABELLA_MOTORE}"' in sql


# --- 3. contesti ---


def test_contesti_dalla_colonna_mai_nei_metadati_ne_nei_documenti():
    db = db_con_tabella(frammenti_con_contesto())
    letti = mo.ArchivioPostgres(connetti=db.connetti).frammenti()
    assert letti.contesti == {("avviso.pdf", 1): CONTESTO_SEGRETO}
    assert all(CONTESTO_SEGRETO not in repr(m) for m in letti.metadati)
    assert all(CONTESTO_SEGRETO not in t for t in letti.testi)
    motore = mo.Motore(letti, EmbeddingsFinti({}, unitario(0, 0, 1)))
    for d in motore.documenti:
        assert CONTESTO_SEGRETO not in d.page_content
        assert CONTESTO_SEGRETO not in repr(d.metadata)


def test_contesto_con_impronta_diversa_scartato_e_contato():
    db = db_con_tabella(frammenti_con_contesto())
    [riga] = [r for r in db.tabelle[TABELLA_MOTORE] if r[4]]
    riga[1] = "testo cambiato dopo il contesto"
    archivio = mo.ArchivioPostgres(connetti=db.connetti)
    letti = archivio.frammenti()
    assert letti.contesti == {}
    assert archivio.scarti.impronta_diversa == [("avviso.pdf", 1)]


def test_tabella_senza_contesti_o_vuota_ferma_il_motore():
    senza = mo.frammenti_da_get(get_con_avviso())
    db = db_con_tabella(senza)
    with pytest.raises(mo.ErroreContesti, match="nessun contesto"):
        mo.ArchivioPostgres(connetti=db.connetti).frammenti()
    db.tabelle[TABELLA_MOTORE] = []
    with pytest.raises(mo.ErroreContesti, match="vuota"):
        mo.ArchivioPostgres(connetti=db.connetti).frammenti()


# --- 4. sola lettura, nome della tabella, mai chunk ---


def test_lettura_in_sola_lettura_dalla_tabella_della_configurazione():
    db = db_con_tabella(frammenti_con_contesto())
    archivio = mo.ArchivioPostgres(connetti=db.connetti)
    assert archivio.tabella == TABELLA_MOTORE == "chunk_motore"
    archivio.frammenti()
    assert db.aperte == [True]
    assert all(sola for _, sola in db.registro)


@pytest.mark.parametrize("nome", ["chunk", "CHUNK", '"chunk"', "chunk; drop", ""])
def test_la_tabella_della_demo_e_i_nomi_strani_sono_rifiutati(nome):
    with pytest.raises(ValueError):
        mo.tabella_sicura(nome)
    with pytest.raises(ValueError):
        mo.ArchivioPostgres(nome, connetti=lambda **_: pytest.fail("connessione"))


# --- 5. errori di connessione: solo il tipo ---

INDIRIZZO_SEGRETO = "postgresql://utente:parolasegreta@host-segreto:6543/db"


def test_errore_di_connessione_mostra_solo_il_tipo(monkeypatch):
    def connect(indirizzo, **_o):
        raise psycopg.OperationalError(f"impossibile collegarsi a {indirizzo}")

    monkeypatch.setenv("DATABASE_URL", INDIRIZZO_SEGRETO)
    monkeypatch.setattr(psycopg, "connect", connect)
    with pytest.raises(psycopg.OperationalError) as info:
        mo.connetti_postgres()
    messaggio = str(info.value)
    assert messaggio == "connessione a Postgres non riuscita: OperationalError"
    assert info.value.__cause__ is None
    assert info.value.__suppress_context__ is True
    for pezzo in ("parolasegreta", "host-segreto", "utente", "6543"):
        assert pezzo not in messaggio


def test_senza_indirizzo_errore_chiaro_senza_collegarsi(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setattr(
        psycopg, "connect", lambda *_a, **_o: pytest.fail("collegamento tentato")
    )
    with pytest.raises(psycopg.OperationalError, match="DATABASE_URL mancante"):
        mo.connetti_postgres()


def test_connessione_riuscita_in_sola_lettura_per_predefinito(monkeypatch):
    class Conn:
        read_only = False

    monkeypatch.setenv("DATABASE_URL", INDIRIZZO_SEGRETO)
    monkeypatch.setattr(psycopg, "connect", lambda *_a, **_o: Conn())
    assert mo.connetti_postgres().read_only is True
    assert mo.connetti_postgres(sola_lettura=False).read_only is False


# --- 6. giro completo ---


@pytest.mark.parametrize("casuali", [False, True])
def test_righe_scritte_e_rilette_uguali_anche_nei_bit(casuali):
    frammenti = frammenti_con_contesto(casuali=casuali)
    db = db_con_tabella(frammenti)
    letti = mo.ArchivioPostgres(connetti=db.connetti).frammenti()
    assert frammenti.differenze(letti) == []
    assert letti.matrice.tobytes() == frammenti.matrice.tobytes()


def test_carica_motore_usa_l_archivio_dato(monkeypatch):
    db = db_con_tabella(frammenti_con_contesto())
    monkeypatch.setattr(mo, "carica_embeddings", lambda solo_locale=False: None)
    monkeypatch.setattr(mo, "carica_riordinatore", lambda solo_locale=False: "rr")
    monkeypatch.setattr(
        mo.ArchivioChroma, "frammenti", lambda self: pytest.fail("Chroma letto")
    )
    motore, riordino = mo.carica_motore(
        archivio=mo.ArchivioPostgres(connetti=db.connetti)
    )
    assert motore.frammenti.ids == ("a", "b", "c")
    assert motore.contesti == {("avviso.pdf", 1): CONTESTO_SEGRETO}
    assert riordino.modello == "rr"
