# Konzept: Spielkarten direkt auf der Missionsseite (Stand 02.01.2027)

Status: im Code umgesetzt (02.01.2027). Bauen und Veröffentlichen macht unclesrouge lokal.
Entwurf zum Antippen: https://claude.ai/artifact/2Cxj18sL69RPUa8bdTKLHm

## Ziel
Der Spieler kommt mit einem Tipp von der Mission zur Karte.

## Aufbau je Figur (eine Zeile, kein Aufklappen)
- rundes Ausweisbild, Name, Rolle
- großer Knopf "Karte" (Antippen des Bildes tut dasselbe)
- kleiner Link "Zur Figur" (charaktere.html#figur-NR)
- zwei Gruppen: "Aus dem Roman", "Verstärkung für den Tisch"
- oben Umschalter 150 / 300 Punkte

## Kartenansicht
- öffnet über der Seite, ohne Seitenwechsel
- wischen: nächste Seite derselben Figur
- "Vorige / Nächste Figur", "Schließen"; die Zurück-Taste schließt auch

## Festgelegt: eigene Karte je Ausrüstung
Wichtiger Fund: 35 von 109 Figuren haben je nach Mission eine andere
Ausrüstung. Sie bekommen für jede Ausrüstung eine eigene Charakterkarte
(Vorgabe vom 02.01.2027). Über alle Figuren sind das 155 Kartensätze.

- Die Mission öffnet immer die Karte, die zu ihrer Liste passt.
- Gleiche Ausrüstung in mehreren Missionen: eine gemeinsame Karte.
- Werte, Waffen, Fähigkeiten und Punkte kommen aus dem Profil der Liste.
- Name, Bild und Rundbild bleiben bei allen Karten der Figur gleich.
- Auf der Karte steht, für welche Missionen sie gilt (z. B. "B1 M1").
- Charakterseite: alle Karten der Figur, nach Mission beschriftet.
- Der Generator erzeugt je Ausrüstung eine eigene Datei und Webkarte.

Vorschlag zu den fünf Handkarten (Mara, Denis, Lina, Osshae, Orbit):
nicht überschreiben. Ihre Texte gelten auch für die weiteren Varianten,
Werte und Waffen rechnet der Generator je Ausrüstung.

### Die 35 Figuren
| Nr | Figur | Ausrüstungen |
|---|---|---|
| 1 | Mara Voss | 2 |
| 2 | Denis Adeyemi | 2 |
| 3 | Lina Park | 2 |
| 59 | Lucia Ferrer | 2 |
| 66 | Tobias Rehn | 2 |
| 79 | Sshaelith | 2 |
| 80 | Mateo Ferreira | 3 |
| 81 | Sofia Lindqvist | 3 |
| 82 | Anders Björk | 2 |
| 84 | Beatriz Rocha | 4 |
| 85 | Tomás Almeida | 3 |
| 90 | Marta Vieira | 2 |
| 93 | Luciana Prado | 2 |
| 95 | Ithae | 3 |
| 96 | Vera Lindt | 2 |
| 97 | Henrik Dahl | 2 |
| 100 | Elin Karlsson | 4 |
| 102 | Sanna Laine | 3 |
| 109 | Ingrid Halvorsen | 2 |
| 110 | Tiago Ribeiro | 2 |
| 112 | Ssaevor | 2 |
| 114 | Vhaeron | 3 |
| 117 | Osshae | 2 |
| 119 | Aino Korhonen | 2 |
| 120 | Bruno Carvalho | 2 |
| 123 | Fable (T-Drones) | 2 |
| 128 | Maja Eriksen | 2 |
| 130 | Ricardo Tavares | 3 |
| 135 | Othaelis | 2 |
| 139 | Otto Lindholm | 2 |
| 146 | Yuki Mori | 2 |
| 149 | Aya Kobayashi | 2 |
| 152 | Mei Tanaka | 2 |
| 153 | Kaito Suzuki | 2 |
| 160 | Sakura Hayashi | 2 |

## Technik (so umgesetzt)
- Die Kartenansicht zeigt die vorhandene Kartenseite in einem Fenster,
  keine zusätzlichen Bilder je Kartenseite.
- Kartendateien: <figur>.md, <figur>-2.md; Kopfzeile "Listen:" ordnet zu.
- tools/karten/zuordnung.py, tools/karten/web/, tools/army/listen_design.py.
- Fehlt eine Karte: Knopf grau, "Karte folgt".
- Band 2 zeigt wie bisher nur die Figuren 1 bis 56.

## Weitere Vorschläge
1. Alle Karten der Liste als ein PDF zum Ausdrucken.
2. QR-Code einklappen (am selben Handy nutzlos), dafür Knopf "In Infinity Army öffnen".
3. Die gewählte Punktzahl merken.
4. Später: Seite ohne Netz nutzbar machen (Spieltisch).
5. Größe geprüft: die Dateien von docs/ im Git sind rund 0,5 GB (Grenze bei
   GitHub Pages: 1 GB). PDFs für alle Karten brächten rund 300 MB dazu.
