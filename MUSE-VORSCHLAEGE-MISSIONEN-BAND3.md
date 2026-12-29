# Vorschläge für Muse: Missionsbuch Band 3

- **Gelesen:** `missionsbuch-band3/MISSIONSBUCH-BAND3.md` vollständig, die fünf Karten `docs/assets/mission*.svg` zu Band 3, die Listen für Band 3 in `charakter-sheets/slot-zuordnung.json`
- **Stand:** `origin/main`, Commit b2de864
- **Status:** Vorschläge. Erst nach Rinaldos Freigabe umsetzen. Neue Regeln sind **Hausregeln**, keine offiziellen Infinity- oder ITS-Regeln.
- **Gilt weiter:** `KONZEPT-MISSIONEN-SPIELBAR.md` und `MUSE-ANLEITUNG-WUERFELPROBEN.md`
- **Nicht geprüft:** Punktesummen und Werte der Listen, Testspiel

---

## A. Zuerst: grobe Fehler

### A1. 8 von 11 Punkten fürs Nichtstun
Beispiel Mission 1, beide Seiten spielen keinen Zug:
- P2 „10 von 14 anwesend und unverletzt“: erfüllt (3)
- S1 „Messe bleibt funktionsfähig“: erfüllt (2)
- S2 „Kinder bleiben bei ihren Familien“: erfüllt (2)
- Alternativ-Classified „Niemand öffnet den Waffen-Schrank“: erfüllt (1)

Mission 5 hat dasselbe Muster. **Ursache:** Beide Seiten haben fast dieselben Ziele, und nirgends steht, **wer** den Punkt bekommt. „Geteilte Punkte“ ist keine Regel.

**Vorschlag (Rinaldo entscheidet):** Die beiden Seiten sind Rivalen um die Deutung. Jedes Ziel zählt für die Seite, die es **kontrolliert** (nur ihre Figuren innerhalb von 4″ / 10 cm) oder die die Aktion ausgeführt hat. Wer nichts tut, bekommt nichts.

### A2. Die Listen widersprechen der Geschichte
- Die 300er-Listen der Nomads enthalten eine **15. Figur** (Zoe Ferreira, in Mission 2 Marco Reyes). Das Buch lebt davon, dass die fünfzehnte Person fehlt. **Vorschlag:** streichen, die Liste bleibt bei 14 und 293 Punkten.
- Die **150er-Liste** hat nur 7 benannte Figuren (ohne Ruth, Ilya, Vera, Nadia). Damit sind unmöglich: „10 von 14 Namen“ (M1), Vera/Rafael (M2), Ruth spricht (M3), Ilya und Ruth (M4). **Vorschlag:** je Mission eine 150er-Liste mit den Figuren, die ihre Ziele brauchen, oder die Ziele für 150 Punkte anpassen.

### A3. Fast alle Classifieds sind geschenkt
Man muss nur etwas sagen. Siehe B.

### A4. Karten
- **Mission 4 hat keine Aufstellungszone für die Gäste.**
- **Mission 5:** Der Datenkern liegt **in** der Nomads-Zone, rund 14″ von den Gästen.
- **Mission 2:** Quartierbuch und Schuldenliste liegen **im** Unterdeck der Nomads.
- **Mission 1:** Die Liste liegt **in** der Zone der Gäste.
- Siehe C.

### A5. Ziele ohne Ziel
„Informant“ (M2) und „Saboteur“ (M3) sind nirgends festgelegt. Niemand kann wissen, wen er markieren soll.

### A6. Kartendateien fehlen
Buch und `band3/baue_band3.py` erwarten `missionsbuch-band3/svg/`. Der Ordner fehlt im Repository, wie bei Band 2.

### A7. Widerspruch bei den Kindern
„Das Schiff als Regel“: Wer Kinder in Sicherheit bringt, bekommt **keine Punkte**, „das ist der Punkt“. Mission 1 und 4 geben dafür **2 Punkte**. **Vorschlag:** Die Regel behalten, die Sekundärziele ersetzen.

---

## B. Classifieds neu: jedes braucht eine Handlung

| M | Seite | Vorschlag (kurze Aktion, wenn nichts anderes steht) |
|---|---|---|
| 1 | Gäste | Mara macht eine Aktion bei Elena |
| 1 | Liste | Lucia **oder** Tobias macht eine Aktion bei Mara |
| 2 | Gäste | Denis macht eine Aktion am Quartierbuch (WIP) |
| 2 | Liste | Vera und Rafael stehen am Ende in Basenkontakt |
| 3 | Gäste | Mara steht am Ende innerhalb von 4″ um einen Lieutenant ihrer Wahl |
| 3 | Liste | Bruno und Lucia **oder** Miriam und Tobias stehen am Ende in Basenkontakt |
| 4 | Gäste | Lina bringt ein Kind in eine Kapelle oder ein Quartier (ist schon gut) |
| 4 | Liste | Anselm ist bis zum Ende nicht bewusstlos und hat keinen Angriff gemacht |
| 5 | Gäste | Mara macht eine Aktion am Datenkern |
| 5 | Liste | Lucia und Tobias stehen am Ende beide innerhalb von 4″ um Elena |

Die Alternativziele („Niemand öffnet den Schrank“, „Ruth spricht einen Satz“, „Elena sagt Marios Namen“) brauchen ebenfalls eine Aktion oder entfallen. „Zieht“ (Spielablauf) und „wählt“ (Missionen) vereinheitlichen.

---

## C. Karten

**Regel aus dem Konzept:** beide Zonen gleich groß und 12″ tief, jedes Ziel gleich weit entfernt oder gespiegelt.

- **Zonen:** Gäste an einer Kante, Liste an der gegenüberliegenden. Gruppe 1 und 2 teilen sich **eine** Zone. Alle Ziele auf die Mittellinie.
- **Mission 2:** „Drei Ebenen“ als drei nebeneinander liegende Streifen von West nach Ost, damit beide Zonen quer über alle Ebenen reichen. Treppen einzeichnen und regeln: Übergang nur dort.
- **Wände und Türen** fehlen. Die Räume sind lose Kästen, obwohl „Korridore sind Sichtlinien mit Türen“ die wichtigste Schiffsregel ist. Wände, Türen und Galerie (wie hoch, wie hinauf?) einzeichnen.
- **Lesbarkeit:** Die Zielsterne liegen auf den Raumnamen (Messe, Küche, Depot, Werkstatt, Lager). Die Legende liegt auf dem Spielfeld: darunter setzen.

---

## D. Regeln, die für alle Missionen fehlen

- **Waffen der Gäste:** Im Roman liegen sie im Schrank. Sind die Gäste am Tisch bewaffnet? **Vorschlag:** In M1 bis 3 nein, bis der Schrank geöffnet wird (Aktion, Alarm +1).
- **Türen:** Öffnen als Aktion, gewaltsam öffnen Alarm +1. Woher weiß man, ob dahinter jemand schläft? Marker festlegen.
- **Küchenregel:** Was heißt „Elena kocht“, wenn Elena als Figur läuft? **Vorschlag:** Solange sie innerhalb von 4″ um die Küche ist.
- **Alarm:** Start 1, höchstens 3, mit festen Auslösern.
- **Kinder:** Die Töchter heißen laut Figurenbibel **Nina** (Lucia) und **Alba** (Carmen). Namen einsetzen.
- **Spielsprache** im Text ersetzen: „kein Hauptfiguren-Tod vor Mission 5“ (M3).

### Auto-Player

Für Band 2 ist entschieden: echte Figuren, nicht in den Listen. **Vorschlag, dasselbe hier** (bitte bestätigen):

| M | Figuren | Verhalten |
|---|---|---|
| 1–3 | keine; Kholod, A-12, Claire bleiben Ereignisse | wie im Buch |
| 4 | Juristin, Jonas Reber, Piotr Lan, Marek (Scharfschütze), alle aus dem Roman | rücken zum Depot vor, greifen nur an, wer sie angreift oder ihnen den Weg verstellt |
| 5 | dieselben vier, dazu O-12-Beobachter | halten die Andockschleuse |

Profile aus Army wählen und mit Werten ins Buch schreiben, nichts aus dem Gedächtnis.

---

## E. „Am Tisch“ je Mission

### Mission 1 — Die Liste sichern

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Liste lesen (Messe, Feldmitte) | Spezialist | WIP (Vorteile: Elena, Papierbuch, Gespräch) | P1 für das erste Team |
| Namen erfragen | jede Figur, an einer Nomads-Figur oder einem Namensmarker | keiner | ein Name für dein Team |
| Zivilisten in ein Quartier begleiten | jede Figur | keiner | Gruppe versorgt |

- **P2:** Wer am Ende mehr Namen gesammelt hat, mindestens fünf. Dafür 8 Namensmarker auf der Mittellinie, weil die Nomads sonst ihre eigenen Leute fragen.
- **S1:** Dein Team kontrolliert am Ende die Küche.
- **Durchsuchung (Ende Runde 2):** Wirkung nennen, z. B. das Quartier wird gesperrt.

### Mission 2 — Mario finden

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Spur lesen: Quartierbuch, Schuldenliste, Nachricht | Spezialist | WIP | die Spur gehört deinem Team |
| Verdächtigen aufdecken | jede Figur | WIP | Marker umdrehen |

- **P1:** Dein Team hat am Ende mindestens zwei der drei Spuren.
- **P2, Informant:** 4 verdeckte Marker, einer davon ist der Informant. Falscher Marker: kein Nachteil beim Aufdecken, erst beim **Beschuldigen** (Aktion) minus Ruf.

### Mission 3 — Zwei Befehle

- **P1 neu:** Die Gäste und die Liste wählen verdeckt **Zugriff** oder **Abbruch**. Aufdecken nach Runde 1. Zugriff = Aktion am Depot (WIP). Abbruch = Aktion an beiden Depot-Türen.
- **P2, Sabotage:** 3 Marker (Werkstatt, Korridor, Küche), einer ist echt. Entschärfen: Spezialist, WIP. Den Saboteur als Figur streichen, oder wie den Informanten mit Markern lösen. Im Roman ist er nicht an Bord.
- **„Nicht führbar“:** „laut benennen und verwerfen“ ist keine Spielregel. Ersetzen durch: Alarm +1.
- **Kaufangebot:** Wirkung nennen. **Vorschlag:** Annehmen gibt einer Figur +3 auf den nächsten Wurf und kostet am Ende 1 Zielpunkt.

### Mission 4 — Der Sin-Eater wartet

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Datenkern öffnen oder versiegeln | Spezialist | WIP | P2 |
| Familie begleiten (CivEvac) | jede Figur | keiner | in Kapelle oder Quartier |
| Verletzte bringen (CASEVAC) | jede Figur | keiner | zu Miriam oder Elena |

- **P1:** Dein Team kontrolliert am Ende den Korridor, und kein Zivilist wurde durch deine Angriffe getroffen.
- **S2 Verletzte:** festlegen, woher sie kommen. **Vorschlag:** Carmen beginnt mit dem Knie verletzt, eine zweite Person ab Runde 2.
- **Zum Roman:** Das Audit-Team ist dort schon vorher an Bord (siehe `MUSE-VORSCHLAEGE-ROMAN-BAND3.md`, A1). Beide Bücher gleich halten.

### Mission 5 — 293 Punkte

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Datenkern: löschen, versiegeln, übergeben oder verkaufen | Spezialist | WIP | P1; die Wahl bestimmt den Ausgang |
| Namen aussprechen: Aktion bei einer Figur der 14, Mario-Marker oder Elena | jede Figur | keiner | Name für dein Team |
| Schleuse halten | Kontrolle am Spielende | keiner | S1 |

- **P2:** Wer mehr Namen gesammelt hat: 3 Punkte, die andere Seite 1 Punkt ab fünf Namen. „Ein Punkt weniger je fehlendem Namen“ streichen, das ist ohne Verluste automatisch erfüllt.

---

## F. Kleinigkeiten

- Mission 1: „ALEPH-Audit-Depot“, im Roman ist es ein Tunguska-Audit-Depot.
- Wertungsstufen nach Punktzahl und die vier Ausgänge je Mission überschneiden sich. Festlegen, was am Kampagnenende gilt.

## Abnahme

- [ ] Ohne eine einzige Aktion hat jede Seite 0 Punkte
- [ ] Jede Mission: 6 Primär-, 4 Sekundär-, 1 Classified-Punkt
- [ ] Listen: 14 Figuren, keine fünfzehnte; 150er-Liste kann alle Ziele erfüllen
- [ ] Jede Karte hat beide Zonen, Wände und Türen
- [ ] `missionsbuch-band3/svg/` liegt im Repository, PDF und HTML neu gebaut und angesehen
- [ ] Testspiel Mission 1 mit einem Anfänger
