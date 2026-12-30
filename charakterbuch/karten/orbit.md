# Orbit: Spielkarten

Einzige Quelle der Karten. Format wie bei Mara Voss.

@Kopf
Name: Orbit
Unterzeile: PanOceania · 'Clipper' Dronbot
Ausweis: orbit-ausweis
Rolle: Der Wachhund | Stellung beziehen, weit schießen.
Rolle: Große Mauer! | S 3, ARM 0: nie offen stehen. | shield
Rolle: ★ Drohne | Wird repariert, nicht geheilt.
Wert: MOV | 6-4 | Inch
Wert: BS | 12 | Schuss
Wert: PH | 10 | Körper
Wert: WIP | 13 | Sensor
Wert: ARM | 0 | Panzer
Klein: CC 13 · BTS 3 · STR 1 · S 3 · 19 Pkt · 1,5 SWC
Waffe: waffe-missile-launcher | Missile Launcher · 1 Würfel | o 1 9 0–8″ ; y 2 12 8–24″ ; g 2 15 24–40″ ; o 3 9 40–96″
Fuß: Ziel in Deckung: jede Zahl −3 · Rakete: AP, 3 Rettungswürfe je Treffer

@Zug
Titel: Dein Zug
Unterzeile: Orbit · 2 kurze oder 1 lange Aktion
Kachel: move | Bewegen | Move | grün | 6″ | 2 × Move: 6″ + 4″ | MOV 6-4
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: shoot | Rakete | BS Attack | rot | ≤15 | 24–40″ · 1 Würfel | BS 12 | waffe-missile-launcher
Kachel: cc | PARA | CC Attack | orange | ≤13 | hält fest | CC 13
Kachel: dodge | Ausweichen | Dodge | violett | ≤10 | dann 2″ weg | PH 10
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Fuß: Drohne: kein Springen, kein Klettern, kein Sperrfeuer

@Reaktion
Titel: Reaktion!
Unterzeile: Feind handelt · du wählst 1 · kostet nichts
Schritte: Sieht Orbit ihn? ; Wähle 1 ; Würfeln
Kachel: idle | Nichts | Idle | grau | — | Stellung halten | -
Kachel: dodge | Ausweichen | Dodge | violett | ≤10 | dann 2″ weg | PH 10
Kachel: shoot | Rakete | BS Attack | rot | ≤15 | 24–40″ · 1 Würfel | BS 12 | waffe-missile-launcher
Kachel: cc | PARA | CC Attack | orange | ≤13 | hält fest | CC 13
Kachel: eye | Entdecken | Discover | blau | ≤16 | bis 8″ | WIP 13
Kachel: reset | Reset | Reset | blau | ≤13 | gegen Hacker | WIP 13
Band: Orbit fällt?
Warnung: Ein guter Treffer schaltet Orbit ab (STR 1). Ein Ingenieur kann reparieren.

## Ich bin dran | So läuft mein Zug | Order | idle | blau | 2 | kurze Aktionen | Wie funktioniert mein Zug? | - | - | -

### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere Orbit.
2. Sag die **1. Aktion** an. Bei Bewegung: stell Orbit ans Ziel.
3. Der Gegner sagt seine **Reaktion (ARO)** an.
4. Sag die **2. Aktion** an.
5. Jetzt erst messen, würfeln, Wirkung anwenden.

Beide Aktionen passieren **gleichzeitig**. Beispiel: Du darfst an jedem Punkt deines Laufwegs schießen.

### Was ich kombinieren darf
| 1. Aktion | 2. Aktion |
|---|---|
| Bewegen, Entdecken, Nichts | Bewegen, Entdecken, Nichts |
| Bewegen, Entdecken, Nichts | Schießen, Nahkampf, Ausweichen, Reset |
| — | nicht für Drohnen |

### Wie viele Befehle habe ich?
- Jede reguläre Figur legt pro Zug 1 Befehl in den gemeinsamen Topf. Du darfst Orbit mehrmals daraus aktivieren.

## Ich bin dran | Laufen | Move | move | grün | 6″ | kurz · kein Wurf | Ich will wohin | MOV:6-4 | KURZ | -

### So geht's
1. Miss den **ganzen Weg**, auch um Ecken und Umwege.
2. Miss immer mit derselben Stelle der Base.
3. Stell Orbit ans Ziel. Sie darf in jede Richtung schauen.

| Ich sage | Ich komme |
|---|---|
| 1 × Bewegen | bis 6″ |
| 2 × Bewegen | bis 6″ + 4″ |
| 1 × Bewegen, liegend | bis 3″ |

Du musst die Weite nicht ausnutzen.

### Was dabei gilt
- Während des Laufens sieht Orbit rundum (360°).
- Sie darf durch eigene Figuren laufen, aber nicht auf ihnen stehen bleiben.
- Berührt ihre Base einen Feind, endet die Bewegung: Nahkampf.
- Zwischen Feind und Wand passt sie nur durch, wenn die Lücke breiter als ihre Base ist.
- Untergrund: mindestens halb so breit wie die Base. Am Ende muss die ganze Base Platz haben.
- Treppen und Leitern: ganz normal laufen, entlang der Schräge messen.
- Fallen ist nicht erlaubt. Geht der Weg nicht, tut Orbit nichts.

### Der Feind darf
Reagieren, sobald er Orbit sieht oder sie näher als 8″ ist. Er darf irgendeinen Punkt deines Weges wählen.

## Ich bin dran | Schießen: Missile Launcher | BS Attack | shoot | rot | ≤15 | 1 Würfel, beste Weite 24–40″ | Ich will mit der Rakete schießen | BS:12 | KURZ | waffe-missile-launcher

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
| 0–8″ | **9** | 6 |
| 8–24″ | **12** | 9 |
| 24–40″ | **15** | 12 |
| 40–96″ | **9** | 6 |

### Nach dem Treffer
- Je Treffer **3 Rettungswürfe**: W20 ≤ **6 + halbes ARM**, in Deckung +3.
- Zerstört auch Objekte.

## Ich bin dran | Entdecken | Discover | eye | blau | ≤16 | kurz · WIP-Wurf | Da ist ein getarnter Marker | WIP:13 | KURZ | -

### Darf ich?
Orbit sieht den Marker.

| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **16** | **13** |
| 8–32″ | **13** | **10** |
| 32–48″ | **10** | **7** |
| 48–96″ | **7** | **4** |

Besondere Tarnung des Ziels (Mimetism) zieht zusätzlich ab.

### Ergebnis
- Erfolg: Marker weg, Figur hinstellen.
- Misserfolg: Orbit darf **denselben** Marker erst im nächsten Zug wieder probieren.

### Kniff
**Entdecken + Schießen** in einem Befehl: Gelingt das Entdecken, zählt auch der Schuss.

## Ich bin dran | Nahkampf: PARA | CC Attack | cc | orange | ≤13 | kurz · 1 Würfel | Ich stehe direkt am Feind | CC:13 | KURZ | -

### So geht's
1. W20 ≤ **13** ist ein Treffer.
2. Das Ziel rettet mit **PH −6**, sonst ist es bewegungsunfähig.

Nicht tödlich: Der Feind wird festgehalten.

## Ich bin dran | Hinlegen und Deckung | Prone / Partial Cover | shield | blau | −3 | für den Schützen | Ich will mich schützen | - | - | -

### Deckung
Orbits Base berührt Gelände, das sie **teilweise** verdeckt:
- Der Schütze hat **−3**.
- Du rettest mit **+3**.

Ganz verdeckt: Man kann nicht auf dich schießen.
Schablonenwaffen: kein +3 beim Retten.

### Hinlegen und Aufstehen
- Kostet nichts, aber nur **am Anfang oder Ende** einer Bewegung.
- Liegend läufst du halb so weit (2″).
- Liegen macht die Figur flach. Es ist **allein** noch keine Deckung.

## Der Feind handelt | Reagieren | ARO | shoot | rot | 1 | Reaktion, kostet nichts | Der Feind tut etwas. Was darf ich? | - | - | -

### Darf ich reagieren?
| Lage | Was geht |
|---|---|
| Orbit **sieht** ihn | alles unten |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff auf dich) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.

### Meine Wahl
| Reaktion | Meine Zahl | Wann gut |
|---|---|---|
| Zurückschießen (**1 Würfel**) | Tabelle „Schießen“ | Er ist nah und offen |
| Ausweichen | **10** | Meine Schusszahl ist klein |
| Nahkampf | **13** | Bases berühren sich |
| Entdecken | Tabelle „Entdecken“ | Er ist ein Marker |
| Reset | **12** | Hacker oder Zielmarkierung |
| Kameraden warnen | **7** | Er schleicht sich an einen Freund heran |
| Nichts | kein Wurf | Ich will nicht auffallen |

## Der Feind handelt | Ausweichen | Dodge | dodge | violett | ≤10 | PH-Wurf · dann 2″ | Ich will ausweichen | PH:10 | KURZ | -

### So geht's
1. W20 ≤ **10**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **2″** bewegen.

Auch im eigenen Zug als 2. Aktion möglich.

### Meine Zahl ist nur 7, wenn
- der Feind näher als 8″ ist, ich ihn aber **nicht sehe**, oder
- ich eine Schablone ohne Sicht auf den Schützen ausweiche, oder
- die Schablone von einer Mine oder anderen Falle kommt.

## Der Feind handelt | Reset und Warnen | Reset / Look Out! | reset | blau | ≤13 | WIP-Wurf | Hacker oder ein Freund in Gefahr | WIP:13 | KURZ | -

### Reset: W20 ≤ 13
- Gegen Hacker-Angriffe und gelenkte Schüsse.
- Orbit ist eine Drohne und hackbar.

### Kameraden warnen (Look Out!)
- Orbit sieht den Feind.
- Deine anderen Figuren dürfen sich zu ihm drehen.
- Dafür würfeln sie Ausweichen mit **PH −3** (Orbit selbst: 7).

### Automatisch: Alarm
Wird jemand im Umkreis von 8″ angegriffen und Orbit hatte in diesem Befehl keine Aktion oder Reaktion, darf sie sich am Ende umdrehen. Kein Wurf.

## Mir passiert etwas | Würfeln | Roll / Face to Face | idle | blau | W20 | gleich oder kleiner gewinnt | Wie wird gewürfelt? | - | - | -

### Normaler Wurf
Niemand hält dagegen: **gleich oder kleiner** als deine Zahl = Erfolg.

### Vergleichswurf
Beide handeln gegeneinander:
1. Beide würfeln.
2. Fehlwürfe wegräumen.
3. Der höhere Erfolg streicht den niedrigeren. Gleich hoch: beide weg.
4. Was vom Angreifer übrig bleibt, trifft.

### Kritisch
Genau deine Zahl: schlägt jeden normalen Wurf. Haben beide einen Kritischen, scheitern beide.
