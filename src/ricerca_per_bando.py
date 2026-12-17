"""Le ricerche della griglia della tappa 6b: trovare i bandi (docs/piano-tappa-6b.md).

Tre ricerche, ciascuna propone fino a MASSIMO_BANDI_SELEZIONATI famiglie
di bandi, anche nessuna (sezione 6.1):
- S, "schede": i bandi delle righe di dettaglio_bando (colonna_schede);
- P, "parole": le radici delle parole della domanda negli avvisi
  (IndiceParole.proponi);
- R, "significato": i bandi dei frammenti di avviso nelle prime 3
  posizioni della ricerca di oggi (colonna_significato).
Una famiglia proposta da due o tre colonne è concorde (Griglia).

Regole comuni: solo bandi di natura "bando"; una famiglia occupa un posto
solo. Famiglia: una componente connessa dei gemelli diretti per titolo
(quota_titoli almeno SOGLIA_GEMELLI, la regola di gemelli_per_titolo) tra
tutti i bandi di natura "bando". Sui 22 bandi con avvisi del 17/12/2026 dà
gli stessi gruppi della misura di R da sola (misura_r_h.py, sezione 8.5).

Il predicato `ammesso(id_bando)` decide quali bandi si possono proporre:
nella 6b vale sempre vero (sempre_ammesso). Il conteggio delle famiglie di
una radice si fa su tutti gli avvisi; il restringimento ai bandi ammessi
verrà dopo (sezione 6.3), e per questo l'indice tiene per ogni radice
l'insieme delle famiglie, non solo il loro numero.

Niente di questo modulo entra nella richiesta al modello: la griglia la
calcola prepara di src/chains/rag.py, solo con RICERCHE_GRIGLIA acceso.
"""

import sqlite3
from collections import defaultdict
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field

import snowballstemmer
from rank_bm25 import BM25Okapi

from src.config import MASSIMO_BANDI_SELEZIONATI, SOGLIA_GEMELLI
from src.database.interrogazioni_bandi import SOLO_BANDI, quota_titoli
from src.recupero_documenti import e_frammento_di_avviso
from src.retrieval import tokenizza

# I nomi delle ricerche, come si scrivono in RICERCHE_GRIGLIA (sezione 6.4)
SCHEDE, PAROLE, SIGNIFICATO = "schede", "parole", "significato"
RICERCHE = (SCHEDE, PAROLE, SIGNIFICATO)

# Le interrogazioni del repertorio che riguardano i bandi: la griglia si
# calcola solo se il router ne ha chiamata almeno una (sezione 6.2)
INTERROGAZIONI_SUI_BANDI = (
    "bandi_aperti_per_ente",
    "bandi_in_scadenza",
    "bandi_scaduti_per_ente",
    "bandi_per_beneficiario",
    "bandi_per_tema",
    "dettaglio_bando",
)

# Una radice è indicativa se sta negli avvisi di 1, 2 o 3 famiglie
FAMIGLIE_INDICATIVE = 3
# Le posizioni della ricerca R da cui si prendono i bandi
POSIZIONI_SIGNIFICATO = 3
# Il punteggio BM25 si confronta arrotondato, come nella sezione 6.1
DECIMALI_BM25 = 9


def sempre_ammesso(_id_bando: str) -> bool:
    """Il predicato della 6b: ogni bando si può proporre (decisione 3)."""
    return True


def chiama_i_bandi(esiti: Iterable) -> bool:
    """Se tra gli esiti c'è almeno un'interrogazione sui bandi."""
    return any(nome in INTERROGAZIONI_SUI_BANDI for nome, _ in esiti)


# --- radici ---


class Radici:
    """Lo stemmer italiano di Snowball, con le radici già calcolate in memoria."""

    def __init__(self) -> None:
        self._stemmer = snowballstemmer.stemmer("italian")
        self._calcolate: dict[str, str] = {}

    def radice(self, parola: str) -> str:
        r = self._calcolate.get(parola)
        if r is None:
            r = self._stemmer.stemWord(parola)
            self._calcolate[parola] = r
        return r

    def radici(self, testo: str) -> list[str]:
        """Le radici delle parole di `tokenizza`, nell'ordine, con le ripetizioni."""
        return [self.radice(p) for p in tokenizza(testo)]


# --- famiglie ---


@dataclass(frozen=True)
class Famiglie:
    """Le famiglie dei bandi: per ogni id la sua famiglia, e i membri.

    L'id di una famiglia è il più piccolo dei suoi membri. Un bando che non
    è qui (non c'è, o non è di natura "bando") non ha famiglia e non si
    propone.
    """

    di: dict[str, str]
    membri: dict[str, tuple[str, ...]]

    def famiglia(self, id_bando: str | None) -> str | None:
        return self.di.get(id_bando) if id_bando else None


def famiglie_dai_titoli(titoli: dict[str, str], soglia=SOGLIA_GEMELLI) -> Famiglie:
    """Le componenti connesse dei gemelli diretti: quota_titoli almeno soglia."""
    ids = sorted(titoli)
    vicini: dict[str, set[str]] = {i: set() for i in ids}
    for n, a in enumerate(ids):
        for b in ids[n + 1 :]:
            if quota_titoli(titoli[a], titoli[b]) >= soglia:
                vicini[a].add(b)
                vicini[b].add(a)
    di: dict[str, str] = {}
    membri: dict[str, tuple[str, ...]] = {}
    for i in ids:
        if i in di:
            continue
        gruppo, coda = set(), [i]
        while coda:
            x = coda.pop()
            if x not in gruppo:
                gruppo.add(x)
                coda.extend(vicini[x] - gruppo)
        ordinati = tuple(sorted(gruppo))
        membri[ordinati[0]] = ordinati
        for x in ordinati:
            di[x] = ordinati[0]
    return Famiglie(di, membri)


def famiglie_dal_database(conn: sqlite3.Connection) -> Famiglie:
    """Le famiglie dei bandi di natura "bando" di SQLite."""
    righe = conn.execute(f"SELECT id, titolo FROM bandi WHERE {SOLO_BANDI} ORDER BY id")
    return famiglie_dai_titoli({r[0]: r[1] or "" for r in righe})


# --- le proposte di una colonna ---


@dataclass(frozen=True)
class Proposta:
    """Una famiglia proposta da una colonna.

    bandi: i bandi della famiglia da cui viene la proposta (per P il bando
    del frammento migliore); parole, fonte e pagina: il motivo, solo per P.
    """

    famiglia: str
    bandi: tuple[str, ...]
    parole: tuple[str, ...] = ()
    fonte: str | None = None
    pagina: object = None


def _raccolte(
    ids: Iterable[str], famiglie: Famiglie, ammesso: Callable[[str], bool]
) -> dict[str, list[str]]:
    """Gli id raccolti in famiglie, nell'ordine della prima comparsa."""
    raccolte: dict[str, list[str]] = {}
    for i in ids:
        f = famiglie.famiglia(i)
        if f is None or not ammesso(i):
            continue
        bandi = raccolte.setdefault(f, [])
        if i not in bandi:
            bandi.append(i)
    return raccolte


def colonna_schede(
    esiti: Iterable,
    famiglie: Famiglie,
    ammesso: Callable[[str], bool] = sempre_ammesso,
    posti: int = MASSIMO_BANDI_SELEZIONATI,
) -> tuple[Proposta, ...]:
    """S: i bandi delle righe dei risultati di dettaglio_bando, se le famiglie
    sono al più `posti`; se sono di più, niente.

    Le liste per beneficiario, tema, ente e scadenza non propongono: sono in
    ordine di scadenza, non di pertinenza (sezione 6.1).
    """
    ids = [
        voce.id_bando
        for nome, risultato in esiti
        if nome == "dettaglio_bando"
        for voce in (getattr(risultato, "voci", None) or [])
        if voce.id_bando
    ]
    raccolte = _raccolte(ids, famiglie, ammesso)
    if len(raccolte) > posti:
        return ()
    return tuple(Proposta(f, tuple(b)) for f, b in raccolte.items())


def colonna_significato(
    metadati: Iterable[dict],
    famiglie: Famiglie,
    ammesso: Callable[[str], bool] = sempre_ammesso,
    posizioni: int = POSIZIONI_SIGNIFICATO,
) -> tuple[Proposta, ...]:
    """R: i bandi dei frammenti di avviso nelle prime `posizioni`, in famiglie.

    metadati: quelli dei frammenti nell'ordine della ricerca di oggi
    (recupera_riordinati). Nessun frammento di avviso lì: niente.
    """
    ids = [
        m.get("id_bando")
        for m in list(metadati)[:posizioni]
        if e_frammento_di_avviso(m) and m.get("id_bando")
    ]
    return tuple(
        Proposta(f, tuple(b)) for f, b in _raccolte(ids, famiglie, ammesso).items()
    )


class IndiceParole:
    """P: le radici delle parole negli avvisi, per famiglia (sezione 6.1).

    Si costruisce una volta dai frammenti già in memoria del motore (testi
    puliti, senza contesto): niente tabella nuova. Contano solo i frammenti
    di avviso (e_frammento_di_avviso) dei bandi con una famiglia. Il BM25 è
    quello della variante B della fermata 2 (rank_bm25 con i parametri di
    default su tutti i frammenti, sulle radici); serve solo a ordinare.
    """

    def __init__(
        self,
        testi: Iterable[str],
        metadati: Iterable[dict],
        famiglie: Famiglie,
        radici: Radici | None = None,
    ) -> None:
        self.radici = radici or Radici()
        self.famiglie = famiglie
        self.metadati = tuple(metadati)
        testi = tuple(testi)
        per_radice: dict[str, set[str]] = defaultdict(set)
        per_famiglia: dict[str, list[int]] = defaultdict(list)
        documenti = []
        for i, (testo, meta) in enumerate(zip(testi, self.metadati, strict=True)):
            radici_testo = self.radici.radici(testo)
            documenti.append(radici_testo)
            f = famiglie.famiglia(meta.get("id_bando"))
            if f is None or not e_frammento_di_avviso(meta):
                continue
            per_famiglia[f].append(i)
            for r in radici_testo:
                per_radice[r].add(f)
        self.famiglie_per_radice: dict[str, frozenset[str]] = {
            r: frozenset(f) for r, f in per_radice.items()
        }
        self.per_famiglia: dict[str, tuple[int, ...]] = {
            f: tuple(i) for f, i in per_famiglia.items()
        }
        self.bm25 = BM25Okapi(documenti) if documenti else None

    def proponi(
        self,
        domanda: str,
        ammesso: Callable[[str], bool] = sempre_ammesso,
        posti: int = MASSIMO_BANDI_SELEZIONATI,
    ) -> tuple[Proposta, ...]:
        """Le famiglie proposte da P per la domanda, al più `posti`.

        - una radice è indicativa se sta negli avvisi di 1..FAMIGLIE_INDICATIVE
          famiglie; nessuna radice indicativa: niente;
        - una radice in una sola famiglia porta sempre quella famiglia; se le
          famiglie così sono più di `posti`, niente;
        - i posti che restano vanno alle altre famiglie con radici
          indicative, in quest'ordine: più radici indicative; somma di
          1/(famiglie della radice) più alta; BM25 del frammento migliore
          più alto, a DECIMALI_BM25 decimali; id della famiglia.
        Le famiglie della radice unica vengono prima, nello stesso ordine.
        """
        parole = tokenizza(domanda)
        radici_domanda = [self.radici.radice(p) for p in parole]
        indicative = {
            r: self.famiglie_per_radice[r]
            for r in dict.fromkeys(radici_domanda)
            if 1 <= len(self.famiglie_per_radice.get(r, ())) <= FAMIGLIE_INDICATIVE
        }
        if not indicative or self.bm25 is None:
            return ()
        punteggi = self.bm25.get_scores(radici_domanda)

        def frammenti(f: str) -> list[int]:
            return [
                i
                for i in self.per_famiglia.get(f, ())
                if ammesso(self.metadati[i]["id_bando"])
            ]

        radici_di: dict[str, list[str]] = defaultdict(list)
        for r, fams in indicative.items():
            for f in sorted(fams):
                if frammenti(f):
                    radici_di[f].append(r)
        uniche = {
            next(iter(fams))
            for fams in indicative.values()
            if len(fams) == 1 and next(iter(fams)) in radici_di
        }
        if len(uniche) > posti:
            return ()

        def migliore(f: str) -> int:
            # a pari punteggio il primo nell'ordine dei frammenti (per id)
            return max(frammenti(f), key=lambda i: (punteggi[i], -i))

        def chiave(f: str) -> tuple:
            rs = radici_di[f]
            return (
                -len(rs),
                -sum(1 / len(indicative[r]) for r in rs),
                -round(float(punteggi[migliore(f)]), DECIMALI_BM25),
                f,
            )

        scelte = sorted(uniche, key=chiave)
        altre = sorted((f for f in radici_di if f not in uniche), key=chiave)
        scelte += altre[: posti - len(scelte)]
        proposte = []
        for f in scelte:
            i = migliore(f)
            trovate = set(radici_di[f])
            meta = self.metadati[i]
            proposte.append(
                Proposta(
                    f,
                    (meta["id_bando"],),
                    parole=tuple(
                        dict.fromkeys(
                            p
                            for p, r in zip(parole, radici_domanda, strict=True)
                            if r in trovate
                        )
                    ),
                    fonte=meta.get("fonte"),
                    pagina=meta.get("page"),
                )
            )
        return tuple(proposte)


# --- la griglia ---


@dataclass(frozen=True)
class Griglia:
    """Le colonne accese, ciascuna con le sue proposte, nell'ordine."""

    colonne: dict[str, tuple[Proposta, ...]]
    famiglie: Famiglie = field(repr=False, compare=False, default=None)

    def concordi(self) -> list[str]:
        """Le famiglie proposte da almeno due colonne, in ordine di id."""
        conte: dict[str, int] = defaultdict(int)
        for proposte in self.colonne.values():
            for p in proposte:
                conte[p.famiglia] += 1
        return sorted(f for f, n in conte.items() if n >= 2)

    def concordi_tra_gemelli(self) -> list[str]:
        """Le famiglie concordi in cui le colonne propongono bandi diversi.

        Valgono come concordi (sezione 6.1); si riportano anche a parte.
        """
        uscita = []
        for f in self.concordi():
            insiemi = {
                frozenset(p.bandi)
                for proposte in self.colonne.values()
                for p in proposte
                if p.famiglia == f
            }
            if len(insiemi) > 1:
                uscita.append(f)
        return uscita

    def come_dati(self) -> dict:
        """La griglia in tipi semplici, per l'esito di prepara e le misure."""
        usate = {p.famiglia for ps in self.colonne.values() for p in ps}
        membri = self.famiglie.membri if self.famiglie is not None else {}
        return {
            "colonne": {
                nome: [
                    {
                        "famiglia": p.famiglia,
                        "bandi": list(p.bandi),
                        **(
                            {
                                "parole": list(p.parole),
                                "fonte": p.fonte,
                                "pagina": p.pagina,
                            }
                            if nome == PAROLE
                            else {}
                        ),
                    }
                    for p in proposte
                ]
                for nome, proposte in self.colonne.items()
            },
            "famiglie": {f: list(membri.get(f, (f,))) for f in sorted(usate)},
            "concordi": self.concordi(),
            "concordi_tra_gemelli": self.concordi_tra_gemelli(),
        }
