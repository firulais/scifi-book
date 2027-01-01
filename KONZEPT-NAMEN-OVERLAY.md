# Konzept: Figurennamen im Roman antippen

Stand 2027-01-01. **Nur Konzept. Gebaut wird erst nach Freigabe.**

## Ziel
Namen im Romantext sind dezent gekennzeichnet. Antippen öffnet ein Overlay mit Portrait und den wichtigsten Angaben, ohne die Lesestelle zu verlieren.

## Bestand (geprüft)
- Band 1–3 (Haupttrack) und Shasvastii-Track: aufklappbare Figuren-Chips je Abschnitt mit Karte.
- Band 4, Band 5, Shindenbutai, Nomads, ALEPH: keine Figuren-Chips.
- Charakterbuch: 201 Figuren, Portrait `figur-NN-1.webp` für 178.
- Die heutige Karte zeigt auch Texte aus späteren Bänden (z. B. in Band 1 „Roman: Paper Flag“, „Roman: Two Lieutenants“): Spoiler.

## Vorschlag
**Kennzeichnung**
- Feine gepunktete Unterstreichung in der Akzentfarbe, Textfarbe bleibt.
- Nur das erste Vorkommen je Abschnitt und Figur.
- Schalter „Namen markieren“ (an/aus), je Gerät gemerkt.

**Overlay**
- Handy: Blatt von unten. Computer: kleine Karte in der Mitte.
- Inhalt: Portrait, Name, Fraktion, Rolle, ein spoilerfreier Satz, Link „Ganze Figur“ (mit Hinweis „kann Spoiler enthalten“).
- Schließen: Tipp daneben, ✕ oder Esc.
- Ohne Portrait: Initialen im Kreis.

**Technik (Variante B)**
- Ein Skript `docs/assets/figuren.js` sucht die Namen beim Öffnen eines Abschnitts. Romanseiten und Bauskripte bleiben weitgehend unverändert.
- Ein Datenfile je Band, erzeugt aus dem Charakterbuch.
- Mehrdeutige Namen (Voss, Tomas, Ana, Almeida …): längster Treffer zuerst; Kurzform nur, wenn sie innerhalb des Bandes eindeutig ist, sonst bleibt sie unmarkiert. Ausnahmen in einer kleinen Liste je Band.

## Varianten
| | Vorteil | Nachteil |
|---|---|---|
| A: Markierung beim Bauen ins HTML | Ergebnis fest und prüfbar | 6+ Bauskripte ändern, alle Seiten neu |
| **B: Markierung im Browser (empfohlen)** | eine Stelle, alle Tracks, leicht abschaltbar | Fehlzuordnungen sieht man erst im Browser, braucht Prüfskript |
| C: nur Chips auf alle Tracks ausweiten | wenig Aufwand | Namen im Text bleiben ohne Funktion |

## Vor- und Nachteile der Idee
Vorteile: Anfänger behalten den Überblick; Lesestelle bleibt; nutzt vorhandene Portraits und Texte.
Nachteile: Markierungen stören etwas den Lesefluss; Spoilergefahr ohne eigene Kurztexte; Kurztexte je Figur und Band sind Autorenarbeit; Namensverwechslungen möglich.

## Offene Entscheidungen
1. Erstes Vorkommen je Abschnitt (Vorschlag) oder jedes?
2. Kurztext: nur Rolle (sofort, Vorschlag für den Start) oder zusätzlich ein Satz je Band (Muse, ab Jänner)?
3. Vorhandene Chips behalten oder ersetzen?

## Aufgaben
- [ ] NO-01 Entwurf an Band 1, Abschnitt 1, als Vorschau (nicht öffentlich verlinkt)
- [ ] NO-02 Datenfile je Band aus dem Charakterbuch, nur spoilerfreie Felder
- [ ] NO-03 figuren.js: Markierung, Overlay, Schalter
- [ ] NO-04 Prüfskript: mehrdeutige und nicht gefundene Namen je Band
- [ ] NO-05 Alle Tracks, Test am Handy
- [ ] NO-06 Optional: Kurzsätze je Band (Muse)
