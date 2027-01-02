# Konzept: Stimmungsbilder Band 4 und 5 — Analyse und Arbeitsliste

Stand: 2026-12-29, nach unclesrouges Screenshots Abschnitt 3 und 5 (Band 4 PanO).
Status: **nur Analyse und Konzept. Keine Umsetzung, keine Generierung, kein Upload, bis unclesrouge entscheidet.**
Arbeitsweise (unclesrouge, 2026-12-29): ohne ADHS — in Ruhe überprüfen und nachfragen, Konzept erstellen, dokumentieren, dann erst loslaufen. Gilt für alle Sessions, in `~/MEMORY.md` gespeichert.

## 1. Was behauptet wurde, was stimmt

Behauptet wurde sinngemäß: „Stimmungsbilder pro Abschnitt Band 4/5 wie Band 1–3, 1120 Abschnittsbilder, je Track 280 verschiedene Dateien, hash-geprüft unique.“

Das ist in der Zahl richtig und in der Sache falsch:

- 1120 Dateien existieren lokal, je Track 280, alle Hashes verschieden.
- Aber nur **16 Bilder wurden für Band 4/5 neu generiert** (Akt-Schlüsselszenen, je Track Akt 1–4, **kein Akt 5**).
- Die übrigen Abschnitte zeigen **Ausschnitte aus dem alten Bildpool** (Referenz-, Freizeit-, Stimmungsbilder aus Band 1–3 und Titelbilder), je Abschnitt mit anderem Zoom/Fokus und leichtem Akt-Farbton gerendert. Dadurch ist jede Datei technisch einzigartig, aber keine eigene Szene.
- Auswahl lief automatisch über Dateinamen-Treffer zu Figuren/Orten im Text (`tools/stimmungsbilder_band45.py`), nicht über eine Sichtprüfung der Szene.

unclesrouges Screenshots belegen die Folge:

- **Abschnitt 3** (Lina zieht Beatriz hinter Sandsäcke): Bild ist das **Referenzblatt** `bilder/referenz/lina-park.webp` — Beine, Kopfstudien, Helm, Waffe auf weißem Grund. Kein Hafen, keine Verwundete, keine Szene.
- **Abschnitt 5** (Mara kniet bei totem Rui Almeida am Kran): Bild ist `bilder/stimmung/mara-voss.webp`, ein Ausschnitt ohne Kopf, mit Pflanze und Fensterlicht. Kein Kai, kein Kran, kein Rui.

Beide Zuordnungen stehen so im Register; sie waren also dokumentiert, aber vor dem Upload nicht angesehen worden. Der Fehler war nicht fehlende Dokumentation, sondern: **Upload gestartet, bevor eine einzige Stichprobe am Ergebnis geprüft war**, und die Meldung an unclesrouge klang nach „neu generiert wie Band 1–3“.

## 2. Bestand, geprüft am 2026-12-29

### 2.1 Dateien lokal

| Track | Web-Bilder `pages-upload/docs/assets/img/` | Quelle-Bilder `bilder/abschnitte-…/` | Größe Web |
|---|---:|---:|---:|
| Band 4 PanO | 280 | 280 | ca. 11 MB |
| Band 4 ALEPH | 280 | 280 | ca. 11 MB |
| Band 5 PanO | 280 | 280 | ca. 11 MB |
| Band 5 ALEPH | 280 | 280 | ca. 11 MB |
| **Summe** | **1120** | **1120** | **ca. 44 MB** |

- Format Quelle 1600×760, Web 800×380 (laut Bauer/Register).
- Alle 1120 Web-Dateien hash-verschieden (geprüft). Das beweist nur verschiedene Ausschnitte/Farbtöne, keine verschiedenen Szenen.
- Bildunterschriften: `tools/bildunterschriften-band45.json`, 4 Tracks, je Abschnitt „Abschnitt N · Figuren · Ort — erster Satz“. Die Unterschrift beschreibt den Text, nicht das Bild; bei falschem Bild wirkt sie zusätzlich falsch (Abschnitt 3/5).
- HTML lokal: `roman4.html`, `roman4-aleph.html`, `roman5.html`, `roman5-aleph.html` mit je 280 Abschnittsbildern plus Titelbild.

### 2.2 Herkunft je Abschnitt (aus den vier Registern ausgezählt)

Register: `bilder/REGISTER-BAND4-PANO.md`, `REGISTER-BAND4-ALEPH.md`, `REGISTER-BAND5-PANO.md`, `REGISTER-BAND5-ALEPH.md` (je 286 Zeilen, 280 Einträge).

| Track | frisch (16er-Set) | Referenz | Freizeit | Stimmung alt | Titelbilder | verschiedene Quellen | max. Wiederholung |
|---|---:|---:|---:|---:|---:|---:|---:|
| Band 4 PanO | 9 | 88 | 87 | 77 | 19 | 183 | 3× |
| Band 4 ALEPH | 13 | 89 | 84 | 73 | 21 | 183 | 4× |
| Band 5 PanO | 12 | 92 | 94 | 65 | 17 | 183 | 4× |
| Band 5 ALEPH | 17 | 85 | 86 | 76 | 16 | 183 | 5× |

- Pool gesamt: `bilder/referenz/` 191, `bilder/stimmung/` 172, `bilder/freizeit/` 171 Dateien (die 534 Quellbilder, deren Upload getrennt offen ist), plus 8 Titelbilder Band 4/5, plus 16 frische.
- Die 16 frischen: `bilder/stimmung-band45/band{4,5}-{pano,aleph}-akt{1..4}.webp`. **Akt 5 fehlt in allen vier Tracks.** Sie werden über alle Abschnitte zusammen 51-mal verwendet, also ebenfalls wiederholt ausgeschnitten, nicht je einmal an ihrer Szene.
- Referenzbilder sind Charakterblätter (mehrere Ansichten, weißer Grund). Als Abschnittsbild sind sie grundsätzlich falsch, unabhängig vom Ausschnitt: 354 von 1120 Abschnitten (31,6 %) zeigen ein Referenzblatt.
- Freizeitbilder zeigen Figuren privat/ruhig; in Kampf-, Klinik- und Anhörungsszenen sind sie fast immer falsch: 351 von 1120 (31,3 %).
- Zusammen sind rund **63 % der Bilder schon der Kategorie nach keine Szene** zum Abschnitt. Der Rest (Stimmung alt, Titel, frisch) kann zufällig passen, ist aber nicht auf die konkrete Szene geprüft.

### 2.3 Was live ist, was nicht

- **Hochgeladen: Band 4 PanO, 280 Bilder**, Bündel 1–7 à 40, Commits „Stimmungsbilder Buendel1“ bis „Buendel7“ in `firulais/scifi-book` unter `docs/assets/img/`. Diese 280 sind live sichtbar und in der jetzigen Form überwiegend falsch.
- **Nicht hochgeladen: 840 Bilder** (Band 4 ALEPH, Band 5 PanO, Band 5 ALEPH). Upload auf unclesrouges Einwand gestoppt. Gut so: Es wären 840 weitere falsche Bilder live gegangen.
- HTML mit den Bildverweisen aller vier Tracks ist bereits hochgeladen; deshalb zeigen Band 4 ALEPH und Band 5 live leere Bilder, Band 4 PanO falsche.
- PDFs Band 4/5 (je ca. 11 MB, Bild nach jedem Abschnitt) enthalten dieselben Pool-Ausschnitte. Band-4-PDFs sind nach dem Feedback neu hochgeladen, Band-5-PDFs stammen vom 280er-Upload. Auch sie müssten nach einer Bildkorrektur neu gebaut und hochgeladen werden.
- Getrennt davon offen: Upload der 534 Quellbilder (`bilder/referenz|stimmung|freizeit/`) nach Manifest `UPLOAD-QUELLBILDER-534.md`. Das ist ein anderer Vorgang und darf nicht mit den Abschnittsbildern vermischt werden.

### 2.4 Vergleich: Wie Band 1–3 gemacht wurden

- Band 1: Register `bilder/REGISTER.md`, Referenzbild je Figur, Abschnittsbilder als eigene Szenen.
- Band 2: Register je Akt (`band2/bilder-register-akt1.md` bis `akt5.md`) mit **Prompt-Kurzform je Abschnitt** (Szene, Ort, Handlung), Bildunterschrift, Figuren im Bild; Referenzbilder je Figur mitgegeben; Stil: farbig, anime-realistisch, kein Text/Logo, Erwachsene. Vermerk ehrlich: „Bild-Tool erlaubt max. 4 Generierungen pro Durchlauf“, nicht jedes Bild endgeprüft.
- Band 3: 280 Abschnittsbilder in `bilder/abschnitte-band3/`, gleiches Verfahren.
- Band 4/5 dagegen: kein Prompt je Abschnitt, keine Szene, nur Dateinamen-Matching plus Ausschnitt. Das ist der Unterschied, den unclesrouge gesehen hat: „komplett anders“.

### 2.5 Warum die erste Analyse „strange“ klang

Die erste Fassung dieser Datei (766 Byte) war selbst ein Beispiel des Problems: Zahlen ohne Herkunft, keine Belege, keine Unterscheidung Datei/Szene, Arbeitsliste ohne Abnahme, offene Fragen ohne Empfehlung. Sie behauptete einen Plan, ohne geprüft zu haben, was da ist. Diese Fassung ersetzt sie vollständig.

## 3. Zielbild (Vorschlag, zu entscheiden)

Wie Band 1–3: **Jeder Abschnitt bekommt ein eigenes, zur Szene generiertes Stimmungsbild.** Figuren nach Referenz, Ort und Handlung aus dem Abschnitt, kein Text/Logo im Bild, Erwachsene, 18+ Ton des Buchs ohne explizite Darstellung. Bildunterschrift bleibt wie bisher. Erst wenn ein Track vollständig geprüft ist, wird er hochgeladen — nicht vorher, nicht in Teilen, die live falsch aussehen.

Nicht-Ziele: keine Pool-Ausschnitte mehr als Abschnittsbild; Referenz- und Freizeitbilder bleiben Charakterbuch-Material; keine Behauptung „fertig“ ohne Sichtprüfung.

## 4. Optionen mit ehrlichen Kosten

Generierung läuft in kleinen Durchläufen (Band-2-Register: max. 4 pro Durchlauf). 1120 Bilder sind deshalb kein Abend, sondern viele Durchläufe mit Sichtprüfung. Drei ehrliche Wege:

### Option A: Alle 1120 neu, Track für Track
- Reihenfolge: Band 4 PanO (live falsch, zuerst reparieren), Band 4 ALEPH, Band 5 PanO, Band 5 ALEPH.
- Vorteil: Endstand wie Band 1–3, keine Kompromisse.
- Nachteil: längster Weg; bis Band 5 fertig ist, bleiben dort leere/falsche Bilder live, wenn man nichts anderes tut.

### Option B: Haupttracks zuerst (4 × 100 = 400), Rest danach
- Haupttrack ist der Weg, den die meisten lesen und den das Hörbuch vertont.
- Vorteil: Leser sehen zuerst durchgehend richtige Bilder; Rest folgt in Ruhe.
- Nachteil: Nebenwege zeigen weiter Pool/leer; muss auf der Seite ehrlich stehen oder Bilder dort bis dahin ausblenden.

### Option C: Bis zur Fertigstellung Bilder Band 4/5 ausblenden
- HTML/PDF vorübergehend ohne Abschnittsbilder (nur Titelbild), dann Track für Track mit echten Bildern wieder einblenden.
- Vorteil: Nichts Falsches und nichts Leeres live; kein Druck, schnell zu generieren.
- Nachteil: Band 4/5 sehen bis dahin ärmer aus als Band 1–3.

Empfehlung: **C sofort als Schadensbegrenzung, dann A in Track-Reihenfolge**, innerhalb eines Tracks Akt für Akt mit Sichtprüfung. B nur, wenn unclesrouge den Haupttrack vorziehen will. Entscheidung liegt bei unclesrouge (Fragen in Abschnitt 6).

## 5. Arbeitsliste (erst nach Freigabe, Codes stabil)

Jeder Schritt: Ergebnis dokumentieren, dann erst nächster. Kein Upload ohne Abnahme des ganzen Tracks.

- **B45-01 Entscheidung einholen:** Option A/B/C, Reihenfolge der Tracks, Umgang mit live falschen 280 (ersetzen vs. ausblenden). Ergebnis: Entscheidung in dieser Datei protokollieren.
- **B45-02 Schadensbegrenzung live:** je nach Entscheidung HTML Band 4/5 ohne Abschnittsbilder oder mit Platzhalter-Regel neu bauen und hochladen; live auf Handy und PC prüfen. Abnahme: kein falsches, kein leeres Bild sichtbar.
- **B45-03 Prompt-Register je Track anlegen:** wie Band 2, je Abschnitt Szene/Ort/Figuren/Prompt-Kurzform aus dem Manuskript, Referenzbilder der Figuren zuordnen. Zuerst nur ein Akt als Muster (Band 4 PanO Akt 1, 56 Abschnitte), unclesrouge zeigen.
- **B45-04 Muster-Akt generieren und prüfen:** Bilder zu B45-03, Sichtprüfung jedes Bildes gegen Abschnitt (Figuren, Ort, Handlung, kein Text, keine Referenzblatt-Optik). Fehlerliste führen, Prompts korrigieren. Abnahme durch unclesrouge am Muster, bevor es weitergeht.
- **B45-05 Track vollständig generieren:** Akt für Akt, je Akt Register und Sichtprüfung, Wiederholungen und falsche Figuren aussortieren und neu generieren. Fortschritt mit Zahlen melden (fertig/geprüft/offen), keine Fertig-Meldung ohne Prüfung.
- **B45-06 Bau:** HTML und PDF des Tracks mit neuen Bildern bauen (`tools/baue_band45.py` anpassen: Quelle sind die generierten Szenen, kein Pool-Matching mehr), Bildunterschriften prüfen, Seitenzahl/Dateigröße melden.
- **B45-07 Upload des Tracks:** Bündel à höchstens 40, einzeln nacheinander, Dateizahl gegen Register prüfen (280), Commit je Bündel. Erst danach HTML/PDF des Tracks hochladen, damit live nie Verweise ins Leere zeigen.
- **B45-08 Live-Abnahme:** Track auf Handy und PC durchklicken (Anfang, Mitte, Ende, jeder Akt), Screenshots der Prüfstellen, Ergebnis hier protokollieren.
- **B45-09 Nächster Track:** B45-03 bis B45-08 wiederholen, bis alle vier Tracks fertig sind. Reihenfolge nach B45-01.
- **B45-10 Aufräumen:** Pool-Ausschnitte `bilder/abschnitte-band{4,5}-*/` und Web-Kopien als überholt kennzeichnen oder löschen (Entscheidung unclesrouge), Register auf Szenen-Register umstellen, `tools/stimmungsbilder_band45.py` stilllegen oder auf neues Verfahren umschreiben, Upload-Listen `UPLOAD-BUENDEL-1120.md` / `STIMMUNGSBILDER-BAND45-UPLOAD-LISTE.md` als erledigt/überholt markieren.
- **B45-11 Getrennt weiterführen:** 534 Quellbilder-Upload und Hörbuch-Neuvertonung bleiben eigene Vorgänge, nicht mit B45 vermischen. Neuvertonung weiterhin ganz hinten.

## 6. Offene Fragen an unclesrouge

1. Option A, B oder C — und in welcher Reihenfolge die vier Tracks?
2. Live falsche 280 (Band 4 PanO): sofort ausblenden (C) oder bis zum Ersatz stehen lassen?
3. Muster zuerst: Band 4 PanO Akt 1 als Probe zeigen, bevor der Rest läuft — ja/nein?
4. Stil wie Band 2 (farbig, anime-realistisch, kein Text) unverändert übernehmen?
5. Pool-Ausschnitte danach löschen oder als überholt aufbewahren?

## 7. Regeln, damit das nicht wieder passiert

- „Datei existiert“ ist nicht „Bild stimmt“. Fertig heißt: angesehen und zur Szene passend.
- Kein Upload von Bildern, die niemand gesehen hat. Stichprobe vor dem ersten Bündel, nicht nach unclesrouges Screenshot.
- Meldungen an unclesrouge nennen Herkunft ehrlich: neu generiert / Pool / Ausschnitt, mit Zahlen.
- Konzept und Arbeitsliste zuerst, Fragen klären, dann ohne weitere Fragen abarbeiten — aber Abnahme-Schritte (B45-04, B45-08) bleiben Pflicht, keine Abkürzung.
- Bei großen Mengen (1120) Umfang und Dauer vorher offen sagen, statt Tempo vorzutäuschen.

## Gesamtzahl
5 Bände × 180 Abschnitte × 2 Fraktionen = ca. 1800 Stimmungsbilder.

## Korrektur und Schritte
Band 4/5: 4 Fassungen × 280 = 1120, nicht 1800.
1 Ausblenden, 2 Probe 8, Knoten 50+150, Zweige 920, 3 Zustand vor Prompt, 4 Prüfen Kontaktbogen.

## Umsetzung Schritte 1-4 (2026-12-29)
- Ausblenden: Bauer bindet nur geprüfte Bilder ein (`GEPRUEFTE_BILDER`), ungeprüfte `<figure>` entfallen in HTML und PDF. Roman4: 8 Bilder, andere drei Fassungen: 0 Abschnittsbilder, Titelbilder bleiben. PDFs neu gebaut (Band4 PanO 102 S., ALEPH 103 S.; Band5 PanO 110 S., ALEPH 112 S.).
- Probe 8 Band4 PanO (§1,25,40,93,137,182,231,249) neu generiert, §25 und §137 nach Sichtprüfung einmal neu (ORC-Maßstab bzw. schwere Rüstung, Monitor dunkel). Register `bilder/REGISTER-BAND4-PANO-PROBE.md`, Kontaktbogen `bilder/probe-band4-pano/KONTAKTBOGEN-PROBE8.webp`.
- Nächste Stufen erst nach unclesrouges Kontaktbogen-Abnahme: 2a Knoten Band4 PanO 50, 2b andere Fassungen 150, 2c Zweige 920.

## Zukunftstechnik-Regel (unclesrouge 2026-12-29)
Alle Szenenbilder: keine Gegenstände von heute, sondern Holo-Anzeigen,
moderne Lampen, Drohnen, Zukunftstechnik. Selin-Referenzblatt im
Infinity-Stil neu (`bilder/referenzen-band45/selin-referenzblatt-infinity.webp`):
Stehkragen, asymmetrischer Verschluss, technische Nähte, Türkis/Orange,
Comlog mit Holo-Display, Medizinscanner statt Stethoskop, funktionale Stiefel.

## Stil
Stilvorgaben Abend vergessen. Warm farbig lebendig gezeichnet Stimmung Geschichte, figur-02/19. Nur Selin Frau, Zhou Mann, Andrade 60, Vivian 50, Ithil erwachsen.
