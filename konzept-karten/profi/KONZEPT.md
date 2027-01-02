# Konzept für Muse: Profi-Spielkarten A5

Vorlage zum Nachbauen: `Mara-Voss-Muster.pdf`, Quelltext `muster.py` (im selben Ordner, erzeugt `muster-mara.html` und das PDF).
Eigenes Design im Stil eines Sci-Fi-Taktikspiels. Keine offiziellen Infinity-Logos, Symbole oder Grafiken.

Ersetzt die Vorgabe „ruhig wie ein Dienstausweis“ erst nach unclesrouges Freigabe.

## Ziel
Ein Spieler findet seine Zahl in 3 Sekunden, ohne zu lesen.

## Regeln
1. **Eine Seite, eine Frage.** 1: Wer bin ich, wie gut treffe ich? 2: Was tue ich? 3: Wie reagiere ich?
2. **Zahl vor Text.** Aktionszahl 35 pt, darunter höchstens 5 Wörter.
3. **Keine Fließtextabsätze.** Keine Zielzahl-Listen im Satz: Waffen sind Reichweitenbalken.
4. **Jede Aktion ist eine Kachel** mit Icon, Verb, Zahl. Gleiche Aktion, gleiche Farbe, gleiches Icon, auf allen Figuren.
5. **Reaktion sieht anders aus:** Warnstreifen-Rahmen, dunkelroter Kopf. Auch schwarzweiß erkennbar.
6. **Bilder groß:** Porträt ein Drittel der Seite 1, Waffenbild neben jedem Balken.
7. **Nie Farbe allein:** immer Zahl, Wort oder Schraffur dazu.
8. **Passt es nicht, wird gekürzt**, nicht verkleinert.

## Farben
| Zweck | Wert |
|---|---|
| Kopf / Werte | `#0c2233` |
| PanOceania-Akzent | `#19a7e0` |
| Reaktion | `#3a1008` / `#ff6a2b` |
| Band gut / mittel / schwer / geht nicht | `#7ee0a0` / `#ffd36b` / `#f5a08a` schraffiert / `#d5dbe0` |

Andere Fraktionen: nur den Akzent tauschen.

## Was von der Karte verschwindet
Spielbeispiel, Stärke/Schwäche/Preis, Merksatz, Erklärungen zu BTS und S: ins Charakterbuch.

## Umsetzung
- Werte aus der Charakter-.md, nicht im Generator fest verdrahten (im Muster sind sie fest).
- Die Icons im Muster sind Platzhalter im Skript. Das Set aus `bilder/spielkarten/icons/` darf sie ersetzen, wenn es bei 9 mm klar lesbar ist.
- Erst nur Mara, dann ein Spieltest, dann die übrigen Figuren.

## Abnahme
- [ ] 3 Seiten A5, nichts abgeschnitten (PDF als Bild ansehen)
- [ ] Kein Textblock mit mehr als zwei Zeilen
- [ ] In Graustufen gedruckt noch unterscheidbar
- [ ] Ein Neuling findet „Womit treffe ich auf 30 cm?“ in 3 Sekunden
