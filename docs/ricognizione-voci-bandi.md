# Ricognizione delle voci ricorrenti nei bandi (03/12/2026)

Scopo: trovare le voci che i bandi ripetono e quelle facoltative, per
decidere uno schema unico della scheda del bando (passo 22) e delle
risposte, con la provenienza di ogni valore. Idea di chi mantiene il
progetto del 03/12/2026: analizzare tutti i bandi in archivio, non solo
quelli con il PDF; uno schema solo, pochi campi utili. Questo documento
è una **proposta da decidere**: non si costruisce niente.

Fatta da Claude Code il 03/12/2026, in sola lettura: nessun modello di
linguaggio, nessuna rete, nessun Chroma, nessun Postgres. Le pagine sono
lette dalle copie già salvate in `..\dati-grezzi\`. Le classificazioni
sono fatte con regole sui titoli e con la lettura a mano dei passi; sono
da verificare a mano prima di usarle come dato.

## Metodo

**Avvisi.** I 17 PDF con `uso` "frammenti" di
`data/processed/documenti_bandi.csv` (12 bandi), letti con pypdf e
puliti con `pulisci_avviso` di `src/ingestion/avvisi.py`, cioè come nel
caricamento (righe ripetute tolte, contatti mascherati). Per ogni
avviso l'indice dei titoli è stato ricavato con espressioni regolari
("Art. N", "N. Titolo", "N.M Titolo", righe in maiuscolo), poi letto a
mano; i titoli veri sono stati ricopiati a mano, per bando. I quattro
avvisi degli apistici contano come un bando, così come avviso e proroga
di Cultura e di Sport.

**Pagine.** Le copie HTML in `..\dati-grezzi\scansioni\`,
`..\dati-grezzi\avvisi\<data>\pagine\` e `..\dati-grezzi\manuali\`,
collegate al bando con l'indirizzo che la pagina dichiara (`link
rel="canonical"` o `og:url`) o con il nome del file uguale all'`id`; in
più il testo salvato nei JSON di `..\dati-grezzi\estrazioni\`. Testo con
`a_testo` e `ritaglia` di `src/estrazione/pagina.py`. Le "etichette"
sono i titoli h2-h5, i grassetti e le righe che finiscono con i due
punti, di al più 9 parole; sono tolte le righe di modello del sito
(presenti in almeno metà delle pagine della stessa fonte) e i menu.

**Raggruppamento per significato.** Una tabella di espressioni sui titoli
porta ogni titolo a una o più voci (per esempio "Destinatari",
"Soggetti ammissibili", "A chi si rivolge", "Chi e per cosa" →
beneficiari). Per gli avvisi, le voci trattate senza un titolo proprio
sono segnate a mano dopo la lettura del passo (colonna "solo nel testo").

**Confronto pagina e avviso** (parte 2): lettura a mano delle 12 pagine
e dei passi corrispondenti degli avvisi.

**CSV** (parte 3): conteggi su `data/processed/`, solo le righe con
`natura` = "bando" (113 su 116).

Gli script usati stanno nella cartella temporanea della sessione e non
sono salvati: non servono a rifare la misura, che è descrittiva.

## Limiti

- **12 bandi con l'avviso**, 8 della Regione Toscana e 4 nazionali
  (Istituto per il Credito Sportivo e Culturale, Ministero della Cultura,
  Ministero delle Infrastrutture), quasi tutti per enti locali. I modelli
  di testo distinti sono meno di 12: Cultura e Sport hanno lo stesso
  avviso, i quattro apistici lo stesso schema, i due Pmi quasi lo stesso.
- **Pagine salvate per 57 bandi su 113**; per 48 bandi di Incentivi Italia
  c'è solo la riga del catalogo, che è una scheda a campi fissi e non una
  pagina.
- Il conteggio sulle pagine conta le voci **con un'etichetta**: sottostima
  il contenuto scritto senza titolo, e ha ancora rumore (esempi nella
  tabella 1c: "rendicontazione di sostenibilità" è un menu, "documentazione
  fotografica" è un requisito e non una sezione). I numeri delle pagine
  vanno letti come ordine di grandezza; quelli degli avvisi sono stati
  controllati a mano.
- Nessun insieme di prova è stato usato per scegliere qualcosa.
- **Due fatti da dichiarare.** (1) Per il confronto della parte 2 è stata
  letta la pagina salvata di Cultura Missione Comune 2026, che contiene in
  fondo la sezione pubblica delle domande frequenti: è la fonte delle 44
  domande della fermata 4, tra cui le 24 chiuse. L'uscita ne ha mostrato
  le prime righe (le domande frequenti di Cultura, non quelle di Sport).
  Non sono state usate in nessun conteggio né in nessuna scelta di questo
  documento. Vale per chiunque lavori sulle pagine: le domande chiuse sono
  dentro due pagine salvate, ed è da tenerne conto nella regola dei lotti.
  (2) La lettura delle 20 domande già lanciate della fermata 4, dalle
  registrazioni in `..\dati-grezzi\prova\19e\fermata-4\registrazioni\`, è
  stata negata dal permesso della sessione e non è stata fatta: la parte
  3 usa solo quello che i documenti del repository già dicono.

## Parte 1. Le voci

### 1a. Avvisi: gli indici

| Bando | Documento | Titoli | Livelli |
|---|---|---|---|
| Bando 2026 Pmi, finanziamenti fino a 50 mila euro | testo consolidato, decreto 13512/2026, all. 1 (51 pp.) | "N. Titolo", 25 sezioni, con sommario | N / N.M con titolo / lettere |
| Bando 2026 Pmi, EU-Blending | decreto 9506/2026, all. 1 (50 pp.) | come sopra, 25 sezioni | come sopra |
| Rete dei Punti Digitale Facile | decreto 25205/2026, all. A, testo corretto (21 pp.) | "Art. N Titolo", 19 articoli (15.a e 15.b) | Art. / commi numerati / lettere |
| Progettualità sui dati, bando 2026 | decreto 22706/2026, all. A (34 pp.) | "Art. N Titolo", 17 articoli, più acronimi e definizioni in testa | Art. / commi / lettere |
| Risorse genetiche agrarie (SRA16-ACA16.B) | testo coordinato (61 pp.) | "N. Titolo", 24 sezioni, con sommario | N / N.M con titolo / lettere / tabelle dei punteggi PR01-PR10 |
| Cultura Missione Comune 2026 | avviso (18 pp.) e avviso di proroga (1 p.) | "N. TITOLO", 19 sezioni, con sommario | N / N.M senza titolo (commi) / lettere |
| Sport Missione Comune 2026 | avviso (17 pp.) e proroga (1 p.) | identico a Cultura | identico |
| Fondo nazionale rievocazione storica | DM 75/2025 (6 pp.) | "Art. N" con il titolo tra parentesi sulla riga dopo, 6 articoli, premesse "VISTO" | Art. / commi |
| Fondo investimenti stradali piccoli Comuni | avviso (3 pp.) | nessun titolo | paragrafi e una tabella |
| Bando parcheggi 2026 | decreto 18191/2026, all. A (6 pp.) | "Art. N" con il titolo sulla riga dopo, 16 articoli | Art. / commi / lettere; criteri a punti numerati 1-9 dentro l'art. 7 |
| Educazione musicale di base 2026 | decreto 24161/2026, all. A (8 pp.) | "N. Titolo", 11 sezioni | N / N.M con titolo / elenco numerato delle spese |
| Investimenti aziende apistiche | decreto 14025/2026, all. A1, A3, A4, A5 (13-14 pp.) | "N TITOLO", 8 sezioni, uguali nei quattro | N / N.M con titolo / tabelle dei massimali |

Indice completo, per bando, dei titoli raggruppati: tabella 1c,
colonna "titoli".

### 1b. Pagine: quante ce ne sono

| Fonte | Bandi | Con pagina salvata | Senza |
|---|---|---|---|
| Portale bandi Regione Toscana | 56 | 51 (50 HTML, 1 solo testo in `estrazioni`) | 5 |
| Incentivi Italia (catalogo) | 49 | 1 | 48 |
| GAL MontagnAppennino | 2 | 0 | 2 |
| Istituto per il Credito Sportivo e Culturale | 2 | 2 | 0 |
| Sviluppo Toscana | 2 | 1 (solo testo in `estrazioni`) | 1 |
| Ministero della Cultura, DG Spettacolo | 1 | 1 | 0 |
| Ministero delle Infrastrutture | 1 | 1 | 0 |
| **Totale** | **113** | **57** | **56** |

Senza pagina, oltre ai 48 di Incentivi Italia: aso1 e srd-14 (GAL),
fondo di garanzia energie rinnovabili, contributo ai proprietari di
animali d'affezione, orientamento universitario 2018, rievocazione
storica 2025, Toscanaincontemporanea 2026, neve spese di funzionamento
2026. Le etichette sono state contate sulle 56 pagine con testo
collegato dal programma (il testo di premi imboschimenti è senza `id`
nel JSON ed è stato collegato a mano per indirizzo, non contato).

Forma delle pagine, per fonte:
- **Regione Toscana** (50 HTML): una testata fissa ("Stato" in 50,
  "Data di scadenza presentazione domande" in 37, "Data di pubblicazione
  bando su Burt" in 37, "Numero e parte del Burt" in 31, "Organismo
  emittente" in 33, "Aggiornato al" in 29), schede "Indice delle pagine"
  in 12, poi un corpo con titoli in grassetto di un modello ricorrente:
  "Finalità del bando", "Destinatari / Beneficiari del bando", "Tipo di
  agevolazione", "Dotazione finanziaria", "Scadenza e presentazione della
  domanda", "Per conoscere tutti i dettagli necessari…" (18 pagine: è il
  rimando esplicito all'avviso), "Per saperne di più" (contatti), un
  elenco di link agli atti e agli allegati (31).
- **Istituto per il Credito Sportivo** (Cultura e Sport): sezioni fisse
  "Generali", "Durata", "Chi e per cosa", "Scadenze", "Mutui di durata
  superiore", "Condizioni d'ammissione", "Contributo massimo", "Tasso di
  interesse massimo agevolabile", "Condizioni Contributo",
  "Documentazione", domande frequenti.
- **Ministeri** (rievocazione, strade): una notizia con date, piattaforma
  e il PDF allegato; nessuna sezione.
- **La sola pagina di Incentivi Italia** (incentivi-8659, sito del
  ministero): "Cos'è", "A chi si rivolge", "Le risorse disponibili", "Le
  agevolazioni", "Piani di spesa ammissibili", "Procedure di accesso",
  "Concessione", "Erogazione", "Normativa", "Variazioni".
- **Catalogo Incentivi Italia** (48 bandi senza pagina): campi fissi,
  tra cui `Forma_agevolazione`, `Tipologia_Soggetto`,
  `Dimensione_beneficiari`, `Costi_Ammessi`, `Spesa_Ammessa_Min/Max`,
  `Agevolazione_Concedibile_Min/Max`, `Stanziamento_incentivo`,
  `Codici_ATECO`, `Cumulabilita` (riempimento nella parte 3).

### 1c. Le voci ricorrenti

Avvisi su 12 bandi (con un titolo proprio + solo nel testo); pagine su
56, solo dove c'è un'etichetta.

| Voce | Avvisi | Pagine | Titoli (esempi) | Forma |
|---|---|---|---|---|
| Beneficiari | 12 (10+2) | 44 | Destinatari; Soggetti ammissibili; Soggetti beneficiari; Beneficiari/Richiedenti; pagine: Destinatari / Beneficiari del bando, A chi si rivolge, Chi e per cosa | elenco chiuso per forma in 9 bandi (ricognizione del 02/12); rimando in 2 (apistici: "punto 2 degli allegati"; Pmi: allegato I del Reg. UE 651/2014) |
| Requisiti di ammissibilità | 11 (9+2) | 14 | Requisiti; Dettaglio requisiti; Requisiti di accesso e condizioni di ammissibilità; Caratteristiche dei progetti ammessi; pagine: Condizioni d'ammissione, Requisiti di partecipazione | elenco di condizioni, spesso con rimandi (atti, codici, iscrizioni, classificazioni) |
| Cosa si finanzia (interventi, attività, progetti) | 12 (8+4) | 21 | Interventi ammessi a contributo; Interventi finanziabili; Tipologie di interventi ammissibili; Investimenti ammissibili; Azioni mirate…; pagine: Interventi ammissibili, Progetti ammissibili | elenco chiuso per forma (Punti Digitale 7 attività, progettualità dati 5 attività a-e, risorse genetiche settori A-C); con esempi (Cultura: "a titolo esemplificativo e non esaustivo"); allegato (Pmi, all. 1A) |
| Spese ammissibili ed escluse | 11 (8+3) | 11 | Spese ammissibili; Spesa ammissibile al FESR; Durata dei progetti e spese ammissibili; Spese non ammissibili | elenco chiuso con massimali per voce (apistici, 21-40 voci); elenco chiuso (risorse genetiche, 7 categorie); con esempi ("ecc.", Cultura e Sport); rimando (spese non ammissibili degli apistici: Reg. UE 2022/126, all. II) |
| Dotazione | 11 (10+1) | 30 | Dotazione finanziaria; Risorse disponibili; Risorse finanziarie | importo; tabella per azione (apistici), per settore (risorse genetiche), per regione (strade), per annualità (parcheggi) |
| Forma e misura dell'aiuto (tipo, percentuale, minimo, massimo) | 11 (6+5) | 28 | Forma e intensità dell'agevolazione; Massimali di investimento; Caratteristiche dell'agevolazione; Percentuali di sostegno; Modalità di finanziamento; pagine: Tipo di agevolazione, Contributo massimo | importo, percentuale (60% apistici, 80% educazione musicale, 100% risorse genetiche, abbattimento totale degli interessi Cultura e Sport), somma forfettaria (progettualità dati, 56.000 euro), tabella per fascia di ente (Cultura e Sport) o per azione (apistici) |
| Scadenza e modalità di presentazione | 12 (11+1) | 46, più la testata in 37 | Termini e modalità di presentazione; Scadenza per la presentazione; Procedimento e moduli organizzativi…; pagine: Scadenza e presentazione della domanda, Come partecipare | data; regola (sportello con chiusura per esaurimento, 270 giorni dalla pubblicazione; 31 gennaio di ogni anno; proroga condizionata alle risorse rimaste); piattaforma |
| Documenti da allegare | 12 (2+10) | 14 | Documenti da presentare; Documentazione a corredo della domanda; quasi sempre dentro la presentazione | elenco chiuso con i modelli allegati; rimando (strade: art. 5 del decreto 72/2025) |
| Selezione: criteri, punteggi, graduatoria o sportello | 12 (11+1) | 17 | Selezione dei progetti, valutazione e ammissione; Criteri di selezione; Valutazione delle domande; Procedura e criteri di riparto | tabella a punti (parcheggi, risorse genetiche, apistici, Punti Digitale); regola (sportello, riparto); rimando (strade) |
| Finalità e oggetto | 12 (11+1) | 35 | Finalità; Oggetto dell'avviso; Premessa e finalità; pagine: Finalità del bando | frase |
| Erogazione e rendicontazione | 11 | 8 | Modalità di erogazione; Rendicontazione ed erogazione; Domande di pagamento a saldo | frase, scadenze, percentuali di anticipo |
| Controlli, revoche, sanzioni | 11 | 3 | Verifiche e controlli; Revoca; Decadenza; Controlli, revoche e sanzioni; Riduzioni e revoche | frase, elenco di casi |
| Obblighi e vincoli del beneficiario | 10 (8+2) | rumore | Obblighi del beneficiario; Impegni e obblighi; Contratto di mutuo | elenco |
| Responsabile e contatti | 10 | 34 | Responsabile del procedimento; Ulteriori informazioni; pagine: Per saperne di più | frase (con dati di persone: vedi parte 4) |
| Trattamento dei dati personali | 10 | 0 | Informativa…; Trattamento dei dati personali | testo fisso |
| Riferimenti normativi | 9 (7+2) | 1 | Riferimenti normativi; Altre norme di riferimento; premesse "VISTO" | rimando |
| Varianti, variazioni, proroghe | 8 | 11 (avvisi di proroga e modifica) | Variazioni; Varianti; Variazioni ed economie; Modifiche dell'Avviso | frase; atto nuovo |
| Cumulo | 8 (3+5) | 0 | Cumulo dell'agevolazione; Cumulo | frase; divieto dentro i requisiti (parcheggi, art. 4) |

### 1d. Voci facoltative

Presenti in pochi bandi (avvisi):
- definizioni o glossario: 5 (i due Pmi, progettualità dati, risorse
  genetiche, Punti Digitale);
- durata e termini di realizzazione con titolo proprio: 6 (Pmi 2,
  progettualità dati, risorse genetiche, Cultura, Sport);
- regime di aiuto (aiuti di Stato, de minimis): 5 (Pmi 2 e risorse
  genetiche nel testo o con titolo; Cultura e Sport con il questionario
  allegato);
- pubblicità e trasparenza: 5; cause di esclusione con titolo proprio: 4
  (Cultura, Sport, educazione musicale; strade nel testo);
- controversie, reclami, riesame: 4 (Pmi 2, Punti Digitale, apistici);
- rinuncia: 3 (Pmi 2, apistici); monitoraggio, soccorso istruttorio: 2
  (Pmi);
- una volta sola: demarcazione con altri interventi e tempistica delle
  fasi (risorse genetiche), localizzazione degli interventi (risorse
  genetiche), risultati di progetto con indicatori (progettualità dati),
  contratto di mutuo (parcheggi), economie (Cultura e Sport, stesso
  testo).
Nelle pagine: domande frequenti (9 pagine), webinar (educazione musicale),
elenchi di banche e garanti autorizzati (Pmi), elenco dei punti già
attivi (Punti Digitale).

### 1e. Voci che il bando cita ma non contiene

| Rimando | Bandi | Casi |
|---|---|---|
| Moduli e allegati dell'avviso | 8 | Pmi 2, Punti Digitale, progettualità dati, risorse genetiche, Cultura, Sport, educazione musicale. In archivio come `solo_registro` solo 6 file (Pmi: all. 1B, 4, 5; Cultura: all. D; Sport: all. B e D); nessuno nei frammenti |
| Atto che contiene regole necessarie per rispondere | 8 | strade (decreto 72/2025: criteri della graduatoria e contenuto dell'istanza, art. 5); Cultura e Sport (Regolamento del Fondo, all. B: "Il Contributo è concesso ai sensi del Regolamento"); apistici (DGR 649/2026 all. A, punti 5.2-5.3; tipologie di beneficiari nell'all. II del DM 614768/2022; spese non ammissibili nell'all. II del Reg. UE 2022/126); educazione musicale (DGR 53/2024: criteri e tetto dell'80%); progettualità dati (criteri di selezione FESR e metodologia dei costi forfettari, allegati); Pmi 2 (definizione di PMI nell'all. I del Reg. UE 651/2014; settori nella DGR 704/2025) |
| Elenchi e repertori esterni | 5 | codici ATECO ammessi e codici NACE esclusi (Pmi 2; l'elenco ATECO è l'all. 4, 236 pagine, solo nel registro); Repertori regionali della LR 64/2004 e Anagrafe nazionale della L. 194/2015, elenco dei Coltivatori custodi (risorse genetiche); RUNTS (Punti Digitale); elenco degli operatori biologici e iscrizione alla CCIAA come apicoltore, come criteri (apistici) |
| Classificazioni dei comuni e dei territori | 9 | Toscana diffusa in 5 (parcheggi: 7 punti; educazione musicale: 20% del riparto; risorse genetiche: priorità; apistici: criterio; Punti Digitale: finalità); aree interne di categoria D, E, F della DCR 10/2025 (Punti Digitale, 5 punti); zone svantaggiate dell'art. 32 del Reg. UE 1305/2013 e aree alluvionate (apistici); comuni con PAC per la qualità dell'aria, DGR 228/2023 (parcheggi, punteggio); popolazione in 5 (strade: soglia di 5.000 abitanti ISTAT al 31/12/2024; parcheggi: pari merito per abitanti ISTAT; Punti Digitale: priorità per popolazione ISTAT al 1/1/2026; Cultura e Sport: fasce di 5.000 e 100.000 abitanti e capoluogo, senza fonte del dato); beneficiari delle annualità precedenti (strade 2023-2025; progettualità dati, avviso del 2024); risultato di amministrazione dal rendiconto (strade, graduatoria) |

Tutti e 12 rimandano a leggi e atti; la tabella conta solo i rimandi
senza i quali una domanda frequente non ha risposta nel testo.

### 1f. Cosa cambia tra le fonti e i tipi di bando

- **Comuni a tutte le fonti e a tutti i tipi**: beneficiari, finalità,
  scadenza e presentazione. Dotazione e misura dell'aiuto quasi sempre.
- **Tipiche di un ente**: la testata fissa e "Tipo di agevolazione" della
  Regione Toscana; le sezioni sul mutuo (durata, tasso, fasce di ente)
  dell'Istituto per il Credito Sportivo; nessuna sezione nelle notizie dei
  ministeri; i campi fissi del catalogo Incentivi Italia.
- **Tipiche di un tipo di bando.** Per le imprese (Pmi): requisiti
  lunghi, codici ATECO, regime di aiuto, rinuncia, monitoraggio, riesame.
  Per gli enti locali (parcheggi, strade, Cultura, Sport, progettualità
  dati): mutuo, CUP, livello di progettazione, popolazione, beneficiari
  degli anni precedenti, risultato di amministrazione. Per l'agricoltura
  (FEASR e FEAGA: risorse genetiche, apistici): fascicolo aziendale e DUA
  su ARTEA, criteri di priorità a tabella, domanda di sostegno e domanda
  di pagamento separate, controlli in loco, massimali per voce di spesa.

## Parte 2. Quanto ci si può fidare della pagina

C completa, P parziale, R la pagina rimanda all'avviso o a un allegato,
— non la riporta, D dice una cosa diversa.

| Bando | Benef. | Requisiti | Cosa si finanzia | Spese | Dotazione | Aiuto | Scadenza | Modalità | Documenti | Selezione |
|---|---|---|---|---|---|---|---|---|---|---|
| Pmi fino a 50 mila | C (D nel sommario) | P | R | — | — | P | C | P | R | P |
| Pmi EU-Blending | C | P | R | — | — | P | C | P | R | P |
| Punti Digitale Facile | C | P | C | P | C | C | C | C | R | P |
| Progettualità sui dati | C | P | P | — | C | — | C | C | R | R |
| Risorse genetiche | C | P | C | C | C | C | C | C | — | P |
| Cultura Missione Comune | C | P | P | P | C | P | C | C | R | P |
| Sport Missione Comune | C | P | P | P | C | P | C | C | R | P |
| Fondo rievocazione storica | — | — | — | — | — | — | C | C | — | — |
| Fondo strade piccoli Comuni | C | D | P | — | C | P | C | C | — | — |
| Parcheggi | P | C | — | — | C | — | C | C | — | — |
| Educazione musicale | P | — | — | — | — | — | C | C | C | — |
| Apistici | R | R | C | R | C | C | C | C | — | — |
| **Completa** | **8** | **1** | **3** | **1** | **8** | **3** | **12** | **10** | **1** | **0** |

**Differenze trovate: 7**, su 12 bandi.
- Contraddizioni vere, 2:
  - fondo strade: l'avviso ammette gli enti con un finanziamento "minore
    o pari al 50%" di quello richiesto, la pagina "inferiore al 50%";
  - Pmi fino a 50 mila: il sommario della pagina dice "articolato in tre
    linee (A, A1 e B)", l'avviso consolidato e il corpo della stessa
    pagina dicono A1, A2 e B.
- Valori solo nella pagina, che l'avviso non contiene, 2 (stesso bando):
  - fondo strade: "fino a 150.000 euro" per intervento, che è anche il
    `costo_max` del bando in `bandi.csv`;
  - fondo strade: la condizione "che non abbiano già avviato le procedure
    di affidamento dei lavori".
  Tutti e due vengono probabilmente dal decreto 72/2025, che l'avviso
  richiama e che non è in archivio: non verificabili con quello che c'è.
- Etichette sbagliate o ambigue, 3:
  - apistici: la tabella della dotazione nella pagina ha la colonna
    intitolata "Contributo minimo"; i valori (40.000, 85.000, 140.000,
    170.000) sono quelli della dotazione dell'avviso;
  - Punti Digitale: il file del preventivo si chiama "Tasso forfettario
    fino al 40%", l'avviso fissa la quota forfettaria al 20% (il 40% è il
    tetto del Reg. UE 2021/1060, art. 56);
  - risorse genetiche: "Associazione Temporanea di Scopo (APS)" nella
    pagina, "(ATS)" nell'avviso.

Valori della pagina più nuovi dell'avviso, senza contraddizione: Cultura
e Sport danno la scadenza dopo la proroga (05/12/2026), che sta
nell'avviso di proroga in archivio; educazione musicale (apertura il
5/11) e rievocazione (apertura il 3/11, piattaforma DOS-Cultura) danno
date che l'avviso non contiene.

Omissioni che contano: la pagina dei parcheggi non dice il contributo
massimo di 2 milioni per CUP; quella della progettualità dati non dice
la somma forfettaria né il massimo di 56.000 euro, e non riporta il
requisito dell'art. 3, comma 6 (chi ha avuto il contributo del 2024 deve
aver concluso il progetto); Cultura e Sport non riportano il tetto di un
terzo del plafond per regione (punto 6.4).

**Cosa si può prendere dalla pagina con poco rischio**: scadenza e
apertura (12 su 12, a volte più aggiornate dell'avviso), modalità e
piattaforma (10 su 12), dotazione (8 complete, nessuna diversa),
beneficiari al livello dei tipi (8 complete), finalità.
**Solo dall'avviso**: requisiti (1 completa, 1 diversa), spese (1),
misura dell'aiuto (3), criteri di selezione (0), documenti (1), cosa si
finanzia (3).

**Limite**: 12 bandi, 8 dello stesso portale regionale; per le altre
fonti (ministeri, GAL, comuni) la pagina può essere molto diversa, e
nelle notizie dei ministeri contiene quasi solo le date.

## Parte 3. Confronto con quello che il progetto ha già

### 3a. Nei CSV

Riempimento sui 113 bandi (fra parentesi: altre fonti su 64, Incentivi
Italia su 49). "Da dove" è la fonte del valore; "fonte accanto" dice se
il CSV conserva la frase.

| Voce | Colonna o tabella | Riempimento | Da dove | Fonte accanto |
|---|---|---|---|---|
| Beneficiari | `bandi.beneficiari` (testo); `beneficiari_bando` (12 tipi chiusi) | 112 (63 + 49); 413 righe su 112 bandi | pagina (estrazione 226 righe), catalogo (178), a mano (8), regola "ammette_comuni" (1) | sì nella tabella (`frase` 413 su 413); `confidenza` vuota in 179 righe |
| Requisiti | nessuna; in parte `beneficiari_bando.condizioni` | 187 righe su 58 bandi | pagina | sì (la frase della riga) |
| Cosa si finanzia | `interventi_bando`, genere "intervento" | 47 bandi (0 di Incentivi Italia) | pagina | sì |
| Spese | `interventi_bando`, genere "spesa" | 23 bandi | pagina | sì |
| Dotazione | `bandi.dotazione` | 46 (46 + 0) | pagina | no (la prova è controllata nell'estrazione e non salvata nel CSV) |
| Misura dell'aiuto | `contributo_perc`, `contributo_min`, `contributo_max`, `costo_min`, `costo_max` | 19 (19 + 0), 23 (11 + 12), 75 (29 + 46), 18, 54 | pagina, catalogo | no |
| Forma dell'aiuto | nessuna (passo 10) | 0 | — | — |
| Scadenza | `scadenza`, `apertura`, `a_sportello`, `scadenza_nota`; `scadenze_bando` | 102, 103, 113, 105; 19 righe su 7 bandi | pagina, catalogo; righe a mano | no per le colonne; sì in `scadenze_bando` |
| Modalità di presentazione | nessuna (solo `url`) | 0 | — | — |
| Documenti da allegare | nessuna (`documenti_bandi` è il registro dei PDF, non l'elenco da allegare) | 0 | — | — |
| Selezione e punteggi | `premialita` (testo) | 11 | pagina | no |
| Cumulo | `cumulabilita`, `cumulabilita_frase` | 4 | pagina | sì |
| Territorio | `territorio` | 107 | pagina, catalogo | no |
| Atti | `riferimento_atto` | 64 (64 + 0) | pagina | no |
| Contatti | `contatti` | 46 | pagina, catalogo | no |
| Sospensioni | `sospensioni_bando` | 1 | a mano | sì |

**Nessun campo strutturato viene dall'avviso**: i 17 PDF stanno solo
nei frammenti del Chroma locale. Esempio dell'effetto: la progettualità
sui dati non ha `contributo_max`, mentre l'avviso dice 56.000 euro.

Il catalogo Incentivi Italia ha campi che il progetto non importa, per i
49 bandi in archivio: `Forma_agevolazione` 49 su 49 (31 "Contributo/Fondo
perduto", 10 "Agevolazione fiscale"), `Costi_Ammessi` 49,
`Stanziamento_incentivo` 49, `Codici_ATECO` 49, `Cumulabilita` 3.
`Spesa_Ammessa_Min` è "0.0" in 35 righe su 49: nel catalogo zero vale
spesso "non indicato".

### 3b. Voci, tipi di fatto ed elenco chiuso degli argomenti

Tipi di fatto: colonna `tipo_fatto` dei fogli dei fatti (otto, più
"definizione" in una riga del secondo foglio). Argomenti: `VOCI` di
`scripts/diagnostica/genera_contesti.py`. Corrispondenza già nel codice:
`VOCE_DEL_TIPO` di `scripts/diagnostica/misura_recupero_avvisi.py`.

| Voce | Tipo di fatto | Argomento del contesto |
|---|---|---|
| Beneficiari | chi può partecipare | chi può partecipare |
| Requisiti | chi può partecipare (insieme ai beneficiari) | chi può partecipare (forme vicine "requisiti di ammissibilità") |
| Cosa si finanzia | **nessuno** | **nessuno** (al più "premesse e finalità") |
| Spese | spesa ammessa o esclusa | spese ammesse o escluse |
| Dotazione | importo o massimale | dotazione e risorse |
| Misura dell'aiuto | importo o massimale; percentuale coperta o quota a carico | importi e massimali; percentuali di contributo |
| Forma dell'aiuto | **nessuno** | **nessuno** ("aiuti di Stato e regime di aiuto" è un'altra cosa) |
| Scadenza e presentazione | procedura | procedura e scadenze di presentazione |
| Documenti da allegare | procedura | documenti da allegare |
| Selezione | punteggio o criterio di valutazione | punteggi e criteri di valutazione; istruttoria e graduatoria |
| Erogazione e rendicontazione | nessuno (finisce in procedura o vincoli) | rendicontazione e pagamento |
| Obblighi, controlli, revoche | vincoli dopo il contributo e revoca | obblighi, vincoli e revoche; controlli e sanzioni |
| Cumulo | cumulo con altri contributi | cumulo con altri aiuti |
| Durata e termini di realizzazione | **nessuno** | **nessuno** |
| Varianti e proroghe | nessuno | varianti, proroghe e modifiche |
| Riferimenti normativi, definizioni, dati personali, contatti, regime di aiuto | definizione (solo una riga) | una voce ciascuno |
| Classificazioni del territorio, rimandi esterni | **nessuno** | **nessuno** |

Voci senza corrispondenza in nessuno dei due elenchi: **cosa si
finanzia**, forma dell'aiuto, durata e termini di realizzazione,
classificazioni del territorio. La prima è la più importante: è il "per
cosa" del disegno dell'app, ed è in tutti e 12 gli avvisi.

Doppioni e confini incerti:
- "chi può partecipare" tiene insieme beneficiari e requisiti, che in 9
  avvisi su 12 stanno in sezioni diverse;
- "importo o massimale" tiene insieme la dotazione del bando e il massimo
  per domanda, due numeri che si scambiano facilmente;
- "procedura" copre presentazione, documenti, istruttoria ed erogazione;
- tra gli argomenti, "obblighi, vincoli e revoche" e "controlli e
  sanzioni" si sovrappongono su revoche e sanzioni; "procedura e scadenze",
  "istruttoria e graduatoria" e "punteggi e criteri" si sovrappongono sulla
  graduatoria.

### 3c. Le voci chieste di più

Con il materiale che si può leggere senza aprire insiemi chiusi:
- **Metà di taratura dei fatti** (97 fatti, solo la colonna `tipo_fatto`
  delle righe di taratura): procedura 17, vincoli dopo il contributo e
  revoca 16, spesa ammessa o esclusa 15, punteggio o criterio 15, importo
  o massimale 14, chi può partecipare 10, percentuale 7, cumulo 2,
  definizione 1. **Limite**: i fatti li ha scritti un modello con queste
  categorie date; il conteggio dice come si è distribuito il modello, non
  cosa chiedono le persone.
- **Disegno dell'app** (22/11/2026, `docs/coda.md`): la scheda dice "a chi
  è rivolto, come si accede, cosa si ottiene", e non come si compila la
  domanda.
- **Venti domande sulle spese** (27/11/2026): un insieme intero dedicato
  alle spese ammissibili. Non aperto; si conta solo che esiste.
- **Fermata 4**: dai documenti, i tre errori riguardano una condizione
  sul tempo del mutuo che sta sotto "Oggetto dell'avviso" (n 1, punto 2.2
  dell'avviso di Cultura) e una conclusione su un'esclusione (n 13). Le 44
  domande frequenti non sono state lette (sopra, "Limiti").
- **Pagine**: 9 pagine hanno domande frequenti; sono la prova più diretta
  di cosa chiede chi presenta domanda, ma due di esse contengono
  l'insieme chiuso della fermata 4.

In sintesi, per quello che si può leggere: chi può partecipare e con
quali requisiti, cosa si finanzia e con quali spese, quanto si ottiene,
come e quando si presenta, come si viene scelti.

## Parte 4. Proposta, da decidere

### 4a. Lo schema

Ogni valore ha la stessa forma:

```
valore           il dato (testo, numero, data, voce di un elenco)
forma            frase | elenco chiuso per forma | elenco con esempi |
                 tabella | importo | percentuale | data | regola | rimando
provenienza      avviso | pagina | catalogo | a mano
documento        sha256 del PDF o indirizzo della pagina, data di lettura
punto            "Art. 4, comma 1", "6.3", "tabella della dotazione"
frase            il passo copiato, controllato nel testo pulito
stato            detto | non detto | rimanda a <atto o repertorio>
```

Regola di precedenza: se un valore c'è nell'avviso e nella pagina vale
l'avviso, e tra gli atti dell'avviso vale il più recente (proroghe,
testi consolidati); se la pagina dice una cosa diversa, il valore
dell'avviso resta e la differenza va in "Cosa va verificato"; un valore
solo della pagina resta con provenienza "pagina". Nessun valore
sostituisce l'altro senza traccia.

**Campi fissi (10)**, scelti perché presenti nella maggior parte degli
avvisi e chiesti:

| Campo | Avvisi / pagine | Forma | Provenienza ammessa | Già c'è | Da estrarre |
|---|---|---|---|---|---|
| 1. Beneficiari | 12 / 44 | elenco chiuso per forma o con esempi, tipi chiusi del progetto più la frase | avviso, pagina, catalogo | `beneficiari_bando` (112 bandi) | la provenienza "avviso" per i 12; il segno chiuso / con esempi |
| 2. Requisiti | 11 / 14 | elenco di frasi citate, ognuna con "rimanda a" se il dato è fuori dal bando | avviso; pagina solo con "da verificare" | in parte `condizioni` (58 bandi) | dagli avvisi |
| 3. Cosa si finanzia | 12 / 21 | elenco chiuso per forma o con esempi | avviso, pagina | `interventi_bando` (47) | il segno chiuso / con esempi; gli avvisi |
| 4. Spese ammissibili ed escluse | 11 / 11 | come sopra, con i massimali per voce quando ci sono | avviso | `interventi_bando` "spesa" (23) | dagli avvisi |
| 5. Forma dell'aiuto | 11 / 28 | elenco chiuso (fondo perduto, conto interessi, conto garanzia, prestito, agevolazione fiscale, somma forfettaria) | avviso, pagina, catalogo | niente; il catalogo per 49 | importazione dal catalogo; pagine della Regione ("Tipo di agevolazione") |
| 6. Misura dell'aiuto | 11 / 28 | percentuale, minimo, massimo per domanda, con la base (spesa, mutuo, fascia di ente, azione) | avviso; pagina con "da verificare" | `contributo_*`, `costo_*`, senza frase | la frase e la base del calcolo |
| 7. Dotazione | 11 / 30 | importo, o tabella con le righe (azione, settore, annualità) | avviso, pagina, catalogo | `dotazione` (46), senza frase | la frase; le tabelle |
| 8. Apertura e scadenza | 12 / 46 | data o regola (sportello, finestre, annuale, proroga condizionata) | avviso, pagina, a mano | `apertura`, `scadenza`, `a_sportello`, `scadenze_bando` | la frase per le colonne |
| 9. Come si presenta | 12 / 46 | frase: piattaforma, chi firma, elenco dei documenti da allegare | pagina, avviso | niente | dalle pagine (rischio basso) e dagli avvisi |
| 10. Come si viene scelti | 12 / 17 | regola chiusa (graduatoria, sportello, riparto, valutazione a soglia) più i criteri come frasi citate | avviso | `premialita` (11) | dagli avvisi |

**Campi facoltativi** (si riempiono se il bando li ha, altrimenti "non
detto"): cumulo; durata e termini di realizzazione; regime di aiuto;
rimandi esterni (tabella a sé, parte 1e: tipo di rimando, atto o
repertorio, se è in archivio); classificazioni del territorio richieste
(Toscana diffusa, aree interne, popolazione, zone svantaggiate), da
confrontare col profilo dell'ente; domande frequenti della pagina, come
link.

**Testo da citare, senza campo**: finalità, obblighi e vincoli,
erogazione e rendicontazione, controlli e revoche, varianti, riferimenti
normativi, definizioni, dati personali, pubblicità, controversie,
contatti.

### 4b. Lo schema della risposta

| Tipo di domanda | Il modello compila | Il codice controlla o risponde |
|---|---|---|
| Un valore (scadenza, importo, percentuale, dotazione) | niente, se il campo c'è | risponde dalla tabella con frase e punto; lo stato aperto o chiuso lo calcola dalla scadenza; campo vuoto → "Cosa non so" |
| "La voce X è tra gli ammessi?" (beneficiari, attività, spese) | niente, se l'elenco è chiuso per forma | elenco chiuso e voce presente → sì, con la frase; voce assente → "l'elenco dell'avviso non la comprende"; elenco con esempi → "non è tra gli esempi, l'avviso non la esclude"; rimando → "verificalo qui" |
| Requisito con dato esterno (Toscana diffusa, popolazione, aree interne) | niente | confronta col profilo dell'ente, se il dato c'è con fonte e data; altrimenti "il bando richiede questo requisito; non ho il dato per il tuo ente: verificalo qui" |
| Sì o no su una condizione (requisiti, esclusioni, tempi) | verdetto (sì, no, non detto), passo che decide copiato, frammento citato, cosa manca | il passo sta nel frammento citato, il frammento è del bando giusto, il passo contiene la parola chiave della domanda (variante del 02/12); se un controllo fallisce toglie il verdetto e lascia le citazioni |
| Elenco ("cosa posso comprare?") | niente, se il campo c'è; altrimenti le citazioni | elenca le voci del campo con la forma ("elenco chiuso", "esempi") |
| Come si fa (presentazione, documenti, procedura) | risposta con citazioni | verificatore come oggi |
| Significato di un termine | spiegazione dichiarata generale | la tiene separata dai dati del bando |

Il codice risponde senza modello per i campi 1, 3, 4 (quando chiusi), 5,
6, 7, 8 e per i requisiti territoriali con il profilo dell'ente. È il
"modello cita, codice conclude" della soluzione strutturale in coda.

### 4c. Taglio secondo la struttura (passo 24)

Cosa dicono gli indici:
- 11 avvisi su 12 hanno una catena di sezioni numerate con titolo; il
  dodicesimo (strade) è di 3 pagine senza titoli. Due stili: "Art. N"
  (Punti Digitale, progettualità dati, rievocazione, parcheggi; in due il
  titolo è sulla riga dopo) e "N. Titolo" (gli altri). Coerente con
  l'inventario del 25/11/2026 sui 25 PDF.
- Il secondo livello ha un titolo in 5 bandi (Pmi 2, risorse genetiche,
  educazione musicale, apistici): lì è un'unità naturale. In Cultura e
  Sport "N.M" è un comma senza titolo; negli "Art." i commi ripartono da
  1 in ogni articolo, e nei parcheggi anche i criteri a punti (1-9) dentro
  l'art. 7: il numero vale solo con il genitore.
- Quattro avvisi hanno un sommario in testa, con gli stessi titoli: va
  riconosciuto e non tagliato come sezione.
- I titoli si raggruppano per significato senza ambiguità per beneficiari,
  presentazione, dotazione, spese, selezione, controlli, dati personali:
  la categoria del pezzo si può dare dal titolo con una regola.
- **Ma il dato non sta sempre sotto il titolo atteso**: la condizione sul
  mutuo di n 1 sta in "Oggetto dell'avviso" (Cultura, 2.2); i beneficiari
  del DM 75 in "Finalità … e soggetti ammissibili"; quelli degli apistici
  in "Requisiti di accesso"; la misura dell'aiuto della progettualità dati
  in "Interventi finanziabili" (art. 4, commi 4-5); il divieto di cumulo
  dei parcheggi nei "Requisiti" (art. 4, comma 4). La categoria dal titolo
  dice dove la voce sta di solito, non che stia solo lì: serve a ordinare
  e a verificare, non a escludere.
- Ci sono sezioni con più voci nel titolo ("Risorse disponibili, plafond
  … e modalità di calcolo", "Progetti finanziabili e spese ammissibili",
  "Requisiti, condizioni di accesso, obblighi e impegni"): lì serve il
  secondo livello.
- Tabelle da tenere intere o per righe con l'intestazione: massimali per
  voce degli apistici (sezione 8), punteggi PR01-PR10 delle risorse
  genetiche, criteri dei parcheggi, riparto per regione delle strade,
  dotazione per azione.

### 4d. Ordine di lavoro

1. **Scheda a mano dei 12 bandi con l'avviso**, sui 10 campi fissi, con
   frase e punto, controllata dal codice (la frase deve stare nel testo
   pulito). Circa 120 valori, nessun modello. Rende subito: è la scheda
   dei bandi su cui l'app già risponde, ed è il riferimento con cui
   misurare ogni estrazione futura.
2. **Importare dal catalogo Incentivi Italia** `Forma_agevolazione` e
   `Costi_Ammessi`, con provenienza "catalogo", per i 49 bandi; poco
   lavoro, nessun modello. Lo `Stanziamento_incentivo` solo dopo aver
   controllato che sia la dotazione del bando e non dell'intera misura.
3. **Campo "forma dell'aiuto"** per tutti (passo 10): catalogo, "Tipo di
   agevolazione" delle pagine della Regione, avvisi.
4. **Tabella dei rimandi esterni**, partendo dalle classificazioni che
   valgono per più bandi (Toscana diffusa in 5, popolazione in 5); il
   profilo dei tre comuni ha già Toscana diffusa e aree interne, quindi
   il codice può rispondere per l'ente.
5. **Segno "chiuso per forma" o "con esempi"** sugli elenchi già in
   tabella (beneficiari, interventi, spese).
6. **Schema della risposta sì o no** (soluzione strutturale), dopo la
   decisione sulla versione 1 delle istruzioni.
7. **Da rimandare**: l'estrazione automatica dei campi dagli avvisi. Oggi
   gli avvisi sono 12; conviene farla quando l'archivio si allarga e sul
   taglio a livelli del passo 24, che dà la sezione a cui chiedere ogni
   campo. Lo stesso per le pagine delle fonti nuove: solo la Regione ha un
   modello di pagina stabile.

### 4e. Cosa non conviene fare

- Prendere dalla pagina requisiti, spese, misura dell'aiuto e criteri: la
  pagina è completa in 0-3 bandi su 12 per queste voci, e in un caso dice
  una cosa diversa.
- Un campo per ogni sezione: le voci trovate sono una trentina, ma solo
  una decina sta nella maggior parte dei bandi.
- Un attributo "tassativo": non compare in nessuno dei 17 avvisi
  (decisione del 02/12/2026).
- Fidarsi delle etichette della pagina per dare il tipo a un numero
  (apistici: "Contributo minimo" sopra la dotazione).
- Strutturare obblighi, controlli, revoche, dati personali: testo lungo e
  senza una forma da controllare; la citazione e il verificatore bastano.
- Usare il catalogo come se fosse l'avviso: è una scheda di terzi, con
  zeri al posto dei vuoti.
- Mettere nei campi i nomi delle persone di contatto che le pagine
  riportano: il repository è pubblico; i contatti restano uffici e
  indirizzi istituzionali.

Voci escluse dai campi fissi e perché (A: non nella maggior parte dei
bandi; B: non tra le cose chieste, per quello che si può leggere):
- cumulo: A nelle pagine (0 su 56) e B (2 fatti su 97) → facoltativo;
- durata e termini di realizzazione: A (6 su 12) → facoltativo;
- regime di aiuto: A (5 su 12) → facoltativo;
- obblighi e vincoli, controlli e revoche: presenti (10 e 11 su 12) e
  frequenti tra i fatti di taratura (16), ma quei fatti li ha scritti un
  modello e il disegno dell'app esclude "come si compila"; restano testo
  da citare. **Da decidere** da chi mantiene il progetto: è il caso più
  vicino al confine;
- erogazione e rendicontazione, varianti: B (la proroga entra nel campo 8);
- finalità: presente ovunque ma non chiesta come tale; serve all'ordine
  dei bandi (`testo_ricerca`), non a rispondere;
- riferimenti normativi, definizioni, dati personali, pubblicità,
  controversie, monitoraggio, rinuncia: A e B;
- contatti: B per la scheda, e il rischio dei dati personali;
- domande frequenti: A (9 pagine su 56).

## Una soluzione forse migliore, da valutare

**Schema come indice dei passi, con pochi valori.** Invece di estrarre il
contenuto di ogni campo, la scheda tiene per ogni voce il **punto
dell'avviso** dove è trattata (per esempio "requisiti: art. 4; punto
2.2"), ricavato dai titoli con una regola nel taglio del passo 24, e
solo per 5 campi (forma e misura dell'aiuto, dotazione, scadenza,
beneficiari) anche il valore. Così:
- il puntatore si controlla meccanicamente (il titolo c'è, il punto c'è),
  in 11 avvisi su 12;
- per i campi di testo la risposta cita il passo intero, che è più
  sicuro di un riassunto estratto;
- lo stesso indice serve al taglio, alla categoria del verificatore e alla
  scheda: passo 22 e passo 24 diventano un lavoro solo, come già proposto
  per il taglio a livelli il 25/11/2026;
- resta il limite visto sopra: il dato a volte sta sotto un altro titolo,
  quindi il puntatore dice "dove guardare prima", non "solo qui".

**Usare il vocabolario del catalogo nazionale per gli elenchi chiusi.**
`Forma_agevolazione` e `Tipologia_Soggetto` di Incentivi Italia sono
elenchi chiusi già riempiti per 49 bandi: adottarli (con una tabella di
corrispondenza verso i tipi di beneficiari del progetto) evita di
inventarne di nuovi e rende confrontabili le fonti.
