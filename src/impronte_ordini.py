"""Impronte degli ordini dei frammenti, per la misura 2 della fermata 5 del 19e.

L'identità degli ordini si misura in due posti (docs/piano-fermata-5.md,
sezione 0, decisione 3): dal PC (scripts/diagnostica/impronte_ordini.py) e
nell'ambiente di Streamlit (sezione PROVA_ORDINI di app/app.py). Tutti e
due chiamano `impronte` su un motore e un riordino, con lo stesso file di
domande, e confrontano solo le impronte: nessun testo di domande o di
frammenti esce da qui.

Per ogni domanda due ordini dei primi 10 frammenti, come la misura del 19d e
la sotto-fermata 1.2 (identita.py della fermata 1):
- A, percorso dell'app: recupera_riordinati su avvolgi(motore), cioè 30
  candidati con la domanda normalizzata e il riordino;
- B, nel bando: la domanda normalizzata e ripulita dalle parole del titolo
  del bando (il titolo dell'ultimo frammento del bando in ordine di id, come
  frammenti_della_copia della misura), cerca_nel_bando con 30 candidati e il
  riordino sulla stessa domanda. Solo se la riga ha un id_bando con
  frammenti nel motore; altrimenti "-".

L'impronta di un ordine è lo sha256 della lista [fonte, chunk_num] dei primi
10, nei suoi primi 16 caratteri; l'impronta complessiva quella della lista
delle impronte delle domande, nell'ordine del file.
"""

import hashlib
import json
from dataclasses import dataclass

from src.config import CANDIDATI_RIORDINO
from src.recupero_documenti import avvolgi, parole_titolo, ripulisci_domanda
from src.retrieval import normalizza_domanda

# Primi frammenti di ogni ordine che entrano nell'impronta (k=10 della regola)
PRIMI = 10
# Limiti del file caricato (decisione 10 del 03/12/2026): le 98 e 49 domande
# del controllo stanno sotto con margine; oltre si rifiuta senza elaborare
LIMITE_BYTE = 256 * 1024
LIMITE_RIGHE = 300
SENZA_BANDO = "-"


class FileNonAmmesso(ValueError):
    """Il file delle domande non si elabora: il messaggio non contiene testi."""


@dataclass(frozen=True)
class Impronte:
    """Le impronte di un file di domande: (n, A, B) per domanda e complessiva."""

    righe: tuple[tuple[int, str, str], ...]
    complessiva: str

    def testo(self) -> list[str]:
        """Le righe da stampare o mostrare, uguali nello script e nella pagina."""
        uscita = [f"{n:>3}  A {a}  B {b}" for n, a, b in self.righe]
        uscita.append(f"domande {len(self.righe)}  complessiva {self.complessiva}")
        return uscita


def _sha(oggetto) -> str:
    testo = json.dumps(oggetto, ensure_ascii=False)
    return hashlib.sha256(testo.encode("utf-8")).hexdigest()[:16]


def leggi_domande(contenuto: bytes) -> list[dict]:
    """Le domande di un file JSON per riga: {"domanda": ..., "id_bando": ...}.

    id_bando è facoltativo. Rifiuta, con FileNonAmmesso e senza elaborare, un
    file oltre LIMITE_BYTE o LIMITE_RIGHE righe non vuote, non UTF-8, vuoto o
    con una riga senza domanda. I messaggi dicono il numero della riga, mai
    il suo testo.
    """
    if len(contenuto) > LIMITE_BYTE:
        raise FileNonAmmesso(
            f"file di {len(contenuto)} byte, oltre il limite di {LIMITE_BYTE}"
        )
    try:
        testo = contenuto.decode("utf-8")
    except UnicodeDecodeError:
        raise FileNonAmmesso("il file non è in UTF-8") from None
    righe = [r for r in testo.splitlines() if r.strip()]
    if len(righe) > LIMITE_RIGHE:
        raise FileNonAmmesso(
            f"file di {len(righe)} righe, oltre il limite di {LIMITE_RIGHE}"
        )
    if not righe:
        raise FileNonAmmesso("il file non ha domande")
    domande = []
    for numero, riga in enumerate(righe, start=1):
        try:
            dato = json.loads(riga)
        except json.JSONDecodeError:
            raise FileNonAmmesso(f"riga {numero}: non è JSON") from None
        if not isinstance(dato, dict):
            raise FileNonAmmesso(f"riga {numero}: non è un oggetto JSON")
        domanda = dato.get("domanda")
        id_bando = dato.get("id_bando")
        if not isinstance(domanda, str) or not domanda.strip():
            raise FileNonAmmesso(f"riga {numero}: manca la domanda")
        if id_bando is not None and not isinstance(id_bando, str):
            raise FileNonAmmesso(f"riga {numero}: id_bando non è un testo")
        domande.append({"domanda": domanda, "id_bando": id_bando or None})
    return domande


def chiavi(risultati) -> list[list]:
    """[fonte, chunk_num] dei primi PRIMI risultati (documento, punteggio, origini)."""
    return [
        [d.metadata.get("fonte") or "", d.metadata.get("chunk_num")]
        for d, _, _ in list(risultati)[:PRIMI]
    ]


def impronta_ordine(risultati) -> str:
    """L'impronta dell'ordine dei primi PRIMI frammenti."""
    return _sha(chiavi(risultati))


def titoli_dei_bandi(motore) -> dict[str, str]:
    """Il titolo di ogni bando: quello dell'ultimo suo frammento in ordine di id.

    Come frammenti_della_copia di scripts/diagnostica/misura_recupero_avvisi.py.
    """
    titoli = {}
    for d in motore.documenti:
        if d.metadata.get("id_bando"):
            titoli[d.metadata["id_bando"]] = d.metadata["titolo"]
    return titoli


def ordine_a(app, motore, riordino, domanda: str) -> list:
    """I primi PRIMI dell'ordine A: il percorso dell'app (recupera_riordinati)."""
    from src.chains.rag import recupera_riordinati

    return recupera_riordinati(app, riordino, motore.contesti, domanda, k=PRIMI)


def ordine_b(motore, riordino, domanda: str, titolo: str, id_bando: str) -> list:
    """I primi PRIMI dell'ordine B: nel bando, con la domanda ripulita."""
    ripulita = ripulisci_domanda(normalizza_domanda(domanda), parole_titolo(titolo))
    candidati = motore.cerca_nel_bando(ripulita, id_bando, CANDIDATI_RIORDINO)
    return riordino.riordina_candidati(ripulita, candidati, motore.contesti, PRIMI)


def impronte(motore, riordino, domande: list[dict]) -> Impronte:
    """Le impronte degli ordini A e B di ogni domanda, e quella complessiva."""
    app = avvolgi(motore)
    titoli = titoli_dei_bandi(motore)
    righe = []
    for n, voce in enumerate(domande, start=1):
        a = impronta_ordine(ordine_a(app, motore, riordino, voce["domanda"]))
        id_bando = voce.get("id_bando")
        if id_bando in titoli:
            b = impronta_ordine(
                ordine_b(motore, riordino, voce["domanda"], titoli[id_bando], id_bando)
            )
        else:
            b = SENZA_BANDO
        righe.append((n, a, b))
    return Impronte(righe=tuple(righe), complessiva=_sha([[a, b] for _, a, b in righe]))
