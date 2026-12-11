# Dozenten-Leitfaden: KI-Werkstatt (90 Minuten, PROG1)

Dieser Leitfaden ist so geschrieben, dass du die gesamte 90-Minuten-Session halten kannst, selbst wenn das Thema ein halbes Jahr zurückliegt. Er enthält zuerst den fachlichen Hintergrund in der Reihenfolge der Vorlesung, danach die Vorbereitung am Vortag, den Minutenplan, den genauen Durchgang für alle 30 Hauptfolien plus die Backup-Folie samt Live-Demos und Fallbacks sowie eine Fragenbank und ein vollständiges Glossar.

## 1. Fachlicher Hintergrund von Grund auf

Die Studierenden sitzen im ersten Semester PROG1 an der ZHAW und kennen Python bis zu Funktionen, Listen, Dictionaries, Dateien und eigenen Modulen. Sie haben ChatGPT für einzelne Fragen benutzt, aber noch kein Projekt mit Regeln, Skills oder einer Architektur eingerichtet. Das Ziel der Session ist ein praktischer Werkzeugkasten, den die Klasse sofort in einem eigenen Projekt anwenden kann.

Als roter Faden dient eine einzige Idee: «Schach-Puzzle-Duell für die Klasse». Zuerst sehen alle den fertigen Prototyp von Stufe 1 im Browser, eine statische Seite ohne Server und ohne Datenbank, die Taktik-Aufgaben im Format der gemeinfreien Lichess-Datenbank (CC0) aus einer JSON-Datei lädt. Sobald das Spiel Spass macht, stellt sich bei jeder Weiterentwicklung genau eine neue technische Frage, und jeder Block beantwortet sie.

In Block 2 geht es um Aufmerksamkeit (Attention). Ein Sprachmodell verarbeitet Text in kleinen Bausteinen (Tokens) und liest dabei immer von links nach rechts. Für jedes neue Token berechnet es eine Ähnlichkeit zu allen bisherigen Tokens und rechnet diese Werte über die Funktion Softmax in Gewichte um, die zusammen genau 100 Prozent ergeben. Weil das Gesamtbudget immer 100 Prozent bleibt, nimmt jedes zusätzliche unverwandte Wort im selben Chat den frühen Regeln Anteil weg. Das lässt sich an einem Spielzeugmodell mit drei Zahlen von Hand nachrechnen (`[2.0, 1.0, 0.0]` plus 20 Ballast-Wörter mit `exp(0.6) = 1.822`) und an einem lokal laufenden GPT-2-Modell direkt messen. Vier veröffentlichte Forschungsarbeiten (Liu et al., Hsieh et al., Modarressi et al. sowie Hong, Troynikov und Huber) bestätigen denselben Effekt auch für grosse Modelle. Die praktische Konsequenz heisst: ein Chat pro Aufgabe, und bei einem langen Thread folgt eine knappe 10-Zeilen-Übergabe in einen frischen Chat.

In Block 3 zieht das Projektwissen aus dem flüchtigen Chat-Verlauf in strukturierte Dateien um. Moderne Werkzeuge wie ChatGPT Projects, Claude Projects, Gemini Gems beziehungsweise Gemini Skills, Google Antigravity, Cursor (Grok Build) und Claude Code unterstützen alle dasselbe Prinzip in unterschiedlicher Tiefe. In einem Code-Repository trennen wir fünf Schichten klar voneinander. `AGENTS.md` bildet den kurzen Einstieg, und kurze Regeln unter `.cursor/rules/` legen dauerhafte Leitplanken fest (oft über ein Dateimuster, also einen Glob wie `**/*.py`, eingeschränkt). Skills (`SKILL.md`) beschreiben Abläufe, die erst bei Bedarf vollständig geladen werden (Progressive Disclosure), während `NOTES.md` entdeckte Fakten und `STATE.md` den aktuellen Stand festhalten. Das eigene PROG1-Kurs-Repository zeigt den Studierenden, dass ihre wöchentlichen Unterlagen genau so entstehen und automatisch über ein Python-Prüfskript kontrolliert werden.

In Block 4 sehen die Studierenden, dass man bewährte Regeln und Skills nicht von Grund auf neu schreiben muss. Öffentliche GitHub-Repositories mit sauberer Lizenz liefern erprobte Bausteine, allerdings sind Profi-Skills oft zu lang für Erstsemester-Projekte und verschwenden Kontext-Gewicht. An einem echten Beispiel aus `obra/superpowers` (MIT-Lizenz, 120 Zeilen) kürzen wir Schritt für Schritt auf 37 Zeilen in `vorlage/` und begründen jeden Schnitt. Geleakten System-Prompts wird nie gefolgt.

In Block 5 kehren wir zum Schach-Duell zurück. Eine gute Idee prüft man zuerst in einer Stunde mit fünf echten Leuten, bevor man einen Server baut. Sobald die Klasse eine gemeinsame Rangliste will, reicht der lokale Browserspeicher nicht mehr aus, weil mehrere Personen gemeinsame Daten schreiben und lesen. Jetzt schreibt man zuerst `ARCHITEKTUR.md` und wählt ehrlich zwischen einem einfachen Flask-Server mit SQLite (ideal zum Lernen und Offline-Testen) und einem gehosteten Dienst wie Supabase (schnell skalierbar für viele Nutzer, fertige Anmeldung). Bei Geld oder schützenswerten Personendaten gilt eine klare Grenze: solche Bausteine werden nie im Alleingang gebaut, sondern über geprüfte Anbieter eingebunden (zum Beispiel Stripe oder OAuth, also Login über bestehende Konten). Zwei reale Projekte aus Pavels Praxis zeigen den Kontrast deutlich. Studdyco ist eine Lernplattform mit Lernkarten, Kursen und Lernpartnern und brauchte deshalb Datenbank (über SQLAlchemy, ein Python-Werkzeug für Datenbanktabellen) und Migrationen ab Woche 1. Rabbit Screening hingegen ist eine Daten-Pipeline für Wohnbau-Machbarkeitsstudien für den Kunden Rabbit in einem Innosuisse-Forschungsprojekt und setzt auf reproduzierbare Rechenschritte, 376 Regressionstest-Dateien (Tests gegen das Zurückkehren alter Fehler), zehn Übergabedokumente und archivierte Laborbücher.

In Block 6 und Block 7 geht es um Verlässlichkeit. Wer seinen eigenen Code im selben Chat prüft, wiederholt seine eigenen blinden Flecken. Deshalb trennen wir die Rolle des Auftraggebers (Boss), des Produzenten und eines frischen Prüfers ohne Chat-Verlauf. An Schlüsselpunkten kommt der Prüfer aus einer zweiten Modellfamilie, weil Fehler getrennt trainierter Modelle kaum zusammenfallen. Drei echte Funde aus Gleisli, Studdyco und dem xpeem viewer zeigen Fehler, die jede Erstsemester-Klasse sofort versteht, darunter auch ein Fehlalarm, der erst beim Gegenprüfen am Code aufflog. Danach zeigt Block 7 an drei PROG1-Python-Paaren, wie nach mehreren Korrekturrunden Krücken entstehen (Sonderfall-Listen, stumme `try/except`-Blöcke und blinde Retry-Schleifen) und wie man sie anhand der Änderungsübersicht (Diff) sauber entfernt.

In Block 8 wendet die Klasse den Ablauf live auf eine neue Anforderung an. Du kannst je nach Stimmung und mitgebrachter Hardware zwischen dem Arduino-Reaktionsspiel (Option A auf Folie 28, physisches Starterkit oder Browser-Simulator Wokwi) und einer kleinen Erweiterung der Stufe-2-Rangliste (Option B auf Backup-Folie 31) wählen. Zum Schluss erhalten alle die Ideenliste und den kurzen Start-Prompt für ihr eigenes Projekt.

## 2. Vorbereitung am Vortag (15 Minuten)

Gehe am Tag vor der Session diese sechs Punkte der Reihe nach durch, damit im Hörsaal nichts stockt.

1. Öffne das Repository lokal und starte im Terminal `python -m pytest -q`. Alle Tests (einschliesslich beider Fallbacks für Block 8) müssen ohne Fehler durchlaufen.
2. Öffne die drei Offline-Seiten `lektion/folien.html`, `demos/attention/index.html` und `demos/prototyp-schach/stufe1/index.html` einmal im Browser und vergrössere die Ansicht mit `Strg + +` auf etwa 125 Prozent, damit auch die hinterste Reihe alle Zahlen lesen kann. Prüfe kurz den Wechsel zwischen Hell- und Dunkelmodus (Taste `D` auf den Folien).
3. Öffne ein zweites Terminal im lokalen PROG1-Kurs-Repository (`inf-prog-master`) und prüfe `python "Content Plan/tools/check_week.py" --all`. Da Woche 14 laufend weitergebaut wird, weichen die Live-Zahlen von der Beispiel-Aufnahme vom 11.12.2026 auf Folie 13 ab; genau das macht die Live-Demo glaubwürdig.
4. Lege für Block 2 die vorbereitete 10-Zeilen-Übergabe von Folie 9 (rein für Stufe 1) bereit und zeige kurz, dass die leere Vorlage in `vorlage/.claude/skills/neuer-chat-uebergabe/SKILL.md` liegt.
5. Entscheide dich für Option A oder Option B in Block 8. Für Option A (Arduino-Reaktionsspiel) prüfe am Vortag zwingend den Steckbrett-Aufbau am echten Arduino Uno (grüne LED plus 220-Ohm-Widerstand an Pin 8, Taster an Pin 2 gegen GND, passiver Summer an Pin 9, serieller Monitor auf 9600 Baud; für 2 Spieler zusätzlich Taster an Pin 3, gelbe LED an Pin 7 und rote LED an Pin 6) und lade zusätzlich `https://wokwi.com/projects/new/arduino-uno` mit `demos/arduino-reaktionsspiel/diagram.json` als Reserve im Browser vor. Für Option B starte einmal `python demos/prototyp-schach/stufe2/app.py` und prüfe `http://127.0.0.1:5000`.
6. Halte den Link zum fertigen Studierenden-Repository auf einer Tafel oder im Kurs-Chat bereit, damit die Klasse das Repo am Schluss sofort klonen oder herunterladen kann.

## 3. Minutenplan und Zeitpuffer (90 Minuten gesamt)

| Block | Folien | Minuten | Kernaktivität | Kürzung im Notfall |
|---|---|---:|---|---|
| 1. Einstieg | 1 bis 3 | 5 | Stufe 1 im Browser spielen, Fahrplan zeigen | Nicht kürzen, zieht die Klasse rein |
| 2. Sprachmodell liest | 4 bis 9 | 15 | Softmax von Hand, Attention-Demo, GPT-2-Werte, Live-Übergabe (Stufe 1) | Panel C kurz halten (1 Minute sparen) |
| 3. Projekte im Tool | 10 bis 13 | 15 | Werkzeugvergleich, 5 Schichten, Live-Lauf `check_week.py --all` | Nur `AGENTS.md` und `check_week.py` live zeigen |
| 4. Bestes von GitHub | 14 bis 15 | 10 | 4 Repos auf Folie, 120-auf-37-Zeilen-Kürzung am Auszug erklären | Folie 14 in 2 Minuten straffen |
| 5. Idee &amp; Architektur | 16 bis 20 | 15 | Entscheidungstabelle, Stufe 2 (`ARCHITEKTUR.md` + `pytest`), Studdyco und Rabbit Screening | Stufe-2-Code nicht zeilenweise öffnen |
| 6. Zwei Modellfamilien | 21 bis 23 | 10 | Rollenbild, Modellstufen, 3 reale Funde (Gleisli, Studdyco, xpeem viewer) | Nur Beispiel 1 und 3 erzählen (2 Minuten sparen) |
| 7. Code ohne Krücken | 24 bis 27 | 10 | Drei Python-Paare einzeln plus `pytest` und Selbstcheck-Prompt | Fall 1 und 3 vertiefen, Fall 2 kurz |
| 8. Live-Improvisation | 28 bis 30 (Backup 31) | 10 | Option A (Arduino 2-Spieler) oder Backup Option B (Stufe 2), Ideenliste, Abschluss | Fertigen Fallback (`fallback_2spieler/` oder `fallback_themenfilter/`) zeigen |

## 4. Durchgang Folie für Folie mit Live-Demos und Fallbacks

### Block 1: Einstieg (Folien 1 bis 3, 5 Minuten)

Auf Folie 1 und Folie 2 zeigst du das fertige Ergebnis vor jeder Erklärung. Öffne `demos/prototyp-schach/stufe1/index.html` direkt im Browser und bitte jemanden aus der ersten Reihe, den ersten Zug anzusagen (Turm von `d1` nach `d8`, Grundreihen-Matt). Klicke `d1`, dann `d8`, und löse optional noch Puzzle 2 (`g3` nach `g7`). Erwähne nebenbei in einem halben Satz, dass FEN das kurze Standard-Textformat ist, mit dem eine Schachstellung als eine Zeile gespeichert wird.

Sprechtext zu Folie 1 und 2: «Bevor wir heute ein einziges Wort über KI-Theorie verlieren, spielen wir dreissig Sekunden Schach. Wer sieht hier das Matt in einem Zug? Genau, Turm auf d8. Diese kleine Web-App läuft ohne Server, ohne Datenbank und ohne Internetverbindung, und sie entstand aus einem einzigen Satz in rund zehn Minuten. Heute schauen wir uns Schritt für Schritt an, wie man solche Ideen schnell baut, warum viele Projekte nach einer Stunde in einer Sackgasse landen und wie ihr aus dem schnellen Prototyp ein sauberes Projekt macht.»

Fallback für Demo 1: Falls der Browser auf dem Hörsaalrechner streikt, öffne das fest im Repository gespeicherte Bild `lektion/fallback/schach_stufe1_light.png` und erkläre den Zug daran.

Auf Folie 3 zeigst du den Fahrplan der acht Blöcke und sagst klar, dass alles Gezeigte in einem gemeinsamen Repository liegt, das die Studierenden am Schluss direkt ihrer eigenen KI übergeben können.

### Block 2: Wie ein Sprachmodell liest (Folien 4 bis 9, 15 Minuten)

Auf Folie 4 schilderst du das Alltagsproblem direkt an unserem Schach-Duell (Stufe 1): In Nachricht 1 hast du Offline-Betrieb und Schweizer Deutsch (`ss`) verlangt; nach 35 Nachrichten über Farben, Hinweise und kleine Korrekturen vergisst der Chat beide Vorgaben. Frage kurz in die Runde, wer das schon erlebt hat.

Auf Folie 5 erklärst du Aufmerksamkeit (Attention) an dem deutschen Schachsatz «Der Springer schlägt die Dame, weil sie ungedeckt steht.» Betone zwei Punkte: Erstens darf das Modell beim Lesen immer nur nach links schauen (spätere Wörter existieren noch nicht). Zweitens muss es beim Wort «sie» genau 100 Prozent Aufmerksamkeit auf die bisherigen sieben Wörter verteilen. Im Spielzeugmodell landen exakt 62.4 Prozent auf «Dame», und alle Balken sind direkt proportional zu diesen Zahlen.

Auf Folie 6 rechnest du Softmax kurz an der Tafel nach, damit die Zahl 100 Prozent kein Zaubertrick bleibt. Tafelbild: Schreibe drei Punkte `[2.0, 1.0, 0.0]` untereinander, daneben `exp(x)` als `[7.39, 2.72, 1.00]` und die Summe `11.11`. Teile `7.39 / 11.11 = 66.5 %`. Schreibe dann rechts daneben `+ 20 Ballast-Wörter mit je exp(0.6) = 1.822`, ergibt `20 * 1.822 = 36.44`, neue Summe `47.55`, und teile `7.39 / 47.55 = 15.5 %` (während `36.44 / 47.55 = 76.6 %` an den Ballast gehen). Sprechtext: «Das Modell vergisst eure Regel nicht aus Böswilligkeit. Weil alle Anteile zusammen eins bleiben müssen, drückt jedes zusätzliche unverwandte Wort den Nenner hoch und die wichtige Regel nach unten.»

Auf Folie 7 wechselst du zur Live-Demo `demos/attention/index.html`. Klicke in Panel A zuerst auf «sie» und dann auf «schlägt» (zeigt den starken Bezug zu «Springer»). Ziehe danach in Panel B den Schieberegler von 0 auf 20 Ballast-Wörter: Die Anzeige springt exakt von 66.5 Prozent auf 15.5 Prozent (und 76.6 Prozent Ballast), genau wie soeben an der Tafel gerechnet. Scrolle schliesslich zu Panel C und klicke die Tabs «0 Nachrichten» bis «5 Nachrichten» durch. Selbst in einem echten lokal berechneten GPT-2-Modell (124M Parameter) fällt das Gewicht auf der Regel von 71.0 Prozent auf 48.0 Prozent, während fünf kurze Alltagsnotizen bereits 26.8 Prozent des Budgets schlucken. Erwähne ehrlich, dass Panel A und B ein Spielzeugmodell sind und Panel C echte Messwerte aus GPT-2 zeigt. Fallback für Demo 2: `lektion/fallback/attention_light.png` und `lektion/fallback/attention_dark.png` liegen fest im Repository, und alle Zahlen stehen zusätzlich auf Folie 5 bis 7.

Auf Folie 8 ordnest du die vier Forschungsstudien kurz ein: Auch Modelle mit riesigen Kontextfenstern verlieren in der Mitte (Liu et al., 2024) und bei mehrstufigen oder nicht wörtlichen Aufgaben (RULER 2024, NoLiMa 2025, Context Rot 2025).

Auf Folie 9 folgt der konkrete Live-Schritt zur Übergabe, bewusst noch ganz innerhalb von Stufe 1 (ohne Begriffe aus späteren Blöcken). Zeige den Ablauf an einem langen Chat zum Schach-Duell. Statt eine einundvierzigste Nachricht unten anzuhängen, beendest du den langen Chat und kopierst die zehn Zeilen von Folie 9 als allererste Nachricht in einen frischen Chat. Darin stehen das heutige Ziel (Dunkelmodus und FEN-Prüfung), der Stand, zwei Entscheidungen, die zwei Dateien `stufe1/index.html` und `stufe1/puzzles.json`, zwei offene Punkte, die Grenze und die Browser-Prüfung. Erwartetes Ergebnis: Die neue Sitzung kennt alle Absprachen und hat null alten Ballast im Kontext. Fallback: Lies die zehn Zeilen direkt auf Folie 9 vor und hebe Zeile 9 (Grenze) und Zeile 10 (Prüfung) besonders hervor.

Typische Frage aus Block 2: «Reicht es nicht, wenn ich einfach ein Modell mit einer Million Tokens nutze?» Antwort: «Das grössere Fenster verhindert den Abbruch, aber es verhindert nicht die Verdünnung. Die vier Studien auf Folie 8 zeigen genau das: je mehr irrelevanter Verlauf im Chat liegt, desto schlechter befolgt auch ein grosses Modell feine Regeln.»

### Block 3: Projekte im KI-Werkzeug (Folien 10 bis 13, 15 Minuten)

Auf Folie 10 schlägst du die Brücke von Block 2: Wenn wir öfter frische Chats öffnen, darf das Projektwissen nicht im Chat liegen, sondern in Dateien. Gehe die vier Werkzeug-Zeilen kurz durch (ChatGPT Projects, Claude Projects, Gemini Gems beziehungsweise Skills und Antigravity, Cursor / Grok Build und Claude Code) und weise darauf hin, dass alle Funktionen am 11.12.2026 an offiziellen Dokumentationen geprüft wurden.

Auf Folie 11 zeichnest du die fünf Schichten kurz an die Tafel oder zeigst das SVG-Diagramm: `AGENTS.md` als Einstiegskarte, Regeln (`.cursor/rules/`) als kurze Leitplanken, Skills (`SKILL.md`) als bedarfsgeladene Anleitungen, `NOTES.md` für Fakten und `STATE.md` für den Stand. Erkläre zwei neue Wörter direkt in je einem kurzen Satz. Ein Glob ist ein Dateimuster wie `**/*.py`, sodass eine Regel nur bei Python-Dateien aktiv wird. Progressive Disclosure (schrittweises Laden) heisst, dass die KI beim Start nur Name und Ein-Satz-Beschreibung jedes Skills sieht und den restlichen Text erst bei passender Aufgabe lädt. Folie 12 zeigt dazu eine echte Python-Regel und einen Skill aus `vorlage/`.

Auf Folie 13 folgt die Live-Demo am echten PROG1-Kurs-Repository `inf-prog-master`. Öffne kurz `AGENTS.md` (und erkläre ehrlich, warum ein 14-Wochen-Kurs mit 172 Zeilen etwas länger ist als die 120-Zeilen-Richtlinie für ein Einsteigerprojekt), eine kurze Regel (z. B. `student-materials-german.mdc`) und einen Skill (`verify-python/SKILL.md`), und führe dann im Terminal folgenden Befehl live aus:

```powershell
python "Content Plan/tools/check_week.py" --all
```

Hinweis für dich als Dozent: Der Ausschnitt auf Folie 13 (Wochen 10 bis 14) ist eine datierte Beispiel-Aufnahme vom 11.12.2026. Weil Woche 14 in dieser Woche weiter vervollständigt wird, unterscheiden sich deine Live-Zahlen im Hörsaal sehr wahrscheinlich von der Folie. Erwähne das aktiv («Auf der Folie seht ihr den Stand vom 11. Dezember, jetzt schauen wir den echten Stand von heute an») und zeige bei Bedarf noch `python "Content Plan/tools/check_week.py" 14`, damit die Klasse sieht, wie das Skript zu jedem fehlenden Punkt gleich die Bauanleitung ausgibt und sogar prüft, ob veraltete Filmbeispiele verschwunden sind (`alte_filme`).

Fallback für Demo 3: Falls das Kurs-Repository auf dem Präsentationsrechner nicht lokal liegt, besprich den datierten Ausschnitt direkt auf Folie 13 und öffne alternativ `vorlage/` aus diesem Repo.

### Block 4: Das Beste von GitHub übernehmen (Folien 14 bis 15, 10 Minuten)

Auf Folie 14 zeigst du vier starke öffentliche Repositories (alle acht geprüften Repos mit Sternzahlen und Lizenzen vom 11.12.2026 stehen in `quellen.md`). Betone zwei Grundregeln: Erstens achtet man immer auf die Lizenz (z. B. MIT, Apache-2.0 oder CC0 gegenüber CC-BY-NC-ND bei Linksammlungen) und kopiert niemals geleakte System-Prompts. Zweitens übernimmt man nie blind ein 500-Zeilen-Regelpaket, weil jede überflüssige Zeile die Aufmerksamkeit aus Block 2 verwässert.

Auf Folie 15 zeigst du die konkrete Kürzung anhand des direkten Auszugs auf der Folie und öffnest kurz `vorlage/.claude/skills/frische-pruefung/SKILL.md` (37 Zeilen). Im 120-zeiligen MIT-Original `verification-before-completion` von `obra/superpowers` blieb das Kernprinzip «erst Befehl ausführen, Ausgabe lesen, dann berichten» komplett erhalten; Pull-Request-Tabellen, CI-Server-Regeln und die 11-zeilige Ausreden-Tabelle flogen heraus, weil Erstsemester sie noch nicht brauchen, und dafür kam die frische Gegenprüfung ohne Chat-Verlauf hinzu. Fallback: Der direkte Vorher/Nachher-Auszug steht bereits auf Folie 15.

### Block 5: Eine Idee in einer Stunde testen und Architektur wählen (Folien 16 bis 20, 15 Minuten)

Auf Folie 16 erzählst du den Validierungs-Kreislauf am Schach-Beispiel: Ein Satz Idee, fünf konkrete Leute aus der Klasse benennen, in einem fokussierten Chat Stufe 1 bauen, über GitHub Pages teilen (nur als Weg erklären, nicht live deployen) und fünf Leute spielen lassen.

Auf Folie 17 kommt der Wendepunkt: Die fünf Testpersonen finden das Spiel gut und verlangen eine gemeinsame Rangliste für die Klasse. Gehe die dreizeilige Entscheidungstabelle ruhig durch. Wenn nur du allein oder mehrere Personen ausschliesslich feste Daten lesen, reichen eine JSON-Datei oder `localStorage`. Sobald viele Nutzer gemeinsame Daten speichern und sehen, braucht es eine Datenbank. Bei Geld oder sensiblen Personendaten baut man nie im Alleingang, sondern bindet geprüfte Anbieter wie Stripe oder OAuth (Login über bestehende Konten statt eigener Passwort-Datenbank) ein.

Auf Folie 18 öffnest du `demos/prototyp-schach/stufe2/ARCHITEKTUR.md` und erklärst, dass diese Datei **vor** der ersten Zeile Backend-Code entsteht. Vergleiche Flask + SQLite ehrlich gegen Supabase (Lernbarkeit und Offline-Tests gegen schnelles Wachstum und fertige Anmeldung). Erkläre die beiden Fachwörter bei den vier Invarianten in einem halben Satz: HTTP 400 ist die Standard-Antwort eines Webservers für ungültige Eingaben, und eine SQL-Injektion ist der Versuch, über ein Textfeld eigene Datenbankbefehle einzuschleusen. Führe danach im Terminal live aus:

```powershell
python -m pytest -q demos/prototyp-schach/stufe2
```

Erwartete Ausgabe: `8 passed` (6 Kerntests plus 2 Fallback-Tests) in unter einer Sekunde. Weise unten auf der Folie auf die drei Sicherheitsnetze hin: Entscheidungen und verworfene Alternativen aufschreiben, Invarianten als Tests verankern und `ARCHITEKTUR.md` von einer zweiten Modellfamilie ohne Vorgeschichte prüfen lassen. Fallback: Alle vier Invarianten und die drei Sicherheitsnetze stehen bereits auf Folie 18.

Auf Folie 19 zeigst du Praxisbeispiel 1, **Studdyco** (eine Lernplattform mit Lernkarten, Kursen und Lernpartnern, Start im Februar 2026 und 486 Commits bis Dezember 2026). Hier waren viele Nutzer von Tag eins an der Kern, weshalb Flask mit SQLAlchemy (einem Python-Werkzeug, das Datenbanktabellen sauber in Python abbildet) und 70 Migrationsdateien ab Woche 1 eingesetzt wurden. Gleichzeitig darfst du den Hauptordner von Studdyco sachlich und wohlwollend als ehrliche Lehre nennen: 23 Markdown-Pläne und 14 temporäre `tmp_*`-Dateien direkt oben im Verzeichnis zeigen, warum Pläne und Logs eigene Unterordner brauchen.

Auf Folie 20 folgt als Kontrast Praxisbeispiel 2, **Rabbit Screening** (eine Daten-Pipeline für Wohnbau-Machbarkeitsstudien, gebaut für den Kunden Rabbit im Rahmen eines Innosuisse-Forschungsprojekts, Start im Mai 2025 mit 901 Commits). Dort müssen berechnete Zahlen zuverlässig stimmen, weshalb das Repository eine feste sechs-schichtige Struktur trägt. Dazu gehören `AGENTS.md` (124 Zeilen), zehn Pfadregeln, 27 identische Skills für Cursor und Claude sowie zehn Übergabedokumente. Ergänzt wird diese Struktur durch 376 Regressionstest-Dateien (Regressionstests prüfen automatisch, dass einmal behobene Fehler nicht zurückkehren; ein Test prüft sogar die eigene Agenten-Konfiguration) und kompakte Laborbücher pro Arbeitsstrang unter 300 Zeilen. Ein direkter Rückbezug zu Block 2 betrifft genau diese Laborbücher: Ein einzelnes wuchs zeitweise auf rund 75'000 Tokens an (über 70 Prozent davon alte Sitzungsprotokolle). Durch gezieltes Archivieren schrumpfte der gesamte Laborbuch-Kontext von rund 530'000 auf 190'000 Tokens, während dauerhafte Regeln in Skills, Pfadregeln und Tests umzogen. Wichtig im Hörsaal: Zeige nur Struktur und Arbeitsweise, niemals Kundendaten, Adressen, Preise oder Zugangsdaten.

### Block 6: Zwei Modellfamilien und Rollen (Folien 21 bis 23, 10 Minuten)

Auf Folie 21 erklärst du das Rollenmodell aus Auftraggeber (Boss), Produzent und frischem Prüfer. Der Boss formuliert den Auftrag, lässt Tests selbst laufen und entscheidet; er glaubt einem Erfolgsbericht nie unbesehen. Für Routine reicht ein frischer Chat derselben Familie, für Schlüsselpunkte (Architektur, Sicherheit, Abgabe) wechselt man auf eine zweite Familie, weil zwei getrennt trainierte Familien selten genau denselben Fehler übersehen.

Auf Folie 22 zeigst du die Modellstufen (Stand 11.12.2026) für Claude, Gemini über Antigravity und OpenAI. Betone, dass Modellnamen sich jedes Semester ändern, die drei Rollen (schneller Helfer, Arbeitsmodell, tiefes Denkmodell) aber gleich bleiben. Erwähne bei Claude auch Fable kurz als das grösste Modell, das du nur für letzte Vorab-Reviews von Fachartikeln einsetzt.

Auf Folie 23 erzählst du die drei echten Cross-Family-Funde in Alltagssprache und stellst jedes Projekt mit einem kurzen Satz vor (weiterhin ohne unveröffentlichte Forschungszahlen, Mitautoren oder Paper-Titel):
1. Gleisli, ein Assistent, der Tagesausflüge in der Schweiz auf Basis offizieller ÖV-Fahrpläne plant: Ein frisches Gemini-Modell fand im Claude-Code das Slicing `[-5:]` auf Zeitstempeln mit Zeitzonen-Anhang sowie einen umgedrehten Vergleich `<=` im Schwierigkeitsfilter.
2. Studdyco, eine Lernplattform mit Lernkarten, Kursen und Lernpartnern (Buddies): Ein frisches Gemini-Modell fand eine Server-Überlastung, die als falsche Antwort mit 0 Prozent gespeichert wurde: Ein technischer Ausfall wurde so zur schlechten Note. Zugleich entpuppte sich ein weiterer Punkt beim Nachprüfen als Fehlalarm, was beweist, dass auch der Boss den Prüfer kontrolliert.
3. Der xpeem viewer, ein Desktop-Betrachter für Röntgenmikroskopie-Bildstapel (XPEEM) vom Paul Scherrer Institut, entstanden aus einem Studierendenprojekt: Umgekehrt fand Claude Opus in von Gemini geschriebenem Pipeline-Code eine Prüffunktion, die zwar im Unit-Test grün lief, im Hauptprogramm aber nie aufgerufen wurde, sowie eine Sperre, die vor den Startoptionen im Terminal lief.

### Block 7: Effizienter Code ohne Krücken (Folien 24 bis 27, 10 Minuten)

Auf Folie 24 erklärst du, wie nach drei Debugging-Versuchen Flickwerk entsteht, und führst das Wort Diff kurz ein (die Zeilen-Übersicht aller Änderungen seit Beginn der Aufgabe). Auf den Folien 25 bis 27 besprichst du die drei PROG1-Paare einzeln und führst im Terminal live die Tests aus:

```powershell
python -m pytest -q demos/effizienter-code
```

Erwartete Ausgabe: `6 passed`. Zeige bei Folie 27 ausdrücklich die kleine Wahrscheinlichkeitsrechnung `(19/20)^10 = 59.9 %`: Wenn 19 von 20 Puzzles gelöst sind, verfehlt eine 10-Versuche-Schleife das letzte offene Puzzle in fast 60 Prozent der Fälle und fällt still auf Puzzle 0 zurück. Zeige danach den Selbstcheck-Prompt auf Folie 27: neuer Chat, nur Aufgabe und fertiger Code, Frage nach Datei und Zeilennummer. Fallback: Alle drei Vorher/Nachher-Beispiele stehen vollständig lesbar auf den Folien 25 bis 27.

### Block 8: Live-Improvisation und Mitnahme (Folien 28 bis 30, Backup-Folie 31, 10 Minuten)

Wähle eine der beiden vorbereiteten Optionen und halte dir die letzten zwei Minuten für Folie 29 und Folie 30 frei.

Option A (Arduino-Reaktionsspiel, Folie 28): Starte zuerst die PC-Logiktests `python -m pytest -q demos/arduino-reaktionsspiel` (`9 passed`). Zeige kurz am echten Uno oder im vorbereiteten Wokwi-Tab (`demos/arduino-reaktionsspiel/diagram.json`), wie eine 1-Spieler-Runde funktioniert. Danach kopierst du den exakten Live-Prompt aus `demos/arduino-reaktionsspiel/README.md` in deine KI, um die echte 2-Spieler-Version zu bauen. Die Erweiterung nutzt zwei Taster an Pin 2 und Pin 3, eine gelbe Sieger-LED an Pin 7 sowie eine rote Sieger-LED an Pin 6. Bei einem Gleichstand innerhalb von 15 ms leuchten beide Sieger-LEDs gleichzeitig, und auch Wokwi `diagram.json` sowie die Kompilation für `arduino:avr:uno` werden direkt aktualisiert. Fallback für Option A: Öffne den fertigen, bereits kompilierten und getesteten Ordner `demos/arduino-reaktionsspiel/fallback_2spieler/` (`fallback_2spieler.ino`, `two_player_logic.h`, `diagram.json`, `compile.log` mit 6'404 Bytes Flash) samt Wokwi-Import.

Option B (Stufe-2-Rangliste erweitern, Backup-Folie 31): Kopiere folgenden Prompt wörtlich in deine KI:

```text
Lies demos/prototyp-schach/stufe2/ARCHITEKTUR.md, app.py und test_app.py.
Ergänze zuerst zwei Zeilen in ARCHITEKTUR.md und schreibe dann zwei neue Endpunkte:
1. GET /api/puzzles/filter?theme=<text> filtert die Aufgaben ohne Gross/Kleinschreibung nach dem Thema.
2. GET /api/stats liefert total_submissions, unique_players und fastest_ms aus der SQLite-Tabelle scores.
Schreibe zuerst Tests für beide Endpunkte, setze sie dann in Python um und prüfe alles mit pytest.
```

Erwartetes Ergebnis: Erst laufen die neuen Tests rot, nach dem Umbau grün, und alle bestehenden Invarianten bleiben intakt. Fallback für Option B: Öffne den fertigen, bereits getesteten Ordner `demos/prototyp-schach/stufe2/fallback_themenfilter/` (`app_mit_filter.py` und `test_fallback_filter.py`) und starte `python -m pytest -q demos/prototyp-schach/stufe2`.

Abschluss auf Folie 29 und 30 (letzte 2 Minuten): Zeige die neun Projektideen aus `ideen.md`, lies die acht Bausteine auf Folie 30 kurz vor und verweise auf den kopierfertigen Start-Prompt in `README.md`.

## 5. Notfallplan bei Technik- oder Zeitproblemen

| Störung | Sofortmassnahme |
|---|---|
| Kein WLAN oder langsamer Hörsaal-Zugang | Alle Folien, Attention-Demo, Schach Stufe 1 und alle `pytest`-Demos laufen 100 Prozent offline. Nur die Live-KI-Abfrage in Block 8 entfällt und wird durch den fertigen Fallback ersetzt. |
| Browser öffnet Demos nicht sauber | Nutze die fest im Repo abgelegten Bilder unter `lektion/fallback/` (`schach_stufe1_light.png`, `attention_light.png`, `attention_dark.png`). |
| Beamer hat schlechten Kontrast | Drücke `D` in `lektion/folien.html` oder klicke «Hellmodus» beziehungsweise «Dunkelmodus» in den Demo-Seiten. |
| Zeit läuft nach Block 5 davon | Kürze Block 6 auf zwei Beispiele (spart 2 Minuten) und Block 7 auf Fall 1 und Fall 3 (spart 2 Minuten), damit Block 8 und Folie 30 nie abgeschnitten werden. |
| Arduino-Steckbrett hat Wackelkontakt | Sofort auf das vorbereitete Wokwi-Browser-Tab mit `fallback_2spieler/diagram.json` oder auf Backup-Folie 31 (Option B) umschalten. |

## 6. Fragenbank für die Klasse

1. «Ist es im Studium überhaupt erlaubt, KI so einzusetzen?» Antwort: «Für eigene Nebenprojekte, Prototypen und später im Beruf ist genau dieses strukturierte Arbeiten Standard. In benoteten Modulen und Prüfungen gelten selbstverständlich immer die jeweiligen Modulregeln, in PROG1 zum Beispiel keine Chat-Agents in den regulären Wochenaufgaben und eine Papierprüfung.»
2. «Warum muss ich noch Python lernen, wenn die KI den Code schreibt?» Antwort: «Weil du in der Rolle des Bosses entscheidest, ob die Architektur stimmt, ob Tests die echten Randfälle prüfen und ob ein Fehlerbericht der KI ein echter Bug oder ein Fehlalarm ist. Die drei Cross-Family-Beispiele aus Block 6 zeigen, dass man ohne eigene Programmierkenntnisse stille Fehler wie falsches Slicing oder verschluckte Ausnahmen gar nicht bemerkt.»
3. «Brauche ich kostenpflichtige Abos für alles?» Antwort: «Nein. Für den Start reichen die kostenlosen Stufen von ChatGPT, Claude oder Gemini im Browser, GitHub Pages für statische Prototypen, Python mit SQLite auf dem eigenen Laptop und Wokwi für Arduino. Sobald du zwei verschiedene kostenlose Web-Chats nutzt, hast du sogar schon zwei Modellfamilien für Architektur-Checks.»
4. «Wie lang darf `AGENTS.md` höchstens sein?» Antwort: «Als Faustregel für ein eigenes Projekt unter 120 Zeilen. Ein grosses Semester-Repository wie `inf-prog-master` kann etwas länger sein (172 Zeilen), aber sobald eine Datei wie ein Handbuch wächst, schiebst du lange Abläufe in eigene Skills.»
5. «Warum SQLite statt direkt PostgreSQL oder Firebase?» Antwort: «SQLite ist eine einzige Datei direkt in Python ohne zusätzlichen Server und lässt sich in einer Sekunde mit `pytest` prüfen. Wenn dein Projekt später echte Konten und hunderte gleichzeitige Nutzer bekommt, steigst du auf PostgreSQL oder einen verwalteten Dienst wie Supabase um.»
6. «Woran merke ich, dass ein Chat zu lang geworden ist?» Antwort: «Sobald du eine neue Teilaufgabe beginnst, mehr als etwa 15 bis 20 Nachrichten hin und her gingen oder die KI zum ersten Mal eine Regel aus dem Anfang vergisst. Dann lohnt sich die 10-Zeilen-Übergabe sofort.»
7. «Was mache ich, wenn zwei Modelle sich beim Review widersprechen?» Antwort: «Du verlässt dich auf keines von beiden blind, sondern prüfst den Widerspruch mit einem kleinen Testfall am echten Code. Ein reproduzierbarer Test schlägt jede Meinung.»
8. «Kann ich die Vorlage aus `vorlage/` auch in Java, TypeScript oder C++ verwenden?» Antwort: «Ja. `AGENTS.md`, `STATE.md`, `NOTES.md`, `ARCHITEKTUR.md` und die fünf Skills sind sprachunabhängig; du passt lediglich die eine Python-Regel in `.cursor/rules/code-qualitaet.mdc` und den Testbefehl an.»

## 7. Glossar

| Begriff | Erklärung in Alltagssprache |
|---|---|
| Aufmerksamkeit (Attention) | Mechanismus, mit dem ein Sprachmodell bei jedem neuen Token entscheidet, wie stark es auf frühere Stellen im Text zurückschaut. |
| Token | Kleines Textstück (oft ein Wort oder ein Wortteil), in das ein Sprachmodell Eingaben zerlegt. |
| Softmax | Rechenschritt, der beliebige Ähnlichkeitswerte in positive Gewichte umwandelt, die zusammen genau 100 Prozent ergeben. |
| Kontext-Verdünnung (Context Rot) | Qualitätsverlust in langen Chats, weil viele alte oder unverwandte Tokens den wichtigen Regeln Aufmerksamkeit wegnehmen. |
| FEN (Forsyth-Edwards-Notation) | Kurzes Standard-Textformat, das eine komplette Schachstellung samt Seite am Zug in einer einzigen Zeile beschreibt. |
| Einstiegsdatei (`AGENTS.md`) | Kurze Markdown-Karte im Hauptordner eines Projekts, die jede KI beim Start liest. |
| Regel (Rule) und Glob | Kurze dauerhafte Leitplanke; ein Glob ist ein Dateimuster wie `**/*.py`, mit dem die Regel nur für passende Dateitypen geladen wird. |
| Skill (`SKILL.md`) | Wiederverwendbare Schritt-für-Schritt-Anleitung mit «Fertig, wenn»-Liste, die erst bei passender Aufgabe vollständig geladen wird. |
| Schrittweises Laden (Progressive Disclosure) | Prinzip, zuerst nur Name und Kurzbeschreibung eines Skills im Kontext zu halten und den Rest erst bei Bedarf zu laden. |
| Invariante | Eigenschaft eines Programms, die immer wahr bleiben muss und deshalb als automatischer Test im Code verankert wird. |
| HTTP 400 | Standard-Antwortcode eines Webservers, der meldet, dass eine Anfrage ungültige Eingabedaten enthielt und abgewiesen wurde. |
| SQL-Injektion | Angriff, bei dem jemand über ein Eingabefeld Datenbankbefehle einschleust; parametrisierte Abfragen verhindern ihn sicher. |
| OAuth | Standardverfahren für Anmeldungen über bestehende vertrauenswürdige Konten, damit man keine eigene Passwort-Datenbank betreiben muss. |
| SQLAlchemy | Verbreitetes Python-Werkzeug, mit dem Datenbanktabellen und Abfragen strukturiert in Python verwaltet werden. |
| Migration | Nummerierte Änderungsdatei für das Datenbankschema, damit bestehende Tabellen geordnet erweitert werden können, ohne Nutzerdaten zu verlieren. |
| Regressionstest | Automatisierter Test, der gezielt prüft, dass einmal behobene Fehler nach späteren Änderungen nicht wieder auftreten. |
| Diff | Zeilenweise Übersicht aller Änderungen zwischen altem und neuem Code (zum Beispiel über `git diff` oder die Änderungsansicht im Editor). |
| Krücke (Crutch) | Notlösung nach fehlgeschlagenen Korrekturversuchen (Sonderfall-Liste, stummes `try/except`, blinde Retry-Schleife), die ein Symptom kaschiert statt die Ursache zu beheben. |
| XPEEM und Paul Scherrer Institut (PSI) | Röntgenmikroskopie-Verfahren (Photoemissions-Elektronenmikroskopie) am schweizerischen Forschungsinstitut PSI, das Bildstapel liefert. |
| Startoptionen im Terminal (Befehlszeilen-Overrides) | Zusätzliche Parameter beim Programmstart im Terminal (z. B. `--config`), die Standardwerte einer Konfigurationsdatei überschreiben. |
