#!/usr/bin/env python3
"""Besucherzähler (GoatCounter, ohne Cookies) in alle Seiten unter docs/ einsetzen.

Mehrfach ausführbar. tools/baue.py ruft das am Ende auf; nach dem Einzellauf
eines Bauskripts von Hand ausführen: python tools/zaehler.py
"""
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
CODE = ('<script data-goatcounter="https://firulais-scifi-book.goatcounter.com/count"\n'
        '        async src="//gc.zgo.at/count.js"></script>\n')


def main():
    neu = 0
    for seite in sorted(DOCS.glob("*.html")):
        text = seite.read_bytes().decode("utf-8")
        if "data-goatcounter" in text:
            continue
        stelle = text.rfind("</body>")
        if stelle < 0:
            print("  ohne </body>, ausgelassen:", seite.name)
            continue
        seite.write_bytes((text[:stelle] + CODE + text[stelle:]).encode("utf-8"))
        neu += 1
    print(f"Zähler neu eingesetzt: {neu}")


if __name__ == "__main__":
    main()
