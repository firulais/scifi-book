"""Übersicht der Bilder eines Laufs als eine Datei (lokal, kostet nichts)."""
from gemeinsam import ARBEIT, ROOT


JE_SEITE = 100  # ein JPEG darf höchstens 65500 Pixel hoch sein


def baue(dateien, ziel=None):
    """Bei mehr als JE_SEITE Bildern mehrere Seiten; gibt die erste zurück."""
    if not dateien:
        return None
    ziel = ziel or ARBEIT / "kontaktbogen.jpg"
    if len(dateien) <= JE_SEITE:
        return _seite(dateien, ziel)
    seiten = [_seite(dateien[i:i + JE_SEITE], ziel.with_name(f"{ziel.stem}-{i // JE_SEITE + 1:02d}{ziel.suffix}"))
              for i in range(0, len(dateien), JE_SEITE)]
    return seiten[0]


def _seite(dateien, ziel):
    from PIL import Image, ImageDraw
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
