# Piano della tappa 7 del 19e: scelta e selezione dei bandi

Scritto il 05/12/2026 come proposta da approvare: nessun codice, nessun
test nuovo, nessuna chiamata al modello, nessuna rete, nessun Postgres.
Approvato da chi mantiene il progetto il 05/12 e il 07/12/2026 (sezione
"Decisioni" qui sotto). Punto 2 dell'ordine di lavoro del 03/12/2026
(`docs/roadmap.md`, "Ordine dei passi"); righe 8 e 11 di
`docs/modifiche-in-attesa.md`. Quando è stato scritto la fermata 5 era
ancora aperta (giro 5.3 il 06/12); è chiusa dal 07/12/2026.

## Decisioni di chi mantiene il progetto (05/12 e 07/12/2026)

1. Il piano è approvato, con le due fette A e B.
2. D1-D12 (sezione 9) sono approvate secondo le raccomandazioni.
3. Massimo di bandi selezionati: 3 per ora, nella costante
   `MASSIMO_BANDI_SELEZIONATI` di `src/config.py`. Più bandi vogliono dire
   più testo al modello, quindi più costo e più tempo.
4. Le differenze tra bandi simili sono un requisito: titoli con le parole
   diverse in evidenza e campi diversi, scritti dal codice con le fonti;
   nessuna frase del modello, nessuna indicazione su quale convenga (D10).
5. Tetto: **4 giri** (i 3 previsti più 1 di margine). Sostituisce C7.
6. La proposta alternativa della sezione 10 resta la prima modifica dopo
   la tappa, se M3 dice che il riquadro compare spesso.
7. La fermata 5 è chiusa dal 07/12/2026: D11 è soddisfatta.
8. Corretta la svista della sezione 1: con 2 o 3 bandi il testo di oggi è
   "ecco il dettaglio di tutti"; "nessuno è stato scelto" compare solo
   oltre 3.
9. Da guardare al giro 3 (nessuna modifica ora): con più bandi scelti di
   cui solo alcuni hanno avvisi non si filtra (D7), e nei frammenti
   possono entrare quelli di altri bandi.

### Decisioni del 07/12 e del 09/12/2026 (giro 2)

10. **Caso misto.** Se una chiamata `dettaglio_bando` trova per nome un
    bando e non dà candidati, `candidati_della_domanda` restituisce `()`
    anche se un'altra chiamata dà dei candidati: la domanda nomina già un
    bando preciso. Il 07/12 la regola valeva per il bando per nome senza
    gemelli; il 09/12 è allargata a ogni bando per nome senza candidati,
    quindi anche a quello con gemelli oltre il massimo. Il bando per nome
    con gemelli entro il massimo resta un candidato. Test:
    `test_caso_misto_un_bando_per_nome_senza_candidati_toglie_il_riquadro`.
11. **Correzione A su D5.** Verifica del 09/12/2026, senza modello: con la
    `prepara` vera, un router che trova per nome PMI_50 (gemello PMI_EU)
    e la scelta di PMI_EU dal riquadro, D5 scattava, la scelta era
    ignorata, la richiesta al modello era identica alla prima e il
    riquadro si sarebbe riaperto. Nessun test del giro 1 fissava questo
    comportamento. Correzione: la chiamata dal riquadro porta anche i
    bandi proposti, `{"domanda", "bandi_scelti": (B,), "proposti": (A,
    B)}`, e `selezione_ignorata(esiti, scelti, proposti=())` non conta un
    bando per nome che sta tra i proposti. Con `proposti` vuoto la regola
    è quella di prima; con un terzo bando fuori dai proposti D5 scatta
    ancora. In `prepara` cambia solo la lettura di `proposti` e il
    passaggio a `selezione_ignorata`. La correzione B (D5 che non conta i
    gemelli di un bando scelto) è scartata: varrebbe per ogni domanda, e
    nella fetta B chi nomina un bando ne riceverebbe un altro, contro D5.
12. **Il riuso della decisione del router** nella chiamata dal riquadro
    (oggi il router si richiama e può decidere diversamente) non entra
    nella tappa: `docs/coda.md`, "Tappa 7, giro 2 (09/12/2026)", voce 1;
    `docs/modifiche-in-attesa.md`, riga 87.
13. **Pagina.** `mostra_esito` estratta da `main` (righe spostate senza
    cambiarle); il clic su un bando invoca con `proposti` uguale ai
    candidati della proposta; il riquadro non si riapre su una proposta
    già "scelto" o "nessuno", anche se l'esito riporta dei candidati; se
    dopo la scelta l'esito ha `selezione_ignorata`, al posto di "Risposta
    sul bando" la riga "La domanda nomina per nome un altro bando: la
    risposta è su quel bando, non su quello scelto.".
14. **"Chiedi" e la selezione.** Nella fetta A "Chiedi" svuota tutta
    `selezione_bandi`. **Nel giro 3 (fetta B) dovrà svuotare solo la
    proposta**, perché i selezionati restano tra una domanda e l'altra
    (sezione 2).

### Decisioni del 09/12/2026 (giro 3)

15. **Tasti accanto ai bandi citati (punto a).** `mostra_esito` e
    `mostra_bandi_citati` prendono un parametro facoltativo,
    `tasto_del_bando`; il percorso spento le chiama senza argomenti, come
    prima, e T11 resta verde senza modifiche. Scartato un secondo elenco
    dei bandi citati disegnato dopo `mostra_esito`: titoli ripetuti e
    lontani dai bandi citati.
16. **Scelta dal riquadro con la selezione piena (punto b).** La chiamata
    parte come nella fetta A, con il solo bando scelto e i proposti; il
    bando non entra tra i selezionati e il riquadro dei selezionati
    mostra la riga D3. Scartati: il bando scelto al posto del più vecchio
    (cambia in silenzio la selezione dell'utente) e il riquadro nascosto a
    selezione piena. **Riquadro della fetta A con dei selezionati**:
    compare solo quando la selezione è ignorata per D5 e il bando nominato
    ha gemelli (con la selezione applicata `prepara` non dà candidati); la
    chiamata dal riquadro porta il solo bando scelto e i proposti, senza i
    selezionati, come vuole D5; poi il bando scelto entra tra i selezionati
    se c'è posto (D2).
17. **"Casella" diventa "tasto".** Accanto a ogni bando citato un tasto
    "Seleziona" o, se è già selezionato, "Selezionato · Togli". Motivo:
    una casella ha uno stato suo in Streamlit, che andrebbe riallineato
    alla selezione a ogni "Togli" o "Togli tutti"; con un tasto l'unica
    fonte è la `Selezione` in sessione. A tetto raggiunto "Seleziona" è
    spento (con la riga D3 come suggerimento sul tasto) e la riga D3 sta
    nel riquadro dei selezionati, dove si toglie un bando; così vale anche
    per la decisione 16, quando il bando scelto non è tra i citati. Dove il
    piano dice "casella" (sezione 1, fetta B; sezione 5, T15) si legga
    "tasto".
18. **Più bandi scelti e solo alcuni con avvisi (decisione 9, punto c).**
    Resoconto dal codice (`src/chains/rag.py`, ramo di `prepara` con
    `applicati`): i DATI hanno un `dettaglio_bando` per id per ciascun
    bando scelto, completi; `filtro_dei_scelti` dà l'insieme vuoto, quindi
    i frammenti vengono dalla ricerca generale su tutto l'archivio, con la
    domanda com'è (per D8 anche se il router aveva detto di non cercare);
    il bando con avvisi può non avere nessun frammento, e ne entrano di
    altri bandi. Lo stesso senza motore (la demo), anche con un bando
    solo. La pagina lo diceva solo con "N frammenti documentali". Da
    questo giro, senza toccare `prepara`: se l'esito ha `bandi_scelti` non
    vuoto e `filtro_bando` vuoto (`None`), sotto la riga in testa alla
    risposta la pagina scrive "I documenti non sono stati ristretti ai
    bandi scelti: i frammenti vengono da tutto l'archivio e possono
    riguardare altri bandi. I dati dei bandi sono quelli dei bandi
    scelti." Vale per la fetta B, per la scelta singola della fetta A e
    dove non c'è il motore. In coda (`docs/coda.md`, "Tappa 7, giro 3",
    voci 4 e 5): dire quale bando non ha avvisi; il filtro sui soli bandi
    con avvisi più la ricerca generale per gli altri.
19. **Scelte di realizzazione del giro, dichiarate.** "Chiedi" senza
    selezionati passa alla catena la domanda come stringa, come prima
    (confine C4: la richiesta resta identica); con dei selezionati
    `{"domanda", "bandi_scelti"}`, senza proposti. La riga in testa alla
    risposta dipende da dove nasce la chiamata, segnata in sessione
    (`provenienza_esito`): dal riquadro le righe della fetta A; da
    "Chiedi" con dei selezionati "Risposta sui bandi selezionati: …" o la
    riga D5 della fetta B. Il riquadro dei selezionati sta sotto la
    casella della domanda, prima di "Chiedi", e non usa `st.info`. Al
    cambio di ente la riga D4 compare una volta, nel giro in cui il
    cambio si vede, e solo se c'erano bandi selezionati.

### Decisioni del 10/12/2026 (giro 4)

Dopo l'accensione sull'app di prova del 10/12 (sezione 12, giro 4),
sette ritocchi e una riga corretta, tutti solo a interruttore acceso.

20. **Cambio di ente: la selezione resta. Sostituisce D4.** Motivo: chi
    segue più enti vuole sapere se lo stesso bando vale per un altro
    ente. Al cambio di ente i selezionati restano e il campo `ente` della
    `Selezione` prende l'ente nuovo (`aggiorna_ente` in `app/app.py`, al
    posto di `svuota_al_cambio_di_ente`); compare una volta la riga "Hai
    cambiato ente: i bandi selezionati restano. Le prossime risposte
    valgono per <nome dell'ente>.", solo se c'erano bandi selezionati. La
    risposta a video, che era per l'ente di prima, sparisce come prima, e
    con lei la proposta aperta. Ogni esito continua a portare i bandi
    scelti usati per quella risposta: il passo 20 salverà coppie
    ente-bandi coerenti. Il nome dell'ente lo passa `main` a
    `pagina_con_selezione`.
21. **Grammatica nelle differenze.** Il valore mancante è accordato al
    campo (`NON_INDICATO` in `src/selezione_bandi.py`): contributo
    massimo "non indicato"; scadenza, dotazione e percentuale "non
    indicata".
22. **Riga dei documenti non ristretti, in parole semplici.** Il testo
    della decisione 18 diventa "Di almeno uno dei bandi scelti non abbiamo
    in archivio il testo dell'avviso: la risposta usa i dati della scheda
    del bando e può citare documenti di altri bandi." Resta una
    didascalia, con la stessa condizione. La condizione è da dividere in
    due quando la demo passerà al motore nuovo (`docs/coda.md`, "Tappa 7,
    giro 4 (10/12/2026)", voce 6).
23. **Riga sopra i tasti accanto ai bandi citati**: "Puoi selezionare
    fino a 3 bandi: le domande successive varranno solo per quelli.", con
    il numero da `MASSIMO_BANDI_SELEZIONATI`. Compare subito sotto "Bandi
    citati", solo se almeno un bando citato ha il suo tasto.
24. **Bandi selezionati nella barra laterale.** Il riquadro "Bandi
    selezionati (n di 3)" con "Togli" e "Togli tutti" sta nella barra
    laterale, subito sotto il menu dell'ente, sempre visibile quando non è
    vuoto; sotto la casella della domanda resta una riga sola, "Le
    prossime domande valgono per n bandi selezionati" (al singolare con un
    bando), perché sul telefono la barra laterale è chiusa. La barra si
    disegna prima della casella della domanda: la selezione cambia solo
    nei richiami dei tasti (Seleziona, Togli, Togli tutti, scelta dal
    riquadro), che Streamlit esegue prima di rieseguire la pagina, quindi
    quando la barra si disegna è già aggiornata. "Chiedi" non cambia i
    bandi; il cambio di ente cambia solo il campo `ente`, che la barra
    non mostra. Le chiavi dei tasti restano quelle del giro 3. Sostituisce
    la frase della decisione 19 "Il riquadro dei selezionati sta sotto la
    casella della domanda".
25. **Stato dei candidati nel riquadro della scelta.** Sotto il titolo di
    ogni bando proposto, "stato: ...", calcolato da
    `stato_del_candidato` in `src/selezione_bandi.py` con le sole regole
    di `interrogazioni_bandi.py`, che non cambia: sospeso del tutto
    (`sospeso_del_tutto`) → "sospeso"; scaduto (`scaduto`) → "scaduto il
    ..."; con più date, lo stato delle finestre (`stato_finestre`); a
    sportello, lo stato dello sportello come in `dettaglio_bando`
    (`stato_sportello`, con "pubblicato da oltre 2 anni: probabilmente
    esaurito" se vale); senza scadenza e non a sportello (`senza_scadenza`)
    → "scadenza non indicata"; altrimenti "aperto". Nessuna frase del
    modello. Motivo: il riquadro ha proposto alla pari un bando
    "probabilmente esaurito".
26. **"Dati numerici" richiudibile.** A interruttore acceso è un riquadro
    richiudibile, chiuso in partenza; a interruttore spento resta com'era,
    sempre aperto: la demo non cambia.
27. **Riga del tetto con il numero della costante.** "Al massimo tre
    bandi: ..." diventa "Al massimo 3 bandi: togline uno per aggiungerne
    un altro", con il numero da `MASSIMO_BANDI_SELEZIONATI`, come la riga
    della decisione 23.

Fonti lette: `docs/piano-19e.md` (tappa 7 con le note del 28/11 e del
30/11; tappa 6b; sezione 5, punto 2; "Decisioni del 25/11/2026", punto 4);
`docs/piano-fermata-2.md` (sezioni 1, 2, 13, 13.3, 13.4, 13.8);
`docs/coda.md` ("Domanda vaga e bandi selezionati, tappa 7 (30/11/2026)";
"Tasto di segnalazione sulla risposta", voci del 28/11, 30/11 e 03/12);
`docs/modifiche-in-attesa.md` (punti 2 e 3); `docs/roadmap.md` ("Stato",
"Principi dell'architettura della risposta", "Ordine dei passi");
il codice di `app/app.py`, `src/chains/rag.py`, `src/chains/router.py`,
`src/config.py`, `src/database/interrogazioni_bandi.py`
(`dettaglio_bando`, `trova_bandi_con_passo`, `gemelli_per_titolo`,
`RigheBandi.numera`), `src/database/modelli.py`, `tests/test_fermata_5.py`
e `tests/test_pagina_app.py` (come sono fatti i test con AppTest).
Una sola lettura dei dati: SQLite in sola lettura, le 17 coppie di gemelli
per titolo e i campi di due coppie (sezione 4).

## 0. Confini già decisi

Dalla consegna del 05/12/2026, si applicano e non si discutono:

- **C1.** Dentro: la scelta tra bandi candidati e lo stato dei bandi
  selezionati nella sessione. Fuori: la domanda vaga con le tre voci
  (passo 25) e il salvataggio delle domande con i tasti di giudizio
  (passo 20).
- **C2.** Lo stato dei selezionati si progetta una volta sola e serve
  anche al passo 20 e alla scelta tra gemelli.
- **C3.** Un filtro su un bando gemello solo se l'utente ha scelto quel
  bando; mai su un candidato non scelto; senza scelta
  `FILTRO_SUI_GEMELLI` resta spento.
- **C4.** `ISTRUZIONI` e `ISTRUZIONI_ROUTER` non cambiano (impronta
  `03472bc0`). Senza bandi selezionati la richiesta al modello è identica
  byte per byte a quella di oggi, provato senza modello.
- **C5.** Tutto dietro un interruttore in `src/config.py`, spento su
  `main`, acceso solo sul ramo di prova. Spento, l'app è identica a oggi.
- **C6.** Chiusura solo meccanica: test dell'interfaccia e confronto delle
  richieste. Nessun lettore (regola a).
- **C7.** Tetto: 3 giri di codice. Portato a 4 giri dalla decisione 5
  del 07/12/2026.

Delle righe del punto 2 di `docs/modifiche-in-attesa.md` la tappa copre
la 8 (selezione, filtro sul bando scelto, scelta tra gemelli) e la 11
(filtro sui gemelli con la scelta dell'utente). Non copre la 9 (domanda
vaga, fuori per C1), la 10 ("questo bando no", decisione D9) e la 12
(apistici: è una scelta **dentro** un bando, tra le sue azioni, non tra
bandi).

## 1. Le due fette

Un solo interruttore nuovo, `SELEZIONE_BANDI = False` in `src/config.py`.
`FILTRO_SUI_GEMELLI` **non** si accende mai, nemmeno sul ramo: il filtro
sul bando scelto è un percorso a parte (sezione 3), che restringe al solo
bando scelto e non alla coppia. Così il test esistente
`test_interruttori_del_ramo_spenti_su_main`, che vuole
`FILTRO_SUI_GEMELLI` spento ovunque, resta com'è.

### Fetta A. Scelta tra candidati (consegnabile da sola)

**Che cosa vede l'utente, passo per passo.**

1. Scrive una domanda e preme "Chiedi", come oggi. Per esempio: "Il bando
   Pmi copre le commissioni di garanzia?".
2. Riceve la risposta come oggi: senza filtro, cercando in tutto
   l'archivio (sui gemelli è il comportamento deciso il 30/11, 13.8).
3. Se la ricerca per nome ha dato due o tre bandi, sopra la risposta
   compare un riquadro: "La domanda può riferirsi a più bandi. Vuoi la
   risposta su uno solo?". Per ogni bando: il titolo intero, le parole che
   lo distinguono dall'altro in grassetto, le differenze dei dati (per
   esempio scadenza o dotazione), il collegamento alla pagina. In fondo un
   tasto per bando e il tasto "Nessuno di questi".
4. Se preme un bando, l'app rifà la stessa domanda solo su quel bando. La
   risposta nuova prende il posto della prima, con in testa "Risposta sul
   bando: <titolo>".
5. Se preme "Nessuno di questi", il riquadro si chiude e resta la prima
   risposta.
6. La scelta vale per quella domanda. La domanda successiva riparte come
   oggi (con la fetta B, la scelta entra anche tra i selezionati: D2).

**Quando compare il riquadro** (funzione pura `candidati_della_domanda`,
sezione 3):
- `dettaglio_bando` ha trovato due o tre bandi con uno dei tre passi del
  titolo (identificativo, testo intero, parole simili), di natura "bando":
  oggi il testo "Più bandi corrispondono a … ecco il dettaglio di tutti"
  ("nessuno è stato scelto" compare solo oltre tre bandi, con l'elenco
  breve; correzione della decisione 8 del 07/12/2026);
- oppure ha trovato un bando per nome (`bando_per_nome`) che ha gemelli
  per titolo: il riquadro propone il bando trovato e i suoi gemelli
  diretti (quelli di `gemelli_per_titolo`, gli stessi del filtro della
  fermata 2);
- mai con un bando solo senza gemelli, mai con più di tre bandi (l'elenco
  breve), mai con i candidati del ripiego o del testo dei beneficiari
  (decisione D1).
- (09/12/2026) mai se una chiamata trova per nome un bando che non dà
  candidati, anche se un'altra ne dà (caso misto, decisione 10).

**File.**
- `src/config.py`: `SELEZIONE_BANDI = False`, con il commento.
- `src/database/modelli.py`: `Risultato` ha un campo in più,
  `bandi_per_titolo: tuple[str, ...] = ()`, come `bando_per_nome`: non fa
  parte del testo e il modello non lo vede.
- `src/database/interrogazioni_bandi.py`: `dettaglio_bando` riempie
  `bandi_per_titolo` con gli id quando un passo del titolo trova due o tre
  bandi. Testo, `trovato`, fonti e voci restano identici.
- `src/selezione_bandi.py` (nuovo): le funzioni pure della tappa:
  `candidati_della_domanda(esiti, gemelli_di)`, `differenze(conn, ids)`,
  e lo stato (`Selezione`, sezione 2). Nessuna dipendenza da Streamlit,
  così si prova senza pagina.
- `src/chains/rag.py`: `prepara` accetta, oltre alla stringa di oggi, un
  dizionario `{"domanda": …, "bandi_scelti": (…)}`; con la stringa, o con
  `bandi_scelti` vuoto, fa esattamente quello che fa oggi. Con dei bandi
  scelti: dati e filtro come nella sezione 3. L'esito ha due chiavi in
  più, `bandi_scelti` e `candidati`, **solo** a interruttore acceso.
- `app/app.py`: a interruttore acceso, l'ultimo esito sta nello stato di
  sessione e la pagina lo ridisegna a ogni riesecuzione (sezione 8); il
  riquadro della scelta; la riga "Risposta sul bando". A interruttore
  spento, nessuna riga del percorso di oggi cambia.
- Test: sezione 5.

**Giri: 2.** Giro 1: `src/` (campo, candidati, differenze, ramo di
`prepara`) con i test senza pagina e il confronto delle richieste (M1).
Giro 2: `app/app.py` con i test AppTest (M2) e il conteggio sulle
decisioni salvate (M3).

### Fetta B. Selezione da un elenco

**Che cosa vede l'utente, passo per passo.**

1. Chiede, per esempio, "Quali bandi può usare il nostro comune per la
   palestra?". La risposta elenca alcuni bandi; sotto, come oggi, "Bandi
   citati".
2. Accanto a ogni bando citato c'è una casella "Seleziona". (09/12/2026:
   un tasto, non una casella; decisione 17.)
3. Ne spunta due. In cima alla pagina, sotto la casella della domanda,
   compare il riquadro "Bandi selezionati (2 di 3)": i due titoli, un
   tasto "Togli" per ciascuno e un tasto "Togli tutti", e la riga "Le
   prossime domande valgono per questi bandi".
4. Chiede "Chi può presentare la domanda?". La risposta vale per i due
   bandi selezionati, con in testa "Risposta sui bandi selezionati: …".
5. I bandi restano selezionati per le domande successive finché l'utente
   non li toglie, non cambia ente nel menu (D4) o non ricarica la pagina.
6. Con tre bandi selezionati le altre caselle sono spente, con la riga
   "Al massimo tre bandi: togline uno per aggiungerne un altro" (D3).
7. Se una domanda nomina per nome un altro bando, quella domanda vale per
   il bando nominato, con la riga "Questa domanda nomina un altro bando:
   la risposta è su quello. I selezionati restano" (D5).

**File.**
- `src/database/modelli.py`: `VoceBando` ha il campo `id_bando: str = ""`
  (oggi ha titolo e url, non l'id). Non entra nel testo per il modello.
- `src/database/interrogazioni_bandi.py`: `RigheBandi.numera` riempie
  `id_bando` dalla riga, che lo ha già.
- `src/selezione_bandi.py`: aggiungere e togliere dalla selezione, con il
  tetto.
- `app/app.py`: caselle accanto ai bandi citati, riquadro dei selezionati,
  svuotamento al cambio di ente, riga "Risposta sui bandi selezionati".
- `src/chains/rag.py`: niente di nuovo rispetto alla fetta A (stesso
  ramo di `prepara`, con più bandi), salvo la regola D5.

**Giri: 1.** Riusa stato, ramo della catena e test della fetta A.

**Totale: 3 giri, uguale al tetto C7.** Nessun margine: se la fetta A ne
prende 3, la fetta B non si fa in questa tappa e chi mantiene il progetto
decide (regola d). Con la decisione 5 del 07/12/2026 il tetto è 4 giri: i
3 previsti più 1 di margine.

## 2. Lo stato

**Che cosa contiene.** Un oggetto `Selezione` in
`st.session_state["selezione_bandi"]`, scritto in `src/selezione_bandi.py`:

| campo | che cosa | a che cosa serve |
|---|---|---|
| `ente` | il codice dell'ente del menu quando la selezione è nata | svuotare al cambio di ente |
| `bandi` | tupla di id, in ordine di selezione, al massimo 3 | la catena, il riquadro, il passo 20 |
| `origine` | per ogni id: "scelta tra candidati" o "elenco" | il passo 20 (da dove nasce il segnale) |
| `proposta` | l'ultima scelta proposta: domanda, id proposti, esito ("scelto", "nessuno", "aperta") | rifare la domanda; il passo 20 salva anche il rifiuto ("nessuno di questi" è un segnale, voce del 30/11 sulla selezione) |

Solo id: titoli, scadenze e stato si rileggono da SQLite a ogni disegno,
così lo stato non porta dati vecchi e non porta testo libero dell'utente
oltre alla domanda della proposta aperta.

Accanto, sempre in sessione, `ultimo_esito` (sezione 8): non è stato dei
selezionati, ma senza di esso la risposta sparisce al primo clic.

**Dove vive.** Solo nella sessione del browser (`st.session_state`), mai
nella catena: la catena è in `st.cache_resource` ed è condivisa da tutti
gli utenti dello stesso ente, quindi i bandi scelti le arrivano come
argomento di ogni chiamata (`invoke({"domanda", "bandi_scelti"})`) e lei
resta senza memoria. Niente database e niente file: il salvataggio è il
passo 20.

**Quando si svuota.** Tasto "Togli" o "Togli tutti"; cambio di ente nel
menu (D4; dal giro 4 non più: decisione 20); nuova sessione (ricarica della pagina, sessione scaduta). Nella
fetta A da sola, la scelta si consuma con la domanda rifatta.

**Come l'utente lo vede e lo toglie.** (Dal giro 4 il riquadro sta
nella barra laterale e sotto la casella resta una riga: decisione 24.)
Il riquadro "Bandi selezionati"
sta sotto la casella della domanda, sempre visibile quando non è vuoto,
così chi scrive la domanda sa a quali bandi varrà. Ogni bando ha "Togli";
in fondo "Togli tutti".

**Cambio di ente.** I bandi non dipendono dall'ente, ma le interrogazioni
per ente, il profilo e l'ammissibilità sì; e il passo 20 deve salvare
coppie ente-selezione coerenti. Proposta: si svuota, con la riga "Hai
cambiato ente: la selezione dei bandi è stata tolta" (D4). Sostituita dal
giro 4 (decisione 20): la selezione resta e prende l'ente nuovo; la
coerenza ente-bandi per il passo 20 la dà ogni esito, che porta i bandi
scelti usati per quella risposta.

**Che cosa ne prende il passo 20 (C2).** Ogni esito, a interruttore
acceso, porta `bandi_scelti` (gli id usati per quella risposta, vuoto se
nessuno) e `candidati` (gli id proposti nel riquadro, se c'era). Il passo
20 salva queste due chiavi con la domanda; l'identificativo di sessione
casuale è del passo 20, non di questa tappa.

## 3. Dal bando scelto al recupero e ai dati

**Che cosa si riusa della fermata 2.**
- `recupera_nel_bando(motore, riordino, domanda, id_bandi, titoli, k)` di
  `src/chains/rag.py`, così com'è: accetta già un insieme di bandi
  (`cerca_nei_bandi` del motore, nato per la coppia nella 2.2), ripulisce
  la domanda dalle parole dei titoli e riordina. È il percorso B misurato
  (77 su 98 con un bando solo).
- `titoli_dei_bandi` e i bandi con avvisi del motore (`bandi_con_avvisi`).
- La condizione della decisione 4 del 28/11: il filtro agisce solo con
  `ORDINE_C_LR`, `FILTRO_PER_BANDO` e un motore. Altrimenti la scelta
  porta solo i dati (sotto), e lo si scrive nel registro alla costruzione
  della catena, come oggi per `FILTRO_PER_BANDO`. Quindi sulla demo
  (Postgres senza motore) la tappa non filtra: ha senso sull'app di prova.

**Che cosa è nuovo, in `prepara`, solo con `bandi_scelti` non vuoto.**
1. Il router si chiama come oggi, con la domanda com'è: nessuna parola
   aggiunta, `ISTRUZIONI_ROUTER` invariata.
2. **Regola D5**: se una chiamata `dettaglio_bando` del router dà un
   `bando_per_nome` fuori dalla selezione, la selezione non vale per questa
   domanda: si segue il percorso di oggi e l'esito lo segna.
3. Altrimenti le chiamate `dettaglio_bando` del router si tolgono dagli
   esiti e al loro posto il programma esegue `dettaglio_bando` con l'id
   di ciascun bando scelto (passo dell'identificativo esatto: un bando,
   nessuna ambiguità). Il blocco ha lo stesso nome e la stessa forma di
   oggi (`[Dn] interrogazione: dettaglio_bando | …`), quindi `ISTRUZIONI`
   non ha bisogno di sapere niente di nuovo. Le altre interrogazioni del
   router restano. Motivo: il bando lo indica il programma, non il
   modello, come il codice dell'ente; e i dati del gemello non scelto non
   arrivano al modello (n 3 era proprio il dato del gemello) (D6).
4. Il filtro dei frammenti è sui bandi scelti, con una funzione nuova e
   pura `filtro_dei_scelti(scelti, con_avvisi)`: tutti i bandi scelti
   hanno avvisi → filtro su tutti; altrimenti nessun filtro, ricerca in
   tutto come oggi (D7). `bando_del_filtro` e `FILTRO_SUI_GEMELLI` non si
   toccano: senza scelta il percorso dei gemelli resta quello del 30/11.
5. `decisione["documenti"]`: se il router dice di non cercare nei
   documenti, con dei bandi scelti si cerca lo stesso (le domande di
   dettaglio del secondo giro, "chi può presentare?", sono proprio quelle
   a cui servono i frammenti del bando) (D8).

**Più bandi selezionati insieme.** Stesso `recupera_nel_bando` sull'insieme:
i primi 10 frammenti tra tutti i bandi scelti, ordinati dal riordinatore.
Limite: un bando può prendere tutti e 10 i posti e un altro nessuno; i
dati strutturati di ciascuno arrivano comunque (punto 3). Su due gemelli
la coppia ha trovato meno della ricerca generale (39 contro 44 sul
controllo, 13.8); su due o tre bandi diversi nessuno l'ha misurato. Una
ripartizione per bando (k diviso per i bandi) sarebbe un percorso nuovo,
non misurato: in coda, non qui.

**Numero massimo: 3.** È il `MAX_DETTAGLI` di `dettaglio_bando` (oltre
tre bandi i dati diventano l'elenco breve), quindi i DATI non crescono
oltre ciò che il modello riceve già oggi; con k=10, tre bandi lasciano in
media tre frammenti a testa; la misura della coppia c'è solo per due (D3).

## 4. Come distinguere i gemelli nella domanda di scelta

**Quanto costa.** Poco, letto oggi sui dati (SQLite in sola lettura):

- I due Pmi: stessa scadenza (vuota, a sportello), stessi tipi di
  beneficiari; uno solo dei due ha una riga in `interventi_bando`. Li
  distinguono **le parole del titolo**: "commissioni di garanzia su
  finanziamenti fino 50 mila euro" contro "costi di garanzia su
  finanziamenti bancari EU-Blending". È proprio l'esempio dell'idea del
  28/11.
- Cultura e Sport Missione Comune: stessa scadenza, stessi beneficiari;
  li distinguono il titolo ("Cultura", "Sport"), la dotazione (5 milioni
  contro 42) e gli interventi (beni culturali contro impianti sportivi).
- Le 17 coppie dell'archivio sono in buona parte edizioni dello stesso
  bando in anni diversi (Tax credit 2024 e 2025, coproduzioni 2025 e
  2026): l'anno è nel titolo, e la scadenza le distingue.

**Proposta per la fetta A**, scritta dal codice, con le fonti:
1. il titolo intero, con in grassetto le parole che l'altro titolo non ha
   (le stesse parole normalizzate di `quota_titoli`);
2. i campi di `bandi` che differiscono tra i candidati, tra scadenza (con
   lo stato calcolato dalla scadenza), a sportello, dotazione, contributo
   massimo e percentuale; i campi uguali non si mostrano;
3. il collegamento alla pagina del bando (`url`), che è la fonte di quei
   campi.

Nessuna frase scritta dal modello, nessuna indicazione su quale convenga
(requisito del 30/11). Gli **interventi** che differiscono (utili per
Cultura e Sport) si rimandano: le descrizioni sono lunghe, vanno tagliate
e citate riga per riga, e per i Pmi non ci sono. Entrano dopo, con la
tabella "in cosa differiscono" dell'idea del 28/11 (D10).

## 5. I test

Tutti con il database in memoria di `tests/conftest.py`, catena e router
finti, nessun modello. Ogni test si vede fallire con la mutazione indicata
prima di dichiararlo (script delle mutazioni fuori dal repository, in
`..\dati-grezzi\prova\19e\tappa-7\`, come nella fermata 2). Nessun test
esistente si modifica; se uno dovesse cambiare, ci si ferma prima.

| # | test | che cosa protegge | mutazione che lo fa fallire |
|---|---|---|---|
| T1 | `SELEZIONE_BANDI` spento su `main` (test nuovo, non dentro `SPENTI_SU_MAIN`, per non modificare il test esistente) | C5 | interruttore a `True` |
| T2 | **confine C4**: router finto e modello finto che registrano le richieste; la stessa domanda passata come stringa, come `{"domanda": d}` e come `{"domanda": d, "bandi_scelti": ()}`, con l'interruttore spento e acceso: sei richieste al modello e sei al router identiche byte per byte, e uguali all'impronta registrata dal codice di oggi | C4, dentro il codice | `prepara` che aggiunge una riga ai DATI anche senza scelta; `bandi_scelti=()` trattato come una scelta |
| T3 | i test esistenti con impronta del percorso spento (`tests/test_fermata_5.py`, `RIFERIMENTO_SPENTO`) restano verdi senza modifiche | C5 | — (esistente) |
| T4 | `candidati_della_domanda`: due e tre bandi per titolo → candidati; bando per nome con gemelli → bando più gemelli diretti; un bando senza gemelli, più di tre bandi, ripiego, testo dei beneficiari → nessuno | quando compare il riquadro (sezione 1) | soglia `<= 3` cambiata; ripiego accettato |
| T5 | `dettaglio_bando`: `bandi_per_titolo` riempito con due o tre bandi del titolo, vuoto negli altri casi; testo, fonti, voci, `trovato` identici a prima | il modello non vede niente di nuovo | campo riempito con un passo del testo |
| T6 | **C3**: coppia dei Pmi, scelta di uno: filtro sul solo bando scelto, mai sull'altro; nessuna scelta: nessun filtro, anche a interruttore acceso; `FILTRO_SUI_GEMELLI` resta `False` | C3 | filtro sulla coppia invece che sullo scelto |
| T7 | con bandi scelti: le chiamate `dettaglio_bando` del router tolte e sostituite da quelle per id; le altre interrogazioni restano; i DATI contengono il bando scelto e non il gemello | D6 | chiamata del router lasciata |
| T8 | regola D5: con un bando per nome fuori dalla selezione, la selezione non si applica e l'esito lo segna | D5 | regola tolta |
| T9 | `filtro_dei_scelti`: tutti con avvisi → filtro; uno senza → nessun filtro | D7 | filtro sui soli bandi con avvisi |
| T10 | `differenze`: per i Pmi le parole del titolo; per Cultura e Sport la dotazione; i campi uguali non compaiono; ogni riga ha la fonte | sezione 4 | campi uguali mostrati; fonte mancante |
| T11 | AppTest, interruttore spento: la pagina ha gli stessi elementi di oggi, nessun riquadro, nessuna chiave nuova nello stato | C5 nell'interfaccia | riquadro disegnato senza controllo dell'interruttore |
| T12 | AppTest, fetta A: catena finta con due candidati → riquadro con due tasti e "Nessuno di questi"; clic su un bando → catena chiamata una seconda volta con `bandi_scelti` uguale a quel bando, riga "Risposta sul bando" | il flusso della scelta | id del gemello passato al posto dello scelto |
| T13 | AppTest: "Nessuno di questi" → nessuna seconda chiamata, riquadro chiuso, prima risposta ancora visibile | costo e C3 | chiamata rifatta senza scelta |
| T14 | AppTest: un clic su un tasto qualsiasi non richiama la catena e la risposta resta (riesecuzione della pagina) | costo, sezione 8 | esito non conservato in sessione |
| T15 | AppTest, fetta B: caselle sui bandi citati; selezione, riquadro, "Togli", "Togli tutti"; la domanda dopo riceve `bandi_scelti`; quarta casella spenta | fetta B | tetto tolto |
| T16 | AppTest: cambio di ente → selezione svuotata con la riga | D4 | svuotamento tolto |
| T17 | AppTest con due pagine distinte: la selezione di una non compare nell'altra | stato per sessione, catena senza memoria | selezione salvata nella catena |
| T18 | `id_bando` di `VoceBando` riempito e assente dai DATI (`formatta_dati` invariato) | il modello non vede l'id | id messo nel testo della voce |

**Il test del confine C4 (T2) e la misura M1** sono due cose: T2 vive nel
repository e ferma le regressioni future; M1 si fa una volta contro il
codice di oggi su molte richieste vere (sezione 6).

## 6. Misure di chiusura e decisioni che ne seguono (regola b)

Tutte senza modello, scritte prima di lanciarle.

**M1. Confronto delle richieste (confine C4).** Script fuori dal
repository (`..\dati-grezzi\prova\19e\tappa-7\confronto_richieste.py`).
Fonti, decise il 07/12/2026 al posto delle "226 + 20" della prima
stesura: le **182 decisioni del router dei lotti 1-3**, più un insieme
costruito per la misura: per ciascuno dei **116 titoli** e delle **36
parole comuni** della misura b della fermata 2 (`docs/piano-fermata-2.md`,
sezione 3), una decisione con una sola chiamata `dettaglio_bando` con quel
parametro e una domanda fissa costruita dal parametro. Motivo: delle
"226" solo le 182 dei lotti hanno la decisione salvata (V0 e V1 del 19e
con il router fisso, la sospensione senza decisione: sezione 4 della
fermata 2); le prove del 19e e le domande vere del 25/11 stanno in insiemi
chiusi; le 20 del 25/11 non hanno il parametro salvato. Router finto che
restituisce quella decisione e modello finto che registra la richiesta;
impronta sha256 della richiesta al router e al modello, e il testo intero
salvato nella cartella fuori dal repository. Tre esecuzioni, in processi
separati: codice di `main` del 07/12/2026 (`a70b733`, copia estratta con
`git archive` in una cartella temporanea, nessun cambio di ramo), codice
nuovo a interruttore spento, codice nuovo a interruttore acceso senza
bandi scelti (l'interruttore si cambia solo dentro il processo). Due
configurazioni: quella di `main` con un recupero finto; quella del ramo di
prova (`ORDINE_C_LR`, `FILTRO_PER_BANDO`, vicini `(-1, 1)`) con motore e
riordinatore finti. Nessun Chroma, nessun modello, nessuna rete; SQLite in
copia, data fissata.
- **Passa** (tutte le impronte uguali, nelle tre esecuzioni e nelle due
  configurazioni): la fetta si può accendere sul ramo di prova.
- **Non passa**: non si accende. Si cerca la differenza; se è un errore,
  si corregge dentro il tetto; se la differenza è voluta, ci si ferma e la
  si porta a chi mantiene il progetto, perché C4 non si ritocca.

**M2. Test dell'interfaccia (T11-T17) e intera suite.**
- **Passa**: la fetta è chiusa e si può mettere sul ramo di prova.
- **Non passa**: si corregge nel tetto; al tetto, la fetta non entra e si
  decide se tenere il codice spento su `main` o toglierlo.

**M3. Conteggio sulle decisioni salvate.** Stesse decisioni della M1,
interruttore acceso, nessuna scelta: quante domande mostrerebbero il
riquadro, e con quali candidati. Regola: il riquadro compare in **ogni**
caso con due o tre bandi del titolo o con un bando per nome che ha gemelli,
e in **nessun** caso con un solo bando senza gemelli (zero eccezioni,
controllate dal codice, non lette a mano una per una).
- **Passa**: si accende sul ramo di prova.
- **Non passa**: si corregge `candidati_della_domanda`, non la regola.
- **In più, scritto prima**: se il riquadro compare in più di una domanda
  su quattro, prima di accenderlo si porta il numero a chi mantiene il
  progetto, che decide se il riquadro resta sopra la risposta o va in
  fondo (è un'interruzione per l'utente, e l'annotazione del 30/11 dice di
  non chiedere quando la domanda basta). Sotto una su quattro, si accende
  com'è. Il numero da attendersi non è noto: dalla 2.3 si sa solo che
  sulle 147 domande del controllo Cultura o Sport sono stati trovati per
  nome in 25 e i Pmi in 15.

**Esito della M3 (09/12/2026): passa, il riquadro resta sopra la
risposta.** Script `..\dati-grezzi\prova\19e\tappa-7\conta_riquadri.py`,
uscita in `conta_riquadri.json` e `conta_riquadri_uscita.txt` accanto.
Stesse 334 decisioni della M1, configurazione del ramo con motore e
riordinatore finti, interruttore acceso solo nel processo, nessun bando
scelto. L'atteso è calcolato da un codice indipendente da
`candidati_della_domanda` (tipo di ogni chiamata, poi la regola; i
gemelli da `gemelli_per_titolo`, la definizione della fermata 2), con la
regola allargata del caso misto (decisione 10). Soglia, decisa nella
consegna del 07/12/2026 e calcolata sulle sole decisioni vere: al massimo
45 su 182 (una su quattro).
- **Decisioni vere dei lotti 1-3: riquadro in 4 su 182**, tutte da
  "titolo 2-3", nessuna da "nome con gemelli". Le 4 sono **una sola
  domanda** (P10 del lotto 1) ripetuta in 4 sessioni, con gli stessi
  candidati (i due bandi della neve, funzionamento e investimenti 2026).
  Senza riquadro: 170 senza `dettaglio_bando`, 7 con un bando per nome
  senza gemelli, 1 senza bando per nome né per titolo.
- **Decisioni costruite: riquadro in 32 su 152** (31 dei 116 titoli, 1
  delle 36 parole comuni; 31 da "nome con gemelli", 1 da "titolo 2-3").
  Servono solo a controllare la regola, non entrano nella frequenza.
- **Eccezioni: 0 su 334**; errori 0.
- **Limite**: nessuna delle 334 decisioni ha più di una chiamata
  `dettaglio_bando`, quindi il caso misto e gli insiemi diversi non
  compaiono nei dati: sono provati solo dai test. "Oltre tre per titolo"
  non si distingue dal ripiego dai soli campi del risultato e sta nello
  stesso motivo.

## 7. Che cosa dipende dalla tappa 6b

La 6b (ricerca per parole raggruppata per bando, punto 5 dell'ordine) dà
**candidati migliori** per le domande che descrivono il bando con parole
comuni (arnie, miele, caldaia) e un **ordine** dei candidati per punteggio
del bando (decisione 10 del 28/11).

Facendo la tappa 7 prima si perde:
- la scelta proprio per le domande della strada C: oggi quei casi finiscono
  nel ripiego (testo unito, titoli più simili), che la fetta A **esclude**
  (D1), perché i candidati del ripiego sono deboli e senza un ordine
  affidabile: proporli come scelta inviterebbe a filtrare su un bando
  sbagliato;
- l'ordine dei candidati nel riquadro: senza 6b si usa l'ordine di
  `dettaglio_bando` (alfabetico per titolo).

Non si perde niente di costruito: la 6b produce candidati nel formato già
esistente, e aggiungerli al riquadro è una riga di
`candidati_della_domanda` con il suo test. La fetta B non dipende dalla 6b
(l'elenco è quello dei bandi citati nella risposta).

## 8. Che cosa può andare storto

- **Riesecuzioni della pagina.** Streamlit riesegue tutto lo script a ogni
  clic. Oggi la risposta si disegna solo nel giro in cui "Chiedi" è vero:
  qualunque tasto nuovo (scelta, casella, "Togli") la farebbe sparire. A
  interruttore acceso l'ultimo esito va in `st.session_state` e si
  ridisegna senza richiamare la catena; la catena si chiama solo con
  "Chiedi" o con la scelta di un bando (T14). Un errore qui costa una
  risposta pagata a ogni clic.
- **Doppio clic.** Due clic veloci su un bando possono far partire due
  chiamate. Si segna in sessione la proposta come "scelto" prima di
  chiamare la catena; il secondo clic trova la proposta chiusa.
- **Più utenti.** `st.session_state` è per sessione del browser; la catena
  in `st.cache_resource` è condivisa: se la selezione finisse nella catena
  un utente filtrerebbe le risposte di un altro. Per questo la selezione
  passa come argomento (T17). Le sessioni girano in fili diversi: `prepara`
  apre già una connessione SQLite per chiamata.
- **Chiavi dei componenti.** Caselle e tasti hanno chiavi con l'id del
  bando; con lo stesso bando in due elenchi della stessa pagina servono
  chiavi distinte, o Streamlit dà errore.
- **Memoria.** Stato piccolo: fino a 3 id e l'ultimo esito (10 frammenti,
  dati e risposta, dell'ordine di decine di kB). Con poche decine di
  sessioni contemporanee resta sotto il megabyte, contro i +150 MB stimati
  del motore (riga 5 di `docs/modifiche-in-attesa.md`). Non si conservano
  gli esiti vecchi.
- **Sessione persa.** Una ricarica della pagina, o l'app online che si
  addormenta, svuotano la selezione senza avviso. Accettato: il riquadro
  vuoto lo rende visibile.
- **Il filtro che non c'è.** Sulla demo (Postgres senza motore) la scelta
  porta i dati ma non filtra i frammenti: l'utente vede "Risposta sul
  bando" e il modello può ancora ricevere frammenti del gemello. Per
  questo l'interruttore si accende solo dove c'è il motore (D11).
- **Fermata 5 aperta.** `prepara` è il codice di cui la misura 2 della
  fermata 5 confronta gli ordini tra locale e online. Cambiarla mentre la
  fermata è aperta obbliga a rifare le impronte. Il codice della tappa
  comincia dopo la chiusura della fermata 5 (D11). La fermata 5 è chiusa
  dal 07/12/2026 (decisione 7).
- **Da guardare al giro 3** (decisione 9 del 07/12/2026, nessuna modifica
  ora): con più bandi scelti di cui solo alcuni hanno avvisi non si
  filtra (D7), e nei frammenti possono entrare quelli di altri bandi.
  (09/12/2026) Guardato: decisione 18; la pagina ora lo dice con una
  riga, `prepara` non cambia.

## 9. Decisioni che servono da chi mantiene il progetto

| # | decisione | raccomandazione |
|---|---|---|
| D1 | Candidati del ripiego e del testo dei beneficiari nel riquadro della fetta A | No: solo i passi del titolo e i gemelli. Il ripiego entra con la 6b |
| D2 | Una scelta della fetta A entra anche tra i selezionati della fetta B | Sì, quando c'è la fetta B: chi ha scelto un bando probabilmente continua a chiedere su quello, e lo vede nel riquadro con "Togli" |
| D3 | Numero massimo di bandi selezionati | 3 |
| D4 | Cambio di ente | Si svuota la selezione, con una riga che lo dice |
| D5 | Domanda che nomina per nome un bando fuori dalla selezione | Vale il bando nominato, per quella domanda; la selezione resta |
| D6 | Con bandi scelti, i `dettaglio_bando` del router si sostituiscono con quelli per id | Sì |
| D7 | Bando scelto senza avvisi | Nessun filtro, ricerca in tutto come oggi (stessa logica della decisione 13 del 28/11) |
| D8 | Con bandi scelti si cerca nei documenti anche se il router dice di no | Sì |
| D9 | "Questo bando no" (riga 10, V19) nella tappa | No: resta in coda; il tetto è già pieno |
| D10 | Differenze tra gemelli | Titoli con le parole diverse e campi diversi di `bandi`; interventi rimandati |
| D11 | Quando e dove | Codice dopo la chiusura della fermata 5, spento su `main`; acceso sull'app di prova, dove c'è il motore |
| D12 | Le "tre voci di ogni bando proposto" (requisito del 30/11) nella fetta B | No: riguardano come la risposta presenta i bandi (passo 22, scheda per bando), non la selezione |

## 10. Una soluzione forse migliore

**Chiedere prima di rispondere, solo quando la domanda è davvero
ambigua.** La fetta A, come proposta, risponde sempre e poi offre la
scelta: costa una risposta in più quando l'utente sceglie, e mostra per
prima una risposta che può mescolare i gemelli (il caso di n 3). Si
possono distinguere due casi:

- **due o tre bandi per titolo e nessuno scelto** ("Più bandi
  corrispondono…"): la domanda non dice quale bando. Qui l'app si ferma
  dopo router e SQLite, prima della chiamata al modello di risposta, e
  chiede. Si risparmia una risposta (circa 0,04 $, misura del 24/11) e
  non si mostra una risposta su un bando a caso;
- **un bando trovato per nome che ha un gemello** (Cultura o Sport
  nominati: 25 su 25 giusti nella 2.3): la domanda dice già quale bando.
  Qui l'app risponde subito, come nella proposta, e offre "Risposta solo
  su questo bando" sotto.

Costo: la catena va spezzata in due passi richiamabili dall'app
(preparazione e risposta), con un percorso in più da provare; un giro in
più rispetto alla proposta, quindi la fetta B uscirebbe dal tetto. Per
questo non è la proposta principale; la indicherei come la prima modifica
dopo la tappa, se M3 dice che il riquadro compare spesso. Decisione 6 del
07/12/2026: resta la prima modifica dopo la tappa, a quella condizione.

**Selezione nell'indirizzo della pagina** (`st.query_params`) invece che
nella sessione: sopravvive a una ricarica e si può mandare a un collega.
Contro: l'indirizzo porta gli id dei bandi (dati pubblici, nessun dato
personale). Non serve ora.

## 11. Che cosa non sono riuscito a stabilire

- Quante domande vere mostrerebbero il riquadro: lo dice M3.
- Se `cerca_nei_bandi` su due o tre bandi **diversi** dà un contesto
  equilibrato: misurato solo sulla coppia di gemelli.
- Se `AppTest` simula bene due clic veloci (sezione 8, doppio clic): da
  verificare scrivendo il test.
- Quanto pesa davvero un esito in sessione sull'app online: stimato, non
  misurato; la riga di diagnosi della fermata 5 lo può dire.

(09/12/2026) Risposte del giro 2. M3: riquadro in 4 delle 182 decisioni
vere (sezione 6). AppTest non simula due clic veloci: esegue la pagina in
modo sincrono e non può far arrivare due clic dentro la stessa
esecuzione. Il test T14b prova la protezione (la proposta si chiude come
"scelto" prima della chiamata, e un secondo clic la trova chiusa), non il
doppio clic.

## 12. Stato dei giri (09/12/2026)

Tetto: 4 giri (decisione 5). Usati: 4 (10/12/2026).

**Giro 1 (07/12/2026), chiuso.** `src/`: campo `bandi_per_titolo`,
`src/selezione_bandi.py`, ramo di `prepara`; 44 test, 28 mutazioni su 28
rosse; M1 passa.

**Giro 2 (09/12/2026), fetta A, chiuso.** Tutto spento su `main`
(`SELEZIONE_BANDI = False`).
- Caso misto in `candidati_della_domanda` (decisione 10).
- Correzione A su D5 (decisione 11): `selezione_ignorata` con
  `proposti`, `leggi_entrata` che li legge.
- `app/app.py`, solo a interruttore acceso: `pagina_con_selezione` (ultimo
  esito in sessione, ridisegnato senza richiamare la catena; cambio di
  ente: esito scartato, come oggi la risposta sparisce), `mostra_riquadro`
  (titolo con le parole proprie in grassetto, campi diversi, fonte,
  pagina, un tasto per bando con chiave `scegli_bando_<id>`, "Nessuno di
  questi"), `segna_scelto` e i due richiami dei tasti, `riga_della_scelta`,
  `chiama_la_catena`, `svuota_la_scelta`; `mostra_esito` estratta da
  `main`. A interruttore spento nessuna riga del percorso di oggi è
  cambiata: il diff di `app/app.py` non toglie righe.
- Test: 1 per il caso misto e 3 per la correzione A in
  `tests/test_selezione_bandi.py`; T11, T12 (due test), T13, T14 e T14b
  in `tests/test_pagina_selezione.py`. Mutazioni:
  `..\dati-grezzi\prova\19e\tappa-7\mutazioni_giro_2.py`, 16 su 16 rosse
  (3 del caso misto, 4 della correzione A, 9 della pagina). La lista di
  riferimento di T11 è ricavata dal codice di `app/app.py` del commit
  `43ed554`, prima delle modifiche del giro.
- M2 per la fetta A: T11-T14 passano con l'intera suite. M3: passa
  (sezione 6). M1 rifatta con il codice finale: 334 richieste identiche
  nelle tre esecuzioni e nelle due configurazioni, e identiche a quelle
  del giro 1 (le uscite del giro 1 sono in
  `..\dati-grezzi\prova\19e\tappa-7\m1-giro-1\`).
- Verifica della decisione 11:
  `..\dati-grezzi\prova\19e\tappa-7\verifica_d5_gemello.py`.

**Giro 3: fetta B** (sezione 1): `id_bando` in `VoceBando`, caselle sui
bandi citati, riquadro dei selezionati con "Togli" e "Togli tutti",
svuotamento al cambio di ente con la riga (D4), regola D5 nella pagina,
T15-T18. Da fare insieme: "Chiedi" che svuota solo la proposta
(decisione 14); la scelta della fetta A tra i selezionati (D2); il punto
della decisione 9 (più bandi scelti di cui solo alcuni con avvisi).
**Giro 3 (09/12/2026), fetta B, chiuso.** Tutto spento su
`main` (`SELEZIONE_BANDI = False`); `src/config.py` e `src/chains/rag.py`
non cambiano.
- `src/database/modelli.py`: `VoceBando.id_bando`, riempito da
  `RigheBandi.numera`; non entra nel testo per il modello.
- `src/selezione_bandi.py`: `aggiungi`, `togli`, `togli_tutti`, `piena`,
  funzioni pure con il tetto `MASSIMO_BANDI_SELEZIONATI`.
- `app/app.py`, solo a interruttore acceso: riquadro "Bandi selezionati"
  (`mostra_selezionati`), tasti accanto ai bandi citati
  (`tasti_della_selezione`, decisione 17), "Chiedi" con i selezionati,
  `svuota_la_scelta` che toglie solo la proposta (decisione 14),
  svuotamento al cambio di ente con la riga D4, riga D5 della fetta B, D2
  con la selezione piena (decisione 16), riga dei documenti non ristretti
  (decisione 18). `mostra_esito` e `mostra_bandi_citati` hanno il
  parametro facoltativo `tasto_del_bando` (decisione 15); a interruttore
  spento nessuna riga di `main` è cambiata.
- Test: 20 nuovi. In `tests/test_selezione_bandi.py` 6 per le funzioni
  pure (T15g) e T18; in `tests/test_pagina_selezione.py` T15a-T15f (8
  test), T16, T17 e 3 per la decisione 18. Mutazioni:
  `..\dati-grezzi\prova\19e\tappa-7\mutazioni_giro_3.py`, 30 su 30
  rosse (uscita in `mutazioni_giro_3_uscita.txt` accanto).
- M2 per la fetta B: T11-T18 passano con l'intera suite. M1 rifatta con
  il codice finale: 334 richieste identiche nelle tre esecuzioni e nelle
  due configurazioni, e identiche a quelle del giro 1
  (`..\dati-grezzi\prova\19e\tappa-7\m1_giro_3_contro_giro_1.txt`; le
  uscite del giro 2 conservate in `m1-giro-2\` accanto).

**Giro 4**: margine. Resta l'accensione sull'app di prova, con la
decisione di chi mantiene il progetto.

**Accensione sull'app di prova (10/12/2026).** Chi mantiene il progetto
ha unito `main` nel ramo `prova-fermata-5`, acceso `SELEZIONE_BANDI` sul
ramo (`d2eab70`) e provato a mano sull'app di prova: riquadro della
scelta, scelta di un bando, "Nessuno di questi", selezione dai bandi
citati, domanda sui selezionati, bando nominato (D5), cambio di ente,
riga dei documenti non ristretti. Tutto funziona. Restavano difetti di
presentazione e tre decisioni nuove sulla pagina (decisioni 20-27); le
altre osservazioni sono in `docs/coda.md`, "Tappa 7, giro 4
(10/12/2026)".

**Giro 4 (10/12/2026), ritocchi dopo l'accensione, chiuso. Tappa chiusa
nel codice: 4 giri su 4.** Tutto solo a interruttore acceso, spento su
`main`; `src/config.py` e `src/chains/rag.py` non cambiano; impronta
delle istruzioni `03472bc0`.
- `src/selezione_bandi.py`: `NON_INDICATO` (decisione 21),
  `stato_del_candidato` e il campo `stato` di `Differenza` (decisione
  25).
- `app/app.py`: `aggiorna_ente` al posto di `svuota_al_cambio_di_ente` e
  il nome dell'ente passato a `pagina_con_selezione` (decisione 20);
  `RIGA_NON_RISTRETTI` (22); `RIGA_PUOI_SELEZIONARE` in
  `mostra_bandi_citati` (23); `mostra_selezionati` nella barra laterale e
  `riga_sotto_la_domanda` (24); lo stato in `mostra_riquadro` (25);
  "Dati numerici" in un `st.expander` chiuso (26); `RIGA_TETTO` dalla
  costante (27). A interruttore spento la pagina, barra laterale
  compresa, è quella di prima.
- Test: 25 nuovi (11 in `tests/test_selezione_bandi.py`, 14 in
  `tests/test_pagina_selezione.py`, tra cui il riferimento della barra
  laterale spenta ricavato dal codice di `cf3275d`). Ritoccati, con
  l'autorizzazione di chi mantiene il progetto: la stringa attesa del
  contributo massimo in `test_differenze_la_scadenza_con_lo_stato_calcolato`
  e T16, che ora prova che la selezione resta
  (`test_t16_cambio_di_ente_la_selezione_resta`). Nessun altro test
  esistente ha cambiato esito, nemmeno per lo spostamento nella barra
  laterale (AppTest cerca anche lì); T11 e T17 verdi senza modifiche.
- Mutazioni: `..\dati-grezzi\prova\19e\tappa-7\mutazioni_giro_4.py`,
  31 su 31 rosse (uscita in `mutazioni_giro_4_uscita.txt`; la R6
  "numero dei selezionati sbagliato" era rossa solo nel test della
  pagina, il test puro usava 3 bandi, cioè il massimo: portato a 2 e le
  R6 rifatte, 4 su 4, in `mutazioni_giro_4_uscita_r6.txt`). La mutazione
  T11 di `mutazioni_giro_2.py` è aggiornata alla chiamata nuova di
  `pagina_con_selezione`.
- M1 rifatta con il codice finale: 334 richieste identiche nelle tre
  esecuzioni e nelle due configurazioni, e identiche a quelle del giro 1
  (`..\dati-grezzi\prova\19e\tappa-7\m1_giro_4_contro_giro_1.txt`; le
  uscite del giro 3 conservate in `m1-giro-3\` accanto).
