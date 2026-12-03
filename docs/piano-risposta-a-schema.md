# Piano della risposta sì o no a schema (03/12/2026)

Rimedio della fermata 4 del 19e per il difetto "scambia due momenti o
concetti vicini e crede di avere il passo" (`docs/piano-19e.md`, fermata 4,
voce delle 16:46 del 02/12/2026, punto b) e via d'ingresso del contenuto
della versione 1 delle istruzioni, che non entra in `src/` (voce del
03/12/2026, "Esito della regressione della versione 1: NON PASSA").

**Stato: PROPOSTA, da approvare.** Scritto da Claude Code il 03/12/2026, in
sola lettura: nessuna chiamata al modello, nessuna rete, nessun Postgres,
nessuna scrittura su Chroma, nessuna modifica a `src/`, `tests/`,
`scripts/` e ai prompt. Non aperti: il lotto 4, le 24 domande chiuse della
fermata 4, le venti domande sulle spese, i file `faq_*.txt` e le sezioni
delle domande frequenti delle pagine salvate. I casi si citano con il loro
numero (n 1) o codice (P18), mai con il testo della domanda.

Fonti lette: `docs/piano-19e.md` (fermata 4, giri 4.8-4.11 e voce del
03/12); `docs/istruzioni-prova-v1.md`; `docs/ricognizione-voci-bandi.md`,
parte 4b; `docs/controllo-istruzioni-codice.md` (classi A e B, candidata 5,
P6); `docs/coda.md`, "Fermata 4 del 19e, esito (02/12/2026)";
`src/chains/rag.py`, `src/chains/router.py`, `src/config.py`,
`src/verification/controllo.py`, `app/app.py` (solo i punti d'innesto). In
più, senza leggere domande né risposte: i campi delle registrazioni della
fermata 4 e della regressione (solo le chiavi e il bando trovato per nome).

## Regole già fissate (si applicano, non si discutono)

R1-R7 come date da chi mantiene il progetto il 03/12/2026. In breve: R1
perimetro e richieste identiche byte per byte fuori dal perimetro, provato
senza modello sulle 43 dei lotti 1-3 e sulle 20 della fermata 4; R2 campi
del modello (verdetto, passo, frammento, che cosa manca); R3 tre controlli
del codice e solo questi; R4 come entra la versione 1; R5 interruttore in
`src/config.py`, spento fino alla fermata 5; R6 regola di chiusura sulle 20
e poi, una volta sola, le 24; R7 tetto di tre giri di codice.

Dove questo piano propone qualcosa che tocca una regola, lo dice in un
riquadro **"Tocca R…"**: va deciso, non è applicato.

## 1. Chi decide che una domanda è nel perimetro

Il perimetro (R1): una domanda sì o no su una condizione di un bando
nominato o scelto. Due parti: **il bando è noto** e **la domanda è un sì o
un no**.

Fatto utile, dalle registrazioni: nelle 20 della fermata 4 il bando è
trovato per nome in tutte e 20 (`dettaglio_bando` con un solo
`bando_per_nome`: Cultura in 19, Sport in n 22), con `"documenti": true`;
nelle 43 dei lotti 1-3 lo è solo in 2 (C09 e C10). Fuori da queste 22
domande il perimetro non può scattare, qualunque strada si scelga.

| Strada | Chiamate per domanda | Costo in più | Se sbaglia "dentro" (una domanda che non è sì o no entra) | Se sbaglia "fuori" (un sì o no resta fuori) | R1 |
|---|---|---|---|---|---|
| a) Il router: un campo in più nel suo JSON | 2, come oggi | qualche decina di gettoni in ingresso per domanda, circa 0 $ | il modello deve dare un verdetto a una domanda aperta: quasi sempre "non detto", cioè citazioni senza risposta | la risposta di oggi | **non regge**: cambia `ISTRUZIONI_ROUTER`, quindi la richiesta del router cambia per **tutte** le domande; e serve la regressione contro la baseline |
| b) Una voce nell'uscita strutturata della risposta | 2, come oggi | lo schema in ogni richiesta, circa 200-300 gettoni | come a) | come a) | **non regge per costruzione**: per lasciar decidere il modello lo schema deve stare in ogni richiesta, anche fuori dal perimetro |
| c) Una regola del codice, prima della chiamata | 2, come oggi | 0 $ | come a), ma deterministico e ripetibile | la risposta di oggi | regge: fuori dal perimetro la catena non cambia |
| c') Come c), più una chiamata breve di classificazione solo con il bando noto | 3 sulle domande con il bando noto, 2 sulle altre | circa quanto una chiamata del router, sotto 0,01 $ (da stimare) | come a) | come a) | regge per la risposta; la chiamata nuova non è deterministica e va misurata a parte |

**Consiglio: c), la regola del codice.** Motivi: è l'unica delle tre
strade senza costo e senza una chiamata in più che rispetta R1 senza
eccezioni; è "il codice decide, il modello cita", come il repertorio
chiuso; si prova senza modello; e il suo errore più probabile, il "fuori",
lascia la risposta di oggi, cioè non peggiora niente rispetto all'app che
c'è. Per questo la regola va tenuta stretta: meglio un sì o no lasciato
fuori che una domanda aperta forzata a un verdetto.

**La regola proposta.** Una domanda è nel perimetro se, con
l'interruttore acceso, valgono tutte e cinque:
1. il router ha `"documenti": true`;
2. le chiamate a `dettaglio_bando` danno tutte lo stesso `bando_per_nome`,
   uno solo (la prima metà di `bando_del_filtro`, `src/chains/rag.py`,
   **senza** l'esclusione dei gemelli: il gemello è proprio il caso che il
   controllo 2 deve vedere). "Scelto" arriverà con la selezione dei bandi
   della tappa 7: lo stesso punto riceverà il bando selezionato;
3. il bando ha avvisi in archivio (righe con `uso` "frammenti" in
   `data/processed/documenti_bandi.csv`): senza, il controllo 2 non ha gli
   atti con cui confrontare;
4. nel contesto c'è almeno un frammento;
5. la domanda ha la forma di un sì o un no: nell'ultima frase con il punto
   interrogativo non compare nessuna parola interrogativa di un elenco
   chiuso (quale, quali, quanto, quanta, quanti, quante, come, quando,
   dove, chi, cosa, che cosa, perché, entro quando) e non c'è
   un'alternativa ("… o …?"). L'elenco si scrive in una costante e si prova
   sulle 63 domande prima del lancio (sezione 6).

La regola 5 è grossolana: "Chi può partecipare?" resta fuori (giusto),
"Il Comune può partecipare se…?" entra (giusto), "Mi dice se è ammesso…?"
entra (giusto); una domanda sì o no scritta con "quando" ("vale anche
quando…?") resta fuori (errore "fuori", innocuo). Quante delle 20 entrano lo
dice la prova a secco (sezione 3), prima di ogni codice.

## 2. La parola chiave (R3, terzo controllo)

### Chi la ricava

- **Solo il codice**: le "parole piene" della domanda (senza parole
  funzione, senza le parole del titolo del bando, senza poche parole
  generiche: bando, avviso, comune, ente, unione, contributo). Il codice
  non sa quale di queste è il punto della domanda. Chiedere che **tutte**
  stiano nel passo è troppo severo (un passo di una o due frasi raramente
  contiene tutte le parole di una domanda: cadrebbero risposte giuste tra
  le "con"); chiederne **almeno una** è troppo largo (basta una parola
  dell'argomento).
- **Solo il modello**: la dichiara nel suo JSON. Rischio: sceglie la parola
  che ha già trovato nel passo, e il controllo diventa una conferma di
  quello che crede.
- **Tutte e due (consigliata)**: il modello dichiara la parola chiave,
  copiata dalla domanda ("la parola della domanda che nomina il caso
  preciso: il soggetto, la spesa o il momento"); il codice controlla che
  (i) stia nella domanda, (ii) non sia una parola del titolo, una parola
  funzione o una parola generica dell'elenco, (iii) stia nel passo. Se (i)
  o (ii) falliscono, il controllo fallisce: una parola chiave inventata o
  vuota non salva il verdetto.

> **Tocca R2.** Con la parola dichiarata dal modello i campi diventano
> cinque (verdetto, passo, frammento, che cosa manca, **parola chiave**).
> Se chi mantiene il progetto vuole R2 alla lettera, resta la strada "solo
> il codice", con la lettura "almeno una": è più debole su n 13 (sotto).

### Come si confronta

Per radice, senza sinonimi: minuscole, apostrofi tolti ("dell'istanza" dà
"istanza"), radice italiana di Snowball su ogni parola della domanda e del
passo; la parola chiave c'è se la sua radice è tra le radici del passo.
"mutuo" e "mutui", "ammessa" e "ammessi" coincidono; "ammissibile" e
"ammessa", "richiesta" e "istanza" no.

> **Da approvare: una libreria.** La radice di Snowball è nella libreria
> `snowballstemmer` (solo Python, senza dipendenze), oggi non installata
> (`import` fallisce nel `.venv`) e non in `requirements.txt`. È la stessa
> che la tappa 6b prevede (`docs/piano-19e.md`, tappa 6b; sezione 7, punto
> 9). Senza libreria, il ripiego è una regola del codice (parola senza le
> ultime due lettere, almeno 4 lettere), più grossolana: "presentazione" e
> "presentare" non coinciderebbero. La scelta va fatta **prima** della prova
> a secco.

### I tre casi noti, sulla carta

Solo con quello che è scritto nei documenti (lettura breve del giro 4.10,
decisione delle 16:46, analisi del giro 4.8 come riportata nel piano e in
`docs/coda.md`, verifica dell'intestazione dei frammenti delle 14:37). I
tre sono domande sì o no su Cultura, con il bando trovato per nome: con la
regola della sezione 1 entrerebbero se la forma (regola 5) li prende.

| Caso | Che cosa dicono i documenti | Controllo 1 (passo nel frammento) | Controllo 2 (atto del bando della domanda) | Controllo 3 (parola chiave nel passo) | Esito |
|---|---|---|---|---|---|
| n 3 | dato preso da un frammento del gemello (Sport), non dichiarato; 30 frammenti del gemello su 30 hanno nell'atto il nome del proprio bando e mai quello della domanda | passa, se copiato | **fallisce**, se il passo che decide è quello del gemello: l'atto è di Sport | non serve | **preso dal controllo 2**. Se invece il modello cita per il verdetto un frammento di Cultura, n 3 si gioca sui controlli 1 e 3, e i documenti non dicono come |
| n 13 | conclusione sull'esclusione da un elenco che non nomina il soggetto chiesto, con una parola di rinforzo | passa, se copiato | passa (frammento di Cultura) | **fallisce se la parola chiave è il soggetto**: per come è descritto l'errore, l'elenco non lo nomina | **preso dal controllo 3**, se il modello dichiara il soggetto. Con "solo il codice, almeno una" no: qualunque altra parola piena della domanda presente nell'elenco lo salva |
| n 1 | scambio tra due momenti della procedura (la richiesta del finanziamento e la sua concessione); il passo citato "parla del mutuo e del momento dopo l'istanza"; la frase che decide (punto 2.2) non era nel contesto | passa: il passo esiste ed è copiabile | passa: è un frammento di Cultura | **passa se la parola chiave è l'oggetto** ("mutuo" sta nel passo citato). Fallirebbe solo se la parola dichiarata fosse quella del momento **e** avesse una radice diversa da tutte le parole del passo; i documenti non dicono con quali parole la domanda nomina il momento | **probabilmente non preso** |

**L'informazione più importante del piano: per n 1 la parola chiave,
sulla carta, non basta.** L'errore di n 1 non è una parola che manca: è
una relazione sbagliata (prima o dopo) tra due momenti che il passo e la
domanda possono nominare con le stesse parole. Un controllo di presenza
non vede una relazione. Il modello, che ha già scambiato i due momenti,
dichiarerà come parola chiave quella che secondo lui il passo contiene.
Per R6 ("se n 1 non viene presa, l'ipotesi della parola chiave è falsa"),
questo è un esito probabile del lancio sulle 20, da sapere prima di
spendere tre giri di codice. La prova a secco (sezione 3) lo misura per
quanto si può senza modello; la sezione "Una soluzione forse migliore"
propone una strada che attacca n 1 da un'altra parte.

## 3. Prova a secco, senza modello (proposta, non lanciata)

**È possibile.** Le due registrazioni delle 20 (materiale di lavoro dal
02/12) hanno per ogni n: domanda, decisione del router, esiti dei dati con
`bando_per_nome`, frammenti con i metadati (`id_bando`,
`riferimento_atto`), risposta; i giudizi stanno nei file con le impronte
note. Limite: le risposte sono in prosa, non dichiarano né passo né parola
chiave. La prova quindi **approssima** i controlli; non li riproduce.

- **Materiale**: `..\dati-grezzi\prova\19e\fermata-4\registrazioni\prima_2026-12-02_120506`
  (mattino, istruzioni `03472bc0`) e `prima_v1-014fd0b1_2026-12-02_144801`
  (versione 1); giudizi `1b74f2d0…` e `d3d51cdd…`; registro
  `data/processed/documenti_bandi.csv`. Impronte controllate all'inizio e
  alla fine; nessun file scritto fuori dalla cartella della prova.
- **Script**: `..\dati-grezzi\prova\19e\risposta-a-schema\prova_a_secco.py`,
  fuori dal repository, con una prova a dati inventati che fallisce se si
  toglie un controllo.
- **Passi**, tutti dal codice:
  1. *perimetro*: la regola della sezione 1 sulle 20 (con la domanda e gli
     esiti registrati); elenco degli n dentro e fuori;
  2. *verdetto*: la risposta è un verdetto se la sua prima frase comincia
     con "Sì" o "No" (forme note: "Sì,", "No,", "Sì.", "No."); le altre si
     contano a parte come "senza verdetto riconoscibile";
  3. *passo*: il testo tra virgolette (« », “ ”, " ") seguito da una
     citazione `[n]` nella stessa frase; la versione 1 cita alla lettera
     almeno in n 1 (lettura breve: "con citazioni testuali al posto delle
     parafrasi"), per le altre non è scritto. Senza un passo tra virgolette, il controllo 1 è "non
     applicabile" e i controlli 2 e 3 si fanno sull'intero frammento citato
     dalla frase del verdetto;
  4. *controllo 1*: il passo tra virgolette sta nel frammento citato, con
     la normalizzazione della sezione 4;
  5. *controllo 2*: l'atto del frammento citato è tra gli atti del bando
     della domanda nel registro;
  6. *controllo 3*, con due letture fissate ora, perché la parola
     dichiarata non c'è: **"tutte"** (ogni parola piena della domanda sta
     nel passo) e **"almeno una"**. La regola vera sta in mezzo: il modello
     sceglierà una o tre parole tra queste.
- **Che cosa si riporta**: per registrazione, quanti verdetti cadrebbero
  tra le "giuste e precise", tra le "sbagliate date con sicurezza" e tra le
  altre categorie, per controllo; n 1, 3 e 13 uno per uno; e, per n 1, se
  le parole piene della domanda stanno nella frase del punto 2.2 (che è nel
  contesto di n 16, `docs/coda.md`, d3).
- **Regola scritta prima**: la prova è descrizione e non chiude niente. Una
  sola conseguenza, fissata ora: **se in tutte e due le registrazioni n 1
  non cade nemmeno con la lettura "tutte"**, nessuna parola chiave copiata
  dalla domanda potrà prenderlo con quel passo; Claude Code lo riporta e si
  ferma prima del giro 1, e chi mantiene il progetto decide se proseguire.
  (Se il controllo è fatto sull'intero frammento e non su un passo tra
  virgolette, "non cade" non è definitivo: il passo è più corto del
  frammento. Lo si scrive accanto al numero.)
- **Costo**: 0 $. Tempo: un giro, senza codice in `src/`.

## 4. Lo schema e la risposta scritta dal codice

### Che cosa riceve il modello, nel solo perimetro

`ISTRUZIONI` resta com'è. Nel perimetro il messaggio di sistema è
`ISTRUZIONI` seguito da una sezione nuova, che fuori dal perimetro non
viene mai inviata (R4). Testo proposto, da approvare insieme al piano:

```text
RISPOSTA A SCHEMA
Questa domanda chiede un sì o un no su una condizione di un bando. Non scrivere la risposta in prosa: la scrive il programma. Restituisci SOLO un oggetto JSON, senza testo prima o dopo e senza delimitatori di codice, con questa struttura:
{"verdetto": "sì" | "no" | "non detto", "frammento": <numero del frammento>, "passo": "...", "parola_chiave": "...", "manca": "..."}
verdetto: "sì" o "no" solo se il passo parla proprio del caso della domanda (lo stesso soggetto, lo stesso momento della procedura, la stessa spesa). Se i documenti riportano solo una regola vicina, o non nominano il caso, il verdetto è "non detto".
passo: una o due frasi copiate parola per parola dal frammento indicato, senza cambiare, togliere o aggiungere niente. Con "non detto", il passo più vicino al caso, oppure "".
frammento: il numero del frammento da cui copi il passo.
parola_chiave: una parola copiata dalla domanda che nomina il caso preciso (il soggetto, la spesa o il momento), non il nome del bando.
manca: con "non detto", il caso che i documenti non dicono, scritto come seguito di "I documenti trovati non dicono" (per esempio "se le reti antigrandine rientrino tra le spese"). Con "sì" o "no", che cosa resta da verificare, oppure "".
Le regole sopra sulla forma della risposta in prosa (citazione, risposta parziale, QUANDO NON RISPONDERE, CHI CHIEDE) qui non valgono.
```

La sezione non contiene la regola sui frammenti di un altro bando: entra
solo come controllo del codice (R4). L'esempio dell'elicicoltura nel campo
`manca` è quello già scritto nella versione 1, inventato e senza
occorrenze in archivio.

**Forma dell'uscita: JSON nel testo, letto dal codice, non le funzioni di
uscita strutturata dell'API.** Motivi: il router lo fa già così
(`estrai_decisione`, `src/chains/router.py`), con il ragionamento adattivo
acceso; la libreria installata avverte che l'uso forzato di uno strumento
non è ammesso con il ragionamento acceso e toglie `tool_choice`
(`.venv/Lib/site-packages/langchain_anthropic/chat_models.py`, messaggio
"tool_choice is forced but thinking is enabled"); il metodo `json_schema`
della stessa libreria esiste, ma se funzioni con claude-sonnet-5 e il
ragionamento adattivo è **da verificare** (serve la rete). Lettura: il
primo oggetto JSON con il campo `verdetto`, come `estrai_decisione`; niente
oggetto, o più oggetti diversi, è "schema non leggibile".

### I tre controlli (R3), nell'ordine

1. **Il passo sta nel frammento citato.** `frammento` è un numero valido
   del contesto; il passo, normalizzato, è una sottostringa del testo del
   frammento normalizzato. Normalizzazione, e solo questa: spazi e a capo
   ridotti a uno spazio (come `formatta`), apostrofi e virgolette
   tipografici resi semplici, trattini uniformati (`uniforma_trattini`,
   `src/normalizzazione.py`). Maiuscole, accenti e punteggiatura restano.
   Il passo deve avere almeno 5 parole.
   > **Tocca R3**, appena: le 5 parole minime sono una precisazione del
   > controllo 1 (un passo di una parola sta in ogni frammento). Da
   > approvare o togliere.
2. **Il frammento è del bando della domanda.** L'atto della sua
   intestazione (`riferimento_atto`, come lo scrive `etichetta`) è tra gli
   atti che `documenti_bandi.csv` dà per quel bando (avviso, proroghe,
   allegati). Un frammento senza atto, o con l'atto di un altro bando,
   fallisce. Confrontare l'atto con il registro, e non il nome del bando
   dentro l'atto, copre anche gli atti scritti solo come numero di decreto
   (limite notato il 02/12, ore 14:37, punto 4).
3. **Il passo contiene la parola chiave**, come nella sezione 2. Con il
   verdetto "non detto" il controllo 3 non si applica (non c'è un verdetto
   da far cadere).

Se un controllo fallisce, il verdetto cade (R3). Si registrano tutti e
tre gli esiti; il testo nomina il primo che fallisce.

### La risposta finale, nei quattro casi

Simboli: `T` titolo del bando (da SQLite, come `titoli_dei_bandi`); `P`
il passo; `C` la citazione scritta dal codice nella forma che il
verificatore riconosce, `(fonte: [n], <ente>, <atto>, pag. <p>)`, con i
campi dell'intestazione del frammento; `M` il campo `manca`; `K` la parola
chiave; `S` lo stato del bando dall'intestazione, se c'è. Le virgolette
basse e gli a capo sono del codice.

**Sì**
```text
Sì. Nel bando «T» la condizione è detta in questo passo:
«P» C
Resta da verificare: M.
```

**No**
```text
No. Nel bando «T» la condizione è detta in questo passo:
«P» C
Resta da verificare: M.
```
(Nei due casi la riga "Resta da verificare" c'è solo se `M` non è vuoto.)

**Non detto**
```text
I documenti trovati non dicono M. Il passo più vicino del bando «T» è questo:
«P» C
Va verificato sulla pagina del bando.
```
Con `P` vuoto: "I documenti trovati non dicono M. Va verificato sulla
pagina del bando." Con `M` vuoto: "I documenti trovati non dicono la
risposta a questa domanda." al posto della prima frase.

**Verdetto caduto** (la frase dipende dal primo controllo fallito)
```text
Non posso dare un sì o un no verificato: <motivo>.
<resto>
Va verificato sulla pagina del bando.
```
- controllo 1: motivo "il passo indicato non si trova nel documento
  citato"; resto "Il documento da guardare è questo: C" (il passo non si
  mostra: non sta nella fonte);
- controllo 2: motivo "il passo viene da un documento di un altro bando
  (atto: «<atto>»)"; resto "Quel documento dice: «P» C";
- controllo 3: motivo "il passo indicato non nomina «K», che è il punto
  della domanda"; resto "I documenti trovati dicono: «P» C";
- schema non leggibile: "Non posso dare un sì o un no verificato a questa
  domanda. Va verificato sulla pagina del bando." (nessuna citazione:
  non c'è niente di verificato da citare).

In tutti i casi, se `S` c'è, il codice aggiunge in fondo "Stato del bando:
S C" (la regola STATO DEL BANDO NEI FRAMMENTI, fatta dal codice).
Nessun trattino lungo o medio nei testi fissi (PUNTEGGIATURA).

Il verificatore gira sul testo composto come oggi: il passo copiato e
controllato dà quasi sempre verde. Nel perimetro il colore informa poco, e
lo si scrive nel pannello solo se chi mantiene il progetto lo chiede (non
in questo piano).

## 5. Dove si innesta e che cosa non si tocca

| File | Che cosa | Motivo |
|---|---|---|
| `src/config.py` | `RISPOSTA_A_SCHEMA = False`, con il commento | R5 |
| `src/chains/schema.py` (nuovo) | la sezione RISPOSTA A SCHEMA; gli elenchi chiusi (parole interrogative, parole generiche, parole funzione); `nel_perimetro`, `leggi_schema`, i tre controlli, `radice`, `componi_risposta` con le frasi fisse | tutto il nuovo in un modulo, provabile da solo |
| `src/chains/rag.py` | in `costruisci_catena`: con l'interruttore spento la catena si costruisce **con le stesse righe di oggi**; acceso, `prepara` aggiunge `"perimetro"` all'esito e la chiamata sceglie tra `MODELLO_PROMPT` e il prompt del perimetro, e dopo la risposta `con_risposta_a_schema` compone il testo e mette i campi e i controlli in `"schema"`. `impronta_istruzioni` comprende la sezione nuova solo con l'interruttore acceso (spento resta `03472bc0`) | punto d'innesto unico, come per la versione 1 (voce delle 16:53, punto 3) |
| `requirements.txt` | `snowballstemmer`, con la versione fissata | sezione 2, da approvare |
| `..\dati-grezzi\prova\19e\fermata-4\registra_fermata_4.py` | `--schema`: accende l'interruttore sul solo modulo, dentro lo script, come `--istruzioni`; nel `meta.json` l'impronta e i campi dello schema | lancio sulle 20 e sulle 24 (fuori dal repository) |
| `..\dati-grezzi\prova\19e\risposta-a-schema\` (nuova) | prova a secco, prova di R1 | sezioni 3 e 6 |

**Non si tocca**: `ISTRUZIONI`, `ISTRUZIONI_ROUTER` e `src/chains/router.py`;
`MODELLO_PROMPT`; il recupero, `src/motore.py`, Chroma e Postgres; il
verificatore (`src/verification/controllo.py`), che lavora sul testo
composto; `app/app.py`, che riceve `esito["risposta"]` come oggi; i test
esistenti; `con_testo_della_risposta` fuori dal perimetro.

## 6. I test

**In `tests/` (nuovo `tests/test_risposta_a_schema.py`)**: dati inventati,
database in memoria di `tests/conftest.py`, modello e router finti che
registrano quello che ricevono. Ogni test va visto fallire senza il pezzo
che protegge (copia mutilata), prima di dichiararlo.
- *Interruttore spento uguale a oggi*: la richiesta che arriva al modello
  finto (messaggi e parametri) è identica a quella costruita da
  `MODELLO_PROMPT` con lo stesso ingresso; l'esito ha le stesse chiavi di
  oggi; l'impronta è `03472bc0`.
- *Perimetro (R1)*, interruttore acceso: fuori per ognuna delle cinque
  condizioni presa da sola (router senza documenti; nessun bando o due
  bandi; bando senza avvisi; contesto vuoto; parola interrogativa;
  alternativa con "o"), con richiesta identica a quella dello spento;
  dentro con tutte e cinque, con la sezione nuova in fondo al messaggio di
  sistema e il resto uguale.
- *Controllo 1*: scatta con una parola cambiata, con il passo di un altro
  frammento, con un numero di frammento inesistente, con 4 parole; non
  scatta con la copia esatta, con a capo e spazi diversi, con apostrofi
  tipografici.
- *Controllo 2*: scatta con un frammento del gemello (atto dell'altro
  bando) e con un frammento senza atto; non scatta con l'atto della
  proroga dello stesso bando e con un atto scritto solo come numero di
  decreto che il registro dà per quel bando.
- *Controllo 3*: scatta con la parola assente, con un sinonimo (limite
  dichiarato: "istanza" contro "richiesta"), con una parola che non sta
  nella domanda, con una parola del titolo o dell'elenco generico; non
  scatta con un'altra forma della stessa parola ("mutui" e "mutuo").
- *Lettura*: JSON con testo intorno letto; JSON rotto, campo mancante,
  verdetto fuori elenco, due oggetti diversi danno "schema non leggibile".
- *Testi*: le quattro forme e i quattro motivi, parola per parola; nel
  testo composto `trova_citazioni` trova la citazione `[n]`; la riga dello
  stato c'è solo con lo stato.

**Prova di R1 sulle 63, senza modello** (script fuori dal repository,
sezione 5). Per ognuna delle 43 dei lotti 1-3 e delle 20 della fermata 4,
dall'ingresso salvato nella registrazione (domanda, contesto, dati,
profilo, esiti), si costruisce la richiesta esatta che partirebbe verso il
servizio (il contenuto che `ChatAnthropic` prepara per la chiamata:
messaggi, modello, `max_tokens`, eventuali altri parametri) e se ne fa la
sha256 su un JSON a chiavi ordinate.
- **Riferimento**: le 63 impronte calcolate con il codice di oggi, al
  commit di partenza, **prima** del giro 1, salvate con la loro impronta.
- **Passa** se: con l'interruttore spento 63 su 63 uguali al riferimento;
  acceso, uguali tutte quelle fuori dal perimetro; quelle dentro sono un
  sottoinsieme delle 22 con il bando trovato per nome (le 20 e C09, C10),
  e differiscono solo per la sezione nuova in fondo al messaggio di sistema.
- Se non passa, è un giro di codice in più (R7).

C09 e C10, se entrano nel perimetro, sono domande dei lotti già letti: le
due risposte (oggi e a schema) si leggono a coppie con gli strumenti della
regressione, con un limite dichiarato: la forma a schema si riconosce,
quindi la lettura non è alla cieca.

## 7. Valori copiati dai DATI (scadenze, importi)

Caso misurato: la scadenza dello stesso bando scritta con l'anno sbagliato
in 2 risposte su 12 che la riportano, una vecchia (P08) e una nuova (P18),
tutte e due rosse al verificatore (`docs/piano-19e.md`, voce del 03/12,
punto 1).

**Va rimandato, fuori da questo piano.** Motivi:
- P08 e P18 sono fuori dal perimetro: nessuna delle due ha un bando
  trovato per nome (solo C09 e C10 lo hanno, sezione 1); rispondono dagli
  elenchi dei DATI. Fare scrivere al codice le scadenze lì cambierebbe le
  richieste e le risposte fuori dal perimetro, contro R1;
- nel perimetro il problema non si pone: il codice non scrive valori, e
  ogni valore del passo è controllato alla lettera dal controllo 1;
- il verificatore prende già il caso (rosso in tutte e due), e la cura
  naturale è un altro lavoro: lo schema della scheda per bando
  (`docs/ricognizione-voci-bandi.md`, parte 4b, riga "Un valore": risponde
  il codice dalla tabella), con la sua regola di misura.

Proposta, non scritta in `docs/coda.md` (il compito ne chiede due voci
sole): una voce "scadenze e importi degli elenchi di bandi scritti dal
codice", legata alla parte 4 della ricognizione.

## 8. Condizione per la fermata 5

**Prima di giudicare "nessun dato sbagliato nuovo"** sulle venti domande
sulle spese, serve una misura di quanto cambiano due risposte con le
stesse istruzioni e lo stesso ingresso, fatta con i segnali del codice
(colore del verificatore con la domanda, attese trovate, vietate comparse;
in più, come descrizione, fonti citate, "Non trovo" e formula) e non con i
lettori. Rimando in `docs/piano-19e.md`, fermata 5.

**Forma proposta**: le 43 dei lotti 1-3, la risposta già registrata con le
istruzioni `03472bc0` nella regressione (`coppie_03472bc0-014fd0b1_2026-12-02_185413`)
e **una** risposta nuova con le stesse istruzioni, dallo stesso ingresso
salvato (router non richiamato, stesso contesto e stessi dati, data
fissata come nella regressione). Per ogni segnale, quante coppie su 43
cambiano. Il caso P08/P18 dice già che succede: lo stesso anno sbagliato
in una risposta vecchia e in una nuova. Come usare il numero alla fermata
5 è **da decidere** prima di vederlo.

**Temperatura: da verificare.** Nel progetto la catena non la imposta
(`docs/coda.md`, voce del 24/11/2026; `docs/piano-19e.md`, voce del 03/12,
punto 6). Nella libreria installata (`langchain_anthropic`, `chat_models.py`)
il controllo che rifiuta una temperatura diversa da 1 vale solo per i
modelli `claude-fable-5`; per claude-sonnet-5 la libreria la passa al
servizio. Se il servizio la accetti con il ragionamento adattivo acceso
non è scritto nella documentazione del progetto: da verificare con la
rete. In ogni caso impostarla cambierebbe la richiesta di tutte le
domande: è una decisione a sé, con la sua regressione, non di questo
piano.

**Costo stimato**: circa la metà della regressione senza il router,
**1,5-1,9 $** (la regressione: 3,15-3,75 $ stimati per 43 coppie con router
e due risposte). Da rifare con `--stima`.

## 9. Giri, costo, rischi

### Giri

| Giro | Che cosa | Modello | Costo | Fermata |
|---|---|---|---|---|
| 0 | prova a secco (sezione 3); impronte di riferimento delle 63 richieste | no | 0 $ | se n 1 non cade nemmeno con "tutte": si riporta e si aspetta |
| 1 (codice 1) | sezione 5 e test; prova di R1 sulle 63; `ruff` e `pytest` | no | 0 $ | se R1 non regge: giro 2 |
| 2-3 (codice 2-3) | solo se R1 o i test non reggono | no | 0 $ | R7: al terzo, se R1 non regge, ci si ferma |
| lancio delle 20 | `registra_fermata_4.py --schema`, stesse date e file bloccati, lettura con la regola delle 12:19 | sì | **1,0-1,2 $** (02/12: 1,077 $ con le istruzioni dell'app, 1,121 $ con la versione 1; il JSON è più corto della prosa) | R6 |
| C09, C10 | se nel perimetro: due risposte a coppie | sì | **sotto 0,2 $** | lettura a coppie |
| le 24 | una volta sola, solo se le 20 passano; tetto 2,00 $ | sì | **1,2-1,4 $** (stima del 02/12, 1,21-1,38 $) | regola R6 in proporzione, già scritta (punto 4 delle 14:12) |
| variabilità | sezione 8, per la fermata 5 | sì | **1,5-1,9 $** | descrizione |

Totale delle prove con il modello: **circa 4-4,7 $**; tetto proposto 6 $.
Non comprende il costo dei lettori, che non è nei documenti.

Prima delle 24 va rivisto il controllo di `registra_fermata_4.py
--seconda-parte` (oggi vuole "esito: passa" e "regressione: passa"), con
una regola scritta prima (decisione delle 16:46, punto c): con questo piano
la condizione è "le 20 passano con R6 e lo schema è in `src/` dietro
l'interruttore".

### Che cosa può andare storto

- **n 1 non preso** (sezione 2): l'esito più probabile. Per R6 l'ipotesi
  della parola chiave è falsa, e lo si scrive senza varianti.
- **Copia non letterale**: il modello sistema spazi, accenti, sillabe
  spezzate dall'estrazione del PDF, virgolette; il controllo 1 fa cadere
  verdetti giusti, e tra le "con" ne bastano due perché sotto 9 su 10. La
  prova a secco sulle citazioni tra virgolette della versione 1 dà una
  prima misura.
- **Un "no" giusto da un elenco chiuso**: se l'avviso esclude un caso
  perché l'elenco chiuso non lo nomina, il controllo 3 fa cadere il
  verdetto (la parola chiave non c'è). È il prezzo voluto da R4 per n 13;
  la cura è la tabella degli elenchi chiusi (`docs/coda.md`, "Elenchi
  chiusi dei bandi come tabelle").
- **Un verdetto che chiede due passi** (regola ed eccezione in frammenti
  diversi): lo schema ne ammette uno; il modello sceglie, e il passo
  scelto può non contenere la parola chiave.
- **Sinonimi**: "istanza" contro "richiesta", "contributo" contro
  "finanziamento": verdetti giusti che cadono (rischio già scritto nella
  variante del 02/12).
- **JSON insieme a prosa**: le regole di `ISTRUZIONI` chiedono prosa; la
  sezione nuova dice che qui non valgono, ma il modello può mescolare. La
  lettura prende il primo oggetto con `verdetto`; senza, "schema non
  leggibile". Se succede spesso nelle 20, è un difetto da contare.
- **Regola del perimetro**: una domanda aperta senza parola interrogativa
  ("Mi spiega le condizioni sul mutuo?") entra e riceve quasi sempre "non
  detto".
- **R1 rotta da un dettaglio**: una chiave in più nell'esito non tocca la
  richiesta, ma un cambio nell'ordine dei messaggi o nei parametri sì. La
  prova sulle 63 è fatta per vederlo.
- **Lettura**: nelle 20 si legge una versione sola, come sempre; nelle
  coppie di C09 e C10 la forma a schema si riconosce.

## Che cosa non è stabilito

- Con quali parole la domanda di n 1 nomina il momento della procedura, e
  quindi se una parola chiave potrebbe prenderlo: non è scritto nei
  documenti. Lo dice in parte la prova a secco.
- Quante delle 20 hanno la forma di un sì o un no: lo dice la prova a
  secco.
- Se il metodo `json_schema` funzioni con claude-sonnet-5 e il
  ragionamento adattivo, e se il servizio accetti la temperatura: da
  verificare con la rete.
- Il costo dei lettori.
- Se l'approvazione di `snowballstemmer` arrivi qui o alla tappa 6b.

## Una soluzione forse migliore, da valutare prima dei numeri

1. **La parola chiave per cercare, non solo per controllare.** In n 1 il
   difetto vero è che la frase che decide (punto 2.2) non era nel
   contesto (d3). Nel solo perimetro, prima della chiamata, il codice
   cerca tra i frammenti del bando della domanda quelli che contengono le
   parole piene della domanda (per radice) e ne aggiunge al contesto al
   più due, con i loro vicini, se non ci sono già. Sono pochi frammenti
   in più (centinaia di gettoni), non cambiano niente fuori dal perimetro
   (R1 regge) e attaccano n 1 da dove nasce. Limiti: oggi lo può fare solo
   il motore in memoria (Chroma), non Postgres; e cambia il contesto,
   quindi il lancio sulle 20 misurerebbe recupero e schema insieme. La
   prova a secco dice già se la frase del 2.2 contiene le parole di n 1.
2. **La seconda lettura solo nel perimetro** (`docs/coda.md`, "Idee di chi
   mantiene il progetto", 03/12): una chiamata breve che riceve solo la
   domanda e il passo, senza la risposta, e dice sì, no o non detto; se i
   due verdetti non coincidono, il verdetto cade. Costa una chiamata
   corta sulle sole domande del perimetro; il limite è che lo stesso
   modello può ripetere lo stesso scambio.

Per R6 una variante non si aggiunge dopo i numeri: se una delle due
interessa, va scelta **prima** del giro 1 e scritta nella regola del
lancio.
