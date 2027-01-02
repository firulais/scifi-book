# Konzept Gelesen-Marker je Abschnitt (2026-12-28)

## Ziel
Leser sieht im Roman, welche Abschnitte er schon gelesen hat. Browser merkt es sich lokal, kein Konto, kein Server.

## Vorschlag
- Je Abschnitt ein kleiner Knopf "Gelesen" / Häkchen in der Abschnitts-Überschrift oder am Abschnittsende.
- Antippen schaltet um: gelesen = Häkchen und Überschrift gedämpft, ungelesen = normal.
- Automatisch als gelesen markieren, wenn Abschnitt geöffnet und bis zur Entscheidung gescrollt wurde. Manuell jederzeit korrigierbar.
- Speicherung localStorage je Band: open-or-burn-gelesen-band1 = Liste der Abschnittsnummern. Band 2/3 getrennt.
- Fortschritt je Akt und Band: "Akt 1: 12 von 56 gelesen", "Haupttrack: 8 von 100".
- Knopf "Weiterlesen" springt zum ersten ungelesenen Haupttrack-Abschnitt.
- Pseudo-Abschnitt Mission bekommt "Gespielt"-Marker statt Gelesen.
- Zurücksetzen je Band mit Rückfrage.
- Hörbuch teilt denselben Speicher: gehörter Abschnitt zählt als gelesen, optional abschaltbar.

## Offene Fragen
- G-01 Automatisch markieren oder nur manuell?
- G-02 Hörbuch zählt mit oder getrennt?
- G-03 Fortschritt anzeigen oder nur Häkchen?

## Entscheidung unclesrouge 2026-12-28
Automatisch plus manuell, Hörbuch zählt mit, Fortschritt anzeigen. Umgesetzt in app.js/style.css, Hörbuch-Spieler schreibt bei "ended" in open-or-burn-gelesen-band1.
