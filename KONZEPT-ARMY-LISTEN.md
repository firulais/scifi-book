# Konzept: Army-Listen verlinken (Infinity Army)

Stand: 2026-12-28. Nur Konzept, Umsetzung erst auf unclesrouges Wort.

## Ausgangspunkt

- In den Missionsbüchern steht bisher: „Nehmt eure eigenen Listen. Die folgenden Rollen sind Vorschläge, keine Profile.“
- unclesrouge zeigt: Infinity Army (App und Web, infinityuniverse.com/army), Liste „Band 1 Mission 1“, PanOceania, bisher 1 Fusilier (10/300 Punkte, 0/6 SWC).
- Beispiel-Code von unclesrouge: `ZQpwYW5vY2VhbmlhEEJhbmQgMSBNaXNzaW9uIDGBLAEBAQABAAEBAQAA`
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
- Link-Form vor Umsetzung am echten Beispiel prüfen (Code aus unclesrouges Liste öffnen, Ergebnis screenshotten), nicht raten.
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
- AL-02: Wer baut die Listen: unclesrouge in der App (Codes an Muse) oder Muse schlägt Einheiten vor, unclesrouge baut und gibt Codes zurück? Muse kann die App nicht selbst bedienen wie ein Spieler-Konto; Vorschlag: Muse liefert Besetzungsliste je Mission (Figur = Einheit/Rolle), unclesrouge baut, Code zurück, Muse verlinkt.
- AL-03: Auto-Player/Zivilisten eigene Liste oder nur Marker wie bisher?
- AL-04: QR-Code im PDF ja/nein?
- AL-05: Erst Band 1 als Pilot (10 Listen) oder alle 30 auf einmal?

## Aufgaben nach Freigabe

- AL-A Besetzungslisten Band 1–3 aus Missionsbüchern ableiten (Figur, Rolle, Einheitenvorschlag).
- AL-B Codes sammeln, in `LISTEN.json`, Link-Form am Beispiel prüfen.
- AL-C HTML/PDF einbauen, QR erzeugen, live prüfen.
- AL-D Konzept Folgebände ergänzen.

## Entscheidung unclesrouge 2026-12-28
- Alle Bände, je Mission 300 und 150 Punkte, QR-Code im PDF.
- Damit 3 Bände × 5 Missionen × 2 Teams × 2 Punktgrößen = 60 Listen.
- Nächster Schritt: Besetzungslisten je Mission (Figur = Einheit/Rolle), unclesrouge baut in Infinity Army, Codes zurück, Muse verlinkt und baut QR ein.

## Statisten in der Geschichte (unclesrouge 2026-12-28)
- Listen-Verstärkung soll in der Geschichte wenigstens als Statisten vorkommen, damit Liste und Roman glaubwürdig zusammenpassen.
- Nicht aufzählen, keine Namen, kein Profil: nur "sie" als Gruppe. Damit bleibt die Liste flexibel austauschbar, der Leser darf eigene Modelle/Einheiten einsetzen, ohne dass der Text widerspricht.
- Beispiele: "Die anderen standen dort, ich kannte sie nicht persönlich." / "Sie wurden als Verstärkung hinzugezogen." / "Hinter ihr wartete der Rest des Teams, Gesichter, die sie erst morgen kennen würde."
- Regel je Akt/Mission: mindestens ein solcher Satz an der Stelle, wo das Team auftritt, zweite Sicht ebenso. Keine Statisten-Tode mit Namen, keine Eigenschaften, die eine bestimmte Einheit festlegen.
- Für Folgebände von Anfang an einplanen. Für Band 1-3 nachträglich nur auf unclesrouges Wort einfügen (Manuskript-Änderung, Bilder/Audio betroffen).
- Später im Detail beschriebene Figuren müssen im Roman an der Stelle, wo sie in der Missionsliste vorkommen, schon da gewesen sein, auch wenn sie dort noch unbekannt sind und nicht namentlich erwähnt werden. Die Statisten-Gruppe deckt sie rückwirkend ab, ohne Namen zu verraten (unclesrouge 2026-12-28).
- Ergänzung unclesrouge 2026-12-28: Figuren, die später im Detail beschrieben werden, waren schon an der Stelle da, wo sie in der Liste für die Mission vorkommen, auch wenn sie im Roman noch unbekannt sind und nicht namentlich erwähnt werden. Statisten-Sätze so formulieren, dass spätere Figuren rückwirkend unter "sie/die anderen" gewesen sein können, ohne Namen zu verraten. Anwesenheit zeigen, nicht Abwesenheit (nicht "zurückgelassen/nicht mitgenommen").

## Charakter-Sheet je Listenmitglied (unclesrouge 2026-12-28)
- Jeder aus einer Missions-Army-Liste bekommt ein Charakter-Sheet.
- Benannte Romanfiguren: Sheet aus Charakterbuch (Name, Rolle, Werdegang kurz, Hierarchie, Freizeit, Bild) plus Listenrolle je Mission/Punkte.
- Verstärkung/Statisten: eigenes Sheet mit Rufname, Einheitenvorschlag, einem Satz Leben, Bild, austauschbar wie Statisten-Regel, keine offiziellen Profilwerte kopieren, nur Link/Code zur Army.
- Sheet als aufklappbare Karte in Missions-HTML bei der Liste und als Seite/Anhang im Missionsbuch-PDF, Hochformat-Bild.
- Gilt Band 1-3, 60 Listen, gleiche Figur nur ein Sheet mit allen Missionen, keine Dubletten.
- Offene Fragen: Umfang Verstärkung kurz oder voll wie Romanfiguren, eigene Namen für Statisten ja/nein.
- Entscheidung unclesrouge 2026-12-28: Alle voll wie Romanfiguren mit Werdegang und Freizeit.
- Umgesetzt 2026-12-28: 693 Slots, 34 benannte Figuren, 98 neue Verstärkungs-Figuren (Nr. 73-170), gesamt 132 Sheets, Charakterbuch 170 Figuren, 294 neue Bilder Hochformat. Zuordnung charakter-sheets/slot-zuordnung.json, Roster charakter-sheets/roster.json, Bau tools/army/baue_charakter_sheets.py.
