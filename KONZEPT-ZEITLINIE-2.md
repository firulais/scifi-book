# Konzept: Zeitlinie, zweite Fassung

Stand 2026-12-30. Ersetzt nichts, bis Rinaldo freigibt. Ergänzt `KONZEPT-ZEITLINIE.md`.

## Befund zur heutigen Seite

- Neun Textblöcke, keine Jahre, kein Bild, nichts zum Antippen. Liest sich wie eine Liste.
- Block 1 presst rund sechzig Jahre zusammen. Die NeoKolonialkriege fehlen ganz, ebenso der erste Kontakt als Ereignis.
- Unter „Unsere Geschichten“ fehlen Band 4 und 5.
- Der Text steht im Python-Code statt in einer `.md`.

## Die Idee: Nicht die Kriege, sondern wie alt jemand dabei war

Die Zeitlinie ist eine senkrechte Linie, am Handy mit dem Daumen lesbar. Links die großen Ereignisse, rechts unsere Menschen als farbige Lebensfäden: Sie beginnen bei der Geburt. Man tippt auf eine Figur, und jedes Ereignis zeigt, wie alt sie war und was es ihr genommen oder gegeben hat. Ein Satz in ihrer Stimme, mit Sprung in den Romanabschnitt.

## Rückgrat mit belegten Jahren

Quelle: Infinity RPG Corebook, Chronologie, gedruckte S. 13–25. In eigenen Worten. NC = Neuer Kalender, Jahr 0 ist die Ankunft von O-12 auf Concilium Prima.

| NC | Ereignis | Was es für Menschen heißt | S. |
|---|---|---|---|
| davor | PanOceania, Yu Jing, Haqqislam; ALEPH; Cube | Tod wird verhandelbar | 13–18 |
| 1 | Gründung der Bakunin | Leben ohne ALEPH wird möglich | 19 |
| 10 | Violent Intermission | ALEPHs Kommandos auf einem Mutterschiff, so die Nomaden. Bewiesen ist es nicht | 20 |
| 14 | Phantom-Konflikt | Krieg, den niemand zugibt | 20 |
| 21 | Krisenjahrzehnt | Konzerne kämpfen mit Söldnern | 20–21 |
| 29 | Paradiso entdeckt | Die Kolonie, um die alle streiten | 21 |
| 42 | NeoKolonialkriege | PanOceania gegen Yu Jing, auch um Acontecimento | 22 |
| 52 | Ariadna wiedergefunden | Die Verlorenen leben | 23 |
| 60 | Erste Paradiso-Offensive | Die Combined Army ist da, Shasvastii schon in den eigenen Reihen | 24 |
| 64 | Zweite Offensive | Die Flotten sperren Paradiso ab | 24 |
| 66 | Vertrag mit den Tohaa | Die Menschheit ist nicht allein | 25 |
| 67 | „Heute“ im Corebook | Stillstand, der nicht hält | 25 |

## Nach der Zweiten Offensive: Reihenfolge belegt, ohne Jahr

Quelle: „Infinity: A Narrative Guide of Events“ (Rinaldos Drive), in eigenen Worten.

1. **Flamestrike:** Die Combined Army überfällt die Insel Flamia.
2. Die Nomaden besetzen dabei das Kraftwerk Zhurong und geben es Yu Jing nicht zurück.
3. Der Nomaden-Frachter Sandinista wird aufgebracht, Shasvastii nutzten einen Schmuggelring.
4. **Strikezone Wotan:** Yu Jing gegen Nomaden um das Sprungtor, die Combined Army nutzt das Chaos. Drei junge Hacktivisten schleusen die Datei B4ckd00r hinaus.
5. Zwei von ihnen sterben, die dritte taucht auf der Seite der Combined Army wieder auf.
6. **B4ckd00r:** Die Liste mutmaßlicher Kollaborateure wird öffentlich. Überall Verdacht. Auch die japanische Generalin Tanemura steht darauf.
7. Eine freie Reporterin deckt auf: Die JSA-Truppen am Orbitalkonsulat Báijīng starben durch eigenes Feuer.
8. **Japanischer Aufstand.**
9. Danach: Suche nach den B4ckd00r-Fragmenten, Funde in Kurage auf Dawn.

**Dritte Offensive:** nach dem Aufstand. Quelle nur aus dem Internet, nicht am Buch geprüft:
- Lesereihenfolge im Corvus-Belli-Forum (Fanbeitrag): Uprising vor Third Offensive. https://forum.corvusbelli.com/threads/lore-book-sequence.42569/
- Deutsche Fan-Leseliste (O-12 Podcast): Aufstand ca. NC 74, Dritte Offensive ca. NC 75. Inoffiziell. https://o12podcast.substack.com/p/die-definitive-infinity-leseliste
- Der Klappentext des Buchs sagt dagegen „direkt nach Campaign Paradiso“. https://www.human-sphere.com/Books

Auf der Seite (Entscheidung Rinaldo 30.12.): Unsichere Jahre dürfen mit „vermutlich“ stehen. Werte siehe Abschnitt „Jahre“.

**Für die Seite:** Das ist eine Kette aus Menschen, nicht aus Schlachten. Ein Frachter, drei Jugendliche, eine Liste, eine Reporterin, ein Aufstand. Genau so erzählen.

## Was die Bücher für unsere Geschichten hergeben

1. **Acontecimento wurde belagert**, im Krieg mit Yu Jing. Wer in Porto Azul alt genug ist, erinnert sich. Das ist näher als Paradiso.
2. **Die Shasvastii haben 60 NC die Planetenarmee von innen zerlegt.** Für Sshaes Volk ist Unterwanderung also erprobtes Handwerk, für Menschen ein Trauma: Wem in der eigenen Einheit kann man trauen?
3. **Generationen:** Liegt unsere Gegenwart nach 67 NC, ist Shohei mit 52 vor den NeoKolonialkriegen geboren und Akari mit 47 ebenso. Sie haben den Krieg gegen Yu Jing erlebt, Jüngere kennen nur die Aliens.
4. **Die Bakunin-Nacht (10 NC)** ist für die Nomaden in Band 3 der Grund, ALEPH nie zu glauben. Sela kommt genau aus der Abteilung, der man sie zuschreibt. Das gibt Band 4 und 5 Zündstoff.

Punkte 1 bis 4 sind Vorschläge. Sie sind noch nicht gegen alle Romanstellen geprüft.

## Aufbau der Seite

- Oben: Filter „Alles“, „PanOceania“, „Nomaden“, „JSA“, „Shasvastii“, „ALEPH“.
- Die Linie. Ereignisse, die eine gewählte Figur erlebt hat, leuchten in ihrer Fraktionsfarbe.
- Unsere fünf Bände als Titelbilder am unteren Ende der Linie.
- **Ohne Spoiler:** Lebensfäden enden beim Start von Band 1, niemand erfährt hier, wer stirbt.
- Je Zeitalter ein Stimmungsbild (Muse).

## Umsetzung

1. `ZEITLINIE.md`: Ereignisse und je Figur Geburtsjahr und Sätze. Einzige Quelle (Rechtschreibung und Ton dort prüfbar).
2. Claude: Generator und Seite. Muse: Sätze der Figuren und Bilder, je Figur gegen die Romane geprüft.
3. Alter vorher gegen Charakterbuch und Figurendateien abgleichen.

## Jahre (entschieden am 30.12.)

Belegte Jahre bis NC 67 aus dem Corebook ohne Zusatz. Danach mit „vermutlich“, nach der Fan-Chronologie von Human Sphere (nur als Suchauszug gesehen, Seite ließ sich nicht öffnen): https://human-sphere.com/Chronology

| Ereignis | Anzeige |
|---|---|
| Flamestrike | vermutlich NC 67 |
| Strikezone Wotan | vermutlich NC 68 |
| Japanischer Aufstand | vermutlich NC 69 |
| B4ckd00r | vermutlich NC 69–70 |
| Dritte Offensive | vermutlich NC 71 |

- **Widerspruch 1:** Eine deutsche Fan-Leseliste nennt NC 74 (Aufstand) und NC 75 (Offensive). Human Sphere passt besser zum Corebook („heute“ = 67), daher Vorrang.
- **Widerspruch 2:** Human Sphere führt B4ckd00r nach dem Aufstand. Laut Narrative Guide wird die Liste vorher bekannt. Die Reihenfolge folgt dem offiziellen Guide.

## Offene Frage

- Welches Jahr ist unsere Gegenwart? Vorschlag: „nach NC 71“, ohne genaue Zahl.
