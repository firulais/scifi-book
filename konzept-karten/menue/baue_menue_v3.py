#!/usr/bin/env python3
"""python3 baue_menue_v3.py MENUE-x.md profi.pdf aus.pdf : Profikarten vorne, Menü dahinter."""
import os,re,sys,io,base64,subprocess,markdown
from PIL import Image
from pypdf import PdfWriter
from playwright.sync_api import sync_playwright
here=os.path.dirname(os.path.abspath(__file__))
md_file,profi,out=sys.argv[1:4]
src=open(here+'/../profi/muster.py').read()
exec(src[src.index('def ic('):src.index("css='''@page")])
def img(n):
    im=Image.open(io.BytesIO(subprocess.check_output(['git','-C',here,'show',f'origin/main:bilder/spielkarten/{n}.webp']))).convert('RGB'); im.thumbnail((700,700))
    b=io.BytesIO(); im.save(b,'JPEG',quality=88); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
C={'blau':'#0b6f9a','grün':'#1b8f55','rot':'#c62f2f','violett':'#7a50b0','orange':'#a85a12'}
G={'Ich bin dran':'#19a7e0','Der Feind handelt':'#ff6a2b','Mir passiert etwas':'#7a50b0'}
text=open(md_file,encoding='utf-8').read()
name=re.search(r'(?m)^# ([^:\n]+)',text).group(1)
secs=[]
for block in re.split(r'(?m)^## ',text)[1:]:
    head,body=block.split('\n',1)
    secs.append(dict(zip(['g','t','en','i','c','n','u','q','hx','badge','pic'],[x.strip() for x in head.split('|')]),body=body))
def badge(s): return '' if s['badge']=='-' else f'<mark class="{s["badge"]}">{s["badge"]}</mark>'
menu=''
for g,col in G.items():
    menu+=f'<h2 style="background:{col}">{g}</h2>'
    for k,s in enumerate(secs,1):
        if s['g']==g: menu+=f'<a href="#s{k}" style="--c:{C[s["c"]]}">{ic(s["i"],C[s["c"]],5.5)}<span>{s["q"]}<small>{s["en"]}</small></span>{badge(s)}<b>{k}</b></a>'
pages=''
for k,s in enumerate(secs,1):
    body=re.sub(r'(?m)^(?![-#|\s]|\d+\.)(.*\S)\n(?=(- |\d+\. ))',r'\1\n\n',s['body'])
    inner=markdown.markdown(body,extensions=['tables','sane_lists'])
    inner=''.join(f'<div class="b">{p}</div>' for p in re.split(r'(?=<h3>)',inner) if p.strip())
    hx='' if s['hx']=='-' else '<div class="hx"><i>{}</i>{}</div>'.format(*s['hx'].split(':'))
    pic='' if s['pic']=='-' else f'<img class="wp" src="{img(s["pic"])}">'
    pages+=f'''<section id="s{k}" class="{'red' if s['g']=='Der Feind handelt' else ''}" style="--c:{C[s['c']]}">
<header>{ic(s['i'],'#fff',11)}<div><small>{s['g']} · Nr. {k}</small><h1>{s['t']}</h1><u>{s['en']}</u></div>{hx}</header>
<div class="key"><strong>{s['n']}</strong><span>{s['u']}</span>{badge(s)}</div>{pic}{inner}<a class="back" href="#menu">▲ zurück zum Menü</a></section>'''
css='''*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact}body{font-family:Roboto,sans-serif;font-stretch:condensed;color:#0f1b26;font-size:11.5pt;line-height:1.25}
section{break-before:page}header{background:#0c2233;color:#fff;display:flex;align-items:center;gap:3.5mm;padding:2mm 3mm;border-left:4mm solid #35c98a;min-height:21mm}header>div:nth-of-type(1){flex:1}
header small{color:#8ff0c4;text-transform:uppercase;letter-spacing:1.2pt;font-size:8pt}h1{font-size:17pt;text-transform:uppercase;line-height:1.05}u{text-decoration:none;font-size:10pt;color:#b9d3e3}
.hx{width:18mm;height:20mm;background:#19384f;text-align:center;padding-top:4mm;font-size:17pt;font-weight:900;line-height:1;clip-path:polygon(50% 0,100% 22%,100% 78%,50% 100%,0 78%,0 22%)}.hx i{display:block;font-style:normal;font-size:8pt;color:#8ff0c4}
.red header{background:#3a1008;border-color:#ff6a2b}.red header small{color:#ff9b6b}.red .hx{background:#5e2214}
.key{display:flex;align-items:center;gap:4mm;background:var(--c);color:#fff;padding:1mm 4mm;margin:1.2mm 0}.key strong{font-size:25pt;line-height:1.15}.key span{font-size:11pt;flex:1}
mark{font-size:8pt;font-weight:800;border:.3mm solid #0c2233;border-radius:1mm;padding:0 1.5mm;background:#fff;color:#0c2233}mark.LANG{background:#0c2233;color:#fff}.key mark{border-color:#fff}
.wp{display:block;height:36mm;width:100%;object-fit:contain;margin-bottom:.5mm}
.b{margin-top:1.5mm;break-inside:avoid}h3{font-size:10.5pt;text-transform:uppercase;color:var(--c);border-bottom:.5mm solid var(--c);margin-bottom:.8mm}
p{margin:.6mm 0}ul,ol{padding-left:5mm}table{width:100%;border-collapse:collapse;margin:.8mm 0;font-size:11pt}th{background:#0c2233;color:#fff;text-align:left;padding:.6mm 1.5mm;font-size:9pt;text-transform:uppercase}td{border-bottom:.3mm solid #c5d2dc;padding:.6mm 1.5mm}tr:nth-child(even) td{background:#eef3f7}
.back{display:block;text-align:right;font-size:8pt;color:#64727f;text-decoration:none;margin-top:1mm}
#menu header{min-height:0;padding:2.5mm 4mm}#menu h2{color:#fff;font-size:10pt;text-transform:uppercase;letter-spacing:1.5pt;padding:.6mm 3mm;margin:1.5mm 0 .3mm}
#menu a{display:flex;align-items:center;gap:2.5mm;text-decoration:none;color:#0f1b26;padding:.45mm 1.5mm;border-bottom:.3mm solid #c5d2dc;font-size:11pt;line-height:1.05}#menu a span{flex:1}#menu a small{color:#64727f;margin-left:2mm;font-size:8pt}#menu a b{font-size:12.5pt;color:var(--c);width:7mm;text-align:right}'''
html=f'<!doctype html><meta charset="utf-8"><style>{css}</style><section id="menu" style="break-before:auto"><header><div><small>{name}</small><h1>Was will ich tun?</h1></div></header>{menu}</section>{pages}'
tmp=out+'.menu.pdf'
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.set_content(html)
    g.pdf(path=tmp,format='A5',margin={k:'7mm' for k in ['top','bottom','left','right']},print_background=True); b.close()
w=PdfWriter(); w.append(profi); w.append(tmp); w.write(out); os.remove(tmp)
print('Abschnitte',len(secs),'Seiten',len(w.pages))
