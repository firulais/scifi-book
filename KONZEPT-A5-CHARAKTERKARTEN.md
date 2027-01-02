# Konzept A5-Charakter-Spielkarten für Anfänger

Stand: 2026-12-29. Nur Konzept, keine Umsetzung ohne Freigabe.

## Ziel
Anfänger nimmt einen Satz A5-Karten, versteht in einer Minute: Wer ist das, was kann er, wie spiele ich ihn. Kein Regelbuch, kein Army Builder nötig für den Einstieg.

## Umfang — nur Figuren aus den Missionslisten
Entscheidung unclesrouge 2026-12-29: **Nur die Figuren, die in den Listen der Missionen vorkommen.** Keine Karten für die übrigen Charakterbuch-Figuren (Hierarchie, Familie, Zivilisten ohne Listenplatz).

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
- Zustand mit Markern statt Ankreuzfeldern: verletzt / bewusstlos / Prone u. a. (siehe Feedback E, AK-25) — Karte bleibt wiederverwendbar

## Aktivierung — „Was kann ich jetzt tun?“ (Entscheidung unclesrouge 2026-12-29)
Die Karten dienen dem Spiel. Ein neuer Spieler muss beim Aktivieren einer Figur sofort sehen: **Bin ich dran? Habe ich einen Befehl? Aus welchen Möglichkeiten wähle ich jetzt?** Nicht Werte zuerst, sondern die Entscheidung. Darstellung als große Knöpfe/Entscheidungsbaum auf der Karte, nicht als Regeltext.

### Grundaufbau jeder Karte
- **Oben immer sichtbar (Vorderseite unten als Streifen, Rückseite oben groß):**
  `AKTIVIEREN → Befehl ausgeben → 1. Aktion wählen → sieht dich ein Feind? Er reagiert (ARO) → 2. Aktion wählen`
- **Zwei klar getrennte Bereiche, Farbe + Wort (nie Farbe allein):**
  - **DEIN ZUG** (Fraktionsfarbe): Du gibst einen Befehl aus dem Befehlspool aus und wählst **zwei kurze Aktionen** — oder **eine lange Aktion** für den ganzen Befehl. **Klettern [Climb] und Springen [Jump] sind lange Aktionen.** **Prone (Liegen) ist keine eigene Aktion:** nur zusammen mit einer Bewegung, Bewegungsweite halbiert. **Cover** gibt es nur an Gelände, das die Figur teilweise verdeckt (Schütze −3, Rettung +3). **Schießen nur einmal pro Befehl — kein Schießen + Schießen.**
  - **GEGNERZUG — REAKTION (ARO)** (rot markiert): Handelt ein Feind in Sichtlinie oder Kontrollzone, wählst du **genau eine** Reaktion: Zurückschießen [BS Attack] / Nahkampf [CC Attack] / Ausweichen [Dodge] / Entdecken [Discover] / Reset [Reset] / Nichts tun [Idle]. Kein Befehl nötig.
- **Knöpfe statt Liste:** Jede mögliche Aktion ist ein großes Feld mit Verb + einem Satz „wann gut“ + Risiko. Nur Aktionen, die **diese** Figur kann — was sie nicht kann, steht nicht auf der Karte (kein ausgegrauter Regelkatalog). Universal-Aktionen kurz (Bewegen, Schießen, Nahkampf, Ausweichen, Entdecken, Nichts tun) und lang (Klettern, Springen, ggf. Unterdrückungsfeuer) kommen aus der Vorlage; figurenspezifische Aktionen (Hacken, Heilen, Tarnen, Lieutenant-Befehl …) stehen als eigene Knöpfe aus der Charakter-.md.
- **Empfohlene erste Aktivierungen** je Figur, 2–3 fertige Kombinationen („Bewegen + Schießen“, „Bewegen + Bewegen“, „Entdecken + Schießen“ (nie zweimal Schießen)), damit Anfänger nicht vor leerer Auswahl steht.
- **Warnzeile:** der eine Fehler, der diese Figur tötet („Mara offen stehen lassen = Loss of Lieutenant“).
- **Zustand am Tisch:** Abhak-/Markierfelder Befehl ausgegeben, in Deckung, niedergeworfen, Feuerunterstützung, verletzt/bewusstlos — direkt bei den Knöpfen, nicht versteckt unten.
- HTML-Fassung: Knöpfe antippen führt durch den Baum (1. Aktion → ARO-Hinweis → 2. Aktion), Druckfassung zeigt denselben Baum statisch. Inhalt identisch, Quelle bleibt die Charakter-.md.

### Beispiel Mara Voss (Lieutenant, Fusilier)
**DEIN ZUG — Befehl ausgeben, dann zwei kurze Aktionen wählen:**
- [ BEWEGEN / MOVE ] An Cover-Gelände oder Schussposition; Prone nur mit dieser Bewegung, halbe Weite.
- [ SCHIESSEN / BS ATTACK ] Gewehr, nur einmal pro Befehl. Gut: Feind in Sicht, du an Cover-Gelände.
- [ ENTDECKEN ] Getarnten Feind aufspüren. Gut: Marker bewegt sich, du vermutest Shasvastii.
- [ NAHKAMPF / CC ATTACK ] CC 13, nur Kontakt. · [ AUSWEICHEN / DODGE ] PH 10. · [ NICHTS TUN / IDLE ]
- Lange Aktionen statt zweier kurzer: [ KLETTERN / CLIMB ] und [ SPRINGEN / JUMP ] (PH 10, ganzer Befehl); [ UNTERDRÜCKUNGSFEUER / SUPPRESSIVE FIRE ] bis 40 cm 0, bis 60 cm −3; in ARO B 3 statt B 1, Gegner bis 60 cm −3.
- **Extra, nur Mara:** [ LIEUTENANT-BEFEHL ] Ein eigener Befehl nur für sie, zusätzlich zum Pool — aber ab dann weiß der Gegner: Das ist der Lieutenant.
- Empfohlen: Bewegen + Schießen · Bewegen + Bewegen (Position) · Entdecken + Schießen.
- Spezialist: **nein** — kein Knopf „Ziel öffnen“; dafür Denis decken, während er hackt.

**GEGNERZUG — Feind handelt in deiner Sichtlinie/Kontrollzone, eine Reaktion:**
- [ ZURÜCKSCHIESSEN ] wenn du in Deckung bist und die Entfernung passt.
- [ AUSWEICHEN ] wenn du offen stehst oder der Feind besser steht.
- [ NICHTS TUN ] wenn Reagieren dich verraten oder schlechter stellen würde.
- ARO zusätzlich: Nahkampf [CC Attack], Entdecken [Discover], Reset [Reset].
- Würfel für Anfänger auf jeder Karte: Vergleichswurf [Face to Face Roll], Kritischer Treffer [Critical] = genau Zielzahl, Guts Roll nach überlebtem Angriff.
- Warnung: Fällt Mara, „Loss of Lieutenant“ — alle Trupps irregulär, jeder nur eigener Befehl, kein gemeinsamer Pool; neuer Lieutenant am Zugende. Mara schützen.

### Datenfelder dafür in der Charakter-.md
Zusätzlich zu den Feldern unten, je Figur nur ihre eigenen Knöpfe:
- `- Aktionen eigener Zug: Bewegen; Schießen (Gewehr, mittel/weit); Entdecken; …` (Universal-Aktionen darf die Vorlage ergänzen, figurenspezifische stehen hier)
- `- Lange Aktion: …` (oder `keine`)
- `- Reaktion (ARO): Zurückschießen; Ausweichen; Nichts tun` + figurenspezifische Reaktion falls vorhanden
- `- Befehl: normal / Lieutenant-Befehl extra / erzeugt keinen Befehl` (wer Befehle in den Pool gibt, steht auf der Karte)
- `- Empfohlen: Bewegen + Schießen; …` (2–3 Kombinationen)
- `- Warnung: …` (der eine tödliche Fehler)

## Echte Werte auf der Karte (Entscheidung unclesrouge 2026-12-29)
Anfänger soll nicht zwischen Karte und Army-App wechseln müssen: Die echten Werte stehen auf der Karte, aber jeder Wert wird sofort erklärt. Eigenes Layout, keine Kopie der App-Ansicht; Zahlen aus den lokalen Army-Daten (`quellen/army/`, nicht ins Git), Stand/Version auf der Karte vermerkt, QR zur Army-Liste zum Nachprüfen, weil sich Werte mit Updates ändern können.

### Profilzeile Karte 1/3 Vorderseite (früher 1/2, seit Feedback E überholt — siehe „Gestaltung für Anfänger“)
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

### Icon je Eigenschaft (Entscheidung unclesrouge 2026-12-29)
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


### Icon je Aktion (Entscheidung unclesrouge 2026-12-29)
Jede Aktion bekommt wie jede Eigenschaft ein eigenes, einfaches, einfarbiges Icon. Es steht **vor dem Verb auf jedem Knopf** (HTML und PDF), groß genug zum Erkennen (HTML ca. 26 px, PDF ca. 7 mm), mit Alternativtext. Anfänger erkennt die Auswahl an **Farbe und Form zugleich**, nie Farbe allein; Wort und Satz „wann gut“ bleiben immer daneben. Zentrales Set für alle 132 Figuren, eigenes Design, keine offiziellen Symbole, Ablage `bilder/icons/aktion-<aktion>.svg`. Universal-Aktionen kommen aus der Vorlage, figurenspezifische Aktionen (Hacken, Heilen, Tarnen …) bekommen beim ersten Auftreten ein eigenes Icon ins zentrale Set, nicht je Figur neu.

| Icon | Aktion | Farbe | Form |
|---|---|---|---|
| Fußspuren | Bewegen | Grün | zwei versetzte Fußabdrücke |
| Fadenkreuz | Schießen | Orange | Kreis mit Kreuz und Punkt (wie BS) |
| Auge | Entdecken | Cyan | Auge mit Pupille (wie WIP) |
| Leiter | Klettern / Springen | Violett | Leiter mit drei Sprossen |
| Mauer | Cover (Gelände) | Blau | Zinnenmauer |
| Gekreuzte Klingen | Nahkampf | Dunkelrot | wie CC |
| Kreispfeil | Reset | Schieferblau | Pfeil im Kreis |
| Feuerfächer | Unterdrückungsfeuer (lang) | Rot | drei Strahlen aus einem Punkt |
| Stern | Lieutenant-Befehl | Gelb | gefüllter Stern |
| Haken im Kreis | Empfohlen | Gelb | Kreis mit Haken |
| Rückpfeil | Zurückschießen (ARO) | Hellrot | gebogener Pfeil zurück |
| Ausweichpfeil | Ausweichen (ARO) | Magenta | Bogenpfeil nach oben |
| Verbotskreis | Nichts tun (ARO) | Grau | Kreis mit Schrägstrich |
| Befehlskreis | Befehl ausgeben | Hellblau | Kreis mit Dreieck |

- Dein-Zug-Knöpfe, Lieutenant-/Sonderbefehl, Empfohlen und alle ARO-Reaktionen tragen ihr Icon; dieselbe Aktion hat auf jeder Karte, in HTML, PDF und im Profil-Abschnitt „Spielkarte“ dasselbe Icon.
- ARO-Knöpfe nur mit feiner terracottafarbener Linie abgesetzt, kein roter Block; Dein-Zug-Knöpfe hell. Form trägt die Unterscheidung, Farbe hilft.
- Prüfung: jede Aktion/Reaktion mit Icon, keine zwei Aktionen mit gleicher Form, bei 8 mm Druckgröße erkennbar, Alternativtext je Icon in HTML.

### Optik: ruhig und stylisch (Entscheidung unclesrouge 2026-12-29)
Die Karten sehen aus wie ein ruhiger Dienstausweis, nicht wie ein Spielautomaten-Display. Viel Weißraum, eine Akzentfarbe je Fraktion, Farbe nur als Orientierung — nie als Fläche, die schreit.

- **Grund:** Weiß/warmes Off-White (`#ffffff` / `#f7f5f0`), Text fast Schwarz (`#24303a`), Nebentext Grau (`#5d6872`). Kein dunkler Kartenkörper, keine Neonränder, keine dicke Farbkante links.
- **Akzent je Fraktion, gedeckt:** PanOceania Stahlblau `#527a94`, Shasvastii Salbei `#5f7d68`, Drohne/Neutral Ocker `#a67c3d`. Akzent nur als feine Oberlinie, kleine Versalien-Zeile (Fraktion/Rolle), Kartennummer und Auswahl-Rahmen.
- **Knöpfe:** hell (`#fdfcf9`), feine Linie (`#e8e3d8`), runde Ecken, dunkler Text. Ausgewählt = zarte Tönung + Akzentrahmen, kein Farbwechsel ins Dunkle. ARO-Knöpfe gleich hell, nur Linie/Grund einen Hauch Terracotta (`#f9efec` / `#ecd3ca`); Warnung ebenso hell mit dunkelrotem Text, kein roter Block.
- **Icons:** einfarbig, aber **gedeckte Palette** statt Signal-Farben (Salbei `#6d9a7a`, Terracotta `#c07a45`, Schieferblau `#5d8fa3`, Mauve `#8a7aa8`, Altrosa `#b05a6b`, Ocker `#a67c3d` …). Form bleibt das Erkennungsmerkmal, Farbe ist nur die zweite Spur; in Graustufen muss jedes Icon weiter funktionieren. Klein und ruhig: HTML ca. 26 px, PDF ca. 7 mm, nie größer als die Überschrift daneben.
- **Reichweitenbänder:** Pastell statt Ampel satt — +3 Salbei hell, 0 Schiefer hell, −3 Sand, −6 Altrosa hell, — warmes Grau. Zahl immer drin, Farbe nie allein.
- **Typografie:** eine ruhige Sans, Name groß und eng, Abschnitte als kleine graue Versalien mit weiter Laufweite, Werte fett und groß, Erklärungen normal. Keine Versalien-Blöcke in Farbe.
- **Bilder:** Ausweis- und Waffenbilder ohne farbigen Rahmen, nur runde Ecken; das Bild trägt die Farbe, die Karte bleibt ruhig.
- Prüfung: Karte auf Armlänge lesbar, kein Element schreit lauter als der Name, Schwarz-Weiß-Ausdruck vollständig verständlich, Handy und A5-Druck zeigen dieselbe Ruhe (HTML hell wie PDF).

### Englischer Begriff klein bei jeder Aktion (Entscheidung unclesrouge 2026-12-29)
Bei jeder Aktion steht der **englische Regelbegriff klein daneben**, damit der Anfänger ihn kennt und im Regelbuch/Army Builder suchen kann. Deutsch groß (verstehen), Englisch klein und grau in Versalien (suchen) — nie umgekehrt, nie nur Englisch.

| Deutsch (groß) | Englisch (klein) |
|---|---|
| Bewegen | MOVE |
| Schießen / Zurückschießen | BS ATTACK / BS ATTACK (ARO) |
| Entdecken | DISCOVER |
| Klettern / Springen | CLIMB / JUMP |
| Liegen nur mit Bewegen | PRONE (with MOVE) / COVER (terrain) |
| Nahkampf | CC ATTACK |
| Reset | RESET |
| Unterdrückungsfeuer | SUPPRESSIVE FIRE |
| Lieutenant-Befehl | LIEUTENANT ORDER |
| Befehl ausgeben | ORDER |
| Empfohlen | RECOMMENDED |
| Ausweichen | DODGE |
| Nichts tun / Warten / Stellung halten | IDLE |
| Bewegen (getarnt) | MOVE (CAMOUFLAGED) |
| Schießen aus Tarnung | SURPRISE ATTACK |
| Position wechseln | MOVE |

- Gilt für Dein-Zug-Knöpfe, Sonderbefehle, Empfohlen und alle ARO-Reaktionen, in HTML, PDF und Profil-Abschnitt „Spielkarte“ gleich.
- Figurenspezifische Aktionen (Hacken, Heilen, Tarnen …) bekommen beim ersten Auftreten ihren englischen Regelbegriff aus den N5-Regeln/Army-Daten dazu, in der Charakter-.md mitgeführt (`Aktion: Hacken [HACKING]`), damit Vorlage und Karte denselben Begriff zeigen.
- Prüfung: keine Aktion ohne englischen Begriff, Begriff ist der suchbare Regelname (nicht wörtlich übersetzt), klein genug, dass Deutsch die erste Lesespur bleibt.


### Waffenwerte Karte 1/3 (früher 2/2, seit Feedback E überholt — Waffen-Zielzahlen jetzt auf Karte 1/3)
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

## Bilder: Ausweisbild und Waffenbilder (Entscheidung unclesrouge 2026-12-29)
- **Eigenes quadratisches Ausweisbild je spielbarer Figur**, nur für die Spielkarte: Kopf/Schultern, Blick in die Kamera, ruhiger Hintergrund, wie ein Dienstausweis-Foto. Es kommt in den Abschnitt „Spielen“ der Charakterkarte (Profil-Abschnitt „Spielkarte“ in HTML/PDF) und auf die A5-Karte — zusätzlich zu Referenz-/Stimmungs-/Freizeitbild, ersetzt keines davon. Erzeugt aus dem Prompt-Profil/Referenzbild der Figur, damit dieselbe Person erkennbar bleibt; kein Text, kein Logo im Bild.
- **Quadratisches Bild je Waffe**, die die Figur in ihrer Missionsliste trägt: Waffe allein, diagonal, ruhiger Hintergrund, kein Text/Logo, eigenes Design (keine offiziellen Artworks). Waffenbilder werden **je Waffentyp einmal** erzeugt und von allen Figuren mit dieser Waffe wiederverwendet (z. B. Combi Rifle), nicht je Figur neu — sonst widersprechen sich dieselben Waffen auf verschiedenen Karten. Auf der Karte steht jedes Waffenbild neben Name und Reichweite (nah/mittel/weit) als eigener Knopf/Block, damit Anfänger sieht, womit er schießt.
- Welche Waffen eine Figur hat, steht in der Charakter-.md im Spielkarte-Abschnitt (`- Waffen: Combi Rifle (mittel/weit); Pistole (nah); Nahkampfwaffe (nah)`), abgeglichen mit der Missionsliste; Bildpfade ebenso (`- Ausweisbild: …`, `- Waffenbilder: …`). Einzige Quelle bleibt die Charakter-.md; Profil, Karten-PDF und HTML zeigen dieselben Bilder.
- Ablage: Ausweisbilder bei den Figurenbildern (`bilder/ausweis/<figur>.webp`), Waffenbilder zentral (`bilder/waffen/<waffe>.webp`), quadratisch, WebP für HTML, für Druck-PDF ausreichend groß (mind. 800 × 800).
- Prüfung: 132/132 Ausweisbilder vorhanden, jede in den Listen vorkommende Waffe hat genau ein Bild, keine Karte zeigt eine Waffe ohne Bild oder ein Bild ohne Waffe in der Liste.

## Mehrere A5-Karten je Figur (Entscheidung unclesrouge 2026-12-29)
Es dürfen **mehrere A5-Karten je Figur** werden, damit alle Informationen für einen Anfänger groß und lesbar draufpassen. Lieber zwei klare Karten als eine überfüllte: Schrift und Knöpfe werden nicht verkleinert, um alles auf eine Karte zu pressen.

### Standard-Aufteilung (seit Feedback E, 2026-12-29 — alte 1/2–2/2-Aufteilung überholt)
- **Karte 1/3 — Identität, Werte groß/klein, Waffen-Zielzahlen:** Ausweisbild, Name, Rolle, Fraktion, Spielsatz, QR, echte Profilwerte (MOV/BS/PH/WIP/ARM groß, CC/BTS/VITA/S klein) und je Waffe die fertigen Zielzahlen offen/in Deckung.
- **Karte 2/3 — „Ich bin dran“:** Aktivierung und Dein Zug — Befehl, zwei kurze oder eine lange Aktion als Knöpfe mit Verb + großer Zahl + einem kurzen Satz, empfohlene Kombinationen, Warnung.
- **Karte 3/3 — „Ich reagiere“ (ARO):** eigene Seite mit deutlich anderem Rahmen, eine Reaktion als Knöpfe, dazu Marker, Spielbeispiel und unten Stärke/Schwäche/Preis/Merksatz.
- **3 Karten / 6 Seiten je Figur sind erlaubt** (Standard, nicht Ausnahme); Schrift und Knöpfe werden nicht verkleinert, um auf zwei Karten zu pressen. Einfache Figuren dürfen weniger Karten haben, dann Nummerierung entsprechend (`1/1`, `1/2` …) — aber „Ich bin dran“ und „Ich reagiere“ bleiben getrennte Seiten.
- Aktivierung wird nicht mitten im Entscheidungsbaum zerrissen und bleibt auf **jeder** Figurenkarte (Kopfzeile Befehl → 1. Aktion → ARO → 2. Aktion); es gibt **keine gemeinsame Regelkarte** für alle Figuren.

### Nummerierung und Zusammengehörigkeit
- Jede Karte trägt groß **Name + Kartennummer**, zum Beispiel `Mara Voss · Karte 1/3`, `Mara Voss · Karte 2/3` und `Mara Voss · Karte 3/3` (früher 1/2 und 2/2, überholt), dazu kleines Ausweisbild und gleiche Fraktionsfarbe/Farbkante auf allen Karten der Figur.
- Auf Karte 1/3 steht `Weiter: „Ich bin dran“ auf Karte 2/3`; auf Karte 2/3 steht `„Ich reagiere“ (ARO) auf Karte 3/3`; auf Karte 3/3 steht `Identität und Zielzahlen auf Karte 1/3`. So findet ein Anfänger die andere Karte, ohne zu suchen.
- QR zum Charakterprofil auf Karte 1; weitere Karten tragen denselben kurzen Profil-Code/Link als Text, damit ein einzelner gefundener Teil zuordenbar bleibt.
- Pakete zählen künftig **Figuren und physische Karten getrennt** (zum Beispiel 37 Figuren, 74 Karten). Druck-PDF sortiert alle Karten einer Figur direkt hintereinander, Vorder-/Rückseiten paarweise; A4-2er legt nicht zwei Figuren so zusammen, dass ihre Kartensätze auseinandergerissen werden.
- HTML zeigt denselben Satz als nummerierte Karten untereinander mit Sprunglinks `Karte 1/3` / `Karte 2/3` / `Karte 3/3`; Inhalt und Reihenfolge wie Druck.
- In der Charakter-.md bleibt ein einziger Abschnitt `### Spielkarte (A5)` die Quelle; daraus wird die Kartenanzahl erzeugt. Prüfung: Nummerierung lückenlos `1/n` bis `n/n`, jede Waffe/Ausrüstung genau einmal, keine Aktivierungs-Aktion doppelt oder fehlend.

## Druckbares PDF
- A5 einzeln (Druckerei/Kopierer) und 2× A5 auf A4 mit Schnittmarken (Zuhause)
- Vorder-/Rückseite je Karte paarweise, alle Karten einer Figur hintereinander, Duplex-Anleitung eine Zeile
- Auswahl-PDFs: je Mission (Pakete oben), je Band (68 / 52 / 48), alle 132
- Schwarz-Weiß-tauglich, Fraktionsfarbe nur Schrift/Linie wie Buchlayout
- Papier-Empfehlung: 250–300 g, oder laminiert

## Datenquelle — Zusatzinfos in den Charakter-.md
Entscheidung unclesrouge 2026-12-29: **Alle zusätzlichen Informationen für die Spielkarten werden bei den Charakter-.md-Dateien angehängt**, für die 132 spielbaren Figuren. Keine zweite Datenhaltung nur für Karten — die Charakter-.md ist die eine Quelle, Karten werden daraus erzeugt.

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
- Marker statt Ankreuzfelder (Feedback E, AK-25): Befehl- und Zustands-Marker kommen aus der Karten-Vorlage; welche Zustände eine Figur haben kann, steht als Feld `- Marker: …` in der .md.
- Bild, Name, Rolle, Fraktion, QR-Ziel kommen wie bisher aus Sheet/Liste (`charakter-sheets/slot-zuordnung.json` sagt, welche Figur in welcher Liste steht, daraus auch die Missionspakete).
- Prüfung vor dem Bau: Zählskript — genau 132 Figuren mit `### Spielkarte (A5)`, alle Pflichtfelder gefüllt, max. 3 Fähigkeiten; fehlende/leere Felder als Liste melden statt Karten mit Lücken zu bauen.
- Korrektur an einer Karte heißt immer Korrektur in der Charakter-.md, dann neu erzeugen — nie nur in der PDF/HTML ändern.
- Programm ins Repository, PDF/HTML aus denselben Daten wie Charakterbuch.

## Sichtbar beim Charakter — einzige Quelle
Entscheidung unclesrouge 2026-12-29: **Die Spielkarten-Infos sind auch beim Charakter sichtbar, als einzige Quelle. Das Karten-PDF wird aus dieser Quelle erstellt.**

- Der Unterabschnitt `### Spielkarte (A5)` ist kein versteckter Bau-Datensatz: Er erscheint als eigener, aufklappbarer Abschnitt **„Spielkarte“** direkt im Charakterprofil — in der Charakter-HTML (`charaktere.html#figur-N`) und im Charakterbuch-PDF, bei genau den 132 spielbaren Figuren. Die übrigen 38 haben keinen solchen Abschnitt.
- Sichtbar heißt derselbe Inhalt wie auf der Karte: Spielsatz, Stärke/Schwäche/Preis, Werte, Spezialist, Fähigkeiten, Waffe, Am Tisch, Merksatz. Leser sieht am Profil, wie die Figur gespielt wird, ohne erst die Karte zu drucken; QR auf der Karte führt genau zu diesem Abschnitt.
- **Einzige Quelle:** `charakterbuch/CHARAKTERBUCH.md` mit dem `### Spielkarte (A5)`-Unterabschnitt. Daraus werden erzeugt: (1) Abschnitt „Spielkarte“ in Charakter-HTML und Charakterbuch-PDF, (2) A5-Karten-PDF (einzeln, A4-2er, Pakete je Mission/Band/alle 132), (3) Karten-Ansicht/Download in der HTML je Mission. Keine zweite Fassung der Werte/Texte in Karten-Vorlage, HTML oder PDF pflegen.
- Marker bleiben Karten-Vorlage (auf jeder Karte gleich); nur die figurenspezifische Marker-Liste steht als Feld in der .md und im Profil.
- Änderung an Werten/Fähigkeiten/Spielsatz immer nur in der Charakter-.md; danach Charakter-HTML, Charakterbuch-PDF und Karten-PDF neu erzeugen, damit alle drei denselben Stand zeigen. Vor dem Bau Prüfung 132/132 wie oben; weicht ein erzeugtes PDF/HTML von der .md ab, gilt die .md und wird neu gebaut, nie umgekehrt korrigiert.

## Muster vor Rollout — AK-03 (Entscheidung unclesrouge 2026-12-29)
Mara ist der einfachste Fall (Mensch, Fusilier Lieutenant). Von den 132 Listenfiguren sind u. a. 27 Shasvastii und rund 20 Drohnen/Remotes; die Mara-Vorlage setzt still Kopf/Schultern-Ausweisbild, VITA = Wunden und menschliches Schießen/Entdecken voraus. Bevor die übrigen Karten gebaut werden, nur **zwei** Härtefälle als Muster, Rest später:

1. **Osshae (Shasvastii, Noctifer, Nr. 117)** — Tarnung: Was steht auf der Karte, solange er ein Marker ist? ARO „Nichts tun“ ist hier oft richtig, nicht Schwäche. Ausweisbild, Aktionen und Warnung für getarnte Shasvastii klären.
2. **Orbit ('Clipper' Dronbot, Nr. 78)** — Drohne/Remote: kein Mensch, Ausweisbild = Maschine frontal wie ein Ausweis, VITA-Feld prüfen (STR?), Befehl/Hacker-Abhängigkeit, Reparatur statt Heilung, Waffen/Aktionen einer Drohne.

Erst wenn beide auf der Mara-Vorlage funktionieren (oder die Vorlage dafür erweitert ist), die übrigen 129 in Paketen je Band/Mission. Aino (TAG), Widget (Kreatur), Motorisierte und andere Sonderfälle sind ausdrücklich **später**, eigene Muster-Entscheidung. Alle Werte/Aktionen gegen lokale Army-Daten/Regeln prüfen, nicht raten. Nur Konzept, keine Umsetzung ohne Freigabe.

## Gestaltung für Anfänger (Feedback E, 2026-12-29)
Entscheidung nach Feedback E: Die Karte muss ohne Regelbuch und ohne Suchen funktionieren. Niemand sucht eine Zahl — jede Zahl steht da, wo die Entscheidung fällt, fertig ausgerechnet. Quelle bleibt je Figur der Abschnitt `### Spielkarte (A5)` in `charakterbuch/CHARAKTERBUCH.md`; Mara Voss ist das Muster, Osshae (Nr. 117) und Orbit (Nr. 78) sind die beiden weiteren Muster (AK-03).

### Regeln
- **(a) Jeder Aktionsknopf: Verb + große Zahl + ein kurzer Satz.** Auf jedem Knopf steht zuerst das Verb (deutsch groß, englischer Regelbegriff klein daneben), dann groß die entscheidende Zahl — Weite in cm/Zoll oder Zielzahl (≤ …) — und darunter ein einziger kurzer Satz, was passiert bzw. wann die Aktion gut ist. Niemand sucht eine Zahl im Profil, in einer Tabelle oder im Regelbuch; wer den Knopf liest, kann sofort würfeln oder laufen. Gilt für eigener Zug, lange Aktion und Reaktion (ARO) gleichermaßen. Datenfelder in der Charakter-.md: `- Knöpfe eigener Zug: Verb [Englisch] | große Zahl | ein kurzer Satz; …`, ebenso `- Knöpfe lange Aktion: …` und `- Knöpfe Reaktion (ARO): …` (oder `keine`, wenn die Figur keine lange Aktion hat).
- **(b) Fertige Zielzahlen je Waffe, offen / in Deckung.** Statt Modifikator-Bändern zum Selberrechnen stehen je Waffe und Entfernungsband die fertigen Zielzahlen: offen ≤ … / Ziel in Deckung ≤ … (Ziel in Deckung = an Cover-Gelände, −3). Sie werden **aus den Army-Daten berechnet, nicht von Hand** eingetragen (BS bzw. WIP plus Reichweiten-Modifikator, Deckung −3); von Hand steht nur die erzeugte Zeile als Feld `- Zielzahlen: …` in der Charakter-.md, bei Army-Update neu erzeugen. Entdecken und Unterdrückungsfeuer bekommen dieselbe fertige Zeile. Tabelle Mara als Muster (BS 12, WIP 12):

  | Waffe / Aktion | Entfernung | offen | in Deckung |
  |---|---|---|---|
  | Combi Rifle | bis 40 cm (16″) | ≤15 | ≤12 |
  | Combi Rifle | bis 80 cm (32″) | ≤9 | ≤6 |
  | Combi Rifle | bis 120 cm (48″) | ≤6 | ≤3 |
  | Pistole | bis 20 cm (8″) | ≤15 | ≤12 |
  | Pistole | bis 40 cm (16″) | ≤12 | ≤9 |
  | Pistole | bis 60 cm (24″) | ≤6 | ≤3 |
  | Unterdrückungsfeuer | bis 40 cm (16″) | ≤12 | ≤9 |
  | Unterdrückungsfeuer | bis 60 cm (24″) | ≤9 | ≤6 |
  | Entdecken | bis 20 cm (8″) | ≤15 | ≤12 |
  | Entdecken | bis 80 cm (32″) | ≤12 | ≤9 |
  | Entdecken | bis 120 cm (48″) | ≤9 | ≤6 |
  | Entdecken | bis 240 cm (96″) | ≤6 | ≤3 |

  (Ohne weitere Modifikatoren; Ziel in Deckung = an Cover-Gelände.)
- **(c) Entfernungen immer cm und Zoll.** Jede Entfernung auf Knöpfen, Zielzahlen und im Spielbeispiel steht doppelt: `40 cm (16″)`. Kein Wert nur in cm, keiner nur in Zoll — Maßband am Tisch kann beides sein.
- **(d) Werte groß/klein.** Die Werte, die im Spiel ständig gebraucht werden, stehen groß: **MOV, BS, PH, WIP, ARM**. Die selteneren stehen klein darunter: CC, BTS, VITA (bei Drohnen STR), S. Punkte/SWC klein im Kopf (Listenbau, nicht Spielzug). Reihenfolge und Icons wie bisher, nur die Schriftgröße trennt „brauche ich jede Runde“ von „brauche ich selten“.
- **(e) Eigene Seite „Ich bin dran“, eigene Seite „Ich reagiere“ (ARO).** Dein Zug und die Reaktion bekommen je eine eigene Seite mit **deutlich anderem Rahmen** (Form/Rahmen trägt die Unterscheidung, Farbe hilft nur — auch schwarz-weiß erkennbar), damit niemand im Gegnerzug auf der Dein-Zug-Seite sucht. Die **Aktivierung** (Befehl → 1. Aktion → Feind reagiert (ARO) → 2. Aktion) bleibt als Kopfzeile auf **jeder** Figurenkarte; es gibt **keine gemeinsame Regelkarte** für alle Figuren — jede Figur trägt alles Eigene selbst.
- **(f) Stärke/Schwäche/Preis/Merksatz nach unten bzw. ins Charakterbuch.** Diese vier Zeilen sind Figur, nicht Spielzug: Sie stehen unten auf Karte 3/3 (und vollständig im Charakterbuch-Profil), nicht mehr oben bei Identität und Werten, wo sie den Blick von Zahl und Knopf abziehen.
- **(g) Marker statt Ankreuzfelder.** Kein Ankreuzen auf der Karte: Befehl-Marker auf die Karte legen statt abhaken, Zustands-Marker daneben (verletzt / bewusstlos / Prone / Unterdrückungsfeuer / Lieutenant verraten u. ä., je Figur als Feld `- Marker: …`). So bleibt jede Karte **wiederverwendbar**, auch laminiert und im nächsten Spiel.
- **(h) Ein Spielbeispiel je Kartensatz.** Jeder Satz enthält ein komplettes Beispiel: ein ganzer Befehl mit 1. und 2. Aktion, der ARO dazwischen und konkreten Würfelergebnissen bis zum Rettungswurf (Feld `- Spielbeispiel: …`). Anfänger liest einmal, wie ein Befehl abläuft, statt ihn aus Regeln zusammenzusetzen. Vergleichswurf und Kritisch (genau Zielzahl) werden im Beispiel gezeigt, nicht nur erklärt.
- **(i) Test-Gate vor den 132.** Bevor die übrigen Figuren gebaut werden: Eine Person **ohne Infinity-Kenntnisse** spielt mit **zwei Figuren** (Muster Mara/Osshae/Orbit) **ohne Hilfe** — kein Erklären, kein Regelbuch. Wo sie stockt, wird die Karte geändert, nicht die Person belehrt. **Rollout auf die 132 erst nach bestandenem Test** (AK-27); vorher kein Serienbau.

### Kartenaufteilung (Feedback E, ersetzt 1/2–2/2)
- **Karte 1/3 — Identität, Werte groß/klein, Waffen-Zielzahlen:** Ausweisbild, Name, Rolle, Fraktion, Spielsatz, QR; MOV/BS/PH/WIP/ARM groß, CC/BTS/VITA (STR)/S klein; je Waffe Bild, PS/B/Munition und die fertigen Zielzahlen offen/in Deckung (b).
- **Karte 2/3 — „Ich bin dran“:** Aktivierung als Kopfzeile, Knöpfe eigener Zug und lange Aktion (Verb + große Zahl + Satz), empfohlene Kombinationen, Warnung.
- **Karte 3/3 — „Ich reagiere“ (ARO):** deutlich anderer Rahmen, Knöpfe Reaktion (ARO), Marker (g), Spielbeispiel (h) und unten Stärke/Schwäche/Preis/Merksatz (f).
- **3 Karten / 6 Seiten je Figur sind erlaubt** und der Standard; einfache Figuren dürfen weniger haben, aber „Ich bin dran“ und „Ich reagiere“ bleiben getrennte Seiten. Alte Angaben `1/2` und `2/2` in diesem Konzept sind überholt und oben entsprechend markiert/angeglichen.

## Aufgabenliste
- AK-01 Umfang: erledigt — nur 132 Listenfiguren, Pakete je Mission (unclesrouge 2026-12-29)
- AK-02 Echte Werte: Profilzeile MOV/CC/BS/PH/WIP/ARM/BTS/VITA/S + Punkte/SWC auf Karte 1, Waffen PS/B/Munition/Rettung/Reichweitenbänder und fertige Zielzahlen auf Karte 1/3 (früher Karte 2, überholt), jeder Wert erklärt, Mara-Probe als Muster
- AK-03 Musterkarten: Mara (erledigt, Pilot live) + **nur zwei Härtefälle: Osshae (Shasvastii, Noctifer) und Orbit (Drohne, 'Clipper' Dronbot)**, Sichtprüfung, Vorlage daran erweitern. Entscheidung unclesrouge 2026-12-29: nur Shasvastii und eine Drohne als Muster, Rest später — Aino (TAG), Widget (Kreatur), Motorisierte u. a. erst nach diesen beiden, kein Rollout auf die übrigen 129 vor AK-03
- AK-04 Zusatzinfos je der 132 Figuren als `### Spielkarte (A5)` in `charakterbuch/CHARAKTERBUCH.md` anhängen (Spielsatz, Stärke/Schwäche/Preis, Werte, Spezialist, max. 3 Fähigkeiten, Waffe, Am Tisch, Merksatz) + Zähl-/Vollständigkeitsprüfung 132/132
- AK-05 QR Sheet/Liste je Karte erzeugen und scan-prüfen
- AK-06 Abschnitt „Spielkarte“ sichtbar im Charakterprofil: Charakter-HTML + Charakterbuch-PDF, nur 132 Spielbare, direkt aus `### Spielkarte (A5)` erzeugt
- AK-07 Karten-PDF aus derselben Quelle: A5 + A4-2er mit Schnittmarken, Auswahl je Mission/Band/alle 132; HTML: Karten zum Ansehen/Herunterladen je Mission
- AK-08 Druckprobe, Lesbarkeit Handy/PC, dann alle 132 erzeugen
- AK-09 Aktivierung als Knöpfe/Entscheidungsbaum: Vorlage DEIN ZUG (Befehl → zwei kurze oder eine lange Aktion) / GEGNERZUG ARO (eine Reaktion), Universal-Aktionen aus Vorlage, figurenspezifische Knöpfe aus Charakter-.md; Mara-Probe damit neu bauen und Sichtprüfung, ob ein Anfänger ohne Erklärung losspielen kann
- AK-10 Aktivierungs-Felder (Aktionen, Lange Aktion, ARO, Befehl, Empfohlen, Warnung) je der 132 Figuren in die Charakter-.md, Prüfung 132/132
- AK-11 Quadratisches Ausweisbild je der 132 Figuren erzeugen (aus Prompt-Profil/Referenzbild), in Abschnitt „Spielen“ der Charakterkarte und auf A5-Karte, Pfad in Charakter-.md, Prüfung 132/132
- AK-12 Waffen je Figur aus Missionsliste in Charakter-.md (`- Waffen: …`), quadratisches Bild je Waffentyp einmal zentral erzeugen und wiederverwenden, auf Karte neben Name/Reichweite, Prüfung jede Listenwaffe hat ein Bild
- AK-13 Mehrkarten-Satz je Figur: Standard seit Feedback E 1/3 Identität/Werte/Waffen-Zielzahlen + 2/3 „Ich bin dran“ + 3/3 „Ich reagiere“ (ARO) (alte 1/2–2/2-Angabe überholt), einfache Figuren weniger Karten möglich; Name/Nummer/Ausweisbild/Farbkante auf jeder Karte, Pakete zählen Figuren und Karten getrennt, Prüfung Nummerierung lückenlos

- AK-14 Werte aus Army-Daten je der 132 Figuren in Charakter-.md (`- Profil:`, `- Kosten:`, `- Waffe …:`), Abgleich gegen Missionslisten, Werte-Stand/Version vermerken, Prüfung 132/132
- AK-15 Farbzeile Reichweitenbänder + Rechenbeispiel Rettungswurf in Vorlage, schwarz-weiß-tauglich, Mara-Probe Sichtprüfung
- AK-17 Icon-Set je Aktion (Bewegen, Schießen, Entdecken, Klettern/Springen, Deckung, Feuerunterstützung, Lieutenant-Befehl, Empfohlen, ARO Zurückschießen/Ausweichen/Nichts tun, Befehl): einfarbig, eigene Farbe + eigene Form, vor jedem Knopf in HTML/PDF/Profil, zentral als SVG für alle 132, Alternativtext, Graustufen-Prüfung; Mara-Probe als Muster
- AK-16 Icon-Set je Eigenschaft (MOV/CC/BS/PH/WIP/ARM/BTS/VITA/S): einfarbig, eigene Farbe + eigene Form, erste Spalte der Profil-Tabelle (Icon | Abkürzung | Zahl | Erklärung), zentral als SVG für alle 132, HTML mit Alternativtext, PDF ca. 7 mm, Graustufen-Prüfung; Mara-Probe als Muster

- AK-20 N5-Regelprüfung vor Rollout (2026-12-29): Klettern/Springen lang, Prone nur mit Bewegung, Cover nur Gelände, Loss of Lieutenant irregulär, kein Schießen + Schießen, Nahkampf/Ausweichen eigener Zug, ARO Nahkampf/Entdecken/Reset, Suppressive Fire ARO B 3 und Gegner −3 bis 60 cm, Vergleichswurf/Krit/Guts Roll, Reichweiten Entdecken und Suppressive Fire aus CHARAKTERBUCH.md als einziger Quelle; Profil/Punkte gegen aktuelle Army-Version prüfen (nicht geprüft).

- AK-21 Knöpfe für Anfänger (Feedback E a): jeder Aktionsknopf Verb + große Zahl (Weite cm/Zoll oder Zielzahl) + ein kurzer Satz, niemand sucht eine Zahl; Felder `- Knöpfe eigener Zug:` / `- Knöpfe lange Aktion:` / `- Knöpfe Reaktion (ARO):` in der Charakter-.md, Mara/Osshae/Orbit als Muster, Renderer liest genau dieses Format
- AK-22 Fertige Zielzahlen je Waffe offen/in Deckung (Feedback E b): aus Army-Daten berechnet, nicht von Hand; Feld `- Zielzahlen: …` je Figur inkl. Entdecken/Unterdrückungsfeuer, Tabelle Mara als Muster, bei Army-Update neu erzeugen und gegen Daten prüfen
- AK-23 Entfernungen cm und Zoll + Werte groß/klein (Feedback E c/d): jede Entfernung doppelt `cm (″)`, MOV/BS/PH/WIP/ARM groß, CC/BTS/VITA (STR)/S klein, in HTML/PDF/Profil gleich, Graustufen-Prüfung
- AK-24 Seiten „Ich bin dran“ / „Ich reagiere“ (Feedback E e): eigene Seite je Zugart mit deutlich anderem Rahmen, Aktivierung als Kopfzeile auf jeder Figurenkarte, keine gemeinsame Regelkarte; Kartenaufteilung 1/3 Identität/Werte/Waffen-Zielzahlen, 2/3 „Ich bin dran“, 3/3 „Ich reagiere“ (3 Karten/6 Seiten erlaubt), alte 1/2–2/2-Angaben überholt
- AK-25 Stärke/Schwäche/Preis/Merksatz unten + Marker statt Ankreuzfelder (Feedback E f/g): Figurenzeilen unten auf Karte 3/3 bzw. im Charakterbuch, Befehl-/Zustands-Marker statt Abhaken, Feld `- Marker: …`, Karten wiederverwendbar
- AK-26 Spielbeispiel je Kartensatz (Feedback E h): ein kompletter Befehl mit ARO und Würfelergebnissen bis zum Rettungswurf, Feld `- Spielbeispiel: …`, Mara/Osshae/Orbit als Muster
- AK-27 Test-Gate vor Rollout auf 132 (Feedback E i): Person ohne Infinity-Kenntnisse spielt mit zwei Figuren ohne Hilfe; wo sie stockt, Karte ändern und erneut testen — Serienbau/Rollout auf die übrigen Figuren erst nach bestandenem Test

## Offene Fragen
- AK-18 Optik ruhig/stylisch: helles Kartenlayout, gedeckte Akzent-/Icon-Palette, Pastell-Bänder, feine Linien statt Farblöcke, in Vorlage HTML/PDF/Profil gleich; Mara/Osshae/Orbit als Muster, Graustufen- und Handy-Prüfung
- AK-19 Englischer Begriff klein bei jeder Aktion (MOVE, BS ATTACK, DISCOVER, DODGE, IDLE …), aus Charakter-.md, HTML/PDF/Profil gleich, Prüfung keine Aktion ohne Begriff
- AK-F01 Echte Werte plus Erklärung statt nur Stufen? Entschieden unclesrouge 2026-12-29: Ja, echte Werte unterbringen
- AK-F02 Rückseite mit Abhak-Feldern? Empf. Ja
- AK-F03 Aktivierungs-Knöpfe auch als Streifen auf der Vorderseite? Empf. Ja, Kurzform; voller Baum Rückseite oben

## Stand 30.12.2026: verbindliches Design

Vorlage ist der Entwurf in `konzept-karten/` (dunkle Kopfbalken, Sechseck-Werte, Aktionskacheln, Reichweiten-Balken, Menü „Was will ich tun?“). Gilt vor den Optik-Vorgaben weiter oben. Quelle je Figur: `charakterbuch/karten/<figur>.md`, Bau: `tools/baue_karten.py`; Web, PDF und Charakterseite entstehen daraus. Maße in Zoll.


## Datenquellen für die Kartenwerte (Ergänzung unclesrouge 2027-01-01)

Werte, Profile, Waffen, Skills und Punktekosten (N5) kommen als JSON-Dateien aus der Army-API von Corvus Belli.

| Inhalt | Adresse |
|---|---|
| Namen zu Waffen, Skills, Ausrüstung, Fraktionen | `https://api.corvusbelli.com/army/infinity/en/metadata` |
| Einheiten einer Fraktion oder Sektorarmee | `https://api.corvusbelli.com/army/units/en/{fraktions_id}` (z. B. `101` für PanOceania) |
| Bilder der Miniaturen und Shop-Links | `https://api.corvusbelli.com/army/units/en/{fraktions_id}/miniatures` |

- Nötiger Header: `Origin: https://infinityuniverse.com`. Ohne ihn antwortet die API mit 403. Am 2027-01-01 getestet: alle drei Adressen liefern Daten. Mit `infinitytheuniverse.com` (so im eingefügten Text) kommt 403.
- Die Einheiten verweisen nur per Nummer auf Waffen und Skills. Die Namen dazu stehen in den Metadaten.
- Im Repo schon genutzt: `tools/army/baue_listen.py` (Abruf), `tools/karten/neue_karte.py` (Kartentext). Zwischenspeicher `quellen/army/`, nicht im Git.

Hilfen aus der Community (aus dem eingefügten Text übernommen, noch nicht geprüft):

- Aufbau der Dateien: https://human-sphere.com/ARMY_JSON_Guide
- Fertiger Parser und Exporter: https://github.com/twonirwana/Infinity-Data
- Würfelrechner und Profildaten: https://infinity.ghostlords.com/
- Army-Codes lesen: https://infinity.scot/parsing-infinity-army-codes-n5/
- Turnier-Statistiken, keine Einheitenwerte: https://infinitythemeta.com/
