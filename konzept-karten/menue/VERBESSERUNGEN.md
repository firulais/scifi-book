# Aktionsmenü Mara Voss: gesammelte Verbesserungen (für v3)

Status: gesammelt, noch nicht umgesetzt.

## Von unclesrouge

### R1. Kurze oder lange Aktion kennzeichnen
Ein Schild im Menü und oben auf jeder Aktionsseite, immer mit Wort, nicht nur Farbe.

### R2. Englischen Infinity-Begriff dazuschreiben
Neben dem deutschen Namen, im Menü und in der Seitenüberschrift, z. B. „Laufen · Move“.

### Daten zu R1 und R2 (aus N5 v1)
| Menüpunkt | Englisch | Schild |
|---|---|---|
| Mein Zug | Order | – |
| Laufen | Move | KURZ (Basis) |
| Hindernis | Move / Jump / Climb | je nach Fall |
| Springen | Jump | LANG |
| Klettern | Climb | LANG |
| Vorsichtig bewegen | Cautious Movement | LANG |
| Schießen | BS Attack | KURZ · auch ARO |
| Unterdrückungsfeuer | Suppressive Fire | LANG |
| Entdecken | Discover | KURZ (Basis) · auch ARO |
| Nahkampf | CC Attack | KURZ · auch ARO |
| Hinlegen und Deckung | Prone / Partial Cover | ohne Kosten (Zustand) |
| Reagieren | ARO (Automatic Reaction Order) | – |
| Ausweichen | Dodge | KURZ · auch ARO |
| Reset | Reset | KURZ · auch ARO |
| Kameraden warnen | Look Out! | nur ARO |
| Alarm | Alert! | automatisch |
| Würfeln | Roll / Face to Face Roll | – |
| Getroffen | Saving Roll | – |
| Nervenprobe | Guts Roll | – |
| Lieutenant | Lieutenant / Loss of Lieutenant | – |

### R3. Maße in Inch, wie in Infinity üblich
Nur Inch, keine cm. Gilt auch für die Profi- und Anfängerkarten.

| bisher | neu |
|---|---|
| 5 cm | 2″ |
| 10 cm | 4″ |
| 15 cm | 6″ |
| 20 cm | 8″ |
| 40 cm | 16″ |
| 60 cm | 24″ |
| 80 cm | 32″ |
| 120 cm | 48″ |
| 240 cm | 96″ |

MOV wie im Profil: **4-4** (statt 10-10).

### R4. Kopfblock: links Symbol, rechts Sechseck-Kasten
Gilt für das Menü und auch für die anderen Karten. Die Symbole bleiben überall.

Symbol und Sechseck stehen **oben im blauen Kopfblock**, nicht im farbigen Block darunter.

Aufbau: **[Symbol] · Titel · [Sechseck mit Profilwert]**

Im farbigen Block bleiben große Zahl und Text.

Die Seitennummer fürs Menü rückt klein neben „Ich bin dran“, weil rechts das Sechseck steht.

Das Sechseck sieht aus wie auf Profikarte 1 (Werte in Inch).

| Seite | Sechseck rechts |
|---|---|
| Laufen, Vorsichtig bewegen | MOV 4-4 |
| Schießen, Unterdrückungsfeuer | BS 12 |
| Nahkampf | CC 13 |
| Ausweichen | PH 10 |
| Entdecken, Reset, Nervenprobe | WIP 12 |
| Getroffen | ARM 1 |

Offen: Springen und Klettern haben keinen Profilwert. Vorschlag: Sechseck mit 6″.

### R5. Eine Schieß-Karte pro Schusswaffe, mit Waffenbild
Jede Waffe, mit der geschossen werden kann, bekommt eine eigene Karte mit ihrer Grafik.
Nahkampfwaffen zählen nicht dazu. Kopfblock wie in R4 (Symbol, Sechseck BS 12).

| Karte | Bild (`bilder/spielkarten/`) | Würfel | PS | offen / in Deckung |
|---|---|---|---|---|
| Schießen: Combi Rifle · BS Attack | `waffe-combi-rifle.webp` | 3 | 7 | 0–16″: 15/12 · 16–32″: 9/6 · 32–48″: 6/3 |
| Schießen: Pistole · BS Attack | `waffe-pistole.webp` | 2 | 9 | 0–8″: 15/12 · 8–16″: 12/9 · 16–24″: 6/3 |

Auf jeder Karte stehen nur die Werte dieser Waffe. Im Menü gibt es je Waffe einen Eintrag.

### R6. Profikarten ganz vorne
Aufbau v3: **zuerst die 3 Profikarten**, danach Menü, danach die Detailseiten.
Die Profikarten bekommen dieselben Änderungen (R1–R5: Inch, kurz/lang, englische Begriffe, Symbole).

## Vorschläge von Claude (noch nicht bestätigt)

### C1. Zwei Sorten „kurz“ unterscheiden
Zwei Basis-Aktionen darf man kombinieren (Move + Move), zwei andere kurze nicht (BS Attack + Dodge).
Deshalb: **KURZ+** = Basis (Move, Discover, Idle), **KURZ** = nur zusammen mit KURZ+.

### C2. „Nichts tun · Idle“ ins Menü
Fehlt als eigener Punkt.

### C3. Seitenzahl im Menü neben den Text
Ganz rechts ist sie in der Handy-Ansicht leicht außerhalb des Bildschirms.
