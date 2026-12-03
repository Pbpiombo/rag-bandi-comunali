# Controllo dei dati strutturati contro gli avvisi (03/12/2026)

Scopo: per i 12 bandi che hanno l'avviso caricato, confrontare ogni valore
dei CSV di `data/processed/` con quello che dice l'avviso sullo stesso
punto, contare gli errori, dire quali cambiano una risposta dell'app e
proporre le correzioni. Fatto di partenza (`docs/ricognizione-voci-bandi.md`,
parte 3a): nessun campo dei CSV viene dagli avvisi.

Fatto da Claude Code il 03/12/2026, in sola lettura: nessun codice del
progetto modificato, nessun modello di linguaggio, nessuna rete, nessun
Chroma, nessun Postgres, nessun CSV modificato. Le correzioni della parte
3 sono **proposte da approvare**.

## Metodo

**Valori.** Tutte le colonne con un valore delle righe dei 12 bandi in
`bandi.csv`, `beneficiari_bando.csv`, `interventi_bando.csv`,
`scadenze_bando.csv` e `sospensioni_bando.csv` (nessuna riga per questi
bandi). Esclusi i metadati, che non dicono niente del bando: `id`, `url`,
`fonte`, `codice_fonte`, `verificato_il`, `classificato_il`, `natura`,
`pubblicato_origine`, `contatti_letti_il`, `confidenza`, `origine`; `tema`,
che è una classificazione del progetto; `cumulabilita_frase`, contata con
`cumulabilita`; `testo_ricerca.csv`, che è ricavato da titolo, interventi
e catalogo. Una riga di `beneficiari_bando` (tipo, soggetto, condizioni) e
una di `interventi_bando` o `scadenze_bando` contano come un valore.
Totale: **228 valori** (140 di `bandi`, 51 righe di beneficiari, 35 di
interventi, 2 di scadenze).

**Avvisi.** I 17 PDF con `uso` "frammenti" di `documenti_bandi.csv`,
letti con pypdf e puliti con `pulisci_avviso` di `src/ingestion/avvisi.py`,
come nel caricamento (contatti e nomi mascherati). Per i contatti, che nel
testo pulito sono mascherati, il confronto è stato fatto dal codice sul
testo grezzo, stampando solo "trovato" o "non trovato".

**Come è stato letto ogni avviso.**
- Letti per intero: fondo strade (3 pagine), parcheggi (6), rievocazione
  (6), educazione musicale (8), Cultura Missione Comune (18), le due
  proroghe (1 + 1).
- Sport Missione Comune: confrontato riga per riga con Cultura (`diff`);
  lette tutte le righe diverse, le uguali valgono come lette in Cultura.
- Cercati per parole e numeri, poi letti i paragrafi trovati: i due Pmi
  (§1-3, §6.1, tabella delle percentuali), Punti Digitale (art. 2-6, 10,
  11), progettualità sui dati (art. 1-4, 7), risorse genetiche (§6.1-6.3,
  7.1, 9.3, 15), i quattro apistici (§1.2, 3.3, 4.2, 5.3). Le parole
  cercate sono i valori in tabella (importi, date, numeri d'atto, nomi dei
  soggetti) e i titoli delle voci (dotazione, contributo massimo e minimo,
  sportello, termini).
- **Non letti** dei cinque avvisi lunghi: requisiti di dettaglio, criteri
  di punteggio, obblighi, controlli, allegati. Un valore che l'avviso
  corregge in un paragrafo non letto sfugge a questo controllo.

**Atti più recenti.** Quando un bando ha più atti vale il più recente:
- Cultura e Sport: avviso e avviso di proroga del 30/09/2026. Vale la
  proroga per la scadenza (05/12/2026) e, per Sport, per il parere CONI
  (18/12/2026); per il resto vale l'avviso, che la proroga non tocca.
- Pmi fino a 50 mila: in archivio c'è il testo consolidato del decreto
  13512 del 19/06/2026, che è già il più recente.
- Punti Digitale: in archivio c'è l'allegato A del decreto 25205 del
  16/11/2026, il più recente; la tabella cita solo i due decreti prima.
- Risorse genetiche: testo coordinato del bando, senza numero d'atto.
- Apistici: quattro allegati dello stesso decreto (14025/2026), uno per
  azione: non sono atti successivi, valgono insieme.

**Caselle.** U uguale all'avviso; S uguale nella sostanza, scritto
diversamente (anche quando il valore è meno completo dell'avviso ma non lo
contraddice); P l'avviso non ne parla, il valore c'è solo sulla pagina; D
diverso dall'avviso; C nel campo sbagliato; N non verificabile.

**Regola sulle pagine di Cultura e Sport.** Le pagine salvate di Cultura
e Sport Missione Comune contengono in fondo la sezione delle domande
frequenti, che è la fonte delle 24 domande chiuse. Oggi la sezione non è
stata letta: il codice ha trovato la posizione del titolo ("FAQ - Domande
frequenti" in Cultura, "Domande Frequenti" in Sport) stampando solo il
titolo, ha tagliato l'HTML dall'inizio del blocco che lo contiene e ha
salvato solo la parte prima, controllando che non contenesse né
"frequent" né "faq". Il codice ha anche controllato che nessuna frase dei
CSV di questi due bandi si trovi solo nella parte tagliata (0 su 13 e 0
su 12). Poi non è servito leggere nemmeno la parte tenuta: il confronto
di Cultura e Sport è stato fatto sugli avvisi.

## Limiti

- **Una sola lettura.** Le caselle le ho date io, senza una seconda
  lettura indipendente. Tra U e S il confine è un giudizio; tra S e D ho
  usato la regola "D solo se il valore in tabella porta a una risposta
  che l'avviso contraddice".
- **Paragrafi non letti** dei cinque avvisi lunghi (sopra, "Metodo").
- **Dipendenza dalla pagina.** Tre date (apertura e scadenza di Punti
  Digitale, apertura della progettualità sui dati) l'avviso le dà come
  regola ("dal giorno dopo la pubblicazione sul BURT"): le ho segnate S
  perché la regola applicata alla data della pagina dà il valore in
  tabella, ma la data di pubblicazione sul BURT viene dalla pagina.
- **Non è un campione.** I 12 bandi sono quelli con l'avviso, scelti per
  gli enti locali; 8 della Regione Toscana. Le percentuali non si
  trasferiscono agli altri 101 (parte 3d).
- Gli script stanno nella cartella temporanea della sessione e non sono
  salvati; la simulazione della parte 3b si rifà in pochi minuti con
  `valori` di `src/normalizzazione.py`.

## Parte 1. Valore per valore

Per ogni bando: la fonte dichiarata vale per tutte le colonne di `bandi`
(la tabella non ha una fonte per colonna); le righe di beneficiari,
interventi e scadenze portano la frase da cui vengono (pagina), con
`origine` "estrazione" salvo dove detto. "Avviso" è il documento usato,
in `..\dati-grezzi\avvisi\<data>\file\<id del bando>\`.

### 1. Bando 2026 Pmi, finanziamenti fino a 50 mila euro

Fonte dichiarata: Portale bandi Regione Toscana, dati estratti il
11/11/2026. Avviso: testo consolidato, decreto 13512 del 19/06/2026, all. 1
(`decreto-n-13512-del-19-06-2026--allegato-1-6cbea075.pdf`).

| Campo | In tabella | Avviso | Casella |
|---|---|---|---|
| titolo | Bando 2026 Pmi: sovvenzioni … fino 50 mila euro | §1.1: "finanziamenti, di importo fino a Euro 50.000,00" | S |
| ente | Regione Toscana | §1.1 | U |
| programma | Pr Fesr 2021-2027 | §1.1: "PR Toscana FESR 2021-2027" | U |
| apertura | 2026-05-11 | §6.1: "a partire dalle ore 10:00 del giorno 11/05/2026" | U |
| scadenza_nota | a sportello; decreto 13512 ha sostituito l'all. 1A | §1.2: "La procedura del bando è automatica a sportello"; la sostituzione dell'all. 1A il testo consolidato non la dice (solo pagina) | S |
| a_sportello | 1 | §1.2 | U |
| beneficiari | "concessi alle Pmi localizzate in Toscana dai soggetti finanziatori individuati dalla Regione Toscana" | §1.1, stesse parole; ma è la frase sui finanziamenti, non sui destinatari (§3: linee A1, A2, B) | S |
| territorio | Pmi localizzate in Toscana | §1.1 | S |
| riferimento_atto | decreto 9505 del 30/04/2026, modificato dal 13512 del 19/06/2026 | registro: consolidato del 13512 | U |
| contatti | 2 indirizzi del gestore | presenti nel testo grezzo | U |
| beneficiari_bando: altra_impresa, impresa_artigiana_commerciale, impresa_turistica (Linea B, Mpmi) | 3 righe | §3: "LINEA B: Micro, piccole e medie imprese come definite dall'allegato 1 del Reg. (UE) n. 651/2014" | U ×3 |
| beneficiari_bando: impresa_agricola (Linea B) | 1 riga | §3 rimanda ai settori ammessi (DGR 704/2025, all. 4, solo nel registro) e esclude i settori esclusi dal FESR e dal GBER | N |
| beneficiari_bando: professionista_autonomo (Linea A1), origine "manuale" | condizioni: giovanili, femminili o ammortizzatori, costituite nei 36 mesi | §3, stesse parole | U |

Campi vuoti che l'avviso riempie: dotazione € 803.114,53 (§2); misura
dell'aiuto, che dipende dalla linea (abbattimento del 100% degli interessi
per A1 e A2, 80% elevabile al 90% per B; tabella della sovvenzione).

### 2. Bando 2026 Pmi, EU-Blending

Fonte dichiarata: Portale bandi Regione Toscana, estratti il 11/11/2026.
Avviso: decreto 9506 del 30/04/2026, all. 1.

| Campo | In tabella | Avviso | Casella |
|---|---|---|---|
| titolo | … su finanziamenti bancari EU-Blending | §1.1 | S |
| ente, programma | Regione Toscana; PR FESR 2021-2027 | §1.1 | U, U |
| apertura | 2026-05-11 | §6.1: "a partire dalle ore 10:00 del giorno 11/05/2026" | U |
| scadenza_nota | a sportello fino a esaurimento; dalle 10:00 dell'11/05 | §1.1 (ultima riga), §6.1 | S |
| a_sportello | 1 | §1.1: "automatica a sportello ai sensi del D.Lgs. n. 123/1998" | U |
| beneficiari | Mpmi e professionisti, allegato 1 Reg. UE 651/2014 | §3: "MPMI, e professionisti, come definite dall'allegato 1 del Reg. (UE) n. 651/2014" | U |
| territorio | Toscana | §1.1: "PMI Toscane" | S |
| riferimento_atto | decreto 9506 del 30/04/2026 | registro | U |
| pubblicato_il | 2026-04-30 (atto) | data del decreto | U |
| contatti | 2 indirizzi del gestore | presenti nel testo grezzo | U |
| beneficiari_bando: altra_impresa, impresa_artigiana_commerciale, impresa_turistica, professionista_autonomo | condizioni: settori ammessi della DGR 704/2025 e del Fondo di garanzia | §3, con parole della pagina ("delibera di giunta regionale" per "delibera di G.R.") | S ×4 |
| beneficiari_bando: impresa_agricola | come sopra | settori ammessi non in archivio (all. 4 solo nel registro) | N |
| interventi_bando riga 1 (genere "intervento") | sovvenzioni a fondo perduto in conto interessi e in conto commissione di garanzia | §1.1: è la **forma dell'aiuto**, non una cosa finanziata | C |

Campi vuoti che l'avviso riempie: dotazione € 1.706.276,00 (§2).

### 3. Rete dei Punti Digitale Facile

Fonte dichiarata: Portale bandi Regione Toscana, estratti il 13/11/2026.
Avviso: decreto 25205 del 16/11/2026, all. A (testo corretto).

| Campo | In tabella | Avviso | Casella |
|---|---|---|---|
| titolo, ente, programma | …; Regione Toscana; Pr Fse+ 2021-2027 | intestazione, art. 1-2 | S, U, U |
| apertura | 2026-11-12 | art. 6: "dal giorno successivo alla data di pubblicazione del presente avviso sul BURT" (con la data della pagina, 11/11) | S |
| scadenza | 2026-11-26 | art. 6: "entro le ore 12.00 (C.E.T.) del quindicesimo giorno solare consecutivo alla data di pubblicazione" (11/11 + 15 = 26/11, giovedì) | S |
| scadenza_nota | ore 12 del 26/11; festivo → giorno lavorativo dopo | art. 6 | S |
| a_sportello | 0 | art. 10: "Saranno redatte due graduatorie" | U |
| beneficiari | Enti locali della Toscana … e Enti del Terzo settore iscritti al Runts | art. 4, comma 1 | U |
| territorio | Toscana | art. 3 | U |
| premialita | 5 punti per area interna D, E, F; continuità come premialità | art. 10, lett. d; art. 2. Non dice i 20, 15 e 8 punti delle lett. a-c | S |
| contributo_max | 18000 | art. 5: "contributo massimo di € 18.000,00 per dodici mesi di attività" | U |
| dotazione | 1242000 | art. 5 | U |
| riferimento_atto | decreto 24316 del 30/10/2026, modificato con decreto 24443 del 6/11/2026 | registro: decreto 25205 del 16/11/2026; la pagina salvata il 19/11 dice "successivamente modificato con decreto 24443 del 6 novembre 2026 (…) e con decreto 25205 del 16 novembre 2026" | **D** |
| pubblicato_il | 2026-11-11 | l'avviso non dà la data | P |
| contatti | 1 indirizzo | presente nel testo grezzo | U |
| beneficiari_bando: 4 righe (comune, unione_comuni, altro_ente_pubblico, terzo_settore) | | art. 4, comma 1 | U ×4 |
| interventi_bando: 7 attività | | art. 3, elenco delle attività, stesse parole | U ×7 |

### 4. Contributi agli enti locali per progettualità sui dati

Fonte dichiarata: Portale bandi Regione Toscana, estratti il 11/11/2026.
Avviso: decreto 22706 del 09/10/2026, all. A.

| Campo | In tabella | Avviso | Casella |
|---|---|---|---|
| titolo, ente, programma | …; Regione Toscana; Pr Fesr 2021-2027, azione 1.2.1 | intestazione, premesse | S, U, U |
| apertura | 2026-10-22 | art. 7, comma 1: "dalle ore 09.00 del giorno successivo alla data di pubblicazione dell'Avviso sul BURT" (con la data della pagina, 21/10) | S |
| scadenza | **2027-07-18** | art. 7, comma 6: "fino alle ore 12:00 del duecentosettantesimo giorno solare consecutivo alla data della sua pubblicazione sul BURT. Qualora il duecentosettantesimo giorno ricada in un giorno festivo o prefestivo, la chiusura cadrà alle ore 12:00 del primo giorno feriale successivo." Il 18/07/2027 è **domenica**: la chiusura è **lunedì 19/07/2027** | **D** |
| scadenza_nota | la regola, con "(calcolato in 2027-07-18)" | art. 7, comma 6: la regola è giusta, la data tra parentesi no | S |
| a_sportello | 1 | art. 2, comma 3; definizioni ("avviso a sportello") | U |
| beneficiari, territorio | i sei tipi di enti; Toscana | art. 3, comma 1 | U, U |
| dotazione | 367643.8 | art. 2, comma 2: "€ 367.643,80" | U |
| riferimento_atto | decreto 22706 del 9/10/2026 | registro | U |
| pubblicato_il | 2026-10-21 | l'avviso non dà la data | P |
| beneficiari_bando: 6 righe | | art. 3, comma 1, voce per voce | U ×6 |
| interventi_bando: 2 righe | progetto di innovazione sui dati; uso delle piattaforme | art. 1, comma 1; art. 2, comma 5 | U ×2 |

Campi vuoti che l'avviso riempie: contributo massimo 56.000 euro, come
somma forfettaria (art. 4, commi 4-5); il requisito dell'art. 3, comma 6.

### 5. Contributi per le risorse genetiche agrarie (SRA16-ACA16.B)

Fonte dichiarata: Portale bandi Regione Toscana, estratti il 12/11/2026.
Avviso: testo coordinato del bando, annualità 2026 (senza numero d'atto).

| Campo | In tabella | Avviso | Casella |
|---|---|---|---|
| titolo, ente, programma | …; Regione Toscana; Csr Feasr 2023-2027, SRA16-ACA16B | intestazione | S, U, U |
| apertura, scadenza | 2026-11-02; 2026-11-30 | §15: "a decorrere dal 2 novembre 2026 fino alle ore 13.00 del 30 novembre 2026" | U, U |
| scadenza_nota | prima fissata al 30/10, prorogata alle 13 del 30/11 con decreto 21441 | §15 dà il termine; la storia della proroga non c'è (solo pagina) | S |
| a_sportello | 0 | §16; graduatoria su 130 punti, minimo 30 | U |
| beneficiari | l'elenco dei soggetti | §7.1, CR01-CR07 | S |
| territorio | Toscana | §6.2: "Intero territorio regionale" | U |
| contributo_perc | 100 | §6.3: "rimborso a fondo perduto fino al 100%" | U |
| contributo_min | 50000 | §6.1, lett. A-C: minimale di 50.000 euro per tutti e tre i settori | U |
| contributo_max | **112500** | §6.1: massimale per domanda **100.000** euro per le specie erbacee (A) e per le legnose da frutto (B), **112.500** solo per le risorse animali (C) | **D** |
| dotazione | 625000 | §6.1 | U |
| riferimento_atto | decreto 20043 del 3/09/2026, modificato dal 21441 del 28/09/2026 | il testo coordinato non porta i numeri dei decreti | N |
| pubblicato_il | 2026-09-16 | l'avviso non dà la data | P |
| beneficiari_bando: imprenditori agricoli; Agricoltori e Allevatori Custodi; ricerca di comprovata esperienza; Ente Terre | 4 righe | §7.1, CR01, CR02, CR03, CR07 | U ×4 |
| beneficiari_bando: Centri di conservazione ex situ (tipo qualsiasi_soggetto) | 1 riga | §7.1, CR05; il tipo è una scelta del progetto | S |
| beneficiari_bando: "Altri soggetti pubblici e/o privati" (CR04) letto come 11 tipi | 10 righe | §7.1, CR04: non nomina i tipi; la lettura "tutti i tipi" segue la regola del progetto su "pubblici e/o privati" (`applica_regole_verifica.py`) | S ×10 |
| beneficiari_bando: cittadini_famiglie da CR04 | 1 riga | §7.1 non esclude le persone fisiche; i requisiti di §7.2 e seguenti non sono stati letti | N |
| interventi_bando: 7 categorie di spesa | | §9.3, elenco 1-7, stesse parole | U ×7 |

### 6. Cultura Missione Comune 2026

Fonte dichiarata: sito dell'Istituto per il Credito Sportivo e Culturale,
estratti il 13/11/2026. Avviso: avviso pubblico e avviso di proroga del
30/09/2026.

| Campo | In tabella | Avviso | Casella |
|---|---|---|---|
| titolo, ente | Cultura Missione Comune 2026; ICSC | intestazione | U, U |
| apertura | 2026-06-10 | §8.1: "a partire dalle ore 12:00 del giorno 10/06/2026" | U |
| scadenza | 2026-12-05 | proroga, punto 1: "prorogato alle ore 23,59 del 5 dicembre 2026" | U |
| scadenza_nota | date, sportello, e la frase "abbattimento totale degli interessi calcolati su mutui a tasso fisso della durata di 10 anni" | §6.2: "calcolato su mutui a tasso fisso della durata massima di 10 (dieci) anni"; §6.5: per i mutui più lunghi il contributo è calcolato su 10 anni | S |
| a_sportello | 1 | §9.2: "è a sportello" | U |
| beneficiari | i sei tipi di enti e i tre tetti di mutuo (2, 4, 6 milioni) | §3.1 e §6.3 | S |
| dotazione | 5000000 | §1.1, §6.1 (Plafond) | U |
| riferimento_atto | avviso con proroga | registro | U |
| cumulabilita | "Il contributo può essere utilizzato per il cofinanziamento di contributi regionali, nazionali o europei in conto capitale…" | §5.4, lett. b: sono i **mutui** a poter cofinanziare, "a condizione che tali contributi non coprano le medesime spese oggetto del mutuo"; §7.3: divieto di doppio finanziamento | S |
| contatti | 3 recapiti | uno nel testo grezzo, due no | P |
| beneficiari_bando: comune, unione_comuni, altro_ente_pubblico | | §3.1 | U ×3 |
| interventi_bando: 3 righe di genere intervento (restauro…; recupero…; digitalizzazione) | | §5.2, stesse parole | U ×3 |
| interventi_bando: acquisizione di patrimonio culturale; 3 righe di genere spesa (maggiori spese, perizie suppletive, quota di contributo ridotta) | | §5.3, lett. d, b, c: l'avviso le ammette come "Mutui per…", non come voci di spesa | S ×4 |

Campi non in tabella che l'avviso fissa: il tetto di un terzo del Plafond
per regione (§6.4); il mutuo da stipulare entro il 31/12/2026 e non già
concesso (§2.2, §5.7).

### 7. Sport Missione Comune 2026

Fonte dichiarata: come Cultura. Avviso: avviso pubblico e avviso di
proroga del 30/09/2026.

| Campo | In tabella | Avviso | Casella |
|---|---|---|---|
| titolo, ente | Bando Sport Missione Comune 2026; ICSC | intestazione | S, U |
| apertura | 2026-03-09 | §8.1: "a partire dalle ore 12:00 del giorno 09/03/2026" | U |
| scadenza | 2026-12-05 | proroga, punto 1 | U |
| scadenza_nota | entro il 05/12, almeno con la richiesta di parere CONI; parere entro le 23:59 del 18/12 | §8.3, lett. b; §9.3; proroga, punto 3 | S |
| a_sportello, dotazione | 1; 42000000 | §9.2; §1.1, §6.1 | U, U |
| beneficiari | come Cultura | §3.1, §6.3 | S |
| riferimento_atto | avviso con proroga | registro | U |
| contatti | 3 recapiti | uno nel testo grezzo, due no | P |
| beneficiari_bando: 3 righe | | §3.1 | U ×3 |
| interventi_bando riga 1 | costruzione, ampliamento, attrezzatura, miglioramento, **ristrutturazione**, … anche a servizio delle scuole | §5.1 non ha "ristrutturazione" (c'è come esempio di lotto funzionale in §5.2, lett. a: "ristrutturazione degli spogliatoi") e dice "situati all'interno del plesso scolastico" | S |
| interventi_bando righe 2-5 | acquisizione di aree e immobili, piste ciclabili; maggiori spese; perizie suppletive; quota di contributo ridotta | §5.1; §5.2, lett. b, c | S ×4 |
| scadenze_bando: domanda dal 09/03 al 05/12/2026 | | §8.1 e proroga, punto 1 | U |
| scadenze_bando: parere CONI entro il 18/12/2026 | | proroga, punto 3 | U |

### 8. Fondo nazionale rievocazione storica 2027

Fonte dichiarata: sito della DG Spettacolo del Ministero della Cultura,
estratti il 19/11/2026. Avviso: DM 20 marzo 2025, rep. n. 75.

| Campo | In tabella | Avviso | Casella |
|---|---|---|---|
| titolo, ente | …; MiC, DG Spettacolo | titolo del DM; art. 3, comma 1 | S, S |
| apertura | 2026-11-03 | il DM non la dà | P |
| scadenza | 2027-01-31 | art. 2, comma 2: "entro le ore 16 del 31 gennaio dell'anno per cui è richiesto il contributo" | S |
| scadenza_nota | ore 16:00 del 31/01/2027, firma digitale | art. 2, commi 1-2 | S |
| a_sportello | 0 | art. 3, comma 6: graduatoria | U |
| beneficiari | Enti locali, soggetti pubblici, enti di rievocazione storica… | art. 1, comma 2 | S |
| riferimento_atto | D.M. 20 marzo 2025, rep. n. 75 | registro | U |
| pubblicato_il | 2026-11-03 | il DM non la dà | P |
| beneficiari_bando: 4 righe (comune, unione_comuni da "Enti locali"; altro_ente_pubblico; terzo_settore), condizione dei cinque anni | | art. 1, commi 2-3: "Sono manifestazioni che si svolgono con continuità da almeno cinque anni" | S ×4 |

### 9. Fondo investimenti stradali nei piccoli Comuni 2026

Fonte dichiarata: sito del Ministero delle Infrastrutture, estratti il
13/11/2026. Avviso: avviso pubblico prot. 26286 del 03/11/2026 (3 pagine,
senza titoli: si cita la pagina).

| Campo | In tabella | Avviso | Casella |
|---|---|---|---|
| titolo, ente | …; Ministero delle Infrastrutture | p. 1 | S, S |
| apertura, scadenza | 2026-11-10; 2026-11-30 | p. 1: "dalle ore 12.00 di martedì 10 Novembre e fino alle ore 12.00 di lunedì 30 Novembre" (anno dal titolo) | U, U |
| scadenza_nota | dalle 12 del 10/11 alle 12 del 30/11 | p. 1 | S |
| a_sportello | 0 | p. 3: "l'ordine di arrivo non costituisce preferenza alcuna" | U |
| beneficiari | comuni fino a 5.000 abitanti, per la messa in sicurezza e manutenzione di strade comunali | p. 1: "Comuni con una popolazione non superiore a 5.000 abitanti, come risultante dalla popolazione definitiva ISTAT al 31 dicembre 2024"; oggetto: "messa in sicurezza di tratti stradali, ponti e viadotti" | S |
| territorio | Comuni fino a 5.000 abitanti | p. 1-2 (avviso nazionale; quota della Toscana 235.000 euro) | S |
| costo_max | 150000 | l'avviso non lo dice; probabilmente nel decreto 72/2025, non in archivio. Dalla frase della pagina ("finanziamento … fino a 150.000 euro") non si capisce neanche se sia il costo o il contributo | P |
| dotazione | 10000000 | p. 2: "10.000.000,00 di euro" | U |
| riferimento_atto, pubblicato_il | prot. 26286 del 3/11/2026 | registro (nome del file) | U, U |
| beneficiari_bando: comune, condizioni | "…ad eccezione dei Comuni ai quali sia stato riconosciuto un finanziamento parziale **inferiore al 50%** di quello richiesto e che non abbiano già avviato le procedure di affidamento dei lavori" (frase della pagina: "nelle edizioni precedenti del bando") | p. 1: "Non saranno prese in considerazione le istanze dei comuni che sono risultati già beneficiari del finanziamento riferito ad una o più annualità precedenti (2023/2024/2025) … Fanno eccezione gli Enti ai quali è stato riconosciuto un finanziamento **minore o pari al 50%** di quello richiesto in riferimento alla precedente annualità (**2025** e scorrimento 2025)". La condizione sulle procedure di affidamento non c'è | **D** |
| interventi_bando riga 1 | messa in sicurezza e manutenzione di strade comunali ("fino a 150.000 euro" nella frase) | p. 1: "messa in sicurezza di tratti stradali, ponti e viadotti di competenza degli enti locali"; "manutenzione" e l'importo solo nella pagina | S |

Le differenze nella riga dei beneficiari sono due: la soglia (un Comune
con esattamente il 50% nel 2025 per l'avviso entra, per la tabella no) e
l'annualità (un Comune con un finanziamento parziale nel 2023 o nel 2024
per l'avviso è escluso, per la tabella entra). La seconda non era nella
ricognizione del 03/12.

### 10. Bando parcheggi 2026

Fonte dichiarata: Portale bandi Regione Toscana, estratti il 11/11/2026.
Avviso: decreto 18191 del 07/08/2026, all. A.

| Campo | In tabella | Avviso | Casella |
|---|---|---|---|
| titolo, ente, programma | Bando parcheggi 2026; Regione Toscana; LR 11/2021 | intestazione | S, U, U |
| apertura, scadenza | 2026-09-14; 2026-11-30 | art. 5, comma 1: "dal 14.9.2026 al 30.11.2026" | U, U |
| a_sportello | 0 | art. 7, comma 4: graduatoria | U |
| beneficiari | "I Comuni che intendono accedere al contributo previsto dal presente bando" | art. 2: "comuni toscani"; art. 5, comma 1 | S |
| territorio, dotazione | Toscana; 19500000 | art. 2; art. 6, comma 1 ("19.500.000,00 per le annualità dal 2027 al 2046") | U, U |
| riferimento_atto | decreto 18191 del 7/08/2026 | registro | U |
| cumulabilita | i progetti non devono aver beneficiato di altre misure con le medesime finalità | art. 4, comma 4, stesse parole | U |
| pubblicato_il | 2026-08-19 | l'avviso non dà la data | P |
| beneficiari_bando: comune, con le tre condizioni | | art. 4, commi 1-3 | S |
| interventi_bando riga 1 | interventi destinati a parcheggi pubblici | art. 5, comma 2 (nome del formulario), art. 1, comma 2 | U |

Campi vuoti che l'avviso riempie: contributo massimo 2.000.000 euro per
progetto con un CUP (art. 3, comma 5); premialità (art. 7, tra cui
Toscana diffusa, 7 punti).

### 11. Educazione musicale di base 2026

Fonte dichiarata: Portale bandi Regione Toscana, estratti il 11/11/2026.
Avviso: decreto 24161 del 29/10/2026, all. A.

| Campo | In tabella | Avviso | Casella |
|---|---|---|---|
| titolo, ente | …; Regione Toscana | intestazione | S, U |
| apertura | 2026-11-05 | l'avviso non la dà | P |
| scadenza | 2026-11-27 | §7: "entro il termine perentorio delle ore 12:00 del 27/11/2026" | U |
| scadenza_nota | ore 12 del 27/11, dalle 9 del 5/11 | §7 per la scadenza; l'apertura solo nella pagina | S |
| a_sportello | 0 | §8: criteri di riparto | U |
| beneficiari | formazioni bandistiche e corali toscane e associazioni toscane riconosciute | §2-3 | U |
| territorio | Toscana | §4.1, lett. a: "sede operativa stabile da almeno tre anni nel territorio toscano" | S |
| riferimento_atto, pubblicato_il | decreto 24161 del 29/10/2026 | registro | U, U |
| beneficiari_bando: 2 righe terzo_settore, "con sede in Toscana" | | §3; §4.1 (la sede deve essere stabile da tre anni) | S ×2 |

Campi vuoti che l'avviso riempie: dotazione 210.000 euro (§6.1);
contributo massimo 1.500 euro per le formazioni e 5.000 per le
associazioni, e comunque non oltre l'80% del costo (§6.2).

### 12. Investimenti nelle aziende apistiche, azioni B1-B3-B4-B5

Fonte dichiarata: Portale bandi Regione Toscana, estratti il 11/11/2026.
Avviso: decreto 14025 del 18/06/2026, allegati A1, A3, A4, A5 (uno per
azione; valgono insieme).

| Campo | In tabella | Avviso | Casella |
|---|---|---|---|
| titolo, ente | …; Regione Toscana | intestazione dei quattro allegati | S, U |
| programma | PSP apicoltura - FEAGA 2027 | intestazione: "Interventi settoriali in apicoltura, esercizio finanziario FEAGA 2027" | S |
| apertura, scadenza | 2026-10-19; 2026-12-04 | §4.2 dei quattro: "dal 19 ottobre 2026 ed entro e non oltre le ore 23.59.59 del giorno 4 dicembre 2026" | U, U |
| a_sportello | 0 | §5.2: graduatoria unica regionale | U |
| beneficiari | apicoltori con i requisiti del punto 2 dei rispettivi allegati | §2 | S |
| territorio | Toscana | §2, lett. a: "apicoltori con sede legale in Regione Toscana" | S |
| contributo_perc | 60 | §3.3, tutte e quattro le azioni al 60% | U |
| contributo_min | **1200** | §3.3: minimo **1.200** euro solo per B1; **1.800** per B3, B4, B5 | **D** |
| contributo_max | **30000** | §3.3: massimo **9.000** per B1, **4.500** per B3, **30.000** per B4 e B5 | **D** |
| riferimento_atto | decreto 14025 del 18/06/2026 | registro | U |
| pubblicato_il | 2026-07-01 | l'avviso non dà la data | P |
| beneficiari_bando: impresa_agricola, apicoltori | | §2 | S |
| interventi_bando: B1, B4, B5 | | §1.1 dei rispettivi allegati | U ×3 |
| interventi_bando: B3 "ripopolamento apistico" | | §1.1 dell'all. A3: "Ripopolamento patrimonio apistico" | S |

Campi vuoti che l'avviso riempie: dotazione per azione (40.000, 85.000,
140.000, 170.000 euro, §1.2; il totale di 435.000 è una somma, l'avviso
non lo scrive); domanda di pagamento entro il 21/05/2027, e il 18/06/2027
per chi entra con lo scorrimento (§4.2, §5.3).

## Parte 2. I conti

### 2a. Per casella

| Casella | Valori | Su 228 |
|---|---|---|
| U uguale all'avviso | 129 | 56,6% |
| S uguale nella sostanza | 77 | 33,8% |
| P solo nella pagina | 11 | 4,8% |
| D diverso dall'avviso | 6 | 2,6% |
| C nel campo sbagliato | 1 | 0,4% |
| N non verificabile | 4 | 1,8% |

### 2b. Per campo

| Campo | Valori | U | S | P | D | C | N |
|---|---|---|---|---|---|---|---|
| titolo | 12 | 1 | 11 | | | | |
| ente | 12 | 10 | 2 | | | | |
| programma | 7 | 6 | 1 | | | | |
| apertura | 12 | 8 | 2 | 2 | | | |
| scadenza | 10 | 7 | 2 | | 1 | | |
| scadenza_nota | 10 | | 10 | | | | |
| a_sportello | 12 | 12 | | | | | |
| beneficiari | 12 | 4 | 8 | | | | |
| territorio | 9 | 4 | 5 | | | | |
| premialita | 1 | | 1 | | | | |
| costo_max | 1 | | | 1 | | | |
| contributo_perc | 2 | 2 | | | | | |
| contributo_min | 2 | 1 | | | 1 | | |
| contributo_max | 3 | 1 | | | 2 | | |
| dotazione | 7 | 7 | | | | | |
| riferimento_atto | 12 | 10 | | | 1 | | 1 |
| cumulabilita | 2 | 1 | 1 | | | | |
| pubblicato_il | 9 | 3 | | 6 | | | |
| contatti | 5 | 3 | | 2 | | | |
| righe di beneficiari_bando | 51 | 24 | 23 | | 1 | | 3 |
| righe di interventi_bando | 35 | 23 | 11 | | | 1 | |
| righe di scadenze_bando | 2 | 2 | | | | | |
| **Totale** | **228** | **129** | **77** | **11** | **6** | **1** | **4** |

### 2c. Per bando

| Bando | Valori | U | S | P | D | C | N |
|---|---|---|---|---|---|---|---|
| Pmi fino a 50 mila | 15 | 10 | 4 | | | | 1 |
| Pmi EU-Blending | 17 | 8 | 7 | | | 1 | 1 |
| Punti Digitale Facile | 26 | 19 | 5 | 1 | 1 | | |
| Progettualità sui dati | 20 | 15 | 3 | 1 | 1 | | |
| Risorse genetiche | 38 | 20 | 14 | 1 | 1 | | 2 |
| Cultura Missione Comune | 21 | 13 | 7 | 1 | | | |
| Sport Missione Comune | 20 | 11 | 8 | 1 | | | |
| Rievocazione storica | 13 | 2 | 9 | 2 | | | |
| Fondo strade | 14 | 6 | 6 | 1 | 1 | | |
| Parcheggi | 14 | 10 | 3 | 1 | | | |
| Educazione musicale | 12 | 6 | 5 | 1 | | | |
| Apistici | 18 | 9 | 6 | 1 | 2 | | |
| **Totale** | **228** | **129** | **77** | **11** | **6** | **1** | **4** |

**Da dove vengono gli errori.** Delle 7 differenze tra pagina e avviso
della ricognizione, solo 3 sono arrivate nei CSV (strade: "inferiore al
50%", la condizione sulle procedure di affidamento, i 150.000 euro); le
altre 4 (sommario delle linee Pmi, etichetta "Contributo minimo" degli
apistici, "Tasso forfettario fino al 40%", "APS") restano nella pagina.
Gli errori nuovi hanno un'altra origine: **un valore solo dove l'avviso
ne ha più di uno** (massimali per settore delle risorse genetiche, minimi
e massimi per azione degli apistici), **una regola di data applicata a
metà** (il festivo della progettualità sui dati), **un atto non
aggiornato** (Punti Digitale).

### 2d. Errori che cambiano una risposta

Cinque dei sei D cambiano una risposta delle cinque categorie (importo,
percentuale, soglia, chi può partecipare, scadenza). Il sesto, l'atto di
Punti Digitale, cambia solo l'atto citato.

| # | Bando | Campo | Categoria | Stato del bando oggi (03/12/2026) |
|---|---|---|---|---|
| E1 | Fondo strade | `beneficiari_bando.condizioni` (comune) | chi può partecipare | scaduto il 30/11 |
| E2 | Progettualità sui dati | `scadenza` | scadenza | aperto, a sportello |
| E3 | Risorse genetiche | `contributo_max` | importo | scaduto il 30/11 |
| E4 | Apistici | `contributo_max` | importo | aperto, scade **domani**, 04/12 |
| E5 | Apistici | `contributo_min` | soglia | aperto, scade domani |

Possono cambiare una risposta anche tre valori non verificabili (le righe
impresa_agricola dei due Pmi e cittadini_famiglie delle risorse
genetiche: chi può partecipare) e due valori solo della pagina che l'avviso
non contraddice (`costo_max` delle strade; la condizione sulle procedure
di affidamento, dentro E1).

**Che cosa direbbe l'app e che colore darebbe il verificatore** (dal
codice, senza lanciare niente).

I valori arrivano al modello nel blocco dei DATI: `formatta_bando` e
`_dettaglio` in `src/database/interrogazioni_bandi.py` scrivono stato,
nota, beneficiari, "contributo fino al N%", "contributo da X a Y euro",
condizioni di ammissione ("ammesso se …", `ammissione`), interventi,
dotazione. Il verificatore (`src/verification/controllo.py`, `presente` e
`giudizio`) controlla che ogni dato citato compaia **nella fonte citata**:
non confronta la tabella con l'avviso. Quindi un valore sbagliato in
tabella, copiato e citato dal blocco dei DATI, è **verde**. Un rosso
nasce solo se il modello cita il valore della tabella attribuendolo a un
frammento d'avviso che non lo contiene. In locale gli avvisi sono nel
Chroma e i frammenti giusti possono arrivare insieme alla riga sbagliata;
online gli avvisi non ci sono (CLAUDE.md, "Mai"), e la riga della tabella
è l'unica fonte per importi e date.

- **E1, strade.** Per un Comune sotto i 5.000 abitanti la riga del bando
  porta "ammesso se popolazione fino a 5.000 abitanti, che non hanno
  beneficiato finora di alcun finanziamento, ad eccezione dei Comuni ai
  quali sia stato riconosciuto un finanziamento parziale inferiore al 50%
  … e che non abbiano già avviato le procedure di affidamento dei
  lavori". A "ho avuto il 50% l'anno scorso, posso partecipare?" la
  risposta che segue dai DATI è no; l'avviso dice sì. A "ho avuto il 30%
  nel 2023" la risposta dai DATI è sì; l'avviso dice no. Verde: "5.000" e
  "50%" stanno nella riga citata. Se arriva anche il frammento dell'avviso,
  "50%" è anche lì: verde in tutti e due i casi, e la contraddizione non
  si vede. Oggi il bando è scaduto: compare solo nello storico
  (`bandi_scaduti_per_ente`) o nel dettaglio con "stato: scaduto il
  2026-11-30".
- **E2, progettualità sui dati.** Oggi: "a sportello fino al 2027-07-18"
  (`stato_sportello`), con la nota che contiene la regola del festivo e
  "(calcolato in 2027-07-18)". Il 19/07/2027 `scaduto` lo darebbe chiuso
  e lo toglierebbe dagli aperti, mentre l'avviso lo tiene aperto fino
  alle 12:00; `bandi_in_scadenza` darebbe un giorno in meno. Verde: la
  data è nella riga citata.
- **E3, risorse genetiche.** "contributo fino al 100% | contributo da
  50.000 a 112.500 euro". A "quanto posso chiedere per un progetto sulle
  specie erbacee?" la risposta dai DATI è 112.500; l'avviso dice 100.000.
  Verde se citato dai DATI. Oggi il bando è scaduto.
- **E4 ed E5, apistici.** "contributo fino al 60% | contributo da 1.200
  a 30.000 euro". Per la B3 l'avviso dice da 1.800 a 4.500; per la B1 da
  1.200 a 9.000; per B4 e B5 da 1.800 a 30.000. Una domanda su un
  investimento B3 da 2.500 euro di spesa (contributo 1.500) ha dai DATI la
  risposta "sopra il minimo", e per l'avviso è sotto il minimo di 1.800.
  Verde se citato dai DATI; rosso solo se il modello attribuisce 30.000 al
  frammento della B1 o della B3. Il bando chiude domani: è il caso più
  urgente.

## Parte 3. Proposte, da approvare (nessuna applicata)

### 3a. Correzioni ai CSV

**Come le corregge il progetto.** I CSV non si toccano a mano: le
correzioni stanno in `scripts/manutenzione/correggi_da_testo.py`, una
`Correzione` per riga, con i valori attesi, i valori corretti, le frasi
di prova e il file di testo in cui le frasi si cercano (`frase_nel_testo`);
si corregge solo se i valori attesi ci sono ancora e tutte le frasi si
trovano, e lo script riversa poi le tabelle nei CSV. Per queste correzioni
mancano due cose, da approvare prima:
1. **Il testo pulito degli avvisi come file**, da salvare in
   `..\dati-grezzi\manuali\<data>\` come i testi delle pagine già usati
   dallo script (oggi l'avviso è solo un PDF).
2. **Campi correggibili in più** in `CAMPI`: per `bandi`
   `contributo_min` e `contributo_max` (oggi non ci sono; `scadenza`,
   `scadenza_nota` e `riferimento_atto` sì); per `beneficiari_bando`
   `condizioni` e `frase` (oggi solo `soggetto` e `origine`). È una
   modifica di codice, con il suo test.

**Decisione da prendere prima di K3-K5.** Un bando con importi diversi per
azione o settore non ha una colonna che li tenga. Proposta: svuotare il
campo (un valore valido solo per una parte non è il dato del bando) e
mettere la frase dell'avviso nel testo dei beneficiari, come è già stato
fatto per i tetti di mutuo di Cultura e Sport
(`scripts/manutenzione/importi_missione_comune.py`, 13/11/2026).
Alternativa: aspettare la "misura dell'aiuto" con la base del calcolo
(scheda proposta in `docs/ricognizione-voci-bandi.md`, parte 4a, campo 6)
e intanto lasciare i valori con una nota. Le righe sotto seguono la
proposta.

| # | Tabella, riga | Campo | Valore attuale | Valore nuovo | Prova nell'avviso |
|---|---|---|---|---|---|
| K1 | bandi, `contributi-agli-enti-locali-per-lo-sviluppo-di-proget-01bfe9` | scadenza | 2027-07-18 | 2027-07-19 | decreto 22706/2026, all. A, art. 7, comma 6: "Qualora il duecentosettantesimo giorno ricada in un giorno festivo o prefestivo, la chiusura cadrà alle ore 12:00 del primo giorno feriale successivo." 21/10/2026 + 270 giorni = domenica 18/07/2027 |
| K2 | stessa | scadenza_nota | "… (calcolato in 2027-07-18); se tale giorno …" | "… (calcolato: il 270° giorno è domenica 18/07/2027, la chiusura slitta a lunedì 19/07/2027 ore 12:00)" | come K1. La data di pubblicazione sul BURT (21/10) viene dalla pagina |
| K3 | bandi, `contributi-per-uso-e-gestione-sostenibile-delle-risor-9d883c` | contributo_max | 112500 | vuoto; in `beneficiari`, in coda: "Massimale per domanda: 100.000 euro per le specie erbacee e per le legnose da frutto, 112.500 euro per le risorse genetiche animali; minimo 50.000 euro." | testo coordinato, §6.1, lett. A-C: "concedibile per singola domanda di sostegno per la realizzazione di progetti sulle Specie Erbacee è pari a Euro 100.000,00"; "… sulle Specie Legnose da frutto è pari a Euro 100.000,00"; "… Risorse genetiche autoctone animali è pari a Euro 112.500,00" |
| K4 | bandi, `sostegno-agli-investimenti-strutturali-aziende-apisti-401650` | contributo_max | 30000 | vuoto; in `beneficiari`, in coda, la frase sotto | all. A1, §3.3: "non può essere superiore a euro 9.000,00"; A3: "euro 4.500,00"; A4 e A5: "euro 30.000,00" |
| K5 | stessa | contributo_min | 1200 | vuoto; stessa frase: "Contributo per azione: B1 da 1.200 a 9.000 euro, B3 da 1.800 a 4.500, B4 e B5 da 1.800 a 30.000; 60% della spesa." | all. A1, §3.3: "inferiore a euro 1.200,00"; A3, A4, A5: "inferiore a euro 1.800,00" |
| K6 | beneficiari_bando, `fondo-strade-piccoli-comuni-2026`, tipo comune | condizioni | "popolazione fino a 5.000 abitanti, … inferiore al 50% di quello richiesto e che non abbiano già avviato le procedure di affidamento dei lavori" | "popolazione non superiore a 5.000 abitanti (popolazione definitiva ISTAT al 31 dicembre 2024); esclusi i comuni già beneficiari nelle annualità 2023, 2024 o 2025, compresi gli scorrimenti, salvo quelli a cui nel 2025 è stato riconosciuto un finanziamento minore o pari al 50% di quello richiesto; la pagina aggiunge che non devono aver già avviato le procedure di affidamento dei lavori (l'avviso non lo dice)" | avviso prot. 26286/2026, p. 1: "Fanno eccezione gli Enti ai quali è stato riconosciuto un finanziamento minore o pari al 50% di quello richiesto in riferimento al la precedente annualità (2025 e scorrimento 2025) per le quali sono risultati beneficiari." (con lo spazio di "al la" come nel testo) |
| K7 | stessa riga | frase | la frase della pagina | "Non saranno prese in considerazione le istanze dei comuni che sono risultati già beneficiari del finanziamento riferito ad una o più annualità precedenti (2023/2024/2025)" | p. 1 |
| K8 | bandi, `contributi-a-enti-locali-e-ets-per-punti-digitale-fac-8db4be` | riferimento_atto | "Decreto dirigenziale 24316 del 30 ottobre 2026, modificato con decreto 24443 del 6 novembre 2026" | "Decreto dirigenziale 24316 del 30 ottobre 2026, modificato con decreti 24443 del 6 novembre 2026 e 25205 del 16 novembre 2026" | registro (`documenti_bandi.csv`: avviso del decreto 25205); pagina salvata il 19/11 (`..\dati-grezzi\avvisi\2026-11-19\pagine\contributi-a-enti-locali-e-ets-per-punti-digitale-fac-8db4be.html`): "successivamente modificato con decreto 24443 del 6 novembre 2026 (…) e con decreto 25205 del 16 novembre 2026". Si fa già con lo script, dopo aver salvato il testo della pagina |

Per K6 la condizione sulle procedure di affidamento resta, dichiarata
come della pagina: toglierla farebbe dire all'app che un Comune che ha
già affidato i lavori può partecipare, e non è verificabile senza il
decreto 72/2025. K6 e K7 cambiano la chiave di `AGGIUNGIBILI` (id, tipo,
frase) della riga: va controllato che la correzione resti una correzione
e non diventi una riga nuova.

Senza correzione, con il motivo:
- **Pmi EU-Blending, `interventi_bando` riga 1** (C): è la forma
  dell'aiuto. Toglierla cancellerebbe l'unica traccia della forma, che
  non ha un campo (passo 10). Si sposta quando il campo c'è.
- **I quattro N**: servono l'allegato 4 dei Pmi (settori, oggi solo nel
  registro), i decreti delle risorse genetiche e la lettura del §7.2.
- **I due P che contano** (strade, `costo_max` e la condizione sulle
  procedure): servono il decreto 72/2025, che non è in archivio.

**Integrazioni** (campi vuoti che l'avviso riempie con un valore solo),
da decidere a parte perché non correggono un errore:

| # | Bando | Campo | Valore | Prova |
|---|---|---|---|---|
| I1 | Progettualità sui dati | contributo_max | 56000 | art. 4, comma 5: "con un limite massimo pari a 56.000 euro" |
| I2 | Parcheggi | contributo_max | 2000000 | art. 3, comma 5: "non potrà superare i 2.000.000,00 euro per ogni progetto identificato con singolo CUP" |
| I3 | Pmi fino a 50 mila | dotazione | 803114.53 | §2: "pari ad € 803.114,53" |
| I4 | Pmi EU-Blending | dotazione | 1706276 | §2: "pari ad € 1.706.276,00" |
| I5 | Educazione musicale | dotazione | 210000 | §6.1: "pari a complessivi euro 210.000,00" |
| I6 | Educazione musicale | contributo_perc | 80 | §6.2: "non può superare l'80% del costo complessivo del progetto" |

Non proposti come integrazione: la dotazione totale degli apistici (è
una somma che l'avviso non scrive) e il contributo massimo della musica
(due valori, 1.500 e 5.000).

### 3b. Un controllo fisso, da valutare

**Che cosa.** Per ogni bando con l'avviso in `documenti_bandi.csv` (uso
"frammenti"), a ogni nuova estrazione o correzione: per ogni importo,
percentuale e data in tabella, cercare il valore tra i `valori` (di
`src/normalizzazione.py`, gli stessi del verificatore) del testo pulito
di **ciascun** documento del bando, e segnalare:
1. il valore non è in nessun documento;
2. il valore è solo in alcune parti di un avviso in più parti;
3. il campo ha più valori candidati nella stessa sezione (per esempio
   più di un "massimo" vicino a "contributo");
4. una data in tabella che il documento dà come regola ("giorno
   successivo alla pubblicazione", "N giorni", "festivo"): da ricalcolare
   a mano, non da confermare.
Esce un elenco da leggere, non una correzione automatica.

**Che cosa avrebbe trovato oggi** (simulazione nella cartella temporanea,
con `valori`, sui 36 importi, percentuali e date dei 12 bandi):
- **presi**: E4 ed E5 degli apistici (regola 2: 30.000 in 2 parti su 4,
  1.200 in 1 su 4); E2 della progettualità sui dati (regola 1: la data non
  c'è, perché l'avviso dà una regola), insieme alle altre date ricavate da
  una regola o solo della pagina (Punti Digitale, rievocazione, apertura
  della musica) e al `costo_max` delle strade, che sono giuste segnalazioni
  di "non confrontato";
- **falsi allarmi**: le date delle strade, perché l'avviso scrive "10
  Novembre" senza l'anno (si toglie confrontando anche giorno e mese);
  l'apertura di Cultura e Sport, che non è nella proroga (si toglie
  cercando le date in tutti i documenti insieme);
- **non preso**: E3 delle risorse genetiche: 112.500 c'è nell'avviso,
  ma solo per il settore C. Lo prenderebbe solo la regola 3.
- **fuori portata**: E1 (testo di una condizione) e l'atto di Punti
  Digitale (il numero del decreto non è nel testo, sta nel registro). Per
  l'atto basta un confronto tra `riferimento_atto` e gli atti del registro
  dello stesso bando; per le condizioni serve una lettura.

Valutazione: con le regole 1, 2 e 4 il controllo è meccanico, costa
poco e avrebbe preso 3 degli errori numerici su 4; la regola 3 è
euristica e va provata prima di fidarsene. Dove metterlo: uno script di
`scripts/diagnostica/` che scrive un rapporto, lanciato da
`estrai_bando`/`estrai_nuovi` e dagli script di correzione, non un test
(i test usano il database in memoria e non i PDF).

### 3c. Cosa scrivere nella risposta quando il dato viene dalla pagina

Oggi `fonte_bando` scrive "Portale bandi Regione Toscana, <atto> (dati
estratti il <data>)": non dice che il valore è della pagina, né che c'è
un avviso. Proposta, per i bandi con l'avviso in archivio e non ancora
confrontati, nella riga dei DATI e quindi nella fonte che l'utente vede:

> Importi e date di questo bando vengono dalla pagina del bando (dati
> estratti il 11/11/2026). L'avviso è in archivio, ma questi valori non
> sono stati confrontati con l'avviso: prima di decidere, controllali
> nell'avviso.

Dopo il confronto: "confrontati con l'avviso il 03/12/2026". Per un
valore svuotato (K3-K5): "l'importo dipende dall'azione: vedi i
beneficiari o l'avviso". Il segno "confrontato il" va tenuto per bando in
una colonna o nel registro, scritto dal controllo della parte 3b.

Attenzione: cambiare il testo dei DATI cambia quello che il modello
legge. Non tocca `ISTRUZIONI`, ma è un cambiamento del contesto e va
misurato come gli altri, prima di metterlo nell'app.

### 3d. I bandi senza avviso (101)

Si può stimare, con il codice e senza avvisi:
- **valori unici dove la pagina ne ha più di uno**: cercare nelle pagine
  salvate (57 bandi) le tabelle e i "massimo"/"minimo" ripetuti, e
  confrontarli con `contributo_min` e `contributo_max`. È la causa di 3
  dei 5 errori che cambiano una risposta;
- **date ricavate da una regola**: le `scadenza_nota` che contengono
  "giorno", "festivo", "dalla pubblicazione" si ricalcolano tutte;
- **atti non aggiornati**: per le 51 pagine della Regione, confrontare
  `riferimento_atto` con i decreti elencati nella pagina salvata.

Non si può stimare: le contraddizioni tra pagina e avviso (servono gli
avvisi), le condizioni scritte diversamente ("inferiore" e "minore o
pari"), i valori presi da un atto richiamato. La frequenza osservata qui
(5 errori che cambiano una risposta in 4 bandi su 12; 6 D su 228 valori)
non si trasferisce: i 12 bandi sono quasi tutti per enti locali e 8 della
Regione Toscana; i 48 di Incentivi Italia vengono da un catalogo a campi
fissi, con un altro tipo di errore (zeri al posto dei vuoti, ricognizione
parte 3a).

## Una soluzione forse migliore, da valutare

1. **Fare subito le due correzioni degli apistici, il resto con la
   scheda.** Gli apistici chiudono il 04/12: K4 e K5 servono oggi o non
   servono più. Le altre correzioni (e le integrazioni) sono la
   "scheda a mano dei 12 bandi con l'avviso" già proposta
   (`docs/ricognizione-voci-bandi.md`, parte 4d, punto 1): farle come
   righe di quella scheda, con provenienza, documento, punto e frase,
   invece che come correzioni sparse ai CSV di oggi, evita di rifarle
   quando arriva lo schema.
2. **Una colonna per il valore e una per la parte.** Tre dei cinque errori
   vengono da un campo con un valore solo. Una tabella `importi_bando`
   (bando, parte o azione, minimo, massimo, percentuale, frase, documento,
   punto) li risolve tutti, e `formatta_bando` può scrivere "B3: da 1.800
   a 4.500 euro" senza modello. Va con la decisione sullo schema.
3. **La regola sulle domande frequenti nel codice.** Il taglio fatto oggi
   è uno script usa e getta. Una funzione unica che restituisce le pagine
   di Cultura e Sport senza la sezione, usata da chi legge le pagine
   salvate, rende la regola difficile da violare per sbaglio. Le stesse
   domande frequenti stanno anche in due file a parte,
   `..\dati-grezzi\manuali\2026-11-24\faq_cultura-missione-comune-2026.txt`
   e `faq_sport-missione-comune-2026.txt` (non aperti oggi): la regola deve
   nominarli.
