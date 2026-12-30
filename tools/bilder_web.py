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


def main():
    for ordner, muster, breite in QUELLEN:
        for q in sorted((ROOT / "bilder" / ordner).glob("*.webp")):
            z = ZIEL / f"{muster.format(q.stem)}.webp"
            if z.exists() and "--neu" not in sys.argv:
                continue
            bild = Image.open(q).convert("RGB")
            if bild.width > breite:
                bild = bild.resize((breite, round(bild.height * breite / bild.width)), Image.LANCZOS)
            bild.save(z, "WEBP", quality=82, method=6)
            print(z.name)


if __name__ == "__main__":
    main()
