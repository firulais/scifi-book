# Konzept: Figurennamen im Roman antippen

Stand 2027-01-01, überarbeitet nach Konsistenzprüfung. **Nur Konzept. Gebaut wird erst nach Freigabe.**
Alle Regeln sind von Rinaldo bestätigt (01.01.2027). Die Bild-Regel ist auf seinen Hinweis geändert.

## 1. Ziel
Wer eine Figur nicht mehr zuordnen kann, tippt auf den Namen, sieht Portrait und Kurzbeschreibung und liest an derselben Stelle weiter.

## 2. Entscheidungen (Rinaldo, 01.01.2027)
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
- [ ] NO-01 Rufnamen je Figur ins Charakterbuch, Mehrdeutiges je Roman festlegen
- [ ] NO-02 Rollen und Beschreibungen prüfen (Spoiler, Länge, Verständlichkeit), neue Texte Rinaldo vorlegen, nach Freigabe übernehmen
- [ ] NO-03 Prüfen, dass Zeitlinie, Spielkarten, Chips und PDFs mit den neuen Texten richtig bauen
- [ ] NO-04 Ausweisbilder lokal erzeugen (Job liegt bereit), auf dem Übersichtsblatt prüfen, dann ins Charakterbuch eintragen
- [ ] NO-05 Datenfile je Romanseite, `figuren.js` mit Markierung, Overlay und Schalter
- [ ] NO-06 Prüfskript: mehrdeutige, unklare und nie gefundene Namen
- [ ] NO-07 Vorschau an einem Abschnitt mit schwierigen Namen (nicht öffentlich verlinkt), Rinaldo testet am Handy
- [ ] NO-08 Chip-Karten auf den Inhalt des Overlays kürzen
- [ ] NO-09 Verweise in die Bauskripte, alle Romanseiten, Test am Handy
