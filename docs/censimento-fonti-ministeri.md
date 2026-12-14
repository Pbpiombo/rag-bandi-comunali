# Censimento delle fonti ministeriali (14/12/2026)

Studio, nessun lettore costruito e niente caricato. Quattro giri, 142
richieste in tutto (140 nei giri, 2 per la verifica del regolamento UE in
chiusura), nessun PDF, nessuna chiamata al modello del progetto. Dati
grezzi, strumenti e resoconti dei giri fuori dal repository, in
`..\dati-grezzi\censimento-ministeri\2026-12-14\` (`giro-1.md` …
`giro-4.md`, `voci.csv`, `elenco-enti.csv`, `richieste.csv`) e
`..\dati-grezzi\strumenti\censimento-2026-12-14\`. Nei file del
censimento non ci sono testi delle pagine, nomi di persone o recapiti.

## 0. In una pagina

Il progetto oggi legge la Regione Toscana (pagine dei bandi e Sviluppo
Toscana), il GAL MontagnAppennino e il catalogo nazionale degli incentivi
(Incentivi Italia), più alcune fonti aggiunte a mano.

Il catalogo nazionale nasce per gli incentivi alle imprese (Codice degli
incentivi, decreto legislativo 184/2025, art. 1, c. 1, letto sulla
Gazzetta Ufficiale): copre bene i ministeri economici (Imprese e Made in
Italy, la Direzione Cinema) e quasi niente di ciò che va a comuni, terzo
settore e persone.

Le fonti dei ministeri si dividono in tre famiglie:
- **elenchi veri**, che valgono un lettore: pochi uffici precisi, non i
  ministeri interi (Famiglia; Sport, piattaforma degli avvisi e Sport e
  Salute; Direzione Spettacolo; Antidroga; PN Scuola);
- **avvisi ricorrenti con pagina propria**, una o poche volte l'anno
  (finanza locale dell'Interno, Fondi montagna, Coesione, Centro per il
  libro, Anniversari, Giustizia, terzo settore del Lavoro);
- **siti chiusi ai programmi**, circa un terzo dei siti visti (Salute,
  Ambiente, Esteri, Turismo; Lavoro per nostra scelta): qui legge una
  persona, o si usa un feed se c'è.

Che cosa aggiungono i ministeri: soprattutto avvisi per i comuni
(Famiglia, Coesione, Fondi montagna, finanza locale) e per il terzo
settore (Sport, Spettacolo, Antidroga, Centro per il libro), quasi tutti
assenti dal catalogo. Per le imprese aggiungono poco: per lo più edizioni
più recenti di misure già nel catalogo.

Come restare aggiornati: una sentinella guarda i feed e gli elenchi e
segnala le novità; dove il sito è chiuso, l'amministratore incolla il
testo dell'elenco o indica il documento; l'estrattore del progetto compila
la scheda (sezione 9).

## 1. Criterio del 14/12/2026

Decisione di chi mantiene il progetto del 14/12/2026, che sostituisce il
criterio degli studi di novembre (testo anche in `CLAUDE.md`, "Principi
del progetto"):
- l'app copre tutti i richiedenti: comuni e Unioni, imprese, enti del
  terzo settore, scuole (tipo a sé, decisione del 14/12/2026), persone
  singole;
- solo bandi e fondi: un avviso pubblico con una domanda da presentare
  per ottenere un contributo, un finanziamento o un'agevolazione;
- fuori, senza raccoglierli: gare, concorsi per assunzioni e incarichi,
  riparti senza domanda, graduatorie, notizie, borse di studio, premi,
  selezioni di volontari, bonus che si ottengono senza un bando;
- il fuori bando (contributi chiesti fuori da un avviso) si annota come
  oggetto diverso;
- una fonte vale se è utile a un richiedente della Toscana, non solo al
  territorio pilota.

Bandi già in `data/processed/bandi.csv` nei tipi esclusi (CSV non
toccati): le 3 righe già marcate `non_bando`,
`immobili-emergenza-abitativa-2026` (manifestazione di interesse per
immobili), `sistemi-museali-2026` e `spettacolo-dal-vivo-2026`
(graduatorie). `lavorare-all-estero-borse-di-mobilita-professionale`
resta: è un contributo con domanda, non una borsa di studio (decisione
del 14/12/2026). Restano anche i premi a ettaro (pagamenti con domanda),
i due crediti d'imposta con domanda (`incentivi-7933`, `incentivi-8644`) e
gli 11 bandi per cittadini e famiglie.

## 2. Metodo e limiti

- Elenco ufficiale dal sito del Governo (sezione 3), 4 richieste.
- Per fonte al più 4 richieste: robots.txt, pagina che elenca gli avvisi,
  al più due pagine per la struttura. Lettore del progetto
  (`src/estrazione/lettore_siti.py`), pausa di 5 secondi per sito, ogni
  richiesta in `richieste.csv`. Nessun aggiramento: dove c'è una barriera
  ci si ferma.
- Unità del censimento: la direzione generale o l'ente collegato, non il
  ministero (decisione del 14/12/2026): gli elenchi generali rendono poco.
- Rumore: sulle ultime 20 voci dell'elenco, classe a lettura (B bando o
  fondo, ? non decidibile, X escluso) e richiedente; non con il modello
  del progetto.
- Confronto con il catalogo: file del 14/12/2026 (6.222 righe, 51
  colonne; il 12/11 erano 6.095), in
  `..\dati-grezzi\censimento-ministeri\2026-12-14\file\`; abbinamento per
  parole del titolo, controllato a mano. "Nuovo" = né la misura né
  quell'edizione nel catalogo.
- Correzioni durante il censimento, dichiarate: la piattaforma degli
  avvisi dello Sport era stata fermata per errore nel giro 1 (i dati sono
  nell'HTML; correzione di chi mantiene il progetto e registro); due
  conteggi delle richieste rifatti dal registro.
- La regola a parole chiave sui titoli, scritta prima, **non serve da
  filtro**: concorda con la lettura su 22 voci su 60 nel giro 1 (0 su 20
  nel PN Scuola) e su 5 e 7 su 20 nel giro 2. Dove la pagina è già un
  elenco di avvisi, il titolo non dice "avviso": conta la struttura della
  pagina, quindi il costo di un lettore resta per fonte.
- L'articolo del decreto legislativo 184/2025 sull'obbligo di
  registrazione nel catalogo resta **non verificato** e non si scrive.

**Decisioni di metodo** di chi mantiene il progetto (14/12/2026), prese
durante il censimento e riusate dal passo 29:
- si leggono prima le fonti dove il catalogo nazionale è vuoto o quasi;
  le fonti già coperte si leggono dopo, come controllo;
- le regole del fuori bando si cercano nella sezione "Sovvenzioni,
  contributi, sussidi, vantaggi economici" di Amministrazione
  trasparente, dentro il tetto di richieste per fonte;
- le scuole sono un tipo di richiedente a sé, ma non decidono l'ordine
  delle ondate;
- le ricerche fatte con altri modelli danno piste: conta solo ciò che si
  vede sulla pagina ufficiale, e un modello che attribuisce la stessa
  risposta a quasi tutti gli enti non vale come conferma.

## 3. Elenco ufficiale

Dal sito del Governo, pagine "I Ministeri" e "Uffici, dipartimenti,
strutture", lette il 14/12/2026: 15 ministeri, 9 ministri senza
portafoglio, nella Presidenza 31 dipartimenti e uffici autonomi (21 per
funzioni specifiche, 10 di supporto), 10 strutture di missione, 2 altre
strutture. Elenco in `..\dati-grezzi\censimento-ministeri\2026-12-14\elenco-enti.csv`.
Gli uffici di supporto e le segreterie non pubblicano avvisi verso
l'esterno per funzione: non letti.

## 4. Tabella unica

Caselle: **E** elenco vero (vale un lettore); **R** pochi avvisi
ricorrenti con pagina propria; **C** chiuso ai programmi; **—** nessun
avviso proprio trovato. Rumore: B, ?, X sulle voci viste. Richiedenti:
comuni, ets (terzo settore), imprese, persone, scuole, pa (altri enti
pubblici), nd (non detto). Nuovi: bandi visti assenti dal catalogo.

| fonte | casella | rumore | richiedenti | nuovi | sorveglianza (pagina, segnale, frequenza; canale) | fuori bando |
|---|---|---|---|---|---|---|
| Famiglia (Presidenza) | E | 7 B, 2 ?, 1 X su 10 | comuni 5, ets 4 | 7 | elenco avvisi e bandi, voce datata nuova, settimanale; feed "Avvisi e bandi" previsto ma vuoto | pagina "Contributi economici", non letta |
| Sport, piattaforma degli avvisi | E, richiede un browser o l'indirizzo dei dati (i dati sono già nell'HTML) | 20 B, 1 X su 21 | ets, comuni (pa), imprese, persone | 21 | radice, _id nuovo nei dati, settimanale | — |
| Sport, sito del Dipartimento (controllo) | E | 18 B, 1 ?, 1 X su 20 | ets, comuni, persone | — | voce nuova con l'anno sotto una linea di intervento, settimanale; RSS | — |
| Sport e Salute | E | 6 B, 3 ?, 2 X su 11, con stato e date | ets, scuole, comuni | 6 (nessuna riga nel catalogo) | elenco con stato, voce nuova, settimanale; RSS delle notizie | — |
| Cultura, Direzione Spettacolo (contributi extra FNSV) | E | 6 B, 4 X su 10 | comuni, associazioni, imprese | carnevali storici, cori e bande, rievocazione 2027, accessibilità (2 righe nel catalogo) | categoria WordPress, articolo nuovo, settimanale | — |
| Interno, finanza locale | R in un elenco con rumore | 1 B, 3 ?, 16 X su 20 | comuni | istanze annuali, 0 nel catalogo | comunicato-del-G-mese-AAAA nuovo, filtro sul sommario (istanza, certificazione), settimanale | criteri per dipartimento (sito del ministero) |
| Affari regionali, Fondi montagna | R | non misurato (4 avvisi visti) | comuni montani, imprese montane | Fondo integrativo per i Comuni montani (IFIM ed Energia in vetta già nel catalogo) | pagina nuova sotto /fondi-montagna/<fondo>/, mensile | — |
| Antidroga (Presidenza) | E | 10 B, 1 ?, 8 X su 19 | nd (progetti) | 10 | /avvisi/<slug> nuovo, settimanale | — |
| Anniversari nazionali (Presidenza) | R | 7 B, 2 X su 9 | misto | 7 | /bandi-e-avvisi-pubblici/<slug> nuovo, mensile | **sì**: "Richiesta di contributi", DPCM 10/04/2024, art. 2, c. 2 |
| Centro per il libro e la lettura | R | 5 B su 5 (dall'elenco della Cultura) | ets, comuni, imprese | 4 | articoli nuovi, settimanale | — |
| Coesione (Presidenza) | E | 4 B, 1 X su 5 | comuni (prevenzione sismica), università, nd | 3 | /<avviso>/ nuovo, settimanale | — |
| Interno, portale del fondo asilo, migrazione e integrazione | E, richiede un browser o l'indirizzo dei dati | non misurato | enti locali, ets, scuole | 0 righe nel catalogo | notizie della home, settimanale | — |
| Politiche giovanili (Presidenza) | E | 1 B, 1 X su 2 attivi | misto | 1 | tabella "Bandi attivi", riga nuova; newsletter | — |
| Politiche del mare (Presidenza) | R | 3 misure | comuni costieri, nd | 3 | /<misura>/procedure-di-selezione-anno-AAAA/, mensile | — |
| Editoria (Presidenza) | E | 3 B su 3 | imprese, nd | 3 (edicole già nel catalogo) | /bandi-e-avvisi/ nuovo, settimanale | — |
| Disabilità (Presidenza) | R | 1 B, 8 X su 9 | ets | 1 | voce datata nuova; RSS | — |
| Pari opportunità (Presidenza) | R | 1 B, 1 ?, 2 X su 4 | ets | 1 | /news/AAAA/<slug>/ nuovo | — |
| Giustizia | R | scheda con pubblicazione, termine, richiedenti, stato | pa, ets, scuole | 1 | contentId nuovo nel riquadro della home | — |
| PN Scuola 2021-2027 (Istruzione) | E | 19 B, 1 ? su 20 | scuole 17, comuni 2 | 0 righe nel catalogo | tabella /avvisi/, protocollo nuovo; feed WordPress | — |
| Imprese e Made in Italy | E | 17 B, 3 X su 20 | imprese 17, persone 2, ets 1 | 10 (7 nel catalogo) | feed RSS e Atom dell'elenco incentivi | — |
| Cultura, Direzione Cinema | E | 8 B, 7 X su 15 | imprese, scuole | 61 righe nel catalogo | elenco "Bandi" datato | — |
| Cultura, elenco generale degli avvisi | E con rumore | 5 B, 4 ?, 11 X su 20 | ets, persone, imprese, comuni | 4 | ultima pagina (ordine crescente) | — |
| Invitalia | E | non misurato | imprese, persone | in parte nel catalogo con il collegamento del ministero | elenco degli incentivi | — |
| GSE | E da verificare, richiede un browser o l'indirizzo dei dati | non misurato | imprese, enti, persone | 7 righe nel catalogo | — | — |
| Agricoltura | R in pagine miste ("Gare", "Normativa") | 2 B, 1 ?, 17 X su 20 | imprese agricole, comuni (mense) | 2 | IDPagina nuovo; RSS "Bandi di gara"; newsletter | — |
| Economia | R | nessun elenco | ets (fondo usura) | — | "Ultimo aggiornamento" dei criteri, mensile; newsletter | criteri per dipartimento |
| MIT, News | E con rumore | 1 B, 1 ?, 18 X su 20 | — | 0 | RSS | — |
| MIT, "Bonus e finanziamenti" | lettura a mano | illeggibile con R2 (parola "FAQ" all'inizio del corpo) | — | — | "Data di ultima modifica" in testa | — |
| Università | — | 0 B su 20 | università | 0 | — | — |
| Difesa, Affari regionali (notizie), Protezione civile, Trasformazione digitale, Funzione pubblica, Affari europei | — | nessun elenco di avvisi trovato | — | — | — | Difesa: criteri un livello sotto |
| Salute | C; letta a mano | resa bassa (portale del piano 2021-2026 in chiusura) | — | — | testo incollato | — |
| Ambiente | C (403 sul robots.txt); letta a mano | circa 10 avvisi con domanda sulle prime 30 voci (ricerca, energia) | imprese, ricerca | — | testo incollato | — |
| Esteri | C (CAPTCHA, anche sul feed); letta a mano | "Bando per studi e ricerche", annuale | — | — | testo incollato | — |
| Turismo | C (verifica del browser); letta a mano | nelle ultime 12 voci nessun bando aperto | imprese, comuni | — | **feed /feed/ leggibile** (categoria "Avvisi pubblici" da provare) | — |
| Lavoro, Direzione del terzo settore | C per decisione del 14/12/2026 | avviso principale ogni anno a settembre, pagina per avviso (avviso-N-ANNO): esito di chi mantiene il progetto, da verificare a mano | ets | — | testo incollato | — |
| ISMEA | pista non chiusa | — | imprese agricole | 0 righe nel catalogo | — | — |

## 5. Siti chiusi ai programmi e letture a mano

Chiusi: Salute (convalida del browser), Ambiente (403 sul robots.txt),
Esteri (CAPTCHA, anche sul feed), Turismo (verifica del browser, ma il
feed risponde), Lavoro (robots.txt che esclude per nome gli agenti di
Anthropic: per decisione del 14/12/2026 vale quando a leggere è Claude
Code). Letture a mano di chi mantiene il progetto del 14/12/2026:
Ambiente, Turismo, Salute, Esteri (righe della tabella).

## 6. Piste non verificate

ISMEA; GSE; Direzione del terzo settore del Lavoro; date del Fondo
integrativo per i Comuni montani; feed della categoria "Avvisi pubblici"
del Turismo; Direzione Libertà civili dell'Interno (criteri, non letti).

Calendari degli inviti: Regolamento (UE) 2021/1060, art. 49, par. 2, il
cui contenuto va citato dal testo ufficiale, che il censimento non ha
letto (EUR-Lex ha risposto con una verifica anti-robot il 14/12/2026).
Chi mantiene il progetto ha verificato il 14/12/2026 su pagine
istituzionali che la Regione Toscana pubblica i calendari dei programmi
dei due fondi europei, uno anche in csv. Nessuna di quelle pagine è tra
quelle lette dal progetto (`scansioni.csv`, `elenchi.csv`, `fonti.csv`
non contengono calendari). Coda, "Censimento delle fonti ministeriali",
voce 2.

## 7. Regola R2 per le FAQ

Scritta prima della prova, con le decisioni per ogni esito
(`..\dati-grezzi\censimento-ministeri\prova-faq-2026-12-14\regola-faq.md`).
La parola resta `faq|frequent`; un'occorrenza è ignorata se sta in codice,
in un menu o in un collegamento che porta fuori dalla pagina; un titolo,
un contenitore chiamato "faq", un collegamento interno o a fisarmonica, o
un testo fanno scattare il taglio (scelta prudente per il testo,
approvata il 14/12/2026).
- R1, la prima versione, sbagliava: sulle pagine di Cultura e Sport
  Missione Comune lasciava leggibili le FAQ (titolo a fisarmonica con
  href "#"). R2 le taglia esattamente al titolo (righe 2311 e 2273).
- Sulle 186 pagine salvate: 156 senza la parola; nessun taglio nuovo
  prima del vecchio; riga 15 (biotrituratori) da 0 a 10 documenti prima
  del taglio; riga 22 (MIT) invariata, resta allo scarico a mano; righe 14
  e 35 invariate o con il solo collegamento al file delle FAQ in più.
- 6 tagli su 9 scattano su un testo, non su un titolo; su una pagina per
  "frequentano".
- R2 è usata solo negli strumenti del censimento; nel codice del progetto
  è un giro a parte (coda, voce 9).

## 8. Il dato "chi può chiedere"

Misurato il 14/12/2026 sui CSV, senza modello: 113 bandi su 116 hanno
almeno un tipo in `beneficiari_bando.csv` (413 righe). Origine: 226 righe
estratte dalla pagina, con la frase; 178 dal catalogo, con tipi generici
("Impresa"); 8 a mano; 1 da regola. Confidenza: alta 150, media 73, bassa
11, vuota 179 (quasi tutte le righe del catalogo). 11 righe dicono
"altri soggetti pubblici e/o privati" e non distinguono un comune da
un'associazione. Con tutti i richiedenti nel perimetro è il dato che
evita di proporre a un comune un avviso per i cittadini: è affidabile
dove viene dalla pagina, debole dove viene dal catalogo, e va migliorato
prima della prima ondata (coda, voce 3). Le fonti nuove migliori lo danno
strutturato (Sport: codici dei destinatari; PN Scuola: colonna
beneficiari; Giustizia: "possono presentare domanda").

## 9. La catena e i modi di sorvegliare

Tre pezzi distinti:
- **sorvegliare**: accorgersi che è uscito qualcosa, senza interpretarlo;
  uno strumento solo, una riga di configurazione per fonte; uscita
  "novità da guardare";
- **prendere il documento**: l'unico pezzo che dipende dal sito; dove non
  si può con un programma, lo indica l'amministratore (collegamento o
  PDF);
- **estrarre**: l'estrattore del progetto, che non dipende dal sito.

Tre modi di sorvegliare, in quest'ordine (disegno approvato il
14/12/2026):
1. **feed o sentinella**: dove c'è un feed degli avvisi è quello il
   segnale; dove manca, la sentinella confronta l'elenco dei collegamenti
   con la lettura precedente e segnala gli indirizzi nuovi con la forma
   regolare della fonte;
2. **posta**: una casella dedicata alle newsletter; ciò che arriva è una
   pista, mai un dato;
3. **testo incollato**: per i siti chiusi ai programmi l'amministratore
   copia il testo dell'elenco nell'app, che mostra solo le voci nuove,
   divise tra "sembra un bando o un fondo" e "non lo è". A leggere il sito
   è una persona.

## 10. Ordine per ondate

Criterio: la resa si pesa sui richiedenti del progetto, non sulla pulizia
dell'elenco.

- **Ondata 1**: Famiglia; finanza locale dell'Interno; Fondi montagna
  degli Affari regionali; piattaforma degli avvisi dello Sport, con il sito
  del Dipartimento come controllo, e Sport e Salute; Direzione Spettacolo,
  contributi extra FNSV.
- **Ondata 2**: Antidroga; Anniversari nazionali; Centro per il libro;
  Coesione; portale del fondo asilo, migrazione e integrazione (notizie);
  Politiche giovanili; Politiche del mare; Editoria; Disabilità; Pari
  opportunità; Giustizia.
- **Ondata 3**, coperte dal catalogo o soprattutto per imprese o scuole:
  Imprese e Made in Italy (catalogo aggiornato e feed degli incentivi);
  Direzione Cinema; Invitalia; GSE; PN Scuola; Agricoltura.
- **Lettura a mano o testo incollato**: Salute, Ambiente, Esteri, Turismo
  (con il feed), Lavoro, MIT "Bonus e finanziamenti".
- **Fuori**: Università, Difesa, Economia (solo il fondo usura, R), MIT
  News, Protezione civile, Trasformazione digitale, Funzione pubblica,
  Affari europei.

Le ondate vengono dopo la tappa 6b e il passo 28 (`docs/roadmap.md`,
passo 29); prima di allora non si costruisce niente. La prima ondata
aspetta anche il miglioramento del dato "chi può chiedere" (sezione 8).
