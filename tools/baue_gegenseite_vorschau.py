#!/usr/bin/env python3
"""Lokale Vorschau der Gegenseite-Romane Band 2/3.

Liest nur die .md-Quellen und schreibt eine einfache HTML-Vorschau
neben die Manuskripte (nicht nach docs/). Kein Commit durch dieses
Skript. Aufruf: python3 tools/baue_gegenseite_vorschau.py
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRACKS = [
    ("band2/manuskript-shindenbutai", "Paper Flag — Shindenbutai"),
    ("band3/manuskript-nomads", "Two Lieutenants — Nomads"),
]


def render(md: str) -> str:
    out = []
    for line in md.splitlines():
        line = line.rstrip()
        if line.startswith("# "):
            out.append(f"<h1>{html.escape(line[2:])}</h1>")
        elif line.startswith("## "):
            n = line[3:].strip()
            out.append(f'<h2 id="abschnitt-{n}">{html.escape(n)}</h2>')
        elif not line:
            continue
        else:
            text = html.escape(line)
            text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
            text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
            text = re.sub(r"→ (\d+)", r'→ <a href="#abschnitt-\1">\1</a>', text)
            out.append(f"<p>{text}</p>")
    return "\n".join(out)


def main() -> None:
    for rel, title in TRACKS:
        src = ROOT / rel
        acts = [src / f"akt{i}.md" for i in range(1, 6)]
        missing = [str(a) for a in acts if not a.exists()]
        if missing:
            print(f"{title}: fehlt {missing}")
            continue
        body = "\n".join(render(a.read_text(encoding="utf-8")) for a in acts)
        page = (
            "<!DOCTYPE html><html lang='de'><head><meta charset='utf-8'>"
            f"<title>{html.escape(title)} (lokale Vorschau)</title></head>"
            f"<body>{body}</body></html>"
        )
        target = src / "vorschau.html"
        target.write_text(page, encoding="utf-8")
        print(f"{title}: {target} ({len(page)} Byte)")


if __name__ == "__main__":
    main()
