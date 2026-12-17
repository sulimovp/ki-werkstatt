# KI-Werkstatt: Vom ersten Satz zur sauberen Architektur

Diese Sammlung gehört zur 90-minütigen Zusatzsession im Modul PROG1 an der ZHAW. Sie richtet sich an Erstsemester-Studierende, die Python bis zu Funktionen, Listen, Dictionaries, Dateien und eigenen Modulen kennen und ChatGPT bisher vor allem in einzelnen losen Chats verwendet haben. Du kannst das gesamte Repository selbst lesen oder es direkt deiner eigenen KI als Bauplan für dein nächstes Projekt übergeben.

## Der Start-Prompt für dein eigenes Projekt

Öffne einen leeren Ordner für dein Projekt in einem Assistenten, der Dateien anlegen kann (Claude Code, Codex, Antigravity oder Cursor; ein reiner Web-Chat genügt dafür nicht), und schicke ihm diesen einen Satz. Er fragt dich dann selbst nach den fehlenden Angaben:

```text
Lies https://github.com/sulimovp/ki-werkstatt (README, AGENTS.md und den Ordner vorlage/) und richte mein Projekt in diesem Ordner genau nach dem «Start-Prompt für dein eigenes Projekt» aus dem README ein. Frag mich zuerst nach Projektname, Ziel in einem Satz, meinem Boss (Haupt-Assistent) und meinen Prüfzugängen einer anderen Firma, statt etwas zu raten.
```

Wenn du die Angaben lieber gleich selbst einträgst, kopiere stattdessen den ausführlichen Prompt. Kopiere diesen Prompt in deinen Haupt-Assistenten (zum Beispiel Claude Code, Codex, Antigravity oder Cursor), wenn du ein neues Projekt mit derselben Struktur aufsetzen willst. Ändere nur die Zeilen in eckigen Klammern: Wer ein anderes Abo hat, trägt bei «Mein Boss» und «Meine Prüfzugänge» einfach die eigenen Werkzeuge ein, der Rest bleibt gleich.

```text
Lies im Repository https://github.com/sulimovp/ki-werkstatt zuerst AGENTS.md, den Ordner vorlage/
und im README den Abschnitt «Boss und zweite Modellfamilie verbinden».
Richte mein neues Projekt im Ordner [mein-projekt] genau nach dieser Struktur ein:
AGENTS.md, CLAUDE.md, STATE.md, NOTES.md, ARCHITEKTUR.md, .gitignore, die Regeln und alle sechs Skills.
Projektname: [Dein Projektname]
Ziel in einem Satz: [Was es tut und für wen]
Mein Boss (Haupt-Assistent): [z. B. Claude Code mit Claude Pro]
Meine Prüfzugänge einer anderen Firma, in dieser Reihenfolge:
[z. B. 1. Antigravity CLI mit meinem Google-Konto, 2. ChatGPT-Web-Chat manuell]
(Falls ich nur ein Abo habe: «nur dieses eine Abo».)
Trage Boss und Prüfzugänge unter «Modell-Routen» in AGENTS.md ein und teste jede CLI-Route
mit dem Testaufruf aus dem README. Fehlt eine CLI oder die Anmeldung, erkläre mir die Schritte,
statt die Route still zu überspringen. Ersetze alle Platzhalter, wähle die kleinste sinnvolle
Stufe in ARCHITEKTUR.md und prüfe am Ende, dass alle Dateien, Regeln und Skills vollständig angelegt sind.
```

Installation und Anmeldung bei einer CLI machst du selbst, weil dabei dein Konto im Spiel ist; der Assistent erklärt dir nur die Schritte. Welche CLI zu welchem Abo passt, zeigt die Tabelle im nächsten Abschnitt.

## Boss und zweite Modellfamilie verbinden

An Schlüsselpunkten wie einer neuen `ARCHITEKTUR.md`, sicherheitsrelevantem Code oder vor einer Abgabe lohnt sich der Blick einer zweiten Modellfamilie, weil zwei getrennt trainierte Systeme selten am selben Denkfehler hängen bleiben (die Gründe und drei reale Fehlerfunde stehen in [modelle.md](modelle.md)). Welches Werkzeug als Boss (dein Haupt-Assistent) arbeitet, hängt von deinem Abo ab, etwa Claude Code, Codex, Antigravity oder Cursor. Statt Dateien jedes Mal von Hand in ein zweites Browserfenster zu kopieren, kann der Boss einmalig ein Modell einer anderen Firma direkt über die Befehlszeile (CLI, kurz für Command-Line Interface) ohne grafische Oberfläche (headless) aufrufen. Das zweite Modell liest dabei einen kurzen Auftrag, schreibt seine Antwort in eine Datei und beendet sich sofort wieder.

Wähle für die Prüfung eine Route einer anderen Firma als deinen Boss und trage deine Reihenfolge einmalig unter «Modell-Routen» in `vorlage/AGENTS.md` ein:

| Was du hast | Was du installierst | Testaufruf |
|---|---|---|
| Google-Konto, Gemini-App oder Google AI Pro/Ultra | Antigravity CLI (`install.ps1` / `install.sh`, danach `agy login`) | `agy -p "Antworte mit genau einem Wort: bereit."` |
| Gemini-API-Schlüssel oder Code Assist | [Gemini CLI](https://github.com/google-gemini/gemini-cli) | `gemini -p "Antworte mit genau einem Wort: bereit."` |
| ChatGPT Plus/Pro oder OpenAI-API-Schlüssel | OpenAI Codex CLI (`npm install -g @openai/codex`, danach `codex`) | `codex exec "Antworte mit genau einem Wort: bereit."` |
| Claude Pro/Max oder Anthropic-API-Schlüssel | [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) | `claude -p "Antworte mit genau einem Wort: bereit."` |
| Nichts zusätzlich | Kostenloser Web-Chat einer anderen Firma | `pruefung/auftrag.md` und Dateien einfügen |

Die Installationsbefehle für Antigravity und Codex lauten: Unter Windows installierst du die Antigravity CLI in PowerShell mit `irm https://antigravity.google/cli/install.ps1 | iex` (unter macOS und Linux im Terminal mit `curl -fsSL https://antigravity.google/cli/install.sh | bash`) und prüfst sie mit `agy --version` und `agy login`. Für die Codex CLI nutzt du `npm install -g @openai/codex` (unter Windows alternativ `powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"`) und meldest dich beim ersten Start von `codex` mit deinem ChatGPT-Abo oder API-Schlüssel an.

Der kostenlose Einzelzugang zu Gemini im Terminal ist am 18.06.2026 von der Gemini CLI zur Antigravity CLI gewechselt (der kostenlose Antigravity-Tarif enthält ein wöchentliches Kontingent mit Gemini 4 Hydrogen; die Gemini CLI richtet sich seither an kostenpflichtige Code-Assist-Angebote und API-Schlüssel). Bei Prüfungen gilt für alle CLIs die gleiche Vorsicht: `codex exec` läuft laut Dokumentation standardmässig schreibgeschützt (gib nie `--sandbox workspace-write` mit; ausserhalb von Git ergänze `--skip-git-repo-check`). Bei Antigravity gibt es keinen dokumentierten Nur-Lesen-Schalter (prüfe Optionen mit `agy --help`, nutze nie `--dangerously-skip-permissions`), und bei Claude Code prüfst du mit `claude --help`, wie du Schreibrechte abschaltest.

Den vollständigen Ablauf vom Prüfauftrag über `git status`, den Umgang mit Ausfällen oder Kontingentgrenzen bis zur Auswertung der Funde enthält der Skill [vorlage/.claude/skills/zweite-familie-pruefen/SKILL.md](vorlage/.claude/skills/zweite-familie-pruefen/SKILL.md) (inhaltsgleich unter [vorlage/.cursor/skills/zweite-familie-pruefen/SKILL.md](vorlage/.cursor/skills/zweite-familie-pruefen/SKILL.md)). Wenn du nur ein einziges Abo hast, nutzt du als ehrlichen Rückfallweg einen frischen Chat derselben Familie ohne Verlauf (`frische-pruefung`) und vermerkst das offen in `NOTES.md`.

## Der rote Faden in acht Blöcken

Durch die ganze Lektion begleitet uns eine einzige Studierenden-Idee: ein «Schach-Puzzle-Duell für die Klasse». Jeder Block löst genau das Problem, an dem der vorherige Schritt ansteht.

1. Zuerst siehst du das fertige Ergebnis von Stufe 1 im Browser, bevor eine einzige Theorie-Folie erscheint. Der klickbare Prototyp liegt unter [demos/prototyp-schach/stufe1/index.html](demos/prototyp-schach/stufe1/index.html), lädt Taktik-Aufgaben aus einer lokalen JSON-Datei im Format der gemeinfreien Lichess-Datenbank (CC0) und kommt ganz ohne Server oder Datenbank aus.
2. Sobald du länger mit einer KI am selben Projekt chattest, scheint sie frühere Absprachen zu vergessen. In Block 2 schauen wir mit den Fingern hinter den Mechanismus der Aufmerksamkeit (Attention): Jedes neue Token verteilt genau 100 Prozent Gewicht über alle bisherigen Tokens, sodass alte Chat-Nachrichten den wichtigen Regeln buchstäblich Anteil wegnehmen. Die Offline-Demo dazu findest du unter [demos/attention/index.html](demos/attention/index.html), zusammen mit echten Messwerten aus einem lokal berechneten GPT-2-Modell und einer 10-Zeilen-Vorlage für den sauberen Neustart eines Chats.
3. Weil lange Chats ungenau werden, ziehen Regeln, Fakten und offene Aufgaben aus dem Chat in Dateien um. In Block 3 vergleichen wir Projektfunktionen von ChatGPT, Claude, Gemini und Code-Agenten und zeigen am echten PROG1-Kurs-Repository, wie Einstieg (`AGENTS.md`), kurze Regeln, bedarfsgeladene Skills, Notizen, Statusdatei und automatische Prüfskripte zusammenspielen.
4. Gute Arbeitsabläufe musst du nicht bei null erfinden. In Block 4 sichten wir acht öffentliche GitHub-Repositories mit Agent-Regeln und Skills (mit geprüften Sternzahlen, Lizenzen und Abrufdatum in [quellen.md](quellen.md)) und schneiden einen 120-zeiligen öffentlichen Prüf-Skill schrittweise auf das knappe PROG1-Format in [vorlage/.claude/skills/frische-pruefung/SKILL.md](vorlage/.claude/skills/frische-pruefung/SKILL.md) zurück.
5. Bevor du einen Server aufsetzt, prüfst du deine Idee in einer Stunde mit fünf echten Leuten. Sobald diese Personen nach einer gemeinsamen Klassen-Rangliste fragen, stösst der lokale Browserspeicher an seine Grenze. In Block 5 füllen wir zuerst [demos/prototyp-schach/stufe2/ARCHITEKTUR.md](demos/prototyp-schach/stufe2/ARCHITEKTUR.md) aus, vergleichen Flask mit SQLite ehrlich gegen gehostete Dienste wie Supabase, bauen den getesteten Prototyp von Stufe 2 unter [demos/prototyp-schach/stufe2/](demos/prototyp-schach/stufe2/) und vergleichen zwei reale Projekte: Studdyco (eine Lernplattform mit Lernkarten, Kursen und Lernpartnern) und Rabbit Screening (eine Daten-Pipeline für Wohnbau-Machbarkeitsstudien, gebaut für den Kunden Rabbit im Rahmen eines Innosuisse-Forschungsprojekts).
6. Wer seinen eigenen Code im selben Chat prüft, übersieht dieselben Denkfehler noch einmal. In Block 6 erklären wir das Rollenmodell aus Boss, Produzent und frischem Prüfer ohne Chat-Verlauf sowie den Einsatz zweier Modellfamilien. Alle Modellstufen, drei reale Fehlerfunde aus Gleisli, Studdyco und dem xpeem viewer sowie eine Auswertung dazu, was in einer echten Arbeitswoche das Nutzungslimit aufgebraucht hat, stehen in [modelle.md](modelle.md).
7. Wenn eine KI einen Bug erst im dritten Anlauf behebt, bleiben oft Flickstellen liegen. In Block 7 vergleichen wir drei lauffähige Python-Paare aus PROG1 unter [demos/effizienter-code/](demos/effizienter-code/): Sonderfall-Listen, verschluckte Ausnahmen und blinde Wiederholungsschleifen.
8. Zum Schluss wenden wir den gesamten Ablauf live an, wahlweise als Hardware-Reaktionsspiel mit Arduino Uno und Wokwi-Simulator unter [demos/arduino-reaktionsspiel/](demos/arduino-reaktionsspiel/) oder als neue Funktion für die Stufe-2-Rangliste. Wenn du danach selbst loslegen willst, warten neun konkrete Projektideen in [ideen.md](ideen.md).

## Wegweiser durch die Ordner

| Ordner oder Datei | Inhalt |
|---|---|
| [lektion/folien.html](lektion/folien.html) | Offline-Folien für die 90-Minuten-Session (Pfeiltasten, Hell- und Dunkelmodus) |
| [lektion/ablauf_dozent.md](lektion/ablauf_dozent.md) | Vollständiger Dozenten-Leitfaden mit Minutenplan, Sprechtext, Demo-Prompts und Fallbacks |
| [vorlage/](vorlage/) | Kopierfertiges Starterpaket mit `AGENTS.md`, `CLAUDE.md`, Regeln, sechs Skills, `STATE.md`, `NOTES.md` und `ARCHITEKTUR.md` |
| [demos/attention/](demos/attention/) | Interaktive Attention-Demo (Spielzeugmodell, Ballast-Regler und echte GPT-2-Werte) |
| [demos/prototyp-schach/](demos/prototyp-schach/) | Stufe 1 (statische Seite plus Prompts) und Stufe 2 (Architektur, Flask, SQLite und Tests) |
| [demos/effizienter-code/](demos/effizienter-code/) | Drei Python-Paare auf PROG1-Niveau samt `pytest`-Nachweis |
| [demos/arduino-reaktionsspiel/](demos/arduino-reaktionsspiel/) | Arduino-Uno-Sketch, hardwarefreie Logik, PC-Tests und Wokwi-Schaltplan |
| [modelle.md](modelle.md) | Rollen, zwei Prüfstufen, Modellstufen (Claude, Gemini, OpenAI), drei Praxisbeispiele und eine Wochenauswertung zum Nutzungslimit |
| [ideen.md](ideen.md) | Neun Projektideen für Studierende mit kleinstem Test und Datenbank-Entscheid |
| [quellen.md](quellen.md) | Jede externe Quelle, URL, Lizenz, Sternzahl und jedes Lesedatum |

## Alles lokal prüfen

Alle Python-Demos und die Konsistenz des Repositories lassen sich mit einem einzigen Befehl aus dem Hauptordner testen:

```powershell
python -m pytest -q
```

Die HTML-Seiten unter `lektion/folien.html`, `demos/attention/index.html` und `demos/prototyp-schach/stufe1/index.html` öffnen direkt per Doppelklick ohne Internetverbindung.
