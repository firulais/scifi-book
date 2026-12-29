# Upload-Liste — Stimmungsbilder Band 4/5 (2026-12-29)

Ein Stimmungsbild je Abschnitt, alle Tracks: Band 4 PanO/ALEPH und
Band 5 PanO/ALEPH, je 280 Abschnitte = 1120 Bilder. Eingebunden in
HTML (281 `<figure>` je Romanseite: Titel + 280) und PDF (Bild nach
jedem Abschnitt, wie Band 1).

## Text (GitHub-Connector, UTF-8)

- `tools/stimmungsbilder_band45.py`
- `tools/baue_band45.py`
- `tools/bildunterschriften-band45.json`
- `bilder/REGISTER-BAND4-PANO.md`, `bilder/REGISTER-BAND4-ALEPH.md`,
  `bilder/REGISTER-BAND5-PANO.md`, `bilder/REGISTER-BAND5-ALEPH.md`
- `docs/roman4.html`, `docs/roman4-aleph.html`, `docs/roman5.html`,
  `docs/roman5-aleph.html`, `docs/index.html`,
  `docs/missionen4.html`, `docs/missionen5.html`,
  `docs/charaktere4.html`, `docs/charaktere5.html`
  (lokal unter `pages-upload/docs/`)

## Binär (Browser-Upload, Bündel höchstens 40, einzeln nacheinander)

- Web-Bilder: `pages-upload/docs/assets/img/band4-pano-abschnitt-001..280.webp`,
  `band4-aleph-…`, `band5-pano-…`, `band5-aleph-…` → `docs/assets/img/`
  (1120 Dateien, 28 Bündel à 40)
- Quellbilder: `bilder/abschnitte-band4-pano/`, `bilder/abschnitte-band4-aleph/`,
  `bilder/abschnitte-band5-pano/`, `bilder/abschnitte-band5-aleph/`
  (je 280, gleichnamige Zielordner; nur nötig für vollständigen lokalen Bau)
- Frische Akt-Bilder: `bilder/stimmung-band45/band{4,5}-{pano,aleph}-akt{1..4}.webp`
  (16, ohne `media-generation-*`-Rohdateien)
- PDFs → `docs/pdf/`: `No-Orders-Band4-PanO.pdf`, `No-Orders-Band4-ALEPH.pdf`,
  `The-Licence-Band5-PanO.pdf`, `The-Licence-Band5-ALEPH.pdf`
  (Missionsbuch-PDFs unverändert, kein Re-Upload nötig)

## Ehrlich

16 Bilder sind frisch für Band 4/5 generiert (Akt-Schlüsselszenen).
Die übrigen Abschnittsbilder sind aus dem vorhandenen Stimmungs-/
Referenz-/Freizeit-Pool nach den im Abschnitt genannten Figuren/Orten
gewählt, je Abschnitt mit eigenem Ausschnitt und Akt-Farbton gerendert;
Quelle je Abschnitt steht im Register. Das sind keine 1120 neu
generierten Einzelszenen wie bei Band 1–3 — dafür wäre ein eigener
Generierungslauf nötig. Kein Abschnitt zeigt dieselbe Datei wie ein
anderer; dieselbe Quelle kommt je Track höchstens wenige Male vor.
