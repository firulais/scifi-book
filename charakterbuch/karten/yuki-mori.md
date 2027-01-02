# Yuki Mori: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Yuki Mori
Nr: 146
Listen: Band 2 Mission 2 Shindenbutai 150; Band 2 Mission 2 Shindenbutai 300
Unterzeile: Shindenbutai · Ninjas
Ausweis: yuki-mori-ausweis
Rolle: Ninja-Späherin | Sie ist Ninja und klärt heimlich auf.
Rolle: Mine vor Bogen | Schockmine legen, dann Bogen nutzen. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 4-4 | Inch
Wert: BS | 11 | Schuss
Wert: PH | 12 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 1 | Panzer
Klein: CC 23 · BTS 0 · VITA 1 · S 2 · 26 Pkt · 0 SWC
Waffe: - | Tactical Bow (+1SD) · 1 Würfel | g 1 14 0–8″ ; y 1 11 8–16″ ; o 1 5 16–24″ ; x 1 ✕ weiter
Waffe: waffe-pistole | Pistol · 2 Würfel | g 1 14 0–8″ ; y 1 11 8–16″ ; o 1 5 16–24″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Tactical Bow ≤ 8 + ARM, 2 Würfe · Pistol ≤ 9 + ARM

@Zug
Titel: Dein Zug
Unterzeile: Yuki Mori · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 4″ | 2 × Move: 4″ + 4″ | MOV 4-4
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | Tactical Bow | BS Attack | rot | ≤14 | 0–8″ · 1 Würfel | BS 11 | -
Kachel: shoot | Pistol | BS Attack | rot | ≤14 | 0–8″ · 2 Würfel | BS 11 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤26 | nur Base an Base | CC 23
Kachel: dodge | Ausweichen | Dodge | violett | ≤12 | dann 3″ weg | PH 12
Kachel: climb | Klettern | Climb | grün | 6″ | auch mit Schuss | MOV 4-4
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Lang: move | Vorsichtig | Cautious Move | blau | 4″ | ungesehen
Lang: jump | Springen | Jump | grün | 6″ | über Lücken
Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset

@Reaktion
Titel: Reaktion!
Unterzeile: Feind handelt · du wählst 1 · kostet nichts
Schritte: Siehst du ihn? ; Wähle 1 ; Würfeln
Kachel: idle | Nichts | Idle | grau | — | nicht auffallen | -
Kachel: dodge | Ausweichen | Dodge | violett | ≤12 | dann 3″ weg | PH 12
Kachel: shoot | Tactical Bow | BS Attack | rot | ≤14 | 0–8″ · 1 Würfel | BS 11 | -
Kachel: shoot | Pistol | BS Attack | rot | ≤14 | 0–8″ · 1 Würfel | BS 11 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤26 | nur Base an Base | CC 23
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤8 | gegen Gewehr, Deckung 11 | ARM 1
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Yuki Mori.
2. Sag die **1. Aktion** an. Bei Bewegung: Figur ans Ziel stellen.
3. Der Gegner sagt seine **Reaktion (ARO)** an.
4. Sag die **2. Aktion** an.
5. Jetzt erst messen, würfeln, Wirkung anwenden.

### Was ich kombinieren darf
| 1. Aktion | 2. Aktion |
|---|---|
| Bewegen, Entdecken, Nichts | Bewegen, Entdecken, Nichts |
| Bewegen, Entdecken, Nichts | Schießen, Nahkampf, Ausweichen, Reset |
| **oder 1 lange Aktion** | Springen, Vorsichtig bewegen |

## Ich bin dran | Laufen | Move | move | grün | 4″ | kurz · kein Wurf | Ich will wohin | MOV:4-4 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Yuki Mori ans Ziel.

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
- Passt die Weite nicht: Yuki Mori bleibt stehen.
- Keine Deckung während dieses Befehls.
- Liegst du, stehst du durch den Sprung auf.

## Ich bin dran | Klettern | Climb | climb | grün | 6″ | kurz · auch mit Schuss | Ich will hinauf oder hinunter | - | KURZ | -

### So geht's
1. Deine Base **berührt** die Wand schon.
2. Miss die Höhe, bis **6″**.
3. Ist oben Platz für die ganze Base, endet die Bewegung dort.

### Achtung
- Reicht ein Befehl nicht, bleibst du an der Wand hängen. Dort keine Deckung.
- **Climbing Plus:** Du darfst an der Wand schießen und reagieren.

## Ich bin dran | Vorsichtig bewegen | Cautious Movement | move | blau | 4″ | lang · keine Reaktion | Ich will ungesehen weiter | MOV:4-4 | LANG | -

### Darf ich?
- **Start und Ziel** liegen außerhalb der Sicht aller Feinde und Feindmarker.
- Du bist nicht markiert (Targeted).

**Stealth:** Kontrollzonen und Hackbereiche der Feinde stören nicht.

### Wirkung
Bis 4″ bewegen, und **niemand darf reagieren**.

## Ich bin dran | Schießen: Tactical Bow | BS Attack | shoot | rot | ≤14 | 1 Würfel | Ich will mit Tactical Bow schießen | BS:11 | KURZ | -

### Darf ich?
- Yuki Mori **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **14** | 11 |
| 8–16″ | **11** | 8 |
| 16–24″ | **5** | 2 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 8 + ARM, 2 Würfe**, in Deckung +3.

## Ich bin dran | Schießen: Pistol | BS Attack | shoot | rot | ≤14 | 2 Würfel | Ich will mit Pistol schießen | BS:11 | KURZ | waffe-pistole

### Darf ich?
- Yuki Mori **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **14** | 11 |
| 8–16″ | **11** | 8 |
| 16–24″ | **5** | 2 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 9 + ARM**, in Deckung +3.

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

**Mimetism:** Wer auf dich schießt oder dich entdecken will, hat **−6**.

### Hinlegen und Aufstehen
- Nur am Anfang oder Ende einer Bewegung.
- Liegend läufst du halb so weit (2″).

## Der Feind handelt | Reagieren | ARO | shoot | rot | 1 | Reaktion, kostet nichts | Der Feind tut etwas. Was darf ich? | - | - | -

| Lage | Was geht |
|---|---|
| Yuki Mori **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤12 | PH-Wurf · dann 3″ | Ich will ausweichen | PH:12 | KURZ | -

### So geht's
1. W20 ≤ **12**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **3″** bewegen.

### Meine Zahl ist nur 9, wenn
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
Zahl = **Stärke der feindlichen Waffe + ARM 1** (oder BTS 0, wenn die Waffe das verlangt). In Deckung +3.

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

## Ich bin dran | Hacken | Hacking | reset | violett | ≤13 | WIP gegen WIP | Wie hacke ich? | WIP:13 | - | -

### Wohin reiche ich?
- Dein **Hackbereich** ist deine Kontrollzone (8″), auch ohne Sicht.
- Jeder eigene **Repeater** erweitert ihn um seine 8″.
- Durch einen **feindlichen Repeater** erreichst du feindliche Hacker, mit **−3**.

Nur Figuren als Modell, keine Marker. Ist das Ziel markiert, hast du +3. Das Ziel darf immer **Reset** würfeln.

**Deine Programme:** Trinity, Cybermask.

## Ich bin dran | Trinity | Hacking Program | reset | violett | ≤16 | 3 Würfel · auch als Reaktion | Ich will einen Hacker angreifen | WIP:13 | KURZ | -

| Was | Wert |
|---|---|
| Ziel | feindlicher Hacker |
| Meine Zahl | **16** (WIP +3) |
| Würfel in meinem Zug | **3** |
| Als Reaktion | 1 |
| Das Ziel rettet je Treffer | 1 × W20 ≤ **BTS + 6** |

### Wenn die Rettung misslingt
Das Ziel ist **verwundet**: 1 Wunde je misslungenem Rettungswurf.

Reichweite: dein Hackbereich. Bei einem Kritischen ein Rettungswurf mehr.

## Ich bin dran | Cybermask | Hacking Program | reset | violett | ✓ | lang · kein Wurf | Ich will mich tarnen | WIP:13 | LANG | -

Kein Feind darf dich sehen. Du ersetzt deine Figur durch einen Tarnmarker (Impersonation-2).

## Ich bin dran | Tarnung | Camouflage | eye | grün | ? | Marker statt Figur | Ich will getarnt sein | - | - | -

- Beim Aufstellen legst du statt der Figur einen **Tarnmarker**.
- Wer dich angreifen will, muss dich erst **entdecken**.
- Gegen den Marker gehen nur Entdecken, Ausweichen, Warnen und Reset.
- Später erneut tarnen: lange Aktion, und kein Feind darf dich sehen.
- Als Marker gehörst du zu keinem Fireteam.

## Ich bin dran | Versteckt aufstellen | Hidden Deployment | eye | grün | ? | vor dem Spiel | Wo stehe ich am Anfang? | - | - | -

Du darfst **versteckt** beginnen: nichts steht auf dem Tisch, du merkst dir die Stelle. Der Gegner erfährt davon erst, wenn du auftauchst.

## Ich bin dran | Infiltrieren | Infiltration | move | grün | ≤9 | PH−3 für die Feindhälfte | Darf ich weiter vorne starten? | - | - | -

- Überall in **deiner** Tischhälfte: ohne Wurf.
- In der Feindhälfte: W20 ≤ **9**. Nie in seiner Aufstellzone.
- Misserfolg: Du startest am Tischrand deiner Zone, als Figur, nicht getarnt.
- Mit Infiltration kommst du in kein Fireteam.

## Ich bin dran | Nahkampf-Extra | CC Attack | cc | orange | + | gilt im Nahkampf | Was ist an meinem Nahkampf besonders? | - | - | -

- **Shock:** Alle Nahkampftreffer haben Shock-Munition.

## Ich bin dran | Kampfkunst | Martial Arts L3 | cc | orange | ≤26 | Nahkampf | Wie kämpfe ich am Feind? | - | - | -

| Was | Wirkung |
|---|---|
| Meine Zahl | **26** |
| Der Gegner | **−3** |
| Würfel | 1 Würfel mehr, 1 streichen |

Gilt in deinem Zug und beim Reagieren.

## Ich bin dran | Überraschung | Surprise Attack | eye | rot | −3 | für das Ziel | Ich greife aus der Tarnung an | - | - | -

Greifst du **als Marker** oder aus dem Versteck an (Schuss, Nahkampf oder Hack), hat das Ziel zusätzlich **−3**. Nur in deinem Zug.

## Ich bin dran | Schleichen | Stealth | move | grün | ✓ | nur in deinem Zug | Ich will unbemerkt näher | - | - | -

- Bei Bewegen oder Nichts reagiert nur, wer dich **sieht**.
- Vorsichtig bewegen geht auch in feindlichen Kontrollzonen und Hackbereichen.
- Nicht gegen Sixth Sense, Combat Instinct oder Minen. Nicht, wenn du markiert bist.

## Der Feind handelt | Tarnanzug | Mimetism | eye | grün | −6 | für den Schützen | Wie schwer bin ich zu treffen? | - | - | -

Wer auf dich schießt oder dich entdecken will, hat **−6**. Im Nahkampf hilft das nicht.

## Der Feind handelt | Ausweich-Extra | Dodge | dodge | violett | + | gilt beim Ausweichen | Was kann ich beim Ausweichen extra? | - | - | -

- **+1″:** Nach dem Ausweichen darfst du weiter laufen als sonst (schon eingerechnet).

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- CC Attack (Shock)
- Surprise Attack (-3)
- Martial Arts L3
- Camouflage
- Courage
- Hidden Deployment
- Dodge (+1″)
- Infiltration
- Mimetism (-6)
- Stealth
- Terrain (Total)
- Climbing Plus
- Hacker

### Ausrüstung
- Killer Hacking Device

### Weitere Waffen
- DA CC Weapon (PS=6)
- Shock Mine

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
