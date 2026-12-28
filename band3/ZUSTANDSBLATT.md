# Zustandsblatt — Band 3 Two Lieutenants

Eigene Werte: Datenkern (geschlossen/offen/gelöscht/verkauft), Liste (Original und Kopien), Zeit bis zum Tunguska-Audit.
Ruf-Seiten: PanOceania, Nomads/Corregidor, Bakunin, Tunguska, O-12, Besatzung.
Figuren-Karten: Mara Voss, Lucia Ferrer, Tobias Rehn, Miriam Kade, Rafael „Nulo“ Ibáñez, Elena Quintana, Mario Quintana, Noa Solano, Yara Solano, Tomas Voss.
Ausgangsstufen: Vorschrift / Preis / Befehl / Namen.

## Ein Blatt, ein Stand (ZB-01 bis ZB-10, 2026-12-28)

Das Zustandsblatt wird in der HTML-Fassung aus den angetippten
Entscheidungen aufgebaut (`docs/assets/app.js`, Quelle
`tools/baue_html.py`). Alte händische Felder und die Druck-Tabelle
entfallen; Drucken geht per Knopf „Blatt drucken / als PDF" mit dem
aktuellen Stand. Oben steht die Lage auf einen Blick, darunter die
Gruppen Menschen / Lage / Wissen / Preis, aufklappbar. Leere Werte
werden nicht gezeigt. Jedes Feld ist händisch überschreibbar.

## Maßstäbe und Folgen (ZB-03/ZB-04, ZB-F02/F04: ja)

- Alarmstufe 0–3, Start 0. Ab 2 Warnung im Blatt, Zielzahl-Vorschlag
  der nächsten Mission +1 je Stufe über 1.
- Zeit: Start 3 je Akt statt Summe. Bei 0 entscheidet die Geschichte
  ohne dich.
- Beziehungen und Ruf: −3…+3 mit Wort (fremd/vertraut/Familie bzw.
  Feind/misstrauisch/fremd/geachtet/vertraut).
- Informationen: Zielzahl-Vorschlag −2 je Information, höchstens
  drei, Zielzahl mindestens 6 — im Blatt und auf der Missionsseite,
  Vorschlag statt Zwang.
- Ausgangsstufe wird am Ende aus den Werten vorgeschlagen, nicht
  erzwungen. Übertrag in den nächsten Band (Ruf, Schulden,
  Beziehungen, Gedenkliste, Ausgangsstufe) wird dort automatisch
  vorgeschlagen und erst nach Bestätigung übernommen (ZB-F03: ja).
- Export/Import als JSON-Datei, „Stand kopieren", Hinweis „Nur in
  diesem Browser gespeichert", vor Zurücksetzen Export anbieten.
- Entscheidungsliste je Akt mit Link zurück zum Abschnitt und
  Wirkung daneben; „Weiter" ohne Wirkung zählt nur als Weg.
  „Letzte Entscheidung rückgängig" vorhanden.
- Figuren als Karten (Name mit Profil-Link, Beziehungswort,
  Verletzung/Belastung, Andenken), nur schon vorgekommene Figuren
  (Spoiler-Schutz über Gelesen-Marker/Entscheidungen).

## Regel Ruf je Seite (ZB-05, gilt für Folgebände)

Jede Wirkung in eckigen Klammern nennt Kategorie und Seite, z. B.
`[Ruf JSA: +1]`, `[Ruf Tunguska: −1]`. Zahlen als +1/−1. Ruf ohne
Seite landet unter „Ruf allgemein" und ist zu vermeiden.
