# Konzept: Menü in der Web-Version am Computer (30.12.2026)

Status: umgesetzt am 30.12.2026 (`tools/menue.js`). Entwurf: `konzept-karten/menue-desktop.jpg`.

## Problem
Rund 27 gleichrangige Links in vier Zeilen. Band, Art (Roman, Hörbuch, Missionen) und Seite sind
vermischt, die Beschriftungen uneinheitlich („4 PanO“, „Shas Hörbuch“), man sucht.

## Vorschlag
1. **Eine Zeile:** Serientitel · Weiterlesen · Bände ▾ · Figuren · Galerie · Zeitlinie · Hell/Dunkel.
2. **Bände ▾** öffnet fünf Titelbild-Karten wie im Handy-Menü: Lesen, Hören, Spielen, je Seite eine Zeile.
3. **Auf Buchseiten eine zweite, schmale Zeile:** Bandname mit Lesen · Hören · Spielen; bei zwei Seiten
   zusätzlich der Wechsel (PanO / Shasvastii bzw. ALEPH) mit Spoiler-Hinweis.
4. **Figuren:** ein Eintrag, die Auswahl Band 1–3 / 4 / 5 steht auf der Seite.
5. **Start** entfällt, der Serientitel führt zur Startseite.
6. **Weiterlesen** nur, wenn schon etwas gelesen wurde.

Neue Gegenseiten (Band 2, 3) kommen als zweite Zeile in die Karte, das Menü wächst nicht.

## Umsetzung später
Eine Quelle für beide Menüs: `tools/menue.js` (heute nur Handy) auch für breite Bildschirme.
