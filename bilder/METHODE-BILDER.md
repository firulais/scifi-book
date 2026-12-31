# Methode Bilder — Playable Books Human Sphere

Stand: 2026-12-29. Gilt für Charakterbilder und Stimmungsbilder je Abschnitt.
Arbeitsweise: in Ruhe prüfen, Konzept, dokumentieren, dann erst loslaufen.
Probe zeigen und abnehmen lassen, bevor eine Serie läuft.

## 1. Stil (freigegeben 2026-12-29)

Warm, farbig, lebendig, gezeichnet, mit Stimmung und Geschichte im Bild.
Vorbild: `figur-02`, `figur-19` und die warmen Selin-Bilder
(`bilder/korrektur-selin-warm/`). Die Stilvorgaben vom Abend des 2026-12-29
(Anime klare Linien, Hard-Tech-Zwang, keine Gegenstände von heute) sind
zurückgenommen. Inhaltliche Festlegungen bleiben:

- Selin Yilmaz ist eine Frau. Zhou Wei ist ein Mann.
- Sofia Andrade ist 60, Vivian Cross ist 50, sichtbar in jedem Bild.
- Ithil ist erwachsen, sonst wie bisher.
- Keine Logos, kein lesbarer Text, keine Markenzeichen (auch kein
  Haken am Schuh). Pseudo-Schrift in Holos ist ein Restfehler, kein Ziel.
- Alle Figuren erwachsen, Aliens erwachsen, Dronen als Maschine.
- Lina ab ihrem Tod (Band 4 Akt 3) in keinem Bild mehr lebend,
  nur tot/zugedeckt in §137, danach Halstuch/Kapsel als Gegenstand.

## 2. Generator

- Werkzeug: `media.image_gen` (Bildmodell von Muse). Erzeugen und
  Editieren; beim Editieren und bei Szenen immer die Referenzbilder
  als Eingabe mitgeben, nur die Bilder, die das neue Bild braucht.
- Das Modell sieht nur Prompt + Eingabebilder + Größe, nicht den Chat,
  keine Dateinamen, keine Links. Alles Nötige steht im Prompt:
  Alter, Geschlecht, Kleidung/Zustand, Ort, Handlung, Verbote.
- Größen: Charakterbilder Hochformat ca. 1312×1632 erzeugt,
  Quelle ca. 900 px breit als WebP, Web-Kopie 600×750.
  Abschnittsbilder 1600×760, Web-Kopie 800×380.
- Höchstens 4 Bildaufrufe je Agenten-Antwort. Deshalb parallel:
  ein Subagent je Figur (3 Bilder) bzw. je Bildpaket, nicht einer
  für alles. Kontaktbögen und Zuschnitte mit PIL (Python), nicht
  mit dem Bildmodell.
- Ehrlich: Die `media-generation-*.json` neben den Bildern speichern
  nur Werkzeug, Größe und Medien-Handle, NICHT den Prompt-Text.
  Alte Prompts sind nur als Kurzform in den Registern erhalten
  (`bilder/REGISTER.md`, `bilder/REGISTER-BAND4-PANO-PROBE.md`).
  Ab jetzt: Prompt je Bild ins Register schreiben, sonst ist die
  Methode nicht reproduzierbar.

## 3. Reihenfolge

1. Quelle lesen: ganzen Abschnitt bzw. ganzen Charakterbuch-Eintrag,
   nicht nur die Überschrift. Zustand der Figur zu diesem Zeitpunkt
   feststellen (Kleidung/Rüstung, lebend/tot, Alter).
2. Prompt-Profil je Figur: Aussehen, Kleidung/Rüstung, Farben,
   Andenken, Haltung, was nie wechseln darf. Steht im Charakterbuch
   (`**Prompt-Profil:**`) und in `KONZEPT-STIMMUNGSBILDER.md`.
3. Referenzblatt zuerst erzeugen und abnehmen lassen.
   Feste Referenzen je Figur/Zustand: `bilder/REFERENZEN-BAND45.md`.
4. Einsatz- und Freizeitbild bzw. Abschnittsbild mit Referenz als
   Identitätsvorlage erzeugen. Referenz nur für Gesicht/Kleidung/
   Zustand, nie als Bildaufbau übernehmen.
5. Jedes Bild selbst ansehen (nicht nur Dateiexistenz/Hash):
   Ort? Personen, Geschlecht, Alter, Kleidung/Zustand?
   Keine Tote lebend? Passiert, was im Text passiert?
   Ganzer Kopf im Bild, auch nach Zuschnitt? Keine Logos/Text?
   Ein Nein heißt neu erzeugen oder gezielt editieren.
6. Kontaktbogen je Figur/Akt mit Nummern an Rinaldo, Abnahme abwarten.
7. Erst nach Abnahme installieren und hochladen: Web-Kopien in
   `pages-upload/docs/assets/img/`, Upload über GitHub-Webseite in
   Bündeln von höchstens 40 Dateien, Dateizahl gegen Register prüfen.
   Subagenten können nicht hochladen (kein Live-Browser, Connector
   nur UTF-8-Text); Upload macht der Parent-Agent.
8. Register aktualisieren: Abschnitt/Figur, Charaktere, Prompt,
   Datei, Prüfung, Restfehler.

## 4. Prompt-Vorlagen

### 4.1 Charakter-Referenzblatt (Bild 1)

```
Character reference sheet, portrait orientation, warm colorful lively
hand-drawn illustration, mood and story in the picture, style like a
beloved storybook sci-fi illustration. [Figur: Alter, Geschlecht,
Herkunft, Aussehen, Haar, Augen, Narben, Ausdruck]. One large full-body
figure in [Dienstkleidung/Rüstung, Farben], smaller front/side/back
views, detail insets at the bottom ([Andenken, Gesicht, Hände]),
light background. No text, no logo, no brand marks. Adult.
```

### 4.2 Einsatz (Bild 2) und Freizeit (Bild 3)

```
Warm colorful lively hand-drawn illustration, mood and story in the
picture. The same [Figur, Alter/Geschlecht/Aussehen wie Referenz]
from the first image. Scene: [Ort, Tageszeit, Wetter]. [Ein Verb,
ein Moment: was sie tut, mit wem]. Must be visible: [ein Gegenstand].
[Bei Freizeit: civilian clothes, no armour, no weapon.]
No text, no logo, no brand marks. Heads fully in frame.
```

Einsatz und Freizeit müssen sichtbar verschiedene Szenen und Posen
sein, keine Ausschnitte/Varianten desselben Bildes.

### 4.3 Stimmungsbild je Abschnitt (wie Band 1)

Vorher ganzen Abschnitt lesen. Register-Eintrag je Abschnitt:

```
§ … | Ort, Tageszeit, Wetter
Wer: … (Kleidung nach Zustand in diesem Abschnitt)
Tut: ein Verb, ein Moment
Muss sichtbar sein: ein Gegenstand
Darf nicht: Referenzblatt-Aufbau, Mehrfachansichten, Text, Logo
Stil: warm, farbig, lebendig, gezeichnet, 1600×760, Erwachsene
```

Referenzbilder aller gezeigten Figuren mitgeben.

### 4.4 Gezielte Korrektur (Edit)

```
Edit the first image. Change ONLY [eine Sache, genau benannt].
Everything else stays exactly the same: faces, poses, clothes,
layout, colours, style. No text, no logo, no brand marks.
```

Beispiel Selin: nur den Haken von allen Schuhen entfernen.
Danach das ganze Bild erneut ansehen, nicht nur die geänderte Stelle —
Edits verändern gern unbemerkt andere Details.

## 5. Fehler, ehrlich (alle vorgekommen)

- Band 4/5: 1120 Abschnittsbilder behauptet, nur 16 neu generiert,
  Rest Pool-Ausschnitte mit Zoom/Farbton, Auswahl nur über Dateinamen.
  Ergebnis: Referenzblätter als Szene (§3), falsche Szene (§5 ohne
  Hafen/Rui), Schwimmbecken bei Markenabgabe (§182). 280 davon wurden
  hochgeladen, bevor jemand sie angesehen hatte. Lehre: Hash-Verschiedenheit
  ist keine Prüfung. Nur geprüfte Bilder einbinden, Rest ausblenden.
- Selin war auf alten Referenzbildern ein Mann mit Blumenkittel;
  Ursache aller §137-Fehler. Zhou Wei war als Frau gezeichnet.
  Andrade/Vivian wirkten zu jung (60/50 nicht sichtbar), Ithil und
  Lina wirkten wie Kinder. Lehre: Alter/Geschlecht in jeden Prompt,
  Referenzblätter gegen Charakterbuch prüfen, bevor Szenen laufen.
- Markenzeichen: Haken wie Nike am Selin-Schuh, logoartige Abzeichen,
  Pseudo-Schrift in Holos. Lehre: „no brand marks“ in jeden Prompt,
  Schuhe/Abzeichen beim Ansehen gezielt prüfen.
- Maßstab: ORC als Riesen-Mech (§25), DAK-7 als Mech statt
  menschengroßer Remote (§231), Köpfe angeschnitten (§93).
  Lehre: Größe im Prompt benennen („human-sized, ~1.8 m“),
  Maßstab an Tür/Bus/Person prüfen.
- Zustand falsch: Mara in Rüstung statt Zivil (§231), June/Lina
  verwechselt (§182), Halstuch blau-weiß statt bunt, Wappen an der
  Wand, leuchtender Cube-Behälter vor der Bergung (§137),
  Selin mit Stethoskop/Blumenkittel. Lehre: Zustandstabelle je Akt,
  ganzer Abschnitt vor dem Prompt, ein Referenzbild je Figur/Zustand.
- Stilwechsel am Abend (Hard-Tech, keine Gegenstände von heute)
  wurde von Rinaldo zurückgenommen; der warme Stil von vorher war
  richtig. Lehre: Stil nicht eigenmächtig ändern, Probe zeigen.
- Prompts alter Bilder nicht gespeichert (nur Kurzform im Register).
  Lehre: Prompt je Bild ins Register, ab jetzt.

## 6. Laufende Probe (2026-12-29)

- Selin: Haken entfernt, figur-17-1/2/3 und §137 mit warmer Selin neu,
  danach Upload durch Parent.
- Fünf Probefiguren aus Nr. 73–170 im warmen Stil, je
  Referenz/Einsatz/Freizeit, als Stiltest vor einer Massen-Neuerzeugung:
  73 Inês Carvalho (PanO schwer), 78 Orbit (Dronbot),
  79 Sshaelith (Shasvastii), 119 Aino Korhonen (TAG-Pilotin),
  143 Haruka Ishida. Dateien in `bilder/proben-73-170/`,
  vorhandene Bilder werden nicht überschrieben, kein Upload vor Abnahme.

## 7. Maßstab-Korrektur (Rinaldo, 2026-12-29 22:14)

Maßstab sind die ersten Bilder (z. B. Mara + Shasvastii Rücken an
Rücken im Regen am Hafen, Silk-Behälter): Stimmung, Spannung, Wetter
und Licht passend zur Figur, eine Geschichte im Bild. NICHT alles
warm und sonnig — „warm, farbig, lebendig“ ist keine Pauschalformel
für Postkartenlicht. Jedes Bild aus einer konkreten Szene: Ort,
Tageszeit, Wetter, innerer Konflikt, ein Gegenstand. Licht/Wetter
folgen der Figur. Probe: Zhou Wei in
`bilder/korrektur-37-massstab/` (Prompt wörtlich im Register dort).


## 8. Gegenseite Band 2/3 (2026-12-30)
Werkzeug: Bildmodell über Subagenten (max. 4 Bilder je Antwort, daher viele parallele Subagenten je Akt/Bündel), Prompt je Zeile aus REGISTER-GEGENSEITE-BAND2/3.md (Stilzeile wörtlich, Szene aus Manuskript, Erwachsene, keine Schrift/Logos), Ausgabe WebP 1600×768 nach bilder/gegensseite-band{2,3}/abschnitt-NNN.webp. Upload: Haupt-Agent per GitHub-Browser-Upload, max. 40 Dateien je Bündel, ein Commit je Bündel, nie Base64. Stand: Band 2 280/280 generiert, Band 3 247/280, 248–280 offen.

## Wie die Gegenseiten-Prompts entstanden (Muse, 30./31.12.2026)

- **Abschnitt** = ein nummerierter Romanabschnitt (z. B. §248), etwa 250 Wörter, am Ende eine Wahl.
- Je Prompt aus dem Manuskript: Figuren, Ort, Handlung, Wetter/Licht; dazu feste Stilzeile und Referenzbilder.
- **Kein Python-Promptgenerator.** Subagenten lasen je Akt Manuskript und Register, schrieben je Abschnitt
  den Prompt, das Bildwerkzeug erzeugte, danach als WebP benannt und geprüft.
- Register: `bilder/REGISTER-GEGENSEITE-BAND2.md` und `-BAND3.md`.

## Möglichkeit: lokal erzeugen (Idee, noch nicht umgesetzt)

1. **Prompts:** DeepSeek (Kommandozeile/API) bekommt je Abschnitt Manuskripttext, Figuren mit Alter und
   Geschlecht, Fraktion, Ort, feste Stilzeile und Negativregeln und liefert JSON
   mit `prompt`, `seed`, `dateiname`.
2. **Bilder:** Übergabe an den REST-Dienst von Stable Diffusion (AUTOMATIC1111 `/sdapi/v1/txt2img`)
   oder an ComfyUI. Gleiche Figur: Referenzbilder (z. B. IP-Adapter).
3. **Ablage:** WebP in die Bildordner, dann Upload oder `git push` vom PC.

Offen: Grafikkarte und Grafikspeicher (VRAM).
