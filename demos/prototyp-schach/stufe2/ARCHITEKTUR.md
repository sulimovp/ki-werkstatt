# Architektur: Schach-Puzzle-Duell, Stufe 2 (Klassen-Rangliste)

Stand: 2026-12-11
Status: geschrieben vor der ersten Zeile Backend-Code.

## 1. Problem und Ziel

Stufe 1 lief rein im Browser (`localStorage`). Fünf Studierende haben den Prototyp getestet und wünschen sich jetzt eine gemeinsame Rangliste für die Klasse (rund 25 bis 80 Personen), damit man sieht, wer wie viele Aufgaben gelöst hat und wie schnell. Weil nun viele Nutzer die Daten der anderen lesen und ergänzen, reicht lokaler Browserspeicher nicht mehr aus.

## 2. Speicherwahl: Flask + SQLite im Vergleich zu Supabase

Für eine kleine Klassen-App gibt es zwei sinnvolle Wege, bevor man eigene Server-Cluster baut:

| Kriterium | Flask + SQLite (hier gewählt) | Gehosteter Dienst (z. B. Supabase) |
|---|---|---|
| Einrichtung | 1 Python-Datei plus Standardmodul `sqlite3`, in 5 Minuten lokal lauffähig | Projekt im Browser anlegen, API-Schlüssel und Tabellen konfigurieren |
| Lernen in PROG1 | 100 Prozent nachvollziehbar mit Python-Kenntnissen aus dem 1. Semester | Nimmt Server-Code ab, versteckt aber zunächst das Zusammenspiel von Server und DB |
| Offline und Tests | Läuft komplett offline, `pytest` testet gegen temporäre SQLite-Datei | Tests brauchen Online-Projekt oder lokalen Docker-Stack |
| Mehrere Nutzer / Wachstum | Reicht gut für eine Schulklasse (1 Prozess, wenige Schreibzugriffe pro Sekunde); ab vielen gleichzeitigen Schreibern oder mehreren Servern Wechsel auf Postgres + Migrationen (wie bei Studdyco) | Skaliert über PostgreSQL direkt für hunderte Nutzer, bringt fertige Anmeldung und Rechte mit |
| Kosten | Lokal kostenlos; Hosting auf kleinem Server ab wenigen Franken pro Monat | Kostenloser Einstiegsplan für kleine Projekte, später nutzungsabhängig |

Entscheidung: Für Stufe 2 bauen wir **Flask + SQLite**, weil der gesamte Datenfluss offline, reproduzierbar und ohne fremdes Konto testbar bleibt. Sobald echte Benutzerkonten mit Passwörtern oder mehrere hundert gleichzeitige Nutzer dazukommen, wechseln wir auf PostgreSQL mit Schema-Migrationen oder einen verwalteten Anbieter.

## 3. Datenmodell und Schnittstellen

Eine Tabelle `scores` in SQLite:

| Spalte | Typ | Bedeutung |
|---|---|---|
| `id` | `INTEGER PRIMARY KEY AUTOINCREMENT` | Eindeutige Zeilen-ID |
| `player_name` | `TEXT NOT NULL` | Anzeigename (2 bis 24 Zeichen, bereinigt) |
| `puzzle_id` | `TEXT NOT NULL` | Muss in `stufe1/puzzles.json` existieren |
| `elapsed_ms` | `INTEGER NOT NULL` | Lösungszeit in Millisekunden (zwischen 100 und 600000) |
| `created_at` | `TEXT NOT NULL` | UTC-Zeitstempel im ISO-Format |

Endpunkte:
- `GET /` liefert das Eingabeformular für gelöste Aufgaben sowie die aktuelle Klassen-Rangliste (das interaktive Schachbrett selbst bleibt unverändert in `stufe1/index.html`).
- `GET /api/puzzles` liefert die Aufgaben aus `stufe1/puzzles.json`.
- `GET /api/leaderboard` liefert die Rangliste, sortiert nach Anzahl unterschiedlicher gelöster Puzzles (absteigend) und durchschnittlicher Zeit (aufsteigend).
- `POST /api/scores` prüft Eingaben, speichert einen gültigen Lösungseintrag per parametrisiertem SQL und gibt Status `201` zurück (bei ungültiger Eingabe HTTP `400`, also die Standard-Antwort für fehlerhafte Client-Daten).

## 4. Prüfbare Invarianten (in `test_app.py` verankert)

1. Ungültige Spielernamen (leer, zu kurz, zu lang), unbekannte `puzzle_id` oder unrealistische Zeiten liefern HTTP `400` und verändern die Datenbank nicht.
2. Zweimaliges Einsenden desselben Puzzles durch dieselbe Person zählt in der Rangliste nur einmal für die Anzahl gelöster Puzzles, aktualisiert aber die schnellste Zeit.
3. Gespeicherte Einträge überleben einen Neustart der App auf derselben SQLite-Datei.
4. Eingaben mit SQL-Sonderzeichen (`'; DROP TABLE scores; --`) werden niemals als SQL ausgeführt.

## 5. Bewusst nicht gebaut (Grenze für ein Erstsemester-Projekt)

Keine echten Passwörter, keine E-Mail-Verifikation, keine Zahlungen und keine sensiblen Personendaten. Sobald Geld oder schützenswerte Daten ins Spiel kommen, baut man Anmeldung und Zahlung nicht selbst, sondern bindet geprüfte Anbieter ein.
