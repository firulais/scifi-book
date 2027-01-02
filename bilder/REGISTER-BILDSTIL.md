# Register Bildstil — Prompts und Vorlagen

Stand 2026-12-29. Zweig `konzept-missionen-spielbar`; Freigegebenes kommt auf `main`. Grundlage: `MUSE-KONZEPT-BILDSTIL.md`.

## Regel (unclesrouge, 2026-12-29)

1. Für jede Figur ihr Referenzbild anhängen, nur für die Identität.
   Vorher Geschlecht und Alter im `charakterbuch/CHARAKTERBUCH.md` prüfen.
2. Prompt kurz: wer, wo, was gerade passiert, was auf dem Spiel steht.
3. Stil immer: „Farbige Anime-Sci-Fi-Illustration, saubere Linien, satte
   Fraktionsfarben, leuchtend und lebendig."
4. Wetter und Licht passen zur Szene. Nicht alles sonnig, nicht alles düster.
5. Bewegung und Blickfang: Wind, Regen, etwas, das leuchtet oder das jemand
   verbirgt.
6. Keine Listen mit Ausrüstungsdetails. Gestaltung dem Generator lassen.
7. Drei Varianten erzeugen und zeigen. Beim Nachbessern nur einen Punkt
   ändern: „alles andere bleibt genau so".

Jeder Prompt wird mit den Vorlagen hier gespeichert.

## 2026-12-29 — Generalin Sofia Andrade (Figur 32)

- Prüfung CHARAKTERBUCH.md: Frau, 60, PanOceania Oberkommando Neoterra.
- Vorlage (nur Identität): `figur-32-1.webp`
  (lokal `html/assets/img/figur-32-1.webp`, Referenzblatt auch
  `bilder/referenz/sofia-andrade.webp`).
- Generator: `media.image_gen`, drei Varianten, gleicher Prompt.
- Status: **Variante 1 freigegeben** (unclesrouge, 2026-12-29). Varianten 2 und 3 verworfen. Auf unclesrouges Anweisung 2026-12-29 auf `main` hochgeladen und als `docs/assets/img/figur-32-2.webp` (Stimmungsbild im Charakterbuch) eingebaut; Quelle lokal `bilder/stimmung/sofia-andrade-stimmung.webp`.

Prompt im Wortlaut:

> Farbige Anime-Sci-Fi-Illustration, saubere Linien, satte Farben,
> leuchtend und lebendig. Das angehängte Bild nur für die Identität:
> Generalin Sofia Andrade, eine Frau, sichtbar 60. Allein vor
> Morgengrauen auf einer Terrasse hoch über dem Hafen von Porto Azul,
> Wind zerrt an ihrer Uniform. Vor ihr schwebt eine leuchtende
> Holo-Tabelle, Porto Azul nur ein Punkt darin. Sie entscheidet gerade,
> ob sie den Befehl unterschreibt, der Mara opfert, oder ihn löscht,
> bevor das ALEPH-Audit erwacht. Kein Text, keine Logos.

Varianten (lokal bei Muse, nicht im Git):

1. `media-generation-farbige-anime-sci-fi-illustrat-0-6b00a257-38db-4fdd-a5e7-53f24f995113.webp`
2. `media-generation-farbige-anime-sci-fi-illustrat-0-b6ee8e46-eae2-454f-b23b-a23ff56f5482.webp`
3. `media-generation-farbige-anime-sci-fi-illustrat-0-73916b9c-4ef3-444a-86d8-b341a1f6daed.webp`

Prüfung: alle drei Frau, sichtbar um 60, graues Haar, blau-weiße Uniform.
Kleine Pseudo-Schrift/Unterschriften in den Holo-Flächen (Variante 1 und 3),
Dokumentlinien in Variante 2 — bei Freigabe ggf. ein Punkt nachbessern.

## Korrektur 2026-12-29 — Stilzeile wörtlich

unclesrouge: „Erinne dich an deine Stil Zeile". Maßstab ist der Titelbild-Prompt:

> Farbige Anime-Sci-Fi-Illustration, saubere Linien, satte
> Fraktionsfarben, leuchtend und lebendig. Hafen auf
> Acontecimento im Regen, der Abendhimmel bricht rosa durch.
> Mara und Sshae Rücken an Rücken, Ithil lugt hinter Mara
> hervor, Vorn wartet hinten. Vorne eine leuchtende Phiole.
> Mach daraus ein Titelbild, das man sofort lesen will.
> Kein Text, keine Logos.

Also **satte Fraktionsfarben**, nicht nur „satte Farben" (so stand es im
Andrade-Prompt oben, der bleibt als Verlauf wörtlich stehen). Ab jetzt
immer die Stilzeile mit Fraktionsfarben.

## Freigabe 2026-12-29 — Andrade Variante 1

unclesrouge hat Variante 1 freigegeben:
`media-generation-farbige-anime-sci-fi-illustrat-0-6b00a257-38db-4fdd-a5e7-53f24f995113.webp`
(lokal bei Muse). Einbau/Upload auf `main` auf seine Anweisung erfolgt (siehe oben).

## Vorlagen aus den Infinity-Büchern (unclesrouge, 2026-12-29)

Gilt für Muse und Claude (`CLAUDE-BILDREFERENZEN.md` im Zweig
`konzept-missionen-spielbar`):

- Charakterbild: passende Abbildung aus den Büchern mitgeben, für
  Einheit, Rüstung und Kleidung der Fraktion.
- Stimmungsbild: Buchabbildung für Ort oder Situation UND für jede
  Figur im Bild ihr Charakter-Referenzblatt.
- Freizeitbild: Referenzblatt der Figur, wenn es zum Ort etwas im
  Buch gibt, auch das.
- Bei jeder Vorlage sagen, wofür sie ist: Blatt = nur Aussehen der
  Person, Buch = nur Welt, Architektur, Ausrüstung.
- Nichts aus dem Buch nachmalen, keine offiziellen Figuren, Logos
  oder Schrift. Buchseiten nie ins Git, nur Buch und Seite notieren.
- Fehlt ein Buch: unclesrouge fragen. Nichts erfinden.
- Prompt weiterhin kurz, drei Varianten.
