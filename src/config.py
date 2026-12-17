import logging
import os
from fractions import Fraction
from pathlib import Path
from typing import TypedDict

from dotenv import load_dotenv

# Percorso assoluto della cartella radice del progetto
ROOT_DIR = Path(__file__).resolve().parents[1]

# Il profilo degli interruttori (PROFILI, in fondo al file): l'unica variabile
# d'ambiente che li cambia. Si legge PRIMA di load_dotenv: un .env non può
# sceglierlo, né nell'app locale né nei test (tests/conftest.py la toglie
# dall'ambiente prima di importare src). Si scrive nei secrets di Streamlit,
# nel file d'ambiente di Docker o nella shell.
VARIABILE_PROFILO = "RAG_PROFILO"
_PROFILO_DALL_AMBIENTE = os.environ.get(VARIABILE_PROFILO)

# Legge il file .env e rende disponibili le variabili al programma
load_dotenv(ROOT_DIR / ".env")

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
if not ANTHROPIC_API_KEY:
    raise RuntimeError(
        "ANTHROPIC_API_KEY non trovata. Controlla che il file .env "
        "esista nella radice del progetto."
    )

MODEL_NAME = os.getenv("MODEL_NAME", "claude-sonnet-5")

# --- Percorsi dei dati ---
DATA_DIR = ROOT_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
CHROMA_DIR = DATA_DIR / "db" / "chroma"
SQLITE_PATH = DATA_DIR / "db" / "comune.sqlite"

# Dati grezzi, fuori dal repository: la cartella accanto al progetto.
# ESTRAZIONI_DIR: la risposta del modello per ogni estrazione di un bando
# (src/estrazione/grezzi.py), per rifare la validazione senza ripagarlo.
# ELENCHI_DIR: la copia di ogni elenco letto dalla scansione, HTML e voci
# (src/estrazione/elenco.py), per sapere dopo che cosa l'elenco conteneva.
# SCANSIONI_DIR: una cartella per giorno con le letture della scansione
# fatte attraverso Lettore (robots.txt, elenchi, pagine, richieste.csv) e
# il rapporto della ricognizione (scripts/ingestione/ricognizione.py).
DATI_GREZZI_DIR = ROOT_DIR.parent / "dati-grezzi"
ESTRAZIONI_DIR = DATI_GREZZI_DIR / "estrazioni"
ELENCHI_DIR = DATI_GREZZI_DIR / "elenchi"
SCANSIONI_DIR = DATI_GREZZI_DIR / "scansioni"

# --- Parametri di ingestione ---
EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
COLLECTION_NAME = "abetone_documenti"

SOGLIA_PAGINA_MINIMA = 50  # Pagine con meno caratteri vengono scartate

CHUNK_SIZE = 1500
CHUNK_OVERLAP = 250
SOGLIA_CHUNK = 150

# Frammenti vicini passati al modello (docs/coda.md, "Passo 19e, rimedio
# 1"): per ogni frammento di un avviso (metadato sha256, scritto da
# carica_avvisi: e_frammento_di_avviso in src/recupero_documenti.py; non
# id_bando, che ha anche il documento di sempre mercati-rionali-2026)
# anche quello prima e quello dopo nello stesso file. Spenti: i vicini sono misurati solo
# sull'ordine c-LR in condizione B (24/11/2026, V1 passa); si accendono con
# (-1, 1) insieme all'ordine c-LR e al filtro per bando nel passo 19e.
# Lavorano solo se il recupero sa restituire un frammento da (fonte,
# chunk_num): oggi Chroma si', Postgres no (query rimandata al passo 19e).
SPOSTAMENTI_VICINI: tuple[int, ...] = ()

# Ordine c-LR (fermata 1 del 19e, docs/piano-fermata-1.md): motore in memoria
# (src/motore.py: ricerca esatta, BM25 con il contesto davanti, fusione) più
# il riordinatore su CANDIDATI_RIORDINO candidati. Un solo interruttore
# (decisione 3 del 28/11/2026). Spento: l'app di oggi, riga per riga, e
# niente del motore si carica. Acceso (sotto-fermata 1.4): costruisci_catena
# e carica_recupero di app/app.py usano motore e riordino su Chroma. Con
# Postgres acceso (la demo) l'interruttore non ha effetto fino alla fermata 5.
ORDINE_C_LR = False
CANDIDATI_RIORDINO = 30

# Fermata 5 del 19e, app di prova (docs/piano-fermata-5.md, sezione 0).
# Tutti spenti su main. Fino al 10/12/2026 li accendeva il commit del ramo
# prova-fermata-5; dal giro F1 li accende il profilo (PROFILI, in fondo al
# file), scelto con la variabile RAG_PROFILO. I valori scritti qui sotto sono
# quelli senza profilo.
# La tabella del motore su Postgres: copia di tutte le righe del Chroma,
# con gli id del Chroma, i contesti in colonna e i vettori. La tabella
# chunk della demo non cambia e il motore non la legge mai.
TABELLA_MOTORE = "chunk_motore"
# Motore in memoria su TABELLA_MOTORE (ArchivioPostgres di src/motore.py):
# solo con USA_POSTGRES, ORDINE_C_LR e questo accesi tutti e tre. Spento,
# con Postgres l'app usa RecuperoPostgres come oggi, anche a ORDINE_C_LR
# acceso (decisione 7 del 03/12/2026).
MOTORE_SU_POSTGRES = False
# Riga fissa sotto il titolo dell'app (AVVISO_PROTOTIPO_TESTO di app/app.py):
# la scrive l'app, non arriva al modello.
AVVISO_PROTOTIPO = False
# Riga di diagnosi sotto la risposta: avvio del processo, domande dall'avvio,
# tempo del recupero (chiave tempo_recupero dell'esito, solo a interruttore
# acceso) e memoria massima del processo. Misure 3 e 4 della fermata 5.
DIAGNOSI_ONLINE = False
# Sezione delle impronte degli ordini (src/impronte_ordini.py): riceve un
# file di domande caricato a mano, non lo salva e mostra solo impronte.
# Misura 2 della fermata 5 nell'ambiente online.
PROVA_ORDINI = False
# Riordinatore misurato nel 19d (osiria L12) e revisioni fissate dei due
# modelli (decisione 5 del 28/11/2026): quelle in locale il 28/11/2026, le
# stesse con cui sono state fatte le misure. Una revisione nuova
# cambierebbe vettori o voti senza che nessuno se ne accorga.
MODELLO_RIORDINO = "osiria/minilm-l12-h384-italian-cross-encoder"
REVISIONE_RIORDINO = "93b6993d59559da31b64bcc7bbb74ac1f7cda4b8"
REVISIONE_EMBEDDING = "e8f8c211226b894fcb81acc59f3b34ba3efd5f42"

# Filtro per bando (fermata 2 del 19e, docs/piano-fermata-2.md, sezione 13):
# con un bando trovato per nome (regola stretta) e con avvisi, la ricerca dei
# frammenti si restringe a quel bando, o al bando con i suoi gemelli per
# titolo. Spento. Collegato a prepara di src/chains/rag.py dalla 2.2, e
# solo con ORDINE_C_LR acceso e un motore (decisione 4).
FILTRO_PER_BANDO = False
# Filtro sulla coppia quando il bando trovato ha un gemello per titolo.
# Spento per decisione di chi mantiene il progetto del 30/11/2026
# (docs/piano-fermata-2.md, sezione 13.8): la coppia ha passato la regola
# sulla taratura con margine zero e sul controllo trova meno della ricerca
# generale. Spento, un bando con un gemello non dà nessun filtro e si cerca in
# tutto l'archivio; il filtro agisce solo sui bandi senza gemelli. Resta così
# fino alla tappa 7, quando l'utente sceglierà il bando (docs/piano-19e.md).
FILTRO_SUI_GEMELLI = False
# Scelta e selezione dei bandi (tappa 7 del 19e, docs/piano-tappa-7.md):
# l'utente sceglie tra i bandi candidati di una domanda, e la catena riceve
# i bandi scelti come argomento (src/selezione_bandi.py, prepara di
# src/chains/rag.py). Spento su main: la catena ignora i bandi scelti e la
# richiesta al modello è identica byte per byte a quella di prima (confine
# C4). Si accende solo sul ramo di prova, dove c'è il motore (D11).
SELEZIONE_BANDI = False
# Griglia delle ricerche che trovano i bandi (tappa 6b, docs/piano-tappa-6b.md,
# sezioni 6 e 6.4): l'elenco delle ricerche accese, tra "schede", "parole" e
# "significato" (RICERCHE di src/ricerca_per_bando.py). Vuoto: nessuna
# griglia, percorso di prima. Acceso, prepara di src/chains/rag.py aggiunge
# all'esito la chiave "griglia"; la richiesta al modello non cambia. Serve un
# motore con il riordino (ORDINE_C_LR). Vuoto su main e fuori dai profili
# (decisione del 17/12/2026): nessun profilo lo accende; si accende solo
# dentro il processo di misura. Accenderlo in un profilo è un commit a parte,
# con test e M1.
RICERCHE_GRIGLIA: tuple[str, ...] = ()
# Quanti bandi si possono selezionare insieme (decisione 3 del 07/12/2026).
# Più bandi vogliono dire più testo al modello (i dati di ciascuno), quindi
# più costo e più tempo per ogni risposta.
MASSIMO_BANDI_SELEZIONATI = 3
# Salvataggio delle domande e giudizio sulla risposta (passo 20,
# docs/piano-passo-20.md): ogni risposta si salva con domanda, risposta,
# frammenti, dati e verifica; sotto la risposta "Ha risposto alla tua
# domanda?" e "Segnala un errore". Dell'utente non si salva niente, solo un
# identificativo di sessione casuale. Vale solo con SELEZIONE_BANDI acceso
# (decisione D1): sul percorso spento la risposta non resta in sessione.
# Spento su main; si accende solo sul ramo di prova.
SALVA_DOMANDE = False
# Lunghezza massima della nota facoltativa di una segnalazione (D3).
NOTA_MASSIMA = 1000
# Due bandi sono gemelli per titolo se la quota delle parole di un titolo con
# una simile nell'altro, nella direzione più alta, è almeno questa
# (quota_titoli in src/database/interrogazioni_bandi.py; decisione 6 del
# 28/11/2026). Una frazione esatta, non un numero con la virgola: i due bandi
# Pmi stanno a 7/10, proprio sulla soglia, e il confronto non deve dipendere
# da un arrotondamento.
SOGLIA_GEMELLI = Fraction(7, 10)

# Citazioni ripetute accorciate alla sola etichetta (src/citazioni.py).
# Agisce solo sul testo mostrato; verificatore e bandi citati ricevono
# sempre il testo intero. Misurato il 25/11/2026 su 226 risposte salvate
# (docs/coda.md, "Citazioni ripetute (25/11/2026)"). False: testo come prima.
ACCORCIA_CITAZIONI = True

# Ripiego anche quando dettaglio_bando trova solo bandi scaduti (tappa 6a,
# docs/piano-19e.md, 25/11/2026): si aggiungono i candidati del testo unito
# tra i non scaduti, mai scelti; gli scaduti restano mostrati come scaduti.
# Senza candidati il risultato non cambia. False: come prima.
RIPIEGO_ANCHE_CON_SCADUTI = True

# Ente selezionato all'apertura dell'app e usato dagli script da riga di comando.
ENTE_PREDEFINITO = "90060100477"

# --- Profili degli interruttori (giro F1, docs/piano-verso-la-demo.md, parte F) ---
# Una sola variabile d'ambiente, RAG_PROFILO, sceglie un profilo da questo
# elenco, che è l'unico posto dove stanno i valori dell'app di prova e
# dell'app ufficiale. Senza variabile, o con un valore che non è esattamente
# il nome di un profilo, gli interruttori restano quelli scritti sopra (i
# valori di main) e nessun profilo vale. Gli interruttori di sola prova
# (DIAGNOSI_ONLINE, PROVA_ORDINI) sono spenti nel profilo ufficiale; per la
# misura degli ordini si aggiunge un profilo apposta, con un commit.
INTERRUTTORI_DEI_PROFILI = (
    "ORDINE_C_LR",
    "MOTORE_SU_POSTGRES",
    "FILTRO_PER_BANDO",
    "SPOSTAMENTI_VICINI",
    "AVVISO_PROTOTIPO",
    "DIAGNOSI_ONLINE",
    "PROVA_ORDINI",
    "SELEZIONE_BANDI",
    "SALVA_DOMANDE",
)


class Profilo(TypedDict):
    """I valori di un profilo: uno per ogni nome di INTERRUTTORI_DEI_PROFILI."""

    ORDINE_C_LR: bool
    MOTORE_SU_POSTGRES: bool
    FILTRO_PER_BANDO: bool
    SPOSTAMENTI_VICINI: tuple[int, ...]
    AVVISO_PROTOTIPO: bool
    DIAGNOSI_ONLINE: bool
    PROVA_ORDINI: bool
    SELEZIONE_BANDI: bool
    SALVA_DOMANDE: bool


PROFILI: dict[str, Profilo] = {
    # I valori del ramo prova-fermata-5 al 10/12/2026, uno per uno
    "prova": {
        "ORDINE_C_LR": True,
        "MOTORE_SU_POSTGRES": True,
        "FILTRO_PER_BANDO": True,
        "SPOSTAMENTI_VICINI": (-1, 1),
        "AVVISO_PROTOTIPO": True,
        "DIAGNOSI_ONLINE": True,
        "PROVA_ORDINI": False,
        "SELEZIONE_BANDI": True,
        "SALVA_DOMANDE": True,
    },
    # L'app ufficiale (docs/piano-verso-la-demo.md, F.1): tutto acceso tranne
    # gli interruttori di sola prova
    "ufficiale": {
        "ORDINE_C_LR": True,
        "MOTORE_SU_POSTGRES": True,
        "FILTRO_PER_BANDO": True,
        "SPOSTAMENTI_VICINI": (-1, 1),
        "AVVISO_PROTOTIPO": True,
        "DIAGNOSI_ONLINE": False,
        "PROVA_ORDINI": False,
        "SELEZIONE_BANDI": True,
        "SALVA_DOMANDE": True,
    },
}

# Il registro di questo modulo. Le righe sono WARNING perché l'app non
# configura i log: le righe INFO non comparirebbero nel registro di Streamlit
# né in quello del contenitore.
registro_config = logging.getLogger(__name__)


def scegli_profilo(valore: str | None) -> str | None:
    """Il nome del profilo se valore è esattamente uno dei PROFILI, altrimenti None.

    Nessuna correzione: maiuscole, spazi o un valore vuoto non valgono. Un
    valore presente ma non riconosciuto lascia una riga nel registro, senza
    il valore (nella variabile potrebbe esserci finito un segreto per errore).
    """
    if valore is None:
        return None
    if valore in PROFILI:
        return valore
    registro_config.warning(
        "%s: profilo non riconosciuto; interruttori come su main", VARIABILE_PROFILO
    )
    return None


def riga_del_profilo(nome: str) -> str:
    """La riga del registro all'avvio: il profilo e i valori, solo nomi e valori."""
    valori: dict[str, object] = dict(PROFILI[nome])
    return f"{VARIABILE_PROFILO}={nome}: " + ", ".join(
        f"{n}={valori[n]!r}" for n in INTERRUTTORI_DEI_PROFILI
    )


PROFILO = scegli_profilo(_PROFILO_DALL_AMBIENTE)
if PROFILO is not None:
    _valori = PROFILI[PROFILO]
    ORDINE_C_LR = _valori["ORDINE_C_LR"]
    MOTORE_SU_POSTGRES = _valori["MOTORE_SU_POSTGRES"]
    FILTRO_PER_BANDO = _valori["FILTRO_PER_BANDO"]
    SPOSTAMENTI_VICINI = _valori["SPOSTAMENTI_VICINI"]
    AVVISO_PROTOTIPO = _valori["AVVISO_PROTOTIPO"]
    DIAGNOSI_ONLINE = _valori["DIAGNOSI_ONLINE"]
    PROVA_ORDINI = _valori["PROVA_ORDINI"]
    SELEZIONE_BANDI = _valori["SELEZIONE_BANDI"]
    SALVA_DOMANDE = _valori["SALVA_DOMANDE"]
    registro_config.warning(riga_del_profilo(PROFILO))
