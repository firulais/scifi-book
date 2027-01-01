#!/usr/bin/env python3
"""Macht aus Muses Quellbildern unter bilder/ die Web-Kopien in docs/assets/img/.
Nur fehlende oder ältere Ziele werden geschrieben: python3 tools/bilder_web.py [--neu]"""
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ZIEL = ROOT / "docs/assets/img"
# Quellordner, Name im Web, Breite
QUELLEN = [("june-neu", "{}", 800), ("missionen45", "{}", 800), ("zeitlinie", "{}", 1200),
           ("gegensseite-band2", "band2-shindenbutai-{}", 800),
           ("gegensseite-band3", "band3-nomads-{}", 800)]

# Stimmungsbilder Band 4/5 aus dem lokalen Bildprogramm; ersetzen die alten Ausschnitte
for _b, _t in [(4, "aleph"), (5, "pano"), (5, "aleph")]:
    QUELLEN.append((f"abschnitte-band{_b}-{_t}", f"band{_b}-{_t}-{{}}", 800))
# Von Civitai unscharf geliefert (01.01.2027): nicht veröffentlichen, neu erzeugen
UNSCHARF = {("abschnitte-band4-aleph", "abschnitt-083"), ("abschnitte-band5-pano", "abschnitt-021"),
            ("abschnitte-band5-pano", "abschnitt-046")}


def veraltet(q, z):
    """Ziel hat ein anderes Seitenverhältnis als die Quelle (alter Querformat-Ausschnitt)."""
    with Image.open(q) as a, Image.open(z) as b:
        return abs(a.width / a.height - b.width / b.height) > 0.03


def main():
    for ordner, muster, breite in QUELLEN:
        for q in sorted((ROOT / "bilder" / ordner).glob("*.webp")):
            z = ZIEL / f"{muster.format(q.stem)}.webp"
            if (ordner, q.stem) in UNSCHARF:
                continue
            if z.exists() and "--neu" not in sys.argv and not (ordner.startswith("abschnitte-") and veraltet(q, z)):
                continue
            bild = Image.open(q).convert("RGB")
            if bild.width > breite:
                bild = bild.resize((breite, round(bild.height * breite / bild.width)), Image.LANCZOS)
            bild.save(z, "WEBP", quality=82, method=6)
            print(z.name)


if __name__ == "__main__":
    main()
