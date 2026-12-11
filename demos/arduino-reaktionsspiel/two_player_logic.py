"""1:1-Python-Spiegel der 2-Spieler-Logik aus fallback_2spieler/two_player_logic.h."""

from __future__ import annotations

UINT32_MASK = 0xFFFFFFFF
TP_DEBOUNCE_MS = 40
TP_MIN_WAIT_MS = 1500
TP_MAX_WAIT_MS = 4500
TP_TIE_WINDOW_MS = 15
TP_FINISH_COOLDOWN_MS = 1500

TP_IDLE = "IDLE"
TP_WAITING = "WAITING"
TP_SIGNAL = "SIGNAL"
TP_FINISHED = "FINISHED"

OUTCOME_NONE = "NONE"
OUTCOME_P1_WINS = "P1_WINS"
OUTCOME_P2_WINS = "P2_WINS"
OUTCOME_TIE = "TIE"


def _elapsed(now_ms: int, start_ms: int) -> int:
    return (now_ms - start_ms) & UINT32_MASK


def _clamp(delay_ms: int) -> int:
    return max(TP_MIN_WAIT_MS, min(TP_MAX_WAIT_MS, delay_ms))


def create_two_player_game() -> dict:
    return {
        "state": TP_IDLE,
        "outcome": OUTCOME_NONE,
        "state_since_ms": 0,
        "wait_duration_ms": TP_MIN_WAIT_MS,
        "last_press_ms": [0, 0],
        "has_last_press": [False, False],
        "p1_pressed": False,
        "p2_pressed": False,
        "p1_time_ms": 0,
        "p2_time_ms": 0,
        "p1_false_start": False,
        "p2_false_start": False,
    }


def _start_round(g: dict, now_ms: int, planned_wait_ms: int) -> None:
    g["state"] = TP_WAITING
    g["outcome"] = OUTCOME_NONE
    g["state_since_ms"] = now_ms & UINT32_MASK
    g["wait_duration_ms"] = _clamp(planned_wait_ms)
    g["p1_pressed"] = False
    g["p2_pressed"] = False
    g["p1_time_ms"] = 0
    g["p2_time_ms"] = 0
    g["p1_false_start"] = False
    g["p2_false_start"] = False


def tick_two_player(g: dict, now_ms: int) -> bool:
    now_u32 = now_ms & UINT32_MASK
    if g["state"] == TP_WAITING:
        if _elapsed(now_u32, g["state_since_ms"]) >= g["wait_duration_ms"]:
            g["state"] = TP_SIGNAL
            g["state_since_ms"] = now_u32
            return True
    elif g["state"] == TP_SIGNAL:
        if g["p1_pressed"] and not g["p2_pressed"]:
            first_at = (g["state_since_ms"] + g["p1_time_ms"]) & UINT32_MASK
            if _elapsed(now_u32, first_at) > TP_TIE_WINDOW_MS:
                g["outcome"] = OUTCOME_P1_WINS
                g["state"] = TP_FINISHED
                g["state_since_ms"] = now_u32
                return True
        elif g["p2_pressed"] and not g["p1_pressed"]:
            first_at = (g["state_since_ms"] + g["p2_time_ms"]) & UINT32_MASK
            if _elapsed(now_u32, first_at) > TP_TIE_WINDOW_MS:
                g["outcome"] = OUTCOME_P2_WINS
                g["state"] = TP_FINISHED
                g["state_since_ms"] = now_u32
                return True
    return False


def press_two_player(g: dict, player: int, now_ms: int, planned_wait_ms: int) -> bool:
    if player not in (1, 2):
        return False
    now_u32 = now_ms & UINT32_MASK
    if g["state"] == TP_FINISHED and _elapsed(now_u32, g["state_since_ms"]) < TP_FINISH_COOLDOWN_MS:
        return False
    idx = player - 1
    if g["has_last_press"][idx] and _elapsed(now_u32, g["last_press_ms"][idx]) < TP_DEBOUNCE_MS:
        return False
    g["last_press_ms"][idx] = now_u32
    g["has_last_press"][idx] = True

    if g["state"] in (TP_IDLE, TP_FINISHED):
        _start_round(g, now_u32, planned_wait_ms)
        return True

    if g["state"] == TP_WAITING:
        if player == 1:
            g["p1_false_start"] = True
            g["outcome"] = OUTCOME_P2_WINS
        else:
            g["p2_false_start"] = True
            g["outcome"] = OUTCOME_P1_WINS
        g["state"] = TP_FINISHED
        g["state_since_ms"] = now_u32
        return True

    if g["state"] == TP_SIGNAL:
        rt = _elapsed(now_u32, g["state_since_ms"])
        if player == 1 and not g["p1_pressed"]:
            g["p1_pressed"] = True
            g["p1_time_ms"] = rt
        elif player == 2 and not g["p2_pressed"]:
            g["p2_pressed"] = True
            g["p2_time_ms"] = rt
        else:
            return False

        if g["p1_pressed"] and g["p2_pressed"]:
            diff = abs(g["p1_time_ms"] - g["p2_time_ms"])
            if diff <= TP_TIE_WINDOW_MS:
                g["outcome"] = OUTCOME_TIE
            elif g["p1_time_ms"] < g["p2_time_ms"]:
                g["outcome"] = OUTCOME_P1_WINS
            else:
                g["outcome"] = OUTCOME_P2_WINS
            g["state"] = TP_FINISHED
            g["state_since_ms"] = now_u32
            return True
    return False


def led_outputs(g: dict) -> dict[str, bool]:
    return {
        "signal": g["state"] == TP_SIGNAL,
        "p1_win": g["state"] == TP_FINISHED and g["outcome"] in (OUTCOME_P1_WINS, OUTCOME_TIE),
        "p2_win": g["state"] == TP_FINISHED and g["outcome"] in (OUTCOME_P2_WINS, OUTCOME_TIE),
    }
