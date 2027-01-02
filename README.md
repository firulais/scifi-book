# Open or Burn — Band 1

Sci-Fi-/Infinity-Fan-Reihe, gratis, nicht-kommerziell, klar inoffiziell.
Autor: **unclesrouge**. Eigener Text, eigene Figuren, eigene Bilder.
Keine offiziellen Logos, Artworks oder Regeltexte.

Live-Seite: https://firulais.github.io/scifi-book/

## Lokal bauen

- `build_web.bat` — Stand holen und Webseite bauen (veröffentlicht nichts).
- `publish_all.bat` — bauen, `docs/` und `bilder/` committen, pushen (= online).
- `build_all_pdf.bat` — alle PDFs bauen (veröffentlicht nichts).
- `publish_all_web_and_pdf.bat` — PDFs und Webseite bauen und online stellen.

Repository klonen, dann im Wurzelverzeichnis:

- `build.bat` — Menü: Prüfen, Stimmproben, Phase 1 Haupttrack
  (100 Default-Abschnitte), Phase 2 Rest (180), Alles (280),
  Zusammensetzen, Spieler-Seite bauen, Release-Paket.
  Direktaufruf geht auch: `build.bat check`, `build.bat phase1` usw.
- `build-hoerbuch.bat` — Alias auf `build.bat`.
- `start-player.bat` — Hörbuch-Spieler lokal im Browser
  (`http://localhost:8765/hoerbuch.html`).
- `release.bat [Version]` — erstellt lokal ein Release-Paket unter
  `release/` als ZIP mit HTML-Seiten, Spieler, Audiodateien falls
  produziert, Anleitung und SHA-256-Prüfsummen. Kein Upload.

Beim ersten Build legt `build.bat` die Python-Umgebung
`.venv-hoerbuch` an und installiert `edge-tts` und `piper-tts`.
Voraussetzungen: Python 3.12 und ffmpeg, die Datei sagt bei Fehlen
genau, was zu tun ist.

Details: `README-HOERBUCH.md`, Konzept: `KONZEPT-HOERBUCH.md`.

## Inhalt

- `band1/manuskript/akt1..5.md` — Roman, 280 Abschnitte, 5 Akte.
  Dieselben Dateien wie Buch und HTML-Seite.
- `missionsbuch/MISSIONSBUCH.md` — 5 spielbare Missionen.
- `tools/hoerbuch/` — Hörbuch-Bau-Programm, Spieler-Vorlage,
  Einstellungen, Aussprache-Liste, Figuren-Daten der 46 Charaktere.
- `docs/` — HTML-Seite für GitHub Pages: Start, Roman, Missionen,
  Charaktere, Hörbuch-Spieler (`hoerbuch.html`).
- `KONZEPT-HOERBUCH.md` — Hörbuch-Konzept mit allen Entscheidungen.

Nicht im Repository: Audiodateien, Cache, Piper-Modelle,
Python-Umgebung, Release-ZIPs und die lokalen Recherche-Quellen.
