# Konzept: Figurennamen im Roman antippen

Stand 2027-01-01, überarbeitet nach Konsistenzprüfung. **Nur Konzept. Gebaut wird erst nach Freigabe.**
Alle Regeln sind von unclesrouge bestätigt (01.01.2027). Die Bild-Regel ist auf seinen Hinweis geändert.

## 1. Ziel
Wer eine Figur nicht mehr zuordnen kann, tippt auf den Namen, sieht Portrait und Kurzbeschreibung und liest an derselben Stelle weiter.

## 2. Entscheidungen (unclesrouge, 01.01.2027)
1. Jedes Vorkommen eines Namens wird markiert.
2. Das Overlay zeigt Rolle und Beschreibung. Wo nötig, werden neue Texte geschrieben.
3. Die bestehenden Figuren-Chips bleiben, neue Chips kommen nicht dazu (Auslegung von „Nur Vorhandenes“ durch Claude).
4. Einzige Quelle ist `charakterbuch/CHARAKTERBUCH.md`. Eigene Texte nur für das Overlay gibt es nicht.
5. Layout laut Entwurf (Abschnitt 5), Einbindung per JavaScript (Abschnitt 6).
6. Regeln aus Abschnitt 4 bestätigt. Die Chips bleiben, ihre Karte zeigt dasselbe wie das Overlay.
7. Als Kopfbild dient das Ausweisbild der Spielkarten, kein eigener Ausschnitt.

## 3. Bestand (geprüft am Stand 34bc7b8)
- Charakterbuch: 201 Figuren, alle mit Beschreibung und Bild `figur-NN-1.webp`.
- 99 Beschreibungen sind länger als 200 Zeichen, die längste hat 853.
- 15 Figuren nennen in Rolle oder Beschreibung Band, Abschnitt, Mission oder Roman.
- Die Bilder sind ganz verschieden aufgebaut (Referenzblätter, Ganzkörper, ein Auge). Ein automatischer Kopfausschnitt trifft nicht.
- Figuren-Chips gibt es in Band 1–3 (Hauptweg) und Shasvastii. Ihre Daten (`tools/hoerbuch/figuren.json`) gleicht `tools/baue.py` aus dem Charakterbuch an.
- Die Chip-Karten zeigen auch Texte aus späteren Bänden.
- Ausweisbilder (`bilder/spielkarten/<figur>-ausweis.webp`) gibt es für 5 Figuren. Mara, Osshae und Orbit passen. Bei Denis und Lina ist es ein Stück Referenzblatt: Denis sitzt am Rand, Lina ist zur Hälfte zu sehen, dazu eine Rückenansicht.

## 4. Regeln

### Namen erkennen
- Je Figur stehen im Charakterbuch die **Rufnamen**, zum Beispiel „Rafael Couto, Couto“. Zusätze wie „der Wartende“ oder „O-12-Botschafterin“ gehören nicht dazu.
- Der längste Treffer zählt zuerst.
- Gehört ein Rufname zu mehreren Figuren, legt das Charakterbuch je Roman fest, wer gemeint ist. Beispiel Band 1: „Tomas“ ist Maras Bruder. Steht „Tomas Ribeiro“ da, gewinnt der volle Name.
  - Grund: In Band 1 steht 179-mal „Tomas“, nur 5-mal „Tomas Voss“. „Nur eindeutige Kurzformen“ hätte Maras Bruder fast nie markiert.
- Bleibt eine Stelle unklar, wird sie nicht markiert und vom Prüfskript gemeldet.
- Markiert wird nur im Fließtext und in Gesprächen, nicht in Überschriften, Wahlknöpfen und Würfelfeld.
- Welche Figuren zu einer Romanseite gehören, ergibt sich aus den Namen in ihrem Text.

### Texte
- Rolle: immer „Fraktion · Rolle“.
- Beschreibung: zwei bis drei ganze Sätze, höchstens 200 Zeichen, ohne Insiderwissen.
- Stand beim ersten Auftritt der Figur, denn derselbe Text erscheint in allen Bänden. Keine späteren Ränge, Ereignisse oder Abschnittsnummern.
- Wird ein langer Text gekürzt, wandern seine Angaben in die anderen Felder der Figur. Nichts geht verloren.

### Bild
- Das Overlay zeigt das Ausweisbild der Figur, nach der Regel für die Spielkarten (`KONZEPT-A5-CHARAKTERKARTEN.md`): quadratisch, Kopf und Schultern, Blick in die Kamera, ruhiger Hintergrund. Bei Figuren ohne Kopf sinngemäß.
- Im Charakterbuch steht es im Feld „Ausweisbild“. Spielkarte und Overlay nutzen dieselbe Datei.
- Fehlende Bilder werden für alle Figuren erzeugt, die in den Romanen vorkommen. Denis und Lina werden neu gemacht.
- Fehlt ein Bild noch: Initialen im Kreis.

### Ausweisbilder erzeugen (lokal)
- `tools/bildprogramm/build_ausweise.bat`: Probelauf, dann 3 Probebilder, dann der Rest. Civitai CLI, Muse Image 2, Vorlage ist das Figurenbild.
- 112 von 201 Figuren kommen in den Romanen namentlich vor, offen sind 111 Bilder (rund 1443 Buzz). Denis und Lina werden neu gemacht, das alte Bild liegt danach in `arbeit/alt`.
- Prüfen auf `arbeit/ausweis-bogen-*.jpg`. Neu machen: `python ausweis.py --nur NR --neu --echt`.
- Nicht gefundene Figuren: `arbeit/ausweis-nicht-gefunden.txt`.
- Nach der Freigabe: Feld „Ausweisbild“ ins Charakterbuch, Spielkarten neu bauen.

## 5. Layout (Entwurf angenommen)
![Entwurf am Handy](layout-screenshots/namen-overlay-entwurf.png)

**Im Text**
- Gepunktete Unterstreichung in der Akzentfarbe, Textfarbe bleibt. Der angetippte Name ist hinterlegt.
- Schalter „Namen markieren“ im Seitenkopf, je Gerät gemerkt.

**Overlay**
- Handy: Blatt von unten mit Griff und ✕. Computer: Karte in der Mitte.
- Rundes Kopfbild, daneben Name, darunter „Fraktion · Rolle“, dann die Beschreibung.
- Knopf „Ganze Figur ansehen“, darunter „Achtung, dort stehen Spoiler.“
- Der Romantext bleibt abgedunkelt dahinter. Schließen mit ✕, Tipp daneben oder Esc, die Lesestelle bleibt.

Im PDF gibt es kein Overlay.

## 6. Technik
- Ein Skript `docs/assets/figuren.js` für alle Romanseiten, ein Overlay je Seite.
- Je Romanseite ein Datenfile, beim Bauen aus dem Charakterbuch erzeugt.
- Die Bauskripte ergänzen nur den Verweis auf beide Dateien.
- Das Skript markiert die Namen beim Öffnen eines Abschnitts. Der Romantext bleibt unverändert.
- Nach Textänderungen im Charakterbuch wird neu gebaut.

Verworfen: Markierung beim Bauen ins HTML (alle Bauskripte und Seiten ändern) und nur Chips auf alle Romane ausweiten (Namen im Text ohne Funktion).

## 7. Risiken
- „Jedes Vorkommen“ macht den Text unruhig: „Mara“ steht in Band 1 754-mal. Die Unterstreichung muss sehr zart sein, der Schalter ist wichtig.
- Falsch zugeordnete Namen. Dagegen helfen Rufnamen und Prüfskript.

## 8. Chips
Die Figuren-Chips bleiben. Ihre Karte zeigt nur noch dasselbe wie das Overlay: Ausweisbild, Name, „Fraktion · Rolle“, Beschreibung und „Ganze Figur ansehen“ mit Spoiler-Hinweis.

## 9. Aufgaben, in dieser Reihenfolge
- [x] NO-01 Rufnamen je Figur ins Charakterbuch, Mehrdeutiges je Roman festlegen
- [x] NO-02 Rollen und Beschreibungen prüfen (Spoiler, Länge, Verständlichkeit), neue Texte unclesrouge vorlegen, nach Freigabe übernehmen
- [x] NO-03 Prüfen, dass Zeitlinie, Spielkarten, Chips und PDFs mit den neuen Texten richtig bauen
- [ ] NO-04 Ausweisbilder lokal erzeugen (Job liegt bereit), auf dem Übersichtsblatt prüfen, dann ins Charakterbuch eintragen
- [x] NO-05 Datenfile je Romanseite, `figuren.js` mit Markierung, Overlay und Schalter
- [x] NO-06 Prüfskript: mehrdeutige, unklare und nie gefundene Namen
- [ ] NO-07 Vorschau an einem Abschnitt mit schwierigen Namen (nicht öffentlich verlinkt), unclesrouge testet am Handy
- [x] NO-08 Chip-Karten auf den Inhalt des Overlays kürzen
- [x] NO-09 Verweise in die Bauskripte, alle Romanseiten, Test am Handy

## 10. Umsetzung und Entscheidungen (2027-01-01)

Stand: umgesetzt und auf der Webseite. Claude hat entschieden; jede Entscheidung lässt sich ändern.

### Texte im Charakterbuch
- NO-02 sah eine Freigabe vor. Nach „für die Entscheidungen die bestmögliche wählen“ sind die Texte übernommen; unclesrouge hat das Hochladen am 2027-01-01 freigegeben.
- 99 von 201 Figuren haben neue Rolle und Kurzbeschreibung (alle, die in einem Roman vorkommen oder einen Chip haben). Die anderen zeigen kein Overlay und bleiben wie bisher.
- Nichts ging verloren: alte Beschreibung und alte Rolle stehen bei jeder Figur unter **Weiteres** (mit „Einordnung“).
- Rollen sind jetzt kürzer. Vermerke wie „Spielfigur“ fallen dadurch auch in den Missionsblättern weg.

### Rufnamen
- Zeile `**Rufnamen:** Mara Voss [1 1s 2]; Mara [1 1s]` — in Klammern die Romanseiten (1 = Band 1 PanO, 1s = Shasvastii, 2, 2g, 3, 3g, 4, 4a, 5, 5a). Auf Leserseiten unsichtbar.
- Doppelte Namen je Seite fest zugeordnet (z. B. „Voss“ = Mara Voss).
- Bewusst nicht markiert: Wörter wie „Frau“, „Echo“, „Anders“, „Wächter“; Namen von Nebenleuten ohne Eintrag (z. B. Vera Lindqvist in Band 5, Ana Tavares in Band 4); „Feld“ allein (meist das Wort „Feld“, „Jonas Feld“ wird markiert).
- Figuren, die nur auf Verstärkungslisten stehen, werden nur mit vollem Namen erkannt.
- Statisten mit gleichem Vor- oder Nachnamen sind gesperrt (Liste `SPERRE` in `tools/baue_figuren.py`).

### Technik
- `tools/baue_figuren.py` läuft am Ende von `tools/baue.py`: je Romanseite `docs/assets/figuren-<Seite>.js`, dazu das gemeinsame `docs/assets/figuren.js`.
- Markiert wird im Browser beim Öffnen eines Abschnitts. Der Romantext selbst bleibt unverändert.
- Nicht markiert: Überschriften, Wahlknöpfe, Würfelkästen, Tabellen, Chips.
- Schalter „Aa“ im Kopf (statt Beschriftung „Namen“, damit der Titel am Handy Platz hat). Wird je Gerät gemerkt.
- Kästen „Figuren in diesem Abschnitt“ und „Figuren zu diesem Akt“ erzeugt `tools/figuren.js` im Browser, in allen 10 Romanseiten, aus denselben Namen wie die Markierung. Gleiche runde Kreise, gleiches Ausweisbild wie im Overlay, ein Tipp öffnet das Overlay.

### Bilder
- Kopfbild = `bilder/spielkarten/<name>-ausweis.webp`, beim Bauen auf 320 px verkleinert. Derzeit 3 (Mara Voss, Osshae, Orbit), sonst Initialen.
- Die zwei alten 600-px-Bilder (Denis, Lina) werden erst nach dem Neuerzeugen gezeigt.
- Nach dem lokalen Bildlauf: `python tools/baue.py`, dann committen.
- Kein eigenes Feld „Ausweisbild“: der Dateiname reicht.

### Prüfung
- `python3 tools/baue_figuren.py --pruefen` meldet je Seite nie gefundene Rufnamen (derzeit 0) und häufige Namen ohne Zuordnung.
- Getestet im Handyformat auf allen 10 Seiten: keine Skriptfehler, keine Überbreite. PDFs nicht neu gebaut.

### Offen
- NO-07: unclesrouge testet am echten Handy.
- NO-04: restliche Ausweisbilder (lokaler Job).
