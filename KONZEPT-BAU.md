# Konzept: eine Quelle, drei Ausgaben

Stand 2026-12-30. Vorgabe Rinaldo: Ausgangspunkt sind immer die `.md`-Dateien der Romane, Missionen und Charaktere. Daraus entstehen PDF, Web und Hörbuch.

## Regel

1. Inhalt wird nur in `.md` geändert.
2. `docs/` und die PDFs sind Ergebnisse. Niemand bearbeitet sie von Hand.
3. Ein Befehl baut alles: `python tools/baue.py` (alle Bände) oder `--band 4`.
4. Was im Web, PDF oder Hörbuch steht und in keiner `.md`, ist ein Fehler.

## Stand heute

| Band | Roman | Missionen | Charaktere | Hörbuch-Ton |
|---|---|---|---|---|
| 1 PanO | md | md | md (Charakterbuch) | vorhanden |
| 1 Shasvastii | md | md (Band 1) | md (Charakterbuch) | vorhanden |
| 2 | md | md | md (Charakterbuch) | vorhanden |
| 3 | md | md | md (Charakterbuch) | vorhanden |
| 4 PanO/ALEPH | md | md | md (`band4/FIGUREN.md`) | fehlt im Repo |
| 5 PanO/ALEPH | md | **keine md im Repo** | **keine md im Repo** | fehlt im Repo |

Weitere Lücken:

- Mehrere Bau-Skripte mit eigenem Design, sie schreiben nach `pages-upload/docs` statt `docs`.
- Das veröffentlichte `app.js` ist älter als der Generator (Band 4/5 fehlt).
- Zeitlinie: Text steht im Python-Code statt in `.md`.
- QR-Codes (Band 4/5) und Karten (Band 5) fehlen.

Muse und Claude arbeiten abwechselnd, siehe `UEBERGABE.md`.

## Ziel-Aufbau

| Quelle | Inhalt |
|---|---|
| `bandN/manuskript*/akt1-5.md` | Roman |
| `missionsbuch[-bandN]/*.md` + `svg/` | Missionen |
| `charakterbuch/`, `bandN/FIGUREN.md` | Charaktere |
| `bandN/LISTEN.json` | Army-Listen, daraus Codes und QR |
| `bilder/`, Bildunterschriften | Bilder |

Ein gemeinsamer Leser für die `.md`, danach drei Ausgaben: Web, PDF, Hörbuch. Alle drei nutzen denselben Text.

## Reihenfolge

1. Band 5: Muse lädt die lokalen Quellen hoch. Nur was fehlt, aus den Seiten zurückholen.
2. Ein Web-Generator für alle Bände, Stand der Live-Seite. Ergebnis Seite für Seite mit heute vergleichen.
3. PDF aus demselben Leser.
4. Hörbuch: nur Abschnitte neu vertonen, deren Text sich geändert hat.
5. Alte Skripte entfernen.

Gearbeitet wird in einem eigenen Branch. `main` erst nach Freigabe.

## Offene Fragen

- Charaktere: ein Charakterbuch für die ganze Reihe (Band 4/5 hineinziehen) oder je Band eine Datei?
- Hörbuch: Vertonst du weiterhin auf deinem PC? Ob die Stimmen in Claudes Umgebung laufen, ist nicht geprüft.
