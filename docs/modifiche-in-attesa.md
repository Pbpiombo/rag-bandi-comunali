# Modifiche in attesa (indice, 03/12/2026)

Tutte le modifiche pensate per migliorare risposte e app e non ancora
fatte, con il punto dell'ordine di lavoro del 03/12/2026
(`docs/roadmap.md`, "Ordine dei passi"): **1** fermata 5 su app di
prova; **2** tappa 7, selezione dei bandi; **3** passo 20 minimo; **4**
una sola lettura dell'insieme e consegna al consulente pilota; **5**
risposta sì o no a schema, le 24 domande chiuse, poi i dati; **P**
parcheggio (nell'ordine relativo di prima, dopo il punto 5).

Regola c del 03/12/2026: un'idea nuova va in `docs/coda.md` e qui, non
in un giro, finché il passo in corso non è chiuso. Il dettaglio sta solo
nella fonte; qui una riga. Le voci di `docs/coda.md` si citano per
sezione e posizione ("voce 3" è il terzo punto della sezione), non per
riga. Fonti lette per intero: `docs/coda.md`, la roadmap e le parti dei
documenti del 03/12 che propongono modifiche. Righe raggruppate (una
riga, più modifiche vicine) dove la fonte stessa le tratta insieme.

Tipo: C codice, D dati, I istruzioni (prompt), U interfaccia; M misura
che prepara una decisione.

## Punto 1. Fermata 5

(07/12/2026) Fermata 5 chiusa con un limite dichiarato
(`piano-fermata-5.md`, sezione 0.4). Le righe qui sotto restano come
erano scritte.

| # | Che cosa | Difetto misurato | Dove | Tipo |
|---|---|---|---|---|
| 1 | Tabella separata `chunk_motore` copiata dal Chroma e motore in memoria letto da Postgres (`ArchivioPostgres`) | nessuno misurato; rischio tecnico (prova di memoria: `TypeError` sui vettori) | `piano-fermata-5.md` §1-2; `piano-19e.md`, tappa 5 | C |
| 2 | Ordine c-LR, filtro per bando e vicini accesi sull'app di prova | 77 su 98 (19d); 115 contro 109 fatti (fermata 2); vicini V1 8 su 10 | `piano-19e.md`, correzione a, punti 3-5 | C |
| 3 | Riga fissa di avviso: "prototipo: verifica sulla pagina del bando" | nessuno misurato | `piano-fermata-5.md` §3; `coda.md`, "Voci che stavano solo nei piani", voce 2 (dal 03/12/2026); fatta nel giro 5.1 dietro `AVVISO_PROTOTIPO` | U |
| 4 | Riga di diagnosi (avvio, domande dall'avvio, tempo del recupero, memoria massima) | nessuno misurato; serve alle misure 3 e 4 | `piano-fermata-5.md` §2 e §5 | U, C |
| 5 | Memoria dell'app vera, non della pagina di prova | +150 MB stimati, mai misurati | `coda.md`, "Prova di memoria", voce 7; "Fermata 1", voce 16 | M |
| 6 | Riordino in lotti più piccoli, solo se la misura 4 non passa | primo riordino +370-390 MB | `prova-memoria.md` §12, promemoria 3 | C |
| 7 | `HF_TOKEN` nei secrets | nessuno misurato | roadmap, "Riempitivi e passi manuali" | C |

## Punto 2. Tappa 7

| # | Che cosa | Difetto misurato | Dove | Tipo |
|---|---|---|---|---|
| 8 | Selezione dei bandi da parte dell'utente; filtro sul bando scelto; scelta tra gemelli; "quale bando?" per le domande ambigue | n 3 (dato del gemello) e n 1 assegnati alla tappa 7; gemelli 39 contro 44 sul controllo | `piano-19e.md`, tappa 7; `coda.md`, "Domanda vaga", voci 3-4; "Passo 19d", punto 7 | U, C |
| 9 | Domanda vaga: tre voci (chi, cosa, quale bando), consiglio su come farla, non un rifiuto. (10/12/2026) Piano scritto (`piano-tre-voci.md`) e **rimandato** dopo la prova a secco (4 su 43 con zero voci, nessuna cerca bandi); si riapre con le domande vere del registro | 455 frammenti giusti su 1.101 senza il bando, 820 su 983 con il bando | `coda.md`, "Domanda vaga", voci 1, 2, 7, 8 | I, C |
| 10 | "Questo bando no" quando il filtro è giusto ma l'utente cerca altro | V19 | `coda.md`, "Fermata 2, chiusura", voce 5 | U |
| 11 | Filtro sui gemelli riacceso, con la scelta dell'utente | 39 contro 44 | `coda.md`, "Fermata 2, gemelli", voci 1-4 | C |
| 88 | Tappa 7: "EU" non in grassetto nel titolo del Pmi EU-Blending (le parole proprie lo considerano simile a "euro") | visto nel giro 2, nessuna misura | `coda.md`, "Tappa 7, giro 3 (09/12/2026)", voce 1 | U |
| 89 | Tappa 7: gestione degli errori del servizio scritta due volte in `app/app.py`, da unire a fine tappa | nessuno misurato | `coda.md`, "Tappa 7, giro 3 (09/12/2026)", voce 2 | C |
| 90 | Tappa 7: rimandi vecchi in `mappa-del-progetto.md` (contraddizione 21 superata, numeri di riga della sezione 1.2), da sistemare alla chiusura della tappa. (10/12/2026) **Fatta**: contraddizione 21 segnata come risolta, numeri di riga della sezione 1.2 rifatti sul commit `2e9ffdc` | nessuno misurato | `coda.md`, "Tappa 7, giro 3 (09/12/2026)", voce 3 | documenti |
| 12 | Apistici: l'app chiede quale azione | 4 mancati su 11 | `coda.md`, "Passo 19d", punto 7 | U |

(05/12/2026) Piano della tappa 7, PROPOSTA da approvare:
`docs/piano-tappa-7.md`. Copre le righe 8 e 11; la 9 resta fuori (passo
25), la 10 e la 12 restano in attesa (decisione D9 e sezione 0 del piano).
(09/12/2026) Piano approvato il 05/12 e il 07/12/2026. Giri 1 e 2 su 4
fatti: la fetta A (scelta tra candidati, parte della riga 8) è nel
codice, spenta su `main`; il giro 3 è la fetta B (piano, sezione 12).

## Punto 3. Passo 20 minimo

| # | Che cosa | Difetto misurato | Dove | Tipo |
|---|---|---|---|---|
| 13 | Salvataggio di tutte le domande, con identificativo, su Supabase. La tabella delle domande degli utenti va creata con la protezione per righe (row level security) accesa (decisione del 03/12/2026, `piano-fermata-5.md`, sezione 0, punto 11) | nessuno misurato | `coda.md`, "Tasto di segnalazione", voci del 03/12 | C |
| 14 | Due tasti: "segnala un errore", "ha risposto alla tua domanda?" | nessuno misurato | stessa voce, 28/11 e 30/11; roadmap, passo 20 | U |
| 15 | Riga sempre visibile su che cosa si salva e di non scrivere dati personali | nessuno misurato | stessa voce, 19/11; `coda.md`, "In coda", voce 4 | U |

(10/12/2026) Piano del passo 20 approvato: `docs/piano-passo-20.md`. Giro
1 di 4 fatto: righe 13-15 nel codice, spente su `main`
(`SALVA_DOMANDE = False`); tabelle su Postgres e accensione nei giri 2 e 3.
(10/12/2026) Giri 2 e 3 fatti: righe 13-15 accese sull'app di prova (ramo
`prova-fermata-5`), spente su `main`.

| # | Che cosa | Difetto misurato | Dove | Tipo |
|---|---|---|---|---|
| 102 | Passo 20: spazio del database da ricontrollare ogni mese, insieme alla cancellazione della conservazione (D9) | 33 MB su 500 prima dell'accensione; una riga di `domande` circa 63 kB | `coda.md`, "Passo 20, giro 3 (10/12/2026)", voce 1 | D |
| 103 | Passo 20: connessione del registro tenuta aperta per sessione, solo se il tempo di scrittura dal cloud risulterà un problema | dal PC 0,73 s con connessione nuova, 0,26 s con connessione aperta; dal cloud non misurato | `coda.md`, "Passo 20, giro 3 (10/12/2026)", voce 2 | C |
| 104 | Passo 20: `scripts/diagnostica/stato_registro.py` non si fa nel repository; il controllo dei permessi (C5) resta fuori, scrive righe finte e si lancia a mano. Da riaprire se servirà un controllo ripetibile (dopo una modifica dei permessi o prima del pilota) | nessuno misurato; C5 passata il 10/12 con lo script fuori dal repository | `coda.md`, "Passo 20, giro 2 (10/12/2026)", voce 1 | C |

## Verso la demo (proposta del 10/12/2026)

Righe del piano `docs/piano-verso-la-demo.md`, PROPOSTA da approvare;
l'ordine proposto è in `docs/roadmap.md`, "Ordine dei passi".
(10/12/2026) Piano approvato (V1-V17); piano del carico in A.9, da
approvare (V18-V26).

| # | Che cosa | Difetto misurato | Dove | Tipo |
|---|---|---|---|---|
| 105 | Avvisi dei 20 file dei bandi aperti nell'app di prova, con il taglio di oggi (cade la decisione 6 del 25/11 per i bandi aperti): scarico, controllo, carico, contesti, `chunk_motore` rifatta, rimisura | 35 bandi aperti senza avviso al 10/12; 21 con un PDF che sembra l'avviso | `piano-verso-la-demo.md`, parte A; `candidati-pdf-aperti.md`; `coda.md`, "Verso la demo (10/12/2026)", voce 2 | D, C |
| 106 | Corpo di prova piccolo con 15 bandi scaduti, fuori dal repository, "come se aperti" con la data nel passato; pagina HTML per il controllo a mano | nessuno misurato | `piano-verso-la-demo.md`, parte B; `coda.md`, "Verso la demo (10/12/2026)", voci 3 e 7 | D, M |
| 107 | Registro come insieme di prova: riverifica (C8), rigioco delle domande salvate, un terzo delle righe di controllo, lettura settimanale, messaggio a chi prova la demo | nessuno misurato | `piano-verso-la-demo.md`, parte C; `coda.md`, "Verso la demo (10/12/2026)", voce 4 | M, C |
| 108 | Materiale di un ente esterno, se arriva: formati, cartella fuori dal repository, regole sui dati personali, domande da chiarire prima | nessuno misurato | `piano-verso-la-demo.md`, parte D; `coda.md`, "Verso la demo (10/12/2026)", voce 5 | D |
| 109 | Prima di dare la demo a più persone: ospitalità, accesso, parere sulla privacy, fonti per i comuni, qualità visibile al primo uso (elenco, non progetto) | nessuno misurato per più persone | `piano-verso-la-demo.md`, parte E | M |
| 110 | Un'app sola dal server: `main` con gli interruttori ufficiali accesi, fine del ramo di prova, demo su Streamlit congelata e poi pagina di rimando (legata alla riga 94). (10/12/2026) Giro F1 fatto prima del server: profilo unico `RAG_PROFILO` (`prova`, `ufficiale`) in `src/config.py`; l'app di prova resta pubblicata dal ramo `prova-fermata-5`, copia di `main` con `RAG_PROFILO = "prova"` nei secrets, aggiornata unendo `main` nel ramo (Streamlit non cambia il ramo di un'app esistente senza cancellarla); la demo resta su `main` senza profilo (V17 rimandata) | otto interruttori diversi tra `main` e il ramo, unioni a mano a ogni giro | `piano-verso-la-demo.md`, parte F e F.7; `coda.md`, "Verso la demo (10/12/2026)", voce 6 | C |
| 111 | `registra_avvisi` rifiuta da sé un file di una pagina senza sezioni (segnaposto di un allegato oscurato) | lotto 1 del 10/12: 1 file su 14 (Decreto 25139/2024, Allegato A, 773 byte, 0 sezioni) | `coda.md`, "Un'app sola, giro F1 (10/12/2026)", voce 1; `piano-verso-la-demo.md`, A.8 | C |
| 112 | Aggiornamento periodico dei bandi: nuovi, cambiati (decreti di modifica, proroghe), documenti spariti o sostituiti; carica da solo i casi sicuri, elenco dei dubbi a chi mantiene il progetto prima del carico | lotto 1 del 10/12: un allegato oscurato; righe 6 e 14 con modifiche posteriori al file | `coda.md`, "Un'app sola, giro F1 (10/12/2026)", voce 2 | C, D |
| 114 | Riga "Profilo: prova" nella barra laterale quando l'app gira con un profilo, assente senza; con il suo test; al prossimo giro di codice sulla pagina | nessuno misurato; oggi il profilo si vede solo nei log | `coda.md`, "Piano del carico (10/12/2026)", voce 1 | U |
| 115 | Avviso e modifica senza precedenza: il motore non preferisce il testo più recente, `sostituisce` del registro è vuota e non letta, il verificatore non sa se la fonte è in vigore; con l'aggiornamento periodico (legata alla riga 112) | nessuno misurato; righe 6 e 14 dello studio rimandate per questo | `coda.md`, "Piano del carico (10/12/2026)", voce 2; `piano-verso-la-demo.md`, A.9.9 | C, D |
| 116 | Regola dei numeri nel codice del controllo (`controlla_numeri` di `carica_avvisi`), al secondo carico: passa un numero con le stesse cifre e spazi in mezzo nella pagina, dentro il riferimento a un atto | carico del 10/12: 5 numeri non trovati su 771 frammenti, tutti di questo tipo | `coda.md`, "Giro A2 del carico (10/12/2026)", voce 1; `piano-verso-la-demo.md`, A.9.12 | C |
| 117 | `--chroma CARTELLA` esplicito in `carica_avvisi`, `genera_contesti`, `esporta_contesti` e nello strumento di R1, al posto di `CHROMA_DIR` cambiato nel processo da uno script esterno | nessuno misurato; il carico del giro A3 usa `nella_copia.py` fuori dal repository | `coda.md`, "Giro A3 del carico (10/12/2026)", voce 1; `piano-verso-la-demo.md`, A.9.13 | C |
| 118 | Arresto nel codice di `genera_contesti` per una richiesta sopra 100.000 token (tariffa più alta), e `costo_massimo` con un rapporto caratteri per token prudente vero | nessuno misurato; richiesta più grande del carico circa 68.700 token | `coda.md`, "Giro A3 del carico (10/12/2026)", voce 2; `piano-verso-la-demo.md`, A.9.13 | C |
| 119 | Nel controllo dei contesti (`genera_contesti`), un numero che compare nel titolo del bando è ammesso; al secondo carico | fermata 3 del giro A3: 12 scartati su 41 per un numero del titolo ("35" della riga 18, "2.0" della riga 7) | `coda.md`, "Giro A3 del carico (10/12/2026)", voce 3; `piano-verso-la-demo.md`, A.9.13 | C |
| 120 | Etichette dell'ARGOMENTO dei contesti assegnate con troppa generosità; da misurare dopo il carico | campione della fermata 4 del giro A3 (11/12): "percentuali di contributo" in 3 contesti su 25 senza percentuali nel frammento | `coda.md`, "Giro A3 del carico (10/12/2026)", voce 4; `piano-verso-la-demo.md`, A.9.13 | C |
| 121 | Numeri di articolo e sezione della riga DOVE dei contesti non verificati dal codice; da misurare dopo il carico | nessuno misurato; nel campione della fermata 4 verificati solo a mano | `coda.md`, "Giro A3 del carico (10/12/2026)", voce 5; `piano-verso-la-demo.md`, A.9.13 | C |
| 122 | Molti contesti non nominano il bando; da misurare dopo il carico | nessuno misurato; osservazione sul campione della fermata 4 (11/12) | `coda.md`, "Giro A3 del carico (10/12/2026)", voce 6; `piano-verso-la-demo.md`, A.9.13 | C |
| 123 | `esporta_contesti` conta e nomina i contesti vuoti invece di saltarli in silenzio; al secondo carico, tra le prime | fermata 5 del giro A3 (11/12): 771 frammenti, 729 con contesto, 41 scartati; il frammento 32 della riga 11 mancava dal conto senza avviso | `coda.md`, "Giro A3 del carico (10/12/2026)", voce 7; `piano-verso-la-demo.md`, A.9.13 | C |
| 124 | `genera_contesti` segna come scartata una risposta da cui non si ricava nessuna riga (oggi "fuori formato", di sola forma); al secondo carico, tra le prime, con la riga 123 | lo stesso frammento: il modello si è corretto dentro la risposta, due righe DOVE | `coda.md`, "Giro A3 del carico (10/12/2026)", voce 8; `piano-verso-la-demo.md`, A.9.13 | C |
| 125 | Aprire i fatti 45 e 72 della taratura, persi in A dopo il carico, per capire quali frammenti nuovi li hanno spinti fuori; serve alla tappa 6b (legata alla riga 47) | R1 "dopo" (11/12): A da 76 a 74 su 97, persi 45 e 72; B da 83 a 85 | `coda.md`, "Giro A3 del carico (10/12/2026)", voce 9; `piano-verso-la-demo.md`, A.9.13 | M |
| 126 | Regola di R1 da ridiscutere prima del prossimo carico: A parte da 74, senza margine sulla regola di oggi (al più 2 in meno) | R1 "dopo" (11/12): A 74, margine usato tutto | `coda.md`, "Giro A3 del carico (10/12/2026)", voce 10; `piano-verso-la-demo.md`, A.9.13 | M |
| 127 | `--tabella` in `impronte_ordini`, per R2 sulla tabella nuova prima dello scambio; al prossimo carico | nessuno misurato; oggi R2 si fa dopo lo scambio, prima del riavvio | `coda.md`, "Giro A4 del carico (11/12/2026)", voce 1; `piano-verso-la-demo.md`, A.9.14 | M |
| 128 | Messaggio finale di `--scrivi` di `archivio_postgres` superato: dice «Ora --controlla» e cita la fermata 5 del 19e; con lo scambio il passo dopo è `--proteggi`; al secondo carico | fermata 2 del giro A4 (11/12), osservato | `coda.md`, "Giro A4 del carico (11/12/2026)", voce 2; `piano-verso-la-demo.md`, A.9.14 | C |
| 129 | Conferma passata da PowerShell rifiutata (BOM in testa al testo); scrivere in CLAUDE.md come si lanciano i comandi con la conferma, o togliere `\ufeff` in `chiedi_conferma`; al secondo carico | fermata 2 del giro A4 (11/12): `--scrivi` rifiutato una volta, nessuna scrittura | `coda.md`, "Giro A4 del carico (11/12/2026)", voce 3; `piano-verso-la-demo.md`, A.9.14 | C, documenti |
| 130 | Welfare aziendale: "68/1999" non trovato dal verificatore nei frammenti; l'avviso lo scrive in altra forma o l'ha aggiunto il modello? (11/12/2026) Si chiude con la riga 145 | verifica a mano del giro A4 (11/12), una risposta | `coda.md`, "Giro A4 del carico (11/12/2026)", voce 4 | C, I |
| 131 | Memoria dell'app di prova sopra l'attesa e a scatti: misurarla su una serie lunga (dove sale e perché); nessun secondo carico su Streamlit, il prossimo con il server in uso | R5 del giro A4 (11/12): 2.223.416 kB dopo circa 20 domande, contro 1.830-1.870 MB attesi | `coda.md`, "Giro A4 del carico (11/12/2026)", voce 5; `piano-verso-la-demo.md`, A.9.14 | M |
| 132 | Due casi veri per la tappa 6b: "bovini di razza Chianina" e "apicoltore che deve comprare arnie" senza ricerca nei documenti (legata alle righe 47 e 79) | prova sull'app (11/12): recupero "-", solo `bandi_per_beneficiario`; "Chianina" nell'avviso dei riproduttori | `coda.md`, "Giro A4 del carico (11/12/2026)", voce 6 | C |
| 133 | Citazioni con intervalli di pagine larghi ("pag. 5-11") (legata alla riga 60) | verifica a mano del giro A4 (11/12), nessuna misura | `coda.md`, "Giro A4 del carico (11/12/2026)", voce 7 | U, C |
| 134 | `COMMIT_APP` scritta nell'immagine alla costruzione invece che a mano nel file dei segreti del server | nessuno misurato; senza, il commit delle righe del registro dal contenitore è vuoto | `coda.md`, "Piano Docker, giro 3 (11/12/2026)", voce 1; `piano-docker.md`, 17.3 | C |
| 135 | `docker/prova.env.esempio` senza i nomi `DATABASE_URL_DOMANDE` e `COMMIT_APP` | osservato leggendo il file (11/12) | `coda.md`, "Piano Docker, giro 3 (11/12/2026)", voce 2 | C |
| 136 | Strato sottile costruito sul server dal repository pubblico, sopra lo strato pesante caricato una volta (fine riga CRLF/LF da considerare) | nessuno misurato; con la strada B ogni cambio di codice rimanda 1,2 GB | `coda.md`, "Piano Docker, giro 3 (11/12/2026)", voce 3; `piano-docker.md`, "Soluzione migliore per il giro 3 e dopo" | C |
| 137 | Un campo delle versioni del registro che dice dove gira l'app (server o Streamlit); per il giro 3 il suffisso `+server` in `COMMIT_APP`, senza codice | nessuno misurato; oggi nessun campo distingue le righe del server (decisione G3-3) | `coda.md`, "Piano Docker, giro 3 (11/12/2026)", voce 4; `piano-docker.md`, 17.13 | C |
| 138 | Strato sottile costruito con `--provenance=false`, per un Id che si riproduce | P1-P5 del giro 3 (11/12): due costruzioni identiche, Id diversi | `coda.md`, "Piano Docker, giro 3 (11/12/2026)", voce 5; `piano-docker.md`, 17.14 | C |
| 139 | Meno candidati da riordinare (`CANDIDATI_RIORDINO`), leva principale sul tempo; da misurare, con rimisura e regola scritta prima | S4 del giro 3 sul server (11/12): mediana 6,96 s contro 4,24 su Streamlit e soglia 8 s; una domanda a 8,10 s | `coda.md`, "Giro 3 del piano Docker, esiti (11/12/2026)", voce 1; `piano-docker.md`, 17.16 | C, M |
| 140 | Domande generiche che non trovano bandi presenti (post laurea, imprese forestali, neolaureati): casi per la tappa 6b (legata alle righe 47 e 132) | 20 domande sul server (11/12), tre casi | `coda.md`, "Giro 3 del piano Docker, esiti (11/12/2026)", voce 2 | C |
| 141 | L'app non tiene conto della domanda precedente (chi chiede detto prima e poi perso) (legata alla riga 56) | 20 domande sul server (11/12), un caso | `coda.md`, "Giro 3 del piano Docker, esiti (11/12/2026)", voce 3 | C, U |
| 142 | Con un bando selezionato, una domanda generica risponde anche su bandi fuori dalla selezione (legata alla riga 92) | 20 domande sul server (11/12), un caso | `coda.md`, "Giro 3 del piano Docker, esiti (11/12/2026)", voce 4 | C |
| 143 | "Se a chiedere è il Comune, questo bando non lo ammette" anche quando chi chiede è un'impresa (legata alle righe 56 e 86) | 20 domande sul server (11/12), osservato | `coda.md`, "Giro 3 del piano Docker, esiti (11/12/2026)", voce 5 | C, I |
| 144 | Con due bandi selezionati la risposta parla al plurale ma cita un solo avviso | 20 domande sul server (11/12), un caso | `coda.md`, "Giro 3 del piano Docker, esiti (11/12/2026)", voce 6 | C, I |
| 145 | Riferimenti di legge citati come nella fonte (il modello scrive "662/1996" per "662/96"; il verificatore li segna); chiude la riga 130; tocca `ISTRUZIONI`, solo con regressione | 20 domande sul server (11/12), due esempi | `coda.md`, "Giro 3 del piano Docker, esiti (11/12/2026)", voce 7 | I |
| 146 | Date nel formato 2027-04-15 nelle risposte (legata alla riga 23) | 20 domande sul server (11/12), osservato | `coda.md`, "Giro 3 del piano Docker, esiti (11/12/2026)", voce 8 | C |
| 147 | Configurazione di nginx nel repository, con i segnaposti al posto del nome | nessuno misurato; oggi solo nel testo del piano | `coda.md`, "Accesso dall'esterno, proposta (11/12/2026)", voce 1; `piano-docker.md`, 18.10 | C |
| 148 | Una parola d'ordine per persona invece di una comune | nessuno misurato | `coda.md`, "Accesso dall'esterno, proposta (11/12/2026)", voce 2; `piano-docker.md`, "Soluzione migliore per l'accesso dall'esterno" | C |
| 149 | Blocco automatico dopo parole d'ordine sbagliate | nessuno misurato | `coda.md`, "Accesso dall'esterno, proposta (11/12/2026)", voce 3; `piano-docker.md`, 18.7 | C |
| 150 | `Content-Security-Policy` e HSTS lungo, provati con la pagina di Streamlit | nessuno misurato | `coda.md`, "Accesso dall'esterno, proposta (11/12/2026)", voce 4; `piano-docker.md`, 18.6 | C |
| 151 | `server.allowedHosts` di Streamlit con il nome pubblico | nessuno misurato; oggi ogni `Host` è accettato | `coda.md`, "Accesso dall'esterno, proposta (11/12/2026)", voce 5; `piano-docker.md`, 18.5 | C |
| 152 | Passo sul limite di domande: account con parola d'ordine scelta dalla persona, limite giornaliero alto, prova contro i robot alla registrazione; da valutare l'ingresso con collegamento via email e l'effetto sulla privacy (legata alla riga 61) | nessuno misurato; oggi il tetto è il limite di spesa della chiave | `coda.md`, "Accesso dall'esterno, correzione (12/12/2026)", voce 1; `piano-docker.md`, 18.13 (E-9, E-10) | C, U |
| 153 | Codice d'ingresso più corto e codice QR per le riunioni | nessuno misurato; oggi 64 caratteri | `coda.md`, "Accesso dall'esterno, correzione (12/12/2026)", voce 2; `piano-docker.md`, 18.19 | C |
| 154 | Copia dei file statici in nginx (`proxy_cache` su `/static/`) | E8 (12/12): circa 145 richieste a un primo caricamento; nessun difetto misurato dopo la correzione | `coda.md`, "Accesso dall'esterno, correzione (12/12/2026)", voce 3; `piano-docker.md`, 18.19 | C |
| 155 | Un codice d'ingresso per persona (legata alla riga 148) | nessuno misurato | `coda.md`, "Accesso dall'esterno, correzione (12/12/2026)", voce 4; `piano-docker.md`, 18.19, "Soluzione migliore" | C |
| 156 | Prima di una dimostrazione aprire la pagina e fare una domanda: dopo un riavvio il motore si carica alla prima domanda | nessuno misurato; sul server circa 13,5 s (S2) | `coda.md`, "Accesso dall'esterno, correzione (12/12/2026)", voce 5; `piano-docker.md`, "Soluzione migliore, da valutare a parte" | documenti |
| 157 | Non lanciare `do-release-upgrade` sul server; un cambio di versione di Ubuntu come giro a parte | nessuno misurato | `coda.md`, "Accesso dall'esterno, correzione (12/12/2026)", voce 6 | documenti |
| 158 | Codice d'ingresso più corto, 20 caratteri di lettere e cifre; forse non serve più con 18.20, si decide lunedì 14; da fare lunedì 14 o dopo il 18, da solo (precisa la riga 153) | nessuno misurato; tentativi limitati anche sull'ingresso (C8, P6) | `coda.md`, "Accesso dall'esterno, 18.20 (12/12/2026)", voce 1; `piano-docker.md`, 18.20 | C |
| 159 | Gli avvisi scaduti restano nell'archivio, per le misure e per migliorare le risposte (decisione 1 del 14/12) | nessuno; 8 dei 22 bandi con avviso caricato sono scaduti al 14/12 | `coda.md`, "Bandi scaduti nella ricerca (14/12/2026)", voce 1 | D |
| 160 | In fase 1 la ricerca normale cita solo bandi aperti (decisione 2 del 14/12); oggi non è così nei frammenti e nei bandi citati: righe 163 e 164 | lettura del codice (14/12): nessun filtro sui frammenti, `rag.py:631-652`; nessuna etichetta, `app.py:510-525` | `coda.md`, "Bandi scaduti nella ricerca (14/12/2026)", voce 2 | C |
| 161 | Bando aperto bloccato da un'edizione precedente: la risposta lo dice citando l'avviso aperto, senza concludere sul caso; il collegamento al bando passato in fase 2 (decisione 3 del 14/12) | nessuno misurato | `coda.md`, "Bandi scaduti nella ricerca (14/12/2026)", voce 3 | I, C |
| 162 | Ricerca che include gli scaduti, con un menu a tendina (aperti, scaduti, entrambi) sullo stato calcolato dalla scadenza; da valutare, nessuna data (decisione 4 del 14/12) | nessuno misurato | `coda.md`, "Bandi scaduti nella ricerca (14/12/2026)", voce 4 | U, C |
| 163 | Etichetta "scaduto il …" nei bandi citati, accanto a quella della sospensione | lettura del codice (14/12): `app.py:510-525`, solo la sospensione | `coda.md`, "Bandi scaduti nella ricerca (14/12/2026)", voce 5 | U |
| 164 | Scaduti fuori dai frammenti quando la domanda non nomina un bando (fuori, non in fondo: decisione 2); restano se il bando è nominato; regressione contro la baseline e regola scritta prima | lettura del codice (14/12): `rag.py:631-652`, stato solo nell'intestazione (`:447`) | `coda.md`, "Bandi scaduti nella ricerca (14/12/2026)", voce 6 | C, M |
| 165 | Una sola funzione di stato al posto delle tre (`stato_documenti.py:46`, `selezione_bandi.py:287`, `interrogazioni_bandi.py:473`) | nessuno misurato | `coda.md`, "Bandi scaduti nella ricerca (14/12/2026)", voce 7 | C |

(14/12/2026) Righe 159-165 dalla lettura del codice sui bandi scaduti.
Esito in due righe: nei dati strutturati gli scaduti sono esclusi dagli
elenchi degli aperti, a parte nelle liste per tema e marcati nel
dettaglio, con lo stato calcolato dalla scadenza alla data della domanda;
nei frammenti dei documenti non c'è filtro né peso, e i bandi citati non
hanno l'etichetta "scaduto". Nessuna riga entra nella tappa 6b (riga 47).

| # | Che cosa | Difetto misurato | Dove | Tipo |
|---|---|---|---|---|
| 166 | Indice esteso ai campi (titolo, beneficiari, interventi) dei bandi senza avviso, con la ricerca per radici della 6b al posto delle prime 5 lettere; fase: trovare (legata alla riga 47) | nessuno misurato; "caldaia" trovata da "calda" | `coda.md`, "Tappa 6b, proposta (14/12/2026)", voce 1 | C |
| 167 | Schede che indicano dove cercare nell'avviso (pagine o paragrafi accanto ai dati estratti); gli interventi nelle schede sono pochi e generici; fase: trovare (legata alle righe 62, 49 e 120) | riproduttori e operatore forestale: una sola riga generica di interventi; un bando Pmi nessuna (14/12) | `coda.md`, "Tappa 6b, proposta (14/12/2026)", voce 2 | D, C |
| 168 | **Passo 28**: testi sempre accesi per le domande sui bandi, insieme alla riga 164; subito dopo la 6b (decisione del 14/12); fase: trovare (chiude la riga 79) | 9 domande generali su 10 senza ricerca nei documenti (06/12); due casi veri (11/12) | `coda.md`, "Tappa 6b, proposta (14/12/2026)", voce 3; roadmap, passo 28; `piano-tappa-6b.md`, sezione 12 | C, M |
| 169 | Sinonimi ed espansione solo per "chi chiede" e "cosa vuole fare o comprare", come ricerca a sé nella griglia; preferenza per l'arricchimento dei bandi al caricamento controllato a mano; fase: trovare (legata alla riga 50) | nessuno misurato | `coda.md`, "Tappa 6b, proposta (14/12/2026)", voce 4 | C, D |
| 170 | Domanda di chiarimento quando la griglia non converge; fase: scegliere (legata alle righe 8 e 9) | nessuno misurato | `coda.md`, "Tappa 6b, proposta (14/12/2026)", voce 5 | U, C |
| 171 | "Manca un bando che conosco" collegato alla griglia salvata: bando mai trovato o trovato e scartato; fase: trovare e scegliere | nessuno misurato | `coda.md`, "Tappa 6b, proposta (14/12/2026)", voce 6; `piano-tappa-6b.md`, 10.3 | C |
| 172 | Il blocco "solo come storico" delle liste per tema rientra nella decisione 4 (con il menu su "aperti" non compare); fase: scegliere (legata alla riga 162) | nessuno misurato | `coda.md`, "Bandi scaduti nella ricerca (14/12/2026)", voce 8 | C |
| 173 | Il bando cercato per nome resta com'è, con "non più aperto"; fase: scegliere | nessuno misurato | `coda.md`, "Bandi scaduti nella ricerca (14/12/2026)", voce 9 | — |
| 174 | Bandi di prova costruiti per mettere in difficoltà la ricerca (gemello con anno diverso, parola solo tra le spese escluse, sole parole comuni, altro territorio), solo nelle copie delle misure, marcati come finti, fuori dal repository; prima le trappole che ci sono già; fase: scegliere (legata alla riga 106) | nessuno misurato | `coda.md`, "Tappa 6b, proposta (14/12/2026)", voce 7 | D, M |
| 175 | Classe "modifica" nel registro degli avvisi per gli addendum che sostituiscono un articolo (Arti, righe 19 e 21 dello studio), letti insieme all'avviso al carico | nessuno misurato | `coda.md`, "Scarico dei lotti 1b, 2 e 1c (14/12/2026)", voce 1 | D, C |
| 176 | Riga 6 dello studio: numero del decreto di modifica nella scheda (270 del 25/01/2025 o 670 del 15/01/2025), da verificare a mano | lettura del 14/12: pagina e nome del file non tornano | `coda.md`, stessa sezione, voce 2 | D |
| 177 | Pagine tagliate prima di ogni collegamento dalla parola "faq" (righe 15 e 22): file indicato a mano | nessuno misurato | `coda.md`, stessa sezione, voce 3 | D |
| 178 | Riga 35 dello studio: testo in vigore dopo il decreto 12930/2026, per richiesta all'ente o a un nuovo scarico | nessuno misurato | `coda.md`, stessa sezione, voce 4 | D |
| 179 | Riga 21 dello studio: l'addendum 401/2026 cita l'avviso come decreto 160 del 05/03/2024, la scheda dice 205/2024; da verificare a mano sulla banca dati degli atti | lettura del 14/12: addendum e scheda non tornano | `coda.md`, stessa sezione, voce 5 | D |
| 180 | Taglio alla prima "faq" troppo largo per le pagine con un menu: regola scritta prima e provata sulle pagine salvate, senza mai leggere le FAQ; prima di leggere altre pagine di ministeri (legata alla riga 177) | due pagine saltate (righe 15 e 22) | `coda.md`, stessa sezione, voce 6 | C |
| 181 | Controllo "allegato in testa" dello scarico: frontespizi (riga 24) e abbreviazioni "ALL", "All." (righe 19 e 21) | lettura del 14/12: tre falsi dubbi su 11 file | `coda.md`, stessa sezione, voce 7 | C |
| 182 | Decisione da prendere: se un lettore del progetto che gira da solo, con il nome dichiarato, possa leggere `www.lavoro.gov.it`, il cui robots.txt esclude per nome solo gli agenti di Anthropic; nel censimento il divieto vale anche per noi (decisione del 14/12/2026) | nessuno misurato | `coda.md`, "Censimento delle fonti ministeriali (14/12/2026)", voce 1 | D |
| 183 | Sentinella sui calendari degli inviti dei programmi regionali dei fondi europei, prima che sui ministeri: annuncia i bandi prima che escano (in cima alle voci sulle fonti) | nessuno misurato; i calendari non sono tra le pagine lette dal progetto | `coda.md`, stessa sezione, voce 2 | C, D |
| 184 | **Il dato "chi può chiedere" è debole dove viene dal catalogo (178 righe con tipi generici, 11 "pubblici e/o privati"): migliorarlo prima della prima ondata**; legato alla cornice "trovare largo, mostrare stretto" della 6b | misura del 14/12 sui CSV, `censimento-fonti-ministeri.md`, sezione 8 | `coda.md`, stessa sezione, voce 3 | D, C |
| 185 | Sentinella come primo passo dell'aggiornamento bisettimanale: prima i feed, poi il confronto degli elenchi, uscita "novità da guardare" | nessuno misurato | `coda.md`, stessa sezione, voce 4 | C |
| 186 | "L'amministratore indica il documento e l'estrattore compila la scheda" come funzione dell'app | circa un terzo delle fonti viste è chiuso ai programmi | `coda.md`, stessa sezione, voce 5 | C, U |
| 187 | Testo incollato dall'amministratore per i siti chiusi: solo le voci nuove, "sembra un bando o un fondo" o no | nessuno misurato | `coda.md`, stessa sezione, voce 6 | U, C |
| 188 | Casella di posta dedicata alle newsletter: pista e mai dato, niente eseguito, nessun nome o recapito conservato | nessuno misurato | `coda.md`, stessa sezione, voce 7 | D, C |
| 189 | Il fuori bando come oggetto diverso dal bando; primo caso: richiesta di contributi degli Anniversari nazionali | nessuno misurato | `coda.md`, stessa sezione, voce 8 | D, U |
| 190 | Regola R2 delle FAQ nel codice, con i casi "Chiarimenti" e "frequentano" (legata alle righe 177 e 180) | prova del 14/12: due pagine saltate, R1 sbagliata sulle fisarmoniche | `coda.md`, stessa sezione, voce 9 | C |
| 191 | Aggiornamento del catalogo nazionale nell'archivio (file del 14/12/2026, 127 righe in più) | nessuno misurato | `coda.md`, stessa sezione, voce 10 | D |
| 192 | Gazzetta Ufficiale come canale di scoperta comune ai ministeri | nessuno misurato | `coda.md`, stessa sezione, voce 11 | M |
| 193 | Decisione aperta: pagine pubbliche disegnate con JavaScript con un browser automatico (portale FAMI, GSE); divieto fermo per le barriere | nessuno misurato | `coda.md`, stessa sezione, voce 12 | D |
| 194 | Feed previsti che non funzionano: Famiglia, "Avvisi e bandi" vuoto | lettura del 14/12 | `coda.md`, stessa sezione, voce 13 | D |
| 195 | Domanda da chiudere: dove sono "D3" e "FSE Musei" (notizia della Regione del 17/11/2026)? Tre possibilità: chiusi prima della prima scansione, in archivio con un altro titolo (forse `sistemi-museali-2026`), non letti mentre erano aperti (solo questo sarebbe un buco, legato alla misura del 13/11 e al passo 16); metodo: dalla graduatoria al decreto del bando; i bandi chiusi ricorrenti si segnano come tali; `sistemi-museali-2026` (`non_bando` per la graduatoria, ma aperto alla prima scansione) da rivedere con la regola della natura; prossimo passo: contare da `scansioni.csv` le scadute con titolo ripetuto e anno cambiato (legata alle righe 183 e 197) | lettura del 14/12: sigle assenti da CSV e pagine salvate; due bandi dei musei annuali in `scansioni.csv` | `coda.md`, stessa sezione, voce 14 | D |
| 196 | Prova piccola prima del passo 29: il calendario in csv di un programma regionale, indicato da una persona, per la sentinella e per confrontare "chi può chiedere" con il tipo di richiedente dichiarato dalla Regione (legata alle righe 183 e 184) | nessuno misurato | `coda.md`, stessa sezione, voce 15 | M, D |
| 197 | Bandi ricorrenti proposti anche se oggi non aperti: blocco a parte, mai tra gli aperti, "oggi non si può presentare domanda"; periodo dalle edizioni passate con la fonte, o dal calendario ufficiale; fuori dalla 6b e dal passo 28 (legata alle righe 183 e 195, alle famiglie della 6b e alla decisione 4 sugli scaduti) | nessuno misurato; in `scansioni.csv` né titolo né data di apertura, 89 slug con l'anno | `coda.md`, stessa sezione, voce 16 | D, U, C |
| 198 | Titolo ed edizioni dalle pagine salvate dalle scansioni, senza rete: slug, titolo e data di chiusura insieme, dopo aver contato quante scansioni hanno la pagina salvata (legata alle righe 195 e 197) | nessuno misurato | `coda.md`, stessa sezione, voce 17 | D, M |
| 199 | Decisione presa il 14/12/2026: le regole del fuori bando si cercano in "Sovvenzioni, contributi…", criteri e modalità, di Amministrazione trasparente, dentro il tetto di richieste per fonte (legata alla riga 189) | censimento: spesso un indice con i criteri per dipartimento | `coda.md`, stessa sezione, voce 18 | D |
| 200 | Decisione presa il 14/12/2026: il catalogo come primo filtro, si leggono prima i siti dove è vuoto o quasi e gli altri dopo come controllo; conteggio da ricontrollare a ogni aggiornamento del catalogo (legata alla riga 191) | censimento: Imprese e Made in Italy 7 su 17 nel catalogo, Presidenza quasi niente | `coda.md`, stessa sezione, voce 19 | M |
| 201 | R contata sulle famiglie dei primi 10 frammenti invece che delle prime 3 posizioni; da valutare solo su un insieme diverso da H, con la regola scritta prima e insieme a C4; fase: trovare (legata alla riga 47) | su H, bando atteso tra i primi 10 in 13 su 14 contro R = 8 (17/12); 13 è un tetto, non un esito | `coda.md`, "Tappa 6b, giro 1, prima parte (17/12/2026)", voce 1 | M |
| 202 | Bando che esce tra i primi tre di R per domande che non lo riguardano (risorse, 9d883c): rischio per C4; fase: scegliere (legata alla riga 47) | su H, 6 domande su 20, mai atteso (17/12) | `coda.md`, stessa sezione, voce 2 | M |
| 203 | Rigenerare `docker/requisiti-linux-py314.txt` con `uv pip compile` alla prossima immagine: la riga di `snowballstemmer==3.1.1` è scritta a mano con il solo hash della ruota | nessuno misurato | `coda.md`, "Tappa 6b, giro 1, seconda parte (17/12/2026)", voce 1 | C |
| 204 | Passare al modello i frammenti riordinati senza una seconda ricerca (la colonna R li riusa già); si misura dentro il passo 28 (legata alla riga 168) | nessuno misurato | `coda.md`, stessa sezione, voce 2; `piano-tappa-6b.md`, sezione 16 | C, M |
| 205 | Pista esterna non verificata (a): il bando giudicato dal suo frammento migliore, i primi 3 bandi diversi; regola candidata per la riga 201, su un insieme diverso da H, mai nella 6b | nessuno misurato | `coda.md`, "Piste da una ricerca esterna (17/12/2026)", voce 1 | M |
| 206 | Pista esterna non verificata (b): più candidati al riordino o una quota di frammenti per bando, contro il taglio a 30 (legata alle righe 51 e 139) | riga 12 di H: bando atteso mai tra i 30 candidati (17/12) | `coda.md`, stessa sezione, voce 2 | C, M |
| 207 | Pista esterna non verificata (c): meno peso ai frammenti generici sui richiedenti, per il bando che esce in molte domande (legata alla riga 202) | su H, bando 9d883c in 6 domande su 20 (17/12) | `coda.md`, stessa sezione, voce 3 | C, M |
| 208 | Pista esterna non verificata (d): il modello dice se il bando risponde alla domanda; se nessuno risponde, l'app tace (legata al "non lo trovo" della fermata 4) | nessuno misurato | `coda.md`, stessa sezione, voce 4 | I, C, M |
| 209 | Pista esterna non verificata (e): riscrivere la domanda nel linguaggio dei bandi (legata alla riga 169) | nessuno misurato | `coda.md`, stessa sezione, voce 5 | C, M |
| 210 | Pista esterna non verificata (f): prima il bando su una sintesi, poi il passo (legata alla riga 167) | nessuno misurato | `coda.md`, stessa sezione, voce 6 | D, C, M |
| 211 | Pista esterna non verificata (g): far leggere al modello i bandi scelti per intero | nessuno misurato | `coda.md`, stessa sezione, voce 7 | C, I, M |
| 212 | Ricerca, seconda versione (ipotesi): parole e significato in parallelo per trovare, al passo successivo l'unione dei bandi; regole scritte prima, solo su un insieme diverso da H | 6b, prima versione: P da sola 5 su 14, P+R 9 su 14 su H (18/12) | `coda.md`, "Ricerca, seconda versione (ipotesi del 18/12/2026)", voce 1 | C, M |
| 213 | Valutazione dopo la ricerca: il modello dice bando per bando se risponde e cita il passo, il codice controlla il passo nel frammento, si mostrano solo i bandi che passano, se nessuno l'app lo dice; da costruire per primo (legata alle righe 168 e 208) | su H, R e P propongono sempre qualcosa nelle 6 domande senza bando (18/12) | `coda.md`, stessa sezione, voce 2 | C, I, M |
| 214 | L'accordo tra le ricerche non decide: si registra con il giudizio della valutazione e si misura sulle domande vere se predice la risposta giusta | su H, 10 concordi non attesi su 20 (18/12) | `coda.md`, stessa sezione, voce 3 | M |
| 215 | R: un bando giudicato dal suo frammento migliore; quota di frammenti per bando (legata alle righe 201, 205 e 206) | riga 12 di H: primo frammento atteso al 52° posto (18/12) | `coda.md`, stessa sezione, voce 4 | C, M |
| 216 | Parole che contano: solo le parole di contenuto della domanda, dal router nella stessa chiamata (controllo del codice) o da un modello piccolo per l'analisi grammaticale (licenza da verificare); niente elenco fisso di parole vuote | su H, "mi" porta un bando in 10 domande su 20 (18/12) | `coda.md`, stessa sezione, voce 5 | C, I, M |
| 217 | P propone solo su una parola di contenuto presente in una o due famiglie, altrimenti tace | su H, P tace in 1 domanda su 20 (18/12) | `coda.md`, stessa sezione, voce 6 | C, M |
| 218 | Sinonimi nel linguaggio dei bandi solo quando la ricerca non trova niente, solo per i nomi, segnati come sinonimi, validi solo se la radice è nell'indice degli avvisi (legata alle righe 169 e 209) | nessuno misurato | `coda.md`, stessa sezione, voce 7 | C, M |
| 219 | Regola di metodo della seconda versione: un pezzo alla volta, con il costo in secondi e la misura prima e dopo | nessuno misurato | `coda.md`, stessa sezione, voce 8 | M |
| 220 | Campo "regime di aiuto" per ogni bando, letto dall'avviso; de minimis generale e agricolo da riverificare sulla fonte; per il cumulo rimando al Registro nazionale degli aiuti di Stato, nessun calcolo del plafond | nessuno misurato | `coda.md`, "Proposte del 18/12/2026", voce 1 | D, U |
| 221 | Tabella dei riferimenti a cui i bandi rimandano (per esempio i comuni montani), riempita solo quando un bando la richiede | nessuno misurato | `coda.md`, stessa sezione, voce 2 | D |
| 222 | Campo "territorio" chiuso (legata alla riga 66) | sui 113 bandi, una decina di forme del campo libero (14/12) | `coda.md`, stessa sezione, voce 3; `piano-tappa-6b.md`, sezione 6.3 | D |
| 223 | Graduatorie delle edizioni passate come storico dei bandi ricorrenti: da decidere (legata alla riga 197) | nessuno misurato | `coda.md`, stessa sezione, voce 4 | D |
| 224 | Confronto misurato con due assistenti generici su dieci domande scritte prima: bando giusto, stato, scadenza e importo, fonte | nessuno misurato | `coda.md`, stessa sezione, voce 5 | M |
| 225 | Proroghe: accorgersene con il giro bisettimanale | nessuno misurato | `coda.md`, stessa sezione, voce 6 | D |
| 226 | Limite delle radici: "banda", "bando" e "bandi" hanno la stessa radice `band`, in 19 famiglie | E3: "banda" da sola non trova il bando musicale (18/12) | `coda.md`, stessa sezione, voce 7 | C |
| 227 | Salvare sempre i voti del riordinatore dei primi 10 nelle misure | `r_h.json` senza voti (18/12) | `coda.md`, stessa sezione, voce 8 | M |
| 228 | Tre conferme dalle descrizioni della 6b: riga 12 al 52° posto con il taglio a 30; bando 9d883c con 157 frammenti contro una mediana di 64,5; voti del riordinatore sovrapposti (legata alle righe 206 e 207) | descrizioni (a)-(c) della 6b (18/12) | `coda.md`, stessa sezione, voce 9 | M |
| 229 | Insieme di domande nuovo: bandi affini accettabili fissati per ogni domanda, con l'impronta prima di vedere qualunque uscita; ogni domanda in due registri, parlato e tecnico | su H, "mi" porta un bando in 10 domande su 20 (18/12) | `coda.md`, "Insieme di domande nuovo, proposta (18/12/2026)", voce 1 | M |
| 230 | Griglia a tre colonne, seconda versione (ipotesi): parole, significato, requisiti (destinatari, bando aperto, territorio), che sbagliano per motivi diversi; regole scritte prima, solo su un insieme diverso da H (legata alle righe 56, 164 e 222) | 6b, prima versione: P ed R sbagliano insieme sul bando 9d883c (18/12) | `coda.md`, "Griglia a tre colonne, seconda versione (ipotesi del 18/12/2026)", voce 1 | C, M |
| 231 | Caselle forte, debole, niente; per i requisiti anche "escluso", che vale come veto | nessuno misurato | `coda.md`, stessa sezione, voce 2 | C |
| 232 | La valutazione dopo la ricerca resta fuori dalla griglia, come verifica (legata alla riga 213) | nessuno misurato | `coda.md`, stessa sezione, voce 3 | C, M |
| 233 | Come si valuta: griglia e verdetto della valutazione registrati senza regole; tabella per combinazione di caselle con la quota di bandi giusti o affini; indipendenza degli errori delle colonne; i due tasti di segnalazione come riscontro (legata alla riga 214) | nessuno misurato | `coda.md`, stessa sezione, voce 4 | M |
| 234 | Dipendenze della griglia a tre colonne: "chi può chiedere" della scheda del bando e domande di affinamento (punti 6 e 8 della proposta del 18/12 in roadmap) | nessuno misurato | `coda.md`, stessa sezione, voce 5 | D, U |
| 235 | Insieme N: strato per bando per Cultura e Sport Missione Comune, oggetti diversi nella stessa famiglia | nessuno misurato | `coda.md`, "Insieme di domande nuovo, piano (18/12/2026)", voce 1 | M |
| 236 | Colonna "stesso oggetto" per le famiglie dai titoli, anche per le misure della ricerca | nella 6b Cultura e Sport Missione Comune contavano come una famiglia (18/12) | `coda.md`, stessa sezione, voce 2 | D, M |
| 237 | Insieme N: scenari scambiati, domande di entrambi i modelli su un terzo dei bisogni | nessuno misurato | `coda.md`, stessa sezione, voce 3 | M |
| 238 | Insieme N: domande senza bando da 6 a 40 parole, come il parlato | nessuno misurato | `coda.md`, stessa sezione, voce 4 | M |
| 239 | Insieme N: piantate P4 costruite dal codice, parlato e tecnico di due bisogni diversi | nessuno misurato | `coda.md`, stessa sezione, voce 5 | M |
| 240 | Parole spezzate dall'estrazione (uno spazio dentro la parola) nei frammenti dell'archivio: pesano sulla ricerca per parole e forse sul verificatore; misurare quante sono e in quali avvisi prima di un rimedio | insieme N, giro N2: 7 degli 8 passi assenti avevano parole spezzate ricucite dal modello (21/12) | `coda.md`, "Insieme N, giro N2 (21/12/2026)", voce 1 | M, C |
| 241 | Per un insieme futuro: il prompt degli scenari chiede che ogni bisogno dica che cosa si vuole fare o finanziare, anche nei tipi "posso chiederlo" e "un dettaglio" | insieme N: 24 bisogni su 80 senza argomento o con un rimando a un bando già scelto, per due conti grezzi (21/12) | `coda.md`, stessa sezione, voce 2 | I |
| 242 | Per un insieme futuro: il controllo delle parole vietate con `_simili` prende parole di altro significato ("sostengono" per "sostenibile") | insieme N, giro N3: 2 delle 6 domande da riscrivere (21/12) | `coda.md`, "Insieme N, giro N3 (21/12/2026)", voce 1 | C, M |
| 243 | Programma per le chiamate ai modelli riusabile: se si riusa, una versione pulita nel repository con i suoi test, senza chiavi né nomi di modello scritti dentro | insieme N, giro N3: 23 chiamate del valutatore fatte dal programma, fuori dal repository e senza test (21/12) | `coda.md`, "Programma per le chiamate ai modelli (proposte del 21/12/2026)", voce 1 | C |
| 244 | Dove può servire il programma: insiemi futuri, confronto con assistenti generici (legata alla riga 224), valutazione dopo la ricerca dentro l'app (legata alle righe 213 e 232) | nessuno misurato | `coda.md`, stessa sezione, voce 2 | C, M |
| 245 | Da tenere per la valutazione dopo la ricerca: involucro di tre apici attorno al JSON, voce intera saltata, chiave facoltativa omessa, stima dei token bassa del 30% | insieme N, giro N3: 23 risposte, 22 con l'involucro, 2 con una voce saltata, 1 con la chiave omessa; spesa 10,27 contro 8,87 stimati (21/12) | `coda.md`, stessa sezione, voce 3 | C, I |
| 246 | Proposta: chiamate di scrittura (scenari, domande, senza bando, varianti) fatte da un programma invece che a mano nelle chat; servono chiavi e costi di altri due fornitori e una decisione su come custodirle | nessuno misurato | `coda.md`, stessa sezione, voce 4 | C, D |

(21/12/2026) **Righe 243-246, "Programma per le chiamate ai modelli
(proposte del 21/12/2026)"**: il programma che nel giro N3 dell'insieme N
ha fatto le chiamate del valutatore, le occasioni in cui riusarlo, che
cosa si è imparato per la valutazione dopo la ricerca (righe 213 e 232),
e la proposta di fare con un programma anche le chiamate di scrittura.
Dettaglio in `docs/coda.md`, sezione con lo stesso nome.

(14/12/2026) **Riga 47, tappa 6b**: piano approvato,
`docs/piano-tappa-6b.md` (tre ricerche e una griglia, aggancio in
`prepara`, tetto 3 giri; la sezione 15 dice per ogni voce della ricerca se
serve a trovare o a scegliere). Righe 166-174 dai giri di proposta della
6b; la 168 è il passo 28, previsto subito dopo la 6b.

(17/12/2026) **Riga 47**: prima parte del giro 1 chiusa (R da sola su H,
8 su 14; `piano-tappa-6b.md`, sezione 8.5); seconda parte da fare. Righe
201-202 dalla sua misura.

(17/12/2026) **Riga 47**: seconda parte del giro 1, metà senza modello:
codice e test fatti (`piano-tappa-6b.md`, sezione 8.6); restano la
fermata 3 e la colonna S con il router. Righe 203-204 da questa metà;
righe 205-211 dalle piste di una ricerca esterna, non verificate, da
misurare su un insieme diverso da H e mai nella 6b (da lasciare: le
correzioni statistiche che chiedono centinaia di domande e una soglia
fissa sul punteggio del riordinatore; l'accordo tra ricerche come segnale
di fiducia non risulta misurato da altri e lo decide C4).

(18/12/2026) **Riga 47**: prima versione della griglia **non adottata**
(decisione di chi mantiene il progetto; `piano-tappa-6b.md`, sezioni 8.7
e 8.8): P da sola 5 su 14, C4 non passa già come minimo, E2, E3 e
memoria passano; colonna S non misurata per decisione, C2 parziale a 9
su 14; giri 2 e 3 non fatti; codice su `main` a interruttore spento. La
riga resta aperta come seconda versione della ricerca: righe 212-219,
ipotesi da scrivere come regole prima di misurare e da provare solo su un
insieme diverso da H. Righe 220-228 dalle proposte del 18/12/2026 e dalla
misura.

(18/12/2026) **Riga 47**: riga 229 per l'insieme di domande nuovo
(proposta di Claude Code, approvata come voce di coda); righe 230-234
dalla griglia a tre colonne, seconda versione, ipotesi di chi mantiene il
progetto da scrivere come regole prima di misurare e da provare su un
insieme diverso da H.

(18/12/2026) **Riga 229**: piano scritto, `docs/piano-insieme-domande.md`
(insieme N, PROPOSTA da approvare, tetto 4 giri). Righe 235-237 dalla
sua sezione 16.

(18/12/2026) **Riga 229**: piano **approvato** da chi mantiene il
progetto, con D1-D5 e quattro correzioni (`piano-insieme-domande.md`,
sezione 0.1). Righe 235 e 237 entrate nel piano; riga 236 entrata nel
piano per l'insieme N e aperta per le misure della ricerca. Righe
238-239 dalla sua sezione 17, non approvate.

(18/12/2026) **Righe 238 e 239 approvate** da chi mantiene il progetto
all'avvio del giro N1 ed entrate nel piano
(`piano-insieme-domande.md`, sezione 17).

(21/12/2026) **Riga 229**: giro N1 fatto e giro N2 in corso
(`piano-insieme-domande.md`, sezioni 0.3, 0.4 e 12.1). Riga 240 dai
controlli del giro N2, in coda per decisione di chi mantiene il progetto.
Riga 241 dalla lettura degli scenari prima delle chiamate B (sezione
0.5).

## Punto 4. Lettura e consegna

| # | Che cosa | Difetto misurato | Dove | Tipo |
|---|---|---|---|---|
| 16 | "Dopo" delle venti domande sulle spese e delle 20 vere, una lettura, descrizione senza soglia | difetto 1, profondità sulle spese (lettura del 25/11) | `piano-19e.md`, correzione a, punto 7, voce del 03/12; `coda.md`, "Venti domande sulle spese" | M |
| 85 | Dove ospitare l'app quando la useranno più persone: confronto di costi e limiti aggiornati sulle fonti ufficiali, da decidere prima della consegna | nessuno misurato per più persone; riduzione del processore dopo circa 49 domande di impronte, non con l'uso normale; memoria circa 1810 MB su 3072 per una persona | `coda.md`, "Fermata 5, chiusura (07/12/2026)", voce 1 | M |
| 100 | **Prima del pilota**: utente di sola lettura su `chunk_motore` al posto del proprietario (oggi la sola lettura la garantisce solo il codice, `conn.read_only`) | nessuno misurato; la connessione dell'app è proprietaria e scavalca la protezione per righe (`--stato` del 04/12/2026) | `coda.md`, "Passo 20, giro 1 (10/12/2026)", voce 1 | C, D |

## Punto 5. Risposta a schema, 24 domande, dati

| # | Che cosa | Difetto misurato | Dove | Tipo |
|---|---|---|---|---|
| 17 | Risposta sì o no a schema, scritta dal codice, con tre controlli (PROPOSTA) | n 1, 3, 13: sbagliate date con sicurezza | `piano-risposta-a-schema.md`; `coda.md`, "Fermata 4", voce 5; "Idee", voce 3 | C, I |
| 18 | Controllo sui frammenti di un altro bando: l'atto del frammento tra gli atti del bando (campo "atto") | n 3 | `piano-risposta-a-schema.md` §4, controllo 2; `controllo-istruzioni-codice.md` 3c, candidata 5 | C |
| 19 | Verdetto "non detto" al posto di una conclusione senza il passo che decide | n 1, n 13 | `piano-risposta-a-schema.md` §4 | I, C |
| 20 | Parola chiave della domanda nel passo copiato | n 13 sì; n 1 probabilmente no | `piano-risposta-a-schema.md` §2; `coda.md`, "Fermata 4", voce 5 | C |
| 21 | Parola chiave usata anche per cercare: frammenti del bando con le parole della domanda aggiunti al contesto | n 1: la frase del punto 2.2 non era nel contesto (d3) | `piano-risposta-a-schema.md`, "Una soluzione forse migliore", 1 | C |
| 22 | Seconda lettura nel perimetro: domanda e passo, senza la risposta | n 1, 3, 13 | `coda.md`, "Idee", voce 2; `piano-risposta-a-schema.md`, soluzione 2 | C, I |
| 95 | Tappa 7: i tasti "Seleziona" dipendono dai bandi che il modello cita; va con l'elenco dei bandi scritto dal codice (legata alla riga 23) | prova a mano del 10/12: la stessa domanda ha dato una volta due bandi citati e due volte tre | `coda.md`, "Tappa 7, giro 4 (10/12/2026)", voce 1 | C, U |
| 97 | "Scaduto da N giorni rispetto alla data di estrazione dei dati": i giorni sono rispetto a oggi; va con date e conteggi scritti dal codice (legata alla riga 23) | prova a mano del 10/12, una risposta | `coda.md`, "Tappa 7, giro 4 (10/12/2026)", voce 4 | C |
| 23 | Scadenze e importi degli elenchi scritti dal codice dai DATI | anno sbagliato in 2 risposte su 12 (P18, P08) | `piano-risposta-a-schema.md` §7; `piano-19e.md`, fermata 4, analisi del 03/12, punto 1; `coda.md`, "Voci che stavano solo nei piani", voce 1 (dal 03/12/2026) | C |
| 24 | Le 24 domande chiuse della fermata 4, una volta sola | controllo del rimedio | `piano-19e.md`, fermata 4; `piano-risposta-a-schema.md` §9 | M |
| 25 | Misura di quanto cambiano due risposte con le stesse istruzioni | P18 e P08: stesso anno sbagliato in una vecchia e una nuova | `piano-risposta-a-schema.md` §8; `coda.md`, "Fermata 4", voce 15. Regola b: manca la decisione che ne segue | M |
| 26 | PDF di bandi scaduti come corpo di prova, separato dall'archivio. (10/12/2026) Registro anche lui fuori dal repository; 15 bandi dai siti già letti: `piano-verso-la-demo.md`, parte B (riga 106) | nessuno misurato | `coda.md`, "Idee", voce del 03/12; elenco dei candidati del 07/12: `candidati-pdf-scaduti.md`; "Verso la demo (10/12/2026)", voce 3 | D |
| 27 | Schema dei campi con provenienza; prima la scheda a mano dei 12 bandi con avviso | E1-E5: 5 valori su 228 che cambiano una risposta | `ricognizione-voci-bandi.md` 4a-4d; `coda.md`, "Idee", voce 4 | D |
| 28 | Tabella delle prove per campo, `prove_bando` | 22 valori su 515 con una prova salvata | `coda.md`, "Idee", voce 4; `controllo-valore-nella-prova.md`, soluzione 1 | D, C |
| 29 | Correzioni K1-K8 e integrazioni I1-I6 | E1-E5 | `controllo-dati-contro-avvisi.md` 3a; `coda.md`, "Controllo dei dati", voce 2 | D |
| 30 | Controlli del valore all'estrazione e controllo fisso contro gli avvisi (C1v da confermare; C2v non adottato) | E2-E5; C1v 1 su 32, C2v 3 su 10 falsi | `controllo-dati-contro-avvisi.md` 3b; `controllo-istruzioni-codice.md` 3f; `controllo-valore-nella-prova.md` | C |
| 31 | Importi per azione o settore in una tabella (`importi_bando`) | E3, E4, E5 | `controllo-dati-contro-avvisi.md`, soluzione 2; `controllo-valore-nella-prova.md`, soluzione 2 | D |
| 32 | Nei DATI: "importi e date dalla pagina, non confrontati con l'avviso" | E1-E5 verdi al verificatore | `controllo-dati-contro-avvisi.md` 3c | D, C |
| 33 | Forma dell'aiuto (passo 10) e import dal catalogo di `Forma_agevolazione` e `Costi_Ammessi` | P11 | roadmap, passo 10; `ricognizione-voci-bandi.md` 4d; `coda.md`, "Controllo dei dati", voce 3 | D |
| 34 | Elenchi chiusi come tabelle ("chiuso per forma" o "con esempi") | n 13 | `coda.md`, "Fermata 4", voce 13; `ricognizione-voci-bandi.md` 4d.5 | D, C |
| 47 | Tappa 6b: ricerca per parole con lo stemmer, raggruppata per bando (strada C) | parole comuni; "caldaia" trovata da "calda" | `piano-19e.md`, tappa 6b; `coda.md`, "Ricerca per nome", voci 23, 31 (spostata dal parcheggio il 03/12/2026, decisione 4 del 03/12/2026) | C |
| 35 | Requisiti che il bando cita ma non contiene (Toscana diffusa, popolazione) confrontati con il profilo | nessuno misurato | `coda.md`, "Fermata 4", voce 14; "Parcheggio", voce 14; `ricognizione-voci-bandi.md` 4d.4 | D |
| 68 | Decidere dopo la consegna se le fonti nuove passano davanti alla rifinitura delle risposte; prima domanda al consulente pilota: l'elenco delle fonti che controlla (legata alla riga 65) | nessuno misurato; dall'incontro: il problema principale è trovare i bandi, tantissime fonti | `coda.md`, "Incontro del 04/12/2026", voce 1 | M, D |
| 69 | Bandi annunciati ma non pubblicati: stato a parte, con la fonte dell'annuncio e la scadenza vuota | nessuno misurato; caso: bando attivo in GAL di altre regioni, non ancora uscito in Toscana | `coda.md`, "Incontro del 04/12/2026", voce 3 | D, C |
| 76 | Colonne nel registro dei documenti per chi autorizza un'eccezione al robots.txt e quando; tocca i CSV, con lo schema dei dati | 7 file del Credito Sportivo con l'eccezione, chi l'ha autorizzata non risulta dal CSV | `coda.md`, "Lettura dei siti (05/12/2026)", voce 1 | D |

## Parcheggio

| # | Che cosa | Difetto misurato | Dove | Tipo |
|---|---|---|---|---|
| 36 | Falsi rossi del verificatore ("n. 42 del 2004" e "42/2004", "punto 5.7", dato ripetuto dopo un'altra citazione, importo senza citazione) | d2; n 6, n 8 | `coda.md`, "Fermata 4", voci 7 e 11 | C |
| 37 | Altri falsi allarmi del verificatore ("21/27", "16,00", citazione precedente della stessa voce, codici spezzati, "punto 7"); (09/12/2026) pezzi del titolo di un bando contati come dati ("2023", "0118"); (10/12/2026) un decreto scritto come "(atto: ...)" accanto al titolo attribuito al frammento vicino, mentre sta nella riga del bando | regressione del 16/11: P01, P21; D2; (09/12/2026) osservazione del 07/12, nessuna misura; (10/12/2026) prova a mano sull'app di prova, nessuna misura | `coda.md`, "Difetti 14/11", voci 1, 5, 17, 18; "In coda", voce 24; "Verificatore per categoria"; `coda.md`, "Osservazioni sulla qualità, 07/12/2026", voce 3; "Tappa 7, giro 4 (10/12/2026)", voce 3 | C |
| 38 | Forme non riconosciute dal verificatore (atti, punti, articoli, orari, codici) | inventario: per esempio 594 atti con la data prima del numero | `coda.md`, "Inventario delle scritture" | C |
| 39 | Segnale S2: frase che copia un frammento diverso da quello citato | n 3 (d1) | `coda.md`, "Fermata 4", voce 6 | C |
| 40 | `dalla_domanda` allargato a importi e date con "del", "dal" | "30 mila" rosso (lettura del 25/11, difetto 3) | `coda.md`, "Risposte vere sulla demo"; "Ricerca per nome", voce 16 | C |
| 41 | Verifica per unità della risposta | 9 su 12 "presente invece in" | `coda.md`, "Verificatore per categoria" | C |
| 42 | Domanda al verificatore in `prova_insieme.py`, profilo nei fogli dei lettori | giro 4.8 | `coda.md`, "Fermata 4", voci 3, 4, 7 | M |
| 43 | Verifica se il servizio accetta la temperatura con il ragionamento acceso | nessuno misurato | `piano-risposta-a-schema.md` §8; `coda.md`, "Passo 19e, rimedio 1"; `coda.md`, "Voci che stavano solo nei piani", voce 3 (dal 03/12/2026) | C |
| 44 | Livelli di confidenza dichiarati, accanto alla risposta | 3 sbagliate date con sicurezza | `coda.md`, "Idee", voce 1 | I, U |
| 45 | Togliere da `ISTRUZIONI` le cinque affermazioni che l'app non può sapere | giro 4.10 | `coda.md`, "Fermata 4", voce 10; `controllo-istruzioni-codice.md` 3e | I |
| 46 | Controlli di forma delle regole B (candidate 1-4) e regole A scritte dal codice nei DATI | G3/A04, C1/D3, C5/L02, G5 | `controllo-istruzioni-codice.md` 3c, 3d, soluzioni 1-4; `coda.md`, "Idee", voce 5 | C, I |
| 48 | Rimedi 2-5 del 19e (scarsa fiducia, secondo tentativo, scelta guidata, domande al caricamento) | V0: 10 su 10 dichiarano di non trovare; rimedio 3 cura 3 casi | roadmap, passo 19; `coda.md`, "Passo 19d", punto 7 | C |
| 49 | Taglio a livelli (passo 24) | risposte spezzate tra frammenti; d3 | roadmap, passo 24; `coda.md`, "Taglio dei documenti" | C |
| 50 | Strade A e B per le parole comuni; espansione della domanda; glossario | "chi fa il miele", arnie, pulmino | `coda.md`, "Ricerca per nome", voci 10, 11, 32; "Parcheggio", voce 2 | D, C |
| 51 | Riordinatore: solo BANDO e SERVE A, contesto dopo il testo, modello più grande, 60 candidati, documento intero | 702 coppie su 2909 oltre 512 token; 76 e 78 contro 83 | `coda.md`, "Parcheggio", voci 3, 6, 10, 11, 12, 16 | C |
| 52 | Elenco dei bandi con avvisi al router; controllo di coerenza dopo il filtro; "punto" e "punti"; elenco dei gemelli salvato al caricamento | 41 su 147; 16,3% contro 80%; 3 domande; Pmi sulla soglia | `coda.md`, "Fermata 2", 2.2 voce 1, 2.3 voci 3-4, chiusura voci 2 e 7 | C |
| 53 | Documenti di sempre ricaricati con la pulizia (numeri fusi, spazi, indirizzi spezzati, "DECRETA:") | 28 frammenti su 316; 14 frasi su 81 | `coda.md`, "Passo 19d", piano del 20/11 | D, C |
| 54 | Vicini più economici; fonte per ogni membro dei blocchi; doppione motore e misura | +0,0097 $ a domanda; P3 non scattava | `coda.md`, "Abbassare i costi"; "Fonte per ogni membro"; "Fermata 1", voci 3, 14 | C |
| 55 | Router: strategia (passi 3 e 7), elenco dei documenti, domande fuori ambito con frase fissa | P22, C02, P24, C12, P09; F2 (C18) | `coda.md`, "Difetti 14/11", voce 16; "In coda", voci 2, 5 | C, I |
| 56 | Chi chiede (passo 18) e comune nominato nella domanda | P08 del lotto 2 | `coda.md`, "Difetti 14/11", voce 9 | C |
| 57 | Risposta in funzioni in sequenza (passo 9); soglie di popolazione nel codice (passo 8) | G3/G5: 8 rifiuti; F01 | roadmap, passi 8 e 9; `coda.md`, "Architettura della risposta" | C, I |
| 58 | Nomi in prompt e app ("estratti dei documenti", "DATI DELL'ARCHIVIO"); frase di "BANDO CERCATO PER NOME" | A05, L05, P08; pulmino | `coda.md`, "Difetti 14/11", voce 11; "Ricerca per nome", voce 19 | I, U |
| 59 | Date in formato italiano e urgenza delle scadenze vicine; data dell'archivio quando il frammento ha una data superata; (09/12/2026) forma delle risposte: date scritte come 2026-12-18 e citazioni con "fonte:" ripetuto, da ripulire (per le citazioni vedi anche la riga 60) | difetti minori 4 e 5 del 25/11; Cultura e Sport 30/09 contro 05/12; (09/12/2026) osservazione del 07/12, nessuna misura | `coda.md`, "Risposte vere sulla demo"; "Sospensioni"; "Passo 19d"; `coda.md`, "Osservazioni sulla qualità, 07/12/2026", voce 2 | C, I |
| 60 | Interfaccia: solo frammenti citati, "Fonti citate" scritte dal codice, barra laterale senza "VUOTA", prossima finestra dei bandi a più finestre | prova del 14/11; colonna Fonti vuota; caso "dopo la laurea" | `coda.md`, "Difetti 14/11", voce 2; "Citazioni ripetute"; "Prima della demo"; "Bandi a più finestre" | U |
| 61 | Comando per bando "non c'entra con la mia domanda"; limite di 3 domande e tetto giornaliero (passo 21) | nessuno misurato | roadmap, passi 20 e 21 | U, C |
| 62 | Scheda per bando (passo 22) e disegno dell'app in tre passi | nessuno misurato | roadmap, passo 22; `coda.md`, "Disegno dell'app" | U, C |
| 63 | Pulizia 2b e correzioni sparse (`altra_impresa`, Punti Digitale, apistici, fondo strade, rievocazioni, temi dei 49 bandi) | `altra_impresa` 25 tra gli aperti; `bandi_per_tema` non trova 49 bandi | `coda.md`, "Pulizia dei dati"; "Primo compito di dati" | D |
| 64 | Scansione settimanale (passo 11) con i suoi requisiti (correzioni a mano protette, impronta delle pagine, `Lettore` ovunque) | Pro Loco aperto e chiuso tra due scansioni | `coda.md`, "Prossimi passi", voce 3 | C |
| 65 | Fonti nuove e copertura (passi 12-16, 23) | 10 bandi nazionali mancanti su 10 (13/11) | roadmap, sezione C; `coda.md`, "Copertura", "In coda", voce 9 | D |
| 66 | Campi nuovi: età dell'impresa, tipo di voce in archivio, importi per fascia, profilo dei comuni, profilo territoriale | nessuno misurato | `coda.md`, sezioni del 24/11; "Prossimi passi", voce 5; "In coda", voce 17 | D |
| 67 | Area privata, pratiche, percorso guidato, riepilogo dei bandi nuovi (sezione D) | nessuno misurato | roadmap, sezione D; `coda.md`, "Prossimi passi", voci 2, 4, 10 | U, C |
| 70 | L'app serve comuni, imprese ed enti del terzo settore (legata alla riga 56, chi chiede) | nessuno misurato | `coda.md`, "Incontro del 04/12/2026", voce 2 | D, C |
| 71 | Richieste fuori bando alle fondazioni tramite enti del terzo settore: categoria nuova, da verificare sulle fonti ufficiali prima di scriverne | nessuno misurato | `coda.md`, "Incontro del 04/12/2026", voce 4 | D |
| 72 | Bandi aperti a interpretazione ("creatività"): agente dedicato all'approfondimento in un secondo tempo; per ora al più un'appendice generica dichiarata come ipotesi; l'estrazione resta rigida e uguale per tutti | nessuno misurato | `coda.md`, "Incontro del 04/12/2026", voce 5 | C, I |
| 73 | Dopo il bando: percorso con date, categorie di professionisti da coinvolgere (non nomi), follow up | nessuno misurato | `coda.md`, "Incontro del 04/12/2026", voce 6 | U, C |
| 74 | Guida alla compilazione e precompilazione dei moduli semplici | nessuno misurato | `coda.md`, "Incontro del 04/12/2026", voce 7 | U, C |
| 75 | Accesso a fonti, domande e storico di chi lavora sui bandi, solo con i dati personali tolti all'origine e fuori dal repository | nessuno misurato | `coda.md`, "Incontro del 04/12/2026", voce 8 | D |
| 77 | Canali alternativi leciti per le fonti con blocchi tecnici (newsletter, dati aperti, richiesta all'ente, scarico a mano), allo step delle fonti nuove (legata alla riga 65) | nessuno misurato | `coda.md`, "Lettura dei siti (05/12/2026)", voce 2 | D |
| 78 | Non elencare tra i "Bandi citati" i bandi che la risposta scarta; step sulla qualità delle risposte (legata alla riga 60) | prova a mano del 05/12, una domanda aperta: risposta corretta nei dati, bandi scartati tra i citati | `coda.md`, "Fermata 5, giro 5.3 (06/12/2026)", voce 1 | C, U |
| 79 | Nelle domande generali l'app non cerca nei documenti: da valutare per le domande aperte, insieme allo step sulla creatività (legata alla riga 72) | 9 domande generali su 10 senza ricerca nei documenti (06/12) | `coda.md`, "Fermata 5, giro 5.3 (06/12/2026)", voce 2 | M, C |
| 80 | Copertura delle misure per le nuove imprese, da verificare sulle fonti ufficiali (legata alla riga 65) | nessuno misurato | `coda.md`, "Fermata 5, giro 5.3 (06/12/2026)", voce 3 | D |
| 81 | README fermo al 27/11 con passi non più veri: giro a parte, con il testo proposto da approvare | passi elencati in `mappa-del-progetto.md`, sezione 9 | `coda.md`, "Fermata 5, giro 5.3 (06/12/2026)", voce 4 | documenti |
| 82 | P05 e P24: a quale lotto appartengono, da verificare da chi mantiene il progetto | nessuno misurato | `coda.md`, "Fermata 5, giro 5.3 (06/12/2026)", voce 5 | M |
| 83 | Lettura dei social: regola di oggi (nessuna lettura automatica), da rivalutare da capo se cambia l'esigenza, non per analogia con i PDF | nessuno misurato | `coda.md`, "Fermata 5, giro 5.3 (06/12/2026)", voce 6 | D |
| 84 | Sezione delle impronte degli ordini (`PROVA_ORDINI`): conservare il risultato tra le riesecuzioni della pagina, se mai servirà di nuovo. Limite pratico: circa 49 domande per volta (07/12) | misura 2 sulle 98 su Streamlit non completata due volte il 06/12: risultato perso alla riconnessione; quattro tentativi falliti in tutto, ultime 49 non misurate (07/12) | `coda.md`, "Fermata 5, giro 5.3 (06/12/2026)", voce 7; `piano-fermata-5.md` §0.4, §6 punto 15 | U, C |
| 86 | Quali bandi generici sono pertinenti per chi chiede: deciderlo nel codice, non nel modello | stesso bando (credito d'imposta per incubatori) giudicato "non per chi chiede" in una risposta e "generico da verificare" in un'altra; osservazione del 07/12, nessuna misura | `coda.md`, "Osservazioni sulla qualità, 07/12/2026", voce 1 | C |
| 87 | Tappa 7: nella chiamata dal riquadro della scelta riusare la decisione del router della prima chiamata invece di richiamarlo | nessuno misurato; oggi il router si richiama e può decidere diversamente dalla prima volta | `coda.md`, "Tappa 7, giro 2 (09/12/2026)", voce 1; `piano-tappa-7.md`, decisione 12 | C |
| 91 | Tappa 7: dire quale bando scelto non ha avvisi, nella riga sui documenti non ristretti | nessuno misurato; oggi la riga è generica | `coda.md`, "Tappa 7, giro 3 (09/12/2026)", voce 4 | U, C |
| 92 | Tappa 7: filtro sui soli bandi scelti con avvisi più la ricerca generale per gli altri (percorso nuovo, da misurare) | nessuno misurato; con un bando senza avvisi si cerca in tutto l'archivio | `coda.md`, "Tappa 7, giro 3 (09/12/2026)", voce 5; `piano-tappa-7.md`, decisione 9 | C |
| 93 | Indicazione ricevuta il 09/12/2026: tra le fonti nuove, prima i ministeri (soprattutto i bandi per i comuni, che non stanno su incentivi.gov); il privato (fondazioni, banche, associazioni) dopo, perché ogni soggetto ha sito, accessi e formati propri. Vedi `piano-fonti-burt-ministeri.md`. È un'indicazione sull'ordine, non una condizione (legata alle righe 65 e 68) | nessuno misurato | `coda.md`, "Piano Docker, giro 1 (09/12/2026)", voce 1 | D |
| 94 | Interruttori letti da variabili d'ambiente invece che dal commit del ramo di prova: da riaprire quando la demo va sul server. (10/12/2026) Fatta nel giro F1 con un profilo unico (riga 110) | nessuno misurato | `coda.md`, "Piano Docker, giro 1 (09/12/2026)", voce 2; `piano-docker.md` §3, strada B | C |
| 96 | Tappa 7: i bandi che la risposta dichiara non pertinenti compaiono tra i citati con il tasto "Seleziona" (legata alla riga 78) | prova a mano del 10/12, nessuna misura | `coda.md`, "Tappa 7, giro 4 (10/12/2026)", voce 2 | C, U |
| 98 | Grafica della pagina da rivedere nel suo insieme, forse non su Streamlit; "Dati numerici" richiudibile anche sulla demo quando passerà al motore nuovo | prova a mano del 10/12, nessuna misura | `coda.md`, "Tappa 7, giro 4 (10/12/2026)", voce 5 | U |
| 99 | Tappa 7: condizione della riga sui documenti non ristretti da dividere in due (bando scelto senza avvisi oppure nessun motore) quando la demo passerà al motore nuovo (legata alla riga 91) | nessuno misurato; sulla demo oggi l'interruttore è spento | `coda.md`, "Tappa 7, giro 4 (10/12/2026)", voce 6 | U, C |
| 101 | Passo 20: scrittura del registro attraverso una funzione del database (solo `EXECUTE` all'utente dell'app, controllo dei campi anche nel database) | nessuno misurato; da valutare se compaiono righe di riempimento | `coda.md`, "Passo 20, giro 1 (10/12/2026)", voce 2; `piano-passo-20.md` §11 | C |
| 113 | Le righe INFO dell'app non compaiono nei registri (l'app non configura i log): `basicConfig` a livello INFO, o le righe utili alzate a WARNING | nessuno misurato; la riga INFO di `registra_avvio` non si vede | `coda.md`, "Un'app sola, giro F1 (10/12/2026)", voce 3 | C |

**Conti.** 67 righe: punto 1, 7; punto 2, 5; punto 3, 3; punto 4, 1;
punto 5, 20; parcheggio, 31 (dal 03/12/2026, con la riga 47 al punto 5;
prima punto 5, 19; parcheggio, 32). Le righe 36-67 ne raggruppano più d'una: le
voci aperte trovate nella coda sono circa 160. (05/12/2026) Con le note
dell'incontro del 04/12/2026, righe 68-75: 75 righe; punto 5, 22 (righe
68 e 69); parcheggio, 37 (righe 70-75). (05/12/2026) Con la decisione
sulla lettura dei siti, righe 76-77: 77 righe; punto 5, 23 (riga 76);
parcheggio, 38 (riga 77). (06/12/2026) Con il giro 5.3 della fermata 5,
righe 78-83: 83 righe; parcheggio, 44 (righe 78-83). (06/12/2026) Con
l'esito della misura 2 sulle 98, riga 84: 84 righe; parcheggio, 45. (07/12/2026) Con
la chiusura della fermata 5, riga 85: 85 righe; punto 4, 2 (riga 85). La riga 81 riguarda
i documenti, non risposte o app: tipo "documenti".
(09/12/2026) Con le osservazioni sulla qualità del 07/12 e il giro 2 della
tappa 7, righe 86-87: 87 righe; parcheggio, 47 (righe 86-87). Due
osservazioni del 07/12 sono casi aggiunti a righe esistenti, la 37 e la
59, non righe nuove.
(09/12/2026) Con il giro 3 della tappa 7, righe 88-92: 92 righe; punto
2, 8 (righe 88-90, da fare alla chiusura della tappa); parcheggio, 49
(righe 91-92).
(09/12/2026) Con il giro 1 del piano Docker, righe 93-94: 94 righe;
parcheggio, 51 (righe 93-94).
(10/12/2026) Con il giro 4 della tappa 7, righe 95-99: 99 righe; punto
5, 25 (righe 95 e 97); parcheggio, 54 (righe 96, 98 e 99). Un'altra
osservazione del 10/12 è un caso aggiunto alla riga 37, non una riga
nuova.
(10/12/2026) Con il giro 1 del passo 20, righe 100-101: 101 righe; punto
4, 3 (riga 100, "prima del pilota"); parcheggio, 55 (riga 101).
(10/12/2026) Con i giri 2 e 3 del passo 20, righe 102-104 (le 102 e 103
erano state aggiunte con il giro 3 senza una riga qui; la 104 è la voce
del giro 2 su `stato_registro.py`): 104 righe; punto 3, 6 (righe 13-15 e
102-104). Alla chiusura della tappa 7 è fatta la riga 90 (documenti);
le righe 88 ("EU" in grassetto) e 89 (errori del servizio scritti due
volte) sono codice e restano aperte.
(10/12/2026) Con il piano verso la demo, righe 105-110, in una sezione
nuova, "Verso la demo (proposta del 10/12/2026)", finché l'ordine proposto
non è approvato: 110 righe. Righe 9 e 26 annotate, non spostate.
(10/12/2026) Con il primo giro della parte A e il giro F1, righe 111-113:
113 righe; "Verso la demo", 8 (righe 105-112; il piano è approvato, il
titolo della sezione resta com'era); parcheggio, 56 (riga 113). Righe 94
e 110 annotate: la 94 è fatta nel giro F1.
(11/12/2026) Con il piano del carico e i giri A2 e A3, righe 114-126, tutte
nella sezione "Verso la demo": 126 righe; "Verso la demo", 21 (righe
105-112 e 114-126); parcheggio, 56. Righe 114-115 dal piano del carico,
116 dal giro A2, 117-119 dalla preparazione del giro A3, 120-122 dal
campione della fermata 4, 123-126 dalla fermata 5. Le righe 114-119 erano
state aggiunte il 10/12 senza una riga qui.
(11/12/2026) Con la fermata 0 del giro A4, riga 127, nella sezione "Verso
la demo": 127 righe; "Verso la demo", 22. Con la fermata 2, righe 128 e
129: 129 righe; "Verso la demo", 24. Con la fermata 4, righe 130-133:
133 righe; "Verso la demo", 28.

## Voci doppie o in contraddizione nella coda (non risolte)

Doppie:
- Soluzione strutturale: "Fermata 4", voce 5, e "Idee", voce 3 (la
  seconda lo dichiara).
- Falsi rossi del verificatore: "Fermata 4", voci 7 e 11.
- Domanda al verificatore in `prova_insieme.py`: "Fermata 4", voci 3, 4 e 7.
- Elenco dei bandi con avvisi al router: "Fermata 2", 2.3 voce 3, e
  chiusura voce 2.
- Correzioni a mano protette dalla riestrazione: "Prossimi passi", voce 3;
  "In coda", voce 10; "Pulizia dei dati".
- `riferimento_atto` di Punti Digitale: "Prossimi passi", voce 6;
  "Pulizia dei dati" (due volte); K8 in `controllo-dati-contro-avvisi.md`.
- Apistici, più scadenze e più azioni: "Pulizia dei dati" (due volte);
  "Bandi a più finestre"; "Passo 19d", punto 7.
- Fondo di garanzia per le energie rinnovabili e Tax credit cinema 2024:
  ciascuno in "In coda" e in "Pulizia dei dati".
- Date in formato tecnico (tre voci) e urgenza delle scadenze (due voci).
- Soglie di popolazione nel codice: tre voci, tutte passo 8.
- Registro delle fonti (quattro voci) e copertura dell'archivio (quattro
  voci).
- Scheda per bando: "Disegno dell'app", "Prossimi passi", voce 1, e le
  strade del 19d.
- Misura della memoria dell'app vera: "Prova di memoria", voce 7, e
  "Fermata 1", voce 16.
- Requisiti citati ma non contenuti ("Fermata 4", voce 14) e documenti
  richiamati dal bando ("Parcheggio", voce 14).

In contraddizione o non aggiornate:
- **Salvataggio delle domande**: la voce del 19/11 ("solo quando
  l'utente preme il tasto") contro l'idea del 03/12. **Chiusa oggi** dalla
  decisione delle 14:44 (si salvano tutte), scritta nella stessa voce.
- **Avvisi online**: in `docs/roadmap.md`, "Decisioni prese", la voce del
  20/11 ("su Postgres entrano solo dopo" il 19d) resta come era, e il
  divieto di CLAUDE.md ("Mai") cita ancora il "non lo trovo"; la
  decisione del 03/12 li supera (testo proposto per CLAUDE.md nel
  rapporto del giro 5.0). **Chiusa il 03/12/2026, giro 5.1**: voce di
  "Mai" riscritta in CLAUDE.md e nota datata sotto la voce del 20/11 della
  roadmap.
- **Versione 1 delle istruzioni**: in "Fermata 4", voce 12, è ancora "se
  passa la regressione"; l'esito (non passa) è in `piano-19e.md`, non
  nella coda.
- **Riordinatore**: nel 19d "da ridurre e misurare su Streamlit prima di
  adottarlo", mentre c-LR, che lo comprende, è la configurazione adottata.
- **k=15** detto "candidato" nel 19d, mentre la regola usa k=10, senza
  una decisione scritta.
- **Stato del 19d**: "in chiusura" in una voce, "chiuso il 23/11" in
  un'altra.
- **Rimedio 3** (chiamata a un modello piccolo alla domanda) contro il
  vincolo "chiamate al modello solo al caricamento" delle strade del 19d.
- **Prossima finestra**: "`interrogazioni_bandi.py` calcola già la
  prossima finestra" ("Riscontro del consulente pilota") contro "l'app
  mostra l'ultima scadenza" ("Bandi a più finestre").
- **Citazioni**: solo l'etichetta con le fonti in fondo ("Citazioni
  ripetute") contro la frase esatta accanto a ogni dato ("Passo 19e,
  rimedio 1").
- **`dalla_domanda`**: esclude date e importi per scelta ("Verificatore
  per categoria") ed è "troppo stretto" alla prima risposta vera
  ("Risposte vere sulla demo").
- **Toscana Art Bonus**: "da estrarre quando esce l'avviso" ("Prima della
  demo"), ma il 24/11 l'avviso è stato scartato come "non è un bando".
- **Toscana diffusa**: tre bandi in "Parcheggio", voce 14; due, e altri,
  in "Fermata 4", voce 14.
- **Correzioni del 24/11**: date come aperte in due punti di "Prossimi
  passi" e come applicate più sotto, senza "superato".
- Stato non chiaro: "Forme vicine anche dopo 'altro:'" ("Parcheggio",
  voce 9, approvata il 21/11); "Perché Chroma ordina meglio di Postgres"
  ("In coda"), forse superata dal motore in memoria; "regola della parola
  sola" ("Fermata 2", chiusura, voce 4).
