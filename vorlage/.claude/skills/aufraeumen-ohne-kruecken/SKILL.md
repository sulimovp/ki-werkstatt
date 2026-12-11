---
name: aufraeumen-ohne-kruecken
description: Lade diesen Skill immer nach einer Fehlerbehebung, die mehr als einen Anlauf gebraucht hat, um Sonderfall-Listen, verschluckte Fehler, blinde Retries und Debug-Reste zu entfernen.
---

# Aufräumen ohne Krücken

Mehrere Korrekturversuche hinterlassen oft Flickwerk: Jeder Fehlversuch fügt ein `if`, ein `try/except` oder eine Wiederholungsschleife hinzu, die am Ende liegen bleibt. Der fertige Code soll so aussehen, als hätte jemand die Ursache von Anfang an gekannt.

## Ablauf

1. **Ursache in einem Satz benennen:** Was genau war kaputt? Wenn du es nicht in einem Satz sagen kannst, suche weiter statt zu flicken.
2. **Gesamte Änderung durchsehen:** Lies alle geänderten Zeilen seit Beginn der Aufgabe (zum Beispiel über `git diff` im Terminal oder in der Änderungsansicht deines Editors) und suche gezielt nach drei typischen Krücken:
   - Sonderfall-Listen für einzelne Testfälle statt der allgemeinen Regel,
   - breite `try/except`-Blöcke, die echte Tippfehler oder falsche Typen stumm schalten,
   - Wiederholungsschleifen (Retries) oder Notfall-Rückgriffe, die nur das Symptom verdecken.
3. **Reste löschen:** Entferne `print`-Debug-Zeilen, auskommentierten Code und ungenutzte Hilfsfunktionen.
4. **Nach jedem Schnitt testen:** Führe `python -m pytest -q` aus, um zu beweisen, dass die gestrichene Krücke nicht nötig war.

## Fertig, wenn

- Die Ursache steht in einem klaren Satz fest.
- Keine Sonderfall-Krücke, kein stummes `except Exception` und keine überflüssige Retry-Schleife mehr im Diff liegt.
- Alle Tests (einschliesslich eines Tests für den ursprünglichen Fehler) frisch bestehen.
