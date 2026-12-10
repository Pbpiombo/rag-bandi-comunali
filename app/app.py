"""Interfaccia Streamlit per il sistema RAG territoriale."""

import logging
import os
import re
import sys
import time
from dataclasses import replace
from datetime import UTC, date, datetime
from pathlib import Path

# Streamlit esegue questo file direttamente, quindi la radice del progetto
# non e' nel percorso di ricerca dei moduli: ce la mettiamo a mano.
RADICE = Path(__file__).resolve().parents[1]
if str(RADICE) not in sys.path:
    sys.path.insert(0, str(RADICE))

import anthropic
import psycopg
import streamlit as st

from src import registro_domande as rd
from src.chains.rag import K_DEFAULT, costruisci_catena, impronta_istruzioni
from src.citazioni import accorcia_citazioni
from src.config import (
    ACCORCIA_CITAZIONI,
    AVVISO_PROTOTIPO,
    DIAGNOSI_ONLINE,
    ENTE_PREDEFINITO,
    MASSIMO_BANDI_SELEZIONATI,
    MODEL_NAME,
    MOTORE_SU_POSTGRES,
    NOTA_MASSIMA,
    ORDINE_C_LR,
    PROVA_ORDINI,
    SALVA_DOMANDE,
    SELEZIONE_BANDI,
)
from src.database import schema as schema_sqlite
from src.database.enti import elenco_enti
from src.database.interrogazioni_bandi import (
    data_di_oggi,
    sospensioni_attive,
    sospensioni_di,
)
from src.database.modelli import bandi_citati, collegamenti_bandi, con_etichette
from src.database.repertorio import stato_archivio
from src.database.schema import connetti
from src.normalizzazione import MESI, data, uniforma_trattini
from src.pgstore import RecuperoPostgres
from src.selezione_bandi import (
    Proposta,
    Selezione,
    aggiungi,
    differenze,
    piena,
    togli,
    togli_tutti,
)
from src.verification.controllo import contesto_di, dati_presenti, giudizio, verifica

LOG = logging.getLogger("app")

# Gli errori del servizio del modello e del database dei documenti: l'utente
# vede una riga sola, senza dettagli (demo del 24/11/2026, traceback di un
# errore di autenticazione). Elenco chiuso: ogni altro errore, compresi
# quelli di programmazione, continua a emergere.
ERRORI_SERVIZIO = (
    anthropic.AuthenticationError,
    anthropic.RateLimitError,
    anthropic.APIConnectionError,  # comprende APITimeoutError
    anthropic.InternalServerError,
    anthropic.OverloadedError,
    anthropic.ServiceUnavailableError,
    psycopg.OperationalError,  # connessione o tempo scaduto di Postgres
)
MESSAGGIO_SERVIZIO = (
    "Il servizio non è disponibile in questo momento. Riprova tra qualche minuto."
)

# I tipi dei dati come li legge l'utente; i nomi interni non cambiano
ETICHETTE_TIPI = {
    "quantita": "numero",
    "importo": "importo",
    "data": "data",
    "atto": "atto",
    "codice": "codice",
    "riferimento": "riferimento",
    "intervallo": "intervallo di date",
    "periodo": "periodo",
    "anno": "anno",
    "orario": "orario",
    "percentuale": "percentuale",
}

st.set_page_config(
    page_title="Assistente territoriale",
    page_icon="⛰",
    layout="wide",
)

SIMBOLI = {
    "verificato": "✓",
    "non_trovato": "✗",
    "non_citato": "?",
    "citazione_generica": "≈",
    "dalla_domanda": "ℹ",
}

# Il dato scritto dall'utente nella domanda: nota neutra, senza colore
NOTA_DOMANDA = (
    "Numeri scritti nella domanda: non si cercano nelle fonti e non contano "
    "nella verifica."
)
# Cosa promette il pannello, sempre sotto la verifica (25/11/2026)
PROMESSA_VERIFICA = (
    "Il controllo riguarda numeri, date, importi e atti: dice se compaiono "
    "nella fonte citata, non se la risposta è completa."
)

ESEMPI = [
    "Quali bandi sono aperti per il Comune?",
    "Quali bandi per il Comune scadono nei prossimi 30 giorni?",
    (
        "Chi può partecipare a Sport Missione Comune e qual è il mutuo massimo "
        "per un piccolo comune?"
    ),
    "Quali bandi aperti ci sono per le imprese turistiche?",
    "Ci sono contributi aperti per le aziende agricole e forestali?",
    "Qual è il costo massimo giornaliero per un incarico professionale?",
    "Quanti abitanti ha il Comune e come è cambiata la popolazione dal 2019?",
]

# Una risposta fermata da max_tokens (correzione D1)
AVVISO_INTERROTTA = (
    "La risposta si è interrotta perché troppo lunga: è incompleta e può "
    "mancare l'ultima parte. Rifaccia la domanda in modo più circoscritto "
    "(per esempio un solo tipo di bando)."
)
RIGA_INTERROTTA = "[risposta interrotta]"

# La sezione dei bandi tenuti fuori dagli elenchi: non valutati, non
# "pertinenti" (correzione C3)
TITOLO_DA_APPROFONDIRE = "Bandi che non ho potuto valutare"
DIDASCALIA_DA_APPROFONDIRE = (
    "Sulla pagina manca un dato essenziale, indicato per ciascuno."
)

# Bottoni degli esempi per riga: con 7 domande una riga sola e' troppo stretta
ESEMPI_PER_RIGA = 4

# Riga fissa dell'app di prova, sotto il titolo (AVVISO_PROTOTIPO; piano
# della fermata 5, sezione 3). La scrive l'app: non arriva al modello
AVVISO_PROTOTIPO_TESTO = (
    "Prototipo in prova: le risposte possono contenere errori. Prima di "
    "usare un dato, verificalo sulla pagina ufficiale del bando."
)


USA_POSTGRES = os.getenv("USA_POSTGRES", "1") == "1"


def recupero_e_riordino() -> tuple:
    """(recupero, riordino) per la catena, secondo Postgres e l'ordine c-LR.

    - Postgres acceso: RecuperoPostgres, senza riordino. Fino alla fermata 5
      del 19e l'interruttore ORDINE_C_LR qui non ha effetto (l'archivio
      Postgres del motore non c'è ancora): sulla demo, che usa Postgres,
      l'app resta quella di prima anche a interruttore acceso.
    - Postgres acceso, ORDINE_C_LR e MOTORE_SU_POSTGRES accesi (solo l'app di
      prova della fermata 5): motore in memoria sulla tabella TABELLA_MOTORE
      (ArchivioPostgres) e riordino. Senza MOTORE_SU_POSTGRES, come sopra.
    - Postgres spento, interruttore acceso: motore in memoria su Chroma, con
      il file dei contesti, e riordino (carica_motore).
    - Postgres spento, interruttore spento: (None, None), e la catena si
      costruisce il suo RecuperoIbrido come prima; niente del motore si
      carica.
    """
    if USA_POSTGRES:
        if ORDINE_C_LR and MOTORE_SU_POSTGRES:
            from src.motore import ArchivioPostgres, carica_motore

            return carica_motore(archivio=ArchivioPostgres())
        return RecuperoPostgres(), None
    if ORDINE_C_LR:
        from src.motore import carica_motore

        return carica_motore()
    return None, None


@st.cache_resource(show_spinner="Caricamento del recupero documentale...")
def carica_recupero():
    """Un solo recupero, condiviso da tutti gli enti: i documenti sono gli stessi.

    In cache: con l'ordine c-LR i due modelli si caricano una volta sola.
    """
    return recupero_e_riordino()


def avviso_ordine() -> str:
    """La riga che l'app registra all'avvio sull'ordine dei frammenti."""
    if not ORDINE_C_LR:
        return "ordine c-LR spento: recupero di prima"
    if USA_POSTGRES and MOTORE_SU_POSTGRES:
        return "ordine c-LR acceso: motore in memoria su Postgres e riordino"
    if USA_POSTGRES:
        return (
            "ordine c-LR acceso ma senza effetto: con Postgres resta il recupero "
            "di prima fino alla fermata 5 del 19e"
        )
    return "ordine c-LR acceso: motore in memoria su Chroma e riordino"


@st.cache_resource(show_spinner=False)
def registra_avvio() -> None:
    """Una volta per processo: l'avviso sull'ordine dei frammenti nel registro."""
    if ORDINE_C_LR and USA_POSTGRES and not MOTORE_SU_POSTGRES:
        LOG.warning(avviso_ordine())
    else:
        LOG.info(avviso_ordine())


@st.cache_resource(show_spinner="Costruzione della catena per l'ente...")
def carica_catena(codice_ente: str):
    """Una catena per ente, costruita una volta sola."""
    recupero, riordino = carica_recupero()
    return costruisci_catena(codice_ente, recupero=recupero, riordino=riordino)


# Un'etichetta di bando in un testo del pannello: "D1.2", anche dentro
# "presente invece in ['D1.2']" o "nel bando [D1.1]"
ETICHETTA_BANDO = re.compile(r"(?<![\w.])D\d+\.\d+(?!\d)")


def con_collegamenti(testo: str, collegamenti: dict) -> str:
    """Il testo con le etichette dei bandi come collegamenti alla loro pagina.

    L'url viene dal database (collegamenti_bandi); un'etichetta senza bando,
    come D2 o un frammento, resta testo. Streamlit apre i collegamenti
    verso altri siti in una nuova scheda.
    """

    def collega(m: re.Match) -> str:
        voce = collegamenti.get(m.group(0))
        return f"[{m.group(0)}](<{voce.url}>)" if voce else m.group(0)

    return ETICHETTA_BANDO.sub(collega, testo)


AVVISO_ROUTER = (
    "Non sono riuscito a scegliere le interrogazioni sui dati: "
    "la risposta si basa solo sui documenti."
)


def avviso_router(decisione: dict) -> str | None:
    """La riga per l'utente quando il router non ha dato una decisione.

    Sempre la stessa riga neutra: il testo grezzo del router, l'errore e lo
    stop_reason restano nella decisione per la diagnosi, non si mostrano.
    """
    return AVVISO_ROUTER if "errore" in decisione else None


def esiti_del_pannello(esito: dict) -> tuple[list, dict, str, str]:
    """Gli esiti, le ripetizioni, il livello e il messaggio del pannello di verifica.

    Le righe erano in mostra_verifica e sono spostate qui senza cambiarle
    (passo 20): il salvataggio delle domande usa lo stesso calcolo, così si
    salva il colore che l'utente vede.
    """
    esiti = verifica(
        esito["risposta"],
        esito["documenti"],
        esito.get("esiti_dati"),
        domanda=esito.get("domanda"),
    )
    # Le due date di un intervallo rosso restano solo nella sua riga rossa:
    # tra i dati presenti sembrerebbero confermate (25/11/2026). Si tolgono
    # prima di raggruppare, cosi' la stessa data scritta altrove resta, e il
    # livello non cambia: con un intervallo rosso e' rosso comunque
    nascoste = date_degli_intervalli_rossi(esito["risposta"], esiti)
    esiti = [e for e in esiti if id(e) not in nascoste]
    # Una riga e un conteggio per ogni dato con le sue fonti, anche se la
    # risposta lo cita piu' volte: solo la visualizzazione, il verificatore
    # e i file della prova restano come sono
    gruppi = raggruppa_esiti(esiti)
    volte = {id(e): n for e, n in gruppi}
    esiti = [e for e, _ in gruppi]

    livello, messaggio = giudizio(esiti)
    messaggio = singolare_o_plurale(messaggio)
    return esiti, volte, livello, messaggio


def mostra_verifica(esito: dict) -> None:
    """Il pannello di verifica dei dati citati."""
    esiti, volte, livello, messaggio = esiti_del_pannello(esito)
    collegamenti = collegamenti_bandi(esito.get("esiti_dati"))
    della_domanda = [e for e in esiti if e.stato == "dalla_domanda"]
    if livello == "nessuno":
        st.caption(messaggio)
        mostra_dati_della_domanda(della_domanda, collegamenti, volte)
        st.caption(PROMESSA_VERIFICA)
        return

    # Il verde solo se tutto cio' che si poteva verificare e' verificato
    {"rosso": st.error, "arancione": st.warning, "verde": st.success}[livello](
        messaggio
    )

    da_mostrare = [
        e for e in esiti if not (e.tipo == "anno" and e.stato == "verificato")
    ]

    problematici = [
        e for e in da_mostrare if e.stato not in ("verificato", "dalla_domanda")
    ]
    verificati = [e for e in da_mostrare if e.stato == "verificato"]

    for e in problematici:
        st.markdown(riga_esito(e, collegamenti, volte[id(e)]))
        # Per una citazione generica il dettaglio indica il bando giusto
        if e.dettaglio:
            spiegazione = spiega_dettaglio(e, esito.get("documenti") or [])
            st.caption(f"    {con_collegamenti(spiegazione, collegamenti)}")

    mostra_dati_della_domanda(della_domanda, collegamenti, volte)

    if verificati:
        with st.expander(dati_presenti(len(verificati)), expanded=False):
            for e in verificati:
                st.markdown(riga_esito(e, collegamenti, volte[id(e)]))

    st.caption(PROMESSA_VERIFICA)


def singolare_o_plurale(messaggio: str) -> str:
    """Il messaggio del verificatore senza le forme "dato/i" e "citato/i".

    "1 dato/i senza fonte" -> "1 dato senza fonte", "3 dato/i" -> "3 dati".
    Il verificatore e i suoi test restano come sono: cambia solo il testo
    mostrato.
    """

    def accorda(m: re.Match) -> str:
        n, parola = m.group(1), m.group(2)
        return f"{n} {parola}o" if n == "1" else f"{n} {parola}i"

    return re.sub(r"\b(\d+) (dat|citat)o/i\b", accorda, messaggio)


def date_degli_intervalli_rossi(risposta: str, esiti: list) -> set[int]:
    """Gli id delle date presenti che stanno dentro un intervallo rosso.

    Gli esiti non portano la posizione: la si ritrova nella risposta, come
    la legge il verificatore (trattini uniformati), dove valore e contesto
    coincidono con quelli dell'esito. Una stessa data scritta altrove nella
    risposta resta tra i dati presenti.
    """
    testo = uniforma_trattini(risposta)
    tratti = []
    for e in esiti:
        if e.tipo == "intervallo" and e.stato == "non_trovato":
            schema = r"\s+".join(re.escape(p) for p in e.valore.split())
            tratti += [(m.start(), m.end()) for m in re.finditer(schema, testo)]
    if not tratti:
        return set()
    nascoste = set()
    for e in esiti:
        if e.tipo != "data" or e.stato != "verificato" or not data(e.valore):
            continue
        for m in re.finditer(re.escape(e.valore), testo):
            p = m.start()
            if contesto_di(testo, p) == e.contesto and any(
                i <= p < f for i, f in tratti
            ):
                nascoste.add(id(e))
    return nascoste


def mostra_dati_della_domanda(esiti: list, collegamenti: dict, volte: dict) -> None:
    """I numeri scritti dall'utente nella domanda: una nota, senza colore."""
    if not esiti:
        return
    st.caption(NOTA_DOMANDA)
    for e in esiti:
        st.markdown(riga_esito(e, collegamenti, volte[id(e)]))


def raggruppa_esiti(esiti: list) -> list[tuple]:
    """Gli esiti uniti per (stato, valore normalizzato, fonti), con le occorrenze.

    Una risposta che cita lo stesso decreto quattro volte con la stessa
    fonte da' quattro esiti uguali: nel pannello diventano una riga "×4", e
    il conteggio del messaggio li conta una volta (voce "Pannello" della
    roadmap). Lo stesso valore con fonti diverse resta in righe diverse; lo
    stato fa parte della chiave, cosi' un verificato e un non trovato non si
    fondono. Si tiene il primo esito di ogni gruppo, nell'ordine della
    risposta.
    """
    gruppi: dict[tuple, list] = {}
    for e in esiti:
        chiave = (
            e.stato,
            " ".join(e.valore.split()).lower(),
            tuple(sorted(set(e.frammenti))),
        )
        gruppi.setdefault(chiave, [e, 0])[1] += 1
    return [(e, n) for e, n in gruppi.values()]


def riga_esito(e, collegamenti: dict, volte: int = 1) -> str:
    """La riga Markdown di un dato nel pannello di verifica.

    Valore, tipo, contesto e fonti, con le etichette dei bandi come
    collegamenti; in rosso un dato non trovato, in arancione gli altri
    problemi, senza colore un dato verificato. Il contesto e' un ritaglio
    della risposta e puo' tagliare una citazione a meta' ("], decreto)"):
    le sue parentesi quadre si proteggono, altrimenti chiuderebbero il
    colore in anticipo. Le etichette dei bandi nelle fonti no: sono i
    collegamenti.
    """
    riga = f"{SIMBOLI[e.stato]}  **{e.valore}**  ({ETICHETTE_TIPI.get(e.tipo, e.tipo)})"
    if e.contesto:
        riga += f"  ·  _{testo_per_collegamento(e.contesto)}_"
    if e.frammenti:
        riga += f" → fonti {con_collegamenti(', '.join(e.frammenti), collegamenti)}"
    if volte > 1:
        riga += f"  ×{volte}"
    if e.stato in ("verificato", "dalla_domanda"):
        return riga
    colore = "red" if e.stato == "non_trovato" else "orange"
    return f":{colore}[{riga}]"


def _documento_di(etichetta: str, documenti: list) -> str | None:
    """Il documento da cui viene un frammento: il file, o l'atto."""
    if not etichetta.isdigit() or not 0 < int(etichetta) <= len(documenti):
        return None
    meta = documenti[int(etichetta) - 1].metadata
    return meta.get("fonte") or meta.get("riferimento_atto") or None


def spiega_dettaglio(e, documenti: list) -> str:
    """La frase per l'utente sotto un dato non trovato o con un problema.

    Il dettaglio del verificatore resta com'e' (lo usano i file della
    prova); qui si dice dove sta il dato: in nessuna fonte, nella riga di
    un altro bando, in un altro documento, in un altro punto dello stesso
    documento, in un altro blocco di dati. Resta comunque rosso: la
    risposta lo attribuisce alla fonte sbagliata.
    """
    dettaglio = e.dettaglio
    if dettaglio == "non presente in nessuna fonte recuperata":
        return "Non trovato in nessuna fonte recuperata."
    altrove = re.fullmatch(r"presente invece in \[(.*)\]", dettaglio)
    if not altrove:
        return dettaglio[:1].upper() + dettaglio[1:].rstrip(".") + "."

    etichette = re.findall(r"'([^']+)'", altrove.group(1))
    bandi = [x for x in etichette if ETICHETTA_BANDO.fullmatch(x)]
    blocchi = [x for x in etichette if re.fullmatch(r"D\d+", x)]
    frammenti = [x for x in etichette if x.isdigit()]
    citati = {_documento_di(x, documenti) for x in e.frammenti} - {None}
    stesso = [x for x in frammenti if _documento_di(x, documenti) in citati]
    altri = [x for x in frammenti if x not in stesso]

    def elenco(xs: list[str], parentesi: bool = False) -> str:
        return ", ".join(f"[{x}]" if parentesi else x for x in xs)

    if stesso and not (bandi or blocchi or altri):
        return (
            "Non trovato nel punto citato: è in un altro punto dello stesso "
            f"documento, {elenco(stesso, True)}."
        )
    parti = []
    if bandi:
        parti.append(f"è invece nella riga di un altro bando, {elenco(bandi)}")
    if blocchi:
        parti.append(f"è invece in un altro blocco di dati, {elenco(blocchi)}")
    if altri:
        parti.append(f"è invece in un altro documento, {elenco(altri, True)}")
    if stesso:
        parti.append(
            f"è in un altro punto dello stesso documento, {elenco(stesso, True)}"
        )
    return "Non trovato nella fonte citata: " + "; ".join(parti) + "."


def testo_per_collegamento(testo: str) -> str:
    """Il testo con le parentesi quadre protette, per un collegamento Markdown."""
    return testo.replace("[", r"\[").replace("]", r"\]")


def mostra_bandi_citati(esito: dict, tasto_del_bando=None) -> None:
    """I bandi citati nella risposta con [Dn.k], scritti dall'app.

    Titolo e indirizzo vengono dal database, non dal modello. I
    collegamenti verso altri siti Streamlit li apre in una nuova scheda.
    tasto_del_bando: solo a SELEZIONE_BANDI acceso (tappa 7, fetta B), la
    funzione che disegna sotto ogni bando con un id il suo tasto della
    selezione; senza, l'elenco è quello di prima.
    """
    citati = bandi_citati(esito["risposta"], esito.get("esiti_dati"))
    if not citati:
        return

    # Lo stato "sospeso" dal database, alla data di oggi: compare anche se
    # la risposta non nomina la sospensione (25/11/2026)
    oggi = data_di_oggi().isoformat()
    conn = connetti()
    try:
        stati = {voce.url: stato_sospensione(conn, voce.url, oggi) for voce in citati}
    finally:
        conn.close()

    st.markdown("#### Bandi citati")
    if tasto_del_bando is not None and any(voce.id_bando for voce in citati):
        st.caption(RIGA_PUOI_SELEZIONARE)
    for voce in citati:
        titolo = testo_per_collegamento(voce.titolo or voce.url)
        stato = f" · {stati[voce.url]}" if stati[voce.url] else ""
        st.markdown(f"- [{titolo}](<{voce.url}>){stato}")
        if tasto_del_bando is not None and voce.id_bando:
            tasto_del_bando(voce.id_bando)


def dal_in_italiano(iso: str) -> str:
    """'dall'8 luglio 2026', 'dal 1° luglio 2026', 'dal 15 luglio 2026'."""
    giorno = date.fromisoformat(iso)
    numero = "1°" if giorno.day == 1 else str(giorno.day)
    preposizione = "dall'" if giorno.day in (8, 11) else "dal "
    return f"{preposizione}{numero} {MESI[giorno.month - 1]} {giorno.year}"


def stato_sospensione(conn, url: str, oggi: str) -> str | None:
    """ "sospeso dal …" o "sospeso in parte dal …" per un bando sospeso oggi.

    Il bando si trova per url, l'indirizzo della sua pagina; le sospensioni
    in corso sono quelle di sospensioni_attive (dal giorno sospeso_dal al
    giorno prima della riapertura). Con una sospensione totale in corso il
    bando e' sospeso; altrimenti in parte. La data e' la prima sospensione
    in corso di quel genere. None per un bando non sospeso o non in archivio.
    """
    riga = conn.execute("SELECT id FROM bandi WHERE url = ?", (url,)).fetchone()
    if riga is None:
        return None
    attive = sospensioni_attive(sospensioni_di(conn, riga["id"]), oggi)
    if not attive:
        return None
    totali = [s["sospeso_dal"] for s in attive if s["ambito"] == "tutto"]
    if totali:
        return f"sospeso {dal_in_italiano(min(totali))}"
    return f"sospeso in parte {dal_in_italiano(min(s['sospeso_dal'] for s in attive))}"


def mostra_risposta(esito: dict) -> None:
    """La risposta del modello; se si e' fermata per max_tokens, lo dice.

    Una risposta troncata non deve sembrare completa: avviso sopra e riga
    in fondo, che resta anche se il testo si copia (correzione D1,
    docs/piano-correzioni-lotto1.md). Il testo salvato e verificato resta
    quello del modello: la riga la aggiunge solo l'app. Le citazioni
    ripetute si accorciano solo qui (src/citazioni.py): verificatore e
    bandi citati ricevono esito["risposta"] intero.
    """
    risposta = esito["risposta"]
    risposta = accorcia_citazioni(risposta) if ACCORCIA_CITAZIONI else risposta
    if esito.get("stop_reason_risposta") == "max_tokens":
        st.warning(AVVISO_INTERROTTA)
        risposta = f"{risposta.rstrip()}\n\n{RIGA_INTERROTTA}"
    st.markdown(risposta)


def mostra_da_approfondire(esito: dict) -> None:
    """I bandi con un dato essenziale mancante o incerto, scritti dall'app.

    Vengono dalle interrogazioni del turno, non dal modello: non sono nella
    risposta e il verificatore non li controlla. Un bando compare una volta.
    Non sono stati valutati, quindi il titolo non li dice pertinenti
    (correzione C3, docs/piano-correzioni-lotto1.md).
    """
    voci = {}
    for _, risultato in esito.get("esiti_dati") or []:
        for voce in risultato.da_approfondire:
            voci.setdefault(voce.url, voce)
    if not voci:
        return

    st.markdown(f"#### {TITOLO_DA_APPROFONDIRE}")
    st.caption(DIDASCALIA_DA_APPROFONDIRE)
    for voce in voci.values():
        contatti = voce.contatti or "vedi la pagina"
        st.markdown(f"- [{voce.titolo}]({voce.url}): {voce.problema} · {contatti}")


def gruppi_separati(testo: str) -> str:
    """Il testo di un blocco di dati, con le righe fuori elenco come paragrafi.

    Le intestazioni dei gruppi ("A sportello, finché ci sono risorse:") e
    le avvertenze seguono una voce "- …" senza riga vuota: in markdown sono
    la continuazione di quella voce, e nell'app finivano in coda al bando
    precedente (correzione C4, docs/piano-correzioni-lotto1.md). Una riga
    vuota prima e dopo ne fa un paragrafo. Solo per l'app: il testo dato
    al modello e al verificatore non cambia.
    """
    righe = []
    for numero, riga in enumerate(testo.split("\n")):
        if numero and riga.strip() and not riga.startswith("- "):
            righe += ["", riga, ""]
        else:
            righe.append(riga)
    return "\n".join(righe)


# I caratteri che il markdown di Streamlit interpreta: "1. " a inizio testo
# apre un elenco numerato, due "$" una formula
CARATTERI_MARKDOWN = re.compile(r"([\\`*_{}\[\]()#+\-.!|<>$~])")


def testo_letterale(testo: str) -> str:
    """Il testo con una barra rovesciata davanti ai caratteri del markdown.

    Per il testo dei frammenti, che viene dai documenti e va mostrato come
    e': un frammento che comincia con il numero di un paragrafo ("1.
    Premessa") diventava un elenco numerato (osservazioni dall'app online
    del 15 novembre 2026, docs/piano-correzioni-lotto1.md). Il markdown
    resta per quello che scrive il programma.
    """
    return CARATTERI_MARKDOWN.sub(r"\\\1", testo)


def mostra_fonti(esito: dict) -> None:
    """I frammenti documentali e i dati numerici usati."""
    dati = esito.get("esiti_dati") or []
    documenti = esito["documenti"]
    origini = esito.get("origini") or []

    if dati:
        st.markdown("##### Dati numerici certificati")
        for numero, (nome, risultato) in enumerate(dati, start=1):
            with st.expander(f"[D{numero}]  {nome}", expanded=False):
                # Le righe dei bandi con le etichette [Dn.k] citate nella risposta
                st.write(gruppi_separati(con_etichette(risultato.testo, numero)))
                for f in risultato.fonti:
                    st.caption(f"fonte: {f}")

    if documenti:
        st.markdown("##### Frammenti documentali")
        for numero, doc in enumerate(documenti, start=1):
            meta = doc.metadata
            intestazione = (
                f"[{numero}]  {meta.get('ente')} · "
                f"{meta.get('tipo_documento')} · pag. {meta.get('page')}"
            )

            with st.expander(intestazione, expanded=False):
                if numero <= len(origini):
                    st.caption(f"recuperato da: {', '.join(origini[numero - 1])}")
                st.caption(
                    f"atto: {meta.get('riferimento_atto') or meta.get('titolo')}"
                )
                st.write(testo_letterale(" ".join(doc.page_content.split())))


@st.cache_resource(show_spinner=False)
def stato_del_processo() -> dict:
    """Ora di avvio del processo e domande dall'avvio (DIAGNOSI_ONLINE).

    In cache_resource: un riavvio dell'app li azzera, ed è così che la riga
    di diagnosi mostra un riavvio (misura 4 della fermata 5).
    """
    return {"avvio": datetime.now(UTC), "domande": 0}


def memoria_massima() -> str:
    """La memoria massima del processo (VmHWM di Linux); altrove non disponibile."""
    try:
        for riga in Path("/proc/self/status").read_text().splitlines():
            if riga.startswith("VmHWM:"):
                return riga.split(":", 1)[1].strip()
    except OSError:
        pass
    return "non disponibile"


def riga_diagnosi(stato: dict, tempo_recupero: float | None) -> str:
    """La riga di diagnosi: avvio, domande dall'avvio, tempo del recupero, memoria."""
    tempo = "-" if tempo_recupero is None else f"{tempo_recupero:.2f} s"
    return (
        f"diagnosi · avvio {stato['avvio'].isoformat(timespec='seconds')} · "
        f"domande dall'avvio {stato['domande']} · recupero {tempo} · "
        f"memoria massima {memoria_massima()}"
    )


def impronte_del_file(contenuto: bytes):
    """Le impronte degli ordini per il file caricato (PROVA_ORDINI).

    Il file si legge in memoria e non si salva; FileNonAmmesso se supera i
    limiti o se l'app non ha il motore con il riordino.
    """
    from src.impronte_ordini import FileNonAmmesso, impronte, leggi_domande

    domande = leggi_domande(contenuto)
    motore, riordino = carica_recupero()
    if riordino is None:
        raise FileNonAmmesso("l'app non ha il motore con il riordino")
    return impronte(motore, riordino, domande)


def sezione_impronte() -> None:
    """La sezione delle impronte degli ordini, per la misura 2 della fermata 5.

    Riceve un file di domande caricato a mano, non lo salva, e mostra solo
    le impronte dei primi 10 frammenti di ogni domanda e quella
    complessiva: nessun testo di domande né di frammenti.
    """
    from src.impronte_ordini import LIMITE_BYTE, FileNonAmmesso

    with st.expander("Diagnosi: impronte degli ordini", expanded=False):
        caricato = st.file_uploader(
            "File delle domande (una riga JSON per domanda)",
            type=["jsonl"],
            key="file_impronte",
            # in megabyte, come server.maxUploadSize di .streamlit/config.toml;
            # il limite fine resta LIMITE_BYTE di src/impronte_ordini.py
            max_upload_size=1,
        )
        if caricato is None or not st.button("Calcola le impronte"):
            return
        if caricato.size > LIMITE_BYTE:
            st.error(f"File rifiutato: oltre il limite di {LIMITE_BYTE} byte.")
            return
        try:
            esito = impronte_del_file(caricato.getvalue())
        except FileNonAmmesso as errore:
            st.error(f"File rifiutato: {errore}.")
            return
        st.code("\n".join(esito.testo()), language=None)


def riga_versione() -> str:
    """Il modello e l'impronta delle istruzioni con cui gira l'app.

    Dopo un push che tocca src/ l'app online va riavviata: i moduli di
    src/ restano quelli caricati all'avvio, e la catena e' in cache.
    L'impronta della barra laterale, confrontata con quella locale, dice
    se il riavvio e' avvenuto (README, "App online").
    """
    return f"Modello: {MODEL_NAME} · istruzioni {impronta_istruzioni()}"


# --- Tappa 7, fetta A: la scelta tra candidati (docs/piano-tappa-7.md) ---
# Solo a SELEZIONE_BANDI acceso. Lo stato sta nella sessione del browser,
# mai nella catena, che è condivisa tra gli utenti (sezione 2 del piano)

DOMANDA_RIQUADRO = "La domanda può riferirsi a più bandi. Vuoi la risposta su uno solo?"
TASTO_BANDO = "Risposta solo su questo bando"
NESSUNO_DI_QUESTI = "Nessuno di questi"
RIGA_BANDO_SCELTO = "Risposta sul bando: {titolo}"
RIGA_SELEZIONE_IGNORATA = (
    "La domanda nomina per nome un altro bando: la risposta è su quel bando, "
    "non su quello scelto."
)
# Tappa 7, fetta B: la selezione da un elenco (righe del piano, sezione 1)
TITOLO_SELEZIONATI = "Bandi selezionati ({n} di {massimo})"
RIGA_PROSSIME_DOMANDE = "Le prossime domande valgono per questi bandi"
TASTO_TOGLI = "Togli"
TASTO_TOGLI_TUTTI = "Togli tutti"
TASTO_SELEZIONA = "Seleziona"
TASTO_SELEZIONATO = "Selezionato · Togli"
# Il numero viene da MASSIMO_BANDI_SELEZIONATI (giro 4)
RIGA_TETTO = (
    f"Al massimo {MASSIMO_BANDI_SELEZIONATI} bandi: togline uno per aggiungerne "
    "un altro"
)
RIGA_PUOI_SELEZIONARE = (
    f"Puoi selezionare fino a {MASSIMO_BANDI_SELEZIONATI} bandi: le domande "
    "successive varranno solo per quelli."
)
# Al cambio di ente la selezione resta (decisione del giro 4, sostituisce D4)
RIGA_CAMBIO_ENTE = (
    "Hai cambiato ente: i bandi selezionati restano. Le prossime risposte "
    "valgono per {nome}."
)
# Sotto la casella della domanda: il riquadro sta nella barra laterale (giro 4)
RIGA_SOTTO_LA_DOMANDA = "Le prossime domande valgono per {n} bandi selezionati"
RIGA_SOTTO_LA_DOMANDA_UNO = "Le prossime domande valgono per 1 bando selezionato"
RIGA_BANDI_SELEZIONATI = "Risposta sui bandi selezionati: {titoli}"
RIGA_ALTRO_BANDO = (
    "Questa domanda nomina un altro bando: la risposta è su quello. "
    "I selezionati restano"
)
# Con dei bandi scelti e nessun filtro dei frammenti (D7, o nessun motore):
# decisione 18 del 09/12/2026
RIGA_NON_RISTRETTI = (
    "Di almeno uno dei bandi scelti non abbiamo in archivio il testo "
    "dell'avviso: la risposta usa i dati della scheda del bando e può citare "
    "documenti di altri bandi."
)
# A interruttore acceso "Dati numerici" è un riquadro richiudibile (giro 4)
TITOLO_DATI_NUMERICI = "Dati numerici"
# Le chiavi dello stato di sessione
CHIAVE_ESITO = "ultimo_esito"
CHIAVE_SELEZIONE = "selezione_bandi"
CHIAVE_DA_CHIEDERE = "bando_da_chiedere"
# Da dove viene l'ultimo esito: la riga in testa alla risposta dipende da
# questo (fetta A, fetta B, nessuna selezione)
CHIAVE_PROVENIENZA = "provenienza_esito"
DA_DOMANDA = "domanda"
DA_SELEZIONATI = "selezionati"
DA_RIQUADRO = "riquadro"

# --- Passo 20: domande salvate e giudizio sulla risposta ---
# (docs/piano-passo-20.md). Solo con SALVA_DOMANDE e SELEZIONE_BANDI accesi
# (decisione D1): sul percorso a selezione spenta la risposta non resta in
# sessione, e un clic su un tasto la farebbe sparire. Spento, nessuna riga,
# nessun tasto, nessuna chiave nuova nello stato, nessun registro.

# Sotto la casella della domanda, sempre visibile (decisione D4 del 10/12/2026)
RIGA_SALVATAGGIO = (
    "Le domande e le risposte vengono salvate per migliorare l'assistente. "
    "Non salviamo chi sei. Non scrivere nomi o dati personali."
)
# Sotto la risposta (decisione D3 del 10/12/2026): sempre visibili solo la
# domanda con Sì e No e il collegamento; categorie e nota dopo un No o dopo
# "Segnala un errore"
DOMANDA_HA_RISPOSTO = "Ha risposto alla tua domanda?"
TASTO_SI = "Sì"
TASTO_NO = "No"
TASTO_SEGNALA = "Segnala un errore"
ETICHETTA_CATEGORIA = "Che cosa non va? (facoltativo)"
ETICHETTA_NOTA = "Nota"
SEGNAPOSTO_NOTA = "Facoltativa. Non scrivere nomi o dati personali."
TASTO_INVIA = "Invia"
GRAZIE_GIUDIZIO = "Grazie: giudizio registrato."
GRAZIE_SEGNALAZIONE = "Grazie: segnalazione registrata."
ERRORE_GIUDIZIO = "Non è stato possibile registrare il giudizio. Riprova più tardi."
ERRORE_SEGNALAZIONE = (
    "Non è stato possibile registrare la segnalazione. Riprova più tardi."
)
# Le chiavi dello stato di sessione del passo 20
CHIAVE_SESSIONE = "id_sessione"
CHIAVE_ID_RISPOSTA = "id_risposta"
CHIAVE_DA_SALVARE = "domanda_da_salvare"
CHIAVE_GIUDIZI = "giudizi"


def salvataggio_acceso() -> bool:
    """Il passo 20 vale solo con i due interruttori accesi (D1)."""
    return SALVA_DOMANDE and SELEZIONE_BANDI


@st.cache_resource(show_spinner=False)
def carica_registro():
    """Il registro delle domande, uno per processo (src/registro_domande.py)."""
    return rd.registro_dell_app()


@st.cache_resource(show_spinner=False)
def versioni_all_avvio() -> dict:
    """Commit e impronte di archivio e SQLite, calcolati una volta per processo."""
    recupero, _ = carica_recupero()
    frammenti = getattr(recupero, "frammenti", None)
    return {
        "commit": rd.commit_del_codice(RADICE),
        "impronta_archivio": (
            rd.impronta_archivio(frammenti.ids, frammenti.testi)
            if frammenti is not None
            else None
        ),
        "impronta_sqlite": rd.impronta_file(schema_sqlite.SQLITE_PATH),
    }


def versioni_dell_app() -> dict:
    """Con che cosa nasce una risposta: istruzioni, modello, codice, archivi, interruttori."""
    return {
        "impronta_istruzioni": impronta_istruzioni(),
        "modello": MODEL_NAME,
        "k": K_DEFAULT,
        "usa_postgres": USA_POSTGRES,
        "data_riferimento": data_di_oggi().isoformat(),
        **versioni_all_avvio(),
        **rd.configurazione(),
    }


def bandi_con_avvisi_del_motore():
    """I bandi con frammenti di avviso nel motore; None senza motore."""
    recupero, _ = carica_recupero()
    return getattr(recupero, "bandi_con_avvisi", None)


def id_sessione(stato) -> str:
    """L'identificativo casuale della visita: nasce al primo bisogno e resta in sessione."""
    if CHIAVE_SESSIONE not in stato:
        stato[CHIAVE_SESSIONE] = rd.nuovo_id()
    return stato[CHIAVE_SESSIONE]


def ente_corrente(stato) -> str | None:
    """L'ente della risposta a video, o quello della selezione."""
    salvato = stato.get(CHIAVE_ESITO)
    if salvato is not None:
        return salvato[0]
    selezione = stato.get(CHIAVE_SELEZIONE)
    return selezione.ente if selezione is not None else None


def registra_segnale(
    tipo: str,
    *,
    id_risposta: str | None = None,
    id_bando: str | None = None,
    categoria: str | None = None,
    nota: str | None = None,
) -> bool:
    """Scrive un gesto dell'utente nel registro; vero se riesce.

    Spento, non fa niente. Senza id_risposta vale l'ultima risposta a video.
    """
    if not salvataggio_acceso():
        return False
    stato = st.session_state
    avviso = (
        rd.senza_avviso(id_bando, bandi_con_avvisi_del_motore())
        if id_bando and tipo in rd.TIPI_CON_AVVISO
        else None
    )
    riga = rd.segnale(
        tipo,
        id_risposta=id_risposta or stato.get(CHIAVE_ID_RISPOSTA),
        id_sessione=id_sessione(stato),
        creato_il=rd.adesso(),
        ente=ente_corrente(stato),
        categoria=categoria,
        nota=nota,
        id_bando=id_bando,
        senza_avviso=avviso,
    )
    return rd.salva_senza_fermare(lambda: carica_registro().salva_segnale(riga))


def prepara_il_salvataggio(codice_ente: str, entrata, secondi: float) -> None:
    """Dopo una risposta: l'identificativo e i dati della riga da scrivere.

    La riga si scrive dopo il disegno della risposta (salva_la_domanda), una
    volta sola: qui si tengono solo i dati che il disegno non conosce.
    """
    stato = st.session_state
    provenienza = rd.provenienza_dell_entrata(entrata)
    origine = stato.get(CHIAVE_ID_RISPOSTA) if provenienza == DA_RIQUADRO else None
    id_risposta = rd.nuovo_id()
    stato[CHIAVE_ID_RISPOSTA] = id_risposta
    stato[CHIAVE_DA_SALVARE] = {
        "id_risposta": id_risposta,
        "creato_il": rd.adesso(),
        "ente": codice_ente,
        "provenienza": provenienza,
        "id_risposta_origine": origine,
        "proposti": tuple(entrata.get("proposti") or ())
        if isinstance(entrata, dict)
        else (),
        "tempo_totale": secondi,
    }


def salva_la_domanda(stato, esito: dict) -> bool:
    """Scrive la riga della risposta appena disegnata; una volta sola.

    I dati in attesa si tolgono prima di scrivere: anche se la scrittura
    fallisce, una riesecuzione della pagina non la ritenta.
    """
    attesa = stato.pop(CHIAVE_DA_SALVARE, None)
    if attesa is None:
        return False

    def scrivi() -> None:
        esiti, _, livello, messaggio = esiti_del_pannello(esito)
        riga = rd.riga_della_domanda(
            esito,
            id_sessione=id_sessione(stato),
            verifica=(livello, messaggio, esiti),
            bandi_citati=bandi_citati(esito["risposta"], esito.get("esiti_dati")),
            scelti_senza_avviso=rd.scelti_senza_avviso(
                esito.get("bandi_scelti") or (), bandi_con_avvisi_del_motore()
            ),
            versioni=versioni_dell_app(),
            **attesa,
        )
        carica_registro().salva_domanda(riga)

    return rd.salva_senza_fermare(scrivi)


def salva_l_errore(codice_ente: str, entrata, errore: Exception) -> bool:
    """La riga ridotta di una domanda finita in un errore del servizio (D6)."""
    stato = st.session_state

    def scrivi() -> None:
        riga = rd.riga_dell_errore(
            id_risposta=rd.nuovo_id(),
            id_sessione=id_sessione(stato),
            creato_il=rd.adesso(),
            ente=codice_ente,
            provenienza=rd.provenienza_dell_entrata(entrata),
            domanda=rd.domanda_dell_entrata(entrata),
            errore=type(errore).__name__,
            versioni=versioni_dell_app(),
        )
        carica_registro().salva_domanda(riga)

    return rd.salva_senza_fermare(scrivi)


def stato_del_giudizio(id_risposta: str) -> dict:
    """Lo stato dei tasti di una risposta: giudizio dato, modulo aperto, errori."""
    giudizi = st.session_state.setdefault(CHIAVE_GIUDIZI, {})
    return giudizi.setdefault(id_risposta, {})


def al_clic_su_giudizio(id_risposta: str, valore: str) -> None:
    """Sì o No: il segnale si scrive subito; dopo un No si apre il modulo."""
    tipo = "ha_risposto_si" if valore == "si" else "ha_risposto_no"
    stato = stato_del_giudizio(id_risposta)
    if registra_segnale(tipo, id_risposta=id_risposta):
        stato["giudizio"] = valore
        stato["errore_giudizio"] = False
        if valore == "no":
            stato["modulo"] = True
    else:
        stato["errore_giudizio"] = True


def al_clic_su_segnala(id_risposta: str) -> None:
    """ "Segnala un errore": si apre il modulo, nessuna scrittura."""
    stato_del_giudizio(id_risposta)["modulo"] = True


def al_invio_della_segnalazione(id_risposta: str) -> None:
    """Il modulo: categoria e nota facoltative, un segnale "errore"."""
    stato = stato_del_giudizio(id_risposta)
    if registra_segnale(
        "errore",
        id_risposta=id_risposta,
        categoria=st.session_state.get(f"categoria_{id_risposta}"),
        nota=st.session_state.get(f"nota_{id_risposta}"),
    ):
        stato["inviata"] = True
        stato["errore_segnalazione"] = False
    else:
        stato["errore_segnalazione"] = True


def mostra_giudizio(id_risposta: str) -> None:
    """Sotto la risposta: "Ha risposto alla tua domanda?" e "Segnala un errore".

    Nessuna chiamata alla catena: i tasti scrivono solo nel registro, e la
    risposta si ridisegna dalla sessione.
    """
    stato = st.session_state.get(CHIAVE_GIUDIZI, {}).get(id_risposta, {})
    if stato.get("giudizio"):
        st.caption(GRAZIE_GIUDIZIO)
    else:
        st.markdown(f"**{DOMANDA_HA_RISPOSTO}**")
        si, no, _ = st.columns([1, 1, 6])
        with si:
            st.button(
                TASTO_SI,
                key=f"giudizio_si_{id_risposta}",
                on_click=al_clic_su_giudizio,
                args=(id_risposta, "si"),
            )
        with no:
            st.button(
                TASTO_NO,
                key=f"giudizio_no_{id_risposta}",
                on_click=al_clic_su_giudizio,
                args=(id_risposta, "no"),
            )
        if stato.get("errore_giudizio"):
            st.caption(ERRORE_GIUDIZIO)

    if stato.get("inviata"):
        st.caption(GRAZIE_SEGNALAZIONE)
    elif stato.get("modulo"):
        with st.form(key=f"modulo_{id_risposta}"):
            st.radio(
                ETICHETTA_CATEGORIA,
                options=list(rd.CATEGORIE),
                format_func=rd.CATEGORIE.get,
                index=None,
                key=f"categoria_{id_risposta}",
            )
            st.text_area(
                ETICHETTA_NOTA,
                max_chars=NOTA_MASSIMA,
                placeholder=SEGNAPOSTO_NOTA,
                key=f"nota_{id_risposta}",
            )
            st.form_submit_button(
                TASTO_INVIA,
                on_click=al_invio_della_segnalazione,
                args=(id_risposta,),
            )
        if stato.get("errore_segnalazione"):
            st.caption(ERRORE_SEGNALAZIONE)
    else:
        st.button(
            TASTO_SEGNALA,
            key=f"segnala_{id_risposta}",
            type="tertiary",
            on_click=al_clic_su_segnala,
            args=(id_risposta,),
        )


def segna_scelto(stato, id_bando: str) -> bool:
    """Chiude la proposta aperta come "scelto"; vero solo la prima volta.

    Si chiama al clic, prima della chiamata alla catena: un secondo clic
    trova la proposta già chiusa e non fa partire una seconda chiamata
    (sezione 8 del piano, doppio clic). stato: lo stato di sessione, o un
    dizionario nei test.
    """
    selezione = stato.get(CHIAVE_SELEZIONE)
    if (
        selezione is None
        or selezione.proposta is None
        or selezione.proposta.esito != "aperta"
        or id_bando not in selezione.proposta.candidati
    ):
        return False
    stato[CHIAVE_SELEZIONE] = replace(
        selezione, proposta=replace(selezione.proposta, esito="scelto")
    )
    return True


def al_clic_su_un_bando(id_bando: str) -> None:
    """Il clic su un bando del riquadro: la chiamata parte nel giro dopo.

    D2: il bando scelto entra anche tra i selezionati, con origine "scelta
    tra candidati"; con la selezione piena non entra (aggiungi la lascia
    uguale) e la risposta resta sul bando scelto (decisione 16 del
    09/12/2026).
    """
    if segna_scelto(st.session_state, id_bando):
        st.session_state[CHIAVE_DA_CHIEDERE] = id_bando
        selezione = st.session_state[CHIAVE_SELEZIONE]
        st.session_state[CHIAVE_SELEZIONE] = aggiungi(
            selezione, id_bando, "scelta tra candidati"
        )
        # passo 20: la scelta è un segnale (spento, nessun effetto)
        registra_segnale("scelto", id_bando=id_bando)


def al_clic_su_seleziona(id_bando: str, codice_ente: str) -> None:
    """ "Seleziona" accanto a un bando citato: entra tra i selezionati, se c'è posto."""
    selezione = st.session_state.get(CHIAVE_SELEZIONE) or Selezione(codice_ente)
    nuova = aggiungi(selezione, id_bando, "elenco")
    st.session_state[CHIAVE_SELEZIONE] = nuova
    # passo 20: solo se il bando è entrato davvero (spento, nessun effetto)
    if id_bando in nuova.bandi and id_bando not in selezione.bandi:
        registra_segnale("seleziona", id_bando=id_bando)


def al_clic_su_togli(id_bando: str) -> None:
    """ "Togli" (nel riquadro o accanto a un bando citato): il bando esce dai selezionati."""
    selezione = st.session_state.get(CHIAVE_SELEZIONE)
    if selezione is not None:
        st.session_state[CHIAVE_SELEZIONE] = togli(selezione, id_bando)
        registra_segnale("togli", id_bando=id_bando)


def al_clic_su_togli_tutti() -> None:
    """ "Togli tutti": la selezione resta senza bandi."""
    selezione = st.session_state.get(CHIAVE_SELEZIONE)
    if selezione is not None:
        st.session_state[CHIAVE_SELEZIONE] = togli_tutti(selezione)
        registra_segnale("togli_tutti")


def al_clic_su_nessuno() -> None:
    """ "Nessuno di questi": la proposta si chiude, nessuna chiamata."""
    selezione = st.session_state.get(CHIAVE_SELEZIONE)
    if selezione is not None and selezione.proposta is not None:
        if selezione.proposta.esito == "aperta":
            st.session_state[CHIAVE_SELEZIONE] = replace(
                selezione, proposta=replace(selezione.proposta, esito="nessuno")
            )
            registra_segnale("nessuno")


def titolo_con_parole_proprie(titolo: str, parole: tuple[str, ...]) -> str:
    """Il titolo come testo letterale, con in grassetto le parole che lo distinguono."""
    testo = testo_letterale(titolo)
    for parola in parole:
        testo = re.sub(
            rf"(?<![^\W_]){re.escape(parola)}(?![^\W_])", f"**{parola}**", testo
        )
    return testo


def mostra_riquadro(candidati: tuple[str, ...]) -> None:
    """Il riquadro della scelta: titolo, stato, differenze, fonte, pagina, tasto.

    Per ogni bando. Titoli, stato, campi e fonti li scrive il codice da
    SQLite (differenze); nessuna frase del modello, nessuna indicazione
    su quale convenga (D10).
    """
    conn = connetti()
    try:
        voci = differenze(conn, candidati)
    finally:
        conn.close()
    with st.container(border=True):
        st.markdown(f"**{DOMANDA_RIQUADRO}**")
        for voce in voci:
            st.markdown(titolo_con_parole_proprie(voce.titolo, voce.parole_proprie))
            st.markdown(f"- stato: {testo_letterale(voce.stato)}")
            for nome, valore in voce.campi:
                st.markdown(f"- {nome}: {testo_letterale(valore)}")
            st.caption(f"fonte: {voce.fonte}")
            st.markdown(f"[Pagina del bando](<{voce.url}>)")
            st.button(
                TASTO_BANDO,
                key=f"scegli_bando_{voce.id_bando}",
                on_click=al_clic_su_un_bando,
                args=(voce.id_bando,),
            )
        st.button(
            NESSUNO_DI_QUESTI, key="nessuno_dei_bandi", on_click=al_clic_su_nessuno
        )


def titoli_da_sqlite(ids) -> dict[str, str]:
    """id -> titolo dei bandi dati, letti da SQLite; gli id assenti mancano."""
    conn = connetti()
    try:
        righe = (
            conn.execute("SELECT id, titolo FROM bandi WHERE id = ?", (i,)).fetchone()
            for i in ids
        )
        return {riga["id"]: riga["titolo"] for riga in righe if riga is not None}
    finally:
        conn.close()


def _titoli_in_riga(scelti) -> str:
    """I titoli dei bandi scelti uniti da "; "; gli id se nessuno è in archivio."""
    titoli = titoli_da_sqlite(scelti)
    return "; ".join(titoli[i] for i in scelti if i in titoli) or ", ".join(scelti)


def riga_della_scelta(esito: dict) -> str | None:
    """La riga in testa alla risposta data dopo una scelta; None senza scelta."""
    if esito.get("selezione_ignorata"):
        return RIGA_SELEZIONE_IGNORATA
    scelti = esito.get("bandi_scelti") or ()
    if not scelti:
        return None
    return RIGA_BANDO_SCELTO.format(titolo=_titoli_in_riga(scelti))


def riga_dei_selezionati(esito: dict) -> str | None:
    """La riga in testa alla risposta data con dei bandi selezionati (fetta B).

    Con la selezione ignorata per D5 la riga lo dice e ricorda che i
    selezionati restano; None se l'esito non ha bandi scelti.
    """
    if esito.get("selezione_ignorata"):
        return RIGA_ALTRO_BANDO
    scelti = esito.get("bandi_scelti") or ()
    if not scelti:
        return None
    return RIGA_BANDI_SELEZIONATI.format(titoli=_titoli_in_riga(scelti))


def documenti_non_ristretti(esito: dict) -> bool:
    """Vero se l'esito ha dei bandi scelti ma i frammenti non sono stati filtrati.

    Succede con un bando scelto senza avvisi (D7) o senza il motore (la
    demo): filtro_bando è None. Decisione 18 del 09/12/2026.
    """
    return bool(esito.get("bandi_scelti")) and not esito.get("filtro_bando")


def mostra_selezionati(selezione: Selezione | None) -> None:
    """Il riquadro "Bandi selezionati", nella barra laterale (fetta B, giro 4).

    Titoli da SQLite, un tasto "Togli" per bando, "Togli tutti" e la riga
    sulle prossime domande; con la selezione piena anche la riga D3.
    Nessun st.info: le righe della risposta restano le sole.
    """
    if selezione is None or not selezione.bandi:
        return
    titoli = titoli_da_sqlite(selezione.bandi)
    with st.container(border=True):
        st.markdown(
            "**"
            + TITOLO_SELEZIONATI.format(
                n=len(selezione.bandi), massimo=MASSIMO_BANDI_SELEZIONATI
            )
            + "**"
        )
        for id_bando in selezione.bandi:
            st.markdown(f"- {testo_letterale(titoli.get(id_bando, id_bando))}")
            st.button(
                TASTO_TOGLI,
                key=f"togli_bando_{id_bando}",
                on_click=al_clic_su_togli,
                args=(id_bando,),
            )
        st.button(
            TASTO_TOGLI_TUTTI,
            key="togli_tutti_i_bandi",
            on_click=al_clic_su_togli_tutti,
        )
        st.caption(RIGA_PROSSIME_DOMANDE)
        if piena(selezione):
            st.caption(RIGA_TETTO)


def riga_sotto_la_domanda(selezione: Selezione | None) -> str | None:
    """La riga sotto la casella della domanda: quanti bandi selezionati; None se nessuno.

    Il riquadro sta nella barra laterale, che sul telefono è chiusa (giro 4).
    """
    if selezione is None or not selezione.bandi:
        return None
    if len(selezione.bandi) == 1:
        return RIGA_SOTTO_LA_DOMANDA_UNO
    return RIGA_SOTTO_LA_DOMANDA.format(n=len(selezione.bandi))


def tasti_della_selezione(codice_ente: str):
    """La funzione che disegna il tasto della selezione sotto un bando citato.

    "Seleziona", spento a selezione piena (D3, con la riga nel riquadro dei
    selezionati), o "Selezionato · Togli" per un bando già selezionato.
    L'unica fonte è la Selezione nella sessione: nessuno stato di widget da
    riallineare (decisione 17 del 09/12/2026, tasto al posto della casella).
    """

    def tasto(id_bando: str) -> None:
        selezione = st.session_state.get(CHIAVE_SELEZIONE)
        bandi = selezione.bandi if selezione is not None else ()
        if id_bando in bandi:
            st.button(
                TASTO_SELEZIONATO,
                key=f"togli_citato_{id_bando}",
                on_click=al_clic_su_togli,
                args=(id_bando,),
            )
            return
        spento = selezione is not None and piena(selezione)
        st.button(
            TASTO_SELEZIONA,
            key=f"seleziona_bando_{id_bando}",
            on_click=al_clic_su_seleziona,
            args=(id_bando, codice_ente),
            disabled=spento,
            help=RIGA_TETTO if spento else None,
        )

    return tasto


def chiama_la_catena(codice_ente: str, entrata) -> dict | None:
    """La chiamata alla catena con la riga breve per gli errori del servizio.

    Passo 20, solo a salvataggio acceso: dopo una risposta prepara la riga da
    scrivere (con il tempo della chiamata); dopo un errore del servizio
    scrive la riga ridotta.
    """
    try:
        catena = carica_catena(codice_ente)
        inizio = time.perf_counter()
        with st.spinner("Ricerca e generazione in corso..."):
            esito = catena.invoke(entrata)
    except ERRORI_SERVIZIO as errore:
        # Nel log il tipo e il momento, non il testo dell'errore ne' la domanda
        LOG.error(
            "Servizio non disponibile: %s alle %s",
            type(errore).__name__,
            datetime.now(UTC).isoformat(timespec="seconds"),
        )
        st.error(MESSAGGIO_SERVIZIO)
        if salvataggio_acceso():
            salva_l_errore(codice_ente, entrata, errore)
        return None
    if salvataggio_acceso():
        prepara_il_salvataggio(codice_ente, entrata, time.perf_counter() - inizio)
    if DIAGNOSI_ONLINE:
        stato = stato_del_processo()
        stato["domande"] += 1
        st.caption(riga_diagnosi(stato, esito.get("tempo_recupero")))
    return esito


def svuota_la_scelta(stato) -> None:
    """Toglie dalla sessione l'ultimo esito e la proposta della fetta A.

    I bandi selezionati restano tra una domanda e l'altra (decisione 14):
    si tolgono solo con "Togli", "Togli tutti" o il cambio di ente. Una
    selezione senza bandi si toglie del tutto, come prima.
    """
    # CHIAVE_ID_RISPOSTA: passo 20, la risposta tolta non si giudica più
    for chiave in (
        CHIAVE_ESITO,
        CHIAVE_DA_CHIEDERE,
        CHIAVE_PROVENIENZA,
        CHIAVE_ID_RISPOSTA,
    ):
        stato.pop(chiave, None)
    selezione = stato.get(CHIAVE_SELEZIONE)
    if selezione is None:
        return
    if selezione.bandi:
        stato[CHIAVE_SELEZIONE] = replace(selezione, proposta=None)
    else:
        stato.pop(CHIAVE_SELEZIONE)


def aggiorna_ente(stato, codice_ente: str) -> bool:
    """Al cambio di ente la selezione resta e prende l'ente nuovo; vero se ha bandi.

    Decisione del giro 4, che sostituisce D4: chi segue più enti vuole
    sapere se lo stesso bando vale per un altro ente. I bandi e la loro
    origine restano; la risposta e la proposta, che erano per l'ente di
    prima, le toglie svuota_la_scelta. Ogni esito porta i suoi bandi_scelti,
    quindi le coppie ente-bandi restano coerenti.
    """
    selezione = stato.get(CHIAVE_SELEZIONE)
    if selezione is None or selezione.ente == codice_ente:
        return False
    stato[CHIAVE_SELEZIONE] = replace(selezione, ente=codice_ente)
    return bool(selezione.bandi)


def pagina_con_selezione(domanda: str, codice_ente: str, nome_ente: str) -> None:
    """Il percorso a SELEZIONE_BANDI acceso, dopo la casella della domanda.

    L'ultimo esito sta nella sessione e si ridisegna a ogni riesecuzione
    senza richiamare la catena (sezione 8 del piano); la catena si chiama
    solo con "Chiedi" o con la scelta di un bando nel riquadro. Il riquadro
    compare solo con una proposta aperta: mai dopo una scelta o "Nessuno di
    questi", anche se l'esito riporta dei candidati. Al cambio di ente
    l'esito e la proposta si scartano, come oggi la risposta sparisce; i
    selezionati restano, con la riga sull'ente nuovo (giro 4).

    Fetta B: il riquadro dei selezionati sta nella barra laterale (main),
    sotto la casella della domanda una riga sola (riga_sotto_la_domanda);
    "Chiedi" con dei selezionati li passa alla catena come
    bandi_scelti, senza selezionati passa la domanda come prima (confine
    C4); accanto ai bandi citati il tasto della selezione.
    """
    stato = st.session_state
    if aggiorna_ente(stato, codice_ente):
        st.info(RIGA_CAMBIO_ENTE.format(nome=nome_ente))
    riga = riga_sotto_la_domanda(stato.get(CHIAVE_SELEZIONE))
    if riga:
        st.caption(riga)
    if st.button("Chiedi", type="primary"):
        if not domanda.strip():
            st.warning("Scrivi una domanda.")
            return
        svuota_la_scelta(stato)
        selezione = stato.get(CHIAVE_SELEZIONE)
        selezionati = selezione.bandi if selezione is not None else ()
        entrata = (
            {"domanda": domanda.strip(), "bandi_scelti": selezionati}
            if selezionati
            else domanda.strip()
        )
        esito = chiama_la_catena(codice_ente, entrata)
        if esito is None:
            return
        stato[CHIAVE_ESITO] = (codice_ente, esito)
        stato[CHIAVE_PROVENIENZA] = DA_SELEZIONATI if selezionati else DA_DOMANDA
        if esito.get("candidati"):
            stato[CHIAVE_SELEZIONE] = replace(
                selezione or Selezione(ente=codice_ente),
                proposta=Proposta(domanda.strip(), tuple(esito["candidati"])),
            )

    salvato = stato.get(CHIAVE_ESITO)
    if salvato is None or salvato[0] != codice_ente:
        svuota_la_scelta(stato)
        return

    selezione = stato.get(CHIAVE_SELEZIONE)
    da_chiedere = stato.pop(CHIAVE_DA_CHIEDERE, None)
    proposta = selezione.proposta if selezione is not None else None
    if da_chiedere is not None and proposta is not None:
        nuovo = chiama_la_catena(
            codice_ente,
            {
                "domanda": proposta.domanda,
                "bandi_scelti": (da_chiedere,),
                "proposti": proposta.candidati,
            },
        )
        if nuovo is not None:
            salvato = (codice_ente, nuovo)
            stato[CHIAVE_ESITO] = salvato
            stato[CHIAVE_PROVENIENZA] = DA_RIQUADRO

    esito = salvato[1]
    if proposta is not None and proposta.esito == "aperta":
        mostra_riquadro(proposta.candidati)
    if stato.get(CHIAVE_PROVENIENZA) == DA_SELEZIONATI:
        riga = riga_dei_selezionati(esito)
    else:
        riga = riga_della_scelta(esito)
    if riga:
        st.info(riga)
    if documenti_non_ristretti(esito):
        st.caption(RIGA_NON_RISTRETTI)
    # Passo 20: i tasti del giudizio sotto la risposta e, dopo il disegno, la
    # riga della risposta nel registro (una volta sola)
    id_risposta = stato.get(CHIAVE_ID_RISPOSTA)
    giudizio_della_risposta = (
        (lambda: mostra_giudizio(id_risposta))
        if salvataggio_acceso() and id_risposta
        else None
    )
    mostra_esito(esito, tasti_della_selezione(codice_ente), giudizio_della_risposta)
    if salvataggio_acceso():
        salva_la_domanda(stato, esito)


def main() -> None:
    registra_avvio()
    st.title("Assistente per la programmazione territoriale")
    st.caption(
        "Risponde solo sulla base dei documenti e dei dati in archivio, "
        "citando la fonte di ogni dato."
    )
    if AVVISO_PROTOTIPO:
        st.info(AVVISO_PROTOTIPO_TESTO)
    if PROVA_ORDINI:
        sezione_impronte()

    with st.sidebar:
        conn = connetti()
        try:
            elenco = elenco_enti(conn)
        finally:
            conn.close()

        nomi_enti = dict(elenco)
        codici = list(nomi_enti)

        codice_ente = st.selectbox(
            "Ente",
            options=codici,
            format_func=lambda codice: nomi_enti[codice],
            index=codici.index(ENTE_PREDEFINITO),
        )
        # Tappa 7, giro 4: i bandi selezionati nella barra, sempre visibili.
        # La selezione cambia solo nei richiami dei tasti, eseguiti prima
        # di questo giro: qui è già aggiornata
        if SELEZIONE_BANDI:
            mostra_selezionati(st.session_state.get(CHIAVE_SELEZIONE))

        st.caption(f"Vector store: {'Postgres' if USA_POSTGRES else 'Chroma'}")
        st.caption(riga_versione())
        st.header("Archivi")
        if SELEZIONE_BANDI:
            with st.expander(TITOLO_DATI_NUMERICI, expanded=False):
                st.code(stato_archivio(codice_ente), language=None)
        else:
            st.markdown("**Dati numerici**")
            st.code(stato_archivio(codice_ente), language=None)
        st.divider()
        st.caption(
            "Il sistema rifiuta di rispondere quando i documenti non "
            "contengono l'informazione. Un rifiuto è un esito corretto."
        )

    if "domanda" not in st.session_state:
        st.session_state.domanda = ""

    st.markdown("###### Esempi")
    for inizio in range(0, len(ESEMPI), ESEMPI_PER_RIGA):
        riga = ESEMPI[inizio : inizio + ESEMPI_PER_RIGA]
        # Sempre ESEMPI_PER_RIGA colonne: i bottoni dell'ultima riga restano
        # larghi quanto quelli sopra
        colonne = st.columns(ESEMPI_PER_RIGA)
        for colonna, esempio in zip(colonne, riga, strict=False):
            with colonna:
                if st.button(esempio, use_container_width=True):
                    st.session_state.domanda = esempio

    domanda = st.text_area(
        "Domanda",
        value=st.session_state.domanda,
        height=80,
        placeholder="Scrivi una domanda sui documenti o sui dati del Comune...",
    )
    # Passo 20: la riga sul salvataggio, sempre visibile accanto alla casella
    if salvataggio_acceso():
        id_sessione(st.session_state)
        st.caption(RIGA_SALVATAGGIO)

    # Tappa 7, fetta A: solo a SELEZIONE_BANDI acceso; spento, il percorso
    # qui sotto è quello di prima
    if SELEZIONE_BANDI:
        pagina_con_selezione(domanda, codice_ente, nomi_enti[codice_ente])
        return

    if not st.button("Chiedi", type="primary"):
        return

    if not domanda.strip():
        st.warning("Scrivi una domanda.")
        return

    try:
        catena = carica_catena(codice_ente)
        with st.spinner("Ricerca e generazione in corso..."):
            esito = catena.invoke(domanda.strip())
    except ERRORI_SERVIZIO as errore:
        # Nel log il tipo e il momento, non il testo dell'errore ne' la domanda
        LOG.error(
            "Servizio non disponibile: %s alle %s",
            type(errore).__name__,
            datetime.now(UTC).isoformat(timespec="seconds"),
        )
        st.error(MESSAGGIO_SERVIZIO)
        return

    if DIAGNOSI_ONLINE:
        stato = stato_del_processo()
        stato["domande"] += 1
        st.caption(riga_diagnosi(stato, esito.get("tempo_recupero")))

    mostra_esito(esito)


def mostra_esito(
    esito: dict, tasto_del_bando=None, giudizio_della_risposta=None
) -> None:
    """La riga del router, l'avviso, la risposta con la verifica e le fonti.

    tasto_del_bando: solo a SELEZIONE_BANDI acceso, per mostra_bandi_citati;
    il percorso spento chiama mostra_esito(esito), come prima.
    giudizio_della_risposta: solo a salvataggio acceso (passo 20), la
    funzione che disegna i tasti del giudizio prima della verifica.
    """
    decisione = esito["decisione"]
    nomi = [i.get("nome") for i in decisione.get("interrogazioni", [])]

    riga_router = []
    if decisione.get("documenti"):
        riga_router.append(f"{len(esito['documenti'])} frammenti documentali")
    if nomi:
        riga_router.append(f"interrogazioni: {', '.join(nomi)}")
    if not riga_router:
        riga_router.append("nessun archivio pertinente")

    st.caption("· ".join(riga_router))

    avviso = avviso_router(decisione)
    if avviso:
        st.info(avviso)

    sinistra, destra = st.columns([3, 2])

    with sinistra:
        st.markdown("#### Risposta")
        mostra_risposta(esito)
        mostra_bandi_citati(esito, tasto_del_bando)
        mostra_da_approfondire(esito)
        if giudizio_della_risposta is not None:
            giudizio_della_risposta()
        st.divider()
        st.markdown("#### Verifica")
        mostra_verifica(esito)

    with destra:
        st.markdown("#### Fonti")
        mostra_fonti(esito)


if __name__ == "__main__":
    main()
