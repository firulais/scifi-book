#!/usr/bin/env python3
"""Roster der Charakter-Sheets aus den 60 Army-Listen erzeugen.

Regel: Jeder Slot jeder Liste ist einem Sheet zugeordnet. Innerhalb einer
Liste ist die Zuordnung injektiv (keine Figur zweimal). Gleiche Rolle in
verschiedenen Listen = gleiche Figur, ausser die Rolle kommt in einer Liste
mehrfach vor (dann zweite/dritte Figur derselben Einheit). Rollen werden nur
zusammengelegt, wenn sie nie in derselben Liste gemeinsam vorkommen.
Keine offiziellen Profilwerte, nur Rollenname aus LISTEN.json.

ACHTUNG: vergibt Namen neu nach Reihenfolge. Nach Listenänderungen stattdessen
aktualisiere_slots.py verwenden (Figuren behalten Nummer und Namen).
"""
import json, re, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# Zusammenlegungen (nie gemeinsam in einer Liste, geprueft)
MERGE = {
    "Nisse": "Verstärkung: Fernkampf (Nisse)",
    "Trauma-Doc": "Verstärkung: Sanitäter (Trauma-Doc)",
    "Verstärkung ('Trauma-Docs')": "Verstärkung: Sanitäter (Trauma-Doc)",
    "Pathfinder Dronbot": "Verstärkung: Beobachter (Pathfinder Dronbot)",
    "Peacemaker": "Verstärkung (Peacemaker Armbots)",
    "Machinist": "Verstärkung: Ingenieur (Machinist)",
    "Verstärkung (Machinists)": "Verstärkung: Ingenieur (Machinist)",
    "Swiss Guard": "Verstärkung (Swiss Guard)",
    "Fusilier (Forward Observer)": "Verstärkung: Linie 2 (Fusilier, Forward Observer)",
    "Verstärkung (Senku Troops)": "Verstärkung: Linie 1 (Senku, Keisotsu-Ersatz)",
    "Verstärkung (Med-Tech Obsidon Medchanoids)": "Verstärkung: Sanitäter (Med-Tech Obsidon)",
}
NAMED_PREFIX = ("Verstärkung",)
BARE_REINF = {"Aquila Guard", "Swiss Guard", "Nisse", "Trauma-Doc",
              "Pathfinder Dronbot", "Fugazi Dronbot", "Peacemaker",
              "Machinist", "Fusilier (Forward Observer)", "Mulebot"}

def is_reinf(r):
    return r.startswith("Verstärkung") or r in BARE_REINF

def unit_of(r):
    m = re.search(r"\((.+)\)$", r)
    if m:
        return m.group(1)
    return r.replace("Verstärkung: ", "").replace("Verstärkung ", "")

# Namen je Kategorie, Reihenfolge = Auftreten im Roster
NAMES = {
 "pano": ["Inês Carvalho","Mateo Ferreira","Sofia Lindqvist","Anders Björk","Beatriz Rocha","Tomás Almeida","Freya Nilsen","Rafael Costa","Clara Mendes","Jonas Lindberg","Marta Vieira","Elias Norberg","Luciana Prado","Henrik Dahl","Ana Beatriz Sousa","Miguel Santos","Elin Karlsson","Diogo Martins","Sanna Laine","Pedro Oliveira","Ingrid Halvorsen","Tiago Ribeiro","Aino Korhonen","Bruno Carvalho","Linnea Strand","André Fonseca","Maja Eriksen","Ricardo Tavares","Noora Salmi","Felipe Cardoso","Hanna Viklund","Otto Lindholm","Camila Duarte","Viktor Aas","Rita Monteiro","Lars Nyberg","Joana Freitas","Emil Strandberg","Teresa Almeida","Nils Bergström","Beatriz Lima","Sven Holm","Mariana Rocha","Erik Lund","Catarina Sousa","Oskar Berg","Inês Duarte","Gustav Nyholm","Helena Costa","Alvar Lind","Rosa Ferreira","Stian Moe","Luísa Mendes","Torben Dahl","Amélie Roche","Kasper Lund","Beatriz Nunes","Morten Haug","Clara Lindqvist","Rui Tavares"],
 "jsa": ["Haruka Ishida","Ken Watanabe","Yuki Mori","Sota Nakamura","Aya Kobayashi","Ren Takahashi","Mei Tanaka","Kaito Suzuki","Hina Yamamoto","Daiki Inoue","Sakura Hayashi","Ryo Fujita","Nana Ogawa","Shohei Kato","Yui Nakajima","Taiga Morita","Akane Hirano","Kenta Aoki","Mio Shimizu","Haruto Ikeda","Rina Matsumoto","Sora Kimura","Yuna Okada","Kazuki Hoshino","Airi Fujiwara","Renji Sato"],
 "shas": ["Sshaelith","Vornath","Ithae","Othun","Ssaevor","Nhaelis","Vhaeron","Isshael","Thaevis","Osshae","Vornith","Sshauna","Ithvar","Nhaevor","Vhaelis","Ssaethun","Othaelis","Ithunor","Vhaenith","Sshaevan","Nhaethis","Ossvar","Ithaeon","Vornelis","Sshaith","Thaevor","Nhaunith","Vhaeshan","Issvar","Othaenor"],
 "nomad": ["Vera Lindt","Marco Reyes","Zoe Ferreira","Ivan Petrov","Luna Garcia","Omar Haddad","Nina Kowalski","Diego Fuentes","Sara Lindgren","Pavel Novak","Mia Santos","Alexei Volkov"],
 "other": ["Wei Chen","Li Na","Zhang Wei","Chen Jing","Ariane Dubois","Finn O'Connor","Elena Petrova","Yusuf Demir","Greta Weiss","Hassan Ali"],
}
DRONE_CALL = ["Pip","Mule","Echo","Biscuit","Orbit","Tango","Miso","Pixel","Comet","Nudge","Sable","Rook","Fable","Widget","Halo","Drift","Pepper","Static","Mango","Quill","Vesper","Button","Lantern","Zipper"]

def category(role, teams):
    if teams == {"Shasvastii"}:
        return "shas"
    if teams == {"Shindenbutai"}:
        return "jsa"
    if teams == {"Liste"}:
        return "nomad"
    u = unit_of(role).lower()
    if any(k in u for k in ["shasvastii","nox","caliban","malignos","shrouded","seed","haiduk","cadmus","noctifer","jayth","tensho","med-tech","taigha","e-drone","m-drone","r-drone","t-drone"]):
        return "shas"
    if any(k in u for k in ["senku","tanuki","ninja","nokizaru","hatamoto","jizamurai","tokusetsu","yamabushi","shizoku","kurayami","robio","yáopú","yáoxiè"]):
        return "jsa"
    if any(k in u for k in ["moderator","mobile brigada","coyote","bounty"]):
        return "nomad"
    return "pano"

DRONE_KEYS = ["dronbot","dronbots","mulebot","peacemaker","bulleteer","racerbots","robio","yáopú","yáoxiè","e-drones","m-drones","r-drones","t-drones","sierra","clipper","taigha"]

def main():
    lists = []
    for b in (1, 2, 3):
        d = json.loads((ROOT / f"band{b}/LISTEN.json").read_text(encoding="utf-8"))
        lists += d["listen"]
    # maximale Vielfachheit je Rolle in einer Liste
    maxmult = collections.Counter()
    occ = collections.defaultdict(list)
    teams = collections.defaultdict(set)
    for L in lists:
        c = collections.Counter(L["figuren_rollen"])
        for r, n in c.items():
            key = MERGE.get(r, r)
            if is_reinf(r):
                maxmult[key] = max(maxmult[key], sum(v for rr, v in c.items() if MERGE.get(rr, rr) == key))
        for r in L["figuren_rollen"]:
            key = MERGE.get(r, r)
            occ[key].append({"band": L["band"], "mission": L["mission"],
                             "team": L["team"], "punkte": L["punkte_limit"],
                             "liste": L["name"], "rolle_original": r})
            teams[key].add(L["team"])
    keys = sorted([k for k in occ if is_reinf(k)],
                  key=lambda k: (min(o["band"] for o in occ[k]), k))
    name_idx = collections.Counter(); drone_idx = 0
    roster = []; nr = 73
    for key in keys:
        for copy in range(maxmult[key]):
            cat = category(key, teams[key])
            unit = unit_of(key)
            is_drone = any(d in unit.lower() for d in DRONE_KEYS)
            if is_drone:
                call = DRONE_CALL[drone_idx % len(DRONE_CALL)]; drone_idx += 1
                name = f"{call} ({unit})"
                kind = "creature" if "taigha" in unit.lower() else "drone"
            else:
                pool = NAMES[cat]
                name = pool[name_idx[cat] % len(pool)]; name_idx[cat] += 1
                kind = "alien" if cat == "shas" else "human"
            roster.append({
                "nr": nr, "name": name, "rolle_key": key, "einheit": unit,
                "kategorie": cat, "art": kind, "kopie": copy + 1,
                "teams": sorted(teams[key]),
                "vorkommen": occ[key],
                "slug": f"figur-{nr:03d}",
            })
            nr += 1
    # Slot-Zuordnung: je Liste injektiv
    by_key = collections.defaultdict(list)
    for f in roster:
        by_key[f["rolle_key"]].append(f)
    named = {}
    figuren = json.loads((ROOT / "hoerbuch-build/tools/hoerbuch/figuren.json").read_text(encoding="utf-8"))
    for f in figuren:
        named[f["name"]] = f["nr"]
    ALIAS = {"Dr. Hana Fujiwara": "Dr. Hana Fujiwara", "Rafael „Nulo“ Ibáñez": "Rafael „Nulo“ Ibáñez", "Othae": "Othae, der Samenwächter"}
    def named_nr(r):
        base = re.split(r" \(", r)[0].replace("Oberstin ", "").split(",")[0].strip()
        if base in ALIAS:
            return named[ALIAS[base]], ALIAS[base]
        for name, n in named.items():
            if name == base or name.startswith(base + ",") or name.startswith(base + " "):
                return n, name
        return None, base
    slots = []
    for L in lists:
        used = collections.Counter()
        eintraege = []
        for r in L["figuren_rollen"]:
            if is_reinf(r):
                key = MERGE.get(r, r)
                idx = used[key]; used[key] += 1
                f = by_key[key][idx]
                eintraege.append({"rolle": r, "nr": f["nr"], "name": f["name"], "neu": True})
            else:
                n, name = named_nr(r)
                eintraege.append({"rolle": r, "nr": n, "name": name, "neu": False})
        assert len({e["nr"] for e in eintraege}) == len(eintraege), L["name"]
        slots.append({"liste": L["name"], "band": L["band"], "mission": L["mission"],
                      "team": L["team"], "punkte": L["punkte_limit"],
                      "link": L["link"], "code": L["code"], "mitglieder": eintraege})
    out = ROOT / "charakter-sheets"; out.mkdir(exist_ok=True)
    (out / "roster.json").write_text(json.dumps(roster, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "slot-zuordnung.json").write_text(json.dumps(slots, ensure_ascii=False, indent=1), encoding="utf-8")
    named_used = sorted({e["nr"] for s in slots for e in s["mitglieder"] if not e["neu"]})
    print(f"Listen {len(slots)}, Slots {sum(len(s['mitglieder']) for s in slots)}, "
          f"benannte Figuren {len(named_used)}, neue Figuren {len(roster)}, "
          f"gesamt Sheets {len(named_used)+len(roster)}, Charakterbuch {72+len(roster)}")
    print("Namen eindeutig:", len({f['name'] for f in roster}) == len(roster))
    print(collections.Counter(f["kategorie"] for f in roster), collections.Counter(f["art"] for f in roster))

if __name__ == "__main__":
    main()
