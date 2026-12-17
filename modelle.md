# Rollen, zwei Modellfamilien und Modellstufen (Block 6)

Stand der verifizierten Modellnamen: 2026-12-11 (alle offiziellen Hersteller-URLs stehen in [quellen.md](quellen.md)).

## Warum ein Modell sich selbst im selben Chat schlecht prüft

Wenn du denselben Chat fragst, ob sein eigener Code stimmt, sieht das Modell noch seine gesamte vorherige Begründung im Kontext und wiederholt leicht dieselben blinden Flecken. In der Praxis hat sich deshalb eine klare Aufgabenteilung bewährt, die auch in grossen Forschungs- und Softwareprojekten genutzt wird.

| Rolle | Aufgabe | Wichtige Regel |
|---|---|---|
| Boss (Auftraggeber) | Formuliert klare Aufgaben, führt Tests selbst aus und entscheidet | Vertraut einem Erfolgsbericht nie blind, sondern liest Diff und Testausgabe selbst |
| Produzent | Schreibt Code, Entwürfe, Tests oder Analysen nach Vorgabe | Arbeitet in einer eigenen Sitzung mit klarem Ziel und prüfbarem Abschluss |
| Frischer Prüfer (Routine) | Prüft Code oder Texte in einem neuen Chat derselben Familie | Bekommt nur Aufgabe und Dateien, niemals die alte Diskussion oder Schlussfolgerungen |
| Prüfer der zweiten Familie (Schlüsselpunkte) | Prüft Architektur, Sicherheitsfragen, wichtige Ergebnisse oder Übergaben | Kommt aus einer anderen Modellfamilie, weil Fehler verschiedener Familien kaum zusammenfallen |

## Zwei Prüfstufen für den Alltag

Nicht jede kleine Änderung braucht das teuerste Modell einer zweiten Firma. Für Routinearbeit wie einzelne Funktionen, Aufräumarbeiten oder Textkorrekturen genügt ein frischer Chat ohne Vorgeschichte aus derselben Familie. An Schlüsselpunkten wie einer neuen `ARCHITEKTUR.md`, einer Datenbank-Migration, sicherheitsrelevantem Code oder vor einer Abgabe lohnt sich der Wechsel auf eine zweite Modellfamilie, weil zwei getrennt trainierte Systeme selten am selben Trugschluss hängen bleiben.

## Modellstufen im Überblick (Stand 2026-12-11)

Die Namen wechseln über die Monate, aber die Rollen dahinter bleiben stabil: ein kleines schnelles Modell für Zähl- und Fleissarbeit, ein ausgewogenes Arbeitsmodell für den Alltag und ein starkes Denkmodell für knifflige Architektur- und Prüfentscheide.

| Anbieter und Umgebung | Schnell und günstig (Zählen, einfache Checks) | Alltag und Umsetzung (Code, mechanische Prüfungen) | Tiefes Denken (Architektur, Boss, Schlüsselpunkte) | Höchste Spezialstufe |
|---|---|---|---|---|
| Anthropic (Claude) | Claude Haiku | Claude Sonnet | Claude Opus | Fable (grösstes Claude-Modell; in Pavels Praxis nur für letzte Vorab-Reviews von Fachartikeln genutzt) |
| Google DeepMind über Antigravity | Gemini 4 Hydrogen (günstige mechanische Checks) | Gemini 4 Neon (Standard-Produzent) | Gemini 4 Carbon (lange, komplexe Aufgaben) | Nach Bedarf höhere Denkstufe in Antigravity |
| OpenAI (API-Modellstufen, verifiziert am 2026-12-11) | GPT-6 Luna (`gpt-6-luna`, schnelle Massenaufgaben) | GPT-6.1 Terra (`gpt-6.1-terra`, schnell und visuell) und GPT-6.2 Sol (`gpt-6.2-sol`, Alltag, Code, Agenten) | GPT-6.2 Astra (`gpt-6.2-astra`, schwerste Denk- und Code-Aufgaben) | GPT-6.2 Astra mit hoher Denkstufe |

## Was dein Nutzungslimit wirklich verbraucht

Abos wie Claude Max oder ChatGPT Plus haben ein Kurzzeitlimit über einige Stunden und ein Wochenlimit, und viele Leute wundern sich, warum das Wochenlimit schon nach wenigen Tagen aufgebraucht ist. Lange Chats haben neben der Verdünnung der Aufmerksamkeit aus Block 2 nämlich noch eine zweite Folge: Ein Sprachmodell hat kein Gedächtnis zwischen zwei Anfragen. Bei jeder neuen Nachricht und bei jedem einzelnen Werkzeugschritt eines Code-Agenten (zum Beispiel eine Datei lesen oder einen Test starten) bekommt es den gesamten bisherigen Verlauf noch einmal vorgelegt. Bei Claude liegt dieser Verlauf für einige Minuten in einem Zwischenspeicher (Cache), sodass das erneute Lesen nur etwa ein Zehntel des normalen Eingabepreises kostet. Bei anderen Anbietern hängt der Rabatt vom Modell ab. Nach einer Pause von mehr als einigen Minuten muss der Verlauf zuerst wieder zum vollen oder sogar höheren Preis in den Zwischenspeicher geschrieben werden. Bei 200'000 Tokens Verlauf und hunderten Schritten pro Tag summiert sich auch dieses Zehntel zum grössten Posten.

Eine echte Arbeitswoche des Dozenten mit Claude Code im Dezember 2026 zeigt das deutlich. Das Wochenlimit war nach knapp sechs von sieben Tagen erschöpft, und die grössten Chats liefen jeweils über drei bis sechs Tage. Die Auswertung der Protokolle ist nach den öffentlichen API-Preisen pro Token gewichtet, weil das Abo-Limit ungefähr diesen Kosten folgt. Die drei Blöcke der Tabelle teilen denselben Gesamtverbrauch von 100 % jeweils nach einem anderen Merkmal auf, deshalb ergeben die Zeilen zusammen mehr als 100 %. Innerhalb eines Blocks sind die Werte auf ganze Prozent gerundet.

| Aufteilung nach | Befund | Anteil am Verbrauch |
|---|---|---|
| Art der Tokens | Erneutes Lesen des bisherigen Verlaufs aus dem Zwischenspeicher | 59 % |
| Art der Tokens | Erstmaliges Schreiben in den Zwischenspeicher und neue Eingaben | 28 % |
| Art der Tokens | Neu geschriebener Antworttext des Modells | 14 % |
| Wer arbeitet | Hilfsagenten (Subagenten) | 52 % |
| Wer arbeitet | Hauptchats | 48 % |
| Welches Modell | Denkmodell Opus | 91 % |
| Welches Modell | Alle übrigen Modelle | 9 % |

Zwei weitere Werte erklären diese Anteile. Ein Schritt in den Hauptchats trug typischerweise rund 227'000 Tokens Verlauf mit sich. Ein Hilfsagent ist ein zweiter Chat, den ein Code-Agent selbständig für eine Teilaufgabe startet; in diesem Setup brachte jeder schon vor seinem ersten eigenen Schritt rund 80'000 Tokens Grundkontext mit (Systemanweisungen, Beschreibungen aller Werkzeuge und Projektregeln). Einfachere Werkzeuge oder ein Projekt nach `vorlage/` tragen deutlich weniger mit.

Nur ein kleiner Teil des Kontingents floss also in neu geschriebene Antworten. Der grösste Teil ging in das wiederholte Lesen langer Verläufe und in Hilfsagenten, die fast durchwegs mit dem Denkmodell liefen. Daraus folgen vier Regeln, die auch für dein eigenes Projekt gelten, und eine fünfte als zusätzliche Vorsicht:

1. **Ein Chat pro Aufgabe.** Wenn ein Arbeitsschritt fertig ist oder der Chat lang wird, hältst du den Stand in `STATE.md` fest und startest mit der 10-Zeilen-Übergabe neu (Skill `neuer-chat-uebergabe`). Das hilft der Aufmerksamkeit des Modells und schont gleichzeitig dein Limit.
2. **Das Arbeitsmodell für Routineprüfungen.** Ob Code zur Aufgabe passt, ob Zahlen stimmen oder ob die Testausgabe wirklich zeigt, was behauptet wird, prüft Sonnet (oder Neon, Sol) für Routinefälle zuverlässig genug und bei deutlich geringerem Verbrauch. Das Denkmodell bleibt Architektur, Sicherheitsfragen und Entscheiden vorbehalten. Die Tests selbst führst du sowieso lokal mit `python -m pytest -q` aus.
3. **Hilfsagenten sparsam.** Jeder zusätzliche Agent trägt seinen Grundkontext bei jedem Schritt mit und liest danach noch eigene Dateien. Drei verwandte Fragen gehören in einen einzigen Auftrag statt in drei parallele Agenten.
4. **Enge Aufträge.** Ein Auftrag nennt die Dateien, die gelesen werden sollen, und verlangt einen kurzen Bericht. Ein Agent, der «schau dir mal das ganze Repository an» bekommt, liest alles und trägt es bei jedem weiteren Schritt mit.
5. **Die höchste Spezialstufe nur gezielt.** Die grössten Modelle wie Fable kosten pro Token ein Mehrfaches, und hohe Denkstufen erzeugen zusätzlich viele interne Denk-Tokens. Sie lohnen sich für eine letzte Prüfung vor einer Abgabe, nicht für Brainstorming oder Routinecode.

## Drei reale Fehlerfunde zwischen zwei Modellfamilien

Die folgenden drei Beispiele stammen aus echten Code- und Analyse-Prüfungen in Pavels Projekten. Die Fehlermuster lassen sich direkt mit Wissen aus dem ersten Semester PROG1 verstehen.

### 1. Gleisli: Slicing auf Zeitstempeln und umgedrehter Filter (Gemini prüft Claude-Code)

Gleisli ist ein Assistent, der Tagesausflüge in der Schweiz auf Basis offizieller ÖV-Fahrpläne plant. In einer Hilfsfunktion schnitt der Code die Uhrzeit mit `ankunft[-5:]` vom Ende eines Zeitstempels ab. Weil die vorhandenen Tests nur einfache Zeitstempel ohne Zeitzone verwendeten, blieben alle Tests grün; bei echten Fahrplandaten mit Zeitzonen-Anhang am Ende (`Z` oder `+01:00`) schnitt `[-5:]` jedoch die falschen Zeichen heraus. In derselben Prüfung fiel ein zweiter klassischer Vergleichsfehler auf: Der Schwierigkeitsfilter prüfte `gewuenscht <= eintrag + 1` statt der umgekehrten Richtung, sodass eine Suche nach leichten Routen auch schwere Routen durchliess. Beide Fehler lagen in wenigen Zeilen Code und wurden erst sichtbar, als ein frisches Modell der zweiten Familie den Code ohne Chat-Verlauf las.

### 2. Studdyco: stumme Ausfälle und ein Fehlalarm (Gemini prüft Claude-Code, Boss prüft nach)

Studdyco ist eine Lernplattform mit Lernkarten, Kursen und Lernpartnern (Buddies). Bei einer Prüfung fand ein frisches Gemini-Modell einen Fehler in Code, der zuvor über viele Runden entstanden war: Die Web-Route erwartete bei einer Server-Überlastung eine andere Fehlermeldung, als der Hintergrund-Dienst tatsächlich zurückgab. Dadurch wurden technische Ausfälle als falsche Prüfungsantwort mit null Punkten gespeichert, und ein Ausfall des Servers wurde für die Studierenden zur schlechten Note. Genauso lehrreich war ein dritter Punkt derselben Prüfung: Eine weitere gemeldete Sicherheitslücke stellte sich beim manuellen Gegenprüfen am echten Code als Fehlalarm heraus. Das zeigt die wichtigste Regel für die Rolle des Bosses: auch ein externer Prüfer kann irren, deshalb wird jeder Befund am Code nachgeprüft.

### 3. xpeem viewer: Tests grün, aber die Haupt-Pipeline ruft die Prüfung gar nicht auf (Claude Opus prüft Gemini-Code)

Der xpeem viewer ist ein Desktop-Betrachter für Röntgenmikroskopie-Bildstapel (XPEEM) vom Paul Scherrer Institut, entstanden aus einem Studierendenprojekt. In einer dazugehörigen Analyse-Pipeline hatte ein Gemini-Modell eine wichtige Kontrollfunktion sauber programmiert und mit eigenen Unit-Tests versehen, sodass die gesamte Testsuite grün meldete. Erst als Claude Opus den Code frisch und ohne Verlauf durchlas, fielen zwei strukturelle Fehler auf: Die Kontrollfunktion wurde zwar von den Tests aufgerufen, im eigentlichen Hauptprogramm aber vollständig übersprungen. Ausserdem lief eine Sperre, die unerlaubte Konfigurationsänderungen verhindern sollte, bereits vor dem Einlesen der Befehlszeilen-Optionen und liess sich damit unbemerkt aushebeln. Beide Probleme zeigen, warum grüne Tests allein nicht genügen, wenn niemand prüft, ob die wichtigen Prüfungen auch im echten Ablauf hängen.
