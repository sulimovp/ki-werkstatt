# Quellenverzeichnis und geprüfte Fakten

Alle externen Angaben in diesem Repository (Produktfunktionen, Modellnamen, GitHub-Sternzahlen, Lizenzen, Schachdatenbank und Forschungsarbeiten) wurden am **2026-12-11** (sowie die CLI-Einträge für die zweite Modellfamilie am **2026-12-17**) direkt über offizielle Dokumentationen, die GitHub-API oder Verlagsseiten geprüft. Nicht verifizierbare Angaben wurden bewusst weggelassen.

## 1. Forschung zu Aufmerksamkeit und langem Kontext (Block 2)

| Kurzname | Vollständige Angabe | URL | Lesedatum |
|---|---|---|---|
| Lost in the Middle | Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni und Percy Liang: «Lost in the Middle: How Language Models Use Long Contexts», Transactions of the Association for Computational Linguistics (TACL), 2024 (U-förmige Leistungskurve: Mitte langer Kontexte wird deutlich schlechter genutzt als Anfang und Ende). | https://aclanthology.org/2024.tacl-1.9/ | 2026-12-11 |
| RULER | Cheng-Ping Hsieh, Simeng Sun, Samuel Kriman, Shantanu Acharya, Dima Rekesh, Fei Jia, Yang Zhang und Boris Ginsburg: «RULER: What's the Real Context Size of Your Long-Context Language Models?», COLM 2024 (effektive Kontextlänge sinkt bei mehrstufigen Aufgaben deutlich unter die beworbene Fenstergrösse). | https://arxiv.org/abs/2404.06654 | 2026-12-11 |
| NoLiMa | Ali Modarressi, Hanieh Deilamsalehy, Franck Dernoncourt, Trung Bui, Ryan A. Rossi, Seunghyun Yoon und Hinrich Schütze: «NoLiMa: Long-Context Evaluation Beyond Literal Matching», ICML 2025 (ohne wörtliche Stichwort-Treffer fällt die Genauigkeit bei langen Kontexten stark ab). | https://arxiv.org/abs/2502.05167 | 2026-12-11 |
| Context Rot | Kelly Hong, Anton Troynikov und Jeff Huber (Chroma Research): «Context Rot: How Increasing Input Tokens Impacts LLM Performance», Juli 2025 (steigende Token-Zahl verschlechtert die Zuverlässigkeit auch bei gleichbleibender Aufgabe). | https://www.trychroma.com/research/context-rot | 2026-12-11 |

## 2. Produktfunktionen für Projekte, Regeln, Skills und CLIs (Blöcke 3 und 6)

| Produkt und Funktion | Geprüfte Kerneigenschaft | Offizielle URL | Lesedatum |
|---|---|---|---|
| ChatGPT Projects | Bündelt zusammengehörige Chats, hochgeladene Dateien und feste Projekt-Anweisungen in einem gemeinsamen Arbeitsbereich. | https://help.openai.com/en/articles/10169521-projects-in-chatgpt | 2026-12-11 |
| Claude Projects | Eigener Projektbereich mit persistenter Wissensbasis aus Dateien und festen Projekt-Instruktionen für alle Chats darin. | https://support.claude.com/en/articles/9517075-what-are-projects | 2026-12-11 |
| Claude Code (`CLAUDE.md` und Skills) | Terminal-Agent mit `CLAUDE.md` als Einstieg und bedarfsgeladenen Skills (`SKILL.md`, Progressive Disclosure: zuerst nur Name und Beschreibung im Kontext). | https://code.claude.com/docs/en/overview und https://code.claude.com/docs/en/skills | 2026-12-11 |
| Gemini Gems (Übergang zu Gemini Skills) | Wiederverwendbare benutzerdefinierte Assistenten mit Anweisungen und Wissensdateien; Google führt Gemini Skills als Nachfolger ein: Seit dem 17.11.2026 liegen Gems in der App unter Einstellungen; für Workspace-Konten fallen Gems frühestens am 1.3.2027 (Business und Enterprise) beziehungsweise am 1.6.2027 (Education) weg. | https://support.google.com/gemini/answer/15235603 und https://www.androidauthority.com/gemini-gems-phase-out-timeline-3717503/ | 2026-12-11 |
| Google Antigravity | Agent-Entwicklungsumgebung mit Workspaces, Modellwahl (u. a. Gemini 4) sowie Regeln und Skills. | https://antigravity.google/docs/overview/ | 2026-12-11 |
| Google Antigravity CLI (Headless-Aufruf und Tarif) | Installation per PowerShell (`install.ps1`) oder Shell (`install.sh`), Prüfung mit `agy --version`, Anmeldung über `agy login` (Google-Konto), Einzelaufruf mit `agy -p "..."` (auch `--print`, `--prompt`); kostenloser Tarif mit wöchentlichem Kontingent und Gemini 4 Hydrogen; kein dokumentierter Nur-Lesen-Schalter. | https://antigravity.google/docs/getting-started , https://antigravity.google/docs/cli/headless und https://antigravity.google/docs/plans | 2026-12-17 |
| OpenAI Codex CLI (nicht-interaktiver Modus) | Installation über `npm install -g @openai/codex` (unter Windows auch per PowerShell-Skript), Anmeldung über `codex` mit kostenpflichtigem ChatGPT-Abo oder API-Schlüssel; Einzelaufruf über `codex exec` (Standard: schreibgeschützt; Prompt über Standardeingabe mit `-`, letzte Antwort in Datei mit `-o` / `--output-last-message`; ausserhalb eines Git-Repositories mit `--skip-git-repo-check`). | https://github.com/openai/codex und https://learn.chatgpt.com/docs/non-interactive-mode | 2026-12-17 |
| Google Gemini CLI (Wechsel des kostenlosen Zugangs) | Laut README wechselte der kostenlose Einzelzugang am 2026-06-18 zur Antigravity CLI; die Gemini CLI richtet sich seither an kostenpflichtige Code-Assist-Angebote und API-Schlüssel. | https://github.com/google-gemini/gemini-cli | 2026-12-17 |
| Claude Code (Headless-Aufruf als Prüfer) | Offizielle Claude-Code-Dokumentation für Einrichtung und nicht-interaktiven Einzelaufruf (`claude -p "..."`, mit Claude Pro/Max oder API-Schlüssel; Schreibrechte-Optionen laut `claude --help`). | https://docs.claude.com/en/docs/claude-code/overview | 2026-12-17 |
| Cursor / Grok Build (`.cursor/rules`, `.cursor/skills`, `AGENTS.md`) | IDE-Regeln als `.cursor/rules/*.mdc` (mit `alwaysApply` oder `globs`), bedarfsgeladene Skills unter `.cursor/skills/*/SKILL.md` und Unterstützung für `AGENTS.md`. Hinweis: `cursor.com/docs/context/rules` leitet am 2026-12-11 auf `docs.grok.com/build/agents-window/rules` weiter (Startseite weiterhin `https://cursor.com/`). | https://cursor.com/ , https://docs.grok.com/build/agents-window/rules und https://docs.grok.com/build/agents-window/skills | 2026-12-11 |
| `AGENTS.md` (offenes Format) | Werkzeugunabhängige Markdown-Einstiegsdatei für Coding-Agenten im Projekt-Hauptordner. | https://agents.md/ | 2026-12-11 |

## 3. Acht geprüfte GitHub-Repositories für Block 4

Alle Sternzahlen und Lizenzen wurden am **2026-12-11** direkt über die GitHub-API (`api.github.com/repos/...`) abgerufen. Geleakten System-Prompts wird aus Grundsatz nicht gefolgt und nichts davon wird kopiert.

| Repository | Sterne | Lizenz | Was es ist | Was du übernimmst / weglässt | URL | Lesedatum |
|---|---:|---|---|---|---|---|
| `obra/superpowers` | 336'119 | MIT | Vollständiges Skill-Framework für systematische Entwicklung und Prüfung; Vorlage für Block 4 ist `skills/verification-before-completion/SKILL.md` (120 Zeilen inkl. 11-zeiliger Ausreden-Tabelle) | Übernehmen: Prinzip «Beweis vor Behauptung» (gekürzt auf 37 Zeilen in `vorlage/`). Weglassen: komplexe Multi-Agent- und Worktree-Prozesse für Erstsemester. | https://github.com/obra/superpowers und https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md | 2026-12-11 |
| `anthropics/skills` | 206'891 | Mehrere (viele Skills Apache-2.0 laut README; keine einzelne Root-Lizenz) | Offizielle Sammlung von Agent-Skills nach dem `SKILL.md`-Format | Übernehmen: klaren Aufbau von Frontmatter (`name`, `description`) und kurzen Checklisten. Weglassen: riesige Büro-Dokument-Workflows. | https://github.com/anthropics/skills | 2026-12-11 |
| `github/spec-kit` | 155'022 | MIT | Toolkit für spezifikationsgetriebene Entwicklung (erst Plan/Spec, dann Code) | Übernehmen: Gedanke «erst schreiben, was gebaut wird, dann Code». Weglassen: volle Enterprise-Ordnerstruktur für kleine PROG1-Apps. | https://github.com/github/spec-kit | 2026-12-11 |
| `openai/codex` | 137'924 | Apache-2.0 | Offener Terminal-Coding-Agent von OpenAI mit Unterstützung für `AGENTS.md` | Übernehmen: saubere Trennung zwischen knapper `AGENTS.md` und konkreten Testbefehlen. Weglassen: interne CLI-Konfiguration. | https://github.com/openai/codex | 2026-12-11 |
| `google-gemini/gemini-cli` | 109'892 | Apache-2.0 | Offener Terminal-Agent für Gemini | Übernehmen: projektbezogene Kontextdateien und klare Shell-Prüfbefehle. Weglassen: projektspezifische Erweiterungen, die du nicht brauchst. | https://github.com/google-gemini/gemini-cli | 2026-12-11 |
| `hesreallyhim/awesome-claude-code` | 59'817 | CC-BY-NC-ND-4.0 (laut `LICENSE`) | Kuratiertes Link-Verzeichnis zu Skills, Hooks und Workflows | Übernehmen: gezielte Recherche nach Ideen. Weglassen: blindes Kopieren ganzer Listen (Achtung: Lizenz erlaubt keine abgeleiteten Kopien des Verzeichnisses). | https://github.com/hesreallyhim/awesome-claude-code | 2026-12-11 |
| `PatrickJS/awesome-cursorrules` | 41'227 | CC0-1.0 | Grosse Community-Sammlung von Cursor-Regeln nach Programmiersprache | Übernehmen: 3 bis 5 prägnante Python-Regeln als Inspiration. Weglassen: überlange Regeln für fremde Frameworks (fressen Kontext-Tokens). | https://github.com/PatrickJS/awesome-cursorrules | 2026-12-11 |
| `agentsmd/agents.md` | 25'956 | MIT | Offene Referenz für das `AGENTS.md`-Format | Übernehmen: kompaktes Layout unter 120 Zeilen, das mehrere Tools verstehen. Weglassen: Monorepo-Sonderregeln, solange du ein einzelnes Projekt hast. | https://github.com/agentsmd/agents.md | 2026-12-11 |

## 4. Modellnamen und Modellstufen (Block 6)

| Familie | Geprüfte Angaben | Offizielle URL | Lesedatum |
|---|---|---|---|
| Anthropic Claude | Modellstufen Haiku, Sonnet, Opus (und Pavels Praxis-Hinweis zu Fable für Vorab-Reviews von Fachartikeln). | https://platform.claude.com/docs/en/models/overview | 2026-12-11 |
| Google Antigravity / Gemini 4 | Modellwahl in Antigravity (u. a. Gemini 4 Hydrogen, Carbon, Neon im produktiven Einsatz). | https://antigravity.google/docs/models/ | 2026-12-11 |
| OpenAI API-Modelle | Aktuelle Stufen laut offizieller Modellseite: `gpt-6.2-astra` (schwerste Projekte), `gpt-6.2-sol` (Alltag, Code, Agenten), `gpt-6.1-terra` (schnell, visuell, Schreiben), `gpt-6-luna` (schnelle, günstige Massenaufgaben). | https://developers.openai.com/api/docs/models | 2026-12-11 |

## 5. Schachdatenbank und Werkzeuge (Blöcke 1, 5, 8)

| Thema | Geprüfte Angabe | Offizielle URL | Lesedatum |
|---|---|---|---|
| Lichess-Puzzle-Datenbank | Offene Datenbank (`lichess_db_puzzle.csv.zst`) unter **Creative Commons CC0 1.0** (gemeinfrei, ohne Registrierung nutzbar). Die acht Beispielaufgaben in `demos/prototyp-schach/stufe1/puzzles.json` nutzen dasselbe FEN-und-UCI-Schema. | https://database.lichess.org/ | 2026-12-11 |
| Arduino CLI | Offizielles Release `v1.6.0` (Windows 64-Bit) und Plattform `arduino:avr@1.8.8` für `arduino:avr:uno`. | https://github.com/arduino/arduino-cli/releases | 2026-12-11 |
| Wokwi Simulator | Kostenloser Browser-Simulator für Arduino Uno mit `diagram.json`. | https://wokwi.com/ | 2026-12-11 |
| GPT-2 (124M, 12 Schichten, 12 Köpfe) | Offenes Basismodell von Alec Radford et al. («Language Models are Unsupervised Multitask Learners», OpenAI, 2019), lokal offline genutzt in `demos/attention/compute_real_attention.py`. | https://huggingface.co/openai-community/gpt2 | 2026-12-11 |

## 6. Interne Projektzahlen (gezählt im Repository am 11.12.2026)

| Projekt | Geprüfte Struktur- und Verlaufszahlen | Quelle und Stand |
|---|---|---|
| PROG1-Kurs-Repository (`inf-prog-master`) | `AGENTS.md` (172 Zeilen), 10 Regeln unter `.cursor/rules/`, 9 Skills unter `.cursor/skills/` sowie Beispiel-Aufnahme von `check_week.py --all` über alle 14 Wochen. | Gezählt im Repository am 11.12.2026 |
| Studdyco | 486 Commits (2026-02-04 bis 2026-12-07), 70 Datenbank-Migrationsdateien, 23 Markdown-Dateien und 14 temporäre `tmp_*`-Dateien im Hauptordner. | Gezählt im Repository am 11.12.2026 |
| Rabbit Screening | 901 Commits (Start 2025-05-01), `AGENTS.md` (124 Zeilen), 10 Pfadregeln, 27 identische Skills, 10 Übergabedokumente, 376 Regressionstest-Dateien; Archivierung der Laborbücher reduzierte laut Übergabe-Dokumentation rund 530'000 auf 190'000 Tokens. | Gezählt im Repository am 11.12.2026 |
