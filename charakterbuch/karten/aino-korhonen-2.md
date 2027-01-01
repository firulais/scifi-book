# Aino Korhonen: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Aino Korhonen
Nr: 119
Listen: Band 3 Mission 4 Gaeste 300
Unterzeile: PanOceania · Squalos Mk-Ii, Panoceanian Armored Cavalry Heavy Lancers
Ausweis: aino-korhonen-ausweis
Rolle: Squalos-Pilotin | Steuert einen Squalos der Heavy Lancers.
Rolle: Fern und nah | Gewehr fern, Pistole nah, Nahkampf ran. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 6-4 | Inch
Wert: BS | 15 | Schuss
Wert: PH | 15 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 6 | Panzer
Klein: CC 18 · BTS 6 · STR 3 · S 6 · 66 Pkt · 1,5 SWC
Waffe: - | MULTI Heavy Machine Gun · 4 Würfel | y 1 12 0–8″ ; g 1 15 8–16″ ; g 1 18 16–32″ ; y 1 12 32–48″ ; x 1 ✕ weiter
Waffe: - | MULTI Pistol (+1B) · 2 Würfel | g 1 18 0–8″ ; g 1 15 8–16″ ; y 1 9 16–24″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: MULTI Heavy Machine Gun ≤ 5 + ARM/2 · MULTI Pistol ≤ 7 + ARM, 2 Würfe

@Zug
Titel: Dein Zug
Unterzeile: Aino Korhonen · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 6″ | 2 × Move: 6″ + 4″ | MOV 6-4
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | MULTI Heavy Machine Gun | BS Attack | rot | ≤18 | 16–32″ · 4 Würfel | BS 15 | -
Kachel: shoot | MULTI Pistol | BS Attack | rot | ≤18 | 0–8″ · 2 Würfel | BS 15 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤18 | nur Base an Base | CC 18
Kachel: dodge | Ausweichen | Dodge | violett | ≤11 | dann 3″ weg | PH 15
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: idle | Nichts | Idle | grau | — | stehen bleiben | -
Lang: jump | Springen | Jump | grün | 8″ | über Lücken
Lang: climb | Klettern | Climb | grün | 8″ | Wände hoch
Lang: supp | Sperrfeuer | Suppressive Fire | rot | 3 W | bis 24″
Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset

@Reaktion
Titel: Reaktion!
Unterzeile: Feind handelt · du wählst 1 · kostet nichts
Schritte: Siehst du ihn? ; Wähle 1 ; Würfeln
Kachel: idle | Nichts | Idle | grau | — | nicht auffallen | -
Kachel: dodge | Ausweichen | Dodge | violett | ≤11 | dann 3″ weg | PH 15
Kachel: shoot | MULTI Heavy Machine Gun | BS Attack | rot | ≤18 | 16–32″ · 1 Würfel | BS 15 | -
Kachel: shoot | MULTI Pistol | BS Attack | rot | ≤18 | 0–8″ · 1 Würfel | BS 15 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤18 | nur Base an Base | CC 18
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤13 | gegen Gewehr, Deckung 16 | ARM 6
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Aino Korhonen.
2. Sag die **1. Aktion** an. Bei Bewegung: Figur ans Ziel stellen.
3. Der Gegner sagt seine **Reaktion (ARO)** an.
4. Sag die **2. Aktion** an.
5. Jetzt erst messen, würfeln, Wirkung anwenden.

### Was ich kombinieren darf
| 1. Aktion | 2. Aktion |
|---|---|
| Bewegen, Entdecken, Nichts | Bewegen, Entdecken, Nichts |
| Bewegen, Entdecken, Nichts | Schießen, Nahkampf, Ausweichen, Reset |
| **oder 1 lange Aktion** | Springen, Klettern, Unterdrückungsfeuer |

## Ich bin dran | Laufen | Move | move | grün | 6″ | kurz · kein Wurf | Ich will wohin | MOV:6-4 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Aino Korhonen ans Ziel.

| Ich sage | Ich komme |
|---|---|
| 1 × Bewegen | bis 6″ |
| 2 × Bewegen | bis 6″ + 4″ |

## Ich bin dran | Hindernis | Move / Jump / Climb | jump | grün | ? | erst die Höhe prüfen | Da ist etwas im Weg | - | - | -

| Was ist da? | Was ich tue | Wie weit |
|---|---|---|
| **Niedrig:** nicht höher als deine Silhouette (S 6) | **Bewegen** | 6″ |
| **Höher**, oder eine Lücke | **Springen** | 8″ |
| **Senkrechte Wand** | **Klettern** | 8″ |

## Ich bin dran | Springen | Jump | jump | grün | 8″ | lang · kein Wurf | Ich will springen | - | LANG | -

### So geht's
1. „Springen“ ansagen.
2. Miss höchstens **8″**: weit, hinauf, hinunter oder im Bogen.
3. Am Ziel muss die ganze Base Platz haben.

### Achtung
- Passt die Weite nicht: Aino Korhonen bleibt stehen.
- Keine Deckung während dieses Befehls.

## Ich bin dran | Klettern | Climb | climb | grün | 8″ | lang · kein Wurf | Ich will hinauf oder hinunter | - | LANG | -

### So geht's
1. Deine Base **berührt** die Wand schon.
2. Miss die Höhe, bis **8″**.
3. Ist oben Platz für die ganze Base, endet die Bewegung dort.

### Achtung
- Reicht ein Befehl nicht, bleibst du an der Wand hängen. Dort keine Deckung.
- An der Wand kannst du **nur weiterklettern** und nicht reagieren.

## Ich bin dran | Schießen: MULTI Heavy Machine Gun | BS Attack | shoot | rot | ≤18 | 4 Würfel | Ich will mit MULTI Heavy Machine Gun schießen | BS:15 | KURZ | -

### Darf ich?
- Aino Korhonen **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **12** | 9 |
| 8–16″ | **15** | 12 |
| 16–32″ | **18** | 15 |
| 32–48″ | **12** | 9 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 5 + ARM/2**, in Deckung +3.
- Army-Zusatz: **BS Attack (SR-1)**

## Ich bin dran | Schießen: MULTI Pistol | BS Attack | shoot | rot | ≤18 | 2 Würfel | Ich will mit MULTI Pistol schießen | BS:15 | KURZ | -

### Darf ich?
- Aino Korhonen **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **18** | 15 |
| 8–16″ | **15** | 12 |
| 16–24″ | **9** | 6 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 7 + ARM, 2 Würfe**, in Deckung +3.
- Army-Zusatz: **BS Attack (SR-1)**

## Ich bin dran | Unterdrückungsfeuer | Suppressive Fire | supp | rot | ≤15 | lang · dann 3 Würfel | Ich will einen Weg sperren | BS:15 | LANG | -

### So geht's
1. „Unterdrückungsfeuer“ mit **MULTI Heavy Machine Gun** ansagen. Kein Wurf.
2. Marker neben Aino Korhonen legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| bis 16″ | **15** | 12 |
| 16–24″ | **12** | 9 |

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst Aino Korhonen wieder einen Befehl oder reagierst anders.
- Nervenprobe misslungen, Nahkampf, bewusstlos oder kein Lieutenant mehr.

## Ich bin dran | Entdecken | Discover | eye | blau | ≤16 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:13 | KURZ | -

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **16** | **13** |
| 8–32″ | **13** | **10** |
| 32–48″ | **10** | **7** |
| 48–96″ | **7** | **4** |

## Ich bin dran | Nahkampf | CC Attack | cc | orange | ≤18 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:18 | KURZ | -

### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **18** ist ein Treffer.
3. Das Ziel rettet: W20 **≤ 8 + ARM** (CC Weapon).

## Ich bin dran | Deckung | Prone / Partial Cover | shield | blau | −3 | für den Schützen | Ich will mich schützen | - | - | -

### Deckung
Deine Base berührt Gelände, das dich **teilweise** verdeckt:
- Der Schütze hat **−3**.
- Du rettest mit **+3**.

## Der Feind handelt | Reagieren | ARO | shoot | rot | 1 | Reaktion, kostet nichts | Der Feind tut etwas. Was darf ich? | - | - | -

| Lage | Was geht |
|---|---|
| Aino Korhonen **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤11 | PH-Wurf · dann 3″ | Ich will ausweichen | PH:15 | KURZ | -

### So geht's
1. W20 ≤ **11**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **3″** bewegen.

### Meine Zahl ist nur 8, wenn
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

## Mir passiert etwas | Getroffen | Saving Roll | shield | rot | ≤13 | Rettungswurf gegen ein Gewehr | Ich werde getroffen | ARM:6 | - | -

### Retten: 1 W20 je Treffer
Zahl = **Stärke der feindlichen Waffe + ARM 6** (oder BTS 6, wenn die Waffe das verlangt). In Deckung +3.

### Aushalten
| Wunden | Zustand |
|---|---|
| 3 | bewusstlos (Stufe 1) |
| 4 | bewusstlos (Stufe 2) |
| 5 | tot |

Bewusstlos: Nur ein Ingenieur an deiner Base oder eine Sonderregel holt dich zurück.

## Mir passiert etwas | Nervenprobe | Guts Roll | dodge | violett | ≤13 | Guts Roll · WIP | Ich habe den Treffer überstanden | WIP:13 | - | -

### Wann?
Am Ende des Befehls, wenn du retten musstest und noch stehst. Nicht im Nahkampf.

**Courage:** Du darfst ohne Wurf bestehen und stehen bleiben. Sonst WIP-Wurf ≤ **13**.

### Bei Misserfolg: das Erste, was geht
| Wahl | Was du tust |
|---|---|
| 1. | bis 2″ aus der Sicht der Angreifer |
| 2. | sonst bis 2″ in Deckung |
| 3. | sonst nichts (du kannst dich nicht hinlegen) |

## Ich bin dran | Fireteam bilden | Fireteam | move | orange | 2 | Figuren höchstens | Mit wem gehe ich als Team? | - | - | -

**PanOceania Fireteams I** (Duo (2)): Bolt, Karhu, Blade, Tikbalang, Squalo Mk-II, Bulleteer, Orc, Griffin, Aquila, Patsy Garnett, Maximus Optimate, Maximus Agent.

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

## Ich bin dran | Schuss-Extra | BS Attack | shoot | rot | + | gilt beim Schießen | Was ist an meinem Schuss besonders? | - | - | -

- **SR−1:** Das Ziel hat beim Retten −1.

## Ich bin dran | GizmoKit | GizmoKit | shield | grün | PH | kurz · PH-Wurf des Ziels | Ich repariere einen Remote | - | KURZ | -

Ziel: eigene Figur mit **STR**.
- **Berühren:** kein Wurf von dir.
- **Aus der Ferne:** Schuss mit BS 15 und den üblichen Abzügen.

Dann würfelt das Ziel auf sein PH (hier **13**). Erfolg: eine Wunde weg. Misserfolg: **eine Wunde mehr**.

## Ich bin dran | Unteroffizier | NCO | idle | blau | +1 | Befehl vom Lieutenant | Darf ich den Lt-Befehl nutzen? | - | - | -

Du darfst den besonderen Befehl des Lieutenants als taktischen Befehl selbst verwenden.

## Ich bin dran | Taktikgespür | Tactical Awareness | idle | blau | +1 | eigener Befehl | Habe ich einen Extra-Befehl? | - | - | -

Du bekommst **zusätzlich** einen taktischen Befehl, nur für dich (als Teamführer auch für das Fireteam).

## Der Feind handelt | Kampfinstinkt | Combat Instinct | eye | blau | 0 | Überraschungsabzug | Jemand überrascht mich | - | - | -

Du ignorierst den Abzug von **Überraschungsangriffen**. Schleichen hilft nicht gegen dich.

## Der Feind handelt | Störsender | ECM: Guided | shield | violett | −6 | gegen gelenkte Angriffe | Es kommen gelenkte Angriffe | - | - | -

Wer dich mit **gelenkte Angriffe** angreift, hat **−6**.

## Der Feind handelt | Ausweich-Extra | Dodge | dodge | violett | + | gilt beim Ausweichen | Was kann ich beim Ausweichen extra? | - | - | -

- **+1″:** Nach dem Ausweichen darfst du weiter laufen als sonst (schon eingerechnet).
- **PH=11:** Du weichst mit PH 11 aus (schon eingerechnet).

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- BS Attack (SR-1)
- Courage
- Dodge (+1″)
- Dodge (PH=11)
- Gizmokit (PH=13)
- Combat Instinct
- Remote Presence
- Tactical Awareness
- NCO

### Ausrüstung
- ECM: Guided (-6)

### Weitere Waffen
- CC Weapon (PS=5)

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
