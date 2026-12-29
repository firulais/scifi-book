# Bilder-Register Band 2 „Paper Flag“ Akt 3 Abschnitte 125–128

Stand 2026-12-28. Quelle: `band2/manuskript/akt3.md` §§125–128, `bilder/PROMPT-PROFILE.md`. Stil: farbige Anime-realistische Sci-Fi-Illustration, Shinju/Wüste, eigene Figuren, kein Text, keine Logos (Holztafeln, Akten, Banner leer). Ablage `bilder/abschnitte-band2/`, WebP max. 1000 px, Qualität 80, PIL-konvertiert und per PIL wieder geöffnet/geprüft (`verify()`). Nicht hochgeladen.

| Abschnitt | Datei | Szene | Referenzbilder | Maße | Bytes | SHA-256 (Anfang) |
|---|---|---|---|---|---|---|
| 125 | `abschnitt-125.webp` | Nachmittag im Lager: Mara vor dem Schrein aus Munitionskisten mit leeren Holztafeln, Kerzen, Räucherrauch und Lazarettkräutern, Yuna kommt mit Warnung von hinten, Zelte, Pumpe und Mesas | `referenz/mara-voss.webp`, `referenz/yuna-kisaragi.webp` | 1000×563 | 132012 | 963ea27cf212dd9e |
| 126 | `abschnitt-126.webp` | Büro-Konfrontation: Reiko mit geschlossener leerer Akte hinter dem Schreibtisch, Mara gegenüber, dazwischen Lazarett-Hologramm mit leerem Bett, Wüstenlager vor dem Fenster | `referenz/reiko-amamiya.webp`, `referenz/mara-voss.webp` | 1000×563 | 66560 | 5bbb4cbdd203092d |
| 127 | `abschnitt-127.webp` | Shoheis Lehmhaus am Feldrand: Mara an der Tür bei Akiko mit Teetasse und Enkel, Lina sichert den Weg, Denis die Wasserleitung, Shohei in den Reihen mit Erde in den Händen, Siedler mit Eimern, Militärpolizei fern auf dem Weg | `referenz/mara-voss.webp`, `referenz/lina-park.webp`, `referenz/denis-adeyemi.webp`, `referenz/shohei-iwata.webp` (Akiko/Enkel ohne Referenz) | 1000×563 | 147766 | cafb9a7815673fbf |
| 128 | `abschnitt-128.webp` | Vor dem Kommandantenzelt: Kenjiro in weiß-roter Hatamoto-Rüstung gießt exakt Tee ein, Mara sitzt gegenüber und hört zu, leere Banner, Zelte und Mesas | `referenz/kenjiro-sato.webp`, `referenz/mara-voss.webp` | 1000×563 | 116586 | d110eeb929108895 |

## Prüfung

- Genau 4 Bilder erzeugt (125–128), Sichtprüfung aller vier: Szenen entsprechen den Abschnitten, kein lesbarer Text, keine Logos.
- PIL: Originale 2048×1152 → 1000×563, RGB, WebP Q80; alle vier Dateien per PIL erneut geöffnet, `verify()` und `load()` bestanden, max. Kante 1000 px.
- Rohgenerierungen nach Konvertierung entfernt; maßgeblich sind nur die vier `abschnitt-*.webp`.
- Nicht hochgeladen, kein Commit.
