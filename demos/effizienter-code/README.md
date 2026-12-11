# Effizienter Code ohne Krücken (Block 7)

Wenn eine KI einen Fehler erst im dritten oder vierten Anlauf behebt, lagert sich oft Flickwerk an: eine Sonderfall-Abfrage für genau den gemeldeten Testfall, ein breites `try/except`, das den Fehler stumm schaltet, oder eine Wiederholungsschleife am Symptom. Alle drei Dateien hier nutzen nur Python aus PROG1 (Strings, Dictionaries, Listen, Funktionen, `random`) und gehören zum Schach-Puzzle-Thema der Session.

## Die drei Vorher/Nachher-Paare

| Datei | Typische Krücke (Vorher) | Ursache und saubere Lösung (Nachher) |
|---|---|---|
| `fall1_sonderfaelle.py` | Einzelne `if`-Sonderfälle plus kurze Liste bekannter Felder | Einmal `strip().lower()`, dann die allgemeine Schachbrett-Regel (`a` bis `h`, `1` bis `8`) prüfen |
| `fall2_fehler_verstecken.py` | `except Exception: return 0.0` schluckt Tippfehler und falsche Typen | Nur `versuche == 0` explizit behandeln; fehlerhafte Schlüssel und Typen sofort melden |
| `fall3_retry_symptom.py` | 10 Zufallsversuche gegen Duplikate plus stiller Rückgriff auf `puzzles[0]` | Offene Aufgaben einmal filtern; bei leerer Liste `None` zurückgeben |

## Ausführen

```powershell
python -m pytest -q demos/effizienter-code
```

## Selbstcheck in einem frischen Chat

Nach jeder Fehlerbehebung, die mehr als einen Anlauf gebraucht hat, öffnest du einen frischen Chat ohne den bisherigen Verlauf. Du gibst dem Modell ausschliesslich die Aufgabe und den fertigen Code (nicht die alte Fehlersuche) und verwendest diesen Prompt:

```text
Hier sind die Aufgabenstellung und der fertige Code. Du siehst den bisherigen Chat bewusst nicht.
Prüfe den Code auf Fehler, Sonderfall-Krücken, verschluckte Ausnahmen und überflüssige
Wiederholungsschleifen. Nenne zu jedem Fund die Datei, die Zeilennummer, die Ursache in einem
Satz und den einfachsten sauberen Umbau. Wenn alles sauber ist, sag genau das.
```
