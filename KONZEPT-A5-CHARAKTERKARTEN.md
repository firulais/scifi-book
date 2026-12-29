# Konzept A5-Charakter-Spielkarten für Anfänger

Stand: 2026-12-29. Nur Konzept, keine Umsetzung ohne Freigabe.

## Ziel
Anfänger nimmt einen Satz A5-Karten, versteht in einer Minute: Wer ist das, was kann er, wie spiele ich ihn. Kein Regelbuch, kein Army Builder nötig für den Einstieg.

## Umfang — nur Figuren aus den Missionslisten
Entscheidung Rinaldo 2026-12-29: **Nur die Figuren, die in den Listen der Missionen vorkommen.** Keine Karten für die übrigen Charakterbuch-Figuren (Hierarchie, Familie, Zivilisten ohne Listenplatz).

Ermittelt aus `charakter-sheets/slot-zuordnung.json` (60 Listen = 3 Bände × 5 Missionen × 2 Teams × 150/300 Punkte, 693 Listenplätze):

- **132 verschiedene Figuren** kommen in den Missionslisten vor — das sind die 132 Figuren des Kartensatzes, jede Figur ein Kartensatz aus einer oder mehreren Karten, wiederverwendbar in jeder Mission, in der sie steht.
- Je Band verschieden: Band 1 **68**, Band 2 **52**, Band 3 **48** (Mara, Denis, Lina und einige Verstärkungen kommen in mehreren Bänden vor, deshalb 68 + 52 + 48 > 132).
- Die restlichen 38 der 170 Charakterbuch-Figuren bekommen **keine** Spielkarte.

## Pakete je Mission
Anfänger druckt nur das Paket seiner Mission (beide Teams, 150er- und 300er-Liste zusammen). Die 150er-Liste ist nicht einfach ein Teil der 300er — sie enthält zum Teil andere Figuren, deshalb ist das Missionspaket größer als 30:

| Paket | Karten (beide Teams, 150 + 300) |
|---|---|
| Band 1 Mission 1–5 | 37 / 37 / 36 / 34 / 37 |
| Band 2 Mission 1–5 | 35 / 36 / 36 / 35 / 36 |
| Band 3 Mission 1–5 | 33 / 35 / 34 / 34 / 34 |

- Dazu je Band ein Band-Paket (68 / 52 / 48 Karten, jede Figur einmal) und ein Gesamt-Paket mit allen 132.
- Wer mehrere Missionen spielt, druckt das Band-Paket einmal und legt je Mission die Karten aus; Missionspakete sind nur für den schnellen Einstieg.

## Karte A5 (148 × 210 mm, Hochformat)
### Vorderseite
- Großes Hochformat-Bild (Referenzbild, kein Text/Logo im Bild)
- Name groß, Rolle in einem Satz („Mara Voss — Leutnantin, führt das Team“)
- Fraktion/Team in Fraktionsfarbe, Band/Mission
- Drei Stichworte: Stärke / Schwäche / Preis (Mensch, kein Profil)
- QR-Code: Link zum vollen Sheet (`charaktere.html#figur-N`) und zur Army-Liste der Mission

### Rückseite — einfach spielen
- **Oben: Aktivierung als Knöpfe/Entscheidungsbaum** (siehe Abschnitt „Aktivierung“ unten) — das ist die wichtigste Information, Werte erst darunter.
- **In einem Satz spielen:** „Bleib in Deckung, schieß nur mit Vorteil, schütz Denis.“
- **Werte für Anfänger, ohne offizielle Profilwerte:** Bewegung, Schießen, Nahkampf, Spezialist ja/nein, Rüstung — als einfache Stufe (schwach/mittel/stark) oder Zielzahl aus unseren Missionsregeln, erklärt in einem Satz. Keine kopierten offiziellen Profile (Schutzregel).
- **Fähigkeiten:** max. 3, je ein Satz für Dummies („Hacker: kann Konsolen öffnen, Zielzahl senken“)
- **Waffe:** Name + Reichweite einfach (nah/mittel/weit)
- **Am Tisch:** Was er in der Mission tut (Ziel öffnen, Zivilisten retten, decken)
- **Merksatz:** eine Zeile Figur („Kein Tod ohne Namen.“)
- Kleine Felder zum Abhaken: verletzt / bewusstlos / tot, Munition/Extra

## Aktivierung — „Was kann ich jetzt tun?“ (Entscheidung Rinaldo 2026-12-29)
Die Karten dienen dem Spiel. Ein neuer Spieler muss beim Aktivieren einer Figur sofort sehen: **Bin ich dran? Habe ich einen Befehl? Aus welchen Möglichkeiten wähle ich jetzt?** Nicht Werte zuerst, sondern die Entscheidung. Darstellung als große Knöpfe/Entscheidungsbaum auf der Karte, nicht als Regeltext.

### Grundaufbau jeder Karte
- **Oben immer sichtbar (Vorderseite unten als Streifen, Rückseite oben groß):**
  `AKTIVIEREN → Befehl ausgeben → 1. Aktion wählen → sieht dich ein Feind? Er reagiert (ARO) → 2. Aktion wählen`
- **Zwei klar getrennte Bereiche, Farbe + Wort (nie Farbe allein):**
  - **DEIN ZUG** (Fraktionsfarbe): Du gibst einen Befehl aus dem Befehlspool aus und wählst **zwei kurze Aktionen** — oder **eine lange Aktion** für den ganzen Befehl.
  - **GEGNERZUG — REAKTION (ARO)** (rot markiert): Handelt ein Feind in Sichtlinie oder Kontrollzone, wählst du **genau eine** Reaktion: Zurückschießen / Ausweichen / Nichts tun. Kein Befehl nötig.
- **Knöpfe statt Liste:** Jede mögliche Aktion ist ein großes Feld mit Verb + einem Satz „wann gut“ + Risiko. Nur Aktionen, die **diese** Figur kann — was sie nicht kann, steht nicht auf der Karte (kein ausgegrauter Regelkatalog). Universal-Aktionen (Bewegen, Schießen, Ausweichen, Entdecken, Klettern/Springen, in Deckung) kommen aus der Vorlage; figurenspezifische Aktionen (Hacken, Heilen, Tarnen, Lieutenant-Befehl …) stehen als eigene Knöpfe aus der Charakter-.md.
- **Empfohlene erste Aktivierungen** je Figur, 2–3 fertige Kombinationen („Bewegen + Schießen“, „Bewegen + Bewegen“, „Schießen + Schießen“), damit Anfänger nicht vor leerer Auswahl steht.
- **Warnzeile:** der eine Fehler, der diese Figur tötet („Mara offen stehen lassen = Loss of Lieutenant“).
- **Zustand am Tisch:** Abhak-/Markierfelder Befehl ausgegeben, in Deckung, niedergeworfen, Feuerunterstützung, verletzt/bewusstlos — direkt bei den Knöpfen, nicht versteckt unten.
- HTML-Fassung: Knöpfe antippen führt durch den Baum (1. Aktion → ARO-Hinweis → 2. Aktion), Druckfassung zeigt denselben Baum statisch. Inhalt identisch, Quelle bleibt die Charakter-.md.

### Beispiel Mara Voss (Lieutenant, ORC)
**DEIN ZUG — Befehl ausgeben, dann zwei kurze Aktionen wählen:**
- [ BEWEGEN ] In Deckung oder Schussposition. Gut: Ziel sehen, selbst nicht offen stehen.
- [ SCHIESSEN ] Gewehr, mittel bis weit. Gut: Feind in Sicht, du in Deckung.
- [ ENTDECKEN ] Getarnten Feind aufspüren. Gut: Marker bewegt sich, du vermutest Shasvastii.
- [ KLETTERN / SPRINGEN ] Position wechseln. Gut: Dach, Mauer, Abkürzung.
- [ IN DECKUNG GEHEN ] Niederwerfen/Deckung verbessern. Gut: Feind hat Sichtlinie auf dich.
- Lange Aktion statt zweier kurzer: [ FEUERUNTERSTÜTZUNG ] Bereich sperren, Feinde müssen durch dein Feuer.
- **Extra, nur Mara:** [ LIEUTENANT-BEFEHL ] Ein eigener Befehl nur für sie, zusätzlich zum Pool — aber ab dann weiß der Gegner: Das ist der Lieutenant.
- Empfohlen: Bewegen + Schießen · Bewegen + Bewegen (Position) · Entdecken + Schießen.
- Spezialist: **nein** — kein Knopf „Ziel öffnen“; dafür Denis decken, während er hackt.

**GEGNERZUG — Feind handelt in deiner Sichtlinie/Kontrollzone, eine Reaktion:**
- [ ZURÜCKSCHIESSEN ] wenn du in Deckung bist und die Entfernung passt.
- [ AUSWEICHEN ] wenn du offen stehst oder der Feind besser steht.
- [ NICHTS TUN ] wenn Reagieren dich verraten oder schlechter stellen würde.
- Warnung: Fällt Mara, „Loss of Lieutenant“ — Team eine Runde fast nur Reaktionen. Mara schützen.

### Datenfelder dafür in der Charakter-.md
Zusätzlich zu den Feldern unten, je Figur nur ihre eigenen Knöpfe:
- `- Aktionen eigener Zug: Bewegen; Schießen (Gewehr, mittel/weit); Entdecken; …` (Universal-Aktionen darf die Vorlage ergänzen, figurenspezifische stehen hier)
- `- Lange Aktion: …` (oder `keine`)
- `- Reaktion (ARO): Zurückschießen; Ausweichen; Nichts tun` + figurenspezifische Reaktion falls vorhanden
- `- Befehl: normal / Lieutenant-Befehl extra / erzeugt keinen Befehl` (wer Befehle in den Pool gibt, steht auf der Karte)
- `- Empfohlen: Bewegen + Schießen; …` (2–3 Kombinationen)
- `- Warnung: …` (der eine tödliche Fehler)

## Bilder: Ausweisbild und Waffenbilder (Entscheidung Rinaldo 2026-12-29)
- **Eigenes quadratisches Ausweisbild je spielbarer Figur**, nur für die Spielkarte: Kopf/Schultern, Blick in die Kamera, ruhiger Hintergrund, wie ein Dienstausweis-Foto. Es kommt in den Abschnitt „Spielen“ der Charakterkarte (Profil-Abschnitt „Spielkarte“ in HTML/PDF) und auf die A5-Karte — zusätzlich zu Referenz-/Stimmungs-/Freizeitbild, ersetzt keines davon. Erzeugt aus dem Prompt-Profil/Referenzbild der Figur, damit dieselbe Person erkennbar bleibt; kein Text, kein Logo im Bild.
- **Quadratisches Bild je Waffe**, die die Figur in ihrer Missionsliste trägt: Waffe allein, diagonal, ruhiger Hintergrund, kein Text/Logo, eigenes Design (keine offiziellen Artworks). Waffenbilder werden **je Waffentyp einmal** erzeugt und von allen Figuren mit dieser Waffe wiederverwendet (z. B. Combi Rifle), nicht je Figur neu — sonst widersprechen sich dieselben Waffen auf verschiedenen Karten. Auf der Karte steht jedes Waffenbild neben Name und Reichweite (nah/mittel/weit) als eigener Knopf/Block, damit Anfänger sieht, womit er schießt.
- Welche Waffen eine Figur hat, steht in der Charakter-.md im Spielkarte-Abschnitt (`- Waffen: Combi Rifle (mittel/weit); Pistole (nah); Nahkampfwaffe (nah)`), abgeglichen mit der Missionsliste; Bildpfade ebenso (`- Ausweisbild: …`, `- Waffenbilder: …`). Einzige Quelle bleibt die Charakter-.md; Profil, Karten-PDF und HTML zeigen dieselben Bilder.
- Ablage: Ausweisbilder bei den Figurenbildern (`bilder/ausweis/<figur>.webp`), Waffenbilder zentral (`bilder/waffen/<waffe>.webp`), quadratisch, WebP für HTML, für Druck-PDF ausreichend groß (mind. 800 × 800).
- Prüfung: 132/132 Ausweisbilder vorhanden, jede in den Listen vorkommende Waffe hat genau ein Bild, keine Karte zeigt eine Waffe ohne Bild oder ein Bild ohne Waffe in der Liste.

## Mehrere A5-Karten je Figur (Entscheidung Rinaldo 2026-12-29)
Es dürfen **mehrere A5-Karten je Figur** werden, damit alle Informationen für einen Anfänger groß und lesbar draufpassen. Lieber zwei klare Karten als eine überfüllte: Schrift und Knöpfe werden nicht verkleinert, um alles auf eine Karte zu pressen.

### Standard-Aufteilung
- **Karte 1/2 — Wer sie ist + Aktivierung:** Vorderseite Ausweisbild, Name, Rolle, Fraktion, Spielsatz, Stärke/Schwäche/Preis, Anfänger-Werte und QR. Rückseite „Was kann ich jetzt tun?“ mit Dein Zug, Befehl, zwei kurze oder eine lange Aktion, empfohlene Kombinationen und Warnung.
- **Karte 2/2 — Waffen + Ausrüstung + Reaktion:** Vorderseite jede Waffe aus der Liste mit quadratischem Bild, Name, Reichweite und „wann gut“. Rückseite Ausrüstung/Fähigkeiten in einfachen Sätzen, Gegnerzug/ARO, Spezialist ja/nein und Abhak-Felder für Zustand.
- **Einfache Figuren:** eine Karte genügt, dann ohne Nummerierung beziehungsweise `1/1`.
- **Komplexe Figuren:** dritte Karte erlaubt, zum Beispiel `3/3` für viele Waffen, Hacken/Heilen, Tarnung, Drohnen oder Sonderregeln. Keine Figur bekommt eine Zusatzkarte nur für Hintergrundtext.
- Aktivierung wird nicht mitten im Entscheidungsbaum auf zwei Karten zerrissen: Dein Zug bleibt zusammen auf Karte 1; ARO steht vollständig auf der letzten Karte.

### Nummerierung und Zusammengehörigkeit
- Jede Karte trägt groß **Name + Kartennummer**, zum Beispiel `Mara Voss · Karte 1/2` und `Mara Voss · Karte 2/2`, dazu kleines Ausweisbild und gleiche Fraktionsfarbe/Farbkante auf allen Karten der Figur.
- Auf Karte 1 steht `Weiter: Waffen und Ausrüstung auf Karte 2/2`; auf Karte 2 steht `Aktivierung auf Karte 1/2`. So findet ein Anfänger die andere Karte, ohne zu suchen.
- QR zum Charakterprofil auf Karte 1; weitere Karten tragen denselben kurzen Profil-Code/Link als Text, damit ein einzelner gefundener Teil zuordenbar bleibt.
- Pakete zählen künftig **Figuren und physische Karten getrennt** (zum Beispiel 37 Figuren, 74 Karten). Druck-PDF sortiert alle Karten einer Figur direkt hintereinander, Vorder-/Rückseiten paarweise; A4-2er legt nicht zwei Figuren so zusammen, dass ihre Kartensätze auseinandergerissen werden.
- HTML zeigt denselben Satz als nummerierte Karten untereinander mit Sprunglinks `Karte 1/2` / `Karte 2/2`; Inhalt und Reihenfolge wie Druck.
- In der Charakter-.md bleibt ein einziger Abschnitt `### Spielkarte (A5)` die Quelle; daraus wird die Kartenanzahl erzeugt. Prüfung: Nummerierung lückenlos `1/n` bis `n/n`, jede Waffe/Ausrüstung genau einmal, keine Aktivierungs-Aktion doppelt oder fehlend.

## Druckbares PDF
- A5 einzeln (Druckerei/Kopierer) und 2× A5 auf A4 mit Schnittmarken (Zuhause)
- Vorder-/Rückseite je Karte paarweise, alle Karten einer Figur hintereinander, Duplex-Anleitung eine Zeile
- Auswahl-PDFs: je Mission (Pakete oben), je Band (68 / 52 / 48), alle 132
- Schwarz-Weiß-tauglich, Fraktionsfarbe nur Schrift/Linie wie Buchlayout
- Papier-Empfehlung: 250–300 g, oder laminiert

## Datenquelle — Zusatzinfos in den Charakter-.md
Entscheidung Rinaldo 2026-12-29: **Alle zusätzlichen Informationen für die Spielkarten werden bei den Charakter-.md-Dateien angehängt**, für die 132 spielbaren Figuren. Keine zweite Datenhaltung nur für Karten — die Charakter-.md ist die eine Quelle, Karten werden daraus erzeugt.

- Ort: je Figur ein eigener Unterabschnitt **`### Spielkarte (A5)`** am Ende ihres Abschnitts in `charakterbuch/CHARAKTERBUCH.md` (dort stehen alle 170 Figuren als `## N. Name`). Nur die 132 Listenfiguren bekommen den Unterabschnitt, die übrigen 38 nicht — so ist an der Datei selbst ablesbar, wer spielbar ist.
- Feste Felder, immer gleiche Reihenfolge und Schreibweise, damit das Bau-Programm sie sicher auslesen kann:
  - `- Spielsatz: …` („In einem Satz spielen“)
  - `- Stärke: … / Schwäche: … / Preis: …` (Vorderseite, drei Stichworte)
  - `- Werte: Bewegung …, Schießen …, Nahkampf …, Rüstung …` (Stufen schwach/mittel/stark), `- Spezialist: ja/nein, wofür`
  - `- Fähigkeit 1: Name — ein Satz für Dummies` (max. 3, Fähigkeit 2/3 nur wenn vorhanden)
  - `- Waffe: Name, Reichweite nah/mittel/weit`
  - `- Am Tisch: …` (was die Figur in der Mission tut)
  - `- Merksatz: …`
  - Aktivierungs-Felder: `- Aktionen eigener Zug: …`, `- Lange Aktion: …`, `- Reaktion (ARO): …`, `- Befehl: …`, `- Empfohlen: …`, `- Warnung: …` (siehe Abschnitt „Aktivierung“)
- Abhak-Felder (verletzt/bewusstlos/tot, Munition/Extra) stehen nicht in der .md, sie sind auf jeder Karte gleich und kommen aus der Karten-Vorlage.
- Bild, Name, Rolle, Fraktion, QR-Ziel kommen wie bisher aus Sheet/Liste (`charakter-sheets/slot-zuordnung.json` sagt, welche Figur in welcher Liste steht, daraus auch die Missionspakete).
- Prüfung vor dem Bau: Zählskript — genau 132 Figuren mit `### Spielkarte (A5)`, alle Pflichtfelder gefüllt, max. 3 Fähigkeiten; fehlende/leere Felder als Liste melden statt Karten mit Lücken zu bauen.
- Korrektur an einer Karte heißt immer Korrektur in der Charakter-.md, dann neu erzeugen — nie nur in der PDF/HTML ändern.
- Programm ins Repository, PDF/HTML aus denselben Daten wie Charakterbuch.

## Sichtbar beim Charakter — einzige Quelle
Entscheidung Rinaldo 2026-12-29: **Die Spielkarten-Infos sind auch beim Charakter sichtbar, als einzige Quelle. Das Karten-PDF wird aus dieser Quelle erstellt.**

- Der Unterabschnitt `### Spielkarte (A5)` ist kein versteckter Bau-Datensatz: Er erscheint als eigener, aufklappbarer Abschnitt **„Spielkarte“** direkt im Charakterprofil — in der Charakter-HTML (`charaktere.html#figur-N`) und im Charakterbuch-PDF, bei genau den 132 spielbaren Figuren. Die übrigen 38 haben keinen solchen Abschnitt.
- Sichtbar heißt derselbe Inhalt wie auf der Karte: Spielsatz, Stärke/Schwäche/Preis, Werte, Spezialist, Fähigkeiten, Waffe, Am Tisch, Merksatz. Leser sieht am Profil, wie die Figur gespielt wird, ohne erst die Karte zu drucken; QR auf der Karte führt genau zu diesem Abschnitt.
- **Einzige Quelle:** `charakterbuch/CHARAKTERBUCH.md` mit dem `### Spielkarte (A5)`-Unterabschnitt. Daraus werden erzeugt: (1) Abschnitt „Spielkarte“ in Charakter-HTML und Charakterbuch-PDF, (2) A5-Karten-PDF (einzeln, A4-2er, Pakete je Mission/Band/alle 132), (3) Karten-Ansicht/Download in der HTML je Mission. Keine zweite Fassung der Werte/Texte in Karten-Vorlage, HTML oder PDF pflegen.
- Abhak-Felder bleiben reine Karten-Vorlage (auf jeder Karte gleich, kein Figuren-Inhalt), sie stehen nicht im Profil.
- Änderung an Werten/Fähigkeiten/Spielsatz immer nur in der Charakter-.md; danach Charakter-HTML, Charakterbuch-PDF und Karten-PDF neu erzeugen, damit alle drei denselben Stand zeigen. Vor dem Bau Prüfung 132/132 wie oben; weicht ein erzeugtes PDF/HTML von der .md ab, gilt die .md und wird neu gebaut, nie umgekehrt korrigiert.

## Aufgabenliste
- AK-01 Umfang: erledigt — nur 132 Listenfiguren, Pakete je Mission (Rinaldo 2026-12-29)
- AK-02 Anfänger-Werte festlegen: Stufen schwach/mittel/stark (Empf.) oder Zielzahlen
- AK-03 Musterkarten Mara + eine Shasvastii + eine Verstärkungsfigur bauen, Sichtprüfung
- AK-04 Zusatzinfos je der 132 Figuren als `### Spielkarte (A5)` in `charakterbuch/CHARAKTERBUCH.md` anhängen (Spielsatz, Stärke/Schwäche/Preis, Werte, Spezialist, max. 3 Fähigkeiten, Waffe, Am Tisch, Merksatz) + Zähl-/Vollständigkeitsprüfung 132/132
- AK-05 QR Sheet/Liste je Karte erzeugen und scan-prüfen
- AK-06 Abschnitt „Spielkarte“ sichtbar im Charakterprofil: Charakter-HTML + Charakterbuch-PDF, nur 132 Spielbare, direkt aus `### Spielkarte (A5)` erzeugt
- AK-07 Karten-PDF aus derselben Quelle: A5 + A4-2er mit Schnittmarken, Auswahl je Mission/Band/alle 132; HTML: Karten zum Ansehen/Herunterladen je Mission
- AK-08 Druckprobe, Lesbarkeit Handy/PC, dann alle 132 erzeugen
- AK-09 Aktivierung als Knöpfe/Entscheidungsbaum: Vorlage DEIN ZUG (Befehl → zwei kurze oder eine lange Aktion) / GEGNERZUG ARO (eine Reaktion), Universal-Aktionen aus Vorlage, figurenspezifische Knöpfe aus Charakter-.md; Mara-Probe damit neu bauen und Sichtprüfung, ob ein Anfänger ohne Erklärung losspielen kann
- AK-10 Aktivierungs-Felder (Aktionen, Lange Aktion, ARO, Befehl, Empfohlen, Warnung) je der 132 Figuren in die Charakter-.md, Prüfung 132/132
- AK-11 Quadratisches Ausweisbild je der 132 Figuren erzeugen (aus Prompt-Profil/Referenzbild), in Abschnitt „Spielen“ der Charakterkarte und auf A5-Karte, Pfad in Charakter-.md, Prüfung 132/132
- AK-12 Waffen je Figur aus Missionsliste in Charakter-.md (`- Waffen: …`), quadratisches Bild je Waffentyp einmal zentral erzeugen und wiederverwenden, auf Karte neben Name/Reichweite, Prüfung jede Listenwaffe hat ein Bild
- AK-13 Mehrkarten-Satz je Figur: Standard 1/2 Identität/Aktivierung + 2/2 Waffen/Ausrüstung/ARO, einfache Figuren 1/1, komplexe 3/3; Name/Nummer/Ausweisbild/Farbkante auf jeder Karte, Pakete zählen Figuren und Karten getrennt, Prüfung Nummerierung lückenlos

## Offene Fragen
- AK-F01 Werte als Stufen statt Zahlen? Empf. Ja, Anfänger
- AK-F02 Rückseite mit Abhak-Feldern? Empf. Ja
- AK-F03 Aktivierungs-Knöpfe auch als Streifen auf der Vorderseite? Empf. Ja, Kurzform; voller Baum Rückseite oben
