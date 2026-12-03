# Il valore nella sua prova: due controlli meccanici sui bandi (03/12/2026)

**È una misura: nessun dato è stato corretto.** Nessun CSV di
`data/processed/`, nessun database, nessun prompt e nessun file di `src/`
è stato modificato. Nessun modello di linguaggio, nessuna rete, nessun
Postgres, nessun Chroma. Codice: `scripts/diagnostica/controlla_valore_prova.py`
con i suoi test (`tests/test_controlla_valore_prova.py`).

Riferimenti: `docs/controllo-istruzioni-codice.md` (3f, P4-80, P4-84) e
`docs/controllo-dati-contro-avvisi.md` (parte 2d, errori E1-E5; parte 3b).

## Limiti, in testa

- **La prova salvata manca quasi sempre.** Il compito partiva dall'idea
  che ogni valore estratto avesse la sua prova salvata: non è così (fatto
  trovato, sotto). Per questo ci sono due misure, mai sommate.
- **C1p è più debole di C1.** "Il valore compare nella pagina" non dice
  che il valore è quello del campo: una data o un importo possono stare
  nella pagina per un'altra ragione.
- **La frase della pagina non è la prova data dal modello.** La misura 2
  guarda tutte le frasi della pagina che contengono il valore, non quella
  che il modello ha indicato.
- **La pagina può essere cambiata dopo l'estrazione.** La pagina salvata
  è di un altro giorno rispetto all'estrazione (tabella delle pagine,
  sotto); un valore corretto a mano da un altro atto può non essere nella
  pagina.

## Fatto trovato: quante prove sono salvate

`bandi.csv` e il database non hanno colonne di prova per date, importi e
percentuali. La prova data dal modello sta solo nella risposta grezza,
in `..\dati-grezzi\estrazioni\` (dal 13/11/2026, `src/estrazione/grezzi.py`;
un file del 12/11 in formato precedente, letto dal JSON, non dal `.pkl`).
I numeri sono nella parte "Risultati", calcolati dallo script.

## Definizioni, fissate prima di misurare

**Campi.** Date: `apertura`, `scadenza`, `pubblicato_il` di `bandi.csv`, e
`apertura`, `scadenza` di ogni riga di `scadenze_bando.csv`. Importi:
`costo_min`, `costo_max`, `contributo_min`, `contributo_max`, `dotazione`.
Percentuale: `contributo_perc`. Fuori: le condizioni dei beneficiari (dove
sta E1), le sospensioni (altro estrattore), i campi di testo.

**Valore.** Il valore com'è nel CSV, letto come `Dato` del verificatore:
tipo "data" per le date, "importo" per gli importi, "percentuale" per la
percentuale.

**Compare (C1, C1p).** `presente(dato, valori(testo))`, cioè lo stesso
confronto del verificatore (`src/verification/controllo.py`) sui valori
del testo letti da `valori` (`src/normalizzazione.py`). Una data compare
solo con l'anno: "10 Novembre" non vale 2026-11-10.

**Importo (C2, C2p).** Un numero scritto come importo: accanto al simbolo
€ o alla parola "euro" (prima: "€ 30.000", "euro 30.000,00"; dopo:
"30.000 €", "30.000 euro", "1,2 milioni di euro"), più il primo estremo
di un intervallo "da X a Y" o "tra X e Y" il cui secondo estremo è un
importo. Il valore del numero si legge con `numero` di
`src/normalizzazione.py`. Si contano i valori diversi: lo stesso importo
scritto due volte è uno. **Gli anni non sono importi**: con questa
definizione un anno non è mai accanto a € o euro, quindi non entra.
Cambiamento dichiarato rispetto alla proposta del 03/12 ("i numeri di
`valori` meno gli anni"): `valori` mette tra i numeri anche giorni, mesi e
quantità ("entro 30 giorni", "12 mesi"), che non sono importi; il
cambiamento è fatto prima di misurare. Limite: un importo in una cella di
tabella senza € né "euro" non si conta.

**Percentuali (C2, C2p).** Le `percentuali` di `valori`, valori diversi.

**Più valori (C2, C2p).** Il testo ha più di un importo diverso (per i
campi di importo) o più di una percentuale diversa (per
`contributo_perc`). Le date non hanno C2.

**Frase.** Il testo pulito della pagina si divide in righe (a capo); ogni
riga si divide con `frasi_intere` di `src/estrazione/proroga.py`: dopo
".", ";", "!" o "?" seguiti da uno spazio, ma non dopo il punto di
un'abbreviazione ("n.", "art.", "lett." e le altre di `ABBREVIAZIONI`) o di
una lettera sola. Ogni pezzo non vuoto è una frase. Una riga di tabella
(`</tr>`) e una voce d'elenco (`</li>`) sono già una riga a sé, perché
`a_testo` mette un a capo alla loro chiusura: quindi una riga di tabella
è una frase (o più, se contiene un punto e virgola o un punto di fine
frase), e così una voce d'elenco. Una sola definizione, non ritoccata dopo
i numeri.

**Testo pulito della pagina.** Quello che legge l'estrattore:
`ritaglia(a_testo(html))` di `src/estrazione/pagina.py`. Per un testo
già salvato come testo (quello mandato al modello) si usa così com'è.

**Prova salvata valida.** Per ogni bando, l'ultima risposta grezza il cui
indirizzo è quello del bando in `bandi.csv`. Il campo ha una prova
salvata se la prova non è vuota né "campo assente" e se il valore estratto,
convertito con `normalizza_valore` di `src/estrazione/bandi.py`, è uguale
al valore del CSV. Se il CSV è stato corretto dopo l'estrazione, la prova
è di un altro valore: il campo conta come **senza prova** e va nella
misura 2. Per le righe di `scadenze_bando` la prova è la colonna `frase`.

**Quale pagina salvata.** Le pagine candidate di un bando sono:
1. il testo mandato al modello, nella risposta grezza (data: `estratto_il`)
   o in `..\dati-grezzi\estrazioni\<data>_<id>.testo.txt` (data del nome);
2. `data/processed/pagina_<id>.txt`, salvato da `estrai_bando --salva-testo`
   (data: quella del file);
3. `..\dati-grezzi\avvisi\<data>\pagine\<id>.html` (le pagine
   `--seguita` no: sono altre pagine);
4. `..\dati-grezzi\scansioni\<data>\pagine\<nome dall'indirizzo>.html`
   (`nome_file` di `src/estrazione/elenco.py`).

Si usa la candidata con la data più vicina a `verificato_il` del bando
(la data dell'estrazione, quella che la fonte del bando chiama "dati
estratti il"); a parità di distanza, nell'ordine dell'elenco sopra. La
data della pagina usata e la sua distanza dall'estrazione sono nella
tabella delle pagine.

**Sezione FAQ di Cultura e Sport.** Per `cultura-missione-comune-2026` e
`sport-missione-comune-2026`, regola del 03/12
(`docs/controllo-dati-contro-avvisi.md`, "Regola sulle pagine di Cultura e
Sport"): il codice taglia il testo di `a_testo` alla prima riga che
contiene "faq" o "frequent" (maiuscole o minuscole), cioè dalla riga del
titolo della sezione, e tiene solo le righe prima; controlla che la parte
tenuta non contenga né "faq" né "frequent"; poi `ritaglia`. La parte
tagliata non si legge e non si stampa; lo script stampa solo quante righe
tiene. Nessuna riga di quella sezione è in questo documento. I file
`faq_*.txt` non sono aperti.

## I controlli

Misura 1, sulla prova salvata:
- **C1.** Il valore compare nella sua prova.
- **C2.** Per importi e percentuale: la prova contiene più di un importo
  (o più di una percentuale): "più valori nella fonte".

Misura 2, sulla pagina salvata, per i valori **senza prova salvata**:
- **C1p.** Il valore compare nel testo pulito della pagina.
- **C2p.** Per importi e percentuale, quando il valore compare: almeno una
  delle frasi della pagina che contengono il valore contiene più di un
  importo (o più di una percentuale). Solo come informazione: in quanti
  casi succede in tutte le frasi che contengono il valore.

Un valore senza prova e senza pagina non è controllato da nessuno dei due.

## Regola di chiusura, fissata prima di misurare

**Misura 1.** Nessuno dei bandi di E1-E5 ha una prova salvata: l'esito
sugli attesi è **"non stabilito"**, dichiarato prima. Si riporta ogni
segnalazione con la riga vera.

**Misura 2.**
- Attesi: C1p segnala E2 (`scadenza` della progettualità sui dati); C2p
  segnala E3 (`contributo_max` delle risorse genetiche), E4
  (`contributo_max` degli apistici), E5 (`contributo_min` degli apistici).
  E1 non è atteso: è una condizione dei beneficiari, fuori dai campi dei
  due controlli, quindi non può scattare.
- Falsi allarmi: sui valori giudicati U o S il 03/12, tra quelli su cui il
  controllo può esprimersi, al più il 10% segnalato. Si riportano
  numeratore e denominatore, e quanti dei 206 restano fuori e perché
  (campo non di data o importo, prova salvata, pagina mancante, valore non
  nella pagina).
- "Proposto" se prende i suoi attesi e sta sotto il 10%. "Non adottato
  così" altrimenti, con le righe vere. Un atteso non misurabile (pagina
  mancante) dà "non stabilito", non "mancato".
- Nessuna variante dopo aver visto i numeri. Una variante migliore si
  misura a parte e si dichiara come terza misura.

Le caselle del 03/12 per i campi di data e importo dei 12 bandi sono
ricopiate nello script (`CASELLE_0312`), dalla parte 1 di
`docs/controllo-dati-contro-avvisi.md`; lo script si ferma se un valore di
quei bandi non ha una casella. Sono 35 valori U o S (33 di `bandi.csv` e 2
righe di `scadenze_bando`), 4 D (E2-E5) e 9 P. Una riga di `scadenze_bando`
conta come un valore, come il 03/12, e risulta segnalata se lo è una
delle sue date.

## Terza misura, dichiarata dopo i numeri della misura 2

Fissata dopo aver visto gli esiti della misura 2 e le righe che li
spiegano, **sugli stessi 12 bandi**: serve a capire se una variante
semplice prenderebbe gli errori, non a decidere. Un esito buono qui va
confermato su bandi che non sono serviti a scriverla. Regole scritte
prima di lanciarla:
- **C1v.** Come C1p, ma una data vale anche se la pagina ha lo stesso
  giorno e mese senza l'anno (`giorni_mese` di `valori`, lo stesso
  confronto del verificatore per "15 ottobre").
- **C2v.** Per importi e percentuale: nella riga del testo pulito che
  contiene il valore, o nelle 3 righe prima e dopo, ci sono più importi
  diversi (o più percentuali diverse). Importo: come sopra, più i numeri
  scritti con i centesimi ("30.000,00") anche senza € né "euro".
  Si valuta se almeno una riga contiene il valore.
- Attesi e soglia: gli stessi della misura 2 (E2 con C1v; E3, E4, E5 con
  C2v; al più il 10% dei valori U o S).

## Risultati

Uscita di `python -m scripts.diagnostica.controlla_valore_prova` del
03/12/2026; tutte le righe in
`..\dati-grezzi\diagnosi\valore-nella-prova-2026-12-03.csv` (544 righe,
una per valore).

### Fatto trovato: le prove salvate

| | Valori |
|---|---|
| valori di `bandi.csv` nei campi dei controlli (116 bandi) | 515 |
| con una prova salvata valida | **22** |
| con una prova salvata, ma di un altro valore (CSV corretto dopo) | 1 |
| con la risposta grezza ma senza prova (tutti `apertura`, che il prompt non chiede con la prova) | 7 |
| senza risposta grezza | 485 |
| **senza prova salvata valida** | **493** |
| date di `scadenze_bando` (19 righe di 7 bandi), tutte con la `frase` | 29 |

- Risposte grezze lette: 19 file JSON; 10 sono di 8 bandi di `bandi.csv`
  (stesso indirizzo), 9 di 5 indirizzi che non sono in `bandi.csv`.
- Il conto del primo giro (21 con prova, circa 494 senza) contava la
  prova di `pubblicato_il` della rievocazione 2027, che è di un altro
  valore (estratto 2025-03-20, nel CSV 2026-11-03 dopo la correzione del
  19/11), e non contava il file del 12/11 di `premi-imboschimenti`, in
  formato precedente (2 prove). Quindi 21 − 1 + 2 = 22, e 515 − 22 = 493.
- Dei 12 bandi del 03/12 solo la rievocazione 2027 ha una risposta
  grezza; nessuno dei bandi di E1-E5 ce l'ha.

### Le pagine usate

57 bandi su 116 hanno una pagina salvata; 59 no (48 di Incentivi Italia,
che vengono dal catalogo e non da una pagina, e 11 altri). Tutte le
pagine sono dello stesso giorno dell'estrazione (10 bandi) o di 6-12
giorni dopo (47 bandi): nessuna è di prima.

| Bando del 03/12 | Pagina | Data | Dopo l'estrazione |
|---|---|---|---|
| Pmi fino a 50 mila | `..\dati-grezzi\avvisi\2026-11-19\pagine\bando-2026-pmi-sovvenzioni-per-abbattere-interessi-e-7057d9.html` | 19/11 | 8 giorni |
| Pmi EU-Blending | `…\pagine\bando-2026-pmi-sovvenzioni-per-abbattere-interessi-e-8cd3ac.html` | 19/11 | 8 |
| Punti Digitale Facile | `…\pagine\contributi-a-enti-locali-e-ets-per-punti-digitale-fac-8db4be.html` | 19/11 | 6 |
| Progettualità sui dati | `…\pagine\contributi-agli-enti-locali-per-lo-sviluppo-di-proget-01bfe9.html` | 19/11 | 8 |
| Risorse genetiche | `…\pagine\contributi-per-uso-e-gestione-sostenibile-delle-risor-9d883c.html` | 19/11 | 7 |
| Cultura Missione Comune | `…\pagine\cultura-missione-comune-2026.html` (senza FAQ) | 19/11 | 6 |
| Sport Missione Comune | `…\pagine\sport-missione-comune-2026.html` (senza FAQ) | 19/11 | 6 |
| Rievocazione 2027 | testo mandato al modello, `..\dati-grezzi\estrazioni\2026-11-19_fondo-rievocazione-storica-2027.json` | 19/11 | 0 |
| Fondo strade | `…\pagine\fondo-strade-piccoli-comuni-2026.html` | 19/11 | 6 |
| Parcheggi | `…\pagine\parcheggi-2026.html` | 19/11 | 8 |
| Educazione musicale | `…\pagine\sostegno-a-progetti-di-promozione-ed-educazione-music-e81761.html` | 19/11 | 8 |
| Apistici | `…\pagine\sostegno-agli-investimenti-strutturali-aziende-apisti-401650.html` | 19/11 | 8 |

Taglio delle FAQ: Cultura 118 righe tenute su 185, Sport 113 su 188.

### Misura 1, sulla prova salvata

**C1: 4 segnalati su 51** (22 di `bandi.csv` e 29 date di
`scadenze_bando`). Per campo: `apertura` 4 su 10, `scadenza` 0 su 27,
`pubblicato_il` 0 su 7, `contributo_max` 0 su 2, `contributo_perc` 0 su
2, `dotazione` 0 su 3. Tutte e quattro le righe vere:

| Bando | Campo | Valore | Prova |
|---|---|---|---|
| dopo-la-laurea-finanziamenti-per-progetti-di-informaz-851fa7 | `scadenze_bando` riga 1, apertura | 2025-08-21 | "Prima scadenza: presentazione dal 21 agosto, (giorno successivo alla data di pubblicazione del bando sul Burt) fino alle ore 23.59 del 31 ottobre 2025" |
| incentivi-ai-datori-di-lavoro-privati-per-l-occupazio-801298 | `scadenze_bando` riga 1, apertura | 2023-11-09 | "fino alle ore 12.00 del 10 gennaio 2024 per le assunzioni/trasformazioni realizzate nell'anno 2023 a partire dal primo settembre 2023" |
| partenariato-europeo-sulla-trasformazione-dei-sistemi-044366 | `scadenze_bando` riga 1, apertura | 2026-11-16 | "Termine per la presentazione delle Pre-Proposal: 21 gennaio 2027 (14:00 CET)" |
| partenariato-europeo-sulle-malattie-rare-erdera-jtc-2027 | `scadenze_bando` riga 1, apertura | 2026-12-01 | "Termine per la presentazione delle pre-proposals : 1 febbraio 2027" |

La prima è una data senza anno nella frase ("21 agosto"); nelle altre tre
la frase della riga parla solo della scadenza, e l'apertura della riga
non ha una frase che la sostenga. Non ho giudicato se le tre aperture
siano sbagliate.

**C2: 0 segnalati su 7** (`contributo_max` 2, `contributo_perc` 2,
`dotazione` 3).

**Attesi: non stabilito**, come dichiarato prima: nessuno dei bandi di
E1-E5 ha una prova salvata. **Falsi allarmi** sui valori U o S con prova
salvata: C1 0 su 3 (scadenza della rievocazione, righe 1 e 2 di Sport);
C2 0 su 0.

### Misura 2, sulla pagina salvata (valori senza prova)

**Attesi.**

| Errore | Campo | Controllo | Esito | Perché |
|---|---|---|---|---|
| E2, progettualità sui dati | `scadenza` 2027-07-18 | C1p | **preso** | la pagina dà la regola, non la data: "Il bando resta aperto fino alle ore 12:00 del duecentosettantesimo giorno solare consecutivo alla data della sua pubblicazione sul Burt." |
| E3, risorse genetiche | `contributo_max` 112500 | C2p | **mancato** | la frase col valore ha un importo solo: "i. l'importo massimo (massimale) del contributo pubblico complessivo, concedibile per singola domanda di sostegno per la realizzazione di progetti sulle Risorse genetiche autoctone animali è pari a Euro 112.500,00;"; i massimali da 100.000 delle specie erbacee e legnose stanno in altre frasi della stessa sezione |
| E4, apistici | `contributo_max` 30000 | C2p | **mancato** | le due frasi col valore sono celle di tabella, ciascuna su una riga: "30.000,00"; senza € né "euro" non sono importi per la definizione, e la riga ne ha uno solo. Le intestazioni ("Contributo minimo", "Contributo massimo") sono su righe a parte |
| E5, apistici | `contributo_min` 1200 | C2p | **mancato** | come E4: la frase col valore è la cella "1.200,00" |

E1 non è scattato e non poteva: è una condizione dei beneficiari, fuori
dai campi dei due controlli.

**Falsi allarmi sui valori U o S del 03/12.** Dei 206, 171 sono in campi
che non sono date né importi, 3 hanno una prova salvata (misura 1):
restano 32 valori per C1p. Per C2p, degli 11 importi e percentuali U o S
uno non è nella pagina (la dotazione di Punti Digitale, sotto): restano
10. Nessun valore U o S è fuori per pagina mancante.

- **C1p: 4 su 32 (12,5%)**, sopra il 10%.

| Bando | Campo | Valore | Frase della pagina |
|---|---|---|---|
| Punti Digitale Facile | `apertura` | 2026-11-12 | "Le domande di finanziamento possono essere presentate a partire dal 12 novembre (giorno successivo alla data di pubblicazione del bando sul Burt e devono pervenire entro le ore 12.00 del 26 novembre 2026 …" |
| Punti Digitale Facile | `dotazione` | 1242000 | "Per l'attuazione del bando è disponibile la cifra complessiva di un milione 242 mila euro (risorse per l'attività Pad 3.k.4 del Pr Fse+ 2021-2027)." |
| Progettualità sui dati | `apertura` | 2026-10-22 | "Le domande potranno essere presentate a partire dalle ore 9.00 del 22 ottobre (giorno successivo alla data di pubblicazione del bando sul Burt)." |
| Risorse genetiche | `apertura` | 2026-11-02 | "La domanda di sostegno può essere presentata a partire dal 2 novembre ed entro le ore 13.00 del 30 novembre 2026 …" |

  Tre sono date scritte senza anno, una è un importo scritto in parole e
  cifre insieme, che `valori` non legge.
- **C2p: 0 su 10 (0%).**

**Esiti della misura 2.**
- **C1p: non adottato così.** Prende E2, ma i falsi allarmi sono il 12,5%
  (4 su 32), sopra il 10%.
- **C2p: non adottato così.** Nessun falso allarme, ma manca E3, E4 ed E5.

### Su tutto l'archivio

| Controllo | Segnalati | Per campo (segnalati su valutati) |
|---|---|---|
| C1 (misura 1) | 4 su 51 | `apertura` 4/10; `scadenza` 0/27; `pubblicato_il` 0/7; `contributo_max` 0/2; `contributo_perc` 0/2; `dotazione` 0/3 |
| C2 (misura 1) | 0 su 7 | `contributo_max` 0/2; `contributo_perc` 0/2; `dotazione` 0/3 |
| C1p (misura 2) | 23 su 239 | `apertura` 12/50; `scadenza` 2/44; `pubblicato_il` 0/46; `dotazione` 6/39; `contributo_perc` 1/14; `contributo_max` 1/24; `costo_max` 1/8; `contributo_min` 0/9; `costo_min` 0/5 |
| C2p (misura 2) | 22 su 90 | `dotazione` 5/33; `contributo_perc` 1/13; `contributo_max` 6/23; `costo_max` 3/7; `contributo_min` 4/9; `costo_min` 3/5 |

Per C2p, in 16 dei 22 casi tutte le frasi col valore hanno più valori;
negli altri 6 solo alcune.

**Le prime 10 righe vere di C1p** (nell'ordine di `bandi.csv`; la riga
dice solo che il valore non è nella pagina):

| Bando | Campo | Valore | Pagina |
|---|---|---|---|
| alta-formazione-e-ricerca-azione-bando-2026-finanziam-cbac8f | apertura | 2026-09-10 | scansioni 23/11 |
| alta-formazione-e-ricerca-azione-bando-2026-finanziam-cbac8f | dotazione | 1850000 | scansioni 23/11 |
| buoni-scuola-2026 | scadenza | 2026-09-25 | scansioni 23/11 |
| conciliazione-vita-lavoro-contributi-per-piani-di-wel-c8bc42 | apertura | 2026-11-05 | scansioni 23/11 |
| conciliazione-vita-lavoro-contributi-per-piani-di-wel-c8bc42 | dotazione | 4750000 | scansioni 23/11 |
| contributi-a-enti-locali-e-ets-per-punti-digitale-fac-8db4be | apertura | 2026-11-12 | avvisi 19/11 |
| contributi-a-enti-locali-e-ets-per-punti-digitale-fac-8db4be | dotazione | 1242000 | avvisi 19/11 |
| contributi-agli-enti-locali-per-lo-sviluppo-di-proget-01bfe9 | apertura | 2026-10-22 | avvisi 19/11 |
| contributi-agli-enti-locali-per-lo-sviluppo-di-proget-01bfe9 | scadenza | 2027-07-18 | avvisi 19/11 |
| contributi-ai-datori-di-lavoro-per-l-occupazione-di-t-8ebe74 | dotazione | 1000000 | scansioni 23/11 |

**Le prime 10 righe vere di C2p** (frase col valore e con più valori):

| Bando | Campo | Valore | Frase |
|---|---|---|---|
| aiuti-per-acquisto-di-riproduttori | contributo_perc | 50 | "Il contributo è pari fino a un massimo del 50% per i riproduttori maschi e fino ad un massimo del 40% i riproduttori femmine;" |
| assegno-formazione-gol | dotazione | 84552097.68 | "Per l'attuazione delle misure previste dal presente avviso è stata prevista una dotazione complessiva pari a € 84.552.097,68, di cui euro 81.652.813,39 a valere sulle risorse messe a disposizione nell'ambito del PNRR, …" |
| buoni-scuola-2026 | contributo_min | 200 | "Il valore del Buono scuola varia da 200 a 500 euro in base all'ISEE o a specifiche condizioni di tutela." |
| buoni-scuola-2026 | contributo_max | 500 | stessa frase |
| conciliazione-vita-lavoro-contributi-per-piani-di-wel-c8bc42 | contributo_max | 100000 | "Per i beneficiari con più di 20 ULA il contributo potrà essere innalzato di 800 euro per ciascuna Unità aggiuntiva, fino ad un contributo massimo di 100.000 euro." |
| contributi-a-copertura-di-spese-di-emissione-obbligaz-d5ca7a | costo_min | 250000 | "… dovrà essere non inferiore a 250 mila euro e non superiore a 5 milioni di euro." |
| contributi-a-copertura-di-spese-di-emissione-obbligaz-d5ca7a | costo_max | 5000000 | stessa frase |
| contributi-per-l-internazionalizzazione-delle-imprese-20991c | dotazione | 15099012.74 | "… è inizialmente assicurata per un importo pari a euro 7.490.079,22 e che, a seguito di variazione di bilancio, la dotazione finanziaria sarà integrata fino al raggiungimento dell'importo complessivo pari a euro 15.099.012,74 …" |
| cultura-riuso-2026 | dotazione | 1000000 | "Le risorse previste per l'attuazione della selezione degli interventi ammontano complessivamente a € 1.000.000,00 di cui € 650.000,00 per spese di investimento, € 350.000 euro per spese correnti." |
| finanziamento-di-percorsi-formativi-per-operatrice-e-98bb7d | contributo_min | 25449.6 | "I progetti sono finanziabili per un importo di contributo pubblico non superiore a € 76.348,80 (3600h) e non inferiore a € 25.449,60 (1200h)." |

Lette queste dieci: in otto il valore in tabella corrisponde a quello
della frase (un intervallo da cui vengono minimo e massimo, una dotazione con
la sua ripartizione); "più valori nella fonte" è vero, ma non è un
errore. Due sono da guardare: i riproduttori (50% per i maschi, 40% per
le femmine: un valore solo in tabella) e la conciliazione (100.000 è il
massimo dopo l'aumento per ULA). Nessuna di queste righe contiene nomi
di persona.

### Su quanti valori nessun controllo può dire niente

- **254 valori su 544** (46,7%) non hanno né una prova salvata né una
  pagina: `apertura` 54, `scadenza` 53, `contributo_max` 49, `costo_max`
  46, `pubblicato_il` 16, `contributo_min` 14, `costo_min` 13,
  `dotazione` 5, `contributo_perc` 4. Sono tutti dei 59 bandi senza
  pagina (48 di Incentivi Italia, 11 altri).
- 9 importi e percentuali hanno la pagina ma il valore non c'è: C1p li
  segnala, C2p non può dire niente.
- Le date non hanno un C2 per definizione.

### Terza misura (dopo i numeri, sugli stessi bandi)

| | C1v | C2v |
|---|---|---|
| Attesi | E2 preso | E3, E4, E5 presi |
| Falsi allarmi sui valori U o S | 1 su 32 (3,1%): la dotazione di Punti Digitale, in parole | **3 su 10 (30%)**: `contributo_min` e `dotazione` delle risorse genetiche, `dotazione` delle strade |
| Archivio | 12 su 239 | 66 su 90 |

- **C1v** rientrerebbe nella regola, ma è stata scritta dopo aver visto
  le date senza anno di questi bandi: va confermata su bandi che non sono
  serviti a scriverla. Il 03/12 lo stesso rimedio era già proposto per
  le date delle strade (`docs/controllo-dati-contro-avvisi.md`, 3b).
- **C2v** prende i tre errori ma segnala quasi tutto (66 importi su 90
  nell'archivio): con 3 righe di vicinato e i centesimi, quasi ogni
  importo ha un altro importo vicino. **Non adottato così.**

## Che cosa non sono riuscito a stabilire

- **Gli attesi della misura 1**: non stabiliti, perché nessuno dei bandi
  di E1-E5 ha una prova salvata.
- **Se le 23 segnalazioni di C1p e le 22 di C2p sull'archivio siano
  errori.** Solo i 12 bandi del 03/12 hanno un giudizio contro l'avviso;
  per gli altri non ho confrontato niente. Le dieci righe di C2p lette
  sopra sono quasi tutte valori giusti con più valori nella frase.
- **Se la pagina sia cambiata tra l'estrazione e il salvataggio** (da 6
  a 12 giorni dopo, per 47 bandi): senza la pagina del giorno
  dell'estrazione non si può sapere.
- **Se la prova salvata sia ancora quella del valore** quando la prova
  c'è e il valore è uguale: ho controllato solo che il valore estratto
  sia uguale a quello del CSV, non che il CSV non sia stato riscritto da
  un'altra fonte con lo stesso valore.
- **La data di `pagina_*.txt`** viene dal file (14/09/2026), non da un
  registro; nessuno dei 4 è stato scelto (per l'unico bando collegato c'è
  una pagina più vicina all'estrazione).

## Una soluzione forse migliore, da valutare

1. **Salvare la prova di ogni campo**, con la data dell'estrazione: è
   ciò che rende C1 e C2 possibili su tutti i bandi, non su 8. Voce in
   `docs/coda.md`, sotto lo schema dei dati.
2. **Leggere le tabelle come tabelle.** E4 ed E5 sono celle di una
   tabella (azioni in colonna, minimo e massimo in riga) che `a_testo`
   mette una per riga, perdendo l'intestazione. Un controllo "la colonna
   del valore ha più celle diverse nella stessa riga di intestazione"
   prenderebbe E4 ed E5 senza i falsi allarmi di C2v. Va con la tabella
   `importi_bando` per azione (`docs/controllo-dati-contro-avvisi.md`,
   "Una soluzione forse migliore", punto 2).
3. **Per E3, la sezione invece della frase**: nella stessa sezione della
   pagina (dal titolo "massimali e minimali" al successivo), più frasi con
   la stessa parola del campo ("massimale") e importi diversi. Da
   scrivere e misurare su bandi nuovi, non su questi 12.
4. **C1v come prima variante da confermare**, sulle prossime estrazioni:
   è un confronto che il verificatore fa già ("15 ottobre").
