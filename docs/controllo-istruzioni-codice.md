# Regole dei prompt che può applicare o controllare il codice (03/12/2026)

**È un inventario: nessuna modifica ai prompt è decisa.** Ogni modifica a
`ISTRUZIONI` e `ISTRUZIONI_ROUTER` chiede una regressione contro la
baseline (`docs/piano-insieme-prova.md`), e quella della versione 1 è in
lettura. Le parole "che si potrebbero togliere" sono un conteggio, non una
proposta di toglierle.

Idea di chi mantiene il progetto del 03/12/2026 (`docs/coda.md`, "Idee di
chi mantiene il progetto, da decidere"): cercare nelle istruzioni passate
ai modelli le regole che il codice può decidere prima o controllare dopo.
Fatto da Claude Code il 03/12/2026, in sola lettura: nessuna chiamata al
modello, nessuna rete, nessun Postgres, nessuna modifica a `src/`,
`tests/`, `scripts/`. Non aperti: il lotto 4, le 24 domande chiuse della
fermata 4, le venti domande sulle spese, la chiave della regressione, le
sezioni delle domande frequenti delle pagine di Cultura e Sport e i file
`faq_*.txt`. I casi delle prove sono citati solo con la loro sigla
(C05, P04…), mai con il testo della domanda.

## Metodo

- **Prompt.** Cercati in `src/`, `scripts/` e `app/` tutti i testi passati
  a un modello (`ChatAnthropic`, `messages.create`, `ChatPromptTemplate`).
  Righe e parole contate sulla stringa vera, importando il modulo.
- **Regole.** Ogni prompt è spezzato in regole singole, una per riga della
  tabella; esempi e descrizioni senza un obbligo non sono regole. Il numero
  di riga (R*n*) è quello della stringa del prompt, non del file sorgente.
- **Classi**, fissate nel messaggio di chi mantiene il progetto prima di
  guardare: A codice prima; B controllo dopo, con una prova meccanica; C
  solo modello; D mista (si dice quale parte è A o B e quale resta C).
- **"Fa già il codice"**: cercato in `src/verification/controllo.py`,
  `src/citazioni.py`, `src/normalizzazione.py`, `src/motore.py`, `app/app.py`
  e, per il router e l'estrattore, in `src/chains/router.py`,
  `src/database/repertorio.py`, `src/database/interrogazioni_bandi.py`,
  `src/estrazione/bandi.py`, `src/estrazione/beneficiari.py`. Quando il
  codice lo fa e la regola è anche nel prompt è una **doppia difesa**.
- **Violazioni registrate**: cercate per parole in `docs/fatto.md`,
  `docs/coda.md`, `docs/piano-19e.md`, `docs/piano-correzioni-lotto1.md`
  (che contiene i resoconti delle correzioni e delle regressioni dei lotti
  1-3 e della regressione finale del 16/11), `docs/piano-insieme-prova.md`,
  `docs/controllo-dati-contro-avvisi.md` e nella revisione esterna dei
  prompt del 18/11 (`docs/revisione-prompt-2026-11-18.md`, citata come
  tale: è un'analisi di un altro modello, non verificata qui). "Nessuna
  trovata" vuol dire che la ricerca non l'ha trovata, non che la regola non
  sia mai stata violata.
- **Costo**: piccolo (fino a una cinquantina di righe più i test), medio
  (una funzione nuova o un campo, più i test), grande (tocca catena,
  schema o estrazione).

## Parte 1. I prompt

| Id | Prompt | Dove | Righe del prompt | Parole |
|---|---|---|---|---|
| P1 | `ISTRUZIONI` della risposta (messaggio di sistema) | `src/chains/rag.py`, righe 182-397 del file | 83 | 1.984 |
| P2 | `ISTRUZIONI_ROUTER` (messaggio di sistema del router, con tre segnaposto: repertorio, stato dell'archivio, profilo) | `src/chains/router.py`, righe 13-94 | 56 | 487 |
| P3 | Descrizioni del repertorio, montate da `descrivi_repertorio` e messe in P2 a ogni domanda | `src/database/repertorio.py`, righe 41-138 (voci), 141-150 | 12 | 245 |
| P4 | `ISTRUZIONI` dell'estrattore dei bandi (usate da `estrai_bando`, `estrai_nuovi`, `estrai_incentivi`, `riclassifica_bandi`) | `src/estrazione/bandi.py`, righe 139-310 | 128 | 1.753 |
| P5 | `ISTRUZIONI` dei contesti per frammento, più `RICHIESTA_FINALE` | `scripts/diagnostica/genera_contesti.py`, righe 128-164 e 166 | 18 + 1 | 425 + 6 |
| P6 | Versione 1, le due sezioni nuove: CASI CHE I DOCUMENTI NON NOMINANO; FRAMMENTI DI UN ALTRO BANDO | `docs/istruzioni-prova-v1.md`, righe 66-94 (diff) | 13 + 2 | 355 + 92 |
| P6b | Versione 1, la riga cambiata di "Risposta parziale" (aggiunge il rimando a CASI) | stesso diff | 1 | 125 (+16 rispetto a P1) |

Esclusi: il testo intero della versione 1 (è P1 più il diff); il prompt
del tutorial `scripts/tutorial/step0_hello.py` (né app né misure); i
modelli dei messaggi umani ("ENTE DI RIFERIMENTO / FRAMMENTI / DATI /
DOMANDA", "TESTO DELLA PAGINA", il documento e il frammento dei contesti),
che sono contenitori; i testi prodotti dal codice e passati come dati
(blocchi dei DATI, profilo, `stato_archivio`), che non sono regole ma sono
nominati dove una regola A ne ha bisogno.

## Parte 3. Conti e proposta

### 3a. Regole per classe

| Prompt | Regole | A | B | C | D |
|---|---|---|---|---|---|
| P1 risposta | 64 | 7 | 20 | 15 | 22 |
| P2 router | 14 | 3 | 2 | 6 | 3 |
| P3 repertorio | 6 | 0 | 3 | 1 | 2 |
| P4 estrattore | 84 | 37 | 10 | 22 | 15 |
| P5 contesti (con `RICHIESTA_FINALE`) | 16 | 0 | 10 | 4 | 2 |
| P6 e P6b versione 1 | 7 | 0 | 1 | 2 | 4 |
| **Totale** | **191** | **47** | **46** | **50** | **48** |

Quante sono già fatte dal codice (doppia difesa), tra A, B e D: P1 11
(soprattutto il verificatore), P2 5, P3 4 in tutto o in parte, P4 52 (tra
cui le 34 corrispondenze dei tipi), P5 11. Le regole di P4 classificate A
sono quasi tutte **già** nel codice: il prompt le ripete perché il modello
assegni i tipi, e il codice aggiunge quelli che mancano.

### 3b. Parole di ISTRUZIONI

- Oggi: **1.984** parole.
- Se le 7 regole A di P1 passassero al codice: si potrebbero togliere
  circa **197** parole (P1-18, 30; P1-29, 62; P1-42 e P1-43, 55; P1-52,
  19; P1-53, 16; P1-63, 15). Resterebbero circa **1.787**.
- Se passassero al codice anche le parti A delle regole D (P1-16, 28, 40,
  41, 47, 51, 54, 61), circa 195 parole in più, stima grossolana:
  resterebbero circa **1.590**.
- Le regole B già fatte dal codice non tolgono parole: la doppia difesa
  serve, perché il controllo dopo segnala ma non corregge.

### 3c. Le prime cinque candidate

Ordine: prima quelle con una violazione registrata, poi per costo
crescente. Tutte e cinque sono controlli **dopo** (B, o la parte B di una
D) e non cambiano il prompt: si aggiungono accanto al verificatore come
segnali, senza toccare il colore finché non sono misurati.

| # | Regola | Violazione registrata | Costo | Controllo |
|---|---|---|---|---|
| 1 | P1-31: niente seguito ("Se vuole un controllo mirato…", "Se vuole, può indicare…") quando i DATI cominciano con "Nessun bando corrisponde a" | G3, A04 (`docs/piano-correzioni-lotto1.md`, "G3. A04: titolo simile non nominato, seguito vietato") | piccolo: un'espressione e il riconoscimento del blocco, che il codice scrive | il blocco c'è e la risposta contiene "controllo mirato" o "rifaccia la domanda": segnale |
| 2 | P1-33 con le parti B di P1-20 e P1-32: nomi dei meccanismi interni e offerte che l'app non può mantenere | C1 e D3 del lotto 1 (C11, A01, L05); revisione esterna del 18/11, punto 11 (P11) | piccolo: due elenchi (nomi del repertorio, codici dei tipi, "interrogazion", "parametr", "frammenti", "dati forniti"; "posso verificare", "mi indichi", "sul web") generati dal codice dove possibile | parola dell'elenco nella risposta, fuori dalle citazioni: segnale |
| 3 | P1-49 (parte B): parole d'ipotesi sul richiedente ("normalmente", "tipicamente", "di solito") accanto a ATECO, dimensione, forma giuridica, sede | C5, L02 (`docs/piano-correzioni-lotto1.md`, "Correzione C") | piccolo | la parola d'ipotesi in una frase che nomina uno dei quattro dati e non cita una fonte: segnale. Il codice ATECO inventato è già rosso (P1-48) |
| 4 | P1-28 (parte B): rifiuto con bandi per il tipo di chi chiede nei DATI | sintomi della correzione G5 (8 rifiuti con bandi pertinenti nei dati: C03, C02, C12, P09, P11, P16, P22, P25); C2, L04 del lotto 1 | piccolo: il codice sa quali interrogazioni ha eseguito e quante righe di bandi ha dato | la risposta comincia con "Non trovo la risposta" e i DATI hanno righe di `bandi_per_beneficiario` o `bandi_aperti_per_ente`: segnale |
| 5 | P6-06 (parte B): un frammento di un altro bando citato per il bando della domanda | fermata 4, n 3, dato del gemello (`docs/coda.md`, "Fermata 4 del 19e, esito") | piccolo-medio: serve il bando della domanda, che il codice ha quando c'è il filtro per bando o `bando_per_nome` | citazione a un frammento il cui `id_bandi` non è quello del bando della domanda, senza "bando diverso" nella stessa frase: segnale |

**Come si misura, prima e dopo, con quello che esiste.** Le risposte
salvate delle registrazioni dei lotti 1-3, della regressione finale del
16/11 e della misura del 25/11 (226 risposte, `docs/coda.md`, "Citazioni
ripetute (25/11/2026)") sono già in `..\dati-grezzi\prova\`. Il controllo
gira su quei file senza modello e senza che nessuno legga le domande:
- **prima**: i casi registrati nei documenti (colonna "violazione") sono
  la lista dei veri positivi attesi; il controllo deve prenderli tutti;
- **dopo**: si contano i segnali sulle risposte giudicate giuste nei
  documenti (falsi allarmi); una regola di misura scritta prima fissa la
  soglia (per esempio: tutti i casi registrati presi, falsi allarmi sotto
  il 5% delle risposte).
Le registrazioni della fermata 4 e degli insiemi chiusi non si usano.

### 3d. Regole A e schema della scheda (`docs/ricognizione-voci-bandi.md`, parte 4)

| Regola A, o parte A di una D | Che cosa manca oggi perché il codice decida | Campo dello schema |
|---|---|---|
| P1-42 soglia o fasce di abitanti contro la popolazione dell'ente | la soglia è testo libero (condizioni dei beneficiari; per Cultura e Sport nel testo dei beneficiari) | campi facoltativi "classificazioni del territorio richieste" e tabella dei rimandi esterni (4a; 4d, punto 4); per le fasce di Cultura e Sport il campo 6, misura dell'aiuto "con la base (fascia di ente)" |
| P1-38 ammissibilità dell'ente dal profilo (area interna, Toscana diffusa) | i requisiti territoriali non sono campi | campo 2 requisiti, con "rimanda a", e le classificazioni del territorio |
| P1-51 "ammesso se …" | la condizione è una frase | campo 1 beneficiari e campo 2 requisiti (elenco di frasi citate) |
| P1-55 e P1-57 bandi generici; P1-56 raggruppamento per tipo di aiuto (oggi C) | la forma dell'aiuto non c'è | campo 5 forma dell'aiuto: con quello il raggruppamento diventa A |
| P1-53 sportello; P1-58 e P1-61 scaduti e riapertura | la riapertura è nella nota libera | campo 8 apertura e scadenza, "data o regola" (sportello, finestre, annuale) |
| P1-40 dato "non verificato" | c'è per il profilo, non per i campi del bando | lo "stato" del valore: detto, non detto, rimanda a (4a) |
| P1-16 valore calcolato | c'è per la densità | la "provenienza" del valore (4a) |
| P4, E3-E5 (sotto) | un campo con un valore solo | campo 6, misura dell'aiuto con la base (azione, settore) |
| P4, E2 (sotto) | la data è calcolata dal modello | campo 8, "regola", con la data calcolata dal codice |

### 3e. Che cosa il modello non può sapere

L'elenco del 02/12/2026 (`docs/coda.md`, "Fermata 4 del 19e, esito", voce
del giro 4.10) è **confermato** sulle cinque affermazioni, che sono ancora
in `ISTRUZIONI` (impronta `03472bc0`), con una **correzione**
d'attribuzione:
1. "Non trovo la risposta nei documenti disponibili." (R38, R41, R46):
   confermata.
2. "Nei documenti disponibili non c'è una definizione formale della …"
   (R41, esempio della riga finale della risposta parziale): confermata.
3. Senza DATI "il dato non è in archivio … dillo" (R34): confermata. È
   anche irraggiungibile per un Comune, perché il blocco della popolazione
   c'è sempre (revisione esterna del 18/11, punto 10).
4. "di' che non ci sono bandi specifici in archivio" (R77): confermata.
5. "una riga che dice quale bando o documento servirebbe": **la riga sta
   in QUANDO NON RISPONDERE (R39), non nella risposta parziale**, come
   scritto il 02/12; la risposta parziale chiude con "una riga su cosa
   manca" (R41), che è il punto 2.

Due da aggiungere, da valutare:
6. R76: "di' che sono quelli in archivio con dati completi". L'app vede
   solo l'esito delle interrogazioni scelte, come al punto 4; il codice
   invece lo sa (è A: l'intestazione del blocco può dirlo).
7. Router, R16 (P2-01): "il dato non è disponibile in nessun archivio".
   Il router vede lo stato dell'archivio numerico, non quello dei
   documenti, e con "documenti": false la risposta non li riceve.

### 3f. P4: quale regola ha permesso gli errori del 03/12/2026

Errori di `docs/controllo-dati-contro-avvisi.md`, parte 2d.

| Errore | Campo | Regola di P4 | Perché è passato |
|---|---|---|---|
| E1, fondo strade: "inferiore al 50%", "edizioni precedenti" | condizioni dei beneficiari | **nessuna regola lo copre**. P4-72 (frase copiata) e P4-64 (condizioni) sono rispettate: la frase è giusta per la pagina | P4 legge solo la pagina (R1: "dal testo della sua pagina web"); la pagina dice una cosa diversa dall'avviso |
| E2, progettualità sui dati: 18/07/2027 invece di 19/07 | scadenza | P4-84 ("NON dedurre") e P4-05 (scadenza) **violate**: la data è calcolata dal modello (270 giorni) | il codice controlla che la **prova** sia nella pagina (`_verifica_prove`, `src/estrazione/bandi.py:691`), non che il **valore** sia nella prova; nessuna regola dice che fare con una data data come regola |
| E3, risorse genetiche: 112.500 per tutti i settori | contributo_max | **nessuna regola lo copre**. P4-11 presuppone un valore per bando | `converti_importo` (`bandi.py:473`) scarta un valore con più importi, ma il modello ne ha scelto uno; la prova con più importi non è controllata |
| E4, apistici: 30.000 | contributo_max | come E3 | come E3 |
| E5, apistici: 1.200 | contributo_min | come E3 | come E3 |
| Atto di Punti Digitale (non cambia una risposta) | riferimento_atto | P4-21 dice quali atti, non quando riestrarre | il decreto più recente è di 3 giorni dopo l'estrazione: è un difetto di aggiornamento, non dell'estrazione |

Le tre cause strutturali:
- **un valore solo dove l'avviso ne ha diversi** (E3, E4, E5): nessuna
  regola lo copre; P4-11 e lo schema a un valore per campo lo inducono;
- **una regola di data applicata a metà** (E2): P4-84 la vieta, il codice
  non se ne accorge perché controlla la prova e non il valore;
- **un atto non aggiornato**: nessuna regola lo copre (riguarda la
  riestrazione, non il prompt).
Due controlli B piccoli avrebbero preso E2-E5 all'estrazione: "il valore
compare nella sua prova" e "la prova contiene un solo importo della
stessa famiglia" (`valori` di `src/normalizzazione.py`).

## Che cosa non sono riuscito a stabilire

- Le violazioni nelle **risposte salvate** in `..\dati-grezzi\prova\`: non
  le ho lette. La colonna "violazione" viene solo dai documenti; regole
  come "nessun indirizzo web" o "nessun trattino lungo" possono essere
  state violate senza che un documento lo scriva.
- Se le regole di P3 sui tipi dei parametri (anno intero, giorni intero)
  siano controllate: `esegui_su` (`src/database/repertorio.py:153`) prende
  solo gli errori di nome dei parametri (`TypeError`), non il tipo del
  valore; non ho seguito ogni funzione.
- Il numero di parole togliibili per le parti A delle regole D: è una
  stima per frasi, non un testo riscritto.
- Il confine fra B e C per alcune regole di stile (P1-01 la lingua,
  P1-32 le offerte): la prova meccanica prende le forme note, non tutte.
- Se P2-12 (bando nominato) diventi davvero A: il codice ha già la
  ricerca nei titoli (`trova_bandi_con_passo`), ma "per il suo oggetto"
  resta un'interpretazione.

## Una soluzione forse migliore, da valutare

1. **Un solo modulo dei controlli di forma**, accanto al verificatore,
   che raccolga tutte le regole B di P1 e P6 (le 20 di P1, le parti B
   delle 22 D) e le mostri come righe a parte nel pannello, senza
   cambiare il colore. Si misura una volta sulle risposte salvate, invece
   di cinque misure piccole; e le regole del prompt restano, come doppia
   difesa, finché la misura non dice che il controllo basta.
2. **Gli elenchi del prompt generati dal codice**, come fa già P4 con i
   tipi e i temi (`_elenco_tipi`, `_elenco_termini`): in P1 le forme di
   citazione e i nomi interni vietati verrebbero dalla stessa costante che
   usa il controllo, e non andrebbero mai fuori passo.
3. **Per l'estrattore, prima i due controlli sul valore** (3f), poi lo
   schema: sono la via più corta per gli errori del 03/12, e non toccano
   il prompt.
4. **Le regole A non come testo tolto, ma come testo scritto dal codice
   nei DATI** (per esempio "beneficiari non ancora classificati: non si sa
   se l'ente è ammesso"): il prompt si accorcia dopo, con la regressione,
   solo se le risposte restano uguali.

## Parte 2. Le tabelle complete

Colonne per A, B e D: **già** (il codice lo fa già: file e riga, oppure
"no"); **violazione** (documento e punto, oppure "nessuna trovata");
**costo**; **prompt dopo** (niente; riga accorciata; riga tolta, con le
parole). Per C le colonne restano vuote. "pcl1" sta per
`docs/piano-correzioni-lotto1.md`; "rev 18/11" per la revisione esterna
del 18/11.

### P1. ISTRUZIONI della risposta

| Id | R | Regola | Cl. | Già | Violazione | Costo | Prompt dopo |
|---|---|---|---|---|---|---|---|
| P1-01 | 1 | Rispondi solo in italiano | B | no | nessuna trovata | piccolo (parole funzione italiane) | niente |
| P1-02 | 4 | Solo FRAMMENTI e DATI, niente conoscenze proprie, niente deduzioni | D: B = ogni numero deve stare in una fonte; C = il resto | sì, la parte B: `verifica` e `giudizio`, `controllo.py:561`, `:913` (doppia) | C5, L02 (pcl1, Correzione C); fermata 4, n 13 e n 3 (`docs/coda.md`, "Fermata 4 del 19e, esito") | — | niente |
| P1-03 | 7 | Ogni importo, percentuale, data, codice o riferimento ha la sua fonte | B | sì: stato `non_citato`, arancione (`controllo.py:633`, `:913`) (doppia) | "non citato" da 29 a 27 (`docs/fatto.md:887`); C08 senza citazione (`docs/piano-insieme-prova.md:103`) | — | niente |
| P1-04 | 8 | Forma "(fonte: [n], ente, atto, pag. n)" | B | in parte: `SCHEMA_CITAZIONE` riconosce la forma (`controllo.py:43`), una forma diversa non è segnalata | rev 18/11, punto 9 (una sesta forma in P11) | piccolo; o medio se il codice compone la descrizione dall'etichetta | niente (riga accorciata se la compone il codice) |
| P1-05 | 9 | Se un'affermazione non regge senza un dato non citabile, non scriverla | C | | | | |
| P1-06 | 10 | Stessa forma anche nelle ripetizioni; mai "secondo [D1]" | B | no (`src/citazioni.py` accorcia solo il testo mostrato) | nessuna trovata | piccolo | niente |
| P1-07 | 13 | Non combinare dati di documenti diversi in un'affermazione | C | | | | |
| P1-08 | 13 | Valori diversi sullo stesso tema: entrambi, separati, ambiti distinti | C | | | | |
| P1-09 | 15-19 | Gerarchia delle fonti per tipo di documento | D: A = il tipo è già nell'intestazione del frammento; C = applicarla | sì, la parte A: `etichetta`, `src/chains/rag.py:433` | nessuna trovata | — | niente |
| P1-10 | 20 | Un dato di uno studio non è una prescrizione | C | | | | |
| P1-11 | 23 | I DATI si citano "(fonte: [D1], fonte indicata)" | B | sì: etichette D nel verificatore (`controllo.py:507`) (doppia) | nessuna trovata | — | niente |
| P1-12 | 25, 27 | Un dato di un bando si cita con [D1.k], non con [D1] | B | sì: `citazione_generica`, `controllo.py:794` (doppia) | pcl1:680 (correzione D4); pcl1, G4 | — | niente |
| P1-13 | 25, 27, 30 | L'atto è quello della riga del bando, mai di un'altra riga | B | sì: `_verifica_atti`, `controllo.py:824`; prevenzione: fonte in fondo a ogni riga, `con_fonte_nelle_righe`, `router.py:229` (doppia) | pcl1, G2 (P04) | — | niente |
| P1-14 | 28-29 | "atto: non indicato" → citare con la fonte della riga, senza numero d'atto | B | sì: `_verifica_atti` (doppia) | pcl1, G2 (P04) | — | niente |
| P1-15 | 31 | Non scrivere indirizzi web | B | no | nessuna trovata | piccolo | niente (12 parole se il codice li togliesse) |
| P1-16 | 32 | Un "valore calcolato" si riporta come tale | D: A = il codice lo scrive già nel dato (`src/database/interrogazioni_dati.py:164`); B = "calcolat" vicino al dato | in parte | nessuna trovata | piccolo | riga accorciata (10) |
| P1-17 | 33 | Data dell'archivio o di oggi citata con l'etichetta del blocco; non scriverla se non serve | D: B = citazione (date dell'intestazione, `controllo.py:485`); C = "se non serve" | sì, la parte B (doppia) | pcl1, G4 | — | niente |
| P1-18 | 34 | Nessun DATO: domanda non statistica o dato non in archivio, dillo | A: il codice sa se il router ha chiesto interrogazioni e con quale esito | no | nessuna trovata; regola irraggiungibile per un Comune (rev 18/11, punto 10); affermazione non sapibile n. 3 (3e) | piccolo: una riga nei DATI scritta da `prepara`, `rag.py` | riga tolta (30) |
| P1-19 | 37-38 | Rifiuto con la frase esatta | D: B = forma; C = quando | in parte: la frase è usata dal segnale "Non trovo" della regressione e dai test (`docs/coda.md`, giro 4.10) | per la forma nessuna trovata; per il "quando", sintomi di G5 (pcl1) | piccolo | niente |
| P1-20 | 39 | Riga su cosa servirebbe, senza nomi interni | D: B = parole vietate; C = contenuto | no | D3 (C11, A01, L05; pcl1); rev 18/11, punto 11; affermazione non sapibile n. 5 (3e) | piccolo | niente |
| P1-21 | 40 | "Se vuole un controllo mirato…" solo se mancano dettagli decisivi | C | | | | |
| P1-22 | 41 | Risposta parziale: quando | C | | | | |
| P1-23 | 41 | Ogni frase della risposta parziale ha la sua citazione | B | no (il verificatore guarda i dati, non le frasi) | nessuna trovata | piccolo | niente |
| P1-24 | 41 | Lo studio si presenta come tale | C | | | | |
| P1-25 | 41 | Chiudi con una riga su cosa manca | C | | | | |
| P1-26 | 41 | Argomento diverso, anche vicino → rifiuto | C | | | | |
| P1-27 | 42 | Un frammento su un argomento vicino non è una risposta | C | | | | |
| P1-28 | 43 | Un bando dei DATI che ammette il tipo di chi chiede non è un argomento vicino | D: A = il codice sa che i DATI hanno bandi per quel tipo; B = rifiuto con quei DATI | no | sintomi di G5 (8 rifiuti; pcl1, "Correzione G5"); C2, L04 (pcl1) | piccolo | riga accorciata (27, se il codice lo scrive nei DATI) |
| P1-29 | 46-47 | Blocco "Nessun bando corrisponde a": frase di rifiuto e "in archivio non c'è un bando con quel nome"; non vale per gli elenchi | A: il blocco lo scrive il codice (`_nessun_bando`), che può scrivere le due frasi | no | pcl1, G3 (A04) | medio: risposta in parte fissa, tocca la catena e la regressione | righe accorciate (62) |
| P1-30 | 46 | Il primo titolo simile solo se è dello stesso argomento, senza stato né importi | D: A = il blocco non li ha; C = "stesso argomento" | in parte | pcl1, G3 | — | niente |
| P1-31 | 46 | Niente "rifaccia la domanda" nel caso per nome | B | no | pcl1, G3 | piccolo | niente |
| P1-32 | 50 | Non offrire azioni che l'app non fa, non chiedere dettagli | D: B = frasi note; C = il resto | no | C1 (pcl1) | piccolo | niente |
| P1-33 | 50 | Non nominare interrogazioni, parametri, codici dei tipi, meccanismi interni | B | no | C1, D3 (pcl1); rev 18/11, punto 11 | piccolo | niente |
| P1-34 | 50 | Unica indicazione ammessa: controllo mirato o pagina del bando | C | | | | |
| P1-35 | 53 | Niente trattino lungo o medio come inciso | B (i titoli nei DATI esclusi) | no: `uniforma_trattini` serve al confronto, i test guardano solo le costanti dell'app (pcl1, F3) | nessuna trovata (F3 era una richiesta; "nessun trattino lungo", pcl1:1419, :2054) | piccolo | niente (37 se il codice li sostituisse) |
| P1-36 | 53 | Titoli dei bandi come nei DATI | B | in parte: i bandi citati li mostra l'app dal database (`mostra_bandi_citati`, `app/app.py:444`) | nessuna trovata | piccolo | niente |
| P1-37 | 56 | Pertinenza dei frammenti; ignorare quelli fuori tema senza citarli | C | | | | |
| P1-38 | 59 | Usare il profilo per l'ammissibilità quando chiede l'ente | D: A = requisiti strutturati contro profilo; C = chi chiede | no | F1, P24 e P05 (pcl1) | grande: servono i campi (3d) | riga accorciata (stima 20) |
| P1-39 | 59 | Citare il profilo "(fonte: profilo dell'ente)" | B | in parte: forma riconosciuta come citazione | nessuna trovata | piccolo | niente |
| P1-40 | 59 | Un dato "non verificato" non è né sì né no | D: A = il codice sa quali campi sono vuoti (`descrivi_profilo`, `router.py:165`); C | in parte | nessuna trovata | piccolo | riga accorciata (14) |
| P1-41 | 60 | L'Unione dell'ente è quella del profilo | D: A = nel profilo (correzione 3); B = un'altra Unione nominata | in parte (A) | Correzione 3, L05 (pcl1) | piccolo (serve l'elenco delle Unioni) | riga accorciata (21) |
| P1-42 | 61 | Soglia o fasce di abitanti confrontate con la popolazione nei DATI | A, con un campo strutturato | no: la popolazione c'è (`con_popolazione`, `rag.py:460`), la soglia è testo | nessuna trovata come errore (prove riuscite: `docs/fatto.md:166`; C10, pcl1:1399) | grande (campo e confronto, 3d) | riga tolta (con P1-43: 55; anche R62-63, 78, perderebbero l'oggetto) |
| P1-43 | 61 | Blocco della popolazione assente: dillo, non stimare | A: il codice sa se il blocco c'è | no | nessuna trovata | piccolo | vedi P1-42 |
| P1-44 | 62-63 | Soglia e popolazione con due citazioni distinte | B | sì: ogni numero cercato nella sua fonte (doppia) | una prova rossa per la citazione unica (`docs/fatto.md:175`) | — | niente |
| P1-45 | 66-68 | Chi chiede: privato o ente, con criteri | D: A = il router ha già scelto l'interrogazione (rev 18/11, punto 5); C | no | F1, P24 e P05 (pcl1) | medio | niente |
| P1-46 | 67 | Per un privato mai il profilo, mai "l'ente non rientra" | B (interrogazione per beneficiario e citazione del profilo con "non rientra") | no | F1 (pcl1) | piccolo | niente |
| P1-47 | 69 | Caso ambiguo: risposta per il privato più al più la riga fissa "Se a chiedere è il Comune…" | D: A = la riga si compone dai beneficiari; C = l'ambiguità | no | nessuna registrata in prova (rev 18/11, punto 5, è un caso ipotetico) | piccolo | riga accorciata (stima 30) |
| P1-48 | 70 | Mai un codice ATECO non dichiarato | B | sì: un codice non nella fonte è rosso (schemi "codice", `controllo.py:122`) (doppia) | C5, L02 (pcl1) | — | niente |
| P1-49 | 70 | Mai dimensione, forma giuridica o sede non dichiarate, nemmeno come ipotesi | D: B = parole d'ipotesi; C | no | C5, L02 (pcl1) | piccolo | niente |
| P1-50 | 70-72 | Condizione su un codice non dichiarato: riportala e invita a verificare | C | | | | |
| P1-51 | 75 | "ammesso se …": riporta la condizione, non un sì | D: A = il codice scrive la condizione (`ammissione`, `interrogazioni_bandi.py:273`); B = la condizione nella risposta; C | in parte (A) | nessuna trovata | piccolo | riga accorciata (21) |
| P1-52 | 75 | "beneficiari non ancora classificati": non sai, invita a verificare | A: la nota c'è già (`NON_CLASSIFICATI`, `NOTA_UNIONE`, `interrogazioni_bandi.py:62`) | in parte | nessuna trovata | piccolo | riga tolta (19) |
| P1-53 | 75 | A sportello: invito a verificare la disponibilità | A: `stato_sportello` scrive già "salvo esaurimento" (`interrogazioni_bandi.py:221`) | in parte | nessuna trovata | piccolo | riga tolta (16) |
| P1-54 | 76 | Elenchi con dati completi; non dire che non esistono altri bandi | D: A = il codice lo sa e lo scrive nell'intestazione (`interrogazioni_bandi.py:822`); B = "non esistono" | in parte | rev 18/11, punto 2 (P11) | piccolo | riga accorciata (45) |
| P1-55 | 77 | Bandi generici: nominali come possibili, mai "non esistono" | D: A = il codice sa quali righe sono generiche (con il campo 5, 3d); B = frase vietata | no | C2, L04 (pcl1); G5, P16 | piccolo (B), medio (A) | niente |
| P1-56 | 77 | Raggruppa per tipo di aiuto | C (A con il campo 5) | | | | |
| P1-57 | 77 | Al massimo 3-5 esempi, mai l'elenco completo | B (contare le etichette dei bandi citati) | no | nessuna trovata | piccolo | niente |
| P1-58 | 80 | Scaduti: mai come opportunità aperte | D: A = lo stato è calcolato; B = "aperto", "può ancora partecipare" | in parte (A) | sintomi di G5, C01 (pcl1) | piccolo | niente |
| P1-59 | 80 | La scadenza di uno scaduto si cita con l'etichetta del bando | B | sì: `citazione_generica` (doppia) | nessuna trovata | — | niente |
| P1-60 | 80 | Nota su annualità o finestre: riportala, a chi vale solo se lo dice | C | | | | |
| P1-61 | 80 | Nessuna indicazione: "l'archivio non dice se il bando riaprirà" | D: A = il codice sa se nota e righe di `scadenze_bando` ci sono; C | no | nessuna trovata | piccolo | riga accorciata (27) |
| P1-62 | 80 | Niente previsioni, mai "ricorrente" | D: B = la parola; C = previsioni | no | nessuna trovata ("nessun ricorrente", pcl1:1743) | piccolo | niente |
| P1-63 | 80 | La sezione non vale per "Scaduti, solo come storico" | A: il gruppo lo scrive il codice | no | rev 18/11, punto 6 (C02) | piccolo | riga tolta (15) |
| P1-64 | 83 | Lo "stato del bando" del frammento vale più del testo | D: A = calcolato e messo nell'intestazione (`con_stato_del_giorno`, `rag.py:451`; `rag.py:438`); B = "aperto" accanto a un frammento scaduto | sì, la parte A (doppia) | nessuna trovata | piccolo (B) | niente |

### P6 e P6b. Versione 1 (non nell'app)

| Id | Regola | Cl. | Già | Violazione | Costo | Prompt dopo |
|---|---|---|---|---|---|---|
| P6-01 | Prima di un sì o un no, un frammento o un dato deve parlare proprio del caso (stesso soggetto, momento, spesa) | D: B = il passo che decide copiato dal modello e controllato dal codice, con la parola chiave della domanda (soluzione strutturale e sua variante, `docs/coda.md`, 02/12); C | no | fermata 4, n 1 e n 13 (`docs/coda.md`, "Fermata 4 del 19e, esito") | medio-grande: catena, `ISTRUZIONI`, verificatore | riga accorciata, se il codice toglie il verdetto |
| P6-02 | Definizione di "regola vicina"; argomento diverso → QUANDO NON RISPONDERE | C | | | | |
| P6-03 | Beneficiari nei DATI che escludono il tipo di chi chiede: vale CHI CHIEDE, l'esclusione è un dato | D: A = se il tipo di chi chiede è noto (interrogazione per beneficiario), il codice confronta con `beneficiari_bando`; C = il tipo | no | nessuna trovata | medio | riga accorciata |
| P6-04 | Solo una regola vicina: niente sì o no; tre passi; riga "I documenti trovati non dicono"; pagina del bando | D: B = con la riga fissa, nessuna parola di verdetto nella stessa risposta; C = quando | no | fermata 4, n 13 e n 3 (portati a 0 dalla versione 1, `docs/coda.md`, giro 4.11) | piccolo | niente |
| P6-05 | Nessuna parola di rinforzo che il documento citato non usa; nessun riepilogo che dice di più | B (per le parole: la parola nella risposta e non in nessuna fonte citata) | no | le tre risposte sbagliate della fermata 4 (`docs/istruzioni-prova-v1.md`, "Da dove viene") | piccolo | niente |
| P6-06 | Un frammento di un altro bando (dal campo "atto") non vale per il bando della domanda; usarlo solo dicendolo | D: A = il codice conosce il bando di ogni frammento (`id_bandi`) e, con il filtro, quello della domanda; B = citazione senza "bando diverso" | in parte: filtro per bando (`bandi_da_filtrare`, `rag.py:126`) | fermata 4, n 3 (gemello) | piccolo-medio | riga accorciata (stima 40) |
| P6b-01 | Risposta parziale: se manca la parte che decide, vale CASI | C | | | | |

### P2. ISTRUZIONI_ROUTER

| Id | R | Regola | Cl. | Già | Violazione | Costo | Prompt dopo |
|---|---|---|---|---|---|---|---|
| P2-01 | 16 | Tabella VUOTA: nessuna interrogazione, niente documenti | A: lo stato lo scrive il codice (`stato_archivio`, `repertorio.py:192`) | no | nessuna trovata; affermazione non sapibile n. 7 (3e) | piccolo | riga tolta (25) |
| P2-02 | 19-21 | Solo un oggetto JSON con quella struttura | B | sì: `estrai_decisione`, `router.py:140` (doppia) | Correzione 1, A01 (pcl1) | — | niente |
| P2-03 | 23 | "documenti": true per regole, procedure, atti | C | | | | |
| P2-04 | 24 | Interrogazioni per i dati numerici | C | | | | |
| P2-05 | 25 | Le due cose insieme quando serve | C | | | | |
| P2-06 | 26 | Mai nomi di interrogazioni inventati | B | sì: `esegui_su`, `repertorio.py:159` (doppia) | nessuna trovata | — | niente |
| P2-07 | 31 | Domande su finanziamenti → interrogazioni sui bandi | C | | | | |
| P2-08 | 31 | "Possiamo partecipare" → `bandi_aperti_per_ente` | C | | | | |
| P2-09 | 31 | L'ente non va nei parametri | A | sì: `codice_ente` tolto e passato dal programma (`repertorio.py:166-172`) (doppia) | nessuna trovata | — | riga accorciata (10) |
| P2-10 | 31 | Altri soggetti → `bandi_per_beneficiario` con il codice del tipo | D: B = tipo nella lista (`interrogazioni_bandi.py:1105`); C | sì, la parte B | nessuna trovata | — | niente |
| P2-11 | 31 | Impresa senza settore → `altra_impresa`; niente codici per genere o età | D: B come sopra; C | sì, la parte B | Correzione 2, `impresa_femminile` (pcl1) | — | niente |
| P2-12 | 33 | Bando nominato → `dettaglio_bando`, "documenti": true; mai `bandi_per_tema` | D: A = il codice può cercare i titoli nella domanda (`trova_bandi_con_passo`); C = "per il suo oggetto" | no | C02 (rev 18/11, punto 4; `docs/piano-insieme-prova.md`) | medio | niente |
| P2-13 | 33 | Il tema è una categoria generale | C | | | | |
| P2-14 | 34 | Il nome dell'ente emittente non va in `id_bando` | A | in parte: `corrispondenza_parziale` tollera una parola mancante (`docs/fatto.md:178`) | "fondo strade MIT" (`docs/fatto.md:178`) | piccolo: togliere i nomi noti degli enti | riga accorciata (42) |

### P3. Descrizioni del repertorio

| Id | Voce | Regola | Cl. | Già | Violazione | Costo | Prompt dopo |
|---|---|---|---|---|---|---|---|
| P3-01 | `popolazione_anno` | "anno": intero | B | in parte: solo il nome del parametro (`TypeError`) | nessuna trovata | piccolo | niente |
| P3-02 | `bandi_in_scadenza` | "giorni": intero, predefinito 60 | B | in parte, come sopra | nessuna trovata | piccolo | niente |
| P3-03 | `bandi_scaduti_per_ente` | Solo come storico; mai per bandi aperti o in scadenza | D: B = in coppia con un'interrogazione sugli aperti; C | no | per l'uso sbagliato nessuna trovata (G1 è l'opposto: storico non chiesto, pcl1) | piccolo | niente |
| P3-04 | `bandi_per_beneficiario` | Un tipo diverso dall'ente, uno dei codici | D: B = codice nella lista; C | sì, la parte B | Correzione 2 (pcl1) | — | niente |
| P3-05 | `bandi_per_tema` | "tema": uno dei temi | B | in parte: un tema sconosciuto non è respinto, ripiega sui titoli (`bandi_per_tema`) | Correzione 2, temi inesistenti C04 e C11 (pcl1) | piccolo | niente |
| P3-06 | `dettaglio_bando` | Per identificativo o titolo | C | | | | |

### P4. ISTRUZIONI dell'estrattore

| Id | R | Regola | Cl. | Già | Violazione | Costo | Prompt dopo |
|---|---|---|---|---|---|---|---|
| P4-01 | 3 | Solo JSON | B | sì: `pulisci_json` e `_dati_grezzi`, `bandi.py:358`, `:425` (doppia) | nessuna trovata | — | niente |
| P4-02 | 6-7 | `natura`: bando o non bando, con motivo e prova | D: B = valore ammesso (`valida`, `bandi.py:899`); C = la decisione | sì, la parte B | nessuna trovata | — | niente |
| P4-03 | 7 | Non bando: altri campi vuoti | A | sì: `valida` si ferma (doppia) | nessuna trovata | — | riga accorciata (6) |
| P4-04 | 10-13 | Campi con prova: valore, confidenza, prova copiata di al più 25 parole | B | in parte: prova nella pagina (`_verifica_prove`, `bandi.py:691`); le 25 parole no | nessuna trovata | piccolo | niente |
| P4-05 | 14 | Scadenza = ultima data per la domanda, AAAA-MM-GG | D: B = formato e prova (bloccante); C = quale data | sì, la parte B | E2 (3f) | piccolo (valore nella prova) | niente |
| P4-06 | 15-17 | `a_sportello` con prova; sportello e data insieme non si contraddicono | D: A = `prova_sportello` lo corregge (`bandi.py:795`); B = prova bloccante; C | sì (doppia) | regola 2 della verifica del 12/11 (`scripts/manutenzione/applica_regole_verifica.py`) | — | niente |
| P4-07 | 18 | `pubblicato_il` e la sua origine | D: B = origine ammessa (`bandi.py:963`); C | sì, la parte B | correzione del 19/11, rievocazione (`scripts/manutenzione/correggi_da_testo.py`) | — | niente |
| P4-08 | 19 | `beneficiari`: la frase; se la pagina rimanda all'avviso, null e la prova del rimando | D: B = coerenza tra campo ed elenco (`valida`), `_rimando_all_avviso` (`bandi.py:550`); C | sì, la parte B | nessuna trovata | — | niente |
| P4-09 | 20 | `costo_min`, `costo_max`: del progetto | C | | | | |
| P4-10 | 21 | `contributo_perc`: percentuale massima, solo il numero | D: B = numero (`converti_importo`, `bandi.py:473`); C | sì, la parte B | Cultura, 100% (`scripts/manutenzione/importi_missione_comune.py`) | — | niente |
| P4-11 | 22 | `contributo_min`, `contributo_max`: del contributo | C | | | | |
| P4-12 | 23 | `dotazione`: complessiva | C | | | | |
| P4-13 | 27 | `titolo` completo | C | | | | |
| P4-14 | 28 | `ente` che emana | C | | | | |
| P4-15 | 29 | `tema`: una parola dell'elenco | B | no: il tema non è controllato contro `TEMI` | nessuna trovata | piccolo | niente |
| P4-16 | 30 | `programma` | C | | | | |
| P4-17 | 31 | `apertura` AAAA-MM-GG | B | sì: `normalizza_valore` (doppia) | nessuna trovata | — | niente |
| P4-18 | 32 | `scadenza_nota` | C | | | | |
| P4-19 | 33 | `territorio` | C | | | | |
| P4-20 | 34 | `premialita` | C | | | | |
| P4-21 | 35 | `riferimento_atto`: l'atto che approva e quelli che modificano, non graduatorie | D: B = i numeri d'atto stanno nella pagina; A = confronto con il registro degli avvisi; C | no | atti persi nella riestrazione del 12/11 (`scripts/manutenzione/correggi_atti.py`); Punti Digitale (3f) | piccolo | niente |
| P4-22 | 38-43 | `beneficiari_ammessi`: soggetto e frase copiati, tipi, condizioni, confidenza | B | sì: `_valida_beneficiari`, `bandi.py:562` (frase nella pagina, soggetto nella frase) (doppia) | vedi P4-72 | — | niente |
| P4-23 | 44-56 | Tipi solo dai 12 codici | B | sì: tipi fuori lista sono un problema bloccante (doppia) | nessuna trovata | — | niente |
| P4-24 … P4-57 | 58-92 | Le 34 corrispondenze dei termini (26 righe, da "enti locali" a "imprese o PMI") e dei soggetti generici (8 righe, da "privati" a "pubblico o privato") | A (34 regole) | sì: `TERMINI` e `GENERICI` (`src/estrazione/beneficiari.py:102`, `:142`), `tipi_da_termini`; il testo del prompt è generato da lì (`_elenco_termini`, `bandi.py:132`). I generici non aggiungono tipi a un soggetto già classificato (`bandi.py:630`): per loro la doppia difesa è parziale | nessuna trovata | — | righe tolte (303), da misurare: il modello assegna i tipi anche con queste righe |
| P4-58 | 84 | Generici solo se il bando non dice di più; una qualificazione restringe | C | | | | |
| P4-59 | 93 | `cittadini_famiglie` solo se il bando nomina le persone fisiche | A | sì: `GENERICI` senza `cittadini_famiglie`; regola 1 della verifica del 12/11 (`applica_regole_verifica.py`) (doppia) | verifica del 12/11 (stesso script) | — | riga tolta (27) |
| P4-60 | 94 | Forme associative ai tipi di chi le compone, mai `qualsiasi_soggetto` | D: A = la corrispondenza "reti, consorzi…" è in `TERMINI`; C | sì, la parte A | nessuna trovata | — | niente |
| P4-61 | 95 | Tipi sovrapposti: il più specifico | C | | | | |
| P4-62 | 96 | Enti religiosi: `terzo_settore` con la condizione | A | sì: `solo_ente_religioso`, `bandi.py:639` (doppia) | nessuna trovata | — | riga tolta (13) |
| P4-63 | 97 | `qualsiasi_soggetto` solo per un requisito senza tipo; condizioni obbligatorie; mai con una frase senza soggetto | D: B = scarti e sostituzioni (`bandi.py:600`, `:611`, `:618`, `:661`); C | sì, la parte B | nessuna trovata | — | niente |
| P4-64 | 98 | Condizioni scritte come requisito del richiedente | C | | | | |
| P4-65 | 101-102 | `interventi`: genere e frase copiata | B | sì: `_valida_interventi`, `bandi.py:728` (doppia) | nessuna trovata (il campo sbagliato del Pmi EU-Blending, `docs/controllo-dati-contro-avvisi.md`, è un errore di contenuto, C) | — | niente |
| P4-66 | 103 | Soggetti dell'intervento dopo "solo" | C | | | | |
| P4-67 | 104 | Elenco vuoto se non descritti | C | | | | |
| P4-68 | 107 | `cumulabilita`: clausola e frase | B | sì: `_valida_cumulabilita`, `bandi.py:763` (doppia) | nessuna trovata | — | niente |
| P4-69 | 110 | `scadenze` solo con più date | D: B = almeno due voci; C | no | nessuna trovata | piccolo | niente |
| P4-70 | 111-115 | Struttura e formato delle scadenze | B | sì: `_valida_scadenze`, `bandi.py:820` (doppia) | nessuna trovata | — | niente |
| P4-71 | 116 | "domanda" o "fase_successiva"; la scadenza del bando è l'ultima "domanda" | D: A = `scadenza_dalle_righe`, `bandi.py:882`; C = il genere | sì, la parte A | nessuna trovata | — | riga accorciata (stima 15) |
| P4-72 | 120 | Frasi copiate parola per parola, un tratto continuo | B | sì: `frase_nel_testo` (`beneficiari.py:228`) per ogni frase (doppia) | frase alterata e scartata, contributi per la distribuzione dei giornali (`correggi_da_testo.py`, 24/11) | — | niente |
| P4-73 | 120 | In un elenco, solo la voce del soggetto | C | | | | |
| P4-74 | 122 | Scadenza della domanda, non della rendicontazione | C | | | | |
| P4-75 | 122 | Proroga: data prorogata e spiegazione | C | | | | |
| P4-76 | 122 | Campo strutturato contro testo: vale il testo, segnala, confidenza bassa | D: A = il codice legge già il campo della pagina (`scadenza_dichiarata`, `src/estrazione/scadenza.py:92`, usato solo nella preselezione) e può confrontarlo; C | no | nessuna trovata (la regola è applicata nella nota degli incentivi ai datori di lavoro, `correggi_da_testo.py`, 24/11) | piccolo | riga accorciata (stima 20) |
| P4-77 | 122 | Due date per la stessa domanda: tutte e due nella nota | C | | | | |
| P4-78 | 124 | Beneficiari dal paragrafo, mai dal tag | C | | | | |
| P4-79 | 124 | Partner e raccoglitori non sono beneficiari | C | | | | |
| P4-80 | 126 | Quattro grandezze distinte (dotazione, costo, contributo, percentuale) | D: B = il valore compare nella sua prova, e la prova ha un solo importo; C | no | E3-E5 (3f); "Contributo minimo" sopra la dotazione degli apistici (`docs/ricognizione-voci-bandi.md`, parte 2) | piccolo | niente |
| P4-81 | 126 | Percentuale: non la quota garantita di un prestito | C | | | | |
| P4-82 | 126 | Abbattimento degli interessi non è `contributo_perc` 100; il mutuo non è `contributo_max` né `costo_max` | D: B = prova con "interess" o "mutuo" e il valore 100 o un tetto di mutuo; C | no | Cultura, 100% (`importi_missione_comune.py`, 13/11) | piccolo | niente |
| P4-83 | 126 | Nel dubbio: null e confidenza bassa | C | | | | |
| P4-84 | 128 | Dato non nel testo: null; non dedurre | D: B = il valore compare nella prova; C | in parte: la prova sta nella pagina, il valore non si controlla | E2 (3f) | piccolo | niente |

### P5. Contesti per frammento (solo conti e regole A o B)

16 regole: 0 A, 10 B, 4 C, 2 D. Quasi tutte le B sono già controllate
dal programma che genera i contesti (`controlla_contesto`,
`scripts/diagnostica/genera_contesti.py:1303`): doppia difesa. Violazioni
registrate: 258 contesti su 871 (29,6%) con violazioni su numeri o
gemello nella prima generazione (`docs/coda.md`, "Passo 19d: misura del
recupero sugli avvisi", voce 13, "Terza mossa: contesto per frammento",
punto 1, "Prima generazione").

| Regola (riga) | Cl. | Già |
|---|---|---|
| Titolo, atto e parte non riscritti (R1) | B | in parte (segni del gemello) |
| Quattro righe, testo semplice (R3) | B | sì, "fuori formato" |
| DOVE come nel documento, altrimenti "non indicato" (R4) | D (B = numeri di struttura; C) | sì, la parte B |
| ARGOMENTO: 1-3 voci dell'elenco, "altro:" solo se nessuna (R5) | B | sì, "argomento non ricondotto", "più di 3 voci" |
| PAROLE: 5-10, senza numeri né nome del bando (R7) | B | in parte (i numeri sono controllati in ARGOMENTO e SERVE A) |
| ARGOMENTO e SERVE A tra 30 e 60 parole (R9) | B | sì, "troppo lungo" |
| Nessun numero o data che il frammento non ha (R12) | B | sì, "numero non nel frammento" |
| DOVE: solo numeri di struttura (R13) | B | sì |
| Non nominare altri bandi, allegati o azioni (R14) | D (B = segni del gemello; C) | sì, la parte B |
| Niente nomi di persone, email, telefoni (R15) | B | sì, "contatti" |
| Non riassumere né ripetere il frammento (R16) | B | sì, "copiato dal frammento" |
| Non scrivere domande (R17) | B | sì, "domanda" |
