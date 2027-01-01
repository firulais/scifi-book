#!/usr/bin/env python3
"""Band 4/5 bauen wie Band 1-3: Web (roman/roman-aleph/missionen/charaktere,
Gelesen-Marker, Zustandsblatt, abhakbare Missionsziele ueber assets/app.js)
+ PDFs (Roman PanO/ALEPH, Missionsbuch) + Index-Navigation.

Aufruf ueber band4/baue_band4.py bzw. band5/baue_band5.py mit
band1/tools/.venv/bin/python. Manuskripte: band<N>/manuskript-pano|aleph/
akt1-5.md, je Track 280 Abschnitte (Haupttrack 100). Vorhandene Bilder aus
band<N>/bilder/ (nur benannte, keine media-generation-Rohdateien) und
Karten missionsbuch-band<N>/svg/mission1-5.svg werden eingebunden.
Keine Uploads: Ausgabe nach docs/ (+ PDF-Kopien in den
Band-Ordnern wie Band 2/3).
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools/army"))
from listen_design import listen_html
import baue_html as H
from lesezeit import lesezeiten, lesezeit_text
from PIL import Image

def _pdf_module():
    """reportlab/baue_drei_buecher nur fuer PDF, Web-Bau braucht sie nicht."""
    import baue_drei_buecher as B
    from listen_design import listen_pdf_flow
    from reportlab.platypus import Frame, NextPageTemplate, PageBreak, PageTemplate, Paragraph
    return B, listen_pdf_flow, Frame, NextPageTemplate, PageBreak, PageTemplate, Paragraph

DOCS = ROOT / "docs"
PDFDIR = DOCS / "pdf"

CONFIGS = {
    4: {
        "titel": "No Orders",
        "farbe": "#1B4F9C", "farbe_aleph": "#2F6F8F",
        "bilder": {
            "titel": ("titel-mara-orc.webp", "Titelbild No Orders · Mara Voss in ORC-Rüstung in Porto Azul."),
            "aleph": ("sela-aleph.webp", "Sela Armitage, ALEPH Special Situations Section (SSS)."),
            "team": ("pano-team.webp", "Das PanO-Team in Porto Azul."),
            "cube": ("mara-zivilistin-june-cube.webp", "Mara als Zivilistin, June und Linas Cube."),
        },
        "akt_bilder": {"pano": {3: "cube", 5: "team"}, "aleph": {5: "cube"}},
        "pdf": {"pano": "No-Orders-Band4-PanO.pdf", "aleph": "No-Orders-Band4-ALEPH.pdf",
                "missionen": "No-Orders-Missionsbuch-Band4.pdf"},
        "untertitel_pano": "280 Abschnitte in fünf Akten. Mara Voss erhält einen Auftrag, bei dem Befehl und Gewissen nicht dasselbe verlangen. Entscheidungen sind Links, Würfel verändern nur die Missionslage.",
        "untertitel_aleph": "280 Abschnitte in fünf Akten. Sela Armitage, ALEPH Special Situations Section: verbündeter Gegner, politische Folgen. Entscheidungen sind Links, Würfel verändern nur die Missionslage.",
        "untertitel_missionen": "Fünf spielbare Missionen, PanO gegen ALEPH SSS — Verbündete, die gegeneinander spielen. Briefings getrennt je Seite, Ziele abhakbar, Classified verdeckt.",
        "index_text": "Mara Voss erhält einen Auftrag, bei dem Befehl und Gewissen nicht dasselbe verlangen. Gegenüber: Sela Armitage, ALEPH Special Situations Section. Zwei Tracks, fünf Missionen, 18+.",
    },
    5: {
        "titel": "The Licence",
        "farbe": "#6B4A1B", "farbe_aleph": "#2F6F8F",
        "bilder": {
            "titel": ("titel-mara-swiss-guard.webp", "Titelbild The Licence · Mara Voss."),
            "aleph": ("sela-aleph.webp", "Sela Armitage, ALEPH Special Situations Section (SSS)."),
            "team": ("pano-team.webp", "Das PanO-Team."),
            "cube": ("june-lina-cube.webp", "June und Linas Cube — die Lizenz entscheidet über die Rückkehr."),
        },
        "akt_bilder": {"pano": {3: "cube", 5: "team"}, "aleph": {5: "cube"}},
        "pdf": {"pano": "The-Licence-Band5-PanO.pdf", "aleph": "The-Licence-Band5-ALEPH.pdf",
                "missionen": "The-Licence-Missionsbuch-Band5.pdf"},
        "untertitel_pano": "280 Abschnitte in fünf Akten. Mara Voss steht vor einer Entscheidung, deren Preis andere mitbezahlen könnten. Entscheidungen sind Links, Würfel verändern nur die Missionslage.",
        "untertitel_aleph": "280 Abschnitte in fünf Akten. Sela Armitage, ALEPH Special Situations Section, verfolgt einen Auftrag mit politischen Folgen. Entscheidungen sind Links, Würfel verändern nur die Missionslage.",
        "untertitel_missionen": "Fünf spielbare Missionen, PanO gegen ALEPH SSS — Verbündete, die gegeneinander spielen. Briefings getrennt je Seite, Ziele abhakbar, Classified verdeckt.",
        "index_text": "Mara Voss steht vor einer Entscheidung, deren Preis andere mitbezahlen könnten. Gegenüber: Sela Armitage, ALEPH Special Situations Section. Zwei Tracks, fünf Missionen.",
    },
}

# Nur gepruefte Szenenbilder einbinden (KONZEPT-BILDER-BAND45-ANALYSE.md,
# Schritte 1-4). Ungepruefte Pool-Ausschnitte werden beim Bau weggelassen,
# statt sie per CSS zu verstecken; neue Bilder erst nach Sichtpruefung und
# Kontaktbogen hier eintragen.
# Nur gesichtete Szenenbilder zeigen (KONZEPT-BILDER-BAND45-ANALYSE.md).
# 30.12.: je 50 Szenenbilder gesichtet, Band 4 PanO 52.
_SZENEN50 = {1, 131, 261, 7, 137, 267, 13, 143, 273, 19, 149, 280, 25, 155, 31, 161, 37, 168, 169, 43, 175, 49, 181, 56, 57, 187, 63, 193, 69, 199, 75, 205, 81, 211, 87, 217, 93, 224, 225, 99, 231, 105, 237, 112, 113, 243, 119, 249, 125, 255}
_AKT1_PANO = {*range(2,7),*range(8,13),*range(14,19),*range(20,25),*range(26,31),*range(32,37),38,39,41,42,*range(44,49),*range(50,56)}  # Muse, 30.12.2026
# Akt 2-4; zurückgehalten (June wirkt wie ein Kind): 147, 157, 162, 165, 167, 184, 192, 204, 207, 214, 219, 223
_AKT2BIS4_PANO = {36,58,59,60,61,62,64,65,66,67,68,70,71,72,73,74,76,77,78,79,80,82,83,84,85,86,88,89,90,91,92,94,95,96,97,98,100,101,102,103,104,106,107,108,109,110,111,114,115,116,117,118,120,121,122,123,124,126,127,128,129,130,132,133,134,135,136,138,139,140,141,142,144,145,146,148,150,151,152,153,154,156,158,159,160,163,164,166,170,171,172,173,174,176,177,178,179,180,183,185,186,188,189,190,191,194,195,196,197,198,200,201,202,203,206,208,209,210,212,213,215,216,218,220,221,222}
_AKT5_PANO = {226,227,228,229,230,232,233,234,235,236,238,239,240,241,242,244,245,246,247,248,250,251,252,253,254,256,257,258,259,260,262,263,264,265,266,268,269,270,271,272,274,275,276,277,278,279}
# June neu (30.12.2026)
_JUNE = {147, 157, 162, 165, 167, 184, 192, 204, 207, 214, 219, 223}
GEPRUEFTE_BILDER = {(4, "pano"): _SZENEN50 | {40, 182} | _AKT1_PANO | _AKT2BIS4_PANO | _AKT5_PANO | _JUNE,
                    # 01.01.2027: Bilder aus dem lokalen Lauf gesichtet; 3 unscharfe fehlen
                    (4, "aleph"): set(range(1, 281)) - {83},
                    (5, "pano"): set(range(1, 281)) - {21, 46},
                    (5, "aleph"): set(range(1, 281))}

ENTSCHEIDUNG = re.compile(
    r"^\*\*(?:\[(\d+)\]|\[Weiter → (\d+)\])\*\*\s*(.*?)(?:\s*→\s*(\d+))?$")


def slug(name):
    name = name.strip()
    if name.startswith("DAK-7"):
        return "dak-7"
    if name == "June":
        return "june-park"
    name = re.sub(r"^(Pater|Hauptmannin|Hauptmann|Oberstin|Oberst)\s+", "", name)
    s = name.lower()
    for a, b in [("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")]:
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def pruefe_track(band, track):
    """280 Abschnitte 1-280, alle Entscheidungsziele gueltig, Haupttrack 100."""
    nummern, ziele = [], {}
    for akt in range(1, 6):
        text = (ROOT / f"band{band}/manuskript-{track}/akt{akt}.md").read_text(encoding="utf-8")
        teile = re.split(r"^## (\d+)\s*$", text, flags=re.M)
        for i in range(1, len(teile), 2):
            n = int(teile[i])
            nummern.append(n)
            ziele[n] = [int(m.group(4) or m.group(2))
                        for zeile in teile[i + 1].splitlines()
                        if (m := ENTSCHEIDUNG.match(zeile.strip()))]
    assert nummern == list(range(1, 281)), (band, track, len(nummern))
    assert all(z in ziele for v in ziele.values() for z in v), (band, track, "totes Ziel")
    haupt = H.haupttrack(band, track)
    assert len(haupt) == 100, (band, track, len(haupt))
    return haupt


def bilder_web(band, cfg):
    """Benannte Bilder verkleinert nach docs/assets/img/band<N>/ kopieren."""
    ziel = DOCS / f"assets/img/band{band}"
    ziel.mkdir(parents=True, exist_ok=True)
    pfade = {}
    for key, (datei, caption) in cfg["bilder"].items():
        src = ROOT / f"band{band}/bilder/{datei}"
        dst = ziel / datei
        if dst.exists():
            # veröffentlichte Fassung gilt, Quelle darf fehlen (nicht im Repo)
            pfade[key] = (f"assets/img/band{band}/{datei}", caption, src if src.exists() else dst)
            continue
        assert src.exists(), f"Bild fehlt: {src} und {dst}"
        with Image.open(src) as im:
            im = im.convert("RGB")
            if im.width > 900:
                im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
            im.save(dst, "WEBP", quality=80)
        pfade[key] = (f"assets/img/band{band}/{datei}", caption, src)
    return pfade


_UNTERSCHRIFTEN = None


def abschnitt_bild(band, track, n):
    """Stimmungsbild je Abschnitt wie Band 1-3 (tools/stimmungsbilder_band45.py)."""
    global _UNTERSCHRIFTEN
    if _UNTERSCHRIFTEN is None:
        _UNTERSCHRIFTEN = json.loads(
            (ROOT / "tools/bildunterschriften-band45.json").read_text(encoding="utf-8"))
    caption = _UNTERSCHRIFTEN[f"band{band}-{track}"][str(n)]
    # Namen und Ort wurden automatisch erzeugt und passen oft nicht zum Bild: weglassen
    caption = re.sub(r"^(Abschnitt \d+) · [^—]*— ", r"\1 · ", caption)
    src = ROOT / f"bilder/abschnitte-band{band}-{track}/abschnitt-{n:03d}.webp"
    web = f"assets/img/band{band}-{track}-abschnitt-{n:03d}.webp"
    assert (DOCS / web).exists(), f"Bild fehlt: {src} und docs/{web}"
    return web, caption, src if src.exists() else DOCS / web


def roman_html(band, track, cfg, bilder):
    haupt = pruefe_track(band, track)
    akte = []
    for nr in range(1, 6):
        text = (ROOT / f"band{band}/manuskript-{track}/akt{nr}.md").read_text(encoding="utf-8")
        titel = H.akt_titel(nr, text.splitlines()[0])
        teile = re.split(r"^## (\d+)\s*$", text, flags=re.M)
        kopf = "\n".join(teile[0].splitlines()[1:]).strip()
        abschnitte = []
        for i in range(1, len(teile), 2):
            n, body = int(teile[i]), teile[i + 1]
            entscheidungen, rest = [], []
            for zeile in body.splitlines():
                m = ENTSCHEIDUNG.match(zeile.strip())
                if m:
                    entscheidungen.append((int(m.group(4) or m.group(2)), m.group(3) or "Weiter"))
                else:
                    rest.append(zeile)
            wahl = wirkung = ""
            if entscheidungen:
                wahl = '<ul class="entscheidungen">' + "".join(
                    f'<li><a href="#abschnitt-{z}" data-abschnitt="abschnitt-{z}">'
                    f"{H.inline(l)} → Abschnitt {z}</a></li>" for z, l in entscheidungen) + "</ul>"
                zeilen = "".join(
                    f"<li>{H.inline(l)}"
                    + (" <strong>Haupttrack · Auto weiter</strong>" if j == 0 else "")
                    + f" → Abschnitt {z}</li>" for j, (z, l) in enumerate(entscheidungen))
                wirkung = H.details(
                    "Auswirkungen für die Mission",
                    "<p>Was deine Entscheidung hier für die Mission des Akts verändert. "
                    "Würfel verändern nur die Missionslage, nie direkt den Textweg.</p><ul>"
                    + zeilen + "</ul>")
            bild = ""
            if n in GEPRUEFTE_BILDER.get((band, track), set()):
                web, caption, _ = abschnitt_bild(band, track, n)
                # Unterschrift wäre nur der erste Satz des Abschnitts: ausgeblendet
                bild = H.figure(web, caption).replace("<figure", '<figure class="szene"', 1)
            abschnitte.append(H.details(
                H.abschnitt_titel(n, haupt),
                bild + H.md_html("\n".join(rest)) + wahl + wirkung,
                id_=f"abschnitt-{n}"))
        akt_bild = ""
        key = cfg["akt_bilder"].get(track, {}).get(nr)
        if key:
            pfad, caption, _ = bilder[key]
            akt_bild = H.figure(pfad, caption)
        akte.append(H.details(
            H.esc(titel) + H.lesezeit_span(f"band{band}/manuskript-{track}", nr),
            H.md_html(kopf) + akt_bild + "".join(abschnitte) + H.pseudo_mission(band, nr),
            offen=(nr == 1)))
    titel_key = "titel" if track == "pano" else "aleph"
    pfad, caption, _ = bilder[titel_key]
    inhalt = (H.figure(pfad, caption)
              + '<p><button id="weiterlesen" type="button" hidden>Weiterlesen, wo du warst</button></p>'
              + '<div class="lesespalte">' + "".join(akte)
              + H.details("Zustandsblatt", H.ZUSTAND_PLATZHALTER, id_="zustandsblatt")
              + "</div>")
    seite_name = f"roman{band}.html" if track == "pano" else f"roman{band}-aleph.html"
    track_name = "PanO" if track == "pano" else "ALEPH"
    html = H.seite(f"{cfg['titel']} — Roman Band {band} ({track_name})",
                   cfg[f"untertitel_{track}"], inhalt, seite_name,
                   reihe=f"Band {band} · {track_name}-Track")
    (DOCS / seite_name).write_text(html, encoding="utf-8")
    return seite_name


def ziele_strukturiert(part):
    """Missions-Ziele (Band 4/5-Format) in die strukturierte Liste bringen,
    die H.ziele_html (abhakbar, Classified verdeckt) und das PDF ([ ])
    erwarten. Quelle bleibt unveraendert; nur der Bau normalisiert."""
    m = re.search(r"^## Ziele und Zielpunkte\n(.*?)(?=^## |\Z)", part, re.M | re.S)
    assert m, "Ziele-Abschnitt fehlt"
    roh = " ".join(m.group(1).split())
    primaer, sekundaer = [], []
    # Band 4: "- ☐ PanO / ☐ ALEPH — **P1 Name** Text. — **3 Punkte**"
    treffer = re.findall(
        r"\*\*([PS][12])\s+([^*]+)\*\*\s*(.*?)\s*—\s*\*\*(\d+) Punkte\*\*", roh)
    if not treffer:
        # Band 5: "- P1 Name: 3 Punkte. P2 Name: 3 Punkte. ..."
        treffer = [(c, t.strip(), "", p) for c, t, p in
                   re.findall(r"\b([PS][12])\s+([^:.]+):\s*(\d+) Punkte", roh)]
    assert len(treffer) == 4, treffer
    for code, name, rest, punkte in treffer:
        eintrag = f"- ☐ {code} {name.strip()}" + (f" {rest.strip()}" if rest.strip() else "") \
                  + f" — {punkte} Punkte"
        (primaer if code.startswith("P") else sekundaer).append(eintrag)
    classified = []
    for seite in ("PanO", "ALEPH"):
        # Band 4: "| Classified PanO: Name | Figur | Aktion | ... |"
        cm = re.search(rf"\|\s*Classified {seite}:\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|", part)
        if cm:
            txt = f"{cm.group(1).strip()} ({cm.group(2).strip()}): {cm.group(3).strip()}"
        else:
            # Band 5: "| Classified PanO | Figur | Aktion | ... |"
            cm = re.search(rf"\|\s*Classified {seite}\s*\|\s*([^|]+)\|\s*([^|]+)\|", part)
            assert cm, (seite, "Classified fehlt")
            txt = f"{cm.group(1).strip()}: {cm.group(2).strip()}"
        classified.append(f"- ☐ {seite}: {txt} — 1 Punkt")
    neu = ("## Ziele und Zielpunkte\n\n**Primärziele:**\n" + "\n".join(primaer)
           + "\n\n**Sekundärziele:**\n" + "\n".join(sekundaer)
           + "\n\n**Classified Objectives:**\n" + "\n".join(classified)
           + "\n\n**Gesamt:** maximal 11 Zielpunkte je Seite (6 + 4 + 1), "
             "Kampagne maximal 55 je Seite.\n")
    return part[:m.start()] + neu + "\n" + part[m.end():]


def missionen_teile(band):
    text = (ROOT / f"missionsbuch-band{band}/MISSIONSBUCH-BAND{band}.md").read_text(encoding="utf-8")
    parts = re.split(r"\n(?=# Mission \d|# Anhang)", text)
    missionen = [p for p in parts[1:] if re.match(r"# Mission \d", p)]
    assert len(missionen) == 5, len(missionen)
    return parts[0], [ziele_strukturiert(p) for p in missionen], \
        [p for p in parts[1:] if p.startswith("# Anhang")]


def missionen_html(band, cfg, bilder):
    kopf, missionen, anhang = missionen_teile(band)
    pfad, caption, _ = bilder["team"]
    inhalt = H.figure(pfad, caption)
    inhalt += H.details("Einführung", H.md_html(kopf), offen=True)
    for part in missionen:
        nr = int(re.match(r"# Mission (\d)", part).group(1))
        titel = re.match(r"# (Mission \d[^\n]*)", part).group(1)
        svg_src = ROOT / f"missionsbuch-band{band}/svg/mission{nr}.svg"
        assert svg_src.exists(), svg_src
        svg_dst = DOCS / f"assets/band{band}-mission{nr}.svg"
        shutil.copy(svg_src, svg_dst)
        body = ""
        if (DOCS / f"assets/img/mission-band{band}-{nr}.webp").exists():
            body = H.figure(f"assets/img/mission-band{band}-{nr}.webp",
                            f"Stimmungsbild Mission {nr}: {H.MISSIONEN_ROMAN[band][nr-1][0]}")
        body += H.mission_html(band, nr, part)
        body += H.details("Listen (Infinity Army)", listen_html(band, nr))
        body += H.figure(f"assets/band{band}-mission{nr}.svg",
                         f"Karte Mission {nr} · {H.MISSIONEN_ROMAN[band][nr-1][0]}: "
                         "Aufstellungszonen, Ziele auf der Mittellinie.")
        inhalt += H.details(H.esc(titel), body, id_=f"mission-{nr}")
    for part in anhang:
        titel = re.match(r"# ([^\n]*)", part).group(1)
        inhalt += H.details(H.esc(titel), H.md_html(part))
    html = H.seite(f"{cfg['titel']} — Missionsbuch Band {band}",
                   cfg["untertitel_missionen"], inhalt, f"missionen{band}.html",
                   reihe=f"Band {band} · Missionsbuch")
    (DOCS / f"missionen{band}.html").write_text(html, encoding="utf-8")
    return f"missionen{band}.html"


def charaktere_html(band, cfg, bilder):
    """Nur Figurenliste mit Links ins Charakterbuch (keine eigenen Sheets,
    Rinaldo 2026-12-29). Liste steht in band<N>/FIGUREN.md."""
    text = (ROOT / f"band{band}/FIGUREN.md").read_text(encoding="utf-8")
    m = re.search(r"^## Liste im Charakterbuch\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    assert m, f"band{band}/FIGUREN.md: Liste im Charakterbuch fehlt"
    eintraege = re.findall(r"^- (\d+)\. (.+)$", m.group(1), re.M)
    galerie = "".join(H.figure(p, c) for p, c, _ in bilder.values())
    liste = "".join(f'<li><a href="charaktere.html#figur-{nr}">{nr}. {H.esc(name.strip())}</a></li>'
                    for nr, name in eintraege)
    inhalt = galerie + f"<p>Die ausführlichen Porträts stehen im Charakterbuch:</p><ul>{liste}</ul>"
    html = H.seite(f"{cfg['titel']} — Charaktere Band {band}",
                   "Figurenliste mit Links ins Charakterbuch.",
                   inhalt, f"charaktere{band}.html", reihe=f"Band {band} · Charaktere")
    (DOCS / f"charaktere{band}.html").write_text(html, encoding="utf-8")
    return f"charaktere{band}.html"

def roman_pdf(band, track, cfg, bilder):
    B, listen_pdf_flow, Frame, NextPageTemplate, PageBreak, PageTemplate, Paragraph = _pdf_module()
    farbe = cfg["farbe"] if track == "pano" else cfg["farbe_aleph"]
    track_name = "PanO" if track == "pano" else "ALEPH"
    out = PDFDIR / cfg["pdf"][track]
    doc = B.make_doc(out, cfg["titel"], f"Band {band} · {track_name}", farbe)
    _, caption, src = bilder["titel" if track == "pano" else "aleph"]
    fl = [B.img_flow(src, 82, caption, max_h_mm=105),
          B.heading(cfg["titel"].upper(), farbe, 26, before=6),
          Paragraph(B.inline(f"Band {band} der Infinity-Fan-Reihe · {track_name}-Track · "
                             "Autor: unclesrouge · Gratis, inoffizieller Fan-Artikel. "
                             "280 Abschnitte in fünf Akten, Haupttrack 100 Abschnitte. "
                             "Geprüfte Stimmungsbilder stehen bei ausgewählten Abschnitten."), B.body)]
    zeiten = lesezeiten(ROOT / f"band{band}/manuskript-{track}")
    for akt in range(1, 6):
        text = (ROOT / f"band{band}/manuskript-{track}/akt{akt}.md").read_text(encoding="utf-8")
        fl.append(PageBreak())
        kopf, *teile = re.split(r"^## (\d+)\s*$", text, flags=re.M)
        fl += B.md_flow(kopf, farbe)
        fl.append(Paragraph(lesezeit_text(zeiten[akt]) + ".", B.body))
        key = cfg["akt_bilder"].get(track, {}).get(akt)
        if key:
            _, cap2, src2 = bilder[key]
            fl.append(B.img_flow(src2, 82, cap2, max_h_mm=105))
        for i in range(0, len(teile), 2):
            fl += B.md_flow(f"## {teile[i]}\n{teile[i+1]}", farbe)
            if int(teile[i]) in GEPRUEFTE_BILDER.get((band, track), set()):
                _, caption, src = abschnitt_bild(band, track, int(teile[i]))
                fl.append(B.img_flow(src, B.COL_W / B.mm, f"Abschnitt {teile[i]}", max_h_mm=62))
    doc.build(fl)
    shutil.copy(out, ROOT / f"band{band}" / out.name)
    return out


def missionen_pdf(band, cfg, bilder):
    B, listen_pdf_flow, Frame, NextPageTemplate, PageBreak, PageTemplate, Paragraph = _pdf_module()
    farbe = cfg["farbe"]
    out = PDFDIR / cfg["pdf"]["missionen"]
    def extra(deco):
        return [PageTemplate(id="full", frames=[Frame(B.MARGIN, B.BOTTOM, B.CONTENT_W,
                                                       B.FRAME_H, id="full")], onPage=deco)]
    doc = B.make_doc(out, "Missionsbuch", f"{cfg['titel']} · Band {band}", farbe, extra)
    kopf, missionen, anhang = missionen_teile(band)
    _, caption, src = bilder["team"]
    fl = [B.img_flow(src, 82, caption, max_h_mm=105)]
    fl += B.md_flow(kopf, farbe)
    for part in missionen:
        nr = int(re.match(r"# Mission (\d)", part).group(1))
        fl.append(NextPageTemplate("two")); fl.append(PageBreak())
        fl += B.md_flow(part, farbe)
        fl += listen_pdf_flow(band, nr, B, farbe)
        fl.append(NextPageTemplate("full")); fl.append(PageBreak())
        fl.append(B.heading(f"KARTE — MISSION {nr}: "
                            f"{H.MISSIONEN_ROMAN[band][nr-1][0].upper()}", farbe, 16, before=0))
        fl.append(B.svg_drawing(ROOT / f"missionsbuch-band{band}/svg/mission{nr}.svg",
                                B.CONTENT_W))
        fl.append(Paragraph(B.inline(f"Karte zu Mission {nr}: Aufstellungszonen beider "
                                     "Seiten, alle Ziele auf der Mittellinie."), B.cap))
        fl.append(NextPageTemplate("two"))
    for part in anhang:
        fl.append(PageBreak())
        fl += B.md_flow(part, farbe)
    for svg, titel in [("marker.svg", "MARKER"), ("zustandsblatt.svg", "ZUSTANDSBLATT")]:
        p = DOCS / "assets" / svg
        if p.exists():
            fl.append(NextPageTemplate("full")); fl.append(PageBreak())
            fl.append(B.heading(titel, farbe, 16, before=0))
            fl.append(B.svg_drawing(p, B.CONTENT_W))
            fl.append(NextPageTemplate("two"))
    doc.build(fl)
    shutil.copy(out, ROOT / f"missionsbuch-band{band}" / out.name)
    return out


def pdf_info(pfad):
    from pypdf import PdfReader
    seiten = len(PdfReader(str(pfad)).pages)
    mb = pfad.stat().st_size / 1e6
    return seiten, f"{mb:.1f}".replace(".", ",") + " MB"


NAV = [("index.html", "Start"), ("roman.html", "1 Roman"), ("missionen.html", "1 Missionen"),
       ("roman2.html", "2 Roman"), ("missionen2.html", "2 Missionen"),
       ("roman3.html", "3 Roman"), ("missionen3.html", "3 Missionen"),
       ("roman4.html", "4 PanO"), ("roman4-aleph.html", "4 ALEPH"),
       ("missionen4.html", "4 Missionen"), ("roman5.html", "5 PanO"),
       ("roman5-aleph.html", "5 ALEPH"), ("missionen5.html", "5 Missionen"),
       ("charaktere.html", "Charaktere"), ("charaktere4.html", "4 Charaktere"),
       ("charaktere5.html", "5 Charaktere"), ("zeitlinie.html", "Zeitlinie"),
       ("hoerbuch.html", "1 Hörbuch"), ("hoerbuch2.html", "2 Hörbuch"),
       ("hoerbuch3.html", "3 Hörbuch"), ("hoerbuch-shasvastii.html", "Shas Hörbuch"), ("hoerbuch4.html", "4 Hörbuch"), ("hoerbuch4-aleph.html", "4 ALEPH Hörbuch"), ("hoerbuch5.html", "5 Hörbuch"), ("hoerbuch5-aleph.html", "5 ALEPH Hörbuch")]


def index_aktualisieren():
    """Band-4/5-Bloecke + Navigation in docs/index.html (idempotent, Marker)."""
    p = DOCS / "index.html"
    s = p.read_text(encoding="utf-8")
    nav = "".join(f'<a href="{d}"{" class=aktiv" if d == "index.html" else ""}>{n}</a>'
                  for d, n in NAV)
    s = re.sub(r"<nav>.*?</nav>", f"<nav>{nav}</nav>", s, count=1, flags=re.S)
    # alte, markerlose Band-4/5-Bloecke hinter dem Footer entfernen
    s = re.sub(r"<section><h2>Band [45] ·.*?</section>", "", s, flags=re.S)
    bloecke = ""
    for band, cfg in CONFIGS.items():
        karten = ""
        for label, seite, pdfkey in [
                ("Roman: PanO-Track", f"roman{band}.html", "pano"),
                ("Roman: ALEPH-Track", f"roman{band}-aleph.html", "aleph"),
                ("Missionsbuch", f"missionen{band}.html", "missionen")]:
            pdf = PDFDIR / cfg["pdf"][pdfkey]
            info = ""
            if pdf.exists():
                seiten, groesse = pdf_info(pdf)
                info = f" · {seiten} Seiten · {groesse}"
            karten += (f'<div class="karte"><h2>{label}</h2>'
                       f'<a class="pdf" href="{seite}">Online {"lesen" if "Roman" in label else "spielen"}</a> '
                       f'<a class="pdf" href="pdf/{cfg["pdf"][pdfkey]}" download>'
                       f'PDF herunterladen{info}</a></div>')
        karten += (f'<div class="karte"><h2>Charaktere Band {band}</h2>'
                   f'<a class="pdf" href="charaktere{band}.html">Online ansehen</a></div>')
        bild = cfg["bilder"]["titel"]
        bloecke += (f'\n<section class="band">\n<p class="reihe">Band {band}</p>\n'
                    f'<h2>{cfg["titel"]}</h2>\n<p>{cfg["index_text"]}</p>\n'
                    f'<figure><img loading="lazy" src="assets/img/band{band}/{bild[0]}" '
                    f'alt="{H.esc(bild[1])}"><figcaption>{H.esc(bild[1])}</figcaption></figure>\n'
                    f'<div class="karten">{karten}</div>\n</section>\n')
    block = f"<!-- BAND45-START -->{bloecke}<!-- BAND45-ENDE -->"
    if "<!-- BAND45-START -->" in s:
        s = re.sub(r"<!-- BAND45-START -->.*?<!-- BAND45-ENDE -->", block, s, flags=re.S)
    else:
        s = s.replace("</main>", block + "\n</main>", 1)
    p.write_text(s, encoding="utf-8")
    return p


def baue(band, web_only=False):
    cfg = CONFIGS[band]
    PDFDIR.mkdir(parents=True, exist_ok=True)
    (DOCS / "assets").mkdir(parents=True, exist_ok=True)
    # app.js/style.css aus der Quelle tools/baue_html.py (Gelesen/Zustand/Ziele)
    (DOCS / "assets/app.js").write_text(H.JS, encoding="utf-8")
    (DOCS / "assets/style.css").write_text(H.CSS, encoding="utf-8")
    bilder = bilder_web(band, cfg)
    ergebnis = {}
    for track in ("pano", "aleph"):
        ergebnis[f"roman{band}" + ("-aleph" if track == "aleph" else "")] = \
            roman_html(band, track, cfg, bilder)
    ergebnis[f"missionen{band}"] = missionen_html(band, cfg, bilder)
    ergebnis[f"charaktere{band}"] = charaktere_html(band, cfg, bilder)
    if web_only:
        print(f"Band {band} {cfg['titel']} Web gebaut:", ", ".join(ergebnis.values()))
        return ergebnis, []
    pdfs = [roman_pdf(band, "pano", cfg, bilder),
            roman_pdf(band, "aleph", cfg, bilder),
            missionen_pdf(band, cfg, bilder)]
    # Startseite kommt aus STARTSEITE.md, hier nicht mehr anfassen
    print(f"Band {band} {cfg['titel']} gebaut:")
    for name in ergebnis.values():
        p = DOCS / name
        print(f"  docs/{name}  {p.stat().st_size} Bytes")
    for p in pdfs:
        seiten, groesse = pdf_info(p)
        print(f"  docs/pdf/{p.name}  {seiten} Seiten  {groesse}")
    print("  docs/index.html Navigation + Band-4/5-Bloecke aktualisiert")
    return ergebnis, pdfs
