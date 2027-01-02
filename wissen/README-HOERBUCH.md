# Hörbuch lokal bauen — Open or Burn, Band 1

Alles läuft auf deinem Rechner. Muse produziert kein Audio.

## Start

1. ZIP entpacken, Ordner öffnen.
2. `build_hoerbuch.bat` doppelklicken.
   - Beim ersten Start legt sie `.venv-hoerbuch` an und installiert
     `edge-tts`, `piper-tts`, `mutagen`.
   - Fehlt Python oder ffmpeg, sagt sie genau, was zu tun ist
     (`winget install Python.Python.3.12`, `winget install Gyan.FFmpeg`).
3. Menüpunkt **1 Prüfen**: Manuskript, Haupttrack und Zahlen kontrollieren.
4. Menüpunkt **2 Stimmproben**: Abschnitt 1 mit sechs Stimmen
   (Edge: Katja DE, Ingrid AT, Conrad DE; Piper offline: kerstin, ramona,
   thorsten). Proben liegen danach in `hoerbuch/proben/`.
5. Gewählte Engine und Stimme in `tools/hoerbuch/einstellungen.json` eintragen.
   Voreingestellt: `edge` mit `de-DE-KatjaNeural` (Richtung Probe 3,
   Frau Deutschland warm).
6. Menüpunkt **3 Phase 1**: produziert nur die 100 Default-Abschnitte des
   Haupttracks (je Akt 20, etwa 2,7 Stunden), setzt Tracks, lineare
   Akt-Dateien, M4B, Playlist und Spieler zusammen.
7. `start_player.bat` doppelklicken: Spieler öffnet sich im Browser
   (`http://localhost:8765/hoerbuch.html`).
8. Später Menüpunkt **4 Phase 2**: die übrigen 180 Abschnitte,
   danach ist die spielbare Fassung 280/280 vollständig.

Abbruch ist jederzeit möglich: Fertige Abschnitte liegen im Cache
(`hoerbuch/cache/`) und werden beim nächsten Lauf übersprungen.
Geänderte Abschnitte oder Aussprache-Einträge erzeugen nur die
betroffenen Stücke neu.

## Was entsteht

- `hoerbuch/spielbar/akt1..5/abschnitt-XXX.mp3` — 280 Tracks,
  Haupttext plus Entscheidungs-Outro.
- `hoerbuch/linear/akt1..5-*.mp3` — lineare Fassung aus dem Default-Pfad,
  dazu `open-or-burn.m4b` mit Kapitelmarken und
  `haupttrack-auto-weiter.m3u`.
- `docs/hoerbuch.html` — Spieler mit Auto-weiter-Schalter,
  Textfeld „Text mitlesen“, Feld „Auswirkungen für die Mission“,
  Zwischenkapitel Missionen zwischen den Akten, Figuren in diesem
  Abschnitt mit Bildern und Figurenkarten, Figurenliste aller 46.
- `docs/assets/audio/` — Audiodateien für den Spieler
  (Tracks, Haupttexte für Auto weiter, Missions-Briefings).

## Spieler

- **Auto weiter an:** Haupttrack läuft per Default (erste Entscheidung
  je Abschnitt) ohne Unterbrechung bis zu Ende, 100 Abschnitte bis 280,
  Entscheidungs-Outros übersprungen. Zwischen den Akten kommt das
  Zwischenkapitel Mission mit Briefing, Karte und Auswirkungen.
- **Auto weiter aus:** Stopp nach jedem Abschnitt, du entscheidest
  per Antippen, wie im Buch.
- Abbiegen geht immer; danach folgt wieder der Default.
- Position, Auto-Stellung, Tempo und offene Felder merkt sich der Browser.

## Engines ehrlich

- `edge` (edge-tts): beste Klangqualität, Stimme kommt online von
  Microsofts Edge-Vorlesedienst, Internet nötig, kein offizieller Dienst
  für diesen Zweck. Für den eigenen Hörgenuss fein; ob die Audios
  öffentlich auf die HTML-Seite dürfen, ist eine eigene Entscheidung.
- `piper` (piper-tts): echt offline auf der CPU, Modell wird einmal
  heruntergeladen (etwa 60 MB je Stimme, `hoerbuch/modelle/`),
  Klang schwächer, keine österreichische Stimme.

## Aussprache

`tools/hoerbuch/aussprache.json`: links Name wie im Roman, rechts wie
die Stimme ihn sprechen soll. Nach den Proben anpassen, zum Beispiel
Acontecimento, Shasvastii, Sshae, Comlog.

## Dateien

- `tools/hoerbuch/baue_hoerbuch.py` — Bau-Programm
  (`check|probe|phase1|phase2|alles|assemble|player`).
- `tools/hoerbuch/spieler-vorlage.html` — Vorlage des Spielers.
- `tools/hoerbuch/figuren.json` — 46 Figuren mit Texten und Bildpfaden,
  gleiche Daten wie die Charaktere-Seite.
- `band1/manuskript/akt1..5.md` — Manuskript, dieselben Dateien wie Buch
  und HTML-Seite.
- `KONZEPT-HOERBUCH.md` — Konzept mit allen Entscheidungen.

Audiodateien, Cache, Modelle und `.venv-hoerbuch` gehören nicht ins Git
(siehe `.gitignore`). Veröffentlichung nur auf unclesrouges Wort.

## Google-Stimmen (Chirp 3 HD) zur Probe

1. In der Google Cloud Console ein Projekt mit Abrechnung anlegen, „Cloud Text-to-Speech API“ einschalten, einen API-Schlüssel erzeugen und auf diese API beschränken.
2. Den Schlüssel in `tools/hoerbuch/google-key.txt` speichern. Die Datei wird nicht ins Git übernommen. Den Schlüssel nirgends sonst hineinschreiben.
3. `build_hoerbuch.bat probe` erzeugt Abschnitt 1 mit allen Stimmen in `hoerbuch/…/proben`.

Ohne Schlüssel schlagen nur die Google-Proben fehl, die anderen laufen durch.


## Ton-Repos (seit 02.01.2027)

Die Webseite holt den Ton aus `scifi-audio-1` bis `-5`. Nach dem Bauen neuer Hörbücher:
`python tools/ton_hochladen.py --push`. Die Ton-Repos liegen neben dem Ordner von `scifi-book`.
