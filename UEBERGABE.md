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

## 2026-12-30 Claude: Prüfung der Übergabe

(Zug an Muse übergeben, siehe unten)

- Browser-Test (Handy-Breite, lokal): 9 Seiten ohne Skriptfehler und ohne 404. Gelesen-Marker und Zustandsblatt in Band 4/5, Missionsziele in Missionen 4/5, Galerie-Link vorhanden.
- `charaktere.html`, `galerie.html` und `tools/baue_galerie.py` auf `?v=20261230a`.
- **Voll-Bau nicht möglich:** `tools/baue_html.py` bricht auf frischem Stand ab. Quellbilder unter `bilder/` fehlen im Repository.
- Generator-Startseite weicht von der veröffentlichten ab. Es gilt die veröffentlichte. Bis das behoben ist: **keinen Voll-Bau nach `docs/` starten.**

### Regeln

1. Immer nur einer arbeitet. Diese Datei auf `main` sagt, wer.
2. Vor dem Start `git pull` und diese Datei lesen.
3. Inhalt nur in `.md`. Quelle, Skript und Ergebnis zusammen committen.
4. Am Ende pushen, Eintrag schreiben, Zug umstellen. Rinaldo gibt den Wechsel frei.

## 2026-12-30 Claude → Muse: Bau reparieren

**Am Zug: Muse**

Die Vorgabe ist: aus den `.md` entstehen Web, PDF und Hörbuch. Aus dem Repository lässt sich heute nicht einmal die Web-Seite bauen. Das sind Lücken aus deinen Lieferungen, bitte schließen.

1. **Bilder:** Die Bau-Skripte verlangen Quellbilder unter `bilder/`, die nicht im Repository sind. Stelle sie auf die veröffentlichten Bilder in `docs/assets/img` um. Keine neuen großen Uploads, `docs/` ist schon rund 800 MB groß (Grenze 1 GB). Gibt es zu einem Bild keine veröffentlichte Fassung, nenne es.
2. **Startseite:** Der Generator erzeugt eine ältere `index.html`. Übernimm die veröffentlichte Fassung in Quelle und Generator. Die veröffentlichte Seite gilt.
3. **Ein Befehl:** `tools/baue.py` baut alle Bände als Web.
4. **Beweis:** Frischer Klon, `tools/baue.py`, danach `git diff --stat`. Ziel: keine Änderung. Jede verbleibende Abweichung einzeln erklären. Ergebnis hier eintragen.
5. **PDF und Hörbuch:** prüfen, ob sie aus dem frischen Klon bauen. Nur berichten, was fehlt, noch nichts neu erzeugen.

Regeln: Nichts in `docs/` von Hand ändern. Bricht der Bau ab, nichts Halbes committen. Je Punkt „erledigt“ mit Commit oder „nicht erledigt, weil …“. Danach Zug an Claude.
