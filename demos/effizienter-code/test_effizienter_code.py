"""Tests fuer alle drei Vorher/Nachher-Paare in demos/effizienter-code."""

from __future__ import annotations

import random
import pytest

from fall1_sonderfaelle import feld_pruefen_kruecke, feld_pruefen_sauber
from fall2_fehler_verstecken import trefferquote_kruecke, trefferquote_sauber
from fall3_retry_symptom import naechstes_puzzle_kruecke, naechstes_puzzle_sauber


def test_fall1_kruecke_scheitert_an_allgemeinen_feldern():
    assert feld_pruefen_kruecke("E4") == "e4"
    # Ein ganz normales gueltiges Feld ausserhalb der Sonderliste scheitert:
    assert feld_pruefen_kruecke("b7") is None
    assert feld_pruefen_kruecke(" H8\n") is None


def test_fall1_sauber_prueft_alle_64_felder():
    for spalte in "abcdefgh":
        for zeile in "12345678":
            assert feld_pruefen_sauber(f" {spalte.upper()}{zeile} ") == f"{spalte}{zeile}"
    for ungueltig in ["", "e9", "i4", "e0", "e44", "4e", "xx"]:
        assert feld_pruefen_sauber(ungueltig) is None


def test_fall2_kruecke_versteckt_tippfehler_im_schluessel():
    # Tippfehler im Schluessel ('gelost' statt 'geloest') liefert still 0.0 statt Fehler:
    kaputte_daten = {"gelost": 8, "versuche": 10}
    assert trefferquote_kruecke(kaputte_daten) == 0.0
    # Die saubere Funktion deckt den Bug sofort auf:
    with pytest.raises(KeyError):
        trefferquote_sauber(kaputte_daten)


def test_fall2_sauber_behandelt_randfall_und_fehler():
    assert trefferquote_sauber({"geloest": 0, "versuche": 0}) == 0.0
    assert trefferquote_sauber({"geloest": 3, "versuche": 4}) == 75.0
    with pytest.raises(TypeError):
        trefferquote_sauber({"geloest": "3", "versuche": 4})
    with pytest.raises(TypeError):
        trefferquote_sauber({"geloest": True, "versuche": 4})
    with pytest.raises(ValueError):
        trefferquote_sauber({"geloest": 5, "versuche": 4})


def test_fall3_kruecke_liefert_duplikat_wenn_fast_alle_geloest():
    puzzles = [{"id": f"p{i}"} for i in range(20)]
    geloest = {f"p{i}" for i in range(19)}  # nur p19 ist noch offen
    # Mit festem Seed verfehlt die 10-Versuche-Schleife p19 und liefert das bereits geloeste p0:
    ergebnis_kruecke = naechstes_puzzle_kruecke(puzzles, geloest, random.Random(42))
    assert ergebnis_kruecke["id"] == "p0"
    assert ergebnis_kruecke["id"] in geloest

    # Wenn alle 20 geloest sind, liefert die Kruecke trotzdem p0 statt None:
    alle_geloest = {f"p{i}" for i in range(20)}
    assert naechstes_puzzle_kruecke(puzzles, alle_geloest, random.Random(42)) == puzzles[0]


def test_fall3_sauber_findet_immer_offenes_puzzle_oder_none():
    puzzles = [{"id": f"p{i}"} for i in range(20)]
    geloest = {f"p{i}" for i in range(19)}
    for seed in range(25):
        wahl = naechstes_puzzle_sauber(puzzles, geloest, random.Random(seed))
        assert wahl is not None and wahl["id"] == "p19"

    alle_geloest = {f"p{i}" for i in range(20)}
    assert naechstes_puzzle_sauber(puzzles, alle_geloest, random.Random(0)) is None
