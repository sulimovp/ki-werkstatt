# KI-Werkstatt: Vom ersten Satz zur sauberen Architektur

Diese Sammlung gehört zur 90-minütigen Zusatzsession im Modul PROG1 an der ZHAW. Sie richtet sich an Erstsemester-Studierende, die Python bis zu Funktionen, Listen, Dictionaries, Dateien und eigenen Modulen kennen und ChatGPT bisher vor allem in einzelnen losen Chats verwendet haben. Du kannst das gesamte Repository selbst lesen oder es direkt deiner eigenen KI als Bauplan für dein nächstes Projekt übergeben.

## So gibst du dieses Repo deiner KI

Wenn du ein eigenes Projekt mit ChatGPT, Claude Code, Cursor oder Antigravity startest, kannst du dieses Repository lokal öffnen oder der KI zeigen und genau diesen Prompt verwenden:

```text
Lies AGENTS.md und den Ordner vorlage/ in diesem Repository.
Richte mein neues Projekt im Ordner [mein-projekt] genau nach dieser Struktur ein.
Projektname: [Dein Projektname]
Ziel in einem Satz: [Was es tut und für wen]
Ersetze alle Platzhalter, wähle die kleinste sinnvolle Stufe in ARCHITEKTUR.md und prüfe am Ende,
dass alle Dateien, Regeln und Skills vollständig angelegt sind.
```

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
| [vorlage/](vorlage/) | Kopierfertiges Starterpaket mit `AGENTS.md`, `CLAUDE.md`, Regeln, fünf Skills, `STATE.md`, `NOTES.md` und `ARCHITEKTUR.md` |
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
