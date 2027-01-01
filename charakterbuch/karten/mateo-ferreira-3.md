# Mateo Ferreira: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Mateo Ferreira
Nr: 80
Listen: Band 2 Mission 3 Kestrel 150; Band 2 Mission 3 Kestrel 300; Band 3 Mission 4 Gaeste 150; Band 3 Mission 4 Gaeste 300
Unterzeile: Kestrel Colonial Force · Bca Magistrates
Ausweis: mateo-ferreira-ausweis
Rolle: Bca-Magistrat | Spricht Recht, wo andere befehlen.
Rolle: Waffen-Tipp | Stun Pistol stoppt, Combi Rifle trifft. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 4-4 | Inch
Wert: BS | 12 | Schuss
Wert: PH | 10 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 1 | Panzer
Klein: CC 15 · BTS 3 · VITA 1 · S 2 · 17 Pkt · 0 SWC
Waffe: waffe-combi-rifle | Combi Rifle · 3 Würfel | g 1 15 0–16″ ; y 1 9 16–32″ ; o 1 6 32–48″ ; x 1 ✕ weiter
Waffe: - | Heavy Pistol · 2 Würfel | g 1 15 0–8″ ; y 1 12 8–16″ ; o 1 6 16–24″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Combi Rifle ≤ 7 + ARM · Heavy Pistol ≤ 6 + ARM

@Zug
Titel: Dein Zug
Unterzeile: Mateo Ferreira · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 4″ | 2 × Move: 4″ + 4″ | MOV 4-4
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | Combi Rifle | BS Attack | rot | ≤15 | 0–16″ · 3 Würfel | BS 12 | waffe-combi-rifle
Kachel: shoot | Heavy Pistol | BS Attack | rot | ≤15 | 0–8″ · 2 Würfel | BS 12 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤15 | nur Base an Base | CC 15
Kachel: dodge | Ausweichen | Dodge | violett | ≤10 | dann 2″ weg | PH 10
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
Kachel: dodge | Ausweichen | Dodge | violett | ≤10 | dann 2″ weg | PH 10
Kachel: shoot | Combi Rifle | BS Attack | rot | ≤15 | 0–16″ · 1 Würfel | BS 12 | waffe-combi-rifle
Kachel: shoot | Heavy Pistol | BS Attack | rot | ≤15 | 0–8″ · 1 Würfel | BS 12 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤15 | nur Base an Base | CC 15
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤8 | gegen Gewehr, Deckung 11 | ARM 1
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Mateo Ferreira.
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
3. Stell Mateo Ferreira ans Ziel.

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
- Passt die Weite nicht: Mateo Ferreira bleibt stehen.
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

## Ich bin dran | Schießen: Combi Rifle | BS Attack | shoot | rot | ≤15 | 3 Würfel | Ich will mit Combi Rifle schießen | BS:12 | KURZ | waffe-combi-rifle

### Darf ich?
- Mateo Ferreira **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–16″ | **15** | 12 |
| 16–32″ | **9** | 6 |
| 32–48″ | **6** | 3 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 7 + ARM**, in Deckung +3.

## Ich bin dran | Schießen: Heavy Pistol | BS Attack | shoot | rot | ≤15 | 2 Würfel | Ich will mit Heavy Pistol schießen | BS:12 | KURZ | -

### Darf ich?
- Mateo Ferreira **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **15** | 12 |
| 8–16″ | **12** | 9 |
| 16–24″ | **6** | 3 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 6 + ARM**, in Deckung +3.

## Ich bin dran | Unterdrückungsfeuer | Suppressive Fire | supp | rot | ≤12 | lang · dann 3 Würfel | Ich will einen Weg sperren | BS:12 | LANG | -

### So geht's
1. „Unterdrückungsfeuer“ mit **Combi Rifle** ansagen. Kein Wurf.
2. Marker neben Mateo Ferreira legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| bis 16″ | **12** | 9 |
| 16–24″ | **9** | 6 |

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst Mateo Ferreira wieder einen Befehl oder reagierst anders.
- Nervenprobe misslungen, Nahkampf, bewusstlos oder kein Lieutenant mehr.

## Ich bin dran | Entdecken | Discover | eye | blau | ≤16 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:13 | KURZ | -

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **16** | **13** |
| 8–32″ | **13** | **10** |
| 32–48″ | **10** | **7** |
| 48–96″ | **7** | **4** |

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
| Mateo Ferreira **sieht** ihn | alles auf der Reaktionskarte |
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

## Mir passiert etwas | Getroffen | Saving Roll | shield | rot | ≤8 | Rettungswurf gegen ein Gewehr | Ich werde getroffen | ARM:1 | - | -

### Retten: 1 W20 je Treffer
Zahl = **Stärke der feindlichen Waffe + ARM 1** (oder BTS 3, wenn die Waffe das verlangt). In Deckung +3.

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

## Ich bin dran | Fireteam bilden | Fireteam | move | orange | 5 | Figuren höchstens | Mit wem gehe ich als Team? | - | - | -

**FENNECS Fireteam** (Haris (3), Core (3 bis 5)): Fennec, Black A.I.R., Griffin, Magistrate, Maximus Agent, Indigo.

**COLCORP Fireteams** (Duo (2), Haris (3)): Magistrate, Jackal, Beasthunter.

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

## Ich bin dran | Teammeister | FT Master | idle | blau | +2″ | oder alle regulär | Was bringe ich dem Team? | - | - | -

Im Fireteam sind alle Mitglieder **regulär**. Sind sie es schon, darf das Team bis **10″** von dir entfernt sein.

Gilt für: Jackals.

## Ich bin dran | Spezialist | Specialist Operative | idle | blau | ✓ | für Missionsziele | Darf ich das Missionsziel bedienen? | - | - | -

In Missionen zählst du als **Spezialist**.

## Mir passiert etwas | Gegenspionage | Counterintelligence | idle | blau | 1 | Befehl statt mehr | Der Gegner stört meine Befehle | - | - | -

Stört der Gegner eure Befehle mit einem Command-Token, verliert ihr nur **einen**. Gilt, solange du auf dem Tisch stehst.

## Ich bin dran | Gesichtsprüfung | Biometric Visor | eye | blau | 0 | Abzug gegen Verkleidete | Ist das wirklich ein Freund? | - | - | -

Gegen Verkleidete (Impersonation-1) hast du keinen Abzug. Ihr Überraschungsangriff wirkt nicht, wenn du sie siehst.

## Mir passiert etwas | Immunität | Immunity | shield | grün | ✓ | Shock | Wirkt die Spezialmunition? | - | - | -

Gegen **Shock** gilt: Der Treffer zählt wie normale Munition, ohne Sonderwirkung. Bei einem Kritischen machst du den Zusatzwurf trotzdem. Nicht gegen Hackerangriffe.

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Counterintelligence
- FT Master (Jackals)
- Immunity (Shock)
- Specialist Operative

### Ausrüstung
- Biometric Visor

### Weitere Waffen
- Nanopulser
- Stun Pistol (+1B)
- CC Weapon

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
