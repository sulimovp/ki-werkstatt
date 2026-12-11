"""PC-Unit-Tests fuer die reine Spiel-Logik des 1- und 2-Spieler-Reaktionsspiels."""

from __future__ import annotations

import json
from pathlib import Path

from reaction_logic import (
    DEBOUNCE_MS,
    EVENT_FALSE_START,
    EVENT_MEASURED,
    EVENT_NONE,
    EVENT_ROUND_STARTED,
    EVENT_SIGNAL_ON,
    MAX_WAIT_MS,
    MIN_WAIT_MS,
    STATE_FALSE_START,
    STATE_IDLE,
    STATE_RESULT,
    STATE_SIGNAL,
    STATE_WAITING,
    compare_two_players,
    create_game,
    press_button,
    tick,
)
from two_player_logic import (
    OUTCOME_P1_WINS,
    OUTCOME_P2_WINS,
    OUTCOME_TIE,
    TP_FINISH_COOLDOWN_MS,
    TP_FINISHED,
    TP_SIGNAL,
    TP_WAITING,
    create_two_player_game,
    led_outputs,
    press_two_player,
    tick_two_player,
)


def test_normal_round_and_best_time():
    g = create_game()
    assert g["state"] == STATE_IDLE

    assert press_button(g, 1000, 2000) == EVENT_ROUND_STARTED
    assert g["state"] == STATE_WAITING
    assert tick(g, 2999) == EVENT_NONE
    assert tick(g, 3000) == EVENT_SIGNAL_ON
    assert g["state"] == STATE_SIGNAL

    assert press_button(g, 3245, 2000) == EVENT_MEASURED
    assert g["state"] == STATE_RESULT
    assert g["last_reaction_ms"] == 245
    assert g["best_reaction_ms"] == 245

    assert press_button(g, 5000, 1800) == EVENT_ROUND_STARTED
    assert tick(g, 6800) == EVENT_SIGNAL_ON
    assert press_button(g, 6990, 1800) == EVENT_MEASURED
    assert g["last_reaction_ms"] == 190
    assert g["best_reaction_ms"] == 190


def test_false_start_before_signal():
    g = create_game()
    assert press_button(g, 100, 2500) == EVENT_ROUND_STARTED
    assert press_button(g, 1200, 2500) == EVENT_FALSE_START
    assert g["state"] == STATE_FALSE_START
    assert g["has_best"] is False

    assert press_button(g, 1400, 1600) == EVENT_ROUND_STARTED
    assert g["state"] == STATE_WAITING


def test_button_debounce_ignores_bounce():
    g = create_game()
    assert press_button(g, 500, 2000) == EVENT_ROUND_STARTED
    assert press_button(g, 500 + DEBOUNCE_MS - 1, 2000) == EVENT_NONE
    assert g["state"] == STATE_WAITING


def test_wait_clamped_to_bounds():
    g = create_game()
    press_button(g, 100, 10)
    assert g["wait_duration_ms"] == MIN_WAIT_MS
    g2 = create_game()
    press_button(g2, 100, 99999)
    assert g2["wait_duration_ms"] == MAX_WAIT_MS


def test_millis_uint32_wraparound():
    g = create_game()
    near_max = 0xFFFFFFFF - 500
    assert press_button(g, near_max, 2000) == EVENT_ROUND_STARTED
    assert tick(g, (near_max + 1999) & 0xFFFFFFFF) == EVENT_NONE
    signal_t = (near_max + 2000) & 0xFFFFFFFF
    assert tick(g, signal_t) == EVENT_SIGNAL_ON
    press_t = (signal_t + 312) & 0xFFFFFFFF
    assert press_button(g, press_t, 2000) == EVENT_MEASURED
    assert g["last_reaction_ms"] == 312


def test_two_player_comparison():
    assert compare_two_players(210, False, 240, False) == 1
    assert compare_two_players(260, False, 240, False) == 2
    assert compare_two_players(220, False, 220, False) == 0
    assert compare_two_players(100, True, 350, False) == 2
    assert compare_two_players(350, False, 100, True) == 1
    assert compare_two_players(100, True, 100, True) == 0


def test_two_player_fallback_win_tie_and_false_start():
    # Spieler 1 schneller (ausserhalb 15-ms-Gleichstandsfenster) -> nur gelbe LED an
    g = create_two_player_game()
    assert press_two_player(g, 1, 1000, 2000) is True
    assert g["state"] == TP_WAITING
    assert tick_two_player(g, 3000) is True
    assert g["state"] == TP_SIGNAL
    assert led_outputs(g) == {"signal": True, "p1_win": False, "p2_win": False}

    assert press_two_player(g, 1, 3210, 2000) is False  # wartet 15 ms auf moeglichen Gleichstand
    assert tick_two_player(g, 3230) is True
    assert g["state"] == TP_FINISHED
    assert g["outcome"] == OUTCOME_P1_WINS
    assert led_outputs(g) == {"signal": False, "p1_win": True, "p2_win": False}

    # Gleichstand (beide innerhalb 15 ms) -> beide Sieger-LEDs leuchten
    g2 = create_two_player_game()
    press_two_player(g2, 2, 1000, 1800)
    tick_two_player(g2, 2800)
    press_two_player(g2, 1, 3000, 1800)
    assert press_two_player(g2, 2, 3010, 1800) is True
    assert g2["outcome"] == OUTCOME_TIE
    assert led_outputs(g2) == {"signal": False, "p1_win": True, "p2_win": True}

    # Fehlstart Spieler 1 -> Spieler 2 gewinnt sofort
    g3 = create_two_player_game()
    press_two_player(g3, 1, 100, 2000)
    assert press_two_player(g3, 1, 900, 2000) is True
    assert g3["outcome"] == OUTCOME_P2_WINS
    assert led_outputs(g3) == {"signal": False, "p1_win": False, "p2_win": True}


def test_two_player_post_finish_cooldown_preserves_winner_led():
    g = create_two_player_game()
    press_two_player(g, 1, 1000, 2000)
    tick_two_player(g, 3000)
    press_two_player(g, 1, 3200, 2000)
    assert tick_two_player(g, 3220) is True
    assert g["state"] == TP_FINISHED
    assert g["outcome"] == OUTCOME_P1_WINS
    assert led_outputs(g) == {"signal": False, "p1_win": True, "p2_win": False}

    # Normaler spaeter Druck der unterlegenen Person (80 ms spaeter) wird ignoriert
    assert press_two_player(g, 2, 3300, 2000) is False
    assert g["state"] == TP_FINISHED
    assert led_outputs(g) == {"signal": False, "p1_win": True, "p2_win": False}

    # Kurz vor Ablauf der Sperrzeit (1499 ms nach Rundenende) bleibt Sieger-LED an
    assert press_two_player(g, 2, 3220 + TP_FINISH_COOLDOWN_MS - 1, 2000) is False
    assert g["state"] == TP_FINISHED
    assert led_outputs(g) == {"signal": False, "p1_win": True, "p2_win": False}

    # Ab Ablauf der 1500-ms-Sperrzeit startet ein Tastendruck sauber eine neue Runde
    assert press_two_player(g, 2, 3220 + TP_FINISH_COOLDOWN_MS, 2000) is True
    assert g["state"] == TP_WAITING
    assert led_outputs(g) == {"signal": False, "p1_win": False, "p2_win": False}


def test_wokwi_diagrams_match_sketch_pins():
    here = Path(__file__).resolve().parent
    diag1 = json.loads((here / "diagram.json").read_text(encoding="utf-8"))
    conns1 = " ".join(c[0] + "->" + c[1] for c in diag1["connections"])
    for pin in ("uno:2", "uno:8", "uno:9"):
        assert pin in conns1

    diag2 = json.loads((here / "fallback_2spieler" / "diagram.json").read_text(encoding="utf-8"))
    conns2 = " ".join(c[0] + "->" + c[1] for c in diag2["connections"])
    for pin in ("uno:2", "uno:3", "uno:6", "uno:7", "uno:8", "uno:9"):
        assert pin in conns2
