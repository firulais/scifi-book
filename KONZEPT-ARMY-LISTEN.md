# Konzept: Army-Listen verlinken (Infinity Army)

Stand: 2026-12-28. Nur Konzept, Umsetzung erst auf Rinaldos Wort.

## Ausgangspunkt

- In den Missionsbüchern steht bisher: „Nehmt eure eigenen Listen. Die folgenden Rollen sind Vorschläge, keine Profile.“
- Rinaldo zeigt: Infinity Army (App und Web, infinityuniverse.com/army), Liste „Band 1 Mission 1“, PanOceania, bisher 1 Fusilier (10/300 Punkte, 0/6 SWC).
- Beispiel-Code von Rinaldo: `ZQpwYW5vY2VhbmlhEEJhbmQgMSBNaXNzaW9uIDGBLAEBAQABAAEBAQAA`
  Dekodiert: Fraktion panoceania, Listenname „Band 1 Mission 1“.

## Ziel

Jede Mission bekommt fertige, spielbare Listen als Army-Code und Link, damit Leser ohne Listenbau anfangen können. Eigene Listen bleiben erlaubt.

## Umfang

- 3 Bände × 5 Missionen × 2 Teams = 30 Listen.
- Dazu optional Auto-Player/Zivilisten als Marker-Liste, wo sinnvoll.
- Punktgrößen: Vorschlag 300 Punkte Standard, dazu Kurzliste 150 Punkte für Einsteiger je Mission (Entscheidung offen).
- Jede Liste bildet die Figuren der Mission ab: Mara-Team, Gegenteam, Namen im Text = Rollen in der Liste.

## Darstellung

- Missionsbuch HTML: je Mission aufklappbares Feld „Listen (Infinity Army)“ mit je Team: Name, Punkte/SWC, Knopf „In Infinity Army öffnen“, Code zum Kopieren (ein Tipp), QR-Code fürs Handy.
- Missionsbuch PDF: Code als Text plus QR-Code je Liste, Link als Fußnote.
- Roman: kein Code im Fließtext, nur Verweis am Aktende auf die Mission.
- Charakterbuch: bei Hauptfiguren optional „Profil in Infinity Army“ als Rollenname, kein eigener Code je Figur.

## Technik

- Army-Code ist der offizielle Teilen-Code der Infinity Army; Web-Version lädt ihn, App importiert ihn über „Load Army Code“.
- Link-Form vor Umsetzung am echten Beispiel prüfen (Code aus Rinaldos Liste öffnen, Ergebnis screenshotten), nicht raten.
- Codes in einer Datei `LISTEN.json` je Band pflegen: Band, Mission, Team, Name, Punkte, SWC, Code, Datum, Army-Version.
- Bau-Programme erzeugen Knöpfe/QR aus `LISTEN.json`, nichts von Hand in HTML/PDF.
- QR lokal erzeugen, keine externen Dienste.
- Prüfung: jeder Code einmal in der Web-Army öffnen, Punkte/SWC gegen Datei prüfen, Ergebnis in Prüfdatei.

## Rechte und Pflege

- Nur Links und Codes, keine offiziellen Profile, Werte oder Artworks kopieren.
- Hinweis: Listen sind Fan-Vorschläge, Profile und Punkte stehen in der offiziellen Infinity Army.
- Army-Updates können Codes verändern: Datum/Version je Liste, Prüfung vor jedem Release, alte Codes ersetzen statt sammeln.

## Offene Fragen

- AL-01: 300 Punkte, 150 Punkte oder beides je Mission?
- AL-02: Wer baut die Listen: Rinaldo in der App (Codes an Muse) oder Muse schlägt Einheiten vor, Rinaldo baut und gibt Codes zurück? Muse kann die App nicht selbst bedienen wie ein Spieler-Konto; Vorschlag: Muse liefert Besetzungsliste je Mission (Figur = Einheit/Rolle), Rinaldo baut, Code zurück, Muse verlinkt.
- AL-03: Auto-Player/Zivilisten eigene Liste oder nur Marker wie bisher?
- AL-04: QR-Code im PDF ja/nein?
- AL-05: Erst Band 1 als Pilot (10 Listen) oder alle 30 auf einmal?

## Aufgaben nach Freigabe

- AL-A Besetzungslisten Band 1–3 aus Missionsbüchern ableiten (Figur, Rolle, Einheitenvorschlag).
- AL-B Codes sammeln, in `LISTEN.json`, Link-Form am Beispiel prüfen.
- AL-C HTML/PDF einbauen, QR erzeugen, live prüfen.
- AL-D Konzept Folgebände ergänzen.

## Entscheidung Rinaldo 2026-12-28
- Alle Bände, je Mission 300 und 150 Punkte, QR-Code im PDF.
- Damit 3 Bände × 5 Missionen × 2 Teams × 2 Punktgrößen = 60 Listen.
- Nächster Schritt: Besetzungslisten je Mission (Figur = Einheit/Rolle), Rinaldo baut in Infinity Army, Codes zurück, Muse verlinkt und baut QR ein.
