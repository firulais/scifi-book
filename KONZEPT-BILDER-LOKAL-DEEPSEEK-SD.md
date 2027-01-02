# Konzept: Bilder bauen — DeepSeek CLI → Stable Diffusion lokal oder Civitai

Stand: 2026-12-31. Reihe: „Playable Books Human Sphere“ (unclesrouge).
Status: **Konzept, keine Umsetzung.** Erst offene Fragen (Abschnitt 12)
mit unclesrouge klären, dann Probe, dann Serie. Keine neue
Bilderproduktion ohne sein Wort.

## 1. Ziel und Anlass

Abschnittsbilder (Stimmungsbilder je Romanabschnitt) sollen künftig
auf unclesrouges eigenem Rechner entstehen statt über Muses Bildmodell,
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
ins Git, damit unclesrouge lokal selbst bauen kann (`build.bat`-Prinzip).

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
   **Negativregeln**: Kinder, die im Text vorkommen, dürfen ins Bild, altersgerecht als Kinder; alle anderen Figuren erwachsen (Aliens erwachsen, Dronen als Maschine), keine Schrift/Logos/Markenzeichen/Sprechblasen,
   keine Pseudo-Schriftzeichen, Papiere/Bildschirme leer oder
   abstrakte Linien,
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
  "negativregeln": ["keine Schrift", "keine Logos", "Kinder altersgerecht, andere erwachsen"],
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
  "negative_prompt": "text, logo, watermark, speech bubble, gore, cropped legs, …",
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

Voraussetzungen auf unclesrouges Rechner (vor Umsetzung zu klären):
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
aus dem Gedächtnis behaupten; unclesrouge nennt, was lokal liegt,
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
3. Kontaktbogen je Akt/Bündel mit Nummern an unclesrouge,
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
  Alternativ lädt unclesrouge selbst per echtem `git push` hoch.
- Web-Kopien (verkleinert) erst nach Abnahme und nur mit Blick
  auf die Pages-Größe (RG-01–RG-07) nach `docs/assets/img/`,
  Galerie nie von Hand ändern (`MUSE-GALERIE.md`).
- Keine Schlüssel, keine lokalen Pfade mit Benutzernamen,
  keine Modell-Dateien ins Git.

## 11. Probe vor Serie (Pflicht)

1. Probe: 3 Bilder aus Band 3 §248–280 (Anfang/Mitte/Ende),
   mit Kontaktbogen an unclesrouge.
2. Kriterien: Stilzeile erkennbar, Figuren erwachsen und
   richtiges Geschlecht/Alter, Ort/Handlung zum Abschnitt,
   keine Schrift/Logos, Köpfe/Beine vollständig.
3. Erst nach Abnahme: restliche 30 Bilder §248–280,
   dann Register schließen (Band 3 280/280).
4. Scheitert die Probe an Identität/Stil: Stufe in 8.3 wechseln
   oder Modell wechseln — nicht einfach 33 Bilder durchziehen.

## 12. Offene Fragen an unclesrouge

- OF-LB-01: Grafikkarte und VRAM? Windows oder Linux?
- OF-LB-02: DeepSeek CLI schon installiert? Welches Modell,
  lokaler Lauf oder API mit Schlüssel (Kosten)?
- OF-LB-03: Stable Diffusion schon vorhanden — AUTOMATIC1111/
  Forge oder ComfyUI? Welcher Checkpoint liegt lokal?
- OF-LB-04: Probe an Band 3 §248–280 zuerst, oder anderer Band?
- OF-LB-05: Identität Stufe 1 (nur Prompt) für Probe genug,
  oder gleich IP-Adapter/LoRA einplanen?
- OF-LB-06: Upload danach durch Muse (Browser, ≤40) oder
  durch unclesrouge per `git push`?

## 13. Aufgabenliste

> Abgelöst durch die Aufgabenliste in Abschnitt 18.3 (31.12.).

Erstellt 2026-12-31. Status je Aufgabe offen, bis unclesrouge
die offenen Fragen beantwortet und die Probe freigibt.

| Code | Aufgabe | Status | Abnahme |
|---|---|---|---|
| LB-01 | Hardware/Software klären (OF-LB-01–03) | offen | Angaben im Konzept ergänzt |
| LB-02 | `tools/bilder_lokal.py` + `build_bilder.bat` schreiben | offen | Trockenlauf ohne Bild: Pakete + JSON gültig |
| LB-03 | DeepSeek-Prompt-Vorlage versionieren | offen | 3 Beispiel-JSONs geprüft |
| LB-04 | SD-REST-Anbindung (A1111 oder ComfyUI) | offen | 1 Testbild lokal als WebP |
| LB-05 | Probe 3 Bilder Band 3 §248–280 + Kontaktbogen | offen | unclesrouges Abnahme |
| LB-06 | Restliche 30 Bilder, Register schließen | offen | Band 3 280/280, Dateizahl = Register |
| LB-07 | Upload Bündel ≤ 40, Commits, Zug an Claude | offen | Remote-Dateizahl geprüft |
| LB-08 | Methode in `bilder/METHODE-BILDER.md` nachtragen | offen | Reproduzierbar ohne Muse |

## 14. Kosten und Grenzen, ehrlich

- Lokal: Strom und Zeit auf unclesrouges Rechner, keine Muse-
  Tokens je Bild; DeepSeek-API-Kosten nur, falls kein lokaler
  Lauf (OF-LB-02). SD-Geschwindigkeit hängt an GPU/VRAM und
  Bildgröße; keine Zeitprognose ohne Probe.
- Qualität/Identität lokaler Modelle ist nicht mit Muses
  Bildmodell gleichzusetzen; die Probe entscheidet.
- Kein Testspiel, keine Balance-Aussage durch Bilder.
- Bilder sind Fan-Arbeit: gratis, nicht-kommerziell, inoffiziell,
  eigene Prompts, keine offiziellen Artworks/Logos/Regeltexte.

## 15. Variante C: Civitai („Club“) statt lokalem Stable Diffusion

Ergänzt 2026-12-31 auf unclesrouges Wunsch. Gemeint ist: keine eigene
GPU, kein lokaler Stable-Diffusion-Service. DeepSeek CLI schreibt
weiter nur den Prompt (Abschnitte 5–6 unverändert), das Python-Skript
schickt ihn an Civitais Cloud-Generator und lädt das Ergebnis herunter.
Register, Prüfung, Upload und Probe-Pflicht bleiben gleich.

```text
Manuskript + Register → Python → DeepSeek CLI → Prompt-JSON
        → Python → Civitai (CLI/API, Buzz) → Bild herunterladen
        → WebP 1600×768 → Register → Prüfung → Upload ≤ 40
```

### 15.1 Was „Club“ hier heißt: Konto, Mitgliedschaft, Buzz

- Civitai ist Plattform für Community-Modelle/LoRAs plus
  Online-Generator. Generieren kostet **Buzz** (Civitai-Guthaben),
  auch ohne Mitgliedschaft; ein kostenloses Konto kann generieren.
- Mitgliedschaft („Club“, Stand der Civitai-Hilfe Nov. 2026, vor
  Kauf auf civitai.com/pricing prüfen): Bronze 10 US$/Monat =
  10.000 Green Buzz/Monat, Silver 25 US$ = 25.000, Gold 50 US$ =
  50.000; dazu Bonus auf Buzz-Käufe, mehr Bilder je Job
  (8/10/12), private Modelle, Priorität. Mitgliedschaft ist
  optional; Buzz kann auch einzeln gekauft werden.
- Buzz-Farben beachten: Green Buzz für civitai.com (PG/PG-13),
  Blue Buzz gratis verdient, Yellow Buzz für civitai.red
  (unbeschränkt). Für unsere Bilder (erwachsen, aber kein
  expliziter Inhalt, 18+ nur wegen Gewalt/Themen) ist
  civitai.com mit Green/Blue Buzz der vorgesehene Weg;
  civitai.red nur, wenn der Generator auf .com eine Szene
  ablehnt — dann erst unclesrouge fragen, nicht automatisch wechseln.
- **Kosten je Bild sind nicht fest**: Sie hängen von Modell,
  Schritten, Größe und Zusatz-LoRAs/Lizenzgebühren ab. Vor jeder
  Serie erst Kostenschätzung holen (15.3), nie aus dem Gedächtnis
  mit „x Bilder für y Buzz“ rechnen. Beispiel aus Civitai-Doku:
  manche gehosteten Modelle kosten pauschal je Bild (z. B. 65 Buzz),
  klassische SDXL-Checkpoints liegen anders. Die Probe misst den
  echten Preis je Bild für unser gewähltes Modell.
- Buzz ist nicht rückerstattbar und eine abgeschickte Generierung
  wird beim Annehmen belastet; Abbruch holt nichts sicher zurück.
  Deshalb: erst `--dry-run`/Kostenschätzung, dann ein Bild,
  dann Serie. Budgetgrenze je Lauf im Skript (15.3).

### 15.2 Zwei technische Wege

**Weg C1: Civitai CLI (einfachster Start).**
`civitai generate "<prompt>"` erzeugt ein Bild auf Civitais
Generator. Wichtig aus der Civitai-Doku:

- `--dry-run` schätzt die Kosten und gibt nichts aus.
- `--max-cost <Buzz>` verweigert lokal, wenn die Schätzung darüber
  liegt. Das ist **keine serverseitige Obergrenze**: Die echte
  Belastung kann über der Schätzung liegen.
- Anmeldung braucht die AI-Services-Berechtigung: persönlicher
  API-Schlüssel (`civitai login --token <key>`) oder Browser-Login
  mit `civitai login --scopes generate`. Standard-Login ohne
  Scopes wird für Generierung abgelehnt.
- Schlüssel nie ins Git, nie in den Chat; nur lokal in der
  Civitai-CLI-Konfiguration / Umgebungsvariable auf unclesrouges Rechner.

**Weg C2: Civitai Orchestration API (für das Python-Skript).**
`POST https://orchestration.civitai.com/v2/consumer/workflows`
mit `Authorization: Bearer <Token>`, Workflow-JSON mit Modell,
Prompt, Negative Prompt, Größe, Seed, LoRAs. Antwort enthält
Workflow-ID und Bild-URLs; die URLs sind signiert und laufen ab —
Skript lädt sofort herunter, wandelt nach WebP 1600×768 und
speichert unter dem Register-Dateinamen. Kostenvorschau über den
`whatif`-Parameter, wo das gewählte Rezept ihn unterstützt.

Empfehlung: Probe mit C1 von Hand (3 Bilder, Kosten sehen),
Serie erst mit C2 im Skript `tools/bilder_lokal.py` als
Backend `--backend civitai` neben `--backend a1111|comfyui`.
DeepSeek-Paket und Prompt-JSON bleiben identisch; nur der
Bild-Schritt wechselt. So bleibt der lokale Weg später offen.

### 15.3 Ablauf im Skript (Backend Civitai)

1. Register lesen, offene Abschnitte sammeln (wie Abschnitt 7).
2. DeepSeek-JSON erzeugen und validieren; Prompt ins Register,
   **bevor** Buzz ausgegeben wird.
3. Kostenschätzung je Bild holen (`--dry-run`/`whatif`);
   Summe gegen Lauf-Budget prüfen (z. B. `--max-buzz 2000`).
   Über Budget: Stopp und melden, nichts abschicken.
4. Ein Bild je Abschnitt abschicken (kein Batch, bis Probe
   abgenommen ist); Workflow-ID, Modell/Version, LoRAs, Seed,
   geschätzte und — wenn gemeldet — echte Buzz-Kosten ins
   Register schreiben.
5. Ergebnis sofort herunterladen (signierte URL verfällt),
   nach WebP 1600×768 wandeln, nie vorhandene Datei ohne
   `--force` überschreiben.
6. Fehler/Ablehnung (Moderation, Warteschlange, Timeout):
   Abschnitt als fehlerhaft melden, höchstens 1 Wiederholung,
   keine Endlosschleife, die Buzz frisst. Bei unklarem Ausgang
   (Timeout nach Absenden) erst Workflow-Status prüfen,
   nicht blind neu abschicken — sonst doppelt bezahlt.
7. Laufbericht mit Zahlen: erzeugt/fehlerhaft, Buzz geschätzt/
   gemeldet, Restguthaben nur, wenn die CLI es zeigt.

### 15.4 Modell, LoRA, Identität auf Civitai

- Vorteil: große Auswahl an Anime-/Illustrations-Checkpoints
  (SDXL/Flux u. a.) und LoRAs, ohne Download und ohne VRAM-Grenze;
  Modellwechsel ist ein Parameter, kein Neuaufbau.
- Vor Einsatz je Modell/LoRA prüfen: Lizenz und Nutzungsregeln
  (Fan-Projekt, gratis, nicht-kommerziell, inoffiziell),
  ob Generierung auf Civitai erlaubt ist und ob eine
  Lizenzgebühr je Bild anfällt. Modellname + Version + LoRAs
  ins Register, sonst nicht reproduzierbar.
- Identität wie Abschnitt 8.3, nur in der Cloud: Stufe 1
  Prompt-Profil, Stufe 2 img2img/Referenz, soweit der gewählte
  Civitai-Workflow es unterstützt, Stufe 3 eigene LoRA je
  Hauptfigur — Civitai bietet LoRA-Training gegen Buzz an;
  das wäre ein eigenes Konzept mit Trainingsbildern, Kosten
  und Abnahme, nicht Teil dieser Erweiterung.
- Keine offiziellen Infinity-Artworks/Logos als Referenz
  hochladen; Referenzbilder nur unsere eigenen Blätter.
  Buchseiten nie hochladen, nie ins Git.

### 15.5 Datenschutz und Grenzen

- Prompt und Referenzbilder gehen an Civitai-Server (Cloud).
  Manuskripttext geht **nicht** an Civitai — nur der kurze
  Bild-Prompt aus dem DeepSeek-JSON. DeepSeek-Seite wie in
  Abschnitt 5/12 (lokal oder API) bleibt getrennt zu klären.
- Erzeugte Bilder können auf Civitai im Konto sichtbar sein;
  Sichtbarkeit (privat/öffentlich) vor der Probe im Konto
  prüfen und auf privat stellen, soweit möglich. Nichts
  automatisch veröffentlichen.
- Abhängigkeit: Preise, Buzz-Regeln, Modelle und API können
  sich ändern oder wegfallen; Warteschlangen und
  Moderations-Ablehnungen sind möglich. Register mit Prompt/
  Seed/Modell macht den Wechsel zurück zu lokalem SD oder zu
  einem anderen Anbieter möglich.
- Kein Verkauf, keine kommerzielle Nutzung der Bilder über
  das Fan-Projekt hinaus; Civitai-/Modellbedingungen gehen vor.

### 15.6 Vergleich lokal vs. Civitai

| Punkt | Lokal (Abschnitt 8) | Civitai (Variante C) |
|---|---|---|
| Hardware | GPU/VRAM nötig | keine, nur Internet |
| Kosten | Strom/Zeit, einmalig Einrichtung | Buzz je Bild, Mitgliedschaft optional |
| Einrichtung | A1111/ComfyUI + Modell-Download | Konto + API-Schlüssel/CLI-Login |
| Modellwahl | was lokal liegt | großer Katalog, Lizenz je Modell prüfen |
| Identität | IP-Adapter/LoRA lokal | Workflow-abhängig, LoRA-Training gegen Buzz |
| Datenschutz | alles auf eigenem Rechner | Prompt/Referenz in der Cloud |
| Tempo | GPU-abhängig, keine Warteschlange | Warteschlange/Priorität je Mitgliedschaft |
| Risiko | Einrichtung/Updates | Preis-/Regeländerung, Ablehnung, Guthaben |

### 15.7 Offene Fragen (zusätzlich zu Abschnitt 12)

- OF-LB-07: Civitai-Konto vorhanden? Mitgliedschaft (Bronze/
  Silver/Gold) oder nur Buzz kaufen — oder erst kostenlos mit
  Blue Buzz proben?
- OF-LB-08: Weg C1 (CLI von Hand) für die Probe, C2 (API im
  Skript) für die Serie — so ok?
- OF-LB-09: Welches Modell/LoRA für den Anime-Stil? Auswahl
  gemeinsam nach Lizenz und Probe, nicht aus dem Gedächtnis.
- OF-LB-10: Buzz-Budget je Lauf und je Band (Obergrenze im
  Skript), und wer kauft Buzz/Mitgliedschaft (unclesrouge selbst,
  keine Wallet über Muse)?
- OF-LB-11: Sichtbarkeit im Civitai-Konto privat stellen,
  bevor die Probe läuft — erledigt unclesrouge im Konto?

### 15.8 Aufgaben (zusätzlich zu Abschnitt 13)

> Abgelöst durch die Aufgabenliste in Abschnitt 18.3 (31.12.).

| Code | Aufgabe | Status | Abnahme |
|---|---|---|---|
| LB-09 | Civitai-Konto/Buzz/Sichtbarkeit klären (OF-LB-07, 10, 11) | offen | Angaben im Konzept ergänzt |
| LB-10 | Probe C1: 3 Bilder Band 3 §248–280 per Civitai CLI, Kosten notieren | offen | Kontaktbogen + Buzz je Bild, unclesrouges Abnahme |
| LB-11 | Backend `--backend civitai` (C2 API) in `tools/bilder_lokal.py` inkl. Budget-Stopp | offen | Trockenlauf: Schätzung ohne Ausgabe, 1 Testbild |
| LB-12 | Serie erst nach LB-10-Abnahme: Rest §248–280, Register schließen | offen | Band 3 280/280, Kosten im Register |

Quellen (gelesen 2026-12-31): Civitai Developer „Generating
images from the CLI“ (developer.civitai.com/site/guide/cli-generate),
Civitai Education „Guide to Membership Tiers“
(education.civitai.com/civitais-guide-to-membership-tiers/).
Preise/Buzz vor Kauf und vor Serie erneut prüfen; sie ändern sich.

## 16. Zusammengeführt am 31.12.2026 (K6)

Die beiden Quellen stehen in Anhang A und B **im Wortlaut**. Die Tabellen haken jede Aussage ab:
„A“/„B“ = nur dort, sonst zusätzlich im genannten Abschnitt.

### 16.1 Aus `KONZEPT-BILDER-CIVITAI.md`

| Aussage | Wo |
|---|---|
| Nur Recherche, nichts umsetzen ohne unclesrouges Wort | Kopf, A |
| Vorbild: Bild-Werkzeuge aus dem Tai-Chi-Projekt (privat) | A |
| Civitai-Kommandozeilenprogramm am PC, eigenes Konto | 15.2, A |
| Liste mit einem Prompt je Zeile, Stapellauf für fehlende Bilder | A (15.3 schickt einzeln, siehe W3) |
| Erst Probelauf, dann echt, mit Kostenlimit | 15.3, A |
| Keine Muse-Tokens, sondern Buzz | 1, 15.1, A |
| „MuseImage“ ist ein Bildmodell, nicht der Agent Muse | A |
| SDXL 4 Buzz, MuseImage 13 Buzz je Bild; 950 Bilder 3.800 / 12.350 Buzz | A (siehe W1) |
| 1.000 Buzz ≈ 1 USD; Werte aus Tai-Chi-Läufen, vor Kauf prüfen | A, 15.1 |
| Fehlversuche, Neuerzeugung, Referenzbilder kosten extra | A |
| Gleiche Figur: Referenzbilder; laut unclesrouge im Tai-Chi-Projekt erprobt | A (siehe W4) |
| Stil muss zu den vorhandenen Bildern passen | 11, A |
| Moderationsfilter kann Prompts sperren | 15.3, 15.5, A |
| CV-01 bis CV-04 | A (siehe W2, W3) |

### 16.2 Aus `bilder/METHODE-BILDER.md` (§8 und die zwei Abschnitte danach)

| Aussage | Wo |
|---|---|
| Bildmodell über Subagenten, max. 4 Bilder je Antwort | 4, B |
| Prompt je Zeile aus den Registern; Stilzeile wörtlich; Szene aus Manuskript | 4, B |
| Erwachsene, keine Schrift oder Logos | 5, B |
| WebP 1600×768 nach `bilder/gegensseite-band{2,3}/` | 4, B (siehe W5) |
| Upload per Browser, max. 40 je Bündel, ein Commit je Bündel, nie Base64 | 10, B |
| Band 2 280/280, Band 3 247/280, 248–280 offen | 2, B |
| Abschnitt: nummeriert, etwa 250 Wörter, am Ende eine Wahl | 3.1, B |
| Figuren, Ort, Handlung, Wetter/Licht, Referenzbilder | 3.2, 5, B |
| Kein Python-Promptgenerator | 4, B |
| Register Band 2 und 3 | 2, B |
| Lokal: DeepSeek liefert JSON mit `prompt`, `seed`, `dateiname` | 6, B (Feld heißt dort `datei`, siehe W6) |
| AUTOMATIC1111 oder ComfyUI, IP-Adapter | 8, B |
| Ablage WebP, dann Upload oder `git push` | 10, B |
| Offen: Grafikkarte und VRAM | 12 (OF-LB-01), B |

### 16.3 Widersprüche (nebeneinander stehen gelassen)

| Nr. | Punkt | Stand 1 | Stand 2 |
|---|---|---|---|
| W1 | Buzz je Bild | A: SDXL 4, MuseImage 13 | 15.1: manche gehosteten Modelle pauschal z. B. 65 |
| W2 | Probe | CV-02: 6 Bilder, je Modell 3 | 11 und LB-10: 3 Bilder |
| W3 | Wer schreibt die Prompts, wie wird geschickt | CV-01: Claude aus den Registern, Stapellauf | 5–7: DeepSeek; 15.3: einzeln bis zur Abnahme |
| W4 | Figurentreue | A: schon erprobt, nicht neu untersuchen | 8.3 und 15.4: in der Probe prüfen |
| W5 | Bildformat | Register und B: Querformat 1600×768 (Methode 4.3: 1600×760) | Im Git sind fast alle Gegenseiten-Bilder Hochformat (nachgezählt 31.12.) |
| W6 | Feldname im JSON | B: `dateiname` | 6: `datei` |

## Anhang A: KONZEPT-BILDER-CIVITAI.md (Wortlaut)

## Konzept: Bilder über Civitai statt über den Muse-Agenten (31.12.2026)

Stand: nur Recherche, **nichts umsetzen, bis unclesrouge es sagt.**
Vorbild: Bild-Werkzeuge aus unclesrouges Tai-Chi-Projekt (privat).

### Verfahren
- Civitai-Kommandozeilenprogramm auf unclesrouges PC, angemeldet mit seinem Konto.
- Eine Liste mit einem Prompt je Zeile, ein Stapellauf erzeugt die fehlenden Bilder. Erst Probelauf, dann echt, mit Kostenlimit.
- Verbraucht **keine Muse-Tokens**, sondern Buzz (Civitai-Guthaben).
- „MuseImage“ ist dort der Name eines Bildmodells, nicht der Agent Muse.

### Kosten (Schätzung)
| Modell | Buzz je Bild | 950 Bilder | etwa |
|---|---:|---:|---:|
| SDXL | 4 | 3.800 | 4 USD |
| MuseImage | 13 | 12.350 | 12 USD |

1.000 Buzz ≈ 1 USD. Werte aus den Läufen im Tai-Chi-Projekt; vor dem Kauf mit Probelauf prüfen.
Fehlversuche, Neuerzeugungen und Referenzbilder kosten zusätzlich.

### Risiken
- Gleiche Figur über viele Bilder: mit Referenzbildern arbeiten. Im Tai-Chi-Projekt geschah das bereits (Angabe unclesrouge), nicht neu untersuchen.
- Stil muss zu den vorhandenen Bildern passen.
- Moderationsfilter kann einzelne Prompts sperren.

### Aufgaben
- CV-01 Claude: aus den Registern die Prompt-Liste und das Stapelskript bauen (33 Gegenseite zuerst).
- CV-02 unclesrouge: Probe mit 6 Bildern, je Modell 3, eine Figur mehrfach.
- CV-03 Gemeinsam: Stil und Figurentreue prüfen, Modell wählen.
- CV-04 Rest erzeugen, ins Git, einbauen.

## Anhang B: aus bilder/METHODE-BILDER.md (Wortlaut)

### 8. Gegenseite Band 2/3 (2026-12-30)
Werkzeug: Bildmodell über Subagenten (max. 4 Bilder je Antwort, daher viele parallele Subagenten je Akt/Bündel), Prompt je Zeile aus REGISTER-GEGENSEITE-BAND2/3.md (Stilzeile wörtlich, Szene aus Manuskript, Erwachsene, keine Schrift/Logos), Ausgabe WebP 1600×768 nach bilder/gegensseite-band{2,3}/abschnitt-NNN.webp. Upload: Haupt-Agent per GitHub-Browser-Upload, max. 40 Dateien je Bündel, ein Commit je Bündel, nie Base64. Stand: Band 2 280/280 generiert, Band 3 247/280, 248–280 offen.

### Wie die Gegenseiten-Prompts entstanden (Muse, 30./31.12.2026)

- **Abschnitt** = ein nummerierter Romanabschnitt (z. B. §248), etwa 250 Wörter, am Ende eine Wahl.
- Je Prompt aus dem Manuskript: Figuren, Ort, Handlung, Wetter/Licht; dazu feste Stilzeile und Referenzbilder.
- **Kein Python-Promptgenerator.** Subagenten lasen je Akt Manuskript und Register, schrieben je Abschnitt
  den Prompt, das Bildwerkzeug erzeugte, danach als WebP benannt und geprüft.
- Register: `bilder/REGISTER-GEGENSEITE-BAND2.md` und `-BAND3.md`.

### Möglichkeit: lokal erzeugen (Idee, noch nicht umgesetzt)

1. **Prompts:** DeepSeek (Kommandozeile/API) bekommt je Abschnitt Manuskripttext, Figuren mit Alter und
   Geschlecht, Fraktion, Ort, feste Stilzeile und Negativregeln und liefert JSON
   mit `prompt`, `seed`, `dateiname`.
2. **Bilder:** Übergabe an den REST-Dienst von Stable Diffusion (AUTOMATIC1111 `/sdapi/v1/txt2img`)
   oder an ComfyUI. Gleiche Figur: Referenzbilder (z. B. IP-Adapter).
3. **Ablage:** WebP in die Bildordner, dann Upload oder `git push` vom PC.

Offen: Grafikkarte und Grafikspeicher (VRAM).

## Modellvergleich 31.12. (Gegenseite, Abschnitt 248)

Gleicher deutscher Prompt, Civitai-Generator, Test von unclesrouge. Je ein Bild pro Modell, also ein Anhaltspunkt, keine Messreihe.

| Modell | Buzz | Format | Ergebnis |
|---|---|---|---|
| FLUX Dev fp32 + Add Micro Details + Niji semi realism | 15 | quer | Szene verfehlt: zwei Frauen, kein Kind, keine Katze, rotstichig |
| wie oben + Niji anime style | 15 | quer | Szene verfehlt, rotstichig |
| Muse Image 2 | 13 | quer | Szene richtig, sehr belebt, viel Beiwerk, Pseudoschrift |
| Muse Image | 13 | quer | Szene richtig, ruhiger, Figuren klar im Mittelpunkt (**Favorit Claude**) |
| Nano Banana (alte Version) | 60 | quadratisch | Kind richtig, Fraktionsfarben fehlen fast, Figuren blass, Stoffkatze verunglückt |
| Seedream 5.5 | 53 | quadratisch | Sauber gezeichnet, aber Sibila fast erwachsen und wie eine Braut getragen, echte statt Stoffkatze |

**Folgerung:** bei Muse bleiben. Kosten für rund 950 Bilder: Muse ca. 12 $, die anderen ca. 50–57 $ (1000 Buzz ≈ 1 $).

**Weitere Preise laut Civitai-Hilfeseite (nicht selbst getestet):** Nano Banana 2.1 ca. 44 Buzz bei 1K (bis 7 Referenzbilder), Seedream 5.0 Lite ca. 52, Muse Image bis 4 Referenzbilder.

**Vor der nächsten Produktion (Vorschlag, noch nicht getestet):**

- „alle erwachsen“ streichen, wo ein Kind vorkommt; stattdessen z. B. „Sibila ist ein kleines Kind“.
- Hochformat einstellen.
- Referenzbilder der Figuren mitgeben (Pablo sieht zwischen den Muse-Bildern verschieden aus).
- FLUX-Probe nicht als Urteil über FLUX werten: mögliche Ursachen (langer deutscher Erzählsatz, LoRAs) sind nicht geprüft.

## 17. Programmaufbau: Worker und Module (Vorgabe unclesrouge, 31.12.)

Nur Konzept, noch kein Code. Dieser Abschnitt ersetzt den Aufbau als ein Skript aus Abschnitt 7; die Regeln dort (nicht überschreiben, höchstens 1 Wiederholung, Probe, kein Commit aus dem Programm) gelten weiter.

### 17.1 Grundsatz

- Ein **Worker** ruft die Module nacheinander auf und behält die Kontrolle. Module rufen einander nicht auf.
- Alle Daten eines Abschnitts liegen in **einer Arbeitsdatei** (`arbeit.json`).
- Jedes Modul ist unabhängig: Es liest die Arbeitsdatei, ergänzt nur seinen eigenen Eintrag und meldet ok oder Fehler. So lässt es sich einzeln testen und austauschen.

### 17.2 Ablauf je Abschnitt

```
Worker
 1  abschnitt   nächsten offenen Abschnitt holen
 2  text        Abschnittstext aus der Akt-.md
 3  figuren     Figuren, Alter, Aussehen
 4  referenzen  Referenzbilder dieser Figuren
 5  ort         Ort, Fraktionsfarben, Licht
 6  stil        Stilzeile, Verbote, Hochformat
 7  prompt      alles an DeepSeek, Prompt zurück
 8  bild        Civitai CLI, Bild laden
 9  register    Ergebnis eintragen
 -> nächster Abschnitt, bis keiner offen ist
```

| Modul | Liest | Schreibt in `arbeit.json` |
|---|---|---|
| `abschnitt` | Register (`bilder/REGISTER-*.md`) | Band, Akt, Nummer, Zieldatei, Registerzeile |
| `text` | Akt-Datei des Manuskripts | bereinigter Text |
| `figuren` | Registerzeile, Prompt-Profile, Charakterbuch | Name, Geschlecht, Alter, Fraktion, Kleidung, Zustand |
| `referenzen` | Referenzliste | Bildpfade (Muse Image höchstens 4) |
| `ort` | Registerzeile, Bandangaben | Ort, Farben, Licht |
| `stil` | Konfigurationsdatei | Stilzeile wörtlich, Verbote, Format |
| `prompt` | ganze Arbeitsdatei | Prompt-JSON von DeepSeek (Abschnitt 6), geprüft |
| `bild` | Prompt, Referenzen | Datei, Modell, Seed, Buzz, Auftrags-ID |
| `register` | ganze Arbeitsdatei | trägt Prompt, Modell, Seed, Buzz und Status ins Register ein |

`register` ist von Claude ergänzt: Ohne diesen Schritt weiß der Worker beim nächsten Lauf nicht, was fertig ist.

### 17.3 Kontrolle durch den Worker

- Prüft nach jedem Modul das Ergebnis; fehlt etwas, geht der Abschnitt nicht weiter.
- Fehler: Abschnitt als fehlerhaft vermerken, weiter zum nächsten; nach 3 Fehlern hintereinander Stopp.
- Vor `bild`: Kosten schätzen (`--dry-run`), Lauf-Budget prüfen, bei Überschreitung Stopp.
- Abbruch und Neustart: Die Arbeitsdatei bleibt liegen. Ist schon eine Auftrags-ID eingetragen, erst den Status bei Civitai prüfen (nicht doppelt bezahlen).
- Fertige Arbeitsdateien unter `laeufe/` ablegen (Protokoll je Bild).
- Schalter: `--probe 3` (nur 3 Bilder), `--trocken` (alles bis zum Prompt, kein Bild, kein Buzz), `--band`, `--von`, `--bis`.

### 17.4 Vor dem Bauen zu klären

- **Kinder: entschieden (unclesrouge, 31.12.):** Kinder, die im Text vorkommen, dürfen ins Bild, altersgerecht als Kinder; alle anderen Figuren erwachsen.
- DeepSeek: Kommandozeile oder API-Schlüssel?
- Civitai CLI: Kann sie Muse Image und Referenzbilder? (nicht geprüft; sonst Civitai-API, Abschnitt 15.2)
- Format: Abschnitte 5 und 7 nennen 1600×768 (quer), inzwischen gilt Hochformat. Zielgröße festlegen.

### 17.5 Aufgaben

> Abgelöst durch die Aufgabenliste in Abschnitt 18.3 (31.12.).

| Code | Aufgabe |
|---|---|
| PW-01 | Offene Punkte aus 17.4 klären |
| PW-02 | Aufbau von `arbeit.json` und Konfigurationsdatei festlegen |
| PW-03 | Worker und Module 1–6, Prüfung mit `--trocken` |
| PW-04 | Modul `prompt` (DeepSeek), 3 Beispiel-Prompts abnehmen |
| PW-05 | Module `bild` und `register`, Probe mit 3 Bildern |
| PW-06 | Serie nach Freigabe |

## 18. Analyse des Umsetzungskonzepts und gültige Aufgabenliste (31.12.)

### 18.1 Prompt-Quelle: wählbar

Schalter `--prompts`:

| Wert | Bedeutung | Module |
|---|---|---|
| `liste` | fertiger Prompt aus der Spalte „Prompt“ im Register | abschnitt, prompt_liste, referenzen, bild, register |
| `deepseek` | Abschnittstext aus der Akt-.md, DeepSeek schreibt den Prompt | alle Module aus 17.2 |
| `auto` (Vorschlag) | Liste, wenn ein Prompt vorhanden ist, sonst DeepSeek | je Abschnitt |

`prompt_liste` und `prompt_deepseek` liefern dasselbe Prompt-JSON (Abschnitt 6). Alles danach ist gleich. Die Quelle wird je Bild im Register vermerkt.

### 18.2 Befunde

1. **Fertige Prompts gibt es nur in den Gegenseiten-Registern** (Band 2: fertig; Band 3: 33 offen, 248–280). Die Register Band 4/5 haben keine Prompt-Spalte. Für diese Bilder braucht es DeepSeek oder erst eine neue Liste.
2. **„Offen“ ist nicht einheitlich:** Gegenseite hat eine Status-Spalte, Band 4/5 nennen nur Quelle und Datei. Regel: offen ist, wessen Zieldatei fehlt.
3. **Figurenliste unvollständig:** In der Registerzeile 248 fehlt Sibila. Das Modul `figuren` muss den Abschnittstext mitprüfen.
4. **Format:** Abschnitte 5 bis 7 nennen 1600×768 quer, gewünscht ist Hochformat.
5. **Civitai CLI** (Doku, nicht selbst getestet): Referenzbilder gehen mit `--image`, verlangen aber `--ecosystem`; nicht jedes nimmt Referenzen, zu viele werden stillschweigend abgeschnitten. Ob Muse Image über die CLI geht, ist offen. Einen Seed gibt es nur über den Roh-Eingang, nicht als Schalter.
6. **Bildprüfung fehlt:** Kein Modul sieht das Bild. Abnahme bleibt bei unclesrouge; ein lokaler Kontaktbogen kostet keine Tokens.
7. **Drei ältere Aufgabenlisten** (13, 15.8, 17.5) überschneiden sich. Gültig ist nur 18.3.

### 18.3 Aufgabenliste

| Code | Aufgabe | Abnahme | Status |
|---|---|---|---|
| P-01 | Civitai CLI installieren, anmelden (Schlüssel nur lokal) | `--dry-run` zeigt Kosten | offen |
| P-02 | Prüfen: Muse Image per CLI, Referenzbilder, Hochformat | 1 Testbild; sonst API (15.2) | offen |
| P-03 | Zielgröße und Ablageordner je Band festlegen | im Konzept eingetragen | offen |
| P-04 | `arbeit.json` und Konfiguration festlegen | Beispiel für Abschnitt 248 | offen |
| P-05 | Worker mit `--trocken`, `--probe`, `--band`, `--von`, `--bis`, `--prompts` | Leerlauf über 33 Abschnitte | offen |
| P-06 | Module `abschnitt` und `prompt_liste` | 33 Prompts aus Band 3 gelesen | offen |
| P-07 | Module `referenzen`, `bild`, `register`, Budget-Stopp, Neustart | 3 Bilder Band 3 aus der Liste | offen |
| P-08 | Module `text`, `figuren`, `ort`, `stil` | Arbeitsdatei für 3 Abschnitte geprüft | offen |
| P-09 | DeepSeek-Zugang klären, Modul `prompt_deepseek` | 3 Prompts abgenommen | offen |
| P-10 | Probe 3 Bilder Band 4/5 über DeepSeek | Abnahme unclesrouge | offen |
| P-11 | Kontaktbogen lokal, `build_bilder.bat` | Start per Doppelklick | offen |
| P-12 | Serie nach Freigabe, danach Upload getrennt (Abschnitt 10) | Dateizahl = Register | offen |

Reihenfolge: Zuerst der Weg über die Liste (P-01 bis P-07), er braucht kein DeepSeek. Danach der DeepSeek-Weg.

## 19. Grundlage: vorhandenes Programm aus `taichi-book` (Vorgabe unclesrouge, 31.12.)

Das Bildprogramm wird nicht neu geschrieben, sondern aus `firulais/taichi-book` übernommen (privates Repo, `tools/civitai/` und `tools/bildschleife/`).

| Vorhanden | Nutzen hier | Modul |
|---|---|---|
| `bildschleife.py`, `generiere()` | Civitai-Aufruf mit `--ecosystem MuseImage`, `--image`, `--max-cost`; Protokoll je Lauf; Wiederholung nur, wenn nichts eingereicht wurde | `bild` |
| `bildschleife.py`, `deepseek_client()` | DeepSeek per API, Schlüssel aus `DEEPSEEK_API_KEY`, Modell `deepseek-flash` | `prompt_deepseek` |
| `bildschleife.py`, `buzzbudget` | Budget je Auftrag | Worker |
| `einfach.py` | Probelauf als Standard, `--echt`, nichts überschreiben, Stopp bei Moderationssperre | Worker |
| `batch_civitai.bat` | Liste von Prompts, `--dry-run`, Start per Doppelklick | `prompt_liste`, `.bat` |
| `bildschleife.py`, `bewerte()` | DeepSeek bewertet das Bild; möglich als Schalter `--pruefen` (kostet extra, offen) | neu, optional |

Anzupassen: Eingabe ist das Register statt eines Ordners; mehrere `--image` je Aufruf (bisher eines); Hochformat `--aspect-ratio 2:3`; Ausgabe als WebP unter dem Register-Dateinamen; Pfad der CLI bleibt `D:\Civitai\civitai.exe`.

**Stand der Aufgaben aus 18.3:** P-01 laut `taichi-book` eingerichtet (CLI-Pfad, `civitai login --scopes generate`). P-02: Muse Image läuft über die CLI mit einem Referenzbild; offen sind mehrere Referenzen und Hochformat. P-09: Zugang geklärt (API-Schlüssel). Damit entfällt die Frage „Kommandozeile oder API“ aus 17.4.


## 20. Umsetzung und Entscheidungen (31.12.)

Auftrag unclesrouge: alle Punkte abarbeiten, die bestmöglichen Entscheidungen treffen und hier dokumentieren. Programm: `tools/bildprogramm/` (Bedienung in `LIESMICH.md`). Wo dieser Abschnitt früheren Abschnitten widerspricht, gilt er.

### 20.1 Entscheidungen (von Claude, änderbar)

| Frage | Entscheidung | Grund |
|---|---|---|
| Ort im Git | `scifi-book/tools/bildprogramm/`, neu geschrieben nach dem Muster aus `taichi-book` | Daten liegen hier; privater Code wird nicht ins öffentliche Repo kopiert |
| Bildmodell | Muse Image (`MuseImage`), in `config.json` änderbar | Modellvergleich 31.12. |
| Format | `--aspect-ratio 2:3`, Größe wie geliefert, WebP Qualität 82 | Hochformat, nichts beschneiden |
| Offen ist | weder Register-Zieldatei noch Web-Bild `docs/assets/img/…-abschnitt-NNN.webp` | Band 4/5 haben im Web schon Bilder ohne Zieldatei |
| Prompt-Quelle | `auto`: Liste, wenn vorhanden, sonst DeepSeek | 18.1 |
| Figuren | Registerzeile, dazu eindeutige Vornamen aus dem Text | Register ist teils unvollständig |
| Referenzbilder | `docs/assets/img/figur-NN-1.webp`, höchstens 4, Zusatz „nur Gesicht und Kleidung“; `--referenzen 0` schaltet ab | Die in den Profilen genannten `referenz/`-Dateien sind nicht im Git |
| Probelauf | Ohne `--echt` wird nichts Bezahltes aufgerufen, auch nicht DeepSeek; `--nur-prompt` ruft nur DeepSeek | Kein Kostenrisiko durch Vertippen |
| Budget | `--max-buzz` 500, gerechnet mit 13 Buzz je Bild; je Aufruf `--max-cost 40` | Die Ausgabe von `--dry-run` wird nicht ausgewertet (Format nicht getestet) |
| Netzfehler | Wiederholung nur, wenn nichts eingereicht war; sonst `--neu-senden` nach Kontrolle auf civitai.com | nicht doppelt bezahlen |
| Stopp | 3 Fehler hintereinander, fehlende Anmeldung oder Guthaben | |
| Register | Protokoll in `bilder/LAUF-BILDPROGRAMM.md`; nur die Gegenseite bekommt den Status | Register Band 4/5 haben keine Status-Spalte |
| Bildprüfung durch DeepSeek | nicht gebaut; Kontaktbogen und unclesrouges Abnahme | spart Kosten |
| Band 4 PANO | die rund 228 wiederverwendeten Ausschnitte bleiben | nichts ersetzen ohne Freigabe |

### 20.2 Umfang

723 offene Bilder: Gegenseite Band 3 33 (Liste), Band 4 ALEPH, Band 5 PanO und Band 5 ALEPH je 230 (DeepSeek). Schätzung 9.399 Buzz, rund 9 $. Die bisher genannten „rund 950“ enthielten die Ausschnitte von Band 4 PANO.

### 20.3 Getestet und nicht getestet

- Getestet (Linux, Schein-CLI und Schein-DeepSeek, ohne Kosten): Probelauf für alle offenen Sätze, beide Prompt-Wege, Budget-Stopp, Netzfehler nach dem Einreichen samt Neustart, 3-Fehler-Stopp, Guthaben-Stopp, Speichern als WebP, Register und Protokoll. Für alle 723 offenen Abschnitte wird der Text gefunden.
- **Nicht getestet:** echte Civitai CLI (Muse mit mehreren `--image` und 2:3), echtes DeepSeek, Windows und `build_bilder.bat`, Qualität der Bilder.
- Bekannte Lücken: Figuren ohne Charakterseite (z. B. Sibila) haben weder Beschreibung noch Referenzbild; mehrdeutige Vornamen werden nicht ergänzt.
- Die Web-Seiten werden nicht automatisch neu gebaut; das ist ein eigener Schritt nach der Abnahme.

### 20.4 Stand der Aufgaben aus 18.3

| Code | Stand |
|---|---|
| P-01 | laut `taichi-book` eingerichtet, am Rechner zu bestätigen |
| P-02 | **offen:** echtes Testbild |
| P-03, P-04, P-05, P-06, P-08, P-11 | erledigt (P-11: `.bat` unter Windows ungetestet) |
| P-07, P-09 | gebaut, mit Schein-Diensten getestet; echter Lauf offen |
| P-10, P-12 | **offen:** braucht unclesrouges Rechner, Buzz und Abnahme |

### 20.5 Nachtlauf (31.12.)

Vorgabe unclesrouge: alle Sätze (g3, b4-pano, b4-aleph, b5-pano, b5-aleph) ohne Unterbrechung. Umgesetzt mit `--satz alle --nacht` und `nacht_alle.bat`: eine Bestätigung zu Beginn, Grenze 10.000 Buzz, bei Fehlerserien warten statt abbrechen. Vor dem ersten Nachtlauf je 3 Bilder aus der Liste und über DeepSeek abnehmen. `alle` enthält auch g2 (derzeit nichts offen).



### Entscheidung 31.12. 15:15: Querformat, Abbruch

- Angefordert wird Hochformat (2:3). Kommt ein Bild quer, wird es übernommen und der Lauf geht weiter.
- Waffen und Kinder nur, wenn der Abschnittstext sie nennt.
- Der ganze Lauf stoppt bei leerem Guthaben oder fehlender Anmeldung. Abgelehnte Prompts werden übersprungen und nie erneut gesendet; beim dritten abgelehnten Prompt stoppt der Lauf.

### Muse Image 2 (Recherche 31.12., Civitai-Quellcode)

- Gleiche Ecosystem-Kennung `MuseImage`, Version 3521840 (v1 = 3291238, Standard). `--checkpoint` geht nicht (404 "Missing model file"), daher: `--print-input`, `model.id` eintragen, mit `--input` senden.
- Referenzbilder: v1 bis 4, v2 bis 10.
- Angaben von der Modellseite (von unclesrouge, 01.01.2027): eigene Version auf der Seite; Seitenverhältnis frei von 1:4 bis 4:1; rund 2,4 Megapixel (4:5 ergibt 1392×1728); Bearbeitung mit bis zu 10 statt 4 Referenzbildern.
- Offen: Die freie Wahl des Formats gilt laut Quellcode nicht, sobald Referenzen mitgehen. Bis zu 10 Referenzen sind möglich, eingestellt sind 4 (`max_referenzen`); eine Erhöhung vorher an wenigen Bildern testen (Kosten je Bild dann prüfen).
- Mit Referenzbildern ignoriert Civitai bei beiden `--aspect-ratio` und leitet das Format aus den Referenzen ab. Referenzen lokal auf 2:3 zuschneiden. Auffüllen mit Grau brachte Hochformat, aber bei einigen Bildern graue Balken oben und unten.
- Test: `python worker.py --satz g3 --probe 1 --echt --muse2` (erfolgreich 31.12.: Hochformat, 13 Buzz, 240 s je Bild)
- Produktion: `nacht_alle.bat` mit Muse 2, reihum ein Bild je Satz; Kontaktbogen (letzte 20) nach jedem Bild.
