#!/usr/bin/env python3
"""60 Army-Listen designen, LISTEN.json + QR + LISTEN-PRUEFUNG.md erzeugen.

Grundlage: LISTEN-BESETZUNG.md, Encoder/Prüfung aus baue_listen.py,
offizielle Daten lokal unter quellen/army/ (nicht ins Git, keine Profile
veröffentlichen; ausgegeben werden nur Namen, Punkte/SWC-Summen, Codes, Links).
Aufruf mit der venv (ReportLab/Pillow für QR):
  band3/.venv/bin/python tools/army/listen_design.py
"""
import html
import json
import random
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from baue_listen import decode_list, encode_list, fraktion, metadata, pruefe

ROOT = Path(__file__).resolve().parents[2]
LINK = "https://infinitytheuniverse.com/army/list/{}"
DATUM = "2027-01-01"

# ---------- Einheiten-Zugriff ----------
_cache = {}

def einheit(fid, uid):
    if fid not in _cache:
        _cache[fid] = {u["id"]: u for u in fraktion(fid)["units"]}
    return _cache[fid][uid]

def option(fid, uid, oid, pg=1):
    u = einheit(fid, uid)
    p = next(x for x in u["profileGroups"] if x["id"] == pg)
    o = next(x for x in p["options"] if x["id"] == oid)
    assert not o.get("disabled"), (fid, uid, oid)
    skills = {s["id"] for pr in p["profiles"] for s in pr.get("skills", [])}
    skills |= {s["id"] for s in o.get("skills", [])}
    return {"unit": uid, "profileGroup": pg, "option": oid, "id": 0,
            "punkte": o["points"], "swc": float(o["swc"]),
            "ava": max(pr.get("ava", 0) for pr in p["profiles"]),
            "lt": 119 in skills, "minis": o.get("minis", 1),
            "einheit": u["name"]}

def E(fid, uid, oid, rolle, pg=1):
    e = option(fid, uid, oid, pg)
    e["rolle"] = rolle
    return e

# ---------- Besetzung je Team: Kern (150) und Zusatz (nur 300) ----------
# (unit, option, Rolle). Abweichungen zur Besetzung, weil Einheit in der
# aktuellen Armee fehlt, stehen in ABWEICHUNGEN und in der Prüfung.
def teams(mission):
    pano_kern = [(1, 10, "Mara Voss (Lieutenant)"), (1, 6, "Denis Adeyemi (Hacker)"),
                 (1, 1, "Lina Park (Fusilierin)")]
    pano_zusatz = [(5, 1, "Hauptmann Esteban Ibarra (ORC)"),
                   (14, 1, "Verstärkung: Sanitäter (Trauma-Doc)"),
                   (15, 1, "Verstärkung: Ingenieur (Machinist)"),
                   (16, 1, "Verstärkung: Beobachter (Pathfinder Dronbot)"),
                   (1, 1, "Verstärkung: Linie 1 (Fusilier)"),
                   (1, 8, "Verstärkung: Linie 2 (Fusilier, Forward Observer)"),
                   (3, 6, "Verstärkung: Fernkampf (Nisse)")]
    shas_kern = [(1290, 10, "Sshae (Lieutenant)"), (502, 3, "Vorn (Malignos)"),
                 (501, 5, "Ithil (Shrouded, Forward Observer)"),
                 (512, 1, "Othae, Samenwächter (Seed-Soldier)")]
    shas_zusatz = [(1290, 1, "Verstärkung: Nox 1"), (1290, 7, "Verstärkung: Nox 2 (Forward Observer)"),
                   (1290, 6, "Verstärkung: Hacker (Nox)"),
                   (507, 1, "Verstärkung: Sanitäter (Med-Tech Obsidon)"),
                   (513, 1827, "Verstärkung: Tarnung (Cadmus)"),
                   (514, 2, "Verstärkung: Fernkampf (Haiduk)")]
    kestrel_kern = [(1803, 11, "Mara Voss (Lieutenant, Fennec)"),
                    (1803, 7, "Denis Adeyemi (Hacker, Fennec)"),
                    (1803, 1, "Lina Park (Fennec)"),
                    (1812, 5, "Noah Bennett (Scarecrow)")]
    kestrel_zusatz = [(1804, 1, "Oberstin Vivian Cross (Magistrate)"),
                      (14, 1, "Verstärkung: Sanitäter (Trauma-Doc)"),
                      (15, 1, "Verstärkung: Ingenieur (Machinist)"),
                      (1803, 1, "Verstärkung: Linie 1 (Fennec)"),
                      (1809, 2, "Verstärkung: Linie 2 (Firefly)"),
                      (1810, 1, "Verstärkung: Schwere Linie (Griffin)")]
    shinden_kern = [(1817, 8, "Akari Shimada (Lieutenant, Senku)"),
                    (1817, 1, "Daichi Mori (Senku)"),
                    (167, 2, "Yuna Kisaragi (Raiden Seibutai)"),
                    (1821, 1, "Shohei Iwata (Jizamurai)"),
                    (1826, 3, "Rin Hoshino (Nokizaru)"),
                    (158, 1, "Dr. Hana Fujiwara (Tokusetsu, Ärztin)")]
    shinden_zusatz = [(1823, 1, "Kenjiro Sato (Hatamoto)"),
                      (1820, 1, "Reiko Amamiya (Teishin, Kempeitai-Ersatz)"),
                      (1817, 1, "Verstärkung: Linie 1 (Senku, Keisotsu-Ersatz)"),
                      (1819, 1, "Verstärkung: Linie 2 (Tanuki, Keisotsu-Ersatz)"),
                      (1819, 3, "Verstärkung: Hacker (Tanuki)"),
                      (1825, 1, "Verstärkung: Fernkampf/Tarnung (Kurayami Ninja)")]
    gaeste_kern = [(1, 10, "Mara Voss (Lieutenant)"), (1, 6, "Denis Adeyemi (Hacker)"),
                   (1, 1, "Lina Park (Fusilierin)"),
                   (13, 2, "Yara Solano (Croc Man, Verbindung)"),
                   (14, 1, "Elena Quintana (Trauma-Doc)")]
    gaeste_zusatz = [(15, 1, "Verstärkung: Ingenieur (Machinist)"),
                     (1, 1, "Verstärkung: Linie 1 (Fusilier)"),
                     (1, 9, "Verstärkung: Linie 2 (Fusilier, Paramedic)"),
                     (16, 1, "Verstärkung: Beobachter (Pathfinder Dronbot)"),
                     (5, 1, "Verstärkung: Schwere Linie (ORC)"),
                     (3, 6, "Verstärkung: Fernkampf (Nisse)")]
    # Band 3 Nomads: Lieutenant je Mission (Besetzung: 1,3,5 Lucia; 2,4 Tobias)
    lucia_lt = mission in (1, 3, 5)
    liste_alle = [
        (296, 10 if lucia_lt else 1, "Lucia Ferrer (Alguacil" + (", Lieutenant)" if lucia_lt else ")")),
        (296, 1, "Bruno Salas (Alguacil)"),
        (296, 1, "Nadia Okafor (Alguacil)"),
        (393, 8, "Ilya Sorokin (Grenzer, MULTI Sniper)"),
        (382, 1, "Carmen Ruiz (Mobile Brigada)"),
        (402, 5, "Joaquín „Nulo“ Ibáñez (Spektr, Hacker)"),
        (405, 1, "Miriam Kade (Daktari, Reverend-Healer-Ersatz)"),
        (414, 1 if lucia_lt else 9, "Tobias Rehn (Moderator" + (")" if lucia_lt else ", Lieutenant)")),
        (414, 1, "Pablo Reyes (Moderator)"),
        (414, 10, "Inés Duarte (Moderator)"),
        (401, 3, "Vera Antonova (Zero)"),
        (418, 3, "Anselm Vogt (Sin-Eater, Mk12)"),
        (781, 3, "Céleste Arnaud (Taskmaster, Reverend-Moira-Ersatz)"),
        (414, 2, "Ruth Kaminski (Moderator, Spitfire statt MULTI Sniper)"),
    ]
    liste_kern_idx = [0, 1, 2, 4, 5, 6, 7, 11]  # Lucia, Bruno, Nadia, Carmen, Rafael, Miriam, Tobias, Anselm
    return {
        1: [("PanO", 101, pano_kern, pano_zusatz),
            ("Shasvastii", 603, shas_kern, shas_zusatz)],
        2: [("Kestrel", 107, kestrel_kern, kestrel_zusatz),
            ("Shindenbutai", 1102, shinden_kern, shinden_zusatz)],
        3: [("Gaeste", 101, gaeste_kern, gaeste_zusatz),
            ("Liste", 501, [liste_alle[i] for i in liste_kern_idx],
             [liste_alle[i] for i in range(14) if i not in liste_kern_idx])],
    }

ABWEICHUNGEN = [
    "Kestrel: keine Fusiliers in der Armee, Mara/Denis/Lina als Fennec Fusiliers.",
    "Shindenbutai: keine Keisotsu/Kempeitai in der Armee, Linie als Senku/Tanuki, Reiko Amamiya als Teishin.",
    "Nomads (vanilla): keine Reverend Healer/Moira in der Armee, Miriam Kade als Daktari (Ärztin), Céleste Arnaud als Taskmaster.",
    "Ruth Kaminski: Moderator hat aktuell keine MULTI-Sniper-Option, Spitfire-Option genommen.",
    "Jede 300er-Liste ist die 150er-Liste derselben Mission plus Zusatz (seit 01.01.2027).",
]

# ---------- Füller-Pools: generische Einheiten der Armee, keine Charaktere/Söldner ----------
POOLS = {
    101: [1, 3, 4, 5, 8, 9, 13, 14, 15, 16, 17, 18, 19, 35, 36, 38, 769, 1216,
          1222, 1484, 1485, 1565, 1651, 1751, 1803, 1804, 1805, 1806, 1807, 1808,
          1809, 1810, 1812, 1816, 1905],
    603: [501, 502, 503, 507, 508, 509, 510, 511, 512, 513, 514, 516, 520, 524,
          528, 532, 741, 1290, 1292, 1294, 1296, 1302],
    107: [14, 15, 16, 17, 18, 19, 33, 35, 36, 38, 935, 1651, 1803, 1804, 1805,
          1806, 1807, 1808, 1809, 1810, 1811, 1812, 1813, 1815, 1816, 1824],
    1102: [135, 158, 159, 160, 161, 162, 167, 1817, 1819, 1820, 1821, 1822, 1823,
           1824, 1825, 1826, 1827, 1830, 1831, 1833],
    501: [296, 382, 393, 394, 395, 401, 402, 403, 405, 406, 407, 408, 409, 410,
          411, 412, 414, 418, 420, 421, 423, 425, 426, 432, 434, 781, 954, 1095,
          1098, 1543, 1544, 1580, 1761, 1762, 1854, 1891, 1893, 1895, 1896, 1902,
          1905],
}

def fueller(fid):
    items = []
    for uid in POOLS[fid]:
        u = einheit(fid, uid)
        for pg in u["profileGroups"]:
            if pg["id"] != 1:
                continue
            for o in pg["options"]:
                e = option(fid, uid, o["id"])
                if e["lt"] or e["minis"] != 1 or e["punkte"] < 6:
                    continue
                e["rolle"] = "Verstärkung (" + u["name"].title() + ")"
                items.append(e)
    return items

def loese(fid, basis, limit, seed):
    """Basis + Füller auf limit-5..limit Punkte, SWC, AVA, max 15 Trooper."""
    swc_limit = 6.0 if limit == 300 else 3.0
    basis_p = sum(e["punkte"] for e in basis)
    basis_s = sum(e["swc"] for e in basis)
    assert basis_p <= limit and basis_s <= swc_limit, (basis_p, basis_s, limit)
    pool = fueller(fid)
    rng = random.Random(seed)
    best = None
    for versuch in range(6000):
        items = pool[:]
        # Missionsvariation: Reihenfolge und Vorliebe für mittlere Einheiten
        rng.shuffle(items)
        items.sort(key=lambda e: rng.random() * 0.7 + (0 if 12 <= e["punkte"] <= 40 else 0.5))
        gewaehlt, p, s = [], basis_p, basis_s
        zaehler = {}
        for e in basis:
            zaehler[e["unit"]] = zaehler.get(e["unit"], 0) + 1
        for e in items:
            if len(basis) + len(gewaehlt) >= 15:
                break
            if p + e["punkte"] > limit or s + e["swc"] > swc_limit:
                continue
            if e["ava"] != 255 and zaehler.get(e["unit"], 0) >= e["ava"]:
                continue
            gewaehlt.append(e); p += e["punkte"]; s += e["swc"]
            zaehler[e["unit"]] = zaehler.get(e["unit"], 0) + 1
        # Lücke durch Tausch schließen: Füller gegen teureren tauschen
        for _ in range(60):
            luecke = limit - p
            if luecke == 0:
                break
            verbessert = False
            for i, alt in enumerate(gewaehlt):
                for neu in pool:
                    diff = neu["punkte"] - alt["punkte"]
                    if not (0 < diff <= luecke):
                        continue
                    if s - alt["swc"] + neu["swc"] > swc_limit:
                        continue
                    z = dict(zaehler)
                    z[alt["unit"]] -= 1
                    if neu["ava"] != 255 and z.get(neu["unit"], 0) >= neu["ava"]:
                        continue
                    gewaehlt[i] = neu; p += diff; s += neu["swc"] - alt["swc"]
                    zaehler = z; zaehler[neu["unit"]] = zaehler.get(neu["unit"], 0) + 1
                    verbessert = True
                    break
                if verbessert:
                    break
            if not verbessert:
                break
        score = (p, -abs((12 if limit == 300 else 8) - (len(basis) + len(gewaehlt))))
        if best is None or score > best[0]:
            best = (score, list(gewaehlt), p, s)
            if p == limit:
                break
    _, gewaehlt, p, s = best
    assert limit - 5 <= p <= limit, (fid, limit, p)
    return basis + gewaehlt

# ---------- 300er = 150er plus Zusatz ----------
def _vorher(band, name):
    """(Rolle, unit, profileGroup, option) der bisherigen Liste, in Rollen-Reihenfolge."""
    pfad = ROOT / f"band{band}/LISTEN.json"
    l = next(x for x in json.loads(pfad.read_text(encoding="utf-8"))["listen"] if x["name"] == name)
    opts = [o for g in decode_list(l["code"])["groups"] for o in g["options"]]
    if band == 3 and " Liste " in name and len(opts) >= 14:
        # gruppen() stellt Ruth (Index 13) ans Ende
        opts = opts[:13] + [opts[-1]] + opts[13:-1]
    return [(r, o["unit"], o["profileGroup"], o["option"])
            for r, o in zip(l["figuren_rollen"], opts)]

def erweitere(fid, basis150, vorher, band, pflicht=()):
    """300er-Liste: alle Einträge der 150er plus Zusatz (295-300 Punkte).

    Benannte Figuren der bisherigen 300er und `pflicht` bleiben zwingend drin,
    möglichst viele übrige bisherige Mitglieder auch. In Band 1-3 nur Rollen,
    für die es im Charakterbuch noch eine freie Figur gibt."""
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp
    from erzeuge_sheet_roster import MERGE, is_reinf
    schluessel = lambda r: MERGE.get(r, r)
    frei = None
    if band <= 3:
        frei = {}
        for f in json.loads((ROOT / "charakter-sheets/roster.json").read_text(encoding="utf-8")):
            frei[f["rolle_key"]] = frei.get(f["rolle_key"], 0) + 1
        for e in basis150:
            if is_reinf(e["rolle"]):
                k = schluessel(e["rolle"])
                frei[k] = frei.get(k, 0) - 1
                if frei[k] < 0:
                    raise ValueError(f"keine freie Figur für {k}")
    offen = {}
    for e in basis150:
        offen[schluessel(e["rolle"])] = offen.get(schluessel(e["rolle"]), 0) + 1
    kand = []  # (eintrag, gewicht, min, max)
    for r, uid, oid, pg in pflicht:
        if not offen.get(schluessel(r)):
            kand.append((E(fid, uid, oid, r, pg), 0, 1, 1))
    for r, uid, pg, oid in vorher:
        k = schluessel(r)
        if offen.get(k):
            offen[k] -= 1
            continue
        if any(c[0]["rolle"] == k for c in kand if c[2] == 1):
            continue
        muss = 0 if is_reinf(r) else 1
        kand.append((E(fid, uid, oid, k, pg), 1000 if k.startswith("Verstärkung:") else 300,
                     muss, 1))
    for e in fueller(fid):
        if frei is None or frei.get(e["rolle"], 0) > 0:
            kand.append((e, -5, 0, 3))
    n = len(kand)
    limit_rest = 300 - sum(e["punkte"] for e in basis150)
    zeilen, lo, hi = [], [], []
    def nb(koeff, u, o):
        zeilen.append(koeff); lo.append(u); hi.append(o)
    nb([c[0]["punkte"] for c in kand], limit_rest - 5, limit_rest)
    nb([c[0]["swc"] for c in kand], -1e9, 6 - sum(e["swc"] for e in basis150))
    nb([1] * n, 0, 15 - len(basis150))
    nb([int(c[0]["lt"]) for c in kand], 0, 0)
    for uid in {c[0]["unit"] for c in kand}:
        ava = min(c[0]["ava"] for c in kand if c[0]["unit"] == uid)
        if ava != 255:
            nb([int(c[0]["unit"] == uid) for c in kand], 0,
               ava - sum(e["unit"] == uid for e in basis150))
    if frei is not None:
        for k in {schluessel(c[0]["rolle"]) for c in kand if is_reinf(c[0]["rolle"])}:
            nb([int(schluessel(c[0]["rolle"]) == k) for c in kand], 0, max(0, frei.get(k, 0)))
    ziel = [-(c[1] + 0.5 * c[0]["punkte"]) for c in kand]
    erg = milp(ziel, integrality=np.ones(n),
               bounds=Bounds([c[2] for c in kand], [c[3] for c in kand]),
               constraints=LinearConstraint(np.array(zeilen, float), lo, hi),
               options={"time_limit": 60})
    if erg.x is None:
        raise ValueError("keine 300er aus dieser 150er möglich")
    zusatz = []
    for c, x in zip(kand, erg.x):
        zusatz += [dict(c[0]) for _ in range(int(round(x)))]
    return list(basis150) + zusatz

def paar(fid, basis, vorher, band, seed, pflicht=()):
    """150er und dazu passende 300er. Geht die 300er mit der ersten 150er
    nicht auf, werden andere Füller für die 150er probiert."""
    for i in range(40):
        try:
            klein = loese(fid, basis, 150, seed if i == 0 else f"{seed}-v{i}")
            return {150: klein,
                    300: erweitere(fid, klein, vorher, band, pflicht)}
        except (ValueError, AssertionError):
            continue
    raise ValueError(f"kein 150/300-Paar: {seed}")

def gruppen(eintraege, band, team):
    if band == 3 and team == "Liste" and len(eintraege) >= 14:
        # Originalgruppen der Mario-Liste: 1-7, 8-13, Ruth allein, Füller in Gruppe 2
        g1, g2, g3 = eintraege[:7], eintraege[7:13] + eintraege[14:], [eintraege[13]]
        return [{"id": 1, "options": g1}, {"id": 2, "options": g2},
                {"id": 3, "options": g3}]
    return [{"id": 1, "options": eintraege[:10]}] + (
        [{"id": 2, "options": eintraege[10:]}] if len(eintraege) > 10 else [])

def baue_alle():
    meta = {f["id"]: f for f in metadata()["factions"]}
    alle = []
    for band in (1, 2, 3):
        for mission in range(1, 6):
            for team, fid, kern, zusatz in teams(mission)[band]:
                basis = [E(fid, u, o, r) for u, o, r in kern]
                pflicht = [(r, u, o, 1) for u, o, r in zusatz if "Ibarra" in r]
                beide = paar(fid, basis, _vorher(band, f"Band {band} Mission {mission} {team} 300"),
                             band, f"{band}-{mission}-{team}-150", pflicht)
                for limit in (150, 300):
                    name = f"Band {band} Mission {mission} {team} {limit}"
                    eintraege = beide[limit]
                    if limit == 300 and band == 3 and team == "Liste":
                        # Originalreihenfolge der Mario-Liste wiederherstellen
                        folge = ["Lucia", "Bruno", "Nadia", "Ilya", "Carmen",
                                 "Rafael", "Miriam", "Tobias", "Pablo", "Inés",
                                 "Vera", "Anselm", "Céleste", "Ruth"]
                        eintraege = sorted(eintraege, key=lambda e: folge.index(e["rolle"].split()[0])
                                           if e["rolle"].split()[0] in folge else 99)
                    rollen = [e["rolle"] for e in eintraege]
                    lst = {"faction": fid, "factionSlug": meta[fid]["slug"],
                           "name": name, "points": limit,
                           "groups": gruppen(eintraege, band, team)}
                    erg = pruefe(lst)
                    assert erg["punkte"] <= limit and erg["punkte"] >= limit - 5, (name, erg)
                    assert erg["swc"] <= (6 if limit == 300 else 3), (name, erg)
                    assert erg["lieutenants"] == 1, (name, erg)
                    assert erg["trooper"] <= 15, (name, erg)
                    code = encode_list(lst)
                    zurueck = decode_list(code)
                    assert encode_list(zurueck) == code, name
                    erg2 = pruefe(zurueck)
                    assert (erg2["punkte"], erg2["swc"], erg2["trooper"]) == \
                           (erg["punkte"], erg["swc"], erg["trooper"]), name
                    alle.append({
                        "band": band, "mission": mission, "team": team,
                        "name": name, "punkte_limit": limit,
                        "punkte": erg["punkte"], "swc": erg["swc"],
                        "trooper": erg["trooper"], "lieutenants": erg["lieutenants"],
                        "code": code, "link": LINK.format(code),
                        "army_version": erg["version"], "datum": DATUM,
                        "figuren_rollen": rollen,
                        "qr": f"assets/qr/band{band}-mission{mission}-{team.lower()}-{limit}.svg",
                    })
                    print(name, erg["punkte"], "/", limit, "SWC", erg["swc"],
                          erg["trooper"], "Trooper")
    assert len(alle) == 60
    return alle

# ---------- QR lokal (ReportLab-Matrix, SVG + PNG) ----------
def qr_dateien(alle):
    from reportlab.graphics.barcode.qr import QrCodeWidget
    ziel = ROOT / "docs/assets/qr"
    ziel.mkdir(parents=True, exist_ok=True)
    for l in alle:
        w = QrCodeWidget(l["link"])
        w.barLevel = "M"
        w.draw()
        mod = w.qr.modules
        n = len(mod)
        rand, zelle = 4, 10
        groesse = (n + 2 * rand) * zelle
        rects = "".join(
            f'<rect x="{(x + rand) * zelle}" y="{(y + rand) * zelle}" '
            f'width="{zelle}" height="{zelle}"/>'
            for y, zeile in enumerate(mod) for x, v in enumerate(zeile) if v)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {groesse} {groesse}" '
               f'width="{groesse}" height="{groesse}">'
               f'<rect width="{groesse}" height="{groesse}" fill="#ffffff"/>'
               f'<g fill="#000000">{rects}</g></svg>')
        name = Path(l["qr"]).name
        (ziel / name).write_text(svg, encoding="utf-8")
        try:
            from PIL import Image
            img = Image.new("RGB", (groesse, groesse), "white")
            px = img.load()
            for y, zeile in enumerate(mod):
                for x, v in enumerate(zeile):
                    if v:
                        for dy in range(zelle):
                            for dx in range(zelle):
                                px[(x + rand) * zelle + dx, (y + rand) * zelle + dy] = (0, 0, 0)
            img.save(ziel / name.replace(".svg", ".png"))
        except ImportError:
            pass
    return ziel

def schreiben(alle):
    for band in (1, 2, 3):
        daten = {"band": band, "datum": DATUM,
                 "hinweis": "Fan-Vorschläge, keine offiziellen Profile. "
                            "Profile und Punkte stehen in der offiziellen Infinity Army.",
                 "listen": [l for l in alle if l["band"] == band]}
        (ROOT / f"band{band}/LISTEN.json").write_text(
            json.dumps(daten, ensure_ascii=False, indent=1), encoding="utf-8")
    zeilen = ["# Army-Listen: Prüfung aller 60 Listen", "",
              f"Stand: {DATUM}. Erzeugt mit `tools/army/listen_design.py` aus den "
              "offiziellen Army-Daten (lokal, nicht im Git). Geprüft je Liste: "
              "Punkte, SWC, genau 1 Lieutenant, AVA, max. 15 Trooper, Gruppen "
              "höchstens 10, Code-Roundtrip byte-identisch und Punkte/SWC nach "
              "Dekodierung gleich. Nicht geprüft: Fireteam- und sonstige "
              "Spezialregeln, Sichtprüfung in der Web-Army (steht aus; ein "
              "erreichbarer Link ist kein Anzeigebeweis).", "",
              "## Abweichungen zur Besetzung", ""]
    zeilen += [f"- {a}" for a in ABWEICHUNGEN]
    zeilen += ["", "## Alle 60 Listen", "",
               "| Liste | Punkte | SWC | Trooper | Lieutenant | Roundtrip |",
               "|---|---|---|---|---|---|"]
    for l in alle:
        zeilen.append(f"| {l['name']} | {l['punkte']}/{l['punkte_limit']} | "
                      f"{l['swc']:g} | {l['trooper']} | {l['lieutenants']} | OK |")
    zeilen += ["", f"Gesamt: {len(alle)} Listen, "
               f"{sum(1 for l in alle if l['punkte'] == l['punkte_limit'])} exakt am Limit, "
               f"alle innerhalb von 5 Punkten am Limit, alle SWC im Rahmen, "
               "alle genau 1 Lieutenant (Band 3 regelkonform).", ""]
    (ROOT / "inhalt/LISTEN-PRUEFUNG.md").write_text("\n".join(zeilen), encoding="utf-8")

# ---------- HTML- und PDF-Bausteine für die Bau-Programme ----------
LESER_ERKLAERUNG = (
    "Die benannten Figuren sind die Menschen aus dem Roman. Alles andere ist Verstärkung für den Tisch: Einheiten, die deine Armee auf 150 oder 300 Punkte bringen, aber keine Romanfiguren sind. Du darfst sie durch eigene Modelle ersetzen, die Geschichte bleibt dieselbe. Die 150er-Liste ist die kleine Fassung: Ihr Kern sind die Figuren aus dem Akt, der Rest füllt auch dort auf 150 Punkte auf. Die 300er-Liste ist die 150er plus Zusatz: Du stellst dieselben Figuren auf und nimmst weitere dazu. Wer nur die Geschichte spielen will, nimmt die 150er-Liste.")

# ---------- Charakter-Sheets je Listenmitglied ----------
# Daten: charakter-sheets/slot-zuordnung.json (jeder Slot -> Figur Nr.),
# charakterbuch/CHARAKTERBUCH.md (Texte/Bilder aller Figuren).
# Keine offiziellen Profilwerte, nur Army-Link/Code der Liste.
_sheet_cache = {}

def _sheet_daten():
    """Figuren aus charakterbuch/CHARAKTERBUCH.md (eine Quelle), nicht aus
    der veränderlichen figuren.json. Extraktion wie band3 figuren72()."""
    if "figuren" not in _sheet_cache:
        import re as _re
        import sys
        sys.path.insert(0, str(ROOT / "tools"))
        from leserfassung import lese
        text = lese((ROOT / "charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8"))
        out = []
        for sec in _re.split(r"\n(?=## \d+\. )", text)[1:]:
            m = _re.match(r"## (\d+)\. (.+)", sec)
            nr, name = int(m.group(1)), m.group(2).strip()
            role, abschnitte = "", {}
            for key in ["Beschreibung", "Leben und Familie", "Werdegang", "Preis",
                        "Andenken", "Beziehungen", "Hierarchie", "Roman: Open or Burn",
                        "Roman: Paper Flag", "Roman: Two Lieutenants",
                        "Roman: Shasvastii-Track", "Roman: Listen-Verstärkung",
                        "Zeitlinie", "Freizeit", "Prompt-Profil"]:
                mm = _re.search(rf"\*\*{_re.escape(key)}[^*]*:\*\*\s*(.+?)(?:\n\n|\Z)", sec, _re.S)
                if mm:
                    abschnitte[key] = _re.sub(r"\s+", " ", mm.group(1)).strip()
            for line in sec.splitlines()[1:4]:
                if line.strip().startswith("**") and ":" not in line:
                    role = line.strip().strip("*")
            for para in [x.strip() for x in sec.split("\n\n")][1:]:
                if para and not para.startswith("**") and not para.startswith("![") and not para.startswith("*"):
                    abschnitte.setdefault("Beschreibung", _re.sub(r"\s+", " ", para).strip())
                    break
            out.append({"nr": nr, "name": name, "rolle": role,
                        "fraktion": role.split("·")[0].strip(),
                        "bilder": [f"assets/img/figur-{nr:02d}-{i}.webp" for i in (1, 2, 3)],
                        "abschnitte": abschnitte})
        _sheet_cache["figuren"] = {f["nr"]: f for f in out}
        slots = json.loads((ROOT / "charakter-sheets/slot-zuordnung.json").read_text(encoding="utf-8"))
        _sheet_cache["slots"] = {(s["band"], s["mission"], s["team"], s["punkte"]): s for s in slots}
        _sheet_cache["alle_slots"] = slots
    return _sheet_cache["figuren"], _sheet_cache["slots"]

def _ausweis(name):
    """Rundes Ausweisbild wie auf der Charakterseite (tools/baue_figuren.py)."""
    import sys
    sys.path.insert(0, str(ROOT / "tools"))
    from baue_figuren import slug
    s = slug(name)
    if (ROOT / f"docs/assets/img/ausweis/{s}.webp").exists() or \
            (ROOT / f"bilder/spielkarten/{s}-ausweis.webp").exists():
        return f"assets/img/ausweis/{s}.webp"
    return ""

def _figur_zeile(eintrag, liste, karten):
    import sys
    sys.path.insert(0, str(ROOT / "tools/karten"))
    from zuordnung import karte_fuer
    figuren, _ = _sheet_daten()
    f = figuren[eintrag["nr"]]
    esc = html.escape
    name = f["name"].split(" (")[0]
    m = re.search(r"\((.*)\)$", eintrag["rolle"])
    rolle = m.group(1) if m else eintrag["rolle"]
    stem = karte_fuer(eintrag["nr"], liste["name"], karten)
    bild = _ausweis(f["name"])
    rund = (f'<img loading="lazy" src="{bild}" alt="">' if bild
            else esc("".join(w[0] for w in name.split()[:2])))
    daten = (f' data-karte="{stem}" data-name="{esc(name)}" data-bild="{bild}"' if stem else " disabled")
    return (f'<div class="lk-reihe">'
            f'<button type="button" class="lk-karte lk-rund" aria-label="Karte von {esc(name)}"{daten}>{rund}</button>'
            f'<div class="lk-text"><b>{esc(name)}</b><span>{esc(rolle)}</span>'
            f'<a href="charaktere.html#figur-{eintrag["nr"]}">Zur Figur ›</a></div>'
            f'<button type="button" class="lk-karte lk-knopf"{daten}>{"Karte" if stem else "Karte folgt"}</button></div>')

def figuren_html_liste(liste, karten):
    """Alle Mitglieder einer Liste: rundes Bild, Name, Knopf zur Spielkarte."""
    _, slots = _sheet_daten()
    s = slots.get((liste["band"], liste["mission"], liste["team"], liste["punkte_limit"]))
    if not s:
        return ""
    # Band 2 veröffentlicht: nur Figuren 1-56
    da = [e for e in s["mitglieder"] if not (liste.get("band") == 2 and e["nr"] > 56)]
    roman = [e for e in da if not e["rolle"].startswith("Verstärkung")]
    rest = [e for e in da if e["rolle"].startswith("Verstärkung")]
    out, stems = [], []
    for titel, gruppe in (("Aus dem Roman", roman), ("Verstärkung für den Tisch", rest)):
        if gruppe:
            out.append(f'<div class="lk-gruppe">{titel}</div>')
            out += [_figur_zeile(e, liste, karten) for e in gruppe]
    stems = [m for m in re.findall(r'class="lk-karte lk-knopf" data-karte="([^"]+)"', "".join(out))]
    if stems:
        out.append(f'<a class="lk-breit" href="drucken.html?k={",".join(stems)}">Alle Karten dieser Liste drucken (PDF)</a>'
                   '<button type="button" class="lk-netz lk-breit">Karten für den Spieltisch speichern (ohne Netz)</button>')
    return "".join(out)

def listen_html(band, mission):
    """Figuren und Karten je Mission, aus bandX/LISTEN.json."""
    import sys
    sys.path.insert(0, str(ROOT / "tools/karten"))
    from zuordnung import alle_karten
    daten = json.loads((ROOT / f"band{band}/LISTEN.json").read_text(encoding="utf-8"))
    listen = [l for l in daten["listen"] if l["mission"] == mission]
    if not listen:
        return ""
    karten = alle_karten()
    esc = html.escape
    punkte = sorted({l["punkte_limit"] for l in listen})
    teile = ['<link rel="stylesheet" href="assets/listen.css"><script src="assets/listen.js" defer></script>'
             '<style>.army-code{word-break:break-all;font-size:.8em}'
             '.liste{margin:1rem 0}.liste figure img{background:#fff}</style>'
             '<p>Fan-Vorschläge, keine Pflicht: eigene Listen bleiben erlaubt. '
             'Profile und Punkte stehen in der offiziellen Infinity Army.</p>'
             f'<p>{LESER_ERKLAERUNG}</p>']
    if len(punkte) > 1:
        teile.append('<div class="lk-punkte">' + "".join(
            f'<button type="button" data-punkte="{p}" aria-pressed="false">{p} Punkte</button>'
            for p in punkte) + '</div>')
    for l in listen:
        teile.append(
            f'<div class="liste" data-pkt="{l["punkte_limit"]}"><h4>{esc(l["name"])} — {l["punkte"]} Punkte, '
            f'SWC {l["swc"]:g}, {l["trooper"]} Trooper</h4>'
            + figuren_html_liste(l, karten)
            + f'<p><a class="pdf lk-breit" href="{esc(l["link"])}" target="_blank" rel="noopener">'
            f'In Infinity Army öffnen</a></p>'
            f'<details class="klapp"><summary>Army-Code und QR-Code</summary><div class="klapp-inhalt">'
            f'<p><button type="button" class="pdf" data-copy="{esc(l["code"])}">Code kopieren</button></p>'
            f'<p><code class="army-code">{esc(l["code"])}</code></p>'
            f'<figure><img loading="lazy" src="{esc(l["qr"])}" width="180" height="180" '
            f'alt="QR-Code {esc(l["name"])}">'
            f'<figcaption>QR-Code: {esc(l["name"])} in Infinity Army öffnen.</figcaption></figure>'
            '</div></details></div>')
    teile.append('<script>document.querySelectorAll("[data-copy]").forEach(function(b){'
                 'b.addEventListener("click",function(){navigator.clipboard&&'
                 'navigator.clipboard.writeText(b.getAttribute("data-copy"));'
                 'b.textContent="Code kopiert";});});</script>')
    return "".join(teile)

def listen_pdf_flow(band, mission, B, farbe):
    """Flowables je Mission: Name, Punkte/SWC, Rollen, Code, QR (PNG), Link."""
    from reportlab.lib.units import mm
    from reportlab.platypus import Image as RLImage, Paragraph, Spacer
    daten = json.loads((ROOT / f"band{band}/LISTEN.json").read_text(encoding="utf-8"))
    listen = [l for l in daten["listen"] if l["mission"] == mission]
    fl = [B.heading("LISTEN (INFINITY ARMY)", farbe, 14, before=10),
          Paragraph(B.inline("Fan-Vorschläge, keine Pflicht: eigene Listen bleiben "
                             "erlaubt. Profile und Punkte stehen in der offiziellen "
                             "Infinity Army. QR-Code scannen oder Code in der App "
                             "über „Load Army Code“ laden."), B.body),
          Paragraph(B.inline(LESER_ERKLAERUNG), B.body)]
    for l in listen:
        fl.append(B.heading(f"{l['name'].upper()} — {l['punkte']} PUNKTE, "
                            f"SWC {l['swc']:g}, {l['trooper']} TROOPER", farbe, 11, before=8))
        fl.append(Paragraph(B.inline("; ".join(l["figuren_rollen"]) + "."), B.body))
        qr_png = ROOT / "docs" / l["qr"].replace(".svg", ".png")
        if qr_png.exists():
            fl.append(RLImage(str(qr_png), width=32 * mm, height=32 * mm))
        fl.append(Paragraph(B.inline("Code: " + l["code"]), B.cap))
        fl.append(Paragraph(B.inline("Link: infinitytheuniverse.com/army/list/… "
                                     "(vollständig im QR-Code und in der HTML-Fassung)"), B.cap))
        fl.append(Spacer(1, 4))
    return fl

def sheets_pdf_anhang(band, B, farbe):
    """Anhang Charakter-Sheets: alle Mitglieder der Listen dieses Bands,
    jede Figur einmal, drei Bilder Hochformat, volle Texte aus figuren.json."""
    from reportlab.lib.units import mm
    from reportlab.platypus import Image as RLImage, PageBreak, Paragraph, Spacer, Table, TableStyle
    figuren, _ = _sheet_daten()
    slots = [s for s in _sheet_cache["alle_slots"] if s["band"] == band]
    reihenfolge = []
    for s in slots:
        for e in s["mitglieder"]:
            if e["nr"] not in reihenfolge:
                reihenfolge.append(e["nr"])
    fl = [PageBreak(),
          B.heading(f"ANHANG — DIE FIGUREN DER LISTEN, BAND {band}", farbe, 18, before=0),
          Paragraph(B.inline(
              f"Jedes Mitglied der Army-Listen dieses Bands bekommt ein eigenes "
              f"Porträt: {len(reihenfolge)} Figuren, benannte Romanfiguren "
              f"und Verstärkung voll beschrieben mit Werdegang, Hierarchie und "
              f"Freizeit. Keine offiziellen Profilwerte — Profile stehen in der "
              f"offiziellen Infinity Army, Link und QR-Code stehen bei den Listen."), B.body)]
    for nr in reihenfolge:
        f = figuren.get(nr)
        if not f:
            continue
        listen = sorted({s["liste"] for s in slots
                         for e in s["mitglieder"] if e["nr"] == nr})
        rollen = sorted({e["rolle"] for s in slots
                         for e in s["mitglieder"] if e["nr"] == nr})
        fl.append(PageBreak())
        fl.append(B.heading(f"{nr}. {f['name'].upper()}", farbe, 16, before=0))
        fl.append(Paragraph(B.inline(f.get("rolle", "")), B.body))
        fl.append(Paragraph(B.inline("Listen: " + "; ".join(listen) +
                                     ". Rollen: " + "; ".join(rollen) + "."), B.cap))
        cells = []
        for b, lab in zip(f["bilder"], ["Referenz", "Stimmung", "Freizeit"]):
            path = ROOT / "docs" / b
            if path.exists():
                cells.append([B.thumb(path, max_w_mm=B.COL_W / 3 / mm - 2, max_h_mm=45), Spacer(1, 2),
                              Paragraph(B.inline(f"{f['name']} · {lab}"), B.cap_c)])
        if cells:
            t = Table([cells], colWidths=[B.COL_W / 3.0] * len(cells))
            t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                                   ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                                   ("LEFTPADDING", (0, 0), (-1, -1), 2),
                                   ("RIGHTPADDING", (0, 0), (-1, -1), 2)]))
            fl.append(t)
        for k, v in f.get("abschnitte", {}).items():
            fl.append(Paragraph(B.inline(f"**{k}:** {v}"), B.body))
    return fl

def listen_pdf_flow_einfach(band, mission, h2, body, cap):
    """Flowables je Mission für die einfachen Band-4/5-Builder:
    Name, Punkte/SWC, Rollen, QR (PNG), Code, Link. Stile kommen vom
    Builder (h2/body/cap), keine eigenen Profilwerte."""
    from reportlab.lib.units import mm
    from reportlab.platypus import Image as RLImage, Paragraph, Spacer
    daten = json.loads((ROOT / f"band{band}/LISTEN.json").read_text(encoding="utf-8"))
    listen = [l for l in daten["listen"] if l["mission"] == mission]
    fl = [Paragraph("Listen (Infinity Army)", h2),
          Paragraph("Fan-Vorschläge, keine Pflicht: eigene Listen bleiben "
                    "erlaubt. Profile und Punkte stehen in der offiziellen "
                    "Infinity Army. QR-Code scannen oder Code in der App "
                    "über „Load Army Code“ laden.", body),
          Paragraph(html.escape(LESER_ERKLAERUNG), body)]
    for l in listen:
        fl.append(Paragraph(html.escape(
            f"{l['name']} — {l['punkte']} Punkte, SWC {l['swc']:g}, "
            f"{l['trooper']} Trooper"), h2))
        fl.append(Paragraph(html.escape("; ".join(l["figuren_rollen"]) + "."), body))
        qr_png = ROOT / "docs" / l["qr"].replace(".svg", ".png")
        if qr_png.exists():
            fl.append(RLImage(str(qr_png), width=32 * mm, height=32 * mm))
        fl.append(Paragraph(html.escape("Code: " + l["code"]), cap))
        fl.append(Paragraph(html.escape(
            "Link: " + l["link"]), cap))
        fl.append(Spacer(1, 4))
    return fl

if __name__ == "__main__":
    alle = baue_alle()
    schreiben(alle)
    ziel = qr_dateien(alle)
    print(f"{len(alle)} Listen, LISTEN.json je Band, QR in {ziel}, LISTEN-PRUEFUNG.md")
