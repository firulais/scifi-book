#!/usr/bin/env python3
"""Charakter-Sheets zusammenführen: Chunk-Texte -> CHARAKTERBUCH.md,
figuren.json, charaktere.html, Missions-HTML. PDFs bauen die Band-Programme.
Aufruf: python3 tools/army/baue_charakter_sheets.py [--nur-pruefen]
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FELDER = ["beschreibung", "leben", "werdegang", "preis", "andenken",
          "beziehungen", "hierarchie", "roman", "freizeit", "prompt_profil"]

def lade_neue():
    roster = {f["nr"]: f for f in json.loads(
        (ROOT / "charakter-sheets/roster.json").read_text(encoding="utf-8"))}
    neue = {}
    for p in sorted((ROOT / "charakter-sheets/chunks").glob("text-*.json")):
        for f in json.loads(p.read_text(encoding="utf-8")):
            neue[f["nr"]] = f
    fehlend = sorted(set(roster) - set(neue))
    assert not fehlend, f"Texte fehlen: {fehlend}"
    for nr, f in neue.items():
        for feld in FELDER + ["name", "rolle", "fraktion"]:
            assert f.get(feld), (nr, feld)
        assert f["name"] == roster[nr]["name"], (nr, f["name"], roster[nr]["name"])
    return roster, neue

def pruefe_bilder(roster):
    from PIL import Image
    import hashlib
    fehlend, quer, doppelt = [], [], []
    for nr in sorted(roster):
        hashes = []
        for rel in (f"bilder/referenz/sheet-{nr}.webp",
                    f"bilder/stimmung/sheet-{nr}.webp",
                    f"bilder/freizeit/sheet-{nr}-freizeit.webp"):
            p = ROOT / rel
            if not p.exists():
                fehlend.append(rel); continue
            im = Image.open(p)
            if im.height <= im.width:
                quer.append((rel, im.size))
            hashes.append(hashlib.md5(p.read_bytes()).hexdigest())
        if len(set(hashes)) < len(hashes):
            doppelt.append(nr)
    assert not fehlend, f"Bilder fehlen: {fehlend[:20]} ({len(fehlend)})"
    assert not quer, f"Querformat: {quer[:20]}"
    assert not doppelt, f"Gleiche Bilder je Figur: {doppelt}"
    return len(roster) * 3

def charakterbuch_erweitern(roster, neue):
    p = ROOT / "charakterbuch/CHARAKTERBUCH.md"
    text = p.read_text(encoding="utf-8")
    gesamt = 72 + len(roster)
    if f"## {gesamt}." in text:
        print("CHARAKTERBUCH.md bereits erweitert")
        return gesamt
    text = text.replace("72 Charaktere", f"{gesamt} Charaktere", 1)
    # Inhaltsverzeichnis ergänzen: nach Eintrag 72
    toc = []
    for nr in sorted(neue):
        toc.append(f"{nr}. {neue[nr]['name']}")
    text = re.sub(r"(72\. Ruth Kaminski\n)", r"\1" + "\n".join(toc) + "\n", text, count=1)
    abschnitte = []
    for nr in sorted(neue):
        f, r = neue[nr], roster[nr]
        listen = sorted({o["liste"] for o in r["vorkommen"]})
        abschnitte.append(f"""## {nr}. {f['name']}

**{f['rolle']}**

{f['beschreibung']}

**Leben und Familie:** {f['leben']}

**Werdegang — Gutes, Schlechtes, warum sie/er es wurde und nicht der Kollege:** {f['werdegang']}

**Preis:** {f['preis']}

**Andenken:** {f['andenken']}

**Beziehungen:** {f['beziehungen']}

**Hierarchie:** {f['hierarchie']}

**Roman: Listen-Verstärkung:** {f['roman']} Listen: {'; '.join(listen)}.

**Freizeit:** {f['freizeit']}

**Prompt-Profil:** {f['prompt_profil']}

![Referenzbild {f['name']}](../bilder/referenz/sheet-{nr}.webp)

*Referenzbild: {f['name']}*

![Stimmungsbild {f['name']}](../bilder/stimmung/sheet-{nr}.webp)

*Stimmungsbild: {f['name']} im Einsatz*

![Freizeitbild {f['name']}](../bilder/freizeit/sheet-{nr}-freizeit.webp)

*Freizeitbild: {f['name']}*
""")
    text = text.rstrip() + "\n\n" + "\n".join(abschnitte)
    p.write_text(text, encoding="utf-8")
    print(f"CHARAKTERBUCH.md: {gesamt} Charaktere")
    return gesamt

def figuren_und_html(gesamt):
    sys.path.insert(0, str(ROOT / "band3"))
    sys.path.insert(0, str(ROOT / "tools"))
    sys.path.insert(0, str(ROOT / "tools/army"))
    import baue_html_band3 as B3
    figuren = B3.figuren72()
    assert len(figuren) == gesamt, len(figuren)
    (ROOT / "hoerbuch-build/tools/hoerbuch/figuren.json").write_text(
        json.dumps(figuren, ensure_ascii=False, indent=1), encoding="utf-8")
    docs = ROOT / "pages-upload/docs"
    (docs / "charaktere.html").write_text(B3.charaktere(figuren), encoding="utf-8")
    print(f"figuren.json + charaktere.html: {len(figuren)} Figuren")
    return figuren

def missions_html():
    sys.path.insert(0, str(ROOT / "tools"))
    sys.path.insert(0, str(ROOT / "tools/army"))
    sys.path.insert(0, str(ROOT / "band2"))
    sys.path.insert(0, str(ROOT / "band3"))
    import baue_html as H
    docs = ROOT / "pages-upload/docs"
    (docs / "missionen.html").write_text(H.baue_missionen(H.unterschriften()[1]), encoding="utf-8")
    import baue_html_band2 as B2
    (docs / "missionen2.html").write_text(B2.missionen2(), encoding="utf-8")
    import baue_html_band3 as B3
    (docs / "missionen3.html").write_text(B3.missionen3(), encoding="utf-8")
    for name in ("missionen.html", "missionen2.html", "missionen3.html"):
        t = (docs / name).read_text(encoding="utf-8")
        print(name, "Listen:", t.count("Charakter-Sheets dieser Liste"),
              "Sheets:", t.count('class="klapp sheet"'))

if __name__ == "__main__":
    roster, neue = lade_neue()
    n = pruefe_bilder(roster)
    print(f"Texte {len(neue)}, Bilder {n} Hochformat, keine Dubletten je Figur")
    if "--nur-pruefen" not in sys.argv:
        gesamt = charakterbuch_erweitern(roster, neue)
        figuren_und_html(gesamt)
        missions_html()
