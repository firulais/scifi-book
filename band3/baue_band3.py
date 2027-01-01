#!/usr/bin/env python3
"""PDFs Band 3 Two Lieutenants + Charakterbuch neu. US Letter zweispaltig 11pt."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import baue_drei_buecher as B
from lesezeit import lesezeiten, lesezeit_text
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"tools/army"))
from listen_design import listen_pdf_flow, sheets_pdf_anhang
from reportlab.platypus import NextPageTemplate, PageBreak, Paragraph

ROOT = B.ROOT
AKTE = {1:"Die Liste",2:"Mario",3:"Zwei Befehle",4:"Der Sin-Eater wartet",5:"293 Punkte"}
JSA = "#C2410C"  # Nomads/Corregidor Orange

def bildunterschriften():
    text=(ROOT/"band3/BILDUNTERSCHRIFTEN.md").read_text(encoding="utf-8")
    caps={int(n):c.strip() for n,c in re.findall(r"^- Abschnitt (\d+) — (.+)$",text,re.M)}
    assert sorted(caps)==list(range(1,281)), len(caps)
    return caps

def build_roman3():
    caps=bildunterschriften()
    out = ROOT/"band3/Two-Lieutenants-Band3.pdf"
    doc = B.make_doc(out, "Two Lieutenants", "Band 3", JSA)
    fl=[B.img_flow(ROOT/"bilder/titel/titel-two-lieutenants.webp",82,"Titelbild Two Lieutenants · Mara Voss zwischen Lucia Ferrer und Tobias Rehn in der Messe der La Vuelta, die Liste auf dem Tisch.",max_h_mm=105)]
    fl.append(B.heading("TWO LIEUTENANTS",JSA,26,before=6))
    fl.append(Paragraph(B.inline("Band 3 der Infinity-Fan-Reihe · Autor: unclesrouge · Gratis, inoffizieller Fan-Artikel."),B.body))
    fl.append(Paragraph(B.inline("Zu jedem der 280 Abschnitte gehört ein Stimmungsbild."),B.body))
    for a in range(1,6):
        text=(ROOT/f"band3/manuskript/akt{a}.md").read_text(encoding="utf-8")
        fl.append(PageBreak())
        kopf, *teile = re.split(r"^## (\d+)\s*$",text,flags=re.M)
        fl+=B.md_flow(kopf,JSA)
        fl.append(Paragraph(lesezeit_text(lesezeiten(ROOT/"band3/manuskript")[a])+".",B.body))
        for i in range(0,len(teile),2):
            num=int(teile[i])
            fl+=B.md_flow(f"## {num}\n{teile[i+1]}",JSA)
            fl.append(B.img_flow(ROOT/f"bilder/abschnitte-band3/abschnitt-{num:03d}.webp",
                                 B.COL_W/B.mm,caps[num],max_h_mm=62))
        fl+=B.spielstand_flow(a,JSA)
    doc.build(fl); return out

def build_missions3():
    text=(ROOT/"missionsbuch-band3/MISSIONSBUCH-BAND3.md").read_text(encoding="utf-8")
    out=ROOT/"missionsbuch-band3/Two-Lieutenants-Missionsbuch.pdf"
    from reportlab.platypus import Frame, PageTemplate
    def extra(deco):
        return [PageTemplate(id="full",frames=[Frame(B.MARGIN,B.BOTTOM,B.CONTENT_W,B.FRAME_H,id="full")],onPage=deco)]
    doc=B.make_doc(out,"Missionsbuch","Two Lieutenants",JSA,extra)
    parts=re.split(r"\n(?=# Mission \d|# Anhang)",text)
    svgs={1:"mission1-liste.svg",2:"mission2-mario.svg",3:"mission3-zwei-befehle.svg",4:"mission4-sin-eater.svg",5:"mission5-293-punkte.svg"}
    fl=[B.img_flow(ROOT/"bilder/titel/titel-two-lieutenants-missionen.webp",82,"Titelbild Missionsbuch Two Lieutenants · Mara, Denis, Lina und das Nomads-Team im Korridor der La Vuelta.",max_h_mm=105)]
    fl+=B.md_flow(parts[0],JSA)
    for part in parts[1:]:
        m=re.match(r"# Mission (\d)",part)
        fl.append(NextPageTemplate("two"));fl.append(PageBreak())
        if m: fl.append(B.img_flow(ROOT/f"docs/assets/img/mission-band3-{m.group(1)}.webp",82,f"Stimmungsbild Mission {m.group(1)}: beide Teams am Schauplatz.",max_h_mm=105))
        fl+=B.md_flow(part,JSA)
        if m:
            fl+=listen_pdf_flow(3,int(m.group(1)),B,JSA)
            svg=svgs[int(m.group(1))]
            fl.append(NextPageTemplate("full"));fl.append(PageBreak())
            fl.append(B.heading(f"KARTE — MISSION {m.group(1)}: {AKTE[int(m.group(1))].upper()}",JSA,16,before=0))
            fl.append(B.svg_drawing(ROOT/"missionsbuch-band3/svg"/svg,B.CONTENT_W))
            fl.append(Paragraph(B.inline(f"Karte zu Mission {m.group(1)} auf der La Vuelta: Aufstellungszonen, Ziele und Wege beider Teams."),B.cap))
            fl.append(NextPageTemplate("two"))
        else:
            for svg in ("marker.svg","zustandsblatt.svg"):
                fl.append(NextPageTemplate("full"));fl.append(PageBreak())
                fl.append(B.heading("MARKER" if svg=="marker.svg" else "ZUSTANDSBLATT",JSA,16,before=0))
                fl.append(B.svg_drawing(ROOT/"missionsbuch-band3/svg"/svg,B.CONTENT_W))
                fl.append(NextPageTemplate("two"))
    fl+=sheets_pdf_anhang(3,B,JSA)
    doc.build(fl);return out

if __name__=="__main__":
    print("Roman3:",build_roman3())
    print("Missionen3:",build_missions3())
    print("Charakterbuch:",B.build_characters({}))
