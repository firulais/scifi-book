# Playable Books Human Sphere

Eine Science-Fiction-Reihe zum **Lesen, Hören und Spielen**. Du entscheidest, wen Mara Voss rettet und wer zurückbleibt.

**➜ [Hier geht es zu den Büchern](https://firulais.github.io/scifi-book/)**

Gratis, nicht kommerziell, auf Deutsch, für Erwachsene. Autor: **unclesrouge**.

## Worum geht es?

Die Geschichten spielen in der Welt des Tabletop-Spiels *Infinity*. Mara Voss ist Leutnantin bei PanOceania, einer der großen Mächte. Du musst weder das Spiel noch die Welt kennen.

| Band | Titel | Worum es geht | Zwei Sichtweisen | Lesen |
|---|---|---|---|---|
| 1 | Open or Burn | Im Hafen steht ein warmer Container. | PanO, Shasvastii | [PanO](https://firulais.github.io/scifi-book/roman.html) · [Shasvastii](https://firulais.github.io/scifi-book/roman-shasvastii.html) |
| 2 | Paper Flag | Eine neue Armee will anerkannt werden. | PanO, Shindenbutai | [PanO](https://firulais.github.io/scifi-book/roman2.html) · [Shindenbutai](https://firulais.github.io/scifi-book/roman2-shindenbutai.html) |
| 3 | Two Lieutenants | Eine Liste mit vierzehn Namen. Der fünfzehnte fehlt. | Gäste, Nomads | [Gäste](https://firulais.github.io/scifi-book/roman3.html) · [Nomads](https://firulais.github.io/scifi-book/roman3-nomads.html) |
| 4 | No Orders | Raketen auf den Kai, und es gibt keinen Befehl. | PanO, ALEPH | [PanO](https://firulais.github.io/scifi-book/roman4.html) · [ALEPH](https://firulais.github.io/scifi-book/roman4-aleph.html) |
| 5 | The Licence | Jemand will eine Zeugin tot sehen. | PanO, ALEPH | [PanO](https://firulais.github.io/scifi-book/roman5.html) · [ALEPH](https://firulais.github.io/scifi-book/roman5-aleph.html) |

Jedes Buch hat 280 Abschnitte in fünf Akten. „Zwei Sichtweisen“ heißt: Du kannst dieselbe Zeit mit einer anderen Gruppe erleben.

## So funktioniert es

- **Entscheiden:** Am Ende eines Abschnitts wählst du, wie es weitergeht.
- **Würfeln:** Manchmal musst du eine Herausforderung bestehen. Du würfelst mit einem 20-seitigen Würfel, auf der Webseite oder mit deinem eigenen.
- **Spielstand:** Die Webseite merkt sich, was du mitnimmst. Im PDF schreibst du es selbst auf.
- **Missionen:** Nach jedem Akt kannst du die Ereignisse mit Spielfiguren am Tisch nachspielen. Das Buch funktioniert auch ohne.

## Was es noch gibt

- **Hören:** Hörbücher mit Computerstimmen, auf der Startseite bei jedem Band. Für Shindenbutai und Nomads gibt es keine. Nach Textänderungen kann der Ton noch dem älteren Text folgen.
- **PDF:** Romane, Missionsbücher und Charakterbuch zum Herunterladen.
- [Figuren](https://firulais.github.io/scifi-book/charaktere.html) · [Galerie](https://firulais.github.io/scifi-book/galerie.html) · [Zeitlinie](https://firulais.github.io/scifi-book/zeitlinie.html)

## Hinweis

Dies ist ein **inoffizielles Fan-Projekt**. *Infinity* gehört Corvus Belli. Es besteht keine Verbindung zum Hersteller. Text, Figuren und Bilder der Reihe sind eigene; offizielle Logos, Artworks und Regeltexte werden nicht verwendet.

---

# Für alle, die selbst bauen

Alle Texte liegen als einfache Textdateien (`.md`) vor. Daraus entstehen Webseite, PDFs und Hörbücher. Gebaut wird unter Windows per Doppelklick.

## Voraussetzungen

- Git und Python 3.12 (`winget install Python.Python.3.12`)
- Für Hörbücher zusätzlich ffmpeg (`winget install Gyan.FFmpeg`)
- Die benötigten Python-Pakete installieren die Dateien bei Bedarf selbst. Nur für `build_web.bat` muss Pillow schon da sein (`pip install pillow`).

## Die .bat-Dateien

`build_…` baut nur, `publish_…` stellt online, `new_…` legt Neues an, `start_…` startet.

| Datei | Was sie tut |
|---|---|
| `publish_all.bat` | wirklich alles: Ton, PDFs, Webseite, dann hochladen (läuft lange) |
| `publish_web.bat` | Webseite bauen und hochladen |
| `publish_pdf.bat` | PDFs und Webseite bauen und hochladen |
| `publish_hoerbuch.bat` | Hörbücher bauen und hochladen |
| `publish.bat` | nur hochladen, was schon gebaut ist |
| `build_web.bat` | nur die Webseite bauen |
| `build_pdf.bat` | alle PDFs bauen |
| `build_romane.bat` | nur die Romane als PDF, auch nur ein Band: `build_romane.bat band5` |
| `build_missionsbuecher.bat` | nur die Missionsbücher, auch je Band |
| `build_charakterbuch.bat` | nur das Charakterbuch als PDF |
| `build_bilder_web.bat` | Bilder für die Webseite verkleinern |
| `build_karten.bat` | Spielkarten bauen |
| `new_karte.bat` | eine Spielkarte anlegen |
| `new_karte_alle.bat` | alle Spielkarten anlegen |
| `build_hoerbuch.bat` | Hörbuch-Menü, auch direkt: `build_hoerbuch.bat check` |
| `build_hoerbuch_alle.bat` | alle Hörbücher über Nacht, nur bauen |
| `start_player.bat` | Hörbuch lokal anhören |
| `build_release.bat` | ZIP-Paket unter `release/`, ohne Upload |

Gemeinsame Schritte stehen in `tools/bat/`.

## Wo was liegt

| Ordner | Inhalt |
|---|---|
| `band1/` bis `band5/`, `band1-shasvastii/` | Romantexte (`manuskript*/akt1.md` bis `akt5.md`) und Arbeitsunterlagen je Band |
| `baende/` | `band.json` und Konzepte je Band |
| `missionsbuch/`, `missionsbuch-band2/` bis `-band5/` | Missionsbücher |
| `charakterbuch/` | Figuren und Spielkarten |
| `inhalt/` | Startseite, Zeitlinie, Bildunterschriften, Listen |
| `wissen/` | gültige Regeln und Anleitungen |
| `tools/` | Bau- und Prüfprogramme |
| `docs/` | fertige Webseite und PDFs. Nicht von Hand ändern. |

Die Startseite wird in `inhalt/STARTSEITE.md` gepflegt. Lizenzen: `LICENSE`, `LICENSE-TEXTE`, `NOTICE`.

## Nach Textänderungen

1. `python tools/pruefe_graph.py` prüft die Sprünge zwischen den Abschnitten.
2. `python tools/pruefe_wiederholung.py` findet Abschnitte mit ähnlichem Wortlaut.
3. Bauen und veröffentlichen.

## Neue Bände

- Schreibregeln: [`wissen/KONZEPT-LESBARKEIT.md`](wissen/KONZEPT-LESBARKEIT.md) (verständlich ohne Vorwissen, keine Wiederholungen)
- Eindeutige Namen: [`wissen/KONZEPT-NAMEN-EINDEUTIG.md`](wissen/KONZEPT-NAMEN-EINDEUTIG.md)
- Bauen: [`wissen/KONZEPT-BAT.md`](wissen/KONZEPT-BAT.md). Ein neuer Band bekommt keine eigene .bat.
- Hörbuch: [`wissen/README-HOERBUCH.md`](wissen/README-HOERBUCH.md)

