#ifndef REACTION_LOGIC_H
#define REACTION_LOGIC_H

#include <stdint.h>

enum GameState {
  STATE_IDLE = 0,
  STATE_WAITING = 1,
  STATE_SIGNAL = 2,
  STATE_RESULT = 3,
  STATE_FALSE_START = 4
};

enum GameEvent {
  EVENT_NONE = 0,
  EVENT_ROUND_STARTED = 1,
  EVENT_SIGNAL_ON = 2,
  EVENT_MEASURED = 3,
  EVENT_FALSE_START = 4
};

static const uint32_t DEBOUNCE_MS = 40;
static const uint32_t MIN_WAIT_MS = 1500;
static const uint32_t MAX_WAIT_MS = 4500;

struct ReactionGame {
  GameState state;
  uint32_t state_since_ms;
  uint32_t wait_duration_ms;
  uint32_t last_press_ms;
  bool has_last_press;
  uint32_t last_reaction_ms;
  uint32_t best_reaction_ms;
  bool has_best;

  void reset() {
    state = STATE_IDLE;
    state_since_ms = 0;
    wait_duration_ms = MIN_WAIT_MS;
    last_press_ms = 0;
    has_last_press = false;
    last_reaction_ms = 0;
    best_reaction_ms = 0;
    has_best = false;
  }

  static uint32_t clamp_wait(uint32_t delay_ms) {
    if (delay_ms < MIN_WAIT_MS) return MIN_WAIT_MS;
    if (delay_ms > MAX_WAIT_MS) return MAX_WAIT_MS;
    return delay_ms;
  }

  GameEvent tick(uint32_t now_ms) {
    if (state == STATE_WAITING) {
      // Subtraktion in uint32_t bleibt auch beim millis()-Ueberlauf korrekt.
      if ((uint32_t)(now_ms - state_since_ms) >= wait_duration_ms) {
        state = STATE_SIGNAL;
        state_since_ms = now_ms;
        return EVENT_SIGNAL_ON;
      }
    }
    return EVENT_NONE;
  }

  GameEvent press_button(uint32_t now_ms, uint32_t planned_wait_ms) {
    if (has_last_press && (uint32_t)(now_ms - last_press_ms) < DEBOUNCE_MS) {
      return EVENT_NONE;
    }
    last_press_ms = now_ms;
    has_last_press = true;

    if (state == STATE_IDLE || state == STATE_RESULT || state == STATE_FALSE_START) {
      state = STATE_WAITING;
      state_since_ms = now_ms;
      wait_duration_ms = clamp_wait(planned_wait_ms);
      return EVENT_ROUND_STARTED;
    }
    if (state == STATE_WAITING) {
      state = STATE_FALSE_START;
      state_since_ms = now_ms;
      return EVENT_FALSE_START;
    }
    if (state == STATE_SIGNAL) {
      last_reaction_ms = (uint32_t)(now_ms - state_since_ms);
      if (!has_best || last_reaction_ms < best_reaction_ms) {
        best_reaction_ms = last_reaction_ms;
        has_best = true;
      }
      state = STATE_RESULT;
      state_since_ms = now_ms;
      return EVENT_MEASURED;
    }
    return EVENT_NONE;
  }
};

// Hilfsfunktion fuer die Live-Erweiterung auf 2 Spieler:
// 1 = Spieler 1 gewinnt, 2 = Spieler 2 gewinnt, 0 = Gleichstand.
inline int compare_two_players(uint32_t time_p1_ms, bool false_p1,
                               uint32_t time_p2_ms, bool false_p2) {
  if (false_p1 && false_p2) return 0;
  if (false_p1) return 2;
  if (false_p2) return 1;
  if (time_p1_ms < time_p2_ms) return 1;
  if (time_p2_ms < time_p1_ms) return 2;
  return 0;
}

#endif
