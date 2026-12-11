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

Sezioni 0-11: la proposta come scritta nel giro di sola proposta del
09/12/2026, con le correzioni rese necessarie dalle decisioni (indicate
come "Corretto dopo l'approvazione"). Sezioni 12-15: decisioni, giro 1,
proposta su uv, comandi del giro 2. Sezione 16: esiti del giro 2.
Sezione 17: piano operativo del giro 3. In fondo, due sezioni "Soluzione
migliore": quella del giro 1 e quella del giro 3.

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
