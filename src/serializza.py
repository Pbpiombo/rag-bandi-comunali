"""Conversione da e verso JSON degli esiti della catena, per la riverifica.

Le quattro funzioni erano in scripts/diagnostica/prova_insieme.py (righe
408-438 del commit 3c53494) e sono spostate qui senza cambiarle, perché le
usa anche l'app per il salvataggio delle domande (passo 20,
docs/piano-passo-20.md): l'app non importa dagli script.
"""

from dataclasses import asdict

from langchain_core.documents import Document

from src.database.modelli import Approfondimento, Risultato, VoceBando


def esiti_dati_in_json(esiti_dati: list) -> list[dict]:
    """Gli esiti delle interrogazioni come dizionari."""
    return [{"nome": nome, "risultato": asdict(r)} for nome, r in esiti_dati or []]


def esiti_dati_da_json(voci: list[dict]) -> list:
    """Gli esiti delle interrogazioni ricostruiti dai dizionari."""
    esiti = []
    for voce in voci:
        r = dict(voce["risultato"])
        r["voci"] = [VoceBando(**v) for v in r.get("voci", [])]
        r["da_approfondire"] = [
            Approfondimento(**a) for a in r.get("da_approfondire", [])
        ]
        esiti.append((voce["nome"], Risultato(**r)))
    return esiti


def documenti_in_json(documenti: list[Document]) -> list[dict]:
    """I frammenti come dizionari, con i metadati."""
    return [{"page_content": d.page_content, "metadata": d.metadata} for d in documenti]


def documenti_da_json(voci: list[dict]) -> list[Document]:
    """I frammenti ricostruiti dai dizionari."""
    return [
        Document(page_content=v["page_content"], metadata=v["metadata"]) for v in voci
    ]
