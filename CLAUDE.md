# CLAUDE.md

Istruzioni per lavorare su questo repository. Valgono per ogni sessione.

## Il progetto

Assistente RAG per la programmazione territoriale dell'Unione di Comuni Montani
Appennino Pistoiese e dei suoi tre comuni. Risponde sui bandi citando la fonte
di ogni dato; un verificatore meccanico controlla che ogni dato citato compaia
nella fonte dichiarata. L'utente sceglie l'ente da un menu nell'app.

- Recupero documentale: Postgres con pgvector (Supabase) in produzione, Chroma
  in locale. Entrambi dietro la stessa interfaccia `cerca(domanda, k)`.
- Dati strutturati: SQLite in `data/db/comune.sqlite`, **rigenerato dai CSV**
  in `data/processed/`, che sono la fonte di verità.
- Due canali di acquisizione:
  - documenti PDF verso il vector store (`scripts/ingestione/ingest_tutti.py`,
    `src/ingestion/`);
  - bandi verso la tabella `bandi` (`src/estrazione/`, `scopri_bandi`,
    `estrai_bando`, `estrai_nuovi`), con `scansioni` come registro delle
    pagine già esaminate.
- Dati grezzi (PDF scaricati, pagine salvate, registri delle richieste,
  prove, copie di sicurezza) in `dati-grezzi/`, accanto alla cartella del
  progetto, non dentro: sono fuori dal repository.

Lingua: codice, commenti, docstring e README in **italiano**, come il resto
del progetto. Rispondi sempre in italiano, anche dopo un /clear.

## Comandi

```
python -m pytest                                  # test
ruff check                                        # controlli
ruff format <file modificati>                     # formattazione
python -m scripts.tutorial.step4_crea_db          # crea e popola SQLite dai CSV
streamlit run app/app.py                          # interfaccia
$env:RAG_PROFILO = "prova"; streamlit run app/app.py   # con un profilo
```

Il registro dei PDF degli avvisi (`data/processed/documenti_bandi.csv`) si
genera da tutte le cartelle degli scarichi insieme:
`python -m scripts.ingestione.registra_avvisi --data 2026-11-19 --data 2026-11-20 --data 2026-12-10`
(con `--controlla` confronta senza scrivere). Una cartella in più si aggiunge
come un altro `--data`.

Per ricreare il database dopo una modifica allo schema:
`Remove-Item data\db\comune.sqlite`, poi `step4_crea_db`. Prima, verifica che
bandi e scansioni siano esportati nei CSV (`aggiorna_csv` in `schema.py`).

## Prima di dichiarare finito un compito

- `ruff check`: nessuna segnalazione nuova rispetto a prima. Le segnalazioni
  già note (BLE001, ISC004, DTZ011) sono in coda e non vanno aumentate.
- `python -m pytest`: tutti i test passano; i test `xfail` restano tali.
- Riporta l'**output** di entrambi, non un riassunto.
- Se hai modificato uno script, importalo per verificare che parta:
  `python -c "import scripts.<cartella>.<nome>"`.

## Regole per le modifiche

- Un compito alla volta. Non toccare file estranei al compito.
- Prima di implementare, proponi: file da creare o modificare, e per ogni
  file esistente il motivo. Aspetta l'approvazione. Vale anche per i
  documenti in `docs/`.
- Se il messaggio chiede di vedere prima il diff o il piano, mostralo e
  fermati: non applicare.
- Se sposti o rinomini una funzione, cerca in tutto il progetto chi la
  importa e aggiorna ogni punto.
- Non lanciare `ruff format` su tutto il progetto: solo sui file modificati.
- Le query SQL sono stringhe e `ruff` non le controlla: ogni query nuova o
  modificata va eseguita almeno una volta, o coperta da un test.
- I test usano il database in memoria di `tests/conftest.py`, mai quello vero.
  Per il codice che legge pagine web, test su pagine salvate, non sui siti.
- Un test nuovo deve fallire senza la modifica che protegge: verificalo
  prima di dichiararlo.
- Se un test esistente va modificato, fermati prima e spiega perché.
- `ISTRUZIONI` e `ISTRUZIONI_ROUTER` non si modificano senza una regressione
  contro la baseline (`docs/piano-insieme-prova.md`). Le revisioni esterne
  dei prompt non si applicano direttamente.
- Una tabella nuova in SQLite va aggiunta a `TABELLE_DA_CSV` ed esportata,
  altrimenti si perde alla prima ricreazione del database.
- I commit li fa chi mantiene il progetto (decisione dell'11/12/2026).
  I messaggi di commit proposti non hanno righe Co-Authored-By.
- A fine giornata si propone il push, anche a passo aperto, perché il
  lavoro del giorno non resti solo in locale. Il push si fa solo con
  l'approvazione esplicita (vedi "Mai").
- Prima di approvare un file prodotto (rapporto, CSV, foglio), se ne
  leggono alcune righe vere, non solo il riepilogo o il conteggio.
- Nei file del repository i percorsi verso dati-grezzi si scrivono relativi
  (`..\dati-grezzi\...`), mai assoluti.
- I lettori si usano solo prima di una consegna, mai per una singola
  modifica.
- Una prova si lancia solo se è scritto prima quale decisione segue da ogni
  esito.
- Un'idea nuova va in `docs/coda.md` e in `docs/modifiche-in-attesa.md`,
  non nel giro in corso, finché il passo in corso non è chiuso.
- Ogni passo ha un tetto di giri, deciso all'inizio e scritto nel suo piano;
  arrivati al tetto ci si ferma e decide chi mantiene il progetto.
- Alla chiusura di ogni passo o sessione lunga, prima del /clear, le
  proposte ("una strada forse migliore") e le decisioni prese in chat si
  cercano nei documenti; quelle che mancano si scrivono in coda o si
  elencano a chi mantiene il progetto (regola del 14/12/2026).

## Documenti

- `docs/roadmap.md` contiene solo stato, principi, ordine dei passi e
  decisioni, e deve restare leggibile in una volta: intorno alle 200 righe,
  senza un limite rigido. Il lavoro chiuso sta in `docs/fatto.md`, le voci
  in attesa in `docs/coda.md`, il dettaglio nei `docs/piano-*.md`. Non si
  taglia contenuto per rientrare in un numero. La roadmap si rivede a ogni
  chiusura di passo: le parti fatte scendono in `docs/fatto.md`.
- Quando si divide o si sposta un documento, il testo si sposta parola per
  parola e non si cancella. Ogni voce spostata porta "(era la voce N di …)".
- Se una parte viene riassorbita invece che spostata, dichiaralo e cerca in
  `docs/`, `src/` e `scripts/` chi la cita per numero.
- I numeri dei passi della roadmap non cambiano: gli altri documenti li
  citano. I passi nuovi prendono un numero nuovo, e l'ordine di lavoro sta
  nella riga "Ordine di esecuzione".
- Un testo vecchio da ricopiare si prende da un file o da un commit
  (`git show <commit>:<file>`), con la fonte scritta accanto. Mai dalla
  memoria della sessione.
- I documenti scritti da un modello esterno hanno in testa "Revisione
  esterna" o "Studio esterno", e si salvano solo dopo un controllo delle
  citazioni o una verifica a mano, con le righe verificate marcate
  "verificato a mano il …".

## Principi del progetto

- Il modello non scrive SQL: sceglie un'interrogazione dal repertorio chiuso
  (`src/database/repertorio.py`) e ne indica i parametri.
- Il codice dell'ente lo passa il programma, mai il modello. Le interrogazioni
  per ente hanno `per_ente=True` e ricevono il codice come argomento separato.
- Ogni dato in `data/processed/` ha la sua fonte e la data di verifica. Non
  inserire dati senza fonte; un dato non verificato resta vuoto, non diventa
  un valore plausibile.
- Lo stato di un bando (aperto o chiuso) si calcola dalla scadenza, non si
  memorizza.
- Percorso fisso, niente agent: il router decide una volta, il codice esegue.
- Interruttori (dal 10/12/2026, giro F1): i valori scritti in
  `src/config.py` sono quelli di `main`, senza profilo, e non si cambiano
  per accendere un'app. L'app di prova e l'app ufficiale si accendono con
  un profilo di `PROFILI` (`src/config.py`), scelto dalla sola variabile
  `RAG_PROFILO` (`prova`, `ufficiale`); niente commit di interruttori su un
  ramo. Un profilo nuovo o cambiato è un commit, con test e M1.
  `RAG_PROFILO` non va mai nei secrets della demo, e un `.env` non la
  legge.
- App di prova (dal 10/12/2026): resta pubblicata dal ramo
  `prova-fermata-5`, che è una copia di `main` (nessuna differenza), con
  `RAG_PROFILO = "prova"` nei suoi secrets. Streamlit non permette di
  cambiare il ramo di un'app esistente senza cancellarla, e la demo usa
  già `main` con `app/app.py`. Per aggiornarla dopo un push di `main`:
  `git -C ..\abetone-rag-immagine merge main --no-edit` (ramo
  `prova-fermata-5`), poi il push del ramo. Sul ramo non si fanno commit
  propri.
- Lettura dei siti (decisione di chi mantiene il progetto del 05/12/2026,
  che conferma e precisa quella del 19/11/2026):
  - I documenti pubblici dei bandi (avvisi, allegati, proroghe) si
    scaricano anche dove il robots.txt li esclude, quando la pagina del
    bando è consentita. Con misura: ogni file una volta sola, pause tra
    le richieste, intestazione che dichiara il progetto, ogni caso
    annotato nel registro. Mai un uso che pesi sul sito. Motivo: sono
    informazioni pubbliche, e senza l'app perde la sua utilità.
  - I blocchi tecnici non si aggirano mai: captcha, accessi con
    credenziali o iscrizione, limiti di frequenza, pagine che respingono
    i programmi. Se un sito blocca, ci si ferma e lo si riporta a chi
    mantiene il progetto.
  - Dove c'è un blocco si valutano canali alternativi leciti: newsletter
    a cui chi mantiene il progetto si iscrive, dati aperti, richiesta
    all'ente, scarico a mano dalla pagina ufficiale.
  - Nessuna lettura automatica dei social.
  - L'eccezione del 19/11/2026 per i 7 file del Credito Sportivo è
    autorizzata da chi mantiene il progetto; i file restano.
  - Per le pagine valgono robots.txt e condizioni d'uso scritte; dove non
    c'è un limite esplicito, le pagine pubbliche si leggono, con poche
    richieste.
  - (14/12/2026) Un robots.txt che esclude per nome gli agenti di
    Anthropic vale quando a scegliere e leggere le pagine è Claude Code.
    Se valga anche per un lettore del progetto che gira da solo, con il
    suo nome dichiarato, è una decisione aperta
    (`docs/modifiche-in-attesa.md`, riga 182).
  - (14/12/2026) Un feed dichiarato da un sito è un canale per i
    programmi: un solo tentativo; se risponde una barriera ci si ferma.
- Perimetro dei bandi (decisione di chi mantiene il progetto del
  14/12/2026, che sostituisce il criterio degli studi di novembre): l'app
  copre tutti i richiedenti (comuni e Unioni, imprese, enti del terzo
  settore, scuole, persone singole) e solo bandi e fondi, cioè avvisi
  pubblici con una domanda da presentare per ottenere un contributo, un
  finanziamento o un'agevolazione. Fuori, senza raccoglierli: gare,
  concorsi per assunzioni e incarichi, riparti senza domanda,
  graduatorie, notizie, borse di studio, premi, selezioni di volontari,
  bonus che si ottengono senza un bando. Il fuori bando (contributi
  chiesti fuori da un avviso) si annota come oggetto diverso. Una fonte
  vale se è utile a un richiedente della Toscana, non solo al territorio
  pilota (`docs/censimento-fonti-ministeri.md`).
- I contesti per frammento scritti da un modello servono solo a cercare: non
  si citano, non si mostrano e non arrivano al verificatore, che lavora sul
  testo pulito del frammento.
- Postgres (dal 10/12/2026, giro A2 del carico): schema, utenti e permessi
  li crea chi mantiene il progetto nell'editor SQL. Unica eccezione:
  protezione per righe, regola di lettura, GRANT e REVOKE sulle tabelle
  dell'archivio (`chunk_motore` e le sue copie dello scambio) li fa
  `scripts/ingestione/archivio_postgres.py` (`--proteggi`, `--scambia`),
  e ogni comando che li scrive si legge prima con `--mostra-sql`. Il ruolo
  di sola lettura, la sua parola d'ordine e il SELECT sulla `chunk_motore`
  in uso prima dello scambio li crea sempre chi mantiene il progetto.

## Mai

- Committare `.env` o qualunque credenziale.
- Fare commit o push se non richiesto esplicitamente.
- Usare `--unsafe-fixes` di ruff.
- Caricare gli avvisi dei bandi nella tabella `chunk` di Postgres, quella
  della demo. Dal 03/12/2026 gli avvisi vanno online solo nella tabella
  `chunk_motore`, letta dall'app di prova del ramo `prova-fermata-5`
  (`docs/piano-fermata-5.md`); nella demo entrano solo dopo che la fermata
  5 è passata e con il via esplicito di chi mantiene il progetto. Con il motore in
  memoria (un solo motore, due archivi: `docs/piano-19e.md`, "Decisioni del
  25/11/2026") la rimisura è l'identità degli ordini: l'app online deve dare,
  sulle serie del 19d, gli stessi primi 10 frammenti nello stesso ordine
  dell'app in locale. Se cambia il motore (taglio a livelli, ricerca fatta da
  Postgres), serve una rimisura nuova con una regola scritta prima.
- Modificare i CSV in `data/processed/` a mano senza dirlo: sono dati
  verificati.
- Leggere domande, rapporti o giudizi di un lotto dell'insieme di prova non
  ancora registrato a freddo, e aprire il lotto 4 senza un'istruzione
  esplicita (`docs/piano-insieme-prova.md`, "Metodo dei lotti").
- Leggere la metà di controllo dei fatti (domande, frasi, esiti) o
  misurarla senza un via esplicito (`docs/piano-insieme-prova.md`,
  "Divisione in taratura e controllo").
- Rigenerare le schede di etichettatura senza un'istruzione esplicita: i
  giudizi a mano stanno solo nella copia di lavoro, fuori dal repository.
- Mettere nei file nomi di persone, email o dati personali: il repository
  è pubblico. Per le persone si usa il ruolo ("consulente pilota",
  "revisore tecnico").
