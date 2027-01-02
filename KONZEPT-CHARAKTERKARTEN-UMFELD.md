# Konzept: Charakterkarten mit Einsätzen, Umfeld und Zusammenspiel

Stand 2027-01-01 (Claude, nach Vorgabe unclesrouge). **Nur Konzept, Umsetzung erst auf unclesrouges Wort.**

## 1. Ziel

Viele Figuren stehen nur in den Army-Listen der Missionen, haben aber eine eigene
Persönlichkeit. Die Charakterkarte (`charaktere.html`) soll zeigen:

1. in welchen Missionen die Figur vorkommt, als Liste mit Links,
2. ihr direktes Umfeld, vor allem entlang der Hierarchien,
3. wie die Figuren im großen Ganzen zusammenspielen.

## 2. Bestand (gezählt am 2027-01-01)

- 201 Figuren, jede hat ein Feld **Hierarchie** (Fließtext, Namen werden schon verlinkt).
- `charakter-sheets/slot-zuordnung.json`: 60 Listen für Band 1–3. Darin 109 Figuren,
  74 davon kommen in keinem Roman vor. 63 haben noch kein Ausweisbild.
- Die Listen von Band 4 und 5 stehen **nicht** in dieser Datei (CK-01).
- 30 Figuren stehen weder in einer Liste (Band 1–3) noch im Roman.
- Die Missionsseiten haben Sprungmarken `#mission-1` bis `#mission-5`.

## 3. Aufbau der Karte

Neu, unter der Kurzbeschreibung:

### „Kommt vor in“

Eine Zeile je Mission, nach Band sortiert, jede mit Link:

- Band 1 · Mission 2 „Titel“ · PanO · Liste 150 und 300 · Rolle in der Liste

Gibt es keinen Einsatz: „In keiner Mission.“ Romane stehen darunter als eigene Zeile
(„Im Roman: Band 1, Band 3“).

### „Umfeld“

Runde Ausweisbilder mit Name und Link, in Gruppen:

- **Über mir** (Vorgesetzte), **Neben mir** (Gleichgestellte, Team), **Unter mir**
- **Wichtig für mich** (Familie, Schuld, Gegner): je Person ein ganzer Satz

### „Im großen Ganzen“

2 bis 3 Sätze: Wozu gehört die Figur, wer braucht sie, was hängt an ihr.
Darunter ein Link auf die Übersicht ihrer Hierarchie.

## 4. Übersicht der Hierarchien

Eine eigene Seite, je Hierarchie ein Abschnitt:

- Kette von oben nach unten mit Ausweisbildern, antippbar
- Querverbindungen zu anderen Hierarchien (wer wem etwas schuldet, wer wen täuscht)
- je Band, was sich ändert (Kündigung, Versetzung, Seitenwechsel)
- am Handy als Liste von oben nach unten, kein breites Schaubild

## 5. Datenquelle

Alles kommt aus dem Charakterbuch, nichts wird in `docs/` von Hand gepflegt.
**Umgesetzt:** statt Feldern je Figur eine Datei `charakterbuch/HIERARCHIEN.md` (ein Baum je Kette).
Die folgenden Felder waren der erste Vorschlag.
Neue Felder je Figur:

```
**Vorgesetzte:** Name
**Unterstellte:** Name; Name
**Team:** Name; Name
**Verbindungen:** Name — ein Satz [Band]
**Im großen Ganzen:** 2 bis 3 Sätze
```

- „Unterstellte“ und „Vorgesetzte“ müssen in beide Richtungen zusammenpassen (Prüfskript).
- „Kommt vor in“ wird **nicht** von Hand geschrieben, sondern aus den Listen erzeugt.
- Das bisherige Fließtext-Feld **Hierarchie** ist die Vorlage und bleibt erhalten.

## 6. Spoiler

Umfeld und Übersicht verraten Wendungen. Vorschlag: sichtbar ist der Stand des ersten
Auftretens, Änderungen späterer Bände sind zugeklappt („Ab Band 3, verrät Handlung“).

## 7. Aufgaben

- [x] CK-01 Band 4 und 5: die vorhandenen `LISTEN.json` werden direkt mitgelesen, keine neue Datei nötig
- [x] CK-02 „Kommt vor in“ (`tools/baue_figuren.py`), nach Band gruppiert, 25 Links geprüft. Wirkt nach lokalem Bauen.
  Offen: Pater Anselm Riva und Vera Lindqvist stehen in Listen von Band 4/5, haben aber keinen Charakterbuch-Eintrag (CK-11)
- [x] CK-11 Karten 202 (Pater Anselm Riva) und 203 (Vera Lindqvist) aus den Blättern in `band5/FIGUREN.md`.
  Offen: Bilder (Ausweisbild, Referenz, Stimmung, Freizeit) entstehen lokal
- [x] CK-03 Muster in `MUSTER-UMFELD.md` (Andrade, Braga, Ibarra, Mara)
- [x] CK-04 Muster freigegeben (unclesrouge 2027-01-01)
- [x] CK-05 Alle Ketten in `charakterbuch/HIERARCHIEN.md` (12 Ketten)
- [x] CK-06 Prüfen beim Bauen: Meldung „Figuren ohne Kette“. Die Gegenrichtung stimmt von selbst, weil
  „Über mir“ und „Unter mir“ aus demselben Baum kommen
- [x] CK-07 „Umfeld“ auf den Karten
- [x] CK-08 Seite `hierarchien.html` (`tools/baue_hierarchien.py`), im Menü
- [ ] CK-09 Bildjob so erweitern, dass er auch Listenfiguren einplant; fehlende Ausweisbilder erzeugen
- [ ] CK-10 Am Handy und am PC abnehmen

Reihenfolge: CK-01 und CK-02 zuerst, sie brauchen keine neuen Texte.

## 8. Entschieden (unclesrouge 2027-01-01)

1. Die Übersicht der Hierarchien wird eine eigene Seite.
2. Spätere Wendungen sind zugeklappt, mit Spoilerwarnung (wie Abschnitt 6).
3. Bei den Romanen steht nur der Band, keine einzelnen Abschnitte.
