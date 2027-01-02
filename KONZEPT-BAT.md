# Konzept: Aufbau der .bat-Dateien

Stand 02.01.2027. **Vorschlag, noch nicht umgesetzt** (außer `publish_all_web_and_pdf.bat`).

## Problem

Die Namen sagen nicht, was passiert. `build_all.bat` klingt nach „alles“, baut aber nur Hörbücher. Jede Datei wiederholt dieselben Zeilen für „Stand holen“ und „Fehler melden“, teils unterschiedlich.

## Namen

`tun_was.bat`, immer mit Unterstrich.

- `build_...` baut nur. Nichts geht online.
- `publish_...` baut und stellt online.
- `new_...` legt etwas Neues an.
- `start_...` startet ein Programm.

| Heute | Vorschlag | Was es tut |
|---|---|---|
| build_web.bat | bleibt | Webseite bauen |
| build_all_pdf.bat | build_pdf.bat | alle PDFs bauen |
| build_karten.bat | build_karten.bat | Spielkarten bauen |
| build.bat | build_hoerbuch.bat | Hörbuch-Menü |
| build-hoerbuch.bat | entfällt | nur ein zweiter Name für build.bat |
| build_all.bat | build_hoerbuch_alle.bat | alle Hörbücher |
| build_changed.bat | prüfen, ob noch nötig | wartet seit 29.12. |
| publish_all.bat | publish_web.bat | Webseite bauen und online stellen |
| publish_all_web_and_pdf.bat | publish_all.bat | Web und PDF bauen und online stellen |
| neue_karte.bat | new_karte.bat | eine Spielkarte anlegen |
| neue_karte_all.bat | new_karte_alle.bat | alle Spielkarten anlegen |
| start-player.bat | start_player.bat | Hörbuch lokal anhören |
| release.bat | build_release.bat | ZIP-Paket erstellen |

## Gleicher Aufbau in jeder Datei

1. Kopf: Titel und zwei Zeilen „was es tut, was nicht“.
2. Voraussetzungen prüfen (Python, Pakete).
3. Stand holen und auf Konflikte prüfen.
4. Arbeiten.
5. Ende: „Fertig“ mit nächstem Schritt, oder „FEHLER“.

Dazu:

- Jede Datei versteht `/nopause`, damit eine andere sie aufrufen kann.
- Fehler geben immer den Code 1 zurück.
- Schritt 2 und 3 stehen einmal in `tools/bat/vorbereiten.bat` und werden aufgerufen.
- `publish_...` ruft nur `build_...` auf und baut nichts selbst. So wird die Webseite nicht zweimal gebaut wie heute.

## Reihenfolge der Umsetzung

1. Gemeinsame Vorbereitung anlegen.
2. Dateien auf den Aufbau bringen, Namen noch unverändert.
3. Umbenennen und README anpassen.
4. Jede Datei einmal am Windows-Rechner starten.
