# Ana Beatriz Sousa: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Ana Beatriz Sousa
Nr: 98
Listen: Band 1 Mission 4 PanO 150; Band 1 Mission 4 PanO 300
Unterzeile: PanOceania · Nøkken, Special Intervention And Recon Team
Ausweis: ana-beatriz-sousa-ausweis
Rolle: Kleine Späherin | Ana ist eine leise Nøkken-Späherin.
Rolle: Minen und Nähe | Setze Schockminen und kurze Distanz ein. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 4-4 | Inch
Wert: BS | 12 | Schuss
Wert: PH | 10 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 2 | Panzer
Klein: CC 13 · BTS 3 · VITA 1 · S 2 · 24 Pkt · 0,5 SWC
Waffe: waffe-combi-rifle | Combi Rifle · 3 Würfel | g 1 15 0–16″ ; y 1 9 16–32″ ; o 1 6 32–48″ ; x 1 ✕ weiter
Waffe: - | Light Shotgun · 2 Würfel | g 1 18 0–8″ ; y 1 12 8–16″ ; y 1 9 16–24″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Combi Rifle ≤ 7 + ARM · Light Shotgun ≤ 7 + ARM

@Zug
Titel: Dein Zug
Unterzeile: Ana Beatriz Sousa · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 4″ | 2 × Move: 4″ + 4″ | MOV 4-4
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | Combi Rifle | BS Attack | rot | ≤15 | 0–16″ · 3 Würfel | BS 12 | waffe-combi-rifle
Kachel: shoot | Light Shotgun | BS Attack | rot | ≤18 | 0–8″ · 2 Würfel | BS 12 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤13 | nur Base an Base | CC 13
Kachel: dodge | Ausweichen | Dodge | violett | ≤10 | dann 2″ weg | PH 10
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
Kachel: dodge | Ausweichen | Dodge | violett | ≤10 | dann 2″ weg | PH 10
Kachel: shoot | Combi Rifle | BS Attack | rot | ≤15 | 0–16″ · 1 Würfel | BS 12 | waffe-combi-rifle
Kachel: shoot | Light Shotgun | BS Attack | rot | ≤18 | 0–8″ · 1 Würfel | BS 12 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤13 | nur Base an Base | CC 13
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤9 | gegen Gewehr, Deckung 12 | ARM 2
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Ana Beatriz Sousa.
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
3. Stell Ana Beatriz Sousa ans Ziel.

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
- Passt die Weite nicht: Ana Beatriz Sousa bleibt stehen.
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

## Ich bin dran | Schießen: Combi Rifle | BS Attack | shoot | rot | ≤15 | 3 Würfel | Ich will mit Combi Rifle schießen | BS:12 | KURZ | waffe-combi-rifle

### Darf ich?
- Ana Beatriz Sousa **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–16″ | **15** | 12 |
| 16–32″ | **9** | 6 |
| 32–48″ | **6** | 3 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 7 + ARM**, in Deckung +3.

## Ich bin dran | Schießen: Light Shotgun | BS Attack | shoot | rot | ≤18 | 2 Würfel | Ich will mit Light Shotgun schießen | BS:12 | KURZ | -

### Darf ich?
- Ana Beatriz Sousa **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **18** | 15 |
| 8–16″ | **12** | 9 |
| 16–24″ | **9** | 6 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 7 + ARM**, in Deckung +3.

## Ich bin dran | Unterdrückungsfeuer | Suppressive Fire | supp | rot | ≤12 | lang · dann 3 Würfel | Ich will einen Weg sperren | BS:12 | LANG | -

### So geht's
1. „Unterdrückungsfeuer“ mit **Combi Rifle** ansagen. Kein Wurf.
2. Marker neben Ana Beatriz Sousa legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| bis 16″ | **12** | 9 |
| 16–24″ | **9** | 6 |

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst Ana Beatriz Sousa wieder einen Befehl oder reagierst anders.
- Nervenprobe misslungen, Nahkampf, bewusstlos oder kein Lieutenant mehr.

## Ich bin dran | Entdecken | Discover | eye | blau | ≤16 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:13 | KURZ | -

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **16** | **13** |
| 8–32″ | **13** | **10** |
| 32–48″ | **10** | **7** |
| 48–96″ | **7** | **4** |

## Ich bin dran | Nahkampf | CC Attack | cc | orange | ≤13 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:13 | KURZ | -

### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **13** ist ein Treffer.
3. Das Ziel rettet: W20 **≤ 8 + ARM** (CC Weapon).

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
| Ana Beatriz Sousa **sieht** ihn | alles auf der Reaktionskarte |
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

## Mir passiert etwas | Getroffen | Saving Roll | shield | rot | ≤9 | Rettungswurf gegen ein Gewehr | Ich werde getroffen | ARM:2 | - | -

### Retten: 1 W20 je Treffer
Zahl = **Stärke der feindlichen Waffe + ARM 2** (oder BTS 3, wenn die Waffe das verlangt). In Deckung +3.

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

## Ich bin dran | Vorgeschoben starten | Forward Deployment | move | grün | +8″ | über die Aufstellzone hinaus | Wie weit vorne darf ich starten? | - | - | -

Du darfst **+8″** weiter vorne aufgestellt werden als deine Aufstellzone. Nicht Base an Base mit Feinden oder Missionszielen.

## Ich bin dran | Minen legen | Minelayer | shield | grün | ✓ | beim Aufstellen | Lege ich vorab eine Mine? | - | - | -

Beim Aufstellen darfst du eine Mine oder ein anderes Gerät in deine Kontrollzone (8″) legen. Im Auslösebereich darf kein Feind sein. Es zählt von deinem Vorrat ab.

## Der Feind handelt | Tarnanzug | Mimetism | eye | grün | −6 | für den Schützen | Wie schwer bin ich zu treffen? | - | - | -

Wer auf dich schießt oder dich entdecken will, hat **−6**. Im Nahkampf hilft das nicht.

## Der Feind handelt | Blendbombe | Bangbomb | dodge | violett | +4 | beim Ausweichen | Hilft mir die Bangbomb? | - | - | -

Beim **Ausweichen** hast du **+4** gegen Angreifer, die du siehst oder die in 8″ sind. Nicht gegen Schablonenwaffen.

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Forward Deployment (+8″)
- Mimetism (-6)
- Terrain (Total)
- Minelayer

### Ausrüstung
- Bangbomb (+4)

### Weitere Waffen
- Shock Mine
- Pistol
- CC Weapon

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
