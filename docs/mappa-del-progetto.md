# Mappa del progetto (05/12/2026, aggiornata il 07/12, il 09/12, il 10/12 e il 12/12/2026)

Scritta da Claude Code il 05/12/2026 su richiesta di chi mantiene il
progetto, in sola lettura: nessuna chiamata al modello, nessuna rete,
nessun Postgres, Chroma vero mai aperto, nessuna modifica al codice.
È lo **stato di oggi**, con i rimandi, non la storia. La fermata 5 è
chiusa dal 07/12/2026, con un limite dichiarato (sezione 4.2).

Come si legge: ogni riga ha un rimando nella forma `file:riga`. I
conteggi dell'archivio (sezione 2) sono ricalcolati dai CSV di oggi; gli
altri numeri sono presi dai documenti, controllati sulla riga citata.
Gli elenchi lunghi stanno nelle appendici in fondo.

Aggiornata il 05/12/2026 con due decisioni di chi mantiene il progetto
dello stesso giorno: lettura dei siti (sezione 5.1, sezione 9 punto 3) e
testo di una domanda del lotto 4 tolto dal repository (sezione 6,
sezione 9 punto 27).

Aggiornata il 06/12/2026, giro 5.3 della fermata 5: esiti delle misure 3
e 4 (sezione 4.2), lotto 4 (sezione 6, sezione 9 punto 27), stato del
piano della fermata 5 (sezione 9 punto 1). I rimandi `file:riga` scritti
il 05/12 verso `docs/piano-fermata-5.md`, `docs/roadmap.md`,
`docs/piano-19e.md` e `docs/piano-correzioni-lotto1.md` possono essere
spostati di qualche riga dalle aggiunte del 06/12; le righe nuove
rimandano alle sezioni.

Aggiornata il 07/12/2026, chiusura della fermata 5 con un limite
dichiarato (decisione di chi mantiene il progetto dello stesso giorno):
in breve, sezioni 3.2, 4.2, 5.1, 6 e 7. Le righe nuove rimandano alle
sezioni dei documenti, non a numeri di riga.

Aggiornata il 10/12/2026, giro 3 del passo 20 (accensione del
salvataggio sull'app di prova): in breve, sezioni 1.3, 3.2 e 7,
appendice C. Le righe nuove rimandano alle sezioni dei documenti.

Test e controlli al momento della scrittura: `python -m pytest` 2252
passed, 3 deselected, 2 xfailed; `ruff check` 11 segnalazioni (quelle
già note).

## In breve

- È un assistente che risponde sui bandi per l'Unione di Comuni Montani
  Appennino Pistoiese e i suoi tre comuni, citando una fonte per ogni
  dato; un verificatore meccanico controlla le citazioni (`CLAUDE.md:7-11`).
- Ci sono **due app** dallo stesso codice: la **demo** (ramo `main`,
  interruttori spenti, senza avvisi) e l'**app di prova** (ramo
  `prova-fermata-5`, un solo commit che accende 7 interruttori in
  `src/config.py`, con gli avvisi dei bandi) (`docs/piano-fermata-5.md:368-374`).
  (10/12/2026) Oggi il ramo ha **otto interruttori** diversi da `main`,
  accesi con più commit: i sei del commit `570b6fb` rimasti accesi
  (`PROVA_ORDINI` è stato rispento), `SELEZIONE_BANDI` e `SALVA_DOMANDE`
  (appendice C).
  (10/12/2026, dopo il giro F1) Gli stessi valori sono il profilo `prova`
  di `src/config.py`. L'app di prova **resta pubblicata dal ramo
  `prova-fermata-5`**, che oggi è una copia di `main` (nessuna
  differenza), con `RAG_PROFILO = "prova"` nei secrets: Streamlit non
  permette di cambiare il ramo di un'app esistente senza cancellarla, e
  la demo usa già `main` con `app/app.py`. Per aggiornarla dopo un push
  di `main`: `git -C ..\abetone-rag-immagine merge main --no-edit`, poi
  il push del ramo (`CLAUDE.md`, "Principi del progetto"; comando scritto
  l'11/12/2026).
- La **fermata 5** del passo 19e è **chiusa il 07/12/2026, con un
  limite dichiarato**: misure 1, 3 e 4 passate; misura 2 passata per
  quanto misurata, non completa (identici dal PC su 147 domande su 147,
  su Streamlit su 98 su 147; le ultime 49 del file da 98 non misurate lì
  per un limite della sezione di diagnosi) (`docs/piano-fermata-5.md`,
  sezione 0.4, "Seguito della misura 2 e chiusura").
- Il lavoro in corso è la **tappa 7**, selezione dei bandi
  (`docs/piano-tappa-7.md`, piano approvato il 05/12 e il 07/12/2026).
  (09/12/2026) Giri 1 e 2 su 4 fatti: la fetta A (scelta tra candidati)
  è nel codice, spenta su `main` (`SELEZIONE_BANDI = False`); il giro 3
  è la fetta B (sezione 12 del piano). (09/12/2026) Giro 3 fatto: anche
  la fetta B (selezione da un elenco) è nel codice, spenta su `main`;
  resta il giro 4 di margine e l'accensione sull'app di prova.
  (10/12/2026) `SELEZIONE_BANDI` acceso sul ramo `prova-fermata-5`
  (`d2eab70`) e provato a mano sull'app di prova; giro 4 fatto: sette
  ritocchi più la riga del tetto, solo a interruttore acceso, spenti su
  `main` (decisioni 20-27 del piano; la 20 sostituisce D4). Tappa chiusa
  nel codice, 4 giri su 4.
- (10/12/2026) La **tappa 7 è chiusa**. Il lavoro in corso è il **passo
  20 minimo**, domande salvate e due tasti sotto la risposta
  (`docs/piano-passo-20.md`, approvato il 10/12/2026): giri 1-3 su 4
  fatti; **acceso sull'app di prova** (`SALVA_DOMANDE`, ramo
  `prova-fermata-5`), spento su `main`; le righe vanno nello schema
  `registro` di Postgres. C4 passata; C6 e C7 dal cloud non misurate,
  dichiarate come limite; C8 rimandata (piano, sezione 12, giro 3).
- L'ordine di lavoro è quello del **03/12/2026** (`docs/roadmap.md:96-116`).
- Obiettivo: un'app che il consulente pilota possa provare tra gennaio e
  febbraio 2027 (`docs/roadmap.md:46-50`).

## 1. Che cosa succede a una domanda

### 1.1 Prima della domanda

| Passo | Che cosa | Dove |
|---|---|---|
| Avvio | Legge `.env`; senza `ANTHROPIC_API_KEY` si ferma. Modello predefinito `claude-sonnet-5` (`MODEL_NAME`) | `src/config.py:21-30`; (10/12/2026) prima legge `RAG_PROFILO`, `:17-18` |
| Archivio | `USA_POSTGRES` (predefinito "1", cioè Postgres); per Chroma serve `USA_POSTGRES=0` | `app/app.py:143` |
| Ente | Menu nella barra laterale con gli enti di SQLite; predefinito `ENTE_PREDEFINITO` | `app/app.py:733-748`; `src/config.py:172` |
| Barra | Archivio in uso, modello, impronta delle istruzioni, stato dell'archivio numerico | `app/app.py:750-754`, `:710-718` |

### 1.2 Da "Chiedi" alla risposta

| # | Passo | File e funzione |
|---|---|---|
| 1 | Bottone "Chiedi"; una catena per ente, tenuta in cache | `app/app.py:1618-1628`, `carica_catena` `:225-228` |
| 2 | Scelta del recupero (vedi 1.3) | `recupero_e_riordino`, `app/app.py:163-190` |
| 3 | Costruzione della catena: profilo dell'ente, interruttori, router, modello (`max_tokens` 16000, timeout 300 s) | `costruisci_catena`, `src/chains/rag.py:527-696` |
| 4 | **Router**: il modello legge `ISTRUZIONI_ROUTER` e sceglie interrogazioni del repertorio e se servono documenti; se il JSON non si legge, ripiego "documenti sì, nessuna interrogazione" | `src/chains/router.py:13-94`, `decidi` `:178-210` |
| 5 | **Interrogazioni**: repertorio chiuso di 12 voci; il codice dell'ente lo passa il programma, mai il modello | `src/database/repertorio.py:51-136`, `:153-189` |
| 6 | La popolazione dell'ente si aggiunge sempre ai DATI | `src/chains/rag.py:469-483` |
| 7 | Blocco DATI con le etichette `[Dn]` e `[Dn.k]` | `src/chains/router.py:229-261` |
| 8 | **Recupero dei frammenti**, solo se il router chiede documenti (vedi 1.3) | `src/chains/rag.py:618-657` |
| 9 | Filtro per bando (solo app di prova): un bando trovato per nome, senza gemelli, con avvisi; ricerca dentro quel bando | `bandi_da_filtrare` `src/chains/rag.py:94-147`; `recupera_nel_bando` `:164-188` |
| 10 | Frammenti vicini (solo app di prova: -1 e +1) | `con_vicini`, `src/recupero_documenti.py:339-396` |
| 11 | Stato del bando calcolato alla data di oggi e scritto nell'intestazione del frammento | `src/database/stato_documenti.py:35-113` |
| 12 | Messaggio al modello: `ISTRUZIONI` come sistema; ente, FRAMMENTI, DATI, DOMANDA | `src/chains/rag.py:191-433` |
| 13 | Risposta del modello; si tiene solo il testo | `con_testo_della_risposta`, `src/chains/rag.py:699-726` |
| 14 | **Verificatore**, nell'app: ogni dato citato si cerca nella fonte dichiarata; giudizio rosso, arancione o verde | `mostra_verifica` `app/app.py:297-338`; `verifica` `src/verification/controllo.py:561`, `giudizio` `:913` |
| 15 | Pagina: risposta (citazioni ripetute accorciate solo a video), bandi citati, bandi da approfondire, fonti a destra | `app/app.py:497-666`; `src/citazioni.py` |

(09/12/2026) A `SELEZIONE_BANDI` acceso (spento su `main`; tappa 7,
fetta A) dopo la casella della domanda si passa a
`pagina_con_selezione` (`app/app.py:1446-1535`): l'ultimo esito sta nella
sessione e si ridisegna senza richiamare la catena; se `prepara` dà dei
candidati (`candidati_della_domanda`, `src/selezione_bandi.py:126-161`),
sopra la risposta compare il riquadro della scelta; il clic su un bando
richiama la catena con `{"domanda", "bandi_scelti", "proposti"}`
(`leggi_entrata`, `src/chains/rag.py:486-502`). Spento, i passi qui sopra
sono gli stessi; la pagina è disegnata da `mostra_esito`
(`app/app.py:1647`), con le righe di prima.
(09/12/2026, giro 3, fetta B) Sotto la casella della domanda il riquadro
"Bandi selezionati" (`mostra_selezionati`); accanto ai bandi citati il
tasto "Seleziona" o "Selezionato · Togli" (`tasti_della_selezione`,
passato a `mostra_esito` e `mostra_bandi_citati` come parametro
facoltativo); "Chiedi" con dei selezionati invoca
`{"domanda", "bandi_scelti"}`, senza selezionati la domanda come prima.
(10/12/2026, giro 4) Il riquadro "Bandi selezionati" sta nella barra
laterale, sotto il menu dell'ente; sotto la casella della domanda resta
una riga sola (`riga_sotto_la_domanda`); al cambio di ente la selezione
resta (`aggiorna_ente`); nel riquadro della scelta lo stato di ogni
candidato (`stato_del_candidato`, `src/selezione_bandi.py`).
I numeri di riga di questo paragrafo e della tabella sopra sono da
rivedere alla chiusura della tappa (`docs/coda.md`, "Tappa 7, giro 3",
voce 3). (10/12/2026) Rivisti alla chiusura della tappa 7, sul commit
`2e9ffdc`; il passo 1 della tabella indica il "Chiedi" del percorso
spento, quello del percorso acceso sta in `pagina_con_selezione`
(`app/app.py:1469`).

I **contesti per frammento** restano nel motore: servono solo alla
ricerca per parole e al riordino, non entrano nel messaggio al modello
né nel verificatore (`src/motore.py:674`, `:693-696`;
`src/chains/rag.py:516-519`; `CLAUDE.md:154-157`).

### 1.3 Dove la demo e l'app di prova differiscono

| | Demo (`main`) | App di prova (`prova-fermata-5`) |
|---|---|---|
| Ricerca | `RecuperoPostgres` sulla tabella `chunk`: densa pgvector più testo pieno, fusione RRF, primi 10 (`src/pgstore.py:55-162`) | **Motore in memoria** su `chunk_motore` (`ArchivioPostgres`, sola lettura, rifiuta `chunk`): densa esatta, BM25 con il contesto davanti, 30 candidati, riordinatore osiria, primi 10 (`src/motore.py:546-601`, `:663-696`, `:806-843`) |
| Frammenti | 316, senza avvisi (`docs/piano-fermata-5.md:253-255`) | 1187, di cui 871 di avvisi, 835 con contesto (`docs/piano-fermata-5.md:253-261`) |
| Filtro per bando | no | sì, senza gemelli (`FILTRO_SUI_GEMELLI` resta spento) |
| Vicini | no | sì, (-1, 1) |
| Righe in più | nessuna | riga di avviso "prototipo", riga di diagnosi, sezione delle impronte |
| Interruttori | tutti spenti (`src/config.py:71-148`); (10/12/2026) senza `RAG_PROFILO` | 7 valori cambiati, commit `570b6fb` (`git show prova-fermata-5 --stat`); (10/12/2026) oggi 8 diversi da `main`: `PROVA_ORDINI` rispento, `SELEZIONE_BANDI` e `SALVA_DOMANDE` accesi (appendice C); (10/12/2026) dal giro F1 gli stessi valori sono il profilo `prova` (`src/config.py:211-223`), scelto con `RAG_PROFILO=prova`; l'app di prova resta pubblicata dal ramo, copia di `main`, con `RAG_PROFILO = "prova"` nei secrets (Streamlit non cambia il ramo di un'app esistente senza cancellarla; la demo usa già `main`); si aggiorna unendo `main` nel ramo in `..\abetone-rag-immagine` e con il push del ramo |
| Domande salvate | no | (10/12/2026) sì: domande, risposte e segnali nello schema `registro` di Postgres, riga di avviso e due tasti sotto la risposta (`docs/piano-passo-20.md`) |

In locale con `USA_POSTGRES=0`: senza interruttori `RecuperoIbrido` su
Chroma; con `ORDINE_C_LR` il motore su Chroma e il file dei contesti
(`app/app.py:168-172`). Tabella completa degli interruttori:
appendice C.

## 2. Che cosa c'è in archivio (ricalcolato dai CSV il 05/12/2026)

Regola usata, la stessa del codice: un bando è "non scaduto" se
`natura = 'bando'` e la scadenza manca o è da oggi in poi
(`src/database/interrogazioni_bandi.py:103`, `:805`). Non tolgo i sospesi
né guardo le finestre: è un conteggio, non lo stato preciso.

**Bandi**: 116 righe in `data/processed/bandi.csv`, di cui 113 bandi e
3 "non bando". Non scaduti al 05/12/2026: **42** (31 con scadenza
futura, 11 senza scadenza; 30 a sportello). Alla data delle misure
(2026-11-16) la stessa regola dà 55.

| Fonte (`codice_fonte`) | Bandi | Non scaduti |
|---|---|---|
| regione-toscana | 56 | 30 |
| incentivi-italia | 49 | 9 |
| gal-montagnappennino | 2 | 0 |
| istituto-credito-sportivo | 2 | 2 |
| sviluppo-toscana | 2 | 0 |
| ministero-infrastrutture | 1 | 0 |
| ministero-cultura-spettacolo | 1 | 1 |
| **Totale** | **113** | **42** |

Per ente che concede (colonna `ente`): Regione Toscana 64 (28 non
scaduti); Ministero della Cultura 12 (2) più DG Spettacolo 1 (1);
Ministero delle Imprese 12 (2) più 2 della sua Direzione incentivi (0);
Camera di Commercio Pistoia-Prato 6 (0); Arti 4 (4); Presidenza del
Consiglio 3 (0); Credito Sportivo 2 (2); Ministero degli Esteri 2 (2);
GAL 2 (0, scritto in due grafie); MIT 1 più 1 con il nome vecchio (1);
Ministero dell'Ambiente 1 (0).

**Per chi chiede**: con la regola di `filtro_ente`
(`src/database/interrogazioni_bandi.py:113-125`), i bandi non scaduti
aperti a un Comune sono **4**, gli stessi 4 per l'Unione; due di questi
(Sport e Cultura Missione Comune) scadono **oggi**, 05/12/2026. Righe di
beneficiari: 413, tutte su 113 bandi; tipo `comune` in 21 righe,
`unione_comuni` in 16, `qualsiasi_soggetto` in 1
(`data/processed/beneficiari_bando.csv`).

**Avvisi e documenti** (`data/processed/documenti_bandi.csv`): 25 PDF
registrati, 24 scaricati il 19/11 e 1 il 20/11. Uso "frammenti" 17
(12 avvisi, 3 consolidati, 2 proroghe), "solo_registro" 8 (6 allegati,
1 elenco di codici, 1 presentazione). 7 scaricati con l'eccezione al
robots.txt, autorizzata da chi mantiene il progetto (05/12/2026,
`docs/roadmap.md:432-449`). Bandi con frammenti: **12**, di cui **6** non scaduti oggi
(due scadono oggi). Nel Chroma: 871 frammenti di avvisi più 316
documenti di sempre, 1187 in tutto (`docs/piano-19e.md:47-51`;
`docs/fatto.md:462-464`).

**Altre tabelle**: `scansioni.csv` 386 pagine (273 scartate, 89 salvate,
24 fallite); `fonti.csv` 7 (elenchi attivi: 3 su 7); `enti.csv` 4 (tre
comuni e l'Unione); `testo_ricerca.csv` 116; `interventi_bando.csv` 190;
`scadenze_bando.csv` 19 righe su 7 bandi; `sospensioni_bando.csv` 1;
`doppioni.csv` 7; `popolazione.csv` 24; `territorio.csv` 3;
`bilancio.csv` e `turismo.csv` vuoti (solo intestazione). In
`data/processed/` ci sono anche quattro testi di pagine salvate, un
`scansione.log` e la copia `bandi.csv.pre-beneficiari.bak`.

## 3. Mappa dei file

### 3.1 Cartelle del repository

| Cartella | Che cosa | Stato |
|---|---|---|
| `app/` | `app.py`, l'unica pagina Streamlit | in vigore |
| `src/chains/` | catena della risposta (`rag.py`, `ISTRUZIONI`) e router (`router.py`, `ISTRUZIONI_ROUTER`) | in vigore |
| `src/database/` | schema SQLite, repertorio, interrogazioni sui bandi, stato dei documenti | in vigore |
| `src/estrazione/` | estrattore dei bandi, fonti, elenchi, scansioni, doppioni | in vigore |
| `src/ingestion/` | lettura e pulizia dei PDF, avvisi | in vigore |
| `src/ordinamento/` | ordinamento dei bandi | in vigore |
| `src/verification/` | verificatore | in vigore |
| `src/` (file sciolti) | `config.py` (interruttori), `motore.py`, `pgstore.py`, `retrieval.py`, `recupero_documenti.py`, `citazioni.py`, `impronte_ordini.py` | in vigore |
| `scripts/` | 5 cartelle, 52 script: appendice B | misto |
| `tests/` | 2254 test raccolti; `dati/` e `pagine/` con dati e pagine salvate | in vigore |
| `data/processed/` | i CSV, fonte di verità (sezione 2) | in vigore |
| `data/db/` | `comune.sqlite` (rigenerato dai CSV, ancora sotto git: `docs/revisione-2026-11-12.md:283-284`), Chroma locale e `contesti_avvisi.jsonl` (fuori da git) | in vigore |
| `.github/workflows/` | `tieni_sveglio.yml`: una lettura su Postgres perché Supabase non vada in pausa | in vigore |
| radice | `prove.py` e `supabase_conn.py`: prove a mano, in `.gitignore`; `prove.py` chiama una funzione che non esiste | locali |

### 3.2 Documenti in `docs/`

Stati: **in vigore**, **storico**, **superato** (da che cosa),
**proposta** (non approvata).

| Documento | Che cosa | Stato |
|---|---|---|
| `roadmap.md` | stato, principi, ordine dei passi, decisioni | in vigore (05/12) |
| `coda.md` | voci in attesa con il numero originale (6052 righe) | in vigore; dentro, molte voci chiuse o superate (sezione 9) |
| `modifiche-in-attesa.md` | indice di una riga per ogni modifica, con il punto dell'ordine del 03/12; 75 righe, più voci doppie e contraddizioni della coda (`:131-206`) | in vigore |
| `fatto.md` | lavoro chiuso fino alla fermata 3 (30/11), chiusura della fermata 5 (07/12) e testi spostati dalla roadmap | storico; senza fermata 4 e senza i giri 5.0-5.3 uno per uno |
| `piano-19e.md` | piano del passo 19e: tappe, decisioni del 25/11, correzione a (fermate), diario fino al 03/12 | in vigore, a strati (`:573-574`, `:677-678`) |
| `piano-fermata-5.md` | fermata 5: decisioni del 03/12, incidente del Chroma, esiti dei giri 5.2 e 5.3, chiusura del 07/12 | chiusa il 07/12 con un limite dichiarato: misure 1, 3 e 4 passate, 2 passata per quanto misurata (ultime 49 del file da 98 non misurate su Streamlit) |
| `piano-tappa-7.md` | tappa 7, selezione dei bandi (05/12), decisioni del 05/12, 07/12 e 09/12, stato dei giri | approvato (05/12 e 07/12); giri 1, 2 e 3 su 4 fatti, fette A e B spente su `main`; (10/12) giro 4 fatto, tappa chiusa nel codice, acceso solo sul ramo di prova |
| `piano-passo-20.md` | (10/12) passo 20 minimo: domande salvate e due tasti, decisioni del 10/12, stato dei giri | approvato (10/12); giri 1-3 su 4 fatti, acceso sull'app di prova, spento su `main` |
| `piano-docker.md` | (11/12) l'app in un contenitore Docker su un server in affitto: decisioni del 09/12, giri 1 e 2 (file in `docker/`, immagine provata in locale), piano operativo del giro 3 sul server (sezione 17); proposta per l'accesso dall'esterno (sezione 18) | approvato (09/12); giri 1 e 2 su 4 fatti; giro 3 approvato l'11/12, S0-S6 passate, S7 aperto; (11/12) accesso dall'esterno approvato (passo 27, decisioni in 18.16), da eseguire in due sere; (12/12) **giro 3 chiuso** (S7 passa) e **passo 27 fatto**, con la correzione di 18.19 (collegamento d'ingresso con cookie, limiti per i file statici); esiti in 18.19.5; collegamento non ancora dato (18.18, punti 2-5) |
| `piano-risposta-a-schema.md` | risposta sì o no a schema, rimedio di n 1 (03/12) | proposta; sezione 8 superata dal 03/12 (`docs/piano-19e.md:2909-2913`) |
| `piano-insieme-prova.md` | metodo dei lotti, regola delle misure, etichette, fatti, taratura e controllo | in vigore per metodo e regole |
| `prova-memoria.md` | prova di memoria su Streamlit (25/11) | storico; la decisione del 25/11 è in vigore (`:785-808`) |
| `istruzioni-prova-v1.md` | versione 1 di `ISTRUZIONI` (impronta `014fd0b1`) | storico, respinta (`docs/piano-19e.md:2719-2724`) |
| `controllo-valore-nella-prova.md` | misura di due controlli dei valori dei bandi (03/12) | in vigore come misura; nulla adottato |
| `controllo-istruzioni-codice.md` | inventario delle regole dei prompt che il codice può applicare (03/12) | in vigore come inventario |
| `controllo-dati-contro-avvisi.md` | 228 valori dei CSV contro gli avvisi (03/12) | misura; correzioni K1-K8 e I1-I6 proposte (`:11-12`) |
| `ricognizione-voci-bandi.md` | voci ricorrenti negli avvisi, schema a 10 campi (03/12) | proposta (`:7-8`) |
| `piano-fermata-1.md` | fermata 1: motore in `src/motore.py` dietro `ORDINE_C_LR` (28/11) | storico; decisioni in vigore (`:841-861`) |
| `piano-fermata-2.md` | fermata 2: filtro per bando e gemelli (28-30/11) | storico; sezione 13 in vigore, 6 decisioni aperte (`:1938-1950`) |
| `piano-correzioni-lotto1.md` | correzioni dai lotti 1-4 e regressione finale (14-16/11) | storico, chiuso (`:2121`) |
| `piano-fonti.md` | cinque tappe sulle fonti (12-13/11) | storico |
| `piano-fonti-burt-ministeri.md` | studio su BURT e fonti nazionali (18/11), "Studio esterno … verificato a mano" | in vigore come studio per la sezione C |
| `ricognizione-fonti.md` | ricognizione delle fonti e prima misura di copertura (12-13/11) | storico; regola A/B/C superata dall'ente concedente (`docs/piano-fonti.md:1049-1051`) |
| `concedenti-incentivi.md` | classi dei concedenti di Incentivi Italia (13/11) | superato: è nel codice (`src/estrazione/incentivi.py:105`), ma in testa dice "Proposta" |
| `revisione-2026-11-12.md` | revisione interna in 15 voci | storico; voce 10 ancora aperta |
| `revisione-prompt-2026-11-18.md` | revisione esterna dei prompt, non applicata | in vigore come mappa per il passo 9 |
| `prova-verificatore.md` | prova del verificatore e proposte P1-P4 (12/11) | storico |
| `piano-verificatore.md` | confronto per valori nel verificatore (12/11) | storico, fatto |
| `piano-estrattore.md` | estrattore nuovo e scansione dell'11/11 | storico |
| `piano-post-scansione.md` | correzioni dopo la scansione (11-13/11) | storico |
| `verifica-manuale-2026-11-11.csv`, `-12.csv` | verifiche a mano dell'estrattore: 23 e 10 righe | storico |
| `mappa-del-progetto.md` | questo documento | in vigore al 05/12 |

`README.md` è la presentazione pubblica, ferma al 27/11 e in parte
superata: archivio, misure e fonti (sezione 9, punti 4-7). Il ritardo
è voluto fino al cambio della demo (`docs/piano-fermata-5.md:493-495`).
`CLAUDE.md` è in vigore.

### 3.3 `..\dati-grezzi\` in breve

Fuori dal repository; il codice la raggiunge da `DATI_GREZZI_DIR`
(`src/config.py:47`). Dettaglio di primo e secondo livello, con gli
script, nell'appendice A.

| Cartella | Che cosa |
|---|---|
| `avvisi/` | PDF degli avvisi scaricati il 19 e il 20/11, con registri delle richieste |
| `scansioni/`, `elenchi/` | pagine e elenchi letti dai siti delle fonti |
| `estrazioni/` | risposte grezze dell'estrattore |
| `manuali/` | testi salvati a mano per correggere i bandi |
| `incentivi-italia/` | file open data del catalogo nazionale |
| `archivi/` | copia congelata dei CSV del 24/11 (regola delle misure) |
| `backup/` | copie di SQLite, di Chroma e della tabella `chunk` (04/12) |
| `diagnosi/`, `etichette/` | uscite di `diagnosi_attese` e schede di etichettatura |
| `prova/` | insieme di prova, misure del 19d e del 19e, fermate 1-5 (432 MB) |
| `ricerche/`, `incontro-2026-12-04/`, `contatti/` | materiale di lavoro, nessuno script lo usa |

### 3.4 Script

52 script in cinque cartelle: `tutorial` (8), `interrogazione` (4,
tutti in sola lettura), `ingestione` (12), `manutenzione` (17),
`diagnostica` (11). Per ciascuno, a che cosa serve e che cosa scrive:
appendice B. Quelli che **scrivono su Postgres**:
`ingestione/ingest_tutti.py` (tabella `chunk`, senza togliere doppioni)
e `ingestione/archivio_postgres.py --scrivi` e `--togli` (solo
`chunk_motore`). Quelli che **chiamano il modello**: `estrai_bando`,
`estrai_nuovi`, `estrai_incentivi`, `riclassifica_bandi`,
`genera_contesti`, `prova_insieme`, `confronta_recupero` e quattro
tutorial.

### 3.5 Test

`pytest --collect-only`: 2254 raccolti più 3 deselezionati. I 3
deselezionati chiamano il modello vero (`tests/test_estrattore_reale.py:26`,
marcatore `modello` escluso da `pyproject.toml`). I 2 xfail sono limiti
noti di `pulisci` (`tests/test_ingestione.py:40`, `:54`).

| Area | Test | Che cosa proteggono |
|---|---|---|
| Script di diagnostica e misura | 391 | divisione taratura e controllo, misure, contesti, insieme di prova, su dati inventati |
| Estrazione dei bandi | 316 | dalla risposta del modello (finto) ai campi validati: beneficiari, scadenza, contatti senza dati di persone |
| Database e repertorio | 297 | ogni ente vede solo i suoi dati; bandi per ente, sportello, finestre; data fissa e archivio congelato |
| Avvisi PDF (passo 19) | 296 | link, versioni, registro, pulizia, caricamento in un Chroma finto |
| Verificatore e normalizzazione | 295 | dati citati nella fonte giusta, falsi allarmi |
| Fonti, scansione, siti | 293 | robots.txt, pause, stop su 401/403, doppioni; sempre senza rete |
| Recupero e ordinamento | 220 | motore, c-LR, filtro, vicini; `chunk_motore` mai `chunk`; demo invariata a interruttori spenti; Chroma vero mai aperto |
| Pagina dell'app | 106 | errori in una riga, citazioni accorciate, pannello del verificatore |
| Router | 25 | lettura del JSON, ripiego, profilo dell'ente |
| Ingestione di base | 15 | `pulisci` e `spezza` (2 xfail) |

`tests/conftest.py`: SQLite in memoria con due enti finti e la fixture
automatica `chroma_isolato`, nata dall'incidente del 03/12
(`docs/piano-fermata-5.md:139-194`). Sul ramo di prova un test è rosso
apposta: `test_interruttori_del_ramo_spenti_su_main`
(`docs/piano-fermata-5.md:129-137`).

## 4. I numeri che contano

### 4.1 Recupero dei frammenti degli avvisi

Fatti trovati tra i primi k; A = percorso dell'app senza bando dato, B
= ricerca nel bando giusto (`docs/piano-fermata-1.md:305-312`, 28/11).

| Serie, c-LR tutte | A k=10 | A k=15 | B k=10 | B k=15 |
|---|---|---|---|---|
| controllo, fogli (98) | 71 | 74 | **77** | 83 |
| controllo, a mano (49) | 38 | 40 | 42 | 42 |
| taratura, fogli (97) | 76 | 77 | 83 | 85 |
| taratura, a mano (92) | 69 | 74 | 78 | 80 |

- **Numero da citare**: 77 su 98 (78,6%), B, k=10, metà di controllo,
  sotto la soglia dell'85% (`docs/roadmap.md:22-25`; `docs/fatto.md:622-630`, 23/11).
- Senza contesto (c-0) sul controllo: 65 su 98 (`docs/coda.md:2210-2213`).
- Fermata 2, controllo k=10, 147 domande: A 109, **app con filtro 115**,
  B 119 (`docs/fatto.md:1186-1202`, 30/11).
- Fermata 3, vicini: fatti nel contesto 145 → 160 (taratura) e 109 →
  128 (controllo) (`docs/piano-19e.md:942-945`).
- Identità del motore: 336 ordini su 336; catena 49 su 49; R2 22 su 22
  (`docs/piano-fermata-1.md:449`, `:663-668`).

### 4.2 Fermate del 19e

| Fermata | Esito | Fonte |
|---|---|---|
| 1, motore (28/11) | fatta | `docs/fatto.md:1105-1146` |
| 2, filtro per bando (30/11) | fatta; filtro sui gemelli spento fino alla tappa 7 | `docs/fatto.md:1197-1207` |
| 3, vicini (30/11) | fatta | `docs/piano-19e.md:891-946` |
| 4, "non lo trovo" (02-03/12) | **aperta, limite noto**: "con" 9 su 10 giuste, "senza" 3 sbagliate date con sicurezza (n 1, 3, 13); versione 1 di `ISTRUZIONI`: 1 sbagliata (n 1), non passa; regressione sui lotti 1-3: un errore nuovo (P18) e una perdita (P13), non passa | `docs/piano-19e.md:1808-1834`, `:2162-2196`, `:2703-2724` |
| 5, online (03-07/12) | **chiusa il 07/12 con un limite dichiarato**: vedi sotto | `docs/piano-fermata-5.md`, sezioni 0.3 e 0.4 |

Fermata 5, al 07/12: tetto 4 giri, fatti 5.0, 5.1 (commit `78f8737`),
5.2 e 5.3 (quarto giro, pari al tetto); chiusa il 07/12 con un limite
dichiarato, con una riga nei documenti e non con un giro nuovo
(`docs/piano-fermata-5.md`, testa e sezione 0.4).

| Misura | Esito |
|---|---|
| 1. Allineamento Chroma–`chunk_motore` (1187 righe, 835 con contesto) | passa (04/12) |
| 2. Ordini identici, dal PC, 98 e 49 domande | passa (04/12) |
| 2. Ordini identici, su Streamlit, 49 domande | passa (05/12) |
| 2. Ordini identici, su Streamlit, prime 49 del file da 98 | passa (07/12): nessuna differenza riga per riga con le impronte del PC |
| 2. Ordini identici, su Streamlit, ultime 49 del file da 98 | **non misurata**, limite dichiarato: quattro tentativi falliti (06/12 e 07/12) perché la sezione di diagnosi perde il risultato quando la pagina si ricollega; nessun altro tentativo (decisione del 07/12) |
| 3. Tempo del recupero sotto 10 s di mediana | passa (06/12): mediana 3,76 s, massimo 4,61 s |
| 4. Nessun riavvio su 20 domande di fila | passa (06/12): nessun riavvio; memoria massima 1.853.756 kB, senza crescita |

### 4.3 Costi per domanda

| Caso | Costo | Fonte |
|---|---|---|
| Lotti a freddo | 0,042-0,061 $ | `docs/piano-insieme-prova.md:65` |
| Regressione del 16/11, 55 domande | 3,44 $ in tutto | `docs/piano-correzioni-lotto1.md:2084-2104` |
| Venti domande sulle spese, "prima" | 0,976 $ su 20, circa 0,049 $ | `docs/piano-19e.md:705`, `:1077` |
| Fermata 4, istruzioni dell'app / versione 1 | 1,077 $ / 1,121 $ su 20 | `docs/piano-19e.md:1610`, `:2175` |
| Vicini, in più | circa 0,0097 $ (massimo 0,018 $) | `docs/piano-19e.md:936-938` |
| Router, corsa della 2.3 | 1,043 $ su 167 domande | `docs/fatto.md:1186-1189` |
| Estrazione di un bando | 0,061 $ (`COSTO_BANDO`) | `docs/piano-post-scansione.md:228-229` |
| Fermata 5, misure 3 e 4 (stima) | circa 1,05 $ per 21 domande | `docs/piano-fermata-5.md:580-582` |
| Nuova baseline (stima) | circa 10,5 $ | `docs/roadmap.md:155-158` |

Il costo dei vicini ha tre valori nella coda (sezione 9, punto 14).

### 4.4 Tempi e memoria

- Riordino di 30 coppie: sul PC 5,3 s di mediana, massimo 7,2 s
  (`docs/piano-19e.md:427-429`); su Streamlit 2,539 s con torch per
  processore (`docs/prova-memoria.md:723`).
- Memoria su Streamlit, pagina di prova senza catena: massimo 1523,6 MB,
  limite del contenitore 3072 MB, 524,4 MB sotto il criterio di 2048 MB
  (`docs/prova-memoria.md:710-743`). L'app vera è stimata +150 MB, mai
  misurata (`docs/prova-memoria.md:780-782`). Il primo riordino aggiunge
  370-390 MB (`docs/piano-fermata-5.md:595-598`).
- Memoria sul PC, motore acceso: 1463 MB, 1701 dopo il primo riordino;
  spento 1312 MB (`docs/piano-fermata-1.md:616-620`).
- Impronte degli ordini sul PC: oltre due ore per quattro calcoli
  (`docs/piano-fermata-5.md:276-278`).
- Streamlit ha ridotto il processore dell'app di prova per circa tre
  ore dopo le impronte sulle 49 domande (`docs/piano-fermata-5.md:291-293`).

### 4.5 Verificatore e dati

- Verificatore su 226 risposte: allarmi rossi da 31 (23 falsi) a 8
  (7 veri) (`docs/coda.md:4094-4105`, 25/11).
- Dati contro avvisi: su 228 valori, 6 diversi dall'avviso, 5 cambiano
  una risposta (E1-E5) (`docs/controllo-dati-contro-avvisi.md:392-399`,
  `:464-470`, 03/12).
- Risposte vere sulla demo, 20: 13 buone, 5 generiche, 1 strada
  sbagliata, 1 sbagliata (`docs/coda.md:4335-4339`, 25/11).

Dove due documenti danno numeri diversi per la stessa cosa: sezione 9.

## 5. Decisioni

### 5.1 In vigore

| Data | Decisione | Rimando |
|---|---|---|
| prima del 18/11 | Si acquisiscono tutti i bandi; lo stato si calcola dalla scadenza; gli scaduti non si cancellano; niente social; repository pubblico senza dati di persone; ANCI segnala, non è fonte | `docs/roadmap.md:344-365` |
| 18/11 | Router: la strategia dopo la simulazione senza modello; BURT solo Parte III; misure su archivio congelato e data fissa 2026-11-16; baseline in tre registrazioni; passo 4 prima del 3 | `docs/roadmap.md:366-373` |
| 19/11 | Nuova baseline dopo il passo 19 e prima dei passi che cambiano le risposte; link del BURT da Incentivi Italia in `scansioni` | `docs/roadmap.md:374-389` |
| 22-23/11 | Disegno dell'app (non si costruisce ora); progetto in due macro parti | `docs/roadmap.md:390-403` |
| 23/11 | **c-LR tutte** è la configurazione degli avvisi; numero da citare 77 su 98 | `docs/roadmap.md:393-396` |
| 25/11 | 19e intero senza scadenza; **un solo motore, due archivi**; contesti su Postgres solo per cercare; filtro solo con un bando trovato per nome; niente avvisi o contesti nuovi prima del taglio a livelli | `docs/roadmap.md:404-412`; `docs/piano-19e.md:584-616` |
| 25/11 | Motore in memoria e torch per processore; Streamlit Community Cloud come ambiente di prova | `docs/prova-memoria.md:785-808` |
| 28/11 | Contesti in `data/db/contesti_avvisi.jsonl`; un interruttore per cosa; revisioni dei modelli fissate | `docs/piano-fermata-1.md:846-861` |
| 28-30/11 | Filtro per bando con regola stretta; soglia dei gemelli 0,7; **filtro sui gemelli spento** fino alla tappa 7 | `docs/piano-fermata-2.md:830-869`, `:984-1008`, `:1214-1236` |
| 02/12 | Rimedio della fermata 4 con `ISTRUZIONI`; versione 1 non passa, niente versione 2; lotto 4 chiuso, regressione sui lotti 1-3 | `docs/piano-19e.md:2301-2380` |
| 03/12 | Versione 1 non entra in `src/`, niente 1b | `docs/piano-19e.md:2719-2724` |
| 03/12, 14:44 | **Fermata 5 ora, su un'app di prova**; fermata 4 aperta come limite noto; ordine nuovo; regole a-d (lettori, decisione scritta prima, coda, tetto di giri) | `docs/roadmap.md:413-431` |
| 03/12 | Strada A (`chunk_motore`, `vector(384)`); interruttori nuovi spenti su `main`; misura 2 in due posti; tappa 6b al punto 5; sul ramo la suite non si usa | `docs/piano-fermata-5.md:39-137`, `:230-234` |
| 03/12 | Riferimento nuovo del Chroma vero dopo l'incidente; pytest con interruttori accesi solo in una copia esportata | `docs/piano-fermata-5.md:157-163`, `:189-194` |
| 03/12 | Passo 20 minimo: si salvano tutte le domande, due tasti | `docs/roadmap.md:307-312` |
| 04/12 | Protezione per righe accesa a mano su `chunk_motore` | `docs/piano-fermata-5.md:123-128` |
| 05/12 | Misure 3 e 4 prima del file da 98 | `docs/piano-fermata-5.md:294-297` |
| 05/12 | **Lettura dei siti**: i documenti pubblici dei bandi si scaricano anche dove il robots.txt li esclude, con misura; i blocchi tecnici non si aggirano mai; canali alternativi leciti dove c'è un blocco; niente social; l'eccezione del 19/11 per i 7 file del Credito Sportivo è autorizzata. Motivo: informazioni pubbliche, senza le quali l'app perde la sua utilità | `docs/roadmap.md:432-449`; `CLAUDE.md:134-153` |
| 05/12 | Testo di C02 (lotto 4) tolto da README e piano delle correzioni; resta nella storia di git | `docs/piano-19e.md:2381-2390` |
| 07/12 | **Fermata 5 chiusa con un limite dichiarato**; nessun altro tentativo sulle impronte; avvisi accesi sull'app di prova; `PROVA_ORDINI` da spegnere sul ramo con la patch pronta; si passa alla tappa 7 | `docs/piano-fermata-5.md`, sezione 0.4; `docs/piano-19e.md`, correzione a, punto 7 |

Altre decisioni di dettaglio, per data: `docs/coda.md` (sezione D del
suo indice, appendice D qui).

### 5.2 Ribaltate o superate

| Decisione | Superata da |
|---|---|
| Avvisi nel Chroma locale finché il 19d non passa (20/11) | 03/12, 14:44: avvisi online solo in `chunk_motore` (`docs/roadmap.md:378-385`) |
| Avvisi in produzione solo con il filtro per bando e il "non lo trovo" (23/11, decisione 2) | 03/12, 14:44 (`docs/roadmap.md:396-399`) |
| Passo 20: salvare la domanda solo con il tasto | 03/12 (`docs/roadmap.md:310-312`) |
| Passo 20 prima della videochiamata | 25/11, dopo il 19e (`docs/roadmap.md:305-306`) |
| Tappa 6b come prima voce dopo l'ordine | 03/12, al punto 5 (`docs/roadmap.md:113-116`) |
| "Nessun aggiramento di `robots.txt`" (roadmap, dall'11/11) e "`robots.txt` si rispetta sempre" (README) | 05/12: regola unica sulla lettura dei siti (`docs/roadmap.md:350-354`; `README.md:158-163`); testo di prima in `docs/fatto.md`, "Spostato dalla roadmap il 5 dicembre 2026" |
| Router a maggioranza tra tre chiamate (16/11) | 18/11 (`docs/roadmap.md:366-367`) |
| Coppia dei gemelli adottata (30/11, 09:46) | spenta lo stesso giorno (`docs/piano-fermata-2.md:1214-1227`) |
| Regola A/B/C di Incentivi Italia | ente concedente, 13/11 (`docs/piano-fonti.md:1049-1051`) |
| Soglie di memoria 540/690 MB | criterio dei 2048 MB (`docs/prova-memoria.md:661-685`) |
| Pagina `app/prova_ordini.py` solo sul ramo | sezione `PROVA_ORDINI` in `app/app.py` (`docs/piano-fermata-5.md:63-66`) |
| Ordini di lavoro del 24 e del 25/11 | 25/11 e 03/12 (`docs/coda.md:3791-3797`; `docs/roadmap.md:96-98`) |

## 6. Limiti e difetti noti ancora aperti

| Limite | Caso misurato | Fonte |
|---|---|---|
| "Non lo trovo" non affidabile | 3 sbagliate date con sicurezza su 10 "senza" (n 1, 3, 13) | `docs/piano-19e.md:1808-1834` |
| Recupero sotto soglia | 77 su 98 contro l'85% | `docs/roadmap.md:22-25` |
| Filtro per bando che non scatta | 41 domande su 147 descrivono il bando con parole fuori dal titolo; apistici 19 su 19, Pmi 50 mila 15 su 15 | `docs/piano-fermata-2.md:1385-1390` |
| Router instabile | 14 domande su 149 cambiano parametro tra due corse | `docs/fatto.md:1197-1200` |
| Nessuna seconda protezione sul filtro | il controllo di coerenza ferma il 16,3% dei filtri sbagliati simulati | `docs/piano-fermata-2.md:1795` |
| Gemelli sul limite | i due Pmi stanno a 0,70, sulla soglia | `docs/piano-fermata-2.md:842-845` |
| Anno della scadenza copiato male | P18 e P08 | `docs/piano-19e.md:2754-2786`; `docs/coda.md:5869-5878` |
| Variabilità delle risposte mai misurata; temperatura non impostata | P18, P08 | `docs/coda.md:5692-5702`, `:5886` |
| Dati diversi dall'avviso | 6 su 228; correzioni K1-K8 non applicate | `docs/controllo-dati-contro-avvisi.md:392-399` |
| Verificatore: codici in due parti, numeri di punto, intervalli | "56.10", "5.7"; intervalli non letti come coppia 41 su 110 | `docs/coda.md:2635-2640`, `:5532-5538`, `:4289-4295` |
| Verificatore: un valore sbagliato nei DATI esce verde | — | `docs/controllo-dati-contro-avvisi.md:486-493` |
| Copertura delle fonti | 8 bandi su 31 di un elenco esterno | `docs/ricognizione-fonti.md:419-446` |
| Correzioni a mano non protette da una riestrazione | — | `docs/coda.md:701-704` |
| Memoria dell'app vera online mai misurata; due riordini insieme | +150 MB stimati; +370-390 MB a riordino | `docs/piano-fermata-5.md:588-598` |
| Riduzione del processore su Streamlit | tre ore dopo 49 domande; ricomparsa durante il calcolo sulle 98; non scattata con l'uso normale (21 domande di fila, 06/12); circa 49 domande di impronte è quanto l'app di prova regge a processore pieno | `docs/piano-fermata-5.md`, sezione 6, punto 14 |
| Misura 2 della fermata 5 non completa online | ultime 49 del file da 98 non misurate su Streamlit (98 su 147 misurate lì, zero differenze; 147 su 147 dal PC); la sezione di diagnosi perde il risultato quando la pagina si ricollega | `docs/piano-fermata-5.md`, sezione 5, misura 2, e sezione 6, punto 15 |
| Chroma non ripetibile | — | `docs/piano-fermata-1.md:279-286` |
| `comune.sqlite` sotto git, la demo legge il database del repository | — | `docs/revisione-2026-11-12.md:283-284` |
| Pochi bandi per i Comuni oggi | 4 non scaduti, 2 scadono oggi (sezione 2) | `data/processed/` |
| Lotto 4 non vale come prova su domande mai viste | quattro domande su dodici (C02, C19, P04, A04) hanno avuto il testo nel repository pubblico dal 16/11/2026; tolto il 05/12 (C02) e il 06/12 (le altre tre), resta nella storia di git. Il lotto 4 resta chiuso come materiale di lavoro. Le domande mai viste sono le 24 della fermata 4 e quelle aperte che scriverà chi mantiene il progetto (decisione del 06/12) | `docs/piano-19e.md`, correzione a, voce del 02/12 ore 16:53, punto 1, note del 05 e 06/12 |

Elenco completo della coda, con le righe: `docs/modifiche-in-attesa.md`.

## 7. Ordine di lavoro (03/12/2026) e che cosa è scritto

| Punto | Passo | Che cosa c'è | Rimando |
|---|---|---|---|
| 1 | Fermata 5 su app di prova | **chiusa il 07/12 con un limite dichiarato**: misure 1, 3 e 4 passate, 2 passata per quanto misurata (ultime 49 del file da 98 non misurate su Streamlit) | `docs/piano-fermata-5.md` |
| 2 | Tappa 7, selezione dei bandi | **passo in corso dal 07/12**; piano **approvato** (05/12 e 07/12): interruttore `SELEZIONE_BANDI`, tetto 4 giri, D1-D12 approvate; (09/12) giri 1 e 2 fatti, fetta A spenta su `main`, M1 e M3 passate; giro 3: fetta B; (09/12) giro 3 fatto, fetta B spenta su `main`, M1 rifatta; giro 4: margine; (10/12) acceso sul ramo di prova e provato a mano, giro 4 fatto (ritocchi, D4 sostituita dalla decisione 20), tappa chiusa nel codice | `docs/piano-tappa-7.md`, "Decisioni" e sezione 12 |
| 3 | Passo 20 minimo (salvare le domande, due tasti) | **idea** con requisiti, niente piano; (10/12) **passo in corso**, piano approvato, tetto 4 giri; giri 1-3 fatti, acceso sull'app di prova, spento su `main`; C4 passata, C6 e C7 dal cloud dichiarate come limite, C8 rimandata | `docs/roadmap.md:307-312`; `docs/coda.md:2484-2493`; `docs/piano-passo-20.md`, sezione 12 |
| 4 | Una sola lettura dell'insieme, poi consegna | **idea** con una regola di massima | `docs/piano-19e.md:2905-2913` |
| 5 | Risposta sì o no a schema | **proposta** | `docs/piano-risposta-a-schema.md` |
| 5 | Le 24 domande chiuse | regola scritta; un controllo da riscrivere prima del lancio | `docs/piano-19e.md:1969-1980`, `:2323-2331` |
| 5 | Dati (schema dei campi, controlli dei valori) | **misure e proposte** | `docs/ricognizione-voci-bandi.md`; `docs/controllo-dati-contro-avvisi.md`; `docs/controllo-valore-nella-prova.md` |
| 5 | Tappa 6b (stemmer) | **idea**, schizzo nel 19e | `docs/piano-19e.md:280-308` |
| dopo | 25 insieme nuovo; 24 taglio a livelli; fonti C (11-16, 23); 22 scheda per bando; 21 limite di domande | **idee**; per le fonti C uno studio | `docs/roadmap.md:118-127`, `:200-322` |
| da collocare | 1 (resto), 2b, 4, 3, nuova baseline, 5, 18, 8, 9 | idee in coda | `docs/roadmap.md:122-125` |

Manuali in sospeso: limite di spesa nella console, `HF_TOKEN` nei
secrets (`docs/roadmap.md:329-332`).

## 8. Glossario

| Parola | Che cosa vuol dire |
|---|---|
| Passo | voce numerata della roadmap; il numero non cambia mai (`CLAUDE.md:110-112`) |
| Tappa | parte del piano del 19e (6a, 6b, 7) (`docs/piano-19e.md:99-103`). Attenzione: anche le cinque "tappe" di `docs/piano-fonti.md`, che sono un'altra cosa |
| Fermata | tappa del 19e riorganizzata il 25/11: 1 motore, 2 filtro, 3 vicini, 4 "non lo trovo", 5 online (`docs/piano-19e.md:675-680`) |
| Sotto-fermata | parte di una fermata (1.0-1.5, 2.1-2.4), ciascuna un giro |
| Giro | una sessione di lavoro chiusa con il suo punto di arresto (`docs/piano-fermata-1.md:670-672`); ogni passo ha un tetto di giri (`CLAUDE.md:96-97`) |
| Lotto | uno dei 4 gruppi delle 55 domande dell'insieme di prova, registrato a freddo una volta; il lotto 4 è chiuso (`docs/piano-insieme-prova.md:9-31`) |
| A freddo | prima registrazione di un lotto, prima che qualcuno lo legga |
| Baseline | la regressione del 16/11/2026, commit `715b411`, 55 domande (`docs/roadmap.md:51-54`) |
| Regressione | corsa sulle domande già viste per vedere che una modifica non rompa niente |
| Attese, vietate | bandi o dati che una risposta deve o non deve contenere |
| Etichette | giudizi di pertinenza per domanda e bando; anche le etichette `[n]`, `[Dn]`, `[Dn.k]` delle citazioni |
| Fatti | frasi attese degli avvisi, 195, nei due fogli (`docs/fatto.md:517`) |
| Metà di taratura e di controllo | i fatti divisi a metà con seme fisso: la taratura serve a scegliere, il controllo a confermare una volta sola; il controllo non si legge senza un via (`docs/piano-insieme-prova.md:481-517`) |
| Serie, fogli, a mano | serie = insieme di domande; "fogli" scritte da un modello (97 e 98), "a mano" da chi mantiene il progetto (92 e 49) (`docs/piano-19e.md:162-163`) |
| Condizione A, B | A: percorso dell'app senza bando dato; B: ricerca nel solo bando del fatto (`docs/fatto.md:526-531`) |
| k | numero di frammenti passati al modello (10) |
| Contesti | righe scritte da un modello per ogni frammento di avviso; solo per cercare, mai citate (`CLAUDE.md:154-157`) |
| c-0, c-L, c-R, c-LR | dove va il contesto: davanti al testo nella ricerca per parole (L), nel riordinatore (R), in tutti e due (LR); c-0 senza (`docs/piano-19e.md:28-29`). "c-LR tutte": con tutte le righe del contesto |
| Ordine c-LR | ricerca densa esatta più BM25 con il contesto, fusione RRF, 30 candidati al riordinatore, primi 10 (`docs/piano-fermata-1.md:104-109`) |
| Riordinatore | modello cross-encoder osiria che rimette in ordine i 30 candidati (`src/config.py:112`) |
| Motore | `src/motore.py`: l'ordine c-LR in memoria. "Un solo motore, due archivi": stesso codice, frammenti letti da Chroma in locale o da Postgres online (`docs/piano-19e.md:586-591`) |
| `chunk`, `chunk_motore` | tabelle di Postgres: la prima della demo (316 righe), la seconda dell'app di prova (1187) |
| Documenti di sempre | i 316 frammenti che non sono avvisi (`docs/prova-memoria.md:621-642`) |
| Avvisi | PDF ufficiali dei bandi, registrati in `documenti_bandi.csv` |
| Vicini | frammenti prima e dopo uno trovato, dati al modello (`SPOSTAMENTI_VICINI`); V1 = prima e dopo (`docs/coda.md:3844-3849`) |
| Gemelli | bandi con titoli quasi uguali, quota di parole ≥ 0,7 (17 coppie) (`docs/piano-fermata-2.md:842-845`, `:1053-1054`) |
| Dato del gemello | un dato preso dal bando gemello senza dirlo (`docs/piano-19e.md:1162-1164`) |
| Filtro per bando | ricerca ristretta al bando nominato nella domanda (`FILTRO_PER_BANDO`) |
| Interruttore | costante di `src/config.py` che accende un pezzo nuovo; spenta, l'app resta com'era (`docs/piano-19e.md:105-107`); elenco nell'appendice C |
| Impronta | sha256 di un file o di un testo; impronta delle istruzioni (`03472bc0`); impronta degli ordini = dei primi 10 frammenti per domanda (`docs/piano-fermata-5.md:54-62`) |
| Identità degli ordini | stessi primi 10 frammenti nello stesso ordine in due ambienti: vale come rimisura (`CLAUDE.md:167-171`) |
| R1, R2, R3 | regole di identità: ordini uguali; tutto identico a interruttori spenti; testo pulito senza contesto (`docs/piano-fermata-1.md:314-333`) |
| Verificatore | controllo meccanico che ogni dato citato compaia nella fonte dichiarata; rosso, arancione, verde |
| "Non lo trovo" | la risposta "Non trovo la risposta nei documenti disponibili." quando il dato manca (`docs/piano-19e.md:42-46`) |
| "Con", "senza" | domande con o senza la risposta nei documenti (fermata 4) |
| Sbagliata data con sicurezza | dato sbagliato o conclusione senza fonte, detti con sicurezza (`docs/piano-19e.md:1668-1671`) |
| Lettori | modelli di famiglie diverse che giudicano le risposte; si usano solo prima di una consegna (regola a) |
| Chiusura meccanica | chiusura di un passo solo con controlli di codice, senza lettori |
| Misure 1-4 | le quattro misure della fermata 5 (sezione 4.2) |
| Demo, app di prova | l'app su `main` e l'app sul ramo `prova-fermata-5` |
| Copia congelata, data fissa | archivio e data 2026-11-16 fissati per le misure (`docs/roadmap.md:131-140`) |
| Scansioni | registro delle pagine già esaminate (`scansioni.csv`) |
| Fonti, elenchi | fonti = siti o file da cui vengono i bandi; elenchi = pagine da cui si scoprono |
| Doppioni | lo stesso bando da due fonti (`doppioni.csv`) |
| Origine manuale | riga scritta a mano che una riestrazione non sostituisce |
| Non bando | pagina salvata che non è un bando (`natura = 'non_bando'`) |
| Regole a-d | regole di lavoro del 03/12 (`docs/roadmap.md:422-429`) |
| Riempitivi, parcheggio | lavori senza modello da fare nei tempi morti (`docs/roadmap.md:324`); idee senza posto (`docs/coda.md:5954`) |
| n 1, P18, C03, F01, V19 | codici di domande: fermata 4 (n), lotti (A, C, L, P), caso fisso (F), domande vere (V) |

## 9. Contraddizioni e punti non chiari

Trovati leggendo, non risolti. Per ciascuno i due passi.

1. **Stato del piano della fermata 5. Risolta il 06/12/2026.** "Stato:
   PIANO, da approvare" (`docs/piano-fermata-5.md:9`) contro decisioni ed
   esiti (`docs/piano-fermata-5.md:14-17`, `:31-37`). Ora la testa del
   piano dice lo stato vero; il testo di prima è conservato lì.
2. **Condizione degli avvisi ribaltata e ancora scritta.** Il testo
   del passo 19 ripete "avvisi in produzione solo con il filtro e il
   'non lo trovo'" (`docs/roadmap.md:181-185`) con la nota dopo
   (`:186-187`); la coda non annota il ribaltamento
   (`docs/coda.md:881`, `:2205-2207`).
3. **robots.txt. Risolta il 05/12/2026.** Lo scarico dei PDF anche se
   il robots.txt li vieta (CLAUDE.md, decisione del 19/11) era contro
   "nessun aggiramento di `robots.txt`" (roadmap) e "si rispetta sempre"
   (README). Ora la stessa regola, decisa da chi mantiene il progetto, è
   in `CLAUDE.md:134-153`, `docs/roadmap.md:350-354` e `:432-449`,
   `README.md:158-163`; la nota storica in `docs/coda.md:791-796`.
   Resta da fare la colonna per chi autorizza un'eccezione
   (`docs/modifiche-in-attesa.md`, riga 76).
4. **Fonti nel README.** "116 bandi da 7 fonti" (`README.md:21`) contro
   una tabella di 6 righe (`README.md:131-138`) e "Sei fonti"
   (`README.md:677`); `fonti.csv` ne ha 7.
5. **Documenti nel README.** "5 avvisi e studi in PDF" e ingestione su
   entrambi gli archivi (`README.md:21`, `:333`) contro 17 PDF e 871
   frammenti (`docs/roadmap.md:179-180`) e avvisi solo in `chunk_motore`
   (`CLAUDE.md:163-167`).
6. **Router nel README.** "Il router decide a maggioranza"
   (`README.md:795-796`) contro la decisione del 18/11
   (`docs/roadmap.md:366-367`).
7. **Misure nel README.** La regressione del 16/11 come misura corrente
   (`README.md:777-784`) contro "non corrisponde più all'archivio"
   (`docs/roadmap.md:51-54`).
8. **Baseline.** "Resta l'unico riferimento" (`docs/roadmap.md:51-54`)
   contro "non è confrontabile" (`docs/piano-19e.md:2394-2398`).
9. **Lotto 4.** "Resta chiuso fino alla verifica finale … mai viste"
   (`docs/piano-insieme-prova.md:21-22`) contro "è la verifica finale a
   freddo prima della demo", già fatta il 15-16/11
   (`docs/piano-insieme-prova.md:96`); il 02/12 è richiuso come "riserva
   di domande mai viste" (`docs/piano-19e.md:2377-2379`).
10. **Nuova baseline e lotto 4.** "Tre registrazioni delle 55 domande"
    (`docs/roadmap.md:155-156`) contro lotto 4 chiuso e regressione sui
    lotti 1-3 (`docs/piano-19e.md:2375-2380`): non è detto se la nuova
    baseline comprenda il lotto 4.
11. **Spazio di `chunk_motore`.** "Circa 2,5-5 MB"
    (`docs/piano-fermata-5.md:355`) contro "circa 45 MB"
    (`docs/piano-fermata-5.md:592-594`).
12. **I +150 MB.** Di catena, librerie e sessioni
    (`docs/prova-memoria.md:780-782`) contro "del motore"
    (`docs/piano-tappa-7.md:416-417`).
13. **Le 226 risposte.** 40 del 19e, 182 dei lotti, 4 della sospensione
    (`docs/fatto.md:876-878`) contro lotti, regressione del 16/11 e
    misura del 25/11 (`docs/controllo-istruzioni-codice.md:117-120`).
14. **Costo dei vicini.** "Circa un centesimo" (`docs/coda.md:1342-1343`),
    "0,6 centesimi" (`:3936`), "0,0097 $" (`:5459`).
15. **Limite di memoria di Streamlit.** 690 MB (`docs/coda.md:1188`)
    contro 3072 MB letti dal contenitore (`docs/coda.md:4683`;
    `docs/prova-memoria.md:710-743`); la riga 1184 non è corretta.
16. **Concedenti.** "Proposta, non ancora nel codice"
    (`docs/concedenti-incentivi.md:3`) contro "la tabella dei concedenti
    approvata" (`src/estrazione/incentivi.py:105`).
17. **Bandi di Incentivi Italia.** 54 (`docs/piano-fonti-burt-ministeri.md:330`,
    18/11) contro 49 (`README.md:134` e `bandi.csv`); la differenza sono
    i 5 doppioni del 13/11 (`README.md:154`).
18. **Secrets dell'app di prova.** Consigliato un utente di sola lettura
    per `DATABASE_URL` (`docs/piano-fermata-5.md:402-403`) contro "gli
    stessi tre secrets della demo" (`docs/piano-fermata-5.md:285-286`);
    non è detto se `HF_TOKEN` sia tra i tre (`docs/roadmap.md:330-332`).
19. **Commenti del codice superati.** "Postgres no" per i vicini e
    "l'archivio Postgres del motore non c'è ancora" (`src/config.py:69-70`,
    `src/chains/rag.py:569-571`, `app/app.py:149-152`) contro
    `ArchivioPostgres` (`src/motore.py:546`), con cui i vicini funzionano.
20. **`prova_insieme` e l'app di prova.** "Il recupero come in
    `carica_catena`" (`scripts/diagnostica/prova_insieme.py:739-756`)
    contro il motore su `chunk_motore` dell'app di prova
    (`app/app.py:163-166`): su `main` coincidono, sul ramo no.
21. **Giri della tappa 7. Risolta il 10/12/2026.** 2
    (`docs/piano-19e.md:452`) contro 3 (`docs/piano-tappa-7.md:45`).
    Superata dal tetto di 4 giri (decisione 5 del 07/12/2026,
    `docs/piano-tappa-7.md:20-21`); la tappa si è chiusa con 4 giri su 4
    (`docs/piano-tappa-7.md`, sezione 12).
22. **Difetti del 14/11 chiusi ma non segnati.** Voce 17
    (`docs/coda.md:158`) corretta il 25/11 (`docs/coda.md:4124-4125`);
    voce 18 (`:163`) corretta a `:4128-4129`.
23. **Apistici.** Scadenza della B4 al 21/05/2027 "non in archivio"
    (`docs/coda.md:3006-3011`) contro "gli apistici chiudono il
    04/12/2026" (`docs/coda.md:5843`).
24. **Revisione esterna non marcata in testa.** `CLAUDE.md:117-120`
    vuole la dicitura in testa; `docs/revisione-prompt-2026-11-18.md`
    la ha alla riga 6, senza "verificato a mano il".
25. **"54 bandi aperti".** `docs/roadmap.md:90` (dalla regola delle
    misure del 18/11) contro 55 ricalcolati oggi dai CSV alla stessa data
    2026-11-16: l'archivio è cresciuto dopo il 18/11 (tre bandi del
    24/11, `docs/coda.md:619-624`), ma non l'ho verificato.
26. **Data dell'indice.** "Indice, 03/12/2026"
    (`docs/modifiche-in-attesa.md:1`) contro aggiunte del 05/12
    (`docs/modifiche-in-attesa.md:44-46`).
27. **Una domanda del lotto 4 nel README. Risolta in parte il
    05/12/2026; per C19, P04 e A04 il 06/12/2026** (testi sostituiti da
    "[testo omesso: domanda del lotto 4]"; le parole sparse citate qui
    sotto non sono state toccate; il lotto 4 non vale più come prova su
    domande mai viste, sezione 6). Il testo di C02 era nel README (dal commit `83bad92`) e
    in `docs/piano-correzioni-lotto1.md` (dal `715b411`); ora è "[testo
    omesso: domanda del lotto 4]" (`README.md:696-697`;
    `docs/piano-correzioni-lotto1.md:2062-2069`) e resta nella storia di
    git. Restano tra virgolette, in attesa di decisione, i testi di C19,
    P04 e A04 (`docs/piano-correzioni-lotto1.md:1466`, `:1649`, `:1691`)
    e parole sparse (`:1726`; `docs/revisione-prompt-2026-11-18.md:148`).

Altre contraddizioni, interne alla coda e già elencate:
`docs/modifiche-in-attesa.md:142-210`.

## 10. Che cosa non ho letto o non ho potuto stabilire

- **Non aperti, per regola**: il lotto 4, le 24 domande chiuse della
  fermata 4, le 20 domande sulle spese, le domande della metà di
  controllo e i file delle impronte, i file `faq_*.txt` e le sezioni FAQ,
  `chiave_ab.json`, ogni file di `..\dati-grezzi\` che può contenere nomi
  o contatti. Di `..\dati-grezzi\` ho guardato solo cartelle e nomi; non
  ho aperto nessun file di esito, quindi i numeri delle misure vengono
  tutti dai documenti.
- **Lettura parziale**: `docs/piano-fonti.md` letto per testa, esiti e
  decisioni, senza alcuni paragrafi di dettaglio delle tappe 3-5. I
  documenti lunghi li hanno letti per intero agenti di lettura; i numeri
  riportati qui li ho controllati sulla riga citata.
- **Non stabilito**:
  - ~~se i riquadri "Da approvare" delle misure 1, 3 e 4 della fermata 5
    siano approvati, e se l'elenco delle 20 domande della misura 4 sia
    scritto (`docs/piano-fermata-5.md:519-573`);~~ stabilito il
    06/12/2026: approvati da chi mantiene il progetto il 05/12/2026,
    prima delle misure; l'elenco è stato scritto prima e usato il 06/12
    (`docs/piano-fermata-5.md`, sezioni 0.4 e 5);
  - la data del via per misurare la metà di controllo nella misura 2;
  - quali siano i tre secrets dell'app di prova;
  - lo stato vero dei bandi con le finestre e i sospesi: il conteggio
    della sezione 2 usa solo la scadenza;
  - perché "54 bandi aperti" della roadmap non coincida con i 55 di oggi
    alla stessa data (punto 25);
  - a che cosa servano `prova/misura_G5.zip`, `prova/regressione.zip`,
    `prova/regressione2.zip` e `prova/pagina_app/`: nessun documento li
    cita;
  - il contenuto del ramo `prova-memoria` (esiste in locale e su GitHub).

---

## Appendice A. `..\dati-grezzi\`, primo e secondo livello

Contenuto dedotto dai nomi dei file e dai documenti; nessun file
aperto. "Usata da" = script o modulo che legge o scrive.

| Cartella | Che cosa | Usata da | Citata in |
|---|---|---|---|
| `archivi/2026-11-24_e26e2e30/` | copia congelata dei CSV e `origine.txt` | nessuno (copia a mano) | `docs/piano-insieme-prova.md:155` |
| `avvisi/2026-11-19/`, `2026-11-20/` | `elenco.csv`, `richieste.csv`, PDF per bando, pagine, robots | scrive `scripts/ingestione/elenco_pdf_bandi.py`; leggono `registra_avvisi.py`, `carica_avvisi.py`, `controlla_valore_prova.py` | `docs/controllo-dati-contro-avvisi.md:106` |
| `backup/` (file sciolti) | copie di `comune.sqlite` del 13-24/11 prima delle correzioni | `src/estrazione/doppioni.py:139` | `docs/fatto.md:383` |
| `backup/2026-12-04/` | copia della tabella `chunk` | `scripts/ingestione/archivio_postgres.py` (`--copia-chunk`) | `docs/piano-fermata-5.md:257-258` |
| `backup/chroma-2026-11-20-*` | due copie di Chroma, prima degli avvisi e prima del decreto | nessuno | `docs/fatto.md:465-466` |
| `contatti/` | prova dei contatti del 13/11 | nessuno | `docs/fatto.md:81` |
| `diagnosi/` | `diagnosi.csv` e `rapporto.md` del 18/11; CSV del 03/12 | `scripts/diagnostica/diagnosi_attese.py:88`; `controlla_valore_prova.py` | `docs/controllo-valore-nella-prova.md:192` |
| `elenchi/2026-11-24/` | elenchi dei bandi aperti della Regione | `scopri_bandi.py`, `estrai_nuovi.py` | `docs/fatto.md:372` |
| `estrazioni/` | JSON grezzi dell'estrattore | scrive `src/estrazione/grezzi.py`; legge `controlla_valore_prova.py` | `docs/controllo-valore-nella-prova.md:32` |
| `etichette/2026-11-18_*` | cinque generazioni delle schede; valida `_152225` | `scripts/diagnostica/schede_etichette.py:82` | `docs/roadmap.md:141` |
| `incentivi-italia/2026-11-12/` | file open data e scheda dei metadati | `importa_incentivi.py` e `crea_testo_ricerca.py` con `--file` | `docs/piano-fonti.md:718` |
| `incontro-2026-12-04/` | un file di ricognizione | nessuno | non citata; l'incontro in `docs/coda.md:5895` |
| `manuali/2026-11-19/`, `2026-11-24/` | testi di bandi salvati a mano, FAQ | `scripts/manutenzione/correggi_da_testo.py` | `docs/coda.md:3888-3890` |
| `ricerche/2026-11-24/`, `2026-11-25/` | rapporti di ricerca esterni | nessuno | `docs/coda.md:3731` |
| `scansioni/2026-11-23/`, `2026-11-24/` | pagine, elenchi, robots, registri, ricognizioni | `src/estrazione/elenco.py`, `scripts/ingestione/ricognizione.py`, `estrai_nuovi.py` | `docs/coda.md:488` |
| `prova/19d/` | misure del recupero per variante, contesti per frammento | `scripts/diagnostica/misura_recupero_avvisi.py`, `genera_contesti.py`, `scripts/ingestione/esporta_contesti.py` | `docs/coda.md:892` |
| `prova/19e/` | fermate 1-5, regressione della versione 1, risposte, domande sulle spese; script di lavoro fuori dal repository | `scripts/diagnostica/impronte_ordini.py` (solo `fermata-5`) | `docs/piano-19e.md`, `docs/piano-fermata-5.md:203` |
| `prova/lotto_1` … `lotto_4/` | registrazioni dell'insieme di prova | `scripts/diagnostica/prova_insieme.py` | `docs/piano-correzioni-lotto1.md:465` |
| `prova/citazioni/`, `verificatore/` | misure delle citazioni e del verificatore (25/11) | nessuno | `docs/coda.md:4051`, `:4093` |
| `prova/inventario/` | inventario delle scritture, copia di Chroma | nessuno | `docs/coda.md:3422` |
| `prova/memoria/` | registri della prova di memoria | nessuno | `docs/prova-memoria.md:280` |
| `prova/parole-ricerca/`, `risposte-vere/` | strade per le parole comuni; 20 domande vere del 25/11 | nessuno | `docs/coda.md:4497`, `:5322` |
| `prova/sospensione/`, `tappa-6a/` | risposte prima e dopo la sospensione; misura della tappa 6a | nessuno | `docs/fatto.md:850`, `:975` |
| `prova/pagina_app/` | testi della pagina, 25/11 | nessuno | non citata |
| `prova/` (file sciolti) | domande dell'insieme, `lotti.json`, fogli e divisioni dei fatti con impronte, tre zip | `prova_insieme.py`, `misura_recupero_avvisi.py`, `controlla_fatti.py` | `docs/piano-insieme-prova.md:10`, `:506-510` |
| radice (file sciolti) | caso F01, due fogli dei fatti del 20/11, un registro di Streamlit del 14/11 | `misura_recupero_avvisi.py` (fogli) | `docs/coda.md:2604`; `docs/piano-insieme-prova.md:413` |

Nessun percorso assoluto nel repository: `git grep` sul nome della
cartella utente non trova righe.

## Appendice B. Script

"Scrive" dice dove; "modello" e "rete" se li usa. Ogni comando che
scrive SQLite riesporta i CSV con `aggiorna_csv`.

**`scripts/tutorial/`**: `step0_hello` (modello, 1 chiamata);
`step1_ingest` (scrive Chroma); `step1_query` (legge Chroma);
`step2_chiedi`, `step3_verifica`, `step4_prova_router` (modello);
`step4_crea_db` (crea SQLite dai CSV); `step4_prova_query` (legge SQLite).

**`scripts/interrogazione/`**: `cerca`, `cerca_ibrido`, `db_mostra`,
`grep_chunk`: sonde in sola lettura su Chroma e SQLite.

**`scripts/ingestione/`**

| Script | A che cosa serve | Scrive |
|---|---|---|
| `ingest_tutti` | PDF di `data/raw` nei due archivi | Chroma e Postgres `chunk` (senza togliere doppioni) |
| `elenco_pdf_bandi` | trova e scarica i PDF degli avvisi (19b) | rete; `..\dati-grezzi\avvisi\` |
| `registra_avvisi` | registro dei PDF da più cartelle; `--controlla` | `data/processed/documenti_bandi.csv` |
| `carica_avvisi` | carica in Chroma i PDF "frammenti" | Chroma |
| `esporta_contesti` | file dei contesti; `--scrivi` | `data/db/contesti_avvisi.jsonl` |
| `archivio_postgres` | `--stato`, `--copia-chunk`, `--scrivi`, `--controlla`, `--togli` | `chunk_motore` (mai `chunk`); copia in `..\dati-grezzi\backup\` |
| `scopri_bandi` | confronta gli elenchi delle fonti con l'archivio | rete; `..\dati-grezzi\elenchi\` |
| `estrai_bando` | estrae un bando e lo salva dopo conferma | rete, modello; SQLite e CSV |
| `estrai_nuovi` | estrae in serie i bandi nuovi | rete, modello; SQLite e CSV |
| `estrai_incentivi` | pagine di Incentivi Italia per gli enti pubblici | rete, modello; SQLite e CSV |
| `importa_incentivi` | importa il catalogo open data | SQLite e CSV; `--prova` usa la rete |
| `ricognizione` | scadenze delle voci del Portale, senza modello | rete; `..\dati-grezzi\scansioni\` |

**`scripts/manutenzione/`**: `tieni_sveglio` (lettura su Postgres, dal
workflow di GitHub); `crea_testo_ricerca` (scrive `testo_ricerca.csv`);
`correggi_da_testo`, `togli_doppioni` (SQLite e CSV); `carica_istat`
(rete con `--scarica`; SQLite e CSV); `aggiungi_contatti`,
`riclassifica_bandi` (rete; il secondo anche modello; SQLite e CSV).
Script una tantum, già lanciati, che scrivono SQLite e CSV:
`applica_regole_verifica`, `correggi_atti` (rete),
`correggi_doppioni_tenuti`, `importi_missione_comune` (rete),
`inserisci_finestre`, `segna_non_bandi`, `svuota_contributo_garanzia`,
`togli_bandi_incentivi`; e due migrazioni che scrivono i CSV
direttamente: `migra_beneficiari`, `migra_fonti`.

**`scripts/diagnostica/`**

| Script | A che cosa serve | Scrive |
|---|---|---|
| `misura_recupero_avvisi` | misura del 19d, congelata, riferimento del motore | `..\dati-grezzi\prova\19d\` |
| `genera_contesti` | contesti per frammento | modello `claude-haiku-5-5`; `..\dati-grezzi\prova\19d\contesto\` |
| `impronte_ordini` | impronte degli ordini dal PC (misura 2) | legge Postgres; `--prepara` scrive solo in `..\dati-grezzi\` |
| `prova_insieme` | insieme di prova: lotti, registrazioni | modello; `..\dati-grezzi\prova\lotto_N\` |
| `controlla_fatti` | foglio dei fatti contro i PDF | `..\dati-grezzi\prova\` |
| `controlla_valore_prova` | il valore estratto compare nella sua prova | CSV solo con `--csv` |
| `diagnosi_attese` | dove si perde un bando atteso | `..\dati-grezzi\diagnosi\` |
| `schede_etichette` | schede di etichettatura | `..\dati-grezzi\etichette\` |
| `confronta_recupero` | risposte con Chroma e con Postgres | modello |
| `prova_recupero`, `ispeziona_pdf` | posizione dei frammenti attesi; ispezione dei PDF | niente |

## Appendice C. Interruttori e parametri (`src/config.py`)

| Nome | `main` | ramo di prova | Riga |
|---|---|---|---|
| `SPOSTAMENTI_VICINI` | `()` | `(-1, 1)` | `:71` |
| `ORDINE_C_LR` | False | True | `:80` |
| `CANDIDATI_RIORDINO` | 30 | 30 | `:81` |
| `TABELLA_MOTORE` | `"chunk_motore"` | uguale | `:91` |
| `MOTORE_SU_POSTGRES` | False | True | `:96` |
| `AVVISO_PROTOTIPO` | False | True | `:99` |
| `DIAGNOSI_ONLINE` | False | True | `:103` |
| `PROVA_ORDINI` | False | False: acceso da `570b6fb`, spento da `6ec86f6` dopo la misura 2 (corretto il 09/12/2026, `docs/piano-docker.md`) | `:107` |
| `FILTRO_PER_BANDO` | False | True | `:121` |
| `FILTRO_SUI_GEMELLI` | False | False | `:129` |
| `SELEZIONE_BANDI` | False | False: nel codice da `e1be4e6` (tappa 7, giro 1); sul ramo arriva con l'unione di `main` (in locale dal 09/12/2026, `docs/piano-docker.md`, giro 2) e resta spento finché non lo si accende sullo spazio nuovo; (10/12/2026) True sul ramo, acceso con `d2eab70` | `:136` |
| `SALVA_DOMANDE` | False | (10/12/2026) True: nel codice da `9f9dd25` (passo 20, giro 1); sul ramo con la quarta unione di `main` (`008c1f9`), acceso con `333df23` | `:148` |
| `SOGLIA_GEMELLI` | 7/10 | uguale | `:157` |
| `ACCORCIA_CITAZIONI` | True | True | `:163` |
| `RIPIEGO_ANCHE_CON_SCADUTI` | True | True | `:169` |
| `MODELLO_RIORDINO`, revisioni | osiria L12, revisioni fissate | uguali | `:112-114` |

Righe di `SELEZIONE_BANDI` e delle tre seguenti corrette il 09/12/2026
(giro 2 del piano Docker): la tappa 7 aveva aggiunto l'interruttore e
spostato le righe sotto. Righe di `SOGLIA_GEMELLI` e delle due seguenti
corrette il 10/12/2026 (prima `:134`, `:140`, `:146`): il passo 20 ha
aggiunto `SALVA_DOMANDE` e `NOTA_MASSIMA` e spostato le righe sotto.
Diversi da `main` sul ramo, al 10/12/2026: otto (`SPOSTAMENTI_VICINI`,
`ORDINE_C_LR`, `MOTORE_SU_POSTGRES`, `AVVISO_PROTOTIPO`,
`DIAGNOSI_ONLINE`, `FILTRO_PER_BANDO`, `SELEZIONE_BANDI`,
`SALVA_DOMANDE`).

(10/12/2026) Righe della tabella spostate di 10 o 13 dal giro F1
(`docs/piano-verso-la-demo.md`, parte F): in testa al file la lettura di
`RAG_PROFILO`, e `SPOSTAMENTI_VICINI`-`SALVA_DOMANDE` sotto il commento
aggiornato della fermata 5. **Profili degli interruttori**
(`src/config.py:174-280`): una sola variabile d'ambiente, `RAG_PROFILO`,
letta prima di `load_dotenv` (un `.env` non la sceglie), sceglie un
profilo da `PROFILI`; senza variabile, o con un valore che non è
esattamente un nome di profilo, valgono i valori della colonna `main` (con
una riga "profilo non riconosciuto" nel registro, senza il valore). I
profili cambiano nove interruttori (`INTERRUTTORI_DEI_PROFILI`): gli otto
diversi sul ramo più `PROVA_ORDINI`.

| Nome | profilo `prova` | profilo `ufficiale` |
|---|---|---|
| `ORDINE_C_LR`, `MOTORE_SU_POSTGRES`, `FILTRO_PER_BANDO`, `AVVISO_PROTOTIPO`, `SELEZIONE_BANDI`, `SALVA_DOMANDE` | True | True |
| `SPOSTAMENTI_VICINI` | `(-1, 1)` | `(-1, 1)` |
| `DIAGNOSI_ONLINE` | True | False (sola prova) |
| `PROVA_ORDINI` | False | False (sola prova; per la misura degli ordini un profilo apposta, con un commit) |

Il profilo `prova` ha, uno per uno, i valori della colonna "ramo di
prova" (controllato da `tests/test_profili.py`). Con un profilo
riconosciuto, all'avvio una riga nel registro con il nome e i nove
valori; il nome va nelle versioni di ogni riga del registro delle
domande (`profilo`, `src/registro_domande.py`, `configurazione`).

Variabili d'ambiente: `ANTHROPIC_API_KEY`, `MODEL_NAME`, `USA_POSTGRES`,
`DATABASE_URL`, `HF_TOKEN` (nomi soltanto; i valori stanno nei secrets).
(10/12/2026) Giro F1: `RAG_PROFILO` (valori `prova`, `ufficiale`; nei
secrets dell'app di prova, mai in quelli della demo; in Docker la passa
`docker/compose.yaml`).
(10/12/2026) Passo 20: `DATABASE_URL_DOMANDE` (utente dell'app, solo
scrittura nel registro; nei secrets dell'app di prova),
`DATABASE_URL_LETTURA` (utente di sola lettura, per
`scripts/diagnostica/esporta_domande.py`; solo sul PC), `COMMIT_APP`
(facoltativa).
Proposti e non nel codice: `RISPOSTA_A_SCHEMA`
(`docs/piano-risposta-a-schema.md:341`).

## Appendice D. Dove stanno le voci citate per numero nella coda

- "Voce N dei Difetti del 14/11" (1-18): `docs/coda.md:18-165`.
- "Voce N dei Prossimi passi" (1-11): `docs/coda.md:378-2503`.
- "Passo 19d, punto N" (1-13): `docs/coda.md:896-1548`; le voci 1-21 del
  punto 13 da `:1556` a `:2263` (la 19, regola di conferma, a `:2046`;
  la 20, apertura del controllo, a `:2170`; la 21 a `:2263`).
- Rimedi 1-5 del 19e: `docs/coda.md:1366-1399`.
- Priorità dopo il riscontro del 18/11 e "Ordine dei passi proposto,
  superato": `docs/coda.md:2830-2939`.
- Fermate in coda: fermata 1 `:4944`; fermata 2 `:5120-5435`; fermata 4
  `:5473`; incontro del 04/12 `:5889`; parcheggio `:5930`.
