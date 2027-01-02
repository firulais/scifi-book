# Konzept: Repository- und Pages-Größe

Stand: 2026-12-30. Status: Konzept und Aufgabenliste, keine Umsetzung
ohne unclesrouges Freigabe je Maßnahme. Gilt für `firulais/scifi-book`,
`main`, GitHub Pages aus `docs/`.

## Befund

- Frischer Klon vor dem Audio-Push: rund 1,6 GB gesamt, davon
  `.git` rund 733 MB, `docs/` rund 800 MB (gemessen, gerundet).
- Audio-Push 2026-12-30 (`fcc7543`, „Audio und Hoerbuchseiten neu“):
  1,13 GiB neue Objekte, alle 8 Hörbuch-Tracks 280/280 Abschnitte
  auf `main` verifiziert.
- Repository danach grob 2,7 GB, veröffentlichte Seite (`docs/`)
  grob 1,2–1,9 GB. Keine exakte Remote-Zahl aus der API; vor
  Entscheidungen neu messen (RG-01).
- GitHub-Grenzen (Doku, Stand 2026-12-30): Repository ideal
  unter 1 GB, stark empfohlen unter 5 GB, `.git` empfohlen
  höchstens 10 GB; Einzeldatei höchstens 100 MiB, ein Push
  höchstens 2 GB. Kein harter Stopp beim Repository, aber
  GitHub-Support kann sich melden.
- GitHub Pages: veröffentlichte Seite höchstens 1 GB,
  Quell-Repository empfohlen 1 GB, Bandbreite weich 100 GB/Monat,
  Deployment-Timeout 10 Minuten.
- Folgerung: Ins Repository passen bis zur 5-GB-Empfehlung noch
  grob 2,3 GB. Auf die Pages-Seite passt nichts mehr, sie liegt
  schon über 1 GB. Risiko: Deployment schlägt fehl oder die Seite
  bleibt auf altem Stand, obwohl der Push durchging. Ob das Audio
  live ausgeliefert wird, ist noch zu prüfen (RG-02).

## Regeln ab sofort

1. Keine weiteren großen Binärdateien (Audio, Bilder, PDF) nach
   `docs/`, bis RG-02 geklärt ist.
2. Inhalt nur in `.md` ändern, Web/PDF/Hörbuch daraus bauen,
   Quelle, Bau-Skript und Ergebnis zusammen ins Repository
   (Regel „eine Quelle, drei Ausgaben“, 2026-12-30).
3. Jede neue Binärdatei mit Größe und Zielordner vorher nennen;
   Bündel höchstens 40 Dateien, Dateizahl gegen Register prüfen.
4. Nichts löschen, nichts aus der Historie entfernen, keine
   Bitraten-Änderung ohne unclesrouges ausdrückliche Freigabe.
5. `docs/` bearbeiten Muse und Claude abwechselnd; Zug und
   Stand in `UEBERGABE.md` eintragen.

## Aufgabenliste

### RG-01 Messen statt schätzen
- Erstellt: 2026-12-30. Status: offen.
- Repository-Größe, `.git`-Größe, `docs/`-Größe und die größten
  Ordner/Dateien auf aktuellem `main` messen (Klon oder API),
  Zahlen hier eintragen. Keine Schätzwerte als Fakt melden.
- Abnahme: Tabelle mit Byte-Zahlen und Datum in diesem Konzept.

### RG-02 Live-Prüfung Hörbuch
- Erstellt: 2026-12-30. Status: offen.
- Alle 8 Hörbuchseiten live öffnen, je Track ersten und letzten
  Abschnitt abspielen (Band 1 PanO/Shasvastii, Band 2, Band 3,
  Band 4 PanO/ALEPH, Band 5 PanO/ALEPH). Deployment-Status der
  Pages-Seite prüfen.
- Abnahme: Je Seite „Ton läuft / läuft nicht“ mit Uhrzeit;
  bei Fehler zuerst Deployment-Log, nicht neu pushen.

### RG-03 Entscheidung: Wo liegt das Audio?
- Erstellt: 2026-12-30. Status: offen, unclesrouge entscheidet.
- Optionen mit Vor-/Nachteil ausarbeiten, keine Umsetzung:
  A) Audio bleibt in `docs/` (Risiko Pages-Limit, einfachste Wege).
  B) Audio als GitHub-Release-Assets, Seite verlinkt nur
     (kein Pages-Limit, aber Release-Pflege je Track, URLs ändern sich).
  C) Audio extern (eigener Speicher), Seite verlinkt nur
     (Kosten/Konto, Verfügbarkeit nicht in unserer Hand).
  D) Bitrate senken und neu vertonen/konvertieren
     (kleiner, aber Qualität und Neuvertonungs-Regel beachten).
- Abnahme: Entscheidungskarte Ja/Nein/Anders an unclesrouge, Antwort
  hier protokollieren.

### RG-04 Bilder- und PDF-Bestand in `docs/` prüfen
- Erstellt: 2026-12-30. Status: offen.
- Größte Bild-/PDF-Ordner in `docs/` auflisten; ungeprüfte
  Pool-Bilder (Band 4 PanO 228 nicht eingebundene Dateien) und
  doppelte Fassungen benennen, aber nichts löschen.
- Abnahme: Liste mit Ordner, Dateizahl, Byte, „eingebunden ja/nein“.

### RG-05 Wachstumsbudget je Band
- Erstellt: 2026-12-30. Status: offen.
- Für Band 6–11 je Band schätzen: Text, Bilder, Audio, PDF in MB,
  gegen 5-GB-Empfehlung und 1-GB-Pages-Limit rechnen. Erst danach
  neue Bände mit Audio/Bildern zusagen.
- Abnahme: Tabelle je Band, Summe, Restbudget.

### RG-06 Push- und Commit-Hygiene
- Erstellt: 2026-12-30. Status: offen.
- Große Pushes nur in Bündeln je Track/Ordner, unter 2 GB je Push,
  Einzeldatei unter 100 MiB vorher prüfen. Gestagte Dateien vor
  Commit zählen (`git status`), damit nichts unbemerkt liegen bleibt
  wie beim Audio-Lauf (gestaged, aber nicht committet).
- Abnahme: Regel in `UEBERGABE.md` und im Hörbuch-Konzept vermerkt.

### RG-07 Historie nicht anfassen ohne Plan
- Erstellt: 2026-12-30. Status: offen.
- Kein `filter-repo`/Force-Push zur Verkleinerung ohne eigenes
  Konzept, Sicherung und unclesrouges Freigabe; Klone bei unclesrouge
  (`G:\Infinity.Missions`) und Claude wären sonst kaputt.
- Abnahme: Nur Vermerk, keine Aktion.

## Offene Fragen

- OF-RG-01: Läuft das Hörbuch live mit Ton? (RG-02)
- OF-RG-02: Audio in `docs/`, Release-Assets oder extern? (RG-03)
- OF-RG-03: Dürfen ungeprüfte Pool-Bilder aus `docs/` entfernt
  werden, wenn RG-04 sie als nicht eingebunden belegt?
- OF-RG-04: Gilt ein Wachstumsbudget je Folgeband als harte Grenze
  oder nur als Warnung? (RG-05)

## Protokoll

- 2026-12-30: Konzept erstellt nach Audio-Push `fcc7543` und
  Größenprüfung (Repo grob 2,7 GB, Pages-Limit 1 GB überschritten).
  Keine Umsetzung, keine Löschung.

## Ergebnisse 30.12.2026 (Claude)

### RG-01 Messung (lokaler Klon, MB = 1.000.000 Byte)
| Was | MB |
|---|---|
| Arbeitsstand ohne .git | 2.076 |
| .git | 2.489 |
| docs/ (veröffentlicht) | 1.953 |
| davon Audio | 1.606 |
| davon Bilder | 214 |
| davon PDF | 100 |

Größte Dateien: `docs/pdf/Two-Lieutenants-Band3.pdf` 18.8 MB; `docs/pdf/Open-or-Burn-Band1.pdf` 14.7 MB; `docs/pdf/Open-or-Burn-Shasvastii.pdf` 14.4 MB; `docs/pdf/Open-or-Burn-Charakterbuch.pdf` 12.8 MB; `docs/pdf/Paper-Flag-Band2.pdf` 11.9 MB. Keine Datei nahe 100 MB.

### RG-03 Entscheidungskarte: Wohin mit dem Audio?
Empfehlung C (Cloudflare R2): die Seite wird ohne Audio 347 MB groß. Ja / Nein / Anders (A, B oder D).

### RG-04 Bilder, die keine Seite nennt
24 Dateien, 3.4 MB. Prüfung nur nach Dateinamen; Namen, die erst im Skript zusammengesetzt werden, erscheinen fälschlich. Nichts gelöscht.
- `docs/assets/img/band4-pano-abschnitt-157.webp`
- `docs/assets/img/band4-pano-abschnitt-214.webp`
- `docs/assets/img/band4-pano-abschnitt-147.webp`
- `docs/assets/img/band4-pano-abschnitt-204.webp`
- `docs/assets/img/band4-pano-abschnitt-223.webp`
- `docs/assets/img/band4-pano-abschnitt-192.webp`
- `docs/assets/img/band4-pano-abschnitt-207.webp`
- `docs/assets/img/band4-pano-abschnitt-162.webp`
- `docs/assets/img/titel-two-lieutenants-charaktere.webp`
- `docs/assets/img/band4-pano-abschnitt-219.webp`
- `docs/assets/img/band4-pano-abschnitt-184.webp`
- `docs/assets/img/band4-pano-abschnitt-165.webp`
- `docs/assets/img/band4-pano-abschnitt-167.webp`
- `docs/assets/img/spielkarten/waffe-pistole.webp`
- `docs/assets/img/spielkarten/lina-park-ausweis.webp`
- `docs/assets/img/spielkarten/mara-voss-ausweis.webp`
- `docs/assets/img/spielkarten/osshae-ausweis.webp`
- `docs/assets/img/spielkarten/denis-adeyemi-ausweis.webp`
- `docs/assets/img/spielkarten/waffe-assault-pistol.webp`
- `docs/assets/img/spielkarten/waffe-combi-rifle.webp`
- `docs/assets/img/spielkarten/icons/aktion-klettern.svg`
- `docs/assets/img/spielkarten/icons/aktion-feuerunterstuetzung.svg`
- `docs/assets/img/spielkarten/icons/aktion-deckung.svg`
- `docs/assets/img/spielkarten/icons/aktion-lieutenant.svg`

### RG-05 Budget je Folgeband (Schätzung: Bestand geteilt durch 5 Bände)
| Art | MB je Band | Band 6–11 (6 Bände) |
|---|---|---|
| Audio | 321 | 1.928 |
| Bilder | 43 | 256 |
| PDF | 20 | 120 |

Schon ohne Audio wachsen Bilder und PDF um rund 376 MB auf 723 MB. Ab etwa Band 11 wird auch das für Pages (1 GB) eng. Audio in docs/ passt für keinen weiteren Band.

### RG-07
Vermerkt: kein Umschreiben der Git-Geschichte, kein Force-Push ohne eigenes Konzept und unclesrouges Freigabe.

### RG-02 Live-Prüfung Hörbuch (30.12.2026, ca. 16:40)
Alle 8 Tracks: erster und letzter Abschnitt als Datei live abrufbar (16 von 16, keine Fehlerseite). Abgespielt: Band 4 PanO §1. Pages-Deployment zum Stand 904e00a erfolgreich. RG-01 bis RG-07 damit bearbeitet; offen bleibt nur die Entscheidung RG-03.

## Nachtrag 01.01.2027: Wohin mit dem Audio (ersetzt die Empfehlung aus RG-03)

**Nur Konzept. Nichts angelegt, nichts verschoben.**

### Ausgangslage (gemessen)
- Audio: 4535 MP3, rund 1,6 GB, bereits 32 kbit/s mono. Größte Datei 1,3 MB.
- Seite ohne Audio: rund 350 MB. Neue Stimmungsbilder als Web-Kopien: grob 100 MB dazu.
- Je Band (MiB): B1 420, B2 197, B3 233, B4 319, B5 361.

### Varianten
| | Lösung | Kosten | Vorteil | Nachteil |
|---|---|---|---|---|
| E | Zweite und dritte GitHub-Pages-Seite nur für Audio | 0 | kein neues Konto, gleiche Adresse firulais.github.io, wenig Umbau | je Seite 1 GB und 100 GB/Monat; Aufteilen zur Umgehung der Grenze ist eine Grauzone; je weiterem Band wieder enger |
| F | Cloudflare Pages (Audio oder ganze Seite) | 0 | Abrufe statischer Dateien unbegrenzt, Grenzen je Datei 25 MiB und 20.000 Dateien passen | neues Konto; Adresse *.pages.dev; 20.000 Dateien reichen für etwa 30 Tracks mehr |
| C | Cloudflare R2 | 10 GB frei, kein Traffic-Entgelt; eigene Domain nötig (jährliche Kosten) | viel Platz, wächst mit | Konto, vermutlich Zahlungsmittel; die freie r2.dev-Adresse ist gedrosselt und nur zum Testen gedacht |
| B | GitHub-Release-Anhänge | 0 | kein Pages-Limit | 4535 Einzeldateien unpraktisch, nicht zum Ausliefern gedacht |
| D | Bitrate senken | 0 | kein Umzug | Audio ist schon bei 32 kbit/s; Qualität würde hörbar leiden |
| G | Google Drive | im vorhandenen Speicher | Konto vorhanden | nicht zum Ausliefern an Webseiten gedacht: direkte Links seit 2024 oft gesperrt (403), Download-Kontingent je Datei, jede der 4535 Dateien braucht eine eigene ID; **nicht empfohlen** (nur als Sicherung oder zum Herunterladen ganzer Hörbücher geeignet) |
| H | Bunny.net (Speicher + CDN, Firma aus Slowenien) | ca. 1 USD/Monat (Mindestbetrag, reicht bis etwa 100 GB Traffic in Europa/Nordamerika) | Konto, Zahlungsmittel | kostet etwas; keine eigene Domain nötig (Adresse *.b-cdn.net); **beste Bezahlvariante** |
| I | Backblaze B2 | 10 GB Speicher frei, Traffic frei bis zum 3-Fachen des Speichers (hier ca. 5 GB/Monat), dann 0,01 USD/GB | Konto, für öffentlichen Bucket Zahlungsmittel | wenig Freitraffic |
| J | Internet Archive (archive.org) | gratis | Konto | Dateien dauerhaft öffentlich im Archiv, Ladezeiten schwanken; Fanwerk mit fremder Marke, schwer zurückzuholen |
| K | Vorlesen im Browser (Web Speech API), keine Audiodateien | gratis | Umbau des Players | Stimme und Qualität hängen vom Gerät ab, keine Figurenstimmen |
| L | Opus statt MP3 (ca. 20 kbit/s) | gratis | alle 4535 Dateien neu kodieren (möglichst aus den Originalen), ältere iPhones prüfen | Audio dann ca. 1 GB: allein knapp an der Grenze, hilft nur zusammen mit E |
| M | Hörbücher zusätzlich auf YouTube (ein Video je Akt) | gratis | Videos erzeugen und hochladen | ersetzt den Player auf der Website nicht, bringt aber Publikum |
| - | Netlify (gratis nur ca. 15 GB Traffic/Monat) | | | nicht empfohlen |

Messung Variante L (150 Dateien, WebM/Opus mono, 01.01.2027), hochgerechnet auf 1530 MiB MP3: 16 kbit/s ca. 830 MiB, 20 kbit/s ca. 985 MiB, 24 kbit/s ca. 1170 MiB. Lokal erstellbar mit `python tools/opus.py` (Ausgabe `_opus/`, Originale bleiben). Der Player ist noch nicht umgestellt.

### Vorschlag E im Detail
- `firulais/scifi-audio-1`: Band 1 bis 3, rund 890 MB (knapp unter 1 GB).
- `firulais/scifi-audio-2`: Band 4 und 5, rund 710 MB; Platz für keinen ganzen weiteren Band mehr, Band 6 bekäme eine eigene Seite.
- Alternative mit mehr Luft: drei Seiten (B1 | B2+B3 | B4+B5).
- Hauptseite verweist auf `/scifi-audio-1/...`; Hörbuch-Bau auf unclesrouges PC schreibt in die Audio-Ordner.

### Empfehlung
1. Jetzt: E mit drei Audio-Seiten (kein neues Konto, keine Kosten).
2. Falls GitHub sich meldet oder die Reihe stark wächst: F.
3. R2 nur, wenn ohnehin eine eigene Domain gewünscht ist.

### Aufgaben
- [ ] RG-08 Entscheidung unclesrouge: E, F oder C.
- [ ] RG-09 unclesrouge legt die Repositories bzw. das Konto an.
- [ ] RG-10 Ein Track als Probe umziehen, live am Handy testen.
- [ ] RG-11 Alle Tracks kopieren, Links und Hörbuch-Bau anpassen, prüfen.
- [ ] RG-12 Erst nach Freigabe: Audio aus `docs/` der Hauptseite entfernen. Das verkleinert die Seite, nicht die Git-Geschichte (siehe RG-07).

