#!/usr/bin/env python3
"""tools/hoerbuch/figuren.json (Figurenkästen Band 1, Hörbuch) aus CHARAKTERBUCH.md nachziehen.
Nur die Texte vorhandener Felder; Nummern, Namen und Bilder bleiben."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PFAD = ROOT / "tools/hoerbuch/figuren.json"


def angleichen():
    buch = (ROOT / "charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8")
    t = re.split(r"^## (\d+)\. .+$", buch, flags=re.M)
    teile = {int(t[i]): t[i + 1] for i in range(1, len(t), 2)}
    figuren = json.loads(PFAD.read_text(encoding="utf-8"))
    anders = []
    for f in figuren:
        felder = {}
        for m in re.finditer(r"^\*\*([^*\n]+?):\*\*[ \t]*(.+)$", teile.get(f["nr"], ""), flags=re.M):
            felder[m[1].split(" — ")[0].strip()] = m[2].strip()
        for k, alt in f["abschnitte"].items():
            neu = felder.get(k)
            if neu and neu != alt:
                anders.append((f["nr"], k, alt, neu))
                f["abschnitte"][k] = neu
    if anders:
        PFAD.write_text(json.dumps(figuren, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return anders


if __name__ == "__main__":
    a = angleichen()
    print(len(a), "Felder nachgezogen")
