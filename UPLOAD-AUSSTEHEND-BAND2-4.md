# Upload ausstehend Band 2–4 — Text, Quellen, HTML, PDF, SVG, Listen

Stand: 2026-12-30 08:35 CET. Repository `firulais/scifi-book`, Branch `main`.
Keine Pool-Bilder, nichts aus `quellen/`, keine `.bak-*`, keine `.venv`.
Lokal ist kein Git-Repository; „ausstehend“ = in den heutigen Upload-Berichten
nicht als hochgeladen/verifiziert gemeldet. Vor Upload je Bündel Dateizahl prüfen.

## Bereits hochgeladen, nicht wiederholen

- Band 2 Roman: `docs/roman2.html`, `docs/pdf/Paper-Flag-Band2.pdf`,
  Quellen `band2/manuskript/akt1–5.md`, `band2/BILDUNTERSCHRIFTEN.md`
- Band 2 Missionen: `docs/missionen2.html`,
  `docs/pdf/Paper-Flag-Missionsbuch.pdf`, `missionsbuch-band2/MISSIONSBUCH-BAND2.md`
- Band 3 Roman: `docs/roman3.html`, `docs/pdf/Two-Lieutenants-Band3.pdf`
- Band 3 Missionen: `docs/missionen3.html`,
  `docs/pdf/Two-Lieutenants-Missionsbuch.pdf`, `missionsbuch-band3/MISSIONSBUCH-BAND3.md`
- Band 4 Roman + Missionen HTML/PDF/MD: Uploads liefen um 08:34/08:35 CET
  (`roman4.html`, `roman4-aleph.html`, beide Roman-PDFs, `missionen4.html`,
  `No-Orders-Missionsbuch-Band4.pdf`, `MISSIONSBUCH-BAND4.md`).
  Nur bei Fehlschlag erneut hochladen.

## Ausstehend: 49 Dateien

### Bündel 1 — Band 2 SVG + Listen (11 Dateien)

Ziel `missionsbuch-band2/svg/`:
- `missionsbuch-band2/svg/mission1-konvoi.svg`
- `missionsbuch-band2/svg/mission2-zeremonie.svg`
- `missionsbuch-band2/svg/mission3-veteranenlager.svg`
- `missionsbuch-band2/svg/mission4-sandtrap.svg`
- `missionsbuch-band2/svg/mission5-namensliste.svg`

Ziel `docs/assets/` (identische Kopien):
- `pages-upload/docs/assets/mission1-konvoi.svg`
- `pages-upload/docs/assets/mission2-zeremonie.svg`
- `pages-upload/docs/assets/mission3-veteranenlager.svg`
- `pages-upload/docs/assets/mission4-sandtrap.svg`
- `pages-upload/docs/assets/mission5-namensliste.svg`

Ziel `band2/`:
- `band2/LISTEN.json` (Reiko ersetzt, 20 Listen 150/300)

### Bündel 2 — Band 3 Quellen + Bauer (6 Dateien)

Ziel `band3/manuskript/`:
- `band3/manuskript/akt1.md`
- `band3/manuskript/akt2.md`
- `band3/manuskript/akt3.md`
- `band3/manuskript/akt4.md`
- `band3/manuskript/akt5.md`

Ziel `band3/`:
- `band3/baue_html_band3.py`

### Bündel 3 — Band 3 SVG + Listen (11 Dateien)

Ziel `missionsbuch-band3/svg/`:
- `missionsbuch-band3/svg/mission1-liste.svg`
- `missionsbuch-band3/svg/mission2-mario.svg`
- `missionsbuch-band3/svg/mission3-zwei-befehle.svg`
- `missionsbuch-band3/svg/mission4-sin-eater.svg`
- `missionsbuch-band3/svg/mission5-293-punkte.svg`

Ziel `docs/assets/` (identische Kopien):
- `pages-upload/docs/assets/mission1-liste.svg`
- `pages-upload/docs/assets/mission2-mario.svg`
- `pages-upload/docs/assets/mission3-zwei-befehle.svg`
- `pages-upload/docs/assets/mission4-sin-eater.svg`
- `pages-upload/docs/assets/mission5-293-punkte.svg`

Ziel `band3/`:
- `band3/LISTEN.json` (14 Benannte, 20 Listen 150/300)

### Bündel 4 — Band 4 Quellen (10 Dateien)

Ziel `band4/manuskript-pano/`:
- `band4/manuskript-pano/akt1.md`
- `band4/manuskript-pano/akt2.md`
- `band4/manuskript-pano/akt3.md`
- `band4/manuskript-pano/akt4.md`
- `band4/manuskript-pano/akt5.md`

Ziel `band4/manuskript-aleph/`:
- `band4/manuskript-aleph/akt1.md`
- `band4/manuskript-aleph/akt2.md`
- `band4/manuskript-aleph/akt3.md`
- `band4/manuskript-aleph/akt4.md`
- `band4/manuskript-aleph/akt5.md`

### Bündel 5 — Band 4 SVG (10 Dateien)

Ziel `missionsbuch-band4/svg/`:
- `missionsbuch-band4/svg/mission1.svg`
- `missionsbuch-band4/svg/mission2.svg`
- `missionsbuch-band4/svg/mission3.svg`
- `missionsbuch-band4/svg/mission4.svg`
- `missionsbuch-band4/svg/mission5.svg`

Ziel `docs/assets/`:
- `pages-upload/docs/assets/band4-mission1.svg`
- `pages-upload/docs/assets/band4-mission2.svg`
- `pages-upload/docs/assets/band4-mission3.svg`
- `pages-upload/docs/assets/band4-mission4.svg`
- `pages-upload/docs/assets/band4-mission5.svg`

### Bündel 6 — Listen-Zuordnung (1 Datei)

Ziel `charakter-sheets/`:
- `charakter-sheets/slot-zuordnung.json`

Achtung: Zeigt Reiko noch als Listenmitglied (Band-2-Bericht).
Vor Commit entscheiden, ob erst bereinigen; sonst Widerspruch zu `band2/LISTEN.json`.
Ebenso `tools/army/listen_design.py` enthält Reiko hartcodiert (2 Treffer, Stand 29.12.).

## Nicht in dieser Liste

- Pool-/Abschnittsbilder Band 4/5, 534 Quellbilder, alle `.webp`
- `quellen/` (nie ins Git), Sicherungen `*.bak-*`, `band3/.venv/`
- Hörbuch-Manuskripte Band 2–4 (alter Stand, Neuvertonung später)
- Konzepte Band 6–11 / Folgebände (nicht Band 2–4, Git erst auf Aufforderung)
