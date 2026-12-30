#!/usr/bin/env python3
"""MENUE-Mara-Voss-v2.md -> PDF (A5). Text nur in der .md ändern, dann neu ausführen."""
import os,re,markdown
from playwright.sync_api import sync_playwright
here=os.path.dirname(os.path.abspath(__file__))
src=open(here+'/../profi/muster.py').read()
ic_src=src[src.index('def ic('):src.index("css='''@page")]
exec(ic_src)
C={'blau':'#0b6f9a','grün':'#1b8f55','rot':'#c62f2f','violett':'#7a50b0','orange':'#a85a12'}
G={'Ich bin dran':'#19a7e0','Der Feind handelt':'#ff6a2b','Mir passiert etwas':'#7a50b0'}
text=open(here+'/MENUE-Mara-Voss-v2.md',encoding='utf-8').read()
secs=[]
for block in re.split(r'(?m)^## ',text)[1:]:
    headline,body=block.split('\n',1)
    f=[x.strip() for x in headline.split('|')]
    secs.append(dict(zip(['g','t','i','c','n','u','q'],f),body=body))
menu=''
for g,col in G.items():
    menu+=f'<h2 style="background:{col}">{g}</h2>'
    for k,s in enumerate(secs,1):
        if s['g']==g:
            menu+=f'<a href="#s{k}" style="--c:{C[s["c"]]}">{ic(s["i"],C[s["c"]],6)}<span>{s["q"]}<small>{s["t"]}</small></span><b>{k}</b></a>'
html_secs=''
for k,s in enumerate(secs,1):
    body=re.sub(r'(?m)^(?![-#|\s]|\d+\.)(.*\S)\n(?=(- |\d+\. ))',r'\1\n\n',s['body'])
    inner=markdown.markdown(body,extensions=['tables','sane_lists'])
    parts=re.split(r'(?=<h3>)',inner)
    inner=''.join(f'<div class="b">{p}</div>' for p in parts if p.strip())
    html_secs+=f'''<section id="s{k}" class="{'red' if s['g']=='Der Feind handelt' else ''}" style="--c:{C[s['c']]}">
<header><div><small>{s['g']}</small><h1>{s['t']}</h1></div><em>{k}</em></header>
<div class="key">{ic(s['i'],'#fff',13)}<strong>{s['n']}</strong><span>{s['u']}</span></div>{inner}<a class="back" href="#menu">▲ zurück zum Menü</a></section>'''
css='''*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact}body{font-family:Roboto,sans-serif;font-stretch:condensed;color:#0f1b26;font-size:11.5pt;line-height:1.28}
section{break-before:page}header{background:#0c2233;color:#fff;display:flex;justify-content:space-between;align-items:center;padding:2.5mm 4mm;border-left:4mm solid #19a7e0}
header small{color:#7fd6ff;text-transform:uppercase;letter-spacing:1.5pt;font-size:8.5pt}h1{font-size:19pt;text-transform:uppercase;line-height:1.05}header em{font-style:normal;font-weight:800;font-size:20pt;color:#19a7e0}
.red header{background:#3a1008;border-color:#ff6a2b}.red header small,.red header em{color:#ff9b6b}
.key{display:flex;align-items:center;gap:4mm;background:var(--c);color:#fff;padding:1.5mm 4mm;margin:1.5mm 0}.key strong{font-size:28pt;line-height:1.1}.key span{font-size:11pt}
.b{margin-top:2mm;break-inside:avoid}h3{font-size:11pt;text-transform:uppercase;color:var(--c);border-bottom:.5mm solid var(--c);margin-bottom:1mm}
p{margin:.8mm 0}ul,ol{padding-left:5mm}table{width:100%;border-collapse:collapse;margin:1mm 0;font-size:11pt}th{background:#0c2233;color:#fff;text-align:left;padding:.8mm 1.5mm;font-size:9.5pt;text-transform:uppercase}td{border-bottom:.3mm solid #c5d2dc;padding:.8mm 1.5mm}tr:nth-child(even) td{background:#eef3f7}
.back{display:block;text-align:right;font-size:8.5pt;color:#64727f;text-decoration:none;margin-top:1.5mm}
#menu header{padding:3mm 4mm}#menu h2{color:#fff;font-size:10.5pt;text-transform:uppercase;letter-spacing:1.5pt;padding:.8mm 3mm;margin:1.8mm 0 .5mm}
#menu a{display:flex;align-items:center;gap:3mm;text-decoration:none;color:#0f1b26;padding:.55mm 2mm;border-bottom:.3mm solid #c5d2dc;font-size:11.5pt;line-height:1.1}#menu a span{flex:1}#menu a small{color:#64727f;margin-left:2mm;font-size:8.5pt}#menu a b{font-size:14pt;color:var(--c)}'''
html=f'<!doctype html><meta charset="utf-8"><title>Mara Voss Menü</title><style>{css}</style><section id="menu" style="break-before:auto"><header><div><small>Mara Voss · Fusilier · Lieutenant</small><h1>Was will ich tun?</h1></div></header>{menu}</section>{html_secs}'
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.set_content(html)
    g.pdf(path=here+'/Mara-Voss-Menue-v2.pdf',format='A5',margin={k:'7mm' for k in ['top','bottom','left','right']},print_background=True); b.close()
