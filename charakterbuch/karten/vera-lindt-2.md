# Vera Lindt: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Vera Lindt
Nr: 96
Listen: Band 1 Mission 4 PanO 150; Band 1 Mission 4 PanO 300
Unterzeile: PanOceania · Motorized Bounty Hunters
Ausweis: vera-lindt-ausweis
Rolle: Kopfgeldjägerin | Nomadin, direkt und freiheitsliebend.
Rolle: Nahkampf | Nah ran und mit Schrot Druck machen. | shield
Rolle: Befehl | Irregulär: nur für diese Figur.
Wert: MOV | 8-6 | Inch
Wert: BS | 12 | Schuss
Wert: PH | 10 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 1 | Panzer
Klein: CC 17 · BTS 3 · VITA 1 · S 4 · 16 Pkt · 0,5 SWC
Waffe: - | Red Fury · 4 Würfel | y 1 12 0–8″ ; g 1 15 8–24″ ; y 1 9 24–40″ ; o 1 6 40–48″ ; x 1 ✕ weiter
Waffe: - | Breaker Pistol · 2 Würfel | g 1 15 0–8″ ; y 1 12 8–16″ ; o 1 6 16–24″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Red Fury ≤ 7 + ARM · Breaker Pistol ≤ 8 + BTS/2

@Zug
Titel: Dein Zug
Unterzeile: Vera Lindt · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 8″ | 2 × Move: 8″ + 6″ | MOV 8-6
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | Red Fury | BS Attack | rot | ≤15 | 8–24″ · 4 Würfel | BS 12 | -
Kachel: shoot | Breaker Pistol | BS Attack | rot | ≤15 | 0–8″ · 2 Würfel | BS 12 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤17 | nur Base an Base | CC 17
Kachel: dodge | Ausweichen | Dodge | violett | ≤10 | dann 4″ weg | PH 10
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: idle | Nichts | Idle | grau | — | stehen bleiben | -
Lang: jump | Springen | Jump | grün | 10″ | über Lücken
Lang: supp | Sperrfeuer | Suppressive Fire | rot | 3 W | bis 24″
Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset

@Reaktion
Titel: Reaktion!
Unterzeile: Feind handelt · du wählst 1 · kostet nichts
Schritte: Siehst du ihn? ; Wähle 1 ; Würfeln
Kachel: idle | Nichts | Idle | grau | — | nicht auffallen | -
Kachel: dodge | Ausweichen | Dodge | violett | ≤10 | dann 4″ weg | PH 10
Kachel: shoot | Red Fury | BS Attack | rot | ≤15 | 8–24″ · 1 Würfel | BS 12 | -
Kachel: shoot | Breaker Pistol | BS Attack | rot | ≤15 | 0–8″ · 1 Würfel | BS 12 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤17 | nur Base an Base | CC 17
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤8 | gegen Gewehr, Deckung 11 | ARM 1
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Vera Lindt.
2. Sag die **1. Aktion** an. Bei Bewegung: Figur ans Ziel stellen.
3. Der Gegner sagt seine **Reaktion (ARO)** an.
4. Sag die **2. Aktion** an.
5. Jetzt erst messen, würfeln, Wirkung anwenden.

### Was ich kombinieren darf
| 1. Aktion | 2. Aktion |
|---|---|
| Bewegen, Entdecken, Nichts | Bewegen, Entdecken, Nichts |
| Bewegen, Entdecken, Nichts | Schießen, Nahkampf, Ausweichen, Reset |
| **oder 1 lange Aktion** | Springen, Unterdrückungsfeuer |

**Ungestüm (Impetuous):** Vor den Befehlen darfst du Vera Lindt einmal ohne Befehl aktivieren.

**Irregulär:** Der Befehl von Vera Lindt gehört nur Vera Lindt.

## Ich bin dran | Laufen | Move | move | grün | 8″ | kurz · kein Wurf | Ich will wohin | MOV:8-6 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Vera Lindt ans Ziel.

| Ich sage | Ich komme |
|---|---|
| 1 × Bewegen | bis 8″ |
| 2 × Bewegen | bis 8″ + 6″ |

## Ich bin dran | Hindernis | Move / Jump / Climb | jump | grün | ? | erst die Höhe prüfen | Da ist etwas im Weg | - | - | -

| Was ist da? | Was ich tue | Wie weit |
|---|---|---|
| **Niedrig:** nicht höher als deine Silhouette (S 4) | **Bewegen** | 8″ |
| **Höher**, oder eine Lücke | **Springen** | 10″ |

Mit dem Motorrad kannst du **nicht klettern** und nicht nach oben springen.

## Ich bin dran | Springen | Jump | jump | grün | 10″ | lang · kein Wurf | Ich will springen | - | LANG | -

### So geht's
1. „Springen“ ansagen.
2. Miss höchstens **10″**: weit, hinunter oder im Bogen.
3. Am Ziel muss die ganze Base Platz haben.

### Achtung
- Passt die Weite nicht: Vera Lindt bleibt stehen.
- Keine Deckung während dieses Befehls.

## Ich bin dran | Schießen: Red Fury | BS Attack | shoot | rot | ≤15 | 4 Würfel | Ich will mit Red Fury schießen | BS:12 | KURZ | -

### Darf ich?
- Vera Lindt **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **12** | 9 |
| 8–24″ | **15** | 12 |
| 24–40″ | **9** | 6 |
| 40–48″ | **6** | 3 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 7 + ARM**, in Deckung +3.

## Ich bin dran | Schießen: Breaker Pistol | BS Attack | shoot | rot | ≤15 | 2 Würfel | Ich will mit Breaker Pistol schießen | BS:12 | KURZ | -

### Darf ich?
- Vera Lindt **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **15** | 12 |
| 8–16″ | **12** | 9 |
| 16–24″ | **6** | 3 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 8 + BTS/2**, in Deckung +3.

## Ich bin dran | Unterdrückungsfeuer | Suppressive Fire | supp | rot | ≤12 | lang · dann 3 Würfel | Ich will einen Weg sperren | BS:12 | LANG | -

### So geht's
1. „Unterdrückungsfeuer“ mit **Red Fury** ansagen. Kein Wurf.
2. Marker neben Vera Lindt legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| bis 16″ | **12** | 9 |
| 16–24″ | **9** | 6 |

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst Vera Lindt wieder einen Befehl oder reagierst anders.
- Nervenprobe misslungen, Nahkampf, bewusstlos oder kein Lieutenant mehr.

## Ich bin dran | Entdecken | Discover | eye | blau | ≤16 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:13 | KURZ | -

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **16** | **13** |
| 8–32″ | **13** | **10** |
| 32–48″ | **10** | **7** |
| 48–96″ | **7** | **4** |

## Ich bin dran | Nahkampf | CC Attack | cc | orange | ≤17 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:17 | KURZ | -

### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **17** ist ein Treffer.

## Ich bin dran | Deckung | Prone / Partial Cover | shield | blau | +3 | beim Retten | Ich will mich schützen | - | - | -

### Deckung
Deine Base berührt Gelände, das dich **teilweise** verdeckt:
- Der Schütze hat **keinen** Abzug (Limited Cover).
- Du rettest mit **+3**.

**Mimetism:** Wer auf dich schießt oder dich entdecken will, hat **−3**.

## Der Feind handelt | Reagieren | ARO | shoot | rot | 1 | Reaktion, kostet nichts | Der Feind tut etwas. Was darf ich? | - | - | -

| Lage | Was geht |
|---|---|
| Vera Lindt **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤10 | PH-Wurf · dann 4″ | Ich will ausweichen | PH:10 | KURZ | -

### So geht's
1. W20 ≤ **10**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **4″** bewegen.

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
| 3. | sonst nichts (du kannst dich nicht hinlegen) |

## Ich bin dran | Beute | Booty | idle | blau | W20 | vor dem Spiel | Was habe ich gefunden? | - | - | -

Du darfst den Wurf wiederholen.


Nach dem Aufstellen würfelst du einmal auf die Booty-Tabelle. Der Fund kommt **zusätzlich** dazu.

| W20 | Fund | W20 | Fund |
|---|---|---|---|
| 1–2 | +1 ARM | 13 | Panzerfaust |
| 3–4 | Light Flamethrower | 14 | Monofilament CC |
| 5–6 | Granaten | 15 | MOV 8-4 |
| 7–8 | DA CC Weapon | 16 | MULTI Rifle |
| 9 | Multispectral Visor L1 | 17 | MULTI Sniper |
| 10 | EXP CC Weapon | 18 | +4 ARM |
| 11 | Adhesive Launcher | 19 | Mimetism (−6) |
| 12 | +2 ARM | 20 | HMG |

## Ich bin dran | Ungestüm | Impetuous | move | orange | 0 | Befehle nötig | Was mache ich ohne Befehl? | - | - | -

Vor den Befehlen darfst du einmal gratis handeln:
- Bewegen mit Schlag, Schuss, Ausweichen oder nochmal Bewegen,
- oder Springen, Klettern, Berserk.

Dabei läufst du immer **voll** Richtung Feind.

## Der Feind handelt | Tarnanzug | Mimetism | eye | grün | −3 | für den Schützen | Wie schwer bin ich zu treffen? | - | - | -

Wer auf dich schießt oder dich entdecken will, hat **−3**. Im Nahkampf hilft das nicht.

## Der Feind handelt | Ausweich-Extra | Dodge | dodge | violett | + | gilt beim Ausweichen | Was kann ich beim Ausweichen extra? | - | - | -

- **+2″:** Nach dem Ausweichen darfst du weiter laufen als sonst (schon eingerechnet).

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Booty (ReRoll)
- Limited Cover
- Dodge (+2″)
- Mimetism (-3)
- Impetuous

### Ausrüstung
- Motorcycle

### Weitere Waffen
- PARA CC Weapon (-6)

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
