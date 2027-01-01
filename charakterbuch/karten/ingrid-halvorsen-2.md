# Ingrid Halvorsen: Spielkarten

Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.

@Kopf
Name: Ingrid Halvorsen
Nr: 109
Listen: Band 2 Mission 1 Kestrel 300; Band 2 Mission 3 Kestrel 300
Unterzeile: Kestrel Colonial Force · Redeye Close Air Support Squad
Ausweis: ingrid-halvorsen-ausweis
Rolle: Redeye-Soldatin | Ingrid dient in der Redeye-Gruppe.
Rolle: Feuerdeckung | Spitfire und Chain-colt decken den Zug. | shield
Rolle: Befehl | Deiner geht in den Team-Topf.
Wert: MOV | 8-2 | Inch
Wert: BS | 14 | Schuss
Wert: PH | 13 | Körper
Wert: WIP | 13 | Kopf
Wert: ARM | 6 | Panzer
Klein: CC -1 · BTS 6 · STR 2 · S 7 · 42 Pkt · 1,5 SWC
Waffe: - | Spitfire · 4 Würfel | g 1 14 0–8″ ; g 1 17 8–24″ ; y 1 11 24–32″ ; o 1 8 32–48″ ; x 1 ✕ weiter
Waffe: - | Grenade Launcher (Continous Damage) · 1 Würfel | g 1 14 0–24″ ; y 1 11 24–32″ ; o 1 8 32–48″ ; x 1 ✕ weiter
Fuß: Ziel in Deckung: jede Zahl −3 · Ziel rettet: Spitfire ≤ 6 + ARM · Grenade Launcher ≤ 7 + ARM

@Zug
Titel: Dein Zug
Unterzeile: Ingrid Halvorsen · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 8″ | 2 × Move: 8″ + 2″ | MOV 8-2
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | Spitfire | BS Attack | rot | ≤17 | 8–24″ · 4 Würfel | BS 14 | -
Kachel: shoot | Grenade Launcher | BS Attack | rot | ≤14 | 0–24″ · 1 Würfel | BS 14 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤-1 | nur Base an Base | CC -1
Kachel: dodge | Ausweichen | Dodge | violett | ≤13 | dann 2″ weg | PH 13
Kachel: jump | Springen | Jump | grün | 10″ | auch mit Schuss | MOV 8-2
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Lang: climb | Klettern | Climb | grün | 10″ | Wände hoch
Lang: supp | Sperrfeuer | Suppressive Fire | rot | 3 W | bis 24″
Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset

@Reaktion
Titel: Reaktion!
Unterzeile: Feind handelt · du wählst 1 · kostet nichts
Schritte: Siehst du ihn? ; Wähle 1 ; Würfeln
Kachel: idle | Nichts | Idle | grau | — | nicht auffallen | -
Kachel: dodge | Ausweichen | Dodge | violett | ≤13 | dann 2″ weg | PH 13
Kachel: shoot | Spitfire | BS Attack | rot | ≤17 | 8–24″ · 1 Würfel | BS 14 | -
Kachel: shoot | Grenade Launcher | BS Attack | rot | ≤14 | 0–24″ · 1 Würfel | BS 14 | -
Kachel: cc | Nahkampf | CC Attack | orange | ≤-1 | nur Base an Base | CC -1
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Kachel: shield | Getroffen | Saving Roll | blau | ≤13 | gegen Gewehr | ARM 6
Band: Nicht vergessen
Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen oder 1 lange | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Ingrid Halvorsen.
2. Sag die **1. Aktion** an. Bei Bewegung: Figur ans Ziel stellen.
3. Der Gegner sagt seine **Reaktion (ARO)** an.
4. Sag die **2. Aktion** an.
5. Jetzt erst messen, würfeln, Wirkung anwenden.

### Was ich kombinieren darf
| 1. Aktion | 2. Aktion |
|---|---|
| Bewegen, Entdecken, Nichts | Bewegen, Entdecken, Nichts |
| Bewegen, Entdecken, Nichts | Schießen, Nahkampf, Ausweichen, Reset |
| **oder 1 lange Aktion** | Klettern, Unterdrückungsfeuer |

## Ich bin dran | Laufen | Move | move | grün | 8″ | kurz · kein Wurf | Ich will wohin | MOV:8-2 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell Ingrid Halvorsen ans Ziel.

| Ich sage | Ich komme |
|---|---|
| 1 × Bewegen | bis 8″ |
| 2 × Bewegen | bis 8″ + 2″ |

In passendem Gelände (Terrain) ist dein erster Wert **1″ größer**.

## Ich bin dran | Hindernis | Move / Jump / Climb | jump | grün | ? | erst die Höhe prüfen | Da ist etwas im Weg | - | - | -

| Was ist da? | Was ich tue | Wie weit |
|---|---|---|
| **Niedrig:** nicht höher als deine Silhouette (S 7) | **Bewegen** | 8″ |
| **Höher**, oder eine Lücke | **Springen** | 10″ |
| **Senkrechte Wand** | **Klettern** | 10″ |

## Ich bin dran | Springen | Jump | jump | grün | 10″ | kurz · auch mit Schuss | Ich will springen | - | KURZ | -

### So geht's
1. „Springen“ ansagen.
2. Miss höchstens **10″**: weit, hinauf, hinunter oder im Bogen.
3. Am Ziel muss die ganze Base Platz haben.

### Achtung
- Passt die Weite nicht: Ingrid Halvorsen bleibt stehen.
- Keine Deckung während dieses Befehls.

**Super-Jump:** Kurz darfst du dabei auch schießen. Als lange Aktion springst du bis **12″**.

## Ich bin dran | Klettern | Climb | climb | grün | 10″ | lang · kein Wurf | Ich will hinauf oder hinunter | - | LANG | -

### So geht's
1. Deine Base **berührt** die Wand schon.
2. Miss die Höhe, bis **10″**.
3. Ist oben Platz für die ganze Base, endet die Bewegung dort.

### Achtung
- Reicht ein Befehl nicht, bleibst du an der Wand hängen. Dort keine Deckung.
- An der Wand kannst du **nur weiterklettern** und nicht reagieren.

## Ich bin dran | Schießen: Spitfire | BS Attack | shoot | rot | ≤17 | 4 Würfel | Ich will mit Spitfire schießen | BS:14 | KURZ | -

### Darf ich?
- Ingrid Halvorsen **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **14** | 11 |
| 8–24″ | **17** | 14 |
| 24–32″ | **11** | 8 |
| 32–48″ | **8** | 5 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 6 + ARM**, in Deckung +3.

## Ich bin dran | Schießen: Grenade Launcher | BS Attack | shoot | rot | ≤14 | 1 Würfel | Ich will mit Grenade Launcher schießen | BS:14 | KURZ | -

### Darf ich?
- Ingrid Halvorsen **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–24″ | **14** | 11 |
| 24–32″ | **11** | 8 |
| 32–48″ | **8** | 5 |

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **≤ 7 + ARM**, in Deckung +3.

## Ich bin dran | Unterdrückungsfeuer | Suppressive Fire | supp | rot | ≤14 | lang · dann 3 Würfel | Ich will einen Weg sperren | BS:14 | LANG | -

### So geht's
1. „Unterdrückungsfeuer“ mit **Spitfire** ansagen. Kein Wurf.
2. Marker neben Ingrid Halvorsen legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| bis 16″ | **14** | 11 |
| 16–24″ | **11** | 8 |

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst Ingrid Halvorsen wieder einen Befehl oder reagierst anders.
- Nervenprobe misslungen, Nahkampf, bewusstlos oder kein Lieutenant mehr.

## Ich bin dran | Entdecken | Discover | eye | blau | ≤16 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:13 | KURZ | -

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **16** | **13** |
| 8–32″ | **13** | **10** |
| 32–48″ | **10** | **7** |
| 48–96″ | **7** | **4** |

## Ich bin dran | Nahkampf | CC Attack | cc | orange | ≤-1 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:-1 | KURZ | -

### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **-1** ist ein Treffer.

## Ich bin dran | Sensor | Sensor | eye | blau | ≤19 | kurz · WIP +6 | Versteckt sich jemand in der Nähe? | WIP:13 | KURZ | -

W20 ≤ **19** deckt alle getarnten und versteckten Feinde bis **8″** auf. Du musst sie nicht sehen.

## Der Feind handelt | Reagieren | ARO | shoot | rot | 1 | Reaktion, kostet nichts | Der Feind tut etwas. Was darf ich? | - | - | -

| Lage | Was geht |
|---|---|
| Ingrid Halvorsen **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤13 | PH-Wurf · dann 2″ | Ich will ausweichen | PH:13 | KURZ | -

### So geht's
1. W20 ≤ **13**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **2″** bewegen.

### Meine Zahl ist nur 10, wenn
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
Zahl = **Stärke der feindlichen Waffe + ARM 6** (oder BTS 6, wenn die Waffe das verlangt).

### Aushalten
| Wunden | Zustand |
|---|---|
| 2 | bewusstlos (Stufe 1) |
| 3 | bewusstlos (Stufe 2) |
| 4 | tot |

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

## Ich bin dran | GizmoKit | GizmoKit | shield | grün | PH | kurz · PH-Wurf des Ziels | Ich repariere einen Remote | - | KURZ | -

Ziel: eigene Figur mit **STR**.
- **Berühren:** kein Wurf von dir.
- **Aus der Ferne:** Schuss mit BS 14 und den üblichen Abzügen.

Dann würfelt das Ziel auf sein PH (hier **14**). Erfolg: eine Wunde weg. Misserfolg: **eine Wunde mehr**.

## Der Feind handelt | Tarnanzug | Mimetism | eye | grün | −6 | für den Schützen | Wie schwer bin ich zu treffen? | - | - | -

Wer auf dich schießt oder dich entdecken will, hat **−6**. Im Nahkampf hilft das nicht.

## Der Feind handelt | Ausweich-Extra | Dodge | dodge | violett | + | gilt beim Ausweichen | Was kann ich beim Ausweichen extra? | - | - | -

- **−3:** Dein Gegner hat −3 im Vergleich.

## Ich bin dran | Flieger | Aerial | jump | grün | ✓ | immer schwebend | Was heißt Fliegen für mich? | - | - | -

- Du kannst nicht liegen und nicht vorsichtig bewegen.
- Niemand kann dich Base an Base binden, solange du wach bist.
- Heilen geht dann nur mit GizmoKit aus der Ferne.

## Mir passiert etwas | Technik-Neustart | Tech-recovery | reset | grün | ≤13 | PH-Wurf | Ein GizmoKit trifft mich | - | - | -

Trifft dich ein eigenes GizmoKit, würfle W20 ≤ **13**: Erfolg löscht Markierung, Festsetzen und Abschneiden. Nicht gegen Bewusstlosigkeit.

## Mir passiert etwas | Was kann ich noch? | Skills | idle | blau | + | steht so in der Army | Habe ich Besonderes? | - | - | -

### Fähigkeiten
- Aerial
- Courage
- Dodge (-3)
- Gizmokit (PH=14)
- Mimetism (-6)
- Remote Presence
- Super-Jump (Jet Propulsion)
- Terrain (Total)
- No Cover
- Tech-recovery
- Sensor

Zu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.
