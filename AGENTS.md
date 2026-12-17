# Einstieg für KI-Assistenten: KI-Werkstatt

Dieses Repository gehört zur PROG1-Zusatzsession «KI-Werkstatt» an der ZHAW. Wenn dich eine Studentin oder ein Student auf dieses Repository verweist und sagt «richte mein Projekt so ein», übernimmst du die Struktur aus `vorlage/` sauber in deren eigenes Projektverzeichnis.

## Orientierung im Repository

| Was du suchst | Ort |
|---|---|
| Überblick und Story der 90-Minuten-Session | `README.md` |
| Kopierfertiges Starterpaket für neue Projekte | `vorlage/` |
| Folien (offline HTML) und Dozenten-Leitfaden | `lektion/folien.html`, `lektion/ablauf_dozent.md` |
| Offline-Demo zu Aufmerksamkeit (Attention) | `demos/attention/` |
| Laufendes Beispiel: Schach-Puzzle-Duell (Stufe 1 und 2) | `demos/prototyp-schach/` |
| Drei Vorher/Nachher-Paare ohne Krücken | `demos/effizienter-code/` |
| Arduino-Reaktionsspiel (Sketch, Logiktests, Wokwi) | `demos/arduino-reaktionsspiel/` |
| Rollenmodell, Modellstufen, Cross-Family-Beispiele und Umgang mit dem Nutzungslimit | `modelle.md` |
| Projektideen mit Architektur-Entscheidungen | `ideen.md` |
| Alle externen Fakten mit URL und Lesedatum | `quellen.md` |

## Auftrag: Ein neues Studierenden-Projekt aus `vorlage/` einrichten

Führe genau diese Schritte aus, wenn du ein neues Projekt für einen Studierenden anlegst:

1. Frage nur nach zwei Dingen, sofern der Prompt sie nicht schon nennt: dem Boss (welcher Assistent mit welchem Abo) und dem Arbeiter (welches Modell einer anderen Firma, per CLI oder Web-Chat). Frage nicht nach Projektname, Ziel oder Architektur; Zielordner ist der aktuelle Ordner.
2. Kopiere die komplette Struktur aus `vorlage/` in den Zielordner: `AGENTS.md`, `CLAUDE.md`, `STATE.md`, `NOTES.md`, `ARCHITEKTUR.md`, `.gitignore`, `.cursor/rules/` sowie `.claude/skills/` und `.cursor/skills/` (inhaltsgleich).
3. Setze den Ordnernamen als Projektnamen und das heutige Datum für `YYYY-MM-DD` ein. Alle übrigen Platzhalter in eckigen Klammern (Ziel, Beschreibung) bleiben stehen, damit der Studierende sie später ausfüllt.
4. Lass `ARCHITEKTUR.md` als Vorlage stehen. Die Entscheidung trifft der Studierende später mit dem Skill `architektur-entscheiden`, sobald die Idee steht.
5. Trage Boss und Arbeiter unter «Modell-Routen» in `AGENTS.md` ein (Arbeiter von einer anderen Firma als der Boss) und teste eine CLI-Route mit dem Testaufruf aus `README.md`. Installation und Anmeldung erledigt der Studierende selbst; du erklärst nur die Schritte.
6. Prüfe am Schluss, dass `.claude/skills/` und `.cursor/skills/` identisch sind und dass die in `AGENTS.md` genannten Werkzeuge lokal verfügbar sind.

## Prüfbefehle für dieses Repository selbst

```powershell
python -m pytest -q
```

## Tu das nicht

- Verändere keine Dateien in `ki_werkstatt`, wenn du eigentlich das neue Projekt des Studierenden einrichten sollst.
- Kopiere keine fremden Secrets, Tokens oder persönlichen Daten in Vorlagen.
- Behaupte nie «eingerichtet» oder «getestet», bevor du die erzeugten Dateien und Tests wirklich geprüft hast.
