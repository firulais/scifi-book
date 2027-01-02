# Konzept: Zustandsblatt verbessern (Analyse Screenshot/Code, 2026-12-28)

Umgesetzt 2026-12-28 (ZB-01 bis ZB-10, alle Bände/Tracks). Grundlage: Screenshot Band 1 (Handy,
lange Seite), `docs/assets/app.js` (Automatik + Erklärungen),
Roman-HTML Band 1 PanO/Shasvastii, Band 2, Band 3.

## Befund

1. **Alles dreimal.** Band 1 zeigt dieselben Werte dreimal untereinander:
   Automatik-Felder (gefüllt), darunter die alten händischen Felder
   (leer), darunter das ausdruckbare Blatt als Tabelle (leer).
   Leser weiß nicht, welcher Stand gilt. Screenshot: oben
   „Informationen / Beziehungen / Zeit", darunter leere Felder
   Alarmstufe, Zeit/Frist, Zielpunkte, Ruf …, darunter noch einmal
   „Zustandsblatt — Der warme Container" mit Wert/Stand-Tabelle.
2. **Spoiler im Blatt.** Die Figuren-Tabelle Band 1 nennt Sshae, Vorn,
   Ithil, Samenwächter — vor Akt 3 (§113) verrät das Blatt die
   Shasvastii, gegen die Spoiler-Regel der Revision.
3. **Zahlen ohne Maßstab.** „Zeit Summe −2", „Tomas +1": kein Startwert,
   kein Ziel, keine Schwelle. Leser sieht eine Zahl, aber nicht, ob
   das gut, schlecht oder gefährlich ist. Alarmstufe 0–3 hat Skala,
   Zeit/Beziehung/Ruf nicht.
4. **Werte wirken nirgends sichtbar.** Kein Wert löst etwas aus:
   keine Warnung bei Alarmstufe 3, keine Missions-Zielzahl aus
   Informationen, keine Ausgangsstufe aus den Werten, kein Übertrag
   in den nächsten Band. Das Blatt sammelt, aber es „tut" nichts —
   genau unclesrouges Frage „Und was passiert damit?".
5. **Uneinheitlich je Band.** Band 1: 10 händische Felder + Druckblatt.
   Shasvastii: 9 Felder, kein Druckblatt. Band 2: nur ein Satz mit
   Werteliste, keine Felder. Band 3: ausdruckbarer Text mit
   Unterstrichen, keine Felder. Automatik ist überall gleich,
   der Rest nicht.
6. **Ruf wird vermischt.** Automatik kennt nur „Ruf", händisch gibt es
   Ruf PanOceania / Shasvastii (Band 2: Kestrel/JSA/Yu Jing/O-12,
   Band 3: Nomads/Bakunin/Tunguska/O-12). Wirkung „Ruf: …" landet
   ohne Seite in einem Topf.
7. **Entscheidungsliste kryptisch.** „§1 → §3: Anruf wegdrücken …",
   „§8 → §? Weiter" — kein Sprunglink zurück zum Abschnitt, kein
   Akt, keine Wirkung daneben. Nach 50 Entscheidungen unlesbar lang.
8. **Kein Weg heraus.** Kein Export/Drucken des eigenen Stands,
   kein Übertrag aufs andere Gerät, kein „Stand für Band 2 übernehmen".
   Browser gelöscht = alles weg, ohne Warnung.
9. **Erklärungen doppelt versteckt.** „Was bedeuten die Werte?" oben
   plus „Was bedeutet das?" an jedem Feld — gut gemeint, aber im
   Screenshot kaum sichtbar; die Übersicht listet auch Werte, die
   dieser Band gar nicht hat (Tarnung/EI-Druck/Samen in PanO).
10. **Länge.** Zustandsblatt ist auf dem Handy mehrere Bildschirme
    lang, ohne Gliederung, ohne „das Wichtigste zuerst".

## Vorschläge (Reihenfolge = Nutzen)

### ZB-01 Ein Blatt, ein Stand (wichtigster Punkt)
Automatik-Felder sind das Blatt. Alte händische Felder und
Druck-Tabelle entfallen als eigene Blöcke; ihre Werte (Ausrüstung,
Gedenkliste, Figuren) werden Automatik-Kategorien bzw. händisch
editierbare Felder im selben Blatt. Drucken = Knopf „Blatt drucken/
als PDF", der den aktuellen Stand sauber setzt (eine Seite).
Band 2/3 bekommen dieselbe Struktur wie Band 1.

### ZB-02 Oben: Lage auf einen Blick
Erste Zeile im Blatt: 4–5 Kernwerte als große Zahlen mit Farbe/Wort,
z. B. „Alarmstufe 1 — sie ahnen etwas", „Zeit −2 — es wird eng",
„Beziehungen: Tomas vertraut dir". Darunter erst die Details,
aufklappbar je Gruppe (Menschen / Lage / Wissen / Preis).
Leere Werte werden nicht gezeigt („noch nichts" nur als ein Satz).

### ZB-03 Jeder Wert mit Maßstab und Folge
Startwert, Skala und Schwelle je Wert, im Blatt sichtbar:
Zeit startet bei X, bei 0 entscheidet die Geschichte ohne dich;
Beziehung −3…+3 mit Wort (fremd/vertraut/Familie); Alarmstufe 0–3
mit Folge für nächste Mission. Erreicht ein Wert eine Schwelle,
zeigt das Blatt eine Warnung („Alarmstufe 3: Sie jagen dich offen —
Mission 2 wird schwerer") und verlinkt zur Mission.

### ZB-04 Werte wirken sichtbar
- Informationen senken konkrete Missions-Zielzahlen: im Blatt und
  auf der Missionsseite steht „Wegen Kameradaten (§7): Zielzahl −1".
- Ausgangsstufe wird am Ende aus Werten vorgeschlagen (nicht
  erzwungen), mit Begründung in einem Satz.
- Übertrag: Knopf „Stand in Band 2 übernehmen" (Ruf, Schulden,
  Beziehungen, Gedenkliste, Ausgangsstufe) — entspricht der
  Kampagnen-Kernregel „Ausgang verändert Welt".

### ZB-05 Ruf je Seite getrennt
Kategorien Ruf PanOceania, Ruf JSA usw. je Band definiert;
Wirkungen in eckigen Klammern nennen die Seite
(„Ruf JSA: +1"). Regel für Folgebände ins Konzept.

### ZB-06 Entscheidungsliste lesbar
Je Akt gruppiert, aufklappbar, jede Zeile Link zurück zum Abschnitt,
Wirkung in Klammern daneben. „Weiter"-Entscheidungen ohne Wirkung
werden nicht gelistet (oder als „Weg" zusammengefasst).
Knopf „Letzte Entscheidung rückgängig".

### ZB-07 Spoiler-Schutz
Figuren/Werte erscheinen erst, wenn der Leser sie im Text erreicht
hat (Gelesen-Marker) oder sie durch eine Entscheidung eingetragen
wurden. Band-1-Blatt nennt vor §113 keine Shasvastii-Namen.

### ZB-08 Stand sichern
Export/Import als Datei (JSON/Text) und „Stand kopieren" für
anderes Gerät; Hinweis im Blatt: „Nur in diesem Browser gespeichert".
Beim Zurücksetzen vorher Export anbieten.

### ZB-09 Erklärungen straffen
Übersicht „Was bedeuten die Werte?" nur mit Werten dieses Bands;
Erklärung am Feld bleibt, aber als kleines „?" neben dem Titel
statt eigener Zeile. Ein Satz Folge („bewirkt: …") fett am Anfang.

### ZB-10 Figuren als Karten statt Tabelle
Je Hauptfigur eine Zeile: Name (Link zum Profil), Beziehungswort,
Verletzung/Belastung, Andenken. Nur Figuren, die schon vorkamen.

## Offene Fragen
- ZB-F01: Druckblatt ganz ersetzen durch Druck-Knopf (Empfehlung ja)?
- ZB-F02: Schwellen/Warnungen nur anzeigen oder auch Zielzahlen
  automatisch ändern (Empfehlung: anzeigen + Zielzahl-Vorschlag)?
- ZB-F03: Übertrag Band→Band automatisch vorschlagen (Empfehlung ja,
  mit Bestätigung)?
- ZB-F04: Zeit mit Startwert je Akt statt Summe (Empfehlung ja)?

## Aufwand (Schätzung)
ZB-01/02/06/07/09: nur app.js/style.css + Generator, ein Durchlauf.
ZB-03/04/05: zusätzlich Wirkungs-Formulierungen in Manuskripten
prüfen (Kategorie + Seite + Schwelle), Missionsseiten verlinken.
ZB-08/10: kleiner Zusatz in app.js.
Kein Audio, keine Textänderung außer Wirkungs-Klammern bei ZB-05.

## Umsetzung (2026-12-28, Empfehlungen ZB-F01 bis ZB-F04: ja)

- ZB-01: Ein Blatt, ein Stand. Automatik ist das Blatt; alte händische
  Felder (Werte werden übernommen) und Druck-Tabelle entfallen in
  Band 1 PanO, Band 1 Shasvastii, Band 2, Band 3. Drucken per Knopf
  „Blatt drucken / als PDF" (ZB-F01: ja). Gleiche Struktur überall.
- ZB-02: Lage auf einen Blick oben (5 Kernwerte mit Wort/Farbe),
  darunter Gruppen Menschen / Lage / Wissen / Preis, aufklappbar.
  Leere Werte nicht gezeigt („Noch nichts." je leerer Gruppe),
  leere händische Felder nur unter „Händisch ergänzen".
- ZB-03: Maßstäbe sichtbar (Alarmstufe 0–3 Start 0, Zeit Start 3 je
  Akt statt Summe, ZB-F04: ja; Beziehung/Ruf −3…+3 mit Wort;
  Tarnung Start 2, EI-Druck Start 0). Schwellen-Warnungen mit Folge
  und Missions-Link.
- ZB-04: Informationen als Zielzahl-Vorschlag −2 je Information
  (höchstens drei, Zielzahl mindestens 6) im Blatt und auf den
  Missionsseiten Band 1–3, Alarmstufe +1 je Stufe über 1
  (ZB-F02: anzeigen + Vorschlag). Ausgangsstufe am Ende aus Werten
  vorgeschlagen mit Begründung, nicht erzwungen. Übertrag
  Band 1/Shasvastii → Band 2 → Band 3 per Knopf, im nächsten Band
  automatisch vorgeschlagen, Übernahme nur mit Bestätigung
  (ZB-F03: ja).
- ZB-05: Ruf je Seite getrennt (Band 1: PanOceania/Shasvastii/O-12/
  Nomads/Haqqislam/Yu Jing; Shasvastii: Shasvastii/EI/PanOceania/O-12;
  Band 2: PanOceania/Kestrel, JSA/Shindenbutai, Yu Jing, O-12, Siedler,
  Kempeitai; Band 3: PanOceania, Nomads/Corregidor, Bakunin,
  Tunguska, O-12, Besatzung). Wirkungen ohne Seite landen unter
  „Ruf allgemein". Regel für Folgebände in den ZUSTANDSBLATT.md.
  Manuskript-Klammern unverändert; Zuordnung zur Seite macht app.js.
- ZB-06: Entscheidungsliste je Akt, aufklappbar, Link zurück zum
  Abschnitt, Wirkung daneben, „Weiter" ohne Wirkung nur als Weg
  gezählt, „Letzte Entscheidung rückgängig".
- ZB-07: Spoiler-Schutz über Gelesen-Marker/Entscheidungen; Band 1
  PanO nennt vor Abschnitt 113 keine Shasvastii-Figuren und keinen
  Ruf Shasvastii. Alte Figuren-Tabelle aus dem HTML entfernt.
- ZB-08: Export/Import als JSON-Datei, „Stand kopieren", Hinweis
  „Nur in diesem Browser gespeichert", vor Zurücksetzen Export
  anbieten.
- ZB-09: Übersicht nur mit Werten dieses Bands; Erklärung als „?"
  neben dem Feldtitel, „bewirkt: …" fett am Anfang.
- ZB-10: Figuren als Karten (Profil-Link, Beziehungswort,
  Verletzung/Belastung, Andenken), nur schon vorgekommene Figuren
  (Band 1: 9, Shasvastii: 8, Band 2: 9, Band 3: 10 Karten).
- Technik: nur `docs/assets/app.js` + additive Regeln in
  `docs/assets/style.css`, synchron in `tools/baue_html.py`
  (CSS/JS-Konstanten, ZUSTAND_PLATZHALTER); Generatoren Band 2/3/
  Shasvastii nutzen denselben Platzhalter. Roman-HTML Band 1,
  Shasvastii, 2, 3: alter Zustandsblatt-Block durch Platzhalter
  ersetzt, Cache-Version v20261228c (auch missionen.html).
  missionen2/3.html nicht angefasst (Remote-Stand wich lokal ab;
  Banner kommt per app.js, Cache läuft ab). Hörbuch-Seiten und
  Audio unangetastet (build_all-Konflikt vermieden; app.js wird dort
  nicht geladen, style.css nur additiv).
