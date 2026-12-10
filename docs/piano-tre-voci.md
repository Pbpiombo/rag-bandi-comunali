# Piano della domanda a tre voci (10/12/2026)

**Stato (10/12/2026): passo RIMANDATO** per decisione di chi mantiene il
progetto, dopo la prova a secco in fondo a questo documento: 4 domande
distinte su 43 (9,3%) con zero voci, nessuna delle quattro cerca bandi.
Il piano resta come era scritto. Si riapre quando il registro del passo
20 avrà domande vere: prima si rifà la prova a secco su quelle, con il
via di chi mantiene il progetto (D10). Voce in `docs/coda.md`, "Verso la
demo (10/12/2026)", voce 1; indice, riga 9.

**PROPOSTA da approvare.** Scritta il 10/12/2026 su consegna di chi
mantiene il progetto ("step 4: la domanda a tre voci"); nessun codice,
nessun test nuovo, nessuna chiamata al modello, nessuna rete, nessun
Postgres. È la riga 9 di `docs/modifiche-in-attesa.md` e le voci del
30/11/2026 in `docs/coda.md`, "Domanda vaga e bandi selezionati, tappa 7
(30/11/2026)"; la misura delle voci era assegnata al passo 25
(`docs/coda.md`, "Insieme di domande nuovo, passo 25 (28/11/2026)",
voce del 30/11).

Letti: `docs/roadmap.md` (ordine dei passi, passo 25, principi),
`docs/coda.md` (sezioni citate qui sopra; "Tappa 7, giro 2, 3, 4";
"Passo 20, giro 1, 2, 3"), `docs/modifiche-in-attesa.md`,
`docs/piano-tappa-7.md` (sezioni 0, 2, 3, 6, 12),
`docs/piano-passo-20.md` (decisioni, sezioni 1, 2, 3.2, 5, 8),
`docs/piano-risposta-a-schema.md` (sezione 1),
`docs/registro-domande.sql`, `src/chains/rag.py` (`prepara`,
`leggi_entrata`), `src/chains/router.py` (`ISTRUZIONI_ROUTER`, `decidi`),
`app/app.py` (`pagina_con_selezione`, `chiama_la_catena`,
`svuota_la_scelta`), `src/selezione_bandi.py` (`Selezione`), CLAUDE.md.
Del giro 4.3 della fermata 4 ho letto solo la voce di `docs/coda.md`
scritta in quel giro e le righe di `docs/piano-19e.md` trovate cercando
"4.3" (definizione di contesto, fogli rifatti), non le 24 domande
chiuse né i fogli.

**Numero del passo.** "Step 4" è il nome nella consegna; nella roadmap il
punto 4 dell'ordine è "una sola lettura dell'insieme". I numeri dei passi
non cambiano (CLAUDE.md): propongo **passo 26**, con la posizione
nell'ordine decisa da chi mantiene il progetto (decisione T1, sezione 8).

## 0. Decisioni già prese (consegna del 10/12/2026), da rispettare

1. Le tre voci sono: **chi chiede** (tipo di impresa o di ente), **che
   cosa vuole fare** (attività o intervento), **quale bando** (se è già
   noto).
2. Una domanda è troppo vaga quando le voci utili mancano. Non produce un
   rifiuto: produce un **consiglio** su che cosa aggiungere, che dice
   quali voci mancano.
3. Il modello legge la domanda e riempie le voci; il codice applica la
   regola e scrive il testo del consiglio.
4. Il controllo vale **solo al primo gradino**: nessun bando selezionato
   e la domanda non ne nomina uno. Con un bando selezionato o nominato
   non scatta.
5. "Chi chiede" e "cosa vuole fare", dati una volta, restano validi per
   le domande successive, come i bandi selezionati.
6. Chi arriva con una domanda precisa su un bando nominato salta il
   primo gradino: i due percorsi esistono entrambi.
7. Un campo vuoto non esclude mai un bando.

Confini che ne seguono, insieme a quelli del progetto: tutto dietro un
interruttore spento su `main` (sezione 6); `ISTRUZIONI` e
`ISTRUZIONI_ROUTER` non cambiano nella strada raccomandata (sezione 2);
il passo vive solo a `SELEZIONE_BANDI` acceso, perché lo stato della
sessione e la pagina sono quelli della tappa 7.

---

## 1. Che cosa vede l'utente, passo per passo

Tutto con `SELEZIONE_BANDI` e il nuovo interruttore `DOMANDA_A_TRE_VOCI`
accesi (sezione 6). Esempi inventati.

**a. Domanda con le voci piene.** "Gestisco un agriturismo e vorrei
mettere i pannelli solari: ci sono bandi?"
1. Scrive e preme "Chiedi". Compare lo stesso indicatore di oggi
   ("Ricerca e generazione in corso..."); prima della catena il
   programma chiede al modello le tre voci (sezione 2): chi =
   "agriturismo", cosa = "mettere i pannelli solari", bando = vuoto.
2. La regola dice "non vaga": la catena si chiama **con la domanda com'è**,
   come oggi. Risposta, riquadro della scelta se c'è, bandi citati con
   "Seleziona", verifica, fonti e, a salvataggio acceso, i tasti del
   giudizio: tutto come oggi.
3. Nella barra laterale, sotto "Bandi selezionati", un riquadro piccolo
   **"Dalla tua domanda"**: "Chi chiede: agriturismo · Che cosa vuoi
   fare: mettere i pannelli solari", con il tasto "Togli" (decisione T5).

**b. Domanda vaga.** "Ci sono bandi?"
1. Preme "Chiedi". Il programma chiede le voci: tutte vuote. Nessun bando
   selezionato, nessuna voce nella sessione: la regola dice "vaga".
2. **La catena non si chiama.** Al posto della risposta un riquadro
   informativo (`st.info`, non un errore):
   > La domanda è molto generale. Per una risposta più utile aggiungi:
   > **chi chiede** (per esempio il Comune, un'impresa agricola,
   > un'associazione); **che cosa vuoi fare** (per esempio ristrutturare
   > un edificio, comprare un macchinario); **il bando**, se ne conosci
   > uno.
   >
   > [Rispondi lo stesso]
3. La domanda resta nella casella: l'utente la completa e preme di nuovo
   "Chiedi". Niente tasti del giudizio (non c'è una risposta da
   giudicare); a salvataggio acceso il registro scrive una riga ridotta
   del consiglio (sezione 4).

**c. Domanda vaga, ma l'utente vuole la risposta lo stesso.**
1. Dal caso b, preme "Rispondi lo stesso".
2. La catena si chiama con **la domanda del consiglio**, quella salvata in
   sessione quando il consiglio è nato (come la `Proposta` della tappa
   7), non con il testo che nel frattempo l'utente può aver cambiato: per
   mandare il testo nuovo c'è "Chiedi". La richiesta al modello è quella
   di oggi per la stessa domanda.
3. Risposta e pagina come oggi; il riquadro del consiglio sparisce. Nel
   registro la riga della risposta ha `provenienza = "rispondi_lo_stesso"`
   e come origine l'identificativo della riga del consiglio.
4. Le voci restano vuote: alla domanda dopo il controllo si rifà.

**d. Voci già date in una domanda precedente.**
1. Prima domanda: "Sono un'impresa agricola, ci sono bandi aperti?" →
   chi = "impresa agricola", cosa vuota: non vaga (regola R1, sezione 3);
   risposta come oggi; nella barra laterale "Chi chiede: impresa
   agricola".
2. Seconda domanda: "E per comprare un trattore?" → il modello legge solo
   cosa = "comprare un trattore"; il programma la unisce alla sessione:
   chi = "impresa agricola" (dalla prima), cosa = "comprare un trattore".
   Non vaga, risposta come oggi. Il riquadro della barra laterale si
   aggiorna.
3. Terza domanda: "Ce ne sono altri?" → il modello non trova voci; dalla
   sessione restano chi e cosa: **non vaga**, nessun consiglio.
4. Con "Togli" nel riquadro "Dalla tua domanda" le voci si cancellano:
   alla domanda vaga successiva torna il consiglio.

Limite da dichiarare: nel caso d la seconda risposta **non sa** che chi
chiede è un'impresa agricola, perché la catena riceve solo la domanda
scritta. Le voci della sessione servono qui soltanto al controllo, non
alla risposta (decisione T4).

**e. Casi che non toccano il primo gradino.**
- Con uno o più bandi selezionati: le voci **non si chiedono** (nessuna
  chiamata in più) e la pagina è quella della tappa 7 (decisione T8).
- Con un bando nominato ("Quanto dà il bando per le aziende apistiche?"):
  le voci si chiedono, la voce "bando" è piena, la regola dice "non
  vaga": percorso di oggi, compresi la regola D5 e il riquadro della
  scelta. Chi e cosa, se ci sono, entrano nella sessione.
- Dalla scelta nel riquadro dei candidati (fetta A): la domanda è già
  passata dal controllo, le voci non si richiedono.
- Se la chiamata delle voci non riesce (errore del servizio, uscita non
  leggibile): nessun controllo, risposta come oggi, nessun messaggio in
  più; il registro annota il tipo dell'errore (decisione T9).

---

## 2. Chi riempie le voci: il router con un campo in più o una chiamata a parte

### Numeri di partenza (misurati, con la fonte)

- Router: **1,043 $ su 167 domande**, cioè circa **0,0062 $ a chiamata**
  (`docs/mappa-del-progetto.md`, sezione 4.3); in media **2.652 gettoni
  in ingresso e 106 in uscita** per chiamata, su 546 chiamate dei lotti
  1-3 (`docs/piano-fermata-2.md`, "Costo stimato").
- Domanda intera (router e risposta): **0,049 $** il "prima" delle spese
  (`docs/piano-19e.md`, costo e tetto della fermata 4), **0,054 $** il
  lancio del 02/12 (`docs/istruzioni-prova-v1.md`).
- Gettoni in ingresso: circa **2 $ per milione** (1.177 gettoni ≈
  0,0024 $, `docs/istruzioni-prova-v1.md`); in uscita, ricavato dal
  router qui sopra, circa 8-9 $ per milione. È un conto mio, non una
  misura: va rifatto nel giro 2 sui gettoni veri.
- Tempo: router e risposta insieme circa 20 s nella fermata 4
  (`docs/piano-19e.md`, tempo stimato del confronto). **Il tempo del solo
  router non è misurato.**

### Le strade

| | A1. Router, un campo in più | A2. Router, seconda versione delle istruzioni solo a interruttore acceso | **B. Chiamata a parte, prima della catena** |
|---|---|---|---|
| Che cosa cambia | `ISTRUZIONI_ROUTER` per tutti | una costante nuova accanto a `ISTRUZIONI_ROUTER`, scelta dall'interruttore | un modulo nuovo con istruzioni sue (`ISTRUZIONI_VOCI`); catena intatta |
| Impronta `03472bc0` | cambia anche su `main` | uguale a interruttore spento; acceso, cambia (o serve una seconda impronta) | uguale; una seconda impronta per le voci (decisione T7) |
| M1 (334 richieste) | non passa per costruzione: cambiano tutte le richieste al router | spento passa; acceso non passa per costruzione, serve una base nuova | passa in tutte e due le posizioni: la catena riceve la stessa entrata |
| Regressione (CLAUDE.md) | obbligatoria: almeno il router sulle 43 domande dei lotti 1-3, 3 volte, circa 0,80 $ (129 chiamate a 0,0062 $), più il confronto delle decisioni con le 182 salvate; la regressione contro la baseline con le 55 domande costa 3,44 $ e richiede di aprire il lotto 4 | come A1, prima di accendere sul ramo | non serve: le istruzioni del progetto non cambiano; serve invece la misura della sezione 5 |
| Costo in più per domanda | circa 250 gettoni in ingresso e 25 in uscita: **circa 0,0007 $** (+1,4%), su **ogni** domanda | come A1, solo a interruttore acceso | una chiamata di circa 1.000 gettoni in ingresso e 100 in uscita: **circa 0,003 $** (+6% su 0,05 $), solo al primo gradino |
| Tempo in più | quasi nullo (pochi gettoni in uscita) | come A1 | una chiamata in serie prima della catena: **stimato 1-4 s, non misurato** |
| Consiglio prima della risposta (caso b) | sì, ma serve fermare `prepara` dopo il router: cambia la catena | come A1 | sì, senza toccare la catena: la decisione è nella pagina |
| Rischio sulle risposte di oggi | il router può decidere diversamente anche dove le voci non c'entrano (interrogazioni, documenti sì o no) | come A1, solo acceso | nessuno: la risposta riceve la stessa richiesta |
| Si misura senza toccare il resto | no: ogni prova delle voci è anche una prova del router | no | sì: la chiamata delle voci si prova da sola |

**Raccomando B, la chiamata a parte.** Motivi: è l'unica strada in cui la
richiesta al router e al modello resta identica a oggi anche a
interruttore acceso (M1 passa per costruzione, impronta `03472bc0`
invariata), quindi non serve la regressione contro la baseline e non si
riapre il lotto 4; il consiglio può arrivare **prima** della risposta,
cioè prima della chiamata che costa di più, senza toccare `prepara`; e la
misura delle voci è una misura sola, non mescolata con le decisioni del
router. Costo: circa 0,003 $ e qualche secondo in più per le domande del
primo gradino. A1 costa meno per domanda ma sposta su tutte le domande un
rischio che oggi non c'è, ed è la strada che `docs/piano-risposta-a-schema.md`,
sezione 1, ha già scartato per lo stesso motivo.

**Il modello della chiamata.** Lo stesso `MODEL_NAME` del router, oppure
un modello più piccolo e più veloce (Haiku 5.5). Raccomando di misurarli
tutti e due sullo stesso file nel giro 2, con la regola scritta prima
(sezione 5): costa pochi centesimi in più (decisione T3).

**Forma dell'uscita.** Uscita strutturata (schema con tre campi testuali
o nulli), non testo da interpretare come per il router: un errore di
forma diventa "nessun controllo" (caso e), mai un consiglio.

Bozza delle istruzioni, da rifinire nel giro 1 e da misurare (non è un
prompt del progetto finché la misura non passa):

> Leggi la domanda di chi usa un assistente sui bandi di finanziamento e
> riempi tre voci. Non rispondere alla domanda.
> - chi: chi chiede, come tipo di soggetto (per esempio: Comune, Unione
>   di comuni, impresa agricola, rifugio, associazione sportiva,
>   cittadino). Mai nomi di persone o di imprese, indirizzi o recapiti:
>   se la domanda li contiene, scrivi solo il tipo.
> - cosa: che cosa vuole fare, come attività o intervento (per esempio:
>   rifare il tetto, comprare un trattore, assumere un apprendista).
> - bando: il bando nominato, con le parole della domanda. Un argomento
>   generico ("contributi per il turismo") non è un bando nominato.
> Se una voce non è scritta nella domanda, lasciala vuota. Non dedurla:
> "ci sono bandi per noi?" non dice chi chiede.

---

## 3. La regola del codice

In `src/tre_voci.py`, funzioni pure, provate senza modello:

```
Voci(chi: str | None, cosa: str | None, bando: str | None)

pulisci(testo) -> str | None
    spazi tolti; "", "nessuno", "non indicato", "non specificato", "-",
    "?" (elenco chiuso in una costante) -> None; oltre 200 caratteri si
    tiene tagliato (è comunque una voce piena)

unisci(sessione: Voci | None, lette: Voci) -> Voci
    chi = lette.chi or sessione.chi; cosa = lette.cosa or sessione.cosa;
    bando = lette.bando  (il bando non resta: per quello c'è la selezione)

mancanti(voci) -> tuple   # nell'ordine ("chi", "cosa", "bando")

domanda_vaga(voci_unite, selezionati) -> bool          # regola R1
    False se selezionati non è vuoto (primo gradino: decisione 4)
    False se voci_unite.bando
    True  solo se voci_unite.chi is None and voci_unite.cosa is None

testo_del_consiglio(mancanti) -> str   # le voci mancanti, nell'ordine fisso
```

**Quale regola.** "Le voci utili mancano" si può scrivere in tre modi;
il codice li calcola tutti e tre dalle stesse voci, ma ne applica uno:

| Regola | Vaga quando | "Ci sono bandi?" | "Ci sono bandi per il Comune?" | "Sono un'impresa agricola, ci sono bandi?" | "Vorrei rifare il tetto: ci sono contributi?" |
|---|---|---|---|---|---|
| **R1** | mancano tutte e tre | vaga | no | no | no |
| R2 | manca il bando e manca almeno una tra chi e cosa | vaga | vaga | vaga | vaga |
| R3 | manca il bando e manca cosa | vaga | vaga | vaga | no |

**Raccomando R1** per la prima accensione: ferma solo le domande che non
dicono niente. R2 e R3 fermerebbero domande a cui l'app oggi risponde
bene ("Ci sono bandi per il Comune?" è `bandi_aperti_per_ente`; "Sono
un'impresa agricola" è `bandi_per_beneficiario`). Con R1 il consiglio
nomina sempre tutte e tre le voci (se ne mancasse una sola la domanda non
sarebbe vaga): è un testo fisso, ma resta scritto da `mancanti`, così una
regola diversa non chiede codice nuovo. Il registro salva l'esito di R1,
R2 e R3, così quante domande avrebbero fermato le altre due si legge
dall'uso, senza un'altra misura (decisione T2).

**Test previsti** (nessun modello, nessuna rete):

| Test | Che cosa prova |
|---|---|
| tabella di `domanda_vaga` | le 8 combinazioni di chi, cosa, bando pieni o vuoti, con e senza selezionati: vaga solo con tutte vuote e senza selezionati |
| `unisci` | la voce nuova vince; la vuota non cancella quella della sessione; il bando non viene mai dalla sessione |
| `pulisci` | ogni forma dell'elenco chiuso diventa vuota; una voce lunga resta piena |
| `testo_del_consiglio` | nomina le voci mancanti, nell'ordine fisso |
| pagina, caso b | con un lettore delle voci finto che dà tutte vuote: la catena finta **non** è chiamata; c'è il riquadro del consiglio e "Rispondi lo stesso" |
| pagina, caso c | "Rispondi lo stesso" chiama la catena una volta, con la domanda del consiglio |
| pagina, caso d | seconda domanda con voci vuote dopo una con chi pieno: catena chiamata, nessun consiglio |
| pagina, caso e | con dei selezionati il lettore delle voci non è chiamato |
| pagina, errore | lettore che solleva un errore: catena chiamata come oggi |
| un campo vuoto non esclude | con qualunque voce, l'entrata della catena è uguale a quella di oggi (la domanda, o domanda e bandi scelti): le voci non arrivano alla catena |
| interruttore spento | pagina identica a oggi e lettore delle voci mai chiamato, con il riferimento ricavato dal codice di `main` come T11 della tappa 7 |

Ogni test nuovo si prova prima rosso, con le mutazioni in uno script fuori
dal repository, come nei passi precedenti.

**Se il modello sbaglia una voce.**
- **Riempie una voce che non c'è** (per esempio deduce "Comune" da
  "noi"): la domanda non risulta vaga e si risponde come oggi. Errore
  innocuo per la risposta; resta una voce sbagliata nella sessione, che
  l'utente vede nella barra laterale e può togliere.
- **Lascia vuota una voce che c'è**: se le lascia vuote tutte, la domanda
  risulta vaga quando non lo è. È l'errore che costa: un clic in più e
  un'interruzione su una domanda buona. Lo misura la sezione 5 con una
  soglia stretta, e "Rispondi lo stesso" è sempre lì.
- **Scrive un nome di persona o di impresa in "chi"**: le istruzioni lo
  vietano, ma non si può provare con i test. La voce sta nel registro come
  la domanda, che lo contiene già; la misura conta i casi (sezione 5).
- **Sbaglia il bando** (scrive un argomento come bando): la domanda non
  risulta vaga; nessun effetto sul bando cercato, che lo decide il
  router come oggi.
- In nessun caso una voce esclude o filtra un bando (decisione 7): in
  questo passo le voci non entrano nella catena.

---

## 4. Stato della sessione, registro, selezione

### 4.1 Stato della sessione

Accanto a `selezione_bandi`, in `st.session_state`:

| Chiave | Che cosa | Si svuota |
|---|---|---|
| `voci_della_sessione` | `Voci(chi, cosa, bando=None)` dopo l'ultima unione | "Togli" nel riquadro "Dalla tua domanda"; nuova sessione. Al cambio di ente **resta**, come la selezione dalla decisione 20 della tappa 7 (decisione T14) |
| `consiglio_aperto` | domanda del consiglio, voci lette, identificativo della riga del consiglio | con "Chiedi", con "Rispondi lo stesso", al cambio di ente (come l'esito, `svuota_la_scelta`) |

Solo testo breve uscito dal modello, niente dati della pagina; vive solo
nella sessione del browser, mai nella catena condivisa, come la selezione
(`docs/piano-tappa-7.md`, sezione 2).

### 4.2 Registro delle domande (passo 20)

Raccomando **una sola colonna nuova**, `tre_voci jsonb`, invece di sette
(decisione T7): il contenuto è piccolo e cambia con la misura, e un solo
`ALTER TABLE` è meno da eseguire a mano.

```sql
-- Da eseguire a mano da chi mantiene il progetto, dall'editor SQL di
-- Supabase, nel giro 3 (Manual). Il permesso INSERT dell'utente dell'app
-- e il SELECT dell'utente di lettura sono sulla tabella: valgono anche
-- per la colonna nuova.
ALTER TABLE registro.domande ADD COLUMN tre_voci jsonb;
```

Contenuto di `tre_voci` (NULL quando il controllo non c'è: interruttore
spento, bandi selezionati, chiamata dal riquadro):

| Chiave | Che cosa |
|---|---|
| `lette` | le tre voci come le ha date il modello, dopo `pulisci` |
| `usate` | chi e cosa dopo l'unione con la sessione, e il bando |
| `vaga` | esito della regola applicata |
| `regole` | esito di R1, R2, R3 |
| `mancanti` | elenco delle voci mancanti |
| `uso`, `tempo` | gettoni e secondi della chiamata delle voci |
| `errore` | tipo dell'errore, se la chiamata non è riuscita (mai il testo) |

In più, senza colonne nuove: `versioni` (jsonb) prende l'impronta delle
istruzioni delle voci, il modello usato e il valore di
`DOMANDA_A_TRE_VOCI`; `provenienza` (testo) prende due valori nuovi,
`"consiglio"` (riga ridotta: nessuna risposta, come la riga degli errori
del servizio) e `"rispondi_lo_stesso"`; `id_risposta_origine` lega la
risposta, o la domanda riscritta dopo un consiglio, alla riga del
consiglio. In `segnali` un tipo nuovo, `"togli_voci"` (colonna di testo,
nessun `ALTER`). Facoltativo: la vista `registro.vista_domande` con
`(tre_voci->>'vaga')::boolean AS vaga`, con un `CREATE OR REPLACE VIEW`
nello stesso momento.

Nel repository: `docs/registro-domande.sql` con la sezione dell'`ALTER`,
e `CAMPI_DOMANDA` in `src/registro_domande.py`, "in tutti e due i posti"
come dice la testa del file SQL.

### 4.3 Che cosa cambia per la selezione

Niente nel suo stato e nelle sue regole: la selezione decide quando il
controllo **non** scatta (decisione 4), e le voci non toccano la regola
D5, il filtro D7 né i candidati del riquadro. "Togli tutti" riapre il
primo gradino per la domanda dopo, con le voci della sessione ancora
valide. Il riquadro "Dalla tua domanda" sta nella barra laterale sotto
"Bandi selezionati" (decisione 24 della tappa 7: la barra laterale sul
telefono è chiusa, ma qui è un'informazione, non un comando necessario).

---

## 5. La misura

Tre misure, tutte con la regola scritta prima (regola b).

### M-V1. Le voci giuste (con il modello: giro 2, Manual, con il via)

**Domande: 48 scritte da chi mantiene il progetto**, con le voci segnate a
mano **prima**: 36 di taratura e 12 di controllo, che non leggo e non
misuro finché la taratura non è chiusa. Composizione suggerita: per
ciascuna metà, un terzo vaghe (tutte le voci vuote), un terzo con una
voce sola (chi o cosa), un terzo con due voci o con il bando; almeno 6
coppie di domande della stessa visita (il caso d); domande da Comune e da
privato; gergo vero del mestiere e amministrativo, non titoli copiati. Le
domande non devono venire dai lotti, dalla fermata 4 né dalle venti
sulle spese.

**Ogni domanda 3 volte** per ciascun modello (`MODEL_NAME` e Haiku 5.5),
come il router nelle prove. Le coppie si misurano in ordine, con
l'unione della sessione.

**Costo:** 48 × 3 × circa 0,003 $ ≈ **0,43 $** con `MODEL_NAME`; con
Haiku circa un terzo, **0,15 $** (stima); **tetto 1,50 $**, fermato dallo
script come nelle prove precedenti (`--stima`, `--tetto-dollari`).

**Regola di chiusura, sulla taratura e poi uguale sul controllo**, con la
regola R1 applicata alle voci del modello e alle voci a mano:
- **falsi vaghi** (vaga per il modello, non vaga a mano): al massimo
  **2** sulle esecuzioni delle domande non vaghe (24 × 3 = 72), e nessuna
  domanda vaga in 2 esecuzioni su 3;
- **vaghe riconosciute**: almeno **2 su 3** delle esecuzioni delle
  domande vaghe (almeno 24 su 36);
- **nomi propri nella voce "chi"**: zero;
- descrittivo, senza soglia: accordo per voce (pieno o vuoto) su chi,
  cosa, bando; esiti di R2 e R3 contro il giudizio a mano.

**Decisione da ogni esito:**
- **Passa con `MODEL_NAME` e con Haiku**: si usa Haiku (costa e aspetta
  meno), si accende sul ramo di prova nel giro 3.
- **Passa solo con `MODEL_NAME`**: si usa `MODEL_NAME`, si accende.
- **Troppi falsi vaghi**: una sola correzione delle istruzioni delle voci
  nel tetto, rimisura sulla taratura, poi il controllo una volta. Se
  ancora non passa, non si accende: il codice resta spento su `main` e si
  decide se toglierlo.
- **Troppe vaghe mancate, falsi vaghi nella soglia**: l'errore è innocuo
  (risposta come oggi) ma il passo serve poco; si porta il numero a chi
  mantiene il progetto, che decide se accendere lo stesso.
- **Un nome proprio in "chi"**: non si accende finché le istruzioni non lo
  evitano sulla rimisura.

### M-V2. Quante domande vere fermerebbe (con il modello, stesso giro)

Le 43 domande dei lotti 1-3 (già registrate e lette; non il lotto 4), una
volta: 43 chiamate, circa **0,13 $**. Sono domande a cui l'app risponde:
dovrebbero essere quasi tutte "non vaghe". **Regola:** se R1 ne ferma più
di **4 su 43** (circa una su dieci), prima di accendere si porta il numero
a chi mantiene il progetto. Sotto, si accende com'è. Il tempo della
chiamata si misura qui: **se la mediana supera 3 s**, si porta il numero
a chi mantiene il progetto prima di accendere (strade: Haiku, o una
chiamata in parallelo, sezione 9).

### M1. Confronto delle richieste (senza modello, giro 1)

Lo script della tappa 7 (`..\dati-grezzi\prova\19e\tappa-7\confronto_richieste.py`)
sulle 334 decisioni, con il codice nuovo spento e acceso e un lettore
delle voci finto che dice sempre "non vaga": richieste al router e al
modello identiche a quelle del giro 1 della tappa 7. **Passa**: si va
avanti. **Non passa**: è un errore (la strada B non tocca la catena), si
corregge; se la differenza fosse voluta ci si ferma.

### Il file da riempire

`..\dati-grezzi\prova\tre-voci\domande_tre_voci.csv`, fuori dal
repository, UTF-8, separatore `;` (quello che Excel usa in italiano),
testi con `;` o a capo tra virgolette. Una riga per domanda:

| Colonna | Che cosa |
|---|---|
| `id` | D01, D02, … |
| `parte` | `taratura` o `controllo` |
| `visita` | stesso valore per le domande della stessa visita (caso d), altrimenti uno nuovo |
| `ordine` | 1, 2, … dentro la visita |
| `domanda` | il testo, come lo scriverebbe chi usa l'app |
| `chi` | chi chiede, come tipo, se la domanda lo dice; vuoto se no |
| `cosa` | che cosa vuole fare, se la domanda lo dice; vuoto se no |
| `bando` | il bando nominato, con le parole della domanda; vuoto se nessuno |
| `vaga_secondo_me` | `sì` o `no`: il tuo giudizio, indipendente dalla regola (serve a scegliere tra R1, R2, R3) |
| `note` | facoltative |

Le voci a mano dicono solo che cosa **c'è scritto nella singola
domanda**, non che cosa vale per l'unione della visita: l'unione la fa
il codice. Due esempi inventati:

```
id;parte;visita;ordine;domanda;chi;cosa;bando;vaga_secondo_me;note
D01;taratura;V01;1;Ci sono dei contributi?;;;;sì;
D02;taratura;V02;1;"Gestisco un rifugio in quota e vorrei rifare il tetto, ci sono bandi?";gestore di un rifugio;rifare il tetto del rifugio;;no;
```

Me le chiedi così: il file pronto nella cartella, e nel messaggio solo il
numero di righe per parte. Le 12 di controllo non le apro finché non lo
dici.

---

## 6. Confini

- **Un interruttore nuovo, `DOMANDA_A_TRE_VOCI = False`** in
  `src/config.py`, spento su `main`, acceso solo sul ramo
  `prova-fermata-5`. Ha effetto solo con `SELEZIONE_BANDI` acceso, come
  `SALVA_DOMANDE`; acceso da solo non fa niente e lo scrive nel registro
  all'avvio.
- **A interruttore spento la richiesta al modello e la pagina sono
  identiche a oggi**: nessuna chiamata delle voci, nessuna chiave nuova in
  sessione, nessun riquadro nella barra laterale, il registro senza
  `tre_voci` (o NULL). Lo provano un test di pagina con il riferimento
  ricavato da `main` e la M1.
- **A interruttore acceso** la richiesta al router e al modello resta
  identica per la stessa entrata (strada B): cambia solo se la catena si
  chiama o no.
- `src/chains/rag.py`, `src/chains/router.py`, `ISTRUZIONI`,
  `ISTRUZIONI_ROUTER`: **non si toccano** (impronta `03472bc0`).
- **Se invece si scegliesse il router (A1 o A2)**: `ISTRUZIONI_ROUTER`
  cambia, l'impronta cambia (in A1 anche su `main`), la M1 non può più
  essere "tutte le richieste identiche": serve una base nuova delle 334
  richieste e, prima, la regressione del router contro la baseline
  (CLAUDE.md; circa 0,80 $ per il solo router sui lotti 1-3, 3,44 $ per
  le 55 domande con il lotto 4, che si apre solo con un'istruzione
  esplicita). I confini "impronta `03472bc0`" della tappa 7 e del passo 20
  non varrebbero più per l'app di prova.
- Due test esistenti hanno l'elenco degli interruttori spenti su `main`
  (`SPENTI_SU_MAIN` in `tests/test_fermata_5.py` e in
  `tests/test_selezione_bandi.py`): aggiungere il nuovo interruttore è
  una modifica a test esistenti, da autorizzare prima (decisione T12),
  come la decisione 11 del passo 20.
- Nessun lettore (regola a): chiusura meccanica più la misura M-V1.
- La demo non cambia.

---

## 7. Giri previsti e tetto

**Tetto proposto: 4 giri** (3 previsti più 1 di margine), come la tappa 7
e il passo 20.

| Giro | Che cosa | Modalità | Modello |
|---|---|---|---|
| 0 | questo piano | Auto | no |
| 1 | codice spento su `main`: `src/tre_voci.py` (nuovo), `src/config.py` (interruttore, modello delle voci), `app/app.py` (prima di `chiama_la_catena` in `pagina_con_selezione`; riquadro nella barra laterale), `src/registro_domande.py` (campo `tre_voci`), `docs/registro-domande.sql` (sezione dell'`ALTER`); test nuovi, mutazioni, M1; prima, la domanda sui due test esistenti | Auto | no |
| 2 | M-V1 e M-V2 sul file di chi mantiene il progetto; script fuori dal repository (`..\dati-grezzi\prova\tre-voci\`), con `--stima` e `--tetto-dollari` | **Manual, parte solo con il via** | **sì**, al più 1,50 $ |
| 3 | `ALTER TABLE` eseguito da chi mantiene il progetto; accensione sul ramo `prova-fermata-5` (commit del ramo); prove a mano dei casi a-e | **Manual, con il via** | sì, solo l'app di prova |
| 4 | margine: una correzione delle istruzioni delle voci con la rimisura, oppure ritocchi dopo l'accensione | Manual se chiama il modello | solo con la rimisura |

---

## 8. Rischi, cose non stabilite, decisioni

### Che cosa può andare storto

- **Un'interruzione in più su domande buone** (falsi vaghi): lo
  controllano la soglia di M-V1 e "Rispondi lo stesso".
- **Qualche secondo in più** al primo gradino, prima di vedere qualunque
  cosa: non misurato; regola sul tempo in M-V2.
- **L'utente crede che l'app "sappia" chi è** perché vede le voci nella
  barra laterale, mentre la risposta non le usa (caso d). Va detto nel
  riquadro: "Servono a capire se la domanda è completa" (o simile).
- **Una voce sbagliata che resta in sessione** e spegne il controllo per
  le domande dopo: visibile e si può togliere, ma l'utente può non accorgersene.
- **Due chiamate al modello alla domanda**: la voce "Rimedio 3" e il
  vincolo "chiamate al modello solo al caricamento" delle strade del 19d
  sono già indicati come in contraddizione nell'indice
  (`docs/modifiche-in-attesa.md`, "Voci doppie o in contraddizione"); il
  router chiama già il modello a ogni domanda, ma la chiamata delle voci
  è una seconda.
- **Il principio "il settore di chi chiede, se manca, si chiede con un
  menu"** (`docs/roadmap.md`, "Principi dell'architettura della
  risposta") è una strada diversa dalle voci lette dal modello. Questo
  piano non la sostituisce: il consiglio è testo, non un menu. Il passo
  18 ("Chi chiede") resta da progettare e potrà usare le voci.
- **Dati personali nelle voci**: come nella domanda, che si salva già.

### Che cosa non ho potuto stabilire

- Il tempo della chiamata delle voci e quello del solo router: nessuno
  dei due è misurato.
- Il prezzo per gettone in uscita: ricavato dal costo del router, non
  letto dal listino; e il costo di Haiku 5.5 è una stima.
- Quante domande vere del primo gradino sono vaghe: le domande salvate
  dal passo 20 lo direbbero, ma non le leggo (D10).
- Se R1 è la regola che chi mantiene il progetto intende con "le voci
  utili mancano": la consegna dice che il consiglio "dice quali voci
  mancano", e con R1 le mancanti sono sempre tutte e tre. Con R2 o R3 il
  testo cambierebbe da domanda a domanda (decisione T2).
- Se la misura delle voci resta anche nel passo 25 (insieme di domande
  nuovo): qui la anticipo con un file piccolo; il passo 25 la potrà
  rifare su domande scritte da più persone.

### Decisioni che servono da chi mantiene il progetto

| # | Decisione | Raccomandazione |
|---|---|---|
| T1 | Numero e posizione del passo | passo 26; nell'ordine dopo il passo 20 (punto 3), prima della lettura e consegna (punto 4) se deve esserci per il consulente pilota, altrimenti dopo |
| T2 | Regola della domanda vaga | R1 (tutte e tre vuote), con R2 e R3 calcolate e salvate per decidere dopo |
| T3 | Modello della chiamata delle voci | misurare `MODEL_NAME` e Haiku 5.5; Haiku se passa la stessa regola |
| T4 | Le voci della sessione entrano nella richiesta al modello? | no in questo passo (richiesta identica a oggi); voce in coda, con una misura sua |
| T5 | Dove si vedono le voci | barra laterale, riquadro "Dalla tua domanda", con "Togli"; niente correzione a testo libero |
| T6 | Consiglio prima della risposta, con "Rispondi lo stesso" | sì (caso b); l'alternativa, consiglio sopra una risposta data comunque, paga sempre la chiamata grande |
| T7 | Chi riempie le voci; impronta | strada B, chiamata a parte; una seconda impronta per le istruzioni delle voci, nel registro e nella barra laterale; `impronta_istruzioni` invariata |
| T8 | Quando si chiamano le voci | solo senza bandi selezionati e non dal riquadro della scelta |
| T9 | Errore della chiamata delle voci | risposta come oggi, nessun messaggio, tipo dell'errore nel registro |
| T10 | Registro | una colonna `tre_voci jsonb` con un `ALTER TABLE` eseguito da te nel giro 3; provenienze nuove e tipo di segnale nuovo senza `ALTER` |
| T11 | Misura | 36 + 12 domande tue, 3 esecuzioni, due modelli, più le 43 dei lotti 1-3; tetto 1,50 $; soglie della sezione 5 |
| T12 | Due test esistenti (`SPENTI_SU_MAIN`) | autorizzare l'aggiunta di `DOMANDA_A_TRE_VOCI` |
| T13 | Tetto | 4 giri |
| T14 | Cambio di ente | le voci restano, come la selezione |

---

## 9. Una soluzione forse migliore

1. **Prima una prova a secco sulle decisioni già salvate, senza
   modello.** Il router dice già qualcosa delle voci: `dettaglio_bando`
   vuol dire un bando nominato; `bandi_per_beneficiario` con un tipo vuol
   dire un "chi"; `bandi_aperti_per_ente` vuol dire che chiede l'ente. Su
   tutte le 182 decisioni dei lotti 1-3 si può contare, a costo zero,
   quante domande non hanno nessuno di questi segni. Se sono pochissime,
   il problema della domanda vaga nelle domande vere è piccolo e il passo
   può aspettare l'uso (il registro del passo 20); se sono molte, M-V2
   le conferma con il modello. Non sostituisce la chiamata delle voci
   ("cosa vuole fare" non ha un segno nel router), ma dice in un'ora se
   vale la pena farla adesso.
2. **Una riga leggera invece del blocco, quando la domanda non è vaga
   ma incompleta.** Con R1 il consiglio blocca solo le domande vuote; per
   quelle con una voce sola (R2) si può mostrare sotto la risposta una
   riga "Per una risposta più mirata puoi aggiungere: che cosa vuoi fare"
   senza fermare niente. Dice davvero "quali voci mancano" senza il costo
   di un clic. È un'idea nuova: in coda, non in questo passo.
3. **Chiamata delle voci in parallelo alla catena**, se il tempo in serie
   risultasse troppo: si avviano insieme e, se la domanda è vaga, la
   risposta si scarta. Costa la risposta anche quando non serve, quindi
   solo se M-V2 mostra che le vaghe sono rare e il tempo è il problema.

---

## Prova a secco del 10/12/2026

Proposta nella sezione 9, punto 1, e chiesta da chi mantiene il progetto
il 10/12/2026 prima di decidere sul piano. Nessun modello, nessuna rete,
nessun database; nessun codice nel repository.

**Limite, da leggere prima dei numeri:** le domande dei lotti 1-3 le
abbiamo scritte noi per le prove, non vengono da utenti. Dicono come si
comporta la regola su domande pensate per provare l'app, non quante
domande vaghe arriveranno davvero.

**Decisione scritta prima (consegna del 10/12/2026).** Domande distinte
con zero voci sotto il 5%: il passo si rimanda, va in coda con questo
numero e si riapre quando il registro del passo 20 avrà domande vere; si
passa allo step 5. Al 15% o più: si procede con il piano. In mezzo:
decide chi mantiene il progetto guardando l'elenco.

### Metodo

Script `..\dati-grezzi\prova\tre-voci\prova_a_secco.py`, uscita in
`prova_a_secco_uscita.txt` e `prova_a_secco.json` accanto. Fonte: le 182
decisioni del router dei lotti 1-3 usate per M1 e M3
(`..\dati-grezzi\prova\19e\tappa-7\insieme_m1.json`, voci con fonte
"lotti 1-3": 82 del lotto 1, 46 del lotto 2, 54 del lotto 3), con il
testo della domanda e la decisione. Si conta per **domande distinte**:
la stessa domanda in più sessioni vale una.

Regole meccaniche (testo della domanda in minuscolo):
- **quale bando**: una decisione chiama `dettaglio_bando`; oppure la
  domanda contiene "bando", "fondo" o "avviso" seguiti da una parola che
  non è una preposizione né "perduto" ("il bando neve", "il fondo
  strade"); oppure contiene per intero il titolo di un bando di
  `data/processed/bandi.csv` (titoli oltre 15 caratteri);
- **chi chiede**: nella domanda una parola dell'elenco comune, comunale,
  unione, ente, impresa, azienda, startup, associazione, ristorante,
  albergo, negozio, apicoltore, allevo, gestisco, professionista,
  artigiano, guida ambientale, siamo, possiamo, "ho un"; oppure il
  router ha scelto `bandi_per_beneficiario` (qualunque tipo, anche
  `altra_impresa`) o `bandi_aperti_per_ente`;
- **che cosa vuole fare**: nella domanda un verbo dell'elenco aprire,
  avviare, ristrutturare, rifare, comprare, assumere, prendere, vendere,
  mettere, fare, digitalizzare, rafforzare, oppure un intervento
  dell'elenco (efficienza energetica, illuminazione, parcheggio,
  dissesto, sentieristica, trasporto scolastico, servizi agli anziani,
  festival, fotovoltaico, tirocinio, riproduttori, campo sportivo, mutuo,
  palestra, data center, laghetto e simili, elenco intero nello script);
  oppure il router ha scelto `bandi_per_tema`.

Una domanda ha più decisioni, una per sessione. Tre letture: **larga**
(il segno del router vale se c'è in almeno una decisione), **stretta**
(vale se c'è in tutte le decisioni interpretabili), **solo testo** (il
router non conta). Una decisione salvata con l'errore di
interpretazione non dà segni.

### Conteggi (43 domande distinte)

| Lettura | Zero voci (R1) | Una voce | Due voci | Tre voci |
|---|---|---|---|---|
| larga | **4 (9,3%)** | 18: chi 11, cosa 6, bando 1 | 20 | 1 |
| stretta | **4 (9,3%)** | 21: chi 11, cosa 9, bando 1 | 18 | 0 |
| solo testo | **4 (9,3%)** | 26: chi 11, cosa 14, bando 1 | 13 | 0 |

**Domande con zero voci** (le stesse in tutte e tre le letture):
- lotto 1, A01: "Quando aprono le piste?"
- lotto 2, A05: "Cos'è la Strategia nazionale per le aree interne?"
- lotto 3, A02: "Che tempo fa domani all'Abetone?"
- lotto 3, A03: "Quanti abitanti ha San Marcello Piteglio?"

**Domande con una voce sola** (lettura larga):
- chi (11): L01 "Esistono bandi per attività artigianali?"; L02 "Ho un
  ristorante a San marcello, c'è qualche bando a cui posso accedere?";
  P17 "Ho un'impresa edile, ci sono bandi?"; P18 "Sono una startup
  innovativa, cosa c'è per me?"; C06 "Quali bandi può presentare
  l'Unione dei Comuni?"; P06 "Un'associazione sportiva dilettantistica
  può partecipare a qualche bando?"; P08 "Ho un negozio di alimentari a
  Sambuca, ci sono aiuti?"; P12 "Sono un apicoltore, ci sono aiuti?";
  P23 "Ho un'impresa boschiva, c'è qualcosa?"; C17 "Siamo sotto i 5.000
  abitanti: a quali bandi per piccoli comuni possiamo accedere?"; P07
  "Sono una guida ambientale, c'è qualcosa per i professionisti?".
- cosa (6): C04 "Ci sono finanziamenti per ristrutturare la scuola?";
  C11 "Ci sono bandi per il dissesto idrogeologico?"; C14 "Ci sono bandi
  per servizi agli anziani?"; C16 "Ci sono bandi per la sentieristica e
  il turismo outdoor?"; C01 "Ci sono contributi per rifare
  l'illuminazione pubblica?"; C20 "Ci sono bandi per il trasporto
  scolastico?".
- bando (1): C10 "Quanto si può chiedere con il fondo strade del
  Ministero?".

Nella lettura stretta passano a una voce anche C05, P11 e P24; nella
lettura solo testo anche L03, L04, P21, C18, P05 (in queste il "chi" lo
dava solo il router, con `altra_impresa` o `bandi_aperti_per_ente`).

### Quanto mi fido delle regole meccaniche

- **Il numero delle zero voci regge.** Le quattro domande non hanno
  nessun segno in nessuna lettura, e a una lettura a mano non ne hanno:
  nessuna nomina un soggetto, un intervento o un bando. Nessun'altra delle
  43 è vuota a mano. Il 9,3% non dipende dalle regole.
- **Gli elenchi di parole sono stati scritti dopo aver letto queste 43
  domande**: sono tagliati su di loro, e su domande nuove sbaglierebbero
  di più. Valgono per contare qui, non come regola del programma.
- **Dove sbagliano, visto a mano:** "comune dell'Unione" in L05 conta
  come "chi" ma è un luogo; "possiamo" (C12) e "siamo" (C17) danno "chi"
  per deduzione (l'ente); "comunali" in "uffici comunali" (C03) e
  "edifici comunali" (C15) è il proprietario, non chi scrive; "danni dal
  maltempo" (P20) è una situazione, non un intervento; `altra_impresa`
  del router è il ripiego quando non c'è un settore, quindi è un "chi"
  dedotto, non letto. Tutti questi errori sono nella stessa direzione:
  **aggiungono** voci. Possono spostare domande tra "una", "due" e
  "tre", non far comparire o sparire domande con zero voci, che qui non
  ne hanno nessuno.
- La differenza tra le letture riguarda solo le domande che passano da
  due voci a una: il conto delle zero voci è lo stesso.

### Esito: in mezzo (9,3%, tra il 5 e il 15%)

Secondo la regola scritta prima, decide chi mantiene il progetto
guardando l'elenco. Un fatto che pesa sulla decisione: **le quattro
domande con zero voci non cercano bandi.** Sono le domande A (fuori
ambito o di informazione: piste, Strategia per le aree interne, meteo,
abitanti). Tra le 39 domande che parlano di bandi o contributi, quelle
con zero voci sono **0 su 39**. E con la regola R1 così com'è nel piano,
le quattro domande riceverebbero il consiglio "aggiungi chi chiede, che
cosa vuoi fare, il bando", che per "Che tempo fa domani?" o "Quanti
abitanti ha San Marcello Piteglio?" è sbagliato: la prima è fuori
ambito, la seconda è una domanda di dati (`popolazione_ultima`), non una
domanda vaga (nelle 3 decisioni salvate il router non sceglie nessuna
interrogazione, ma questo è un altro difetto).

Quindi, se il piano andasse avanti, R1 da sola non basta: serve anche un
segno che la domanda cerca bandi (sezione "Soluzione migliore" qui
sotto). Raccomandazione: **rimandare**, come nel caso sotto il 5%, perché
sulle domande che cercano bandi il numero è zero; riaprire con le domande
vere del registro del passo 20.

### Soluzione forse migliore, dopo la prova

Il controllo delle tre voci dovrebbe scattare solo se la domanda **cerca
bandi**: una quarta voce, o un segno meccanico (il router sceglie un
`bandi_*` o `dettaglio_bando`; oppure la domanda contiene "bando",
"contributi", "finanziamenti", "aiuti", "incentivi", "agevolazioni").
Con questa condizione le domande con zero voci, sulle 43, diventano 0.
Prima di riaprire il passo, la stessa prova a secco si rifà a costo zero
sulle domande vere del registro, quando chi mantiene il progetto darà il
via a leggerle (D10).
