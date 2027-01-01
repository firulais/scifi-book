#!/usr/bin/env python3
"""Spielkarten Mara/Osshae/Orbit aus CHARAKTERBUCH.md bauen (Feedback E).
HTML: spielkarten-probe/<slug>-spielkarte.html + docs/spielkarte-<slug>.html
PDF A5, 3 Karten/6 Seiten: spielkarten-probe/<slug>-spielkarten-a5.pdf
     + docs/pdf/<Name>-Spielkarten-A5.pdf
Aufruf: band3/.venv/bin/python tools/baue_spielkarten.py
"""
import html, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from spielkarte import felder, knoepfe, slug, PDFS, GROSS, KLEIN, ERKLAERUNG, AKTION_ICON

FIGUREN = ["Mara Voss", "Osshae", "Orbit"]
AKZENT = {"mara-voss": "#527a94", "osshae": "#6d8a6a", "orbit": "#a67c3d"}
REAGIERE = "#96504a"  # deutlich anderer Rahmen fuer ARO-Seite


def figuren_felder():
    text = (ROOT / "charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8")
    teile = re.split(r"^## (\d+)\. (.+)$", text, flags=re.M)
    out = {}
    for i in range(1, len(teile), 3):
        name = teile[i + 1].strip()
        for f in FIGUREN:
            if name == f or name.startswith(f + " ") or name.startswith(f + " ("):
                out[f] = (name, felder(teile[i + 2]))
    return out


def profil(f):
    return dict(re.findall(r"(MOV|CC|BS|PH|WIP|ARM|BTS|VITA|STR|S) ([\d-]+)",
                           f.get("Profil", "")))


# ---------------- HTML ----------------
CSS = """
body{font-family:system-ui,sans-serif;background:#ece9e2;color:#24303a;margin:0;padding:1em}
.karte{background:#fbfaf7;max-width:560px;margin:1em auto;padding:1.1em 1.2em;border-radius:.8em;
 border-top:6px solid var(--akzent);box-shadow:0 2px 10px rgba(0,0,0,.12)}
.karte.reagiere{border:4px solid #96504a;border-top:10px solid #96504a;background:#fdf6f4}
.karte.dran{border:4px solid var(--akzent);border-top:10px solid var(--akzent)}
h1{font-size:1.5em;margin:.1em 0} h2{font-size:1.15em;margin:.8em 0 .4em}
.nr{float:right;font-weight:700;color:#6b757e}
.knopf{display:flex;gap:.7em;align-items:center;border:1px solid #c9d4da;border-radius:.5em;
 padding:.45em .7em;margin:.35em 0;background:#fff}
.knopf .zahl{font-size:1.4em;font-weight:800;text-align:right;white-space:nowrap}
.knopf .mitte{flex:1} .en{color:#6b757e;font-size:.75em;letter-spacing:.05em}
.gross{font-size:1.45em;font-weight:800} .klein{font-size:.95em}
.wert{display:inline-block;margin:.25em .7em .25em 0}
img.ausweis{width:150px;height:150px;object-fit:cover;border-radius:.5em;float:right;margin:0 0 .5em .8em}
img.waffe{width:90px;height:90px;object-fit:cover;border-radius:.4em;vertical-align:middle;margin-right:.6em}
.warn{background:#f9efec;border-left:5px solid #96504a;padding:.5em .8em;border-radius:.3em}
.unten{border-top:1px solid #c9d4da;margin-top:1em;padding-top:.6em;color:#46525c}
"""


def knopf_html(text, icon_prefix):
    out = []
    for verb, en, zahl, satz in knoepfe(text):
        icon = next((i for k, i in AKTION_ICON if k in verb), "aktion-befehl")
        out.append(f'<div class="knopf"><img src="{icon_prefix}{icon}.svg" alt="{html.escape(verb)}" '
                   f'width="30" height="30"><div class="mitte"><strong>{html.escape(verb)}</strong> '
                   f'<span class="en">{html.escape(en.upper())}</span><br>{html.escape(satz)}</div>'
                   f'<div class="zahl">{html.escape(zahl)}</div></div>')
    return "".join(out)


def karte_html(name, f, icon_prefix, img_prefix):
    s = slug(name); p = profil(f)
    ausweis = re.search(r"([^/ ]+\.webp)", f.get("Ausweisbild", ""))
    ausweis_img = (f'<img class="ausweis" src="{img_prefix}{ausweis.group(1)}" '
                   f'alt="Ausweisbild {html.escape(name)}">') if ausweis else ""
    def wert(k, gross):
        if k not in p:
            return ""
        cls = "gross" if gross else "klein"
        return (f'<span class="wert"><strong>{k}</strong> '
                f'<span class="{cls}">{p[k]}</span> <small>{ERKLAERUNG[k]}</small></span>')
    waffen = ""
    for k, v in f.items():
        if k.startswith("Waffe "):
            bild = re.search(r"Bild \S+/([^/ ]+\.webp)", v)
            img = (f'<img class="waffe" src="{img_prefix}{bild.group(1)}" alt="{html.escape(k)}">'
                   ) if bild else ""
            ohne_bild = re.sub(r"Bild \S+, ", "", v)
            waffen += (f"<p>{img}<strong>{html.escape(k[6:])}</strong><br>"
                       f"{html.escape(ohne_bild)}</p>")
    faeh = "".join(f"<p>{html.escape(f[k])}</p>" for k in f if k.startswith("Fähigkeit"))
    e = html.escape
    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(name)} — Spielkarten</title><style>{CSS}:root{{--akzent:{AKZENT[s]}}}</style></head><body>
<section class="karte" id="karte-1"><span class="nr">Karte 1/3</span>
<h1>{e(name)}</h1><p><strong>{e(f.get('Einheit',''))} · {e(f.get('Kosten',''))}</strong></p>
{ausweis_img}<p>{e(f.get('Spielsatz',''))}</p>
<p><strong>Fast immer: W20 ≤ Wert.</strong> {e(f.get('Werte-Erklärung',''))}</p>
<p>{''.join(wert(k, True) for k in GROSS)}</p>
<p>{''.join(wert(k, False) for k in KLEIN)}</p>
<p><strong>Spezialist:</strong> {e(f.get('Spezialist',''))}</p>{faeh}
<h2>Waffen und fertige Zielzahlen</h2>{waffen}
<p><strong>Zielzahlen</strong> (ohne weitere Modifikatoren, „in Deckung“ = Ziel an
Cover-Gelände):<br>{e(f.get('Zielzahlen',''))}</p>
<p><strong>Entdecken:</strong> {e(f.get('Entdecken',''))}</p></section>

<section class="karte dran" id="karte-2"><span class="nr">Karte 2/3</span>
<h1>Ich bin dran</h1>
<p><strong>AKTIVIEREN → Befehl ausgeben → 1. Aktion → Feind sieht dich?
Er reagiert (ARO) → 2. Aktion</strong></p>
<p>Zwei kurze Aktionen oder eine lange. Pro Befehl höchstens eine Aktion aus
Schießen, Nahkampf, Ausweichen, Reset — die zweite ist Bewegen, Entdecken oder Nichts.</p>
{knopf_html(f.get('Knöpfe eigener Zug',''), icon_prefix)}
<h2>Lange Aktion — ganzer Befehl</h2>
{knopf_html(f.get('Knöpfe lange Aktion',''), icon_prefix)}
<p><strong>Befehl:</strong> {e(f.get('Befehl',''))}</p>
<p><strong>Empfohlen:</strong> {e(f.get('Empfohlen',''))}</p>
<p class="warn"><strong>Warnung:</strong> {e(f.get('Warnung',''))}</p></section>

<section class="karte reagiere" id="karte-3"><span class="nr">Karte 3/3</span>
<h1>Ich reagiere (ARO)</h1>
<p>Feind handelt in Sichtlinie oder Kontrollzone? <strong>Genau eine Reaktion,
kein Befehl nötig.</strong></p>
{knopf_html(f.get('Knöpfe Reaktion (ARO)',''), icon_prefix)}
<p><strong>Würfel:</strong> {e(f.get('Würfel',''))}</p>
<p><strong>Marker statt Ankreuzen:</strong> {e(f.get('Marker',''))}</p>
<h2>Spielbeispiel — ein kompletter Befehl</h2>
<p>{e(f.get('Spielbeispiel',''))}</p>
<p><strong>Am Tisch:</strong> {e(f.get('Am Tisch',''))}</p>
<div class="unten"><p>{e(f.get('Stärke',''))}</p>
<p><em>{e(f.get('Merksatz',''))}</em></p></div></section>
</body></html>"""


# ---------------- PDF ----------------
def karte_pdf(name, f, out_path):
    from stand import karten_stempel
    from PIL import Image as PILImage
    from reportlab.lib.colors import HexColor, white
    from reportlab.lib.pagesizes import A5
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import (BaseDocTemplate, Frame, Image as RLImage,
                                    PageBreak, PageTemplate, Paragraph,
                                    Spacer, Table, TableStyle)
    s = slug(name); p = profil(f)
    akzent = HexColor(AKZENT[s]); rot = HexColor(REAGIERE)
    dunkel = HexColor("#24303a"); grau = HexColor("#6b757e"); linie = HexColor("#c9d4da")
    cache = ROOT / "spielkarten-probe/pdf-cache"; cache.mkdir(exist_ok=True)

    def jpg(pfad, maxpx=500):
        src = (ROOT / "bilder/spielkarten" / pfad)
        if not src.exists():
            src = ROOT / "spielkarten-probe/bilder" / pfad
        if not src.exists():
            from bildquelle import quelle
            src = quelle(ROOT / "bilder/spielkarten" / pfad)
        dst = cache / (Path(pfad).stem + ".jpg")
        im = PILImage.open(src).convert("RGB"); im.thumbnail((maxpx, maxpx))
        im.save(dst, quality=82)
        return str(dst)

    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    pdfmetrics.registerFont(TTFont("LS", str(Path(__file__).resolve().parent / "schrift" / 'LiberationSans-Regular.ttf')))
    pdfmetrics.registerFont(TTFont("LSB", str(Path(__file__).resolve().parent / "schrift" / 'LiberationSans-Bold.ttf')))
    pdfmetrics.registerFont(TTFont("LSI", str(Path(__file__).resolve().parent / "schrift" / 'LiberationSans-Italic.ttf')))
    pdfmetrics.registerFontFamily("LS", normal="LS", bold="LSB", italic="LSI")
    def st(n, size, leading=None, color=dunkel, bold=False):
        return ParagraphStyle(n, fontName="LSB" if bold else "LS",
                              fontSize=size, leading=leading or size * 1.22, textColor=color)
    H1, H2, TXT, KLEIN_T = st("h1", 16, bold=True), st("h2", 11.5, bold=True), st("t", 9), st("k", 8.5, color=grau)
    VERB, ZAHL = st("v", 10.5, bold=True), st("z", 13, bold=True)
    e = lambda t: html.escape(t)

    def kopf(titel, nr, farbe):
        t = Table([[Paragraph(f"<b>{e(titel)}</b>", st("kt", 11, color=white, bold=True)),
                    Paragraph(f"Karte {nr}", st("kn", 10, color=white, bold=True))]],
                  colWidths=[97 * mm, 33 * mm])
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), farbe),
                               ("LEFTPADDING", (0, 0), (-1, -1), 6),
                               ("TOPPADDING", (0, 0), (-1, -1), 5),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                               ("ALIGN", (1, 0), (1, 0), "RIGHT")]))
        return [t, Spacer(1, 4 * mm)]

    def knoepfe_tab(text):
        rows = []
        for verb, en, zahl, satz in knoepfe(text):
            rows.append([Paragraph(f"{e(verb)} <font color='#6b757e' size=7>{e(en.upper())}</font>"
                                   f"<br/><font size=8.5>{e(satz)}</font>", TXT),
                         Paragraph(e(zahl), ZAHL)])
        if not rows:
            return [Paragraph("— keine —", TXT)]
        t = Table(rows, colWidths=[94 * mm, 36 * mm])
        t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), .6, linie),
                               ("INNERGRID", (0, 0), (-1, -1), .4, linie),
                               ("BACKGROUND", (0, 0), (-1, -1), white),
                               ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 6),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                               ("TOPPADDING", (0, 0), (-1, -1), 3),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                               ("ALIGN", (1, 0), (1, -1), "RIGHT")]))
        return [t]

    def werte(keys, gross):
        zellen = []
        for k in keys:
            if k in p:
                gr = 15 if gross else 10
                zellen.append(Paragraph(f"<b>{k}</b> <font size={gr}><b>{p[k]}</b></font>"
                                        f"<br/><font size=7.5 color='#6b757e'>{ERKLAERUNG[k]}</font>", TXT))
        t = Table([zellen], colWidths=[130 * mm / max(len(zellen), 1)] * len(zellen))
        t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 2),
                               ("VALIGN", (0, 0), (-1, -1), "TOP")]))
        return t

    story = []
    # Karte 1: Identität, Werte, Waffen-Zielzahlen
    story += kopf(name, "1/3", akzent)
    ausweis = re.search(r"([^/ ]+\.webp)", f.get("Ausweisbild", ""))
    if ausweis:
        story.append(RLImage(jpg(ausweis.group(1)), 25 * mm, 25 * mm))
    story += [Paragraph(f"<b>{e(f.get('Einheit',''))} · {e(f.get('Kosten',''))}</b>", TXT),
              Paragraph(e(f.get("Spielsatz", "")), TXT), Spacer(1, 2 * mm),
              Paragraph("<b>Fast immer: W20 ≤ Wert.</b> Cover nur an teilweise verdeckendem "
                        "Gelände (Schütze −3, Rettung +3). Prone nur mit Bewegung, Weite halbiert.", TXT),
              Spacer(1, 2 * mm), werte(GROSS, True), werte(KLEIN, False),
              Paragraph(f"<b>Spezialist:</b> {e(f.get('Spezialist',''))}", TXT)]
    for k in f:
        if k.startswith("Fähigkeit"):
            story.append(Paragraph(e(f[k].split(". ")[0] + "."), TXT))
    story += [Spacer(1, 2 * mm), Paragraph("Waffen und fertige Zielzahlen", H2)]
    for k, v in f.items():
        if k.startswith("Waffe "):
            ohne_bild = re.sub(r"Bild \S+, ", "", v)
            story.append(Paragraph(f"<b>{e(k[6:])}</b>: {e(ohne_bild)}", TXT))
    story += [Paragraph(f"<b>Zielzahlen</b> (ohne weitere Modifikatoren): {e(f.get('Zielzahlen',''))}", TXT),
              Paragraph(f"<b>Entdecken:</b> {e(f.get('Entdecken',''))}", TXT), PageBreak()]
    # Karte 2: Ich bin dran
    story += kopf(f"{name} — Ich bin dran", "2/3", akzent)
    story += [Paragraph("<b>AKTIVIEREN → Befehl → 1. Aktion → Feind reagiert (ARO) → 2. Aktion</b>", TXT),
              Paragraph("Zwei kurze Aktionen oder eine lange. Pro Befehl höchstens eine Aktion "
                        "aus Schießen, Nahkampf, Ausweichen, Reset.", TXT), Spacer(1, 2 * mm)]
    story += knoepfe_tab(f.get("Knöpfe eigener Zug", ""))
    story += [Spacer(1, 3 * mm), Paragraph("Lange Aktion — ganzer Befehl", H2)]
    story += knoepfe_tab(f.get("Knöpfe lange Aktion", ""))
    story += [Spacer(1, 3 * mm),
              Paragraph(f"<b>Befehl:</b> {e(f.get('Befehl',''))}", TXT),
              Paragraph(f"<b>Empfohlen:</b> {e(f.get('Empfohlen',''))}", TXT),
              Paragraph(f"<b>Warnung:</b> {e(f.get('Warnung',''))}", TXT), PageBreak()]
    # Karte 3: Ich reagiere (anderer Rahmen/Farbe)
    story += kopf(f"{name} — Ich reagiere (ARO)", "3/3", rot)
    story += [Paragraph("Feind handelt in Sichtlinie oder Kontrollzone? "
                        "<b>Genau eine Reaktion, kein Befehl nötig.</b>", TXT), Spacer(1, 2 * mm)]
    story += knoepfe_tab(f.get("Knöpfe Reaktion (ARO)", ""))
    story += [Spacer(1, 3 * mm),
              Paragraph(f"<b>Würfel:</b> {e(f.get('Würfel',''))}", TXT),
              Paragraph(f"<b>Marker statt Ankreuzen:</b> {e(f.get('Marker',''))}", TXT),
              Paragraph("Spielbeispiel — ein kompletter Befehl", H2),
              Paragraph(e(f.get("Spielbeispiel", "")), TXT),
              Paragraph(f"<b>Am Tisch:</b> {e(f.get('Am Tisch',''))}", TXT),
              Spacer(1, 2 * mm),
              Paragraph(e(f.get("Stärke", "")), KLEIN_T),
              Paragraph(f"<i>{e(f.get('Merksatz',''))}</i>", KLEIN_T)]

    doc = BaseDocTemplate(str(out_path), pagesize=A5,
                          leftMargin=9 * mm, rightMargin=9 * mm,
                          topMargin=9 * mm, bottomMargin=9 * mm,
                          title=f"{name} Spielkarten A5", author="unclesrouge")
    frame = Frame(9 * mm, 9 * mm, A5[0] - 18 * mm, A5[1] - 18 * mm, id="f")
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=karten_stempel)])
    doc.build(story)


def baue_web():
    """Nur docs/spielkarte-*.html, kein PDF/Probe-Ordner."""
    daten_ = figuren_felder() if "figuren_felder" in globals() else daten()
    for name in FIGUREN:
        f = daten_[name][1] if isinstance(daten_[name], tuple) else daten_[name]
        s_ = slug(name)
        try:
            html = karte_html(name, f, "assets/img/spielkarten/icons/", "assets/img/spielkarten/")
        except TypeError:
            html = karte_html(name, f, "assets/img/spielkarten/")
        (ROOT / f"docs/spielkarte-{s_}.html").write_text(html, encoding="utf-8")
        print(name, "Web")

def main():
    daten = figuren_felder()
    for name in FIGUREN:
        voll, f = daten[name]
        assert f.get("Knöpfe eigener Zug"), f"{name}: Knöpfe fehlen in CHARAKTERBUCH.md"
        s = slug(name)
        probe = ROOT / f"spielkarten-probe/{s}-spielkarte.html"
        probe.write_text(karte_html(name, f, "bilder/icons/", "bilder/"), encoding="utf-8")
        docs = ROOT / f"docs/spielkarte-{s}.html"
        docs.write_text(karte_html(name, f, "assets/img/spielkarten/icons/",
                                   "assets/img/spielkarten/"), encoding="utf-8")
        pdf_probe = ROOT / f"spielkarten-probe/{s}-spielkarten-a5.pdf"
        karte_pdf(name, f, pdf_probe)
        shutil.copy(pdf_probe, ROOT / f"docs/pdf/{PDFS[s]}")
        print(name, probe.stat().st_size, pdf_probe.stat().st_size)


if __name__ == "__main__":
    main()
