# Othaelis: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Othaelis
Nr: 135
Listen: Band 1 Mission 1 Shasvastii 300; Band 1 Mission 2 Shasvastii 300; Band 1 Mission 3 Shasvastii 300; Band 1 Mission 4 Shasvastii 300
Unterzeile: Shasvastii Expeditionary Force · Med-Tech Obsidon Medchanoids
Ausweis: othaelis-ausweis
Rolle: Heilerin | Sie heilt Verwundete, wählt, wer wartet.
Rolle: Fern und Zapper | Combi fern, Zapper und D-Charges bereit. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 6-4 | Inch
Wert: BS | 11 | Schuss
Wert: PH | 10 | Körper
Wert: WIP | 14 | Kopf
Wert: ARM | 1 | Panzer
Klein: CC 16 · BTS 3 · VITA 1 · S 3 · 21 Pkt · 0 SWC
Waffe: waffe-combi-rifle | Combi Rifle · 3 Würfel | g 1 14 0–16″ ; o 1 8 16–32″ ; o 1 5 32–48″ ; x 1 ✕ weiter
Waffe: waffe-pistole | Pistol · 2 Würfel | g 1 14 0–8″ ; y 1 11 8–16″ ; o 1 5 16–24″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Combi Rifle ≤ 7 + ARM · Pistol ≤ 9 + ARM

@Zug
Titel: Dein Zug
Unterzeile: Othaelis · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 6″ | 2 × Move: 6″ + 4″ | MOV 6-4
Kachel: eye | Entdecken | Discover | blau | ≤17 | bis 8″ | WIP 14
Kachel: shoot | Combi Rifle | BS Attack | rot | ≤14 | 0–16″ · 3 Würfel | BS 11 | waffe-combi-rifle
Kachel: shoot | Pistol | BS Attack | rot | ≤14 | 0–8″ · 2 Würfel | BS 11 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤16 | nur Base an Base | CC 16
Kachel: dodge | Ausweichen | Dodge | violett | ≤10 | dann 2″ weg | PH 10
Kachel: reset | Reset | Reset | blau | ≤14 | gegen Hacker | WIP 14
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
Kachel: dodge | Ausweichen | Dodge | violett | ≤10 | dann 2″ weg | PH 10
Kachel: shoot | Combi Rifle | BS Attack | rot | ≤14 | 0–16″ · 1 Würfel | BS 11 | waffe-combi-rifle
Kachel: shoot | Pistol | BS Attack | rot | ≤14 | 0–8″ · 1 Würfel | BS 11 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤16 | nur Base an Base | CC 16
Kachel: eye | Entdecken | Discover | blau | ≤17 | bis 8″ | WIP 14
Kachel: reset | Reset | Reset | blau | ≤14 | gegen Hacker | WIP 14
Kachel: shield | Getroffen | Saving Roll | blau | ≤8 | gegen Gewehr, Deckung 11 | ARM 1
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Othaelis.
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

## Ich bin dran | Laufen | Move | move | grün | 6″ | kurz · kein Wurf | Ich will wohin | MOV:6-4 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Othaelis ans Ziel.

| Ich sage | Ich komme |
|---|---|
| 1 × Bewegen | bis 6″ |
| 2 × Bewegen | bis 6″ + 4″ |
| 1 × Bewegen, liegend | bis 3″ |

## Ich bin dran | Hindernis | Move / Jump / Climb | jump | grün | ? | erst die Höhe prüfen | Da ist etwas im Weg | - | - | -

| Was ist da? | Was ich tue | Wie weit |
|---|---|---|
| **Niedrig:** nicht höher als deine Silhouette (S 3) | **Bewegen** | 6″ |
| **Höher**, oder eine Lücke | **Springen** | 8″ |
| **Senkrechte Wand** | **Klettern** | 8″ |

## Ich bin dran | Springen | Jump | jump | grün | 8″ | lang · kein Wurf | Ich will springen | - | LANG | -

### So geht's
1. „Springen“ ansagen.
2. Miss höchstens **8″**: weit, hinauf, hinunter oder im Bogen.
3. Am Ziel muss die ganze Base Platz haben.

### Achtung
- Passt die Weite nicht: Othaelis bleibt stehen.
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

## Ich bin dran | Vorsichtig bewegen | Cautious Movement | move | blau | 6″ | lang · keine Reaktion | Ich will ungesehen weiter | MOV:6-4 | LANG | -

### Darf ich?
- **Start und Ziel** liegen außerhalb der Sicht aller Feinde und Feindmarker und ihrer Kontrollzone (8″).
- Du bist nicht markiert (Targeted).


### Wirkung
Bis 6″ bewegen, und **niemand darf reagieren**.

## Ich bin dran | Schießen: Combi Rifle | BS Attack | shoot | rot | ≤14 | 3 Würfel | Ich will mit Combi Rifle schießen | BS:11 | KURZ | waffe-combi-rifle

### Darf ich?
- Othaelis **sieht** das Ziel und ist nicht im Nahkampf.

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
- Othaelis **sieht** das Ziel und ist nicht im Nahkampf.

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
2. Marker neben Othaelis legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| bis 16″ | **11** | 8 |
| 16–24″ | **8** | 5 |

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst Othaelis wieder einen Befehl oder reagierst anders.
- Nervenprobe misslungen, Nahkampf, bewusstlos oder kein Lieutenant mehr.

## Ich bin dran | Entdecken | Discover | eye | blau | ≤17 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:14 | KURZ | -

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **17** | **14** |
| 8–32″ | **14** | **11** |
| 32–48″ | **11** | **8** |
| 48–96″ | **8** | **5** |

## Ich bin dran | Nahkampf | CC Attack | cc | orange | ≤16 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:16 | KURZ | -

### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **16** ist ein Treffer.
3. Das Ziel rettet: W20 **≤ 6 + ARM/2, 3 Würfe** (D-Charges).

## Ich bin dran | Arzt | Doctor | shield | grün | ≤14 | kurz · WIP-Wurf | Ein Freund liegt bewusstlos | WIP:14 | KURZ | -

1. Deine Base berührt die bewusstlose Figur (mit VITA, nicht STR).
2. W20 ≤ **14**.
3. Erfolg: eine Wunde weg, sie ist wieder da.
4. Misserfolg: **Sie ist tot.**

## Ich bin dran | Ingenieur | Engineer | shield | grün | ≤14 | kurz · WIP-Wurf | Eine Maschine ist beschädigt | WIP:14 | KURZ | -

1. Deine Base berührt ein Ziel mit **STR**.
2. W20 ≤ **14**.
3. Erfolg: eine Wunde weg. Bei Remote Presence reicht ein Erfolg, um es aufzuwecken.
4. Misserfolg: **eine Wunde mehr.**

## Ich bin dran | Hinlegen und Deckung | Prone / Partial Cover | shield | blau | −3 | für den Schützen | Ich will mich schützen | - | - | -

### Deckung
Deine Base berührt Gelände, das dich **teilweise** verdeckt:
- Der Schütze hat **−3**.
- Du rettest mit **+3**.

### Hinlegen und Aufstehen
- Nur am Anfang oder Ende einer Bewegung.
- Liegend läufst du halb so weit (3″).

## Der Feind handelt | Reagieren | ARO | shoot | rot | 1 | Reaktion, kostet nichts | Der Feind tut etwas. Was darf ich? | - | - | -

| Lage | Was geht |
|---|---|
| Othaelis **sieht** ihn | alles auf der Reaktionskarte |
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

## Der Feind handelt | Reset und Warnen | Reset / Look Out! | reset | blau | ≤14 | WIP-Wurf | Hacker oder ein Freund in Gefahr | WIP:14 | KURZ | -

### Reset: W20 ≤ 14
- Gegen Hacker-Angriffe und gelenkte Schüsse. Du bist nicht hackbar.
- Damit wirst du auch eine **Markierung** los (Zahl 11) oder ein **Festsetzen** IMM-B (Zahl 11).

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

## Mir passiert etwas | Nervenprobe | Guts Roll | dodge | violett | ≤14 | Guts Roll · WIP | Ich habe den Treffer überstanden | WIP:14 | - | -

### Wann?
Am Ende des Befehls, wenn du retten musstest und noch stehst. Nicht im Nahkampf.

WIP-Wurf ≤ **14**. Erfolg: Du bleibst stehen. Du darfst auch **absichtlich** scheitern.

### Bei Misserfolg: das Erste, was geht
| Wahl | Was du tust |
|---|---|
| 1. | bis 2″ aus der Sicht der Angreifer |
| 2. | sonst bis 2″ in Deckung |
| 3. | sonst hinlegen |

## Ich bin dran | MediKit | MediKit | shield | grün | PH | kurz · PH-Wurf des Freundes | Ich verarzte einen Freund | - | KURZ | -

Ziel: eine bewusstlose Figur mit VITA.
- **Berühren:** kein Wurf von dir.
- **Aus der Ferne:** Schuss mit BS 11 und den üblichen Abzügen.

Dann würfelt das Ziel auf **sein PH**. Erfolg: wieder wach. Misserfolg: **tot**.

## Ich bin dran | GizmoKit | GizmoKit | shield | grün | PH | kurz · PH-Wurf des Ziels | Ich repariere einen Remote | - | KURZ | -

Ziel: eigene Figur mit **STR**.
- **Berühren:** kein Wurf von dir.
- **Aus der Ferne:** Schuss mit BS 11 und den üblichen Abzügen.

Dann würfelt das Ziel auf sein PH. Erfolg: eine Wunde weg. Misserfolg: **eine Wunde mehr**.

## Ich bin dran | Entschärfen | Deactivator | reset | grün | ≤14 | kurz · WIP-Wurf | Da liegt ein feindliches Gerät | - | KURZ | -

Ziel: Mine, Repeater oder anderes Gerät des Gegners, in Sicht oder Kontrollzone. Keine Tarnmarker.
Reichweite: bis 8″ **20**, 8–16″ **17**, 16–24″ **8**. Erfolg: Gerät weg. Es kann in diesem Befehl noch auslösen.

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Engineer
- Doctor

### Ausrüstung
- Deactivator
- GizmoKit
- MediKit

### Weitere Waffen
- Zapper
- D-Charges
- CC Weapon

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
