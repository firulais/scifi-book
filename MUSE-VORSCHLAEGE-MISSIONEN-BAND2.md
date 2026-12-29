# Vorschläge für Muse: Missionsbuch Band 2

- **Gelesen:** `missionsbuch-band2/MISSIONSBUCH-BAND2.md` vollständig, dazu die fünf Karten `docs/assets/mission1…5-*.svg`
- **Stand:** `origin/main`, Commit b2de864
- **Status:** Vorschläge. Erst nach Rinaldos Freigabe umsetzen. Alle neuen Regeln sind **Hausregeln**, keine offiziellen Infinity- oder ITS-Regeln.
- **Gilt weiter:** `KONZEPT-MISSIONEN-SPIELBAR.md` (Schema, gemeinsame Begriffe, Kartenregel) und `MUSE-ANLEITUNG-WUERFELPROBEN.md`. Hier steht nur, was Band 2 betrifft.
- **Nicht geprüft:** Army-Listen, Figurenwerte, Testspiel.

---

## A. Zuerst: grobe Fehler (in dieser Reihenfolge)

1. **Mission 4 hat 9 statt 6 Primärpunkte.** Drei Primärziele zu je 3 Punkten, die Summe behauptet aber 11. Korrektur siehe Mission 4.
2. **Fast alle Classifieds sind geschenkt.** Man muss nur etwas sagen oder sich entscheiden. Siehe B.
3. **Die Karten bevorzugen eine Seite**, vor allem Mission 3: Alle Ziele liegen in der Aufstellungszone der Shindenbutai.
4. **Die Ziele haben keine Regeln.** Wagen, „benannte Person“, Yu-Jing-Dokument, Delegation: Es fehlt, wie man sie bewegt, findet oder erfüllt.
5. **Kartendateien:** Das Buch und `band2/baue_band2.py` erwarten `missionsbuch-band2/svg/`. Der Ordner fehlt im Repository, die Karten liegen nur in `docs/assets/`. Auf einem frischen Klon sind die Bilder im Buch kaputt, und der PDF-Bau dürfte abbrechen.

## B. Classifieds: keines darf von selbst erfüllt sein

| Mission | Seite | Heute | Vorschlag |
|---|---|---|---|
| 1 | PanO | Mara spricht Namen aus | Mara ist am Ende nicht bewusstlos und steht in Basenkontakt mit der Wasserstation |
| 1 | JSA | Kein Wagen mit japanischem Namen bleibt zurück (Wagen haben keine Namen) | Am Ende hat eine JSA-Figur Kontakt mit Wagen 3 (JSA-Marker) |
| 2 | PanO | Denis entscheidet | Denis macht eine kurze Aktion an der Konsole (WIP) |
| 2 | JSA | Kenjiro meldet einen Scherz nicht | Kenjiro steht am Ende innerhalb von 4″ (10 cm) um die Flagge |
| 3 | PanO | Mara sagt laut, wem sie glaubt | Mara macht eine kurze Aktion bei der benannten Person |
| 3 | JSA | Yuna spricht den Namen aus | Yuna trägt oder rettet eine bewusstlose Figur, oder sie macht eine kurze Aktion am Lagerfeuer |
| 4 | PanO | Noah bringt alle zurück **oder** Mara trägt es ein | Keine eigene Figur ist am Ende bewusstlos oder tot |
| 4 | JSA | Daichi meldet sich **oder** lässt es | Daichi macht bis Ende Runde 2 eine kurze Aktion am Funkrelais |
| 5 | PanO | Eintragen **oder** Grund notieren | Mara macht eine kurze Aktion an der Listentafel, während Cross nicht in Sichtlinie ist |
| 5 | JSA | Tanabe lässt das Zeichen stehen | Tanabe macht in Runde 3 eine kurze Aktion an der Listentafel |

Außerdem: Seite „Das Buch spielen“ sagt „zieht“, die Missionen sagen „wählt“. Einheitlich **wählt**. Das Alternativziel „Ein fehlender Name wird laut ausgesprochen“ (Mission 2 und 5) braucht ebenfalls eine Aktion.

## C. Karten

**Regel aus dem Konzept:** 48 × 48″, beide Zonen **12″ tief über die volle Kante**, jedes Ziel gleich weit von beiden Zonen oder gespiegelt. Ziele also auf die Mittellinie, seitlich verteilt.

| Mission | Befund (20 px = 1″) | Vorschlag |
|---|---|---|
| 1 | Zonen 10 × 18″. Zielzone der Wagen liegt **in** der JSA-Zone. Funkmast 2″ vor JSA, 22″ von PanO | Funkmast und Wasserstation auf die Mittellinie (Nord und Süd) |
| 2 | Zonen ungleich (18 × 7,5″ gegen 40 × 10″). Tribüne **in** der JSA-Zone, Flagge 2″ vor JSA und 12″ von PanO | Zonen West/Ost; Flagge, Konsole, Tribüne auf die Mittellinie |
| 3 | JSA-Zone 40 × 28″, PanO 18 × 8,5″. **Alle Ziele in der JSA-Zone** | Zwei gleiche Zonen West/Ost; Container, Feld, Lazarett, Feuer auf die Mittellinie |
| 4 | Funkrelais direkt an der JSA-Zone, rund 20″ von PanO. Wasserstation näher an PanO | Beide auf die Mittellinie, je an einen Seitenrand |
| 5 | Listentafel **in** der JSA-Zone, 13″ von PanO. Lazarett und Teehaus überlappen die JSA-Zone | Tafel in die Feldmitte, Lazarett und Teehaus seitlich auf die Mittellinie |

**Lesbarkeit:** M3 „Aufstellung Shindenbutai“ liegt unter dem Felsen. M4: „Salzpfanne“ weiß auf hell, „Schlucht“ verdeckt, „Delegation“ abgeschnitten. M1, M3, M4: Text über Markern und Straßen.

## D. Regeln für alle fünf Missionen (fehlen)

- **Alarm:** Start 1, höchstens 3. Steigt beim ersten Fehlschlag je Team und wenn ein Zivilist durch einen Angriff getroffen wird. „Alarm ausgelöst“ (M2, M3) heißt: Alarm 2 oder höher.
- **Auto-Player (entschieden, Rinaldo 29.12.2026):** echte Figuren auf dem Tisch, aber **nicht in den Listen** der Spieler. Siehe „Auto-Player-Figuren“.
- **„Ohne Würfel: einigen und Preis eintragen“** unter „Die eine Probe“ ist unverständlich: erklären oder streichen.
- **„Konsole −2“** (Mission 2, Claire) ist ein Rest der alten Zielzahlen. Ersetzen durch „Vorteil: +3“.
- **150 Punkte** ist laut Buch die Einstiegsfassung: je Mission dazuschreiben, welche Ziele ein Anfänger zuerst weglassen darf.

### Auto-Player-Figuren

Entschieden ist nur: echte Figuren, nicht in den Listen. Der Rest ist Vorschlag.

- Sie kosten keine Punkte, geben keine Befehle und gehören keinem Spieler.
- Sie handeln am Ende von Runde 1 und 2: bis zur vollen Bewegung auf das genannte Ziel, dann ein Schuss oder Nahkampfangriff auf die nächste Spielerfigur in Sicht. Sie wehren sich normal. Bei gleicher Entfernung entscheidet der W20.
- Sie zählen nicht für „Niemand stirbt“ und geben keine Punkte, wenn sie ausgeschaltet werden.

| Mission | Figuren | Ziel |
|---|---|---|
| 1 | 3 Bewaffnete (Yu-Jing-Trupp), ab Runde 2 im Flussbett | der markierte Wagen |
| 2 | Mei-Lin Zhao mit 1 Leibwächter, Claire Vasseur (beide unbewaffnet) | Konsole bzw. Flagge; kein Angriff |
| 3 | Reiko Amamiya mit 2 Militärpolizisten | Shohei; kein Schuss auf Zivilisten |
| 4 | je 1 bis 2 Figuren für Yu Jing, O-12 und den Händler | Konvoi, Delegation, Siedler |
| 5 | Claire, Vertreter des Kaiserhofs (unbewaffnet) | Listentafel; kein Angriff |

- **Reiko** steht heute in den Shindenbutai-Listen (`slot-zuordnung.json`). Für Mission 3 dort herausnehmen und die freien Punkte neu füllen.
- **Profile:** Muse wählt sie aus Army und schreibt sie ins Missionsbuch, mit Werten und Waffen. Nichts aus dem Gedächtnis eintragen.

---

## E. „Am Tisch“ je Mission

Aktionen sind kurze Aktionen im Basenkontakt. „Kontrolliert“ wie im Konzept (nur dein Team innerhalb von 4″).

### Mission 1 — Der Konvoi

**Probleme:** P1 ist auch erfüllt, wenn die Wagen einfach stehen bleiben („oder unbeschädigt auf der Straße halten“): 3 Punkte fürs Nichtstun, für beide. Es gibt keine Regel, wie ein Wagen fährt. „Gemeinsame Aufstellung“ im Text, getrennte Zonen auf der Karte.

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Wagen fahren | jede Figur | keiner | Wagen rückt 4″ (10 cm) auf der Straße, höchstens einmal je Runde und Team |
| Medizinladung nehmen | Spezialist | WIP | Figur trägt sie |
| Ladung an der Wasserstation übergeben | Träger | keiner | P2 erfüllt |
| Funkmast reparieren | Spezialist | WIP | Mast funktioniert |
| Siedlern Wasser geben | jede Figur | keiner | Siedlergruppe versorgt |

- **P1:** Am Ende von Runde 3 kontrolliert dein Team mindestens zwei Wagen. Die Zielzone entfällt.
- **Ende Runde 1:** Die Straßenblockade endet, sobald eine Figur den Siedlern Wasser gegeben hat.
- **Ende Runde 2:** festlegen, **welcher** Wagen markiert wird (W6: 1–2 Wagen 1, 3–4 Wagen 2, 5–6 Wagen 3).
- **Zum Roman:** Dort fahren vier Wagen. Entweder angleichen oder einen Satz, warum das Spiel drei nimmt.

### Mission 2 — Die Zeremonie

**Probleme:** Das Yu-Jing-Dokument hat keinen Ort auf der Karte. „Zwischenfall“ ist nicht definiert. P2 ist ohne Schüsse automatisch erfüllt.

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Gästeliste sichern (Konsole) | Spezialist | WIP (Vorteile: Kenjiro, Denis, Claire) | P1 |
| Flagge hissen (ab Runde 2) | jede Figur | keiner | Flagge gehört deinem Team |
| Dokument nehmen (neuer Marker auf der Mittellinie) | jede Figur | keiner | S1 |
| Gast mitnehmen (CivEvac) | jede Figur | keiner | Gast folgt |

- **P2:** Dein Team kontrolliert am Ende von Runde 3 die Flagge, und kein Gast wurde durch deine Angriffe getroffen.
- **S1:** Wird das Dokument bis Ende Runde 2 von niemandem genommen, wird es vernichtet.
- **S2:** Zahl der Gäste festlegen (Vorschlag 4, je 2 pro Seite der Tribüne). Kein Alarm = S2 entfällt; deshalb in Runde 2 **immer** Alarm.
- **Verrat „Liste gefälscht“:** Es gibt keine Aktion zum Fälschen. Ergänzen oder streichen.
- **Zum Roman:** Dort ist es ein Hangar am Vormittag, hier ein Festplatz am Abend.

### Mission 3 — Das Veteranenlager

**Probleme:** Die „benannte Person“ ist nie benannt. Es gibt keine Veteranen-Marker. „Beides vollständig geht nicht“ (Briefing), die Punktetabelle erlaubt aber beides. Der Streit um Shohei und das Wasser, der Kern von Akt 3, kommt nicht vor.

**Vorschlag:** Die benannte Person ist **Shohei Iwata**, ein Marker auf seinem Feld. Damit haben Roman und Mission dasselbe Thema.

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Akte aus dem Container nehmen oder kopieren | Spezialist | WIP | P1 für das erste Team |
| Shohei mitnehmen | jede Figur | keiner | er folgt |
| Am Lagerfeuer zuhören | jede Figur | keiner | +3 beim Container (nur erstes Mal je Team) |
| Wasserstation / Lazarett reparieren | Spezialist | WIP | funktioniert wieder |

- **P2:** Shohei ist am Ende in deiner Aufstellungszone.
- **„Beides geht nicht“:** Wer die Akte trägt, kann Shohei nicht mitnehmen. Ein Team kann beides nur mit zwei Figuren versuchen. Sonst den Satz streichen.
- **Resilience:** Zu Beginn jeder Runde fällt abwechselnd Wasserstation oder Lazarett aus.
- **Reiko, Ende Runde 1 und 2:** Sie ist ein Marker, der 4″ auf Shohei zugeht. Erreicht sie ihn, ist er „als Verräter markiert“ und P2 entfällt.
- **Alternativ-Classified** „Reikos erfundener Verräter bekommt einen echten Namen“ ist nicht prüfbar: ersetzen.

### Mission 4 — Sandtrap

**Punkte neu:**

| Ziel | Punkte |
|---|---|
| P1: ein Ding vollständig gerettet | 3 |
| P2: Funkrelais (Hilferuf oder Beweis) | 3 |
| S1: ein zweites Ding gerettet | 2 |
| S2: Verletzte per CASEVAC zur Wasserstation | 2 |

Die Wasserstation ist dann die Bedingung für S2, kein eigenes Ziel.

**„Vollständig gerettet“ (heute offen):**

- **Drei Dinge** = drei Marker oder Gruppen auf der Mittellinie: Konvoi, Delegation, Siedler.
- Mitnehmen wie CivEvac, keine Probe.
- **Gerettet:** am Ende in deiner Aufstellungszone. „Durch die Schlucht“ und „zur Wasserstation“ entfallen, weil die Richtung eine Seite bevorzugt.

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Funkrelais | Spezialist | WIP (Vorteile: geteilte Information, Mission 3, Mei-Lin) | P2 |
| Gruppe mitnehmen | jede Figur | keiner | Gruppe folgt |
| Verletzte tragen | jede Figur | keiner | S2 an der Wasserstation |

- **Falle Runde 2:** „nicht der entbehrlichste“ ist nicht entscheidbar. Auswürfeln (W6: 1–2 Schlucht, 3–4 Brücke, 5–6 Siedlerweg) und als schwieriges oder unpassierbares Gelände festlegen.
- **Sturm:** Wirkung nennen, z. B. Sichtlinie höchstens 16″ (40 cm) ab Runde 2.
- **„Teilt eure Information über den dritten Plan“:** Es gibt keine Information zum Teilen. Vorschlag: Jedes Team zieht vorab eine Karte mit einem Plan.
- **Zum Roman:** Dort stecken Yu Jing, Kempeitai und Kestrel hinter den Plänen, dazu Silas Vane. Hier sind es Yu Jing, O-12 und ein Händler. Angleichen.

### Mission 5 — Die Namensliste

**Probleme:** „Drei Namen aus früheren Missionen“ ist für Einzelspiel unmöglich. „Für jeden fehlenden ein Punkt weniger“ sagt nicht, wie ein Name auf die Liste kommt.

| Was | Wer | Wurf | Ergebnis |
|---|---|---|---|
| Liste sichern und veröffentlichen (Tafel) | Spezialist | WIP (Vorteile: Gästeliste M2, Zeugen M4, Papierbuch, Pinsel) | P1 |
| Namen holen: Figur spricht einen Namensmarker an | jede Figur | keiner | Figur trägt den Namen |
| Namen eintragen | Träger, an der Tafel | keiner | 1 Punkt für P2, höchstens 3 |
| Wasserstation / Lazarett reparieren | Spezialist | WIP | funktioniert |

- **Namensmarker:** 6 Stück auf der Mittellinie, für jede Seite erreichbar. Kampagne: Gerettete Namen aus früheren Missionen geben +3 bei der Tafel.
- **S1:** festlegen, dass Siedler nicht wegbewegt werden, außer nach einem Angriff in ihrer Nähe.
- **Kaiserhof-Streichung:** Wirkung nennen, z. B. JSA wählt: Streichung annehmen (ein Name weg, +3 beim nächsten Wurf) oder ablehnen (Ruf Kaiserhof sinkt).
- **Audit, „Claire ungeklärt-Name“:** Spielwirkung nennen oder als Stimmungstext kennzeichnen.

---

## F. Abgleich mit Roman und Listen

- **Shohei (entschieden, Rinaldo 29.12.2026): stirbt in Akt 4.** In Mission 1 bis 4 bleibt er. In **Mission 5 ersetzt ihn Akiko Iwata** mit demselben Profil, damit die Liste gleich bleibt. Ändern in: Missionsbuch (Teams und Spezialisten von Mission 5) und `slot-zuordnung.json`.
- In den Listen (`charakter-sheets/slot-zuordnung.json`, Band 2) heißt eine Figur **Sota Nakamura**. Im Roman ist Sota der tote Funker, dessen Namen Reiko ausspricht. Umbenennen.
- **Ren Takahashi** (Liste, Mission 4) vergrößert die Ren-Verwechslung aus dem Roman. Umbenennen.

## Abnahme

- [ ] Jede Mission: genau 6 Primär-, 4 Sekundär-, 1 Classified-Punkt
- [ ] Kein Ziel und kein Classified ist ohne Handlung erfüllt
- [ ] Jedes Ziel hat wer, Aktion, Wurf, wann erfüllt
- [ ] Kein Ziel liegt in oder knapp vor einer Aufstellungszone; Text und SVG stimmen überein
- [ ] `missionsbuch-band2/svg/` liegt im Repository, PDF und HTML neu gebaut und angesehen
- [ ] Testspiel Mission 1 mit einem Anfänger
