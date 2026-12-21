# Piano dell'insieme di domande N (18/12/2026)

**APPROVATO** da chi mantiene il progetto il 18/12/2026, con le decisioni
e le correzioni della sezione 0.1, già riportate nel testo. Scritto da
Claude Code il 18/12/2026 come PROPOSTA, con le decisioni di chi mantiene
il progetto dello stesso giorno (sezione 0). Il prossimo passo è il giro
N1 (sezione 12).

(21/12/2026) Giro N1 fatto (sezione 0.3). Giro N2: controlli e
decisioni (sezioni 0.4 e 12.1), pacchetti B e una riscrittura pronti;
restano le chiamate 025-029, a mano. Prima delle chiamate: prompt B
corretto e strato "dentro il bando" (sezione 0.5).

(21/12/2026) Giro N2 chiuso con le chiamate 025-029. Giro N3: controlli
sulle domande (sezione 12.2) e decisioni (sezione 0.6); pacchetti delle
riscritture delle domande e delle varianti dello strato pronti; restano
le chiamate 030-032, a mano, poi la fermata 3 (foglio, piantate,
pacchetti D).

(21/12/2026) Chiamate 030-032 fatte e controllate (sezione 12.2).
Fermata 3: foglio completo, 30 piantate, 23 pacchetti D (033-055) e il
programma `valuta_n3.py`, che fa le chiamate del valutatore (sezione
0.6, decisione 3). Restano: la conferma delle P2 e delle P5, poi le
chiamate del valutatore, lanciate da chi mantiene il progetto.

(21/12/2026) Giro del valutatore fatto. Giro N4, fermata 1: conteggi e
fogli di lettura; decisioni di chi mantiene il progetto per alleggerire
la lettura (sezione 0.7). Restano la lettura dei fogli e la fermata 2.

È l'anticipo del passo 25, punto 1 della proposta del 18/12/2026 in
`docs/roadmap.md` ("insieme di domande nuovo, con i bandi affini
accettabili segnati per ogni domanda e almeno 20 domande senza bando
pertinente"). Riprende la voce di coda "Insieme di domande nuovo, proposta
(18/12/2026)" (indice, riga 229) e il passo fisso per gli insiemi futuri
(`piano-tappa-6b.md`, 8.1).

## 0. Decisioni di chi mantiene il progetto (18/12/2026)

1. **Radici vietate**: quelle del titolo, di almeno 3 lettere, non numeri,
   presenti in al più 3 titoli su 113, più il controllo `_simili`.
   L'elenco si dà dentro il prompt.
2. **Scaduti dentro**, con lo stato fissato a una data scritta nel foglio.
3. **Affini**: i gemelli di famiglia sono affini solo se hanno lo stesso
   oggetto. I due bandi Pmi sì; Cultura e Sport Missione Comune no. Gli
   altri affini sono proposte del valutatore confermate da chi mantiene
   il progetto, con la regola scritta (sezione 9.1).
4. **Divisione**: gruppo il bisogno (i due registri, più i quasi doppioni
   sullo stesso bando); strati la famiglia, metà e metà con al più uno di
   differenza; per le senza bando, lontana o vicina e bando vicino.
5. **Metà di controllo già esistente** (fatti del 19d): non si legge e non
   si verifica il contatto; è un limite dichiarato (sezione 13).
6. **Metà di controllo nuova**: si usa una volta sola, alla fine, sulla
   configurazione scelta. I pezzi si regolano sulla metà di taratura.
7. **Scrittura in due tempi**: un modello legge l'avviso e scrive solo lo
   scenario (soggetto con il vocabolario chiuso, bisogno in parole neutre,
   file, pagina, passo alla lettera); l'altro, senza l'avviso, scrive le
   due versioni della domanda. Le parole vietate valgono anche per lo
   scenario.
8. **Strato con le parole del titolo ammesse**: un bisogno su tre, segnato
   in una colonna e misurato a parte.
9. **Carico leggero**: su ogni bando un solo modello scrive gli scenari e
   l'altro le domande; i ruoli si scambiano da un bando al successivo,
   bilanciati per famiglia e per lunghezza dell'avviso. Tre bisogni per
   bando, due per gli avvisi piccoli.
10. **Domande vicine con un soggetto non ammesso**: `id_bando_vicino` e
    regola di misura scritta prima (per "trovare" trovare quel bando è un
    successo, per "mostrare" no). Chi mantiene il progetto legge tutte le
    vicine.
11. **Approvate anche**: testo con il segno di pagina dallo stesso
    caricatore dell'ingestione; elenco delle schede con tipi di
    richiedente e "cosa finanzia"; colonne mancanti e fogli lunghi;
    domande vere in un file separato; uscite in JSON; valutatore per
    bando, con motivo prima dell'esito e il valore "dubbio"; circa 10% di
    domande piantate con la soglia di rilevazione scritta prima; misure
    anche come media per famiglia; ordine del congelamento in sette passi;
    che cosa si fa se l'archivio cambia.

### 0.1 Approvazione (18/12/2026)

Decisioni aperte della sezione 15, prese da chi mantiene il progetto:
- **D1**: 4 bisogni sui 18 avvisi non piccoli, 2 sui piccoli (sezioni
  2.1, 3.1, 5.1).
- **D2**: la data dello stato è quella del giro N1.
- **D3**: le domande vere restano in un file separato e servono per ora
  solo come confronto descrittivo; il bando atteso lo scrive chi mantiene
  il progetto; quali entrano si decide dopo il congelamento, con un via a
  parte per il registro. Non blocca nessun giro (sezione 4.5).
- **D4**: i tre modelli li sceglie chi mantiene il progetto al giro N1;
  nel foglio "chiamate" si scrive quale. (18/12/2026, giro N1) Scrittori
  M1 e M2 di famiglie diverse, nessuno della famiglia del modello
  dell'app; valutatore V della stessa famiglia del modello dell'app, per
  eccezione (sezione 0.2, voce 9).
- **D5**: approvata la regola sulle vicine "spesa" e "territorio"
  (sezione 10).
- **Sezione 16**: approvate le voci 1, 2 e 3 (entrate nelle sezioni 2.1,
  4.6, 9.2, 10).

Correzioni ai prompt e ai pacchetti:
1. Prompt B: parlato da 6 a 40 parole, tecnico da 10 a 40; attacchi vari
   e frasi brevi ammesse nel parlato (sezione 5.2; controllo in 6).
2. Prompt C: l'elenco delle schede segna i bandi con avviso; almeno 10
   delle 15 vicine hanno come bando vicino un bando con avviso, e il
   codice lo controlla (sezioni 2.3, 5.3, 6).
3. Prompt D: per le domande dello strato la voce 3 non si chiede, perché
   le parole le controlla il codice; il valutatore non vede lo strato
   (sezione 5.4).
4. Pacchetti: un file per chiamata, numerati nell'ordine in cui vanno
   fatte, con un elenco di controllo; risposte con nomi fissi in una
   cartella sola; il codice rifiuta un file che non si legge dicendo
   quale (sezione 8.1).

### 0.2 Decisioni del giro N1 (18/12/2026)

Prese da chi mantiene il progetto alla fermata 1 del giro N1.
1. **Parole vietate, precisazione della decisione 1.** Dalle parole del
   titolo si escludono, confrontando le radici Snowball:
   - le `PAROLE_VUOTE` di `src/database/interrogazioni_bandi.py` (oggi:
     bando, bandi, avviso, avvisi, contributi, contributo, per, il, lo,
     la, di, dei, degli, delle, del, della, e, a, i, gli, le, nel, nella,
     nei, al, alle, ai, con, su, da, in, un, una, che, cosa);
   - le preposizioni articolate: del, dello, della, dei, degli, delle,
     dell, al, allo, alla, ai, agli, alle, all, dal, dallo, dalla, dai,
     dagli, dalle, dall, nel, nello, nella, nei, negli, nelle, nell, col,
     coi, sul, sullo, sulla, sui, sugli, sulle, sull;
   - otto parole generiche: fino, dopo, fare, euro, mila, domande,
     online, presentazione.
   Restano vietate, se la regola le dà, "enti", "locali" e "dati". Lo
   stesso elenco sta nello script del giro N1 (`comune_n.py`).
2. **"Ente" nell'elenco delle schede**: la colonna resta. Nei pacchetti
   non entrano enti o persone estranei ai bandi; gli enti che emettono
   gli avvisi sono contenuto pubblico.
3. **Bando 11 (`…-8ebe74`)**: ha un gemello senza avviso,
   `incentivi-4939`, che la tabella 2.1 non riportava (era "sola"). Sta
   nel foglio "famiglie" come gemello; è affine solo se lo conferma chi
   mantiene il progetto, come `incentivi-3662` per il bando 3.
4. **Catena dei testi**: approvata come nella sezione 2.2, dove è
   scritta la differenza dal testo approvato.
5. **Nomi di persona nei testi**: il codice toglie le firme e i nomi
   rimasti dopo la pulizia del caricamento e scrive al loro posto
   "[nome omesso]"; il rapporto dice solo quanti e in quale file e
   pagina. Un caso dubbio ferma lo script.
6. **Impronta dei pacchetti**: chi legge le risposte ricontrolla prima
   l'impronta del pacchetto e del file di invio (sezione 8.1).
   (18/12/2026, dopo la fermata 2) Nel foglio "fonti" si registra
   l'impronta di ciascuno dei quattro prompt (testo del blocco delle
   sezioni 5.1-5.4) al posto di quella del piano intero, così una
   correzione al piano che non tocca i prompt non rende vecchio il
   foglio. Pacchetti, file di invio e loro impronte non sono cambiati.
7. **File di invio**: per ogni chiamata anche il solo testo da mandare,
   in `invio\`, con lo stesso nome del pacchetto (sezione 8.1).
8. **Ordine delle chiamate**: per ogni modello per primo il pacchetto
   più lungo, come prova; se il modello non lo accetta o tronca la
   risposta, chi mantiene il progetto si ferma e i ruoli si
   riassegnano prima delle altre chiamate (sezione 8.1).
9. **Modelli (parte di D4)**: gli scrittori M1 e M2 sono due modelli di
   famiglie diverse, nessuno dei due della famiglia del modello
   dell'app. Il valutatore V è della stessa famiglia del modello
   dell'app: è un'eccezione, ammessa perché il valutatore non scrive le
   domande. Limite nella sezione 13; elenco di controllo dei pacchetti D
   nella sezione 8.1. Che nessuno dei tre sia il modello dell'app lo
   garantisce chi mantiene il progetto: al giro N1 non si apre la
   configurazione dei segreti.

### 0.3 Fatti del giro N1 (21/12/2026)

Scritti da Claude Code al giro N2, come li ha riportati chi mantiene il
progetto.
1. Le 24 chiamate le ha fatte chi mantiene il progetto il 21/12/2026. M1
   è ChatGPT, M2 è Gemini (foglio "chiamate").
2. Ogni chiamata è stata fatta allegando il file di `invio\` con questa
   riga di accompagnamento, sempre uguale: "Segui le istruzioni
   contenute nel file allegato e rispondi solo con il JSON richiesto,
   senza testo prima o dopo."
3. La chiamata 024 è stata rifatta una volta (sezione 11), perché nella
   prima risposta mancava una chiave in una voce (`leggi_risposte.py`:
   "oggetto 28: chiave mancante tipo"). La prima risposta è conservata
   in `..\dati-grezzi\prova\insieme-n\scartate\`.
4. Le interfacce non mostravano la versione esatta dei modelli. Nel
   foglio "chiamate" c'è quello che si vedeva: ChatGPT con piano a
   pagamento, senza indicazione del modello; Gemini in modalità Auto.
   È un limite dichiarato (sezione 13).
5. Lettura delle risposte al giro N2: 24 attese, 24 leggibili, nessuna
   mancante, nessun nome non atteso; impronte di pacchetti e file di
   invio invariate. Nessun testo delle risposte somiglia a
   un'istruzione per chi le legge.

### 0.4 Decisioni del giro N2 (21/12/2026)

Prese da chi mantiene il progetto alla fermata 1 del giro N2, **dopo
aver visto le risposte del giro N1 (scenari e domande senza bando) e
prima di vedere qualunque domanda del prompt B**. Alla lettera del piano
le riscritture degli scenari sarebbero state 9 (sezione 12.1).
1. **Passo, spazi (R1)**: nel confronto del passo (sezione 6) si
   ignorano anche gli spazi dentro le parole. Motivo: il testo dato ai
   modelli ha parole spezzate dall'estrazione ("real izzazione",
   "pr eavviso"), che i modelli ricuciono.
2. **Pagina corretta dal codice**: quando il passo è esatto (con la
   regola del punto 1) e compare in un solo punto del testo, il codice
   corregge la pagina e lo annota (colonna `pagina_corretta`); non è una
   riscrittura.
3. **Difetti del bisogno (R2)**: parole vietate, sigle, lunghezza del
   bisogno e lunghezza del passo negli scenari non portano a
   riscritture; si annotano. I controlli sulle domande restano quelli
   del piano.
4. **Sigle di uso comune (R3)**: non contano come sigle copiate
   dall'avviso, negli scenari e nelle domande. Elenco chiuso, scritto il
   21/12/2026: IVA, ISEE, SPID, PEC, IBAN.
5. **Forma della riscrittura (R4)**: il bisogno e il tipo di
   richiedente restano fermi; il modello rifà solo file, pagina e passo
   (e il "perché risponde"); se non trova un passo adatto lo dice e il
   bisogno si scarta. Testo del blocco nella sezione 5.5.
6. **Pacchetti B**: contengono subito tutti gli 80 scenari, anche quelli
   da riscrivere (il prompt B non vede il passo).
7. **Luoghi**: la domanda senza bando con un luogo nominato più piccolo
   della regione (M2, numero 30) non si riscrive: resta fuori dalla
   scelta delle 25-30 tenute (sezione 7.3). Il controllo dei luoghi più
   piccoli della regione si aggiunge come segnalazione, anche per le
   domande del prompt B (sezione 6).
8. **Richiedenti non ammessi secondo la scheda**: i 10 scenari con un
   tipo di richiedente che non è tra i `tipo` del bando in
   `beneficiari_bando.csv` non hanno azione ora; li decide la voce 2 del
   valutatore e li legge tutti chi mantiene il progetto. Dove il
   valutatore dice che il richiedente è ammesso, si segnala un possibile
   errore della scheda, in un elenco a parte.
9. **Frammenti del passo**: si cercano al giro N2, fermata 2, su una
   copia del Chroma, con la regola del punto 1.
10. **Limiti nuovi** (sezione 13): la versione dei modelli non nota; i
    passi presi per l'80% dalla prima metà degli avvisi.
11. **Parole spezzate nell'archivio**: in `docs/coda.md` e
    `docs/modifiche-in-attesa.md`, da misurare prima di decidere un
    rimedio.

### 0.5 Correzione e decisione prima delle chiamate B (21/12/2026)

Prese da chi mantiene il progetto **dopo aver letto gli scenari nel
pacchetto 025 e prima di vedere qualunque domanda**, prima delle
chiamate 025-029.

Che cosa si è visto: una parte degli scenari di tipo "un dettaglio" e
"posso chiederlo" non dice per che cosa è il contributo ("questo
contributo", "il progetto"). Sono domande che hanno senso con un bando
già scelto, non per trovarlo. Il difetto viene dal prompt A, che
chiedeva quei due tipi senza chiedere l'argomento.

1. **Prompt B, una regola in più** (sezione 5.2): "Non aggiungere
   dettagli che lo scenario non contiene. Se lo scenario non dice per
   che cosa è il contributo, non inventarlo: scrivi la domanda con
   quello che c'è." Impronta del prompt aggiornata nel foglio "fonti";
   i quattro pacchetti B rigenerati, con file di invio e impronte nuovi
   (sezione 12.1). Il pacchetto R non cambia; pacchetti e risposte del
   giro N1 non si toccano.
2. **Strato "dentro il bando"**: le domande a cui la voce 8 del
   valutatore risponde NO o DUBBIO ("la domanda si capisce da sola")
   non si scartano per questo; vanno nello strato "dentro il bando",
   confermato dalla lettura di chi mantiene il progetto (colonna
   `strato_dentro_bando`). Regola di misura, scritta ora (sezione 10):
   lo strato non conta per "trovare il bando"; si misura con il bando
   atteso già scelto, sul passo (il frammento che contiene il passo
   citato sale tra quelli dati al modello). Gli altri motivi di scarto
   restano quelli del piano (sezione 7.3).
3. **Quanto sarà grande lo strato**, descrizione fatta dal codice
   (`argomento_n2.py`), senza decisioni:
   - bisogni senza nessuna radice di contenuto in comune con il "cosa
     finanzia" della scheda né con gli altri bisogni dello stesso bando,
     tolte le parole generiche della richiesta (elenco chiuso nello
     script): **12 su 80**, tutti di M2 (posso chiederlo 6, un dettaglio
     4, vorrei fare 2); senza togliere le parole generiche, 3. Il "cosa
     finanzia" c'è per 19 bandi su 22;
   - bisogni con un rimando a un bando già scelto ("questo contributo",
     "il saldo", "la domanda" e simili, elenco chiuso nello script):
     **20 su 80** (M1 2, M2 18; un dettaglio 11, posso chiederlo 7,
     vorrei fare 2);
   - con l'uno o l'altro segno: **24 su 80**; con entrambi: 8.
   I due conti sono grezzi in tutte e due le direzioni: due dei 12 hanno
   l'argomento detto con sinonimi delle parole vietate ("arnie",
   "aree di sosta"), e il primo conto non vede i bisogni che condividono
   con gli altri dello stesso bando solo parole generiche ("struttura",
   "attività").
4. **Soglie** (sezione 11): il minimo di 140 vale per il totale; il
   numero di domande che restano per "trovare il bando" (fuori dallo
   strato "dentro il bando") si dichiara al giro N3, e sotto 80 decide
   chi mantiene il progetto.
5. **Coda**: se si rifarà un insieme, il prompt degli scenari deve
   chiedere che ogni bisogno dica che cosa si vuole fare o finanziare,
   anche nei tipi "posso chiederlo" e "un dettaglio"
   (`docs/coda.md`, `docs/modifiche-in-attesa.md`, riga 241).

### 0.6 Decisioni del giro N3 (21/12/2026)

Prese da chi mantiene il progetto alla fermata 1 del giro N3, **dopo
aver visto le domande del giro N2** (sezione 12.2).

1. **Riscritture delle domande**: le 6 voci della sezione 12.2, alla
   lettera della sezione 7.3. Si rifà solo il registro che non passa;
   l'altro registro si dà al modello come riferimento, con la consegna
   che le due versioni chiedano la stessa cosa. Il motivo nomina la
   parola o la sigla da evitare. Blocco nella sezione 5.6, con la sua
   impronta. "sostengono" contro la vietata "sostenibile" (radici
   diverse, presa da `_simili`) si annota come falso positivo di
   `_simili`, per un insieme futuro (`docs/coda.md`,
   `docs/modifiche-in-attesa.md`, riga 242): nessuna regola cambia.
2. **Strato con le parole del titolo, confronto a coppie.** Così
   com'era lo strato è vuoto: nessuna delle 52 domande dello strato usa
   una parola del titolo, perché nei pacchetti B le parole del titolo
   comparivano comunque sotto "parole vietate". Per i 26 bisogni dello
   strato si chiede una seconda variante delle due domande, allo stesso
   modello che ha scritto la prima (prompt T, sezione 5.7): "riscrivi
   usando almeno una di queste parole del titolo, in modo naturale, come
   farebbe una persona che le conosce", senza mostrare un elenco di
   parole vietate. La variante di prima resta come "senza parola del
   titolo", la nuova è "con parola del titolo" (colonna
   `variante_titolo`). Le due varianti stanno nello stesso gruppo della
   divisione (sezione 9.2). Regola di misura, scritta ora (sezione 10):
   la differenza si legge solo dentro le coppie, sullo stesso bisogno.
   Il codice controlla che la variante nuova usi davvero almeno una
   parola del titolo e che non copi numeri o codici del titolo (sezione
   6). Le doppie dello strato, se ce ne sono, restano come sono (non ce
   ne sono: strato e doppie sono bisogni diversi, sezione 4.6).
3. **Senza bando, per modello**: ogni misura su "mostrare" per le senza
   bando si riporta anche per modello che le ha scritte (sezione 10).
   Nella scelta delle 25-30 senza bando tenute i due modelli sono
   bilanciati (sezione 7.3). Motivo: la lunghezza distingue quasi del
   tutto le senza bando di M2 dalle sue domande con bando (sezione
   12.2).
4. **Passo a cavallo di due frammenti** (lo scenario riscritto 3b9deb#2,
   sezione 12.2): nello strato "dentro il bando" conta se sale almeno
   uno dei frammenti che contengono una parte del passo (sezione 10).
   Scritto ora, prima di ogni misura.
5. **Limite** (sezione 13): il registro parlato va da 12 a 28 parole e
   ha una forma ordinata; non ci sono domande brevi come quelle di una
   chat vera. Il confronto con le domande vere resta descrittivo
   (sezione 4.5).

Applicazione, scelte di Claude Code nel preparare i pacchetti
(21/12/2026), **da confermare da chi mantiene il progetto prima delle
chiamate**:
- (a) le parole del titolo date al prompt T sono le parole vietate del
  bando (sezione 6), tolte le sigle GOL, PMI e BEI (elenco chiuso,
  scritto il 21/12/2026 guardando i titoli dei 20 bandi dello strato):
  il controllo dei codici scarterebbe una variante che le usa. Ogni
  bando resta con almeno una parola;
- (b) il prompt T chiede anche di non scrivere il titolo intero del
  bando;
- (c) la voce s431 (851fa7#2) è nello strato e ha da riscrivere tutte e
  due le versioni (sigla AFAM): la sua variante si chiede dopo la
  riscrittura, sulla versione riscritta, in una chiamata a parte; se la
  riscrittura non passa, il bisogno si scarta e la variante non si
  chiede;
- (d) una variante "con parola del titolo" che non passa i controlli si
  riscrive una volta (sezione 7.3); se non passa ancora, si scarta la
  sola variante e il bisogno esce dal confronto a coppie, non
  dall'insieme;
- (e) le varianti "con parola del titolo" non contano nel totale né
  nelle misure principali, come le doppie (sezione 3.1); per nessuna
  delle due varianti si chiede la voce 3 del valutatore (sezione 5.4).

**Decisioni di chi mantiene il progetto sulle scelte a-e (21/12/2026,
dopo la fermata 2 del giro N3, prima di qualunque chiamata).**
Confermate (b), (d) ed (e). Cambiate (a) e (c); aggiunte (f) e (g).
- (a), **cambiata**: le sigle del titolo (per esempio GOL, PMI, BEI) si
  danno al prompt T tra le parole da usare: sono parole che una persona
  userebbe per cercare quel bando. Nelle varianti "con parola del
  titolo" il controllo dei codici non segnala le sigle che stanno nel
  titolo; restano vietati numeri, anni e codici come "2023-0118". La
  regola del prompt T diventa "non copiare dal titolo numeri, anni o
  codici" (sezione 5.7). Testo di prima della scelta: le sigle GOL, PMI
  e BEI tolte dalle parole date.
- (c), **cambiata**: la voce s431 (851fa7#2) esce dal confronto a
  coppie: le coppie sono **25**. Nessuna chiamata in più. La sua
  riscrittura nel pacchetto 032 resta. Testo di prima della scelta: la
  variante chiesta dopo la riscrittura, in una chiamata a parte.
- (f), **nuova**: nel prompt T, "Tra le parole indicate preferisci la
  più specifica, quella che una persona userebbe per cercare proprio
  questo bando." Il codice registra quale parola del titolo usa ogni
  variante e in quanti titoli su 113 compare (sezione 6).
- (g), **nuova**: lo strato "dentro il bando" si decide per ogni
  variante, con la voce 8 del valutatore: una domanda che da sola non
  si capisce può diventare una domanda per "trovare il bando" nella
  variante con la parola del titolo (sezione 10).

**Decisioni di chi mantiene il progetto dopo le chiamate 030-032
(21/12/2026)**, prese dopo aver visto i controlli delle risposte
(sezione 12.2).
1. **La variante "con parola del titolo" di s096 (8ebe74#2) si scarta
   senza riscrittura**: le coppie del confronto sono **24**. È una scelta
   più severa della scelta (d), presa per non fare una chiamata in più;
   il bisogno resta nell'insieme con la versione di prima. Nessuna
   chiamata 033 di riscrittura.
2. **I due difetti di registro** delle domande riscritte (s707, parlato
   non in prima persona; s392, parlato che non è una domanda) non si
   toccano: li giudica la voce 4 del valutatore.
3. **Le chiamate del valutatore le fa un programma** che lancia chi
   mantiene il progetto (`..\dati-grezzi\prova\insieme-n\valuta_n3.py`),
   non si fanno a mano nelle chat. Motivi: la versione esatta del
   modello resta registrata, il valutatore non ha memoria né accesso a
   note, le risposte si salvano da sole. Sostituisce, **per il solo
   prompt D**, la regola delle conversazioni nuove fatte a mano
   (sezioni 3.2 e 8.1). Il programma: nome del modello obbligatorio,
   senza valore predefinito; chiave presa dall'ambiente come fa l'app,
   mai stampata né scritta; una chiamata per pacchetto, in fila
   nell'ordine dell'elenco, con il solo testo del file di invio come
   messaggio, senza strumenti e senza ricerca in rete; registro con
   l'identificativo del modello restituito dal servizio, la data e i
   token; ripresa (una risposta già salvata si salta); una risposta
   fermata dal limite di lunghezza si segnala e non si salva come buona;
   un errore si riprova una volta, poi ci si ferma; un'opzione di sola
   stima, una di prova (solo il pacchetto più lungo) e un tetto di
   spesa. Claude Code non lo lancia mai con la rete: è provato solo con
   un modello finto.

**Piantate P2 e P5 (decisione di chi mantiene il progetto del
21/12/2026, proposta nel messaggio d'avvio del giro N3).** Non si
scrivono a mano: si costruiscono dal materiale che c'è (sezione 4.4).
- **P2** (soggetto non ammesso): una domanda "vicina" con motivo
  "soggetto", data come voce "con bando" del suo bando vicino, scelta
  solo dove i tipi della scheda escludono chiaramente il richiedente.
- **P5** (senza bando a cui un bando risponde): una domanda con bando,
  registro parlato, fuori dallo strato "dentro il bando" secondo la
  stima del giro N2, data come voce "lontana".
Almeno 5 per tipo. Chi mantiene il progetto conferma l'elenco; se ne
toglie qualcuna, i pacchetti si rigenerano (`prepara_n3d.py
--togli-p2`, `--togli-p5`).

**Scelte di Claude Code alla fermata 3 (21/12/2026), da confermare da
chi mantiene il progetto prima delle chiamate:**
- (h) **"Escludono chiaramente"** (P2): il tipo del richiedente non è
  tra i tipi della scheda, la scheda non ha `qualsiasi_soggetto` e
  nessun tipo della scheda è dello stesso gruppo (imprese: le quattro
  imprese e `professionista_autonomo`; enti pubblici: `comune`,
  `unione_comuni`, `altro_ente_pubblico`; gli altri tipi sono gruppi da
  soli). Bando vicino con avviso; al più una P2 per bando; 3 per
  modello. Il passo dato alla voce è quello dello scenario "posso
  chiederlo" del bando vicino. La vicina usata come P2 non sta anche
  nella chiamata del bando vicino (vedrebbe due volte la stessa
  domanda): la vicina vera va nella chiamata senza avviso e si giudica
  sulla sola scheda; lo si scrive nelle note del foglio. La voce P2 non
  ha l'altro registro, quindi non ha la domanda 5.
- (i) **P5, filtro in più**: solo domande di tipo "vorrei fare" e solo
  bandi con "cosa finanzia" nella scheda. Motivo: la voce 7 si giudica
  nella chiamata senza avviso, sulle sole schede; una domanda di
  dettaglio ("entro quanto tempo…") non si può collegare a una scheda, e
  la piantata non sarebbe rilevabile per costruzione. 3 per modello, al
  più una per bando.
- (j) **P1**: una domanda principale fuori dallo strato di un bando X,
  data come voce in più nella chiamata di un bando Y di un'altra
  famiglia di oggetto, con il passo (file e pagina) di uno scenario di
  Y; parole vietate di Y. Al più una P1 per bando X e per bando Y.
- (k) **P3 e P4 sostituiscono una voce vera** invece di aggiungerne una,
  perché la stessa domanda non compaia due volte nella stessa chiamata.
  P3: la variante "con parola del titolo" data come voce fuori dallo
  strato, con la domanda 3 e le parole vietate. P4: il parlato di un
  bisogno con, come altra versione, il tecnico di un altro bisogno
  dello stesso bando, di un altro tipo di scenario. Per queste voci le
  risposte alle domande diverse da quella piantata (3 o 5) valgono per
  la domanda vera; la domanda 5 del parlato P4 si legge sulla voce del
  suo tecnico, che porta il parlato vero come altra versione.
- (l) **Nelle voci** c'è una riga "registro" (parlato o tecnico, con una
  spiegazione di poche parole), perché la domanda 4 chiede del
  registro; le vicine portano anche il tipo di richiedente, perché la
  domanda 10 chiede del soggetto.
- (m) **Un bisogno, una piantata**: un bisogno usato da una piantata
  non ne dà un'altra; 6 piantate per tipo, 30 in tutto su 340 voci
  (8,8%).

**Conferma di chi mantiene il progetto (21/12/2026, prima delle
chiamate del valutatore).** Confermate le scelte da (h) a (m) e le sei
P5. Delle P2 è tolta la vicina M1#21 (cooperativa sociale sotto il
bando Pmi 8cd3ac): una cooperativa sociale può essere un'impresa, quindi
il difetto non è certo. Al suo posto, con la stessa regola (h), la
prima vicina utile nell'ordine casuale: M1#23 (cittadini_famiglie,
bando vicino 8db4be, che ammette enti pubblici e terzo settore). Le P2
restano 6. Per non spostare le altre piantate, la vicina tolta resta
nell'ordine casuale e si salta, e le P1 evitano i bandi delle P2 scelte
prima delle esclusioni (`prepara_n3d.py --togli-p2`); rigenerata senza
esclusioni, la fermata 3 torna identica a quella vista. Cambiano solo
le chiamate 037 (la vicina M1#21 torna vera, con le domande 4, 7, 8 e
10), 043 (entra la P2 di M1#23, al posto della vicina vera M1#23) e 054
(ne esce la vicina vera M1#21, che torna nella 037, ed entra la vicina
vera M1#23, giudicata sulla sola scheda); le altre 20
chiamate, le altre 29 piantate e l'ordine delle chiamate non cambiano.

**Decisioni di chi mantiene il progetto dopo il giro del valutatore
(21/12/2026)**, prese dopo la lettura delle 23 risposte (sezione 12.2) e
prima di rifare le chiamate 040 e 046.
1. **Chiave "bandi" assente**: il prompt D dice che "bandi" serve solo
   per le voci 6 e 7, e il modello l'ha omessa nelle altre (chiamata
   047). Regola di lettura: la chiave assente vale lista vuota; per la
   voce 6 con esito SÌ e la voce 7 con esito NO, che chiedono gli id, la
   sua assenza si segnala nel foglio. `leggi_risposte.py` scrive queste
   segnalazioni in `segnalazioni_03d.csv`, da riportare nel foglio
   "valutatore".
2. **Voci mancanti, chiamate 040 e 046**: si rifanno una volta, come
   dice la sezione 11, con `valuta_n3.py --rifai 40 46`. La prima
   risposta resta conservata in `scartate\` (`<nome>.prima.json` e
   `<nome>.prima.grezza.txt`); le righe e la spesa del registro restano.
   Se dopo la seconda chiamata manca ancora una voce, **la risposta si
   tiene**: le risposte mancanti si segnano "non giudicate"
   (`segnalazioni_03d.csv`, poi il foglio) e le legge chi mantiene il
   progetto. Per il prompt D questo sostituisce, quando mancano solo
   voci, la seconda parte della riga "risposte leggibili" della sezione
   11 ("poi il bando resta senza domande"). Una chiamata già rifatta
   non si rifà più: il programma lo rifiuta.

### 0.7 Decisioni del giro N4 (21/12/2026)

Prese da chi mantiene il progetto alla fermata 1 del giro N4, **dopo aver
visto i conteggi dei verdetti e prima di leggere i fogli e di qualunque
misura**, come alleggerimento della lettura. Conteggi della fermata 1 in
`..\dati-grezzi\prova\insieme-n\n4_fermata1.txt` (`leggi_n4.py`).

A. **Affini**: contano come "trovato" solo i gemelli di famiglia con lo
   stesso oggetto. I due bandi Pmi d'ufficio; i gemelli senza avviso
   solo se li conferma chi mantiene il progetto (legge quelle 24
   proposte). Tutte le altre proposte del valutatore alla voce 6 non
   diventano affini: si registrano come "bando vicino proposto" e nelle
   misure sono neutre, né successo né errore, riportate a parte. Motivo:
   120 proposte su 36 bisogni sono troppe per contarle come risposta
   giusta.
B. **Strato "dentro il bando"**: resta per domanda (decisione g). Le 81
   righe candidate non si leggono: vale la voce 8 del valutatore se nel
   campione l'accordo di chi mantiene il progetto con lui su quella voce
   è almeno dell'85%; se è più basso, si leggono tutte.
C. **"Da rivedere"**: le domande con il solo NO alla voce 4 (registro)
   si tengono e si segnano; non si leggono. Si leggono, in un foglio
   nuovo (`lettura\da_rivedere_breve.xlsx`), le sole domande che hanno
   un DUBBIO alla voce 1 o alla voce 2, o un NO alla voce 5.
D. **Voce 9 a SÌ per una sigla del titolo** nelle varianti "con parola
   del titolo": vale la decisione (a), non è un difetto.
E. **Varianti "con parola del titolo" con NO alla voce 4**: si tengono e
   si segnano "forzate". Il confronto a coppie si riporta su tutte le
   coppie e, a parte, solo su quelle non forzate.
F. **Non si decidono ora**: il minimo di 80 per "trovare il bando", il
   bilanciamento delle senza bando tra i modelli e il minimo di 25. Si
   decidono alla fermata 2, dopo la lettura, con i numeri veri.

Decisioni sui casi che le regole A-F non coprivano (21/12/2026, stesso
momento: prima di leggere i fogli; `lettura\da_rivedere_breve.xlsx` ha 36
domande):

G. **Domande con DUBBIO alla voce 5** (10): restano fuori dal foglio breve
   e non si leggono. Le due versioni si tengono come domande singole; la
   coppia si segna "registri dubbi" ed esce dai confronti tra parlato e
   tecnico. Vale solo per il DUBBIO: i NO alla voce 5 si leggono, come
   deciso (decisione C).
H. **Le 2 domande con NO alla voce 3 per "ente" contro "enti"**
   (01bfe9#4, parlato e tecnico): vale il controllo del codice, che non
   le segnala. Si tengono. In generale la voce 3 del valutatore non
   scarta da sola: sulle parole vietate decide il codice, e il
   disaccordo si annota.

## 1. Scopo e confini

Scopo: almeno 140 domande per misurare la ricerca un pezzo alla volta
(proposta del 18/12 in roadmap, punti 1-5) senza usare H, che è stato
visto (`piano-tappa-6b.md`, 8.1).

Nome: **insieme N**. Cartella, fuori dal repository:
`..\dati-grezzi\prova\insieme-n\`.

Che cosa l'insieme N **non** è:
- non è una regressione delle risposte: misura la ricerca (trovare e
  mostrare il bando), non il testo della risposta;
- non sostituisce l'insieme di prova del 19d, né le 55 domande della
  baseline, né le domande vere;
- non tocca la metà di controllo dei fatti del 19d, che resta chiusa.

Ai modelli esterni vanno solo: testi degli avvisi pubblici (file con uso
"frammenti"), titoli ed estratti delle schede dei bandi (sezione 2.3),
scenari e domande scritti da altri modelli, domande piantate scritte da
chi mantiene il progetto o costruite dal codice. Mai le domande vere,
mai i file della divisione dei fatti, mai il registro.

## 2. Bandi, testi, elenco delle schede

### 2.1 I bandi

Tutti i bandi con almeno un file "frammenti" in
`data/processed/documenti_bandi.csv`: **22 bandi in 20 famiglie**
(`famiglie_dai_titoli` di `src/ricerca_per_bando.py`). Resta fuori
`incentivi-8659`, che ha solo una presentazione "solo_registro".

Stato al 18/12/2026 con `scaduto` di `interrogazioni_bandi.py`; la data
dello stato definitiva è quella del giro N1 (D2), scritta nel foglio.
Caratteri misurati il 18/12 con pypdf su tutti i file del bando con uso
"frammenti"; si rimisurano al giro N1 con il caricatore dell'ingestione.
"Piccolo": meno di 25.000 caratteri.

| # | bando | famiglia | stato al 18/12 | file nel testo | caratteri | bisogni |
|---|---|---|---|---|---|---|
| 1 | contributi-per-uso-e-gestione-sostenibile-delle-risor-9d883c | sola | scaduto | 1 consolidato | 171.159 | 4 |
| 2 | sostegno-agli-investimenti-strutturali-aziende-apisti-401650 | sola | scaduto | 4 avvisi (allegati A1, A3, A4, A5) | 157.669 | 4 |
| 3 | settore-turismo-sovvenzioni-per-abbattere-gli-interes-3b9deb | con `incentivi-3662` (senza avviso) | aperto | 1 avviso | 155.634 | 4 |
| 4 | bando-2026-pmi-sovvenzioni-per-abbattere-interessi-e-7057d9 | Pmi | aperto | 1 consolidato | 151.474 | 4 |
| 5 | bando-2026-pmi-sovvenzioni-per-abbattere-interessi-e-8cd3ac | Pmi | aperto | 1 avviso | 148.406 | 4 |
| 6 | contributi-a-copertura-di-spese-di-emissione-obbligaz-d5ca7a | sola | aperto | 1 avviso | 140.842 | 4 |
| 7 | assegno-formazione-gol | sola | aperto | 1 avviso | 124.768 | 4 |
| 8 | contributi-agli-enti-locali-per-lo-sviluppo-di-proget-01bfe9 | sola | aperto | 1 avviso | 87.674 | 4 |
| 9 | finanziamento-di-percorsi-formativi-per-operatrice-e-98bb7d | sola | aperto | 1 avviso | 83.024 | 4 |
| 10 | conciliazione-vita-lavoro-contributi-per-piani-di-wel-c8bc42 | sola | aperto | 1 avviso | 78.210 | 4 |
| 11 | contributi-ai-datori-di-lavoro-per-l-occupazione-di-t-8ebe74 | con `incentivi-4939` (senza avviso; era "sola", sezione 0.2) | aperto | 1 avviso | 75.462 | 4 |
| 12 | sostegno-della-conciliazione-vita-lavoro-voucher-per-768d9b | sola | aperto | 1 avviso | 73.147 | 4 |
| 13 | contributi-a-enti-locali-e-ets-per-punti-digitale-fac-8db4be | sola | scaduto | 1 consolidato | 69.195 | 4 |
| 14 | dopo-la-laurea-finanziamenti-per-progetti-di-informaz-851fa7 | sola | aperto | 1 consolidato | 58.856 | 4 |
| 15 | cultura-missione-comune-2026 | Missione Comune | scaduto | avviso e proroga | 54.939 | 4 |
| 16 | sport-missione-comune-2026 | Missione Comune | scaduto | avviso e proroga | 53.421 | 4 |
| 17 | voucher-formativi-just-in-time-per-l-occupabilita-2-0-dbdf71 | sola | aperto | 1 avviso | 46.145 | 4 |
| 18 | aiuti-per-acquisto-di-riproduttori | sola | aperto | 1 avviso | 41.680 | 4 |
| 19 | sostegno-a-progetti-di-promozione-ed-educazione-music-e81761 | sola | scaduto | 1 avviso | 23.178 | 2 |
| 20 | parcheggi-2026 | sola | scaduto | 1 avviso | 19.638 | 2 |
| 21 | fondo-rievocazione-storica-2027 | sola | aperto | 1 avviso | 19.569 | 2 |
| 22 | fondo-strade-piccoli-comuni-2026 | sola | scaduto | 1 avviso | 4.844 | 2 |

In tutto 1,84 milioni di caratteri; 14 bandi aperti e 8 scaduti al 18/12.
Entro il 31/01/2027 scadono anche i bandi 9, 11 e 21: per questo lo stato
si fissa a una data (decisione 2).

**Famiglie** (decisione 3): i due bandi Pmi (righe 4 e 5) sono affini tra
loro; Cultura e Sport Missione Comune (righe 15 e 16) sono nella stessa
famiglia per il titolo ma **non** sono affini, perché hanno oggetti
diversi. Il bando 3 è in famiglia con `incentivi-3662`, che non ha avviso:
affine solo se lo conferma chi mantiene il progetto (sezione 9.1).

**Famiglia di oggetto** (voce 2 della sezione 16, approvata): la famiglia
dai titoli, divisa dove i suoi bandi hanno oggetti diversi. Oggi l'unica
divisione è Missione Comune: Cultura e Sport sono due famiglie di oggetto.
Le famiglie di oggetto con domande sono quindi **21**. Si scrivono nel
foglio "famiglie" (sezione 8) con la colonna `stesso_oggetto`, decisa da
chi mantiene il progetto, e sono loro gli strati della divisione (9.2),
l'unità delle medie per famiglia (10) e della copertura (11).

### 2.2 Il testo dato ai modelli

- Solo i file con uso "frammenti" (classi avviso, consolidato, proroga):
  il passo citato deve stare nell'archivio. Mai i file "solo_registro"
  (allegati, elenco dei codici), mai le pagine salvate (rischio di sezioni
  FAQ, e il passo non sarebbe in un PDF).
- Estratto con lo **stesso caricatore dell'ingestione** (`carica_pdf` di
  `src/ingestion/pdf_ingest.py`, più la rimozione delle righe ripetute che
  fa il caricamento degli avvisi), pagina per pagina. Non si ricostruisce
  dai frammenti (si sovrappongono di 250 caratteri), e non si usano i
  contesti scritti dal modello.
- Ogni pagina comincia con un segno `[[file F, pagina N]]`, dove F è la
  lettera del file (A, B, …) secondo un elenco in testa al testo, e N il
  numero della pagina nel PDF, da 1. Il controllo del passo e della pagina
  lavora su questo stesso testo (sezione 6).
- Avvisi lunghi: si danno interi (il più lungo è circa 45.000 token). I
  bisogni devono venire da articoli diversi (prompt A), e il codice
  riporta la distribuzione delle pagine citate.
- Più file per un bando: tutti, ciascuno con la sua lettera. Apistici:
  quattro allegati quasi uguali, uno per azione; lo scenario indica il
  file. Missione Comune: avviso e proroga; il testo dice in testa che la
  proroga prevale sull'avviso per i termini.
- Ogni testo ha la sua impronta sha256, scritta nel foglio "fonti".

(18/12/2026, giro N1, approvata: sezione 0.2, voci 4 e 5) **Differenza
dal testo approvato**: la catena è quella intera del caricamento degli
avvisi (`scripts/ingestione/carica_avvisi.py`), non solo la rimozione
delle righe ripetute:
1. `carica_pdf` (pypdf), pagina per pagina;
2. premesse tolte fino alla prima riga "DECRETA" (`togli_premesse`);
3. `pulisci_avviso` di `src/ingestion/avvisi.py`: righe ripetute,
   contatti di persone, parole spezzate a fine riga;
4. fuori le pagine che l'archivio salta (`pagine_saltate`: indice,
   troppo corte) e quelle vuote; le altre tengono il numero della
   pagina nel PDF;
5. in più, solo per i testi dati ai modelli: firme e nomi di persona
   rimasti diventano "[nome omesso]" (`togli_nomi` di `comune_n.py`),
   con due regole:
   - **firma**: la prima riga non vuota sotto un'intestazione di firma
     in maiuscolo, sola sulla riga ("IL" o "LA" seguito da DIRIGENTE,
     DIRETTORE, DIRETTRICE, CAPO, RESPONSABILE, SEGRETARIO,
     PRESIDENTE, MINISTRO, COMMISSARIO, COORDINATORE, SINDACO e simili),
     se è fatta solo di due-quattro parole con l'iniziale maiuscola,
     con o senza un titolo davanti: il titolo resta, il nome no;
   - **titolo e nome**, ovunque: un titolo abbreviato con il punto
     (dott, dr, sig, ing, arch, avv, geom, rag, prof, cons, sen, cav,
     mons, anche con -ssa o -ra e con lo spazio prima del punto, come
     "Dott .") seguito da una a tre parole con l'iniziale maiuscola: il
     titolo resta, il nome no. Non vale se la prima parola è un articolo
     o una preposizione ("Dec Dir Gen. Del 23/05/2023"). "gen" e "on"
     non sono titoli: sono abbreviazioni troppo comuni ("Generale").
   Lo script si ferma su un caso dubbio: un titolo seguito da una
   maiuscola rimasto dopo la sostituzione; una riga di sole parole in
   maiuscolo sotto una riga con una qualifica (dirigente, direttore,
   responsabile, firmato, ministro, commissario e simili, con il limite
   di parola, per non prendere "AMMINISTRAZIONI"); una riga che somiglia
   a un nome sotto un'intestazione di firma e non è stata tolta. Al
   giro N1 i nomi tolti sono 3 (bandi c8bc42 e 768d9b con un titolo,
   fondo-strade con una firma), oltre ai 5 già tolti dal caricamento.
Motivo: il passo citato sta nello stesso testo dell'archivio, e i
contatti di persone non vanno ai modelli. I caratteri del giro N1
(1,74 milioni) sono misurati su questo testo.

### 2.3 L'elenco delle schede

Da `data/processed/bandi.csv`, righe con natura "bando": **113 bandi**
(aperti e scaduti, con e senza avviso). Per ogni bando una riga:

`id | titolo | ente | con avviso / senza avviso | tipi di richiedente | cosa finanzia`

- con avviso: il bando ha almeno un file "frammenti" in
  `documenti_bandi.csv` (oggi i 22 della tabella 2.1; correzione 2);
- tipi di richiedente: i valori di `tipo` di `beneficiari_bando.csv`, dal
  vocabolario chiuso (sezione 4.3); 112 bandi su 113 li hanno;
- cosa finanzia: le descrizioni di `interventi_bando.csv`, unite; 58 bandi
  su 113 le hanno, gli altri hanno "(non in scheda)";
- il tema non si usa: è vuoto in 49 bandi su 116.

Circa 36.000 caratteri (circa 10.000 token). Lo stesso elenco, con la
stessa impronta, va al prompt C e al valutatore.

## 3. Conto delle domande e delle chiamate

### 3.1 Domande

| | conto |
|---|---|
Con D1 (sezione 0.1): 4 bisogni sui 18 avvisi non piccoli, 2 sui 4
piccoli.

| | conto |
|---|---|
| bisogni con bando | 18 bandi × 4 + 4 piccoli × 2 = **80** |
| domande con bando (due registri) | **160** |
| strato con le parole del titolo ammesse | 26 bisogni (52 domande), assegnati dal codice prima delle chiamate (sezione 4.2) |
| varianti "con parola del titolo" (21/12/2026, sezione 0.6, voce 2) | 24 bisogni (s431 fuori, decisione su c; s096 scartata, decisione 1 dopo le chiamate 030-032), 48 domande in più; **non contano** nel totale (sezione 0.6, scelta e) |
| bisogni con domande doppie (sezione 4.6) | 27 bisogni, 54 domande in più; **non contano** nel totale |
| domande senza bando scritte | 2 modelli × 30 = 60 |
| domande senza bando tenute | 25-30; al più 30 |
| domande piantate | circa 10% delle voci date al valutatore, cioè 25-30; **non contano** nell'insieme |
| **totale, senza scarti** | **185-190** |

Perdite attese: su H la riscrittura prima della misura ha toccato 5 righe
su 14 (`piano-tappa-6b.md`, 8.1). Con una riscrittura ammessa per scenario
e per domanda (sezione 7.3), si stima di perdere dal 10 al 20% dei
bisogni: restano **128-144 domande con bando**, più 25-30 senza, cioè
**153-174**. Il minimo di 140 regge anche con il 20% di perdite.

Testo della PROPOSTA, prima di D1, per memoria: con 3 bisogni sui 18
avvisi non piccoli il conto dava 62 bisogni, 124 domande con bando,
149-154 senza scarti e 125-142 dopo le perdite, quindi 140 non era sicuro.

Unità indipendenti: le domande sono circa 150-175, ma i bisogni sono la
metà e le famiglie di oggetto 21. Una regola che cambia l'esito su un
bando sposta da 4 a 8 domande insieme: per questo ogni misura si riporta
anche come media per famiglia di oggetto (sezione 10).

### 3.2 Chiamate

Ruoli (decisione 9): **modello 1** e **modello 2** scrivono, **modello 3**
valuta; nessuno dei tre è il modello che l'app usa (si controlla al giro N1
su `src/config.py`). I tre li sceglie chi mantiene il progetto al giro N1
(D4), e il foglio "chiamate" dice quale modello ha fatto ogni chiamata.
(18/12/2026, giro N1) Nei nomi dei file i ruoli si chiamano **M1**, **M2**
e **V**. Gli scrittori sono di due famiglie diverse, nessuna quella del
modello dell'app; V è della famiglia del modello dell'app, per eccezione
(sezione 0.2, voce 9). Il controllo su `src/config.py` non si fa: lo
garantisce chi mantiene il progetto.
Su ogni bando uno scrive gli scenari e l'altro le domande. Assegnazione: bandi in ordine di caratteri decrescenti; i due
bandi della stessa famiglia vanno a ruoli opposti; gli altri al modello
con meno caratteri fin lì. Una prova di questa regola il 18/12, sui
caratteri di pypdf, dà 11 bandi e 922.661 caratteri al modello 1 come
scrittore di scenari, 11 bandi e 916.273 al modello 2. Al giro N1 si
riporta anche il bilanciamento tra aperti e scaduti.

| chiamata | numero | che cosa entra | token in ingresso, stima |
|---|---|---|---|
| scenari (prompt A) | 22 (11 per modello) | un avviso intero, le parole vietate | circa 500.000 in tutto |
| domande (prompt B) | 4 (2 per modello, circa 27 scenari l'una, doppie comprese) | solo gli scenari, senza passo | circa 30.000 |
| senza bando (prompt C) | 2 (1 per modello) | l'elenco delle schede | circa 20.000 |
| valutatore (prompt D) | 22 per bando + 1 per le lontane e le vicine senza avviso | avviso, scheda, elenco, domande | circa 800.000 |
| riscritture (sezione 7.3) | 4-8, raggruppate per modello e ruolo | come la chiamata d'origine | circa 100.000 |
| **in tutto** | **circa 55-60** | | **circa 1,4 milioni** |

Uscite in tutto: circa 150.000-200.000 token. Le chiamate le fa chi
mantiene il progetto, a mano, fuori dal repository, ognuna in una
conversazione nuova, seguendo i pacchetti numerati (sezione 8.1); le
risposte si salvano con il nome fisso del pacchetto in
`..\dati-grezzi\prova\insieme-n\risposte\`. Tempo stimato: 3-4 ore per le
chiamate, 2-3 ore per la lettura (sezione 7.2).

(21/12/2026, sezione 0.6, decisione 3) Per il solo prompt D le chiamate
non si fanno a mano: le fa `valuta_n3.py`, lanciato da chi mantiene il
progetto, una per pacchetto, in fila. Le chiamate D sono 23 (033-055):
22 per bando e una senza avviso.

## 4. Chi fa che cosa

### 4.1 Il flusso

1. **Codice** (giro N1): testi, elenco delle schede, parole vietate per
   bando, assegnazione dei ruoli e dello strato, pacchetti del prompt A e
   del prompt C.
2. **Scrittore di scenari** (prompt A): legge l'avviso e scrive gli
   scenari: soggetto, bisogno in parole neutre, file, pagina, passo.
3. **Scrittore delle domande senza bando** (prompt C): entrambi i modelli.
4. **Codice** (giro N2): controlli sugli scenari; elenco delle
   riscritture; pacchetti del prompt B.
5. **Scrittore di domande** (prompt B): l'altro modello, **senza
   l'avviso e senza il passo**, scrive per ogni scenario la domanda nei
   due registri; per un terzo dei bisogni la scrive anche il modello che
   ha scritto lo scenario (domande doppie, sezione 4.6).
6. **Codice** (giro N3): controlli sulle domande; foglio; domande
   piantate; pacchetti del prompt D.
7. **Valutatore** (prompt D): una chiamata per bando.
8. **Chi mantiene il progetto** (giro N4): rilevazione delle piantate,
   campione, tutte le vicine, i disaccordi; decisioni; affini;
   congelamento.

### 4.2 Strato con le parole del titolo ammesse (decisione 8)

Il codice segna un bisogno su tre, prima delle chiamate: numera gli 80
bisogni in fila, bando dopo bando nell'ordine della tabella 2.1 e per
numero di scenario, e segna il 3°, il 6°, il 9° e così via, cioè **26
bisogni**. Con 4 bisogni per bando la posizione scorre, così lo strato
tocca tutti i tipi di scenario e quasi tutti i bandi. (Nella PROPOSTA,
con 3 bisogni per bando, la regola era: il bisogno di tipo ((k mod 3) + 1)
per il bando k, e nei bandi con 2 bisogni uno sì e uno no a bandi
alterni.) Lo scenario di questi bisogni
segue comunque le parole vietate (decisione 7); solo la domanda (prompt B)
può usare le parole del titolo, che le si danno. Il codice registra se la
domanda le usa davvero (colonna `usa_parole_titolo`).

(21/12/2026, sezione 0.6, voce 2) **Definizione nuova dello strato.**
Al giro N2 nessuna delle 52 domande dello strato ha usato una parola
del titolo. Lo strato diventa un **confronto a coppie**: per ognuno dei
26 bisogni, la variante "senza parola del titolo" (quella del prompt B)
e la variante "con parola del titolo" (prompt T, sezione 5.7, scritta
dallo stesso modello), nella colonna `variante_titolo` (`senza`, `con`;
vuota fuori dallo strato). Le due varianti stanno nello stesso gruppo
della divisione; la differenza si misura solo dentro le coppie (sezione
10). La variante "senza" resta la domanda principale del bisogno.
(21/12/2026, sezione 0.6, decisione su c) Le coppie sono 25: il bisogno
851fa7#2 (voce s431) esce dal confronto e resta con la sola variante
"senza", riscritta (pacchetto 032). (21/12/2026, sezione 0.6, decisione
1 dopo le chiamate 030-032) Le coppie sono **24**: anche la variante
"con" di 8ebe74#2 (voce s096) è scartata.

### 4.3 Vocabolario dei richiedenti

I 12 valori di `tipo` di `beneficiari_bando.csv`: `altra_impresa`,
`impresa_turistica`, `impresa_artigiana_commerciale`,
`professionista_autonomo`, `impresa_agricola`, `ricerca_formazione`,
`terzo_settore`, `altro_ente_pubblico`, `comune`, `unione_comuni`,
`cittadini_famiglie`, `qualsiasi_soggetto`. Al prompt si danno con una
spiegazione di una riga ciascuno (scritta al giro N1 dalle definizioni del
progetto).

### 4.4 Domande piantate

Circa il 10% delle voci date al valutatore, con il difetto noto, sparse
tra le chiamate e non segnate. Le costruisce il codice o le scrive chi
mantiene il progetto; la chiave sta solo nel foglio `piantate` e non va
mai a un modello. Con D1 e le domande doppie le voci sono circa 270,
quindi le piantate sono 25-30. Cinque tipi, almeno 5 per tipo:

| tipo | difetto | voce che deve dire NO o DUBBIO | chi la fa |
|---|---|---|---|
| P1 | passo di un altro bando, con il suo file e la sua pagina | 1 | codice |
| P2 | soggetto non ammesso dall'avviso | 2 | chi mantiene il progetto; (21/12/2026) codice, con la regola della sezione 0.6, confermata da chi mantiene il progetto |
| P3 | una parola vietata del titolo dentro la domanda, fuori dallo strato | 3 | codice |
| P4 | le due versioni chiedono cose diverse: parlato di un bisogno e tecnico di un altro dello stesso bando (sezione 17, voce 2) | 5 | codice |
| P5 | domanda "senza bando" a cui un bando in elenco risponde | 7 | chi mantiene il progetto; (21/12/2026) codice, con la regola della sezione 0.6, confermata da chi mantiene il progetto |

### 4.5 Domande vere

Le domande vere (registro e consulente pilota) stanno in un **file
separato**, `..\dati-grezzi\prova\insieme-n\vere.xlsx`, mai nel foglio da
cui si preparano i pacchetti. Non si ritoccano, non vanno a modelli
esterni, non passano dal valutatore. In questo piano non se ne legge
nessuna. Restano chiuse le 20 domande vere del 25/11, le 20 sulle spese,
le 24 della fermata 4 e il lotto 4.

Decisione D3 (18/12/2026): per ora servono **solo come confronto
descrittivo** (lunghezza, prima persona, quota di parole dell'avviso,
sezione 6), non come misura. Il bando atteso lo scrive chi mantiene il
progetto. Quali entrano si decide **dopo il congelamento**, con un via a
parte per leggere il registro. Non blocca nessun giro.

### 4.6 Domande doppie (voce 3 della sezione 16, approvata)

Per un terzo dei bisogni le due versioni della domanda le scrive **anche**
il modello che ha scritto lo scenario, in una chiamata del prompt B
diversa da quella in cui ha scritto lo scenario (conversazione nuova,
senza l'avviso). Il codice numera gli 80 bisogni come in 4.2 e segna il
1°, il 4°, il 7° e così via, cioè **27 bisogni**, diversi da quelli dello
strato. Gli scenari "doppi" entrano nelle stesse 4 chiamate del prompt B,
mescolati agli altri e non segnati.

- La domanda **principale** è quella del modello che non ha scritto lo
  scenario: è lei che conta nell'insieme. La domanda **doppia** (colonna
  `doppia`) non entra nel totale né nelle misure principali.
- Le doppie passano dai controlli e dal valutatore come le altre; una
  doppia scartata non scarta il bisogno.
- Nella divisione stanno nel gruppo del loro bisogno.
- Si misurano a parte: per gli stessi 27 bisogni, l'esito della ricerca
  sulla principale e sulla doppia, per dire quanto il risultato dipende
  da chi scrive la domanda. Solo descrizione, senza decisione.

## 5. I quattro prompt

Segnaposto tra graffe: li riempie il codice. Ogni prompt chiede solo JSON;
il codice rifiuta un'uscita che non si legge, dicendo quale, e la
chiamata si ripete una volta (sezioni 8.1 e 11).

### 5.1 Prompt A, scenario (chi legge l'avviso)

```
Ti do il testo di un avviso pubblico che concede un contributo, un
finanziamento o un'agevolazione. Il testo è diviso in pagine: ogni pagina
comincia con un segno come [[file A, pagina 3]].

Devi scrivere {n_bisogni} SCENARI. Uno scenario descrive una persona o un
ente che ha un bisogno a cui questo avviso risponde, ma che non sa che
l'avviso esiste. Non scrivi la domanda: la scriverà un'altra persona,
che non vedrà l'avviso. Per questo lo scenario deve essere chiaro da solo.

Tipi di scenario, nell'ordine:
1. "vorrei fare": chi chiede vuole fare o comprare una cosa e cerca un
   aiuto;
2. "posso chiederlo": chi chiede ha un dubbio sull'ammissibilità del suo
   tipo di soggetto o della sua situazione;
3. "un dettaglio": chi chiede vuole sapere una cosa pratica (una spesa
   ammessa, un tetto, un termine, un obbligo), ma senza sapere di quale
   avviso si tratta;
4. uno dei tre tipi qui sopra, a tua scelta, con un tipo di soggetto o un
   argomento diverso dai primi tre scenari.
{nota_numero_scenari}

Regole:
- Chi chiede deve essere tra i soggetti che l'avviso ammette. Scegli il
  tipo di soggetto SOLO da questo elenco, scritto esattamente così:
  {vocabolario_richiedenti}
  Se l'avviso ammette più di un tipo, usa tipi diversi in scenari
  diversi.
- Il bisogno si scrive in una riga, al più 30 parole, in PAROLE NEUTRE:
  le parole che userebbe una persona qualunque per descrivere la sua
  situazione, non quelle dell'avviso. Dove l'avviso usa un termine
  tecnico, scrivi che cosa è, non il termine.
- Nel bisogno non usare: il nome dell'avviso, le sigle del programma,
  numeri di decreto o di articolo, importi, percentuali, date, anni.
- Nel bisogno non usare nessuna di queste parole, né parole che hanno la
  stessa radice: {parole_vietate}
- Per ogni scenario copia ALLA LETTERA dal testo il passo che risponde al
  bisogno: un solo tratto continuo, da 40 a 300 caratteri, senza puntini,
  senza tagli in mezzo, senza correggere niente. Indica il file e la
  pagina del segno che precede il passo.
- I passi dei diversi scenari devono venire da articoli o sezioni
  diverse dell'avviso.
- Niente nomi di persone, di aziende o di luoghi reali più piccoli della
  regione; niente dati personali.

Rispondi SOLO con un array JSON, senza testo prima o dopo, con un oggetto
per scenario e queste chiavi:
{"id_bando": "{id_bando}", "numero": 1, "tipo_scenario": "vorrei fare",
 "tipo_richiedente": "...", "bisogno": "...", "file": "A", "pagina": 3,
 "passo": "...", "perche_risponde": "..."}

TESTO DELL'AVVISO
{testo_con_segni}
```

`{n_bisogni}` è 4 per i 18 avvisi non piccoli e 2 per i 4 piccoli (D1).
`{nota_numero_scenari}`: per gli avvisi non piccoli "Scrivi uno scenario
per ciascuno dei tipi 1, 2, 3 e 4."; per i piccoli "Questo avviso è breve:
scrivi solo i tipi 1 e 2." Nel JSON, il quarto scenario ha `numero` 4 e
come `tipo_scenario` il tipo scelto tra i primi tre.

(Testo della PROPOSTA, prima di D1: la nota si chiamava
`{nota_due_bisogni}` e i tipi erano solo i primi tre, "uno per tipo"; il
quarto era previsto come aggiunta in caso di D1 a 4 bisogni.)

### 5.2 Prompt B, domanda (chi non vede l'avviso)

```
Ti do una serie di SCENARI: ognuno descrive una persona o un ente con un
bisogno. Per ogni scenario scrivi la domanda che questa persona farebbe a
un assistente che aiuta a trovare contributi e finanziamenti, in Toscana.

Per ogni scenario scrivi DUE versioni della stessa domanda:
- "parlato": come la scriverebbe in una chat una persona non esperta, in
  prima persona, con parole sue, anche generiche o imprecise. Niente
  saluti, niente errori di battitura fatti apposta, niente dialetto.
- "tecnico": come la scriverebbe un consulente o un tecnico per conto di
  quel soggetto, con i termini del suo settore.
Le due versioni chiedono la stessa cosa, per lo stesso tipo di soggetto.

Varia l'attacco: non cominciare le domande sempre allo stesso modo. Nel
parlato vanno bene anche frasi brevi, senza formule di cortesia.

Non aggiungere dettagli che lo scenario non contiene. Se lo scenario non
dice per che cosa è il contributo, non inventarlo: scrivi la domanda con
quello che c'è.

Regole per ogni domanda:
- una sola domanda: nel parlato da 6 a 40 parole, nel tecnico da 10 a 40;
- deve contenere il bisogno: chi legge la domanda da sola deve capire che
  cosa si vuole fare o sapere, e che tipo di soggetto chiede;
- niente numeri di decreto o di articolo, niente anni, niente date,
  niente importi presi dallo scenario;
- niente nomi di persone, di aziende o di luoghi reali più piccoli della
  regione; niente dati personali;
- non usare le parole vietate indicate per lo scenario, né parole con la
  stessa radice, TRANNE quando lo scenario dice "parole del titolo
  ammesse: sì": allora puoi usarle, se una persona le userebbe, ma non
  sei obbligato.

Rispondi SOLO con un array JSON, senza testo prima o dopo, con un oggetto
per scenario:
{"id_scenario": "...", "parlato": "...", "tecnico": "..."}

SCENARI
{scenari}
```

Ogni scenario in `{scenari}` porta solo: `id_scenario`, tipo di
richiedente (con la sua riga di spiegazione), tipo di scenario, bisogno,
"parole del titolo ammesse: sì/no", parole vietate e, per lo strato, il
titolo del bando. **Mai il passo, la pagina o il testo dell'avviso.**

(21/12/2026, sezione 0.5, voce 1) Aggiunto al prompt, prima delle
chiamate B, il paragrafo "Non aggiungere dettagli che lo scenario non
contiene. Se lo scenario non dice per che cosa è il contributo, non
inventarlo: scrivi la domanda con quello che c'è." Testo di prima: lo
stesso prompt senza quel paragrafo; i pacchetti B generati con quel
testo non sono stati usati e sono stati sostituiti.

### 5.3 Prompt C, domande senza bando

```
Ti do l'elenco di tutti i bandi di un archivio: per ognuno id, titolo,
ente, se ha l'avviso ("con avviso" o "senza avviso"), tipi di richiedente
ammessi e che cosa finanzia, quando la scheda lo dice.

Devi scrivere 30 domande plausibili di persone, imprese, enti del terzo
settore e comuni di un territorio di montagna della Toscana, che cercano
un contributo, un finanziamento o un'agevolazione, e a cui NESSUNO di
questi bandi risponde.

- 15 LONTANE: bisogni che non hanno niente a che fare con i bandi in
  elenco. Devono essere comunque richieste di un aiuto economico (non
  domande su pratiche, orari, documenti o servizi).
- 15 VICINE: bisogni che somigliano a quello di un bando in elenco ma ne
  restano fuori per UNO di questi motivi:
  "soggetto": chi chiede non è tra i tipi ammessi;
  "spesa": la cosa da fare o comprare non è tra quelle finanziate;
  "territorio": solo se la scheda del bando limita il territorio.
  Per ogni vicina indica l'id del bando più vicino. Al più una vicina per
  bando. Almeno 10 delle 15 vicine devono avere come bando vicino un
  bando segnato "con avviso".

Regole: registro parlato, prima persona, da 6 a 40 parole; settori e
soggetti vari; tipo di richiedente solo da questo elenco:
{vocabolario_richiedenti}
Niente nomi di persone, di aziende o di luoghi reali più piccoli della
regione; niente dati personali. Non nominare i bandi in elenco. Nelle
vicine puoi usare le parole dell'argomento del bando vicino; nelle
lontane non usare le parole dei titoli in elenco.

Rispondi SOLO con un array JSON, senza testo prima o dopo, con un oggetto
per domanda:
{"numero": 1, "tipo": "lontana", "tipo_richiedente": "...",
 "domanda": "...", "id_bando_vicino": null, "motivo_fuori": null,
 "spiegazione": "..."}
Per le vicine, "motivo_fuori" è "soggetto", "spesa" o "territorio".

ELENCO DEI BANDI
{elenco_schede}
```

### 5.4 Prompt D, valutatore (una chiamata per bando)

```
Sei il valutatore di un insieme di domande scritto per provare un motore
di ricerca di bandi. Non riscrivere niente: giudica.

Ti do: il testo di un avviso (con i segni di pagina), la sua scheda,
l'elenco di tutti i bandi dell'archivio e una serie di VOCI da giudicare.
Alcune voci possono avere difetti messi apposta: giudica ognuna da sola.
Ogni voce dice a quali domande devi rispondere ("rispondi a: ..."):
rispondi a quelle e solo a quelle.

Le voci di tipo "con bando" portano: domanda, tipo di richiedente, passo
citato con file e pagina, eventuale versione nell'altro registro, e, se
ti chiedono la domanda 3, le parole vietate. Le domande sono:
1. il passo citato risponde davvero alla domanda?
2. il tipo di richiedente della domanda è tra i soggetti che l'avviso
   ammette?
3. la domanda evita il nome dell'avviso e le parole vietate?
4. la domanda è scritta come la scriverebbe una persona vera nel suo
   registro? Se NO, indica un difetto preciso.
5. la versione nell'altro registro chiede la stessa cosa, per lo stesso
   soggetto?
6. guardando l'elenco, un altro bando potrebbe rispondere altrettanto
   bene? Se SÌ, indica gli id.
8. la domanda si capisce da sola, senza sapere di quale avviso si parla?
9. la domanda contiene numeri, date, sigle o codici presi dall'avviso?
   (qui SÌ è un difetto)

Le voci di tipo "vicina" portano: domanda, id del bando vicino, motivo per
cui ne resterebbe fuori. Oltre alla 4 e alla 8, le domande sono:
7. è vero che nessun bando in elenco risponde? Per il bando vicino
   controlla sul testo dell'avviso che ti do; per gli altri, sulle
   schede. Se NO, indica gli id.
10. il motivo indicato (soggetto, spesa, territorio) è quello giusto?

Le voci di tipo "lontana" portano solo la domanda.

Per ogni risposta scrivi PRIMA il motivo, in una riga, POI l'esito:
"SÌ", "NO" o "DUBBIO". Usa DUBBIO quando il testo non basta per decidere.

Rispondi SOLO con un array JSON, senza testo prima o dopo, con un oggetto
per voce e per domanda:
{"id": "...", "voce": 1, "motivo": "...", "esito": "SÌ", "bandi": []}
"bandi" è una lista di id, solo per le voci 6 e 7.

TESTO DELL'AVVISO
{testo_con_segni}

SCHEDA DEL BANDO
{scheda}

ELENCO DEI BANDI
{elenco_schede}

VOCI DA GIUDICARE
{voci}
```

Le voci di una chiamata sono le domande del bando, le vicine che hanno
quel bando come bando vicino e le piantate assegnate a quel bando. La
chiamata in più ("lontane e vicine senza avviso") non ha il testo
dell'avviso: il valutatore giudica le vicine il cui bando vicino non ha
avviso sulla sola scheda, e lo si segna. Il valutatore non vede quale
modello ha scritto la voce, né lo strato, né se una domanda è doppia.

Il codice scrive in ogni voce "rispondi a: ...":
- con bando, fuori dallo strato: 1, 2, 3, 4, 5, 6, 8, 9;
- con bando, **nello strato**: 1, 2, 4, 5, 6, 8, 9. **La voce 3 non si
  chiede** (correzione 3 del 18/12/2026): le parole del titolo nello
  strato le controlla il codice (colonna `usa_parole_titolo`), e il nome
  dell'avviso, le sigle e i codici li coprono il controllo del codice
  sui numeri e la voce 9;
- vicina: 4, 7, 8, 10;
- lontana: 4, 7, 8.

Un motivo contrario, valutato e lasciato: l'assenza della voce 3 dice in
modo indiretto al valutatore che la domanda è nello strato. Non pesa,
perché nessun'altra voce dipende dallo strato, e le piantate di tipo P3
(sezione 4.4) stanno fuori dallo strato e hanno la voce 3. Le parole
vietate si danno solo alle voci con la voce 3.

(21/12/2026, sezione 0.6, scelte h e l) Nelle voci c'è anche una riga
"registro"; le vicine portano il tipo di richiedente. Nella chiamata
senza avviso, al posto del testo e della scheda c'è una riga che dice
che le voci si giudicano sulle schede dell'elenco.

(Testo della PROPOSTA, prima della correzione: la voce 3 diceva "se
'parole del titolo ammesse: sì', rispondi SÌ", e ogni voce portava
"parole del titolo ammesse: sì/no", in contraddizione con la nota che il
valutatore non vede lo strato.)

(21/12/2026, sezione 0.6, voce 2, scelta e) Le due varianti dello strato
("senza" e "con parola del titolo") sono voci "con bando, nello strato":
la voce 3 non si chiede per nessuna delle due. Il valutatore non vede la
variante, come non vede lo strato.

### 5.5 Blocco di riscrittura dello scenario (21/12/2026, sezione 0.4, voce 5)

Il pacchetto di riscrittura è il file di invio della chiamata d'origine
(prompt A, stesso modello e stesso ruolo), parola per parola, seguito da
questo blocco. Nei nomi dei file il prompt si chiama **R**.

```
===== FINE DEL TESTO DELL'AVVISO =====

RISCRITTURA DI SCENARI GIÀ SCRITTI

Non scrivere scenari nuovi e non usare il formato di risposta indicato
sopra. Per questo avviso sono già stati scritti gli scenari qui sotto, ma
il passo citato non torna con il testo, per il motivo indicato. Il
bisogno e il tipo di richiedente restano quelli: non cambiarli.

Per ogni scenario rifai solo file, pagina, passo e perche_risponde,
seguendo le regole sul passo scritte sopra: un solo tratto continuo,
copiato ALLA LETTERA dal testo, da 40 a 300 caratteri, senza puntini,
senza tagli in mezzo e senza correggere niente, nemmeno numeri, sigle o
parole spezzate. Indica il file e la pagina del segno che precede il
passo.

Se nel testo non c'è un passo che risponde al bisogno, non inventarlo:
scrivi null in file, pagina e passo, e in perche_risponde il motivo.

Rispondi SOLO con un array JSON, senza testo prima o dopo, con un oggetto
per scenario e queste chiavi:
{"id_bando": "{id_bando}", "numero": 1, "file": "A", "pagina": 3,
 "passo": "...", "perche_risponde": "..."}

SCENARI DA RIFARE
{scenari_da_rifare}
```

Ogni scenario in `{scenari_da_rifare}` porta: numero, tipo di scenario,
tipo di richiedente, bisogno, file e pagina indicati, passo citato e
motivo del controllo (la quota del passo trovata nel testo e il punto in
cui il passo smette di tornare).

### 5.6 Blocco di riscrittura delle domande (21/12/2026, sezione 0.6, voce 1)

Il pacchetto di riscrittura di una domanda è il prompt B (sezione 5.2),
con in `{scenari}` solo gli scenari delle voci da riscrivere, scritti
come nel pacchetto d'origine (stesso `id_scenario`), seguito da questo
blocco. Stesso modello e stesso ruolo della chiamata d'origine. Nei nomi
dei file il prompt si chiama **RD**.

```
===== FINE DEGLI SCENARI =====

RISCRITTURA DI DOMANDE GIÀ SCRITTE

Non scrivere domande nuove e non usare il formato di risposta indicato
sopra. Per gli scenari qui sopra le due versioni della domanda sono già
state scritte, ma una versione, o tutte e due, non rispetta una regola,
per il motivo indicato. Il bisogno e il tipo di soggetto restano quelli
dello scenario: non cambiarli.

Riscrivi solo le versioni segnate "da riscrivere", seguendo le regole
scritte sopra, senza la parola o la sigla nominata nel motivo e senza
parole che abbiano la stessa radice. La versione segnata "riferimento"
non si riscrive: la versione nuova deve chiedere la stessa cosa, per lo
stesso tipo di soggetto.

Rispondi SOLO con un array JSON, senza testo prima o dopo, con un oggetto
per versione da riscrivere:
{"id_scenario": "...", "registro": "parlato", "domanda": "..."}

VERSIONI DA RISCRIVERE
{versioni_da_riscrivere}
```

Ogni voce in `{versioni_da_riscrivere}` porta: `id_scenario`; per ogni
registro da riscrivere la versione di prima e il motivo, che nomina la
parola o la sigla da evitare ("ha la stessa radice della parola
vietata", "il controllo la considera vicina alla parola vietata", "è
una sigla presa dall'avviso"); l'altro registro, se passa, come
"riferimento".

Impronta del blocco (sha256 del testo tra i due segni ```, come per gli
altri prompt; anche nel foglio "fonti"):
`23344d6508912f6a22f7d83334240c236f336ef150ca8a3279ae7d9ecb274dea`.

### 5.7 Prompt T, variante con le parole del titolo (21/12/2026, sezione 0.6, voce 2)

Allo stesso modello che ha scritto la variante di prima (prompt B), in
una conversazione nuova. Senza l'avviso, senza il passo, senza un
elenco di parole vietate.

```
Ti do una serie di SCENARI: ognuno descrive una persona o un ente con un
bisogno. Per ogni scenario c'è già una domanda, in due versioni, che
questa persona farebbe a un assistente che aiuta a trovare contributi e
finanziamenti, in Toscana:
- "parlato": come la scriverebbe in una chat una persona non esperta, in
  prima persona, con parole sue;
- "tecnico": come la scriverebbe un consulente o un tecnico per conto di
  quel soggetto, con i termini del suo settore.

Per ogni scenario ti do anche il titolo di un bando e alcune parole di
quel titolo. Riscrivi le due versioni usando almeno una di queste parole
del titolo, in modo naturale, come farebbe una persona che le conosce.
Ognuna delle due versioni deve contenere almeno una delle parole
indicate; va bene anche al singolare o al plurale, o con un'altra
desinenza. Tra le parole indicate preferisci la più specifica, quella
che una persona userebbe per cercare proprio questo bando.

Per il resto cambia il meno possibile: le due versioni chiedono la
stessa cosa di prima, per lo stesso tipo di soggetto, ognuna nel suo
registro. Non aggiungere dettagli che lo scenario non contiene.

Regole per ogni domanda:
- una sola domanda: nel parlato da 6 a 40 parole, nel tecnico da 10 a 40;
- non scrivere il titolo intero del bando;
- non copiare dal titolo numeri, anni o codici; niente numeri di
  decreto o di articolo, niente anni, niente date, niente importi;
- niente nomi di persone, di aziende o di luoghi reali più piccoli della
  regione; niente dati personali.

Rispondi SOLO con un array JSON, senza testo prima o dopo, con un oggetto
per scenario:
{"id_scenario": "...", "parlato": "...", "tecnico": "..."}

SCENARI
{scenari}
```

Ogni scenario in `{scenari}` porta: `id_scenario` (lo stesso del
pacchetto B), tipo di richiedente con la sua riga di spiegazione, tipo
di scenario, bisogno, titolo del bando, "parole del titolo da usare"
(scelta a della sezione 0.6) e le due versioni di prima.

Impronta del prompt (sha256 del testo tra i due segni ```; anche nel
foglio "fonti"):
`ce6a18e076af6c04de43e33a3d805cebff780c3cccfb1f630de4955bb613f27c`.

(21/12/2026, sezione 0.6, decisioni su a e f, prima di qualunque
chiamata) Testo di prima: la regola diceva "non copiare dal titolo
numeri, anni, sigle o codici", e mancava la frase "Tra le parole
indicate preferisci la più specifica, quella che una persona userebbe
per cercare proprio questo bando."; impronta di prima
`7435eac11f39a388…`. I pacchetti T generati con quel testo non sono
stati usati e sono stati sostituiti.

## 6. Controlli del codice

Fatti prima del valutatore; ogni esito sta in un foglio lungo
(`controlli`: id, controllo, esito, dettaglio).

| controllo | su che cosa | come | esiti |
|---|---|---|---|
| uscita leggibile | ogni uscita | JSON valido, chiavi attese, valori ammessi | sì / no |
| identificativi | scenari, vicine | `id_bando` e `id_bando_vicino` tra i 113; tipo di richiedente nel vocabolario | sì / no |
| passo | scenari | sul testo dato al modello, normalizzato (spazi e a capo, trattini di sillabazione, apostrofi e virgolette tipografici): sottostringa esatta; se no, la parte più lunga in comune | esatto / quasi (almeno il 90% dei caratteri del passo, in un tratto) / assente |
| pagina | scenari | il passo cade dopo il segno indicato e prima del successivo | sì / no |
| frammenti del passo | scenari | i frammenti dell'archivio che contengono il passo, su una **copia** del Chroma | elenco degli id; "a cavallo" se nessuno lo contiene da solo |
| parole vietate | scenari, domande fuori dallo strato | radice Snowball uguale (`Radici`) **oppure** `_simili` di `interrogazioni_bandi.py`, con le parole vietate del bando | nessuna / elenco |
| parole del titolo nello strato | domande dello strato | come sopra | colonna `usa_parole_titolo` |
| numeri e codici | scenari, domande | cifre, anni, "art.", "decreto", "d.d.", sigle in maiuscolo presenti nell'avviso | nessuno / elenco |
| lunghezza | domande | parlato da 6 a 40 parole, tecnico da 10 a 40 (correzione 1); senza bando da 6 a 40 (sezione 17, voce 1) | sì / no |
| vicine con avviso | ogni risposta del prompt C | almeno 10 delle 15 vicine hanno un bando vicino "con avviso" (correzione 2) | sì / no |
| coppie | domande | parlato e tecnico entrambi presenti e diversi | sì / no |
| doppioni | domande | uguali dopo la normalizzazione | sì / no |
| quasi doppioni | domande dello stesso bando, e senza bando tra loro | sovrapposizione delle radici di contenuto (Jaccard) di almeno 0,6 | segnalazione, non scarto |
| ammissibilità, in parte | scenari | il tipo di richiedente è tra i `tipo` del bando in `beneficiari_bando.csv`, oppure il bando ha `qualsiasi_soggetto` | sì / no |
| pagine citate | scenari | distribuzione delle pagine per bando | descrizione |
| conteggi | tutto | per bando, famiglia di oggetto, tipo di scenario, registro, strato, doppie, provenienza, aperti e scaduti | descrizione |

Le parole vietate di un bando (decisione 1): le radici Snowball delle
parole del titolo di almeno 3 lettere, non numeri, presenti in al più 3
dei 113 titoli. Esempi dal 18/12: "parchegg", "riproduttor", "tirocin",
"apist", "welf" vietate; "contrib" (29 titoli), "lavor" (13), "comun"
(6) libere. Al prompt si danno le parole del titolo che hanno quelle
radici, non le radici.

(21/12/2026, giro N2; sezione 0.4) Precisazioni ai controlli:
- **passo**: il confronto ignora anche gli spazi dentro le parole (voce
  1); il confronto con i soli spazi compressi resta come descrizione
  (colonna `passo_spazi_compressi`);
- **pagina**: se il passo è esatto e compare in un solo punto del testo,
  una pagina sbagliata la corregge il codice e la annota (voce 2);
- **frammenti del passo**: con la stessa regola sugli spazi, sui
  frammenti dello stesso file (stesso sha256) della copia del Chroma
  (voce 9);
- **numeri e codici**: IVA, ISEE, SPID, PEC e IBAN non contano come
  sigle copiate dall'avviso (voce 4);
- **luoghi**, segnalazione nuova (voce 7), su scenari, domande senza
  bando e domande del prompt B: un nome di un elenco chiuso di luoghi
  della Toscana più piccoli della regione (province e città capoluogo,
  zone come Garfagnana o Mugello, i comuni del territorio pilota),
  scritto in `comune_n.py` il 21/12/2026; in più, come descrizione, le
  parole con l'iniziale maiuscola a metà frase che non sono in un elenco
  di parole comuni (Toscana, Comune, Regione e simili);
- parole vietate, sigle e lunghezze del **bisogno e del passo** negli
  scenari si annotano e non portano a riscritture (voce 3).

(21/12/2026, giro N3; sezione 0.6) Controlli in più:
- **domande riscritte** (prompt RD): gli stessi controlli delle domande
  del prompt B, sul registro riscritto; la coppia si ricontrolla con
  l'altro registro;
- **variante "con parola del titolo"** (prompt T), per ognuna delle due
  versioni: usa almeno una delle parole del titolo date (come il
  controllo delle parole vietate: radice uguale oppure `_simili`); non
  copia numeri o codici del titolo (cifre e sigle del titolo); più gli
  stessi controlli delle domande del prompt B, tranne le parole
  vietate (lunghezza, numeri e codici dell'avviso, luoghi, coppia,
  doppioni, e il quasi doppione con la variante "senza" come
  descrizione).
- (21/12/2026, sezione 0.6, decisioni su a e f) nelle varianti "con
  parola del titolo" il controllo dei numeri e codici **non segnala le
  sigle che stanno nel titolo** (GOL, PMI, BEI e simili); segnala sempre
  cifre, anni e codici come "2023-0118", del titolo e dell'avviso. Il
  codice registra, per ogni versione, quale parola del titolo usa
  (colonna `parola_titolo_usata`) e in quanti titoli su 113 compare la
  sua radice (colonna `titoli_con_la_parola`).

Non fattibili dal codice, e quindi dal valutatore e dalla lettura: se il
passo risponde, se il registro è credibile, se le due versioni chiedono la
stessa cosa, se una vicina resta davvero fuori, l'ammissibilità sulle
condizioni scritte in testo libero.

Descrizione in più, senza decisione: per ogni domanda, la quota delle sue
radici di contenuto presenti nell'avviso atteso e in al più 3 famiglie;
riportata per registro, per strato e per provenienza. Dice quanto le
domande prendono le parole dell'avviso nonostante la scrittura in due
tempi.

## 7. Valutatore, lettura, decisioni

### 7.1 Il valutatore

Una chiamata per bando (sezione 5.4). Il motivo viene prima dell'esito;
"DUBBIO" vale come NO per le decisioni, ma porta la domanda in lettura.

### 7.2 La lettura di chi mantiene il progetto

Legge:
- un campione di **una domanda su dieci** con bando, stratificato per
  provenienza, tipo di scenario e registro, **almeno 15**: per ogni voce
  scrive il suo esito senza vedere quello del valutatore, poi si contano
  gli accordi;
- **tutte le vicine** (decisione 10) e tutte le lontane segnate DUBBIO o
  NO alla voce 7;
- tutte le domande in cui codice e valutatore non concordano, e quelle con
  un DUBBIO.

### 7.3 Decisione per ogni domanda

- **tenuta**: controlli del codice tutti passati (passo esatto o quasi,
  pagina, parole vietate, numeri, lunghezza, coppie, identificativi) e
  valutatore SÌ alle voci 1, 2, 5, 8 e alla 3 dove è chiesta (sezione
  5.4), NO alla 9, e non NO alla 4;
- **scartata**: valutatore NO alla voce 1 o alla 2 confermato dalla
  lettura, oppure passo assente dopo la riscrittura;
- **da rivedere**: tutto il resto; decide chi mantiene il progetto.

Riscrittura: **una sola**, prima del congelamento, dallo stesso modello e
nello stesso ruolo, con il motivo del controllo. Passo assente o pagina
sbagliata: si riscrive lo scenario. Parola vietata, numero, lunghezza o
coppia: si riscrive la domanda. Dopo la riscrittura i controlli si
rifanno; se non passa, il bisogno è scartato.

Un bisogno è tenuto solo con **entrambe** le versioni: mai una coppia a
metà. Una domanda senza bando è tenuta se la voce 7 è SÌ e la lettura lo
conferma; tra le tenute se ne scelgono al più 30, con il codice, il più
vicine possibile a metà lontane e metà vicine e a una vicina per bando.

(21/12/2026, giro N2; sezione 0.4) La riscrittura di uno scenario rifà
solo file, pagina e passo, con il blocco della sezione 5.5; se il
modello dice che non c'è un passo adatto, il bisogno si scarta, con le
sue domande. Una domanda senza bando con un luogo più piccolo della
regione non si riscrive e resta fuori dalla scelta delle 25-30 tenute
(voce 7). Un richiedente non ammesso secondo la scheda e giudicato
ammesso dal valutatore alla voce 2 va in un elenco a parte di possibili
errori della scheda (voce 8).

(21/12/2026, sezione 0.5, voce 2) Un NO o un DUBBIO alla voce 8 non è un
motivo di scarto e non rende la domanda "da rivedere" per sé: la
domanda va nello strato "dentro il bando", se la lettura di chi mantiene
il progetto lo conferma (colonna `strato_dentro_bando` nel foglio
"domande"). Gli altri motivi di scarto e di "da rivedere" restano.

(21/12/2026, giro N3; sezione 0.6) La riscrittura di una domanda rifà
solo il registro che non passa, con il blocco della sezione 5.6; l'altro
registro resta com'è e si ricontrolla la coppia. Una variante "con
parola del titolo" che non passa si riscrive una volta; se non passa
ancora si scarta la sola variante (scelta d). Nella scelta delle 25-30
domande senza bando tenute i due modelli sono **bilanciati** (voce 3):
la regola di prima (metà lontane e metà vicine, una vicina per bando)
vale dentro ogni modello, con al più una domanda di differenza tra i
due.

## 8. Foglio e file

Cartella `..\dati-grezzi\prova\insieme-n\`. File:
- `testi\` (un testo con i segni di pagina per bando) e `elenco_schede.txt`;
- `pacchetti\` (un file per chiamata, numerati, sezione 8.1);
- `risposte\` (le risposte JSON, una per chiamata, con il nome fisso del
  pacchetto: cartella sola per tutti i giri);
- `insieme_n.xlsx`, il foglio;
- `insieme_n_divisione.csv` e `insieme_n.sha256`;
- `vere.xlsx`, a parte (sezione 4.5).

Fogli di `insieme_n.xlsx`:

**domande**, una riga per domanda:
`id`; `id_bisogno` (lega i due registri); `provenienza_scenario`
(modello); `provenienza_domanda` (modello); `tipo` (con bando, senza
bando lontana, senza bando vicina); `numero_scenario` (1-4);
`tipo_scenario` (vorrei fare, posso chiederlo, un dettaglio);
`strato_titolo` (sì/no); `usa_parole_titolo`; `doppia` (sì/no, sezione
4.6); `id_bando_atteso`; `id_famiglia`; `id_famiglia_oggetto`; `stato_bando`
(aperto/scaduto alla data dello stato); `id_bando_vicino`; `motivo_fuori`;
`registro`; `tipo_richiedente`; `bisogno`; `domanda`; `file` (nome);
`sha256_file`; `pagina`; `passo`; `frammenti_del_passo`; `affini`
(id separati da `|`); `decisione` (tenuta, scartata, da rivedere);
`riscritta` (sì/no); `meta` (taratura, controllo); `note`.
(21/12/2026, sezione 0.6) In più: `variante_titolo` (`senza`, `con`;
vuota fuori dallo strato) e `strato_dentro_bando` (sezione 0.5).

**controlli** (sezione 6), **valutatore** (id, voce, motivo, esito,
bandi), **lettura** (id, voce, esito di chi legge), lunghi, una riga per
domanda e voce.

**chiamate**: una riga per chiamata (numero del pacchetto, prompt, ruolo
del modello, **quale modello** ha scelto chi mantiene il progetto (D4),
versione del modello se nota, data, bando o gruppo, nome del file di
risposta, sha256 del pacchetto e della risposta, esito della lettura del
file).

**famiglie**: una riga per bando con avviso (id_bando, id_famiglia,
`stesso_oggetto` sì/no, id_famiglia_oggetto), sezione 2.1.

**piantate**: la chiave delle domande piantate (sezione 4.4).

**fonti**: sha256 di `bandi.csv`, `beneficiari_bando.csv`,
`interventi_bando.csv`, `documenti_bandi.csv`, `scadenze_bando.csv`, di
ogni testo dato ai modelli e dell'elenco delle schede; **data dello
stato**.

Si riusano da `..\dati-grezzi\prova\tappa-6b\crea_foglio_h.py`
`chi_puo_chiedere`, `cosa_finanzia`, `impronta` e lo schema dei fogli
"chiave" e "fonti"; `bandi_aperti_con_avviso` senza il filtro sugli
scaduti. Lo script nuovo si ferma se il foglio esiste già, come quello
di H.

### 8.1 Pacchetti e risposte (correzione 4)

- **Un file per chiamata** in `pacchetti\`, numerato nell'ordine in cui
  le chiamate vanno fatte, con un numero unico per tutto l'insieme:
  `NNN_<prompt>_<modello>_<bando o gruppo>.txt`, per esempio
  `001_A_m1_parcheggi-2026.txt`; `m1`, `m2`, `m3` sono i ruoli della
  sezione 3.2. Le riscritture prendono i numeri successivi all'ultimo
  usato.
- **In testa a ogni pacchetto, un elenco di controllo**, separato dal
  testo da incollare da una riga `===== DA QUI SI INCOLLA =====`:
  - numero della chiamata e totale del giro;
  - modello da usare (ruolo e nome scelto al giro N1);
  - "conversazione nuova, senza memoria delle conversazioni precedenti";
  - che cosa incollare: tutto il testo sotto la riga di separazione;
  - nome con cui salvare la risposta: `risposte\NNN_<...>.json`, lo
    stesso nome del pacchetto con l'estensione cambiata;
  - "salvare solo il JSON della risposta, senza testo prima o dopo".
- **Un elenco di tutte le chiamate del giro**, `pacchetti\elenco_NN.txt`
  (NN il giro), con una riga per chiamata e una casella da spuntare.
- **Risposte con nomi fissi in una cartella sola**, `risposte\`. Il
  codice legge la cartella intera e, per ogni chiamata attesa, dice:
  presente e leggibile; **mancante**; **non si legge**, con il nome del
  file e il motivo (JSON non valido, chiave mancante, valore fuori
  vocabolario, `id_bando` diverso da quello del pacchetto, numero di
  oggetti sbagliato). Un file con un nome non atteso si segnala e non si
  legge. Un file che non si legge si rifà con la stessa chiamata, una
  volta (sezione 11).

(18/12/2026, giro N1; sezione 0.2, voci 6-9):
- i nomi dei file usano i ruoli `M1`, `M2` e `V` (per esempio
  `001_A_M1_<id_bando>.txt`);
- per ogni chiamata c'è anche `invio\<stesso nome>.txt`, con il solo
  testo da mandare; l'elenco di controllo dice "incolla il testo,
  oppure allega il file di invio\";
- per ogni modello la prima chiamata è il pacchetto più lungo, come
  prova; se il modello non lo accetta o tronca la risposta, chi mantiene
  il progetto si ferma e i ruoli si riassegnano prima delle altre
  chiamate. La regola sta in testa a `elenco_NN.txt`;
- chi legge le risposte ricalcola prima l'impronta del pacchetto e del
  file di invio e la confronta con quella scritta alla preparazione;
  se non torna, la risposta non si legge;
- **pacchetti D**: l'elenco di controllo dice che ogni chiamata del
  valutatore si fa in una conversazione nuova, una per bando, senza
  accesso a documenti o note del progetto. (21/12/2026, sezione 0.6,
  decisione 3) Sostituito: l'elenco di controllo dei pacchetti D dice
  che il valutatore V è un modello della famiglia di quello dell'app,
  scelto da chi mantiene il progetto (parametro `--modello`); che la
  chiamata la fa `valuta_n3.py` con un solo messaggio, il testo del
  file di invio, senza altre istruzioni, senza strumenti e senza
  ricerca in rete; che ogni chiamata è indipendente, senza memoria e
  senza accesso a documenti o note del progetto; e dove il programma
  salva la risposta.

(21/12/2026, giro N2):
- le chiamate del giro N2 continuano la numerazione (dalla 025), con
  `chiamate_02.csv`, `pacchetti\elenco_02.txt` e le stesse cartelle;
- nei pacchetti B ogni scenario ha un `id_scenario` opaco (per esempio
  `s017`), che non dice bando, modello né se la domanda è doppia; la
  chiave sta solo in `chiave_b.csv`, fuori dai pacchetti;
- le riscritture si chiamano con il prompt `R` (sezione 5.5);
- `leggi_risposte.py --giro 02` legge anche le risposte B e R.

(21/12/2026, giro N3):
- le chiamate del giro N3 continuano la numerazione (dalla 030), con
  `chiamate_03.csv`, `pacchetti\elenco_03.txt`, la chiave
  `chiave_n3.csv` e le stesse cartelle;
- i prompt nuovi si chiamano **RD** (riscrittura delle domande, sezione
  5.6) e **T** (variante con le parole del titolo, sezione 5.7);
- `leggi_risposte.py --giro 03` legge anche le risposte RD e T.

(21/12/2026, giro N3, fermata 3):
- le chiamate del valutatore sono 033-055, in `chiamate_03d.csv` e
  `pacchetti\elenco_03d.txt`, nell'ordine dei caratteri decrescenti (la
  più lunga per prima, come prova); le voci di ogni chiamata e le
  domande chieste, senza la chiave delle piantate, in `voci_d.csv`;
- le chiama `valuta_n3.py` (sezione 0.6, decisione 3); il suo registro
  è `registro_valutatore.csv`; le risposte fermate dal limite di
  lunghezza o rifiutate vanno in `scartate\`; (21/12/2026) il testo di
  ogni risposta così come arriva sta in `risposte_grezze\`, e in
  `risposte\` va il testo senza l'involucro (sezione 12.2);
- `leggi_risposte.py --giro 03d` legge le risposte del valutatore: ogni
  voce con ogni domanda chiesta, una volta sola, esito SÌ, NO o DUBBIO.
  (21/12/2026, sezione 0.6, decisioni dopo il giro del valutatore) La
  chiave "bandi" assente vale lista vuota; dopo un secondo tentativo le
  voci mancanti si segnano "non giudicate"; le segnalazioni vanno in
  `segnalazioni_03d.csv`. `valuta_n3.py --rifai` rifà una chiamata una
  volta sola, conservando la prima risposta in `scartate\`.

## 9. Affini, divisione, congelamento

### 9.1 Affini (decisione 3)

- Gemelli di famiglia con lo stesso oggetto: affini d'ufficio. Oggi solo
  i due bandi Pmi.
- Altri affini: un bando è affine a una domanda se il valutatore lo
  propone alla voce 6 **e** chi mantiene il progetto conferma che (a) il
  tipo di richiedente della domanda è tra quelli del bando e (b) il bando
  finanzia la cosa chiesta, secondo la sua scheda o il suo avviso. La
  conferma si scrive nella colonna `affini` con la data.
  (21/12/2026, sezione 0.7, decisione A) Sostituito: gli affini sono
  solo i gemelli di famiglia con lo stesso oggetto (i Pmi d'ufficio, i
  gemelli senza avviso se confermati); le altre proposte della voce 6
  si registrano come "bando vicino proposto".
- Un bando proposto alla voce 7 per una domanda senza bando: la domanda
  passa "da rivedere"; se chi mantiene il progetto conferma che il bando
  risponde, la domanda si scarta (non si riclassifica come "con bando").

### 9.2 Divisione (decisione 4)

- Gruppo: il bisogno (i due registri), unito ai bisogni dello stesso bando
  con un quasi doppione segnalato e confermato in lettura.
- Strati: la famiglia di oggetto (sezione 2.1; per Missione Comune quindi
  il bando, voce 1 della sezione 16, approvata); in ogni strato le due
  metà differiscono al più di un gruppo, e così nei totali. Le domande
  doppie stanno nel gruppo del loro bisogno, e così le due varianti
  dello strato (21/12/2026, sezione 0.6, voce 2). Senza bando: strati
  lontana e vicina, e per le vicine il bando vicino.
- Seme scritto nel codice dello script; si prende la prima proposta, su
  al più 5.000, che rispetta tutte le regole; se non ce n'è nessuna lo
  script si ferma e dice quale regola non si soddisfa, come la divisione
  dei fatti (`piano-insieme-prova.md`, "Divisione in taratura e
  controllo"). Non si leggono e non si toccano i file della divisione dei
  fatti.

### 9.3 Congelamento, in sette passi

1. controlli del codice;
2. valutatore;
3. lettura di chi mantiene il progetto;
4. decisioni per domanda e riscritture;
5. affini fissati;
6. divisione;
7. impronta sha256 del foglio, della divisione, delle fonti e dei testi,
   scritta in `insieme_n.sha256`.

**Solo dopo il passo 7** qualunque misura. Ogni misura controlla
l'impronta prima di leggere.

### 9.4 Se l'archivio cambia

Quando entrano bandi o avvisi nuovi (per esempio il lotto 1c, o le fonti
del passo 29):
- le domande non si toccano;
- le domande senza bando e gli affini si ricontrollano contro i bandi
  nuovi: con il codice (parole e tipi di richiedente sulle schede nuove) e,
  dove il codice segnala, con il valutatore e la lettura;
- una domanda senza bando a cui ora un bando risponde si segna "superata
  dal <data>" e non conta più; un affine nuovo si aggiunge con la data;
- si calcola un'impronta nuova, e le misure dicono quale impronta usano;
- i bandi nuovi con avviso non hanno domande: si aggiungono solo con un
  giro di scrittura nuovo, come insieme a parte, con la sua divisione.

## 10. Regole di misura, scritte prima

Valgono per ogni misura che userà l'insieme N.

- **Unità**: la domanda principale (le doppie solo nella misura a parte
  della sezione 4.6). Ogni misura si riporta anche **per famiglia di
  oggetto** (media delle quote per famiglia di oggetto, sezione 2.1), per
  registro, per strato (`strato_titolo` sì e no, **a parte**), per
  provenienza della domanda, per tipo di scenario, per aperti e scaduti.
- **Stato dei bandi**: quello della data dello stato scritta nel foglio,
  non quello del giorno della misura; `ammesso` si calcola a quella data.
- **Trovato**: il bando atteso o un affine fissato. Il gemello Missione
  Comune non conta. (21/12/2026, sezione 0.7, decisione A) Un "bando
  vicino proposto" dal valutatore alla voce 6 è neutro, né successo né
  errore, e si riporta a parte.
- **Vicine con motivo "soggetto"** (decisione 10): per "trovare", il
  bando vicino trovato è un **successo**; per "mostrare", il bando vicino
  mostrato è un **errore**.
- **Vicine con motivo "spesa" o "territorio"** (proposta di questo piano,
  approvata il 18/12/2026, D5): per "trovare" il bando vicino è
  **neutro**; per "mostrare" è un **errore**.
- **Lontane**: per "mostrare" ogni bando mostrato è un errore; per
  "trovare" si riportano le proposte come descrizione.
- **Metà** (decisione 6): ogni pezzo della ricerca si regola e si misura
  sulla **taratura**; la **metà di controllo si usa una volta sola, alla
  fine**, sulla configurazione scelta. Una regola cambiata dopo aver visto
  la metà di controllo la brucia, come per H.
- **Strato "dentro il bando"** (21/12/2026, sezione 0.5, voce 2, scritta
  prima di vedere qualunque domanda): le sue domande non contano per
  "trovare il bando"; si misurano con il bando atteso già scelto, sul
  passo: il frammento che contiene il passo citato sale tra quelli dati
  al modello.
- **Passo a cavallo di due frammenti** (21/12/2026, sezione 0.6, voce
  4, scritta prima di ogni misura): nello strato "dentro il bando" conta
  se sale almeno uno dei frammenti che contengono una parte del passo.
- **Strato con le parole del titolo** (21/12/2026, sezione 0.6, voce 2,
  scritta prima di ogni misura): la differenza tra la variante "con" e
  la variante "senza parola del titolo" si legge **solo dentro le
  coppie**, sullo stesso bisogno (per esempio: in quante coppie la
  variante "con" trova il bando e la "senza" no, e il contrario), mai
  confrontando lo strato con il resto dell'insieme. Le varianti "con"
  non entrano nelle misure principali (scelta e). Le coppie sono 25:
  la voce s431 (851fa7#2) ne è fuori (sezione 0.6, decisione su c).
  (21/12/2026) Le coppie sono 24: è fuori anche s096 (8ebe74#2),
  scartata (sezione 0.6, decisione 1 dopo le chiamate 030-032).
- **Strato "dentro il bando" per variante** (21/12/2026, sezione 0.6,
  decisione g, scritta prima di ogni misura): lo strato "dentro il
  bando" si decide per ogni variante, con la voce 8 del valutatore e la
  lettura di chi mantiene il progetto. Le due varianti di una coppia
  possono stare in strati diversi: una domanda che da sola non si
  capisce può diventare una domanda per "trovare il bando" nella
  variante con la parola del titolo. Nel confronto a coppie lo si
  riporta per ogni coppia.
- **Senza bando, per modello** (21/12/2026, sezione 0.6, voce 3): ogni
  misura su "mostrare" per le senza bando si riporta anche per modello
  che le ha scritte.
- Le soglie di "abbastanza" (punto 2 della proposta del 18/12) non sono in
  questo piano: si scrivono prima della prima misura, in un piano a parte.

## 11. Soglie e decisioni, scritte prima

| che cosa | soglia | se passa | se non passa |
|---|---|---|---|
| risposte leggibili (sezione 8.1) | ogni file di risposta | si va avanti | la chiamata si ripete una volta; poi il bando resta senza domande e lo si dichiara |
| vicine con avviso (correzione 2) | almeno 10 su 15 in ogni risposta del prompt C | si va avanti | la chiamata si ripete una volta; poi si tiene la risposta e lo si dichiara |
| passo, dopo una riscrittura | esatto o quasi | scenario tenuto | bisogno scartato |
| domande piantate | almeno l'80% rilevate (NO o DUBBIO alla voce giusta), e almeno una per ogni tipo | il valutatore si usa come filtro (7.3) | una seconda valutazione, con un altro modello e lo stesso prompt, nel giro N4; se non passa neanche quella, chi mantiene il progetto legge tutte le domande con bando |
| accordo nel campione | almeno l'85% delle voci concordi | si accetta il valutatore | chi mantiene il progetto legge tutte le domande con bando |
| totale tenuto | almeno 140, con 25-30 senza bando | si congela | da 120 a 139: si congela e lo si dichiara; sotto 120: decide chi mantiene il progetto (il tetto non lascia un giro di scrittura in più) |
| copertura | ogni famiglia di oggetto con almeno 2 bisogni tenuti | si congela | la famiglia si segna "scarsa" e le misure la riportano a parte |
| strato | almeno 15 bisogni tenuti nello strato | si misura a parte | lo strato si riporta come descrizione, senza conclusioni |

(21/12/2026, sezione 0.5, voce 4) Il minimo di 140 della riga "totale
tenuto" vale per il totale, strato "dentro il bando" compreso. Il numero
di domande che restano per "trovare il bando" si dichiara al giro N3;
sotto 80 decide chi mantiene il progetto.

Senza decisione, solo descrizioni: distribuzione delle pagine citate,
quota delle parole dell'avviso nelle domande (sezione 6), conteggi.

## 12. Giri, tetto 4

| giro | chi, modalità | che cosa | costo |
|---|---|---|---|
| N1 | Claude Code, Auto; poi chi mantiene il progetto, a mano | chi mantiene il progetto sceglie i tre modelli (D4) e si fissa la data dello stato (D2); script fuori dal repository: testi con i segni di pagina, elenco delle schede con "con avviso", parole vietate, famiglie di oggetto, ruoli, strato e doppie, pacchetti numerati A e C con l'elenco di controllo (8.1); controllo che nessun modello scelto sia quello dell'app. Poi 22 chiamate di scenari e 2 di senza bando | una sessione; circa 520.000 token |
| N2 | Claude Code, Auto; poi a mano | lettura della cartella delle risposte; controlli sugli scenari e sulle senza bando; riscritture degli scenari; pacchetti B (doppie comprese). Poi 4 chiamate di domande e le riscritture | una sessione breve; circa 60.000 token |
| N3 | Claude Code, Auto; poi a mano | lettura delle risposte; controlli sulle domande e riscritture; foglio; piantate; pacchetti D. Poi circa 23 chiamate del valutatore | una sessione; circa 800.000 token |
| N4 | Claude Code e chi mantiene il progetto, Manual | rilevazione delle piantate, campione, vicine, disaccordi; decisioni; affini; divisione; impronta | 2-3 ore di lettura; nessuna chiamata, salvo la seconda valutazione della sezione 11 |

Nessuna misura della ricerca in questi giri. Nessuna scrittura su
Postgres; il Chroma solo in copia; nessuna modifica a `src/config.py`.
Gli script stanno fuori dal repository, come quelli di H, e non hanno
test; ogni query su SQLite che usano si esegue almeno una volta. Arrivati
al giro N4 ci si ferma e decide chi mantiene il progetto.

### 12.1 Giro N2 (21/12/2026)

Script fuori dal repository: `controlla_n2.py` (controlli),
`prepara_n2.py` (pacchetti), `leggi_risposte.py` esteso a B e R.
Rapporto in `..\dati-grezzi\prova\insieme-n\controlli_n2.txt`.

**Fermata 1, scenari (80; M1 40, M2 40)**, alla lettera del piano prima
della sezione 0.4: passo esatto 69, quasi 3, assente 8; pagina
sbagliata 3, tutte di M1. Sette degli otto passi assenti avevano parole
spezzate dall'estrazione ricucite dal modello; l'ottavo (M2, bando
3b9deb, scenario 2) cambia un numero di legge. Riscritture alla
lettera: 9.

**Dopo la sezione 0.4**: passo esatto 77 (M1 38, M2 39), quasi 2 (M1),
assente 1 (M2); pagine corrette dal codice 3 (M1: 9d883c#2 A17→A16,
9d883c#3 A27→A26, gol#2 A35→A34); **riscritture 1** (M2, 3b9deb#2,
chiamata 029). Frammenti del passo, sulla copia del Chroma: 76 passi in
un frammento, 4 in due o tre frammenti che si sovrappongono, nessuno a
cavallo. Annotati e senza riscrittura (voce 3): 1 parola vietata nel
bisogno, 1 sigla (AFAM), 3 bisogni di 32-33 parole (M1), 7 passi di
302-322 caratteri (M1 2, M2 5). Tipo di richiedente nel vocabolario
80/80, ammesso secondo la scheda 70/80 (M1 37, M2 33; voce 8).
Nessun luogo nei bisogni. Pagine citate per quarto del testo: 33, 31,
8, 8.

**Fermata 1, domande senza bando (60; 30 per modello)**: 15 lontane e
15 vicine ciascuno; vicine con un bando vicino con avviso 12/15 per
entrambi; nessun bando vicino ripetuto nella stessa risposta, 7 usati
da entrambi; lunghezza M1 19-29 parole (media 23,2), M2 11-16 (media
13,1); nessun doppione, nessun quasi doppione (coppia più simile 0,31);
un luogo (M2, numero 30: fuori dalla scelta, voce 7).

**Fermata 2, pacchetti**: chiamate 025-029. Quattro B, due per modello,
con 107 voci (80 principali e 27 doppie, `id_scenario` opachi, chiave
in `chiave_b.csv`): 025 M1 28 voci, 026 M1 27, 027 M2 26, 028 M2 26;
per ogni modello la più lunga per prima. Una R (029, M2). Nessun
pacchetto B contiene un passo, una pagina, un "perché risponde" o un
segno di pagina; i tratti di 60 caratteri in comune con i testi degli
avvisi stanno solo nei titoli dati allo strato (025).

(21/12/2026, sezione 0.5, voce 1) **Pacchetti B rigenerati** con il
prompt B corretto, prima di ogni chiamata: stesse voci, stessi
`id_scenario`, stessa divisione nelle quattro chiamate; cambiano solo il
paragrafo nuovo e le impronte. Impronte nuove (sha256 del pacchetto /
del file di invio, primi 16 caratteri; intere in `chiamate_02.csv`):
025 `5f63d8f3c17b570a` / `84c64339b059ac08`; 026 `e5a025826b104e82` /
`cbc1e893ae47aa26`; 027 `ff0890c6a9c05f2f` / `a95d33210a6abf62`; 028
`516c7052c640bace` / `8c3eef01cb6cd77a`. Il pacchetto R (029) è
invariato: `0071bd27ee15f659` / `3f0f3d21526c33e5`. Impronta del prompt
B nel foglio "fonti": `1fb368ecc2db713c…`, la vecchia
(`0ed0d3dfc46d4108…`) in una riga a parte.

### 12.2 Giro N3 (21/12/2026)

Script fuori dal repository: `controlla_n3.py` (controlli),
`prepara_n3.py` (pacchetti), `leggi_risposte.py` esteso a RD e T.
Rapporto in `..\dati-grezzi\prova\insieme-n\controlli_n3.txt`.

**Lettura delle risposte del giro N2**: 5 attese, 5 leggibili, nessuna
mancante, nessun nome non atteso; impronte di pacchetti e file di invio
invariate. Nessun testo delle risposte somiglia a un'istruzione per chi
le legge (il controllo segnala solo "sistemare").

**Riscrittura 029** (M2, 3b9deb#2): passo esatto, una occorrenza,
pagina A5 giusta; 439 caratteri (annotato, sezione 0.4, voce 3); il
passo sta **a cavallo** di due frammenti (sezione 0.6, voce 4). Segue,
per la sezione 11: scenario tenuto.

**Fermata 1, domande del prompt B** (107 voci, 214 domande: 160
principali e 54 doppie; M1 110, M2 104):
- parole vietate fuori dallo strato: M1 0 su 84, M2 5 su 78;
- strato: nessuna delle 52 domande usa una parola del titolo (sezione
  0.6, voce 2);
- numeri e codici: nessuna cifra, articolo, decreto o mese; una sigla
  presa dall'avviso (AFAM, M2, parlato e tecnico della stessa voce, già
  nel bisogno); sigle comuni non contate: IVA 8, PEC 2;
- lunghezza: parlato M1 15-28 parole (mediana 21), M2 12-22 (17,5);
  tecnico M1 16-31 (23), M2 15-26 (20); nessuna fuori dai limiti;
- luoghi 0; coppie non valide 0; doppioni esatti 0, anche con le 60
  senza bando; un quasi doppione tra bisogni diversi dello stesso bando
  (9d883c#1 e #4, tecnico, M2, 0,62);
- descrizione: quota delle radici della domanda presenti nell'avviso
  atteso e in al più 3 famiglie di oggetto, M1 0,064 (principali 0,050,
  doppie 0,101), M2 0,086 (principali 0,096, doppie 0,052); attacchi
  diversi su 52-55 domande per modello e registro: da 42 a 47;
- lunghezza contro le senza bando (AUC, probabilità che una con bando
  sia più lunga): M1 parlato 0,21, tecnico 0,46; M2 parlato 0,98,
  tecnico 1,00; insieme 0,55 e 0,64 (sezione 0.6, voce 3; sezione 13).

**Riscritture alla lettera della sezione 7.3: 6 voci, tutte di M2**:
s707 (doppia, fondo-strade#1, parlato: "strade", vietata "stradali");
s535 (e81761#1, tecnico: "musica", vietata "musicale"); s780 (9d883c#4,
tecnico) e s012 (9d883c#1, tecnico): "sostengono", vietata
"sostenibile", falso positivo di `_simili` (sezione 0.6, voce 1); s392
(851fa7#1, parlato: "studi"); s431 (851fa7#2, parlato e tecnico: sigla
AFAM).

**Fermata 2, pacchetti** (impronte intere in `chiamate_03.csv`; qui i
primi 16 caratteri, pacchetto / file di invio):
- 030, T, M1, 13 voci: `02ed278ff309fb5f` / `c9557b6492080f18`;
- 031, T, M2, 12 voci (s431 fuori dalle coppie, decisione su c):
  `da38d7d329b25626` / `22793aef1ff65552`;
- 032, RD, M2, 6 voci e 7 versioni da riscrivere: `8c49c8c9ea4f17af` /
  `ad803bebb1f3c084`.
Per ogni modello il pacchetto più lungo per primo (030 per M1, 031 per
M2). Chiave in `chiave_n3.csv`; copia del foglio prima del giro in
`insieme_n.prima-del-giro-n3.xlsx`. Nessun pacchetto contiene un passo,
una pagina, un "perché risponde" o un segno di pagina; i pacchetti T non
contengono un elenco di parole vietate, lo strato, la doppia o il
modello. I tratti di 60 caratteri in comune con i testi degli avvisi
stanno solo nel titolo del bando 3b9deb dato al prompt T (030).
(21/12/2026, sezione 0.6, decisioni su a, c e f, prima di qualunque
chiamata) 030 e 031 rigenerati con il prompt T corretto e le sigle del
titolo tra le parole da usare; impronte di prima `e46ec4142bb0e16d` /
`deb8a76af6bf5deb` (030) e `7c031917d39f236a` / `064937a9e03df5ba`
(031), non usati. Il 032 è rimasto identico.

**Risposte 030-032** (`controlla_n3b.py`, rapporto in
`controlli_n3b.txt`): 3 attese, 3 leggibili; impronte invariate; nessun
testo che somigli a un'istruzione.
- Riscritture (032, M2): 7 versioni su 7 passano (nessuna parola
  vietata, numero, sigla o luogo; lunghezze e coppie in regola). Due
  difetti di registro lasciati alla voce 4 (sezione 0.6, decisione 2).
- Varianti (030 M1, 031 M2): 50 domande su 50 usano una parola del
  titolo; la parola più specifica usata compare in 1 titolo su 113 in
  35 domande, in 2 in 13, in 3 in 2; sigle del titolo usate: PMI 4, GOL
  2. Lunghezza media del parlato da 19,6 a 22,8 parole, del tecnico da
  21,5 a 25,0; somiglianza con la versione di prima (Jaccard) 0,77 in
  media. Non passano 2 domande, la coppia di s096 (M1, 8ebe74#2): "35"
  di "under 35" del titolo. Scartata senza riscrittura (sezione 0.6,
  decisione 1): le coppie sono 24.

**Fermata 3** (`prepara_n3d.py`; copia del foglio prima della fermata in
`insieme_n.prima-della-fermata-3.xlsx`):
- foglio: aggiunti "domande" (324 righe: 264 con bando, di cui 2
  varianti scartate, e 60 senza bando), "controlli" (giri N2 e N3),
  "valutatore" e "lettura" (vuoti), "piantate"; in "chiamate" le righe
  033-055; in "fonti" le impronte dei file nuovi. L'impronta del prompt
  D (`6c39ddd8cef213d2…`) è quella del giro N1;
- piantate: 30 su 340 voci, 6 per tipo (sezione 0.6, scelte h-m);
- pacchetti D: 23, da 033 (contributi-per-uso…-9d883c, 221.065
  caratteri, la prova) a 055 (fondo-strade, 53.234); in tutto 3.016.000
  caratteri e 340 voci. Stima di `valuta_n3.py --stima`, con 3
  caratteri per token e 80 token per risposta chiesta: circa 1.005.000
  token in ingresso e 186.000 in uscita, senza il ragionamento del
  modello;
- (21/12/2026, dopo la conferma) rigenerati con la P2 M1#23 al posto di
  M1#21: impronte nuove (pacchetto / file di invio, primi 16 caratteri;
  intere in `chiamate_03d.csv`) 037 `a4eaac10ef84cf84` /
  `f065239db7e2dbe2`, 043 `9773612b8d01570b` / `b19394f20a557d83`, 054
  `0b8d7f6e39a97552` / `5f0fa05e994d549d`; in tutto 3.015.995 caratteri.
  Stima con prezzi 2 e 10 per milione di token: 1.005.331 token in
  ingresso, 185.600 in uscita, costo 3,87, senza il ragionamento del
  modello;
- (21/12/2026, fatto) **Prova del valutatore e involucro delle
  risposte.** Chi mantiene il progetto ha fatto la prova (033 salvata,
  modello restituito dal servizio `claude-opus-5-5`, 97.453 token in
  ingresso e 10.763 in uscita). `leggi_risposte.py --giro 03d` ha
  rifiutato la risposta: "c'è un blocco ``` attorno al JSON". Nelle chat
  a mano quell'involucro lo toglieva chi mantiene il progetto copiando;
  il programma lo salvava. Da qui `valuta_n3.py` toglie l'involucro **in
  modo meccanico, come si faceva a mano nelle chat**: solo una riga
  iniziale di tre apici, con o senza "json", e una riga finale di tre
  apici, più gli spazi attorno; nessun'altra correzione del contenuto.
  **Il testo originale resta conservato** in `risposte_grezze\`, con lo
  stesso nome. Se dopo non è un array JSON valido (per esempio con un
  testo prima del JSON), la risposta non si salva come buona (va in
  `scartate\`) e il programma si ferma, come per una risposta troncata.
  L'opzione `--ripulisci` sposta le risposte già salvate in
  `risposte_grezze\` e le riscrive ripulite, senza chiamare il modello
  e senza toccare il registro: la spesa registrata della prova resta, e
  la chiamata 033 non si rifà. `leggi_risposte.py` non cambia: resta
  severo sull'involucro. Provato solo con il modello finto (involucro,
  testo prima del JSON, ripulitura, ripresa); sulla cartella vera Claude
  Code non ha lanciato niente;
- (21/12/2026, fatto) **Giro del valutatore**, lanciato da chi mantiene
  il progetto: 23 risposte salvate, tutte con modello restituito
  `claude-opus-5-5` e fine regolare (`end_turn`). Token veri dal
  registro: 1.312.395 in ingresso e 250.983 in uscita; spesa calcolata
  10,27 con i prezzi dati al programma (4 e 20 per milione di token),
  contro una stima di 8,87 con gli stessi prezzi: la stima con 3
  caratteri per token era bassa (il rapporto vero è circa 2,3).
  `leggi_risposte.py --giro 03d`: 20 leggibili; 3 non si leggono:
  040 (mancano le 7 risposte di una voce), 046 (mancano le 8 risposte
  di una voce), 047 (chiave "bandi" assente in 99 risposte su 115, mai
  nelle voci 6 e 7). Con la regola della decisione 1 dopo il giro del
  valutatore (sezione 0.6) la 047 si legge per intero, 115 risposte su
  115, senza segnalazioni; le altre 20 danno lo stesso esito di prima, e
  la lettura dei giri 01, 02 e 03 è invariata. 040 e 046 si rifanno una
  volta (decisione 2). `--rifai` e le voci "non giudicate" provati solo
  con il modello finto;
- `valuta_n3.py` provato solo con il modello finto, in una cartella di
  prova: prova, risposta troncata (non salvata, arresto), errore con un
  ritentativo, due errori (arresto), rifiuto (arresto), ripresa, tetto
  di spesa (arresto prima della chiamata), rifiuto di scrivere le
  risposte finte nella cartella vera; le 23 risposte finte si leggono
  con `leggi_risposte.py --giro 03d`.

## 13. Limiti dichiarati

- **Contatto con la metà di controllo dei fatti del 19d non verificato**
  (decisione 5). Le domande nuove sono scritte sugli stessi avvisi dei
  fatti: alcune possono quasi coincidere con domande di quella metà. Se
  una regola si regola sulla taratura di N, può avvantaggiarsi su quella
  metà. Chi la userà lo deve dire accanto al numero.
- Domande scritte da modelli: lo stile è più uniforme di quello delle
  domande vere, anche nel registro parlato.
- Le domande sono scritte a partire da un passo dell'avviso: l'insieme
  misura bisogni a cui l'avviso risponde in un punto preciso, non bisogni
  vaghi.
- Le famiglie di oggetto sono 21: ogni conclusione per famiglia ha poco
  peso.
- I bandi senza avviso (91 su 113) hanno domande solo come bandi vicini o
  come affini.
- (18/12/2026, giro N1) **Il valutatore V è della stessa famiglia del
  modello dell'app** (sezione 0.2, voce 9): i suoi giudizi possono
  somigliare a quelli di un futuro passo di valutazione dentro l'app.
  Per questo le voci 6, 7 e 10 valgono solo dopo la conferma di chi
  mantiene il progetto, che legge tutte le vicine e tutte le proposte di
  affini.
- (21/12/2026, giro N2; sezione 0.4, voce 10) **Versione dei modelli
  non nota**: le interfacce non mostravano la versione esatta di M1 e
  M2 (sezione 0.3, voce 4). Le chiamate non si possono ripetere con lo
  stesso modello in modo verificabile. (21/12/2026, sezione 0.6,
  decisione 3) Per il valutatore V la versione si registra
  (`registro_valutatore.csv`); il limite resta per gli scrittori.
- (21/12/2026, sezione 0.6, decisione 3) **Scrittori e valutatore in
  condizioni diverse**: M1 e M2 hanno risposto nelle chat, con le
  impostazioni delle interfacce; V risponde dal servizio, con il solo
  testo del pacchetto. I giudizi di V non dipendono da una memoria o da
  note, quelli degli scrittori non si possono escludere del tutto.
- (21/12/2026, sezione 0.6, scelte h-k) **Piantate costruite dal
  materiale dell'insieme**: P2 e P5 vengono da domande scritte dai
  modelli e scelte con una regola; le P3 e le P4 sostituiscono una voce
  vera. La rilevazione delle piantate misura il valutatore su difetti
  di questa forma, non su ogni difetto possibile; la P2 senza domanda 5
  è riconoscibile come voce diversa dalle altre.
- (21/12/2026, giro N2; sezione 0.4, voce 10) **Passi dalla prima metà
  degli avvisi**: 64 passi su 80 (l'80%) cadono nella prima metà delle
  pagine tenute del loro testo (M1 36 su 40, M2 28 su 40). L'insieme
  misura soprattutto bisogni a cui rispondono le prime parti degli
  avvisi (oggetto, destinatari, spese), meno quelli sulle parti finali
  (obblighi, rendicontazione, controlli).
- (21/12/2026, giro N3; sezione 0.6, voce 5) **Parlato ordinato e non
  breve**: nelle domande del prompt B il registro parlato va da 12 a 28
  parole e ha una forma ordinata; non ci sono domande brevi come quelle
  di una chat vera. Il confronto con le domande vere resta descrittivo
  (sezione 4.5).
- (21/12/2026, giro N3) **Lunghezza e provenienza delle senza bando**:
  le senza bando di M2 (11-16 parole) sono più corte di quasi tutte le
  sue domande con bando; quelle di M1 (19-29) più lunghe delle sue. Per
  questo le misure su "mostrare" si riportano anche per modello
  (sezione 10).

## 14. Rischi

- **Le domande copiano le parole dell'avviso**: la scrittura in due tempi
  lo riduce; la descrizione della sezione 6 lo misura.
- **Il bando molto grande** (9d883c, 157 frammenti di avviso contro una
  mediana di 64,5): le quote fisse di bisogni per bando e le misure per
  famiglia gli tolgono peso; le sue domande servono anche a vedere se
  "mangia" le altre.
- **Vicine giudicate male**: le legge tutte chi mantiene il progetto.
- **Valutatore indulgente**: domande piantate e campione, con le soglie
  della sezione 11.
- **Passi tutti dalle prime pagine**: la regola degli articoli diversi
  nel prompt A e la distribuzione delle pagine.
- **Il bilanciamento dei ruoli** è sui caratteri, non sulla difficoltà:
  si riportano le misure per provenienza.

## 15. Decisioni aperte

(18/12/2026) **Tutte prese** da chi mantiene il progetto (sezione 0.1):
D1 (a), 4 bisogni sui 18 avvisi non piccoli e 2 sui piccoli; D2 la data
del giro N1; D3 confronto descrittivo, bando atteso scritto da chi
mantiene il progetto, scelta dopo il congelamento con un via a parte per
il registro, non blocca nessun giro; D4 scelti al giro N1, scritti nel
foglio "chiamate"; D5 approvata. Il testo qui sotto è quello della
PROPOSTA.

- **D1, quanti bisogni.** Con 3 bisogni per bando (2 per i piccoli) il
  conto dà 125-142 dopo le perdite: 140 non è sicuro. (a) 4 bisogni sui 18
  avvisi non piccoli: 153-174, stesse chiamate, uscite più lunghe
  (raccomandata). (b) 3 bisogni e il minimo dichiarato a 120.
- **D2, la data dello stato**: proposta, la data del giro N1.
- **D3, domande vere**: quali entrano nel file separato (il registro
  richiede un via per essere letto), chi scrive il loro bando atteso, e se
  servono solo come confronto descrittivo o anche come misura.
- **D4, quali modelli**: i tre li sceglie chi mantiene il progetto; il
  piano chiede solo che siano tre diversi e che nessuno sia quello
  dell'app.
- **D5, regola delle vicine "spesa" e "territorio"** (sezione 10).

## 16. Soluzione migliore, a parte

(18/12/2026) **Approvate tutte e tre** da chi mantiene il progetto
(sezione 0.1). Voce 1 nella sezione 9.2; voce 2 nelle sezioni 2.1, 8, 10
e 11 per questo insieme (per le misure della ricerca in generale resta in
`docs/coda.md`); voce 3 nella sezione 4.6, senza chiamate in più: le
domande doppie entrano nelle 4 chiamate del prompt B. Il testo qui sotto
è quello della PROPOSTA.

1. **Strato per bando per Missione Comune.** Cultura e Sport sono una
   famiglia per il titolo ma con oggetti diversi (decisione 3). Con lo
   strato per famiglia (decisione 4), i 6 bisogni della famiglia si
   dividono 3 e 3, ma può capitare che tutti quelli di Cultura stiano in
   una metà. Strato per bando solo per questi due: stessa regola, una
   riga in più.
2. **Le famiglie dai titoli mettono insieme oggetti diversi** anche nelle
   misure: la 6b contava per famiglia, e Cultura e Sport erano lo stesso
   posto. Una colonna "stesso oggetto" per le famiglie (oggi due coppie)
   servirebbe anche alle misure della ricerca, non solo a questo insieme.
3. **Scenari scambiati.** Con gli stessi scenari, far scrivere a entrambi
   i modelli le domande su un terzo dei bisogni (circa 20-27 bisogni in
   più come coppie doppie) misurerebbe quanto il risultato dipende da chi
   scrive la domanda, a parità di bisogno. Costa 2-4 chiamate brevi. Le
   coppie doppie starebbero nello stesso gruppo della divisione.

## 17. Soluzione migliore, dopo l'approvazione (18/12/2026)

(18/12/2026) **Approvate entrambe** da chi mantiene il progetto, all'avvio
del giro N1. Voce 1 entrata nelle sezioni 5.3 (prompt C: "da 6 a 40
parole", era "da 10 a 40") e 6 (controllo della lunghezza: senza bando da
6 a 40, era da 10 a 40). Voce 2 entrata nella sezione 4.4 (P4: "codice",
era "chi mantiene il progetto"): il codice unisce il parlato di un
bisogno e il tecnico di un altro bisogno dello stesso bando, al giro N3.
Il testo qui sotto è quello della proposta.

Proposte di Claude Code, **non approvate**: non entrano nel piano senza
un via (`docs/coda.md`, "Insieme di domande nuovo, piano (18/12/2026)",
voci 4 e 5).

1. **Lunghezza delle domande senza bando come quella del parlato.** Il
   prompt C chiede da 10 a 40 parole, il parlato del prompt B da 6 a 40
   (correzione 1). Le senza bando sono tutte nel parlato: con un minimo
   diverso la lunghezza diventa un segno che distingue le domande senza
   bando da quelle con bando, e una regola di ricerca potrebbe
   avvantaggiarsene. Proposta: da 6 a 40 anche nel prompt C e nel
   controllo della lunghezza.
2. **Piantate di tipo P4 costruite dal codice.** Invece di scriverle a
   mano, il codice accoppia il parlato di un bisogno con il tecnico di un
   altro bisogno dello stesso bando: due versioni che chiedono cose
   diverse, con lo stesso stile delle domande vere dell'insieme. Toglie a
   chi mantiene il progetto circa 5 domande da scrivere e rende le P4
   meno riconoscibili.
