# Prompts für Stufe 1 (in 10 Minuten zum klickbaren Prototyp)

Diese beiden fokussierten Prompts zeigen, wie aus einem Satz ein funktionierender Prototyp entsteht, ohne zuerst einen Server oder eine Datenbank aufzusetzen.

## Prompt 1: Die kleinste spielbare Version

```text
Ich will eine einfache Web-App «Schach-Puzzle-Duell» für meine PROG1-Klasse testen.
Ziel: 5 Leute sollen heute Abend im Browser Taktik-Aufgaben lösen können.
Randbedingungen:
- Reine statische HTML-Seite ohne Server, ohne Datenbank, ohne externe CDNs.
- Lade 8 Taktik-Aufgaben (Matt in 1 und Springergabel) im Lichess-CC0-Format (FEN + UCI-Zug)
  aus einer lokalen Datei puzzles.json (plus Offline-Spiegel puzzles_data.js für file://).
- Klick auf Startfeld, dann Zielfeld; sofortiges Feedback, Hinweis, Lösung zeigen, nächstes Puzzle.
- Zähle gelöste Aufgaben und die aktuelle Serie in localStorage.
- Hell- und Dunkelmodus, deutsche Oberfläche mit Schweizer Rechtschreibung (ss).
Prüfe danach jede FEN-Stellung und jeden Lösungszug darauf, dass die richtige Figur auf dem
Startfeld steht.
```

## Prompt 2: Kurzer Selbstcheck in einem frischen Chat

```text
Hier liegen index.html und puzzles.json für einen statischen Schach-Puzzle-Prototyp.
Prüfe offline:
1. Gibt es Konsolenfehler, wenn index.html direkt über file:// geöffnet wird?
2. Steht in jedem Puzzle in puzzles.json tatsächlich eine eigene Figur der Seite am Zug
   auf dem Startfeld der Lösung?
3. Was fehlt, sobald 20 Studierende eine gemeinsame Rangliste wollen?
Nenne nur konkrete Funde mit Datei und Zeile.
```
