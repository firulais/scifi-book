# Konzept: Hörbuch Band 4 „No Orders“ und Band 5 „The Licence“ — Vorbereitung

Stand: 2026-12-29. **Nur Vorbereitung, kein Audio erzeugt.**
Neuvertonung steht ganz hinten (unclesrouge 2026-12-29,
`KONZEPT-NEUVERTOUNG-GEAENDERTE.md`): erst alle Korrekturen
Band 1–3 und Text-Freeze Band 4/5, dann `build_changed.bat` lokal
bei unclesrouge. Manuskripte wurden für diese Vorbereitung nur gelesen,
nicht geändert (SHA-256 je Quelle in den Haupttrack-Extrakten).

Grundlagen: `KONZEPT-HOERBUCH.md` (Form C Hybrid, Piper offline,
Stimme je Band), Aufgaben B4-10/B5-10 in
`hoerbuch-build/KONZEPT-BAND4-5-AUFGABENKATALOG.md`.

## 1. Ist-Stand (gezählt 2026-12-29)

Beide Bände haben jetzt 280 Abschnitte **je Track** (5 Akte à 56),
nicht mehr nur die 100-Abschnitte-Vorstufe des Katalogs. Der
Default-Haupttrack (erste Entscheidung je Abschnitt) läuft in allen
vier Tracks über dieselben 100 Nummern (20 je Akt, 1 bis 280):
1, 2, 7, 8, 13, 14, 19, 20, 25, 26, 31, 32, 37, 38, 43, 44, 49, 50,
55, 56, 57, 58, 63, 64, 69, 70, 75, 76, 81, 82, 87, 88, 93, 94, 99,
100, 105, 106, 111, 112, 113, 114, 119, 120, 125, 126, 131, 132,
137, 138, 143, 144, 149, 150, 155, 156, 161, 162, 167, 168, 169,
170, 175, 176, 181, 182, 187, 188, 193, 194, 199, 200, 205, 206,
211, 212, 217, 218, 223, 224, 225, 226, 231, 232, 237, 238, 243,
244, 249, 250, 255, 256, 261, 262, 267, 268, 273, 274, 279, 280.

| Track | Manuskript | Haupttrack-Extrakt | Haupttext Haupttrack | Haupttext 280 | Hörlänge Haupttrack (Schätzung) |
|---|---|---|---:|---:|---:|
| Band 4 PanO | `band4/manuskript-pano/` | `band4/hoerbuch/haupttrack-pano.md` | 17.823 Wörter | 44.666 | ca. 1,6 Std. |
| Band 4 ALEPH | `band4/manuskript-aleph/` | `band4/hoerbuch/haupttrack-aleph.md` | 19.773 Wörter | 45.867 | ca. 1,7 Std. |
| Band 5 PanO | `band5/manuskript-pano/` | `band5/hoerbuch/haupttrack-pano.md` | 19.523 Wörter | 49.934 | ca. 1,7 Std. |
| Band 5 ALEPH | `band5/manuskript-aleph/` | `band5/hoerbuch/haupttrack-aleph.md` | 20.049 Wörter | 49.188 | ca. 1,8 Std. |

Hörlänge grob mit 190 Wörtern/Minute wie Band 1–3 geschätzt, keine
Messung. Band 4/5-Abschnitte sind kürzer als Band 1–3
(ca. 180–200 statt ca. 280 Wörter Haupttext je Haupttrack-Abschnitt).

## 2. Sprecher-Konzept (Vorschlag, Entscheidung nach Hörproben)

Bisher: Band 1 PanO Thorsten (`de_DE-thorsten-medium`), Shasvastii
Kerstin (`de_DE-kerstin-low`), Band 2 Ramona (`de_DE-ramona-low`),
Band 3 Karlsson (`de_DE-karlsson-low`). Eine Erzählerstimme je
Track, kein Hörspiel mit Besetzung je Figur (wie bisher).

Ungenutzte deutsche Piper-Stimmen: `eva_k` (weiblich, nur
`de_DE-eva_k-x_low`, also niedrigste Qualitätsstufe — Klangrisiko),
`pavoque` (`de_DE-pavoque-low`, Lizenz CC BY-NC-SA, passt zum
gratis, nicht-kommerziellen Fan-Artikel, bleibt aber eine
Einschränkung), `mls` (`de_DE-mls-medium`, Mehrsprecher-Modell,
Skript setzt keine Sprecher-ID) und `thorsten_emotional`
(`de_DE-thorsten_emotional-medium`, Emotions-Varianten, Skript setzt
keine Emotion). Damit sind die einfachen Einzelstimmen nach
Band 4/5 erschöpft.

**Vorschlag:**

| Track | Stimme (Vorschlag) | Grund |
|---|---|---|
| Band 4 PanO (Mara) | Piper `de_DE-eva_k-x_low` | neue weibliche Stimme, Mara-Sicht |
| Band 4 ALEPH (Sela) | Piper `de_DE-pavoque-low` | neue Stimme, zweite Sicht hörbar getrennt |
| Band 5 PanO (Mara) | gleiche wie Band 4 PanO | Band 5 ist direkte Fortsetzung, Mara-Kontinuität |
| Band 5 ALEPH (Sela) | gleiche wie Band 4 ALEPH | Sela-Kontinuität, Angebot aus Band 4 |

Abweichung vom bisherigen „eigene Stimme je Band“ nur für Band 5,
begründet mit Fortsetzung und erschöpften Einzelstimmen. In
`baue_hoerbuch.py` (`BAENDER`) und `build_changed.json` stehen die
Vorschläge als solche markiert; `--stimme` überschreibt sie.

**Hörproben vor jeder Produktion (lokal bei unclesrouge, nicht jetzt):**
`build.bat probe --band band4` und `--band band4-aleph` erzeugen
Abschnitt 1 mit allen Kandidaten (jetzt inkl. eva_k, pavoque, mls,
thorsten_emotional). Prüfen: Klang über 10 Minuten (eva_k x_low),
Namen (Sela Armitage, DAK-7, Coup de Grâce, June Park), Dialoge.
Fallback, wenn eva_k zu schwach klingt: Ramona erneut für PanO
(Band 2) und Kerstin für ALEPH — Wiedererkennung statt neuer
Stimme, Entscheidung dann ehrlich so benennen.

## 3. build_changed-Liste (Neuvertonung hinten, dann Band 4/5)

Maschinenlesbar: `tools/hoerbuch/build_changed.json`.
Ausführbar als `build_changed.bat` (Wurzelverzeichnis, mit
Sicherheitsabfrage, **nicht gestartet**). Reihenfolge:

1. **Neuvertonung Band 1–3: 149 Abschnitte** (Vereinigung der
   Listen aus `KONZEPT-NEUVERTOUNG-GEAENDERTE.md` inkl. Nachtrag):
   Band 1 PanO 67 (Thorsten), Shasvastii 54 (Kerstin),
   Band 2: 9 (Ramona), Band 3: 19 (Karlsson). Neuer Befehl
   `baue_hoerbuch.py geaendert --band … --abschnitte 1,2,7,…`
   vertont genau diese Abschnitte (Haupttext und Outro; das Outro
   wird mit erzeugt, weil der Cache nach jedem Assemble gelöscht
   wird) und baut Spieler neu.
2. **Phase 1 Band 4/5: 400 Abschnitte** (4 Tracks à Haupttrack 100)
   mit den dann entschiedenen Stimmen.
3. Später Phase 2 Band 4/5: übrige 180 je Track (720), erst nach
   Hören von Phase 1, wie Band 1–3.

Gesamt `build_changed`: 549 Abschnitte, grob 6–8 Stunden lokal
(Schätzung aus Nachtlauf Band 1–3, Band 4/5-Abschnitte kürzer).
Vor dem Start Liste aus den dann aktuellen Commits erneut prüfen;
kommen Korrekturen dazu, Liste erneuern, nicht ergänzend raten.
Danach eine Zeile lokal:

```cmd
cd /d G:\Infinity.Missions && git pull && build_changed.bat
```

## 4. Spieler hoerbuch4/5 (vorbereitet, ohne Audio)

Erzeugt mit `baue_hoerbuch.py player` (nur Spieler, kein Audio):
`docs/hoerbuch4.html`, `docs/hoerbuch4-aleph.html`,
`docs/hoerbuch5.html`, `docs/hoerbuch5-aleph.html`. Gleiches Muster
wie Band 1–3: 280 Abschnitte, Haupttrack 100, Auto-weiter,
Text-mitlesen, Entscheidungen mit Wirkung, Missions-Zwischenkapitel
nach jedem Akt, Figuren-Chips, Gelesen-Marker je Track
(`band4`, `band4-aleph`, `band5`, `band5-aleph`).

Audio-Basis: `assets/audio/band4/`, `assets/audio/band4-aleph/`,
`assets/audio/band5/`, `assets/audio/band5-aleph/` (noch leer,
Spieler meldet fehlende Dateien). Missions-SVG kopiert nach
`docs/assets/mission{1..5}-band4-*.svg` und
`mission{1..5}-band5-*.svg`. Noch fehlend und ehrlich so benannt:
Abschnittsbilder je Track (280 je Track, Bilderphase) — Spieler
blendet fehlende Bilder aus; Ambient-Loops
`ambient-band4-akt1..5.mp3` / `ambient-band5-akt1..5.mp3` —
Musik bleibt aus, bis sie wie bei Band 2/3 erzeugt werden.

## 5. figuren.json und Aussprache (ergänzt)

`tools/hoerbuch/figuren.json`: 170 → **179 Figuren**. Neu
(Nr. 171–179): Sela Armitage, Kian Osei, Prisha Nair, DAK-7,
Milo Ferreira (Band 4/5 ALEPH SSS), Anselm Riva, Vera Lindqvist,
Noemi Sartor, Caspar Vane (Band 5). Texte aus `band4/FIGUREN.md`
und `band5/FIGUREN.md`, nichts erfunden. Bestehende Hauptfiguren
(Mara, Denis, Lina, Tomas, Selin, June, Ibarra, Braga) bekamen
„Roman: No Orders“ und „Roman: The Licence“-Einträge.
Nur Sela hat ein Bild (`assets/img/band4/sela-aleph.webp`); die
übrigen acht neuen Figuren haben noch keine `figur-XX`-Bilder,
Chips zeigen dann nur den Namen (Vorlage angepasst).

**June:** In Band 1–3 und `figuren.json` heißt sie June Alvarez,
in Band 4/5 June Park. Nicht umbenannt; stattdessen Alias
„June Park“ am Eintrag Nr. 19, Chips und Suche finden sie in
Band 4/5. Ob der Nachname im Roman erklärt wird oder ein Fehler
ist, entscheidet die Textprüfung, nicht das Hörbuch.

Nicht ergänzt: Nebenfiguren der Band-4/5-Manuskripte ohne Sheet
(z. B. Priya Sen, Samuel Okafor, Jonah Krell, Elio Fontana,
Noor Haddad, Elian Varga). Sie gehören in die Charakterbuch-Phase
(B4-05/B5-05) mit vollem Sheet, nicht als erfundene Kurzfigur ins
Hörbuch.

`tools/hoerbuch/aussprache.json`: 82 → 103 Einträge, neu u. a.
Sela Armitage, Kian Osei, Prisha Nair, Milo Ferreira, DAK-7,
SSS, ORC, Coup de Grâce, Anselm Riva, Vera Lindqvist,
Noemi Sartor, Caspar Vane, Swiss Guard, The Licence, No Orders,
June Park. Sprechform angepasst: Aussprache läuft jetzt vor der
Minus-Regel, sonst würde aus DAK-7 „minus sieben“ (galt auch für
O-12). Alle neuen Aussprachen sind Vorschläge für die Hörprobe.

## 6. Offene Fragen

- HB45-01: Stimmen Band 4 wie vorgeschlagen (PanO eva_k-x_low,
  ALEPH pavoque-low) nach Hörproben Abschnitt 1? Empfehlung: erst
  Probe hören, eva_k-Qualität ist das Risiko.
- HB45-02: Band 5 gleiche Track-Stimmen wie Band 4
  (Kontinuität) oder doch neue Stimmen (mls/thorsten_emotional
  testen)? Empfehlung: Kontinuität.
- HB45-03: `build_changed` in einem Lauf (149 + 400) oder erst
  Neuvertonung Band 1–3 hören, dann Band 4/5 Phase 1?
  Empfehlung: trennen, wenn unclesrouge die Neuvertonung zuerst
  prüfen will; die `.bat` läuft sonst durch.
- HB45-04: June Alvarez / June Park im Roman klären (siehe oben).
- HB45-05: Ambient-Loops Band 4/5 wie Band 2/3 erzeugen oder
  ohne Musik starten? Empfehlung: ohne, später nachrüsten.
- HB45-06: Spieler-Seiten schon vor Audio auf die Website
  (mit ehrlichem „wird vertont“) oder erst mit Phase-1-Audio?
  Empfehlung: erst mit Audio, Vorbereitung bleibt im Repository.

## 7. Abnahme dieser Vorbereitung

- Haupttrack-Extrakte: je Track 100 Abschnitte, 20 je Akt,
  Endabschnitt 280, Quell-Hashes im Kopf, Manuskripte unverändert.
- `check` je Track: 280 Abschnitte, Haupttrack 100, Akttitel
  richtig (Band-5-Überschriften mit Präfix werden erkannt).
- Spieler: 4 HTML-Dateien, je 280 Abschnitte, Haupttrack 100,
  179 Figuren, Missions-SVG vorhanden, kein Audio erzeugt.
- `build_changed.json` zählt 149 + 400; `build_changed.bat` ist
  daraus erzeugt und wurde nicht gestartet.

## Nachtrag 2026-12-29: build_all Band 1–5, alle Tracks

unclesrouge: Hörbuch über Nacht für alles, Band 1 bis 5. `build_all.bat`
ist jetzt der eine Nachtlauf für alle 8 Tracks (Band 1 PanO +
Shasvastii, Band 2, Band 3, Band 4 PanO + ALEPH, Band 5 PanO +
ALEPH), Reihenfolge: 1. Neuvertonung geänderter Abschnitte
Band 1–3 (149), 2. Phase 1 Haupttrack Band 4/5 (4×100),
3. Phase 2 Rest Shasvastii/Band 2/Band 3 (3×180),
4. Phase 2 Rest Band 4/5 (4×180). Danach alle Tracks je 280.
Stimmen Band 4/5 wie Vorschlag oben (PanO Eva_K, ALEPH Pavoque),
Hörprobe damit übersprungen. Dauer ca. 1.800 Abschnitte, mehr als
eine Nacht; nach jedem Track Commit + Push, Wiederstart überspringt
Fertiges (Schritt 1 über Markierungsdatei). Eine Zeile lokal:

```cmd
cd /d G:\Infinity.Missions && git pull && build_all.bat
```
