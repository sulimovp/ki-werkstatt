---
name: neuer-chat-uebergabe
description: Lade diesen Skill, wenn ein Chat lang wird, das Thema wechselt oder die KI frühere Regeln vergisst, damit du mit einer 10-Zeilen-Übergabe sauber in einem frischen Chat weiterarbeitest.
---

# Neuer Chat mit 10-Zeilen-Übergabe

Sobald ein Chat viele Nachrichten oder mehrere Teilaufgaben enthält, verdünnt der alte Verlauf die Aufmerksamkeit des Modells. Statt im langen Thread weiterzudiskutieren, schliesst du ihn sauber ab und startest neu. Ein langer Chat belastet ausserdem dein Nutzungslimit, weil das Modell bei jeder Nachricht und bei jedem Werkzeugschritt den ganzen bisherigen Verlauf erneut liest.

## Ablauf

1. Aktualisiere `STATE.md` (was fertig ist, was offen bleibt) und `NOTES.md` (falls neue Fakten aufgetaucht sind).
2. Fülle die 10-Zeilen-Übergabe unten mit den echten Dateinamen und Ergebnissen aus.
3. Öffne einen **neuen Chat** und füge genau diese 10 Zeilen als erste Nachricht ein.

Schlägt die KI selbst einen neuen Chat vor, erledigt sie Schritt 1 und 2 und gibt die ausgefüllte Übergabe in einem einzigen Textblock aus, den du nur noch kopierst. Ein blosses «mach besser einen neuen Chat auf» ohne diesen Block zählt nicht: Dann müsstest du den Stand aus dem Gedächtnis zusammensuchen, und genau dabei gehen Entscheidungen verloren.

## 10-Zeilen-Vorlage für den frischen Chat

```text
1. Projekt: [Name] (lies zuerst AGENTS.md und STATE.md)
2. Ziel heute: [Eine konkrete Aufgabe in einem Satz]
3. Stand: [Was bereits läuft und zuletzt getestet wurde]
4. Getroffene Entscheidung 1: [z. B. Stufe 1 bleibt statisch ohne Server]
5. Getroffene Entscheidung 2: [z. B. Beispieldaten liegen in data/puzzles.json]
6. Relevante Dateien: [z. B. app.py, test_app.py, ARCHITEKTUR.md]
7. Offener Punkt 1: [Was jetzt konkret gebaut oder repariert wird]
8. Offener Punkt 2: [Was bewusst noch zurückgestellt ist]
9. Grenze: [Was in diesem Schritt nicht geändert werden darf]
10. Fertig, wenn: [Exakter Prüfbefehl, z. B. python -m pytest -q grün]
```

## Fertig, wenn

- `STATE.md` und `NOTES.md` auf dem aktuellen Stand gespeichert sind.
- Der neue Chat mit einer ausgefüllten 10-Zeilen-Übergabe statt mit 50 alten Nachrichten gestartet ist.
