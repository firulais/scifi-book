# Vorschläge für Muse: Band 1, Akt 1, Abschnitt 1

Datei: `band1/manuskript/akt1.md`, `## 1`. Die Würfelregel steht darüber.

**Status:** Vorschläge. Rinaldos Text, erst nach seiner Freigabe ändern. Die Formulierungen sind Muster, Ton und Stimme beibehalten. Nichts an Tomas' Dialog ändern, außer unten angeführt.

## 1. Erklärblock kürzen

Der Absatz „Acontecimento war eine grüne, nasse Welt …“ hält die Szene an, während das Telefon läutet. Ersetzen durch:

> Ihr Comlog hatte ein Talent für solche Abende. Es wusste, wo sie war und wem sie schrieb, und es fragte nie, ob sie gerade Schwester oder Leutnantin sein wollte.

Porto Azul dafür in den ersten Satz holen: „Der Regen in Porto Azul roch nach heißem Asphalt und nach Blüten, die es auf der Erde nicht gab.“ Prüfen, ob Acontecimento und Neoterra später genug erklärt werden.

## 2. Dienstmarke vorbereiten

Sie taucht erst kurz vor der Wahl auf. Im zweiten Absatz ergänzen:

> Ihre Finger lagen an der Dienstmarke ihres Vaters in der Jackentasche, wie immer, wenn sie wartete.

Später: „Mara spürte die Marke, kalt durch den Stoff.“

## 3. Selin in der Szene nennen

„Die Ärztin sagt, es wird besser.“ ersetzen durch „Selin sagt, es wird besser.“ Danach:

> Der Name traf sie noch immer. Von allen Ärztinnen der Stadt behandelte ihn ausgerechnet die, die Mara verlassen hatte.

Dann Wahl [4] kürzen: „In die Klinik zurückgehen und Selin suchen.“ Wahl [3] und die Abschnitte 4 und 5 auf Widersprüche prüfen.

## 4. Würfelregel (entschieden)

- Über Abschnitt 1: „Gespräche, Informationen und zusätzliche Figuren senken die Zielzahl.“ ersetzen durch: „Gewürfelt wird W20 ≤ WIP der Figur; jeder Vorteil gibt +3, höchstens +6, je Alarmstufe über 1 gilt −3.“
- Im Roman selbst stehen weiter Proben wie „W20 gegen 11/12/13“, auch in anderen Akten, Bänden, der Shasvastii-Fassung und den Hörbuch-Manuskripten. Alle nach `MUSE-ANLEITUNG-WUERFELPROBEN.md` umstellen. Suche:

```
git grep -nE "Zielzahl|W20 gegen" -- 'band*' tools
```

## Danach

HTML und PDF neu bauen. Geänderte Abschnitte auch im Hörbuch neu erzeugen.
