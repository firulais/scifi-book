# Hörbuch-Daten Band 5 „The Licence“ — Vorbereitung, kein Audio

Stand: 2026-12-29. Vorbereitung wie Band 1–3, **kein Audio erzeugt**.
Neuvertonung Band 1–3 und Phase 1 Band 4/5 stehen hinten in der
`build_changed`-Liste (`tools/hoerbuch/build_changed.json`, Konzept
`KONZEPT-HOERBUCH-BAND4-5.md`).

## Haupttrack je Track (extrahiert, Manuskripte unverändert)

- `haupttrack-pano.md` — PanO-Track (Mara Voss, Swiss Guard),
  100 Abschnitte (20 je Akt, 1 bis 280), Haupttext 19.523 Wörter.
  Quelle: `band5/manuskript-pano/akt1..5.md` (280 Abschnitte).
- `haupttrack-aleph.md` — ALEPH-Track (Sela Armitage, SSS),
  100 Abschnitte, Haupttext 20.049 Wörter.
  Quelle: `band5/manuskript-aleph/akt1..5.md` (280 Abschnitte).

Beide Dateien sind generiert (Quell-Hashes stehen im Kopf), Text und
Entscheidungszeilen wortgleich. Nicht von Hand pflegen; bei
Textänderungen neu extrahieren. Das Bau-Programm liest weiter die
Roman-Manuskripte direkt, nicht diese Extrakte.

## Spieler (vorbereitet, ohne Audio)

- `docs/hoerbuch5.html` (PanO), `docs/hoerbuch5-aleph.html` (ALEPH),
  erzeugt mit `baue_hoerbuch.py player --band band5` bzw.
  `--band band5-aleph`. 280 Abschnitte, Haupttrack 100, Auto-weiter,
  Text-mitlesen, Entscheidungen, Missions-Zwischenkapitel,
  Figuren-Chips (179 Figuren). Audio-Pfade
  `assets/audio/band5/` bzw. `assets/audio/band5-aleph/` sind noch
  leer; der Spieler meldet fehlende Dateien, statt zu raten.
- Missions-SVG: `docs/assets/mission{1..5}-band5-*.svg` (Kopien aus
  `missionsbuch-band5/svg/`).
- Abschnittsbilder (`band5-abschnitt-XXX.webp`,
  `band5-aleph-abschnitt-XXX.webp`) und Ambient-Loops
  (`ambient-band5-akt1..5.mp3`) gibt es noch nicht; der Spieler
  blendet fehlende Bilder aus, Musik bleibt aus.

## Sprecher (Vorschlag, nicht entschieden)

Gleiche Track-Stimmen wie Band 4 (Mara/Sela-Kontinuität):
PanO Piper `de_DE-eva_k-x_low`, ALEPH Piper `de_DE-pavoque-low`.
Erst Hörproben Abschnitt 1 je Track, dann entscheiden (HB45-02 im
Konzept). Audio entsteht lokal bei unclesrouge mit `build.bat`, nicht
bei Muse und nicht im Git (Cache, Modelle, `.venv-hoerbuch`).
