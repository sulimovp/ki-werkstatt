# Neun Projektideen für dein erstes eigenes Projekt (Block 8)

Jede Idee in dieser Sammlung startet bewusst klein, damit du innerhalb einer Stunde etwas Klickbares vor fünf echten Testpersonen ausprobieren kannst, ohne zuerst einen Server oder Benutzerkonten einzurichten. Erst wenn echte Nutzer nach gemeinsamen Daten verlangen, kommt eine Datenbank dazu; sobald Geld oder schützenswerte Personendaten ins Spiel kommen, baust du Zahlung und Anmeldung nicht allein, sondern bindest geprüfte Anbieter ein.

## Übersicht mit kleinstem Test und Speicherwahl

| # | Idee und Bereich | Kleinster Test (Stufe 1) | Datenbank nötig? | Accounts nötig? | Passender Skill aus `vorlage/` |
|---|---|---|---|---|---|
| 1 | **Schach-Puzzle-Duell** (Schach, unser Session-Beispiel) | Statische Seite mit 8 bis 20 CC0-Puzzles in JSON und lokalem Zähler | Stufe 1 nein; Stufe 2 ja (SQLite/Supabase), sobald die Klasse eine gemeinsame Rangliste will | Nein in Stufe 1; Anzeigename reicht für kleine Klasse | `idee-testen`, danach `architektur-entscheiden` |
| 2 | **Tippspiel für den Fussball-Spieltag** (Fussball) | Statisches Formular mit den 6 Partien des Wochenendes und Export als Textzeile für den Gruppenchat | Ja ab echtem Spielbetrieb, weil alle Tipps vor Anpfiff zentral eingefroren und verglichen werden müssen | Einfacher Zugangscode pro Gruppe reicht; echte Accounts erst bei offener Liga | `architektur-entscheiden` |
| 3 | **Skitag-Entscheider für die Schweiz** (Ski) | Statische Übersicht von 10 Skigebieten mit Filter für Fahrzeit ab Winterthur, Höhe und Budget (JSON) | Nein, solange nur statische Daten oder öffentliche Wetterdaten gelesen werden | Nein | `idee-testen` |
| 4 | **Konzert- und Setlist-Quiz** (Musik) | Klickbares Quiz im Browser: Song-Hinweis oder Riff-Beschreibung lesen, Band und Album raten | Nein für Einzelspiel; ja nur für gemeinsame Highscores | Nein | `idee-testen` |
| 5 | **PROG1-Spickzettel-Trainer** (Lernhilfe) | Karteikarten-Seite zu Slicing, Listen und Dictionaries mit eigenen kurzen Python-Vorhersagen | Nein für lokale Lernstatistik (`localStorage`); ja erst wenn die Klasse gemeinsame Karten pflegt | Nein in Stufe 1 | `idee-testen`, `aufraeumen-ohne-kruecken` |
| 6 | **WG-Putzplan und Einkaufsliste** (WG-Alltag) | Eine geteilte Web-Ansicht, in der alle WG-Mitglieder Aufgaben abhaken können | Ja, weil drei bis fünf Personen auf verschiedenen Handys denselben Stand sehen müssen | Geheimer WG-Link oder kurzes Passwort reicht für den Start (keine fremden Nutzer) | `architektur-entscheiden` |
| 7 | **Lauf- und Trainingspartner-Board an der ZHAW** (Sport) | Einfache Angebotsseite mit fünf Beispiel-Läufen und einem kurzen Interesse-Formular (noch ohne Backend) | Ja ab dem echten Start, weil Termine erstellt und geändert werden | Ja ab öffentlichem Start (E-Mail-Schutz und Missbrauchsschutz über Anbieter statt Eigenbau) | `idee-testen`, dann `architektur-entscheiden` |
| 8 | **Mensa- und Kochgruppen-Abstimmung** (Studium und WG) | Statische Abstimmungskarte mit vier Vorschlägen für den Mittag, lokal getestet in der Gruppe | Ja für echte Mehrpersonen-Abstimmung in Echtzeit (kleines Flask + SQLite reicht) | Nein, Anzeigename genügt | `architektur-entscheiden` |
| 9 | **Noten- und Prüfungs-Countdown** (Lernhilfe) | Lokale Webseite, die verbleibende Lerntage pro Modul und den gewichteten Schnitt aus eigenen Noten berechnet | Nein, weil die Noten nur dich auf deinem Gerät betreffen (sogar datenschutzfreundlicher lokal) | Nein | `idee-testen`, `frische-pruefung` |

## Was du der KI als ersten Prompt gibst

Für die Ideen ohne Datenbank (Nr. 1 Stufe 1, 3, 4, 5, 9) startest du mit diesem Muster:

```text
Lies AGENTS.md und den Skill idee-testen.
Ich will [Idee] für fünf Personen aus meiner Klasse testen.
Baue zuerst nur eine statische Offline-HTML-Seite mit einer kleinen JSON-Beispieldatei
und localStorage, ohne Server und ohne Accounts. Halte alles schlicht und prüfbar.
```

Für die Ideen mit gemeinsamen Daten mehrerer Personen (Nr. 2, 6, 7, 8 oder Nr. 1 Stufe 2) schaltest du zuerst die Architektur-Datei dazwischen:

```text
Lies AGENTS.md und den Skill architektur-entscheiden.
Bevor du Server- oder Datenbank-Code schreibst, fülle mit mir ARCHITEKTUR.md aus:
Vergleiche Flask + SQLite gegen Supabase für [Idee], definiere die Tabellen und
schreibe vier prüfbare Invarianten für pytest auf.
```

## Wann du eine Grenze ziehst

Wenn eine Idee später Ticketverkäufe, WG-Abrechnungen mit echtem Geld, Ausweisdaten oder Gesundheitsdaten speichern soll, baust du diese Bausteine nicht im Alleingang nach. Dafür bindest du bestehende Zahlungs- und Anmeldedienste ein und lässt die Architektur vorab von einem frischen Modell einer zweiten Familie sowie einer erfahrenen Person prüfen.
