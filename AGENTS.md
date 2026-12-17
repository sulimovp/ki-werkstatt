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

1. Kläre Zielordner, Projektname und ein Satz zum Ziel (falls der Prompt diese schon nennt, frage nicht nach, sondern starte direkt).
2. Kopiere die komplette Struktur aus `vorlage/` in den Zielordner: `AGENTS.md`, `CLAUDE.md`, `STATE.md`, `NOTES.md`, `ARCHITEKTUR.md`, `.gitignore`, `.cursor/rules/` sowie `.claude/skills/` und `.cursor/skills/` (inhaltsgleich).
3. Ersetze alle Projekt-Platzhalter in eckigen Klammern sowie `YYYY-MM-DD` in `AGENTS.md`, `STATE.md`, `NOTES.md` und `ARCHITEKTUR.md` durch konkrete Angaben des Projekts (bewusste Ausfüll-Felder im Start-Prompt und in `neuer-chat-uebergabe/SKILL.md` bleiben als Vorlage stehen).
4. Passe die Speicher-Entscheidung in `ARCHITEKTUR.md` anhand der Entscheidungstabelle aus `vorlage/.claude/skills/architektur-entscheiden/SKILL.md` an: einzelne Person oder reine Lese-Seite mit festen Daten bekommt JSON-Datei oder `localStorage`, gemeinsame Schreibdaten mehrerer Personen bekommen eine Datenbank, und bei Geld oder sensiblen Personendaten wird ein externer Anbieter statt Eigenbau gewählt.
5. Trage unter «Modell-Routen» in `AGENTS.md` den Boss und die Prüfzugänge ein, die der Studierende nennt (andere Firma als der Boss, in seiner Reihenfolge), und teste jede CLI-Route mit dem Testaufruf aus `README.md`. Installation und Anmeldung erledigt der Studierende selbst; du erklärst nur die Schritte.
6. Prüfe am Schluss, dass keine Projekt-Platzhalter übrig geblieben sind, dass `.claude/skills/` und `.cursor/skills/` identisch sind und dass die in `AGENTS.md` genannten Werkzeuge lokal verfügbar sind.

## Prüfbefehle für dieses Repository selbst

```powershell
python -m pytest -q
```

## Tu das nicht

- Verändere keine Dateien in `ki_werkstatt`, wenn du eigentlich das neue Projekt des Studierenden einrichten sollst.
- Kopiere keine fremden Secrets, Tokens oder persönlichen Daten in Vorlagen.
- Behaupte nie «eingerichtet» oder «getestet», bevor du die erzeugten Dateien und Tests wirklich geprüft hast.
