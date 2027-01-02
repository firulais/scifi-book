#!/usr/bin/env python3
"""PDFs Band 2 Paper Flag + Charakterbuch neu. US Letter zweispaltig 11pt."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import baue_drei_buecher as B
from lesezeit import lesezeiten, lesezeit_text
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"tools/army"))
from listen_design import listen_pdf_flow, sheets_pdf_anhang
from reportlab.platypus import NextPageTemplate, PageBreak, Paragraph

ROOT = B.ROOT
AKTE = {1:"Die Flagge aus Papier",2:"Gäste des Kaisers",3:"Die alten Narben",4:"Sandtrap",5:"Was ein Name kostet"}
JSA = "#B91C1C"

def bildunterschriften():
    text=(ROOT/"band2/BILDUNTERSCHRIFTEN.md").read_text(encoding="utf-8")
    caps={int(n):c.strip() for n,c in re.findall(r"^- Abschnitt (\d+) — (.+)$",text,re.M)}
    assert sorted(caps)==list(range(1,281)), len(caps)
    return caps

def build_roman2():
    caps=bildunterschriften()
    out = ROOT/"band2/Paper-Flag-Band2.pdf"
    doc = B.make_doc(out, "Paper Flag", "Band 2", JSA)
    fl=[B.img_flow(ROOT/"bilder/titel/titel-paper-flag.webp",82,"Titelbild Paper Flag · Mara Voss und Akari Shimada in der Wüste von Shinju, eine Flagge aus Papier zwischen ihnen.",max_h_mm=105)]
    fl.append(B.heading("PAPER FLAG",JSA,26,before=6))
    fl.append(Paragraph(B.inline("Band 2 der Infinity-Fan-Reihe · Autor: unclesrouge · Gratis, inoffizieller Fan-Artikel."),B.body))
    fl.append(Paragraph(B.inline("Zu jedem der 280 Abschnitte gehört ein Stimmungsbild."),B.body))
    for a in range(1,6):
        text=(ROOT/f"band2/manuskript/akt{a}.md").read_text(encoding="utf-8")
        fl.append(PageBreak())
        kopf, *teile = re.split(r"^## (\d+)\s*$",text,flags=re.M)
        fl+=B.md_flow(kopf,JSA)
        fl.append(Paragraph(lesezeit_text(lesezeiten(ROOT/"band2/manuskript")[a])+".",B.body))
        for i in range(0,len(teile),2):
            num=int(teile[i])
            fl+=B.md_flow(f"## {num}\n{teile[i+1]}",JSA)
            fl.append(B.img_flow(ROOT/f"bilder/abschnitte-band2/abschnitt-{num:03d}.webp",
                                 B.COL_W/B.mm,caps[num],max_h_mm=62))
        fl+=B.spielstand_flow(a,JSA)
    doc.build(fl); return out

def build_missions2():
    text=(ROOT/"missionsbuch-band2/MISSIONSBUCH-BAND2.md").read_text(encoding="utf-8")
    out=ROOT/"missionsbuch-band2/Paper-Flag-Missionsbuch.pdf"
    from reportlab.platypus import Frame, PageTemplate
    def extra(deco):
        return [PageTemplate(id="full",frames=[Frame(B.MARGIN,B.BOTTOM,B.CONTENT_W,B.FRAME_H,id="full")],onPage=deco)]
    doc=B.make_doc(out,"Missionsbuch","Paper Flag",JSA,extra)
    parts=re.split(r"\n(?=# Mission \d|# Anhang)",text)
    svgs={1:"mission1-konvoi.svg",2:"mission2-zeremonie.svg",3:"mission3-veteranenlager.svg",4:"mission4-sandtrap.svg",5:"mission5-namensliste.svg"}
    fl=[B.img_flow(ROOT/"bilder/titel/titel-paper-flag-missionen.webp",82,"Titelbild Missionsbuch Paper Flag · Shindenbutai und Kestrel gemeinsam am Konvoi auf Shinju.",max_h_mm=105)]
    fl+=B.md_flow(parts[0],JSA)
    for part in parts[1:]:
        m=re.match(r"# Mission (\d)",part)
        fl.append(NextPageTemplate("two"));fl.append(PageBreak())
        if m: fl.append(B.img_flow(ROOT/f"docs/assets/img/mission-band2-{m.group(1)}.webp",82,f"Stimmungsbild Mission {m.group(1)}: beide Teams am Schauplatz.",max_h_mm=105))
        fl+=B.md_flow(part,JSA)
        if m:
            fl+=listen_pdf_flow(2,int(m.group(1)),B,JSA)
            svg=svgs[int(m.group(1))]
            fl.append(NextPageTemplate("full"));fl.append(PageBreak())
            fl.append(B.heading(f"KARTE — MISSION {m.group(1)}: {AKTE[int(m.group(1))].upper()}",JSA,16,before=0))
            fl.append(B.svg_drawing(ROOT/"missionsbuch-band2/svg"/svg,B.CONTENT_W))
            fl.append(Paragraph(B.inline(f"Karte zu Mission {m.group(1)} auf Shinju: Aufstellungszonen, Ziele und Wege beider Teams."),B.cap))
            fl.append(NextPageTemplate("two"))
        else:
            for svg in ("marker.svg","zustandsblatt.svg"):
                fl.append(NextPageTemplate("full"));fl.append(PageBreak())
                fl.append(B.heading("MARKER" if svg=="marker.svg" else "ZUSTANDSBLATT",JSA,16,before=0))
                fl.append(B.svg_drawing(ROOT/"missionsbuch-band2/svg"/svg,B.CONTENT_W))
                fl.append(NextPageTemplate("two"))
    fl+=sheets_pdf_anhang(2,B,JSA)
    doc.build(fl);return out

if __name__=="__main__":
    print("Roman2:",build_roman2())
    print("Missionen2:",build_missions2())
    print("Charakterbuch:",B.build_characters({}))
