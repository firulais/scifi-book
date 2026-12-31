"""Übersicht der Bilder eines Laufs als eine Datei (lokal, kostet nichts)."""
from gemeinsam import ARBEIT, ROOT


def baue(dateien, ziel=None):
    from PIL import Image, ImageDraw
    if not dateien:
        return None
    ziel = ziel or ARBEIT / "kontaktbogen.jpg"
    b, h, spalten = 320, 480, 5
    bogen = Image.new("RGB", (b * spalten, (h + 24) * ((len(dateien) + spalten - 1) // spalten)), "white")
    stift = ImageDraw.Draw(bogen)
    for i, datei in enumerate(dateien):
        x, y = (i % spalten) * b, (i // spalten) * (h + 24)
        with Image.open(ROOT / datei) as bild:
            bild = bild.convert("RGB")
            bild.thumbnail((b, h))
            bogen.paste(bild, (x, y))
        stift.text((x + 4, y + h + 6), datei.split("/", 1)[-1], fill="black")
    ziel.parent.mkdir(parents=True, exist_ok=True)
    bogen.save(ziel, quality=85)
    return ziel
