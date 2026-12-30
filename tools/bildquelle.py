"""Quellbilder unter bilder/ fehlen im Repository: veröffentlichte Fassung nehmen."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "docs/assets/img"
_figuren = None


def _figurenbilder():
    global _figuren
    if _figuren is None:
        _figuren, nr, k = {}, 0, 0
        for zeile in (ROOT / "charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8").split("\n"):
            m = re.match(r"## (\d+)\. ", zeile)
            if m:
                nr, k = int(m.group(1)), 0
            b = re.match(r"!\[[^\]]*\]\(\.\./(bilder/[^)]+)\)", zeile)
            if b:
                k += 1
                _figuren[b.group(1)] = IMG / f"figur-{nr:02d}-{k}.webp"
    return _figuren


def quelle(pfad):
    p = Path(pfad).resolve()
    if p.exists():
        return p
    rel = p.relative_to(ROOT).as_posix()
    m = re.match(r"bilder/abschnitte(-band\d)?/(abschnitt-\d+\.webp)$", rel)
    if m:
        ersatz = IMG / ((m.group(1)[1:] + "-" if m.group(1) else "") + m.group(2))
    elif rel.startswith("bilder/abschnitte-band1-shasvastii/"):
        ersatz = IMG / ("shasvastii-" + p.name)
    elif rel.startswith(("bilder/titel/", "bilder/spielkarten/")):
        ersatz = IMG / rel.split("/", 1)[1].removeprefix("titel/")
    else:
        ersatz = _figurenbilder().get(rel, p)
    if not ersatz.exists():
        raise FileNotFoundError(f"Bild fehlt: {rel} und keine veröffentlichte Fassung")
    return ersatz
