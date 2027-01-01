# Kaito Suzuki: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Kaito Suzuki
Nr: 153
Listen: Band 2 Mission 4 Shindenbutai 300
Unterzeile: Shindenbutai · Yamabushi
Ausweis: kaito-suzuki-ausweis
Rolle: Yamabushi Kaito | Ruhiger Yamabushi und guter Zuhörer.
Rolle: Falle zuerst | Mine legen, dann aus Deckung schießen. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 6-2 | Inch
Wert: BS | 11 | Schuss
Wert: PH | 13 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 1 | Panzer
Klein: CC 23 · BTS 3 · VITA 1 · S 2 · 17 Pkt · 0 SWC
Waffe: - | Tactical Bow (+1B) · 2 Würfel | g 1 14 0–8″ ; y 1 11 8–16″ ; o 1 5 16–24″ ; x 1 ✕ weiter
Waffe: - | Panzerfaust · 1 Würfel | o 1 8 0–8″ ; y 1 11 8–16″ ; g 1 14 16–32″ ; o 1 8 32–48″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Tactical Bow ≤ 8 + ARM, 2 Würfe · Panzerfaust ≤ 6 + ARM/2, 3 Würfe

@Zug
Titel: Dein Zug
Unterzeile: Kaito Suzuki · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 6″ | 2 × Move: 6″ + 2″ | MOV 6-2
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | Tactical Bow | BS Attack | rot | ≤14 | 0–8″ · 2 Würfel | BS 11 | -
Kachel: shoot | Panzerfaust | BS Attack | rot | ≤14 | 16–32″ · 1 Würfel | BS 11 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤26 | nur Base an Base | CC 23
Kachel: dodge | Ausweichen | Dodge | violett | ≤13 | dann 4″ weg | PH 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: idle | Nichts | Idle | grau | — | stehen bleiben | -
Lang: move | Vorsichtig | Cautious Move | blau | 6″ | ungesehen
Lang: jump | Springen | Jump | grün | 8″ | über Lücken
Lang: climb | Klettern | Climb | grün | 8″ | Wände hoch
Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset

@Reaktion
Titel: Reaktion!
Unterzeile: Feind handelt · du wählst 1 · kostet nichts
Schritte: Siehst du ihn? ; Wähle 1 ; Würfeln
Kachel: idle | Nichts | Idle | grau | — | nicht auffallen | -
Kachel: dodge | Ausweichen | Dodge | violett | ≤13 | dann 4″ weg | PH 13
Kachel: shoot | Tactical Bow | BS Attack | rot | ≤14 | 0–8″ · 1 Würfel | BS 11 | -
Kachel: shoot | Panzerfaust | BS Attack | rot | ≤14 | 16–32″ · 1 Würfel | BS 11 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤26 | nur Base an Base | CC 23
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤8 | gegen Gewehr, Deckung 11 | ARM 1
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Kaito Suzuki.
2. Sag die **1. Aktion** an. Bei Bewegung: Figur ans Ziel stellen.
3. Der Gegner sagt seine **Reaktion (ARO)** an.
4. Sag die **2. Aktion** an.
5. Jetzt erst messen, würfeln, Wirkung anwenden.

### Was ich kombinieren darf
| 1. Aktion | 2. Aktion |
|---|---|
| Bewegen, Entdecken, Nichts | Bewegen, Entdecken, Nichts |
| Bewegen, Entdecken, Nichts | Schießen, Nahkampf, Ausweichen, Reset |
| **oder 1 lange Aktion** | Springen, Klettern, Vorsichtig bewegen |

## Ich bin dran | Laufen | Move | move | grün | 6″ | kurz · kein Wurf | Ich will wohin | MOV:6-2 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Kaito Suzuki ans Ziel.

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
- Passt die Weite nicht: Kaito Suzuki bleibt stehen.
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

## Ich bin dran | Schießen: Tactical Bow | BS Attack | shoot | rot | ≤14 | 2 Würfel | Ich will mit Tactical Bow schießen | BS:11 | KURZ | -

### Darf ich?
- Kaito Suzuki **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **14** | 11 |
| 8–16″ | **11** | 8 |
| 16–24″ | **5** | 2 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 8 + ARM, 2 Würfe**, in Deckung +3.

## Ich bin dran | Schießen: Panzerfaust | BS Attack | shoot | rot | ≤14 | 1 Würfel | Ich will mit Panzerfaust schießen | BS:11 | KURZ | -

### Darf ich?
- Kaito Suzuki **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **8** | 5 |
| 8–16″ | **11** | 8 |
| 16–32″ | **14** | 11 |
| 32–48″ | **8** | 5 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 6 + ARM/2, 3 Würfe**, in Deckung +3.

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
| Kaito Suzuki **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤13 | PH-Wurf · dann 4″ | Ich will ausweichen | PH:13 | KURZ | -

### So geht's
1. W20 ≤ **13**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **4″** bewegen.

### Meine Zahl ist nur 10, wenn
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

**Dogged:** Statt bewusstlos kannst du diesen Zug weitermachen. Danach bist du tot.

Bewusstlos: Nur ein Arzt an deiner Base oder eine Sonderregel holt dich zurück.

## Mir passiert etwas | Nervenprobe | Guts Roll | dodge | violett | ≤13 | Guts Roll · WIP | Ich habe den Treffer überstanden | WIP:13 | - | -

### Wann?
Am Ende des Befehls, wenn du retten musstest und noch stehst. Nicht im Nahkampf.

Du **bestehst immer**, ohne Wurf, und bleibst stehen.

Willst du trotzdem weg: WIP-Wurf (≤ **13**). Bei Erfolg machst du, was unten steht.

### Bei Misserfolg: das Erste, was geht
| Wahl | Was du tust |
|---|---|
| 1. | bis 2″ aus der Sicht der Angreifer |
| 2. | sonst bis 2″ in Deckung |
| 3. | sonst hinlegen |

## Ich bin dran | Fireteam bilden | Fireteam | move | orange | 5 | Figuren höchstens | Mit wem gehe ich als Team? | - | - | -

**Bushi-tai Fireteams** (Duo (2), Haris (3), Core (3 bis 5)): Jizamurai, Hatamoto, Shizoku, Yamabushi.

**Sayō (Action) Fireteams** (Duo (2), Haris (3)): Tanuki, Jizamurai, Yamabushi, Rui Shi, Shizoku, Aïda Swanson, Ioann Bann.

**Yamabushi Fireteams** (Duo (2)): Yamabushi, Ioann Bann.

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

## Ich bin dran | Tarnung | Camouflage | eye | grün | ? | Marker statt Figur | Ich will getarnt sein | - | - | -

- Beim Aufstellen legst du statt der Figur einen **Tarnmarker** (einmal im Spiel).
- Wer dich angreifen will, muss dich erst **entdecken**.
- Gegen den Marker gehen nur Entdecken, Ausweichen, Warnen und Reset.
- Später erneut tarnen: lange Aktion, und kein Feind darf dich sehen.
- Als Marker gehörst du zu keinem Fireteam.

## Ich bin dran | Vorgeschoben starten | Forward Deployment | move | grün | +4″ | über die Aufstellzone hinaus | Wie weit vorne darf ich starten? | - | - | -

Du darfst **+4″** weiter vorne aufgestellt werden als deine Aufstellzone. Nicht Base an Base mit Feinden oder Missionszielen.

## Ich bin dran | Nahkampf-Extra | CC Attack | cc | orange | + | gilt im Nahkampf | Was ist an meinem Nahkampf besonders? | - | - | -

- **Shock:** Alle Nahkampftreffer haben Shock-Munition.

## Ich bin dran | Kampfkunst | Martial Arts L3 | cc | orange | ≤26 | Nahkampf | Wie kämpfe ich am Feind? | - | - | -

| Was | Wirkung |
|---|---|
| Meine Zahl | **26** |
| Der Gegner | **−3** |
| Würfel | 1 Würfel mehr, 1 streichen |

Gilt in deinem Zug und beim Reagieren.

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
- Forward Deployment (+4″)
- Dodge (+2″)
- Frenzy
- Mimetism (-3)
- Stealth
- Dogged
- Religious Troop
- CC Attack (Shock)
- Camouflage (1 Use)

### Weitere Waffen
- Chain Rifle
- Heavy Pistol
- DA CC Weapon (PS=4)

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
