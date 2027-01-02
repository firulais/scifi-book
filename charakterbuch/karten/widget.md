# Widget: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Widget
Nr: 124
Listen: Band 1 Mission 1 Shasvastii 150; Band 1 Mission 1 Shasvastii 300; Band 1 Mission 2 Shasvastii 150; Band 1 Mission 2 Shasvastii 300
Unterzeile: Shasvastii Expeditionary Force · Taigha Creatures
Ausweis: widget-ausweis
Rolle: Taigha-Kreatur | Widget ist ein schnelles Alien-Tier.
Rolle: Nah und schnell | Nutze Nähe und Tempo für Angriffe. | shield
Rolle: Befehl | Irregulär: nur für diese Figur.
Wert: MOV | 6-4 | Inch
Wert: BS | 9 | Schuss
Wert: PH | 13 | Körper
Wert: WIP | 12 | Kopf
Wert: ARM | 0 | Panzer
Klein: CC 21 · BTS 0 · VITA 1 · S 1 · 6 Pkt · 0 SWC
Fuß: Ziel in Deckung: jede Zahl −3

@Zug
Titel: Dein Zug
Unterzeile: Widget · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 6″ | 2 × Move: 6″ + 4″ | MOV 6-4
Kachel: eye | Entdecken | Discover | blau | ≤15 | bis 8″ | WIP 12
Kachel: cc | Nahkampf | CC Attack | orange | ≤21 | nur Base an Base | CC 21
Kachel: dodge | Ausweichen | Dodge | violett | ≤16 | dann 4″ weg | PH 13
Kachel: reset | Reset | Reset | blau | ≤12 | gegen Hacker | WIP 12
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
Kachel: dodge | Ausweichen | Dodge | violett | ≤16 | dann 4″ weg | PH 13
Kachel: cc | Nahkampf | CC Attack | orange | ≤21 | nur Base an Base | CC 21
Kachel: eye | Entdecken | Discover | blau | ≤15 | bis 8″ | WIP 12
Kachel: reset | Reset | Reset | blau | ≤12 | gegen Hacker | WIP 12
Kachel: shield | Getroffen | Saving Roll | blau | ≤7 | gegen Gewehr | ARM 0
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Widget.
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

**Ungestüm (Impetuous):** Vor den Befehlen darfst du Widget einmal ohne Befehl aktivieren.

**Irregulär:** Der Befehl von Widget gehört nur Widget.

## Ich bin dran | Laufen | Move | move | grün | 6″ | kurz · kein Wurf | Ich will wohin | MOV:6-4 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Widget ans Ziel.

| Ich sage | Ich komme |
|---|---|
| 1 × Bewegen | bis 6″ |
| 2 × Bewegen | bis 6″ + 4″ |
| 1 × Bewegen, liegend | bis 3″ |

## Ich bin dran | Hindernis | Move / Jump / Climb | jump | grün | ? | erst die Höhe prüfen | Da ist etwas im Weg | - | - | -

| Was ist da? | Was ich tue | Wie weit |
|---|---|---|
| **Niedrig:** nicht höher als deine Silhouette (S 1) | **Bewegen** | 6″ |
| **Höher**, oder eine Lücke | **Springen** | 8″ |
| **Senkrechte Wand** | **Klettern** | 8″ |

## Ich bin dran | Springen | Jump | jump | grün | 8″ | lang · kein Wurf | Ich will springen | - | LANG | -

### So geht's
1. „Springen“ ansagen.
2. Miss höchstens **8″**: weit, hinauf, hinunter oder im Bogen.
3. Am Ziel muss die ganze Base Platz haben.

### Achtung
- Passt die Weite nicht: Widget bleibt stehen.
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

## Ich bin dran | Entdecken | Discover | eye | blau | ≤15 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:12 | KURZ | -

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **15** | **12** |
| 8–32″ | **12** | **9** |
| 32–48″ | **9** | **6** |
| 48–96″ | **6** | **3** |

## Ich bin dran | Nahkampf | CC Attack | cc | orange | ≤21 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:21 | KURZ | -

### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **21** ist ein Treffer.
3. Das Ziel rettet: W20 **≤ 8 + BTS** (Viral CC Weapon).

## Ich bin dran | Hinlegen und Deckung | Prone / Partial Cover | shield | blau | +3 | beim Retten | Ich will mich schützen | - | - | -

Du bekommst **keine Deckung** (No Cover).

### Hinlegen und Aufstehen
- Nur am Anfang oder Ende einer Bewegung.
- Liegend läufst du halb so weit (3″).

## Der Feind handelt | Reagieren | ARO | shoot | rot | 1 | Reaktion, kostet nichts | Der Feind tut etwas. Was darf ich? | - | - | -

| Lage | Was geht |
|---|---|
| Widget **sieht** ihn | alles auf der Reaktionskarte |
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
Zahl = **Stärke der feindlichen Waffe + ARM 0** (oder BTS 0, wenn die Waffe das verlangt).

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

## Ich bin dran | Berserker | Berserk | cc | orange | ! | lang · Lauf und Schlag | Ich stürme auf den Feind | - | LANG | -

Lange Aktion: laufen und im selben Befehl zuschlagen. Du darfst **beide** MOV-Werte zusammen nutzen. Du musst den Feind sehen. Erreichst du ihn nicht, passiert nichts.

## Ich bin dran | Ungestüm | Impetuous | move | orange | 0 | Befehle nötig | Was mache ich ohne Befehl? | - | - | -

Vor den Befehlen darfst du einmal gratis handeln:
- Bewegen mit Schlag, Schuss, Ausweichen oder nochmal Bewegen,
- oder Springen, Klettern, Berserk.

Dabei läufst du immer **voll** Richtung Feind.

## Der Feind handelt | Sechster Sinn | Sixth Sense | eye | blau | 360° | gegen Angreifer | Angriff von hinten | - | - | -

Auf Angreifer darfst du auch **außerhalb deiner Sicht** reagieren. Ausweichen und Reset haben dabei keine Abzüge.

## Der Feind handelt | Ausweich-Extra | Dodge | dodge | violett | + | gilt beim Ausweichen | Was kann ich beim Ausweichen extra? | - | - | -

- **+3:** Du hast +3 auf PH (schon eingerechnet).
- **+2″:** Nach dem Ausweichen darfst du weiter laufen als sonst (schon eingerechnet).

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Berserk
- Dodge (+3)
- Dodge (+2″)
- Sixth Sense
- Impetuous
- Courage
- No Cover

### Weitere Waffen
- Viral CC Weapon (PS=7)

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
