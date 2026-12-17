---
name: architektur-entscheiden
description: Lade diesen Skill, bevor du eine Datenbank, einen Server, Benutzerkonten oder eine neue technische Komponente hinzufügst, damit die Entscheidungen zuerst in ARCHITEKTUR.md stehen.
---

# Architektur entscheiden (vor dem Code)

## Entscheidungstabelle

| Situation | Empfohlene Lösung | Grund |
|---|---|---|
| Nur du auf einem Gerät, oder mehrere Personen lesen nur feste Daten | JSON-Datei oder `localStorage` | Kein Server, keine Kosten, sofort offline testbar |
| Viele Nutzer speichern und sehen gemeinsame Daten | Kleine Datenbank (Flask + SQLite für Lernen/Klasse; gehosteter Dienst wie Supabase bei schnellem Wachstum) | Gemeinsame Schreibdaten müssen zentral und dauerhaft gespeichert sein |
| Geld, Zahlungen oder sensible Personendaten | Nie allein selbst bauen; geprüften Anbieter nutzen (z. B. Stripe für Zahlungen oder OAuth, also Login über bestehende Konten statt eigener Passwort-Datenbank) | Sicherheitsfehler und Datenschutzrecht sind zu riskant für Eigenbau |

## Ablauf

1. Fülle `ARCHITEKTUR.md` aus, **bevor** die KI die erste Zeile Server- oder Datenbank-Code schreibt: Problem, gewählte Speicherart, mindestens eine verworfene Alternative, Datenmodell und bewusste Grenzen.
2. Schreibe 3 bis 5 prüfbare Invarianten auf (z. B. «ungültige Eingaben geben HTTP 400», «Daten überleben Neustart») und lasse dazu direkt `pytest`-Tests anlegen.
3. Öffne einen frischen Chat (möglichst aus einer zweiten Modellfamilie) ohne die bisherige Diskussion, gib ihm nur `ARCHITEKTUR.md` und frage nach den drei grössten Schwachstellen. Wenn der Boss (dein Haupt-Assistent) diese Prüfung direkt über die Befehlszeile anstossen soll, nutze dafür den Skill `zweite-familie-pruefen`.

## Fertig, wenn

- `ARCHITEKTUR.md` ausgefüllt ist und eine klare Begründung gegen mindestens eine Alternative enthält.
- Jede genannte Invariante durch einen laufenden Test abgedeckt ist.
- Ein frischer Chat ohne Vorgeschichte `ARCHITEKTUR.md` geprüft hat und bestätigte Funde eingearbeitet sind.
