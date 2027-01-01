# Ken Watanabe: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Ken Watanabe
Nr: 145
Listen: Band 2 Mission 3 Shindenbutai 150; Band 2 Mission 3 Shindenbutai 300
Unterzeile: Shindenbutai · Jizamurai Hanryodan
Ausweis: ken-watanabe-ausweis
Rolle: Miliz-Samurai | Verteidigt ruhig sein Heimatviertel.
Rolle: Nahkampf-Tipp | Mit der Maschinenpistole vorrücken. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 6-2 | Inch
Wert: BS | 12 | Schuss
Wert: PH | 13 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 3 | Panzer
Klein: CC 23 · BTS 3 · VITA 1 · S 2 · 22 Pkt · 0 SWC
Waffe: - | Submachine Gun · 3 Würfel | g 1 15 0–8″ ; y 1 12 8–16″ ; y 1 9 16–24″ ; o 1 6 24–32″ ; x 1 ✕ weiter
Waffe: waffe-pistole | Pistol · 2 Würfel | g 1 15 0–8″ ; y 1 12 8–16″ ; o 1 6 16–24″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Submachine Gun ≤ 7 + ARM · Pistol ≤ 9 + ARM

@Zug
Titel: Dein Zug
Unterzeile: Ken Watanabe · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 6″ | 2 × Move: 6″ + 2″ | MOV 6-2
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | Submachine Gun | BS Attack | rot | ≤15 | 0–8″ · 3 Würfel | BS 12 | -
Kachel: shoot | Pistol | BS Attack | rot | ≤15 | 0–8″ · 2 Würfel | BS 12 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤26 | nur Base an Base | CC 23
Kachel: dodge | Ausweichen | Dodge | violett | ≤16 | dann 4″ weg | PH 13
Kachel: climb | Klettern | Climb | grün | 8″ | auch mit Schuss | MOV 6-2
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Lang: move | Vorsichtig | Cautious Move | blau | 6″ | ungesehen
Lang: jump | Springen | Jump | grün | 8″ | über Lücken
Lang: supp | Sperrfeuer | Suppressive Fire | rot | 3 W | bis 24″
Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset

@Reaktion
Titel: Reaktion!
Unterzeile: Feind handelt · du wählst 1 · kostet nichts
Schritte: Siehst du ihn? ; Wähle 1 ; Würfeln
Kachel: idle | Nichts | Idle | grau | — | nicht auffallen | -
Kachel: dodge | Ausweichen | Dodge | violett | ≤16 | dann 4″ weg | PH 13
Kachel: shoot | Submachine Gun | BS Attack | rot | ≤15 | 0–8″ · 1 Würfel | BS 12 | -
Kachel: shoot | Pistol | BS Attack | rot | ≤15 | 0–8″ · 1 Würfel | BS 12 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤26 | nur Base an Base | CC 23
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤10 | gegen Gewehr, Deckung 13 | ARM 3
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Ken Watanabe.
2. Sag die **1. Aktion** an. Bei Bewegung: Figur ans Ziel stellen.
3. Der Gegner sagt seine **Reaktion (ARO)** an.
4. Sag die **2. Aktion** an.
5. Jetzt erst messen, würfeln, Wirkung anwenden.

### Was ich kombinieren darf
| 1. Aktion | 2. Aktion |
|---|---|
| Bewegen, Entdecken, Nichts | Bewegen, Entdecken, Nichts |
| Bewegen, Entdecken, Nichts | Schießen, Nahkampf, Ausweichen, Reset |
| **oder 1 lange Aktion** | Springen, Vorsichtig bewegen, Unterdrückungsfeuer |

## Ich bin dran | Laufen | Move | move | grün | 6″ | kurz · kein Wurf | Ich will wohin | MOV:6-2 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Ken Watanabe ans Ziel.

| Ich sage | Ich komme |
|---|---|
| 1 × Bewegen | bis 6″ |
| 2 × Bewegen | bis 6″ + 2″ |
| 1 × Bewegen, liegend | bis 3″ |

## Ich bin dran | Hindernis | Move / Jump / Climb | jump | grün | ? | erst die Höhe prüfen | Da ist etwas im Weg | - | - | -

| Was ist da? | Was ich tue | Wie weit |
|---|---|---|
| **Niedrig:** nicht höher als deine Silhouette (S 2) | **Bewegen** | 6″ |
| **Höher**, oder eine Lücke | **Springen** | 8″ |
| **Senkrechte Wand** | **Klettern** | 8″ |

## Ich bin dran | Springen | Jump | jump | grün | 8″ | lang · kein Wurf | Ich will springen | - | LANG | -

### So geht's
1. „Springen“ ansagen.
2. Miss höchstens **8″**: weit, hinauf, hinunter oder im Bogen.
3. Am Ziel muss die ganze Base Platz haben.

### Achtung
- Passt die Weite nicht: Ken Watanabe bleibt stehen.
- Keine Deckung während dieses Befehls.
- Liegst du, stehst du durch den Sprung auf.

## Ich bin dran | Klettern | Climb | climb | grün | 8″ | kurz · auch mit Schuss | Ich will hinauf oder hinunter | - | KURZ | -

### So geht's
1. Deine Base **berührt** die Wand schon.
2. Miss die Höhe, bis **8″**.
3. Ist oben Platz für die ganze Base, endet die Bewegung dort.

### Achtung
- Reicht ein Befehl nicht, bleibst du an der Wand hängen. Dort keine Deckung.
- **Climbing Plus:** Du darfst an der Wand schießen und reagieren.

## Ich bin dran | Vorsichtig bewegen | Cautious Movement | move | blau | 6″ | lang · keine Reaktion | Ich will ungesehen weiter | MOV:6-2 | LANG | -

### Darf ich?
- **Start und Ziel** liegen außerhalb der Sicht aller Feinde und Feindmarker.
- Du bist nicht markiert (Targeted).

**Stealth:** Kontrollzonen und Hackbereiche der Feinde stören nicht.

### Wirkung
Bis 6″ bewegen, und **niemand darf reagieren**.

## Ich bin dran | Schießen: Submachine Gun | BS Attack | shoot | rot | ≤15 | 3 Würfel | Ich will mit Submachine Gun schießen | BS:12 | KURZ | -

### Darf ich?
- Ken Watanabe **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **15** | 12 |
| 8–16″ | **12** | 9 |
| 16–24″ | **9** | 6 |
| 24–32″ | **6** | 3 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 7 + ARM**, in Deckung +3.

## Ich bin dran | Schießen: Pistol | BS Attack | shoot | rot | ≤15 | 2 Würfel | Ich will mit Pistol schießen | BS:12 | KURZ | waffe-pistole

### Darf ich?
- Ken Watanabe **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **15** | 12 |
| 8–16″ | **12** | 9 |
| 16–24″ | **6** | 3 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 9 + ARM**, in Deckung +3.

## Ich bin dran | Unterdrückungsfeuer | Suppressive Fire | supp | rot | ≤12 | lang · dann 3 Würfel | Ich will einen Weg sperren | BS:12 | LANG | -

### So geht's
1. „Unterdrückungsfeuer“ mit **Submachine Gun** ansagen. Kein Wurf.
2. Marker neben Ken Watanabe legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| bis 16″ | **12** | 9 |
| 16–24″ | **9** | 6 |

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst Ken Watanabe wieder einen Befehl oder reagierst anders.
- Nervenprobe misslungen, Nahkampf, bewusstlos oder kein Lieutenant mehr.

## Ich bin dran | Entdecken | Discover | eye | blau | ≤16 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:13 | KURZ | -

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **16** | **13** |
| 8–32″ | **13** | **10** |
| 32–48″ | **10** | **7** |
| 48–96″ | **7** | **4** |

## Ich bin dran | Nahkampf | CC Attack | cc | orange | ≤26 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:23 | KURZ | -

### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **26** ist ein Treffer. Dein Gegner hat −3 (Martial Arts).
3. Das Ziel rettet: W20 **≤ 8 + ARM, 2 Würfe** (DA CC Weapon).

## Ich bin dran | Hinlegen und Deckung | Prone / Partial Cover | shield | blau | −3 | für den Schützen | Ich will mich schützen | - | - | -

### Deckung
Deine Base berührt Gelände, das dich **teilweise** verdeckt:
- Der Schütze hat **−3**.
- Du rettest mit **+3**.

**Mimetism:** Wer auf dich schießt oder dich entdecken will, hat **−3**.

### Hinlegen und Aufstehen
- Nur am Anfang oder Ende einer Bewegung.
- Liegend läufst du halb so weit (3″).

## Der Feind handelt | Reagieren | ARO | shoot | rot | 1 | Reaktion, kostet nichts | Der Feind tut etwas. Was darf ich? | - | - | -

| Lage | Was geht |
|---|---|
| Ken Watanabe **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤16 | PH-Wurf · dann 4″ | Ich will ausweichen | PH:13 | KURZ | -

### So geht's
1. W20 ≤ **16**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **4″** bewegen.

### Meine Zahl ist nur 13, wenn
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

## Mir passiert etwas | Getroffen | Saving Roll | shield | rot | ≤10 | Rettungswurf gegen ein Gewehr | Ich werde getroffen | ARM:3 | - | -

### Retten: 1 W20 je Treffer
Zahl = **Stärke der feindlichen Waffe + ARM 3** (oder BTS 3, wenn die Waffe das verlangt). In Deckung +3.

### Aushalten
| Wunden | Zustand |
|---|---|
| 1 | bewusstlos: liegt, keine Befehle, keine Reaktion |
| 2 | tot |

Bewusstlos: Nur ein Arzt an deiner Base oder eine Sonderregel holt dich zurück.

## Mir passiert etwas | Nervenprobe | Guts Roll | dodge | violett | ≤13 | Guts Roll · WIP | Ich habe den Treffer überstanden | WIP:13 | - | -

### Wann?
Am Ende des Befehls, wenn du retten musstest und noch stehst. Nicht im Nahkampf.

**Courage:** Du darfst ohne Wurf bestehen und stehen bleiben. Sonst WIP-Wurf ≤ **13**.

### Bei Misserfolg: das Erste, was geht
| Wahl | Was du tust |
|---|---|
| 1. | bis 2″ aus der Sicht der Angreifer |
| 2. | sonst bis 2″ in Deckung |
| 3. | sonst hinlegen |

## Ich bin dran | Fireteam bilden | Fireteam | move | orange | 5 | Figuren höchstens | Mit wem gehe ich als Team? | - | - | -

**Senku Fireteams** (Haris (3), Core (3 bis 5)): Senku, Jizamurai, Hatamoto, Taguraidā, Kaizoku.

**Bushi-tai Fireteams** (Duo (2), Haris (3), Core (3 bis 5)): Jizamurai, Hatamoto, Shizoku, Yamabushi.

**Sayō (Action) Fireteams** (Duo (2), Haris (3)): Tanuki, Jizamurai, Yamabushi, Rui Shi, Shizoku, Aïda Swanson, Ioann Bann.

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

## Ich bin dran | Kampfkunst | Martial Arts L3 | cc | orange | ≤26 | Nahkampf | Wie kämpfe ich am Feind? | - | - | -

| Was | Wirkung |
|---|---|
| Meine Zahl | **26** |
| Der Gegner | **−3** |
| Würfel | 1 Würfel mehr, 1 streichen |

Gilt in deinem Zug und beim Reagieren.

## Der Feind handelt | Kampfinstinkt | Combat Instinct | eye | blau | 0 | Überraschungsabzug | Jemand überrascht mich | - | - | -

Du ignorierst den Abzug von **Überraschungsangriffen**. Schleichen hilft nicht gegen dich.

## Ich bin dran | Schleichen | Stealth | move | grün | ✓ | nur in deinem Zug | Ich will unbemerkt näher | - | - | -

- Bei Bewegen oder Nichts reagiert nur, wer dich **sieht**.
- Vorsichtig bewegen geht auch in feindlichen Kontrollzonen und Hackbereichen.
- Nicht gegen Sixth Sense, Combat Instinct oder Minen. Nicht, wenn du markiert bist.

## Der Feind handelt | Tarnanzug | Mimetism | eye | grün | −3 | für den Schützen | Wie schwer bin ich zu treffen? | - | - | -

Wer auf dich schießt oder dich entdecken will, hat **−3**. Im Nahkampf hilft das nicht.

## Der Feind handelt | Ausweich-Extra | Dodge | dodge | violett | + | gilt beim Ausweichen | Was kann ich beim Ausweichen extra? | - | - | -

- **+3:** Du hast +3 auf PH (schon eingerechnet).
- **+2″:** Nach dem Ausweichen darfst du weiter laufen als sonst (schon eingerechnet).

## Mir passiert etwas | Immunität | Immunity | shield | grün | ✓ | Shock | Wirkt die Spezialmunition? | - | - | -

Gegen **Shock** gilt: Der Treffer zählt wie normale Munition, ohne Sonderwirkung. Bei einem Kritischen machst du den Zusatzwurf trotzdem. Nicht gegen Hackerangriffe.

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Martial Arts L3
- Courage
- Dodge (+3)
- Dodge (+2″)
- Immunity (Shock)
- Combat Instinct
- Mimetism (-3)
- Stealth
- Climbing Plus

### Weitere Waffen
- DA CC Weapon (PS=5)

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
