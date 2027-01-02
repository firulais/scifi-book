# Aufgaben

Stand 2027-01-01.

## Priorität 1

- [x] Gegenseite Band 2 und 3: Text fertig, im Web.
- [x] Stimmungsbilder zur Gegenseite (GX.02): Band 2 und 3 je 280/280 im Git und im Web (01.01.2027). Figuren (GX.01) erledigt.

## Lesbarkeit und Würfel (veröffentlicht 01.01.2027)

- [ ] unclesrouge: veröffentlichte Seiten am Handy ansehen.
- [ ] Neue Werte in den Missionen am Tisch testen.
- [ ] Hörbücher an die geänderten Texte anpassen (zurückgestellt).
- [ ] Missionsbücher: „Verlorener Name“ und die Werteabzüge trägt die Webseite noch nicht selbst ein.

## Figurenbilder 179–201 (Charakterbuch)

- [ ] Claude: lokales Bildprogramm (`tools/bildprogramm/`) um Figurenbilder erweitern. Je Figur Referenz, Stimmung, Freizeit (69 Bilder, grob 900 Buzz), Vorgaben wie in den Prompt-Profilen. Noch nicht begonnen.
- [ ] Vorher klären: Hat Muse die 69 Bilder noch erzeugt? Dann nur hochladen.
- [ ] Danach Web und Charakterbuch-PDF neu bauen.

## Sammelliste kleine Änderungen

- [x] K1, K2, K4, K5, K6 umgesetzt am 31.12. (`KONZEPT-KLEINE-AENDERUNGEN.md`). K3 gestrichen.
- [ ] CV-01 bis CV-04: Bilder über Civitai prüfen (`KONZEPT-BILDER-LOKAL-DEEPSEEK-SD.md`, Anhang A).

## Charakterkarten: Einsätze und Umfeld

- [ ] Fragen entschieden (01.01.). Umsetzung freigeben (`KONZEPT-CHARAKTERKARTEN-UMFELD.md`, CK-01 bis CK-10).

## Offen bei unclesrouge

- [ ] Namen-Overlay: online. unclesrouge: am Handy testen (`KONZEPT-NAMEN-OVERLAY.md`, Abschnitt 10).
- [ ] Bildprogramm testen: `tools/bildprogramm/build_bilder.bat` starten, 3 echte Bilder aus Band 3 abnehmen (ca. 39 Buzz). Offen: P-02, P-07, P-09, P-10, P-12 (Konzept Abschnitt 20).

- [ ] Audio: wohin? Neue Varianten und Vorschlag (drei Audio-Seiten auf GitHub Pages): `KONZEPT-REPO-PAGES-GROESSE.md`, Nachtrag 01.01., RG-08 bis RG-12.
- [ ] Alter für Shasvastii, ALEPH-Team und Yara festlegen.
- [ ] Ein Charakterbuch oder Figurendateien je Band (Band 4 und 5)?
- [ ] Neue Spielkarten am Handy ansehen.
- [ ] Kommt die Meldung „Zug an Claude“ am Handy an? (GitHub-App, Benachrichtigungen)

## Offen bei Muse

- **Gegenseite-Prompts vor nächster Produktion:** Kinder-Regel entschieden und in Konzepten/offenen Prompts eingetragen; Hochformat, Referenzbilder; Testbild Abschnitt 248 mit Muse Image (KONZEPT-BILDER-LOKAL-DEEPSEEK-SD.md, „Modellvergleich 31.12.“).

- [x] GX.02: Band 3 248–280 am 01.01.2027 mit dem lokalen Bildprogramm erzeugt und eingebaut (nicht mehr bei Muse).
- [ ] Fehlende Bilder: nur noch 3 (Civitai lieferte sie unscharf, nicht eingebunden): Band 4 ALEPH 83, Band 5 PanO 21 und 46. Ersatzmotive in tools/bildprogramm/ersatz.json nötig. Muse hat keine offenen Bilder mehr.
- [ ] Beobachtung für unclesrouge: June (Band 5) wirkt durch die Referenz sehr jung und trägt überall dieselbe Freizeitkleidung; ändern nur auf Wunsch.
  - Früherer Stand (überholt): Muse-Budget 30.12. 22:40 (Angabe Muse): kein Abo, Wochenlimit zu 100 % verbraucht (Reset 5.1., 09:42), Zusatz-Tokens zu 99 % verbraucht, 9,1 Mio. übrig. Seither lief noch der Upload, der Rest dürfte kleiner sein.
  - Stand 31.12. 02:39: Zusatz-Tokens noch 4,6 Mio. (Wochenlimit 100 %, Reset 5.1., 09:42). Damit grob 300–900 Bilder, sicher planbar eher 300.
- [ ] Zeitlinie-Stimmen neu: je Figur ein eigener Satz.

## Offen bei Claude (sobald geliefert)

- [ ] Werte der Spielkarten gegen Infinity Army prüfen (nicht möglich aus Claudes Umgebung; Stand ist das Charakterbuch, 29.12.).

## Niedrigste Priorität: besseres Audio

- [ ] Stimme: Google-Schlüssel anlegen (`README-HOERBUCH.md`), `build_hoerbuch.bat probe`, Stimme wählen.
- [ ] Neu vertonen erst nach Stimmwahl (Band 2 Akt 1 hat einen geänderten Satz).

## Erledigt

- [x] 46 neue Bilder angesehen und ins Web eingebaut.
- [x] 46 Bilder von Muse im Git (BU-01 bis BU-05), alle lesbare WebP.
- [x] Entschieden: Hörbücher werden lokal auf unclesrouges PC gebaut.
- [x] Zeitlinie neu mit Jahren, Filtern, Band 4/5 und Altersanzeige.
- [x] Uprising-Texte an NC 72 angepasst.
- [x] Web baut aus frischem Klon (`python3 tools/baue.py`).
- [x] Handy-Menü nach Entwurf umgesetzt.
- [x] Startseite neu nach Entwurf.
- [x] Interne Notizen aus den Webseiten entfernt.
- [x] Menü am Computer, Meldung bei „Zug an Claude“.
- [x] Spielkarten Mara, Denis, Lina, Osshae, Orbit im neuen Design; Charakterbuch in Zoll.
- [x] Figurenkästen Band 1 aus dem Charakterbuch.
- [x] Jahre nach NC 67: passen zur Fan-Wiki human-sphere.com; keine offizielle Quelle gefunden.
- [x] NC 72: Akari-Satz ist im Hörbuchtext (Abschnitt 59); keine weitere Stelle mit „vor … Jahren“ zum Uprising gefunden.
- [x] Hörbuchtexte auf Arbeitsnotizen geprüft; § wird jetzt ausgesprochen.
- [x] Tondateien Band 4/5 sind im Repository, alle Tracks live.
- [x] RG-01 bis RG-07 (außer Entscheidung RG-03).

- [x] Bildprogramm: Hochformat anfordern, Querformat trotzdem annehmen (Entscheidung 31.12.), 248–250 bleiben.
- [ ] Bildprogramm: Bilder mit grauen/unscharfen Balken oben und unten (31.12. Nachmittag) lokal beschneiden oder neu erzeugen, erst nach Freigabe.
- [x] PDFs der Missionsbücher Band 2 und 3 ohne Profilwerte neu gebaut (31.12., 16:58).
- [x] Spielkarten behalten ihre Profilwerte (Entscheidung 31.12.).

## Offen seit 2027-01-01 (Army-Listen)

- [ ] unclesrouge: ein paar neue Listen in der Infinity Army öffnen und ansehen.
- [ ] Muse: Absatz „Roman: Listen-Verstärkung“ im Charakterbuch an die neuen Listen anpassen (22 Figuren ohne Liste).

## Offen seit 2027-01-01 (Spielkarten aus dem Generator)

- [x] Claude: eigene Karten für Hacking-Programme, Fireteams und seltene Fähigkeiten (01.01.2027).
- [ ] Eigene Karten für Waffen ohne Schusswerte (Minen, D-Charges, Nanopulser und ähnliche).
- [x] Claude: Kartenregeln mit N5.3 im Infinity-Wiki verglichen (01.01.2027).
- [ ] Claude und unclesrouge: `new_karte.bat`, `new_karte_alle.bat` und die DeepSeek-Texte unter Windows testen.
- [x] unclesrouge: alles nach den neuen Regeln (01.01.2027).

## Offen seit 2027-01-02
- KONZEPT-MISSION-FIGURENKARTEN.md: im Code umgesetzt. unclesrouge baut lokal (new_karte_alle.bat), prüft am Handy, dann publish_web.bat.
