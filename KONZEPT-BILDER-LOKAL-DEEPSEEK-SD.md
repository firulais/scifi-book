# Konzept: Bilder lokal bauen — DeepSeek CLI → Stable Diffusion REST

Stand: 2026-12-31. Reihe: „Playable Books Human Sphere“ (unclesrouge).
Status: **Konzept, keine Umsetzung.** Erst offene Fragen (Abschnitt 12)
mit Rinaldo klären, dann Probe, dann Serie. Keine neue
Bilderproduktion ohne sein Wort.

## 1. Ziel und Anlass

Abschnittsbilder (Stimmungsbilder je Romanabschnitt) sollen künftig
auf Rinaldos eigenem Rechner entstehen statt über Muses Bildmodell,
weil Muses Token-/Credit-Budget begrenzt ist (Stand 2026-12-30,
22:40 Uhr: kein Abo, Gratis-Wochenlimit 100 % verbraucht, Reset
5. Jänner 09:42 CET, Zusatz-Tokens 99 % verbraucht, ca. 9,1 Mio.
übrig; Token-Kosten je Bild bei Muse nur geschätzt 5.000–15.000
Agenten-Overhead, Bildmodell getrennt und unbekannt).

Lokale Kette:

```text
Manuskript (.md) + Register + Charakterbuch
        │  Python-Skript liest je Abschnitt ein Eingabepaket
        ▼
DeepSeek CLI (lokal)  →  schreibt nur den Bild-Prompt als JSON
        │
        ▼
Python-Skript  →  Stable Diffusion REST-Service (lokal, GPU)
        │
        ▼
WebP-Datei + Register-Zeile  →  Prüfung  →  Upload ins Git (Bündel ≤ 40)
```

DeepSeek malt nichts. Stable Diffusion liest keinen Roman.
Das Python-Skript ist der einzige Kleber dazwischen und gehört
ins Git, damit Rinaldo lokal selbst bauen kann (`build.bat`-Prinzip).

## 2. Ausgangslage (belegt, 2026-12-30/31)

- Gegenseite Band 2 (Shindenbutai): **280/280** Bilder erzeugt und
  hochgeladen (`bilder/gegensseite-band2/abschnitt-NNN.webp`).
- Gegenseite Band 3 (Nomads): **247/280** erzeugt und hochgeladen
  (`bilder/gegensseite-band3/abschnitt-NNN.webp`),
  **offen: §248–280 = 33 Bilder** (Akt 5, Rest).
- Register: `bilder/REGISTER-GEGENSEITE-BAND2.md` und
  `bilder/REGISTER-GEGENSEITE-BAND3.md` (Status je Zeile:
  generiert/offen; Prompt je Zeile dokumentiert).
- Methode bisher: `bilder/METHODE-BILDER.md`.
- Upload-Regel: `KONZEPT-BILDER-UPLOAD.md` — Browser-Upload durch
  Haupt-Agent, höchstens 40 Dateien je Bündel, ein Commit je
  Bündel, Bilder nie als Base64-Text.
- Repo-/Pages-Größe: `KONZEPT-REPO-PAGES-GROESSE.md` (RG-01–RG-07);
  `docs/` lag schon über dem 1-GB-Pages-Limit. Quellbilder gehören
  nach `bilder/`, Web-Kopien verkleinert nach `docs/assets/img/`,
  nichts Großes nach `docs/` ohne Klärung.

Erster sinnvoller Einsatz der lokalen Kette ist die Probe an den
fehlenden 33 Bildern Band 3 §248–280 — aber erst nach Freigabe.

## 3. Begriffe

### 3.1 Abschnitt (Manuskripttext)

Ein nummerierter Romanabschnitt, z. B. §248: ca. 250 Wörter
Erzähltext in einer Akt-Datei (`band3/manuskript-nomads/akt5.md`,
Abschnitte 225–280), am Ende meist Wahlzeilen (`**[1]** … → 226`)
oder `[Weiter → NNN]`. Je Abschnitt genau **ein** Stimmungsbild.
Hub/Knoten-Abschnitte sind Start- und Sammelabschnitte je Akt
(Offsets 1, 7, 13, 19, 25, 31, 37, 43, 49, 55).

### 3.2 Prompt

Der kurze englische/deutsche Bildtext für Stable Diffusion:
wer, wo, was passiert, was auf dem Spiel steht, Wetter/Licht,
plus feste Stilzeile. Kein Romantext im Prompt, keine Dialoge,
keine Wahlzeilen, keine Erklärblöcke.

### 3.3 Register

Die `.md`-Tabelle je Band mit einer Zeile je Abschnitt:
Abschnitt, Akt, Hub, Figuren, Ort, Szene, Prompt, Datei, Status.
Das Register ist die Quelle der Wahrheit für „generiert/offen“;
Dateizahl wird gegen das Register geprüft, nie umgekehrt geraten.

## 4. Wie die bisherigen Prompts entstanden sind (ehrlich)

- **Kein Python-Promptgenerator.** Subagenten lasen je Akt das
  Manuskript und das Register, schrieben den Prompt je Abschnitt
  selbst und riefen Muses Bildmodell auf (höchstens 4 Bilder je
  Antwort, daher viele parallele Subagenten je Akt/Bündel).
- Prompt-Schema je Zeile: feste Stilzeile wörtlich
  „Farbige Anime-Sci-Fi-Illustration, saubere Linien, satte
  Fraktionsfarben, leuchtend und lebendig“, dann Fraktions-/Orts-
  zeile, dann bereinigter Szenenanfang aus dem Manuskript
  (Wahlzeilen und Erstvorkommen-Erklärungen entfernt, gekürzt),
  dann „Im Bild: Figuren (alle erwachsen), Ort, klare Handlung
  und Blickfang, Wetter/Licht zur Szene, keine Schrift, keine
  Logos, keine Markenzeichen, keine Sprechblasen, Papiere/
  Bildschirme leer oder nur abstrakte Linien.“
- Ausgabe: WebP 1600×768 nach `bilder/gegensseite-band{2,3}/`.
- Schwäche dieser Methode: teuer (Tokens), nicht lokal
  wiederholbar, Prompt-Qualität hängt am jeweiligen Subagenten.
  Genau das soll die lokale Kette ersetzen — mit demselben
  Register-Format, damit alte und neue Bilder vergleichbar bleiben.

## 5. Was DeepSeek CLI genau übergeben bekommt

Je Abschnitt **ein Eingabepaket** (eine Datei oder stdin), vom
Python-Skript zusammengestellt. DeepSeek bekommt nicht das ganze
Buch und nicht den Chat, nur dieses Paket:

1. **System-/Arbeitsanweisung** (fest, versioniert im Skript):
   Rolle „Bild-Prompt-Autor“, Ausgabe nur JSON (Abschnitt 6),
   keine neue Handlung erfinden, keine Dialoge zitieren.
2. **Abschnitt-Manuskripttext**: der bereinigte Erzähltext des
   einen Abschnitts (ohne Wahlzeilen, ohne `[Weiter …]`,
   ohne Erstvorkommen-Erklärblöcke), dazu Band, Akt-Titel,
   Abschnittsnummer, Hub ja/nein.
3. **Figuren des Abschnitts** aus Register/Charakterbuch:
   Name, Geschlecht, Alter (sichtbar), Fraktion, Kleidung/Rüstung
   und Zustand in diesem Abschnitt (lebend/tot, verwundet, zivil),
   Prompt-Profil-Kurzform. Verbindliche Festlegungen stehen
   ausdrücklich im Paket, z. B.: Selin Yilmaz ist eine Frau;
   Zhou Wei ist ein Mann; Sofia Andrade 60; Vivian Cross 50;
   Ithil erwachsen; Lina ab Band 4 Akt 3 nie lebend.
4. **Ort und Fraktionsfarben**: z. B. Nomads-Schiff La Vuelta,
   Bakunin Schwarz/Weiß/Rot, Corregidor Orange/Grau,
   Tunguska Dunkel, warmes Bordlicht.
5. **Feste Stilzeile wörtlich** (siehe Abschnitt 4) und
   **Negativregeln**: nur Erwachsene (Aliens erwachsen, Dronen
   als Maschine), keine Schrift/Logos/Markenzeichen/Sprechblasen,
   keine Pseudo-Schriftzeichen, Papiere/Bildschirme leer oder
   abstrakte Linien, Kinder nur als Gegenstand angedeutet,
   Verstorbene nicht lebend, kein Gore, Figuren nicht an den
   Beinen abschneiden, Köpfe ganz im Bild, kein buntes Tuch in
   Maras Hand (Band-4-Korrektur), Lina immer deutlich erwachsen.
6. **Ausgabeformat und Dateiname**: JSON-Schema (Abschnitt 6),
   Zielpfad `bilder/gegensseite-band3/abschnitt-248.webp`,
   Zielgröße 1600×768, Seed-Vorgabe oder „Seed wählen und melden“.
7. **Optional Referenzhinweis**: welche Referenzbilder es zu den
   Figuren gibt (Pfade aus `bilder/REFERENZEN-BAND45.md` bzw.
   Charakterbuch). DeepSeek sieht die Bilder nicht; der Hinweis
   dient nur dem Python-Skript für Abschnitt 8.3.

Beispiel-Eingabepaket (gekürzt, §248 Band 3):

```json
{
  "band": 3, "akt": 5, "akt_titel": "293 Punkte",
  "abschnitt": 248, "hub": false,
  "manuskript": "Pablo Reyes trug Sibila … (bereinigter Text)",
  "figuren": [
    {"name": "Pablo Reyes", "geschlecht": "Mann", "erwachsen": true,
     "fraktion": "Nomads/Corregidor", "zustand": "zivil, an Bord"},
    {"name": "Inés Duarte", "geschlecht": "Frau", "erwachsen": true,
     "fraktion": "Nomads", "zustand": "zivil, an Bord"}
  ],
  "ort": "La Vuelta, Korridor/Messe",
  "fraktionsfarben": "Bakunin Schwarz/Weiß/Rot, Corregidor Orange/Grau",
  "stilzeile": "Farbige Anime-Sci-Fi-Illustration, saubere Linien, satte Fraktionsfarben, leuchtend und lebendig",
  "negativregeln": ["keine Schrift", "keine Logos", "nur Erwachsene"],
  "datei": "bilder/gegensseite-band3/abschnitt-248.webp",
  "groesse": [1600, 768]
}
```

## 6. Was DeepSeek CLI zurückgibt

Nur ein JSON-Objekt, kein Fließtext davor/danach (Skript bricht
sonst ab und meldet den Abschnitt als fehlerhaft):

```json
{
  "abschnitt": 248,
  "figuren_im_bild": ["Pablo Reyes", "Inés Duarte"],
  "ort": "Korridor der La Vuelta, warmes Bordlicht",
  "handlung": "ein Verb, ein Moment, aus dem Manuskript",
  "muss_sichtbar_sein": "ein Gegenstand, z. B. Stoffkatze",
  "wetter_licht": "Bordlicht, Abend",
  "prompt": "Farbige Anime-Sci-Fi-Illustration, … (vollständig)",
  "negative_prompt": "text, logo, watermark, speech bubble, child, gore, cropped legs, …",
  "seed": 248031,
  "datei": "bilder/gegensseite-band3/abschnitt-248.webp"
}
```

Regeln: Prompt kurz (wer/wo/was/Wetter-Licht/Blickfang), keine
Ausrüstungslisten, Stilzeile wörtlich am Anfang, Alters-/
Geschlechtsangaben im Prompt wiederholen (das Bildmodell kennt
das Charakterbuch nicht), nichts erfinden, was dem Manuskript
widerspricht. Das Skript prüft JSON, Stilzeile, Dateiname und
schreibt den Prompt ins Register, **bevor** ein Bild entsteht.

## 7. Python-Skript (Orchestrator)

Ein Skript im Git, z. B. `tools/bilder_lokal.py`, dazu
`build_bilder.bat` für Windows. Aufgaben:

1. Register lesen, offene Abschnitte (`Status: offen`) sammeln;
   Bereich per Argument einschränken (`--band 3 --von 248 --bis 280`).
2. Manuskript-Akt-Datei parsen (`## NNN`-Überschriften),
   Wahlzeilen/Erklärblöcke entfernen, Eingabepaket bauen.
3. DeepSeek CLI je Abschnitt aufrufen (Befehl/Modell aus
   Konfig-Datei, nicht hartcodiert; kein Schlüssel im Git).
4. JSON validieren; bei Fehler Abschnitt überspringen und melden,
   nicht raten, nicht endlos wiederholen (max. 1 Wiederholung).
5. Stable Diffusion REST aufrufen (Abschnitt 8), Bild als WebP
   1600×768 unter dem Register-Dateinamen speichern; vorhandene
   Dateien nie überschreiben ohne `--force`.
6. Register-Zeile aktualisieren: Prompt, Seed, Modellname,
   Status `generiert <Datum> (lokal)`; Restfehler ehrlich notieren.
7. Laufbericht: erzeugt/übersprungen/fehlerhaft mit Zahlen.
   Kein Upload, kein Commit aus dem Skript — das bleibt getrennt
   (Abschnitt 10).
8. `--probe N`: nur N Bilder, danach Stopp zur Abnahme.

Voraussetzungen auf Rinaldos Rechner (vor Umsetzung zu klären):
Grafikkarte und VRAM, Windows/Linux, DeepSeek CLI installiert und
angemeldet, Stable-Diffusion-Service läuft lokal, Python vorhanden.
Ohne diese Angaben keine Modell-/Parameter-Zusage.

## 8. Stable Diffusion REST-Service

### 8.1 Variante A: AUTOMATIC1111 / Forge (`--api`)

Endpunkt lokal, z. B. `http://127.0.0.1:7860/sdapi/v1/txt2img`:

```json
{
  "prompt": "<aus DeepSeek-JSON>",
  "negative_prompt": "<aus DeepSeek-JSON>",
  "width": 1600, "height": 768,
  "steps": 30, "cfg_scale": 7,
  "sampler_name": "DPM++ 2M Karras",
  "seed": 248031, "batch_size": 1
}
```

Antwort: Base64-PNG in `images[0]`; Skript wandelt nach WebP.
Parameter sind Startwerte für die Probe, keine Freigabe.

### 8.2 Variante B: ComfyUI

Endpunkt `http://127.0.0.1:8188/prompt` mit Workflow-JSON
(Checkpoint, CLIP-Text, KSampler, VAE-Decode, SaveImage).
Workflow-Datei gehört ins Git (`tools/comfy-workflow.json`),
damit der Bau wiederholbar ist. ComfyUI ist flexibler
(IP-Adapter/ControlNet), aber mehr Einrichtungsarbeit.

### 8.3 Referenzbilder / Identität

Stable Diffusion kennt Mara, Selin, Ithil usw. nicht.
Ohne Zusatzverfahren wechselt das Gesicht je Abschnitt.
Mögliche Stufen, in dieser Reihenfolge prüfen:

1. Nur Prompt-Profil (Aussehen/Kleidung/Farben fest im Prompt) —
   einfachste Probe, Identität nur ungefähr.
2. img2img mit Referenzblatt als Startbild (niedrige Denoising-
   Stärke) — Pose folgt der Referenz, Szene leidet.
3. IP-Adapter / InstantID / LoRA je Hauptfigur — beste Identität,
   aber Trainings-/Einrichtungsaufwand je Figur.

Welche Stufe nötig ist, entscheidet die Probe (Abschnitt 11),
nicht das Konzept. Buchvorlagen-Regel bleibt: Referenz nur für
Identität, Buchabbildungen nur für Welt/Ausrüstung, nichts
nachmalen, keine offiziellen Figuren/Logos/Schrift, Buchseiten
nie ins Git.

### 8.4 Modellwahl

Anime-/Illustrations-Checkpoint passend zur Stilzeile, Lizenz
des Modells vor Einsatz prüfen (Fan-Projekt, gratis,
nicht-kommerziell, klar inoffiziell). Modellname und Version
ins Register, sonst ist kein Bild reproduzierbar. Kein Modell
aus dem Gedächtnis behaupten; Rinaldo nennt, was lokal liegt,
oder wir wählen gemeinsam nach VRAM.

## 9. Prüfung und Abnahme

1. Jedes Bild selbst ansehen, nicht nur Dateiexistenz:
   Ort? Personen, Geschlecht, Alter sichtbar richtig?
   Kleidung/Zustand zum Abschnitt? Keine Tote lebend?
   Passiert, was im Text passiert? Köpfe ganz im Bild,
   Beine nicht abgeschnitten? Keine Schrift/Logos/Pseudo-Zeichen?
   Ein Nein heißt neu erzeugen (neuer Seed) oder verwerfen.
2. Drei Varianten nur bei Probe/Problemfällen, nicht als Serie;
   Nachbessern nur ein Punkt („alles andere bleibt genau so“)
   gilt für Edit-Verfahren, bei SD heißt es: ein Parameter/
   eine Prompt-Stelle ändern, Seed festhalten.
3. Kontaktbogen je Akt/Bündel mit Nummern an Rinaldo,
   Abnahme abwarten, bevor hochgeladen wird.
4. Restfehler ins Register, nicht schönreden. „Erzeugt“ ist
   nicht „geprüft“ und nicht „druckreif“.

## 10. Upload und Git

- Quelle, Register und Ergebnis zusammen: Prompt/Seed/Modell
  stehen im Register, Bilder unter `bilder/gegensseite-bandN/`.
- Upload wie bisher: Haupt-Agent per GitHub-Browser-Upload,
  Bündel höchstens 40 Dateien, ein Commit je Bündel,
  Dateizahl gegen Register prüfen, nie Base64-Text,
  `git pull --rebase` vorher, kein Force-Push.
  Alternativ lädt Rinaldo selbst per echtem `git push` hoch.
- Web-Kopien (verkleinert) erst nach Abnahme und nur mit Blick
  auf die Pages-Größe (RG-01–RG-07) nach `docs/assets/img/`,
  Galerie nie von Hand ändern (`MUSE-GALERIE.md`).
- Keine Schlüssel, keine lokalen Pfade mit Benutzernamen,
  keine Modell-Dateien ins Git.

## 11. Probe vor Serie (Pflicht)

1. Probe: 3 Bilder aus Band 3 §248–280 (Anfang/Mitte/Ende),
   mit Kontaktbogen an Rinaldo.
2. Kriterien: Stilzeile erkennbar, Figuren erwachsen und
   richtiges Geschlecht/Alter, Ort/Handlung zum Abschnitt,
   keine Schrift/Logos, Köpfe/Beine vollständig.
3. Erst nach Abnahme: restliche 30 Bilder §248–280,
   dann Register schließen (Band 3 280/280).
4. Scheitert die Probe an Identität/Stil: Stufe in 8.3 wechseln
   oder Modell wechseln — nicht einfach 33 Bilder durchziehen.

## 12. Offene Fragen an Rinaldo

- OF-LB-01: Grafikkarte und VRAM? Windows oder Linux?
- OF-LB-02: DeepSeek CLI schon installiert? Welches Modell,
  lokaler Lauf oder API mit Schlüssel (Kosten)?
- OF-LB-03: Stable Diffusion schon vorhanden — AUTOMATIC1111/
  Forge oder ComfyUI? Welcher Checkpoint liegt lokal?
- OF-LB-04: Probe an Band 3 §248–280 zuerst, oder anderer Band?
- OF-LB-05: Identität Stufe 1 (nur Prompt) für Probe genug,
  oder gleich IP-Adapter/LoRA einplanen?
- OF-LB-06: Upload danach durch Muse (Browser, ≤40) oder
  durch Rinaldo per `git push`?

## 13. Aufgabenliste

Erstellt 2026-12-31. Status je Aufgabe offen, bis Rinaldo
die offenen Fragen beantwortet und die Probe freigibt.

| Code | Aufgabe | Status | Abnahme |
|---|---|---|---|
| LB-01 | Hardware/Software klären (OF-LB-01–03) | offen | Angaben im Konzept ergänzt |
| LB-02 | `tools/bilder_lokal.py` + `build_bilder.bat` schreiben | offen | Trockenlauf ohne Bild: Pakete + JSON gültig |
| LB-03 | DeepSeek-Prompt-Vorlage versionieren | offen | 3 Beispiel-JSONs geprüft |
| LB-04 | SD-REST-Anbindung (A1111 oder ComfyUI) | offen | 1 Testbild lokal als WebP |
| LB-05 | Probe 3 Bilder Band 3 §248–280 + Kontaktbogen | offen | Rinaldos Abnahme |
| LB-06 | Restliche 30 Bilder, Register schließen | offen | Band 3 280/280, Dateizahl = Register |
| LB-07 | Upload Bündel ≤ 40, Commits, Zug an Claude | offen | Remote-Dateizahl geprüft |
| LB-08 | Methode in `bilder/METHODE-BILDER.md` nachtragen | offen | Reproduzierbar ohne Muse |

## 14. Kosten und Grenzen, ehrlich

- Lokal: Strom und Zeit auf Rinaldos Rechner, keine Muse-
  Tokens je Bild; DeepSeek-API-Kosten nur, falls kein lokaler
  Lauf (OF-LB-02). SD-Geschwindigkeit hängt an GPU/VRAM und
  Bildgröße; keine Zeitprognose ohne Probe.
- Qualität/Identität lokaler Modelle ist nicht mit Muses
  Bildmodell gleichzusetzen; die Probe entscheidet.
- Kein Testspiel, keine Balance-Aussage durch Bilder.
- Bilder sind Fan-Arbeit: gratis, nicht-kommerziell, inoffiziell,
  eigene Prompts, keine offiziellen Artworks/Logos/Regeltexte.
