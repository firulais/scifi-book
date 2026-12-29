import base64,io,os
from PIL import Image
from playwright.sync_api import sync_playwright
import subprocess,tempfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A=tempfile.mkdtemp()+'/'
for n in ['mara-voss-ausweis','waffe-combi-rifle','waffe-pistole']:
    open(A+n+'.webp','wb').write(subprocess.check_output(['git','show',f'origin/main:bilder/spielkarten/{n}.webp']))
def img(n,w=700):
    im=Image.open(A+n).convert('RGBA'); im.thumbnail((w,w)); b=io.BytesIO(); im.save(b,'PNG')
    return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def ic(p,c='currentColor',s=10):
    P={'move':'<path d="M4 5l7 7-7 7M12 5l7 7-7 7"/>',
    'shoot':'<circle cx="12" cy="12" r="7"/><path d="M12 1v6M12 17v6M1 12h6M17 12h6"/>',
    'eye':'<path d="M2 12s4-6 10-6 10 6 10 6-4 6-10 6S2 12 2 12z"/><circle cx="12" cy="12" r="2.5"/>',
    'dodge':'<path d="M19 6c-8-1-13 3-13 10M2 12l4 5 5-4"/>',
    'cc':'<path d="M5 19L19 5M19 19L5 5M3 16l5 5M21 16l-5 5"/>',
    'reset':'<path d="M19 8a8 8 0 1 0 1 6M20 3v6h-6"/>',
    'jump':'<path d="M3 20h5M16 20h5M5 15C7 4 17 4 19 15M15 12l4 4 3-5"/>',
    'climb':'<path d="M7 2v20M17 2v20M7 7h10M7 12h10M7 17h10"/>',
    'supp':'<path d="M4 12l16-8M4 12h17M4 12l16 8"/><circle cx="4" cy="12" r="2"/>',
    'idle':'<path d="M9 5v14M15 5v14"/>',
    'shield':'<path d="M12 2l8 3v6c0 6-4 9-8 11-4-2-8-5-8-11V5z"/>'}
    return f'<svg viewBox="0 0 24 24" width="{s}mm" height="{s}mm" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{P[p]}</svg>'
css='''@page{size:148mm 210mm;margin:0}*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Roboto,sans-serif;font-stretch:condensed;color:#0f1b26}
.card{width:148mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;padding:5mm;background:#eef3f7}
.head{height:19mm;background:#0c2233;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 6mm;clip-path:polygon(0 0,100% 0,100% 62%,95% 100%,0 100%);border-left:4mm solid #19a7e0}
.head h1{font-size:24pt;text-transform:uppercase;letter-spacing:1.5pt;line-height:1}.head small{display:block;font-size:9pt;color:#7fd6ff;letter-spacing:2pt;text-transform:uppercase;margin-top:1mm}
.no{font-size:20pt;font-weight:800;color:#19a7e0}
.red .head{background:#3a1008;border-color:#ff6a2b}.red .head small,.red .no{color:#ff9b6b}.red{background:#fbefea}
.red:before{content:"";position:absolute;inset:0;border:2.5mm solid transparent;border-image:repeating-linear-gradient(45deg,#ff6a2b 0 3mm,#3a1008 3mm 6mm) 9}
.flow{display:flex;gap:1.5mm;margin:3mm 0}.flow span{flex:1;background:#0c2233;color:#fff;font-weight:700;font-size:10pt;text-align:center;padding:2mm 0;clip-path:polygon(0 0,90% 0,100% 50%,90% 100%,0 100%,8% 50%);text-transform:uppercase}.flow span.f{background:#ff6a2b}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm}
.tile{background:#fff;height:37mm;padding:3mm;position:relative;clip-path:polygon(4mm 0,100% 0,100% calc(100% - 4mm),calc(100% - 4mm) 100%,0 100%,0 4mm);border-bottom:1.5mm solid var(--c)}
.tile .t{display:flex;align-items:center;gap:2mm;color:var(--c);font-weight:800;font-size:13pt;text-transform:uppercase}
.tile .n{font-size:35pt;font-weight:900;line-height:1.1;text-align:center;margin-top:1mm}.tile .n i{font-size:14pt;font-style:normal}
.tile .d{font-size:10pt;text-align:center;color:#46586a}
.band{margin:3mm 0 2mm;font-weight:800;font-size:11pt;text-transform:uppercase;letter-spacing:2pt;border-bottom:.8mm solid #0c2233}
.long{display:grid;grid-template-columns:1fr 1fr 1fr;gap:2.5mm}.long .tile{height:34mm}.long .t{font-size:10pt}.long .n{font-size:25pt}
.hero{height:72mm;margin-top:2mm;display:flex;gap:3mm}.hero img{width:72mm;height:72mm;object-fit:cover;clip-path:polygon(6mm 0,100% 0,100% calc(100% - 6mm),calc(100% - 6mm) 100%,0 100%,0 6mm)}
.role{flex:1;display:flex;flex-direction:column;justify-content:space-between}.tag{background:#fff;border-left:2mm solid #19a7e0;padding:3mm;font-size:11pt}.tag b{display:block;font-size:17pt;text-transform:uppercase;line-height:1.05}
.stats{display:grid;grid-template-columns:repeat(5,1fr);gap:1.5mm;margin-top:3mm}
.hex{background:#0c2233;color:#fff;text-align:center;height:27mm;padding-top:4mm;clip-path:polygon(50% 0,100% 22%,100% 78%,50% 100%,0 78%,0 22%)}.hex b{display:block;font-size:24pt;line-height:1}.hex span{font-size:8.5pt;color:#7fd6ff;text-transform:uppercase;display:block}
.minor{display:flex;justify-content:space-around;font-size:10pt;margin:1.5mm 0}
.w{background:#fff;margin-bottom:2mm;display:flex;align-items:center;gap:2mm;padding:1mm 2mm;height:22mm}
.w img{width:24mm;height:20mm;object-fit:contain}.w .b{flex:1}.w h3{font-size:11pt;text-transform:uppercase}
.r{display:flex;height:13mm;margin-top:1mm}.r div{text-align:center;border-right:.5mm solid #fff;font-size:7.5pt;line-height:1.1;display:flex;flex-direction:column;justify-content:center}.r b{font-size:17pt;line-height:1}
.g{background:#7ee0a0}.y{background:#ffd36b}.o{background:repeating-linear-gradient(45deg,#f5a08a 0 1.5mm,#f8b7a6 1.5mm 3mm)}.x{background:#d5dbe0}
.dice{display:grid;grid-template-columns:1fr 1fr 1fr;gap:2mm}.die{background:#0c2233;color:#fff;text-align:center;padding:3mm 1mm;font-size:9.5pt}.die b{display:block;font-size:17pt;color:#7fd6ff;text-transform:uppercase}
.warn{margin-top:3mm;background:#3a1008;color:#fff;padding:3mm 4mm;font-size:11pt;border-left:4mm solid #ff6a2b}
'''
def head(t,s,n): return f'<div class="head"><div><h1>{t}</h1><small>{s}</small></div><div class="no">{n}</div></div>'
def tile(i,name,c,num,d): return f'<div class="tile" style="--c:{c}"><div class="t">{ic(i,s=9)}{name}</div><div class="n">{num}</div><div class="d">{d}</div></div>'
def bar(cells): return '<div class="r">'+''.join(f'<div class="{k}" style="flex:{f}"><b>{v}</b>{l}</div>' for k,f,v,l in cells)+'</div>'
def weap(img_,name,cells): return f'<div class="w"><img src="{img(img_,400)}"><div class="b"><h3>{name}</h3>{bar(cells)}</div></div>'
c1='<section class="card">'+head('Mara Voss','PanOceania · Fusilier · Lieutenant','1/3')+f'''
<div class="hero"><img src="{img('mara-voss-ausweis.webp',900)}"><div class="role">
<div class="tag"><b>Der Anker</b>Halte Stellung. Schütze Denis.</div>
<div class="tag">{ic('shield','#19a7e0',9)}<b>An die Mauer!</b>Deckung: Gegner −3</div>
<div class="tag"><b>★ Lieutenant</b>+1 eigener Befehl.<br>Fällt sie, wackelt dein Team.</div></div></div>
<div class="stats">'''+''.join(f'<div class="hex"><span>{a}</span><b>{b}</b><span>{d}</span></div>' for a,b,d in [('MOV','10<small>/10</small>','cm'),('BS','12','Schuss'),('PH','10','Körper'),('WIP','12','Kopf'),('ARM','1','Panzer')])+'''</div>
<div class="minor"><span>CC <b>13</b></span><span>BTS <b>0</b></span><span>VITA <b>1</b></span><span>S <b>2</b></span><span>10 Pkt · 0 SWC</span></div>
<div class="band">Würfle diese Zahl oder weniger · W20</div>'''+\
weap('waffe-combi-rifle.webp','Combi Rifle · 3 Würfel',[('g',2,'15','0–40 cm'),('y',2,'9','40–80'),('o',2,'6','80–120'),('x',1,'✕','weiter')])+\
weap('waffe-pistole.webp','Pistole · 2 Würfel',[('g',1,'15','0–20 cm'),('y',1,'12','20–40'),('o',1,'6','40–60'),('x',4,'✕','weiter')])+\
'<div class="minor"><span>Ziel in Deckung: jede Zahl <b>−3</b></span><span>Ziel rettet: ≤ PS+ARM (Gewehr 7, Pistole 9)</span></div></section>'
c2='<section class="card">'+head('Dein Zug','Mara Voss · 2 kurze oder 1 lange Aktion','2/3')+'''<div class="flow"><span>Befehl</span><span>Aktion 1</span><span class="f">Feind reagiert</span><span>Aktion 2</span></div><div class="grid">'''+\
tile('move','Bewegen','#1b8f55','10<i> cm</i>','4″ laufen')+tile('shoot','Schießen','#c62f2f','≤15','bis 40 cm · 3 Würfel')+\
tile('eye','Entdecken','#0b7fa8','≤15','Tarnung aufdecken, bis 20 cm')+tile('dodge','Ausweichen','#7a50b0','≤10','dann 5 cm weg')+\
tile('cc','Nahkampf','#a85a12','≤13','nur Base an Base')+tile('idle','Nichts','#64727f','—','stehen bleiben')+\
'</div><div class="band">Lange Aktion = ganzer Befehl</div><div class="long">'+\
tile('jump','Springen','#1b8f55','15<i> cm</i>','über Lücken')+tile('climb','Klettern','#1b8f55','15<i> cm</i>','Wände hoch')+tile('supp','Unterdrücken','#c62f2f','≤12','bis 40 cm · Reaktion 3 Würfel')+\
'</div><div class="minor" style="margin-top:3mm"><span>Nur <b>eines</b> pro Befehl: Schießen · Nahkampf · Ausweichen · Reset</span></div></section>'
c3='<section class="card red">'+head('Reaktion!','Feind handelt · du wählst 1 · kostet nichts','3/3')+'<div class="flow"><span class="f">Sieht Mara ihn?</span><span class="f">Wähle 1</span><span class="f">Beide würfeln</span></div><div class="grid">'+\
tile('shoot','Zurückschießen','#c62f2f','≤15','bis 40 cm · 1 Würfel (gesperrt: 3)')+tile('dodge','Ausweichen','#7a50b0','≤10','dann 5 cm weg')+\
tile('cc','Nahkampf','#a85a12','≤13','nur Base an Base')+tile('eye','Entdecken','#0b7fa8','≤15','bis 20 cm')+\
tile('reset','Reset','#0b7fa8','≤12','gegen Hacker')+tile('idle','Nichts','#64727f','—','versteckt bleiben')+\
'</div><div class="band">Wer gewinnt?</div><div class="dice"><div class="die"><b>Treffer</b>Wurf ≤ deine Zahl</div><div class="die"><b>Höher</b>schlägt niedrigeren Erfolg</div><div class="die"><b>Kritisch</b>genau deine Zahl: schlägt alles</div></div><div class="warn"><b>Mara fällt?</b> Nächster Zug: kein gemeinsamer Befehlspool. Am Zugende neuer Lieutenant.</div></section>'
html=f'<!doctype html><meta charset="utf-8"><title>Mara Voss Muster</title><style>{css}</style>{c1}{c2}{c3}'
open('muster-mara.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.set_content(html); g.pdf(path='Mara-Voss-Muster.pdf',prefer_css_page_size=True,print_background=True); b.close()
