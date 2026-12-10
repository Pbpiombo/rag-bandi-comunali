"""archivio_postgres: carico con lo scambio dei nomi (giro A2, A.9.5).

- --proteggi rifiuta chunk e chunk_motore prima di collegarsi; senza
  conferma non scrive; con la conferma accende la protezione, toglie i
  permessi a PUBLIC, anon e authenticated, dà SELECT e la regola al solo
  ruolo, in una transazione, e ricontrolla prima di confermare;
- --scambia si ferma senza toccare niente se la tabella nuova non è
  protetta, ha righe diverse dalle attese o chunk_motore_prima esiste;
  blocca prima di rinominare; rinomina tabelle e indici; toglie i permessi
  a chunk_motore_prima; un errore a metà lascia tutto com'era;
- --scambia --indietro ridà protezione, regola e SELECT alla tabella che
  torna chunk_motore, ricontrolla prima di confermare, si ferma se
  chunk_motore_nuova esiste;
- --mostra-sql non si collega e stampa le istruzioni che il comando esegue;
- --copia-motore legge soltanto e non sovrascrive.

Nessun Postgres vero: PostgresScambio tiene tabelle, indici, protezione,
regole e permessi in memoria. Il ruolo dei test è un nome finto.
"""

import copy
import re

import numpy as np
import psycopg
import pytest

from scripts.ingestione import archivio_postgres as ap
from src.config import TABELLA_MOTORE

RUOLO = "ruolo_finto"
NUOVA = ap.TABELLA_NUOVA
PRIMA = ap.TABELLA_PRIMA
TUTTI = {"SELECT", "INSERT", "UPDATE", "DELETE", "TRUNCATE", "REFERENCES", "TRIGGER"}


def risposte(*testi):
    elenco = list(testi)
    return lambda _domanda: elenco.pop(0)


def tabella_finta(righe: int, protetta: bool = False) -> dict:
    return {
        "righe": [[f"id{i}", "t", "{}", [0.5, 0.5], None, "h"] for i in range(righe)],
        "rls": protetta,
        "permessi": {RUOLO: {"SELECT"}} if protetta else {},
        "regole": {ap.REGOLA: ("SELECT", [RUOLO], "true")} if protetta else {},
    }


class PostgresScambio:
    """Tabelle, indici delle chiavi primarie, protezione, regole e permessi.

    Ogni istruzione si registra con la connessione e con il numero della
    transazione (0 fuori da una transazione). LOCK fuori da una transazione
    è un errore, come in Postgres; una scrittura su una connessione in sola
    lettura anche. `fallisci_su`: un pezzo di testo che fa fallire
    l'istruzione che lo contiene; `ignora_grant`: GRANT senza effetto.
    """

    def __init__(self) -> None:
        self.stato = {"tabelle": {"chunk": tabella_finta(2)}, "indici": {}}
        self.registro: list[tuple[str, bool, int]] = []
        self.aperte: list[bool] = []
        self.transazioni = 0
        self.fallisci_su: str | None = None
        self.ignora_grant = False

    @property
    def tabelle(self) -> dict:
        return self.stato["tabelle"]

    def aggiungi(self, nome: str, tabella: dict) -> None:
        self.tabelle[nome] = tabella
        self.stato["indici"][f"{nome}_pkey"] = nome

    def connetti(self, sola_lettura: bool = True):
        self.aperte.append(sola_lettura)
        return Connessione(self, sola_lettura)

    def scritture(self) -> list[tuple[str, int]]:
        return [(s, t) for s, _l, t in self.registro if not s.startswith("SELECT")]


class Risultato:
    def __init__(self, righe) -> None:
        self.righe = list(righe)

    def fetchone(self):
        return self.righe[0] if self.righe else None

    def fetchall(self):
        return list(self.righe)


class Connessione:
    def __init__(self, db: PostgresScambio, sola_lettura: bool) -> None:
        self.db = db
        self.read_only = sola_lettura
        self.transazione = 0

    def execute(self, query, parametri=None):
        testo = query if isinstance(query, str) else query.as_string(None)
        return Risultato(esegui(self, testo, parametri))

    def cursor(self, binary=False):
        return Cursore(self)

    def transaction(self):
        return Transazione(self)

    def rollback(self):
        pass

    def close(self):
        pass


class Cursore:
    def __init__(self, conn) -> None:
        self.conn = conn
        self.righe: list = []

    def __enter__(self):
        return self

    def __exit__(self, *_a):
        return False

    def execute(self, query, parametri=None):
        self.righe = self.conn.execute(query, parametri).righe

    def fetchall(self):
        return list(self.righe)


class Transazione:
    def __init__(self, conn: Connessione) -> None:
        self.conn = conn

    def __enter__(self):
        db = self.conn.db
        db.transazioni += 1
        self.conn.transazione = db.transazioni
        self.prima = copy.deepcopy(db.stato)
        return self

    def __exit__(self, tipo, *_a):
        if tipo is not None:
            self.conn.db.stato = self.prima
        self.conn.transazione = 0
        return False


def _nomi(testo: str) -> list[str]:
    return re.findall(r'"(\w+)"', testo)


def esegui(conn: Connessione, testo: str, parametri):
    db = conn.db
    db.registro.append((testo, conn.read_only, conn.transazione))
    if db.fallisci_su and db.fallisci_su in testo:
        raise psycopg.errors.InternalError("errore finto")
    scrive = testo.split()[0] in (
        "CREATE",
        "INSERT",
        "DROP",
        "ALTER",
        "DELETE",
        "GRANT",
        "REVOKE",
        "LOCK",
    )
    if scrive and conn.read_only:
        raise psycopg.errors.ReadOnlySqlTransaction("transazione in sola lettura")
    tabelle = db.tabelle
    if "to_regclass" in testo:
        return [(parametri[0] in tabelle,)]
    if testo.startswith("SELECT count(*)"):
        return [(len(tabelle[_nomi(testo)[0]]["righe"]),)]
    if "relrowsecurity FROM pg_class" in testo:
        nome = re.search(r"relname = '(\w+)'", testo)[1]
        return [(tabelle[nome]["rls"],)] if nome in tabelle else []
    if "pg_class" in testo:  # SQL_PROTEZIONE di --stato
        return [
            (n, tabelle[n]["rls"], False, True) for n in parametri[0] if n in tabelle
        ]
    if "pg_roles" in testo:
        return [(False,)]
    if "pg_policies" in testo:
        nome = re.search(r"tablename = '(\w+)'", testo)[1]
        return [(p, *v) for p, v in tabelle[nome]["regole"].items()]
    if testo.startswith("SELECT has_table_privilege"):
        ruolo, nome, privilegi = re.findall(r"'([^']*)'", testo)
        chiesti = {p.strip() for p in privilegi.split(",")}
        avuti = tabelle[nome]["permessi"].get(ruolo, set())
        return [(bool(chiesti & avuti),)]
    if testo.startswith("LOCK TABLE"):
        if not conn.transazione:
            raise psycopg.errors.NoActiveSqlTransaction("LOCK fuori da una transazione")
        tabelle[_nomi(testo)[0]]  # la tabella deve esistere
        return []
    if testo.startswith("ALTER TABLE") and "RENAME TO" in testo:
        da, a = _nomi(testo)
        if a in tabelle:
            raise psycopg.errors.DuplicateTable(a)
        tabelle[a] = tabelle.pop(da)
        return []
    if testo.startswith("ALTER INDEX"):
        da, a = _nomi(testo)
        indici = db.stato["indici"]
        if a in indici:
            raise psycopg.errors.DuplicateTable(a)
        indici[a] = indici.pop(da)
        return []
    if testo.startswith("ALTER TABLE") and "ENABLE ROW LEVEL SECURITY" in testo:
        tabelle[_nomi(testo)[0]]["rls"] = True
        return []
    if testo.startswith("REVOKE ALL ON TABLE"):
        nome, *ruoli = _nomi(testo)
        permessi = tabelle[nome]["permessi"]
        for ruolo in [*ruoli, "public"] if "PUBLIC" in testo else ruoli:
            permessi.pop(ruolo, None)
        return []
    if testo.startswith("GRANT SELECT ON TABLE"):
        nome, ruolo = _nomi(testo)
        if not db.ignora_grant:
            tabelle[nome]["permessi"].setdefault(ruolo, set()).add("SELECT")
        return []
    if testo.startswith("DROP POLICY IF EXISTS"):
        regola, nome = _nomi(testo)
        tabelle[nome]["regole"].pop(regola, None)
        return []
    if testo.startswith("CREATE POLICY"):
        regola, nome, ruolo = _nomi(testo)
        tabelle[nome]["regole"][regola] = ("SELECT", [ruolo], "true")
        return []
    if testo.startswith("SELECT id_chroma"):
        return [tuple(r) for r in tabelle[_nomi(testo)[0]]["righe"]]
    raise AssertionError(f"istruzione non prevista: {testo}")


def db_pronto(righe_nuova: int = 4, protetta: bool = True) -> PostgresScambio:
    """chunk_motore di oggi (3 righe, protetta) e la tabella nuova."""
    db = PostgresScambio()
    db.aggiungi(TABELLA_MOTORE, tabella_finta(3, protetta=True))
    db.aggiungi(NUOVA, tabella_finta(righe_nuova, protetta=protetta))
    return db


def niente(_m):
    return None


# --- --proteggi ---


@pytest.mark.parametrize("tabella", ["chunk", TABELLA_MOTORE])
def test_proteggi_rifiuta_chunk_e_chunk_motore_prima_di_collegarsi(tabella):
    def connetti(**_o):
        pytest.fail("collegamento tentato")

    with pytest.raises(ValueError):
        ap.proteggi(connetti, tabella, RUOLO, chiedi=risposte(tabella))


@pytest.mark.parametrize("ruolo", [None, "anon", "public", "authenticated", "Ruolo"])
def test_il_ruolo_di_lettura_deve_essere_un_nome_semplice_e_non_pubblico(ruolo):
    with pytest.raises(ValueError):
        ap.ruolo_sicuro(ruolo)


def test_proteggi_senza_conferma_non_scrive():
    db = PostgresScambio()
    db.aggiungi(NUOVA, tabella_finta(4))
    esito = ap.proteggi(db.connetti, NUOVA, RUOLO, chiedi=risposte("sì"), scrivi=niente)
    assert esito == 1
    assert db.scritture() == []
    assert db.tabelle[NUOVA]["rls"] is False


def test_proteggi_in_una_transazione_con_protezione_regola_e_permessi():
    db = PostgresScambio()
    nuova = tabella_finta(4)
    nuova["permessi"] = {"anon": {"SELECT"}, "public": {"INSERT"}}
    db.aggiungi(NUOVA, nuova)
    esito = ap.proteggi(
        db.connetti, NUOVA, RUOLO, chiedi=risposte(NUOVA), scrivi=niente
    )
    assert esito == 0
    t = db.tabelle[NUOVA]
    assert t["rls"] is True
    assert t["permessi"] == {RUOLO: {"SELECT"}}
    assert t["regole"] == {ap.REGOLA: ("SELECT", [RUOLO], "true")}
    scritture = db.scritture()
    assert scritture
    assert {n for _s, n in scritture} == {1}  # una transazione sola
    assert all(NUOVA in s for s, _n in scritture)
    assert db.aperte == [False]


def test_proteggi_ricontrolla_e_annulla_se_il_permesso_non_c_e():
    db = PostgresScambio()
    db.aggiungi(NUOVA, tabella_finta(4))
    db.ignora_grant = True
    with pytest.raises(ap.Fermata, match="il ruolo non ha SELECT"):
        ap.proteggi(db.connetti, NUOVA, RUOLO, chiedi=risposte(NUOVA), scrivi=niente)
    assert db.tabelle[NUOVA]["rls"] is False  # annullato tutto


# --- --scambia ---


def test_scambia_rinomina_tabelle_e_indici_e_toglie_i_permessi_a_prima():
    db = db_pronto()
    esito = ap.scambia(
        db.connetti, RUOLO, 4, chiedi=risposte(TABELLA_MOTORE), scrivi=niente
    )
    assert esito == 0
    t = db.tabelle
    assert len(t[TABELLA_MOTORE]["righe"]) == 4
    assert len(t[PRIMA]["righe"]) == 3
    assert NUOVA not in t
    assert t[PRIMA]["rls"] is True
    assert t[PRIMA]["permessi"] == {}
    assert t[TABELLA_MOTORE]["permessi"] == {RUOLO: {"SELECT"}}
    assert set(db.stato["indici"]) == {f"{TABELLA_MOTORE}_pkey", f"{PRIMA}_pkey"}
    # il nome dell'indice della tabella nuova è libero per il carico dopo
    assert f"{NUOVA}_pkey" not in db.stato["indici"]
    assert t["chunk"] == tabella_finta(2)


def test_scambia_blocca_prima_di_rinominare_e_in_una_transazione():
    db = db_pronto()
    ap.scambia(db.connetti, RUOLO, 4, chiedi=risposte(TABELLA_MOTORE), scrivi=niente)
    scritture = db.scritture()
    assert {n for _s, n in scritture} == {1}
    blocchi = [i for i, (s, _n) in enumerate(scritture) if s.startswith("LOCK")]
    rinomine = [i for i, (s, _n) in enumerate(scritture) if "RENAME" in s]
    assert len(blocchi) == 2 and rinomine
    assert max(blocchi) < min(rinomine)
    assert TABELLA_MOTORE in scritture[0][0]


def _senza_rls(db):
    db.tabelle[NUOVA]["rls"] = False


def _senza_regola(db):
    db.tabelle[NUOVA]["regole"] = {}


def _senza_select(db):
    db.tabelle[NUOVA]["permessi"] = {}


def _anon(db):
    db.tabelle[NUOVA]["permessi"]["anon"] = {"SELECT"}


def _public(db):
    db.tabelle[NUOVA]["permessi"]["public"] = {"TRUNCATE"}


def _ruolo_che_scrive(db):
    db.tabelle[NUOVA]["permessi"][RUOLO] = {"SELECT", "INSERT"}


def _prima_esiste(db):
    db.aggiungi(PRIMA, tabella_finta(1))


@pytest.mark.parametrize(
    ("guasto", "messaggio"),
    [
        (_senza_rls, "protezione per righe spenta"),
        (_senza_regola, "regola di lettura"),
        (_senza_select, "non ha SELECT"),
        (_anon, "anon ha permessi"),
        (_public, "public ha permessi"),
        (_ruolo_che_scrive, "oltre SELECT"),
        (_prima_esiste, "esiste già"),
    ],
)
def test_scambia_si_ferma_senza_toccare_niente(guasto, messaggio):
    db = db_pronto()
    guasto(db)
    prima = copy.deepcopy(db.stato)
    with pytest.raises(ap.Fermata, match=messaggio):
        ap.scambia(
            db.connetti, RUOLO, 4, chiedi=risposte(TABELLA_MOTORE), scrivi=niente
        )
    assert db.stato == prima
    assert db.scritture() == []


def test_scambia_si_ferma_se_le_righe_non_sono_quelle_attese():
    db = db_pronto(righe_nuova=5)
    with pytest.raises(ap.Fermata, match="5 righe invece di 4"):
        ap.scambia(
            db.connetti, RUOLO, 4, chiedi=risposte(TABELLA_MOTORE), scrivi=niente
        )
    assert db.scritture() == []


def test_scambia_senza_conferma_non_scrive():
    db = db_pronto()
    esito = ap.scambia(db.connetti, RUOLO, 4, chiedi=risposte(NUOVA), scrivi=niente)
    assert esito == 1
    assert db.scritture() == []


def test_scambia_annulla_tutto_se_un_istruzione_fallisce_a_meta():
    db = db_pronto()
    prima = copy.deepcopy(db.stato)
    db.fallisci_su = f'ALTER INDEX "{NUOVA}_pkey"'
    with pytest.raises(psycopg.Error):
        ap.scambia(
            db.connetti, RUOLO, 4, chiedi=risposte(TABELLA_MOTORE), scrivi=niente
        )
    assert db.stato == prima


def test_scambia_ricontrolla_prima_di_confermare():
    """Se la tabella che diventa chunk_motore perde i permessi durante la
    transazione, lo scambio si annulla."""
    db = db_pronto()
    originale = ap.sql_togli_permessi

    def togli_anche_alla_nuova(tabella, ruolo):
        return [*originale(tabella, ruolo), *originale(TABELLA_MOTORE, ruolo)]

    prima = copy.deepcopy(db.stato)
    ap.sql_togli_permessi = togli_anche_alla_nuova
    try:
        with pytest.raises(ap.Fermata, match="annullato"):
            ap.scambia(
                db.connetti, RUOLO, 4, chiedi=risposte(TABELLA_MOTORE), scrivi=niente
            )
    finally:
        ap.sql_togli_permessi = originale
    assert db.stato == prima


# --- --scambia --indietro ---


def db_dopo_lo_scambio() -> PostgresScambio:
    db = db_pronto()
    ap.scambia(db.connetti, RUOLO, 4, chiedi=risposte(TABELLA_MOTORE), scrivi=niente)
    return db


def test_indietro_ridà_protezione_regola_e_select_alla_tabella_di_prima():
    db = db_dopo_lo_scambio()
    db.registro.clear()
    esito = ap.indietro(
        db.connetti, RUOLO, chiedi=risposte(TABELLA_MOTORE), scrivi=niente
    )
    assert esito == 0
    t = db.tabelle
    assert len(t[TABELLA_MOTORE]["righe"]) == 3
    assert len(t[NUOVA]["righe"]) == 4
    assert PRIMA not in t
    assert t[TABELLA_MOTORE]["rls"] is True
    assert t[TABELLA_MOTORE]["permessi"] == {RUOLO: {"SELECT"}}
    assert t[TABELLA_MOTORE]["regole"] == {ap.REGOLA: ("SELECT", [RUOLO], "true")}
    assert set(db.stato["indici"]) == {f"{TABELLA_MOTORE}_pkey", f"{NUOVA}_pkey"}
    assert {n for _s, n in db.scritture()} == {db.transazioni}


def test_indietro_ricontrolla_e_annulla_se_il_permesso_non_torna():
    db = db_dopo_lo_scambio()
    prima = copy.deepcopy(db.stato)
    db.ignora_grant = True
    with pytest.raises(ap.Fermata, match="il ruolo non ha SELECT"):
        ap.indietro(db.connetti, RUOLO, chiedi=risposte(TABELLA_MOTORE), scrivi=niente)
    assert db.stato == prima


def test_indietro_si_ferma_se_la_tabella_nuova_esiste():
    db = db_dopo_lo_scambio()
    db.aggiungi(NUOVA, tabella_finta(1))
    with pytest.raises(ap.Fermata, match=f"{NUOVA} esiste già"):
        ap.indietro(db.connetti, RUOLO, chiedi=risposte(TABELLA_MOTORE), scrivi=niente)


# --- --mostra-sql ---


def _vietato(**_o):
    pytest.fail("collegamento tentato")


@pytest.mark.parametrize("comando", ["proteggi", "scambia", "indietro"])
def test_mostra_sql_non_si_collega_e_stampa_quello_che_si_esegue(comando):
    stampato: list = []
    if comando == "proteggi":
        ap.proteggi(_vietato, NUOVA, RUOLO, scrivi=stampato.append, mostra=True)
        db = PostgresScambio()
        db.aggiungi(NUOVA, tabella_finta(4))
        ap.proteggi(db.connetti, NUOVA, RUOLO, chiedi=risposte(NUOVA), scrivi=niente)
    elif comando == "scambia":
        ap.scambia(_vietato, RUOLO, 4, scrivi=stampato.append, mostra=True)
        db = db_pronto()
        ap.scambia(
            db.connetti, RUOLO, 4, chiedi=risposte(TABELLA_MOTORE), scrivi=niente
        )
    else:
        ap.indietro(_vietato, RUOLO, scrivi=stampato.append, mostra=True)
        db = db_dopo_lo_scambio()
        db.registro.clear()
        ap.indietro(db.connetti, RUOLO, chiedi=risposte(TABELLA_MOTORE), scrivi=niente)
    [testo] = stampato
    righe = [r for r in testo.splitlines() if not r.startswith("--")]
    eseguite = [s + ";" for s, n in db.scritture() if n]
    stampate = [r for r in righe if not r.startswith("SELECT")]
    assert stampate == eseguite
    assert all(r.endswith(";") for r in righe)


def test_mostra_sql_dalla_riga_di_comando_non_si_collega(capsys):
    esito = ap.principale(
        [
            "--scambia",
            "--ruolo-lettura",
            RUOLO,
            "--righe-attese",
            "1958",
            "--mostra-sql",
        ],
        connetti=_vietato,
        frammenti=lambda: pytest.fail("Chroma letto"),
    )
    assert esito == 0
    uscita = capsys.readouterr().out
    assert f'ALTER TABLE "{NUOVA}" RENAME TO "{TABELLA_MOTORE}";' in uscita


# --- riga di comando ---


@pytest.mark.parametrize(
    "argomenti",
    [
        ["--scrivi", "--tabella", "chunk"],
        ["--togli", "--tabella", "chunk"],
        ["--copia-motore", "--tabella", "chunk"],
        ["--proteggi", "--tabella", TABELLA_MOTORE, "--ruolo-lettura", RUOLO],
        ["--proteggi", "--tabella", NUOVA, "--ruolo-lettura", "anon"],
        ["--scambia", "--righe-attese", "4"],
    ],
)
def test_riga_di_comando_si_ferma_prima_di_collegarsi(argomenti, capsys):
    esito = ap.principale(
        argomenti, connetti=_vietato, frammenti=lambda: pytest.fail("Chroma letto")
    )
    assert esito == 1
    assert capsys.readouterr().out.startswith("Fermo:")


@pytest.mark.parametrize(
    "argomenti",
    [
        ["--stato", "--indietro"],
        ["--scrivi", "--mostra-sql"],
        ["--scambia", "--tabella", NUOVA, "--ruolo-lettura", RUOLO],
        ["--controlla", "--ruolo-lettura", RUOLO],
    ],
)
def test_opzioni_che_non_vanno_insieme(argomenti):
    with pytest.raises(SystemExit):
        ap.principale(argomenti, connetti=_vietato, frammenti=lambda: None)


# --- --stato con il ruolo e --copia-motore ---


def test_stato_con_il_ruolo_dice_che_cosa_manca():
    from tests.test_archivio_postgres import frammenti_con_contesto

    db = db_pronto(protetta=False)
    db.tabelle[NUOVA]["permessi"] = {"anon": {"SELECT"}}
    messaggi: list = []
    ap.stato(db.connetti, frammenti_con_contesto(), NUOVA, messaggi.append, RUOLO)
    assert messaggi[-1].startswith(
        f"  {NUOVA}, ruolo di lettura: protezione per righe spenta"
    )
    assert "anon ha permessi" in messaggi[-1]
    assert db.aperte == [True]
    messaggi.clear()
    ap.stato(
        db.connetti, frammenti_con_contesto(), TABELLA_MOTORE, messaggi.append, RUOLO
    )
    assert messaggi[-1].endswith("protezione, regola e permessi a posto")


def test_copia_motore_rifiuta_chunk_prima_di_collegarsi(tmp_path):
    with pytest.raises(ValueError, match="demo"):
        ap.copia_motore(_vietato, "chunk", tmp_path, scrivi=niente)
    assert not list(tmp_path.iterdir())


def test_copia_motore_legge_soltanto_e_non_sovrascrive(tmp_path):
    from datetime import date

    db = db_pronto()
    giorno = date(2026, 12, 15)
    ap.copia_motore(db.connetti, TABELLA_MOTORE, tmp_path, oggi=giorno, scrivi=niente)
    cartella = tmp_path / "2026-12-15"
    righe = (
        (cartella / f"{TABELLA_MOTORE}.jsonl").read_text(encoding="utf-8").splitlines()
    )
    assert len(righe) == 3
    assert np.load(cartella / f"{TABELLA_MOTORE}_vettori.npy").shape == (3, 2)
    impronte = (cartella / f"impronte_{TABELLA_MOTORE}.txt").read_text(encoding="utf-8")
    assert impronte.startswith("righe 3\n")
    assert db.aperte == [True]
    assert db.scritture() == []
    with pytest.raises(ap.Fermata, match="esiste già"):
        ap.copia_motore(db.connetti, TABELLA_MOTORE, tmp_path, oggi=giorno)
    # un'altra tabella nella stessa cartella del giorno
    ap.copia_motore(db.connetti, NUOVA, tmp_path, oggi=giorno, scrivi=niente)
    assert (cartella / f"{NUOVA}.jsonl").exists()
