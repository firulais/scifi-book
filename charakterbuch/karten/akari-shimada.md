# Akari Shimada: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Akari Shimada
Nr: 47
Listen: Band 2 Mission 1 Shindenbutai 150; Band 2 Mission 1 Shindenbutai 300; Band 2 Mission 2 Shindenbutai 150; Band 2 Mission 2 Shindenbutai 300; Band 2 Mission 3 Shindenbutai 150; Band 2 Mission 3 Shindenbutai 300; Band 2 Mission 4 Shindenbutai 150; Band 2 Mission 4 Shindenbutai 300; Band 2 Mission 5 Shindenbutai 150; Band 2 Mission 5 Shindenbutai 300
Unterzeile: Shindenbutai · Senku Troops · Lieutenant
Ausweis: akari-shimada-ausweis
Rolle: Kommandantin | Führt die Shindenbutai auf Shinju.
Rolle: Waffentipp | Combi Rifle fern, Pistole/Klinge nah. | shield
Rolle: ★ Lieutenant | +1 eigener Befehl.
Wert: MOV | 4-4 | Inch
Wert: BS | 11 | Schuss
Wert: PH | 10 | Körper
Wert: WIP | 12 | Kopf
Wert: ARM | 0 | Panzer
Klein: CC 15 · BTS 3 · VITA 1 · S 2 · 9 Pkt · 0,5 SWC
Waffe: waffe-combi-rifle | Combi Rifle · 3 Würfel | g 1 14 0–16″ ; o 1 8 16–32″ ; o 1 5 32–48″ ; x 1 ✕ weiter
Waffe: waffe-pistole | Pistol · 2 Würfel | g 1 14 0–8″ ; y 1 11 8–16″ ; o 1 5 16–24″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Combi Rifle ≤ 7 + ARM · Pistol ≤ 9 + ARM

@Zug
Titel: Dein Zug
Unterzeile: Akari Shimada · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 4″ | 2 × Move: 4″ + 4″ | MOV 4-4
Kachel: eye | Entdecken | Discover | blau | ≤15 | bis 8″ | WIP 12
Kachel: shoot | Combi Rifle | BS Attack | rot | ≤14 | 0–16″ · 3 Würfel | BS 11 | waffe-combi-rifle
Kachel: shoot | Pistol | BS Attack | rot | ≤14 | 0–8″ · 2 Würfel | BS 11 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤15 | nur Base an Base | CC 15
Kachel: dodge | Ausweichen | Dodge | violett | ≤10 | dann 2″ weg | PH 10
Kachel: reset | Reset | Reset | blau | ≤12 | gegen Hacker | WIP 12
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
Kachel: dodge | Ausweichen | Dodge | violett | ≤10 | dann 2″ weg | PH 10
Kachel: shoot | Combi Rifle | BS Attack | rot | ≤14 | 0–16″ · 1 Würfel | BS 11 | waffe-combi-rifle
Kachel: shoot | Pistol | BS Attack | rot | ≤14 | 0–8″ · 1 Würfel | BS 11 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤15 | nur Base an Base | CC 15
Kachel: eye | Entdecken | Discover | blau | ≤15 | bis 8″ | WIP 12
Kachel: reset | Reset | Reset | blau | ≤12 | gegen Hacker | WIP 12
Kachel: shield | Getroffen | Saving Roll | blau | ≤7 | gegen Gewehr, Deckung 10 | ARM 0
Band: Akari Shimada fällt?
Warnung: Nächster Zug: kein gemeinsamer Befehlspool. Am Zugende neuer Lieutenant.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Akari Shimada.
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
3. Stell Akari Shimada ans Ziel.

| Ich sage | Ich komme |
|---|---|
| 1 × Bewegen | bis 4″ |
| 2 × Bewegen | bis 4″ + 4″ |
| 1 × Bewegen, liegend | bis 2″ |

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
- Passt die Weite nicht: Akari Shimada bleibt stehen.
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

## Ich bin dran | Schießen: Combi Rifle | BS Attack | shoot | rot | ≤14 | 3 Würfel | Ich will mit Combi Rifle schießen | BS:11 | KURZ | waffe-combi-rifle

### Darf ich?
- Akari Shimada **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–16″ | **14** | 11 |
| 16–32″ | **8** | 5 |
| 32–48″ | **5** | 2 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 7 + ARM**, in Deckung +3.

## Ich bin dran | Schießen: Pistol | BS Attack | shoot | rot | ≤14 | 2 Würfel | Ich will mit Pistol schießen | BS:11 | KURZ | waffe-pistole

### Darf ich?
- Akari Shimada **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **14** | 11 |
| 8–16″ | **11** | 8 |
| 16–24″ | **5** | 2 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 9 + ARM**, in Deckung +3.

## Ich bin dran | Unterdrückungsfeuer | Suppressive Fire | supp | rot | ≤11 | lang · dann 3 Würfel | Ich will einen Weg sperren | BS:11 | LANG | -

### So geht's
1. „Unterdrückungsfeuer“ mit **Combi Rifle** ansagen. Kein Wurf.
2. Marker neben Akari Shimada legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| bis 16″ | **11** | 8 |
| 16–24″ | **8** | 5 |

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst Akari Shimada wieder einen Befehl oder reagierst anders.
- Nervenprobe misslungen, Nahkampf, bewusstlos oder kein Lieutenant mehr.

## Ich bin dran | Entdecken | Discover | eye | blau | ≤15 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:12 | KURZ | -

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **15** | **12** |
| 8–32″ | **12** | **9** |
| 32–48″ | **9** | **6** |
| 48–96″ | **6** | **3** |

## Ich bin dran | Nahkampf | CC Attack | cc | orange | ≤15 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:15 | KURZ | -

### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **15** ist ein Treffer.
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
| Akari Shimada **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤10 | PH-Wurf · dann 2″ | Ich will ausweichen | PH:10 | KURZ | -

### So geht's
1. W20 ≤ **10**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **2″** bewegen.

### Meine Zahl ist nur 7, wenn
- der Feind näher als 8″ ist, ich ihn aber **nicht sehe**, oder
- ich einer Schablone ohne Sicht auf den Schützen ausweiche, oder
- die Schablone von einer Mine oder anderen Falle kommt.

## Der Feind handelt | Reset und Warnen | Reset / Look Out! | reset | blau | ≤12 | WIP-Wurf | Hacker oder ein Freund in Gefahr | WIP:12 | KURZ | -

### Reset: W20 ≤ 12
- Gegen Hacker-Angriffe und gelenkte Schüsse. Du bist nicht hackbar.
- Damit wirst du auch eine **Markierung** los (Zahl 9) oder ein **Festsetzen** IMM-B (Zahl 9).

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

## Mir passiert etwas | Getroffen | Saving Roll | shield | rot | ≤7 | Rettungswurf gegen ein Gewehr | Ich werde getroffen | ARM:0 | - | -

### Retten: 1 W20 je Treffer
Zahl = **Stärke der feindlichen Waffe + ARM 0** (oder BTS 3, wenn die Waffe das verlangt). In Deckung +3.

### Aushalten
| Wunden | Zustand |
|---|---|
| 1 | bewusstlos: liegt, keine Befehle, keine Reaktion |
| 2 | tot |

Bewusstlos: Nur ein Arzt an deiner Base oder eine Sonderregel holt dich zurück.

## Mir passiert etwas | Nervenprobe | Guts Roll | dodge | violett | ≤12 | Guts Roll · WIP | Ich habe den Treffer überstanden | WIP:12 | - | -

### Wann?
Am Ende des Befehls, wenn du retten musstest und noch stehst. Nicht im Nahkampf.

**Courage:** Du darfst ohne Wurf bestehen und stehen bleiben. Sonst WIP-Wurf ≤ **12**.

### Bei Misserfolg: das Erste, was geht
| Wahl | Was du tust |
|---|---|
| 1. | bis 2″ aus der Sicht der Angreifer |
| 2. | sonst bis 2″ in Deckung |
| 3. | sonst hinlegen |

## Mir passiert etwas | Akari Shimada als Lieutenant | Lieutenant | idle | orange | +1 | eigener Befehl | Was, wenn Akari Shimada fällt? | - | - | -

### Solange du stehst
1 zusätzlicher Befehl, nur für Akari Shimada.

### Wenn du fällst
- Im nächsten Zug sind alle Figuren **irregulär**: kein gemeinsamer Befehlstopf.
- Am Ende dieses Zuges bestimmst du einen neuen Lieutenant.

## Ich bin dran | Fireteam bilden | Fireteam | move | orange | 5 | Figuren höchstens | Mit wem gehe ich als Team? | - | - | -

**Senku Fireteams** (Haris (3), Core (3 bis 5)): Senku, Jizamurai, Hatamoto, Taguraidā, Kaizoku.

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
| 4 | 4 aus derselben Einheit | +1 BS |
| 5 | 5 aus derselben Einheit | Sixth Sense |

### Das Team endet oder du fliegst raus
- Anführer bewusstlos, tot oder abgeschnitten: Team aufgelöst.
- Du bist weiter als 8″ vom Anführer weg.
- Du gehst in Unterdrückungsfeuer oder wirst zum Marker.
- Du sagst eine andere Reaktion an als das Team.

Zurück kannst du am Ende der nächsten Statusphase, wenn du wieder nah genug bist.

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Courage

### Weitere Waffen
- CC Weapon

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
