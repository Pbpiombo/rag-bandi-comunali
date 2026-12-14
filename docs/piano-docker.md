# Piano Docker: l'app di prova in un contenitore su un server in affitto (09/12/2026)

**Approvato il 09/12/2026** da chi mantiene il progetto, con le
decisioni della sezione 12 e una modifica: i file Docker stanno nella
cartella `docker/`, non nella radice. **Giro 1 di 4 fatto il
09/12/2026** (sezione 13): file scritti, nulla costruito. **Giro 2 di 4
fatto il 09/12/2026** (sezione 16): immagine costruita e provata in
locale; C0, C1a, C1b, SQLite, C5 passano; due correzioni ai file in
`docker/` e una al metodo delle ruote, approvate. Prossimo: giro 3, sul
server (sezione 16.7). **Giro 3: piano approvato l'11/12/2026**
(sezione 17, decisioni in 17.13): l'app sul server, provata dal PC con un
inoltro SSH, senza porte aperte. Passi P1-P5 sul PC fatti l'11/12/2026
(17.14); prossimo: la copia e i comandi sul server (17.15). **Sul
server l'11/12/2026** (17.16): S0-S6 passano (ordini identici al PC,
mediana del recupero 6,96 s contro la soglia di 8 s, memoria 1.952.748
kB); il giro resta aperto per S7, i guasti, con i comandi pronti.
**Accesso dall'esterno: approvato l'11/12/2026** (sezione 18, decisioni
in 18.16; passo 27 della roadmap, tetto 2 giri): nginx e certbot sul
server, nome di prova con certificato, porte 80 e 443, parola d'ordine
comune al proxy; l'app non cambia. Due sere (18.17); prima del
collegamento, l'elenco di 18.18. **Correzione approvata e applicata il
12/12/2026** (18.19, secondo giro del passo 27): collegamento d'ingresso
con un cookie di 30 giorni, perché su iPhone la parola d'ordine era
richiesta a ogni rientro (E5); zona di limite propria per i file
statici e 60 connessioni per indirizzo (E8). Prima sera, E5-E10, `kill
1` e prove da dentro fatti (18.19.5); restano le prove lunghe e il
riavvio. **12/12/2026, sera: passo 27 fatto** (18.19.5): prove lunghe,
riavvio del server (S7 ed E11) e C10 passano; app e nginx tornano su da
soli. **Giro 3 chiuso** con S7 (17.16). Prima del collegamento restano i
punti 2-5 di 18.18.

Sezioni 0-11: la proposta come scritta nel giro di sola proposta del
09/12/2026, con le correzioni rese necessarie dalle decisioni (indicate
come "Corretto dopo l'approvazione"). Sezioni 12-15: decisioni, giro 1,
proposta su uv, comandi del giro 2. Sezione 16: esiti del giro 2.
Sezione 17: piano operativo del giro 3. Sezione 18: proposta per
l'accesso dall'esterno, con la correzione del 12/12 in 18.19. In fondo, tre sezioni "Soluzione migliore":
quella del giro 1, quella del giro 3 e quella dell'accesso dall'esterno.

**Proposta da approvare** (testo del giro di sola proposta). Scritta da
Claude Code il 09/12/2026, giro di sola proposta: nessun codice, nessun
Dockerfile, nessun test, nessuna chiamata al modello, nessuna rete,
nessun Postgres, nessun comando docker oltre a `docker --version`.

**Decisione di partenza** (chi mantiene il progetto, 09/12/2026): l'app
in un contenitore Docker; l'app di prova (ramo `prova-fermata-5`) si
sposta su un server in affitto (x86, circa 8 GB, tetto di spesa 15
dollari al mese); la demo (`main`) resta su Streamlit finché lo spazio
nuovo non è provato. Il fornitore non è scelto: niente in questo piano
dipende da un fornitore.

**Stato alla scrittura.** `main` a `d7c3f71`, pulito. pytest: 2326
passed, 3 deselected, 2 xfailed. ruff: 11. Impronta istruzioni
`03472bc0`. Tappa 7 finita nel codice, spenta su `main`; l'accensione si
farà sullo spazio nuovo.

**Controlli lanciati in questo giro** (gli unici ammessi):

- `docker --version`: `Docker version 29.6.1, build 8900f1d`. Docker c'è.
  Non si sa da qui se è Docker Desktop o Docker Engine dentro WSL
  (sezione 10).
- `wsl --status`: distribuzione predefinita Ubuntu, versione predefinita 2.

Letti: `docs/mappa-del-progetto.md` (1.1, 1.3, 4.2, appendice C),
`docs/piano-fermata-5.md` (sezioni 0.3, 0.4, 2, 5, 6 e "Che cosa non è
stabilito"), `docs/prova-memoria.md` (sezioni 3, 6, 7, 8, 12),
`requirements.txt`, `.streamlit/config.toml`, `app/app.py` (avvio,
`recupero_e_riordino`, `carica_catena`, diagnosi, `main`), `src/config.py`,
`src/motore.py` (archivi, modelli, `carica_motore`), `src/pgstore.py`,
`scripts/diagnostica/impronte_ordini.py` (solo il codice, non i file di
domande), `tests/test_fermata_5.py` (il test degli interruttori),
`.gitignore`, `.devcontainer/devcontainer.json`,
`.github/workflows/tieni_sveglio.yml`, la voce "Docker per l'app" di
`docs/coda.md`. Differenze tra `main` e il ramo con `git diff` e `git
show` in sola lettura, senza cambiare ramo. Dimensione e licenza dei due
modelli lette dalla cache locale di Hugging Face del PC (file su disco,
nessuna rete).

---

## 1. Che cosa entra nell'immagine e che cosa no

### 1.1 Codice e dati

| Entra | Perché |
|---|---|
| `app/`, `src/` | l'app |
| `scripts/` | serve `scripts/diagnostica/impronte_ordini.py` per la misura degli ordini da riga di comando dentro il contenitore (sezione 8); `scripts/tutorial/step4_crea_db.py` se SQLite si ricrea nella costruzione. Pochi file di testo |
| `data/processed/*.csv` (16 file, circa 0,7 MB) | fonte di verità dei dati strutturati |
| `data/db/comune.sqlite` (circa 0,7 MB) | vedi sotto: oggi è **tracciato nel repository** e Streamlit usa quello |
| `.streamlit/config.toml` | limite dei caricamenti (`maxUploadSize = 1`) |
| `requirements.txt` | solo per l'installazione, nello stadio di costruzione |

| Non entra, mai | Perché |
|---|---|
| `.env`, `.streamlit/secrets.toml`, qualunque chiave | segreti: solo a runtime (sezione 2) |
| `supabase_conn.py`, `prove.py` | ignorati da git, presenti nella cartella di lavoro: possono contenere credenziali |
| `..\dati-grezzi\` | fuori dal repository per regola |
| `data/db/chroma/`, `data/db/contesti_avvisi.jsonl` | il Chroma non va online; i contesti online stanno nella colonna di `chunk_motore` |
| `data/raw/` (circa 34 MB) | PDF di lavoro, non servono all'app |
| `tests/`, `docs/`, `.git/`, `.venv/`, `__pycache__/`, `requirements-dev.txt` | non servono a runtime |

**Come si garantisce.** Due barriere, non una:

1. **Contesto di costruzione da `git archive`** del commit da costruire
   (proposta): nel contesto entrano solo i file tracciati di quel
   commit, quindi `.env`, `prove.py`, `supabase_conn.py`, Chroma e
   `data/raw/` non ci sono proprio. La cartella di lavoro non si usa come
   contesto.
2. **`.dockerignore` a elenco di permessi** (tutto escluso, poi
   riammessi `app/`, `src/`, `scripts/`, `data/processed/`,
   `data/db/comune.sqlite`, `.streamlit/config.toml`, `requirements.txt`),
   per il caso in cui qualcuno costruisca dalla cartella di lavoro.

Controllo dopo ogni costruzione: l'elenco dei file dell'immagine sotto
la cartella dell'app, confrontato con l'elenco atteso (sezione 8, C0).

**Corretto dopo l'approvazione (09/12/2026).** Il contesto di
costruzione è la **radice** di una copia del repository (`docker build -f
docker/Dockerfile .`), non un `git archive`. Per l'immagine dell'app la
copia è una worktree del ramo `prova-fermata-5` accanto al progetto,
che contiene solo i file tracciati (sezione 15, passo 6). La barriera 2
resta: `docker/Dockerfile.dockerignore` è un elenco di permessi.

**SQLite: copiato o ricreato?** CLAUDE.md dice che SQLite si rigenera
dai CSV, ma `data/db/comune.sqlite` è tracciato (`git ls-files data/db`)
ed è quello che usano oggi demo e app di prova su Streamlit. Due strade:

- **copiarlo** (raccomandata): stesso file dell'app di prova di oggi,
  nessun passo in più nella costruzione;
- **ricrearlo nella costruzione** con `step4_crea_db`: più fedele alla
  regola, ma `src/config.py` si ferma senza `ANTHROPIC_API_KEY` già
  all'importazione, quindi la costruzione dovrebbe passare un valore
  finto in quel solo passo; e non è stabilito che il file ricreato sia
  identico byte per byte a quello tracciato (sezione 10).

Raccomando di copiarlo e di aggiungere, nel giro 2, un controllo senza
rete: `step4_crea_db` in una copia dentro il contenitore e confronto
delle righe per tabella con il file copiato. Se differiscono, lo si
riporta: è un fatto sui dati, non sul Docker.

### 1.2 I modelli di embedding e di riordino

Due modelli, a revisione fissata in `src/config.py`:

| Modello | Revisione | Dimensione (cache del PC) | Licenza (README nella cache del PC) |
|---|---|---|---|
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | `e8f8c211…` | 458 MB | Apache-2.0 |
| `osiria/minilm-l12-h384-italian-cross-encoder` | `93b6993d…` | 129 MB | MIT |

Totale circa **590 MB**. Le licenze sono quelle dichiarate nel README
scaricato con il modello; entrambe consentono la redistribuzione dentro
un'immagine, con l'obbligo di conservare l'avviso di licenza. Non ho
letto le pagine ufficiali (nessuna rete): da confermare a mano, ed è
rilevante solo se l'immagine si pubblica (sezione 6).

Tre strade:

| | A. Nell'immagine, copiati dalla cache del PC | B. Nell'immagine, scaricati nella costruzione | C. Al primo avvio, su un volume |
|---|---|---|---|
| Rete | nessuna per i modelli | Hugging Face a ogni costruzione | Hugging Face al primo avvio e se il volume si perde |
| Byte | **gli stessi delle misure del PC** (i nomi dei blob sono le loro impronte sha256) | gli stessi se la revisione è fissata, ma scaricati di nuovo | come B |
| Avvio | nessuna attesa di scarico | nessuna attesa | primo avvio più lungo; un rifiuto di Hugging Face ferma l'app (`docs/piano-fermata-5.md`, sezione 6, punto 7) |
| Immagine | +590 MB | +590 MB | più leggera di 590 MB |
| A runtime | `HF_HUB_OFFLINE=1`: l'app non può scaricare niente | come A | non si può mettere offline |
| Costruzione | serve una cartella dei modelli fuori dal repository come secondo contesto (`--build-context`) | semplice | semplice |

**Raccomando A.** È l'unica in cui il contenitore usa provabilmente gli
stessi file del PC, toglie Hugging Face dall'avvio e permette di tenere
l'app senza accesso in uscita verso Hugging Face. La cartella dei modelli
si prepara copiando dalla cache del PC le sole due cartelle, con le sole
revisioni fissate, sotto `..\dati-grezzi\docker\modelli\` (fuori dal
repository). Il peso in più dell'immagine conta solo nel trasferimento
al server (sezione 9).

---

## 2. Segreti e configurazione

Tutto a runtime, mai nell'immagine, mai nel repository:

| Variabile | Obbligatoria | Nota |
|---|---|---|
| `ANTHROPIC_API_KEY` | sì | `src/config.py` si ferma senza, già all'importazione. Per le prove senza modello basta un valore finto (sezione 8) |
| `DATABASE_URL` | sì, con Postgres | consiglio un utente in sola lettura su `chunk_motore` (già raccomandato in `docs/piano-fermata-5.md`, sezione 2); aggiungere `connect_timeout=10` nell'indirizzo (sezione 5) |
| `USA_POSTGRES` | no | predefinito "1" |
| `MODEL_NAME` | no | predefinito `claude-sonnet-5` |
| `HF_TOKEN` | no | con la strada A dei modelli non serve |

Variabili non segrete, fissate nell'immagine o nel file di avvio:
`HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, `ANONYMIZED_TELEMETRY=False`
(Chroma), `STREAMLIT_BROWSER_GATHER_USAGE_STATS=false` (Streamlit manda
statistiche d'uso per impostazione predefinita), `STREAMLIT_SERVER_HEADLESS=true`,
`TZ` (decisione 8, sezione 11).

Sul server i segreti stanno in un file di ambiente leggibile solo
dall'utente che avvia il contenitore, fuori dalla copia del repository.
In locale lo stesso file sta sotto `..\dati-grezzi\docker\` (fuori dal
repository); non si copia `.env`. `docker inspect` mostra le variabili
d'ambiente di un contenitore: chi ha accesso a Docker sul server vede le
chiavi. È accettabile con un solo utente amministratore; i segreti di
Docker (file montati) sono la strada più chiusa, ma chiedono che il
codice legga un file invece di una variabile, cioè una modifica.

---

## 3. Gli interruttori

Oggi l'app di prova li accende con un commit sul ramo
(`570b6fb`, poi `6ec86f6` che spegne `PROVA_ORDINI`). Il ramo è indietro
di 12 commit su `main` e **non ha la tappa 7**: nel suo `src/config.py`
`SELEZIONE_BANDI` non esiste (`git diff main prova-fermata-5 --
src/config.py`).

### Strada A: immagine costruita dal ramo

- Il Dockerfile e il `.dockerignore` stanno su `main` (spenti per
  costruzione: Streamlit non li usa, da verificare, sezione 10) e
  arrivano sul ramo con il solito `git merge main`. **Corretto dopo
  l'approvazione**: stanno in `docker/`, non nella radice, così
  Streamlit non li può leggere per errore.
- Per accendere la tappa 7 sullo spazio nuovo: `git merge main` nel ramo
  e una riga `SELEZIONE_BANDI = True` nel commit degli interruttori del
  ramo. Nessun codice nuovo.
- L'etichetta dell'immagine porta il commit del ramo: si sa sempre che
  cosa gira.
- **Costo**: zero codice; una costruzione per ogni cambio di
  interruttore (pochi minuti con la cache degli strati, perché cambia
  solo lo strato del codice).
- **Test**: niente cambia. `test_interruttori_del_ramo_spenti_su_main`
  resta verde su `main` e rosso apposta sul ramo, come oggi.
- **M1**: niente da rifare.
- Coerente con la decisione del 03/12/2026 (`docs/piano-fermata-5.md`,
  sezione 2, "Perché non dalle variabili d'ambiente").

### Strada B: interruttori letti da variabili d'ambiente in `src/config.py`

Che cosa cambia in `config.py`:

- una funzione che legge un interruttore dall'ambiente con un valore
  predefinito spento e una lettura stretta (solo "0" o "1", altro valore
  = errore all'avvio, mai un'accensione per sbaglio);
- applicata a `ORDINE_C_LR`, `MOTORE_SU_POSTGRES`, `FILTRO_PER_BANDO`,
  `SPOSTAMENTI_VICINI` (spento `()`, acceso `(-1, 1)`), `AVVISO_PROTOTIPO`,
  `DIAGNOSI_ONLINE`, `PROVA_ORDINI`, `SELEZIONE_BANDI`;
- **non** a `FILTRO_SUI_GEMELLI` (spento ovunque per decisione del
  30/11/2026) né ai parametri (`CANDIDATI_RIORDINO`, revisioni, soglie);
- nomi con un prefisso del progetto, per non scontrarsi con altro.

Effetti:

- **`load_dotenv` legge `.env` prima**: un interruttore scritto nel
  `.env` del PC accenderebbe l'app locale **e cambierebbe i test**. Serve
  una protezione nei test (una fixture che toglie quelle variabili, o un
  controllo che fallisce se ci sono): è una modifica a `tests/conftest.py`,
  da approvare prima (CLAUDE.md).
- `test_interruttori_del_ramo_spenti_su_main` resta verde su `main` a
  ambiente pulito, ma perde il suo senso: il ramo non serve più, e il
  test controlla i valori predefiniti. Servono test nuovi: lettura
  stretta, valori predefiniti spenti con l'ambiente pulito, un valore
  sbagliato che ferma l'avvio; ognuno da far fallire senza la modifica.
- **M1**: la M1 cambia l'interruttore dentro il processo, quindi il
  meccanismo di lettura non la tocca; ma `config.py` cambia, e per la
  regola della tappa 7 la M1 va rifatta (script già pronto, nessun
  modello, nessuna rete: un'esecuzione).
- **La demo**: se Streamlit espone i secrets come variabili d'ambiente
  (non verificato), un secret con quel nome accenderebbe la demo da un
  pannello. È il rischio per cui la strada fu scartata il 03/12/2026.
- **Costo**: circa un giro (config, conftest, 3-4 test nuovi con le
  mutazioni, M1 rifatta).
- **Vantaggio vero**: un'immagine sola per demo e app di prova, che
  differiscono solo per il file di ambiente. Conta quando **anche la
  demo** passa al server; finché la demo resta su Streamlit, non serve.

### Raccomandazione

**Strada A** per questo passo: costo zero, nessun test toccato, nessun
rischio sulla demo. Riaprire la B quando si deciderà di spostare anche
la demo (voce da mettere in `docs/coda.md` alla chiusura del passo, non
ora).

---

## 4. Immagine di base e vincoli

- `requirements.txt` fissa torch con l'indirizzo diretto della ruota
  `torch-2.15.0+cpu-cp314-cp314-manylinux_2_28_x86_64`, con il marcatore
  `sys_platform == "linux" and python_version == "3.14" and
  platform_machine == "x86_64"`. Fuori da quella combinazione la riga
  viene saltata e torch arriva da PyPI con le librerie CUDA (circa 2,5 GB
  in più, `docs/prova-memoria.md`, sezione 3): **base Python 3.14,
  Linux, amd64, obbligatori**.
- **Base proposta**: l'immagine ufficiale Python 3.14 "slim" su Debian,
  fissata per impronta (digest), non solo per etichetta; patch uguale a
  quella di Streamlit (3.14.10, `docs/prova-memoria.md`, sezione 12) se
  esiste. glibc di Debian è sopra la 2.28 che la ruota chiede. Non ho
  potuto controllare quali etichette esistano (sezione 10).
- **Due stadi**: uno che installa i pacchetti in un ambiente virtuale,
  uno finale che copia l'ambiente, i modelli e il codice; utente non
  amministratore nel contenitore. L'installazione su Streamlit (stesso
  Linux x86_64, stesso Python, stessi requisiti) è già riuscita: nessun
  pacchetto dovrebbe aver bisogno di un compilatore.
- **Dipendenze transitive non fissate.** `requirements.txt` fissa i
  pacchetti diretti, non `transformers`, `tokenizers`, `scipy`,
  `huggingface-hub` e gli altri. Due costruzioni in giorni diversi
  possono dare versioni diverse, e una versione nuova di `transformers` o
  `tokenizers` può cambiare gli ordini. Proposta: si costruisce **una
  volta**, si registra l'elenco completo (`pip freeze` nell'immagine e
  il registro `versioni()` di `carica_motore`) sotto
  `..\dati-grezzi\docker\`, e **la stessa immagine** va al server
  (decisione 6). Un file di vincoli nel repository è la soluzione
  stabile, ma è una modifica ai requisiti: voce per la coda.
- **Dimensione stimata** (non misurata, si misura al giro 2):

  | Parte | Stima |
  |---|---|
  | Base Python slim | 120-150 MB |
  | torch per processore | 0,7-0,9 GB installato (ruota 200 MiB, `docs/prova-memoria.md`, sezione 12) |
  | chromadb e dipendenze, streamlit con pyarrow e pandas, transformers, scipy e il resto | 0,7-1,0 GB |
  | modelli (strada A) | 0,59 GB |
  | codice e dati | sotto 5 MB |
  | **Totale** | **circa 2,2-2,7 GB** non compressa; circa 1-1,3 GB compressa per il trasferimento |

- **Memoria attesa.** Misurata su Streamlit: 1.853.756 kB di massimo
  (circa 1,8 GB), stabile dalla terza domanda, una persona. Il primo
  riordino aggiunge 370-390 MB; due persone insieme potrebbero sommarli
  (mai misurato). Proposta: limite del contenitore **4 GB**, che lascia
  circa 2,2 GB di margine per una persona e protegge il sistema del
  server (proxy, Docker, sistema: circa 0,5-1 GB) da un'esplosione.
  Su 8 GB restano circa 3 GB liberi.
- **Processore atteso.** Su Streamlit: 16 processori visti, 8 thread di
  torch, riordino di 30 coppie in 2,5 s, recupero 3,76 s di mediana. Un
  server da 15 dollari avrà verosimilmente 2-4 processori virtuali
  condivisi: il riordino può essere più lento, e torch apre tanti thread
  quanti processori vede. Il numero di thread può cambiare l'ordine
  delle somme e quindi le ultime cifre dei voti (`docs/prova-memoria.md`,
  sezione 3): **la misura degli ordini va rifatta sul server**, non
  dedotta da quella locale. Fissare i thread (variabile d'ambiente, senza
  codice) è una leva solo se la misura del tempo non passa.

---

## 5. Avvio

- **Tempo di caricamento del motore.** L'app non carica il motore
  all'avvio: lo carica `carica_recupero` (in `st.cache_resource`) alla
  **prima domanda**, dentro `carica_catena`. Il primo utente aspetta:
  importazione di torch e sentence-transformers (17 s su Streamlit,
  `docs/prova-memoria.md`, sezione 12), lettura di `chunk_motore` (1187
  righe; 4,2 s per 316 righe su Streamlit, per 1187 mai misurato) e
  caricamento dei due modelli dal disco. Stima: 30-90 s sul server. Il
  registro scrive "motore c-LR: … caricato in N s": è il numero da
  misurare (sezione 8).
- **Controllo di salute.** Streamlit risponde su `/_stcore/health` appena
  il server è su, **prima** che il motore sia caricato: dice che il
  processo vive, non che il motore è pronto. Basta per il riavvio
  automatico. Un controllo "motore pronto" chiederebbe codice (voce per
  la coda, se serve). L'immagine slim non ha `curl`: il controllo si fa
  con una riga di Python.
- **Riavvio automatico.** Politica di riavvio "unless-stopped": il
  contenitore ripart se il processo muore (anche per memoria oltre il
  limite) e al riavvio del server. Docker da solo **non** riavvia un
  contenitore "unhealthy": per quello servirebbe un piccolo
  sorvegliante; per una prova con una persona non lo propongo.
  Ogni riavvio azzera la riga di diagnosi (ora di avvio e contatore),
  come su Streamlit: il riavvio resta visibile.
- **Se Postgres non risponde.**
  - All'avvio del contenitore non succede niente: Postgres si legge
    solo alla prima domanda.
  - Alla prima domanda `ArchivioPostgres` alza `psycopg.OperationalError`,
    che è tra gli `ERRORI_SERVIZIO`: l'utente vede "Il servizio non è
    disponibile…", e `st.cache_resource` non conserva le eccezioni,
    quindi la domanda dopo riprova da capo. L'app non cade.
  - **Ma** `psycopg.connect` è chiamato senza tempo massimo: se il server
    di Postgres non risponde (invece di rifiutare), l'attesa può durare
    minuti. Senza toccare il codice: `connect_timeout=10` dentro
    `DATABASE_URL` (parametro standard di libpq). Da provare al giro 2
    (sezione 8, C5).
  - Dopo la prima domanda il motore è in memoria: le domande successive
    non leggono più Postgres, e un Postgres che cade dopo non le ferma.
  - **Pausa di Supabase**: il tieni-sveglio di GitHub resta com'è; il
    server non lo sostituisce.
  - **IPv6**: l'indirizzo diretto di Supabase può essere solo IPv6 (il
    tieni-sveglio usa il pooler per questo,
    `.github/workflows/tieni_sveglio.yml`). Se il server non ha IPv6 serve
    l'indirizzo del pooler; in modalità a transazione le istruzioni
    preparate di psycopg possono fallire su query ripetute
    (`docs/piano-fermata-5.md`, sezione 6, punto 10). La lettura del
    motore è una sola: rischio basso, da vedere alla prima domanda.

---

## 6. Rete e sicurezza sul server (solo le scelte)

- **Porta.** Il contenitore pubblica 8501 solo su `127.0.0.1`. Motivo:
  Docker scrive le sue regole del firewall e una porta pubblicata su tutte
  le interfacce scavalca il firewall del sistema. Dall'esterno si entra
  solo dal proxy.
- **HTTPS con un proxy inverso** sullo stesso server (Caddy, che prende i
  certificati da solo, o nginx con certbot). Il proxy deve inoltrare i
  WebSocket: Streamlit li usa per tutta la pagina. **Serve un nome di
  dominio** (scelta: dominio proprio a pochi dollari l'anno, fuori dal
  tetto di 15 al mese, o un sottodominio gratuito di un servizio DNS
  dinamico). Certificati su indirizzo IP nudo: non verificato.
- **Accesso all'app.** Oggi l'app di prova è pubblica. Sul server
  raccomando **almeno una password**: ogni domanda costa una chiamata al
  modello pagata dal progetto, e un indirizzo pubblico su un server
  generico viene scandito dai robot in pochi giorni. Due strade:
  - **autenticazione di base al proxy** (una password condivisa): zero
    codice, il browser la chiede una volta; raccomandata;
  - accesso con un fornitore d'identità (`st.login` di Streamlit):
    codice nuovo e un account esterno; sproporzionato per la prova.
  Il consulente pilota riceve la password per un canale a parte.
- **Accesso al server.** Solo chiavi SSH, niente password, niente accesso
  diretto come amministratore; firewall aperto solo su SSH, 80 (per il
  certificato e il rinvio a HTTPS) e 443.
- **Aggiornamenti.** Aggiornamenti di sicurezza automatici del sistema;
  l'immagine si ricostruisce solo con una decisione (le versioni sono
  parte della misura); la base dell'immagine si aggiorna insieme a una
  ricostruzione voluta, poi si rifà la misura degli ordini.
- **Registri.** Rotazione dei registri di Docker con un tetto di
  dimensione. L'app già non scrive domande né testi degli errori nel
  registro (`app/app.py`, `ERRORI_SERVIZIO`); il proxy scrive gli
  indirizzi IP dei visitatori: tenerli pochi giorni.
- **Uscita.** Con la strada A dei modelli e `HF_HUB_OFFLINE=1`, il
  contenitore ha bisogno in uscita solo di Anthropic e Postgres.
- **Pubblicazione dell'immagine.** Non serve un registro pubblico:
  l'immagine contiene solo file già pubblici (repository pubblico,
  modelli pubblici), ma pubblicarla aggiunge un servizio e gli obblighi
  delle licenze; si trasferisce come file (decisione 6).

---

## 7. Prova in locale su Windows: i passi, in ordine

Li fai tu; i comandi esatti li scrive il giro 1 nel piano. Nessun passo
apre il lotto 4, le domande chiuse o la metà di controllo per Claude
Code: i file di domande della misura degli ordini li monti tu e li
confronti tu.

1. **Docker pronto.** Avvia Docker; controlla che l'architettura del
   motore Docker sia x86_64 (`docker info`) e che WSL abbia almeno 6 GB
   di memoria a disposizione (la memoria di WSL si regola nel suo file di
   configurazione dell'utente Windows; l'impostazione predefinita è
   metà della memoria del PC).
2. **Cartella dei modelli.** Copia dalla cache di Hugging Face del PC le
   due cartelle dei modelli, con le sole revisioni fissate, in
   `..\dati-grezzi\docker\modelli\`. Nessuna rete.
3. **Contesto pulito.** `git archive` del commit da costruire, salvato in
   `..\dati-grezzi\docker\`.
4. **Costruzione** (rete: immagine di base e pacchetti, circa 1 GB da
   scaricare la prima volta), con il contesto dell'archivio e la
   cartella dei modelli come secondo contesto. Etichetta con il commit.
5. **Registro della costruzione**: dimensione dell'immagine, impronta
   (digest), elenco dei file sotto la cartella dell'app, `pip freeze`,
   tutto in `..\dati-grezzi\docker\`. Controllo C0 (sezione 8).
6. **Ordini senza rete** (C1a): contenitore con la rete spenta, copia del
   Chroma e file dei contesti montati in sola lettura, file delle domande
   montato in sola lettura, lo script delle impronte con l'archivio
   Chroma (che copia a sua volta il Chroma in una cartella temporanea
   prima di aprirlo). Confronto con le impronte del PC.
7. **SQLite ricreato** (controllo del punto 1.1), senza rete.
8. **L'app**: file di ambiente da `..\dati-grezzi\docker\`, porta solo su
   `127.0.0.1`, apri `http://localhost:8501`. Controlla salute, riga di
   avviso, barra laterale (archivio, modello, impronta `03472bc0`).
9. **Ordini con Postgres** (C1b): stesso script con l'archivio Postgres
   (rete; legge `chunk_motore` in sola lettura).
10. **Guasti** (C5): Postgres irraggiungibile e contenitore ucciso.
11. Nessuna misura di tempi e memoria in locale: WSL non è il server
    (sezione 8).

---

## 8. Misure di chiusura, con la decisione scritta prima

"Senza modello" vuol dire senza chiamare l'API di Anthropic (basta un
valore finto in `ANTHROPIC_API_KEY`). Le impronte non chiamano il
modello (`docs/piano-fermata-5.md`, sezione 5, "La misura 2 non chiama il
modello").

Riferimenti per gli ordini (dal PC, 04/12/2026): file da 49 domande,
impronta complessiva `0f6997a65dfb5c80`; file da 98, `2eaa3c0460c60204`;
impronte per domanda in `..\dati-grezzi\prova\19e\fermata-5\`. Sono
domande della metà di controllo: lancio e confronto li fa chi mantiene
il progetto.

**Novità di metodo**: nel contenitore la misura degli ordini si fa con lo
script da riga di comando (`scripts/diagnostica/impronte_ordini.py`), in
un contenitore a parte e con l'uscita su file, non dalla sezione
`PROVA_ORDINI` della pagina. Così il limite che ha fermato le ultime 49
su Streamlit (risultato perso quando la pagina si ricollega,
`docs/piano-fermata-5.md`, sezione 6, punto 15) non c'è, e `PROVA_ORDINI`
resta spento. Lo script con l'archivio Postgres usa `solo_locale=True`:
con i modelli nell'immagine funziona senza Hugging Face.

| # | Misura | Modello | Rete / Postgres | Passa | Non passa |
|---|---|---|---|---|---|
| C0 | Contenuto dell'immagine: elenco dei file sotto la cartella dell'app uguale all'atteso; nessun `.env`, `secrets.toml`, `prove.py`, `supabase_conn.py`, Chroma, `data/raw` | no | no | si va avanti | **stop**: si corregge `.dockerignore` o il contesto; l'immagine non esce dal PC |
| C1a | Ordini identici al PC, **in locale, senza rete**, archivio Chroma in copia: impronte complessive delle 49 e delle 98 | no | no | l'ambiente del contenitore (Linux, Python 3.14, torch 2.15) dà gli ordini del PC; si va a C1b | **stop prima del server**: si cerca la causa (versioni dal `pip freeze`, thread); nessun giro di correzione senza una regola nuova scritta prima (CLAUDE.md, "Mai") |
| C1b | Come C1a, **in locale, archivio Postgres** | no | sì, legge `chunk_motore` | si va al server | se C1a passa e C1b no, la causa è l'archivio o la connessione, non il Docker: stop, si riporta |
| C1c | Come C1b, **sul server**: 49 e 98, più confronto riga per riga delle 98 con le impronte per domanda del PC | no | sì | il 77 su 98 del 19d vale sul server (stessa regola della fermata 5, misura 2); l'app di prova si sposta | gli avvisi non si accendono sul server (si spegne `ORDINE_C_LR` nell'immagine); se la causa è il processore o i thread, regola nuova scritta prima; Streamlit resta l'app di prova |
| C2 | Avvio: (i) secondi dall'avvio del contenitore a salute "ok"; (ii) "caricato in N s" del motore nel registro dello script delle impronte (stesso `carica_motore` dell'app) | no | (ii) sì | sotto 120 s per (ii): nessuna modifica, si annota | sopra 120 s: voce in coda per un riscaldamento all'avvio (codice, giro a parte); l'app parte comunque, con l'avviso che il primo utente aspetta |
| C3 | Memoria massima: 21 domande di fila come la misura 4 della fermata 5 (una di riscaldamento, 10 con un bando con avviso, 10 generali, scritte da chi mantiene il progetto fuori da ogni insieme di prova), `VmHWM` dalla riga di diagnosi, ora di avvio costante | **sì** | sì | massimo sotto 3 GB con limite a 4 GB e nessun riavvio: limite confermato | riavvio o oltre 3 GB: prima il riordino in lotti (`docs/prova-memoria.md`, promemoria 3), oppure limite più alto; decide chi mantiene il progetto |
| C4 | Mediana di `tempo_recupero` sulle domande 2-11 delle stesse 21 | **sì** | sì | sotto 10 s (soglia della fermata 5): nessuna modifica | sopra 10 s: thread di torch fissati (variabile d'ambiente, poi **C1c rifatta**), o server con più processori; decide chi mantiene il progetto |
| C5 | Guasti: (a) `DATABASE_URL` verso un indirizzo che non risponde, con `connect_timeout=10`: riga "servizio non disponibile" entro 15 s e app viva; (b) contenitore ucciso: ripartito da solo | no | (a) no | si annota | (a) senza esito entro 15 s: `connect_timeout` non basta, voce in coda (codice); (b) politica di riavvio corretta e si rifà |
| C6 | Accesso sul server: senza password, risposta 401; con password, pagina; HTTP rinviato a HTTPS; porta 8501 chiusa dall'esterno | no | sì | si apre al consulente pilota | non si comunica l'indirizzo finché non passa |

Senza modello: C0, C1a, C1b, C1c, C2, C5, C6. Con il modello: C3 e C4,
una sola serie di 21 domande sul server, circa **1,05 $** (stima della
fermata 5, sezione 5). In locale non si misurano tempi e memoria: WSL non
è il server, e un numero su WSL non decide niente.

**La tappa 7 non entra in queste misure.** L'accensione di
`SELEZIONE_BANDI` sul ramo (merge di `main` e una riga) viene dopo C1c,
come passo suo; il merge di `main` nel ramo, se fatto prima della
costruzione, porta il codice della tappa 7 spento, che la M1 ha già
provato identico.

---

## 9. Giri previsti e tetto

| Giro | Che cosa | Modalità | Rete | Postgres | Modello |
|---|---|---|---|---|---|
| 1 | File: `Dockerfile`, `.dockerignore`, un file di avvio (compose) senza segreti, questo piano aggiornato con i comandi esatti. Nessuna costruzione. `ruff` e `pytest` invariati | Auto | no | no | no |
| 2 | In locale (passi della sezione 7): costruzione, C0, C1a, SQLite ricreato, app su localhost, C1b, C5 | **con il tuo via** | sì: immagine di base e pacchetti (circa 1 GB la prima volta) | sì: C1b legge `chunk_motore` | no |
| 3 | Sul server: lo prepari tu (fornitore, SSH, firewall, Docker, proxy, password, dominio); trasferimento dell'immagine; C1c, C2, C6, poi C3 e C4 | **con il tuo via** | sì: trasferimento dell'immagine (circa 1-1,3 GB), costruzione eventuale | sì | sì, circa 1,05 $ |
| riserva | una correzione dentro il tetto (per esempio `.dockerignore`, proxy) | | | | |

**Tetto proposto: 4 giri** (tre più una riserva). Al tetto ci si ferma e
decidi tu. Il trasferimento della demo e l'accensione della tappa 7 non
sono in questo tetto.

---

## 10. Che cosa può andare storto e che cosa non ho potuto stabilire

**Può andare storto**

1. **Ordini diversi sul server** per processore o numero di thread
   diversi (Streamlit: 16 processori visti, 8 thread). Per questo C1c si
   fa sul server e non si deduce da C1a.
2. **Dipendenze transitive** che cambiano tra due costruzioni (sezione 4).
3. **Memoria con più persone**: mai misurata; due riordini insieme
   possono sommare 370-390 MB ciascuno. Il limite a 4 GB lo contiene, a
   costo di un riavvio.
4. **Primo utente lento** (motore caricato alla prima domanda, sezione 5).
5. **Postgres che non risponde** senza `connect_timeout`: attesa lunga.
6. **IPv6 e pooler di Supabase** (sezione 5).
7. **Server economico condiviso**: processore "rubato" da altri clienti,
   tempi variabili; C4 su una serie sola può essere fortunata o sfortunata.
8. **Porta pubblicata su tutte le interfacce** per errore: Docker scavalca
   il firewall (sezione 6).
9. **Chiavi visibili** con `docker inspect` a chi ha accesso a Docker sul
   server (sezione 2).
10. **Fuso orario**: `data_di_oggi` usa `date.today()`, cioè l'ora del
    contenitore (UTC se non si imposta). Tra mezzanotte italiana e l'1 o
    le 2 lo stato "aperto/chiuso" di un bando che scade quel giorno è
    diverso tra fuso italiano e UTC. Su Streamlit oggi è, presumibilmente,
    UTC.
11. **`src/estrazione` usa `ZoneInfo("Europe/Rome")`**: se l'immagine slim
    non avesse i dati dei fusi, le funzioni che la usano fallirebbero. Da
    controllare al giro 2 con una riga di Python.
12. **Docker Desktop e licenza**: è gratuito per uso personale, piccole
    imprese, istruzione e progetti open source non commerciali; per un
    ente pubblico va letta la condizione. Docker Engine dentro WSL non ha
    quel vincolo. **Nota, non decisione aperta** (chi mantiene il
    progetto, 09/12/2026: non è un tema adesso).

**Non ho potuto stabilire** (serve la rete, Postgres o un comando non
ammesso)

- Se Docker sul PC è Docker Desktop o Docker Engine dentro WSL, e
  l'architettura del motore Docker (attesa x86_64).
- La memoria assegnata a WSL e quella del PC.
- Quali etichette e impronte esistono per l'immagine Python 3.14 slim, e
  se c'è la 3.14.10.
- La dimensione vera dell'immagine (stima nella sezione 4).
- Se le licenze dei modelli sulla pagina ufficiale coincidono con quelle
  nei README della cache.
- Se Streamlit Community Cloud ignora un `Dockerfile` nella radice del
  repository (credo di sì: installa da `requirements.txt` con `uv`, ma non
  l'ho verificato). Se non lo ignorasse, la demo cambierebbe al push del
  giro 1: **va verificato prima del push**, o il Dockerfile va in una
  sottocartella. **Superato il 09/12/2026**: i file stanno in `docker/`.
- Se l'indirizzo in `DATABASE_URL` dell'app di prova passa dal pooler e
  se il server scelto ha IPv6.
- Il tempo di lettura di `chunk_motore` (1187 righe) e quello del motore
  intero su un server con 2-4 processori.
- Se `data/db/comune.sqlite` tracciato è identico a quello ricreato dai
  CSV.
- Se il merge di `main` nel ramo è pulito (il ramo cambia righe vicine a
  quelle di `SELEZIONE_BANDI`; a occhio no conflitto, non provato).
- Se si possono avere certificati HTTPS su un indirizzo IP senza dominio.
- Costi e caratteristiche dei server: nessun fornitore guardato.

**Contraddizione trovata nei documenti** (non corretta: non è compito di
questo giro). `docs/mappa-del-progetto.md`, appendice C, dà
`PROVA_ORDINI` acceso sul ramo; dal commit `6ec86f6` è spento
(`git show prova-fermata-5:src/config.py`, riga 94). Da correggere alla
prossima revisione della mappa. **Corretta il 09/12/2026, giro 1.**

---

## 11. Decisioni che servono

| # | Decisione | Raccomandazione |
|---|---|---|
| 1 | Modelli: nell'immagine copiati dal PC (A), scaricati nella costruzione (B) o su un volume al primo avvio (C) | **A**: stessi byte delle misure, nessuna dipendenza da Hugging Face all'avvio, app offline verso Hugging Face |
| 2 | SQLite: copiare il file tracciato o ricrearlo dai CSV nella costruzione | **Copiare**, con il controllo di confronto al giro 2 |
| 3 | Interruttori: immagine dal ramo (A) o variabili d'ambiente (B) | **A** ora; B da riaprire quando anche la demo va sul server |
| 4 | Accesso all'app sul server | **Password unica al proxy** (autenticazione di base) |
| 5 | Dominio: proprio (a pagamento) o sottodominio gratuito | **Dominio proprio**, se la spesa annua è ammessa fuori dal tetto mensile; altrimenti sottodominio gratuito |
| 6 | L'immagine al server: costruita sul PC e trasferita come file, o ricostruita sul server | **Costruita una volta sul PC e trasferita**: è l'immagine misurata in C1a e C1b; ricostruire cambierebbe le dipendenze transitive |
| 7 | Limite di memoria del contenitore | **4 GB** |
| 8 | Fuso del contenitore: UTC (come presumibilmente Streamlit) o `Europe/Rome` | **`Europe/Rome`**: lo stato dei bandi segue il giorno italiano; differenza solo nella prima o nelle prime due ore della notte |
| 9 | Misura degli ordini da riga di comando nel contenitore invece che dalla pagina | **Sì**: toglie il limite della sezione `PROVA_ORDINI`, che resta spento |
| 10 | C1a con la copia del Chroma montata in sola lettura (archivio Chroma, senza rete) | **Sì**, se accetti che il Chroma vero sia montato in sola lettura (lo script lo copia prima di aprirlo); altrimenti si salta a C1b e il confronto ambiente/archivio resta unito |
| 11 | Tetto dei giri | **4** (tre più una riserva) |
| 12 | Docker sul PC: Docker Desktop o Docker Engine dentro WSL | Leggere la condizione di licenza di Docker Desktop per l'uso nel progetto; se dubbia, **Docker Engine dentro WSL** |

---

## 12. Decisioni del 09/12/2026

Prese da chi mantiene il progetto sulla tabella della sezione 11.

| # | Decisione |
|---|---|
| 1 | Modelli **dentro l'immagine, copiati dalla cache del PC**. I modelli non entrano mai nel repository git |
| 2 | SQLite: si **copia** `comune.sqlite`. Al giro 2, se è diverso da quello ricreato dai CSV, **ci si ferma**: la fonte di verità sono i CSV |
| 3 | Interruttori: **immagine costruita dal ramo di prova**. Le variabili d'ambiente vanno in coda, da riaprire quando la demo va sul server (`docs/coda.md`, "Piano Docker, giro 1 (09/12/2026)", voce 2) |
| 4 | Accesso: **password sul proxy** |
| 5 | Dominio: **nessuno per ora**. Al giro 3 si decide come fare l'HTTPS senza dominio proprio; il piano non ne dipende |
| 6 | Immagine **costruita sul PC e trasferita come file**. In più, le dipendenze indirette si fissano **con uv** al giro 2 (usa la rete); proposta in sezione 14 |
| 7 | Limite di memoria del contenitore: **4 GB** |
| 8 | Fuso orario: **Europe/Rome** |
| 9 | Misura degli ordini **dalla riga di comando dentro il contenitore** |
| 10 | Prova senza rete con una **copia** del Chroma montata in sola lettura. Il Chroma vero non si apre e non si monta |
| 11 | Tetto: **4 giri** |
| 12 | Licenza di Docker sul PC: non è un tema adesso; resta come nota (sezione 10, punto 12) |
| — | Approvata l'immagine **a due strati**: pesante (Python, pacchetti, modelli), sottile (codice e dati) |
| — | Modifica al piano: i file Docker nella cartella `docker/`; contesto di costruzione la radice (`docker build -f docker/Dockerfile .`); file di esclusione accanto al Dockerfile |

---

## 13. Giro 1 (09/12/2026): i file Docker

Giro 1 di 4. Modalità Auto. Nessuna costruzione, nessun comando docker,
nessuna rete, nessun Postgres, nessun modello. Nessuna modifica a `src/`,
`app/`, `tests/`, `requirements.txt`, `.streamlit/`.

**File scritti**

| File | Che cosa |
|---|---|
| `docker/Dockerfile.ambiente` | strato pesante: base Python 3.14 slim (etichetta, da fissare per impronta al giro 2), ambiente virtuale in `/opt/venv`, pacchetti da `docker/requisiti-linux-py314.txt` con `--no-deps --require-hashes` e `pip check`, i due modelli in `/opt/hf/hub` dal contesto con nome `modelli`, `HF_HUB_OFFLINE=1` e `TRANSFORMERS_OFFLINE=1`, utente `app` senza privilegi |
| `docker/Dockerfile.ambiente.dockerignore` | dal contesto (la radice) entra solo `docker/requisiti-linux-py314.txt` |
| `docker/Dockerfile` | strato sottile: `FROM` lo strato pesante (argomento `AMBIENTE`), fuso `Europe/Rome`, variabili di Streamlit (senza statistiche d'uso, senza sorveglianza dei file, indirizzo 0.0.0.0 dentro il contenitore, porta 8501) e telemetria di Chroma spenta, poi `.streamlit/config.toml`, i CSV di `data/processed/`, `data/db/comune.sqlite`, `scripts/`, `src/`, `app/`; utente `app`; controllo di salute su `/_stcore/health` con Python; avvio `streamlit run app/app.py` |
| `docker/Dockerfile.dockerignore` | elenco di permessi: `app/`, `src/`, `scripts/`, `data/processed/*.csv`, `data/db/comune.sqlite`, `.streamlit/config.toml`; fuori `__pycache__` e `*.pyc`. Tutto il resto escluso, compresi `.env`, `secrets.toml`, `prove.py`, `supabase_conn.py`, Chroma, file dei contesti, `data/raw`, `.git`, `.venv`, `tests`, `docs`, `docker` |
| `docker/compose.yaml` | avvio: immagine da `IMMAGINE`, file delle variabili da `FILE_AMBIENTE` (predefinito `../../dati-grezzi/docker/prova.env`, relativo alla cartella `docker/`), porta `127.0.0.1:8501:8501`, `restart: unless-stopped`, `mem_limit` e `memswap_limit` 4g, registri con rotazione (10 MB per 3 file), nome del contenitore `abetone-prova` |
| `docker/prova.env.esempio` | i soli nomi: `ANTHROPIC_API_KEY`, `DATABASE_URL` (con `connect_timeout=10` documentato), `USA_POSTGRES` e `MODEL_NAME` facoltativi e commentati |

**Nomi dei file di esclusione.** Per un Dockerfile fuori dalla radice
BuildKit legge il file `<percorso del Dockerfile>.dockerignore` accanto
al Dockerfile, e lo preferisce a un `.dockerignore` nella radice. Docker
29 costruisce con BuildKit. Nessun file nella radice. Da confermare al
giro 2 con C0 (se il file non fosse letto, C0 lo mostrerebbe: nel
contesto entrerebbe tutto).

**Il file che nasce al giro 2.** `docker/requisiti-linux-py314.txt`, nel
repository (è un file di testo con versioni e impronte, senza segreti),
prodotto da uv (sezione 14). Finché non c'è, `Dockerfile.ambiente` non si
costruisce: è voluto.

**Che cosa entra in ciascuno strato**

| Strato | Contenuto | Quando cambia |
|---|---|---|
| pesante (`abetone-ambiente`) | base Python 3.14 slim; `/opt/venv` con i pacchetti del file delle versioni fissate (torch per processore compreso); `/opt/hf/hub` con i due modelli alle revisioni fissate; utente `app` | solo con una decisione su versioni o modelli; dopo, la misura degli ordini si rifà |
| sottile (`abetone-prova:<commit>`) | `/app` con `app/`, `src/`, `scripts/`, CSV, `comune.sqlite`, `.streamlit/config.toml`; variabili di Streamlit e fuso; controllo di salute; comando di avvio | a ogni commit del ramo da provare; pochi MB, si costruisce in secondi e senza rete |

**Dove i file dicono "da fissare al giro 2"**: l'impronta della base
(`ARG BASE` in `Dockerfile.ambiente`) e il file delle versioni fissate.

**Controlli del giro 1**: sezione 15 non eseguita; `pytest` e `ruff`
invariati (riportati nel resoconto del giro).

---

## 14. Proposta: dipendenze indirette fissate con uv (decisione 6)

**Stato**: proposta. Nessun comando lanciato. uv è installato sul PC
(nella cartella dei programmi dell'utente), ma non c'è la sua
documentazione in locale: **le opzioni vanno verificate al giro 2** con
`uv --version` e `uv pip compile --help` prima di usarle.

**Obiettivo.** Un file `docker/requisiti-linux-py314.txt` con **tutte**
le dipendenze, dirette e indirette, a versione esatta e con le impronte
dei file, risolte per Linux x86_64 e Python 3.14, e vincolate alle
versioni installate oggi nel `.venv` del PC (quelle delle misure).

**Comandi, dalla radice del repository, in PowerShell**

```powershell
# a. Le versioni del .venv (nessuna rete, nessun uv)
.venv\Scripts\python.exe -m pip freeze | Out-File -Encoding ascii ..\dati-grezzi\docker\venv-freeze.txt

# b. I vincoli: solo righe nome==versione, senza torch (vedi sotto)
Get-Content ..\dati-grezzi\docker\venv-freeze.txt |
    Where-Object { $_ -match '^[A-Za-z0-9_.\-]+==' -and $_ -notmatch '^torch==' } |
    Out-File -Encoding ascii ..\dati-grezzi\docker\vincoli-venv.txt

# c. La risoluzione per Linux x86_64 e Python 3.14 (rete: PyPI e l'indirizzo di torch)
uv pip compile requirements.txt `
    --constraint ..\dati-grezzi\docker\vincoli-venv.txt `
    --python-version 3.14 `
    --python-platform x86_64-manylinux_2_28 `
    --generate-hashes `
    --output-file docker\requisiti-linux-py314.txt
```

**La riga di torch.** `requirements.txt` porta torch con l'indirizzo
diretto della ruota Linux `2.15.0+cpu` e il marcatore Linux, x86_64, 3.14.
Con `--python-platform` e `--python-version` il marcatore è vero e uv
usa quell'indirizzo. Il `.venv` ha `torch 2.14.0+cpu` (Windows, Python
3.13): se restasse tra i vincoli sarebbe in conflitto con la riga di
`requirements.txt`, per questo il passo b lo toglie. Online gira già la
2.15.0+cpu e gli ordini su Streamlit sono risultati identici al PC
(fermata 5, misura 2). Da verificare: che uv scriva l'impronta della
ruota di torch (dal frammento `#sha256=` dell'indirizzo, o come
`--hash`); senza, `pip install --require-hashes` si ferma.

**Che cosa può differire tra Windows e Linux**

1. **torch**: 2.14.0+cpu sul PC, 2.15.0+cpu nel contenitore (voluto,
   sopra).
2. **Python 3.13 contro 3.14**: un pacchetto compilato alla versione del
   `.venv` può non avere la ruota per cp314 su Linux. uv risolve lo
   stesso, ma `pip install` nel contenitore proverebbe a compilarlo dal
   sorgente e si fermerebbe (l'immagine slim non ha compilatori): errore
   visibile, nessun pacchetto diverso di nascosto. Candidati da guardare:
   `tokenizers`, `safetensors`, `pydantic_core`, `scipy`, `scikit-learn`,
   `pyarrow`, `onnxruntime`, `regex`, `psycopg-binary` (quest'ultimo già
   installato su Streamlit con Python 3.14).
3. **Pacchetti con marcatori di sistema**: quelli solo per Windows (per
   esempio `colorama`) non compaiono nel file; quelli solo per Linux
   compaiono **senza vincolo** dal `.venv` (non ci sono sul PC) e prendono
   la versione più recente compatibile. Vanno elencati e accettati.
4. **Pacchetti del `.venv` che `requirements.txt` non chiede** (strumenti
   di sviluppo, `langchain`, `langchain_community`): i vincoli non
   aggiungono pacchetti, quindi restano fuori. Giusto così.
5. **Pacchetti solo sorgente** (per esempio `pypika`, dipendenza di
   chromadb): per leggerne i metadati uv può aver bisogno di un Python
   3.14 e scaricarne uno. Da vedere.
6. **Impronte**: le impronte nel file sono quelle dei file Linux, diverse
   da quelle di Windows per costruzione.

**Come si controlla che le versioni coincidano con il `.venv`**

```powershell
function Read-Versioni($file) {
    $h = @{}
    Get-Content $file | ForEach-Object {
        if ($_ -match '^\s*([A-Za-z0-9_.\-]+)==([^\s;\\]+)') {
            $h[($matches[1].ToLower() -replace '[_.]', '-')] = $matches[2]
        }
    }
    $h
}
$venv  = Read-Versioni ..\dati-grezzi\docker\venv-freeze.txt
$linux = Read-Versioni docker\requisiti-linux-py314.txt
foreach ($n in ($linux.Keys | Sort-Object)) {
    if (-not $venv.ContainsKey($n)) { "SOLO LINUX  $n==$($linux[$n])" }
    elseif ($venv[$n] -ne $linux[$n]) { "DIVERSO     $n  venv $($venv[$n])  linux $($linux[$n])" }
}
Select-String -Path docker\requisiti-linux-py314.txt -Pattern '^torch'
```

- **Atteso**: nessuna riga `DIVERSO`; poche righe `SOLO LINUX` (punto 3);
  la riga di torch con l'indirizzo della 2.15.0+cpu.
- **Una riga `DIVERSO`**: non dovrebbe esistere, perché i vincoli la
  vietano (uv fallirebbe prima). Se c'è, ci si ferma e la si riporta.
- **uv fallisce** per un vincolo impossibile su Linux o 3.14 (punto 2):
  ci si ferma; per ciascun pacchetto decidi tu se allentarne il vincolo,
  e lo si scrive accanto.
- **Righe `SOLO LINUX`**: si elencano nel registro del giro 2; se una
  tocca il calcolo (torch, numpy, transformers, tokenizers,
  sentence-transformers, rank-bm25, scipy) ci si ferma.

**Dopo la costruzione**, lo stesso confronto tra il file e il `pip
freeze` dell'immagine (sezione 15, passo 5): atteso identico, torch
compreso (`torch==2.15.0+cpu`).

**Come lo usa il Dockerfile.** `docker/Dockerfile.ambiente` copia
`docker/requisiti-linux-py314.txt` e lancia `pip install --no-deps
--require-hashes -r` sul file, poi `pip check`. Nessun uv dentro
l'immagine: uv serve solo a scrivere il file sul PC. Con `--no-deps`
entra solo ciò che è nel file; con `--require-hashes` un file diverso da
quello fissato ferma la costruzione; `pip check` dice se il file è
completo.

**Rete**: il passo c interroga PyPI e scarica almeno i metadati della
ruota di torch (forse la ruota intera, circa 200 MiB).

---

## 15. Giro 2: i comandi, in ordine, con il risultato atteso

Li lanci tu, in PowerShell, con il via. Le cartelle: la copia di lavoro
di `main` (qui "radice") e una worktree del ramo `prova-fermata-5`
accanto al progetto, `..\abetone-rag-immagine`; da entrambe
`..\dati-grezzi` è la stessa cartella. I file di domande della misura
degli ordini li scegli e li confronti tu (sono della metà di controllo):
qui sotto `<FILE49>` e `<FILE98>`.

**Passo 0. Prima del giro 2**: il commit del giro 1 su `main`.

**Passo 1. Docker e uv** (radice; nessuna rete)

```powershell
docker info --format "{{.Architecture}} {{.OSType}} {{.MemTotal}}"
uv --version
uv pip compile --help
New-Item -ItemType Directory -Force ..\dati-grezzi\docker
```

Atteso: `x86_64 linux` e una memoria di almeno 6 GB (6442450944 byte);
se meno, si alza la memoria di WSL prima di andare avanti. Nell'aiuto di
uv devono esserci `--constraint`, `--python-version`, `--python-platform`
(con il valore `x86_64-manylinux_2_28`) e `--generate-hashes`; se un nome
è diverso, ci si ferma e si corregge questa sezione.

**Passo 2. Cartella dei modelli** (radice; nessuna rete). `robocopy`
segue i collegamenti simbolici della cache e copia i file veri; la
cartella `blobs` resta fuori.

```powershell
$cache = "$env:USERPROFILE\.cache\huggingface\hub"
$m1 = "models--sentence-transformers--paraphrase-multilingual-MiniLM-L12-v2"
$m2 = "models--osiria--minilm-l12-h384-italian-cross-encoder"
robocopy "$cache\$m1" "..\dati-grezzi\docker\modelli\$m1" /E /XD blobs
robocopy "$cache\$m2" "..\dati-grezzi\docker\modelli\$m2" /E /XD blobs
Get-ChildItem -Recurse ..\dati-grezzi\docker\modelli | Where-Object { $_.LinkType }
(Get-FileHash "..\dati-grezzi\docker\modelli\$m1\snapshots\e8f8c211226b894fcb81acc59f3b34ba3efd5f42\model.safetensors").Hash
(Get-FileHash "..\dati-grezzi\docker\modelli\$m2\snapshots\93b6993d59559da31b64bcc7bbb74ac1f7cda4b8\model.safetensors").Hash
```

Atteso: `robocopy` con codice 1 (file copiati); nessun collegamento
elencato; le due impronte uguali ai nomi dei blob della cache,
`EAA086F0FFEE582AEB45B36E34CDD1FE2D6DE2BEF61F8A559A1BBC9BD955917B` e
`43950684FD61D98667399BA3D3148A2BAA92FB3C1C6978E65637AC15A42D5046`;
dimensione della cartella circa 590 MB. Una sola cartella in `snapshots`
per modello (le revisioni fissate), con `refs\main` e, per il primo,
`.no_exist`.

**Passo 3. Versioni fissate** (radice; rete: PyPI): i comandi a, b, c e
il confronto della sezione 14. Atteso: `Resolved N packages`, circa
130-150; nessuna riga `DIVERSO`. Il file `docker/requisiti-linux-py314.txt`
va poi nel commit del giro 2.

**Corretto al giro 2**: il comando c ha bisogno di `--system-certs`
(sezione 16.2).

**Passo 4. La base fissata per impronta** (rete: Docker Hub)

```powershell
docker pull python:3.14-slim
docker image inspect python:3.14-slim --format "{{index .RepoDigests 0}}"
docker run --rm python:3.14-slim python --version
```

Atteso: `python@sha256:…` e `Python 3.14.N`. L'impronta va in `ARG BASE`
di `docker/Dockerfile.ambiente`, nella forma `python:3.14.N-slim@sha256:…`
(modifica del giro 2).

**Passo 5. Strato pesante** (radice; rete: pacchetti, circa 1 GB)

```powershell
docker build -f docker/Dockerfile.ambiente --build-context modelli=..\dati-grezzi\docker\modelli -t abetone-ambiente:1 .
docker image ls abetone-ambiente:1
docker run --rm abetone-ambiente:1 python --version
docker run --rm abetone-ambiente:1 pip freeze | Out-File -Encoding ascii ..\dati-grezzi\docker\ambiente-freeze.txt
docker run --rm -e TZ=Europe/Rome abetone-ambiente:1 date
docker run --rm abetone-ambiente:1 python -c "import zoneinfo; print(zoneinfo.ZoneInfo('Europe/Rome'))"
docker run --rm --network none abetone-ambiente:1 python -c "import torch; print(torch.__version__, torch.get_num_threads())"
docker run --rm --network none abetone-ambiente:1 python -c "from sentence_transformers import SentenceTransformer, CrossEncoder; SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2', revision='e8f8c211226b894fcb81acc59f3b34ba3efd5f42'); CrossEncoder('osiria/minilm-l12-h384-italian-cross-encoder', revision='93b6993d59559da31b64bcc7bbb74ac1f7cda4b8'); print('modelli ok')"
```

Atteso: nel registro della costruzione il contesto principale piccolo
(pochi KB: solo il file delle versioni) e quello dei modelli circa 590
MB; `No broken requirements found.`; immagine di circa 2,2-2,7 GB;
`Python 3.14.N`; il confronto della sezione 14 tra il file e
`ambiente-freeze.txt` identico, con `torch==2.15.0+cpu`; `date` con `CET`
(se dice `UTC`, mancano i dati dei fusi nell'immagine: ci si ferma, la
correzione è aggiungere `tzdata` allo strato pesante); `Europe/Rome`;
`2.15.0+cpu` e un numero di thread pari ai processori visti; `modelli
ok` senza rete.

**Corretto al giro 2**: lo strato pesante si costruisce senza rete, con
le ruote scaricate prima sul PC e montate (`--build-context ruote=…`,
`--network none`); comandi in sezione 16.2.

**Passo 6. Strato sottile, dal ramo** (worktree; nessuna rete)

```powershell
git worktree add ..\abetone-rag-immagine prova-fermata-5
Set-Location ..\abetone-rag-immagine
git merge main
$commit = git rev-parse --short HEAD
docker build -f docker/Dockerfile --build-arg AMBIENTE=abetone-ambiente:1 -t "abetone-prova:$commit" .
git show HEAD:src/config.py | Select-String "^(ORDINE_C_LR|MOTORE_SU_POSTGRES|FILTRO_PER_BANDO|SPOSTAMENTI_VICINI|AVVISO_PROTOTIPO|DIAGNOSI_ONLINE|PROVA_ORDINI|SELEZIONE_BANDI|FILTRO_SUI_GEMELLI)"
```

Atteso: merge senza conflitti (porta `docker/` e il codice della tappa 7,
spento); costruzione in pochi secondi, contesto di pochi MB; gli
interruttori del ramo: `ORDINE_C_LR`, `MOTORE_SU_POSTGRES`,
`FILTRO_PER_BANDO`, `AVVISO_PROTOTIPO`, `DIAGNOSI_ONLINE` a `True`,
vicini `(-1, 1)`, `PROVA_ORDINI`, `SELEZIONE_BANDI` e
`FILTRO_SUI_GEMELLI` a `False`. Se il merge ha conflitti ci si ferma. Il
merge resta in locale finché non decidi il push.

**Passo 7. C0, contenuto dell'immagine** (worktree; nessuna rete)

```powershell
docker run --rm "abetone-prova:$commit" find /app -type f | Sort-Object | Out-File -Encoding ascii ..\dati-grezzi\docker\c0-immagine.txt
git ls-files app src scripts data/processed data/db/comune.sqlite .streamlit/config.toml | ForEach-Object { "/app/$_" } | Sort-Object | Out-File -Encoding ascii ..\dati-grezzi\docker\c0-attesi.txt
Compare-Object (Get-Content ..\dati-grezzi\docker\c0-immagine.txt) (Get-Content ..\dati-grezzi\docker\c0-attesi.txt)
docker run --rm "abetone-prova:$commit" sh -c "find / -xdev \( -name .env -o -name secrets.toml -o -name chroma.sqlite3 -o -name prove.py -o -name supabase_conn.py -o -name .git -o -name contesti_avvisi.jsonl \) 2>/dev/null"
```

Atteso: `Compare-Object` non stampa niente; la ricerca non stampa niente.
Altrimenti: stop (C0), si corregge l'esclusione, l'immagine non esce
dal PC.

**Passo 8. SQLite ricreato dai CSV** (worktree; nessuna rete). In un
contenitore che si butta alla fine, come amministratore:

```powershell
docker run --rm -it --user root --network none -e ANTHROPIC_API_KEY=non-usata "abetone-prova:$commit" sh
```

Dentro il contenitore:

```sh
cp data/db/comune.sqlite /tmp/originale.sqlite
rm data/db/comune.sqlite
python -m scripts.tutorial.step4_crea_db
python -c "import sqlite3, hashlib; f = lambda p: hashlib.sha256('\n'.join(sqlite3.connect(p).iterdump()).encode()).hexdigest(); print(f('/tmp/originale.sqlite')); print(f('data/db/comune.sqlite'))"
exit
```

Atteso: il riepilogo di `step4_crea_db` e **due impronte uguali**.
Diverse: **stop** (decisione 2); la fonte di verità sono i CSV, e si
guarda dove differiscono prima di qualunque altra cosa.

**Passo 9. C1a, ordini senza rete su una copia del Chroma** (radice per
la copia, poi worktree). La copia la fai tu con nessun programma che
tenga aperto il Chroma; il contenitore vede solo la copia, in sola
lettura, e lo script la copia ancora in una cartella temporanea prima di
aprirla.

```powershell
robocopy data\db\chroma ..\dati-grezzi\docker\chroma-copia /E
Copy-Item data\db\contesti_avvisi.jsonl ..\dati-grezzi\docker\contesti-copia.jsonl
```

Poi, dalla worktree:

```powershell
$dg = (Resolve-Path ..\dati-grezzi).Path
docker run --rm --network none -e ANTHROPIC_API_KEY=non-usata `
    --mount "type=bind,source=$dg\docker\chroma-copia,target=/app/data/db/chroma,readonly" `
    --mount "type=bind,source=$dg\docker\contesti-copia.jsonl,target=/app/data/db/contesti_avvisi.jsonl,readonly" `
    --mount "type=bind,source=$dg\prova\19e\fermata-5,target=/domande,readonly" `
    "abetone-prova:$commit" python -m scripts.diagnostica.impronte_ordini --domande /domande/<FILE49> --archivio chroma |
    Out-File -Encoding utf8 $dg\docker\c1a-49.txt
```

e lo stesso con `<FILE98>` in `c1a-98.txt`. Atteso: impronta complessiva
`0f6997a65dfb5c80` per le 49 e `2eaa3c0460c60204` per le 98; per le 98,
il confronto riga per riga con le impronte per domanda del PC senza
differenze. Tempo: decine di minuti per file (sul PC oltre due ore per
quattro calcoli). Diverse: stop (C1a).

**Passo 10. L'app** (radice; rete solo se fai una domanda, e non la fai
in questo giro). Il file `..\dati-grezzi\docker\prova.env` si scrive da
`docker/prova.env.esempio`, con `connect_timeout=10` in `DATABASE_URL`.

```powershell
$env:IMMAGINE = "abetone-prova:$commit"
docker compose -f docker/compose.yaml up -d
docker compose -f docker/compose.yaml ps
docker port abetone-prova
docker stats --no-stream abetone-prova
```

Atteso: dopo circa 30 s lo stato `healthy`; porta `8501/tcp ->
127.0.0.1:8501`; limite di memoria `4GiB`. Su `http://localhost:8501`:
titolo, riga di avviso del prototipo, barra laterale con "Vector store:
Postgres", il modello e l'impronta `03472bc0`. Non si preme "Chiedi"
(costerebbe il modello).

**Passo 11. C1b e C2, con Postgres** (worktree; rete; legge
`chunk_motore` in sola lettura)

```powershell
docker run --rm --env-file $dg\docker\prova.env `
    --mount "type=bind,source=$dg\prova\19e\fermata-5,target=/domande,readonly" `
    "abetone-prova:$commit" python -m scripts.diagnostica.impronte_ordini --domande /domande/<FILE49> --archivio postgres |
    Out-File -Encoding utf8 $dg\docker\c1b-49.txt
docker run --rm --env-file $dg\docker\prova.env "abetone-prova:$commit" python -c "import logging; logging.basicConfig(level=logging.INFO); from src.motore import ArchivioPostgres, carica_motore; carica_motore(archivio=ArchivioPostgres(), solo_locale=True)"
```

Atteso: le stesse impronte di C1a (e lo stesso con `<FILE98>`); nel
registro `motore c-LR: 1187 frammenti, 835 contesti, caricato in N s`.
In locale N è solo descrittivo (WSL non è il server). C1a passa e C1b no:
stop, la causa è l'archivio o la connessione.

**Passo 12. C5, guasti** (worktree; nessun modello). (a) Postgres che
non risponde: un contenitore a parte con una chiave finta e un indirizzo
di documentazione non instradabile (192.0.2.1, riservato agli esempi), su
un'altra porta:

```powershell
docker run --rm -d --name c5 -p 127.0.0.1:8502:8501 -e ANTHROPIC_API_KEY=non-usata -e "DATABASE_URL=postgresql://prova@192.0.2.1:5432/prova?connect_timeout=10" "abetone-prova:$commit"
```

Su `http://localhost:8502` una domanda qualunque e "Chiedi": il motore
si carica prima del modello e fallisce sulla connessione, quindi il
modello non viene chiamato. Atteso: entro circa 15 s la riga "Il
servizio non è disponibile in questo momento…", pagina viva. Poi `docker
stop c5`.

(b) Processo che muore:

```powershell
docker exec abetone-prova sh -c "kill 1"
docker inspect -f "{{.RestartCount}} {{.State.Status}}" abetone-prova
```

Atteso: dopo qualche secondo `1 running`, poi di nuovo `healthy`.

**Passo 13. Chiusura del giro 2**

```powershell
docker compose -f docker/compose.yaml down
docker image inspect abetone-ambiente:1 "abetone-prova:$commit" --format "{{.Id}} {{.Size}}"
```

Le impronte delle due immagini, `pip freeze`, le uscite di C0, C1a, C1b
e i tempi vanno in `..\dati-grezzi\docker\`; nel piano solo i numeri. La
worktree si toglie con `git worktree remove ..\abetone-rag-immagine` dopo
il giro (il merge resta sul ramo locale).

**Che cosa usa la rete in questo giro**: passi 3, 4, 5 (PyPI, Docker
Hub, l'indirizzo di torch) e 11 (Postgres). **Che cosa legge Postgres**:
solo il passo 11, `chunk_motore` in sola lettura. **Modello**: mai.

---

## 16. Giro 2 (09/12/2026): esiti

Giro 2 di 4, in locale, con il via di chi mantiene il progetto. Comandi
lanciati da Claude Code; l'unione di `main` nel ramo l'ha fatta chi
mantiene il progetto (fermata F3), e così il controllo a vista della
pagina. Nessuna chiamata al modello, nessun "Chiedi"; Postgres letto solo
al passo 11, `chunk_motore`; Chroma vero solo copiato, mai aperto né
montato; nessun commit. Uscite, registri, ruote, modelli e copia del
Chroma in `..\dati-grezzi\docker\`; qui solo i numeri.

### 16.1 Esiti per passo

| Passo | Atteso | Ottenuto |
|---|---|---|
| 1 | `x86_64 linux`, almeno 6 GB; opzioni di uv | Docker Desktop 29.6.1 (era spento, avviato): `x86_64 linux`, 8.246.669.312 byte, 12 processori. uv 0.13.12: l'aiuto chiama `--constraints` l'opzione, `--constraint` è accettato; `--python-version`, `--python-platform` con `x86_64-manylinux_2_28`, `--generate-hashes` ci sono |
| 2 | robocopy 1, nessun collegamento, due impronte, circa 590 MB | come atteso: 586,3 MB, impronte `EAA086F0…917B` e `43950684…5D046`, una revisione per modello, `refs/main`, `.no_exist` |
| 3 | circa 130-150 pacchetti, nessun `DIVERSO` | **scostamento 1** (16.2): serve `--system-certs`. `Resolved 133 packages`; nessun `DIVERSO`; una riga `SOLO LINUX`, `uvloop==0.24.0` (via `uvicorn`, via chromadb e streamlit), fuori dal calcolo. Torch con l'indirizzo della 2.15.0+cpu e `--hash`. Per i metadati uv ha scaricato un Python 3.14.10 gestito |
| 4 | `python@sha256:…`, Python 3.14.N | `python:3.14-slim` era la 3.14.11 (`sha256:38252129…0e58`); esiste `3.14.10-slim`, la patch di Streamlit (sezione 4): approvata e fissata, `python:3.14.10-slim@sha256:f57c4c23b985d95deea5bc5249e2f9c8a512b4cc9d5d3fd31900cbd2f5f0a604`. Debian 13, glibc 2.41, dati dei fusi presenti |
| 5 | costruzione riuscita, `No broken requirements found.`, freeze identico | dopo le correzioni di 16.2: costruzione **senza rete** in 248 s, `No broken requirements found.`. `abetone-ambiente:1` = `sha256:e48f89f66fab5835c7b94b3ebc0b2ad918a7eb83656d78f9783202fb77f21ba2`. Freeze identico al file (133 pacchetti, `torch==2.15.0+cpu`). Python 3.14.10; `date` con `CET`; `Europe/Rome`; `modelli ok` senza rete. torch: 6 thread su 12 processori visti (i core fisici, non i processori) |
| 6 | merge pulito, pochi secondi, interruttori del ramo | merge fatto da chi mantiene il progetto: `1335d5e`, albero `dcdf92eaf1e20fa924e36a72f9449a04ef74abd0`, uguale a quello previsto con `git merge-tree`. Costruzione in 16 s senza rete, contesto 2,86 MB; interruttori esattamente come atteso |
| 7 (C0) | nessuna differenza, nessun file proibito | 123 file nell'immagine, 123 attesi, nessuna differenza; nessun file proibito. In più: i valori di `ANTHROPIC_API_KEY`, `DATABASE_URL` e della sua password e del suo host cercati come byte in tutto il filesystem dell'immagine (2.867.638.784 byte), nella configurazione e nella storia degli strati: **0**; controllo positivo sul file `.env`: trovati. Rifatto dopo la correzione del passo 10: uguale |
| 8 (F4) | due impronte uguali | `cdeed3bf433a1224c44df2722b3f18a03526cffb4cb7a587127356f73c20850f` per tutti e due; righe uguali in tutte le 14 tabelle. Rifatto dopo la correzione del passo 10: uguale. **Il SQLite tracciato coincide con quello ricreato dai CSV** (punto aperto della sezione 10) |
| 9 (C1a) | `0f6997a65dfb5c80` (49), `2eaa3c0460c60204` (98); 98 riga per riga | **passa**: le due impronte complessive identiche; **0 righe diverse** su 49 e su 98 rispetto alle impronte per domanda del PC (Chroma). 699 s e 1.244 s |
| 10 | `healthy` dopo circa 30 s, porta locale, 4 GiB; pagina | **scostamento 2** (16.3): Streamlit chiedeva l'indirizzo pubblico a un servizio esterno all'avvio; corretto. Dopo la correzione: `healthy` dopo 8 s (20 s alla prima accensione), `127.0.0.1:8501`, 4 GiB, riavvio `unless-stopped`, registri 10 MB × 3, utente `app`, 49-57 MiB a riposo. Controllo a vista (chi mantiene il progetto): titolo, avviso del prototipo, barra laterale con Postgres, modello e impronta `03472bc0`; nessun tasto di selezione |
| 11 (C1b, C2) | le impronte di C1a; `1187 frammenti, 835 contesti` | **passa**: `0f6997a65dfb5c80` e `2eaa3c0460c60204`; **0 righe diverse** dalle impronte Postgres del PC e da C1a, su 49 e su 98. 635 s e 1.464 s. Motore da Postgres: `1187 frammenti, 835 contesti, caricato in 17.3 s` (contenitore intero 25 s) |
| 12a (C5) | "servizio non disponibile" entro 15 s | fatto da riga di comando, non dalla pagina (decisione del 09/12/2026, 16.4): `psycopg.OperationalError` dopo **11,6 s** con `connect_timeout=10`, ed è tra gli `ERRORI_SERVIZIO` di `app/app.py`: la pagina mostrerebbe la riga "servizio non disponibile". **Passa** |
| 12b (C5) | `1 running`, poi `healthy` | `kill 1`: `1 running`, `healthy` dopo circa 9 s. **Passa** |
| 13 | `compose down`, impronte | spento. Registri dell'app e tutte le uscite in `..\dati-grezzi\docker\`: 0 occorrenze di chiavi e indirizzo del database |

Immagini (`docker image inspect`, `Id` e dimensione compressa):

| Immagine | Id | Compressa | Scompattata |
|---|---|---|---|
| `abetone-ambiente:1` | `sha256:e48f89f6…1ba2` | 1.214.037.226 byte (1,21 GB) | 2.842 MB (`du` del filesystem): ambiente Python 2.131 MB (di cui torch 817 MB), modelli 587 MB; poco sopra la stima di 2,2-2,7 GB |
| `abetone-prova:1335d5e-locale` | `sha256:dba71386…53ba` | 1.214.724.264 byte | lo strato sottile aggiunge circa 0,7 MB compressi |
| `abetone-prova:1335d5e` | `sha256:c00a2c15…acbe` | | **da non usare**: Dockerfile senza la correzione del passo 10 |

Docker Desktop mostra 4,2 GB di "disk usage" per ciascuna: somma gli
strati compressi e quelli scompattati, e sono gli stessi strati.

### 16.2 Le ruote e le versioni: comandi che hanno funzionato

**Causa dei due scostamenti di rete.** Sul PC un antivirus ispeziona le
connessioni HTTPS con una sua autorità, installata solo nell'archivio
dei certificati di Windows. uv (con i suoi certificati) e pip dentro la
costruzione (con quelli di Debian) non la riconoscono:
`invalid peer certificate: UnknownIssuer` e `CERTIFICATE_VERIFY_FAILED`.
Non è un blocco dei siti. Decisioni del 09/12/2026: l'antivirus non si
tocca, nessun certificato entra nella costruzione, la verifica dei
certificati non si spegne mai.

**Passo 3, versioni fissate** (radice; rete: PyPI, l'indirizzo di torch,
il Python gestito di uv). `--system-certs` fa usare a uv l'archivio dei
certificati di Windows (approvato):

```powershell
uv pip compile requirements.txt --constraint ..\dati-grezzi\docker\vincoli-venv.txt --python-version 3.14 --python-platform x86_64-manylinux_2_28 --generate-hashes --system-certs --output-file docker\requisiti-linux-py314.txt
```

**Passo 5a, le ruote sul PC** (radice; rete: PyPI e l'indirizzo di
torch). pip 25.3 usa già l'archivio di sistema: nessun certificato in
più. In una riga:

```powershell
$pl = @(); foreach ($v in 28..5) { $pl += "--platform"; $pl += "manylinux_2_$($v)_x86_64" }; $pl += "--platform","manylinux2014_x86_64","--platform","manylinux2010_x86_64","--platform","manylinux1_x86_64"
.venv\Scripts\python.exe -m pip download --disable-pip-version-check --no-deps --require-hashes --only-binary=:all: @pl --python-version 3.14 --implementation cp --abi cp314 --abi abi3 --abi none -r docker\requisiti-linux-py314.txt -d ..\dati-grezzi\docker\ruote
```

Esito: 133 ruote, 464,9 MB, nessun pacchetto solo sorgente (pypika 0.51.1
ha una ruota). Perché ciascuna opzione:

- `--require-hashes`: ogni file scaricato deve avere un'impronta del
  file delle versioni;
- `--only-binary=:all:`: nessun sorgente da compilare; un pacchetto solo
  sorgente fermerebbe lo scarico (decisione: in quel caso ci si ferma e
  si chiede);
- `--abi cp314 --abi abi3 --abi none`: con il solo `cp314` pip scarta le
  ruote `abi3`, e chromadb 1.5.9 su Linux esiste solo come
  `cp39-abi3-manylinux_2_17_x86_64` (primo tentativo fallito: `No
  matching distribution found for chromadb==1.5.9`); `none` per le ruote
  in puro Python;
- l'elenco delle etichette manylinux dalla 2_28 alla 2_5 più le tre
  storiche: con la sola `manylinux_2_28_x86_64` pip 25.3 non accetta le
  ruote con etichette più vecchie (secondo tentativo fallito, ancora su
  chromadb), mentre uv sì. Tutte sono installabili con la glibc 2.41
  dell'immagine.

**Passo 5b, lo strato pesante senza rete** (radice):

```powershell
docker build --network none -f docker/Dockerfile.ambiente --build-context modelli=..\dati-grezzi\docker\modelli --build-context ruote=..\dati-grezzi\docker\ruote -t abetone-ambiente:1 .
```

`docker/Dockerfile.ambiente` monta le ruote solo per il passo
dell'installazione (`RUN --mount=type=bind,from=ruote`): non restano
nell'immagine. `--no-index --find-links`: pip non cerca altrove. La
rete serve solo a BuildKit per l'immagine del frontend
(`docker/dockerfile:1`) e per la base, se non è già sul PC.

**La riga di torch.** uv la scrive come indirizzo diretto
(`torch @ https://…whl#sha256=…`), e per un indirizzo diretto pip va in
rete anche con `--no-index` (terzo tentativo fallito, questa volta con
la rete spenta: `NameResolutionError`). Correzione approvata: nella
costruzione si fa una copia locale del file in cui quella sola riga
diventa `torch==2.15.0+cpu`, con la stessa riga `--hash=sha256:f089c949…a723`
sotto; un `grep` ferma la costruzione se la sostituzione non è avvenuta.
Il file `docker/requisiti-linux-py314.txt` resta l'uscita di uv. Provata
prima a secco (`pip install --dry-run --no-index`, senza rete): 133
pacchetti trovati.

### 16.3 La connessione di Streamlit all'avvio

Con `server.headless` attivo, `server.address` a `0.0.0.0` e
`browser.serverAddress` non impostato, Streamlit chiede l'indirizzo
pubblico a `checkip.amazonaws.com` (1 s di attesa) per stamparlo
all'avvio, e lo stesso nel controllo dell'origine dei WebSocket quando
il browser arriva da un nome che non è `localhost`. Visto nel registro
della prima accensione (riga "External URL"); l'app è stata spenta
subito. Correzione approvata: `STREAMLIT_BROWSER_SERVER_ADDRESS=localhost`
nell'`ENV` di `docker/Dockerfile`. Dopo la correzione: all'avvio il
registro dice solo `URL: http://localhost:8501` (nessuna riga "External
URL", e nel codice di Streamlit la richiesta sta solo in quel ramo);
nella tabella delle connessioni del contenitore 0 indirizzi remoti non
locali; lo stesso dopo il riavvio del passo 12b.

**Allineamento senza commit in questo giro.** Il Dockerfile corretto sta
nella copia di lavoro di `main`; la cartella del ramo
(`..\abetone-rag-immagine`, a `1335d5e`) non è stata toccata. L'immagine
si è costruita con il contesto del ramo e il Dockerfile di `main`
(`docker build -f ..\abetone-rag\docker\Dockerfile …`), etichetta
`abetone-prova:1335d5e-locale`; il file di esclusione letto è quello
accanto a quel Dockerfile, uguale a quello del ramo a meno dei fine
riga. Dopo il commit su `main` e la seconda unione nel ramo, l'immagine
per il server si ricostruisce dal commit nuovo (16.7).

### 16.4 Il passo 12a da riga di comando

Decisione del 09/12/2026: nella pagina non si preme "Chiedi". La prova
si è fatta in un contenitore a parte, con una chiave finta e
`DATABASE_URL` verso 192.0.2.1 (indirizzo di documentazione, non
instradabile) con `connect_timeout=10`: `carica_motore` con
`ArchivioPostgres`, lo stesso che la pagina chiama alla prima domanda.
Importazione 7,3 s (fuori dal conteggio), poi `psycopg.OperationalError`
dopo 11,6 s, compresa in `ERRORI_SERVIZIO`. Che la pagina mostri la riga
lo dice il codice (`ERRORI_SERVIZIO`), non una prova nella pagina.

### 16.5 Tempi: che cosa costa una domanda

Lo script delle impronte calcola per ogni domanda **due** ordini, A (il
percorso dell'app: 30 candidati e riordino) e B (nel bando: 30
candidati e riordino), più il caricamento del motore una volta: i 13-15
s a domanda di C1a e C1b sono A+B. Misura a parte, senza rete e senza
modello, con 10 domande scritte per la misura (fuori da ogni insieme di
prova), sulla copia del Chroma; mediane per domanda, secondo giro:

| | contenitore, 12 processori | contenitore, 4 processori (`--cpuset-cpus=0-3`) | PC, fuori dal contenitore |
|---|---|---|---|
| thread di torch | 6 | 4 | 6 |
| importazione torch e sentence-transformers | 8,9 s | 11,7 s | 50,3 s (primo avvio, dischi di Windows) |
| caricamento del motore (archivio, BM25, due modelli) | 5,1 s | 5,7 s | 6,1 s |
| ricerca dei 30 candidati | 0,05 s | 0,03 s | 0,05 s |
| riordino di 30 coppie | 7,96 s | 7,02 s | 7,19 s |
| ordine A (= una domanda dell'app, senza modello) | 8,01 s | 7,05 s | 7,25 s |
| A+B (= una domanda della misura degli ordini) | 16,13 s | 13,88 s | 14,18 s |

- **Quasi tutto il tempo è il riordino.** La ricerca costa centesimi di
  secondo.
- **Il contenitore non rallenta**: il PC fuori dal contenitore dà gli
  stessi tempi. Il riordino è più lento che su Streamlit (2,5-2,9 s per
  30 coppie in `docs/prova-memoria.md`, 3,76 s di mediana del recupero
  nella fermata 5) perché il processore di questo PC è più lento di
  quello di Streamlit, non per Docker.
- **Più thread non aiutano qui**: 4 processori non sono più lenti di 12
  (il primo giro a 4 processori: 8,96 s di riordino; il secondo: 7,02 s).
- **Per il server con 4 processori condivisi**: il tempo di una domanda
  dipende dalla velocità del singolo processore, non dal numero. Su un
  processore come quello di Streamlit ci si aspetta 3-4 s di recupero;
  su uno come questo PC circa 7-8 s, vicino alla soglia di 10 s di C4;
  con processori condivisi e "rubati" può superarla. Si sa solo
  misurando sul server (C4, giro 3).
- C2 (ii) in locale: motore da Postgres in 17,3 s (lettura di
  `chunk_motore` compresa). Descrittivo: WSL non è il server.
- Memoria: in locale solo a riposo (49-57 MiB, limite 4 GiB attivo);
  la memoria vera si misura con C3 sul server.

### 16.6 Che cosa non è andato come previsto

1. Docker Desktop spento all'inizio: avviato.
2. Certificati: uv con `--system-certs`; pip dentro la costruzione non
   può scaricare, da cui le ruote sul PC (16.2).
3. Tre tentativi falliti per le ruote e la costruzione (16.2): `abi3`,
   etichette manylinux, riga di torch. Ogni correzione approvata prima.
4. Streamlit chiedeva l'indirizzo pubblico all'avvio (16.3): una
   connessione non prevista, una volta. Corretta.
5. Dimensione dello strato pesante 2,84 GB scompattata, poco sopra la
   stima.
6. torch usa i core fisici (6), non i processori visti (12).
7. La worktree è estratta con `core.autocrlf=true`: i file di testo
   dell'immagine (Python, CSV) hanno fine riga CRLF, come nella copia
   di lavoro del PC da cui vengono le misure; il SQLite ricreato è
   identico, le impronte degli ordini anche.
8. I contenitori usa e getta (script, SQLite) risultano `unhealthy`: il
   controllo di salute dell'immagine cerca Streamlit, che lì non gira.
   Non conta.

### 16.7 Che cosa serve per il giro 3 (server)

- **Da chi mantiene il progetto**: fornitore e server (x86_64, circa 8
  GB), accesso SSH con chiave, firewall (SSH, 80, 443), Docker Engine,
  proxy con HTTPS e password (decisioni 4 e 5), il file di ambiente sul
  server leggibile solo dall'utente che avvia il contenitore, con la
  chiave vera di Anthropic e l'indirizzo di Postgres (con
  `connect_timeout=10`; IPv6 o pooler, sezione 5).
- **`STREAMLIT_BROWSER_SERVER_ADDRESS`** sul server: il nome pubblico
  con cui il browser arriva (dal file di ambiente), al posto di
  `localhost`. Senza, il controllo dell'origine dei WebSocket rifà la
  richiesta dell'indirizzo pubblico (16.3).
- **Immagine da portare**: commit su `main` dei file di questo giro,
  seconda unione di `main` nel ramo, poi lo strato sottile ricostruito
  dal commit nuovo (etichetta con il commit, senza `-locale`); lo strato
  pesante resta `abetone-ambiente:1`, lo stesso misurato da C1a e C1b.
  Trasferimento con `docker save` dei due strati (circa 1,2 GB
  compressi).
- **Misure sul server**: C1c (49 e 98, riga per riga), C2, C6, poi C3 e
  C4 con il modello (circa 1,05 $). C4 è quella a rischio (16.5).
- La cartella delle ruote e quella dei modelli in `..\dati-grezzi\docker\`
  si conservano: con quelle lo strato pesante si rifà senza rete.

(11/12/2026) **Superata in parte dalla sezione 17**: l'immagine si
costruisce da `main` (giro F1), non dal ramo; il giro 3 non apre porte
(niente proxy, password, dominio né C6: 17.7); C1c sulle 49 e 98 della
metà di controllo è sostituita da R2 sulle 21 domande della taratura
(17.6); `STREAMLIT_BROWSER_SERVER_ADDRESS` resta `localhost`, giusto con
l'inoltro SSH (17.4).
(11/12/2026) Resta `localhost` anche con il nome pubblico: in Streamlit
1.63.0 il WebSocket con `Origin` uguale all'`Host` inoltrato si accetta
prima della lista degli indirizzi (18.5).

---

## 17. Giro 3: l'app sul server (proposta dell'11/12/2026)

**Approvata l'11/12/2026** da chi mantiene il progetto, con le
decisioni e le aggiunte di 17.13; il commit del piano (`7957ce0`) l'ha
fatto chi mantiene il progetto. Il testo qui sotto è quello della
proposta; le correzioni portano "Corretto dopo l'approvazione".

**PROPOSTA da approvare.** Scritta da Claude Code l'11/12/2026, giro di
sola proposta: nessun codice, nessuna rete, nessun Postgres, nessun
collegamento al server, nessun comando docker, nessuna chiamata al
modello. Stato: `main` a `627c3cc`, pulito; pytest 2504 passed, 3
deselected, 2 xfailed; ruff 11.

Letti: questo piano (sezioni 0-16), `docs/piano-verso-la-demo.md`
(decisioni del 10/12, parti E e F con F.7, A.9.14), i file di `docker/`,
`src/config.py` (variabili lette), `src/motore.py` (`connetti_postgres`),
`src/registro_domande.py` (`commit_del_codice`, `connetti_registro`,
`configurazione`), `app/app.py` (`versioni_all_avvio`),
`scripts/diagnostica/impronte_ordini.py` (solo il codice), `docs/coda.md`
("Piano Docker, giro 1", "Giro A4 del carico"), l'indice (righe 85, 110,
113, 127-133), `docs/piano-passo-20.md` (`COMMIT_APP`). Calcolato sul PC
lo sha256 di `data/db/comune.sqlite` (lettura di un file, 17.2).

**Segnaposti.** `<server>`: l'indirizzo del server, o il nome che gli dai
nel file `~/.ssh/config` del PC; `<utente>`: l'utente non root;
`<commit>`: il commit corto di `main` da cui si costruisce lo strato
sottile, `<commit-lungo>` il suo commit intero; `<ruolo_lettura>` come in
A.9.14 del piano verso la demo. I valori veri stanno solo nei comandi e
nei file del server, mai in un file del repository.

### 17.0 Che cosa è cambiato dal giro 2

1. **Giro F1** (10/12): l'immagine si costruisce da `main`; gli
   interruttori li sceglie `RAG_PROFILO`, che passa `docker/compose.yaml`
   (predefinito `prova`). L'immagine `abetone-prova:1335d5e-locale` del
   giro 2 è del ramo prima di F1: non va al server. Lo strato pesante
   `abetone-ambiente:1` resta lo stesso.
2. **Archivio** (giro A4, 11/12): `chunk_motore` ha 1.958 righe,
   `impronta_archivio` `9b9867f9…`; l'app di prova la legge con
   `<ruolo_lettura>`.
3. **Misura degli ordini**: R2 sulle 21 domande della taratura del 19d
   (`..\dati-grezzi\prova\carico-2026-12\a4\domande_r2.jsonl`), impronta
   complessiva `2860cde2c1cbf49c` sul PC, uguale con Chroma e con
   Postgres. **C1c (le 49 e le 98 della metà di controllo) non si fa**:
   R2 la sostituisce, come nella decisione 1 del giro A4; nessun file
   della cartella `fermata-5` si apre.
4. **Il server c'è**: in Italia, 4 vCPU, 8 GB, 80 GB, Ubuntu 24.04
   aggiornato, x86_64; accesso solo con chiave, come utente non root con
   sudo; firewall con la sola porta SSH; Docker 29.10.2 e Compose 5.8.1
   dal deposito ufficiale, con sudo. I comandi sul server li lancia chi
   mantiene il progetto.
5. **Nessuna porta si apre**: l'app si prova dal PC con un inoltro SSH
   (17.4). Proxy, HTTPS, password, nome pubblico e C6 vanno a un giro
   successivo (17.7).
6. **Passo 20**: il profilo `prova` ha `SALVA_DOMANDE` acceso, quindi
   l'app sul server scrive nel registro se trova `DATABASE_URL_DOMANDE`.
   Nel contenitore non c'è `.git`: il commit delle righe del registro
   viene solo da `COMMIT_APP` (`commit_del_codice`), altrimenti resta
   vuoto.
7. **Le righe INFO dell'app non compaiono nei log** (indice, riga 113):
   "motore c-LR: … caricato in N s" si legge solo con il comando a parte
   del giro 2 (17.8, V5). La riga del profilo è un WARNING e si vede.

### 17.1 Come l'immagine arriva sul server

Tre strade. Dimensioni dal giro 2 (16.1): le due immagini insieme 1,21 GB
compressi, 2,84 GB scompattati; ruote 465 MB, modelli 586 MB.

| | A. Costruita sul server dal repository pubblico | B. Portata come file dal PC | C. Registro privato |
|---|---|---|---|
| Che cosa si fa | `git clone` sul server; ruote scaricate sul server dentro un contenitore Python 3.14.10 con le opzioni di 16.2; modelli scaricati da Hugging Face alle revisioni fissate; le due costruzioni di 16.2 | sul PC, strato sottile costruito da `main` senza rete; `docker save` delle due immagini in un file (gli strati in comune una volta); `scp` al server; `docker load` | un account presso un registro (per esempio GitHub o Docker Hub), immagine privata; `docker push` dal PC, `docker pull` dal server con un token di sola lettura |
| Tempo | 15-30 minuti di comandi sul server (scarichi di pochi minuti su una rete di centro dati, strato pesante circa 4 minuti come sul PC), più la scrittura a mano di comandi lunghi | `save` 1-3 minuti; la copia dipende dalla banda in uscita del PC, che non conosco: 1,2 GB sono circa 8 minuti a 20 Mbit/s, 16 a 10, 32 a 5; `load` 1-2 minuti. Totale 15-45 minuti, quasi tutto copia senza nessuno a guardare | primo `push` come la copia di B (stessa banda in uscita); poi solo gli strati cambiati, pochi MB |
| Spazio | sul server ruote e modelli (1,05 GB), il clone, l'immagine (circa 4 GB con la copia compressa che tiene containerd): 5-6 GB | sul PC il file, 1,2-2,9 GB (17.12, punto 3), in `..\dati-grezzi\docker\g3\`; sul server il file più l'immagine, 5-7 GB su 80; il file resta come ritorno indietro | sul server come B; presso il registro 1,2 GB (i piani gratuiti hanno limiti per le immagini private: da verificare sulle pagine ufficiali, non lette) |
| Che cosa passa dalla rete | dal server: GitHub, Docker Hub (base per impronta e frontend di BuildKit), PyPI, l'indirizzo di torch, Hugging Face. Dal PC: niente | solo SSH dal PC al server (1,2 GB). Sul server niente: `load` non usa la rete, e compose non scarica un'immagine già presente | dal PC al registro in HTTPS, attraverso l'ispezione dell'antivirus (nel giro 2 i `pull` di Docker Desktop sono riusciti; un `push` mai provato); dal server al registro |
| Identità con le misure | ruote e base hanno le stesse impronte (`--require-hashes`, digest); i modelli si controllano file per file. Ma **l'immagine è un'altra**, con un Id diverso: non è quella misurata da C1a e C1b | **l'Id delle due immagini sul server è quello del PC**: l'Id è l'impronta della configurazione, che contiene le impronte di tutti gli strati scompattati, quindi stessi byte in ogni file, modelli e SQLite compresi. Più l'impronta del file prima e dopo la copia | come B: `push` e `pull` conservano l'Id |
| Rischi | contraddice la decisione 6 del 09/12/2026 (costruita sul PC e trasferita); molti comandi a mano sul server; il server esce verso cinque servizi in più; ogni file dei modelli, non solo i pesi, da controllare | copia lunga e non riprendibile con `scp` (se cade, si ricomincia); l'antivirus del PC ispeziona HTTPS, non SSH: non dovrebbe toccare `scp`, ma non è provato; ogni cambio di codice futuro rimanda tutto il file (soluzione migliore in fondo) | un servizio esterno in più, con un account e due credenziali (PC e server); una visibilità sbagliata rende pubblica l'immagine (contenuto pubblico, ma con gli obblighi delle licenze dei modelli, sezione 6); per un server e pochi aggiornamenti è sproporzionato |

**Raccomando B.** È l'immagine misurata, e lo si controlla con un
comando (Id uguale); la sola rete è SSH; nessun servizio e nessuna
credenziale nuovi; è la decisione 6. Il costo è la copia, una volta. Se
`scp` non passa, o la prima stima della copia supera un'ora (`scp`
mostra la velocità nei primi secondi), ci si ferma e si decide se fare
lo strato pesante con la strada A.

Sul PC la costruzione dello strato sottile non va in rete: copia solo
file dal contesto, sopra `abetone-ambiente:1` già presente. L'unica cosa
che BuildKit potrebbe chiedere alla rete è il frontend
`docker/dockerfile:1`, già nella cache dal giro 2 (16.2); se non c'è,
la costruzione lo dice e ci si ferma.

### 17.2 Modelli e SQLite: come arrivano e come si controlla

Arrivano **dentro l'immagine** (decisioni 1 e 2): i modelli in
`/opt/hf/hub` nello strato pesante `abetone-ambiente:1` (lo stesso del
giro 2, Id `sha256:e48f89f66fab5835c7b94b3ebc0b2ad918a7eb83656d78f9783202fb77f21ba2`),
SQLite in `/app/data/db/comune.sqlite` nello strato sottile. Nessuna
copia a parte, nessuno scarico sul server, `HF_HUB_OFFLINE=1`.

Tre controlli, dal più forte:

1. **Id delle due immagini** uguali sul PC e sul server (`docker image
   inspect --format "{{.Id}}"`). Da solo basta: Id uguale vuol dire
   strati uguali byte per byte.
2. **Impronta dell'elenco**: in un contenitore senza rete, lo sha256 di
   ogni file sotto `/opt/hf/hub` e `/app`, in ordine, e lo sha256 di
   quell'elenco. Una riga sul PC, una sul server, uguali. Stesso comando
   nella stessa immagine: niente fine riga o BOM di mezzo.
3. **Tre impronte leggibili**: i due `model.safetensors`,
   `eaa086f0ffee582aeb45b36e34cdd1fe2d6de2bef61f8a559a1bbc9bd955917b` e
   `43950684fd61d98667399ba3d3148a2baa92fb3c1c6978e65637ac15a42d5046`
   (i nomi dei blob della cache del PC, 15, passo 2), e `comune.sqlite`,
   `4db53eeb66f378b6b9ca3ada87d47ade582d5c912a102e4328b86fb95d18bb83`
   (sha256 del file tracciato a `627c3cc`, calcolato sul PC
   l'11/12/2026). Il file non cambia dal 24/11/2026; il CSV cambiato nel
   giro A2, `documenti_bandi.csv`, sta fuori dal database
   (`CSV_FUORI_DATABASE`), quindi vale ancora il confronto del giro 2
   con il SQLite ricreato dai CSV (16.1, passo 8).

Dopo l'avvio, una conferma in più: la prima riga del registro scritta
dal server ha `impronta_sqlite` `4db53eeb…` e `impronta_archivio`
`9b9867f9…` (S6, 17.6).

**Regola**: uno dei tre controlli diverso, stop: il file si ricopia,
nessun contenitore dell'app parte.

### 17.3 Segreti

**Il file che crei a mano**: `/etc/abetone-prova/app.env`, proprietario
`root`, gruppo `root`, permessi `600`, dentro la cartella
`/etc/abetone-prova` con permessi `700`. Perché `root` e non il tuo
utente: Docker si usa con sudo, e `docker compose` legge il file come
`root`; senza sudo il file non si legge. Si scrive con `sudoedit`, mai
con `echo` (il valore resterebbe nella storia della shell). Formato di
Docker: `NOME=valore`, senza virgolette e senza spazi intorno a `=`.

| Variabile | Valore | Nota |
|---|---|---|
| `ANTHROPIC_API_KEY` | la chiave del modello | raccomando una chiave **dedicata al server**, con un limite di spesa nella console: si revoca da sola, senza toccare Streamlit (decisione G3-4) |
| `DATABASE_URL` | l'indirizzo con `<ruolo_lettura>` (con il pooler l'utente è `<ruolo_lettura>.<rif_progetto>`) e `connect_timeout=10` | lo stesso indirizzo dei secrets dell'app di prova, che funziona già da un servizio nel cloud; se lì manca `connect_timeout=10`, qui si aggiunge (`docker/prova.env.esempio`). **Mai il proprietario** |
| `DATABASE_URL_DOMANDE` | l'indirizzo dell'utente del registro (sola aggiunta), come nei secrets dell'app di prova | se manca, l'app non salva e lo scrive nel log (decisione G3-3) |
| `COMMIT_APP` | `<commit-lungo>`, il commit da cui è costruito lo strato sottile. **Corretto dopo l'approvazione**: `<commit-lungo>+server` (17.13, G3-3) | non è un segreto: sta qui perché oggi `compose.yaml` passa solo `RAG_PROFILO`. Senza, il commit delle righe del registro è vuoto (decisione G3-5) |

**Non si scrivono**: `RAG_PROFILO` (lo passa compose, dal file di avvio
qui sotto, e il valore di compose prevale), `USA_POSTGRES` e
`MODEL_NAME` (i predefiniti vanno bene), `HF_TOKEN` (modelli
nell'immagine, nessuno scarico), `DATABASE_URL_LETTURA` (solo sul PC),
`STREAMLIT_BROWSER_SERVER_ADDRESS` (con l'inoltro SSH il browser arriva
da `localhost`, il valore dell'immagine è giusto).

**Il file di avvio, non segreto**: `/opt/abetone-prova/avvio.env`,
`root`, permessi `644`, con tre righe:

```
IMMAGINE=abetone-prova:<commit>
FILE_AMBIENTE=/etc/abetone-prova/app.env
RAG_PROFILO=prova
```

Si passa a compose con `--env-file`: riempie solo `${IMMAGINE}`,
`${FILE_AMBIENTE}` e `${RAG_PROFILO}` di `compose.yaml`, e non entra nel
contenitore. Serve perché con sudo le variabili della shell non arrivano
a compose. Accanto, `/opt/abetone-prova/compose.yaml`: la copia di
`docker/compose.yaml` del commit, senza modifiche.

**Che cosa vede chi**: `docker inspect` mostra le variabili del
contenitore a chi usa sudo, cioè solo a chi mantiene il progetto
(sezione 2). Nel repository nessun valore; `docker/prova.env.esempio`
non ha ancora i nomi `DATABASE_URL_DOMANDE` e `COMMIT_APP` (voce in coda,
non in questo giro).

### 17.4 Provare l'app dal PC senza aprire porte

Il contenitore pubblica 8501 solo su `127.0.0.1` del server
(`compose.yaml`), e il firewall ha aperta solo la porta SSH. Dal PC si
apre un inoltro dentro la connessione SSH, in una finestra di PowerShell
che resta aperta:

```powershell
ssh -N -L 8501:127.0.0.1:8501 -o ExitOnForwardFailure=yes -o ServerAliveInterval=30 <utente>@<server>
```

- `-N`: nessun comando sul server, solo l'inoltro; `-L
  8501:127.0.0.1:8501`: la porta 8501 del PC porta alla 8501
  dell'interfaccia locale del server; `ExitOnForwardFailure`: se la porta
  del PC è occupata, `ssh` si ferma invece di restare aperto senza
  inoltro; `ServerAliveInterval`: tiene viva la connessione.
- Se la chiave non è nel percorso predefinito: `-i` con il percorso del
  file della chiave.
- Poi `http://localhost:8501` nel browser; `Ctrl+C` nella finestra
  chiude l'inoltro.
- **Prima**: la porta 8501 del PC deve essere libera (niente Streamlit
  locale, niente contenitore del giro 2):
  `Get-NetTCPConnection -LocalPort 8501 -State Listen -ErrorAction SilentlyContinue`
  non deve stampare niente.
- **Stessa porta sui due lati**: il browser vede `localhost:8501` come
  nel giro 2, e `STREAMLIT_BROWSER_SERVER_ADDRESS=localhost`
  dell'immagine resta giusto. Una porta del PC diversa (per esempio
  `-L 18501:127.0.0.1:8501`) dovrebbe funzionare, ma non è provata con
  il controllo dell'origine dei WebSocket.
- **Se `ssh` risponde "administratively prohibited"**: il server SSH ha
  gli inoltri spenti (`AllowTcpForwarding no`). Decisione a parte:
  riaccenderli per il solo tuo utente e solo in uscita
  (`AllowTcpForwarding local` in un blocco `Match User`), poi riavvio di
  `ssh`. Nient'altro cambia.
- **Controllo che la porta resti chiusa** (S3): dal PC
  `Test-NetConnection <server> -Port 8501` dà `TcpTestSucceeded : False`;
  sul server `sudo ss -tlnp | grep 8501` mostra solo `127.0.0.1:8501`.

### 17.5 Memoria, riavvio, log

- **Limite di memoria: resta 4 GB** (decisione 7; `compose.yaml`:
  `mem_limit` e `memswap_limit` a 4g, quindi niente memoria di scambio
  per il contenitore). Conti su 8 GB: sistema, Docker e SSH circa 0,5-1
  GB; l'app fino a 4; restano circa 3 GB per i contenitori delle misure
  (lo script delle impronte carica un motore suo, circa 1,5-2 GB) e per
  la cache dei file. Su Streamlit 2.223 MB dopo 20 domande: 1,8 GB di
  margine. **Regola**: lo script delle impronte non gira mentre si
  misurano tempo e memoria dell'app (17.6, S4 e S5). Si alza a 5 o 6 GB
  solo se S5 lo chiede.
- **Riavvio automatico**: `restart: unless-stopped` (`compose.yaml`):
  riparte se il processo muore, anche per memoria, e al riavvio del
  server, se il servizio Docker parte da solo (`systemctl is-enabled
  docker` → `enabled`; con il pacchetto ufficiale lo è). `docker compose
  down` o `stop` lo fermano davvero. Docker non riavvia un contenitore
  `unhealthy` (sezione 5).
- **Uccisione per memoria**: `sudo docker inspect -f '{{.State.OOMKilled}}
  {{.RestartCount}} {{.State.StartedAt}}' abetone-prova`; nel registro del
  kernel `sudo journalctl -k --since today | grep -i -E 'oom|killed process'`.
- **Log dell'app**: `sudo docker logs --since 2h abetone-prova` (oppure
  `--tail 200`, o `-f` per seguirli); su disco in
  `/var/lib/docker/containers/<id>/<id>-json.log`, con rotazione a 10 MB
  per 3 file (`compose.yaml`). Log di Docker: `sudo journalctl -u docker
  --since today`. All'avvio la riga `RAG_PROFILO=prova: …` con i nove
  valori e nessuna riga "profilo non riconosciuto". Le righe INFO non ci
  sono (riga 113); domande e testi degli errori non entrano nei log
  (`app/app.py`, `ERRORI_SERVIZIO`).
- **Memoria a vista**: `sudo docker stats --no-stream abetone-prova`.
  Quella che conta è `VmHWM` della riga di diagnosi (accesa nel profilo
  `prova`), la stessa misura di Streamlit.

### 17.6 Misure, con la regola scritta prima

Ordine: S0, S1, S2, S3; poi S4 e S5 con il modello, solo se S0-S3
passano; poi S6 e S7. Le domande con il modello le fa a mano chi mantiene
il progetto, dal browser, come R4 nel giro A4.

| # | Misura | Modello | Rete, Postgres | Passa | Non passa |
|---|---|---|---|---|---|
| S0 | Identità (17.2): impronta del file uguale prima e dopo la copia; Id di `abetone-ambiente:1` e `abetone-prova:<commit>` uguali al PC; impronta dell'elenco e tre impronte | no | no | avanti | stop: il file si ricopia; nessun contenitore parte |
| S1 | Ordini, **R2 sul server**: `impronte_ordini` sulle 21 domande di R2, `--archivio postgres`, chiave finta, senza profilo, app ferma; uscita confrontata riga per riga con `..\dati-grezzi\prova\carico-2026-12\a4\r2_postgres.txt`; complessiva `2860cde2c1cbf49c`. Si annota anche il tempo totale | no | sì, legge `chunk_motore` con `<ruolo_lettura>` | 21 righe identiche: avanti | **stop prima del modello**: l'app sul server non si usa per le misure, Streamlit resta l'app di prova. Diagnosi senza correzioni: thread di torch e processore del server (S2); lo stesso comando nel contenitore sul PC con Postgres, per separare l'ambiente dal processore. Nessuna correzione senza una regola nuova scritta prima (CLAUDE.md, "Mai") |
| S2 | Avvio: (i) secondi da `compose up` a `healthy`; (ii) "1958 frammenti, 1564 contesti, caricato in N s" dal comando a parte; thread di torch, `nproc`, modello del processore. Riferimenti del giro 2 in locale: 8-20 s per (i); 17,3 s per (ii) con 1.187 righe | no | (ii) sì | (i) sotto 60 s e (ii) sotto 120 s: si annota | (i) oltre 60 s: si guardano i log; (ii) oltre 120 s: voce in coda per il caricamento all'avvio (sezione 8, C2); l'app si usa lo stesso, con il primo utente che aspetta |
| S3 | Porta e pagina: 8501 solo su `127.0.0.1` del server e chiusa dal PC (17.4); firewall invariato; dall'inoltro, la pagina con la riga "Prototipo in prova", la barra laterale con Postgres, il modello e l'impronta `03472bc0`, le caselle di selezione. Senza "Chiedi" | no | no | avanti | porta raggiungibile dall'esterno: `compose down` subito, si corregge prima di tutto; pagina diversa: stop, si riporta |
| S4 | **Tempo di una domanda**: le stesse 10 domande di R4 del giro A4, nello stesso ordine (le ha chi mantiene il progetto), la prima di riscaldamento; "recupero X s" della riga di diagnosi; mediana delle domande 2-10, senza quelle con "recupero -", almeno 7 valori (regola confermata nel giro A4). Durante le domande, `vmstat 5` in una seconda finestra SSH (colonna `st`, processore sottratto da altri clienti). Riferimenti: 4,24 s di mediana su Streamlit con le stesse domande; 7-8 s di riordino sul PC (16.5) | sì | sì | mediana fino a 8 s: passa | **oltre 8 s: non passa** (sotto). Oltre 10 s non passa nemmeno la soglia della fermata 5 |
| S5 | **Memoria dopo 20 domande**: dopo le 10 di S4, altre 10 scritte prima da chi mantiene il progetto, fuori da ogni insieme di prova, che nominano un bando con avviso; di fila, senza riavvio; `VmHWM` della riga di diagnosi alla ventesima; stessa ora di avvio in tutte. Riferimento: 2.223 MB su Streamlit | sì | sì | sotto 2.700 MB (soglia di R5) e nessun riavvio | 2.700-3.500 MB senza riavvio: passa per il limite di 4 GB, ma la serie lunga della memoria (indice, riga 131) diventa il primo lavoro dopo il giro. Oltre 3.500 MB, `OOMKilled` o un riavvio: non passa; si decide tra limite a 5-6 GB e riordino in lotti (`docs/prova-memoria.md`, promemoria 3); nessuno usa l'app sul server prima |
| S6 | Registro (se G3-3 è sì): chi mantiene il progetto legge le righe scritte dal server nella finestra oraria annotata: `versioni.profilo` `prova`, `versioni.commit` = `<commit-lungo>`, `impronta_archivio` `9b9867f9…`, `impronta_sqlite` `4db53eeb…`, `tempo_recupero` presente | no | sì (lettura del registro dal PC) | si annota | commit vuoto: manca `COMMIT_APP`; impronte diverse: stop, archivio o SQLite non sono quelli attesi |
| S7 | Guasti: (a) `kill 1` nel contenitore: riparte da solo, poi `healthy`; (b) riavvio del server: il contenitore torna su senza comandi. Connessioni del contenitore durante una domanda: solo Postgres e la porta 443 | no | no | si annota | (a) si corregge la politica di riavvio; (b) `sudo systemctl enable docker` e si rifà; una connessione inattesa: stop, si riporta |

**Se il tempo supera 8 s (S4).** L'app di prova per chi la usa resta su
Streamlit; il giro si chiude con il numero misurato, e chi mantiene il
progetto sceglie una di queste leve, nell'ordine in cui le raccomando:

1. **Processore sottratto**: se la colonna `st` di `vmstat` è in media
   sopra il 10% durante le domande, il tempo lo perde il fornitore, non
   l'app: piano con processori dedicati o altro fornitore. Costa solo
   la lettura già fatta.
2. **Thread di torch fissati** con una variabile d'ambiente nel file di
   avvio (nessun codice): poi **S1 si rifà**, perché il numero di thread
   può cambiare le ultime cifre dei voti e quindi gli ordini (sezione 4).
3. **Server con processori più veloci**: il tempo dipende dalla velocità
   del singolo processore, non dal numero (16.5).
4. **Meno candidati da riordinare** (`CANDIDATI_RIORDINO`, oggi 30): è
   un cambio del motore, un passo a sé con rimisura e regola nuova; non
   in questo piano.

Costo del modello: S4 e S5, 20 domande, circa 1 $ (stima della fermata
5: 21 domande 1,05 $). S0-S3, S6 e S7 senza modello.

### 17.7 Che cosa NON fa questo giro

| Giro successivo | Che cosa | Che cosa serve prima |
|---|---|---|
| Accesso dall'esterno | nome pubblico, HTTPS, password al proxy (decisioni 4 e 5), C6 della sezione 8 | S0-S7 passate; la scelta del nome (dominio proprio, sottodominio gratuito, o certificato su un indirizzo IP: da verificare sulle fonti ufficiali); firewall con 80 e 443; il proxy con l'autenticazione di base; `STREAMLIT_BROWSER_SERVER_ADDRESS` con il nome pubblico nel file d'ambiente; registri del proxy tenuti pochi giorni; prima di dare l'indirizzo a chiunque oltre al consulente pilota, il limite di domande per sessione e il tetto giornaliero (passo 21) |
| App unica (F2 del piano verso la demo) | `RAG_PROFILO=ufficiale` nel file di avvio, nessuna ricostruzione | l'accesso dall'esterno fatto; la base nuova della M1 nella configurazione ufficiale (F.1); con `DIAGNOSI_ONLINE` spento i tempi si leggono dal registro, quindi S6 deve passare; il parere sulla privacy prima di aprire il salvataggio a più persone (parte E, punto 3) |
| Spegnimento di Streamlit (F3) | la demo diventa una pagina di rimando, poi si spegne | l'app ufficiale sul server in uso da qualche settimana; il consulente pilota avvisato; la tabella `chunk` si toglie solo con il via; il tieni-sveglio di Supabase resta finché il piano è gratuito |

(11/12/2026) La prima riga, accesso dall'esterno, è proposta nella
sezione 18.

Restano fuori anche il secondo carico degli avvisi (decisione dell'11/12:
si fa con il server in uso, quindi dopo questo giro) e la serie lunga
della memoria (riga 131), che sul server si può fare senza i limiti di
Streamlit.

**Tetto.** Il giro 3 è il terzo dei 4 del piano; resta la riserva per
una correzione. I giri della tabella non stanno nel tetto: propongo che
l'accesso dall'esterno sia un passo nuovo con un suo tetto, e che F2 e
F3 restino nella parte F (tetto 4) (decisione G3-9).

### 17.8 I comandi, in ordine

**P: sul PC**, dalla radice di `main` pulito, Docker Desktop acceso.
P1-P5 non usano la rete; P6 è la copia, con la tua chiave.

P1. Stato di partenza:

```powershell
git status --short
$commit = git rev-parse --short HEAD
$lungo = git rev-parse HEAD
docker ps --filter publish=8501
docker image inspect abetone-ambiente:1 --format "{{.Id}}"
```

Atteso: `git status` vuoto; nessun contenitore sulla 8501; Id
`sha256:e48f89f66fab5835c7b94b3ebc0b2ad918a7eb83656d78f9783202fb77f21ba2`.
Id diverso: stop, lo strato pesante non è quello misurato.

P2. Strato sottile da `main` (**corretto dopo l'approvazione**: con il
frontend fissato per impronta, 17.14):

```powershell
docker build --network none -f docker/Dockerfile --build-arg AMBIENTE=abetone-ambiente:1 -t "abetone-prova:$commit" .
```

Atteso: pochi secondi, contesto di pochi MB (16.1, passo 6).

P3. C0, contenuto dell'immagine (i comandi del passo 7 della sezione 15,
con le uscite in `g3`):

```powershell
New-Item -ItemType Directory -Force ..\dati-grezzi\docker\g3
docker run --rm "abetone-prova:$commit" find /app -type f | Sort-Object | Out-File -Encoding ascii ..\dati-grezzi\docker\g3\c0-immagine.txt
git ls-files app src scripts data/processed data/db/comune.sqlite .streamlit/config.toml | ForEach-Object { "/app/$_" } | Sort-Object | Out-File -Encoding ascii ..\dati-grezzi\docker\g3\c0-attesi.txt
Compare-Object (Get-Content ..\dati-grezzi\docker\g3\c0-immagine.txt) (Get-Content ..\dati-grezzi\docker\g3\c0-attesi.txt)
docker run --rm "abetone-prova:$commit" sh -c "find / -xdev \( -name .env -o -name secrets.toml -o -name chroma.sqlite3 -o -name prove.py -o -name supabase_conn.py -o -name .git -o -name contesti_avvisi.jsonl \) 2>/dev/null"
```

Atteso: i due ultimi comandi non stampano niente. Altrimenti: stop,
l'immagine non esce dal PC.

P4. Impronte di riferimento (17.2):

```powershell
docker run --rm --network none "abetone-prova:$commit" sh -c "find /opt/hf/hub /app -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum"
docker run --rm --network none "abetone-prova:$commit" sh -c "sha256sum /opt/hf/hub/models--*/snapshots/*/model.safetensors /app/data/db/comune.sqlite"
```

Atteso: una riga (l'impronta dell'elenco, da annotare) e le tre impronte
di 17.2.

P5. Il file:

```powershell
$file = "..\dati-grezzi\docker\g3\abetone-g3-$commit.tar"
docker save -o $file abetone-ambiente:1 "abetone-prova:$commit"
(Get-Item $file).Length
(Get-FileHash $file).Hash
docker image inspect abetone-ambiente:1 "abetone-prova:$commit" --format "{{.Id}}"
```

Si annotano dimensione, impronta del file e i due Id. Se il file supera
2 GB (strati salvati non compressi), lo si comprime con `gzip -k` da Git
Bash e si copia il `.tar.gz` (`docker load` lo legge così com'è),
annotando l'impronta del file compresso.

**V: sul server**, in una sessione `ssh <utente>@<server>`.

V1. Controllo della macchina (**corretto dopo l'approvazione**: lo stato
di `ufw` si salva in un file per il confronto di V6, 17.15):

```sh
uname -m; nproc; free -h; df -h /; swapon --show
lscpu | grep -E 'Model name|Thread|Core|Socket|Hypervisor'
sudo docker version --format '{{.Server.Version}}'; sudo docker compose version
sudo ufw status verbose
systemctl is-enabled docker
```

Atteso: `x86_64`, 4, circa 7,7 GiB, più di 70 GB liberi, `29.10.2`,
Compose `5.8.1`, solo la porta SSH aperta in entrata, `enabled`.

V2. Cartelle:

```sh
mkdir -p ~/abetone/immagini ~/abetone/misure
sudo install -d -m 755 -o root -g root /opt/abetone-prova
sudo install -d -m 700 -o root -g root /etc/abetone-prova
```

P6. Dal PC, la copia (tre file; il primo è quello lungo).
**Corretto dopo l'approvazione**: il file lungo con `sftp`, che si
riprende con `reput` (17.15, C1-C2):

```powershell
scp $file <utente>@<server>:abetone/immagini/
scp docker\compose.yaml <utente>@<server>:abetone/
scp ..\dati-grezzi\prova\carico-2026-12\a4\domande_r2.jsonl <utente>@<server>:abetone/misure/
```

Il file delle domande è della taratura, non della metà di controllo; sul
server sta nella cartella del tuo utente.

V3. Identità e caricamento (S0; valori attesi in 17.14, comandi
aggiornati in 17.15, C3-C4):

```sh
sha256sum ~/abetone/immagini/abetone-g3-<commit>.tar
sudo docker load -i ~/abetone/immagini/abetone-g3-<commit>.tar
sudo docker image inspect abetone-ambiente:1 abetone-prova:<commit> --format '{{.Id}}'
sudo docker run --rm --network none abetone-prova:<commit> sh -c 'find /opt/hf/hub /app -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum'
sudo docker run --rm --network none abetone-prova:<commit> sh -c 'sha256sum /opt/hf/hub/models--*/snapshots/*/model.safetensors /app/data/db/comune.sqlite'
```

Atteso: l'impronta del file uguale a P5 (`sha256sum` scrive in minuscolo,
`Get-FileHash` in maiuscolo); i due Id, l'impronta dell'elenco e le tre
impronte uguali a P1, P4 e P5.

V4. File di avvio e segreti (17.3):

```sh
sudo install -m 644 -o root -g root ~/abetone/compose.yaml /opt/abetone-prova/compose.yaml
sudo install -m 644 -o root -g root /dev/null /opt/abetone-prova/avvio.env
sudoedit /opt/abetone-prova/avvio.env
sudo install -m 600 -o root -g root /dev/null /etc/abetone-prova/app.env
sudoedit /etc/abetone-prova/app.env
sudo stat -c '%a %U:%G %n' /etc/abetone-prova /etc/abetone-prova/app.env /opt/abetone-prova/avvio.env /opt/abetone-prova/compose.yaml
sudo grep -c -E '^(ANTHROPIC_API_KEY|DATABASE_URL|DATABASE_URL_DOMANDE|COMMIT_APP)=.' /etc/abetone-prova/app.env
sudo grep -c '^RAG_PROFILO' /etc/abetone-prova/app.env
```

Atteso: `700 root:root`, `600 root:root`, `644 root:root` due volte;
`4`; `0`. Che `DATABASE_URL` usi `<ruolo_lettura>` e non il proprietario
lo controlli a vista dentro `sudoedit`.

V5. R2 e caricamento del motore, con l'app ferma (S1, S2-ii):

```sh
time sudo docker run --rm --env-file /etc/abetone-prova/app.env -e ANTHROPIC_API_KEY=non-usata \
  -v ~/abetone/misure:/misure:ro abetone-prova:<commit> \
  python -m scripts.diagnostica.impronte_ordini --domande /misure/domande_r2.jsonl --archivio postgres \
  > ~/abetone/misure/r2_server.txt
sudo docker run --rm --env-file /etc/abetone-prova/app.env -e ANTHROPIC_API_KEY=non-usata abetone-prova:<commit> \
  python -c "import logging, torch; logging.basicConfig(level=logging.INFO); print('thread', torch.get_num_threads()); from src.motore import ArchivioPostgres, carica_motore; carica_motore(archivio=ArchivioPostgres(), solo_locale=True)"
```

La chiave finta (`-e` prevale sul file) rende impossibile una chiamata
al modello. Atteso: 21 righe più la complessiva in `r2_server.txt`, sul
terminale solo le barre di caricamento dei modelli e il tempo; poi
`thread N` e la riga "1958 frammenti, 1564 contesti, caricato in N s".
Un errore di connessione entro circa 10 s: l'indirizzo non è
raggiungibile dal server (IPv6 o pooler, sezione 5); stop, si riporta.

Dal PC, il confronto:

```powershell
scp <utente>@<server>:abetone/misure/r2_server.txt ..\dati-grezzi\docker\g3\
Compare-Object (Get-Content ..\dati-grezzi\docker\g3\r2_server.txt) (Get-Content ..\dati-grezzi\prova\carico-2026-12\a4\r2_postgres.txt)
```

Atteso: nessuna riga stampata. Altrimenti: S1 non passa, stop.

V6. L'app (S2-i, S3; **corretto dopo l'approvazione**: in più il
controllo di `ss -ltnp` e di `ufw`, 17.15, C7):

```sh
C="sudo docker compose --env-file /opt/abetone-prova/avvio.env -f /opt/abetone-prova/compose.yaml"
date +%T; $C up -d
until [ "$(sudo docker inspect -f '{{.State.Health.Status}}' abetone-prova)" = healthy ]; do sleep 2; done; date +%T
$C ps
sudo docker logs abetone-prova 2>&1 | grep -E 'RAG_PROFILO|non riconosciuto'
sudo ss -tlnp | grep 8501
sudo docker stats --no-stream abetone-prova
```

Atteso: le due ore a distanza di meno di 60 s; la riga del profilo
`prova` con i nove valori; solo `127.0.0.1:8501`; limite `4GiB`. Poi dal
PC l'inoltro (17.4), `Test-NetConnection` e il controllo della pagina,
senza "Chiedi".

V7. Le 20 domande (S4, S5; solo dopo S0-S3). In una seconda finestra
SSH, prima della prima domanda:

```sh
vmstat 5 | tee ~/abetone/misure/vmstat-s4.txt
```

(`Ctrl+C` dopo l'ultima domanda). Annota l'ora della prima e
dell'ultima domanda (la finestra di S6) e, per ogni domanda, la riga di
diagnosi. Durante una domanda, in una terza finestra o nella seconda
fermata:

```sh
sudo nsenter -t "$(sudo docker inspect -f '{{.State.Pid}}' abetone-prova)" -n ss -tn
```

Dopo la ventesima:

```sh
sudo docker inspect -f '{{.State.OOMKilled}} {{.RestartCount}} {{.State.StartedAt}}' abetone-prova
```

Atteso: `false 0` e l'ora di avvio di V6.

V8. Registro (S6): la query di R3 del giro A4 sulle righe della
finestra, con in più `versioni ->> 'commit'`, `versioni ->> 'profilo'` e
`versioni ->> 'impronta_sqlite'`; dal PC, con l'utente di sola lettura
del registro.

V9. Guasti (S7), per ultimi:

```sh
sudo docker exec abetone-prova sh -c 'kill 1'
sleep 30; sudo docker inspect -f '{{.RestartCount}} {{.State.Status}} {{.State.Health.Status}}' abetone-prova
sudo reboot
```

Dopo qualche minuto, ricollegato:

```sh
sudo docker inspect -f '{{.State.Status}} {{.State.Health.Status}} {{.State.StartedAt}}' abetone-prova
```

Atteso: `1 running healthy`; dopo il riavvio `running healthy` con
un'ora di avvio nuova.

**Che cosa usa la rete in questo giro**: P6 e gli `scp` di ritorno (SSH
tra PC e server); V5 e le domande (Postgres); S4 e S5 (il modello, circa
1 $). Il server non scarica niente da Docker Hub, GitHub, PyPI o Hugging
Face. **Che cosa legge Postgres**: `chunk_motore` con `<ruolo_lettura>`
(V5, e l'app alla prima domanda); il registro riceve righe nuove dalle 20
domande, se G3-3 è sì. Nessuna scrittura altrove, nessun permesso
cambiato.

### 17.9 Come si torna indietro

Questo giro non cambia Streamlit, Postgres (oltre alle righe nuove del
registro) né il repository: tornare indietro riguarda solo il server.

- **Fermare l'app**: `$C down`. Il contenitore sparisce; immagini e file
  restano, e `$C up -d` la riaccende.
- **Una versione precedente**, nei giri futuri: l'etichetta di prima in
  `IMMAGINE` di `avvio.env`, poi `$C up -d`. Per questo il file `.tar`
  dell'ultima immagine buona resta sul server finché non arriva il
  successivo.
- **Togliere tutto dal server**: `$C down`; `sudo docker image rm
  abetone-prova:<commit> abetone-ambiente:1`; `rm
  ~/abetone/immagini/*.tar`; `sudo rm /etc/abetone-prova/app.env`. Il
  ritorno indietro vero di un segreto è **revocarlo**, non cancellare il
  file: la chiave del modello dedicata si revoca nella console senza
  toccare Streamlit (G3-4); `<ruolo_lettura>` e l'utente del registro
  sono gli stessi dell'app di prova su Streamlit, quindi cambiarne le
  parole d'ordine vuol dire aggiornare anche i suoi secrets.
- **Righe del registro scritte dal server**: restano (sola aggiunta);
  si riconoscono da `versioni.commit` e dalla finestra oraria;
  cancellarle solo con il via.
- **Inoltri SSH**, se riaccesi per il giro (17.4): si rimette il valore
  di prima e si riavvia `ssh`.
- **Copia interrotta**: si cancella il file parziale sul server e si
  rilancia `scp`.

### 17.10 Che cosa può andare storto

1. **Banda in uscita del PC bassa**: la copia dura più di un'ora.
2. **`scp` disturbato dall'antivirus**: non provato (17.1).
3. **IPv6 e pooler** (sezione 5): con lo stesso indirizzo dei secrets di
   Streamlit il rischio è basso; se fallisce, V5 lo mostra entro 10 s.
4. **Ordini diversi** per processore o thread del server: S1 lo dice
   prima di spendere per il modello.
5. **Processore condiviso**: S4 su una serie sola può essere fortunata o
   sfortunata; `vmstat` dice quanto.
6. **Due motori in memoria** se lo script delle impronte gira con l'app
   accesa: regola in 17.5.
7. **Righe del registro mescolate** con quelle di Streamlit: le separano
   `COMMIT_APP` e la finestra oraria, non il profilo (è `prova` in tutte
   e due).
8. **Connessioni del ruolo**: `CONNECTION LIMIT 10` (decisione 8 del
   giro A4); Streamlit, l'app sul server e uno script insieme stanno
   sotto.
9. **Credenziali del database condivise** con Streamlit: un problema sul
   server si chiude solo cambiandole anche lì (17.9).
10. **Riavvii del server** per gli aggiornamenti automatici: il
    contenitore riparte (S7); il motore si ricarica alla prima domanda.

### 17.11 Decisioni che servono

| # | Decisione | Raccomandazione |
|---|---|---|
| G3-1 | Come arriva l'immagine: A, B o C (17.1) | **B**, file dal PC con `docker save`, `scp`, `docker load` |
| G3-2 | Chi lancia P1-P5 sul PC | Claude Code, con il via, senza rete; `scp` e i comandi sul server chi mantiene il progetto |
| G3-3 | L'app sul server scrive nel registro (`DATABASE_URL_DOMANDE`) | **Sì**, con `COMMIT_APP` e la finestra oraria annotata: S6 controlla le versioni, e si misura il tempo di un inserimento dal server (punto aperto 3 del piano del passo 20) |
| G3-4 | Chiave del modello e utenti del database sul server | **Chiave dedicata** con limite di spesa; `<ruolo_lettura>` e utente del registro **gli stessi** dell'app di prova, per questo giro |
| G3-5 | `COMMIT_APP` | a mano nel file del server ora; voce in coda per scriverla nell'immagine alla costruzione |
| G3-6 | Domande di S4 e S5 | le 10 di R4 nello stesso ordine, più 10 nuove scritte prima; circa 1 $ |
| G3-7 | Soglie | S2: 60 s e 120 s; S4: 8 s; S5: 2.700 MB e 3.500 MB |
| G3-8 | Dopo il giro | l'app resta accesa sul server, raggiungibile solo con l'inoltro |
| G3-9 | Tetto | il giro 3 più la riserva chiudono questo piano; l'accesso dall'esterno è un passo nuovo con un suo tetto; F2 e F3 nella parte F |

### 17.12 Che cosa non ho potuto stabilire

1. La banda in uscita del PC, quindi la durata della copia.
2. Se l'antivirus del PC tocca `scp`.
3. La dimensione del file di `docker save`: con l'archivio di immagini
   di containerd (Docker Desktop recente) gli strati possono uscire
   compressi (circa 1,2 GB) o no (circa 2,9 GB).
4. Se il frontend `docker/dockerfile:1` è ancora nella cache di Docker
   Desktop sul PC.
5. Se il server ha IPv6, e quale indirizzo (diretto o pooler) sta nei
   secrets dell'app di prova.
6. Se il server SSH ha gli inoltri accesi.
7. Il modello del processore del server e quanti thread userà torch.
8. I limiti dei registri privati e le regole sui certificati per un
   indirizzo IP (nessuna rete).

### 17.13 Decisioni dell'11/12/2026

Prese da chi mantiene il progetto sulla tabella di 17.11.

| # | Decisione |
|---|---|
| G3-1 | **Strada B**: file dal PC |
| G3-2 | Sì: P1-P5 sul PC li lancia Claude Code; la copia e i comandi sul server chi mantiene il progetto |
| G3-3 | **Sì, ma le righe del server devono distinguersi da quelle di Streamlit** (sotto) |
| G3-4 | Sì: la chiave del modello dedicata al server, con limite di spesa, la crea chi mantiene il progetto |
| G3-5 | Sì per questo giro; in coda il commit scritto nell'immagine alla costruzione (`docs/coda.md`, "Piano Docker, giro 3", voce 1) |
| G3-6 | Sì |
| G3-7 | Sì, con due precisazioni (sotto) |
| G3-8 | Sì |
| G3-9 | Sì |
| — | Profilo sul server: `RAG_PROFILO=prova`, come l'app di prova, così le misure sono confrontabili e la pagina ha tutte le aggiunte |
| — | Aggiunta 1: tra i comandi sul server, il controllo che 8501 ascolti solo su `127.0.0.1` (`ss -ltnp`) e che `ufw` non sia cambiato (17.15, C0 e C7) |
| — | Aggiunta 2: la copia si riprende invece di ricominciare (`sftp` con `reput`, presente nell'OpenSSH di Windows, 17.14); dimensione e sha256 del file prima della copia, ricontrollati sul server (17.14, 17.15) |
| — | Direzione dopo il server: `docs/piano-verso-la-demo.md`, F.8, e la roadmap |

**G3-3: quale campo delle versioni distingue il server.** Oggi
**nessuno lo dice con certezza**. Le versioni di una riga
(`versioni_dell_app` in `app/app.py`, `configurazione` in
`src/registro_domande.py`) sono: impronta delle istruzioni, modello,
`k`, `usa_postgres`, data di riferimento, `commit`, `impronta_archivio`,
`impronta_sqlite`, `profilo`, interruttori, modelli. Sul server e
sull'app di prova sono tutti uguali per costruzione: stesso profilo,
stesso archivio, stesso SQLite. Il `commit` dell'app di prova viene
dalla cartella `.git` del ramo `prova-fermata-5`; dopo un'unione in
avanti di `main` è lo stesso commit di `main`, quindi lo stesso che il
server avrebbe in `COMMIT_APP`.

**Il modo più piccolo, senza codice**: nel file dei segreti del server
`COMMIT_APP=<commit-lungo>+server`. `commit_del_codice` restituisce il
valore della variabile così com'è (tolti gli spazi), quindi le righe del
server hanno `versioni.commit` che finisce con `+server`; le righe di
Streamlit no. Nessuno legge oggi `versioni.commit` del registro (solo
`app/app.py` lo scrive; ricerca dell'11/12/2026 in `src/` e `scripts/`).
In S6 il filtro è `versioni ->> 'commit' LIKE '%+server'`. Limite: chi in
futuro userà il commit per estrarre il codice (rigioco, C1 del piano
verso la demo) dovrà togliere il suffisso. **Il resto in coda**: un campo
proprio delle versioni che dice dove gira l'app, con il suo test
(`docs/coda.md`, "Piano Docker, giro 3", voce 4).

**G3-7, precisazioni.**
- **S4**: gli 8 s sono la **mediana del tempo di recupero sulle 10
  domande** (tutte e dieci, la prima compresa; come la mediana di 4,24 s
  di R4, calcolata sulle dieci). Le domande con "recupero -" restano
  fuori; servono almeno 7 valori. Corregge "domande 2-10" della riga S4
  di 17.6.
- **S5**: tra 2.700 e 3.500 MB **passa con annotazione**, senza riavvio;
  sotto 2.700 passa; oltre 3.500, `OOMKilled` o un riavvio non passa.
- **Limite di memoria del contenitore sugli 8 GB: 4 GB**
  (`mem_limit: 4g` e `memswap_limit: 4g` di `docker/compose.yaml`,
  decisione 7, che in questo giro non si tocca). Conti in 17.5: sistema,
  Docker e SSH circa 0,5-1 GB; l'app fino a 4; circa 3 GB per lo script
  delle impronte (un motore suo, 1,5-2 GB, mai insieme alle misure
  dell'app) e per la cache dei file. Con i 2.223 MB visti su Streamlit il
  margine è circa 1,8 GB; la soglia di 3.500 MB di S5 lascia mezzo GB
  prima dell'uccisione per memoria.

### 17.14 Passi P1-P5 sul PC: esiti (11/12/2026)

Lanciati da Claude Code con il via. Nessuna rete per il contenuto
dell'immagine, nessun Postgres, nessun modello, nessun collegamento al
server; il repository non è cambiato (solo documenti, dopo).

| Passo | Atteso | Ottenuto |
|---|---|---|
| P1 | albero pulito, nessun contenitore sulla 8501, `abetone-ambiente:1` con l'Id del giro 2 | `main` a `7957ce0` (`7957ce054e7e1f37ca41549c45692707309a6fd8`), pulito. Docker Desktop 29.6.1 era spento: avviato; `x86_64 linux`, 8.246.673.408 byte. Nessun contenitore sulla 8501. Id `sha256:e48f89f66fab5835c7b94b3ebc0b2ad918a7eb83656d78f9783202fb77f21ba2`, **uguale al giro 2** |
| P2 | pochi secondi, contesto di pochi MB, nessuna rete | 7,2 s, contesto 2,94 MB, solo copie di file. **Scostamento**: nell'uscita la riga `resolve image config for docker-image://docker.io/docker/dockerfile:1` (0,3 s), cioè la risoluzione dell'etichetta del frontend di BuildKit, quasi certamente su Docker Hub (il frontend non è tra le immagini locali). Il frontend stesso è venuto dalla cache (`sha256:572cebbc…9183`). Rifatta passando il frontend **per impronta** con un argomento di costruzione, senza toccare il Dockerfile: la risoluzione diventa locale (0,0 s), tutti i passi dalla cache, **configurazione e manifest identici alla prima costruzione**. Resta `load metadata for docker.io/library/abetone-ambiente:1` (1,2-1,3 s): l'immagine è locale e il `FROM` la prende per impronta; che non ci sia una richiesta di metadati in rete non lo posso dimostrare senza togliere la rete a Docker |
| P3 (C0) | nessuna differenza, nessun file proibito | **passa**: 126 file nell'immagine, 126 attesi (123 al giro 2; in più da allora `src/registro_domande.py`, `src/serializza.py` e `scripts/diagnostica/esporta_domande.py`), nessuna differenza; nessun file proibito |
| P4 | le impronte del giro 2 | **passa**: modelli `43950684…5d046` ed `eaa086f0…917b`, `comune.sqlite` `4db53eeb…bb83`, SQLite ricreato `cdeed3bf…850f` (uguale al passo 8 del giro 2). Impronta dell'elenco (152 file: 126 dell'app, 26 dei modelli): `01d4b255c756959776cbe3eb6111438775140ca80241800c0d4a3458e81e8c7f` |
| P5 | il file, la sua impronta, gli Id | `..\dati-grezzi\docker\g3\abetone-g3-7957ce0.tar`, **1.214.794.752 byte**, **sha256 `205894ACC4230051FD812D7292FD35313ADC6E10D53EEFCF10C2307A1147C243`**; `docker save` 85,6 s. Gli strati escono già compressi (gzip): nessuna compressione in più |
| chiavi | nessuna chiave nell'immagine | **passa**: i valori di `ANTHROPIC_API_KEY`, `DATABASE_URL`, `DATABASE_URL_DOMANDE` e `DATABASE_URL_LETTURA` (interi, parola d'ordine e host di ciascun indirizzo), presi dal `.env` e dal file d'ambiente del giro 2 senza stamparli, cercati come byte in tutto il file, con i 16 strati decompressi e i 15 file JSON (indice, manifest, configurazioni, attestazioni): **0** per ognuno. Controllo positivo sui file di origine: trovati. Il nome della cartella dell'utente: **0**. Script fuori dal repository, nella cartella temporanea della sessione |

**Il comando di P2 che vale da qui in avanti** (sostituisce quello di
17.8):

```powershell
docker build --network none --build-arg BUILDKIT_SYNTAX=docker.io/docker/dockerfile:1@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183 -f docker/Dockerfile --build-arg AMBIENTE=abetone-ambiente:1 -t "abetone-prova:$commit" .
```

**Perché l'Id dello strato sottile è cambiato tra le due costruzioni.**
Con l'archivio di immagini di containerd (Docker Desktop di oggi) l'Id
mostrato è l'impronta dell'**indice**, che contiene anche
un'attestazione di provenienza con l'ora della costruzione: cambia a
ogni costruzione (`ee41b19b…` la prima, `65ce8b2e…` l'ultima) anche con
strati identici. Configurazione e manifest non cambiano. Si tiene
l'ultima.

**Le impronte da confrontare sul server** (lette dal file salvato):

| Immagine | Id sul PC (indice) | Manifest | Configurazione |
|---|---|---|---|
| `abetone-ambiente:1` | `sha256:e48f89f66fab5835c7b94b3ebc0b2ad918a7eb83656d78f9783202fb77f21ba2` | `sha256:7ace9326f4dbe1ab69a9dbd829322b844f8a9028c61e33f67080b420192724d8` | `sha256:12380ec92d00fef86acf8cd2480db3fa93a3075ddcb1861960a19679a334b48e` |
| `abetone-prova:7957ce0` | `sha256:65ce8b2e7b017e431758b6f6bfc655b26693498ee9e81b9ff3a8b48ba8a25cb7` | `sha256:6b98b03d2e47d2604a0fb11aafaf6011621621155e0fe8655d0c98a31c953c14` | `sha256:8b3a00d98fc699e970fbc557cc2cb0216649ea834427dfdc02e7789510fac035` |

Sul server, `docker image inspect --format '{{.Id}}'` dà l'impronta
dell'indice se Docker usa l'archivio di containerd (`docker info
--format '{{.Driver}}'` → `overlayfs`), quella della configurazione se
usa l'archivio classico (`overlay2`). In tutti e due i casi deve
coincidere con la colonna giusta.

**`sftp` con `reput`.** `C:\Windows\System32\OpenSSH\sftp.exe`,
`OpenSSH_for_Windows_9.5p2`: nella tabella dei comandi del programma ci
sono `reput`, `reget` e `put` con l'opzione `-a` (riprendi). Letto dal
file del programma, non provato contro un server.

### 17.15 I comandi di chi mantiene il progetto: copia, ripresa, caricamento, controlli

Sostituiscono V1, V2, P6 e V3 di 17.8 e aggiungono C7 a V6. Segnaposti:
`<indirizzo>` e `<utente>`. Sul PC PowerShell dalla radice del
progetto; sul server bash.

**C0. Server, prima della copia**

```sh
uname -m; nproc; free -h; df -h /; swapon --show
lscpu | grep -E 'Model name|Thread|Core|Socket|Hypervisor'
sudo docker version --format '{{.Server.Version}}'; sudo docker compose version
sudo docker info --format '{{.Driver}}'
systemctl is-enabled docker
mkdir -p ~/abetone/immagini ~/abetone/misure
sudo ufw status verbose | tee ~/abetone/misure/ufw-prima.txt
sudo install -d -m 755 -o root -g root /opt/abetone-prova
sudo install -d -m 700 -o root -g root /etc/abetone-prova
```

Atteso: `x86_64`, 4, circa 7,7 GiB, più di 70 GB liberi, `29.10.2`,
Compose `5.8.1`, il nome dell'archivio delle immagini (per C4),
`enabled`, `ufw` attivo con la sola porta SSH in entrata.

**C1. PC, la copia del file lungo con `sftp`**

```powershell
Set-Location ..\dati-grezzi\docker\g3
sftp -o ServerAliveInterval=30 <utente>@<indirizzo>
```

Al prompt `sftp>`:

```
cd abetone/immagini
put abetone-g3-7957ce0.tar
bye
```

Poi `Set-Location ..\..\..\abetone-rag` per tornare alla radice, e i due
file piccoli:

```powershell
scp docker\compose.yaml <utente>@<indirizzo>:abetone/
scp ..\dati-grezzi\prova\carico-2026-12\a4\domande_r2.jsonl <utente>@<indirizzo>:abetone/misure/
```

**C2. Se la copia si interrompe: ripresa**

Di nuovo dalla cartella `..\dati-grezzi\docker\g3`:

```powershell
sftp -o ServerAliveInterval=30 <utente>@<indirizzo>
```

e al prompt:

```
cd abetone/immagini
reput abetone-g3-7957ce0.tar
bye
```

`reput` riparte dalla dimensione del file già sul server. Che il file
sia giusto lo dice solo C3: se l'impronta non torna, si cancella il file
sul server (`rm ~/abetone/immagini/abetone-g3-7957ce0.tar`) e si rifà
C1.

**C3. Server, il file dopo la copia**

```sh
stat -c '%s %n' ~/abetone/immagini/abetone-g3-7957ce0.tar
sha256sum ~/abetone/immagini/abetone-g3-7957ce0.tar
```

Atteso: `1214794752` e
`205894acc4230051fd812d7292fd35313adc6e10d53eefcf10c2307a1147c243`
(lo stesso valore di 17.14, in minuscolo). Dimensione più piccola: C2.
Dimensione giusta e impronta diversa: si cancella e si rifà C1. Nessun
`docker load` prima che C3 passi.

**C4. Server, caricamento e controlli d'identità (S0)**

```sh
sudo docker load -i ~/abetone/immagini/abetone-g3-7957ce0.tar
sudo docker image inspect abetone-ambiente:1 abetone-prova:7957ce0 --format '{{.Id}}'
sudo docker run --rm --network none abetone-prova:7957ce0 sh -c 'find /opt/hf/hub /app -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum'
sudo docker run --rm --network none abetone-prova:7957ce0 sh -c 'sha256sum /opt/hf/hub/models--*/snapshots/*/model.safetensors /app/data/db/comune.sqlite'
sudo docker run --rm --network none abetone-prova:7957ce0 python -c "import sqlite3, hashlib; print(hashlib.sha256('\n'.join(sqlite3.connect('file:/app/data/db/comune.sqlite?mode=ro', uri=True).iterdump()).encode()).hexdigest())"
```

Atteso:
- i due Id: con l'archivio di containerd `sha256:e48f89f6…1ba2` e
  `sha256:65ce8b2e…25cb7`; con l'archivio classico `sha256:12380ec9…b48e`
  e `sha256:8b3a00d9…c035` (tabella di 17.14);
- l'elenco: `01d4b255c756959776cbe3eb6111438775140ca80241800c0d4a3458e81e8c7f`;
- `43950684…5d046` per il riordino, `eaa086f0…917b` per la ricerca,
  `4db53eeb…bb83` per `comune.sqlite`;
- il SQLite ricreato: `cdeed3bf433a1224c44df2722b3f18a03526cffb4cb7a587127356f73c20850f`.

Uno diverso: stop (S0), nessun contenitore dell'app parte.

**C5. Server, i due file di avvio e dei segreti**

```sh
sudo install -m 644 -o root -g root ~/abetone/compose.yaml /opt/abetone-prova/compose.yaml
sudo install -m 644 -o root -g root /dev/null /opt/abetone-prova/avvio.env
sudoedit /opt/abetone-prova/avvio.env
sudo install -m 600 -o root -g root /dev/null /etc/abetone-prova/app.env
sudoedit /etc/abetone-prova/app.env
sudo stat -c '%a %U:%G %n' /etc/abetone-prova /etc/abetone-prova/app.env /opt/abetone-prova/avvio.env /opt/abetone-prova/compose.yaml
sudo grep -c -E '^(ANTHROPIC_API_KEY|DATABASE_URL|DATABASE_URL_DOMANDE|COMMIT_APP)=.' /etc/abetone-prova/app.env
sudo grep -c '^RAG_PROFILO' /etc/abetone-prova/app.env
```

`/opt/abetone-prova/avvio.env` (`root:root`, `644`):

```
IMMAGINE=abetone-prova:7957ce0
FILE_AMBIENTE=/etc/abetone-prova/app.env
RAG_PROFILO=prova
```

`/etc/abetone-prova/app.env` (`root:root`, `600`, nella cartella `700`),
con i segnaposti al posto dei valori:

```
ANTHROPIC_API_KEY=<la chiave dedicata al server>
DATABASE_URL=<l'indirizzo dei secrets dell'app di prova, con utente <ruolo_lettura> (con il pooler <ruolo_lettura>.<rif_progetto>) e la sua parola d'ordine, e in fondo connect_timeout=10>
DATABASE_URL_DOMANDE=<l'indirizzo dell'utente del registro, come nei secrets dell'app di prova>
COMMIT_APP=7957ce054e7e1f37ca41549c45692707309a6fd8+server
```

`connect_timeout=10` va dopo `?` se l'indirizzo non ha parametri, dopo
`&` se ne ha. Niente virgolette, niente spazi intorno a `=`. Mai
l'utente proprietario. Atteso dai controlli: `700 root:root`, `600
root:root`, `644 root:root` due volte; `4`; `0`.

**C6.** R2 e motore (V5 di 17.8), poi l'app (V6).

**C7. Server, dopo `up -d` (aggiunta 1)**

```sh
sudo ss -ltnp | grep ':8501'
sudo ufw status verbose | diff ~/abetone/misure/ufw-prima.txt - && echo "ufw invariato"
```

Atteso: righe solo con `127.0.0.1:8501` (il processo di Docker che
inoltra la porta); `ufw invariato`. Una riga con `0.0.0.0:8501`,
`*:8501` o `[::]:8501`: `$C down` subito, e ci si ferma.

**C8. PC, l'inoltro SSH per il browser** (17.4)

```powershell
Get-NetTCPConnection -LocalPort 8501 -State Listen -ErrorAction SilentlyContinue
ssh -N -L 8501:127.0.0.1:8501 -o ExitOnForwardFailure=yes -o ServerAliveInterval=30 <utente>@<indirizzo>
```

Il primo comando non deve stampare niente. La finestra del secondo resta
aperta; il browser su `http://localhost:8501`; `Ctrl+C` chiude. In
un'altra finestra: `Test-NetConnection <indirizzo> -Port 8501` →
`TcpTestSucceeded : False`.

### 17.16 Giro 3: esiti sul server (11/12/2026)

Comandi lanciati a mano da chi mantiene il progetto, che ha riportato i
numeri. Claude Code non si è collegato al server né al registro e non ha
chiamato il modello. Le 20 domande di S4 e S5 le ha fatte chi mantiene il
progetto dal browser, attraverso l'inoltro SSH (circa 1 $, stima; il
costo vero è nella console). Immagine `abetone-prova:7957ce0`, profilo
`prova`.

| # | Atteso | Ottenuto | Esito |
|---|---|---|---|
| S0 | file, Id, elenco e impronte uguali al PC (17.14) | file di 1.214.794.752 byte, sha256 `205894ac…1147c243`; Docker con `overlayfs` (archivio di containerd), Id `e48f89f6…` e `65ce8b2e…`; elenco `01d4b255…e81e8c7f`; modelli `43950684…5d046` ed `eaa086f0…917b`; `comune.sqlite` `4db53eeb…bb83`; SQLite ricreato `cdeed3bf…850f` | **passa** |
| S1 | R2: 21 righe identiche al PC, complessiva `2860cde2c1cbf49c` | 22 righe (21 domande e la complessiva), complessiva `2860cde2c1cbf49c`; `Compare-Object` con `r2_postgres.txt` del PC senza uscita. Tempo 5 min 23 s (sul PC circa 6 minuti, giro A4, fermata 3) | **passa** |
| S2 | (i) sotto 60 s; (ii) sotto 120 s | (i) `up -d` alle 14:15:47, `healthy` alle 14:15:54: **7 s**; (ii) **13,5 s**, "1958 frammenti, 1564 contesti", 4 thread di torch (in locale, giro 2: 17,3 s con 1.187 righe). Processore: Intel Core Processor (Broadwell, IBRS), 4 CPU, 7,8 GiB | **passa** |
| S3 | 8501 solo su `127.0.0.1`, `ufw` invariato, porta chiusa da fuori, pagina | `ss`: solo `127.0.0.1:8501` (`docker-proxy`); `ufw invariato`; `compose ps`: `Up (healthy)`, `127.0.0.1:8501->8501/tcp`; da una rete esterna `TcpTestSucceeded False`. Pagina: "Prototipo in prova", archivio su Postgres, impronta `03472bc0`; le caselle di selezione usate nelle domande (osservazioni 3 e 5 in coda) | **passa** |
| S4 | mediana del tempo di recupero sulle 10 domande fino a 8 s, almeno 7 valori (17.13) | tempi in s, per numero di domanda: 1 "-", 2 6,96, 3 7,04, 4 "-", 5 6,86, 6 6,95, 7 6,89, 8 7,08, 9 8,10, 10 non copiata; 11 "-", 12 "-", 13 6,77, 14 "-", 15 7,10, 16 non copiata, 17 6,50, 18 6,92, 19 "-", 20 7,52. **Sulle prime 10: 7 valori, mediana 6,96 s**; su tutte e 20: 12 valori, mediana 6,96 s (6,955); massimo 8,10 s | **passa con poco margine** |
| S5 | `VmHWM` sotto 2.700 MB, nessun riavvio | **1.952.748 kB** (circa 1.907 MB) alla domanda 20, fermo dalla domanda 3; stessa ora di avvio in tutte le righe; contenitore `running healthy`, 0 riavvii, `OOMKilled false`; a riposo 1,047 GiB su 4 GiB (`docker stats`) | **passa** |
| S6 | righe distinguibili, profilo, impronte | 20 righe con `commit` che finisce per `+server`, una per domanda; una sola combinazione: profilo `prova`, `impronta_archivio` `9b9867f9…bbd2ec61`, `impronta_sqlite` `4db53eeb…bb83` | **passa** |
| S7 | guasti | non fatto: lo farà chi mantiene il progetto in un secondo momento (comandi sotto) | aperto |
| S7, **12/12/2026** | guasti, fatti con E11 della sezione 18 (18.19.5) | (a) `kill 1`: riavvii da 0 a 1, `running healthy`, ripartita nello stesso secondo; (b) riavvio del server alle 21:47:56, avvio del sistema 21:48:09, senza comandi a mano: Docker `active`, contenitore `running healthy` partito alle 20:48:20 UTC, `OOMKilled false`, 8501 solo su `127.0.0.1`, `ufw invariato`. Connessioni del contenitore durante una domanda: facoltative, non fatte | **passa** |

**Il tempo, a confronto.** Mediana del tempo di recupero: **Streamlit
4,24 s** (R4 del giro A4), **server 6,96 s**, **soglia 8 s**: passa,
con 1,04 s di margine. Il server è circa il 64% più lento di Streamlit e
vicino al PC (riordino di 30 coppie in 7,0-7,2 s, 16.5): conta la
velocità del singolo processore, come previsto in 16.5. Una domanda è
già sopra la soglia (la 9, 8,10 s). `vmstat` non è stato raccolto: la
regola lo chiedeva per spiegare un tempo oltre 8 s. La leva principale
sul tempo, da misurare, è **meno candidati da riordinare**
(`docs/coda.md`, "Giro 3 del piano Docker, esiti", voce 1): un cambio
del motore, con rimisura e regola scritta prima; non in questo piano.

**La memoria, a confronto.** Server: 1.952.748 kB, fermo dalla terza
domanda. Streamlit, giro A4: 2.031.040 kB nella serie, 2.223.416 kB dopo
circa 20 domande, salito a scatti. Sul server, con 20 domande, la salita
a scatti non si è vista. È un dato per la riga 131 dell'indice, non una
spiegazione.

**L'ora di avvio della diagnosi.** Nelle righe 13:20:18 UTC, il
contenitore è partito alle 13:15:48 UTC: la diagnosi segna la prima
apertura della pagina (`stato_del_processo` in `st.cache_resource`,
`app/app.py`), non la partenza del processo. Con 0 riavvii non è un
riavvio.

**Stato del giro 3**: S0-S6 passano; il giro resta aperto per S7. Sono
3 giri su 4 del tetto; la riserva non è stata usata.
**(12/12/2026) S7 passa** (riga sopra, e 18.19.5): **giro 3 chiuso**,
3 giri su 4 del tetto.

#### S7: i comandi, pronti e non lanciati

Sul server, con l'app accesa. Prima le connessioni, poi `kill 1`, per
ultimo il riavvio del server.

```sh
sudo nsenter -t "$(sudo docker inspect -f '{{.State.Pid}}' abetone-prova)" -n ss -tn
```
Le connessioni aperte dal contenitore, lanciate mentre l'app risponde a
una domanda. Atteso: indirizzi remoti solo sulla porta 443 (il modello)
e sulla porta di Postgres (5432 o 6543). Un'altra porta: stop, si
riporta. Costa una domanda; si può saltare.

```sh
sudo docker exec abetone-prova sh -c 'kill 1'
sleep 30; sudo docker inspect -f '{{.RestartCount}} {{.State.Status}} {{.State.Health.Status}} {{.State.StartedAt}}' abetone-prova
```
Uccide il processo dell'app e controlla che riparta da solo. Atteso: `1
running healthy` e un'ora di partenza nuova; se dice `starting`, si
rilancia la seconda riga dopo qualche secondo. Se il contenitore resta
fermo: la politica di riavvio non è quella del compose; stop.

```sh
systemctl is-enabled docker
sudo reboot
```
Controlla che Docker parta con il sistema (atteso `enabled`), poi
riavvia il server. La connessione SSH cade.

Dopo qualche minuto, di nuovo `ssh <server>`:

```sh
sudo docker inspect -f '{{.State.Status}} {{.State.Health.Status}} {{.State.StartedAt}} {{.State.OOMKilled}}' abetone-prova
sudo ss -ltnp | grep ':8501'
sudo ufw status verbose | diff ~/abetone/misure/ufw-prima.txt - && echo "ufw invariato"
```
Atteso: `running healthy`, l'ora di partenza dopo il riavvio, `false`;
solo `127.0.0.1:8501`; `ufw invariato`. Contenitore fermo: `sudo
systemctl enable docker`, poi si rifà. Poi l'inoltro dal PC (17.15, C8)
e una pagina aperta, senza domande: nella diagnosi della prossima
domanda l'ora di avvio sarà quella nuova.

---

## 18. Accesso dall'esterno all'app sul server (proposta dell'11/12/2026)

**Approvata l'11/12/2026** da chi mantiene il progetto, con le
decisioni e le aggiunte di 18.16 (due sere e punti di fermata in 18.17;
prima del collegamento, 18.18). Il testo qui sotto è quello della
proposta; le correzioni portano "Corretto dopo l'approvazione".
**Corretta il 12/12/2026** (18.19): collegamento d'ingresso con cookie e
limiti nuovi; T1-T3 di 18.10 sono sostituiti dalla versione applicata in
18.19.1. **Fatta il 12/12/2026**: esiti in 18.19.5. **Corretta di nuovo
il 12/12/2026 sera** (18.20): anche chi entra con nome e parola d'ordine
riceve il cookie d'ingresso. Fatta e provata lo stesso giorno.

**Come si toglie l'accesso, oggi** (riassunto del 14/12/2026 di 18.5,
18.12, 18.19.4 e 18.20; se c'è un dubbio valgono quelle). Chi entra con il
collegamento d'ingresso o con nome e parola d'ordine riceve un cookie di
30 giorni. Cambiare la parola d'ordine quindi non toglie l'accesso a chi
è già entrato. Per togliere l'accesso a tutti si cambia il codice
(18.19.4, atteso `4 (codice)`): il cambio annulla il collegamento e tutti
i cookie, anche quelli ottenuti con la parola. Dopo il cambio si entra
ancora con la parola d'ordine. Per chiudere anche questa strada si cambia
la parola (18.5), dopo il codice. A server fermo si chiude senza toccare
il server (18.12): si cancella la riga DNS, oppure si revoca la chiave del
modello nella console (la pagina si apre, ma le domande falliscono).

**PROPOSTA da approvare** (testo della proposta). Scritta da Claude Code l'11/12/2026, giro di
sola proposta: nessun codice, nessuna rete, nessun Postgres, nessun
collegamento al server, nessuna chiamata al modello, nessun commit.
Stato: `main` a `0a5e415`, pulito; pytest 2504 passed, 3 deselected, 2
xfailed; ruff 11.

Letti: questo piano (sezioni 6, 8 per C6, 11, 12, 16.3, 16.7, 17 e
17.16), `docs/piano-verso-la-demo.md` (F.8), `docker/compose.yaml`,
`docker/Dockerfile`, `docker/prova.env.esempio`, `.streamlit/config.toml`,
`app/app.py` (solo la ricerca di `AVVISO_PROTOTIPO` e
`RIGA_SALVATAGGIO`), la roadmap (ordine dei passi, passo 21), la coda e
l'indice (righe 134-146). Letto anche il codice di Streamlit 1.63.0
installato nel `.venv`, la stessa versione fissata in `requirements.txt`
e quindi nell'immagine: `web/server/starlette/starlette_websocket.py`
(`_is_origin_allowed`, `_is_host_allowed`) e
`web/server/server_util.py` (`is_url_from_allowed_origins`). Nessuna
pagina web letta: quello che scrivo su nginx, certbot, Let's Encrypt e
Caddy viene da conoscenza generale, non verificata su fonti in questo
giro; i punti in dubbio sono in 18.14.

**Segnaposti.** `<dominio>` il dominio comprato; `<prova.dominio>` il
sottodominio di prova, `<prova>` la sua prima parte; `<indirizzo>`
l'indirizzo IPv4 del server; `<utente>` l'utente SSH; `<utente_web>` il
nome comune che la finestra della parola d'ordine chiede;
`<porta_ssh>` la porta SSH aperta oggi. I valori veri stanno solo sul
server, nel pannello del dominio e nei tuoi comandi, mai in un file del
repository.

**Calendario.** Oggi venerdì 11/12. Tutto fatto e provato entro domenica
13 sera; da lunedì 14 sera a venerdì 18 il server non si tocca (18.12
dice che cosa gira da solo e come si chiude l'accesso senza toccarlo).

### 18.0 Da dove si parte

- **C'è**: l'app `abetone-prova:7957ce0`, profilo `prova`, pubblicata
  solo su `127.0.0.1:8501` (S3); `ufw` con la sola porta SSH; accesso SSH
  solo con chiave; la riga "Prototipo in prova" e la riga del
  salvataggio delle domande visibili nella pagina (S3; `AVVISO_PROTOTIPO`
  e `RIGA_SALVATAGGIO` in `app/app.py`); la chiave del modello dedicata
  al server con limite di spesa (G3-4).
- **Manca**: il nome, il certificato, il programma davanti all'app, le
  porte 80 e 443, la parola d'ordine. S7 (i guasti) è ancora aperto
  (17.16).
- **Non cambia**: l'app, l'immagine, `compose.yaml`, `avvio.env`,
  `app.env`. Il proxy parla con l'app su `127.0.0.1:8501`, come oggi
  l'inoltro SSH, che resta utilizzabile.

### 18.1 Il programma davanti all'app: tre strade

| | A. nginx e certbot installati sul server (pacchetti di Ubuntu) | B. Caddy installato sul server (deposito di Caddy) | C. Caddy in un contenitore accanto all'app |
|---|---|---|---|
| Certificato e rinnovo | certbot, verifica sulla porta 80 con una cartella dedicata (webroot); rinnovo con il timer di systemd `certbot.timer`; nginx si ricarica dopo il rinnovo con un comando registrato al primo certificato | dentro il programma, senza timer né comandi | come B |
| Connessione sempre aperta di Streamlit (WebSocket) | righe esplicite (`proxy_http_version 1.1`, `Upgrade`, `Connection`, tempo di lettura lungo): se mancano, la pagina resta su "Connecting" o cade dopo 60 s senza traffico | senza righe in più | come B |
| Parola d'ordine al proxy | `auth_basic`, file con l'impronta bcrypt scritto da `htpasswd`, che chiede la parola senza mostrarla | `basic_auth`, impronta da `caddy hash-password` | come B |
| Limite di richieste | nel programma (`limit_req`, `limit_conn`) | **non nel programma standard**: un modulo esterno e una costruzione propria di Caddy | come B, con un'immagine costruita da te |
| Registro con indirizzi ridotti | `log_format` con una `map` | filtro degli indirizzi nel programma | come B |
| Aggiornamenti di sicurezza | nginx è nel deposito principale di Ubuntu: arrivano con gli aggiornamenti automatici del sistema (sezione 6); certbot è nel deposito `universe` | deposito esterno, non compreso negli aggiornamenti automatici predefiniti, che prendono solo i depositi di Ubuntu | a mano, cambiando l'immagine |
| Firewall | `ufw` decide su 80 e 443 come per ogni programma del sistema | come A | **Docker scavalca `ufw`** per le porte pubblicate (sezione 6): 80 e 443 sarebbero aperte comunque, e `ufw status` non lo direbbe |
| Fonti nuove sul server | nessuna: il deposito di Ubuntu è già in uso | un deposito e la sua chiave | Docker Hub, e un secondo file compose o una modifica di `compose.yaml` |
| Lavoro a mano | circa 90 righe di configurazione, tutte scritte in 18.10; certbot non tocca i file di nginx | circa 30 righe | circa 30 righe più il file compose |
| Ritorno indietro | togliere un collegamento in `sites-enabled` o fermare nginx; l'app non cambia | come A | `compose down` del proxy |

nginx e certbot in due contenitori: le difficoltà di C, più il rinnovo da
coordinare fra i due; scartata.

**Raccomando A.** Tutto quello che il compito chiede (certificato con
rinnovo, WebSocket, parola d'ordine con impronta, limite di richieste,
intestazioni, registro con indirizzi ridotti) sta nei pacchetti di
Ubuntu, senza moduli né depositi nuovi; gli aggiornamenti di sicurezza
arrivano da soli, e conta con una settimana a server fermo; `ufw` resta
la verità sulle porte; certbot con la cartella dedicata non modifica la
configurazione di nginx, che è tutta scritta qui e leggibile. Il prezzo:
più righe da incollare, e la configurazione del WebSocket esplicita (se
è sbagliata, la prova E5 lo mostra subito). B è più corta, ma lascerebbe
fuori il limite di richieste o chiederebbe una costruzione propria.

**L'app resta non raggiungibile direttamente**: `compose.yaml` la
pubblica solo su `127.0.0.1`; nginx la raggiunge da lì; la 8501 non entra
mai in `ufw`.

### 18.2 Il certificato

**Che cosa serve.** Il nome che punta al server (18.3); la porta 80
aperta, perché Let's Encrypt verifica il nome chiedendo un file sotto
`/.well-known/acme-challenge/`, che certbot scrive in `/var/www/acme`;
certbot; l'accettazione delle condizioni di Let's Encrypt, che dai tu
con `--agree-tos` (decisione E-12). **Nessuna email**:
`--register-unsafely-without-email`, così presso il servizio non resta
un dato personale; si perdono solo gli avvisi per email, che il rinnovo
automatico rende superflui.

**Prima una prova a vuoto, poi quello vero.** `--dry-run` usa l'ambiente
di prova di Let's Encrypt, con limiti larghi; il servizio vero limita i
tentativi falliti per nome in un'ora. Un errore di DNS o di porta si
scopre così senza consumare quei tentativi.

**Rinnovo.** `certbot.timer` gira due volte al giorno e rinnova quando
al certificato resta circa un terzo della durata. Il comando
`systemctl reload nginx`, registrato con `--deploy-hook` al primo
certificato, fa leggere a nginx il certificato nuovo. La porta 80 resta
aperta per sempre: serve al rinnovo. Durata del certificato: 90 giorni
nella configurazione che conosco; Let's Encrypt ha annunciato durate più
brevi negli anni prossimi (non verificato, 18.14): non cambia niente,
perché conta solo che il rinnovo automatico funzioni.

**Come si controlla che il rinnovo funzioni** (E10):

```sh
systemctl list-timers certbot.timer
sudo certbot renew --dry-run
sudo certbot certificates
sudo grep -E '^(authenticator|webroot_path|renew_hook)' /etc/letsencrypt/renewal/<prova.dominio>.conf
```

Atteso: il timer con la prossima esecuzione entro 12 ore; "all simulated
renewals succeeded" (o la frase equivalente); la data di scadenza;
`authenticator = webroot`, la cartella `/var/www/acme`, `renew_hook =
systemctl reload nginx`. In più, una data in calendario: `sudo certbot
certificates` una settimana dopo il primo rinnovo previsto (circa 60
giorni dopo il rilascio), per vedere la scadenza spostata.

La chiave privata del certificato sta solo in
`/etc/letsencrypt/live/<prova.dominio>/`, leggibile da `root`; non si
copia altrove.

### 18.3 DNS

**La riga che crei nel pannello del dominio**:

| Tipo | Nome | Valore | TTL |
|---|---|---|---|
| A | `<prova>` | `<indirizzo>` | 300 s |

- **Nessuna riga AAAA** (decisione E-2): se ce n'è una sbagliata, Let's
  Encrypt prova prima IPv6 e il certificato fallisce. Se il server ha
  IPv6 e lo vorrai usare, si aggiunge dopo, con la sua prova.
- **Prima di crearla**: nel pannello, nessun'altra riga con lo stesso
  nome (un CNAME impedisce la riga A) e nessuna riga `*` di una pagina di
  parcheggio del registrar che risponda al posto del server.
- **TTL 300 s**: se il valore è sbagliato, la correzione arriva in pochi
  minuti; lo stesso se lo cancelli per chiudere l'accesso (18.12).

**Il controllo dal PC, prima di chiedere il certificato** (E0):

```powershell
Resolve-DnsName <prova.dominio> -Type A -Server 1.1.1.1 -DnsOnly
Resolve-DnsName <prova.dominio> -Type A -Server 8.8.8.8 -DnsOnly
Resolve-DnsName <prova.dominio> -Type AAAA -Server 1.1.1.1 -DnsOnly
```

Atteso: dai due servizi di risoluzione pubblici una sola riga A con
`<indirizzo>`; per AAAA nessuna risposta con un indirizzo (al più la riga
SOA del dominio). L'indirizzo del server lo confronti con il pannello del
fornitore o con `ip -4 -brief addr show scope global` sul server (se il
fornitore usa un indirizzo privato sull'interfaccia, vale il pannello).

Il secondo controllo, dopo N4-N5 (E1), è la strada che userà Let's
Encrypt: un file di prova nella cartella della verifica, letto dal PC
con il nome.

### 18.4 Firewall

| Porta | Stato | Perché |
|---|---|---|
| `<porta_ssh>`/tcp | aperta, come oggi | accesso tuo e inoltro SSH |
| 80/tcp | **si apre** | verifica e rinnovo del certificato; rinvio a HTTPS |
| 443/tcp | **si apre** | l'app, con la parola d'ordine |
| 8501 | **chiusa**, solo su `127.0.0.1` | la garanzia vera è `127.0.0.1:8501` in `compose.yaml`: Docker scavalca `ufw` per le porte pubblicate, quindi `ufw` da solo non basterebbe; si controlla con `ss` e da fuori |
| tutte le altre, 443/udp compresa | chiuse | nessun HTTP/3 |

Se il fornitore ha anche un firewall nel suo pannello, oltre a `ufw`, le
porte 80 e 443 vanno aperte anche lì (non so se c'è: 18.14).

**Controlli** (N1, N5, N7 e E3):

```sh
sudo ufw status verbose | diff ~/abetone/misure/ufw-prima-g4.txt -
sudo ss -ltnp
```

Atteso dopo N7: in `diff` solo le righe nuove di 80/tcp e 443/tcp (per
IPv4 e, se `ufw` gestisce IPv6, per IPv6); in `ss`, su tutte le
interfacce (`0.0.0.0`, `[::]` o `*`) solo `<porta_ssh>` (sshd), 80 e 443
(nginx); la 8501 solo con `127.0.0.1:8501` (docker-proxy); altre righe
solo su `127.0.0.x` (per esempio il risolutore DNS del sistema). Ogni
altra porta su tutte le interfacce: si riporta, anche se `ufw` la blocca.

### 18.5 La parola d'ordine comune

**Dove**: nel proxy, `auth_basic` di nginx; l'app non la vede. nginx
toglie le credenziali prima di inoltrare la richiesta
(`proxy_set_header Authorization ""`).

**Come si imposta senza scriverla in chiaro.**
`sudo htpasswd -c -B /etc/nginx/abetone-prova.htpasswd <utente_web>`
chiede la parola due volte al prompt, senza mostrarla: non finisce nella
storia della shell né in un file. Nel file resta solo
`<utente_web>:$2y$…`, l'impronta bcrypt. Il file è `root:www-data`,
permessi `640`: lo leggono solo `root` e i processi di nginx. La parola:
lunga e casuale (almeno 20 caratteri), generata e tenuta nel tuo gestore
di parole d'ordine; la mandi a chi valuta **per un canale diverso** da
quello del collegamento.

**Come si cambia.**

```sh
sudo htpasswd -B /etc/nginx/abetone-prova.htpasswd <utente_web>
sudo systemctl restart nginx
```

Senza `-c`, che ricreerebbe il file. nginx rilegge il file a ogni
richiesta, quindi la parola nuova vale subito per chi entra (da
confermare con la prova di 18.9, nota a E5). Il `restart` (non `reload`,
che lascia vivere le connessioni aperte) chiude i WebSocket già aperti:
al ricollegamento la pagina chiede di nuovo la parola.

**Corretto il 12/12/2026** (18.20): chi è già entrato con la parola
d'ordine ha un cookie di 30 giorni, e il cambio della parola non gli
toglie l'accesso; vale solo per chi entra senza cookie. Per togliere
l'accesso a tutti si cambia il codice (18.19.4).

**Funziona con la connessione sempre aperta di Streamlit?** Sì, per come
funzionano le due cose; non è ancora provato con un telefono.
- La pagina e i suoi file sono richieste normali: il browser chiede la
  parola alla prima e poi la manda da solo a ogni richiesta verso lo
  stesso nome.
- Il WebSocket si apre con una richiesta HTTP (`GET /_stcore/stream` con
  `Upgrade`): il browser ci allega le stesse credenziali, nginx le
  controlla lì, e la connessione aperta non si ricontrolla più. Per
  questo un cambio di parola non chiude le pagine aperte senza il
  `restart`.
- **Dal lato di Streamlit non serve nessun cambio.** Nel codice di
  Streamlit 1.63.0 (`_is_origin_allowed`) il WebSocket si accetta se
  l'`Origin` del browser è uguale all'`Host` della richiesta; con
  `proxy_set_header Host $host` lo è, e il controllo con la lista degli
  indirizzi ammessi (quello che chiedeva l'indirizzo pubblico a un
  servizio esterno, 16.3) non si raggiunge. `server.allowedHosts` è vuoto
  di predefinito, quindi ogni `Host` è accettato. Questo corregge 16.7:
  `STREAMLIT_BROWSER_SERVER_ADDRESS` può restare `localhost`, l'app non
  si ricrea e la misura del tempo resta quella di S4.
- **Non verificato**: Safari su iPhone. In passato ci sono state
  differenze tra browser nell'invio delle credenziali al WebSocket; non
  ho potuto controllare lo stato di oggi (18.14). La prova E5 col
  telefono lo dice. Se fallisce, **non si toglie la parola d'ordine dal
  WebSocket**: è il canale delle domande, e senza parola chiunque potrebbe
  farne. Ci si ferma e si decide (Soluzione migliore per l'accesso
  dall'esterno, in fondo).

**Che cosa non fa.** Una parola comune non distingue le persone: chi la
ha può farla circolare. Il tetto della spesa resta il limite sulla chiave
del modello (G3-4), non la parola.

### 18.6 Protezioni minime

**Limite di richieste.**
- `limit_req`: 5 richieste al secondo per indirizzo, con una scorta di 80
  servite subito (`nodelay`); oltre, risposta 429. `limit_conn`: 20
  connessioni contemporanee per indirizzo, oltre 429.
- Perché questi numeri: la pagina di Streamlit al caricamento chiede
  qualche decina di file insieme (stima, non contata: E8 la misura), e
  più persone sulla rete mobile possono uscire dallo stesso indirizzo.
- `limit_req` agisce prima del controllo della parola d'ordine (ordine
  delle fasi di nginx): rallenta anche chi prova parole a caso; con una
  parola casuale di 20 caratteri provare è comunque inutile.
- **Che cosa non fa: non conta le domande.** Le domande viaggiano dentro
  il WebSocket, una connessione sola, e il proxy non le vede come
  richieste. Il limite di domande per sessione e per giorno è il passo 21,
  nell'app (decisione E-9); oggi il tetto vero è il limite di spesa della
  chiave.

**Niente indicizzazione dai motori di ricerca.**
- Tutto è dietro la parola d'ordine: un programma che indicizza riceve
  solo 401.
- `X-Robots-Tag: noindex, nofollow, noarchive` su ogni risposta, 401
  comprese, anche sul rinvio della porta 80.
- `/robots.txt` senza parola d'ordine, con `Disallow: /`.
- Chi arriva dall'indirizzo IP o con un altro nome non riceve niente:
  sulla 80 nginx chiude la connessione (444), sulla 443 rifiuta il
  negoziato TLS (`ssl_reject_handshake`).
- **Il nome diventa pubblico comunque** appena il certificato è emesso: i
  certificati finiscono nei registri pubblici della trasparenza dei
  certificati, che i programmi di scansione leggono. Per questo la porta
  443 si apre **solo dopo** che la parola d'ordine è attiva e provata da
  dentro il server (N7).

**Intestazioni di sicurezza**, su ogni risposta del nome di prova:

| Intestazione | Valore | Perché |
|---|---|---|
| `Strict-Transport-Security` | `max-age=86400` | il browser usa solo HTTPS per un giorno; corto durante la prova, così si può tornare indietro (decisione E-5); niente `includeSubDomains`, che toccherebbe gli altri nomi del dominio |
| `X-Content-Type-Options` | `nosniff` | il browser non indovina il tipo dei file |
| `X-Frame-Options` | `SAMEORIGIN` | nessun altro sito mette l'app in una cornice; non `DENY`, perché Streamlit può usare cornici dello stesso sito per alcuni componenti (non controllato se l'app ne usa) |
| `Referrer-Policy` | `no-referrer` | i collegamenti in uscita non portano l'indirizzo dell'app |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` | l'app non li usa |
| `X-Robots-Tag` | `noindex, nofollow, noarchive` | sopra |

In più `server_tokens off` (nginx non scrive la sua versione) e solo TLS
1.2 e 1.3. Una `Content-Security-Policy` **non** in questo giro: la pagina
di Streamlit usa stili e codice in linea, e una regola sbagliata la rompe;
va provata a parte (coda).

### 18.7 Log

| Registro | Dove | Che cosa contiene di chi visita | Per quanto |
|---|---|---|---|
| Accessi del nome di prova | `/var/log/abetone-prova/accessi.log` | ora, metodo, percorso **senza** la parte dopo `?`, esito, byte, durata, **indirizzo ridotto** (IPv4 con l'ultimo numero a 0; IPv6 solo i primi tre gruppi). Niente browser, niente pagina di provenienza, niente nome utente. Le domande non ci sono mai: viaggiano dentro il WebSocket | 7 file giornalieri più quello del giorno, poi cancellati (`logrotate`) |
| Errori del nome di prova | `/var/log/abetone-prova/errori.log` | parole d'ordine sbagliate, richieste respinte dal limite, errori verso l'app, con l'**indirizzo intero**: nginx lo scrive nelle righe di errore e lì non si può ridurre | come sopra |
| Chi arriva dall'IP o con altri nomi | niente | registro degli accessi spento | — |
| Limiti di richieste | solo in memoria | indirizzi in forma binaria, per contare | fino al riavvio di nginx |
| Log dell'app | `docker logs` | niente indirizzi: l'app vede solo la connessione locale di Docker (nginx non manda `X-Forwarded-For`) | invariato: 3 file da 10 MB |
| Registro delle domande | Postgres | niente indirizzi, come oggi; le domande sì (passo 20) | invariato; punto sulla privacy in E-10 |
| `ufw` | `/var/log/ufw.log` | pacchetti bloccati, con l'indirizzo di chi li manda (programmi di scansione, non visitatori dell'app) | rotazione del sistema, non cambiata (18.14) |
| certbot | `/var/log/letsencrypt/` | niente su chi visita | rotazione di certbot |

**Perché l'indirizzo intero negli errori, e per 7 giorni**: è il minimo
che serve per vedere chi prova parole d'ordine a caso o colpisce il
limite, e per bloccarlo se serve. Il resto resta ridotto (decisione E-6).

**Perché file e rotazione propri**, invece di cambiare la rotazione dei
registri di nginx in `/etc/logrotate.d/nginx`: quel file è del pacchetto,
e un file del pacchetto cambiato a mano può fermare gli aggiornamenti
automatici di nginx sulla domanda "tenere o sostituire". I file nuovi
stanno fuori da `/var/log/nginx/`, così le due rotazioni non si
sovrappongono.

### 18.8 Che cosa cambia nei file

**Sul server** (nuovi, salvo dove detto):

| File | Proprietario, permessi | Contenuto |
|---|---|---|
| `/etc/nginx/conf.d/abetone-prova.conf` | `root`, `644` | T1 (18.10): mappe, formato del registro, zone dei limiti |
| `/etc/nginx/sites-available/abetone-prova-http` | `root`, `644` | T2: porta 80 |
| `/etc/nginx/sites-available/abetone-prova-https` | `root`, `644` | T3: porta 443, parola d'ordine, intestazioni, inoltro |
| `/etc/nginx/sites-enabled/abetone-prova-http` e `-https` | collegamenti | si accendono uno alla volta |
| `/etc/nginx/sites-enabled/default` | **tolto** | la pagina di benvenuto di nginx |
| `/etc/nginx/abetone-prova.htpasswd` | `root:www-data`, `640` | una riga con l'impronta bcrypt |
| `/var/www/acme/` | `root`, `755` | cartella della verifica del certificato |
| `/var/log/abetone-prova/` | `root:adm`, `750` | i due registri |
| `/etc/logrotate.d/abetone-prova` | `root`, `644` | T4: rotazione giornaliera, 7 file |
| `/etc/letsencrypt/` | di certbot | certificato, chiave privata, configurazione del rinnovo |
| regole di `ufw` | — | 80/tcp e 443/tcp |

**Non cambiano**: `/opt/abetone-prova/compose.yaml` (resta la copia di
`docker/compose.yaml` del commit, con `127.0.0.1:8501`),
`/opt/abetone-prova/avvio.env`, `/etc/abetone-prova/app.env`, l'immagine,
il contenitore (che non si ricrea).

**Nel repository**: solo documenti. Nessun segreto: la parola d'ordine
esiste solo come impronta sul server e nel tuo gestore; la chiave del
certificato solo sul server; il nome solo sul server e nel pannello. I
testi T1-T4 qui sotto hanno i segnaposti; una copia della configurazione
di nginx nel repository, con i segnaposti, è una voce in coda.

### 18.9 Prove, con la regola scritta prima

Nell'ordine. Le domande con il modello le fai tu, dal browser.

| # | Prova | Passa | Non passa |
|---|---|---|---|
| E0 | DNS dal PC (18.3) | una riga A con `<indirizzo>` da tutti e due i servizi; nessun AAAA: avanti | si aspetta il TTL (al più un'ora, se c'era un valore vecchio), poi si corregge la riga; **nessun certbot** finché non passa |
| E1 | Strada della verifica: `curl.exe http://<prova.dominio>/.well-known/acme-challenge/prova.txt` dal PC | stampa `abetone-prova`: avanti | si guardano `ufw`, il firewall del fornitore e `sudo nginx -t`; nessun certbot |
| E2 | Certificato (N6) | la prova a vuoto passa, poi quello vero | al più **due** tentativi veri; al secondo fallito ci si ferma: la 80 resta aperta con il solo rinvio, la 443 non si apre, si riporta |
| E3 | Porte: `ss` e `ufw` (18.4); dal PC `Test-NetConnection` su `<prova.dominio>` alle porte 80, 443 e 8501, e su `<indirizzo>` alla 8501 | 80 e 443 `True`, 8501 `False` in tutti e due i casi; `ufw` con le sole righe nuove | 8501 raggiungibile: `$C down` subito (17.8), ci si ferma; un'altra porta aperta: si riporta |
| E4 | Risposte senza parola d'ordine, dal PC (comandi in N9) | `http://` → 301 verso `https://<prova.dominio>/`; `https://` → 401 con `WWW-Authenticate` e le sei intestazioni di 18.6; `/robots.txt` → 200 con `Disallow: /`; per indirizzo IP: sulla 80 nessuna risposta, sulla 443 negoziato rifiutato | **una risposta 200 dell'app senza parola d'ordine**: `sudo ufw delete allow 443/tcp` subito, ci si ferma; un'intestazione mancante: si corregge T3 e si rifà |
| E5 | Telefono con la rete mobile, **Wi-Fi spento**: lucchetto, parola d'ordine, pagina | lucchetto valido senza avvisi (certificato per `<prova.dominio>`); la richiesta della parola; una parola sbagliata respinta; con quella giusta la pagina con "Prototipo in prova", la riga del salvataggio, il menu degli enti | lucchetto con avviso: certificato o catena, si guarda `certbot certificates`; pagina ferma su "Connecting": WebSocket (T3 o 18.5), ci si ferma, la parola d'ordine non si toglie |
| E6 | Una domanda dal telefono; poi la pagina aperta senza toccarla per **10 minuti** e una seconda domanda senza ricaricare | due risposte con la riga di diagnosi | la seconda non parte o la pagina si ricollega: tempo di lettura del proxy (T3), si corregge e si rifà |
| E7 | **Tempo di recupero** dal PC, attraverso il nome pubblico: le domande 2, 3 e 5 di R4 (sul server in S4: 6,96, 7,04 e 6,86 s), dopo E6, con il motore già caricato | ogni "recupero" al più 8,10 s (il massimo visto in S4) e la mediana delle tre al più 8 s (la soglia di S4): non peggiore di quello misurato | il proxy non entra nel recupero, che si calcola nel contenitore prima di mandare la risposta: un valore peggiore vuol dire altro (processore sottratto). Si ripetono le tre con `vmstat 5` in una seconda finestra; nessuna correzione in questo giro; voce in coda; l'accesso può restare, con la decisione tua |
| E8 | Limite: dal server, 150 richieste di fila senza parola d'ordine verso il nome di prova (comando in N9; dal PC, in PowerShell, le richieste una dopo l'altra sono troppo lente per superare la scorta); la pagina del telefono di E5 | nel conto almeno qualche 429; nessun 429 nel caricamento della pagina | 429 nel caricamento: scorta a 150 in T3, `reload`, si rifà; nessun 429 nelle 150: si controlla `limit_req` in T3 |
| E9 | Registri dopo E5-E8 (comandi in N9) | in `accessi.log` indirizzi con l'ultimo numero a 0, nessun `?`; in `errori.log` la riga della parola sbagliata di E5 | un indirizzo intero in `accessi.log`: si corregge la `map` di T1 **prima** di dare il collegamento |
| E10 | Rinnovo (18.2) | prova a vuoto del rinnovo passata, timer attivo, file di rinnovo con `webroot` e `renew_hook` | si corregge prima di lunedì; il certificato vale comunque circa 90 giorni |
| E11 | **S7** (se E-7 è sì), per ultimo: `kill 1` e poi il riavvio del server (17.16). **Corretto dopo l'approvazione** (aggiunta 2): dopo il riavvio, **nessun comando di avvio a mano** prima del controllo di N10 | dopo il riavvio, da soli: Docker, nginx e `certbot.timer` `active`; nginx partito dopo l'ora di avvio del sistema; app `running healthy` con un'ora di partenza nuova, `OOMKilled false`; `ss` come 18.4; `ufw` uguale a dopo N7; 401 da dentro; la pagina dal telefono con la parola d'ordine | app ferma: come in 17.16 (`sudo systemctl enable docker`); nginx fermo: `sudo systemctl enable nginx`; poi un secondo riavvio e di nuovo il controllo. Se anche il secondo non passa: `sudo ufw delete allow 443/tcp` prima della settimana a server fermo, e il collegamento non si dà |

**Nota a E5, la parola d'ordine cambiata**: se vuoi provare il cambio
(18.5) prima di lunedì, dopo E9: cambio, `restart`, la parola vecchia
deve essere respinta e la nuova accettata. Facoltativa.

**Costo**: E6 2 domande, E7 3, E11 nessuna; circa 0,25 $ (stima della
fermata 5, 0,05 $ a domanda). Le 5 domande finiscono nel registro con
`+server`, come quelle di S4 (`COMMIT_APP` non cambia).

**Dopo E0-E10 passate**: il collegamento si può dare, con le decisioni
E-9 ed E-10. **Corretto dopo l'approvazione**: dopo E0-E11 e l'elenco
di 18.18. **Corretto il 12/12/2026** (18.19): E5 con la sola parola
d'ordine non passa su iPhone; si rifà con il collegamento d'ingresso
(C1). La correzione scritta in E8 (scorta a 150) è sostituita dalla zona
propria per `/static/`; si aggiungono le prove C1-C10 e L1-L4 di
18.19.3.

### 18.10 I comandi, in ordine, e come si torna indietro

`$C` è quello di 17.8:
`C="sudo docker compose --env-file /opt/abetone-prova/avvio.env -f /opt/abetone-prova/compose.yaml"`.
Sul server bash, sul PC PowerShell. Tempo stimato: N0 10 minuti più
l'attesa del DNS; N1-N8 60-75 minuti; prove 45 minuti; S7 15 minuti.
**In tutto 2-2,5 ore**, più una riserva per una correzione domenica.
**Corretto dopo l'approvazione**: in due sere, con i punti di fermata
di 18.17.

**N0. Pannello del dominio**: la riga A di 18.3. Poi E0 dal PC.
*Indietro*: si cancella la riga.

**N1. Server, stato di partenza**

```sh
sudo ufw status verbose | tee ~/abetone/misure/ufw-prima-g4.txt
sudo ss -ltnp | tee ~/abetone/misure/ss-prima-g4.txt
ip -4 -brief addr show scope global
lsb_release -ds; systemctl is-active unattended-upgrades
grep -rh 'Automatic-Reboot' /etc/apt/apt.conf.d/ 2>/dev/null
sudo docker inspect -f '{{.State.Status}} {{.State.Health.Status}}' abetone-prova
```

Atteso: la sola porta SSH; nessuno in ascolto su 80 e 443; l'indirizzo
(o un indirizzo privato: vale il pannello, 18.3); Ubuntu 24.04,
`active`; la riga `Automatic-Reboot` dice se il sistema si riavvia da
solo dopo gli aggiornamenti (serve a 18.12); `running healthy`.
*Indietro*: niente da togliere.

**N2. Server, i pacchetti**

```sh
sudo apt-get update
sudo apt-get install nginx certbot apache2-utils
nginx -v; certbot --version
sudo rm /etc/nginx/sites-enabled/default
sudo nginx -t && sudo systemctl reload nginx
```

nginx parte subito in ascolto sulla 80, ma `ufw` la tiene chiusa da
fuori. Atteso: nginx 1.24 (quella di Ubuntu 24.04, 18.14), `syntax is
ok`. *Indietro*: `sudo apt-get purge nginx nginx-common certbot
apache2-utils`, poi `sudo apt-get autoremove`.

**N3. Server, la parola d'ordine**

```sh
sudo htpasswd -c -B /etc/nginx/abetone-prova.htpasswd <utente_web>
sudo chown root:www-data /etc/nginx/abetone-prova.htpasswd
sudo chmod 640 /etc/nginx/abetone-prova.htpasswd
sudo stat -c '%a %U:%G %n' /etc/nginx/abetone-prova.htpasswd
sudo grep -c '^<utente_web>:\$2y\$' /etc/nginx/abetone-prova.htpasswd
```

Atteso: `640 root:www-data`; `1`. *Indietro*: `sudo rm
/etc/nginx/abetone-prova.htpasswd`.

**N4. Server, cartelle, configurazione comune, porta 80**

```sh
sudo install -d -m 755 /var/www/acme/.well-known/acme-challenge
sudo install -d -m 750 -o root -g adm /var/log/abetone-prova
sudoedit /etc/nginx/conf.d/abetone-prova.conf
sudoedit /etc/nginx/sites-available/abetone-prova-http
sudo ln -s /etc/nginx/sites-available/abetone-prova-http /etc/nginx/sites-enabled/
sudo grep -rln '<prova' /etc/nginx/
sudo nginx -t && sudo systemctl reload nginx
echo abetone-prova | sudo tee /var/www/acme/.well-known/acme-challenge/prova.txt
```

Nel primo `sudoedit` il testo T1, nel secondo T2, con `<prova.dominio>`
sostituito dal nome vero. Atteso: `grep` non stampa niente (nessun
segnaposto rimasto); `syntax is ok`. Se `nginx -t` segnala una direttiva
o una variabile doppia, è già definita in `/etc/nginx/nginx.conf`: si
toglie da T1 e si rifà (18.14). *Indietro*: `sudo rm
/etc/nginx/sites-enabled/abetone-prova-http
/etc/nginx/conf.d/abetone-prova.conf`, `sudo systemctl reload nginx`.

**N5. Server, porta 80**

```sh
sudo ufw allow 80/tcp
sudo ufw status verbose
```

Poi E1 dal PC, e sul server `sudo rm
/var/www/acme/.well-known/acme-challenge/prova.txt`. *Indietro*: `sudo
ufw delete allow 80/tcp`.

**N6. Server, il certificato**

```sh
sudo certbot certonly --webroot -w /var/www/acme -d <prova.dominio> --agree-tos --register-unsafely-without-email --dry-run
sudo certbot certonly --webroot -w /var/www/acme -d <prova.dominio> --agree-tos --register-unsafely-without-email --deploy-hook 'systemctl reload nginx'
sudo certbot certificates
```

Atteso: la prova a vuoto riuscita; poi il certificato in
`/etc/letsencrypt/live/<prova.dominio>/`; la data di scadenza (E2).
*Indietro*: `sudo certbot delete --cert-name <prova.dominio>` (se la
chiave privata fosse uscita dal server, prima `sudo certbot revoke
--cert-name <prova.dominio>`).

**N7. Server, porta 443: prima la prova da dentro, poi l'apertura**

```sh
sudoedit /etc/nginx/sites-available/abetone-prova-https
sudo ln -s /etc/nginx/sites-available/abetone-prova-https /etc/nginx/sites-enabled/
sudo grep -rln '<prova' /etc/nginx/
sudo nginx -t && sudo systemctl reload nginx
curl -s -o /dev/null -w '%{http_code}\n' --resolve <prova.dominio>:443:127.0.0.1 https://<prova.dominio>/
curl -s --resolve <prova.dominio>:443:127.0.0.1 https://<prova.dominio>/robots.txt
```

Nel `sudoedit` il testo T3. Atteso: `syntax is ok`; **`401`**; le due
righe di `robots.txt`. **Solo se esce 401**:

```sh
sudo ufw allow 443/tcp
sudo ufw status verbose | diff ~/abetone/misure/ufw-prima-g4.txt -
sudo ufw status verbose > ~/abetone/misure/ufw-dopo-g4.txt
sudo ss -ltnp
```

Atteso: 18.4. Il file `ufw-dopo-g4.txt` (**corretto dopo
l'approvazione**) è lo stato con 80 e 443 aperte, per il confronto dopo
il riavvio (N10). *Indietro*: `sudo ufw delete allow 443/tcp`; `sudo rm
/etc/nginx/sites-enabled/abetone-prova-https`; `sudo systemctl reload
nginx`.

**N8. Server, la rotazione dei registri**

```sh
sudoedit /etc/logrotate.d/abetone-prova
sudo logrotate -d /etc/logrotate.d/abetone-prova
```

Nel `sudoedit` il testo T4. `-d` mostra che cosa farebbe, senza farlo.
Atteso: nessun errore, i due file di `/var/log/abetone-prova/`.
*Indietro*: `sudo rm /etc/logrotate.d/abetone-prova`.

**N9. Le prove E3-E10.** Dal PC:

```powershell
Test-NetConnection <prova.dominio> -Port 80
Test-NetConnection <prova.dominio> -Port 443
Test-NetConnection <prova.dominio> -Port 8501
Test-NetConnection <indirizzo> -Port 8501
curl.exe -sI http://<prova.dominio>/
curl.exe -sI https://<prova.dominio>/
curl.exe -s https://<prova.dominio>/robots.txt
curl.exe -sI http://<indirizzo>/
curl.exe -sI -k https://<indirizzo>/
```

Atteso: E3 ed E4 come in 18.9 (le due righe per indirizzo IP finiscono
con un errore di `curl`: nessuna risposta, negoziato rifiutato). Poi E5,
E6, E7 col telefono e col browser del PC. Sul server, dopo:

```sh
for i in $(seq 150); do curl -s -o /dev/null -w '%{http_code}\n' --resolve <prova.dominio>:443:127.0.0.1 https://<prova.dominio>/; done | sort | uniq -c
sudo tail -n 20 /var/log/abetone-prova/accessi.log
sudo tail -n 20 /var/log/abetone-prova/errori.log
```

Il primo comando dà un conto di `401` e uno di `429` (E8: il limite
conta per indirizzo, qui `127.0.0.1`, con la stessa configurazione che
vale da fuori); poi i registri e i comandi del rinnovo di 18.2 (E9,
E10).

**N10. S7** (E11), per ultimo nella seconda sera. **Corretto dopo
l'approvazione** (aggiunta 2): il controllo esplicito che app e nginx
tornino su da soli.

(a) Le connessioni del contenitore e `kill 1`, con i comandi di 17.16.
Prima di andare avanti il contenitore deve essere di nuovo `running
healthy`.

(b) Prima del riavvio:

```sh
systemctl is-enabled docker nginx certbot.timer
sudo docker inspect -f '{{.HostConfig.RestartPolicy.Name}}' abetone-prova
uptime -s
sudo reboot
```

Atteso: `enabled` tre volte; `unless-stopped`; l'ora di avvio del
sistema, da annotare. La connessione SSH cade.

(c) Dopo qualche minuto, di nuovo `ssh <utente>@<server>`. **Nessun
comando di avvio prima di questi** (niente `$C up`, niente `systemctl
start`): devono tornare su da soli.

```sh
uptime -s
systemctl is-active docker nginx certbot.timer
systemctl show nginx -p ActiveEnterTimestamp
sudo docker inspect -f '{{.State.Status}} {{.State.Health.Status}} {{.State.StartedAt}} {{.State.OOMKilled}}' abetone-prova
sudo ss -ltnp
sudo ufw status verbose | diff ~/abetone/misure/ufw-dopo-g4.txt - && echo "ufw invariato"
curl -s -o /dev/null -w '%{http_code}\n' --resolve <prova.dominio>:443:127.0.0.1 https://<prova.dominio>/
```

Atteso: un'ora di avvio del sistema nuova, dopo quella di (b); `active`
tre volte; nginx partito dopo l'ora di avvio del sistema; `running
healthy`, un'ora di partenza (in UTC) dopo l'avvio del sistema, `false`
(se dice `starting`, si rilancia la riga dopo 30 s); `ss` come in 18.4;
`ufw invariato`; `401`. Poi dal telefono, rete mobile: la pagina con la
parola d'ordine, senza domande. Regola: E11 in 18.9.

**Corretto il 12/12/2026**: T1-T3 qui sotto sono quelli della proposta
dell'11/12; la versione applicata sul server è in 18.19.1. T4 non cambia.

**T1. `/etc/nginx/conf.d/abetone-prova.conf`**

```nginx
# Accesso dall'esterno all'app di prova (piano Docker del progetto,
# sezione 18). Valori comuni ai file abetone-prova-http e -https.
server_tokens off;

# WebSocket di Streamlit: la richiesta di apertura passa l'Upgrade all'app.
map $http_upgrade $connection_upgrade {
    default upgrade;
    ''      close;
}

# Indirizzo di chi visita, ridotto, solo per il registro degli accessi:
# IPv4 con l'ultimo numero a 0, IPv6 con i primi tre gruppi.
map $remote_addr $indirizzo_ridotto {
    ~^(?<ip4>\d+\.\d+\.\d+)\.\d+$                       $ip4.0;
    ~^(?<ip6>[0-9a-fA-F]*:[0-9a-fA-F]*:[0-9a-fA-F]*):   $ip6::;
    default                                             -;
}

# Niente browser, niente provenienza, niente nome utente, niente "?…".
log_format abetone_ridotto '$indirizzo_ridotto [$time_local] "$request_method $uri" $status $body_bytes_sent $request_time';

# Limiti per indirizzo, tenuti solo in memoria.
limit_req_zone  $binary_remote_addr zone=abetone_richieste:10m rate=5r/s;
limit_conn_zone $binary_remote_addr zone=abetone_connessioni:10m;
```

**T2. `/etc/nginx/sites-available/abetone-prova-http`**

```nginx
# Porta 80 (piano Docker, sezione 18). Chi arriva dall'indirizzo IP o con
# un altro nome: connessione chiusa senza risposta.
server {
    listen 80 default_server;
    listen [::]:80 default_server;
    server_name _;
    access_log off;
    return 444;
}

# Il nome di prova: verifica del certificato e rinvio a HTTPS.
server {
    listen 80;
    listen [::]:80;
    server_name <prova.dominio>;
    access_log /var/log/abetone-prova/accessi.log abetone_ridotto;
    error_log  /var/log/abetone-prova/errori.log error;
    add_header X-Robots-Tag "noindex, nofollow, noarchive" always;

    location ^~ /.well-known/acme-challenge/ {
        root /var/www/acme;
        default_type text/plain;
    }

    location / {
        return 301 https://$host$request_uri;
    }
}
```

**T3. `/etc/nginx/sites-available/abetone-prova-https`**

```nginx
# Porta 443 (piano Docker, sezione 18). Chi arriva dall'indirizzo IP o con
# un altro nome: negoziato TLS rifiutato, nessun certificato mostrato.
server {
    listen 443 ssl default_server;
    listen [::]:443 ssl default_server;
    server_name _;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_reject_handshake on;
    access_log off;
}

# Il nome di prova: parola d'ordine, limiti, intestazioni, inoltro all'app
# su 127.0.0.1:8501 (l'app non è pubblicata altrove).
server {
    listen 443 ssl;
    listen [::]:443 ssl;
    server_name <prova.dominio>;

    ssl_certificate     /etc/letsencrypt/live/<prova.dominio>/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/<prova.dominio>/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;

    access_log /var/log/abetone-prova/accessi.log abetone_ridotto;
    error_log  /var/log/abetone-prova/errori.log error;

    limit_req zone=abetone_richieste burst=80 nodelay;
    limit_req_status 429;
    limit_conn abetone_connessioni 20;
    limit_conn_status 429;

    auth_basic "Prototipo in prova";
    auth_basic_user_file /etc/nginx/abetone-prova.htpasswd;

    add_header Strict-Transport-Security "max-age=86400" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header Referrer-Policy "no-referrer" always;
    add_header Permissions-Policy "camera=(), microphone=(), geolocation=()" always;
    add_header X-Robots-Tag "noindex, nofollow, noarchive" always;

    location = /robots.txt {
        auth_basic off;
        default_type text/plain;
        return 200 "User-agent: *\nDisallow: /\n";
    }

    location / {
        proxy_pass http://127.0.0.1:8501;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $connection_upgrade;
        proxy_set_header Authorization "";
        # La connessione di Streamlit resta aperta anche senza traffico.
        proxy_read_timeout 3600s;
        proxy_send_timeout 3600s;
    }
}
```

**T4. `/etc/logrotate.d/abetone-prova`**

```
/var/log/abetone-prova/*.log {
    daily
    rotate 7
    missingok
    notifempty
    compress
    delaycompress
    create 0640 www-data adm
    sharedscripts
    postrotate
        [ -s /run/nginx.pid ] && kill -USR1 "$(cat /run/nginx.pid)"
    endscript
}
```

### 18.11 Come si torna indietro, in breve

Oltre al ritorno di ogni passo (18.10):
- **Chiudere subito l'accesso, dal server**: `sudo ufw delete allow
  443/tcp` (e `80/tcp`), oppure `sudo systemctl stop nginx`. L'app non
  cambia e l'inoltro SSH funziona ancora.
- **Togliere tutto**: i due collegamenti in `sites-enabled` e
  `conf.d/abetone-prova.conf`; `sudo certbot delete --cert-name
  <prova.dominio>`; `sudo ufw delete allow 80/tcp` e `443/tcp`; la riga
  DNS; poi, se vuoi, `apt-get purge` di N2. Il file della parola d'ordine
  e i registri si cancellano a mano.
- **HSTS**: chi ha aperto la pagina userà solo HTTPS per un giorno anche
  dopo il ritorno indietro; con `max-age=86400` non pesa.

### 18.12 La settimana a server fermo (14-18/12)

- **Gira da solo**: nginx (riavviato dagli aggiornamenti di sicurezza, se
  arrivano); `certbot.timer` (nessun rinnovo dovuto in quella settimana);
  la politica di riavvio dell'app; se `Automatic-Reboot` è acceso (N1),
  anche un riavvio del server, per cui S7 (E11) conta.
- **Si guarda senza toccare il server**: la pagina dal telefono una volta
  al giorno; la spesa nella console della chiave; le righe del registro
  dal PC, in sola lettura.
- **Si chiude senza toccare il server**: cancellando la riga DNS (in
  pochi minuti, TTL 300 s; chi conosce l'indirizzo IP non riceve niente,
  18.6); revocando la chiave del modello nella console (la pagina si apre
  ma le domande falliscono). Cambiare la parola d'ordine invece chiede il
  server: in quella settimana non si fa.

### 18.13 Decisioni che servono

| # | Decisione | Raccomandazione |
|---|---|---|
| E-1 | Programma davanti all'app (18.1) | **A**: nginx e certbot dai pacchetti di Ubuntu, sul server |
| E-2 | DNS | una riga A, TTL 300 s, **nessuna AAAA** |
| E-3 | Parola d'ordine | **una comune**, `<utente_web>` più una parola casuale di almeno 20 caratteri, mandata per un canale diverso dal collegamento; credenziali per persona nella soluzione migliore in fondo |
| E-4 | Limiti | 5 richieste al secondo con scorta 80, 20 connessioni per indirizzo; si ritoccano solo se E8 lo chiede |
| E-5 | HSTS | **un giorno** durante la prova; più lungo in un giro successivo |
| E-6 | Registri | accessi con indirizzo ridotto, errori con indirizzo intero, **7 giorni** per tutti e due |
| E-7 | S7 in questo giro | **Sì, per ultimo**: il riavvio prova insieme app e nginx (E11) |
| E-8 | Tempo di recupero (E7) | le domande 2, 3 e 5 di R4, con la regola di 18.9; circa 0,25 $ in tutto con E6 |
| E-9 | **Passo 21 e collegamento**. La roadmap dice che il passo 21 (limite di domande per sessione e tetto giornaliero) si fa "prima di dare il link della demo a chiunque oltre al consulente pilota"; F.8 elenca per il server il limite di spesa sulla chiave, non il passo 21 | per **pochissime persone** con la parola d'ordine: il limite di spesa sulla chiave basta, e il passo 21 resta la condizione prima di allargare oltre; decisione tua, da scrivere nella roadmap |
| E-10 | Punto sulla privacy (F.8, punto 3; parte E, punto 3; piano del passo 20, D15) | è una condizione di F.8 prima del collegamento, fuori da questo giro; da confermare che quello già scritto basta per queste persone |
| E-11 | Numero e tetto | **passo 27** nella roadmap (il 26 è proposto in `docs/piano-tre-voci.md`), dettaglio in questa sezione; **tetto 2 giri** dopo questa proposta: l'esecuzione e una riserva per una correzione |
| E-12 | Condizioni di Let's Encrypt | le accetti tu, con `--agree-tos` in N6 |

### 18.14 Che cosa non ho potuto stabilire

1. La versione di nginx sul server (attesa 1.24, quella di Ubuntu
   24.04) e che cosa definisce già `/etc/nginx/nginx.conf`: una
   direttiva o una mappa doppia la segnala `nginx -t` in N4.
2. Se il server ha IPv6: con IPv6 spento nel sistema, le righe `listen
   [::]` fanno fallire `nginx -t`; si tolgono.
3. Se il fornitore ha un firewall nel pannello oltre a `ufw`.
4. Se Safari su iPhone manda la parola d'ordine al WebSocket (18.5).
5. Che nginx rilegga il file della parola d'ordine a ogni richiesta (lo
   do per atteso; la prova facoltativa dopo E9 lo conferma).
6. Durata attuale dei certificati di Let's Encrypt e limiti esatti dei
   tentativi (nessuna rete).
7. Se il pannello del dominio ha righe di parcheggio o una riga `*`.
8. Se gli aggiornamenti automatici riavviano il server (N1 lo legge).
9. Se l'app usa componenti in cornici (scelto `SAMEORIGIN` per
   prudenza).
10. Quante richieste fa la pagina al caricamento (scorta 80 stimata; E8
    lo misura).
11. Rotazione e contenuto di `/var/log/ufw.log` sul server.
12. Se l'indirizzo sull'interfaccia del server è quello pubblico.

### 18.15 Che cosa NON fa questo giro

| Giro successivo | Che cosa | Che cosa serve prima |
|---|---|---|
| App unica (F2 del piano verso la demo) | `RAG_PROFILO=ufficiale` nel file di avvio, nessuna ricostruzione | come in 17.7: questo giro fatto; la base nuova della M1 nella configurazione ufficiale (F.1); S6 passato (fatto); il parere sulla privacy prima di aprire il salvataggio a più persone |
| Spegnimento di Streamlit (F3, con F.8) | le due app su Streamlit si abbandonano | l'app unica; i collegamenti aggiornati (README, pagina della demo); copie di sicurezza e riavvio automatico provati (F.8, punto 4) |
| Copie di sicurezza | che cosa: `/etc/abetone-prova/`, `/opt/abetone-prova/`, i file di nginx di 18.8, `/etc/letsencrypt/`; il file dell'immagine resta sul PC; Postgres ha le sue | dove tenerle (fuori dal server, cifrate perché contengono segreti), e una prova di ripristino su una macchina vuota |
| Passo 21 | limite di domande per sessione e tetto giornaliero, nell'app | decisione E-9: prima di ogni allargamento oltre i pochissimi valutatori (18.16) |
| Protezioni in più | blocco automatico dopo parole sbagliate, `Content-Security-Policy`, HSTS lungo, `server.allowedHosts` di Streamlit con il nome pubblico | questo giro chiuso; ognuna con la sua prova (coda) |

### 18.16 Decisioni dell'11/12/2026

Prese da chi mantiene il progetto sulla tabella di 18.13; il commit
della proposta (`83d35f3`) l'ha fatto chi mantiene il progetto.

| # | Decisione |
|---|---|
| E-1, E-2, E-3, E-4, E-5, E-6, E-7, E-8, E-11, E-12 | **Sì**, come raccomandato. Il passo è il **27**, tetto 2 giri |
| E-9 | **Per pochissime persone dietro la parola d'ordine basta il limite di spesa sulla chiave**; il passo 21 resta la condizione prima di ogni allargamento. Il conflitto tra la roadmap (passo 21 "prima di dare il link della demo a chiunque oltre al consulente pilota") e F.8 è sciolto in questo senso: annotato nella roadmap, nel passo 21 e nell'ordine, e in F.8 del piano verso la demo |
| E-10 | **Quanto è scritto basta** per mostrare l'app e darla a pochissimi valutatori, **a condizione che il messaggio con il collegamento dica** che le domande vengono salvate, che passano da un servizio esterno e che non vanno scritti dati personali (18.18). Il parere vero resta la condizione prima di allargare |
| — | Aggiunta 1: il lavoro in **due sere**, con i punti dove ci si può fermare senza lasciare il server a metà (18.17) |
| — | Aggiunta 2: dopo il riavvio di S7 devono tornare su **da soli** sia l'app sia nginx, con un controllo esplicito (N10, E11) |
| — | Aggiunta 3: prima della settimana a server fermo, chi mantiene il progetto controlla la spesa vera e alza il tetto mensile della chiave (18.18) |

### 18.17 Due sere, e dove ci si può fermare

**Prima sera** (circa 75-90 minuti, più l'attesa del DNS: la riga A
conviene crearla nel pomeriggio): N0, E0, N1-N8, E1-E4. Finisce con il
certificato, la 443 aperta e, dal PC, `https://<prova.dominio>/` che
risponde **401**.

**Seconda sera** (circa 60-75 minuti): E5-E10 dal telefono e dal PC, la
misura dei tempi (E7), la prova facoltativa del cambio di parola
d'ordine, poi N10: S7 con `kill 1` e **il riavvio per ultimo** (E11).

**Punti di fermata** (stati in cui il server può restare, anche per
giorni):

| Dopo | Stato del server | Da fuori si vede |
|---|---|---|
| N3 | nginx installato senza siti; file della parola d'ordine; `ufw` invariato | niente |
| N5 ed E1 | porta 80 aperta, solo rinvio a HTTPS e cartella della verifica; file di prova **tolto** | per il nome di prova, un rinvio verso una 443 chiusa; per l'IP, niente |
| N6 | come sopra, più il certificato; 443 chiusa | come sopra |
| N7, N8 ed E3-E4 (**fine della prima sera**) | 443 aperta con parola d'ordine, 401 provato da dentro e da fuori; rotazione dei registri a posto | la finestra della parola d'ordine |
| E5-E10 | come sopra | come sopra |
| E11 (**fine della seconda sera**) | come sopra, dopo un riavvio | come sopra |

**Mai fermarsi**:
- con un collegamento in `sites-enabled` per cui `sudo nginx -t` dà
  errore: nginx gira con la configurazione vecchia, ma al prossimo
  riavvio non parte. Prima di staccare, `sudo nginx -t` deve dire
  `syntax is ok`; altrimenti si toglie il collegamento e si ricarica;
- con la 443 aperta senza aver visto **401** da dentro (N7): in quel
  caso `sudo ufw delete allow 443/tcp` prima di staccare;
- con il file di prova di E1 ancora nella cartella della verifica;
- tra `kill 1` e il riavvio di E11 senza aver visto il contenitore di
  nuovo `running healthy`.

Se la prima sera si ferma a metà, la seconda riparte dal punto di
fermata raggiunto; le prove della seconda sera richiedono la prima
finita.

### 18.18 Prima di dare il collegamento

Tutte vere, in quest'ordine:

1. E0-E11 passate (18.9), con il riavvio di E11 superato senza comandi
   a mano.
2. **Spesa della chiave** (aggiunta 3): nella console, la spesa vera
   della chiave dedicata al server fino a oggi (le misure di S4-S5 e
   E6-E7) e il **tetto mensile alzato** a quanto serve per la settimana
   14-18/12, prima della settimana a server fermo. Il tetto resta il
   limite vero delle domande (E-9).
3. **Il messaggio con il collegamento** (E-10) dice, con parole tue:
   - che l'app è un prototipo in prova e le risposte possono contenere
     errori;
   - che **le domande e le risposte vengono salvate** per migliorare
     l'assistente;
   - che **le domande passano da un servizio esterno** (il modello che
     scrive le risposte);
   - che **non vanno scritti dati personali** (nomi, codici fiscali,
     recapiti, dati di imprese o persone riconoscibili).
4. **La parola d'ordine per un canale diverso** dal messaggio con il
   collegamento (E-3).
5. Il collegamento solo a pochissimi valutatori. **Prima di ogni
   allargamento**: il passo 21 (E-9) e il parere sulla privacy (E-10).

### 18.19 Correzione del 12/12/2026: collegamento d'ingresso e limiti nuovi

**Approvata il 12/12/2026** da chi mantiene il progetto, applicata sul
server lo stesso giorno. Proposta da Claude Code in due parti (ingresso
con cookie; limiti), approvate insieme. È il **secondo giro del passo 27**,
cioè la riserva del tetto (E-11): se una prova di sotto non passa, ci si
ferma e decide chi mantiene il progetto.

**Perché.**
- **E5 non passa con la sola parola d'ordine.** Su iPhone, Safari, rete
  mobile: lucchetto valido e pagina aperta, ma la parola d'ordine è
  richiesta a ogni rientro nel browser dopo averlo messo in secondo
  piano, anche due volte di fila con la parola giusta; salvarla nel
  telefono non evita la richiesta. Lo stato della pagina resta. Così non
  si può dare a chi valuta (18.14, punto 4, era il dubbio).
- **E8: 62 file statici respinti con 429** al primo caricamento della
  pagina dal PC, nello stesso secondo. Nel codice di Streamlit 1.63.0
  `static/index.html` chiede subito un file di stile e circa 70 file
  JavaScript, e altri ne arrivano dopo (in `static/static/` 304 file
  JavaScript, 3 di stile, 77 di caratteri e immagini): un primo
  caricamento fa circa 145 richieste. Dal secondo caricamento il browser
  li tiene, perché Streamlit li manda con `public, immutable, max-age`
  di un anno (`web/server/starlette/starlette_static_routes.py`). In una
  riunione più persone escono dallo stesso indirizzo. La correzione
  scritta prima in E8 (scorta a 150) reggeva una persona sola.

**Decisioni del 12/12/2026.**

| # | Decisione |
|---|---|
| E-13 | **Collegamento d'ingresso** `https://<prova.dominio>/entra/<codice>`: chi lo apre riceve un cookie di **30 giorni** ed entra senza richieste; chi non ha il cookie giusto riceve la richiesta della parola d'ordine come prima (E-3 resta come seconda strada) |
| E-14 | **Il codice**: 64 caratteri esadecimali (256 bit) generati sul server con `openssl rand`, solo nel file `/etc/nginx/abetone-prova-codice.conf` (`600 root:root`), mai nel repository, mai nei registri |
| E-15 | **Limiti** (cambia E-4): zona propria per `/static/`, **50 richieste al secondo, scorta 600**; scorta generale **80** (invariata), per pagina, ingresso e WebSocket; **60 connessioni** per indirizzo (erano 20) |
| E-16 | La copia dei file statici in nginx (`proxy_cache`) **resta per dopo** (coda) |

**Che cosa cambia per chi valuta.** Prima il collegamento era solo un
indirizzo e il segreto era la parola d'ordine; ora **il collegamento
stesso dà l'accesso**: chi lo riceve inoltrato entra. Il punto 4 di 18.18
cambia di conseguenza: il collegamento è il segreto, e va mandato come
tale. L'accesso si toglie a tutti insieme cambiando il codice (sotto).
Il collegamento va aperto **in Safari**: se un'app lo apre nel suo
browser interno, il cookie resta dentro quell'app.

**Come funziona.**
- `auth_basic $abetone_parola`: una `map` sul cookie `abetone_accesso`
  dà `off` con il codice giusto, altrimenti il testo della finestra
  ("Prototipo in prova"). Una seconda `map` su `$uri` dà il valore di
  `Set-Cookie` solo per `/entra/<codice>`; un valore vuoto non aggiunge
  l'intestazione. Un codice sbagliato riceve lo stesso 302 verso `/`
  senza cookie, poi la richiesta della parola: nessun messaggio d'errore.
- **Il limite vale anche sull'ingresso.** In nginx `return` agisce nella
  fase di riscrittura, prima di `limit_req`: per questo `/entra/` passa
  da `try_files` a una location con nome (`@entra`), dove sta il
  `return`; il limite si conta nella location `/entra/`, una volta per
  richiesta (C8 lo ha confermato).
- **Il codice non entra nei registri.** Le location dell'ingresso, anche
  sulla porta 80, hanno `access_log off` e `error_log /dev/null crit`,
  così anche il rifiuto per il limite, che nginx scrive negli errori con
  la riga della richiesta, non lo contiene. Il cookie non è nel formato
  del registro degli accessi.
- **Il codice non passa da `sudo` come argomento**: `sudo` scrive ogni
  comando in `/var/log/auth.log` e nel journal. Si genera e si legge
  dentro `sudo sh -c '…'`, dove `sudo` registra il testo del comando, non
  il valore. Per lo stesso motivo non si usa `sudo nginx -T`, che stampa
  la configurazione con il codice.
- **Le intestazioni in un file comune**
  (`/etc/nginx/snippets/abetone-intestazioni.conf`): un `add_header` in
  una location toglie tutti quelli del `server`, e `@entra` aggiunge
  `Set-Cookie` e `Cache-Control`.
- **Il cookie**: `Path=/; Max-Age=2592000; Secure; HttpOnly;
  SameSite=Lax`. `Lax` e non `Strict`: il cookie nasce dentro una
  navigazione partita da un'altra app (Messaggi, Mail), e su un'apertura
  da un collegamento esterno un cookie `Strict` non si manda.
- **Il WebSocket lo manda?** Sì, per come funzionano le due cose:
  l'apertura è una richiesta HTTP verso lo stesso nome della pagina, a
  cui il browser allega i cookie di quel nome; `Secure` va bene con
  `wss`, `SameSite` non ferma una richiesta dello stesso sito, `HttpOnly`
  vieta solo la lettura a JavaScript. Il cookie sta nell'archivio
  permanente di Safari, mentre le credenziali Basic, da quello che si è
  visto in E5, non vengono riusate alla riconnessione dopo il secondo
  piano (spiegazione non verificata). C7 e C1 lo confermano dal lato
  delle prove.
- **`/static/`**: un `limit_req` nella location sostituisce quello del
  `server`, quindi lì vale solo la zona dei file statici; `limit_conn`,
  non ridefinito, si eredita; `proxy_set_header` nella location cancella
  quelli del `server`, per questo `Host` e `Authorization ""` sono
  ripetuti. Si possono provare parole d'ordine via `/static/` al ritmo
  di 50 al secondo: con una parola casuale di almeno 20 caratteri e un
  codice di 256 bit non cambia niente, e i tentativi restano in
  `errori.log`.
- **60 connessioni**: la 443 parla HTTP/1.1, un browser apre fino a 6
  connessioni verso lo stesso nome più il WebSocket; `limit_conn` conta
  una connessione solo mentre serve una richiesta, il WebSocket per tutta
  la sua durata. Sei browser aperti: 6; tre che caricano insieme: 18 in
  più; con schede in più e margine doppio, 60.
- **Il cookie arriva anche all'app** (nginx toglie `Authorization`, non
  il cookie); C9 cerca il codice anche in `docker logs`.

**Corretto sul server, all'applicazione** (riportato da chi mantiene il
progetto): `nginx -t` falliva con "could not build map_hash, you should
increase map_hash_bucket_size: 64", perché le chiavi delle mappe del
codice sono lunghe (`/entra/` più 64 caratteri). Aggiunta
`map_hash_bucket_size 128;` in T1, subito sotto `server_tokens off;`;
la configurazione è valida. T1 qui sotto è la versione applicata.

#### 18.19.1 I file, nella versione applicata

Sostituiscono T1-T3 di 18.10; T4 non cambia. Segnaposti:
`<prova.dominio>` il nome (lo mette `sed` dalla variabile `D`),
`<codice>` il codice (lo mette il comando del blocco 3, mai a mano).

**T1. `/etc/nginx/conf.d/abetone-prova.conf`** (`root`, `644`)

```nginx
# Accesso dall'esterno all'app di prova (piano Docker del progetto,
# sezione 18). Valori comuni ai file abetone-prova-http e -https.
server_tokens off;
map_hash_bucket_size 128;

# WebSocket di Streamlit: la richiesta di apertura passa l'Upgrade all'app.
map $http_upgrade $connection_upgrade {
    default upgrade;
    ''      close;
}

# Indirizzo di chi visita, ridotto, solo per il registro degli accessi:
# IPv4 con l'ultimo numero a 0, IPv6 con i primi tre gruppi.
map $remote_addr $indirizzo_ridotto {
    ~^(?<ip4>\d+\.\d+\.\d+)\.\d+$                       $ip4.0;
    ~^(?<ip6>[0-9a-fA-F]*:[0-9a-fA-F]*:[0-9a-fA-F]*):   $ip6::;
    default                                             -;
}

# Niente browser, niente provenienza, niente nome utente, niente "?…".
log_format abetone_ridotto '$indirizzo_ridotto [$time_local] "$request_method $uri" $status $body_bytes_sent $request_time';

# Limiti per indirizzo, tenuti solo in memoria. I file statici di
# Streamlit hanno una zona propria: un primo caricamento ne chiede ~145.
limit_req_zone  $binary_remote_addr zone=abetone_richieste:10m rate=5r/s;
limit_req_zone  $binary_remote_addr zone=abetone_statici:10m rate=50r/s;
limit_conn_zone $binary_remote_addr zone=abetone_connessioni:10m;

# Codice d'ingresso: mappe in un file a parte, leggibile solo da root.
include /etc/nginx/abetone-prova-codice.conf;
```

**Il file del codice, `/etc/nginx/abetone-prova-codice.conf`** (`root:root`, `600`)

```nginx
# Codice d'ingresso dell'app di prova (piano Docker, sezione 18). Segreto:
# non si copia, non si stampa, non va nel repository.
# Chi ha il cookie giusto non riceve la richiesta della parola d'ordine.
map $cookie_abetone_accesso $abetone_parola {
    "<codice>"  off;
    default     "Prototipo in prova";
}

# Il cookie si dà solo a chi apre il collegamento con il codice giusto;
# un valore vuoto non aggiunge l'intestazione.
map $uri $abetone_cookie {
    "/entra/<codice>"  "abetone_accesso=<codice>; Path=/; Max-Age=2592000; Secure; HttpOnly; SameSite=Lax";
    default            "";
}
```

**Le intestazioni, `/etc/nginx/snippets/abetone-intestazioni.conf`** (`root`, `644`)

```nginx
# Intestazioni di sicurezza del nome di prova (piano Docker, 18.6), in un
# file solo perché un add_header in una location toglie quelli del server.
add_header Strict-Transport-Security "max-age=86400" always;
add_header X-Content-Type-Options "nosniff" always;
add_header X-Frame-Options "SAMEORIGIN" always;
add_header Referrer-Policy "no-referrer" always;
add_header Permissions-Policy "camera=(), microphone=(), geolocation=()" always;
add_header X-Robots-Tag "noindex, nofollow, noarchive" always;
```

**T2. `/etc/nginx/sites-available/abetone-prova-http`** (`root`, `644`; nuova la location `/entra/`)

```nginx
# Porta 80 (piano Docker, sezione 18). Chi arriva dall'indirizzo IP o con
# un altro nome: connessione chiusa senza risposta.
server {
    listen 80 default_server;
    listen [::]:80 default_server;
    server_name _;
    access_log off;
    return 444;
}

# Il nome di prova: verifica del certificato e rinvio a HTTPS.
server {
    listen 80;
    listen [::]:80;
    server_name <prova.dominio>;
    access_log /var/log/abetone-prova/accessi.log abetone_ridotto;
    error_log  /var/log/abetone-prova/errori.log error;
    add_header X-Robots-Tag "noindex, nofollow, noarchive" always;

    location ^~ /.well-known/acme-challenge/ {
        root /var/www/acme;
        default_type text/plain;
    }

    # Collegamento d'ingresso aperto in http: non si registra e il codice
    # non si porta avanti; si rimanda alla pagina, che chiede la parola.
    location ^~ /entra/ {
        access_log off;
        error_log /dev/null crit;
        return 302 https://$host/;
    }

    location / {
        return 301 https://$host$request_uri;
    }
}
```

Chi apre il collegamento in `http://` ha già mandato il codice in
chiaro: il collegamento si dà sempre con `https://`; dopo la prima
visita HSTS fa passare Safari a HTTPS da solo.

**T3. `/etc/nginx/sites-available/abetone-prova-https`** (`root`, `644`)

```nginx
# Porta 443 (piano Docker, sezione 18). Chi arriva dall'indirizzo IP o con
# un altro nome: negoziato TLS rifiutato, nessun certificato mostrato.
server {
    listen 443 ssl default_server;
    listen [::]:443 ssl default_server;
    server_name _;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_reject_handshake on;
    access_log off;
}

# Il nome di prova: parola d'ordine o cookie d'ingresso, limiti,
# intestazioni, inoltro all'app su 127.0.0.1:8501.
server {
    listen 443 ssl;
    listen [::]:443 ssl;
    server_name <prova.dominio>;

    ssl_certificate     /etc/letsencrypt/live/<prova.dominio>/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/<prova.dominio>/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;

    access_log /var/log/abetone-prova/accessi.log abetone_ridotto;
    error_log  /var/log/abetone-prova/errori.log error;

    # Pagina, ingresso, WebSocket: limite stretto. /static/ ha il suo, sotto.
    limit_req zone=abetone_richieste burst=80 nodelay;
    limit_req_status 429;
    # Cinque o sei browser per indirizzo: 6 connessioni ciascuno mentre la
    # pagina si carica, più il WebSocket, che conta finché resta aperto.
    limit_conn abetone_connessioni 60;
    limit_conn_status 429;

    # "off" con il cookie d'ingresso giusto, altrimenti la parola d'ordine.
    auth_basic $abetone_parola;
    auth_basic_user_file /etc/nginx/abetone-prova.htpasswd;

    include /etc/nginx/snippets/abetone-intestazioni.conf;

    location = /robots.txt {
        auth_basic off;
        default_type text/plain;
        return 200 "User-agent: *\nDisallow: /\n";
    }

    # Collegamento d'ingresso: non registrato, nemmeno negli errori. Passa
    # da try_files perché il limite di richieste agisce dopo "return":
    # così il limite vale anche qui.
    location ^~ /entra/ {
        auth_basic off;
        access_log off;
        error_log /dev/null crit;
        try_files /.nessun-file-abetone @entra;
    }

    location @entra {
        auth_basic off;
        access_log off;
        error_log /dev/null crit;
        include /etc/nginx/snippets/abetone-intestazioni.conf;
        add_header Cache-Control "no-store" always;
        add_header Set-Cookie $abetone_cookie always;
        return 302 https://$host/;
    }

    # File statici di Streamlit (con l'impronta nel nome, tenuti dal browser
    # un anno): scorta per tre primi caricamenti insieme dallo stesso
    # indirizzo. Parola d'ordine o cookie come nel resto del sito.
    location ^~ /static/ {
        limit_req zone=abetone_statici burst=600 nodelay;
        proxy_pass http://127.0.0.1:8501;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header Connection "";
        proxy_set_header Authorization "";
    }

    location / {
        proxy_pass http://127.0.0.1:8501;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $connection_upgrade;
        proxy_set_header Authorization "";
        # La connessione di Streamlit resta aperta anche senza traffico.
        proxy_read_timeout 3600s;
        proxy_send_timeout 3600s;
    }
}
```

#### 18.19.2 I comandi, nell'ordine

Sul server, un blocco alla volta, leggendo l'uscita prima del blocco
seguente. I file si scrivono con `sudo tee` e un heredoc tra apici
(`<<'EOF'`), così le variabili di nginx restano come sono; il nome si
inserisce con `sed` dalla variabile `D`. Il testo dei file è quello di
18.19.1 (nei blocchi 3-7 si incolla tra la riga del `tee` e `EOF`); qui
sotto, per non ripeterlo, `…` al suo posto.

**Blocco 0. Il nome e le variabili.**

```sh
D='<prova.dominio>'
sudo -v
[ -n "$D" ] && echo "nome: $D"
R="$D:443:127.0.0.1"
```

`sudo -v` chiede subito la parola di `sudo`, così le righe incollate
dopo non finiscono nel prompt. Atteso: `nome:` seguito dal nome.

**Blocco 1. Lo stato di prima e la copia di nginx.**

```sh
sudo nginx -t
curl -s -o /dev/null -w '%{http_code}\n' --resolve "$R" "https://$D/"
sudo tar -C / -czpf /root/nginx-prima-cookie.tgz etc/nginx
sudo chmod 600 /root/nginx-prima-cookie.tgz
sudo tar -tzf /root/nginx-prima-cookie.tgz | grep -E 'abetone|sites-enabled/'
```

Atteso: `syntax is ok`; `401`; nell'elenco `conf.d/abetone-prova.conf`,
`abetone-prova.htpasswd`, i due file di `sites-available` e i due
collegamenti di `sites-enabled`. Se manca qualcosa, non si va avanti.

**Blocco 2. Chiusura della 443 durante la modifica** (le prove da
dentro passano dall'interfaccia locale, che `ufw` lascia aperta).

```sh
sudo ufw delete allow 443/tcp
sudo ufw status verbose | grep -c '443'
```

Atteso: `Rule deleted` (IPv4 e IPv6), poi `0`.

**Blocco 3. Il file del codice.**

```sh
sudo install -m 600 -o root -g root /dev/null /etc/nginx/abetone-prova-codice.conf
sudo tee /etc/nginx/abetone-prova-codice.conf > /dev/null <<'EOF'
…
EOF
sudo sh -c 'sed -i "s/<codice>/$(openssl rand -hex 32)/g" /etc/nginx/abetone-prova-codice.conf'
sudo sh -c 'grep -oE "[0-9a-f]{64}" /etc/nginx/abetone-prova-codice.conf | uniq -c | sed -E "s/[0-9a-f]{64}/(codice)/"'
sudo grep -c '<codice>' /etc/nginx/abetone-prova-codice.conf
sudo stat -c '%a %U:%G %n' /etc/nginx/abetone-prova-codice.conf
```

Il codice si genera e si scrive al posto dei tre segnaposti tutto
dentro `sudo sh -c`: non compare a schermo, nella storia della shell né
nel registro di `sudo`. Atteso, esattamente: `3 (codice)` su una riga;
`0`; `600 root:root`. Con un'altra uscita non si va avanti e si rifà il
blocco: un codice vuoto aprirebbe il sito a chi manda un cookie vuoto.

**Blocco 4. Le intestazioni.**

```sh
sudo install -d -m 755 /etc/nginx/snippets
sudo tee /etc/nginx/snippets/abetone-intestazioni.conf > /dev/null <<'EOF'
…
EOF
```

**Blocco 5. T1** (non contiene il nome).

```sh
sudo tee /etc/nginx/conf.d/abetone-prova.conf > /dev/null <<'EOF'
…
EOF
```

**Blocco 6. T2.**

```sh
sudo tee /etc/nginx/sites-available/abetone-prova-http > /dev/null <<'EOF'
…
EOF
sudo sed -i "s/<prova\.dominio>/$D/g" /etc/nginx/sites-available/abetone-prova-http
```

**Blocco 7. T3.**

```sh
sudo tee /etc/nginx/sites-available/abetone-prova-https > /dev/null <<'EOF'
…
EOF
sudo sed -i "s/<prova\.dominio>/$D/g" /etc/nginx/sites-available/abetone-prova-https
```

**Blocco 8. Controlli dei file e ricarica.**

```sh
sudo grep -rlE '<prova|<codice' /etc/nginx/
sudo grep -c "server_name $D;" /etc/nginx/sites-available/abetone-prova-http /etc/nginx/sites-available/abetone-prova-https
sudo test -f "/etc/letsencrypt/live/$D/fullchain.pem" && echo "certificato trovato"
sudo grep -n 'limit_req\|limit_conn' /etc/nginx/conf.d/abetone-prova.conf /etc/nginx/sites-available/abetone-prova-https
sudo nginx -t && sudo systemctl reload nginx
```

Atteso: nessun segnaposto; `:1` per ciascuno dei due siti; `certificato
trovato`; in T1 le due `limit_req_zone` (5r/s e 50r/s) e la
`limit_conn_zone`, in T3 `burst=80`, `limit_conn abetone_connessioni 60`
e `burst=600`; `syntax is ok`. Con un errore si torna indietro (18.19.4);
non si stacca mai con un `nginx -t` in errore (18.17).

**Blocco 9. Prove da dentro, con la 443 chiusa** (regole in 18.19.3).

```sh
c=$(sudo sh -c 'grep -oE "[0-9a-f]{64}" /etc/nginx/abetone-prova-codice.conf | head -n1')
echo "${#c}"
# C2
curl -s -o /dev/null -w '%{http_code}\n' --resolve "$R" "https://$D/"
# C3
curl -s -o /dev/null -w '%{http_code}\n' -H 'Cookie: abetone_accesso=sbagliato' --resolve "$R" "https://$D/"
curl -s -o /dev/null -w '%{http_code}\n' -H 'Cookie: abetone_accesso=' --resolve "$R" "https://$D/"
curl -s -o /dev/null -w '%{http_code}\n' -H "Cookie: abetone_accesso=$(openssl rand -hex 32)" --resolve "$R" "https://$D/"
# C4
curl -s -D - -o /dev/null --resolve "$R" "https://$D/entra/sbagliato"
# C5
curl -s -D - -o /dev/null --resolve "$R" "https://$D/entra/$c" | sed "s/$c/(codice)/g"
# C6
curl -s -o /dev/null -w '%{http_code}\n' -H "Cookie: abetone_accesso=$c" --resolve "$R" "https://$D/"
# C7
curl -s -o /dev/null -w '%{http_code}\n' --http1.1 --max-time 5 -H 'Connection: Upgrade' -H 'Upgrade: websocket' -H 'Sec-WebSocket-Version: 13' -H 'Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==' -H "Origin: https://$D" --resolve "$R" "https://$D/_stcore/stream"
curl -s -o /dev/null -w '%{http_code}\n' --http1.1 --max-time 5 -H "Cookie: abetone_accesso=$c" -H 'Connection: Upgrade' -H 'Upgrade: websocket' -H 'Sec-WebSocket-Version: 13' -H 'Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==' -H "Origin: https://$D" --resolve "$R" "https://$D/_stcore/stream"
# C8
for i in $(seq 150); do curl -s -o /dev/null -w '%{http_code}\n' --resolve "$R" "https://$D/entra/sbagliato"; done | sort | uniq -c
# L2
seq 450 | xargs -P 18 -I{} curl -s -o /dev/null -w '%{http_code}\n' --resolve "$R" "https://$D/static/js/index.ByR4Z2EF.js" | sort | uniq -c
# L3
seq 1500 | xargs -P 18 -I{} curl -s -o /dev/null -w '%{http_code}\n' --resolve "$R" "https://$D/static/js/index.ByR4Z2EF.js" | sort | uniq -c
# E8 di nuovo, dopo 20 s per la scorta generale
sleep 20; for i in $(seq 150); do curl -s -o /dev/null -w '%{http_code}\n' --resolve "$R" "https://$D/"; done | sort | uniq -c
```

Il codice sta in una variabile della shell, letta senza stamparla e
senza passarla come argomento a `sudo`; `curl` gira senza `sudo`. `echo
"${#c}"` deve dare `64`. Il file di L2 e L3 è quello di Streamlit
1.63.0; senza cookie la risposta è 401 comunque, e conta solo che non
sia 429.

**Blocco 10. Riapertura e collegamento**, solo con le condizioni di
18.19.3.

```sh
sudo ufw allow 443/tcp
sudo ufw status verbose | diff ~/abetone/misure/ufw-dopo-g4.txt - && echo "ufw invariato"
sudo sh -c 'printf "https://%s/entra/%s\n" "$1" "$(grep -oE "[0-9a-f]{64}" /etc/nginx/abetone-prova-codice.conf | head -n1)"' sh "$D"
```

Atteso: `ufw invariato`. L'ultima riga è l'unico comando che stampa il
codice: il collegamento completo, da salvare nel gestore delle parole
d'ordine; il registro di `sudo` scrive il testo del comando, non il
codice. Sull'iPhone il collegamento si incolla in Safari.

**Blocchi 11-14, fuori e dal telefono**: C1, L1 e L4, C9, E6, come in
18.19.3. Il comando per L1 e L4, sul server:

```sh
sudo awk '$6 == 429 && $1 != "127.0.0.0"' /var/log/abetone-prova/accessi.log | wc -l
```

Il comando per C9, sul server:

```sh
sudo sh -c 'c=$(grep -oE "[0-9a-f]{64}" /etc/nginx/abetone-prova-codice.conf | head -n1); grep -rlF -e "$c" /var/log/; journalctl -b --no-pager | grep -cF -e "$c"; docker logs abetone-prova 2>&1 | grep -cF -e "$c"'
sudo grep -c '/entra/' /var/log/abetone-prova/accessi.log /var/log/abetone-prova/errori.log
```

**Blocco 15. E11 con C10.** I comandi di N10 (a)-(c), con `sudo nginx -t`
prima del riavvio (atteso `syntax is ok`; con un errore non si
riavvia). Dopo il riavvio le variabili della shell sono perse: prima dei
controlli di (c) si rifanno `D`, `sudo -v`, `R` e `c` come nei blocchi 0
e 9; alla fine di (c), C10:

```sh
curl -s -o /dev/null -w '%{http_code}\n' --resolve "$R" "https://$D/"
curl -s -o /dev/null -w '%{http_code}\n' -H "Cookie: abetone_accesso=$c" --resolve "$R" "https://$D/"
unset c
```

#### 18.19.3 Prove, con la regola scritta prima

| # | Prova | Passa | Non passa |
|---|---|---|---|
| C2 | Senza cookie, da dentro | `401` | `200`: ritorno indietro subito, la 443 resta chiusa |
| C3 | Cookie sbagliato, vuoto, casuale | `401` tre volte | come C2 |
| C4 | `/entra/sbagliato` | `302` verso `https://<prova.dominio>/`, **nessun** `Set-Cookie`, `Cache-Control: no-store`, le sei intestazioni | un `Set-Cookie`: ritorno indietro subito |
| C5 | `/entra/<codice>`, con il codice coperto nell'uscita | come C4 più `Set-Cookie: abetone_accesso=(codice); Path=/; Max-Age=2592000; Secure; HttpOnly; SameSite=Lax` | senza cookie o senza intestazioni: non si riapre con la modifica, si riporta |
| C6 | Con il cookie giusto | `200` | `401`: `auth_basic` con la variabile non funziona come atteso; ritorno indietro, la 443 si riapre con la configurazione di prima |
| C7 | Apertura del WebSocket senza e con il cookie | `401`, poi un codice diverso da 401 (atteso `101`) | con il cookie `401`: come C6 |
| C8 | 150 richieste a `/entra/sbagliato` | `302` e almeno qualche `429` | nessun `429`: si annota, non blocca (256 bit) |
| L2 | 450 richieste a un file statico, 18 in parallelo (tre primi caricamenti) | solo `401` | un `429`: ritorno indietro, o si corregge e si rifà; la 443 resta chiusa |
| L3 | Come L2, 1500 richieste | `401` e almeno qualche `429` | nessun `429`: si annota, non blocca |
| E8 | Di nuovo, 150 su `/` dopo 20 s | `401` e qualche `429` | nessun `429`: la scorta generale è sbagliata; ritorno indietro |
| — | **Riapertura della 443** | solo con C2-C7, L2 ed E8 passati | — |
| C1 | iPhone, Safari, rete mobile: (a) secondo piano 1 minuto e rientro; (b) telefono bloccato almeno 10 minuti e rientro; (c) Safari chiuso dal selettore, riaperto, `https://<prova.dominio>/` senza codice; (d) una domanda | nessuna richiesta in (a)-(c), la domanda risponde | una richiesta: il collegamento non si dà; si tiene la configurazione o si torna indietro, e si decide |
| L1 | Dal PC, finestra privata, primo caricamento con il collegamento | nessun `429` dato a indirizzi diversi da `127.0.0.0` | `429` su `/static/`: si conta N (file statici di un caricamento) e la scorta diventa 4 × N arrotondato alle centinaia |
| L4 | Sul PC 6 schede, più il telefono sulla Wi-Fi del PC; una domanda dall'ultima scheda | tutte caricate e collegate, la domanda risponde, nessun `429` nuovo | `429` su `/_stcore/stream` o pagine su "Connecting": si alza `limit_conn` |
| C9 | Il codice nei registri: `/var/log/`, journal dell'avvio, `docker logs`; `/entra/` nei due registri del nome | nessun file, `0`, `0`; `:0` e `:0` | il collegamento non si dà; si cambia il codice e si corregge il punto che lo ha scritto |
| E6 | Come in 18.9, con il cookie | due risposte con la riga di diagnosi | come in 18.9 |
| E11 | Come in 18.9, con `sudo nginx -t` prima del riavvio | come in 18.9 | come in 18.9 |
| C10 | Dopo il riavvio: senza cookie, con il cookie; dal telefono la pagina senza codice | `401`, `200`; nessuna richiesta | `401` con il cookie: il file del codice non è stato letto all'avvio (`sudo nginx -t`, `systemctl status nginx`); regola di E11 |

E4 ed E9 restano validi: senza cookie si riceve ancora 401, e i registri
non cambiano formato. Che cosa le prove non dicono: tre persone vere che
aprono la pagina nello stesso secondo (L2 le simula con 18 connessioni
sullo stesso file, più veloci di una rete mobile, quindi più dure
dell'uso reale); il tetto di 60 connessioni non si raggiunge a mano, L4
controlla solo che l'uso previsto ci stia dentro.

#### 18.19.4 Ritorno indietro e cambio del codice

**Ritorno alla configurazione di prima della correzione**, un comando:

```sh
sudo mv /etc/nginx "/root/nginx-scartata-$(date +%H%M%S)" && sudo tar -C / -xzpf /root/nginx-prima-cookie.tgz && sudo nginx -t && sudo systemctl restart nginx
```

Mette da parte la `/etc/nginx` modificata, rimette la copia del blocco 1
con i permessi, controlla e riavvia nginx (il `restart` chiude anche le
pagine aperte). Atteso: `syntax is ok`, poi `401` con C2. Se la 443 era
chiusa, con il 401 visto: `sudo ufw allow 443/tcp`. Se la catena si
ferma dopo il `mv`: `sudo mv /root/nginx-scartata-<ora> /etc/nginx`,
`sudo nginx -t`, e si riporta. La cartella scartata contiene il codice:
si cancella quando non serve più.

**Togliere l'accesso a tutti: cambio del codice.**

```sh
sudo sh -c 'sed -i -E "s/[0-9a-f]{64}/$(openssl rand -hex 32)/g" /etc/nginx/abetone-prova-codice.conf'
sudo sh -c 'grep -oE "[0-9a-f]{64}" /etc/nginx/abetone-prova-codice.conf | uniq -c | sed -E "s/[0-9a-f]{64}/(codice)/"'
sudo stat -c '%a %U:%G %n' /etc/nginx/abetone-prova-codice.conf
sudo nginx -t && sudo systemctl restart nginx
```

Atteso: `3 (codice)`, `600 root:root`, `syntax is ok`. Il `restart`
chiude i WebSocket aperti; il collegamento vecchio e i cookie vecchi
portano alla richiesta della parola d'ordine. Per chiudere anche quella,
si cambia la parola (18.5). Il collegamento nuovo si vede con l'ultimo
comando del blocco 10.

**Corretto il 12/12/2026** (18.20): il codice compare ora in 4 punti del
file, quindi l'atteso è `4 (codice)`. Il cambio annulla anche i cookie
ottenuti con la parola d'ordine.

#### 18.19.5 Esiti (12/12/2026, riportati da chi mantiene il progetto)

| # | Esito | Stato |
|---|---|---|
| N0-N8, E0-E4 (prima sera) | DNS su tutti e quattro i server autorevoli; certificato ottenuto al primo tentativo, scade il 12/03/2027; 401 da dentro e da fuori; 301 da http; `robots.txt`; intestazioni presenti; 8501 chiusa da fuori; `ufw` con le sole righe nuove 80 e 443; `logrotate` senza errori; file di prova tolto; `nginx -t` valido. Dal browser del PC l'app si apre con la parola d'ordine e risponde | **passano** |
| E5, con la parola d'ordine | iPhone, Safari, rete mobile: lucchetto valido, pagina aperta, ma la parola richiesta a ogni rientro dopo il secondo piano (anche due volte di fila con la parola giusta; salvarla non aiuta); lo stato della pagina resta | **non passa**: motivo di questa correzione |
| E7 | recupero 7,20, 7,31, 7,02 s; mediana 7,20 s (soglia 8 s), massimo 7,31 s (limite 8,10 s) | **passa** |
| E8, prima della correzione | 140 con 401 e 10 con 429 su 150; ma 62 file statici respinti con 429 al primo caricamento dal PC | il limite agisce; la scorta non regge un caricamento: motivo dei limiti nuovi |
| E9 | indirizzi tutti ridotti, nessun `?` | **passa** |
| E10 | rinnovo simulato riuscito | **passa** |
| S7 (a), `kill 1` | riavvii da 0 a 1, `running healthy`, ripartita nello stesso secondo | **passa** |
| Applicazione | `nginx -t` in errore su `map_hash_bucket_size`; corretto in T1 (sopra), configurazione valida | fatto |
| C2, C3 | 401 quattro volte | **passano** |
| C4 | 302 senza cookie | **passa** |
| C5 | 302 con `Set-Cookie` | **passa** |
| C6 | 200 con il cookie | **passa** |
| C7 | WebSocket 401 senza cookie, 101 con il cookie | **passa** |
| C8 | 138 con 302 e 12 con 429 | **passa**: il limite vale anche sull'ingresso |
| L2 | 450 con 401 | **passa** |
| L3 | non riportato | — |
| E8, dopo la correzione | 140 con 401 e 10 con 429 | **passa** |
| Riapertura della 443 | `ufw invariato` | fatta |
| C1 | iPhone, Safari, rete mobile: ingresso dal collegamento senza richieste; nessuna richiesta dopo il secondo piano (a); seconda domanda riuscita dopo dieci minuti di telefono bloccato (b, d, insieme a E6). Il caso (c), Safari chiuso dal selettore e riaperto, non è riportato a parte | **passa** |
| E6 | seconda domanda riuscita dopo dieci minuti di telefono bloccato, senza ricaricare | **passa** |
| L1, L4 | finestra privata sul PC, sei schede, domanda dall'ultima; i `429` a indirizzi esterni restano 62, quelli di prima della correzione: nessuno nuovo | **passano** |
| C9 | codice assente da `/var/log`, dal journal e dai registri dell'app; nessuna riga `/entra/` in `accessi.log` ed `errori.log` | **passa** |
| E11 (S7 b), prima del riavvio | `nginx -t` valido; `docker`, `nginx`, `certbot.timer` `enabled`; `unless-stopped`; avvio del sistema 2026-12-11 12:32:34; riavvio alle 21:47:56 | — |
| E11 (S7 b), dopo il riavvio, senza comandi a mano | avvio del sistema 2026-12-12 21:48:09; `docker`, `nginx` e `certbot.timer` `active`; contenitore `running healthy`, partito alle 20:48:20 UTC (21:48:20 ora italiana, 11 s dopo l'avvio del sistema), `OOMKilled false`; in ascolto 22, 80 e 443 su tutte le interfacce, 8501 solo su `127.0.0.1`; `ufw invariato` | **passa** |
| C10 | 401 senza cookie, 200 con il cookie | **passa** |
| Connessioni del contenitore (17.16, facoltativa) | non riportata | saltata |

Non riportati a parte, e non necessari alla regola: l'ora di partenza di
nginx (`ActiveEnterTimestamp`): un servizio `active` dopo il riavvio è
partito per forza dopo l'avvio del sistema; la pagina dal telefono dopo
il riavvio (C10 da dentro con il cookie dà 200); L3.

**Esito del passo 27 (12/12/2026): fatto.** E0-E11 passano, con E5 nella
forma corretta di 18.19 (collegamento d'ingresso; con la sola parola
d'ordine non passava); C1-C10 e L1, L2, L4 passano. Due giri su due del
tetto, la riserva usata per la correzione. S7 è chiuso (17.16), e con
lui il giro 3. **Prima di dare il collegamento** restano i punti 2-5 di
18.18: la spesa vera della chiave e il tetto mensile alzato prima della
settimana a server fermo; il messaggio con le quattro avvertenze;
il collegamento trattato come segreto (18.19: è lui che dà l'accesso;
la parola d'ordine, per chi la riceve, per un canale diverso);
pochissimi valutatori.

**Che cosa non ho potuto stabilire** (in aggiunta a 18.14): il motivo
vero per cui Safari non riusa le credenziali Basic dopo il secondo
piano; il comportamento di Safari con il cookie oltre i primi giorni (il
limite a 7 giorni di Safari colpisce la memoria scrivibile da
JavaScript, non un cookie `HttpOnly` messo dal server dello stesso sito:
da conoscenza generale, non verificato).

**Soluzione migliore, da valutare a parte.** Un codice per persona invece
di uno comune: le stesse due `map`, con una riga per valutatore in
ciascuna e un ruolo nel commento (`# valutatore-1`). Si toglie l'accesso
a una persona sola cancellando le sue due righe e riavviando nginx, e un
collegamento inoltrato si chiude da solo; il costo è un collegamento da
mandare a ogni persona. I registri restano senza codice e senza persona.
In coda.

### 18.20 Correzione del 12/12/2026 sera: il cookie anche a chi entra con la parola d'ordine

**Approvata e applicata il 12/12/2026** da chi mantiene il progetto.
Proposta da Claude Code in chat, giro di sola proposta; comandi lanciati
sul server da chi mantiene il progetto. Il passo 27 aveva usato i suoi
due giri: questa è una correzione a parte, con tetto di un giro senza
riserva (con una prova non passata si tornava alla configurazione di
18.19).

**Perché.** Con 18.19 su iPhone entrava senza richieste solo chi apriva
il collegamento d'ingresso; chi entrava con nome e parola d'ordine se
la vedeva chiedere a ogni rientro (E5).

**Che cosa cambia.** Due aggiunte, nient'altro:
- in fondo al file del codice, una mappa nuova:

  ```nginx
  # Il cookie d'ingresso anche a chi entra con nome e parola d'ordine giusti:
  # solo su una risposta 200 dell'app, che arriva solo dopo auth_basic
  # superato, e solo se la parola era richiesta (cioè senza un cookie valido).
  map "$abetone_parola|$status|$upstream_status" $abetone_cookie_parola {
      "Prototipo in prova|200|200"  "abetone_accesso=<codice>; Path=/; Max-Age=2592000; Secure; HttpOnly; SameSite=Lax";
      default                       "";
  }
  ```

  Il codice è lo stesso di 18.19, copiato dentro `sudo sh -c`: il
  collegamento e i cookie già dati restano validi. Il codice compare ora
  in 4 punti del file;
- in T3, in fondo alla `location /`, dopo `proxy_send_timeout 3600s;`:

  ```nginx
          # Cookie d'ingresso a chi è appena entrato con la parola d'ordine;
          # un add_header qui toglie quelli del server, che si ripetono.
          include /etc/nginx/snippets/abetone-intestazioni.conf;
          add_header Set-Cookie $abetone_cookie_parola;
  ```

T1, T2, le intestazioni, i limiti e `/static/` non cambiano.

**Perché una richiesta respinta non riceve il cookie.**
- `auth_basic` agisce nella fase di accesso: una parola sbagliata
  termina lì con 401 e non arriva all'app, quindi niente `200|200`.
- Le risposte che nascono prima del controllo hanno un altro esito
  (429 dei limiti, 400 o 413 della lettura della richiesta).
- La riga sta solo nella `location /`, dove l'unica risposta 200 è
  quella dell'app.
- Non si usa `$remote_user`: è il nome letto dall'intestazione prima
  del confronto della parola, presente anche sui 401 e su `/robots.txt`,
  che risponde 200 senza parola (P3).
- Se `$upstream_status` fosse vuoto al momento delle intestazioni, il
  cookie non arriverebbe: un errore che non apre niente (P4 lo avrebbe
  mostrato).

**Conseguenza per chi gestisce.**
- Chi entra con la parola d'ordine riceve un cookie di 30 giorni.
  **Cambiare la parola d'ordine di un utente non gli toglie più
  l'accesso prima di 30 giorni**, se è già entrato.
- **Per togliere l'accesso a tutti si cambia il codice** (18.19.4,
  atteso ora `4 (codice)`). Il cambio annulla insieme il collegamento e
  tutti i cookie, anche quelli ottenuti con la parola. Dopo il cambio
  si entra solo con la parola d'ordine: per chiudere anche quella si
  cambia la parola (18.5), dopo il codice.
- Corretto qui: 18.5 ("la parola nuova vale subito") vale ancora per
  chi entra senza cookie, non per chi ha già il cookie.

**Il file degli utenti web** contiene ora due utenti (N3 ne prevedeva
uno). Per questo il blocco 6 si è corretto all'applicazione (sotto).

#### 18.20.1 Comandi

Blocchi 0-9 della proposta, con la stessa forma di 18.19.2:
- il nome in `D`;
- copia di `/etc/nginx` in `/root/nginx-prima-cookie-parola.tgz` (`600`);
- la 443 chiusa durante la modifica;
- file con `sudo tee` e heredoc tra apici;
- confronto di T3 con la copia;
- riapertura dopo le prove da dentro.

Ritorno indietro, un comando, come in 18.19.4, con la copia nuova:

```sh
sudo mv /etc/nginx "/root/nginx-scartata-$(date +%H%M%S)" && sudo tar -C / -xzpf /root/nginx-prima-cookie-parola.tgz && sudo nginx -t && sudo systemctl restart nginx
```

**Blocco 6, corretto all'applicazione.** Il nome per le prove si
scrive fisso, non si legge dal file, che ha due righe. `<utente_web>` è
il nome di uno dei due utenti, scritto a mano sul server; la parola si
chiede senza mostrarla e non va negli argomenti di nessun comando.

```sh
U='<utente_web>'
sudo grep -c "^$U:" /etc/nginx/abetone-prova.htpasswd
read -rsp "Parola d'ordine web: " P; echo
```

Atteso: `1`, poi la richiesta della parola. Con `0` il nome è
sbagliato e non si va avanti.

#### 18.20.2 Esiti (12/12/2026 sera, riportati da chi mantiene il progetto)

| # | Esito | Stato |
|---|---|---|
| Preparazione | `nginx -t` valido; 401 da dentro; copia della configurazione fatta prima di toccare; codice in 3 punti; `map_hash_bucket_size 128` alla riga 4 di T1; 443 chiusa per tutta la modifica | fatto |
| Mappa nuova | codice in 4 punti, nessun segnaposto, `600 root:root` | fatto |
| T3 | confronto con la copia: solo `87a88,91`, quattro righe aggiunte (due di commento, l'`include` delle intestazioni, `add_header Set-Cookie` con la variabile nuova), nessuna tolta; `nginx -t` valido, ricarica, 401 da dentro | fatto |
| P1 | senza credenziali: 401, 6 intestazioni, nessun cookie | **passa** |
| P2 | parola sbagliata: 401, 6 intestazioni, nessun cookie | **passa** |
| P3 | `/robots.txt` con credenziali sbagliate: 200, 6 intestazioni, nessun cookie | **passa** |
| P4 | parola giusta: 200, `Set-Cookie` con `Path=/`, `Max-Age=2592000`, `Secure`, `HttpOnly`, `SameSite=Lax`, 6 intestazioni; "cookie ricevuto = codice" | **passa** |
| P5 | con il cookie ricevuto: 200 senza `Set-Cookie` nuovo, 6 intestazioni; WebSocket 401 senza cookie, 101 con | **passa** |
| P6 | 150 tentativi con parola sbagliata: 143 con 401, 7 con 429, nessun `Set-Cookie` | **passa** |
| P7 | codice assente da `/var/log`, dal journal e dai registri del contenitore (0 e 0) | **passa** |
| Riapertura e R1 | nginx riavviato, 443 riaperta, nginx attivo, 401 da dentro, `ufw` uguale a `ufw-dopo-g4.txt` | **passa** per la parte riportata |
| I0-I4 | iPhone, Safari non in navigazione privata, dati del sito cancellati prima: ingresso scrivendo l'indirizzo, nome e parola una volta sola; nessuna richiesta al rientro dal secondo piano, dopo Safari chiuso e riaperto, dopo dieci minuti di blocco | **passano** |

Non riportati a parte: dopo il riavvio di nginx, il 200 con il cookie e
quello con la parola d'ordine (R1). Il 401 e il WebSocket con il cookie
(P5) bastano a dire che la configurazione è attiva; il telefono è
entrato dopo. Non riportata nemmeno la domanda di I3: il rientro senza
richieste c'è, la risposta non è annotata.

**Esito: correzione fatta.** Un giro su uno. Il collegamento resta il
segreto principale, e da oggi lo è anche la parola d'ordine, per 30
giorni dopo il primo ingresso. Prima di dare l'accesso restano i punti
2-5 di 18.18.

---

## Soluzione migliore, da valutare a parte

**Approvata il 09/12/2026** e applicata nel giro 1 con due Dockerfile
(`docker/Dockerfile.ambiente` e `docker/Dockerfile`) invece di due `FROM`
in un file solo: lo strato pesante ha un nome e un'impronta suoi, e lo
strato sottile si costruisce sopra senza toccarlo né scaricare niente.

**Separare l'immagine in "ambiente" e "app".** Un'immagine di base del
progetto con Python, pacchetti e modelli (gli strati pesanti, circa 2,5
GB, che cambiano solo con una decisione sulle versioni), e sopra uno
strato sottile con codice e dati (pochi MB). Ogni cambio di codice o di
interruttore sposta al server solo lo strato sottile, e l'ambiente misurato
dagli ordini resta lo stesso byte per byte finché non lo si ricostruisce
apposta. Con la stessa logica la misura degli ordini si rifà **solo**
quando cambia l'ambiente, non a ogni cambio di codice che non tocca il
recupero. È lo stesso Docker di questo piano organizzato in due
`FROM`: si può decidere al giro 1 senza costi in più.

**Più avanti (coda, non ora):** un file di vincoli con tutte le versioni
transitive, generato dall'immagine misurata; e un controllo "motore
pronto" che carichi il motore all'avvio invece che alla prima domanda.

---

## Soluzione migliore per il giro 3 e dopo, da valutare a parte

Scritta l'11/12/2026 con la proposta della sezione 17; non fa parte del
giro 3.

**Lo strato pesante una volta come file, lo strato sottile costruito sul
server dal repository pubblico.** La strada B (17.1) manda al server 1,2
GB a ogni cambio di codice, perché `docker save` salva l'immagine intera.
Dopo il giro 3 il server ha già `abetone-ambiente:1`, con l'Id del PC. Per
ogni commit nuovo basterebbe, sul server: `git clone` del repository
pubblico la prima volta e `git fetch` le altre, `git checkout <commit>`,
poi `sudo docker build --network none -f docker/Dockerfile --build-arg
AMBIENTE=abetone-ambiente:1 -t abetone-prova:<commit> .`. Pochi secondi,
nessun file da copiare, e il server gira esattamente il commit pubblico.

Che cosa cambia rispetto a B:
- l'Id dello strato sottile non è più quello del PC: il controllo
  d'identità diventa l'impronta dell'elenco sotto `/app` (17.2), e lo
  strato pesante resta quello misurato;
- **fine riga**: sul PC la copia di lavoro ha `core.autocrlf=true`, quindi
  i file di testo dell'immagine costruita sul PC hanno CRLF (16.6, punto
  7); quelli di un clone su Linux hanno LF. Python e i CSV letti dal
  codice non ne risentono (da confermare con R2 e con il SQLite, che è un
  file binario e non cambia), ma l'impronta dell'elenco di `/app` sarà
  diversa da quella del PC: la si confronta con un'immagine costruita sul
  PC da un'estrazione con LF, oppure si accetta R2 come controllo;
- il server esce verso GitHub e, se il frontend di BuildKit non è nella
  sua cache, verso Docker Hub;
- `COMMIT_APP` si può scrivere nell'immagine alla costruzione (voce in
  coda), e il file dei segreti non cambia più a ogni versione.

Da decidere dopo il giro 3, se B si rivela scomoda alla prima modifica
del codice.

**(11/12/2026) Un Id che si riproduce: costruire senza attestazione di
provenienza.** Nei passi P1-P5 (17.14) l'Id dello strato sottile è
cambiato tra due costruzioni identiche, perché con l'archivio di
containerd l'Id è l'impronta dell'indice, e l'indice contiene
un'attestazione con l'ora della costruzione. Con l'opzione
`--provenance=false` di `docker build` (un'opzione del comando, nessun
file cambia) l'indice non avrebbe l'attestazione: due costruzioni dello
stesso commit darebbero lo stesso Id, e il confronto tra PC e server
tornerebbe a una riga sola, qualunque archivio usi il server. Lo strato
pesante resta com'è (ha già la sua attestazione, e rifarlo vorrebbe dire
rifare le misure). Da decidere alla prossima costruzione dello strato
sottile; fino ad allora il confronto si fa sulla configurazione (17.14).
Voce in coda: `docs/coda.md`, "Piano Docker, giro 3", voce 5.

---

## Soluzione migliore per l'accesso dall'esterno, da valutare a parte

Scritta l'11/12/2026 con la proposta della sezione 18; non fa parte di
quel giro.

**Una parola d'ordine per persona invece di una comune.** Stesso nginx,
stesso file: una riga per chi valuta, con un nome di ruolo
(`valutatore-1`, `valutatore-2`, …) e una parola sua, scritta con
`htpasswd -B` come in 18.5 (senza `-c` dalla seconda). Che cosa cambia:
- si toglie l'accesso a una persona sola (`htpasswd -D … valutatore-2`
  e `restart` di nginx) senza ridistribuire niente agli altri;
- una parola girata a terzi si riconosce e si chiude da sola;
- il costo: una parola da mandare a ogni persona invece di una.

Il registro degli accessi resta senza nome utente (T1), così le visite
non si legano alla persona; se un giorno servisse sapere chi usa l'app,
è un dato personale e va col punto sulla privacy (E-10). Si può fare
anche subito, al posto di E-3, con gli stessi comandi; lo propongo a
parte perché il compito chiede una parola comune.

**Considerata e non raccomandata ora**: un servizio di accesso con
identità davanti al server (collegamento in uscita dal server, nessuna
porta aperta, accesso con un codice mandato per email a ogni persona).
Toglie le porte 80 e 443 e la parola d'ordine, ma il servizio esterno
termina la cifratura e vede le domande, il nome deve passare sotto la
sua gestione DNS, e ogni persona lascia un indirizzo email presso un
terzo: un punto in più per la privacy e una dipendenza nuova, troppo per
questo fine settimana.
