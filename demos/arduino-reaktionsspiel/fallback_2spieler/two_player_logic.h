#ifndef TWO_PLAYER_LOGIC_H
#define TWO_PLAYER_LOGIC_H

#include <stdint.h>

enum TwoPlayerState {
  TP_IDLE = 0,
  TP_WAITING = 1,
  TP_SIGNAL = 2,
  TP_FINISHED = 3
};

enum TwoPlayerOutcome {
  OUTCOME_NONE = 0,
  OUTCOME_P1_WINS = 1,
  OUTCOME_P2_WINS = 2,
  OUTCOME_TIE = 3
};

static const uint32_t TP_DEBOUNCE_MS = 40;
static const uint32_t TP_MIN_WAIT_MS = 1500;
static const uint32_t TP_MAX_WAIT_MS = 4500;
static const uint32_t TP_TIE_WINDOW_MS = 15;
static const uint32_t TP_FINISH_COOLDOWN_MS = 1500;

struct TwoPlayerGame {
  TwoPlayerState state;
  TwoPlayerOutcome outcome;
  uint32_t state_since_ms;
  uint32_t wait_duration_ms;
  uint32_t last_press_ms[2];
  bool has_last_press[2];
  bool p1_pressed_in_signal;
  bool p2_pressed_in_signal;
  uint32_t p1_time_ms;
  uint32_t p2_time_ms;
  bool p1_false_start;
  bool p2_false_start;

  void reset() {
    state = TP_IDLE;
    outcome = OUTCOME_NONE;
    state_since_ms = 0;
    wait_duration_ms = TP_MIN_WAIT_MS;
    last_press_ms[0] = last_press_ms[1] = 0;
    has_last_press[0] = has_last_press[1] = false;
    p1_pressed_in_signal = p2_pressed_in_signal = false;
    p1_time_ms = p2_time_ms = 0;
    p1_false_start = p2_false_start = false;
  }

  static uint32_t clamp_wait(uint32_t delay_ms) {
    if (delay_ms < TP_MIN_WAIT_MS) return TP_MIN_WAIT_MS;
    if (delay_ms > TP_MAX_WAIT_MS) return TP_MAX_WAIT_MS;
    return delay_ms;
  }

  void start_round(uint32_t now_ms, uint32_t planned_wait_ms) {
    state = TP_WAITING;
    outcome = OUTCOME_NONE;
    state_since_ms = now_ms;
    wait_duration_ms = clamp_wait(planned_wait_ms);
    p1_pressed_in_signal = p2_pressed_in_signal = false;
    p1_time_ms = p2_time_ms = 0;
    p1_false_start = p2_false_start = false;
  }

  // Gibt true zurueck, wenn sich der Zustand aendert (Signal an oder Runde beendet).
  bool tick(uint32_t now_ms) {
    if (state == TP_WAITING) {
      if ((uint32_t)(now_ms - state_since_ms) >= wait_duration_ms) {
        state = TP_SIGNAL;
        state_since_ms = now_ms;
        return true;
      }
    } else if (state == TP_SIGNAL) {
      // Nach erstem gueltigem Druck kurz TP_TIE_WINDOW_MS abwarten, damit echte
      // Gleichstaende (innerhalb 15 ms) fair erkannt werden.
      if (p1_pressed_in_signal && !p2_pressed_in_signal) {
        uint32_t first_at = (uint32_t)(state_since_ms + p1_time_ms);
        if ((uint32_t)(now_ms - first_at) > TP_TIE_WINDOW_MS) {
          outcome = OUTCOME_P1_WINS;
          state = TP_FINISHED;
          state_since_ms = now_ms;
          return true;
        }
      } else if (p2_pressed_in_signal && !p1_pressed_in_signal) {
        uint32_t first_at = (uint32_t)(state_since_ms + p2_time_ms);
        if ((uint32_t)(now_ms - first_at) > TP_TIE_WINDOW_MS) {
          outcome = OUTCOME_P2_WINS;
          state = TP_FINISHED;
          state_since_ms = now_ms;
          return true;
        }
      }
    }
    return false;
  }

  // player: 1 oder 2. Gibt true zurueck, wenn eine neue Ausgabe/LED-Aenderung noetig ist.
  bool press(int player, uint32_t now_ms, uint32_t planned_wait_ms) {
    if (player != 1 && player != 2) return false;
    if (state == TP_FINISHED && (uint32_t)(now_ms - state_since_ms) < TP_FINISH_COOLDOWN_MS) {
      // Sperrzeit nach Rundenende: spaete Tastendruecke der unterlegenen Person
      // oder Kontaktprellen werden ignoriert, damit die Sieger-LED sichtbar bleibt.
      return false;
    }
    int idx = player - 1;
    if (has_last_press[idx] && (uint32_t)(now_ms - last_press_ms[idx]) < TP_DEBOUNCE_MS) {
      return false;
    }
    last_press_ms[idx] = now_ms;
    has_last_press[idx] = true;

    if (state == TP_IDLE || state == TP_FINISHED) {
      start_round(now_ms, planned_wait_ms);
      return true;
    }

    if (state == TP_WAITING) {
      if (player == 1) {
        p1_false_start = true;
        outcome = OUTCOME_P2_WINS;
      } else {
        p2_false_start = true;
        outcome = OUTCOME_P1_WINS;
      }
      state = TP_FINISHED;
      state_since_ms = now_ms;
      return true;
    }

    if (state == TP_SIGNAL) {
      uint32_t rt = (uint32_t)(now_ms - state_since_ms);
      if (player == 1 && !p1_pressed_in_signal) {
        p1_pressed_in_signal = true;
        p1_time_ms = rt;
      } else if (player == 2 && !p2_pressed_in_signal) {
        p2_pressed_in_signal = true;
        p2_time_ms = rt;
      } else {
        return false;
      }

      if (p1_pressed_in_signal && p2_pressed_in_signal) {
        uint32_t diff = (p1_time_ms >= p2_time_ms) ? (p1_time_ms - p2_time_ms) : (p2_time_ms - p1_time_ms);
        if (diff <= TP_TIE_WINDOW_MS) {
          outcome = OUTCOME_TIE;
        } else if (p1_time_ms < p2_time_ms) {
          outcome = OUTCOME_P1_WINS;
        } else {
          outcome = OUTCOME_P2_WINS;
        }
        state = TP_FINISHED;
        state_since_ms = now_ms;
        return true;
      }
    }
    return false;
  }

  bool led_signal_on() const { return state == TP_SIGNAL; }
  bool led_p1_win_on() const { return state == TP_FINISHED && (outcome == OUTCOME_P1_WINS || outcome == OUTCOME_TIE); }
  bool led_p2_win_on() const { return state == TP_FINISHED && (outcome == OUTCOME_P2_WINS || outcome == OUTCOME_TIE); }
};

#endif
