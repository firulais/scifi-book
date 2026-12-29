#!/usr/bin/env python3
"""Erzeugt eigene SVG-Karten, Marker und Zustandsblatt für das Missionsbuch.
Keine offiziellen Karten, Logos oder Artworks. Aufruf: python3 tools/erzeuge_svg.py
"""
from pathlib import Path
import html
BASE = Path(__file__).resolve().parent.parent
SVG = BASE / "svg"; SVG.mkdir(parents=True, exist_ok=True)
W,H=960,960
INK="#1a2332"; PAN="#2456a6"; SHA="#2e6b4f"; AUTO="#b5761b"; OBJ="#b03030"; CIV="#7a4fa3"; TER="#d8dde3"; GRID="#c9d2dc"

MISSIONS=[
 ("mission1-hafen.svg","Mission 1 — Der warme Container","Hafen Porto Azul",
  [("Container (warm)",430,420,140,90,OBJ),("Zollbüro · Rui",120,300,150,90,TER),("Kran 7",700,250,90,180,TER),("Lagerhalle",650,560,180,110,TER),("Kamera 4/5",360,250,90,50,TER),("Kaimauer / Wasser",0,760,960,55,"#bcd6e8")],
  [("P1 Konsole",500,405,OBJ),("P2 Silk-Behälter",500,525,OBJ),("S1 Zollplombe",195,275,AUTO),("S2 Kamera",405,235,PAN),("Yara + Noa (CivEvac)",650,445,CIV),("Rui (Auto-Player)",195,405,AUTO),("Shas-Beobachter",790,180,SHA)]),
 ("mission2-klinik.svg","Mission 2 — Die Klinik ohne Namen","Klinik ohne Namen",
  [("Empfang",380,650,200,90,TER),("Wartezimmer",120,480,200,130,TER),("Behandlungsräume",640,480,200,130,TER),("Büro Haddad · Tresor",380,300,200,110,OBJ),("Kühlraum Silk",650,250,170,100,"#bcd6e8"),("Hinterausgang",430,120,100,60,TER)],
  [("P1 Ledger/Tresor",480,285,OBJ),("P2 Behandlungsdaten",740,465,OBJ),("S1 Dienstplan",220,465,PAN),("S2 Silk-Charge",735,235,AUTO),("Haddad (Zivilist)",480,425,CIV),("Mei-Lin (Auto-Player)",850,650,AUTO),("Name im Ledger",565,355,SHA)]),
 ("mission3-wegwerfagenten.svg","Mission 3 — Wegwerfagenten","Hafen / Infrastruktur",
  [("Kran 7",400,180,160,220,OBJ),("Zollhof",100,520,190,120,TER),("Energieknoten",680,520,170,110,OBJ),("Wasserknoten",680,250,170,100,OBJ),("Arbeiterbereich",340,620,280,100,TER),("Tor 3",430,800,100,50,TER)],
  [("R1 Kransteuerung",480,165,OBJ),("R2 Energie",765,505,OBJ),("R3 Wasser",765,235,OBJ),("S1 Beweise Zoll",195,505,PAN),("Rui + Familie (CivEvac)",195,655,CIV),("Claire (Auto-Player)",850,760,AUTO),("Sabotagegerät",565,300,SHA)]),
 ("mission4-samen.svg","Mission 4 — Samen","Dschungelrand / toter Briefkasten",
  [("Dschungel",0,80,960,240,"#cfe3d2"),("Lichtung",330,380,300,220,"#eef3e6"),("Ruine / Regenrinne",120,560,190,120,TER),("Weg nach Porto Azul",430,760,100,200,"#e8ddc8"),("Beobachtungspunkt",720,540,150,100,TER)],
  [("P1 Toter Briefkasten",480,465,OBJ),("P2 Name (Designated)",610,540,OBJ),("S1 Spur sichern",350,540,PAN),("S2 Samenbehälter",795,525,SHA),("Träger des Namens",610,600,CIV),("Mei-Lin/ALEPH (Auto)",150,720,AUTO),("Ithils Regenphiole",480,390,SHA)]),
 ("mission5-silk-anlage.svg","Mission 5 — Was rettet und tötet","Silk-Anlage",
  [("Raffinerie",90,300,230,220,OBJ),("Kühlung",380,300,200,220,"#bcd6e8"),("Datenkern / Auktion",650,300,220,220,OBJ),("Energie",380,600,200,110,TER),("Klinikleitung",90,600,230,110,TER),("Ausgang Dschungel",700,90,170,70,"#cfe3d2")],
  [("P1 Silk-Charge retten",480,285,OBJ),("P2 Datenkern stoppen",760,285,OBJ),("S1 Auktionsliste",760,535,PAN),("S2 Kühlung stabil",480,535,AUTO),("Noa/Tomas-Charge (CASEVAC)",480,390,CIV),("Claire + Haddad (Auto)",205,585,AUTO),("Name der Zelle",840,390,SHA)]),
]

def esc(s): return html.escape(str(s))
def map_svg(fname,title,sub,rects,points):
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="960" viewBox="0 0 960 960">',
         f'<rect x="0" y="0" width="960" height="960" fill="#f7f8f5"/>']
    for i in range(0,961,80):
        out.append(f'<line x1="{i}" y1="0" x2="{i}" y2="960" stroke="{GRID}" stroke-width="1"/>')
        out.append(f'<line x1="0" y1="{i}" x2="960" y2="{i}" stroke="{GRID}" stroke-width="1"/>')
    out.append(f'<rect x="0" y="720" width="960" height="240" fill="#dbe7f5"/>')
    out.append(f'<rect x="0" y="0" width="960" height="240" fill="#d9eadf"/>')
    out.append(f'<text x="480" y="42" text-anchor="middle" font-family="sans-serif" font-size="30" font-weight="bold" fill="{INK}">{esc(title)}</text>')
    out.append(f'<text x="480" y="72" text-anchor="middle" font-family="sans-serif" font-size="19" fill="{INK}">{esc(sub)} · Spielfeld 48 × 48 Zoll · Raster 4 Zoll</text>')
    out.append(f'<text x="480" y="112" text-anchor="middle" font-family="sans-serif" font-size="21" font-weight="bold" fill="{SHA}">Aufstellungszone Shasvastii (12 Zoll)</text>')
    out.append(f'<text x="480" y="925" text-anchor="middle" font-family="sans-serif" font-size="21" font-weight="bold" fill="{PAN}">Aufstellungszone PanOceania (12 Zoll)</text>')
    for label,x,y,w,h,fill in rects:
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
        out.append(f'<text x="{x+w/2}" y="{y+h/2+6}" text-anchor="middle" font-family="sans-serif" font-size="18" fill="{INK}">{esc(label)}</text>')
    for label,x,y,color in points:
        out.append(f'<circle cx="{x}" cy="{y}" r="17" fill="{color}" stroke="#ffffff" stroke-width="4"/>')
        out.append(f'<text x="{x}" y="{y-26}" text-anchor="middle" font-family="sans-serif" font-size="17" font-weight="bold" fill="{INK}">{esc(label)}</text>')
    out.append(f'<text x="480" y="955" text-anchor="middle" font-family="sans-serif" font-size="13" fill="{INK}">Eigene Skizze · unclesrouge · inoffizieller Fan-Artikel</text>')
    out.append('</svg>')
    (SVG/fname).write_text("\n".join(out),encoding="utf-8")

for m in MISSIONS: map_svg(*m)

# Markerblatt
markers=[("ALARM 0",PAN),("ALARM 1",AUTO),("ALARM 2",OBJ),("ALARM 3","#6b1111"),
("CivEvac",CIV),("CASEVAC",CIV),("Designated",OBJ),("Classified",INK),
("Auto-Player",AUTO),("Information",PAN),("Schuld",INK),("Beziehung","#a33a6b"),
("Resilience",SHA),("Silk","#7fb3d5"),("Ledger",AUTO),("Samen",SHA),
("Ruf +",PAN),("Ruf −",OBJ),("Zeit",INK),("Gedenken",CIV)]
out=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="720" viewBox="0 0 960 720">',
'<rect x="0" y="0" width="960" height="720" fill="#ffffff"/>',
f'<text x="480" y="48" text-anchor="middle" font-family="sans-serif" font-size="30" font-weight="bold" fill="{INK}">Marker — ausschneiden oder als Token ersetzen</text>']
for i,(label,color) in enumerate(markers):
    x=70+(i%5)*175; y=105+(i//5)*145
    out.append(f'<circle cx="{x+65}" cy="{y+45}" r="52" fill="{color}" stroke="{INK}" stroke-width="2"/>')
    out.append(f'<text x="{x+65}" y="{y+52}" text-anchor="middle" font-family="sans-serif" font-size="17" font-weight="bold" fill="#ffffff">{esc(label)}</text>')
out.append(f'<text x="480" y="700" text-anchor="middle" font-family="sans-serif" font-size="14" fill="{INK}">Eigene Marker · unclesrouge · inoffizieller Fan-Artikel</text></svg>')
(SVG/"marker.svg").write_text("\n".join(out),encoding="utf-8")

# Zustandsblatt
rows=["Alarmstufe 0–3","Zeit / Runde","Zielpunkte PanO","Zielpunkte Shasvastii","Classified erfüllt","Ruf PanO / Shasvastii","Ruf O-12 / Nomads / Haqqislam / Yu Jing","Informationen","Schulden / Verrat","Beziehungen","Psychische Belastung","Andenken / Gedenkliste"]
out=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="1280" viewBox="0 0 960 1280">',
'<rect x="0" y="0" width="960" height="1280" fill="#ffffff"/>',
f'<text x="480" y="65" text-anchor="middle" font-family="sans-serif" font-size="34" font-weight="bold" fill="{INK}">Zustandsblatt — Der warme Container</text>',
f'<text x="480" y="102" text-anchor="middle" font-family="sans-serif" font-size="19" fill="{INK}">Mission: __________   Datum: __________   Spieler: ____________________</text>']
y=150
for r in rows:
    out.append(f'<rect x="70" y="{y}" width="820" height="62" fill="#f2f4f6" stroke="{INK}" stroke-width="1.5"/>')
    out.append(f'<text x="92" y="{y+39}" font-family="sans-serif" font-size="21" fill="{INK}">{esc(r)}</text>')
    out.append(f'<line x1="520" y1="{y+45}" x2="865" y2="{y+45}" stroke="{INK}" stroke-width="1"/>')
    y+=76
out.append(f'<text x="480" y="{y+35}" text-anchor="middle" font-family="sans-serif" font-size="17" fill="{INK}">W20 nur Missionslage · Gespräche/Informationen/Figuren: +3 auf WIP (W20 ≤ WIP) · kein Tod ohne Namen</text>')
out.append(f'<text x="480" y="{y+68}" text-anchor="middle" font-family="sans-serif" font-size="14" fill="{INK}">unclesrouge · gratis · inoffizieller Fan-Artikel</text></svg>')
(SVG/"zustandsblatt.svg").write_text("\n".join(out),encoding="utf-8")
print(f"{len(list(SVG.glob('*.svg')))} SVG erzeugt in {SVG}")
