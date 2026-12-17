# Einrichten: Regeln, Skills und Arbeiter einmal pro Rechner

Diese Datei ist ein Auftrag an den KI-Assistenten. Der Studierende hat dir einen Satz geschickt, der den Boss (dich, seinen Haupt-Assistenten) und den Arbeiter (ein Modell einer anderen Firma) nennt. Richte damit seinen Rechner einmalig ein, sodass die Regeln und Skills danach in allen seinen Projekten gelten.

Stelle keine Rückfragen zu Ordnern, Projektnamen oder Zielen. Nur wenn der Satz Boss oder Arbeiter nicht nennt, fragst du genau danach und sonst nach nichts. `~` steht für den Benutzerordner (unter Windows der Ordner `%USERPROFILE%`).

## Schritt 1: Repository holen

Klone https://github.com/sulimovp/ki-werkstatt nach `~/ki-werkstatt`. Existiert der Ordner schon, führe dort `git pull` aus. Fehlt Git, erkläre dem Studierenden die Installation (https://git-scm.com/downloads) und halte an.

## Schritt 2: Regeln und Skills an den richtigen Ort kopieren

| Boss | Globale Regeln | Globale Skills |
|---|---|---|
| Claude Code | `~/.claude/CLAUDE.md` | `~/.claude/skills/` |
| Codex | `~/.codex/AGENTS.md` | `~/.agents/skills/` |
| Antigravity (App und CLI `agy`) | `~/.gemini/GEMINI.md` | `~/.agents/skills/` und `~/.gemini/skills/` |
| Cursor | Kein Datei-Ort: Text in Cursor unter Customize, Rules einfügen | `~/.cursor/skills/` |

1. Regeln: Nimm den Inhalt von `~/ki-werkstatt/global/REGELN.md`. Existiert die Regeldatei des Bosses schon, lege zuerst eine Kopie mit der Endung `.bak` an und ersetze nur den Block zwischen `<!-- ki-werkstatt start -->` und `<!-- ki-werkstatt end -->`; fehlt der Block, hänge ihn ans Ende. Eigene Regeln des Studierenden bleiben unverändert. Bei Cursor zeigst du den Text an und erklärst, wo er ihn einfügt.
2. Skills: Kopiere die sechs Ordner aus `~/ki-werkstatt/vorlage/.claude/skills/` in den Skill-Ordner aus der Tabelle. Gleichnamige Ordner aus einer früheren Einrichtung ersetzt du; andere Skills rührst du nicht an.

## Schritt 3: Boss und Arbeiter eintragen

Ersetze im kopierten Regelblock `[Boss]` und `[Arbeiter]` durch die Angaben aus dem Satz, beim Arbeiter mit dem Befehl aus der Tabelle im README (Abschnitt «Boss und Arbeiter verbinden»), zum Beispiel `agy -p (Google, Antigravity CLI)` oder `codex exec (OpenAI)`. Stammen Boss und Arbeiter von derselben Firma, weise darauf hin, dass dann keine zweite Modellfamilie prüft.

## Schritt 4: Die Brücke zum Arbeiter testen

Führe den Testaufruf des Arbeiters aus dem README aus, zum Beispiel `agy -p "Antworte mit genau einem Wort: bereit."`. Antwortet er, ist die Brücke fertig. Fehlt die CLI oder die Anmeldung, nenne die Installations- und Anmeldeschritte aus dem README und bitte den Studierenden, sie selbst auszuführen, weil dabei sein Konto im Spiel ist; danach testest du erneut. Meldet der Arbeiter «no capacity», HTTP 503 oder ein Limit, versuche es nach einigen Minuten noch einmal und melde das Ergebnis ehrlich. Ist der Arbeiter ein Web-Chat, entfällt der Test.

## Schritt 5: Kurz melden

Melde in einer kleinen Tabelle, welche Datei wohin geschrieben wurde, ob eine `.bak`-Kopie entstanden ist und ob der Brückentest geantwortet hat. Schliesse mit dem Hinweis, dass die Regeln ab jetzt in jedem Ordner automatisch gelten: Der Studierende kann jeden Assistenten in einem beliebigen Projekt öffnen und direkt mit seiner Aufgabe beginnen.
