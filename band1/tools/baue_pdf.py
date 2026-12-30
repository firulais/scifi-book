#!/usr/bin/env python3
"""Baut das Gratis-PDF Band 1 aus den Manuskript-.md (ReportLab).
Eigene Vektor-Covergrafik, keine offiziellen Logos/Artworks.
Aufruf: tools/.venv/bin/python tools/baue_pdf.py
Ausgabe: band1/Der-warme-Container-Band1.pdf (nicht ins Git)
"""
import re, html
from pathlib import Path
from reportlab.lib.pagesizes import A5
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                Table, TableStyle, HRFlowable, KeepTogether, Image as RLImage)
from reportlab.pdfgen import canvas as pdfcanvas

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "Der-warme-Container-Band1.pdf"
W, H = A5
INK = HexColor("#1a2332"); ACCENT = HexColor("#b5761b"); GREEN = HexColor("#2e6b4f")

body = ParagraphStyle("body", fontName="Times-Roman", fontSize=10.5, leading=15,
                      alignment=TA_JUSTIFY, textColor=INK, spaceAfter=6)
h_sec = ParagraphStyle("sec", fontName="Helvetica-Bold", fontSize=15, leading=18,
                       alignment=TA_CENTER, textColor=ACCENT, spaceBefore=14, spaceAfter=10)
h1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=17, leading=21,
                    alignment=TA_CENTER, textColor=INK, spaceAfter=10)
center = ParagraphStyle("c", parent=body, alignment=TA_CENTER)
choice = ParagraphStyle("choice", parent=body, leftIndent=10, spaceAfter=4, alignment=0)
small = ParagraphStyle("small", parent=body, fontSize=9, leading=12.5)

def md_inline(s):
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", s)
    return s

def paras(text, style=body):
    out=[]
    for block in re.split(r"\n\s*\n", text.strip()):
        block=block.strip()
        if not block: continue
        if block.startswith("**[") or block.startswith("["):
            for line in block.splitlines():
                out.append(Paragraph(md_inline(line.strip()), choice))
        else:
            out.append(Paragraph(md_inline(" ".join(block.splitlines())), style))
    return out

def cover(c, doc):
    if doc.page != 1: return
    c.saveState()
    c.setFillColor(HexColor("#101a2a")); c.rect(0,0,W,H,fill=1,stroke=0)
    # Regen
    c.setStrokeColor(HexColor("#3d5a80")); c.setLineWidth(0.5)
    for x in range(10, int(W), 14):
        for y in range(int(H*0.35), int(H), 46):
            c.line(x, y, x-6, y-22)
    # Container
    cx, cy, cw, ch = W*0.22, H*0.34, W*0.56, H*0.30
    c.setFillColor(HexColor("#24344d")); c.rect(cx,cy,cw,ch,fill=1,stroke=0)
    c.setStrokeColor(HexColor("#5b7aa6"))
    for i in range(1,6): c.line(cx+cw*i/6, cy, cx+cw*i/6, cy+ch)
    # Offene Tür, warmes Licht
    c.setFillColor(HexColor("#e8a33d")); c.rect(cx+cw*0.46, cy, cw*0.10, ch, fill=1, stroke=0)
    c.setFillColor(HexColor("#f5c86e")); c.rect(cx+cw*0.48, cy, cw*0.05, ch, fill=1, stroke=0)
    # Boden/Reflex
    c.setFillColor(HexColor("#0b1220")); c.rect(0,0,W,cy,fill=1,stroke=0)
    c.setFillColor(HexColor("#8a5a1d")); c.rect(cx+cw*0.46, cy-26, cw*0.10, 26, fill=1, stroke=0)
    # Zwei Silhouetten
    c.setFillColor(HexColor("#05080f"))
    for sx, tall in [(W*0.30, 62), (W*0.66, 72)]:
        c.circle(sx, cy-6, 7, fill=1, stroke=0)
        c.rect(sx-6, cy-6-tall, 12, tall, fill=1, stroke=0)
    c.setFillColor(GREEN); c.rect(W-6,0,6,H,fill=1,stroke=0)
    c.setFillColor(white); c.setFont("Helvetica-Bold", 30)
    c.drawCentredString(W/2, H*0.86, "Der warme")
    c.drawCentredString(W/2, H*0.86-34, "Container")
    c.setFont("Helvetica", 12); c.setFillColor(HexColor("#c9d6ea"))
    c.drawCentredString(W/2, H*0.86-58, "Ein playable book · Band 1")
    c.setFont("Helvetica-Bold", 14); c.setFillColor(white)
    c.drawCentredString(W/2, H*0.20, "unclesrouge")
    c.setFont("Helvetica", 8.5); c.setFillColor(HexColor("#c9d6ea"))
    c.drawCentredString(W/2, H*0.20-16, "Inoffizieller Fan-Artikel · gratis · nicht von Corvus Belli")
    c.restoreState()

def footer(c, doc):
    if doc.page == 1: return
    c.saveState(); c.setFont("Helvetica", 8); c.setFillColor(HexColor("#66707e"))
    c.drawCentredString(W/2, 14*mm, f"Der warme Container · unclesrouge · {doc.page}")
    c.restoreState()

def both(c, doc): cover(c,doc); footer(c,doc)

story = [Spacer(1, H*0.62), PageBreak()]
# Impressum / Hinweis
story += [Paragraph("Der warme Container", h1),
 Paragraph("Ein playable book · Band 1", center), Spacer(1,8),
 Paragraph("unclesrouge", center), Spacer(1,16),
 Paragraph("Inoffizieller Fan-Artikel. Gratis, nicht-kommerziell, nicht von Corvus Belli. "
           "Infinity ist eine Marke von Corvus Belli. Text, Figuren und Grafiken sind eigen; "
           "keine offiziellen Logos, Artworks oder Regeltexte. Bei Einspruch wird die "
           "Veröffentlichung zurückgenommen.", small), Spacer(1,10),
 Paragraph("<b>Wie man liest:</b> Roman zuerst. Lies die Abschnitte in der Reihenfolge deiner "
           "Entscheidungen. An Kipppunkten darfst du mit einem W20 würfeln — der Wurf verändert "
           "nur die Missionslage auf dem Zustandsblatt (Alarmstufe, Zeit, Verletzung, Ruf, "
           "Information, Schuld), nie direkt den Textweg. Probe: W20 ≤ WIP der Figur. Jedes passende Gespräch, jede Information und jede zusätzliche Figur gibt +3 auf WIP, alle Vorteile zusammen höchstens +6; je Alarmstufe über 1 −3. Keine festen Erschwernisse und keine festen Zielzahlen. "
           "Ohne Würfel wählst du selbst, ob etwas "
           "gelingt; der Preis steht im nächsten Abschnitt.", small), Spacer(1,10),
 Paragraph("<b>Für Erwachsene:</b> Liebe, Tod, Krankheit, Familie, Kinder, Glauben, Zorn, "
           "Verrat — und Aliens mit Gefühlen. Kein Tod ohne Namen, kein Sieg ohne Rechnung.", small),
 PageBreak()]

# Karten
story.append(Paragraph("Porto Azul — eigene Skizze", h1))
karten = (BASE/"karten"/"KARTEN.md").read_text(encoding="utf-8")
for block in re.findall(r"```(.*?)```", karten, re.S):
    story.append(Paragraph("<font face='Courier' size='7.5'>"+html.escape(block.strip()).replace("\n","<br/>")+"</font>", small))
    story.append(Spacer(1,8))
story.append(PageBreak())

# Zustandsblatt
story.append(Paragraph("Zustandsblatt", h1))
rows = [["Alarmstufe (0–3)",""],["Zeit / Frist",""],["Zielpunkte Primär/Sekundär/Geheim",""],
["Ruf PanOceania",""],["Ruf Shasvastii",""],["Ruf O-12 / Nomads / Haqqislam / Yu Jing",""],
["Schulden (wer, bei wem)",""],["Informationen",""],["Ausrüstung",""]]
t = Table(rows, colWidths=[62*mm, 62*mm])
t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.5,HexColor("#9aa6b5")),
 ("FONTNAME",(0,0),(-1,-1),"Helvetica"),("FONTSIZE",(0,0),(-1,-1),9),
 ("ROWBACKGROUNDS",(0,0),(-1,-1),[white,HexColor("#eef2f7")]),
 ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)]))
story += [t, Spacer(1,10),
 Paragraph("Figuren: Mara · Denis · Lina · Ibarra · Tomas · Sshae · Vorn · Ithil · Samenwächter — "
           "Verletzung, Belastung, Beziehung und Andenken je Figur hier notieren.", small),
 Spacer(1,6),
 Paragraph("Gedenkliste — kein Tod ohne Namen: _______________________________", small),
 PageBreak()]

# Manuskript
sections = {}
for f in sorted((BASE/"manuskript").glob("akt*.md")):
    parts = re.split(r"(?m)^## (\d+)\s*$", f.read_text(encoding="utf-8"))
    for i in range(1, len(parts), 2):
        sections[int(parts[i])] = parts[i+1].strip()
akt_titel = {1:"Akt 1 · Der warme Container",57:"Akt 2 · Die Klinik ohne Namen",
 113:"Akt 3 · Wegwerfagenten",169:"Akt 4 · Samen",225:"Akt 5 · Was rettet und tötet"}
for n in sorted(sections):
    if n in akt_titel:
        story += [PageBreak(), Paragraph(akt_titel[n], h1), Spacer(1,6)]
    story.append(Paragraph(str(n), h_sec))
    img = BASE.parent / "bilder" / "abschnitte-pdf" / f"abschnitt-{n:03d}.jpg"
    if img.exists():
        story.append(RLImage(str(img), width=110*mm, height=82*mm, kind="proportional"))
        story.append(Spacer(1,6))
    story += paras(sections[n])

story += [PageBreak(), Paragraph("Ende von Band 1", h1),
 Paragraph("Was aus den Menschen geworden ist, steht in deinem Durchlauf. "
           "Welche Figuren, Wege und Profile für Band 2 existieren oder nicht mehr, "
           "entscheidet dein Ausgang: Vorschrift, Preis, Samen oder Asche.", body),
 Paragraph("Inoffizieller Fan-Artikel · gratis · unclesrouge", center)]

doc = SimpleDocTemplate(str(OUT), pagesize=A5,
    leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=18*mm,
    title="Der warme Container — Band 1", author="unclesrouge")
doc.build(story, onFirstPage=both, onLaterPages=both)
print(f"PDF: {OUT}  Abschnitte: {len(sections)}")
