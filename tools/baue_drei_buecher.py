#!/usr/bin/env python3
"""Drei Bücher neu bauen — Layout 2026-12-28.

US Letter, zweispaltig, Fließtext 11 pt, keine bunten Blöcke:
nur bunte Schrift (Fraktionsfarbe) und bunte Linie oben/unten.
Charakterbuch: drei Bilder je Figur nebeneinander über beide Spalten.
Missionsbuch: SVG-Karten über beide Spalten (eigene Seite, volle Breite).
Bildunterschriften: vernünftige Szenentexte, keine Prompt-/Produktionsnotizen.

Aufruf: band1/tools/.venv/bin/python tools/baue_drei_buecher.py
"""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "army"))
from xml.etree import ElementTree as ET

from PIL import Image as PILImage
from reportlab.graphics.shapes import Drawing, Line, Rect, Circle, String
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, FrameBreak, Image as RLImage,
                                KeepTogether, NextPageTemplate, PageBreak, PageTemplate,
                                Paragraph, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parent.parent
from listen_design import listen_pdf_flow, sheets_pdf_anhang
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lesezeit import lesezeiten, lesezeit_text
CACHE = ROOT / "tools" / "img-cache"
CACHE.mkdir(exist_ok=True)
W, H = LETTER  # 612 x 792 pt
MARGIN = 14 * mm
CONTENT_W = W - 2 * MARGIN
COL_W = (CONTENT_W - 7 * mm) / 2
TOP, BOTTOM = 20 * mm, 16 * mm
FRAME_H = H - TOP - BOTTOM

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bildquelle import quelle
from leserfassung import lese, bildtext

from stand import STEMPEL
import hinweis
pdfmetrics.registerFont(TTFont("LibSans", str(Path(__file__).resolve().parent / "schrift" / 'LiberationSans-Regular.ttf')))
pdfmetrics.registerFont(TTFont("LibSans-Bold", str(Path(__file__).resolve().parent / "schrift" / 'LiberationSans-Bold.ttf')))
pdfmetrics.registerFont(TTFont("LibSans-Italic", str(Path(__file__).resolve().parent / "schrift" / 'LiberationSans-Italic.ttf')))
pdfmetrics.registerFont(TTFont("LibSans-BoldItalic", str(Path(__file__).resolve().parent / "schrift" / 'LiberationSans-BoldItalic.ttf')))
pdfmetrics.registerFontFamily("LibSans", normal="LibSans", bold="LibSans-Bold",
                              italic="LibSans-Italic", boldItalic="LibSans-BoldItalic")

INK = HexColor("#1a2332")
GREY = HexColor("#5a6577")
PANO, SHAS = "#1B4F9C", "#2E6B3E"

body = ParagraphStyle("body", fontName="LibSans", fontSize=11, leading=14.5,
                      alignment=TA_JUSTIFY, textColor=INK, spaceAfter=6)
small = ParagraphStyle("small", parent=body, fontSize=9.5, leading=13)
cap = ParagraphStyle("cap", parent=body, fontSize=8.5, leading=11, alignment=TA_LEFT,
                     fontName="LibSans-Italic", textColor=GREY, spaceAfter=8)
cap_c = ParagraphStyle("capc", parent=cap, alignment=TA_CENTER, spaceAfter=0)
choice = ParagraphStyle("choice", parent=body, leftIndent=8, spaceAfter=3, alignment=TA_LEFT)
toc = ParagraphStyle("toc", parent=body, fontSize=10, leading=13.5, spaceAfter=2, alignment=TA_LEFT)


import wurf

def heading(text, color, size=17, before=10, after=6, align=TA_LEFT):
    """Bunte Schrift auf Weiß — keine Farbfläche, kein Block."""
    st = ParagraphStyle(f"h{size}{color}{align}", fontName="LibSans-Bold", fontSize=size,
                        leading=size + 4, textColor=HexColor(color), alignment=align,
                        spaceBefore=before, spaceAfter=after)
    return Paragraph(text, st)


def inline(s):
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    return s


def deco_factory(title, subtitle, color):
    def deco(c, d):
        c.saveState()
        col = HexColor(color)
        c.setFillColor(INK); c.setFont("LibSans-Bold", 11)
        c.drawString(MARGIN, H - 10 * mm, title.upper())
        c.setFillColor(GREY); c.setFont("LibSans", 9)
        c.drawRightString(W - MARGIN, H - 10 * mm, subtitle)
        c.setStrokeColor(col); c.setLineWidth(1.4)
        c.line(MARGIN, H - 12.5 * mm, W - MARGIN, H - 12.5 * mm)
        c.line(MARGIN, 12.5 * mm, W - MARGIN, 12.5 * mm)
        c.setFillColor(GREY); c.setFont("LibSans", 9)
        c.drawString(MARGIN, 8 * mm, f"Playable Books Human Sphere · unclesrouge · gratis Fan-Artikel · {STEMPEL}")
        c.setFillColor(col); c.setFont("LibSans-Bold", 10)
        c.drawRightString(W - MARGIN, 8 * mm, str(d.page))
        c.restoreState()
    return deco


def two_frames():
    return [Frame(MARGIN, BOTTOM, COL_W, FRAME_H, id="l"),
            Frame(MARGIN + COL_W + 7 * mm, BOTTOM, COL_W, FRAME_H, id="r")]


def make_doc(path, title, subtitle, color, extra_templates=()):
    doc = BaseDocTemplate(str(path), pagesize=LETTER, leftMargin=MARGIN, rightMargin=MARGIN,
                          topMargin=TOP, bottomMargin=BOTTOM, title=title, author="unclesrouge",
                          subject="Gratis, inoffizieller Infinity-Fan-Artikel von unclesrouge")
    deco = deco_factory(title, subtitle, color)
    doc.addPageTemplates([PageTemplate(id="two", frames=two_frames(), onPage=deco),
                          *extra_templates(deco)] if callable(extra_templates)
                         else [PageTemplate(id="two", frames=two_frames(), onPage=deco)])
    return doc


def cached_jpg(path, max_px=620):
    p = quelle(path)
    tmp = CACHE / (p.parent.name + "-" + p.stem + f"-{max_px}.jpg")
    if not tmp.exists() or tmp.stat().st_mtime < p.stat().st_mtime:
        im = PILImage.open(p).convert("RGB")
        im.thumbnail((max_px, max_px))
        im.save(tmp, quality=64)
    return tmp


FEHLENDE_BILDER = []  # wird am Ende gemeldet, der Bau läuft trotzdem durch


def bild_da(path, wofuer=""):
    """False, wenn das Bild fehlt oder sich nicht öffnen lässt."""
    try:
        with PILImage.open(quelle(path)) as im:
            im.verify()
        return True
    except Exception:
        FEHLENDE_BILDER.append(f"{wofuer}: {Path(path).name}" if wofuer else Path(path).name)
        return False


def img_flow(path, width_mm, caption, max_h_mm=70):
    if not bild_da(path):
        return Paragraph("Bild folgt.", cap)
    p = quelle(path)
    caption = bildtext(caption)
    tmp = cached_jpg(p)
    im = PILImage.open(tmp)
    w = width_mm * mm
    h = w * im.height / im.width
    if h > max_h_mm * mm:
        h = max_h_mm * mm
        w = h * im.width / im.height
    return KeepTogether([RLImage(str(tmp), width=w, height=h),
                         Paragraph(inline(caption), cap)])


def thumb(path, max_w_mm=52, max_h_mm=33):
    tmp = cached_jpg(path, max_px=420)
    im = PILImage.open(tmp)
    scale = min(max_w_mm * mm / im.width, max_h_mm * mm / im.height)
    return RLImage(str(tmp), width=im.width * scale, height=im.height * scale)


def spielstand_flow(akt, color, shas=False):
    """Eine Spalte zum Mitschreiben am Ende jedes Akts (Web trägt es selbst ein)."""
    titel = ParagraphStyle(f"st{color}", parent=body, fontName="LibSans-Bold",
                           textColor=HexColor(color), spaceAfter=0, alignment=TA_LEFT)
    felder = [("Druck der EI" if shas else "Alarm", "1        2        3        (Start: 1)", 1),
              ("Zeit", "", 1), ("Verletzungen", "Name und Körperteil", 2),
              ("Information", "", 2), ("Ruf", "", 1), ("Beziehungen", "", 2), ("Schulden", "", 2),
              ("Sonstiges", "Vorschrift, Befehl, Samen, Tarnung, Namen", 3),
              ("Meine Entscheidungen", "Abschnitt und Wahl", 5)]
    zeilen, hoehen = [], []
    for name, hilfe, n in felder:
        zeilen.append([[Paragraph(name, titel), Paragraph(hilfe, small)]]); hoehen.append(None)
        for _ in range(n):
            zeilen.append([""]); hoehen.append(7.2 * mm)
    t = Table(zeilen, colWidths=[COL_W], rowHeights=hoehen)
    stil = [("LEFTPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]
    stil += [("LINEBELOW", (0, i), (0, i), 0.5, HexColor("#b8b8b8")) for i, h in enumerate(hoehen) if h]
    t.setStyle(TableStyle(stil))
    return [FrameBreak(), heading(f"DEIN SPIELSTAND — AKT {akt}", color, 14.5, before=0),
            Paragraph("Schreib mit, was passiert. Das gilt in der Mission nach diesem Akt.", body), t]


def md_flow(text, color, img_captions=None, skip_prompt=True):
    """Markdown -> Flowables. img_captions: dict rel-Pfad -> Unterschrift."""
    out = []
    text = wurf.ersetze_durch_text(text)
    for block in re.split(r"\n\s*\n", text.strip()):
        block = block.strip()
        if not block or block == "---":
            continue
        if skip_prompt and block.startswith("**Prompt-Profil:**"):
            continue
        m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", block)
        if m and m.group(2).endswith(".svg"):
            continue  # SVG-Karten kommen als eigene Seite über beide Spalten
        if m:
            caption = (img_captions or {}).get(m.group(2), m.group(1))
            out.append(img_flow((ROOT / "charakterbuch" / m.group(2)).resolve(), 78, caption))
            continue
        if re.match(r"^\*[^*]+\*$", block) and len(block) < 90:
            continue  # alte Bildunterschrift; neue steht am Bild
        if block.startswith("# "):
            out.append(heading(inline(block[2:].upper()), color, 19, before=14))
        elif block.startswith("## "):
            t = block[3:].strip()
            out.append(heading(inline(t if t.isdigit() else t.upper()), color,
                               20 if t.isdigit() else 14.5, before=12 if t.isdigit() else 10))
        elif block.startswith("### "):
            out.append(heading(inline(block[4:].upper()), color, 12.5, before=8, after=4))
        elif block.startswith("|"):
            rows = []
            for line in block.splitlines():
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if all(set(c) <= set("-: ") for c in cells):
                    continue
                hdr = ParagraphStyle(f"hdr{color}", parent=small, fontName="LibSans-Bold",
                                     textColor=HexColor(color))
                rows.append([Paragraph(inline(c), hdr if not rows else small) for c in cells])
            if rows:
                t = Table(rows, colWidths=[COL_W / len(rows[0])] * len(rows[0]))
                t.setStyle(TableStyle([
                    ("LINEBELOW", (0, 0), (-1, 0), 1.2, HexColor(color)),
                    ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#cccccc")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ]))
                out += [t, Spacer(1, 6)]
        elif any(re.match(r"^(-|\*)\s", l.strip()) for l in block.splitlines()):
            puffer = []
            def flush():
                if puffer:
                    out.append(Paragraph(inline(" ".join(puffer)), body)); puffer.clear()
            for line in block.splitlines():
                line = line.strip()
                if re.match(r"^(-|\*|\d+\.)\s", line):
                    flush()
                    if "☐" in line:  # Missionsziel: leeres Kästchen zum Ankreuzen
                        line = re.sub(r"^(-|\*|\d+\.)\s*", "", line).replace("☐", "[ ]")
                    else:
                        line = re.sub(r"^(-|\*|\d+\.)\s*", "• ", line)
                    out.append(Paragraph(inline(line), choice))
                elif line:
                    puffer.append(line)
            flush()
        elif block.startswith(("- ", "* ")) or re.match(r"^\d+\. ", block):
            for line in block.splitlines():
                line = line.strip()
                if "☐" in line:  # Missionsziel: leeres Kästchen zum Ankreuzen (Liberation ohne ☐)
                    line = re.sub(r"^(-|\*|\d+\.)\s*", "", line).replace("☐", "[ ]")
                else:
                    line = re.sub(r"^(-|\*|\d+\.)\s*", "• ", line)
                out.append(Paragraph(inline(line), choice))
        elif block.startswith("**["):
            for line in block.splitlines():
                out.append(Paragraph(hinweis.pdf(line.strip(), inline), choice))
        else:
            out.append(Paragraph(inline(" ".join(block.splitlines())), body))
    return out


# ---------------------------------------------------------------- Bildunterschriften
NAMES = ["Mara", "Tomas", "Denis", "Lina", "Mara Voss", "Tomas Voss", "Denis Adeyemi", "Lina Park", "Esteban Ibarra", "Ibarra",
         "Sshae", "Vorn", "Ithil", "Othae", "Yara Solano", "Yara", "Noa", "Rui Almeida", "Rui",
         "Ana Almeida", "Claire Vasseur", "Claire", "Samir Haddad", "Haddad", "Mei-Lin Zhao",
         "Mei-Lin", "Selin Yilmaz", "Selin", "Aisha Adeyemi", "Aisha", "June Park", "June",
         "Carla Mendes", "Carla", "Marta Ilves", "Marta", "Paulo Serra", "Paulo", "Aiko Tanabe",
         "Aiko", "Jonas Feld", "Jonas", "Vasco Ribeiro", "Emil Kovac", "Emil", "Elias Saren",
         "Elias", "Petra Lind", "Petra", "Daniel Osei", "Daniel", "Rafael Couto", "Helena Braga",
         "Braga", "Sofia Andrade", "Andrade", "Ssael", "Kharvok", "Amara Diallo", "Yasmin al-Rashid",
         "Zhou Wei", "Solana Reyes", "Graciela Prado", "Baltasar Coelho", "Vanda Rocha",
         "Fiona MacAllister", "Tsaeli", "Omar Selim", "Omar"]
PLACES = ["Klinik ohne Namen", "Silk-Anlage", "Hafen von Porto Azul", "Porto Azul", "Klinik",
          "Containerterminal", "Hafen", "Zoll", "Acontecimento", "Neoterra", "Varuna",
          "Dschungel", "Balkon", "Küche", "Werkstatt", "Büro", "Flur", "Treppe", "Dach",
          "Markt", "Schiff", "Kran", "Lagerhalle", "Wartezimmer", "Krankenzimmer"]
ACTS = {1: "Der warme Container", 2: "Die Klinik ohne Namen", 3: "Wegwerfagenten",
        4: "Samen", 5: "Was rettet und tötet"}


def first_sentence(text, limit=118):
    text = re.sub(r"\s+", " ", text).strip()
    text = text.strip("„“\"")
    s = text
    for _ in range(3):
        m = re.match(r"(.{8,}?[.!?])(\s|$)", s)
        if not m:
            break
        if len(m.group(1)) >= 45:
            s = m.group(1)
            break
        s = s[m.end():].strip(" „“\"")
    if len(s) > limit:
        s = s[:limit].rsplit(" ", 1)[0].rstrip(",;:") + " …"
    return s


def roman_sections():
    secs = {}
    for akt in range(1, 6):
        text = (ROOT / f"band1/manuskript/akt{akt}.md").read_text(encoding="utf-8")
        for part in re.split(r"\n(?=## \d+\n)", text)[1:]:
            num = int(re.match(r"## (\d+)", part).group(1))
            secs[num] = (akt, part)
    return secs


def roman_caption(num, akt, part):
    plain = re.sub(r"\*\*\[\d+\]\*\*.*", "", part, flags=re.S)
    plain = re.sub(r"^## \d+\s*", "", plain)
    narrativ = re.sub(r"„[^“]*“", "", plain)  # Dialog heraus, Erzähl-Satz für die Unterschrift
    found = []
    for name in NAMES:
        i = plain.find(name)
        if i >= 0:
            found.append((i, name))
    names, seen_first = [], set()
    for _, name in sorted(found):
        first = name.split()[0]
        if first in seen_first:
            continue
        seen_first.add(first)
        names.append(name)
        if len(names) == 3:
            break
    place = next((p for p in PLACES if p in plain), "Porto Azul")
    who = " und ".join(names) if names else ACTS[akt]
    return f"Abschnitt {num} · {who} · {place} — {first_sentence(narrativ)}"


MISSION_CAPTIONS = {
    "mission1-hafen.svg": "Karte zu Mission 1: Hafen Porto Azul mit dem warmen Container, "
                          "Aufstellungszonen der Shasvastii und PanOceania, Zoll und Krananlagen.",
    "mission2-klinik.svg": "Karte zu Mission 2: Die Klinik ohne Namen mit Behandlungsräumen, "
                           "Kühlraum und den Wegen, auf denen Patienten verschwinden.",
    "mission3-wegwerfagenten.svg": "Karte zu Mission 3: Straßen und Hinterhöfe von Porto Azul, "
                                   "wo Wegwerfagenten angeworben, beobachtet und fallen gelassen werden.",
    "mission4-samen.svg": "Karte zu Mission 4: Das Samenversteck der Shasvastii und die Wege, "
                          "auf denen beide Teams es erreichen — oder verraten.",
    "mission5-silk-anlage.svg": "Karte zu Mission 5: Die Silk-Anlage, in der gerettet und "
                                "getötet wird, mit Labor, Lager und Fluchtwegen.",
    "marker.svg": "Marker zum Ausdrucken und Ausschneiden: Ziel, Alarm, Schuld, Information, "
                  "Verletzung und Andenken für die fünf Missionen.",
    "zustandsblatt.svg": "Zustandsblatt der Kampagne: Alarmstufe, Zeit, Verletzungen, Ausrüstung, "
                         "Ruf, Informationen, Beziehungen, Schulden und Gedenkliste.",
    "befehlskette.svg": "Befehlsketten von PanOceania und Shasvastii bis ganz nach oben, "
                        "mit Nebenfraktionen und der Ebene der Zivilisten.",
    "politik.svg": "Das politische System der Human Sphere: O-12 und ALEPH über den Fraktionen, "
                   "darunter Planeten und die lokale Ebene Porto Azul.",
}
MISSION_SVG = {1: "mission1-hafen.svg", 2: "mission2-klinik.svg", 3: "mission3-wegwerfagenten.svg",
               4: "mission4-samen.svg", 5: "mission5-silk-anlage.svg"}


def svg_drawing(path, width_pt):
    """Einfache SVG (rect/line/circle/text) als Vektor-Drawing über beide Spalten."""
    tree = ET.parse(path)
    root = tree.getroot()
    vb = [float(x) for x in root.get("viewBox", "0 0 960 960").split()]
    scale = min(width_pt / vb[2], 600 / vb[3])  # über beide Spalten, aber auf die Seite passend
    width_pt = vb[2] * scale
    height_pt = vb[3] * scale
    d = Drawing(width_pt, height_pt)

    def X(x): return (float(x) - vb[0]) * scale
    def Y(y): return height_pt - (float(y) - vb[1]) * scale
    def col(v, default=None):
        return HexColor(v) if v and v != "none" else default

    for el in root.iter():
        tag = el.tag.split("}")[-1]
        a = el.attrib
        if tag == "rect":
            d.add(Rect(X(a.get("x", 0)), Y(float(a.get("y", 0)) + float(a["height"])),
                       float(a["width"]) * scale, float(a["height"]) * scale,
                       fillColor=col(a.get("fill")), strokeColor=col(a.get("stroke")),
                       strokeWidth=float(a.get("stroke-width", 1)) * scale))
        elif tag == "line":
            d.add(Line(X(a["x1"]), Y(a["y1"]), X(a["x2"]), Y(a["y2"]),
                       strokeColor=col(a.get("stroke"), INK),
                       strokeWidth=float(a.get("stroke-width", 1)) * scale))
        elif tag == "circle":
            d.add(Circle(X(a["cx"]), Y(a["cy"]), float(a["r"]) * scale,
                         fillColor=col(a.get("fill")), strokeColor=col(a.get("stroke")),
                         strokeWidth=float(a.get("stroke-width", 1)) * scale))
        elif tag == "text" and (el.text or "").strip():
            size = float(a.get("font-size", 16)) * scale
            anchor = {"middle": "middle", "end": "end"}.get(a.get("text-anchor"), "start")
            d.add(String(X(a.get("x", 0)), Y(a.get("y", 0)), el.text.strip(),
                         fontName="LibSans-Bold" if a.get("font-weight") == "bold" else "LibSans",
                         fontSize=size, fillColor=col(a.get("fill"), INK), textAnchor=anchor))
    return d


# ---------------------------------------------------------------- Roman
def build_roman(captions):
    secs = roman_sections()
    assert sorted(secs) == list(range(1, 281)), len(secs)
    out = ROOT / "band1/Open-or-Burn-Band1.pdf"
    doc = make_doc(out, "Open or Burn", "Band 1 · Roman", PANO)
    fl = [img_flow(ROOT/"bilder/titel/titel-roman.webp", 82, "Titelbild Roman · Mara Voss und Sshae im Regen von Porto Azul, der Samen zwischen ihnen.", max_h_mm=105), heading("OPEN OR BURN", PANO, 26, before=0),
          Paragraph("<b>Band 1 der Infinity-Fan-Reihe · von unclesrouge</b>", body),
          Paragraph("Gratis, inoffizieller Fan-Artikel. Eigener Text, eigene Figuren, eigene "
                    "Bilder. Keine offiziellen Logos, Artworks oder Regeltexte. Infinity und alle "
                    "Fraktionsnamen sind Marken beziehungsweise geistiges Eigentum von Corvus "
                    "Belli. Dieses Buch ist nicht von Corvus Belli herausgegeben oder geprüft.", body),
          heading("SO LIEST DU DIESES BUCH", PANO, 14.5),
          Paragraph("Du bist Mara Voss, Leutnantin der PanOceania auf Acontecimento. Lies die "
                    "nummerierten Abschnitte und wähle am Ende, wie es weitergeht. Die zweite "
                    "Sicht gehört den Shasvastii — du kennst beide Seiten, bevor sie "
                    "aufeinandertreffen.", body),
          Paragraph("Bei manchen Herausforderungen würfelst du mit einem Würfel, der 20 Seiten hat. "
                    "Bei jeder steht, was du brauchst. Gelingt der Wurf, sinkt dein Alarm um 1, "
                    "sonst steigt er um 1. Er beginnt bei 1 und bleibt zwischen 1 und 3. Am Ende "
                    "jedes Akts schreibst du deinen Spielstand auf; er gilt in der Mission.", body),
          Paragraph("Zu jedem Abschnitt gehört ein Stimmungsbild. Die Missionen zu den fünf "
                    "Akten stehen im eigenen Missionsbuch, die Menschen im Charakterbuch.", body)]
    for akt in range(1, 6):
        fl.append(heading(f"AKT {akt} — {ACTS[akt].upper()}", PANO, 19, before=16))
        fl.append(Paragraph(lesezeit_text(lesezeiten(ROOT / "band1/manuskript")[akt]) + ".", body))
        for num in range((akt - 1) * 56 + 1, akt * 56 + 1):
            _, part = secs[num]
            color = SHAS if num % 7 == 0 else PANO  # zweite Sicht grün markiert
            fl += md_flow(part, color)
            fl.append(img_flow(ROOT / f"bilder/abschnitte/abschnitt-{num:03d}.webp",
                               COL_W / mm, captions[num], max_h_mm=62))
        fl += spielstand_flow(akt, PANO)
    fl.append(heading("ENDE VON BAND 1", PANO, 16, before=16))
    fl.append(Paragraph("Was du gerettet hast und was es gekostet hat, geht in den Folgeband. "
                        "Trage Zustand, Schulden, Beziehungen und die Gedenkliste in "
                        "deinen Spielstand ein.", body))
    doc.build(fl)
    return out


# ---------------------------------------------------------------- Missionsbuch
def build_missions():
    text = (ROOT / "missionsbuch/MISSIONSBUCH.md").read_text(encoding="utf-8")
    out = ROOT / "missionsbuch/Open-or-Burn-Missionsbuch.pdf"

    def extra(deco):
        full = Frame(MARGIN, BOTTOM, CONTENT_W, FRAME_H, id="full")
        return [PageTemplate(id="full", frames=[full], onPage=deco)]

    doc = make_doc(out, "Missionsbuch", "Open or Burn", SHAS, extra)
    # Text in Stücke schneiden: Vorspann, Mission 1..5, Anhang
    parts = re.split(r"\n(?=# Mission \d|# Anhang)", text)
    fl = [img_flow(ROOT/"bilder/titel/titel-missionsbuch.webp", 82, "Titelbild Missionsbuch · Mara, Denis und Lina am warmen Container, Missionen zu Band 1.", max_h_mm=105)]
    fl += md_flow(parts[0], SHAS)
    for part in parts[1:]:
        m = re.match(r"# Mission (\d)", part)
        fl.append(NextPageTemplate("two")); fl.append(PageBreak())
        if m:
            fl.append(img_flow(ROOT/f"docs/assets/img/mission-band1-{m.group(1)}.webp", 82, f"Stimmungsbild Mission {m.group(1)}: beide Teams am Schauplatz.", max_h_mm=105))
        fl += md_flow(part, SHAS)
        if m:
            fl += listen_pdf_flow(1, int(m.group(1)), sys.modules[__name__], SHAS)
            svg = MISSION_SVG[int(m.group(1))]
            fl.append(NextPageTemplate("full")); fl.append(PageBreak())
            fl.append(heading(f"KARTE — MISSION {m.group(1)}: {ACTS[int(m.group(1))].upper()}",
                              SHAS, 16, before=0))
            fl.append(svg_drawing(ROOT / "missionsbuch/svg" / svg, CONTENT_W))
            fl.append(Paragraph(inline(MISSION_CAPTIONS.get(svg, "Befehlskette Band 2: PanOceania/Kestrel mit Oberstin Vivian Cross über Mara Voss, JSA/Shindenbutai mit Kommandantin Akari Shimada über Senku, Raiden und Nokizaru.")), cap))
            fl.append(NextPageTemplate("two"))
        else:  # Anhang: Marker und Zustandsblatt über beide Spalten
            for svg in ("marker.svg", "zustandsblatt.svg"):
                fl.append(NextPageTemplate("full")); fl.append(PageBreak())
                fl.append(heading("MARKER" if svg == "marker.svg" else "ZUSTANDSBLATT",
                                  SHAS, 16, before=0))
                fl.append(svg_drawing(ROOT / "missionsbuch/svg" / svg, CONTENT_W))
                fl.append(Paragraph(inline(MISSION_CAPTIONS.get(svg, "Befehlskette Band 2: Oberstin Vivian Cross über Mara Voss, Kommandantin Akari Shimada über Senku, Raiden und Nokizaru.")), cap))
                fl.append(NextPageTemplate("two"))
    fl += sheets_pdf_anhang(1, sys.modules[__name__], SHAS)
    doc.build(fl)
    return out


# ---------------------------------------------------------------- Charakterbuch
FACTION_COLORS = [("PanOceania", PANO), ("Shasvastii", SHAS), ("Combined Army", "#A6266B"),
                  ("Nomads", "#C25E10"), ("O-12", "#0E7490"), ("Haqqislam", "#0F766E"),
                  ("Yu Jing", "#B45309"), ("JSA", "#B91C1C"), ("Ariadna", "#4D7C0F"),
                  ("Tohaa", "#7C3AED"), ("ALEPH", "#0369A1"), ("EI", "#A6266B"),
                  ("Porto Azul", "#475569"), ("Hafen", "#475569"), ("Zivil", "#6B5B45")]


def faction_color(role):
    for key, color in FACTION_COLORS:
        if key in role:
            return color
    return "#475569"


def char_captions(name, role, sec, imgs):
    """Drei Unterschriften: Referenz, Stimmung (Szene), Freizeit (Szene)."""
    frei = re.search(r"\*\*Freizeit:\*\* (.+?)(?:\n\n|\Z)", sec, re.S)
    frei_satz = first_sentence(frei.group(1).replace("\n", " "), 78) if frei else ""
    caps = []
    for alt, rel in imgs:
        if "Freizeit" in alt:
            caps.append(f"{name} in der Freizeit — {frei_satz}")
        elif "Stimmungsbild" in alt:
            m = re.search(r"abschnitt-(\d+)", rel)
            if m:
                caps.append(f"{name} im Roman, Abschnitt {int(m.group(1))} — "
                            f"{roman_caption(int(m.group(1)), *roman_sections()[int(m.group(1))]).split(' — ',1)[-1]}")
            else:
                caps.append(f"{name} — {role}, eine Szene aus Shinju." if "JSA" in role or "Kestrel" in role else f"{name} — {role}, eine Szene aus Porto Azul.")
        else:
            caps.append(f"{name} — {role}.")
    return caps


def build_characters(all_caps):
    text = lese((ROOT / "charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8"))
    front, *sections = re.split(r"\n(?=## \d+\. )", text)
    assert len(sections) >= 72, len(sections)
    out = ROOT / "charakterbuch/Open-or-Burn-Charakterbuch.pdf"
    top_h = 80 * mm

    def extra(deco):
        text_h = FRAME_H - top_h - 4 * mm
        frames = [Frame(MARGIN, BOTTOM + text_h + 4 * mm, CONTENT_W, top_h, id="top",
                        leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0),
                  Frame(MARGIN, BOTTOM, COL_W, text_h, id="l"),
                  Frame(MARGIN + COL_W + 7 * mm, BOTTOM, COL_W, text_h, id="r")]
        return [PageTemplate(id="char", frames=frames, onPage=deco),
                PageTemplate(id="full", frames=[Frame(MARGIN, BOTTOM, CONTENT_W, FRAME_H, id="f")],
                             onPage=deco)]

    doc = make_doc(out, "Charakterbuch", "Open or Burn", PANO, extra)
    fl = [img_flow(ROOT/"bilder/titel/titel-charakterbuch.webp", 82, "Titelbild Charakterbuch · Mara, Sshae, Ithil und Vorn, die Menschen und Aliens von Band 1.", max_h_mm=105)] + md_flow(front, PANO)
    # Befehlskette und Politik als Grafiken über beide Spalten
    for svg, title in (("befehlskette.svg", "BEFEHLSKETTEN UND ZIVILISTEN"),
                       ("befehlskette-band2.svg", "BEFEHLSKETTE BAND 2 — PAPER FLAG"),
                       ("politik.svg", "DAS POLITISCHE SYSTEM")):
        fl.append(NextPageTemplate("full")); fl.append(PageBreak())
        fl.append(heading(title, PANO, 16, before=0))
        fl.append(svg_drawing(ROOT / "charakterbuch/svg" / svg, CONTENT_W))
        fl.append(Paragraph(inline(MISSION_CAPTIONS.get(svg, "Befehlskette Band 2: Oberstin Vivian Cross über Mara Voss, Kommandantin Akari Shimada über Senku, Raiden und Nokizaru.")), cap))
        fl.append(NextPageTemplate("two"))
    for sec in sections:
        lines = sec.strip().splitlines()
        title = lines[0].replace("## ", "").strip()
        name = re.sub(r"^\d+\.\s*", "", title)
        imgs = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", sec)
        if len(imgs) < 3:
            FEHLENDE_BILDER.append(f"{title}: nur {len(imgs)} von 3 Bildern eingetragen")
        imgs = imgs[:3]
        role, body_lines = "", []
        for line in lines[1:]:
            if not role and line.strip().startswith("**") and line.strip().endswith("**") \
                    and ":" not in line:
                role = line.strip().strip("*")
                continue
            if line.strip().startswith("![") or re.match(r"^\*[^*]+\*$", line.strip()):
                continue
            body_lines.append(line)
        color = faction_color(role + " " + name)
        caps = char_captions(name, role, sec, imgs)
        all_caps[name] = caps
        fl.append(NextPageTemplate("char")); fl.append(PageBreak())
        fl.append(heading(inline(title), color, 20, before=0, after=2))
        fl.append(Paragraph(inline(role), ParagraphStyle(
            f"role{color}", parent=body, fontName="LibSans-Bold",
            textColor=HexColor(color), spaceAfter=4, alignment=TA_LEFT)))
        cells = []
        for (alt, rel), caption in zip(imgs, caps):
            path = (ROOT / "charakterbuch" / rel).resolve()
            if bild_da(path, title):
                cells.append([thumb(path), Spacer(1, 2), Paragraph(inline(caption), cap_c)])
        while len(cells) < 3:
            cells.append([Paragraph("Bild folgt.", cap_c)])
        t = Table([cells], colWidths=[CONTENT_W / 3.0] * 3)
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                               ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 2),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 2),
                               ("TOPPADDING", (0, 0), (-1, -1), 0),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
        fl.append(t)
        fl.append(FrameBreak())
        # Spielkarte (Pilot Mara): Abschnitt "Spielen", Bildpfade nicht drucken,
        # Ausweis-/Waffenbilder klein dazu (Quelle CHARAKTERBUCH.md)
        sk_body = "\n".join(body_lines)
        sk_body_orig = sk_body
        if "### Spielkarte (A5)" in sk_body:
            sk_body = sk_body.replace("### Spielkarte (A5)", "### Spielen — Spielkarte")
            sk_body = "\n".join(z for z in sk_body.splitlines()
                             if not z.startswith("- Ausweisbild:"))
            sk_body = __import__("re").sub(r"Bild \S+, ", "", sk_body)
            fl += md_flow(sk_body, color)
            # Bilder generisch aus den Feldern (Ausweisbild + Waffe ... Bild ...)
            import re as _re
            for rel in _re.findall(r"(\.\./bilder/spielkarten/[\w.-]+\.webp)", sk_body_orig):
                sk_cap = Path(rel).stem.replace("-", " ").title()
                fl.append(img_flow((ROOT / "charakterbuch" / rel).resolve(), 42, sk_cap))
        else:
            fl += md_flow(sk_body, color)
    doc.build(fl)
    if FEHLENDE_BILDER:
        print(f"Hinweis: {len(FEHLENDE_BILDER)} Bilder fehlen, im PDF steht 'Bild folgt':")
        for f in FEHLENDE_BILDER:
            print("  -", f)
    return out


def main():
    secs = roman_sections()
    captions = {n: roman_caption(n, *secs[n]) for n in sorted(secs)}
    char_caps = {}
    roman = build_roman(captions)
    print("Roman:", roman)
    missions = build_missions()
    print("Missionsbuch:", missions)
    chars = build_characters(char_caps)
    print("Charakterbuch:", chars)

    lines = ["# Bildunterschriften — Open or Burn, Band 1", "",
             "Stand: 2026-12-28. Vernünftige Szenentexte für alle Bilder,",
             "keine Prompt- oder Produktionsnotizen.", "",
             "## Roman — 280 Stimmungsbilder", ""]
    lines += [f"- {captions[n]}" for n in sorted(captions)]
    lines += ["", "## Missionsbuch — Karten, Marker, Zustandsblatt", ""]
    lines += [f"- {MISSION_CAPTIONS[k]}" for k in
              ["mission1-hafen.svg", "mission2-klinik.svg", "mission3-wegwerfagenten.svg",
               "mission4-samen.svg", "mission5-silk-anlage.svg", "marker.svg",
               "zustandsblatt.svg", "befehlskette.svg", "politik.svg"]]
    lines += ["", "## Charakterbuch — 46 Figuren, je Referenz, Stimmung, Freizeit", ""]
    for name, caps in char_caps.items():
        lines.append(f"### {name}")
        lines += [f"- {c}" for c in caps]
        lines.append("")
    (ROOT / "inhalt/BILDUNTERSCHRIFTEN.md").write_text("\n".join(lines), encoding="utf-8")
    (ROOT / "tools/bildunterschriften.json").write_text(
        json.dumps({"roman": captions, "missionen": MISSION_CAPTIONS,
                    "charaktere": char_caps}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Bildunterschriften:", len(captions), "Roman,", len(MISSION_CAPTIONS),
          "Karten/Grafiken,", sum(len(v) for v in char_caps.values()), "Charakterbilder")


if __name__ == "__main__":
    main()
