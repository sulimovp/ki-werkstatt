// Fertige 2-Spieler-Erweiterung (Fallback fuer Block 8, Option A)
// Spieler 1: Taster Pin 2, Sieger-LED Pin 7 (gelb)
// Spieler 2: Taster Pin 3, Sieger-LED Pin 6 (rot)
// Gemeinsames Signal: gruene LED Pin 8, Summer Pin 9
// Bei Gleichstand (innerhalb 15 ms) leuchten beide Sieger-LEDs gleichzeitig.

#include "two_player_logic.h"

const int PIN_BTN_P1 = 2;
const int PIN_BTN_P2 = 3;
const int PIN_LED_P2_WIN = 6;
const int PIN_LED_P1_WIN = 7;
const int PIN_LED_SIGNAL = 8;
const int PIN_BUZZER = 9;

TwoPlayerGame game;
int last_btn_p1 = HIGH;
int last_btn_p2 = HIGH;
TwoPlayerState prev_state = TP_IDLE;

void apply_leds() {
  digitalWrite(PIN_LED_SIGNAL, game.led_signal_on() ? HIGH : LOW);
  digitalWrite(PIN_LED_P1_WIN, game.led_p1_win_on() ? HIGH : LOW);
  digitalWrite(PIN_LED_P2_WIN, game.led_p2_win_on() ? HIGH : LOW);
}

void report_transition() {
  apply_leds();
  if (game.state == TP_WAITING) {
    Serial.println(F("Neue 2-Spieler-Runde: warten auf gruenes Licht ..."));
  } else if (game.state == TP_SIGNAL) {
    tone(PIN_BUZZER, 1000, 120);
    Serial.println(F("JETZT!"));
  } else if (game.state == TP_FINISHED) {
    if (game.p1_false_start) {
      tone(PIN_BUZZER, 220, 300);
      Serial.println(F("Fehlstart Spieler 1 -> Spieler 2 gewinnt (rote LED)."));
    } else if (game.p2_false_start) {
      tone(PIN_BUZZER, 220, 300);
      Serial.println(F("Fehlstart Spieler 2 -> Spieler 1 gewinnt (gelbe LED)."));
    } else if (game.outcome == OUTCOME_TIE) {
      tone(PIN_BUZZER, 1200, 220);
      Serial.print(F("Gleichstand! Beide Sieger-LEDs an (P1: "));
      Serial.print(game.p1_time_ms);
      Serial.print(F(" ms, P2: "));
      Serial.print(game.p2_time_ms);
      Serial.println(F(" ms)."));
    } else if (game.outcome == OUTCOME_P1_WINS) {
      tone(PIN_BUZZER, 1500, 140);
      Serial.print(F("Spieler 1 gewinnt mit "));
      Serial.print(game.p1_time_ms);
      Serial.println(F(" ms (gelbe LED)."));
    } else if (game.outcome == OUTCOME_P2_WINS) {
      tone(PIN_BUZZER, 1700, 140);
      Serial.print(F("Spieler 2 gewinnt mit "));
      Serial.print(game.p2_time_ms);
      Serial.println(F(" ms (rote LED)."));
    }
    Serial.println(F("Nach 1.5 s Pause beliebigen Taster druecken fuer die naechste Runde."));
  }
  prev_state = game.state;
}

void setup() {
  pinMode(PIN_BTN_P1, INPUT_PULLUP);
  pinMode(PIN_BTN_P2, INPUT_PULLUP);
  pinMode(PIN_LED_SIGNAL, OUTPUT);
  pinMode(PIN_LED_P1_WIN, OUTPUT);
  pinMode(PIN_LED_P2_WIN, OUTPUT);
  pinMode(PIN_BUZZER, OUTPUT);

  Serial.begin(9600);
  randomSeed(analogRead(A0));
  game.reset();
  apply_leds();
  Serial.println(F("2-Spieler-Reaktionsspiel bereit. Beliebigen Taster druecken zum Start."));
}

void loop() {
  uint32_t now_ms = millis();
  if (game.tick(now_ms) && game.state != prev_state) {
    report_transition();
  }

  int raw1 = digitalRead(PIN_BTN_P1);
  if (last_btn_p1 == HIGH && raw1 == LOW) {
    uint32_t planned = (uint32_t)random((long)TP_MIN_WAIT_MS, (long)TP_MAX_WAIT_MS + 1);
    if (game.press(1, now_ms, planned)) {
      report_transition();
    }
  }
  last_btn_p1 = raw1;

  int raw2 = digitalRead(PIN_BTN_P2);
  if (last_btn_p2 == HIGH && raw2 == LOW) {
    uint32_t planned = (uint32_t)random((long)TP_MIN_WAIT_MS, (long)TP_MAX_WAIT_MS + 1);
    if (game.press(2, now_ms, planned)) {
      report_transition();
    }
  }
  last_btn_p2 = raw2;
}
