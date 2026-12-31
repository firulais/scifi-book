"""Nächsten offenen Abschnitt holen. Offen = weder Zieldatei noch Web-Bild vorhanden."""
from gemeinsam import ROOT, config, register_zeilen, als_programm


def offene(satz, von=1, bis=999):
    web = config()["saetze"][satz]["web"]
    _, zeilen = register_zeilen(satz)
    for nr in sorted(zeilen):
        if not von <= nr <= bis:
            continue
        datei = zeilen[nr]["Datei"].strip("`")
        if (ROOT / datei).exists():
            continue
        if (ROOT / "docs/assets/img" / f"{web}-abschnitt-{nr:03d}.webp").exists():
            continue
        yield nr


def run(a):
    _, zeilen = register_zeilen(a["satz"])
    z = zeilen[a["nummer"]]
    a["abschnitt"] = {"akt": int(z["Akt"]), "datei": z["Datei"].strip("`"), "zeile": z}


if __name__ == "__main__":
    als_programm(run)
