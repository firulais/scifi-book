# Welche Karte bekommt eine Figur?

`neue_karte.py` entscheidet das aus den Army-Daten (Truppentyp, Fähigkeiten, Ausrüstung).
Seiten aus „Infinity N5 Rules, v1“ (PDF-Seite = gedruckte Seite). Das Buch liegt nicht im Repo.

| Karte / Regel | Wer | Seite |
|---|---|---|
| Vorsichtig bewegen | nicht TAG, REM, Motorrad, Aerial; Hackbare nicht in Hacking-Bereichen | 32, 189 |
| Stealth bei Vorsichtig | Kontrollzone stört nicht | 110 |
| Markiert (Targeted): kein Vorsichtig | alle | 167 |
| Springen | alle; Motorrad nicht nach oben | 32–33, 189 |
| Super-Jump | Springen wird kurze Aktion | 111 |
| Klettern | nicht Motorrad | 34, 189 |
| Climbing Plus | Klettern wird kurze Aktion | 87 |
| Hinlegen | nicht TAG, VH, Motorrad, Aerial | 165, 189 |
| Deckung | No Cover: keine; Limited Cover: kein −3 für den Schützen | 41, 98, 102 |
| Unterdrückungsfeuer | nur mit Waffe „Suppressive Fire“ | 85, 167 |
| Reaktion mit voller Salve | Total Reaction, Neurocinetics | 112, 102 |
| Ausweichen | 2″ (plus Army-Zusatz) | 79 |
| Reset, Look Out | alle | 85, 81 |
| Arzt, Ingenieur, Sensor, Ziel markieren | nur mit der Fähigkeit | 89, 90, 108, 92 |
| Nervenprobe | Religious Troop besteht immer, Courage darf | 38, 89, 107 |
| Bewusstlos, tot | VITA/STR; Remote Presence, NWI, Dogged | 38, 108, 102, 90 |
| Lieutenant | nur der Lieutenant | 18, 98 |
| Ungestüm | nur Impetuous | 17 |

## Abweichung vom PDF: Springen und Klettern

Das PDF (v1) sagt: fest 6″. Das Wiki (Stand N5.3) sagt: erster MOV-Wert + 2″, ein
Klammerwert ersetzt die 2″. Die Army-Daten passen nur zur neuen Regel (z. B. „Jump 3″“).
Das Programm rechnet deshalb nach N5.3. Für v1: `SPRUNG_V1 = True` in `neue_karte.py`.

## Nicht als eigene Karte

Hacking-Programme, Fireteams, Command Tokens, Legen von Minen und alle übrigen
Fähigkeiten: Sie stehen nur mit Namen auf „Was kann ich noch?“. Die anderen Regeln
wurden nicht gegen N5.3 verglichen.

## Stand N5.3 (01.01.2027)

Alle Kartenregeln wurden mit dem offiziellen Wiki (infinitythewiki.com, Stand N5.3) abgeglichen. Bei Abweichungen gilt das Wiki, auch wenn oben eine Seite aus dem PDF v1 steht. Neu berücksichtigt: X Visor (Reichweiten-Abzüge), Martial Arts im Nahkampf, Super-Jump als lange Aktion (MOV + 4″), Stealth beim vorsichtigen Bewegen, Reset gegen IMM-B.

Eigene Karten (`tools/karten/faehigkeiten.py`), jeweils gleichnamige Wiki-Seite:

- Hacken: Quantronic_Combat_(Hacking), Hacking_Device, Hacking_Programs_Chart, Firewall, Repeater, je Programm eine Seite.
- Fireteam: Fireteams:_Basic_Rules, Fireteam_Integrity, Fireteam_Bonuses, Fireteams_in_the_Active_Turn, Fireteams_in_the_Reactive_Turn. Wer mit wem: Fireteam-Tabelle aus den Army-Daten.
- Fähigkeiten und Ausrüstung: die Seite mit dem englischen Namen, der auf der Karte steht.

Keine eigene Karte: Waffen ohne Schusswerte (Minen, D-Charges, Nanopulser und ähnliche).
