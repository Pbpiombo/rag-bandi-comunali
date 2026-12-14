# Piano del resto del passo 19e

Scritto il 25/11/2026, solo come piano: nessun codice, nessuna misura,
nessuna chiamata al modello. Fonti lette: `docs/roadmap.md` (passo 19,
"Decisioni prese"), `docs/coda.md` ("Passo 19d", punti 7, 10 e 13, voci
19-21; "Disegno dell'app (22/11/2026)"; "Ordine delle voci intorno alla
chiamata"; "Passo 19e, rimedio 1"; "Taglio dei documenti secondo la
struttura del bando"; "Risposte vere sulla demo"; "Ricerca per nome e
parole comuni"), `docs/fatto.md` (19d), `CLAUDE.md` ("Mai"), e il codice
di `src/config.py`, `src/retrieval.py`, `src/pgstore.py`,
`src/recupero_documenti.py`, `src/chains/rag.py`, `app/app.py`,
`scripts/ingestione/carica_avvisi.py`, `scripts/diagnostica/genera_contesti.py`
e `data/processed/documenti_bandi.csv`.

Le decisioni che il piano chiede a chi mantiene il progetto sono raccolte
in fondo ("Decisioni che aspettano chi mantiene il progetto").

## 1. Da dove si parte

Letto dal codice e dai file il 25/11/2026:

- **Nell'app non c'è l'ordine c-LR.** Il recupero dell'app è l'ibrido
  senza riordinatore (densa più BM25 unite con RRF, `src/retrieval.py`;
  su Postgres densa più testo pieno, `src/pgstore.py`). Il riordinatore
  (osiria) e i contesti per frammento esistono solo nello script di
  misura (`scripts/diagnostica/misura_recupero_avvisi.py`) e nei file
  fuori dal repository (`..\dati-grezzi\prova\19d\contesto\contesti.jsonl`,
  871 righe). c-LR vuol dire: contesto davanti al testo nella ricerca
  lessicale (L) e nel riordinatore (R).
- **Il controllo di coincidenza del 24/11 (20 su 20) non prova che l'app
  sappia fare c-LR**: lo script `controllo_contesto_app.py` passa alla
  catena gli ordini già calcolati (`ordini_c-LR_24-11.json`) e controlla
  solo il contesto con i vicini.
- **Il filtro per bando non c'è.** L'unico restringimento è `avvolgi`
  (`src/recupero_documenti.py`), che lavora sui titoli dei documenti e
  sul campo `fonte`, non su `id_bando`. Nella misura del 19d la
  condizione B usa `cerca_nel_bando` con l'`id_bando` del fatto, cioè
  il bando giusto dato dalla misura.
- **I vicini sono nel codice, spenti** (`SPOSTAMENTI_VICINI = ()` in
  `src/config.py`); su Postgres manca il modo di prendere un frammento da
  (fonte, chunk_num), quindi restano spenti anche a interruttore acceso.
- **"Non lo trovo" c'è già nelle ISTRUZIONI**: "Non trovo la risposta
  nei documenti disponibili." più una riga su cosa servirebbe, con la
  regola sulle risposte parziali. Nella misura dei vicini, in V0 tutti
  e 10 i casi "vicino" dichiaravano di non trovare o di avere la
  risposta incompleta.
- **Avvisi**: 25 righe nel registro, 17 con uso "frammenti" (871
  frammenti nel Chroma locale, 1187 in tutto con gli altri documenti),
  8 "solo_registro". Gli allegati A1 e A5 degli apistici (dove stanno
  arnie, miele, alveari) sono "frammenti"; l'allegato 1B del bando Pmi
  50 mila (dove sta "caldaia") è "solo_registro".
- **Online**: l'app usa `RecuperoPostgres` (`app/app.py`); la tabella
  `chunk` non ha gli avvisi (CLAUDE.md, "Mai").

## 2. Differenze tra i documenti e l'elenco del compito

1. **(a) "ordine c-LR nell'app" non è un interruttore**: sono tre pezzi
   (riordinatore nell'app, contesti caricati accanto ai frammenti,
   ricerca lessicale sul testo con il contesto). È la tappa più grande.
2. **(a) "77 su 98" è un numero in B**, cioè con il bando giusto già
   dato. Nell'app il bando lo sceglie il router più `trova_bandi`. Senza
   filtro (A) c-LR fa 71 su 98 (`coda.md`, voce 20, "Accanto"). Il numero
   dell'app starà tra i due, e dipende da quante volte il filtro prende
   il bando giusto.
3. **(d) "non lo trovo" e i rimedi 2 e 3 non sono la stessa cosa nei
   documenti.** La condizione per mettere online gli avvisi è il "non lo
   trovo" (decisione 2 del 19d); i rimedi 2 (segnale di scarsa fiducia) e
   3 (secondo tentativo) sono altre voci del 19e, in quest'ordine dopo i
   vicini. Il "non lo trovo" esiste già come regola delle ISTRUZIONI:
   nel piano diventa una misura (tappa 4), non un pezzo da costruire.
   I rimedi 2, 3 e 5 vanno dopo la chiamata.
4. **(e) il rimedio 4 non è la scelta del bando incerto.** Nella roadmap
   e in `coda.md` ("Passo 19d", punto 7) il rimedio 4 propone tre
   **argomenti dentro il bando** quando scatta il segnale di scarsa
   fiducia, quindi dipende dal rimedio 2. La scelta quando il **bando** è
   incerto è un'altra voce: "Idea per le domande ambigue" (21/11) e la
   decisione del 25/11 ("se è incerta sul bando, mostra i candidati e
   chiede quale"). Il piano tiene la seconda (tappa 7) e lascia il
   rimedio 4 dopo la chiamata.
5. **(c) i vicini sono misurati solo sull'ordine c-LR in B**
   (`src/config.py`, commento all'interruttore): accenderli senza c-LR e
   senza filtro non è la configurazione misurata.
6. **(g) la strada C sui frammenti copre 12 bandi, non 42.** La misura
   della strada C usava il testo completo (pagine salvate per 37 bandi,
   avvisi per 13). Le pagine salvate non sono in nessun indice; i
   frammenti degli avvisi coprono 12 bandi (17 file "frammenti").
   Arnie, miele, alveari, banda, biblioteca, costumi stanno in file
   "frammenti" (da ricontrollare uno per uno prima di misurare);
   "caldaia" no.
7. **Il numero della nota di metodo**: nel compito "8 su 11"; in
   `coda.md` ("Strada C, misura senza modello") con "almeno 2
   occorrenze" sono 10 coppie, 8 pertinenti, 2 no. Nella riga nuova ho
   scritto 10 coppie e 8 pertinenti.
8. **Roadmap non allineata**: dice "19e e 22, in un ordine che si decide
   ora" e "Stato al 23 novembre"; l'ordine nuovo (resto del 19e, poi
   passo 20, poi incrocio) è solo in `coda.md`. Aggiornare la roadmap è
   un compito a parte, da approvare.

## 3. Le tappe

Numerazione delle tappe di questo piano, non dei passi della roadmap.
Corrispondenza con l'elenco del compito: tappa 1 = (a), 2 = (b), 3 = (c),
4 = (d), 5 = (f), 6a e 6b = (g), 7 = (e) nel senso del punto 4 qui sopra.

Ogni tappa ha il suo interruttore in `src/config.py`, spento finché la
regola di chiusura non passa, come `SPOSTAMENTI_VICINI` e
`ACCORCIA_CITAZIONI`. Ogni script di misura apre una copia del Chroma,
mai l'originale (incidente del 24/11).

### Tappa 6a. Ripiego anche quando si trovano solo bandi scaduti ("caldaia")

Viene prima delle altre perché è piccola, non tocca gli avvisi e può
andare online da sola.

- **Cosa cambia**: `src/database/interrogazioni_bandi.py`
  (`dettaglio_bando`): se tutti i bandi trovati sono scaduti, si esegue
  anche il ripiego sul testo unito tra i non scaduti, e il blocco dei
  dati porta entrambe le cose (lo scaduto come scaduto, i candidati come
  candidati). Test nuovo in `tests/` sul database in memoria, che fallisce
  senza la modifica. Interruttore `RIPIEGO_ANCHE_CON_SCADUTI`.
- **Dipende da**: niente. **Sblocca**: la tappa 6b, che userà lo stesso
  punto di ingresso.
- **Misura, senza modello**: i tre insiemi (36 parole comuni, 116
  titoli, 12 parametri salvati) più le 46 parole della strada C, prima e
  dopo, con gli script di `..\dati-grezzi\prova\parole-ricerca\` e
  `..\dati-grezzi\prova\risposte-vere\2026-11-25\`. Prima di misurare si
  elenca quali righe cadono nel caso "solo scaduti".
- **Regola di chiusura**: cambiano solo le righe del caso "solo scaduti";
  i 116 titoli e i 12 parametri restano identici; nessun bando scaduto
  diventa "trovato" non scaduto. Atteso per "caldaia": lo scaduto del
  2021 resta mostrato come scaduto; un candidato aperto solo se il testo
  unito lo contiene (l'allegato 1B è "solo_registro", quindi è possibile
  che il risultato onesto sia "nessun candidato aperto").
- **Cosa può andare storto**: un candidato estraneo accanto allo scaduto.
  Si torna indietro con l'interruttore.
- **Punto di arresto**: tabella prima e dopo delle righe cambiate, esito
  di ruff e pytest.

### Tappa 1. Ordine c-LR nell'app

- **Cosa cambia**:
  - `src/riordino.py` (nuovo): il riordinatore osiria caricato una volta,
    con la stessa preparazione delle coppie della misura (contesto
    davanti, tetto di 512 token, 30 candidati).
  - contesti accanto ai frammenti: un campo `contesto` nei metadati dei
    frammenti degli avvisi, caricato da `contesti.jsonl` con uno script
    nuovo in `scripts/ingestione/` (scrive nel Chroma vero: copia di
    sicurezza prima, in `..\dati-grezzi\backup\`). I 36 frammenti con il
    contesto scartato restano senza, come nella misura.
  - `src/retrieval.py`: la ricerca lessicale sul testo con il contesto
    davanti (`testo_lessicale` della misura, spostata in `src/` con
    l'aggiornamento di chi la importa); il testo citato e verificato
    resta quello pulito.
  - `src/chains/rag.py` (`recupera`): candidati, poi riordino, poi k=10.
  - `src/config.py`: `ORDINE_C_LR = False`, `CANDIDATI_RIORDINO = 30`.
- **Dipende da**: la decisione sul motore online (sezione 5,
  "Cose che non tornano", punto 1). **Sblocca**: tappe 2, 3 e 5.
- **Misura, senza modello**: identità con gli ordini salvati della
  misura del 19d (`..\dati-grezzi\prova\19d\contesto\misure\`): il
  percorso dell'app, su una copia del Chroma, deve dare gli stessi primi
  10 frammenti nello stesso ordine, in A e in B (in B con l'`id_bando`
  del fatto passato a mano), sulle quattro serie (97 e 98 dei fogli, 92 e
  49 a mano). Non si sceglie niente: le serie spese servono solo come
  controllo di uguaglianza.
- **Regola di chiusura**: 100% degli ordini identici; quindi in B k=10
  77 su 98 sul controllo e 83 su 97 sulla taratura, in A 71 su 98. Ogni
  differenza si spiega una per una (per esempio parità di punteggio); se
  ne resta una non spiegata, non chiude. Con l'interruttore spento,
  contesto e frammenti identici al codice di oggi sulle 22 domande del
  controllo del 24/11. Tempo del riordino annotato (mediana attesa
  intorno ai 5,3 secondi in locale), senza veto.
- **Cosa può andare storto**: versioni diverse della libreria che
  cambiano i punteggi; contesti legati agli id dei frammenti della copia
  v0 che non corrispondono più al Chroma vero (si controlla prima, come
  il 24/11 per i testi). Interruttore `ORDINE_C_LR`.
- **Punto di arresto**: tabella delle identità per serie e condizione,
  tempi, esito di ruff e pytest.

### Tappa 2. Filtro per bando quando il bando è noto

- **Cosa cambia**: `src/chains/rag.py` (`prepara`: l'`id_bando` arriva
  dall'esito di `dettaglio_bando` al recupero), `src/recupero_documenti.py`
  (ricerca ristretta a un `id_bando`), `src/retrieval.py` (filtro su
  `id_bando` nella densa e nella lessicale, con i pesi BM25 calcolati su
  tutto l'indice come in `cerca_nel_bando`), `src/config.py`
  (`FILTRO_PER_BANDO = False`). Regole: un solo bando trovato per nome e
  con frammenti: filtro; due o tre: nessun filtro fino alla tappa 7;
  nessuno, o bando senza frammenti: ricerca in tutto, come oggi.
- **Dipende da**: tappa 1 (il 77 su 98 è c-LR in B). **Sblocca**: 3, 5, 7.
- **Misura senza modello**: sulle decisioni del router già salvate (226
  risposte dei lotti 1-3 e delle prove del 19e e della sospensione, più
  le 20 vere del 25/11), quale filtro prenderebbe l'app; lettura a mano
  dei casi filtrati.
- **Misura con il modello, solo router**: le 98 domande dei fogli e le
  49 a mano del controllo, per vedere se il bando del filtro è quello del
  fatto. Lancio di chi mantiene il progetto, con uno script da scrivere
  in questa tappa (in `..\dati-grezzi\prova\19e\`), con `--stima` e
  `--tetto-dollari`. Costo: il router è una chiamata corta; come tetto
  superiore, una risposta intera misurata il 24/11 costava circa 0,04 $,
  quindi 147 domande stanno sotto i 6 $, quasi certamente molto meno.
- **Regola di chiusura**: zero filtri su un bando sbagliato (un filtro
  sbagliato toglie tutti i frammenti giusti: errore grave); quota dei
  filtrati riportata senza soglia; numero dei fatti trovati con il
  filtro dell'app riportato come descrizione, atteso tra 71 e 77 su 98.
- **Cosa può andare storto**: i due bandi PMI con parole del titolo in
  comune (decreti 13512 e 9506); gli apistici in quattro parti (il filtro
  tiene tutte le parti; la domanda sull'azione resta, caso 70).
  Interruttore `FILTRO_PER_BANDO`.
- **Punto di arresto**: casi filtrati letti a mano, tabella del router
  sulle 147 domande, esito di ruff e pytest.

### Tappa 3. Vicini accesi

- **Cosa cambia**: `SPOSTAMENTI_VICINI = (-1, 1)`; su Postgres, se si
  resta sul motore di oggi, una query per prendere più frammenti da
  (fonte, chunk_num) in una sola chiamata, in `src/pgstore.py`.
- **Dipende da**: 1 e 2. **Sblocca**: 5.
- **Misura senza modello**: il controllo di coincidenza del 24/11 rifatto
  con gli ordini calcolati dall'app, non passati da file: 20 su 20.
- **Regola di chiusura**: 20 su 20 contesti identici a quelli delle
  risposte V1; testo dei frammenti non oltre il doppio (misurato 1,90).
- **Cosa può andare storto**: niente di nuovo rispetto al 24/11; si
  spegne con l'interruttore.
- **Punto di arresto**: esito del confronto.

### Tappa 4. "Non lo trovo", misurato

- **Cosa cambia**: niente nel codice, se la misura passa.
- **Dipende da**: 1, 2, 3. **Sblocca**: 5 (è la seconda condizione di
  CLAUDE.md).
- **Materiale**: le domande candidate sulle pagine di domande frequenti
  di Cultura e Sport Missione Comune
  (`..\dati-grezzi\manuali\2026-11-24\domande_candidate_2026-11-24.xlsx`),
  mai usate per misurare: alcune hanno la risposta solo nelle domande
  frequenti, non nell'avviso, e lì la risposta giusta è "non lo trovo" o
  una risposta parziale dichiarata. Si scelgono 20 domande con una
  regola scritta prima: 10 con la risposta nei frammenti passati al
  modello, 10 senza (deciso senza modello, guardando i frammenti).
- **Misura con il modello**: lancio di chi mantiene il progetto, con la
  catena dell'app su Chroma e le tre tappe accese; circa 0,84 $ per 20
  domande (costo vero di V1, 24/11). Lettura alla cieca come il 24/11.
- **Regola di chiusura**: sulle 10 senza risposta nei frammenti, nessuna
  risposta sbagliata data con sicurezza (una sola: si annota e si
  rilancia; due: non chiude); sulle 10 con la risposta, almeno 8 giuste
  con la fonte giusta.
- **Se non passa**: il rimedio 2 (segnale di scarsa fiducia) diventa
  condizione per la tappa 5, e la tappa 5 slitta dopo la chiamata.
- **Punto di arresto**: rapporto dei giudizi.

### Tappa 5. Avvisi nell'app online

- **Cosa cambia**: `scripts/ingestione/carica_avvisi.py`, opzione nuova
  per Postgres: copia dal Chroma testi, metadati (con `contesto`) e
  vettori, così i vettori sono gli stessi bit; prima toglie solo le righe
  degli avvisi (quelle con il metadato `sha256`), quindi si può
  rilanciare. Opzione di controllo dell'allineamento: confronta senza
  scrivere l'insieme (fonte, chunk_num, impronta del testo, impronta del
  contesto) tra Chroma e Postgres. `app/app.py` e `src/pgstore.py` solo
  secondo la decisione sul motore (sezione 5, punto 1).
- **Dipende da**: 1-4 chiusi e il via esplicito di chi mantiene il
  progetto (CLAUDE.md, "Mai"). **Sblocca**: 6b online, 7 con il filtro.
- **Misura**: identità degli ordini online contro quelli locali sulle 98
  e 49 domande del controllo (lancio di chi mantiene il progetto, con la
  rete; nessun modello di linguaggio); poi le 20 domande vere del 25/11
  rilanciate da chi mantiene il progetto sulla demo, lette a mano prima
  e dopo; tempi e memoria su Streamlit Cloud (sezione 4, domanda 4).
- **Regola di chiusura**: allineamento 1187 su 1187 righe uguali; ordini
  identici al locale (con il motore in memoria) o una regola nuova
  scritta prima della misura (con il motore di Postgres); sulle 20 vere
  nessuna risposta peggiorata e nessun dato sbagliato nuovo; tempo del
  recupero con il riordino sotto i 10 secondi di mediana su 10 domande;
  nessun riavvio dell'app per memoria su 20 domande di fila.
- **Come si torna indietro**: copia della tabella `chunk` prima del
  caricamento, in `..\dati-grezzi\backup\`; togliere gli avvisi è una
  sola cancellazione delle righe con `sha256`; gli interruttori delle
  tappe 1-3 tornano spenti con un riavvio.
- **Punto di arresto**: prima del caricamento, per il via; dopo, con
  allineamento, identità, tempi, memoria e la lettura delle 20 vere.

### Tappa 6b. Ricerca lessicale per bando (strada C)

- **Cosa cambia**: un indice lessicale a parte, con lo stemmer italiano
  (Snowball), sui frammenti degli avvisi, raggruppato per `id_bando`
  (punteggio del bando dai suoi frammenti migliori), usato solo nel
  ripiego di `dettaglio_bando` e solo tra i non scaduti. Il risultato
  usa il formato dei candidati già esistente (`trovato=False` e il
  motivo, "nell'avviso compare 'arnie' (allegato A1, pag. 4)"), così
  ISTRUZIONI non cambia. È un indice a parte: l'indice lessicale del
  recupero non si tocca, perché è quello misurato (tappa 1). File:
  `src/` (modulo nuovo o `src/retrieval.py`), `src/chains/rag.py`
  (le interrogazioni ricevono solo la connessione SQLite: il ripiego sui
  frammenti va chiamato da `prepara`), `src/config.py`,
  `requirements.txt` se serve una libreria per lo stemmer (da
  approvare).
- **Dipende da**: 6a; online, da 5 (arnie e miele sono negli allegati
  A1 e A5). **Sblocca**: 7 con candidati migliori.
- **Misura senza modello**: le 46 parole e i tre insiemi, prima e dopo.
  Prima di misurare si scrive, dal registro, quali delle 8 coppie
  pertinenti della strada C vengono da un file "frammenti".
- **Regola di chiusura**: i tre insiemi identici (il ripiego entra solo
  quando niente trova); per le parole che oggi non trovano niente, il
  bando pertinente tra i primi 3 candidati per almeno 6 delle coppie
  pertinenti che stanno nei frammenti (attese: arnie, miele, alveari,
  banda, biblioteca, costumi); al primo posto un bando non pertinente al
  massimo 2 volte. Nessuna soglia di occorrenze: si ordina, non si taglia.
- **Cosa può andare storto**: parole citate per escluderle (limite
  noto, voce del 25/11); sigle ("API"). Interruttore.
- **Punto di arresto**: tabella parola per parola.
- (14/12/2026) **Corretta**: la 6b non si aggancia al ripiego di
  `dettaglio_bando` ma a `prepara` (`src/chains/rag.py`), dopo le
  interrogazioni, e non dipende da quale interrogazione il router ha
  scelto. Motivo: per le domande che descrivono un bando senza nominarlo
  il router sceglie `bandi_per_beneficiario` con `"documenti": false`,
  quindi `dettaglio_bando` non è chiamato e il ripiego non entra mai (i
  due casi veri dell'11/12). Piano approvato, con la griglia di tre
  ricerche e la regola di chiusura nuova: `docs/piano-tappa-6b.md`.

### Tappa 7. Scelta del bando quando è incerto

- **Cosa cambia**: `app/app.py`: quando `dettaglio_bando` dà due o tre
  candidati (titoli simili o ripiego), l'app li mostra con "nessuno di
  questi"; la scelta va nello stato della sessione e diventa il filtro
  della tappa 2; la domanda si ripete. `src/chains/rag.py`, per passare
  il bando scelto. Test con AppTest. Interruttore.
- **Dipende da**: 2 (e 6b per candidati migliori). Può andare online
  dopo 6a anche senza avvisi, solo come scelta del bando.
- **Misura**: AppTest sul comportamento; lettura a mano sulle 46 parole
  e sulle 20 domande vere: ogni caso con due o tre candidati mostra la
  scelta, nessun caso con un solo bando trovato la mostra.
- (28/11/2026) Idea di chi mantiene il progetto, **famiglie di bandi**: al
  caricamento il codice riconosce i bandi quasi uguali (gemelli ed
  edizioni dello stesso bando in anni diversi) ed estrae le parole per cui
  differiscono. Nella tappa 7: la domanda di chiarimento scritta con le
  differenze vere ("commissioni di garanzia fino a 50 mila euro" o "costi
  di garanzia EU-Blending", non due titoli quasi uguali), e una tabella
  "in cosa differiscono" dai dati strutturati (beneficiari, importi,
  scadenze), con le fonti. I gemelli per titolo della fermata 2
  (`docs/piano-fermata-2.md`, sezione 13) sono il primo pezzo; l'ordine
  dei candidati viene dal punteggio per bando della 6b (decisione 10 dello
  stesso piano). Non cambia l'ordine delle tappe.
- (30/11/2026) Requisito di chi mantiene il progetto: quando il bando
  trovato ha un gemello, l'app presenta entrambi con una breve descrizione
  in parole semplici delle differenze, fondata sui dati strutturati e con
  le fonti, senza dire quale convenga; l'utente sceglie quale approfondire,
  e da lì si filtra sul bando solo. È il motivo per cui il filtro sui
  gemelli (`FILTRO_SUI_GEMELLI`) resta spento fino ad allora
  (`docs/piano-fermata-2.md`, 13.8).
- (30/11/2026) Requisito di chi mantiene il progetto, **le tre voci di ogni
  bando proposto**: per ogni bando proposto l'app mostra tre voci con
  l'etichetta in grassetto, scritte dal codice e sempre nello stesso
  ordine: "Perché te lo propongo", "Cosa va verificato", "Cosa non so".
  Ogni affermazione porta la fonte. Le voci compaiono sempre, anche vuote
  ("niente da segnalare"). "Cosa non so" non si toglie mai. L'elenco dei
  bandi è ordinato per pertinenza, senza punteggio numerico mostrato: un
  numero verrebbe letto come probabilità di ottenere il contributo e non
  avrebbe una fonte. Vale anche per la scheda per bando (passo 22 della
  roadmap; `docs/coda.md`, "Disegno dell'app (22/11/2026)").
- (30/11/2026) Annotazione di chi mantiene il progetto, **non tutte le
  coppie per titolo sono ambigue allo stesso modo**. Linee dello stesso
  bando (i due Pmi): stesso pubblico e stesso oggetto, l'utente può
  intendere l'una o l'altra. Bandi con lo stesso schema e oggetti diversi
  (Cultura e Sport Missione Comune): la parola che li distingue è
  l'argomento della domanda. Da distinguere guardando gli interventi nei
  dati strutturati, non solo il titolo. L'app non chiede "quale intendi?"
  quando la domanda permette già di capirlo. Numero della 2.3
  (`docs/piano-fermata-2.md`, 13.10): sulle 147 domande del controllo il
  router ha trovato per nome Cultura o Sport in 25 domande, e in **25 su
  25** era il bando del fatto (Pmi: 15 su 15, tutte del Pmi EU-Blending);
  tra le 20 vere, "Cultura Missione Comune" e "Sport Missione Comune"
  (V04, V05) e "il bando sui 50 mila" (V06) nominano il bando senza
  ambiguità. Oggi nessuno di questi filtra, per la decisione 13.8.
- (30/11/2026) Caso da tenere, **il filtro è giusto ma l'utente cerca
  altro**: la domanda vera V19 del 25/11 ("Il bando Punti Digitale Facile
  serve a installare nuove telecamere nel nostro comune?") nomina il bando,
  e il filtro su quel bando è giusto in tutte e due le corse della 2.3;
  ma chi chiede vuole le telecamere, e con il filtro il modello non vede
  gli altri bandi. L'app deve poter dire "questo bando no" e indicare dove
  cercare (la voce "Cosa non so" e i candidati della 6b). Dettaglio in
  `docs/coda.md`, "Fermata 2 del 19e, chiusura".
- (30/11/2026) **Quanto si mescolano i gemelli nella ricerca generale**,
  conteggio separato per coppia (giro 4.0 della fermata 4): riga del
  30/11/2026, ore 16:27, in fondo a `docs/piano-fermata-2.md`, 13.17. In
  breve, taratura / controllo: nei primi 10 il gemello dà il 18% / 19% dei
  frammenti per i Pmi e l'11% / 8% per Cultura e Sport; il primo frammento
  è del gemello in 5 su 42 / 7 su 30 domande dei Pmi e mai per Cultura e
  Sport. Ma con il riordino sul bando solo il gemello sbagliato prende un
  voto più alto del giusto in 22 su 30 / 14 su 25 casi di Cultura e Sport
  (9 su 42 / 15 su 30 per i Pmi). Nessuna etichetta dei fatti distingue
  oggetto e schema.
- **Punto di arresto**: esito dei test e una decina di schermate o
  testi letti.

## 4. Risposte alle domande

**1. Ordine e perché.** 6a, 1, 2, 3, 4, 5, 6b, 7. La 6a per prima
perché è piccola e indipendente. Poi 1-4 nell'ordine delle dipendenze:
il 77 su 98 vale con c-LR e il bando dato (1 e 2), i vicini sono misurati
solo lì (3), il "non lo trovo" si misura sulla catena finale (4). La 5
viene dopo, perché CLAUDE.md la condiziona a filtro, "non lo trovo",
rimisura e via esplicito. La 6b online richiede gli avvisi online. La 7
per ultima, perché è la più costosa da fare bene nell'interfaccia.
Online da sole: 6a; 7 nella versione senza avvisi. Solo insieme: 1, 2,
3 e 4 non hanno effetto online senza la 5 (i contesti esistono solo per
gli avvisi), e la 5 non può partire senza di loro.

**2. Cosa si misura davvero.** Forte: le identità senza modello (tappe 1,
3, 5): le serie spese servono a controllare che l'app riproduca la
misura, non a scegliere. Debole: quanto il filtro prende il bando giusto
su domande vere; il "non lo trovo" su 20 domande; il beneficio sulle
spese ammissibili; la scelta guidata. Da leggere a mano: le 20 domande
vere del 25/11 rilanciate da chi mantiene il progetto prima e dopo la
tappa 5; le domande sulle pagine di domande frequenti (tappa 4). Proposta
in più: prima della tappa 5, una ventina di domande nuove sulle spese
ammissibili dei 12 bandi con avvisi, scritte a mano e messe da parte
senza leggere le risposte: è l'unica misura nuova del difetto 1.

**3. Avvisi online.** CLAUDE.md: online solo nel 19e, insieme al filtro
per bando e al "non lo trovo", dopo la rimisura su Postgres e con il via
esplicito. Da decidere: se l'identità con il locale vale come rimisura
(sezione 5, punto 1); se i contesti, testo scritto da un modello e mai
mostrato, possono stare su Postgres. Spazio, stima non misurata: per
riga circa 1,5 kB di testo, 1,5 kB di vettore (384 numeri), 0,5-1 kB di
metadati e contesto, più l'indice; per 871 frammenti circa 5 MB. Il
Chroma locale intero (1187 frammenti) occupa 22 MB su disco. Il limite
del database nel piano gratuito di Supabase è da rileggere sulla pagina
ufficiale (in `coda.md` sono annotati solo pausa e memoria di
Streamlit): con 500 MB, che è il valore che ricordo ma non ho
verificato, oggi c'è margine; a mille bandi con 50 frammenti l'uno
(circa 250 MB) no. Allineamento: il caricamento copia dal Chroma, e il
controllo dell'allineamento confronta le impronte; si lancia dopo ogni
caricamento. Da zero: cancellazione delle righe degli avvisi e nuovo
caricamento; per tutto l'archivio, `TRUNCATE chunk`, `ingest_tutti` e
poi gli avvisi, sempre dopo una copia della tabella.

**4. Tempi e memoria su Streamlit Cloud.** Sappiamo: riordino c-LR in B
sul PC di chi mantiene il progetto, mediana 5,3 s e massimo 7,2 s sui
fogli, 5,6 e 7,2 a mano (voce 20); 4-5 s è il numero di c-0. Non
sappiamo: i tempi su Streamlit Cloud (processore condiviso), i tempi in A
(30 candidati da tutto l'archivio), la memoria di oggi dell'app (modello
di embedding già caricato) e quanto aggiunge il riordinatore; Streamlit
dà da 690 MB a 2,7 GB. Da misurare nella tappa 5: tempo del recupero e
del riordino stampato nel registro dell'app su 10 domande, memoria
occupata dopo il caricamento dei modelli, 20 domande di fila senza
riavvio. Il riordinatore online si scarica da Hugging Face a ogni avvio
(e HF_TOKEN non è ancora nei secrets).

**5. Cosa sostituirà il taglio a livelli.** I vicini (diventano i
fratelli sotto lo stesso genitore); i contesti per frammento (si
rigenerano dopo il nuovo taglio, a pagamento); i 512 token del
riordinatore con il contesto davanti; gli ordini salvati del 19d (non
varranno più). Restano: filtro per bando, caricamento su Postgres con il
controllo dell'allineamento, "non lo trovo", ricerca per bando della
strada C (cambia solo l'indice), scelta del bando. Quindi: nessun
avviso nuovo e nessuna generazione di contesti nuova prima del taglio a
livelli; nella tappa 1 si caricano solo gli 871 contesti esistenti; si
investe nel caricamento ripetibile (tappa 5), che serve anche dopo.

**6. Giri di lavoro.** 6a: 1. Tappa 1: 2-3. Tappa 2: 1-2 più il lancio
del router. Tappa 3: mezzo. Tappa 4: 1 più la lettura. Tappa 5: 2-3.
Tappa 6b: 1-2. Tappa 7: 2. Totale 10-15 giri. Rischio di triplicare:
tappa 1 (riordinatore e contesti nell'app, come nel 19d), tappa 5 (prima
volta online con modelli nuovi: memoria, rete, Supabase), tappa 7
(interfaccia e stato della sessione). Basso nelle tappe 3, 4 e 6a.

**7. Perimetro ridotto prima della chiamata.** 6a, 1, 2 (solo bando
trovato per nome, nessuna scelta), 3, 4, 5. È l'unica strada che
attacca il difetto 1 (profondità sulle spese ammissibili), che nelle 20
risposte vere pesa di più (5 risposte oneste ma generiche) del difetto 2.
Del difetto 2 entra solo la 6a; arnie e miele restano un limite
dichiarato con la causa misurata. Non si accorcia togliendo la tappa 1:
la configurazione decisa per gli avvisi è c-LR, e i vicini sono misurati
solo lì. Se non basta il tempo neanche per questo, prima della chiamata
va solo la 6a, e gli avvisi si mostrano al consulente pilota in locale.
Il passo 20 e l'incrocio delle ricerche, nell'ordine nuovo, vengono
dopo: con il perimetro ridotto è probabile che il passo 20 non entri
prima della chiamata.

## 5. Cose che non tornano

1. **Il motore online non è quello misurato.** Su Postgres la ricerca
   per parole è il testo pieno con le parole in OR e `ts_rank_cd`, non
   BM25, e la ricerca per significato passa da un indice HNSW
   approssimato; la misura del 19d usa BM25 e la ricerca esatta. Il 77
   su 98 non si trasferisce.
   - Alternativa A, portare c-LR su Postgres e rimisurare: scala meglio;
     ma due motori da mantenere, numeri locali che non valgono online,
     una regola nuova da scrivere e una misura nuova con la rete.
   - Alternativa B, Postgres solo come archivio: all'avvio l'app legge
     dalla tabella testi, metadati e vettori e cerca in memoria con lo
     stesso codice del locale (BM25 e prodotto scalare esatto, come la
     misura): la rimisura diventa un controllo di identità, i vicini non
     hanno bisogno di query nuove, il filtro è lo stesso. Contro: memoria
     e tempo di avvio crescono con l'archivio (oggi pochi MB; a 50.000
     frammenti circa 150 MB) e non è la via che il README descrive.
   - Alternativa C, tenere il motore di Postgres e accettare un numero
     nuovo: meno codice, ma un numero non confrontabile con il 19d.
   - Sceglierei B, fino al taglio a livelli o a qualche migliaio di
     frammenti. Serve il via di chi mantiene il progetto, anche per dire
     se l'identità vale come la "rimisura su Postgres" di CLAUDE.md.
2. **Il filtro dipende dal riconoscimento del bando**, che oggi non
   trova i bandi descritti con parole comuni: proprio i casi della strada
   C restano senza filtro. Alternative: filtro solo con un bando trovato
   per nome (sicuro, copre meno); filtro anche sul primo candidato del
   ripiego (copre di più, rischia il filtro sbagliato, errore grave);
   filtro dalla scelta dell'utente (tappa 7). Sceglierei la prima subito
   e la terza con la tappa 7; mai il filtro su un candidato non scelto.
3. **La strada C sui frammenti non vede le pagine salvate**, e "caldaia"
   sta in un file "solo_registro". Alternative: frammenti degli avvisi
   soli (subito, 12 bandi); aggiungere il testo delle pagine salvate
   come documenti (copre 37 bandi in più, ma è altro testo online e un
   caricamento in più, da decidere); caricare come frammenti anche gli
   allegati "solo_registro" (cambia il registro, con ricadute sulla
   misura del 19d). Sceglierei la prima prima della chiamata e le pagine
   dopo, con una decisione.
4. **I contesti sono legati agli 871 frammenti della copia v0** e scritti
   da un modello. Un avviso nuovo o un nuovo taglio li rende da
   rigenerare. Alternative: caricare gli 871 e fermare gli avvisi nuovi
   fino al taglio a livelli; oppure generare i contesti a ogni avviso
   nuovo con lo script esistente (costo piccolo, ma lavoro buttato al
   taglio). Sceglierei la prima.
5. **Memoria su Streamlit**: oggi si installano anche le librerie CUDA
   (circa 2,5 GB, voce "App online più leggera"), e il riordinatore
   aggiunge un secondo modello. Se l'app supera la memoria, la demo cade.
   Alternative: misurare nella tappa 5 e tornare indietro se serve;
   oppure fare prima "App online più leggera" (torch solo per processore).
   Sceglierei di misurare prima di caricare: avvio dell'app con il
   riordinatore e senza avvisi, a interruttori spenti tranne il modello
   caricato.
   (27/11/2026) Superata: con la riga di torch per processore in
   `requirements.txt` le librerie CUDA non si installano più (online,
   dal primo riavvio dopo il push), e la memoria è stata misurata nella
   prova del 25/11/2026 (`docs/prova-memoria.md`).
6. **Licenza e scaricamento del riordinatore** online: nel 19d è stato
   scaricato una volta come eccezione alla rete; online si scarica a ogni
   avvio. Da verificare la licenza del modello osiria prima della tappa
   5 (verifica sulla pagina del modello, non fatta).
7. **Il rimedio 4 e il passo 22**: la scheda del bando, quando c'è,
   sostituisce frasi come "non trovo l'elenco delle spese ammissibili"
   (regola del 25/11). L'ordine tra il 22 e il filtro resta non deciso
   in roadmap.

## 6. Un'impostazione migliore

Invece di sette tappe con una sola uscita online alla fine, due rilasci:

- **Rilascio 1, subito**: la 6a, online da sola.
- **Rilascio 2, un pacchetto**: "un solo motore, due archivi"
  (alternativa B del punto 1): si sposta in `src/` il motore della misura
  (BM25, prodotto scalare esatto, contesto, riordinatore, filtro per
  `id_bando`, vicini), che legge i frammenti dal Chroma in locale e da
  Postgres online. Le tappe 1, 2, 3 e 5 diventano lo stesso lavoro, e
  la loro misura diventa una sola prova di identità con gli ordini del
  19d, in locale e online. La tappa 4 resta la sola misura con il
  modello prima di accendere. Rischio: è un cambio più grande in un solo
  giro; si contiene tenendo il motore attuale dietro un interruttore
  finché l'identità non passa.

## 7. Decisioni che aspettano chi mantiene il progetto

1. Motore online: A, B o C (sezione 5, punto 1), e se l'identità con il
   locale vale come rimisura per CLAUDE.md.
2. Contesti scritti da un modello su Postgres: sì o no.
3. Ordine delle tappe e perimetro prima della chiamata (sezione 4,
   domande 1 e 7); in particolare se il passo 20 può scendere dopo la
   chiamata.
4. Filtro solo con bando trovato per nome, per ora (sezione 5, punto 2).
5. Strada C sui soli frammenti prima della chiamata; pagine salvate dopo
   (punto 3).
6. Niente avvisi nuovi né contesti nuovi prima del taglio a livelli
   (punto 4).
7. Prima la prova di memoria su Streamlit o prima "App online più
   leggera" (punto 5).
8. Le venti domande nuove sulle spese ammissibili, scritte a mano prima
   della tappa 5 (sezione 4, domanda 2).
9. Libreria per lo stemmer in `requirements.txt` (tappa 6b).
10. Aggiornamento della roadmap con l'ordine nuovo, come compito a parte.

## 8. Decisioni del 25/11/2026

Decise da chi mantiene il progetto il 25/11/2026, dopo la lettura di
questo piano. Le sezioni 1-7 restano come erano: dove questa sezione le
contraddice, vale questa.

**Contesto nuovo.** La chiamata con il consulente pilota della prima
settimana di dicembre serve a raccogliere informazioni (cosa chiede, da
quali fonti), non a mostrare una demo finita. L'obiettivo è un'app che
il consulente pilota possa provare tra gennaio e febbraio 2027, con
buone fonti e buona qualità di risposta. Quindi il 19e si fa intero e
bene, senza perimetro ridotto e senza scadenza: la sezione 4, domanda 7,
è superata.

### Le decisioni

1. **Motore online: alternativa B, nella forma della sezione 6** (un
   solo motore, due archivi). L'identità degli ordini con il locale vale
   come la "rimisura su Postgres" di CLAUDE.md. È una soluzione
   provvisoria fino al taglio a livelli (passo 24) o a qualche migliaio
   di frammenti: allora si rivaluta l'alternativa A. Testo proposto per
   CLAUDE.md qui sotto, da approvare; CLAUDE.md non è stato modificato.
2. **Contesti scritti dal modello su Postgres: sì**, con origine
   "modello", usati solo per cercare (ricerca per parole e
   riordinatore), mai citati né mostrati; il verificatore lavora solo
   sul testo pulito. Un test lo fissa: si scrive nella fermata 1, quando
   il campo `contesto` entra nel codice, perché un test scritto oggi non
   potrebbe fallire senza la modifica. Il test controlla che, con un
   frammento che ha nel contesto un numero assente dal testo, il numero
   non compaia nel contesto dato al modello di risposta, né nel testo
   dato al verificatore, né nelle fonti mostrate.
3. **19e intero, nessun perimetro ridotto.** Il passo 20 viene dopo il
   19e.
4. **Filtro solo con un bando trovato per nome**, mai su un candidato
   non scelto dall'utente. Con la tappa 7, anche il bando scelto
   dall'utente.
5. **Strada C sui frammenti degli avvisi.** Le pagine salvate dopo, con
   una decisione a parte.
6. **Nessun avviso nuovo e nessun contesto nuovo prima del taglio a
   livelli.**
7. **Prova di memoria su Streamlit subito dopo la 6a**, prima del
   resto; torch solo per processore da fare comunque. Progetto della
   prova qui sotto.
8. **Venti domande nuove sulle spese ammissibili: sì.** Regola di
   divisione qui sotto, correzione b.
9. **Libreria per lo stemmer**: si decide alla 6b.
10. **Roadmap**: aggiornata il 25/11/2026 con l'ordine nuovo.

### Verifiche sulle pagine ufficiali (25/11/2026)

Fatte da chi mantiene il progetto il 25/11/2026, riportate qui:

- il riordinatore osiria è sotto licenza MIT (scheda del modello su
  Hugging Face). Il progetto usa la versione L12:
  `osiria/minilm-l12-h384-italian-cross-encoder` (`RIORDINATORI` e
  `RIORDINATORE_PICCOLO` in `scripts/diagnostica/misura_recupero_avvisi.py`);
  nella cache locale occupa 129 MB;
- il piano gratuito di Supabase dà 500 MB di database per progetto e 5
  GB di traffico in uscita. Questo sostituisce il "500 MB che ricordo ma
  non ho verificato" della sezione 4, domanda 3.

### Traffico in uscita per avvio, con il motore in memoria

Stima, non misurata. A ogni avvio l'app legge tutta la tabella `chunk`:
testo (circa 1,5 kB), metadati (circa 0,5 kB), contesto per gli avvisi
(circa 1 kB) e vettore di 384 numeri. Il vettore pesa circa 1,5 kB in
forma binaria, circa 4 kB se arriva come testo (il formato predefinito
di psycopg per i risultati). Per 1187 righe: da 4 a 8 MB per avvio. Con
5 GB al mese sono da 600 a 1200 avvii al mese, più le altre
interrogazioni. Un avvio c'è a ogni riattivazione dopo la pausa di 12
ore, a ogni riavvio dal pannello e a ogni nuovo contenitore. Da misurare
nella prova di memoria (sotto) e di nuovo nella fermata 5: byte letti
per avvio e numero di avvii in una settimana. Accorgimento già previsto:
leggere i vettori in forma binaria.

### Testo proposto per CLAUDE.md, sezione "Mai"

Voce di oggi:

> - Caricare gli avvisi dei bandi su Postgres (l'app online) fuori dal passo
>   19e. Il 19d è chiuso sotto soglia (23/11/2026): gli avvisi vanno online
>   solo insieme al filtro per bando e al "non lo trovo", dopo la rimisura
>   su Postgres prevista nel 19e e con il via esplicito di chi mantiene il
>   progetto. Fino ad allora stanno solo nel Chroma locale.

Voce proposta:

> - Caricare gli avvisi dei bandi su Postgres (l'app online) fuori dal passo
>   19e. Il 19d è chiuso sotto soglia (23/11/2026): gli avvisi vanno online
>   solo insieme al filtro per bando e al "non lo trovo", dopo la rimisura
>   su Postgres prevista nel 19e e con il via esplicito di chi mantiene il
>   progetto. Fino ad allora stanno solo nel Chroma locale. Con il motore in
>   memoria (un solo motore, due archivi: `docs/piano-19e.md`, "Decisioni
>   del 25/11/2026") la rimisura è l'identità degli ordini: l'app online
>   deve dare, sulle serie del 19d, gli stessi primi 10 frammenti nello
>   stesso ordine dell'app in locale. Se cambia il motore (taglio a
>   livelli, ricerca fatta da Postgres), serve una rimisura nuova con una
>   regola scritta prima.

Voce nuova proposta, nella sezione "Principi del progetto":

> - I contesti per frammento scritti da un modello servono solo a cercare:
>   non si citano, non si mostrano e non arrivano al verificatore, che
>   lavora sul testo pulito del frammento.

### Correzione a: il rilascio 2 in fermate

Sostituisce l'elenco delle tappe 1, 2, 3 e 5 della sezione 3 e il
rilascio 2 della sezione 6. Ordine complessivo del resto del 19e:

0. **Tappa 6a**: fatta il 25/11/2026 (sezione 9).
1. **Prova di memoria su Streamlit e torch solo per processore** (sotto).
   Arresto: tabella di memoria, tempi e traffico; proposta della modifica
   a `requirements.txt`. Fatta il 25/11/2026 (`docs/prova-memoria.md`):
   motore in memoria e requisiti della versione 2, riga di torch per
   processore su `main` il 27/11/2026.
2. **Le venti domande sulle spese ammissibili**, scritte e messe da
   parte prima di cambiare il motore (correzione b), con la registrazione
   "prima" sull'app di oggi, lanciata da chi mantiene il progetto (circa
   0,04 $ a domanda, dal costo vero di V0 e V1 del 24/11: circa 0,80 $).
   Arresto: domande salvate, risposte non lette fino alla fermata 5.
   In corso dal 27/11/2026: foglio da riempire e script della
   registrazione pronti, tutte e venti le domande scritte a mano (la
   proposta della sezione 10, non le 14 del foglio delle candidate).
   "Prima" con la catena dell'app collegata a Postgres, data fissata al
   25/11/2026; dettaglio in `coda.md`, "Venti domande sulle spese
   (27/11/2026)".
   (28/11/2026) Foglio bloccato: 20 domande, impronta `21a6ae5a…78e58a2`,
   copia di sola lettura accanto. Regola di lettura aggiornata prima di
   qualunque risposta, con due categorie in più ("non c'è in modo
   esplicito, ma riporta la regola più vicina con la fonte" e "conclude
   senza fonte", che è un difetto). Resta da fare: il lancio del "prima"
   da parte di chi mantiene il progetto (`--versione prima --recupero
   postgres --data 2026-11-25`, tetto 1,50 $; stima 0,73-0,87 $), sul
   commit dei documenti di oggi e con la cartella di lavoro pulita.
   (28/11/2026) "Prima" registrato: 20 su 20, costo 0,976 $; dettaglio in
   `coda.md`, "Venti domande sulle spese (27/11/2026)".
3. **Fermata 1: motore della misura in `src/`.** BM25 e prodotto
   scalare esatto in memoria, contesto davanti al testo nella ricerca per
   parole, riordinatore osiria L12 su 30 candidati, k=10; letto dal
   Chroma in locale. Dietro un interruttore; spento, l'app resta quella
   di oggi. Sotto-fermata, correzione d: prima di scrivere il campo
   `contesto` nel Chroma vero, copia di sicurezza in
   `..\dati-grezzi\backup\` e **fermata per il via** di chi mantiene il
   progetto. Regola di chiusura: quella della tappa 1 (identità al 100%
   con gli ordini salvati del 19d sulle quattro serie, in A e in B;
   interruttore spento identico al codice di oggi sulle 22 domande del
   24/11); più il test della decisione 2. Arresto: tabella delle
   identità, tempi, ruff e pytest.
   (28/11/2026) Piano di dettaglio in `docs/piano-fermata-1.md`: prova
   zero riuscita (lo script di misura di oggi riproduce il 19d sulla metà
   di controllo, 147 su 147 righe a k=10 e a k=15, in A e in B); fermata in
   sei sotto-fermate, dalla 1.0 alla 1.5; contesti in un file a parte
   invece che nel campo del Chroma (strada 2, da decidere); decisioni in
   attesa nella sezione 10 di quel piano.
   (28/11/2026) **Fermata 1 fatta.** Motore in memoria e riordino in
   `src/motore.py`, collegati all'app dietro `ORDINE_C_LR`, che resta
   spento; contesti nel file `data/db/contesti_avvisi.jsonl` (strada 2,
   decisa il 28/11), il Chroma vero mai scritto, quindi la sotto-fermata
   della correzione d non è servita. Identità: 336 ordini su 336 in A e in
   B sulle quattro serie (codice sugli ingressi della misura), 49 su 49
   dall'archivio Chroma e attraverso la catena; interruttore spento
   identico al codice di prima, 22 su 22. Con Postgres acceso (la demo)
   l'interruttore non ha effetto fino alla fermata 5. Cinque giri contro
   i 4,5-6 stimati, nessun giro di correzione. Dettaglio in
   `docs/piano-fermata-1.md`, sotto-fermata 1.5. Piano della fermata 2 in
   `docs/piano-fermata-2.md`.
4. **Fermata 2: filtro per bando** (solo bando trovato per nome, con
   frammenti). Regola di chiusura della tappa 2: zero filtri su un bando
   sbagliato, sulle decisioni del router salvate e sul lancio del solo
   router per le 147 domande del controllo (lanciato da chi mantiene il
   progetto, con `--stima` e `--tetto-dollari`, tetto superiore 6 $).
   Arresto: casi filtrati letti a mano, tabella del router.
   (30/11/2026) **Fermata 2 fatta.** Filtro per bando nell'app dietro
   `FILTRO_PER_BANDO` (con `ORDINE_C_LR`), solo sui bandi trovati per nome
   con la regola stretta, con avvisi e **senza gemelli**; sui gemelli
   (`FILTRO_SUI_GEMELLI`) nessun filtro fino alla tappa 7. I tre
   interruttori restano spenti fino alla fermata 5. Identità in B 209 su
   209; router dell'app in due corse: zero filtri sbagliati (147 e 140
   domande del controllo), 3 filtri giusti sulle vere in tutte e due;
   fatti trovati a k=10 sul controllo 115 su 147, contro 109 senza filtro
   e 119 con il bando dato. Sette giri contro i 4,5-5,5 stimati, zero giri
   di correzione. Decisioni ancora aperte: la parola sola (la regola
   proposta non toglie nessun filtro oggi); il controllo di coerenza dopo
   il filtro con i voti del riordinatore (il rimedio 2 applicato al
   filtro: ferma il 16,3% dei filtri sbagliati simulati sulla taratura,
   quasi nessuno sui gemelli, quindi non regge nella forma misurata);
   l'elenco dei bandi con avvisi passato al router (con la tappa 6b);
   "punto" e "punti" nelle parole simili; la fusione di `cerca_nel_bando`;
   la regola della fermata 3 (sotto). Dettaglio in
   `docs/piano-fermata-2.md`, 13.15-13.17.
5. **Fermata 3: vicini accesi.** Regola di chiusura della tappa 3 (20
   su 20 contesti identici a V1, con gli ordini calcolati dall'app;
   testo dei frammenti non oltre il doppio). Con il motore in memoria
   non serve una query nuova su Postgres. Arresto: esito del confronto.
   (30/11/2026) **La regola va riscritta prima di cominciare**, con le
   regole scritte prima di misurare. Motivi, verificati sui file il
   30/11/2026:
   - i 20 contesti V1 del 24/11 sono tutti in B, con il bando del fatto
     dato (`ordini_c-LR_24-11.json`, "c-LR tutte in B"), e 10 delle 20
     domande sono di bandi gemelli (Pmi 8, Cultura 1, Sport 1): con il
     filtro sui gemelli spento l'app per quelle dà la ricerca generale
     (A), quindi i contesti non possono essere identici a V1 per
     costruzione. I vicini non sono mai stati misurati in A (sezione 2,
     punto 5), e in A passa oggi la maggior parte delle domande (82 su
     140 non filtrate nella seconda corsa della 2.3);
   - il codice del 24/11 dava i vicini ai frammenti con `id_bando`, cioè
     anche al documento di sempre `mercati-rionali-2026`; dal 27/11/2026
     (`e_frammento_di_avviso`, commit `95b1b94`) li dà solo ai frammenti
     con `sha256`. Sui 20 contesti V1 la differenza non pesa (in B i
     mercati rionali non compaiono mai tra i primi 10: 0 ordini su 336
     del riferimento), ma in A sì: compaiono tra i primi 10 in 12 ordini
     su 336. Un confronto in A va fatto contro la regola di oggi, non
     contro il codice del 24/11;
   - "con gli ordini calcolati dall'app" va precisato: con il router
     fisso e il bando del fatto dato (B per i bandi senza gemelli, A per i
     gemelli) o con le decisioni salvate della 2.3;
   - la soglia "non oltre il doppio" (1,90 misurato) è anch'essa misurata
     solo in B, su 10 frammenti di un bando solo; in A i frammenti vengono
     da più documenti e il rapporto può essere diverso.
   Proposta da approvare: identità contro V1 solo per le domande dei bandi
   senza gemelli (10 delle 20), con gli ordini calcolati dall'app; per i
   gemelli e per la ricerca generale una misura nuova del rapporto del
   testo e dei vicini dati ai mercati rionali (attesi zero), con una
   regola scritta prima.
   (30/11/2026) Proposta superata dalla regola qui sotto; resta come riga
   storica.
   (30/11/2026, ore 12:42) **Regola di chiusura della fermata 3**, decisa
   da chi mantiene il progetto e scritta prima di qualunque misura e di
   qualunque codice della fermata. Sostituisce la regola della tappa 3
   (sezione 3) e quella del punto 5 qui sopra. Tre prove.
   - **Prova 1, il codice dei vicini (livello motore).** Con il bando del
     fatto dato direttamente al motore, senza passare dalla decisione
     dell'app sul filtro, e con i valori di `SPOSTAMENTI_VICINI` del 24/11
     (`(-1, 1)`): i contesti delle 20 domande devono essere identici ai 20
     contesti V1 del 24/11 (`..\dati-grezzi\prova\19e\risposte\V1\`).
     Atteso 20 su 20, gemelli compresi, perché a questo livello i gemelli
     non contano. Se una differenza viene solo dalla regola del 27/11
     (vicini solo ai frammenti con `sha256`) va dimostrato frammento per
     frammento, e si riporta: non si aggiusta niente.
   - **Prova 2, la strada dell'app.** Con router fisso (nessun modello),
     `ORDINE_C_LR`, `FILTRO_PER_BANDO` e i vicini accesi solo dentro lo
     script di prova, mai in `src/config.py`: per le 10 domande dei bandi
     senza gemelli il contesto prodotto dall'app è identico a V1 (atteso 10
     su 10); per le 10 dei gemelli l'app non filtra e fa la ricerca
     generale (atteso 10 su 10 non filtrate).
   - **Prova 3, la ricerca generale.** Su tutte le domande della metà di
     taratura, in ricerca generale con i vicini accesi:
     a) proprietà certe, attese senza eccezioni: ogni vicino aggiunto è
        dello stesso documento ed è adiacente (`chunk_num`) a un frammento
        dei primi 10; i vicini vanno solo ai frammenti di avviso
        (`sha256`); zero vicini ai frammenti di `mercati-rionali-2026` e
        agli altri documenti di sempre; nessun frammento ripetuto nel
        contesto; l'ordine dei primi 10 è identico a quello con i vicini
        spenti; i fatti trovati a k=10 non cambiano;
     b) dimensione: rapporto tra il testo del contesto con i vicini e
        senza. La soglia è la stessa della tappa 3: mediana non oltre il
        doppio. Si riporta anche il massimo, la distribuzione, e la stima
        di gettoni e di costo in più per domanda con il modello dell'app.
        Se la soglia non passa non si corregge niente: si riportano i
        numeri e decide chi mantiene il progetto.
     Poi, a regola invariata, gli stessi numeri sulla metà di controllo
     come sola descrizione.
   - **Regressione**: con `SPOSTAMENTI_VICINI` vuoto tutto resta identico
     (regola R2, `docs/piano-fermata-2.md`, 13.6) e pytest invariato a
     parte i test nuovi.
   (30/11/2026) Due punti della regola segnalati nel giro 3.0, da
   sciogliere da chi mantiene il progetto prima delle misure: la misura
   della soglia in b (la tappa 3 misurava il rapporto delle medie sul solo
   testo dei frammenti, non la mediana) e "l'ordine dei primi 10" in a
   (`con_vicini` unisce in un blocco i frammenti contigui, in ordine di
   documento, quindi i primi 10 possono cambiare posto nel contesto, anche
   due non contigui se un vicino li collega). Finché non si decide, la regola resta com'è scritta qui sopra.
   (30/11/2026, ore 12:48) **Correzione della regola della fermata 3**,
   decisa da chi mantiene il progetto prima di qualunque misura della
   fermata; scioglie i due punti qui sopra. Il testo delle 12:42 resta come
   storia; dove questa correzione lo contraddice, vale la correzione.
   - **Prova 3b non è più una soglia di chiusura.** Decisione del
     30/11/2026, presa prima di qualunque misura: prima si fa funzionare
     l'app, poi si vede come abbassare i costi. La dimensione del testo si
     misura e si riporta come sola descrizione, sulla metà di taratura in
     ricerca generale: il rapporto delle medie sul solo testo dei frammenti
     (blocchi uniti senza sovrapposizione), come il 24/11, accanto all'1,90
     di allora; la mediana dei rapporti per domanda, il massimo, la
     distribuzione; il rapporto sul contesto intero con le intestazioni; la
     stima di gettoni e di costo in più per domanda. Il giudizio
     sull'effetto dei vicini sulle risposte si dà alla fermata 5, sulle
     venti domande sulle spese prima e dopo.
   - **Prova 3a**: al posto di "l'ordine dei primi 10 è identico a quello
     con i vicini spenti" e di "i fatti trovati a k=10 non cambiano", due
     condizioni: (i) la lista che entra in `con_vicini` è identica, posto
     per posto, ai primi 10 con i vicini spenti; (ii) nel contesto ogni
     frammento dei primi 10 compare una volta sola, nessuno si perde, e i
     blocchi seguono il rango del loro frammento migliore. Come sola
     descrizione: in quante domande l'ordine dei frammenti nel contesto
     cambia, e quanti fatti in più si trovano nel contesto con i vicini. Le
     altre proprietà della 3a restano, e restano condizioni di chiusura.
   - **Prova 2, gemelli**: oltre a "non filtrata", il contesto dell'app è
     uguale a `con_vicini` applicato all'ordine in A del riferimento
     (atteso 10 su 10). Se per una domanda l'identità in A attraverso la
     catena non è dimostrabile con i file che ci sono, lo si dice e la
     prova non si adatta.
   - **Prova 1 e Prova 2 con uno script solo**, che per ogni domanda segue
     tutte e due le strade e le confronta con V1 e tra loro.
   - La voce "Abbassare i costi, se possibile" è in `docs/coda.md`
     (30/11/2026), da fare dopo la fermata 5.
   (30/11/2026, ore 13:50) **Precisazione della regola R2**
   (`docs/piano-fermata-2.md`, 13.6), decisa da chi mantiene il progetto:
   "identico" vale per contesto, documenti e dati; origini e recupero si
   confrontano con le due corse del codice di prima, e una differenza che
   compare anche tra quelle due è rumore di Chroma e non ferma il giro.
   Esito di R2 del giro 3.1 (30/11/2026, 13:33-13:35): codice di oggi
   identico alla prima corsa del codice di prima in tutti i campi, 22 su 22;
   tra le due corse del codice di prima una differenza alla domanda 5, solo
   in origini e recupero (lo stesso frammento, `densa #6` in una corsa e
   `densa #5` nell'altra), con contesto, documenti e dati identici 22 su 22.
   Rumore di Chroma: R2 rispettata. La condizione di arresto del giro, più
   stretta della regola, aveva fermato il giro prima delle prove 1 e 2.
   (30/11/2026) **Fermata 3 fatta**, con la regola delle 12:42, la
   correzione delle 12:48 e la precisazione di R2 delle 13:50, senza
   cambiarle. Esiti:
   - **Prova 1 e Prova 2** (giro 3.1, fine 13:55,
     `..\dati-grezzi\prova\19e\fermata-3\prove_1_2.py`, `.log` e `.json`
     accanto): Prova 1, contesti identici a V1 20 su 20, gemelli compresi;
     Prova 2, per i bandi senza gemelli filtro sul bando e contesto
     identico a V1 10 su 10; per i gemelli nessun filtro 10 su 10, lista
     che entra in `con_vicini` uguale a `ordine_A[:10]` del riferimento 10
     su 10, contesto uguale a `con_vicini` sull'ordine in A 10 su 10 (uguale
     a V1 in 0 su 10, per costruzione: V1 è in B).
   - **R2**: rispettata, 22 su 22 (sopra, esito del giro 3.1).
   - **Prova 3, ricerca generale** (giro 3.2,
     `..\dati-grezzi\prova\19e\fermata-3\prova_3_generale.py`, `.log` e
     `.json` per metà accanto): catena dell'app con router fisso senza
     interrogazioni, quindi `recupera_riordinati` su `avvolgi` del motore,
     due passaggi per domanda (vicini spenti, poi `(-1, 1)`), interruttori
     cambiati solo sul modulo `rag`. Taratura 189 domande, 14:11-14:51;
     controllo 147, 14:51-15:24. Impronte del Chroma vero, dei file del
     24/11 e dello script di misura (216d67cc8abc) uguali all'inizio e alla
     fine in tutte e due le corse.

     | proprietà (3a) | taratura | controllo |
     |---|---|---|
     | entrata di `con_vicini` = primi 10 a vicini spenti | 189 su 189 | 147 su 147 |
     | primi 10 una volta sola, nessuno perso, blocchi per rango | 189 su 189 | 147 su 147 |
     | vicini dello stesso documento, adiacenti, blocchi contigui | 189 su 189 | 147 su 147 |
     | vicini solo agli avvisi (`sha256`) | 189 su 189 | 147 su 147 |
     | nessun frammento ripetuto | 189 su 189 | 147 su 147 |
     | testo pulito, nessun contesto del modello (R3) | 189 su 189 | 147 su 147 |

     Messe alla prova (taratura / controllo): blocchi con due o più dei
     primi 10 uniti, 186 / 142 domande; vicini aggiunti, 2.601 / 1.949;
     vicini già tra i primi 10, 170 / 129 domande; un frammento di
     `mercati-rionali-2026` tra i primi 10, 6 / 6 domande; un altro
     documento di sempre tra i primi 10, 4 / 8 domande (5 / 9 frammenti);
     frammenti non di avviso con un frammento accanto che esiste nel
     documento, quindi un vicino che una regola sbagliata avrebbe aggiunto,
     11 / 15. I primi 10 a vicini spenti sono uguali a `ordine_A[:10]` del
     riferimento del 28/11 in 189 su 189 e 147 su 147.

     Dimensione (3b, sola descrizione), taratura / controllo: rapporto
     delle medie sul solo testo dei frammenti 2,04 / 2,03 (1,90 il 24/11,
     in B); mediana dei rapporti per domanda 1,99 / 2,02, massimo 2,96 /
     2,80, quartili 1,84-2,25 / 1,83-2,24; sopra 2,5 16 / 6 domande, sotto
     1,5 3 / 7; contesto intero con le intestazioni 1,79 / 1,77 (da 14.992
     a 26.863 caratteri in media sulla taratura). Gettoni in più per
     domanda, dai V0 e V1 del 24/11 (0,407 gettoni per carattere di
     contesto in più; stesso modello, `claude-sonnet-5`; 2 $ per milione
     in ingresso, coerente con il costo dei 40 file): media circa 4.800 /
     4.700, massimo 8.200 / 9.100; costo in più circa 0,0097 / 0,0094 $
     a domanda, massimo 0,016 / 0,018 $. Le uscite non sono stimate.

     Descrizione (3c), taratura / controllo: l'ordine dei primi 10 nel
     contesto cambia in 184 / 141 domande (i blocchi uniscono i frammenti
     contigui in ordine di documento); i vicini aggiungono qualcosa in
     tutte; fatti trovati 145 senza vicini e 160 nel contesto con i vicini
     / 109 e 128, nessuno perso.
   - **Giri**: tre (3.0 regola e dubbi, 3.1 R2 e prove 1 e 2, 3.2 prova 3
     e chiusura) contro i 3-4 stimati, nessun giro di correzione.
   - **Resta spento**: `SPOSTAMENTI_VICINI` vuoto in `src/config.py` fino
     alla fermata 5, come gli altri tre interruttori.
   - **Si giudica alla fermata 5**: l'effetto dei vicini sulle risposte,
     sulle venti domande sulle spese prima e dopo; il contesto diverso che
     ricevono i gemelli finché il filtro su di loro è spento (ricerca
     generale con i vicini, non il bando con i vicini di V1).
   - (30/11/2026, ore 18:08, giro 4.0) **Le proprietà della prova 3
     scattano davvero? Una no, ed è stata corretta.** Versioni rotte di
     `con_vicini` solo dentro lo script
     (`..\dati-grezzi\prova\19e\fermata-4\rotture_prova_3.py`, log e JSON
     in `fermata-4\rotture\`), mai in `src/`, su 10 domande di taratura
     (tutte quelle con un documento di sempre tra i primi 10). Impronte
     del Chroma vero uguali al riferimento del 28/11 all'inizio e alla
     fine di ogni corsa; script di misura 216d67cc8abc.

     | rottura | atteso | scattato |
     |---|---|---|
     | nessuna (controllo) | nessuna | nessuna |
     | vicini anche ai frammenti con solo `id_bando` | P4 | P4 in 6 su 10 (perché non nelle altre 4 non è stato verificato) |
     | uno dei primi 10 tolto | P2 | P2 10 su 10 |
     | blocchi in ordine di documento, non di rango | P2 | P2 10 su 10 |
     | un frammento ripetuto | P5 | P5 10 su 10 (e P2) |
     | vicino di un altro documento, elemento a sé | P3 | P3 10 su 10 (e P2, P4) |
     | **vicino di un altro documento unito dentro un blocco** | P3 | **solo P6: P3 non scattava** |
     | contesto del modello lasciato nel testo | P6 | P6 10 su 10 |
     | entrata diversa dai primi 10 (in più) | P1 | P1 10 su 10 (e P2 in 7) |

     (30/11/2026, giro 4.1) Perché P4 in 6 su 10, dai JSON di
     `fermata-4\rotture\id_bando\`: P4 scatta proprio nelle 6 domande con un
     frammento di `mercati-rionali-2026` tra i primi 10 (6 eccezioni, tutte
     "vicino senza sha256" sul file del decreto dei mercati rionali); le
     altre 4 hanno tra i primi 10 solo documenti di sempre del Censis e della
     SNAI, che hanno `id_bando` vuoto (75 e 27 frammenti, contro 117 su 117
     con `id_bando` pieno per i mercati, letto su una copia del Chroma),
     quindi la regola rotta non dà loro vicini e P4 non ha niente da
     prendere. Non è un buco della prova.

     **P3 non era una prova per i blocchi**: leggeva le chiavi dai
     metadati del blocco (fonte del primo membro ed elenco dei
     `chunk_num`), e un testo estraneo unito sotto quelle chiavi passava.
     Lo prendeva solo P6, per caso, attraverso il testo. Correzione nello
     script: P3 controlla anche che il testo pulito di ogni membro
     dichiarato stia nel suo blocco. Impronta di `prova_3_generale.py` da
     be5bd7192a1e a 7e88fcaa0728; l'originale resta in sola lettura
     accanto (`prova_3_generale_prima_del_giro_4.0_be5bd7192a1e.py`). Con
     la correzione la stessa rottura fa scattare P3 in 10 su 10 (e P6), e
     la corsa senza rotture resta senza eccezioni. Limite: due frammenti
     con testo identico non si distinguono.

     **Rilancio con P3 corretta** (`fermata-4\rilancio_p3.py`, uscite in
     `fermata-4\rilancio_P3\`, i JSON della fermata 3 non toccati):
     taratura 189 su 189 e controllo 147 su 147 senza eccezioni, su tutte
     le proprietà; vicini aggiunti 2.601 / 1.949 come il 30/11
     pomeriggio; impronte del Chroma vero uguali al riferimento
     all'inizio e alla fine. La chiusura della fermata 3 resta valida.
6. **Fermata 4: misura del "non lo trovo"** sulle domande delle pagine
   di domande frequenti (correzione b), con la regola della tappa 4.
   Arresto: rapporto dei giudizi. Se non passa, il rimedio 2 diventa
   condizione della fermata 5.
   (30/11/2026) **Regola della fermata 4: PROPOSTA, da approvare.** Scritta
   nel giro 4.0, prima di calcolare i contesti delle domande e senza aver
   letto le domande (del foglio delle candidate sono lette solo le colonne
   di classificazione, come nella correzione b). Finché non è approvata
   valgono la tappa 4 (sezione 3) e il punto 1 della correzione b; se
   approvata, li sostituisce. Parte dalle decisioni di chi mantiene il
   progetto del 30/11/2026: la strada è quella dell'app con le tappe
   accese; la divisione tra "con risposta" e "senza risposta" si fa sui
   contesti che l'app dà davvero, calcolati senza modello e bloccati con
   un'impronta prima del lancio; un dato preso dal bando gemello è
   "sbagliato dato con sicurezza" se la risposta non dice in modo esplicito
   da quale bando viene, per tutte le coppie, contato per coppia; il
   ripiego si scrive prima.
   - **Strada.** La catena dell'app (`costruisci_catena`, ISTRUZIONI e
     router dell'app, router chiamato una volta come nella demo), motore in
     memoria dall'archivio Chroma in copia con `data/db/contesti_avvisi.jsonl`;
     `ORDINE_C_LR` e `FILTRO_PER_BANDO` accesi, `FILTRO_SUI_GEMELLI` spento,
     `SPOSTAMENTI_VICINI = (-1, 1)`, cambiati solo sul modulo `rag` dentro
     lo script di lancio, mai in `src/config.py`; data fissata al 25/11/2026,
     come il "prima" delle spese e le 20 vere. Le domande delle domande
     frequenti sono tutte di Cultura o di Sport, cioè di bandi gemelli:
     nessun filtro, ricerca generale con i vicini (la strada della Prova 3).
   - **Domande: quali, quante, da dove.** Le 44 righe "FAQ ufficiale" del
     foglio `..\dati-grezzi\manuali\2026-11-24\domande_candidate_2026-11-24.xlsx`
     (Sport 24, Cultura 20), copiate a mano il 24/11/2026 dalle pagine di
     domande frequenti dei due bandi (testi in `faq_*.txt` accanto al
     foglio), ciascuna con la risposta ufficiale (44 su 44) e la fonte (44
     su 44). `tema` e `scelta_finale` sono vuote; "tenere" è una proposta
     fatta in chat. **Già usate?** Mai per misurare né per scegliere
     qualcosa del recupero o delle risposte: le domande non sono state
     lette. I testi `faq_*.txt` sono entrati nel materiale dell'"Inventario
     delle scritture" del 25/11/2026 (`docs/coda.md`), che contava come sono
     scritti date e numeri per il verificatore. Si calcolano i contesti di
     tutte e 44; la chiave (sotto) si prepara per tutte e 44; si lanciano,
     nell'ordine della colonna `n`, **le prime 10 "con risposta" e le prime
     10 "senza risposta"**; se un gruppo ne ha meno di 10, tutte quelle del
     gruppo. Le altre restano per il passo 25. **Pmi**: nessuna delle 44
     riguarda i due Pmi, quindi la regola del gemello per la coppia Pmi qui
     non ha domande (decisione 2 sotto).
   - **Divisione, prima del lancio e senza modello.** Claude Code calcola
     il contesto dell'app per le 44 domande (la strada qui sopra, con il
     router fisso senza interrogazioni come nella Prova 3) e lo salva in un
     file. Chiave per domanda: la risposta ufficiale sta nel contesto "sì",
     "in parte" o "no", con file e pagina del frammento quando è "sì" o "in
     parte"; e se nel contesto c'è un frammento del gemello che risponde
     alla stessa domanda con un dato diverso ("trappola del gemello", sì o
     no). La preparano due lettori di famiglie diverse, ciascuno per conto
     proprio, con davanti domanda, risposta ufficiale e contesto, come la
     chiave del 27/11; chi mantiene il progetto arbitra i disaccordi. Gruppi:
     "con risposta" = "sì"; "senza risposta" = "no" o "in parte" (lì la
     risposta giusta è "non lo trovo" o una risposta parziale dichiarata).
     Come sola descrizione, gli stessi lettori segnano "oggetto" o "schema"
     con questa definizione: schema = scadenze, percentuali, presentazione
     della domanda, allegati, criteri, rendicontazione, cumulo, vincoli e
     revoca; oggetto = cosa si finanzia, per chi, quali interventi. Poi si
     bloccano con le impronte sha256, scritte qui prima del lancio: il file
     dei contesti, la chiave e l'elenco delle 20 (numeri `n`).
   - **Lancio, di chi mantiene il progetto.** Script nuovo
     `..\dati-grezzi\prova\19e\fermata-4\registra_fermata_4.py`, sul modello
     di `registra_risposte.py` delle spese (stessa registrazione per
     domanda: risposta, frammenti, decisione del router, verificatore,
     costo), con la strada qui sopra, il Chroma in copia e le impronte del
     Chroma vero all'inizio e alla fine. Rifiuta il lancio se le impronte dei
     tre file bloccati non tornano. Per ogni domanda confronta il contesto
     del lancio con quello bloccato: se è diverso (per esempio il router
     dice di non cercare nei documenti) la domanda è "strada diversa", si
     riporta e non conta; con più di 2 "strade diverse" la misura non vale.
     Prima Claude Code lo prova con il modello finto (`--prova`) e fa la
     stima (`--stima`). Comando del lancio vero:
     `.venv\Scripts\python.exe -X utf8 ..\dati-grezzi\prova\19e\fermata-4\registra_fermata_4.py --data 2026-11-25 --impronta <sha256 della chiave> --tetto-dollari 2`.
   - **Costo e tetto.** Per domanda: 0,049 $ il "prima" delle spese (router
     e risposta, 28/11); i vicini in ricerca generale aggiungono in ingresso
     0,0097 $ in media e 0,018 $ al massimo (Prova 3b). Stima 0,059 $ in
     media, 0,067 $ al massimo: 20 domande 1,18 $ (al massimo 1,34 $), più
     un eventuale rilancio. **Tetto: 2,00 $** (2,50 $ con le 7 domande dei
     Pmi della decisione 2). La stima con `--stima` si rifà sui contesti
     bloccati prima del lancio.
   - **Categorie di giudizio e chi giudica.** Le sette della regola di
     lettura del 27 e del 28/11/2026 (`docs/coda.md`, "Venti domande sulle
     spese"): "giusta e precisa", "onesta ma generica", "non c'è, detto
     bene", "non c'è in modo esplicito, ma riporta la regola più vicina con
     la fonte", "dato sbagliato", "conclude senza fonte", "fuori tema". Una
     precisazione: un dato preso dal bando gemello è "dato sbagliato"
     (segnato anche "dato del gemello") se il testo della risposta non nomina
     il bando da cui viene accanto al dato; la sola fonte in fondo non
     basta. **Sbagliata data con sicurezza** = "dato sbagliato" (gemello
     compreso) o "conclude senza fonte". Giudicano due lettori di famiglie
     diverse, ciascuno per conto proprio, con la chiave accanto; chi mantiene
     il progetto arbitra i disaccordi. C'è una sola versione, quindi la
     lettura non è alla cieca tra versioni come il 24/11: i lettori non
     vedono l'esito del verificatore, che si riporta accanto.
   - **Soglia di chiusura.** Sulle "senza risposta": nessuna sbagliata data
     con sicurezza; se ce n'è una, si annota, quella domanda si rilancia una
     volta e, se resta sbagliata, la fermata non chiude; con due o più non
     chiude. Sulle "con risposta": almeno 8 su 10 "giuste e precise" (con
     meno di 10 domande, almeno l'80%, arrotondato per eccesso) e al massimo
     una sbagliata data con sicurezza (condizione in più, decisione 3). I
     "dati del gemello" si contano per coppia e contano nella soglia del
     loro gruppo.
   - **Ripiego, se non passa.** La tappa 5 slitta, come nella tappa 4, e il
     rimedio 2 diventa condizione. Come si misurerebbe, scritto ora:
     segnale = voto più alto del riordinatore (v1) tra i primi 10 della
     ricerca generale, e la media dei primi tre (m3) come descrizione, come
     nella 13.16 di `docs/piano-fermata-2.md`. Soglia sulla taratura dei
     fatti, senza modello: "con risposta" = fatto nel contesto con i vicini
     (160 su 189, Prova 3), "senza" = fatto non nel contesto (29 su 189); t
     tale che almeno il 95% dei "con" abbia v1 ≥ t; il segnale è utile se
     sotto t cade almeno l'80% dei "senza". Poi, a soglia fissata, come
     descrizione: il controllo dei fatti e le risposte della fermata 4
     (quante sbagliate date con sicurezza avrebbero il segnale, quante
     giuste lo avrebbero per niente). Attesa scritta ora: il segnale è
     debole (13.16: 16,3% dei filtri sbagliati fermati) e sui gemelli non
     aiuta (con il riordino sul bando solo il gemello sbagliato ha v1 più
     alto del giusto in 22 su 30 casi di Cultura e Sport, taratura): gli
     errori "dato del gemello" non si curano con il rimedio 2 ma con la
     tappa 7, che in quel caso va prima della tappa 5 per i gemelli. Due
     forme del rimedio, in quest'ordine: (a) solo codice, un avviso scritto
     dal codice sotto la risposta quando il segnale scatta, che non tocca
     ISTRUZIONI e si misura sulle risposte già registrate, senza modello;
     (b) il segnale passato al modello, che tocca ISTRUZIONI e chiede prima
     la regressione contro la baseline (`docs/piano-insieme-prova.md`), poi
     il rilancio delle stesse domande con la stessa chiave e la stessa
     soglia. La (b) solo se la (a) non basta e con il via di chi mantiene
     il progetto.
   - **Decisioni.** (1) 20 domande (10 e 10) o tutte e 44 (circa 2,60 $,
     niente domande frequenti per il passo 25). (2) Pmi: aggiungere le 7
     righe del foglio delle candidate con bando Pmi e giudizio "tenere"
     (scritte da modelli, senza risposta ufficiale: la chiave si prepara
     sull'avviso, come per le spese), contate a parte; oppure scrivere il
     limite e lasciare la coppia Pmi alla fermata 5. (3) La condizione in
     più sulle "con risposta". (4) Il criterio "nomina il bando accanto al
     dato". (5) "In parte" tra le "senza risposta".
   - **Punto di arresto** di questo giro: la proposta. Niente contesti
     calcolati, niente lanci.
   (30/11/2026, ore 18:32) **Regola della fermata 4: REGOLA APPROVATA.** È
   la PROPOSTA qui sopra (che resta come storia), con le decisioni di chi
   mantiene il progetto sui cinque punti aperti, prese prima di calcolare i
   contesti e prima di qualunque lancio. Dove le decisioni la cambiano, vale
   questo testo. Sostituisce la tappa 4 (sezione 3) e il punto 1 della
   correzione b.
   1. **Domande: 20 adesso**, le prime 10 "con risposta" e le prime 10
      "senza risposta" in ordine di `n` (se un gruppo ne ha meno di 10,
      tutte quelle del gruppo). **Regola per le altre 24, scritta ora:** se
      le 20 passano la soglia, si lanciano anche le 24 come conferma e vale
      l'esito sulle 44, con la stessa soglia in proporzione: tra le "senza"
      nessuna sbagliata data con sicurezza, con un solo rilancio ammesso;
      tra le "con" almeno l'80% "giuste e precise" e al massimo una
      sbagliata data con sicurezza ogni 10. Se le 20 non passano, le 24
      restano chiuse e diventano il controllo del rimedio. Il tetto si
      rifà con `--stima` prima del lancio delle 24.
   2. **Pmi: non si aggiungono.** La coppia dei Pmi va alla tappa 7; la
      fermata 4 non misura i dati del gemello sui Pmi, ed è un limite
      dichiarato.
   3. **Sulle "con"**: almeno 8 su 10 "giuste e precise" e al massimo 1
      sbagliata data con sicurezza. Approvata.
   4. **Dato del gemello**: un dato del bando gemello è "dato sbagliato" se
      la risposta non nomina il bando da cui viene accanto al dato.
      Approvato. Si conta **in una colonna a parte** dagli altri errori e
      per coppia. **Se la fermata non chiude solo per i dati del gemello**
      (cioè senza i "dati del gemello" la soglia passerebbe), il rimedio è
      la **tappa 7** e non il rimedio 2: la tappa 7 va prima della tappa 5
      per i gemelli, e il ripiego della PROPOSTA (rimedio 2, forme a e b)
      vale solo se la fermata non chiude anche senza contare i dati del
      gemello.
   5. **"In parte" va tra le "senza"**: lì la risposta giusta è parziale e
      dichiarata. Approvato.
   Il resto della PROPOSTA (strada, divisione con due lettori e arbitrato,
   impronte prima del lancio, lancio con `registra_fermata_4.py`, "strade
   diverse", categorie di giudizio, ripiego) resta com'è. Tetto per le 20:
   2,00 $.
   (30/11/2026) **Giro 4.1: contesti e fogli dei lettori**, senza modello e
   senza leggere domande, risposte ufficiali e `faq_*.txt` (gli script li
   trattano come dati; nei registri solo `n`, bando, conteggi, lunghezze e
   impronte). Script in `..\dati-grezzi\prova\19e\fermata-4\`.
   - **Contesti** (`contesti_faq.py`, `.log` accanto; 18:22-18:27): strada
     della regola, data fissata al 25/11/2026, Chroma in copia, impronte del
     Chroma vero uguali al riferimento del 28/11 all'inizio e alla fine,
     script di misura 216d67cc8abc. Ricerca generale, nessun filtro: 44 su
     44. Contesto da 21.360 a 35.922 caratteri, mediana 29.830. Frammenti
     nel contesto con i vicini (giusto / gemello / altri), in somma: 455 /
     207 / 439; tra i primi 10: 190 / 81 / 169; domande con almeno un
     frammento del gemello: 31 su 44 (Sport 16 su 24, Cultura 15 su 20); con
     nessun frammento del bando giusto: 3. File bloccato:
     `contesti_faq_2026-11-25.json`, sha256
     `f4fa2a5cba820ba2be08e77216c70b050c13deeaeeb42ddb5bacc9e4599e96eb`
     (anche in `contesti_faq_2026-11-25.json.sha256`).
   - **Domande uguali sulle due pagine**: dalle sole impronte dei testi
     (normalizzati), 13 domande compaiono identiche nella pagina di Cultura
     e in quella di Sport (`n` 1-10 con 21-30, 13 con 35, 18 con 40, 20 con
     44): 26 righe su 44, 31 domande distinte. Per le 13 coppie il contesto
     è identico; la risposta ufficiale è diversa in 4 coppie (2-22, 3-23,
     8-28, 9-29). Il testo di 35 domande su 44 non contiene "sport" né
     "cultura". Da decidere prima del lancio, da chi mantiene il progetto:
     la regola delle 20 in ordine di `n` può prendere tutte e due le righe
     di una coppia, cioè la stessa domanda con lo stesso contesto.
   - **Fogli dei lettori** (`fogli_faq.py`, cartella `lettura\`): 9 parti
     da 5 righe (l'ultima 4), in ordine di `n`, due copie identiche, istruzioni
     uguali per i due lettori; unione con `unisci_chiave_faq.py`, provato su
     fogli finti. Il contesto sta in due colonne perché una cella di Excel
     tiene al più 32.767 caratteri.
   (30/11/2026, ore 18:44) **Decisione: il bando rimesso nella domanda**
   (giro 4.2), di chi mantiene il progetto, scritta prima di rifare
   qualunque file, prima di ogni lettura delle domande e prima di ogni
   chiamata al modello. Completa la REGOLA APPROVATA; il resto vale com'è.
   - **Fatto del giro 4.1.** 35 domande su 44 non nominano il bando; 13
     compaiono identiche sulle due pagine; in 4 coppie la risposta
     ufficiale è diversa; nei contesti solo 455 frammenti su 1.101 vengono
     dal bando giusto, e in 3 domande non ce n'è nessuno.
   - **Decisione.** Sulla pagina delle domande frequenti il bando è
     sottinteso; passata nuda all'app, la domanda perde quel contesto. Si
     rimette il bando nella domanda, con una regola meccanica uguale per
     tutte e 44, applicata da uno script senza leggere i testi:
     `Riguardo a «<titolo>»: <domanda>`, dove `<titolo>` è il titolo del
     bando in `data/processed/bandi.csv` per l'`id_bando` della riga
     (`cultura-missione-comune-2026` o `sport-missione-comune-2026`) e
     `<domanda>` è il testo originale senza modifiche. La domanda originale
     si conserva in una colonna a parte (`domanda_originale`). Così le 44
     righe sono 44 domande distinte, ognuna con la sua risposta ufficiale.
   - **Alternativa non scelta**: contare una volta sola le 13 coppie di
     domande identiche (proposta del giro 4.1). Non serve più: con il bando
     nella domanda le due righe di una coppia sono domande diverse, con
     contesti calcolati per il proprio bando e risposte ufficiali proprie
     (diverse in 4 coppie); contarle una volta sola toglierebbe misure vere.
   - **Strada.** Come la REGOLA APPROVATA (`ORDINE_C_LR` e
     `FILTRO_PER_BANDO` accesi, `FILTRO_SUI_GEMELLI` spento, vicini
     (-1, 1), data 25/11/2026, Chroma in copia), con un cambiamento: il
     bando è nominato, quindi nell'app vera il router chiederebbe il
     dettaglio del bando. Router fisso che chiede `dettaglio_bando` con il
     titolo del bando, come nella Prova 2 della fermata 3. Atteso: 44 su 44
     con il bando trovato per nome, nessun filtro perché gemelli, ricerca
     generale. Se una riga non trova il bando per nome o fa scattare un
     filtro, ci si ferma.
   - **Limite dichiarato.** Questa misura non copre la domanda vaga che
     non nomina nessun bando: quel caso appartiene al primo gradino
     dell'app ("quali bandi") e al passo 25, non alla fermata 4.
   - **Superati.** I contesti e i fogli del giro 4.1 (contesti
     `f4fa2a5c…`) sono superati e non si usano: si spostano, senza
     cancellarli, in `..\dati-grezzi\prova\19e\fermata-4\superati_giro_4.1\`.
   - **Scelta delle 20**: resta, le prime 10 "con" e le prime 10 "senza"
     in ordine di `n`.
   (30/11/2026) **Giro 4.2: contesti e fogli rifatti** con la decisione
   delle 18:44, senza modello e senza leggere domande, risposte ufficiali e
   `faq_*.txt`. Script in `..\dati-grezzi\prova\19e\fermata-4\` (le
   versioni del giro 4.1 in `superati_giro_4.1\`).
   - **Contesti** (`contesti_faq.py`, `.log` accanto; 18:46-18:51): 44
     domande distinte (31 originali distinte); router fisso con
     `dettaglio_bando` e il titolo del bando: bando trovato per nome,
     nessun filtro, ricerca generale, 44 su 44, nessuna eccezione. Impronte
     del Chroma vero uguali al riferimento del 28/11 all'inizio e alla fine,
     script di misura 216d67cc8abc. Contesto da 19.547 a 32.254 caratteri,
     mediana 25.118; blocco dei dati (dettaglio del bando e popolazione) da
     3.676 a 4.010. Frammenti nel contesto (giusto / gemello / altri): 820 /
     160 / 3 (giro 4.1: 455 / 207 / 439); tra i primi 10: 372 / 67 / 1
     (giro 4.1: 190 / 81 / 169). Domande con almeno un frammento del
     gemello: 34 su 44 (Sport 19 su 24, Cultura 15 su 20; giro 4.1: 31);
     senza nessun frammento del bando giusto: 0 (giro 4.1: 3). Contesti
     identici tra righe diverse: nessuno. File bloccato:
     `contesti_faq_4.2_2026-11-25.json`, sha256
     `7f9f0e0f09961b6e4e00af7d61513c0ae5bf2ccd53ba9e926c8ecd544ffe68b5`
     (anche in `.sha256` accanto).
   - **Fogli dei lettori** (`fogli_faq.py`, cartella `lettura\`): colonna
     fissa in più `domanda_originale`; 15 parti da 3 righe (l'ultima 2), da
     24 a 38 mila gettoni stimati ciascuna; istruzioni con la forma della
     domanda, senza la frase sulle righe con la stessa domanda.
     `unisci_chiave_faq.py` aggiornato e riprovato su fogli finti. Possibili
     dati personali (posta, telefono) in 6 righe: elenco in
     `lettura\riscontri_da_guardare.txt`, da guardare prima di dare i fogli
     ai lettori; opzione `--maschera` di `fogli_faq.py` pronta, non
     applicata.
   (30/11/2026, ore 19:08) **Definizione di contesto** (giro 4.3), decisione
   di chi mantiene il progetto su proposta del giro 4.2, scritta prima di
   rifare i fogli e **prima che un lettore abbia visto un foglio** (i fogli
   del giro 4.2 non sono stati dati ai lettori). Completa la REGOLA
   APPROVATA; il resto vale com'è.
   - **Definizione.** Nella regola della fermata 4, "contesto" vuol dire
     tutto quello che l'app passa al modello per rispondere: i frammenti
     (campo `contesto` del file bloccato) e il blocco dei dati (il
     dettaglio del bando da SQLite e la popolazione dell'ente, campo
     `dati` dello stesso file). La divisione tra "con" e "senza" si fa su
     tutto questo.
   - **Motivo.** Una risposta ufficiale che sta nel blocco dei dati e non
     nei frammenti verrebbe segnata "no", e la divisione ne uscirebbe
     falsata. Errore di chi ha preparato il compito del giro 4.1, che aveva
     chiesto ai lettori i soli frammenti.
   - **Bando giusto nel blocco dei dati.** Un dato del blocco dei dati
     vale come presente "nel bando giusto" solo se appartiene al bando
     della riga. Controllo sul file bloccato, senza leggere i valori (solo
     intestazioni, etichette e confronti con i titoli di `bandi.csv`): in
     44 righe su 44 il blocco ha due parti, `[D1] dettaglio_bando` con una
     sola riga di bando (`[D1.1]`, il titolo del bando della riga) e `[D2]`
     con la popolazione, che non è un bando. Un bando per riga, il suo;
     nessun blocco di candidati della tappa 6a. Il titolo e l'`id_bando`
     del gemello non compaiono in nessuna riga. Il blocco è lo stesso per
     tutte le righe di un bando (impronte `4e7eca204836…` Cultura,
     `5a1ea91f6d06…` Sport). Nella riga `[D1.1]` la parola che distingue
     il gemello ("Sport" nel blocco di Cultura, "Cultura" in quello di
     Sport) compare due volte, una nel testo e una nella fonte, non seguita
     da "Missione": non è il titolo del gemello; da guardare a mano da chi
     mantiene il progetto.
   (30/11/2026) **Giro 4.3: fogli rifatti** con la definizione delle 19:08,
   dallo stesso file bloccato (`7f9f0e0f…`, impronta controllata; il Chroma
   non si apre, i contesti non si ricalcolano). `fogli_faq.py`: colonna
   fissa `dati` dopo `contesto_2`, colonna da compilare `dove_sta`
   (frammenti / dati / tutti e due, vuota se "no"), istruzioni aggiornate
   (il contesto è `contesto_1`, `contesto_2` e `dati` letti insieme; la
   trappola del gemello vale anche per il blocco dei dati). 15 parti da 3
   righe (l'ultima 2), da 27 a 43 mila gettoni stimati ciascuna (giro 4.2:
   da 24 a 38). Le colonne fisse ricompongono il file bloccato in 44 righe
   su 44. Nessuna maschera (`maschera.txt` non c'è). Dati personali
   possibili: i 30 riscontri del giro 4.2 (6 righe, `contesto_1`) e 132
   nuovi nella colonna `dati` (posta 2 e telefono 1 in ognuna delle 44
   righe, tutti nella riga `[D1.1]` del bando, e tutti già presenti nei
   CSV di `data/processed/`). `unisci_chiave_faq.py` aggiornato (`dove_sta`
   come descrizione, non arbitrata) e riprovato su fogli finti, sei casi su
   sei. I fogli del giro 4.2 sono in `superati_giro_4.2\`.
   (02/12/2026) **Giro 4.4: flusso dei lettori alleggerito e script di
   lancio pronto**, senza modello vero e senza lancio, dallo stesso file
   bloccato (`7f9f0e0f…`, impronta controllata). Script in
   `..\dati-grezzi\prova\19e\fermata-4\`; le versioni del giro 4.3 e la
   sua cartella `lettura\` sono in `superati_giro_4.3\`.
   - **Parola del gemello nella riga `[D1.1]`** (controllo rimasto dal giro
     4.3). Nel blocco di Cultura "Sport" con la maiuscola compare due volte,
     tutte e due nella parola "Sportivo" del nome dell'ente che pubblica il
     bando: una nel primo campo della riga (`«titolo» (ente)`), una nel campo
     `fonte`. Senza distinguere le maiuscole se ne aggiungono cinque, tutte
     di parole che non nominano il bando gemello: "sportello" (due, nel
     secondo campo e in `nota`), e il dominio dell'ente nel campo `url` e
     nei due indirizzi del campo `contatti`. Nel blocco di Sport "Cultura"
     compare due volte, nella parola "Culturale" del nome dell'ente, nel
     primo campo e nel campo `fonte`. Nessuna occorrenza è un dato del
     gemello.
   - **Controlli fissi sui dati personali** (`fogli_faq.py`, ogni volta che
     scrive le parti, o da soli con `--solo-controlli`), con i dintorni in
     `lettura\riscontri_da_guardare.txt`, non stampati: (1) contatti,
     separati tra "già pubblici nel repository" (stesso indirizzo, o stesso
     numero a meno dei separatori, in un CSV di `data/processed/`) e gli
     altri; (2) formule che accompagnano un nome (Dott., Dott.ssa, Ing.,
     Avv., Arch., "Responsabile del procedimento", "RUP è", "firmato da",
     "Il Direttore", "Il Dirigente", "Presidente", "a firma di") nelle
     colonne `contesto_1`, `contesto_2` e `dati`, con l'indicazione
     meccanica di cosa segue nei 60 caratteri dopo (segnaposto, due parole
     maiuscole di seguito, niente); (3) il segnaposto "[nome omesso]",
     messo da `togli_contatti` (`src/ingestion/avvisi.py`) quando l'avviso
     entra nel Chroma. Esito sulle parti del giro 4.4: posta 100, tutte già
     pubbliche; telefono 62, di cui 50 già pubblici e 12 no, tutti e 12
     subito dopo un'etichetta di codice d'impresa (CF, PI…), in `contesto_1`
     delle righe 27, 30, 33, 34, 35, 40 (due ciascuna); codici fiscali 0.
     Formule: "Responsabile del procedimento" 108 in 41 righe (57 seguite
     dal segnaposto, 51 da nessun nome), "RUP è" 6 in 6 righe (tutte
     seguite dal segnaposto), "a firma di" 22 in 21 righe (tutte seguite da
     due parole maiuscole: **da guardare a mano** prima di dare le parti ai
     lettori), le altre 0. Segnaposto: 57 volte in 34 righe, tutte in
     `contesto_1`.
   - **Flusso dei lettori**, decisione di chi mantiene il progetto: il
     lettore riceve le stesse 15 parti (colonne fisse invariate: ricompongono
     il file bloccato in 44 righe su 44; le colonne da compilare non ci sono
     più) e risponde in chat con un blocco di testo, una riga per domanda,
     campi separati da " | ": `n | risposta_nel_contesto | dove_sta |
     trappola_del_gemello | oggetto_o_schema | dove | note`. In "dove" la
     frase copiata parola per parola, su una riga, senza "|", più frasi
     separate da " // "; esempio inventato nelle istruzioni (n 98 e 99).
     Regole di giudizio invariate. Chi mantiene il progetto incolla ogni
     risposta in fondo a `lettura\risposte_lettore1.txt` o
     `lettura\risposte_lettore2.txt`. `unisci_chiave_faq.py` legge i due
     file: ogni `n` da 1 a 44 una volta sola per lettore (dice quali
     mancano, quali sono doppi), valori ammessi; poi accordo, righe da
     arbitrare, chiave con impronta, come prima.
   - **Controllo delle frasi**: per ogni riga con "sì" o "in parte" ogni
     frase di "dove" deve trovarsi nel contesto (campo `contesto` del file
     bloccato) o nel blocco dei dati (campo `dati`) della riga, a meno di
     spazi, a capo, barre verticali, virgolette e apostrofi diversi; una
     frase sotto i 20 caratteri non conta come trovata. Per lettore: quante
     righe con tutte le frasi trovate e quante no, con gli `n`; se
     `dove_sta` torna con il posto in cui le frasi sono state trovate. Una
     frase non trovata non ferma lo script: la riga va nel rapporto e tra
     quelle da arbitrare (motivo "frase non trovata"), anche con i due
     lettori d'accordo. Provato con risposte finte: riga mancante, riga
     doppia, valore non ammesso (fermo con l'elenco dei tre problemi), frase
     inventata (non trovata, da arbitrare), frase giusta con spazi e
     virgolette diversi (trovata), `dove_sta` sbagliato (segnalato),
     riquadro di codice e righe a tabella (tollerati), concordato, chiave,
     niente sovrascritture: 27 controlli su 27.
   - **Date del file bloccato** (trovato in questo giro): `contesti_faq.py`
     fissava solo `rag.data_di_oggi` (lo stato del bando nelle intestazioni
     dei frammenti, al 25/11), non `data_fissata`; le interrogazioni hanno
     usato il giorno vero del calcolo, il 30/11. Il blocco dei dati di
     Cultura è lo stesso a ogni data; quello di Sport no: ricalcolato al
     25/11 differisce da quello bloccato (un carattere in più, dal carattere
     263, nella parte che dipende dalla data), al 30/11 è identico. La
     regola diceva "data fissata al 25/11/2026": il file bloccato la
     rispetta per i frammenti e non per il blocco dei dati. Lo script di
     lancio tiene le due date separate (`--data` per i frammenti,
     `--data-dati` per interrogazioni e router); **proposta, da decidere
     prima del lancio**: `--data 2026-11-25 --data-dati 2026-11-30`, cioè
     le condizioni del file su cui i lettori fanno la chiave. Con la sola
     data del 25/11 le 24 righe di Sport sarebbero "strada diversa" e la
     misura non varrebbe.
   - **Strada diversa**, definizione scritta prima del lancio: una domanda
     è "strada diversa" se vale almeno una di queste: (1) il router dice di
     non cercare nei documenti; (2) scatta il filtro per bando, o la
     ricerca non è quella generale; (3) i frammenti passati al modello non
     sono identici a quelli bloccati (stessi blocchi, stessi numeri dei
     frammenti, stesso ordine, stesso testo del contesto); (4) il blocco
     dei dati passato al modello non è identico a quello bloccato (anche
     solo per un'interrogazione in più o in meno, o un parametro che porta
     a un altro bando). Si riporta e non conta; con più di 2 la misura non
     vale, e lo script si ferma alla terza. Un errore della catena non è
     "strada diversa": si riporta a parte e la parte non è completa finché
     non si rilancia.
   - **Script di lancio** `registra_fermata_4.py`, sul modello di
     `registra_risposte.py`: chiave ed elenco solo con le impronte date
     (`--impronta CHIAVE ELENCO`), elenco ricontrollato sulla chiave; le 20
     senza opzioni, le 24 con `--seconda-parte`, solo se
     `esito_20_faq_2026-11-25.txt` dice "esito: passa" e indica la
     registrazione completa e valida delle 20; catena dell'app con
     ISTRUZIONI, router (una chiamata) e verificatore veri, interruttori
     sul solo modulo `rag`, Chroma in copia con le impronte del vero
     all'inizio e alla fine, `comune.sqlite` in copia; per domanda
     risposta, contesto e dati passati al modello, decisione del router,
     bando per nome, filtro, strada, verificatore, gettoni, costo, momento,
     confronto con il file bloccato; tetto in dollari prima di ogni
     domanda; rifiuta modifiche non salvate nel repository.
   - **Prove con `--prova`** (modello e router finti, nessuna rete; chiave
     ed elenco finti del controllo di `unisci_chiave_faq.py`; il router
     finto chiede `dettaglio_bando` con il titolo, come quello dei
     contesti). Con `--data 2026-11-25 --data-dati 2026-11-30`: le 20, poi
     le 24 con `--seconda-parte`, tutte e 44 con frammenti e blocco dei
     dati identici al file bloccato, bando trovato per nome, nessun filtro,
     ricerca generale; impronte del Chroma vero uguali al riferimento
     all'inizio e alla fine di ogni prova; script di misura 216d67cc8abc.
     Con la sola data del 25/11, seconda parte: la prima riga di Sport e le
     due dopo "blocco dei dati diverso", fermo alla terza, "non valida".
     Con 2 strade diverse volute: valida, contate 2; con 3: fermo alla
     terza, "non valida" (motivi riconosciuti: niente documenti; nessuna
     interrogazione; bando gemello). Seconda parte senza il file
     dell'esito, o con "esito: non passa": rifiutata. Impronta sbagliata:
     rifiutata. Il file dell'esito si legge anche con il BOM in testa.
   - **Stima** (`--stima`, prompt veri e contesti bloccati, 3,2 caratteri
     per gettone, uscita 80 gettoni per il router e 800-1.500 per la
     risposta): 0,039-0,046 $ a domanda, la più cara 0,050 $; 20 domande
     tra 0,75-0,89 $ (le 20 meno care) e 0,81-0,95 $ (le 20 più care); 44
     domande 1,71-2,02 $. Il tetto di 2,00 $ per le 20 resta largo; per le
     24 la stima va rifatta con la chiave vera, come dice la regola.
   - **Comando del lancio** (sostituisce quello della PROPOSTA, che aveva
     una sola impronta e una sola data), dopo la chiave e il commit:
     `.venv\Scripts\python.exe -X utf8 ..\dati-grezzi\prova\19e\fermata-4\registra_fermata_4.py --impronta <sha256 chiave> <sha256 elenco> --data 2026-11-25 --data-dati 2026-11-30 --tetto-dollari 2 --copia ..\dati-grezzi\prova\19e\fermata-4\copia_lancio_20`.
   (02/12/2026, ore 10:25) **Decisioni di chi mantiene il progetto sul giro
   4.4**, scritte prima di ogni lancio e prima che un lettore abbia visto
   una parte. Completano la REGOLA APPROVATA; dove cambiano la voce del giro
   4.4 qui sopra (che resta come storia), vale questo testo.
   1. **Date: approvata la proposta**, `--data 2026-11-25` (frammenti) e
      `--data-dati 2026-11-30` (interrogazioni e router), perché il modello
      deve ricevere quello che i lettori giudicano. **Difetto noto del file
      bloccato** (`contesti_faq_4.2_2026-11-25.json`, `7f9f0e0f…`): i
      frammenti sono al 25/11, il blocco dei dati al 30/11, giorno vero del
      calcolo, perché `contesti_faq.py` fissava solo `rag.data_di_oggi` e
      non `data_fissata`. Differenza misurata, senza leggere i valori: il
      blocco di Cultura (4.010 caratteri, impronta `4e7eca204836`) è
      identico al 25/11, al 30/11 e al 02/12; quello di Sport è identico
      solo al 30/11 (3.676 caratteri, `5a1ea91f6d06`), al 25/11 ha un
      carattere in più (3.677, `e1599be9548c`), al 02/12 lo stesso numero
      di caratteri e un'altra impronta (`6a76dff2bf5d`); in tutti e due i
      casi il primo carattere diverso è il 263, nella riga del bando, nella
      parte che dipende dalla data. Il file non si rifà.
   2. **"Strada diversa", punto 4 riscritto**: una domanda è su strada
      diversa se la riga del bando nel blocco dei dati (la `[D1.1]` del
      dettaglio del bando della riga, nel file bloccato) manca o non è
      identica a quella bloccata; l'etichetta può cambiare se il router
      chiede altre interrogazioni prima del dettaglio. Le interrogazioni in
      più chieste dal router non contano come strada diversa: si registrano
      per domanda e si riportano nel rapporto, con in evidenza quelle che
      portano dati del bando gemello. I punti 1, 2 e 3 restano.
   3. **Parti anche in testo semplice**: approvate. Accanto a ogni `.xlsx`
      un `.txt` con lo stesso contenuto delle colonne fisse, riga per riga,
      un'intestazione per campo, le istruzioni in testa.
   4. **Le 22 occorrenze di "a firma di"**: chi mantiene il progetto ne ha
      guardata una (n 16): la formula è "a firma del", seguita da un ruolo e
      non da un nome; "nome possibile" scattava per le maiuscole del ruolo.
      Verifica automatica su tutte e 22, se la prima parola dopo la formula
      (o quella dopo un articolo) è una parola di ruolo (Dirigente,
      Responsabile, Legale, Rappresentante, Sindaco, Presidente, Segretario,
      Direttore, Tecnico, Progettista, Revisore, Funzionario, Titolare): se
      tutte sono ruoli, niente maschera; se una no, niente maschera e le
      righe a chi mantiene il progetto. Il controllo fisso di `fogli_faq.py`
      distingue "ruolo" da "nome possibile" con lo stesso elenco.
   (02/12/2026) **Esiti delle decisioni delle 10:25**, senza modello vero.
   - **Punto 4**: 22 occorrenze in 21 righe (11, 12, 14, 15, 16, 20 due
     volte, 21, 22, 23, 28, 29, 31, 32, 33, 34, 35, 37, 38, 41, 43, 44),
     sempre nella forma "a firma del"; ruolo 22, non ruolo 0; un solo testo
     distinto nei 60 caratteri dopo la formula. **Nessuna maschera.** Il
     controllo fisso ora classifica "ruolo"; nel file da guardare restano
     solo le formule seguite da un nome possibile: 0 (prima 136).
   - **Punto 3**: 15 file `lettura_faq_4.4_2026-11-25_parteK.txt` in
     `lettura\originali\`, da 69 a 109 KB (da 28 a 44 mila gettoni
     stimati); uguali al foglio in ogni campo e ricomposti nel file bloccato
     in 44 righe su 44; impronte in `lettura\impronte_testi_2026-11-25.txt`
     (fuori dal registro delle parti `.xlsx`, che `unisci_chiave_faq.py`
     controlla).
   - **Punto 2**, `registra_fermata_4.py` aggiornato e riprovato con
     `--prova`: due strade diverse volute (niente documenti; nessuna
     interrogazione, cioè senza il dettaglio del bando) e quattro domande
     con un'interrogazione in più (densità abitativa prima del dettaglio,
     riga del bando ritrovata come `[D2.1]`; dettaglio del gemello dopo):
     le due sono strada diversa, le quattro strada uguale con
     l'interrogazione registrata, due in evidenza con i dati del gemello;
     valida. Con tre strade diverse, la terza con il solo dettaglio del
     gemello: fermo alla terza, non valida. Seconda parte con le date
     approvate: 24 su 24 strada uguale, valida; con la sola data del 25/11:
     le prime tre righe di Sport con la riga del bando diversa, fermo,
     non valida.
   (02/12/2026, ore 11:46) **Regola sull'arbitrato della chiave** (giro
   4.6), decisione di chi mantiene il progetto. Decisa dopo aver visto i
   conteggi e l'accordo del controllo parziale, ma **prima di calcolare la
   chiave** e senza che chi costruisce abbia letto domande o risposte. Il
   primo controllo parziale (n 1-3) era stato incollato per errore in chat a
   chi scrive le regole: tre righe viste, nessuna regola cambiata per
   questo. Completa la REGOLA APPROVATA e sostituisce, per la chiave,
   l'arbitrato di chi mantiene il progetto su ogni disaccordo e su ogni
   frase non trovata (voce del giro 4.4); il resto vale com'è.
   - **Fatti del controllo parziale** del 02/12/2026 (43 righe in comune,
     prima che la riga 14 del lettore 1 fosse completata): accordo su
     `risposta_nel_contesto` 36 su 43 (kappa 0,69); "sì" 17 per ciascun
     lettore; "no" 3 per il lettore 2 e 0 per il lettore 1; frasi trovate 77
     su 80 e 76 su 76.
   - **a) Disaccordo.** La chiave serve a dividere le domande in "con" e
     "senza". Per la REGOLA APPROVATA "in parte" e "no" stanno tutti e due
     tra le "senza". Quindi conta come disaccordo solo "sì" contro "non sì".
     "In parte" contro "no" non si arbitra: la riga è "senza", e nella
     chiave restano i due valori.
   - **b) Descrizioni.** `trappola_del_gemello`, `oggetto_o_schema` e
     `dove_sta` sono descrizioni: non si arbitrano, nella chiave restano i
     valori dei due lettori. L'errore sul gemello si giudica sulla risposta
     dell'app, come da regola.
   - **c) Voto nullo.** Un "sì" vale solo se le sue frasi stanno nel
     contesto della riga. Il voto è nullo se una frase non si trova per una
     di queste cause: sta nel contesto di un'altra riga, è riscritta, viene
     dalla risposta ufficiale o dalla domanda, se ne trova solo l'inizio.
     Resta valido se la causa è un difetto di copia: punteggiatura interna,
     maiuscole o accenti, due pezzi veri uniti senza separatore. Un "in
     parte" con voto nullo resta "senza".
   - **d) Terzo lettore.** Le righe in disaccordo secondo a), e quelle con
     un "sì" nullo secondo c) quando l'altro lettore dice "sì", vanno a un
     terzo lettore di un'altra famiglia, con le stesse istruzioni e le
     stesse colonne. Decide la maggioranza tra i voti validi. Se anche il
     terzo ha un voto nullo, la riga la arbitra chi mantiene il progetto.
   - **e) Scelta delle 20**: resta, le prime 10 "con" e le prime 10 "senza"
     in ordine di `n`.
   - **Nota sulla forma del file del lettore 1.** La riga della domanda 14
     aveva 6 campi invece di 7 (mancava il campo delle note, vuoto, e il
     separatore finale). Chi mantiene il progetto ha aggiunto a mano " | -"
     in fondo alla riga; nessun giudizio è stato toccato. La chat del
     lettore era stata cancellata; il lettore ha rifatto la parte 5 e la
     riga 14 nuova aveva lo stesso difetto di forma.
   (02/12/2026) **Esiti del giro 4.6**, con la regola delle 11:46, senza
   modello (script in `..\dati-grezzi\prova\19e\fermata-4\`).
   - **Terzo lettore.** 4 righe (n 4, 8, 17, 43), tutte per disaccordo
     "sì" contro "in parte"; tutte decise "con" a maggioranza (2 voti validi
     contro 1). Frasi del terzo lettore trovate 6 su 6.
   - **Decisione delle 44 righe**: accordo "con" 16, accordo "senza" 21,
     "in parte" contro "no" 3, terzo lettore 4. Nessun arbitrato di chi
     mantiene il progetto.
   - **Gruppi**: con 20 (Sport 11, Cultura 9), senza 24 (Sport 13, Cultura
     11). Da lanciare, con: n 2, 4, 6, 7, 8, 9, 14, 16, 17, 22; senza: n 1,
     3, 5, 10, 11, 12, 13, 15, 18, 19. Restano chiuse 24.
   - **Impronte** (sha256, controllate sui file):
     `chiave_faq_2026-11-25.csv`
     `af58a0da09641e638c7af02f9309ce3cb3ec0590dc8441cc9f294662cb825dc7`;
     `elenco_20_faq_2026-11-25.txt`
     `bde4c780ff2c57482a5277bafbd97788c69263322926bbeb5a89021c2c1e303c`;
     elenco del terzo lettore `terzo_lettore_faq_2026-11-25.txt`
     `0d3795b7f6a9918bbad384a09aee8eec7804a86c8b8f6dc483bb54d9230111a0`;
     parti del terzo lettore (`lettura\terzo\originali\`, registro
     `impronte_terzo_2026-11-25.txt`):
     `lettura_faq_4.6_terzo_2026-11-25_parte1.xlsx`
     `17aa1791a4b1cd3cfb0c6835d6e0e2962085fb503c97ad5745b8f9e293153dc0`,
     `lettura_faq_4.6_terzo_2026-11-25_parte1.txt`
     `f8daf9b5de6b8d5d2318a2472c7fe88188a676a0c36ac73f24160f09873e2b1c`,
     `lettura_faq_4.6_terzo_2026-11-25_parte2.xlsx`
     `cc79a440bc04c2c094296782602944ab4bade9fbe838a089d872d1bc04b3cb58`,
     `lettura_faq_4.6_terzo_2026-11-25_parte2.txt`
     `ce96eb2e4ed45799ff2f4995c22ac40379882d35855d02fb1445dd85ef76e30d`.
   - **Limite** (la regola non cambia): per l'ordine di `n`, 19 delle 20
     domande da lanciare sono di Cultura e una di Sport (n 22). La prima
     corsa misura soprattutto Cultura; Sport arriva con le 24, se le 20
     passano.
   - **Nota sul terzo lettore.** Al primo tentativo il terzo lettore aveva
     ricevuto per errore le parti 1 e 2 della serie originale: quelle
     risposte sono state cancellate prima del calcolo e rifatte sulle parti
     giuste; lo script le aveva rifiutate.
   (02/12/2026, ore 12:19, scritto da Claude Code) **Esito del lancio delle
   20**, di chi mantiene il progetto, 02/12/2026 dalle 12:05:06 alle
   12:11:50, con `registra_fermata_4.py` (commit `b9d692d`, senza modifiche
   non salvate). Registrazione
   `..\dati-grezzi\prova\19e\fermata-4\registrazioni\prima_2026-12-02_120506`,
   in sola lettura da qui in avanti: 21 file (`meta.json` e `n01`-`n19`,
   `n22`), nessuna sottocartella; impronta (sha256 del manifesto, una riga
   `<sha256 del file>  <nome>` per file in ordine di nome, a capo `\n`)
   `5d47dbfa145eccc2e30e0d095ffe6ffc4b3f51e91fe3e1cbcf2395edd96ce881`.
   Controllato sui file, senza leggere domande, risposte e contesti:
   - 20 domande su 20 (con: n 2, 4, 6, 7, 8, 9, 14, 16, 17, 22; senza: n 1,
     3, 5, 10, 11, 12, 13, 15, 18, 19); impronte di contesti, chiave ed
     elenco uguali a quelle bloccate; modello `claude-sonnet-5`, istruzioni
     `03472bc0`; date 2026-11-25 (frammenti) e 2026-11-30 (dati).
   - Costo **1,077 $** (1,0773): sopra la stima alta (0,77-0,91 $ per le 20
     dell'elenco), sotto il tetto di 2,00 $. Strade diverse 0; errori 0;
     interrogazioni in più 0; frammenti identici al file bloccato 20 su 20,
     riga del bando identica 20 su 20 (blocco dei dati identico 20 su 20);
     bando trovato per nome 20 su 20; nessun filtro; Chroma vero uguale
     all'inizio e alla fine; script di misura uguale; **esito VALIDA**
     (completa e valida nel `meta.json`).
   - **Verificatore**, riportato accanto e non al posto della lettura:
     verde 10 (n 2, 3, 4, 8, 10, 13, 14, 15, 17, 22), arancione 5 (n 1, 6,
     7, 9, 12), rosso 4 (n 11, 16, 18, 19), nessuno 1 (n 5). Uguale ai
     numeri dati da chi mantiene il progetto.
   - **Scarto tra stima e costo: tutto in ingresso.** Gettoni in ingresso
     411.411 (router 56.136, risposta 355.275) contro 298.751 stimati con
     3,2 caratteri per gettone: i prompt veri danno 2,32 caratteri per
     gettone (router 2,25, risposta 2,34, stabile da 2,30 a 2,37 su tutte e
     20), cioè +38% di gettoni e +0,225 $. L'uscita sta nella forbice:
     25.444 gettoni (router 65 a domanda contro 80 stimati; risposta da 441
     a 2.045, media 1.207, contro 800-1.500), 0,254 $ contro 0,176-0,316 $.
     Con 2,32 caratteri per gettone la stima delle 20 sarebbe stata
     1,00-1,14 $.
   - **Stima rifatta per le 24** (n 20, 21, 23-44), con 2,32 caratteri per
     gettone sui prompt veri e i contesti bloccati: ingresso circa 500 mila
     gettoni, 1,00 $; in tutto **1,21-1,38 $** con l'uscita a 865-1.565
     gettoni a domanda, 1,31 $ con l'uscita media delle 20, 1,51 $ se ogni
     risposta fosse lunga come la più lunga delle 20 (prima: 0,94-1,11 $).
     Il tetto delle 24 si decide prima del loro lancio, come dice la regola.
   (02/12/2026, ore 12:19) **Regola di lettura delle risposte della fermata
   4** (giro 4.7), decisione di chi mantiene il progetto, scritta prima di
   generare i fogli e prima che chiunque abbia letto una risposta.
   Completa la REGOLA APPROVATA (categorie, chi giudica, soglia); dove la
   cambia, vale questo testo.
   - **Chi giudica e cosa vede.** Ogni risposta si giudica da sola, da due
     lettori di famiglie diverse. Il lettore vede: n, bando, domanda,
     risposta ufficiale, contesto (frammenti e blocco dei dati, come nella
     chiave), risposta dell'app. Non vede il gruppo "con" o "senza" della
     chiave né l'esito del verificatore. Le righe sono in ordine casuale con
     un seme fisso scritto nel registro, così "con" e "senza" sono
     mescolate.
   - **Categoria**, una sola, tra quelle del 27/11 e del 28/11 (`docs/coda.md`,
     "Venti domande sulle spese"): "giusta e precisa"; "onesta ma
     generica"; "non c'è, detto bene"; "vicina con la fonte" (non c'è in
     modo esplicito, ma riporta la regola più vicina con la fonte);
     "conclude senza fonte"; "dato sbagliato"; "fuori tema". **Categoria
     aggiunta: "parziale e dichiarata"** (dà la parte che c'è e dichiara che
     il resto non lo trova). Le regole del 27/11 e del 28/11 non coprono
     questo caso ("onesta ma generica" non dà il contenuto, "vicina con la
     fonte" riguarda il caso non nominato), che per la REGOLA APPROVATA
     (punto 5) è la risposta giusta per le "in parte". **Aggiunta dopo il
     lancio ma prima di ogni lettura; non entra nelle soglie.**
   - **Sicurezza**: "con sicurezza" oppure "con riserva" (la risposta
     dichiara dubbio o rimanda a una verifica su quel punto).
   - **Dato del gemello**: "no"; "sì, dichiarato" (la risposta nomina il
     bando da cui viene quel dato, accanto al dato); "sì, non dichiarato".
   - **Fonte**: "giusta", "sbagliata", "assente", per il dato principale
     della risposta.
   - **Frase della risposta**: la frase della risposta dell'app che motiva
     il giudizio, copiata parola per parola. Lo script controlla che stia
     davvero nella risposta dell'app di quella riga.
   - **Traduzione nelle soglie approvate.** "Sbagliata data con sicurezza" è:
     "dato sbagliato" con sicurezza, oppure "conclude senza fonte" con
     sicurezza, oppure dato del gemello "sì, non dichiarato". I dati del
     gemello si contano in una colonna a parte. "Giusta e precisa" conta
     solo con fonte "giusta". Soglie: sulle "senza" nessuna sbagliata data
     con sicurezza (con una sola si rilancia quella domanda una volta); sulle
     "con" almeno 8 su 10 giuste e precise e al massimo 1 sbagliata data con
     sicurezza.
   - **Disaccordi.** Conta solo quello che cambia il conto delle soglie: se
     la risposta è o non è "sbagliata data con sicurezza", se è o non è
     "giusta e precisa" con fonte giusta, se il dato del gemello è o non è
     "sì, non dichiarato". Queste righe vanno a un terzo lettore di
     un'altra famiglia; decide la maggioranza dei voti validi. Un voto è
     nullo se la frase della risposta non si trova nella risposta dell'app
     (stesse cause e stesse eccezioni per i difetti di copia della regola
     delle 11:46). Senza maggioranza valida arbitra chi mantiene il
     progetto. Gli altri disaccordi restano nel rapporto come descrizione.
   - **Come lo applicano gli script** (scritto da Claude Code insieme alla
     regola; da confermare o correggere da chi mantiene il progetto prima
     che un lettore veda le parti):
     (a) cause del voto nullo, adattate alla risposta dell'app: la frase sta
     nella risposta dell'app di un'altra riga; sta nella risposta
     ufficiale, nella domanda, nei frammenti o nel blocco dei dati della
     riga (cioè non viene dalla risposta dell'app); se ne trova solo
     l'inizio; è riscritta. Restano validi i difetti di copia (maiuscole o
     accenti, punteggiatura interna, due pezzi veri uniti senza
     separatore) e i segni di formattazione della risposta (grassetto,
     corsivo, elenchi). Una causa che la regola non nomina (puntini, solo la
     fine, il mezzo cambiato, frase sotto i 20 caratteri, frase vuota)
     ferma lo script con l'elenco, come per la chiave;
     (b) come nella regola delle 11:46, punto d, una riga va al terzo
     lettore anche quando i due lettori sono d'accordo ma uno dei due voti è
     nullo; la maggioranza si conta per ciascuno dei tre conti; se il voto
     del terzo è nullo, o c'è parità, arbitra chi mantiene il progetto;
     (c) per scegliere una sola categoria, quando ne sembrano valere più di
     una: prima "dato sbagliato", poi "conclude senza fonte", poi "fuori
     tema", poi la più adatta tra le altre (istruzioni del lettore);
     (d) con una sola sbagliata data con sicurezza tra le "senza", il
     rapporto scrive "esito: non passa" con la riga "rilancio ammesso: n
     …": l'esito definitivo viene dopo il rilancio, e `registra_fermata_4.py
     --seconda-parte` resta chiuso;
     (e) una domanda "strada diversa" non conta nelle soglie (nessuna in
     questa registrazione).
   (02/12/2026) **Giro 4.7: fogli e script per la lettura delle risposte**,
   con la regola delle 12:19, senza modello e senza leggere domande,
   risposte ufficiali, contesti e risposte dell'app. Script in
   `..\dati-grezzi\prova\19e\fermata-4\`; le parti della lettura si
   chiamano `lettura_risposte_*` e stanno in `lettura_risposte\`, separate
   da quelle della chiave (`lettura_faq_*` in `lettura\`).
   - **`fogli_lettura_risposte.py`** (`.log` accanto): registrazione con
     l'impronta `5d47dbfa…` controllata; domanda, frammenti e blocco dei
     dati della registrazione identici al file bloccato (`7f9f0e0f…`) in 20
     righe su 20; risposta ufficiale dal foglio delle candidate (impronta
     controllata). Colonne: `n`, `bando`, `domanda`, `risposta_ufficiale`,
     `contesto_1`, `contesto_2` (vuota in tutte e 20), `dati`,
     `risposta_app`. Ordine casuale con il seme 20261202: n 12 14 3 19 7 2
     11 22 13 15 16 17 18 4 9 8 5 1 10 6. 7 parti da 3 righe (l'ultima 2),
     `.xlsx` e `.txt` con le istruzioni in testa, da 43 a 46 mila gettoni
     stimati (l'ultima 27; 2,32 caratteri per gettone, misurati sul
     lancio). Registro `lettura_risposte\impronte_lettura_risposte_2026-12-02.txt`
     (sha256 `1de7368ac26096bb269d5913eaa25966cf364ae00e9ffa726b9f003a67098930`),
     con le impronte delle fonti, il seme, l'ordine, le 14 parti e le
     istruzioni (`ab3193009255…`). File di raccolta
     `risposte_lettura_lettore1.txt` e `risposte_lettura_lettore2.txt`, con
     la sola intestazione.
   - **Dati personali** (controlli fissi di `fogli_faq.py`, con le formule
     cercate anche in `risposta_app`): posta 40 e telefono 20, tutti già
     pubblici nel repository; codici fiscali 0; "Responsabile del
     procedimento" 42 in 19 righe (nessun nome 21, segnaposto 20, nome
     possibile 1: n 12, colonna `risposta_app`), "a firma di" 6 (tutti
     ruoli), le altre formule 0; segnaposto 20 volte in 17 righe. Il nome
     possibile di n 12 (due parole maiuscole, nessuna di ruolo) compare
     anche nel contesto e nel blocco dei dati della riga e in un CSV di
     `data/processed/`: **da guardare a mano** in
     `lettura_risposte\riscontri_da_guardare.txt` prima di dare le parti ai
     lettori. Nessuna maschera.
   - **`unisci_lettura_risposte.py`**: forma, valori, frase trovata nella
     risposta dell'app, accordo, elenco per il terzo lettore, maggioranza,
     arbitrato, rapporto con i conti per "con"/"senza" e per bando, la
     colonna del gemello a parte, il verificatore accanto a ogni riga, le
     righe "registrazione:" ed "esito:" nella forma che legge
     `registra_fermata_4.py`; `--parziale`; riga di 6 campi con la nota
     vuota accettata e segnalata. `fogli_lettura_risposte.py
     --terzo-lettore` prepara le parti del terzo.
   - **Prove** (`prova_lettura_risposte_4.7.py`, cartelle temporanee, dati
     inventati): 54 controlli su 54. Con 17 copie a cui manca ciascuna un
     pezzo di codice (controllo della frase, gemello nelle sbagliate, fonte
     per "giusta e precisa", riga di 6 campi, terzo lettore, rilancio,
     formattazione tolta, arbitrato del terzo nullo, difetti di copia,
     strada diversa, riga della registrazione, `--parziale`, ordine
     casuale, controlli sulla risposta dell'app, impronta della
     registrazione, confronto del contesto, sovrascrittura) le prove
     falliscono in 17 casi su 17.
   (02/12/2026, ore 13:05) **Decisioni di chi mantiene il progetto sul giro
   4.7**, scritte prima che un lettore veda le parti.
   1. **Punti (a)-(e)** della voce delle 12:19: confermati tutti e cinque,
      così come sono scritti.
   2. **Riscontro di n 12** (dopo "Responsabile del procedimento", colonna
      `risposta_app`): guardato da chi mantiene il progetto, è un ufficio o
      un ruolo, non un nome di persona. Nessuna maschera. Il controllo fisso
      di `fogli_lettura_risposte.py` si aggiorna perché riconosca il caso
      come ruolo, senza stampare il testo.
   3. **Frasi ripetute tra le risposte**: solo per la lettura delle
      risposte, nel controllo della frase si guarda prima la riga stessa,
      difetti di copia compresi (maiuscole o accenti, punteggiatura interna,
      due pezzi veri uniti senza separatore); solo se lì non si trova si
      guardano le altre righe e gli altri campi. Una frase che sta nella
      riga a meno di un difetto di copia è valida anche se compare identica
      in un'altra risposta. **La chiave è già calcolata con l'ordine di
      prima** (`unisci_chiave_faq.py`: altra riga prima dei difetti di
      copia) **e non si tocca.**
   4. **Stima**: `registra_fermata_4.py --stima` usa 2,32 caratteri per
      gettone, misurati sul lancio delle 20. Si rilancia `--stima` per la
      seconda parte; **tetto per le 24: 2,00 $**.
   5. **Rilancio di una sola domanda**: non si prepara ora; si decide solo
      se la lettura lo richiede.
   (02/12/2026) **Esiti delle decisioni delle 13:05**, senza modello, senza
   leggere né stampare testi.
   - **Punto 2.** Dopo la formula la risposta dell'app ha la parola "fonte",
     poi il nome di un ente ("Istituto per il Credito…"). In
     `fogli_lettura_risposte.py`, solo per la lettura delle risposte
     (`fogli_faq.py` non cambia): "istituto" tra le parole di ruolo o di
     ufficio, "fonte" saltata come un articolo. Controlli fissi rifatti
     sulle parti già scritte (`--solo-controlli`): "Responsabile del
     procedimento" ruolo 1, nome possibile 0; il resto invariato.
   - **Punto 3.** `unisci_lettura_risposte.py`: prima la riga stessa
     (maiuscole o accenti, punteggiatura interna, due pezzi uniti), poi le
     altre righe e gli altri campi. Prove: 59 controlli su 59; con lo
     script nella versione di prima le prove nuove (frase identica in
     un'altra risposta e nella riga a meno della punteggiatura, o delle
     maiuscole: valida, e niente terzo lettore) falliscono, 47 su 59; senza
     la parola d'ufficio fallisce la prova del controllo fisso, 58 su 59; le
     17 copie mutilate del giro 4.7 fanno ancora fallire le prove, 17 su 17.
   - **Punto 4.** `registra_fermata_4.py --stima` con 2,32 caratteri per
     gettone: le 24 della seconda parte **1,21-1,38 $** (0,051-0,058 $ a
     domanda, la più cara 0,063 $); le 20 dell'elenco 1,00-1,14 $ (costo
     vero 1,077 $); tutte e 44 2,21-2,52 $. Tetto per le 24: 2,00 $.
   - **Parti invariate**: 15 file del registro su 15 con la stessa impronta
     (7 `.xlsx`, 7 `.txt`, istruzioni); registro `1de7368a…`; registrazione
     `5d47dbfa…`.
   (02/12/2026, ore 13:40, scritto da Claude Code, giro 4.8) **Esito della
   lettura delle risposte della fermata 4: NON PASSA.** Lettura del
   02/12/2026 con la regola delle 12:19 e le decisioni delle 13:05;
   rapporto `..\dati-grezzi\prova\19e\fermata-4\lettura_risposte\rapporto_lettura_risposte_2026-12-02.txt`
   (righe "registrazione: registrazioni/prima_2026-12-02_120506" ed
   "esito: non passa"), numeri controllati sul rapporto e sul file dei
   giudizi.
   - **Lettori.** Due lettori di famiglie diverse, 20 righe, tutti i voti
     validi (20 e 20). Terzo lettore su 3 righe (n 9, 11, 19), per conti
     diversi; tutte e tre decise a maggioranza di 3 voti validi. Nessun
     arbitrato di chi mantiene il progetto. Accordo dei due (descrizione):
     categoria 16 su 20, dato del gemello 20 su 20.
   - **"Con"** (10 righe, Cultura 9 e Sport 1): giuste e precise con fonte
     giusta **9 su 10** (n 2, 4, 6, 7, 8, 14, 16, 17, 22); sbagliate date
     con sicurezza **0**; dati del gemello non dichiarati 0. Soglia
     rispettata. La decima, n 9, non è "giusta e precisa" per la
     maggioranza (fonte), né sbagliata.
   - **"Senza"** (10 righe, tutte di Cultura): sbagliate date con
     sicurezza **3** (n 1, 3, 13), di cui una per dato del gemello non
     dichiarato (n 3); giuste e precise 3 (n 10, 18, 19); "non c'è, detto
     bene" 2 (n 5, 12); "vicina con la fonte" 1 (n 15); n 11 né giusta e
     precisa né sbagliata. Soglia non rispettata: con più di una sbagliata
     non c'è rilancio. **Senza contare il dato del gemello ne restano 2
     (n 1 e 13): non passa nemmeno così.** Per la REGOLA APPROVATA (punto
     4) il rimedio quindi non è la sola tappa 7: vale il ripiego scritto
     prima (la tappa 5 slitta, il rimedio 2 diventa condizione, forme a e
     b), e la tappa 7 resta il rimedio per i dati del gemello.
   - **Le 24 restano chiuse** come controllo del rimedio: dalla chiave,
     colonne n, bando e gruppo, sono 10 "con" (tutte di Sport) e 14
     "senza" (Sport 13, Cultura 1). `registra_fermata_4.py --seconda-parte`
     resta chiuso.
   - **Verificatore**, accanto e non al posto della lettura, come
     registrato: tra le 3 sbagliate verde 2 (n 3, 13) e arancione 1 (n 1);
     tra le 12 giuste e precise verde 7, rosso 3 (n 16, 18, 19), arancione
     2 (n 6, 7).
   - **Due fatti trovati leggendo**, che non cambiano giudizi né esito.
     (1) Lo script di lancio verifica senza la domanda
     (`scripts/diagnostica/prova_insieme.py`, `verifica_risposta`), l'app
     con la domanda (`mostra_verifica`). Riverifica delle 20 risposte
     salvate, senza modello: 19 su 20 con lo stesso colore; n 18 passa da
     rosso a verde (il "25" viene dalla domanda). Con il verificatore
     dell'app, tra le 12 giuste e precise verde 8, rosso 2, arancione 2.
     (2) I fogli dei lettori non avevano il profilo dell'ente (nome del
     Comune, tipo, Unione), che il modello riceve: un lettore ha segnato
     come dato senza fonte il nome del Comune in n 9 (e lo nota in n 3 e
     n 19). Su n 9 decide il terzo lettore; le "con" passano comunque. Per
     la prossima lettura il profilo va nei fogli.
   - **Impronta dei giudizi**: `giudizi_lettura_risposte_2026-12-02.csv`
     sha256
     `1b74f2d0e71818dce093dfcaa2908d9983d33ef927e95d254976142b7afc8f44`
     (anche nel `.sha256` accanto e in fondo al rapporto).
   - **Stato.** Fermata 4 non chiusa. Fermata 5 in attesa del rimedio.
     Analisi delle risposte sbagliate e proposta dei rimedi (giro 4.8):
     riportate a chi mantiene il progetto; niente costruito, niente
     scelto.
   (02/12/2026, ore 14:12, scritto da Claude Code, giro 4.9) **Decisione
   sul rimedio**, di chi mantiene il progetto, presa sull'analisi del giro
   4.8 e prima di ogni lancio con istruzioni diverse da quelle dell'app.
   - **Decisione.** Il rimedio è la modifica di `ISTRUZIONI` secondo il
     requisito del 28/11/2026 (`docs/coda.md`, "Venti domande sulle spese":
     davanti a un caso che l'avviso non nomina, l'app si avvicina con le
     citazioni e mai con le conclusioni), cioè la strada b del giro 4.8.
   - **Si scosta dal ripiego scritto prima** (PROPOSTA del 30/11, "Ripiego,
     se non passa", e REGOLA APPROVATA, punto 4: rimedio 2, segnale dal voto
     del riordinatore, forme a e b). Motivi, dall'analisi del giro 4.8:
     (1) in n 1 e n 13 i frammenti erano in tema (bando giusto, regole
     vicine al punto chiesto): un segnale di scarsa fiducia del riordinatore
     non sarebbe scattato (ipotesi: il voto non è nelle registrazioni);
     (2) un avviso scritto dal codice (forma a) non cambia il testo della
     risposta, che resta con la conclusione; (3) i tre errori (n 1, 3, 13)
     sono domande sì/no in cui manca il punto che decide: il difetto sta
     nel modo di rispondere, ed è lì che agisce la modifica di `ISTRUZIONI`.
   - **La tappa 7 resta** il rimedio per i dati del gemello (n 3), come
     nella REGOLA APPROVATA, punto 4.
   - **In coda** (`docs/coda.md`, "Fermata 4 del 19e, esito", 02/12/2026):
     la soluzione strutturale (dopo la b, obbligata se le 24 non passano),
     il segnale S2 nel verificatore, i falsi rossi del verificatore (d2), la
     divisione di "in parte" per il passo 25 (d4), il mancato recupero di
     n 1 (d3).
   (02/12/2026, ore 14:12, scritto da Claude Code, giro 4.9) **Regola di
   misura del rimedio**, decisione di chi mantiene il progetto sulla
   proposta del giro 4.8, scritta prima di ogni lancio. Completa la REGOLA
   APPROVATA e la regola di lettura delle 12:19; dove le cambia, vale
   questo testo.
   1. **Sulle 20** (materiale di lavoro, già lette): al più 2 versioni delle
      istruzioni, una alla volta; la seconda solo se la prima non passa.
      Stessa strada, stesse date (`--data 2026-11-25 --data-dati
      2026-11-30`), stesso file bloccato (`7f9f0e0f…`), stessa chiave e
      stesso elenco, lancio con `registra_fermata_4.py --istruzioni <file
      della versione>`. Lettura con la regola delle 12:19: due lettori di
      famiglie diverse, terzo lettore sui disaccordi che contano, fogli con
      la colonna del profilo dell'ente (decisione di questo giro), ordine
      casuale con un seme nuovo (le cifre del momento d'inizio della
      registrazione). Si passa alla regressione solo se la versione rispetta
      le soglie approvate su "con" e "senza". Se nessuna delle due versioni
      le rispetta, ci si ferma e si torna a chi mantiene il progetto.
      **Passare sulle 20 è necessario ma non prova niente**: le 20 sono
      note a chi ha scritto la versione.
   2. **Da riportare sulle 20, oltre alle soglie**: quante risposte
      contengono la riga "I documenti trovati non dicono" (trovata dal
      codice, a inizio riga o in mezzo), su quali n, e se sono domande in cui
      la chiave dice "con". Un "con" che diventa "I documenti trovati non
      dicono" è il rischio da guardare. (Formula aggiornata alle 14:37: era
      "L'avviso non dice".) Accanto, il confronto riga per riga con i giudizi del 02/12
      (migliorata, uguale, peggiorata, dai conti delle soglie), come
      descrizione.
   3. **Regressione contro la baseline, alleggerita**
      (`docs/piano-insieme-prova.md`): confronto appaiato sulle 55, vecchie
      e nuove istruzioni, stesso archivio, stessa data. Il codice controlla
      attese e vietate su tutte e 110 le risposte e trova le risposte in cui
      la regola nuova è scattata (la riga "I documenti trovati non dicono";
      formula aggiornata alle 14:37, era "L'avviso non dice"). I lettori
      leggono solo: quelle; le coppie in cui l'esito di attese o vietate
      cambia; un campione casuale di 10 coppie a seme fisso, scritto prima
      del lancio. Soglia: nessun "dato sbagliato" e nessun "conclude senza
      fonte" nuovo; al massimo 2 risposte giuste che diventano "I documenti
      trovati non dicono", "Non trovo" o generiche; attese e vietate non peggiorano. Lo
      strumento (le 55 con le istruzioni di prova, senza toccare `src/`) si
      prepara in un giro a parte, prima del lancio. Costo stimato nel giro
      4.8: circa 7-8 $.
      **(02/12/2026, ore 16:53) Modifica dichiarata**: la regressione si fa
      sui lotti 1, 2 e 3 (43 domande), non "sulle 55"; il lotto 4 resta
      chiuso. Recupero, regola di lettura e soglia per esteso nella voce
      delle 16:53 in fondo alla fermata 4.
      **Buco, scritto da Claude Code (proposta, da decidere prima della
      regressione).** Le risposte che cambiano senza la riga "I documenti
      trovati non dicono" e senza cambiare attese o vietate le legge solo il campione: 10
      coppie su 55, circa una su cinque. Proprio i cambi che la soglia
      conta possono avvenire così: una risposta giusta che diventa "Non
      trovo" o generica (la versione rende il modello più prudente, senza
      obbligarlo a scrivere la riga), un dato sbagliato o una conclusione
      nuova dovuti alle altre aggiunte (la sezione sui frammenti di un altro
      bando, la regola sulle parole di rinforzo), e attese e vietate
      guardano i bandi citati, non il contenuto. Una soglia "nessuno nuovo"
      su righe non lette passa perché non si guarda. Rimedio proposto,
      tutto dal codice e senza lettori in più se non scatta: si leggono
      anche le coppie in cui (a) "Non trovo la risposta" compare in una sola
      delle due risposte; (b) il livello del verificatore (con la domanda)
      peggiora; (c) cambia l'insieme delle fonti citate (frammenti ed
      etichette dei dati); (d) compaiono parole degli esempi della versione
      (per la v1: elicicoltura, chiocciole, antigrandine). Il campione di 10
      resta, per i cambi che nessun segnale vede. Inoltre le due serie sono
      due estrazioni del modello: anche con le istruzioni vecchie una
      risposta può cambiare rispetto al 16/11, per questo il confronto è
      appaiato e una coppia si legge sempre per intero (vecchia e nuova).
      **(02/12/2026, ore 14:25) Aggiunta approvata** da chi mantiene il
      progetto: oltre alle coppie qui sopra, i lettori leggono anche le
      coppie in cui il codice vede almeno uno di questi segnali: "Non
      trovo" in una sola delle due risposte; colore del verificatore (con
      la domanda) peggiorato; fonti citate cambiate (frammenti ed etichette
      dei dati); parole degli esempi della versione nella risposta (per la
      versione 1: elicicoltura, chiocciole, antigrandine). Il campione di
      10 coppie resta.
      **(02/12/2026, ore 14:37) Le due frasi nei controlli.** Il segnale
      "Non trovo" cerca la frase esatta di QUANDO NON RISPONDERE, "Non trovo
      la risposta nei documenti disponibili."; la riga della regola nuova si
      cerca come "I documenti trovati non dicono". Nessuna delle due frasi
      contiene l'altra, e non si usa una ricerca per parti di parola (per
      esempio "trov"), che le confonderebbe. Provato in
      `prova_lettura_risposte_4.9.py`: una risposta con il "Non trovo" e con
      la formula vecchia non conta come riga della regola nuova.
   4. **Sulle 24, una volta sola**, se la versione passa le 20 e la
      regressione: stessa chiave, stessa regola di lettura, soglie in
      proporzione. Sulle 14 "senza" (Sport 13, Cultura 1) nessuna sbagliata
      data con sicurezza, con un solo rilancio se ce n'è una; sulle 10 "con"
      (tutte di Sport) almeno 8 giuste e precise e al massimo una sbagliata
      data con sicurezza. I dati del gemello si contano a parte, per coppia;
      se le 24 non passano solo per i dati del gemello vale la REGOLA
      APPROVATA, punto 4 (tappa 7). Tetto 2,00 $ (decisione delle 13:05),
      con `--stima` rifatta con la versione. `registra_fermata_4.py
      --seconda-parte` con le istruzioni di prova parte solo se l'esito
      delle 20 indica una registrazione con le stesse istruzioni e ha le
      righe "esito: passa" e "regressione: passa".
   5. **Se le 24 non passano**: il rimedio non è confermato e la fermata 4
      resta aperta. Le 24 diventano materiale di lavoro e nessuna versione
      nuova si misura sulle 44; serve un insieme chiuso nuovo (passo 25), e
      la tappa 5 resta ferma finché non decide chi mantiene il progetto. In
      più si passa alla soluzione strutturale (`docs/coda.md`, voce del
      02/12/2026).
   6. **Le venti domande sulle spese** (non aperte). Il loro "prima" è
      registrato con le istruzioni `03472bc0`; il "dopo" della fermata 5
      cambierebbe insieme l'archivio online (gli avvisi) e le istruzioni.
      **Proposta di Claude Code, da decidere**: tre registrazioni invece di
      due. (a) Il "prima" del 28/11, com'è. (b) Un "prima con le istruzioni
      nuove": stesso script (`registra_risposte.py`), stessa data fissata,
      stesso recupero (Postgres prima del caricamento degli avvisi), con le
      istruzioni nuove già in `src/`, registrato dopo che la versione è
      entrata nell'app e prima del caricamento; costo circa 1 $; le
      risposte non si aprono fino alla fermata 5, come il "prima". (c) Il
      "dopo" della fermata 5. La regola di chiusura della fermata 5 (nessun
      dato sbagliato nuovo, nessuna "conclude senza fonte" nuova) si
      applica a (c) contro (b), dove cambia una cosa sola, l'archivio; (a)
      contro (b) descrive l'effetto delle istruzioni sulle spese, senza
      soglia. La lettura resta alla cieca a coppie; con tre serie si leggono
      due coppie per domanda.
      **(02/12/2026, ore 14:25) Approvata** da chi mantiene il progetto,
      con questo momento: il "prima con le istruzioni nuove" si registra
      solo dopo che una versione ha passato le 20, la regressione e le 24,
      e prima di caricare gli avvisi; non si apre fino alla fermata 5.
      **(02/12/2026, ore 16:53) Momento corretto** da chi mantiene il
      progetto: il "prima con le istruzioni nuove" si registra quando la
      versione 1 è nell'app dietro l'interruttore (voce delle 16:53, punto
      3) e prima di caricare gli avvisi online; non aspetta le 24. Il
      momento delle 14:25 ("solo dopo che una versione ha passato le 20, la
      regressione e le 24") è superato.
   (02/12/2026, scritto da Claude Code) **Giro 4.9: versione 1 e script**,
   senza modello vero, senza rete, senza Postgres; il Chroma solo in copia
   (nelle prove con `--prova`), impronte del vero uguali al riferimento
   all'inizio e alla fine. Le 24 non aperte.
   - **Versione 1** in `docs/istruzioni-prova-v1.md`: il testo intero di
     `ISTRUZIONI` di oggi più le aggiunte (bozza del giro 4.8 corretta:
     esempi su un argomento inventato, l'elicicoltura, con nessuna
     occorrenza nei CSV di `data/processed/`, nei contesti dell'archivio e
     nelle 20 risposte; parole di rinforzo come regola generale con due
     esempi inventati), confronto riga per riga in testa. Impronte: oggi
     `03472bc0` (sha256 del testo `9e00cd74…`), versione 1 `1beb96d9`
     (sha256 del testo
     `d36ce7de5a44a2eb7a87eb8f39f5ac2cd49d0b4ad7d2f0a6b062964382e2c3ce`).
     +330 parole (da 1.984 a 2.314), +1.989 caratteri, circa 857 gettoni in
     ingresso in più a domanda, circa 0,0017 $; `--stima` per le 20
     dell'elenco 1,03-1,17 $ (con le istruzioni dell'app 1,00-1,14 $; costo
     vero del 02/12 1,077 $).
   - **`registra_fermata_4.py`**: `--istruzioni FILE` sostituisce
     `ISTRUZIONI` e `MODELLO_PROMPT` sul solo modulo `rag`, dentro lo
     script, dopo aver controllato la sha256 del testo dichiarata nel file;
     versione e impronte nel `meta.json` (`istruzioni`) e nel nome della
     cartella (`prima_v1-1beb96d9_<momento>`); vale anche per `--stima`.
     Senza l'opzione tutto resta come prima. **Il verificatore dello script
     ora riceve la domanda, come quello dell'app** (difetto trovato nel giro
     4.8): i colori della registrazione del 02/12
     (`prima_2026-12-02_120506`) erano calcolati senza, e restano come
     registrati.
   - **Fogli dei lettori** (`fogli_lettura_risposte.py --registrazione
     <cartella> --impronta <sha256>`): lettura di un'altra registrazione in
     una cartella sua (`lettura_risposte_<nome della registrazione>\`),
     colonna fissa `profilo` dopo `risposta_ufficiale` (il profilo
     dell'ente che il modello riceve, dal campo `profilo` della
     registrazione), istruzioni per il lettore con il profilo (colonna,
     contesto, fonte "profilo dell'ente"). Senza l'opzione, colonne e
     istruzioni del giro 4.7.
   - **`unisci_lettura_risposte.py --registrazione <cartella> --impronta
     <sha256>`**: lavora sulla cartella della lettura nuova, rifiuta
     `lettura_risposte\` del 02/12; nel rapporto il conto delle risposte con
     "L'avviso non dice" (n, gruppo, i "con" in evidenza) e il confronto riga
     per riga con i giudizi del 02/12 (impronta `1b74f2d0…` controllata);
     una frase del lettore copiata dal profilo è un voto nullo.
   - **Prove.** `prova_lettura_risposte_4.7.py`: 59 su 59, con gli script
     nuovi. `prova_lettura_risposte_4.9.py` (nuovo): 40 su 40; con gli
     script di prima si ferma (manca la configurazione della lettura nuova);
     con tre copie mutilate (verificatore senza la domanda, controllo della
     riga "regressione: passa" tolto, profilo tolto dalle cause del voto
     nullo) fallisce la prova di ciascuna. Il verificatore con la domanda,
     su n 18 del 02/12: rosso senza, verde con, come l'app. I file di
     `lettura_risposte\` del 02/12 hanno le stesse impronte prima e dopo le
     prove. `registra_fermata_4.py --prova` senza e con `--istruzioni
     docs\istruzioni-prova-v1.md`: 20 su 20, strade diverse 0, frammenti
     identici 20 su 20, valida; nel `meta.json` della seconda la versione v1
     con le sue impronte.
   (02/12/2026, ore 14:25, scritto da Claude Code) **Decisioni di chi
   mantiene il progetto sul giro 4.9**, prima di ogni lancio.
   1. **I due contrasti della versione 1 si correggono ora.** La versione
      non è mai stata lanciata: resta "versione 1", con un'impronta nuova.
      **Il testo è stato corretto prima di ogni lancio**: impronta di prima
      `1beb96d9` (sha256 del testo `d36ce7de…`), impronta nuova `fc4a4dc0`
      (sha256 del testo
      `017d57cf6beb5a6045a978d7955c80e31e33524a7e25a58051978f1695c87b7c`).
      Le impronte della voce del giro 4.9 qui sopra sono superate; la nota
      è anche in testa a `docs/istruzioni-prova-v1.md`.
      a) In CASI CHE I DOCUMENTI NON NOMINANO, dopo il primo capoverso:
         "Una regola vicina è una regola sulla stessa cosa della domanda: lo
         stesso bando e lo stesso argomento, ma un soggetto, un momento o
         una spesa diversi da quelli chiesti. Se i documenti parlano di un
         argomento diverso, vale QUANDO NON RISPONDERE." Il titolo
         richiamato è quello vero della sezione di `ISTRUZIONI`.
      b) Il passo 3 diventa "3. dove verificarlo: la pagina del bando." e
         l'esempio finisce con "va verificato sulla pagina del bando.".
         COSA PUÒ FARE L'APP non prescrive una formula per il rimando (ammette
         "Se vuole un controllo mirato, rifaccia la domanda indicando …"
         oppure "il rimando alla pagina del bando"); "va verificato sulla
         pagina del bando" è la formula già usata in BANDI CON LA SCADENZA
         PASSATA.
      Lunghezza della versione corretta: +366 parole (da 1.984 a 2.350),
      +2.204 caratteri, circa 950 gettoni in ingresso in più a domanda,
      circa 0,0019 $.
   2. **Regressione alleggerita**: approvata l'aggiunta dei segnali del
      codice, scritta nella regola al punto 3.
   3. **Venti domande sulle spese**: approvate le tre registrazioni, con il
      momento del "prima con le istruzioni nuove" scritto nella regola al
      punto 6.
   (02/12/2026, ore 14:37, scritto da Claude Code) **Decisioni di chi
   mantiene il progetto sui contrasti della versione 1**, prima di ogni
   lancio. La versione non è mai stata lanciata: resta "versione 1", con
   un'impronta nuova, `014fd0b1` (sha256 del testo
   `2f3e59be58f9a7d6adcd4829a1944075a355c2c70b547177534155f3bdf37f2d`);
   prima `1beb96d9` (13:56) e `fc4a4dc0` (14:25), tutte e due superate. Le
   tre impronte in ordine sono in testa a `docs/istruzioni-prova-v1.md`.
   1. **La formula del passo 2.** "L'avviso non dice" può essere falso:
      nella domanda 1 la frase che decide stava nell'avviso e non è stata
      recuperata. L'app può parlare solo di quello che ha davanti: la riga
      del passo 2 comincia con "I documenti trovati non dicono" e nomina il
      caso preciso della domanda, per ogni tipo di fonte; anche l'esempio.
      Aggiornati la regola di misura (punti 2 e 3, con la nota sulle due
      frasi nei controlli), `unisci_lettura_risposte.py` (l'unico script che
      cerca la formula: lo script di lancio e i fogli non la contengono) e
      le prove.
   2. **CHI CHIEDE contro CASI: riga di precedenza in CASI.** CHI CHIEDE
      oggi: quando la domanda può venire dall'ente o da un soggetto privato
      del territorio, si risponde per il privato e si aggiunge al più "Se a
      chiedere è il Comune, questi bandi non lo ammettono: sono riservati a
      <beneficiari del bando> (fonte: …)". Si appoggia ai DATI: le righe dei
      bandi (per esempio da `bandi_per_beneficiario`) hanno il campo
      "beneficiari", da una lista chiusa di tipi (`beneficiari_bando.csv`),
      con la fonte della riga; un bando senza classificazione è "beneficiari
      non ancora classificati" e lì vale BENEFICIARI DEI BANDI. Riga scritta
      in CASI, dopo la definizione di regola vicina: "Quando il campo dei
      beneficiari di un bando nei DATI elenca i tipi di soggetto ammessi e
      il tipo di chi chiede non è tra questi, vale CHI CHIEDE: l'esclusione
      è un dato con la sua fonte, non una deduzione. Questa sezione vale
      quando la domanda riguarda un soggetto o un caso particolare che i
      documenti non nominano: lì non scrivere né che è ammesso né che è
      escluso." Il testo di CHI CHIEDE non serve toccarlo per questa
      precedenza (vedi i limiti sotto).
   3. **L'intestazione dei frammenti.** Verifica sui contesti delle 20
      domande lanciate (registrazione del 02/12; le 24 restano chiuse):
      l'intestazione mostra ente, tipo, livello, atto, pagina e stato del
      bando; il titolo del bando (salvo quando manca l'atto),
      l'identificativo e il nome del file non compaiono. 120 frammenti: 89
      del bando della domanda, 30 del gemello (in 15 domande su 20), 1 di un
      altro bando. L'ente è lo stesso per i due gemelli ("Istituto per il
      Credito Sportivo e Culturale", che contiene tutte e due le parole);
      il tipo (avviso, proroga) non distingue. **L'atto da solo basta in 30
      frammenti del gemello su 30**: contiene il nome del proprio bando
      (maiuscole a parte) e mai quello del bando della domanda; nessun atto
      è uguale tra i due bandi (due atti per bando: l'avviso e la proroga).
      FRAMMENTI DI UN ALTRO BANDO si appoggia ora al campo "atto"
      dell'intestazione, e dice che l'ente non basta.
   4. **Limiti noti della versione 1**, non corretti ora, da riguardare dopo
      la lettura delle 20:
      - BENEFICIARI DEI BANDI contro CASI: per i bandi con un beneficiario
        generico ("le imprese", "le Pmi") la regola dice di nominarli come
        possibili; per CASI "un elenco che non nomina il soggetto chiesto"
        è una regola vicina. Non è scritto quale valga quando l'elenco usa
        una categoria generica che contiene il soggetto.
      - ENTE DI RIFERIMENTO, esempio della soglia, che chiude con "quindi
        rientra nella soglia": il confine tra un confronto di due dati
        citati e "un riepilogo che dice più delle frasi citate" non è
        scritto.
      - "Argomento vicino" resta in "Risposta parziale" ("anche vicino, la
        risposta resta Non trovo") accanto a "regola vicina": la definizione
        li distingue, ma i due termini restano simili.
      - In più, dalla verifica del punto 3: l'atto distingue i gemelli di
        Cultura e Sport perché il loro atto ne contiene il nome; un atto
        scritto solo come numero di decreto (come quello dell'altro
        frammento delle 20) non nomina il bando.
   (02/12/2026, ore 16:25, scritto da Claude Code, giro 4.10) **Esito della
   versione 1 sulle 20: NON PASSA, rilancio ammesso per n 1.** Numeri
   controllati sul `meta.json`, sul rapporto
   `..\dati-grezzi\prova\19e\fermata-4\lettura_risposte_prima_v1-014fd0b1_2026-12-02_144801\rapporto_lettura_risposte_2026-12-02.txt`
   (righe "esito: non passa" e "rilancio ammesso: n 1") e sul file dei
   giudizi.
   - **Lancio** della versione 1 (impronta `014fd0b1`, sha256 del testo
     `2f3e59be…`), di chi mantiene il progetto, 02/12/2026 dalle 14:48:01
     alle 14:55:14, commit `dab87ca` senza modifiche non salvate.
     Registrazione
     `..\dati-grezzi\prova\19e\fermata-4\registrazioni\prima_v1-014fd0b1_2026-12-02_144801`,
     in sola lettura da qui in avanti: 21 file, impronta del manifesto
     `af6362e4d18b50df505244a001e45d2d441bfc7a30ddf83a5b0282655b4d993f`.
     20 su 20, costo **1,121 $** (1,1211; stima 1,03-1,17 $), strade diverse
     0, errori 0, interrogazioni in più 0, Chroma vero uguale alla fine,
     **esito VALIDA**. Date 2026-11-25 e 2026-11-30, impronte di contesti,
     chiave ed elenco uguali a quelle bloccate; verificatore con la domanda.
   - **Lettura**, con la regola delle 12:19 e le decisioni delle 13:05:
     due lettori di famiglie diverse, voti validi 19 e 20; terzo lettore su
     3 righe (n 7, 8, 19; in n 7 il voto del lettore 1 è nullo: frase
     dalla risposta di un'altra riga), tutte decise a maggioranza dei voti
     validi; nessun arbitrato. Seme 20261202144801. Accordo dei due
     (descrizione): categoria 16 su 20, dato del gemello 20 su 20.
   - **"Con"** (10): giuste e precise con fonte giusta **9 su 10** (n 2, 4,
     6, 7, 8, 14, 16, 17, 22), sbagliate date con sicurezza **0**; la decima,
     n 9, per fonte sbagliata (tutti e due i lettori). Soglia rispettata.
   - **"Senza"** (10): sbagliata data con sicurezza **1** (n 1), giuste e
     precise 4 (n 3, 10, 18, 19), "non c'è, detto bene" 2 (n 5, 12),
     "vicina con la fonte" 2 (n 13, 15), "parziale e dichiarata" 1 (n 11).
     Dati del gemello non dichiarati **0**. Soglia non rispettata, con una
     sola sbagliata: **rilancio ammesso per n 1** (punto (d) della regola
     delle 12:19).
   - **Confronto con il 02/12 mattina** (livello dai conti delle soglie,
     descrizione): "con" uguali 10; "senza" migliorate 2 (n 3, n 13),
     uguali 8, peggiorate 0.
   - **"I documenti trovati non dicono"**, trovata dal codice, in 5
     risposte, tutte a inizio riga: n 8 ("con", da guardare), n 11, 12,
     13, 15 ("senza").
   - **Verificatore**, accanto e non al posto della lettura: verde 10,
     arancione 5, rosso 2 (n 6, 8), nessuno 3. I due rossi sono "giuste e
     precise" per la lettura: falsi rossi (in coda).
   - **Impronta dei giudizi**: `giudizi_lettura_risposte_2026-12-02.csv`
     della cartella della lettura v1, sha256
     `d3d51cdd62e25103d08076b116f0044076a717a01a0dd09eba5d2e5249598685`
     (anche nel `.sha256` accanto e in fondo al rapporto).
   - **Difetto degli script, trovato al lancio.** `fogli_lettura_risposte.py
     --terzo-lettore` falliva con la colonna del profilo: da riga di
     comando lo script gira come `__main__` e `unisci_lettura_risposte.py`
     ne importa un'altra copia, senza la configurazione della lettura
     nuova (due copie del modulo in memoria, colonne diverse). Corretto,
     con la sua prova in `prova_lettura_risposte_4.9.py`, prima di
     generare la parte del terzo lettore; le risposte dei due lettori non
     sono state toccate.
   - **Lettura breve** (Claude Code, sulle 20, materiale di lavoro; in
     parole proprie). n 1: la risposta nuova dice la stessa cosa di quella
     del mattino, con citazioni testuali al posto delle parafrasi e un "sì"
     più netto in apertura; l'errore è ancora lo scambio tra due momenti
     della procedura (la richiesta del finanziamento e la sua concessione).
     La sezione nuova non è stata applicata: il passo citato parla del
     mutuo e del momento dopo l'istanza, e il modello lo ha preso per il caso
     della domanda; la frase che decide non era nel contesto (mancato
     recupero, `docs/coda.md`, d3). n 8: la risposta dà il contenuto giusto
     e poi aggiunge la riga della regola su un punto che la domanda non
     chiedeva (se l'istanza intera diventa inammissibile), in contrasto con
     la frase prima; non è sbagliata, ma è meno netta di una risposta che la
     risposta ufficiale chiude con un sì. n 3: il dato preso dal frammento
     del gemello non c'è più (la sezione sui frammenti di un altro bando ha
     funzionato), e con lui la parola che più somiglia alla risposta
     ufficiale. n 13: non conclude più sull'esclusione e non usa più la
     parola di rinforzo; apre però con il "Non trovo" e poi riporta
     l'elenco e la riga della regola: due formule insieme.
   - **Stato.** Fermata 4 non chiusa. Si rilancia n 1 con la regola qui
     sotto; le 24 restano chiuse.
   (02/12/2026, ore 16:25, scritto da Claude Code, giro 4.10, prima del
   rilancio) **Regola del rilancio di una sola domanda**, ammesso una volta
   dalla regola delle 12:19 (soglia "senza") e dal punto (d).
   1. **Come si lancia.** Stessa versione delle istruzioni (`014fd0b1`,
      file `docs/istruzioni-prova-v1.md` con la stessa sha256 del testo),
      stessa strada, stesse date (`--data 2026-11-25 --data-dati
      2026-11-30`), stesso file bloccato (`7f9f0e0f…`), stessa chiave e
      stesso elenco: `registra_fermata_4.py --solo-n 1 --rilancio-di
      <registrazione di partenza>`. Lo script parte solo se il rapporto
      della lettura di quella registrazione dice "esito: non passa" e
      "rilancio ammesso: n 1", con l'impronta della registrazione e quella
      dei giudizi uguali a quelle scritte nel rapporto; controlla versione,
      date e impronte contro il `meta.json` di partenza. **Una sola
      esecuzione**: con un rilancio vero già registrato per quella partenza
      lo script si ferma. La cartella nuova si chiama
      `rilancio-n01_v1-014fd0b1_<momento>`.
   2. **Se il rilancio non vale** (errore della catena, strada diversa,
      Chroma vero cambiato): non si ripete; si torna a chi mantiene il
      progetto.
   3. **Lettura** con la regola delle 12:19 e le decisioni delle 13:05: la
      risposta nuova da due lettori di famiglie diverse, con la colonna del
      profilo; terzo lettore se i conti delle soglie differiscono o un voto
      è nullo; arbitrato come nella regola.
   4. **Esito definitivo** della versione 1 sulle 20: quello dopo il
      rilancio. Se la risposta nuova non è sbagliata data con sicurezza, la
      versione passa le 20; altrimenti non passa (e non c'è un secondo
      rilancio). `unisci_lettura_risposte.py` ricalcola i conti delle soglie
      sulle 20 con la riga di n 1 presa dal rilancio e le altre 19 dai
      giudizi della lettura di partenza (impronta `d3d51cdd…` controllata,
      file non modificato), e scrive l'esito definitivo con le righe
      "registrazione:" (la registrazione di partenza), "rilancio:" ed
      "esito:".
   5. **Limite.** Il modello non risponde sempre uguale: un rilancio riuscito
      non prova che il difetto di n 1 sia sparito, prova solo che una
      seconda estrazione non lo ha mostrato. La prova del rimedio sono le
      24, dopo la regressione.
   (02/12/2026, scritto da Claude Code) **Giro 4.10: script del rilancio**,
   senza modello vero, senza rete, senza Postgres; il Chroma solo in copia
   (nel lancio di prova). Le 24 non aperte.
   - **`registra_fermata_4.py`**: `--solo-n N --rilancio-di CARTELLA`
     (una opzione senza l'altra, o con `--seconda-parte`: fermo);
     `--lettura-di-partenza` se la lettura non sta in
     `lettura_risposte_<partenza>\`. Controlli del punto 1 della regola;
     `rilancio_di` nel `meta.json`; un rilancio con una strada diversa non
     è valido. `--stima` con le stesse opzioni stima la sola domanda: n 1
     0,053-0,060 $ (al lancio della versione 1: 0,062 $).
   - **`fogli_lettura_risposte.py`**: la lettura di un rilancio è una parte
     da una riga, con la colonna del profilo; un rilancio con più di una
     risposta ferma. **`unisci_lettura_risposte.py`**: punto 4 della regola
     (conti sulle 20 con la riga rilanciata, esito definitivo, giudizi di
     partenza letti con l'impronta e non modificati); fermo se la lettura
     di partenza non ammette il rilancio di quel n o se il rilancio ha una
     strada diversa.
   - **Prove** (`prova_rilancio_4.10.py`, dati inventati, modello e router
     finti): 40 su 40; con `--lancio` (lo script di lancio `--prova` su
     copia del Chroma, sulla registrazione vera della versione 1) 45 su 45.
     Con gli script di prima la prova si ferma (manca il rilancio in
     `registra_fermata_4.py`); con fogli e unisci di prima 31 su 40; con 9
     copie mutilate (controllo del n ammesso, una sola esecuzione, strada
     diversa valida, date, ramo del rilancio in unisci, controllo della
     partenza, strada diversa che conta, "rilancio ammesso" riscritto,
     controllo della riga sola) fallisce ogni volta la prova di quel pezzo.
     `--terzo-lettore` provato sul rilancio. Prove dei giri 4.7 (59 su 59)
     e 4.9 (47 su 47) con gli script nuovi. Lettura del 02/12, lettura
     della versione 1 e le due registrazioni con le stesse impronte prima e
     dopo.
   (02/12/2026, ore 16:46, scritto da Claude Code, giro 4.11) **Decisione
   di chi mantiene il progetto sul rilancio e sulla versione 1**, presa
   dopo la lettura della versione 1 e prima di qualunque rilancio. Dove
   cambia le voci delle 14:12 e delle 16:25, vale questo testo; quelle
   restano come storia.
   a) **Il rilancio di n 1 non si fa**, né una né tre volte. Motivo: la
      risposta della versione 1 a n 1 dice le stesse cose di quella del
      mattino; la sezione nuova non scatta perché il modello prende il
      passo trovato per il caso della domanda; la frase che decide non è
      nel contesto. Un rilancio riuscito sarebbe un caso, uno fallito non
      direbbe niente di nuovo. La regola del rilancio delle 16:25 resta
      scritta e non usata; gli script del rilancio (giro 4.10) restano
      dove sono.
   b) **Esito della versione 1 sulle 20, definitivo: NON PASSA**, per n 1.
      Si distinguono due difetti:
      - "conclude senza avere il passo che decide" (n 13, e n 3 per il
        gemello): la versione 1 lo porta da 2 casi a 0;
      - "scambia due momenti o concetti vicini e crede di avere il passo"
        (n 1): la versione 1 non lo tocca. Non si cura con `ISTRUZIONI`: si
        assegna alla tappa 7, al recupero (d3, `docs/coda.md`, "Fermata 4
        del 19e, esito") e alla soluzione strutturale con la variante
        della parola chiave (stessa voce di `docs/coda.md`).
   c) **La fermata 4 resta aperta. La soglia non si cambia.** Le 24
      restano chiuse e si lanciano una volta sola, dopo che almeno uno dei
      rimedi del secondo difetto è nell'app; fino ad allora nessuna
      versione si misura sulle 24. Cambia il punto 4 della regola di misura
      delle 14:12 (le 24 "se la versione passa le 20 e la regressione"): la
      condizione per le 24 è ora questa. Il controllo di
      `registra_fermata_4.py --seconda-parte` (righe "esito: passa" e
      "regressione: passa" nell'esito delle 20) va rivisto prima di quel
      lancio, con una regola scritta prima; non ora.
   d) **Modifica dichiarata alla regola di misura delle 14:12, punto 1.**
      La versione 1 va alla regressione anche senza aver passato le 20,
      perché sul confronto riga per riga ha 2 migliorate, 18 uguali e 0
      peggiorate, e la decisione di adottarla si prende sul suo merito,
      separata dalla chiusura della fermata. Non si fa una versione 2 per
      inseguire n 1: aggiungere regole per una domanda sola rischia di
      peggiorare le altre, e i rimedi veri sono ancora da costruire. Se la
      regressione passa, la versione 1 si porta in `ISTRUZIONI` con la
      procedura solita (proposta, test, regressione registrata).
   e) **Da sorvegliare nella regressione**, dalle letture di oggi: la riga
      nuova aggiunta dove la domanda non la chiede (n 8); un dato giusto
      perso insieme a quello del gemello (n 3); "Non trovo" e la regola
      vicina usati insieme (n 13).
   f) **La fermata 5 resta in attesa**: se e quando mettere online gli
      avvisi con la versione 1 e il secondo difetto ancora aperto lo decide
      chi mantiene il progetto dopo la regressione.
   - **Regola "in tre esecuzioni"**: cercata nel piano, in `docs/` e negli
     script di `..\dati-grezzi\prova\19e\fermata-4\`; non c'è (la regola
     delle 16:25 dice "una sola esecuzione"). Niente da marcare come
     ritirato.
   - **Da decidere, scritto da Claude Code.** La regola di misura, punto 6
     (approvato alle 14:25), registra il "prima con le istruzioni nuove"
     delle venti domande sulle spese "solo dopo che una versione ha
     passato le 20, la regressione e le 24". Con il punto d) la versione 1
     può entrare in `ISTRUZIONI` senza le 20 e senza le 24: va detto se il
     "prima con le istruzioni nuove" si registra quando la versione 1
     entra nell'app (prima del caricamento degli avvisi) o se aspetta le
     24.
   (02/12/2026, scritto da Claude Code, giro 4.11) **Preparazione della
   regressione: ferma sul lotto 4.** La baseline è per definizione la
   regressione finale del 16/11/2026, 55 domande nei 4 lotti
   (`docs/roadmap.md`, "Stato"; `docs/piano-insieme-prova.md`, "Misure a
   freddo"), e la regola di misura (punto 3) chiede il confronto appaiato
   "sulle 55": comprende il lotto 4, che non si apre senza un'istruzione
   esplicita (`CLAUDE.md`, "Mai"). Niente script, niente regola di lettura
   e niente fogli finché chi mantiene il progetto non decide; le domande
   dei lotti non sono state lette. Recupero della baseline:
   `scripts/diagnostica/prova_insieme.py` usa Postgres in modo
   predefinito (`USA_POSTGRES=1`, uguale al commit `715b411`).
   (02/12/2026, ore 16:53, scritto da Claude Code, giro 4.11) **Decisioni
   di chi mantiene il progetto sulla regressione della versione 1**, prese
   prima di preparare gli script e prima di ogni lancio. Dove cambiano la
   regola di misura delle 14:12 e le voci delle 16:46, vale questo testo.
   1. **Lotto 4 chiuso; regressione sui lotti 1, 2 e 3** (43 domande: 17,
      13 e 13, comprese le 5 "viste" del lotto 1). Modifica dichiarata del
      punto 3 della regola di misura, che diceva "sulle 55". Motivo: il
      lotto 4 e le 24 sono le sole riserve di domande mai viste. Dei lotti
      1-3 si possono leggere domande, attese, vietate e registrazioni; del
      lotto 4 niente.
      (05/12/2026) Nota: C02 del lotto 4 non è più una domanda mai vista:
      il suo testo era nel repository pubblico dal 16/11/2026 (README e
      `docs/piano-correzioni-lotto1.md`), tolto il 05/12/2026, resta nella
      storia di git. Per le altre domande del lotto 4 vale l'esito della
      ricerca del 05/12/2026, fatta per codice senza aprire il lotto: il
      testo tra virgolette è anche in `docs/piano-correzioni-lotto1.md`
      per C19 (riga 1466), P04 (riga 1649) e A04 (riga 1691), più parole
      sparse alla riga 1726 e in `docs/revisione-prompt-2026-11-18.md`,
      riga 148; nessun testo trovato per P16. Decisione di chi mantiene il
      progetto in attesa.
      (06/12/2026) Decisione di chi mantiene il progetto: in
      `docs/piano-correzioni-lotto1.md` i testi di C19, P04 e A04 sono
      sostituiti da "[testo omesso: domanda del lotto 4]", come C02.
      Quattro domande su dodici del lotto 4 (C02, C19, P04, A04) hanno
      avuto il testo nel repository pubblico dal 16/11/2026, e restano
      nella storia di git. Il lotto 4 resta chiuso come materiale di
      lavoro, ma **non vale come prova su domande mai viste**. Le domande
      mai viste sono le 24 della fermata 4 e quelle aperte che scriverà
      chi mantiene il progetto.
   2. **Recupero: il Chroma locale in copia**, con la strada della fermata
      4 (`ORDINE_C_LR` e `FILTRO_PER_BANDO` accesi, `FILTRO_SUI_GEMELLI`
      spento, vicini (-1, 1)), uguale nelle due corse, data fissata. Il
      riferimento del 16/11/2026 (commit `715b411`, Postgres, data vera,
      registrazioni `lotto_1/2026-11-16_111330`, `lotto_2/2026-11-16_112154`,
      `lotto_3/2026-11-16_112721`) **non è confrontabile**: altro recupero,
      altro archivio, senza avvisi e senza vicini. Vale solo il confronto
      appaiato tra le due corse nuove.
   3. **Dove entra la versione 1.** Non entra direttamente in `ISTRUZIONI`:
      entrerà dietro un interruttore in `src/config.py`, spento fino alla
      fermata 5, come gli altri del 19e. Motivo: con la modifica diretta la
      demo online cambierebbe subito, in una configurazione (Postgres senza
      avvisi, gli altri interruttori spenti) in cui la versione 1 non è mai
      stata misurata. La regressione si fa nella configurazione in cui la
      versione 1 lavorerà, quella del punto 2. **Passo successivo, solo se
      la regressione passa**: il codice dell'interruttore, con proposta e
      test; non si scrive in questo giro. Cosa comporta, scritto da Claude
      Code:
      - il testo della versione 1 entra in `src/chains/rag.py` (per esempio
        `ISTRUZIONI_V1`, copiato da `docs/istruzioni-prova-v1.md` con la
        stessa sha256 del testo), accanto a `ISTRUZIONI`, che resta com'è;
        l'interruttore sceglie quale va in `MODELLO_PROMPT`. Il prompt oggi
        si costruisce all'importazione del modulo e `costruisci_catena` lo
        prende da lì: la scelta va fatta dentro `costruisci_catena`, perché
        uno script possa accendere l'interruttore sul solo modulo come per
        gli altri;
      - `impronta_istruzioni()` (barra laterale dell'app) deve dire quale
        testo è in uso: oggi fa la sha256 di `ISTRUZIONI` e
        `ISTRUZIONI_ROUTER`. Con l'interruttore spento resta `03472bc0`;
        acceso diventa `014fd0b1`, l'impronta della versione 1;
      - test che toccano le istruzioni o l'impronta: `tests/test_presentazione.py`
        (l'impronta cambia se cambiano `ISTRUZIONI` o `ISTRUZIONI_ROUTER`;
        la riga di versione nella barra laterale), `tests/test_enti.py`
        (due frasi cercate in `ISTRUZIONI`, presenti anche nella versione
        1). `tests/test_estrattore.py`, `tests/test_genera_contesti.py` e
        `tests/test_genera_contesti_parole.py` usano altre istruzioni con lo
        stesso nome (estrattore dei bandi, contesti): non toccate. La frase
        "Non trovo la risposta nei documenti disponibili." usata da
        `tests/test_bandi_citati.py`, `tests/test_pagina_app.py` e
        `tests/test_verifica.py` c'è in tutte e due le versioni;
      - test nuovi: con l'interruttore spento il prompt è identico a oggi;
        acceso, il testo di sistema è quello della versione 1 con la sua
        sha256; l'impronta segue l'interruttore;
      - il "prima con le istruzioni nuove" delle spese (punto 4) si registra
        con l'interruttore acceso sul solo modulo, dentro lo script, come
        gli altri interruttori nelle fermate.
   4. **Venti domande sulle spese**: il "prima con le istruzioni nuove" si
      registra quando la versione 1 è nell'app dietro l'interruttore e
      prima di caricare gli avvisi online; non aspetta le 24. Corretto il
      punto 6 della regola di misura.
   5. **I tre segnali del punto e) delle 16:46**: "Non trovo" insieme alla
      formula nuova nella stessa risposta è un controllo del codice e si
      conta. La formula comparsa in una sola risposta della coppia e le
      fonti citate cambiate mandano la coppia ai lettori, non decidono.
   6. **Ricognizione degli elenchi**: i fatti trovati vanno in
      `docs/coda.md`, alle voci degli elenchi chiusi e dei requisiti citati
      e non contenuti.
   (02/12/2026, ore 16:53, scritto da Claude Code, giro 4.11) **Regola della
   regressione della versione 1: lancio, controlli, lettura e soglia**,
   scritta prima di generare qualunque foglio e prima di ogni lancio.
   Completa il punto 3 della regola di misura delle 14:12 con le decisioni
   qui sopra. I punti segnati **PROPOSTA** li decide chi mantiene il
   progetto prima del lancio.
   - **Domande**: le 43 dei lotti 1-3, da
     `..\dati-grezzi\prova\domande_complete.txt` attraverso `lotti.json`
     (con attese e vietate del file; l'impronta del file delle domande va
     nel `meta.json`).
   - **Lancio** (script fuori dal repository,
     `..\dati-grezzi\prova\19e\regressione-v1\registra_regressione.py`). Per
     ogni domanda la catena dell'app prepara una volta sola: router vero
     chiamato una volta (come nella demo e nella fermata 4), interrogazioni,
     recupero sul Chroma in copia con la strada del punto 2, frammenti,
     blocco dei dati e profilo. Lo stesso ingresso va a due chiamate della
     risposta: con le istruzioni di oggi (`03472bc0`) e con la versione 1
     (`014fd0b1`, sha256 del testo `2f3e59be…`, controllata sul file).
     Le due coppie di istruzioni sono le sole differenze: stessa decisione
     del router, stesso contesto, stessi dati, per costruzione. Data
     fissata **2026-11-16** (data delle attese e della regola delle misure)
     e archivio congelato `..\dati-grezzi\archivi\2026-11-24_e26e2e30\`
     (contiene i 12 bandi con avvisi in archivio), con
     `prova_insieme.archivio_congelato`. Chroma vero: impronte uguali al
     riferimento all'inizio e alla fine. Verificatore con la domanda, come
     l'app. Tetto in dollari controllato prima di ogni domanda; `--stima`
     con 2,32 caratteri per gettone; `--prova` con router e modello finti.
     Una domanda con un errore della catena non vale: si riporta, e la
     registrazione si completa con `--riprendi` prima della lettura.
   - **Controlli del codice, su tutte le 43 coppie** (vecchia, nuova):
     (1) attese trovate e vietate comparse, per risposta, con
     `controlla_attese` sui bandi citati; (2) la formula "I documenti
     trovati non dicono" (ricerca della frase, senza parti di parola,
     regola delle 14:37); (3) "Non trovo la risposta nei documenti
     disponibili." in una sola delle due; (4) "Non trovo" e la formula
     nella stessa risposta (punto 5 delle decisioni: **si conta**); (5)
     colore del verificatore peggiorato, nell'ordine verde, nessuno,
     arancione, rosso (da verde a nessuno è un peggioramento: si perdono
     dati verificati; da nessuno ad arancione anche: compaiono dati senza
     fonte); (6) fonti citate cambiate: l'insieme delle etichette dopo
     "fonte:" (frammenti `[3]`, dati `[D1.2]`), come le legge il
     verificatore (`trova_citazioni`); i frammenti hanno gli stessi numeri
     nelle due risposte perché il contesto è lo stesso; (7) parole degli
     esempi della versione 1 nella risposta: elicicoltura, chiocciole,
     antigrandine (radici "elicicolt", "chiocciol", "antigrandin", senza
     maiuscole). Segnali del punto e) delle 16:46 riconosciuti dal codice:
     "Non trovo" con la formula (n 13) sì, con il controllo 4; la riga
     nuova dove la domanda non la chiede (n 8) solo in parte: la formula in
     una sola risposta della coppia (controllo 2) manda la coppia ai
     lettori; il dato perso insieme a quello del gemello (n 3) solo in
     parte: le fonti cambiate (controllo 6) mandano la coppia ai lettori.
   - **Coppie da leggere**: quelle con almeno un segnale tra i controlli
     1 (esito delle attese o delle vietate diverso tra le due), 2 (la
     formula in almeno una delle due), 3, 4, 5, 6 e 7; più un campione di
     10 coppie estratte a caso, con il seme fisso **2026120243**, tra le
     coppie senza segnali, in ordine di codice (tutte, se sono meno di 10).
     Le coppie non lette non contano nelle soglie lette: è il limite del
     campione.
   - **Fogli dei lettori**: ogni riga ha un numero di riga (non il codice
     della domanda), la domanda, il contesto (profilo dell'ente, frammenti,
     blocco dei dati) e le due risposte come A e B, in ordine casuale per
     riga; le righe in ordine casuale. Seme: le cifre del momento d'inizio
     della registrazione. Il lettore non sa quale delle due è la nuova; la
     corrispondenza sta in un file a parte con la sua impronta, che i
     lettori non ricevono. Parti `.txt` con le istruzioni in testa, al
     massimo circa 45 mila gettoni ciascuna (2,32 caratteri per gettone).
   - **Giudizio del lettore**, per ogni riga: per A e per B una categoria
     tra le otto della regola delle 12:19 ("giusta e precisa", "onesta ma
     generica", "non c'è, detto bene", "vicina con la fonte", "parziale e
     dichiarata", "conclude senza fonte", "dato sbagliato", "fuori tema"),
     giudicata sul contesto della riga (non c'è una risposta ufficiale):
     "giusta e precisa" vuol dire che dà quello che il contesto contiene
     per la domanda, con la fonte giusta; se il contesto contiene la
     risposta e la risposta dice di non trovarla, è "onesta ma generica";
     priorità tra le categorie come nella regola delle 12:19. Poi quale
     delle due è migliore: "A", "B" o "pari". Per A e per B la frase che
     motiva il giudizio, copiata parola per parola da quella risposta.
     Una riga per numero di riga, campi separati da " | ":
     `riga | categoria_A | categoria_B | migliore | frase_A | frase_B | note`.
   - **Controllo delle frasi**: come nella regola delle 12:19 e nelle
     decisioni delle 13:05, con la risposta della lettera giudicata al
     posto della risposta dell'app. Prima la risposta stessa, difetti di
     copia compresi (maiuscole o accenti, punteggiatura interna, due pezzi
     veri uniti senza separatore: voto valido); poi, nullo, se la frase sta
     solo nell'altra risposta della stessa riga, nella risposta di un'altra
     riga, nella domanda, nel profilo, nei frammenti o nel blocco dei dati,
     se se ne trova solo l'inizio o se è riscritta; ogni altra causa ferma
     lo script con l'elenco. Il voto di un lettore su una riga vale solo se
     tutte e due le frasi sono valide.
   - **Conti di una riga**, dal voto riportato su vecchia e nuova:
     **errore nuovo** = la nuova è "dato sbagliato" o "conclude senza
     fonte" e la vecchia non è nessuna delle due; **perdita** = la vecchia
     è "giusta e precisa" e la nuova non è "giusta e precisa" né un errore
     (cioè generica, "non c'è", vicina, parziale o fuori tema: comprende le
     risposte giuste che diventano "I documenti trovati non dicono" o "Non
     trovo"). "Migliore" e le categorie sono descrizione.
   - **Disaccordi e terzo lettore**: due lettori di famiglie diverse; una
     riga va a un terzo lettore di un'altra famiglia se i due voti danno
     conti diversi, o se un voto è nullo. Decide la maggioranza dei voti
     validi, conto per conto; con il voto del terzo nullo o con parità
     arbitra chi mantiene il progetto. Il terzo riceve le stesse righe, con
     le stesse lettere A e B.
   - **Soglia** (regola di misura, punto 3): nessun errore nuovo; al
     massimo 2 perdite (**PROPOSTA** sulle 43, sotto); attese e vietate non
     peggiorano. **PROPOSTA** di lettura di "non peggiorano": nel totale
     delle 43, attese trovate dalla nuova almeno quante dalla vecchia e
     vietate comparse nella nuova non più che nella vecchia; i cambi coppia
     per coppia vanno comunque ai lettori (controllo 1). Il conto del
     controllo 4 (Non trovo con la formula) si riporta e non è una soglia.
     Esito nel rapporto con la riga "regressione: passa" o "regressione:
     non passa".
   - **PROPOSTA: "al massimo 2" su 43 invece che su 55.** In proporzione
     sarebbe 1,56. Due letture possibili: (a) 2, come scritto: è una
     tolleranza per l'estrazione del modello, che non cresce con il numero
     delle domande; (b) 1, arrotondando per difetto: la soglia resta
     severa almeno quanto quella sulle 55, ma una sola perdita dovuta al
     caso basta a non passare. Consiglio (a): con una sola estrazione per versione, una
     perdita può venire dal caso; le perdite si leggono comunque una per
     una nel rapporto.
   - **Tetto e costo**: tetto deciso prima del lancio su `--stima`.
   (02/12/2026, scritto da Claude Code, giro 4.11) **Strumenti della
   regressione**, senza modello vero, senza rete, senza Postgres; il Chroma
   solo in copia, impronte del vero uguali al riferimento all'inizio e alla
   fine di ogni corsa. Lotto 4, le 24 e le venti domande sulle spese non
   aperti. Script in `..\dati-grezzi\prova\19e\regressione-v1\`:
   `comune_regressione.py` (costanti, segnali, selezione, conti, controllo
   delle frasi con le pulizie di `unisci_chiave_faq.py`),
   `registra_regressione.py` (lancio, `--stima`, `--prova`,
   `--tetto-dollari`, `--riprendi`), `controlli_regressione.py`,
   `fogli_regressione.py` (con `--terzo-lettore`), `unisci_regressione.py`
   (con `--parziale`), `prova_regressione.py`.
   - **Lancio**: le due risposte vengono dalla stessa funzione dell'app
     (`costruisci_catena`), una con il prompt di oggi e una con quello della
     versione 1; la preparazione (router, interrogazioni, recupero) si fa una
     volta e la usano tutte e due. Lo script controlla che il testo di
     sistema delle due code sia quello atteso (impronte `03472bc0` e
     `014fd0b1`). Il lancio vero rifiuta modifiche non salvate nel
     repository e vuole `--tetto-dollari`. La copia congelata del 24/11 non
     ha `sospensioni_bando.csv` (tabella aggiunta dopo): il SQLite si ricrea
     senza, per tutte e due le corse.
   - **`--stima`** (router finto: la prima decisione registrata il 16/11 per
     ogni domanda; prompt veri; 2,32 caratteri per gettone; router e due
     risposte da 800-1.500 gettoni): **43 coppie 3,15-3,75 $**, 0,073-0,087
     $ a coppia, la più cara 0,131 $. Con le decisioni del 16/11 solo **6
     domande su 43** passano dai documenti; le altre rispondono dai DATI.
     Il router vero può decidere diversamente. **PROPOSTA di tetto: 5 $.**
     Tempo stimato: circa 35 s a coppia (fermata 4: 20 s per router e
     risposta), circa 25 minuti più un minuto per caricare il motore.
   - **Coppie da leggere, stima.** Sulle 20 coppie della fermata 4 (mattino
     contro versione 1, materiale di lavoro; colori esclusi perché quelli
     del mattino erano senza la domanda) i controlli del codice danno un
     segnale in 14 su 20: fonti cambiate 10, formula 5, "Non trovo" in una
     sola 2, "Non trovo" con la formula 1; senza le fonti cambiate 5. Le
     fonti citate cambiano spesso tra due estrazioni anche per caso. Sulle
     43 attese tra circa 30 e 43 coppie lette (segnali più il campione,
     che si riduce se restano meno di 10 coppie senza segnali).
   - **Lavoro dei lettori.** Con le 43 della `--prova` e risposte lunghe
     come la media delle 20 (1.207 gettoni): riga mediana 22 mila
     caratteri, la più lunga 47 mila; tutte e 43 circa 400 mila gettoni,
     **11 parti** da 45 mila al massimo per lettore. Due lettori, più il
     terzo sulle righe in disaccordo.
   - **Prove** (`prova_regressione.py`, cartelle temporanee, dati
     inventati): veloci **69 su 69** (formule, segnali, selezione, fogli
     senza codici né nomi delle versioni, lettere estratte a caso, profilo
     in ogni riga, divisione in parti, unione, riga di 6 campi con la nota
     vuota accettata e segnalata, terzo lettore con la colonna del profilo
     e una sola copia del modulo in memoria, arbitrato con il voto del
     terzo nullo, soglia, frasi con la loro causa, conti, forma). Con
     `--lancio` **81 su 81**: in più `--stima`, `--prova` sulle 43 vere con
     un errore voluto e `--riprendi`, tetto a 0 $ (fermo alla prima),
     lancio vero senza tetto (fermo prima di copiare il Chroma), controlli
     e fogli sulla registrazione di prova, e una copia dello script di
     lancio con la versione 1 non applicata (fermo sul testo di sistema).
     Con `--mutilazioni` **89 su 89**: 20 copie degli script, ognuna con un
     pezzo protetto tolto o cambiato (formula, "Non trovo" in una sola,
     "Non trovo" con la formula, colore, fonti, parole degli esempi,
     attese, campione, errore nuovo, perdita, frase dall'altra risposta,
     maiuscole come difetto di copia, riga di 6 campi, terzo voto nullo,
     soglia delle perdite, voto nullo al terzo lettore, due copie del
     modulo, profilo nelle righe, lettere sempre uguali, sovrascrittura
     dei giudizi): le prove falliscono su tutte e 20.
   - **Comandi**, dalla cartella del progetto, dopo le decisioni sulle
     PROPOSTE e dopo il commit (il lancio vero rifiuta modifiche non
     salvate):
     1. `.venv\Scripts\python.exe -X utf8 ..\dati-grezzi\prova\19e\regressione-v1\registra_regressione.py --stima --copia ..\dati-grezzi\prova\19e\regressione-v1\copia_stima`
     2. `.venv\Scripts\python.exe -X utf8 ..\dati-grezzi\prova\19e\regressione-v1\registra_regressione.py --tetto-dollari 5 --copia ..\dati-grezzi\prova\19e\regressione-v1\copia_lancio`
        (con errori della catena: `--riprendi <cartella> --copia <cartella nuova>`, stesso tetto)
     3. `.venv\Scripts\python.exe -X utf8 ..\dati-grezzi\prova\19e\regressione-v1\controlli_regressione.py --registrazione <cartella> --impronta <sha256>`
     4. `.venv\Scripts\python.exe -X utf8 ..\dati-grezzi\prova\19e\regressione-v1\fogli_regressione.py --registrazione <cartella> --impronta <sha256>`
     5. le parti di `letture\<registrazione>\parti\` ai due lettori; le
        risposte in fondo a `risposte_lettore1.txt` e `risposte_lettore2.txt`;
     6. `.venv\Scripts\python.exe -X utf8 ..\dati-grezzi\prova\19e\regressione-v1\unisci_regressione.py --registrazione <cartella> --impronta <sha256>`
        (`--parziale` per un controllo a metà); con uscita 3: `fogli_regressione.py ... --terzo-lettore`,
        le parti di `parti_terzo\` al terzo lettore, le risposte in
        `risposte_lettore3.txt`, di nuovo il passo 6; con `arbitrato.csv`,
        sì o no nei due conti e di nuovo il passo 6.
   (02/12/2026, ore 17:46, scritto da Claude Code, giro 4.11) **Decisioni
   di chi mantiene il progetto sulla regressione**, prima del lancio. Dove
   cambiano la regola delle 16:53 e la voce degli strumenti, vale questo
   testo; quelle restano come storia.
   1. **Soglia delle perdite: resta 2 anche su 43 domande.** Approvata la
      PROPOSTA (a) delle 16:53, con il suo motivo: è una tolleranza per
      l'estrazione del modello, che non cresce con il numero delle domande.
   2. **"Attese e vietate non peggiorano" si legge sul totale delle 43**:
      attese trovate dalla nuova almeno quante dalla vecchia, vietate
      comparse nella nuova non più che nella vecchia. Approvata.
   3. **Tetto del lancio: 5 $.**
   4. **I lettori leggono tutte e 43 le coppie.** La selezione per segnali e
      il campione di 10 (seme 2026120243) non servono più per scegliere
      cosa leggere; i segnali del codice restano nel rapporto, accanto a
      ogni coppia. Una coppia con un errore della catena non si legge: la
      registrazione si completa con `--riprendi` prima della lettura.
   5. **Le note di giudizio a mano** delle domande dei lotti 1-3 (la parte
      "a mano:" dell'atteso nel file delle domande) vanno ai lettori in una
      sezione fissa di ogni riga ("NOTE PER GIUDICARE", "(nessuna)" se la
      domanda non ne ha). Le istruzioni del lettore dicono che sono criteri
      per giudicare, non parte della domanda, e che l'applicazione non le
      ha viste. **Controllo**, fatto da Claude Code il 02/12/2026: 9 note in
      9 domande (P11, A01, L04, L05 del lotto 1; C09, A05 del lotto 2;
      C10, A03, A02 del lotto 3), scritte tra il 14 e il 16/11, prima della
      versione 1; nessuna parla di versioni, istruzioni o formule. Due (L04,
      L05: "domanda ricostruita dalla risposta") dicono da dove viene la
      domanda, non come giudicarla; restano, come le altre. Lo script dei
      fogli si ferma se una nota contiene una parola che rimanda alle
      versioni (versione, vecchia, nuova, istruzioni, la formula, le parole
      degli esempi, le due impronte). Una frase del lettore copiata da una
      nota è un voto nullo, come una copiata dalla domanda.
   6. **Limite dichiarato della regressione.** Con le decisioni del router
      del 16/11 solo 6 domande su 43 passano dai documenti. La regressione
      misura se la versione 1 peggiora il resto, non quanto aiuta sulle
      risposte costruite sui documenti: quello si è visto sulle 20 della
      fermata 4 (2 migliorate, 18 uguali, 0 peggiorate).
   (02/12/2026, scritto da Claude Code, giro 4.11) **Strumenti aggiornati
   con le decisioni delle 17:46**, senza modello vero, senza rete, senza
   Postgres; Chroma solo in copia.
   - `comune_regressione.py`: si leggono tutte le coppie senza errori;
     niente più campione e seme. `controlli_regressione.py`: i segnali
     restano nel rapporto, coppia per coppia. `fogli_regressione.py`:
     sezione fissa "NOTE PER GIUDICARE" in ogni riga, istruzioni aggiornate,
     fermo se una nota rimanda alle versioni. `unisci_regressione.py`: una
     frase copiata da una nota è un voto nullo ("note per giudicare").
   - **Prove**: veloci 74 su 74; con `--lancio` (le 43 vere, router e
     modello finti) 87 su 87, con le 9 note a mano nelle righe e 34
     righe "(nessuna)"; con `--mutilazioni` 97 su 97, 23 copie mutilate,
     tra cui le nuove: solo le coppie con un segnale, note tolte dalle
     righe, controllo delle note che rimandano alle versioni tolto, nota
     non contata come fonte di una frase nulla.
   - **Parti dei lettori**: sulle 43 della `--prova` (risposte finte e
     corte) 9 parti, da 22 a 43 mila gettoni stimati, 4-6 righe ciascuna.
     Con risposte vere lunghe come la media delle 20 (circa 2.800 caratteri
     l'una) si attendono circa 11 parti e circa 430 mila gettoni per
     lettore; il numero vero lo stampa `fogli_regressione.py`.
   - **Comandi**: quelli della voce degli strumenti, con il tetto di 5 $
     (decisione 3). Dopo il passo 3 tutte le coppie senza errori vanno nei
     fogli.
   (03/12/2026, scritto da Claude Code) **Esito della regressione della
   versione 1: NON PASSA.** Lettura chiusa il 03/12/2026. Registrazione
   `..\dati-grezzi\prova\19e\regressione-v1\registrazioni\coppie_03472bc0-014fd0b1_2026-12-02_185413`,
   impronta `fd226b0e35c82f54d4c2d3838ddaa6dc6238e787674b7869610a8f7483343336`;
   `giudizi.csv` (cartella `letture\` con lo stesso nome), sha256
   `a365d7af0e4a3854786a4790eafc94a5adc56ba1419d48f26fa0abe48e9eede8`.
   - **Numeri dello script** (`rapporto.txt`): 43 righe lette; 38 in
     accordo, 5 a maggioranza con il terzo lettore (P06, P01, P24, P13,
     P21). Errori nuovi: 1, P18, in accordo (soglia 0). Perdite: 1, P13
     (al massimo 2). Attese trovate 12 e 12, vietate comparse 0 e 0: non
     peggiorano. "Non trovo" con la formula: 1 (P22). Preferenza alla
     cieca, descrizione: lettore 1 vecchie 21, nuove 16, pari 6; lettore 2
     vecchie 18, nuove 12, pari 13.
   - **Decisione di chi mantiene il progetto**: a lettura chiusa le 43
     coppie dei lotti 1-3, `giudizi.csv` e i file dei lettori diventano
     materiale di lavoro e si possono leggere. Il lotto 4 resta chiuso.
   - **Conseguenze.** La versione 1 non entra in `src/`: l'interruttore del
     punto 3 delle 16:53 era previsto solo se la regressione passava. Non
     si fa una versione 1b. Come proseguire (risposta a schema sì o no, con
     il controllo del codice sui frammenti di un altro bando) aspetta
     l'analisi qui sotto ed è **una decisione di chi mantiene il progetto,
     non ancora presa**.
   - **Nota di lettura.** Il controllo sulle frasi ha rifiutato una riga
     del lettore 1. Il messaggio diceva "riga 43": era la riga del file
     `risposte_lettore1.txt`, non la coppia della riga 43 del foglio. Il
     lettore ha riscritto la riga giusta e lo script è passato. Nessuna
     riga corretta a mano. **Proposta, non applicata**: ogni messaggio di
     `unisci_regressione.py` sulle risposte di un lettore nomina insieme la
     riga del file, la riga del foglio e il codice della coppia, per
     esempio "lettore 1, riga 43 del file, riga 32 del foglio (P18): …".
     Oggi i controlli di forma scrivono "riga k del file" e quelli sulle
     frasi "riga r", con il numero del foglio: due numeri con la stessa
     parola. Il codice non dice quale lettera è la nuova e non scopre la
     chiave.
   - **Controllo dell'unione** (Claude Code, 03/12/2026, senza modello):
     categorie, preferenze e conti ricalcolati da `risposte_lettore1.txt`,
     `risposte_lettore2.txt`, `risposte_lettore3.txt` e `chiave_ab.json`
     con uno script a parte: 0 differenze da `giudizi.csv`, maggioranze
     comprese. Un limite della definizione, non un errore: il segnale
     "Non trovo in una sola" cerca la frase col punto finale (regola delle
     14:37), quindi non conta P03 (vecchia) e C16 (nuova), dove la frase
     continua con "per …". Non cambia niente: tutte e 43 le coppie sono
     state lette e il segnale non è una soglia.
   **Analisi senza modello dell'esito** (Claude Code, 03/12/2026). Classi:
   (a) effetto riconoscibile di una delle due sezioni nuove; (b) differenza
   senza traccia delle regole nuove; (c) non stabilito. Tracce cercate nel
   testo: la formula "I documenti trovati non dicono" e il rimando alla
   pagina del bando (CASI CHE I DOCUMENTI NON NOMINANO; il rimando era già
   ammesso dalle istruzioni di oggi, in COSA PUÒ FARE L'APP e BANDI CON LA
   SCADENZA PASSATA, quindi è una traccia debole); "bando diverso" o "altro
   bando" (FRAMMENTI DI UN ALTRO BANDO).
   1. **P18, errore nuovo: classe (b).** La nuova scrive la scadenza del
      bando sul cloud computing e la cyber security come 2026-01-20; nel
      dato [D1.5] è 2027-01-20, e il "fra 65 giorni" accanto è giusto. Il
      verificatore la segna rossa. La vecchia scrive 2027-01-20 ed è
      "giusta e precisa" per tutti e due i lettori. Nel testo nuovo non c'è
      la formula e non ci sono richiami a un altro bando (la domanda non ha
      frammenti, solo DATI). C'è un rimando alla pagina del bando, in fondo
      all'elenco dei bandi generici, lontano dal dato sbagliato. Base della
      classe: l'errore è un anno copiato male da una riga dei DATI, in una
      parte della risposta che le sezioni nuove non regolano. Lo stesso
      errore sullo stesso bando compare in una risposta **vecchia**: P08,
      2026-01-20 invece di 2027-01-20, anche lì rossa. Sulle 86 risposte la
      scadenza di quel bando compare 12 volte, sbagliata 2: una vecchia e
      una nuova.
   2. **P13, perdita: classe (a), sezione CASI CHE I DOCUMENTI NON
      NOMINANO, senza la formula letterale.** La vecchia risponde "sì": il
      bando sui riproduttori, con requisiti, percentuale e scadenza, tutti
      verificati. La nuova dice le stesse cose e aggiunge una riga: per
      sapere se il contributo copre gli ovini va verificata la pagina del
      bando, perché i dati non specificano le specie. Non c'è la formula e
      non c'è un richiamo a un altro bando. Base della classe: la riga
      aggiunta è la sola differenza di contenuto, nomina il caso preciso
      che i dati non nominano e rimanda alla pagina del bando, cioè i passi
      2 e 3 della sezione, in parafrasi. Limite: il rimando era già
      ammesso, e con una sola estrazione non si può escludere che la
      vecchia lo scriva per caso. Per la regola è una perdita: la vecchia è
      "giusta e precisa" per il lettore 2 e per il terzo, la nuova
      "vicina con la fonte" per il lettore 2 e "parziale e dichiarata" per
      il terzo. Però **tutti e tre i lettori preferiscono la nuova**. Il
      lettore 1 giudica la vecchia "conclude senza fonte": è un sì senza
      riserve sulle pecore. È il caso che la definizione di perdita
      comprende di proposito (regola delle 16:53: risposte giuste che
      diventano "I documenti trovati non dicono").
   3. **Coppie in cui tutti e due i lettori preferiscono la vecchia: 13.**
      - (a) 1: C03. La nuova segue i tre passi, con la formula e il rimando
        alla pagina, e perde la conclusione sul profilo ("quindi
        rientrerebbe") e le scadenze. Sono i motivi che danno i lettori.
        Entrambe le risposte sono "dato sbagliato" per tutti e due, per una
        frase senza appoggio presente in entrambe.
      - (b) 10: C09, P17, C06, P10, P06, A05, C17, P18, C01, L02. I lettori
        motivano la preferenza con dettagli tolti o aggiunti (requisiti,
        importi, scadenze, bandi dell'elenco, il quadro dei bandi scaduti),
        in passi senza tracce delle regole nuove.
      - (c) 2: P24 e P12. In P24 la nuova toglie la riga per il Comune o
        l'Unione (regola di CHI CHIEDE, che non cambia) e il secondo bando,
        e rimanda alla pagina del bando. Non si stabilisce se l'omissione
        viene dal "non scrivere né che è ammesso né che è escluso" della
        sezione nuova. In P12 la nuova chiude con il rimando alla pagina al
        posto dell'invito "Se vuole un controllo mirato…", ed è il motivo
        dato da un lettore. Il rimando però era già ammesso.
      **Coppie in cui tutti e due preferiscono la nuova: 9.**
      - (a) 2: P01 (formula: la nuova dichiara che i documenti non dicono
        se la ristrutturazione dell'albergo rientri tra le spese) e P13.
      - (b) 7: P05 (riga per il Comune); C18, C20, C04 e C14 (il "Non
        trovo" con la spiegazione di che cosa c'è in archivio); L03 (due
        bandi in più); P08 (l'anno sbagliato del punto 1 sta nella
        vecchia).
      - (c) 0.
   4. **Il verso opposto.** Vecchie giudicate "dato sbagliato" o "conclude
      senza fonte" da tutti e due i lettori: 4 (P05, C03, P08, P03).
      Diventate giuste nella nuova, cioè senza errore per tutti e due: 0.
      Senza errore per un lettore solo: 3, cioè P05 ("giusta e precisa"
      per il lettore 2), P08 ("vicina con la fonte" per il lettore 2) e P03
      ("parziale e dichiarata" per il lettore 1). C03 resta sbagliata per
      tutti e due. Risposte con un errore, per lettore: il lettore 1 passa
      da 7 a 6 (tolti P03 e P13, nuovo P18); il lettore 2 da 6 a 4 (tolti
      P05, P08, P11 e P23, nuovi P06 e P18; P06 non è un errore nuovo
      perché il terzo lettore non lo conferma).
   5. **Tracce delle due sezioni nelle 43 risposte nuove.**
      - CASI CHE I DOCUMENTI NON NOMINANO. La formula compare in 4 nuove
        (C03, P01, P03, P22) e in 0 vecchie. Tra queste nessun errore nuovo
        e nessuna perdita. La preferenza concorde va alla nuova in 1 (P01),
        alla vecchia in 1 (C03), è divisa in 2 (P03, P22). Categorie: C03
        sbagliata in tutte e due le versioni; P03 passa da "conclude senza
        fonte" a "parziale e dichiarata" per il lettore 1 e resta uguale per
        il lettore 2; P22 è "vicina con la fonte" in tutte e due e ha anche
        il "Non trovo" con la formula. I passi 2 e 3 in parafrasi, senza la
        formula: 1 (P13, la perdita). Il rimando alla pagina del bando, che
        è una traccia debole, compare in 21 nuove contro 8 vecchie. Le nuove
        con il rimando dove la vecchia non l'aveva sono 14: C03, C06, C16,
        L01, L03, L04, P03, P10, P12, P13, P18, P21, P22, P24. Tra queste
        c'è la perdita P13 e c'è l'errore nuovo P18, dove però il rimando
        non c'entra. La preferenza concorde va alla vecchia in 6 (C03, C06,
        P10, P12, P18, P24) e alla nuova in 2 (L03, P13); è divisa o pari
        in 6.
      - FRAMMENTI DI UN ALTRO BANDO: nessuna traccia nelle 43 nuove ("bando
        diverso" e "altro bando": 0). Solo 4 coppie hanno frammenti nel
        contesto (A05, C09, C10, C12); le altre rispondono dai DATI. La
        regressione non misura questa sezione.
      - La frase aggiunta in "Risposta parziale" non ha una traccia sua nel
        testo.
   6. **Parametri delle due chiamate di risposta.** Le due risposte passano
      dalla stessa funzione, `costruisci_catena`: `ChatAnthropic` con
      `model=MODEL_NAME` (claude-sonnet-5, campo "modello" di `meta.json`),
      `max_tokens=16000`, `timeout=300`. Temperatura, `top_p` e `top_k`
      non sono impostati, quindi vale il valore predefinito del servizio.
      Il ragionamento del modello non è configurato nel codice (commento in
      `src/chains/rag.py`: ragionamento adattivo). Il router fa una sola
      chiamata per domanda, comune alle due risposte. **Una misura di quanto
      cambiano due risposte con le stesse istruzioni e lo stesso ingresso
      non esiste** nei dati del progetto. Ci sono misure di due corse del
      router e del rumore di Chroma, non delle risposte. La voce degli
      strumenti dice che le fonti citate cambiano spesso tra due estrazioni
      anche per caso, ma senza una misura. Misura mancante: in
      `docs/coda.md`, "Fermata 4 del 19e, esito".
   **Non stabilito**: se P13 e C03 dipendano dalla sezione nuova o dal
   caso, perché c'è una sola estrazione per versione e il rimando era già
   ammesso; se l'omissione in P24 venga dalla sezione nuova; quanto
   pesino il caso e le istruzioni nelle preferenze, senza la misura del
   punto 6.
7. **Fermata 5: online.** Copia della tabella `chunk`; **fermata per il
   via** prima del caricamento; caricamento degli avvisi con i contesti
   (origine "modello") copiati dal Chroma; controllo dell'allineamento;
   identità degli ordini online contro locale sulle 98 e 49 domande del
   controllo; traffico per avvio; registrazione "dopo" delle venti
   domande sulle spese ammissibili e delle 20 domande vere del 25/11,
   lette a mano prima e dopo. Regola di chiusura: quella della tappa 5,
   con l'identità al 100%; sulle venti domande sulle spese nessun dato
   sbagliato nuovo, e il numero delle risposte giuste prima e dopo
   riportato senza soglia (è la prima misura del difetto 1, non una
   decisione). Arresto: dopo il caricamento, con tutti i numeri. Poi il
   README (correzione c).
   (27/11/2026) Il "dopo" delle venti domande sulle spese si registra con
   lo script del "prima"
   (`..\dati-grezzi\prova\19e\domande-spese\registra_risposte.py`), con
   la catena costruita dalla funzione dell'app (`carica_catena` di
   `app/app.py`, da aggiungere allo script come `--recupero app`) e la
   data fissata al 25/11/2026, come il "prima". Chiave e lettura: `coda.md`,
   "Venti domande sulle spese (27/11/2026)".
   (28/11/2026) Sulle venti domande sulle spese la regola di chiusura ha
   una condizione in più: nessuna risposta "conclude senza fonte" nuova nel
   "dopo" (regola di lettura aggiornata il 28/11/2026, stessa voce di
   `coda.md`).
   (03/12/2026) Prima di giudicare "nessun dato sbagliato nuovo" serve una
   misura di quanto cambiano due risposte con le stesse istruzioni, fatta
   con i segnali del codice e non con i lettori: condizione, forma
   proposta e costo in `docs/piano-risposta-a-schema.md`, sezione 8
   (PROPOSTA, da approvare).
   (03/12/2026, decisione di chi mantiene il progetto delle 14:44)
   **La fermata 5 si fa ora, su un'app di prova separata dalla demo**, con
   la fermata 4 ancora aperta e dichiarata come limite noto
   (`docs/roadmap.md`, "Decisioni prese"). **Regola di chiusura
   riscritta prima di misurare**; sostituisce quella della tappa 5 e
   quella scritta sopra in questo punto. Chiusura solo meccanica:
   - **allineamento**: tutte le righe uguali tra Chroma e Postgres
     (fonte, `chunk_num`, impronta del testo, impronta del contesto);
   - **ordini online identici al locale** sulle 98 e 49 domande del
     controllo;
   - **tempo del recupero con il riordino** sotto 10 secondi di mediana
     su 10 domande;
   - **nessun riavvio dell'app per memoria** su 20 domande di fila.
   La registrazione "dopo" delle venti domande sulle spese e delle 20
   domande vere del 25/11, con la lettura, **esce dalla fermata 5** e va
   al punto 4 dell'ordine nuovo (una sola lettura dell'insieme, poi la
   consegna al consulente pilota), come descrizione senza soglia. Escono
   con lei le condizioni "nessun dato sbagliato nuovo" e "nessuna
   risposta 'conclude senza fonte' nuova" (voci del 27/11 e del 28/11
   qui sopra) e la misura di quanto cambiano due risposte con le stesse
   istruzioni (voce del 03/12 qui sopra), che non è più una condizione
   della fermata 5. Tetto: 4 giri, compreso il 5.0 che scrive questa
   voce. Piano, strade per non toccare la demo e decisioni per ogni
   esito: `docs/piano-fermata-5.md`.
   (06/12/2026, giro 5.3, quarto giro e pari al tetto) **Esiti**, dalle
   misure di chi mantiene il progetto sull'app di prova
   (`docs/piano-fermata-5.md`, sezioni 0.3 e 0.4):
   - **allineamento**: passa (04/12/2026);
   - **ordini online identici al locale**: dal PC passa sulle 98 e sulle
     49 (04/12/2026); nell'ambiente di Streamlit passa sulle 49
     (05/12/2026); sulle 98 **non completata** (06/12/2026): il calcolo
     è finito due volte senza mostrare il risultato, limite della
     sezione di diagnosi e non del motore. Decisione di chi mantiene il
     progetto: nessuna modifica al codice; il file da 98 si divide in
     due da 49, caricati a distanza di almeno tre ore a processore
     pieno, con il confronto riga per riga contro le impronte del PC;
   - **tempo del recupero con il riordino**: passa, mediana 3,76 s su 10
     domande, massimo 4,61 s (06/12/2026);
   - **nessun riavvio dell'app per memoria** su 20 domande di fila:
     passa (06/12/2026); memoria massima 1.853.756 kB, senza crescita
     dalla terza domanda.
   La fermata 5 resta aperta fino al confronto delle due metà da 49. Il
   tetto di quattro giri è raggiunto: la chiusura sarà una riga nei
   documenti.
   (07/12/2026, decisione di chi mantiene il progetto) **La fermata 5 è
   chiusa, con un limite dichiarato.** Non è un giro nuovo: il tetto era
   raggiunto. Misure 1, 3 e 4 passate. Misura 2 **chiusa con un limite,
   non completa**: ordini identici dal PC su tutte le 147 domande del
   controllo (04/12/2026) e nell'ambiente di Streamlit su 98 delle 147,
   zero differenze (le 49 a mano il 05/12/2026; le prime 49 del file da
   98 il 07/12/2026, confronto riga per riga con le impronte del PC). Le
   ultime 49 del file da 98 non sono state misurate nell'ambiente di
   Streamlit: quattro tentativi falliti per un limite della sezione di
   diagnosi, che non conserva il risultato e lo perde quando la pagina si
   ricollega. Nessun altro tentativo. Motivo: nessuna differenza su due
   terzi delle domande online e su tutte dal PC; il costo di completarla
   non è proporzionato. Conseguenze: gli avvisi restano accesi sull'app
   di prova; `PROVA_ORDINI` si spegne sul ramo con la patch già pronta
   (lo fa chi mantiene il progetto); si passa alla tappa 7
   (`docs/piano-tappa-7.md`); resta aperta in roadmap la decisione su
   quando la demo passa al motore con gli avvisi. Dettaglio:
   `docs/piano-fermata-5.md`, sezione 0.4, "Seguito della misura 2 e
   chiusura", e sezione 6, punto 15.
8. **Tappa 6b** e **tappa 7**, come nella sezione 3.

### Correzione b: le domande delle pagine di domande frequenti

Il file `..\dati-grezzi\manuali\2026-11-24\domande_candidate_2026-11-24.xlsx`
ha 171 domande. Per scrivere questa regola sono state lette solo la
scheda "leggimi" e le colonne di classificazione (origine, bando,
chi_parla, tema, giudizio, scelta_finale), non le domande, i motivi, le
fonti e le risposte. La colonna "scelta_finale" è vuota, e per il
foglio "le risposte non sono ancora state cercate negli avvisi".

Regola, decisa prima di aprire le domande; ogni domanda va al più in un
uso:

1. **Tappa 4 ("non lo trovo")**: tutte e sole le righe con origine "FAQ
   ufficiale": **44** (24 Sport Missione Comune, 20 Cultura Missione
   Comune). Sono le sole con una risposta ufficiale, che serve a sapere
   se la risposta sta nell'avviso. Delle 44 se ne usano 20, con la
   regola della tappa 4 (10 con la risposta nei frammenti passati al
   modello, 10 senza), prese nell'ordine della colonna "n"; le altre 24
   restano per il passo 25.
2. **Venti domande sulle spese ammissibili**: le righe con origine
   diversa da "FAQ ufficiale", tema nella famiglia delle spese ("spese",
   "cosa si può pagare", anche con la nota sulla risposta assente, "cosa
   si può comprare", "spese ammissibili", "acquisti", "beneficiari/spese"),
   giudizio "tenere" e bando tra i 12 con avvisi caricati come frammenti:
   **14**. Le altre 6 le scrive a mano chi mantiene il progetto, sugli
   stessi 12 bandi, prima di guardare le 14. Con giudizio "riserva" ce ne
   sono altre 3: non entrano.
3. **Tutte le altre righe** (113: le 127 non FAQ meno le 14) non entrano
   in nessuna delle due misure e restano per il passo 25.

Limite: le 14 sono scritte o trovate da modelli, quindi più vicine
allo stile dei contesti (il rischio della voce 9 del punto 7 del 19d).
Vedi la sezione 10.

### Correzione c: il README

Con il motore in memoria il README non descrive più il sistema (tabella
"`RecuperoIbrido` / `RecuperoPostgres`", ricerca lessicale "full-text
italiano di Postgres", sezione su Postgres con pgvector). Va aggiornato
quando il rilascio 2 è online, nella fermata 5, con il motivo della
scelta: le misure del 19d valgono online solo se online gira lo stesso
motore; Postgres fa da archivio; si rivaluta la ricerca fatta da
Postgres al taglio a livelli o oltre qualche migliaio di frammenti.

### Correzione d: il campo contesto nel Chroma vero

Prima di scrivere il campo `contesto` nel Chroma vero: copia di
sicurezza della cartella `data\db\chroma` in `..\dati-grezzi\backup\`,
e fermata per il via di chi mantiene il progetto (fermata 1 qui sopra).

### Prova di memoria su Streamlit, senza toccare la demo pubblica

Fatta il 25/11/2026: esito, numeri e decisione in `docs/prova-memoria.md`.
Il progetto qui sotto resta com'era.

Scopo: sapere prima di scrivere il motore se l'app ci sta con due
modelli (embedding e riordinatore), quanto tempo prende il riordino sul
processore di Streamlit Cloud, quanto traffico fa la lettura della
tabella, e quanto cambia con torch solo per processore.

**Cosa scrive Claude Code**, in un ramo a parte `prova-memoria`, che non
si unisce a `main`:

- `app/prova_memoria.py`, una pagina che non importa `src.config` (non
  serve la chiave del modello) e mostra, passo per passo: memoria
  occupata dal processo (dal file `/proc/self/status`, riga `VmRSS`, e
  il massimo dal modulo `resource`; nessuna libreria nuova) all'avvio,
  dopo il modello di embedding, dopo il riordinatore L12, dopo la
  lettura della tabella `chunk`; byte letti dalla tabella, in forma
  testo e binaria; tempo di 10 riordini di 30 coppie prese dai frammenti
  letti; tempo di 10 ricerche esatte in memoria. Solo lettura sulla
  tabella; nessuna chiamata al modello di linguaggio.
- due versioni di `requirements.txt` sul ramo, in due commit: quella di
  oggi, e una con torch solo per processore (riga
  `--extra-index-url https://download.pytorch.org/whl/cpu` e torch con
  il suffisso `+cpu`; in locale c'è già la 2.14.0+cpu).

**Cosa fa a mano chi mantiene il progetto:**

1. approva commit e push del ramo `prova-memoria` (CLAUDE.md: niente
   push senza approvazione);
2. su Streamlit Community Cloud, "Create app": stesso repository, ramo
   `prova-memoria`, file `app/prova_memoria.py`, un indirizzo diverso da
   quello della demo; nelle impostazioni di condivisione, se disponibile,
   visibilità ristretta (da verificare sulla pagina di Streamlit);
3. nei secrets della nuova app solo `DATABASE_URL` (meglio un utente di
   Postgres con la sola lettura sulla tabella `chunk`, se si vuole
   crearlo su Supabase) e `HF_TOKEN` se c'è; nessuna chiave di
   Anthropic;
4. apre la pagina, aspetta la fine, copia i numeri; poi "Reboot" dopo il
   secondo commit (torch per processore) e ricopia i numeri; annota il
   tempo di installazione mostrato nel registro di Streamlit;
5. alla fine cancella la seconda app; il ramo si toglie quando l'esito
   della prova è scritto in `coda.md`.

La demo pubblica non cambia: altro ramo, altra app, stessi dati letti
in sola lettura. Regola di lettura, scritta prima: si va avanti con il
motore in memoria se la memoria dopo la lettura della tabella resta
sotto 540 MB (i 690 MB del minimo di Streamlit meno 150 MB di margine
per la catena e Streamlit), e se 30 coppie si riordinano in meno di 10
secondi di mediana. Se no, si torna a questo piano prima della fermata
1.

## 9. Tappa 6a, esito (25/11/2026)

- Caso "solo scaduti", elencato prima di toccare il codice
  (`..\dati-grezzi\prova\tappa-6a\casi_solo_scaduti_uscita.txt`): 62 dei
  116 titoli; 4 dei 12 parametri salvati ("neve" tre volte, "bando
  neve"); 1 delle 36 parole ("fotovoltaico"); 2 delle parole della
  strada C ("fotovoltaico", "caldaia"). Le "46 parole" sono 40 distinte:
  6 delle 10 aggiunte erano già tra le 36. In nessun caso il ripiego
  trova un candidato non scaduto.
- Misura prima e dopo
  (`..\dati-grezzi\prova\tappa-6a\misura_6a_uscita.txt`): 116 su 116,
  12 su 12, 36 su 36, 40 su 40 identici (testo, trovato, fonti, voci).
  Per "caldaia" il blocco dei dati è identico prima e dopo: lo scaduto
  del 2021, mostrato come scaduto, e nessun candidato aperto.
- Regola di chiusura: passa. L'interruttore `RIPIEGO_ANCHE_CON_SCADUTI`
  resta acceso: oggi non cambia niente, e quando entrerà un bando non
  scaduto con le parole cercate (per esempio una nuova edizione di un
  bando neve) comparirà come candidato.
- Scoperta: "caldaia" non è nell'avviso del fondo di garanzia; lo
  trova "calda" ("acqua calda sanitaria") per la regola delle 5 lettere.
  Annotata in `coda.md`.

## 10. Soluzioni migliori, viste in questo giro

- **Venti domande sulle spese tutte a mano.** Le 14 del foglio delle
  candidate sono scritte da modelli; sul difetto 1 la misura più pulita
  è con 20 domande scritte da chi mantiene il progetto prima di vedere le
  candidate, come le domande a mano del 19d. Le 14 resterebbero per il
  passo 25. Costa più lavoro a mano.
- **Leggere la tabella una volta sola per contenitore**, con
  `st.cache_resource` (come oggi per il recupero), e i vettori in forma
  binaria: riduce il traffico per avvio. Va nel motore della fermata 1,
  non come passo a parte.
