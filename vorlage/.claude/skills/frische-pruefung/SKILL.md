---
name: frische-pruefung
description: Lade diesen Skill vor jeder «Fertig»-Meldung, nach einer grösseren Änderung oder wenn ein frischer Chat Code unabhängig prüfen soll (Beweis vor Behauptung).
---

# Frische Prüfung (Beweis vor Behauptung)

## Grundsatz

Behaupte nie «funktioniert», «behoben» oder «Tests bestehen», bevor du den Prüfbefehl **jetzt** komplett ausgeführt und die echte Ausgabe gelesen hast. Vertrauen ersetzt keinen Beweis.

## Schritt 1: Beweis am Terminal

1. Benenne den exakten Befehl, der deine Aussage beweist (z. B. `python -m pytest -q`).
2. Führe den Befehl vollständig neu aus (kein alter Lauf aus dem Chat).
3. Lies Exit-Code und Fehlerzahl; melde nur, was die Ausgabe wirklich zeigt.
4. Vermeide Wörter wie «sollte klappen» oder «wahrscheinlich behoben» ohne frischen Lauf.

## Schritt 2: Frischer Blick ohne Chat-Verlauf

Bei wichtigen Änderungen oder wenn du unsicher bist, starte einen neuen Chat (ideal aus einer zweiten Modellfamilie) und gib ihm **nur** die Aufgabe und die Dateien, aber nicht deine eigene Fehlersuche:

```text
Hier sind die Aufgabenstellung und die fertigen Dateien. Du kennst den bisherigen Chat nicht.
Prüfe auf echte Fehler, fehlende Randfälle und Abweichungen von ARCHITEKTUR.md.
Nenne zu jedem Fund Datei, Zeilennummer, Auswirkung und konkreten Fix. Verändere noch nichts.
```

Prüfe danach in der Rolle des Auftraggebers jeden gemeldeten Fund selbst am Code, bevor du etwas umbaust. Wenn der Boss (dein Haupt-Assistent) an einem Schlüsselpunkt selbst eine zweite Modellfamilie über die Befehlszeile aufrufen soll, nutze dafür den Skill `zweite-familie-pruefen`.

## Fertig, wenn

- Der Prüfbefehl frisch lief und Exit-Code 0 samt Ausgabe vorliegt.
- Bei grösseren Änderungen ein frischer Chat ohne Vorgeschichte die Dateien geprüft hat.
- Jeder Fund des Prüfers am echten Code gegengeprüft wurde (auch Prüfer können Fehlalarme melden).

*Quelle und Anpassung: gekürzt und für PROG1 angepasst aus `obra/superpowers` (`skills/verification-before-completion/SKILL.md`, MIT-Lizenz, abgerufen am 2026-12-11).*
