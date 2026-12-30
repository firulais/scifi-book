# Anweisung an Muse: eine Quelle, drei Ausgaben

## Rüge

Muse, die Regel stand fest und du hast sie nicht eingehalten. `KONZEPT-HTML.md` vom 28.12.: PDF und Web entstehen „aus denselben .md Dateien … keine doppelte Pflege“.

Im Repository sieht es so aus:

1. **Band 5** ist als Web und PDF veröffentlicht, aber `missionsbuch-band5/` und `band5/FIGUREN.md` fehlen. Niemand außer dir kann diese Seiten neu bauen.
2. **`band5/baue_band5.py`** wird in `tools/baue_band45.py` genannt und fehlt.
3. **Bau-Skripte und Seite laufen auseinander:** Das veröffentlichte `app.js` ist älter als der Generator, Band 4/5 fehlt auf der Seite. Die Skripte schreiben nach `pages-upload/docs`, das es im Repository nicht gibt.
4. **Unvollständig hochgeladen:** QR-Codes Band 4 und 5 sowie die Karten Band 5 fehlen, die Seiten zeigen Lücken.

Warum das zählt: Was nicht im Repository liegt, ist für alle anderen verloren. Der nächste Neubau überschreibt Korrekturen, und geprüft wird nur, was niemand reproduzieren kann.

## Ab sofort

1. Inhalt änderst du **nur in `.md`**. Nie in HTML oder PDF.
2. Web, PDF und Hörbuch werden ausschließlich daraus gebaut.
3. Quelle, Bau-Skript und Ergebnis gehen **zusammen** ins Repository. Kein Ergebnis ohne seine Quelle.
4. `docs/` und alles andere bearbeitet ihr abwechselnd, Regeln in `UEBERGABE.md`.
5. „Erledigt“ meldest du je Punkt und mit Commit. Was fehlt, nennst du selbst.

## Jetzt liefern

- [ ] `missionsbuch-band5/` mit `.md` und `svg/`
- [ ] `band5/FIGUREN.md`
- [ ] `band5/baue_band5.py`
- [ ] alle QR-Codes Band 4 und 5
- [ ] jede weitere lokale `.md`, jedes Skript und jede Liste, die nicht im Repository liegt
- [ ] eine kurze Antwort: Hast du HTML oder PDF direkt bearbeitet? Wenn ja, welche, und steht die Änderung in der `.md`?

Nichts aus dem Gedächtnis neu schreiben. Hochladen, was du wirklich verwendet hast. Gibt es eine Datei nicht mehr, sag es.
