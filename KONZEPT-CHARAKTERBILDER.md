# Konzept Charakterbilder — Playable Books Human Sphere

Stand: 2026-12-31. Anlass: unclesrouge fragte ausführlich, woher die
Referenzbilder je Figur kamen, woher jede Komponente kam und wie es
wirklich/tatsächlich gemacht wurde. Dieses Konzept speichert alles:
Herkunft, tatsächliches Verfahren, Prompt-Vorlagen, Prüfung, Fehler,
Korrekturen, ehrliche Lücken und die Regeln für Wiederholung
(lokal mit DeepSeek CLI + Stable Diffusion oder Civitai, siehe
`KONZEPT-BILDER-LOKAL-DEEPSEEK-SD.md`).

Quellen dieses Konzepts (vor Wiederverwendung Original lesen):
`bilder/METHODE-BILDER.md`, `bilder/PROMPT-PROFILE.md`,
`bilder/REFERENZEN-BAND45.md`, `KONZEPT-STIMMUNGSBILDER.md`,
`charakterbuch/CHARAKTERBUCH.md`.

Abgrenzung: Charakterbilder sind Referenzblatt, Einsatzbild und
Freizeitbild je Figur. Stimmungsbilder je Abschnitt sind etwas
anderes (Szene aus dem Manuskriptabschnitt), nutzen aber die
Charakter-Referenzbilder als Eingabe.

## 1. Woher jede Komponente kam — ausführlich

### 1.1 Identität der Figur: aus unserem eigenen Text, nicht aus einem Bild
Name, Alter, Geschlecht, Herkunft und Rolle kamen aus Manuskript und
Charakterbuch (`charakterbuch/CHARAKTERBUCH.md`, dort 202
„Prompt-Profil“-Zeilen, Stand der Zählung 2026-12-31). Beispiele:
Mara Voss „34, PanOceania lieutenant, dark braid, tired intelligent
eyes“; Denis Adeyemi „41, dark skin, short grey hair“; Lina Park
„19, East Asian, short black bob“. Diese Angaben wurden beim
Schreiben der Figuren erfunden bzw. aus dem Roman übernommen.
Es gab kein Foto und kein offizielles Artwork als Vorlage für ein
Gesicht. Kein Gesicht stammt von einer realen Person.

### 1.2 Aussehen im Detail: Prompt-Profil, von Muse formuliert
Je Figur ein englisches Prompt-Profil in `bilder/PROMPT-PROFILE.md`
(Stand 2026-12-28) und als `**Prompt-Profil:**` im Charakterbuch:
Haar, Augen, Haut, Narben, Ausdruck, Haltung, „was nie wechseln
darf“. Beispiele: Mara „father's service badge, raincoat, calm sad
determined, never sexualized“; Denis „holographic forearm
interface, child's drawing on helmet, warm tired hacker“; Sshae
„dark green-grey skin, large dark eyes, organic green bone-white
armor, seed vial, dignified grieving dangerous“. Andenken und
Gegenstände (Dienstmarke des Vaters, Kinderzeichnung am Helm,
Samenphiole, Foto der Freundin im Helm, Liste der Namen in der
Tasche) stammen aus der Romanhandlung, nicht aus Bildern.

### 1.3 Kleidung, Rüstung, Fraktionsfarben: Fraktion + Rolle
PanOceania blau-weiß mit Rot, Shasvastii grün/knochenweiß
organisch, ALEPH SSS weiß-türkis, Yu Jing rot-schwarz, Nomads
orange-grau, O-12 grau-diplomatisch, Haqqislam weiß-grün medizinisch.
Das ist Allgemeinwissen über die Fraktionen plus unsere
Festlegungen, nicht von einer Buchseite abgezeichnet. Regel im
Konzept von Anfang an: „Eigene Figuren, keine offiziellen
Artworks/Logos kopieren.“ Die Regel „Buchvorlage für Rüstung/Ort,
Referenzblatt nur für Person“ kam erst am 2026-12-29 für neue
Bilder dazu; die ersten Referenzblätter entstanden ohne
Buchvorlage. Wo später Buchvorlagen benutzt werden: Zweck je
Vorlage sagen (Blatt = Person, Buch = Welt/Ausrüstung), nichts
nachmalen, keine offiziellen Figuren/Logos/Schrift, Buchseiten nie
ins Git, nur Buch/Seite notieren; fehlt ein Buch, unclesrouge fragen.

### 1.4 Stil: feste Vorgabe, zweimal geändert
Zuerst (2026-12-28): „farbige Anime-Sci-Fi-Illustration, saubere
Linien, satte Fraktionsfarben, tropisches Acontecimento, kein Text,
keine Logos“. Am Abend 2026-12-29 kamen Stilvorgaben dazu (Anime
klare Linien, Hard-Tech-Zwang, keine Gegenstände von heute);
unclesrouge nahm sie zurück: „Vergiss meine Stilvorgaben von heute
Abend. Dein Stil von vorher war richtig: warm, farbig, lebendig,
gezeichnet, mit Stimmung und Geschichte im Bild. Vorbild sind die
bisherigen Bilder, z. B. figur-02 und figur-19.“ Danach: „Das ist
es. Die sind richtig schön, und Geschlecht und Alter passen bei
allen fünf. Nimm sie.“ Maßstab-Korrektur 2026-12-29 22:14: Stimmung,
Spannung, Wetter und Licht passend zur Figur, eine Geschichte im
Bild; nicht alles warm und sonnig (Vorbild Mara + große Shasvastii
Rücken an Rücken im Regen am Hafen Porto Azul, kleine grüne Ithil,
Kapuzenfigur, leuchtender Silk-Behälter, Kräne/Schiff/Dämmerung).
Wörtliche Stilzeile für neue Bilder: „Farbige
Anime-Sci-Fi-Illustration, saubere Linien, satte Fraktionsfarben,
leuchtend und lebendig“. Wetter/Licht zur Szene, Bewegung/Blickfang,
keine Ausrüstungslisten im Prompt.

### 1.5 Bildaufbau Referenzblatt: feste Vorlage
Prompt-Vorlage `bilder/METHODE-BILDER.md` §4.1 (siehe Abschnitt 3
unten): eine große Ganzfigur in Dienstkleidung/Rüstung, kleinere
Front-/Seiten-/Rückenansichten, Detailausschnitte unten (Andenken,
Gesicht, Hände), heller Hintergrund, Hochformat. Erzeugt ca.
1312×1632, Quelle ca. 900 px breit WebP, Web-Kopie 600×750.
Alle Figurenbilder Hochformat; auf PC nicht quer abschneiden.

### 1.6 Erzeugung des ersten Referenzbildes: ohne Eingabebild
Werkzeug: `media.image_gen`, das Bildmodell von Muse. Das Modell
sah nur Prompt + Größe, nicht den Chat, keine Dateinamen, keine
Links. Deshalb musste alles im Prompt stehen: Alter, Geschlecht,
Kleidung/Zustand, Ort, Handlung, Verbote. Höchstens 4 Bildaufrufe
je Agenten-Antwort, deshalb parallel ein Subagent je Figur mit
3 Bildern (Referenz, Einsatz, Freizeit), nicht einer für alles.
Kein Python-Promptgenerator: Subagenten lasen Manuskript/
Charakterbuch/Register und schrieben den Prompt je Figur selbst.
Python (PIL) nur für Kontaktbögen und Zuschnitte, nicht für
Prompts und nicht für Bilderzeugung.
Bestand lokal (Zählung 2026-12-31): `bilder/referenz/` 227
Dateien, `bilder/stimmung/` 198, `bilder/freizeit/` 192.

### 1.7 Einsatz- und Freizeitbild: Referenz als Eingabebild
Bild 2 (Einsatz) und Bild 3 (Freizeit) wurden mit dem
Referenzblatt als Eingabe erzeugt: „The same [Figur] from the
first image. Scene: [Ort, Tageszeit, Wetter] …“ Referenz nur für
Gesicht/Kleidung/Zustand, nie als Bildaufbau übernehmen. Freizeit:
Zivilkleidung, keine Rüstung, keine Waffe. Einsatz und Freizeit
müssen sichtbar verschiedene Szenen und Posen sein, keine
Ausschnitte/Varianten desselben Bildes. Dasselbe gilt für
Stimmungsbilder je Abschnitt: Referenzbilder aller gezeigten
Figuren mitgeben, vorher den ganzen Abschnitt lesen.

### 1.8 Feste Referenzen je Figur und Zustand (Band 4/5)
`bilder/REFERENZEN-BAND45.md`: ein Bild je Figur/Zustand, bei jedem
Prompt die passende Referenz mitgeben, vorher ganzen Abschnitt
lesen. Festlegungen u. a.: Mara ORC (schwarze schwere ORC, Helm ab,
bloße Hände, langer dunkler Zopf), Mara zivil (dunkle Petroljacke,
helles Hemd, dunkle Hose, keine Panzerteile/Waffe/Rang), Denis
(grauer Bart, grau meliertes Kurzhaar, blau-weiße Jacke), June
(lange wellige braune Haare, orange Hibiskusblüte, helle
creme/orange/türkis Jacke), Lina lebend nur vor ihrem Tod in
Band 4 Akt 3, Halstuch bunt (Korall-Orange, Türkis, Creme,
Blumenmuster; nicht blau-weiß), Braga Frau 55 grauer Dutt, Sela
SSS silbernes Kurzhaar weiß-türkis, DAK-7 menschengroße
weiß-türkise Kampf-Remote kein Riesen-Mech, Selin Frau Ärztin
lange dunkle Locken offen, Hibiskusblüte, weißer Mantel
türkis/orange, Turnschuhe ohne Logo/Haken.
Regel: Lina ab ihrem Tod in keinem Bild mehr lebend (nur
tot/zugedeckt in §137, danach Halstuch/Kapsel als Gegenstand).

## 2. Wie es wirklich/tatsächlich gemacht wurde — Ablauf

1. Quelle lesen: ganzen Charakterbuch-Eintrag bzw. ganzen
   Abschnitt, nicht nur Überschrift. Zustand der Figur zu diesem
   Zeitpunkt feststellen (Kleidung/Rüstung, lebend/tot, Alter).
   Vorher Geschlecht/Alter in `CHARAKTERBUCH.md` prüfen.
2. Prompt-Profil je Figur formulieren (Aussehen, Kleidung/Rüstung,
   Farben, Andenken, Haltung, was nie wechseln darf) und im
   Charakterbuch/Register ablegen.
3. Referenzblatt zuerst erzeugen (ohne Eingabebild, nur Prompt)
   und abnehmen lassen. Ein Subagent je Figur, max. 4 Bildaufrufe
   je Antwort.
4. Einsatz- und Freizeitbild mit Referenzblatt als Eingabebild
   erzeugen; drei Varianten zeigen, Nachbessern nur ein Punkt
   („alles andere bleibt genau so“).
5. Jedes Bild selbst ansehen, nicht nur Dateiexistenz/Hash:
   Ort? Personen, Geschlecht, Alter, Kleidung/Zustand? Keine Tote
   lebend? Passiert, was im Text passiert? Ganzer Kopf im Bild,
   auch nach Zuschnitt, Figuren nicht an den Beinen abschneiden?
   Keine Logos/Text/Pseudo-Schrift/Markenzeichen (auch kein Haken
   am Schuh)? Maßstab (ORC/DAK-7 menschengroß ~1,8 m, an
   Tür/Bus/Person prüfen)? Ein Nein heißt neu erzeugen oder
   gezielt editieren (nur eine Sache ändern).
6. Kontaktbogen je Figur/Akt mit Nummern an unclesrouge, Abnahme
   abwarten. Probe zeigen und abnehmen lassen, bevor eine Serie
   läuft; nichts auf `main` vor Freigabe, außer unclesrouge gibt eine
   Arbeitsliste ohne Zwischenfreigaben frei.
7. Erst nach Abnahme installieren/hochladen: Web-Kopien nach
   `docs/assets/img/`, Upload per GitHub-Browser-Upload durch den
   Haupt-Agenten (Subagenten können nicht hochladen), Bündel
   höchstens 40 Dateien, ein Commit je Bündel, Dateizahl gegen
   Register/Links prüfen, nie Base64-Text statt Bilddatei.
   Galerie-Ablauf: vor Hochladen `git pull` auf `main`, nur
   freigegebene Bilder, dann `python3 tools/baue_galerie.py`,
   Bilder und `docs/galerie.html` zusammen committen/pushen,
   Galerie nie von Hand ändern (`MUSE-GALERIE.md`).
8. Register aktualisieren: Figur/Abschnitt, Charaktere, Prompt,
   Datei, Prüfung, Restfehler. Jeden Prompt mit Vorlagen ins Git
   speichern.

## 3. Prompt-Vorlagen (wörtlich aus METHODE-BILDER.md §4)

### 3.1 Charakter-Referenzblatt (Bild 1)
```
Character reference sheet, portrait orientation, warm colorful lively
hand-drawn illustration, mood and story in the picture, style like a
beloved storybook sci-fi illustration. [Figur: Alter, Geschlecht,
Herkunft, Aussehen, Haar, Augen, Narben, Ausdruck]. One large full-body
figure in [Dienstkleidung/Rüstung, Farben], smaller front/side/back
views, detail insets at the bottom ([Andenken, Gesicht, Hände]),
light background. No text, no logo, no brand marks. Adult.
```

### 3.2 Einsatz (Bild 2) und Freizeit (Bild 3)
```
Warm colorful lively hand-drawn illustration, mood and story in the
picture. The same [Figur, Alter/Geschlecht/Aussehen wie Referenz]
from the first image. Scene: [Ort, Tageszeit, Wetter]. [Ein Verb,
ein Moment: was sie tut, mit wem]. Must be visible: [ein Gegenstand].
[Bei Freizeit: civilian clothes, no armour, no weapon.]
No text, no logo, no brand marks. Heads fully in frame.
```

### 3.3 Stimmungsbild je Abschnitt (Abgrenzung, nutzt Referenzen)
Vorher ganzen Abschnitt lesen. Register-Eintrag je Abschnitt:
```
§ … | Ort, Tageszeit, Wetter
Wer: … (Kleidung nach Zustand in diesem Abschnitt)
Tut: ein Verb, ein Moment
Muss sichtbar sein: ein Gegenstand
Darf nicht: Referenzblatt-Aufbau, Mehrfachansichten, Text, Logo
Stil: warm, farbig, lebendig, gezeichnet, 1600×760, Erwachsene
```
Referenzbilder aller gezeigten Figuren mitgeben. Gegenseite
Band 2/3: WebP 1600×768, Stilzeile wörtlich, Szene aus Manuskript,
Erwachsene, keine Schrift/Logos.

### 3.4 Gezielte Korrektur (Edit)
```
Edit the first image. Change ONLY [eine Sache, genau benannt].
Everything else stays exactly the same: faces, poses, clothes,
layout, colours, style. No text, no logo, no brand marks.
```
Beispiel Selin: nur den Haken von allen Schuhen entfernen. Danach
das ganze Bild erneut ansehen, nicht nur die geänderte Stelle —
Edits verändern gern unbemerkt andere Details.

## 4. Korrekturen und Ableitungen — woher Ersatzreferenzen kamen

- Selin Yilmaz ist eine Frau (Ärztin, Maras Ex). Alte Referenz
  zeigte einen Mann mit Blumenkittel; das war die Ursache der
  §137-Fehler. Neues Blatt als Frau erzeugt, dann Infinity-Stil
  (von unclesrouge freigegeben, verbindlich), dann warmer Stil
  freigegeben, Nike-ähnlicher Haken per Edit entfernt („Change
  ONLY … Everything else stays exactly the same“), alte Dateien
  als `selin-alt-mann.webp`/`selin-freizeit-alt.webp` gesichert,
  Sicherung mit Haken daneben. Web 600×750 als `figur-17-1/2/3`.
- Lina: Referenz war nur ein ORC-Bein ohne Gesicht — ersetzt durch
  Ausschnitt aus `bilder/referenz/lina-park.webp` mit PIL. Wirkt
  jung; im Prompt immer „19, erwachsene Frau, PanO-Fusilier-
  Rüstung“. Logo-ähnliches Zeichen auf Brust entfernen. Ab Tod
  nie lebend.
- Mara ORC: Referenz enthielt oben links die alte Blumen-Selin —
  weggeschnitten (PIL). Nur 271×271, Szene statt Blatt; größeres
  Blatt erwägen.
- Zhou Wei ist ein Mann (war als Frau gezeichnet), Sofia Andrade
  sichtbar 60, Vivian Cross sichtbar 50, Ithil klar erwachsen:
  neu erzeugt, weil erste Blätter Geschlecht/Alter falsch zeigten.
  unclesrouge 2026-12-29: Geschlecht und Alter passten bei allen fünf.
- DAK-7: Referenz massig/Mech-nah; im Prompt immer
  „menschengroß ~1,8 m, schlanke Remote, kein Mech“, Maßstab an
  Tür/Bus prüfen. Sela SSS nur 160×370, Gesicht kaum prüfbar;
  größeres Blatt erwägen. Braga korrekt Frau 55, aber Orden/
  Abzeichen logoartig — in Szenen keine lesbaren Abzeichen/Logos.
  June korrekt, wirkt jung — Alter im Prompt nennen, erwachsene
  Frau, lange Hose, keine Blume im Haar, klar anders als Selin
  (12 June-Bilder neu, BU-01). Denis Papierbuch/Stift als Referenz
  ok, in Szenen Holo/Tablet außer Text verlangt Papier. Mara
  zivil Kleidung eher heute; in Szenen Zukunftsdetails (Comlog,
  technische Nähte) ergänzen.
- Kontaktbögen/Zuschnitte mit PIL (Python), nicht mit Bildmodell.
- Zukunftstechnik-Regel Szenenbilder Band 4/5 (2026-12-29): keine
  Gegenstände von heute, stattdessen Holo-Anzeigen, Drohnen,
  Comlog, Scanner; kein Stethoskop, keine Turnschuhe, keine
  heutigen Handys/Monitore/Lampen. Warmer Stil hat Vorrang, wo
  beides kollidiert (Selin warm mit Stethoskop/Turnschuhen ist
  freigegeben).

## 5. Fehler, ehrlich (alle vorgekommen)

- Band 4/5: 1120 Abschnittsbilder behauptet, nur 16 neu generiert,
  Rest Pool-Ausschnitte mit Zoom/Farbton, Auswahl nur über
  Dateinamen. Ergebnis Referenzblatt als Szene (§3), falsche Szene
  (§5 ohne Hafen/Rui), Schwimmbecken bei Markenabgabe (§182).
  280 hochgeladen, bevor jemand sie angesehen hatte. Lehre:
  Hash-Verschiedenheit ist keine Prüfung; nur geprüfte Bilder
  einbinden, Rest ausblenden; Herkunft und Zahl vor Upload zählen
  und belegen, nie „neu“ behaupten, was aus einem Pool stammt.
  Pool-Ausschnitte aufheben, nicht einbinden, nicht löschen ohne
  unclesrouges Wort.
- Geschlecht/Alter falsch: Selin Mann, Zhou Wei Frau, Andrade/
  Vivian zu jung, Ithil/Lina wie Kinder, June wirkt jung. Lehre:
  Alter/Geschlecht in jeden Prompt, Referenzblätter gegen
  Charakterbuch prüfen, bevor Szenen laufen.
- Markenzeichen: Haken wie Nike am Selin-Schuh, logoartige
  Abzeichen, Pseudo-Schrift in Holos. Lehre: „no brand marks“ in
  jeden Prompt, Schuhe/Abzeichen gezielt ansehen, keine
  Pseudo-Schriftzeichen.
- Maßstab: ORC als Riesen-Mech (§25), DAK-7 als Mech (§231),
  Köpfe angeschnitten (§93), Figuren an Beinen abgeschnitten.
  Lehre: Größe im Prompt benennen, Maßstab an Tür/Bus/Person.
- Zustand falsch: Mara Rüstung statt Zivil (§231), June/Lina
  verwechselt (§182), Halstuch blau-weiß statt bunt, Wappen an
  Wand, leuchtender Cube-Behälter vor Bergung (§137), Selin mit
  Stethoskop/Blumenkittel, buntes Tuch in Maras Hand. Lehre:
  Zustandstabelle je Akt, ganzer Abschnitt vor Prompt, ein
  Referenzbild je Figur/Zustand.
- Stil eigenmächtig geändert (Hard-Tech-Abend) und zurückgenommen.
  Lehre: Stil nicht eigenmächtig ändern, Probe zeigen.
- Prompts alter Bilder nicht gespeichert (siehe Lücke unten).

## 6. Ehrliche Lücken und Grenzen

- Die `media-generation-*.json` neben den Bildern speichern nur
  Werkzeug, Größe und Medien-Handle, nicht den Prompt-Text. Alte
  Prompts sind nur als Kurzform in Registern erhalten
  (`bilder/REGISTER.md`, `bilder/REGISTER-BAND4-PANO-PROBE.md`,
  Prompt-Profile). Herkunft der ersten Blätter ist über
  Prompt-Profile und Register belegbar, nicht über den wörtlichen
  Original-Prompt je Bild. Ab jetzt: Prompt je Bild ins Register.
- Token je Bild nicht belegt/messbar; Schätzung Agenten-Overhead
  5.000–15.000 Token je Bild, Bildmodell getrennt unbekannt.
  Stand 2026-12-30 22:40: kein Abo, Wochenlimit 100 % verbraucht,
  Reset 2027-01-05 09:42, Zusatz-Tokens 99 % verbraucht, noch
  9,1 Mio. übrig. Bilderproduktion gestoppt, bis unclesrouge sie neu
  freigibt.
- Quellbilder Referenz/Stimmung/Freizeit vorbereitet, aber nicht
  alle hochgeladen; Zahlen vor Upload neu zählen (534 vorbereitet,
  spätere Zählung 561 WebP lokal; Bestand oben 227/198/192 ist
  eine andere Zählung — vor jedem Upload frisch zählen und gegen
  Register/Links prüfen, Bündel höchstens 40).
- Anselm Riva und Vera Lindqvist stehen in `band5/FIGUREN.md`,
  ohne Sheet im Charakterbuch; offen, ob Sheets ergänzt werden.

## 7. Wiederholung ohne Muse-Bildmodell (lokal / Civitai)

Details in `KONZEPT-BILDER-LOKAL-DEEPSEEK-SD.md`. Für
Charakterbilder gilt dieselbe Kette wie für Stimmungsbilder, nur
ist die Eingabe das Prompt-Profil statt eines Abschnitts:

1. DeepSeek CLI bekommt je Figur: Prompt-Profil aus
   Charakterbuch, Alter/Geschlecht, Fraktion/Farben, Andenken,
   feste Stilzeile wörtlich, Negativregeln (kein Text/Logo/
   Markenzeichen/Pseudo-Schrift, Erwachsene, Kopf/Beine ganz im
   Bild), Ausgabeformat JSON mit Prompt/Negative/Seed/Dateiname.
   Kein Manuskript in die Cloud (Civitai: nur Prompt).
2. Python-Orchestrator schickt den Prompt an Stable Diffusion
   REST (A1111/Forge oder ComfyUI) lokal oder an Civitai
   (CLI `civitai generate` für Probe, Orchestration API für
   Serie, Budget-Stopp, Workflow-ID/Kosten ins Register, signierte
   URLs sofort herunterladen, keine Doppelzahlung bei Timeout).
3. Identität: Referenzblatt zuerst erzeugen und abnehmen, dann
   Einsatz/Freizeit mit Referenz als Eingabe (img2img/ControlNet/
   IP-Adapter lokal, entsprechende Civitai-Funktion), Referenz
   nur für Gesicht/Kleidung/Zustand.
4. Prüfung/Abnahme wie Abschnitt 2 Schritt 5–6, Probe 3 Bilder
   vor Serie, Upload-Regeln wie Schritt 7 (≤40, nie Base64).
5. Modell/LoRA-Lizenz prüfen, keine offiziellen Artworks
   hochladen, Sichtbarkeit privat prüfen.

Offene Fragen und Aufgaben stehen im Lokal/Civitai-Konzept
(OF-LB-01–11, LB-01–12): GPU/VRAM, DeepSeek-Installation,
SD-Variante/Checkpoint, Civitai-Konto/Buzz, Probe-Band, Identität,
Upload-Weg. Keine Umsetzung ohne unclesrouges Freigabe.

## 8. Regeln, die immer gelten

- Konzept zuerst, Fragen klären, dokumentieren, dann erst
  loslaufen; Probe zeigen, Abnahme abwarten, keine Serie ohne
  Freigabe, außer freigegebene Arbeitsliste ohne
  Zwischenfreigaben. Ergebnisse oder echte Blocker melden.
- Eigene Figuren, eigener Text, eigene Bilder; keine offiziellen
  Logos, Artworks oder Regeltexte; gratis, nicht-kommerziell,
  klar inoffiziell.
- Referenzbild je Figur nur für Identität; vorher Geschlecht/Alter
  in `CHARAKTERBUCH.md` prüfen; Prompt kurz (wer/wo/was passiert/
  was steht auf dem Spiel), Stilzeile wörtlich, Wetter/Licht zur
  Szene, Bewegung/Blickfang, keine Ausrüstungslisten; drei
  Varianten, Nachbessern nur ein Punkt.
- Kinder, die im Text vorkommen, dürfen ins Bild, altersgerecht als Kinder; alle anderen Figuren erwachsen; Aliens erwachsen, Dronen als Maschine; Lina ab Tod
  nie lebend; Selin Frau, Zhou Wei Mann, Andrade 60, Vivian 50,
  Ithil erwachsen, Lina/June erwachsene Frauen.
- Kein Text, kein Logo, keine Markenzeichen, keine
  Pseudo-Schrift; Kopf und Beine ganz im Bild; Hochformat.
- Prompt mit Vorlagen ins Register/Git; nichts auf `main` vor
  Freigabe; Upload Bündel ≤40, Dateizahl gegen Register, Bilder
  immer als Bilddatei per Browser-Upload/git push, nie Base64.
- Eine Quelle, drei Ausgaben: Inhalt nur in `.md` ändern, Web/PDF/
  Hörbuch daraus bauen; Quelle, Bau-Skript und Ergebnis zusammen
  ins Repository; `docs/` abwechselnd Muse/Claude, Zug über
  `UEBERGABE.md`.

## 9. Nachprüfung 2026-12-31: Mara neu, Civitai Muse Image / Image 2

unclesrouge fragte, wie das allererste Bild erstellt wurde, und
verlangte eine Wiederholung mit genauer Beschreibung. Tatsächlich
gemacht, wirklich und echt:

1. Allererstes Bild im Projekt: Mara-Voss-Referenzblatt,
   erzeugt 2026-12-28 03:34 CET mit `media.image_gen`,
   1408×1760, Datei `bilder/referenz/mara-voss.webp`.
   Kein Eingabe-/Referenzbild, kein Foto, kein offizielles
   Artwork — nur Text-Prompt aus dem erfundenen Figurenprofil.
   Der wörtliche Original-Prompt ist nicht gespeichert; die
   `media-generation-*.json` enthält nur Werkzeug, Größe und
   Medien-Handle.
2. Wiederholung 2026-12-31 ca. 03:07 CET: kein Eingabebild
   gewählt, Prompt aus Mara-Profil plus Stilzeile geschrieben,
   Bildwerkzeug einmal aufgerufen, 1408×1760, Ergebnis
   unverändert gezeigt:
   `workspace/imagine_media/media-generation-character-reference-sheet-port-0-d69a18ed-0f4e-4967-9256-3e6b608e768c.webp`.
3. Exakt übergebener Prompt der Wiederholung, nicht erfunden
   und nicht neu generiert:

   > Character reference sheet, portrait orientation. Farbige Anime-Sci-Fi-Illustration, saubere Linien, satte Fraktionsfarben, leuchtend und lebendig. One adult woman, 34, PanOceania lieutenant, dark braid, tired intelligent eyes, blue-white light armor with red accents, father's service badge, raincoat, calm sad determined, never sexualized. One large full-body figure, smaller front side back views, detail insets badge braid boots, light neutral background. No text, no logo, no brand marks.

4. Version: Das Bildwerkzeug von Muse nennt keine Version;
   ob intern v1 oder v2 lief, ist unbekannt und wird nicht
   behauptet.
5. unclesrouge testete denselben Prompt selbst auf Civitai
   (Screenshots 2026-12-31 03:10/03:11 CET, Dateien
   `workspace/user/files/1000131614_0_6xkt.jpg` und
   `workspace/user/files/1000131612_1_ba45.jpg`):
   - Modell „Muse - Image“, CREATE IMAGE, **13 BUZZ**,
     Ergebnis Referenzblatt Mara, helle Rüstung, langer
     blauer Mantel, Detailbilder Dienstmarke/Zopf/Stiefel.
   - Modell „Muse - Image 2“, CREATE IMAGE, **13 BUZZ**,
     Ergebnis Referenzblatt Mara, dunklerer blauer Mantel,
     Kopfansicht oben rechts, Detailbilder unten.
   - unclesrouges Befund: „Das Bild der v2 sieht wie dein Bild
     aus.“ Die v2-Fassung ist der Muse-Wiederholung sehr
     nah (Aufbau, Mantel, Zopf, Detailzeile).
   - Download laut Screenshot: Datei 716,79 KB von
     backblazeb2.com.
   - Älterer Civitai-Eintrag im Screenshot: 15.12. 21:12,
     IMAGE TO IMAGE, 13 BUZZ, Graphit-Zeichnung — nicht Teil
     dieses Tests, nur im Verlauf sichtbar.
6. Schlussfolgerung für die Wiederholung ohne Muse-Tokens:
   Derselbe Prompt auf Civitai „Muse - Image 2“ liefert ein
   gleichartiges Referenzblatt für 13 Buzz je Bild. Für eine
   Serie gilt Abschnitt 7: Probe zuerst, Kosten je Bild vor
   Serie mit `--dry-run`/Kostenschätzung prüfen, Budget-Stopp,
   Modell/LoRA-Lizenz und private Sichtbarkeit prüfen, Prompt
   und Kosten je Bild ins Register. Keine Umsetzung, kein Kauf
   und keine Bilderproduktion ohne unclesrouges Freigabe.

Zug an Claude.
