#!/usr/bin/env python3
"""Füllsätze finden: Anteil der Wörter in Sätzen (ab 8 Wörtern), die öfter als zweimal vorkommen.
Aufruf: python3 tools/pruefe_wiederholung.py <manuskript-ordner> [...]"""
import collections, glob, re, sys


def pruefe(ordner):
    text = "\n".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob(ordner + "/akt*.md")))
    zeilen = [z for z in text.splitlines() if z.strip() and not re.match(r"\s*([#|>\-*\[]|\d+\.)", z)]
    saetze = [s.strip() for z in zeilen for s in re.split(r"(?<=[.!?“])\s+", z) if s.strip()]
    zahl = collections.Counter(s for s in saetze if len(s.split()) >= 8)
    alle = sum(len(s.split()) for s in saetze)
    fuell = sum(len(s.split()) * n for s, n in zahl.items() if n > 2)
    return alle, fuell, [(n, s) for s, n in zahl.most_common(40) if n > 2]


if __name__ == "__main__":
    for o in sys.argv[1:]:
        alle, fuell, liste = pruefe(o)
        print(f"{o}: {alle} Wörter Fließtext, {alle - fuell} ohne Füllsätze, Füllanteil {100 * fuell / alle:.0f} %")
