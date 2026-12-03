"""Il valore nella sua prova (C1, C2) e nella pagina (C1p, C2p), su testi finti."""

import csv
import json
import os
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

import pytest

from scripts.diagnostica import controlla_valore_prova as c

# --- C1: il confronto del verificatore ---


def test_data_con_anno_compare():
    assert c.compare("scadenza", "2027-01-31", "entro le ore 16 del 31 gennaio 2027")
    assert c.compare("scadenza", "2026-11-30", "fino al 30/11/2026 alle 12")


def test_data_senza_anno_non_compare():
    # "10 Novembre" senza anno non vale 2026-11-10 (regola dichiarata)
    assert not c.compare(
        "apertura", "2026-11-10", "dalle ore 12.00 di martedì 10 Novembre"
    )


def test_data_calcolata_non_compare():
    # E2: la pagina da' la regola, non la data
    prova = "fino al duecentosettantesimo giorno dalla pubblicazione sul BURT"
    assert not c.compare("scadenza", "2027-07-18", prova)


def test_importo_compare_anche_senza_euro():
    assert c.compare("dotazione", "367643.8", "dotazione di € 367.643,80")
    assert c.compare("contributo_max", "30000", "B4 | 30.000")


def test_percentuale_tra_le_percentuali():
    assert c.compare("contributo_perc", "60", "contributo pari al 60% della spesa")
    assert not c.compare("contributo_perc", "60", "entro 60 giorni")


# --- C2: piu' importi della stessa famiglia ---


def test_importi_accanto_a_euro():
    assert c.importi("€ 18.000,00 per dodici mesi") == {Decimal(18000)}
    assert c.importi("pari a 10.000 euro") == {Decimal(10000)}
    assert c.importi("1,2 milioni di euro") == {Decimal(1200000)}
    assert c.importi("Euro 9.000 per B1, euro 4.500 per B3") == {
        Decimal(9000),
        Decimal(4500),
    }


def test_primo_estremo_di_un_intervallo():
    assert c.importi("contributo da 1.200 a 30.000 euro") == {
        Decimal(1200),
        Decimal(30000),
    }
    assert c.importi("tra € 50.000 e € 100.000") == {Decimal(50000), Decimal(100000)}


def test_numeri_senza_euro_e_anni_non_sono_importi():
    testo = (
        "nel 2026, entro 30 giorni, progetti di 12 mesi, 5.000 abitanti, 10.000 euro"
    )
    assert c.importi(testo) == {Decimal(10000)}
    # un intervallo senza euro non da' importi
    assert c.importi("da 3 a 5 anni") == set()


def test_stesso_importo_due_volte_conta_uno():
    assert not c.piu_valori("contributo_max", "massimo 30.000 euro (30.000,00 €)")


def test_piu_valori_importi_e_percentuali():
    assert c.piu_valori("contributo_max", "massimale 100.000 euro, 112.500 euro per C")
    assert not c.piu_valori("contributo_max", "massimale 100.000 euro per 12 mesi")
    assert c.piu_valori("contributo_perc", "80% elevabile al 90%")
    assert not c.piu_valori("contributo_perc", "fino al 100% della spesa, 5.000 euro")


def test_le_date_non_hanno_c2():
    assert not c.ha_c2("scadenza")
    with pytest.raises(ValueError):
        c.dello_stesso_tipo("scadenza", "testo")


# --- Frasi e FAQ ---


def test_frasi_per_riga_e_per_punto_ma_non_dopo_le_abbreviazioni():
    testo = "Art. 5 contributo di 9.000 euro. Il resto segue.\nB3 | 1.800 | 4.500"
    assert c.frasi(testo) == [
        "Art. 5 contributo di 9.000 euro.",
        "Il resto segue.",
        "B3 | 1.800 | 4.500",
    ]


def test_c2p_guarda_le_frasi_col_valore():
    testo = (
        "Il contributo massimo è di 30.000 euro per B4 e B5, 4.500 euro per B3.\n"
        "La dotazione è di 85.000 euro."
    )
    con = c.frasi_col_valore("contributo_max", "30000", testo)
    assert len(con) == 1 and c.piu_valori("contributo_max", con[0])
    con = c.frasi_col_valore("dotazione", "85000", testo)
    assert len(con) == 1 and not c.piu_valori("dotazione", con[0])


def test_taglia_faq_tiene_solo_le_righe_prima():
    testo = (
        "Titolo\nScadenza 5 dicembre 2026\nFAQ - Domande frequenti\nD: segreto\nR: no"
    )
    tenuto, tenute, totali = c.taglia_faq(testo)
    assert tenuto == "Titolo\nScadenza 5 dicembre 2026"
    assert (tenute, totali) == (2, 5)
    assert "segreto" not in tenuto


def test_taglia_faq_solo_per_cultura_e_sport():
    html = "<p>Dotazione 5.000.000 euro</p><h2>Domande Frequenti</h2><p>segreto</p>"
    assert "segreto" not in c.testo_da_html(html, "sport-missione-comune-2026")
    assert "segreto" in c.testo_da_html(html, "altro-bando")


# --- Prova salvata e scelta della pagina ---


def risposta(campi: dict) -> c.Risposta:
    return c.Risposta(Path("x.json"), date(2026, 11, 13), campi, None)


def test_prova_valida_solo_se_il_valore_e_quello_del_csv():
    r = risposta({"pubblicato_il": ("2025-03-20", "pubblicato il 20 marzo 2025")})
    assert c.prova_valida("pubblicato_il", "2026-11-03", r) == (None, "altro valore")
    r = risposta({"contributo_max": ("10.000 euro", "fino a 10.000 euro")})
    assert c.prova_valida("contributo_max", "10000", r) == (
        "fino a 10.000 euro",
        "valida",
    )


def test_prove_che_non_sono_prove():
    r = risposta({"dotazione": ("5000", "formato non conforme")})
    assert c.prova_valida("dotazione", "5000", r) == (None, "senza prova")
    r = risposta({"dotazione": (None, "campo assente")})
    assert c.prova_valida("dotazione", "5000", r) == (None, "senza prova")
    assert c.prova_valida("dotazione", "5000", None) == (None, "nessuna risposta")


def pagina(giorno: int, ordine: int) -> c.Pagina:
    return c.Pagina(date(2026, 11, giorno), ordine, f"p{ordine}", Path("x"), False)


def test_pagina_piu_vicina_all_estrazione_poi_ordine():
    vicina = pagina(19, 3)
    assert c.scegli_pagina([pagina(23, 2), vicina], date(2026, 11, 18)) is vicina
    # stessa distanza (un giorno prima e uno dopo): vince l'ordine
    prima = pagina(17, 2)
    assert c.scegli_pagina([pagina(19, 3), prima], date(2026, 11, 18)) is prima
    assert c.scegli_pagina([], date(2026, 11, 18)) is None


# --- La misura intera, su cartelle finte ---


def scrivi_csv(percorso: Path, colonne: list[str], righe: list[dict]) -> None:
    with percorso.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=colonne)
        w.writeheader()
        w.writerows(righe)


@pytest.fixture
def archivio(tmp_path):
    processed = tmp_path / "processed"
    grezzi = tmp_path / "dati-grezzi"
    estrazioni = grezzi / "estrazioni"
    for cartella in (processed, estrazioni, grezzi / "avvisi/2026-11-19/pagine"):
        cartella.mkdir(parents=True)
    vuoto = dict.fromkeys(c.CAMPI, "")
    scrivi_csv(
        processed / "bandi.csv",
        ["id", "url", "verificato_il", *c.CAMPI],
        [
            {
                **vuoto,
                "id": "con-prova",
                "url": "https://esempio.it/a",
                "verificato_il": "2026-11-13",
                "scadenza": "2026-12-15",
                "contributo_max": "600",
            },
            {
                **vuoto,
                "id": "con-pagina",
                "url": "https://esempio.it/b",
                "verificato_il": "2026-11-11",
                "scadenza": "2027-07-18",
                "contributo_max": "30000",
                "dotazione": "85000",
            },
            {
                **vuoto,
                "id": "senza-niente",
                "url": "https://esempio.it/c",
                "verificato_il": "2026-11-13",
                "dotazione": "1000",
            },
        ],
    )
    scrivi_csv(
        processed / "scadenze_bando.csv",
        ["id_bando", "numero", "apertura", "scadenza", "frase"],
        [
            {
                "id_bando": "con-prova",
                "numero": "1",
                "apertura": "",
                "scadenza": "2026-12-15",
                "frase": "entro il 15 dicembre 2026",
            }
        ],
    )
    modello = {
        "scadenza": {
            "valore": "2026-12-15",
            "confidenza": "alta",
            "prova": "entro il 15/12/2026",
        },
        "contributo_max": {
            "valore": "600 euro",
            "confidenza": "alta",
            "prova": "contributo da 300 a 600 euro",
        },
    }
    (estrazioni / "2026-11-13_con-prova.json").write_text(
        json.dumps(
            {
                "id_bando": "con-prova",
                "url": "https://esempio.it/a",
                "estratto_il": "2026-11-13T10:00:00+01:00",
                "testo": "testo della pagina",
                "risposta": json.dumps(modello),
            }
        ),
        encoding="utf-8",
    )
    (grezzi / "avvisi/2026-11-19/pagine/con-pagina.html").write_text(
        "<p>Chiusura al duecentosettantesimo giorno.</p>"
        "<p>Massimo 30.000 euro per B4, 4.500 euro per B3.</p>"
        "<p>Dotazione 85.000 euro.</p>",
        encoding="utf-8",
    )
    return grezzi, estrazioni, processed


def per_nome(esito: c.Esito) -> dict:
    return {(v.id_bando, v.nome): v for v in esito.valori}


def test_misura_divide_prova_salvata_pagina_e_niente(archivio):
    grezzi, estrazioni, processed = archivio
    esito = c.misura(grezzi, estrazioni, processed)
    v = per_nome(esito)

    # misura 1: C1 sulla prova; C2 trova due importi nella prova
    assert v["con-prova", "scadenza"].controlli == {"C1": True}
    assert v["con-prova", "contributo_max"].controlli == {"C1": True, "C2": False}
    assert v["con-prova", "scadenze_bando riga 1 scadenza"].controlli == {"C1": True}

    # misura 2: la data calcolata non e' nella pagina (C1p); il massimo e'
    # in una frase con due importi (C2p); la dotazione no
    assert v["con-pagina", "scadenza"].controlli == {"C1p": False, "C1v": False}
    assert v["con-pagina", "contributo_max"].controlli == {
        "C1p": True,
        "C2p": False,
        "C1v": True,
        "C2v": False,
    }
    assert v["con-pagina", "dotazione"].controlli["C2p"] is True
    assert v["con-pagina", "contributo_max"].pagina == "avvisi 2026-11-19"

    # nessuna prova e nessuna pagina: nessun controllo
    assert v["senza-niente", "dotazione"].controlli == {}
    assert esito.risposte_lette == 1 and esito.bandi_con_risposta == 1


def test_il_formato_del_12_11_si_legge_senza_pkl(tmp_path):
    percorso = tmp_path / "2026-11-12_vecchio.json"
    percorso.write_text(
        json.dumps(
            {
                "url": "https://esempio.it/v/",
                "estratto_il": "2026-11-12",
                "modello": "m",
                "estrazione": {
                    "campi": [
                        {"nome": "dotazione", "valore": 5000, "prova": "5.000 euro"}
                    ]
                },
            }
        ),
        encoding="utf-8",
    )
    (tmp_path / "2026-11-12_vecchio.testo.txt").write_text("testo", encoding="utf-8")
    (tmp_path / "2026-11-12_vecchio.pkl").write_bytes(b"non si apre")
    url, r = c.leggi_risposta(percorso)
    assert url == "https://esempio.it/v"
    assert r.campi == {"dotazione": (5000, "5.000 euro")}
    assert r.testo == "testo" and r.estratto_il == date(2026, 11, 12)


def test_pagina_txt_con_la_data_del_file(tmp_path):
    processed = tmp_path / "processed"
    processed.mkdir()
    salvato = processed / "pagina_b.txt"
    salvato.write_text("testo", encoding="utf-8")
    quando = date(2026, 9, 14)
    secondi = os.path.getmtime(salvato)
    giorno = datetime(2026, 9, 14, 12, tzinfo=c.FUSO).timestamp()
    os.utime(salvato, (secondi, giorno))
    candidate = c.candidate_di({"id": "b", "url": ""}, None, tmp_path, processed)
    assert [(p.etichetta, p.data) for p in candidate] == [("pagina_*.txt", quando)]


# --- Terza misura ---


def test_c1v_accetta_giorno_e_mese_senza_anno():
    testo = "a partire dal 12 novembre (giorno successivo alla pubblicazione)"
    assert not c.compare("apertura", "2026-11-12", testo)
    assert c.compare_v("apertura", "2026-11-12", testo)
    assert not c.compare_v("apertura", "2026-11-13", testo)


def test_c2v_guarda_le_righe_vicine_e_i_centesimi():
    tabella = "Contributo massimo\nB1\n9.000,00\nB3\n4.500,00\nB4\n30.000,00"
    assert c.piu_valori_vicini("contributo_max", "30000", tabella) is True
    # C2p non lo vede: la frase e' la sola cella
    assert c.frasi_col_valore("contributo_max", "30000", tabella) == ["30.000,00"]
    assert not c.piu_valori("contributo_max", "30.000,00")
    lontano = "massimo 30.000,00\n" + "riga\n" * 4 + "altro 9.000,00"
    assert c.piu_valori_vicini("contributo_max", "30000", lontano) is False
    assert c.piu_valori_vicini("contributo_max", "123", lontano) is None
