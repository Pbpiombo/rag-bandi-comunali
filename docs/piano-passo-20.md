# Piano del passo 20 minimo: domande salvate e due tasti sotto la risposta

**Approvato il 10/12/2026** da chi mantiene il progetto, con le decisioni
della sezione "Decisioni del 10/12/2026" qui sotto. **Giro 1 di 4 fatto il
10/12/2026** (sezione 12): codice spento su `main`, nessuna scrittura su
Postgres. **Giro 2 di 4 fatto il 10/12/2026** (sezione 12): schema e
utenti creati a mano da chi mantiene il progetto, permessi controllati
(C5), tempi misurati (C7), script di esportazione; solo righe finte.
**Giro 3 di 4 fatto il 10/12/2026** (sezione 12): accensione sull'app di
prova da parte di chi mantiene il progetto, C4 passata; C6 e C7 dal cloud
non misurate, C8 rimandata, dichiarate come limite. Le sezioni 0-11 sono la proposta come scritta nel giro di sola
proposta; dove una decisione la cambia, vale la decisione, e il testo di
prima resta con la nota "Corretto dopo l'approvazione".

## Decisioni del 10/12/2026

Prese da chi mantiene il progetto sulla tabella della sezione 10 e sulla
proposta del giro 1.

1. **D1, D2, D5, D6, D7, D8, D9, D10, D11, D13, D14, D15** approvate come
   raccomandato.
2. **D3 modificata.** Sotto la risposta restano sempre visibili solo "Ha
   risposto alla tua domanda?" con Sì e No, e il collegamento "Segnala un
   errore". Le categorie e la nota facoltativa compaiono solo dopo un No o
   dopo "Segnala un errore". Categorie approvate, quattro invece di sei:
   "Un dato è sbagliato"; "Un bando non c'entra o è scaduto"; "Manca un
   bando che conosco"; "La risposta non è chiara". Motivo della riduzione:
   per chi usa l'app "non c'entra" e "è scaduto" sono lo stesso giudizio
   (il bando non andava proposto), e la differenza si legge dalla data;
   "un link non si apre" è raro e sta nella nota.
3. **D4 approvata** con il testo esatto della riga di avviso: "Le domande
   e le risposte vengono salvate per migliorare l'assistente. Non salviamo
   chi sei. Non scrivere nomi o dati personali."
4. **D12 modificata.** L'accensione si fa sull'app di prova dove sta oggi
   (Streamlit, ramo `prova-fermata-5`). Il passo non aspetta il server:
   ogni dipendenza dal giro 3 del piano Docker è tolta (sezioni 2.3 e 8,
   note "Corretto dopo l'approvazione").
5. **D10 vale da subito**: le domande salvate Claude Code non le legge
   senza il via di chi mantiene il progetto, nemmeno per provare
   l'esportazione. Per le prove, righe finte.
6. **In coda e nell'indice**, con la nota "prima del pilota": utente di
   sola lettura su `chunk_motore` al posto del proprietario. In coda: la
   scrittura attraverso una funzione del database (sezione 11).
7. **Parere sulla privacy: è una condizione, non un giro.** L'app con il
   salvataggio acceso non si dà a nessuno oltre al consulente pilota
   prima del parere della sezione 4 (D15).
8. **`src/chains/rag.py`**: autorizzata la sola aggiunta della chiave
   "uso" in `con_testo_della_risposta`, dopo la risposta del modello e solo
   con `SALVA_DOMANDE` acceso; `prepara` e tutto ciò che costruisce la
   richiesta non cambiano.
9. **`commit_del_codice`**: senza `COMMIT_APP` e senza la cartella `.git`
   il campo resta vuoto e la riga si salva lo stesso, con un test.
10. **`docs/registro-domande.sql`**: solo segnaposti; nessun nome di utente
    del database, nessuna password, nessun indirizzo, nessun nome di
    progetto.
11. Autorizzata l'aggiunta di `SALVA_DOMANDE` all'elenco degli interruttori
    spenti su `main` in `tests/test_fermata_5.py` (`SPENTI_SU_MAIN`).

Decisioni annotate dopo l'accensione (giro 3, 10/12/2026), da chi mantiene
il progetto, sul comportamento visto nelle prove a mano:

12. **Dopo un Sì resta visibile "Segnala un errore".** Voluto: una
    risposta può andare bene e avere lo stesso un dato sbagliato.
13. **Dopo "Segnala un errore" restano Sì e No.** Voluto: il giudizio
    sulla risposta e la segnalazione di un errore sono due informazioni
    diverse.

---

**Proposta da approvare** (testo del giro di sola proposta). Scritta da Claude Code il 10/12/2026, giro di
sola proposta: nessun codice, nessun test nuovo, nessuna chiamata al
modello, nessuna rete, nessun Postgres. Punto 3 dell'ordine di lavoro del
03/12/2026 (`docs/roadmap.md`, "Ordine dei passi"); righe 13, 14 e 15 di
`docs/modifiche-in-attesa.md`.

**Stato alla scrittura.** `main` a `3c53494`, pulito. pytest: 2351
passed, 3 deselected, 2 xfailed. ruff: 11. Impronta istruzioni
`03472bc0`. Tappa 7 chiusa nel codice, selezione accesa sul ramo
`prova-fermata-5`.

**Decisione di partenza** (chi mantiene il progetto, 10/12/2026). Lo
scopo è uno storico di domande e risposte su cui lavorare, non il
tracciamento degli utenti:

- il testo della domanda e il testo della risposta si salvano;
- dell'utente non si salva niente: nessun nome, nessun indirizzo IP,
  nessun dato del browser; solo un identificativo di sessione casuale, per
  sapere che due domande vengono dalla stessa visita;
- nella pagina una riga avvisa che le domande vengono salvate, perché la
  domanda è testo libero e qualcuno può scriverci un nome.

**Fonti lette.** `docs/roadmap.md` ("Ordine dei passi", passo 20 in
sezione E, "Decisioni prese"); `docs/coda.md` (voce "Tasto di
segnalazione sulla risposta" con le aggiunte del 28/11, 30/11 e 03/12;
"Disegno dell'app (22/11/2026)", aggiunta "Segnalazione degli errori";
voce del 28/11 "imparare dall'uso"; "Domanda vaga e bandi selezionati,
tappa 7 (30/11/2026)", voci 4 e 5 sulla selezione come segnale);
`docs/modifiche-in-attesa.md` (punto 3, righe 13-15); `docs/piano-tappa-7.md`
(decisioni 20-27, sezioni 0 e 2); `docs/piano-fermata-5.md` (sezione 0,
punto 11, protezione per righe); `docs/piano-docker.md` (sezioni 2, 6, 12
e 16.7); il codice di `app/app.py` (`chiama_la_catena`,
`pagina_con_selezione`, `main`, `mostra_esito`, `mostra_verifica`,
`riga_versione`, chiavi di sessione), `src/chains/rag.py` (`prepara`,
`con_testo_della_risposta`, `impronta_istruzioni`), `src/pgstore.py`,
`src/motore.py` (`connetti_postgres`, `ArchivioPostgres`, `Motore`),
`src/verification/controllo.py` (`Esito`, `giudizio`, `fonti_di`),
`src/database/modelli.py` (`Risultato`, `VoceBando`), `src/config.py`
(solo i nomi degli interruttori), `scripts/diagnostica/prova_insieme.py`
(le funzioni di conversione in JSON, righe 408-438).

---

## 0. Due fatti dal codice che decidono la forma del piano

1. **Sul percorso a selezione spenta la risposta non resta in sessione.**
   In `main` (`app/app.py`, dopo `if not st.button("Chiedi")`) l'esito si
   disegna e basta: al clic su qualunque altro tasto Streamlit riesegue la
   pagina, "Chiedi" non risulta premuto e la risposta sparisce. Un tasto
   "Sì, ha risposto" lì cancellerebbe la risposta che giudica. Il percorso
   a selezione accesa (`pagina_con_selezione`) invece tiene l'esito in
   `st.session_state["ultimo_esito"]` e lo ridisegna senza richiamare la
   catena: è il posto naturale dei due tasti. Proposta (D1): il passo 20
   vale **solo con `SELEZIONE_BANDI` acceso**, come il motore vale solo con
   i suoi tre interruttori (`docs/piano-fermata-5.md`, sezione 0, punto 7).
   L'app di prova ha la selezione accesa; la demo non cambia.
2. **L'app oggi si collega a Postgres come proprietaria delle tabelle.**
   `--stato` lo ha detto il 04/12/2026 (`docs/piano-fermata-5.md`, sezione
   0, punto 11): la connessione scavalca la protezione per righe. La sola
   lettura è garantita da `conn.read_only = True` in `connetti_postgres`,
   cioè dal codice, non dai permessi. Il salvataggio **non** deve passare
   da quella connessione con `sola_lettura=False`: serve un utente nuovo,
   con un indirizzo suo (sezione 3).

---

## 1. Che cosa vede l'utente, passo per passo

Tutto quel che segue compare solo con `SALVA_DOMANDE` e `SELEZIONE_BANDI`
accesi (sezione 5).

**a. La riga di avviso sul salvataggio.** Sempre visibile, subito sotto la
casella "Domanda" e sopra "Chiedi" (e sopra la riga "Le prossime domande
valgono per n bandi selezionati", quando c'è), come didascalia
(`st.caption`), non come riquadro colorato. Testo proposto:

> Le domande e le risposte vengono salvate per migliorare l'assistente.
> Non salviamo chi sei: niente nome, indirizzo o dati del browser. Non
> scrivere nella domanda nomi, recapiti o altri dati personali.

Motivo della posizione: è accanto al punto in cui si scrive (voce del
03/12/2026 in `docs/coda.md`: "da tenere sempre visibile accanto alla
casella della domanda"). La barra laterale sul telefono è chiusa
(`docs/piano-tappa-7.md`, decisione 24), quindi non va lì.

**b. I due tasti.** Sotto la risposta, dopo "Bandi citati" e "Bandi che non
ho potuto valutare", prima di "Verifica" (cioè dentro la colonna di
sinistra di `mostra_esito`, dove l'occhio arriva finita la lettura). Una
riga:

> **Ha risposto alla tua domanda?** [Sì] [No]      [Segnala un errore]

- "Sì" e "No" registrano il giudizio con un clic, senza altro.
- "Segnala un errore" apre sotto un piccolo modulo (`st.form`):
  - una scelta, facoltativa, tra le voci del 19/11 (`docs/coda.md`, "Tasto
    di segnalazione sulla risposta") ridotte a sei: "Un dato è sbagliato";
    "Un bando proposto non c'entra"; "Un bando proposto è scaduto o non più
    disponibile"; "Manca un bando che conosco"; "Un link o una fonte non si
    apre"; "La risposta è poco chiara". "Risposta utile" esce dalla lista
    perché c'è già "Sì"; "non ha trovato niente ma mi aspettavo qualcosa"
    si raccoglie con "No" (D3);
  - una **nota facoltativa**, al più 1000 caratteri, con il segnaposto
    "Facoltativa. Non scrivere nomi o dati personali.";
  - il tasto "Invia la segnalazione".

**c. Dopo il clic.**

- La risposta, la verifica, le fonti e i tasti "Seleziona" restano come
  erano: l'esito si ridisegna dalla sessione.
- Al posto di "Sì" e "No" compare "Grazie: giudizio registrato." Al posto
  del modulo, "Grazie: segnalazione registrata." Su quella risposta i
  tasti non ricompaiono (stato in sessione per identificativo di
  risposta); con una domanda nuova ricompaiono.
- Se la scrittura del giudizio fallisce: "Non è stato possibile registrare
  il giudizio. Riprova più tardi." e i tasti restano. La risposta resta.

**d. Che cosa non deve succedere.**

- Nessuna chiamata al modello né al router: i tasti non toccano la catena.
  Si prova contando le chiamate a `invoke` (sezione 7, T5).
- Nessun ricalcolo del recupero, della verifica o dei bandi citati.
- La risposta non sparisce e non si sposta; la proposta del riquadro della
  scelta non si riapre e non si chiude.
- Nessun salvataggio a ogni riesecuzione della pagina: la riga della
  domanda si scrive una volta, quando l'esito nasce (T7).

---

## 2. Che cosa si salva

Due tabelle, entrambe in sola aggiunta (sezione 3): **`domande`**, una
riga per ogni risposta prodotta; **`segnali`**, una riga per ogni gesto
dell'utente su una risposta (giudizio, segnalazione, scelta nel riquadro,
"Seleziona", "Togli"). Il giudizio sta in una tabella a parte perché arriva
dopo la risposta e l'utente che scrive non può modificare righe (permesso
di sola aggiunta).

### 2.1 Tabella `domande`, campo per campo

| Campo | Che cosa | Motivo |
|---|---|---|
| `id_risposta` | identificativo casuale (uuid4) generato dall'app | lega i segnali alla risposta; generato dall'app così l'inserimento non chiede di rileggere la riga (`RETURNING` vuole il permesso di lettura) |
| `id_sessione` | uuid4 casuale, creato al primo giro della sessione Streamlit e tenuto in `st.session_state` | sapere che due domande vengono dalla stessa visita; una ricarica della pagina è una visita nuova. Nessun cookie, nessun legame con la persona |
| `creato_il` | ora in UTC, scritta dall'app | ordine e periodo; UTC per non dipendere dal fuso del server (Europe/Rome nel contenitore, decisione 8 del piano Docker) |
| `ente` | codice dell'ente del menu | le interrogazioni per ente; codice di un ente pubblico, non un dato personale |
| `provenienza` | "domanda", "selezionati", "riquadro" (`CHIAVE_PROVENIENZA`) | da dove nasce la chiamata; senza, una risposta dal riquadro sembra una domanda nuova |
| `id_risposta_origine` | per le chiamate dal riquadro, l'`id_risposta` della risposta che ha proposto i candidati | ricostruire la coppia "domanda ambigua, bando scelto" |
| `domanda` | testo della domanda, intero | è lo scopo del passo |
| `risposta` | testo della risposta, intero | è lo scopo del passo |
| `stop_reason` | `stop_reason_risposta` | riconoscere le risposte troncate |
| `decisione_router` | la `decisione` del router, in JSON | sapere se un errore nasce dal router (interrogazioni, documenti sì o no) |
| `bandi_scelti` | ids usati per la risposta (vuoto se nessuno) | coppia ente-bandi coerente (decisione 20 della tappa 7) |
| `proposti` | ids del riquadro da cui viene la scelta, se c'era | la regola D5 dipende da questi |
| `candidati` | ids proposti nel riquadro **da questa** risposta | il riquadro mostrato; l'esito della proposta sta in `segnali` |
| `selezione_ignorata` | vero o falso | la risposta è su un bando nominato, non su quello scelto (D5) |
| `filtro_bando` | ids del filtro dei frammenti, o vuoto | se i documenti erano ristretti a un bando |
| `scelti_senza_avviso` | ids tra i `bandi_scelti` che non hanno frammenti di avviso nel motore (`motore.bandi_con_avvisi`); vuoto senza motore | lista di priorità per lo scarico degli avvisi (sezione 2.4) |
| `frammenti` | per ogni frammento passato al modello, nell'ordine: posizione, `fonte`, `chunk_num`, `id_bando`, pagina, `stato_bando`, impronta del testo (`impronta_testo`), origini (densa, lessicale, vicino), **testo pulito** | rileggere e riverificare la riga anche quando l'archivio sarà cambiato (sezione 2.3); il testo è di documenti pubblici, non dell'utente |
| `esiti_dati` | gli esiti delle interrogazioni in JSON (`Risultato` con `voci` e `fonti`), con la stessa conversione di `prova_insieme.py` | il verificatore li usa come fonti dei dati `[Dn]`; senza, la riverifica è impossibile |
| `richiesta` | i tre testi variabili della richiesta al modello: `profilo`, `contesto`, `dati` | ricostruire la richiesta byte per byte con le istruzioni del commit (sezione 2.3) |
| `bandi_citati` | per ogni bando citato: id, titolo, url (`bandi_citati(risposta, esiti_dati)`) | che cosa l'utente ha visto come proposta |
| `verifica_livello` | "verde", "arancione", "rosso", "nessuno" | il colore che l'utente ha visto |
| `verifica_messaggio` | il messaggio del pannello | idem |
| `verifica_esiti` | tutti gli `Esito` del pannello (tipo, valore, frammenti, stato, dettaglio, contesto), dopo gli stessi passaggi di `mostra_verifica` (date degli intervalli rossi, raggruppamento) | i dati non trovati con il loro contesto; anche i verificati, per contare i falsi rossi |
| `tempo_totale` | secondi, misurati dall'app intorno a `catena.invoke` | costo in attesa per l'utente; non tocca la catena |
| `tempo_recupero` | secondi, solo se l'esito lo porta (`DIAGNOSI_ONLINE`) | la misura 3 della fermata 5 nel tempo |
| `uso` | token in entrata e in uscita della risposta (D7) | costo per domanda, per il passo 21 |
| `versioni` | `impronta_istruzioni()`, `MODEL_NAME`, commit del codice, revisioni dei modelli di embedding e riordino, valori degli interruttori (`ORDINE_C_LR`, `FILTRO_PER_BANDO`, `SPOSTAMENTI_VICINI`, `MOTORE_SU_POSTGRES`, `SELEZIONE_BANDI`, `K_DEFAULT`), data di riferimento degli stati (`data_di_oggi()`), impronta dell'archivio dei frammenti e del database SQLite | sapere con che cosa è nata la risposta (sezione 2.3) |

**Che cosa non si salva**, e il test T10 lo fissa con un elenco chiuso
delle chiavi: indirizzo IP, intestazioni HTTP, agente del browser, lingua,
dimensioni dello schermo, cookie, identificativo della sessione di
Streamlit (che è suo, non nostro), nome dell'ente scritto come testo
libero, testo del ragionamento del modello, contesti scritti dal modello
per i frammenti (servono solo a cercare: CLAUDE.md, "Principi").

**Domande non andate a buon fine** (errore del servizio): D6. Raccomando di
salvare una riga ridotta (`id_risposta`, sessione, ora, ente, domanda, tipo
dell'errore, versioni), perché sono domande perse che altrimenti non si
vedono; il testo dell'errore no, come nel registro di oggi.

### 2.2 Tabella `segnali`, campo per campo

| Campo | Che cosa | Motivo |
|---|---|---|
| `id_segnale` | uuid4 dall'app | chiave |
| `id_risposta` | la risposta su cui è stato fatto il gesto | legame |
| `id_sessione` | come sopra | i gesti di una visita senza passare dalla risposta |
| `creato_il` | UTC | ordine |
| `tipo` | "ha_risposto_si", "ha_risposto_no", "errore", "scelto", "nessuno", "seleziona", "togli", "togli_tutti" | che cosa è successo |
| `categoria` | per "errore": la voce scelta (o vuoto) | raggruppare le segnalazioni |
| `nota` | per "errore": il testo libero, al più 1000 caratteri | il dettaglio dell'utente |
| `id_bando` | per "scelto", "seleziona", "togli": il bando | la selezione come segnale (voce del 30/11) |
| `senza_avviso` | per "seleziona" e "scelto": vero se il bando non ha frammenti di avviso nel motore; vuoto senza motore | lista di priorità per lo scarico |
| `ente` | codice dell'ente al momento del gesto | con la decisione 20 la selezione attraversa gli enti |

Un "Sì, ha risposto" non è un'etichetta di correttezza (voce del 28/11,
"imparare dall'uso"): la tabella lo chiama `ha_risposto_si`, non "giusta".

"Seleziona" e "Togli" si salvano anche quando non sono legati a una
risposta precisa (il "Togli" della barra laterale): allora `id_risposta` è
l'ultima risposta a video, o vuoto se non ce n'è.

### 2.3 Che cosa rende una riga rileggibile e rigiocabile tra un mese

Tra un mese l'archivio dei frammenti sarà forse ricaricato (passo 24, tappa
6b), SQLite rigenerato, il codice cambiato. Tre usi, tre requisiti:

1. **Rileggere** (che cosa ha visto l'utente): domanda, risposta, bandi
   citati, colore e righe della verifica, frammenti con il testo. Tutto
   nella riga, senza archivio né codice.
2. **Riverificare** con il verificatore di oggi (per esempio dopo una
   correzione dei falsi rossi, righe 36-41 dell'indice): servono risposta,
   domanda, frammenti con testo e metadati (`stato_bando`, `riferimento_atto`,
   `titolo`, che `fonti_di` legge) ed `esiti_dati` completi. Per questo i
   frammenti si salvano con il testo e non solo con gli identificativi:
   gli `id_chroma` cambiano a ogni ricaricamento e `(fonte, chunk_num)`
   cambia con il taglio a livelli. L'impronta del testo dice, a parità di
   chiave, se il frammento di oggi è ancora quello.
3. **Rigiocare la richiesta** (stessa domanda, stesso contesto, modello o
   istruzioni nuovi): servono `profilo`, `contesto` e `dati` esattamente
   come mandati, più il testo delle istruzioni. Le istruzioni non si
   salvano a ogni riga: si recuperano dal commit con `git show
   <commit>:src/chains/rag.py`, e l'impronta conferma che sono quelle. Per
   questo **il commit deve essere su GitHub**: il ramo di prova va spinto
   prima dell'accensione (sezione 9, rischio R6).
4. **Rifare la domanda da capo** con il codice di oggi (confronto prima e
   dopo): bastano domanda, ente, `bandi_scelti`, `proposti` e la data di
   riferimento; il risultato sarà diverso, ed è lo scopo.

Il commit del codice: l'app lo legge dalla variabile d'ambiente
`COMMIT_APP`, scritta nell'immagine Docker al momento della costruzione
(lo strato sottile è già etichettato con il commit, `docs/piano-docker.md`,
16.7); senza la variabile, da `git rev-parse HEAD` se la cartella `.git`
c'è; altrimenti vuoto. Non è stabilito se su Streamlit Cloud la cartella
`.git` ci sia (sezione 9).

**Corretto dopo l'approvazione** (decisione 4 del 10/12/2026: il passo non
aspetta il server). L'accensione è su Streamlit, dove non c'è un'immagine
Docker: il commit si legge dai file della cartella `.git` (`HEAD` e il
riferimento del ramo, anche in `packed-refs`), in Python e senza lanciare
`git`; `COMMIT_APP`, se c'è, vale prima. Senza nessuno dei due il campo
resta vuoto e la riga si salva lo stesso (decisione 9).

Le impronte dell'archivio e di SQLite si calcolano **una volta all'avvio**
(con la catena in cache), non a ogni domanda: per i frammenti lo sha256
delle coppie (id, impronta del testo) in ordine di id; per SQLite lo sha256
del file. Limite dichiarato: un SQLite rigenerato dagli stessi CSV può avere
un'impronta diversa; dice "è cambiato o no", non "che cosa".

### 2.4 Bandi selezionati senza avviso: la lista di priorità per lo scarico

Due fonti nella stessa tabella: `segnali` con `tipo` in ("seleziona",
"scelto") e `senza_avviso` vero; `domande.scelti_senza_avviso`. La vista
`bandi_senza_avviso_richiesti` (sezione 6) conta per bando le sessioni
distinte che lo hanno selezionato o scelto, in ordine decrescente: è la
lista di priorità. Si conta per sessione, non per clic, perché una persona
che seleziona e toglie tre volte non vale tre.

Senza motore (la demo, o un motore che non parte) `senza_avviso` resta
vuoto, non falso: un dato non verificato resta vuoto (CLAUDE.md,
"Principi").

---

## 3. Dove si salva

### 3.1 Le due strade

| | **A. Tabelle nuove su Postgres (Supabase)** | **B. File sul server** (JSONL in un volume del contenitore) |
|---|---|---|
| Dove gira l'app di prova | vale su Streamlit Cloud (oggi) e sul server Docker (giro 3 del piano Docker, non ancora fatto) | vale **solo** sul server: su Streamlit Cloud il disco si perde a ogni riavvio |
| Permessi | utente nuovo con il solo permesso di aggiunta | utente del contenitore che scrive in una cartella montata |
| Copie di sicurezza | quelle di Supabase (politica del piano gratuito non verificata, sezione 9) | da organizzare a mano (copia periodica fuori dal server) |
| Lettura | editor SQL di Supabase, vista, script di esportazione | SSH sul server e copia del file |
| Cancellazione di una riga | `DELETE` dall'editor SQL | riscrivere il file a mano, con l'app ferma o un blocco |
| Più processi o fili | gestito dal database | serve un blocco: Streamlit esegue le sessioni in fili diversi |
| Vicinanza ai registri con gli IP | separati: gli IP stanno solo nei registri del proxy sul server | stesso server dei registri del proxy, che hanno gli IP |
| Rete in più per domanda | un inserimento (decine o centinaia di millisecondi, non misurato) | nessuna |
| Pausa del servizio | Supabase si mette in pausa dopo una settimana senza attività (`docs/coda.md`, "Sezione riservata") | nessuna |
| Coerenza con le decisioni | roadmap, "Decisioni prese": "ricerche e documenti degli utenti stanno su Supabase"; indice, riga 13 | nessuna decisione la cita |

**Raccomandazione: A.** Vale ovunque giri l'app di prova, oggi e dopo il
trasloco; è già nelle decisioni; la cancellazione è un'istruzione; i dati
non stanno sulla stessa macchina dei registri con gli IP. Il costo è un
segreto in più e un'operazione di rete in più per domanda.

### 3.2 Postgres: lo schema

- **Schema a sé, `registro`**, non `public`. Motivo: su Supabase le
  tabelle di `public` sono esposte dall'interfaccia REST del progetto alla
  chiave pubblica; uno schema non elencato tra quelli esposti non lo è.
  Le tabelle `chunk` e `chunk_motore` non si toccano e il nuovo utente non
  le vede.
- **Due tabelle**, `registro.domande` e `registro.segnali`, con i campi
  della sezione 2. JSON come `jsonb`; testi come `text`; ora come
  `timestamptz`. Nessuna chiave esterna da `segnali` a `domande`: se la
  riga della domanda non si è scritta, il segnale si scrive lo stesso
  (meglio un segnale orfano che un segnale perso); la cancellazione va per
  `id_risposta` su tutte e due.
- **Protezione per righe accesa** su tutte e due (indice, riga 13;
  decisione del 03/12/2026), con una sola regola: `FOR INSERT TO
  <utente> WITH CHECK (true)`. Nessuna regola di lettura: l'utente
  dell'app non può rileggere nemmeno le righe che scrive.
- **Utente nuovo**, con: `USAGE` sullo schema `registro`, `INSERT` sulle
  due tabelle, niente altro. Niente `SELECT`, `UPDATE`, `DELETE`, niente
  permessi su `public`. Il nome dell'utente e la password non entrano nel
  repository (come per `chunk_motore`, `docs/piano-fermata-5.md`,
  sezione 0, punto 11): nel repository le istruzioni con un segnaposto.
- **Un secondo utente, di sola lettura** su `registro` (vista compresa),
  per lo script di esportazione dal PC (sezione 6). Non va mai nell'app.
- Le istruzioni (`CREATE SCHEMA`, `CREATE TABLE`, `ALTER TABLE ... ENABLE
  ROW LEVEL SECURITY`, `CREATE ROLE`, `GRANT`, `CREATE POLICY`, la vista)
  le esegue chi mantiene il progetto dall'editor SQL di Supabase, nel
  giro 2, come per la protezione di `chunk_motore` il 04/12/2026.

### 3.3 Che cosa cambia rispetto a oggi, in cui l'app legge soltanto

- L'app ha un **secondo indirizzo**, `DATABASE_URL_DOMANDE`, con l'utente
  di sola aggiunta; `DATABASE_URL` resta quello di oggi e resta in sola
  lettura. Il salvataggio non passa mai da `connetti_postgres` né
  dall'utente proprietario. La funzione che apre la connessione nuova
  segue le regole di `connetti_postgres`: l'indirizzo non si stampa, un
  errore diventa il solo tipo dell'errore.
- Nel peggiore dei casi, con il codice dell'app compromesso, quell'utente
  può solo **aggiungere righe** a `registro`: non leggere le domande degli
  altri, non cancellare, non toccare l'archivio. Il rischio rimasto è il
  riempimento (righe inutili); lo limitano il tetto della nota, il passo
  21 (limite di domande) e la password sul proxy sul server (decisione 4
  del piano Docker).
- Resta com'è, ed è un rischio già noto, che l'indirizzo di lettura usi
  l'utente proprietario: `docs/piano-docker.md`, sezione 2, raccomanda già
  un utente di sola lettura su `chunk_motore`. Non entra in questo passo:
  va in coda (sezione 10, "Soluzione migliore").
- **Il segreto** `DATABASE_URL_DOMANDE` sta dove sta già `DATABASE_URL`:
  nei secrets dell'app di prova su Streamlit Cloud o nel file di ambiente
  sul server, mai nel repository, mai in `.env` committato.

### 3.4 Se il salvataggio fallisce

Regola: **la risposta arriva lo stesso, e prima del salvataggio.**

- La riga di `domande` si scrive **dopo** che `mostra_esito` ha disegnato
  la risposta, nello stesso giro della pagina; Streamlit manda al browser
  gli elementi man mano, quindi l'utente legge mentre si scrive.
- Connessione con `connect_timeout=3` (D8) e un tempo massimo sulla
  scrittura (`statement_timeout`, 3 s). Il caso peggiore aggiunge circa 3 s
  alla fine del giro, a risposta già visibile.
- Ogni errore della scrittura (non solo quelli di `ERRORI_SERVIZIO`:
  qualunque eccezione di psycopg o di conversione in JSON) si intercetta
  lì; nel registro dell'app il tipo e l'ora, non la domanda né il testo
  dell'errore, come per `ERRORI_SERVIZIO`. Questo è un nuovo `except`
  largo (`BLE001`): si scrive con il `noqa` e il motivo, come in
  `prova_insieme.py`, e il conto di ruff non sale (sezione 7, C1).
- Per la riga della domanda l'utente non vede niente: la risposta è quel
  che ha chiesto. Per un giudizio o una segnalazione vede la riga di
  errore (sezione 1, c), perché ha fatto un gesto e aspetta un riscontro.
- Senza `DATABASE_URL_DOMANDE`, con l'interruttore acceso: all'avvio una
  riga di avvertimento nel registro dell'app; i tasti e la riga di avviso
  si mostrano lo stesso, le scritture falliscono come sopra. Così un
  segreto dimenticato si vede nel registro e non rompe la pagina.
- Nessun nuovo tentativo e nessuna coda in memoria: una riga persa è
  persa. Una coda locale porterebbe dati degli utenti sul disco del
  contenitore, che è proprio la strada B scartata.

---

## 4. Dati: conservazione, accesso, cancellazione

**Proposta**, da approvare e in parte da far verificare (vedi in fondo):

- **Conservazione: 12 mesi** dalla data della riga, poi cancellazione
  (D9). Motivo: copre il periodo di prova con il consulente pilota
  (gennaio-febbraio 2027) e la costruzione dell'insieme di domande nuovo
  (passo 25); oltre, lo storico di un prototipo non serve. La cancellazione
  è un'istruzione da lanciare a mano ogni mese (`DELETE ... WHERE
  creato_il < now() - interval '12 months'`), scritta nel piano dei giri;
  nessun processo automatico in questo passo.
- **Chi legge**: solo chi mantiene il progetto, dall'editor SQL di
  Supabase o con lo script di esportazione e l'utente di sola lettura.
  Claude Code **non legge le domande salvate senza un via esplicito**, per
  la stessa ragione delle regole sui lotti: queste domande sono il
  materiale dell'insieme di controllo del passo 5 e del passo 25
  (`docs/coda.md`, voce del 19/11: "ogni segnalazione è un caso per
  l'insieme di controllo"), e leggerle per tarare le contaminerebbe (D10).
  Il consulente pilota non riceve un accesso con questo passo.
- **Come si cancella una riga** (per esempio una domanda con un nome):
  dall'editor SQL, `DELETE FROM registro.domande WHERE id_risposta = ...`
  e lo stesso su `registro.segnali`. Per trovarla, una ricerca nel testo
  (`domanda ILIKE '%...%'`). Va cancellata anche ogni copia esportata in
  `..\dati-grezzi\domande\`: lo script di esportazione scrive un file per
  esportazione con la data, così si sa quali rifare. Una richiesta di
  cancellazione da parte di chi ha scritto la domanda non ha una strada
  per riconoscere la riga (non sappiamo chi è): l'unica chiave è il testo.
- **Mai nel repository**: niente righe, niente esportazioni, niente
  estratti nei documenti (anche nei piani e nella coda si citano conteggi e
  identificativi, mai testi di domande), niente nomi degli utenti del
  database. Le esportazioni solo sotto `..\dati-grezzi\`; lo script rifiuta
  un percorso dentro il repository (T13).
- **Registri del proxy**: sul server il proxy scrive gli IP dei visitatori
  (`docs/piano-docker.md`, sezione 6). Con l'ora della riga e l'ora del
  registro si può risalire dalla domanda all'IP finché il registro esiste.
  Proposta: registri del proxy tenuti al più 7 giorni (D11).

**Che cosa richiede un parere che non posso dare.** La domanda è testo
libero: anche con l'avviso, una parte delle righe conterrà dati personali
(nomi, ditte individuali, a volte dati sulla salute o sulla situazione
economica di chi chiede un contributo). Quindi, con ogni probabilità, il
registro è un trattamento di dati personali ai sensi del GDPR anche senza
IP. Non posso stabilire, e serve un parere (consulente privacy, o il
referente dell'ente se l'app viene usata per conto dell'Unione):

1. chi è il titolare del trattamento (chi mantiene il progetto come
   persona, l'Unione, altri) e se serve un responsabile esterno per
   Supabase e Anthropic;
2. la base giuridica (consenso, legittimo interesse) e se la riga di
   avviso basta o serve un'informativa completa con un collegamento (la
   riga proposta è un avviso, non un'informativa);
3. se l'identificativo di sessione casuale e l'ora rendono le righe dati
   pseudonimi invece che anonimi (per me sì, finché esistono i registri
   del proxy);
4. la regione del progetto Supabase (dentro o fuori dall'Unione europea)
   e le conseguenze di un trasferimento;
5. i tempi di conservazione (12 mesi è una proposta, non un dato) e che
   cosa vale per le copie di sicurezza di Supabase, dove una riga
   cancellata può restare;
6. se la stessa domanda mandata ad Anthropic, cosa che succede già oggi,
   vada dichiarata nell'avviso.

Fino al parere raccomando che l'app di prova con il salvataggio acceso
resti con la password sul proxy e sia data solo al consulente pilota.

---

## 5. Confini

- **`ISTRUZIONI` e `ISTRUZIONI_ROUTER` non cambiano** (impronta
  `03472bc0`).
- **La richiesta al modello resta identica (M1)**: il passo non tocca
  `prepara` né il prompt. L'unico punto della catena che può cambiare è
  dopo la risposta (D7: i token d'uso in `con_testo_della_risposta`, solo
  a interruttore acceso). M1 si rifà comunque (sezione 7, C2).
- **Un interruttore nuovo, `SALVA_DOMANDE = False`** in `src/config.py`,
  spento su `main`. Ha effetto solo con `SELEZIONE_BANDI` acceso (sezione
  0, punto 1); acceso da solo non fa niente, e lo scrive nel registro
  all'avvio. Si accende solo sul ramo `prova-fermata-5`, con un commit del
  ramo, come gli altri; il test `test_interruttori_del_ramo_spenti_su_main`
  va esteso al nuovo interruttore: è una modifica a un test esistente, e
  ci si ferma a chiedere prima (CLAUDE.md), nel giro 1.
- **A interruttore spento la pagina è identica a oggi**: stessi elementi,
  stesso ordine, nessuna connessione nuova, nessun identificativo di
  sessione creato, nessuna chiamata al registro. I test di pagina esistenti
  restano verdi senza modifiche (T1).
- **La demo non cambia**: su `main` l'interruttore è spento, e la demo non
  ha `SELEZIONE_BANDI`. Accendere il salvataggio sulla demo è una
  decisione a parte, dopo il parere della sezione 4.
- Nessun lettore (regola a del 03/12/2026): chiusura meccanica.

---

## 6. Come si leggono i dati salvati

Senza cruscotto. Tre strumenti:

1. **Vista `registro.vista_domande`**, per l'editor SQL di Supabase: una
   riga per risposta con ora locale (Europe/Rome), ente, provenienza,
   domanda, prime 300 lettere della risposta, colore della verifica,
   numero di dati non trovati, ultimo giudizio "ha risposto", numero di
   segnalazioni e la loro categoria, bandi scelti. Serve a scorrere.
2. **Vista `registro.bandi_senza_avviso_richiesti`**: id del bando, sessioni
   distinte che lo hanno selezionato o scelto senza avviso, prima e ultima
   volta (sezione 2.4).
3. **Script `scripts/diagnostica/esporta_domande.py`** (nel repository solo
   il codice; nessun dato): con l'utente di sola lettura
   (`DATABASE_URL_LETTURA_DOMANDE`, solo sul PC) scrive un file JSONL per
   esportazione sotto `..\dati-grezzi\domande\<data>.jsonl`, una riga per
   risposta con i suoi segnali. Rifiuta un percorso dentro il repository e
   non stampa testi, solo conteggi. Opzioni: `--dal`, `--al`, `--ente`.
   Un'opzione `--riverifica` rilancia il verificatore di oggi sulle righe
   esportate e scrive accanto il livello nuovo, con le funzioni di
   conversione che il passo sposta in `src/` (sezione 7, F2); è la prova
   pratica che le righe sono rigiocabili. Lo lancia chi mantiene il
   progetto.

Per lavorarci: il file JSONL si legge con gli stessi strumenti delle
risposte dell'insieme di prova (stessa forma di `esiti_dati` e
`documenti`).

**Corretto dopo l'approvazione** (giro 2, 10/12/2026, decisione di chi
mantiene il progetto): la variabile dell'utente di sola lettura si chiama
`DATABASE_URL_LETTURA`, non `DATABASE_URL_LETTURA_DOMANDE`; il file va
sotto `..\dati-grezzi\registro\`, non `..\dati-grezzi\domande\`, e si
chiama `domande_<data>_<ora>.jsonl` (un file esistente non si
sovrascrive). In più: `--provenienza` (per provare sulle sole righe finte,
D10); i segnali senza una risposta esportata escono come righe a sé, tranne
con `--provenienza`. `--riverifica` resta al giro 3.

---

## 7. File, test, mutazioni, misure di chiusura

### 7.1 File (da approvare nel giro 1, uno per uno)

| File | Nuovo o esistente | Perché |
|---|---|---|
| `src/registro_domande.py` | nuovo | costruzione della riga (elenco chiuso dei campi), conversione in JSON, interfaccia `Registro` con `salva_domanda` e `salva_segnale`; `RegistroPostgres` (connessione propria, solo `INSERT`), `RegistroNullo` (interruttore spento o segreto mancante) |
| `src/serializza.py` (nome da decidere) | nuovo | `esiti_dati_in_json`, `esiti_dati_da_json`, `documenti_in_json`, `documenti_da_json` **spostate** da `scripts/diagnostica/prova_insieme.py` senza cambiarle, perché l'app non importa dagli script (F2) |
| `scripts/diagnostica/prova_insieme.py` | esistente | importa le quattro funzioni dal posto nuovo; nessun'altra modifica. Prima, ricerca in tutto il progetto di chi le importa |
| `src/config.py` | esistente | l'interruttore `SALVA_DOMANDE = False` e la lunghezza massima della nota (in questo giro **non** si tocca) |
| `app/app.py` | esistente | riga di avviso; identificativo di sessione; tasti e modulo sotto la risposta; salvataggio dopo `mostra_esito` in `pagina_con_selezione`; segnali nei richiami esistenti dei tasti della selezione; `mostra_verifica` divisa in una funzione pura che dà esiti e livello (righe spostate senza cambiarle, come `mostra_esito` nel giro 2 della tappa 7) e nel disegno, così si salva lo stesso colore che si vede |
| `src/chains/rag.py` | esistente, **solo con D7 = sì** | i token d'uso in `con_testo_della_risposta`, solo a interruttore acceso; prima del modello niente cambia |
| `scripts/diagnostica/esporta_domande.py` | nuovo | sezione 6 |
| `scripts/diagnostica/stato_registro.py` | nuovo | `--stato` in sola lettura: lo schema esiste, la protezione è accesa, l'utente dell'app ha solo `INSERT` (sezione 7.3, C5) |
| `docs/registro-domande.sql` | nuovo | le istruzioni della sezione 3.2 con i segnaposto, da eseguire a mano; nessun nome di utente, nessuna password |
| `tests/test_registro_domande.py`, `tests/test_pagina_passo_20.py` | nuovi | sezione 7.2 |
| `tests/test_fermata_5.py` | esistente | **da chiedere prima**: aggiungere `SALVA_DOMANDE` all'elenco degli interruttori del ramo |
| `docs/piano-passo-20.md`, `docs/coda.md`, `docs/modifiche-in-attesa.md`, `docs/roadmap.md` | esistenti | esiti dei giri, voci nuove in coda, stato |

**Corretto dopo l'approvazione** (giro 2, 10/12/2026): niente
`scripts/diagnostica/stato_registro.py` nel repository. Il controllo dei
permessi (C5) è uno script fuori dal repository,
`..\dati-grezzi\prova\passo-20\controllo_permessi_giro_2.py`, che usa solo
i due utenti nuovi; annotato in `docs/coda.md`, "Passo 20, giro 2
(10/12/2026)", voce 1. Nuovo nel giro 2: `tests/test_esporta_domande.py`.

### 7.2 Test

Tutti con il registro finto in memoria (`RegistroInMemoria`) o con una
connessione finta, mai con Postgres; SQLite di `tests/conftest.py`; la
catena finta dei test di pagina esistenti (AppTest).

| # | Che cosa prova |
|---|---|
| T1 | interruttore spento: nessuna riga di avviso, nessun tasto, nessuna chiamata al registro, nessun identificativo di sessione in `session_state`; gli elementi della pagina sono quelli di oggi |
| T2 | `SALVA_DOMANDE` acceso e `SELEZIONE_BANDI` spento: come T1 |
| T3 | acceso: la riga di avviso sta tra la casella e "Chiedi", con il testo esatto |
| T4 | dopo "Chiedi": una riga in `domande` con tutti e soli i campi della sezione 2.1; `id_sessione` uguale per due domande della stessa sessione, diverso in una sessione nuova |
| T5 | clic su "Sì", "No", invio di una segnalazione: una riga in `segnali` ciascuno; `invoke` della catena chiamato una volta sola in tutto; la risposta è ancora a video dopo il clic |
| T6 | il registro solleva un errore (psycopg e un errore qualunque): la risposta è a video, nessuna eccezione, riga nel registro dell'app senza la domanda; per un giudizio, la riga di errore e i tasti restano |
| T7 | riesecuzioni (clic su "Seleziona", "Togli", cambio di ente): la riga della domanda non si riscrive |
| T8 | il livello e gli esiti salvati sono quelli del pannello, anche con un intervallo rosso (le date nascoste) |
| T9 | andata e ritorno: dalla riga salvata, `esiti_dati_da_json` e `documenti_da_json` ridanno al verificatore lo stesso livello |
| T10 | elenco chiuso delle chiavi della riga e del segnale: una chiave in più o in meno fa fallire |
| T11 | "Seleziona" e scelta dal riquadro di un bando senza avvisi nel motore: `senza_avviso` vero; senza motore: vuoto |
| T12 | `RegistroPostgres` con una connessione finta: solo istruzioni `INSERT` nello schema `registro`, parametri al posto dei valori, nessun `RETURNING`, nessuna `SELECT` |
| T13 | lo script di esportazione rifiuta un percorso dentro il repository |
| T14 | la nota oltre 1000 caratteri non passa (il modulo la tronca o la rifiuta, da decidere nel giro 1) |
| T15 | la riga ridotta per una domanda finita in errore del servizio (solo con D6 = sì) |

Ogni test nuovo si verifica rosso senza la modifica che protegge
(CLAUDE.md).

### 7.3 Mutazioni e misure di chiusura, con la decisione scritta prima

Mutazioni previste (ciascuna deve far fallire almeno un test): togliere il
blocco che intercetta l'errore della scrittura (T6); salvare a ogni
riesecuzione (T7); far chiamare la catena da un tasto (T5); salvare a
interruttore spento (T1); ignorare `SELEZIONE_BANDI` (T2); rigenerare
l'identificativo di sessione a ogni giro (T4); togliere un campo o
aggiungerne uno (T10); calcolare il livello senza togliere le date degli
intervalli rossi (T8); `senza_avviso` falso invece che vuoto senza motore
(T11); un `RETURNING` nell'inserimento (T12); esportazione dentro il
repository accettata (T13); riga di avviso sotto "Chiedi" invece che sopra
(T3).

| # | Misura | Passa se | Se non passa |
|---|---|---|---|
| C1 | pytest e ruff su `main` | tutti i test passano, gli `xfail` restano tali; ruff 11, nessuna segnalazione nuova | si corregge nel giro; se non si chiude entro il tetto, ci si ferma |
| C2 | M1: la richiesta al modello con l'interruttore acceso e spento, sulle stesse domande della tappa 7 | identica, 334 su 334 | ci si ferma: il passo ha toccato la catena prima del modello; si toglie la modifica e si cerca il punto |
| C3 | mutazioni | tutte rosse | una mutazione verde: si aggiunge il test che manca o si scrive perché è equivalente; senza una delle due, il giro non si chiude |
| C4 | sull'app di prova, tre domande scritte apposta da chi mantiene il progetto (non dell'insieme di prova), più "Sì", "No", una segnalazione, un "Seleziona" e un "Togli" | sette righe attese tra le due tabelle, ogni campo pieno dove deve, **lette per intero** dall'editor SQL (CLAUDE.md: righe vere, non il conteggio) | campo vuoto o sbagliato: correzione nel giro di margine; righe mancanti: ci si ferma e si guarda il registro dell'app |
| C5 | permessi, con `stato_registro.py --stato` e una prova a mano con l'utente dell'app: `SELECT`, `UPDATE`, `DELETE` su `registro` e `SELECT` su `chunk` e `chunk_motore` | tutte rifiutate; `INSERT` su `registro` riuscito; protezione per righe accesa | anche una sola concessa: l'interruttore **non** si accende sul ramo finché i permessi non sono corretti |
| C6 | guasto: l'app di prova (o l'app in locale con un indirizzo finto) con `DATABASE_URL_DOMANDE` sbagliato | la risposta arriva; il tempo in più è al più il tempo massimo di connessione; nessuna riga d'errore per la domanda | la risposta non arriva o la pagina si rompe: si spegne l'interruttore sul ramo e si corregge |
| C7 | tempo aggiunto dal salvataggio, sulle tre domande di C4 (differenza tra la fine del disegno e la fine del giro, nel registro dell'app) | sotto 1 s per domanda | sopra: la scrittura passa in un filo separato, in un giro in più (dentro il tetto, se c'è posto; altrimenti decide chi mantiene il progetto) |
| C8 | riverifica: `esporta_domande.py --riverifica` sulle righe di C4 | stesso livello salvato | livello diverso: la riga non è rigiocabile; si cerca il campo che manca prima di chiudere |

---

## 8. Giri previsti e tetto

**Tetto proposto: 4 giri** (3 previsti più 1 di margine), come la tappa 7
e il piano Docker.

| Giro | Che cosa | Modalità | Scrive su Postgres |
|---|---|---|---|
| 0 | questo piano | Auto | no |
| 1 | codice spento su `main`: file della sezione 7.1, test, mutazioni, C1, C2, C3; prima, la domanda sul test esistente `test_fermata_5.py` | Auto | no |
| 2 | schema, tabelle, protezione, i due utenti e le viste, eseguiti **da chi mantiene il progetto** dall'editor SQL con `docs/registro-domande.sql`; poi `stato_registro.py --stato` (sola lettura) e C5; un solo inserimento di prova con l'utente dell'app, marcato come prova e cancellato a mano | **Manual**, parte solo con il via | sì |
| 3 | accensione sul ramo `prova-fermata-5` (commit del ramo con `SALVA_DOMANDE = True`, segreto sull'host dell'app di prova, ramo spinto su GitHub); C4, C6, C7, C8 | **Manual**, parte solo con il via | sì (l'app scrive) |
| 4 | margine: ritocchi dopo l'accensione, solo a interruttore acceso | Auto per il codice; Manual se serve riaccendere | solo se si riaccende |

Se il piano Docker arriva al giro 3 (server) prima del giro 3 di questo
passo, l'accensione si fa sul server e non su Streamlit Cloud: la
decisione è di chi mantiene il progetto (D12).

**Corretto dopo l'approvazione** (decisione 4 del 10/12/2026): il paragrafo
qui sopra non vale più. L'accensione del giro 3 si fa sull'app di prova
dove sta oggi, su Streamlit, ramo `prova-fermata-5`; il segreto
`DATABASE_URL_DOMANDE` va nei secrets di quell'app. Il passo non dipende
dal giro 3 del piano Docker. Lo script di esportazione e `stato_registro.py`
toccano Postgres: si scrivono nel giro 2, non nel giro 1.

**Corretto dopo l'approvazione** (giro 2, 10/12/2026): nel giro 2 non c'è
`stato_registro.py --stato` (sezione 7.1, nota del giro 2) e non c'è "un
solo inserimento di prova": le righe finte sono 18 (sezione 12, giro 2),
cancellate a mano da chi mantiene il progetto.

---

## 9. Che cosa può andare storto e che cosa non ho potuto stabilire

**Rischi.**

- **R1. Dati personali nelle domande** nonostante l'avviso. È il rischio
  principale e non ha una soluzione tecnica in questo passo (sezione 4).
  Una pulizia automatica dei nomi è un'idea per la coda, non per ora.
- **R2. La scrittura rallenta la pagina** su una rete lenta: mitigata dal
  tempo massimo e dalla scrittura dopo il disegno; misurata da C7.
- **R3. Il pooler di Supabase e un utente nuovo**: con il pooler l'utente
  si scrive in una forma propria (utente più identificativo del
  progetto); se il pooler non accetta utenti creati a mano, serve la
  connessione diretta, che su Supabase può essere solo IPv6
  (`docs/piano-docker.md`, 16.7). Non verificato senza rete.
- **R4. Supabase in pausa** dopo una settimana senza attività: la scrittura
  fallisce (la risposta arriva lo stesso) e le righe di quella prima
  domanda si perdono. Già noto per la lettura.
- **R5. Doppioni**: un doppio clic su "Sì" prima della riesecuzione può
  scrivere due segnali. Accettato: nella lettura vale l'ultimo.
- **R6. Commit non rigiocabile**: se il commit del ramo di prova non è
  su GitHub, `git show` non ritrova le istruzioni. Si spinge il ramo
  prima dell'accensione.
- **R7. Il colore salvato non è quello visto** se `mostra_verifica` e il
  salvataggio calcolano in modo diverso: per questo la funzione pura
  unica e T8.
- **R8. Volume**: una riga con frammenti, dati e richiesta pesa decine di
  kB (dieci frammenti da circa 1500 caratteri, più i DATI, più
  `contesto` che li ripete). Mille domande stanno in qualche decina di MB:
  dentro i 500 MB del piano gratuito, se il limite è quello (non
  verificato).
- **R9. Contaminazione delle misure**: se le domande salvate si leggono
  per tarare, non servono più come controllo (sezione 4, D10).
- **R10. Il segreto dimenticato**: l'interruttore acceso senza
  `DATABASE_URL_DOMANDE` non salva niente mentre la pagina dice che salva;
  si vede solo nel registro dell'app. C4 lo scopre.

**Non stabilito** (richiede rete, Postgres o un parere):

1. la regione del progetto Supabase e la politica delle copie di
   sicurezza del piano gratuito;
2. se il pooler accetta l'utente nuovo (R3);
3. il tempo di un inserimento da Streamlit Cloud e dal server;
4. se su Streamlit Cloud la cartella `.git` c'è (per il commit senza
   `COMMIT_APP`);
5. se lo schema `registro` risulta davvero non esposto dall'interfaccia
   REST del progetto (dipende dalle impostazioni del progetto);
6. il limite di spazio del piano gratuito oggi;
7. tutto il punto 4 sul GDPR.

---

## 10. Decisioni che servono

| # | Decisione | Raccomandazione |
|---|---|---|
| D1 | Il passo 20 vale solo con `SELEZIONE_BANDI` acceso | **Sì**: sul percorso spento la risposta sparisce al primo clic (sezione 0) |
| D2 | Dove si salva | **Postgres, schema `registro`**, due tabelle in sola aggiunta (sezione 3) |
| D3 | Le parole: "Ha risposto alla tua domanda?" Sì / No; "Segnala un errore" con sei categorie e nota facoltativa di 1000 caratteri | **Sì**, come in sezione 1 |
| D4 | Il testo della riga di avviso e la sua posizione (sotto la casella, sopra "Chiedi") | **Sì**, testo della sezione 1, a; da rivedere dopo il parere |
| D5 | Frammenti salvati con il testo, non solo con gli identificativi; più `contesto`, `dati`, `profilo` | **Sì**: senza testo la riga non si riverifica dopo un ricaricamento dell'archivio |
| D6 | Riga ridotta anche per le domande finite in errore del servizio | **Sì**: sono domande perse che altrimenti non si vedono |
| D7 | Token d'uso nell'esito (tocca `con_testo_della_risposta`, dopo il modello) | **Sì, a interruttore acceso**: serve al passo 21; M1 non cambia |
| D8 | Tempo massimo di connessione e di scrittura | **3 s ciascuno** |
| D9 | Conservazione | **12 mesi**, cancellazione mensile a mano; da confermare con il parere |
| D10 | Claude Code non legge le domande salvate senza un via esplicito | **Sì**, come per la metà di controllo |
| D11 | Registri del proxy sul server al più 7 giorni | **Sì** |
| D12 | Dove si accende: Streamlit Cloud o il server | **Dove sta l'app di prova quando arriva il giro 3**; nessuna dipendenza nel codice. (Decisione del 10/12/2026: su Streamlit, dove sta oggi) |
| D13 | Si registrano come segnali anche "Seleziona", "Togli", "Togli tutti", "Nessuno di questi" | **Sì**: sono i segnali forti della voce del 30/11 e danno la lista dei bandi senza avviso |
| D14 | Tetto | **4 giri** |
| D15 | Parere sulla sezione 4 prima di dare l'app con il salvataggio a chiunque oltre al consulente pilota | **Sì**; fino ad allora password sul proxy e solo il consulente pilota |

---

## 11. Soluzione forse migliore

**Scrittura attraverso una funzione del database invece che con
`INSERT`.** Nello schema `registro` una funzione
`registro.salva(tipo text, riga jsonb)` definita con i diritti del
proprietario (`SECURITY DEFINER`), che controlla l'elenco delle chiavi, le
lunghezze (domanda, risposta, nota) e i tipi, e scrive nella tabella
giusta. All'utente dell'app si concede solo `EXECUTE` su quella funzione:
niente `INSERT` diretto, nessuna colonna scritta a mano. Vantaggi: il
controllo dei campi (T10) vale anche nel database, non solo nel codice
dell'app, quindi un'app compromessa non può scrivere chiavi arbitrarie o
testi enormi; un campo nuovo si aggiunge in un posto solo. Svantaggi: una
funzione in SQL da mantenere e da provare a mano (CLAUDE.md: ogni query
eseguita almeno una volta), che `ruff` non controlla e i test in memoria
non coprono; un errore nella funzione si vede solo sul database vero.
Proposta: partire con `INSERT` (questo piano) e passare alla funzione se
C4 o l'uso mostrano righe di riempimento.

**Utente di sola lettura per l'archivio.** Il fatto della sezione 0, punto
2, vale indipendentemente da questo passo: l'app legge `chunk_motore` come
proprietaria, protetta dal solo `read_only` del codice. Un utente con il
solo `SELECT` su `chunk_motore` chiuderebbe il rischio. Non entra nel
passo (un compito alla volta): da mettere in `docs/coda.md` e
nell'indice, se chi mantiene il progetto è d'accordo. (10/12/2026) Messe
in coda tutte e due: `docs/coda.md`, "Passo 20, giro 1 (10/12/2026)";
indice, righe 100 e 101.

---

## 12. Stato dei giri

Tetto: 4 giri (D14). Usati: 3 (aggiornato dopo il giro 3, 10/12/2026;
prima diceva 2).

**Giro 1 (10/12/2026), chiuso.** Tutto spento su `main`
(`SALVA_DOMANDE = False`); vale solo con `SELEZIONE_BANDI` acceso (D1).
Nessuna chiamata al modello, nessuna rete, nessun Postgres.
- `src/config.py`: `SALVA_DOMANDE`, `NOTA_MASSIMA`.
- `src/serializza.py`: le quattro funzioni di conversione in JSON,
  spostate senza cambiarle da `scripts/diagnostica/prova_insieme.py`, che
  ora le importa da lì.
- `src/registro_domande.py`: campi chiusi (`CAMPI_DOMANDA`,
  `CAMPI_SEGNALE`), righe della domanda, dell'errore e del segnale,
  versioni (`commit_del_codice`, impronte), `RegistroPostgres` (solo
  `INSERT` nello schema `registro`, con `SET LOCAL statement_timeout`),
  `RegistroNullo`, `connetti_registro`, `salva_senza_fermare`.
- `src/chains/rag.py`: solo `con_testo_della_risposta`, la chiave "uso" a
  interruttore acceso; l'interruttore si legge con un'importazione dentro
  la funzione, per non toccare altro nel file (decisione 8).
- `app/app.py`, solo a salvataggio acceso: riga di avviso, identificativo
  di sessione, tasti e modulo sotto la risposta (`mostra_giudizio`),
  riga della domanda scritta dopo il disegno e una volta sola, riga
  ridotta sugli errori del servizio, segnali nei richiami di Seleziona,
  Togli, Togli tutti, scelta e Nessuno. `mostra_verifica` divisa:
  `esiti_del_pannello` (righe spostate senza cambiarle) e il disegno.
  `mostra_esito` ha il parametro facoltativo `giudizio_della_risposta`.
- `docs/registro-domande.sql`: le istruzioni del giro 2, solo segnaposti.
  Non ancora eseguite: si eseguono nel giro 2.
- Test: 39 nuovi (23 in `tests/test_registro_domande.py`, 16 in
  `tests/test_pagina_passo_20.py`); in `tests/test_fermata_5.py` la sola
  riga `"SALVA_DOMANDE": False` (decisione 11). Nessun altro test
  esistente ha cambiato esito; T11 verde senza modifiche.
- Mutazioni: `..\dati-grezzi\prova\passo-20\mutazioni_giro_1.py`, 24 su
  24 rosse (uscita in `mutazioni_giro_1_uscita.txt`; la M21 era scritta
  sul ramo sbagliato della funzione ed era verde: corretta e rifatta, in
  `mutazioni_giro_1_uscita_m21.txt`).
- M1: 334 su 334 in sei esecuzioni (spento, acceso, acceso con
  `SALVA_DOMANDE`, nelle due configurazioni), voci e richieste intere
  identiche a quelle del giro 1 della tappa 7
  (`..\dati-grezzi\prova\passo-20\m1\m1_passo_20_contro_giro_1.txt`).
- Peso di una riga di `domande`, su una riga finta con dati veri da una
  copia di SQLite: 63 kB (frammenti 21, richiesta 19, esiti della
  verifica 11, esiti dei dati 6); circa 1.600 righe in 100 MB. Con un
  blocco dei DATI grande (90 per cento delle richieste della M1 sotto 23
  kB, massimo 27), che nella riga compare circa tre volte, una riga arriva
  a circa 130 kB: circa 750 righe in 100 MB.

**Giro 2 (10/12/2026), chiuso.** Modalità Manual. Chi mantiene il
progetto ha eseguito `docs/registro-domande.sql` (sezioni 1-6)
dall'editor SQL di Supabase; i controlli della sezione 7 davano la
protezione accesa sulle due tabelle e il solo `INSERT` all'utente
dell'app. Spazio usato dal database prima del giro: 33 MB su 500. Claude
Code ha usato solo `DATABASE_URL_DOMANDE` (utente dell'app) e
`DATABASE_URL_LETTURA` (utente di sola lettura), mai `DATABASE_URL`;
nessuna modifica a schema, tabelle, utenti o permessi; nessuna chiamata
al modello. `SALVA_DOMANDE` resta spento.

- **C5, permessi: passa.** Script fuori dal repository,
  `..\dati-grezzi\prova\passo-20\controllo_permessi_giro_2.py`, uscita in
  `controllo_permessi_giro_2_uscita.txt` accanto. 40 tentativi, 40 come
  attesi. Ogni tentativo che doveva fallire in una transazione sua chiusa
  con ROLLBACK; come atteso conta solo l'errore di permesso
  (`InsufficientPrivilege`, 42501), non un fallimento per altro motivo.
  - Utente dell'app: `INSERT` di 1 domanda e 2 segnali riuscito,
    attraverso `RegistroPostgres`, `riga_della_domanda` e `segnale`;
    `SELECT`, `UPDATE`, `DELETE` su `domande` e `segnali`, `SELECT` sulle
    due viste, `CREATE TABLE registro.prova_x` rifiutati.
  - Utente di lettura: `SELECT` su `domande`, `segnali` e sulle due viste
    riuscito sulle righe finte (filtrate per provenienza, sessione e bando
    finti, D10); `INSERT` (con la riga intera, non con valori che
    fallirebbero per un vincolo), `UPDATE`, `DELETE` rifiutati.
  - Tutti e due: `SELECT`, `INSERT`, `UPDATE`, `DELETE` su `public.chunk`
    e `public.chunk_motore` rifiutati con errore di permesso, non con 0
    righe: i due utenti non hanno nessun permesso sulle tabelle di
    `public`. `CREATE TABLE public.prova_x` rifiutato (unico tentativo
    fuori da `registro` autorizzato, con ROLLBACK).
  - Righe nelle tabelle prima della prova: 0 domande, 0 segnali.
- **C7, tempo di un inserimento: passa dal PC** (sotto 1 s). Mediana su 5,
  connessione compresa, come la fa l'app: riga tipica (65 kB) 0,731 s, di
  cui connessione 0,340 s; riga pesante (132 kB) 0,739 s, di cui
  connessione 0,334 s. Con la connessione già aperta, riga tipica: 0,259
  s. Il peso della riga conta poco; circa metà del tempo è la
  connessione. Da Streamlit Cloud il tempo va rimisurato nel giro 3 (C7
  sulle tre domande di C4).
- **Pooler: accetta i due utenti.** Tutti e due gli indirizzi passano dal
  pooler di Supabase, in modalità sessione; le connessioni riescono. R3 e
  il punto 2 dei "Non stabilito" della sezione 9 sono chiusi.
- **Esportazione**: `scripts/diagnostica/esporta_domande.py` (sezione 6,
  con la correzione del giro 2), provato con `--provenienza
  prova-permessi`: 16 domande, 2 segnali, i segnali attaccati alla loro
  risposta, le righe lette per intero nei campi principali. Provati anche
  i filtri `--dal`, `--al`, `--ente` (16 righe) e un giorno senza righe (0).
  File in `..\dati-grezzi\registro\`.
- Test: 8 nuovi in `tests/test_esporta_domande.py` (T13 e la sola
  lettura di `DATABASE_URL_LETTURA`). Mutazioni:
  `..\dati-grezzi\prova\passo-20\mutazioni_giro_2.py`, 8 su 8 rosse
  (`mutazioni_giro_2_uscita.txt`).
- Righe finte scritte: 18 (16 in `domande`, 2 in `segnali`), provenienza
  `prova-permessi`, una sola sessione finta; identificativi in
  `..\dati-grezzi\prova\passo-20\controllo_permessi_giro_2_id.json`. Il
  comando di cancellazione,
  `..\dati-grezzi\prova\passo-20\cancella_righe_finte_giro_2.sql`, lo
  esegue chi mantiene il progetto dall'editor SQL.
- Per il giro 3: segreto `DATABASE_URL_DOMANDE` nei secrets dell'app di
  prova; `SALVA_DOMANDE = True` sul ramo `prova-fermata-5` con commit e
  ramo spinto (R6); C4, C6, C7 da Streamlit Cloud, C8 con `--riverifica`.

**Giro 3 (10/12/2026), chiuso.** Modalità Manual. L'accensione l'ha fatta
chi mantiene il progetto; Claude Code ha solo scritto questi documenti,
senza rete, senza Postgres e senza leggere le domande salvate (D10).

- **Accensione.** Segreto `DATABASE_URL_DOMANDE` aggiunto nei secrets
  dell'app di prova su Streamlit. Quarta unione di `main` nel ramo
  `prova-fermata-5` (`008c1f9`), poi `SALVA_DOMANDE = True` sul ramo
  (`333df23`), ramo spinto su GitHub (R6) e app riavviata.
- **Righe finte del giro 2 cancellate prima dell'accensione** da chi
  mantiene il progetto: 0 righe in `domande` e 0 in `segnali` dopo la
  cancellazione.
- **C4, prove a mano nella pagina: passa.** Riga di avviso presente. Tre
  domande scritte da chi mantiene il progetto (non dell'insieme di
  prova); "Sì" sulla prima; "No" con una categoria sulla seconda; "Segnala
  un errore" con una categoria sulla terza. La risposta resta a video
  dopo ogni clic. Controllo fatto da chi mantiene il progetto dall'editor
  SQL di Supabase: 3 righe in `registro.domande`, senza doppioni, con ora
  ed ente giusti; 4 righe in `registro.segnali`: `ha_risposto_si`,
  `ha_risposto_no` e due `errore`, con categoria `poco_chiara` e
  `dato_sbagliato`; note vuote, perché non scritte. Sette righe tra le due
  tabelle, come atteso da C4. I segnali di "Seleziona" e "Togli" non sono
  tra le prove a mano descritte: per quelli valgono i test del giro 1.
- **C7 dal cloud: non misurata, dichiarata come limite.** Il tempo di
  scrittura visto da Streamlit non è stato misurato; resta la misura dal
  PC del giro 2 (0,73 s con connessione nuova). Motivo per cui non blocca
  il giro: la riga della domanda si scrive dopo che la risposta è a video
  (sezione 3.4), quindi il tempo di scrittura non ritarda la risposta.
  La connessione tenuta aperta per sessione è in coda, solo se il tempo
  dal cloud risulterà un problema (`docs/coda.md`, "Passo 20, giro 3
  (10/12/2026)", voce 2).
- **C6 sull'app vera (indirizzo sbagliato): non fatta, dichiarata come
  limite.** Stesso motivo: la scrittura avviene a risposta già visibile;
  il caso dell'errore di connessione e di scrittura è coperto dai test
  del giro 1 (T6, `test_t6_salvataggio_fallito_la_risposta_arriva` in
  `tests/test_pagina_passo_20.py`; T12 in `tests/test_registro_domande.py`).
- **C8, riverifica di una riga salvata: rimandata.** Si fa quando serve
  e solo con il via di chi mantiene il progetto, perché legge le domande
  salvate (D10).
- **Decisioni 12 e 13** (sezione "Decisioni del 10/12/2026"): dopo un Sì
  resta "Segnala un errore"; dopo "Segnala un errore" restano Sì e No.
  Tutte e due volute.
- **Spazio del database**: 33 MB su 500 prima dell'accensione; una riga
  di `domande` pesa circa 63 kB (giro 1). Da ricontrollare ogni mese
  insieme alla cancellazione della conservazione (D9): `docs/coda.md`,
  "Passo 20, giro 3 (10/12/2026)", voce 1.
- Su `main` nessuna modifica: `SALVA_DOMANDE` resta spento. Stato di
  `main` al giro: pytest 2398 passed, 3 deselected, 2 xfailed; ruff 11.
- Resta il giro 4, di margine: ritocchi solo a interruttore acceso.
