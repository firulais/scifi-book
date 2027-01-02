# Vhaeron: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Vhaeron
Nr: 114
Listen: Band 1 Mission 5 Shasvastii 150; Band 1 Mission 5 Shasvastii 300
Unterzeile: Shasvastii Expeditionary Force · Shasvastii Sabotage And Destruction Unit Caliban
Ausweis: vhaeron-ausweis
Rolle: Sprengpionier | Geduldiger Shasvastii-Sprenger.
Rolle: Abstand halten | Erst sprengen, dann Pulzar und SMG. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 4-4 | Inch
Wert: BS | 12 | Schuss
Wert: PH | 13 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 1 | Panzer
Klein: CC 23 · BTS 0 · VITA 1 · S 2 · 28 Pkt · 0 SWC
Waffe: - | Submachine Gun · 3 Würfel | g 1 15 0–8″ ; y 1 12 8–16″ ; y 1 9 16–24″ ; o 1 6 24–32″ ; x 1 ✕ weiter
Waffe: waffe-pistole | Pistol · 2 Würfel | g 1 15 0–8″ ; y 1 12 8–16″ ; o 1 6 16–24″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Submachine Gun ≤ 7 + ARM · Pistol ≤ 9 + ARM

@Zug
Titel: Dein Zug
Unterzeile: Vhaeron · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 4″ | 2 × Move: 4″ + 4″ | MOV 4-4
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | Submachine Gun | BS Attack | rot | ≤15 | 0–8″ · 3 Würfel | BS 12 | -
Kachel: shoot | Pistol | BS Attack | rot | ≤15 | 0–8″ · 2 Würfel | BS 12 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤26 | nur Base an Base | CC 23
Kachel: dodge | Ausweichen | Dodge | violett | ≤13 | dann 4″ weg | PH 13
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
Kachel: dodge | Ausweichen | Dodge | violett | ≤13 | dann 4″ weg | PH 13
Kachel: shoot | Submachine Gun | BS Attack | rot | ≤15 | 0–8″ · 1 Würfel | BS 12 | -
Kachel: shoot | Pistol | BS Attack | rot | ≤15 | 0–8″ · 1 Würfel | BS 12 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤26 | nur Base an Base | CC 23
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤8 | gegen Gewehr, Deckung 11 | ARM 1
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Vhaeron.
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
3. Stell Vhaeron ans Ziel.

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
- Passt die Weite nicht: Vhaeron bleibt stehen.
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
- **Start und Ziel** liegen außerhalb der Sicht aller Feinde und Feindmarker.
- Du bist nicht markiert (Targeted).

**Stealth:** Kontrollzonen und Hackbereiche der Feinde stören nicht.

### Wirkung
Bis 4″ bewegen, und **niemand darf reagieren**.

## Ich bin dran | Schießen: Submachine Gun | BS Attack | shoot | rot | ≤15 | 3 Würfel | Ich will mit Submachine Gun schießen | BS:12 | KURZ | -

### Darf ich?
- Vhaeron **sieht** das Ziel und ist nicht im Nahkampf.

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
- Vhaeron **sieht** das Ziel und ist nicht im Nahkampf.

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
2. Marker neben Vhaeron legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| bis 16″ | **12** | 9 |
| 16–24″ | **9** | 6 |

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst Vhaeron wieder einen Befehl oder reagierst anders.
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
3. Das Ziel rettet: W20 **≤ 6 + ARM/2, 3 Würfe** (D-Charges).

## Ich bin dran | Ingenieur | Engineer | shield | grün | ≤13 | kurz · WIP-Wurf | Eine Maschine ist beschädigt | WIP:13 | KURZ | -

1. Deine Base berührt ein Ziel mit **STR**.
2. W20 ≤ **13**.
3. Erfolg: eine Wunde weg. Bei Remote Presence reicht ein Erfolg, um es aufzuwecken.
4. Misserfolg: **eine Wunde mehr.**

## Ich bin dran | Hinlegen und Deckung | Prone / Partial Cover | shield | blau | −3 | für den Schützen | Ich will mich schützen | - | - | -

### Deckung
Deine Base berührt Gelände, das dich **teilweise** verdeckt:
- Der Schütze hat **−3**.
- Du rettest mit **+3**.

**Mimetism:** Wer auf dich schießt oder dich entdecken will, hat **−3**.

### Hinlegen und Aufstehen
- Nur am Anfang oder Ende einer Bewegung.
- Liegend läufst du halb so weit (2″).

## Der Feind handelt | Reagieren | ARO | shoot | rot | 1 | Reaktion, kostet nichts | Der Feind tut etwas. Was darf ich? | - | - | -

| Lage | Was geht |
|---|---|
| Vhaeron **sieht** ihn | alles auf der Reaktionskarte |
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

## Ich bin dran | Tarnung | Camouflage | eye | grün | ? | Marker statt Figur | Ich will getarnt sein | - | - | -

- Beim Aufstellen legst du statt der Figur einen **Tarnmarker**.
- Wer dich angreifen will, muss dich erst **entdecken**.
- Gegen den Marker gehen nur Entdecken, Ausweichen, Warnen und Reset.
- Später erneut tarnen: lange Aktion, und kein Feind darf dich sehen.
- Als Marker gehörst du zu keinem Fireteam.

## Ich bin dran | Vorgeschoben starten | Forward Deployment | move | grün | +8″ | über die Aufstellzone hinaus | Wie weit vorne darf ich starten? | - | - | -

Du darfst **+8″** weiter vorne aufgestellt werden als deine Aufstellzone. Nicht Base an Base mit Feinden oder Missionszielen.

## Ich bin dran | Kampfkunst | Martial Arts L3 | cc | orange | ≤26 | Nahkampf | Wie kämpfe ich am Feind? | - | - | -

| Was | Wirkung |
|---|---|
| Meine Zahl | **26** |
| Der Gegner | **−3** |
| Würfel | 1 Würfel mehr, 1 streichen |

Gilt in deinem Zug und beim Reagieren.

## Ich bin dran | Protheion | Protheion | cc | orange | +1 | Leben je Wunde | Heile ich im Nahkampf? | - | - | -

Für jede Wunde, die du im Nahkampf zufügst, heilst du **1 eigene**. Ohne Wunde steigt dein VITA, höchstens um 2. Nur gegen Ziele mit VITA.

## Ich bin dran | Überraschung | Surprise Attack | eye | rot | −3 | für das Ziel | Ich greife aus der Tarnung an | - | - | -

Greifst du **als Marker** oder aus dem Versteck an (Schuss, Nahkampf oder Hack), hat das Ziel zusätzlich **−3**. Nur in deinem Zug.

## Ich bin dran | GizmoKit | GizmoKit | shield | grün | PH | kurz · PH-Wurf des Ziels | Ich repariere einen Remote | - | KURZ | -

Ziel: eigene Figur mit **STR**.
- **Berühren:** kein Wurf von dir.
- **Aus der Ferne:** Schuss mit BS 12 und den üblichen Abzügen.

Dann würfelt das Ziel auf sein PH. Erfolg: eine Wunde weg. Misserfolg: **eine Wunde mehr**.

## Ich bin dran | Entschärfen | Deactivator | reset | grün | ≤13 | kurz · WIP-Wurf | Da liegt ein feindliches Gerät | - | KURZ | -

Ziel: Mine, Repeater oder anderes Gerät des Gegners, in Sicht oder Kontrollzone. Keine Tarnmarker.
Reichweite: bis 8″ **19**, 8–16″ **16**, 16–24″ **7**. Erfolg: Gerät weg. Es kann in diesem Befehl noch auslösen.

## Ich bin dran | Schleichen | Stealth | move | grün | ✓ | nur in deinem Zug | Ich will unbemerkt näher | - | - | -

- Bei Bewegen oder Nichts reagiert nur, wer dich **sieht**.
- Vorsichtig bewegen geht auch in feindlichen Kontrollzonen und Hackbereichen.
- Nicht gegen Sixth Sense, Combat Instinct oder Minen. Nicht, wenn du markiert bist.

## Der Feind handelt | Tarnanzug | Mimetism | eye | grün | −3 | für den Schützen | Wie schwer bin ich zu treffen? | - | - | -

Wer auf dich schießt oder dich entdecken will, hat **−3**. Im Nahkampf hilft das nicht.

## Der Feind handelt | Ausweich-Extra | Dodge | dodge | violett | + | gilt beim Ausweichen | Was kann ich beim Ausweichen extra? | - | - | -

- **+2″:** Nach dem Ausweichen darfst du weiter laufen als sonst (schon eingerechnet).

## Mir passiert etwas | Immunität | Immunity | shield | grün | ✓ | Shock | Wirkt die Spezialmunition? | - | - | -

Gegen **Shock** gilt: Der Treffer zählt wie normale Munition, ohne Sonderwirkung. Bei einem Kritischen machst du den Zusatzwurf trotzdem. Nicht gegen Hackerangriffe.

## Mir passiert etwas | Shasvastii-Keim | Shasvastii | shield | grün | ✓ | statt bewusstlos | Ich gehe zu Boden | - | - | -

Statt bewusstlos wirst du auf Wunsch zum **Keim**. Er zählt während des Spiels weiter mit, am Spielende nicht. Shock-Munition tötet dich sofort.

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Shasvastii
- Surprise Attack (-3)
- Forward Deployment (+8″)
- Dodge (+2″)
- Mimetism (-3)
- Protheion
- Stealth
- Martial Arts L3
- Courage
- Camouflage
- Immunity (Shock)
- Engineer

### Ausrüstung
- Deactivator
- GizmoKit

### Weitere Waffen
- Pulzar
- D-Charges
- CC Weapon (PS=5)

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
