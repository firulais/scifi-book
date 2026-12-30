#!/usr/bin/env python3
"""40 Army-Listen Band 4/5 designen, LISTEN.json + QR + Prüfung erzeugen.

Wie listen_design.py (Band 1-3): Grundlage sind die Missionsbücher
Band 4/5 und band4/FIGUREN.md / band5/FIGUREN.md, Encoder/Prüfung aus
baue_listen.py, offizielle Daten lokal unter quellen/army/ (nicht ins
Git, keine Profile veröffentlichen; ausgegeben werden nur Namen,
Punkte/SWC-Summen, Codes, Links).

Teams: Band 4/5 PanOceania (101) gegen ALEPH Operations Subsection of
the SSS (703). Abweichungen, weil die Army die Romanrolle so nicht
führt, stehen in ABWEICHUNGEN und in der Prüfung.

Aufruf mit der venv (ReportLab/Pillow für QR):
  band3/.venv/bin/python tools/army/listen_design_band45.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from baue_listen import decode_list, encode_list, metadata, pruefe
from listen_design import E, POOLS, gruppen, loese, qr_dateien

ROOT = Path(__file__).resolve().parents[2]
LINK = "https://infinitytheuniverse.com/army/list/{}"
DATUM = "2026-12-29"

# Füller-Pool ALEPH SSS: generische Einheiten, keine benannten Charaktere,
# keine Söldner (IDs >= 10000), keine Spec-Ops/Team-Ops, keine Netrods/Yudbots.
POOLS[703] = [584, 587, 59, 109, 110, 185, 590, 591, 592, 593, 596, 600,
              950, 1128, 1174, 1178, 1197, 1769, 1770, 1771, 1772, 1898,
              1899, 1901, 1906]

ABWEICHUNGEN = [
    "ALEPH SSS ist die Operations Subsection of the SSS (703).",
    "Sela Armitage (Post-Humans, Proxy Mk.2) hat in der Army keine "
    "Lieutenant-Option: Listen-Lieutenant ist Milo Ferreira (Deva, "
    "Lieutenant-Option), Sela führt im Roman.",
    "DAK-7: keine Dakini in der aktuellen SSS-Armee, als Dikpala Tacbot "
    "(leichte Kampf-Remote mit Combi Rifle) geführt.",
    "Band 4 PanO: Mara Mission 1 Fusilier Lieutenant, Mission 2-4 ORC "
    "Troop Lieutenant, Mission 5 Zivilistin (keine Spielfigur, kein "
    "Lieutenant-Befehl; Listen-Lieutenant ist eine unbenannte "
    "Verstärkung, Denis führt im Roman). Lina Park nur Mission 1-2, "
    "ab Mission 3 Verwundete/Cube-Marker, keine Spielfigur.",
    "Band 5 PanO: Swiss Guard hat in der Army keine Lieutenant-Option: "
    "Mara Voss als Swiss Guard ohne Lieutenant-Option, Listen-Lieutenant "
    "ist Vera Lindqvist (ORC Troop, Lieutenant-Option).",
    "Pater Anselm Riva als Trauma-Doc (Arzt), June/Lina-Cube, Tomas, "
    "Selin, Noemi Sartor, Caspar Vane, Elias Brandt und Ibarra/Braga "
    "sind Zivilisten/Auto-Player, keine eigenen Listenfiguren.",
]

# ---------- Besetzung je Team: Kern (150) und Zusatz (nur 300) ----------
# (unit, option, Rolle[, profileGroup])
def aleph_kern():
    return [(597, 2, "Sela Armitage (Posthuman, Proxy Mk.2)", 2),
            (59, 7, "Kian Osei (Naga, Forward Observer)"),
            (185, 1, "Prisha Nair (Sophotect, Ärztin/Ingenieurin)"),
            (1898, 1, "DAK-7 „Sieben“ (Dikpala Tacbot, Dakini-Ersatz)"),
            (109, 10, "Milo Ferreira (Deva, Lieutenant)")]

def aleph_zusatz():
    return [(600, 2, "Verstärkung: Linie (Thorakitai)"),
            (950, 2, "Verstärkung: Hacker (Danavas)"),
            (110, 5, "Verstärkung: Aufklärung (Garuda Tacbot)"),
            (1129, 1, "Verstärkung: Schwere Linie (Yadu)")]

def pano4(mission):
    denis = (1, 6, "Denis Adeyemi (Fusilier, Hacker)")
    lina = (1, 1, "Lina Park (Fusilierin)")
    if mission == 1:
        kern = [(1, 10, "Mara Voss (Fusilier, Lieutenant)"), denis, lina]
    elif mission in (2, 3, 4):
        kern = [(5, 7, "Mara Voss (ORC Troop, Lieutenant)"), denis]
        if mission == 2:
            kern.append(lina)
    else:  # Mission 5: Mara Zivilistin, Denis führt ohne Lieutenant
        kern = [(1, 10, "Verstärkung: Lieutenant (Fusilier)"), denis]
    zusatz = [(14, 1, "Verstärkung: Sanitäter (Trauma-Doc)"),
              (15, 1, "Verstärkung: Ingenieur (Machinist)"),
              (16, 1, "Verstärkung: Beobachter (Pathfinder Dronbot)"),
              (1, 1, "Verstärkung: Linie 1 (Fusilier)"),
              (1, 8, "Verstärkung: Linie 2 (Fusilier, Forward Observer)"),
              (3, 6, "Verstärkung: Fernkampf (Nisse)")]
    return kern, zusatz

def pano5():
    kern = [(9, 4, "Mara Voss (Swiss Guard)"),
            (1, 6, "Denis Adeyemi (Fusilier, Hacker)"),
            (14, 1, "Pater Anselm Riva (Trauma-Doc, Arzt)"),
            (5, 7, "Vera Lindqvist (ORC Troop, Lieutenant)")]
    zusatz = [(15, 1, "Verstärkung: Ingenieur (Machinist)"),
              (16, 1, "Verstärkung: Beobachter (Pathfinder Dronbot)"),
              (1, 1, "Verstärkung: Linie 1 (Fusilier)"),
              (1, 8, "Verstärkung: Linie 2 (Fusilier, Forward Observer)"),
              (3, 6, "Verstärkung: Fernkampf (Nisse)")]
    return kern, zusatz

def teams(band, mission):
    if band == 4:
        kern, zusatz = pano4(mission)
    else:
        kern, zusatz = pano5()
    return [("PanO", 101, kern, zusatz),
            ("ALEPH", 703, aleph_kern(), aleph_zusatz())]

def baue_alle():
    meta = {f["id"]: f for f in metadata()["factions"]}
    alle = []
    for band in (4, 5):
        for mission in range(1, 6):
            for team, fid, kern, zusatz in teams(band, mission):
                for limit in (300, 150):
                    name = f"Band {band} Mission {mission} {team} {limit}"
                    basis = [E(fid, t[0], t[1], t[2], pg=t[3] if len(t) > 3 else 1)
                             for t in kern]
                    if limit == 300:
                        basis += [E(fid, t[0], t[1], t[2],
                                    pg=t[3] if len(t) > 3 else 1)
                                  for t in zusatz]
                    eintraege = loese(fid, basis, limit,
                                      seed=f"{band}-{mission}-{team}-{limit}")
                    lst = {"faction": fid, "factionSlug": meta[fid]["slug"],
                           "name": name, "points": limit,
                           "groups": gruppen(eintraege, band, team)}
                    erg = pruefe(lst)
                    assert limit - 5 <= erg["punkte"] <= limit, (name, erg)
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
                        "trooper": erg["trooper"],
                        "lieutenants": erg["lieutenants"],
                        "code": code, "link": LINK.format(code),
                        "army_version": erg["version"], "datum": DATUM,
                        "figuren_rollen": [e["rolle"] for e in eintraege],
                        "qr": f"assets/qr/band{band}-mission{mission}-"
                              f"{team.lower()}-{limit}.svg",
                    })
                    print(name, erg["punkte"], "/", limit, "SWC", erg["swc"],
                          erg["trooper"], "Trooper")
    assert len(alle) == 40
    return alle

def schreiben(alle):
    for band in (4, 5):
        daten = {"band": band, "datum": DATUM,
                 "hinweis": "Fan-Vorschläge, keine offiziellen Profile. "
                            "Profile und Punkte stehen in der offiziellen "
                            "Infinity Army.",
                 "abweichungen": ABWEICHUNGEN,
                 "listen": [l for l in alle if l["band"] == band]}
        (ROOT / f"band{band}/LISTEN.json").write_text(
            json.dumps(daten, ensure_ascii=False, indent=1), encoding="utf-8")
    zeilen = ["# Army-Listen Band 4/5: Prüfung aller 40 Listen", "",
              f"Stand: {DATUM}. Erzeugt mit `tools/army/listen_design_band45.py` "
              "aus den offiziellen Army-Daten (lokal unter `quellen/army/`, "
              "nicht im Git). Geprüft je Liste: Punkte, SWC, genau 1 "
              "Lieutenant, AVA, max. 15 Trooper, Gruppen höchstens 10, "
              "Code-Roundtrip byte-identisch und Punkte/SWC nach Dekodierung "
              "gleich. Nicht geprüft: Fireteam- und sonstige Spezialregeln, "
              "Sichtprüfung in der Web-Army (steht aus; ein erreichbarer "
              "Link ist kein Anzeigebeweis).", "",
              "## Abweichungen zur Besetzung", ""]
    zeilen += [f"- {a}" for a in ABWEICHUNGEN]
    zeilen += ["", "## Alle 40 Listen", "",
               "| Liste | Punkte | SWC | Trooper | Lieutenant | Roundtrip |",
               "|---|---|---|---|---|---|"]
    for l in alle:
        zeilen.append(f"| {l['name']} | {l['punkte']}/{l['punkte_limit']} | "
                      f"{l['swc']:g} | {l['trooper']} | {l['lieutenants']} | OK |")
    zeilen += ["", f"Gesamt: {len(alle)} Listen, "
               f"{sum(1 for l in alle if l['punkte'] == l['punkte_limit'])} "
               "exakt am Limit, alle innerhalb von 5 Punkten am Limit, alle "
               "SWC im Rahmen, alle genau 1 Lieutenant.", "",
               "## Einbau", "",
               "- `band4/LISTEN.json` und `band5/LISTEN.json` (je 20 Listen), "
               "QR SVG+PNG je Liste unter `pages-upload/docs/assets/qr/` "
               "(lokal mit ReportLab-Matrix erzeugt, keine Scan-Prüfung).",
               "- HTML: `missionen4.html` / `missionen5.html` je Mission "
               "aufklappbares Feld „Listen (Infinity Army)“ mit Links, "
               "kopierbaren Codes und QR-SVG.",
               "- PDF: Missionsbücher Band 4/5 je Mission Listen mit Code "
               "und QR-PNG.", ""]
    (ROOT / "LISTEN-PRUEFUNG-BAND45.md").write_text(
        "\n".join(zeilen), encoding="utf-8")

if __name__ == "__main__":
    alle = baue_alle()
    schreiben(alle)
    ziel = qr_dateien(alle)
    print(f"{len(alle)} Listen, LISTEN.json Band 4/5, QR in {ziel}, "
          "LISTEN-PRUEFUNG-BAND45.md")
