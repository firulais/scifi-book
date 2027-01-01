#!/usr/bin/env python3
"""Band 4 bauen: HTML (PanO/ALEPH/Missionen/Charaktere) + PDFs. Aufruf mit band1 venv python."""
import html, re, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
DOCS=ROOT/'docs'; PDF=DOCS/'pdf'; IMG=DOCS/'assets/img/band4'
IMG.mkdir(parents=True,exist_ok=True); PDF.mkdir(parents=True,exist_ok=True)
for f in (ROOT/'band4/bilder').glob('*.webp'):
    if not f.name.startswith('media-'): shutil.copy(f,IMG/f.name)
def esc(s): return html.escape(s)
def inline(s):
    s=esc(s); s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s); s=re.sub(r'\*(.+?)\*',r'<em>\1</em>',s)
    s=re.sub(r'`(.+?)`',r'<code>\1</code>',s); return s
def md(text):
    out=[]; lines=text.splitlines(); i=0
    while i<len(lines):
        l=lines[i]
        if l.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'): rows.append(lines[i]); i+=1
            cells=[[c.strip() for c in r.strip('|').split('|')] for r in rows if not re.match(r'^\|[\s:|-]+\|$',r)]
            if cells:
                out.append('<table><tr>'+''.join(f'<th>{inline(c)}</th>' for c in cells[0])+'</tr>')
                for r in cells[1:]: out.append('<tr>'+''.join(f'<td>{inline(c)}</td>' for c in r)+'</tr>')
                out.append('</table>')
            continue
        if l.startswith('### '): out.append(f'<h3>{inline(l[4:])}</h3>')
        elif l.startswith('## '):
            t=l[3:].strip(); m=re.match(r'(\d+)',t)
            out.append(f'<h2 id="a{m.group(1)}">{inline(t)}</h2>' if m else f'<h2>{inline(t)}</h2>')
        elif l.startswith('# '): out.append(f'<h1>{inline(l[2:])}</h1>')
        elif l.startswith('- '): out.append(f'<p class="li">• {inline(l[2:])}</p>')
        elif l.strip()=='---': out.append('<hr>')
        elif l.strip(): out.append(f'<p>{inline(l)}</p>')
        i+=1
    return '\n'.join(out)
NAV='<nav><a href="index.html">Start</a> <a href="roman4.html">4 PanO</a> <a href="roman4-aleph.html">4 ALEPH</a> <a href="missionen4.html">4 Missionen</a> <a href="charaktere4.html">4 Charaktere</a> <a href="roman5.html">5 PanO</a> <a href="roman5-aleph.html">5 ALEPH</a> <a href="missionen5.html">5 Missionen</a> <a href="charaktere.html">Charaktere</a></nav>'
CSS='body{font-family:Georgia,serif;max-width:760px;margin:auto;padding:20px;line-height:1.55;background:#fbfaf7;color:#1a2332}nav{font-family:sans-serif;font-size:14px;margin-bottom:24px}nav a{margin-right:10px}img{max-width:100%;height:auto}table{border-collapse:collapse;font-size:14px}td,th{border:1px solid #bbb;padding:6px;text-align:left}h1,h2{font-family:sans-serif}'
def page(title,body):
    return f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><style>{CSS}</style></head><body>{NAV}{body}<script src="assets/nav.js?v=20270101c"></script></body></html>'
def acts(track):
    return '\n\n'.join((ROOT/f'band4/manuskript-{track}/akt{i}.md').read_text() for i in range(1,6))
pano=acts('pano'); aleph=acts('aleph')
miss=(ROOT/'missionsbuch-band4/MISSIONSBUCH-BAND4.md').read_text()
fig=(ROOT/'band4/FIGUREN.md').read_text()
(DOCS/'roman4.html').write_text(page('Band 4 No Orders — PanO','<img src="assets/img/band4/titel-mara-orc.webp" alt="Mara als ORC">'+md(pano)))
(DOCS/'roman4-aleph.html').write_text(page('Band 4 No Orders — ALEPH','<img src="assets/img/band4/sela-aleph.webp" alt="Sela Armitage ALEPH SSS">'+md(aleph)))
(DOCS/'missionen4.html').write_text(page('Band 4 Missionen',md(miss)))
(DOCS/'charaktere4.html').write_text(page('Band 4 Charaktere','<img src="assets/img/band4/pano-team.webp" alt="PanO Team"><img src="assets/img/band4/mara-zivilistin-june-cube.webp" alt="Mara Zivilistin und June mit Cube">'+md(fig)))
# PDFs
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image as RLImage,PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('LibSans',str(Path(__file__).resolve().parent.parent / "tools" / "schrift" / 'LiberationSans-Regular.ttf')))
pdfmetrics.registerFont(TTFont('LibSans-Bold',str(Path(__file__).resolve().parent.parent / "tools" / "schrift" / 'LiberationSans-Bold.ttf')))
pdfmetrics.registerFont(TTFont('LibSans-Italic',str(Path(__file__).resolve().parent.parent / "tools" / "schrift" / 'LiberationSans-Italic.ttf')))
pdfmetrics.registerFontFamily('LibSans',normal='LibSans',bold='LibSans-Bold',italic='LibSans-Italic',boldItalic='LibSans-Bold')
body=ParagraphStyle('b',fontName='LibSans',fontSize=11,leading=14.5,alignment=TA_JUSTIFY,spaceAfter=6)
h1=ParagraphStyle('h1',parent=body,fontName='LibSans-Bold',fontSize=20,leading=24,spaceBefore=12)
h2=ParagraphStyle('h2',parent=body,fontName='LibSans-Bold',fontSize=14,leading=17,spaceBefore=12)
def flow(text,img=None):
    fl=[]
    if img and Path(img).exists(): fl += [RLImage(str(img),width=110*mm,height=150*mm),PageBreak()]
    for l in text.splitlines():
        if l.startswith('# '): fl.append(Paragraph(inline(l[2:]),h1))
        elif l.startswith('## '): fl.append(Paragraph(inline(l[3:]),h2))
        elif l.startswith('### '): fl.append(Paragraph(inline(l[4:]),h2))
        elif l.strip() and not l.startswith('|'): fl.append(Paragraph(inline(l.lstrip('- ')),body))
        elif l.startswith('|') and '---' not in l: fl.append(Paragraph(inline(l.replace('|',' · ')),body))
    return fl
def pdf(name,title,text,img=None):
    SimpleDocTemplate(str(PDF/name),pagesize=LETTER,leftMargin=16*mm,rightMargin=16*mm,topMargin=16*mm,bottomMargin=16*mm,title=title,author='unclesrouge').build(flow(text,img))
pdf('No-Orders-Band4-PanO.pdf','No Orders Band 4 PanO',pano,ROOT/'band4/bilder/titel-mara-orc.webp')
pdf('No-Orders-Band4-ALEPH.pdf','No Orders Band 4 ALEPH',aleph,ROOT/'band4/bilder/sela-aleph.webp')
pdf('No-Orders-Missionsbuch-Band4.pdf','No Orders Missionsbuch Band 4',miss)
print('gebaut', [p.name for p in [DOCS/'roman4.html',DOCS/'roman4-aleph.html',DOCS/'missionen4.html',DOCS/'charaktere4.html']])
