# Konzept A5-Charakter-Spielkarten für Anfänger

Stand: 2026-12-29. Nur Konzept, keine Umsetzung ohne Freigabe.

## Ziel
Anfänger nimmt einen Satz A5-Karten, versteht in einer Minute: Wer ist das, was kann er, wie spiele ich ihn. Kein Regelbuch, kein Army Builder nötig für den Einstieg.

## Umfang — nur Figuren aus den Missionslisten
Entscheidung Rinaldo 2026-12-29: **Nur die Figuren, die in den Listen der Missionen vorkommen.** Keine Karten für die übrigen Charakterbuch-Figuren (Hierarchie, Familie, Zivilisten ohne Listenplatz).

Ermittelt aus `charakter-sheets/slot-zuordnung.json` (60 Listen = 3 Bände × 5 Missionen × 2 Teams × 150/300 Punkte, 693 Listenplätze):

- **132 verschiedene Figuren** kommen in den Missionslisten vor — das sind die 132 Figuren des Kartensatzes, jede Figur ein Kartensatz aus einer oder mehreren Karten, wiederverwendbar in jeder Mission, in der sie steht.
- Je Band verschieden: Band 1 **68**, Band 2 **52**, Band 3 **48** (Mara, Denis, Lina und einige Verstärkungen kommen in mehreren Bänden vor, deshalb 68 + 52 + 48 > 132).
- Die restlichen 38 der 170 Charakterbuch-Figuren bekommen **keine** Spielkarte.

## Pakete je Mission
Anfänger druckt nur das Paket seiner Mission (beide Teams, 150er- und 300er-Liste zusammen). Die 150er-Liste ist nicht einfach ein Teil der 300er — sie enthält zum Teil andere Figuren, deshalb ist das Missionspaket größer als 30:

| Paket | Karten (beide Teams, 150 + 300) |
|---|---|
| Band 1 Mission 1–5 | 37 / 37 / 36 / 34 / 37 |
| Band 2 Mission 1–5 | 35 / 36 / 36 / 35 / 36 |
| Band 3 Mission 1–5 | 33 / 35 / 34 / 34 / 34 |

- Dazu je Band ein Band-Paket (68 / 52 / 48 Karten, jede Figur einmal) und ein Gesamt-Paket mit allen 132.
- Wer mehrere Missionen spielt, druckt das Band-Paket einmal und legt je Mission die Karten aus; Missionspakete sind nur für den schnellen Einstieg.

## Karte A5 (148 × 210 mm, Hochformat)
### Vorderseite
- Großes Hochformat-Bild (Referenzbild, kein Text/Logo im Bild)
- Name groß, Rolle in einem Satz („Mara Voss — Leutnantin, führt das Team“)
- Fraktion/Team in Fraktionsfarbe, Band/Mission
- Drei Stichworte: Stärke / Schwäche / Preis (Mensch, kein Profil)
- QR-Code: Link zum vollen Sheet (`charaktere.html#figur-N`) und zur Army-Liste der Mission

### Rückseite — einfach spielen
- **Oben: Aktivierung als Knöpfe/Entscheidungsbaum** (siehe Abschnitt „Aktivierung“ unten) — das ist die wichtigste Information, Werte erst darunter.
- **In einem Satz spielen:** „Bleib in Deckung, schieß nur mit Vorteil, schütz Denis.“
- **Echte Werte + Anfänger-Erklärung:** Profilwerte aus den Army-Daten (MOV, CC, BS, PH, WIP, ARM, BTS, VITA, S), Punkte/SWC und Waffenwerte stehen auf der Karte, jeder Wert mit einem Satz für Dummies daneben (siehe Abschnitt „Echte Werte“). Stufen schwach/mittel/stark nur noch als Zusatz-Einordnung, nie statt der echten Zahl.
- **Fähigkeiten:** max. 3, je ein Satz für Dummies („Hacker: kann Konsolen öffnen, Zielzahl senken“)
- **Waffe:** Name, Bild, PS, B (Würfel), Munition, Rettungswurf und Reichweitenbänder mit Modifikatoren (siehe „Echte Werte“), dazu „wann gut“ in einem Satz
- **Am Tisch:** Was er in der Mission tut (Ziel öffnen, Zivilisten retten, decken)
- **Merksatz:** eine Zeile Figur („Kein Tod ohne Namen.“)
- Kleine Felder zum Abhaken: verletzt / bewusstlos / tot, Munition/Extra

## Aktivierung — „Was kann ich jetzt tun?“ (Entscheidung Rinaldo 2026-12-29)
Die Karten dienen dem Spiel. Ein neuer Spieler muss beim Aktivieren einer Figur sofort sehen: **Bin ich dran? Habe ich einen Befehl? Aus welchen Möglichkeiten wähle ich jetzt?** Nicht Werte zuerst, sondern die Entscheidung. Darstellung als große Knöpfe/Entscheidungsbaum auf der Karte, nicht als Regeltext.

### Grundaufbau jeder Karte
- **Oben immer sichtbar (Vorderseite unten als Streifen, Rückseite oben groß):**
  `AKTIVIEREN → Befehl ausgeben → 1. Aktion wählen → sieht dich ein Feind? Er reagiert (ARO) → 2. Aktion wählen`
- **Zwei klar getrennte Bereiche, Farbe + Wort (nie Farbe allein):**
  - **DEIN ZUG** (Fraktionsfarbe): Du gibst einen Befehl aus dem Befehlspool aus und wählst **zwei kurze Aktionen** — oder **eine lange Aktion** für den ganzen Befehl.
  - **GEGNERZUG — REAKTION (ARO)** (rot markiert): Handelt ein Feind in Sichtlinie oder Kontrollzone, wählst du **genau eine** Reaktion: Zurückschießen / Ausweichen / Nichts tun. Kein Befehl nötig.
- **Knöpfe statt Liste:** Jede mögliche Aktion ist ein großes Feld mit Verb + einem Satz „wann gut“ + Risiko. Nur Aktionen, die **diese** Figur kann — was sie nicht kann, steht nicht auf der Karte (kein ausgegrauter Regelkatalog). Universal-Aktionen (Bewegen, Schießen, Ausweichen, Entdecken, Klettern/Springen, in Deckung) kommen aus der Vorlage; figurenspezifische Aktionen (Hacken, Heilen, Tarnen, Lieutenant-Befehl …) stehen als eigene Knöpfe aus der Charakter-.md.
- **Empfohlene erste Aktivierungen** je Figur, 2–3 fertige Kombinationen („Bewegen + Schießen“, „Bewegen + Bewegen“, „Schießen + Schießen“), damit Anfänger nicht vor leerer Auswahl steht.
- **Warnzeile:** der eine Fehler, der diese Figur tötet („Mara offen stehen lassen = Loss of Lieutenant“).
- **Zustand am Tisch:** Abhak-/Markierfelder Befehl ausgegeben, in Deckung, niedergeworfen, Feuerunterstützung, verletzt/bewusstlos — direkt bei den Knöpfen, nicht versteckt unten.
- HTML-Fassung: Knöpfe antippen führt durch den Baum (1. Aktion → ARO-Hinweis → 2. Aktion), Druckfassung zeigt denselben Baum statisch. Inhalt identisch, Quelle bleibt die Charakter-.md.

### Beispiel Mara Voss (Lieutenant, ORC)
**DEIN ZUG — Befehl ausgeben, dann zwei kurze Aktionen wählen:**
- [ BEWEGEN ] In Deckung oder Schussposition. Gut: Ziel sehen, selbst nicht offen stehen.
- [ SCHIESSEN ] Gewehr, mittel bis weit. Gut: Feind in Sicht, du in Deckung.
- [ ENTDECKEN ] Getarnten Feind aufspüren. Gut: Marker bewegt sich, du vermutest Shasvastii.
- [ KLETTERN / SPRINGEN ] Position wechseln. Gut: Dach, Mauer, Abkürzung.
- [ IN DECKUNG GEHEN ] Niederwerfen/Deckung verbessern. Gut: Feind hat Sichtlinie auf dich.
- Lange Aktion statt zweier kurzer: [ FEUERUNTERSTÜTZUNG ] Bereich sperren, Feinde müssen durch dein Feuer.
- **Extra, nur Mara:** [ LIEUTENANT-BEFEHL ] Ein eigener Befehl nur für sie, zusätzlich zum Pool — aber ab dann weiß der Gegner: Das ist der Lieutenant.
- Empfohlen: Bewegen + Schießen · Bewegen + Bewegen (Position) · Entdecken + Schießen.
- Spezialist: **nein** — kein Knopf „Ziel öffnen“; dafür Denis decken, während er hackt.

**GEGNERZUG — Feind handelt in deiner Sichtlinie/Kontrollzone, eine Reaktion:**
- [ ZURÜCKSCHIESSEN ] wenn du in Deckung bist und die Entfernung passt.
- [ AUSWEICHEN ] wenn du offen stehst oder der Feind besser steht.
- [ NICHTS TUN ] wenn Reagieren dich verraten oder schlechter stellen würde.
- Warnung: Fällt Mara, „Loss of Lieutenant“ — Team eine Runde fast nur Reaktionen. Mara schützen.

### Datenfelder dafür in der Charakter-.md
Zusätzlich zu den Feldern unten, je Figur nur ihre eigenen Knöpfe:
- `- Aktionen eigener Zug: Bewegen; Schießen (Gewehr, mittel/weit); Entdecken; …` (Universal-Aktionen darf die Vorlage ergänzen, figurenspezifische stehen hier)
- `- Lange Aktion: …` (oder `keine`)
- `- Reaktion (ARO): Zurückschießen; Ausweichen; Nichts tun` + figurenspezifische Reaktion falls vorhanden
- `- Befehl: normal / Lieutenant-Befehl extra / erzeugt keinen Befehl` (wer Befehle in den Pool gibt, steht auf der Karte)
- `- Empfohlen: Bewegen + Schießen; …` (2–3 Kombinationen)
- `- Warnung: …` (der eine tödliche Fehler)

## Echte Werte auf der Karte (Entscheidung Rinaldo 2026-12-29)
Anfänger soll nicht zwischen Karte und Army-App wechseln müssen: Die echten Werte stehen auf der Karte, aber jeder Wert wird sofort erklärt. Eigenes Layout, keine Kopie der App-Ansicht; Zahlen aus den lokalen Army-Daten (`quellen/army/`, nicht ins Git), Stand/Version auf der Karte vermerkt, QR zur Army-Liste zum Nachprüfen, weil sich Werte mit Updates ändern können.

### Profilzeile Karte 1/2 Vorderseite
Eine große Tabelle, Abkürzung + Zahl + Erklärung in einem Satz, zum Beispiel Mara (Fusilier Lieutenant, 10 Punkte, 0 SWC):

| Wert | Mara | Heißt für dich |
|---|---|---|
| MOV | 10-10 | Bewegen: 1. Aktion bis 10 cm, 2. Aktion noch einmal bis 10 cm |
| CC | 13 | Nahkampf: W20 ≤ 13 trifft im direkten Kontakt |
| BS | 12 | Schießen: W20 ≤ 12 trifft, Modifikatoren kommen dazu |
| PH | 10 | Ausweichen/Klettern/Springen: W20 ≤ 10 schafft es |
| WIP | 12 | Entdecken und Spezialisten-Würfe: W20 ≤ 12 |
| ARM | 1 | Rüstung gegen normale Treffer: +1 auf den Rettungswurf |
| BTS | 0 | Schutz gegen Spezialmunition/Hacken: hier kein Bonus |
| VITA | 1 | Eine Wunde, dann bewusstlos |
| S | 2 | Größe/Silhouette: so groß ist sie für Sicht und Deckung |
| Punkte / SWC | 10 / 0 | Kosten in der Liste; SWC ist das knappe Sonderwaffen-Budget |

- Dazu Einheitentyp und Rolle in Worten (z. B. „Line Troops, leichte Infanterie LI, Lieutenant“), Befehlstyp (regulär/irregulär, erzeugt Befehl ja/nein) und Spezialist ja/nein.
- Merksatz über der Tabelle: **„Fast immer W20 ≤ Wert, Modifikatoren verändern den Wert.“** Ein Rechenbeispiel je Karte: „BS 12, Ziel in Deckung −3, Reichweite +3 → trifft bei ≤ 12.“
- AVA (wie oft in einer Liste erlaubt) nur klein im Kopf, weil Listenbau, nicht Spielzug.

### Icon je Eigenschaft (Entscheidung Rinaldo 2026-12-29)
Jede Eigenschaft bekommt ein eigenes, einfaches, einfarbiges Icon. Es steht in der Profil-Tabelle immer als **erste Spalte**, danach Abkürzung, Zahl und Erklärung. Anfänger erkennt die Eigenschaft auf einen Blick an **Farbe und Form zugleich** — nie Farbe allein, damit die Karte auch schwarz-weiß und bei Farbsehschwäche funktioniert. Ein zentrales Icon-Set für alle 132 Figuren (nicht je Figur neu zeichnen), eigenes Design, keine offiziellen Symbole. Ablage `bilder/icons/icon-<eigenschaft>.svg`, in HTML mit Alternativtext („MOV Bewegen“), im PDF gleich groß (ca. 7 mm) in der ersten Spalte.

| Icon | Eigenschaft | Farbe | Form | Heißt für dich |
|---|---|---|---|---|
| Doppelpfeil » | MOV | Grün | zwei Winkel nach rechts | Bewegen: 1. Aktion bis erster Wert, 2. Aktion bis zweiter Wert (cm) |
| Gekreuzte Klingen | CC | Dunkelrot | zwei gekreuzte Schwerter | Nahkampf: W20 ≤ CC trifft im direkten Kontakt |
| Fadenkreuz | BS | Orange | Kreis mit Kreuz und Punkt | Schießen: W20 ≤ BS trifft, Modifikatoren kommen dazu |
| Sprungpfeil | PH | Violett | Zickzack-Pfeil nach oben | Ausweichen, Klettern, Springen: W20 ≤ PH schafft es |
| Auge | WIP | Cyan | Auge mit Pupille | Entdecken und Spezialisten-Würfe: W20 ≤ WIP |
| Schild | ARM | Blau | gefüllter Schild | Rüstung gegen normale Treffer: +ARM auf den Rettungswurf |
| Sechseck mit Blitz | BTS | Magenta | Hexagon mit Blitz | Schutz gegen Spezialmunition/Hacken: +BTS auf den Rettungswurf |
| Herz | VITA | Rosarot | Herz | So viele Wunden hält die Figur aus, dann bewusstlos |
| Figur mit Höhenpfeil | S | Bernstein | Silhouette mit Doppelpfeil | Größe/Silhouette: so groß ist sie für Sicht und Deckung |

- Reihenfolge der Tabelle immer gleich: Icon | Abkürzung | Zahl | Erklärung — so findet der Spieler denselben Wert auf jeder Karte an derselben Stelle.
- Icon, Abkürzung und Erklärung stehen auch im sichtbaren Profil-Abschnitt „Spielkarte“ (HTML/PDF Charakterbuch), aus derselben Quelle; die Zahlen kommen aus der Charakter-.md, die Icons aus dem zentralen Set.
- Prüfung: jede der neun Eigenschaften mit Icon, keine zwei Icons mit gleicher Form oder gleicher Farbe, bei 7 mm Druckgröße und in Graustufen noch unterscheidbar.


### Icon je Aktion (Entscheidung Rinaldo 2026-12-29)
Jede Aktion bekommt wie jede Eigenschaft ein eigenes, einfaches, einfarbiges Icon. Es steht **vor dem Verb auf jedem Knopf** (HTML und PDF), groß genug zum Erkennen (HTML ca. 34 px, PDF ca. 8 mm), mit Alternativtext. Anfänger erkennt die Auswahl an **Farbe und Form zugleich**, nie Farbe allein; Wort und Satz „wann gut“ bleiben immer daneben. Zentrales Set für alle 132 Figuren, eigenes Design, keine offiziellen Symbole, Ablage `bilder/icons/aktion-<aktion>.svg`. Universal-Aktionen kommen aus der Vorlage, figurenspezifische Aktionen (Hacken, Heilen, Tarnen …) bekommen beim ersten Auftreten ein eigenes Icon ins zentrale Set, nicht je Figur neu.

| Icon | Aktion | Farbe | Form |
|---|---|---|---|
| Fußspuren | Bewegen | Grün | zwei versetzte Fußabdrücke |
| Fadenkreuz | Schießen | Orange | Kreis mit Kreuz und Punkt (wie BS) |
| Auge | Entdecken | Cyan | Auge mit Pupille (wie WIP) |
| Leiter | Klettern / Springen | Violett | Leiter mit drei Sprossen |
| Mauer | In Deckung | Blau | Zinnenmauer |
| Feuerfächer | Feuerunterstützung (lang) | Rot | drei Strahlen aus einem Punkt |
| Stern | Lieutenant-Befehl | Gelb | gefüllter Stern |
| Haken im Kreis | Empfohlen | Gelb | Kreis mit Haken |
| Rückpfeil | Zurückschießen (ARO) | Hellrot | gebogener Pfeil zurück |
| Ausweichpfeil | Ausweichen (ARO) | Magenta | Bogenpfeil nach oben |
| Verbotskreis | Nichts tun (ARO) | Grau | Kreis mit Schrägstrich |
| Befehlskreis | Befehl ausgeben | Hellblau | Kreis mit Dreieck |

- Dein-Zug-Knöpfe, Lieutenant-/Sonderbefehl, Empfohlen und alle ARO-Reaktionen tragen ihr Icon; dieselbe Aktion hat auf jeder Karte, in HTML, PDF und im Profil-Abschnitt „Spielkarte“ dasselbe Icon.
- ARO-Icons stehen auf rotem Grund, Dein-Zug-Icons auf Fraktionsfarbe; Iconfarben so wählen, dass sie auf beiden Gründen und in Graustufen unterscheidbar bleiben (Form trägt die Unterscheidung, Farbe hilft).
- Prüfung: jede Aktion/Reaktion mit Icon, keine zwei Aktionen mit gleicher Form, bei 8 mm Druckgröße erkennbar, Alternativtext je Icon in HTML.

### Waffenwerte Karte 2/2
Je Waffe ein Block mit Bild und eigener Mini-Tabelle, kein Fließtext:
- **PS** (Überlebenschance): kleiner = gefährlicher. Rettungswurf des Ziels: W20 ≤ PS + ARM/BTS (+3 in Deckung). Beispiel Combi Rifle PS 7 gegen ARM 1: Ziel rettet bei ≤ 8, in Deckung ≤ 11.
- **B** (Burst): so viele Würfel im eigenen Zug; in der ARO meist nur 1.
- **Munition** in Worten (N = normal; AP, Shock usw. je ein Satz, was sie tut).
- **Rettung:** wogegen das Ziel würfelt (ARM/BTS/PH) und wie oft.
- **Reichweitenbänder als Farbzeile** mit cm und Modifikator, Farbe + Zahl (nie Farbe allein): grün +3 gut, blau 0 normal, gelb −3 schwer, rot −6 sehr schwer, grau = geht nicht. Bänder wie in den Daten: bis 20 / 40 / 60 / 80 / 100 / 120 / 240 cm.
- Beispiel Mara: Combi Rifle PS 7, B 3, N, ARM×1, +3/+3/−3/−3/−6/−6/—; Pistole PS 9, B 2, N, ARM×1, +3/0/−6/—; Nahkampfwaffe PS 8, B 1, N, ARM×1, nur Kontakt; Entdecken als eigene Zeile mit WIP-Bändern +3/0/0/0/−3/−3/−6; Feuerunterstützung als lange Aktion mit eigenen Bändern.
- Traits/Fähigkeiten je Waffe in einem Satz für Dummies („Suppressive Fire: Bereich sperren, Feind muss durch dein Feuer“), nicht nur der englische Name.

### Datenfelder dafür in der Charakter-.md
- `- Profil: MOV 10-10, CC 13, BS 12, PH 10, WIP 12, ARM 1, BTS 0, VITA 1, S 2` plus `- Einheit: Fusilier (Lieutenant), Line Troops, LI`, `- Kosten: 10 Punkte, 0 SWC`, `- Befehl: regulär, Lieutenant-Befehl extra`
- `- Waffe Combi Rifle: PS 7, B 3, Munition N, Rettung ARM×1, Bänder +3/+3/−3/−3/−6/−6/—, Trait Suppressive Fire — …` je Waffe eine Zeile, Reihenfolge wie auf der Karte
- `- Werte-Stand: Army-Daten <Datum/Version>, Liste <Band/Mission>` damit veraltete Karten erkennbar sind; bei Army-Update Werte neu aus den Daten erzeugen und Karten-PDF neu bauen, nie von Hand in der PDF korrigieren
- Prüfung: jede Zahl gegen Army-Daten/Liste abgeglichen, jede Waffe der Liste mit Werten und Bild, kein Wert ohne Erklärung, Farbzeile auch schwarz-weiß lesbar (Zahl steht drin)

## Bilder: Ausweisbild und Waffenbilder (Entscheidung Rinaldo 2026-12-29)
- **Eigenes quadratisches Ausweisbild je spielbarer Figur**, nur für die Spielkarte: Kopf/Schultern, Blick in die Kamera, ruhiger Hintergrund, wie ein Dienstausweis-Foto. Es kommt in den Abschnitt „Spielen“ der Charakterkarte (Profil-Abschnitt „Spielkarte“ in HTML/PDF) und auf die A5-Karte — zusätzlich zu Referenz-/Stimmungs-/Freizeitbild, ersetzt keines davon. Erzeugt aus dem Prompt-Profil/Referenzbild der Figur, damit dieselbe Person erkennbar bleibt; kein Text, kein Logo im Bild.
- **Quadratisches Bild je Waffe**, die die Figur in ihrer Missionsliste trägt: Waffe allein, diagonal, ruhiger Hintergrund, kein Text/Logo, eigenes Design (keine offiziellen Artworks). Waffenbilder werden **je Waffentyp einmal** erzeugt und von allen Figuren mit dieser Waffe wiederverwendet (z. B. Combi Rifle), nicht je Figur neu — sonst widersprechen sich dieselben Waffen auf verschiedenen Karten. Auf der Karte steht jedes Waffenbild neben Name und Reichweite (nah/mittel/weit) als eigener Knopf/Block, damit Anfänger sieht, womit er schießt.
- Welche Waffen eine Figur hat, steht in der Charakter-.md im Spielkarte-Abschnitt (`- Waffen: Combi Rifle (mittel/weit); Pistole (nah); Nahkampfwaffe (nah)`), abgeglichen mit der Missionsliste; Bildpfade ebenso (`- Ausweisbild: …`, `- Waffenbilder: …`). Einzige Quelle bleibt die Charakter-.md; Profil, Karten-PDF und HTML zeigen dieselben Bilder.
- Ablage: Ausweisbilder bei den Figurenbildern (`bilder/ausweis/<figur>.webp`), Waffenbilder zentral (`bilder/waffen/<waffe>.webp`), quadratisch, WebP für HTML, für Druck-PDF ausreichend groß (mind. 800 × 800).
- Prüfung: 132/132 Ausweisbilder vorhanden, jede in den Listen vorkommende Waffe hat genau ein Bild, keine Karte zeigt eine Waffe ohne Bild oder ein Bild ohne Waffe in der Liste.

## Mehrere A5-Karten je Figur (Entscheidung Rinaldo 2026-12-29)
Es dürfen **mehrere A5-Karten je Figur** werden, damit alle Informationen für einen Anfänger groß und lesbar draufpassen. Lieber zwei klare Karten als eine überfüllte: Schrift und Knöpfe werden nicht verkleinert, um alles auf eine Karte zu pressen.

### Standard-Aufteilung
- **Karte 1/2 — Wer sie ist + Aktivierung:** Vorderseite Ausweisbild, Name, Rolle, Fraktion, Spielsatz, Stärke/Schwäche/Preis, echte Profilwerte mit Erklärung und QR. Rückseite „Was kann ich jetzt tun?“ mit Dein Zug, Befehl, zwei kurze oder eine lange Aktion, empfohlene Kombinationen und Warnung.
- **Karte 2/2 — Waffen + Ausrüstung + Reaktion:** Vorderseite jede Waffe aus der Liste mit quadratischem Bild, Name, Reichweite und „wann gut“. Rückseite Ausrüstung/Fähigkeiten in einfachen Sätzen, Gegnerzug/ARO, Spezialist ja/nein und Abhak-Felder für Zustand.
- **Einfache Figuren:** eine Karte genügt, dann ohne Nummerierung beziehungsweise `1/1`.
- **Komplexe Figuren:** dritte Karte erlaubt, zum Beispiel `3/3` für viele Waffen, Hacken/Heilen, Tarnung, Drohnen oder Sonderregeln. Keine Figur bekommt eine Zusatzkarte nur für Hintergrundtext.
- Aktivierung wird nicht mitten im Entscheidungsbaum auf zwei Karten zerrissen: Dein Zug bleibt zusammen auf Karte 1; ARO steht vollständig auf der letzten Karte.

### Nummerierung und Zusammengehörigkeit
- Jede Karte trägt groß **Name + Kartennummer**, zum Beispiel `Mara Voss · Karte 1/2` und `Mara Voss · Karte 2/2`, dazu kleines Ausweisbild und gleiche Fraktionsfarbe/Farbkante auf allen Karten der Figur.
- Auf Karte 1 steht `Weiter: Waffen und Ausrüstung auf Karte 2/2`; auf Karte 2 steht `Aktivierung auf Karte 1/2`. So findet ein Anfänger die andere Karte, ohne zu suchen.
- QR zum Charakterprofil auf Karte 1; weitere Karten tragen denselben kurzen Profil-Code/Link als Text, damit ein einzelner gefundener Teil zuordenbar bleibt.
- Pakete zählen künftig **Figuren und physische Karten getrennt** (zum Beispiel 37 Figuren, 74 Karten). Druck-PDF sortiert alle Karten einer Figur direkt hintereinander, Vorder-/Rückseiten paarweise; A4-2er legt nicht zwei Figuren so zusammen, dass ihre Kartensätze auseinandergerissen werden.
- HTML zeigt denselben Satz als nummerierte Karten untereinander mit Sprunglinks `Karte 1/2` / `Karte 2/2`; Inhalt und Reihenfolge wie Druck.
- In der Charakter-.md bleibt ein einziger Abschnitt `### Spielkarte (A5)` die Quelle; daraus wird die Kartenanzahl erzeugt. Prüfung: Nummerierung lückenlos `1/n` bis `n/n`, jede Waffe/Ausrüstung genau einmal, keine Aktivierungs-Aktion doppelt oder fehlend.

## Druckbares PDF
- A5 einzeln (Druckerei/Kopierer) und 2× A5 auf A4 mit Schnittmarken (Zuhause)
- Vorder-/Rückseite je Karte paarweise, alle Karten einer Figur hintereinander, Duplex-Anleitung eine Zeile
- Auswahl-PDFs: je Mission (Pakete oben), je Band (68 / 52 / 48), alle 132
- Schwarz-Weiß-tauglich, Fraktionsfarbe nur Schrift/Linie wie Buchlayout
- Papier-Empfehlung: 250–300 g, oder laminiert

## Datenquelle — Zusatzinfos in den Charakter-.md
Entscheidung Rinaldo 2026-12-29: **Alle zusätzlichen Informationen für die Spielkarten werden bei den Charakter-.md-Dateien angehängt**, für die 132 spielbaren Figuren. Keine zweite Datenhaltung nur für Karten — die Charakter-.md ist die eine Quelle, Karten werden daraus erzeugt.

- Ort: je Figur ein eigener Unterabschnitt **`### Spielkarte (A5)`** am Ende ihres Abschnitts in `charakterbuch/CHARAKTERBUCH.md` (dort stehen alle 170 Figuren als `## N. Name`). Nur die 132 Listenfiguren bekommen den Unterabschnitt, die übrigen 38 nicht — so ist an der Datei selbst ablesbar, wer spielbar ist.
- Feste Felder, immer gleiche Reihenfolge und Schreibweise, damit das Bau-Programm sie sicher auslesen kann:
  - `- Spielsatz: …` („In einem Satz spielen“)
  - `- Stärke: … / Schwäche: … / Preis: …` (Vorderseite, drei Stichworte)
  - `- Werte: Bewegung …, Schießen …, Nahkampf …, Rüstung …` (Stufen schwach/mittel/stark), `- Spezialist: ja/nein, wofür`
  - `- Fähigkeit 1: Name — ein Satz für Dummies` (max. 3, Fähigkeit 2/3 nur wenn vorhanden)
  - `- Waffe: Name, Reichweite nah/mittel/weit`
  - `- Am Tisch: …` (was die Figur in der Mission tut)
  - `- Merksatz: …`
  - Aktivierungs-Felder: `- Aktionen eigener Zug: …`, `- Lange Aktion: …`, `- Reaktion (ARO): …`, `- Befehl: …`, `- Empfohlen: …`, `- Warnung: …` (siehe Abschnitt „Aktivierung“)
- Abhak-Felder (verletzt/bewusstlos/tot, Munition/Extra) stehen nicht in der .md, sie sind auf jeder Karte gleich und kommen aus der Karten-Vorlage.
- Bild, Name, Rolle, Fraktion, QR-Ziel kommen wie bisher aus Sheet/Liste (`charakter-sheets/slot-zuordnung.json` sagt, welche Figur in welcher Liste steht, daraus auch die Missionspakete).
- Prüfung vor dem Bau: Zählskript — genau 132 Figuren mit `### Spielkarte (A5)`, alle Pflichtfelder gefüllt, max. 3 Fähigkeiten; fehlende/leere Felder als Liste melden statt Karten mit Lücken zu bauen.
- Korrektur an einer Karte heißt immer Korrektur in der Charakter-.md, dann neu erzeugen — nie nur in der PDF/HTML ändern.
- Programm ins Repository, PDF/HTML aus denselben Daten wie Charakterbuch.

## Sichtbar beim Charakter — einzige Quelle
Entscheidung Rinaldo 2026-12-29: **Die Spielkarten-Infos sind auch beim Charakter sichtbar, als einzige Quelle. Das Karten-PDF wird aus dieser Quelle erstellt.**

- Der Unterabschnitt `### Spielkarte (A5)` ist kein versteckter Bau-Datensatz: Er erscheint als eigener, aufklappbarer Abschnitt **„Spielkarte“** direkt im Charakterprofil — in der Charakter-HTML (`charaktere.html#figur-N`) und im Charakterbuch-PDF, bei genau den 132 spielbaren Figuren. Die übrigen 38 haben keinen solchen Abschnitt.
- Sichtbar heißt derselbe Inhalt wie auf der Karte: Spielsatz, Stärke/Schwäche/Preis, Werte, Spezialist, Fähigkeiten, Waffe, Am Tisch, Merksatz. Leser sieht am Profil, wie die Figur gespielt wird, ohne erst die Karte zu drucken; QR auf der Karte führt genau zu diesem Abschnitt.
- **Einzige Quelle:** `charakterbuch/CHARAKTERBUCH.md` mit dem `### Spielkarte (A5)`-Unterabschnitt. Daraus werden erzeugt: (1) Abschnitt „Spielkarte“ in Charakter-HTML und Charakterbuch-PDF, (2) A5-Karten-PDF (einzeln, A4-2er, Pakete je Mission/Band/alle 132), (3) Karten-Ansicht/Download in der HTML je Mission. Keine zweite Fassung der Werte/Texte in Karten-Vorlage, HTML oder PDF pflegen.
- Abhak-Felder bleiben reine Karten-Vorlage (auf jeder Karte gleich, kein Figuren-Inhalt), sie stehen nicht im Profil.
- Änderung an Werten/Fähigkeiten/Spielsatz immer nur in der Charakter-.md; danach Charakter-HTML, Charakterbuch-PDF und Karten-PDF neu erzeugen, damit alle drei denselben Stand zeigen. Vor dem Bau Prüfung 132/132 wie oben; weicht ein erzeugtes PDF/HTML von der .md ab, gilt die .md und wird neu gebaut, nie umgekehrt korrigiert.

## Aufgabenliste
- AK-01 Umfang: erledigt — nur 132 Listenfiguren, Pakete je Mission (Rinaldo 2026-12-29)
- AK-02 Echte Werte: Profilzeile MOV/CC/BS/PH/WIP/ARM/BTS/VITA/S + Punkte/SWC auf Karte 1, Waffen PS/B/Munition/Rettung/Reichweitenbänder auf Karte 2, jeder Wert erklärt, Mara-Probe als Muster
- AK-03 Musterkarten Mara + eine Shasvastii + eine Verstärkungsfigur bauen, Sichtprüfung
- AK-04 Zusatzinfos je der 132 Figuren als `### Spielkarte (A5)` in `charakterbuch/CHARAKTERBUCH.md` anhängen (Spielsatz, Stärke/Schwäche/Preis, Werte, Spezialist, max. 3 Fähigkeiten, Waffe, Am Tisch, Merksatz) + Zähl-/Vollständigkeitsprüfung 132/132
- AK-05 QR Sheet/Liste je Karte erzeugen und scan-prüfen
- AK-06 Abschnitt „Spielkarte“ sichtbar im Charakterprofil: Charakter-HTML + Charakterbuch-PDF, nur 132 Spielbare, direkt aus `### Spielkarte (A5)` erzeugt
- AK-07 Karten-PDF aus derselben Quelle: A5 + A4-2er mit Schnittmarken, Auswahl je Mission/Band/alle 132; HTML: Karten zum Ansehen/Herunterladen je Mission
- AK-08 Druckprobe, Lesbarkeit Handy/PC, dann alle 132 erzeugen
- AK-09 Aktivierung als Knöpfe/Entscheidungsbaum: Vorlage DEIN ZUG (Befehl → zwei kurze oder eine lange Aktion) / GEGNERZUG ARO (eine Reaktion), Universal-Aktionen aus Vorlage, figurenspezifische Knöpfe aus Charakter-.md; Mara-Probe damit neu bauen und Sichtprüfung, ob ein Anfänger ohne Erklärung losspielen kann
- AK-10 Aktivierungs-Felder (Aktionen, Lange Aktion, ARO, Befehl, Empfohlen, Warnung) je der 132 Figuren in die Charakter-.md, Prüfung 132/132
- AK-11 Quadratisches Ausweisbild je der 132 Figuren erzeugen (aus Prompt-Profil/Referenzbild), in Abschnitt „Spielen“ der Charakterkarte und auf A5-Karte, Pfad in Charakter-.md, Prüfung 132/132
- AK-12 Waffen je Figur aus Missionsliste in Charakter-.md (`- Waffen: …`), quadratisches Bild je Waffentyp einmal zentral erzeugen und wiederverwenden, auf Karte neben Name/Reichweite, Prüfung jede Listenwaffe hat ein Bild
- AK-13 Mehrkarten-Satz je Figur: Standard 1/2 Identität/Aktivierung + 2/2 Waffen/Ausrüstung/ARO, einfache Figuren 1/1, komplexe 3/3; Name/Nummer/Ausweisbild/Farbkante auf jeder Karte, Pakete zählen Figuren und Karten getrennt, Prüfung Nummerierung lückenlos

- AK-14 Werte aus Army-Daten je der 132 Figuren in Charakter-.md (`- Profil:`, `- Kosten:`, `- Waffe …:`), Abgleich gegen Missionslisten, Werte-Stand/Version vermerken, Prüfung 132/132
- AK-15 Farbzeile Reichweitenbänder + Rechenbeispiel Rettungswurf in Vorlage, schwarz-weiß-tauglich, Mara-Probe Sichtprüfung
- AK-17 Icon-Set je Aktion (Bewegen, Schießen, Entdecken, Klettern/Springen, Deckung, Feuerunterstützung, Lieutenant-Befehl, Empfohlen, ARO Zurückschießen/Ausweichen/Nichts tun, Befehl): einfarbig, eigene Farbe + eigene Form, vor jedem Knopf in HTML/PDF/Profil, zentral als SVG für alle 132, Alternativtext, Graustufen-Prüfung; Mara-Probe als Muster
- AK-16 Icon-Set je Eigenschaft (MOV/CC/BS/PH/WIP/ARM/BTS/VITA/S): einfarbig, eigene Farbe + eigene Form, erste Spalte der Profil-Tabelle (Icon | Abkürzung | Zahl | Erklärung), zentral als SVG für alle 132, HTML mit Alternativtext, PDF ca. 7 mm, Graustufen-Prüfung; Mara-Probe als Muster

## Offene Fragen
- AK-F01 Echte Werte plus Erklärung statt nur Stufen? Entschieden Rinaldo 2026-12-29: Ja, echte Werte unterbringen
- AK-F02 Rückseite mit Abhak-Feldern? Empf. Ja
- AK-F03 Aktivierungs-Knöpfe auch als Streifen auf der Vorderseite? Empf. Ja, Kurzform; voller Baum Rückseite oben
