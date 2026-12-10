# Piano verso la demo (10/12/2026)

**Approvato il 10/12/2026**, con le decisioni della sezione "Decisioni
sul piano del 10/12/2026" (V1 con una modifica, V17 rimandata). Primo
giro della parte A fatto lo stesso giorno: sezione A.8.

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
2. **Ramo pubblicato**: nelle impostazioni dell'app di prova su
   Streamlit, se il ramo si può cambiare, da `prova-fermata-5` a `main`.
   Se non si può (non verificato: Streamlit potrebbe non permetterlo su
   un'app esistente): copiare prima tutti i secrets dell'app di prova,
   annotare indirizzo e versione di Python; cancellare l'app; pubblicarla
   di nuovo dallo stesso repository, ramo `main`, file `app/app.py`, con
   la stessa versione di Python e lo stesso indirizzo; incollare i secrets
   con la riga del punto 1. Il ramo `prova-fermata-5` non si cancella.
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

---

## Ordine proposto, giri, costi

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
