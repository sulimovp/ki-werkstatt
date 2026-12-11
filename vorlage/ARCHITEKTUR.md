# Architektur: [Projektname]

Stand: YYYY-MM-DD (vor dem ersten Backend-Code geschrieben)

## 1. Ziel und Nutzer
- Wer nutzt das Projekt? (nur ich / unsere Klasse / fremde Personen)
- Welches konkrete Problem löst es in einem Satz?

## 2. Speicher-Entscheidung
- Gewählt: [Datei / `localStorage` / SQLite + Flask / gehosteter Dienst wie Supabase]
- Grund: [Warum reicht das jetzt, und ab wann müsste man wechseln?]
- Verworfene Alternative: [Was haben wir bewusst nicht genommen und warum?]

## 3. Datenmodell und Schnittstellen
- Welche Tabellen, Dateien oder Endpunkte gibt es?
- Welche Eingaben werden wie geprüft?

## 4. Prüfbare Invarianten (als Tests hinterlegt)
- Invariante 1: [Was muss immer wahr bleiben? Welcher `pytest`-Test prüft es?]
- Invariante 2: [Welche ungültigen Eingaben müssen abgelehnt werden?]

## 5. Bewusst nicht gebaut
- [Zum Beispiel: keine eigenen Passwörter, keine Zahlungen, keine sensiblen Personendaten]
