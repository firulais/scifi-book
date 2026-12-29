# Konzept Bildstil: eine Geschichte in einem Bild

Stand 29.12.2026. Grundlage sind zwei von Rinaldo abgenommene Bilder:
Zhou Wei ("Das ist es") und das nachgestellte Titelbild.

| Maßstab (nur Stimmung) | Ergebnis |
|---|---|
| ![Maßstab](konzept-bilder/stil-massstab.webp) | ![Zhou Wei](konzept-bilder/stil-beispiel-zhou-wei.webp) |

## Das Rezept

1. **Zwei Vorlagen mit getrennten Aufgaben.**
   - Vorlage 1 = Maßstab: nur Stimmung, Licht, Wetter, Spannung, Malweise.
     Ausdrücklich dazuschreiben: keine Figuren, Posen oder Gegenstände kopieren.
   - Vorlage 2 = Referenz: nur die Identität der Figur.
2. **Eine Szene, keine Pose.** Was tut die Figur gerade, und was steht auf dem
   Spiel? Der Augenblick vor einer Entscheidung.
3. **Zwei oder drei Dinge aus der Figurenbeschreibung erzählen die Geschichte.**
   Bei Zhou Wei: versiegelter Brief (versteckt), Jade-Knopf, Mei-Lin als
   Silhouette im Fenster.
4. **Wetter und Licht folgen dem inneren Konflikt.** Bei ihm Regen und Dämmerung.
   Nicht jedes Bild braucht Regen, aber keines Postkartensonne ohne Grund.
5. **Hintergrund erzählt mit**, bleibt unscharf: Hafen, Kräne, Drohne.

## Gerüst für den Prompt

In spitzen Klammern steht, was je Figur neu ist.

```
Create a new portrait-orientation scene illustration. Use the first image ONLY
as the standard for mood, light, weather, tension and painterly rendering - do
not copy its characters, poses or objects. Use the second image ONLY for the
identity of <the person>: <age, hair, face, clothing>.

Scene, a story in one image: <place, time, weather>. <Name>, <role>, <what
they are doing right now>. <Two or three story objects and how they are held
or hidden>. Behind, out of focus: <background that adds to the story>.
Expression: <the inner conflict>. Tension without action: the moment before
<decision>.

Rendering like the first image: richly detailed hand-drawn anime-realistic
sci-fi illustration, cinematic light, weather and light fitting the figure's
inner conflict, no postcard brightness. Full figure, head fully in frame.
No text, no logo, no brand marks, no readable signs.
```

## Das Original (Zhou Wei, wörtlich)

Vorlagen: `1000131403_2_w4oo.webp` (Maßstab),
`bilder/korrektur-37-warm/zhou-wei-referenz-warm.webp` (Referenz).
Generator laut Muse: `media.image_gen`.

> Create a new portrait-orientation scene illustration. Use the first image ONLY as the standard for mood, light, weather, tension and painterly rendering — do not copy its characters, poses or glowing canister. Use the second image ONLY for the identity of the man: the same adult man, about 40, black tousled hair, light stubble, calm watchful face, elegant dark-green high-collar suit.
>
> Scene, a story in one image: rainy dusk in the harbour of Porto Azul. Zhou Wei, a Yu Jing state-security shadow, stands alone under a dripping café awning across a wet street, watching a warmly lit shop window far behind him where a woman's silhouette moves between tea shelves — he does not go in. In one hand, held low against his leg so nobody sees it, a sealed family letter; between the fingers of the other hand a small round jade button that does not belong to him. His dark-green suit is rain-darkened at the shoulders, raindrops on the fabric, wet stone and puddles reflecting amber café light and cold blue harbour lights. Behind him, out of focus: harbour cranes, container stacks, a ship's lights in mist, one small surveillance drone passing high above with a thin searchlight that has not found him. His expression: polite, still, torn between family honour and a state order — protection and possible arrest in one person. Tension without action: the moment before he decides whether to deliver the warning letter or report her.
>
> Rendering like the first image: richly detailed hand-drawn anime-realistic sci-fi illustration, cinematic dusk light, rain streaks, wet reflections, deep blue-grey shadows against warm amber and jade-green accents, weather and light fitting the figure's inner conflict, NOT warm and sunny, no postcard brightness. Full figure, head fully in frame, adult man clearly male. No text, no logo, no brand marks, no readable signs.

## Zweiter Beweis: das Titelbild (kurzer Prompt)

![Titelbild nachgestellt](konzept-bilder/stil-beispiel-titel.webp)

Von Rinaldo als "viel besser" abgenommen. Vorlagen in dieser Reihenfolge, nur
für die Identität: figur-01-1 (Mara), figur-06-1 (Sshae), figur-08-1 (Ithil),
figur-07-1 (Vorn). Ob beim erfolgreichen Lauf zusätzlich das Original als
fünftes Bild (nur Licht und Farben) dabei war, ist nicht festgehalten.

```
Farbige Anime-Sci-Fi-Illustration, saubere Linien, satte Fraktionsfarben,
leuchtend und lebendig. Hafen auf Acontecimento im Regen, der Abendhimmel
bricht rosa durch. Mara und Sshae Rücken an Rücken, Ithil lugt hinter Mara
hervor, Vorn wartet hinten. Vorne eine leuchtende Phiole. Mach daraus ein
Titelbild, das man sofort lesen will. Kein Text, keine Logos.
```

Mögliche Ergänzung, wenn Mara den Betrachter ansehen soll: "Mara blickt über
die Schulter direkt den Betrachter an. Alles andere bleibt genau so."

**Lehre:** Kurz schreiben, Stimmung und Geschichte nennen, die Gestaltung dem
Generator lassen. Mehrere Varianten erzeugen lassen.

## Unsere Fehlversuche

| Was wir gemacht haben | Was herauskam | Künftig |
|---|---|---|
| Ausrüstungsliste vorgegeben: Nähte, Leuchtakzente, Geräte | ![technisch](konzept-bilder/fehlversuch-technisch.webp) Korrekt, aber leblos | Keine Detaillisten |
| Enge Vorgaben nur zu Alter, Stil "wie figur-02" | ![halbrealistisch](konzept-bilder/fehlversuch-halbrealistisch.webp) Halbrealistisch, nur Porträts | Vorlage anhängen statt Stil beschreiben |
| "warm, farbig, lebendig" verlangt | ![nur warm](konzept-bilder/fehlversuch-nur-warm.webp) Schön, aber fast überall Sonnenuntergang und posierende Figuren | Licht folgt der Szene und dem Konflikt |
| Titelbild genau beschrieben: "tiefes Blau, kalter Nebel" | ![zu dunkel](konzept-bilder/fehlversuch-titel-zu-dunkel.webp) Technisch sauber, dunkel und schwer | Nicht jede Farbe vorschreiben |

Weitere Fehler aus dem Abend:

- **Falsche Referenzblätter** (Selin als Mann, Zhou Wei als Frau) vererben sich
  in jedes Bild. Blätter gegen das CHARAKTERBUCH.md prüfen.
- **Nur das Falsche genannt:** Beim Nachbessern ging Richtiges verloren. Immer
  "alles andere bleibt genau so" dazuschreiben.

## Vorlagen aus den Infinity-Büchern

| Bildart | Vorlage mitgeben | Aufgabe der Vorlage |
|---|---|---|
| Charakterblatt | passende Abbildung aus den Büchern | Einheit, Rüstung, Ausrüstung, Kleidung der Fraktion |
| Stimmungsbild | Referenzblatt jeder Figur im Bild, dazu Buchabbildung zu Ort oder Situation | Blatt: nur Identität. Buch: nur Welt, Architektur, Technik |
| Freizeitbild | Referenzblatt der Figur, bei Bedarf Buchabbildung zum Ort | wie oben |

- Jede Vorlage bekommt im Prompt ihre Aufgabe genannt ("nur für ...").
- Die Buchbilder geben die Welt vor. Sie werden nicht nachgemalt: keine
  übernommene Komposition, keine offiziellen Figuren, Logos oder Schriftzüge.
- Buchseiten und Ausschnitte daraus kommen nicht ins Git. Notiert werden nur
  Buch und Seite.
- Fehlt ein Buch oder eine passende Abbildung, sagen statt erfinden.

## Arbeitsweise

- Vor dem Prompt den Eintrag der Figur in `charakterbuch/CHARAKTERBUCH.md`
  lesen. Geschlecht und Alter von dort, nicht aus alten Bildern.
- Erst ein Bild je Figur zeigen, nach der Freigabe die weiteren.
- Jeden verwendeten Prompt mit den Vorlagen im Register speichern und ins Git
  hochladen.
- Keine zusätzlichen Listen mit Ausrüstungsdetails in den Prompt. Das hat die
  Bilder technisch wirken lassen.

## Noch offen

Erprobt sind **ein Szenenbild** (Zhou Wei) und **ein Titelbild**. Für
Referenzblatt und Freizeitbild gibt es noch keinen abgenommenen Prompt.
