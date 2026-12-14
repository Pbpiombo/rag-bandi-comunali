# Piano verso la demo (10/12/2026)

**Approvato il 10/12/2026**, con le decisioni della sezione "Decisioni
sul piano del 10/12/2026" (V1 con una modifica, V17 rimandata). Primo
giro della parte A fatto lo stesso giorno: sezione A.8. Giro F1 fatto lo
stesso giorno: sezione F.7. **Piano operativo del carico: sezione A.9,
PROPOSTA da approvare** (10/12/2026).

**PROPOSTA da approvare.** Scritta il 10/12/2026 su consegna di chi
mantiene il progetto; nessun codice, nessuna chiamata al modello, nessuna
rete, nessun Postgres, nessun Chroma aperto. Le domande salvate nel
registro non sono state lette (D10 del passo 20).

Letti: `docs/roadmap.md`, `docs/coda.md` (corpo di prova, taglio a
livelli, lettura dei siti, passo 20), `docs/candidati-pdf-aperti.md`,
`docs/candidati-pdf-scaduti.md`, `docs/piano-fonti-burt-ministeri.md`
(sezione 3.2), `docs/piano-fermata-1.md` e `docs/piano-fermata-5.md`
(motore, archivi, contesti, `chunk_motore`, misure), `docs/piano-passo-20.md`
(sezioni 2.3, 4, 6, 12), `docs/modifiche-in-attesa.md`, CLAUDE.md; le teste
di `scripts/ingestione/carica_avvisi.py`, `archivio_postgres.py`,
`esporta_contesti.py`, `elenco_pdf_bandi.py` e di
`scripts/diagnostica/genera_contesti.py`; il file dei contesti generati
(`..\dati-grezzi\prova\19d\contesto\contesti.jsonl`, solo i conteggi e i
costi).

## Decisioni di chi mantiene il progetto del 10/12/2026 (si applicano)

1. Il miglioramento dell'app verrà soprattutto dalle segnalazioni di chi
   userà la demo su casi reali. Il lavoro è portare la demo in condizione
   di essere usata: più bandi con il documento, più fonti, segnalazioni
   che funzionano (passo 20, già acceso). Nessun grande insieme di
   domande controllato a mano: le domande vere arriveranno dal registro.
2. Possibile collaborazione con un **ente esterno** (fonti, storico di
   bandi, domande reali). Si prepara il posto e il formato; **nessun passo
   aspetta quel materiale** e tutto funziona anche se non arriva.
3. Il passo delle tre voci è rimandato (`docs/piano-tre-voci.md`, "Prova
   a secco del 10/12/2026").
4. **Bandi aperti**: i loro avvisi entrano nell'archivio dell'app di
   prova, con il taglio di oggi. Per questi cade la decisione 6 del
   25/11/2026 ("nessun avviso nuovo e nessun contesto nuovo prima del
   taglio a livelli"): la demo non aspetta il taglio a livelli; quando il
   taglio cambierà, si ricaricano.
5. **Bandi vecchi e scaduti**: solo in un corpo di prova separato
   (cartella, registro e Chroma a parte, fuori dal repository, mai
   Postgres, mai mostrati agli utenti). Piccolo: lo storico esterno, se
   arriva, lo sostituisce o lo allarga. Nella prova si trattano come se
   fossero aperti, senza cambiare i dati.
6. Il controllo a mano lo fa chi mantiene il progetto dove l'app cita
   pagina e documento: apre e verifica.
7. **Un'app sola** (aggiunta dello stesso giorno): quando ci sarà il
   server, l'app ufficiale si costruisce da `main` con motore nuovo,
   avvisi, selezione e salvataggio accesi, e il doppio binario finisce.
   Fino ad allora l'app di prova resta quella di oggi e la demo su
   Streamlit resta com'è. Parte F.

## Decisioni sul piano del 10/12/2026

Prese da chi mantiene il progetto sulla tabella "Decisioni che servono da
chi mantiene il progetto" in fondo a questo documento.

| # | Decisione |
|---|---|
| V1 | **Approvata con una modifica.** Dopo il primo giro della parte A (lo scarico, A.8) si fa **F1** (gli interruttori letti dalle variabili d'ambiente, F.4), **poi** il carico (A3, A4). Il resto dell'ordine come raccomandato: A, C1, prima fonte nuova, B |
| V2 | Approvata: si scaricano i 20 file; si caricano solo quelli non scaduti alla data del carico |
| V3 | Approvata: il robots.txt di `arti.toscana.it` si legge (fatto il 10/12, A.8); i due file solo se consentito |
| V4 | Come raccomandata: limite di riferimento 3072 MB letti dal contenitore; da confermare da dove viene il 2,7 GB |
| V5 | Come raccomandata: recupero sulla taratura del 19d senza modello; misure 3 e 4 e identità degli ordini sulle 21 domande della fermata 5, non sul controllo |
| V6 | Come raccomandata: `chunk_motore` rifatta intera in una transazione, con l'app ferma, poi protezione e permessi; copia prima |
| V7 | Come raccomandata: corpo di prova di 15 bandi dai siti già letti, Regione oltre il tetto di 4 (7), con i contesti |
| V8 | Come raccomandata: data di riferimento nel passato, una per domanda; nessun interruttore |
| V9 | **Prima fonte nuova: il MIT** |
| V10 | Come raccomandata: pagina HTML statica con i collegamenti alla pagina del PDF, CSV dei giudizi |
| V11 | Come raccomandata: un terzo delle righe di controllo, scelto dall'impronta di `id_risposta` |
| V12 | Come raccomandata: il testo di C.3 |
| V13 | Come raccomandata: `..\dati-esterni\<consegna>\` con `LEGGIMI.txt` |
| V14 | Come raccomandata: A 5 giri, B 3, C 3, F 4 più F0; costi ai tetti della tabella |
| V15 | **Approvata**: variabili d'ambiente con valore predefinito spento e lettura stretta, più un file degli interruttori ufficiali versionato; immagine da `main`. (10/12/2026, giro F1) **Precisata**: una sola variabile, `RAG_PROFILO`, che sceglie un profilo da `PROFILI` in `src/config.py` (il "file ufficiale versionato"); nessuna variabile per interruttore (F.7) |
| V16 | **Approvata**: `PROVA_ORDINI` e `DIAGNOSI_ONLINE` spenti nell'app ufficiale |
| V17 | **Rimandata.** La demo resta su `main`, con gli interruttori spenti per difetto (V15): nessun ramo congelato per ora (F0 non si fa) |

---

## Parte A. Avvisi dei bandi aperti nell'app di prova

### A.1 Che cosa si scarica

Dallo studio `docs/candidati-pdf-aperti.md` (35 bandi aperti senza
avviso; 21 con un PDF che sembra l'avviso, **20 file**):

| Lotto | File | Siti | robots.txt annotato | Bandi (righe dello studio) |
|---|---|---|---|---|
| 1 | 14 | `www301.regione.toscana.it` (12), `www.regione.toscana.it` (2) | www301: assente (pagina HTML al posto del robots.txt, 19/11), 15 file su 15 scaricati il 19/11; www: letto il 24/11, pagine e `/documents/` consentite | 6-14, 16-18, 27, 34, 35 (scadenza dal 2027 o senza) |
| 1b | 4 | stessi due siti | come sopra | 20, 23, 24, 26 (scadono tra il 15 e il 31/12/2026) |
| 2 | 2 | `arti.toscana.it` | **mai letto**: prima il robots.txt | 19, 21 (scadenza 31/12/2026) |

Richieste: 3 robots.txt (i due siti già noti si rileggono, le copie
hanno 16 e 21 giorni; più `arti.toscana.it`) e 20 file, con `Lettore`:
pausa di 5 s tra due richieste allo stesso sito (`PAUSA_PREDEFINITA`),
intestazione che dichiara il progetto, ogni richiesta in `richieste.csv`,
tetti di 4 file per bando e 40 in tutto (`elenco_pdf_bandi.py`). Cartella
`..\dati-grezzi\avvisi\<data>\`, come il 19 e 20/11. Un blocco tecnico
ferma il sito e si riporta (CLAUDE.md, "Lettura dei siti").

**Si scaricano tutti e 20, si caricano solo quelli non scaduti alla data
del caricamento** (decisione V2): i quattro del lotto 1b e i due di Arti
scadono entro il 31/12 e, caricati dopo, servirebbero pochi giorni o
nessuno.

### A.2 Come si controlla che il PDF sia l'avviso giusto

1. **Prima dello scarico**: etichetta del collegamento e nome del file
   (fatto nello studio: "avviso", "bando", "testo del bando").
2. **Dopo lo scarico, senza modello**: `scripts/diagnostica/ispeziona_pdf.py`
   per pagine, testo estraibile (un PDF fatto di immagini non ha testo e
   va riportato: l'OCR non c'è) e prima pagina; controllo meccanico che
   numero e data del decreto del nome del file compaiano nelle prime
   pagine, e che il titolo del bando (parole distintive, `parole_titolo`)
   compaia nel testo. Un file che non passa resta scaricato ma non si
   registra.
   **Regola nuova per i lotti dopo il primo** (decisione di chi mantiene
   il progetto del 10/12/2026, dopo il lotto 1: il numero del decreto non
   distingue, perché gli allegati non lo riportano, A.8): l'allegato del
   nome del file ("Allegato A", "Allegato 1") compare in testa alla prima
   pagina, e il titolo del collegamento sulla pagina del bando si ritrova
   nella prima pagina. Un file di una pagina senza sezioni di un avviso è
   un **segnaposto** (come l'allegato oscurato del lotto 1) e non si
   registra. Il numero e la data del decreto restano un segnale in più,
   non una condizione.
3. **A mano, da chi mantiene il progetto**: la prima pagina di ogni file
   (circa un minuto a file, 14-20 minuti), con un foglio che dà per ogni
   file il bando, il collegamento alla pagina ufficiale e l'esito dei
   controlli del punto 2. Tre casi chiedono una scelta: la riga 10
   (avviso del 2024 o del 2026), le righe 8 e 9 (stesso file della 10,
   prorogato), la riga 24 dello studio (decreto con "bando" nel nome, non
   un avviso dichiarato).
4. **Registro**: `registra_avvisi` con un `--data` in più, come dice
   CLAUDE.md; classe e uso decisi come per i 17 file di oggi.

### A.3 Caricamento con il taglio di oggi

Stessa catena del 19c-19e, nell'ordine:
1. **copia di sicurezza** del Chroma locale e del file dei contesti
   (`data/db/chroma/`, `data/db/contesti_avvisi.jsonl`) in
   `..\dati-grezzi\backup\<data>\`;
2. **estrazione e frammenti** (`carica_avvisi --prova`, poi senza):
   premesse tolte fino a "DECRETA", pulizia, taglio di sempre (1500
   caratteri, 250 di sovrapposizione), controllo dei numeri;
3. **vettori**: il modello locale degli embedding, nessun costo;
4. **contesti scritti dal modello** (`genera_contesti`, Haiku 5.5,
   documento in cache), controlli (`--controlla`), file dei contesti
   (`esporta_contesti`);
5. **`chunk_motore`**: `archivio_postgres --stato`, poi la tabella rifatta
   con tutte le righe (Chroma più contesti), poi `--controlla` (Chroma e
   `chunk_motore` identici). La tabella `chunk` della demo non si tocca
   (CLAUDE.md, "Mai").

**Codice da cambiare prima (giro A1, da proporre file per file).** Gli
script sono scritti per i 17 file del 19d e non per un archivio che
cresce:
- `elenco_pdf_bandi.py`: la lista dei bandi da un file (oggi
  `PRIMA_PROVA` e `BANDI_AGGIUNTI` nel codice);
- `genera_contesti.py`: legge i 871 frammenti fissi della misura
  (`..\dati-grezzi\prova\19d\v0\frammenti.json`, `NUMERO_FRAMMENTI =
  871`) e scrive nella cartella del 19d: serve un ingresso per i
  frammenti nuovi, con le stesse istruzioni (stessa impronta) perché i
  contesti vecchi e nuovi siano dello stesso tipo;
- `esporta_contesti.py`: oggi esporta "i contesti della misura"
  (`contesti_della_misura`); deve aggiungere quelli nuovi senza cambiare
  i vecchi;
- `archivio_postgres.py --scrivi` si ferma se `chunk_motore` esiste:
  serve un modo per rifarla (sezione A.5).

### A.4 Quanto: frammenti, costi, memoria

- **Frammenti stimati: circa 1.000** (da 400 a 2.000). Base: i 17 file
  di oggi hanno dato 871 frammenti, da 2 a 157 per file, mediana 41,
  media 51; i 20 file nuovi sono quasi tutti allegati di decreti della
  Regione, simili a quelli di oggi. Con i soli 14 del lotto 1, circa 700.
  L'archivio passa da 1.187 righe (871 di avvisi, 316 di documenti di
  sempre) a circa 2.200.
- **Contesti**: la generazione del 21/11 è costata **0,5675 $ per 871
  frammenti** (somma di `costo_dollari` nel file dei contesti), circa
  0,00065 $ a frammento con Haiku 5.5 e il documento in cache. Per 1.000
  frammenti **circa 0,65 $**, più una prova su un file (0,10 $). **Tetto
  proposto: 1,50 $.**
- **Altre chiamate al modello**: nessuna nel caricamento. Le misure online
  (A.6) costano come quelle della fermata 5: circa 1,05 $ per 21 domande.
- **Memoria dell'app**: oggi il picco misurato è circa 1810 MB (`VmHWM`,
  21 domande, `docs/piano-fermata-5.md`, sezione 0.4), con il limite di
  3072 MB letto dal contenitore nella prova di memoria (la consegna dice
  2,7 GB: è il valore massimo citato per un'altra offerta in
  `docs/coda.md`, "Prova di memoria"; da chiarire, decisione V4). La
  memoria quasi tutta è dei modelli (embedding e riordinatore), non
  dell'archivio: un frammento in più pesa il vettore (384 numeri, 1,5 kB),
  il testo con il contesto (circa 2-3 kB) e la sua parte dell'indice per
  parole. Per 1.000 frammenti **stimo da 20 a 60 MB in più**, cioè circa
  1,85-1,9 GB. Stima, non misura: la misura 4 si rifà (A.6).
- **Limite già scritto**: il motore in memoria è "provvisorio fino al
  taglio a livelli o a qualche migliaio di frammenti" (decisione del
  25/11, `docs/roadmap.md`). Con circa 2.200 frammenti ci si avvicina;
  con le fonti nuove si supera. Da decidere allora, non ora.

### A.5 Postgres

`chunk_motore` si rifà intera in **una transazione** (togli e scrivi),
non si aggiunge riga per riga: così la tabella è sempre o la vecchia o la
nuova, e `--controlla` la confronta tutta con il Chroma. Dopo la
riscrittura:
- **la protezione per righe e i permessi si riapplicano**: oggi la
  protezione su `chunk_motore` è stata accesa a mano il 04/12/2026; una
  tabella rifatta nasce senza. Va nello stesso giro, con le istruzioni
  scritte prima (segnaposti, nessun nome di utente);
- **l'app di prova si riavvia**: carica l'archivio all'avvio (catena in
  cache), e il registro del passo 20 prende la nuova impronta
  dell'archivio da sola (sezione 2.3 del piano del passo 20);
- la copia di sicurezza di `chunk_motore` si fa prima (oggi
  `--copia-chunk` copia solo `chunk`: serve la stessa per `chunk_motore`).

### A.6 Che cosa si rimisura

Il motore non cambia; cambia l'archivio. La regola di CLAUDE.md ("la
rimisura è l'identità degli ordini") vale per l'archivio nuovo.
- **Recupero, senza modello, in locale**: la misura del 19d sulla metà di
  **taratura** (non sul controllo), prima e dopo il carico, per vedere se
  i frammenti nuovi tolgono posti ai bandi di prima. Regola: stessi
  trovati o al più 2 in meno: si va avanti; di più: ci si ferma e si
  porta il numero.
- **Identità degli ordini PC contro app di prova**: oggi si misurava
  sulle serie del 19d (147 del controllo), con il limite di circa 49
  domande per volta online. Propongo di rifarla sulle **21 domande delle
  misure 3 e 4** della fermata 5, scritte fuori dagli insiemi, invece che
  sul controllo, che si legge solo con un via (decisione V5).
- **Tempi e memoria** (misure 3 e 4 della fermata 5): 21 domande di fila
  sull'app di prova; mediana del recupero sotto 10 s, nessun riavvio,
  memoria massima annotata. Circa 1,05 $.
- Il numero "77 su 98" del 19d descrive l'archivio di prima: non si cita
  più per l'archivio nuovo senza una misura nuova.

### A.7 Giri della parte A

| Giro | Che cosa | Rete | Modello | Postgres in scrittura |
|---|---|---|---|---|
| A1 | codice degli script (A.3), test, mutazioni; nessun dato | no | no | no |
| A2 | robots.txt e scarico dei 20 file; controlli A.2; tuo controllo della prima pagina; registro | **sì** (Manual) | no | no |
| A3 | copia di sicurezza, carico nel Chroma locale, contesti, controlli, file dei contesti; recupero sulla taratura | no | **sì**, ≤ 1,50 $ (Manual) | no |
| A4 | copia di `chunk_motore`, tabella rifatta, protezione e permessi, `--controlla`; riavvio dell'app di prova; misure 3 e 4 e identità sulle 21 | no | sì, circa 1,05 $ (Manual) | **sì** (Manual) |
| A5 | margine | | | |

**Tetto: 5 giri.**

(10/12/2026) Il giro 1 è stato lo scarico del lotto 1 (A.8); i giri del
carico sono riscritti in A.9.7, con lo stesso tetto.

### A.8 Primo giro: scarico del lotto 1 (10/12/2026)

**Giro 1 di 5 della parte A.** Consegna di chi mantiene il progetto del
10/12/2026: solo lo scarico del lotto 1 (`docs/candidati-pdf-aperti.md`)
e la lettura dei robots.txt dei siti nuovi dello studio. Niente carico,
niente contesti, niente archivio; nessuna chiamata al modello, nessun
Postgres, nessun Chroma aperto, nessun file che l'app o i test leggono
toccato (registro degli avvisi compreso). L'ordine di A.7 è cambiato: lo
scarico viene prima del codice di A1, perché si è fatto senza toccare
gli script del repository.

**Strumento.** Tre script fuori dal repository, in
`..\dati-grezzi\strumenti\scarico-2026-12-10\`, che usano le funzioni del
progetto senza cambiarle:
- `piano.py` (senza rete): per i 15 bandi del lotto 1, la pagina salvata
  il 23/11 in `..\dati-grezzi\scansioni\`, tagliata alla prima riga con
  "faq" o "frequent" come nello studio (la parte dopo non si legge), i
  collegamenti con `link_ai_documenti`, il file atteso dal numero di
  decreto dello studio. Nessuna pagina si è richiesta di nuovo;
- `scarica.py`: i 14 file con `Lettore` (intestazione del progetto,
  robots.txt prima di tutto, 5 s tra due richieste allo stesso sito,
  `richieste.csv`, tetto di 20 MB a file, solo PDF). Più stretto del
  `Lettore` per la consegna: al più un nuovo tentativo su un errore
  temporaneo, nessuno su un 429; 401, 403 o 429 fermano il sito; più di
  tre fallimenti di fila sullo stesso sito, o un file non PDF, fermano
  tutto;
- `verifica.py` (senza rete): il controllo meccanico qui sotto, il file
  per il controllo a mano e le righe di registro proposte.

Per la riga 27 la pagina ha due collegamenti allo stesso file, uno con un
indirizzo rotto ("http://https://…", già notato nello studio): si è
preso quello valido.

**Richieste: 20**, tutte al primo tentativo: 6 robots.txt e 14 file.
**14 file su 14 scaricati**, codice 200, `application/pdf`, contenuto che
comincia con `%PDF`. Nessun sito fermato, nessun captcha, nessun 403 o
429, nessuna eccezione al robots.txt usata. Cartella:
`..\dati-grezzi\avvisi\2026-12-10\` (`file\<id del bando>\`,
`richieste.csv`, `robots\`, `esiti_scarico.json`).

**Controllo meccanico.** Regola scritta prima di guardare i file: per
ogni decreto citato in `bandi.riferimento_atto` (il primo e le
modifiche), numero e data nelle prime 3 pagine; quota delle parole del
titolo del bando (`parole_titolo` del recupero) nelle prime 3 pagine.
"Corrisponde" se un decreto della scheda ha numero e data nelle prime
pagine e la quota del titolo è almeno 0,6; "non corrisponde" se il file
non ha testo, o se nessun numero di decreto compare e la quota è sotto
0,3; "dubbio" negli altri casi. Aggiunta **dopo** aver visto il primo
esito, e dichiarata qui: un file di una pagina con meno di 500 caratteri
è un segnaposto, "non corrisponde".

**Esito: 0 corrisponde, 13 dubbio, 1 non corrisponde.** Il controllo
dell'atto non distingue: i 13 file sono **allegati** dei decreti e non
riportano il numero del decreto che li approva (in tutto il testo, il
numero compare in un solo file, la riga 27, a pagina 39). Il "dubbio"
viene da lì, non dal contenuto. Due segnali in più, solo informativi, che
non cambiano l'esito: l'allegato del nome del file ("Allegato A",
"Allegato 1") in testa alla prima pagina (11 su 13; la riga 11 comincia
con "AVVISO PUBBLICO", la riga 35 non ha un allegato nel nome) e le
modifiche citate dalla scheda posteriori al decreto del file (righe 6 e
14).

| Righe dello studio | Atto (dal nome del file) | Pagine | Byte | sha256 (inizio) | Sezioni di un avviso | Titolo | Allegato in testa | Esito | Modifiche posteriori nella scheda |
|---|---|---|---|---|---|---|---|---|---|
| 6 | Decreto n. 10659 del 19/05/2023, Allegato A | 14 | 870.108 | `2def244de286` | 4 su 5 | 57% | sì | dubbio | 270 del 25/01/2025 |
| 7 | Decreto n. 22299 del 21/10/2025, Allegato A | 17 | 297.958 | `9f956c5afa20` | 4 su 5 | 86% | sì | dubbio | |
| 8, 9, 10 | Decreto n. 25139 del 11/11/2024, Allegato A | 1 | 773 | `469e5d142704` | 0 su 5 | 33% | no | **non corrisponde** | |
| 10 | Decreto n. 20652 del 18/09/2026, Allegato A | 21 | 337.000 | `c8727bc506b4` | 5 su 5 | 75% | sì | dubbio | |
| 11 | Decreto n. 23619 del 20/10/2026, Allegato A | 27 | 293.234 | `d09103666a85` | 4 su 5 | 100% | no | dubbio | |
| 12 | Decreto n. 12931 del 12/06/2026, Allegato A | 44 | 431.916 | `31fa575d7487` | 3 su 5 | 100% | sì | dubbio | |
| 13 | Decreto n. 7145 del 27/03/2026, Allegato 1 | 17 | 270.435 | `0678c1d22eab` | 5 su 5 | 50% | sì | dubbio | |
| 14 | Decreto n. 13543 del 15/06/2026, Allegato A | 29 | 472.265 | `8351101f757b` | 4 su 5 | 88% | sì | dubbio | 23818 del 27/10/2026 |
| 16 | Decreto n. 10265 del 12/05/2026, Allegato A | 16 | 149.469 | `2046a1eab508` | 3 su 5 | 100% | sì | dubbio | |
| 17 | Decreto n. 22694 del 09/10/2026, Allegato A | 28 | 634.966 | `8495f0a67602` | 4 su 5 | 67% | sì | dubbio | |
| 18 | allegato A del decreto Arti 329/2026 (nome del file senza data) | 28 | 550.675 | `d57044b91c4c` | 5 su 5 | 88% | sì | dubbio | |
| 27 | Decreto n. 1246 del 23/01/2026, Allegato 1 | 45 | 1.669.608 | `8921bd3d0976` | 4 su 5 | 89% | sì | dubbio | |
| 34 | Decreto n. 4598 del 25/02/2025, Allegato 1 | 46 | 789.299 | `0b47a2cfabe0` | 4 su 5 | 100% | sì | dubbio | |
| 35 | avviso coordinato (`avviso-coord.pdf`, nessun atto nel nome) | 47 | 517.291 | `d61857fe0d28` | 4 su 5 | 100% | non applicabile | dubbio | |

Nessuna delle 14 impronte è già in `documenti_bandi.csv`. Tutti i 13
file con testo sono leggibili (testo estraibile, nessun OCR necessario).

**Il file delle righe 8, 9 e 10 non è l'avviso.** È un PDF di una pagina
che dice: «L'allegato : A_ - Avviso misure di conciliazione indipendenti
e' stato oscurato in data : 30-09-2026 in ottemperanza alle disposizioni
vigenti in materia di protezione dei dati personali». Le righe 8 e 9
restano senza avviso. La riga 10 ha l'avviso del 2026 (Decreto
20652/2026, Allegato A), il cui titolo è «Avviso pubblico per il
finanziamento di misure di conciliazione vita-lavoro a sostegno di
lavoratrici e lavoratori indipendenti», lo stesso del file oscurato: se
valga anche per le righe 8 e 9 è una decisione (sotto).

**robots.txt letti il 10/12/2026** (copie in
`..\dati-grezzi\avvisi\2026-12-10\robots\`):

| Sito | Esito | Che cosa dice per i percorsi che ci servirebbero |
|---|---|---|
| `www301.regione.toscana.it` | pagina HTML al posto del robots.txt, come il 19/11 | nessuna regola: i file di `/bancadati/atti/` si chiedono |
| `www.regione.toscana.it` | letto, uguale al 24/11 (424 byte) | `/documents/` e le pagine `/-/…` consentite; vietate ricerca, `asset_publisher`, accesso |
| `arti.toscana.it` | letto (99 byte) | solo `User-Agent: *` e le mappe del sito, nessun divieto: consentiti i due avvisi delle righe 19 e 21 (`/documents/802755/…`) |
| `cinema.cultura.gov.it` | letto (189 byte) | `User-agent: *` con `Disallow:` vuoto: tutto consentito (righe 25 e 29, pagine ancora da trovare) |
| `www.simest.it` | letto (185 byte) | divieti solo per `Mediapartners-Google*`; per gli altri nessuna regola: tutto consentito (righe 30 e 31) |
| `www.artea.toscana.it` | assente (404) | nessuna regola (compare solo come normativa della riga 16) |

Nessun sito indica un Crawl-delay: resta la pausa di 5 s. Le condizioni d'uso
scritte dei siti nuovi non sono state lette (non era nella consegna).

**Per il controllo a mano:** `..\dati-grezzi\avvisi\2026-12-10\controllo_a_mano.html`
(per ogni file: bando, collegamento alla pagina ufficiale e al file su
disco, esito e motivo, decreti cercati, parole del titolo mancanti,
sezioni, testo della prima pagina). Accanto: `controllo_meccanico.csv`
e **`registro_proposto.csv`**, le 14 righe proposte con le colonne di
`documenti_bandi.csv` (`deciso_da` "proposta", `uso` "da decidere",
`scaricato_il` 2026-12-10). Il registro vero non è stato toccato.

**Decisioni per il prossimo giro:**
1. il controllo a mano dei 13 file e l'uso di ciascuno (raccomando
   "frammenti" per quelli che la prima pagina conferma; tutti hanno da 3
   a 5 sezioni di un avviso);
2. il file oscurato delle righe 8, 9 e 10: raccomando di non registrarlo
   come avviso (al più "solo_registro", con il motivo);
3. se l'avviso 20652/2026 vale anche per le righe 8 e 9 (stesso titolo):
   da leggere a mano nel file;
4. righe 6 e 14: la scheda cita una modifica posteriore al file
   (decreto 270/2025; decreto 23818/2026). Il file scaricato può non
   essere il testo in vigore: da vedere sulla pagina ufficiale se c'è un
   testo coordinato;
5. lotti 1b (4 file) e 2 (Arti, 2 file, robots.txt che consente): non
   scaricati in questo giro; scadono entro il 31/12/2026 (V2: si scaricano,
   si caricano solo se non scaduti).

Prossimo passo secondo V1: F1, poi il carico.

### A.9 Piano operativo del carico (10/12/2026, approvato con le correzioni di A.9.12)

Scritto su consegna di chi mantiene il progetto del 10/12/2026, dopo il
giro F1. Giro di sola proposta: nessuna chiamata al modello, nessuna rete,
nessun Postgres, nessun Chroma aperto, nessun file del repository cambiato
oltre ai documenti. **Un conteggio a secco, dichiarato qui**: uno script
nella cartella temporanea della sessione (fuori dal repository e da
`dati-grezzi`) ha chiamato `frammenti_del_file` di `carica_avvisi` sugli
11 file, con SQLite aperto in sola lettura e il tokenizzatore dalla copia
su disco, senza scrivere niente; i numeri di A.9.3 vengono da lì. Letti
anche i token e i costi di `..\dati-grezzi\prova\19d\contesto\contesti.jsonl`
e le lunghezze dei 17 documenti del 19d (`genera_contesti.leggi_documenti`),
per la stima di A.9.4. Stato di partenza: `main` dopo il commit di F1;
pytest 2437 passati, 3 deselezionati, 2 xfail; ruff 11; impronta delle
istruzioni `03472bc0`.

#### A.9.1 Decisioni di chi mantiene il progetto sui 14 file (10/12/2026)

- Controllo a mano fatto da chi mantiene il progetto: 13 file sono avvisi
  veri; il file delle righe 8, 9 e 10 è il segnaposto dell'allegato
  oscurato.
- **Si caricano 11 file**: righe dello studio 7, 10 (Decreto 20652/2026),
  11, 12, 13, 16, 17, 18, 27, 34, 35.
- Righe 6 e 14: **non si caricano ora**. La scheda cita un decreto di
  modifica successivo (270 del 25/01/2025; 23818 del 27/10/2026): prima va
  trovato il testo aggiornato (A.9.9).
- Righe 8 e 9: restano senza avviso. Per loro non si usa l'avviso del 2026
  della riga 10, anche se ha lo stesso titolo.
- Regola nuova del controllo meccanico per i prossimi lotti: A.2, punto 2.
- Righe proposte del registro: approvate quelle degli 11 file, con l'uso
  proposto in A.9.2.

#### A.9.2 Registrazione degli 11 file

**Uso proposto: "frammenti" per tutti e 11.** Hanno da 3 a 5 sezioni di
un avviso, e la regola dello script (`pb.e_avviso`: almeno 3 sezioni per
un collegamento di classe avviso o consolidato) li decide da sola, con
`deciso_da` "script". Classe dal collegamento, come nel registro proposto
del 10/12: "avviso" per 10 file, "consolidato" per la riga 13 (Decreto
7145/2026, Allegato 1, che modifica il decreto 17582/2025 della scheda).
Per la riga 35, decisione V19.

**Come si registra.** `registra_avvisi` legge `elenco.csv` e
`richieste.csv` di ogni cartella. La cartella `..\dati-grezzi\avvisi\2026-12-10\`
ha `richieste.csv` ma **non `elenco.csv`**, perché lo scarico si è fatto
con gli strumenti fuori dal repository (A.8). Quindi:
1. `elenco.csv` nella cartella del 10/12, con le colonne di
   `elenco_pdf_bandi` e **le sole righe degli 11 file** (decisione V18),
   scritto da `verifica.py` degli strumenti del 10/12 (fuori dal
   repository). Lo script del registro controlla per ogni riga il nome del
   file su disco (`nome_del_file`), l'impronta, le pagine e i byte contro
   `richieste.csv`;
2. `python -m scripts.ingestione.registra_avvisi --data 2026-11-19 --data 2026-11-20 --data 2026-12-10 --controlla`:
   deve dire "diverso" con "36 file; uso frammenti: 28 file" (oggi 25
   righe, di cui 17 con uso "frammenti", più 11);
3. lo stesso senza `--controlla`, poi di nuovo con `--controlla`:
   "aggiornato";
4. lettura di alcune righe vere del CSV, non solo del riepilogo
   (CLAUDE.md).

**File del repository che cambiano.**
- `data/processed/documenti_bandi.csv`: da 25 a 36 righe, rigenerato dallo
  script, non a mano; dichiarato nel resoconto del giro;
- `CLAUDE.md`: il comando del registro con il terzo `--data 2026-12-10`;
- nessun codice, se la riga 35 resta "avviso"; con la decisione V19, una
  voce in `DECISIONI_A_MANO` di `scripts/ingestione/registra_avvisi.py`,
  con il suo test.

**Effetto prima del carico.**
- **App: nessuno.** L'app non legge il registro: legge `chunk_motore` (in
  locale il Chroma) e SQLite. Il registro dice solo che cosa
  `carica_avvisi` caricherà.
- **Test: nessuno.** `tests/test_registra_avvisi.py` lavora su cartelle
  temporanee; nessun test legge il registro vero (ricerca nei test del
  10/12/2026).
- **Script che lo leggono:** `carica_avvisi` (senza opzioni caricherebbe
  28 file: per questo il carico usa `--solo`, A.9.3);
  `misura_recupero_avvisi` (le misure che rifanno i frammenti dal
  registro, `frammenti_avvisi`, vedrebbero 28 file invece di 17: la misura
  R1 di A.9.6 non usa quella strada); `genera_contesti.leggi_documenti` ed
  `esporta_contesti` (saltano i file che non stanno nei frammenti fissi
  del 19d: non si rompono, ma non vedono i nuovi; per questo il codice di
  A.9.4); `controlla_fatti` (il foglio dei fatti del 19d: non si rilancia
  dopo la registrazione senza un motivo).

#### A.9.3 Estrazione e taglio con il codice di oggi

Catena di `carica_avvisi` invariata: lettore pypdf, premesse tolte fino
alla riga "DECRETA" (nessuno degli 11 ce l'ha: sono allegati), pulizia
(righe ripetute, contatti di persone, parole spezzate), taglio di 1500
caratteri con 250 di sovrapposizione e ricucitura prudente, controllo dei
numeri, metadati da `bandi` e dal registro. Si carica **con `--solo` per
ciascuno degli 11 file** (impronta sha256): i 17 file di oggi non si
riscrivono, e i loro frammenti, vettori e contesti restano quelli misurati.

**Conteggio a secco del 10/12/2026** (non una stima):

| Riga | Bando | Pagine | Frammenti | Tabella probabile | Pagine saltate | Numeri non trovati | Contatti tolti |
|---|---|---|---|---|---|---|---|
| 7 | voucher formativi just in time 2.0 | 17 | 42 | 2 | nessuna | 0 | 2 |
| 10 | conciliazione, voucher per servizi ai familiari | 21 | 60 | 0 | 2 (indice) | 1 | 3 |
| 11 | conciliazione, piani di welfare aziendale | 27 | 69 | 2 | 2 (indice) | 0 | 2 |
| 12 | assegno formazione GOL | 44 | 110 | 1 | 2, 3 (indice) | 3 | 0 |
| 13 | dopo la laurea, progetti di orientamento | 17 | 50 | 1 | nessuna | 0 | 3 |
| 16 | aiuti per acquisto di riproduttori | 16 | 45 | 5 | nessuna | 0 | 0 |
| 17 | percorsi formativi per operatore forestale | 28 | 75 | 0 | nessuna | 0 | 1 |
| 18 | datori di lavoro, tirocinanti under 35 | 28 | 68 | 7 | 2 (indice) | 0 | 0 |
| 27 | spese di emissione di obbligazioni | 45 | 124 | 2 | 2, 3 (indice) | 1 | 0 |
| 34 | turismo, abbattimento degli interessi | 46 | 128 | 4 | 2, 3, 4 (indice) | 0 | 0 |
| 35 | voucher aziendali per la formazione continua | 47 | 122 | 1 | 2 (indice), 3 (corta) | 1 | 2 |
| | **Totale** | **336** | **893** | **25** | 12 | **6** | 13 |

- **893 frammenti** (la stima di A.4 per i 14 del lotto 1 era circa 700):
  da 42 a 128 per file, media 81, perché i file nuovi sono più lunghi (in
  media 85.000 caratteri di testo pulito, contro 54.000 dei 17 di oggi).
  L'archivio passa da 1.187 righe a **2.080** (1.764 di avvisi, 316 di
  documenti di sempre).
- **Pagine scansionate: nessuna.** Tutte le 336 pagine hanno testo
  (nessuna sotto 200 caratteri); l'OCR non serve. Le regole di sempre
  saltano 11 pagine d'indice e una troppo corta.
- **Tabelle**: 25 frammenti su 893 (2,8%) hanno una "tabella probabile"
  (righe brevi con cifre), soprattutto nelle righe 18 (7) e 16 (5). Il
  taglio di oggi le tratta come testo; nessun trattamento nuovo prima del
  taglio a livelli (passo 24). Il controllo dei numeri le copre: una cella
  fusa ("B140.000,00" da "B1 40.000,00") non passa.
- **Numeri non trovati: 6.** Si leggono uno per uno nel rapporto di
  `--prova` prima di scrivere nel Chroma. Regola scritta prima: un anno,
  un numero con "/anno" o un riferimento normativo ricucito da righe
  spezzate si carica; un importo, una percentuale o una data che il
  frammento scrive diversamente dalla pagina ferma quel file, che non si
  carica in questo giro e si riporta.
- **Token**: 780 frammenti su 893 superano i 128 token che il modello di
  embedding vede. Vale anche per gli avvisi di oggi: è il limite noto che
  contesti e ricerca per parole compensano e che il taglio a livelli
  affronta.

#### A.9.4 Contesti scritti dal modello

- **Modello**: Haiku 5.5 (`claude-haiku-5-5`, `MODELLO` di
  `genera_contesti`), con le stesse istruzioni (stessa impronta) dei
  contesti del 21/11, perché vecchi e nuovi siano dello stesso tipo;
  sforzo "low", `max_tokens` 600, documento in cache, un documento alla
  volta.
- **Chiamate: 893**, una per frammento, più i rifacimenti dei contesti
  troncati (una volta sola) e la prova su un file, la riga 16 (45
  frammenti, il file più piccolo). In tutto circa 950.
- **Costo stimato: circa 0,60 $**, più circa 0,03 $ per la prova. Calcolo
  dai token veri del 21/11 (871 frammenti, 0,5675 $: 36,9 milioni di
  token letti dalla cache, 0,42 scritti in cache, 0,45 in ingresso, 0,20
  in uscita): circa 2,3 caratteri per token e circa 1.500 token di
  istruzioni in cache a chiamata. Per gli 11 file la somma di frammenti per
  lunghezza del documento è 88 milioni di caratteri (contro 83 dei 17):
  circa 39 milioni di token letti dalla cache (0,39 $), scrittura in cache
  0,05 $, ingresso 0,05 $, uscita 0,10 $. Prezzi di `PREZZI` (3/11/2026),
  da ricontrollare prima del giro. **Tetto: 1,50 $** con
  `--tetto-dollari` (cumulativo, controllato prima di ogni chiamata);
  **0,10 $ per la prova**.
- **Tempo**: circa 25-30 minuti (il 21/11, 871 chiamate in 25 minuti).
- **Codice da cambiare prima (giro A2).** `genera_contesti` legge i 871
  frammenti fissi di `..\dati-grezzi\prova\19d\v0\` e scrive nella
  cartella del 19d: serve un ingresso per i frammenti nuovi (da una copia
  del Chroma, per sha256 degli 11 file) e una cartella nuova,
  `..\dati-grezzi\prova\carico-2026-12\contesto\`; i controlli dei gemelli
  e degli altri file del bando devono vedere tutti i 28 file.
  `esporta_contesti` aggiunge i contesti nuovi e lascia byte per byte le
  835 righe di oggi. Test: le righe vecchie identiche; l'impronta delle
  istruzioni uguale a quella del 21/11.
- **Controlli meccanici**: `--controlla` di sempre (numeri, gemello,
  forma). Il 21/11 furono scartati 36 contesti su 871 (4,1%). Regola
  scritta prima: fino al 10% di scartati si va avanti (i frammenti
  scartati restano senza contesto e si cercano con il solo testo, come
  oggi); oltre il 10% ci si ferma prima dell'esportazione e si porta il
  conteggio per tipo.
- **Campione a mano**: 22 contesti, 2 per file, scelti dal codice prima di
  guardarli (per ogni file i due id con l'impronta sha256 più bassa), in
  un foglio con il testo del frammento e le righe del contesto,
  `..\dati-grezzi\prova\carico-2026-12\contesto\campione.csv`. Chi
  mantiene il progetto segna per ciascuno "giusto" o "sbagliato" (DOVE o
  ARGOMENTO che non corrispondono al frammento; un numero o un nome che
  nel frammento non c'è; un dato personale). Regola scritta prima: 0-2
  sbagliati, si esporta; 3-5, si esporta senza quelli sbagliati e il tipo
  di errore va in coda; 6 o più, i contesti nuovi non si esportano, i
  frammenti nuovi entrano senza contesto e decide chi mantiene il
  progetto. I contesti servono solo a cercare (CLAUDE.md): un contesto
  sbagliato sposta un ordine, non entra nella risposta.

#### A.9.5 Scrittura su `chunk_motore`

Proposta: **tabella nuova e scambio dei nomi in una transazione**, invece
di togliere e rifare la tabella che l'app legge (precisa V6: decisione
V21).
1. **Copie prima.** Chroma locale e file dei contesti in
   `..\dati-grezzi\backup\<data>\` (giro A3, prima del carico nel Chroma);
   `chunk_motore` di oggi con `--copia-motore` (nuovo, come
   `--copia-chunk`: righe, vettori, impronte), nella stessa cartella.
2. **Tabella nuova.** `--scrivi --tabella chunk_motore_nuova`, in una
   transazione sola, con la conferma del nome scritta da chi mantiene il
   progetto. `scrivi_tabella` accetta già il nome; manca l'opzione. L'app
   di prova continua a leggere la tabella di oggi.
3. **`--controlla --tabella chunk_motore_nuova`**: Chroma nuovo contro la
   tabella nuova (id, testi, metadati, vettori bit per bit, contesti).
   Alla prima differenza ci si ferma e la tabella nuova si toglie.
4. **Scambio in una transazione** (`--scambia`, nuovo): blocco esclusivo
   su `chunk_motore`; `chunk_motore` diventa `chunk_motore_prima`;
   `chunk_motore_nuova` diventa `chunk_motore`; protezione per righe
   accesa; tolti tutti i permessi a `PUBLIC`, `anon` e `authenticated`;
   `SELECT` e una regola di lettura (`CREATE POLICY ... FOR SELECT TO
   <ruolo_lettura> USING (true)`) per il solo utente di lettura dell'app;
   conteggio delle righe dentro la transazione (2.080 attese, altrimenti
   si annulla). Con la protezione accesa e senza la regola, un utente che
   non è il proprietario vede **zero righe**: la regola fa parte dello
   scambio, non è un passo dopo. `chunk_motore_prima` resta con la
   protezione accesa e senza permessi.
5. **`--stato`**: righe, protezione su `chunk_motore` e
   `chunk_motore_prima`, permessi; poi `--controlla` su `chunk_motore`.
6. **Riavvio dell'app di prova** dal pannello: carica l'archivio
   all'avvio (catena in cache).

**Chi scrive.** Il proprietario delle tabelle, cioè l'indirizzo
`DATABASE_URL` del `.env` del PC, usato solo dal PC, solo da
`archivio_postgres` e solo in Manual. Oggi però l'app di prova usa lo
stesso proprietario (`docs/modifiche-in-attesa.md`, riga 100: "la
connessione dell'app è proprietaria e scavalca la protezione per righe").
Perché chi scrive non sia l'utente dell'app, **prima dello scambio l'app
di prova passa a un utente di sola lettura** (riga 100 anticipata:
decisione V22): un ruolo con `CONNECT`, `USAGE` sullo schema e `SELECT`
solo su `chunk_motore`, creato da chi mantiene il progetto nell'editor
SQL con istruzioni scritte prima (segnaposti; nessun nome di utente né
parola d'ordine nel repository); nei secrets dell'app di prova
`DATABASE_URL` diventa quello del ruolo. Il registro delle domande non
cambia: scrive con `DATABASE_URL_DOMANDE`, l'utente di sola aggiunta. Da
verificare nel giro A2, leggendo il codice: tutte le interrogazioni che
l'app fa con `DATABASE_URL` con il profilo `prova`; se legge anche
un'altra tabella, il ruolo deve vederla, o l'app non parte. La demo non
cambia: legge `chunk` con i suoi secrets (parte E, punto 4).

**Come si torna indietro.**
- Prima dello scambio: si toglie `chunk_motore_nuova` (`--togli --tabella`);
  l'app non se ne accorge.
- Dopo lo scambio: `--scambia --indietro`, una transazione che rimette i
  nomi (`chunk_motore` torna `chunk_motore_nuova`, `chunk_motore_prima`
  torna `chunk_motore`) con gli stessi permessi; poi il riavvio. Circa un
  minuto. Provato nei test del giro A2.
- Se il database perdesse la tabella: la copia di `--copia-motore` e
  quella del Chroma.
- Il Chroma locale si rimette dalla copia di sicurezza. Chroma e
  `chunk_motore` devono restare uguali (`--controlla`): si tornano
  indietro insieme.
- `chunk_motore_prima` si toglie solo con il via, dopo le misure di A.9.6
  e una settimana d'uso. Spazio: circa 5 kB a riga, 2.080 più 1.187 righe
  sono circa 16 MB su 500 (33 MB usati prima del passo 20: indice, riga
  102).

**Codice da cambiare prima (giro A2).** `archivio_postgres.py`:
`--tabella` per `--scrivi`, `--controlla`, `--togli` e `--stato`, sempre
attraverso `tabella_sicura`, che rifiuta `chunk`; `--copia-motore`;
`--scambia` con `--indietro`. Test con la connessione finta come oggi, e
mutazioni.

#### A.9.6 Dopo il carico: che cosa si rimisura

Il motore non cambia; cambia l'archivio. Regole scritte prima, con la
decisione per ogni esito.

| Misura | Dove e quando | Regola | Se passa | Se non passa |
|---|---|---|---|---|
| R1. Recupero sulla **taratura** del 19d (97 fatti), senza modello, k=10, motore di oggi (c-LR, contesti, vicini) | PC, giro A3, prima e dopo il carico nel Chroma, stesso codice e stessa macchina | condizione B (filtro sul bando del fatto): al più 1 trovato in meno; condizione A (nessun filtro): al più 2 in meno | si va a Postgres (giro A4) | ci si ferma prima di Postgres; si elencano i fatti persi e i frammenti nuovi che li hanno spinti fuori; decide chi mantiene il progetto; il Chroma si può rimettere dalla copia |
| R2. Identità degli ordini sulle **21 domande** delle misure 3 e 4 della fermata 5 (le domande di lavoro, scritte fuori dagli insiemi) | PC, giro A4: `impronte_ordini --archivio chroma` contro `--archivio postgres`, dopo lo scambio | primi 10 frammenti nello stesso ordine, 21 domande su 21 | si riavvia l'app | scambio all'indietro, `--controlla`, si cerca la differenza |
| R3. L'app ha caricato l'archivio nuovo | app di prova, dopo il riavvio, prima domanda | l'impronta dell'archivio nella riga del registro (`versioni`, `impronta_archivio`) uguale a quella calcolata sul PC dal Chroma nuovo; la legge chi mantiene il progetto (D10) | R4, R5 e la verifica a mano | riavvio; se resta diversa, scambio all'indietro |
| R4. Tempi (misura 3 della fermata 5) | app di prova, 21 domande di fila, fatte da chi mantiene il progetto | mediana di `tempo_recupero` sulle domande 2-11 sotto 10 s (oggi 3,76 s) | carico chiuso per i tempi | scambio all'indietro; voce in coda |
| R5. Memoria e riavvii (misura 4) | stessa serie | nessun riavvio nelle 21 (ora di avvio uguale, contatore senza salti); `VmHWM` massimo sotto **2.700 MB**, limite prudente (oggi circa 1.810 MB) | carico chiuso per la memoria | scambio all'indietro; nessun avviso nuovo prima di una decisione sul motore (A.4, "Limite già scritto") |

- **Memoria attesa**: circa 1.830-1.870 MB (A.4: da 20 a 60 MB per mille
  frammenti; qui 893). "2,7 GB" è letto come 2.700 MB (kB di `VmHWM`
  divisi per 1024); con 2.765 MB (2,7 × 1024) la decisione non cambia sui
  valori attesi. Il limite del contenitore resta 3.072 MB (V4).
- **R2 e la regola di CLAUDE.md** ("sulle serie del 19d"): V5 l'ha portata
  sulle 21 domande della fermata 5. Online (Streamlit) non si rifà: motore
  e ambiente non cambiano, la tabella è controllata bit per bit
  (`--controlla`) e R3 dice che l'app l'ha caricata. Per rifarla online
  servirebbe un profilo con `PROVA_ORDINI`, cioè un commit (F.7):
  decisione V23.
- **Accanto, senza peso**: quante delle 21 domande cambiano i primi 10 tra
  prima e dopo il carico (attese: quelle che nominano bandi vicini ai
  nuovi).
- **Lo strumento di R1.** La misura c-LR del 19d (`--contesto`) lavora sui
  871 frammenti fissi di `v0` e non vede l'archivio nuovo; `--misura`
  legge una copia del Chroma, ma nella configurazione v0. Nel giro A2 si
  verifica se una delle due strade misura il motore di oggi su una copia
  del Chroma con il file dei contesti; se nessuna, uno script fuori dal
  repository, in `..\dati-grezzi\prova\carico-2026-12\`, con il criterio
  di "trovato" del 19d e il motore di `src/motore.py`. Prima di usarlo, a
  secco sull'archivio di oggi, deve ridare il riferimento della taratura
  (83 su 97 in B, c-LR tutte, k=10); se non lo ridà, ci si ferma: non è lo
  strumento del 19d.

**Verifica a mano sull'app di prova** (chi mantiene il progetto, dopo
R3-R5; circa 20 minuti, 4 domande, circa 0,20 $). Bandi e domande fissati
ora:
1. riga 16, aiuti per acquisto di riproduttori: "Qual è il contributo
   massimo e quali spese sono ammissibili?";
2. riga 17, percorsi formativi per operatore forestale: "Chi può
   presentare domanda ed entro quando?";
3. riga 11, conciliazione, piani di welfare aziendale: "Quali requisiti
   devono avere i beneficiari?";
4. una domanda **senza selezione** che nomina uno dei tre bandi con
   parole che non stanno nel titolo: solo descrittiva (è il caso della
   tappa 6b).

Le prime tre con il bando selezionato. Per ciascuna, la risposta deve
citare almeno un frammento dell'avviso nuovo (nella riga della fonte il
nome del file nuovo, "avviso · pag. N"); chi mantiene il progetto apre il
PDF a quella pagina e controlla il dato. Esiti: tutte e tre citano
l'avviso con il dato giusto, il carico è chiuso. Una risponde dalla sola
scheda, senza l'avviso: si guarda se il filtro ha ristretto al bando e se
i suoi frammenti sono in `chunk_motore`; se mancano è un errore di carico
(scambio all'indietro). Cita l'avviso ma con un dato o una pagina
sbagliati: non è un errore di carico; voce in coda con l'`id_risposta`, il
carico resta. Le quattro domande finiscono nel registro del passo 20
(salvataggio acceso): si annota l'ora, per riconoscerle come prove.

#### A.9.7 Giri, modalità e approvazioni

Tetto della parte A: 5 giri (V14). Il giro 1 è stato lo scarico (A.8); il
carico prende i giri 2-4; il 5 è il margine.

| Giro | Che cosa | Modalità | Rete | Modello | Postgres in scrittura | Che cosa approvi prima |
|---|---|---|---|---|---|---|
| A2 | registrazione degli 11 (A.9.2); codice di `genera_contesti`, `esporta_contesti`, `archivio_postgres` con test e mutazioni; strumento di R1 provato a secco; lettura delle interrogazioni dell'app su `DATABASE_URL`; `carica_avvisi --prova --solo` per gli 11 (solo rapporto) | Auto | no | no | no | questo piano e le decisioni V18-V26; poi, a inizio giro, la proposta file per file (CLAUDE.md) |
| A3 | copie di sicurezza; R1 "prima"; carico nel Chroma (`--solo` per gli 11); contesti: prova (≤ 0,10 $), poi tutti (≤ 1,50 $); `--controlla`; campione a mano; `esporta_contesti --scrivi`; R1 "dopo" | **Manual** | solo verso l'API del modello | **sì**, circa 0,63 $ | no | prezzi di Haiku 5.5 ricontrollati; il rapporto di `--prova` con i 6 numeri non trovati letti; i due tetti; ogni comando che scrive. Il campione lo giudichi tu |
| A4 | istruzioni SQL del ruolo di sola lettura (le esegui tu); secrets dell'app di prova; `--copia-motore`; tabella nuova, `--controlla`, scambio, `--stato`; R2; riavvio; R3; R4 e R5 (21 domande, circa 1,05 $, le fai tu); verifica a mano (circa 0,20 $) | **Manual** | sì: Postgres, pannello di Streamlit | sì, solo le domande sull'app | **sì** | il testo SQL del ruolo e dello scambio, prima; ogni comando che scrive, con la conferma del nome della tabella scritta da te; il momento dello scambio |
| A5 | margine: correzioni; oppure il lotto 1c (A.9.9) | | | | | |

Costi del carico: circa 1,90 $ (contesti 0,63 $, misure 1,05 $, verifica
0,20 $); tetti 1,60 $ per A3 e 1,50 $ per A4. Tempi: A3 circa un'ora di
macchina più mezz'ora per il campione; A4 circa un'ora e mezza di chi
mantiene il progetto. Claude Code non legge le domande salvate né le
righe di diagnosi e non si collega a Streamlit.

#### A.9.8 Che cosa può andare storto

- **Il registro non si costruisce**: senza `elenco.csv`, o con un nome,
  un'impronta, un byte o un indirizzo che non torna con `richieste.csv`,
  lo script si ferma senza scrivere. Si corregge l'elenco, non il
  registro.
- **`carica_avvisi` senza `--solo` riscrive i 17 file di oggi**: stessi
  id, vettori ricalcolati; un vettore diverso anche di un bit cambierebbe
  `--controlla` e gli ordini senza motivo. Il comando con `--solo` si
  scrive nel giro e si approva.
- **Un numero sbagliato in un frammento**: i 6 non trovati si leggono
  prima (A.9.3).
- **Contesti costosi, lenti o di tipo diverso**: tetto per lancio e
  cumulativo; la cache che non funziona ferma lo script dopo la seconda
  chiamata; un'istruzione cambiata per sbaglio darebbe un'impronta diversa
  (test di A2).
- **I frammenti nuovi tolgono posti ai bandi di prima**: R1, prima di
  Postgres.
- **L'app non vede righe dopo lo scambio**: protezione accesa senza la
  regola di lettura per il ruolo nuovo, o indirizzo sbagliato nei secrets;
  l'app parte senza archivio o non parte. R3 lo vede subito; si torna
  indietro in un minuto.
- **L'app si avvia durante lo scambio**: lo scambio dura meno di un
  secondo sotto blocco esclusivo; una lettura in quel momento aspetta e
  poi vede la tabella nuova intera. Il riavvio si fa comunque dopo.
- **Memoria**: stima, non misura; R5.
- **Righe del registro**: le domande di R4, R5 e della verifica a mano
  finiscono nel registro; sono prove di chi mantiene il progetto,
  riconoscibili dall'ora.
- **Il ramo dell'app di prova resta indietro**: il giro A2 cambia script,
  test, documenti e il registro, che l'app non usa; si unisce comunque
  `main` nel ramo dopo il push, perché `versioni.commit` dica il commit
  giusto.
- **Un bando cambia dopo il carico** (come le righe 6 e 14): l'archivio
  non ha una regola che faccia prevalere il testo nuovo (A.9.9) e nessun
  controllo lo scopre da solo; è la voce dell'aggiornamento periodico
  (indice, riga 112).
- **Prezzi di Haiku 5.5 cambiati**: il tetto è in dollari, non in
  chiamate.

#### A.9.9 Righe 6 e 14: trovare il testo aggiornato

**Come l'archivio tratta oggi un avviso con la sua modifica.** Nel
registro ci sono due casi:
- solo il **testo consolidato**, classe "consolidato", uso "frammenti":
  bando PMI fino a 50 mila euro (Decreto 13512/2026, Allegato 1), punti
  digitale (Decreto 25205/2026, Allegato A), risorse genetiche (testo
  coordinato SRA16-ACA16.B); il testo originale non è caricato;
- **avviso più proroga**, tutti e due come frammenti: Cultura e Sport
  Missione Comune 2026 (la proroga è di una pagina).

Il motore non dà precedenza a nessuno: sono frammenti dello stesso bando;
il tipo ("avviso", "consolidato", "proroga") sta solo nell'intestazione
che il modello legge e nella riga della citazione. La colonna
`sostituisce` del registro c'è, ma è vuota in tutte le righe e nessun
programma la legge. Il verificatore controlla che il dato stia nella fonte
dichiarata, non che la fonte sia in vigore: un valore superato, citato
dall'avviso originale, passerebbe. Per questo le righe 6 e 14 non si
caricano finché non c'è il testo aggiornato.

**Come cercarlo.**
1. **Senza rete**: nella pagina del bando salvata il 23/11 in
   `..\dati-grezzi\scansioni\`, tagliata prima delle FAQ come nello studio,
   i collegamenti con il numero della modifica (riga 6: decreto 270 del
   25/01/2025; riga 14: decreto 23818 del 27/10/2026) o con "testo
   coordinato", "consolidato", "modificato".
2. Se c'è: **lotto 1c**, 1 o 2 file da `www301.regione.toscana.it`
   (`/bancadati/atti/`, robots.txt assente come per il lotto 1), con lo
   stesso strumento e le stesse regole di A.8 e la regola nuova di A.2.
3. Se la pagina salvata non lo ha: una sola richiesta della pagina del
   bando su `www.regione.toscana.it` (pagine consentite, robots.txt letto
   il 10/12), per vedere se è cambiata dopo il 23/11; poi come al punto 2.
4. Se esiste solo il decreto di modifica (che cambia alcuni articoli) e
   nessun testo coordinato, l'originale da solo non si carica. Due strade,
   da decidere allora: avviso e decreto di modifica insieme (come avviso
   più proroga oggi, con il rischio detto sopra), o il bando senza avviso
   fino al testo coordinato. Raccomando la seconda per la riga 14 (modifica
   di ottobre 2026: un testo coordinato è probabile); per la riga 6 prima
   si guarda che cosa cambia (la scheda dice: testo del bando e allegato 2,
   per la dismissione di un portale).
5. Registro: il testo aggiornato con classe "consolidato" e uso
   "frammenti"; il file del 10/12 non si registra, o va "solo_registro"
   con la sua impronta in `sostituisce` della riga nuova (da decidere
   allora).

Il lotto 1c va con il prossimo scarico (la prima fonte nuova o il secondo
carico), non in un giro a sé: due file non valgono un rifacimento di
`chunk_motore` con le sue misure (decisione V24).

**Lotti 1b e 2.** Per V2 si scaricano e si caricano se non scaduti alla
data del carico. Il carico degli 11 cade dopo il giro A4, nella seconda
metà di dicembre; i 6 file scadono tra il 15 e il 31/12: con un secondo
carico sarebbero già scaduti (decisione V24).

#### A.9.10 Una soluzione forse migliore, per il carico

1. **Lo scambio dei nomi come modo normale di aggiornare `chunk_motore`**
   (qui già strada principale, V21): ogni carico scrive una tabella nuova,
   la controlla e scambia; la vecchia resta finché non si dà il via. Non
   serve fermare l'app e il ritorno indietro dura un minuto. Se si
   preferisce V6 alla lettera (togli e rifai in una transazione), questa
   resta l'alternativa.
2. **Un carico al mese invece di un carico per lotto.** Ogni carico costa
   circa 1,25 $ di misure e un'ora e mezza di chi mantiene il progetto,
   quasi indipendenti dal numero di file. Accumulare i file nuovi (righe 6
   e 14, la prima fonte nuova, l'aggiornamento periodico) e caricarli una
   volta al mese, con le stesse misure.
3. **L'impronta dell'archivio come controllo di ogni carico** (R3): è già
   nel registro delle domande, non costa nulla e dice che l'app ha
   caricato proprio la tabella controllata, senza la sezione delle
   impronte. Scriverla anche all'avvio, accanto alla riga del profilo,
   la renderebbe leggibile nei log senza aprire il registro (voce in coda
   se serve).
4. **L'elenco scritto dallo scarico stesso.** Lo scarico del 10/12 ha
   usato strumenti a parte, e ora serve un `elenco.csv` scritto dopo.
   Generalizzare `elenco_pdf_bandi` (la lista dei bandi da un file, A.3)
   farebbe scrivere l'elenco allo scarico; prima del lotto 1c o della
   prima fonte nuova, non ora.

#### A.9.11 Decisioni che servono

| # | Decisione | Raccomandazione |
|---|---|---|
| V18 | I tre file non caricati (righe 6, 14 e il segnaposto) nel registro | non registrarli ora: fuori da `elenco.csv`; il motivo resta in A.8 e A.9.1. Si registra ciò che si carica, e i testi aggiornati quando ci saranno |
| V19 | Riga 35, "avviso coordinato" (`avviso-coord.pdf`): la scheda cita tre modifiche (27724/2024, 16803/2025, 12930/2026) e il testo non ne nomina nessuna (cercate nel file il 10/12: nessuna delle tre, nessun "coordinato") | caricarla se nel giro A2 la pagina salvata conferma che il collegamento è il testo coordinato in vigore (etichetta o data dopo il 05/06/2026), con classe "consolidato" e una voce in `DECISIONI_A_MANO`; altrimenti trattarla come le righe 6 e 14 e caricare 10 file |
| V20 | Uso e classe degli 11 | "frammenti" per tutti; classe dal collegamento (10 "avviso", riga 13 "consolidato"), salvo V19 |
| V21 | `chunk_motore`: tabella nuova e scambio dei nomi in una transazione | sì; precisa V6 (una transazione, copia prima, protezione e permessi nella stessa transazione) senza fermare l'app |
| V22 | Chi scrive; utente dell'app | scrive il proprietario, solo dal PC, solo `archivio_postgres`, in Manual; prima, l'app di prova passa a un utente di sola lettura (riga 100 anticipata) |
| V23 | Identità degli ordini anche online | no: R2 dal PC, `--controlla` bit per bit e R3; nessun profilo nuovo con `PROVA_ORDINI` |
| V24 | Lotti 1b, 2 e 1c | non scaricare 1b e 2 (scadrebbero prima di un secondo carico: modifica V2); il lotto 1c con il prossimo scarico, dentro un carico al mese (A.9.10, punto 2) |
| V25 | Soglia di memoria di R5 | 2.700 MB, il limite prudente della consegna; 3.072 MB resta il limite del contenitore |
| V26 | Posto dei lavori sulla qualità | subito dopo il carico, prima del giro C1, della prima fonte nuova e di B (sezione "Ordine proposto": lettura della consegna da confermare) |

#### A.9.12 Decisioni del via e giro A2 (10/12/2026)

Via di chi mantiene il progetto del 10/12/2026: A.9 approvata con le
correzioni qui sotto, che prevalgono sul testo delle sezioni precedenti
(lasciato com'era).

**Decisioni.**
- V18 sì. V20 sì. V23 sì. V25 sì. V26 confermata.
- **V19.** Si carica solo se la pagina salvata del bando dice in modo
  esplicito che quel collegamento è il testo in vigore (testo coordinato, o
  data successiva all'ultimo decreto di modifica); una deduzione non
  basta, e nel dubbio il file resta fuori come le righe 6 e 14. Della
  pagina si legge solo la parte degli allegati, non le FAQ. **Esito**
  (pagina salvata il 23/11, tagliata alla prima riga con "faq", riga 4131
  su 6039): il collegamento a `avviso-coord.pdf` ha l'etichetta «vai
  all'avviso modificato dal decreto 16803/2025»; la stessa sezione dice
  «Con decreto 12930 del 5 giugno 2026, la dotazione finanziaria del
  presente avviso […] ammonta a euro 4.935.928,25 e le attività formative
  […] potranno proseguire fino alla data del 31 dicembre 2027», cioè una
  modifica successiva senza un testo coordinato. **La riga 35 resta
  fuori: i file da caricare sono 10.** La riga 35 va con le righe 6 e 14
  nel lotto 1c (A.9.9). Nella finestra di testo estratta comparivano anche
  le prime righe del paragrafo "Finalità", dopo gli allegati; non FAQ.
- **V21** sì, con una correzione: protezione per righe e permessi si
  mettono sulla tabella nuova **prima** dello scambio
  (`archivio_postgres --proteggi --tabella chunk_motore_nuova
  --ruolo-lettura NOME`) e si controllano prima (`--stato --tabella
  chunk_motore_nuova --ruolo-lettura NOME`); lo scambio li ricontrolla
  dentro la sua transazione, dopo il blocco. Gli indici della chiave
  primaria si rinominano nello scambio, senza date nei nomi
  (`chunk_motore_pkey`, `chunk_motore_prima_pkey`), così il carico dopo può
  creare di nuovo `chunk_motore_nuova`. La tabella vecchia resta, come
  `chunk_motore_prima`, finché chi mantiene il progetto non dice di
  cancellarla.
- **Scambio all'indietro.** Lo scambio toglie i permessi a
  `chunk_motore_prima`; con `--scambia --indietro` la tabella che ridiventa
  `chunk_motore` riceve di nuovo protezione per righe, regola e SELECT per
  il ruolo di lettura, nella stessa transazione, e il comando ricontrolla
  prima di confermare.
- **V22** sì, come passo separato e precedente allo scambio:
  1. **primo passo**: `archivio_postgres --stato --ruolo-lettura NOME` su
     `chunk_motore` di oggi dice se il ruolo la vede (regola, permessi),
     prima di toccare i secrets dell'app di prova;
  2. l'app di prova passa all'utente di sola lettura e si verifica che
     funzioni sulla tabella vecchia;
  3. solo dopo, lo scambio.

  Lettura del codice del giro A2: con il profilo `prova` l'app usa
  `DATABASE_URL` solo per la lettura di `chunk_motore`
  (`ArchivioPostgres`, `SELECT id_chroma, testo, metadati,
  vettore::real[], contesto, impronta_testo`, `src/motore.py`); il
  registro delle domande scrive con `DATABASE_URL_DOMANDE`;
  `RecuperoPostgres` (tabella `chunk`) non si usa con il profilo. Al ruolo
  basta `SELECT` su `chunk_motore`; da verificare in A4 che il cast
  `::real[]` di pgvector vada anche per il ruolo.
- **Permessi fatti dallo script.** Eccezione alla regola che schema,
  utenti e permessi li fa chi mantiene il progetto nell'editor SQL: vale
  solo per protezione per righe, regola, GRANT e REVOKE sulle tabelle
  dell'archivio (`--proteggi`, `--scambia`, `--scambia --indietro`). Il
  ruolo e la sua parola d'ordine li crea sempre chi mantiene il progetto
  nell'editor, e anche il SELECT sulla `chunk_motore` di oggi per V22
  (CLAUDE.md, "Principi del progetto").
- **Testo SQL prima di eseguire.** `--proteggi`, `--scambia` e
  `--scambia --indietro` hanno `--mostra-sql`: stampa il testo SQL
  completo, scritture e letture di controllo, senza eseguirlo e senza
  aprire la connessione. In A4 chi mantiene il progetto lo legge prima di
  ogni esecuzione.
- **V24** corretta: i lotti 1b e 2 non si caricano, ma si scaricano come
  soli file per il corpo di prova, nello stesso scarico del lotto 1c
  (righe 6, 14 e 35), prima del 31/12. Non nel giro A2.
- **Carichi successivi**: quando c'è abbastanza materiale, senza
  calendario fisso (corregge A.9.10, punto 2).
- **Regola dei numeri** (A.9.3), approvata per la lettura a mano di questo
  carico: un numero passa se, tolti gli spazi tra le sue cifre nella
  pagina, la stringa è identica a quella del frammento e il numero fa
  parte del riferimento a un atto (Regolamento, Delibera, Decisione,
  Decreto). Va nel codice del controllo al secondo carico (`coda.md`,
  "Giro A2 del carico (10/12/2026)", voce 1; indice, riga 116).

**Numeri del carico con 10 file** (rapporto di `carica_avvisi --prova
--solo` del 10/12/2026, `..\dati-grezzi\prova\carico-2026-12\carica_avvisi_prova_2026-12-10.txt`):
10 file, 289 pagine, **771 frammenti**, 24 con tabella probabile, 670
oltre 128 token, 11 contatti tolti; **5 numeri non trovati**. L'archivio
passa da 1.187 a **1.958 righe** (1.642 di avvisi): sono le righe attese
dello scambio (`--righe-attese 1958`). Registro: **35 righe, 27 con uso
"frammenti"**. Contesti: 771 chiamate, stima in proporzione circa 0,52 $;
tetti invariati.

**I 5 numeri non trovati, letti uno per uno** (tutti passano con la
regola; nessun importo e nessuna percentuale):

| File (riga dello studio) | Frammento, pagina | Nel frammento | Nella pagina |
|---|---|---|---|
| Decreto 20652/2026 (10) | 3, p. 3 | «Decisione di Giunta Regionale n. 4 del 07/04/2014» | «07/0 4/2014» |
| Decreto 12931/2026 (12) | 33, p. 16 | «articolo 17 Regolamento UE 2020/852» | «2 020/852» |
| Decreto 12931/2026 (12) | 34, p. 16 | stesso passo (sovrapposizione) | «2 020/852» |
| Decreto 12931/2026 (12) | 50, p. 22 | «art. 22 del Regolamento (UE) 2021/241» | «20 21/241» |
| Decreto 1246/2026 (27) | 106, p. 40 | «DELIBERA G.R. n. 1003 del 21/07/2025» | «21/07/20 25» |

Il sesto numero del conteggio a secco di A.9.3 («24/03/2025», Delibera
381, «24/03/20 25») era della riga 35, ora fuori.

**Giro A2 fatto (10/12/2026, giro 2 di 5 della parte A).** Nessuna
chiamata al modello, nessuna rete, nessun Postgres; il Chroma vero mai
aperto (impronte uguali prima e dopo); nessun interruttore cambiato.
- **Registro.** `..\dati-grezzi\avvisi\2026-12-10\elenco.csv` con le sole 10
  righe, scritto da `scrivi_elenco.py` accanto agli strumenti dello scarico
  (`..\dati-grezzi\strumenti\scarico-2026-12-10\`, con le funzioni di
  `pdf_bando` di `elenco_pdf_bandi`). `registra_avvisi --controlla`:
  "diverso, 35 file; uso frammenti: 27"; scritto; di nuovo `--controlla`:
  "aggiornato". `documenti_bandi.csv`: 10 righe in più, nessuna riga di
  prima cambiata; tutte "avviso" e "frammenti" decise dallo script, la riga
  13 "consolidato".
- **`carica_avvisi --prova --solo`** per i 10: letto il codice prima (con
  `--prova` `apri_store` non si chiama; `pdf_ingest` importa la libreria
  di Chroma senza aprire la cartella); impronte di Chroma e SQLite uguali
  prima e dopo; rapporto in `..\dati-grezzi\prova\carico-2026-12\`.
- **Il registro non arriva all'app.** Che un bando abbia l'avviso lo decide
  `bandi_con_avvisi` sui metadati dei frammenti dell'archivio caricato
  (`src/recupero_documenti.py`, chiamata dal motore); nessun file di `src/`
  o `app/` legge il registro. Test di guardia
  `tests/test_registro_fuori_app.py`.
- **Codice.** `genera_contesti --carico` (frammenti da una copia del
  Chroma, solo i file di `SHA_DEL_CARICO`, gemelli fra tutti, cartella
  `..\dati-grezzi\prova\carico-2026-12\contesto\`; `leggi_documenti` di
  prima rifatta con `documenti_da`, documenti identici a quelli di `HEAD`,
  17 e 871); `esporta_contesti --carico` (le 835 righe di oggi prefisso
  identico byte per byte, verificato a secco: l'esportazione del 19d è
  uguale al file di oggi, sha256 `fbeef032…`); `archivio_postgres`
  (`--tabella`, `--copia-motore`, `--proteggi`, `--scambia`,
  `--scambia --indietro`, `--mostra-sql`, `--stato --ruolo-lettura`).
- **Test**: 67 nuovi (`test_archivio_postgres_scambio.py`,
  `test_genera_contesti_carico.py`, `test_registro_fuori_app.py`, e in coda
  a `test_esporta_contesti.py`); nessun test esistente cambiato.
  **Mutazioni: 28 su 28 rosse**
  (`..\dati-grezzi\prova\carico-2026-12\mutazioni_a2.py`, uscita accanto),
  file rimessi byte per byte; al primo giro una era verde (il rifiuto di
  `chunk` dentro `--copia-motore`, coperto solo dalla riga di comando): test
  aggiunto.
- **Strumento di R1**: `..\dati-grezzi\prova\carico-2026-12\misura_r1.py`,
  copia di `19e\fermata-1\identita.py` con i frammenti da una copia del
  Chroma e il file dei contesti, la sola taratura dei fogli, senza vicini.
  **A secco sull'archivio di oggi: A 76, B 83 su 97 a k=10, il riferimento
  della taratura** (`r1_a-secco.json`).
- **M1**: `..\dati-grezzi\prova\carico-2026-12\m1\`, sette esecuzioni,
  **334 su 334** identiche a `m1-giro-1`, richieste intere e SQLite uguali.
- pytest 2504 passati, 3 deselezionati, 2 xfail; ruff 11; impronta delle
  istruzioni `03472bc0`.

#### A.9.13 Giro A3: contesti dei 10 avvisi (10/12/2026)

**Giro 3 di 5 della parte A.** Modalità Manual: questo giro chiama il
modello. Fermate con il via di chi mantiene il progetto a ognuna. Nessun
Postgres, D10, nessun commit; la chiave del modello si legge da `.env` e
non si stampa; `src/config.py` non si cambia nella copia di lavoro. Non si
aprono il lotto 4, le 24 domande chiuse della fermata 4, le 20 domande
sulle spese, la metà di controllo e i file che la contengono, i file
`faq_*.txt` e le sezioni FAQ delle pagine salvate. Ci si ferma se un
conteggio non torna, se R1 esce dalla regola, se un test cambia esito.

**Stato (si aggiorna alla fine di ogni fermata):** fermata 0 approvata il
10/12/2026; **fermata 1 fatta il 10/12/2026** (esito sotto, "Fermata 1:
esito"); **fermata 2 fatta il 10/12/2026** (esito sotto, "Fermata 2:
esito"); **fermata 3 fatta il 10/12/2026** (esito sotto, "Fermata 3:
esito"); **fermata 4 fatta l'11/12/2026** (esito sotto, "Fermata 4:
esito"); **fermata 5, primo tempo, fatto l'11/12/2026** (esito sotto,
"Fermata 5: primo tempo"); **secondo tempo fatto l'11/12/2026**: Chroma
vero promosso, giro A3 chiuso (esito sotto, "Fermata 5: secondo tempo").

**Fermata 1: esito (10/12/2026).** Uscite in
`..\dati-grezzi\prova\carico-2026-12\` (`copie_uscita.txt`,
`carica_avvisi_copia.txt`, `controlla_copia_uscita.txt`).
- Copie: `..\dati-grezzi\backup\carico-a3-2026-12-10\` e
  `..\dati-grezzi\prova\carico-2026-12\db\`, identiche al vero file per
  file (6 file del Chroma e il file dei contesti; impronte in
  `impronte_vero.txt` accanto a ciascuna).
- Carico nella copia (`nella_copia.py -m scripts.ingestione.carica_avvisi`
  con `--solo` per i 10): 10 file, 289 pagine, 771 frammenti scritti, 0
  tolti; 5 numeri non trovati, gli stessi del giro A2.
- Controllo della copia: le 1.187 righe di prima tutte presenti e
  identiche (id, testo, metadati, vettore bit per bit); 771 righe nuove,
  tutte dei 10 file, con i frammenti attesi per file; 1.958 righe, 1.642 di
  avvisi; 835 contesti validi, come nel vero; i 17 file di prima ancora 17
  con 871 frammenti. `impronta_archivio`: vero `17513ae32eff…`, copia
  `9b9867f9ea7e…` (per R3 in A4).
- Richiesta più grande con 2,0 caratteri per token: 72.074 token (riga
  34), sotto 90.000; le altre da 22.912 a 66.023.
- Chroma vero: impronta complessiva `5a859123…` e file dei contesti
  `fbeef032…` uguali prima e dopo; ogni lancio di `nella_copia.py` lo ha
  ricontrollato file per file.

**Fermata 2: esito (10/12/2026).** Prova sulla riga 16 (Decreto
10265/2026, 45 frammenti), `nella_copia.py -m
scripts.diagnostica.genera_contesti --carico --prova --tetto-dollari 0.10`;
contesti in `..\dati-grezzi\prova\carico-2026-12\contesto\contesti_prova.jsonl`,
uscite `genera_prova_uscita.txt`, `controlla_prova_uscita.txt`,
`rapporto_prova_uscita.txt` (script `rapporto_prova.py`).
- 45 chiamate su 45, tutte `end_turn`, nessuna troncata; 88 s.
- **Costo vero: 0,0176 $** (stima: circa 0,02 $).
- Token: letti dalla cache 837.276, scritti in cache 19.029 (una volta,
  alla prima chiamata), ingresso fuori cache 20.183, uscita 9.621. Token
  veri per richiesta da 19.167 a 19.912 (mediana 19.444).
- **Veri contro stimati** (caratteri della richiesta diviso 2,29): minimo
  0,982, mediana 0,984, massimo 0,995; nessuna chiamata oltre il 15% di
  errore, quindi il conto per la riga 34 non si rifà (stima della sua
  richiesta più grande circa 62.400 token). Contro la stima prudente (2,0
  caratteri per token): da 0,858 a 0,869.
- **Controlli** (`--carico --prova --controlla`): 0 violazioni su 45, 0
  scartati; 11 contesti con ARGOMENTO e SERVE A sotto 30 parole (non è una
  violazione).
- Impronta delle istruzioni `a758adc6d26c`, quella del 21/11. Chroma
  vero: impronte uguali prima e dopo a ogni lancio.

**Fermata 3: esito (10/12/2026).** `nella_copia.py -m
scripts.diagnostica.genera_contesti --carico --tetto-dollari 1.50`;
contesti in `..\dati-grezzi\prova\carico-2026-12\contesto\contesti.jsonl`,
uscite `genera_tutti_uscita.txt` e `controlla_tutti_uscita.txt`.
- 771 chiamate su 771, 771 righe con id diversi, tutte `end_turn`, nessuna
  troncata; 1.640 s.
- **Costo vero: 0,4926 $** (stima circa 0,50 $; tetto 1,50 $). Con la
  prova, il giro A3 ha speso finora 0,5102 $.
- Token: letti dalla cache 32.047.917, scritti in cache 345.354 (9
  chiamate: la riga 16 ha letto la cache già scritta dalla prova),
  ingresso fuori cache 407.744, uscita 176.347. Nessuna chiamata con la
  cache a zero dopo la prima di un file.
- **Richiesta più grande: 62.763 token veri** (riga 34, Decreto 4598/2025,
  frammento 106); nessuna sopra 100.000.
- **Controlli** (`--carico --controlla`): 45 contesti con violazioni su
  771; **41 da scartare (5,3%)**, tutti per numeri; 4 di sola forma, che
  non si scartano (correzione dell'11/12/2026: ne restano 3; il quarto,
  frammento 32 della riga 11, è "fuori formato" e non ha righe, quindi
  resta senza contesto: vedi "Fermata 5: primo tempo"). Sotto il 10% di A.9.4 (la riga "soglia di arresto 5%" del
  rapporto è quella di `genera_contesti` per il 19d: qui decide il 10% di
  `esporta_contesti --carico`). Scartati per file: riga 16 0; riga 12 3;
  riga 11 2; riga 27 3; riga 18 8; riga 13 2; riga 17 4; riga 34 9; riga
  10 4; riga 7 6. Motivi: 30 con un numero non di struttura nella riga
  DOVE (anni e numeri di regolamenti o del decreto: "2016", "679",
  "4598", "12/06/2026"); 8 della riga 18 con "35" non nel frammento (il
  bando è per under 35: il numero sta nel titolo, non nel frammento); 4
  della riga 7 con il riferimento "2.0" non nel documento (il titolo del
  bando è "just in time 2.0"); 2 della riga 10 con un numero non nel
  frammento ("1", "2"). I frammenti scartati restano senza contesto e si
  cercano con il solo testo.

**Fermata 4: esito (11/12/2026).** Campione di 25 contesti
(`..\dati-grezzi\prova\carico-2026-12\contesto\campione.html`), giudicato
da chi mantiene il progetto con la regola del punto 2 delle correzioni:
**0 sbagliati su 25, si procede.** Giudizi e note scritti nelle colonne
`giudizio` e `nota` di `campione.csv` (la copia senza giudizi è
`campione_prima_del_giudizio.csv`).
- Verificati sul PDF da chi mantiene il progetto: numeri 17 e 18
  ("lavoratori autonomi", confermato dall'art. 4.1), numero 4 (Sezione 16
  confermata), numero 9 (revoca e distacco confermati).
- Imprecisi, non sbagliati: 7 e 24 (generici, DOVE non indicato); 13 e 21
  (argomenti che nel frammento non ci sono); 15 ("dopo la realizzazione
  dell'investimento" è una deduzione); 22 ("rimborsato" dove il testo dice
  spesa massima ammessa).
- Osservazioni da misurare dopo il carico, in coda (`coda.md`, "Giro A3
  del carico (10/12/2026)", voci 4-6; indice, righe 120-122): etichette
  dell'ARGOMENTO assegnate con troppa generosità ("percentuali di
  contributo" nei numeri 6, 21 e 22 senza percentuali nel frammento);
  numeri di articolo e sezione della riga DOVE non verificati dal codice;
  molti contesti non nominano il bando.

**Fermata 5: primo tempo (11/12/2026).** `esporta_contesti --carico` a
secco (uscita `esporta_secco_uscita.txt`): righe di prima 835 (sha256
`fbeef032…`), frammenti nuovi 771, con contesto 729, scartati 41; file
intero 1.564 righe. **Il conteggio non tornava** (771 − 41 = 730): ci si è
fermati prima di `--scrivi`. Causa: il frammento 32 della riga 11
(`d09103666a85b739::32`, Decreto 23619/2026), uno dei 4 "di sola forma"
della fermata 3 ("fuori formato"): il modello si è corretto dentro la
risposta ("Correzione alla riga precedente, versione definitiva", due
righe DOVE), la lettura non ha ricavato nessuna riga, il controllo non
lo scarta e `esporta_contesti` lo salta in silenzio perché il testo di
ricerca è vuoto. **Decisione di chi mantiene il progetto dell'11/12/2026
(opzione A):** si accettano 729 contesti e 42 frammenti senza contesto
(41 scartati e 1 fuori formato), che si cercano con il solo testo. Le due
correzioni del codice sono in coda (`coda.md`, "Giro A3 del carico
(10/12/2026)", voci 7 e 8; indice, righe 123 e 124), al secondo carico.
- `--scrivi` (uscita `esporta_scrivi_uscita.txt`): file dei contesti della
  copia di 1.564 righe, sha256 `3520839b…`; le prime 835 identiche byte
  per byte al file di prima (copia in `contesti_avvisi_prima_di_scrivi.jsonl`);
  729 righe nuove, 10 file, impronta delle istruzioni `a758adc6d26c`,
  nessun contesto vuoto.
- **R1 "dopo"** (`misura_r1.py --nome dopo --confronta a-secco`, uscita
  `r1_dopo_uscita.txt` e `r1_dopo.json`, 1.456 s): archivio della copia
  1.958 righe, 1.642 di avvisi, 1.564 contesti. A da 76 a 74 su 97 (persi
  i fatti 45 e 72; al più 2 in meno: passa); B da 83 a 85 (nessuno perso;
  al più 1 in meno: passa). **R1 passa.**
- Chroma vero e file dei contesti vero: impronte uguali prima e dopo a ogni
  lancio. Ci si ferma: il secondo tempo (promozione) aspetta il via.

**In breve: quando il bando è noto la ricerca migliora (B da 83 a 85 su
97); sulle domande generiche peggiora di poco (A da 76 a 74).** Con il
profilo `prova` l'app usa la ricerca di B quando il bando è trovato per
nome o scelto con "Seleziona" (`cerca_nei_bandi` sulla domanda ripulita,
`src/chains/rag.py`), quella di A per le altre domande; R1 non conta i
vicini (`SPOSTAMENTI_VICINI`), che il profilo accende.

**Fermata 5: secondo tempo (11/12/2026), con il via di chi mantiene il
progetto.** Script `..\dati-grezzi\prova\carico-2026-12\promuovi.py`,
mostrato prima del lancio; uscita `promuovi_uscita.txt`.
- `promuovi.py --controlla`: i sei controlli passano (lanciato dalla
  cartella del progetto; nessun processo con streamlit; Chroma vero con le
  impronte della fermata 1, 7 file; copia di sicurezza intatta; copia di
  lavoro con il file dei contesti `3520839b…` e 1.564 righe, stessi nomi di
  file; cartelle di appoggio assenti).
- `promuovi.py`: copia di appoggio identica alla copia di lavoro; vero di
  prima spostato in `..\dati-grezzi\prova\carico-2026-12\vero-sostituito\`
  (seconda copia, oltre a quella di sicurezza); **il Chroma vero ora è
  identico alla copia di lavoro, file per file** (impronte in
  `impronte_promosso.txt`; `chroma.sqlite3` `ac163686…`, file dei contesti
  `3520839b…`); copia di lavoro non cambiata.
- `python -m scripts.ingestione.esporta_contesti --carico` senza lo script
  della copia (uscita `esporta_vero_uscita.txt`): "contesti_avvisi.jsonl
  ha già l'aggiunta", 1.564 righe. Con `-I` non parte (il modulo non si
  trova senza la cartella del progetto nel percorso): si lancia senza.
- `python -m pytest`: 2504 passati, 3 deselezionati, 2 xfail (come prima).
- `ruff check`: 11 segnalazioni, le stesse note (6 DTZ011, 3 ISC004, 2
  BLE001).
- `git grep` del nome della cartella dell'utente (percorsi assoluti):
  nessuna riga.
- Cambiano ora, come previsto, l'app in locale e ogni misura che legge il
  Chroma vero; `chunk_motore` su Postgres e l'app di prova no (giro A4).
- **Giro A3 chiuso l'11/12/2026.** Spesa del modello 0,5102 $ (prova e
  lancio completo). Nessun Postgres, nessuna modifica a `src/` o `app/`.

**Prezzi** (confermati da chi mantiene il progetto sulla pagina ufficiale
il 10/12/2026): Haiku 5.5, 0,10 $ in ingresso e 0,50 $ in uscita per
milione di token fino a 100.000 token di richiesta; sopra, 0,50 $ e 2,50 $
su tutta la richiesta, cache compresa. `PREZZI` di `genera_contesti` ha
gli stessi valori sotto la soglia (scrittura in cache 0,125 $, lettura
0,01 $) e non conosce la tariffa sopra la soglia.

**Token per richiesta, file per file** (stima a secco del 10/12/2026:
caratteri della richiesta più grande del file, cioè istruzioni, documento
intero e frammento più lungo, divisi per i caratteri per token delle 871
chiamate vere del 21/11: mediana 2,29, minimo 2,10, massimo 2,45; la
richiesta più grande del 21/11 era di 73.972 token):

| File (riga dello studio) | Frammenti | Documento (caratteri) | Richiesta più grande, stima (token) | Con 2,10 car/token |
|---|---|---|---|---|
| Decreto 10265/2026 (16, prova) | 45 | 41.626 | ~19.900 | 21.800 |
| Decreto 22299/2025 (7) | 42 | 43.975 | ~20.900 | 22.900 |
| Decreto 7145/2026 (13) | 50 | 58.150 | ~27.000 | 29.700 |
| Decreto 20652/2026 (10) | 60 | 67.407 | ~31.000 | 34.100 |
| Decreto 23619/2026 (11) | 69 | 70.950 | ~32.600 | 35.800 |
| Decreto 329, tirocinanti (18) | 68 | 71.232 | ~32.700 | 35.900 |
| Decreto 22694/2026 (17) | 75 | 80.811 | ~36.800 | 40.500 |
| Decreto 12931/2026 (12) | 110 | 110.567 | ~49.700 | 54.700 |
| Decreto 1246/2026 (27) | 124 | 127.848 | ~57.200 | 62.900 |
| Decreto 4598/2025 (34) | 128 | 139.950 | ~62.400 | 68.700 |

Nessuna richiesta sopra i 100.000 token. **Controllo prima del lancio**
(approvato): sui documenti costruiti dalla copia del Chroma, con 2,0
caratteri per token; se una richiesta supera 90.000 token ci si ferma.
**Dopo**: i token veri di ogni riga salvata (ingresso, letti e scritti in
cache); una sopra 100.000 ferma il giro. `costo_massimo` usa 2,5 caratteri
per token, meno prudente del minimo vero (2,10): sottostima di circa il 19%
il costo della sola chiamata successiva, non la spesa già fatta.

**Costo stimato: circa 0,53 $.** Richieste per circa 32,8 milioni di token
in tutto: scrittura in cache circa 0,37 milioni (0,05 $), lettura circa 32
milioni (0,32 $), ingresso fuori cache circa 0,40 milioni (0,04 $, circa
520 token a chiamata), uscita circa 0,18 milioni (0,09 $, circa 230 token
a chiamata); prova sulla riga 16, 45 chiamate, circa 0,02 $ (la prova
scrive in un file suo: il lancio completo rifà anche quei 45). Tetti: 0,10
$ per la prova, 1,50 $ per il resto (`--tetto-dollari`, cumulativo sui
lanci dello stesso file).

**Il carico su una copia del Chroma: `nella_copia.py`.** Il carico non
tocca il Chroma vero; la copia diventa quella vera solo alla fermata 5, con
il via. Lo script, fuori dal repository
(`..\dati-grezzi\prova\carico-2026-12\nella_copia.py`), come la M1 che
cambia `src.config.CHROMA_DIR` dentro il processo:
1. calcola le impronte, file per file, del Chroma vero
   (`data\db\chroma`) e del file dei contesti vero;
2. imposta `src.config.CHROMA_DIR` sulla copia
   `..\dati-grezzi\prova\carico-2026-12\db\chroma`, prima di importare
   altro del progetto;
3. importa `src.vectorstore` e `src.motore` e controlla, **prima di
   lanciare qualsiasi cosa**, che puntino alla copia: così anche
   `FILE_CONTESTI` diventa `...\db\contesti_avvisi.jsonl` della copia, e
   `archivio_postgres.frammenti_dal_chroma` legge la copia;
4. lancia il modulo (`-m`) o lo script indicato, con i suoi argomenti;
5. alla fine ricalcola le impronte del vero e si ferma con un errore se
   sono cambiate.

**M1 e test dopo il carico: non cambiano.** M1 vieta il Chroma
(`carica_motore`, `ArchivioChroma` e il recupero ibrido bloccati) e lavora
su una copia di SQLite: la base `..\dati-grezzi\prova\19e\tappa-7\m1-giro-1`
resta, non si rifà. I test: `tests/conftest.py` sposta `CHROMA_DIR` e
`FILE_CONTESTI` in una cartella vuota e `tests/test_chroma_isolato.py` lo
controlla; atteso 2504 anche dopo la promozione. Cambiano, come previsto,
l'app in locale, `esporta_contesti` senza `--carico` ("diverso") e ogni
misura che legge il Chroma vero.

**R1 "prima": la misura a secco del giro A2.** L'archivio è lo stesso:
impronta complessiva dei file del Chroma vero (sha256 della lista ordinata
degli sha256 dei file) `5a859123de4e5c93dd2107c5ba12377cdd1aa73c38bbf7ab27112914e8210990`,
la stessa calcolata nel giro A2 prima della misura a secco, che a sua volta
ha controllato che non cambiasse; file dei contesti `fbeef032…`; script di
misura `216d67cc`; il commit del giro A2 non tocca `src/` né `app/`; stessa
macchina. Quindi `..\dati-grezzi\prova\carico-2026-12\r1_a-secco.json` (A
76, B 83 su 97 a k=10) è il "prima", senza rilanciarla. Alla fermata 1 si
annota anche `impronta_archivio` (quella di R3,
`src/registro_domande.py`) dell'archivio prima e dopo il carico.

**Correzioni di chi mantiene il progetto del 10/12/2026 (prevalgono su
A.9.4).**
1. **Campione: 25 contesti**, non 22: i 20 scelti dal codice (per ogni
   file i 2 frammenti con l'impronta sha256 dell'id più bassa) più 5 tra
   i frammenti con una tabella probabile, con la stessa regola
   dell'impronta più bassa, da 5 file diversi (non già presi tra i 20).
2. **Regola del campione**, scritta prima di guardarlo. Sbagliato è un
   contesto che attribuisce il frammento a un altro bando o a un altro
   ente, oppure che aggiunge un dato (data, importo, percentuale,
   requisito) che nel documento non c'è. Vago o poco utile non conta come
   sbagliato, ma si annota. **Con 0 o 1 sbagliati si procede; da 2 in su
   ci si ferma e si decide.** (Sostituisce la regola 0-2 / 3-5 / 6 di
   A.9.4.)
3. **Fermata 2**: oltre al costo vero e a tre contesti, per le 45
   chiamate il rapporto tra token veri e token stimati. Se la stima sbaglia
   di più del 15%, si rifà il conto per il file più lungo (riga 34) prima
   della fermata 3.
4. Controllo prima del lancio con 2,0 caratteri per token e arresto a
   90.000: approvato.
5. `--chroma` esplicito negli script e arresto nel codice sopra i 100.000
   token: in coda (`coda.md`, "Giro A3 del carico (10/12/2026)", voci 1 e
   2; indice, righe 117 e 118), non in questo giro.

**Comandi, fermata per fermata.** Dalla cartella del progetto, con
`.venv\Scripts\python.exe -I -X utf8`; `C` sta per
`..\dati-grezzi\prova\carico-2026-12`.

*Fermata 1: copie e carico nella copia.*
1. `C\copie.py`: impronte file per file del Chroma vero e del file dei
   contesti; copia in `..\dati-grezzi\backup\carico-a3-2026-12-10\` (una
   cartella a parte: `--copia-chunk` rifiuta se esiste la cartella del
   giorno) e in `C\db\`; controlla che le due copie siano identiche al vero
   file per file; rifiuta se le cartelle esistono.
2. `C\nella_copia.py -m scripts.ingestione.carica_avvisi --solo <sha>` per
   i 10 file (senza `--prova`), rapporto in `C\carica_avvisi_copia.txt`.
3. `C\nella_copia.py C\controlla_copia.py`: le 1.187 righe di prima
   identiche tra il vero e la copia (id, testo, metadati, vettori bit per
   bit); 771 righe nuove, tutte con uno dei 10 sha; 1.958 in tutto, 1.642
   di avvisi; `impronta_archivio` prima e dopo; token della richiesta più
   grande per file con 2,0 caratteri per token (arresto a 90.000);
   impronte del Chroma vero prima e dopo.

*Fermata 2: prova dei contesti.*
4. `C\nella_copia.py -m scripts.diagnostica.genera_contesti --carico --prova --tetto-dollari 0.10`
   (riga 16, 45 frammenti).
5. `C\nella_copia.py -m scripts.diagnostica.genera_contesti --carico --prova --controlla`.
6. Costo vero, token veri e stimati per le 45 chiamate (rapporto; oltre il
   15% di errore si rifà il conto per la riga 34), tre contesti. Fermata.

*Fermata 3: tutti i contesti.*
7. `C\nella_copia.py -m scripts.diagnostica.genera_contesti --carico --tetto-dollari 1.50`.
8. `C\nella_copia.py -m scripts.diagnostica.genera_contesti --carico --controlla`;
   conteggio degli scartati (oltre il 10% ci si ferma) e token veri di ogni
   riga (sopra 100.000 ci si ferma).

*Fermata 4: campione.*
9. `C\campione.py`: `C\contesto\campione.html` e `campione.csv`, 25
   contesti (punto 1 delle correzioni), frammento e contesto affiancati,
   esito dei controlli solo come informazione. Lo giudica chi mantiene il
   progetto con la regola del punto 2.

*Fermata 5, dopo il giudizio.*
10. `C\nella_copia.py -m scripts.ingestione.esporta_contesti --carico`,
    poi lo stesso con `--scrivi` (file dei contesti della copia).
11. `C\nella_copia.py C\misura_r1.py --nome dopo --confronta a-secco`
    (regola: al più 1 trovato in meno in B, 2 in A).
12. `C\promuovi.py` (Streamlit in locale chiuso): il Chroma vero ha ancora
    le impronte della fermata 1 e la copia di sicurezza è intatta;
    `data\db\chroma` e `data\db\contesti_avvisi.jsonl` sostituiti con quelli
    della copia; il vero ora identico alla copia, file per file.
13. `python -m scripts.ingestione.esporta_contesti --carico` senza lo
    script della copia (atteso: "ha già l'aggiunta"); `python -m pytest`;
    `ruff check`; resoconto qui.

#### A.9.14 Giro A4: gli avvisi nell'archivio dell'app di prova (11/12/2026)

**Giro 4 di 5 della parte A.** Modalità Manual: questo giro scrive su
Postgres. Fermate con il via di chi mantiene il progetto a ognuna. Nessuna
chiamata al modello da parte di Claude Code, nessun commit, D10; indirizzi
e parole d'ordine del database non si stampano e non entrano in nessun
file; il proprietario si usa solo dal PC e solo per i comandi di scrittura
approvati; la tabella `chunk` non si tocca e nessuna tabella si cancella
senza il via; `src/config.py` non si cambia nella copia di lavoro. Non si
aprono il lotto 4, le 24 domande chiuse della fermata 4, le 20 domande
sulle spese, la metà di controllo e i file che la contengono, i file
`faq_*.txt` e le sezioni FAQ delle pagine salvate, e nessun file della
cartella `..\dati-grezzi\prova\19e\fermata-5\`. Ci si ferma se un
conteggio o un'impronta non torna, se `--stato` mostra un permesso
inatteso, se l'app non risponde dopo un cambio. Nei documenti il ruolo di
sola lettura si scrive `<ruolo_lettura>`; il nome vero sta solo nei
comandi.

**Stato:** fermata 0 approvata l'11/12/2026 con le decisioni sotto;
fermate 1-5 fatte l'11/12/2026 (esiti sotto); **giro A4 chiuso
l'11/12/2026**.

**Fermata 1: esito (11/12/2026).** SQL del ruolo eseguito da chi mantiene
il progetto nell'editor; sulla `chunk_motore` di oggi il ruolo ha il solo
`SELECT`, `anon` e `authenticated` non compaiono (letto da chi mantiene il
progetto). `--stato --ruolo-lettura <ruolo_lettura>`, con il proprietario
dal PC:
- Chroma (copia): 1.958 righe, 1.642 con sha256, 1.564 contesti validi;
- `chunk`: 316 righe; `chunk_motore`: 1.187 righe;
- protezione per righe accesa su `chunk` e `chunk_motore`, non forzata;
  la connessione è proprietaria e scavalca la protezione (atteso: è il
  proprietario del PC, riga 100 dell'indice);
- `chunk_motore`, ruolo di lettura: **protezione, regola e permessi a
  posto**.
Poi chi mantiene il progetto ha cambiato il secret dell'app di prova:
l'app è ripartita alle 10:49 e risponde con `<ruolo_lettura>` sulla
tabella vecchia. **Fermata 1 chiusa.**

**Fermata 2: esito, primo tempo (11/12/2026).**
- `--copia-motore`: 1.187 righe in `..\dati-grezzi\backup\2026-12-11\`
  (`chunk_motore.jsonl` sha256 `8cb8f5cd…`, `chunk_motore_vettori.npy`
  `15cce8ab…`, 1.823.360 byte).
- `--scrivi --tabella chunk_motore_nuova`: il primo lancio, con la
  conferma passata da PowerShell, non ha scritto niente («conferma non
  data»: il testo arriva con il BOM in testa; `coda.md`, "Giro A4 del
  carico (11/12/2026)", voce 3). Il secondo, con la conferma passata da
  Bash: **1.958 righe scritte, 1.564 con contesto**. Il messaggio finale
  indica `--controlla`, testo superato (stessa sezione, voce 2).
- `--proteggi --tabella chunk_motore_nuova --ruolo-lettura <ruolo_lettura>`:
  testo SQL letto prima con `--mostra-sql`, uguale a quello della fermata
  0; «Protetta chunk_motore_nuova».
- `--stato --tabella chunk_motore_nuova --ruolo-lettura <ruolo_lettura>`:
  1.958 righe; protezione accesa, non forzata; **protezione, regola e
  permessi a posto**.
- `--controlla --tabella chunk_motore_nuova`: Chroma 1.958 righe e 1.564
  contesti, tabella uguale; **allineamento sì**.
- Impronta: script `..\dati-grezzi\prova\carico-2026-12\a4\impronta.py`,
  mostrato prima del lancio. Dal Chroma (copia) e da `chunk_motore_nuova`,
  1.958 righe ciascuno: `9b9867f9ea7e507cf9da04262c321534896c22a4bc4d0d7a00c367b8bbd2ec61`,
  **uguali tra loro e all'attesa**. È il valore che R3 cerca nella riga
  `versioni` del registro.

**Fermata 3: scambio e R2 (11/12/2026).**
- `--scambia --righe-attese 1958 --ruolo-lettura <ruolo_lettura>
  --mostra-sql`: 27 righe, **identiche** a quelle della fermata 0 con il
  nome del ruolo al posto del segnaposto (confronto byte per byte, tolti
  i ritorni a capo di Windows). Lanciato con la conferma `chunk_motore`
  passata da Bash: «Scambio fatto».
- `--stato --ruolo-lettura`: `chunk_motore` 1.958 righe, protezione,
  regola e permessi a posto. `--stato --tabella chunk_motore_prima`: 1.187
  righe, protezione accesa, «il ruolo non ha SELECT» (lo stato voluto).
  `chunk` 316 righe, non toccata.
- `--controlla` su `chunk_motore`: Chroma e tabella 1.958 righe e 1.564
  contesti; **allineamento sì**.
- **R2** (`impronte_ordini --domande ..\a4\domande_r2.jsonl`, uscite
  `a4\r2_chroma.txt` e `a4\r2_postgres.txt`; Chroma 11:07-11:13, Postgres
  11:13-11:19): 21 righe, ordini A e B, **identiche**; impronta
  complessiva `2860cde2c1cbf49c` per tutti e due. Sugli errori solo le
  barre di caricamento dei due modelli. **R2 passa: via al riavvio.**

**Fermata 4: esiti sull'app di prova (11/12/2026), riportati da chi
mantiene il progetto** (Claude Code non si è collegato a Streamlit e non
ha letto il registro). App riavviata alle 11:37.
- **R3: passa.** `impronta_archivio` della prima riga dopo il riavvio
  uguale all'attesa (`9b9867f9…`), letta con la query su
  `registro.domande` (`versioni ->> 'impronta_archivio'`).
- **R4: passa.** Tempi di recupero, in ordine di domanda: 4,70 - 4,11 -
  4,44 - 4,05 - 4,21 - 4,27 - 4,05 - 4,30 - 4,47 - 4,01 s; due domande con
  «recupero -», fuori dalla mediana. Dieci valori, più dei 7 richiesti;
  mediana 4,24 s sui dieci (4,21 s senza il primo), massimo 4,70 s, contro
  la soglia di 10 s (prima del carico 3,76 s).
- **R5: passa.** Stessa ora di avvio in tutte le righe, nessun riavvio.
  Memoria massima 2.031.040 kB (circa 1.983 MB) nella serie, salita a
  2.223.416 kB (circa 2.171 MB) in tre domande successive, dalla 15 alla
  20; sotto la soglia di 2.764.800 kB (2.700 MB), ma sopra l'attesa di
  1.830-1.870 MB, e sale a scatti (`coda.md`, "Giro A4 del carico
  (11/12/2026)", voce 5).
- **Verifica a mano: passa.** Riproduttori, operatore forestale e welfare
  aziendale citano l'avviso nuovo con la pagina; i dati controllati sul
  PDF sono giusti. Osservazioni in coda (stessa sezione, voci 4, 6 e 7).
  Un'osservazione sulla selezione (per selezionare un bando bisogna
  prima farselo citare) è stata ritirata da chi mantiene il progetto lo
  stesso giorno: non è un limite, chi conosce il bando lo nomina nella
  domanda e l'app risponde su quello; la selezione serve quando il bando
  si scopre da una risposta.
- **Carico chiuso** per la regola scritta (A.9.6, con le correzioni di
  questa sezione).

**Decisione di chi mantiene il progetto dell'11/12/2026:** nessun secondo
carico su Streamlit; il prossimo carico si fa con il server in uso
(`coda.md`, stessa sezione, voce 5).

**Fermata 5: chiusura (11/12/2026).** `python -m pytest`: 2504 passati,
3 deselezionati, 2 xfail (come prima del giro). `ruff check`: 11
segnalazioni, le stesse note. `git grep` del nome della cartella
dell'utente e del nome del ruolo: nessuna riga. Cambiano solo documenti
(`piano-verso-la-demo.md`, `coda.md`, `modifiche-in-attesa.md`); nessun
file di `src/`, `app/`, `scripts/` o `tests/`, nessun CSV.

**Giro A4 chiuso l'11/12/2026. Carico degli avvisi chiuso.**
- Su Postgres `chunk_motore` ha **1.958 righe** (1.642 di avvisi, 1.564
  contesti), `impronta_archivio` `9b9867f9ea7e…`, uguale al Chroma vero;
  protetta, letta dall'app di prova con `<ruolo_lettura>` (riga 100
  dell'indice fatta per l'app di prova; la demo legge ancora `chunk` con
  i suoi secrets). R2, R3, R4, R5 e la verifica a mano passano.
- Nessuna chiamata al modello da parte di Claude Code in questo giro; le
  domande sull'app le ha fatte chi mantiene il progetto.
- Strumenti fuori dal repository, in `..\dati-grezzi\prova\carico-2026-12\a4\`:
  `domande_r2.py` (con `domande_r2.jsonl` e `domande_r2_scelta.txt`),
  `impronta.py`, le uscite di R2.

**Che cosa resta da cancellare, e quando lo propongo.** Niente si
cancella senza il via di chi mantiene il progetto.
- `chunk_motore_prima` su Postgres (1.187 righe, l'archivio di prima,
  senza permessi per il ruolo): è il ritorno indietro in un minuto
  (`--scambia --indietro`). Come in A.9.5, si toglie dopo le misure e una
  settimana d'uso: **lo propongo il 18/12/2026**, con `--togli --tabella
  chunk_motore_prima` (da verificare prima che lo script lo accetti) e
  una riga di `--stato` prima e dopo.
- Sul PC, copie dell'archivio di prima: `..\dati-grezzi\backup\2026-12-11\`
  (`--copia-motore` della `chunk_motore` di prima) e
  `..\dati-grezzi\backup\carico-a3-2026-12-10\` (Chroma e contesti di
  prima). Propongo di **tenerle** fino al prossimo carico: sono le sole
  copie dello stato di prima quando `chunk_motore_prima` non ci sarà più.
- Sul PC, copie in più: `..\dati-grezzi\prova\carico-2026-12\vero-sostituito\`
  (seconda copia del Chroma di prima, uguale alla copia di sicurezza) e
  `..\dati-grezzi\prova\carico-2026-12\db\` (la copia di lavoro, uguale al
  Chroma vero di oggi). **Le propongo il 18/12/2026**, insieme a
  `chunk_motore_prima`, dopo aver ricontrollato le impronte contro la
  copia di sicurezza e contro il Chroma vero.
- Nessuna tabella in più su Postgres: il nome `chunk_motore_nuova` è
  libero per il prossimo carico.

**Decisioni di chi mantiene il progetto dell'11/12/2026 (fermata 0).**
1. **R2 sulle 21 domande della taratura**, non su quelle della fermata 5:
   nessun file della cartella `fermata-5` si apre. Dalla taratura del 19d
   già usata da R1 (97 fatti, i due fogli, senza domande a mano), le 21 con
   lo sha256 più basso dell'id del fatto (il numero di riga della misura
   come testo, scostamento del secondo foglio compreso), nell'ordine delle
   impronte. Script `..\dati-grezzi\prova\carico-2026-12\a4\domande_r2.py`;
   file `domande_r2.jsonl` (21 righe, 8 bandi, sha256 `31cfbe27387a…`) e
   l'elenco delle righe scelte `domande_r2_scelta.txt`, accanto; nessun
   testo stampato. Righe: 2:39, 2:47, 55, 51, 2:86, 2:85, 2:38, 2:49, 2:68,
   2:63, 2:111, 65, 2:12, 50, 91, 2:93, 2:42, 53, 2:13, 2:30, 2:69. Tutte
   con `id_bando`: ogni domanda dà l'ordine A e l'ordine B. Corregge la
   riga R2 di A.9.6 (le 21 domande della fermata 5).
2. **Nome del ruolo**: lo scrive chi mantiene il progetto in chat alla
   fermata 1; resta nei comandi, mai in un file.
3. **R2 prima del riavvio** dell'app (come la riga R2 di A.9.6): se non
   passa, si torna indietro senza che l'app abbia mai letto la tabella
   nuova.
4. **`--proteggi` subito dopo `--scrivi`, prima di `--controlla`**: le
   fermate 2 e 3 della consegna diventano una, con una pausa dopo
   `--scrivi` per mostrare l'esito. Motivo: su Supabase una tabella nuova
   in `public` riceve per impostazione i permessi di `anon` e
   `authenticated`; così resta esposta il meno possibile.
5. **Nessun controllo dal terminale con l'indirizzo del ruolo.** Bastano
   la fermata 1 (una domanda sull'app con il ruolo), `--stato` e R3.
6. **`--tabella` in `impronte_ordini`**, per fare R2 sulla tabella nuova
   prima dello scambio: in coda (`coda.md`, "Giro A4 del carico
   (11/12/2026)", voce 1; indice, riga 127).
7. **R4 e R5 con 10 domande fatte a mano** sull'app di prova, distanziate,
   comprese le 4 della verifica a mano (A.9.6): mediana del tempo di
   recupero sulle domande 2-10 sotto 10 s; memoria massima sotto 2.700 MB;
   nessun riavvio. Corregge le 21 domande di fila di A.9.6.
8. **`CONNECTION LIMIT 10`** per il ruolo, non 5: l'app di prova apre una
   connessione all'avvio (e a ogni riavvio), Docker in locale un'altra
   quando userà lo stesso ruolo, e il pooler può tenere aperte per un po'
   connessioni già chiuse dal programma. 10 lascia margine.

**SQL del ruolo, eseguito da chi mantiene il progetto nell'editor di
Supabase** (segnaposti; parola d'ordine di sole lettere e cifre, almeno 32
caratteri, così l'indirizzo non va codificato):
```sql
CREATE ROLE <ruolo_lettura> WITH LOGIN PASSWORD '<parola_d_ordine>'
  NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS
  CONNECTION LIMIT 10;
ALTER ROLE <ruolo_lettura> SET default_transaction_read_only = on;
GRANT CONNECT ON DATABASE postgres TO <ruolo_lettura>;
GRANT USAGE ON SCHEMA public TO <ruolo_lettura>;
GRANT SELECT ON TABLE public.chunk_motore TO <ruolo_lettura>;
BEGIN;
ALTER TABLE public.chunk_motore ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON TABLE public.chunk_motore FROM PUBLIC, anon, authenticated;
DROP POLICY IF EXISTS lettura_archivio ON public.chunk_motore;
CREATE POLICY lettura_archivio ON public.chunk_motore
  AS PERMISSIVE FOR SELECT TO <ruolo_lettura> USING (true);
COMMIT;
```
La regola di lettura serve: la protezione per righe su `chunk_motore` è
accesa dal 04/12/2026 senza regole (piano della fermata 5, 0.3), e senza
regola il ruolo vedrebbe zero righe. Il proprietario non è soggetto alla
protezione (non forzata): l'app, finché usa il proprietario, non se ne
accorge. Solo se la lettura del ruolo fallisse sul tipo `vector`:
`GRANT USAGE ON SCHEMA extensions TO <ruolo_lettura>;`.

**Secrets dell'app di prova.** Cambia solo `DATABASE_URL`: stesso host,
porta e parametri di oggi, con utente e parola d'ordine del ruolo; con il
pooler l'utente è `<ruolo_lettura>.<rif_progetto>`, con l'indirizzo
diretto solo `<ruolo_lettura>`. `DATABASE_URL_DOMANDE`, la chiave del
modello e `RAG_PROFILO` non cambiano; la demo non cambia. Il `.env` del PC
non cambia (resta il proprietario, per scrivere e per R2). Docker in
locale: niente di obbligatorio; il suo file d'ambiente può passare al
ruolo dopo il giro.

**Fermate.** `ap` sta per `.venv\Scripts\python.exe -m scripts.ingestione.archivio_postgres`.
1. SQL del ruolo (chi mantiene il progetto); `ap --stato --ruolo-lettura NOME`
   (atteso su `chunk_motore`: 1.187 righe, "protezione, regola e permessi
   a posto"); cambio del secret, riavvio, una domanda sulla tabella
   vecchia. Si prosegue solo se risponde.
2. `ap --copia-motore` (la `chunk_motore` di oggi in
   `..\dati-grezzi\backup\<data>\`); `ap --scrivi --tabella chunk_motore_nuova`
   (atteso: 1.958 righe, 1.564 con contesto). **Pausa: esito a chi mantiene
   il progetto.** Poi `ap --proteggi --tabella chunk_motore_nuova
   --ruolo-lettura NOME` (prima con `--mostra-sql`); `ap --controlla
   --tabella chunk_motore_nuova` (allineamento sì); `impronta_archivio`
   dal Chroma e dalla tabella, uguale a `9b9867f9ea7e…` (A.9.13, fermata
   1: l'impronta dipende solo da id e testi, i contesti non la cambiano);
   `ap --stato --tabella chunk_motore_nuova --ruolo-lettura NOME`.
   **Fermata: stato mostrato prima dello scambio.**
3. `ap --scambia --righe-attese 1958 --ruolo-lettura NOME` (prima con
   `--mostra-sql`); `ap --stato --ruolo-lettura NOME` (atteso "a posto");
   `ap --stato --tabella chunk_motore_prima --ruolo-lettura NOME` (atteso:
   solo "il ruolo non ha SELECT"); `ap --controlla`; R2.
4. Riavvio dell'app (chi mantiene il progetto); R3; le 10 domande di R4,
   R5 e della verifica a mano.
5. pytest, ruff, `git grep`, resoconto qui, comandi git.

**R4 e R5, come si fanno.** Le domande sull'app online le fa a mano chi
mantiene il progetto: Claude Code non si collega a Streamlit e
`PROVA_ORDINI` è spento. Ordine proposto, con le domande scritte prima di
cominciare e fuori da ogni insieme di prova:
- 1: la prima dopo il riavvio, di riscaldamento; la sua riga del registro
  serve a R3; il suo tempo non conta;
- 2-4: le tre della verifica a mano, con il bando scelto con "Seleziona";
- 5: la domanda senza selezione della verifica a mano;
- 6-10: cinque domande che nominano un bando con avviso (meglio se tra i
  dieci nuovi), così il recupero nei documenti parte.

Dove si leggono: sotto ogni risposta, la riga «diagnosi · avvio … ·
domande dall'avvio N · recupero X s · memoria massima Y kB» (accesa nel
profilo `prova`, `DIAGNOSI_ONLINE`). `tempo_recupero` è anche nella riga
del registro. La memoria è in kB: la soglia di 2.700 MB è 2.764.800 kB.
Mediana sulle domande 2-10: 9 valori, il quinto in ordine crescente.
Riavvio: l'ora di avvio deve essere la stessa in tutte e 10 le righe.

**Confermate da chi mantiene il progetto l'11/12/2026** (erano proposte):
- una domanda con «recupero -» (nessuna ricerca nei documenti) non entra
  nella mediana; se tra la 2 e la 10 restano meno di 7 valori, R4 non è
  chiusa e si aggiungono domande che nominano un bando con avviso fino a
  7 valori;
- con le domande distanziate, il contatore può saltare per le domande di
  altri visitatori: un salto con la stessa ora di avvio non è un riavvio.

**Come si torna indietro.**
- Fermata 1: si rimette il secret di prima e si riavvia; nell'editor, se
  si vuole, si tolgono regola, `SELECT` e ruolo. Protezione accesa e
  revoca ad `anon` e `authenticated` possono restare.
- Fermata 2: `ap --togli --tabella chunk_motore_nuova`, solo con il via
  (cancella una tabella); l'app non se ne accorge; la copia resta.
- Fermate 3 e 4: `ap --scambia --indietro --ruolo-lettura NOME`, poi
  riavvio. Dopo, `--controlla` contro il Chroma non torna allineato,
  perché il Chroma vero è già quello nuovo: Chroma e `chunk_motore` si
  tornano indietro insieme (il Chroma di prima è in
  `..\dati-grezzi\prova\carico-2026-12\vero-sostituito\` e nella copia
  `..\dati-grezzi\backup\carico-a3-2026-12-10\`), con un passo proposto a
  parte.
- Fermata 5: niente sul database.

#### A.9.15 Giro A5: scarico dei lotti 1b, 2 e 1c (14/12/2026)

**Giro 5 di 5 della parte A** (il margine di A.9.7): il tetto è
raggiunto. Consegna di chi mantiene il progetto del 14/12/2026 (V24
corretta in A.9.12): lotti 1b e 2 e lotto 1c **scaricati come soli
file**. Niente archivio, contesti, Chroma o Postgres, nessuna chiamata al
modello, registro degli avvisi non toccato. In più, con il via: i 3
addendum di Arti delle righe 19 e 21, una richiesta alla pagina della
riga 35 e una pagina per la riga 22.

**Strumento.** Come A.8: script fuori dal repository, in
`..\dati-grezzi\strumenti\scarico-2026-12-14\`, con `Lettore` e le stesse
regole più strette (un nuovo tentativo al più, nessuno su un 429; 401, 403
e 429 fermano il sito; un file non PDF ferma tutto). Gli indirizzi vengono
dalle pagine salvate il 23-24/11, tagliate alla prima "faq".

**Richieste: 17**, tutte al primo tentativo con codice 200: 4 robots.txt,
11 file e 2 pagine. **11 file su 11**, tutti PDF; nessun blocco, nessuna
eccezione al robots.txt. Cartella `..\dati-grezzi\avvisi\2026-12-14\`, con
`elenco.csv` (indirizzo, ora, codice, byte, sha256) e
`controllo_meccanico.csv`.

**Esiti** (prima pagina guardata dallo strumento; il controllo a mano lo
fa chi mantiene il progetto):
- lotto 1b, righe 26, 24, 23, 20: avvisi veri. La riga 24 non ha
  "Allegato 1" in testa: c'è un frontespizio, quindi il controllo
  meccanico della regola di A.2 non passa;
- lotto 2, righe 19 e 21: gli avvisi originali del 2024. I 3 addendum
  (decreti 400/2026 e Arti 37/2026 per la riga 19, 401/2026 per la riga
  21) sono di una pagina, con testo pieno, e sostituiscono un articolo
  ciascuno. L'addendum 401/2026 cita l'avviso come «Decreto n. 160 del
  05/03/2024», la scheda dice 205/2024: dubbio;
- lotto 1c, riga 14: testo «aggiornato alle modifiche» del decreto
  23818/2026, diverso dall'originale del 10/12;
- lotto 1c, riga 6: testo «aggiornato alle modifiche». Il nome del file
  dice decreto 670 del 15/01/2025, la pagina e la scheda dicono 270 del
  25/01/2025, e il PDF non porta nessuno dei due numeri: **dubbio**,
  decide chi mantiene il progetto. Senza valore di prova: «Apaci» non
  compare più (7 volte nell'originale);
- riga 35: pagina uguale al 23/11, nessun testo in vigore dopo il
  12930/2026. Resta fuori;
- riga 22: la pagina del MIT si taglia alla prima "faq" subito dopo il
  titolo, senza collegamenti prima. Non scaricato.

Le righe 19-21, 23, 24 e 26 scadono entro il 31/12/2026: i file servono
al corpo di prova, non all'app.

---

## Parte B. Corpo di prova con i bandi vecchi, piccolo

### B.1 Quali bandi

Dai 20 candidati e 10 riserve di `docs/candidati-pdf-scaduti.md`, solo
dai **siti che già leggiamo** (robots.txt letto o annotato in
`fonti.csv`), per non aprire siti nuovi per materiale di prova:

| Gruppo | Bandi (righe dello studio del 07/12) | Sito | Comuni | Imprese | Terzo settore |
|---|---|---|---|---|---|
| Regione | 1, 2, 3, 4; riserve 2 (Nidi), 3 (conciliazione), 4 (Amianto) | regione.toscana.it | 1, 2, 3, 4, R2, R4 | 2, 3 | 1, 2, 3, 4, R3 |
| GAL | 5, 6 | montagnappennino.it (robots.txt controllato il 12/11) | 5 | 6 | 5 |
| Ministero delle Imprese | 11, 12, 13, 14 | mimit.gov.it (letto il 19/11) | | tutti | |
| Sviluppo Toscana | riserva 1 (Bando Neve) | sviluppo.toscana.it (controllato il 13/11) | | R1 | |
| Cultura, Spettacolo | 17 (Sistema Musicale) | spettacolo.cultura.gov.it (letto il 19-20/11) | | 17 | |

**15 bandi**: per comuni o enti pubblici 7, per imprese 9, per il terzo
settore 6 (un bando conta in più gruppi). **I bandi per i comuni sono
pochi e quasi tutti della Regione**: fuori dalla Regione c'è solo il GAL
(riga 5). Per stare sui siti già letti si supera il tetto di 4 per ente
dello studio del 07/12 (la Regione ne ha 7): decisione V7. Camera di
Commercio, Presidenza del Consiglio, GSE e gli altri siti della Cultura
restano fuori finché non se ne legge il robots.txt.

Delle 15, 5 hanno la pagina salvata con i PDF (righe 1, 2, R2, R3, R4);
per le altre si scarica prima la pagina.

### B.2 Archivio separato

Come proposto il 07/12, con una correzione voluta dalla decisione 5:
**anche il registro sta fuori dal repository**.
- File: `..\dati-grezzi\corpo-prova\<data>\` (pagine, PDF, `richieste.csv`,
  robots.txt), fuori da `avvisi\`: `registra_avvisi` e `carica_avvisi`
  non lo vedono.
- Registro: `..\dati-grezzi\corpo-prova\documenti.csv`, stesse colonne di
  `documenti_bandi.csv` più `stato_al_registro`. Non in `data/processed/`,
  non in `TABELLE_DA_CSV`.
- Chroma: `..\dati-grezzi\corpo-prova\chroma\` e il suo file dei contesti;
  mai Postgres. Il motore lo apre già da una cartella diversa
  (`ArchivioChroma(cartella, file_contesti=...)` in `src/motore.py`).
- I bandi stessi **sono già in `bandi.csv`** (sono i 65 scaduti senza
  avviso): i dati strutturati ci sono, non si aggiungono righe.

**Con o senza contesti.** Frammenti stimati: circa 750 (15 file, media
51). Con i contesti: **circa 0,50 $**, e il corpo si cerca come l'app
(ordine c-LR "tutte"). Senza: 0 $, ma il recupero è diverso da quello
dell'app e i risultati non si confrontano. **Raccomando con i contesti.**

### B.3 "Come se fossero aperti"

| | Data di riferimento nel passato | Interruttore solo di prova |
|---|---|---|
| Come | `data_fissata(giorno)` di `src/database/interrogazioni_bandi.py`, già usata dagli script di misura: per ogni domanda la data di un giorno in cui il bando era aperto (per esempio 30 giorni prima della scadenza, o l'apertura se è dopo) | un insieme di id trattati come aperti, letto da `scaduto` e dallo stato dei frammenti |
| Codice in `src/` | nessuno | sì, nel calcolo dello stato, che usa anche l'app |
| Dati | invariati | invariati |
| Effetto collaterale | gli altri bandi appaiono come erano a quella data; un bando pubblicato dopo, con la scadenza dopo, sembra già aperto | nessuno sugli altri bandi |
| Rischio | solo nelle prove, fuori dall'app | un interruttore che tocca lo stato dei bandi, da tenere spento ovunque fuori dalle prove |

**Raccomando la data nel passato**, una per domanda: nessun codice nuovo
in `src/`. L'effetto collaterale conta poco perché le domande del corpo
si fanno **con il bando selezionato** (entrata con `bandi_scelti`, regole
D6 e D7 della tappa 7): i dati e i frammenti sono quelli del bando, non
un elenco.

### B.4 Domande e strumento per il controllo a mano

**Domande**: quattro modelli fissi per bando, scritti dal codice, con il
bando selezionato: "Chi può presentare domanda?", "Qual è il contributo
massimo?", "Quali spese sono ammissibili?", "Entro quando e come si
presenta la domanda?". 15 × 4 = 60 domande, più quelle che chi mantiene
il progetto vorrà aggiungere. Costo: circa 0,05 $ a domanda, **circa
3 $**; tetto 5 $.

**Strumento**: uno script fuori dal repository
(`..\dati-grezzi\corpo-prova\`) scrive una pagina HTML statica, da aprire
nel browser, e un CSV per i giudizi. Per ogni domanda:
- bando, domanda, risposta, colore della verifica;
- per ogni citazione: documento, pagina, il passo citato (testo del
  frammento) e **due collegamenti**: al PDF locale alla pagina giusta
  (`file.pdf#page=N`, percorso relativo alla pagina HTML) e all'indirizzo
  ufficiale con `#page=N`;
- nel CSV: id della domanda, giudizio (giusta, parziale, sbagliata,
  citazione sbagliata), nota.

Lo stesso formato serve poi per le domande vere del registro (parte C):
chi controlla apre la pagina del PDF e verifica, come chiede la decisione
6.

### B.5 Giri della parte B

| Giro | Che cosa | Rete | Modello |
|---|---|---|---|
| B1 | pagine e robots.txt dei siti, scarico dei 15 file, controlli come A.2, registro del corpo | **sì** (Manual) | no |
| B2 | carico nel Chroma del corpo, contesti (≤ 1 $), 60 domande (≤ 5 $), pagina HTML del controllo | no | **sì** (Manual) |
| B3 | margine | | |

**Tetto: 3 giri.** Usa il codice generalizzato in A1: senza A1 costa di
più.

---

## Parte C. Imparare dall'uso

### C.1 Il registro come insieme di prova

Il registro del passo 20 salva per ogni risposta quanto serve per
rileggerla, riverificarla e rifarla (piano del passo 20, sezione 2.3).
Tre strumenti, nell'ordine:
1. **Riverifica (C8, rimandata)**: `esporta_domande.py --riverifica`,
   già previsto: rilancia il verificatore di oggi sulle righe esportate e
   scrive il livello nuovo accanto. Serve dopo ogni correzione del
   verificatore (righe 36-41 dell'indice). Nessun modello.
2. **Rigioco** (nuovo, da proporre): uno script che per le righe esportate
   rifà la domanda da capo con il codice di oggi (domanda, ente,
   `bandi_scelti`, `proposti`, data di riferimento della riga) e scrive per
   ciascuna che cosa è cambiato: frammenti (per impronta del testo),
   bandi citati, colore della verifica, lunghezza della risposta. Costa
   come una domanda, circa 0,05 $; si lancia su un gruppo scelto (per
   esempio le risposte con "No" o con una segnalazione), con un tetto.
3. **Confronto delle richieste senza modello**: per le correzioni che
   toccano solo il recupero o i dati, si ricostruisce la richiesta
   (`richiesta` salvata) e si confronta: zero costo.

**Che cosa resta protetto da D10.** Claude Code non legge domande e
risposte salvate senza un via esplicito; gli script stampano solo
conteggi e scrivono i dettagli in `..\dati-grezzi\registro\`, che legge
chi mantiene il progetto. Propongo in più una regola per non tarare e
misurare sulle stesse domande (decisione V11): **un terzo delle righe è
di controllo**, scelto dal codice con l'impronta di `id_risposta` (per
esempio resto 0 della divisione per 3), e non si usa mai per decidere una
correzione, solo per misurarla dopo.

### C.2 Che cosa guardare ogni settimana, senza cruscotto

Dall'editor SQL di Supabase, con le viste del passo 20, circa 15 minuti:
1. quante risposte, quante sessioni, quanti errori del servizio (righe
   ridotte);
2. "Ha risposto?": quanti Sì e quanti No; **ogni No si legge**;
3. **ogni segnalazione si legge**, per categoria; "Manca un bando che
   conosco" va nella lista delle fonti e dei bandi da cercare;
4. colore della verifica: quante rosse e arancioni; delle rosse se ne
   apre qualcuna (falso allarme o errore vero);
5. `bandi_senza_avviso_richiesti`: i bandi selezionati senza avviso, cioè
   la lista di priorità per lo scarico (`docs/candidati-pdf-aperti.md`,
   "Una soluzione forse migliore", punto 1);
6. una volta al mese: spazio del database e cancellazione delle righe
   oltre la conservazione (indice, riga 102).

Ogni caso utile diventa una voce in coda con l'`id_risposta`, mai il
testo della domanda (piano del passo 20, sezione 4: nel repository solo
conteggi e identificativi).

### C.3 Che cosa dire a chi prova la demo

Testo proposto, da dare insieme al collegamento:

> È un prototipo: le risposte vanno controllate sulla pagina del bando.
> Ci serve sapere soprattutto **che cosa non funziona e che cosa manca**.
> Sotto ogni risposta: "Ha risposto alla tua domanda?" e "Segnala un
> errore". Segnala anche quando **manca un bando che conosci** o una
> fonte che usi (scegli "Manca un bando che conosco" e scrivi il nome nella
> nota), quando un bando proposto non c'entra o è scaduto, e quando un
> dato non corrisponde a quello del documento citato. Fai le domande come
> le faresti a un collega, con i casi veri. Non scrivere nomi o dati
> personali: le domande vengono salvate.

### C.4 Giri della parte C

| Giro | Che cosa | Modello |
|---|---|---|
| C1 | `--riverifica` (C8) e lo script di rigioco, con righe finte; la regola del terzo di controllo | no (righe finte) |
| C2 | prima prova sulle righe vere, **lanciata da chi mantiene il progetto**, con il via per D10 | sì, con un tetto (per esempio 2 $ per 40 righe) |
| C3 | margine | |

**Tetto: 3 giri.** La lettura settimanale non è un giro: è una routine.

---

## Parte D. Ricevere materiale esterno, se arriva

Niente di questa parte è una condizione per le altre.

### D.1 Formati da chiedere

| Materiale | Formato | Minimo per riga | Perché |
|---|---|---|---|
| Elenco di fonti | CSV (o foglio) | nome, indirizzo della pagina elenco, ente, tipo (bandi, notizie, gazzetta), a chi si rivolge, frequenza, accesso (pubblico, iscrizione, riservato), note | è la forma di `fonti.csv`; l'accesso dice subito se la fonte si può leggere con le nostre regole |
| Storico di bandi con i documenti | una cartella per bando con i **PDF originali** (non scansioni) e un CSV indice | id dell'ente, titolo, ente che emette, indirizzo della pagina ufficiale, apertura, scadenza, beneficiari, forma dell'aiuto, nomi dei file con il ruolo (avviso, allegato, proroga, graduatoria) | entra nel corpo di prova con lo stesso registro della parte B; i PDF originali hanno il testo, le scansioni no |
| Domande reali | CSV o JSONL | id, testo (già ripulito), mese, tipo di chi chiede (categoria, non nome), bandi di riferimento se noti, risposta data (se c'è), esito (trovato, non trovato, non ammissibile) | è la forma dell'insieme di prova; la risposta data serve come attesa |

### D.2 Dove va

`..\dati-esterni\<consegna>\` (accanto alla cartella del progetto e a
`dati-grezzi`, non dentro: cartella sua, distinta dai dati nostri), con
un file `LEGGIMI.txt` per consegna: data, che cosa è, condizioni d'uso
concordate, scadenza della conservazione. Mai nel repository, mai nei
documenti (nei documenti solo conteggi e "materiale dell'ente esterno").

### D.3 Come entra senza mescolarsi

- **Storico**: un Chroma suo, `..\dati-esterni\<consegna>\chroma\`, con il
  suo registro; il motore lo apre come il corpo di prova (B.2). Si può
  cercare insieme al corpo nostro solo in uno script di prova, mai
  nell'app. I bandi dello storico non entrano in `bandi.csv` (che è nel
  repository pubblico): i loro dati strutturati restano nel CSV indice
  della consegna. Un bando dello storico che è anche pubblico e aperto
  si prende **dalla pagina ufficiale**, come ogni altro, non dalla
  consegna.
- **Domande**: un insieme a sé, con la stessa divisione in taratura e
  controllo, mai letto per intero da Claude Code senza un via (come D10).
  Le domande con risposta diventano casi con l'attesa; quelle senza, casi
  per il rigioco.
- **Fonti**: entrano in `fonti.csv` solo dopo il controllo di sempre
  (robots.txt, condizioni d'uso, pagina ufficiale); la consegna dice solo
  dove guardare.

### D.4 Dati personali nelle domande

- Chiedere che **l'ente li tolga prima di mandarle** (nomi, ditte,
  codici fiscali, recapiti, importi legati a una persona).
- All'arrivo, un controllo meccanico (email, telefoni, codici fiscali,
  partite IVA, IBAN, nomi propri dopo "sig.", "ditta"): le righe che lo
  fanno scattare vanno in quarantena e si chiede all'ente.
- **Mandare le domande al modello per il rigioco è un invio a un
  fornitore** (oggi Anthropic): va scritto nell'accordo.

### D.5 Che cosa NON si fa senza un accordo scritto

- usare il materiale oltre la prova (per esempio mostrarlo agli utenti o
  citarlo nelle risposte);
- mandarlo a servizi esterni (modelli, database in cloud);
- metterne qualunque parte nel repository o in documenti pubblici, anche
  come esempio;
- darlo ad altri, compreso chi prova la demo;
- tenerlo oltre il termine concordato, o tenerne copie dopo la fine;
- pubblicare risultati ricavati, anche aggregati.

### D.6 Domande da chiarire con l'ente prima di ricevere i dati

1. **Uso consentito**: solo prova e misura, o anche nell'app? Citabile?
2. **Proprietà** del materiale e dei risultati (misure, correzioni
   ricavate).
3. **Conservazione**: per quanto, dove (sul PC, in cloud), che cosa si fa
   alla fine (restituzione o cancellazione, con conferma).
4. **Dati personali**: chi li toglie, chi è titolare del trattamento per le
   domande, su quale base sono state raccolte, se l'uso per la prova è
   compatibile con quello per cui sono state raccolte.
5. **Fornitori**: se si possono mandare al modello e a quale (paese,
   condizioni del fornitore).
6. **Riservatezza**: che cosa si può dire pubblicamente della
   collaborazione e dei risultati.
7. **Fonti a pagamento o riservate** dell'ente: se la licenza consente
   l'uso da parte nostra.

**Dove serve un parere** (non lo do io): ruoli nel trattamento dei dati
personali (titolare, responsabile, contitolari) e accordo relativo;
compatibilità dell'uso e base giuridica; trasferimento ai fornitori;
diritti su banche dati e documenti; forma dell'accordo di riservatezza.

---

## Parte E. Prima di dare la demo a più persone

Elenco, non progetto:
1. **Ospitalità**: oggi una persona usa circa 1810 MB su 3072; più
   persone insieme non sono mai state misurate (indice, riga 85; piano
   Docker).
2. **Accesso**: password sul proxy o elenco di utenti; limite di domande
   per sessione e tetto giornaliero (passo 21).
3. **Parere sulla privacy** del registro (piano del passo 20, sezione 4,
   decisione D15): finché non c'è, solo il consulente pilota.
4. **Utente di sola lettura su `chunk_motore`** (indice, riga 100, "prima
   del pilota").
5. **Fonti nuove per prime**: ministeri, soprattutto i bandi per i comuni
   (indicazione del 09/12, indice riga 93): MIT (elenco dei contributi
   attivi), poi Interno, Finanza locale (`docs/piano-fonti-burt-ministeri.md`,
   sezione 3.2); prima ancora, la scansione regolare del Portale della
   Regione (passo 11), che lo studio mette davanti a tutte.
6. **Qualità visibile al primo uso**: date in formato tecnico e "fonte:"
   ripetuto (riga 59); bandi scartati tra i citati con "Seleziona" (righe
   78, 96); anno sbagliato nelle scadenze degli elenchi (riga 23); falsi
   rossi del verificatore (righe 36-37); avviso "prototipo" già acceso.

---

## Parte F. Un'app sola

**Decisione di chi mantiene il progetto (10/12/2026).** Oggi `main` ha
tutto spento e il ramo `prova-fermata-5` ha **otto interruttori**
diversi (`SPOSTAMENTI_VICINI`, `ORDINE_C_LR`, `MOTORE_SU_POSTGRES`,
`AVVISO_PROTOTIPO`, `DIAGNOSI_ONLINE`, `FILTRO_PER_BANDO`,
`SELEZIONE_BANDI`, `SALVA_DOMANDE`: `docs/mappa-del-progetto.md`,
Appendice C), con un'unione a mano di `main` nel ramo a ogni giro.
Quando ci sarà il server, l'app ufficiale si costruisce da `main` con
motore nuovo, avvisi, selezione e salvataggio accesi, e il doppio binario
finisce. Fino ad allora l'app di prova resta quella di oggi e la demo su
Streamlit resta com'è.

### F.1 Che cosa comporta accendere gli interruttori su `main`

**I valori ufficiali** (proposta):

| Interruttore | App ufficiale | Motivo |
|---|---|---|
| `ORDINE_C_LR`, `MOTORE_SU_POSTGRES`, `FILTRO_PER_BANDO`, `SPOSTAMENTI_VICINI = (-1, 1)` | acceso | il motore nuovo misurato (fermate 1-3 e 5) |
| `SELEZIONE_BANDI` | acceso | tappa 7 |
| `SALVA_DOMANDE` | acceso | passo 20; con più persone solo dopo il parere sulla privacy (parte E) |
| `AVVISO_PROTOTIPO` | acceso | la riga "prototipo" resta finché l'app è una prova |
| `DIAGNOSI_ONLINE` | **spento** per chi usa l'app | la riga di diagnosi (memoria, tempo) serve a chi misura; il tempo del recupero si salva comunque nel registro se l'interruttore è acceso, quindi va deciso (V16) |
| `PROVA_ORDINI` | **spento**, solo di prova | sezione delle impronte, solo per le misure |
| `FILTRO_SUI_GEMELLI` | spento | decisione del 30/11/2026; la scelta tra gemelli la fa l'utente (tappa 7) |
| `DOMANDA_A_TRE_VOCI` | non esiste | passo rimandato |

**Quali test vogliono oggi gli interruttori spenti.** Il conto esatto
non si può fare senza far girare la suite con i valori ufficiali: si
misura nel giro F1, come nella fermata 5 si misurò sulla copia del ramo
(`docs/piano-fermata-5.md`, sezione 0.2: allora 11 test di `main`
fallivano sul ramo, più 13 casi fermati dal Chroma). Oggi, letti dal
codice dei test:
- `tests/test_fermata_5.py`: `SPENTI_SU_MAIN` e
  `test_interruttori_del_ramo_spenti_su_main` (vuole spenti i sette del
  ramo e `PROVA_ORDINI`); `test_interruttori_spenti_con_postgres_come_prima`
  con l'impronta `RIFERIMENTO_SPENTO`;
- `tests/test_selezione_bandi.py`: `SPENTI_SU_MAIN` (gli interruttori che
  la catena legge);
- i test "interruttore spento, come prima": `tests/test_catena_c_lr.py`
  (almeno 4, tra cui `test_app_con_postgres_l_interruttore_non_ha_effetto`),
  `tests/test_filtro_bando.py` (almeno 6), `tests/test_vicini.py`,
  `tests/test_pagina_selezione.py` (T11), `tests/test_pagina_passo_20.py`
  (T1, T2), `tests/test_interrogazioni_bandi.py` (uno), che oggi usano il
  valore di `config.py` come "spento".

**Come cambiano**: dipende da come si accendono (F.2).
- Se si cambiano i valori in `config.py`, ognuno di questi test deve
  rimettere da sé gli interruttori spenti (con `monkeypatch`), e i test
  dei "valori di `main`" diventano test dei "valori ufficiali": una
  modifica a decine di test esistenti, ognuna da autorizzare (CLAUDE.md).
- Se si leggono dall'ambiente con il valore predefinito spento,
  **questi test restano come sono**: a ambiente pulito vedono gli stessi
  valori di oggi. Si aggiungono i test della lettura e la protezione
  contro un `.env` che accende (F.2).

**M1 e impronta.**
- **L'impronta delle istruzioni non cambia**: `impronta_istruzioni`
  dipende solo da `ISTRUZIONI` e `ISTRUZIONI_ROUTER` (`03472bc0`), non
  dagli interruttori.
- **La M1 cambia di senso.** Oggi confronta le richieste a interruttore
  spento e acceso, nelle due configurazioni (`main` e ramo), con la regola
  "spento, identico a prima". Con un'app sola la configurazione che conta
  è quella ufficiale: serve **una base nuova**, le 334 richieste nella
  configurazione ufficiale, misurata una volta con lo script della tappa
  7 e salvata in `..\dati-grezzi\prova\un-app-sola\`. Da lì in poi ogni
  modifica si confronta con quella base. La configurazione spenta resta
  misurabile finché il percorso spento resta nel codice.
- Togliere il percorso spento dal codice è un passo diverso e più tardi:
  non lo propongo qui.

### F.2 Come si accendono

| | File di configurazione (`config.py` con i valori ufficiali) | Variabili d'ambiente (valore predefinito spento) |
|---|---|---|
| Dove sta la configurazione ufficiale | nel codice di `main` | in un file d'ambiente **versionato** nel repository, senza segreti (per esempio `docker/ufficiale.env`, solo interruttori), letto da `compose`; i segreti in un altro file fuori dal repository, come oggi |
| Immagine Docker | da `main`, che diventa l'app ufficiale | da `main`; la stessa immagine fa app ufficiale e prova, cambia il file d'ambiente |
| Ramo di prova | non serve più | non serve più |
| Test | decine da cambiare (F.1) | quelli di oggi restano; nuovi: lettura stretta ("0" o "1", altro valore ferma l'avvio), predefiniti spenti con l'ambiente pulito, valori del file ufficiale |
| Locale e test | l'app locale e la suite girano con i valori ufficiali: motore, Postgres, salvataggio, se non si spengono a mano | l'app locale resta spenta salvo un `.env` che accende; serve la protezione nei test (`tests/conftest.py`, da approvare: `docs/piano-docker.md`, sezione 3, strada B) |
| Demo su Streamlit | se segue `main`, si accende da sola al primo commit (F.3) | resta spenta finché nessuno mette quelle variabili nei suoi secrets |
| Rischio | demo accesa per errore | un interruttore acceso da una variabile dimenticata; mitigato dalla lettura stretta e da una riga all'avvio con i valori letti (già nel registro del passo 20, `versioni`) |
| Costo | un giro, quasi tutto di test | circa un giro (`docs/piano-docker.md`, sezione 3: config, conftest, 3-4 test, M1) |

**Raccomando le variabili d'ambiente, con il file degli interruttori
ufficiali versionato.** Motivi: i test di oggi restano veri senza
toccarli; la demo su Streamlit non può accendersi da sola; la stessa
immagine serve app ufficiale e prove (era il "vantaggio vero" della
strada B nel piano Docker, che diceva di riaprirla "quando anche la demo
va sul server": è questo momento); e il file versionato tiene la
configurazione ufficiale leggibile e confrontabile come oggi è il commit
del ramo. L'immagine oggi si costruisce dal ramo (decisione 3 del piano
Docker): con questa strada si costruisce da `main`, e il commit
nell'etichetta dice ancora che cosa gira.

### F.3 La demo su Streamlit

Oggi la demo legge `chunk` con il codice di `main` a interruttori spenti.
**Non ho potuto stabilire da quale ramo la pubblica Streamlit** (si vede
nel pannello dell'app): se è `main`, ogni commit su `main` cambia la demo.

| Strada | Pro | Contro |
|---|---|---|
| Resta sul codice vecchio | chi ha il collegamento continua a usarla | due app da tenere vive, risposte diverse tra le due, la tabella `chunk` da mantenere |
| Si spegne | niente da mantenere | il collegamento dato al consulente pilota smette di funzionare senza spiegazione |
| Pagina che rimanda all'app nuova | il collegamento resta valido e dice dove andare | una pagina da scrivere (poche righe, su un ramo a sé) |

**Raccomando, in tre tempi**: (1) **subito, prima di toccare `main`**:
la demo si sposta su un ramo congelato (per esempio `demo-streamlit`,
fermo al commit di oggi), così nessun lavoro su `main` la cambia; (2)
quando l'app ufficiale sul server ha passato le sue misure: la demo
diventa una **pagina di rimando** (testo breve e collegamento), sullo
stesso ramo; (3) dopo qualche settimana, se nessuno la usa, si spegne. La
tabella `chunk` resta finché la demo risponde; si toglie solo con il tuo
via.

(11/12/2026) **Superata in parte da F.8**: quando il server è in uso le
due app su Streamlit si abbandonano, al massimo restano per controlli; la
pagina della demo che rimanda al server resta tra le condizioni dello
spegnimento.

### F.4 Ordine e giri

Ordine: **la parte A prima, sull'app di prova di oggi**; poi il server
(giro 3 del piano Docker); poi F. Motivi: A scrive `chunk_motore`, che
l'app ufficiale leggerà uguale, e le misure del server (C1c-C4 del piano
Docker) e la base nuova della M1 si fanno una volta sola sull'archivio
già cresciuto; F dipende dal server, che non c'è ancora; e la parte A non
aspetta niente. Il ramo congelato della demo (F.3, punto 1) si può fare
subito, perché non cambia nulla.

| Giro | Che cosa | Modalità | Rete | Modello | Postgres in scrittura |
|---|---|---|---|---|---|
| F0 | ramo congelato della demo; verifica nel pannello di Streamlit del ramo pubblicato | Manual (lo fa chi mantiene il progetto) | sì (pannello) | no | no |
| F1 | lettura degli interruttori dall'ambiente, protezione nei test, file ufficiale versionato, test nuovi e mutazioni; suite con i valori ufficiali su una copia per contare i test (F.1); base nuova della M1 | Auto | no | no | no |
| F2 | immagine da `main` sul server con il file ufficiale; misure del server (C1c, C2, C6, poi C3 e C4, circa 1,05 $); riapplicazione della protezione e dell'utente di sola lettura su `chunk_motore` (riga 100) | Manual | sì | sì | solo i permessi |
| F3 | demo come pagina di rimando; il ramo di prova si archivia (non si cancella) | Manual | sì | no | no |
| F4 | margine | | | | |

**Tetto: 4 giri** più F0. Costo del modello: circa 1,05 $ (le misure C3
e C4 del server), già contate se le misure di A e del server si fanno
insieme.

### F.5 Che cosa può andare storto

- **La demo cambia senza volerlo** se Streamlit la pubblica da `main` e
  F0 non è fatto prima di F1.
- **Un `.env` locale accende gli interruttori** e cambia i test: lo
  ferma la protezione in `tests/conftest.py`; senza, la suite cambia
  esito sul PC e non su un altro.
- **Un interruttore di sola prova acceso nell'app ufficiale**
  (`PROVA_ORDINI`, `DIAGNOSI_ONLINE`): sta nel file ufficiale, che è
  versionato e si rilegge prima di ogni costruzione; un test controlla
  che nel file ufficiale siano spenti.
- **Salvataggio acceso con più persone prima del parere sulla privacy**:
  l'app ufficiale si dà solo al consulente pilota finché il parere non
  c'è (parte E, punto 3).
- **Memoria e processore del server con più persone**: mai misurati
  (indice, riga 85); le misure di F2 sono per una persona.
- **L'ultima unione del ramo**: prima di archiviarlo, il ramo deve avere
  solo il commit degli interruttori in più rispetto a `main`; un commit
  fatto solo sul ramo andrebbe perso (controllo con `git log main..prova-fermata-5`).
- **Tornare indietro**: con le variabili d'ambiente basta il file
  ufficiale con un valore cambiato e un riavvio; con i valori in
  `config.py` serve un commit e una costruzione.
- **La M1 perde il confronto con il percorso spento** come riferimento
  principale: finché il percorso spento resta nel codice, lo script la
  può ancora fare; dopo, la base è solo quella ufficiale.

### F.6 Una soluzione forse migliore, per la parte F

**Fare F1 subito, senza aspettare il server.** Con le variabili
d'ambiente e il valore predefinito spento, F1 non cambia niente né su
`main` né sulla demo. Se Streamlit passa i secrets come variabili
d'ambiente (da verificare, `docs/piano-docker.md`, sezione 3), l'app di
prova si potrebbe pubblicare da `main` con i suoi secrets, e le unioni a
mano finirebbero **già adesso**, non quando arriverà il server. Il
rischio è quello del 03/12/2026: un secret con quel nome messo per errore
nella demo la accenderebbe. Con la demo su un ramo congelato (F0) e la
lettura stretta, il rischio è basso, ma resta un errore di pannello
possibile. Decisione V17.

(10/12/2026) **Superato per la parte "pubblicare da `main`"**: Streamlit
non permette di cambiare il ramo di un'app esistente senza cancellarla, e
la demo usa già `main` con `app/app.py`. L'app di prova resta sul ramo
`prova-fermata-5`, copia di `main` con `RAG_PROFILO = "prova"` nei
secrets; le unioni non finiscono, ma diventano un'unione senza conflitti
seguita dal push (F.7, "Passi per chi mantiene il progetto", punto 2).

### F.7 Giro F1 (10/12/2026): profilo unico

**Anticipato** per decisione di chi mantiene il progetto del 10/12/2026
(V1), prima del server. Con la "soluzione migliore" della proposta: **una
sola variabile d'ambiente, `RAG_PROFILO`**, invece di una per
interruttore; nessuna variabile abilitante. Nessuna chiamata al modello,
nessuna rete, nessun Postgres, nessun Chroma aperto; il ramo
`prova-fermata-5` e `..\abetone-rag-immagine` non toccati.

**Decisioni del 10/12/2026 per il giro.**
- Valori previsti: `prova` e `ufficiale`. Variabile assente: tutto come
  `main` di oggi. Valore sconosciuto o scritto male (maiuscole, spazi,
  vuoto): tutto come `main`, più una riga nel registro "profilo non
  riconosciuto", senza il valore.
- Profilo `prova`: i valori del ramo di oggi, uno per uno. Profilo
  `ufficiale`: tutto acceso tranne `DIAGNOSI_ONLINE` e `PROVA_ORDINI`.
  `PROVA_ORDINI` entra nei profili, spento in tutti e due: per la misura
  degli ordini si aggiungerà un profilo apposta, con un commit.
- Con un profilo riconosciuto, all'avvio una riga nel registro con il
  nome e i valori (solo nomi e valori). Il nome va tra le "versioni" di
  ogni riga del registro delle domande (campo `jsonb`, nessuna modifica
  alla tabella).
- `tests/conftest.py`: approvata la riga che toglie `RAG_PROFILO`
  dall'ambiente prima di ogni import di `src`.

**Dove stanno i profili: una costante in `src/config.py`** (`PROFILI`,
con il tipo `Profilo`), non un file. Motivi: stanno accanto agli
interruttori che configurano e alle loro note; nessun file da leggere né
percorso da trovare all'avvio (l'immagine contiene già `src/`); i test li
importano direttamente; un profilo cambiato è un commit di codice, con la
sua revisione e la sua M1, come prima lo era il commit del ramo.

**Una scelta in più, necessaria: la variabile si legge prima di
`load_dotenv`.** `load_dotenv` non sovrascrive una variabile già
presente, ma una variabile tolta la rimette dal `.env`: togliere
`RAG_PROFILO` nel conftest non sarebbe bastato contro un `.env` che la
contiene. Letta prima, nessun `.env` sceglie il profilo, né nella suite
né nell'app locale: in locale il profilo si dà dalla shell
(`$env:RAG_PROFILO = "prova"; streamlit run app/app.py`). Verificato che
`src.config` si importa prima di ogni altro `load_dotenv` del codice
(`src/pgstore.py` lo chiama dopo aver importato `src.vectorstore`, che
importa `src.config`).

**File cambiati.**
- `src/config.py`: `VARIABILE_PROFILO` e la lettura in testa;
  `INTERRUTTORI_DEI_PROFILI` (nove nomi: gli otto diversi sul ramo più
  `PROVA_ORDINI`), `Profilo`, `PROFILI`, `scegli_profilo` (confronto
  esatto, nessuna correzione), `riga_del_profilo` e l'applicazione in
  fondo al file. Le righe sono WARNING perché l'app non configura i log
  (`docs/coda.md`, "Un'app sola, giro F1", voce 3). I valori scritti
  sopra, quelli di `main`, non cambiano; aggiornato il commento della
  fermata 5.
- `src/registro_domande.py`: `configurazione()` aggiunge `"profilo"`
  (None senza profilo).
- `tests/conftest.py`: la riga approvata.
- `tests/test_profili.py`, nuovo: 39 test.
- `docker/Dockerfile` (commento: si costruisce da `main`),
  `docker/compose.yaml` (`environment: RAG_PROFILO: ${RAG_PROFILO:-prova}`,
  che prevale sul file d'ambiente), `docker/prova.env.esempio` (il nome,
  da non scrivere lì). Nessun `docker build`.
- `app/app.py`, `ISTRUZIONI` e `ISTRUZIONI_ROUTER` non cambiano.
  Impronta delle istruzioni: `03472bc0`.

**Test e mutazioni.** `tests/test_profili.py`: senza profilo i valori di
`main` (in un sottoprocesso con l'ambiente costruito dal test); profilo
`prova` uguale al ramo, valore per valore (i valori del ramo scritti nel
test da `git show prova-fermata-5:src/config.py` e confrontati); dodici
valori sbagliati (vuoto, spazi, maiuscole, `demo`, `1`, `true`) non
accendono e lasciano una riga senza il valore, anche all'import; profilo
`ufficiale` con i due interruttori di sola prova spenti e gli altri accesi;
ogni profilo con tutti e nove i nomi e i tipi di `main`; un `.env`
simulato non sceglie il profilo; la suite gira senza profilo; il profilo
nelle versioni; la riga all'avvio con nome e valori. Mutazioni:
`..\dati-grezzi\prova\un-app-sola\mutazioni_f1.py`, **16 su 16 rosse**,
file rimessi byte per byte (uscita accanto, `mutazioni_f1_uscita.txt`).
Nessun test esistente modificato o con esito cambiato.

**M1.** `..\dati-grezzi\prova\un-app-sola\m1\`: copia dello script del
passo 20 con l'opzione `--profilo` (la variabile nell'ambiente prima
dell'import; nessun interruttore cambiato nel processo). Senza profilo, le
sei esecuzioni (spento, acceso, salva; configurazioni `main` e ramo):
**334 su 334 identiche a `m1-giro-1`**, richieste intere identiche, stesso
SQLite. Con il profilo `prova`: **334 su 334 identiche ad `acceso_ramo`
di `m1-giro-1`**. M1 giro F1: passa (`m1_f1_uscita.txt`).

**Il ramo e `main`.** Al 10/12/2026, prima di questo giro, il codice del
ramo e quello di `main` differivano solo per gli otto valori di
`src/config.py` (`git diff main prova-fermata-5 --stat -- src app
requirements.txt .streamlit`; nessun commit di codice su `main` che il
ramo non abbia). Quindi `main` con il profilo `prova` è il ramo, più le
modifiche di questo giro.

**Come la demo non si accende da sola.** La demo legge i suoi secrets,
separati da quelli dell'app di prova; senza `RAG_PROFILO` resta com'è.
Per accenderla servirebbe scrivere nei suoi secrets il nome esatto di un
profilo; un valore approssimato non accende nulla e lascia una riga. Resta
affidato a chi mantiene il progetto: non mettere `RAG_PROFILO` nei secrets
della demo, e ricordare che ogni commit su `main` arriva alla demo (come
già oggi).

**Passi per chi mantiene il progetto, dopo il commit e il push.**
1. **Secrets dell'app di prova**: aggiungere la riga TOML
   `RAG_PROFILO = "prova"` (con le virgolette: in TOML è una stringa). Gli
   altri secrets restano.
2. **Ramo pubblicato** (sostituito il 10/12/2026, dopo il giro, con
   quanto verificato da chi mantiene il progetto): l'app di prova **resta
   pubblicata dal ramo `prova-fermata-5`**. Streamlit non permette di
   cambiare il ramo di un'app esistente senza cancellarla, e la demo usa
   già `main` con `app/app.py`. Il ramo da oggi è una copia di `main`
   (nessuna differenza) e l'app si accende con la riga del punto 1. Per
   aggiornarla dopo un push di `main` bastano l'unione di `main` nella
   cartella `..\abetone-rag-immagine` (ramo `prova-fermata-5`) e il push
   del ramo; sul ramo non si fanno commit propri. Stessa regola in
   `CLAUDE.md` ("Principi del progetto") e nella mappa.
3. **Verifica dell'app di prova**: nei log dell'app la riga
   `RAG_PROFILO=prova: ORDINE_C_LR=True, MOTORE_SU_POSTGRES=True, ...`
   con i nove valori, e nessuna riga "profilo non riconosciuto"; nella
   pagina la riga "Prototipo in prova", le caselle di selezione dei
   bandi, la riga di diagnosi e i tasti del passo 20; nella riga del
   registro di una domanda di prova, `versioni.profilo` = `"prova"` e
   `versioni.commit` = il commit di `main`. Una domanda già fatta
   sull'app del ramo recupera gli stessi frammenti (il motore è lo
   stesso); le parole della risposta del modello possono cambiare.
4. **Verifica della demo**: nei log nessuna riga che cominci con
   `RAG_PROFILO`; nella pagina nessuna riga "Prototipo in prova", nessuna
   casella di selezione; nei secrets nessun `RAG_PROFILO`.

### F.8 Direzione dopo il server (decisione dell'11/12/2026)

**Decisione di chi mantiene il progetto dell'11/12/2026**, presa con
l'approvazione del giro 3 del piano Docker (`docs/piano-docker.md`,
sezione 17). Cambia la strada di F.3 (la demo come pagina di rimando
per qualche settimana): le app su Streamlit non restano come servizio.

1. **Quando il server è in uso, le due app su Streamlit si
   abbandonano.** Al massimo restano per controlli, finché l'archivio ci
   sta (memoria di Streamlit: `docs/coda.md`, "Giro A4 del carico",
   voce 5).
2. **Il collegamento del server andrà a pochissime persone**, che
   guardano l'app e la valutano.
3. **Prima di dare il collegamento** servono:
   - indirizzo pubblico con dominio e certificato. **Il dominio non c'è
     ancora: va comprato a parte**;
   - una parola d'ordine comune per entrare;
   - il limite di spesa sulla chiave del modello (la chiave dedicata al
     server: decisione G3-4 del piano Docker);
   - l'avviso di prototipo e di salvataggio delle domande nella pagina;
   - il punto sulla privacy già scritto nel piano (parte E, punto 3;
     piano del passo 20, sezione 4, D15);
   - una prova da una rete esterna.

   (11/12/2026) **Decisioni E-9 ed E-10 del piano Docker**
   (`docs/piano-docker.md`, 18.16), che sciolgono il conflitto con la
   roadmap (passo 21 "prima di dare il link della demo a chiunque oltre
   al consulente pilota"): per pochissimi valutatori dietro la parola
   d'ordine basta il limite di spesa sulla chiave, e il passo 21 resta la
   condizione prima di ogni allargamento. Il punto sulla privacy già
   scritto basta per loro, se il messaggio con il collegamento dice che
   le domande vengono salvate, che passano da un servizio esterno e che
   non vanno scritti dati personali; il parere vero resta la condizione
   prima di allargare. In più, prima della settimana a server fermo, la
   spesa vera controllata e il tetto mensile della chiave alzato
   (`docs/piano-docker.md`, 18.18).
4. **Prima dello spegnimento di Streamlit** servono anche:
   - l'app unica con il profilo ufficiale (F2);
   - i collegamenti aggiornati: il README e la pagina della demo che
     rimanda al server;
   - le copie di sicurezza e il riavvio automatico, provati.

Le misure del giro 3 si fanno con il profilo `prova` (decisione dello
stesso giorno): confrontabili con l'app di prova e con tutte le aggiunte
della pagina. L'ordine dei giri dopo il giro 3 è in
`docs/piano-docker.md`, 17.7.

---

## Ordine proposto, giri, costi

**(10/12/2026) Ordine aggiornato, PROPOSTA da approvare** (decisione
V26). L'ordine di V1 resta, con F1 già fatto e i lavori sulla qualità
dopo il carico:
1. **A**: giro 1 fatto (scarico, A.8); il carico secondo A.9 (giri 2-4);
2. **tappa 6b**, strada C: ricerca per radice delle parole dentro gli
   avvisi, per trovare il bando quando la parola della domanda non sta nei
   titoli (`docs/piano-19e.md`, "Tappa 6b"). È il primo lavoro sulla
   qualità perché con più avvisi rende di più: dopo il carico i bandi con
   l'avviso passano da 17 file a 28;
3. **date e importi scritti dal codice** (indice, riga 23; con le righe
   59 e 97);
4. **i bandi scartati fuori dai citati** (indice, righe 78 e 96);
5. poi, come in V1: **C1**, la **prima fonte nuova** (MIT, V9), **B**;
   **F** quando ci sarà il server (F0 non si fa: V17).

Lettura della consegna: "dopo il carico, il primo lavoro sulla qualità è
la tappa 6b" mette i punti 2-4 prima di C1, della fonte nuova e di B; se
invece vanno dopo, l'ordine è A, C1, fonte nuova, B, poi 2-4.

Testo di prima, come era scritto:

**Ordine: A, poi C1, poi la prima fonte nuova, poi B; F quando ci sarà il server (il ramo congelato della demo, F0, subito).**
- **A prima**: è la decisione 4 e la cosa che chi prova la demo vede
  subito (più bandi con il documento e la pagina citata); il codice di A1
  serve anche a B.
- **C1 subito dopo A**: il registro è acceso e le domande vere arrivano
  già; la riverifica e il rigioco servono appena c'è la prima correzione.
  La lettura settimanale parte da subito, senza giro.
- **Prima fonte nuova** (MIT o la scansione regolare del Portale, da
  scegliere: decisione V9) prima di B: "più fonti" è un requisito della
  demo, B no.
- **B per ultima**, piccola: serve a provare la qualità su bandi noti e
  il controllo a mano; lo storico esterno, se arriva, la allarga.
- **F** dopo A e dopo il server (F.4): l'app ufficiale legge lo stesso
  `chunk_motore` che A riempie, e le misure del server si fanno una volta
  sull'archivio già cresciuto. F0 (demo su un ramo congelato) si fa
  subito, perché non cambia nulla.
- **D** non è un giro: è pronta quando arriva il materiale. **E** è
  l'elenco da chiudere prima di allargare la demo.

| Parte | Giri (tetto) | Rete | Modello, costo stimato (tetto) | Postgres in scrittura |
|---|---|---|---|---|
| A | 4 (5) | A2 | contesti circa 0,65 $ (1,50 $) + misure circa 1,05 $ | A4 |
| C | 2 (3) | no | rigioco circa 2 $ (tetto da fissare) | no |
| B | 2 (3) | B1 | contesti circa 0,50 $ (1 $) + domande circa 3 $ (5 $) | no |
| Fonte nuova | con il suo piano | sì | estrazione circa 0,061 $ a bando | no |
| F | 3 più F0 (4 più F0) | F0, F2, F3 | misure del server circa 1,05 $ | F2, solo permessi |

**Totale stimato: circa 8-9 $**, con i tetti circa 12 $, più la fonte
nuova. Tutti i giri con rete, modello o Postgres in scrittura sono
**Manual** e partono con il via.

## Rischi

- **Archivio più grande, recupero peggiore sui bandi di prima**: i
  frammenti nuovi tolgono posti nei primi 10. Lo controlla la misura
  sulla taratura (A.6) prima di andare online.
- **`chunk_motore` rifatta senza protezione** per qualche minuto: si
  rifà con l'app di prova ferma e si riapplica la protezione nello
  stesso giro.
- **Il taglio a livelli** (passo 24) rifarà frammenti e contesti di tutti
  gli avvisi: il lavoro di A3 sui contesti si ripaga una volta sola. È
  accettato dalla decisione 4.
- **Un PDF sbagliato caricato come avviso**: l'app lo citerebbe con
  sicurezza. Per questo il controllo della prima pagina a mano (A.2,
  punto 3) è un passo, non un'opzione.
- **Lo scarico arriva dopo le scadenze di dicembre**: sei file servono
  poco o niente (A.1).
- **Corpo di prova con la data nel passato**: un bando pubblicato dopo
  quella data può sembrare aperto in un elenco; con il bando selezionato
  non pesa (B.3).
- **Materiale esterno**: il rischio maggiore è legale e di riservatezza,
  non tecnico (D.5, D.6).

## Che cosa non ho potuto stabilire

- Il numero vero di frammenti e il costo vero dei contesti: dipendono
  dai PDF, non ancora scaricati.
- La memoria con l'archivio nuovo: stimata, non misurata; e il limite
  (3072 MB nella prova di memoria contro i 2,7 GB della consegna).
- Se il prezzo di Haiku 5.5 è ancora quello del 21/11.
- Se `arti.toscana.it` consente lo scarico (robots.txt mai letto).
- Se i collegamenti delle pagine salvate il 23-24/11 sono ancora validi.
- Quante domande vere arriveranno e quando: dipende da chi prova la demo.
- Che cosa l'ente esterno potrà dare e a quali condizioni.

## Decisioni che servono da chi mantiene il progetto

Prese il 10/12/2026: sezione "Decisioni sul piano del 10/12/2026", in
testa al documento. La tabella resta com'era scritta nella proposta.

| # | Decisione | Raccomandazione |
|---|---|---|
| V1 | Ordine | A, C1, prima fonte nuova, B |
| V2 | Scarico e carico | scaricare i 20 file; caricare solo quelli non scaduti alla data del carico |
| V3 | `arti.toscana.it` | leggere il robots.txt nel giro A2; i due file solo se consentito |
| V4 | Limite di memoria di riferimento | 3072 MB letti dal contenitore; confermare da dove viene il 2,7 GB |
| V5 | Rimisura dopo il carico | recupero sulla taratura del 19d (senza modello); misure 3 e 4 e identità degli ordini sulle 21 domande della fermata 5, non sul controllo |
| V6 | `chunk_motore` | rifatta intera in una transazione, con l'app ferma, poi protezione e permessi; copia prima |
| V7 | Corpo di prova | 15 bandi dai siti già letti, Regione oltre il tetto di 4 (7), con i contesti |
| V8 | "Come se aperti" | data di riferimento nel passato, una per domanda; nessun interruttore |
| V9 | Prima fonte nuova | da scegliere tra la scansione regolare del Portale e il MIT; raccomando il MIT se conta "bandi per i comuni", la scansione se conta la copertura |
| V10 | Strumento di controllo | pagina HTML statica con i collegamenti alla pagina del PDF, CSV dei giudizi |
| V11 | Registro come insieme | un terzo delle righe di controllo, scelto dall'impronta di `id_risposta` |
| V12 | Messaggio a chi prova la demo | il testo di C.3 |
| V13 | Cartella del materiale esterno | `..\dati-esterni\<consegna>\` con `LEGGIMI.txt` |
| V14 | Tetti | A 5 giri, B 3, C 3, F 4 più F0; costi ai tetti della tabella |
| V15 | Un'app sola: come si accendono gli interruttori | variabili d'ambiente con valore predefinito spento e lettura stretta, più un file degli interruttori ufficiali versionato; immagine da `main` |
| V16 | Interruttori di sola prova nell'app ufficiale | `PROVA_ORDINI` e `DIAGNOSI_ONLINE` spenti; se serve il tempo del recupero nel registro, separarlo dalla riga di diagnosi (voce in coda) |
| V17 | Demo su Streamlit | subito su un ramo congelato (F0); pagina di rimando quando l'app sul server ha passato le misure; spenta dopo qualche settimana. Valutare F1 subito (F.6) |

## Una soluzione forse migliore

1. **Due archivi invece di rifare `chunk_motore`.** Gli avvisi nuovi in
   una tabella a parte (per esempio `chunk_motore_2`) letta insieme alla
   prima dal motore: niente riscrittura della tabella già controllata,
   e un ritorno indietro immediato. Costa codice nel motore (leggere due
   tabelle), che oggi non serve; da valutare solo se la riscrittura
   intera (A.5) desse problemi.
2. **Il corpo di prova come archivio dell'app di prova "nel passato"**.
   Se un giorno lo storico esterno arriva grande, conviene un'app di
   prova locale che apre il corpo con la data fissata, invece di script:
   chi controlla fa le domande come nell'app e usa i tasti del passo 20
   per i giudizi. Non ora: con 15 bandi bastano lo script e la pagina
   HTML.
3. **Leggere la prima pagina dei PDF prima di scaricarli tutti**: lo
   scarico di un PDF è già la lettura; ma per i file grandi, un primo
   giro con le sole intestazioni (dimensione, tipo) evita di scaricare
   file enormi o immagini. `MASSIMO_FILE` (20 MB) lo fa già in parte.
