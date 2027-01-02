# Änderungsprotokoll

Jede Änderung wird hier eingetragen, neueste oben. Offenes steht in `AUFGABEN.md`.

## 2027-01-02 (Claude)

| Was | Wo | Commit |
|---|---|---|
| Handy-Menü repariert: Die Umbenennung der Nebenpersonen hatte Anführungszeichen in app.js und im Charakterbuch-Skript zerstört; baue.py bricht jetzt bei kaputtem JavaScript ab | tools/baue_html.py, tools/baue.py, charakterbuch/tools/baue_charakterbuch.py, docs/ | dieser |
| Marketing: die zwei Bilder zum Artikel beschrieben | MARKETING.md | dieser |
| Marketing-Datei angelegt: Artikel im O-12 Podcast, Forum-Beitrag, Ideen | MARKETING.md | dieser |

## 2027-01-01 (Claude)

| Was | Wo | Commit |
|---|---|---|
| Namen in allen Bänden eindeutig gemacht (ungebaut) | KONZEPT-NAMEN-EINDEUTIG.md | dieser |
| Band 5 ALEPH Auswahltexte und Würfelkästen verständlich (nur Quellen) | band5/manuskript-aleph/ | dieser |
| Band 5 PanO Akt 1 verständlich neu geschrieben (nur Quellen) | band5/manuskript-pano/akt1.md | dieser |
| Band 5 ALEPH Akt 5 verständlich neu geschrieben (nur Quellen) | band5/manuskript-aleph/akt5.md | dieser |
| Band 5 ALEPH Akt 4 verständlich neu geschrieben (nur Quellen) | band5/manuskript-aleph/akt4.md | dieser |
| Band 5 ALEPH Akt 3 verständlich neu geschrieben (nur Quellen) | band5/manuskript-aleph/akt3.md | dieser |
| PDF-Bau unter Windows: Schrift aus dem Repo, Dateien als UTF-8 gelesen | tools/baue_pdf.py, tools/schrift/, Bau-Skripte | dieser |
| PDF-Bau robust: fehlende Bilder werden gemeldet, ein Fehler hält die anderen PDFs nicht auf | tools/baue_pdf.py, tools/baue_drei_buecher.py | dieser |
| Band 5 ALEPH Akt 2 in verständlicher Sprache neu geschrieben (nur Quellen) | band5/manuskript-aleph/akt2.md | dieser |
| Karte zeigt die volle Kette bis zur Spitze; altes Feld „Hierarchie“ dort ersetzt (bleibt im Charakterbuch) | tools/baue_hierarchien.py | dieser |
| Hierarchien-Seite und Umfeld auf den Karten (CK-04 bis CK-08) | charakterbuch/HIERARCHIEN.md, tools/baue_hierarchien.py, Menü | dieser |
| CK-11 Karten Riva und Lindqvist; CK-03 Muster Umfeld | CHARAKTERBUCH.md, tools/baue_figuren.py, MUSTER-UMFELD.md | dieser |
| Konzept: Listenfiguren brauchen einen Charakterbuch-Eintrag (CK-11) | KONZEPT-FOLGEBAENDE.md, KONZEPT-CHARAKTERKARTEN-UMFELD.md | dieser |
| Charakterkarten: „Kommt vor in“ mit Links auf die Missionen (CK-01, CK-02). Wirkt erst nach lokalem Bauen | tools/baue_figuren.py | dieser |
| Konzept Charakterkarten: Missionen mit Link, Umfeld, Hierarchien; Regeln für weitere Bände | KONZEPT-CHARAKTERKARTEN-UMFELD.md, KONZEPT-FOLGEBAENDE.md, AUFGABEN.md | dieser |
| Figurenliste: statt der Nummer ein Kreis mit Ausweisbild. Wirkt erst nach lokalem Bauen | tools/baue_figuren.py | dieser |
| Konzept neue Bände: Figurenkästen und Namen antippen im Detail | KONZEPT-FOLGEBAENDE.md, KONZEPT-ROMAN-WORKFLOW.md | dieser |
| Figurenkästen je Abschnitt und Akt in allen 10 Romanseiten, runde Kreise mit Ausweisbildern. Wirkt erst nach lokalem Bauen | tools/figuren.js, tools/baue_figuren.py | dieser |
| Neu: Webseite lokal bauen und veröffentlichen per Doppelklick | build_web.bat, publish_all.bat, README.md | dieser |
| Bau läuft wieder mit Python 3.10 (Backslash in f-Strings entfernt) | tools/spielkarte.py, tools/baue_spielkarten.py | dieser |
| Band 5 ALEPH Akt 1 in verständlicher Sprache neu geschrieben, Würfel zeigt „?“, PDFs neu | band5/manuskript-aleph/akt1.md, tools/wurf.js, docs/, KONZEPT-LESBARKEIT.md | dieser |
| Namen-Overlay umgesetzt: neue Rollen/Beschreibungen und Rufnamen für 99 Figuren, Markierung und Overlay auf 10 Romanseiten | CHARAKTERBUCH.md, tools/baue_figuren.py, tools/baue.py, tools/leserfassung.py, docs/ | dieser |
| Namen-Overlay: Konzept überarbeitet und Layout; Job für die Ausweisbilder (noch nicht mit echtem Civitai gelaufen) | KONZEPT-NAMEN-OVERLAY.md, AUFGABEN*.md, layout-screenshots/, tools/bildprogramm/ausweis.py, build_ausweise.bat | dieser |
| Lesbarkeit 2: Wahlfolgen in ganzen Sätzen, doppelter Wahlblock entfernt, Anleitung nur bei Akt 1, Begriffe erklärt; PDFs neu | Manuskripte, tools/hinweis.py, Bau-Skripte, docs/ | dieser |
| Zeitlinie: Buchinhalte bei den Ereignissen ergänzt | ZEITLINIE.md, docs/zeitlinie.html | dieser |
| Zeitlinie: Abschnitt „Die offiziellen Bücher“ (12 Titel, Jahre als Schätzung) | ZEITLINIE.md, tools/baue_zeitlinie.py, docs/zeitlinie.html | dieser |
| Lesbarkeit: verständliche Seitenköpfe und Vorspanne; 160 Würfelstellen mit Würfelfeld, ein Alarm 1–3 durch Buch und Mission; Spielstand im Web und in den PDFs; Missionsbücher übernehmen alles aus dem Roman; PDFs neu (jetzt mit den freigegebenen Bildern) | Manuskripte, Missionsbücher, tools/wurf.*, Bau-Skripte, docs/ | dieser |
| 723 Bilder aus dem lokalen Lauf gesichtet, 720 ins Web eingebaut (3 unscharfe ausgelassen) | tools/bilder_web.py, tools/baue_band45.py, docs/ | dieser |
| Opus-Wandler für die Hörbücher (lokal), Messung an 150 Dateien | tools/opus.py, KONZEPT-REPO-PAGES-GROESSE.md | dieser |
| Konzept: weitere Audio-Varianten H bis M (Bunny, B2, archive.org, Browser-Vorlesen, Opus, YouTube) | KONZEPT-REPO-PAGES-GROESSE.md | dieser |
| Konzept: Google Drive als Audio-Ablage geprüft (nicht empfohlen) | KONZEPT-REPO-PAGES-GROESSE.md | dieser |
| Konzept: Varianten fürs Audio (zweite GitHub-Pages-Seite, Cloudflare Pages, R2) | KONZEPT-REPO-PAGES-GROESSE.md, AUFGABEN.md | dieser |
| Neue Bilder lokal verkleinern (WebP 82), Originale in _originale/ außerhalb von Git | tools/bildprogramm/komprimieren.py/.bat, .gitignore | dieser |
| Konzept: Angaben zu Muse Image 2 ergänzt | KONZEPT-BILDER-LOKAL-DEEPSEEK-SD.md | dieser |
| Ersatz-Motiv für den abgelehnten Prompt b4-aleph-084 (ersatz.json) | tools/bildprogramm | dieser |
| Absturz am Laufende behoben: Gesamtübersicht auf Seiten zu 100 Bildern (JPEG-Höhengrenze) | tools/bildprogramm/kontaktbogen.py | dieser |
| Konzept: Figurennamen im Roman antippen (Overlay mit Portrait), nur Konzept | KONZEPT-NAMEN-OVERLAY.md, AUFGABEN.md | dieser |

## 2026-12-31 (Claude)

| Was | Wo | Commit |
|---|---|---|
| Besucherzähler GoatCounter (ohne Cookies) in alle Seiten; wird beim Bauen wieder eingesetzt | docs/*.html, tools/zaehler.py, tools/baue.py | dieser |
| PDFs Missionsbücher Band 2 und 3 ohne Profilwerte neu gebaut | docs/pdf, docs/index.html | dieser |
| Offizielle Profilwerte der Auto-Player aus Missionsbüchern Band 2 und 3 entfernt (PDFs noch alt) | missionsbuch-band2/3, docs/missionen2/3.html, AUFGABEN.md | dieser |
| Graue Balken: Referenzen werden auf 2:3 zugeschnitten statt aufgefüllt | tools/bildprogramm/m_bild.py, KONZEPT | dieser |
| nacht_alle.bat ohne Probelauf vorab | tools/bildprogramm/nacht_alle.bat | dieser |
| Produktion: Muse 2 im Nachtlauf, reihum aus allen Sätzen, Kontaktbogen laufend | tools/bildprogramm, KONZEPT | dieser |
| Muse 2: 404 bei --checkpoint umgangen (Auftrag per --print-input/--input) | tools/bildprogramm, KONZEPT | dieser |
| Muse 2 wählbar (--muse2); Referenzen auf 2:3 aufgefüllt, damit Hochformat kommt | tools/bildprogramm, KONZEPT | dieser |
| Abgelehnte Prompts: überspringen, Stopp erst beim dritten | tools/bildprogramm, KONZEPT | dieser |
| Hochformat anfordern, Querformat wird angenommen; Abbruch bei leerem Guthaben an echte CLI-Meldungen angepasst | tools/bildprogramm, KONZEPT, AUFGABEN.md | dieser |
| Erste 3 echte Bilder g3 248–250 quer statt 2:3: Lauf stoppt jetzt beim ersten Querformat | tools/bildprogramm/worker.py, AUFGABEN.md | dieser |
| Speicherort jedes Bildes wird angezeigt | tools/bildprogramm/worker.py | dieser |
| Nachtlauf über alle Sätze ohne Unterbrechung | tools/bildprogramm/ (worker, nacht_alle.bat), Konzept 20.5 | dieser |
| Fehler behoben: Civitai CLI nimmt keine WebP-Referenzen, jetzt Umwandlung in PNG | tools/bildprogramm/m_bild.py | dieser |
| Bildprogramm gebaut (Worker und Module), Entscheidungen dokumentiert | tools/bildprogramm/, Konzept Abschnitt 20, AUFGABEN.md | dieser |
| Bildprogramm baut auf den Werkzeugen aus taichi-book auf (Abschnitt 19) | KONZEPT-BILDER-LOKAL-DEEPSEEK-SD.md | dieser |
| Analyse Bildprogramm, Prompt-Quelle wählbar, Aufgaben P-01 bis P-12 | KONZEPT-BILDER-LOKAL-DEEPSEEK-SD.md, AUFGABEN.md | dieser |
| Kinder-Regel: Kinder dürfen altersgerecht ins Bild | Bild-Konzepte, Gegenseiten-Register, Muse-Anweisung | dieser |
| Konzept Bildprogramm: Worker und Module (Abschnitt 17) | KONZEPT-BILDER-LOKAL-DEEPSEEK-SD.md, AUFGABEN.md | dieser |
| Modellvergleich ins Stimmungsbild-Konzept verschoben | KONZEPT-BILDER-LOKAL-DEEPSEEK-SD.md | dieser |
| K6: zwei Bildkonzepte (Stimmung, Charaktere) festgehalten | KONZEPT-KLEINE-AENDERUNGEN.md | dieser |
| Modellvergleich Bildrendering (6 Testbilder) und offene Prompt-Korrekturen | KONZEPT-BILDER-CIVITAI.md, AUFGABEN.md | dieser |
| K1 Startseite ohne Figuren-Zeile, Figurenseite mit Filter Alle · Band 1–5; K2 „Gratis“ aus dem Einleitungstext | `STARTSEITE.md`, `tools/baue_html.py`, `docs/` | dieser |
| K4 Spielkarten: Nebenwerte als zweite Kästchenreihe, 5 Karten Web und PDF | `tools/baue_karten.py`, `docs/` | dieser |
| K5 527 Gegenseiten-Bilder im Web (113 MB), am Computer in der Höhe begrenzt | `docs/assets/img/`, `docs/roman2-shindenbutai.html`, `docs/roman3-nomads.html` | dieser |
| K6 Bild-Konzepte zusammengeführt; veraltete Zahlen in Aufgaben, Übergabe, Produktionswissen korrigiert | `KONZEPT-BILDER-LOKAL-DEEPSEEK-SD.md` | dieser |

## 2026-12-30 (Claude)

| Was | Wo | Commit |
|---|---|---|
| Abschnitt „Token sparen: neuer Chat oder weiterarbeiten“ | PRODUKTIONSWISSEN.md | dieser |
| Recherche Bilder über Civitai, als Konzept | KONZEPT-BILDER-CIVITAI.md, AUFGABEN.md | dieser |
| K5 und fehlende Bilder in die Aufgabenliste | AUFGABEN.md, KONZEPT-KLEINE-AENDERUNGEN.md | dieser |
| Gegenseiten-Bilder von Muse geprüft (527, 507 davon Hochformat); noch nicht eingebaut | AUFGABEN.md | dieser |
| Muse pausiert bis Jänner, Stand der Gegenseiten-Bilder festgehalten | UEBERGABE.md, AUFGABEN.md | dieser |
| Sammelliste kleine Änderungen als Konzept (noch nichts umgesetzt) | KONZEPT-KLEINE-AENDERUNGEN.md, AUFGABEN.md | dieser |
| 46 neue Bilder ins Web: June, Missionen 4/5, Zeitlinie, Gegenseite Akt-1-Knoten | tools/bilder_web.py, baue_band45.py, baue_zeitlinie.py, baue_gegenseite.py, docs/ | dieser |
| Auftrag an Muse: 540 Gegenseiten-Bilder; 46 Bilder als geliefert vermerkt | ANWEISUNG-MUSE-GEGENSEITE-BILDER.md, AUFGABEN.md, UEBERGABE.md | dieser |
| Produktionswissen aus dem Chat gesammelt; BU-01 (12 June-Bilder) geprüft | PRODUKTIONSWISSEN.md, KONZEPT-BILDER-UPLOAD.md, UEBERGABE.md | dieser |
| Konzept Bilder-Upload mit Aufgabenliste (aus Methode, Upload-Listen und Git-Historie) | KONZEPT-BILDER-UPLOAD.md, UEBERGABE.md | dieser |
| Muse-Lieferung ba171a4: Charakterbuch/Missionsbücher gebaut, Zeitlinie-Stimmen zurückgewiesen, überschriebene Übergabe wiederhergestellt | docs/, UEBERGABE.md | dieser |
| Chat-Screenshot auf unclesrouges Wunsch aus dem Layout-Konzept entfernt (bleibt in der Git-Historie) | layout-screenshots/, KONZEPT-LAYOUT.md | dieser |
| Gegenseiten Band 2 und 3 als Webseiten, Startseite und Menü (ohne Bilder und Hörbuch) | tools/baue_gegenseite.py, docs/roman2-shindenbutai.html, docs/roman3-nomads.html | dieser |
| Layout-Screenshots von Base64-Text in echte JPG umgewandelt | layout-screenshots/ | dieser |
| Gegenseite Band 2 Akt 1 geprüft und angenommen (Füllanteil 0 %), Muse arbeitet weiter | UEBERGABE.md | dieser |
| Roman-Workflow konsolidiert mit Aufgabenliste, Prüfprogramm für Sprünge; Gegenseite ist Priorität 1 | KONZEPT-ROMAN-WORKFLOW.md, tools/pruefe_graph.py | dieser |
| Besseres Audio (Stimmwahl, neu vertonen) auf niedrigste Priorität | AUFGABEN.md | dieser |
| Merge-Marker (Konfliktreste aus Stash) aus dem Hörbuch Band 1 entfernt, neueren Stand behalten | docs/hoerbuch.html | dieser |
| Gegenseite Band 2 und 3 geprüft (c0caf91): 71 % bzw. 83 % Füllsätze, nicht eingebaut; Rückmeldung an Muse und Prüfprogramm | RUECKMELDUNG-MUSE-GEGENSEITE.md, tools/pruefe_wiederholung.py | dieser |
| Aufgabenliste abgearbeitet: Figurenkästen, § im Hörbuch, Google-Stimmprobe, RG-01–07, Muse-Auftrag C, AUFGABEN neu | diverse | dieser |
| Spielkarten Denis, Lina, Osshae, Orbit im Mara-Design (.md + Web + Karten-PDF); Charakterbuch-Spielkarten von cm auf Zoll | charakterbuch/karten/, charakterbuch/CHARAKTERBUCH.md, docs/ | dieser |
| Menü am Computer umgebaut (eine Zeile, Band-Karten, zweite Zeile auf Buchseiten); Version 20261230g | tools/menue.js, docs/ | dieser |
| Meldung bei „Zug an Claude“ als GitHub Action eingerichtet | .github/workflows/zug-an-claude.yml | dieser |
| Offenen Punkt Audio (Stimme und Speicherort) aufgenommen | AUFGABEN.md | dieser |
| Markdown-Reste aus den Missionsbüchern 1–5 entfernt (sichtbare **, Nummerierung, Dateipfade, Akt-Spalte); Hörbuchseiten neu gebaut: beim Audio-Push waren 7 Seiten mit altem Stand (mit Prompt-Profil und Zeitlinie in den Figurendaten) zurückgekommen. Live-Ton Band 4 PanO geprüft: läuft | tools/baue.py, tools/baue_html.py, missionsbuch-band4/5, docs/ | dieser |
| Konzept Menü am Computer mit Entwurfsbild, nicht umgesetzt | `KONZEPT-MENUE-DESKTOP.md` | dieser |
| Konzept Benachrichtigung bei „Zug an Claude“ abgelegt, nicht eingerichtet | `KONZEPT-BENACHRICHTIGUNG.md` | dieser |
| Gegenseite Band 2 und 3: Arbeitsliste zum iterativen Abarbeiten statt Freigabe je Schritt | `KONZEPT-GEGENSEITE-BAND23.md` | dieser |
| Kurzkonzepte Gegenseite Band 2 „No Return Address“ und Band 3 „The Fifteenth“ (ersetzen die groben Wünsche) | `KONZEPT-GEGENSEITE-BAND23.md` | dieser |
| Auftrag an Muse: Gegenseite Band 2 und 3, zuerst Kurzkonzept | `KONZEPT-GEGENSEITE-BAND23.md` | dieser |
| Auftrag an Muse: June-Bilder neu, 10 Missionsbilder Band 4 und 5 | `ANWEISUNG-MUSE-AUFGABEN.md` | dieser |
| Band 4 PanO Akt 5: 46 Bilder von Muse geprüft und eingeblendet | `tools/baue_band45.py`, `tools/baue_galerie.py`, `docs/` | dieser |
| Band 4 PanO Akt 2–4: 126 Bilder von Muse geprüft und eingeblendet; 12 zurückgehalten (June wirkt wie ein Kind) | `tools/baue_band45.py`, `tools/baue_galerie.py`, `docs/` | dieser |
| Missionsbilder Band 4 und 5 in die Aufgabenliste | `AUFGABEN.md` | dieser |
| Romanseiten (alle 8): „Weiterlesen“ oben in jedem Akt, Missionskarte am Aktende, Haupttrack als Zeichen (mit Legende), Bildunterschrift nur „Abschnitt N“. Nur Web, `.md` und PDFs unverändert | `tools/aktseite.py`, `tools/baue_html.py`, `docs/` | dieser |
| Muses 45 Bilder Band 4 PanO Akt 1 geprüft (Übersicht) und eingeblendet | `tools/baue_band45.py`, `tools/baue_galerie.py` | dieser |
| Mara-Karten im Entwurfs-Design: eine Quelle für Web, PDF und Charakterseite | `charakterbuch/karten/mara-voss.md`, `tools/baue_karten.py` | dieser |
| Gelöschte Kartenentwürfe wiederhergestellt (waren seit 2d7491e weg) | `konzept-karten/` | dieser |
| Muse arbeitet ohne Kontaktbögen; Claude prüft nach dem Hochladen | `ANWEISUNG-MUSE-BILDER-BAND45.md`, `bilder/METHODE-BILDER.md` | dieser |
| Korrektur: Band 4 PanO hat 52 echte Szenenbilder (nicht 8), jetzt eingeblendet. Auftrag an Muse ersetzt: 918 fehlende Bilder Band 4 und 5 | `ANWEISUNG-MUSE-BILDER-BAND45.md`, `tools/baue_band45.py`, `docs/` | dieser |
| Band 4 ALEPH, Band 5 PanO und ALEPH: je 50 gesichtete Stimmungsbilder in den Abschnitten eingeblendet; „Default-Haupttrack“ in den Manuskripten heißt „Haupttrack“ (PDF ab dem nächsten Bau) | `tools/baue_band45.py`, `band*/manuskript*`, `docs/` | dieser |
| Kopfzeile und Fenstertitel: Serientitel „Playable Books Human Sphere“; neuer Slogan ohne Bandzahl „Jede Rettung hat ihren Preis.“ (PDF-Fußzeile ab dem nächsten Bau) | `STARTSEITE.md`, `tools/baue.py`, `tools/baue_html.py`, `docs/` | dieser |
| Entscheidungen: Hinweis in eigener Zeile, runde Klammern, klein und grau (Web und PDF); `.md` unverändert | `tools/hinweis.py`, Bauskripte, `docs/` | dieser |
| Alle 19 PDFs neu, mit Stand (Datum, Uhrzeit) in der Fußzeile und neben den Downloads | `tools/baue_pdf.py`, `tools/stand.py`, `docs/pdf/` | dieser |
| PDFs neu: Paper Flag Roman und Missionsbuch, Charakterbuch (fehlende Quellbilder kommen aus den Webbildern); interne Zeitlinien-Notiz am Ende des Charakterbuchs entfernt, auch im Web | `tools/bildquelle.py`, `tools/leserfassung.py`, `tools/baue_drei_buecher.py`, `tools/army/listen_design.py`, `docs/pdf/` | dieser |
| Startseite neu: Band 1 bis 5 in Reihenfolge, je eine Karte, neue Teasertexte, PDFs eingeklappt | `STARTSEITE.md`, `docs/index.html` | dieser |
| Interne Notizen aus den Leserseiten entfernt: Bildprompts, Arbeitsregeln mit Namen, Zeitlinien-Bausteine, „Listen-Verstärkung“-Begründungen, Referenz-/Stimmungsbild-Unterschriften, Spotify-Arbeitshinweis; Erstvorkommen-Register ist jetzt „Begriffe nachschlagen“; „Default“ heißt „Haupttrack“ | `tools/leserfassung.py`, Bauskripte, Missionsbücher, `CHARAKTERBUCH.md`, `BILDUNTERSCHRIFTEN.md` | dieser |
| Handy-Menü nach Entwurf: eine Karte je Band (Lesen, Hören, Spielen), Weiterlesen, Figuren, Galerie, Zeitlinie; Shasvastii-Roman jetzt erreichbar; auch auf den Hörbuchseiten | `tools/menue.js`, `tools/baue.py`, `tools/baue_html.py`, `docs/` | dieser |
| Uprising als frische Wunde (3 Jahre her): Charakterbuch, Band 2 Akt 1 und 2, Hörbuchtext Akt 1; Seiten neu gebaut. Fehler behoben: Amara Diallo hatte den Text für Maschinen | `charakterbuch/`, `band2/`, `docs/`, `tools/zeitlinie_*` | dieser |
| Absprache: Muse pausiert, Claude ändert direkt, Protokoll, Aufgaben und Konzept werden mitgeführt | `UEBERGABE.md`, `PROTOKOLL.md`, `AUFGABEN.md` | dieser |
| Zeitlinie: Figurenwahl mit Alter je Ereignis, Gegenwart NC 72 | `ZEITLINIE.md`, `tools/baue_zeitlinie.py` | 0cf39f4 |
| Zeitlinie neu: eine Textquelle, Jahre, Fraktionsfilter, Band 4 und 5 | wie oben | 34a43d2 |
| Muses Bau-Reparatur geprüft: frischer Klon ohne Abweichung | | 0ff3c79 |

## 2027-01-01 (Claude)

- Army-Listen: 300er = 150er plus Zusatz (alle Bände), Ibarra in Band 1 Mission 1. 45 300er und 6 150er geändert; Punkte, SWC, Lieutenant, Trooper, Code-Roundtrip je Liste geprüft. Nicht geprüft: Anzeige in der Web-Army, Fireteam-Regeln.
- Figurenzuordnung ohne Umbenennen angepasst (neu: `tools/army/aktualisiere_slots.py`); `quellen/` in `.gitignore`.
- Web gebaut, 5 Missionsbuch-PDFs neu. Charakterbuch-PDF offen (Figur 179 ohne Bilder).

## 2027-01-01 Claude: Spielkarten unter Windows

- Neu `build_karten.bat`: holt den Stand, installiert Fehlendes, baut die Spielkarten und die Webseite. Veröffentlicht nichts (dafür `publish_all.bat`).
- `tools/baue_karten.py`: Zwischenbild im Temp-Ordner des Systems, Schrift Roboto liegt in `tools/schrift/` (Lizenz OFL dabei).
- Unter Linux getestet, unter Windows noch nicht.

## 2027-01-01 Claude: Spielkarten selbst erzeugen

- Neu `tools/karten/neue_karte.py` und `neue_karte.bat`: erzeugt die Textdatei einer Karte aus den Army-Daten (109 Figuren aus den Listen Band 1–3), DeepSeek nur für zwei kurze Sätze je Rolle, auf Wunsch Webkarte und PDF.
- `baue_karten.py`: einzelne Karten, `--nur-web`, Karte auch ohne Waffenbild. `build_karten.bat` fragt, ob PDFs gebaut werden. `publish_all.bat` nimmt `charakterbuch/karten` mit.
- Getestet unter Linux: alle Karten erzeugt, keine läuft über. Nicht getestet: Windows, DeepSeek-Aufruf. Regeltexte der erzeugten Karten sind noch nicht Zeile für Zeile gegen N5 geprüft.

## 2027-01-01 Claude: Datenquellen ins Kartenkonzept

- `KONZEPT-A5-CHARAKTERKARTEN.md` um den Abschnitt „Datenquellen für die Kartenwerte“ ergänzt. Header-Adresse aus dem eingefügten Text berichtigt (getestet).

## 2027-01-01 Claude: Army-Daten unter Windows lesen

- `baue_listen.py` liest die zwischengespeicherten Army-Daten jetzt ausdrücklich als UTF-8. Ohne das wäre `neue_karte.bat` unter Windows an Sonderzeichen gescheitert oder hätte sie falsch gelesen.

## 2027-01-01 Claude: neue_karte_all.bat

- Neue Startdatei für alle Figuren. Vorhandene Karten bleiben; `neu` überschreibt sie (mit Rückfrage), `pdf` baut die PDFs dazu. Unter Windows nicht getestet.

## 2027-01-01 Claude: Karten nach Regeln

- `neue_karte.py` wählt die Detailkarten aus den Army-Daten nach dem Regelbuch N5 (`tools/karten/REGELN.md` mit Seitenzahlen). Springen und Klettern nach N5.3 statt PDF v1 (Begründung dort).
- Alle 110 Karten unter Linux erzeugt, keine läuft über. Windows und DeepSeek nicht getestet.

## 2027-01-01 Claude: Karten nach N5.3, neue Detailkarten

- Regeln mit dem offiziellen Wiki (N5.3) abgeglichen. Korrigiert: X Visor, Martial Arts, Super-Jump lang, Stealth, Reset gegen IMM-B.
- Neu: `tools/karten/faehigkeiten.py` mit eigenen Karten für Hackerprogramme, Fireteams, Fähigkeiten und Ausrüstung.
- 110 Figuren unter Linux erzeugt; keine Karte und keine Detailseite läuft über. Windows und DeepSeek nicht getestet.
- Fehler behoben: Bei Othae, Thaevis, Ithunor und Othun zeigte der Generator die Keim-Werte; jetzt die ausgewachsene Form.

## 2027-01-02: Konzept Spielkarten auf der Missionsseite
KONZEPT-MISSION-FIGURENKARTEN.md und Entwurf erstellt. Keine Änderung an der Website.

## 2027-01-02: Vorgabe Karte je Ausrüstung
Ins Konzept Mission-Figurenkarten aufgenommen (35 Figuren, 155 Kartensätze).

## 2027-01-02: Spielkarten auf der Missionsseite (Code)
Eine Karte je Ausrüstung, Figurenzeilen mit Rundbild und Kartenfenster,
Punkte-Umschalter, Drucken, Speichern ohne Netz. Getestet in einer
Wegwerf-Kopie (ohne DeepSeek, ohne Windows). docs/ nicht geändert.
