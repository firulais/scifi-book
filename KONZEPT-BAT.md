# Konzept: Aufbau der .bat-Dateien

Stand 02.01.2027. **Umgesetzt**, unter Windows noch nicht getestet. Die Spalte „Früher“ zeigt die alten Namen.

## Problem vorher

Die Namen sagen nicht, was passiert. `build_all.bat` klingt nach „alles“, baut aber nur Hörbücher. Jede Datei wiederholt dieselben Zeilen für „Stand holen“ und „Fehler melden“, teils unterschiedlich.

## Namen

`tun_was.bat`, immer mit Unterstrich.

- `build_...` baut nur. Nichts geht online.
- `publish_...` baut und stellt online.
- `new_...` legt etwas Neues an.
- `start_...` startet ein Programm.

| Früher | Jetzt | Was es tut |
|---|---|---|
| build_web.bat | bleibt | Webseite bauen |
| build_all_pdf.bat | build_pdf.bat | alle PDFs bauen |
| build_karten.bat | build_karten.bat | Spielkarten bauen |
| build.bat | build_hoerbuch.bat | Hörbuch-Menü |
| build-hoerbuch.bat | entfällt | nur ein zweiter Name für build.bat |
| build_all.bat | build_hoerbuch_alle.bat | alle Hörbücher |
| build_changed.bat | entfällt | alles davon macht build_hoerbuch_alle.bat |
| publish_all.bat | publish_web.bat | Webseite bauen und online stellen |
| publish_all_web_and_pdf.bat | publish_all.bat | Web und PDF bauen und online stellen |
| neue_karte.bat | new_karte.bat | eine Spielkarte anlegen |
| neue_karte_all.bat | new_karte_alle.bat | alle Spielkarten anlegen |
| start-player.bat | start_player.bat | Hörbuch lokal anhören |
| release.bat | build_release.bat | ZIP-Paket erstellen |

Dazu neu: `build_and_publish_all.bat` baut wirklich alles (Hörbücher, dann `publish_all.bat`) und stellt es online.

## Eine Datei je Art

`build_romane.bat`, `build_missionsbuecher.bat`, `build_charakterbuch.bat`, `build_pdf.bat` (alle) nutzen `tools/bat/pdf.bat`. Dazu `build_karten.bat`, `build_hoerbuch.bat`, `build_web.bat`, `build_bilder_web.bat`, `build_release.bat`. Keine Datei je Band: der Band steht dahinter (`band5`).

Bewusst ohne .bat: `tools/army/baue_charakter_sheets.py` war eine einmalige Übernahme und würde heutige Seiten mit altem Aufbau überschreiben.

## Gleicher Aufbau in jeder Datei

1. Kopf: Titel und zwei Zeilen „was es tut, was nicht“.
2. Voraussetzungen prüfen (Python, Pakete).
3. Stand holen und auf Konflikte prüfen.
4. Arbeiten.
5. Ende: „Fertig“ mit nächstem Schritt, oder „FEHLER“.

Dazu:

- Jede Datei, die eine andere aufruft, versteht `/nopause`.
- Fehler geben immer den Code 1 zurück.
- Schritt 2 und 3 stehen einmal in `tools/bat/vorbereiten.bat`, das Hochladen einmal in `tools/bat/hochladen.bat`.
- Hörbuch-Dateien haben eine eigene Vorbereitung und nutzen die gemeinsame nicht.
- `publish_...` ruft nur `build_...` auf und baut nichts selbst. So wird die Webseite nicht zweimal gebaut wie heute.

## Für neue Bände

Ein neuer Band bekommt **keine eigene .bat**. Er wird in `tools/baue.py` und `tools/baue_pdf.py` eingetragen, dann bauen ihn die vorhandenen Dateien mit. Beim Hörbuch kommt er in `build_hoerbuch_alle.bat` dazu.
