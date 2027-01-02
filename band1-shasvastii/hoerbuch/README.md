# Hörbuch-Daten — Band 1, Shasvastii-Track

Manuskript-Kopie des Shasvastii-Tracks (`manuskript/akt1..5.md`, 280 Abschnitte,
5 Akte à 56). Quelle bleibt `band1-shasvastii/manuskript/`; diese Kopie wird vom
Bau-Programm `band1-shasvastii/baue_shasvastii.py` bei jedem Lauf erneuert.

## Zwei Haupttracks

Band 1 hat zwei gleichwertige Tracks mit je eigenem Haupttrack (Default-Pfad,
erste Entscheidung je Abschnitt, 100 Abschnitte):

- **PanO-Track** (Mara Voss): `band1/manuskript/akt1..5.md`, Haupttrack 100.
- **Shasvastii-Track** (Sshae, Vorn, Ithil, Othae): diese Kopie, Haupttrack 100.

Der Spieler wählt eine Seite; Auto-weiter folgt dem Haupttrack der gewählten
Seite, die Mission nach jedem Akt ist das gemeinsame Zwischenkapitel.
Gehört zählt je Track getrennt als gelesen (Speicher `band1` bzw.
`band1-shasvastii`, wie der Gelesen-Marker der HTML-Seiten).

## Lokaler Build

Audio entsteht lokal bei unclesrouge, nicht bei Muse und nicht im Git:

- Engine: **Piper** (offline), Stimme **Thorsten** (`de_DE-thorsten-medium`),
  wie in `hoerbuch-build/tools/hoerbuch/einstellungen.json` eingestellt —
  für beide Tracks dieselbe Stimme.
- Bitrate: **32 kbit/s** (Mono, 24 kHz), wie der bestehende Hörbuch-Build
  (`hoerbuch-build/tools/hoerbuch/baue_hoerbuch.py`, `-b:a 32k`).
- Phase 1: nur die 100 Haupttrack-Abschnitte je Track; Phase 2: die übrigen
  180 Abschnitte je Track, danach 280/280 spielbar.
- Start wie bisher über `hoerbuch-build/build-hoerbuch.bat`
  (Menü: Prüfen, Stimmproben, Phase 1, Phase 2); der Shasvastii-Track nutzt
  dieselben Werkzeuge mit dieser Manuskript-Kopie als Eingabe.
- Aussprache-Namen (Sshae, Ithil, Othae, Shasvastii, Acontecimento) stehen in
  `hoerbuch-build/tools/hoerbuch/aussprache.json` und gelten für beide Tracks.

Audiodateien, Cache und Modelle gehören nicht ins Git. Veröffentlichung nur
auf unclesrouges Wort.
