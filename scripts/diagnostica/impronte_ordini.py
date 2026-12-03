"""Impronte degli ordini dal PC, per la misura 2 della fermata 5 del 19e.

Stampa le stesse impronte della sezione PROVA_ORDINI dell'app di prova
(src/impronte_ordini.py), sullo stesso file di domande: si confrontano solo
le impronte, mai testi (docs/piano-fermata-5.md, sezione 0, decisione 3).

  --domande FILE [--archivio chroma|postgres]
      le impronte di ogni domanda del file e quella complessiva. Con chroma
      (predefinito) il motore legge una copia del Chroma e del file dei
      contesti, senza rete; con postgres legge la tabella del motore
      (ArchivioPostgres, in sola lettura, con DATABASE_URL dal .env).
  --prepara --lato controllo|taratura [--mano] --uscita FILE
      scrive il file delle domande dai fogli della misura del 19d (una riga
      JSON per domanda, con id_bando). Scrive solo sotto ..\\dati-grezzi\\,
      rifiuta un percorso dentro il repository e non stampa testi. Per la
      metà di controllo si usa solo con il via esplicito di chi mantiene il
      progetto (CLAUDE.md, "Mai"), e lo lancia lui.

Uso, dalla cartella del progetto:
  python -m scripts.diagnostica.impronte_ordini --domande ..\\dati-grezzi\\prova\\19e\\fermata-5\\domande.jsonl
"""

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

from src.config import CHROMA_DIR, DATI_GREZZI_DIR, ROOT_DIR
from src.impronte_ordini import FileNonAmmesso, impronte, leggi_domande


def uscita_ammessa(percorso: Path) -> Path:
    """Il percorso del file da scrivere, solo sotto dati-grezzi e fuori dal repository."""
    assoluto = Path(percorso).resolve()
    if assoluto.is_relative_to(ROOT_DIR.resolve()):
        raise SystemExit("rifiutato: il file delle domande non va dentro il repository")
    if not assoluto.is_relative_to(DATI_GREZZI_DIR.resolve()):
        raise SystemExit("rifiutato: il file delle domande va sotto ..\\dati-grezzi\\")
    if assoluto.exists():
        raise SystemExit(f"rifiutato: {assoluto.name} esiste già")
    return assoluto


def domande_della_misura(lato: str, mano: bool) -> list[dict]:
    """Domanda e id_bando dei fatti della misura del 19d, nell'ordine dei fogli."""
    from scripts.diagnostica import misura_recupero_avvisi as mr

    fatti, _ = mr.fatti_della_misura(lato, mano)
    return [{"domanda": str(f["domanda"]), "id_bando": f["id_bando"]} for f in fatti]


def prepara(lato: str, mano: bool, uscita: Path) -> int:
    destinazione = uscita_ammessa(uscita)
    domande = domande_della_misura(lato, mano)
    destinazione.parent.mkdir(parents=True, exist_ok=True)
    with destinazione.open("w", encoding="utf-8", newline="\n") as f:
        for voce in domande:
            f.write(json.dumps(voce, ensure_ascii=False) + "\n")
    print(f"scritte {len(domande)} domande in {destinazione.name}")
    return 0


def motore_e_riordino(archivio: str):
    from src import motore as mt

    if archivio == "postgres":
        return mt.carica_motore(archivio=mt.ArchivioPostgres(), solo_locale=True)
    from scripts.ingestione.carica_avvisi import senza_rete

    senza_rete()
    tmp = tempfile.mkdtemp()
    copia = Path(tmp) / "chroma"
    shutil.copytree(CHROMA_DIR, copia)
    try:
        return mt.carica_motore(archivio=mt.ArchivioChroma(copia), solo_locale=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def stampa_impronte(file_domande: Path, archivio: str) -> int:
    try:
        domande = leggi_domande(Path(file_domande).read_bytes())
    except FileNonAmmesso as errore:
        print(f"File rifiutato: {errore}.")
        return 1
    motore, riordino = motore_e_riordino(archivio)
    for riga in impronte(motore, riordino, domande).testo():
        print(riga)
    return 0


def principale(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    gruppo = parser.add_mutually_exclusive_group(required=True)
    gruppo.add_argument("--domande", type=Path)
    gruppo.add_argument("--prepara", action="store_true")
    parser.add_argument("--archivio", choices=("chroma", "postgres"), default="chroma")
    parser.add_argument("--lato", choices=("controllo", "taratura"))
    parser.add_argument("--mano", action="store_true")
    parser.add_argument("--uscita", type=Path)
    args = parser.parse_args(argv)
    if args.prepara:
        if not args.lato or not args.uscita:
            parser.error("--prepara vuole --lato e --uscita")
        return prepara(args.lato, args.mano, args.uscita)
    return stampa_impronte(args.domande, args.archivio)


if __name__ == "__main__":
    sys.exit(principale())
