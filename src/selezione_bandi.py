"""Scelta e selezione dei bandi: le funzioni pure della tappa 7 del 19e.

docs/piano-tappa-7.md. Nessuna dipendenza da Streamlit: lo stato
(Selezione, Proposta) vive nella sessione dell'app e arriva alla catena
come argomento di ogni chiamata, mai come memoria della catena.

- aggiungi, togli, togli_tutti, piena: la selezione dei bandi (fetta B),
  con il tetto MASSIMO_BANDI_SELEZIONATI (D3);
- candidati_della_domanda: i bandi da proporre nel riquadro della scelta
  (fetta A), dagli esiti del router;
- selezione_ignorata e con_i_bandi_scelti: le regole D5 e D6 sui dati;
- filtro_dei_scelti: su quali bandi restringere i frammenti (D7);
- differenze: che cosa distingue i bandi proposti, scritto dal codice con
  le fonti, senza frasi del modello (D10);
- stato_del_candidato: lo stato di un bando proposto, dalle regole di
  interrogazioni_bandi (giro 4).
"""

import re
import sqlite3
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field, replace

from src.config import MASSIMO_BANDI_SELEZIONATI
from src.database import interrogazioni_bandi as ib

# --- lo stato (sezione 2 del piano) ---

ESITI_PROPOSTA = ("aperta", "scelto", "nessuno")
ORIGINI = ("scelta tra candidati", "elenco")


@dataclass(frozen=True)
class Proposta:
    """L'ultima scelta proposta: la domanda, i bandi proposti e com'è finita.

    esito: "aperta", "scelto" o "nessuno" (ESITI_PROPOSTA). Anche il rifiuto
    è un segnale per il passo 20.
    """

    domanda: str
    candidati: tuple[str, ...]
    esito: str = "aperta"


@dataclass(frozen=True)
class Selezione:
    """I bandi selezionati nella sessione: solo id, mai titoli o dati.

    ente: il codice dell'ente del menu quando la selezione è nata (si
    svuota al cambio di ente, D4); bandi: gli id in ordine di selezione, al
    più MASSIMO_BANDI_SELEZIONATI; origine: per ogni id, da dove viene
    (ORIGINI); proposta: l'ultima scelta proposta, se c'è.
    """

    ente: str
    bandi: tuple[str, ...] = ()
    origine: dict[str, str] = field(default_factory=dict)
    proposta: Proposta | None = None


# --- aggiungere e togliere (fetta B, sezione 1) ---


def piena(selezione: Selezione, massimo: int = MASSIMO_BANDI_SELEZIONATI) -> bool:
    """Vero se la selezione ha già il massimo di bandi (D3)."""
    return len(selezione.bandi) >= massimo


def aggiungi(
    selezione: Selezione,
    id_bando: str,
    origine: str,
    massimo: int = MASSIMO_BANDI_SELEZIONATI,
) -> Selezione:
    """La selezione con il bando in fondo, e la sua origine (ORIGINI).

    Un bando già selezionato non si aggiunge una seconda volta e tiene la
    sua origine; con la selezione piena (D3) non si aggiunge niente: la
    selezione torna uguale, e chi chiama lo vede con piena().
    """
    if origine not in ORIGINI:
        raise ValueError(f"origine sconosciuta: {origine}")
    if id_bando in selezione.bandi or piena(selezione, massimo):
        return selezione
    return replace(
        selezione,
        bandi=(*selezione.bandi, id_bando),
        origine={**selezione.origine, id_bando: origine},
    )


def togli(selezione: Selezione, id_bando: str) -> Selezione:
    """La selezione senza il bando e senza la sua origine; gli altri restano in ordine."""
    return replace(
        selezione,
        bandi=tuple(i for i in selezione.bandi if i != id_bando),
        origine={i: o for i, o in selezione.origine.items() if i != id_bando},
    )


def togli_tutti(selezione: Selezione) -> Selezione:
    """La selezione senza bandi; ente e proposta restano."""
    return replace(selezione, bandi=(), origine={})


# --- i candidati della domanda (fetta A, sezione 1) ---


def _candidati_della_chiamata(
    risultato, gemelli_di: Callable[[str], list[str]], massimo: int
) -> tuple[str, ...]:
    """I candidati di una chiamata dettaglio_bando; vuota se non ne dà."""
    if risultato.bandi_per_titolo:
        if len(risultato.bandi_per_titolo) > massimo:
            return ()
        return tuple(risultato.bandi_per_titolo)
    if risultato.bando_per_nome is None:
        return ()
    gemelli = gemelli_di(risultato.bando_per_nome)
    if not gemelli or 1 + len(gemelli) > massimo:
        return ()
    return (risultato.bando_per_nome, *gemelli)


def candidati_della_domanda(
    esiti: list,
    gemelli_di: Callable[[str], list[str]],
    massimo: int = MASSIMO_BANDI_SELEZIONATI,
) -> tuple[str, ...]:
    """I bandi da proporre nel riquadro della scelta; vuota: nessun riquadro.

    Si guardano solo gli esiti di dettaglio_bando. Ogni chiamata dà i suoi
    bandi_per_titolo (due o tre bandi trovati con un passo del titolo),
    oppure il bando_per_nome con i suoi gemelli diretti (gemelli_di(id),
    gli stessi del filtro della fermata 2), se in tutto non superano il
    massimo. Un bando per nome senza gemelli, o con troppi gemelli, non dà
    candidati. Caso misto (decisioni del 07/12 e del 09/12/2026): se una
    chiamata trova un bando per nome e non dà candidati, nessun candidato,
    anche se un'altra chiamata ne dà; la domanda nomina già un bando
    preciso. Il riquadro compare solo se tutte le chiamate che danno
    candidati danno lo stesso insieme; altrimenti nessun candidato. Mai i
    candidati del ripiego o del testo dei beneficiari (D1): quelli non
    riempiono né bandi_per_titolo né bando_per_nome. L'ordine è quello
    della prima chiamata.
    """
    chiamate = [
        (risultato, _candidati_della_chiamata(risultato, gemelli_di, massimo))
        for nome, risultato in esiti
        if nome == "dettaglio_bando"
    ]
    if any(r.bando_per_nome is not None and not c for r, c in chiamate):
        return ()
    insiemi = [c for _, c in chiamate if c]
    if not insiemi or len({frozenset(c) for c in insiemi}) != 1:
        return ()
    return insiemi[0]


# --- i bandi scelti nei dati (D5, D6) ---


def selezione_ignorata(
    esiti: list, scelti: Iterable[str], proposti: Iterable[str] = ()
) -> bool:
    """Regola D5: una chiamata dettaglio_bando trova per nome un bando non scelto.

    Allora la selezione non vale per questa domanda: vale il bando
    nominato, con il percorso di oggi. Conta solo bando_per_nome (regola
    stretta); i bandi_per_titolo non bastano a ignorare la selezione.

    proposti: i bandi del riquadro da cui viene la scelta (correzione A del
    09/12/2026). Un bando per nome tra i proposti non conta: è la stessa
    domanda che ha fatto proporre il gemello, e l'utente ha scelto tra
    quelli. Vuoto, la regola è quella di prima.
    """
    ammessi = frozenset(scelti) | frozenset(proposti)
    return any(
        nome == "dettaglio_bando"
        and risultato.bando_per_nome is not None
        and risultato.bando_per_nome not in ammessi
        for nome, risultato in esiti
    )


def con_i_bandi_scelti(esiti: list, blocchi_scelti: list) -> list:
    """Regola D6: gli esiti con i blocchi dei bandi scelti al posto delle chiamate del router.

    Le chiamate dettaglio_bando del router si tolgono; i blocchi_scelti (un
    dettaglio_bando per id per ogni bando scelto, eseguiti dal programma)
    vanno al posto della prima. Se il router non ne aveva, vanno in testa.
    Le altre interrogazioni restano, nel loro ordine. La popolazione la
    aggiunge dopo con_popolazione, quindi resta in fondo.
    """
    primo = next(
        (n for n, (nome, _) in enumerate(esiti) if nome == "dettaglio_bando"), 0
    )
    altri = [e for e in esiti if e[0] != "dettaglio_bando"]
    # prima della prima chiamata dettaglio_bando ci sono solo altre
    # interrogazioni: la sua posizione tra gli altri è la stessa
    return [*altri[:primo], *blocchi_scelti, *altri[primo:]]


# --- il filtro dei frammenti (D7) ---


def filtro_dei_scelti(
    scelti: Iterable[str], con_avvisi: Iterable[str]
) -> frozenset[str]:
    """I bandi su cui restringere i frammenti, con dei bandi scelti; vuoto: nessun filtro.

    Si filtra solo se tutti i bandi scelti hanno avvisi, ed esattamente su
    quei bandi: mai sui gemelli non scelti (C3), mai sui soli bandi con
    avvisi (stessa logica della decisione 13 del 28/11/2026). Se anche uno
    solo non ne ha, si cerca in tutto l'archivio come oggi (D7).
    """
    scelti = frozenset(scelti)
    if not scelti or not scelti <= frozenset(con_avvisi):
        return frozenset()
    return scelti


# --- le differenze tra i bandi proposti (sezione 4, D10) ---

# I campi di bandi che si confrontano, con il nome che si mostra
CAMPI_DIFFERENZE = (
    ("scadenza", "scadenza"),
    ("a_sportello", "a sportello"),
    ("dotazione", "dotazione"),
    ("contributo_max", "contributo massimo"),
    ("contributo_perc", "percentuale del contributo"),
)
# Il valore mancante accordato al campo (giro 4, ritocco 1)
NON_INDICATO = {
    "scadenza": "non indicata",
    "dotazione": "non indicata",
    "contributo_max": "non indicato",
    "contributo_perc": "non indicata",
}
# Lo stato di un bando senza scadenza che non è a sportello (giro 4, ritocco 2)
STATO_SENZA_SCADENZA = "scadenza non indicata"
STATO_SOSPESO = "sospeso"
STATO_APERTO = "aperto"


@dataclass(frozen=True)
class Differenza:
    """Che cosa distingue un bando dagli altri proposti, con la sua fonte.

    parole_proprie: le parole del titolo, come vi sono scritte, che nessun
    altro titolo ha (le stesse regole di quota_titoli: _parole e _simili);
    campi: (nome, valore) dei soli campi che non sono uguali in tutti i
    bandi; url e fonte: la pagina del bando e la fonte dei suoi campi;
    stato: lo stato alla data di oggi (stato_del_candidato), sempre.
    """

    id_bando: str
    titolo: str
    parole_proprie: tuple[str, ...]
    campi: tuple[tuple[str, str], ...]
    url: str
    fonte: str
    stato: str = ""


def _valore(conn: sqlite3.Connection, riga, campo: str, oggi: str) -> str:
    """Il valore di un campo come si mostra; la scadenza con lo stato calcolato."""
    valore = riga[campo]
    if campo == "scadenza":
        if not valore:
            return NON_INDICATO[campo]
        stato = (
            "scaduto"
            if ib.scaduto(riga, ib.scadenze_di(conn, riga["id"]), oggi)
            else "aperto"
        )
        return f"{valore}, {stato}"
    if campo == "a_sportello":
        return "sì" if valore else "no"
    if not valore:
        return NON_INDICATO[campo]
    if campo == "contributo_perc":
        return f"{valore:.0f}%"
    return f"{ib.euro(valore)} euro"


def stato_del_candidato(conn: sqlite3.Connection, riga, oggi: str) -> str:
    """Lo stato di un bando proposto alla data oggi (ISO), in poche parole.

    Solo le regole che dettaglio_bando già usa, in interrogazioni_bandi,
    nessuna frase del modello (giro 4, ritocco 2). Nell'ordine: sospeso del
    tutto (sospeso_del_tutto); scaduto (scaduto, "scaduto il ..."); con più
    date, lo stato delle finestre (stato_finestre); a sportello, lo stato
    dello sportello, con "probabilmente esaurito" se vale
    (stato_sportello); senza scadenza e non a sportello, "scadenza non
    indicata" (senza_scadenza); altrimenti "aperto".
    """
    if ib.sospeso_del_tutto(ib.sospensioni_di(conn, riga["id"]), oggi):
        return STATO_SOSPESO
    scadenze = ib.scadenze_di(conn, riga["id"])
    if ib.scaduto(riga, scadenze, oggi):
        return f"scaduto il {riga['scadenza']}"
    finestre = ib.stato_finestre(riga, scadenze, oggi)
    if finestre:
        return finestre
    if riga["a_sportello"]:
        return ib.stato_sportello(riga, oggi)
    if ib.senza_scadenza(riga):
        return STATO_SENZA_SCADENZA
    return STATO_APERTO


def _parole_proprie(titolo: str, altri: list[str]) -> tuple[str, ...]:
    """Le parole del titolo, come vi sono scritte, senza una simile negli altri."""
    parole_altri = [p for a in altri for p in ib._parole(a)]
    proprie = []
    for scritta in re.findall(r"[^\W_]+", titolo):
        pezzi = ib._parole(scritta)
        if (
            pezzi
            and not any(ib._simili(p, a) for p in pezzi for a in parole_altri)
            and scritta not in proprie
        ):
            proprie.append(scritta)
    return tuple(proprie)


def differenze(conn: sqlite3.Connection, ids: Iterable[str]) -> tuple[Differenza, ...]:
    """Le differenze tra i bandi dati, nell'ordine dato; gli id assenti si saltano.

    Per ogni bando: il titolo con le parole che gli altri non hanno, i
    campi che non sono uguali in tutti (CAMPI_DIFFERENZE: la scadenza con
    lo stato calcolato alla data di oggi, a sportello, dotazione, contributo
    massimo, percentuale), l'indirizzo, la fonte e lo stato
    (stato_del_candidato). I campi uguali non compaiono. Nessuna frase
    scritta dal modello, nessuna indicazione su quale convenga (D10).
    """
    oggi = ib.data_di_oggi().isoformat()
    righe = []
    for id_bando in ids:
        riga = conn.execute("SELECT * FROM bandi WHERE id = ?", (id_bando,)).fetchone()
        if riga is not None:
            righe.append(riga)
    valori = [
        {nome: _valore(conn, r, campo, oggi) for campo, nome in CAMPI_DIFFERENZE}
        for r in righe
    ]
    diversi = [
        nome for _, nome in CAMPI_DIFFERENZE if len({v[nome] for v in valori}) > 1
    ]
    return tuple(
        Differenza(
            id_bando=r["id"],
            titolo=r["titolo"],
            parole_proprie=_parole_proprie(
                r["titolo"], [a["titolo"] for a in righe if a["id"] != r["id"]]
            ),
            campi=tuple((nome, v[nome]) for nome in diversi),
            url=r["url"],
            fonte=ib.fonte_bando(r),
            stato=stato_del_candidato(conn, r, oggi),
        )
        for r, v in zip(righe, valori, strict=True)
    )
