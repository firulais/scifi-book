"""Welche Spielkarte gehört zu welcher Liste? Liest nur die Kopfzeilen der
Kartendateien (charakterbuch/karten/*.md), braucht also keine Army-Daten.

Kopfzeilen:  Nr: 2
             Listen: Band 1 Mission 1 PanO 150; Band 1 Mission 1 PanO 300
"""
import re
from pathlib import Path

ORDNER = Path(__file__).resolve().parents[2] / "charakterbuch/karten"


def alle_karten():
    out = []
    for q in sorted(ORDNER.glob("*.md")):
        kopf = q.read_text(encoding="utf-8").split("\n## ")[0]
        def feld(k):
            m = re.search(rf"(?m)^{k}: (.+)$", kopf)
            return m.group(1).strip() if m else ""
        out.append({"stem": q.stem, "name": feld("Name"),
                    "nr": int(feld("Nr")) if feld("Nr").isdigit() else None,
                    "listen": [x.strip() for x in feld("Listen").split(";") if x.strip()]})
    return out


def karte_fuer(nr, liste, karten=None):
    """Dateiname (ohne Endung) der Karte für diese Figur in dieser Liste, sonst ""."""
    for k in alle_karten() if karten is None else karten:
        if k["nr"] == nr and liste in k["listen"]:
            return k["stem"]
    return ""


def kurz(listen):
    """["Band 1 Mission 1 PanO 150", …] -> "B1 M1 · B2 M3"."""
    paare = sorted({(int(b), int(m)) for x in listen
                    for b, m in re.findall(r"Band (\d+) Mission (\d+)", x)})
    return " · ".join(f"B{b} M{m}" for b, m in paare)


def pdf_name(name, stem):
    """Jede Ausrüstung hat ihr eigenes PDF: Zusatz -2, -3 aus dem Dateinamen."""
    m = re.search(r"-(\d+)$", stem)
    return name.replace(" ", "-") + (f"-{m.group(1)}" if m else "") + "-Spielkarten-A5.pdf"
