"""Il valore estratto nella sua prova: due controlli meccanici, solo misura.

Uso:
    python -m scripts.diagnostica.controlla_valore_prova [--csv USCITA]

Regole, definizioni e regola di chiusura: docs/controllo-valore-nella-prova.md.
In breve, per date, importi e percentuale dei bandi:

Misura 1, sulla prova salvata dal modello (risposte grezze in
dati-grezzi/estrazioni, colonna frase di scadenze_bando):
- C1: il valore compare nella sua prova;
- C2: la prova contiene piu' di un importo (o piu' di una percentuale).

Misura 2, sulla pagina salvata, per i valori senza prova salvata:
- C1p: il valore compare nel testo pulito della pagina;
- C2p: almeno una frase della pagina che contiene il valore contiene piu'
  di un importo (o piu' di una percentuale).

Il confronto e' quello del verificatore (presente su valori); nessun
confronto nuovo. Lo script legge e stampa: non scrive nei CSV, nel
database, su Chroma, non chiama modelli e non usa la rete. Con --csv
scrive tutte le righe in un file a parte.

Le pagine di Cultura e Sport Missione Comune si leggono senza la sezione
delle domande frequenti (taglia_faq), che non si stampa.
"""

import argparse
import csv
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
from zoneinfo import ZoneInfo

from src.config import DATI_GREZZI_DIR, ESTRAZIONI_DIR, PROCESSED_DIR
from src.estrazione.bandi import interpreta_grezzo, normalizza_valore
from src.estrazione.elenco import nome_file
from src.estrazione.grezzi import nome_sicuro
from src.estrazione.pagina import a_testo, ritaglia
from src.estrazione.proroga import frasi_intere
from src.normalizzazione import numero, valori
from src.verification.controllo import Dato, presente

CAMPI_DATA = ("apertura", "scadenza", "pubblicato_il")
CAMPI_IMPORTO = (
    "costo_min",
    "costo_max",
    "contributo_min",
    "contributo_max",
    "dotazione",
)
CAMPO_PERCENTUALE = "contributo_perc"
CAMPI = CAMPI_DATA + CAMPI_IMPORTO + (CAMPO_PERCENTUALE,)
CAMPI_SCADENZE = ("apertura", "scadenza")

# La data di un file salvato (pagina_*.txt) si legge nel fuso di Roma
FUSO = ZoneInfo("Europe/Rome")

# I bandi le cui pagine hanno la sezione delle domande frequenti da non
# leggere (docs/controllo-dati-contro-avvisi.md, regola del 03/12/2026)
CON_FAQ = frozenset({"cultura-missione-comune-2026", "sport-missione-comune-2026"})
SCHEMA_FAQ = re.compile(r"faq|frequent", re.IGNORECASE)

# --- I 12 bandi del controllo del 03/12/2026 ---

PMI_50 = "bando-2026-pmi-sovvenzioni-per-abbattere-interessi-e-7057d9"
PMI_EU = "bando-2026-pmi-sovvenzioni-per-abbattere-interessi-e-8cd3ac"
PUNTI = "contributi-a-enti-locali-e-ets-per-punti-digitale-fac-8db4be"
DATI = "contributi-agli-enti-locali-per-lo-sviluppo-di-proget-01bfe9"
GENETICHE = "contributi-per-uso-e-gestione-sostenibile-delle-risor-9d883c"
CULTURA = "cultura-missione-comune-2026"
SPORT = "sport-missione-comune-2026"
RIEVOCAZIONE = "fondo-rievocazione-storica-2027"
STRADE = "fondo-strade-piccoli-comuni-2026"
PARCHEGGI = "parcheggi-2026"
MUSICA = "sostegno-a-progetti-di-promozione-ed-educazione-music-e81761"
APISTICI = "sostegno-agli-investimenti-strutturali-aziende-apisti-401650"

# Le caselle del 03/12 per i campi di data e importo, ricopiate dalla
# parte 1 di docs/controllo-dati-contro-avvisi.md. Chiave: (bando,
# campo) per bandi.csv, (bando, numero della riga) per scadenze_bando.
CASELLE_0312: dict[tuple[str, str], str] = {
    (PMI_50, "apertura"): "U",
    (PMI_EU, "apertura"): "U",
    (PMI_EU, "pubblicato_il"): "U",
    (PUNTI, "apertura"): "S",
    (PUNTI, "scadenza"): "S",
    (PUNTI, "contributo_max"): "U",
    (PUNTI, "dotazione"): "U",
    (PUNTI, "pubblicato_il"): "P",
    (DATI, "apertura"): "S",
    (DATI, "scadenza"): "D",
    (DATI, "dotazione"): "U",
    (DATI, "pubblicato_il"): "P",
    (GENETICHE, "apertura"): "U",
    (GENETICHE, "scadenza"): "U",
    (GENETICHE, "contributo_perc"): "U",
    (GENETICHE, "contributo_min"): "U",
    (GENETICHE, "contributo_max"): "D",
    (GENETICHE, "dotazione"): "U",
    (GENETICHE, "pubblicato_il"): "P",
    (CULTURA, "apertura"): "U",
    (CULTURA, "scadenza"): "U",
    (CULTURA, "dotazione"): "U",
    (SPORT, "apertura"): "U",
    (SPORT, "scadenza"): "U",
    (SPORT, "dotazione"): "U",
    (SPORT, "riga 1"): "U",
    (SPORT, "riga 2"): "U",
    (RIEVOCAZIONE, "apertura"): "P",
    (RIEVOCAZIONE, "scadenza"): "S",
    (RIEVOCAZIONE, "pubblicato_il"): "P",
    (STRADE, "apertura"): "U",
    (STRADE, "scadenza"): "U",
    (STRADE, "costo_max"): "P",
    (STRADE, "dotazione"): "U",
    (STRADE, "pubblicato_il"): "U",
    (PARCHEGGI, "apertura"): "U",
    (PARCHEGGI, "scadenza"): "U",
    (PARCHEGGI, "dotazione"): "U",
    (PARCHEGGI, "pubblicato_il"): "P",
    (MUSICA, "apertura"): "P",
    (MUSICA, "scadenza"): "U",
    (MUSICA, "pubblicato_il"): "U",
    (APISTICI, "apertura"): "U",
    (APISTICI, "scadenza"): "U",
    (APISTICI, "contributo_perc"): "U",
    (APISTICI, "contributo_min"): "D",
    (APISTICI, "contributo_max"): "D",
    (APISTICI, "pubblicato_il"): "P",
}
BANDI_0312 = frozenset(bando for bando, _ in CASELLE_0312)

# Gli attesi: errore -> (bando, campo, controllo che lo deve segnalare)
ATTESI = {
    "E2": (DATI, "scadenza", "C1p"),
    "E3": (GENETICHE, "contributo_max", "C2p"),
    "E4": (APISTICI, "contributo_max", "C2p"),
    "E5": (APISTICI, "contributo_min", "C2p"),
}

SOGLIA_FALSI_ALLARMI = Decimal("0.10")

# --- Confronti: quelli del verificatore ---


def tipo_del_campo(campo: str) -> str:
    """Il tipo del Dato del verificatore per il campo."""
    if campo in CAMPI_DATA:
        return "data"
    if campo == CAMPO_PERCENTUALE:
        return "percentuale"
    if campo in CAMPI_IMPORTO:
        return "importo"
    raise ValueError(f"campo fuori dai controlli: {campo}")


def compare(campo: str, valore: str, testo: str) -> bool:
    """C1 e C1p: il valore del CSV compare nel testo.

    E' il confronto del verificatore: presente(dato, valori(testo)).
    """
    dato = Dato(tipo_del_campo(campo), valore, 0, valore)
    return presente(dato, valori(testo))


# --- Importi e percentuali di un testo (C2, C2p) ---

_NUM = r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?"
_MOLT = r"mila|milion[ei]|mln|miliard[oi]"
_EURO = r"(?:€|\beuro\b|\beur\b)"
_INIZIO = r"(?<![\d.,])"
_FINE = r"(?![\d]|[.,]\d)"

# "€ 30.000", "euro 30.000,00", "Euro. 1.200"
IMPORTO_DOPO_EURO = re.compile(
    rf"{_EURO}\.?\s*{_INIZIO}(?P<n>{_NUM}){_FINE}(?:\s*(?P<m>{_MOLT})\b)?",
    re.IGNORECASE,
)
# "30.000 €", "30.000 euro", "1,2 milioni di euro"
IMPORTO_PRIMA_DI_EURO = re.compile(
    rf"{_INIZIO}(?P<n>{_NUM}){_FINE}(?:\s*(?P<m>{_MOLT})\b)?\s*(?:di\s+)?{_EURO}",
    re.IGNORECASE,
)
# "da 1.200 a 30.000 euro", "tra 50.000 e 100.000 euro": il primo estremo
# e' un importo se lo e' il secondo
INTERVALLO = re.compile(
    rf"\b(?:da|tra)\s+(?:{_EURO}\.?\s*)?{_INIZIO}(?P<n>{_NUM}){_FINE}"
    rf"(?:\s*(?P<m>{_MOLT})\b)?(?:\s*{_EURO})?\s+(?:a|e|ed)\s+",
    re.IGNORECASE,
)


def _valore(cifre: str, moltiplicatore: str | None) -> Decimal | None:
    return numero(f"{cifre} {moltiplicatore}" if moltiplicatore else cifre)


def importi(testo: str) -> set[Decimal]:
    """Gli importi diversi del testo: i numeri accanto a € o "euro", e il
    primo estremo di un intervallo il cui secondo estremo e' un importo.

    Gli anni non entrano: non sono mai accanto a € o "euro". I numeri
    senza simbolo (giorni, mesi, quantita', celle di tabella senza "euro")
    non sono importi.
    """
    trovati: set[Decimal] = set()
    inizi: set[int] = set()
    for schema in (IMPORTO_DOPO_EURO, IMPORTO_PRIMA_DI_EURO):
        for m in schema.finditer(testo):
            n = _valore(m["n"], m["m"])
            if n is not None:
                trovati.add(n)
                inizi.add(m.start())
    for m in INTERVALLO.finditer(testo):
        if m.end() in inizi:
            n = _valore(m["n"], m["m"])
            if n is not None:
                trovati.add(n)
    return trovati


def dello_stesso_tipo(campo: str, testo: str) -> set[Decimal]:
    """Gli importi del testo per un campo di importo, le percentuali per
    contributo_perc."""
    if campo == CAMPO_PERCENTUALE:
        return set(valori(testo).percentuali)
    if campo in CAMPI_IMPORTO:
        return importi(testo)
    raise ValueError(f"campo senza C2: {campo}")


def piu_valori(campo: str, testo: str) -> bool:
    """C2: il testo ha piu' di un importo (o percentuale) diverso."""
    return len(dello_stesso_tipo(campo, testo)) > 1


def ha_c2(campo: str) -> bool:
    return campo in CAMPI_IMPORTO or campo == CAMPO_PERCENTUALE


# --- Terza misura: varianti dichiarate dopo i numeri della misura 2 ---
#
# Fissate dopo aver visto gli esiti della misura 2 sugli stessi 12 bandi
# (docs/controllo-valore-nella-prova.md, "Terza misura"): servono a capire,
# non ad adottare.

RIGHE_VICINE = 3

# "30.000,00", "1.200,00": un numero con i centesimi, anche senza "euro"
CON_CENTESIMI = re.compile(rf"{_INIZIO}(?P<n>\d{{1,3}}(?:\.\d{{3}})*,\d{{2}}){_FINE}")


def compare_v(campo: str, valore: str, testo: str) -> bool:
    """C1v: come compare, ma una data vale anche come giorno e mese senza
    anno ("dal 12 novembre" per 2026-11-12)."""
    if compare(campo, valore, testo):
        return True
    return campo in CAMPI_DATA and valore[5:] in valori(testo).giorni_mese


def importi_estesi(testo: str) -> set[Decimal]:
    """Gli importi di importi(), piu' i numeri con i centesimi."""
    trovati = importi(testo)
    for m in CON_CENTESIMI.finditer(testo):
        n = numero(m["n"])
        if n is not None:
            trovati.add(n)
    return trovati


def piu_valori_vicini(campo: str, valore: str, testo: str) -> bool | None:
    """C2v: nella riga che contiene il valore o nelle RIGHE_VICINE righe
    prima e dopo ci sono piu' importi diversi (importi_estesi) o piu'
    percentuali diverse. None se nessuna riga contiene il valore."""
    righe = testo.splitlines()
    dove = [i for i, riga in enumerate(righe) if compare(campo, valore, riga)]
    if not dove:
        return None
    for i in dove:
        vicine = "\n".join(righe[max(0, i - RIGHE_VICINE) : i + RIGHE_VICINE + 1])
        if campo == CAMPO_PERCENTUALE:
            trovati = set(valori(vicine).percentuali)
        else:
            trovati = importi_estesi(vicine)
        if len(trovati) > 1:
            return True
    return False


# --- Frasi e pagine ---


def frasi(testo: str) -> list[str]:
    """Le frasi del testo pulito: riga per riga, poi frasi_intere."""
    return [f for riga in testo.splitlines() for f in frasi_intere(riga)]


def frasi_col_valore(campo: str, valore: str, testo: str) -> list[str]:
    return [f for f in frasi(testo) if compare(campo, valore, f)]


def taglia_faq(testo: str) -> tuple[str, int, int]:
    """Il testo fino alla prima riga con "faq" o "frequent", esclusa.

    Restituisce (testo tenuto, righe tenute, righe in tutto). La parte
    tagliata non esce dalla funzione.
    """
    righe = testo.splitlines()
    fine = next(
        (i for i, riga in enumerate(righe) if SCHEMA_FAQ.search(riga)), len(righe)
    )
    tenute = righe[:fine]
    if any(SCHEMA_FAQ.search(r) for r in tenute):  # pragma: no cover
        raise AssertionError("parte tenuta con la sezione FAQ")
    return "\n".join(tenute), len(tenute), len(righe)


def testo_da_html(html: str, id_bando: str) -> str:
    """Il testo pulito come lo legge l'estrattore, senza FAQ per CON_FAQ."""
    testo = a_testo(html)
    if id_bando in CON_FAQ:
        testo, _, _ = taglia_faq(testo)
    return ritaglia(testo)


def testo_gia_pulito(testo: str, id_bando: str) -> str:
    if id_bando in CON_FAQ:
        testo, _, _ = taglia_faq(testo)
    return testo


@dataclass
class Pagina:
    """Una pagina salvata candidata per un bando."""

    data: date
    ordine: int  # a parita' di distanza vince il piu' piccolo
    etichetta: str
    percorso: Path
    gia_testo: bool  # True: testo pulito gia' salvato; False: HTML
    testo_salvato: str | None = None  # il testo dentro una risposta grezza

    def testo(self, id_bando: str) -> str:
        if self.testo_salvato is not None:
            return testo_gia_pulito(self.testo_salvato, id_bando)
        contenuto = self.percorso.read_bytes().decode("utf-8", errors="ignore")
        if self.gia_testo:
            return testo_gia_pulito(contenuto, id_bando)
        return testo_da_html(contenuto, id_bando)


def scegli_pagina(candidate: list[Pagina], estratto_il: date) -> Pagina | None:
    """La pagina con la data piu' vicina all'estrazione; a parita',
    l'ordine (testo mandato al modello, pagina_*.txt, avvisi, scansioni)."""
    if not candidate:
        return None
    return min(candidate, key=lambda p: (abs((p.data - estratto_il).days), p.ordine))


def relativo(percorso: Path) -> str:
    """Il percorso verso dati-grezzi o data, scritto relativo."""
    try:
        resto = percorso.resolve().relative_to(DATI_GREZZI_DIR.resolve())
        return "..\\dati-grezzi\\" + str(resto).replace("/", "\\")
    except ValueError:
        resto = percorso.resolve().relative_to(PROCESSED_DIR.resolve().parents[1])
        return str(resto).replace("/", "\\")


# --- Prove salvate ---


@dataclass
class Risposta:
    """L'ultima risposta grezza di un bando: campi (valore, prova) e testo."""

    percorso: Path
    estratto_il: date
    campi: dict[str, tuple[object, str]]
    testo: str | None


def _data_dal_nome(percorso: Path) -> date:
    return date.fromisoformat(percorso.name[:10])


def leggi_risposta(percorso: Path) -> tuple[str, Risposta] | None:
    """(url, Risposta) di un file di dati-grezzi/estrazioni, o None.

    Due formati: quello di grezzi.conserva (risposta del modello e testo)
    e quello del 12/11 (estrazione gia' interpretata, testo nel file
    .testo.txt accanto). Il .pkl non si legge.
    """
    contenuto = json.loads(percorso.read_text(encoding="utf-8"))
    url = (contenuto.get("url") or "").rstrip("/")
    if "risposta" in contenuto:
        try:
            estrazione = interpreta_grezzo(contenuto["risposta"])
        except ValueError:
            return None
        campi = {c.nome: (c.valore, c.prova or "") for c in estrazione.campi}
        quando = date.fromisoformat(contenuto["estratto_il"][:10])
        return url, Risposta(percorso, quando, campi, contenuto.get("testo"))
    if isinstance(contenuto.get("estrazione"), dict):
        campi = {
            c["nome"]: (c.get("valore"), c.get("prova") or "")
            for c in contenuto["estrazione"].get("campi", [])
        }
        accanto = percorso.with_name(percorso.stem + ".testo.txt")
        testo = accanto.read_text(encoding="utf-8") if accanto.exists() else None
        return url, Risposta(percorso, _data_dal_nome(percorso), campi, testo)
    return None


def ultime_risposte(cartella: Path) -> tuple[dict[str, Risposta], int]:
    """Per indirizzo, l'ultima risposta grezza; e quanti file si leggono."""
    ultime: dict[str, Risposta] = {}
    letti = 0
    for percorso in sorted(cartella.glob("*.json")):
        letta = leggi_risposta(percorso)
        if letta is None:
            continue
        letti += 1
        url, risposta = letta
        prima = ultime.get(url)
        if prima is None or (risposta.estratto_il, risposta.percorso.name) >= (
            prima.estratto_il,
            prima.percorso.name,
        ):
            ultime[url] = risposta
    return ultime, letti


def uguale(campo: str, estratto: object, nel_csv: str) -> bool:
    """Il valore estratto, convertito come all'estrazione, e' quello del CSV."""
    convertito, _ = normalizza_valore(campo, estratto)
    if convertito is None:
        return False
    if campo in CAMPI_DATA:
        return str(convertito) == nel_csv
    return Decimal(str(convertito)) == numero(nel_csv)


# Le "prove" che interpreta (src/estrazione/bandi.py) scrive al posto di
# una frase: il campo manca, o il modello ha dato il valore senza oggetto
NON_PROVE = frozenset({"campo assente", "formato non conforme"})


def prova_valida(
    campo: str, nel_csv: str, risposta: Risposta | None
) -> tuple[str | None, str]:
    """(prova, stato): la prova del campo se vale per il valore del CSV.

    stato: "valida", "nessuna risposta", "senza prova", "altro valore".
    """
    if risposta is None:
        return None, "nessuna risposta"
    estratto, prova = risposta.campi.get(campo, (None, ""))
    prova = prova.strip()
    if not prova or prova in NON_PROVE:
        return None, "senza prova"
    if not uguale(campo, estratto, nel_csv):
        return None, "altro valore"
    return prova, "valida"


# --- I valori e le righe ---


@dataclass
class Valore:
    id_bando: str
    tabella: str  # "bandi" o "scadenze_bando"
    campo: str
    valore: str
    riga: str = ""  # per scadenze_bando, "riga N"
    prova: str | None = None
    stato_prova: str = ""
    pagina: str = ""
    controlli: dict[str, bool] = field(default_factory=dict)
    note: dict[str, str] = field(default_factory=dict)

    @property
    def chiave_0312(self) -> tuple[str, str]:
        return (self.id_bando, self.riga or self.campo)

    @property
    def nome(self) -> str:
        if self.tabella == "bandi":
            return self.campo
        return f"scadenze_bando {self.riga} {self.campo}"


def leggi_csv(nome: str, cartella: Path = PROCESSED_DIR) -> list[dict]:
    with (cartella / nome).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def candidate_di(
    bando: dict, risposta: Risposta | None, grezzi: Path, processed: Path
) -> list[Pagina]:
    """Le pagine salvate del bando, nell'ordine di preferenza a parita'."""
    candidate = []
    if risposta is not None and risposta.testo:
        candidate.append(
            Pagina(
                risposta.estratto_il,
                0,
                "testo mandato al modello",
                risposta.percorso,
                True,
                risposta.testo,
            )
        )
    salvato = processed / f"pagina_{bando['id']}.txt"
    if salvato.exists():
        quando = datetime.fromtimestamp(salvato.stat().st_mtime, tz=FUSO).date()
        candidate.append(Pagina(quando, 1, "pagina_*.txt", salvato, True))
    for percorso in sorted(
        grezzi.glob(f"avvisi/*/pagine/{nome_sicuro(bando['id'])}.html")
    ):
        candidate.append(
            Pagina(date.fromisoformat(percorso.parts[-3]), 2, "avvisi", percorso, False)
        )
    if bando.get("url"):
        nome = nome_file(bando["url"])
        for percorso in sorted(grezzi.glob(f"scansioni/*/pagine/{nome}.html")):
            candidate.append(
                Pagina(
                    date.fromisoformat(percorso.parts[-3]),
                    3,
                    "scansioni",
                    percorso,
                    False,
                )
            )
    return candidate


def leggi_pagina(pagina: Pagina, id_bando: str, faq: dict) -> str:
    """Il testo pulito della pagina; per CON_FAQ annota in faq quante
    righe di a_testo il taglio tiene, senza altro della parte tagliata."""
    testo = pagina.testo(id_bando)
    if id_bando in CON_FAQ and not pagina.gia_testo:
        contenuto = pagina.percorso.read_bytes().decode("utf-8", errors="ignore")
        _, tenute, totali = taglia_faq(a_testo(contenuto))
        faq[id_bando] = (tenute, totali)
    return testo


@dataclass
class Esito:
    valori: list[Valore]
    pagine: dict[str, tuple[Pagina | None, int | None]]
    faq: dict[str, tuple[int, int]]
    risposte_lette: int
    bandi_con_risposta: int


def misura(
    grezzi: Path = DATI_GREZZI_DIR,
    estrazioni: Path = ESTRAZIONI_DIR,
    processed: Path = PROCESSED_DIR,
) -> Esito:
    bandi = leggi_csv("bandi.csv", processed)
    scadenze = leggi_csv("scadenze_bando.csv", processed)
    risposte, lette = ultime_risposte(estrazioni)

    tutti: list[Valore] = []
    pagine: dict[str, tuple[Pagina | None, int | None]] = {}
    faq: dict[str, tuple[int, int]] = {}
    con_risposta = 0

    for bando in bandi:
        id_bando = bando["id"]
        risposta = risposte.get(bando["url"].rstrip("/"))
        con_risposta += risposta is not None
        estratto_il = date.fromisoformat(bando["verificato_il"])
        pagina = scegli_pagina(
            candidate_di(bando, risposta, grezzi, processed), estratto_il
        )
        distanza = (pagina.data - estratto_il).days if pagina else None
        pagine[id_bando] = (pagina, distanza)
        testo_pagina: str | None = None

        da_controllare = []
        for campo in CAMPI:
            if not bando.get(campo):
                continue
            prova, stato = prova_valida(campo, bando[campo], risposta)
            da_controllare.append(
                Valore(id_bando, "bandi", campo, bando[campo], "", prova, stato)
            )
        for riga in scadenze:
            if riga["id_bando"] != id_bando:
                continue
            frase = (riga.get("frase") or "").strip()
            for campo in CAMPI_SCADENZE:
                if riga.get(campo):
                    da_controllare.append(
                        Valore(
                            id_bando,
                            "scadenze_bando",
                            campo,
                            riga[campo],
                            f"riga {riga['numero']}",
                            frase or None,
                            "valida" if frase else "senza prova",
                        )
                    )

        for v in da_controllare:
            if v.prova is not None:
                v.controlli["C1"] = compare(v.campo, v.valore, v.prova)
                if ha_c2(v.campo):
                    v.controlli["C2"] = not piu_valori(v.campo, v.prova)
                tutti.append(v)
                continue
            if pagina is None:
                tutti.append(v)
                continue
            v.pagina = f"{pagina.etichetta} {pagina.data.isoformat()}"
            if testo_pagina is None:
                testo_pagina = leggi_pagina(pagina, id_bando, faq)
            t = testo_pagina
            v.controlli["C1p"] = compare(v.campo, v.valore, t)
            if ha_c2(v.campo) and v.controlli["C1p"]:
                con = frasi_col_valore(v.campo, v.valore, t)
                piu = [f for f in con if piu_valori(v.campo, f)]
                v.controlli["C2p"] = not piu
                v.note["frasi_col_valore"] = str(len(con))
                v.note["frasi_con_piu"] = str(len(piu))
                v.note["in_tutte"] = "sì" if con and len(piu) == len(con) else "no"
                if piu:
                    v.note["frase"] = piu[0]
                elif con:
                    v.note["frase"] = con[0]
            # Terza misura, tenuta a parte nella stampa
            v.controlli["C1v"] = compare_v(v.campo, v.valore, t)
            if ha_c2(v.campo):
                vicini = piu_valori_vicini(v.campo, v.valore, t)
                if vicini is not None:
                    v.controlli["C2v"] = not vicini
            tutti.append(v)

    for v in tutti:
        if v.id_bando in BANDI_0312 and v.chiave_0312 not in CASELLE_0312:
            raise SystemExit(f"valore senza casella del 03/12: {v.id_bando} {v.nome}")
    return Esito(tutti, pagine, faq, lette, con_risposta)


# --- Stampa ---


def segnalato(v: Valore, controllo: str) -> bool:
    return controllo in v.controlli and not v.controlli[controllo]


def corto(testo: str, quanto: int = 300) -> str:
    testo = re.sub(r"\s+", " ", testo).strip()
    return testo if len(testo) <= quanto else testo[: quanto - 1] + "…"


def riga_vera(v: Valore, controllo: str) -> str:
    base = f"{v.id_bando} | {v.nome} | {v.valore}"
    if controllo in ("C1", "C2"):
        return f'{base} | prova: "{corto(v.prova or "")}"'
    if controllo in ("C1p", "C1v"):
        return f"{base} | pagina: {v.pagina} | valore non trovato"
    if controllo == "C2v":
        return f"{base} | pagina: {v.pagina} | più valori nelle righe vicine"
    return (
        f"{base} | pagina: {v.pagina} | frasi col valore {v.note.get('frasi_col_valore')}"
        f", con più valori {v.note.get('frasi_con_piu')}"
        f' | "{corto(v.note.get("frase", ""))}"'
    )


def percentuale(n: int, d: int) -> str:
    return f"{n}/{d} ({100 * n / d:.1f}%)" if d else f"{n}/0"


def stampa(esito: Esito, uscita=sys.stdout) -> None:
    def p(*parti):
        print(*parti, file=uscita)

    tutti = esito.valori
    del_csv = [v for v in tutti if v.tabella == "bandi"]
    righe_sc = [v for v in tutti if v.tabella == "scadenze_bando"]

    p("== Prove salvate ==")
    p(f"risposte grezze lette: {esito.risposte_lette}")
    p(
        f"bandi con una risposta grezza: {esito.bandi_con_risposta} su {len(esito.pagine)}"
    )
    stati = Counter(v.stato_prova for v in del_csv)
    p(f"valori di bandi.csv nei campi dei controlli: {len(del_csv)}")
    for stato, n in stati.most_common():
        p(f"  {stato}: {n}")
    p(
        f"date di scadenze_bando: {len(righe_sc)}, con frase "
        f"{sum(v.prova is not None for v in righe_sc)}"
    )

    p("\n== Pagine dei 12 bandi del 03/12 ==")
    for id_bando in sorted(BANDI_0312):
        pagina, distanza = esito.pagine.get(id_bando, (None, None))
        if pagina is None:
            p(f"{id_bando} | nessuna pagina")
            continue
        p(
            f"{id_bando} | {pagina.etichetta} {pagina.data.isoformat()} | "
            f"{relativo(pagina.percorso)} | distanza dall'estrazione {distanza} giorni"
        )
    for id_bando, (tenute, totali) in sorted(esito.faq.items()):
        p(f"taglio FAQ {id_bando}: righe tenute {tenute} su {totali}")
    distanze = Counter(
        "nessuna pagina" if pg is None else ("stesso giorno" if d == 0 else f"{d:+d}")
        for pg, d in esito.pagine.values()
    )
    p("distanza pagina-estrazione, tutti i bandi:", dict(distanze.most_common()))

    for controllo, misura_n in (
        ("C1", 1),
        ("C2", 1),
        ("C1p", 2),
        ("C2p", 2),
        ("C1v", 3),
        ("C2v", 3),
    ):
        valutati = [v for v in tutti if controllo in v.controlli]
        segnalati = [v for v in valutati if segnalato(v, controllo)]
        p(
            f"\n== Misura {misura_n}, {controllo}: {len(segnalati)} segnalati su {len(valutati)} =="
        )
        per_campo = Counter(
            v.nome.split(" ")[-1] if v.tabella != "bandi" else v.campo for v in valutati
        )
        seg_campo = Counter(
            v.nome.split(" ")[-1] if v.tabella != "bandi" else v.campo
            for v in segnalati
        )
        for campo in per_campo:
            p(f"  {campo}: {seg_campo[campo]} su {per_campo[campo]}")
        if controllo == "C2p":
            tutte = sum(v.note.get("in_tutte") == "sì" for v in segnalati)
            p(f"  segnalati in tutte le frasi col valore: {tutte} su {len(segnalati)}")
        limite = None if misura_n == 1 else 10
        if misura_n == 3:
            p("  (terza misura: varianti fissate dopo i numeri della misura 2)")
        p(f"  righe vere ({'tutte' if limite is None else 'prime 10'}):")
        for v in segnalati[:limite]:
            p("  - " + riga_vera(v, controllo))

    p("\n== Senza nessun controllo ==")
    nessuno = [v for v in tutti if not v.controlli]
    p(f"valori senza prova e senza pagina: {len(nessuno)} su {len(tutti)}")
    for campo, n in Counter(v.campo for v in nessuno).most_common():
        p(f"  {campo}: {n}")
    solo_c1p_fallito = [
        v for v in tutti if ha_c2(v.campo) and v.controlli.get("C1p") is False
    ]
    p(
        f"importi e percentuali con pagina ma valore non nella pagina (niente C2p): {len(solo_c1p_fallito)}"
    )

    stampa_0312(esito, p)


def stampa_0312(esito: Esito, p) -> None:
    dei_12 = [v for v in esito.valori if v.id_bando in BANDI_0312]
    p("\n== I 12 bandi del 03/12, valore per valore ==")
    for v in dei_12:
        casella = CASELLE_0312[v.chiave_0312]
        esiti = ", ".join(
            f"{c} {'ok' if ok else 'SEGNALATO'}" for c, ok in v.controlli.items()
        )
        extra = ""
        if "C2p" in v.controlli:
            extra = (
                f" | frasi col valore {v.note['frasi_col_valore']}, con più valori "
                f"{v.note['frasi_con_piu']}"
            )
        p(
            f"{casella} | {v.id_bando} | {v.nome} | {v.valore} | "
            f"{'prova salvata' if v.prova is not None else v.pagina or 'nessuna pagina'}"
            f" | {esiti or 'nessun controllo'}{extra}"
        )

    p("\n== Attesi ==")
    attesi = list(ATTESI.items()) + [
        (errore, (id_bando, campo, controllo.replace("p", "v")))
        for errore, (id_bando, campo, controllo) in ATTESI.items()
    ]
    for errore, (id_bando, campo, controllo) in attesi:
        v = next(
            (
                x
                for x in dei_12
                if x.id_bando == id_bando and x.campo == campo and x.tabella == "bandi"
            ),
            None,
        )
        if v is None or controllo not in v.controlli:
            stato = (
                "non stabilito ("
                + (
                    "prova salvata, misura 1"
                    if v and v.prova is not None
                    else "valore non nella pagina"
                    if v and v.controlli.get("C1p") is False
                    else "pagina mancante"
                )
                + ")"
            )
        else:
            stato = "preso" if segnalato(v, controllo) else "mancato"
        p(f"{errore} | {campo} | {controllo} | {stato}")

    p("\n== Falsi allarmi sui valori U e S del 03/12 ==")
    us = [v for v in dei_12 if CASELLE_0312[v.chiave_0312] in "US"]
    chiavi = sorted({v.chiave_0312 for v in us})
    p(
        f"valori U o S nei campi dei controlli: {len(chiavi)} (dei 206; fuori 206 - {len(chiavi)} = {206 - len(chiavi)}, campi non di data o importo)"
    )
    for controllo in ("C1", "C2", "C1p", "C2p", "C1v", "C2v"):
        per_chiave: dict[tuple[str, str], list[Valore]] = {}
        for v in us:
            if controllo in v.controlli:
                per_chiave.setdefault(v.chiave_0312, []).append(v)
        d = len(per_chiave)
        n = sum(any(segnalato(v, controllo) for v in vs) for vs in per_chiave.values())
        p(f"{controllo}: {percentuale(n, d)}")
        for vs in per_chiave.values():
            for v in vs:
                if segnalato(v, controllo):
                    p("  - " + riga_vera(v, controllo))
    fuori = Counter()
    for chiave in chiavi:
        vs = [v for v in us if v.chiave_0312 == chiave]
        if any(v.prova is not None for v in vs):
            fuori["prova salvata (misura 1)"] += 1
        elif not any(v.controlli for v in vs):
            fuori["pagina mancante"] += 1
        elif any(v.controlli.get("C1p") is False for v in vs):
            fuori["valore non nella pagina (fuori da C2p se importo)"] += 1
    p("dei valori U o S nei campi:", dict(fuori))


def scrivi_csv(esito: Esito, percorso: Path) -> None:
    colonne = [
        "id_bando",
        "tabella",
        "campo",
        "riga",
        "valore",
        "casella_0312",
        "stato_prova",
        "pagina",
        "C1",
        "C2",
        "C1p",
        "C2p",
        "C1v",
        "C2v",
        "frasi_col_valore",
        "frasi_con_piu",
        "prova_o_frase",
    ]
    with percorso.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(colonne)
        for v in esito.valori:
            esiti = {
                c: (
                    ""
                    if c not in v.controlli
                    else "ok"
                    if v.controlli[c]
                    else "segnalato"
                )
                for c in ("C1", "C2", "C1p", "C2p", "C1v", "C2v")
            }
            w.writerow(
                [
                    v.id_bando,
                    v.tabella,
                    v.campo,
                    v.riga,
                    v.valore,
                    CASELLE_0312.get(v.chiave_0312, ""),
                    v.stato_prova,
                    v.pagina,
                    esiti["C1"],
                    esiti["C2"],
                    esiti["C1p"],
                    esiti["C2p"],
                    esiti["C1v"],
                    esiti["C2v"],
                    v.note.get("frasi_col_valore", ""),
                    v.note.get("frasi_con_piu", ""),
                    corto(v.prova or v.note.get("frase", ""), 500),
                ]
            )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--csv", type=Path, help="scrive tutte le righe in questo file")
    argomenti = parser.parse_args(argv)
    esito = misura()
    stampa(esito)
    if argomenti.csv:
        scrivi_csv(esito, argomenti.csv)
        print(f"\nrighe scritte in {argomenti.csv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
