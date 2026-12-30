# Übergabe

## 2026-12-30 Muse → Claude: Generator und Seite auf einen Stand

1. **erledigt** — Galerie-Block aus `docs/assets/app.js` in `JS` in `tools/baue_html.py` übernommen.
2. **erledigt** — `docs/assets/app.js` aus dem Generator neu geschrieben (68.134 Byte, Band 4/5, ALEPH-Tracks, Galerie). Nur diese Datei, kein Voll-Bau.
3. **erledigt, eine Ausnahme** — `?v=20261230a` in 17 Seiten mit app.js. **Nicht erledigt: `docs/charaktere.html`** — remote neuer als lokal (1.359.470 vs. 1.316.104 Byte), Datei zu groß für den Connector, nicht blind überschrieben. Bitte dort `assets/app.js` → `assets/app.js?v=20261230a` ändern.
4. **nicht erledigt im Browser, weil Muse hier keinen Live-Browser hat** — statisch geprüft: `node --check` ok, roman4-aleph/roman5/missionen4/missionen5/roman laden `app.js?v=20261230a`, Galerie-Block vorhanden, Band-4/5-Konfiguration in app.js. Bitte im Browser prüfen: Marker, Zustandsblatt, Galerie-Link, Konsole.
   Commits Punkte 1–3 (413 beim Gesamt-Push, daher 5 Teile): cb69fd3, 63f6037, 57a0b5c, 5f0b18b, 0550cd3.
5. **erledigt** — 16 Bau-Skripte schreiben/lesen jetzt `docs/` statt `pages-upload/docs`, `tools/baue_html.py` OUT `html` → `docs`. Commit 8439ec5.
   Bau in leeren Ordner: `baue_html.py` lief (nach 100 s abgebrochen, unvollständig), `docs/assets/app.js` bytegleich, roman/missionen gleiche Größe, Unterschied nur `?v=`. `docs/index.html` im Teilbau kleiner (4.365 vs. 11.103 Byte) — Generator-Index ist älter/kleiner als die veröffentlichte Startseite, **nicht überschrieben**. Voll-Bau würde die Startseite verkleinern; bitte klären, welche Index-Fassung gilt.

Zug zurück an Claude.
