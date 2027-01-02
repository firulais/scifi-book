# Konzept Revision Band 1 — Missionen und Texte

Stand: 2026-12-28. Nur Konzept, nichts geändert. Auftrag unclesrouge: Missionen und Texte Buch 1
durchsehen, verbessern, mit aktuellem Stand konsistent halten.

## Umfang (geprüft, Zahlen)

- PanO-Roman „Open or Burn“: 280 Abschnitte, 5 Akte à 56, ca. 73.300 Worte.
- Shasvastii-Roman: 280 Abschnitte, 5 Akte à 56, ca. 73.400 Worte.
- Missionsbuch Band 1: 5 Missionen, ca. 4.800 Worte, plus Charakter-Sheet-Anhang im PDF (181 S.).
- Listen: 20 Listen Band 1 (5 Missionen × 2 Teams × 150/300), exakt am Limit, 1 Lieutenant.
- Charakterbuch/Sheets: 170 Figuren, alle mit Zeitlinie-Abschnitt; Band-1-Sheets 68 im Missionsbuch.
- Kein [?], kein TODO, kein Platzhalter in beiden Manuskripten (geprüft).

## Befunde / Fehlerliste (konkret, vor Umsetzung zu bestätigen)

1. **Titel-Altstand Missionsbuch:** `missionsbuch/MISSIONSBUCH.md` heißt noch
   „Der warme Container — Missionsbuch“, „Band 1 der Infinity-Fan-Reihe“,
   „gehört zum Roman Der warme Container“. Aktuell: Serie „Playable Books Human Sphere“,
   Band 1 „Open or Burn“, Akt 1/Mission 1 „Der warme Container“. Gleiches in
   `band1/REVIEW-100.md` und `missionsbuch/REVIEW.md` (dort auch alte PDF-Angaben A4/22 S.).
2. **Spoiler-Regel Shasvastii-Track prüfen:** „Mara“ kommt im Shasvastii-Manuskript 52-mal vor.
   Konzept war: PanO-Figuren dort nicht namentlich verraten. Jede Stelle prüfen:
   erlaubt erst ab Kreuzung/Akt 5 oder als unbekannte „Frau mit Zopf“ davor.
   Umgekehrt PanO-Track: „Shasvastii“ 49-mal — prüfen, ob Akt 1 den Namen zu früh nennt
   (Auslöser der Zwei-Track-Form war: Mission fühlte sich fremd an).
3. **Erstvorkommen-Register Shasvastii lückenhaft:** nur 2 Zeilen, keine Abschnittsnummern
   für die Hälfte der Begriffe, kein Abgleich, ob Absatz wirklich beim ersten Vorkommen steht.
   PanO-Register hat 27 Einträge mit Nummern. Shas-Register auf gleiches Format bringen
   und beide gegen Text prüfen (Begriff darf nicht vor seinem Absatz fallen).
4. **Zeitlinie-Erinnerungen:** 5 Sätze je Track eingefügt (Abschnitte 3/59/115/171/227).
   Prüfen: Generation der Figur passt (Uprising erlebt vs. nur Akte), kein Weltjahr,
   keine Kanon-Figur, Erinnerung verändert keine Entscheidung/Wirkung.
5. **Statisten:** je Akt ein Satz je Team. Prüfen: spätere Sheet-Figuren (Nr. 73 ff.)
   sind an ihrer Listen-Mission schon als Gruppe anwesend, ohne Namen/Einheit festzulegen;
   Othae (Name nie im PanO-Text) und Noah-Fall als Muster.
6. **Ausgangsstufen:** Vorschrift/Preis/Samen/Asche in beiden Tracks Abschnitt 279/280
   und allen 5 Missionen — gleiche Bedingungen, gleiche Namen, Default-Haupttrack-Ende
   ist der Kanon für Band 2. Widersprüche zwischen Roman-Ende und Missionsbuch-Tabelle suchen.
7. **Classified/Wertung:** Maximum 55, Stufen 44–55/28–43/unter 28 — in Missionsbuch,
   HTML und PDF gleich; Zielpunkte je Mission summieren sich auf den Kampagnenwert.
8. **Figuren-Konsistenz:** Namen, Rollen, Hierarchie (3 über/3 unter), Werdegang,
   Freizeit, Zeitlinie in Charakterbuch = Sheets = Roman. Stichprobe Hauptfiguren
   Mara/Denis/Lina/Ibarra, Sshae/Vorn/Ithil/Othae, Yara/Noa, Rui, Claire, A-12 vollständig,
   Rest maschinell (Name/Rolle/Fraktion).
9. **Listen-Konsistenz:** benannte Figuren je Liste = Sheet vorhanden, keine Figur doppelt
   in einer Liste, 150er-Kern = Figuren aus dem Akt, Leser-Erklärung stimmt noch.
   Army-Version in LISTEN.json gegen aktuelle Army prüfen, Codes ggf. neu rechnen.
10. **Sprache/Erwachsene:** keine Plastik-Menschen, echte Dialoge, Sarkasmus/Nettigkeit,
    Streit und Versöhnung mit Folgen, Liebe/Tod/Krankheit/Familie/Glaube/Zorn.
    Motiv-Wiederholungen (Regen, Namen, Rechnung) aus Review 86/100 abbauen, ohne Ton zu verlieren.
    Keine internen Konzept-Worte im Lesertext (Haupttrack nur als Markierung, nicht im Fließtext).
11. **Mechanik im Text:** Würfel nur Missionslage, Zielzahlen sinken durch Gespräch/Info/Figur,
    Entscheidungen mit Wirkung und Zielnummer, Graph 280/280 erreichbar, 0 Sprünge ins Leere,
    Default 100 bis 280 — nach jeder Textänderung neu prüfen.
12. **Bilder/Unterschriften:** Bild je Abschnitt passt zur geänderten Szene, Unterschrift
    kein Spoiler für den anderen Track, Hochformat, keine Pseudo-Schrift-Stellen neu einführen.

## Verbesserungen (Vorschlag, Reihenfolge)

- R1 Titel/Serie/Autor in Missionsbuch und Reviews auf aktuellen Stand, Lesertexte statt Konzept.
- R2 Spoiler-Durchlauf beide Tracks (Befund 2), Kreuzungs-Abschnitte je Akt markieren und abgleichen:
  gleiche Nacht, gleiche Fakten, andere Wahrheit.
- R3 Erstvorkommen-Register Shasvastii vollständig, beide Register gegen Text verifiziert.
- R4 Missionsbuch je Mission gegen Roman-Akt: Briefing, zweite Sicht, Auto-Player-Verrat,
  Ziele, Karte/Kartenbeschreibung, Ausgangsstufen, Wirkung auf nächsten Akt/Band 2.
- R5 Sprach-Durchlauf Haupttrack zuerst (100+100 Abschnitte), dann Alternativen:
  Dialoge, Wiederholungen, Erwachsenen-Tiefe, Aliens mit Gefühlen.
- R6 Konsistenz-Lauf Sheets/Listen/Zeitlinie/Statisten maschinell plus Stichprobe von Hand.
- R7 Neubau HTML/PDFs, Graphprüfung, Lesezeit neu, Produktionsreste 0, Live-Prüfung.

## Hörbuch-Folge (wichtig)

`build_all.bat` läuft über Nacht (Band 1 Rest 180, Band 2/3/Shasvastii je 100).
Jede Textänderung an vertonten Abschnitten macht Audio veraltet.
Darum: Revision erst als Liste sammeln, Umsetzung nach build_all, danach nur geänderte
Haupttrack-/Alternativ-Abschnitte neu vertonen (Cache erkennt Textänderung, Cache wird
nach Assemble gelöscht — geänderte Abschnitte einzeln neu erzeugen und pushen).
Keine Textänderung, solange build_all läuft.

## Umfang-Schätzung

- Prüfung/Konsistenz (R1–R4, R6): ein Durchlauf, keine neuen Abschnitte.
- Sprache (R5): Haupttrack 200 Abschnitte voll, Alternativen Stichprobe plus Funde.
- Neubau/Upload (R7): HTML, 4 PDFs Band 1 (PanO, Shasvastii, Missionen, Charakterbuch).
- Nicht enthalten: neue Missionen, neue Figuren, Playtest am Tisch (weiter offen, ehrlich benennen),
  Zielpunkte bleiben gesetzt, nicht balanciert.

## Offene Fragen an unclesrouge

- RV-01: Nur Konsistenz/Fehler (R1–R4, R6–R7) oder auch Sprach-Durchlauf R5?
- RV-02: Spoiler-Regel streng (Mara im Shas-Track erst Akt 5 namentlich) oder wie jetzt?
- RV-03: Umsetzung erst nach build_all und Hörbuch-Push — Empfehlung Ja.
