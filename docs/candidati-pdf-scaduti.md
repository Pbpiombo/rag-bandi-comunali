# Candidati per il corpo di prova: avvisi in PDF di bandi scaduti (07/12/2026)

Elenco scelto **prima** di scaricare, per la voce del 03/12/2026 in
`docs/coda.md` ("Idee", **PDF di bandi scaduti come corpo di prova**) e
per la riga 26 di `docs/modifiche-in-attesa.md`. Decisione di chi
mantiene il progetto del 03/12 e del 05/12/2026: i bandi scaduti sono
materiale valido per migliorare estrazione e risposte. In questo giro
non si è scaricato niente: nessuna rete, nessuna chiamata al modello,
nessun archivio aperto, nessun CSV modificato.

## Da dove

- `data/processed/`: `bandi.csv`, `scadenze_bando.csv`,
  `beneficiari_bando.csv`, `documenti_bandi.csv`, `fonti.csv`,
  `doppioni.csv`, `scansioni.csv` (solo per un conteggio, nella sezione
  finale).
- Stato alla data del 07/12/2026 con la funzione del codice
  `scaduto` (`src/database/interrogazioni_bandi.py`): un bando con più
  date segue le sue finestre di `scadenze_bando`; gli altri sono scaduti
  se `bandi.scadenza` è passata, anche a sportello; senza scadenza non
  sono scaduti.
- Pagine salvate cercate come fa `scripts/diagnostica/controlla_valore_prova.py`:
  `..\dati-grezzi\avvisi\*\pagine\<id>.html` e
  `..\dati-grezzi\scansioni\*\pagine\<nome_file(url)>.html`. I
  collegamenti a PDF si contano con `link_ai_documenti`
  (`src/estrazione/pdf_bando.py`), la stessa funzione dello scarico, i
  `.p7m` a parte. Le pagine non si sono lette per altro. Le pagine di
  Cultura e Sport Missione Comune non sono state aperte (non sono
  candidate: hanno già l'avviso); i file `faq_*.txt` nemmeno.
- Gruppi di destinatari da `beneficiari_bando.tipo`: enti pubblici =
  `comune`, `unione_comuni`, `altro_ente_pubblico`; imprese =
  `altra_impresa`, `impresa_*`, `professionista_autonomo`; terzo
  settore = `terzo_settore`. Un bando rivolto a più gruppi conta in
  ciascuno.
- Ente: `bandi.ente`, con "GAL MontagnAppennino" e "GAL Montagnappennino"
  contati come uno, e così le due grafie del Ministero delle Imprese e
  del Made in Italy.

## Conteggi di partenza

| Conteggio | Numero |
|---|---|
| Bandi in archivio (`bandi.csv`) | 116 |
| di cui `natura = non_bando` (esclusi da tutto il resto) | 3 |
| Bandi scaduti al 07/12/2026 | 73 |
| Scaduti senza nessun documento in `documenti_bandi.csv` | 65 |
| di questi, con l'indirizzo della pagina ufficiale | 65 (tutti: sono i candidati) |
| di questi, con la pagina salvata in `..\dati-grezzi\` | 15 (tutti della Regione, fonte `regione-toscana`) |

I 65 candidati per ente: Regione Toscana 33, Ministero delle Imprese e
del Made in Italy 12, Ministero della Cultura 10, Camera di Commercio
Pistoia-Prato 6, Presidenza del Consiglio dei Ministri 3, GAL
MontagnAppennino 2, Ministero dell'ambiente 1. Per fonte:
`incentivi-italia` 39 (catalogo; la pagina è quella dell'ente che
gestisce il bando), `regione-toscana` 22, `gal-montagnappennino` 2,
`sviluppo-toscana` 2.

## Il vincolo che decide la scelta

Con il tetto di 4 per ente, la Regione entra con 4 bandi su 20. Ma fuori
dalla Regione i candidati per enti pubblici e per il terzo settore sono
**uno solo** (GAL, AS01), e i bandi con `a_sportello = 1` sono tutti
della Regione. Le soglie "almeno 5 enti pubblici" e "almeno 5 terzo
settore" si raggiungono quindi solo se tutti e 4 i posti della Regione
vanno a bandi rivolti **insieme** a enti pubblici e terzo settore. Per
questo, tra i bandi della Regione, la preferenza alle pagine con PDF
(criterio 3) ha ceduto in due casi su quattro (righe 3 e 4).

Lo sportello si è potuto rispettare con i ministeri perché il dato c'è,
ma non nel campo: nel catalogo Incentivi Italia `a_sportello = 1` vuol
dire solo "senza data di chiusura" (`src/estrazione/incentivi.py`, riga
764), e lo 0 vuol dire "con una data di chiusura", non "graduatoria".
Per quattro bandi del ministero la nota di scadenza o il titolo dicono
"sportello" (colonna "A sportello": la fonte è scritta accanto).

## Le tabelle

Fonte: il codice della fonte in `bandi.codice_fonte` e, tra parentesi, il sito della pagina. "A sportello": "sì" dal campo `a_sportello`, "sì (…)" dal testo indicato, "no (campo)" dal campo per le fonti che leggono la pagina, "non detto (catalogo)" per il catalogo Incentivi Italia, dove lo 0 non vuol dire "non a sportello". PDF nella pagina salvata: collegamenti a documenti contati da `link_ai_documenti`, `.p7m` esclusi.

### I 20 candidati

| n | Titolo | Ente | Fonte (dove è stato trovato) | Scadenza | A chi è rivolto | A sportello | Pagina | PDF nella pagina salvata | Perché è entrato |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Celebrazioni storiche 2026 (titolo intero in `bandi.csv`, id `celebrazioni-storiche-2026-sostegno-a-progetti-dedicati-a-sa`) | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2026-09-30 | altri enti pubblici, comuni, terzo settore, unioni di comuni | no (campo) | https://www.regione.toscana.it/-/celebrazioni-storiche-2026-sostegno-a-progetti-dedicati-a-san-francesco-collodi-e-alluvione-firenze | 3 | enti pubblici e terzo settore; pagina con PDF |
| 2 | Risorse genetiche forestali, contributi per conservazione, uso e sviluppo sostenibile: il bando 2026 | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2026-11-13 | imprese, altri enti pubblici, cittadini e famiglie, comuni, imprese agricole, imprese artigiane e commerciali, imprese turistiche, professionisti, ricerca e formazione, terzo settore, unioni di comuni | no (campo) | https://www.regione.toscana.it/-/risorse-genetiche-forestali-contributi-per-conservazione-uso-e-sviluppo-sostenibile-il-bando-2026 | 7 | enti pubblici, terzo settore e imprese; pagina con PDF |
| 3 | Premi annuali ad ettaro per mantenere imboschimenti/forestazione su terreni agricoli | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2026-06-30 | imprese, altri enti pubblici, comuni, imprese agricole, imprese artigiane e commerciali, imprese turistiche, professionisti, terzo settore, unioni di comuni | sì | https://www.regione.toscana.it/-/premi-annuali-ad-ettaro-per-mantenere-imboschimenti/forestazione-su-terreni-agricoli | pagina non salvata | a sportello; enti pubblici e terzo settore |
| 4 | Sostegno alle manifestazioni di rievocazione storica anno 2025 | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2025-02-20 | altri enti pubblici, comuni, terzo settore, unioni di comuni | no (campo) | https://www.regione.toscana.it/-/sostegno-alle-manifestazioni-di-rievocazione-storica-anno-2025 | pagina non salvata | enti pubblici e terzo settore; famiglia con il fondo 2027 già in archivio |
| 5 | AS01 "Investimenti non produttivi e per lo sviluppo socio-economico delle aree rurali" | GAL MontagnAppennino | gal-montagnappennino (www.montagnappennino.it) | 2026-10-12 | altri enti pubblici, comuni, terzo settore, unioni di comuni | no (campo) | https://www.montagnappennino.it/bando/aso1-investimenti-non-produttivi-e-per-lo-sviluppo-socio-economico-delle-ree-rurali | pagina non salvata | GAL; enti pubblici e terzo settore |
| 6 | Bando SRD14 Investimenti produttivi non agricoli in aree rurali | GAL MontagnAppennino | gal-montagnappennino (www.montagnappennino.it) | 2026-05-08 | imprese, imprese artigiane e commerciali, imprese turistiche | no (campo) | https://www.montagnappennino.it/bando/srd-14-investimenti-produttivi-non-agricoli-in-aree-rurali | pagina non salvata | GAL; imprese |
| 7 | CCIAA Pistoia-Prato - Bando per il cofinanziamento di progetti di promozione turistica e valorizzazione culturale del territorio – Anno 2026 | Camera di Commercio Industria Artigianato e Agricoltura di Pistoia-Prato | incentivi-italia (www.ptpo.camcom.it) | 2026-11-30 | imprese turistiche | non detto (catalogo) | https://www.ptpo.camcom.it/servizi/contributi/turismo-progetto-2026/progetto-turismo | pagina non salvata | Camera di Commercio; imprese turistiche |
| 8 | CCIAA Pistoia Prato - Bando a sostegno della digitalizzazione impresa 4.0 e della transizione energetica delle micro piccole e medie imprese delle province di Pistoia e Prato - Anno 2026 | Camera di Commercio Industria Artigianato e Agricoltura di Pistoia-Prato | incentivi-italia (www.ptpo.camcom.it) | 2026-10-01 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche | non detto (catalogo) | https://www.ptpo.camcom.it/servizi/contributi/digitalizzazione-2026/bando-pid-2026 | pagina non salvata | Camera di Commercio; imprese |
| 9 | Bando per l'erogazione di contributi per l'internazionalizzazione - Anno 2026 - CCIAA Pistoia e Prato | Camera di Commercio Industria Artigianato e Agricoltura di Pistoia-Prato | incentivi-italia (www.ptpo.camcom.it) | 2026-10-15 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche | non detto (catalogo) | https://www.ptpo.camcom.it/servizi/contributi/internazionalizzazione-2026/2026-bando-internazionalizzazione | pagina non salvata | Camera di Commercio; imprese |
| 10 | Bando per contributi alle imprese delle province di Pistoia e Prato per la realizzazione di percorsi di formazione scuola-lavoro e per la certificazione delle competenze - Anno 2026 | Camera di Commercio Industria Artigianato e Agricoltura di Pistoia-Prato | incentivi-italia (www.ptpo.camcom.it) | 2026-11-12 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche | non detto (catalogo) | https://www.ptpo.camcom.it/servizi/contributi/fsl-certificazione-competenze-2026/formazione-scuola-lavoro-contributi-2026 | pagina non salvata | Camera di Commercio; imprese |
| 11 | Brevetti+ 2025 | Ministero delle Imprese e del Made in Italy | incentivi-italia (www.mimit.gov.it) | 2025-11-20 | imprese, imprese artigiane e commerciali, imprese turistiche | sì (nota di scadenza: chiusura dello sportello) | https://www.mimit.gov.it/it/incentivi/brevetti-2025 | pagina non salvata | ministero; a sportello; imprese |
| 12 | Marchi+ 2025 | Ministero delle Imprese e del Made in Italy | incentivi-italia (www.mimit.gov.it) | 2025-12-05 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche | sì (nota di scadenza: chiusura dello sportello) | https://www.mimit.gov.it/it/incentivi/marchi-2025 | pagina non salvata | ministero; a sportello; imprese |
| 13 | Contratti di sviluppo - Nuovo sportello “Net Zero e Rinnovabili e Batterie” (PNRR) | Ministero delle Imprese e del Made in Italy | incentivi-italia (www.mimit.gov.it) | 2026-04-21 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche, ricerca e formazione | sì (titolo e nota di scadenza: sportello agevolativo) | https://www.mimit.gov.it/it/incentivi/contratti-di-sviluppo-nuovo-sportello-net-zero-e-rinnovabili-e-batterie | pagina non salvata | ministero; a sportello; imprese |
| 14 | Scoperta imprenditoriale II (2026) | Ministero delle Imprese e del Made in Italy | incentivi-italia (www.mimit.gov.it) | 2026-10-08 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche, ricerca e formazione | non detto (catalogo) | https://www.mimit.gov.it/it/incentivi/scoperta-imprenditoriale-2026 | pagina non salvata | ministero; imprese |
| 15 | Tax credit funzionamento sale cinematografiche - Anno 2024 | Ministero della Cultura | incentivi-italia (cinema.cultura.gov.it) | 2026-02-23 | imprese | non detto (catalogo) | https://cinema.cultura.gov.it/avvisi/apertura-sessione-tax-credit-funzionamento-per-lanno-2024 | pagina non salvata | ministero; coppia di edizioni (2024) |
| 16 | Bando Tax credit funzionamento sale cinematografiche - Anno 2025 | Ministero della Cultura | incentivi-italia (cinema.cultura.gov.it) | 2026-10-20 | imprese | non detto (catalogo) | https://cinema.cultura.gov.it/avvisi/tax-credit-apertura-sessione-2025-tax-credit-funzionamento-sale-cinematografiche | pagina non salvata | ministero; coppia di edizioni (2025) |
| 17 | Bando Sistema Musicale 2026 | Ministero della Cultura | incentivi-italia (spettacolo.cultura.gov.it) | 2026-07-20 | imprese | non detto (catalogo) | https://spettacolo.cultura.gov.it/bando-sostegno-al-sistema-musicale-italiano-2026-apertura-dei-termini-di-presentazione-delle-domande | pagina non salvata | ministero (Spettacolo); imprese |
| 18 | Tax Credit Librerie 2026 - Credito di imposta per gli esercenti di attività commerciali che operano nel settore della vendita al dettaglio di libri | Ministero della Cultura | incentivi-italia (taxcreditlibrerie.cultura.gov.it) | 2026-10-30 | imprese | non detto (catalogo) | https://taxcreditlibrerie.cultura.gov.it | pagina non salvata | ministero; imprese |
| 19 | Credito di imposta per sponsorizzazioni sportive - Anno 2024 | Presidenza del Consiglio dei Ministri | incentivi-italia (www.sport.governo.it) | 2026-04-18 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche, professionisti | non detto (catalogo) | https://www.sport.governo.it/it/contributi-e-patrocini/credito-dimposta-per-sponsorizzazioni-sportive/credito-dimposta-2024 | pagina non salvata | Presidenza del Consiglio; imprese e professionisti |
| 20 | Accesso diretto FERX transitorio per impianti fino a 1 MW | Ministero dell'ambiente e della sicurezza energetica | incentivi-italia (www.gse.it) | 2025-12-31 | imprese, cittadini e famiglie, ricerca e formazione | non detto (catalogo) | https://www.gse.it/servizi-per-te/news/rinnovabili-via-libera-all-accesso-diretto-ferx-per-impianti-fino-a-1-mw | pagina non salvata | ministero dell'ambiente; imprese e cittadini |

### Le 10 riserve

| n | Titolo | Ente | Fonte (dove è stato trovato) | Scadenza | A chi è rivolto | A sportello | Pagina | PDF nella pagina salvata | Perché è entrato |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Bando Neve Spese di Investimento 2026 | Regione Toscana | sviluppo-toscana (www.sviluppo.toscana.it) | 2026-11-23 | imprese turistiche, professionisti | no (campo) | https://www.sviluppo.toscana.it/bando/bando-neve-spese-di-investimento-2026 | pagina non salvata | Regione per Sviluppo Toscana; imprese turistiche del territorio |
| 2 | Bando Nidi gratis 2026-2027 per i servizi educativi rivolto ai Comuni | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2026-09-25 | comuni, unioni di comuni | no (campo) | https://www.regione.toscana.it/-/bando-nidi-gratis-2026-2027-per-i-servizi-educativi-rivolto-ai-comuni | 51 | Regione; enti pubblici; pagina con PDF |
| 3 | Promozione della conciliazione vita-lavoro: bando 2026-2027 per attività di animazione territoriale | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2026-11-16 | terzo settore | sì | https://www.regione.toscana.it/-/promozione-della-conciliazione-vita-lavoro-bando-2026-2027-per-attivit%C3%A0-di-animazione-territoriale | 12 | Regione; a sportello; terzo settore; pagina con PDF |
| 4 | Bando Amianto Edifici Pubblici 2026 | Regione Toscana | regione-toscana (www.regione.toscana.it) | 2026-09-30 | altri enti pubblici, comuni, unioni di comuni | no (campo) | https://www.regione.toscana.it/-/bando-amianto-2026 | 4 | Regione; enti pubblici; pagina con PDF |
| 5 | Disegni+ 2025 | Ministero delle Imprese e del Made in Italy | incentivi-italia (www.mimit.gov.it) | 2025-12-19 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche | sì (nota di scadenza: chiusura dello sportello) | https://www.mimit.gov.it/it/incentivi/disegni-2025 | pagina non salvata | ministero; a sportello; imprese |
| 6 | Bando per lo sviluppo di coproduzioni di opere cinematografiche tra Italia e Portogallo - Anno 2025 | Ministero della Cultura | incentivi-italia (cinema.cultura.gov.it) | 2026-10-23 | imprese | non detto (catalogo) | https://cinema.cultura.gov.it/avvisi/pubblicato-il-bando-per-lo-sviluppo-di-coproduzioni-di-opere-cinematografiche-tra-litalia-e-il-portogallo-anno-2025 | pagina non salvata | ministero; imprese |
| 7 | Accordi per l'innovazione - 2025 | Ministero delle Imprese e del Made in Italy | incentivi-italia (www.mimit.gov.it) | 2026-02-18 | imprese, ricerca e formazione | non detto (catalogo) | https://www.mimit.gov.it/it/incentivi/accordi-per-linnovazione-2025 | pagina non salvata | ministero; imprese e ricerca |
| 8 | CCIAA Pistoia-Prato - Export Lab 2026 | Camera di Commercio Industria Artigianato e Agricoltura di Pistoia-Prato | incentivi-italia (www.ptpo.camcom.it) | 2026-09-10 | imprese, imprese agricole, imprese artigiane e commerciali, imprese turistiche | non detto (catalogo) | https://www.ptpo.camcom.it/moduli/percorsi-accompagnamento-export-2026 | pagina non salvata | Camera di Commercio; imprese |
| 9 | Contributo a sostegno delle assunzioni nel campo della digitalizzazione editoriale - Anno 2025 | Presidenza del Consiglio dei Ministri | incentivi-italia (www.informazioneeditoria.gov.it) | 2026-04-14 | imprese | non detto (catalogo) | https://www.informazioneeditoria.gov.it/it/misure-di-sostegno-alleditoria/nuove-misure-di-sostegno-all-editoria-2025/contributo-per-assunzioni-a-tempo-indeterminato-di-figure-professionali-under-36 | pagina non salvata | Presidenza del Consiglio; imprese |
| 10 | Avviso pubblico “Digital Health e biomedicale: interventi innovativi e servizi digitali ad alto impatto sociale” | Presidenza del Consiglio dei Ministri | incentivi-italia (tech4health.it) | 2026-06-30 | imprese | non detto (catalogo) | https://tech4health.it | pagina non salvata | Presidenza del Consiglio; imprese |

Le riserve sono in ordine di sostituzione. Una riserva prende il posto
di un candidato che non si scarica, possibilmente dello stesso ente, così
il tetto di 4 per ente resta rispettato nei 20 effettivi. Il tetto vale
anche dentro le 10 riserve (al massimo 4 per ente: la Regione ne ha 4).

## Quanto è stata rispettata ogni soglia (i 20)

| Soglia (punto 2) | Risultato | Rispettata |
|---|---|---|
| Al massimo 4 per ente | Regione 4, Ministero della Cultura 4, Ministero delle Imprese 4, Camera di Commercio 4, GAL 2, Presidenza del Consiglio 1, Ministero dell'ambiente 1 | sì |
| Fonti diverse dal portale della Regione | 16 su 20 fuori da `regione-toscana`: GAL 2, Camera di Commercio 4, ministeri 9, Presidenza del Consiglio 1. Tra i candidati non ci sono fondazioni né altri GAL | sì |
| Almeno 5 per enti pubblici | 5 (righe 1-5) | sì, al limite: fuori dalla Regione ce n'è uno solo (riga 5) |
| Almeno 5 per imprese | 17 | sì |
| Almeno 5 per terzo settore o associazioni | 5 (righe 1-5), gli stessi degli enti pubblici: nessun candidato rivolto **solo** al terzo settore è entrato (i due che ci sono, riuso e conciliazione, sono della Regione, che era al tetto) | sì nel numero, no nella varietà |
| Almeno 3 a sportello | 4: riga 3 dal campo `a_sportello`; righe 11, 12, 13 dalla nota di scadenza o dal titolo | sì |
| Almeno 3 con una graduatoria | **non si ricava dai dati**: nessun candidato ha la parola "graduatoria" in `bandi.csv`, e il campo non esiste. Solo 5 bandi hanno `a_sportello = 0` da una fonte che legge la pagina (righe 1, 2, 4, 5, 6): non a sportello, non per forza a graduatoria | non verificabile |
| Al massimo 2 coppie di edizioni | 1 coppia nell'elenco (righe 15-16, tax credit sale cinematografiche 2024 e 2025). In più la riga 4 (rievocazione 2025) fa famiglia con `fondo-rievocazione-storica-2027`, che ha già l'avviso in archivio | sì |
| A parità, prima le pagine con PDF | Solo 15 candidati hanno la pagina salvata, tutti della Regione: tra i 4 posti della Regione, 2 con pagina e PDF (righe 1 e 2), 2 senza pagina scelti per le soglie dei destinatari (righe 3 e 4) | in parte |

Nelle riserve: enti pubblici 2, terzo settore 1, imprese 7, sportello 2,
pagina salvata 3.

## Bandi aperti senza avviso (solo il conteggio)

Al 07/12/2026 i bandi non scaduti sono 40 (esclusi i 3 `non_bando`); di
questi **35 non hanno nessun documento** in `documenti_bandi.csv`: 26 con
una scadenza futura, 9 senza scadenza.

## Proposta da approvare: corpo di prova separato dall'archivio dell'app

1. **File.** Una cartella nuova accanto alle altre:
   `..\dati-grezzi\corpo-prova\<data>\`, con la stessa struttura di
   `..\dati-grezzi\avvisi\<data>\` (`pagine\`, i PDF, `richieste.csv`,
   `elenco.csv`, `robots\`). Non sta sotto `avvisi\`, quindi né
   `registra_avvisi` né `carica_avvisi` la vedono, anche per errore.
2. **Registro a parte.** `data/corpo_prova/documenti.csv`, con le stesse
   colonne di `documenti_bandi.csv` più una colonna `stato_al_registro`
   (scaduto il …). Fuori da `data/processed/` e **non** in
   `TABELLE_DA_CSV`: `step4_crea_db` non lo carica, l'app non lo vede.
   Sta nel repository perché è un registro verificabile (indirizzi e
   impronte, nessun dato personale).
3. **Frammenti a parte.** Un Chroma suo, `data/db/chroma-corpo-prova/`,
   da aggiungere a `.gitignore` come `data/db/chroma/`. Mai Postgres:
   né `chunk` né `chunk_motore`. Il Chroma dell'app non si apre.
4. **Script da riusare**, con modifiche piccole da proporre a parte (in
   questo giro nessuna):
   - `scripts/ingestione/elenco_pdf_bandi.py`, fasi `--robots`,
     `--pagine`, `--file` (e `--solo-primo` per il primo tentativo): ha
     già tutta la regola di lettura dei siti del 05/12 attraverso
     `Lettore` (`src/estrazione/lettore_siti.py`): pause e Crawl-delay,
     intestazione che dichiara il progetto, ogni richiesta in
     `richieste.csv`, un file già presente non si richiede, robots.txt
     illeggibile ferma l'host, eccezione al robots.txt solo per avvisi,
     allegati e proroghe linkati da una pagina consentita, mai
     modulistica né `.p7m`, tetti per bando e in tutto. Serve: la lista
     dei bandi da un file (oggi `PRIMA_PROVA` e `BANDI_AGGIUNTI` sono
     scritti nel codice) e la cartella base (`cartella_di` oggi dà solo
     `avvisi\<data>`).
   - `scripts/ingestione/registra_avvisi.py`: serve un'opzione per la
     cartella di partenza e per il file di uscita.
   - `scripts/ingestione/carica_avvisi.py`: serve un'opzione per il
     registro e per la cartella di Chroma (oggi `CHROMA_DIR` fisso in
     `src/config.py`). `--prova` resta il primo passo.
   - Un blocco tecnico (captcha, accesso, limite di frequenza, pagina
     che respinge i programmi) ferma il bando, va nel registro e si
     riporta a chi mantiene il progetto; il posto va a una riserva.

## Che cosa non sono riuscito a stabilire

- Se i bandi abbiano una **graduatoria**: il dato non c'è (vedi soglie).
- Il robots.txt e le condizioni d'uso dei siti mai letti dal progetto:
  `ptpo.camcom.it`, `mimit.gov.it`, `cinema.cultura.gov.it`,
  `spettacolo.cultura.gov.it`, `taxcreditlibrerie.cultura.gov.it`,
  `sport.governo.it`, `gse.it`, `informazioneeditoria.gov.it`,
  `tech4health.it`. Per il GAL, `fonti.csv` registra il robots.txt
  controllato il 12/11/2026. È la fase `--robots`, che usa la rete.
- Se le pagine sono ancora online e se hanno ancora i PDF: 28 dei 30 non
  hanno la pagina salvata. Per le pagine della Regione salvate il
  23/11/2026 il numero di PDF è di quel giorno.
- Se le pagine del catalogo puntano all'avviso o a una notizia: righe 18
  (`taxcreditlibrerie.cultura.gov.it`, la radice del sito), 20 (una
  notizia del GSE) e riserva 10 (`tech4health.it`, la radice) sono le
  più a rischio.
- Se i destinatari di `beneficiari_bando` sono completi per i bandi del
  catalogo: vengono dalle categorie del catalogo, non dall'avviso.
- La riga 5 ha nell'indirizzo "ree-rurali" (non "aree"): è l'indirizzo
  in `bandi.csv`, non corretto qui.

## Una soluzione forse migliore

1. **Il tetto per ente conta la Regione come un ente solo**, anche per
   bandi gestiti da Sviluppo Toscana o trovati nel catalogo. Così
   restano fuori bandi del territorio come il Bando Neve (riserva 1),
   e la varietà dei destinatari si regge su un solo bando non regionale
   (il GAL). Un tetto per "ente e sito che pubblica l'avviso" (Regione
   sul portale, Regione su Sviluppo Toscana) darebbe più spazio a enti
   pubblici e terzo settore. Decisione di chi mantiene il progetto.
2. **Un bacino più largo già in casa**: `scansioni.csv` ha 68 pagine
   della Regione scartate come scadute, che non sono in `bandi.csv`. Non
   sono materia di questo elenco (il criterio 1 parte dall'archivio), ma
   allargherebbero i bandi per enti pubblici e terzo settore senza
   toccare il tetto per ente degli altri.
3. **Prima di scaricare, la sola fase `--robots`** sui 9 siti nuovi:
   poche richieste, e dice subito quali candidati vanno sostituiti.
