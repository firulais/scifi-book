# Muse: fehlende Stimmungsbilder Band 4 und 5

Stand 30.12.2026. **Nur diese Aufgabe.** Alles andere macht weiter Claude.

## Ziel

Wie Band 1 bis 3: jeder Abschnitt hat ein eigenes, zur Szene erzeugtes Bild. Es fehlen 918.

| Track | vorhanden | fehlen |
|---|---|---|
| Band 4 PanO | 52 | 228 |
| Band 4 ALEPH | 50 | 230 |
| Band 5 PanO | 50 | 230 |
| Band 5 ALEPH | 50 | 230 |

## Maßstab

- So wie die vorhandenen Bilder `docs/assets/img/band4-*-abschnitt-*.webp` und `band5-*` an den Nummern 1, 7, 13, 19 usw. Vor dem ersten Bild ansehen.
- Warm, farbig, lebendig. Ein Moment, in dem jemand etwas tut, keine Pose, nicht technisch.
- Methode: `bilder/METHODE-BILDER.md`. Referenzen: `bilder/REFERENZEN-BAND45.md`, `bilder/referenzen-band45/`.
- **Nie** Ausschnitte, Zooms oder Umfärbungen aus vorhandenen Bildern und kein Skript, das Dateien „einzigartig“ macht. In `band4-pano` liegen auf den fehlenden Nummern solche Ausschnitte: durch neue Bilder ersetzen.

## Zustände

Vor jedem Prompt den ganzen Abschnitt und die Nachbarabschnitte lesen: Kleidung oder Rüstung, wer lebt, wer anwesend ist. Band 4: Lina ab ihrem Tod (§137) nie mehr lebend, Mara ab §181 in Zivil. Braga 55 mit grauem Dutt, DAK-7 menschengroß, Selin ist eine Frau. Keine Logos, kein lesbarer Text, ganze Köpfe im Bild.

## Ablauf

1. Reihenfolge: Band 4 PanO, Band 4 ALEPH, Band 5 PanO, Band 5 ALEPH, je Akt ein Paket.
2. Erzeugen in 1600×760, Web-Kopie 800×380 nach `docs/assets/img/`, Quelle nach `bilder/abschnitte-band<N>-<track>/abschnitt-NNN.webp`.
3. Jedes Bild selbst ansehen: Ort, Personen, Zustand, Handlung.
4. Prompt und Prüfung je Bild ins Register `bilder/REGISTER-BAND<N>-<TRACK>.md`.
5. **Keine Kontaktbögen** (auch wenn `bilder/METHODE-BILDER.md` sie verlangt). Jedes Paket direkt hochladen und „Zug an Claude“ mit den Nummern melden.
6. Nur nach dem ersten Paket (Band 4 PanO, Akt 1) anhalten, bis unclesrouge „weiter“ sagt. Danach ohne Halt.

## Nicht anfassen

`docs/*.html`, `tools/`, Manuskripte, PDFs und die vorhandenen Szenenbilder. Claude prüft und blendet ein.

## Gleichzeitiges Arbeiten

Claude arbeitet währenddessen im selben Repository weiter.

- Du lädst nur neue Dateien in `docs/assets/img/`, `bilder/abschnitte-band*/` und die Register `bilder/REGISTER-BAND*.md` hoch. Keine andere Datei.
- Vor jedem Hochladen den aktuellen Stand holen (`git pull --rebase`). Nie mit Gewalt pushen, nichts zurücksetzen.
- Bei einem Konflikt anhalten und unclesrouge melden.

## Fehlende Nummern

### Band 4 PanO — `band4/manuskript-pano/`, Dateien `band4-pano-abschnitt-NNN.webp`

- Akt 1: 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 26, 27, 28, 29, 30, 32, 33, 34, 35, 36, 38, 39, 41, 42, 44, 45, 46, 47, 48, 50, 51, 52, 53, 54, 55
- Akt 2: 58, 59, 60, 61, 62, 64, 65, 66, 67, 68, 70, 71, 72, 73, 74, 76, 77, 78, 79, 80, 82, 83, 84, 85, 86, 88, 89, 90, 91, 92, 94, 95, 96, 97, 98, 100, 101, 102, 103, 104, 106, 107, 108, 109, 110, 111
- Akt 3: 114, 115, 116, 117, 118, 120, 121, 122, 123, 124, 126, 127, 128, 129, 130, 132, 133, 134, 135, 136, 138, 139, 140, 141, 142, 144, 145, 146, 147, 148, 150, 151, 152, 153, 154, 156, 157, 158, 159, 160, 162, 163, 164, 165, 166, 167
- Akt 4: 170, 171, 172, 173, 174, 176, 177, 178, 179, 180, 183, 184, 185, 186, 188, 189, 190, 191, 192, 194, 195, 196, 197, 198, 200, 201, 202, 203, 204, 206, 207, 208, 209, 210, 212, 213, 214, 215, 216, 218, 219, 220, 221, 222, 223
- Akt 5: 226, 227, 228, 229, 230, 232, 233, 234, 235, 236, 238, 239, 240, 241, 242, 244, 245, 246, 247, 248, 250, 251, 252, 253, 254, 256, 257, 258, 259, 260, 262, 263, 264, 265, 266, 268, 269, 270, 271, 272, 274, 275, 276, 277, 278, 279

### Band 4 ALEPH — `band4/manuskript-aleph/`, Dateien `band4-aleph-abschnitt-NNN.webp`

- Akt 1: 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 26, 27, 28, 29, 30, 32, 33, 34, 35, 36, 38, 39, 40, 41, 42, 44, 45, 46, 47, 48, 50, 51, 52, 53, 54, 55
- Akt 2: 58, 59, 60, 61, 62, 64, 65, 66, 67, 68, 70, 71, 72, 73, 74, 76, 77, 78, 79, 80, 82, 83, 84, 85, 86, 88, 89, 90, 91, 92, 94, 95, 96, 97, 98, 100, 101, 102, 103, 104, 106, 107, 108, 109, 110, 111
- Akt 3: 114, 115, 116, 117, 118, 120, 121, 122, 123, 124, 126, 127, 128, 129, 130, 132, 133, 134, 135, 136, 138, 139, 140, 141, 142, 144, 145, 146, 147, 148, 150, 151, 152, 153, 154, 156, 157, 158, 159, 160, 162, 163, 164, 165, 166, 167
- Akt 4: 170, 171, 172, 173, 174, 176, 177, 178, 179, 180, 182, 183, 184, 185, 186, 188, 189, 190, 191, 192, 194, 195, 196, 197, 198, 200, 201, 202, 203, 204, 206, 207, 208, 209, 210, 212, 213, 214, 215, 216, 218, 219, 220, 221, 222, 223
- Akt 5: 226, 227, 228, 229, 230, 232, 233, 234, 235, 236, 238, 239, 240, 241, 242, 244, 245, 246, 247, 248, 250, 251, 252, 253, 254, 256, 257, 258, 259, 260, 262, 263, 264, 265, 266, 268, 269, 270, 271, 272, 274, 275, 276, 277, 278, 279

### Band 5 PanO — `band5/manuskript-pano/`, Dateien `band5-pano-abschnitt-NNN.webp`

- Akt 1: 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 26, 27, 28, 29, 30, 32, 33, 34, 35, 36, 38, 39, 40, 41, 42, 44, 45, 46, 47, 48, 50, 51, 52, 53, 54, 55
- Akt 2: 58, 59, 60, 61, 62, 64, 65, 66, 67, 68, 70, 71, 72, 73, 74, 76, 77, 78, 79, 80, 82, 83, 84, 85, 86, 88, 89, 90, 91, 92, 94, 95, 96, 97, 98, 100, 101, 102, 103, 104, 106, 107, 108, 109, 110, 111
- Akt 3: 114, 115, 116, 117, 118, 120, 121, 122, 123, 124, 126, 127, 128, 129, 130, 132, 133, 134, 135, 136, 138, 139, 140, 141, 142, 144, 145, 146, 147, 148, 150, 151, 152, 153, 154, 156, 157, 158, 159, 160, 162, 163, 164, 165, 166, 167
- Akt 4: 170, 171, 172, 173, 174, 176, 177, 178, 179, 180, 182, 183, 184, 185, 186, 188, 189, 190, 191, 192, 194, 195, 196, 197, 198, 200, 201, 202, 203, 204, 206, 207, 208, 209, 210, 212, 213, 214, 215, 216, 218, 219, 220, 221, 222, 223
- Akt 5: 226, 227, 228, 229, 230, 232, 233, 234, 235, 236, 238, 239, 240, 241, 242, 244, 245, 246, 247, 248, 250, 251, 252, 253, 254, 256, 257, 258, 259, 260, 262, 263, 264, 265, 266, 268, 269, 270, 271, 272, 274, 275, 276, 277, 278, 279

### Band 5 ALEPH — `band5/manuskript-aleph/`, Dateien `band5-aleph-abschnitt-NNN.webp`

- Akt 1: 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 26, 27, 28, 29, 30, 32, 33, 34, 35, 36, 38, 39, 40, 41, 42, 44, 45, 46, 47, 48, 50, 51, 52, 53, 54, 55
- Akt 2: 58, 59, 60, 61, 62, 64, 65, 66, 67, 68, 70, 71, 72, 73, 74, 76, 77, 78, 79, 80, 82, 83, 84, 85, 86, 88, 89, 90, 91, 92, 94, 95, 96, 97, 98, 100, 101, 102, 103, 104, 106, 107, 108, 109, 110, 111
- Akt 3: 114, 115, 116, 117, 118, 120, 121, 122, 123, 124, 126, 127, 128, 129, 130, 132, 133, 134, 135, 136, 138, 139, 140, 141, 142, 144, 145, 146, 147, 148, 150, 151, 152, 153, 154, 156, 157, 158, 159, 160, 162, 163, 164, 165, 166, 167
- Akt 4: 170, 171, 172, 173, 174, 176, 177, 178, 179, 180, 182, 183, 184, 185, 186, 188, 189, 190, 191, 192, 194, 195, 196, 197, 198, 200, 201, 202, 203, 204, 206, 207, 208, 209, 210, 212, 213, 214, 215, 216, 218, 219, 220, 221, 222, 223
- Akt 5: 226, 227, 228, 229, 230, 232, 233, 234, 235, 236, 238, 239, 240, 241, 242, 244, 245, 246, 247, 248, 250, 251, 252, 253, 254, 256, 257, 258, 259, 260, 262, 263, 264, 265, 266, 268, 269, 270, 271, 272, 274, 275, 276, 277, 278, 279
