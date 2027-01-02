# Open or Burn — Band 1

Sci-Fi-/Infinity-Fan-Reihe, gratis, nicht-kommerziell, klar inoffiziell.
Autor: **unclesrouge**. Eigener Text, eigene Figuren, eigene Bilder.
Keine offiziellen Logos, Artworks oder Regeltexte.

Live-Seite: https://firulais.github.io/scifi-book/

## Lokal bauen

`build_…` baut nur, `publish_…` stellt online, `new_…` legt Neues an, `start_…` startet.

| Datei | Was sie tut |
|---|---|
| `publish_all.bat` | alle PDFs und Webseite bauen und online stellen |
| `publish_web.bat` | Webseite bauen und online stellen |
| `build_web.bat` | nur Webseite bauen |
| `build_pdf.bat` | nur PDFs und Webseite bauen |
| `build_karten.bat` | Spielkarten bauen |
| `new_karte.bat` | eine Spielkarte anlegen |
| `new_karte_alle.bat` | alle Spielkarten anlegen |
| `build_hoerbuch.bat` | Hörbuch-Menü, auch direkt: `build_hoerbuch.bat check` |
| `build_hoerbuch_alle.bat` | alle Hörbücher, Nachtlauf, pusht selbst |
| `start_player.bat` | Hörbuch lokal anhören |
| `build_release.bat` | ZIP-Paket unter `release/`, kein Upload |

Beim ersten Build legt `build_hoerbuch.bat` die Python-Umgebung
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
