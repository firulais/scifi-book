# Konzept Missionen spielbar machen — Band 1 „Open or Burn“

Stand 2026-12-29. Ziel: Ein Anfänger spielt jede Mission ohne Rückfragen, und keine Seite ist durch die Karte bevorzugt.

## Stand im Repository

Die Befunde unten beziehen sich auf den Stand **05600da**. Während dieser Prüfung kamen auf `main` weitere Commits dazu (bis **b8dba86**), die Vorschläge daraus bereits teilweise umsetzen. **Diese Umsetzung ist nicht geprüft.** Vor jeder Änderung zuerst den aktuellen Text und die Karten ansehen.

Entschieden (Rinaldo 2026-12-29): W20 ≤ WIP, +3 je Vorteil (höchstens +6), −3 je Alarmstufe über 1. Alles andere in diesem Konzept sind Vorschläge; eine Freigabe ist hier nicht dokumentiert.

## Schema für jede Mission

Jedes Ziel und Classified bekommt genau diese Angaben:

| Ziel | Wer | Aktion | Wurf | Erfüllt wann |
|---|---|---|---|---|

Gemeinsame Begriffe, überall gleich:
- **Aktion:** kurze Aktion im Basenkontakt, wenn die Mission nichts anderes sagt.
- **Kontrolliert:** Nur dein Team hat eine handlungsfähige Figur innerhalb von 4″ (10 cm).
- **In Sicherheit:** in deiner Aufstellungszone.
- **Getragenes:** Fällt die Trägerfigur, bleibt der Gegenstand oder Zivilist dort.
- **Fehlschlag:** Mit neuem Befehl wiederholen. Der erste Fehlschlag je Team und Mission erhöht den Alarm um 1.
- **Einzelspiel ohne Kampagne:** Alarm 1, keine Vorteile oder Schulden aus früheren Missionen.

## Kartenregel

- Spielfeld 48 × 48″, Zonen je 12″.
- Jedes Ziel ist von beiden Zonen gleich weit entfernt (Mittellinie, seitlich verteilt) oder hat ein gespiegeltes Gegenstück mit gleichem Wert.
- Kein Ziel in oder knapp vor einer Aufstellungszone.
- Text, SVG und verlinkte Kartenfassung stimmen überein.

## Classified

Keines darf automatisch erfüllt sein. Jedes braucht eine Handlung oder eine am Tisch prüfbare Bedingung.

## Reihenfolge

1. Rinaldo die Vorschläge freigeben lassen.
2. Karten aller fünf Missionen korrigieren.
3. „Am Tisch“-Abschnitte nach dem Schema schreiben.
4. Würfelregel in allen Missionsbüchern angleichen.
5. Mission 1 mit einem Anfänger testen, dann erst den Rest anpassen.

## Nicht geprüft

Die Missionen von Band 2 und 3, die Army-Listen und die Balance der Figuren.

## Abnahme

- MS-01 Karten: kein Ziel in oder knapp vor einer Aufstellungszone, Text und SVG stimmen überein
- MS-02 Jedes Ziel hat wer, Aktion, Wurf, wann erfüllt
- MS-03 Kein Classified automatisch erfüllt
- MS-04 Würfelrichtung in allen Missionsbüchern einheitlich
- MS-05 Testspiel Mission 1 mit einem Anfänger

## Offene Fragen

- MS-F01 Welche Hausregeln gelten als freigegeben?
- MS-F02 Sind feste Erschwernisse wie WIP−3 oder WIP−6 gewollt? Sie stehen im neuen Stand, nicht in den Vorschlägen unten.

## Befunde und Vorschläge Mission 1

Datei: `missionsbuch/MISSIONSBUCH.md`, Abschnitt „Mission 1“.

**Aufgabe:** Unter „Ziele und Zielpunkte“ einen Unterabschnitt „Mission 1 am Tisch“ ergänzen. Geschichte, Briefings und Punkte bleiben unverändert.

Die Regeln unten sind **Vorschläge für Hausregeln**, keine offiziellen Infinity- oder ITS-Regeln. Die Würfelrichtung ist von Rinaldo entschieden (29.12.2026). Die übrigen Regeln gelten erst, wenn er sie freigibt.

### Entschieden: Würfelrichtung wie in Infinity

Problem: Das Buch würfelt gegen eine „Zielzahl“, die durch Vorteile sinkt, also offenbar „mindestens“. Infinity und die Spielkarten verwenden „W20 höchstens Wert“.

Umsetzen, überall:
- Wurf: W20 ≤ WIP der Figur.
- Jedes passende Gespräch oder jede Information: WIP +3 (höchstens +6).
- Je Alarmstufe über 1: WIP −3.

Auch „Die eine Probe“, „Zustandstransfer“ und alle anderen Missionen in allen drei Missionsbüchern angleichen. Feste Zielzahlen wie „Zielzahl 12“ durch „WIP-Wurf“ mit den Modifikatoren oben ersetzen; „bis mindestens 6“ streichen.

### Mission 1 am Tisch

Alle Aktionen sind kurze Aktionen im Basenkontakt, sofern nichts anderes steht.

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Konsole sichern (ab Runde 1) | Spezialist | WIP | Konsole gehört deinem Team |
| Container öffnen (ab Runde 2) | der Spezialist, dessen Team die Konsole hält | keiner | Yara, Noa und die Silk-Behälter kommen ins Spiel; P1 erfüllt |
| Silk-Behälter aufnehmen | jede Figur | keiner | Figur trägt sie; fällt sie, bleiben sie liegen |
| Zollplombe (S1) oder Kamera (S2) nehmen | jede Figur | keiner | Sekundärziel für dein Team |
| Yara und Noa mitnehmen | jede Figur | keiner | beide folgen ihr |
| Mit Rui reden | jede Figur | keiner | er löscht am Ende von Runde 1 nichts |

Misslingt der Konsolenwurf: mit neuem Befehl wiederholen. Der erste Fehlschlag je Team erhöht die Alarmstufe um 1.

### Wann ist ein Ziel erfüllt? (am Ende von Runde 3)

- **P1:** Dein Team hat den Container geöffnet.
- **P2:** Deine Figur trägt die Behälter in deiner Aufstellungszone, oder nur dein Team hat eine Figur in Kontakt mit dem Container, in dem sie liegen.
- **CivEvac:** Yara und Noa sind mit deiner Figur in deiner Aufstellungszone (12″ / 30 cm).
- **Beweis:** Dein Team hat S1 oder S2 genommen. Zählt nur für das Team, das zuerst einen nimmt.

### Rui

- **Ende Runde 1:** Hat niemand mit ihm geredet und niemand S2 genommen, wird S2 entfernt. S1 bleibt.
- **Alarm in Runde 3:** „Kameras gesichert“ heißt, dass ein Team S2 genommen hat.

### Classified prüfbar machen

- **PanOceania, Ruis Name:** Eine PanO-Figur hat mit Rui geredet, PanO hat ihn nie angegriffen, und die Shasvastii haben S2 nicht.
- **Shasvastii, Aufzeichnung:** Kurze Aktion einer Figur innerhalb von 8″ (20 cm) um Mara, mit Sichtlinie zu ihr. In diesem Moment hat keine PanO-Figur Sichtlinie zu der Shasvastii-Figur.
- **Alternativ:** unverändert.

### Aufräumen

- „Ein Arzt oder Sanitäter bei Noa senkt die CASEVAC-Zielzahl“ streichen: Noa wird per CivEvac gerettet, eine CASEVAC-Zahl gibt es nicht.
- „Gewissen sinkt“ bei den Ausgangsstufen: entweder im Zustandstransfer definieren oder streichen.

### Abnahme

- [ ] Jedes Ziel hat wer, welche Aktion, welchen Wurf, wann erfüllt
- [ ] Würfelrichtung im ganzen Buch einheitlich
- [ ] Testspiel: Ein Anfänger spielt die Mission ohne Rückfragen

### Nachtrag: Karte (Balance)

Laut `docs/assets/mission1-hafen.svg` (20 px = 1″): Die Kamera (S2) liegt **in** der Zone der Shasvastii, die Zollplombe (S1) knapp 2″ davor. Das Sekundärziel „Beweis“ ist für die Shasvastii fast geschenkt. Die Konsole ist 8″ von den Shasvastii und 16″ von PanO entfernt. Vorschlag (noch nicht freigegeben): S1, S2 und Konsole auf bzw. nahe an die Mittellinie.

## Befunde und Vorschläge Mission 2

Dateien: `missionsbuch/MISSIONSBUCH.md` (Abschnitt „Mission 2“), `docs/assets/mission2-klinik.svg` und die vom Buch verlinkte Fassung der Karte.

Geschichte und Punkte bleiben unverändert. Die Würfelregel (W20 ≤ WIP, +3 je Vorteil bis höchstens +6, −3 je Alarmstufe über 1) ist entschieden. **Alles andere sind Vorschläge**, die Rinaldo erst freigibt.

### A. Karte zuerst korrigieren (Balance)

Laut SVG (20 px = 1″):
- Die Silk-Charge (S2) liegt **in** der Aufstellungszone der Shasvastii.
- Der Tresor (P1) ist rund 2″ von der Shasvastii-Zone und 22″ von der PanO-Zone entfernt.

Vorschlag: Büro und Tresor in die Spielfeldmitte, Kühlraum auf die Mittellinie seitlich. Beide Zonen gleich weit von P1, P2 und S2. Aufstellungstext anpassen.

### B. „Mission 2 am Tisch“ ergänzen

Alle Aktionen sind kurze Aktionen im Basenkontakt.

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Tresor öffnen, Ledger nehmen | Spezialist | WIP | Figur trägt das Ledger |
| Behandlungsdaten kopieren | Spezialist | WIP | Team hat die Kopie |
| Dienstplan (S1) lesen | jede Figur | keiner | Vorteil +3 beim Tresor |
| Silk-Charge nehmen | jede Figur | keiner | Figur trägt sie |
| Haddad mitnehmen (CivEvac) | jede Figur | keiner | er folgt ihr |

Erfüllt am Ende von Runde 3:
- **P1:** Deine Figur trägt das Ledger in deiner Zone oder außerhalb jedes Basenkontakts mit Gegnern.
- **P2:** Dein Team hat kopiert, und kein Patient wurde durch deine Angriffe getroffen. Nur das erste Team punktet.
- **S2, Haddad:** in deiner Zone.

### C. Unklarheiten beheben

1. **Vorteile:** „Selins Vertrauen, Aishas Dienstplan, Mei-Lins Code, Denis am Server, Lina draußen“ erklären: wie bekommt man jeden? Die Shasvastii brauchen gleich viele eigene Vorteile.
2. **Haddad** fehlt in der Liste „Auto-Player und Zivilisten“, steht aber auf der Karte. Ergänzen und „freiwillig“ definieren oder streichen.
3. **Mei-Lin** bietet am Ende von Runde 1 einen Code an, „erscheint“ laut Ablauf aber erst in Runde 2. Auf Runde 1 vereinheitlichen.
4. **„Eine Figur mehr“** durch Mei-Lin: welche, wo, ab wann?
5. **Runde 3:** „Wer im Büro ist, wird gesehen“ und „vorbereitete Ablenkung“ definieren oder streichen.
6. **Classified:** Beide brauchen das Ledger. Aktion festlegen: kurze Aktion durch die Figur, die es trägt, oder in Basenkontakt mit ihr; WIP-Wurf durch einen Spezialisten.
7. **Zielzahl 14** durch WIP-Wurf ersetzen.

### Abnahme

- [ ] Kein Ziel liegt in einer Aufstellungszone
- [ ] Jedes Ziel hat wer, Aktion, Wurf, wann erfüllt
- [ ] Beide Teams können gleich viele Vorteile sammeln
- [ ] Karte und Text passen zusammen

## Befunde und Vorschläge Mission 3

Dateien: `missionsbuch/MISSIONSBUCH.md` (Abschnitt „Mission 3“), `docs/assets/mission3-wegwerfagenten.svg` und die vom Buch verlinkte Fassung der Karte.

Geschichte und Punkte bleiben unverändert. Die Würfelregel (W20 ≤ WIP, +3 je Vorteil bis höchstens +6, −3 je Alarmstufe über 1) ist entschieden. **Alles andere sind Vorschläge**, die Rinaldo erst freigibt.

### A. Karte zuerst korrigieren (Balance)

Laut SVG (20 px = 1″):
- R1 Kransteuerung und R3 Wasser liegen **in** der Zone der Shasvastii (4 von 6 Primärpunkten).
- Das Sabotagegerät liegt 3″ vor ihrer Zone.
- Rui und Familie stehen rund 3″ vor der PanO-Zone und 21″ von den Shasvastii entfernt.

Vorschlag: R1, R2, R3, Zollbüro und Rui auf die Mittellinie (12″ von beiden Zonen), nebeneinander verteilt.

### B. „Mission 3 am Tisch“ ergänzen

Aktionen sind kurze Aktionen im Basenkontakt.

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Knoten reparieren | Spezialist | WIP | Knoten funktioniert wieder |
| Beweise nehmen (S1) | jede Figur | keiner | Ziel für dein Team |
| Rui und Familie mitnehmen | jede Figur | keiner | alle folgen ihr |
| Sabotagegerät zerstören | Spezialist | WIP | Gerät weg, Kran bleibt heil; bei Misserfolg neuer Versuch mit neuem Befehl |

- **Kontrolliert:** Am Ende der Runde hat nur dein Team eine nicht bewusstlose Figur in Kontakt oder innerhalb von 4″ (10 cm) um den Knoten.
- **Sabotage:** Zu Beginn jeder Runde fällt ein Knoten aus, Reihenfolge Kran, Energie, Wasser. So muss niemand die Sabotage steuern.
- **Ziel Rui:** Familie am Ende in deiner Aufstellungszone.

### C. Unklarheiten beheben

1. **Rui mit Frau und Baby** sind mindestens drei Personen, erlaubt sind zwei Zivilisten je Begleiter. Ausnahme festlegen: Die Familie zählt als ein Marker.
2. **Zeugen mit Namen** (für das Audit): wie bekommt man sie? Vorschlag: kurze Aktion „Ansprechen“ bei Marta Ilves oder Paulo Serra. Beide auf die Karte setzen.
3. **Claire:** „Sieht eure Beweise zuerst“ hat keine Wirkung im Spiel. Wirkung festlegen oder streichen.
4. **Audit:** „deutet eine Entscheidung falsch“ konkret machen, z. B. Team ohne Zeugen verliert 1 Stufe Ruf.
5. **Lina tötet niemanden:** festlegen, ob „bewusstlos“ erlaubt ist und nur „tot“ zählt.
6. **Vorns Partnerin:** Es gibt weder Marker noch Aktion. Vorschlag: Marker „Toter Briefkasten“, kurze Aktion durch Vorn.

### Abnahme

- [ ] Kein Ziel liegt in einer Aufstellungszone
- [ ] „Kontrolliert“, Sabotage und Reparatur sind eindeutig
- [ ] Jedes Ziel und jedes Classified hat Marker, Aktion und Bedingung
- [ ] Karte und Text passen zusammen

## Befunde und Vorschläge Mission 4

Dateien: `missionsbuch/MISSIONSBUCH.md` (Abschnitt „Mission 4“), `docs/assets/mission4-samen.svg` und die vom Buch verlinkte Fassung der Karte.

Geschichte und Punkte bleiben unverändert. Die Würfelregel (W20 ≤ WIP, +3 je Vorteil bis höchstens +6, −3 je Alarmstufe über 1) ist entschieden. **Alles andere sind Vorschläge**, die Rinaldo erst freigibt.

### A. Punktefehler

Das PanO-Classified („Mara sendet kein Zeichen oder sendet es offen“) ist **immer erfüllt**: ein geschenkter Punkt. Vorschlag: nur „Mara sendet kein Zeichen“.

### B. Karte (Balance, leicht)

Laut SVG ist P1 fast mittig. Träger, P2, S1 und S2 liegen näher an PanOceania (Träger: 6″ gegen 18″). Vorschlag: alle auf die Mittellinie. Ithils Regenphiole ist auf der Karte, hat aber keine Regel: erklären oder entfernen.

### C. „Mission 4 am Tisch“ ergänzen

Aktionen sind kurze Aktionen im Basenkontakt.

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Briefkasten öffnen (P1) | Spezialist | WIP | Ziel für dein Team |
| Träger befragen (P2, ab Runde 2) | jede Figur | WIP | Ziel für das erste Team |
| Spur sichern (S1, bis Ende Runde 2) | Spezialist | WIP | Ziel für dein Team, kann nicht mehr gelöscht werden |
| Samenbehälter tragen (S2) | jede Figur | keiner | am Ende in deiner Zone |

- **Samenbehälter:** Wird er nicht bewegt und hat ihn niemand beschädigt, punktet das Team, das als einziges innerhalb von 4″ (10 cm) steht. Niemand punktet fürs bloße Nichtstun.
- **Träger:** bleibt stehen, wo er erscheint. Wird er durch einen Angriff bewusstlos oder tot, verliert das angreifende Team P2.

### D. Unklarheiten

1. **„Informationen aus Mission 2“:** aufzählen, welche zählen, und eine Lösung für Einzelspiel ohne Kampagne nennen.
2. **ALEPH-Löschung:** „Zeugen oder Papier“ hat nur PanO (Denis' Notizbuch). Die Shasvastii brauchen ein Gegenstück.
3. **Ithils Frage:** Aktion festlegen, z. B. kurze Aktion durch Ithil, danach bis Ende der Runde nicht bewusstlos.
4. **„Niemand schießt zuerst“:** ändern in „Dein Team gibt nicht den ersten Schuss des Spiels ab“.
5. **Runde 3 „gehen oder bleiben und zahlen“:** definieren oder streichen.
6. **Zielzahl 11** durch WIP-Wurf ersetzen.

### Abnahme

- [ ] Kein Ziel und kein Classified ist automatisch erfüllt
- [ ] Jedes Ziel hat wer, Aktion, Wurf, wann erfüllt
- [ ] Karte und Text passen zusammen

## Befunde und Vorschläge Mission 5

Dateien: `missionsbuch/MISSIONSBUCH.md` (Abschnitt „Mission 5“), `docs/assets/mission5-silk-anlage.svg` und die vom Buch verlinkte Fassung der Karte.

Geschichte und Punkte bleiben unverändert. Die Würfelregel (W20 ≤ WIP, +3 je Vorteil bis höchstens +6, −3 je Alarmstufe über 1) ist entschieden. **Alles andere sind Vorschläge**, die Rinaldo erst freigibt.

### A. Karte zuerst korrigieren (Balance)

Laut SVG (20 px = 1″): P1 und P2 (zusammen 6 Punkte) sind rund 2″ von der Shasvastii-Zone und 22″ von PanO entfernt. S1 und S2 liegen etwas näher an PanO (9″ gegen 15″).

Vorschlag: alle Ziele auf die Mittellinie. Für die Charge gibt es zwei Marker (P1 und „Noa/Tomas-Charge“): zu einem zusammenführen.

### B. Punktefehler

Das PanO-Classified („Tomas entscheidet selbst“) ist erfüllt, sobald man etwas ins Zustandsblatt schreibt: ein geschenkter Punkt. Vorschlag: erfüllt, wenn PanO die Charge in Sicherheit gebracht hat und die Entscheidung eingetragen ist.

### C. „Mission 5 am Tisch“ ergänzen

Aktionen sind kurze Aktionen im Basenkontakt.

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Charge aufnehmen (P1) | jede Figur | WIP | Figur trägt sie; am Ende in deiner Zone |
| Datenkern stoppen (P2) | Spezialist | WIP | Ziel für das erste Team |
| Auktionsliste nehmen (S1) | jede Figur | keiner | Ziel für dein Team |
| Kühlung reparieren (S2) | Spezialist | WIP | Kühlung funktioniert wieder |
| Name löschen (Classified) | Spezialist mit Liste oder am Datenkern | WIP | erfüllt |

- **Kühlung:** Fällt zu Beginn von Runde 2 und 3 aus. Die 2 Punkte bekommt, wer sie zuletzt repariert hat und am Ende als einziges Team innerhalb von 4″ (10 cm) steht.

### D. Unklarheiten

1. **„Auktion löschen“:** festlegen, ob dabei die Liste (S1) und der Name der Zelle verloren gehen.
2. **„Haddad überlebt und sagt die Wahrheit“:** Haddad als Marker auf die Karte, kurze Aktion „Aussage“ festlegen.
3. **Kampagnenfolgen** (Haddads Schuld aus Mission 2, Claire aus Mission 3): Standardwert für Einzelspiel nennen.
4. **Ablauf Runde 1** („Kundin, Zeichen an die Shasvastii, Claires Papier“): Regeln ergänzen oder als Stimmungstext kennzeichnen.
5. **Zielzahlen 12 und 13** durch WIP-Wurf ersetzen.

### Abnahme

- [ ] Kein Ziel liegt wenige Zoll vor nur einer Zone
- [ ] Kein Ziel und kein Classified ist automatisch erfüllt
- [ ] Jedes Ziel hat wer, Aktion, Wurf, wann erfüllt
- [ ] Karte und Text passen zusammen
