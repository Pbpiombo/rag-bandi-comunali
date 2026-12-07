# Piano della fermata 5: avvisi online su un'app di prova (03/12/2026)

Scritto da Claude Code il 03/12/2026, giro 5.0, dopo la decisione di chi
mantiene il progetto delle 14:44 (`docs/roadmap.md`, "Decisioni prese").
Sola lettura: nessuna chiamata al modello, nessuna rete, nessuna
connessione a Postgres, nessuna scrittura su Chroma, nessuna modifica a
`src/`, `app/`, `tests/`, `scripts/` e ai prompt.

**Stato: chiusa il 07/12/2026 con un limite dichiarato** (decisione di
chi mantiene il progetto del 07/12/2026). Misure 1, 3 e 4 passate.
Misura 2 **chiusa con un limite, non completa**: ordini identici dal PC
su tutte le 147 domande del controllo e nell'ambiente di Streamlit su 98
delle 147 (le 49 a mano e le prime 49 del file da 98), zero differenze;
le ultime 49 del file da 98 non sono state misurate nell'ambiente di
Streamlit, per un limite della sezione di diagnosi (sezione 6, punto
15). Nessun altro tentativo sulle impronte. Il tetto di quattro giri era
raggiunto con il 5.3: questa chiusura è una riga nei documenti, non un
giro nuovo. Esiti nelle sezioni 0.3 e 0.4; esito finale della misura 2
nella sezione 5. La regola di chiusura è quella scritta il 03/12/2026 in
`docs/piano-19e.md`, correzione a, punto 7.

(Testo di testa fino al 06/12/2026, conservato: "**Stato al 06/12/2026:
piano approvato e misurato; fermata non ancora chiusa.** Giri 5.0, 5.1
(commit `78f8737`), 5.2 e 5.3 fatti: il 5.3 è il quarto giro, pari al
tetto. Misure 1, 3 e 4 passate; misura 2 passata dal PC sulle 98 e sulle
49 e nell'ambiente di Streamlit sulle 49; **non completata** su
Streamlit sulle 98 (il risultato non è comparso, limite della sezione di
diagnosi, non del motore). Decisione: il file da 98 si divide in due da
49, con il confronto riga per riga contro il PC; la fermata resta aperta
fino a quel confronto. Il tetto di quattro giri è raggiunto: la chiusura
sarà una riga nei documenti. Esiti nelle sezioni 0.3 e 0.4. La regola di
chiusura è quella scritta il 03/12/2026 in `docs/piano-19e.md`,
correzione a, punto 7: qui non si cambia, si dice solo come si misura.
Le precisazioni dei riquadri "Da approvare" sono state approvate da chi
mantiene il progetto (sezione 5).")

(Testo di testa fino al 05/12/2026, conservato: "**Stato: PIANO, da
approvare.** La regola di chiusura è quella scritta il 03/12/2026 in
`docs/piano-19e.md`, correzione a, punto 7: qui non si cambia, si dice
solo come si misura. Le precisazioni proposte sono in riquadri **"Da
approvare"**." e "**Al 05/12/2026**: giro 5.1 fatto (commit `78f8737`),
giro 5.2 fatto; misura 1 passata, misura 2 passata dal PC e sulle 49
domande nell'ambiente di Streamlit, aperta sulle 98 lì; misure 3 e 4 da
fare. Esiti nella sezione 0.3.")

Fonti lette: `src/pgstore.py`, `src/recupero_documenti.py`, `app/app.py`,
`src/config.py`, `src/motore.py` (archivio, `Motore`, `carica_motore`),
`src/chains/rag.py` (`costruisci_catena`), `src/retrieval.py`
(`RecuperoIbrido.frammento`), `.gitignore`; `docs/piano-19e.md` (tappa 5,
decisioni del 25/11, correzione a, punti 1-7, prova di memoria);
`docs/prova-memoria.md` per intero dalla sezione 6; `docs/piano-fermata-1.md`,
sotto-fermata 1.2.

Tetto (regola d): **4 giri** per la fermata 5, compreso questo (5.0). I
giri 5.1, 5.2 e 5.3 sono gli ultimi tre. Non c'è un giro di correzione:
se una misura non passa, ci si ferma e decide chi mantiene il progetto.

## 0. Decisioni del 03/12/2026 (prima del codice del giro 5.1)

Scritte da Claude Code il 03/12/2026, giro 5.1, prima di ogni file di
codice, dalle decisioni di chi mantiene il progetto (due messaggi del
03/12/2026: decisioni 1-6, poi scelte 1-4 e aggiunte 5-7 sulla proposta
del giro 5.1). Valgono sopra il testo delle sezioni seguenti, che resta
com'era; dove una sezione dice altro, vale questa.

1. **Strada A.** Tabella separata `chunk_motore`, nome in `src/config.py`
   (`TABELLA_MOTORE`), riempita con **tutte** le righe del Chroma. La
   tabella `chunk` e il codice che la legge (`src/pgstore.py`,
   `src/recupero_documenti.py`) non cambiano.
2. **`chunk_motore` come unico archivio in futuro**: direzione accettata;
   si decide quando la fermata 5 passa. Ora non si costruisce niente per
   questo. Per non chiudere la strada il vettore è `vector(384)`, non
   `bytea` (scelta 4).
3. **L'identità degli ordini si misura in due posti, con due decisioni
   diverse:**
   - dal PC contro Postgres (5.2, passo 6): se non passa, la copia è
     sbagliata; si toglie (`--togli`) e si rifà;
   - nell'ambiente di Streamlit (5.3, passo 1): se passa dal PC e non
     passa lì, è l'ambiente; ci si ferma e si scrive una regola nuova prima
     di proseguire.
   Per la seconda, una sezione di diagnosi nell'app, dietro l'interruttore
   `PROVA_ORDINI`: riceve il file delle domande caricato a mano, non lo
   salva, non mostra testi di domande né di frammenti, e stampa per ogni
   domanda solo un'impronta dei primi 10 frammenti in ordine, più
   un'impronta complessiva. Lo script locale
   `scripts/diagnostica/impronte_ordini.py` stampa le stesse impronte per
   il confronto. Le domande del controllo non entrano nel repository e
   Claude Code non le apre. Con questo il riquadro "Da approvare" della
   misura 2 (sezione 5) è deciso: la misura 2 si fa in tutti e due i posti.
   La sezione sta in `app/app.py`, su `main` e spenta, non in una pagina
   `app/prova_ordini.py` solo sul ramo come diceva la sezione 2: una
   cartella di pagine comparirebbe anche nella demo, e così il codice che
   la produce è lo stesso dello script (`src/impronte_ordini.py`).
4. **Tappa 6b** al punto 5 dell'ordine nuovo (`docs/roadmap.md`).
5. **CLAUDE.md**: le quattro regole di lavoro sotto "Regole per le
   modifiche" e la voce nuova di "Mai" sugli avvisi, nei testi proposti
   nel giro 5.1 (strada b), con la correzione della quarta regola ("arrivati
   al tetto ci si ferma e decide chi mantiene il progetto").
6. **Documenti**: in `docs/coda.md` le tre voci che stavano solo nei piani
   (scadenze e importi scritti dal codice, P18 e P08; riga fissa di avviso;
   verifica della temperatura); in "Decisioni prese" della roadmap una nota
   datata alla voce del 20/11 sugli avvisi nel Chroma, senza cancellarla.

Scelte e aggiunte sulla proposta del giro 5.1:

7. **Interruttore `MOTORE_SU_POSTGRES`** (spento su `main`). Il motore su
   `chunk_motore` parte solo con `USA_POSTGRES`, `ORDINE_C_LR` e
   `MOTORE_SU_POSTGRES` accesi tutti e tre. Senza il terzo l'app è quella
   di oggi anche con `ORDINE_C_LR` acceso, e il test
   `test_app_con_postgres_l_interruttore_non_ha_effetto`
   (`tests/test_catena_c_lr.py`) resta vero e invariato. Sostituisce, nella
   sezione 2, la riga di `app/app.py` "con Postgres **e** `ORDINE_C_LR` il
   motore".
8. **Interruttori nuovi, tutti spenti su `main`**: `MOTORE_SU_POSTGRES`,
   `AVVISO_PROTOTIPO`, `DIAGNOSI_ONLINE` (riga di diagnosi: avvio del
   processo, domande dall'avvio, `tempo_recupero`, memoria massima),
   `PROVA_ORDINI` (sezione delle impronte). Riga di diagnosi e sezione
   delle impronte hanno due interruttori: dopo la misura 2 si può chiudere
   il caricamento dei file e tenere la riga per le misure 3 e 4.
   `tempo_recupero` entra nell'esito della catena solo con `DIAGNOSI_ONLINE`
   acceso: a interruttore spento l'esito è quello di oggi.
9. **`--prepara`** dello script delle impronte: scrive il file delle
   domande dai fogli della misura, solo sotto `..\dati-grezzi\`, rifiuta un
   percorso dentro il repository e non stampa testi. Per la metà di
   controllo si usa solo con il via esplicito di chi mantiene il progetto,
   e lo lancia lui.
10. **Limiti della sezione `PROVA_ORDINI`**: file di al più 256 kB e 300
    righe non vuote (le 98 e 49 domande del controllo, con margine); oltre
    il limite si rifiuta con una riga, senza elaborare.
11. **Protezione per righe (row level security) su Supabase.** `--stato`
    dice, in sola lettura, se è accesa su `chunk` e, se esiste, su
    `chunk_motore`; dice anche, senza nomi, se la connessione è
    proprietaria delle tabelle o la scavalca (superutente o `BYPASSRLS`).
    `chunk` non si tocca. **Non è stabilito senza rete** se la protezione
    accesa senza regole di accesso impedisca la lettura dall'app: dipende
    dal ruolo con cui l'app di prova si collega (il proprietario della
    tabella e i ruoli con `BYPASSRLS` non sono fermati; gli altri sì), e
    il ruolo si vede solo collegandosi. Per questo `--scrivi` **non** la
    accende. Passo da decidere al 5.2, dopo `--stato`:

    ```sql
    ALTER TABLE chunk_motore ENABLE ROW LEVEL SECURITY;
    ```

    Se il ruolo dell'app di prova non è il proprietario e non ha
    `BYPASSRLS`, serve anche una regola di sola lettura per quel ruolo
    (`CREATE POLICY ... FOR SELECT TO <ruolo> USING (true)`), da scrivere
    al 5.2 con il nome del ruolo, che non entra nel repository.

    **Deciso e fatto il 04/12/2026** (sezione 0.3): `--stato` ha detto che
    la connessione è proprietaria e scavalca la protezione; chi mantiene
    il progetto ha acceso la protezione su `chunk_motore` a mano
    dall'editor SQL di Supabase, con l'istruzione qui sopra, e `--stato`
    l'ha confermata. Nessuna regola di accesso: con la connessione
    proprietaria non serve.
12. **Il test degli interruttori spenti fallisce apposta sul ramo**
    `prova-fermata-5`: `test_interruttori_del_ramo_spenti_su_main`
    (`tests/test_fermata_5.py`) controlla che su `main` gli interruttori
    accesi dal commit del ramo siano spenti. Sul ramo è rosso per
    costruzione, e il suo messaggio lo dice: è la guardia contro un merge
    dal ramo verso `main`. ~~Sul ramo tutti gli altri test devono
    passare.~~ Corretto il 03/12/2026 su decisione di chi mantiene il
    progetto: sul ramo la suite non si usa, il codice si prova su `main`
    (sezione 0.2).

## 0.1. Incidente del 03/12/2026: il Chroma vero aperto da un test

Scritto da Claude Code il 03/12/2026, giro 5.1, su decisione di chi
mantiene il progetto (decisione 3 del secondo messaggio del pomeriggio).

- **Fatto.** Dopo test e R2 del giro 5.1, Claude Code ha fatto una prova in
  più, non chiesta: ha acceso nella copia di lavoro di `src/config.py` gli
  interruttori del commit del ramo e ha lanciato tutta la suite. Un test ha
  aperto con Chroma il Chroma vero (`data/db/chroma`), che è cambiato. La
  prova è stata fermata, `src/config.py` rimesso con tutti gli interruttori
  spenti; la prova non ha un esito.
- **Ora.** Prova iniziata alle 15:36:28; `chroma.sqlite3` modificato alle
  15:37:18. La R2 del codice nuovo, finita alle 15:36:13, aveva ancora
  trovato il Chroma vero uguale al riferimento all'inizio e alla fine.
- **Impronte.** Prima: `chroma.sqlite3` =
  `4eb40ef84998f7cea5ea8ccaa5793cf5a5d63ae0f571846171af69a114f8e991`
  (riferimento del 28/11). Dopo:
  `ab5f0203fe9e0675358dbc18729e29ad0e03dee12c5fe85f8827bb8c37a0165a`. Gli
  altri 5 file uguali. Lo stato nuovo è quello che ogni apertura con Chroma
  produce: le tre copie della R2 del 03/12, verificate uguali a `4eb40e…`
  al momento della copia, dopo l'apertura hanno `ab5f…`, come le copie
  aperte della fermata 4, della regressione della versione 1 e
  dell'inventario. Decisione: `ab5f…` è il riferimento nuovo
  (`..\dati-grezzi\prova\19e\fermata-1\impronte_chroma_2026-12-03.txt`); il
  Chroma non si rifà, nessun ripristino; il riferimento del 28/11 resta.
- **Causa.** Con `ORDINE_C_LR` acceso e `USA_POSTGRES` spento,
  `carica_catena` di `app/app.py` chiama `carica_recupero`, cioè
  `recupero_e_riordino`, che chiama `carica_motore()` senza argomenti:
  `ArchivioChroma(CHROMA_DIR)` apre il Chroma vero e carica i due modelli.
  I test della pagina sostituiscono `costruisci_catena` ma non
  `carica_recupero`; a interruttori spenti `recupero_e_riordino` dà
  `(None, None)` e non apre niente, per questo su `main` non era mai
  successo. Test che passano di lì (letti nel codice, non eseguiti), 13
  casi:
  - `tests/test_pagina_app.py`, tutti attraverso `app_con_catena`:
    `test_un_errore_del_servizio_mostra_una_riga_breve` (8 casi),
    `test_un_errore_di_altro_tipo_non_viene_catturato` (3 casi),
    `test_una_risposta_normale_non_mostra_il_messaggio` (1);
  - `tests/test_citazioni.py`:
    `test_verificatore_e_bandi_citati_ricevono_il_testo_intero` (1).
  Gli altri test che costruiscono la catena le danno un recupero finto, o
  spengono l'interruttore e sostituiscono `carica_motore` e `RecuperoIbrido`
  (`tests/test_catena_c_lr.py`, i due test di "niente del motore si
  carica"); i test della pagina di `tests/test_fermata_5.py` spengono gli
  interruttori da sé. I 13 non si modificano: basta la fixture.
- **Rimedio.** Fixture `chroma_isolato`, automatica, in `tests/conftest.py`:
  per ogni test `CHROMA_DIR` e `FILE_CONTESTI` puntano a una cartella vuota,
  in `src.config` e in ogni modulo del progetto che ne tiene una copia. Test
  di guardia in `tests/test_chroma_isolato.py`. `identita.py` e la R2 della
  fermata 5 confrontano con il riferimento nuovo.
- **Regola che ne segue.** pytest sul ramo di prova, o con qualunque
  interruttore acceso, si lancia solo con la protezione attiva (fixture
  presente e guardia verde), e mai nella copia di lavoro vera: in una copia
  esportata fuori dal repository, senza `data/db`. La copia di lavoro di
  `src/config.py` resta con tutti gli interruttori spenti; una prova che la
  cambi si propone e si aspetta il via.

## 0.2. La suite sul ramo: prova sulla copia esportata e decisione

Scritto da Claude Code il 03/12/2026, giro 5.1, su decisione di chi
mantiene il progetto (decisione 1 del messaggio della sera).

- **Prova.** Copia esportata di `main` (copia di lavoro del giro 5.1) fuori
  dal repository, senza `data/db`, con la patch degli interruttori del ramo
  (`..\dati-grezzi\prova\19e\fermata-5\interruttori_ramo.patch`) applicata
  solo lì, fixture `chroma_isolato` presente. Esito: 23 falliti, 2227
  passati, 1 saltato, 3 deselezionati, 2 xfail.
- **Le quattro cause dei 23 falliti.**
  1. **1, la guardia, rosso apposta**:
     `tests/test_fermata_5.py::test_interruttori_del_ramo_spenti_su_main`
     (punto 12).
  2. **1, dall'esportazione senza `data/db`**:
     `tests/test_misure_congelate.py::test_una_sola_opzione_avvisa_prima_e_nel_rapporto[manca --archivio]`.
     Dalla stessa causa il salto di
     `tests/test_registra_avvisi.py::test_nomi_delle_azioni_dai_quattro_allegati_veri`
     (allegati non su disco accanto alla copia).
  3. **10, test della pagina fermati dalla fixture**: con gli interruttori
     accesi passano da `carica_motore()` (sezione 0.1, "Causa"), che ora
     trova la cartella finta e si ferma su `ErroreContesti` prima di aprire
     un Chroma. Sono `tests/test_pagina_app.py`:
     `test_un_errore_del_servizio_mostra_una_riga_breve` (8 casi) e
     `test_una_risposta_normale_non_mostra_il_messaggio` (1), e
     `tests/test_citazioni.py::test_verificatore_e_bandi_citati_ricevono_il_testo_intero`
     (1). Gli altri 3 dei 13 casi della sezione 0.1
     (`test_un_errore_di_altro_tipo_non_viene_catturato`) passano, ma per
     la ragione sbagliata: si aspettano un'eccezione non catturata e
     trovano `ErroreContesti`.
  4. **11, test di oggi scritti per gli interruttori di `main`**, che sul
     ramo li trovano accesi: `tests/test_catena_c_lr.py` (5, tra cui
     `test_app_con_postgres_l_interruttore_non_ha_effetto`),
     `tests/test_filtro_bando.py` (4), `tests/test_vicini.py` (2).
- **Decisione.** Sul ramo `prova-fermata-5` la suite non si usa: niente
  fixture che rimette gli interruttori ai valori di `main`. Il codice si
  prova su `main`, dove tutti gli interruttori sono spenti e la suite è
  verde (salvo gli xfail). Il ramo ha un solo commit, quello degli
  interruttori; un merge verso `main` lo ferma la guardia del punto 12.
- **Il Chroma vero sul ramo.** Nessun test apre più il Chroma vero, sul
  ramo come su `main`: la fixture `chroma_isolato` è in `tests/conftest.py`
  su `main`, e il ramo la eredita. Nella prova i test che con gli
  interruttori accesi arrivano a `carica_motore()` si sono fermati sulla
  cartella finta (causa 3). La regola della sezione 0.1 resta: pytest con
  interruttori accesi solo in una copia esportata senza `data/db`.

## 0.3. Esiti del giro 5.2 (04 e 05/12/2026)

Scritto da Claude Code il 05/12/2026 dalle uscite riportate da chi
mantiene il progetto. Tutti i comandi li ha lanciati lui; Claude Code
non ha lanciato niente, né collegandosi a Postgres né a Streamlit.

**04/12/2026**

- **Push di `main`** con il giro 5.1 (commit `78f8737`). Demo controllata
  dopo il riavvio: impronta `03472bc0`, risposta regolare, nessuna riga
  di avviso. La demo non è cambiata.
- **`--stato`** (passo 1): Chroma 1187 righe, 871 con `sha256`, 835
  contesti validi; `chunk` 316 righe; `chunk_motore` assente; protezione
  per righe accesa su `chunk`; la connessione è proprietaria e scavalca
  la protezione. Tutti i numeri attesi.
- **`--copia-chunk`** (passo 2): 316 righe in
  `..\dati-grezzi\backup\2026-12-04\`.
- **`--scrivi`** (passo 4): al primo tentativo la conferma era sbagliata
  (incollato un comando al posto del nome) e lo script non ha scritto
  niente; al secondo, 1187 righe (835 con contesto) in `chunk_motore`.
  La conferma ha fatto il suo lavoro.
- **`--controlla`** (passo 5): allineamento sì. **Misura 1: PASSA.**
  Chiusa.
- **Protezione per righe** su `chunk_motore`: accesa a mano dall'editor
  SQL di Supabase (`ALTER TABLE chunk_motore ENABLE ROW LEVEL SECURITY`),
  confermata da `--stato`. Nessuna regola di accesso: non serve, la
  connessione è proprietaria (sezione 0, punto 11, deciso e fatto).
- **Misura 2 dal PC** (passo 6), con `--prepara` e `--domande` dello
  script delle impronte (`scripts/diagnostica/impronte_ordini.py`) sui due
  archivi, al posto di `identita.py` con l'opzione per l'archivio che il
  passo 6 prevedeva: file delle domande da 98 e da 49 (una riga vuota
  saltata nel foglio a mano); uscite identiche tra Chroma e Postgres.
  Impronte complessive: 98 domande `2eaa3c0460c60204`; 49 domande
  `0f6997a65dfb5c80`. **Misura 2 dal PC: PASSA.** Chiusa.
- **Tempi**: i quattro calcoli (due file per due archivi) hanno preso in
  tutto **oltre due ore** sul PC. La stima di "qualche minuto" data per
  le impronte sul PC era sbagliata.

**05/12/2026**

- **Ramo `prova-fermata-5`** creato con la patch degli interruttori (7
  righe di `src/config.py`; `FILTRO_SUI_GEMELLI` non toccato) e mandato
  su GitHub (passo 7).
- **App di prova** creata su Streamlit dal ramo, con gli stessi tre
  secrets della demo (passo 8). L'indirizzo non entra nel repository.
- **Misura 2 nell'ambiente di Streamlit** (nel piano è il passo 1 del
  5.3), file da 49: impronta complessiva `0f6997a65dfb5c80`, **identica
  al PC**. Chiusa per le 49. Il file da 98 non è ancora stato lanciato:
  **aperta per le 98**.
- **Fatto nuovo: riduzione del processore.** Dopo quel calcolo Streamlit
  ha ridotto il processore dell'app per circa tre ore ("Your app has been
  throttled"). Rischio nuovo in sezione 6, punto 14.
- **Ordine deciso per il resto** da chi mantiene il progetto: prima le
  venti domande di fila (misure 3 e 4) a processore pieno, per ultimo il
  file da 98. Così una riduzione del processore causata dal file da 98
  non tocca il tempo della misura 3.

**Stato delle misure al 05/12/2026**

| Misura | Esito |
|---|---|
| 1. Allineamento | passa, chiusa |
| 2. Ordini, dal PC (98 e 49) | passa, chiusa |
| 2. Ordini, su Streamlit (49) | passa, chiusa |
| 2. Ordini, su Streamlit (98) | aperta, da lanciare per ultima |
| 3. Tempo del recupero | da fare |
| 4. Venti domande di fila | da fare |

## 0.4. Esiti del giro 5.3 (06/12/2026)

Scritto da Claude Code il 06/12/2026, giro 5.3, quarto giro e pari al
tetto, dai numeri riportati da chi mantiene il progetto, che ha fatto
le misure sull'app di prova; Claude Code non ha lanciato niente, non si
è collegato né a Postgres né a Streamlit e non ha letto le domande né le
righe di diagnosi.

Prima delle misure, il 05/12/2026, chi mantiene il progetto ha approvato
i due riquadri "Da approvare" ancora aperti della sezione 5 (byte dei
vettori nell'allineamento; metodo delle misure 3 e 4).

**Le venti domande di fila (misure 3 e 4)**, a processore pieno:

- 21 domande di fila, scritte prima e fuori da ogni insieme di prova:
  una di riscaldamento, 10 che nominano un bando con avviso, 10
  generali. Risposte non lette: la chiusura è meccanica.
- **Riavvii.** Ora di avvio del processo uguale in tutte le 21 righe di
  diagnosi (2026-12-06T20:15:25+00:00); contatore delle domande da 1 a
  21 senza salti. **Misura 4 (nessun riavvio su 20 domande): PASSA.**
- **Memoria massima del processo** (`VmHWM`): 1.227.620 kB dopo la
  prima domanda; 1.853.756 kB dalla terza in poi, senza crescita fino
  alla 21. Diviso per 1024 sono circa 1810 MB, sotto il limite di 3072
  MB letto dal contenitore nella prova di memoria (`docs/prova-memoria.md`):
  margine di circa 1260 MB, per una persona sola (sezione 6, punto 3).
- **Tempo del recupero** (`tempo_recupero`, dalla riga di diagnosi),
  domande dalla 2 alla 11, in secondi: 4,61 - 4,33 - 0,62 - 2,40 -
  4,13 - 3,83 - 2,00 - 2,92 - 3,86 - 3,68. **Mediana 3,76** (soglia 10),
  massimo 4,61. **Misura 3: PASSA.**
- **Domande senza ricerca nei documenti.** Domanda 14: 4,28 s. Domande
  1, 12, 13 e dalla 15 alla 21: recupero "-", cioè nessuna ricerca nei
  documenti: l'app ha risposto dalle sole tabelle. Le domande generali
  sono dalla 12 alla 21: nove su dieci senza ricerca nei documenti (la
  12, la 13 e dalla 15 alla 21). Non tocca la misura 3, che si fa sulle domande dalla
  2 alla 11, tutte con un tempo; è una voce nuova in `docs/coda.md` e
  `docs/modifiche-in-attesa.md`.
- **Riduzione del processore.** Durante le 21 domande non è scattata:
  l'uso normale non la fa scattare. È ricomparsa durante il calcolo delle
  impronte sul file da 98, lanciato subito dopo (sezione 6, punto 14).

**Misura 2 su Streamlit con il file da 98**: lanciata dopo le venti
domande, a processore ridotto. Impronta complessiva attesa (dal PC):
`2eaa3c0460c60204`.

- **Esito provvisorio (06/12/2026): NON COMPLETATA.** Il calcolo è
  finito due volte senza mostrare il risultato, con il file ancora
  caricato e nessun errore. Causa probabile: la sezione `PROVA_ORDINI`
  mostra le impronte solo nell'esecuzione in cui si preme il tasto e non
  le conserva; con un calcolo lungo a processore ridotto la pagina si
  ricollega e il risultato si perde. È un limite della sezione di
  diagnosi, non del motore: non dice niente sugli ordini.
- **Decisione di chi mantiene il progetto (06/12/2026).** Nessuna
  modifica al codice. Il file da 98 si divide in due file da 49,
  caricati in due momenti distanti almeno tre ore, a processore pieno;
  il confronto si fa riga per riga contro le impronte per domanda del
  PC (`impronte_controllo_chroma.txt` e `impronte_controllo_postgres.txt`
  in `..\dati-grezzi\prova\19e\fermata-5\`), non sull'impronta
  complessiva, che per una metà non ha un riferimento. Divisione del file
  e confronto li fa chi mantiene il progetto: sono domande della metà di
  controllo, che Claude Code non apre. La fermata 5 resta aperta fino a
  quel confronto. Il tetto di quattro giri è raggiunto: non c'è un giro
  5.4, la chiusura sarà una riga nei documenti.
- **`PROVA_ORDINI` resta acceso sul ramo** fino al confronto: la patch
  che lo spegne (`..\dati-grezzi\prova\19e\fermata-5\spegni_prova_ordini.patch`)
  si applica dopo.
- Voce nel parcheggio di `docs/modifiche-in-attesa.md` (riga 84): la
  sezione delle impronte dovrebbe conservare il risultato tra le
  riesecuzioni, se mai servirà di nuovo.

**Prove a mano del 05/12/2026 sera** (non misure, nessuna decisione ne
segue in questa fermata):

- una domanda aperta ha avuto una risposta corretta nei dati ma con
  bandi scartati elencati tra i "Bandi citati";
- una domanda su un bando con avviso ha citato il PDF dell'avviso
  accanto alla scheda.

La prima è una voce nuova in `docs/coda.md` e
`docs/modifiche-in-attesa.md`.

**Stato delle misure al 06/12/2026**

| Misura | Esito |
|---|---|
| 1. Allineamento | passa, chiusa |
| 2. Ordini, dal PC (98 e 49) | passa, chiusa |
| 2. Ordini, su Streamlit (49) | passa, chiusa |
| 2. Ordini, su Streamlit (98) | non completata (risultato perso dalla pagina); si rifà in due file da 49, confronto riga per riga col PC |
| 3. Tempo del recupero | passa, chiusa (mediana 3,76 s) |
| 4. Venti domande di fila | passa, chiusa (nessun riavvio) |

**La fermata 5 non è chiusa** finché non c'è il confronto riga per riga
delle due metà da 49 del file da 98 con le impronte del PC.

**Seguito della misura 2 e chiusura (06 e 07/12/2026)**

Scritto da Claude Code il 07/12/2026 dai fatti riportati da chi mantiene
il progetto, che ha diviso il file, caricato le metà e fatto il
confronto. Claude Code non ha lanciato niente, non si è collegato né a
Postgres né a Streamlit e non ha aperto le domande né i file delle
impronte. Non è un giro nuovo: il tetto era raggiunto con il 5.3.

- **Prima metà del file da 98** (07/12/2026, mattina, a processore
  pieno): confronto riga per riga con le impronte per domanda del PC,
  **nessuna differenza** sulle 49 domande.
- **Seconda metà** (07/12/2026, sera): **non misurata**. Il calcolo è
  finito senza che il risultato restasse sulla pagina.
- **Tentativi falliti in tutto: quattro**, tutti per lo stesso limite
  della sezione di diagnosi, che non conserva il risultato e lo perde
  quando la pagina si ricollega (sezione 6, punto 15): tre il 06/12/2026
  a processore ridotto (due con il file da 98, uno con la prima metà) e
  uno il 07/12/2026 sera con la seconda metà.
- **Misurato nell'ambiente di Streamlit**: 98 domande su 147, zero
  differenze (le 49 a mano il 05/12/2026, impronta complessiva
  `0f6997a65dfb5c80`; le prime 49 del file da 98 il 07/12/2026). Dal PC,
  archivio Postgres contro Chroma: identici su tutte le 147 (04/12/2026).
- **Fatto utile**: circa 49 domande di impronte sono quanto l'app di
  prova regge a processore pieno prima che Streamlit riduca il
  processore. L'uso normale non lo fa scattare (21 domande di fila, qui
  sopra).
- **Decisione di chi mantiene il progetto (07/12/2026).** La fermata 5
  è **chiusa con un limite dichiarato**; nessun altro tentativo sulle
  impronte. Misura 2: passa per quanto misurato, con il limite sulle
  ultime 49 del file da 98 nell'ambiente online. Motivo: nessuna
  differenza su due terzi delle domande online e su tutte dal PC; il
  costo di completarla non è proporzionato.
- **Conseguenze.** Gli avvisi restano accesi sull'app di prova (sezione
  5, misura 2, "Passa"). `PROVA_ORDINI` si spegne sul ramo
  `prova-fermata-5` con la patch già pronta
  (`..\dati-grezzi\prova\19e\fermata-5\spegni_prova_ordini.patch`); lo
  fa chi mantiene il progetto. Si passa alla tappa 7
  (`docs/piano-tappa-7.md`), in una sessione nuova. Resta aperta in
  roadmap la decisione su quando la demo passa al motore con gli avvisi.

**Stato delle misure al 07/12/2026: fermata chiusa**

| Misura | Esito |
|---|---|
| 1. Allineamento | passa, chiusa |
| 2. Ordini, dal PC (98 e 49) | passa, chiusa: 147 su 147 identici |
| 2. Ordini, su Streamlit (49 a mano) | passa, chiusa |
| 2. Ordini, su Streamlit (prime 49 del file da 98) | passa, chiusa (07/12, nessuna differenza riga per riga) |
| 2. Ordini, su Streamlit (ultime 49 del file da 98) | **non misurata**: limite dichiarato (sezione 6, punto 15) |
| 3. Tempo del recupero | passa, chiusa (mediana 3,76 s) |
| 4. Venti domande di fila | passa, chiusa (nessun riavvio) |

## 1. Il nodo: demo e app di prova leggono lo stesso database

**Risposta: sì, la demo cambierebbe anche a interruttori spenti**, se gli
avvisi entrassero nella tabella `chunk`.

Perché, dal codice:
- `app/app.py`, `recupero_e_riordino` (righe 143-144): con `USA_POSTGRES`
  acceso, cioè sempre online (valore predefinito "1", riga 127), l'app
  usa `RecuperoPostgres()` **prima** di guardare `ORDINE_C_LR`. Gli
  interruttori della fermata 1-3 non entrano nel percorso della demo.
- `src/pgstore.py`, `_densa` (righe 83-92) e `_lessicale` (righe 113-123):
  cercano in **tutta** la tabella `chunk`, senza filtro se non quello
  facoltativo sulla `fonte`. I frammenti degli avvisi entrerebbero nei
  primi 20 di ciascuna ricerca e quindi, con la fusione RRF di `cerca`
  (righe 141-162), nei primi 10 della risposta.
- `src/pgstore.py`, `titoli` (righe 61-68): `SELECT DISTINCT` su tutta
  `chunk`. I titoli degli avvisi entrerebbero in `documenti_nominati`
  (`src/recupero_documenti.py`, righe 105-135): una domanda che nomina un
  bando con avviso attiverebbe la ricerca ristretta al suo PDF
  (`RecuperoPerDocumento.cerca`, righe 258-273), con 5 posti su 10. In
  più, un titolo nuovo può togliere un documento di sempre dai
  "nominati" (la regola dei sottoinsiemi, righe 125-131) o portarli oltre
  `MASSIMO_DOCUMENTI`.
- Non scatterebbero: i frammenti vicini (`RecuperoPostgres` non ha
  `frammento`, `RecuperoPerDocumento.frammento` dà `None`, righe 249-256;
  e `SPOSTAMENTI_VICINI` è vuoto) e il filtro per bando (in
  `costruisci_catena` serve un riordino, cioè `ORDINE_C_LR` e un motore).

Quindi la demo riceverebbe gli avvisi **senza** filtro, senza vicini,
senza riordino e senza il "non lo trovo": la configurazione che il 19d ha
misurato sotto soglia e che CLAUDE.md vieta online.

**Un secondo nodo, che decide la strada.** Il motore ordina i frammenti
per id (`Frammenti.da_righe`, `src/motore.py`): da lì dipendono i pari
merito della ricerca esatta e l'ordine dell'indice BM25. L'identità degli
ordini con il locale richiede quindi gli **id del Chroma** per tutte le
1187 righe. In `chunk` l'id è il numero di Postgres (`id` in
`_densa`), e i 316 documenti di sempre non portano l'id del Chroma. Anche
caricando gli avvisi in `chunk`, il motore online non avrebbe lo stesso
ordine per id del motore locale senza riscrivere le 316 righe della demo.

### Le strade

| Strada | Che cosa | Costo | Rischio per la demo | Altri rischi |
|---|---|---|---|---|
| **A. Tabella separata, nome in configurazione** | tabella nuova (proposta: `chunk_motore`) con id del Chroma, testo, metadati, vettore, contesto in colonna; **tutte** le 1187 righe copiate dal Chroma e dal file dei contesti; `TABELLA_MOTORE` in `src/config.py`; la legge solo il motore online | una tabella e uno script di copia; circa 2,5-5 MB sui 500 del piano gratuito; zero righe toccate in `chunk` | **nessuno per costruzione**: la demo non legge la tabella nuova e nessuna sua riga cambia | due archivi online finché la demo non passa al motore; il tieni-sveglio continua a toccare `chunk` (stesso progetto: basta) |
| B. Secondo progetto Supabase | stessa tabella in un progetto a parte, `DATABASE_URL` diverso per l'app di prova | progetto nuovo, secrets nuovi, un secondo tieni-sveglio (il piano gratuito sospende i progetti fermi); limiti del piano gratuito per organizzazione **da verificare** | nessuno | più cose a mano e da ricordare; nessun vantaggio sulle misure rispetto ad A |
| C. Stessa tabella `chunk` con un filtro | gli avvisi in `chunk`; in `RecuperoPostgres` un filtro "senza `sha256`" in `_densa`, `_lessicale` e `titoli` | piccolo in righe, ma tre query della demo cambiano | **alto**: la demo cambia codice; ogni query va rieseguita e la demo riprovata; un errore nel filtro porta gli avvisi online senza filtro per bando | resta il nodo degli id: servono l'id del Chroma anche sulle 316 righe, cioè una scrittura sulla tabella della demo |
| D. Schema separato nello stesso progetto (`prova.chunk`) | come A, in uno schema a parte | come A, più i permessi dello schema | nessuno | come A; nessun vantaggio |

**Consiglio: A.** È l'unica strada che lascia la demo identica senza
toccare né il suo codice né le sue righe, e risolve anche il nodo degli
id, perché la tabella nasce dal Chroma con i suoi id. Si torna indietro
con una sola cancellazione della tabella. Il contesto sta in una colonna
a parte, non nei metadati: `RecuperoPostgres` non la legge mai, e il
motore la mette nel suo dizionario dei contesti, fuori da ogni `Document`
(decisione 2 del 25/11/2026).

## 2. L'app di prova

**Ramo.** `prova-fermata-5`, creato nel giro 5.1 con il via. Contiene
`main` più **un solo commit** che accende gli interruttori in
`src/config.py`. Tutto il codice nuovo sta su `main`, spento: la demo lo
importa ma non lo esegue. Se `main` cambia durante la fermata, il ramo si
riallinea con un `git merge main` (approvato come ogni push).

**Perché non dalle variabili d'ambiente.** Leggere gli interruttori dai
secrets permetterebbe di far girare l'app di prova da `main`, ma
introduce un modo di accendere la demo da un pannello, e dipende da un
punto non verificato (se Streamlit Cloud espone i secrets come variabili
d'ambiente, `docs/prova-memoria.md`, sezione 6, punto 2). Con il ramo gli
interruttori restano costanti nel codice (decisione 3 del 28/11/2026, un
solo interruttore per cosa).

**File** (tutti nel giro 5.1; su `main` spenti):

| File | Che cosa | Motivo |
|---|---|---|
| `src/config.py` | `TABELLA_MOTORE = "chunk_motore"`; `AVVISO_PROTOTIPO = False`; `DIAGNOSI_ONLINE = False` | nome della tabella in configurazione; riga fissa (sezione 3); riga di diagnosi per le misure 3 e 4 |
| `src/motore.py` | `ArchivioPostgres`: legge la tabella in una transazione di sola lettura, vettori in forma binaria, conversione di `pgvector.Vector` con `matrice_di`; contesti dalla colonna, controllati con l'impronta del testo come `contesti_validi`; ordine per id fatto in Python da `Frammenti.da_righe`, mai con `ORDER BY`; `carica_motore(archivio=...)` | il motore online (un solo motore, due archivi) |
| `app/app.py` | `recupero_e_riordino`: con Postgres **e** `ORDINE_C_LR` il motore su `ArchivioPostgres`; altrimenti come oggi, riga per riga. `avviso_ordine` aggiornato. Riga fissa e riga di diagnosi dietro i due interruttori | punto d'innesto unico |
| `src/chains/rag.py` | in `prepara`, il tempo del recupero (dalla ricerca alla fine di vicini e riordino) in una chiave nuova dell'esito, `tempo_recupero` | misura 3; non tocca la richiesta al modello |
| `scripts/ingestione/archivio_postgres.py` (nuovo) | `--stato` (sola lettura), `--copia-chunk` (copia di sicurezza di `chunk` in `..\dati-grezzi\backup\`, sola lettura), `--scrivi` (crea e riempie la tabella in una transazione), `--controlla` (allineamento, sola lettura), `--togli` (cancella la tabella). Si rifiuta se il nome della tabella è `chunk` | misura 1 e ritorno indietro |
| `tests/test_archivio_postgres.py` (nuovo) | connessione finta: conversione dei vettori, ordine per id, contesti mai nei metadati, rifiuto di `chunk`, controllo dell'allineamento che scatta su un byte diverso | regole del progetto |
| `tests/` della catena e dell'app (nuovi test, non modifiche) | con Postgres e interruttori spenti: `RecuperoPostgres` come oggi; con Postgres e `ORDINE_C_LR`: `carica_motore` con l'archivio Postgres | la demo non cambia |
| `app/prova_ordini.py`, **solo sul ramo** (se approvato, sezione 5, misura 2) | pagina che riceve un file di domande caricato a mano e restituisce gli ordini dei primi 10, da scaricare | identità misurata nell'ambiente online |

`src/pgstore.py` e `src/recupero_documenti.py` **non cambiano**.

**Secrets dell'app di prova** (solo i nomi; i valori li mette chi
mantiene il progetto nel pannello di Streamlit, mai in un file):
- `ANTHROPIC_API_KEY`: obbligatoria (`src/config.py` si ferma senza);
- `DATABASE_URL`: meglio di un utente con la sola lettura sulla tabella
  `chunk_motore`, perché l'app di prova non legge `chunk`;
- `HF_TOKEN`: consigliato (il modello degli embedding e il riordinatore
  si scaricano a ogni avvio del contenitore);
- `MODEL_NAME` e `USA_POSTGRES`: non servono (valori predefiniti).

**Come si accendono gli interruttori solo lì.** Nel commit del ramo:
`ORDINE_C_LR = True`, `FILTRO_PER_BANDO = True`,
`SPOSTAMENTI_VICINI = (-1, 1)`, `AVVISO_PROTOTIPO = True`,
`DIAGNOSI_ONLINE = True`. **`FILTRO_SUI_GEMELLI` resta `False`**, anche
sul ramo. Su `main` restano tutti come oggi; un test su `main` controlla
che siano spenti (oggi nessun test lo fa: è il punto in cui un merge al
contrario, dal ramo verso `main`, passerebbe senza avviso).

**Dove gira.** Streamlit Community Cloud, "Create app": stesso
repository, ramo `prova-fermata-5`, file `app/app.py`, indirizzo diverso
da quello della demo, visibilità ristretta se il piano la consente (non
verificato). Il nome dell'app non deve contenere dati personali.

## 3. La riga fissa di avviso

**Dove.** In `main()` di `app/app.py`, subito sotto la didascalia del
titolo ("Risponde solo sulla base dei documenti…"), prima degli esempi:
`st.info(AVVISO_PROTOTIPO_TESTO)` se `AVVISO_PROTOTIPO` è acceso. È
codice dell'interfaccia: il testo non arriva al modello, `ISTRUZIONI` non
cambia e l'impronta resta `03472bc0`.

**Testo proposto:**

> Prototipo in prova: le risposte possono contenere errori. Prima di
> usare un dato, verificalo sulla pagina ufficiale del bando.

Un test controlla che con l'interruttore spento la pagina non mostri la
riga (la demo non cambia) e che con l'interruttore acceso la mostri una
volta, prima degli esempi.

## 4. I giri 5.1, 5.2 e 5.3

### 5.1. Codice, spento su `main` (modalità Auto)

- **Che cosa**: i file della sezione 2; nessuna connessione a Postgres,
  nessuna rete, nessun modello. Le query nuove (lettura della tabella,
  `--stato`, `--controlla`, `--copia-chunk`) non si possono eseguire in
  questo giro: CLAUDE.md chiede che ogni query nuova giri almeno una
  volta, e la prima esecuzione è il passo 1 del giro 5.2, in sola
  lettura. Lo si scrive nel rapporto.
- **Prove senza rete**: ruff e pytest; ogni test nuovo visto fallire con
  la modifica tolta; interruttori spenti identici al codice di prima
  sulle 22 domande del 24/11 (la R2 delle fermate 1-3); import degli
  script.
- **Fermata F1, per il via**: diff, uscite di ruff e pytest. Con il via:
  commit su `main`, creazione del ramo `prova-fermata-5` con il commit
  degli interruttori, **nessun push** (il push è nel 5.2).

### 5.2. Tabella su Postgres e app di prova (modalità **Manual**)

È l'unico giro con scritture su Postgres: Claude Code non lancia nessun
comando che si colleghi al database. Li lancia chi mantiene il progetto
dal terminale, con `DATABASE_URL` nel suo `.env`, e incolla le uscite.

1. `python -m scripts.ingestione.archivio_postgres --stato`: sola
   lettura. Dice se la tabella esiste, quante righe ha `chunk` (attese
   316) e quante il Chroma (attese 1187, 871 con `sha256`).
2. `python -m scripts.ingestione.archivio_postgres --copia-chunk`: sola
   lettura di `chunk` verso `..\dati-grezzi\backup\<data>\`. Serve solo
   se qualcosa toccasse la demo per errore.
3. **Fermata F2, per il via alla scrittura.**
4. `python -m scripts.ingestione.archivio_postgres --scrivi`: crea
   `chunk_motore` e copia le 1187 righe in una transazione sola; se la
   tabella esiste già con righe, si ferma.
5. `python -m scripts.ingestione.archivio_postgres --controlla`: misura 1.
   **Fermata F3**: se non passa, `--togli` (con il via, è una scrittura)
   e ci si ferma.
6. Identità degli ordini dal PC, motore su `chunk_motore` contro motore
   su Chroma, sulle 98 e 49 domande del controllo: lo script
   `..\dati-grezzi\prova\19e\fermata-1\identita.py` con un'opzione per
   l'archivio, aggiunta in questo giro fuori dal repository. Misurare la
   metà di controllo richiede il **via esplicito** (CLAUDE.md, "Mai"):
   Claude Code non legge le domande, confronta solo gli ordini.
7. **Fermata F4, per il via al push**: push di `main` e del ramo.
8. A mano: l'app di prova su Streamlit (sezione 2), con i secrets.

### 5.3. Misure sull'app di prova (modalità Auto)

Chi mantiene il progetto usa l'app di prova; Claude Code legge le uscite
incollate, confronta e scrive l'esito. Nessuna scrittura su Postgres.

1. Se approvata la pagina `app/prova_ordini.py`: ordini nell'ambiente
   online sulle 98 e 49 domande, file scaricato e confrontato sul PC.
2. Venti domande di fila dall'elenco fissato prima (sezione 5, misura 4);
   le prime 10 dopo quella di riscaldamento danno la misura 3.
3. Esito in `docs/piano-19e.md`, correzione a, punto 7; roadmap e
   `docs/fatto.md`. Il README (correzione c) si aggiorna quando cambia la
   demo, non per l'app di prova.

### Come si torna indietro

- App di prova: si cancella dal pannello di Streamlit. La demo non è mai
  stata toccata.
- Tabella: `--togli` (una cancellazione, con il via). `chunk` non è mai
  stata scritta; la copia del passo 2 resta come prova.
- Ramo: si cancella; su `main` il codice è spento e identico all'app di
  oggi (R2 sulle 22 domande e i test della sezione 2). Se serve, si
  annulla il commit del 5.1 con un commit inverso.

## 5. Le misure: che cosa segue da ogni esito (regola b)

1. **Allineamento** (tutte le righe uguali tra Chroma e Postgres: fonte,
   `chunk_num`, impronta del testo, impronta del contesto).
   - Passa: si misurano gli ordini.
   - Non passa: gli ordini non si misurano (darebbero un numero su un
     archivio diverso); si toglie la tabella e si cerca la causa nella
     copia. Con il tetto di giri, la correzione è una decisione di chi
     mantiene il progetto.
   - Decisioni diverse: **la misura resta**.
   - **Esito (04/12/2026): passa** (`--controlla`, allineamento sì;
     sezione 0.3). Chiusa.
   > **Da approvare**: aggiungere all'allineamento i **byte dei vettori**
   > (`Frammenti.differenze` li confronta già). Un vettore riscritto
   > passando per il testo può cambiare l'ultima cifra e un pari merito;
   > la misura 2 lo vedrebbe dopo, ma senza dire perché.
   > **Approvato da chi mantiene il progetto il 05/12/2026, prima delle
   > misure.**
2. **Ordini online identici al locale** sulle 98 e 49 domande.
   - Passa: il 77 su 98 del 19d vale online (CLAUDE.md, "Mai": la
     rimisura con il motore in memoria è l'identità degli ordini); gli
     avvisi restano accesi nell'app di prova e si va alla tappa 7.
   - Non passa: gli avvisi si spengono nell'app di prova (si spegne
     `ORDINE_C_LR` sul ramo, e l'app torna quella della demo) finché la
     causa non è nota; se la causa è l'ambiente e non l'archivio, serve
     una regola nuova scritta prima (CLAUDE.md).
   - Decisioni diverse: **la misura resta**.
   - **Esito (04 e 05/12/2026)**: dal PC passa sulle 98 e sulle 49;
     nell'ambiente di Streamlit passa sulle 49 (stessa impronta
     complessiva del PC); **aperta sulle 98** su Streamlit, da lanciare
     dopo le misure 3 e 4 (sezione 0.3).
   - **Al 06/12/2026**: sulle 98 su Streamlit **non completata**,
     lanciata dopo le misure 3 e 4, a processore ridotto: il calcolo è
     finito due volte senza mostrare il risultato (limite della sezione
     di diagnosi, non del motore). Decisione: due file da 49 caricati a
     distanza di almeno tre ore, a processore pieno, confronto riga per
     riga con le impronte del PC; la misura resta aperta fino a quel
     confronto (sezione 0.4).
   - **Esito finale (07/12/2026): passa per quanto misurato, chiusa con
     un limite dichiarato; non completa.** Dal PC, archivio Postgres
     contro Chroma, ordini identici su tutte le 147 domande del controllo
     (04/12/2026). Nell'ambiente di Streamlit identici sulle 49 a mano
     (05/12/2026, impronta complessiva `0f6997a65dfb5c80`) e sulle prime
     49 del file da 98 (07/12/2026, confronto riga per riga con le
     impronte del PC): 98 domande su 147, zero differenze. **Limite**: le
     ultime 49 del file da 98 non sono state misurate nell'ambiente di
     Streamlit (quattro tentativi falliti per il limite della sezione di
     diagnosi, sezione 6, punto 15). Decisione di chi mantiene il
     progetto: nessun altro tentativo; segue il ramo "Passa", gli avvisi
     restano accesi nell'app di prova e si va alla tappa 7 (sezione 0.4,
     "Seguito della misura 2 e chiusura").
   > **Da approvare, prima del 5.1: dove si misura "online".** Dal PC
   > con il motore sulla tabella di Postgres (5.2, passo 6) si prova
   > l'archivio, non l'ambiente (Linux, Python 3.14, torch 2.15 per
   > processore). L'ambiente è stato confrontato solo su una domanda con
   > 30 coppie (`docs/prova-memoria.md`, sezioni 10 e 12: stesso ordine).
   > Per misurarlo davvero serve la pagina `app/prova_ordini.py` sul ramo,
   > che riceve le domande con un file caricato a mano: le domande del
   > controllo passerebbero da Streamlit Cloud (mai nel repository). Se chi
   > mantiene il progetto non lo vuole, la misura 2 resta "dal PC", e lo si
   > scrive come limite.
3. **Tempo del recupero con il riordino sotto 10 secondi di mediana su
   10 domande**, nell'app di prova.
   - Passa: nessuna modifica.
   - Non passa: la consegna del punto 4 non parte con questa
     configurazione; si sceglie tra thread di torch fissati alla quota del
     contenitore (`docs/prova-memoria.md`, sezione 8), meno candidati (che
     cambia gli ordini e chiede una misura nuova) o uno spazio a
     pagamento. Decide chi mantiene il progetto.
   - Decisioni diverse: **la misura resta**. Esito atteso "passa": il
     riordino di 30 coppie stava a 2,5 s di mediana nella prova di
     memoria.
   > **Da approvare**: la domanda di riscaldamento, la prima dopo
   > l'avvio, non conta (contiene l'avvio pigro di torch); il tempo è
   > `tempo_recupero` (dalla ricerca alla fine di riordino e vicini, senza
   > router e senza risposta), letto dalla riga di diagnosi.
   > **Approvato da chi mantiene il progetto il 05/12/2026, prima delle
   > misure.**
   - **Esito (06/12/2026): passa.** Domande dalla 2 alla 11: mediana
     3,76 s, massimo 4,61 s, sotto la soglia di 10 (sezione 0.4). Chiusa.
4. **Nessun riavvio dell'app per memoria su 20 domande di fila.**
   - Passa: nessuna modifica; il margine di memoria si annota.
   - Non passa: prima mossa il riordino in lotti più piccoli
     (`docs/prova-memoria.md`, promemoria 3), che non cambia i voti;
     oppure lo spazio a pagamento. Decide chi mantiene il progetto.
   - Decisioni diverse: **la misura resta**.
   > **Da approvare**: il riavvio si riconosce dalla riga di diagnosi
   > (ora di avvio del processo e numero di domande dall'avvio, in
   > `st.cache_resource`: un riavvio li azzera); la memoria massima del
   > processo (`VmHWM`) si mostra come descrizione. Le 20 domande sono un
   > elenco scritto prima da chi mantiene il progetto, fuori da ogni
   > insieme di prova (proposta: 10 che nominano un bando con avvisi, 10
   > generali); le risposte non si leggono: la chiusura è meccanica.
   > **Approvato da chi mantiene il progetto il 05/12/2026, prima delle
   > misure.**
   - **Esito (06/12/2026): passa.** Ora di avvio uguale in tutte le 21
     righe di diagnosi, contatore da 1 a 21 senza salti. Margine di
     memoria annotato: massimo 1.853.756 kB dalla terza domanda, senza
     crescita (sezione 0.4). Chiusa.

**Nessuna misura tolta**: in tutte e quattro le decisioni divergono. Esce
invece il **traffico per avvio**, che era nell'elenco della fermata 5 del
25/11 e non ha una decisione legata: si legge se la riga di diagnosi lo
mostra, non si lancia niente apposta (regola b).

**Costo con il modello**: 21 domande (una di riscaldamento e 20), circa
0,05 $ l'una con i vicini (0,04 $ delle venti sulle spese più 0,01 $
della fermata 3): circa **1,05 $**. La misura 2 non chiama il modello.

## 6. Che cosa può andare storto online e in locale non si è visto

Da `docs/prova-memoria.md` e dal codice:

1. **L'app vera non è la pagina.** La prova di memoria ha misurato una
   pagina senza catena, LangChain, Anthropic, SQLite e sessioni; i circa
   150 MB in più sono una stima mai misurata (sezione 12, "Limiti"). Il
   massimo misurato era 1523,6 MB su 3072 di limite.
2. **1187 righe invece di 316.** La tabella e l'indice costavano circa 12
   MB per 316 righe; con 1187 ci si aspetta circa 45 MB. Piccolo, ma mai
   misurato, come il tempo di lettura (4,2 s per 316 righe).
3. **Più persone insieme.** Il primo riordino di 30 coppie aggiunge
   370-390 MB di memoria di lavoro (sezioni 10 e 12). Due riordini insieme
   possono sommarsi; la misura 4 è di una persona sola. Limite da
   dichiarare alla consegna.
4. **Vettori come oggetti `pgvector.Vector`** (sezione 9): l'errore che
   ha fermato la prima prova online. `matrice_di` li converte già; il test
   con la connessione finta deve usare proprio quel tipo.
5. **Ordine per id e confronto di stringhe**: un `ORDER BY` in Postgres
   segue la collazione del database, non l'ordine di Python. L'ordine va
   fatto solo in `Frammenti.da_righe`.
6. **Bit dei vettori**: se la copia passa dal testo, un numero può
   cambiare nell'ultima cifra (precisazione della misura 1).
7. **Scaricamento dei modelli a ogni avvio** senza `HF_TOKEN`: la prova è
   riuscita senza, ma con limiti di frequenza più bassi; un rifiuto
   all'avvio ferma l'app (non è tra gli `ERRORI_SERVIZIO`).
8. **Ambiente diverso dal PC** (Linux, Python 3.14, torch 2.15 per
   processore, 16 processori visti e 8 thread): pari merito e voti
   possono differire oltre la sesta cifra, mai confrontata su più di una
   domanda (misura 2).
9. **Pausa e risveglio**: Streamlit ferma l'app dopo 12 ore senza uso, e
   ogni risveglio rilegge la tabella e i modelli (traffico e attesa per
   il primo utente). Supabase sospende i progetti fermi; il tieni-sveglio
   tocca `chunk`, nello stesso progetto, e basta.
10. **Pooler di Supabase**: in modalità a transazione le istruzioni
    preparate di psycopg possono fallire se una query si ripete sulla
    stessa connessione. La lettura del motore è una sola all'avvio; da
    vedere se l'indirizzo dell'app di prova usa il pooler.
11. **Requisiti**: Streamlit trova `requirements.txt` e `pyproject.toml` e
    usa il primo (sezione 12); non è chiaro se un push che cambia i
    requisiti reinstalli da solo (sezione 6, punto 8).
12. **Data vera**: l'app online usa la data di oggi; gli ordini non ne
    dipendono, lo stato dei bandi e il filtro per bando sì (bandi con
    avvisi scaduti nel frattempo, per esempio gli apistici dal 04/12).
13. **Il file dei contesti non è online** (`.gitignore`:
    `data/db/contesti_avvisi.jsonl`): per questo i contesti vanno nella
    colonna della tabella. Se la colonna fosse vuota, il motore deve
    fermarsi come fa `ArchivioChroma` senza file, non partire con i
    contesti vuoti.
14. **Riduzione del processore** (fatto nuovo del 05/12/2026, sezione
    0.3). Dopo il calcolo delle impronte sulle 49 domande Streamlit ha
    ridotto il processore dell'app di prova per circa tre ore ("Your app
    has been throttled"). Una misura dei tempi fatta in quelle ore non
    varrebbe: per questo le misure 3 e 4 vengono prima del file da 98.
    **Domanda aperta**: l'uso normale (una persona, domande una alla
    volta) la fa scattare? Lo dirà la misura 3: se durante le venti
    domande compare l'avviso, o i tempi crescono a metà serie, è un
    limite da dichiarare alla consegna e da pesare nella scelta tra
    Community Cloud e uno spazio a pagamento.
    **Risposta (06/12/2026, sezione 0.4): no.** Durante le 21 domande di
    fila, una persona e una domanda alla volta, la riduzione non è
    scattata e i tempi non sono cresciuti a metà serie (mediana 3,76 s,
    massimo 4,61 s). È ricomparsa durante il calcolo delle impronte sul
    file da 98, lanciato subito dopo: la fa scattare un calcolo lungo di
    seguito, non l'uso normale. Resta non misurato il caso di più persone
    insieme (punto 3).
    **Conseguenza (06/12/2026, sezione 0.4).** Con il processore ridotto
    il calcolo sul file da 98 è finito due volte senza mostrare il
    risultato: la pagina si ricollega e la sezione delle impronte, che
    non conserva il risultato tra le riesecuzioni, lo perde. Per questo
    il file da 98 si divide in due da 49, caricati a processore pieno e
    a distanza di almeno tre ore.
    **Fatto utile (07/12/2026, sezione 0.4).** Circa 49 domande di
    impronte sono quanto l'app di prova regge a processore pieno prima
    che Streamlit riduca il processore. L'uso normale non lo fa scattare.
15. **Limite della sezione di diagnosi `PROVA_ORDINI`** (07/12/2026,
    sezione 0.4). La sezione mostra le impronte solo nell'esecuzione in
    cui si preme il tasto e non conserva il risultato: quando la pagina
    si ricollega durante un calcolo lungo, il risultato si perde. È un
    limite della sezione, non del motore, e non dice niente sugli
    ordini. Ha fatto fallire quattro tentativi (tre il 06/12/2026 a
    processore ridotto, due con il file da 98 e uno con la prima metà;
    uno il 07/12/2026 sera con la seconda metà): per questo le ultime 49
    del file da 98 non sono state misurate nell'ambiente di Streamlit, e
    la misura 2 è chiusa con un limite dichiarato (sezione 5). La voce
    per conservare il risultato, se mai servirà di nuovo, è nel
    parcheggio (`docs/modifiche-in-attesa.md`, riga 84).

## Che cosa non è stabilito

- Se i 316 documenti di sempre in `chunk` siano identici a quelli del
  Chroma riga per riga: la prova di memoria ha confrontato solo i byte
  totali del testo (352.682, uguali). Con la strada A non conta: la
  tabella nuova nasce tutta dal Chroma.
- Se il piano gratuito di Streamlit consenta la visibilità ristretta, e
  se i secrets arrivino come variabili d'ambiente (non serve con il
  ramo).
- I limiti del piano gratuito di Supabase per un secondo progetto
  (strada B).
- Se l'indirizzo del database dell'app di prova passi dal pooler.
