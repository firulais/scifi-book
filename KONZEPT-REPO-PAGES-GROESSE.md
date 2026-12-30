# Konzept: Repository- und Pages-Größe

Stand: 2026-12-30. Status: Konzept und Aufgabenliste, keine Umsetzung
ohne Rinaldos Freigabe je Maßnahme. Gilt für `firulais/scifi-book`,
`main`, GitHub Pages aus `docs/`.

## Befund

- Frischer Klon vor dem Audio-Push: rund 1,6 GB gesamt, davon
  `.git` rund 733 MB, `docs/` rund 800 MB (gemessen, gerundet).
- Audio-Push 2026-12-30 (`fcc7543`, „Audio und Hoerbuchseiten neu“):
  1,13 GiB neue Objekte, alle 8 Hörbuch-Tracks 280/280 Abschnitte
  auf `main` verifiziert.
- Repository danach grob 2,7 GB, veröffentlichte Seite (`docs/`)
  grob 1,2–1,9 GB. Keine exakte Remote-Zahl aus der API; vor
  Entscheidungen neu messen (RG-01).
- GitHub-Grenzen (Doku, Stand 2026-12-30): Repository ideal
  unter 1 GB, stark empfohlen unter 5 GB, `.git` empfohlen
  höchstens 10 GB; Einzeldatei höchstens 100 MiB, ein Push
  höchstens 2 GB. Kein harter Stopp beim Repository, aber
  GitHub-Support kann sich melden.
- GitHub Pages: veröffentlichte Seite höchstens 1 GB,
  Quell-Repository empfohlen 1 GB, Bandbreite weich 100 GB/Monat,
  Deployment-Timeout 10 Minuten.
- Folgerung: Ins Repository passen bis zur 5-GB-Empfehlung noch
  grob 2,3 GB. Auf die Pages-Seite passt nichts mehr, sie liegt
  schon über 1 GB. Risiko: Deployment schlägt fehl oder die Seite
  bleibt auf altem Stand, obwohl der Push durchging. Ob das Audio
  live ausgeliefert wird, ist noch zu prüfen (RG-02).

## Regeln ab sofort

1. Keine weiteren großen Binärdateien (Audio, Bilder, PDF) nach
   `docs/`, bis RG-02 geklärt ist.
2. Inhalt nur in `.md` ändern, Web/PDF/Hörbuch daraus bauen,
   Quelle, Bau-Skript und Ergebnis zusammen ins Repository
   (Regel „eine Quelle, drei Ausgaben“, 2026-12-30).
3. Jede neue Binärdatei mit Größe und Zielordner vorher nennen;
   Bündel höchstens 40 Dateien, Dateizahl gegen Register prüfen.
4. Nichts löschen, nichts aus der Historie entfernen, keine
   Bitraten-Änderung ohne Rinaldos ausdrückliche Freigabe.
5. `docs/` bearbeiten Muse und Claude abwechselnd; Zug und
   Stand in `UEBERGABE.md` eintragen.

## Aufgabenliste

### RG-01 Messen statt schätzen
- Erstellt: 2026-12-30. Status: offen.
- Repository-Größe, `.git`-Größe, `docs/`-Größe und die größten
  Ordner/Dateien auf aktuellem `main` messen (Klon oder API),
  Zahlen hier eintragen. Keine Schätzwerte als Fakt melden.
- Abnahme: Tabelle mit Byte-Zahlen und Datum in diesem Konzept.

### RG-02 Live-Prüfung Hörbuch
- Erstellt: 2026-12-30. Status: offen.
- Alle 8 Hörbuchseiten live öffnen, je Track ersten und letzten
  Abschnitt abspielen (Band 1 PanO/Shasvastii, Band 2, Band 3,
  Band 4 PanO/ALEPH, Band 5 PanO/ALEPH). Deployment-Status der
  Pages-Seite prüfen.
- Abnahme: Je Seite „Ton läuft / läuft nicht“ mit Uhrzeit;
  bei Fehler zuerst Deployment-Log, nicht neu pushen.

### RG-03 Entscheidung: Wo liegt das Audio?
- Erstellt: 2026-12-30. Status: offen, Rinaldo entscheidet.
- Optionen mit Vor-/Nachteil ausarbeiten, keine Umsetzung:
  A) Audio bleibt in `docs/` (Risiko Pages-Limit, einfachste Wege).
  B) Audio als GitHub-Release-Assets, Seite verlinkt nur
     (kein Pages-Limit, aber Release-Pflege je Track, URLs ändern sich).
  C) Audio extern (eigener Speicher), Seite verlinkt nur
     (Kosten/Konto, Verfügbarkeit nicht in unserer Hand).
  D) Bitrate senken und neu vertonen/konvertieren
     (kleiner, aber Qualität und Neuvertonungs-Regel beachten).
- Abnahme: Entscheidungskarte Ja/Nein/Anders an Rinaldo, Antwort
  hier protokollieren.

### RG-04 Bilder- und PDF-Bestand in `docs/` prüfen
- Erstellt: 2026-12-30. Status: offen.
- Größte Bild-/PDF-Ordner in `docs/` auflisten; ungeprüfte
  Pool-Bilder (Band 4 PanO 228 nicht eingebundene Dateien) und
  doppelte Fassungen benennen, aber nichts löschen.
- Abnahme: Liste mit Ordner, Dateizahl, Byte, „eingebunden ja/nein“.

### RG-05 Wachstumsbudget je Band
- Erstellt: 2026-12-30. Status: offen.
- Für Band 6–11 je Band schätzen: Text, Bilder, Audio, PDF in MB,
  gegen 5-GB-Empfehlung und 1-GB-Pages-Limit rechnen. Erst danach
  neue Bände mit Audio/Bildern zusagen.
- Abnahme: Tabelle je Band, Summe, Restbudget.

### RG-06 Push- und Commit-Hygiene
- Erstellt: 2026-12-30. Status: offen.
- Große Pushes nur in Bündeln je Track/Ordner, unter 2 GB je Push,
  Einzeldatei unter 100 MiB vorher prüfen. Gestagte Dateien vor
  Commit zählen (`git status`), damit nichts unbemerkt liegen bleibt
  wie beim Audio-Lauf (gestaged, aber nicht committet).
- Abnahme: Regel in `UEBERGABE.md` und im Hörbuch-Konzept vermerkt.

### RG-07 Historie nicht anfassen ohne Plan
- Erstellt: 2026-12-30. Status: offen.
- Kein `filter-repo`/Force-Push zur Verkleinerung ohne eigenes
  Konzept, Sicherung und Rinaldos Freigabe; Klone bei Rinaldo
  (`G:\Infinity.Missions`) und Claude wären sonst kaputt.
- Abnahme: Nur Vermerk, keine Aktion.

## Offene Fragen

- OF-RG-01: Läuft das Hörbuch live mit Ton? (RG-02)
- OF-RG-02: Audio in `docs/`, Release-Assets oder extern? (RG-03)
- OF-RG-03: Dürfen ungeprüfte Pool-Bilder aus `docs/` entfernt
  werden, wenn RG-04 sie als nicht eingebunden belegt?
- OF-RG-04: Gilt ein Wachstumsbudget je Folgeband als harte Grenze
  oder nur als Warnung? (RG-05)

## Protokoll

- 2026-12-30: Konzept erstellt nach Audio-Push `fcc7543` und
  Größenprüfung (Repo grob 2,7 GB, Pages-Limit 1 GB überschritten).
  Keine Umsetzung, keine Löschung.
