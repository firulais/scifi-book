# Konzept — Lesbare HTML-Seite aus denselben .md Dateien

Stand: 2026-12-28. Beispiel unclesrouge: OUTBREAK Scenario, experience.corvusbelli.com, Screenshots 1000130636–1000130640.

## Beispiel-Befund

- Dunkle Seite, großer Titel, Scenario, Infinity/Official Marken, English, Updated Mar 10, 2026.
- Suitable for Reinforcements, Tactical Support Options: 0.
- Aufklappbare Abschnitte: Mission Objectives, Forces and Deployment, Scenario Special Rules, End of the Mission.
- Main Objectives als Liste mit Objective Points, Forces Tabelle Side/Army Points/SWC 150/3, Infected fünf Zivilisten Alpha in Mitte, Ende nach dritter Game Round.
- Autor About Corbin U4609.
Nur Form übernehmen, keine Texte/Logos kopieren.

## Ziel

Alle drei Bücher als lesbare HTML-Seite aus denselben .md Dateien wie PDF: Roman, Missionsbuch, Charakterbuch. Eine Quelle, zwei Ausgaben PDF und HTML, keine doppelte Pflege.

## Aufbau

- Startseite Band 1 Der warme Container, Autor unclesrouge, Fan-Hinweis, drei Bücher als Karten.
- Roman: Akt-Übersicht, Abschnitte 1–280, Entscheidungen als Links, Stimmungsbild mit Bildunterschrift, Zustandsblatt, Erstvorkommen markiert, Lesezeichen/Zustand lokal im Browser.
- Missionsbuch: je Mission aufklappbare Abschnitte wie Beispiel: Mission Objectives, Forces and Deployment, Scenario Special Rules, Auto-Player, End of the Mission. SVG-Karte, Tabelle Punkte/SWC als freie Zusatzangabe, Classified, Ausgangsstufen.
- Charakterbuch: Filter Fraktion/Rolle, je Figur drei Bilder über Breite, Werdegang, Hierarchie, Der warme Container, Freizeit, Bildunterschriften.
- Suche, Inhaltsverzeichnis, dunkel/hell, Handy lesbar, Schrift 11 pt entsprechend 16–18 px, zweispaltig nur auf breitem Bildschirm für Dossier/Mission, Roman eine Lesespalte.
- Fraktionsfarben nur Schrift/Linien, keine bunten Blöcke.
- Bilder verkleinert, Lazy Loading, Alt-Texte aus Bildunterschriften.
- Bau-Programm aus .md/JSON/Bildern, statische HTML-Dateien, lokal und später GitHub Pages möglich, keine Veröffentlichung ohne Freigabe.

## Offene Fragen

- Eine Seite mit Tabs oder drei Unterseiten?
- Dunkel wie Beispiel oder hell wie PDF, oder Umschalter?
- Roman-Zustand im Browser speichern ja/nein?
- Nur lokal oder später GitHub Pages?

Entscheidung unclesrouge 2026-12-28: Auch Roman und Charakterbuch aufklappbar. Roman Akte/Abschnitte/Zustandsblatt/Erstvorkommen aufklappbar, Charakterbuch je Figur Abschnitte Beschreibung/Werdegang/Hierarchie/Container/Freizeit aufklappbar, Missionsbuch wie Beispiel.

Umgesetzt 2026-12-28: statische HTML-Seite unter `html/` (index, roman, missionen, charaktere), Bau-Programm `tools/baue_html.py`, alles aufklappbar, dunkel/hell, Zustand lokal, keine Veröffentlichung.

Auslieferung Android: HTML-Ordner als ZIP packen, herunterladen, auf Handy entpacken, index.html im Browser öffnen. Gilt für jeden Band.
