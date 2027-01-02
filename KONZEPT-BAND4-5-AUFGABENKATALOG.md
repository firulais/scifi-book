# Aufgabenlisten-Katalog Band 4 und 5 — wie Band 1–3

Stand: 2026-12-29. Nur Katalog: keine Manuskripte, Missionen, Bilder,
Web- oder PDF-Dateien werden durch diese Datei geändert.
Grundlagen: `KONZEPT-SAMMLUNG-ARBEITSLISTE.md` (Codes SF-00 bis SF-05,
SF-K01 bis SF-K14), `hoerbuch-build/KONZEPT-FOLGEBAENDE.md`,
`hoerbuch-build/KONZEPT-BAND4.md`, `hoerbuch-build/KONZEPT-BAND5.md`,
`hoerbuch-build/KONZEPT-ARMY-LISTEN.md`, `hoerbuch-build/KONZEPT-HOERBUCH.md`.
Arbeitsregel wie bisher: Konzept, offene Fragen mit unclesrouge klären,
dann ohne weitere Fragen abarbeiten. Codes stabil, nicht umnummerieren,
nicht wiederverwenden. Status und Datum bei jeder Änderung nachtragen.

## 1. Maßstab Band 1–3 (Soll je Band)

| Deliverable | Soll wie Band 1–3 |
|---|---|
| Roman | 280 nummerierte Abschnitte je Track, 5 Akte à 56 Abschnitte, Default-Haupttrack 100 (20 je Akt), übrige 180 Abschnitte als Verzweigungen; Graphprüfung 280/280 erreichbar, 0 Sprünge ins Leere |
| Tracks | Zwei Sichten, beide mit Menschen, Zielen, Preis (Band 1: PanO 280 + Shasvastii 280; Band 4/5: PanO + ALEPH SSS) |
| Missionen | 5 Missionen (eine je Akt), Briefing je Seite getrennt, Ziele abhakbar (`- ☐ Text — N Punkte`), Classified verdeckt, max. 11 Punkte je Mission, 55 Kampagne, „Mission N am Tisch“ (wer/Aktion/Wurf/erfüllt wann), SVG-Karte je Mission, Ziele auf der Mittellinie |
| Charakterbuch | Erweiterung statt neues Buch: jede neue Figur voll (Name, Werdegang gut/schlecht und warum sie statt Kollege, Hierarchie drei Stufen über/unter bzw. Abhängigkeiten, „Roman: <Bandtitel>:“, Freizeit, Zeitlinie-Abschnitt), 3 Bilder je Figur (Referenz/Stimmung/Freizeit), Hierarchie-Namen verlinkt |
| Army-Listen | 5 Missionen × 2 Teams × 2 Punktgrößen (300 und 150) = 20 Listen je Band in `LISTEN.json` (Code, Punkte, SWC, Datum, Army-Version), QR im PDF, Knopf + Code in HTML; jedes Listenmitglied bekommt ein volles Charakter-Sheet, gleiche Figur nur ein Sheet |
| Bilder | 1 Stimmungsbild je Abschnitt (280 je Track) mit Bildunterschrift, Figuren-Referenzbilder bei der Erzeugung mitgeben, Bildregister führen |
| Hörbuch | Form C Hybrid je Track: 280 Snippets (Haupttext + Entscheidungs-Outro getrennt), Phase 1 Haupttrack 100, Phase 2 Rest 180, Auto-weiter, Spieler mit Text-mitlesen, Auswirkungen, Missions-Zwischenkapiteln, Figuren-Chips; Build lokal bei unclesrouge (`build.bat`), nicht bei Muse |
| Web | Aus denselben `.md` wie die PDFs: Startseite mit Online- und PDF-Knöpfen (Seitenzahl/Größe), Roman je Track, Missionen, Charaktere mit Suche/Filter, Hörbuch-Spieler, Gelesen-Marker, Zustandsblatt automatisch, Erstvorkommen-Register mit Sprunglinks, Lesezeit je Akt, Lightbox überall, dunkel/hell, Handy lesbar |
| PDF | Roman je Track, Missionsbuch, Charakterbuch neu; US Letter zweispaltig 11 pt, Fraktionsfarbe nur Schrift/Linien, Bildunterschriften, Fan-Hinweis, keine Produktionsreste, Roman-PDF für GitHub unter 25 MB |
| Upload | Alles einzeln ins Repository `firulais/scifi-book`, keine ZIP im Repository, HTML unter `docs/`; Upload-Liste je Band, Dateizahl gegen Liste prüfen; Veröffentlichung nur auf unclesrouges ausdrückliches Wort |

## 2. Ist-Stand Band 4/5 (gezählt 2026-12-29)

| Deliverable | Band 4 „No Orders“ | Band 5 „The Licence“ |
|---|---|---|
| Roman PanO | 100 Abschnitte (20/Akt), ca. 18.071 Wörter | 100 Abschnitte (20/Akt), ca. 22.376 Wörter |
| Roman ALEPH | 100 Abschnitte (20/Akt), ca. 19.073 Wörter | 100 Abschnitte (20/Akt), ca. 22.210 Wörter |
| Verzweigungen | Keine: nur Haupttrack, 180 Abschnitte je Track fehlen | Keine: nur Haupttrack, 180 Abschnitte je Track fehlen |
| Missionen | `missionsbuch-band4/MISSIONSBUCH-BAND4.md`, 5 Missionen, 5 SVG | `missionsbuch-band5/MISSIONSBUCH-BAND5.md`, 5 Missionen, 5 SVG |
| Figuren | `band4/FIGUREN.md`: 13 Sheets (PanO 8, ALEPH SSS 5) | `band5/FIGUREN.md`: Kurzliste, keine vollen Sheets |
| Army-Listen | Kein `band4/LISTEN.json` | Kein `band5/LISTEN.json` |
| Bilder | 4 WebP (Titel, Sela, Team, Zivilistin/June/Cube), keine Abschnittsbilder | 4 WebP (Titel, Sela, Team, June/Lina/Cube), keine Abschnittsbilder |
| Hörbuch | Kein Manuskript/Build für Band 4 | Kein Manuskript/Build für Band 5 |
| Web/PDF | 100-Abschnitte-Fassung in `pages-upload/docs/` (`roman4.html`, `roman4-aleph.html`, `missionen4.html`, `charaktere4.html`, 3 PDFs) — Vorstufe, nicht Endabnahme | 100-Abschnitte-Fassung in `pages-upload/docs/` (`roman5.html`, `roman5-aleph.html`, `missionen5.html`, `charaktere5.html`, 3 PDFs) — Vorstufe, nicht Endabnahme |
| Upload-Liste | `band4/UPLOAD-LISTE.md` (Vorstufe) | `band5/UPLOAD-LISTE.md` (Vorstufe) |

## 3. Schranken vor jeder Umsetzung

- B45-00.01 Umfang entscheiden: 280 Abschnitte **je Track** wie Band 1
  (560 je Band, dieser Katalog) oder 280 je Band wie Band 2/3.
  Status: offen, Schranke vor B4-02/B5-02. Abnahme: unclesrouges Entscheidung
  hier und in `KONZEPT-BAND4.md`/`KONZEPT-BAND5.md` eingetragen.
- B45-00.02 Titel bestätigen: Band 4 „No Orders“, Band 5 „The Licence“
  (in Umsetzungs-Bibeln gesetzt, in `KONZEPT-BAND4.md` B4-06 noch offen).
  Status: offen. Abnahme: Titel vor Bau geklärt, keine Umbenennung danach.
- B45-00.03 Offene Konzeptfragen Band 4 mit den Defaults der
  `band4/UMSETZUNG-BIBEL.md` abgleichen (B4-09 Lina stirbt Akt 3,
  B4-16 Tomas-Behandlung, B4-17 SSS, B4-18 Cube-Lizenz): Konzept sagt
  „Vorschläge, noch nicht entschieden“, Bibel setzt sie als Default.
  Status: offen. Abnahme: je Frage entschieden/verworfen vermerkt,
  Konzept und Bibel widersprechen sich nicht mehr.
- B45-00.04 Gesamtfreigabe Band 4/5 durch unclesrouge (wie SF-00.08).
  Status: offen. Abnahme: Freigabe mit Datum hier eingetragen; vorher
  nur Konzepte/Kataloge, keine Manuskript-Erweiterung.
- B45-00.05 Reihenfolge festhalten: Text → Prüfung → Charakterbuch/Army
  → Bilder → Web/PDF → Upload → Hörbuch ganz hinten (SF-K14 wartend,
  Neuvertonung erst, wenn alle Korrekturen eingearbeitet sind).
  Status: festgelegt. Abnahme: kein Hörbuch-Build vor Text-Freeze.

## 4. Band 4 „No Orders“ — Aufgaben

### Phase B4-01 Konzept und Vorbereitung
- B4-01.01 Kapitelplan je Track: 5 Akte à 56 Abschnitte, Verzweigungen,
  Konvergenz, Ausgangsstufen (Vorschrift/Preis/Samen/Asche) als Brücke
  zu Band 5. Status: teilweise (Aktbogen in `UMSETZUNG-BIBEL.md`).
  Abnahme: Plan deckt 280 Abschnitte je Track ab, Default-Weg 100 steht.
- B4-01.02 Erstvorkommen-Register Band 4 (ORC, schwere Infanterie,
  ALEPH/SSS, Cube, Coup de Grâce u. a.). Status: offen.
  Abnahme: jede Erklärung am ersten Haupttrack-Auftritt, Registerzahlen
  gegen Haupttrack geprüft, Sprunglinks `#abschnitt-N`.
- B4-01.03 Zustandsblatt Band 4 mit Erklärung „Was bedeutet das?“ je
  Wert, Wirkungen in eckigen Klammern maschinell übernehmbar.
  Status: offen. Abnahme: kein Wert ohne Erklärung, Auto-Übernahme
  je Track getrennt getestet.
- B4-01.04 Statisten-Sätze je Akt/Mission (Verstärkung als „sie“,
  keine Einheit festgelegt), beide Tracks. Status: offen.
  Abnahme: mindestens ein Satz je Akt und Sicht, Anwesenheit ohne Namen.

### Phase B4-02 Romantext (280 Abschnitte je Track)
- B4-02.01 PanO-Track von 100 auf 280 Abschnitte erweitern
  (180 Verzweigungen, Akt 1–5: Die Stellung, Enge Tür, Cube,
  Unterschrift, Zivilistin). Status: teilweise (100/280).
  Abnahme: 280/280 nummeriert, Szenen mit Dialog/Gedanken/Preis,
  18+, Kampf Anfang und Ende, kein Tod ohne Namen.
- B4-02.02 ALEPH-Track (Sela Armitage, SSS) von 100 auf 280 erweitern.
  Status: teilweise (100/280). Abnahme: wie B4-02.01; ALEPH als
  verbündeter Gegner mit Namen, Ziel, Preis, politischen Folgen.
- B4-02.03 Würfelstellen: nur Missionslage, W20 ≤ WIP, +3 je Vorteil
  (max. +6), −3 je Alarmstufe über 1, keine festen Erschwernisse.
  Status: teilweise (im Haupttrack gesetzt). Abnahme: jede Würfelstelle
  nennt Figur und WIP, keine Zielzahl, ohne Würfel lesbar.
- B4-02.04 Graphprüfung als Programm (`PRUEFUNG.md` wie Band 2/3).
  Status: offen. Abnahme: 280/280 erreichbar je Track, 0 Sprünge ins
  Leere, Default-Haupttrack 100, je Akt 20, Wortzahlen ausgewiesen.

### Phase B4-03 Prüfung
- B4-03.01 100-Punkte-Review (`REVIEW.md` wie Band 2/3): Menschen,
  Dialoge, Preis, Wege, Welt, Sprache, keine Plastik-Menschen.
  Status: offen. Abnahme: Review mit Punkten und Korrekturliste.
- B4-03.02 Quellen-/Begriffsprüfung (ORC, SSS, Cube, Swiss Guard als
  Horizont) gegen aktuelle Army-/Hintergrunddaten, Stand 2018 nicht
  ungeprüft übernehmen. Status: offen. Abnahme: Befunde mit Quelle,
  keine kopierten Regeltexte/Artworks.
- B4-03.03 Korrekturen sammeln und einarbeiten, erst auf „umsetzen“.
  Status: offen. Abnahme: geänderte Abschnitte gelistet (Grundlage
  für spätere Neuvertonung, SF-K14).

### Phase B4-04 Missionen
- B4-04.01 Fünf Missionen gegen Learnings Band 1 abnehmen: Ziele
  Mittellinie (Abstände auf SVG nachgemessen, 20 px = 1″), je Ziel
  wer/Aktion/Wurf/erfüllt wann, kein geschenkter Punkt, Vorteile
  gleich viele je Seite, Classified prüfbar, Karte = Text.
  Status: teilweise (Missionsbuch + 5 SVG vorhanden, nicht abgenommen).
  Abnahme: Checkliste je Mission bestanden, Testspiel Anfänger ohne
  Rückfragen oder ehrlich „kein Playtest, nicht balanciert“.
- B4-04.02 Briefings je Seite getrennt (Briefing PanOceania /
  Briefing ALEPH SSS), Ziele als `- ☐ Text — N Punkte`, Classified
  verdeckt, max. 11/55, Spielanleitung am Anfang.
  Status: teilweise. Abnahme: HTML-Kästchen und PDF-Kästchen aus
  derselben `.md`, „Mission abgeschlossen“ zählt einmal ins Zustandsblatt.
- B4-04.03 Maras Spielkarten: ORC Troop Lieutenant (Akt 1–4) und
  Zivilistin (Akt 5) nach Osshae-Schema, Fusilier-Karte bleibt für
  Band 1–3. Status: offen (Werte nicht erfunden). Abnahme: echte
  Werte/Punkte/SWC aus aktuellen Army-Daten geprüft, Datum vermerkt.

### Phase B4-05 Charakterbuch
- B4-05.01 Neue Figuren voll aufnehmen (Sela Armitage, Kian Osei,
  Prisha Nair, DAK-7, Milo Ferreira, June Alvarez u. a.),
  bestehende mit „Roman: No Orders:“-Abschnitt fortschreiben.
  Status: teilweise (13 Sheets in `band4/FIGUREN.md`, nicht im
  Charakterbuch). Abnahme: je Figur Werdegang, Hierarchie/Abhängigkeiten,
  Freizeit, Zeitlinie; keine Dubletten.
- B4-05.02 Drei Bilder je Figur (Referenz/Stimmung/Freizeit) mit
  Bildunterschriften. Status: offen (4 Bandbilder vorhanden).
  Abnahme: Dateinamen im Sheet eingetragen, keine Platzhalter-Links,
  Abweichungen ehrlich benannt.
- B4-05.03 A5-Spielkarten der Missionsfiguren aus den Sheets
  („Was kann ich jetzt tun?“, echte Werte, Sheet ist einzige Quelle).
  Status: offen. Abnahme: Karte je Listenfigur, Zivilisten/Auto-Player
  als Zivil-Karte (nie Ziel, nie Schild).

### Phase B4-06 Army-Listen
- B4-06.01 Besetzungslisten je Mission (Figur = Einheit/Rolle),
  PanO und ALEPH SSS. Status: offen.
  Abnahme: Besetzung deckt Missionsfiguren plus Statisten-Verstärkung.
- B4-06.02 20 Listen (5 Missionen × 2 Teams × 300/150 Punkte) bauen,
  Codes in `band4/LISTEN.json`. Status: offen (keine Datei).
  Abnahme: jeder Code einmal in Web-Army geöffnet, Punkte/SWC gegen
  Datei geprüft, Datum/Army-Version je Liste, QR lokal erzeugt.
- B4-06.03 Charakter-Sheet je Listenmitglied (voll wie Romanfiguren),
  Slot-Zuordnung ohne Dubletten. Status: offen.
  Abnahme: jeder Slot zugeordnet, Sheet in Missions-HTML und PDF-Anhang.

### Phase B4-07 Bilder Roman
- B4-07.01 280 Stimmungsbilder PanO + 280 ALEPH, Referenzbilder der
  Figuren mitgeben, Bildregister und Bildunterschriften.
  Status: offen (0/560). Abnahme: Register vollständig, kein Bild
  dreimal, Zuschnitt Handy und PC geprüft, Rohdateien nicht blind committen.

### Phase B4-08 Web und PDF
- B4-08.01 Web neu bauen aus denselben `.md`: Start-Karten mit
  Online-/PDF-Knöpfen, `roman4.html`, `roman4-aleph.html`,
  `missionen4.html`, `charaktere4.html`, Figuren-Chips je Abschnitt,
  Lightbox, Gelesen-Marker, Lesezeit je Akt, Spotify-Embeds je Akt
  (Playlists stellt unclesrouge zusammen). Status: teilweise (Vorstufe
  100 Abschnitte in `pages-upload/docs/`). Abnahme: live wie Leser auf
  Handy und PC durchgeklickt, keine internen Konzepttexte, keine
  veralteten Titel/Zähler.
- B4-08.02 PDFs neu bauen: Roman PanO, Roman ALEPH, Missionsbuch,
  Charakterbuch erweitert. Status: teilweise (Vorstufe vorhanden).
  Abnahme: US Letter zweispaltig 11 pt, Bildunterschriften, Fan-Hinweis,
  keine Produktionsreste (`[?]`, Zwischenüberschriften), Roman-PDF < 25 MB,
  Seitenzahlen/Größen auf Startseite stimmen.

### Phase B4-09 Upload
- B4-09.01 Upload-Liste Band 4 fortschreiben (Text, Missionen, SVG,
  Bilder, HTML `docs/`, PDFs `docs/pdf/`, Tools), einzeln hochladen,
  keine ZIP. Status: teilweise (`band4/UPLOAD-LISTE.md` Vorstufe).
  Abnahme: Dateizahl hochgeladen = Liste, Live-Seite geprüft,
  Commit ≠ Release ≠ Publikation; Publikation nur auf unclesrouges Wort.

### Phase B4-10 Hörbuch (ganz hinten, nach Text-Freeze)
- B4-10.01 Hörbuch-Manuskript je Track aus Roman erzeugen
  (Haupttext/Outro getrennt), Aussprache-Liste Band 4 festlegen
  (Sela Armitage, SSS, ORC, Coup de Grâce u. a.). Status: offen/wartend.
  Abnahme: 280 Snippets je Track, Romantext unverändert.
- B4-10.02 Spieler-Seiten `hoerbuch4.html` / `hoerbuch4-aleph.html`
  wie Band 1 (Auto-weiter, Text-mitlesen, Auswirkungen,
  Missions-Zwischenkapitel, Figuren-Chips, Ambient-Loops je Akt).
  Status: offen/wartend. Abnahme: Default läuft 1–280 über 100
  Abschnitte, Abbiegen möglich, Weiterhören lokal gespeichert.
- B4-10.03 Lokaler Build bei unclesrouge: Phase 1 Haupttrack 100 je Track,
  Prüfung durch unclesrouge, Phase 2 Rest 180 je Track; eine kopierbare
  Zeile (`build.bat`). Status: wartend (SF-K14-Regel).
  Abnahme: Dauerprüfung/Stichproben, ehrlich „nicht Satz für Satz
  gegengehört“, keine Audiodateien/Cache/Modelle im Git.

## 5. Band 5 „The Licence“ — Aufgaben

Gleiche Phasen und Abnahmen wie Band 4 (B4-01 bis B4-10), Codes B5-*.
Unterschiede und Ist-Stand:

### Phase B5-01 Konzept und Vorbereitung
- B5-01.01 Kapitelplan je Track (Akt 1 Die Lizenz, 2 Die Garde,
  3 Der Name, 4 Der Preis, 5 Porto Azul), Brücke aus Band-4-Default
  (Linas Cube, Lizenz gegen Swiss-Guard-Dienst). Status: teilweise
  (`band5/UMSETZUNG-BIBEL.md`). Abnahme: wie B4-01.01; Band 5 setzt
  Band-4-Default voraus, das steht ehrlich im Buch.
- B5-01.02 Erstvorkommen-Register Band 5 (Swiss Guard, Heiliger Stuhl,
  Wiederbelebungslizenz, Tarnung schwere Rüstung u. a.).
  Status: offen. Abnahme: wie B4-01.02.
- B5-01.03 Zustandsblatt Band 5 (Lizenzstand, Ruf Kirche/ALEPH/PanO,
  Gedenkliste) mit Erklärungen. Status: offen. Abnahme: wie B4-01.03.
- B5-01.04 Statisten-Sätze je Akt/Mission, beide Tracks.
  Status: offen. Abnahme: wie B4-01.04.

### Phase B5-02 Romantext (280 Abschnitte je Track)
- B5-02.01 PanO-Track (Mara als Swiss Guard Lieutenant) 100 → 280.
  Status: teilweise (100/280). Abnahme: wie B4-02.01; Glaube/Kirche
  als Grund, nicht nur Rang; Lizenzwahl Akt 5 als Kipppunkt.
- B5-02.02 ALEPH-Track (Sela Armitage, SSS) 100 → 280.
  Status: teilweise (100/280). Abnahme: wie B4-02.02.
- B5-02.03 Würfelstellen W20 ≤ WIP, nur Missionslage.
  Status: teilweise. Abnahme: wie B4-02.03.
- B5-02.04 Graphprüfung `PRUEFUNG.md`. Status: offen.
  Abnahme: 280/280 je Track, 0 ins Leere, Haupttrack 100 (20/Akt).

### Phase B5-03 Prüfung
- B5-03.01 100-Punkte-Review. Status: offen. Abnahme: wie B4-03.01.
- B5-03.02 Quellen-/Begriffsprüfung (Swiss Guard, Lizenz, SSS) gegen
  aktuelle Daten. Status: offen. Abnahme: wie B4-03.02.
- B5-03.03 Korrekturen sammeln/einarbeiten, geänderte Abschnitte listen.
  Status: offen. Abnahme: wie B4-03.03.

### Phase B5-04 Missionen
- B5-04.01 Fünf Missionen gegen Learnings Band 1 abnehmen.
  Status: teilweise (Missionsbuch + 5 SVG, Kurzfassung 134 Zeilen,
  nicht abgenommen). Abnahme: wie B4-04.01, inkl. Auto-Player
  (Lizenzrat Noemi Sartor, Caspar Vane, Ibarra-Audit) mit Marker,
  Aktion und Wirkung oder streichen.
- B5-04.02 Briefings je Seite, Ziele abhakbar, Classified verdeckt,
  max. 11/55. Status: teilweise. Abnahme: wie B4-04.02.
- B5-04.03 Maras Swiss-Guard-Spielkarte (schwere Rüstung + Tarnung,
  Lieutenant), ORC- und Fusilier-Karte bleiben gültig.
  Status: offen. Abnahme: echte Werte aus Army-Daten, Datum vermerkt.

### Phase B5-05 Charakterbuch
- B5-05.01 Volle Sheets: neu Pater Anselm Riva, Vera Lindqvist,
  Noemi Sartor, Caspar Vane; bestehende mit „Roman: The Licence:“
  fortschreiben (Mara, Denis, June, Lina als Cube/Gedenkliste, Sela,
  Kian, Prisha, DAK-7, Milo). Status: offen (nur Kurzliste
  `band5/FIGUREN.md`). Abnahme: wie B4-05.01.
- B5-05.02 Drei Bilder je Figur mit Unterschriften.
  Status: offen (4 Bandbilder vorhanden). Abnahme: wie B4-05.02.
- B5-05.03 A5-Spielkarten der Missionsfiguren aus den Sheets.
  Status: offen. Abnahme: wie B4-05.03.

### Phase B5-06 Army-Listen
- B5-06.01 Besetzungslisten je Mission (Swiss Guard/PanO, ALEPH SSS).
  Status: offen. Abnahme: wie B4-06.01.
- B5-06.02 20 Listen (5 × 2 × 300/150) in `band5/LISTEN.json`.
  Status: offen (keine Datei). Abnahme: wie B4-06.02.
- B5-06.03 Charakter-Sheet je Listenmitglied, keine Dubletten.
  Status: offen. Abnahme: wie B4-06.03.

### Phase B5-07 Bilder Roman
- B5-07.01 280 Stimmungsbilder PanO + 280 ALEPH, Register,
  Unterschriften. Status: offen (0/560). Abnahme: wie B4-07.01.

### Phase B5-08 Web und PDF
- B5-08.01 Web neu bauen (`roman5.html`, `roman5-aleph.html`,
  `missionen5.html`, `charaktere5.html`, Start-Karten, Chips, Lightbox,
  Gelesen, Lesezeit, Spotify je Akt). Status: teilweise (Vorstufe
  100 Abschnitte in `pages-upload/docs/`). Abnahme: wie B4-08.01.
- B5-08.02 PDFs neu bauen (Roman PanO/ALEPH, Missionsbuch,
  Charakterbuch). Status: teilweise (Vorstufe vorhanden).
  Abnahme: wie B4-08.02.

### Phase B5-09 Upload
- B5-09.01 Upload-Liste Band 5 fortschreiben, einzeln hochladen,
  Dateizahl prüfen, live prüfen. Status: teilweise
  (`band5/UPLOAD-LISTE.md` Vorstufe). Abnahme: wie B4-09.01.

### Phase B5-10 Hörbuch (ganz hinten, nach Text-Freeze)
- B5-10.01 Hörbuch-Manuskript je Track, Aussprache-Liste Band 5
  (Anselm Riva, Vera Lindqvist, Noemi Sartor, Caspar Vane u. a.).
  Status: offen/wartend. Abnahme: 280 Snippets je Track.
- B5-10.02 Spieler-Seiten `hoerbuch5.html` / `hoerbuch5-aleph.html`,
  Ambient je Akt. Status: offen/wartend. Abnahme: wie B4-10.02.
- B5-10.03 Lokaler Build bei unclesrouge, Phase 1 Haupttrack 100 je Track,
  Phase 2 Rest 180 je Track. Status: wartend (SF-K14-Regel).
  Abnahme: wie B4-10.03.

## 6. Reihenfolge und ehrliche Grenzen

1. B45-00 Schranken klären (Umfang, Titel, Konzeptfragen, Freigabe).
2. Band 4 komplett (B4-01 bis B4-09), dann Band 5 (B5-01 bis B5-09);
   Band 5 baut auf Band-4-Default, also keine Band-5-Textänderung,
   die Band 4 widerspricht, ohne beide zu prüfen.
3. Hörbuch B4-10/B5-10 erst nach Text-Freeze beider Bände und nach
   SF-K14 (Neuvertonung geänderter Abschnitte Band 1–3 wartet, bis
   alle Korrekturen drin sind).
4. Kein Playtest heißt nicht balanciert; Bilder nicht jedes endgeprüft;
   Synthese ist kein Schauspieler; Army-Werte vor Rollout gegen
   aktuelle Army-Version prüfen. Diese Grenzen stehen in den Büchern.
5. Gratis, nicht-kommerziell, klar inoffiziell, Autor unclesrouge,
   eigener Text/eigene Bilder, keine offiziellen Logos/Artworks/
   Regeltexte, Quellen lokal außerhalb des Repositorys, kein Verkauf.
