#!/usr/bin/env python3
"""Baut das Gratis-PDF des Missionsbuchs aus MISSIONSBUCH.md und svg/*.svg.
ReportLab, eigene Vektorgrafiken, keine offiziellen Logos/Artworks.
Aufruf mit venv: ../../band1/tools/.venv/bin/python tools/baue_pdf.py
Ausgabe: missionsbuch/Der-warme-Container-Missionsbuch.pdf (nicht ins Git)
"""
import re, html
from pathlib import Path
import xml.etree.ElementTree as ET
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                Table, TableStyle, HRFlowable, Flowable)

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "Der-warme-Container-Missionsbuch.pdf"
W,H = A4
INK=HexColor("#1a2332"); ACCENT=HexColor("#b5761b"); GREEN=HexColor("#2e6b4f"); PAN=HexColor("#2456a6")

body=ParagraphStyle("body",fontName="Times-Roman",fontSize=10.5,leading=15,alignment=TA_JUSTIFY,textColor=INK,spaceAfter=6)
h1=ParagraphStyle("h1",fontName="Helvetica-Bold",fontSize=20,leading=24,alignment=TA_CENTER,textColor=INK,spaceBefore=12,spaceAfter=10)
h2=ParagraphStyle("h2",fontName="Helvetica-Bold",fontSize=15,leading=19,textColor=PAN,spaceBefore=14,spaceAfter=7)
h3=ParagraphStyle("h3",fontName="Helvetica-Bold",fontSize=12,leading=16,textColor=GREEN,spaceBefore=10,spaceAfter=5)
center=ParagraphStyle("c",parent=body,alignment=TA_CENTER)
small=ParagraphStyle("small",parent=body,fontSize=8.5,leading=11.5)
cell=ParagraphStyle("cell",parent=body,fontSize=8.5,leading=11,alignment=0,spaceAfter=2)

def inline(s):
    s=html.escape(s)
    s=re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",s)
    s=re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)",r"<i>\1</i>",s)
    s=re.sub(r"`([^`]+)`",r"\1",s)
    return s

class SvgFlowable(Flowable):
    """Zeichnet unsere einfachen SVG (rect/circle/line/text) als Vektor ins PDF."""
    def __init__(self,path,width=170*mm):
        super().__init__(); self.path=Path(path)
        root=ET.parse(self.path).getroot()
        vb=[float(x) for x in root.attrib.get("viewBox","0 0 960 960").split()]
        self.vw,self.vh=vb[2],vb[3]
        self.width=width; self.height=width*self.vh/self.vw
        self.root=root
    def wrap(self,aW,aH):
        w=min(self.width,aW); return w, w*self.vh/self.vw
    def draw(self):
        c=self.canv; w,h=self.wrap(10**6,10**6); sx=w/self.vw; sy=h/self.vh
        def X(x): return float(x)*sx
        def Y(y): return h-float(y)*sy
        def col(v,default=None):
            if not v or v=="none": return default
            try: return HexColor(v)
            except Exception: return default
        for el in self.root.iter():
            tag=el.tag.split("}")[-1]; a=el.attrib
            op=float(a.get("opacity",1))
            if tag=="rect":
                fill=col(a.get("fill")); stroke=col(a.get("stroke"))
                c.saveState(); c.setFillAlpha(op)
                if fill: c.setFillColor(fill)
                if stroke: c.setStrokeColor(stroke); c.setLineWidth(float(a.get("stroke-width",1))*sx)
                c.rect(X(a.get("x",0)),Y(float(a.get("y",0))+float(a.get("height",0))),
                       float(a.get("width",0))*sx,float(a.get("height",0))*sy,
                       stroke=1 if stroke else 0,fill=1 if fill else 0)
                c.restoreState()
            elif tag=="circle":
                fill=col(a.get("fill")); stroke=col(a.get("stroke"))
                c.saveState()
                if fill: c.setFillColor(fill)
                if stroke: c.setStrokeColor(stroke); c.setLineWidth(float(a.get("stroke-width",1))*sx)
                c.circle(X(a.get("cx",0)),Y(a.get("cy",0)),float(a.get("r",0))*sx,
                         stroke=1 if stroke else 0,fill=1 if fill else 0)
                c.restoreState()
            elif tag=="line":
                stroke=col(a.get("stroke"),INK); c.saveState(); c.setStrokeColor(stroke)
                c.setLineWidth(float(a.get("stroke-width",1))*sx)
                c.line(X(a.get("x1",0)),Y(a.get("y1",0)),X(a.get("x2",0)),Y(a.get("y2",0))); c.restoreState()
            elif tag=="text" and el.text:
                size=float(a.get("font-size",16))*sx
                bold=a.get("font-weight")=="bold"
                c.saveState(); c.setFillColor(col(a.get("fill"),INK))
                c.setFont("Helvetica-Bold" if bold else "Helvetica",max(size,5))
                x=X(a.get("x",0)); y=Y(a.get("y",0))
                if a.get("text-anchor")=="middle": c.drawCentredString(x,y,el.text)
                else: c.drawString(x,y,el.text)
                c.restoreState()

def footer(c,doc):
    c.saveState(); c.setFont("Helvetica",7.5); c.setFillColor(INK)
    c.drawCentredString(W/2,12*mm,"Der warme Container — Missionsbuch · unclesrouge · gratis · inoffizieller Fan-Artikel")
    c.drawRightString(W-15*mm,12*mm,str(doc.page)); c.restoreState()

def cover(c,doc):
    if doc.page!=1: footer(c,doc); return
    c.saveState(); c.setFillColor(HexColor("#101a2a")); c.rect(0,0,W,H,fill=1,stroke=0)
    c.setStrokeColor(HexColor("#3d5a80")); c.setLineWidth(0.6)
    for x in range(12,int(W),16):
        for y in range(int(H*0.3),int(H),52): c.line(x,y,x-7,y-24)
    # Container + Karte schematisch
    c.setFillColor(HexColor("#2456a6")); c.rect(W*0.18,H*0.34,W*0.64,H*0.2,stroke=0,fill=1)
    c.setStrokeColor(white); c.setLineWidth(2); c.rect(W*0.18,H*0.34,W*0.64,H*0.2,stroke=1,fill=0)
    for i in range(1,6): c.line(W*0.18+i*W*0.64/6,H*0.34,W*0.18+i*W*0.64/6,H*0.54)
    c.setFillColor(HexColor("#b03030")); c.circle(W/2,H*0.44,16,stroke=0,fill=1)
    c.setFillColor(white); c.setFont("Helvetica-Bold",30)
    c.drawCentredString(W/2,H*0.72,"DER WARME CONTAINER")
    c.setFont("Helvetica-Bold",20); c.setFillColor(HexColor("#e8b34b"))
    c.drawCentredString(W/2,H*0.66,"MISSIONSBUCH")
    c.setFont("Helvetica",13); c.setFillColor(white)
    c.drawCentredString(W/2,H*0.60,"Das Buch spielen · fünf Missionen · zwei Teams · ein Auto-Player")
    c.drawCentredString(W/2,H*0.25,"unclesrouge")
    c.setFont("Helvetica",9)
    c.drawCentredString(W/2,H*0.20,"Gratis · inoffizieller Fan-Artikel · eigener Text, eigene Grafiken")
    c.restoreState()

def build():
    text=(BASE/"MISSIONSBUCH.md").read_text(encoding="utf-8")
    story=[Spacer(1,150*mm),PageBreak()]
    lines=text.splitlines(); i=0; first_h1=True
    while i<len(lines):
        line=lines[i].rstrip()
        if not line.strip(): i+=1; continue
        m=re.match(r"!\[.*?\]\((svg/[^)]+)\)",line.strip())
        if m:
            story.append(SvgFlowable(BASE/m.group(1))); story.append(Spacer(1,4*mm)); i+=1; continue
        if line.startswith("|") and i+1<len(lines) and re.match(r"^\|[\s:|-]+\|$",lines[i+1].strip()):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith("|"):
                if re.match(r"^\|[\s:|-]+\|$",lines[i].strip()): i+=1; continue
                rows.append([Paragraph(inline(c.strip()),cell) for c in lines[i].strip().strip("|").split("|")]); i+=1
            t=Table(rows,repeatRows=1)
            t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.5,INK),("BACKGROUND",(0,0),(-1,0),HexColor("#e8edf2")),
                                   ("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4)]))
            story.append(t); story.append(Spacer(1,3*mm)); continue
        if line.startswith("# "):
            if first_h1: first_h1=False; i+=1; continue
            story.append(PageBreak()); story.append(Paragraph(inline(line[2:]),h1)); i+=1; continue
        if line.startswith("## "): story.append(Paragraph(inline(line[3:]),h2)); i+=1; continue
        if line.startswith("### "): story.append(Paragraph(inline(line[4:]),h3)); i+=1; continue
        if line.strip()=="---": story.append(HRFlowable(width="100%",color=ACCENT)); i+=1; continue
        # Absatz / Liste sammeln
        block=[line.strip()]; i+=1
        while i<len(lines) and lines[i].strip() and not lines[i].startswith("#") and not lines[i].strip().startswith("|") and not lines[i].strip().startswith("!["):
            block.append(lines[i].strip()); i+=1
        if all(re.match(r"^(-|\d+\.)\s",b) for b in block):
            for b in block: story.append(Paragraph(inline(b),body))
        else:
            story.append(Paragraph(inline(" ".join(block)),body))
    doc=SimpleDocTemplate(str(OUT),pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=16*mm,bottomMargin=16*mm,
                          title="Der warme Container — Missionsbuch",author="unclesrouge")
    doc.build(story,onFirstPage=cover,onLaterPages=footer)
    print(f"PDF gebaut: {OUT} ({OUT.stat().st_size} Byte)")

if __name__=="__main__": build()
