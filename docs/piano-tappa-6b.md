# Piano della tappa 6b: trovare i bandi dalle parole degli avvisi (14/12/2026)

Tappa 6b del 19e (`docs/piano-19e.md`, sezione 3), strada C. Scritto il
14/12/2026 dopo due giri di sola proposta, con le decisioni di chi
mantiene il progetto dello stesso giorno. **Approvato**: decisioni nella
sezione 2. Nessun codice in questo giro.

Fonti lette: `docs/piano-19e.md` (tappe 6a, 6b, 7; sezioni 4-8),
`docs/piano-fermata-2.md` (sezione 12, "Decidere il bando a punteggio"),
`docs/coda.md` ("Ricerca per nome e parole comuni", "Decidere il bando a
punteggio", "Fermata 5, giro 5.3", "Giro A4 del carico", voce 6, "Giro 3
del piano Docker, esiti", voce 2, "Bandi scaduti nella ricerca"),
`docs/modifiche-in-attesa.md`, `docs/piano-verso-la-demo.md` (A.9.6,
A.9.12-A.9.14), `docs/mappa-del-progetto.md`; il codice di
`src/chains/router.py`, `src/chains/rag.py`, `src/motore.py`,
`src/retrieval.py`, `src/selezione_bandi.py`,
`src/database/interrogazioni_bandi.py`, `src/recupero_documenti.py`,
`src/registro_domande.py`, `src/config.py`; i CSV di `data/processed/`;
SQLite in sola lettura per le scadenze di cinque bandi.

## 1. Cornice: trovare largo, mostrare stretto

Cornice di chi mantiene il progetto (14/12/2026).

- **Due lavori distinti.** *Trovare*: non perdere il bando giusto, con
  più ricerche possibile. *Scegliere*: tra i trovati mostrarne pochi e
  pertinenti. Oggi l'app li fa insieme: ciò che trova è ciò che cita.
- Separati, ciò che l'utente vede non dipende dalla grandezza
  dell'archivio, e la ricerca nello storico è la stessa macchina con un
  filtro diverso (decisione 4 del 14/12, menu aperti, scaduti, entrambi).
- **Regola di prodotto.** Quando le ricerche concordano, l'app mostra solo
  il bando o i pochi bandi concordi; quando è incerta propone fino a 3
  candidati nel riquadro; se non c'è niente di solido lo dice e consiglia
  come precisare la domanda. I bandi citati devono essere un numero
  consultabile e non devono comparire bandi che non c'entrano.
- **Ogni miglioria si misura quando entra, sempre sulle stesse domande.**
  L'insieme H (sezione 8.1) è il metro fisso della tappa.
- **Trovare il bando e trovare il passo dentro il bando sono due cose
  diverse.** Una ricerca può portare il bando giusto e non il frammento
  che risponde (caso delle telecamere, sezione 5.1). La griglia di questa
  tappa misura il primo; il secondo lo misurano R1 in B e le voci sulle
  schede che indicano dove cercare.
- **Metodo di valutazione** (chi mantiene il progetto, 14/12/2026): ogni
  soluzione di ricerca ha il suo interruttore e si valuta accendendo e
  spegnendo. Per non provare tutte le combinazioni: ciascuna da sola,
  tutte insieme, tutte meno una. La tabella è per domanda: quale
  interruttore la fa trovare, che cosa non si trova e perché. Interruttori
  esistenti e da fare: sezione 6.4.

Che cosa fa la 6b in questa cornice: aggiunge una ricerca (P, parole negli
avvisi) al lavoro di trovare, e mette i trovati nel riquadro, cioè nel
lavoro di scegliere fatto dall'utente. Non cambia ciò che il modello legge.

## 2. Decisioni di chi mantiene il progetto (14/12/2026)

Primo gruppo, sulla proposta del giro 0:

1. **Aggancio in `prepara`**: approvato, come correzione del piano del 19e
   (sezione 4).
2. **`snowballstemmer`**: approvato. Dalla pagina ufficiale: licenza
   BSD-3-Clause, Python puro, italiano supportato. La versione si legge
   all'installazione, nel giro 1, e si scrive qui (sezione 6.2).
3. **Scaduti nel riquadro**: con l'etichetta, come oggi. Nessun filtro
   nella 6b.
4. **Insieme H**: approvato; lo scrive chi mantiene il progetto prima del
   giro 1 (sezione 8.1).
5. **Regola di chiusura e tetto**: approvati, con le aggiunte della
   griglia (sezione 8.4: C1-C4, E2, E3; tetto 3 giri).
6. **Tempi**: non sono un vincolo. Una decina di secondi alla prima domanda
   va bene: poi si estraggono i bandi e si lavora sui selezionati.

Secondo gruppo, sulle risposte ai punti A-G:

7. **Una chiamata del router per domanda**, non tre. Il prezzo si rilegge
   sulla pagina ufficiale per il modello del `.env` prima di lanciarle,
   nel giro 1.
8. **Il giro 1 comincia dalla misura di R da sola** sulle 14 domande di H,
   senza router e senza modello, con una fermata subito dopo. Le decisioni
   per i suoi esiti sono scritte qui prima di lanciarla (sezione 8.2). Il
   modulo P si scrive solo dopo quella fermata.
9. **La strada G-a insieme alla riga 164 è la tappa successiva alla 6b**:
   passo 28 della roadmap, previsto (sezione 12).
10. **Correzione sugli interventi accettata** (sezione 3, ultima voce).
11. **Regola C1-C4, E2, E3 e tetto di 3 giri**: approvati come
    riproposti.

## 3. Osservazioni di chi mantiene il progetto

- **Non sono domande generiche**: sono domande specifiche che non nominano
  il bando. Parole come "Chianina" o "arnie" stanno nell'avviso di un solo
  bando e dovrebbero bastare a identificarlo.
- **La causa è che la ricerca nelle schede spegne quella nei testi.** Le
  schede dovrebbero migliorare la ricerca, non sostituirla. Il solo
  riquadro aggira la causa ma non la toglie: la causa la toglie il passo
  28 (sezione 12).
- **Schede che indicano dove cercare nell'avviso** (voce in coda,
  `docs/coda.md`, "Tappa 6b, proposta (14/12/2026)", voce 2). Correzione
  accettata: gli interventi nelle schede ci sono, ma sono pochi e
  generici. Riproduttori: una sola riga, "Acquisto di animali riproduttori
  maschi e femmine iscritti ai Libri Genealogici", senza "bovini" né
  "Chianina". Operatore forestale: una sola riga, "Percorso formativo
  obbligatorio per Operatrice/Operatore Forestale, 40 ore". Un bando Pmi
  non ne ha nessuna (`interventi_bando.csv`, letto il 14/12/2026).

## 4. Correzione del piano del 19e: l'aggancio

Il piano del 19e (`docs/piano-19e.md`, tappa 6b) metteva la ricerca per
parole "solo nel ripiego di `dettaglio_bando`". **Corretto il 14/12/2026:
la 6b si aggancia in `prepara` (`src/chains/rag.py`), dopo le
interrogazioni del router, e non dipende da quale interrogazione il router
ha scelto.**

Motivo, letto nel codice. Per le domande che descrivono un bando senza
nominarlo il router sceglie `bandi_per_beneficiario` con `"documenti":
false` (istruzioni del router, `src/chains/router.py:53-60`, ed esempio
`:78-79`). Allora:
- `dettaglio_bando` non è chiamato, quindi il suo ripiego non entra mai;
- `prepara` non cerca nei frammenti (`src/chains/rag.py:622`; recupero
  "-" nel registro, `:654-657`);
- `candidati_della_domanda` guarda solo gli esiti di `dettaglio_bando`
  (`src/selezione_bandi.py:126-140`), quindi nessun riquadro.
È il percorso dei due casi veri dell'11/12 ("Giro A4 del carico", voce 6)
e della riga 79 dell'indice (9 domande generali su 10 senza ricerca nei
documenti). Agganciata a `dettaglio_bando`, la 6b non li avrebbe toccati.

## 5. Stato di oggi

**Percorso di una domanda che descrive un bando.** Router
(`router.py:178-210`) → interrogazioni (`rag.py:605`) → frammenti solo se
`documenti` o bandi scelti (`rag.py:622`) → filtro solo con un
`bando_per_nome` (`rag.py:94-132`) → candidati del riquadro solo da
`dettaglio_bando` (`selezione_bandi.py:110-140`) → risposta.

**I bandi dei cinque casi veri** (registro degli avvisi e SQLite, 14/12):

| caso | bando | avviso tra i frammenti | stato al 14/12/2026 |
|---|---|---|---|
| Chianina | aiuti per l'acquisto di riproduttori | sì | aperto fino al 2027-04-15 |
| apicoltore, arnie | aziende apistiche | sì (allegati A1, A3, A4, A5) | **scaduto il 2026-12-04** |
| post laurea | dopo la laurea | sì | aperto fino al 2027-07-15 |
| aziende forestali | operatore forestale | sì | aperto fino al 2027-01-15 |
| neolaureati | tirocinanti under 35 | sì | aperto fino al 2027-01-10 |

**Che cosa esiste già di lessicale.**

| pezzo | dove | nella 6b |
|---|---|---|
| `tokenizza` | `src/retrieval.py:34` | si riusa, poi la radice |
| BM25 del motore sul testo con il contesto davanti | `src/motore.py:679-686` | **non si tocca**: è quello misurato (R1, R2) |
| `cerca_nel_bando`, `cerca_nei_bandi` | `src/motore.py:698-779` | no: percorso del filtro |
| `rank-bm25==0.2.2` | `requirements.txt` | si riusa per l'ordine dentro P |
| `e_frammento_di_avviso`, `bandi_con_avvisi` | `src/recupero_documenti.py:309-335` | si riusano per raggruppare (mai `id_bando` da solo) |
| confronto sulle prime 5 lettere sui campi SQLite | `src/database/interrogazioni_bandi.py:1269-1568` | no: è la regola che confonde "caldaia" e "calda" |
| testo pieno `italian` di Postgres | `src/pgstore.py:116-118` | no: percorso della demo |
| variante "B, BM25 per bando" | `docs/piano-fermata-2.md`, 12.2-12.4 | calcolo di riferimento per E2 |
| `stato_del_candidato`, `differenze`, `mostra_riquadro`, `gemelli_per_titolo` | `src/selezione_bandi.py:287`, `:328`; `app/app.py:1209`; `interrogazioni_bandi.py:1372` | si riusano per mostrare |

### 5.1 Il caso delle telecamere (aggiunto il 14/12/2026)

Ricordo di chi mantiene il progetto, dichiarato non preciso: una domanda
del tipo "posso mettere telecamere se sono un apicoltore?" non ha trovato
che il bando per gli apicoltori ammette la videosorveglianza tra gli
interventi.

**Nei documenti il caso non è scritto.** Cercati "telecamer" e
"videosorvegl" in `docs/`: compaiono solo nelle parole della strada C
(`coda.md`, "Ricerca per nome e parole comuni", dove "telecamere" resta
scoperta), nella misura b della fermata 2 ("videosorveglianza" → mercati
rionali, `piano-fermata-2.md`, 12.3), nel caso V19 dei Punti Digitale
(telecamere del Comune, `piano-19e.md`, tappa 7) e tra i mancati della
lettura del 19d ("telecamere di controllo", `coda.md`, "Prossimi passi",
voce 21). Quest'ultima riguarda la metà di controllo: i suoi file non si
aprono, e il caso non è stato seguito oltre il testo di `coda.md`.
Domanda ed esito esatti, quindi, non ci sono: si cercano nel registro del
passo 20 (testo "telecamer" nella tabella `domande`), lettura di chi
mantiene il progetto, o si scrive la domanda dal ricordo, marcata così.

**Che cosa dice il testo, in sola lettura** (copia della copia di lavoro
del Chroma, 1.958 frammenti, nessun modello):
- "telecamer" non compare in nessun frammento; "videosorveglianza" una
  volta sola, nel documento dei mercati rionali (pag. 34), che non è un
  avviso;
- nell'avviso apistico (Decreto 14025/2026, allegato A4, pag. 13,
  frammento 42) l'elenco delle attrezzature ha: "Sistemi di monitoraggio a
  distanza degli alveari (antifurto, valutazione produttiva in peso)".
  "Antifurto" e "monitoraggio a distanza" compaiono solo lì, in un solo
  bando;
- la scheda del bando ha quattro interventi, uno per azione ("acquisto di
  attrezzature e sistemi di gestione" per la B5): niente telecamere né
  antifurto;
- "apicolt" sta negli avvisi di due bandi (apistici e riproduttori);
- il bando apistico è scaduto il 2026-12-04.

**Quale guasto.** Il testo non dice "videosorveglianza" né "telecamere":
la domanda e l'avviso non hanno nessuna parola in comune sul punto, e
l'avviso parla di monitoraggio antifurto degli alveari, non di
videosorveglianza. Un'app corretta dovrebbe dire "l'avviso ammette
'sistemi di monitoraggio a distanza degli alveari (antifurto…)'; se le
telecamere vi rientrano va verificato con l'ente", non "ammette la
videosorveglianza". Tra a e b **non si può scegliere senza il router**:
- se il router ha scelto una lista per beneficiario con `documenti`
  falso, è il guasto a (come Chianina): il bando non arriva ai testi;
- se ha scelto `dettaglio_bando` con "aziende apistiche" (è l'esempio
  delle sue istruzioni, `router.py:87-88`), il filtro restringe agli
  apistici e il guasto è b: il frammento 42 deve salire con "telecamere"
  contro "monitoraggio a distanza … antifurto", senza parole in comune.

**Misura nel giro 1** (descrizione, fuori da H e dalla regola): la
domanda trovata nel registro, o scritta dal ricordo, entra con i casi
veri. Senza modello: posizione del frammento 42 dell'allegato A4 nel
percorso A (primi 30 candidati e primi 10 dopo il riordino) e nel
percorso B sul bando apistico (`cerca_nel_bando`); colonne P e R della
griglia. Con la chiamata del router già prevista per la colonna S (una in
più, circa 0,03 $): quale strada sceglie, quindi a o b.

**Quale ricerca lo raggiunge.**

| ricerca | il bando | il passo (frammento 42) |
|---|---|---|
| S, schede | solo se il router chiama `dettaglio_bando` | no: gli interventi della scheda sono per azione |
| P, parole negli avvisi | sì, probabile: "apicolt" è indicativa (2 bandi) | no: nessuna radice in comune |
| R, significato con il riordinatore | da misurare | da misurare: è l'unica che può legare "telecamere" a "monitoraggio a distanza … antifurto" |
| sinonimi per voce (in coda, voce 4) | — | solo se "cosa" si espande verso "antifurto" o "monitoraggio": "videosorveglianza" non basta, non è nel testo |
| schede che indicano dove cercare (in coda, voce 2) | — | sì, con il bando scelto: "attrezzature ammesse: allegato A4, pag. 13" porta la ricerca filtrata sull'elenco |

È il caso che separa le due cose della cornice: P e la griglia possono
trovare il bando; il passo lo trovano R, o le schede che indicano dove
cercare.

### 5.2 Il caso delle rievocazioni (aggiunto il 14/12/2026)

Caso vero, solo come descrizione, mai nella regola (come i 5 casi veri
dell'11/12 e le telecamere della sezione 5.1; correzione del 17/12/2026).
Domanda usata dal consulente pilota, dal testo di `coda.md`, "Riscontro
del consulente pilota e fonti (19/11/2026)": «bandi o contributi per
associazioni ed enti in materia di rievocazioni storiche o culturali».

Osservazione del consulente pilota, riportata da chi mantiene il progetto
il 14/12/2026: la difficoltà è trovare anche le opportunità simili, non
perfettamente calzanti. È il bisogno a cui risponde il riquadro dei
candidati (sezione 1: trovare largo, mostrare stretto).

Stato in sola lettura, 14/12/2026: in `data/processed/bandi.csv` ci sono
`fondo-rievocazione-storica-2027` (Direzione generale Spettacolo) e
`rievocazione-storica-2025` (Regione Toscana); non ci
sono i due bandi regionali chiamati "D3" e "FSE Musei" (nessun titolo o
id con "D3"; l'unico bando sui musei è `sistemi-museali-2026`, marcato
`non_bando`). Le opportunità simili ministeriali (carnevali storici,
festival cori e bande, Anniversari di interesse nazionale) sono nel
censimento delle fonti (`docs/censimento-fonti-ministeri.md`, sezione 4),
non in archivio.

## 6. Disegno: tre ricerche e una griglia

Idea di chi mantiene il progetto (14/12/2026): tre ricerche accese
insieme; ciascuna propone fino a 3 bandi, anche meno o nessuno; griglia di
al più 9 caselle. Un bando proposto da più ricerche è affidabile; un bando
proposto da una sola compare nel riquadro, così non si perde. Scopo: non
perdere bandi.

### 6.1 Che cosa propone ciascuna ricerca (punto A)

Regole comuni:
- si propongono solo bandi di natura "bando";
- **famiglia**: un bando e i suoi gemelli per titolo (`gemelli_per_titolo`,
  soglia 7/10 già decisa, `SOGLIA_GEMELLI`); in ogni colonna **una
  famiglia occupa un posto solo** (sezione 10.2);
- al più 3 posti per colonna: è il tetto del riquadro
  (`MASSIMO_BANDI_SELEZIONATI`), non un numero da tarare.

**S, schede** (la ricerca di oggi, con il router):
- `dettaglio_bando`: i bandi delle righe del risultato (bando per nome,
  bandi per titolo, candidati del testo unito, scaduti trovati con i
  candidati aperti), se le famiglie sono al più 3; se sono di più, S non
  propone niente (la stessa regola di `candidati_della_domanda`, dove
  "troppi" vale "nessuno");
- liste per beneficiario, per tema, per ente, in scadenza: **non
  propongono**. Sono elenchi in ordine di scadenza, non di pertinenza, e
  restano nei DATI come oggi. Nella misura si annota a parte, come
  descrizione, se il bando atteso compare nell'elenco;
- nessuna interrogazione sui bandi: S non propone niente.

**P, parole negli avvisi** (la ricerca nuova):
- la domanda si spezza con `tokenizza` e ogni parola si riduce alla radice
  con lo stemmer italiano di Snowball;
- per ogni radice si contano le **famiglie** che la hanno nel testo pulito
  (senza contesto) dei frammenti di avviso (`e_frammento_di_avviso`);
- una radice è **indicativa** se sta negli avvisi di 1, 2 o 3 famiglie.
  Le parole comuni ("per", "contributo", "domanda") cadono da sole, senza
  un elenco di parole vuote;
- **una radice presente negli avvisi di una sola famiglia porta sempre
  quella famiglia tra i proposti** ("chianina" i riproduttori, "arni" gli
  apistici: da verificare con lo stemmer installato). Se le famiglie con
  una radice unica sono più di 3, P non propone niente;
- i posti che restano si riempiono con le altre famiglie che hanno radici
  indicative, in quest'ordine: numero di radici indicative contenute (dal
  più alto); somma di 1/(famiglie che hanno la radice) (dalla più alta);
  punteggio BM25 del frammento migliore sulle radici (variante B della
  fermata 2), arrotondato a 9 decimali; `id_bando` della famiglia;
- nessuna radice indicativa: P non propone niente;
- il motivo di ogni proposta: le parole della domanda trovate, il file e
  la pagina del frammento migliore. Mai il contesto, che non si cita.

**R, significato con il riordinatore** (la ricerca di oggi, accesa anche
per queste domande):
- il percorso A di oggi: `recupera_riordinati` sul motore invariato, senza
  filtro, sulla domanda normalizzata;
- R propone gli `id_bando` diversi dei frammenti di avviso nelle **prime 3
  posizioni**, raccolti in famiglie;
- nessun frammento di avviso nelle prime 3: R non propone niente.

**Concordanza**: un bando (una famiglia) proposto da 2 o 3 colonne. La
concordanza tra due gemelli diversi della stessa famiglia vale come
concordanza della famiglia; si riporta anche a parte.

### 6.2 Stemmer, indice, punto di aggancio

- **Libreria**: `snowballstemmer` (BSD-3-Clause, Python puro). Peso
  nell'immagine trascurabile; stesse radici su Windows e su Linux a parità
  di versione. Versione fissata: **da scrivere qui nel giro 1**, in
  `requirements.txt` e in `docker/requisiti-linux-py314.txt`. Un test
  fissa alcune radici.
- (17/12/2026) **Fissato nel giro 1** (sezione 8.6). Libreria:
  `snowballstemmer==3.1.1`, licenza BSD-3-Clause, impronta sha256 della
  ruota `7e207fa178741da09cdee59d3ecec3827ad5f92b1fc5c9ff3755b639f71f5752`;
  nel file Docker la riga è scritta a mano, con il solo hash della ruota
  (rigenerazione in coda). **Famiglie**: componenti connesse dei gemelli
  diretti (`quota_titoli` almeno `SOGLIA_GEMELLI`) su tutti i bandi di
  natura "bando" di SQLite (113 al 17/12/2026); l'id della famiglia è il
  più piccolo dei suoi membri. Sui 22 bandi con avvisi sono **uguali a
  quelle usate per R** nella sezione 8.5 (`misura_r_h.py`), compresi i
  gemelli senza avvisi; confermato da chi mantiene il progetto il
  17/12/2026. **Tre scelte di lettura della 6.1**, decise prima di vedere
  le uscite di P su H e confermate da chi mantiene il progetto il
  17/12/2026:
  1. corpus del BM25: tutti i frammenti dell'archivio, testo pulito, sulle
     radici, come la variante B della fermata 2; una famiglia ha il
     punteggio del suo frammento di avviso migliore;
  2. ordine nella colonna P: prima le famiglie portate da una radice
     unica, poi le altre; dentro ciascun gruppo i criteri della 6.1;
  3. parole del motivo: le parole della domanda la cui radice indicativa
     sta negli avvisi della famiglia.
- **Indice**: modulo nuovo `src/ricerca_per_bando.py`, costruito in
  `costruisci_catena` dai `Frammenti` già in memoria del motore (stessa
  cosa su Chroma e su `chunk_motore`): niente tabella nuova, niente
  scrittura su Postgres, una volta per processo (la catena è in
  `st.cache_resource`, `app/app.py:224`). Radici già calcolate tenute in
  memoria.
- **Aggancio**: in `prepara`, dopo le interrogazioni. La griglia si
  calcola se l'interruttore è acceso, c'è il motore, non c'è una selezione
  applicata e il router ha chiamato almeno un'interrogazione sui bandi.
  Precedenza nel riquadro: bandi selezionati; poi i candidati di oggi
  (`candidati_della_domanda`, quando la domanda nomina un bando); poi la
  griglia. La griglia non cambia filtro, DATI, frammenti né richiesta al
  modello.
- **Che cosa mostra il riquadro** (regola di prodotto, sezione 1): se c'è
  almeno un bando concorde, solo i concordi (al più 3 famiglie); se no,
  fino a 3 famiglie dall'unione delle colonne, in quest'ordine: posizione
  migliore in una colonna, poi R, P, S, poi `id_bando`. Nessun numero
  mostrato (regola del 30/11/2026). Niente di proposto: nessun riquadro
  (il consiglio su come precisare la domanda è la riga 9 dell'indice,
  non la 6b).
- **Predicato `ammesso(id_bando)`**: P ed R lo ricevono; nella 6b vale
  sempre vero. Il filtro sugli scaduti (riga 164) e quello per chi chiede
  si agganceranno qui. Nella 6b gli scaduti compaiono nel riquadro con
  "scaduto il …" (`stato_del_candidato`), come oggi (decisione 3).
- **Interruttore**: uno per ricerca, sezione 6.4. Spento su `main` e nei
  profili `prova` e `ufficiale`; si accende solo dentro il processo di
  misura. Accenderlo in un profilo è un commit a parte, con test e M1.

### 6.3 Restringere il conteggio ai bandi ammessi: che cosa si può oggi

Il conteggio delle famiglie di una radice regge meglio sui bandi ammessi
per chi chiede che su tutto l'archivio (sezione 7). Con i dati di oggi:
- **bandi aperti**: sì, lo stato si calcola dalla scadenza (`scaduto`,
  `interrogazioni_bandi.py:372-383`);
- **ente del menu** (Comune, Unione): sì, con `filtro_ente`
  (`interrogazioni_bandi.py:113-125`) sui tipi di `beneficiari_bando`;
- **tipo di chi chiede** (impresa agricola, turistica, persona…): la
  lista chiusa dei 12 tipi c'è in `beneficiari_bando`, ma chi chiede non
  si sa dalla domanda (passo 18); l'unico segnale oggi è il parametro
  `tipo` che il router passa a `bandi_per_beneficiario`;
- **territorio**: **no**. Il campo `territorio` dei bandi è testo libero:
  sui 113 bandi, una decina di forme diverse ("Toscana", "Regione
  Toscana", "nazionale (20 regioni nel catalogo)", elenchi di comuni,
  zone di un GAL, 6 vuoti). Serve un campo chiuso (riga 66 dell'indice,
  profilo territoriale).

Nella 6b il conteggio si fa su tutti gli avvisi; il restringimento entra
con il predicato `ammesso`, dopo.

### 6.4 Interruttori e combinazioni da misurare

Metodo della cornice (sezione 1): ogni ricerca ha il suo interruttore;
ciascuna da sola, tutte insieme, tutte meno una.

**Già esistenti** (`src/config.py`), che toccano trovare o scegliere:

| interruttore | che cosa | fase |
|---|---|---|
| `ORDINE_C_LR` | motore in memoria e riordinatore: la ricerca R | trovare |
| `FILTRO_PER_BANDO`, `FILTRO_SUI_GEMELLI` | frammenti ristretti al bando trovato per nome (o alla coppia) | trovare il passo |
| `SPOSTAMENTI_VICINI` | frammenti vicini degli avvisi | trovare il passo |
| `RIPIEGO_ANCHE_CON_SCADUTI` | candidati del testo unito anche con soli scaduti (dentro S) | trovare |
| `SELEZIONE_BANDI` | riquadro e bandi scelti | scegliere |
| `CANDIDATI_RIORDINO` | quanti candidati al riordinatore (un numero, non acceso o spento) | trovare |

La ricerca nelle schede (S) non ha un interruttore: il router c'è sempre.

**Da fare.** Proposta, da confermare a inizio giro 1: al posto di un solo
`CANDIDATI_PER_PAROLE`, un interruttore della griglia con l'elenco delle
ricerche accese, come `SPOSTAMENTI_VICINI`:
`RICERCHE_GRIGLIA: tuple[str, ...] = ()`, con valori tra `"schede"`,
`"parole"`, `"significato"` (e più avanti `"sinonimi"`, `"dove_cercare"`).
Vuoto: nessuna griglia, percorso di oggi. Dopo la 6b: `TESTI_SEMPRE_ACCESI`
(passo 28) e il filtro degli scaduti nei frammenti (riga 164), ciascuno
con il suo.

**Combinazioni.** Con tre ricerche, "ciascuna da sola, tutte, tutte meno
una" sono 3 + 1 + 3 = 7, cioè tutte le combinazioni non vuote; con quattro
sarebbero 9 su 15. Poiché le colonne si calcolano l'una indipendente
dall'altra, ogni combinazione si ricava dalle colonne già calcolate, senza
rilanciare ricerche né chiamare di nuovo il router: vale finché nessuna
ricerca usa l'uscita di un'altra (se lo farà, la combinazione si rilancia).

**Tabella per domanda** (uscita del giro 1, accanto alla griglia): per
ogni domanda di H, le combinazioni in colonna e "trovato sì/no" nelle
caselle; poi quale interruttore la fa trovare (la ricerca senza la quale
non si trova più); e, se non si trova, perché, con una classe scritta
ora: *parola assente dal testo dell'avviso*; *testi spenti dal router*;
*bando trovato, passo non salito*; *radice in troppe famiglie*; *bando
scaduto*; *gemello al posto del bando*; *altro* (con una riga).

## 7. Limiti noti

- **Per queste domande la colonna S non propone quasi mai niente**: il
  router sceglie una lista per beneficiario, che per la regola della
  sezione 6.1 non propone. La concordanza è in pratica tra P e R.
- **La concordanza vale solo se le ricerche restano diverse tra loro.**
  Due ricerche che leggono le stesse parole sbagliano insieme. Con più
  ricerche (sinonimi, schede che indicano dove cercare) la regola "quante
  su quante" va decisa con le misure e con un insieme più grande di H.
- **La regola della radice indicativa (da 1 a 3 famiglie)** regge se il
  conteggio si fa sui bandi ammessi per chi chiede (territorio e bandi
  aperti), non su tutto l'archivio: è quel numero che conta, e cresce
  molto meno dell'archivio. Nella 6b il conteggio è su tutti gli avvisi;
  il filtro si aggancerà al predicato `ammesso` (sezione 6.3).
- **Un sinonimo non copre il caso specifico di una categoria** ("Chianina"
  rispetto a "bovini"): lì serve il testo dell'avviso, cioè P o R.
- **Radici diverse per parole vicine**: "neolaureati" e "laureati" danno
  radici diverse; P non li unisce (materia dei sinonimi, in coda).
- **Parole citate per escluderle** ("frigo bar" tra le spese escluse):
  limite noto dal 25/11, che P non vede.
- **H è piccolo**: 14 domande con bando atteso. Le regole di chiusura sono
  scritte prima, ma un esito vicino alla soglia vale come indicazione.

## 8. Misure

### 8.1 L'insieme H

Foglio fuori dal repository: `..\dati-grezzi\prova\tappa-6b\foglio_H.xlsx`,
generato da `crea_foglio_h.py` nella stessa cartella dai CSV di
`data/processed/` (impronte nel foglio "fonti"). Quattordici bandi: quelli
con almeno un avviso tra i frammenti e non scaduti al 14/12/2026 (titolo,
ente, chi può chiedere, cosa finanzia, parole del titolo da evitare),
più 6 righe per domande senza bando pertinente.

Regole:
- lo scrive chi mantiene il progetto, prima del giro 1, senza aprire gli
  avvisi e senza vedere le uscite della 6b;
- domande specifiche che non nominano il bando, come le farebbe un
  imprenditore o un tecnico comunale, con parole proprie e senza le parole
  distintive del titolo (il codice lo controlla all'inizio del giro 1:
  una domanda con una parola del titolo si segnala e si riscrive prima di
  misurare, mai dopo);
- all'inizio del giro 1 si calcola l'impronta sha256 del foglio; da lì
  non cambia. Se una regola della 6b cambia dopo aver visto le uscite su
  H, H è bruciato e ne serve uno nuovo;
- **i due bandi Pmi** (righe 3 e 4 del foglio) sono una famiglia: per le
  loro domande vale come atteso la famiglia; il gemello giusto si riporta
  a parte;
- i casi veri (i 5 dell'11/12, le telecamere della sezione 5.1 e le
  rievocazioni della 5.2) si riportano solo come **descrizione**, mai
  nella regola (correzione del 17/12/2026: erano "i 5 casi veri").

**Scrittura e controlli prima della misura (17/12/2026).** Il controllo
delle parole del titolo (`_parole` e `_simili` di
`interrogazioni_bandi.py`, sulla colonna "parole del titolo da evitare")
ha trovato parole del titolo nelle righe 6, 7, 8, 9 e 10. Un controllo di
coerenza tra domanda e bando atteso, fatto da Claude Code sulle schede
senza aprire gli avvisi, ha segnalato le righe 1 (domanda sulle api,
bando dei riproduttori), 9 e 10. Chi mantiene il progetto ha riscritto le
righe 1, 6, 7, 8 e 10 e ritoccato la 9, **prima della misura e dopo il
controllo**; il secondo controllo delle parole del titolo è pulito.
- Righe 9 e 10: **volute** così, con il bando atteso invariato. Riga 9:
  chi chiede assume una persona sotto i 35 anni e una sopra (nota del
  foglio: "voluto: uno ammesso per età e uno no"). Riga 10: chi chiede
  (un ente di formazione privato) può non essere tra gli ammessi.
- Riga 8: riscritta con un richiedente non ammesso (una fondazione; il
  bando ammette enti locali, parchi e consorzi), **non dichiarata
  voluta**. Il bando atteso è stato trovato comunque al primo posto
  (sezione 8.5).
- Nota del foglio sulle righe 3 e 4: "dal foglio non riesco a distinguere
  il bando pmi sotto i 50 k e quello ue-blending." Per questo vale la
  famiglia.
- Impronta del foglio dopo la riscrittura, da qui fissa:
  `c846c855d99a15ec48c8f9a1c53c40e017b0413f7e7888156c3ea5312d59dc39`
  (`..\dati-grezzi\prova\tappa-6b\foglio_H.sha256`).

**Passo fisso per gli insiemi futuri** (decisione di chi mantiene il
progetto del 17/12/2026): prima di misurare, oltre al controllo delle
parole del titolo, un controllo di coerenza tra ogni domanda e il suo
bando atteso, fatto da chi non ha scritto le domande, sulle schede e senza
aprire gli avvisi. Le incoerenze si segnalano; chi ha scritto le domande
le corregge o le dichiara volute, prima di calcolare l'impronta.

(18/12/2026) **H è stato visto** (decisione di chi mantiene il
progetto): dopo le misure delle sezioni 8.5 e 8.7 le uscite di R e di P
su H sono note, quindi H **non si usa più per giudicare regole nuove**.
Resta il metro della prima versione della griglia e si può riportare
come descrizione; una regola nuova si giudica su un insieme diverso.

### 8.2 Giro 1, prima parte: R da sola (decisione 8)

Senza router, senza modello, senza codice nuovo in `src/`: script fuori
dal repository in `..\dati-grezzi\prova\tappa-6b\`, motore di oggi su una
copia del Chroma e del file dei contesti (come `misura_r1.py` del carico),
modelli locali. Per ognuna delle 20 domande di H: i primi 10 frammenti
del percorso A, le famiglie delle prime 3 posizioni (colonna R), e se il
bando atteso è nei primi 10 (descrizione).

Decisioni, scritte prima di lanciarla (R = domande su 14 con il bando
atteso tra i proposti di R):

| esito | decisione |
|---|---|
| R ≥ 12 su 14 | la ricerca nei testi basta a trovare: il modulo P **non si scrive** e la libreria non si installa; ci si ferma e si propone di chiudere la 6b con la sola colonna R nel riquadro (giro 2) e di anticipare il passo 28 |
| 8 ≤ R ≤ 11 | si scrive il modulo P e si va alla seconda parte (griglia completa) |
| R ≤ 7 | si scrive il modulo P e si va alla seconda parte; si annota che il passo 28 (dare al modello i frammenti di R) da solo non basterebbe, e chi mantiene il progetto decide se l'ordine tra 6b e passo 28 resta |

Fermata subito dopo, con la tabella domanda per domanda. Le 6 domande
senza bando pertinente: che cosa propone R (descrizione).

### 8.3 Giro 1, seconda parte: P e la griglia

- modulo P, interruttore, aggancio in `prepara`, test (ognuno fallisce
  senza la modifica che protegge), M1, ruff, pytest;
- E2 sulla taratura (189 domande, come la fermata 2) ed E3 sulle 8 coppie
  della strada C: script fuori dal repository;
- **colonna S**: una chiamata del router per domanda sulle 20 domande di
  H, più una per il caso delle telecamere (sezione 5.1), poi le
  interrogazioni su una copia di SQLite. **Manual**: chiama il
  modello. Stima: circa 5-6 mila token in ingresso (istruzioni con
  repertorio e stato) e da 0,3 a 1,5 mila in uscita, ragionamento
  compreso; circa 0,6 $ con prezzi intorno a 3 $ e 15 $ per milione di
  token; tetto 1 $. Prima di lanciare, il prezzo si rilegge sulla pagina
  ufficiale per il modello del `.env` (decisione 7);
- P ed R senza chiamate al modello.

**Uscita, per ognuna delle 20 domande (punto B):** la griglia (colonne S,
P, R; righe i bandi proposti); se il bando atteso è proposto da 3, 2, 1 o
nessuna colonna; ogni colonna da sola e l'unione; i bandi concordi non
attesi; che cosa mostrerebbe il riquadro con la regola della sezione 6.2
(descrizione); per le 6 domande senza bando pertinente, tutto ciò che
esce. Il bando atteso presente nell'elenco della lista per beneficiario
(S) si annota a parte.

### 8.4 Regola di chiusura (approvata il 14/12/2026)

| | regola |
|---|---|
| C1 identità | M1 334 su 334 a interruttore spento; R1 A 74 e B 85 su 97 a k=10, **gli stessi fatti**; R2 sulle 21 domande con l'impronta complessiva del giro A4, a interruttore acceso e spento; richiesta al modello identica a interruttore acceso (test su `prepara` con motore e router finti); pytest e ruff come attesi |
| C2 non perdere | il bando atteso è in almeno una colonna in **≥ 12 su 14** |
| C3 parole | P da sola propone il bando atteso in **≥ 10 su 14** |
| C4 concordanza | bandi concordi ma non attesi: **≤ 1 sulle 20**, e **0** sulle 6 senza bando pertinente |
| E2 libreria | sulla taratura (189 domande, archivio di oggi), Snowball non perde più di 3 domande rispetto alla radice provvisoria della fermata 2, né nel "primo giusto" né nel "tra i primi 3" |
| E3 strada C | delle 8 coppie pertinenti della strada C, almeno 6 tra i proposti di P; prima di misurare si scrive dal registro quali stanno nei frammenti |
| memoria | l'indice di P aggiunge al più 50 MB (`tracemalloc`). I tempi si misurano come descrizione (decisione 6) |

**Decisione per ogni esito:**

| esito | decisione |
|---|---|
| C1 non passa | è un difetto: si corregge nel giro; se non si trova entro il tetto ci si ferma |
| C2 e C3 passano | giro 2: riquadro con la griglia (sezione 10) |
| C2 passa, C3 no | se R da sola fa ≥ 12, come nella prima riga della tabella 8.2; se no, giro 2 con la griglia e P segnata come debole, decisione di chi mantiene il progetto |
| C2 non passa | 6b chiusa come "non adottata", con la tabella; si passa al passo 28, ai sinonimi e alle schede che indicano dove cercare |
| C4 passa | si può proporre la tappa del punto D (sezione 9) |
| C4 non passa | la concordanza non entra mai nella risposta; la griglia resta nel riquadro |
| E2 non passa | si sceglie con una decisione tra Snowball e la radice provvisoria; nessuna taratura |
| E3 non passa | fermata con la tabella; decide chi mantiene il progetto |
| memoria oltre 50 MB | fermata; alternative: radici calcolate una volta al caricamento, indice più leggero |

### 8.5 Esito del giro 1, prima parte (17/12/2026)

Misura di R da sola su H, come da sezione 8.2. Script fuori dal
repository, `..\dati-grezzi\prova\tappa-6b\misura_r_h.py`; uscite
`r_h.json` e `r_h_uscita.txt` nella stessa cartella. Motore di oggi su
una copia del Chroma con il file dei contesti (1958 righe, uguali
all'ultima R1 del carico; 1642 di avvisi, 1564 contesti), riordino su 30
candidati, niente frammenti vicini, niente filtro, modelli in locale,
nessuna rete, nessuna chiamata al modello, `src/config.py` non toccato.
Le impronte del Chroma vero (6 file) sono uguali prima e dopo.

- Impronta del foglio H: `c846c855…dc39` (sezione 8.1), verificata dallo
  script prima di misurare.
- **R = 8 su 14.** Riga applicata della tabella 8.2: **8 ≤ R ≤ 11**, cioè
  si scrive il modulo P e si va alla seconda parte (griglia completa).
  L'esito sta sulla soglia: vale come indicazione (sezione 7, "H è
  piccolo"), la riga della tabella non cambia.
- Famiglie: il bando atteso conta come proposto se R propone lui o un suo
  gemello diretto (`quota_titoli` ≥ `SOGLIA_GEMELLI` sui titoli di
  `bandi.csv`). Scaduti compresi (`ammesso` sempre vero).

**Tabella per domanda.** "Pos. su 30": posizione del primo frammento di
avviso della famiglia attesa tra i 30 candidati, prima e dopo il riordino
(solo descrizione, decisione del 17/12/2026: non entra in R).

| n | bando atteso | R (famiglie nelle prime 3 posizioni) | atteso in R | nei primi 10 | pos. su 30 prima → dopo |
|---|---|---|---|---|---|
| 1 | riproduttori | **riproduttori**; uso e gestione sostenibile delle risorse (9d883c) | **sì** | sì | 1 → 1 |
| 2 | assegno GOL | piani di welfare; operatore forestale; dopo la laurea | no | sì (4°) | 5 → 4 |
| 3 | Pmi fino a 50 mila (7057d9) | **Pmi 7057d9**; piani di welfare; obbligazioni | **sì**, gemello giusto | sì | 10 → 1 |
| 4 | Pmi EU-Blending (8cd3ac) | **famiglia Pmi** (7057d9 al 1°, 8cd3ac al 2°); tirocinanti | **sì**, gemello giusto al 2° | sì | 1 → 1 |
| 5 | rievocazione storica | **rievocazione**; educazione musicale | **sì** | sì | 1 → 1 |
| 6 | piani di welfare | voucher per i familiari | no | sì (9°) | 13 → 9 |
| 7 | obbligazioni e garanzia | risorse (9d883c); voucher per i familiari | no | sì (7°) | 24 → 7 |
| 8 | progetti sui dati | **progetti sui dati** | **sì** | sì | 1 → 1 |
| 9 | tirocinanti under 35 | famiglia Pmi | no | sì (10°) | 3 → 10 |
| 10 | dopo la laurea | voucher Just in Time; assegno GOL; operatore forestale | no | sì (9°) | 2 → 9 |
| 11 | operatore forestale | **operatore forestale** | **sì** | sì | 1 → 1 |
| 12 | turismo EU blending | risorse (9d883c); piani di welfare | no | **no** | assente → assente |
| 13 | voucher per i familiari | **voucher per i familiari**; piani di welfare | **sì** | sì | 4 → 1 |
| 14 | voucher Just in Time | **voucher Just in Time**; assegno GOL; voucher per i familiari | **sì** | sì | 13 → 1 |

Il bando atteso è tra i primi 10 frammenti in **13 domande su 14**. Delle
6 perse: righe 6 e 7, il riordino lo fa salire (13 → 9, 24 → 7) ma non
fino alle prime 3; righe 9 e 10, il riordino lo fa scendere (3 → 10,
2 → 9); riga 2, al 4° posto; riga 12, mai tra i 30 candidati. Il bando
apistico (scaduto) compare tra i primi 10 nelle righe 9 e 19, mai nelle
prime 3. Le famiglie attese delle righe 9 e 12 hanno un gemello per
titolo del catalogo (`incentivi-4939`, `incentivi-3662`), mai proposto.

**Riga 12, mai trovata tra i 30 candidati** (lettura in sola lettura dei
metadati della copia, senza rete e senza aprire gli avvisi; solo
descrizione). Il bando ha **128 frammenti di avviso**, da un solo file,
119 con il contesto: è tra i più grandi dell'archivio (22 bandi con
avvisi; mediana 68 frammenti, da 5 a 165). Il suo unico gemello per
titolo, `incentivi-3662` (quota 17/21, scaduto il 2026-04-30), **non ha
frammenti di avviso**: i gemelli non c'entrano, perché nessun frammento
di un gemello ha preso il posto del bando atteso. Il bando non sale
neppure tra i candidati, quindi la causa sta prima del riordino; quale
sia (parole della domanda assenti dall'avviso o altro) non si è letto,
per non aprire l'avviso.

**Le 6 domande senza bando pertinente: che cosa propone R.**

| n | domanda, in breve | R propone |
|---|---|---|
| 15 | wi-fi nei sentieri | risorse (9d883c); punti digitale facilitato |
| 16 | strada sterrata da asfaltare | famiglia Pmi |
| 17 | libri scolastici | assegno GOL; riproduttori |
| 18 | gite di più giorni per anziani | punti digitale facilitato; piani di welfare; turismo EU blending |
| 19 | eco-doppler di un ospedale | risorse (9d883c); famiglia Pmi |
| 20 | riparazione di un telescopio | risorse (9d883c); tirocinanti |

R propone sempre qualcosa, anche dove non c'è un bando pertinente. Il
bando sulle risorse (9d883c) sta nelle prime 3 posizioni in **6 domande
su 20** (righe 1, 7 e 12 delle 14; righe 15, 19 e 20 delle 6 senza bando)
e non è mai il bando atteso: rischio per C4, voce in coda. Seguono la
famiglia Pmi (5 domande, di cui 2 con la famiglia attesa) e i piani di
welfare (5, di cui 0 attese). Correzione del 17/12/2026: alla seconda
fermata il conteggio detto in chat era 7, sbagliato; 6 è contato dal file
`r_h.json`.

**Tempi** (descrizione): caricamento 47 s; da 6 a 9,5 s per domanda;
189 s in tutto.

**Lettura di chi mantiene il progetto (17/12/2026)**, scritta come
lettura e non come regola: il bando atteso è tra i primi 10 frammenti in
13 domande su 14, quindi trovare riesce quasi sempre e il problema è
scegliere; R propone sempre qualcosa anche dove non c'è un bando
pertinente; il passo 28, che dà al modello i primi 10 frammenti, ha buone
probabilità. La regola della tabella 8.2 non cambia: si va alla seconda
parte (sezione 8.3).

Nessuna regola della 6b è cambiata dopo aver visto le uscite: H resta
valido.

(18/12/2026) **Correzione sulla mediana dei frammenti.** Qui sopra:
"22 bandi con avvisi; mediana 68 frammenti, da 5 a 165". Ricontato il
18/12/2026 sulla stessa copia dell'archivio (solo metadati, impronte del
Chroma vero uguali prima e dopo): **68 è la mediana su 23 `id_bando`**,
compreso il documento di sempre dei mercati rionali, che ha `id_bando` ma
non è un avviso (117 frammenti, `e_frammento_di_avviso` falso); **sui 22
bandi con frammenti di avviso la mediana è 64,5**, da 5 a 165. Il
massimo e il numero della riga 12 (128) non cambiano. Contati con il
contesto, i frammenti di avviso hanno mediana 58 (119 per la riga 12,
come scritto sopra). Nella sezione 8.7 vale 64,5.

### 8.6 Giro 1, seconda parte: codice e test (17/12/2026)

La metà senza modello della seconda parte (sezione 8.3): modulo P,
interruttore, aggancio in `prepara`, colonna S come funzione pura, test,
C1 nelle parti che non chiamano il modello e non leggono Postgres.
Nessuna chiamata al modello, nessuna scrittura su Postgres, nessun
commit, nessuna misura su H; il foglio H non è stato aperto.

- **Libreria.** La pagina di PyPI letta da Claude Code ha risposto con una
  barriera ("Client Challenge"), non aggirata; versione e licenza le ha
  lette chi mantiene il progetto nel browser (3.1.1, del 03/06/2026,
  BSD-3-Clause). Poi un solo scarico, `pip download
  snowballstemmer==3.1.1 --no-deps`, in
  `..\dati-grezzi\pacchetti\snowballstemmer-3.1.1\`. Dai metadati della
  ruota: versione 3.1.1, licenza BSD-3-Clause, `Requires-Python: >=3.3`,
  `py3-none-any`, stemmer italiano presente; impronta nella sezione 6.2.
  Installata dal file locale, senza rete.
- **Radici, attese scritte prima** da chi mantiene il progetto: "arnie" e
  "arnia" la stessa radice, "chianina" una sua. Rispettate (`arni`,
  `chianin`).
- **Famiglie, controllo prima del codice**
  (`..\dati-grezzi\prova\tappa-6b\confronta_famiglie.py`, copia del
  Chroma, impronte del Chroma vero uguali prima e dopo): sui 22 bandi con
  avvisi, i gruppi delle componenti connesse e quelli di `misura_r_h.py`
  coincidono (nessun gruppo diverso); calcolate su tutti i bandi di natura
  "bando", coincidono anche con i gemelli senza avvisi (`incentivi-4939`,
  `incentivi-3662`). Definizione nella sezione 6.2.
- **File toccati.** Nuovi `src/ricerca_per_bando.py` (radici, famiglie,
  colonne S, P e R, griglia e concordanza, `ammesso` sempre vero, le sei
  interrogazioni sui bandi, l'insieme delle famiglie per ogni radice),
  `tests/test_ricerca_per_bando.py`, `tests/test_griglia_in_prepara.py`.
  Modificati `src/config.py` (solo `RICERCHE_GRIGLIA = ()`, fuori dai
  profili, sezione 13), `src/chains/rag.py` (`griglia_della_catena`:
  famiglie e indice una volta per catena, solo con l'interruttore acceso
  e un motore con il riordino; `griglia_della_domanda`; in `prepara` la
  chiave `griglia` solo a interruttore acceso, `None` quando la griglia
  non si calcola; R riusa i frammenti della ricerca di oggi quando
  `prepara` la fa), `requirements.txt`, `docker/requisiti-linux-py314.txt`.
  Una ricerca sconosciuta in `RICERCHE_GRIGLIA` è un errore.
- **Test.** 46 nuovi (32 e 14); nessun test esistente cambia. Mutazioni
  (`..\dati-grezzi\prova\tappa-6b\mutazioni_giro1.py`): **32 su 32**
  fanno fallire il test che proteggono; il test della versione fallisce
  senza la libreria fissata. Rafforzati dopo il primo giro delle
  mutazioni, perché passavano anche con la mutazione: la radice unica (un
  caso in cui l'ordine lascerebbe fuori la famiglia), la somma di
  1/(famiglie) (un BM25 che va contro la somma), R oltre le prime 3
  posizioni (un quarto frammento di una famiglia nuova). Corretti prima
  che passassero, per errori dei dati finti e non del modulo: titoli
  finti simili tra loro (tutti in una famiglia); BM25 negativo con due
  soli frammenti (aggiunti documenti di sempre); un pareggio non previsto
  tra tre famiglie con le stesse radici (attesa scritta come insieme);
  nell'aggancio, la colonna P sulla domanda dei parcheggi propone due
  famiglie, non una ("spese" e "ammesse" sono indicative).
- **ruff e pytest**: ruff 11 segnalazioni, come prima; pytest 2550
  passed, 3 deselected, 2 xfailed (2504 più 46).
- **C1, parti senza modello** (uscite in `..\dati-grezzi\prova\tappa-6b\`):
  - M1 (script copiati in `m1\`): sette esecuzioni, **334 su 334**,
    richieste intere identiche, stesso SQLite, «M1 giro F1: PASSA»;
  - R1 (copia in `r1\`, confronto con la misura "dopo" del carico): **A 74,
    B 85** su 97 a k=10, per fatto **identico** (stessi fatti, stessi
    primi 10 in A e in B); Chroma vero, 6 file, impronte uguali;
  - R2 lato Chroma, a interruttore spento e acceso dentro il processo
    (`r2_griglia_accesa.py`): impronta complessiva `2860cde2c1cbf49c` tutte
    e due le volte, file identici a quello del giro A4;
  - richiesta al modello identica a interruttore acceso: test su
    `prepara` con motore, riordino, router e modello finti, con tre
    router;
  - **parte mancante: R2 lato Postgres**, non lanciato (legge
    `chunk_motore` in rete).
- **Restano**: la fermata 3 (E2, E3, memoria e tempi, tabella di P ed R
  su H con unione e concordi, C3, descrizioni della riga 12, del bando
  9d883c e dei piani di welfare; impronta del foglio H prima e dopo) e la
  colonna S con il router (giro Manual, prezzo da rileggere); C2 e C4
  completi solo dopo S. Nessuna regola della 6.1 e della 8.4 è cambiata.

### 8.7 Esito del giro 1, seconda parte: P e R su H (18/12/2026)

Misura senza modello della seconda parte (sezione 8.3), salvo la colonna
S (sezione 8.8). Script fuori dal repository, in
`..\dati-grezzi\prova\tappa-6b\`: `misura_p_h.py` (P ed R su H, E3,
memoria e tempi, descrizioni a-d; uscite `p_h.json` e `p_h_uscita.txt`)
e `misura_e2.py` (E2; uscite `e2.json` e `e2_uscita.txt`). Nessuna
chiamata al modello, nessuna rete, nessun Postgres, nessun commit.
Copia del Chroma con il file dei contesti (1958 righe), copia di SQLite
in una cartella temporanea (`archivio_da`), modelli in locale; impronte
del Chroma vero (6 file) uguali prima e dopo. `RICERCHE_GRIGLIA` acceso
con "parole" e "significato" solo dentro il processo di misura, come in
`r2_griglia_accesa.py`: `src/config.py` non è stato toccato, e
`git status` è rimasto vuoto. Impronta del foglio H prima e dopo:
`c846c855…dc39`, quella registrata (sezione 8.1).

**Regole di lettura fissate prima di misurare** (approvate da chi
mantiene il progetto il 18/12/2026, prima del lancio):
1. **E2**: differenza netta tra radice provvisoria e Snowball, separata
   nel "primo giusto" e nel "tra i primi 3", come alla fermata 2 del 19e;
   persi e guadagnati sempre a parte, con i numeri di riga. "Primo
   giusto": il bando esatto (un gemello conta come sbagliato, come alla
   fermata 2).
2. **C2 e C4 come stato parziale**, finché manca S: l'unione di P ed R è
   un limite inferiore di C2; i concordi non attesi tra P ed R sono un
   minimo per C4 (S può solo aggiungere proposte e concordanze).
3. **Classi del motivo** (sezione 6.4), assegnate dallo script. Per P:
   nessuna radice della domanda negli avvisi della famiglia attesa →
   *parola assente dal testo dell'avviso*; radici presenti ma tutte in
   più di 3 famiglie → *radice in troppe famiglie*; più di 3 famiglie
   con una radice unica → *altro: P tace*; radici indicative ma posti
   occupati da altre famiglie → *altro: superata nell'ordine*. Per R:
   *altro: nei primi 10 ma non nelle prime 3*; *altro: non tra i 30
   candidati*. Non applicabili in questo giro: *testi spenti dal router* e
   *bando trovato, passo non salito* (servono S e il passo), *bando
   scaduto* (`ammesso` sempre vero), *gemello al posto del bando* (si
   conta per famiglia).

Fissata prima anche la condizione della descrizione (c): i voti del
riordinatore dal ricalcolo di R solo se i primi 10 coincidono con
`r_h.json` in tutte le 20 domande. Coincidono (fonte, numero del
frammento, bando), e coincidono anche le famiglie di R.

**Eccezione per E2** (approvata da chi mantiene il progetto il
18/12/2026, prima del lancio). Le 189 domande della taratura non sono
salvate da sole: stanno nei fogli dei fatti, che contengono anche la metà
di controllo. Le ha lette **solo il programma**, con la funzione della
fermata 2 (`domande` di `punteggio_bando.py`, importata e non
modificata), che tiene le sole righe della taratura con il file della
divisione; lo script si fermava se non erano 189. L'uscita stampata dal
caricamento è stata scartata; niente della metà di controllo è stato
stampato, salvato, contato o mostrato, nemmeno in un errore (un errore
si sarebbe riportato solo con il suo tipo); il foglio non è stato aperto
per leggerlo. **Motivo**: senza quel foglio E2 non si misura, e la
fermata 2 aveva letto la taratura nello stesso modo. È un'eccezione alla
lettera della condizione ("non si aprono le domande della metà di
controllo e i file che le contengono"), non al suo scopo: la metà di
controllo non è stata vista né misurata.

**Esito della regola della sezione 8.4**

| regola | esito |
|---|---|
| C1 identità | passata nelle parti senza modello (sezione 8.6); R ricalcolata uguale a `r_h.json` in 20 su 20 |
| C2 non perdere | **parziale: 9 su 14** con P ed R (limite inferiore); S non misurata per decisione (sezione 8.8) |
| C3 parole | **non passa: 5 su 14** (soglia 10); S non entra in C3, quindi è definitivo |
| C4 concordanza | **non passa già come minimo**: 10 concordi non attesi sulle 20 (soglia ≤ 1), 2 sulle 6 senza bando pertinente (soglia 0) |
| E2 libreria | **passa** (sotto) |
| E3 strada C | **passa: 7 su 8** (soglia 6) |
| memoria | **passa: 9,7 MB** trattenuti (limite 50) |

**E2 sulla taratura** (189 domande: 97 dei fogli, 92 a mano). Controllo
di riproduzione: `Punteggi` della fermata 2 sui frammenti di
`..\dati-grezzi\prova\19d\v0\` ridà **143** "primo giusto" (come la
sezione 12.3 di `piano-fermata-2.md`); "tra i primi 3" 178. Poi la
variante B sull'archivio di oggi (1958 righe, 22 bandi con frammenti),
cambiando solo la funzione radice. I numeri di riga sono la posizione da
1 a 189 nell'ordine di `domande("taratura")` (prima i fogli, poi le
domande a mano).

| | provvisoria | Snowball | netta | persi | guadagnati |
|---|---|---|---|---|---|
| primo giusto | 133 | 134 | −1 | 2, 81, 104, 121, 127, 128, 145, 155, 162, 179 | 4, 33, 62, 87, 103, 117, 123, 152, 153, 156, 165 |
| tra i primi 3 | 169 | 167 | +2 | 61, 104, 116, 132, 149 | 87, 105, 152 |

**E3 sulle 8 coppie.** Scritto prima di misurare, dal registro
(`..\dati-grezzi\prova\parole-ricerca\giudizi_strada_c_uscita.txt`, file
e pagine in `strada_c_stessa_2026-11-25.json`, colonna `uso` di
`documenti_bandi.csv` del 18/12/2026): **tutte e 8 stanno in file
"frammenti"** (miele, arnie, api e alveari negli allegati A1, A3, A4, A5
del decreto 14025; banda e banda musicale nell'allegato A del decreto
24161, oltre che nella pagina salvata; biblioteca nell'avviso di Cultura
Missione Comune; costumi nel DM 20-03-2025 n. 75). Soglia quindi 6 su 8.

| parola | radici (famiglie che le hanno) | bando atteso tra i proposti di P |
|---|---|---|
| miele | miel (2) | sì, 1° (con le risorse 9d883c) |
| arnie | arni (1) | sì, 1° |
| api | api (2) | sì, 1° (con i progetti sui dati) |
| alveari | alvear (1) | sì, 1° |
| banda | band (19) | **no: P tace** |
| banda musicale | band (19), musical (2) | sì, 1° (con la rievocazione) |
| biblioteca | bibliotec (1) | sì, 1° |
| costumi | costum (1) | sì, 1° |

**"banda", "bando" e "bandi" danno la stessa radice, `band`, presente
negli avvisi di 19 famiglie.** La regola non cambia; il limite va in
coda.

**Memoria e tempi** (descrizione, decisione 6). Indice di P con le
famiglie: 9,7 MB trattenuti, picco 15,5 MB, 6,8 s per costruirlo; 6995
radici, 20 famiglie con avvisi. Caricamento dei modelli 51 s; R da 6,1 a
7,4 s a domanda; la griglia da P ed R da 0,01 a 0,04 s a domanda; in
tutto 192 s.

**Tabella per domanda** (sezione 6.4, colonne che ci sono: P, R e la
loro unione; S manca). "La fa trovare": la ricerca senza la quale non si
trova più.

| n | bando atteso | P | R | P+R | la fa trovare | classe, P | classe, R | concordi non attesi |
|---|---|---|---|---|---|---|---|---|
| 1 | riproduttori | **sì** (allevatore, specie) | **sì** | sì | entrambe | — | — | risorse 9d883c |
| 2 | assegno GOL | no | no | **no** | nessuna | radice in troppe famiglie | nei primi 10, non nelle prime 3 | dopo la laurea |
| 3 | Pmi | no | **sì** | sì | significato | radice in troppe famiglie | — | — |
| 4 | Pmi (8cd3ac) | no | **sì** | sì | significato | radice in troppe famiglie | — | — |
| 5 | rievocazione | **sì** (spettacolo, romano, costumi) | **sì** | sì | entrambe | — | — | — |
| 6 | piani di welfare | no | no | **no** | nessuna | superata nell'ordine ("voucher", 3 famiglie) | nei primi 10, non nelle prime 3 | voucher per i familiari |
| 7 | obbligazioni | no | no | **no** | nessuna | radice in troppe famiglie | nei primi 10, non nelle prime 3 | risorse 9d883c; voucher per i familiari |
| 8 | progetti sui dati | no | **sì** | sì | significato | P tace (più di 3 famiglie con radice unica) | — | — |
| 9 | tirocinanti | no | no | **no** | nessuna | radice in troppe famiglie | nei primi 10, non nelle prime 3 | — |
| 10 | dopo la laurea | **sì** (solo "sì") | no | sì | parole | — | nei primi 10, non nelle prime 3 | — |
| 11 | operatore forestale | **sì** (boschi, caduti) | **sì** | sì | entrambe | — | — | — |
| 12 | turismo EU blending | no | no | **no** | nessuna | radice in troppe famiglie | non tra i 30 candidati | — |
| 13 | voucher per i familiari | **sì** (figli) | **sì** | sì | entrambe | — | — | piani di welfare |
| 14 | voucher Just in Time | no | **sì** | sì | significato | radice in troppe famiglie | — | assegno GOL; voucher per i familiari |

Per combinazione: P da sola 5, R da sola 8, P+R 9, su 14. Nelle 5
trovate da P, P propone il gemello giusto. Concordi con il bando atteso:
righe 1, 5, 11, 13. Che cosa mostrerebbe il riquadro con la regola della
sezione 6.2 e le sole P ed R (descrizione): nelle righe con almeno un
concorde, i soli concordi, quindi nelle righe 2, 6, 7 e 14 solo bandi non
attesi; nelle altre fino a 3 famiglie dall'unione (`p_h.json`, campo
`riquadro_P_R`).

**Le 6 domande senza bando pertinente: tutto ciò che esce.** P propone
sempre qualcosa (6 su 6), come R.

| n | P (parole del motivo) | R | concordi |
|---|---|---|---|
| 15 | educazione musicale ("abbonamento"); voucher per i familiari ("mi"); risorse ("montano", "fi") | risorse; punti digitale | **risorse** |
| 16 | parcheggi ("strada", "asfaltarla"); voucher per i familiari ("mi") | Pmi | — |
| 17 | voucher per i familiari ("figli", "mi"); Pmi ("usati"); progetti sui dati ("gratuitamente") | assegno GOL; riproduttori | — |
| 18 | voucher per i familiari ("mi"); dopo la laurea ("terziario"); piani di welfare ("anziani") | punti digitale; piani di welfare; turismo EU blending | **piani di welfare** |
| 19 | voucher per i familiari ("mi"); operatore forestale ("montana"); punti digitale ("montana") | risorse; Pmi | — |
| 20 | assegno GOL ("col", "affrontare"); punti digitale ("osservatorio"); voucher per i familiari ("mi") | risorse; tirocinanti | — |

**Descrizioni** (non sono regole della 6b; nessuna regola della 6.1 o
della 8.4 è cambiata dopo averle viste).

(a) **Riga 12, oltre i 30 candidati.** La stessa ricerca ibrida di oggi
su tutto l'archivio (1958 frammenti, ampiezza piena, senza riordino; sui
primi 30 l'ordine è uguale a quello di `recupera`). Il primo frammento
della famiglia attesa è al **52° posto** (densa #1528, lessicale #19);
nessuno nei primi 50, 3 nei primi 100 (posti 52, 75, 99), 128 in tutto.
Tra i primi cinque della famiglia (posti 52, 75, 99, 116, 129), il
migliore per significato è il 129°: 50° nella densa ma 1854° nella
lessicale. Il primo, 19° nella lista per parole (che la ricerca di oggi
prende fino al 20° posto), non sta nella lista per significato: con il
punteggio di una sola lista resta oltre il 30° candidato (dedotto
dall'ordine, non misurato a parte).

(b) **Il bando 9d883c e i piani di welfare.**
- 9d883c, "Contributi per uso e gestione sostenibile delle risorse
  genetiche…": in P nelle righe 1, 4, 7, 15; in R (prime 3) nelle righe
  1, 7, 12, 15, 19, 20; in tutte e due nelle righe 1, 7, 15. **Lo propone
  anche P**, non solo R, con parole come "allevatore", "specie",
  "tessuto", "srl", "montano". I frammenti che lo portano in R vengono
  sempre dallo stesso file, il testo coordinato del bando (classe
  "consolidato" nel registro), testo e non tabella, pagine 12-48, da 1100
  a 1400 caratteri circa. Frammenti di avviso: **157**, contro una
  mediana di **64,5** sui 22 bandi con avvisi.
- Piani di welfare (`…-c8bc42`): in P nelle righe 5, 13, 18; in R nelle
  righe 2, 3, 12, 13, 18; in tutte e due nelle righe 13 e 18. Frammenti
  dall'allegato del decreto 23619 (classe "avviso"), testo, pagine 7-15,
  da 1400 a 1500 caratteri circa. Frammenti di avviso: **69**, vicino
  alla mediana.

(c) **Voti del riordinatore sul primo frammento** (dal ricalcolo, primi
10 identici in 20 su 20). Nelle 14 domande con bando atteso: da 0,005 a
0,740, mediana 0,068. Nelle 6 senza: da 0,006 a 0,112, mediana 0,008.
**Si sovrappongono**: tutto l'intervallo delle 6 sta dentro quello delle
14; 4 delle 6 stanno sotto 0,009, e delle 14 solo la riga 5 (0,005). Nelle
14 il primo frammento è del bando atteso solo in 8; nella riga 12 non è
di un avviso. Solo numeri, nessuna soglia. Da ora i voti dei primi 10 si
salvano nelle misure (`p_h.json`).

(d) **P nelle 6 domande senza bando pertinente**: propone sempre da 2 a 3
famiglie (tabella sopra); il bando 9d883c lo propone in una sola di
queste (riga 15), R in tre (righe 15, 19, 20).

**Lettura dopo le uscite: le parole del parlato** (di Claude Code, scritta
come lettura e non come regola). La sezione 6.1 presuppone che le parole
comuni cadano da sole, perché stanno negli avvisi di molte famiglie.
Vale per le parole comuni negli avvisi, non per quelle del parlato, che
negli avvisi sono rare: la radice **"mi"** è indicativa e porta il bando
dei voucher per i familiari in **10 domande su 20** (righe 7, 11, 12, 14,
15-20); in 8 di queste è l'unica parola del motivo (righe 7, 11, 14, 15,
16, 18, 19, 20). Fanno lo stesso "sì", "potrebbe", "molti", "molto",
"spesso", "col"; la riga 10 è trovata da P solo per "sì". Le domande di H
sono scritte come parlerebbe una persona, gli avvisi in registro formale.
Pesa su C3 e su C4; non entra in nessuna regola, e H non si usa più per
giudicarne di nuove (sezione 8.1).

### 8.8 Chiusura della prima versione (18/12/2026)

**Decisione di chi mantiene il progetto (18/12/2026).** La prima
versione della griglia **non si adotta**. C3 non passa (5 su 14) e C4 non
passa già come minimo (10 concordi non attesi su 20, 2 sulle 6 senza
bando). **La colonna S non si misura e C2 resta parziale a 9 su 14: è una
decisione, non un esito**, presa perché nessun risultato di S porterebbe
a costruire il riquadro con questa versione. I giri 2 e 3 (sezione 13)
non si fanno. Il codice resta su `main` a interruttore spento
(`RICERCHE_GRIGLIA = ()`). L'idea **non è scartata**: resta aperta come
seconda versione della ricerca, un'ipotesi in `docs/coda.md`, "Ricerca,
seconda versione (ipotesi del 18/12/2026)", da scrivere come regole prima
di misurare e da provare solo su un insieme diverso da H.

**Lettura di chi mantiene il progetto (18/12/2026)**, scritta come
lettura e non come regola: il voto tra ricerche regge se ogni ricerca è
abbastanza buona, se gli errori sono indipendenti e se una ricerca può
tacere. Qui P fa 5 su 14; P ed R sbagliano insieme sullo stesso bando
molto grande (9d883c, righe 1, 7, 15); e nessuna delle due tace (P tace
in una sola domanda su 20, la riga 8, ed era una domanda con bando
atteso).

**Conteggio dei 10 concordi non attesi** (dal file `p_h.json` già
scritto, senza rilanciare misure; solo conteggio, nessuna regola). Le
parole sono quelle del motivo di P; R propone per significato e non ha
parole. Il tema vicino è giudicato da Claude Code sui soli titoli.

| riga | bando atteso | concorde non atteso | parole di P | dipende da | tema vicino all'atteso |
|---|---|---|---|---|---|
| 1 | riproduttori | risorse genetiche (9d883c) | allevatore, specie | contenuto | sì (allevamento) |
| 2 | assegno GOL | dopo la laurea | sì | solo parlato | dubbio (orientamento e formazione) |
| 6 | piani di welfare | voucher per i familiari | voucher, quotidiana | contenuto | sì (conciliazione vita-lavoro) |
| 7 | obbligazioni | risorse genetiche (9d883c) | srl | contenuto (sigla) | no |
| 7 | obbligazioni | voucher per i familiari | mi | solo parlato | no |
| 13 | voucher per i familiari | piani di welfare | figli, baby | contenuto | sì (conciliazione vita-lavoro) |
| 14 | voucher Just in Time | assegno GOL | molti, molto | solo parlato | sì (formazione per il lavoro) |
| 14 | voucher Just in Time | voucher per i familiari | mi | solo parlato | no |
| 15 | nessuno | risorse genetiche (9d883c) | montano, fi | contenuto | — |
| 18 | nessuno | piani di welfare | anziani | contenuto | — |

In tutto: **4 dipendono solo da parole del parlato** (righe 2, 7, 14 due
volte), **6 da parole di contenuto**; tra le 8 con un bando atteso, **4
sono di tema vicino** (righe 1, 6, 13, 14 GOL), 1 dubbio (riga 2), 3 no.
Il bando 9d883c è 3 dei 10.

## 9. Un bando concorde nella risposta (punto D)

Due forme:
- **D1, nei DATI**: il dettaglio del bando concorde si aggiunge, scritto
  dal programma, come per i bandi scelti (`blocchi_dei_bandi_scelti`);
- **D2, filtro sui frammenti**: restringe i frammenti al bando concorde.
  Contraddice la decisione 4 del 25/11/2026 ("filtro solo con un bando
  trovato per nome, mai su un candidato non scelto dall'utente").

Tutte e due cambiano la richiesta al modello. Servono: una base nuova
della M1; una regressione delle risposte contro la baseline
(`docs/piano-insieme-prova.md`) sui lotti già registrati, mai il lotto 4;
per D2 anche R1 in A con una regola scritta prima. **Prima ancora, il
filtro sugli scaduti nei frammenti (riga 164)**: oggi un bando concorde
scaduto entrerebbe nella risposta, contro la decisione 2 del 14/12/2026
(il caso dell'apicoltore). **Tappa a sé**, fuori dal tetto della 6b: si
apre dopo la 6b con C4 passato, dopo il passo 28, e con una decisione di
chi mantiene il progetto che precisi la regola del 25/11.

## 10. Giro 2: riquadro, registro, famiglie

### 10.1 Riquadro

`app/app.py`: il riquadro mostra i bandi della griglia con la regola della
sezione 6.2, ognuno con il motivo scritto dal codice (le parole trovate,
il file e la pagina) e lo stato (`stato_del_candidato`). Test con AppTest.
Il solo riquadro **non cambia R1** (A 74, B 85 su 97): i frammenti e la
richiesta al modello sono gli stessi; nella 6b R1 è un controllo di
identità (punto F). Accendere R "anche per queste domande" vuol dire due
cose diverse: R calcolata per la griglia, che non cambia niente nella
risposta; i frammenti di R dati al modello, che è il passo 28 e cambia la
richiesta (non R1).

### 10.2 Una famiglia, un posto

Oggi **no**: `candidati_della_domanda` restituisce il bando e i suoi
gemelli come voci separate (`selezione_bandi.py:120-123`), e ognuna occupa
un posto dei 3 del riquadro; il tetto della selezione conta i singoli
bandi. Le **edizioni** dello stesso bando non hanno una relazione propria:
diventano gemelli solo se i titoli passano la quota di 7/10 (con l'anno
diverso è probabile, non verificato). Regola proposta:
- nelle colonne della griglia e nel riquadro una famiglia occupa **un
  posto**, mostrato come una voce sola con i suoi membri e le differenze
  (`differenze`, D10 della tappa 7);
- la scelta resta per singolo bando dentro la famiglia (requisito del
  30/11/2026, `docs/piano-19e.md`, tappa 7);
- un test sul database in memoria con due edizioni dello stesso bando
  (2026 e 2027) controlla che diventino una famiglia; se non lo diventano,
  la relazione delle edizioni è una voce a parte, non della 6b.

### 10.3 La griglia nel registro delle domande

Il registro (`src/registro_domande.py`) ha già `candidati` e `proposti`
nella tabella `domande`, e in `segnali` le scelte nel riquadro,
"Seleziona", "Togli" e la categoria "Manca un bando che conosco". Manca la
griglia. Proposta, **senza scrivere su Postgres** (la scrittura dello
schema è un giro Manual a parte, di chi mantiene il progetto, come per il
passo 20):

- un campo nuovo in `CAMPI_DOMANDA`, `griglia`, di tipo `jsonb`, nullo a
  interruttore spento:
  ```
  {"versione": 1,
   "colonne": {"schede": [id...], "parole": [id...], "significato": [id...]},
   "famiglie": {"<id>": [id...]},
   "concordi": [id...],
   "mostrati": [id...]}
  ```
  solo identificativi di bandi; niente parole della domanda, niente testi
  (la domanda è già nel registro, con le regole del passo 20);
- che cosa l'utente ha scelto o scartato resta in `segnali` (scelta nel
  riquadro, "nessuno di questi", "Seleziona", "Togli"), già legato a
  `id_risposta`;
- schema: `ALTER TABLE registro.domande ADD COLUMN griglia jsonb;`, da
  far leggere e lanciare a chi mantiene il progetto; da verificare che
  l'utente di sola aggiunta del registro scriva la colonna nuova senza un
  permesso in più;
- un campo nuovo è una decisione (docstring del modulo): con il suo test
  e la M1.
Nessun dato personale: identificativi di bandi e di sessione casuale,
come oggi.

## 11. Disaccordo tra risposta e riquadro (punto E)

Nel giro 3, con la prova a mano, per ogni domanda una riga: la risposta
dice che non ci sono bandi (sì/no, con la frase); il riquadro propone un
bando pertinente (sì/no, quale); giudizio di chi mantiene il progetto. Si
conta quante domande hanno "nessun bando" nella risposta e un candidato
pertinente nel riquadro. È la misura del limite dichiarato del solo
riquadro (sezione 3); il passo 28 la deve far scendere.

## 12. Strade per la causa di fondo (punto G) e passo 28

| strada | costo | rischio | che cosa si rimisura |
|---|---|---|---|
| **G-a. Testi sempre accesi per le domande sui bandi**: in `prepara`, se il router chiama un'interrogazione sui bandi si cerca anche nei documenti, come D8 per i bandi scelti | poco codice; circa 10 frammenti in più a domanda, stima circa +0,02 $ da misurare; più tempo (non è un vincolo) | frammenti di bandi scaduti, quindi insieme alla riga 164; risposte più lunghe o miste | base nuova della M1; regressione delle risposte sui lotti registrati; R1 invariato; chiude la riga 79 |
| G-b. Istruzioni del router cambiate perché metta `documenti` a vero | una riga di prompt più una regressione | il router resta variabile; dipende dal modello | regressione obbligatoria contro la baseline |
| G-c. Schede che indicano dove cercare nell'avviso | grande; passi 22 e 24 | estrazione di pagine e paragrafi | dati e scheda |
| G-d. La griglia di questa tappa | sezioni 6-10 | aggira la causa, non la toglie | sezione 8 |

**Scelta: G-a insieme alla riga 164, come passo 28 della roadmap, subito
dopo la 6b** (decisione 9). G-a toglie la causa nel codice, senza modello
e senza la variabilità del router: le schede aggiungono informazione e non
spengono più i testi. La griglia del giro 1 dice se basta (prima parte,
sezione 8.2). Con i frammenti davanti il modello vede già il testo del
bando, e la concordanza nella risposta (sezione 9) serve meno. La riga 164
va insieme perché G-a porta frammenti a domande che non nominano un bando,
proprio il caso in cui la decisione 2 del 14/12 vuole fuori gli scaduti.

## 13. Giri, fermate, tetto

**Tetto: 3 giri.**

| giro | che cosa | modalità | fermate | costo |
|---|---|---|---|---|
| 1 | prima parte: R da sola su H (sezione 8.2); poi, secondo l'esito, P, test, E2, E3, colonna S con il router, griglia, C1-C4 | **Manual**: chiama il modello per la colonna S, e installa la libreria | dopo R da sola; dopo codice e test; prima delle chiamate al router (prezzo); alla tabella dei risultati | circa 0,6 $, tetto 1 $ |
| 2 | riquadro con la griglia, una famiglia un posto, campo `griglia` del registro (senza scrittura su Postgres), AppTest | Auto | test e schermate | 0 $ |
| 3 | prova a mano in locale (i 5 casi veri dell'11/12, le rievocazioni e 5 domande di H; le telecamere restano fuori perché la traccia viene dalla metà di controllo; correzione del 17/12/2026), conteggio della sezione 11 | **Manual**: chiama il modello e il giudizio è a mano | giudizio | circa 0,50 $ (circa 0,05 $ a domanda, dal giro A4) |

Fuori dal tetto: la scrittura dello schema del registro (giro Manual a
parte), l'accensione nel profilo `prova` (commit di chi mantiene il
progetto, con test e M1), il passaggio al server.

(18/12/2026) **I giri 2 e 3 non si fanno**: la prima versione della
griglia non è adottata, e la colonna S del giro 1 non si misura per
decisione (sezione 8.8). Il giro 1 si chiude qui, con un giro su 3.

**File che il giro 1 propone di toccare**, da approvare a inizio giro:
nuovi `src/ricerca_per_bando.py`, `tests/test_ricerca_per_bando.py` e un
file di test per l'aggancio; modificati `src/config.py` (interruttore e
profili), `src/chains/rag.py` (costruzione dell'indice e aggancio),
`requirements.txt` e `docker/requisiti-linux-py314.txt` (la libreria).
Nessun test esistente cambia.

(17/12/2026) **Differenza da quanto scritto sopra**: `RICERCHE_GRIGLIA`
sta in `src/config.py`, vuoto, ma **fuori da `PROFILI` e da
`INTERRUTTORI_DEI_PROFILI`**, come `FILTRO_SUI_GEMELLI` (decisione di chi
mantiene il progetto del 17/12/2026). Motivo: nei profili avrebbe fatto
cambiare tre test esistenti di `tests/test_profili.py` (gli interruttori
dei profili uguali ai valori di main; la riga del profilo scritta per
intero; gli interruttori del profilo ufficiale che non sono di sola prova
diversi da `()`), e nessun test esistente doveva cambiare. Fuori dai
profili resta vuoto anche con `prova` e `ufficiale`; un test nuovo lo
fissa. Accenderlo in un profilo resta un commit a parte, con test e M1, e
cambierà quei tre test.

## 14. Rischi

- **Bandi gemelli ed edizioni**: arrivano insieme; una famiglia un posto
  (sezione 10.2). Le edizioni si separano solo con la scadenza, cioè con
  il predicato `ammesso`.
- **Parole comuni a molti bandi**: oltre 3 famiglie non sono indicative,
  quindi P tace; R propone comunque. Le 6 domande senza bando pertinente
  dicono quanto rumore resta (C4).
- **Domande corte, gergo, sigle**: "api" come sigla; un errore di
  battitura dà una radice che non c'è, quindi P tace.
- **Archivio che cresce**: più bandi, meno radici indicative su tutto
  l'archivio; per questo il conteggio va ristretto ai bandi ammessi
  (sezione 6.3). L'indice di `rank_bm25` tiene un dizionario per
  frammento: oltre qualche migliaio di frammenti serve un indice invertito
  o il testo pieno di Postgres, che usa anch'esso Snowball (stessa soglia
  della decisione 1 del 25/11/2026).
- **Scaduti**: l'apicoltore avrà il bando apistico "scaduto il
  2026-12-04" nel riquadro (decisione 3). È coerente con la 6b; il filtro
  arriva con il passo 28.

## 15. Voci della ricerca già in coda: trovare o scegliere

Righe di `docs/modifiche-in-attesa.md`.

| riga | voce | fase |
|---|---|---|
| 8 | selezione dei bandi, filtro sul bando scelto, scelta tra gemelli, "quale bando?" | scegliere |
| 9 | domanda vaga: tre voci, consiglio su come farla | scegliere |
| 10 | "questo bando no" quando il filtro è giusto | scegliere |
| 11 | filtro sui gemelli con la scelta dell'utente | scegliere |
| 12 | apistici: l'app chiede quale azione | scegliere |
| 21 | parola chiave della domanda usata per cercare nel bando | trovare |
| 47 | tappa 6b (questo piano) | trovare |
| 48 | rimedi 2-5 del 19e | entrambi: 2 e 4 scegliere, 3 e 5 trovare |
| 49 | taglio a livelli (passo 24) | trovare |
| 50 | strade A e B, espansione, glossario | trovare |
| 51 | varianti del riordinatore | trovare |
| 52 | elenco dei bandi con avvisi al router, coerenza dopo il filtro, gemelli salvati | scegliere |
| 55 | router: strategia, elenco dei documenti | trovare |
| 56 | chi chiede (passo 18) | scegliere |
| 65 | fonti nuove e copertura | trovare (a monte) |
| 78 | bandi scartati fuori dai citati | scegliere |
| 79 | domande generali senza ricerca nei documenti | trovare (passo 28) |
| 86 | pertinenza per chi chiede decisa nel codice | scegliere |
| 92 | filtro sui bandi scelti più ricerca generale per gli altri | entrambi |
| 95, 96 | tasti "Seleziona" e bandi non pertinenti tra i citati | scegliere |
| 120, 122 | etichette dell'argomento generose; contesti che non nominano il bando | trovare |
| 125 | fatti 45 e 72 persi in A | trovare |
| 132, 140 | casi veri della 6b | trovare |
| 139 | meno candidati da riordinare | trovare (rischio di perdere) |
| 141, 142 | domanda precedente persa; risposte fuori dalla selezione | scegliere |
| 160, 162, 163, 164 | scaduti: cita solo gli aperti, menu, etichetta, fuori dai frammenti | scegliere |
| 166-174 | voci nuove di questo piano (174: bandi di prova costruiti per mettere in difficoltà la ricerca) | fase scritta in ciascuna; la 174 scegliere |

## 16. Soluzione migliore, a parte

**Calcolare R una volta sola e riusarla.** Nel giro 2 la colonna R della
griglia e i frammenti del passo 28 sono la stessa ricerca (percorso A,
riordinatore compreso). Se la griglia la calcola in `prepara` e conserva i
frammenti trovati, il passo 28 diventa quasi solo una scelta su che cosa
passare al modello: niente seconda ricerca, niente secondo riordino, e la
griglia salvata nel registro mostra esattamente i frammenti da cui viene
la colonna R. Costo: nel giro 2 la griglia tiene i primi 10 frammenti di
R, non solo i bandi delle prime 3 posizioni; nessun cambiamento alla
richiesta finché il passo 28 non lo decide.
