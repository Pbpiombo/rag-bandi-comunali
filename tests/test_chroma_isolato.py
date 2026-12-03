"""Guardia: dentro la suite il Chroma e il file dei contesti non sono mai quelli veri.

La fixture chroma_isolato di tests/conftest.py (incidente del 03/12/2026,
docs/piano-fermata-5.md) sposta CHROMA_DIR e FILE_CONTESTI in una cartella
vuota per ogni test. Questi test falliscono se la fixture manca o non
raggiunge un modulo che tiene una copia dei due percorsi. Non aprono
nessun Chroma.
"""

import sys

import scripts.diagnostica.impronte_ordini
import scripts.ingestione.archivio_postgres
import src.config
import src.motore
import src.vectorstore
from tests.conftest import (
    CHROMA_VERO,
    FILE_CONTESTI_VERO,
    MODULI_DEL_PROGETTO,
)


def test_i_percorsi_veri_sono_quelli_del_progetto():
    # la guardia confronta con i percorsi giusti
    assert CHROMA_VERO == src.config.DATA_DIR / "db" / "chroma"
    assert FILE_CONTESTI_VERO == src.config.DATA_DIR / "db" / "contesti_avvisi.jsonl"


def test_nessun_modulo_del_progetto_tiene_i_percorsi_veri():
    # la fixture non si chiede per nome: deve agire da sola (autouse)
    finta = src.config.CHROMA_DIR.parent
    assert src.config.CHROMA_DIR != CHROMA_VERO
    veri = {CHROMA_VERO, FILE_CONTESTI_VERO}
    trovati = [
        (nome, attributo)
        for nome, modulo in list(sys.modules.items())
        if nome.split(".")[0] in MODULI_DEL_PROGETTO
        for attributo in ("CHROMA_DIR", "FILE_CONTESTI")
        if getattr(modulo, attributo, None) in veri
    ]
    assert trovati == []
    for modulo in (
        src.config,
        src.motore,
        src.vectorstore,
        scripts.ingestione.archivio_postgres,
        scripts.diagnostica.impronte_ordini,
    ):
        assert modulo.CHROMA_DIR == finta / "chroma"
    assert src.motore.FILE_CONTESTI == finta / "contesti_avvisi.jsonl"


def test_l_archivio_predefinito_del_motore_non_e_quello_vero():
    archivio = src.motore.ArchivioChroma(src.motore.CHROMA_DIR)
    assert archivio.cartella != CHROMA_VERO
    assert archivio.file_contesti != FILE_CONTESTI_VERO
    # la cartella finta è vuota: carica_motore si fermerebbe sul file dei
    # contesti, prima di aprire qualunque Chroma
    assert list(src.motore.CHROMA_DIR.parent.iterdir()) == []
