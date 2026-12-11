# Schach-Puzzle-Duell für die Klasse (roter Faden der Session)

Dieses Beispiel wächst im Lauf der 90 Minuten in zwei Stufen. Zuerst beweist ein statischer Prototyp ohne Server, dass die Idee überhaupt Spass macht. Erst wenn die Klasse nach einer gemeinsamen Rangliste fragt, kommt eine echte Architektur mit Datenbank hinzu.

## Stufe 1: Statischer Prototyp (`stufe1/`)

Öffne `stufe1/index.html` direkt mit Doppelklick im Browser (funktioniert vollständig offline). Die Aufgaben folgen dem Schema der gemeinfreien Lichess-Puzzle-Datenbank (Creative Commons CC0, `https://database.lichess.org/`). Die zugehörigen Prompts stehen in `stufe1/prompts.md`.

### Kostenlos teilen mit GitHub Pages (nur beschrieben, nicht live ausgeführt)

1. Neues öffentliches Repository auf GitHub anlegen und die Dateien aus `stufe1/` hochladen.
2. In den Repository-Einstellungen unter Pages als Quelle den Branch `main` und den Ordner `/` wählen.
3. Nach rund einer Minute ist die Seite unter `https://<dein-name>.github.io/<repo-name>/` für fünf Testpersonen erreichbar, ohne Serverkosten und ohne Konto-Verwaltung.

## Stufe 2: Gemeinsame Klassen-Rangliste (`stufe2/`)

Sobald alle in der Klasse die Punkte der anderen sehen sollen, reicht der lokale Browserspeicher (`localStorage`) nicht mehr aus. Vor dem ersten Backend-Code steht deshalb `stufe2/ARCHITEKTUR.md`. Danach folgt eine kompakte Flask-App mit SQLite (`stufe2/app.py`) und automatisierten Tests (`stufe2/test_app.py`).

Starten und testen:

```powershell
python -m pytest -q demos/prototyp-schach/stufe2
python demos/prototyp-schach/stufe2/app.py
```

### Live-Erweiterung (Block 8, Option B) und getesteter Fallback

Prompt für die Live-Runde mit KI:

```text
Lies demos/prototyp-schach/stufe2/ARCHITEKTUR.md, app.py und test_app.py.
Ergänze zuerst zwei Zeilen in ARCHITEKTUR.md und schreibe dann zwei neue Endpunkte:
1. GET /api/puzzles/filter?theme=<text> filtert die Aufgaben ohne Gross/Kleinschreibung nach dem Thema.
2. GET /api/stats liefert total_submissions, unique_players und fastest_ms aus der SQLite-Tabelle scores.
Schreibe zuerst Tests für beide Endpunkte, setze sie dann in Python um und prüfe alles mit pytest.
```

Eine fertige, bereits getestete Fallback-Umsetzung liegt unter `stufe2/fallback_themenfilter/` (`app_mit_filter.py` und `test_fallback_filter.py`).
