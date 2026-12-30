#!/usr/bin/env python3
"""Abschnitts-Register und Graphprüfung für Band 1.
Liest manuskript/akt*.md, prüft: Abschnitte 1-280 vollständig, alle Sprünge
gültig, alle Abschnitte erreichbar, keine toten Abschnitte außer 280,
Worte je Abschnitt. Schreibt REGISTER.md und PRUEFUNG.md.
"""
import re, sys
from pathlib import Path
from collections import defaultdict, deque

BASE = Path(__file__).resolve().parent.parent
files = sorted((BASE / "manuskript").glob("akt*.md"))
sections = {}
for f in files:
    text = f.read_text(encoding="utf-8")
    parts = re.split(r"(?m)^## (\d+)\s*$", text)
    # parts: [vor, num, body, num, body...]
    for i in range(1, len(parts), 2):
        n = int(parts[i]); body = parts[i+1].strip()
        if n in sections: print(f"WARN doppelt {n}")
        sections[n] = (f.name, body)

jumps = {}
for n,(fn,body) in sections.items():
    targets = [int(x) for x in re.findall(r"→\s*(\d+)", body)]
    jumps[n] = targets

errors, warnings = [], []
expected = set(range(1,281))
missing = sorted(expected - set(sections)); extra = sorted(set(sections)-expected)
if missing: errors.append(f"Fehlende Abschnitte: {missing}")
if extra: errors.append(f"Unerwartete Abschnitte: {extra}")
for n,ts in jumps.items():
    for t in ts:
        if t not in sections: errors.append(f"Sprung ins Leere: {n} -> {t}")
    if n != 280 and not ts: errors.append(f"Toter Abschnitt (kein Ausgang): {n}")
    if n == 280 and ts: warnings.append(f"280 hat Ausgänge: {ts}")

# Erreichbarkeit von 1
seen=set(); q=deque([1])
while q:
    n=q.popleft()
    if n in seen or n not in sections: continue
    seen.add(n); q.extend(jumps.get(n,[]))
unreached = sorted(set(sections)-seen)
if unreached: errors.append(f"Nicht erreichbar: {unreached}")

# Kürzester/längster Weg (DAG-ähnlich; BFS für kürzesten, DP mit Zyklen-Schutz)
dist={1:0}; q=deque([1])
while q:
    n=q.popleft()
    for t in jumps.get(n,[]):
        if t not in dist: dist[t]=dist[n]+1; q.append(t)
words = {n: len(re.findall(r"\S+", body)) for n,(fn,body) in sections.items()}
total_words = sum(words.values())

reg = ["# Abschnitts-Register — Band 1: Der warme Container","",
       f"Abschnitte: {len(sections)} · Worte gesamt: {total_words} · "
       f"Worte/Abschnitt min {min(words.values()) if words else 0}, "
       f"max {max(words.values()) if words else 0}, "
       f"Schnitt {total_words//max(len(words),1)}","",
       "| Abschnitt | Datei | Worte | Sprünge nach |","|---|---|---|---|"]
for n in sorted(sections):
    reg.append(f"| {n} | {sections[n][0]} | {words[n]} | {', '.join(map(str,jumps[n])) or '— (Ende)'} |")
(BASE/"REGISTER.md").write_text("\n".join(reg)+"\n",encoding="utf-8")

pr = ["# Graphprüfung — Band 1","",
      f"- Abschnitte: {len(sections)} (erwartet 280)",
      f"- Worte gesamt: {total_words}",
      f"- Erreichbar von 1: {len(seen)}",
      f"- Kürzester Weg 1→280: {dist.get(280,'—')} Sprünge ({dist.get(280,0)+1} Abschnitte im Durchlauf)",
      f"- Fehler: {len(errors)}", f"- Warnungen: {len(warnings)}",""]
pr += [f"FEHLER: {e}" for e in errors] + [f"WARN: {w}" for w in warnings]
if not errors: pr.append("Ergebnis: Alle Sprünge gültig, keine toten oder unerreichbaren Abschnitte.")
(BASE/"PRUEFUNG.md").write_text("\n".join(pr)+"\n",encoding="utf-8")
print("\n".join(pr))
sys.exit(1 if errors else 0)
