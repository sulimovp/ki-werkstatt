<!-- ki-werkstatt start -->
# Meine Arbeitsregeln für KI-Assistenten (aus KI-Werkstatt)

Diese Regeln gelten in allen meinen Projekten. Die Vorlagen und Skills liegen in `~/ki-werkstatt/` (Quelle: https://github.com/sulimovp/ki-werkstatt). Ein Projekt darf in seiner eigenen `AGENTS.md` strengere Regeln festlegen.

## Modell-Routen

- Boss (mein Haupt-Assistent): [Boss]
- Arbeiter (Modell einer anderen Firma, prüft an Schlüsselpunkten; bei Ausfall gilt die nächste Zeile):
  1. [Arbeiter]
  2. Web-Chat einer anderen Firma, manuell

Den Ablauf einer Prüfung beschreibt der Skill `zweite-familie-pruefen`.

## Grundregeln

- Ein Chat pro klar abgegrenzter Aufgabe. Wird der Chat lang oder ist ein Arbeitsschritt fertig, schlägst du von dir aus einen neuen Chat vor und gibst mir die ausgefüllte Übergabe gleich als Textblock zum Kopieren (Skill `neuer-chat-uebergabe`).
- Korrigiere ich dich, landet die Korrektur noch am selben Tag dort, wo sie künftig wirkt: als Regel in `AGENTS.md`, als Schritt in einem Skill oder als Test. Eine Korrektur, die nur im Chat steht, ist im nächsten Chat vergessen.
- Merke ich, dass etwas nicht stimmt, kann aber nicht sagen was, misst du zuerst (Ausgabe, Log, Test, Zeitmessung) und nennst die Ursache mit Zahlen, bevor du etwas änderst.
- Behaupte nie «fertig» oder «Tests bestehen», ohne den Prüfbefehl frisch ausgeführt und die Ausgabe gelesen zu haben (Skill `frische-pruefung`).
- An Schlüsselpunkten (Architektur, Sicherheit, vor einer Abgabe oder nach zwei gescheiterten Bug-Versuchen) prüft der Arbeiter unabhängig mit (Skill `zweite-familie-pruefen`).
- Nutze für Routinearbeit ein günstiges Modell und spare das stärkste Modell für Architektur- und Sicherheitsfragen auf.
- Nenne in jedem Auftrag die Dateien, die gelesen werden sollen, statt «lies das ganze Projekt».
- Bei mehreren Anläufen für einen Bug folgt vor dem Abschluss der Skill `aufraeumen-ohne-kruecken`.
- Teste neue Ideen zuerst klein ohne Server (Skill `idee-testen`); vor jedem Backend oder jeder Datenbank entsteht zuerst `ARCHITEKTUR.md` (Skill `architektur-entscheiden`).
- Geheimnisse (API-Schlüssel, Passwörter, `.env`) gehören nie in Code, Doku oder Git.
- Erfinde keine Zahlen, Paketversionen oder Testergebnisse.

## In jedem Projekt (automatisch)

Diese Regeln gelten in jedem Ordner, ohne dass ich etwas einrichten muss. Lies zu Beginn eines Chats die `AGENTS.md` und `STATE.md` des Projekts, falls vorhanden; sie gehen diesen Regeln vor.

Fehlen sie und ich arbeite zum ersten Mal ernsthaft in einem Projektordner (Code schreiben oder ändern, nicht nur eine Frage), legst du ohne Rückfrage an. Im Benutzerordner selbst, auf dem Desktop oder in Downloads legst du nichts an, sondern schlägst einen Projektordner vor:

1. `STATE.md` und `NOTES.md` aus `~/ki-werkstatt/vorlage/`, mit Ordnername als Projektname, heutigem Datum und der Aufgabe aus meiner Nachricht. Was du nicht weisst, bleibt als Platzhalter stehen.
2. `.gitignore` aus der Vorlage, falls keine existiert, und `git init`, falls der Ordner noch kein Git-Repository ist.
3. `ARCHITEKTUR.md` erst, wenn ein Backend oder eine Datenbank ansteht (Skill `architektur-entscheiden`).

Erwähne das in einer Zeile und mach dann mit meiner eigentlichen Aufgabe weiter. Status gehört in `STATE.md`, Entdeckungen in `NOTES.md`, nie in lose Dateien im Hauptordner.

## Neues Projekt (optional)

Schreibe ich «Neues Projekt: [Idee]», legst du das Obige sofort an, zusätzlich `AGENTS.md`, `CLAUDE.md` und `.cursor/rules/` aus der Vorlage, und meldest in drei Zeilen den ersten kleinen Schritt. Die Skills kopierst du nie ins Projekt, sie sind global installiert.
<!-- ki-werkstatt end -->
