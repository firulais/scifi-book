#!/usr/bin/env python3
"""Abschnittsgraph prüfen. Aufruf: python3 tools/pruefe_graph.py <manuskript-ordner> [...]
Prüft 1-280, Sprünge ins Leere, Erreichbarkeit und den Default-Haupttrack (erste Entscheidung bzw. Weiter)."""
import glob, re, sys


def pruefe(ordner):
    ab = {}
    doppelt = []
    for f in sorted(glob.glob(ordner + "/akt*.md")):
        teile = re.split(r"(?m)^## (?:Abschnitt )?(\d+)\b.*$", open(f, encoding="utf-8").read())
        for i in range(1, len(teile), 2):
            n = int(teile[i])
            if n in ab:
                doppelt.append(n)
            ab[n] = [int(x) for x in re.findall(r"→\s*(\d+)", teile[i + 1])]
    fehlt = sorted(set(range(1, 281)) - set(ab))
    leer = sorted({(n, t) for n, ts in ab.items() for t in ts if t not in ab})
    gesehen, offen = set(), [1]
    while offen:
        n = offen.pop()
        if n in ab and n not in gesehen:
            gesehen.add(n)
            offen += ab[n]
    weg, n = [], 1
    while n in ab and n not in weg:
        weg.append(n)
        if not ab[n]:
            break
        n = ab[n][0]
    je_akt = [sum(1 for x in weg if a * 56 < x <= (a + 1) * 56) for a in range(5)]
    print(f"{ordner}: {len(ab)}/280 Abschnitte, fehlend {len(fehlt)}, doppelt {len(doppelt)}, "
          f"ins Leere {len(leer)}, unerreichbar {len(set(ab) - gesehen)}, "
          f"Haupttrack {len(weg)} (je Akt {je_akt}), Ende {weg[-1] if weg else '-'}")


if __name__ == "__main__":
    for o in sys.argv[1:]:
        pruefe(o)
