# Roman-Workflow für Muse (konsolidiert, 30.12.2026)

Gilt für jeden Roman-Track: Haupttrack und synchrone Gegenseite, alle weiteren Bände.
Zusammengeführt aus `KONZEPT-SAMMLUNG-ARBEITSLISTE.md` (§4), `hoerbuch-build/KONZEPT-FOLGEBAENDE.md`
(Arbeitsweise), `band3/UMSETZUNG-BIBEL.md`, `KONZEPT-BAND4-5-AUFGABENKATALOG.md` (§1) und
`KONZEPT-GEGENSEITE-BAND23.md`. Aus den Dateien rekonstruiert, nicht aus Muses Chatverlauf.

## Die Schleife

**0. Einmal je Band und Track: Umsetzungsbibel** (`bandN/UMSETZUNG-BIBEL-<seite>.md`, Muster: Band 3).
Sie ist verbindlich für jeden Arbeitsschritt und enthält:
Erzählerin und Figuren; die Wahrheit hinter der Geschichte (nur für Autoren); je Akt Handlung,
Wendepunkt und Mission; Tatsachen des Haupttracks, die nicht verändert werden dürfen; Format und Wortziel.
Bei Gegenseiten vorher das Haupttrack-Manuskript lesen.

**1. Ein Arbeitsschritt = ein Akt** (56 Abschnitte, davon 20 Haupttrack). Vor dem Schreiben Bibel und
Ende des vorigen Akts lesen. Jeden Abschnitt einzeln schreiben.

**2. Aufbau je Akt:** Hubs auf Position 1, 7, 13, 19, 25, 31, 37, 43, 49 mit je 5 Entscheidungen auf die
folgenden 5 Abschnitte, diese mit „Weiter“ zum nächsten Hub; 55 → 56 → nächster Akt. Akt 5 endet mit
Ausgangsstufen (279) und Epilog (280). Erste Entscheidung = Default.
Format: `**[1]** Text. [Wirkung] → N` und `**[Weiter → N]**`.

**3. Maßstab:** 200–320 Wörter je Abschnitt, Hubs länger, 14.000–16.000 je Akt. Echte Dialoge, Alltag,
Preis, kein Tod ohne Namen. Würfel ändern nur die Missionslage, nie den Textweg. Erstvorkommen als
eigener Absatz. Nur erwachsene Hauptfiguren. Keine Boote.

**4. Selbstprüfung nach jedem Akt**
- `python3 tools/pruefe_wiederholung.py <ordner>`: Füllanteil unter 2 %. Kein Satz ab 8 Wörtern öfter als zweimal.
- Alle Sprünge des Akts führen auf vorhandene oder geplante Abschnitte.
- Widersprüche zum Haupttrack, Mission des Akts, Figuren: lesen, nicht nur zählen.
- Wird das Wortziel nicht erreicht: mehr Handlung schreiben, niemals auffüllen. Lieber kürzer und melden.

**5. Nachbessern, committen, pushen, weiter mit dem nächsten Akt.** Keine Zwischenfreigaben.
Gemeldet werden nur Ergebnis oder echter Blocker.

**6. Nach Akt 5: Gesamtprüfung**
- `python3 tools/pruefe_graph.py <ordner>`: 280/280, 0 ins Leere, 0 unerreichbar, Haupttrack 100 (je Akt 20), Ende 280.
- 100-Punkte-Review (Muster `band1/REVIEW-100.md`), Erstvorkommen-Register.
- Commit mit „Zug an Claude“. Claude prüft und baut Web.

**Eine Ausnahme:** Beim Neustart der Gegenseite kommt nach Band 2 Akt 1 einmal „Zug an Claude“,
weil der erste Versuch an Füllsätzen gescheitert ist. Passt der Akt, läuft alles ohne Halt.

**Figuren:** Für jede neue Figur Rolle, Kurzbeschreibung und Rufnamen pflegen und die Figurenkästen
prüfen: `KONZEPT-FOLGEBAENDE.md`, Abschnitt „Figurenkästen und Namen antippen“.

## Aufgabenliste (Codes stabil, Status hier nachtragen)

### Priorität 1: Gegenseite Band 2 „No Return Address“ (`band2/manuskript-shindenbutai`)
- [x] G2.01 Umsetzungsbibel (Grundlage: `KONZEPT-GEGENSEITE-BAND23.md`, `band2/FIGUREN-SHINDENBUTAI.md`)
- [x] G2.02 Akt 1 neu, pushen mit „Zug an Claude“, Prüfung durch Claude
- [x] G2.03 Akt 2
- [x] G2.04 Akt 3
- [x] G2.05 Akt 4
- [x] G2.06 Akt 5
- [x] G2.07 Gesamtprüfung, „Zug an Claude“

### Priorität 1: Gegenseite Band 3 „The Fifteenth“ (`band3/manuskript-nomads`)
- [x] G3.01 Umsetzungsbibel (Grundlage: Konzept Gegenseite, `band3/FIGUREN-NOMADS.md`, `band3/UMSETZUNG-BIBEL.md`)
- [x] G3.02 bis G3.06 Akt 1 bis 5
- [x] G3.07 Gesamtprüfung, „Zug an Claude“

### Nach Prüfung je Gegenseite
- [x] GX.01 Figuren ins Charakterbuch, Briefings im Missionsbuch abgleichen (Muse)
- [ ] GX.02 Ein Stimmungsbild je Abschnitt mit Register (Muse) — Register je 280 fertig, Akt-1-Hubs je 10/280 generiert, je 270 offen
- [x] GX.03 Web bauen, Startseite verlinken (Claude). PDF auf unclesrouges Wort, Hörbuch baut unclesrouge.

### Weitere Bände (ab Band 6, `KONZEPT-BAND6-11-ABRISS.md`)
Noch nicht freigegeben. Je Band:
- [ ] N.01 Konzept mit offenen Fragen, unclesrouge gibt frei
- [ ] N.02 Umsetzungsbibel für beide Tracks
- [ ] N.03 Haupttrack Akt 1 bis 5 nach der Schleife, Gesamtprüfung
- [ ] N.04 Gegenseite Akt 1 bis 5 nach der Schleife, Gesamtprüfung
- [ ] N.05 Missionen, Figuren, Listen, Bilder, Web

