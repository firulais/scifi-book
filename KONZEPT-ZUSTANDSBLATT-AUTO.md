# Konzept: Auswahl automatisch ins Zustandsblatt (unclesrouge 2026-12-28)

## Wunsch (wörtlich sinngemäß)
„Kannst du das [die Wirkungen in eckigen Klammern] ins Zustandsblatt
bei der Auswahl eintragen. Händisch kann es immer überschrieben werden.
Merk dir die Auswahl im Browser, so wie du dir das Gelesen merkst.
Nimm das ins Konzept auf und umsetzen."

## Umsetzung (alle Roman-HTML: Band 1 PanO, Band 1 Shasvastii, Band 2, Band 3)
- Auswahl antippen speichert die Entscheidung im Browser
  (localStorage, je Band/Track getrennt, wie Gelesen-Marker):
  Abschnitt, Zielabschnitt, Text, Wirkungen aus den eckigen Klammern.
- Die gewählte Entscheidung wird markiert (✓, Akzentrahmen).
  Andere Auswahl im selben Abschnitt antippen ersetzt die alte,
  die Summen werden neu berechnet.
- Im Zustandsblatt (oben, vor den bisherigen Feldern) erscheinen die
  Wirkungen automatisch eingetragen, gruppiert: Informationen,
  Beziehungen, Schulden, Ruf, Zeit, Alarmstufe, Tarnung/EI-Druck/
  Samen (Shasvastii), Risiko, Verletzungen, Belastung, Erinnerungen,
  Zustand, Sonstiges, plus Liste der getroffenen Entscheidungen.
  Zahlen wie „Beziehung: Tomas +1" oder „Zeit −1" werden summiert,
  Texte wie „Information: Einsatzbefehl" werden gesammelt.
- Jedes Feld ist händisch überschreibbar. Eine händische Änderung
  wird gespeichert und von der Automatik nicht mehr angefasst
  (Kennzeichnung „händisch geändert").
- Knöpfe im Zustandsblatt: „Automatisch neu berechnen"
  (händische Änderungen verwerfen, Werte aus Auswahl neu) und
  „Auswahl zurücksetzen" (mit Rückfrage, löscht Auswahl + Einträge
  dieses Bands/Tracks).
- Bisherige Zustandsblatt-Felder (Band 1/Shasvastii) bleiben darunter
  unverändert; Band 2/3 hatten keine Eingabefelder, die automatischen
  Felder schließen die Lücke.
- Kein Server, keine Übertragung: alles nur im Browser des Lesers,
  wie Gelesen-Marker. Anderes Gerät/Browser = eigener Stand.
- Hörbuch-Spieler: nicht angefasst (build_all läuft); Auswahl dort
  später auf denselben Speicher legen, eigenes Wort abwarten.

## Technik
- Nur `docs/assets/app.js` + `docs/assets/style.css`, synchron in
  `tools/baue_html.py` (JS/CSS-Konstanten), damit ein HTML-Neubau die
  Funktion nicht zurücknimmt. Keine Text-/Audio-Änderung.
- Speicher-Schlüssel: `open-or-burn-auswahl-band<band>` und
  `open-or-burn-zustand-manuell-band<band>`
  (band = 1, 1-shasvastii, 2, 3).

## Regel für Folgebände
Jede Entscheidung mit Wirkung in eckigen Klammern muss so formuliert
sein, dass sie automatisch ins Zustandsblatt übernommen werden kann:
Kategorie vor dem Doppelpunkt (Information/Beziehung/Schuld/Ruf/Zeit/
Alarmstufe/…), Zahlen als +1/−1. Gilt ab sofort für alle Bände.

## Erklärung je Wert zum Aufklappen (unclesrouge 2026-12-28)
Jeder Wert im Zustandsblatt (alle Bände/Tracks) hat eine aufklappbare
Erklärung „Was bedeutet das?" direkt am Feld, mit mehr Text: was der
Wert ist, wodurch er sich ändert und was er bewirkt. Dazu Übersicht
„Was bedeuten die Werte?" oben im Zustandsblatt, jeder Wert einzeln
aufklappbar. Lesertext, keine Regelsprache. Umgesetzt in
`docs/assets/app.js`/`style.css`, synchron in `tools/baue_html.py`,
gilt für Automatik-Felder und händische Felder.
