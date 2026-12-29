# Konzept Bildstil: eine Geschichte in einem Bild

Stand 29.12.2026. Grundlage ist das Zhou-Wei-Bild, das Rinaldo als richtig
abgenommen hat ("Das ist es").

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

## Arbeitsweise

- Vor dem Prompt den Eintrag der Figur in `charakterbuch/CHARAKTERBUCH.md`
  lesen. Geschlecht und Alter von dort, nicht aus alten Bildern.
- Erst ein Bild je Figur zeigen, nach der Freigabe die weiteren.
- Jeden verwendeten Prompt mit den Vorlagen im Register speichern und ins Git
  hochladen.
- Keine zusätzlichen Listen mit Ausrüstungsdetails in den Prompt. Das hat die
  Bilder technisch wirken lassen.

## Noch offen

Das Rezept ist an **einem Szenenbild** erprobt. Für Referenzblatt und
Freizeitbild gibt es noch keinen abgenommenen Prompt in diesem Stil.
