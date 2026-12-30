import os,subprocess
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
src=open('muster.py').read()
src=src.split("def head(t,s,n)")[0]
src=src.replace("['mara-voss-ausweis','waffe-combi-rifle','waffe-pistole']","['osshae-ausweis','waffe-missile-launcher','waffe-assault-pistol','waffe-nahkampf']").replace("os.path.abspath(__file__)","here+'/x'")
exec(src)
css+='''.head{border-color:#35c98a}.head small{color:#8ff0c4}.no{color:#35c98a}.tag{border-color:#35c98a;font-size:10.5pt;padding:2mm 3mm}.tag b{font-size:14pt}
.hex span{color:#8ff0c4}
.skills{display:grid;grid-template-columns:1fr 1fr;gap:1.2mm;margin-top:1.5mm}.skills div{background:#fff;border-left:1.5mm solid #35c98a;padding:1mm 2mm;font-size:9pt;line-height:1.15}.skills b{display:block;font-size:10pt}
.w{height:19.5mm;margin-bottom:1.2mm}.w img{height:17mm}.band{margin:2mm 0 1.5mm}.stats{margin-top:2mm}.hero{height:46mm}.hero img{width:46mm;height:46mm}
.tile{height:30mm;padding:2mm 2.5mm}.tile .t{font-size:12pt;padding-right:13mm;line-height:1}.tile .t small{display:block;font-size:8.5pt;font-weight:500;color:#46586a;text-transform:none}
.tile .n{font-size:27pt;margin-top:1mm}.tile .d{font-size:9.5pt}
.mh{position:absolute;right:1.5mm;top:1mm;width:12mm;height:13.5mm;background:#0c2233;color:#fff;text-align:center;padding-top:2.2mm;clip-path:polygon(50% 0,100% 22%,100% 78%,50% 100%,0 78%,0 22%);font-size:12pt;font-weight:900;line-height:1}.mh i{display:block;font-style:normal;font-size:6.5pt;color:#8ff0c4;font-weight:600}
.badge{position:absolute;left:2.5mm;bottom:1mm;font-size:7.5pt;font-weight:800;border:.3mm solid #0c2233;padding:0 1.2mm;border-radius:1mm}.badge.l{background:#0c2233;color:#fff}
.tile .wp{position:absolute;right:1.5mm;bottom:.8mm;width:15mm;height:11mm;object-fit:contain}
.long .tile{height:28.5mm}.long .t{font-size:10pt}.long .n{font-size:21pt}.long .d{padding-left:9mm}.long .d{padding-left:9mm}.flow{margin:2mm 0}.grid,.long{gap:2mm}'''
def head(t,s,n): return f'<div class="head"><div><h1>{t}</h1><small>{s}</small></div><div class="no">{n}</div></div>'
def tile(i,name,en,c,num,d,stat=None,long=False,wp=None):
    h=f'<div class="mh"><i>{stat[0]}</i>{stat[1]}</div>' if stat else ''
    w=f'<img class="wp" src="{img(wp,300)}">' if wp else ''
    return f'<div class="tile" style="--c:{c}"><div class="t"><span>{ic(i,s=8)}</span><div>{name}<small>{en}</small></div></div>{h}<div class="n">{num}</div><div class="d">{d}</div>{"" if i=="shield" else '<span class="badge '+('l' if long else '')+'">'+('LANG' if long else 'KURZ')+'</span>'}{w}</div>'
def bar(cells): return '<div class="r">'+''.join(f'<div class="{k}" style="flex:{f}"><b>{v}</b>{l}</div>' for k,f,v,l in cells)+'</div>'
def weap(im,name,cells): return f'<div class="w"><img src="{img(im,400)}"><div class="b"><h3>{name}</h3>{bar(cells)}</div></div>'
G,R,T,V,O,Gr='#1b8f55','#c62f2f','#0b7fa8','#7a50b0','#a85a12','#64727f'
c1='<section class="card">'+head('Osshae','Shasvastii · Noctifer · LI','1/3')+f'''<div class="hero"><img src="{img('osshae-ausweis.webp',900)}"><div class="role">
<div class="tag"><b>Der Schatten</b>Warte. Ein sicherer Schuss.</div><div class="tag"><b>Getarnt starten</b>Als Marker oder versteckt.</div><div class="tag"><b>Licht schmerzt</b>Geduld ist auch eine Waffe.</div></div></div><div class="stats">'''+''.join(f'<div class="hex"><span>{a}</span><b>{b}</b><span>{d}</span></div>' for a,b,d in [('MOV','4-4','Inch'),('BS','12','Schuss'),('PH','10','Körper'),('WIP','13','Kopf'),('ARM','1','Panzer')])+'''</div>
<div class="minor"><span>CC <b>15</b></span><span>BTS <b>3</b></span><span>VITA <b>1</b></span><span>S <b>2</b></span><span>30 Pkt · 1,5 SWC</span></div>
<div class="skills"><div><b>Camouflage</b>Marker: erst entdecken, dann beschießen.</div><div><b>Mimetism −6</b>Feind zielt und entdeckt mit −6.</div><div><b>Surprise Attack −3</b>Angriff aus Marker: Ziel würfelt −3.</div><div><b>X-Visor</b>Abzüge für Entfernung kleiner, unten eingerechnet.</div><div><b>Stealth</b>Bewegen: Reaktion nur, wer ihn sieht.</div><div><b>Dogged</b>Bewusstlos? Bis Zugende weiter handeln.</div><div><b>Courage</b>Nervenprobe darf automatisch gelingen.</div><div><b>Shasvastii</b>Bewusstlos: darf zum Embryo werden.</div></div>
<div class="band">Würfle diese Zahl oder weniger · W20</div>'''+\
weap('waffe-missile-launcher.webp','Missile Launcher · 1 Würfel',[('y',1,'12','0–8″'),('y',2,'12','8–24″'),('g',2,'15','24–40″'),('y',3,'12','40–96″')])+\
weap('waffe-assault-pistol.webp','Assault Pistol · 4 Würfel',[('g',1,'15','0–8″'),('y',1,'12','8–16″'),('o',1,'9','16–24″'),('x',5,'✕','weiter')])+\
'<div class="minor"><span>Ziel in Deckung: <b>−3</b></span><span>Ziel rettet: ML PS 6 + halbe ARM, 3× · Pistole PS 7 + ARM</span></div><div class="minor" style="font-size:8pt;margin:0"><span>Werte: Infinity Army 7.3.0, geprüft 29.12.2026</span></div></section>'
ML='waffe-missile-launcher.webp';AP='waffe-assault-pistol.webp'
c2='<section class="card">'+head('Dein Zug','Osshae · 2 kurze oder 1 lange Aktion','2/3')+'<div class="flow"><span>Order</span><span>Aktion 1</span><span class="f">ARO</span><span>Aktion 2</span></div><div class="grid">'+\
tile('move','Bewegen','Move','#1b8f55','4″','auch als Marker',('MOV','4-4'))+\
tile('eye','Entdecken','Discover',T,'≤16','bis 8″',('WIP','13'))+\
tile('shoot','Missile Launcher','BS Attack',R,'≤15','24–40″ · 1 Würfel',('BS','12'),wp=ML)+\
tile('shoot','Assault Pistol','BS Attack',R,'≤15','bis 8″ · 4 Würfel',('BS','12'),wp=AP)+\
tile('cc','Nahkampf','CC Attack',O,'≤15','nur Base an Base',('CC','15'))+\
tile('dodge','Ausweichen','Dodge',V,'≤10','dann 2″ weg',('PH','10'))+\
tile('reset','Reset','Reset',T,'≤13','gegen Hacker',('WIP','13'))+\
tile('idle','Nichts','Idle',Gr,'—','getarnt warten')+\
'</div><div class="band">Lange Aktion = ganzer Befehl</div><div class="long">'+\
tile('move','Vorsichtig','Cautious Move','#1b8f55','4″','keine ARO',long=True)+\
tile('jump','Springen','Jump','#1b8f55','6″','über Lücken',long=True)+\
tile('climb','Klettern','Climb','#1b8f55','6″','Wände hoch',long=True)+\
'</div><div class="minor"><span>Move, Discover, Idle: frei. Sonst nur <b>eine</b> pro Befehl.<br>Marker weg bei: jedem Würfelwurf, Springen, Klettern, Base an Base.</span></div></section>'
c3='<section class="card red">'+head('Reaktion!','ARO · Feind handelt · du wählst 1','3/3')+'<div class="flow"><span class="f">Sieht Osshae ihn?</span><span class="f">Wähle 1</span><span class="f">Würfeln</span></div><div class="grid">'+\
tile('idle','Nichts','Idle',Gr,'—','getarnt bleiben')+\
tile('dodge','Ausweichen','Dodge',V,'≤10','dann 2″ weg',('PH','10'))+\
tile('shoot','Missile Launcher','BS Attack',R,'≤15','24–40″ · 1 Würfel',('BS','12'),wp=ML)+\
tile('shoot','Assault Pistol','BS Attack',R,'≤15','bis 8″ · 1 Würfel',('BS','12'),wp=AP)+\
tile('cc','Nahkampf','CC Attack',O,'≤15','nur Base an Base',('CC','15'))+\
tile('eye','Entdecken','Discover',T,'≤16','bis 8″',('WIP','13'))+\
tile('reset','Reset','Reset',T,'≤13','gegen Hacker',('WIP','13'))+\
tile('shield','Getroffen','Saving Roll',T,'≤8','gegen Gewehr, Deckung 11',('ARM','1'))+\
'</div><div class="band">Aufgedeckt!</div><div class="warn">Jede Reaktion mit Würfelwurf verrät Osshae: Marker weg, Figur hinstellen. Ebenso, wenn er getroffen oder entdeckt wird.</div></section>'
html=f'<!doctype html><meta charset="utf-8"><title>Osshae Muster</title><style>{css}</style>{c1}{c2}{c3}'
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.set_content(html)
    print('Überlauf:',g.evaluate("[...document.querySelectorAll('.card')].map((c,i)=>[i+1,Math.round(Math.max(...[...c.children].map(x=>x.getBoundingClientRect().bottom))-c.getBoundingClientRect().bottom)])"))
    g.pdf(path='Osshae-Muster.pdf',prefer_css_page_size=True,print_background=True); b.close()
