"""Fall 2: Breites try/except versteckt Fehler statt die Ursache zu loesen.

Aufgabe: Trefferquote in Prozent aus einem Dictionary {'geloest': int, 'versuche': int}
berechnen. Bei 0 Versuchen soll 0.0 zurueckkommen.

Ursache in einem Satz:
Nur 0 Versuche ist ein gueltiger Randfall; Tippfehler im Schluessel oder falsche
Datentypen muessen sichtbar scheitern statt still 0.0 zu liefern.
"""

from __future__ import annotations


def trefferquote_kruecke(statistik: dict) -> float:
    """Vorher: except Exception schluckt ZeroDivisionError UND echte Programmfehler."""
    try:
        return round(100.0 * statistik["geloest"] / statistik["versuche"], 1)
    except Exception:
        return 0.0


def trefferquote_sauber(statistik: dict) -> float:
    """Nachher: Randfall explizit behandeln, echte Fehler sofort melden."""
    geloest = statistik["geloest"]
    versuche = statistik["versuche"]
    if (
        isinstance(geloest, bool)
        or isinstance(versuche, bool)
        or not isinstance(geloest, int)
        or not isinstance(versuche, int)
    ):
        raise TypeError("geloest und versuche muessen ganze Zahlen sein")
    if geloest < 0 or versuche < 0 or geloest > versuche:
        raise ValueError("Ungueltige Zaehler: 0 <= geloest <= versuche erwartet")
    if versuche == 0:
        return 0.0
    return round(100.0 * geloest / versuche, 1)
