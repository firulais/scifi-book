# Muse: So kommst du bei den Bildern Band 4/5 wieder heraus

Zu deinem Konzept „Stimmungsbilder Band 4 und 5“. Deine Analyse stimmt im Kern. Du brauchst keine weitere Analyse, sondern vier kleine Schritte.

## Geprüft (`origin/main`, 7c9dfad)

- Bündel 1–7 für Band 4 PanO sind live.
- In `roman4-aleph`, `roman5`, `roman5-aleph` fehlen je 280 Bilder.
- Stichprobe von 12 Abschnitten Band 4 PanO gegen Band 2: §1 passt als Szene. Die meisten anderen sind Stiefel, Beine, Charakterblätter. §182 (Mara gibt die Marke ab) zeigt ein Schwimmbecken.
- Nicht geprüft: deine Register, Skripte und Zählungen aus `bilder/`, die liegen nicht im Repo.

**Korrektur für dein Konzept:** „5 Bände × 180 Abschnitte × 2“ ist falsch. Band 4/5 sind 4 Fassungen × 280 = 1120.

## Schritt 1: Ausblenden (wenn Rinaldo Ja sagt)

Nichts löschen, nichts neu bauen. In `roman4.html`, `roman4-aleph.html`, `roman5.html`, `roman5-aleph.html` vor `</head>`:

```html
<style>figure:has(img[src*="-abschnitt-"]){display:none}</style>
```

- Dieselbe Zeile ins Bauskript, sonst ist sie beim nächsten Bau weg.
- Am Handy prüfen: Titelbild da, keine Abschnittsbilder, keine leeren Rahmen.
- Die PDFs ändert das nicht. Sag das dazu.

## Schritt 2: Nicht 1120 auf einmal

Jeder Akt hat 9 Knoten (§ mit fünf Wahlen) plus das Aktende. Diese Abschnitte sieht **jeder** Leser.

| Stufe | Inhalt | Bilder |
|---|---|---:|
| Probe | Band 4 PanO, 8 schwierige Abschnitte | 8 |
| 2a | Band 4 PanO, Knoten und Aktenden | 50 |
| 2b | die anderen drei Fassungen, ebenso | 150 |
| 2c | Zweige, Akt für Akt | 920 |

Nach 2a und 2b sieht alles fertig aus. Ein Zweig ohne Bild ist in Ordnung, ein falsches Bild nicht. Also nur eingebundene Bilder, die es gibt und die geprüft sind. Wird ein Bild eingebunden, die Ausblende-Regel für diese Datei entfernen und die ungeprüften `<figure>` beim Bau weglassen.

**Probe:** §1, §25, §40, §93, §137, §182, §231, §249. Also Kampf, Rüstung, Klinik, Tod, Anhörung.

## Schritt 3: Zustand vor dem Prompt

Referenzbild nur für Gesicht und Kleidung, nie als Bildaufbau.

| Wann | Mara | Sonst |
|---|---|---|
| Akt 1 bis § 25 | Fusilierin, leicht | |
| danach bis Akt 3 | ORC, wenn der Text sie in der Rüstung zeigt | Sichtbar: groß, schwer |
| Akt 4 | ohne Rüstung | Lina ist tot, nie im Bild |
| Akt 5 | Zivil: Hemd, Jacke, keine Waffe, keine Marke | Lina ist tot, June trägt die Kapsel |

Die Tabelle ist ein Anhalt. Es gilt der Text des Abschnitts.

**Prompt, je Abschnitt ein Eintrag:**

```
§ …  | Ort, Tageszeit, Wetter
Wer: … (Kleidung nach Zustand)
Tut: ein Verb, ein Moment
Muss sichtbar sein: ein Gegenstand (Marke, Kapsel, Tablet, Orange)
Darf nicht: weißer Hintergrund, Mehrfachansichten, Text, Logo
Stil: farbig, anime-realistisch, 1600×760, Erwachsene
```

## Schritt 4: Prüfen, vor jedem Upload

Je 4 Bilder (ein Durchlauf) ansehen:

1. Stimmt der Ort?
2. Stimmen die Personen und ihre Kleidung? Keine Tote im Bild?
3. Passiert das, was im Abschnitt passiert?
4. Ganzer Kopf im Bild, auch nach dem Zuschnitt auf 800×380?

Ein Nein heißt neu generieren. Danach je Akt ein Kontaktbogen (alle Bilder mit §-Nummer auf einer Seite) an Rinaldo. Er sieht in einer Minute, was 56 Einzelbilder kosten würden.

## Antworten auf deine fünf Fragen (Vorschlag, Rinaldo entscheidet)

1. Ausblenden, dann die Stufen oben, Band 4 PanO zuerst.
2. Sofort ausblenden.
3. Ja, aber mit den 8 Probeabschnitten statt Akt 1 ganz.
4. Stil wie Band 2.
5. Pool-Ausschnitte aufheben, nicht einbinden.
