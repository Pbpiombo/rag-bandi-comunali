"""Il salvataggio delle domande e dei gesti sulla risposta (passo 20).

docs/piano-passo-20.md. Due tabelle in sola aggiunta nello schema
`registro` di Postgres: `domande`, una riga per ogni risposta (o per ogni
domanda finita in un errore del servizio), e `segnali`, una riga per ogni
gesto dell'utente (giudizio, segnalazione, scelta nel riquadro, Seleziona,
Togli). Dell'utente non si salva niente: solo un identificativo di
sessione casuale. L'elenco dei campi è chiuso (CAMPI_DOMANDA,
CAMPI_SEGNALE): un campo nuovo è una decisione, non una riga di codice.

Le funzioni che costruiscono le righe sono pure. La scrittura sta dietro
un'interfaccia con due metodi (salva_domanda, salva_segnale):
RegistroPostgres scrive con il solo INSERT, con un utente che ha solo quel
permesso e un indirizzo suo (DATABASE_URL_DOMANDE), mai con la
connessione dell'archivio; RegistroNullo, senza indirizzo, rifiuta ogni
scrittura. salva_senza_fermare intercetta ogni errore: la risposta
all'utente non dipende mai dal salvataggio.
"""

import hashlib
import json
import logging
import os
import uuid
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path

from src.serializza import documenti_in_json, esiti_dati_in_json

registro = logging.getLogger(__name__)

SCHEMA = "registro"
TABELLA_DOMANDE = "domande"
TABELLA_SEGNALI = "segnali"
# Secondi: connessione e scrittura (decisione D8)
TEMPO_MASSIMO = 3
VARIABILE_INDIRIZZO = "DATABASE_URL_DOMANDE"

CAMPI_DOMANDA = (
    "id_risposta",
    "id_sessione",
    "creato_il",
    "ente",
    "provenienza",
    "id_risposta_origine",
    "domanda",
    "risposta",
    "stop_reason",
    "decisione_router",
    "bandi_scelti",
    "proposti",
    "candidati",
    "selezione_ignorata",
    "filtro_bando",
    "scelti_senza_avviso",
    "frammenti",
    "esiti_dati",
    "richiesta",
    "bandi_citati",
    "verifica_livello",
    "verifica_messaggio",
    "verifica_esiti",
    "tempo_totale",
    "tempo_recupero",
    "uso",
    "versioni",
    "errore",
)

CAMPI_SEGNALE = (
    "id_segnale",
    "id_risposta",
    "id_sessione",
    "creato_il",
    "tipo",
    "categoria",
    "nota",
    "id_bando",
    "senza_avviso",
    "ente",
)

# Un "sì" non è un'etichetta di correttezza (voce del 28/11/2026 in
# docs/coda.md, "imparare dall'uso"): per questo ha_risposto_si, non "giusta"
TIPI_SEGNALE = (
    "ha_risposto_si",
    "ha_risposto_no",
    "errore",
    "scelto",
    "nessuno",
    "seleziona",
    "togli",
    "togli_tutti",
)
# Tipi per cui si guarda se il bando ha un avviso in archivio: la lista di
# priorità per lo scarico (piano, sezione 2.4)
TIPI_CON_AVVISO = ("seleziona", "scelto")

# Le categorie di una segnalazione (decisione D3 del 10/12/2026): codice
# salvato e testo mostrato
CATEGORIE = {
    "dato_sbagliato": "Un dato è sbagliato",
    "bando_non_pertinente": "Un bando non c'entra o è scaduto",
    "bando_mancante": "Manca un bando che conosco",
    "poco_chiara": "La risposta non è chiara",
}

# Gli interruttori e i modelli che decidono come nasce una risposta: si
# salvano con ogni riga, così la riga si rilegge sapendo con che cosa è nata
INTERRUTTORI = (
    "ORDINE_C_LR",
    "FILTRO_PER_BANDO",
    "FILTRO_SUI_GEMELLI",
    "SPOSTAMENTI_VICINI",
    "MOTORE_SU_POSTGRES",
    "SELEZIONE_BANDI",
    "SALVA_DOMANDE",
    "ACCORCIA_CITAZIONI",
    "MASSIMO_BANDI_SELEZIONATI",
)
MODELLI = (
    "EMBEDDING_MODEL",
    "REVISIONE_EMBEDDING",
    "MODELLO_RIORDINO",
    "REVISIONE_RIORDINO",
    "CANDIDATI_RIORDINO",
)


# --- valori semplici ---


def nuovo_id() -> str:
    """Un identificativo casuale (uuid4), senza legame con chi usa l'app."""
    return str(uuid.uuid4())


def adesso() -> str:
    """L'ora in UTC, al millesimo di secondo."""
    return datetime.now(UTC).isoformat(timespec="milliseconds")


def domanda_dell_entrata(entrata) -> str:
    """La domanda dall'entrata della catena: la stringa o {"domanda": ...}."""
    return entrata["domanda"] if isinstance(entrata, dict) else entrata


def provenienza_dell_entrata(entrata) -> str:
    """Da dove nasce la chiamata: "riquadro", "selezionati" o "domanda".

    La chiamata dal riquadro porta i bandi proposti; quella con dei bandi
    selezionati porta solo bandi_scelti; la domanda semplice è una stringa.
    """
    if isinstance(entrata, dict):
        if entrata.get("proposti"):
            return "riquadro"
        if entrata.get("bandi_scelti"):
            return "selezionati"
    return "domanda"


def senza_avviso(id_bando: str, bandi_con_avvisi) -> bool | None:
    """Vero se il bando non ha frammenti di avviso; None senza motore.

    Senza motore (la demo, o un motore che non parte) il dato non si sa e
    resta vuoto, non falso (CLAUDE.md, "Principi").
    """
    if bandi_con_avvisi is None:
        return None
    return id_bando not in bandi_con_avvisi


def scelti_senza_avviso(scelti, bandi_con_avvisi) -> list[str] | None:
    """I bandi scelti senza frammenti di avviso; None senza motore."""
    if bandi_con_avvisi is None:
        return None
    return [i for i in scelti if i not in bandi_con_avvisi]


def impronta_testo(testo: str) -> str:
    """sha256 dell'UTF-8 del testo: la stessa di impronta_testo di src/motore.py.

    Ripetuta qui per non caricare il motore all'importazione; il test
    test_impronta_uguale_a_quella_del_motore le tiene uguali.
    """
    return hashlib.sha256(testo.encode("utf-8")).hexdigest()


def impronta_archivio(ids, testi) -> str:
    """L'impronta dei frammenti dell'archivio: coppie (id, impronta del testo).

    Nell'ordine dato (il motore li tiene in ordine di id). Dice se
    l'archivio è cambiato, non che cosa.
    """
    coppie = [[i, impronta_testo(t)] for i, t in zip(ids, testi, strict=True)]
    return hashlib.sha256(json.dumps(coppie).encode("utf-8")).hexdigest()


def impronta_file(percorso: Path) -> str | None:
    """sha256 del file; None se non si legge.

    Per SQLite: un database rigenerato dagli stessi CSV può avere
    un'impronta diversa. Dice "è cambiato o no", non "che cosa".
    """
    try:
        return hashlib.sha256(Path(percorso).read_bytes()).hexdigest()
    except OSError:
        return None


def commit_del_codice(radice: Path) -> str | None:
    """Il commit da cui gira il codice; None se non si sa.

    Prima la variabile COMMIT_APP (scritta dove si avvia l'app), poi i file
    della cartella .git, letti senza lanciare git. Senza nessuno dei due il
    campo resta vuoto e la riga si salva lo stesso.
    """
    dalla_variabile = (os.getenv("COMMIT_APP") or "").strip()
    if dalla_variabile:
        return dalla_variabile
    cartella = Path(radice) / ".git"
    try:
        testa = (cartella / "HEAD").read_text(encoding="utf-8").strip()
        if not testa.startswith("ref:"):
            return testa or None
        riferimento = testa[len("ref:") :].strip()
        file_riferimento = cartella / riferimento
        if file_riferimento.is_file():
            return file_riferimento.read_text(encoding="utf-8").strip() or None
        impacchettati = cartella / "packed-refs"
        if impacchettati.is_file():
            for riga in impacchettati.read_text(encoding="utf-8").splitlines():
                parti = riga.split()
                if len(parti) == 2 and parti[1] == riferimento:
                    return parti[0]
    except OSError:
        return None
    return None


def configurazione() -> dict:
    """Profilo, interruttori e modelli di src/config.py, letti al momento della chiamata.

    profilo: il nome del profilo degli interruttori (RAG_PROFILO), None senza
    profilo (giro F1, docs/piano-verso-la-demo.md, parte F).
    """
    from src import config

    def semplice(valore):
        return list(valore) if isinstance(valore, tuple) else valore

    return {
        "profilo": config.PROFILO,
        "interruttori": {n: semplice(getattr(config, n)) for n in INTERRUTTORI},
        "modelli": {n: getattr(config, n) for n in MODELLI},
    }


# --- le righe ---


def frammenti_della_risposta(documenti, origini) -> list[dict]:
    """I frammenti passati al modello, in ordine, con testo e metadati.

    Il testo pulito si salva perché la riga resti riverificabile anche dopo
    un ricaricamento dell'archivio (decisione D5): gli id cambiano a ogni
    ricaricamento, l'impronta dice se il frammento di oggi è ancora quello.
    I contesti scritti dal modello non sono nei documenti e non si salvano.
    """
    origini = list(origini or [])
    frammenti = []
    for posizione, (documento, voce) in enumerate(
        zip(documenti, documenti_in_json(documenti), strict=True), start=1
    ):
        frammenti.append(
            {
                "posizione": posizione,
                "impronta": impronta_testo(documento.page_content),
                "origini": list(origini[posizione - 1])
                if posizione <= len(origini)
                else [],
                **voce,
            }
        )
    return frammenti


def riga_della_domanda(
    esito: dict,
    *,
    id_risposta: str,
    id_sessione: str,
    creato_il: str,
    ente: str,
    provenienza: str,
    id_risposta_origine: str | None,
    proposti,
    tempo_totale: float | None,
    verifica: tuple,
    bandi_citati: list,
    scelti_senza_avviso: list | None,
    versioni: dict,
) -> dict:
    """La riga di una risposta, con tutti e soli i campi di CAMPI_DOMANDA.

    verifica: (livello, messaggio, esiti) come li mostra il pannello
    (esiti_del_pannello di app/app.py), così si salva il colore che si vede.
    """
    livello, messaggio, esiti_verifica = verifica
    riga = {
        "id_risposta": id_risposta,
        "id_sessione": id_sessione,
        "creato_il": creato_il,
        "ente": ente,
        "provenienza": provenienza,
        "id_risposta_origine": id_risposta_origine,
        "domanda": esito.get("domanda"),
        "risposta": esito.get("risposta"),
        "stop_reason": esito.get("stop_reason_risposta"),
        "decisione_router": esito.get("decisione"),
        "bandi_scelti": list(esito.get("bandi_scelti") or ()),
        "proposti": list(proposti or ()),
        "candidati": list(esito.get("candidati") or ()),
        "selezione_ignorata": esito.get("selezione_ignorata"),
        "filtro_bando": esito.get("filtro_bando"),
        "scelti_senza_avviso": scelti_senza_avviso,
        "frammenti": frammenti_della_risposta(
            esito.get("documenti") or [], esito.get("origini")
        ),
        "esiti_dati": esiti_dati_in_json(esito.get("esiti_dati")),
        "richiesta": {
            "profilo": esito.get("profilo"),
            "contesto": esito.get("contesto"),
            "dati": esito.get("dati"),
        },
        "bandi_citati": [asdict(v) for v in bandi_citati],
        "verifica_livello": livello,
        "verifica_messaggio": messaggio,
        "verifica_esiti": [asdict(e) for e in esiti_verifica],
        "tempo_totale": tempo_totale,
        "tempo_recupero": esito.get("tempo_recupero"),
        "uso": esito.get("uso"),
        "versioni": versioni,
        "errore": None,
    }
    return in_json(riga)


def riga_dell_errore(
    *,
    id_risposta: str,
    id_sessione: str,
    creato_il: str,
    ente: str,
    provenienza: str,
    domanda: str,
    errore: str,
    versioni: dict,
) -> dict:
    """La riga ridotta di una domanda finita in un errore del servizio (D6).

    Solo il tipo dell'errore, mai il suo testo, come nel registro dell'app.
    """
    riga = dict.fromkeys(CAMPI_DOMANDA)
    riga.update(
        id_risposta=id_risposta,
        id_sessione=id_sessione,
        creato_il=creato_il,
        ente=ente,
        provenienza=provenienza,
        domanda=domanda,
        errore=errore,
        versioni=versioni,
    )
    return in_json(riga)


def segnale(
    tipo: str,
    *,
    id_risposta: str | None,
    id_sessione: str,
    creato_il: str,
    ente: str | None,
    categoria: str | None = None,
    nota: str | None = None,
    id_bando: str | None = None,
    senza_avviso: bool | None = None,
    id_segnale: str | None = None,
) -> dict:
    """La riga di un gesto, con tutti e soli i campi di CAMPI_SEGNALE.

    La nota si tronca a NOTA_MASSIMA caratteri; vuota diventa None.
    """
    from src.config import NOTA_MASSIMA

    if tipo not in TIPI_SEGNALE:
        raise ValueError(f"tipo di segnale sconosciuto: {tipo!r}")
    if categoria is not None and categoria not in CATEGORIE:
        raise ValueError(f"categoria sconosciuta: {categoria!r}")
    nota = (nota or "").strip()[:NOTA_MASSIMA] or None
    return {
        "id_segnale": id_segnale or nuovo_id(),
        "id_risposta": id_risposta,
        "id_sessione": id_sessione,
        "creato_il": creato_il,
        "tipo": tipo,
        "categoria": categoria,
        "nota": nota,
        "id_bando": id_bando,
        "senza_avviso": senza_avviso,
        "ente": ente,
    }


def in_json(riga: dict) -> dict:
    """La riga passata da JSON e ritorno: solo tipi che Postgres riceve come jsonb.

    Le tuple diventano liste, le date testo; un valore che non si converte
    si scopre qui, prima della scrittura.
    """
    return json.loads(json.dumps(riga, ensure_ascii=False, default=str))


# --- la scrittura ---


class RegistroNonConfigurato(RuntimeError):
    """L'interruttore è acceso ma manca l'indirizzo del registro."""


class RegistroNullo:
    """Il registro senza indirizzo: ogni scrittura fallisce, e lo si vede nel registro dell'app."""

    def salva_domanda(self, riga: dict) -> None:
        raise RegistroNonConfigurato(f"{VARIABILE_INDIRIZZO} mancante")

    def salva_segnale(self, riga: dict) -> None:
        raise RegistroNonConfigurato(f"{VARIABILE_INDIRIZZO} mancante")


def sql_inserimento(tabella: str, campi: tuple):
    """L'INSERT nella tabella del registro, con i campi come parametri.

    Nessun RETURNING: rileggere vorrebbe il permesso di lettura, che
    l'utente dell'app non ha.
    """
    from psycopg import sql

    return sql.SQL("INSERT INTO {}.{} ({}) VALUES ({})").format(
        sql.Identifier(SCHEMA),
        sql.Identifier(tabella),
        sql.SQL(", ").join(sql.Identifier(c) for c in campi),
        sql.SQL(", ").join(sql.Placeholder() for _ in campi),
    )


def valori(riga: dict, campi: tuple) -> list:
    """I valori nell'ordine dei campi; dizionari ed elenchi come jsonb."""
    from psycopg.types.json import Jsonb

    if set(riga) != set(campi):
        raise ValueError("i campi della riga non sono quelli della tabella")
    return [
        Jsonb(riga[c]) if isinstance(riga[c], dict | list) else riga[c] for c in campi
    ]


def connetti_registro():
    """La connessione del registro, con l'utente di sola aggiunta.

    L'indirizzo non si stampa e non entra in nessun messaggio, come in
    connetti_postgres di src/motore.py: un errore diventa un
    OperationalError con il solo tipo.
    """
    import psycopg

    indirizzo = os.getenv(VARIABILE_INDIRIZZO)
    if not indirizzo:
        raise psycopg.OperationalError(f"{VARIABILE_INDIRIZZO} mancante")
    try:
        return psycopg.connect(indirizzo, connect_timeout=TEMPO_MASSIMO)
    except psycopg.Error as errore:
        raise psycopg.OperationalError(
            f"connessione al registro non riuscita: {type(errore).__name__}"
        ) from None


class RegistroPostgres:
    """Le due tabelle dello schema registro, in sola aggiunta.

    connetti: la funzione che apre la connessione (connetti_registro; nei
    test una connessione finta). Ogni scrittura apre e chiude la sua
    connessione, con un tempo massimo sulla transazione.
    """

    def __init__(self, connetti=None) -> None:
        self.connetti = connetti or connetti_registro

    def _inserisci(self, tabella: str, campi: tuple, riga: dict) -> None:
        conn = self.connetti()
        try:
            with conn.cursor() as cursore:
                cursore.execute(f"SET LOCAL statement_timeout = '{TEMPO_MASSIMO}s'")
                cursore.execute(sql_inserimento(tabella, campi), valori(riga, campi))
            conn.commit()
        finally:
            conn.close()

    def salva_domanda(self, riga: dict) -> None:
        self._inserisci(TABELLA_DOMANDE, CAMPI_DOMANDA, riga)

    def salva_segnale(self, riga: dict) -> None:
        self._inserisci(TABELLA_SEGNALI, CAMPI_SEGNALE, riga)


def registro_dell_app():
    """Il registro dell'app: Postgres se c'è l'indirizzo, altrimenti quello nullo."""
    if os.getenv(VARIABILE_INDIRIZZO):
        return RegistroPostgres()
    registro.warning(
        "SALVA_DOMANDE acceso senza %s: nessuna domanda verrà salvata",
        VARIABILE_INDIRIZZO,
    )
    return RegistroNullo()


def salva_senza_fermare(azione) -> bool:
    """Esegue l'azione di salvataggio; vero se riesce. Nessun errore esce di qui.

    La risposta all'utente non dipende dal salvataggio. Nel registro
    dell'app il tipo dell'errore e l'ora, non la domanda né il testo
    dell'errore (come per ERRORI_SERVIZIO in app/app.py).
    """
    try:
        azione()
    except Exception as errore:  # noqa: BLE001 - il salvataggio non ferma mai la pagina
        registro.error(
            "Salvataggio non riuscito: %s alle %s", type(errore).__name__, adesso()
        )
        return False
    return True
