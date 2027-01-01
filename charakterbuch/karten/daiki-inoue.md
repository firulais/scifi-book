# Daiki Inoue: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Daiki Inoue
Nr: 158
Listen: Band 2 Mission 1 Shindenbutai 300; Band 2 Mission 2 Shindenbutai 300; Band 2 Mission 3 Shindenbutai 300; Band 2 Mission 4 Shindenbutai 300; Band 2 Mission 5 Shindenbutai 300
Unterzeile: Shindenbutai · S.T.R.S. Tanuki  Team
Ausweis: daiki-inoue-ausweis
Rolle: Netter Hacker | Er öffnet Systeme mit Geduld.
Rolle: Wurfwaffen-Tipp | Bleib fern und wirf, wenn es passt. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 4-4 | Inch
Wert: BS | 13 | Schuss
Wert: PH | 11 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 2 | Panzer
Klein: CC 17 · BTS 3 · VITA 1 · S 2 · 20 Pkt · 0,5 SWC
Waffe: - | Submachine Gun · 3 Würfel | g 1 16 0–8″ ; g 1 13 8–16″ ; y 1 10 16–24″ ; o 1 7 24–32″ ; x 1 ✕ weiter
Waffe: waffe-pistole | Pistol · 2 Würfel | g 1 16 0–8″ ; g 1 13 8–16″ ; o 1 7 16–24″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Submachine Gun ≤ 7 + ARM · Pistol ≤ 9 + ARM

@Zug
Titel: Dein Zug
Unterzeile: Daiki Inoue · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 4″ | 2 × Move: 4″ + 4″ | MOV 4-4
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | Submachine Gun | BS Attack | rot | ≤16 | 0–8″ · 3 Würfel | BS 13 | -
Kachel: shoot | Pistol | BS Attack | rot | ≤16 | 0–8″ · 2 Würfel | BS 13 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤17 | nur Base an Base | CC 17
Kachel: dodge | Ausweichen | Dodge | violett | ≤14 | dann 2″ weg | PH 11
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: idle | Nichts | Idle | grau | — | stehen bleiben | -
Lang: move | Vorsichtig | Cautious Move | blau | 4″ | ungesehen
Lang: jump | Springen | Jump | grün | 6″ | über Lücken
Lang: climb | Klettern | Climb | grün | 6″ | Wände hoch
Lang: supp | Sperrfeuer | Suppressive Fire | rot | 3 W | bis 24″
Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset

@Reaktion
Titel: Reaktion!
Unterzeile: Feind handelt · du wählst 1 · kostet nichts
Schritte: Siehst du ihn? ; Wähle 1 ; Würfeln
Kachel: idle | Nichts | Idle | grau | — | nicht auffallen | -
Kachel: dodge | Ausweichen | Dodge | violett | ≤14 | dann 2″ weg | PH 11
Kachel: shoot | Submachine Gun | BS Attack | rot | ≤16 | 0–8″ · 1 Würfel | BS 13 | -
Kachel: shoot | Pistol | BS Attack | rot | ≤16 | 0–8″ · 1 Würfel | BS 13 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤17 | nur Base an Base | CC 17
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤9 | gegen Gewehr, Deckung 12 | ARM 2
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Daiki Inoue.
2. Sag die **1. Aktion** an. Bei Bewegung: Figur ans Ziel stellen.
3. Der Gegner sagt seine **Reaktion (ARO)** an.
4. Sag die **2. Aktion** an.
5. Jetzt erst messen, würfeln, Wirkung anwenden.

### Was ich kombinieren darf
| 1. Aktion | 2. Aktion |
|---|---|
| Bewegen, Entdecken, Nichts | Bewegen, Entdecken, Nichts |
| Bewegen, Entdecken, Nichts | Schießen, Nahkampf, Ausweichen, Reset |
| **oder 1 lange Aktion** | Springen, Klettern, Vorsichtig bewegen, Unterdrückungsfeuer |

## Ich bin dran | Laufen | Move | move | grün | 4″ | kurz · kein Wurf | Ich will wohin | MOV:4-4 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Daiki Inoue ans Ziel.

| Ich sage | Ich komme |
|---|---|
| 1 × Bewegen | bis 4″ |
| 2 × Bewegen | bis 4″ + 4″ |
| 1 × Bewegen, liegend | bis 2″ |

In passendem Gelände (Terrain) ist dein erster Wert **1″ größer**.

## Ich bin dran | Hindernis | Move / Jump / Climb | jump | grün | ? | erst die Höhe prüfen | Da ist etwas im Weg | - | - | -

| Was ist da? | Was ich tue | Wie weit |
|---|---|---|
| **Niedrig:** nicht höher als deine Silhouette (S 2) | **Bewegen** | 4″ |
| **Höher**, oder eine Lücke | **Springen** | 6″ |
| **Senkrechte Wand** | **Klettern** | 6″ |

## Ich bin dran | Springen | Jump | jump | grün | 6″ | lang · kein Wurf | Ich will springen | - | LANG | -

### So geht's
1. „Springen“ ansagen.
2. Miss höchstens **6″**: weit, hinauf, hinunter oder im Bogen.
3. Am Ziel muss die ganze Base Platz haben.

### Achtung
- Passt die Weite nicht: Daiki Inoue bleibt stehen.
- Keine Deckung während dieses Befehls.
- Liegst du, stehst du durch den Sprung auf.

## Ich bin dran | Klettern | Climb | climb | grün | 6″ | lang · kein Wurf | Ich will hinauf oder hinunter | - | LANG | -

### So geht's
1. Deine Base **berührt** die Wand schon.
2. Miss die Höhe, bis **6″**.
3. Ist oben Platz für die ganze Base, endet die Bewegung dort.

### Achtung
- Reicht ein Befehl nicht, bleibst du an der Wand hängen. Dort keine Deckung.
- An der Wand kannst du **nur weiterklettern** und nicht reagieren.

## Ich bin dran | Vorsichtig bewegen | Cautious Movement | move | blau | 4″ | lang · keine Reaktion | Ich will ungesehen weiter | MOV:4-4 | LANG | -

### Darf ich?
- **Start und Ziel** liegen außerhalb der Sicht aller Feinde und Feindmarker und ihrer Kontrollzone (8″).
- Du bist nicht markiert (Targeted).


### Wirkung
Bis 4″ bewegen, und **niemand darf reagieren**.

## Ich bin dran | Schießen: Submachine Gun | BS Attack | shoot | rot | ≤16 | 3 Würfel | Ich will mit Submachine Gun schießen | BS:13 | KURZ | -

### Darf ich?
- Daiki Inoue **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **16** | 13 |
| 8–16″ | **13** | 10 |
| 16–24″ | **10** | 7 |
| 24–32″ | **7** | 4 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 7 + ARM**, in Deckung +3.

## Ich bin dran | Schießen: Pistol | BS Attack | shoot | rot | ≤16 | 2 Würfel | Ich will mit Pistol schießen | BS:13 | KURZ | waffe-pistole

### Darf ich?
- Daiki Inoue **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **16** | 13 |
| 8–16″ | **13** | 10 |
| 16–24″ | **7** | 4 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 9 + ARM**, in Deckung +3.

## Ich bin dran | Unterdrückungsfeuer | Suppressive Fire | supp | rot | ≤13 | lang · dann 3 Würfel | Ich will einen Weg sperren | BS:13 | LANG | -

### So geht's
1. „Unterdrückungsfeuer“ mit **Submachine Gun** ansagen. Kein Wurf.
2. Marker neben Daiki Inoue legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| bis 16″ | **13** | 10 |
| 16–24″ | **10** | 7 |

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst Daiki Inoue wieder einen Befehl oder reagierst anders.
- Nervenprobe misslungen, Nahkampf, bewusstlos oder kein Lieutenant mehr.

## Ich bin dran | Entdecken | Discover | eye | blau | ≤16 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:13 | KURZ | -

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **16** | **13** |
| 8–32″ | **13** | **10** |
| 32–48″ | **10** | **7** |
| 48–96″ | **7** | **4** |

## Ich bin dran | Nahkampf | CC Attack | cc | orange | ≤17 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:17 | KURZ | -

### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **17** ist ein Treffer.
3. Das Ziel rettet: W20 **≤ 8 + ARM** (CC Weapon).

## Ich bin dran | Hinlegen und Deckung | Prone / Partial Cover | shield | blau | −3 | für den Schützen | Ich will mich schützen | - | - | -

### Deckung
Deine Base berührt Gelände, das dich **teilweise** verdeckt:
- Der Schütze hat **−3**.
- Du rettest mit **+3**.

### Hinlegen und Aufstehen
- Nur am Anfang oder Ende einer Bewegung.
- Liegend läufst du halb so weit (2″).

## Der Feind handelt | Reagieren | ARO | shoot | rot | 1 | Reaktion, kostet nichts | Der Feind tut etwas. Was darf ich? | - | - | -

| Lage | Was geht |
|---|---|
| Daiki Inoue **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤14 | PH-Wurf · dann 2″ | Ich will ausweichen | PH:11 | KURZ | -

### So geht's
1. W20 ≤ **14**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **2″** bewegen.

### Meine Zahl ist nur 11, wenn
- der Feind näher als 8″ ist, ich ihn aber **nicht sehe**, oder
- ich einer Schablone ohne Sicht auf den Schützen ausweiche, oder
- die Schablone von einer Mine oder anderen Falle kommt.

## Der Feind handelt | Reset und Warnen | Reset / Look Out! | reset | blau | ≤13 | WIP-Wurf | Hacker oder ein Freund in Gefahr | WIP:13 | KURZ | -

### Reset: W20 ≤ 13
- Gegen Hacker-Angriffe und gelenkte Schüsse. Du bist nicht hackbar.
- Damit wirst du auch eine **Markierung** los (Zahl 10) oder ein **Festsetzen** IMM-B (Zahl 10).

### Kameraden warnen (Look Out!)
- Du siehst den Feind.
- Deine anderen Figuren würfeln Ausweichen mit **PH −3** und dürfen sich zu ihm drehen.

## Mir passiert etwas | Würfeln | Roll / Face to Face | idle | blau | W20 | gleich oder kleiner gewinnt | Wie wird gewürfelt? | - | - | -

### Normaler Wurf
Niemand hält dagegen: **gleich oder kleiner** als deine Zahl = Erfolg.

### Vergleichswurf
1. Beide würfeln.
2. Fehlwürfe wegräumen.
3. Ein höherer Erfolg streicht die niedrigeren des Gegners.

### Kritisch
Genau deine Zahl: schlägt jeden normalen Wurf. Haben beide einen Kritischen, scheitern beide.

## Mir passiert etwas | Getroffen | Saving Roll | shield | rot | ≤9 | Rettungswurf gegen ein Gewehr | Ich werde getroffen | ARM:2 | - | -

### Retten: 1 W20 je Treffer
Zahl = **Stärke der feindlichen Waffe + ARM 2** (oder BTS 3, wenn die Waffe das verlangt). In Deckung +3.

### Aushalten
| Wunden | Zustand |
|---|---|
| 1 | bewusstlos: liegt, keine Befehle, keine Reaktion |
| 2 | tot |

Bewusstlos: Nur ein Arzt an deiner Base oder eine Sonderregel holt dich zurück.

## Mir passiert etwas | Nervenprobe | Guts Roll | dodge | violett | ≤13 | Guts Roll · WIP | Ich habe den Treffer überstanden | WIP:13 | - | -

### Wann?
Am Ende des Befehls, wenn du retten musstest und noch stehst. Nicht im Nahkampf.

WIP-Wurf ≤ **13**. Erfolg: Du bleibst stehen. Du darfst auch **absichtlich** scheitern.

### Bei Misserfolg: das Erste, was geht
| Wahl | Was du tust |
|---|---|
| 1. | bis 2″ aus der Sicht der Angreifer |
| 2. | sonst bis 2″ in Deckung |
| 3. | sonst hinlegen |

## Ich bin dran | Hacken | Hacking | reset | violett | ≤13 | WIP gegen WIP | Wie hacke ich? | WIP:13 | - | -

### Wohin reiche ich?
- Dein **Hackbereich** ist deine Kontrollzone (8″), auch ohne Sicht.
- Jeder eigene **Repeater** erweitert ihn um seine 8″.
- Durch einen **feindlichen Repeater** erreichst du feindliche Hacker, mit **−3**.

Nur Figuren als Modell, keine Marker. Ist das Ziel markiert, hast du +3. Das Ziel darf immer **Reset** würfeln.

**Deine Programme:** Carbonite, Spotlight, Total Control, Oblivion.

## Ich bin dran | Carbonite | Hacking Program | reset | violett | ≤13 | 2 Würfel · auch als Reaktion | Ich will ein Ziel lahmlegen | WIP:13 | KURZ | -

| Was | Wert |
|---|---|
| Ziel | Hacker oder hackbare Truppe |
| Meine Zahl | **13** |
| Würfel in meinem Zug | **2** |
| Als Reaktion | 1 |
| Das Ziel rettet je Treffer | 2 × W20 ≤ **BTS + 7** |

### Wenn die Rettung misslingt
Das Ziel ist **festgesetzt** (Immobilized-B): nur noch Reset mit −3.

Reichweite: dein Hackbereich. Bei einem Kritischen ein Rettungswurf mehr.

## Ich bin dran | Spotlight | Hacking Program | reset | violett | ≤13 | 2 Würfel · auch als Reaktion | Ich will ein Ziel per Hack markieren | WIP:13 | KURZ | -

| Was | Wert |
|---|---|
| Ziel | jede feindliche Figur |
| Meine Zahl | **13** |
| Würfel in meinem Zug | **2** |
| Als Reaktion | 1 |
| Das Ziel rettet je Treffer | 1 × W20 ≤ **halber BTS + 5** |

### Wenn die Rettung misslingt
Das Ziel ist **markiert** (Targeted): wer angreift, hat +3.

Reichweite: dein Hackbereich. Bei einem Kritischen ein Rettungswurf mehr.

## Ich bin dran | Total Control | Hacking Program | reset | violett | ≤13 | 1 Würfel · auch als Reaktion | Ich will einen TAG übernehmen | WIP:13 | KURZ | -

| Was | Wert |
|---|---|
| Ziel | feindlicher TAG |
| Meine Zahl | **13** |
| Würfel in meinem Zug | **1** |
| Als Reaktion | 1 |
| Das Ziel rettet je Treffer | 2 × W20 ≤ **BTS + 4** |

### Wenn die Rettung misslingt
Das Ziel ist **übernommen** (Possessed).

Reichweite: dein Hackbereich. Bei einem Kritischen ein Rettungswurf mehr.

## Ich bin dran | Oblivion | Hacking Program | reset | violett | ≤13 | 2 Würfel · auch als Reaktion | Ich will ein Ziel abschneiden | WIP:13 | KURZ | -

| Was | Wert |
|---|---|
| Ziel | Hacker oder hackbare Truppe |
| Meine Zahl | **13** |
| Würfel in meinem Zug | **2** |
| Als Reaktion | 1 |
| Das Ziel rettet je Treffer | 1 × W20 ≤ **halber BTS + 4** |

### Wenn die Rettung misslingt
Das Ziel ist **abgeschnitten** (Isolated): keine Befehle aus dem Topf.

Reichweite: dein Hackbereich. Bei einem Kritischen ein Rettungswurf mehr.

## Ich bin dran | Fireteam bilden | Fireteam | move | orange | 3 | Figuren höchstens | Mit wem gehe ich als Team? | - | - | -

**Sayō (Action) Fireteams** (Duo (2), Haris (3)): Tanuki, Jizamurai, Yamabushi, Rui Shi, Shizoku, Aïda Swanson, Ioann Bann.

**Mechazoid Fireteams** (Duo (2)): Mechazoid, Tanuki, Atom Aibōt.

### So geht's
- Beim Aufstellen einen **Anführer** markieren. Später kostet ein neues Team 1 Command-Token.
- **1 regulärer Befehl** aktiviert das ganze Team.
- Alle bleiben in der Kontrollzone (8″) des Anführers.
- Bewegen, Ausweichen und Reset machen alle. Alles andere macht nur der Anführer.

## Ich bin dran | Fireteam Boni | Fireteam Bonuses | shield | orange | + | gelten zusammen | Was bringt mir das Team? | - | - | -

| Stufe | Dafür nötig | Bonus für alle |
|---|---|---|
| 1 | verschiedene Einheiten | ein Befehl für alle |
| 2 | 2 aus derselben Einheit | Schießen: 1 Würfel mehr, 1 streichen |
| 3 | 3 aus derselben Einheit | +3 Entdecken, +1 Ausweichen |

### Das Team endet oder du fliegst raus
- Anführer bewusstlos, tot oder abgeschnitten: Team aufgelöst.
- Du bist weiter als 8″ vom Anführer weg.
- Du gehst in Unterdrückungsfeuer oder wirst zum Marker.
- Du sagst eine andere Reaktion an als das Team.

Zurück kannst du am Ende der nächsten Statusphase, wenn du wieder nah genug bist.

## Mir passiert etwas | Stellvertreter | Number 2 | idle | blau | ✓ | du führst weiter | Der Teamführer fällt aus | - | - | -

Im Fireteam: Fällt der Anführer aus, darfst du sofort neuer Anführer werden. Das Team bleibt bestehen.

## Der Feind handelt | Ausweich-Extra | Dodge | dodge | violett | + | gilt beim Ausweichen | Was kann ich beim Ausweichen extra? | - | - | -

- **+3:** Du hast +3 auf PH (schon eingerechnet).

## Mir passiert etwas | Immunität | Immunity | shield | grün | ✓ | Shock | Wirkt die Spezialmunition? | - | - | -

Gegen **Shock** gilt: Der Treffer zählt wie normale Munition, ohne Sonderwirkung. Bei einem Kritischen machst du den Zusatzwurf trotzdem. Nicht gegen Hackerangriffe.

## Mir passiert etwas | Alter Haudegen | Warhorse | shield | blau | ✓ | bleibt einsatzbereit | Der Lieutenant ist weg | - | - | -

- Du bleibst **regulär**, auch ohne Lieutenant und beim Rückzug.
- Du kannst nicht abgeschnitten (Isolated) werden.
- Schuss-Abzüge von Gegnern (BS Attack −X) wirken nicht.

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Dodge (+3)
- Warhorse
- Immunity (Shock)
- Number 2
- Terrain (Total)
- Hacker

### Ausrüstung
- Hacking Device

### Weitere Waffen
- Pitcher
- Disco Baller
- CC Weapon

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
