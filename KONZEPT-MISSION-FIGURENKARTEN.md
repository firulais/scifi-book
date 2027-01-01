# Konzept: Spielkarten direkt auf der Missionsseite (Stand 02.01.2027)

Status: Vorschlag, noch nichts auf der Website geändert.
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

## Wichtig: Karte je Mission, nicht je Figur
35 von 109 Figuren haben je nach Liste eine andere Ausrüstung.
Es gibt 165 verschiedene Kombinationen aus Figur und Profil.
Heute macht der Generator eine Karte je Figur. Er muss künftig je Profil
eine Karte machen, sonst zeigt die Mission falsche Waffen.
Die fünf von Hand gemachten Karten dabei nicht überschreiben; prüfen, zu
welchem Profil sie passen.

## Technik
- Je Kartenseite ein WebP (ca. 100 KB), geladen erst beim Antippen.
- Rundbild: docs/assets/img/ausweis/ (liegt schon vor).
- Fehlt eine Karte: Knopf grau, "Karte folgt".
- Änderungen: tools/army/listen_design.py, tools/karten/neue_karte.py.

## Weitere Vorschläge
1. Alle Karten der Liste als ein PDF zum Ausdrucken.
2. QR-Code einklappen (am selben Handy nutzlos), dafür Knopf "In Infinity Army öffnen".
3. Die gewählte Punktzahl merken.
4. Später: Seite ohne Netz nutzbar machen (Spieltisch).
5. Prüfen: docs/assets ist lokal ca. 2 GB. GitHub Pages nennt 1 GB als
   Grenze. Die Seite läuft, vor mehr Bildern aber ansehen.
