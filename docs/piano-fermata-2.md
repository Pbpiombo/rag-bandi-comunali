# Piano della fermata 2 del 19e: filtro per bando

Scritto il 28/11/2026, come piano: nessun codice dell'app, nessuna
chiamata al modello di linguaggio, nessuna rete, nessun Postgres. Fermata 2
del rilascio 2 di `docs/piano-19e.md` ("Decisioni del 25/11/2026",
correzione a, punto 4; tappa 2; sezione 5, punto 2).

Fonti lette: `docs/piano-19e.md` (tappa 2, "Decisioni del 25/11/2026",
sezione 5 punto 2), `docs/piano-fermata-1.md`, `docs/coda.md` ("Fermata 1
del 19e", "Ricerca per nome e parole comuni"), `CLAUDE.md`, e il codice di
`src/motore.py`, `src/chains/rag.py`, `src/recupero_documenti.py`,
`src/database/interrogazioni_bandi.py` (più `src/database/repertorio.py`,
`src/database/modelli.py`, `src/chains/router.py` per il percorso
dell'esito).

**Decisioni già prese** (25/11/2026 e consegna del 28/11/2026): filtro solo
con un bando trovato per nome; mai su un candidato non scelto dall'utente;
due o tre bandi trovati, nessun filtro fino alla tappa 7; nessun bando, o
bando senza frammenti, ricerca in tutto come oggi. **Un filtro sul bando
sbagliato toglie tutti i frammenti giusti: è l'errore grave di questa
fermata.**

Le misure delle sezioni 3 e 4 sono state fatte oggi, senza modello, con
`..\dati-grezzi\prova\19e\fermata-2\prova_zero_filtro.py` (SQLite in sola
lettura, frammenti per bando da `..\dati-grezzi\prova\19d\v0\frammenti.json`,
uguale al Chroma vero; Chroma non aperto). Uscite accanto:
`prova_zero_filtro_uscita.txt` e `prova_zero_filtro.json`.

## 1. Dove passa l'id del bando

Oggi l'esito di `dettaglio_bando` non porta l'id: `prepara` riceve dagli
`esiti` coppie (nome, `Risultato`), e `Risultato` ha testo, fonti,
`trovato`, voci e bandi da approfondire. Il passo che ha trovato il bando
non esce da `dettaglio_bando`.

Percorso proposto, dall'esito al motore:

1. **`src/database/interrogazioni_bandi.py`**: `trova_bandi` diventa un
   involucro di una funzione nuova, `trova_bandi_con_passo`, che restituisce
   anche il passo ("id", "titolo_intero", "titolo_parole"); `trova_bandi`
   dà gli stessi bandi di oggi, quindi i suoi chiamanti non cambiano.
   `dettaglio_bando` mette l'id in un campo nuovo del `Risultato` solo
   quando vale la condizione della sezione 3 (regola stretta). Il testo,
   `trovato`, le fonti e le voci restano identici a oggi: il modello non
   vede niente di nuovo.
2. **`src/database/modelli.py`**: `Risultato` ha un campo in più,
   `bando_per_nome: str | None = None`. `formatta_dati` usa solo il testo,
   quindi il campo non arriva al modello; `esegui_su` lo passa com'è.
3. **`src/chains/rag.py`**:
   - una funzione nuova `bando_del_filtro(esiti, con_frammenti)`: tra gli
     esiti di `dettaglio_bando`, l'id da filtrare se tutte le chiamate
     insieme danno un solo bando trovato, con `bando_per_nome` e con
     frammenti; altrimenti `None`. Pura, provata senza database;
   - una funzione nuova `recupera_nel_bando(recupero, riordino, contesti,
     domanda, id_bando, titolo, k)`, accanto a `recupera_riordinati`, che
     riproduce la condizione B della misura: domanda normalizzata, domanda
     ripulita con le parole del titolo del bando (`ripulisci_domanda` e
     `parole_titolo` di `src/recupero_documenti.py`, le stesse della
     misura), `cerca_nel_bando` del motore con `CANDIDATI_RIORDINO`
     candidati, riordino sulla domanda ripulita, primi k. Il titolo viene
     da SQLite (sezione 6, punto 4);
   - in `prepara`: dopo gli esiti, se `FILTRO_PER_BANDO` e `riordino` ci
     sono e `bando_del_filtro` dà un id, `recupera_nel_bando`; altrimenti
     il percorso di oggi (`recupera_riordinati` o `recupera`).
     `con_vicini` resta dopo, com'è. Nell'esito le origini restano quelle
     di `cerca_nel_bando` con davanti "bando: " (come fa `_segna` con
     "documento"), e l'esito ha una voce nuova `filtro_bando` (id o
     `None`), per i registri e le misure.
4. **`src/motore.py`**: `Motore.bandi_con_frammenti`, l'insieme degli
   `id_bando` dei suoi frammenti (decisione 2 della sezione 9: solo quelli
   degli avvisi). `cerca_nel_bando` non cambia: è quella misurata.
5. **`src/config.py`**: `FILTRO_PER_BANDO = False`.

`recupera`, `recupera_riordinati`, `avvolgi` e lo script di misura non
cambiano.

**Con `ORDINE_C_LR` spento** il filtro non ha effetto: `cerca_nel_bando`
esiste solo nel motore, e il numero da raggiungere (77 su 98) è c-LR in B.
Un filtro sul recupero di oggi (`RecuperoIbrido` o `RecuperoPostgres`)
sarebbe un percorso non misurato. Quindi `FILTRO_PER_BANDO` acceso conta
solo con `ORDINE_C_LR` acceso e un motore; altrimenti l'app lo scrive nel
registro all'avvio, come l'avviso di `ORDINE_C_LR` con Postgres. Sulla
demo (Postgres) non ha effetto fino alla fermata 5.

## 2. Cosa vuol dire oggi "trovato per nome"

`dettaglio_bando` dà `trovato=True` in più casi di quelli che la parola
"per nome" fa pensare:

| passo | cosa confronta | `trovato=True` quando | affidabilità per un filtro |
|---|---|---|---|
| identificativo esatto | `bandi.id` | sempre, un bando | massima: il router ha copiato l'id |
| testo intero nel titolo | il testo cercato come parole intere nel titolo | da 1 a 3 bandi | alta, con un limite: una sola parola comune ("dati", "strada") basta, se compare in un solo titolo |
| parole simili nel titolo | ogni parola cercata con una simile nel titolo (stesse 5 lettere iniziali, lunghezze entro 2) | da 1 a 3 bandi | buona; è il passo dei limiti noti sulle lettere ("prestito" e "prestatori") |
| testo dei beneficiari e degli interventi (`trova_nel_testo`) | le parole cercate fuori dal titolo | da 1 a 3 bandi | bassa: non è un nome. È qui che "caldaia" trova "calda" e "mutuo" trova il bando parcheggi |
| corrispondenza parziale | il solo titolo a cui manca una parola cercata | un bando | media: la parola mancante può essere proprio quella che distingue due bandi |
| ripiego sul testo unito, titoli simili, nessuno | — | mai (`trovato=False`) | — |

Due cose in più, dal codice:
- con più di 3 bandi `trovato=False` (l'elenco breve), con 2 o 3
  `trovato=True` (dettaglio di ciascuno): il "trovato" da solo non dice
  quanti;
- se i bandi trovati sono tutti scaduti, la tappa 6a aggiunge in fondo i
  candidati non scaduti, e `trovato` resta quello di prima.

I limiti noti diventano filtri sbagliati? Oggi no, misurato (sezione 3):
"rifugio" trova le "Case rifugio" nel testo dei beneficiari, un bando senza
frammenti; "prestito" trova due bandi ("prestatori"); "caldaia" trova
l'avviso del 2021, senza frammenti; "sportivo" trova quattro titoli e
"sportello" è solo tra i titoli simili. Ma per la ragione sbagliata: i
bandi colpiti non hanno frammenti. Con più avvisi caricati lo stesso
confronto darebbe filtri sbagliati.

## 3. Misura b: quante volte scatterebbe il filtro

**Due regole, scritte prima di guardare gli esiti** (sono nella docstring
dello script, scritta prima della prima esecuzione):

- **regola larga**, quella delle decisioni prese alla lettera:
  `trovato=True` con un solo bando, e il bando ha frammenti;
- **regola stretta**, la proposta: in più il bando viene da uno dei tre
  passi del titolo (identificativo, testo intero, parole simili), non dal
  testo dei beneficiari e degli interventi né dalla corrispondenza
  parziale; è di natura "bando"; e non c'è il blocco dei candidati non
  scaduti della tappa 6a.

Più chiamate di `dettaglio_bando` nella stessa decisione: filtro solo se
tutte insieme danno un solo bando.

Bandi con frammenti oggi: 13 (i 12 degli avvisi più `mercati-rionali-2026`,
che ha `id_bando` ma non `sha256`).

| insieme | passi | un solo bando con `trovato=True` | filtro, regola larga | filtro, regola stretta | sbagliati |
|---|---|---|---|---|---|
| 116 titoli come testo cercato | 116 testo intero nel titolo | 116 | 13 | 13 | 0: i 13 sono il bando del titolo |
| 36 parole comuni | 23 nessuno, 8 testo, 3 testo intero, 2 parole simili | 9 | 4 | 2 | 1 con la larga ("mutuo"), 0 con la stretta |
| 12 parametri salvati | 7 testo intero, 4 parole simili, 1 nessuno | 7 | 7 | 7 | 0 |
| 40 parole della strada C | 26 nessuno, 9 testo, 3 testo intero, 2 parole simili | 10 | 4 | 2 | come le 36 |

Casi in cui il filtro scatta fuori dai titoli:
- "strada" e "strade" → Fondo investimenti stradali nei piccoli Comuni
  (parole simili): stretta e larga. Pertinente; dubbio solo se la domanda
  parla d'altro e il router passa la parola come nome.
- "apicoltura" → bando per le aziende apistiche, dal testo degli
  interventi: solo larga. Bando pertinente, ma non trovato per nome.
- "mutuo" → Bando parcheggi 2026, dal testo dei beneficiari: solo larga.
  **Sbagliato**: chi scrive "mutuo" non chiede del bando parcheggi. È il
  caso che fa preferire la regola stretta.
- Tra i 12 parametri salvati: "parcheggi" (3 volte) e "fondo strade" (4
  volte), sul bando giusto con tutte e due le regole.

I 13 titoli dei bandi con frammenti filtrano tutti sul proprio bando con la
regola stretta: nessuno resta fuori.

Osservazione fatta dopo aver visto gli esiti, quindi non una regola: una
sola parola comune come parametro ("dati", "strada") passa dal testo
intero o dalle parole simili e filtra. Si guarda nella misura con il
modello (sezione 5): un filtro sbagliato lì non chiude la fermata.

## 4. Misura c: prova zero sulle decisioni del router salvate

Le "226 risposte" sono 182 dei lotti 1-3, 40 del 19e (V0 e V1) e 4 della
sospensione. Solo le 182 dei lotti hanno la decisione del router: V0 e V1
sono state registrate con il router fisso (nessuna interrogazione), la
sospensione non ha registrato la decisione. Le 20 domande vere del 25/11
sono in un documento con il nome dell'interrogazione ma non il parametro.

| insieme | con la decisione | con `dettaglio_bando` | filtrate, larga | filtrate, stretta | con frammenti |
|---|---|---|---|---|---|
| lotti 1-3 | 182 | 12 | 7 | 7 | 7 |
| 19e V0 e V1 | 0 (router fisso) | — | — | — | — |
| sospensione | 0 | — | — | — | — |
| 20 domande vere del 25/11 | parametro non salvato | 10 | non misurabile | non misurabile | — |

Le 7 filtrate, lette:
- "Il bando parcheggi chiede un progetto già approvato?" (C09, tre
  registrazioni) → Bando parcheggi 2026 (17 frammenti). Giusto.
- "Quanto si può chiedere con il fondo strade del Ministero?" (C10,
  quattro registrazioni) → Fondo investimenti stradali nei piccoli Comuni
  (5 frammenti). Giusto.
Le 5 non filtrate: "bando neve" (4 registrazioni, due bandi, nessuno con
frammenti) e C12 ("impianti sportivi mutuo agevolato", nessun bando).

**Casi dubbi**: nessuno tra i 7. Due cose da sapere:
- il fondo strade ha 5 frammenti: con il filtro il modello ne riceve al più
  5, non 10 (come nella condizione B della misura);
- delle 20 domande vere, 10 hanno scelto `dettaglio_bando`; dai bandi
  citati nelle risposte, in 7 il bando trovato ha frammenti (Cultura e
  Sport Missione Comune, Pmi 50 mila, Punti Digitale Facile due volte,
  educazione musicale, rievocazione 2027); "cloud" porta a un bando senza
  frammenti, il pulmino a nessun bando. Senza il parametro non si sa se il
  filtro sarebbe scattato: si misura con il router (sezione 5,
  decisione 6).

La prova zero su dati salvati è sottile: 7 casi, due domande. La prova vera
è la misura con il router.

## 5. Misura con il modello, solo router

**Script da scrivere** (fuori dal repository):
`..\dati-grezzi\prova\19e\fermata-2\router_filtro.py`.
- Ingressi: le 98 domande dei fogli e le 49 a mano della metà di controllo
  (lette con le funzioni dello script di misura, come nella fermata 1), con
  l'`id_bando` del fatto; in più, se si decide, le 20 domande vere del
  25/11 (decisione 6).
- Per domanda: una sola chiamata del router (`costruisci_router`), con il
  profilo dell'ente e lo stato dell'archivio come nell'app; poi
  `esegui_interrogazioni` su una copia di SQLite, con la data fissata
  (proposta 2026-11-25, decisione 6) e il codice della sezione 1 (regola
  stretta e regola larga calcolate tutte e due).
- `--stima`: costo senza modello, con le costanti di
  `scripts/diagnostica/prova_insieme.py` (lunghezza del messaggio del
  router, prezzi). `--tetto-dollari`: si ferma prima della domanda che
  farebbe superare il tetto. Senza `--tetto-dollari` non chiama il modello.
  Nessuna rete se non la chiamata del router.
- Salva, una riga per domanda in un JSON: testo del router, decisione,
  `stop_reason`, token e costo, per ogni `dettaglio_bando` il parametro,
  il passo, i bandi trovati e `trovato`; filtro larga e stretta; bando del
  fatto; esito "giusto", "sbagliato", "nessun filtro".
- Fatti trovati con il filtro dell'app, senza modello e senza motore: con
  il filtro sul bando del fatto, l'ordine dell'app è quello di B del
  riferimento (`ordini_riferimento.json`), perché il titolo in SQLite e
  quello dei frammenti coincidono per i 12 bandi degli avvisi (sezione 6,
  punto 4) e la sotto-fermata 2.2 lo verifica; senza filtro, l'ordine di A.
  Su questi ordini, `riga_misura` dello script di misura, a k=10.
- Lancio: chi mantiene il progetto.

**Costo stimato** (`--stima` simulato oggi con un messaggio di 160
caratteri): circa 1.970 token in ingresso a chiamata, prezzi del progetto 2
$ e 10 $ per milione. 147 domande: 0,70 $ con 80 token in uscita, 1,31 $
con 500, 3,59 $ al massimo dei token del router (2048). Con le 20 vere:
0,10-0,18 $ in più. Tetto proposto: 2 $.

**Regola di chiusura, scritta ora**:
- zero filtri su un bando diverso da quello del fatto, con la regola
  scelta (decisione 1). Uno solo e la fermata non chiude;
- quota delle domande filtrate riportata, senza soglia;
- fatti trovati con il filtro dell'app riportati come descrizione, attesi
  tra 71 e 77 su 98 (A e B a k=10), e 38-42 su 49 a mano.

## 6. Casi difficili

1. **I due bandi Pmi** (`…-7057d9`, "commissioni di garanzia su
   finanziamenti fino 50 mila euro", e `…-8cd3ac`, "costi di garanzia su
   finanziamenti bancari EU-Blending"), più un terzo titolo simile senza
   frammenti (`incentivi-3373`). Provati a mano dei parametri possibili:
   "Pmi", "Bando 2026 Pmi", "abbattere interessi", "bando Pmi garanzia"
   danno 2 o 3 bandi, quindi nessun filtro; "50 mila", "Pmi 50 mila",
   "fino 50 mila euro" filtrano sul 50 mila; "EU-Blending" sull'altro.
   **Rischio concreto**: "finanziamenti bancari" e "costi di garanzia"
   filtrano su EU-Blending, ma chi chiede di un "finanziamento bancario di
   30 mila" pensa al 50 mila. Se il router passa quelle parole, è un filtro
   sbagliato. Lo dirà la sezione 5; la tappa 7 è il rimedio vero.
2. **Gli apistici in quattro parti**: un solo `id_bando` (165 frammenti,
   azioni B1, B3, B4, B5 e gli allegati): il filtro tiene tutte le parti.
   "apistiche", "aziende apistiche", "apistici" filtrano; "api" e "miele"
   non trovano niente (nessun filtro); "apicoltura" arriva dal testo degli
   interventi, quindi filtra solo con la regola larga. La domanda
   sull'azione resta (caso 70).
3. **Bando trovato ma scaduto o sospeso.** Oggi tre bandi con frammenti
   sono scaduti: Punti Digitale Facile (26/11), educazione musicale di
   base (27/11), mercati rionali (15/10). Proposta: il filtro vale anche
   per lo scaduto, perché il bando è quello giusto e lo stato arriva nel
   frammento ("stato del bando", `con_stato_del_giorno`); ma non quando la
   tappa 6a aggiunge candidati non scaduti, perché allora chi chiede
   potrebbe volere uno di quelli (regola stretta). Sospensioni in archivio:
   una sola, su un bando senza frammenti. Sospeso del tutto: come lo
   scaduto (decisione 5).
4. **La domanda ripulita.** Nella misura la ripulitura usa il titolo
   dell'ultimo frammento del bando in ordine di id; nell'app userà il
   titolo in SQLite (piano della fermata 1, sezione 9, punto 6).
   Controllato oggi: per i 12 bandi degli avvisi il titolo dei frammenti è
   uno solo ed è uguale a quello in SQLite, quindi la domanda ripulita è
   identica. Differisce solo per `mercati-rionali-2026` (due parole in
   più nel titolo dei frammenti, "manifestazione" e "interesse"), che non
   è tra i bandi misurati in B. La sotto-fermata 2.2 lo verifica
   sull'identità degli ordini.
5. **Bando senza avviso ma con `id_bando`**: `mercati-rionali-2026` (117
   frammenti, documento di sempre, già su Postgres). Il filtro su di lui
   non è mai stato misurato (decisione 2).

## 7. Venti domande sulle spese: cosa ci si aspetta

Senza aprirle, solo come attesa: sono state scritte per nominare un bando
di cui l'avviso dice le spese, quindi il router dovrebbe scegliere spesso
`dettaglio_bando` e il filtro dovrebbe scattare spesso, sul bando nominato.
Il rischio è lo stesso della sezione 6: i due Pmi, e un nome dato con parole
del testo invece che del titolo (nessun filtro con la regola stretta, che
qui è il caso sicuro). Si vedranno nella fermata 5, nel "dopo".

## 8. Sotto-fermate

(28/11/2026) Aggiornate dalle decisioni del 28/11/2026: sotto-fermate e
stima dei giri in vigore nella sezione 13.1 e 13.2.

Ognuna in un giro. Nessuna chiama il modello di linguaggio tranne la 2.3,
che lancia chi mantiene il progetto. Regole scritte ora.

### 2.0 Prova zero, senza modello (fatta oggi)

- **Cosa cambia**: niente nel repository; lo script della sezione 3.
- **Misura**: sezioni 3 e 4.
- **Regola di chiusura**: sui 116 titoli, zero filtri su un bando diverso
  dal titolo; gli altri insiemi riportati e letti. Esito: 0 su 13.
- **Come si torna indietro**: non serve.
- **Punto di arresto**: questo piano.

### 2.1 Codice dietro l'interruttore, spento

- **Cosa cambia**: i file della sezione 1; test nuovi in
  `tests/test_filtro_bando.py`: passo restituito per ciascun passo;
  `bando_per_nome` pieno solo con la regola scelta (un caso per ogni
  esclusione: testo, parziale, due bandi, non bando, blocco 6a); più
  chiamate; bando senza frammenti; `recupera_nel_bando` chiama
  `cerca_nel_bando` e riordina sulla domanda ripulita; interruttore
  spento, `prepara` come prima; `ORDINE_C_LR` spento, nessun filtro; il
  campo non arriva nel testo dato al modello.
- **Misura senza modello**: i tre insiemi (116 titoli, 12 parametri, 36
  parole) e le 40 della strada C: testo, `trovato` e fonti di
  `dettaglio_bando` identici a prima della modifica; `bando_per_nome`
  uguale al filtro stretto dello script della 2.0, caso per caso. R2 della
  fermata 1 a interruttore spento (22 domande, due esecuzioni del codice di
  prima).
- **Regola di chiusura**: insiemi identici; `bando_per_nome` uguale alla
  2.0 in tutti i casi; R2; test nuovi visti fallire senza il pezzo che
  proteggono; ruff e pytest.
- **Come si torna indietro**: `FILTRO_PER_BANDO = False` (resta così);
  il campo nuovo non è letto da nessun altro.
- **Punto di arresto**: tabelle, ruff e pytest.

### 2.2 Identità del percorso filtrato, senza modello

- **Cosa cambia**: niente nel repository; script fuori
  (`..\dati-grezzi\prova\19e\fermata-2\identita_filtro.py`).
- **Misura**: per ogni fatto delle quattro serie, `recupera_nel_bando`
  dell'app con l'`id_bando` del fatto e il titolo da SQLite, sul motore
  dall'archivio Chroma (in copia); ordine dei 30 contro B del riferimento.
  Modalità veloce sulle 49 a mano prima delle serie intere.
- **Regola di chiusura**: 336 su 336 in B, scarto dei voti contro
  `identita.json` della 1.2 zero alla sesta cifra. Una differenza non
  spiegata e la sotto-fermata non chiude.
- **Come si torna indietro**: non serve; se non chiude, si corregge
  `recupera_nel_bando`.
- **Punto di arresto**: tabella per serie; tempi.
- Tempo macchina: circa un'ora (veloce 10 minuti).

### 2.3 Router sulle 147 domande del controllo

- **Cosa cambia**: niente nel repository; lo script della sezione 5,
  provato prima con un router finto e con `--stima`.
- **Misura**: sezione 5, lanciata da chi mantiene il progetto.
- **Regola di chiusura**: quella della sezione 5.
- **Come si torna indietro**: l'interruttore è già spento.
- **Punto di arresto**: tabella del router (scelte, filtri, giusti,
  sbagliati, nessun filtro), casi filtrati letti a mano, fatti trovati.
  Se c'è un filtro sbagliato: ci si ferma e si porta il caso a chi mantiene
  il progetto (decisione 8).

### 2.4 Chiusura

Documenti: questo piano, `piano-19e.md`, `coda.md`, `fatto.md`, roadmap.
`FILTRO_PER_BANDO` resta spento fino alla fermata 4; il README cambia
nella fermata 5.

### Stima dei giri e rischio

| sotto-fermata | giri | rischio |
|---|---|---|
| 2.0 | 1 (questo, insieme alla chiusura della fermata 1) | — |
| 2.1 | 1-1,5 | medio: `trova_bandi` si tocca, i tre insiemi devono restare identici; il campo nuovo di `Risultato` può comparire nei JSON salvati dalla prova dell'insieme |
| 2.2 | 0,5-1 | basso: i titoli coincidono, il codice è quello della misura |
| 2.3 | 0,5 più il lancio | **alto**: dipende da cosa scrive il router, che non si controlla. Un filtro sbagliato (i due Pmi, una parola comune) ferma la fermata; la correzione va misurata su domande nuove, e qui il lavoro può triplicare |
| 2.4 | 0,5 | basso |
| totale | 3,5-4,5 | |

## 9. Cose che non tornano

1. **"Trovato per nome" non è `trovato=True`.** Nel codice `trovato=True`
   comprende il testo dei beneficiari e degli interventi e la
   corrispondenza parziale. La regola larga, presa alla lettera, filtra
   "mutuo" sul bando parcheggi. Proposta: la regola stretta (decisione 1).
2. **La prova zero su dati salvati copre poco**: delle 226 risposte solo
   182 hanno la decisione, solo 12 usano `dettaglio_bando`, e sono due
   domande (parcheggi e fondo strade) ripetute. Le 20 vere non hanno il
   parametro. La prova vera è la 2.3.
3. **I limiti noti oggi non fanno danni per caso**: colpiscono bandi senza
   frammenti. Con più avvisi caricati i falsi risultati del passo del
   testo diventerebbero filtri sbagliati; con la regola stretta quel passo
   non filtra mai.
4. **Il numero atteso tra 71 e 77 non è un limite garantito.** Con tutti i
   filtri giusti, il conto è A per le non filtrate e B per le filtrate: se
   un fatto è trovato in A e non in B, il conto può scendere sotto 71. Il
   numero dei fatti "A sì, B no" sta nei CSV salvati del controllo e non è
   stato letto (decisione 7).
5. **Bandi piccoli**: con il filtro sul fondo strade il modello riceve al
   più 5 frammenti. Come nella misura in B, quindi non cambia il numero;
   cambia la risposta, che avrà meno testo. I vicini (fermata 3) ne
   aggiungono.
6. **`mercati-rionali-2026`**: ha `id_bando` senza essere un avviso, è già
   online, il titolo dei frammenti è diverso da quello in SQLite, ed è
   scaduto. Il filtro su di lui non è mai stato misurato.
7. **Una parola comune come nome** ("dati", "strada"): filtra. Visto dopo la
   misura, quindi non entra nella regola; si guarda nella 2.3.
8. **Più chiamate di `dettaglio_bando` in una decisione**: regola scritta
   (un solo bando da tutte insieme), ma nei dati salvati non c'è nessun
   caso.

## 10. Decisioni che aspettano chi mantiene il progetto

(28/11/2026) Decise: sezione 13.

1. **Regola stretta o larga** (sezione 3). Proposta: stretta, cioè solo i
   tre passi del titolo, bando di natura "bando", nessun blocco della
   tappa 6a.
2. **Filtro solo sui bandi con frammenti di avviso** (`sha256`), quindi
   non su `mercati-rionali-2026`, finché non è misurato. Proposta: sì.
3. **Dove nasce l'id**: campo nuovo `bando_per_nome` del `Risultato`,
   riempito da `dettaglio_bando` (proposta), o una funzione a parte che
   rifà la ricerca sui parametri del router (nessun cambio a
   `dettaglio_bando`, ma la ricerca fatta due volte e due codici da tenere
   allineati).
4. **`FILTRO_PER_BANDO` solo con `ORDINE_C_LR` acceso** e un motore;
   altrimenti nessun effetto, scritto nel registro all'avvio.
5. **Scaduti e sospesi del tutto**: filtro sì, con lo stato nel frammento
   (proposta), o nessun filtro.
6. **Misura 2.3**: data fissata (proposta 2026-11-25), tetto (proposta 2
   $), e se aggiungere le 20 domande vere del 25/11 (0,10-0,18 $ in più),
   che oggi non hanno il parametro salvato.
7. **Lettura dei CSV salvati del controllo** per contare i fatti "A sì, B
   no" (sezione 9, punto 4): è un esito della metà di controllo, serve il
   via.
8. **Se la 2.3 dà un filtro sbagliato**: proposta, la fermata si ferma; la
   correzione (una regola più stretta, scritta prima) si misura con il
   router sulle 189 domande della taratura (0,9-1,7 $), non di nuovo sul
   controllo; altrimenti il filtro aspetta la tappa 7.

## 11. Una soluzione migliore

**Un filtro che sbaglia senza togliere tutto.** Oggi il filtro sostituisce
la ricerca: sul bando sbagliato, zero frammenti giusti. Alternativa: con un
bando trovato, la lista data al modello è un'unione a quote, per esempio i
primi 7 di B e i primi 3 di A senza doppioni (come le quote di `avvolgi`).
Con il bando giusto si perde poco rispetto a B; con quello sbagliato restano
i primi di A, e l'errore grave diventa tollerabile. Si misura senza modello
e senza motore, perché gli ordini interi di A e di B di ogni fatto sono già
in `ordini_riferimento.json`: si calcola il conto dei trovati per alcune
quote **sulla taratura** (189 fatti), si sceglie una quota con una regola
scritta prima, e solo dopo si guarda il controllo, una volta. Costo: un
giro in più, nessun dollaro. Non sostituisce la tappa 7: la rende meno
urgente.

## 12. Decidere il bando a punteggio (28/11/2026)

Idea di chi mantiene il progetto, con due correzioni discusse in chat, qui
valutata e misurata senza modello. Parere e confronto delle strade nelle
sezioni 12.4-12.6; qui sotto prima le definizioni e le regole, **scritte
prima di lanciare qualunque misura** (12.2), poi le misure (12.3).

### 12.1 L'idea

Oggi il filtro è una scelta secca, presa su un solo indizio: la ricerca per
nome dice "trovato". Proposta: ogni bando è caratterizzato da alcune
parole; la domanda si confronta con tutti i bandi e si guarda quanti indizi
puntano su ciascuno. Forma proposta: da 3 a 5 parole per bando, filtro se
ne tornano almeno 3. Correzioni da valutare: (1) le parole le sceglie il
codice dal testo del bando, pesando di più quelle rare negli altri bandi;
(2) la soglia non è un numero di parole ma il distacco tra il primo bando e
il secondo, con tre zone: un bando stacca gli altri, si filtra; due o tre
vicini, nessun filtro da soli (quote o domanda all'utente); nessuno emerge,
ricerca in tutto.

### 12.2 Definizioni e regole, scritte prima delle misure

Script: `..\dati-grezzi\prova\19e\fermata-2\punteggio_bando.py` (fuori dal
repository). Nessun modello di linguaggio, nessuna rete, nessun Postgres;
SQLite in sola lettura; frammenti da `..\dati-grezzi\prova\19d\v0\`
(uguali al Chroma vero, fermata 1); il Chroma non si apre. Lo script di
misura si importa e non si modifica.

**Parole.** Testo minuscolo e senza accenti (`_normale` di
`interrogazioni_bandi`), parole di lettere e cifre di almeno 3 caratteri,
fuori da `PAROLE_VUOTE`. Radice: alle parole di almeno 4 lettere si toglie
l'ultima lettera se è una vocale ("arnie" e "arnia" danno "arni"). È un
sostituto dichiarato dello stemmer della tappa 6b, che non è installato.

**Ingresso.** Nella misura a la domanda intera del fatto (la taratura non
ha il parametro del router); nella b e nella d il testo cercato (parola o
parametro).

**Varianti del calcolo.**
- **T, titolo.** Universo: i 116 bandi di SQLite. Punteggio del bando:
  somma, sulle radici distinte della domanda presenti nel titolo, di
  ln(1 + N/df), con df il numero dei titoli che contengono la radice.
- **R5, parole caratteristiche** (la proposta con la correzione 1).
  Universo: i 13 bandi con frammenti. Documento del bando: i testi dei suoi
  frammenti uniti. Peso di una radice nel bando: frequenza nel bando
  (occorrenze divise per le parole del bando) per ln(13/df), con df i
  bandi che la contengono. Le 5 radici di peso più alto sono le parole del
  bando. Punteggio: quante delle 5 sono nella domanda. Si riporta anche la
  regola letterale della proposta: filtro con almeno 3.
- **B, BM25 per bando** (la tappa 6b). BM25 di `rank_bm25` con i parametri
  di default su tutti i 1187 frammenti (testo pulito, senza contesto, sulle
  radici); punteggio del bando: il massimo tra i suoi frammenti. Universo:
  i 13 bandi con frammenti.
- **TB, combinazione.** Universo: i 116 bandi. Punteggio: T diviso per il
  massimo di T sulla domanda, più B diviso per il massimo di B (zero per i
  bandi senza frammenti e quando il massimo è zero).

**Distacco.** d = (s1 - s2) / s1, con s1 e s2 i punteggi del primo e del
secondo bando dell'universo; d = 1 quando il secondo ha zero; pari merito
al primo posto, d = 0. **Zone**: 1, filtro, se il primo ha frammenti e d ≥
soglia; 3, nessuno emerge, se s1 = 0; 2 tutto il resto. Un filtro è
**sbagliato** se il bando del filtro non è quello del fatto (il gemello
conta come sbagliato).

**Griglia delle soglie**: da 0,00 a 1,00 a passi di 0,05. Per ogni soglia:
domande filtrate e filtri sbagliati, sulla taratura (97 fogli e 92 a mano,
riportati a parte e insieme).

**Regola della soglia.** Per ogni variante, s* è la soglia più bassa della
griglia con zero filtri sbagliati sulle 189 domande della taratura; la
soglia adottata è s* + 0,10, al più 1,00. Se anche a 1,00 c'è un filtro
sbagliato, la variante non è usabile. Motivo del margine: le domande della
taratura sono state scritte da un modello che leggeva gli avvisi, quindi ne
usano le parole e staccano il bando giusto più di quanto farebbe una
persona; un errore nuovo, nel controllo o con domande vere, cade di solito
poco sopra il massimo visto, e 0,10 sono due passi della griglia. Un
margine più largo taglia la copertura senza una misura che lo giustifichi.

**Regola della variante.** Si sceglie la variante con più filtri giusti
sulla taratura alla sua soglia; a pari merito la più semplice, in
quest'ordine: T, B, TB, R5. Solo dopo la scelta, alla soglia fissata, gli
stessi numeri sulla metà di controllo (98 e 49), **come descrizione**: non
cambiano né soglia né variante.

**Limite, scritto ora.** Le domande della taratura e del controllo sono
state scritte da un modello che leggeva gli avvisi: ne usano le parole. Il
riconoscimento misurato qui è ottimistico rispetto a una persona vera, che
scrive "il bando per chi fa il miele". Le 20 domande sulle spese del 28/11
non si usano.

**Misura b.** Le quattro varianti sulle 36 parole comuni, sulle 40 della
strada C, sui 12 parametri salvati e su un elenco di parole guardate,
fissato ora: "dati", "strada", "mutuo", "finanziamenti bancari", "costi di
garanzia", "rifugio", "prestito", "caldaia", "sportivo", "arnie", "miele".
Per ciascuna: primo bando, distacco, zona alla soglia fissata.

**Misura c, quote.** Ordini di `ordini_riferimento.json` (fermata 1),
taratura, k=10. B: i primi 10 di B. A: i primi 10 di A. Quota 7+3: i primi
7 di B (tutti, se B ne ha meno), poi i primi di A che non ci sono già,
fino a 10. Quota 8+2: lo stesso con 8. "Trovato" con `trovato_in` dello
script di misura sui file giusti del fatto (`documenti_del_fatto`). Prima
si controlla che B e A diano 83 e 78, 76 e 69 (sezione 6 della fermata 1).
**Regola**: le quote si adottano se sulla taratura perdono al più 2 fatti
in tutto (le 189 insieme) rispetto a B. Poi il controllo, come
descrizione. Filtro sbagliato: quanti fatti si trovano nei soli primi 3 e
primi 2 di A (il massimo che le quote salvano quando B è sul bando
sbagliato).

**Misura d, la parola sola.** Parole significative: quelle di `_parole`.
Sui 12 parametri salvati, sulle 36 parole comuni e sulle parole guardate:
quanti hanno una sola parola significativa, quali filtrano con la regola
stretta della sezione 3, e cosa cambia con due condizioni alternative: (i)
almeno due parole significative nel testo cercato (passo
dell'identificativo escluso); (ii) la parola sola, confrontata come nel
passo del titolo (`_simili`), compare nel titolo, nei beneficiari e
interventi di SQLite o nei frammenti di un solo bando dell'archivio.

### 12.3 Misure (28/11/2026)

Script `..\dati-grezzi\prova\19e\fermata-2\punteggio_bando.py`, uscite
accanto: `punteggio_a_taratura.txt`, `punteggio_a_controllo.txt`,
`punteggio_b.txt`, `punteggio_c_taratura.txt`, `punteggio_c_controllo.txt`,
`punteggio_d.txt`. Impronta dello script di misura `216d67cc8abc`. Ordine
seguito: a e c sulla taratura, poi d; soglie fissate con la regola; poi a e
c sul controllo, e la b.

**a) Riconoscimento sulla taratura** (189 domande intere):

| variante | primo giusto | nessuno emerge | distacco dei giusti, mediana | distacco degli sbagliati, mediana e massimo | s* | soglia adottata | filtri alla soglia, giusti / sbagliati | zona 2: giusto tra i primi 3 |
|---|---|---|---|---|---|---|---|---|
| T, titolo | 130 | 10 | 0,402 | 0,000 e 1,000 | 0,15 | **0,25** | **118 / 0** | 31 su 61 |
| B, BM25 per bando | 143 | 0 | 0,291 | 0,107 e 0,380 | 0,40 | 0,50 | 19 / 0 | 159 su 170 |
| TB, insieme | 157 | 0 | 0,402 | 0,004 e 0,445 | 0,45 | 0,55 | 50 / 0 | 127 su 139 |
| R5, 5 parole rare | 93 | 73 | 1,000 | 1,000 e 1,000 | nessuna | non usabile | — | — |

Filtrate / sbagliate per soglia (taratura, le 189 insieme; tabella intera,
per soglia e per serie, in `punteggio_a_taratura.txt`):

| soglia | T | B | TB |
|---|---|---|---|
| 0,00 | 144 / 14 | 189 / 46 | 176 / 19 |
| 0,10 | 127 / 1 | 147 / 25 | 153 / 7 |
| 0,15 | 122 / 0 | 119 / 14 | 147 / 6 |
| 0,25 | 118 / 0 | 87 / 2 | 130 / 2 |
| 0,40 | 72 / 0 | 45 / 0 | 81 / 2 |
| 0,45 | 55 / 0 | 34 / 0 | 63 / 0 |
| 0,50 | 49 / 0 | 19 / 0 | 56 / 0 |
| 0,55 | 39 / 0 | 11 / 0 | 50 / 0 |
| 1,00 | 4 / 0 | 0 / 0 | 0 / 0 |

- **Variante scelta con la regola: T, soglia 0,25** (118 filtri giusti,
  contro 50 di TB e 19 di B).
- **R5, la proposta alla lettera**: con "almeno 3 delle 5" filtra 1
  domanda su 189. Il conteggio va quasi sempre da 1 a 0 tra primo e
  secondo, quindi il distacco vale 1 anche per gli sbagliati (21 filtri
  sbagliati a qualunque soglia). Le 5 parole scelte per rarità sono in
  parte rumore: "lorganism", "dellagevolazion" (apostrofo tolto), "con",
  "968", "pag", e "mutu" in tre bandi (Cultura, Sport, parcheggi).
- **T sbaglia con distacco 1** in 4 domande della taratura: il primo è un
  bando **senza frammenti** (per esempio "bando per chi alleva api" → un
  bando "dopo la laurea"), quindi oggi non filtra. È la stessa fortuna della
  sezione 2: se quei bandi avessero frammenti, alla soglia 0,25 i filtri
  sbagliati sarebbero 7 (distacchi 1, 1, 1, 1, 0,465, 0,444, 0,353, letti
  in `punteggio_a_taratura.txt`), e nessuna soglia li toglierebbe tutti.
  Osservazione fatta dopo la misura: non entra nella regola.
- Confusioni più frequenti: con B i Pmi verso il bando delle risorse
  genetiche (8) e tra loro (7); con TB e R5 tra i due Pmi (4 e 16).

**a) Controllo, come descrizione** (147 domande; soglie e variante non
cambiano):

| variante, soglia | primo giusto | filtri giusti / sbagliati | zona 2: giusto tra i primi 3 |
|---|---|---|---|
| T, 0,25 | 107 | 92 / **1** | 25 su 51 |
| B, 0,50 | 124 | 24 / 0 | 117 su 123 |
| TB, 0,55 | 128 | 40 / 0 | 104 su 107 |
| R5, regola letterale | 76 | 2 / 0 | — |

**Il filtro sbagliato di T nel controllo ha distacco 1,000** (resta anche a
soglia 1,00): nessuna soglia di distacco l'avrebbe tolto. Quale coppia di
bandi sia non è stato guardato: sarebbe leggere un esito del controllo
oltre la descrizione (decisione 4 della 12.7).

**b) Parole e parametri** (alla soglia fissata di ciascuna variante; zona
1 = filtro):

| testo cercato | T (0,25) | B (0,50) | TB (0,55) |
|---|---|---|---|
| dati | filtro sul bando dei dati, d=1 | zona 2 (apistici primi, d=0,018) | zona 2 |
| strada | zona 3 (la radice "strad" non è "stradal") | zona 2 (mercati rionali, d=0,274) | zona 2 |
| mutuo | zona 3 | zona 2 (Sport, d=0,043) | zona 2 |
| finanziamenti bancari | **filtro su un Pmi, d=0,687** | **filtro su mercati rionali, d=0,706: sbagliato** | zona 2 (d=0,215) |
| costi di garanzia | zona 2 (pari merito, d=0) | zona 2 (d=0,103) | zona 2 |
| rifugio, caldaia | zona 3 | zona 3 | zona 3 |
| prestito | zona 3 | zona 2 (pari merito) | zona 2 |
| sportivo | zona 2 (primo un bando senza frammenti) | zona 2 (Sport, d=0,469) | zona 2 |
| arnie | zona 3 | filtro sugli apistici, d=1 | filtro sugli apistici |
| miele | zona 3 | filtro sugli apistici, d=0,509 | zona 2 |

- 36 parole comuni: T nessun filtro (7 in zona 2, 29 in zona 3); B 11
  filtri; TB 7. Tra i filtri di B: pertinenti miele, arnie, alveari,
  apicoltura, banda, banda musicale, impianti sportivi; **"bar" → bando
  delle risorse genetiche, d=1: sbagliato**; "videosorveglianza" →
  mercati rionali e "fotovoltaico" → parcheggi, d=1: dipende da chi
  chiede. Strada C, 40 parole: in più "costumi" → rievocazione storica
  (pertinente).
- 12 parametri salvati (5 distinti): T e TB filtrano "parcheggi" sul bando
  giusto; "fondo strade" non filtra con nessuna variante. La regola
  stretta di oggi li filtra tutti e due (sezione 3).
- Su un testo corto il distacco è quasi sempre 0 o 1: vale 1 appena una
  parola compare in un solo bando, che sia un nome o no ("bar", "dati").

**c) Quote** (k=10, ordini di `ordini_riferimento.json`; controllo di
partenza: B 83 e 78, A 76 e 69, come atteso):

| | B | A | 7+3 | 8+2 | primi 3 di A | primi 2 di A |
|---|---|---|---|---|---|---|
| taratura, 189 | 161 | 145 | 156 (-5: 6 persi, 1 guadagnato) | 158 (-3: 4 persi, 1 guadagnato) | 120 | 108 |
| controllo, 147, descrizione | 119 | 109 | 116 (-3) | 115 (-4) | 85 | 79 |

- **Per la regola, le quote non si adottano** (perdono 5 e 3 fatti sulla
  taratura, oltre i 2 ammessi). I persi stanno quasi tutti nei due Pmi
  (4 su 6 con 7+3, 4 su 4 con 8+2), più risorse genetiche ed educazione
  musicale con 7+3: il fatto giusto è tra l'8° e il 10° posto di B, e le
  quote lo spingono fuori.
- Con il filtro sul bando sbagliato, i fatti che restano trovati sono al
  più quelli nei primi 3 di A (120 su 189, 64%) con 7+3, o nei primi 2
  (108, 57%) con 8+2: l'errore grave diventa un danno di circa un terzo,
  non totale.

**d) La parola sola** (regola stretta della sezione 3):

| insieme | voci | di una parola | filtrano | di cui di una parola | filtrano con (i) due parole | filtrano con (ii) un solo bando nell'archivio |
|---|---|---|---|---|---|---|
| 12 parametri salvati | 12 | 7 | 7 | 3 ("parcheggi" tre volte) | 4: persi i 3 "parcheggi", giusti | 4: persi i 3 "parcheggi" (la parola è in 4 bandi) |
| 36 parole comuni | 36 | 29 | 2 | 2 ("strada", "strade") | 0 | 0 ("strada" è in 3 bandi) |
| parole guardate | 11 | 9 | 4 | 2 ("dati", "strada") | 2 | 2 ("dati" è in 13 bandi) |

Le due condizioni tolgono il solo filtro dubbio ("dati") ma anche tre
filtri giusti su sette dei parametri salvati, e non toccano il rischio
misurato: "finanziamenti bancari" e "costi di garanzia" sono di due parole
e filtrano su EU-Blending con tutte e due.

**Osservazione dopo le misure, non una regola**: i bandi con un gemello
per titolo (quota delle parole in comune almeno 0,7, calcolata dal
codice: i due Pmi a 0,70, Cultura e Sport a 0,75) hanno sulla taratura 72
fatti; lì B ne trova 63 e A 51 (Pmi 38 contro 30, Cultura e Sport 25
contro 21). Non filtrare sui gemelli costerebbe 12 dei 16 fatti che B
guadagna su A in tutta la taratura (161 contro 145).

### 12.4 Parere

**L'idea coglie il difetto giusto (oggi un solo indizio decide), ma il
punteggio non è un decisore più sicuro della regola stretta: è un buon
generatore di candidati.**

- **Domanda intera o parametro.** Sul parametro del router (una-tre
  parole) il distacco degenera in 0 o 1, cioè in "un solo bando ha la
  parola": è la regola stretta di oggi, più i falsi della rarità ("bar";
  "finanziamenti bancari" su mercati rionali con B). Sulla domanda intera
  il punteggio aggiunge informazione, ma il calcolo migliore (T) ha dato un
  filtro sbagliato nel controllo con distacco 1, e sulla taratura 4
  distacchi 1 sbagliati, salvati solo dal fatto che quei bandi non hanno
  frammenti. Il distacco misura quanto un titolo è l'unico a condividere
  una parola rara con la domanda, non che la domanda nomini quel bando.
- **Quale calcolo.** Le parole del titolo (T) decidono meglio; il BM25 sui
  frammenti per bando (B, la 6b) mette il bando giusto tra i primi 3 in
  159 casi su 170 della zona di mezzo, ma stacca poco (19 filtri). Le
  parole caratteristiche per rarità (R5), anche scelte dal codice, sono
  troppo poche: 5 parole non tornano quasi mai a 3, e con 13 bandi la
  rarità premia sigle e pezzi di parola. La combinazione (TB) sta a metà.
- **Pmi gemelli.** Nessuna variante li separa in modo affidabile: sono la
  prima fonte di confusione di B, TB e R5. Le parole che li distinguono
  nel titolo ("bancari", "commissioni", "50 mila") non sono quelle che una
  persona usa per distinguerli. Lì decide chi chiede (tappa 7), oppure si
  filtra sulla coppia (12.5).
- **Apistici in quattro parti.** Non sono un problema per il punteggio: un
  solo `id_bando`, e "arnie", "miele", "alveari" con B puntano sul bando
  giusto. La domanda sull'azione resta (caso 70): il punteggio per bando
  non la vede.
- **Domande corte.** Distacco 0 o 1, nessuna informazione in più. Per le
  parole d'uso comune B trova candidati utili (miele, banda, costumi) e
  anche sbagliati con d=1 ("bar"): come candidati vanno bene, come filtro
  no.
- **Mille bandi.** T sulla domanda intera: più titoli condividono le
  parole generiche, i distacchi calano (meno filtri, verso sicuro), ma
  cresce la probabilità che l'unico titolo con una parola rara sia quello
  sbagliato, e contro i casi a d=1 visti oggi nessuna soglia protegge.
  Edizioni dello stesso bando (2026 e 2027) hanno le stesse parole:
  distacco 0, si separano con la scadenza, non con le parole. B cresce
  bene (indice per parole) e la rarità diventa più informativa, ma i
  gemelli si moltiplicano. La regola stretta a mille titoli trova più
  spesso 2-3 bandi, cioè nessun filtro: verso sicuro.
- **Quanto è già 6b.** La variante B è il calcolo della 6b (indice per
  parole raggruppato per bando, il frammento migliore); la zona di mezzo
  con i primi 3 è la tappa 7. L'idea, nella forma che regge, lega 6b e 7:
  la 6b ordina i candidati, la 7 li fa scegliere. Non lega la fermata 2,
  dove il filtro deve restare su un segnale di nome.

### 12.5 Tre strade a confronto

| | (1) regola stretta e basta | (2) regola stretta più una condizione | (3) punteggio a tre zone |
|---|---|---|---|
| chi decide | il parametro del router, passi del titolo | come (1); condizione proposta: **un bando con un gemello per titolo** (quota ≥ 0,7, calcolata dal codice) si filtra sulla coppia | il distacco sulla domanda intera (T, soglia 0,25) |
| misurato oggi | 0 sbagliati su 7 casi salvati e sui 116 titoli (sezioni 3-4) | come (1); la coppia non è misurata | taratura 118 / 0; controllo 92 / **1**, con d=1 |
| pro | semplice, già misurato, nessun numero da tarare; verso sicuro a mille bandi | toglie il rischio noto dei Pmi senza buttare il guadagno di B sui gemelli (63 fatti contro 51 di A) | copre più domande (62% della taratura), anche quelle senza nome nel parametro |
| contro | il rischio dei gemelli resta ("finanziamenti bancari"); "dati" filtra | un percorso nuovo (ricerca su due bandi) da misurare con il motore: niente identità con B | un filtro sbagliato già nel controllo, che nessuna soglia toglie; fragile quando i bandi senza frammenti ne avranno; senza la tappa 7 la zona di mezzo è "nessun filtro" |
| quote nella zona di mezzo | — | — | non adottabili: perdono 5 e 3 fatti |

**Scelgo la (2)**, con la condizione dei gemelli e non quelle della parola
sola, che tolgono filtri giusti (misura d). Il punteggio non entra nella
decisione del filtro; entra nella 6b come ordine dei candidati e nella 7
come elenco da mostrare.

### 12.6 La strada scelta: cosa cambia

Le regole precise si scrivono prima di ogni misura, come sopra.
- **2.1** come oggi, più una funzione pura `gemelli_per_titolo` (quota
  delle parole con `_quota_parole`, soglia 0,7 da confermare) in
  `src/database/interrogazioni_bandi.py`; `bando_del_filtro` restituisce
  un insieme di id (uno, o la coppia). Test: i Pmi, Cultura e Sport, un
  bando senza gemelli.
- **2.2** identità con B come oggi per i bandi senza gemelli; per i
  gemelli una ricerca su due bandi, nuova in `src/motore.py`
  (`cerca_nei_bandi`, con `cerca_nel_bando` non toccata). È **una misura e
  non un'identità**: sulla taratura, i 72 fatti dei gemelli, con la regola
  scritta prima (proposta: fatti trovati con la coppia almeno quanti con A,
  e al più 2 in meno che con B). Tempo macchina circa 10 minuti.
- **2.3** come oggi; lo script del router calcola anche T e B sulla
  domanda intera, a costo zero, per descrivere la concordanza con il
  filtro (nessuna regola).
- **Giri**: 2.1 da 1-1,5 a 1,5-2; 2.2 da 0,5-1 a 1-1,5; totale da 3,5-4,5
  a 4,5-5,5. Il rischio alto della 2.3 scende sui Pmi e resta sulle parole
  comuni passate come nome.
- **6b e 7**: si anticipa solo la funzione dei gemelli, che la 7 riusa per
  mostrare la scelta tra due bandi. Il calcolo B dello script è il
  prototipo della 6b, e i suoi numeri della zona di mezzo (giusto tra i
  primi 3 in 159 su 170 nella taratura, 117 su 123 nel controllo) sono la
  prima misura di 6b più 7 su domande, non su parole. Nessun codice della
  6b in questa fermata.

### 12.7 Decisioni che aspettano chi mantiene il progetto

(28/11/2026) Decise: sezione 13. Il punto 4 non serve (strada 2); il
punto 5 è la decisione 9.

1. Strada (1), (2) o (3). Proposta: (2), con la coppia per i gemelli.
2. Soglia dei gemelli per titolo: 0,7, vista dopo la misura (i due Pmi a
   0,70, Cultura e Sport a 0,75; le altre coppie tra i bandi con frammenti
   stanno a 0,50, tutte con titoli corti che condividono "2026" o
   "comuni", come "Bando parcheggi 2026").
3. Regola della misura della coppia nella 2.2, scritta sopra come
   proposta.
4. Via per guardare la coppia di bandi del filtro sbagliato di T nel
   controllo (serve solo se si sceglie la (3)).
5. Quote: non adottate per la regola. Se si vogliono come rete per il
   filtro sbagliato, serve una regola nuova scritta prima, non questa.

### 12.8 Una soluzione migliore

**Filtrare su un insieme piccolo invece che su un bando.** L'errore grave
del filtro è togliere tutti i frammenti giusti; lo si evita se il filtro
tiene sempre il bando giusto, anche quando non sa quale dei due o tre sia.
Generalizzando la coppia dei gemelli: la ricerca si restringe ai bandi che
la regola stretta trova (uno, o la coppia) più quelli che B mette vicini
sulla domanda intera, al più 3. Il bando giusto è tra i primi 3 di B in 159
casi su 170 della zona di mezzo della taratura; 3 bandi su mille restano
una restrizione forte. Va misurato con il motore (non è un ordine già
salvato), dopo la misura della coppia e solo se quella regge. Così il
punteggio dell'idea entra dove regge (chi può essere il bando) e non dove
non regge (chi è il bando).

## 13. Decisioni del 28/11/2026

Prese da chi mantiene il progetto sulle voci delle sezioni 10 e 12.7,
dopo le misure della sezione 12. Dove le sezioni 1-12 dicono altro, valgono
queste.

1. **Strada 2**: regola stretta sul titolo (solo i tre passi del titolo:
   identificativo, testo intero, parole simili; natura "bando"; nessun
   blocco dei candidati non scaduti della tappa 6a), più il filtro sulla
   coppia quando il bando trovato ha un gemello per titolo.
2. **Filtro solo sui bandi con avvisi** (frammenti riconosciuti da
   `sha256`), mai su `mercati-rionali-2026`. Oggi i 12 bandi degli avvisi.
3. **L'id nasce in un campo del `Risultato` di `dettaglio_bando`**
   (`bando_per_nome`, sezione 1), non in una funzione a parte.
4. **Filtro attivo solo con `ORDINE_C_LR` acceso** e un motore; altrimenti
   nessun effetto, scritto nel registro all'avvio.
5. **Filtro anche sui bandi scaduti o sospesi**, con lo stato nel
   frammento (sezione 6, punto 3).
6. **Soglia di somiglianza dei titoli 0,7, accettata**, dichiarando che è
   stata vista dopo la misura (12.3, osservazione in fondo) e che oggi
   individua due coppie: i due Pmi (0,70) e Cultura e Sport Missione
   Comune (0,75).
7. **La coppia si misura con il motore nella 2.2**, con la regola scritta
   prima della misura.
8. **Via libera a contare nei CSV salvati del controllo i fatti "trovati
   in A e non in B"** (sezione 9, punto 4; decisione 7 della sezione 10).
9. **Quote non adottate**: sulla taratura perdono 5 (7+3) e 3 (8+2) fatti
   contro i 2 ammessi.
10. **Il punteggio per bando non decide il filtro**: nel controllo sbaglia
    con distacco massimo (1,000). Si riusa per ordinare i candidati delle
    tappe 6b e 7.
11. **La parola sola** ("dati", "strada") **resta un limite noto**: si
    decide dopo la misura con il router, che dice quanto spesso succede.
12. **Misura con il router (2.3)**: tetto 2 $, data fissata al
    25/11/2026, con le 20 domande vere del 25/11 aggiunte. **Se dà anche un
    solo filtro sul bando sbagliato, il filtro resta spento** e si porta il
    caso a chi mantiene il progetto (sostituisce la proposta della
    decisione 8 della sezione 10: nessuna correzione misurata di nuovo
    sulla taratura in questa fermata).
13. **Se il gemello del bando trovato non ha avvisi, nessun filtro**: né
    sulla coppia né sul solo bando con avvisi, perché la coppia ridotta a
    un bando sarebbe proprio il filtro che rischia il gemello sbagliato.
    Regola aggiunta nella 13.1 prima di sapere se il caso c'è; confermata
    da chi mantiene il progetto il 30/11/2026. Oggi il caso non c'è: tra
    le 17 coppie di gemelli sui 116 bandi nessuna ha un solo bando con
    avvisi (13.5, misura b).

### 13.1 Sotto-fermate aggiornate

Sostituiscono, dove differiscono, quelle della sezione 8 e della 12.6.

**2.0 Prova zero**: fatta (sezioni 3 e 4), più le misure della sezione 12.

**2.1 Codice dietro l'interruttore, spento.**
- Cosa cambia: i file della sezione 1, con le decisioni 1-5; in più
  `gemelli_per_titolo(conn, id_bando, con_avvisi)` in
  `src/database/interrogazioni_bandi.py`, pura, con `_quota_parole` tra i
  titoli e la soglia 0,7 in una costante; `bando_per_nome` porta l'id del
  bando trovato e `bando_del_filtro` in `src/chains/rag.py` restituisce
  l'insieme dei bandi da filtrare (uno, o la coppia), solo tra quelli con
  avvisi (decisione 2). Se il gemello non ha avvisi, nessun filtro: la
  coppia ridotta a un bando sarebbe proprio il filtro che rischia il
  gemello sbagliato. Regola scritta ora, prima di sapere se il caso c'è.
- Test nuovi in `tests/test_filtro_bando.py`, oltre a quelli della
  sezione 8: gemelli per i due Pmi, per Cultura e Sport, nessun gemello
  per il fondo strade; nessun filtro su `mercati-rionali-2026`; filtro su
  un bando scaduto.
- Misura e regola di chiusura: come la sezione 8 (insiemi identici,
  `bando_per_nome` uguale alla 2.0, R2); in più, l'elenco delle coppie su
  tutti i 116 bandi, che deve essere quello della decisione 6.
- Giri: 1,5-2.
- (30/11/2026) Corretta dalla 13.4: `recupera_nel_bando`, il ramo in
  `prepara` e la R2 passano alla 2.2. Esito nella 13.5.

**2.2 Identità del percorso filtrato e misura della coppia, senza modello
di linguaggio.**
- Identità come nella sezione 8, per i fatti dei bandi senza gemello:
  `recupera_nel_bando` contro B del riferimento, zero differenze.
- **Coppia**: ricerca ristretta a due bandi, nuova in `src/motore.py`
  (`cerca_nei_bandi`, con `cerca_nel_bando` non toccata), collegata in
  `recupera_nel_bando` quando l'insieme ha due bandi. Si misura sui 72
  fatti dei gemelli della taratura (decisione 7). **La regola si scrive in
  questo piano prima di lanciare**; proposta da confermare in quel giro:
  fatti trovati a k=10 con la coppia almeno quanti con A sugli stessi
  fatti (51), e al più 2 in meno che con B (63). Gli ordini della coppia
  sul controllo si calcolano nello stesso giro, solo per la descrizione
  della 2.3.
- **Conteggio "A sì, B no"** nei CSV salvati del controllo, k=10
  (decisione 8): un numero per serie, riportato; serve a dire il limite
  basso atteso nella 2.3 (sezione 9, punto 4).
- Se la coppia non passa la regola: sui gemelli nessun filtro (ricerca
  generale), e la coppia aspetta la tappa 7.
- (30/11/2026) In più, dalla 13.4 (correzione 1): `recupera_nel_bando` in
  `src/chains/rag.py`, il ramo di `prepara` dietro `FILTRO_PER_BANDO` (con
  `bando_del_filtro` e `Motore.bandi_con_avvisi`, già scritti nella 2.1),
  i test della sezione 8 su questo percorso e la R2 a interruttore spento.
- Giri: 1-1,5; tempo macchina circa un'ora e un quarto (identità) più 10
  minuti (coppia).

**2.3 Router sulle 147 domande del controllo più le 20 vere del 25/11.**
- Script della sezione 5, con data fissata al 25/11/2026 e tetto 2 $
  (decisione 12). Costo stimato 0,80-1,49 $ (sezione 5: 0,70-1,31 $ per le
  147, più 0,10-0,18 $ per le 20). Calcola anche, a costo zero, il punteggio
  T e B sulla domanda intera, solo per descrivere la concordanza.
- Un filtro sulla coppia conta giusto se la coppia contiene il bando del
  fatto. Per le 20 vere il bando giusto si legge a mano dalla domanda, con
  i casi dubbi elencati.
- Regola di chiusura: zero filtri sul bando sbagliato, sulle 167. **Uno solo
  e il filtro resta spento**; il caso va a chi mantiene il progetto.
  Riportati senza soglia: quota dei filtrati, fatti trovati con il filtro
  dell'app (147 del controllo), quante volte il parametro è di una parola
  sola (decisione 11).
- Giri: 0,5 più il lancio.
- (30/11/2026) Corretta dalla 13.8 (filtro sui gemelli spento) e dalla
  13.9 (regole scritte prima del lancio). Esito nella 13.10; seconda corsa
  preparata nella 13.11.

**2.4 Chiusura**: come la sezione 8; in più la decisione sulla parola sola
(decisione 11), con il numero della 2.3. Giri: 0,5.

### 13.2 Stima dei giri

| sotto-fermata | giri | rischio |
|---|---|---|
| 2.0 | fatta (1, più il giro della sezione 12) | — |
| 2.1 | 1,5-2 | medio: `trova_bandi` si tocca, gli insiemi devono restare identici; i gemelli sono una funzione nuova |
| 2.2 | 1-1,5 | medio: l'identità è attesa senza sorprese, la coppia è un percorso nuovo e può non passare |
| 2.3 | 0,5 più il lancio | **alto**: un solo filtro sbagliato tiene il filtro spento (decisione 12); il rischio dei Pmi scende con la coppia, resta quello delle parole comuni passate come nome |
| 2.4 | 0,5 | basso |
| totale da qui | 3,5-4,5 | in tutto, con la 2.0: 4,5-5,5, come la 12.6; la sezione 8 dava 3,5-4,5 in tutto, senza la coppia |

### 13.3 Idee di chi mantiene il progetto (28/11/2026)

- (28/11/2026) **Famiglie di bandi.** Al caricamento il codice riconosce i
  bandi quasi uguali (gemelli ed edizioni dello stesso bando in anni
  diversi) ed estrae le parole per cui differiscono. In questa fermata
  entra solo come filtro sulla coppia (decisioni 1 e 6, sotto-fermata
  2.1): `gemelli_per_titolo` è il primo pezzo, calcolato sui titoli al
  momento della domanda e non al caricamento, e senza le parole delle
  differenze. Le edizioni in anni diversi ricadono nella stessa regola:
  se la regola stretta ne trova due, nessun filtro, come oggi; se ne trova
  una e l'altra ha il titolo simile, il filtro è sulla coppia. Le altre
  parti dell'idea stanno nella tappa 7 (`docs/piano-19e.md`) e in coda
  (`docs/coda.md`, "In coda").

### 13.4 Correzioni del 30/11/2026

Decise da chi mantiene il progetto il 30/11/2026, sulla proposta fatta
prima di scrivere il codice della 2.1. Dove la 13.1 dice altro, valgono
queste.

1. **La 2.1 non è collegata alla ricerca.** `recupera_nel_bando`, il ramo
   di `prepara` dietro `FILTRO_PER_BANDO` e la R2 passano alla 2.2, dove
   nasce anche la ricerca sulla coppia (`cerca_nei_bandi`). Motivo: con la
   coppia decisa il 28/11, `recupera_nel_bando` scritto ora saprebbe
   filtrare su un bando solo e andrebbe riaperto nella 2.2; senza
   collegamento `prepara` non cambia, e la R2 confronterebbe due
   esecuzioni dello stesso codice. Nella 2.1 restano la funzione che decide
   (`bando_del_filtro`), il campo `bando_per_nome`, i gemelli e i bandi con
   avvisi del motore, con i loro test.
2. **`gemelli_per_titolo(conn, id_bando)`, senza `con_avvisi`**: dà i
   gemelli con e senza avvisi; il controllo sugli avvisi sta in
   `bando_del_filtro`. Se la funzione tenesse solo i gemelli con avvisi,
   un gemello senza avvisi sparirebbe e si filtrerebbe sul bando da solo,
   il caso che la decisione 13 vieta.
3. **Soglia in `src/config.py`**: `SOGLIA_GEMELLI = Fraction(7, 10)`, una
   frazione esatta.
4. **Somiglianza dei titoli: il massimo delle due direzioni** di
   `_quota_parole` (`quota_titoli` in
   `src/database/interrogazioni_bandi.py`), simmetrica per costruzione. È il
   calcolo che riproduce i valori della decisione 6: i due Pmi a 0,70 in
   una direzione (0,636 nell'altra), Cultura e Sport a 0,75 in tutte e
   due. **I due Pmi stanno a 7/10, esattamente sulla soglia**: basta una
   parola cambiata in uno dei due titoli perché non siano più gemelli. Un
   test fissa che oggi lo sono; un altro che il confronto non dipende da
   un arrotondamento (quota e soglia sono frazioni esatte: con 0,1 × 7 in
   virgola mobile, 0,7000000000000001, i Pmi resterebbero fuori).
5. **Famiglie di tre o più**: il filtro è sul bando trovato più i suoi
   gemelli diretti, solo se tutti hanno avvisi. La relazione non è
   transitiva: se A è gemello di B e B di C, ma A non di C, cercando A si
   filtra su {A, B}, cercando B su {A, B, C}, cercando C su {B, C}. Il
   filtro tiene sempre il bando trovato e i suoi vicini diretti, mai i
   vicini dei vicini; se uno dei gemelli diretti non ha avvisi, nessun
   filtro (cercando B con C senza avvisi: nessun filtro; cercando A: {A,
   B}). Oggi tra i bandi con avvisi non ci sono famiglie di tre.
6. **`mercati-rionali-2026` non filtra più**: la 2.0 contava i 13 bandi con
   frammenti, la 2.1 i 12 con avvisi (decisione 2). È la differenza attesa
   della misura c.

### 13.5 Stato della 2.1 (30/11/2026)

Codice scritto, misure fatte, in attesa del commit. Nessuna chiamata al
modello di linguaggio, nessuna rete, nessun Postgres; Chroma non aperto
(bandi con avvisi da `..\dati-grezzi\prova\19d\v0\frammenti.json`, uguale
al Chroma vero); lo script di misura non toccato (impronta
`216d67cc8abc`).

**Cosa è cambiato.**
- `src/database/interrogazioni_bandi.py`: `trova_bandi_con_passo` (i tre
  passi del titolo, con il passo), di cui `trova_bandi` è l'involucro;
  `quota_titoli` e `gemelli_per_titolo`; `dettaglio_bando` riempie
  `bando_per_nome` con la regola stretta (un solo bando, da un passo del
  titolo, natura "bando", senza il blocco dei candidati della tappa 6a).
- `src/database/modelli.py`: `Risultato.bando_per_nome`, vuoto di default.
  I JSON salvati dalla prova dell'insieme lo avranno in più; quelli di
  prima si rileggono come prima.
- `src/chains/rag.py`: `bando_del_filtro(esiti, con_avvisi, gemelli_di)`,
  che nessuno chiama.
- `src/recupero_documenti.py`: `bandi_con_avvisi(metadati)`, con
  `e_frammento_di_avviso`, mai `id_bando` da solo. `src/motore.py`:
  `Motore.bandi_con_avvisi`, calcolato una volta al caricamento. Così
  `bando_del_filtro` non apre l'archivio a ogni domanda: riceve l'insieme.
- `src/config.py`: `FILTRO_PER_BANDO = False`, `SOGLIA_GEMELLI`.
- `tests/test_filtro_bando.py`: 29 test nuovi, ciascuno visto fallire con
  22 mutazioni del codice che proteggono
  (`..\dati-grezzi\prova\19e\fermata-2\mutazioni_2_1.py` e
  `mutazioni_2_1_uscita.txt`).

**Misure** (`..\dati-grezzi\prova\19e\fermata-2\filtro_2_1.py`, uscita in
`filtro_2_1_uscita.txt`; il "prima" in `filtro_2_1_prima.json`, salvato
con il codice di prima).

a) Testo, fonti, `trovato`, voci e "da approfondire" di `dettaglio_bando`
sui quattro insiemi (116 titoli, 36 parole, 12 parametri, 40 parole della
strada C), con la data fissata al 28/11 e al 30/11/2026: **zero
differenze** su 408 righe. `bando_per_nome`, ristretto ai 13 bandi con
frammenti della 2.0, è uguale al filtro stretto della 2.0 in tutte le
righe.

b) Coppie con quota almeno 0,6 sui 116 bandi: 17 gemelli (da 0,7 in su) e
18 sotto soglia (tra 0,6 e 0,7). Tra i bandi con avvisi i gemelli sono le
due coppie della decisione 6; nessuna coppia di gemelli ha un solo bando
con avvisi. Elenco intero in `filtro_2_1_uscita.txt`; giudizio coppia per
coppia in `docs/coda.md`, "Fermata 2 del 19e, sotto-fermata 2.1".

c) Su cosa filtrerebbe `bando_del_filtro`, contro la misura b della 2.0:

| insieme | 2.0, regola stretta | 2.1 | differenze |
|---|---|---|---|
| 116 titoli | 13 | 12 | 5: i due Pmi, Cultura e Sport filtrano sulla coppia invece che sul bando solo; i mercati rionali non filtrano (decisione 2) |
| 36 parole comuni | 2 | 2 | 0 ("strada", "strade" sul fondo strade, che non ha gemelli) |
| 12 parametri salvati | 7 | 7 | 0 (parcheggi e fondo strade, senza gemelli) |
| 40 parole della strada C | 2 | 2 | 0 |

Il gemello cambia l'esito in 4 casi, tutti tra i 116 titoli: i titoli dei
due Pmi e di Cultura e Sport. Nessuno dei parametri salvati né delle
parole tocca un bando con gemelli.

**Regola di chiusura della 2.1** (13.1, con la 13.4): insiemi identici
(sì), `bando_per_nome` uguale alla 2.0 (sì), elenco delle coppie tra i
bandi con avvisi uguale alla decisione 6 (sì), test nuovi visti fallire
senza il pezzo che proteggono (sì), ruff con le 11 segnalazioni note e
pytest con 2126 passati (2097 più 29), 3 deselected, 2 xfailed. La R2 è
nella 2.2 (13.4, correzione 1).

### 13.6 Regole della 2.2, scritte prima delle misure (30/11/2026, ore 09:03)

Scritte prima di qualunque misura della 2.2 e prima del codice. La metà di
taratura decide; la metà di controllo è spesa e si riporta solo come
descrizione, dopo la decisione.

- **R2, interruttori spenti** (`ORDINE_C_LR` e `FILTRO_PER_BANDO`
  spenti): sulle 22 domande del 24/11/2026, con la catena dell'app (router
  fisso, modello finto, data fissata al 24/11/2026), contesto, documenti,
  origini, recupero e dati identici. Il codice di prima è quello
  dell'ultimo commit (`git archive HEAD`, quindi prima della 2.1 e della
  2.2 insieme), eseguito due volte; il codice nuovo una volta. Una
  differenza è ammessa solo se compare già tra le due esecuzioni del
  codice di prima.
- **Identità in B per i bandi senza gemelli**: con i due interruttori
  accesi e il bando del fatto dato come bando trovato, `recupera_nel_bando`
  dell'app (titolo da SQLite, motore dall'archivio Chroma in copia più il
  file dei contesti) dà l'ordine intero dei candidati riordinati identico,
  posto per posto, a `ordine_B` del riferimento
  (`..\dati-grezzi\prova\19e\fermata-1\riferimenti\ordini_riferimento.json`,
  impronta
  `f6c038498092a9a1246132c515801114522fcc3a8238055371b28815bd3420a9`), per
  tutte le domande il cui bando non ha gemelli, sulle quattro serie. 100%,
  o non chiude.
- **La coppia** (decisa da chi mantiene il progetto il 30/11/2026, prima
  di qualunque numero): sui fatti della metà di taratura dei quattro bandi
  gemelli (i due Pmi, Cultura, Sport), fatti trovati a k=10 in tre modi:
  ricerca generale (A, `ordine_A` del riferimento), bando solo (B,
  `ordine_B` del riferimento), coppia (`recupera_nel_bando` sul bando del
  fatto e il suo gemello). Trovato come nella sezione 12.3, misura c
  (`trovato_in` dello script di misura sui file giusti del fatto). **La
  coppia si adotta se coppia ≥ A + (B − A) / 2.** Se no, sui gemelli non si
  filtra affatto e si cerca in tutto. I tre numeri anche a k=15 e separati
  per coppia di bandi, senza che entrino nella regola. La regola non ha
  correzioni: dà un esito, qualunque sia. Poi, a decisione presa, gli
  stessi numeri sulla metà di controllo, come descrizione.
- **Conteggio, senza soglia**: nei CSV salvati del controllo (c-LR, righe
  "tutte", k=10), quanti fatti sono trovati in A e non in B, e di quali
  bandi (decisione 8).
- **Attraverso la catena, modalità veloce**: i due interruttori accesi,
  router fisso che chiama `dettaglio_bando` con l'id del bando del fatto,
  modello finto, data fissata; sulle 49 domande a mano del controllo, per i
  bandi senza gemelli i documenti dati al modello sono i primi 10 di B del
  riferimento, nello stesso ordine; per i bandi gemelli il filtro è sulla
  coppia (descrizione). Scarto dei voti contro `identita.json` della 1.2
  riportato, tolleranza in locale zero alla sesta cifra.
- Se una misura di identità non chiude: differenze una per una con la
  causa, correzione, test che fallisce senza; al massimo due giri, poi ci
  si ferma. Nessuna regola si allenta.

**Decisione della coppia (30/11/2026, ore 09:46)**, con la regola della
13.6 sui 72 fatti della taratura dei quattro bandi gemelli, k=10: A 51, B
63, coppia 57; soglia A + (B − A) / 2 = 57. **57 ≥ 57: la coppia si
adotta**, esattamente sul limite (un fatto in meno e non sarebbe passata).
Scritta prima di lanciare la parte di controllo. Da dichiarare: la
modalità veloce sulle 49 a mano del controllo, lanciata alle 09:19 per
provare lo script dell'identità, ha calcolato e stampato anche i numeri
della coppia su quei 19 fatti del controllo, prima di questa decisione.
Errore di chi ha scritto lo script (la coppia andava calcolata solo nella
parte di taratura); la regola è meccanica e senza correzioni, quindi quei
numeri non potevano cambiarne l'esito, ma l'ordine "taratura, decisione,
controllo" per quei 19 fatti non è stato rispettato.

### 13.7 Stato della 2.2 (30/11/2026)

Codice scritto, misure fatte, in attesa del commit (unico con la 2.1, per
decisione di chi mantiene il progetto). Nessuna chiamata al modello di
linguaggio, nessuna rete, nessun Postgres; Chroma vero mai aperto (copie,
impronte uguali al riferimento del 28/11 all'inizio e alla fine di ogni
esecuzione); script di misura `216d67cc8abc` prima e dopo. Alla fine
`ORDINE_C_LR` e `FILTRO_PER_BANDO` restano `False`. Zero giri di
correzione. Regole scritte alle 09:03 (13.6), prima misura alle 09:17.

**Cosa è cambiato.**
- `src/motore.py`: `Motore.cerca_nei_bandi(domanda, id_bandi, k)`, la
  ricerca ristretta a un insieme di bandi; `cerca_nel_bando` non è
  toccata, e con un bando solo le due danno gli stessi risultati (test).
- `src/chains/rag.py`: `recupera_nel_bando` (domanda normalizzata e
  ripulita dalle parole dei titoli dell'insieme, `cerca_nei_bandi` con 30
  candidati, riordino sulla domanda ripulita, origini con "bando: "
  davanti), `bandi_da_filtrare` (i bandi con avvisi dal motore, i gemelli
  da SQLite), `titoli_dei_bandi` (titoli da SQLite). In `prepara`: con
  `FILTRO_PER_BANDO` e un riordino, cioè con `ORDINE_C_LR` acceso e un
  motore, se c'è un filtro si cerca nel bando o nella coppia; altrimenti il
  percorso di prima. Vicini dopo, com'erano. Nell'esito la voce
  `filtro_bando` (gli id, o `None`). `FILTRO_PER_BANDO` acceso senza
  ordine c-LR: nessun effetto, e una riga nel registro alla costruzione
  della catena (decisione 4); `app/app.py` non cambia.
- `tests/test_filtro_bando.py`: 25 test nuovi, ciascuno visto fallire con
  18 mutazioni del codice che proteggono
  (`..\dati-grezzi\prova\19e\fermata-2\mutazioni_2_2.py` e uscita
  accanto). Una mutazione (pari merito della ricerca per significato
  senza l'id) non faceva fallire nessun test: aggiunto il test con i
  vettori tutti uguali, prima delle misure.

**Misure** (script e registri in `..\dati-grezzi\prova\19e\fermata-2\`).

| misura | esito |
|---|---|
| R2, interruttori spenti (`r2\`) | 22 su 22 identiche in contesto, documenti, origini, recupero e dati; nessuna differenza nemmeno tra le due esecuzioni del codice di prima (ultimo commit, `acdae23`, quindi 2.1 e 2.2 insieme). `src.motore` non importato. **Rispettata** |
| identità in B, bandi senza gemelli (`identita_filtro.py`) | taratura fogli 61/61, a mano 56/56; controllo fogli 62/62, a mano 30/30: **209 su 209**, scarto dei voti contro la 1.2 0,0. **Chiusa** |
| catena, modalità veloce (`catena_filtro.py`) | 49 a mano del controllo: per i 30 fatti dei bandi senza gemelli i documenti dati al modello sono i primi 10 di B, nello stesso ordine, 30 su 30; scarto dei voti 0,0; per i 19 dei gemelli il filtro è sulla coppia (Pmi, o Cultura e Sport) |
| coppia, taratura (regola) | 72 fatti, k=10: A 51, B 63, coppia 57; soglia 57: **adottata**, sul limite |
| conteggio "A sì, B no" (`a_si_b_no.py`) | controllo fogli 6 (Pmi EU-Blending 2, Pmi 50 mila 1, educazione musicale 1, Cultura 1, apistici 1), a mano 0; "B sì, A no" 12 e 4 |

**La coppia, per serie e per coppia di bandi** (trovati; i numeri della
taratura decidono, quelli del controllo sono descrizione):

| serie | fatti | k=10 A / B / coppia | k=15 A / B / coppia |
|---|---|---|---|
| taratura fogli | 36 | 27 / 32 / 28 | 27 / 32 / 30 |
| taratura a mano | 36 | 24 / 31 / 29 | 26 / 31 / 30 |
| **taratura** | **72** | **51 / 63 / 57** | 53 / 63 / 60 |
| — Pmi | 42 | 30 / 38 / 33 | 31 / 38 / 36 |
| — Cultura e Sport | 30 | 21 / 25 / 24 | 22 / 25 / 24 |
| controllo fogli | 36 | 29 / 28 / 23 | 30 / 30 / 29 |
| controllo a mano | 19 | 15 / 17 / 16 | 16 / 17 / 16 |
| **controllo** | **55** | **44 / 45 / 39** | 46 / 47 / 45 |
| — Pmi | 30 | 21 / 22 / 18 | 23 / 23 / 22 |
| — Cultura e Sport | 25 | 23 / 23 / 21 | 23 / 24 / 23 |

**Da sapere per la 2.3, senza cambiare la decisione.** Sul controllo la
coppia trova meno fatti sia di A sia di B a k=10 (39 contro 44 e 45): il
guadagno di B su A che la coppia doveva conservare a metà, sul controllo,
quasi non c'è (+1), e la coppia perde 5 fatti rispetto alla ricerca
generale. A k=15 la distanza si chiude quasi (45 contro 46 e 47). La
regola ha dato il suo esito e non ha correzioni; la 2.3 misura i fatti
trovati con il filtro dell'app sul controllo e li vedrà. Il "57 ≥ 57"
della taratura e il controllo insieme dicono che la coppia è un margine
sottile, non un guadagno sicuro.

Tempi: R2 3 esecuzioni in 98 s; identità veloce 335 s; taratura 1262 s;
controllo 869 s; catena 24 s di avvio più 49 domande (riordino mediana
6,0 s), fine alle 10:06.

### 13.8 Decisione sui gemelli (30/11/2026)

Decisione di chi mantiene il progetto del 30/11/2026, presa dopo l'esito
della 2.2 (13.7), con le sue parole:

"La regola della coppia è stata rispettata sulla taratura con margine zero
(57 contro una soglia di 57). Sul controllo, guardato come descrizione, la
coppia trova 39 fatti contro i 44 della ricerca generale; sommando le due
metà fa 96 contro 95, mentre il bando solo fa 108. La regola non si ritocca.
Chi mantiene il progetto decide comunque, nella direzione prudente e dopo
aver visto anche il controllo, di non accendere il filtro sui gemelli: il
filtro agisce solo sui bandi senza gemelli, dove l'identità con la misura è
piena. Sui gemelli si cerca in tutto l'archivio fino alla tappa 7, quando
l'utente sceglierà il bando e si filtrerà sul bando solo."

**Cosa è cambiato nel codice.**
- `src/config.py`: `FILTRO_SUI_GEMELLI = False`.
- `src/chains/rag.py`: `bando_del_filtro` ha l'argomento `sui_gemelli`
  (falso di default): falso, un bando trovato che ha un gemello per titolo
  non dà nessun filtro, e si cerca in tutto come senza filtro (percorso
  c-LR di `recupera_riordinati`, cioè A). Il codice della coppia resta e
  torna attivo solo con l'interruttore acceso. `bandi_da_filtrare` passa
  `FILTRO_SUI_GEMELLI`.
- `tests/test_filtro_bando.py`: 5 test nuovi (interruttore spento; gemelli
  senza filtro a interruttore spento; senza gemelli l'interruttore non
  cambia il filtro; i due Pmi e Cultura e Sport senza filtro, con i titoli
  veri; nella catena, con il filtro per bando acceso e i gemelli spenti, un
  gemello cerca in tutto), visti fallire con 6 mutazioni
  (`..\dati-grezzi\prova\19e\fermata-2\mutazioni_gemelli.py` e uscita
  accanto). 5 test esistenti sulla coppia adattati perché accendano
  l'interruttore (autorizzato nella consegna del 30/11/2026):
  `test_bando_con_gemello_tutti_e_due_con_avvisi_filtra_sulla_coppia`,
  `test_gemello_senza_avvisi_nessun_filtro`,
  `test_gemelli_non_transitivi_solo_quelli_diretti`,
  `test_i_pmi_filtrano_sulla_coppia` (in tutti `sui_gemelli=True` nella
  chiamata a `bando_del_filtro`, asserzioni uguali) e
  `test_filtro_acceso_su_un_gemello_cerca_nella_coppia` (`gemelli=True`
  nella catena finta, che ha l'argomento nuovo `gemelli`, falso di
  default).

**Misure** (senza modello di linguaggio, Chroma vero mai aperto, impronte
uguali al riferimento del 28/11 all'inizio e alla fine; script e registri
in `..\dati-grezzi\prova\19e\fermata-2\`).

| misura | esito |
|---|---|
| R2, interruttori spenti (`r2_gemelli\`, copia degli script della 2.2) | 22 su 22 identiche in contesto, documenti, origini, recupero e dati, contro l'ultimo commit (`bb570aa`) eseguito due volte, senza differenze nemmeno tra le due; `src.motore` non importato. **Rispettata** |
| catena, modalità veloce (`catena_gemelli.py`) | 49 a mano del controllo, `ORDINE_C_LR` e `FILTRO_PER_BANDO` accesi, `FILTRO_SUI_GEMELLI` spento: 30 fatti dei bandi senza gemelli con i primi 10 di B e 19 dei gemelli, senza filtro, con i primi 10 di A, nello stesso ordine; scarto dei voti contro la 1.2 0,0 in A e in B. **49 su 49** |

Chi è gemello, nella modalità veloce, si decide da SQLite
(`gemelli_per_titolo`), non dall'esito della catena: i due Pmi, Cultura e
Sport.

### 13.9 Regole della 2.3, scritte prima del lancio (30/11/2026)

Sostituiscono, dove differiscono, la sezione 5 e la 13.1. Scritte prima di
qualunque chiamata al modello; gli script sono stati provati solo con un
router finto.

- **Cosa si misura.** Il router dell'app, una chiamata per domanda, sulle
  98 domande dei fogli e le 49 a mano della metà di controllo e sulle 20
  domande vere del 25/11/2026
  (`..\dati-grezzi\prova\risposte-vere\2026-11-25\20_domande_rag.docx`, i
  paragrafi che cominciano con "# "). Data fissata al 25/11/2026, tetto 2
  $. Il filtro misurato è quello dell'app con `FILTRO_SUI_GEMELLI` spento
  (13.8); quello sulla coppia si riporta solo come descrizione.
- **Regola.** Zero filtri su un bando diverso da quello del fatto, sulle
  147 del controllo. **Uno solo e il filtro resta spento**, e il caso si
  porta a chi mantiene il progetto.
- **Riportati senza soglia**: la quota delle domande filtrate, per insieme
  e per bando; quante volte il parametro di `dettaglio_bando` è una sola
  parola significativa e se la domanda filtra (decisione 11); errori del
  router, risposte non interpretabili, `documenti=false`.
- **Fatti trovati a k=10, come descrizione**, accanto ad A e a B del
  riferimento: con un filtro, `recupera_nel_bando` dell'app (riordinatore
  vero, Chroma in copia); senza filtro, l'ordine di A del riferimento (la
  catena senza filtro lo dà identico: 13.8, modalità veloce); con
  `documenti=false` il fatto conta non trovato. Prova di partenza sul
  router finto: A 109 e B 119 sulle 147, come il riferimento; i 34 filtri
  finti sul bando del fatto danno esattamente i primi 10 di B.
- **Le 20 domande vere** non hanno un bando del fatto: l'elenco dei filtri
  (domanda, testo cercato, passo, bando del filtro) si legge a mano, e un
  filtro che chi legge giudica sbagliato vale come un filtro sbagliato del
  controllo.
- **Non si calcola** il punteggio T e B sulla domanda intera previsto dalla
  13.1 come descrizione: la consegna del 30/11/2026 non lo chiede. Si può
  aggiungere dopo il lancio allo script dei conti, a costo zero, sulle
  decisioni salvate.

**Script** (fuori dal repository, in `..\dati-grezzi\prova\19e\fermata-2\`):
- `router_filtro.py`: chiama il modello solo per il router (`decidi` con il
  profilo dell'ente e lo stato dell'archivio, come l'app), poi
  `esegui_interrogazioni` su una copia di SQLite; salva per domanda le
  interrogazioni con i parametri, l'esito di ogni `dettaglio_bando` (testo
  cercato, passo, bandi trovati, `trovato`, `bando_per_nome`, parole
  significative), il filtro dell'app, quello sulla coppia, se il bando
  trovato ha un gemello e l'esito contro il bando del fatto. Commit, modello
  e impronta delle istruzioni del router in `meta.json`. Opzioni `--data`,
  `--stima`, `--tetto-dollari` (senza, non chiama il modello), `--finto`.
  Si rifiuta di partire con modifiche non salvate (tranne con `--finto`) e
  se la cartella di uscita esiste.
- `router_filtro_conti.py`: senza modello, legge le decisioni e fa i conti
  delle regole qui sopra.

**Costo stimato** (`--stima`, 30/11/2026): con le medie per chiamata del
router misurate sui lotti 1-3 (546 chiamate: 2.652 token in ingresso, 106
in uscita) **1,06 $** per le 167 domande; dalla lunghezza dei messaggi 0,79
$ con 80 token in uscita e 1,49 $ con 500; 4,07 $ al massimo dei token del
router (2048), caso in cui il tetto ferma la corsa prima di 2 $.

**Comando**, dalla cartella del progetto, **dopo il commit** (con modifiche
non salvate lo script si rifiuta, e il commit registrato in `meta.json`
deve essere quello con `FILTRO_SUI_GEMELLI`):

```
.venv\Scripts\python.exe -X utf8 ..\dati-grezzi\prova\19e\fermata-2\router_filtro.py --data 2026-11-25 --tetto-dollari 2
```

Poi, senza modello:

```
.venv\Scripts\python.exe -X utf8 ..\dati-grezzi\prova\19e\fermata-2\router_filtro_conti.py --cartella ..\dati-grezzi\prova\19e\fermata-2\router_2026-11-25 --copia <cartella temporanea vuota>
```

**Stato (30/11/2026)**: decisione sui gemelli nel codice e misurata
(13.8); 2.3 preparata e non lanciata. Il lancio spetta a chi mantiene il
progetto. (30/11/2026) Lanciata: esito nella 13.10.

### 13.10 Esito della 2.3 (30/11/2026)

Lanciata da chi mantiene il progetto il 30/11/2026 alle 11:01, dopo il
commit `9ae499b` (quello con `FILTRO_SUI_GEMELLI`): 167 domande su 167,
1,043 $, uscita in `..\dati-grezzi\prova\19e\fermata-2\router_2026-11-25\`.
Conti con `router_filtro_conti.py` (`conti.json` nella stessa cartella);
lettura, senza modello, con `router_2_3_lettura.py` e uscita accanto
(`router_2_3_lettura_uscita.txt`). Qui solo identificativi e conteggi
delle domande del controllo.

**Meta.** Commit, modello (`claude-sonnet-5`, quello di `MODEL_NAME`; lo
script non salva il modello dichiarato dalla risposta), data fissata
(2026-11-25), impronta delle istruzioni del router (`fdfc4e1a9dcc`), del
repertorio, dello stato dell'archivio e dello script uguali a quelle
ricalcolate sul codice di oggi. Nessuna modifica non salvata, nessun
errore, 167 `end_turn`, uscita massima 313 token. Durata 3 minuti e 24
secondi. Niente che non torni. L'uscita a schermo dei conti non è stata
salvata: i numeri sono quelli di `conti.json`.

**Regola: rispettata.** Zero filtri su un bando diverso da quello del
fatto sulle 147 del controllo; sulle 20 vere, 3 filtri, letti a mano e
giudicati giusti (sotto). Il filtro dell'app (`FILTRO_PER_BANDO` con i
gemelli spenti) passa la 2.3.

**Le 147 del controllo.**

| | domande |
|---|---|
| con `dettaglio_bando` (una chiamata ciascuna; mai due) | 140 |
| con `bando_per_nome` | 98 |
| **filtrano**, tutte sul bando del fatto | **58** (fogli 35 su 98, a mano 23 su 49: 39%) |
| non filtrano: il bando trovato ha un gemello, Pmi | 15 (tutte del Pmi EU-Blending) |
| non filtrano: il bando trovato ha un gemello, Cultura e Sport | 25 (Cultura 12, Sport 13) |
| non filtrano: bando trovato senza avvisi | 0 |
| non filtrano: due o tre bandi trovati | 1 (risorse genetiche agrarie e forestali) |
| non filtrano: il testo cercato non trova nessun titolo | 41 |
| senza `dettaglio_bando` (6 senza interrogazioni, 1 con `bandi_per_beneficiario`) | 7 |

- Filtri per bando: progetti sui dati 14, risorse genetiche 14, parcheggi
  9, educazione musicale 9, Punti Digitale Facile 6, fondo strade 6.
- **Sui gemelli il bando trovato per nome è sempre quello del fatto**:
  Pmi 15 su 15, Cultura e Sport 25 su 25. Con il filtro sul bando solo
  sarebbero stati 40 filtri giusti; la coppia li contiene tutti.
- **Nessun titolo trovato, 41**: apistici 19 su 19, Pmi 50 mila 15 su 15,
  educazione musicale 3, Punti Digitale Facile 3, progetti sui dati 1. Il
  router descrive il bando con parole che non sono nel titolo; per il Pmi
  50 mila e per gli apistici il filtro non scatta mai. Tre casi di Punti
  Digitale Facile sono il limite delle parole simili: "punto" e "punti"
  non hanno le stesse 5 lettere iniziali.
- `documenti=false`: 0 nel controllo, 9 nelle vere.

**Fatti trovati a k=10** (come descrizione): A 109, B 119, **app 115**. I
58 filtrati danno i primi 10 di B posto per posto (58 su 58).
- **+6 su A** è un saldo: 7 fatti guadagnati (parcheggi 2, progetti sui
  dati 3, risorse genetiche 1, educazione musicale 1), tutti filtrati sul
  bando giusto, dove B trova e A no; 1 perso (educazione musicale), il
  caso "A sì, B no" della 2.2 che il filtro porta nell'app.
- **−4 su B** è un saldo: 9 persi, tutti di domande non filtrate (gemelli
  3: Cultura 1, Pmi EU-Blending 2; nessun titolo trovato 4: Pmi 50 mila 2,
  Punti Digitale Facile 1, apistici 1; senza `dettaglio_bando` 2: Punti
  Digitale Facile 1, progetti sui dati 1); 5 ripresi, dove A trova e B no
  (gemelli 3: Cultura 1, Pmi EU-Blending 2; nessun titolo 2: Pmi 50 mila
  1, apistici 1). **Per causa: gemelli 0, nessun titolo −2, senza
  `dettaglio_bando` −2.** Sul controllo, spegnere il filtro sui gemelli
  non è costato fatti; quello che manca per arrivare a B dipende da come il
  router nomina il bando.
- **115 su 147 è il primo numero dell'app con il router che sceglie da
  solo**, con i gemelli senza filtro. Vale per il recupero (il fatto è tra
  i primi 10 frammenti dati al modello), non per la qualità delle risposte,
  che non sono state generate né lette.

**Parola sola** (decisione 11): 17 chiamate di `dettaglio_bando` su 149
hanno una sola parola significativa.

| parola | volte | passo | bando | filtra |
|---|---|---|---|---|
| "parcheggi" | 4 (controllo) | testo intero | parcheggi | sì, giusto (4) |
| "dati" | 4 (controllo) | testo intero | progetti sui dati | sì, giusto (4) |
| "apicoltori" | 3 (controllo) | nessuno | — | no |
| "apisti" | 2 (controllo) | nessuno | — | no |
| "mila" ("50 mila", V06) | 1 (vere) | testo intero | Pmi 50 mila, giusto | no: gemello |
| "cloud" (V07) | 1 (vere) | testo intero | bando cloud, giusto | no: senza avvisi |
| "musica" (V10) | 1 (vere) | testo intero | Tax Credit musica 2025, **sbagliato** | no: scaduto, blocco della 6a |
| "miele" (V16) | 1 (vere) | nessuno | — | no |

Otto filtri di una parola, tutti giusti; due dei fatti guadagnati su A
vengono da lì (un "parcheggi" e un "dati"). Il caso pericoloso è "musica":
una parola sola trova un solo titolo per intero, ed è il bando sbagliato
(la banda chiede dell'educazione musicale di base). Non filtra solo perché
quel bando è scaduto e senza avvisi: la stessa fortuna della sezione 2.
(30/11/2026, correzione) Detto meglio: `bando_per_nome` è vuoto per la
condizione "senza il blocco dei candidati non scaduti della tappa 6a" della
regola stretta. Il Tax Credit musica 2025 (`incentivi-7908`) è di natura
"bando", unico, trovato a testo intero; è scaduto (28/02/2026), e per questo
`_con_candidati_aperti` aggiunge il blocco dei candidati non scaduti, che
contiene proprio il bando giusto (educazione musicale di base, "musica" nel
bando "musicale"). Con il blocco, il bando non è "per nome". La scadenza da
sola non basta: per la decisione 5 un bando scaduto filtra se non ci sono
candidati aperti. La mancanza di avvisi è una seconda condizione,
indipendente, che lo escluderebbe comunque. Verificato con
`dettaglio_bando(conn, "musica")` su una copia di SQLite, data fissata al
25/11/2026; la seconda corsa dà lo stesso esito (13.14).

**Le 20 domande vere** (V01-V20, in ordine nel documento del 25/11).

| | interrogazioni | testo cercato | bando trovato | filtro | giudizio |
|---|---|---|---|---|---|
| V01 | `bandi_per_beneficiario`, documenti=false | — | — | no | — |
| V02 | `bandi_per_tema` | — | — | no | — |
| V03 | `bandi_aperti_per_ente`, documenti=false | — | — | no | — |
| V04 | `dettaglio_bando` | Cultura Missione Comune | Cultura | no (gemello) | bando giusto |
| V05 | `dettaglio_bando` | Sport Missione Comune | Sport | no (gemello) | bando giusto |
| V06 | `dettaglio_bando` | 50 mila | Pmi 50 mila | no (gemello) | bando giusto |
| V07 | `dettaglio_bando` | cloud | bando cloud (senza avvisi) | no | bando giusto |
| V08, V09 | `bandi_per_beneficiario`, documenti=false | — | — | no | — |
| V10 | `dettaglio_bando` | musica | Tax Credit musica 2025 (scaduto) | no | **bando sbagliato**, non per nome |
| V11 | `dettaglio_bando` | rievocazioni 2027 | rievocazione 2027 | **sì** | **giusto** |
| V12 | `dettaglio_bando` | Punti Digitale Facile | Punti Digitale Facile | **sì** | **giusto** |
| V13, V14 | per tema, per beneficiario, documenti=false | — | — | no | — |
| V15 | `bandi_per_beneficiario` | — | — | no | — |
| V16 | `dettaglio_bando` | miele | nessuno | no | limite noto |
| V17, V18, V20 | per beneficiario o per tema, documenti=false | — | — | no | — |
| V19 | `dettaglio_bando` | Punti Digitale Facile | Punti Digitale Facile | **sì** | **giusto, con un dubbio** |

- V11 e V12: la domanda nomina il bando e chiede di una spesa o di chi può
  partecipare; la risposta sta nell'avviso. Giusti.
- V19: il bando è nominato e il filtro è giusto per la domanda com'è
  scritta (la risposta è probabilmente "no"). Dubbio: chi chiede vuole le
  telecamere, e con il filtro il modello non vede altri bandi che le
  finanziano. È il caso della tappa 7 ("cosa non so") più che del filtro.
- V04, V05, V06: la domanda nomina il bando senza ambiguità ("Cultura
  Missione Comune", "Sport Missione Comune", "il bando sui 50 mila"), il
  router lo passa e il bando trovato è quello giusto; il filtro non scatta
  per i gemelli. Sono i casi della nota del 30/11/2026 sui gemelli
  (`docs/piano-19e.md`, tappa 7).
- V10: il solo errore di bando della corsa, senza filtro per caso (sopra).

**Punteggio T e B sulla domanda intera** (sezione 12.2, soglie del 28/11:
T 0,25, B 0,50), calcolato dopo il lancio a costo zero, come descrizione:
- controllo: T dà il primo giusto in 107 e filtrerebbe in 93 (92 giusti,
  1 sbagliato), come nella 12.3; delle 58 filtrate dall'app, T mette primo
  lo stesso bando in 52 (in zona 1 in 46), B in 51 (in zona 1 in 7);
- vere: T in zona 1 in 6 (V04, V05, V06, V11, V12, V19), sempre sul bando
  che la domanda nomina, e d'accordo con i 3 filtri dell'app; B in zona 1
  in 3: V10 sull'educazione musicale (il bando giusto, dove la ricerca per
  nome ha sbagliato), V20 sulla rievocazione 2027 (pertinente), V18 su
  Cultura con distacco 1 (sbagliato).

### 13.11 Seconda corsa del router: regole scritte prima del lancio (30/11/2026)

Il router non è deterministico (temperatura di default): zero filtri
sbagliati su una corsa sola non bastano. Scritte prima della seconda
corsa, che non è lanciata.

- **Cosa si rifà**: le 149 domande che nella prima corsa hanno scelto
  `dettaglio_bando` (140 del controllo, 91 dei fogli e 49 a mano; 9 vere),
  stesso testo, stessa data fissata (25/11/2026), con `router_filtro.py
  --rifai`. Lo script controlla prima di partire che la prima corsa sia
  vera e finita, che tra il suo commit e quello di oggi `src/` e `app/` non
  siano cambiati, e che le impronte delle istruzioni del router, del
  repertorio, dello stato dell'archivio e i bandi con avvisi siano uguali.
  Uscita in `..\dati-grezzi\prova\19e\fermata-2\router_2026-11-25_seconda\`.
- **Non si rifanno** le 7 del controllo e le 11 vere senza
  `dettaglio_bando`: con le 7 la spesa attesa sale a 0,97 $, e il tetto,
  che tiene da parte il costo massimo di una chiamata (0,026 $), fermerebbe
  probabilmente le ultime domande. Se si vogliono, serve un tetto di 1,05 $
  o una corsa a parte.
- **Regola**: zero filtri dell'app su un bando diverso da quello del fatto
  anche nella seconda corsa, sulle 140 del controllo; per le 9 vere i
  filtri si leggono a mano, e uno giudicato sbagliato vale come un filtro
  sbagliato. **Uno solo e il filtro resta spento**, e il caso si porta a
  chi mantiene il progetto.
- **Riportati senza soglia**: quante domande cambiano interrogazione o
  parametro tra le due corse; quante cambiano filtro (comparsi, spariti,
  cambiati di bando); la parola sola nella seconda corsa. I fatti trovati
  sulle 140, con `router_filtro_conti.py` sulla cartella nuova, solo se
  chi mantiene il progetto lo chiede: non entrano nella regola.
- **Script**: `router_filtro.py` con le opzioni nuove `--rifai`,
  `--per-intero` e `--controlla` (la versione della prima corsa è salvata
  accanto, `router_filtro_prima_corsa.py`, impronta `105606136c4a`);
  `router_filtro_confronto.py`, senza modello, per la regola e i cambi.
  Provati: `--controlla` sulla prima corsa (tutti a posto) e con tre
  errori voluti (corsa finta, data diversa, cartella esistente: rifiuto);
  `--rifai --finto` su 149 domande in una cartella temporanea; il
  confronto della prima corsa con sé stessa (zero cambi, regola
  rispettata) e con la corsa finta (22 filtri sbagliati trovati, regola
  "NO").
- **Costo stimato**: 0,93 $ (le stesse 149 domande nella prima corsa);
  0,70-1,33 $ dalla lunghezza dei messaggi con 80-500 token in uscita.
  **Tetto 1 $**; margine dopo la riserva di una chiamata: 0,04 $.

**Comando**, dalla cartella del progetto, dopo il commit di questi
documenti (con modifiche non salvate lo script si rifiuta):

```
.venv\Scripts\python.exe -X utf8 ..\dati-grezzi\prova\19e\fermata-2\router_filtro.py --data 2026-11-25 --rifai ..\dati-grezzi\prova\19e\fermata-2\router_2026-11-25 --tetto-dollari 1 --controlla
.venv\Scripts\python.exe -X utf8 ..\dati-grezzi\prova\19e\fermata-2\router_filtro.py --data 2026-11-25 --rifai ..\dati-grezzi\prova\19e\fermata-2\router_2026-11-25 --tetto-dollari 1
```

Poi, senza modello:

```
.venv\Scripts\python.exe -X utf8 ..\dati-grezzi\prova\19e\fermata-2\router_filtro_confronto.py --prima ..\dati-grezzi\prova\19e\fermata-2\router_2026-11-25 --seconda ..\dati-grezzi\prova\19e\fermata-2\router_2026-11-25_seconda
```

### 13.12 Sotto-fermata 2.4, la parola sola: proposta (30/11/2026)

Proposta, non decisa e non implementata. Numeri della 13.10: 8 filtri di
una parola nel controllo ("parcheggi" 4, "dati" 4), tutti giusti; nelle
vere un caso di parola sola sul bando sbagliato ("musica"), senza filtro
per caso.

| strada | cosa toglie di giusto (2.3) | cosa toglie di sbagliato (2.3) |
|---|---|---|
| (1) lasciare com'è | niente | niente; "musica" filtrerebbe se quel bando fosse aperto e con avvisi |
| (2) almeno due parole significative | gli 8 filtri, con 2 fatti guadagnati su A (app da 115 a 113) | nessun filtro sbagliato; toglierebbe "musica" |
| (3) parola presente in un solo bando dell'archivio (titolo, testo di SQLite o frammenti; 12.2, misura d, ii) | gli 8: "parcheggi" è nei frammenti di 2 bandi (anche Sport), "dati" di 12 | come la (2) |
| (4) altro: la parola sola, confrontata con le parole simili come nel passo del titolo, deve stare nel titolo di un solo bando | niente: "parcheggi", "dati", "mila", "cloud" stanno ciascuna in un solo titolo | "musica": il testo intero trova solo il Tax Credit, le parole simili tre titoli (anche Sistema Musicale ed educazione musicale) |

**Proposta: la (4)**, se chi mantiene il progetto vuole agire ora;
altrimenti la (1), con il limite scritto. La (2) e la (3) tolgono tutti i
filtri giusti di una parola e nessuno sbagliato. La (4) è stata pensata
dopo aver visto "musica": è un caso solo, delle domande vere, e la regola
si misura su domande nuove (le 116 dei titoli, le 36 parole, i 12
parametri e le 40 della strada C, come nella 2.1), non si giudica sulla
2.3. Il caso "dati" resta: chi scrive "dati" per un altro argomento e
viene preso per un nome. Nella 2.3 il router l'ha passato solo per il
bando dei dati.

### 13.13 Stato della fermata 2 (30/11/2026)

- 2.0, 2.1, 2.2 fatte; decisione sui gemelli (13.8); **2.3 fatta, regola
  rispettata** (13.10).
- Seconda corsa del router preparata e non lanciata (13.11). Se dà un
  filtro sbagliato, il filtro resta spento.
- 2.4: decisione sulla parola sola (13.12), poi chiusura con la roadmap.
  `FILTRO_PER_BANDO`, `FILTRO_SUI_GEMELLI` e `ORDINE_C_LR` restano spenti.
- Numero da citare per il recupero con il router: 115 su 147 a k=10 (A
  109, B 119), gemelli senza filtro.
- (30/11/2026) Seconda corsa lanciata: esito nella 13.14. Parola sola e
  controllo di coerenza misurati nella 13.15 e nella 13.16; stato finale
  nella 13.17.

### 13.14 Esito della seconda corsa del router (30/11/2026)

Lanciata da chi mantiene il progetto il 30/11/2026 dalle 11:37 alle 11:40,
sul commit `b7ffbbc` (rifà la corsa del commit `9ae499b`; tra i due `src/`
e `app/` non cambiano, controllato dallo script): 149 domande su 149,
0,935 $ (le stesse domande nella prima corsa: 0,932 $), uscita in
`..\dati-grezzi\prova\19e\fermata-2\router_2026-11-25_seconda\`. Tetto in
`meta.json` 1,2 $, non 1 $ come scritto nella 13.11: la spesa è rimasta
sotto 1 $, quindi senza effetto. Impronte delle istruzioni del router
(`fdfc4e1a9dcc`), del repertorio, dello stato dell'archivio e i 12 bandi
con avvisi uguali alla prima corsa; nessuna modifica non salvata; 149
`end_turn`, nessun errore. Confronto con `router_filtro_confronto.py`,
eseguito il 30/11/2026 senza modello (l'uscita a schermo non è salvata in
un file; i numeri sotto sono quelli letti).

**Regola: rispettata.** Zero filtri su un bando diverso da quello del
fatto sulle 140 del controllo: 58 giusti (come nella prima), 82 senza
filtro. Sulle 9 vere i filtri sono gli stessi della prima (V11, V12, V19),
riletti e giudicati giusti come nella 13.10.

**Cambi tra le due corse** (senza soglia): nessuna domanda cambia
interrogazione, `documenti` o filtro dell'app (0 comparsi, 0 spariti, 0
cambiati di bando). **14 cambiano parametro** (11 dei fogli, 3 a mano, 0
vere): apistici 6, Pmi 50 mila 5, progetti sui dati 1, Punti Digitale
Facile 1, Sport 1. In 12 delle 14 il testo cercato non trova nessun titolo
né prima né dopo; in Punti Digitale Facile lo trova tutte e due le volte
(stesso filtro). Il filtro sulla coppia (solo descrizione) cambia in un
caso: Sport, trovato per nome nella prima ("sport missione comune") e non
nella seconda.

**Il router descrive lo stesso bando ogni volta in modo diverso.** Nelle
14 il parametro cambia per parole aggiunte o tolte ("PMI piccoli
prestiti", "piccoli prestiti", "piccoli prestiti PMI"; "allevamento api",
"arnia antivarroa", "apistico attrezzature"), quasi mai con le parole del
titolo. In un caso aggiunge una parola che non c'è né nel titolo né nella
domanda: "sport e periferie missione comune" (il titolo è "Bando Sport
Missione Comune 2026"; "Sport e Periferie" è il nome di un altro fondo
nazionale), e il bando per nome si perde. È un dato a sostegno della voce
"elenco dei bandi passato al router" (`docs/coda.md`, esito della 2.3): con
l'id in mano il router non dovrebbe ricostruire il nome a parole. Da
decidere con la tappa 6b.

**Parola sola nella seconda corsa**: le stesse della prima ("parcheggi" 4
e "dati" 4, tutti filtri giusti; "apicoltori" 3 e "apisti" 2, nessun
titolo; nelle vere "mila", "cloud", "musica", "miele" con gli stessi esiti
della prima).

**V10 ("musica")**: in tutte e due le corse il bando trovato è il Tax
Credit musica 2025 e `bando_per_nome` è vuoto per il blocco dei candidati
non scaduti della tappa 6a, non per la scadenza in sé (correzione datata
nella 13.10).

**Due corse, una conclusione**: 0 filtri sbagliati su 287 decisioni del
controllo (147 più 140) e 3 più 3 filtri giusti sulle vere. Il filtro
dell'app sui bandi senza gemelli supera la regola della 2.3 due volte.

### 13.15 La parola sola: regola della 13.12, misura (30/11/2026)

**Scritto prima di misurare (30/11/2026, ore 11:46).**

- **Regola misurata** (la (4) della 13.12). Quando il testo cercato di una
  chiamata di `dettaglio_bando` ha una sola parola significativa (`_parole`
  ne dà una; passo dell'identificativo escluso, dove la regola non si
  applica), il filtro dell'app resta solo se quella parola ha una parola
  simile (`_simili`, come nel passo del titolo) nel titolo di **un solo**
  bando tra tutti i 116 di SQLite, di qualunque natura e stato.
  Altrimenti nessun filtro. Con due o più parole significative il filtro
  non cambia.
- **Insiemi**: i quattro della 2.1 (116 titoli, 36 parole comuni, 12
  parametri salvati, 40 parole della strada C), con il filtro dell'app
  (`bando_del_filtro`, gemelli spenti) e la data fissata al 28/11/2026 come
  nella 2.1, misura c; le due corse della 2.3 (`decisioni.jsonl` delle due
  cartelle, filtro dell'app salvato), controllo e vere.
- **Giusto, sbagliato, dubbio**, fissati ora dai giudizi già scritti: 116
  titoli, il filtro sul bando del titolo è giusto; 12 parametri salvati,
  giusti (sezione 4); 36 e 40 parole, "strada" e "strade" sul fondo strade
  sono **dubbi** (sezione 3: pertinenti, ma parole comuni passate come
  nome); corse della 2.3, giusto se sul bando del fatto, e per le vere il
  giudizio a mano della 13.10.
- **Esito buono**: nessun filtro giusto perso su nessuno dei sei insiemi, e
  almeno un filtro sbagliato o dubbio tolto. Se si perde un filtro giusto,
  l'esito non è buono, qualunque cosa tolga.
- **Riportati senza soglia**: per insieme, quanti filtri restano e quali
  spariscono; tra le parole sole di tutti gli insiemi, quante hanno una
  parola simile in più di un titolo, e quali (con i titoli); come
  descrizione, i `bando_per_nome` di una parola che la regola toglierebbe
  anche dove oggi non c'è filtro (bando senza avvisi o con gemello).
- Script: `..\dati-grezzi\prova\19e\fermata-2\parola_sola.py`, senza
  modello, senza rete, SQLite in sola lettura, Chroma non aperto (bandi con
  avvisi dal file dei frammenti del 19d, come nella 2.1).

**Misura (30/11/2026, ore 11:47)**, uscita in `parola_sola_uscita.txt` accanto
allo script.

| insieme | filtri dell'app | restano con la regola | spariscono |
|---|---|---|---|
| 116 titoli | 8 | 8 | 0 |
| 36 parole comuni | 2 ("strada", "strade") | 2 | 0 |
| 12 parametri salvati | 7 | 7 | 0 |
| 40 parole della strada C | 2 ("strada", "strade") | 2 | 0 |
| prima corsa della 2.3 | 58 del controllo, 3 vere | 61 | 0 |
| seconda corsa della 2.3 | 58 del controllo, 3 vere | 61 | 0 |

(I 116 titoli danno 8 filtri e non 12 come nella 2.1, misura c: oggi i
quattro titoli dei gemelli non filtrano, per la 13.8.)

- **Filtri giusti persi: 0. Filtri sbagliati o dubbi tolti: 0. Esito
  buono: no**, per la seconda condizione. La regola non toglie niente:
  tutte le parole sole che oggi danno un `bando_per_nome` ("parcheggi",
  "dati", "strada", "strade", "mila", "cloud", "giornali"; 7 parole
  distinte) stanno nel titolo di un solo bando. I due dubbi ("strada",
  "strade") restano, perché "strade" e "stradali" sono parole simili di un
  solo titolo.
- **Parole sole che toccano più titoli**: nessuna tra quelle che danno un
  `bando_per_nome`. Tra tutte le parole sole dei quattro insiemi (35
  distinte, con o senza bando trovato): nessun titolo 28, un titolo 4, due
  1 ("neve": le due linee del Bando Neve), tre o più 2 ("assunzione" 3,
  "interessi" 8). Nessuna di queste arriva oggi a un filtro: "neve" trova
  due bandi, le altre nessuno per nome.
- **"musica"** (V10) è l'unico caso noto in cui la regola toglierebbe
  qualcosa: la parola tocca 3 titoli (Tax Credit musica 2025, Sistema
  Musicale 2026, educazione musicale di base). Ma oggi `bando_per_nome` è
  già vuoto (blocco della 6a, 13.14), quindi la regola non cambia nulla
  nemmeno lì; agirebbe se lo stesso caso capitasse con un bando aperto,
  con avvisi e senza candidati aperti.
- In breve: la regola è innocua sui numeri di oggi (non toglie filtri
  giusti) e non ha ancora un caso su cui servire. Non risolve il caso
  "dati" della 13.12 (una parola comune che sta in un solo titolo).
  La decisione è di chi mantiene il progetto.

### 13.16 Controllo di coerenza dopo il filtro: regole e misura (30/11/2026)

Idea di chi mantiene il progetto (30/11/2026): oggi la sicurezza del
filtro sta tutta prima, nel decidere se filtrare; una seconda protezione
starebbe dopo, guardando se i frammenti trovati nel bando c'entrano con la
domanda, e se no tornando alla ricerca in tutto l'archivio. Lo strumento
sono i voti del riordinatore: è il rimedio 2 del 19e (segnale di scarsa
fiducia) applicato al filtro. Solo misura, nessun codice nell'app.

**Domanda**: i voti del riordinatore distinguono il filtro sul bando giusto
dal filtro sul bando sbagliato?

**Regole, scritte prima di misurare (30/11/2026, ore 11:46).**

- **Grandezze**, per ogni domanda e bando del filtro: il voto più alto
  (v1) e la media dei primi tre (m3) tra i candidati riordinati da
  `recupera_nel_bando` (30, o tutti quelli del bando se sono meno; m3 sui
  primi tre, o su quelli che ci sono).
- **Bando giusto**: il bando del fatto, sulle 336 domande della misura
  (taratura 97 fogli e 92 a mano, controllo 98 e 49). I voti non si
  ricalcolano: sono `voti_B` di
  `..\dati-grezzi\prova\19e\fermata-1\identita.json` (sotto-fermata 1.2),
  dopo aver controllato che l'ordine accanto sia `ordine_B` del riferimento
  (`ordini_riferimento.json`, impronta `f6c03849…`). La 2.2 ha mostrato che
  `recupera_nel_bando` dà quegli ordini e quei voti (scarto 0,0) sui bandi
  senza gemelli; per i gemelli `voti_B` è il bando solo, quello su cui si
  filtrerebbe con la tappa 7.
- **Bando sbagliato simulato**, due casi:
  - **lo scambio più plausibile**, per ogni domanda: tra i 12 bandi con
    avvisi, quello con il punteggio B (BM25 per bando, sezione 12.2,
    `Punteggi.b` di `punteggio_bando.py`, sulla domanda intera) più alto
    dopo il bando del fatto; a pari punteggio, il primo per id. Se tutti
    gli altri hanno punteggio zero si prende comunque il primo per id, e
    quante volte succede si riporta;
  - **il gemello**, per le domande dei quattro bandi gemelli (i due Pmi,
    Cultura e Sport): il gemello del bando del fatto. Se coincide con lo
    scambio più plausibile, il caso si conta una volta.
  Per ciascuno, `recupera_nel_bando` dell'app sul bando sbagliato da solo
  (titolo da SQLite, motore dall'archivio Chroma in copia più il file dei
  contesti, riordinatore vero), come farebbe l'app se il router avesse
  trovato quel bando.
- **Regola della soglia, sulla sola metà di taratura**: t è il valore più
  alto tale che almeno il 95% dei 189 casi con il bando giusto abbia v1 ≥
  t (cioè il v1 del 180° caso in ordine decrescente). Sotto t il filtro si
  fermerebbe. Con t, quanti casi con il bando sbagliato (tutti, gemelli
  compresi) hanno v1 < t. **Il segnale è utile se ne ferma almeno l'80%.**
  Poi, a soglia fissata, gli stessi numeri sulla metà di controllo, come
  descrizione: non cambiano né t né l'esito.
- **Riportati senza soglia**: le distribuzioni di v1 e m3 (minimo, quartili,
  massimo) per bando giusto e sbagliato, separate per gemelli e non
  gemelli, su taratura e controllo; i casi in cui il bando sbagliato ha v1
  più alto del bando giusto sulla stessa domanda, con le coppie di bandi.
  La stessa regola calcolata su m3, come descrizione: non decide.
- **Fatti che si perderebbero**: nei casi con il bando giusto e v1 < t,
  l'app tornerebbe alla ricerca generale: fatti trovati a k=10 (come nella
  2.2, `trovato_in` dello script di misura) con B e con A del riferimento,
  persi (B sì, A no) e ripresi (A sì, B no), su taratura e controllo; in
  più sulle 58 domande del controllo filtrate dall'app nella prima corsa
  della 2.3.
- Attesa scritta ora, come ipotesi di chi mantiene il progetto: sui
  gemelli i voti non distinguono, perché i testi dei due bandi si
  assomigliano.
- Script: `..\dati-grezzi\prova\19e\fermata-2\coerenza_filtro.py`, prima
  `--parte taratura` (decide), poi `--parte controllo`. Nessuna rete,
  nessun modello di linguaggio, Chroma vero mai aperto (copia, impronte
  all'inizio e alla fine), SQLite in copia, script di misura
  `216d67cc8abc` controllato. Le venti domande sulle spese non si usano;
  nessun testo di domanda del controllo stampato.

**Misura sulla taratura (decide): dalle 11:49 alle 12:10 del 30/11/2026**
(`coerenza_filtro_taratura.log` e `.json` accanto allo script). Impronte
del Chroma vero uguali al riferimento del 28/11 all'inizio e alla fine;
script di misura `216d67cc8abc` prima e dopo; ordini di `identita.json`
uguali al riferimento su tutte le 189; nessuno scambio con punteggio B
zero per tutti gli altri bandi. 215 casi sbagliati: 143 scambi, 46 scambi
che sono anche il gemello, 26 gemelli. Recupero sul bando sbagliato, mediana
5,8 s.

| | casi giusti che passano | casi sbagliati fermati |
|---|---|---|
| **soglia su v1: t = 0,01139** | 180 su 189 (95,2%) | **35 su 215 (16,3%)** |
| — non gemelli | 113 su 117 | 29 su 117 (24,8%) |
| — gemelli | 67 su 72 | 6 su 98 (6,1%) |
| — per tipo: scambio | | 33 su 189 (17,5%) |
| — per tipo: gemello | | 3 su 72 (4,2%) |
| soglia su m3 (descrizione): 0,0080 | 180 su 189 | 35 su 215 (16,3%) |

**Regola: il segnale non è utile** (16,3% contro l'80% richiesto). Nemmeno
sui soli bandi senza gemelli si avvicina (24,8%).

**Distribuzioni di v1** (taratura; minimo, primo quartile, mediana, terzo
quartile, massimo):

| | min | q1 | mediana | q3 | max |
|---|---|---|---|---|---|
| giusto, non gemelli (117) | 0,003 | 0,175 | 0,503 | 0,904 | 1,000 |
| sbagliato (scambio), non gemelli (117) | 0,000 | 0,012 | 0,043 | 0,145 | 0,967 |
| giusto, gemelli (72) | 0,002 | 0,083 | 0,274 | 0,596 | 0,991 |
| sbagliato (scambio), gemelli (72) | 0,003 | 0,053 | 0,148 | 0,453 | 0,998 |
| sbagliato (gemello), gemelli (72) | 0,006 | 0,091 | 0,238 | 0,619 | 0,998 |

Per m3 il quadro è lo stesso (mediane: giusto non gemelli 0,328, scambio
0,027; giusto gemelli 0,153, gemello 0,130). Le mediane si separano sui
non gemelli (0,50 contro 0,04), ma le code si sovrappongono: un quarto dei
casi giusti sta sotto 0,175, un quarto degli sbagliati sopra 0,145, e la
soglia che salva il 95% dei giusti deve scendere fino a 0,011. È lì che il
segnale si perde.

**Bando sbagliato con v1 più alto del giusto**: 55 casi su 215. Dei 55,
31 sono tra i gemelli (Cultura e Sport in un senso o nell'altro 22, i due
Pmi tra loro 9); gli altri 24 sono scambi tra bandi diversi, i più
frequenti Pmi verso risorse genetiche (5), parcheggi verso Sport (4),
progetti sui dati verso Punti Digitale Facile (3) e verso risorse
genetiche (3).

**I gemelli: l'attesa è confermata.** Sul gemello sbagliato v1 ha una
mediana (0,238) vicina a quella del bando giusto (0,274) e un terzo
quartile più alto (0,619 contro 0,596); la soglia ne ferma 3 su 72. I testi
dei due bandi si assomigliano, e il riordinatore trova nel gemello
frammenti che "rispondono" alla domanda quanto quelli del bando giusto. Il
controllo dei voti non sostituisce la scelta dell'utente della tappa 7.

**Fatti che si perderebbero** tornando alla ricerca generale sotto soglia
(k=10): 9 casi giusti sotto soglia (5 dei gemelli); in quei 9 B trova 5
fatti, A 4: **2 persi, 1 ripreso**. Sulle 189: B 161, A 145, con il
ritorno ad A sotto soglia 160. Nei 215 casi sbagliati il fatto non si trova
mai tra i primi 10 (0 su 215): un filtro sbagliato toglie sempre tutto, e
fermarne 35 ne recupererebbe una parte, ma solo un sesto dei casi.

**Controllo, come descrizione, con la soglia della taratura (t = 0,01139):
dalle 12:10 alle 12:27 del 30/11/2026** (`coerenza_filtro_controllo.log` e
`.json`). Stesse verifiche di impronte e script, tutte a posto. 164 casi
sbagliati (109 scambi, 38 scambi che sono anche il gemello, 17 gemelli).

| | casi giusti che passano | casi sbagliati fermati |
|---|---|---|
| tutti | 138 su 147 | 36 su 164 (22,0%) |
| — non gemelli | 89 su 92 | 31 su 92 (33,7%) |
| — gemelli | 49 su 55 | 5 su 72 (6,9%) |
| — per tipo: gemello | | 3 su 55 (5,5%) |

- Mediane di v1: giusto non gemelli 0,521, scambio 0,023; giusto gemelli
  0,250, gemello sbagliato 0,360 (più alta del giusto).
- Bando sbagliato con v1 più alto del giusto: 50 su 164; 29 tra i gemelli
  (Pmi tra loro 15, Cultura e Sport 14), 21 scambi tra bandi diversi
  (Pmi verso risorse genetiche 7 il più frequente).
- Fatti: 9 casi giusti sotto soglia (6 dei gemelli), 1 perso e 1 ripreso;
  sulle 147 B 119, con il ritorno ad A sotto soglia 119. Sulle 58 domande
  filtrate dall'app nella prima corsa della 2.3: 3 sotto soglia, fatti
  trovati 51 con il filtro, 50 con il ritorno (1 perso).
- Nei 164 casi sbagliati il fatto non si trova mai tra i primi 10.

**In breve.** Il controllo dei voti costerebbe poco (1-2 fatti persi su
metà) ma fermerebbe un filtro sbagliato su cinque o sei; sui gemelli quasi
nessuno, come atteso. Come seconda protezione del filtro, nella forma "voto
più alto sotto una soglia fissa", non regge. Non dice nulla contro il
rimedio 2 per il "non lo trovo" (fermata 4), che è un'altra domanda. Nessun
codice nell'app; la decisione è di chi mantiene il progetto.

### 13.17 Stato finale della fermata 2 (30/11/2026)

**Fermata 2 fatta.** Nessun codice cambiato in questo giro: solo misure e
documenti. `FILTRO_PER_BANDO`, `FILTRO_SUI_GEMELLI` e `ORDINE_C_LR`
restano `False`.

**Promosso**: il filtro per bando sui bandi **senza gemelli** (trovati per
nome con la regola stretta, con avvisi). Per accenderlo nell'app servono
`ORDINE_C_LR` e il motore (decisione 4), cioè la fermata 5. Numeri:
- identità in B 209 su 209 sulle quattro serie, scarto dei voti 0,0
  (13.7); catena 30 su 30 e 49 su 49 (13.7, 13.8);
- zero filtri sbagliati in due corse del router: 147 e 140 domande del
  controllo, 58 filtri giusti in ciascuna; 3 filtri giusti sulle 20 vere in
  tutte e due (13.10, 13.14);
- fatti trovati a k=10 sulle 147 del controllo: **115**, contro 109 senza
  filtro (A) e 119 con il bando dato (B) (13.10).

**Spento e perché**: il filtro sui gemelli (i due Pmi, Cultura e Sport),
fino alla tappa 7. La coppia è passata sulla taratura con margine zero e
sul controllo trova meno della ricerca generale (13.7, 13.8); e il
controllo dei voti non distingue il gemello sbagliato da quello giusto
(13.16). Sui gemelli il router trova per nome il bando giusto 40 volte su
40 (13.10): il bando lo sceglierà l'utente, poi si filtra sul bando solo.

**Giri usati contro la stima** (13.2; un giro è una sessione chiusa con il
suo punto di arresto, contati dai commit del 28 e 30/11/2026):

| sotto-fermata | stimati | usati | giri di correzione |
|---|---|---|---|
| 2.0, piano e prova zero | fatta | 1 (con la chiusura della fermata 1) | 0 |
| sezione 12, punteggio per bando | fuori dalla prima stima | 1 | 0 |
| 2.1 | 1,5-2 | 1 | 0 |
| 2.2 | 1-1,5 | 1 | 0 |
| decisione sui gemelli e preparazione della 2.3 | non stimata | 1 | 0 |
| 2.3, esito e seconda corsa preparata | 0,5 più il lancio | 1 | 0 |
| 2.4, chiusura (con parola sola e coerenza, non stimate) | 0,5 | 1 | 0 |
| totale | 4,5-5,5 con la 2.0 (13.2) | 7 | 0 |

Due giri in più della stima alta: la decisione sui gemelli e la lettura
della 2.3 non erano previste, e la chiusura ha portato due misure nuove.
Nessuna regola allentata, nessuna differenza di identità da inseguire.

**Limiti noti.**
- Il numero 115 vale per il recupero (il fatto tra i primi 10 dati al
  modello), non per la qualità delle risposte, che non sono state generate.
- Le domande del controllo sono scritte da un modello che leggeva gli
  avvisi: il riconoscimento del bando per nome è ottimistico rispetto a
  una persona vera (12.2, limite).
- In 41 domande su 147 il router descrive il bando con parole che non sono
  nel titolo (apistici e Pmi 50 mila mai filtrati), e descrive lo stesso
  bando in modo diverso da una corsa all'altra (13.14).
- "Punto" e "punti" non sono parole simili (13.10).
- Il filtro giusto può non essere quello che l'utente cerca (V19, 13.10):
  caso della tappa 7.
- I due Pmi sono gemelli esattamente sulla soglia (13.4): un titolo
  aggiornato li separerebbe. L'elenco dei gemelli salvato al caricamento
  è approvato e va fatto prima del prossimo caricamento di avvisi
  (`docs/coda.md`, sotto-fermata 2.2).
- La parola sola resta un limite: la regola (4) non toglie niente oggi
  (13.15); "musica" è fuori solo per il blocco della 6a e per la mancanza
  di avvisi.
- Un filtro sbagliato toglie tutti i fatti (0 su 379 casi simulati, 13.16)
  e nessuna seconda protezione misurata lo ferma in modo affidabile.

**Decisioni ancora aperte, per chi mantiene il progetto.**
1. Parola sola: adottare la regola (4) (innocua, senza un caso oggi) o
   lasciare com'è con il limite scritto (13.15).
2. Controllo di coerenza dopo il filtro: con i numeri della 13.16, se
   archiviarlo o riprenderlo in un'altra forma (sezione a parte qui sotto).
3. Elenco dei bandi con avvisi passato al router: da decidere con la tappa
   6b (13.14).
4. "Punto" e "punti": correzione di `_simili`, da misurare sui quattro
   insiemi della 2.1.
5. Fusione di `cerca_nel_bando` in `cerca_nei_bandi`, per una fermata di
   pulizia (`docs/coda.md`, sotto-fermata 2.2).
6. La regola di chiusura della fermata 3, da riscrivere prima di
   cominciarla (`docs/piano-19e.md`, correzione a, punto 5).

**Una soluzione migliore, scritta a parte.** Il controllo di coerenza
misurato guarda i voti del bando filtrato da soli, su una scala assoluta.
La forma che i numeri suggeriscono è relativa: confrontare il voto più
alto nel bando filtrato con quello della ricerca generale sulla stessa
domanda (A), che l'app calcola già quando non filtra. Se nel resto
dell'archivio c'è un frammento molto più pertinente di tutto quello che
il bando offre, il filtro è sospetto. Non misurato: costa un secondo
riordino per domanda (circa 6 s), e sui gemelli non aiuterebbe, perché il
gemello giusto starebbe proprio in A. Si misura con gli stessi casi della
13.16 (i voti di A sono in `identita.json`, `voti_A`), senza modello e
con una regola scritta prima, se chi mantiene il progetto lo vuole.

(30/11/2026, ore 16:27) **Quanto si mescolano i gemelli nella ricerca
generale** (giro 4.0 della fermata 4 del 19e, parte 2). Solo conteggio sui
dati già salvati, senza riordinatore e senza modello di linguaggio:
`..\dati-grezzi\prova\19e\fermata-4\gemelli_mescolati.py`, `.log` e `.json`
accanto. Primi 10 a vicini spenti: `ordine_A[:10]` degli ordini di
riferimento del 28/11 (uguali ai primi 10 della Prova 3 in 189 su 189 e 147
su 147); vicini accesi: `con_vicini` di `src/` su quei 10, con i frammenti da
una copia del Chroma, blocchi e "fatto trovato" uguali a quelli salvati
della Prova 3 in 127 domande su 127. Origine di un frammento dai file di
`documenti_del_fatto` dello script di misura (bando giusto, gemello, altri).
Impronte del Chroma vero uguali al riferimento all'inizio e alla fine,
script di misura `216d67cc8abc`. Domande dei gemelli: taratura 72 (Pmi 42,
Cultura 16, Sport 14), controllo 55 (Pmi 30, Cultura 12, Sport 13).

| taratura / controllo | Pmi | Cultura e Sport |
|---|---|---|
| domande | 42 / 30 | 30 / 25 |
| primi 10, dal bando giusto | 318 su 420 (76%) / 209 su 300 (70%) | 252 su 300 (84%) / 226 su 250 (90%) |
| primi 10, dal gemello | 76 (18%) / 58 (19%) | 34 (11%) / 21 (8%) |
| primi 10, da altri documenti | 26 (6%) / 33 (11%) | 14 (5%) / 3 (1%) |
| frammenti nel contesto con i vicini: giusto, gemello, altri | 794, 213, 70 / 510, 149, 90 | 573, 88, 35 / 523, 48, 7 |
| primo frammento del gemello | 5 / 7 | 0 / 0 |
| fatto nel contesto, vicini spenti | 30 / 21 | 21 / 23 |
| fatto nel contesto, vicini accesi | 35 / 26 | 25 / 24 |
| almeno un frammento del gemello nel contesto | 29 / 23 | 21 / 15 |
| fatto e gemello nel contesto, vicini accesi | 22 / 20 | 17 / 14 |
| gemello nel contesto senza il fatto, vicini accesi | 7 / 3 | 4 / 1 |
| la frase del fatto anche in un frammento del gemello nel contesto, vicini accesi | 4 / 9 | 8 / 3 |
| più frammenti del gemello che del giusto nei primi 10 | 4 / 2 | 1 / 0 |

- Il primo frammento è lo stesso con i vicini spenti e accesi (i blocchi
  seguono il rango, Prova 3a). Nei primi 10 per bando: Cultura 25 su 160 dal
  gemello (taratura) e 13 su 120 (controllo), Sport 9 su 140 e 8 su 130.
- **Come si riconosce il frammento del gemello scambiabile per la
  risposta.** Meccanicamente solo in un caso: la frase del fatto si trova,
  pezzo per pezzo (`trovato_in` dello script di misura), anche in un
  frammento del gemello nel contesto; lì il dato è lo stesso e lo scambio
  sbaglia la fonte, non il valore (riga "la frase del fatto anche in un
  frammento del gemello"). Un frammento del gemello con un dato diverso che
  sembra la risposta non si riconosce senza leggere: per quello ci sono
  solo i conteggi dei contesti con il gemello.
- **Etichette dei fatti.** Nessuna etichetta distingue l'oggetto del bando
  dallo schema. C'è `tipo_fatto` (otto tipi, per esempio "procedura",
  "spesa ammessa o esclusa"), ma nessun documento dice quali tipi sono
  oggetto e quali schema: i conti per tipo stanno nel `.json`, senza
  raggruppamento. C'è anche la colonna `gemello`, calcolata da
  `scripts/diagnostica/controlla_fatti.py`: "sì" se la frase del fatto sta
  anche nel documento gemello. Fatti con la frase anche nel gemello: Pmi 14
  su 42 / 14 su 30, Cultura e Sport 14 su 30 / 7 su 25. Solo tra questi la
  frase compare in un frammento del gemello nel contesto (Pmi 4 / 9,
  Cultura e Sport 8 / 3); tra gli altri, 0.
- **Voti del riordinatore della 13.16 per coppia** (v1 sul bando solo, dai
  file di `coerenza_filtro.py`; i totali delle due coppie insieme rifanno
  0,274 / 0,238 e 0,250 / 0,360 della 13.16, con 31 e 29 gemelli sopra il
  giusto):

| taratura / controllo | Pmi | Cultura e Sport |
|---|---|---|
| casi | 42 / 30 | 30 / 25 |
| mediana di v1, bando giusto | 0,288 / 0,133 | 0,249 / 0,398 |
| mediana di v1, gemello sbagliato | 0,129 / 0,090 | 0,672 / 0,794 |
| gemello con v1 più alto del giusto | 9 / 15 | 22 / 14 |
