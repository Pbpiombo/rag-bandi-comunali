# Dove stanno gli avvisi dei bandi aperti senza PDF (10/12/2026)

Studio scritto **prima** di scaricare, con lo stesso metodo di
`docs/candidati-pdf-scaduti.md`, per i bandi ancora aperti che non hanno
l'avviso in archivio (il conteggio del 07/12/2026 è in quel documento,
sezione "Bandi aperti senza avviso (solo il conteggio)"). Consegna di chi
mantiene il progetto del 10/12/2026. In questo giro non si è scaricato
niente: nessuna rete, nessuna chiamata al modello, nessun database
aperto, nessun CSV modificato. La proposta di scarico in fondo va
approvata a parte.

**Aggiornamento del 10/12/2026:** il lotto 1 è stato scaricato (14 file
su 14) e sono stati letti i robots.txt dei siti nuovi. Esito nella
sezione "Esito dello scarico del lotto 1 (10/12/2026)", in fondo; il
dettaglio in `docs/piano-verso-la-demo.md`, sezione A.8.

## Da dove

- `data/processed/`: `bandi.csv`, `scadenze_bando.csv`,
  `beneficiari_bando.csv`, `documenti_bandi.csv`.
- Stato alla data del 10/12/2026 con la funzione del codice `scaduto`
  (`src/database/interrogazioni_bandi.py`), come il 07/12; esclusi i 3
  bandi con `natura = non_bando`. "Senza avviso" vuol dire: l'id non
  compare in nessuna riga di `documenti_bandi.csv` (colonna `id_bandi`).
- Pagine salvate cercate come fa
  `scripts/diagnostica/controlla_valore_prova.py`:
  `..\dati-grezzi\avvisi\*\pagine\<id>.html` e
  `..\dati-grezzi\scansioni\*\pagine\<nome_file(url)>.html`, più
  `..\dati-grezzi\manuali\*\pagine\`. Si usa la pagina più recente.
- Collegamenti ai PDF con `link_ai_documenti`
  (`src/estrazione/pdf_bando.py`), la stessa funzione dello scarico, e
  l'etichetta con `etichetta` dello stesso file. "Sembra l'avviso" è un
  giudizio sull'etichetta e sul nome del file (avviso, bando, testo del
  bando, «vai all'avviso»), non sul contenuto: nessun PDF è stato aperto.
- **Domande frequenti.** In ogni pagina si è cercata la prima
  occorrenza di "faq" o "frequent" (la stessa espressione di
  `SCHEMA_FAQ` in `controlla_valore_prova.py`); si sono usati solo i
  collegamenti **prima** di quel punto. Quelli dopo sono stati soltanto
  contati, non letti. Tre pagine hanno la parola: per due l'avviso sta
  prima del taglio (righe 14 e 35); la terza (riga 15) non ha nessun
  collegamento prima del taglio ed è **saltata**. Nessun file
  `faq_*.txt` è stato aperto; le pagine di Cultura e Sport Missione
  Comune non sono candidate (hanno l'avviso).
  (14/12/2026) Con il criterio del 14/12/2026 i bandi per cittadini e
  famiglie entrano; con la regola R2 la pagina della riga 15 ha 10
  collegamenti a documenti prima del taglio (prova in
  `..\dati-grezzi\censimento-ministeri\prova-faq-2026-12-14\`;
  `docs/censimento-fonti-ministeri.md`, sezione 7).
- **robots.txt** dalle copie salvate in `..\dati-grezzi\` (cartelle
  `robots\` di `avvisi\`, `scansioni\` e `manuali\`), letto senza rete
  con `urllib.robotparser` per dire se l'indirizzo del PDF è consentito.
  Siti con una copia: `www.regione.toscana.it` (24/11),
  `www301.regione.toscana.it` (19/11, "assente": il sito risponde con una
  pagina HTML al posto del robots.txt), `www.mimit.gov.it` e
  `www.mit.gov.it` (19/11), `spettacolo.cultura.gov.it` e
  `www.creditosportivo.it` (non servono qui).
- Esiti degli scarichi già fatti, da `richieste.csv` delle cartelle
  `..\dati-grezzi\avvisi\2026-11-19\` e `2026-11-20\`: su
  `www301.regione.toscana.it` 15 file su 15 con codice 200, su
  `www.regione.toscana.it` 1 su 1.
- Lo script del conteggio sta fuori dal repository, nella cartella
  temporanea della sessione; si rifà in pochi minuti con le funzioni
  qui sopra.

## Conteggi

| Conteggio | 07/12/2026 | 10/12/2026 |
|---|---|---|
| Bandi in archivio (`bandi.csv`) | 116 | 116 |
| di cui `natura = non_bando` | 3 | 3 |
| Bandi aperti (non scaduti) | 40 | 40 |
| Aperti senza nessun documento | 35 | **35** |
| di questi, con una scadenza | 26 | 26 |
| di questi, senza scadenza | 9 | 9 |
| con la pagina salvata in `..\dati-grezzi\` | | 27 (tutti della Regione, fonte `regione-toscana`) |
| senza pagina salvata | | 8 (tutti del catalogo Incentivi Italia) |

Il metodo ridà i 35 del 07/12; tra il 07 e il 10/12 nessuno dei 35 è
scaduto e nessun avviso è entrato.

**Esito per i 35:**

| Che cosa c'è nella pagina salvata | Bandi |
|---|---|
| Un PDF che sembra l'avviso (etichetta "avviso", "bando", "testo del bando") | **21** (righe 6-14, 16-21, 23, 24, 26, 27, 34, 35) |
| Un PDF probabile o solo in parte (criteri regionali di un bando europeo; decreto con "bando" nel nome) | 3 (righe 1, 3, 4) |
| PDF incerti (solo decreti o allegati senza etichetta) | 2 (righe 2, 5) |
| Pagina saltata per le domande frequenti | 1 (riga 15) |
| Nessuna pagina salvata | 8 (righe 22, 25, 28-33) |

Dei 21: 16 su `www301.regione.toscana.it`, 3 su `www.regione.toscana.it`,
2 su `arti.toscana.it` (robots.txt mai letto). Tre bandi (righe 8, 9 e
10) puntano allo stesso PDF, il Decreto 25139/2024, Allegato A; la riga
10 ha in più un avviso del 2026 (Decreto 20652/2026, Allegato A).
Quindi i 21 bandi corrispondono a **20 file**.

**Bandi per i comuni: nessuno.** Nessuno dei 35 ha tra i beneficiari
`comune` o `unione_comuni`. Tre hanno `altro_ente_pubblico` (i tre
partenariati europei di Horizon Europe, rivolti a enti di ricerca e
sanità): sono il gruppo A.

## Ordine

Prima i bandi per enti pubblici (gruppo A), poi gli altri per scadenza
dalla più lontana (gruppo B), poi quelli senza scadenza (gruppo C).
I bandi senza scadenza sono quasi tutti a sportello "fino a esaurimento
delle risorse": potrebbero valere più di quelli che chiudono a dicembre,
ma la data non si sa. Dove metterli è una decisione (sezione finale).
Nel gruppo B le righe 19-26 scadono entro il 31/12/2026: uno scarico
fatto dopo l'approvazione servirebbe a quei bandi per pochi giorni.

"Probabilità che lo scarico riesca": **alta** se il PDF è nella pagina
salvata, ha un'etichetta da avviso e sta su un sito dove gli scarichi
del 19/11 sono riusciti, con robots.txt assente o che consente;
**media** se il PDF c'è ma il sito non è mai stato letto, o se la pagina
va ancora scaricata da un sito con robots.txt consentito, o se il PDF è
solo in parte l'avviso; **bassa** se mancano pagina e robots.txt o se il
PDF è incerto; **esclusa** se una decisione già presa lo vieta. Le
pagine sono del 23-24/11: un collegamento può essere cambiato da allora.

## Le tabelle

### Gruppo A

| n | Titolo | id | Ente | Fonte (sito della pagina) | Scadenza | A chi è rivolto | Pagina salvata | PDF nella pagina salvata che sembra l'avviso | robots.txt annotato (sito del PDF) | Probabilità che lo scarico riesca |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Partenariato europeo sulle malattie rare ERDERA JTC 2027 | `partenariato-europeo-sulle-malattie-rare-erdera-jtc-2027` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-02-01 | altri enti pubblici, ricerca e formazione, terzo settore | scansioni/2026-11-24 | in parte: «criteri di ammissibilità», Decreto 25216/2026, Allegato A (il bando transnazionale non è nella pagina) | www301: robots.txt assente (19/11) | media |
| 2 | Partenariato europeo sulla Trasformazione dei sistemi sanitari e assistenziali -JTC 202… (titolo intero in `bandi.csv`) | `partenariato-europeo-sulla-trasformazione-dei-sistemi-044366` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-01-21 | altri enti pubblici, ricerca e formazione | scansioni/2026-11-24 | incerto: Decreto 25217/2026, Allegati A, B e C, senza un'etichetta che dica che cosa sono | www301: robots.txt assente (19/11) | bassa |
| 3 | Programma Horizon Europe: Bando transnazionale 2027 - Partenariato europeo per la medic… (titolo intero in `bandi.csv`) | `partenariato-europeo-per-la-medicina-personalizzata-jtc-2027` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-01-20 | altri enti pubblici, ricerca e formazione | scansioni/2026-11-23 | in parte: «criteri di ammissibilità», Decreto 22709/2026, Allegato A (il bando transnazionale non è nella pagina) | www301: robots.txt assente (19/11) | media |

### Gruppo B

| n | Titolo | id | Ente | Fonte (sito della pagina) | Scadenza | A chi è rivolto | Pagina salvata | PDF nella pagina salvata che sembra l'avviso | robots.txt annotato (sito del PDF) | Probabilità che lo scarico riesca |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | Incentivi ai datori di lavoro privati per l'occupazione dei disoccupati, annualità 2023… (titolo intero in `bandi.csv`) | `incentivi-ai-datori-di-lavoro-privati-per-l-occupazio-801298` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2028-01-10 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche, professionisti, terzo settore | scansioni/2026-11-23 | probabile: decreto Arti 1189/2025 (nel nome del file «bando arti contributi ai dato…») e decreto 848/2023 | www.regione: letto il 24/11, consentito | media |
| 5 | Formazione in agricoltura, zootecnica, silvicoltura e pesca per persone immigrate inser… (titolo intero in `bandi.csv`) | `formazione-agricoltura-persone-immigrate` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-12-31 | ricerca e formazione | scansioni/2026-11-23 | incerto: solo decreti di graduatoria e il decreto 4676/2025 senza allegato | www301: robots.txt assente (19/11) | bassa |
| 6 | Lavorare all'estero, borse di mobilità professionale: il bando 2023-2027 | `lavorare-all-estero-borse-di-mobilita-professionale-p-d78665` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-12-31 | cittadini e famiglie | scansioni/2026-11-23 | sì: «avviso pubblico …», Decreto 10659/2023, Allegato A | www301: robots.txt assente (19/11) | alta |
| 7 | Voucher formativi Just in Time per l’occupabilità 2.0: il bando 2025 | `voucher-formativi-just-in-time-per-l-occupabilita-2-0-dbdf71` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-12-31 | cittadini e famiglie | scansioni/2026-11-23 | sì: «Avviso pubblico 2025 …», Decreto 22299/2025, Allegato A | www301: robots.txt assente (19/11) | alta |
| 8 | Conciliazione vita-lavoro: contributi per lavoratrici e lavoratori indipendenti | `conciliazione-vita-lavoro-contributi-per-lavoratrici-3d10eb` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-10-31 | professionisti | scansioni/2026-11-23 | sì: «avviso pubblico …», Decreto 25139/2024, Allegato A (stesso file delle righe 9 e 10) | www301: robots.txt assente (19/11) | alta |
| 9 | Sostegno della conciliazione vita-lavoro: contributo per l'assunzione o per sostituzion… (titolo intero in `bandi.csv`) | `sostegno-della-conciliazione-vita-lavoro-contributo-p-f32ff6` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-10-31 | professionisti | scansioni/2026-11-23 | sì: Decreto 25139/2024, Allegato A (stesso file delle righe 8 e 10) | www301: robots.txt assente (19/11) | alta |
| 10 | Sostegno della conciliazione vita-lavoro: voucher per servizi a favore dei familiari (l… (titolo intero in `bandi.csv`) | `sostegno-della-conciliazione-vita-lavoro-voucher-per-768d9b` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-10-31 | professionisti | scansioni/2026-11-23 | sì, due candidati: Decreto 25139/2024, Allegato A (come le righe 8 e 9) e «Avviso pubblico / bando», Decreto 20652/2026, Allegato A | www301: robots.txt assente (19/11) | alta |
| 11 | Conciliazione vita-lavoro, contributi per piani di welfare aziendale: il bando 2026-2027 | `conciliazione-vita-lavoro-contributi-per-piani-di-wel-c8bc42` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-10-30 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche, professionisti, terzo settore | scansioni/2026-11-23 | sì: «avviso pubblico 2026-2027 …», Decreto 23619/2026, Allegato A | www301: robots.txt assente (19/11) | alta |
| 12 | Assegno formazione GOL | `assegno-formazione-gol` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-07-31 | ricerca e formazione | scansioni/2026-11-23 | sì: «vai all'avviso», Decreto 12931/2026, Allegato A | www301: robots.txt assente (19/11) | alta |
| 13 | Cosa fare dopo la laurea, finanziamenti per progetti di orientamento a lavoro, impresa… (titolo intero in `bandi.csv`) | `dopo-la-laurea-finanziamenti-per-progetti-di-informaz-851fa7` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-07-15 | ricerca e formazione | scansioni/2026-11-23 | sì: «testo del bando aggiornato alle modifiche», Decreto 7145/2026, Allegato 1 | www301: robots.txt assente (19/11) | alta |
| 14 | Sicurezza e salute nei luoghi di lavoro, il bando 2026 per il finanziamento della forma… (titolo intero in `bandi.csv`) | `sicurezza-e-salute-nei-luoghi-di-lavoro-il-bando-2026-757f63` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-06-30 | imprese, ricerca e formazione | scansioni/2026-11-23 | sì: «Avviso pubblico …», Decreto 13543/2026, Allegato A (prima del taglio; 14 collegamenti dopo il taglio non letti) | www301: robots.txt assente (19/11) | alta |
| 15 | Bando biotrituratori elettrici 2026 | `biotrituratori-elettrici-2026` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-04-30 | cittadini e famiglie | scansioni/2026-11-23 | pagina saltata: parola «faq» prima di tutti i collegamenti (0 prima, 10 dopo il taglio, non letti) | non valutato | da decidere |
| 16 | Aiuti per l'acquisto di riproduttori | `aiuti-per-acquisto-di-riproduttori` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-04-15 | imprese agricole | scansioni/2026-11-23 | sì: «bando», Decreto 10265/2026, Allegato A | www301: robots.txt assente (19/11) | alta |
| 17 | Finanziamento di percorsi formativi per Operatrice e Operatore Forestale | `finanziamento-di-percorsi-formativi-per-operatrice-e-98bb7d` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2027-01-15 | ricerca e formazione | scansioni/2026-11-23 | sì: «vai all'avviso», Decreto 22694/2026, Allegato A | www301: robots.txt assente (19/11) | alta |
| 18 | Contributi ai datori di lavoro per l'occupazione di tirocinanti under 35: il bando 2026 | `contributi-ai-datori-di-lavoro-per-l-occupazione-di-t-8ebe74` | Agenzia regionale toscana per l'impiego (Arti) | regione-toscana (www.regione.toscana.it) | 2027-01-10 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche, professionisti, terzo settore | scansioni/2026-11-23 | sì: «Avviso pubblico 2026 …», allegato A del decreto 329/2026 | www.regione: letto il 24/11, consentito | alta |
| 19 | Contributi ai datori di lavoro per l'assunzione di donne inserite in percorsi di uscita… (titolo intero in `bandi.csv`) | `contributi-ai-datori-di-lavoro-privati-per-l-assunzio-86bdc5` | Agenzia regionale toscana per l'impiego (Arti) | regione-toscana (www.regione.toscana.it) | 2026-12-31 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche, professionisti, terzo settore | scansioni/2026-11-23 | sì: «avviso pubblico …», 153-2024 All. A | arti.toscana.it: mai letto | media |
| 20 | Contributi individuali per le donne inserite in percorsi di uscita dalla violenza e di… (titolo intero in `bandi.csv`) | `contributi-individuali-per-le-donne-inserite-nei-perc-ffde3a` | Agenzia regionale toscana per l'impiego (Arti) | regione-toscana (www.regione.toscana.it) | 2026-12-31 | cittadini e famiglie | scansioni/2026-11-23 | sì: «testo del bando aggiornato …», decreto 31/2026, allegato A | www.regione: letto il 24/11, consentito | alta |
| 21 | Contributi per attivare tirocini non curriculari per donne inserite in percorsi di usci… (titolo intero in `bandi.csv`) | `contributi-per-attivare-tirocini-non-curriculari-per-713b6d` | Agenzia regionale toscana per l'impiego (Arti) | regione-toscana (www.regione.toscana.it) | 2026-12-31 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche, professionisti, terzo settore | scansioni/2026-11-23 | sì: «avviso pubblico …», 205-2024 All. A | arti.toscana.it: mai letto | media |
| 22 | Credito d'imposta a favore imprese di autotrasporto - ristoro per acquisto gasolio 2026 | `incentivi-8644` | Ministero delle infrastrutture e della mobilita' sostenibili | incentivi-italia (www.mit.gov.it) | 2026-12-31 | imprese | no | nessuna pagina salvata | www.mit: letto il 19/11, consentito | media |
| 23 | Produzioni artigianali e industriali: contributi per la registrazione IGP, anche in for… (titolo intero in `bandi.csv`) | `produzioni-artigianali-e-industriali-contributi-per-l-fa7c57` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2026-12-31 | imprese | scansioni/2026-11-23 | sì: «bando …», Decreto 13646/2026, Allegato 1 | www301: robots.txt assente (19/11) | alta |
| 24 | Contributi per l'internazionalizzazione delle imprese: il bando 2026 | `contributi-per-l-internazionalizzazione-delle-imprese-20991c` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2026-12-18 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche, professionisti | scansioni/2026-11-23 | sì: «il bando Internazionalizzazione 2026», Decreto 23729/2026, Allegato 1 | www301: robots.txt assente (19/11) | alta |
| 25 | Bando per contributi selettivi alle opere cinematografiche realizzate in regime di copr… (titolo intero in `bandi.csv`) | `incentivi-8546` | Ministero della Cultura | incentivi-italia (cinema.cultura.gov.it) | 2026-12-18 | imprese | no | nessuna pagina salvata | cinema.cultura.gov.it: mai letto | bassa |
| 26 | Contributi per distribuzione e commercio al dettaglio di giornali e pubblicazioni perio… (titolo intero in `bandi.csv`) | `contributi-per-distribuzione-e-commercio-al-dettaglio-f747b7` | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2026-12-15 | imprese, imprese artigiane e commerciali | scansioni/2026-11-24 | sì: «il bando …», Decreto 25585/2026, Allegato A | www301: robots.txt assente (19/11) | alta |

### Gruppo C

| n | Titolo | id | Ente | Fonte (sito della pagina) | Scadenza | A chi è rivolto | Pagina salvata | PDF nella pagina salvata che sembra l'avviso | robots.txt annotato (sito del PDF) | Probabilità che lo scarico riesca |
|---|---|---|---|---|---|---|---|---|---|---|
| 27 | Contributi a copertura di spese di emissione obbligazioni, titoli di debito e commissio… (titolo intero in `bandi.csv`) | `contributi-a-copertura-di-spese-di-emissione-obbligaz-d5ca7a` | Regione Toscana | regione-toscana (www.regione.toscana.it) | nessuna | imprese, imprese artigiane e commerciali, imprese turistiche | scansioni/2026-11-23 | sì: «Bando», Decreto 1246/2026, Allegato 1 (un secondo collegamento allo stesso file ha un indirizzo rotto) | www301: robots.txt assente (19/11) | alta |
| 28 | Sovvenzioni per l’abbattimento degli interessi su finanziamenti di importo inferiore a… (titolo intero in `bandi.csv`) | `incentivi-3373` | Regione Toscana | incentivi-italia (www.regione.toscana.it) | nessuna | imprese, imprese artigiane e commerciali, imprese turistiche, professionisti | no | nessuna pagina salvata; indirizzo alla banca dati del BURT | www.regione: consentito | esclusa (decisione del 19/11) |
| 29 | TAX CREDIT Attrazione in Italia di investimenti cinematografici e audiovisivi – Anno 20… (titolo intero in `bandi.csv`) | `incentivi-3838` | Ministero della Cultura | incentivi-italia (cinema.cultura.gov.it) | nessuna | imprese | no | nessuna pagina salvata | cinema.cultura.gov.it: mai letto | bassa |
| 30 | Finanziamento agevolato a sostegno della presenza di imprese e filiere italiane in Amer… (titolo intero in `bandi.csv`) | `incentivi-3904` | Ministero degli Affari Esteri e della Cooperazione Internazionale | incentivi-italia (www.simest.it) | nessuna | imprese, imprese artigiane e commerciali, imprese turistiche | no | nessuna pagina salvata | www.simest.it: mai letto | bassa |
| 31 | Finanziamento agevolato a sostegno della presenza di imprese e filiere italiane in Indi… (titolo intero in `bandi.csv`) | `incentivi-4819` | Ministero degli Affari Esteri e della Cooperazione Internazionale | incentivi-italia (www.simest.it) | nessuna | imprese, imprese artigiane e commerciali, imprese turistiche | no | nessuna pagina salvata | www.simest.it: mai letto | bassa |
| 32 | Eventi meteorologici di eccezionale intensità verificatisi a partire dal 14/03/2025 | `incentivi-5013` | Regione Toscana | incentivi-italia (www301.regione.toscana.it) | nessuna | imprese, imprese artigiane e commerciali, imprese turistiche, professionisti | no | nessuna pagina salvata; indirizzo alla banca dati degli atti | www301: robots.txt assente | esclusa (decisione del 19/11) |
| 33 | Sportello credito d’imposta per investimenti degli incubatori e acceleratori certificat… (titolo intero in `bandi.csv`) | `incentivi-7933` | Ministero delle Imprese e del Made in Italy | incentivi-italia (www.mimit.gov.it) | nessuna | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche | no | nessuna pagina salvata | www.mimit: letto il 19/11, consentito | media |
| 34 | Settore turismo: sovvenzioni per l'abbattimento degli interessi e delle commissioni di… (titolo intero in `bandi.csv`) | `settore-turismo-sovvenzioni-per-abbattere-gli-interes-3b9deb` | Regione Toscana | regione-toscana (www.regione.toscana.it) | nessuna | imprese turistiche, professionisti | scansioni/2026-11-23 | sì: «Bando», Decreto 4598/2025, Allegato 1 | www301: robots.txt assente (19/11) | alta |
| 35 | Voucher aziendali per interventi di formazione continua | `voucher-aziendali-per-interventi-di-formazione-continua` | Regione Toscana | regione-toscana (www.regione.toscana.it) | nessuna | imprese | scansioni/2026-11-23 | sì: «vai all'avviso modificato dal decreto 16803/2025», avviso-coord.pdf (prima del taglio; 1 collegamento dopo il taglio non letto) | www.regione: letto il 24/11, consentito | alta |

## Proposta di giro di scarico, da approvare a parte

Nessuna richiesta parte senza il via di chi mantiene il progetto: il
giro usa la rete ed è **Manual**. Strumento: `scripts/ingestione/elenco_pdf_bandi.py`
con `Lettore` (`src/estrazione/lettore_siti.py`): pausa di 5 secondi tra
due richieste allo stesso sito se non c'è un Crawl-delay, intestazione
che dichiara il progetto, ogni richiesta in `richieste.csv`, un file già
presente non si richiede, tetti di 4 file per bando e 40 in tutto.
Cartella di arrivo: `..\dati-grezzi\avvisi\<data>\`, come gli scarichi
del 19 e 20/11. Un blocco tecnico (captcha, accesso, limite di
frequenza, pagina che respinge i programmi) ferma il sito e si riporta.

**Lotto 1 (raccomandato): 14 file, 2 siti, nessuna richiesta di robots
nuova.** I bandi con probabilità alta e scadenza dal 2027 in poi o senza
scadenza: righe 6-14, 16-18, 27, 34, 35 (15 bandi, perché 8, 9 e 10
hanno un file in comune). 12 file da `www301.regione.toscana.it`, 2 da
`www.regione.toscana.it`; prima, la sola rilettura del robots.txt dei
due siti (2 richieste), perché le copie hanno 16 e 21 giorni. Circa 16
richieste, pochi minuti.

**Lotto 1b (decisione): 4 file in più** per i bandi che scadono entro il
31/12 con probabilità alta (righe 20, 23, 24, 26), sugli stessi due siti.

**Lotto 2 (decisione): un sito nuovo.** `arti.toscana.it` per le righe
19 e 21 (2 file, scadenza 31/12/2026): prima il robots.txt (1
richiesta). Utile soprattutto se gli avvisi di Arti valgono anche per le
annualità successive.

**Lotto 3 (decisione): pagine da leggere prima dei file.** Le 8 righe
senza pagina salvata. Sui siti con robots.txt già letto (MIT, riga 22;
MIMIT, riga 33) una pagina ciascuno, poi il file se c'è. Su
`cinema.cultura.gov.it` (righe 25 e 29) e `www.simest.it` (righe 30 e
31) prima il robots.txt. Le righe 28 e 32 restano fuori: puntano alla
banca dati del BURT o degli atti, e la decisione del 19/11/2026
(`docs/coda.md`, "Pulizia dei dati", voce "Link alla banca dati del
BURT") vuole prima la pagina vera del bando, da cercare a mano. In
tutto: 2 robots.txt, 6 pagine, al più 6 file.

**Lotto 4 (a mano, non uno scarico).** Le righe 1-5 (PDF in parte o
incerti) e 15 (pagina saltata): serve che qualcuno apra la pagina
ufficiale e dica quale file è l'avviso. Per i tre partenariati europei
il testo del bando sta sul sito del partenariato, non della Regione:
è un sito nuovo, da decidere.

**Che cosa serve dal via di chi mantiene il progetto:**
1. quali lotti (raccomando il lotto 1, poi il 3 per MIT e MIMIT);
2. la data della cartella e il giro in Manual;
3. la modifica piccola allo script, da proporre a parte: oggi la lista
   dei bandi è scritta nel codice (`PRIMA_PROVA`, `BANDI_AGGIUNTI`), e
   serve leggerla da un file (`docs/candidati-pdf-scaduti.md`, "Script
   da riusare");
4. **che cosa si fa dei file dopo.** Lo scarico e il registro
   (`registra_avvisi` con un `--data` in più) non cambiano l'app. Il
   caricamento nel Chroma locale e in `chunk_motore` sì, ed è contro la
   decisione 6 del 25/11/2026: "Nessun avviso nuovo e nessun contesto
   nuovo prima del taglio a livelli" (`docs/piano-19e.md`, decisioni del
   25/11; `docs/roadmap.md`, "Decisioni prese"). Raccomando di scaricare
   e registrare ora e di caricare solo con una decisione che superi
   quella del 25/11, con la sua rimisura.

## Che cosa non sono riuscito a stabilire

- Se i collegamenti delle pagine salvate il 23-24/11 sono ancora quelli
  di oggi: senza rete non si vede.
- Quale dei due avvisi della riga 10 è quello in vigore (2024 o 2026),
  e se il Decreto 25139/2024 vale ancora per le righe 8 e 9 dopo le
  proroghe: serve leggere i PDF.
- Il robots.txt e le condizioni d'uso di `arti.toscana.it`,
  `cinema.cultura.gov.it`, `www.simest.it` e `www.artea.toscana.it`
  (quest'ultimo compare solo come normativa nella riga 16, non come
  avviso): mai letti dal progetto.
- Se le righe 28 (`incentivi-3373`) e 32 (`incentivi-5013`) dovevano già
  essere fuori dai bandi: la decisione del 19/11 dice che "escono dalle
  risposte finché non hanno una pagina vera", ma le due righe sono in
  `bandi.csv` e contano tra gli aperti. Non toccato.
- La riga 15 (biotrituratori): la parola che fa da taglio può essere in
  un menu e non in una sezione di domande frequenti, ma per saperlo
  bisognerebbe leggere la pagina oltre il taglio. Saltata, come chiesto.
- Per i partenariati europei (righe 1-3) se il bando per gli enti
  toscani ha un testo regionale da citare o solo i criteri di
  ammissibilità.

## Una soluzione forse migliore

1. **Ordinare lo scarico sulle selezioni vere.** Il passo 20 salva, per
   ogni bando selezionato senza avviso, la riga `scelti_senza_avviso`
   (`docs/piano-passo-20.md`, sezione 2.4): è la lista di priorità
   costruita dall'uso. Oggi non la posso leggere (D10); con il via di chi
   mantiene il progetto, l'ordine di questo elenco si confronterebbe con
   quello che gli utenti dell'app di prova hanno davvero cercato.
2. **Una richiesta all'ente invece di più scarichi**: per i bandi di Arti
   (righe 18-21) un solo contatto potrebbe dare gli avvisi in vigore e le
   annualità future, che le pagine non dicono. È uno dei canali leciti
   della decisione del 05/12/2026.
3. **Prima il registro, poi lo scarico**: le righe 8, 9 e 10 mostrano
   che un file può servire più bandi. Il registro dei documenti lo
   prevede già (`id_bandi` con più id): conviene controllare per ogni
   file del lotto se è già in `documenti_bandi.csv` sotto un altro bando
   prima di richiederlo. Lo fa già lo script per i file presenti nella
   cartella, non per quelli registrati da altre cartelle.

## Esito dello scarico del lotto 1 (10/12/2026)

Giro con rete approvato da chi mantiene il progetto il 10/12/2026 (primo
giro della parte A di `docs/piano-verso-la-demo.md`; dettaglio, regole e
tabella completa nella sezione A.8 di quel piano). Script fuori dal
repository, in `..\dati-grezzi\strumenti\scarico-2026-12-10\`, con
`Lettore`; file in `..\dati-grezzi\avvisi\2026-12-10\`. Nessuna pagina
richiesta: gli indirizzi vengono dalle pagine salvate il 23/11, tagliate
alla prima "faq" come in questo studio.

**Riusciti: 14 file su 14** (12 da `www301.regione.toscana.it`, 2 da
`www.regione.toscana.it`), codice 200, tutti PDF, al primo tentativo;
nessun blocco, nessuna eccezione al robots.txt. **Falliti: nessuno.**
I collegamenti delle pagine del 23-24/11 erano ancora validi.

| Righe | Esito del file |
|---|---|
| 6, 7, 10 (Decreto 20652/2026), 11, 12, 13, 14, 16, 17, 18, 27, 34, 35 | PDF con testo, da 3 a 5 sezioni di un avviso; controllo meccanico "dubbio" perché gli allegati non riportano il numero del decreto; da confermare a mano |
| 8, 9, 10 (Decreto 25139/2024, Allegato A) | **non è l'avviso**: segnaposto di una pagina, «oscurato in data : 30-09-2026» per la protezione dei dati personali. Le righe 8 e 9 restano senza avviso |

Righe 6 e 14: la scheda del bando cita una modifica posteriore al decreto
del file (270/2025; 23818/2026); il file può non essere il testo in
vigore.

**robots.txt letti il 10/12/2026** (prima mai letti dal progetto, tranne
i due siti della Regione, riletti):

| Sito | Righe | Esito |
|---|---|---|
| `arti.toscana.it` | 19, 21 | letto: nessun divieto; i due avvisi (`/documents/802755/…`) consentiti |
| `cinema.cultura.gov.it` | 25, 29 | letto: `Disallow:` vuoto per tutti, tutto consentito |
| `www.simest.it` | 30, 31 | letto: divieti solo per un programma pubblicitario, per gli altri nessuna regola |
| `www.artea.toscana.it` | (16, solo normativa) | assente (404): nessuna regola |
| `www301.regione.toscana.it` | lotto 1 | pagina HTML al posto del robots.txt, come il 19/11 |
| `www.regione.toscana.it` | lotto 1 | uguale al 24/11: `/documents/` e pagine consentite |

Le condizioni d'uso scritte dei siti nuovi non sono state lette. Lotti
1b, 2 e 3 non scaricati in questo giro.
