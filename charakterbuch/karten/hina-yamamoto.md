# Hina Yamamoto: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Hina Yamamoto
Nr: 157
Listen: Band 2 Mission 1 Shindenbutai 300; Band 2 Mission 2 Shindenbutai 300; Band 2 Mission 3 Shindenbutai 300; Band 2 Mission 4 Shindenbutai 300; Band 2 Mission 5 Shindenbutai 300
Unterzeile: Shindenbutai · Kurayami Ninjas
Ausweis: hina-yamamoto-ausweis
Rolle: Kurayami-Ninja | Leise Kämpferin, die im Schatten bleibt.
Rolle: Abstand halten | Bleib auf Abstand und nutze die Mine. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 4-4 | Inch
Wert: BS | 11 | Schuss
Wert: PH | 13 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 0 | Panzer
Klein: CC 22 · BTS 3 · VITA 1 · S 2 · 22 Pkt · 0 SWC
Waffe: - | Submachine Gun · 3 Würfel | g 1 14 0–8″ ; y 1 11 8–16″ ; o 1 8 16–24″ ; o 1 5 24–32″ ; x 1 ✕ weiter
Waffe: waffe-pistole | Pistol · 2 Würfel | g 1 14 0–8″ ; y 1 11 8–16″ ; o 1 5 16–24″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Submachine Gun ≤ 7 + ARM · Pistol ≤ 9 + ARM

@Zug
Titel: Dein Zug
Unterzeile: Hina Yamamoto · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 4″ | 2 × Move: 4″ + 4″ | MOV 4-4
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | Submachine Gun | BS Attack | rot | ≤14 | 0–8″ · 3 Würfel | BS 11 | -
Kachel: shoot | Pistol | BS Attack | rot | ≤14 | 0–8″ · 2 Würfel | BS 11 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤25 | nur Base an Base | CC 22
Kachel: dodge | Ausweichen | Dodge | violett | ≤13 | dann 3″ weg | PH 13
Kachel: jump | Springen | Jump | grün | 6″ | auch mit Schuss | MOV 4-4
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Lang: move | Vorsichtig | Cautious Move | blau | 4″ | ungesehen
Lang: climb | Klettern | Climb | grün | 6″ | Wände hoch
Lang: supp | Sperrfeuer | Suppressive Fire | rot | 3 W | bis 24″
Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset

@Reaktion
Titel: Reaktion!
Unterzeile: Feind handelt · du wählst 1 · kostet nichts
Schritte: Siehst du ihn? ; Wähle 1 ; Würfeln
Kachel: idle | Nichts | Idle | grau | — | nicht auffallen | -
Kachel: dodge | Ausweichen | Dodge | violett | ≤13 | dann 3″ weg | PH 13
Kachel: shoot | Submachine Gun | BS Attack | rot | ≤14 | 0–8″ · 1 Würfel | BS 11 | -
Kachel: shoot | Pistol | BS Attack | rot | ≤14 | 0–8″ · 1 Würfel | BS 11 | waffe-pistole
Kachel: cc | Nahkampf | CC Attack | orange | ≤25 | nur Base an Base | CC 22
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤7 | gegen Gewehr, Deckung 10 | ARM 0
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Hina Yamamoto.
2. Sag die **1. Aktion** an. Bei Bewegung: Figur ans Ziel stellen.
3. Der Gegner sagt seine **Reaktion (ARO)** an.
4. Sag die **2. Aktion** an.
5. Jetzt erst messen, würfeln, Wirkung anwenden.

### Was ich kombinieren darf
| 1. Aktion | 2. Aktion |
|---|---|
| Bewegen, Entdecken, Nichts | Bewegen, Entdecken, Nichts |
| Bewegen, Entdecken, Nichts | Schießen, Nahkampf, Ausweichen, Reset |
| **oder 1 lange Aktion** | Klettern, Vorsichtig bewegen, Unterdrückungsfeuer |

## Ich bin dran | Laufen | Move | move | grün | 4″ | kurz · kein Wurf | Ich will wohin | MOV:4-4 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Hina Yamamoto ans Ziel.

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

## Ich bin dran | Springen | Jump | jump | grün | 6″ | kurz · auch mit Schuss | Ich will springen | - | KURZ | -

### So geht's
1. „Springen“ ansagen.
2. Miss höchstens **6″**: weit, hinauf, hinunter oder im Bogen.
3. Am Ziel muss die ganze Base Platz haben.

### Achtung
- Passt die Weite nicht: Hina Yamamoto bleibt stehen.
- Keine Deckung während dieses Befehls.
- Liegst du, stehst du durch den Sprung auf.

**Super-Jump:** Kurz darfst du dabei auch schießen. Als lange Aktion springst du bis **8″**.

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

## Ich bin dran | Schießen: Submachine Gun | BS Attack | shoot | rot | ≤14 | 3 Würfel | Ich will mit Submachine Gun schießen | BS:11 | KURZ | -

### Darf ich?
- Hina Yamamoto **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **14** | 11 |
| 8–16″ | **11** | 8 |
| 16–24″ | **8** | 5 |
| 24–32″ | **5** | 2 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 7 + ARM**, in Deckung +3.

## Ich bin dran | Schießen: Pistol | BS Attack | shoot | rot | ≤14 | 2 Würfel | Ich will mit Pistol schießen | BS:11 | KURZ | waffe-pistole

### Darf ich?
- Hina Yamamoto **sieht** das Ziel und ist nicht im Nahkampf.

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
1. „Unterdrückungsfeuer“ mit **Submachine Gun** ansagen. Kein Wurf.
2. Marker neben Hina Yamamoto legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| bis 16″ | **11** | 8 |
| 16–24″ | **8** | 5 |

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst Hina Yamamoto wieder einen Befehl oder reagierst anders.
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
3. Das Ziel rettet: W20 **≤ 8 + ARM, 2 Würfe** (DA CC Weapon).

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
| Hina Yamamoto **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤13 | PH-Wurf · dann 3″ | Ich will ausweichen | PH:13 | KURZ | -

### So geht's
1. W20 ≤ **13**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **3″** bewegen.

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

**Courage:** Du darfst ohne Wurf bestehen und stehen bleiben. Sonst WIP-Wurf ≤ **13**.

### Bei Misserfolg: das Erste, was geht
| Wahl | Was du tust |
|---|---|
| 1. | bis 2″ aus der Sicht der Angreifer |
| 2. | sonst bis 2″ in Deckung |
| 3. | sonst hinlegen |

## Ich bin dran | Versteckt aufstellen | Hidden Deployment | eye | grün | ? | vor dem Spiel | Wo stehe ich am Anfang? | - | - | -

Du darfst **versteckt** beginnen: nichts steht auf dem Tisch, du merkst dir die Stelle. Der Gegner erfährt davon erst, wenn du auftauchst.

## Ich bin dran | Infiltrieren | Infiltration | move | grün | ≤10 | PH−3 für die Feindhälfte | Darf ich weiter vorne starten? | - | - | -

- Überall in **deiner** Tischhälfte: ohne Wurf.
- In der Feindhälfte: W20 ≤ **10**. Nie in seiner Aufstellzone.
- Misserfolg: Du startest am Tischrand deiner Zone, als Figur, nicht getarnt.
- Mit Infiltration kommst du in kein Fireteam.

## Ich bin dran | Kampfkunst | Martial Arts L2 | cc | orange | ≤25 | Nahkampf | Wie kämpfe ich am Feind? | - | - | -

| Was | Wirkung |
|---|---|
| Meine Zahl | **25** |
| Der Gegner | **−3** |
| Würfel | keine Änderung |

Gilt in deinem Zug und beim Reagieren.

## Ich bin dran | Überraschung | Surprise Attack | eye | rot | −3 | für das Ziel | Ich greife aus der Tarnung an | - | - | -

Greifst du **als Marker** oder aus dem Versteck an (Schuss, Nahkampf oder Hack), hat das Ziel zusätzlich **−3**. Nur in deinem Zug.

## Ich bin dran | Schleichen | Stealth | move | grün | ✓ | nur in deinem Zug | Ich will unbemerkt näher | - | - | -

- Bei Bewegen oder Nichts reagiert nur, wer dich **sieht**.
- Vorsichtig bewegen geht auch in feindlichen Kontrollzonen und Hackbereichen.
- Nicht gegen Sixth Sense, Combat Instinct oder Minen. Nicht, wenn du markiert bist.

## Der Feind handelt | Tarnanzug | Mimetism | eye | grün | −3 | für den Schützen | Wie schwer bin ich zu treffen? | - | - | -

Wer auf dich schießt oder dich entdecken will, hat **−3**. Im Nahkampf hilft das nicht.

## Der Feind handelt | Blendbombe | Bangbomb | dodge | violett | +4 | beim Ausweichen | Hilft mir die Bangbomb? | - | - | -

Beim **Ausweichen** hast du **+4** gegen Angreifer, die du siehst oder die in 8″ sind. Nicht gegen Schablonenwaffen.

## Der Feind handelt | Ausweich-Extra | Dodge | dodge | violett | + | gilt beim Ausweichen | Was kann ich beim Ausweichen extra? | - | - | -

- **+1″:** Nach dem Ausweichen darfst du weiter laufen als sonst (schon eingerechnet).

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Martial Arts L2
- Surprise Attack (-3)
- Courage
- Hidden Deployment
- Dodge (+1″)
- Mimetism (-3)
- Infiltration
- Stealth
- Super-Jump
- Terrain (Total)

### Ausrüstung
- Bangbomb (+4)

### Weitere Waffen
- Viral Mine
- DA CC Weapon (PS=6)

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
