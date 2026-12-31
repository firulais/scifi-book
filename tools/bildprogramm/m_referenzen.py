"""Referenzbilder: docs/assets/img/figur-NN-1.webp je Figur, höchstens max_referenzen."""
from gemeinsam import ROOT, config, als_programm


def run(a):
    bilder = []
    for f in a.get("figuren", []):
        if f.get("nr"):
            p = ROOT / "docs/assets/img" / f"figur-{f['nr']:02d}-1.webp"
            if p.exists():
                bilder.append({"name": f["name"], "datei": str(p.relative_to(ROOT)).replace("\\", "/")})
    a["referenzen"] = bilder[: min(a.get("max_referenzen", config()["max_referenzen"]), config()["max_referenzen"])]


if __name__ == "__main__":
    als_programm(run)
