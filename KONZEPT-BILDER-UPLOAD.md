# Konzept: Bilder ins Git bringen (30.12.2026)

Für Muse, Claude und unclesrouge. Vor jedem Bilder-Upload zuerst hier lesen.
Belegt aus `bilder/METHODE-BILDER.md` (§3, Schritt 7), `STIMMUNGSBILDER-BAND45-UPLOAD-LISTE.md`,
`UPLOAD-BUENDEL.md`, `UPLOAD-QUELLBILDER-534.md` und den Bild-Commits im Repository.

## So hat es funktioniert

- **Browser-Upload über die GitHub-Webseite** durch den **Haupt-Agenten von Muse** (Parent), nicht durch Subagenten.
- Subagenten haben keinen Live-Browser. Der GitHub-Connector kann **nur UTF-8-Text**.
- **Höchstens 40 Dateien je Bündel**, Bündel einzeln nacheinander, ein Commit je Bündel.
- Danach Dateizahl gegen das Register prüfen.
- Beleg: z. B. Commit e68a004 „Band 4 PanO Akt 1 Bilder, Web 1 von 2“, 40 echte WebP.

## Nie

- Bilder über den Connector oder als Base64-Text hochladen (30.12. passiert: Dateien waren unbrauchbar).
- Melden, dass es „nicht geht“, ohne den Browser-Weg beim Haupt-Agenten versucht zu haben.

## Ablauf je Bündel

1. Vorher nennen: Anzahl, Gesamtgröße, Zielordner (`KONZEPT-REPO-PAGES-GROESSE.md`).
2. Im Browser: `github.com/firulais/scifi-book/upload/main/<Zielordner>`
3. Dateien wählen (höchstens 40, Dateinamen unverändert), Commit-Nachricht „<Was>, Bündel x von y“, direkt auf `main`.
4. Prüfen: Dateizahl im Zielordner, ein Bild anklicken und ansehen (wird es angezeigt?).
5. Am Ende ein Commit oder eine Meldung mit „Zug an Claude“.

## Wenn Muse keinen Browser hat

Dann offen sagen und die Dateien als ZIP mit Ordnern an unclesrouge geben. unclesrouge hängt das ZIP
in den Chat mit Claude, Claude pusht. Oder unclesrouge lädt sie selbst über dieselbe Adresse hoch.

## Aufgaben jetzt: 46 Bilder (Status hier nachtragen)

Muse lädt nur die Quellbilder in `bilder/…` hoch. Claude macht daraus die verkleinerten Web-Kopien
in `docs/assets/img/` und bindet sie ein.

| Code | Anzahl | Lokal bei Muse | Zielordner im Git | Web-Name (Claude) | Status |
|---|---:|---|---|---|---|
| BU-01 | 12 | `bilder/june-neu/` | `bilder/june-neu/` | `band4-pano-abschnitt-NNN.webp` (ersetzen) | erledigt, Commit 9eeb62d |
| BU-02 | 10 | `bilder/missionen45/` | `bilder/missionen45/` | `mission-band4-N.webp`, `mission-band5-N.webp` | erledigt, Commit 24d86d4 |
| BU-03 | 4 | `bilder/zeitlinie/` | `bilder/zeitlinie/` | `zeit-N.webp` | erledigt, Commit 9627ed5 |
| BU-04 | 10 | `bilder/gegensseite-band2/` | `bilder/gegensseite-band2/` | `band2-shindenbutai-abschnitt-NNN.webp` | erledigt, Commit db50fd7 |
| BU-05 | 10 | `bilder/gegensseite-band3/` | `bilder/gegensseite-band3/` | `band3-nomads-abschnitt-NNN.webp` | erledigt, Commit 89f014f |
| BU-06 | 46 | — | `docs/assets/img/` | verkleinern, einbinden, am Handy prüfen (Claude) | wartet auf Claude |

Die restlichen 540 Gegenseiten-Bilder (GX.02) folgen nach demselben Ablauf, ein Akt je Durchgang.

## Regel für alle Abläufe

Was einmal funktioniert, steht als Konzept mit Aufgabenliste in einer `.md` im Git.
Keine KI verlässt sich auf ihr Gedächtnis oder den Chatverlauf.

**Zug an Claude** (30.12.2026): BU-01 bis BU-05 erledigt, BU-06 ist Claudes Schritt.

Web-Kopien erzeugt `python3 tools/bilder_web.py`, danach `python3 tools/baue.py`.
