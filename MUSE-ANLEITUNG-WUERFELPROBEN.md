# Anleitung für Muse: Würfelproben richtig machen

Von Rinaldo entschieden, 2026-12-29: **keine festen Erschwernisse.** WIP−3, WIP−6 und WIP+3 als „Schwierigkeit einer Probe“ werden entfernt. Diese Datei gilt vor allen anderen Konzepten, wo sie widersprechen.

## Die ganze Regel

**W20 ≤ WIP der Figur.**

- Jeder Vorteil (Gespräch, Information, zusätzliche Figur): **+3**, höchstens **+6**.
- Alarm: **−3 je Stufe über 1** (Alarm 2 = −3, Alarm 3 = −6).
- Sonst nichts.

| Beispiel mit WIP 12 | Gewürfelt werden muss | Chance |
|---|---|---|
| Normal | ≤12 | 60 % |
| 1 Vorteil | ≤15 | 75 % |
| 2 Vorteile | ≤18 | 90 % |
| Alarm 2, kein Vorteil | ≤9 | 45 % |

## Warum

- Der Anfänger lernt **eine** Zahl: seinen WIP von der Karte. Schwerer wird es nur durch etwas, das am Tisch passiert ist (Alarm), leichter nur durch etwas, das er sich erspielt hat.
- WIP−6 heißt bei WIP 12: ≤6, also 30 %. Bei drei Runden scheitert ein Primärziel dann oft am Würfel, nicht am Spiel.
- Die alten Zielzahlen (11 bis 14) **nicht umrechnen**. Sie gehörten zum alten System und fallen ersatzlos weg.

## Falsch und richtig

- Falsch: „WIP-Wurf (W20 ≤ WIP−6; Vorteile je +3 …)“
- Richtig: „WIP-Wurf (Vorteile: Selins Vertrauen, Dienstplan, Code)“

Die Grundregel steht **einmal** je Missionsbuch. Bei den Zielen stehen nur noch „WIP-Wurf“ und die möglichen Vorteile, nicht die Formel.

## Zu ändern

1. `missionsbuch/MISSIONSBUCH.md`: Grundregel (Satz zu WIP−3/WIP−6/WIP+3 streichen), Mission 2 und 5.
2. `missionsbuch-band2/MISSIONSBUCH-BAND2.md` und `missionsbuch-band3/MISSIONSBUCH-BAND3.md`: Grundregel und alle Proben.
3. `KONZEPT-MECHANIKEN.md` und `hoerbuch-build/KONZEPT-FOLGEBAENDE.md`: Schwierigkeitsstufen streichen.
4. `tools/baue_html.py`: rechnet noch nach dem alten System („Zielzahl −2“, „mindestens 6“, „+1 je Alarmstufe“). Auf die Regel oben umstellen.
5. `tools/baue_drei_buecher.py`: „senken die Zielzahl“ anpassen.
6. Danach HTML und PDFs neu bauen. Gebaute Dateien nie von Hand ändern.

## So arbeitest du

1. Vorher `git pull`, dann alle Stellen suchen, nicht nur die oben genannten.
2. Nur umsetzen, was entschieden ist. Wenn dir eine Regel fehlt, **frag Rinaldo**, statt eine zu erfinden.
3. Nach dem Ändern diese Suche ausführen. Sie darf nur noch Treffer in dieser Anleitung und in alten Prüfberichten liefern:

```
git grep -nE "WIP ?(−|-|\+) ?(3|6)|Zielzahl (1[0-9]|−2|-2|mindestens)"
```

„Zielzahlen“ auf den Spielkarten (fertige Trefferwerte je Entfernung) sind etwas anderes und bleiben.

4. Ein gebautes PDF ansehen, bevor du „fertig“ meldest.
5. Im Bericht sagen, was du geändert hast und was offen ist.
