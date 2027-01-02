#!/usr/bin/env python3
"""Army-Codes (Infinity Army) selbst erzeugen, dekodieren und prüfen.

Format (aus dem offiziellen Web-Army-Bundle, ListEncoder schema3):
  Base64 (URL-kodiert) über Binärdaten:
    faction:uint, factionSlug:string, name:string, points:uint,
    groups:[{id:uint, reinf?:boolean, options:[
      {id:uint, unit:uint, profileGroup:uint, option:uint,
       specops?:{...}, spectables?:{...}}]}]
  uint: <128 ein Byte; <16384 UInt16BE(wert+32768); sonst UInt32BE(wert+3221225472)
  string: uint-Länge + UTF-8; array: uint-Länge + Elemente;
  optional: Boolean-Byte (0/1) vor dem Wert; boolean: 0/1.
Ältere Codes: schema2 (ohne spectables), schema1 (ohne reinf/spectables).

Daten: offizielle Army-API https://api.corvusbelli.com/army
  GET /infinity/en/metadata, GET /units/en/<factionId>
  (braucht Origin/Referer von infinityuniverse.com, sonst 403)
Ablage lokal unter quellen/army/ — NICHT ins Git, keine Profile veröffentlichen.
Nur Codes/Links und eigene Listen-Namen werden ausgegeben.

Aufruf:
  python3 baue_listen.py test          # Roundtrip bekannter Codes
  python3 baue_listen.py beweis        # Band 1 Mission 1 PanO 300 bauen+prüfen
  python3 baue_listen.py dekodiere CODE
"""
import base64
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATEN = ROOT / "quellen" / "army"
API = "https://api.corvusbelli.com/army"
HEADERS = {"Origin": "https://infinityuniverse.com",
           "Referer": "https://infinityuniverse.com/army/infinity"}


# ---------- Binär-Codec (schema1/2/3) ----------
class Writer:
    def __init__(self):
        self.buf = bytearray()

    def uint(self, v):
        if v < 128:
            self.buf.append(v)
        elif v < 16384:
            self.buf += (v + 32768).to_bytes(2, "big")
        elif v < 2 ** 29:
            self.buf += (v + 3221225472).to_bytes(4, "big")
        else:
            raise ValueError(f"uint zu groß: {v}")

    def boolean(self, v):
        self.buf.append(1 if v else 0)

    def string(self, s):
        b = s.encode("utf-8")
        self.uint(len(b))
        self.buf += b


class Reader:
    def __init__(self, data):
        self.data = data
        self.i = 0

    def uint(self):
        b = self.data[self.i]
        if b < 128:
            self.i += 1
            return b
        if b < 192:
            v = int.from_bytes(self.data[self.i:self.i + 2], "big") - 32768
            self.i += 2
            return v
        v = int.from_bytes(self.data[self.i:self.i + 4], "big") - 3221225472
        self.i += 4
        return v

    def boolean(self):
        v = self.data[self.i]
        self.i += 1
        if v > 1:
            raise ValueError("ungültiges Boolean")
        return bool(v)

    def string(self):
        n = self.uint()
        s = self.data[self.i:self.i + n].decode("utf-8")
        self.i += n
        return s


def encode_list(lst, schema=3):
    """lst: dict faction, factionSlug, name, points, groups[{id, options[{id,unit,profileGroup,option}]}]"""
    w = Writer()
    w.uint(lst["faction"])
    w.string(lst.get("factionSlug", ""))
    w.string(lst["name"])
    w.uint(lst["points"])
    w.uint(len(lst["groups"]))
    for g in lst["groups"]:
        w.uint(g["id"])
        if schema >= 2:
            w.boolean(True)                 # reinf vorhanden
            w.boolean(bool(g.get("reinf", False)))
        w.uint(len(g["options"]))
        for o in g["options"]:
            w.uint(o.get("id", 0))
            w.uint(o["unit"])
            w.uint(o["profileGroup"])
            w.uint(o["option"])
            w.boolean(False)                # specops: keins
            if schema >= 3:
                w.boolean(False)            # spectables: keins
    return urllib.parse.quote(base64.b64encode(bytes(w.buf)).decode(), safe="")


def decode_list(code):
    raw = base64.b64decode(urllib.parse.unquote(code) + "=" * (-len(urllib.parse.unquote(code)) % 4))
    last = None
    for schema in (3, 2, 1):
        try:
            r = Reader(raw)
            lst = {"faction": r.uint(), "factionSlug": r.string(),
                   "name": r.string(), "points": r.uint(), "groups": []}
            for _ in range(r.uint()):
                g = {"id": r.uint(), "options": []}
                if schema >= 2:
                    g["reinf"] = r.boolean() and r.boolean()
                for _ in range(r.uint()):
                    o = {"id": r.uint(), "unit": r.uint(),
                         "profileGroup": r.uint(), "option": r.uint()}
                    if r.boolean():
                        raise ValueError("specops wird nicht dekodiert")
                    if schema >= 3 and r.boolean():
                        raise ValueError("spectables wird nicht dekodiert")
                    g["options"].append(o)
                lst["groups"].append(g)
            if r.i != len(raw):
                raise ValueError(f"{len(raw) - r.i} Bytes übrig")
            lst["_schema"] = schema
            return lst
        except Exception as e:  # nächstes Schema versuchen, wie die Web-Army
            last = e
    raise ValueError(f"Code nicht dekodierbar: {last}")


# ---------- Offizielle Daten (lokal, nicht ins Git) ----------
def hole(pfad, datei):
    DATEN.mkdir(parents=True, exist_ok=True)
    ziel = DATEN / datei
    if not ziel.exists():
        req = urllib.request.Request(f"{API}{pfad}", headers=HEADERS)
        ziel.write_bytes(urllib.request.urlopen(req, timeout=30).read())
    return json.loads(ziel.read_text(encoding="utf-8"))


def metadata():
    return hole("/infinity/en/metadata", "metadata.json")


def fraktion(faction_id):
    return hole(f"/units/en/{faction_id}", f"faction-{faction_id}.json")


# ---------- Liste prüfen: Punkte/SWC/AVA/Lieutenant aus den Daten ----------
def pruefe(lst):
    meta = metadata()
    fac = next(f for f in meta["factions"] if f["id"] == lst["faction"])
    daten = fraktion(lst["faction"])
    units = {u["id"]: u for u in daten["units"]}
    punkte = swc = trooper = lieutenants = 0
    zaehler = {}
    zeilen = []
    for g in lst["groups"]:
        if len(g["options"]) > 10:
            raise ValueError(f"Gruppe {g['id']}: mehr als 10 Trooper")
        for o in g["options"]:
            u = units[o["unit"]]
            pg = next(p for p in u["profileGroups"] if p["id"] == o["profileGroup"])
            opt = next(x for x in pg["options"] if x["id"] == o["option"])
            if opt.get("disabled"):
                raise ValueError(f"{u['name']} Option {o['option']} ist deaktiviert")
            ava = max(p.get("ava", 0) for p in pg["profiles"])
            zaehler[o["unit"]] = zaehler.get(o["unit"], 0) + 1
            if ava != 255 and zaehler[o["unit"]] > ava:
                raise ValueError(f"{u['name']}: AVA {ava} überschritten")
            skills = {s["id"] for p in pg["profiles"] for s in p.get("skills", [])}
            skills |= {s["id"] for s in opt.get("skills", [])}
            if 119 in skills:
                lieutenants += 1
            punkte += opt["points"]
            swc += float(opt["swc"])
            trooper += opt.get("minis", 1)
            zeilen.append((g["id"], u["name"], opt["name"], opt["points"], float(opt["swc"]),
                           o.get("rolle", "")))
    return {"faction": fac["name"], "version": daten.get("version"),
            "punkte": punkte, "swc": swc, "trooper": trooper,
            "lieutenants": lieutenants, "zeilen": zeilen}


# ---------- Beweis-Liste: Band 1 Mission 1, PanO 300 ----------
# (unit, profileGroup, option, Rolle) — IDs aus den offiziellen Daten,
# Punkte/SWC rechnet pruefe() aus denselben Daten, nichts erfunden.
BEWEIS = {
    "faction": 101, "factionSlug": "panoceania",
    "name": "Band 1 Mission 1 PanO 300", "points": 300,
    "groups": [
        {"id": 1, "options": [
            {"id": 0, "unit": 5, "profileGroup": 1, "option": 7, "rolle": "Mara Voss (Lieutenant)"},
            {"id": 0, "unit": 1, "profileGroup": 1, "option": 6, "rolle": "Denis Adeyemi (Hacker)"},
            {"id": 0, "unit": 1, "profileGroup": 1, "option": 1, "rolle": "Lina Park (Fusilierin)"},
            {"id": 0, "unit": 8, "profileGroup": 1, "option": 3, "rolle": "Aquila Guard"},
            {"id": 0, "unit": 9, "profileGroup": 1, "option": 2, "rolle": "Swiss Guard"},
            {"id": 0, "unit": 3, "profileGroup": 1, "option": 2, "rolle": "Nisse"},
            {"id": 0, "unit": 14, "profileGroup": 1, "option": 1, "rolle": "Trauma-Doc"},
            {"id": 0, "unit": 16, "profileGroup": 1, "option": 1, "rolle": "Pathfinder Dronbot"},
            {"id": 0, "unit": 19, "profileGroup": 1, "option": 1, "rolle": "Fugazi Dronbot"},
            {"id": 0, "unit": 19, "profileGroup": 1, "option": 1, "rolle": "Fugazi Dronbot"},
        ]},
        {"id": 2, "options": [
            {"id": 0, "unit": 36, "profileGroup": 1, "option": 1, "rolle": "Peacemaker"},
            {"id": 0, "unit": 15, "profileGroup": 1, "option": 1, "rolle": "Machinist"},
            {"id": 0, "unit": 1, "profileGroup": 1, "option": 8, "rolle": "Fusilier (Forward Observer)"},
            {"id": 0, "unit": 38, "profileGroup": 1, "option": 1, "rolle": "Mulebot"},
            {"id": 0, "unit": 38, "profileGroup": 1, "option": 1, "rolle": "Mulebot"},
        ]},
    ],
}

BEKANNTE_CODES = [
    # unclesrouges Code: PanOceania, "Band 1 Mission 1", 1 Fusilier
    "ZQpwYW5vY2VhbmlhEEJhbmQgMSBNaXNzaW9uIDGBLAEBAQABAAEBAQAA",
    # Starmada-Liste aus dem Netz (schema3, 2 Gruppen, 15 Trooper)
    "g%2BoIc3Rhcm1hZGEBIIEsAgEBAAoAhbABAwAAAIWwAQQAAACFsAEFAAAAhksBAgAAAIZJAQUAAACGSQEFAAAAhecBBQAAAIX5AQQAAACF%2BQEDAAAAhegBBAAAAgEABQCF4QEBAAAAhbUBBAAAAIW2AQEAAACFpwEIAAAAhb0BAQAA",
]


def test():
    ok = True
    for code in BEKANNTE_CODES:
        lst = decode_list(code)
        neu = encode_list(lst, schema=lst["_schema"])
        gleich = urllib.parse.unquote(neu) == urllib.parse.unquote(code).rstrip("=")
        ok &= gleich
        print(f"schema{lst['_schema']} {lst['factionSlug']} {lst['name']!r} "
              f"{lst['points']} Punkte, {sum(len(g['options']) for g in lst['groups'])} Trooper, "
              f"Roundtrip byte-identisch: {gleich}")
    print("TEST", "OK" if ok else "FEHLER")
    return ok


def beweis():
    erg = pruefe(BEWEIS)
    for gid, uname, oname, pts, swc, rolle in erg["zeilen"]:
        print(f"Gruppe {gid}  {rolle:32s} {uname} / {oname}  {pts} Punkte, SWC {swc}")
    print(f"\n{erg['faction']} (Army-Version {erg['version']}): {erg['punkte']}/300 Punkte, "
          f"SWC {erg['swc']}/6, {erg['trooper']} Trooper, {erg['lieutenants']} Lieutenant")
    assert erg["punkte"] <= 300 and erg["swc"] <= 6 and erg["trooper"] <= 15
    assert erg["lieutenants"] == 1
    code = encode_list(BEWEIS)
    zurueck = decode_list(code)
    assert encode_list(zurueck) == code, "Roundtrip eigener Liste fehlgeschlagen"
    print(f"\nCode: {code}")
    print(f"Link: https://infinitytheuniverse.com/army/list/{code}")
    print("Roundtrip eigener Liste: OK")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "beweis"
    if cmd == "test":
        sys.exit(0 if test() else 1)
    elif cmd == "beweis":
        beweis()
    elif cmd == "dekodiere":
        print(json.dumps(decode_list(sys.argv[2]), indent=1, ensure_ascii=False))
    else:
        print(__doc__)
        sys.exit(2)
