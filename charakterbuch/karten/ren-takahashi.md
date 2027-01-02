# Ren Takahashi: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Ren Takahashi
Nr: 150
Listen: Band 2 Mission 2 Shindenbutai 300; Band 2 Mission 5 Shindenbutai 300
Unterzeile: Shindenbutai · Shizoku Kōgeki-Tai
Ausweis: ren-takahashi-ausweis
Rolle: Shizoku-Kämpfer | Kämpfer aus verarmter Shizoku-Familie.
Rolle: Feuer und Klinge | Fern feuern, nah mit Klinge zuschlagen. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 6-2 | Inch
Wert: BS | 13 | Schuss
Wert: PH | 14 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 5 | Panzer
Klein: CC 22 · BTS 6 · VITA 2 · S 2 · 43 Pkt · 1,5 SWC
Waffe: - | AP Heavy Machine Gun · 4 Würfel | y 1 10 0–8″ ; g 1 13 8–16″ ; g 1 16 16–32″ ; y 1 10 32–48″ ; x 1 ✕ weiter
Waffe: waffe-pistole | Pistol · 2 Würfel | g 1 16 0–8″ ; g 1 13 8–16″ ; o 1 7 16–24″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: AP Heavy Machine Gun ≤ 5 + ARM/2 · Pistol ≤ 9 + ARM

@Zug
Titel: Dein Zug
Unterzeile: Ren Takahashi · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 6″ | 2 × Move: 6″ + 2″ | MOV 6-2
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | AP Heavy Machine Gun | BS Attack | rot | ≤16 | 16–32″ · 4 Würfel | BS 13 | -
Kachel: shoot | Pistol | BS Attack | rot | ≤16 | 0–8″ · 2 Würfel | BS 13 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤25 | nur Base an Base | CC 22
Kachel: dodge | Ausweichen | Dodge | violett | ≤14 | dann 4″ weg | PH 14
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: idle | Nichts | Idle | grau | — | stehen bleiben | -
Lang: move | Vorsichtig | Cautious Move | blau | 6″ | ungesehen
Lang: jump | Springen | Jump | grün | 8″ | über Lücken
Lang: climb | Klettern | Climb | grün | 8″ | Wände hoch
Lang: supp | Sperrfeuer | Suppressive Fire | rot | 3 W | bis 24″
Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset

@Reaktion
Titel: Reaktion!
Unterzeile: Feind handelt · du wählst 1 · kostet nichts
Schritte: Siehst du ihn? ; Wähle 1 ; Würfeln
Kachel: idle | Nichts | Idle | grau | — | nicht auffallen | -
Kachel: dodge | Ausweichen | Dodge | violett | ≤14 | dann 4″ weg | PH 14
Kachel: shoot | AP Heavy Machine Gun | BS Attack | rot | ≤16 | 16–32″ · 1 Würfel | BS 13 | -
Kachel: shoot | Pistol | BS Attack | rot | ≤16 | 0–8″ · 1 Würfel | BS 13 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤25 | nur Base an Base | CC 22
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤12 | gegen Gewehr, Deckung 15 | ARM 5
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Ren Takahashi.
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

## Ich bin dran | Laufen | Move | move | grün | 6″ | kurz · kein Wurf | Ich will wohin | MOV:6-2 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Ren Takahashi ans Ziel.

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
- Passt die Weite nicht: Ren Takahashi bleibt stehen.
- Keine Deckung während dieses Befehls.
- Liegst du, stehst du durch den Sprung auf.

## Ich bin dran | Klettern | Climb | climb | grün | 8″ | lang · kein Wurf | Ich will hinauf oder hinunter | - | LANG | -

### So geht's
1. Deine Base **berührt** die Wand schon.
2. Miss die Höhe, bis **8″**.
3. Ist oben Platz für die ganze Base, endet die Bewegung dort.

### Achtung
- Reicht ein Befehl nicht, bleibst du an der Wand hängen. Dort keine Deckung.
- An der Wand kannst du **nur weiterklettern** und nicht reagieren.

## Ich bin dran | Vorsichtig bewegen | Cautious Movement | move | blau | 6″ | lang · keine Reaktion | Ich will ungesehen weiter | MOV:6-2 | LANG | -

### Darf ich?
- **Start und Ziel** liegen außerhalb der Sicht aller Feinde und Feindmarker.
- Du bist nicht markiert (Targeted).

**Stealth:** Kontrollzonen und Hackbereiche der Feinde stören nicht.

### Wirkung
Bis 6″ bewegen, und **niemand darf reagieren**.

## Ich bin dran | Schießen: AP Heavy Machine Gun | BS Attack | shoot | rot | ≤16 | 4 Würfel | Ich will mit AP Heavy Machine Gun schießen | BS:13 | KURZ | -

### Darf ich?
- Ren Takahashi **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **10** | 7 |
| 8–16″ | **13** | 10 |
| 16–32″ | **16** | 13 |
| 32–48″ | **10** | 7 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 5 + ARM/2**, in Deckung +3.

## Ich bin dran | Schießen: Pistol | BS Attack | shoot | rot | ≤16 | 2 Würfel | Ich will mit Pistol schießen | BS:13 | KURZ | waffe-pistole

### Darf ich?
- Ren Takahashi **sieht** das Ziel und ist nicht im Nahkampf.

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
1. „Unterdrückungsfeuer“ mit **AP Heavy Machine Gun** ansagen. Kein Wurf.
2. Marker neben Ren Takahashi legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| bis 16″ | **13** | 10 |
| 16–24″ | **10** | 7 |

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst Ren Takahashi wieder einen Befehl oder reagierst anders.
- Nervenprobe misslungen, Nahkampf, bewusstlos oder kein Lieutenant mehr.

## Ich bin dran | Entdecken | Discover | eye | blau | ≤16 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:13 | KURZ | -

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **16** | **13** |
| 8–32″ | **13** | **10** |
| 32–48″ | **10** | **7** |
| 48–96″ | **7** | **4** |

## Ich bin dran | Nahkampf | CC Attack | cc | orange | ≤25 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:22 | KURZ | -

### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **25** ist ein Treffer. Dein Gegner hat −3 (Martial Arts).
3. Das Ziel rettet: W20 **≤ 8 + ARM/2, 2 Würfe** (AP + DA CC Weapon).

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
| Ren Takahashi **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤14 | PH-Wurf · dann 4″ | Ich will ausweichen | PH:14 | KURZ | -

### So geht's
1. W20 ≤ **14**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **4″** bewegen.

### Meine Zahl ist nur 11, wenn
- der Feind näher als 8″ ist, ich ihn aber **nicht sehe**, oder
- ich einer Schablone ohne Sicht auf den Schützen ausweiche, oder
- die Schablone von einer Mine oder anderen Falle kommt.

## Der Feind handelt | Reset und Warnen | Reset / Look Out! | reset | blau | ≤13 | WIP-Wurf | Hacker oder ein Freund in Gefahr | WIP:13 | KURZ | -

### Reset: W20 ≤ 13
- Gegen Hacker-Angriffe und gelenkte Schüsse. Du bist **hackbar**.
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

## Mir passiert etwas | Getroffen | Saving Roll | shield | rot | ≤12 | Rettungswurf gegen ein Gewehr | Ich werde getroffen | ARM:5 | - | -

### Retten: 1 W20 je Treffer
Zahl = **Stärke der feindlichen Waffe + ARM 5** (oder BTS 6, wenn die Waffe das verlangt). In Deckung +3.

### Aushalten
| Wunden | Zustand |
|---|---|
| 2 | bewusstlos: liegt, keine Befehle, keine Reaktion |
| 3 | tot |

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

## Ich bin dran | Kampfkunst | Martial Arts L3 | cc | orange | ≤25 | Nahkampf | Wie kämpfe ich am Feind? | - | - | -

| Was | Wirkung |
|---|---|
| Meine Zahl | **25** |
| Der Gegner | **−3** |
| Würfel | 1 Würfel mehr, 1 streichen |

Gilt in deinem Zug und beim Reagieren.

## Ich bin dran | Berserker | Berserk | cc | orange | ! | lang · Lauf und Schlag | Ich stürme auf den Feind | - | LANG | -

Lange Aktion: laufen und im selben Befehl zuschlagen. Du darfst **beide** MOV-Werte zusammen nutzen. Du musst den Feind sehen. Erreichst du ihn nicht, passiert nichts.

## Mir passiert etwas | Raserei | Frenzy | cc | rot | ! | nach der ersten Wunde | Ich habe jemanden verwundet | - | - | -

Hast du selbst eine Wunde zugefügt, bist du ab der nächsten Statusphase für den Rest des Spiels:
- **Ungestüm** (Impetuous),
- ohne Deckungsabzug für Angreifer (Limited Cover),
- nicht mehr getarnt.

## Ich bin dran | Schleichen | Stealth | move | grün | ✓ | nur in deinem Zug | Ich will unbemerkt näher | - | - | -

- Bei Bewegen oder Nichts reagiert nur, wer dich **sieht**.
- Vorsichtig bewegen geht auch in feindlichen Kontrollzonen und Hackbereichen.
- Nicht gegen Sixth Sense, Combat Instinct oder Minen. Nicht, wenn du markiert bist.

## Der Feind handelt | Tarnanzug | Mimetism | eye | grün | −3 | für den Schützen | Wie schwer bin ich zu treffen? | - | - | -

Wer auf dich schießt oder dich entdecken will, hat **−3**. Im Nahkampf hilft das nicht.

## Der Feind handelt | Ausweich-Extra | Dodge | dodge | violett | + | gilt beim Ausweichen | Was kann ich beim Ausweichen extra? | - | - | -

- **+2″:** Nach dem Ausweichen darfst du weiter laufen als sonst (schon eingerechnet).

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Martial Arts L3
- Berserk
- Courage
- Dodge (+2″)
- Frenzy
- Mimetism (-3)
- Stealth

### Weitere Waffen
- Chain Rifle
- AP + DA CC Weapon (PS=4)

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
