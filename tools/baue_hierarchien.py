#!/usr/bin/env python3
"""charakterbuch/HIERARCHIEN.md -> docs/hierarchien.html und „Hierarchie“ auf den Charakterkarten.
Wird von tools/baue_figuren.py aufgerufen."""
import html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

STIL = """<style id="hier-stil">
.hk,.hk ul{list-style:none;margin:0;padding:0}
.hk ul{margin-left:12px;padding-left:12px;border-left:2px solid var(--akzent)}
.hk li{margin:0;padding:0;position:relative}
.hk li.weiter::before{content:"";position:absolute;left:26px;top:66px;bottom:-8px;width:2px;background:var(--akzent)}
.hz{display:flex;gap:14px;align-items:flex-start;padding:10px 0;color:inherit;text-decoration:none}
.hz b,.hz span.t{display:block}.hz small{display:block;font-size:.95em;line-height:1.45}
.hb{width:54px;height:54px;flex:none;border-radius:50%;border:2px solid var(--akzent);overflow:hidden;display:grid;place-items:center;font-size:.95rem}
.hb img{width:100%;height:100%;max-width:none;object-fit:cover;margin:0;border:0;border-radius:0}
.hb.amt{border-style:dashed}
.hq{margin:0 0 6px 26px;padding-left:12px;border-left:2px dotted currentColor;opacity:.85}
.hq .hz{padding:5px 0;gap:10px;font-size:.88em}.hq .hb{width:34px;height:34px;border-width:1px;font-size:.75rem}
.hg{display:grid;grid-template-columns:repeat(auto-fill,minmax(84px,1fr));gap:12px;padding:8px 0}
.hg a{text-align:center;font-size:.8rem;line-height:1.25;color:inherit;text-decoration:none}.hg .hb{margin:0 auto 4px}
.hk details{margin:6px 0}.hk summary{cursor:pointer;padding:6px 0}
.hk li.ich>.hz{background:color-mix(in srgb,var(--akzent) 16%,transparent);border-radius:12px;box-shadow:0 0 0 2px var(--akzent)}
.hk li.ich>.hz .hb{border-width:3px}
.uk{font-size:.75rem;letter-spacing:.1em;text-transform:uppercase;color:var(--akzent);margin:18px 0 4px}
</style>"""


def nummern(text):
    for teil in text.split(","):
        a, _, b = teil.strip().partition("-")
        yield from range(int(a), int(b or a) + 1)


def lesen():
    text = (ROOT / "charakterbuch/HIERARCHIEN.md").read_text(encoding="utf-8")
    ketten = []
    for block in re.split(r"(?m)^## ", text)[1:]:
        zeilen = block.split("\n")
        key, titel, band = (x.strip() for x in zeilen[0].split("|"))
        k = {"key": key, "titel": titel, "band": int(band), "intro": "", "baum": [], "quer": [], "spaeter": []}
        stapel = [(-1, k["baum"])]
        for z in zeilen[1:]:
            if not z.strip():
                continue
            if m := re.fullmatch(r"( *)- (.+)", z):
                tiefe, rest = len(m[1]) // 2, m[2]
                if rest.startswith("+"):
                    name, ids = rest[1:].split(":")
                    knoten = {"art": "gruppe", "name": name, "ids": list(nummern(ids))}
                else:
                    wer, satz = (x.strip() for x in rest.split("|", 1))
                    knoten = ({"art": "amt", "name": wer[1:]} if wer.startswith("@")
                              else {"art": "figur", "nr": int(wer)})
                    knoten["satz"] = satz
                knoten["unter"] = []
                while stapel[-1][0] >= tiefe:
                    stapel.pop()
                stapel[-1][1].append(knoten)
                stapel.append((tiefe, knoten["unter"]))
            elif m := re.fullmatch(r"~ (\d+) (\d+) \| (.+)", z):
                k["quer"].append((int(m[1]), int(m[2]), m[3]))
            elif m := re.fullmatch(r"! (\d+) \| (.+)", z):
                k["spaeter"].append((int(m[1]), m[2]))
            elif not k["intro"] and not z.startswith(("-", "~", "!")):
                k["intro"] = z.strip()
            else:
                raise SystemExit(f"HIERARCHIEN.md: Zeile unlesbar: {z!r}")
        ketten.append(k)
    return ketten


class Seite:
    def __init__(self, figuren, bilder, kern, initialen):
        self.name = {nr: name.split(",")[0] for nr, name, *_ in figuren}
        self.bild, self.initialen = bilder, initialen

    def kreis(self, nr):
        innen = (f'<img loading="lazy" src="{self.bild[nr]}" alt="">' if nr in self.bild
                 else self.initialen(self.name[nr]))
        return f'<span class="hb">{innen}</span>'

    def zeile(self, nr, satz="", ziel="charaktere.html"):
        return (f'<a class="hz" href="{ziel}#figur-{nr}">{self.kreis(nr)}<span class="t"><b>{html.escape(self.name[nr])}</b>'
                f'<small>{html.escape(satz)}</small></span></a>')

    def amt(self, knoten):
        return (f'<div class="hz"><span class="hb amt">★</span><span class="t"><b>{html.escape(knoten["name"])}</b>'
                f'<small>{html.escape(knoten["satz"])}</small></span></div>')

    def gruppe(self, knoten, ziel="charaktere.html", ohne=None):
        ids = [i for i in knoten["ids"] if i != ohne]
        felder = "".join(f'<a href="{ziel}#figur-{i}">{self.kreis(i)}{html.escape(self.name[i])}</a>' for i in ids)
        return f'<details><summary>{html.escape(knoten["name"])} ({len(ids)})</summary><div class="hg">{felder}</div></details>'

    def baum(self, knoten_liste, quer, gezeigt):
        """Eine Stufe mit nur einem Nachfolger läuft ohne Einrückung weiter (Handybreite)."""
        aus = []
        for k in knoten_liste:
            if k["art"] == "gruppe":
                aus.append(f"<li>{self.gruppe(k)}</li>")
                continue
            li = '<li class="weiter">' if sum(u["art"] != "gruppe" for u in k["unter"]) == 1 else "<li>"
            if k["art"] == "amt":
                aus.append(f"{li}{self.amt(k)}</li>")
            else:
                aus.append(f'{li}{self.zeile(k["nr"], k["satz"])}')
                eigene = [(b if a == k["nr"] else a, s) for a, b, s in quer if k["nr"] in (a, b)]
                neu = [(x, s) for x, s in eigene if s not in gezeigt]
                gezeigt.update(s for _, s in neu)
                if neu:
                    aus.append('<div class="hq">' + "".join(self.zeile(x, s) for x, s in neu) + "</div>")
                aus.append("</li>")
            personen = [u for u in k["unter"] if u["art"] != "gruppe"]
            if len(personen) == 1:
                aus.append(self.baum(personen, quer, gezeigt))
                aus += [f"<li>{self.gruppe(u)}</li>" for u in k["unter"] if u["art"] == "gruppe"]
            elif k["unter"]:
                aus.append(f'<li><ul>{self.baum(k["unter"], quer, gezeigt)}</ul></li>')
        return "".join(aus)

    def kette(self, k):
        gezeigt = set()
        inhalt = f'<p>{html.escape(k["intro"])}</p><ul class="hk">{self.baum(k["baum"], k["quer"], gezeigt)}</ul>'
        rest = [(a, b, s) for a, b, s in k["quer"] if s not in gezeigt]
        if rest:
            inhalt += '<p class="uk">Weitere Verbindungen</p><div class="hq">' + "".join(
                self.zeile(a, s) for a, b, s in rest) + "</div>"
        if k["spaeter"]:
            inhalt += ("<details><summary>Was sich später ändert (verrät Handlung)</summary><ul>"
                       + "".join(f"<li>{html.escape(s)}</li>" for _, s in k["spaeter"]) + "</ul></details>")
        ab = f" · ab Band {k['band']}" if k["band"] > 1 else ""
        return (f'<details class="klapp " id="{k["key"]}"><summary>{html.escape(k["titel"])}{ab}</summary>'
                f'<div class="klapp-inhalt">{inhalt}</div></details>')


def orte(ketten):
    """Nr -> [(Kette, Knoten oder Gruppe, Knoten darüber, Geschwister)] in Dateireihenfolge."""
    ergebnis = {}

    def lauf(k, liste, oben):
        for x in liste:
            if x["art"] == "figur":
                ergebnis.setdefault(x["nr"], []).append((k, x, oben, liste))
            elif x["art"] == "gruppe":
                for nr in x["ids"]:
                    ergebnis.setdefault(nr, []).append((k, x, oben, liste))
            lauf(k, x["unter"], x)
    for k in ketten:
        lauf(k, k["baum"], None)
    return ergebnis


def kette_bis(s, nr, k, x):
    """Kette von der Spitze bis zur Figur (hervorgehoben), darunter die direkt Unterstellten."""
    def pfad(liste, davor):
        for y in liste:
            if y is x:
                return davor
            if (p := pfad(y["unter"], davor + [y])) is not None:
                return p
    oben = [y for y in pfad(k["baum"], []) if y["art"] != "gruppe"]
    als = lambda y: s.amt(y) if y["art"] == "amt" else s.zeile(y["nr"], y["satz"], "")
    satz = x["satz"] if x["art"] == "figur" else f"Gehört zur Gruppe „{x['name']}“."
    unter = x["unter"] if x["art"] == "figur" else []
    if not oben and not unter:
        return ""
    aus = "".join(f'<li class="weiter">{als(y)}</li>' for y in oben)
    aus += f'<li class="ich">{s.zeile(nr, satz, "")}</li>'
    if unter:
        aus += "<li><ul>" + "".join(
            f'<li>{s.gruppe(u, "") if u["art"] == "gruppe" else als(u)}</li>' for u in unter) + "</ul></li>"
    return f'<ul class="hk">{aus}</ul>'


def umfeld(s, nr, ort, ketten):
    """Abschnitt „Hierarchie“ einer Karte; dazu, ob er das alte Textfeld ersetzt."""
    teile, kette = [], ""

    def abschnitt(titel, inhalt):
        if inhalt:
            teile.append(f'<p class="uk">{titel}</p>{inhalt}')
    if ort:
        k, x, oben, liste = ort[0]
        kette = kette_bis(s, nr, k, x)
        abschnitt(html.escape(k["titel"]), kette)
        neben = ([g["nr"] for g in liste if g["art"] == "figur" and g["nr"] != nr] if x["art"] == "figur"
                 else [i for i in x["ids"] if i != nr])
        if neben:
            name = "Neben mir" if x["art"] == "figur" else x["name"]
            teile.append(s.gruppe({"name": name, "ids": neben}, ""))
    wichtig, gesehen = "", set()
    for k in ketten:
        for a, b, satz in k["quer"]:
            # Wendungen späterer Bände nicht offen auf früheren Figuren zeigen
            if nr in (a, b) and satz not in gesehen and (not ort or k["band"] <= ort[0][0]["band"]):
                gesehen.add(satz)
                wichtig += s.zeile(b if a == nr else a, satz, "")
    abschnitt("Wichtig für mich", wichtig)
    if ort:
        k, x, *_ = ort[0]
        satz = x.get("satz") or f"Gehört zur Gruppe „{x['name']}“."
        abschnitt("Im großen Ganzen", f'<p>{html.escape(satz)} {html.escape(k["intro"])}</p>'
                  f'<p><a href="hierarchien.html#{k["key"]}">Alle Ketten: Seite Hierarchien</a></p>')
        spaeter = "".join(f"<p>{html.escape(t)}</p>" for i, t in k["spaeter"] if i == nr)
        for y, z, *_ in ort[1:]:
            if y["key"] != k["key"]:
                spaeter += (f'<p class="uk">{html.escape(y["titel"])} · ab Band {y["band"]}</p>'
                            + kette_bis(s, nr, y, z))
        if spaeter:
            teile.append(f"<details><summary>Später (verrät Handlung)</summary>{spaeter}</details>")
    if not teile:
        return "", False
    return ('<details class="klapp "><summary>Hierarchie</summary><div class="klapp-inhalt">'
            + "".join(teile) + "</div></details>"), bool(kette)


OEFFNEN = """<script>(function(){function auf(){var e=location.hash&&document.getElementById(location.hash.slice(1));
if(!e)return;for(var p=e;p;p=p.parentElement){if(p.tagName==="DETAILS")p.open=true;}e.scrollIntoView();}
addEventListener("hashchange",auf);auf();})();</script>"""


def bauen(figuren, bilder, kern, initialen):
    ketten = lesen()
    s = Seite(figuren, bilder, kern, initialen)
    ort = orte(ketten)
    ohne = [f"{nr} {s.name[nr]}" for nr in s.name if nr not in ort]
    if ohne:
        print("Hierarchien: Figuren ohne Kette:", ", ".join(ohne))

    p = ROOT / "docs/charaktere.html"
    seite = p.read_text(encoding="utf-8")
    anzahl = 0
    if "function auf()" in seite:
        return
    if 'id="hier-stil"' not in seite:
        teile = re.split(r'(?=<details class="klapp[^"]*" id="figur-\d+")', seite)
        for i, teil in enumerate(teile[1:], 1):
            nr = int(re.search(r'id="figur-(\d+)"', teil)[1])
            block, ersetzt = umfeld(s, nr, ort.get(nr, []), ketten)
            if ersetzt:
                teil = re.sub(r'(?s)<details class="klapp "><summary>Hierarchie</summary>'
                              r'<div class="klapp-inhalt">.*?</div></details>', "", teil)
            stelle = teil.find('<details class="klapp "><summary>Beschreibung')
            if stelle < 0:
                stelle = teil.find('<details class="klapp "><summary>Werdegang')
            assert stelle > 0, f"Figur {nr}: Einfügestelle fehlt"
            teile[i] = teil[:stelle] + block + teil[stelle:]
            anzahl += bool(block)
        seite = "".join(teile).replace("</head>", STIL + "</head>", 1)
        p.write_text(seite.replace("</body>", OEFFNEN + "</body>", 1), encoding="utf-8")

    kopf = seite[:seite.index("<main>")]
    kopf = re.sub(r"<title>[^<]*</title>", "<title>Hierarchien — Playable Books Human Sphere</title>", kopf)
    kopf = kopf.replace(" class=aktiv", "").replace('href="hierarchien.html"', 'href="hierarchien.html" class=aktiv')
    fuss = seite[seite.index("</main>"):]
    inhalt = ("<main><h1>Hierarchien</h1><p class=\"untertitel\">Wer über wem steht und wie alle zusammenhängen. "
              "Tippe eine Kette an, dann eine Figur.</p>" + "".join(s.kette(k) for k in ketten))
    (ROOT / "docs/hierarchien.html").write_text(
        kopf + inhalt + fuss.replace("</body>", OEFFNEN + "</body>", 1), encoding="utf-8")
    print(f"Hierarchien: {len(ketten)} Ketten, Hierarchie auf {anzahl} Karten")
