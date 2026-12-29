#!/usr/bin/env python3
"""Mara Voss Spielkarten Probe PDF: A5, Karte 1/2 + 2/2, Vorder-/Rueckseite.
Aufruf: band1/tools/.venv/bin/python spielkarten-probe/baue_mara_pdf.py
"""
from pathlib import Path
from PIL import Image as PILImage
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A5
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, Image as RLImage, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parent
BILDER = ROOT / "bilder"
CACHE = ROOT / "pdf-cache"; CACHE.mkdir(exist_ok=True)
OUT = ROOT / "mara-voss-spielkarten-a5.pdf"
W, H = A5  # 148 x 210 mm
BLAU = HexColor("#527a94"); HELL = HexColor("#f4f2ec"); DUNKEL = HexColor("#24303a")
ROT = HexColor("#96504a"); ROT_BG = HexColor("#f9efec"); GRAU = HexColor("#6b757e")
LINIE = HexColor("#c9d4da")

def jpg(name, maxpx=600):
    src = BILDER / name; dst = CACHE / (Path(name).stem + ".jpg")
    im = PILImage.open(src).convert("RGB")
    im.thumbnail((maxpx, maxpx)); im.save(dst, quality=82)
    return str(dst)

# Icon je Eigenschaft: einfarbig, eigene Farbe + eigene Form (zentrales Set,
# SVG-Vorlagen in bilder/icons/, hier als PNG fuer ReportLab gezeichnet)
ICON_FARBEN = {"MOV":"#6d9a7a","CC":"#96504a","BS":"#c07a45","PH":"#8a7aa8",
               "WIP":"#5d8fa3","ARM":"#5d7ea6","BTS":"#a06a96","VITA":"#b05a6b","S":"#a67c3d"}
def icon_png(name):
    from PIL import ImageDraw
    dst = CACHE / f"icon-{name.lower()}.png"
    im = PILImage.new("RGBA", (240,240), (0,0,0,0)); d = ImageDraw.Draw(im)
    c = ICON_FARBEN[name]; w = 26
    if name == "MOV":
        for x in (35,115): d.line([(x,45),(x+75,120),(x,195)], fill=c, width=30, joint="curve")
    elif name == "CC":
        d.line([(55,185),(175,55)], fill=c, width=22); d.line([(185,185),(65,55)], fill=c, width=22)
        d.line([(150,40),(190,40),(190,80)], fill=c, width=18); d.line([(90,40),(50,40),(50,80)], fill=c, width=18)
        d.line([(40,165),(75,200)], fill=c, width=18); d.line([(200,165),(165,200)], fill=c, width=18)
    elif name == "BS":
        d.ellipse([55,55,185,185], outline=c, width=18)
        for a,b in [((120,15),(120,65)),((120,175),(120,225)),((15,120),(65,120)),((175,120),(225,120))]:
            d.line([a,b], fill=c, width=18)
        d.ellipse([105,105,135,135], fill=c)
    elif name == "PH":
        d.line([(25,205),(90,115),(135,165),(205,55)], fill=c, width=26, joint="curve")
        d.line([(150,50),(208,50),(208,108)], fill=c, width=26, joint="curve")
    elif name == "WIP":
        import math
        pts = [(15+210*t/40, 120-85*math.sin(math.pi*t/40)) for t in range(41)]
        pts += [(225-210*t/40, 120+85*math.sin(math.pi*t/40)) for t in range(41)]
        d.polygon(pts, outline=c, width=20); d.ellipse([92,92,148,148], fill=c)
    elif name == "ARM":
        d.polygon([(120,15),(200,45),(200,115),(120,225),(40,115),(40,45)], fill=c)
        d.line([(120,45),(120,195)], fill="white", width=18)
    elif name == "BTS":
        d.polygon([(120,15),(210,67),(210,173),(120,225),(30,173),(30,67)], outline=c, width=20)
        d.polygon([(135,55),(85,135),(115,135),(100,190),(160,105),(128,105)], fill=c)
    elif name == "VITA":
        d.ellipse([35,45,125,135], fill=c); d.ellipse([115,45,205,135], fill=c)
        d.polygon([(42,105),(198,105),(120,215)], fill=c)
    elif name == "S":
        d.ellipse([65,20,125,80], fill=c); d.polygon([(50,220),(50,125),(140,125),(140,220)], fill=c)
        d.line([(195,30),(195,210)], fill=c, width=18)
        d.line([(170,60),(195,28),(220,60)], fill=c, width=18, joint="curve")
        d.line([(170,180),(195,212),(220,180)], fill=c, width=18, joint="curve")
    im.save(dst); return str(dst)


# Icon je Aktion: einfarbig, eigene Farbe + Form, vor jedem Knopf
AKTION_FARBEN={"bewegen":"#6d9a7a","schiessen":"#c07a45","entdecken":"#5d8fa3","nahkampf":"#96504a","reset":"#5d8fa3",
 "klettern":"#8a7aa8","deckung":"#6d8cae","feuerunterstuetzung":"#b0715f",
 "lieutenant":"#b3923f","empfohlen":"#f2e7c8","zurueckschiessen":"#f0d9d2",
 "ausweichen":"#a06a96","nichts":"#9aa0a6","befehl":"#c9d4da"}
def aktion_png(name):
    from PIL import ImageDraw
    import math
    dst=CACHE/f"aktion-{name}.png"; im=PILImage.new("RGBA",(240,240),(0,0,0,0)); d=ImageDraw.Draw(im); c=AKTION_FARBEN[name]
    if name=="bewegen":
        d.ellipse([55,25,120,125],fill=c); d.ellipse([125,115,190,215],fill=c)
    elif name=="schiessen":
        d.ellipse([55,55,185,185],outline=c,width=20)
        for a,b in [((120,10),(120,65)),((120,175),(120,230)),((10,120),(65,120)),((175,120),(230,120))]: d.line([a,b],fill=c,width=20)
        d.ellipse([105,105,135,135],fill=c)
    elif name=="entdecken":
        pts=[(15+210*t/40,120-85*math.sin(math.pi*t/40)) for t in range(41)]+[(225-210*t/40,120+85*math.sin(math.pi*t/40)) for t in range(41)]
        d.polygon(pts,outline=c,width=20); d.ellipse([90,90,150,150],fill=c)
    elif name=="klettern":
        d.line([(70,225),(70,15)],fill=c,width=24); d.line([(170,225),(170,15)],fill=c,width=24)
        for y in (65,120,175): d.line([(70,y),(170,y)],fill=c,width=24)
    elif name=="deckung":
        d.polygon([(25,215),(25,90),(80,90),(80,45),(160,45),(160,90),(215,90),(215,215)],fill=c)
        d.line([(25,145),(215,145)],fill="#24303a",width=14); d.line([(120,145),(120,215)],fill="#24303a",width=14)
    elif name=="feuerunterstuetzung":
        d.ellipse([20,95,70,145],fill=c)
        for y2 in (45,120,195): d.line([(75,120),(205,y2)],fill=c,width=20)
        for y2 in (45,120,195): d.polygon([(205,y2-18),(232,y2),(205,y2+18)],fill=c)
    elif name=="lieutenant":
        pts=[]
        for i in range(10):
            r=105 if i%2==0 else 45; a=-math.pi/2+i*math.pi/5; pts.append((120+r*math.cos(a),120+r*math.sin(a)))
        d.polygon(pts,fill=c)
    elif name=="empfohlen":
        d.ellipse([25,25,215,215],outline=c,width=20); d.line([(65,125),(105,165),(180,70)],fill=c,width=26,joint="curve")
    elif name=="zurueckschiessen":
        d.arc([45,55,195,205],start=300,end=190,fill=c,width=24); d.line([(155,25),(205,70),(155,115)],fill=c,width=24,joint="curve"); d.ellipse([100,145,130,175],fill=c)
    elif name=="ausweichen":
        d.arc([35,45,190,220],start=90,end=300,fill=c,width=26); d.line([(75,95),(130,35),(185,95)],fill=c,width=26,joint="curve"); d.ellipse([25,190,60,225],fill=c)
    elif name=="nichts":
        d.ellipse([30,30,210,210],outline=c,width=24); d.line([(60,180),(180,60)],fill=c,width=26)
    elif name=="nahkampf":
        d.line([(55,185),(175,55)],fill=c,width=22); d.line([(185,185),(65,55)],fill=c,width=22)
    elif name=="reset":
        d.arc([40,40,200,200],start=40,end=340,fill=c,width=24); d.line([(165,25),(205,65),(155,75)],fill=c,width=24,joint="curve")
    elif name=="befehl":
        d.ellipse([30,30,210,210],outline=c,width=20); d.polygon([(95,70),(170,120),(95,170)],fill=c)
    im.save(dst); return str(dst)

def S(name, **kw):
    base = dict(fontName="Helvetica", fontSize=9, leading=11.5, textColor=HexColor("#24303a"))
    base.update(kw); return ParagraphStyle(name, **base)

titel = S("titel", fontName="Helvetica-Bold", fontSize=24, leading=26)
sub = S("sub", fontName="Helvetica-Bold", fontSize=9.5, textColor=BLAU)
h2 = S("h2", fontName="Helvetica-Bold", fontSize=12, leading=14, textColor=DUNKEL, spaceBefore=7, spaceAfter=3)
txt = S("txt"); klein = S("klein", fontSize=7.8, leading=10, textColor=GRAU)
knopf_t = S("kt", fontName="Helvetica-Bold", fontSize=10, leading=12, textColor=HexColor("#24303a"))
knopf_s = S("ks", fontSize=8, leading=10, textColor=HexColor("#5d6872"))
rot_t = S("rt", fontName="Helvetica-Bold", fontSize=10, leading=12, textColor=HexColor("#24303a"))
rot_s = S("rs", fontSize=8, leading=10, textColor=HexColor("#7c4436"))
zelle = S("z", fontSize=8.2, leading=10)
zelle_b = S("zb", fontName="Helvetica-Bold", fontSize=10, leading=12, alignment=TA_CENTER)
kopf_s = S("kopf", fontName="Helvetica-Bold", fontSize=8.5, textColor=HexColor("#24303a"))

def kopf(karte, seite):
    t = Table([[Paragraph("Mara Voss · PanOceania · Lieutenant · Fusilier", kopf_s),
                Paragraph(f"KARTE {karte} · {seite}", kopf_s)]], colWidths=[88*mm, 44*mm])
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),HexColor("#f7f5f0")),("BOX",(0,0),(-1,-1),0.8,LINIE),
        ("INNERGRID",(0,0),(-1,-1),0.4,LINIE),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),
        ("ALIGN",(1,0),(1,0),"RIGHT")]))
    return t

def band(werte):
    farben = {"+3":HexColor("#dfeadb"),"0":HexColor("#dde8ec"),"−3":HexColor("#f2e7c8"),
              "−6":HexColor("#f0d9d2"),"—":HexColor("#eceae5")}
    dist = ["≤20","≤40","≤60","≤80","≤100","≤120","≤240"]
    bs = S("band", fontName="Helvetica-Bold", fontSize=8.5, leading=10, alignment=TA_CENTER)
    bs2 = S("band2", fontSize=6.5, leading=7.5, alignment=TA_CENTER, textColor=GRAU)
    row = [[Paragraph(f"<font size=6.5>{d} cm</font><br/>{v}", bs) for d, v in zip(dist, werte)]]
    t = Table(row, colWidths=[132*mm/7]*7)
    style = [("BOX",(0,0),(-1,-1),0.5,GRAU),("INNERGRID",(0,0),(-1,-1),0.4,white),
             ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2),
             ("LEFTPADDING",(0,0),(-1,-1),1),("RIGHTPADDING",(0,0),(-1,-1),1)]
    for i, v in enumerate(werte):
        style.append(("BACKGROUND",(i,0),(i,0),farben[v]))
    t.setStyle(TableStyle(style)); return t

def knopf_grid(items, rot=False):
    cells = []
    for i in range(0, len(items), 2):
        row = []
        for icon, titel_, satz in items[i:i+2]:
            kopf_zeile = Table([[RLImage(aktion_png(icon), width=8*mm, height=8*mm),
                                 Paragraph(titel_, rot_t if rot else knopf_t)]],
                               colWidths=[10*mm, 43*mm])
            kopf_zeile.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"MIDDLE"),
                ("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),1),
                ("TOPPADDING",(0,0),(-1,-1),0),("BOTTOMPADDING",(0,0),(-1,-1),1)]))
            row.append([kopf_zeile, Paragraph(satz, rot_s if rot else knopf_s)])
        while len(row) < 2: row.append("")
        cells.append(row)
    t = Table(cells, colWidths=[65*mm, 65*mm], spaceBefore=2)
    bg = HexColor("#fdfaf8") if rot else HexColor("#fdfcf9")
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),bg),("BOX",(0,0),(-1,-1),0.8,ROT if rot else LINIE),
        ("INNERGRID",(0,0),(-1,-1),0.5,HexColor("#e8e3d8")),("VALIGN",(0,0),(-1,-1),"TOP"),
        ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)]))
    return t

story = []
# ---- Karte 1/2 Vorderseite ----
story += [kopf("1/2","VORDERSEITE"), Spacer(1,4*mm)]
kopf_t = Table([[RLImage(jpg("mara-ausweis.webp"), width=38*mm, height=38*mm),
    [Paragraph("PanOceania · Lieutenant · Fusilier", sub), Paragraph("Mara Voss", titel),
     Paragraph("<b>In einem Satz:</b> Bleib an Cover-Gelände, führe von vorn, schütz Denis und Lina.", txt),
     Spacer(1,2*mm),
     Paragraph("<b>Stärke:</b> Führt und hält stand<br/><b>Schwäche:</b> Kann niemanden zurücklassen<br/><b>Preis:</b> Familie oder Befehl", txt)]]],
    colWidths=[42*mm, 90*mm])
kopf_t.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),2),
    ("BOX",(0,0),(0,0),1.2,LINIE)]))
story += [kopf_t, Paragraph("Echte Werte — Fusilier Lieutenant", h2)]
kosten_s = S("kosten", fontName="Helvetica-Bold", fontSize=10, leading=20, alignment=TA_CENTER)
kosten = Table([[Paragraph("<b><font size=16>10</font></b><br/>Punkte", kosten_s),
                 Paragraph("<b><font size=16>0</font></b><br/>SWC", kosten_s),
                 Paragraph("<b><font size=16>LI</font></b><br/>leichte Infanterie", kosten_s)]],
               colWidths=[44*mm]*3)
kosten.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),HELL),("BOX",(0,0),(-1,-1),0.8,LINIE),
    ("INNERGRID",(0,0),(-1,-1),0.5,LINIE),("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
story += [kosten, Spacer(1,2*mm),
    Paragraph("<b>Fast immer: W20 ≤ Wert.</b> Modifikatoren verändern den Wert. Beispiel: BS 12, Ziel an Cover-Gelände −3, Reichweite +3 → trifft bei ≤ 12.", txt)]
profil = [("MOV","10-10","Bewegen: 1. Aktion bis 10 cm, 2. Aktion noch einmal 10 cm"),
 ("CC","13","Nahkampf: W20 ≤ 13 trifft im direkten Kontakt"),
 ("BS","12","Schießen: W20 ≤ 12 trifft, Modifikatoren dazu"),
 ("PH","10","Ausweichen, Klettern, Springen: W20 ≤ 10"),
 ("WIP","12","Entdecken und Spezialisten-Würfe: W20 ≤ 12"),
 ("ARM","1","Rüstung: +1 auf Rettungswurf gegen normale Treffer"),
 ("BTS","0","Schutz gegen Spezialmunition/Hacken: kein Bonus"),
 ("VITA","1","Eine Wunde, dann bewusstlos"),
 ("S","2","Größe/Silhouette für Sicht und Deckung")]
pt = Table([[RLImage(icon_png(a), width=7*mm, height=7*mm),
             Paragraph(f"<b>{a}</b>", zelle), Paragraph(f"<b>{b}</b>", zelle_b),
             Paragraph(c, zelle)] for a,b,c in profil], colWidths=[11*mm,16*mm,20*mm,85*mm])
pt.setStyle(TableStyle([("ROWBACKGROUNDS",(0,0),(-1,-1),[white,HELL]),
    ("LINEBELOW",(0,0),(-1,-2),0.4,LINIE),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
    ("ALIGN",(0,0),(0,-1),"CENTER"),
    ("LEFTPADDING",(0,0),(0,-1),2),("RIGHTPADDING",(0,0),(0,-1),2),
    ("TOPPADDING",(0,0),(-1,-1),1.8),("BOTTOMPADDING",(0,0),(-1,-1),1.8)]))
story += [pt, Spacer(1,2*mm),
    Paragraph("Line Troops · Befehl regulär + Lieutenant-Befehl · Spezialist nein · Werte-Stand Army-Daten, QR zur Liste zum Nachprüfen (Probe ohne QR).", klein),
    PageBreak()]

# ---- Karte 1/2 Rückseite ----
story += [kopf("1/2","RÜCKSEITE"), Paragraph("Was kann ich jetzt tun?", h2)]
flow = Table([[Paragraph("AKTIVIEREN → Befehl ausgeben → 1. Aktion → Feind sieht dich? Er reagiert (ARO) → 2. Aktion",
    S("flow", fontName="Helvetica-Bold", fontSize=9.5, leading=13, alignment=TA_CENTER, textColor=DUNKEL))]], colWidths=[132*mm])
flow.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),HELL),("BOX",(0,0),(-1,-1),0.8,LINIE),
    ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6),
    ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6)]))
story += [flow, Paragraph("DEIN ZUG — zwei kurze Aktionen oder eine lange", h2)]
story += [knopf_grid([
 ("bewegen","BEWEGEN <font size=6.5 color=\"#98a0a7\">MOVE</font>","An Cover-Gelände (teilweise verdeckt) oder Schussposition. Prone nur mit Bewegen, halbe Weite."),
 ("schiessen","SCHIESSEN <font size=6.5 color=\"#98a0a7\">BS ATTACK</font>","Combi Rifle. Nur einmal pro Befehl — kein Schießen + Schießen."),
 ("entdecken","ENTDECKEN <font size=6.5 color=\"#98a0a7\">DISCOVER</font>","Getarnten Feind aufspüren. WIP 12."),
 ("nahkampf","NAHKAMPF <font size=6.5 color=\"#98a0a7\">CC ATTACK</font>","CC 13, nur im direkten Kontakt."),
 ("ausweichen","AUSWEICHEN <font size=6.5 color=\"#98a0a7\">DODGE</font>","PH 10. Prone nur zusammen mit der Ausweichbewegung, halbe Weite."),
 ("nichts","NICHTS TUN <font size=6.5 color=\"#98a0a7\">IDLE</font>","Warten, Stellung halten.")]),
 Paragraph("LANGE AKTION — ganzer Befehl statt zwei kurzer", h2),
 knopf_grid([
 ("klettern","KLETTERN / SPRINGEN <font size=6.5 color=\"#98a0a7\">CLIMB / JUMP</font>","Beides lang, PH 10. Dach, Mauer, Abkürzung."),
 ("feuerunterstuetzung","UNTERDRÜCKUNGS-<br/>FEUER <font size=6.5 color=\"#98a0a7\">SUPPRESSIVE FIRE</font>","Bis 40 cm 0, bis 60 cm −3. ARO dann B 3, Gegner bis 60 cm −3.")])]
story += [Spacer(1,3*mm), knopf_grid([
 ("lieutenant","LIEUTENANT-BEFEHL <font size=6.5 color=\"#98a0a7\">LIEUTENANT ORDER</font>","Extra Befehl nur für Mara. Achtung: Danach weiß der Gegner, sie ist Lieutenant."),
 ("empfohlen","EMPFOHLEN <font size=6.5 color=\"#98a0a7\">RECOMMENDED</font>","Bewegen + Schießen · Bewegen + Bewegen · Entdecken + Schießen")])]
warn = Table([[Paragraph("<b>Warnung:</b> Fällt Mara, „Loss of Lieutenant“ — alle irregulär, kein gemeinsamer Pool, neuer Lieutenant am Zugende.",
    S("warn", fontName="Helvetica-Bold", fontSize=9.5, leading=13, textColor=HexColor("#7c4436")))]], colWidths=[132*mm])
warn.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),HexColor("#f9efec")),("BOX",(0,0),(-1,-1),0.6,HexColor("#ecd3ca")),("TOPPADDING",(0,0),(-1,-1),7),
    ("BOTTOMPADDING",(0,0),(-1,-1),7),("LEFTPADDING",(0,0),(-1,-1),7),("RIGHTPADDING",(0,0),(-1,-1),7)]))
story += [Spacer(1,4*mm), warn, Spacer(1,4*mm),
    Paragraph("Spezialist: <b>nein</b> — kein „Ziel öffnen“. Denis decken, während er hackt.", txt),
    Paragraph("Weiter: Waffen und Ausrüstung auf Karte 2/2.", klein), PageBreak()]

# ---- Karte 2/2 Vorderseite ----
story += [kopf("2/2","VORDERSEITE"), Paragraph("Waffen aus der Liste", h2)]
waffen = [
 ("waffe-combi-rifle.webp","Combi Rifle — Hauptwaffe, gut an Cover-Gelände",
  "<b>PS 7</b> · <b>B 3 Würfel</b> (ARO 1) · Munition N · Rettung ARM×1<br/>Unterdrückungsfeuer (Suppressive Fire): ARO B 3, Gegner bis 60 cm −3",
  ["+3","+3","−3","−3","−6","−6","—"]),
 ("waffe-pistole.webp","Pistole — wenn Feind dicht dran ist",
  "<b>PS 9</b> · <b>B 2 Würfel</b> (ARO 1) · Munition N · Rettung ARM×1",
  ["+3","0","−6","—","—","—","—"]),
 ("waffe-nahkampf.webp","Nahkampfwaffe (CC) — nur direkter Kontakt, CC 13",
  "<b>PS 8</b> · <b>B 1 Würfel</b> · Munition N · Rettung ARM×1<br/>Keine Reichweite: nur wenn Bases sich berühren.", None)]
for bild, name, stats, b in waffen:
    t = Table([[RLImage(jpg(bild), width=24*mm, height=24*mm),
        [Paragraph(f"<b>{name}</b>", txt), Paragraph(stats, zelle)]]], colWidths=[28*mm,104*mm])
    t.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),2),
        ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)]))
    story += [t]
    if b: story += [band(b)]
    story += [Spacer(1,2.5*mm)]
story += [Paragraph("<b>PS kleiner = gefährlicher.</b> Rettung: W20 ≤ PS + ARM/BTS, an Cover-Gelände +3. Beispiel PS 7 gegen ARM 1: rettet ≤ 8, mit Cover ≤ 11. <b>B</b> = Würfel im eigenen Zug, ARO meist 1.", txt),
    Paragraph("Entdecken (WIP 12) — Modifikator nach Entfernung", h2),
    band(["+3","0","0","0","−3","−3","−6"]),
    Paragraph("Unterdrückungsfeuer (Suppressive Fire, lange Aktion) — ARO B 3", h2),
    band(["0","0","−3","—","—","—","—"]), PageBreak()]

# ---- Karte 2/2 Rückseite ----
story += [kopf("2/2","RÜCKSEITE"), Paragraph("Ausrüstung", h2)]
ausr = Table([[Paragraph("<b>Rüstung ARM 1, BTS 0, VITA 1</b><br/>Leichte Rüstung. Cover nur an teilweise verdeckendem Gelände: +3 Rettung, −3 für den Schützen. Prone nur mit Bewegung, halbe Weite.", txt)],
 [Paragraph("<b>Lieutenant-Befehl</b><br/>Ein eigener Befehl nur für Mara. Nutzen verrät sie als Lieutenant. Knopf auf Karte 1/2.", txt)],
 [Paragraph("<b>Spezialist: nein</b><br/>Kein „Ziel öffnen“. Denis decken, während er hackt.", txt)]], colWidths=[132*mm])
ausr.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),HELL),("BOX",(0,0),(-1,-1),0.8,LINIE),
    ("LINEBELOW",(0,0),(-1,-2),0.5,LINIE),("LEFTPADDING",(0,0),(-1,-1),7),
    ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
story += [ausr, Paragraph("GEGNERZUG — Reaktion (ARO)", h2),
    Paragraph("Feind handelt in Sichtlinie oder Kontrollzone? Genau eine Reaktion, kein Befehl nötig.", txt)]
story += [knopf_grid([
 ("zurueckschiessen","ZURÜCKSCHIESSEN <font size=6.5 color=\"#98a0a7\">BS ATTACK</font>","An Cover-Gelände, Entfernung passt. Im Unterdrückungsfeuer B 3."),
 ("nahkampf","NAHKAMPF <font size=6.5 color=\"#98a0a7\">CC ATTACK</font>","CC 13, nur Kontakt."),
 ("ausweichen","AUSWEICHEN <font size=6.5 color=\"#98a0a7\">DODGE</font>","PH 10, offen oder Feind besser."),
 ("entdecken","ENTDECKEN <font size=6.5 color=\"#98a0a7\">DISCOVER</font>","WIP 12, getarnten Feind aufspüren."),
 ("reset","RESET <font size=6.5 color=\"#98a0a7\">RESET</font>","WIP 12, gegen Hacking-/Comms-Angriffe."),
 ("nichts","NICHTS TUN <font size=6.5 color=\"#98a0a7\">IDLE</font>","Reagieren würde verraten oder schlechter stellen.")], rot=True),
 Paragraph("<b>Würfel:</b> Vergleichswurf (Face to Face) — gelungene Würfe vergleichen, höherer Erfolg gewinnt. Kritisch = genau Zielzahl, schlägt normale Erfolge. Guts Roll nach überlebtem Angriff (WIP), sonst in Cover/Prone zurück.", txt)]
story += [Spacer(1,4*mm),
    Paragraph("<b>Am Tisch:</b> Stellung halten, Spezialisten decken, Rückweg freihalten.", txt),
    Paragraph("<i>„Kein Tod ohne Namen.“</i>", txt), Spacer(1,4*mm),
    Paragraph("Zustand ankreuzen:", h2),
    Paragraph("[ ] verletzt &nbsp;&nbsp; [ ] bewusstlos &nbsp;&nbsp; [ ] tot &nbsp;&nbsp; [ ] an Cover / Prone &nbsp;&nbsp; [ ] Lieutenant verraten", txt),
    Spacer(1,6*mm),
    Paragraph("Probe A5, zwei Karten Vorder-/Rückseite. Quelle: Spielkarte (A5) in CHARAKTERBUCH.md. Druck: A5, Duplex über lange Kante, Karte 1/2 = Seiten 1–2, Karte 2/2 = Seiten 3–4.", klein)]

doc = BaseDocTemplate(str(OUT), pagesize=A5, leftMargin=8*mm, rightMargin=8*mm,
                      topMargin=8*mm, bottomMargin=8*mm,
                      title="Mara Voss Spielkarten A5 Probe", author="unclesrouge")
frame = Frame(8*mm, 8*mm, W-16*mm, H-16*mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
def rand(canvas, d):
    canvas.saveState(); canvas.setStrokeColor(LINIE); canvas.setLineWidth(0.7)
    canvas.rect(4*mm, 4*mm, W-8*mm, H-8*mm); canvas.restoreState()
doc.addPageTemplates([PageTemplate(id="a5", frames=[frame], onPage=rand)])
doc.build(story)
print(OUT)
