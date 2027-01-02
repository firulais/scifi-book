"""Stimmungsbilder mit falschen Vorlagen neu erzeugen (Liste: neu-namen.json).

vorher:  legt die alten Bilder nach arbeit/alt/ beiseite, damit der Worker sie als offen sieht.
nachher: schreibt die Web-Kopien der neuen Bilder und holt fehlende alte Bilder zurück.
Beides kann beliebig oft laufen: nur Bilder, die noch den alten Stand haben, werden beiseitegelegt.
"""
import hashlib, shutil, sys

from PIL import Image

from gemeinsam import ARBEIT, ROOT, config, lade

ALT = ARBEIT / "alt"


def eintraege():
    for satz, zeilen in lade(__file__.replace("neu_namen.py", "neu-namen.json")).items():
        web = config()["saetze"][satz]["web"]
        for nr, md5 in zeilen.items():
            name = f"abschnitt-{int(nr):03d}.webp"
            yield (f"{satz}-{int(nr):03d}", md5, ROOT / "bilder" / f"abschnitte-{web}" / name,
                   ROOT / "docs/assets/img" / f"{web}-{name}")


def md5(datei):
    return hashlib.md5(datei.read_bytes()).hexdigest() if datei.exists() else None


def verschiebe(von, nach):
    nach.parent.mkdir(parents=True, exist_ok=True)
    if nach.exists():
        nach.unlink()
    shutil.move(str(von), str(nach))


def vorher():
    n = 0
    for name, alt, bild, web in eintraege():
        if md5(bild) not in (alt, None):
            continue  # schon neu
        if bild.exists():
            verschiebe(bild, ALT / bild.relative_to(ROOT))
        if web.exists():
            verschiebe(web, ALT / web.relative_to(ROOT))
        roh = ARBEIT / "roh" / name  # sonst nimmt der Worker das alte Rohbild wieder
        if roh.exists() and not (ARBEIT / "arbeit" / f"{name}.json").exists():
            ziel = ALT / "roh" / name
            shutil.rmtree(ziel, ignore_errors=True)
            verschiebe(roh, ziel)
        n += 1
    print(f"{n} Bilder sind neu zu erzeugen.")


def nachher():
    neu = offen = 0
    for _, alt, bild, web in eintraege():
        if not bild.exists():
            for datei in (bild, web):
                sicherung = ALT / datei.relative_to(ROOT)
                if sicherung.exists() and not datei.exists():
                    datei.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(sicherung, datei)
            offen += 1
        elif md5(bild) == alt:
            offen += 1
        else:
            with Image.open(bild) as quelle:
                klein = quelle.convert("RGB")
            if klein.width > 800:
                klein = klein.resize((800, round(klein.height * 800 / klein.width)), Image.LANCZOS)
            web.parent.mkdir(parents=True, exist_ok=True)
            klein.save(web, "WEBP", quality=82, method=6)
            neu += 1
    print(f"{neu} Bilder neu, {offen} noch mit dem alten Stand.")


if __name__ == "__main__":
    {"vorher": vorher, "nachher": nachher}[sys.argv[1]]()
