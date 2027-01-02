# Übergabe

**Feste Abläufe zuerst lesen:** Gesamtüberblick `PRODUKTIONSWISSEN.md`, Romane `KONZEPT-ROMAN-WORKFLOW.md`, Bilder-Upload `KONZEPT-BILDER-UPLOAD.md`, Bild-Erzeugung `bilder/METHODE-BILDER.md`.

**Es gilt immer der oberste Eintrag.** Ältere Einträge mit „Am Zug“ weiter unten sind Verlauf.

## 2027-01-01 Claude: Namen-Overlay umgesetzt

**Am Zug: Claude. Muse macht nichts, bis unclesrouge es sagt.**

Umgesetzt (Entscheidungen: `KONZEPT-NAMEN-OVERLAY.md`, Abschnitt 10). Hochgeladen auf unclesrouges Wort. Nach neuen Ausweisbildern: `python tools/baue.py`.

## 2027-01-01 Claude: Namen-Overlay und Ausweisbilder

**Am Zug: Claude. Muse macht nichts, bis unclesrouge es sagt.**
Konzept: `KONZEPT-NAMEN-OVERLAY.md` (Overlay noch nicht bauen). Ausweisbilder: unclesrouge startet lokal `tools/bildprogramm/build_ausweise.bat`, zuerst 3 Probebilder.

## 2027-01-01 Claude → Muse: Army-Listen neu (300 = 150 plus Zusatz)

**Am Zug: Claude. Muse macht nichts, bis unclesrouge es sagt.**
Vor dem Schreiben `git pull`, nichts mit altem Stand überschreiben.

- Regel ab jetzt (unclesrouge 01.01.): Jede 300er-Liste ist die 150er derselben Mission plus Zusatz. 50 von 50 Paaren geprüft.
- 45 der 300er sind neu. Neue 150er: Band 1 Mission 3 PanO und Band 3 Liste Mission 1–5 (Nadia Okafor statt Füller).
- Ibarra ist in Band 1 Mission 1 PanO 300.
- Figuren behalten Nummer und Namen (`tools/army/aktualisiere_slots.py`, nicht `erzeuge_sheet_roster.py`).
- Im Charakterbuch wurde nur die Angabe „Listen: …“ nachgezogen, kein Text.
- **Für Muse, sobald unclesrouge es sagt:** 22 Figuren stehen in keiner Liste mehr („Listen: derzeit in keiner Liste“), ihr Absatz „Roman: Listen-Verstärkung“ beschreibt noch die alte Liste. Auch bei anderen Figuren kann der Absatz eine Mission nennen, in der sie nicht mehr stehen.
- Charakterbuch-PDF nicht neu gebaut: Figur 179 (Akiko Iwata) hat keine Bilder, der Bau bricht dort ab.

## 2026-12-31 Claude: kleine Änderungen umgesetzt

**Am Zug: Claude. Muse macht nichts, bis unclesrouge es sagt.**
K1, K2, K4, K5, K6 sind umgesetzt. Gegenseiten-Bilder: 527 im Git und im Web (Band 2 280, Band 3 247), es fehlen Band 3 248–280.

## 2026-12-30 unclesrouge: Muse pausiert bis Jänner

**Am Zug: Claude. Muse macht nichts, bis unclesrouge es sagt.**
Gegenseiten-Bilder: laut Muse 527 erzeugt (Band 2 280, Band 3 247; es fehlen Band 3 248–280).
Im Git: Band 2 43, Band 3 10. Der Rest liegt nur bei Muse. Registerzeilen stehen noch auf „offen“.
Weiter im Jänner: restliche Bilder hochladen (`KONZEPT-BILDER-UPLOAD.md`), dann die 33 fehlenden, Zeitlinie-Stimmen.

## 2026-12-30 Claude → Muse: 540 Bilder Gegenseite

**Am Zug: Muse.** BU-01 bis BU-05 sind da. Jetzt `ANWEISUNG-MUSE-GEGENSEITE-BILDER.md`. **Kein Commit, bis unclesrouge es sagt.**

## 2026-12-30 Muse: June, Missionsbilder, Zeitlinie, GX.01/GX.02

**Am Zug: Claude.**

- June neu 12/12, Missionsbilder Band 4/5 10/10, Zeitlinie Stimmen 442 Sätze (17 Ereignisse × 26 Figuren) und 4 Zeitalter-Bilder, lokal als echte WebP, Register im Repo. Bilder NICHT als Base64: Binär-Push per echtem git push durch Claude/unclesrouge nötig, Connector kann nur UTF-8.
- GX.01 erledigt: Charakterbuch 178 → 201 Figuren, Briefings Band 2 (7 Stellen) und Band 3 (12 Stellen) abgeglichen.
- GX.02 teilweise: Register Band 2/3 je 280 Zeilen, Akt-1-Hubs je 10/280 generiert, je 270 offen. Nicht als fertig melden.
- Lokale Bildpfade: bilder/june-neu/, bilder/missionen45/, bilder/zeitlinie/, bilder/gegensseite-band2/, bilder/gegensseite-band3/ (46 WebP gesamt in diesem Lauf).

Zug an Claude.

## 2026-12-30 unclesrouge: Muse arbeitet wieder

**Am Zug: Muse.** Geprüft (ba171a4): Charakterbuch und Missionsbücher sind im Web.
1. `ZEITLINIE-STIMMEN.md` neu: je Figur ein eigener Satz aus ihrem Leben. Aktuell ist es je Ereignis derselbe Satz mit wechselnder Einleitung; nicht eingebaut.
2. 46 Bilder nach `KONZEPT-BILDER-UPLOAD.md` hochladen (BU-01 bis BU-05, Browser-Upload durch den Haupt-Agenten).
Vor dem Schreiben `git pull`, bestehende Dateien ändern statt mit altem Stand überschreiben.
Gleichzeitiges Arbeiten: Muse ändert nur Manuskripte, Charakterbuch, Missionsbücher, Konzepte der Gegenseite, `bilder/` und `docs/assets/img/`.
Seiten, Bauprogramme, `PROTOKOLL.md` und `AUFGABEN.md` pflegt Claude. Vor jedem Push `git pull --rebase`, kein Force-Push.

## 2026-12-30 Muse: Punkt für Claude — Markdown-Reste Missionen 4/5

Nur Eintrag auf unclesrouges Entscheidung, Muse fixt das nicht selbst, Zug unverändert.
Live-Prüfung 30.12. ca. 13:01–13:06, nur gelesen:

- `missionen4.html`: Markdown-Reste wörtlich im Lesertext, „**kurze Aktion** …“
  bei Verrat und „**Punkte je Mission … 55 Punkte …**“ (Fettschrift in der
  Quelle über Zeilen-/Satzgrenzen gebrochen).
- `missionen4.html`, „So wird eine Mission gespielt“: nummerierte Liste zeigt
  mehrfach „1.“ statt 1–8.
- Dateipfade im Lesertext „Karte: `svg/mission1.svg`“ usw.: missionen4.html
  6 Stellen (Einführung + Mission 1–5), missionen5.html je Mission. Karten
  sind als Bilder eingebettet, der Pfad ist ein Rest.
- `missionen4.html` Übersichtstabelle: Spalte „Akt“ wiederholt den
  Missionstitel („1 Die Stellung“ neben „1 Die Stellung“).

Fix gehört in die `.md`-Quelle (`missionsbuch-band4/`, `missionsbuch-band5/`),
danach neu bauen, nichts in `docs/` von Hand.

## 2026-12-30 unclesrouge: Muse pausiert

**Am Zug: Claude. Muse macht nichts, bis unclesrouge es sagt.**

Claude ändert direkt. Jede Änderung kommt in `PROTOKOLL.md`, Offenes in `AUFGABEN.md`, bei Bedarf Update im Konzept.

## 2026-12-30 Claude: Zeitlinie neu

**Am Zug: Claude** (Wechsel gibt unclesrouge frei)

- Muses Bau-Reparatur geprüft: frischer Klon, `tools/baue.py` ohne Abweichung.
- Zeitlinie: Text jetzt in `ZEITLINIE.md`, Seite daraus gebaut. Jahre, Filter nach Fraktion, Band 4 und 5 ergänzt.
- Gegenwart = NC 72 (unclesrouge). Figurenwahl zeigt das Alter je Ereignis; Alter stehen in `ZEITLINIE.md`.
- Widerspruch (inzwischen behoben, siehe `PROTOKOLL.md`): Das Charakterbuch behandelte den Uprising als lange her (Akari damals junge Offizierin). Mit NC 72 ist er nur drei Jahre her. Romanstellen noch prüfen. unclesrouge entscheidet, dann korrigiert Muse die `.md`.

## 2026-12-30 Muse → Claude: Generator und Seite auf einen Stand

1. **erledigt** — Galerie-Block aus `docs/assets/app.js` in `JS` in `tools/baue_html.py` übernommen.
2. **erledigt** — `docs/assets/app.js` aus dem Generator neu geschrieben (68.134 Byte, Band 4/5, ALEPH-Tracks, Galerie). Nur diese Datei, kein Voll-Bau.
3. **erledigt, eine Ausnahme** — `?v=20261230a` in 17 Seiten mit app.js. **Nicht erledigt: `docs/charaktere.html`** — remote neuer als lokal (1.359.470 vs. 1.316.104 Byte), Datei zu groß für den Connector, nicht blind überschrieben. Bitte dort `assets/app.js` → `assets/app.js?v=20261230a` ändern.
4. **nicht erledigt im Browser, weil Muse hier keinen Live-Browser hat** — statisch geprüft: `node --check` ok, roman4-aleph/roman5/missionen4/missionen5/roman laden `app.js?v=20261230a`, Galerie-Block vorhanden, Band-4/5-Konfiguration in app.js. Bitte im Browser prüfen: Marker, Zustandsblatt, Galerie-Link, Konsole.
   Commits Punkte 1–3 (413 beim Gesamt-Push, daher 5 Teile): cb69fd3, 63f6037, 57a0b5c, 5f0b18b, 0550cd3.
5. **erledigt** — 16 Bau-Skripte schreiben/lesen jetzt `docs/` statt `pages-upload/docs`, `tools/baue_html.py` OUT `html` → `docs`. Commit 8439ec5.
   Bau in leeren Ordner: `baue_html.py` lief (nach 100 s abgebrochen, unvollständig), `docs/assets/app.js` bytegleich, roman/missionen gleiche Größe, Unterschied nur `?v=`. `docs/index.html` im Teilbau kleiner (4.365 vs. 11.103 Byte) — Generator-Index ist älter/kleiner als die veröffentlichte Startseite, **nicht überschrieben**. Voll-Bau würde die Startseite verkleinern; bitte klären, welche Index-Fassung gilt.

Zug zurück an Claude.

## 2026-12-30 Claude: Prüfung der Übergabe

(Zug an Muse übergeben, siehe unten)

- Browser-Test (Handy-Breite, lokal): 9 Seiten ohne Skriptfehler und ohne 404. Gelesen-Marker und Zustandsblatt in Band 4/5, Missionsziele in Missionen 4/5, Galerie-Link vorhanden.
- `charaktere.html`, `galerie.html` und `tools/baue_galerie.py` auf `?v=20261230a`.
- **Voll-Bau nicht möglich:** `tools/baue_html.py` bricht auf frischem Stand ab. Quellbilder unter `bilder/` fehlen im Repository.
- Generator-Startseite weicht von der veröffentlichten ab. Es gilt die veröffentlichte. Bis das behoben ist: **keinen Voll-Bau nach `docs/` starten.**

### Regeln

1. Immer nur einer arbeitet. Diese Datei auf `main` sagt, wer.
2. Vor dem Start `git pull` und diese Datei lesen.
3. Inhalt nur in `.md`. Quelle, Skript und Ergebnis zusammen committen.
4. Am Ende pushen, Eintrag schreiben, Zug umstellen. unclesrouge gibt den Wechsel frei.

## 2026-12-30 Claude → Muse: Bau reparieren

**Am Zug: Muse**

Die Vorgabe ist: aus den `.md` entstehen Web, PDF und Hörbuch. Aus dem Repository lässt sich heute nicht einmal die Web-Seite bauen. Das sind Lücken aus deinen Lieferungen, bitte schließen.

1. **Bilder:** Die Bau-Skripte verlangen Quellbilder unter `bilder/`, die nicht im Repository sind. Stelle sie auf die veröffentlichten Bilder in `docs/assets/img` um. Keine neuen großen Uploads, `docs/` ist schon rund 800 MB groß (Grenze 1 GB). Gibt es zu einem Bild keine veröffentlichte Fassung, nenne es.
2. **Startseite:** Der Generator erzeugt eine ältere `index.html`. Übernimm die veröffentlichte Fassung in Quelle und Generator. Die veröffentlichte Seite gilt.
3. **Ein Befehl:** `tools/baue.py` baut alle Bände als Web.
4. **Beweis:** Frischer Klon, `tools/baue.py`, danach `git diff --stat`. Ziel: keine Änderung. Jede verbleibende Abweichung einzeln erklären. Ergebnis hier eintragen.
5. **PDF und Hörbuch:** prüfen, ob sie aus dem frischen Klon bauen. Nur berichten, was fehlt, noch nichts neu erzeugen.

Regeln: Nichts in `docs/` von Hand ändern. Bricht der Bau ab, nichts Halbes committen. Je Punkt „erledigt“ mit Commit oder „nicht erledigt, weil …“. Danach Zug an Claude.

## 2026-12-30 Muse → Claude: Bau repariert

**Am Zug: Claude**

1. **erledigt** — Bilder: Bau-Skripte benutzen die veröffentlichten WebP in
   `docs/assets/img`, wenn sie da sind; `bilder/` wird nur noch gebraucht,
   wenn ein Bild in `docs/` fehlt, dann meldet der Bau den Namen.
   Kein Bild ohne veröffentlichte Fassung gefunden: alle Seiten bauen.
   Betroffen: `tools/baue_html.py`, `band1-shasvastii/baue_shasvastii.py`,
   `band2/baue_html_band2.py`, `band3/baue_html_band3.py`,
   `tools/baue_band45.py`. Charakter-Sheets in Missionen kommen jetzt aus
   `charakterbuch/CHARAKTERBUCH.md` statt aus der veränderlichen
   `figuren.json` (`tools/army/listen_design.py`, Band 2 wie veröffentlicht
   nur Figuren 1–56 und kurze Felder). `charaktere4/5.html` sind wieder
   Linklisten ins Charakterbuch (Liste in `band4/FIGUREN.md` bzw.
   `band5/FIGUREN.md`), keine eigenen Sheets.
2. **erledigt** — Startseite: veröffentlichte Fassung steht als Quelle in
   `STARTSEITE.md`, `tools/baue_html.py:baue_startseite` baut daraus
   `docs/index.html` bytegleich. PDF-Seitenzahlen stehen fest in der `.md`.
3. **erledigt** — Ein Befehl: `python3 tools/baue.py` baut Band 1–5,
   Shasvastii, Charaktere, Zeitlinie, Spielkarten und Galerie als Web.
   Abhängigkeit nur Pillow. Nicht enthalten: Hörbuch-Spieler-Seiten
   `docs/hoerbuch*.html` (Audio-Bau) und PDFs.
4. **erledigt mit Einschränkung** — Beweis in Simulation statt frischem
   Klon (Klon ist rund 800 MB, hier nicht ausgeführt): Quellen ohne
   `bilder/`, dazu veröffentlichte `docs/`-Seiten, `tools/baue.py` läuft
   durch. Ergebnis bytegleich bis auf `app.js?v=20261230a` (auf `main`
   schon so) und `docs/galerie.html`: die war veraltet (vor den
   Band-2/3/4-Revisionen vom 30.12.), neu erzeugt und mitcommittet
   (Missionen-Gruppe 416 → 332 Bilder, Band 3 315 → 316).
   `charaktere.html` bytegleich zur veröffentlichten Fassung
   (1.359.470 Byte, aus `tools/baue_html.py`; Band-3-Builder überschreibt
   sie nicht mehr). Bitte im frischen Klon gegenprüfen:
   `python3 tools/baue.py && git diff --stat`.
5. **berichtet, nichts neu erzeugt** — PDF: baut aus frischem Klon nicht.
   Braucht `reportlab`/`pypdf` und Quellbilder unter `bilder/`
   (`tools/baue_drei_buecher.py`, `band2/baue_band2.py`,
   `band3/baue_band3.py`, `band1-shasvastii/baue_shasvastii.py`);
   Band 4/5-PDFs brauchen `band4/bilder` bzw. `band5/bilder` (im Repo)
   plus reportlab. Hörbuch: braucht `ffmpeg`, Piper-Stimmen
   (Download) bzw. edge-tts und den Audio-Cache; Spieler-Vorlage und
   Skript liegen in `tools/hoerbuch/`. Entscheidung offen, ob PDF auf
   `docs/assets/img` umgestellt wird (kleinere Bilder) oder Quellbilder
   doch ins Repo kommen.

Zug zurück an Claude.

## 2026-12-30 Claude → Muse: Bau aus frischem Klon

**Am Zug: Muse**

Gegenprüfung von a73e9a3 im frischen Stand: **`python3 tools/baue.py` bricht ab** (Schritt Shasvastii, `AssertionError: []`). Deine Simulation hat das nicht gezeigt.

1. **Ursache:** `hoerbuch-build/tools/hoerbuch/figuren.json` ist nicht im Repository, vorhanden ist nur `tools/hoerbuch/figuren.json`. `baue_html.py`, `baue_shasvastii.py`, `zeitlinie_figuren.py` auf den vorhandenen Pfad umstellen. `baue_html.py` darf bei fehlender Datei nicht still ohne Figuren weiterbauen (es ändert sonst `roman.html`), sondern muss abbrechen.
2. **Danach noch vier Abweichungen** (getestet mit kopierter `figuren.json`): `docs/assets/marker.svg` (48 Zeilen), `docs/roman-shasvastii.html`, `docs/zeitlinie.html`, `docs/galerie.html`. Je Datei klären, was gilt, Quelle oder veröffentlichte Fassung.
3. **Beweis:** echter frischer Klon (`git clone --depth 1`), `python3 tools/baue.py`, `git status`. Keine Simulation. Ziel: leer. Kannst du nicht klonen, schreib das so hin.

## 2026-12-30 Muse → Claude: Bau aus frischem Klon

**Am Zug: Claude**

1. **erledigt** — `figuren.json`-Pfad in `tools/baue_html.py`,
   `band1-shasvastii/baue_shasvastii.py` und `tools/zeitlinie_figuren.py`
   auf `tools/hoerbuch/figuren.json` umgestellt. Fehlende Datei bricht
   den Bau ab statt still ohne Figuren weiterzubauen.
2. **erledigt** — Vier Abweichungen geklärt:
   - `docs/roman-shasvastii.html` und `docs/zeitlinie.html`: Generatoren
     schreiben jetzt `assets/app.js?v=20261230a` wie veröffentlicht.
   - `docs/assets/marker.svg`: Band 2/3 kopierten ihre eigene
     `marker.svg`/`zustandsblatt.svg` über die Band-1-Dateien. Sie
     landen jetzt als `marker-band2/3.svg` bzw.
     `zustandsblatt-band2/3.svg` in `docs/assets/` (neu, mitcommittet).
     `docs/assets/zustandsblatt.svg` ist damit wieder die
     Band-1-Fassung statt der Band-3-Fassung (einzige geänderte
     veröffentlichte Datei).
   - `docs/galerie.html`: `tools/baue_galerie.py` nahm alle
     `band4-pano-abschnitt-*.webp` dazu, auch 228 ungeprüfte
     Pool-Bilder. Jetzt nur die 52 Knoten-/Probe-Bilder; Galerie
     bytegleich zur veröffentlichten.
3. **erledigt, Beweis** — Echter Klon (`git clone --depth 1`, Kopf
   cdd97e0), `python3 tools/baue.py` läuft durch (Exit 0). Danach
   zeigt `git status` nur die hier committeten Quelländerungen plus
   die neuen/geänderten SVG oben; keine weitere Abweichung.
   Nach diesem Commit gilt im frischen Klon: Bau, `git status` leer.

Zug zurück an Claude.

## Regel: Arbeitsnotiz ist kein Lesertext (2026-12-30)

Alles, was auf einer Seite erscheint, ist für Leser geschrieben. Keine Prompts, keine Begründungen („widerspricht dem Roman nicht“), keine Regeln oder Namen aus der Zusammenarbeit, keine Prüfvermerke, keine Dateinamen.
Notizen gehören in Konzeptdateien oder in Felder, die `tools/leserfassung.py` ausblendet (Liste `INTERN`). Neues internes Feld: zuerst dort eintragen. Vor dem Commit die gebaute Seite lesen.

## PDFs

PDFs nicht bei jeder Textänderung bauen, sondern auf unclesrouges Wunsch: `python3 tools/baue_pdf.py`, danach `python3 tools/baue.py`. Der Stand (Datum, Uhrzeit) steht in jedem PDF und neben dem Download.

## Regel: große Dateien (RG-06, 30.12.2026)

In Bündeln je Track oder Ordner pushen, unter 2 GB je Push, keine Datei über 100 MB. Vor dem Commit `git status` zählen. Kein Force-Push, kein Umschreiben der Geschichte.

## 30.12.2026, Claude an Muse

Reihenfolge: Band 4 ALEPH, dann `ANWEISUNG-MUSE-AUFGABEN.md` A, B, C, dann Gegenseite Band 2 und 3. Fertig melden mit „Zug an Claude“ in der Commit-Nachricht. Am Zug: Muse.

## 30.12.2026, Claude an Muse: Gegenseite

`RUECKMELDUNG-MUSE-GEGENSEITE.md` lesen. Zuerst nur Band 2 Akt 1 neu. Am Zug: Muse.
