# Roadmap

Per orientarsi (stato di oggi, dove sta ogni cosa, glossario): `docs/mappa-del-progetto.md`.

I documenti scritti prima del 18/11/2026 citano sezioni di questa roadmap che oggi stanno in docs/coda.md con il loro numero originale (Difetti del 14/11, Dopo la demo, Prossimi passi, In coda, priorità del consulente pilota, indicazioni del revisore tecnico) e in docs/fatto.md.

Stato al 12 dicembre 2026. Da aggiornare alla fine di ogni passo.

Qui stanno solo stato, principi, ordine dei passi e decisioni prese. Il
lavoro chiuso è in `docs/fatto.md`; le voci in attesa, con il loro numero
originale, in `docs/coda.md`.

## Stato

- **Ordine nuovo dal 03/12/2026** (decisione di chi mantiene il
  progetto delle 14:44, "Decisioni prese"): fermata 5 su un'app di prova
  separata dalla demo; tappa 7; passo 20 minimo; una sola lettura
  dell'insieme e la consegna al consulente pilota; risposta sì o no a
  schema, le 24 domande chiuse, poi i dati. Dettaglio in "Ordine dei
  passi". Testo di prima di questi punti di "Stato" in `docs/fatto.md`,
  "Spostato dalla roadmap il 3 dicembre 2026".
- **Il 19d è chiuso dal 23/11/2026, sotto soglia** (`coda.md`, "Passo
  19d", punto 13, voci 19-21): c-LR tutte è la configurazione degli
  avvisi; il numero da citare è 77 su 98 (78,6%), B, k=10, metà di
  controllo. La condizione del 23/11 "avvisi in produzione solo con il
  filtro per bando e con il 'non lo trovo'" è ribaltata il 03/12/2026:
  gli avvisi vanno online su un'app di prova separata dalla demo.
- **Il 19e è in corso dal 25/11/2026** (`docs/piano-19e.md`). Fatte la
  tappa 6a, la prova di memoria e le fermate 1 (28/11/2026, motore in
  memoria e riordino dietro `ORDINE_C_LR`), 2 (30/11/2026, filtro per
  bando sui bandi senza gemelli dietro `FILTRO_PER_BANDO`) e 3
  (30/11/2026, vicini, `SPOSTAMENTI_VICINI`); su `main` i tre
  interruttori sono spenti. La fermata 4, il "non lo trovo", **resta
  aperta, dichiarata come limite noto**: sulle 20 domande le "senza" non
  passano (3 sbagliate date con sicurezza); la versione 1 di `ISTRUZIONI`
  non passa sulle 20 (n 1) né alla regressione sui lotti 1-3 (P18, P13) e
  non entra in `src/`. Le 24 domande restano chiuse fino al punto 5
  dell'ordine. **La fermata 5 è chiusa il 07/12/2026, con un limite
  dichiarato** (decisione di chi mantiene il progetto;
  `docs/piano-fermata-5.md`, sezione 0.4, "Seguito della misura 2 e
  chiusura"): misure 1, 3 (mediana del recupero 3,76 s) e 4 (nessun
  riavvio su 20 domande) passate; misura 2 passata per quanto misurata,
  **non completa**: ordini identici dal PC su tutte le 147 domande del
  controllo e nell'ambiente di Streamlit su 98 delle 147, zero
  differenze; le ultime 49 del file da 98 non sono state misurate lì, per
  un limite della sezione di diagnosi. Gli avvisi restano accesi
  sull'app di prova del ramo `prova-fermata-5`; la demo non cambia. Testo
  di prima in `docs/fatto.md`, "Spostato dalla roadmap il 7 dicembre
  2026". Testo sulla tappa 7 (chiusa il 10/12/2026) in `docs/fatto.md`,
  "Spostato dalla roadmap il 10 dicembre 2026". **Passo in corso: il passo 20
  minimo** (`docs/piano-passo-20.md`, approvato il 10/12/2026; giro 1 di 4
  fatto, codice spento su `main`). (10/12/2026) Giri 2 e 3 di 4 fatti: il
  salvataggio delle domande e i due tasti sono **accesi sull'app di
  prova** (ramo `prova-fermata-5`, `SALVA_DOMANDE`), spenti su `main`;
  C4 passata, C6 e C7 dal cloud non misurate e dichiarate come limite, C8
  rimandata (piano, sezione 12). Resta il giro 4 di margine.
  (10/12/2026) Decisioni di chi mantiene il progetto sulla strada verso
  la demo ("Decisioni prese", voce del 10/12/2026) e piano
  `docs/piano-verso-la-demo.md` (PROPOSTA da approvare); il passo delle
  tre voci è rimandato (`docs/piano-tre-voci.md`). (10/12/2026) Piano
  approvato (V1-V17); fatti il primo giro della parte A (scarico del
  lotto 1: 14 file, 11 da caricare) e il giro F1 (profilo unico
  `RAG_PROFILO`); l'app di prova resta sul ramo `prova-fermata-5`, copia
  di `main`. Proposto il piano operativo del carico (sezione A.9,
  decisioni V18-V26).
  Obiettivo: un'app che il consulente pilota possa
  provare tra gennaio e febbraio 2027, con buone fonti e buona qualità di
  risposta. La chiamata della prima settimana di dicembre serve a
  raccogliere informazioni (cosa chiede, da quali fonti), non a mostrare
  una demo finita.
- **App di prova sul server, raggiungibile dall'esterno** (12/12/2026):
  passo 27 fatto, giro 3 del piano Docker chiuso
  (`docs/piano-docker.md`, 18.19.5). Nome di prova con certificato,
  ingresso da un collegamento con cookie o con la parola d'ordine (dal
  12/12 sera anche la parola d'ordine lascia il cookie, 18.20); il
  collegamento non è ancora stato dato (18.18, punti 2-5). Server fermo
  dal 14 al 18/12.
- Baseline: la regressione finale del 16/11/2026 (commit `715b411`), 55
  domande in 4 lotti. La baseline del 16/11/2026 non corrisponde più
  all'archivio dopo il passo 2a (18/11/2026). Resta l'unico riferimento
  fino alla nuova registrazione delle 55 domande, dopo il passo 3.

Demo e riscontri del consulente pilota (18 e 19/11/2026), attese:
`docs/fatto.md`, "Spostato dalla roadmap il 23 novembre 2026".

Indicazioni del revisore tecnico (18/11): `docs/coda.md`, "Revisore
tecnico (18/11/2026)".

## Principi dell'architettura della risposta

- **"Per chi" è un filtro deciso dal codice**, a partire da chi chiede
  (ente del menu o tipo di privato). È un filtro largo, che esclude solo
  dove il bando esclude: `qualsiasi_soggetto` passa sempre (oggi
  `bandi_per_beneficiario` non lo fa passare, le interrogazioni per ente
  sì); un bando senza righe di beneficiari passa con un segno; i
  pertinenti persi dal filtro si misurano a parte.
- **"Per cosa" è un ordinamento**: tra i bandi rimasti, vicinanza a ciò
  che chi chiede vuole fare, su un testo di ricerca per bando (passo 17),
  con somiglianza di significato (embedding locali) più parole esatte,
  come il recupero ibrido dei documenti.
- **Il modello classifica i primi 10-15** (pertinente, generico possibile,
  no) con uscita strutturata; il codice decide la forma della risposta; il
  modello scrive.
- **I bandi generici stanno in una sezione separata, con un tetto.**
  "Generico" dipende dal bisogno, non dal bando. Il criterio delle
  famiglie di bisogno è un'ipotesi da provare al passo 4, non un
  principio.
- **"Chi chiede" è un passo esplicito** (passo 18).
- **Il principio copre le domande "cerca bandi".** Prima di progettare il
  passo 9 si elencano gli altri rami: scaduti recenti, bando nominato,
  scadenze e importi, documenti.
- **Filtro e ordinamento servono soprattutto ai privati.** Per i Comuni
  contano il passo 9, la copertura e gli scaduti recenti.
- **Funzioni in sequenza**; LangGraph solo con cicli o rami.
- **Il settore di chi chiede, se manca, si chiede con un menu** e si
  conserva come dato della sessione, non come memoria della chat.
- **Prova**: su 54 bandi aperti un'impresa generica ne ammette 25; sei
  bandi compaiono in 29 domande private su 30
  (`docs/piano-insieme-prova.md`, "Regola delle misure (18/11/2026)").

## Ordine dei passi

I numeri dei passi non cambiano. **Ordine di esecuzione** (03/12/2026; il
precedente, del 25/11, è in `docs/fatto.md`, "Spostato dalla roadmap il 3
dicembre 2026"): 0, 1 (etichette), 2a, 17, 19a-19d (fatti); del 19e fatte
la tappa 6a, la prova di memoria e le fermate 1-3, e la fermata 4 resta
aperta come limite noto. Poi, in quest'ordine:

1. **fermata 5 su un'app di prova** separata dalla demo, chiusura solo
   meccanica, tetto 4 giri (`docs/piano-fermata-5.md`); **chiusa il
   07/12/2026 con un limite dichiarato** (misura 2 non misurata
   nell'ambiente di Streamlit sulle ultime 49 del file da 98);
2. **tappa 7** del 19e, selezione dei bandi; **passo in corso dal
   07/12/2026** (`docs/piano-tappa-7.md`, proposta da approvare);
   **chiusa il 10/12/2026** (4 giri su 4; `SELEZIONE_BANDI` acceso sul
   ramo di prova, spento su `main`);
3. **passo 20 minimo**: salvataggio di tutte le domande e due tasti
   (`coda.md`, "Tasto di segnalazione sulla risposta", voce del
   03/12/2026); **passo in corso dal 10/12/2026**
   (`docs/piano-passo-20.md`, approvato, tetto 4 giri); (10/12/2026)
   acceso sull'app di prova, 3 giri su 4;
4. **una sola lettura dell'insieme**: il "dopo" delle venti domande sulle
   spese e delle 20 domande vere del 25/11, come descrizione senza
   soglia; poi la **consegna al consulente pilota**;
5. **risposta sì o no a schema** (`docs/piano-risposta-a-schema.md`,
   PROPOSTA, non approvata), le 24 domande chiuse della fermata 4, poi i
   dati (schema dei campi e controlli dei valori); in questo punto anche la
   **tappa 6b** (spostata qui il 03/12/2026 da "Dopo, nell'ordine relativo
   di prima", dove era la prima voce; decisione 4 del 03/12/2026,
   `docs/piano-fermata-5.md`, sezione 0).

**Ordine proposto il 10/12/2026, PROPOSTA da approvare**
(`docs/piano-verso-la-demo.md`, "Ordine proposto"): finito il passo 20,
(A) avvisi dei bandi aperti nell'app di prova; (C1) riverifica e rigioco
del registro; la prima fonte nuova (MIT o scansione regolare del
Portale); (B) corpo di prova piccolo con i bandi scaduti; (F) un'app sola
da `main` quando ci sarà il server. La lettura settimanale delle
segnalazioni parte subito. Finché non è approvato vale l'ordine qui
sopra; se lo è, i punti 4 e 5 si ricollocano dopo.
(10/12/2026) **Approvato** con V1: dopo lo scarico del lotto 1, il giro
F1 (fatto), poi il carico. **Aggiornamento proposto lo stesso giorno**
(`docs/piano-verso-la-demo.md`, "Ordine proposto", decisione V26, da
approvare): (A) carico degli avvisi secondo la sezione A.9 del piano;
poi, primo lavoro sulla qualità, la **tappa 6b** (strada C: ricerca per
radice delle parole dentro gli avvisi, per trovare il bando quando la
parola non sta nei titoli; con più avvisi rende di più); poi **date e
importi scritti dal codice** (indice, riga 23); poi **i bandi scartati
fuori dai citati** (righe 78 e 96); poi C1, la prima fonte nuova (MIT,
V9) e B; F con il server.
(14/12/2026) **Tappa 6b**: piano approvato, `docs/piano-tappa-6b.md`
(tre ricerche e una griglia; aggancio in `prepara`, correzione del piano
del 19e; tetto 3 giri). Subito dopo la 6b, il **passo 28** (testi sempre
accesi per le domande sui bandi, insieme alla riga 164 dell'indice).
(17/12/2026) **Tappa 6b, giro 1: prima parte chiusa** (R da sola
sull'insieme H: 8 su 14, riga "8 ≤ R ≤ 11"; bando atteso tra i primi 10
frammenti in 13 su 14; esito in `docs/piano-tappa-6b.md`, sezione 8.5).
**Seconda parte da fare**: modulo P, test, E2, E3, colonna S con il
router, griglia, C1-C4 (sezione 8.3; giro Manual).
(17/12/2026) **Seconda parte, metà senza modello: codice e test fatti**
(`docs/piano-tappa-6b.md`, sezione 8.6; M1, R1 e R2 lato Chroma passano,
R2 lato Postgres non lanciato); restano la fermata 3 e la colonna S con
il router.
(17/12/2026) **Ordine dopo la 6b, PROPOSTA da approvare**; finché non è
approvata vale l'ordine qui sopra:
1. chiudere la 6b;
2. un **insieme di domande nuovo e piccolo**, anticipo ridotto del passo
   25: le domande vere del registro tenute distinte, domande scritte da
   modelli diversi sugli avvisi pubblici, almeno 20 senza bando
   pertinente, con la provenienza per riga e il controllo di coerenza
   (`piano-tappa-6b.md`, 8.1, "Passo fisso per gli insiemi futuri");
3. il **passo 28** con le piste (a), (b) e (d) di `docs/coda.md`, "Piste
   da una ricerca esterna (17/12/2026)", una alla volta, misurate prima e
   dopo;
4. **dati freschi**: il giro bisettimanale, lo sviluppo rurale e il piano
   forestale regionale, i calendari regionali, i bandi ricorrenti, l'ondata
   1 del passo 29;
5. **prima dei tester**: "scaduto il" nei bandi citati, date e importi
   scritti dal codice, l'app unica con il profilo ufficiale, il passo 21,
   il parere sulla privacy.
(18/12/2026) **Tappa 6b: prima versione della griglia non adottata**
(decisione di chi mantiene il progetto; `docs/piano-tappa-6b.md`,
sezioni 8.7 e 8.8). Senza modello: P da sola 5 su 14 (C3 non passa), 10
concordi non attesi su 20 e 2 sulle 6 senza bando (C4 non passa già come
minimo); E2, E3 e memoria passano. La colonna S non si misura e C2 resta
parziale a 9 su 14, per decisione e non per esito; i giri 2 e 3 non si
fanno; il codice resta su `main` a interruttore spento. L'idea resta
aperta come seconda versione della ricerca (`docs/coda.md`, "Ricerca,
seconda versione (ipotesi del 18/12/2026)"). H è stato visto e non giudica
più regole nuove.
(18/12/2026) **PROPOSTA da approvare**, che aggiorna quella del 17/12
senza cambiare l'ordine in vigore; finché non è approvata vale l'ordine
qui sopra.
*Ricerca*, un pezzo alla volta, ognuno misurato prima e dopo; ci si
ferma quando le soglie sono raggiunte:
1. **insieme di domande nuovo**, con i bandi affini accettabili segnati
   per ogni domanda e almeno 20 domande senza bando pertinente;
2. **soglie di "abbastanza" scritte prima di misurare**: bando giusto
   mostrato, e nessuna proposta nelle domande senza bando;
3. **valutazione dopo la ricerca**, dentro il passo 28;
4. **un bando giudicato dal suo frammento migliore**, e quota di
   frammenti per bando;
5. **parole che contano e sinonimi**.
*Prodotto*:
6. **scheda riassuntiva dei bandi citati**, con i campi: chi può
   chiedere, cosa finanzia, quanto (minimo, massimo, percentuale), spesa
   minima, scadenza con stato calcolato e proroghe, territorio, regime di
   aiuto, come si presenta la domanda, documenti da preparare, fonte;
   campo vuoto se la fonte non lo dice;
7. **prefattibilità minima sul bando scelto**: ogni requisito con "sì,
   no, da verificare" e la fonte; l'app mostra fatti, non prevede
   l'esito;
8. **domande di affinamento** tra la prima e la seconda domanda: il campo
   lo sceglie il codice, il modello scrive solo la domanda; risposte
   tenute nella sessione, non salvate;
9. **fonti e dati freschi** sul territorio attuale;
10. **allargamento a macchia d'olio**: altri comuni della provincia, poi
    il capoluogo, poi oltre;
11. **profilo salvato e segnalazioni**, dopo il parere sulla privacy.
Decisioni di chi mantiene il progetto (18/12/2026): si resta sul
territorio attuale finché estrazione e struttura non sono buone; il
settore per la parte profonda si decide arrivati al punto 6, forse più di
uno; le FAQ entrano caso per caso; il passo 29 resta, con l'ordine delle
ondate da rivedere secondo il settore.
(18/12/2026) **Insieme di domande nuovo (insieme N), PROPOSTA da
approvare**: `docs/piano-insieme-domande.md`, punto 1 qui sopra, con le
decisioni di chi mantiene il progetto dello stesso giorno (scrittura in
due tempi, valutatore per bando con domande piantate, metà di controllo
usata una volta sola alla fine; tetto 4 giri, nessuna misura). Aperta la
decisione D1: con tre bisogni per bando il conto dà 125-142 domande, 140
non è sicuro.
(18/12/2026) **Insieme N: piano APPROVATO** (decisioni D1-D5 e quattro
correzioni ai prompt e ai pacchetti, `docs/piano-insieme-domande.md`,
sezione 0.1): 4 bisogni sui 18 avvisi non piccoli, 2 sui piccoli, 153-174
domande attese dopo le perdite; domande doppie su un terzo dei bisogni,
misurate a parte. Prossimo passo: giro N1.
(21/12/2026) **Insieme N, giro N3**: domande, varianti dello strato,
piantate e 23 chiamate del valutatore, fatte da un programma
(`docs/piano-insieme-domande.md`, sezioni 0.6 e 12.2). Le proposte sul
programma per le chiamate ai modelli (riuso, insiemi futuri, confronto
con assistenti generici, valutazione dopo la ricerca, chiamate di
scrittura) sono in coda (`docs/coda.md`, "Programma per le chiamate ai
modelli (proposte del 21/12/2026)", righe 243-246 dell'indice); l'ordine
dei passi non cambia.
(14/12/2026) Dopo la 6b e il passo 28, il **passo 29** (fonti
ministeriali per ondate, `docs/censimento-fonti-ministeri.md`); prima
non si costruisce niente.
(11/12/2026) **Server**, proposta del giro 3: testo in `docs/fatto.md`,
"Spostato dalla roadmap il 12 dicembre 2026".
(11/12/2026) **Giro 3 approvato** (17.13); passi sul PC fatti, immagine
pronta per la copia (17.14). **Direzione** (decisione di chi mantiene il
progetto, `docs/piano-verso-la-demo.md`, F.8): quando il server è in
uso, le due app su Streamlit si abbandonano (al massimo restano per
controlli finché l'archivio ci sta); il collegamento del server va a
pochissime persone che valutano l'app, solo dopo indirizzo pubblico con
dominio (da comprare) e certificato, parola d'ordine comune, limite di
spesa sulla chiave, avviso di prototipo e di salvataggio, punto sulla
privacy e una prova da rete esterna; lo spegnimento di Streamlit
aspetta anche l'app unica con il profilo ufficiale, i collegamenti
aggiornati e copie di sicurezza e riavvio automatico provati.
(11/12/2026) **Giro 3 sul server** e **accesso dall'esterno** proposto
come passo 27: testo in `docs/fatto.md`, "Spostato dalla roadmap il 12
dicembre 2026".
(11/12/2026) **Passo 27 approvato** (`docs/piano-docker.md`, 18.16),
tetto 2 giri, in due sere (18.17). **E-9**: per pochissimi valutatori
dietro la parola d'ordine basta il limite di spesa sulla chiave; il
passo 21 resta la condizione prima di ogni allargamento. **E-10**: il
messaggio con il collegamento dice che le domande vengono salvate, che
passano da un servizio esterno e che non vanno scritti dati personali;
il parere sulla privacy resta la condizione prima di allargare (18.18).
(12/12/2026) **Passo 27 fatto** e **giro 3 del piano Docker chiuso**
(`docs/piano-docker.md`, 18.19.5 e 17.16): E0-E11 e S7 passano, il
riavvio del server rimette su da soli app e nginx. **Correzione
approvata il 12/12** (18.19, secondo giro su due): su iPhone la parola
d'ordine era richiesta a ogni rientro, quindi si entra da un
collegamento con un codice che lascia un cookie di 30 giorni, e la
parola d'ordine resta per chi non ha il cookie (E-13, E-14); limiti con
una zona propria per i file statici e 60 connessioni per indirizzo
(E-15). Il collegamento ora è il segreto. Prima di darlo: i punti 2-5 di
18.18 (spesa e tetto della chiave, messaggio con le avvertenze,
pochissimi valutatori).
(12/12/2026 sera) **Correzione 18.20** fatta e provata: anche la parola
d'ordine lascia il cookie di 30 giorni; per togliere l'accesso a tutti
si cambia il codice, non basta la parola.

Dopo, nell'ordine relativo di prima: 25 (insieme di domande
nuovo); 24 (taglio a livelli); le altre fonti (C, in sequenza, non in
parallelo, con la scansione regolare e il passo 23); 22; 21. Il passo 21
si fa comunque prima di dare il link della demo a chiunque oltre al
consulente pilota. (11/12/2026, decisione E-9 del piano Docker, 18.16:
fanno eccezione i pochissimi valutatori dell'app sul server, dietro la
parola d'ordine e con il limite di spesa sulla chiave; il passo 21 resta
prima di ogni allargamento oltre loro.) Restano da collocare, nell'ordine relativo di prima:
1 (resto: "chi atteso", domande A, attese con polarità), 2b, 4, 3, nuova
baseline, 5, 18, 8, 9; la loro posizione si decide dopo la chiamata con
il consulente pilota. Perché la nuova baseline viene dopo il passo 19:
"Decisioni prese" (19/11/2026). Le modifiche in attesa per risposte e
app, con il punto di quest'ordine: `docs/modifiche-in-attesa.md`.

### A. Misure e dati, senza modello salvo dove indicato

0. **Regola delle misure.** Tutte le misure di A e B su una copia
   congelata dei CSV e con data di riferimento 2026-11-16; data fissa e
   SQLite congelato sono un compito di codice a parte, prima della nuova
   baseline (`docs/piano-insieme-prova.md`, "Regola delle misure").
   Parti (a) e (b) fatte (`docs/fatto.md`); la parte (c) è una regola,
   non codice. La prima copia congelata si fa dopo il passo 2b.
   Fatta invece il 24/11/2026, prima di aggiungere i bandi della
   scansione, per decisione di chi mantiene il progetto
   (`dati-grezzi/archivi/2026-11-24_e26e2e30/`); dopo il 2b se ne farà
   un'altra (`docs/piano-insieme-prova.md`, "Copia congelata e opzioni").
1. **Etichette.** Schede in `dati-grezzi/etichette/2026-11-18_152225`, per
   50 domande: le 5 domande A non hanno schede e restano misurate con le
   attese attuali.
   - Resta da fare: la colonna 'chi atteso' per domanda e le 5 domande
     A (etichette fatte il 19/11/2026, `docs/fatto.md`).
   - Due o tre domande anche al consulente pilota.
   - Dalle etichette nascono le attese con polarità (proposto, non
     proposto); `forma_attesa` si calcola dalle etichette. Oggi una
     citazione fatta per escludere un bando conta come trovata (caso C03).
   - Serve un'opzione di `diagnosi_attese` per leggere le attese attuali
     invece di quelle salvate. Metodo: `docs/piano-insieme-prova.md`,
     "Regola delle misure".
2. **Pulizia dei dati**: 2a dopo il primo giro di etichette (bandi con 8
   o più tipi, aperti sospetti); 2b il resto (`altra_impresa`). La
   nuova baseline, tre registrazioni delle 55 domande (circa 10,5 $;
   assorbe il passo 6), si registra dopo i passi 19, 2b, 4 e 3
   (decisione del 19/11/2026). Dettaglio in `coda.md`, "Pulizia dei
   dati (passi 2a e 2b)".
   2a fatto il 18/11/2026 (`docs/fatto.md`).
3. **Simulazione del router, senza modello**, dopo il passo 4, sulle
   risposte grezze già salvate e solo sulle decisioni che restano al
   router: chi chiede, bando nominato o elenco, documenti sì o no.
   Strategie e casi in `coda.md`, voce 16 dei Difetti del 14/11.
4. **Confronto sull'ordinamento**, sulle etichette, solo sulle domande P e
   L: quanti bandi pertinenti stanno nei primi 10. Embedding locali,
   nessun costo. Metodo in `docs/piano-insieme-prova.md`, "Regola delle
   misure". Riprende la ricerca per bisogno (`coda.md`, voce 6 dei
   Prossimi passi) e le domande da imprenditore (voce 10 dei Difetti del
   14/11).

Passi nuovi della sezione A:

17. **Testo di ricerca per bando**: fatto il 19/11/2026
    (`docs/fatto.md`).
19. **PDF degli avvisi dei bandi aperti**: l'avviso in PDF di ogni
    bando aperto entra nell'archivio dei documenti, legato al bando con
    `id_bando`. Prerequisito del passo 9, non una correzione delle
    risposte. Dettaglio in `coda.md`, "PDF dei bandi" (passo 19).
    19a e 19b fatti il 19/11/2026, 19c il 20/11/2026: 17 file, 871
    frammenti nel Chroma locale.
    19d chiuso il 23/11/2026, sotto soglia (`coda.md`, "Passo 19d", punto
    13, voci 19-21): c-LR tutte è la configurazione degli avvisi; avvisi
    in produzione solo con il filtro per bando e il "non lo trovo";
    numero da citare 77 su 98 (78,6%), B, k=10, metà di controllo. Stato
    giorno per giorno in `docs/fatto.md`.
    (03/12/2026) La condizione "avvisi in produzione solo con il filtro
    per bando e il 'non lo trovo'" è ribaltata: "Decisioni prese".
    19e: avvisi su Postgres insieme al filtro per bando (dalla selezione
    dei bandi, quando c'è) e rimisura del recupero su Postgres. Rimedi,
    in quest'ordine:
    1. frammenti vicini passati al modello;
    2. segnale di scarsa fiducia;
    3. secondo tentativo con altre parole;
    4. scelta guidata;
    5. domande semplici scritte al caricamento.
    Dettaglio e altre voci del 19e in `coda.md`, "Passo 19d", punto 7.
    (25/11/2026) Resto del 19e: piano a tappe e decisioni in
    `docs/piano-19e.md`. I rimedi 2, 3, 4 e 5 vengono dopo le tappe del
    piano.
24. **Taglio dei documenti a livelli** (nuovo, 25/11/2026): taglio
    secondo la struttura del bando (articolo, comma, tabella), un solo
    indice da cui si ricavano il pezzo per la ricerca, il genitore per il
    contesto e il titolo per la verifica. Sostituisce i frammenti vicini
    e richiede di rigenerare i contesti. Dopo il 19e e il passo 25.
    Dettaglio in `coda.md`, "Taglio dei documenti secondo la struttura
    del bando (22/11/2026)".
25. **Insieme di domande nuovo** (nuovo, 25/11/2026): domande scritte da
    persone, con la risposta attesa, per misurare le sostituzioni delle
    soluzioni provvisorie del 19e e le strade per le parole comuni. Voci
    vicine: il passo 5 e la nuova baseline. Motivo in `coda.md`, "Ricerca
    per nome e parole comuni (25/11/2026)", collo di bottiglia.

### B. Correzioni del flusso, con il modello

Misurate contro la baseline e l'insieme di controllo, domanda per domanda.
Regola del confronto appaiato: `docs/piano-insieme-prova.md`, "Regola
delle misure".

5. **Insieme di controllo**: domande vere dello sportello più casi senza
   risposta, registrato una volta a freddo prima delle correzioni, mai
   usato per tarare. Le tre domande già provate dal consulente pilota
   entrano subito. Vale come veto, non per scegliere (`coda.md`,
   "Insieme di prova: dopo"; `docs/piano-insieme-prova.md`).
6. **Variabilità**: sostituito dalle tre registrazioni della nuova
   baseline (passo 2).
7. **Router**: strategia e ripieghi scelti dalla simulazione del passo 3
   (`coda.md`, voce 16 dei Difetti del 14/11).
8. **Soglie di popolazione nel codice**, il minimo: la soglia come campo
   compilato a mano, con la frase di origine, e il confronto nel codice
   (fondo strade, fasce di Missione Comune); il modello spiega il
   risultato. `coda.md`, "In coda", soglie di popolazione dei bandi.
9. **Risposta in funzioni in sequenza** (classifica, forma, scrivi), con
   la mappa delle regole in `docs/revisione-prompt-2026-11-18.md`.
   Nella regola di chiusura: verifiche a mano sulle conclusioni, quota di
   bandi proposti con etichetta "no", costo e tempo per domanda.
   Dettaglio in `coda.md`, "Architettura della risposta" (era la prima
   voce dei Prossimi passi).
10. **Forma dell'aiuto** (fondo perduto, prestito, garanzia, interessi):
    estrazione come campo dei bandi rimandata; subito, etichettata a mano
    sui 54 aperti. Caso P11: la risposta raggruppa dei bandi come
    «Contributi a fondo perduto» senza appoggio nelle righe.

Passo nuovo della sezione B:

18. **Chi chiede**, prima del passo 9. In dubbio, unione dei tipi. Casi
    da coprire in `coda.md`, voce 9 dei Difetti del 14/11.
28. **Testi sempre accesi per le domande sui bandi** (nuovo, 14/12/2026;
    strada G-a di `docs/piano-tappa-6b.md`, sezione 12): quando il
    router chiama un'interrogazione sui bandi si cerca anche nei
    documenti, così le schede non spengono più la ricerca nei testi.
    Insieme agli scaduti fuori dai frammenti quando la domanda non nomina
    un bando (riga 164 dell'indice). Subito dopo la tappa 6b. Base nuova
    della M1 e regressione delle risposte contro la baseline; chiude la
    riga 79 dell'indice.

### C. Fonti, in sequenza

Studio in `docs/piano-fonti-burt-ministeri.md`. (14/12/2026) Censimento
delle fonti ministeriali con il criterio del 14/12/2026:
`docs/censimento-fonti-ministeri.md`.

11. **Scansione settimanale del Portale della Regione**, con i requisiti
    di `coda.md`, era la voce 3 dei Prossimi passi.

    Prima della videochiamata con il consulente pilota, una scansione a
    mano del Portale, perché la demo online usa la data vera. Tocca solo
    l'archivio vero, mai la copia congelata del passo 0.
12. **MIT**: elenco dei contributi attivi (studio, 2.3 B).
    (14/12/2026) Ricollocato nel passo 29: la pagina dei contributi va
    letta a mano (illeggibile con la regola R2 delle FAQ).
13. **BURT**: sommario della Parte III, ogni mercoledì; mai la Parte IV
    (studio, 1.3 e 3.3). Nessuno dei due casi del consulente passava
    dal BURT (19/11/2026); prima vengono i PDF dei bandi già in
    archivio (passo 19).
14. **Ministero dell'Interno, Finanza locale** (studio, 2.3 A).
    (14/12/2026) Ricollocato nel passo 29, ondata 1.
15. **Dipartimento per lo Sport e Sport e Salute** (studio, 2.3 C).
    (14/12/2026) Ricollocato nel passo 29, ondata 1.
16. **Misura di copertura su un elenco esterno**, prima e dopo
    (`coda.md`, "Prova di copertura" tra le voci di "Prima della demo";
    `docs/ricognizione-fonti.md`, sezione 8).
23. **Copertura dell'archivio** (nuovo, 22/11/2026), dopo il 19d: quanti
    dei bandi esistenti l'archivio ha, non solo se l'app trova quelli che
    ha. Canali paralleli per scoprire fonti e bandi mancanti, un solo
    registro delle fonti con il canale di arrivo, una sola porta
    d'ingresso (pagina ufficiale dell'ente, bando reale con la data,
    robots.txt letto), misura ricorrente una volta al mese su venti
    bandi noti. Voce vicina: il passo 16. Dettaglio in
    `coda.md`, "Copertura dell'archivio (22/11/2026)".
29. **Fonti ministeriali per ondate** (nuovo, 14/12/2026): censimento
    in `docs/censimento-fonti-ministeri.md`; tre ondate pesate sui
    richiedenti del progetto (sezione 10). Viene dopo la tappa 6b e il
    passo 28: in questo passo non si costruisce niente prima di allora.
    Prima della prima ondata: il dato "chi può chiedere" migliorato e la
    sentinella (`coda.md`, "Censimento delle fonti ministeriali", voci 2-4;
    indice, righe 183-185).

I due casi sono arrivati il 19/11/2026: nessuno passava dal BURT.
L'ordine dei passi 12-15 si riconferma dopo la videochiamata della prima
settimana di dicembre. Direzione generale Spettacolo: fonte inserita a
mano il 19/11/2026, elenco spento.

### D. Dopo il confronto con il consulente pilota sull'obiettivo

Profilo territoriale, pratiche, percorso guidato: documenti, figure da
coinvolgere, controllo dei documenti come lista di controllo e mai come
approvazione (`coda.md`, voci 5, 4 e 10 dei Prossimi passi).

Proposte del 19/11/2026 in docs/coda.md: valutazione a tre livelli,
interventi collegati, colonna sinistra, app in due fasi con il fascicolo.
Ordine previsto: PDF, valutazione, fascicolo.

### E. App online

20. **Tasto di segnalazione sulla risposta**, versione minima: una
    scelta tra quelle elencate in `coda.md`, "Tasto di segnalazione sulla
    risposta"; un campo libero facoltativo; salvataggio su Supabase solo
    quando l'utente preme il tasto. Dopo il passo 19c e comunque prima
    della videochiamata con il consulente pilota (prima settimana di
    dicembre). Dal 22/11/2026 (disegno dell'app): in più, solo
    nell'elenco dei bandi, un comando leggero per bando ("non c'entra con
    la mia domanda") per misurare la precisione della selezione; le
    segnalazioni stanno nel database, mai in un file del repository, con
    l'avviso a non scrivere dati personali. Dettaglio in `coda.md`,
    "Disegno dell'app (22/11/2026)".
    (25/11/2026) Viene dopo il 19e, non più prima della videochiamata:
    la chiamata serve a raccogliere informazioni.
    (03/12/2026) Versione minima al punto 3 dell'ordine nuovo: si
    salvano tutte le domande, non solo quelle con il tasto premuto, e i
    due tasti "segnala un errore" e "ha risposto alla tua domanda?"
    (`coda.md`, "Tasto di segnalazione sulla risposta", voce del
    03/12/2026). Il salvataggio "solo quando l'utente preme il tasto"
    qui sopra è superato.
21. **Limite di 3 domande per sessione e tetto giornaliero
    complessivo** (`coda.md`, "Sezione riservata", parte sul limite).
    Prima di dare il link della demo a chiunque oltre al consulente
    pilota. (11/12/2026) Eccezione: i pochissimi valutatori dell'app sul
    server, dietro la parola d'ordine e con il limite di spesa sulla
    chiave; prima di ogni allargamento oltre loro il passo 21 resta
    obbligatorio (`docs/piano-docker.md`, 18.16, E-9).
22. **Scheda per bando** (nuovo, 22/11/2026; era nel "Parcheggio" di
    `coda.md`): in parole semplici, a chi è rivolto, come si accede, cosa
    si ottiene. Generata al caricamento, una fonte per ogni riga, numeri
    controllati dal verificatore, voce vuota se il bando non lo dice.
    L'ordine rispetto al filtro del 19e si decide a 19d chiuso. Dettaglio
    in `coda.md`, "Disegno dell'app (22/11/2026)".

### Riempitivi e passi manuali

- Senza modello: i codici spezzati in più numeri nel verificatore
  (`coda.md`, "In coda"). Le voci 17 e 18 dei Difetti del 14/11
  (verificatore) aspettano il passo 9.
- Manuali: limite di spesa mensile nella console di Anthropic, da fare
  prima di tutto il resto; HF_TOKEN
  nei secrets di Streamlit Cloud (oggi il modello degli embedding si
  scarica senza token a ogni avvio dell'app online).

### In attesa

- Dal consulente pilota: risposta alla diagnosi del 19/11/2026 e
  videochiamata nella prima settimana di dicembre; restano da ricevere le
  domande vere e le fonti che usa. Domande per la videochiamata in
  `coda.md`, 'Riscontro del consulente pilota e fonti', più le due del
  19/11 già scritte (vale la pena o cosa c'è per me; lavoro per pratica).

### Decisioni aperte

- **Quando la demo passa al motore con gli avvisi** (06/12/2026). Oggi
  gli avvisi li ha solo l'app di prova del ramo `prova-fermata-5`, che
  legge `chunk_motore`; la demo legge `chunk` con `RecuperoPostgres`.
  Decide chi mantiene il progetto dopo la chiusura della fermata 5
  (CLAUDE.md, "Mai": nella demo solo con il suo via esplicito).
  (07/12/2026) La fermata 5 è chiusa, con un limite dichiarato: la
  decisione resta aperta.

## Decisioni prese

- (14/12/2026) **Perimetro dei bandi**: tutti i richiedenti (comuni e
  Unioni, imprese, terzo settore, scuole come tipo a sé, persone singole),
  solo bandi e fondi con una domanda; fuori gare, concorsi, riparti senza
  domanda, graduatorie, notizie, borse di studio, premi, selezioni di
  volontari, bonus senza bando; il fuori bando si annota a parte; una
  fonte vale se è utile a un richiedente della Toscana. Testo in
  `CLAUDE.md`, "Principi del progetto". Il robots.txt del Ministero del
  Lavoro, che esclude per nome gli agenti di Anthropic, vale quando a
  leggere è Claude Code (lettore autonomo: decisione aperta, indice riga
  182). Censimento: `docs/censimento-fonti-ministeri.md`.
- **Si acquisiscono tutti i bandi**, anche quelli per i privati, con i tipi di
  beneficiari e le condizioni. Si filtra al momento della domanda.
- **Lo stato di un bando si calcola dalla scadenza**, mai dall'etichetta del
  sito.
- **I bandi scaduti non si cancellano**: servono a riconoscere le proroghe, i
  bandi ricorrenti e a evitare di riestrarli.
- **Nessuna lettura automatica dei social**; i blocchi tecnici non si
  aggirano mai; i documenti pubblici dei bandi si scaricano anche dove il
  `robots.txt` li esclude, con misura (decisione del 05/12/2026, qui
  sotto). Testo di prima in `docs/fatto.md`, "Spostato dalla roadmap il 5
  dicembre 2026".
- **Apify rimandato**: le fonti attuali sono HTML leggibile. Si rivaluta solo
  se una fonte necessaria non lo è.
- **Smistamento con un secondo modello rimandato**: il risparmio è piccolo
  rispetto alla complessità.
- **Repository pubblico** come portfolio. Nessun dato di persone entra mai nel
  repository: email, ricerche e documenti degli utenti stanno su Supabase.
- **La combinazione di bandi non la decide il sistema**: mostra la clausola di
  cumulabilità di ciascuno, la valutazione resta a chi segue la domanda.
- **ANCI Toscana e le altre fonti di scoperta segnalano, non sono fonti**:
  i dati si prendono dalla pagina ufficiale dell'ente; le schede ANCI non
  si salvano e non si citano.
- **Router: la strategia si sceglie dopo la simulazione senza modello**
  (passo 3), non a maggioranza per principio (18/11/2026).
- **BURT: solo Parte III e supplementi, dal sommario**; mai la Parte IV,
  che contiene dati personali (18/11/2026).
- **Misure su archivio congelato e data fissa** (2026-11-16), passo 0
  (18/11/2026).
- **Baseline in tre registrazioni** delle 55 domande (18/11/2026).
- **Il passo 4 viene prima del passo 3** (18/11/2026).
- **La nuova baseline si registra dopo il passo 19** e prima dei passi
  che cambiano le risposte: la regola delle misure vieta di aggiungere
  documenti durante un ciclo, e i passi 17, 19, 2b, 4 e 3 non chiamano
  il modello (19/11/2026).
- **Gli avvisi dei bandi restano nel Chroma locale finché il passo 19d
  non passa**: su Postgres, cioè nell'app online, entrano solo dopo
  (20/11/2026).
  Nota del 03/12/2026: superata dalla decisione delle 14:44 dello stesso
  giorno (voce "Fermata 5 ora, su un'app di prova" qui sotto). Gli avvisi
  vanno su Postgres solo nella tabella `chunk_motore`, letta dall'app di
  prova; la tabella `chunk` della demo resta senza (CLAUDE.md, "Mai";
  `docs/piano-fermata-5.md`, sezione 0).
- **I link del catalogo Incentivi Italia alla banca dati del BURT non
  entrano tra i bandi**: vanno in `scansioni` come da verificare, anche
  per incentivi-5013 e incentivi-3373. Dettaglio in `coda.md`, "Pulizia
  dei dati" (19/11/2026).
- **Disegno dell'app** (22/11/2026, da chi mantiene il progetto; non si
  costruisce ora): prima parte in tre passi, errori gravi e tollerabili,
  traguardo 85-90%. Dettaglio in `coda.md`, "Disegno dell'app (22/11/2026)".
- **Configurazione degli avvisi: c-LR tutte** (23/11/2026, decisione 1
  della regola di conferma). Numero da citare: 77 su 98 (78,6%), B, k=10,
  metà di controllo (`coda.md`, "Passo 19d", punto 13, voce 20). La
  decisione 2 dello stesso giorno (avvisi in produzione solo con il
  filtro per bando e il "non lo trovo") è ribaltata il 03/12/2026, voce
  qui sotto; il testo di prima è in `docs/fatto.md`, "Spostato dalla
  roadmap il 3 dicembre 2026".
- **Progetto in due macro parti** (23/11/2026): la prima è l'app
  attuale, in tre passi; la seconda è l'area privata, scritta come
  direzione e non come passi numerati. Dettaglio in `coda.md`, "Disegno
  dell'app (22/11/2026)", aggiunte del 23/11.
- **19e intero, senza scadenza** (25/11/2026): la chiamata di dicembre
  raccoglie informazioni; l'app da far provare al consulente pilota è
  per gennaio-febbraio 2027. Motore online: un solo motore, due archivi
  (Postgres come archivio, ricerca in memoria con lo stesso codice del
  locale), provvisorio fino al taglio a livelli o a qualche migliaio di
  frammenti. Contesti scritti dal modello su Postgres, solo per cercare.
  Filtro solo con un bando trovato per nome. Nessun avviso e nessun
  contesto nuovo prima del taglio a livelli. Elenco completo in
  `docs/piano-19e.md`, "Decisioni del 25/11/2026".
  Nota del 10/12/2026: per i bandi **aperti** il divieto di avvisi e
  contesti nuovi prima del taglio a livelli cade (voce del 10/12/2026 qui
  sotto); per gli altri resta.
- **Fermata 5 ora, su un'app di prova; ordine nuovo e regole di lavoro**
  (03/12/2026, ore 14:44, da chi mantiene il progetto). Ribalta la
  decisione 2 del 23/11 ("gli avvisi vanno in produzione solo con il 'non
  lo trovo'"): la fermata 5 si fa ora, su un'app di prova separata dalla
  demo; la fermata 4 resta aperta, dichiarata come limite noto. Motivo: la
  prova online (memoria, rete, Supabase con gli avvisi) è il rischio
  tecnico più grosso rimasto ed era per ultima; quattro giorni di
  rifinitura del testo delle istruzioni non hanno cambiato l'app. Ordine
  nuovo in "Ordine dei passi". Regole di lavoro nuove:
  a. lettori solo prima di una consegna, mai per una singola modifica;
  b. una prova si lancia solo se è scritto prima quale decisione segue da
     ogni esito;
  c. un'idea nuova va in coda e nell'indice
     (`docs/modifiche-in-attesa.md`), non in un giro, finché il passo in
     corso non è chiuso;
  d. tetto di giri per passo, deciso all'inizio; fermata 5: 4 giri,
     compreso il giro 5.0.
  Regola di chiusura della fermata 5: `docs/piano-19e.md`, correzione a,
  punto 7, voce del 03/12/2026.
- **Lettura dei siti** (05/12/2026, da chi mantiene il progetto; conferma
  e precisa la decisione del 19/11/2026, che non aveva una firma):
  - i documenti pubblici dei bandi (avvisi, allegati, proroghe) si
    scaricano anche dove il robots.txt li esclude, quando la pagina del
    bando è consentita. Con misura: ogni file una volta sola, pause tra
    le richieste, intestazione che dichiara il progetto, ogni caso
    annotato nel registro. Mai un uso che pesi sul sito. Motivo: sono
    informazioni pubbliche, e senza l'app perde la sua utilità;
  - i blocchi tecnici non si aggirano mai: captcha, accessi con
    credenziali o iscrizione, limiti di frequenza, pagine che respingono
    i programmi. Se un sito blocca, ci si ferma e lo si riporta a chi
    mantiene il progetto;
  - dove c'è un blocco si valutano canali alternativi leciti: newsletter
    a cui chi mantiene il progetto si iscrive, dati aperti, richiesta
    all'ente, scarico a mano dalla pagina ufficiale;
  - nessuna lettura automatica dei social;
  - l'eccezione del 19/11/2026 per i 7 file del Credito Sportivo è
    autorizzata da chi mantiene il progetto; i file restano.
  Stessa regola in CLAUDE.md, "Lettura dei siti".
- **Verso la demo** (10/12/2026, da chi mantiene il progetto):
  - il miglioramento verrà soprattutto dalle segnalazioni di chi userà la
    demo su casi reali; il lavoro è portarla in condizione di essere
    usata (più bandi con il documento, più fonti, segnalazioni che
    funzionano); nessun grande insieme di domande controllato a mano: le
    domande vere arriveranno dal registro del passo 20;
  - una possibile collaborazione con un ente esterno (fonti, storico di
    bandi, domande reali) si prepara come se fosse aperta, ma nessun
    passo la aspetta;
  - il passo delle tre voci è rimandato (prova a secco: 4 domande su 43
    con zero voci, nessuna cerca bandi);
  - gli avvisi dei bandi **aperti** entrano nell'archivio dell'app di
    prova con il taglio di oggi: per questi cade la decisione 6 del
    25/11/2026; quando il taglio cambierà, si ricaricano;
  - i bandi vecchi e scaduti vanno solo in un corpo di prova separato,
    fuori dal repository, mai Postgres, mai mostrati agli utenti;
  - il controllo a mano si fa dove l'app cita pagina e documento;
  - quando ci sarà il server, l'app ufficiale si costruisce da `main` con
    motore nuovo, avvisi, selezione e salvataggio accesi, e il doppio
    binario finisce; fino ad allora app di prova e demo restano come
    sono.
  Piano: `docs/piano-verso-la-demo.md` (PROPOSTA da approvare).
  (10/12/2026) Approvato con le decisioni V1-V17 (sezione "Decisioni sul
  piano del 10/12/2026"); piano del carico in A.9, da approvare.
