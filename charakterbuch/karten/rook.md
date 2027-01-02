# Rook: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Rook
Nr: 108
Listen: Band 1 Mission 1 PanO 150; Band 1 Mission 1 PanO 300
Unterzeile: PanOceania · Racerbots
Ausweis: rook-ausweis
Rolle: Raser auf Rädern | Kleiner, schneller Racerbot mit Sensorkopf.
Rolle: Kleben, sperren | Mit Kleber bremsen, mit Mine sperren. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 8-4 | Inch
Wert: BS | 11 | Schuss
Wert: PH | 12 | Körper
Wert: WIP | 11 | Kopf
Wert: ARM | 0 | Panzer
Klein: CC 13 · BTS 3 · STR 1 · S 2 · 9 Pkt · 0 SWC
Fuß: Ziel in Deckung: jede Zahl −3

@Zug
Titel: Dein Zug
Unterzeile: Rook · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 8″ | 2 × Move: 8″ + 4″ | MOV 8-4
Kachel: eye | Entdecken | Discover | blau | ≤14 | bis 8″ | WIP 11
Kachel: cc | Nahkampf | CC Attack | orange | ≤13 | nur Base an Base | CC 13
Kachel: dodge | Ausweichen | Dodge | violett | ≤12 | dann 4″ weg | PH 12
Kachel: reset | Reset | Reset | blau | ≤11 | gegen Hacker | WIP 11
Kachel: idle | Nichts | Idle | grau | — | stehen bleiben | -
Lang: jump | Springen | Jump | grün | 10″ | über Lücken
Lang: climb | Klettern | Climb | grün | 10″ | Wände hoch
Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset

@Reaktion
Titel: Reaktion!
Unterzeile: Feind handelt · du wählst 1 · kostet nichts
Schritte: Siehst du ihn? ; Wähle 1 ; Würfeln
Kachel: idle | Nichts | Idle | grau | — | nicht auffallen | -
Kachel: dodge | Ausweichen | Dodge | violett | ≤12 | dann 4″ weg | PH 12
Kachel: cc | Nahkampf | CC Attack | orange | ≤13 | nur Base an Base | CC 13
Kachel: eye | Entdecken | Discover | blau | ≤14 | bis 8″ | WIP 11
Kachel: reset | Reset | Reset | blau | ≤11 | gegen Hacker | WIP 11
Kachel: shield | Getroffen | Saving Roll | blau | ≤7 | gegen Gewehr | ARM 0
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Rook.
2. Sag die **1. Aktion** an. Bei Bewegung: Figur ans Ziel stellen.
3. Der Gegner sagt seine **Reaktion (ARO)** an.
4. Sag die **2. Aktion** an.
5. Jetzt erst messen, würfeln, Wirkung anwenden.

### Was ich kombinieren darf
| 1. Aktion | 2. Aktion |
|---|---|
| Bewegen, Entdecken, Nichts | Bewegen, Entdecken, Nichts |
| Bewegen, Entdecken, Nichts | Schießen, Nahkampf, Ausweichen, Reset |
| **oder 1 lange Aktion** | Springen, Klettern |

## Ich bin dran | Laufen | Move | move | grün | 8″ | kurz · kein Wurf | Ich will wohin | MOV:8-4 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Rook ans Ziel.

| Ich sage | Ich komme |
|---|---|
| 1 × Bewegen | bis 8″ |
| 2 × Bewegen | bis 8″ + 4″ |
| 1 × Bewegen, liegend | bis 4″ |

## Ich bin dran | Hindernis | Move / Jump / Climb | jump | grün | ? | erst die Höhe prüfen | Da ist etwas im Weg | - | - | -

| Was ist da? | Was ich tue | Wie weit |
|---|---|---|
| **Niedrig:** nicht höher als deine Silhouette (S 2) | **Bewegen** | 8″ |
| **Höher**, oder eine Lücke | **Springen** | 10″ |
| **Senkrechte Wand** | **Klettern** | 10″ |

## Ich bin dran | Springen | Jump | jump | grün | 10″ | lang · kein Wurf | Ich will springen | - | LANG | -

### So geht's
1. „Springen“ ansagen.
2. Miss höchstens **10″**: weit, hinauf, hinunter oder im Bogen.
3. Am Ziel muss die ganze Base Platz haben.

### Achtung
- Passt die Weite nicht: Rook bleibt stehen.
- Keine Deckung während dieses Befehls.
- Liegst du, stehst du durch den Sprung auf.

## Ich bin dran | Klettern | Climb | climb | grün | 10″ | lang · kein Wurf | Ich will hinauf oder hinunter | - | LANG | -

### So geht's
1. Deine Base **berührt** die Wand schon.
2. Miss die Höhe, bis **10″**.
3. Ist oben Platz für die ganze Base, endet die Bewegung dort.

### Achtung
- Reicht ein Befehl nicht, bleibst du an der Wand hängen. Dort keine Deckung.
- An der Wand kannst du **nur weiterklettern** und nicht reagieren.

## Ich bin dran | Entdecken | Discover | eye | blau | ≤14 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:11 | KURZ | -

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **14** | **11** |
| 8–32″ | **11** | **8** |
| 32–48″ | **8** | **5** |
| 48–96″ | **5** | **2** |

## Ich bin dran | Nahkampf | CC Attack | cc | orange | ≤13 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:13 | KURZ | -

### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **13** ist ein Treffer.

## Ich bin dran | Hinlegen und Deckung | Prone / Partial Cover | shield | blau | +3 | beim Retten | Ich will mich schützen | - | - | -

Du bekommst **keine Deckung** (No Cover).

### Hinlegen und Aufstehen
- Nur am Anfang oder Ende einer Bewegung.
- Liegend läufst du halb so weit (4″).

## Der Feind handelt | Reagieren | ARO | shoot | rot | 1 | Reaktion, kostet nichts | Der Feind tut etwas. Was darf ich? | - | - | -

| Lage | Was geht |
|---|---|
| Rook **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤12 | PH-Wurf · dann 4″ | Ich will ausweichen | PH:12 | KURZ | -

### So geht's
1. W20 ≤ **12**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **4″** bewegen.

### Meine Zahl ist nur 9, wenn
- der Feind näher als 8″ ist, ich ihn aber **nicht sehe**, oder
- ich einer Schablone ohne Sicht auf den Schützen ausweiche, oder
- die Schablone von einer Mine oder anderen Falle kommt.

## Der Feind handelt | Reset und Warnen | Reset / Look Out! | reset | blau | ≤11 | WIP-Wurf | Hacker oder ein Freund in Gefahr | WIP:11 | KURZ | -

### Reset: W20 ≤ 11
- Gegen Hacker-Angriffe und gelenkte Schüsse. Du bist **hackbar**.
- Damit wirst du auch eine **Markierung** los (Zahl 8) oder ein **Festsetzen** IMM-B (Zahl 8).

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
Zahl = **Stärke der feindlichen Waffe + ARM 0** (oder BTS 3, wenn die Waffe das verlangt).

### Aushalten
| Wunden | Zustand |
|---|---|
| 1 | bewusstlos (Stufe 1) |
| 2 | bewusstlos (Stufe 2) |
| 3 | tot |

Bewusstlos: Nur ein Ingenieur an deiner Base oder eine Sonderregel holt dich zurück.

## Mir passiert etwas | Nervenprobe | Guts Roll | dodge | violett | ≤11 | Guts Roll · WIP | Ich habe den Treffer überstanden | WIP:11 | - | -

### Wann?
Am Ende des Befehls, wenn du retten musstest und noch stehst. Nicht im Nahkampf.

**Courage:** Du darfst ohne Wurf bestehen und stehen bleiben. Sonst WIP-Wurf ≤ **11**.

### Bei Misserfolg: das Erste, was geht
| Wahl | Was du tust |
|---|---|
| 1. | bis 2″ aus der Sicht der Angreifer |
| 2. | sonst bis 2″ in Deckung |
| 3. | sonst hinlegen |

## Der Feind handelt | Rundumsicht | 360º Visor | eye | blau | 360° | Sichtfeld | Sehe ich auch nach hinten? | - | - | -

Du siehst **rundum**, nicht nur nach vorne.

## Der Feind handelt | Störsender | ECM: Hacker | shield | violett | −3 | gegen Hackerangriffe | Es kommen Hackerangriffe | - | - | -

Wer dich mit **Hackerangriffe** angreift, hat **−3**.

## Der Feind handelt | Blendbombe | Bangbomb | dodge | violett | +4 | beim Ausweichen | Hilft mir die Bangbomb? | - | - | -

Beim **Ausweichen** hast du **+4** gegen Angreifer, die du siehst oder die in 8″ sind. Nicht gegen Schablonenwaffen.

## Der Feind handelt | Ausweich-Extra | Dodge | dodge | violett | + | gilt beim Ausweichen | Was kann ich beim Ausweichen extra? | - | - | -

- **+2″:** Nach dem Ausweichen darfst du weiter laufen als sonst (schon eingerechnet).

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Remote Presence
- Bangbomb (+4)
- Courage
- Dodge (+2″)
- No Cover

### Ausrüstung
- Bangbomb (+4)
- ECM: Hacker (-3)
- 360º Visor

### Weitere Waffen
- Adhesive Launcher Rifle
- PARA CC Weapon (-6)
- PARA Mine

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
