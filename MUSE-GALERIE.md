# Muse: Galerie und Weiterarbeit

Die Web-Galerie ist `docs/galerie.html`. Sie wird aus den Seiten und Bildordnern erzeugt, nie von Hand ändern.

## Ablauf beim Hochladen freigegebener Bilder

1. Arbeiten wie bisher: erzeugen, Kontaktbogen, Freigabe durch unclesrouge.
2. Vor dem Hochladen `git pull` auf `main`.
3. Nur freigegebene Bilder nach `docs/assets/img/` legen, mit den bisherigen Namen:
   - `band4-pano-abschnitt-NNN.webp`, `band4-aleph-abschnitt-NNN.webp`, `band5-pano-...`, `band5-aleph-...`
   - `figur-NN-1.webp` (Blatt), `-2` (Szene), `-3` (Freizeit)
4. `python3 tools/baue_galerie.py`
5. Bilder und `docs/galerie.html` zusammen committen und pushen.

Ersetzte Bilder mit gleichem Namen erscheinen von selbst. Der Menüpunkt kommt aus `assets/app.js` und `assets/nav.js`, diese Zeilen nicht entfernen.

Band 4 ALEPH und Band 5: neue Abschnittsbilder stehen nach Schritt 4 in der Galerie, im Roman erst, wenn die Romanseite sie einbindet.
