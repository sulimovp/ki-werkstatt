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

## Drei reale Fehlerfunde zwischen zwei Modellfamilien

Die folgenden drei Beispiele stammen aus echten Code- und Analyse-Prüfungen in Pavels Projekten. Die Fehlermuster lassen sich direkt mit Wissen aus dem ersten Semester PROG1 verstehen.

### 1. Gleisli: Slicing auf Zeitstempeln und umgedrehter Filter (Gemini prüft Claude-Code)

Gleisli ist ein Assistent, der Tagesausflüge in der Schweiz auf Basis offizieller ÖV-Fahrpläne plant. In einer Hilfsfunktion schnitt der Code die Uhrzeit mit `ankunft[-5:]` vom Ende eines Zeitstempels ab. Weil die vorhandenen Tests nur einfache Zeitstempel ohne Zeitzone verwendeten, blieben alle Tests grün; bei echten Fahrplandaten mit Zeitzonen-Anhang am Ende (`Z` oder `+01:00`) schnitt `[-5:]` jedoch die falschen Zeichen heraus. In derselben Prüfung fiel ein zweiter klassischer Vergleichsfehler auf: Der Schwierigkeitsfilter prüfte `gewuenscht <= eintrag + 1` statt der umgekehrten Richtung, sodass eine Suche nach leichten Routen auch schwere Routen durchliess. Beide Fehler lagen in wenigen Zeilen Code und wurden erst sichtbar, als ein frisches Modell der zweiten Familie den Code ohne Chat-Verlauf las.

### 2. Studdyco: stumme Ausfälle und ein Fehlalarm (Gemini prüft Claude-Code, Boss prüft nach)

Studdyco ist eine Lernplattform mit Lernkarten, Kursen und Lernpartnern (Buddies). Bei einer Prüfung fand ein frisches Gemini-Modell einen Fehler in Code, der zuvor über viele Runden entstanden war: Die Web-Route erwartete bei einer Server-Überlastung eine andere Fehlermeldung, als der Hintergrund-Dienst tatsächlich zurückgab. Dadurch wurden technische Ausfälle als falsche Prüfungsantwort mit null Punkten gespeichert, und ein Ausfall des Servers wurde für die Studierenden zur schlechten Note. Genauso lehrreich war ein dritter Punkt derselben Prüfung: Eine weitere gemeldete Sicherheitslücke stellte sich beim manuellen Gegenprüfen am echten Code als Fehlalarm heraus. Das zeigt die wichtigste Regel für die Rolle des Bosses: auch ein externer Prüfer kann irren, deshalb wird jeder Befund am Code nachgeprüft.

### 3. xpeem viewer: Tests grün, aber die Haupt-Pipeline ruft die Prüfung gar nicht auf (Claude Opus prüft Gemini-Code)

Der xpeem viewer ist ein Desktop-Betrachter für Röntgenmikroskopie-Bildstapel (XPEEM) vom Paul Scherrer Institut, entstanden aus einem Studierendenprojekt. In einer dazugehörigen Analyse-Pipeline hatte ein Gemini-Modell eine wichtige Kontrollfunktion sauber programmiert und mit eigenen Unit-Tests versehen, sodass die gesamte Testsuite grün meldete. Erst als Claude Opus den Code frisch und ohne Verlauf durchlas, fielen zwei strukturelle Fehler auf: Die Kontrollfunktion wurde zwar von den Tests aufgerufen, im eigentlichen Hauptprogramm aber vollständig übersprungen. Ausserdem lief eine Sperre, die unerlaubte Konfigurationsänderungen verhindern sollte, bereits vor dem Einlesen der Befehlszeilen-Optionen und liess sich damit unbemerkt aushebeln. Beide Probleme zeigen, warum grüne Tests allein nicht genügen, wenn niemand prüft, ob die wichtigen Prüfungen auch im echten Ablauf hängen.
