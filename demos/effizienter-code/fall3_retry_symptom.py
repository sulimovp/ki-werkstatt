"""Fall 3: Retry-Schleife am Symptom statt sauberem Filtern der Ursache.

Aufgabe: Ein zufaelliges Schach-Puzzle waehlen, das noch nicht geloest wurde.
Wenn alle Puzzles geloest sind, soll None zurueckkommen.

Ursache in einem Satz:
Wiederholtes Neuziehen aus allen Aufgaben verfehlt offene Aufgaben, sobald fast alle
geloest sind; die Ursache verschwindet, wenn zuerst die offenen Aufgaben gefiltert werden.
"""

from __future__ import annotations

import random


def naechstes_puzzle_kruecke(
    puzzles: list[dict],
    geloeste_ids: set[str],
    rng: random.Random,
) -> dict | None:
    """Vorher: 10 Versuche gegen Duplikate plus stiller Notfall-Rueckgriff auf Index 0."""
    if not puzzles:
        return None
    for _ in range(10):
        kandidat = rng.choice(puzzles)
        if kandidat["id"] not in geloeste_ids:
            return kandidat
    return puzzles[0]


def naechstes_puzzle_sauber(
    puzzles: list[dict],
    geloeste_ids: set[str],
    rng: random.Random,
) -> dict | None:
    """Nachher: offene Puzzles einmal filtern, dann einmal sauber ziehen."""
    offene = [p for p in puzzles if p["id"] not in geloeste_ids]
    if not offene:
        return None
    return rng.choice(offene)
