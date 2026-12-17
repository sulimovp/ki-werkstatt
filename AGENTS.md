# Einstieg für KI-Assistenten: KI-Werkstatt

Dieses Repository gehört zur PROG1-Zusatzsession «KI-Werkstatt» an der ZHAW. Studierende richten damit zuerst einmal ihren Rechner ein (globale Regeln, Skills, Brücke zum Arbeiter) danach gelten sie in jedem Projekt automatisch.

## Orientierung im Repository

| Was du suchst | Ort |
|---|---|
| Überblick und Story der 90-Minuten-Session | `README.md` |
| Einmalige Einrichtung und globale Regeln | `EINRICHTEN.md`, `global/REGELN.md` |
| Projektvorlagen und Skills | `vorlage/` |
| Folien (offline HTML) und Dozenten-Leitfaden | `lektion/folien.html`, `lektion/ablauf_dozent.md` |
| Offline-Demo zu Aufmerksamkeit (Attention) | `demos/attention/` |
| Laufendes Beispiel: Schach-Puzzle-Duell (Stufe 1 und 2) | `demos/prototyp-schach/` |
| Drei Vorher/Nachher-Paare ohne Krücken | `demos/effizienter-code/` |
| Arduino-Reaktionsspiel (Sketch, Logiktests, Wokwi) | `demos/arduino-reaktionsspiel/` |
| Rollenmodell, Modellstufen, Cross-Family-Beispiele und Umgang mit dem Nutzungslimit | `modelle.md` |
| Projektideen mit Architektur-Entscheidungen | `ideen.md` |
| Alle externen Fakten mit URL und Lesedatum | `quellen.md` |

## Aufträge von Studierenden

| Satz des Studierenden | Was du tust |
|---|---|
| «Richte meinen Rechner ... ein. Boss: ... Arbeiter: ...» | Folge `EINRICHTEN.md` Schritt für Schritt, ohne weitere Rückfragen. |
| Irgendeine Aufgabe in einem Projekt, oder optional «Neues Projekt: ...» | Nach der Einrichtung gelten die globalen Regeln automatisch (Abschnitte «In jedem Projekt» und «Neues Projekt» in `global/REGELN.md`). |

Frage nie nach Ordner, Projektname oder Ziel. Installation und Anmeldung einer CLI erledigt der Studierende selbst; du erklärst nur die Schritte.

## Prüfbefehle für dieses Repository selbst

```powershell
python -m pytest -q
```

## Tu das nicht

- Verändere keine Dateien in `ki_werkstatt`, wenn du eigentlich das neue Projekt des Studierenden einrichten sollst.
- Kopiere keine fremden Secrets, Tokens oder persönlichen Daten in Vorlagen.
- Behaupte nie «eingerichtet» oder «getestet», bevor du die erzeugten Dateien und Tests wirklich geprüft hast.
