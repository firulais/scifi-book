# Konzept: Missionsziele abhaken und Punkte zählen

Stand: 2026-12-29, umgesetzt (MZ-01 Abschluss-Knopf ja, MZ-02 Solo leer ja, MZ-03 Classified verdeckt ja). Alle Bände HTML+PDF, Regel im Folgebände-Konzept.

## Ziel

Bei jeder Mission kann der Spieler jedes Ziel abhaken wie „Gelesen“. Der Browser merkt es, zählt Punkte je Seite, Mission, Band und Kampagne und trägt das Ergebnis ins Zustandsblatt ein. Kein Konto, kein Server, alles lokal im Browser wie Gelesen-Marker und Auswahl.

## So sieht es für den Leser aus

Unter „Ziele und Zielpunkte“ steht jedes Ziel einzeln als Zeile mit Kästchen, Text und Punkten:

- ☐ Primärziel: Container öffnen und Konsole sichern — 3 Punkte
- ☐ Primärziel: Silk-Behälter sichern — 3 Punkte
- ☐ Sekundärziel: Yara und Noa in Sicherheit bringen — 2 Punkte
- ☐ Sekundärziel: Zollplombe oder Kameraaufzeichnung besorgen — 2 Punkte

Antippen hakt ab und zählt sofort. Darunter steht laufend:

**PanOceania: 5 von 11 Punkten · Shasvastii: 3 von 11 Punkten**

Und am Missionsende: „Mission abgeschlossen“ als Knopf, erst dann gilt das Ergebnis für Kampagne und Zustandsblatt. Abhaken allein ist Zwischenstand, Abschluss ist Entscheidung. Korrigieren geht immer: Haken wieder weg, Punkte rechnen neu.

## Je Seite getrennt

Jede Mission hat zwei Seiten (Band 1 PanOceania/Shasvastii, Band 2 PanOceania-Kestrel/Shindenbutai, Band 3 Mara und die Gäste/Nomads). Ziele werden je Seite abgehakt und gezählt, weil beide Seiten dieselben Primär-/Sekundärziele anders erreichen können. Wer solo spielt, hakt nur seine Seite ab; die andere bleibt leer und zählt nicht als 0-Niederlage, sondern „nicht gespielt“.

## Classified geheim

Classified bleibt geheim: Vor der Mission wählt jede Seite ihr Classified aus einer verdeckten Auswahl (nur „Classified gewählt ✓“ sichtbar, Text erst nach Antippen von „Aufdecken“ am Ende). Erst nach Aufdecken kann es abgehakt werden, 1 Punkt. Alternativ-Classified ist eigene Wahl, nicht zusätzlich. So verrät der Bildschirm dem Mitspieler nichts, wenn das Handy auf dem Tisch liegt.

## Punkte und Kampagne

- Je Mission höchstens 11 Punkte je Seite: Primär 3+3, Sekundär 2+2, Classified 1.
- Je Band höchstens 55 Punkte je Seite (5 Missionen).
- Kampagnenwertung wie bisher: 44–55 / 28–43 / unter 28, automatisch aus den abgeschlossenen Missionen.
- Oben auf der Missionsseite: „Band 1 · PanOceania 23 von 55 · 3 von 5 Missionen abgeschlossen“.
- Ausgangsstufe wird aus Punkten vorgeschlagen, nicht erzwungen; Spieler kann sie im Zustandsblatt überschreiben.

## Zustandsblatt

Abgeschlossene Mission trägt automatisch ein: Mission, Punkte je Seite, Classified erfüllt ja/nein, Ausgangsvorschlag. Händisch änderbar wie bisher; händische Änderung bleibt stehen und wird gekennzeichnet. Erneutes Abschließen derselben Mission ersetzt den alten Eintrag, zählt nicht doppelt.

## Browser-Speicher

Wie Gelesen: localStorage, getrennt je Band und Seite, Schlüssel z. B. `ziele-band1-pano-mission1`. Gespeichert werden Haken, Classified-Wahl (verdeckt), Abschluss und Zeit. Knöpfe: „Mission zurücksetzen“ und „Alle Ziele Band zurücksetzen“, jeweils mit Rückfrage. Export/Import zusammen mit Zustandsblatt-Export, damit ein Wechsel des Handys nichts löscht.

## Umsetzung (nach Freigabe)

1. Ziele in den drei Missionsbüchern als strukturierte Liste auszeichnen (Seite, Art, Punkte, Text), damit HTML sie als Kästchen bauen kann; PDF zeigt weiter Text mit leeren Kästchen zum Ankreuzen auf Papier.
2. Logik in `docs/assets/app.js` wie Gelesen/Auswahl, keine neue Seite, kein neues Design.
3. Zähler Mission/Band/Kampagne und Zustandsblatt-Eintrag automatisch.
4. Regel ins Folgebände-Konzept: Jedes Missionsziel einzeln abhakbar, Punkte maschinell zählbar, Classified verdeckt wählbar.

## Offene Fragen

- MZ-01: Abschluss-Knopf nötig oder zählt jeder Haken sofort für die Kampagne? Empfehlung: Abschluss-Knopf, sonst zählt Probieren mit.
- MZ-02: Solo-Spiel: Gegenseite leer lassen oder Auto-Ergebnis eintragen? Empfehlung: leer = nicht gespielt.
- MZ-03: Classified-Auswahl verdeckt wie oben? Empfehlung: Ja.
