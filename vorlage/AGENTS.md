# Einstieg für KI-Assistenten: [Projektname]

Kurze Beschreibung: [Ziel in einem Satz]

## Hier starten

| Frage | Datei |
|---|---|
| Was ist erledigt, was ist offen, was kommt als Nächstes? | `STATE.md` |
| Welche Fakten und Eigenheiten haben wir unterwegs entdeckt? | `NOTES.md` |
| Warum haben wir diese Datenbank / Struktur gewählt? | `ARCHITEKTUR.md` |
| Dauerhafte Leitplanken (immer oder pro Dateityp aktiv) | `.cursor/rules/*.mdc` (Tabelle unten) |
| Schritt-für-Schritt-Abläufe (nur bei Bedarf laden) | `.claude/skills/*/SKILL.md` (Kopie in `.cursor/skills/`) |

## Pfadregeln (für alle Werkzeuge)

| Regeldatei | Gilt für (Dateimuster / Glob) | Inhalt |
|---|---|---|
| `.cursor/rules/projekt-regeln.mdc` | Alle Aufgaben (`alwaysApply`) | Einstieg über `STATE.md`, keine Geheimnisse, keine losen Logs im Hauptordner |
| `.cursor/rules/code-qualitaet.mdc` | Python-Dateien (`**/*.py`) | Lesbarer Code, keine Sonderfall-Krücken, nach Änderungen `pytest` ausführen |
| `.cursor/rules/sprache-und-doku.mdc` | Texte und Webseiten (`**/*.md`, `**/*.html`) | Schweizer Deutsch (`ss`, «...»), keine Gedankenstriche, belegte Zahlen |

## Befehle

```powershell
# Alle Tests ausführen (an dein Projekt anpassen)
python -m pytest -q
```

## Modell-Routen

Trage hier einmalig ein, welches Werkzeug dein Boss (Haupt-Assistent) ist und welches Modell einer anderen Firma als Arbeiter prüft. Der Skill `zweite-familie-pruefen` liest diese Liste:

- Boss (Haupt-Assistent): [z. B. Claude Code, Codex, Antigravity]
- Arbeiter (Modell einer anderen Firma als der Boss; bei Ausfall gilt die nächste Zeile):
  1. [z. B. `agy -p` (Google, Antigravity CLI)]
  2. [z. B. `codex exec` (OpenAI)]
  3. [z. B. Web-Chat manuell]

## Grundregeln

- Ein Chat pro klar abgegrenzter Aufgabe. Wird der Chat lang, nutze den Skill `neuer-chat-uebergabe`.
- Behaupte nie «fertig» oder «Tests bestehen», ohne den Prüfbefehl frisch ausgeführt und die Ausgabe gelesen zu haben (Skill `frische-pruefung`).
- An Schlüsselpunkten (Architektur, Sicherheit, vor einer Abgabe oder nach zwei gescheiterten Bug-Versuchen) prüft eine zweite Modellfamilie unabhängig mit (Skill `zweite-familie-pruefen`).
- Nutze für Routineprüfungen ein günstiges Arbeitsmodell und spare das stärkste Modell für Architektur- und Sicherheitsfragen auf.
- Nenne in jedem Auftrag die Dateien, die gelesen werden sollen, statt «lies das ganze Projekt».
- Bei mehreren Anläufen für einen Bug folgt vor dem Abschluss der Skill `aufraeumen-ohne-kruecken`.
- Teste neue Ideen zuerst klein ohne Server (Skill `idee-testen`); vor jedem Backend oder jeder Datenbank entsteht zuerst `ARCHITEKTUR.md` (Skill `architektur-entscheiden`).
- Geheimnisse (API-Schlüssel, Passwörter, `.env`) gehören nie in Code, Doku oder Git.

## Tu das nicht

- Kopiere keine langen Skill-Anleitungen in diese Datei; halte `AGENTS.md` unter 120 Zeilen.
- Lege keine losen Planungs- oder Log-Dateien im Hauptordner ab; Status gehört in `STATE.md`, Entdeckungen in `NOTES.md`.
- Erfinde keine Zahlen, Paketversionen oder Testergebnisse.

## Empfohlener erster Prompt für jeden neuen Chat

> Lies `AGENTS.md` und `STATE.md`. Meine Aufgabe heute: [Aufgabe in 1 bis 2 Sätzen]. Nutze die passenden Regeln und Skills und prüfe das Ergebnis vor der Antwort.
