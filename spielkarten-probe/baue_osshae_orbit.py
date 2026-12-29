#!/usr/bin/env python3
"""Proben Osshae (Noctifer) + Orbit (Clipper): HTML + PDF A5 wie Mara.
Werte aus lokalen Army-Daten, Listenoptionen Band1 M2 Shasvastii 300 / M3 PanO 150.
Aufruf: band1/tools/.venv/bin/python spielkarten-probe/baue_osshae_orbit.py"""
from pathlib import Path
import re
from PIL import Image as PILImage
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A5
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, Image as RLImage, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parent
BILDER = ROOT / "bilder"; CACHE = ROOT / "pdf-cache"; CACHE.mkdir(exist_ok=True)
W, H = A5
# Icon-Zeichner aus Mara-Skript übernehmen (gleiches zentrales Set)
src = (ROOT / "baue_mara_pdf.py").read_text()
exec(src[src.index("ICON_FARBEN"):src.index("def S(")])

def jpg(name, maxpx=600):
    dst = CACHE / (Path(name).stem + ".jpg")
    im = PILImage.open(BILDER / name).convert("RGB"); im.thumbnail((maxpx, maxpx))
    im.save(dst, quality=82); return str(dst)

FIG = {
 "osshae": dict(name="Osshae", sub="Shasvastii · Noctifer · Tarnung", ausweis="osshae-ausweis.webp",
  farbe="#9db3a4", dunkel="#24303a", hell="#f4f2ec", mittel="#5f7d68",
  satz="Unsichtbar warten, einmal sicher schießen, wieder verschwinden.",
  staerke="Tarnung + ein verheerender Schuss", schwaeche="Nur 1 Würfel mit Missile Launcher",
  preis="Licht schmerzt, Schlaf fehlt", kosten=("30","1,5","LI"), kosten_label="leichte Infanterie",
  profil=[("MOV","10-10","Bewegen: 1. Aktion bis 10 cm, 2. Aktion noch einmal 10 cm"),
   ("CC","15","Nahkampf: W20 ≤ 15 trifft im direkten Kontakt — stark"),
   ("BS","12","Schießen: W20 ≤ 12 trifft, Modifikatoren dazu"),
   ("PH","10","Ausweichen, Klettern, Springen: W20 ≤ 10"),
   ("WIP","13","Entdecken und Spezialisten-Würfe: W20 ≤ 13 — gut"),
   ("ARM","1","Rüstung: +1 auf Rettungswurf gegen normale Treffer"),
   ("BTS","3","Schutz gegen Spezialmunition/Hacken: +3 auf Rettung"),
   ("VITA","1","Eine Wunde, dann bewusstlos (Dogged: darf noch handeln)"),
   ("S","2","Größe/Silhouette für Sicht und Deckung")],
  fuss="Hidden Deployment + Camouflage: startet als Marker / gar nicht auf dem Tisch · Befehl regulär · Spezialist nein",
  flow="MARKER → Befehl ausgeben → 1. Aktion (getarnt) → Feind reagiert? → 2. Aktion → Schuss verrät dich!",
  aktionen=[("bewegen","BEWEGEN (GETARNT) <font size=6.5 color=\"#98a0a7\">MOVE (CAMOUFLAGED)</font>","Als Marker bewegen. Feind sieht nur: da ist etwas."),
   ("schiessen","SCHIESSEN AUS TARNUNG <font size=6.5 color=\"#98a0a7\">SURPRISE ATTACK</font>","Überraschungsangriff: Feind reagiert schlechter. Danach bist du sichtbar!"),
   ("entdecken","ENTDECKEN <font size=6.5 color=\"#98a0a7\">DISCOVER</font>","Getarnte Feinde aufspüren. WIP 13, X Visor hilft auf Entfernung."),
   ("nahkampf","NAHKAMPF <font size=6.5 color=\"#98a0a7\">CC ATTACK</font>","CC 15, nur Kontakt — stark, aber verrät Tarnung."),
   ("ausweichen","AUSWEICHEN <font size=6.5 color=\"#98a0a7\">DODGE</font>","PH 10. Prone nur mit der Bewegung, halbe Weite; Cover nur an Gelände."),
   ("nichts","WARTEN / NICHTS TUN <font size=6.5 color=\"#98a0a7\">IDLE / WAIT</font>","Oft die beste Aktion: Marker bleibt, Feind weiß nichts.")],
  extra=("klettern","LANGE AKTION: KLETTERN / SPRINGEN <font size=6.5 color=\"#98a0a7\">CLIMB / JUMP</font>","Beides lang, ganzer Befehl, PH 10. Empfohlen: getarnt bewegen + Schuss aus Tarnung (nur einmal schießen pro Befehl) · Warten."),
  warn="Warnung: Erster Schuss verrät Osshae. Missile Launcher hat nur B 1 — ein Fehlschuss, und er steht offen.",
  waffen=[("waffe-missile-launcher.webp","Missile Launcher — der eine Schuss",
    "<b>PS 6</b> · <b>B 1 Würfel</b> (ARO 1) · Munition AP+Exp · Rettung ARM/2 ×3<br/>Anti-materiel: kann auch Ziele/Objekte zerstören",
    ["−3","0","0","+3","+3","−3","−3"]),
   ("waffe-assault-pistol.webp","Assault Pistol — wenn Feind dicht dran ist",
    "<b>PS 7</b> · <b>B 4 Würfel</b> (ARO 1) · Munition N · Rettung ARM×1",
    ["+3","0","−6","—","—","—","—"]),
   ("waffe-nahkampf.webp","Nahkampfwaffe (CC) — nur direkter Kontakt, CC 15",
    "<b>PS 8</b> · <b>B 1 Würfel</b> · Munition N · Rettung ARM×1<br/>Keine Reichweite: nur wenn Bases sich berühren.", None)],
  ausr=[("Tarnung: Camouflage + Hidden Deployment + Mimetism","Startet versteckt oder als Marker. Feind muss erst entdecken (WIP), Schüsse auf ihn sind erschwert."),
   ("X Visor + Stealth","X Visor hilft bei Schüssen auf Entfernung, Stealth: Feinde reagieren schlechter auf seine Bewegung."),
   ("Dogged + Courage","Fällt er, darf er noch handeln statt sofort auszufallen; bleibt auch unter Feuer stehen.")],
  aro=[("nichts","NICHTS TUN — OFT RICHTIG <font size=6.5 color=\"#98a0a7\">IDLE</font>","Als Marker nicht reagieren: Tarnung bleibt, Feind erfährt nichts."),
   ("zurueckschiessen","ZURÜCKSCHIESSEN <font size=6.5 color=\"#98a0a7\">BS ATTACK (ARO)</font>","Verrät die Position. Nur wenn der Schuss sich lohnt."),
   ("ausweichen","AUSWEICHEN <font size=6.5 color=\"#98a0a7\">DODGE</font>","Wenn entdeckt und offen. PH 10."),
   ("nahkampf","NAHKAMPF <font size=6.5 color=\"#98a0a7\">CC ATTACK</font>","CC 15, nur Kontakt."),
   ("entdecken","ENTDECKEN <font size=6.5 color=\"#98a0a7\">DISCOVER</font>","WIP 13."),
   ("reset","RESET <font size=6.5 color=\"#98a0a7\">RESET</font>","WIP 13, gegen Hacking-/Comms-Angriffe.")],
  tisch="Versteckt warten, wichtiges Ziel mit einem Schuss nehmen, verschwinden.",
  merk="„Geduld ist auch eine Waffe.“",
  checks=["Marker / getarnt","enttarnt","verletzt","bewusstlos","tot"]),
 "orbit": dict(name="Orbit", sub="PanOceania · 'Clipper' Dronbot · Drohne", ausweis="orbit-ausweis.webp",
  farbe="#cbb28a", dunkel="#24303a", hell="#f4f2ec", mittel="#a67c3d",
  satz="Schwere Plattform in Stellung bringen, weit schießen, Crew decken.",
  staerke="Missile Launcher auf große Entfernung", schwaeche="ARM 0 und groß (S 3): leicht zu treffen",
  preis="Alte Maschine, teure Ersatzteile", kosten=("19","1,5","REM"), kosten_label="Remote / Drohne",
  profil=[("MOV","15-10","Bewegen: 1. Aktion bis 15 cm (schnell!), 2. Aktion 10 cm"),
   ("CC","13","Nahkampf: W20 ≤ 13 trifft im direkten Kontakt"),
   ("BS","12","Schießen: W20 ≤ 12 trifft, Modifikatoren dazu"),
   ("PH","10","Ausweichen: W20 ≤ 10 (Klettern geht als Drohne nicht überall)"),
   ("WIP","13","Entdecken und Spezialisten-Würfe: W20 ≤ 13 — gute Sensoren"),
   ("ARM","0","Keine Rüstung: kein Bonus auf Rettung — Deckung ist Pflicht"),
   ("BTS","3","Schutz gegen Spezialmunition/Hacken: +3 auf Rettung"),
   ("VITA","STR 1","Struktur statt Wunden: 1 Treffer, dann abgeschaltet — reparierbar"),
   ("S","3","Groß: leichter zu sehen, braucht großes Cover-Gelände")],
  fuss="Remote Presence: Maschine, kein Mensch · Befehl regulär · Spezialist nein · FTO-Variante der Liste",
  flow="AKTIVIEREN → Befehl ausgeben → 1. Aktion → Feind sieht dich? Er reagiert (ARO) → 2. Aktion",
  aktionen=[("bewegen","BEWEGEN <font size=6.5 color=\"#98a0a7\">MOVE</font>","Schnell in Stellung: 15 cm erste Aktion. Großes Cover-Gelände suchen (S 3)."),
   ("schiessen","SCHIESSEN <font size=6.5 color=\"#98a0a7\">BS ATTACK</font>","Missile Launcher, am besten weit weg vom Ziel. Waffen Karte 2/2."),
   ("entdecken","ENTDECKEN <font size=6.5 color=\"#98a0a7\">DISCOVER</font>","Sensoren: getarnte Feinde aufspüren. WIP 13."),
   ("nahkampf","NAHKAMPF <font size=6.5 color=\"#98a0a7\">CC ATTACK</font>","CC 13, PARA-Waffe, nur Kontakt."),
   ("ausweichen","AUSWEICHEN <font size=6.5 color=\"#98a0a7\">DODGE</font>","PH 10. Cover nur an großem, teilweise verdeckendem Gelände (S 3)."),
   ("nichts","STELLUNG HALTEN <font size=6.5 color=\"#98a0a7\">IDLE</font>","Warten und ARO bereithalten: Feind muss in dein Feuer.")],
  extra=("empfohlen","EMPFOHLEN <font size=6.5 color=\"#98a0a7\">RECOMMENDED</font>","Bewegen + Schießen (nur einmal pro Befehl) · Entdecken + Schießen. Lange Aktion: keine auf dieser Karte (Klettern/Springen wären lang)."),
  warn="Warnung: ARM 0, S 3, STR 1 — ein guter Treffer schaltet Orbit ab. Niemals offen stehen lassen.",
  waffen=[("waffe-missile-launcher.webp","Missile Launcher — Hauptwaffe, weit schießen",
    "<b>PS 6</b> · <b>B 1 Würfel</b> (ARO 1) · Munition AP+Exp · Rettung ARM/2 ×3<br/>Anti-materiel: kann auch Ziele/Objekte zerstören",
    ["−3","0","0","+3","+3","−3","−3"]),
   ("waffe-nahkampf.webp","PARA CC Weapon — nur direkter Kontakt, CC 13",
    "<b>PS —</b> · <b>B 1 Würfel</b> · PARA: Rettung PH−6, sonst bewegungsunfähig (IMM-A)<br/>Nicht tödlich: Feind wird festgehalten, nicht getötet.", None)],
  ausr=[("Remote Presence — Maschine statt Mensch","Wird nicht geheilt, sondern repariert (Ingenieur). Bewusstlos heißt abgeschaltet, nicht tot."),
   ("Crew: Sofia, Dario, Aiko","Operatorin, Mechaniker, Fernmelderin führen und warten Orbit. Hacker können Drohnen unterstützen (Assisted Fire u. a.)."),
   ("Spezialist: nein","Kein „Ziel öffnen“. Dafür Feuerunterstützung für Denis und Lina.")],
  aro=[("zurueckschiessen","ZURÜCKSCHIESSEN <font size=6.5 color=\"#98a0a7\">BS ATTACK (ARO)</font>","Missile Launcher B 1: ein Würfel, aber PS 6 tut weh."),
   ("ausweichen","AUSWEICHEN <font size=6.5 color=\"#98a0a7\">DODGE</font>","Wenn offen oder Feind zu nah. PH 10."),
   ("nichts","NICHTS TUN <font size=6.5 color=\"#98a0a7\">IDLE</font>","Wenn Reagieren die Stellung verraten oder schlechter stellen würde."),
   ("nahkampf","NAHKAMPF <font size=6.5 color=\"#98a0a7\">CC ATTACK</font>","CC 13, PARA, nur Kontakt."),
   ("entdecken","ENTDECKEN <font size=6.5 color=\"#98a0a7\">DISCOVER</font>","WIP 13, Sensoren."),
   ("reset","RESET <font size=6.5 color=\"#98a0a7\">RESET</font>","WIP 13, gegen Hacking-/Comms-Angriffe — für Drohne wichtig.")],
  tisch="Stellung beziehen, Fernkampf sperren, Crew decken, rechtzeitig wegrollen.",
  merk="„Ein alter Wachhund aus Stahl.“",
  checks=["beschädigt","abgeschaltet","zerstört","an Cover","repariert"]),
}

def S(name, **kw):
    base = dict(fontName="Helvetica", fontSize=9, leading=11.5, textColor=HexColor("#24303a"))
    base.update(kw); return ParagraphStyle(name, **base)

def baue_pdf(key, f):
    farbe, dunkel, hell = HexColor(f["farbe"]), HexColor(f["dunkel"]), HexColor(f["hell"])
    ROT = HexColor("#96504a"); GRAU = HexColor("#6b757e")
    titel = S("titel", fontName="Helvetica-Bold", fontSize=24, leading=26)
    sub = S("sub", fontName="Helvetica-Bold", fontSize=9.5, textColor=HexColor(f["mittel"]))
    h2 = S("h2", fontName="Helvetica-Bold", fontSize=12, leading=14, textColor=dunkel, spaceBefore=7, spaceAfter=3)
    txt = S("txt"); klein = S("klein", fontSize=7.8, leading=10, textColor=GRAU)
    knopf_t = S("kt", fontName="Helvetica-Bold", fontSize=10, leading=12, textColor=HexColor("#24303a"))
    knopf_s = S("ks", fontSize=8, leading=10, textColor=HexColor("#5d6872"))
    zelle = S("z", fontSize=8.2, leading=10)
    zelle_b = S("zb", fontName="Helvetica-Bold", fontSize=10, leading=12, alignment=TA_CENTER)
    kopf_s = S("kopf", fontName="Helvetica-Bold", fontSize=8.5, textColor=HexColor("#24303a"))
    def kopf(karte, seite):
        t = Table([[Paragraph(f"{f['name']} · {f['sub']}", kopf_s),
                    Paragraph(f"KARTE {karte} · {seite}", kopf_s)]], colWidths=[88*mm, 44*mm])
        t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),HexColor("#f7f5f0")),("BOX",(0,0),(-1,-1),0.8,farbe),
            ("INNERGRID",(0,0),(-1,-1),0.4,farbe),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
            ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
            ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),("ALIGN",(1,0),(1,0),"RIGHT")]))
        return t
    def band(werte):
        farben = {"+3":HexColor("#dfeadb"),"0":HexColor("#dde8ec"),"−3":HexColor("#f2e7c8"),
                  "−6":HexColor("#f0d9d2"),"—":HexColor("#eceae5")}
        dist = ["≤20","≤40","≤60","≤80","≤100","≤120","≤240"]
        bs = S("band", fontName="Helvetica-Bold", fontSize=8.5, leading=10, alignment=TA_CENTER)
        t = Table([[Paragraph(f"<font size=6.5>{d} cm</font><br/>{v}", bs) for d, v in zip(dist, werte)]],
                  colWidths=[132*mm/7]*7)
        style = [("BOX",(0,0),(-1,-1),0.5,GRAU),("INNERGRID",(0,0),(-1,-1),0.4,white),
                 ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2),
                 ("LEFTPADDING",(0,0),(-1,-1),1),("RIGHTPADDING",(0,0),(-1,-1),1)]
        for i, v in enumerate(werte): style.append(("BACKGROUND",(i,0),(i,0),farben[v]))
        t.setStyle(TableStyle(style)); return t
    def knopf_grid(items, rot=False):
        cells = []
        for i in range(0, len(items), 2):
            row = []
            for icon, titel_, satz in items[i:i+2]:
                kz = Table([[RLImage(aktion_png(icon), width=8*mm, height=8*mm),
                             Paragraph(titel_, knopf_t)]], colWidths=[10*mm, 43*mm])
                kz.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"MIDDLE"),
                    ("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),1),
                    ("TOPPADDING",(0,0),(-1,-1),0),("BOTTOMPADDING",(0,0),(-1,-1),1)]))
                row.append([kz, Paragraph(satz, knopf_s)])
            while len(row) < 2: row.append("")
            cells.append(row)
        t = Table(cells, colWidths=[65*mm, 65*mm], spaceBefore=2)
        t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),HexColor("#fdfaf8") if rot else HexColor("#fdfcf9")),
            ("BOX",(0,0),(-1,-1),0.8,ROT if rot else farbe),("INNERGRID",(0,0),(-1,-1),0.5,HexColor("#e8e3d8")),
            ("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6),
            ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)]))
        return t
    story = [kopf("1/2","VORDERSEITE"), Spacer(1,4*mm)]
    kt = Table([[RLImage(jpg(f["ausweis"]), width=38*mm, height=38*mm),
        [Paragraph(f["sub"], sub), Paragraph(f["name"], titel),
         Paragraph(f"<b>In einem Satz:</b> {f['satz']}", txt), Spacer(1,2*mm),
         Paragraph(f"<b>Stärke:</b> {f['staerke']}<br/><b>Schwäche:</b> {f['schwaeche']}<br/><b>Preis:</b> {f['preis']}", txt)]]],
        colWidths=[42*mm, 90*mm])
    kt.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),2),("BOX",(0,0),(0,0),1.2,farbe)]))
    story += [kt, Paragraph(f"Echte Werte — {f['sub']}", h2)]
    ks = S("kosten", fontName="Helvetica-Bold", fontSize=10, leading=20, alignment=TA_CENTER)
    kosten = Table([[Paragraph(f"<b><font size=16>{f['kosten'][0]}</font></b><br/>Punkte", ks),
                     Paragraph(f"<b><font size=16>{f['kosten'][1]}</font></b><br/>SWC", ks),
                     Paragraph(f"<b><font size=16>{f['kosten'][2]}</font></b><br/>{f['kosten_label']}", ks)]],
                   colWidths=[44*mm]*3)
    kosten.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),hell),("BOX",(0,0),(-1,-1),0.8,farbe),
        ("INNERGRID",(0,0),(-1,-1),0.5,farbe),("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
    story += [kosten, Spacer(1,2*mm),
        Paragraph("<b>Fast immer: W20 ≤ Wert.</b> Modifikatoren verändern den Wert. Beispiel: BS 12, Ziel in Deckung −3, Reichweite +3 → trifft bei ≤ 12.", txt)]
    pt = Table([[RLImage(icon_png(a), width=7*mm, height=7*mm), Paragraph(f"<b>{a}</b>", zelle),
                 Paragraph(f"<b>{b}</b>", zelle_b), Paragraph(c, zelle)] for a,b,c in f["profil"]],
               colWidths=[11*mm,16*mm,20*mm,85*mm])
    pt.setStyle(TableStyle([("ROWBACKGROUNDS",(0,0),(-1,-1),[white,hell]),
        ("LINEBELOW",(0,0),(-1,-2),0.4,farbe),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("ALIGN",(0,0),(0,-1),"CENTER"),("LEFTPADDING",(0,0),(0,-1),2),("RIGHTPADDING",(0,0),(0,-1),2),
        ("TOPPADDING",(0,0),(-1,-1),1.8),("BOTTOMPADDING",(0,0),(-1,-1),1.8)]))
    story += [pt, Spacer(1,2*mm), Paragraph(f["fuss"] + " · Werte-Stand Army-Daten (Probe ohne QR).", klein), PageBreak()]
    story += [kopf("1/2","RÜCKSEITE"), Paragraph("Was kann ich jetzt tun?", h2)]
    flow = Table([[Paragraph(f["flow"], S("flow", fontName="Helvetica-Bold", fontSize=9.5, leading=13,
        alignment=TA_CENTER, textColor=dunkel))]], colWidths=[132*mm])
    flow.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),hell),("BOX",(0,0),(-1,-1),0.8,farbe),
        ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6),
        ("LEFTPADDING",(0,0),(-1,-1),6),("RIGHTPADDING",(0,0),(-1,-1),6)]))
    story += [flow, Paragraph("DEIN ZUG — zwei kurze Aktionen oder eine lange", h2),
              knopf_grid(f["aktionen"]), Spacer(1,3*mm), knopf_grid([f["extra"]])]
    warn = Table([[Paragraph(f"<b>{f['warn']}</b>", S("warn", fontName="Helvetica-Bold", fontSize=9.5,
        leading=13, textColor=HexColor("#7c4436")))]], colWidths=[132*mm])
    warn.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),HexColor("#f9efec")),("BOX",(0,0),(-1,-1),0.6,HexColor("#ecd3ca")),("TOPPADDING",(0,0),(-1,-1),7),
        ("BOTTOMPADDING",(0,0),(-1,-1),7),("LEFTPADDING",(0,0),(-1,-1),7),("RIGHTPADDING",(0,0),(-1,-1),7)]))
    story += [Spacer(1,4*mm), warn, Spacer(1,4*mm),
        Paragraph("Weiter: Waffen und Ausrüstung auf Karte 2/2.", klein), PageBreak()]
    story += [kopf("2/2","VORDERSEITE"), Paragraph("Waffen aus der Liste", h2)]
    for bild, name, stats, b in f["waffen"]:
        t = Table([[RLImage(jpg(bild), width=24*mm, height=24*mm),
            [Paragraph(f"<b>{name}</b>", txt), Paragraph(stats, zelle)]]], colWidths=[28*mm,104*mm])
        t.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),2),
            ("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)]))
        story += [t]
        if b: story += [band(b)]
        story += [Spacer(1,2.5*mm)]
    story += [Paragraph("<b>PS kleiner = gefährlicher.</b> Rettung: W20 ≤ PS + ARM/BTS, an Cover-Gelände +3. <b>B</b> = Würfel im eigenen Zug, ARO meist 1.", txt),
        Paragraph("Entdecken (WIP 13) — Modifikator nach Entfernung", h2),
        band(["+3","0","0","0","−3","−3","−6"]), PageBreak()]
    story += [kopf("2/2","RÜCKSEITE"), Paragraph("Ausrüstung", h2)]
    ausr = Table([[Paragraph(f"<b>{a}</b><br/>{b}", txt)] for a, b in f["ausr"]], colWidths=[132*mm])
    ausr.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),hell),("BOX",(0,0),(-1,-1),0.8,farbe),
        ("LINEBELOW",(0,0),(-1,-2),0.5,farbe),("LEFTPADDING",(0,0),(-1,-1),7),
        ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
    story += [ausr, Paragraph("GEGNERZUG — Reaktion (ARO)", h2),
        Paragraph("Feind handelt in Sichtlinie oder Kontrollzone? Genau eine Reaktion, kein Befehl nötig.", txt),
        knopf_grid(f["aro"], rot=True), Spacer(1,4*mm),
        Paragraph("<b>Würfel:</b> Vergleichswurf (Face to Face) — höherer gelungener Wurf gewinnt. Kritisch = genau Zielzahl. Guts Roll nach überlebtem Angriff (WIP).", txt),
        Paragraph(f"<b>Am Tisch:</b> {f['tisch']}", txt),
        Paragraph(f"<i>{f['merk']}</i>", txt), Spacer(1,4*mm),
        Paragraph("Zustand ankreuzen:", h2),
        Paragraph(" &nbsp;&nbsp; ".join("[ ] " + c for c in f["checks"]), txt), Spacer(1,6*mm),
        Paragraph("Probe A5, zwei Karten Vorder-/Rückseite. Druck: A5, Duplex über lange Kante, Karte 1/2 = Seiten 1–2, Karte 2/2 = Seiten 3–4.", klein)]
    out = ROOT / f"{key}-spielkarten-a5.pdf"
    doc = BaseDocTemplate(str(out), pagesize=A5, leftMargin=8*mm, rightMargin=8*mm,
                          topMargin=8*mm, bottomMargin=8*mm,
                          title=f"{f['name']} Spielkarten A5 Probe", author="unclesrouge")
    frame = Frame(8*mm, 8*mm, W-16*mm, H-16*mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    def rand(canvas, d):
        canvas.saveState(); canvas.setStrokeColor(farbe); canvas.setLineWidth(0.7)
        canvas.rect(4*mm, 4*mm, W-8*mm, H-8*mm); canvas.restoreState()
    doc.addPageTemplates([PageTemplate(id="a5", frames=[frame], onPage=rand)])
    doc.build(story); print(out)

def band_html(werte):
    dist = ["bis 20 cm","bis 40 cm","bis 60 cm","bis 80 cm","bis 100 cm","bis 120 cm","bis 240 cm"]
    cls = {"+3":"plus","0":"null","−3":"minus","−6":"schwer","—":"aus"}
    return '<div class="band">' + "".join(
        f'<div class="{cls[v]}"><small>{d}</small>{v}</div>' for d, v in zip(dist, werte)) + "</div>"

def en_html(t):
    t=re.sub(r'<font[^>]*>', '<span class="en">', t).replace('</font>','</span>')
    return t
def plain(t): return re.sub(r'<[^>]+>','',t).strip()
def baue_html(key, f):
    mara = (ROOT / "mara-voss-spielkarte.html").read_text()
    css = mara[mara.index("<style>")+7:mara.index("</style>")]
    css = css.replace("#527a94", f["mittel"])
    profil = "".join(f'<tr><td><img src="bilder/icons/icon-{a.lower()}.svg" alt="{a}"></td>'
        f"<td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in f["profil"])
    aktionen = "".join(f'<button data-a="{plain(t)}"><b><img src="bilder/icons/aktion-{i}.svg" alt="">{en_html(t)}</b>'
        f"<span>{s}</span></button>" for i, t, s in f["aktionen"])
    waffen = ""
    for bild, name, stats, b in f["waffen"]:
        waffen += (f'<div class="waffe"><img src="bilder/{bild}" alt="{name}"><b>{name}</b>'
                   f'<p class="stats">{stats}</p>' + (band_html(b) if b else "") + "</div>")
    ausr = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in f["ausr"])
    aro = "".join(f'<button class="r"><b><img src="bilder/icons/aktion-{i}.svg" alt="">{en_html(t)}</b>'
        f"<span>{s}</span></button>" for i, t, s in f["aro"])
    checks = "".join(f'<label><input type="checkbox"> {c}</label>' for c in f["checks"])
    html = f"""<!doctype html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{f['name']} — Spielkarten 1/2 und 2/2 Probe</title><style>{css}</style></head>
<body><main class="wrap">
<nav class="nav"><a href="#karte1">Karte 1/2<br><small>Wer + Aktivierung</small></a>
<a href="#karte2">Karte 2/2<br><small>Waffen + Ausrüstung</small></a></nav>
<section class="card" id="karte1"><div class="nummer"><span>{f['name']}</span><span>KARTE 1/2</span></div><div class="pad">
<div class="seite">VORDERSEITE — WER ER IST</div>
<div class="kopf"><img class="ausweis" src="bilder/{f['ausweis']}" alt="Ausweisbild {f['name']}">
<div><div class="sub">{f['sub']}</div><h1>{f['name']}</h1><small>Ausweisbild Spielkarte</small></div></div>
<p><b>In einem Satz:</b> {f['satz']}</p>
<p><b>Stärke:</b> {f['staerke']}<br><b>Schwäche:</b> {f['schwaeche']}<br><b>Preis:</b> {f['preis']}</p>
<h2>Echte Werte — {f['sub']}</h2>
<div class="kosten"><div><b>{f['kosten'][0]}</b>Punkte</div><div><b>{f['kosten'][1]}</b>SWC</div>
<div><b>{f['kosten'][2]}</b>{f['kosten_label']}</div></div>
<p class="hint"><b>Fast immer: W20 ≤ Wert.</b> Modifikatoren verändern den Wert.</p>
<table class="profil">{profil}</table>
<p><small>{f['fuss']} · Werte-Stand Army-Daten</small></p>
<div class="seite">RÜCKSEITE — WAS KANN ICH JETZT TUN?</div>
<div class="flow">{f['flow']}</div>
<div class="status" id="status">Dein Zug: Gib 1 Befehl aus. Wähle dann deine 1. Aktion.</div>
<h2>DEIN ZUG</h2><p class="hint">Zwei kurze Aktionen — oder eine lange Aktion.</p>
<div class="grid" id="actions">{aktionen}</div>
<p><img src="bilder/icons/aktion-{f['extra'][0]}.svg" alt="{f['extra'][1]}" style="width:28px;height:28px;vertical-align:middle">
<b>{en_html(f['extra'][1])}:</b> {f['extra'][2]}</p>
<div class="warn">{f['warn']}</div>
<a class="weiter" href="#karte2">Weiter: Waffen und Ausrüstung auf Karte 2/2 ↓</a>
</div></section>
<section class="card" id="karte2"><div class="nummer"><span>{f['name']}</span><span>KARTE 2/2</span></div><div class="pad">
<div class="kopf"><img class="mini" src="bilder/{f['ausweis']}" alt="Ausweisbild {f['name']} klein">
<div><div class="sub">{f['sub']}</div><h1 style="font-size:28px">Waffen + Ausrüstung</h1></div></div>
<div class="seite">VORDERSEITE — WAFFEN AUS DER LISTE</div>
<div class="waffen">{waffen}</div>
<p class="hint"><b>PS kleiner = gefährlicher.</b> Rettung: W20 ≤ PS + ARM/BTS, an Cover-Gelände +3. <b>B</b> = Würfel im eigenen Zug, ARO meist 1.</p>
<h2>Entdecken (WIP 13)</h2>{band_html(["+3","0","0","0","−3","−3","−6"])}
<div class="seite">RÜCKSEITE — AUSRÜSTUNG, REAKTION, ZUSTAND</div>
<h2>AUSRÜSTUNG</h2><div class="ausr">{ausr}</div>
<section class="aro"><h2>GEGNERZUG — REAKTION (ARO)</h2>
<p class="hint">Feind handelt in Sichtlinie oder Kontrollzone? Genau eine Reaktion, kein Befehl nötig.</p>
<div class="grid">{aro}</div></section>
<p><b>Würfel:</b> Vergleichswurf (Face to Face) — höherer gelungener Wurf gewinnt. Kritisch = genau Zielzahl, schlägt normale Erfolge. Guts Roll nach überlebtem Angriff (WIP), sonst in Cover/Prone zurück.</p><p><b>Am Tisch:</b> {f['tisch']}</p><p><i>{f['merk']}</i></p>
<div class="checks">{checks}</div>
<p><button class="reset" onclick="location.reload()">Aktivierung zurücksetzen</button></p>
<a class="weiter" href="#karte1">Aktivierung auf Karte 1/2 ↑</a>
<p><small>Probe nur HTML/PDF, zwei A5-Karten. Nicht im Git.</small></p>
</div></section></main>
<script>
let chosen=[];const st=document.getElementById('status'),btns=[...document.querySelectorAll('#actions button')];
btns.forEach(b=>b.onclick=()=>{{if(chosen.length>=2||b.classList.contains('sel'))return;b.classList.add('sel');
chosen.push(b.dataset.a);
if(chosen.length===1)st.textContent='1. Aktion: '+chosen[0]+'. Sieht dich ein Feind? Er reagiert jetzt (ARO, Karte 2/2). Danach 2. Aktion wählen.';
else{{st.textContent='Fertig: '+chosen.join(' + ')+'. Befehl verbraucht.';
btns.forEach(x=>{{if(!x.classList.contains('sel'))x.disabled=true}});}}}});
document.querySelectorAll('.r').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.r').forEach(x=>x.classList.remove('sel'));
b.classList.add('sel');st.textContent='Reaktion gewählt: '+b.querySelector('b').textContent+'.';
document.getElementById('karte1').scrollIntoView({{behavior:'smooth'}});}});
</script></body></html>"""
    out = ROOT / f"{key}-spielkarte.html"; out.write_text(html); print(out)

for key, f in FIG.items():
    baue_html(key, f); baue_pdf(key, f)
