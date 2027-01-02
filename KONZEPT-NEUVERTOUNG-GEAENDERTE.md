# Konzept: Neuvertonung nur geänderte Abschnitte

Stand: 2026-12-29. Nur Konzept, nichts gebaut, nichts hochgeladen.
**Status: GANZ HINTEN (unclesrouge 2026-12-29):** Neuvertonung erst ausführen, wenn
wirklich alles fertig ist (Roman-Band-1-Gesamtrevision 2026-12-29 kam noch dazu;
Liste danach aus aktuellen Commits komplett erneuern). Bis dahin nicht bauen, nicht hochladen,
keine lokale Zeile starten. Danach Liste aus den dann aktuellen Commits
erneuern (weitere Korrekturen kommen dazu), erst dann `build_changed.bat`.

## Lage

Nachtlauf `build_all.bat` (Start 2026-12-28 22:32) vertonte den Textstand
vor Revision Band 1 und vor den Erstvorkommen-Erklärungen auf dem Haupttrack.
Vertont ist: Band 1 PanO alle 280 Abschnitte (Phase 1 + 2), Shasvastii,
Band 2 und Band 3 je Haupttrack 100. Nur Abschnitte, die schon vertont sind
und sich danach änderten, werden neu vertont. Geänderte, noch nicht vertonte
Abschnitte kommen später mit ihrer Phase im aktuellen Text, kein Mehraufwand.

## Zahlen (aus den Änderungslisten der Commits)

Quellen: `REVISION-BAND1-GEAENDERT.md` (PanO 51, Shasvastii 108),
Erstvorkommen Haupttrack (PanO 15, Shasvastii 8, Band 2: 6, Band 3: 7
Abschnitte). Überschneidungen nur einmal gezählt, Schnitt mit den vertonten
Abschnitten maschinell geprüft (Haupttrack aus den Manuskripten gerechnet).

| Band / Track | Stimme | geändert gesamt | davon vertont = neu | später (Phase 2) |
|---|---|---:|---:|---:|
| Band 1 PanO | Thorsten `de_DE-thorsten-medium` | 57 | **57** | 0 |
| Band 1 Shasvastii | Kerstin `de_DE-kerstin-low` | 110 | **51** | 59 |
| Band 2 Paper Flag | Ramona `de_DE-ramona-low` | 6 | **6** | 0 |
| Band 3 Two Lieutenants | Karlsson `de_DE-karlsson-low` | 7 | **7** | 0 |
| **Summe** | | 180 | **121** | 59 |

## Listen neu zu vertonen

- **Band 1 PanO (57):** 1, 2, 7, 12, 13, 14, 18, 19, 22, 24, 25, 29, 30, 31,
  32, 36, 37, 42, 43, 48, 49, 54, 57, 59, 62, 63, 65, 69, 75, 76, 77, 81,
  85, 87, 90, 91, 93, 94, 99, 100, 104, 105, 109, 110, 111, 112, 115, 138,
  143, 171, 175, 199, 205, 217, 227, 276, 280.
  Darin Silk-Erklärung §13 und alle Revisions-Abschnitte.
- **Shasvastii (51, nur Haupttrack):** 1, 7, 8, 13, 14, 19, 20, 25, 31, 37,
  38, 43, 44, 49, 57, 58, 63, 69, 75, 81, 82, 87, 105, 106, 111, 112, 113,
  119, 120, 125, 132, 137, 138, 143, 144, 149, 155, 156, 162, 167, 168,
  169, 205, 223, 225, 226, 231, 237, 243, 250, 255.
  Die übrigen 59 geänderten Abschnitte sind nicht vertont und kommen mit
  Phase 2 Shasvastii automatisch im neuen Text.
- **Band 2 (6):** 1, 2, 7, 13, 19, 167.
- **Band 3 (7):** 1, 2, 7, 19, 25, 26, 69.

## Umsetzung (nach Freigabe)

1. `tools/hoerbuch/baue_hoerbuch.py`: neuer Befehl `geaendert` mit
   `--abschnitte 1,2,7,...` je Band. Er vertont genau diese Abschnitte
   (Haupttext neu, Outro aus Cache, da Entscheidungen unverändert),
   danach Assemble + Spieler wie bisher. Cache-Schlüssel enthält den Text,
   geänderter Text wird also nicht aus altem Cache bedient; unveränderte
   Abschnitte bleiben unangetastet. Spieler-Design unverändert (perfekt,
   nicht ändern), nur Daten/Audio frisch.
2. `build_changed.bat` im Wurzelverzeichnis, gleiches Muster wie
   `build_all.bat`: `git pull --rebase --autostash`, Check je Band,
   vier `geaendert`-Läufe mit Band-Stimme, Commit + Push
   (`docs/assets/audio`, vier Hörbuch-HTML). Abbruch/Wiederstart ok,
   schon Neuvertontes wird übersprungen.
3. Programme und `build_changed.bat` ins Repository hochladen, dann lokal
   eine Zeile:

```cmd
cd /d G:\Infinity.Missions && git pull && build_changed.bat
```

4. Prüfung danach: Dateizahl/Größen der geänderten MP3 gegen Liste,
   Stichprobe §13 Silk (PanO) und §1 je Band anhören, Spieler lädt.

## Dauer-Schätzung

Nachtlauf: 480 Abschnitte in ca. 6–7 Std. 121 Abschnitte sind ein Viertel
davon: **ca. 1,5–2 Std.** lokal, Push am Ende automatisch.

## Offene Fragen

- NV-01: So umsetzen (Befehl `geaendert` + `build_changed.bat`)? Empfehlung Ja.
- NV-02: Shasvastii Phase 2 (restliche 180, darin 59 geänderte) gleich
  danach oder später? Empfehlung später, erst Neuvertonung hören.

## Nachtrag 2026-12-29: Abschnitt 1 + Würfelproben Romane

Status bleibt **WARTEND**: erst neu vertonen, wenn alle Korrekturen
eingearbeitet sind. Geändert (Abschnitt-1-Vorschläge Band 1 PanO und
Würfelregel W20 ≤ WIP in allen Romanen/Hörbuch-Manuskripten), davon
schon vertont:

- Band 1 PanO (19, alle vertont): 1, 13, 25, 37, 49, 75, 93, 105, 117,
  132, 141, 145, 156, 163, 217, 243, 261, 267, 273.
- Shasvastii geändert 11 (7, 25, 37, 75, 93, 105, 117, 145, 217, 243,
  273), davon vertont/Haupttrack 9: 7, 25, 37, 75, 93, 105, 217, 243, 273.
  117 und 145 kommen mit Phase 2 im neuen Text.
- Band 2 (3, Haupttrack): 243, 255, 267.
- Band 3 geändert 17 (57, 69, 81, 87, 99, 105, 169, 172, 175, 177, 181,
  185, 187, 188, 189, 205, 206), davon vertont/Haupttrack 13: 57, 69, 81,
  87, 99, 105, 169, 175, 181, 187, 188, 205, 206.

Vereinigt mit den Listen oben (Überschneidungen einmal): PanO **67**,
Shasvastii **54**, Band 2 **9**, Band 3 **19**, Summe **149** neu zu
vertonen statt 121. Dauer grob ca. 2–2,5 Std. lokal. Vor Ausführung
Liste aus den dann aktuellen Commits erneut prüfen.
