"""Fall 1: Sonderfall-Liste (Kruecke) gegen Grundregel (sauber).

Aufgabe: Ein eingegebenes Schachfeld wie ' E4 ' pruefen und normalisiert
('e4') zurueckgeben, oder None bei ungueltiger Eingabe.

Ursache in einem Satz:
Jedes gueltige Schachfeld besteht nach dem Bereinigen aus genau einer Spalte
'a' bis 'h' und einer Zeile '1' bis '8', nicht aus einer festen Liste bekannter Felder.
"""

from __future__ import annotations

BEKANNTE_FELDER = ["e4", "d4", "e5", "d5", "c4", "f3", "c5", "g1", "h1"]


def feld_pruefen_kruecke(eingabe: str) -> str | None:
    """Vorher: nach mehreren KI-Korrekturrunden voller Sonderfaelle."""
    if eingabe == "E4" or eingabe == " e4":
        return "e4"
    if eingabe == "D4" or eingabe == " d4 ":
        return "d4"
    if eingabe in BEKANNTE_FELDER:
        return eingabe
    return None


def feld_pruefen_sauber(eingabe: str) -> str | None:
    """Nachher: einmal normalisieren, dann die allgemeine Regel pruefen."""
    if not isinstance(eingabe, str):
        return None
    feld = eingabe.strip().lower()
    if len(feld) == 2 and feld[0] in "abcdefgh" and feld[1] in "12345678":
        return feld
    return None
