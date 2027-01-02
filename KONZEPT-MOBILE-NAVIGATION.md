# Konzept: Mobile Navigation — Lesen ohne halben Bildschirm Menü

Stand: 2026-12-28, von unclesrouge freigegeben („Kompakt: Titel, ☰ Menü, Hell/Dunkel, beim Scrollen weg“) und umgesetzt.
Umsetzung: `docs/assets/style.css` + Block in `docs/assets/app.js` (alle Seiten mit app.js) und
`docs/assets/nav.js` für die Hörbuch-Seiten (Vorlage `tools/hoerbuch/spieler-vorlage.html` lädt es).
Breakpoint 760 px, Menü einspaltig, Hell/Dunkel mobil als ◐, Ausblenden nur mobil.
CSS greift nur mit Klasse `hat-menue` (setzt das Skript) — Hörbuch-Seiten ohne nav.js behalten
bis zum nächsten Bau die alte Leiste, verlieren aber keine Navigation.
Generator `tools/baue_html.py` synchron (CSS/JS-Konstanten), inkl. nachgetragenem
Hochformat-Fix `.drei-bilder img{aspect-ratio:3/4}` in der CSS-Konstante.
Anlass: Screenshot Handy, Roman-Seite. Kopfleiste ist sticky, 13 Nav-Punkte
(Start, 1/2/3 Roman, 1/2/3 Missionen, Charaktere, Zeitlinie,
1/2/3/Shas Hörbuch) + Hell/Dunkel brechen auf 4 Zeilen um und verdecken
dauerhaft ca. die Hälfte des Bildschirms. Ursache in
`docs/assets/style.css`: `header{position:sticky}`, `.kopf`/`nav`
`flex-wrap:wrap`, keine mobile Regel außer Schriftgröße.

Ziel: Beim Lesen gehört der Bildschirm dem Text. Navigation ist da,
wenn man sie sucht — nicht vorher.

## Empfehlung (Variante A + D kombiniert)

### A. Kompakte Kopfleiste mit Hamburger (mobil)
- Eine Zeile, ca. 48 px hoch: links Serientitel kurz („OPEN OR BURN“
  bzw. Seitentitel), rechts ☰ Menü und Hell/Dunkel als kleines Symbol (◐).
- ☰ klappt die 13 Punkte als Liste unter der Leiste auf (große
  Tippflächen, aktive Seite markiert wie bisher), erneutes Tippen oder
  Tippen auf einen Punkt klappt zu. Kein neues Design, gleiche Farben.
- Desktop unverändert: volle Nav-Zeile wie jetzt.

### D. Beim Scrollen ausblenden
- Runter scrollen (Lesen): Kopfleiste fährt weg, ganzer Bildschirm Text.
- Rauf scrollen oder oben angekommen: Leiste kommt zurück.
- Gilt mobil; Desktop optional gleiches Verhalten oder immer sichtbar
  (offene Frage MN-02).

Zusammen: Lesen = Vollbild Text. Menü = ein Tipp. Hell/Dunkel bleibt
erreichbar, ohne eigene Zeile.

## Alternativen

### B. Einklappbar ohne Hamburger-Symbol
Wie A, aber Knopf heißt „Menü ▾“ als Text. Klarer für Leser, die ☰
nicht kennen; braucht etwas mehr Breite. Sonst identisch.

### C. Nur Titel + Menü + Hell/Dunkel, nicht sticky
Kopfleiste wie A, scrollt aber einfach mit weg (nicht sticky).
Einfachste Umsetzung, kein Scroll-Verhalten zu programmieren.
Nachteil: Zum Wechseln der Seite erst ganz nach oben scrollen —
bei 280 Abschnitten mühsam. Daher nicht empfohlen, außer als
Fallback, falls D sich ruckelig anfühlt.

### E. Untere Leiste (App-Stil)
Feste Leiste unten mit 4–5 Punkten (Start, Roman, Missionen,
Charaktere, Mehr). Daumenfreundlich, aber verdeckt dauerhaft
Text unten und passt schlechter zu 13 Zielen (Rest in „Mehr“ =
wieder ein Menü). Nicht empfohlen.

## Umsetzung (nach Freigabe, Schätzung)
- Nur `assets/style.css` + kleines JS in `assets/app.js` + Kopfzeile
  in den Bau-Skripten (eine Vorlage, alle Seiten). Keine Text-,
  Bild- oder Audio-Änderung, kein Neuvertonen.
- Breakpoint wie vorhanden: max-width 640 px (evtl. 760 px prüfen,
  Tablet hochkant).
- Menü-Liste: einspaltig oder zweispaltig (offene Frage MN-03),
  Tippfläche mind. 44 px.
- Prüfen: alle 13 Seiten, Hell/Dunkel, Lightbox (z-index über Leiste),
  Gelesen-Marker, Anker-Sprünge (Abschnitt darf nicht unter Leiste
  verschwinden: scroll-margin-top), Hörbuch-Spieler.
- Danach HTML neu bauen und hochladen; PDFs unverändert.

## Offene Fragen
- MN-01: Hamburger ☰ (A, Empfehlung) oder Text „Menü ▾“ (B)?
- MN-02: Beim Scrollen ausblenden auch am Desktop, oder nur mobil
  (Empfehlung: nur mobil)?
- MN-03: Aufgeklapptes Menü einspaltig (Empfehlung, große Ziele)
  oder zweispaltig (kürzer)?
- MN-04: Hell/Dunkel als Symbol ◐ in der Leiste (Empfehlung)
  oder als Punkt im aufgeklappten Menü?

## Update 2026-12-30: Buch-Menü

Das aufklappbare Menü (bis 760 px) ist nach unclesrouges Freigabe ein Buch-Menü: Kacheln Start, Figuren, Galerie, Zeitlinie, Knopf Weiterlesen (letzter aufgeklappter Abschnitt, erst sichtbar, wenn einer gelesen wurde), je Band eine Karte mit Titelbild und Lesen, Hören, Spielen. Zweispurige Bände haben eine Zeile je Spur. Quelle: `tools/menue.js` (nur dort ändern); neue Bände in der Liste `B` ergänzen. Desktop unverändert.
