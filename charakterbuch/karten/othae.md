# Othae: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Othae
Nr: 9
Listen: Band 1 Mission 1 Shasvastii 150; Band 1 Mission 1 Shasvastii 300; Band 1 Mission 2 Shasvastii 150; Band 1 Mission 2 Shasvastii 300; Band 1 Mission 3 Shasvastii 150; Band 1 Mission 3 Shasvastii 300; Band 1 Mission 4 Shasvastii 150; Band 1 Mission 4 Shasvastii 300; Band 1 Mission 5 Shasvastii 150; Band 1 Mission 5 Shasvastii 300
Unterzeile: Shasvastii Expeditionary Force · Shasvastii Seed-Soldiers
Ausweis: othae-ausweis
Rolle: Samenwächter | Bewahrt, was vom Volk übrig bleibt.
Rolle: Mine zuerst | Mine legen, dann Schrotflinte. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 4-4 | Inch
Wert: BS | 11 | Schuss
Wert: PH | 11 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 0 | Panzer
Klein: CC 16 · BTS 3 · VITA 1 · S 2 · 15 Pkt · 0 SWC
Waffe: - | Boarding Shotgun · 2 Würfel | g 1 17 0–8″ ; y 1 11 8–16″ ; o 1 8 16–24″ ; x 1 ✕ weiter
Waffe: - | Panzerfaust · 1 Würfel | o 1 8 0–8″ ; y 1 11 8–16″ ; g 1 14 16–32″ ; o 1 8 32–48″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Boarding Shotgun ≤ 6 + ARM/2 · Panzerfaust ≤ 6 + ARM/2, 3 Würfe

@Zug
Titel: Dein Zug
Unterzeile: Othae · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 4″ | 2 × Move: 4″ + 4″ | MOV 4-4
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | Boarding Shotgun | BS Attack | rot | ≤17 | 0–8″ · 2 Würfel | BS 11 | -
Kachel: shoot | Panzerfaust | BS Attack | rot | ≤14 | 16–32″ · 1 Würfel | BS 11 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤16 | nur Base an Base | CC 16
Kachel: dodge | Ausweichen | Dodge | violett | ≤11 | dann 2″ weg | PH 11
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: idle | Nichts | Idle | grau | — | stehen bleiben | -
Lang: move | Vorsichtig | Cautious Move | blau | 4″ | ungesehen
Lang: jump | Springen | Jump | grün | 6″ | über Lücken
Lang: climb | Klettern | Climb | grün | 6″ | Wände hoch
Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset

@Reaktion
Titel: Reaktion!
Unterzeile: Feind handelt · du wählst 1 · kostet nichts
Schritte: Siehst du ihn? ; Wähle 1 ; Würfeln
Kachel: idle | Nichts | Idle | grau | — | nicht auffallen | -
Kachel: dodge | Ausweichen | Dodge | violett | ≤11 | dann 2″ weg | PH 11
Kachel: shoot | Boarding Shotgun | BS Attack | rot | ≤17 | 0–8″ · 1 Würfel | BS 11 | -
Kachel: shoot | Panzerfaust | BS Attack | rot | ≤14 | 16–32″ · 1 Würfel | BS 11 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤16 | nur Base an Base | CC 16
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤7 | gegen Gewehr, Deckung 10 | ARM 0
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Othae.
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

## Ich bin dran | Laufen | Move | move | grün | 4″ | kurz · kein Wurf | Ich will wohin | MOV:4-4 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Othae ans Ziel.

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
- Passt die Weite nicht: Othae bleibt stehen.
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

## Ich bin dran | Schießen: Boarding Shotgun | BS Attack | shoot | rot | ≤17 | 2 Würfel | Ich will mit Boarding Shotgun schießen | BS:11 | KURZ | -

### Darf ich?
- Othae **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **17** | 14 |
| 8–16″ | **11** | 8 |
| 16–24″ | **8** | 5 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 6 + ARM/2**, in Deckung +3.

## Ich bin dran | Schießen: Panzerfaust | BS Attack | shoot | rot | ≤14 | 1 Würfel | Ich will mit Panzerfaust schießen | BS:11 | KURZ | -

### Darf ich?
- Othae **sieht** das Ziel und ist nicht im Nahkampf.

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

## Ich bin dran | Nahkampf | CC Attack | cc | orange | ≤16 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:16 | KURZ | -

### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **16** ist ein Treffer.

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
| Othae **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤11 | PH-Wurf · dann 2″ | Ich will ausweichen | PH:11 | KURZ | -

### So geht's
1. W20 ≤ **11**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **2″** bewegen.

### Meine Zahl ist nur 8, wenn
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

## Mir passiert etwas | Getroffen | Saving Roll | shield | rot | ≤7 | Rettungswurf gegen ein Gewehr | Ich werde getroffen | ARM:0 | - | -

### Retten: 1 W20 je Treffer
Zahl = **Stärke der feindlichen Waffe + ARM 0** (oder BTS 3, wenn die Waffe das verlangt). In Deckung +3.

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

## Ich bin dran | Überraschung | Surprise Attack | eye | rot | −3 | für das Ziel | Ich greife aus der Tarnung an | - | - | -

Greifst du **als Marker** oder aus dem Versteck an (Schuss, Nahkampf oder Hack), hat das Ziel zusätzlich **−3**. Nur in deinem Zug.

## Mir passiert etwas | Shasvastii-Keim | Shasvastii | shield | grün | ✓ | statt bewusstlos | Ich gehe zu Boden | - | - | -

Statt bewusstlos wirst du auf Wunsch zum **Keim**. Er zählt während des Spiels weiter mit, am Spielende nicht. Shock-Munition tötet dich sofort.

## Ich bin dran | Verwandlung | Transmutation | reset | violett | ! | Hatching | Wann verwandle ich mich? | - | - | -

Du beginnst als **Keim**. Sagst du als erste Aktion eine Bewegung an oder weichst als Reaktion erfolgreich aus, wirst du zur ausgewachsenen Form.

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Surprise Attack (-3)
- Shasvastii
- Transmutation (Hatching)

### Weitere Waffen
- Chest Mine
- Boarding Pistol
- PARA CC Weapon

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
