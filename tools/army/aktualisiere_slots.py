#!/usr/bin/env python3
"""slot-zuordnung.json (und vorkommen in roster.json) an die LISTEN.json anpassen.

Vorhandene Figuren behalten Nummer und Namen; es werden keine neuen Figuren
erzeugt. Die 300er übernimmt für alle 150er-Einträge dieselben Figuren.
Nach listen_design.py aufrufen (nicht erzeuge_sheet_roster.py: das vergibt
die Namen neu nach Reihenfolge).
"""
import collections
import json
from pathlib import Path

from erzeuge_sheet_roster import MERGE, is_reinf

ROOT = Path(__file__).resolve().parents[2]
pfad = ROOT / "charakter-sheets"
k = lambda r: MERGE.get(r, r)

roster = json.loads((pfad / "roster.json").read_text(encoding="utf-8"))
alt = {s["liste"]: s for s in json.loads((pfad / "slot-zuordnung.json").read_text(encoding="utf-8"))}
listen = [l for b in (1, 2, 3) for l in
          json.loads((ROOT / f"band{b}/LISTEN.json").read_text(encoding="utf-8"))["listen"]]
nach_name = {l["name"]: l for l in listen}
benannt = {e["rolle"]: e for s in alt.values() for e in s["mitglieder"] if not e["neu"]}
kopien = collections.defaultdict(list)
for f in roster:
    kopien[f["rolle_key"]].append(f)

def besetze(l, vorlagen):
    """vorlagen: Listen alter/fertiger Mitglieder, in dieser Reihenfolge bevorzugt."""
    rollen = l["figuren_rollen"]
    erg, benutzt = [None] * len(rollen), set()
    for i, r in enumerate(rollen):
        if not is_reinf(r):
            erg[i] = dict(benannt[r], rolle=r)
            benutzt.add(erg[i]["nr"])
    for vorlage in vorlagen:
        rest = [e for e in vorlage if is_reinf(e["rolle"]) and e["nr"] not in benutzt]
        for i, r in enumerate(rollen):
            if erg[i] is None:
                e = next((x for x in rest if k(x["rolle"]) == k(r)), None)
                if e:
                    rest.remove(e)
                    erg[i] = dict(e, rolle=r)
                    benutzt.add(e["nr"])
    for i, r in enumerate(rollen):
        if erg[i] is None:
            f = next(x for x in kopien[k(r)] if x["nr"] not in benutzt)
            erg[i] = {"rolle": r, "nr": f["nr"], "name": f["name"], "neu": True}
            benutzt.add(f["nr"])
    assert len(benutzt) == len(rollen), l["name"]
    return erg

neu = {}
for l in sorted(listen, key=lambda l: l["punkte_limit"]):
    name = l["name"]
    if l["punkte_limit"] == 150:
        vorlagen = [alt[name]["mitglieder"], alt[name[:-3] + "300"]["mitglieder"]]
    else:
        vorlagen = [neu[name[:-3] + "150"]["mitglieder"], alt[name]["mitglieder"]]
    neu[name] = {"liste": name, "band": l["band"], "mission": l["mission"],
                 "team": l["team"], "punkte": l["punkte_limit"],
                 "link": l["link"], "code": l["code"],
                 "mitglieder": besetze(l, vorlagen)}

slots = [neu[n] for n in alt]
for f in roster:
    f["vorkommen"] = [
        {"band": s["band"], "mission": s["mission"], "team": s["team"],
         "punkte": s["punkte"], "liste": s["liste"], "rolle_original": e["rolle"]}
        for s in slots for e in s["mitglieder"] if e["nr"] == f["nr"]]
(pfad / "slot-zuordnung.json").write_text(json.dumps(slots, ensure_ascii=False, indent=1), encoding="utf-8")
(pfad / "roster.json").write_text(json.dumps(roster, ensure_ascii=False, indent=1), encoding="utf-8")

for s in slots:
    if s["punkte"] == 150:
        gross = {e["nr"] for e in neu[s["liste"][:-3] + "300"]["mitglieder"]}
        assert {e["nr"] for e in s["mitglieder"]} <= gross, s["liste"]
ohne = [f["name"] for f in roster if not f["vorkommen"]]
print(f"{len(slots)} Listen, Figuren 150 in 300: ok; Figuren ohne Liste: {len(ohne)} {ohne}")

# "Listen: ..."-Zeile je Figur im Charakterbuch (nur diese Angabe, kein Text)
import re
buch = ROOT / "charakterbuch/CHARAKTERBUCH.md"
teile = re.split(r"(?m)^(?=## \d+\. )", buch.read_text(encoding="utf-8"))
geaendert = 0
for i, t in enumerate(teile):
    m = re.match(r"## (\d+)\. ", t)
    if not m or "Listen: Band" not in t and "Listen: derzeit" not in t:
        continue
    nr = int(m.group(1))
    namen = [s["liste"] for s in slots if any(e["nr"] == nr for e in s["mitglieder"])]
    zeile = "Listen: " + ("; ".join(namen) if namen else "derzeit in keiner Liste") + "."
    neu_t = re.sub(r"Listen: (?:Band|derzeit)[^\n]*", zeile, t, count=1)
    geaendert += neu_t != t
    teile[i] = neu_t
buch.write_text("".join(teile), encoding="utf-8")
print("Charakterbuch: Listen-Zeilen geändert:", geaendert)
