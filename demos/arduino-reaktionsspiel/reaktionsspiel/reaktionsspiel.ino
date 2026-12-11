// Reaktionsspiel fuer Arduino Uno (LED + Taster + Summer)
// Die reine Spiel-Logik liegt hardwarefrei in reaction_logic.h.

#include "reaction_logic.h"

const int PIN_BUTTON = 2;  // Taster gegen GND (INPUT_PULLUP)
const int PIN_LED = 8;     // LED ueber 220-Ohm-Widerstand gegen GND
const int PIN_BUZZER = 9;  // Passiver Summer gegen GND

ReactionGame game;
int last_raw_button = HIGH;

void setup() {
  pinMode(PIN_BUTTON, INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);
  pinMode(PIN_BUZZER, OUTPUT);
  digitalWrite(PIN_LED, LOW);

  Serial.begin(9600);
  randomSeed(analogRead(A0));
  game.reset();

  Serial.println(F("Reaktionsspiel bereit! Druecke den Taster fuer eine neue Runde."));
}

void handle_event(GameEvent ev) {
  if (ev == EVENT_ROUND_STARTED) {
    digitalWrite(PIN_LED, LOW);
    Serial.println(F("Warte auf das gruene Licht ... nicht zu frueh druecken!"));
  } else if (ev == EVENT_SIGNAL_ON) {
    digitalWrite(PIN_LED, HIGH);
    tone(PIN_BUZZER, 1000, 120);
    Serial.println(F("JETZT!"));
  } else if (ev == EVENT_MEASURED) {
    digitalWrite(PIN_LED, LOW);
    tone(PIN_BUZZER, 1500, 100);
    Serial.print(F("Reaktionszeit: "));
    Serial.print(game.last_reaction_ms);
    Serial.print(F(" ms | Bestzeit: "));
    Serial.print(game.best_reaction_ms);
    Serial.println(F(" ms"));
    Serial.println(F("Taster druecken fuer die naechste Runde."));
  } else if (ev == EVENT_FALSE_START) {
    digitalWrite(PIN_LED, LOW);
    tone(PIN_BUZZER, 220, 350);
    Serial.println(F("Fehlstart! Du hast vor dem Licht gedrueckt. Nochmal druecken."));
  }
}

void loop() {
  uint32_t now_ms = millis();

  // Zeitgesteuerten Uebergang pruefen (Warten -> Signal)
  GameEvent tick_ev = game.tick(now_ms);
  if (tick_ev != EVENT_NONE) {
    handle_event(tick_ev);
  }

  // Flankenerkennung am Taster (HIGH -> LOW wegen INPUT_PULLUP)
  int raw = digitalRead(PIN_BUTTON);
  if (last_raw_button == HIGH && raw == LOW) {
    uint32_t planned = (uint32_t)random((long)MIN_WAIT_MS, (long)MAX_WAIT_MS + 1);
    GameEvent btn_ev = game.press_button(now_ms, planned);
    if (btn_ev != EVENT_NONE) {
      handle_event(btn_ev);
    }
  }
  last_raw_button = raw;
}
