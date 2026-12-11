# Arduino-Reaktionsspiel (Block 8, Option A)

Eine kleine Hardware-Demo aus einem Standard-Arduino-Uno-Starterkit: Nach Tastendruck wartet das Spiel eine zufällige Zeit zwischen 1.5 und 4.5 Sekunden, schaltet dann die grüne LED samt kurzem Piepton ein und misst die Reaktionszeit in Millisekunden über den seriellen Monitor. Drückt man zu früh, meldet der Summer einen Fehlstart.

## Architekturprinzip: Logik von Hardware trennen

Der gesamte Spielablauf (Zustandsübergänge, Entprellen, Fehlstart, Bestzeit und 32-Bit-Überlauf von `millis()`) liegt hardwarefrei in `reaktionsspiel/reaction_logic.h`. Der eigentliche Sketch `reaktionsspiel/reaktionsspiel.ino` liest nur den Taster und schaltet LED, Summer und serielle Ausgabe. Der 1:1-Python-Spiegel `reaction_logic.py` erlaubt es PROG1-Studierenden, dieselbe Logik ohne Hardware mit `pytest` auf dem PC zu testen.

## Verkabelung der 1-Spieler-Basis (Arduino Uno Starterkit)

| Bauteil | Anschluss 1 | Anschluss 2 | Hinweis |
|---|---|---|---|
| Grüne LED + 220-Ohm-Widerstand | Pin 8 (Anode über Widerstand) | GND (Kathode) | Signal zum Drücken |
| Taster (Pushbutton) | Pin 2 | GND | Nutzt `INPUT_PULLUP`, kein externer Widerstand nötig |
| Passiver Summer (Buzzer) | Pin 9 | GND | Kurzer Ton bei Signal, tiefer Ton bei Fehlstart |

## Im Browser testen (Wokwi)

Öffne `https://wokwi.com/projects/new/arduino-uno`, kopiere `reaktionsspiel/reaktionsspiel.ino` und `reaktionsspiel/reaction_logic.h` (als neue Datei `reaction_logic.h` im Tab-Menü) hinein und ersetze `diagram.json` durch die Datei aus diesem Ordner. Klicke auf Start und beobachte den seriellen Monitor unten.

## Tests und eigene Installation von `arduino-cli`

PC-Logiktests (vom Repo-Wurzelordner):

```powershell
python -m pytest -q demos/arduino-reaktionsspiel
```

Wenn du den Sketch lokal auf deinem eigenen Laptop kompilieren willst, lade `arduino-cli` kostenlos von der offiziellen Release-Seite herunter (`https://github.com/arduino/arduino-cli/releases`), entpacke die Datei in einen Ordner auf deinem `PATH` und installiere einmalig das Paket für Arduino Uno:

```powershell
arduino-cli core update-index
arduino-cli core install arduino:avr
arduino-cli compile --fqbn arduino:avr:uno demos/arduino-reaktionsspiel/reaktionsspiel
```

Hinweis vor der Lektion: Die Kompilierung beider Sketches, die PC-Logiktests und beide Wokwi-Diagramme sind geprüft; der physische Steckbrett-Test am echten Arduino Uno erfolgt durch den Dozenten vor der Stunde.

## Prompt für die Live-Erweiterung auf 2 Spieler

```text
Lies demos/arduino-reaktionsspiel/reaktionsspiel/reaction_logic.h, reaktionsspiel.ino
und diagram.json. Baue in einem neuen Ordner eine echte 2-Spieler-Version:
- Spieler 1 nutzt Taster an Pin 2 (INPUT_PULLUP) und eine gelbe Sieger-LED an Pin 7.
- Spieler 2 nutzt Taster an Pin 3 (INPUT_PULLUP) und eine rote Sieger-LED an Pin 6.
- Die grüne Signal-LED bleibt an Pin 8, der Summer an Pin 9.
- Bei einem Gleichstand (beide drücken innerhalb von 15 ms nach dem Signal) leuchten
  beide Sieger-LEDs gleichzeitig und die serielle Ausgabe meldet beide Zeiten.
- Bei einem Fehlstart vor dem grünen Licht gewinnt sofort die andere Person.
Trenne wieder die reine Logik in eine eigene Header-Datei, aktualisiere diagram.json
für Wokwi, ergänze PC-Unit-Tests in test_reaktionsspiel.py und kompiliere mit
arduino-cli für arduino:avr:uno.
```

## Fertiger Fallback (`fallback_2spieler/`)

Falls die Live-Runde wegen Zeit oder Technik übersprungen wird, liegt die komplette, für `arduino:avr:uno` kompilierte 2-Spieler-Version fertig unter `fallback_2spieler/` (`fallback_2spieler.ino`, `two_player_logic.h`, `diagram.json`, `compile.log`) samt Python-Spiegel `two_player_logic.py` und bestandenen Tests in `test_reaktionsspiel.py`.
