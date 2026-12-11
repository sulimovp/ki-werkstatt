"""1:1-Python-Spiegel der hardwarefreien Logik aus reaktionsspiel/reaction_logic.h.

So koennen PROG1-Studierende die gesamte Zustandsmaschine direkt auf dem PC mit pytest
testen, bevor der Sketch auf einen Arduino Uno oder in Wokwi geladen wird.
"""

from __future__ import annotations

DEBOUNCE_MS = 40
MIN_WAIT_MS = 1500
MAX_WAIT_MS = 4500
UINT32_MASK = 0xFFFFFFFF

STATE_IDLE = "IDLE"
STATE_WAITING = "WAITING"
STATE_SIGNAL = "SIGNAL"
STATE_RESULT = "RESULT"
STATE_FALSE_START = "FALSE_START"

EVENT_NONE = "NONE"
EVENT_ROUND_STARTED = "ROUND_STARTED"
EVENT_SIGNAL_ON = "SIGNAL_ON"
EVENT_MEASURED = "MEASURED"
EVENT_FALSE_START = "FALSE_START"


def elapsed_u32(now_ms: int, start_ms: int) -> int:
    """Modulo-2^32-Differenz wie bei unsigned long (uint32_t) auf dem Arduino."""
    return (now_ms - start_ms) & UINT32_MASK


def clamp_wait(delay_ms: int) -> int:
    if delay_ms < MIN_WAIT_MS:
        return MIN_WAIT_MS
    if delay_ms > MAX_WAIT_MS:
        return MAX_WAIT_MS
    return delay_ms


def create_game() -> dict:
    """Legt den Anfangszustand als Dictionary an (PROG1-Stil ohne Klassen)."""
    return {
        "state": STATE_IDLE,
        "state_since_ms": 0,
        "wait_duration_ms": MIN_WAIT_MS,
        "last_press_ms": 0,
        "has_last_press": False,
        "last_reaction_ms": 0,
        "best_reaction_ms": 0,
        "has_best": False,
    }


def tick(game: dict, now_ms: int) -> str:
    if game["state"] == STATE_WAITING:
        if elapsed_u32(now_ms, game["state_since_ms"]) >= game["wait_duration_ms"]:
            game["state"] = STATE_SIGNAL
            game["state_since_ms"] = now_ms & UINT32_MASK
            return EVENT_SIGNAL_ON
    return EVENT_NONE


def press_button(game: dict, now_ms: int, planned_wait_ms: int) -> str:
    now_u32 = now_ms & UINT32_MASK
    if game["has_last_press"] and elapsed_u32(now_u32, game["last_press_ms"]) < DEBOUNCE_MS:
        return EVENT_NONE
    game["last_press_ms"] = now_u32
    game["has_last_press"] = True

    if game["state"] in (STATE_IDLE, STATE_RESULT, STATE_FALSE_START):
        game["state"] = STATE_WAITING
        game["state_since_ms"] = now_u32
        game["wait_duration_ms"] = clamp_wait(planned_wait_ms)
        return EVENT_ROUND_STARTED

    if game["state"] == STATE_WAITING:
        game["state"] = STATE_FALSE_START
        game["state_since_ms"] = now_u32
        return EVENT_FALSE_START

    if game["state"] == STATE_SIGNAL:
        reaction = elapsed_u32(now_u32, game["state_since_ms"])
        game["last_reaction_ms"] = reaction
        if not game["has_best"] or reaction < game["best_reaction_ms"]:
            game["best_reaction_ms"] = reaction
            game["has_best"] = True
        game["state"] = STATE_RESULT
        game["state_since_ms"] = now_u32
        return EVENT_MEASURED

    return EVENT_NONE


def compare_two_players(
    time_p1_ms: int,
    false_p1: bool,
    time_p2_ms: int,
    false_p2: bool,
) -> int:
    """1 = Spieler 1 gewinnt, 2 = Spieler 2 gewinnt, 0 = Gleichstand."""
    if false_p1 and false_p2:
        return 0
    if false_p1:
        return 2
    if false_p2:
        return 1
    if time_p1_ms < time_p2_ms:
        return 1
    if time_p2_ms < time_p1_ms:
        return 2
    return 0
