#!/usr/bin/env python3
"""Spielkarten im Entwurfs-Design (dunkle Balken, Sechsecke, Aktionskacheln, Menü).
Quelle: charakterbuch/karten/<figur>.md. Web (docs/spielkarte-<figur>.html) und PDF
entstehen aus demselben HTML. Figuren ohne Datei bauen noch die alten Skripte.

  python3 tools/baue_karten.py        Web, PDF und Vorschaubild (PDF/Bild brauchen Playwright)
"""
import base64, html, io, json, re, shutil, sys, tempfile
from pathlib import Path
import markdown
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools/karten"))
from zuordnung import kurz, pdf_name  # noqa: E402
QUELLEN = ROOT / "charakterbuch/karten"
BILDER = ROOT / "bilder/spielkarten"
ROBOTO = ROOT / "tools/schrift/Roboto.ttf"  # liegt im Repo: gleiches Bild auf Windows und Linux
C = {'blau': '#0b6f9a', 'grün': '#1b8f55', 'rot': '#c62f2f', 'violett': '#7a50b0',
     'orange': '#a85a12', 'grau': '#64727f'}
G = {'Ich bin dran': '#19a7e0', 'Der Feind handelt': '#ff6a2b', 'Mir passiert etwas': '#7a50b0'}
P = {'move': '<path d="M4 5l7 7-7 7M12 5l7 7-7 7"/>',
     'shoot': '<circle cx="12" cy="12" r="7"/><path d="M12 1v6M12 17v6M1 12h6M17 12h6"/>',
     'eye': '<path d="M2 12s4-6 10-6 10 6 10 6-4 6-10 6S2 12 2 12z"/><circle cx="12" cy="12" r="2.5"/>',
     'dodge': '<path d="M19 6c-8-1-13 3-13 10M2 12l4 5 5-4"/>',
     'cc': '<path d="M5 19L19 5M19 19L5 5M3 16l5 5M21 16l-5 5"/>',
     'reset': '<path d="M19 8a8 8 0 1 0 1 6M20 3v6h-6"/>',
     'jump': '<path d="M3 20h5M16 20h5M5 15C7 4 17 4 19 15M15 12l4 4 3-5"/>',
     'climb': '<path d="M7 2v20M17 2v20M7 7h10M7 12h10M7 17h10"/>',
     'supp': '<path d="M4 12l16-8M4 12h17M4 12l16 8"/><circle cx="4" cy="12" r="2"/>',
     'idle': '<path d="M9 5v14M15 5v14"/>',
     'shield': '<path d="M12 2l8 3v6c0 6-4 9-8 11-4-2-8-5-8-11V5z"/>'}


def ic(p, c='currentColor', s=10):
    return (f'<svg viewBox="0 0 24 24" width="{s}mm" height="{s}mm" fill="none" stroke="{c}" '
            f'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{P[p]}</svg>')


def bild(name, px):
    pfad = ROOT / name if '/' in name else BILDER / f"{name}.webp"
    if not pfad.exists():  # ohne Bild: durchsichtig, die Karte entsteht trotzdem
        return 'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'
    im = Image.open(pfad).convert('RGBA'); im.thumbnail((px, px))
    b = io.BytesIO(); im.save(b, 'WEBP', quality=86)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()


def lies(pfad):
    text = pfad.read_text(encoding='utf-8')
    pos = text.index('\n## ')
    bloecke, akt = {}, None
    for z in text[:pos].splitlines():
        if z.startswith('@'):
            akt = z[1:].strip(); bloecke[akt] = []
        elif akt and ':' in z:
            k, v = z.split(':', 1); bloecke[akt].append((k.strip(), v.strip()))
    menue = []
    for block in re.split(r'(?m)^## ', text[pos:])[1:]:
        kopf, body = block.split('\n', 1)
        menue.append(dict(zip(['g', 't', 'en', 'i', 'c', 'n', 'u', 'q', 'hx', 'badge', 'pic'],
                              [x.strip() for x in kopf.split('|')]), body=body))
    return bloecke, menue


def alle(liste, k):
    return [v for kk, v in liste if kk == k]


def eins(liste, k):
    return (alle(liste, k) or [''])[0]


def teile(v):
    return [x.strip() for x in v.split('|')]


def kopf(titel, unter, nr):
    return (f'<div class="head"><div><h1>{titel}</h1><small>{unter}</small></div>'
            f'<div class="no">{nr}</div></div>')


def kachel(v, lang=False):
    f = teile(v) + ['-'] * 3
    icon, name, en, farbe, zahl, satz, hx, pic = f[:8]
    h = ''
    if hx != '-' and not lang:
        a, b = hx.split(' ', 1); h = f'<div class="mh"><i>{a}</i>{b}</div>'
    w = f'<img class="wp" src="{bild(pic, 300)}" alt="">' if pic != '-' else ''
    marke = '' if icon == 'shield' else f'<span class="badge {"l" if lang else ""}">{"LANG" if lang else "KURZ"}</span>'
    return (f'<div class="tile" style="--c:{C[farbe]}"><div class="t"><span>{ic(icon, s=8)}</span>'
            f'<div>{name}<small>{en}</small></div></div>{h}<div class="n">{zahl}</div>'
            f'<div class="d">{satz}</div>{marke}{w}</div>')


KURZWORT = {'CC': 'Nahkampf', 'BTS': 'Schutz', 'VITA': 'Leben', 'STR': 'Struktur', 'S': 'Größe',
            'Pkt': 'Punkte', 'SWC': 'Spezial'}


def nebenwerte(zeile):
    """„CC 13 · … · 0,5 SWC“ als zweite, etwas niedrigere Reihe wie MOV bis ARM."""
    felder = ''
    for teil in zeile.split('·'):
        a, b = teil.split()
        name, zahl = (a, b) if a in KURZWORT else (b, a)
        felder += f'<div class="hex"><span>{name}</span><b>{zahl}</b><span>{KURZWORT[name]}</span></div>'
    return f'<div class="stats neben">{felder}</div>'


def karten(b, stempel):
    k, z, r = b['Kopf'], b['Zug'], b['Reaktion']
    rollen = ''
    for v in alle(k, 'Rolle'):
        f = teile(v)
        rollen += f'<div class="tag">{ic(f[2], "#19a7e0", 8) if len(f) > 2 else ""}<b>{f[0]}</b>{f[1]}</div>'
    werte = ''.join('<div class="hex"><span>{}</span><b>{}</b><span>{}</span></div>'.format(*teile(v))
                    for v in alle(k, 'Wert'))
    waffen = ''
    for v in alle(k, 'Waffe'):
        pic, name, zellen = teile(v)
        balken = ''
        for zelle in zellen.split(';'):
            farbe, breite, zahl, text = zelle.split(None, 3)
            balken += f'<div class="{farbe}" style="flex:{breite}"><b>{zahl}</b>{text}</div>'
        foto = '' if pic == '-' else f'<img src="{bild(pic, 400)}" alt="">'
        waffen += (f'<div class="w">{foto}<div class="wb"><h3>{name}</h3>'
                   f'<div class="r">{balken}</div></div></div>')
    k1 = ('<section class="card" id="karte-1">' + kopf(eins(k, 'Name'), eins(k, 'Unterzeile'), '1/3')
          + f'<div class="hero"><img src="{bild(eins(k, "Ausweis"), 900)}" alt="{eins(k, "Name")}">'
          f'<div class="role">{rollen}</div></div><div class="stats">{werte}</div>'
          f'{nebenwerte(eins(k, "Klein"))}'
          '<div class="band">Würfle diese Zahl oder weniger · W20</div>'
          f'{waffen}<div class="minor">{eins(k, "Fuß")}</div><div class="stand">'
          f'{" · ".join(x for x in (kurz(eins(k, "Listen").split(";")), stempel) if x)}</div></section>')
    k2 = ('<section class="card" id="karte-2">' + kopf(eins(z, 'Titel'), eins(z, 'Unterzeile'), '2/3')
          + '<div class="flow"><span>Befehl</span><span>Aktion 1</span><span class="f">Feind reagiert</span>'
          '<span>Aktion 2</span></div><div class="grid">' + ''.join(map(kachel, alle(z, 'Kachel')))
          + '</div><div class="band">Lange Aktion = ganzer Befehl</div><div class="long">'
          + ''.join(kachel(v, True) for v in alle(z, 'Lang'))
          + f'</div><div class="minor">{eins(z, "Fuß")}</div></section>')
    k3 = ('<section class="card red" id="karte-3">' + kopf(eins(r, 'Titel'), eins(r, 'Unterzeile'), '3/3')
          + '<div class="flow">' + ''.join(f'<span class="f">{s.strip()}</span>' for s in eins(r, 'Schritte').split(';'))
          + '</div><div class="grid">' + ''.join(map(kachel, alle(r, 'Kachel')))
          + f'</div><div class="band">{eins(r, "Band")}</div><div class="warn">{eins(r, "Warnung")}</div></section>')
    return k1 + k2 + k3


def menue(name, secs):
    badge = lambda s: '' if s['badge'] == '-' else f'<mark class="{s["badge"]}">{s["badge"]}</mark>'
    liste = ''
    for g, col in G.items():
        liste += f'<h2 style="background:{col}">{g}</h2>'
        for n, s in enumerate(secs, 1):
            if s['g'] == g:
                liste += (f'<a href="#s{n}" style="--c:{C[s["c"]]}">{ic(s["i"], C[s["c"]], 5.5)}'
                          f'<span>{s["q"]}<small>{s["en"]}</small></span>{badge(s)}<b>{n}</b></a>')
    out = (f'<section class="m" id="menu"><header><div><small>{name}</small><h1>Was will ich tun?</h1>'
           f'</div></header>{liste}</section>')
    for n, s in enumerate(secs, 1):
        body = re.sub(r'(?m)^(?![-#|\s]|\d+\.)(.*\S)\n(?=(- |\d+\. ))', r'\1\n\n', s['body'])
        inner = markdown.markdown(body, extensions=['tables', 'sane_lists'])
        inner = ''.join(f'<div class="b">{p}</div>' for p in re.split(r'(?=<h3>)', inner) if p.strip())
        hx = '' if s['hx'] == '-' else '<div class="hx"><i>{}</i>{}</div>'.format(*s['hx'].split(':'))
        pic = '' if s['pic'] == '-' else f'<img class="pic" src="{bild(s["pic"], 600)}" alt="">'
        out += (f'<section id="s{n}" class="m{" red2" if s["g"] == "Der Feind handelt" else ""}" style="--c:{C[s["c"]]}">'
                f'<header>{ic(s["i"], "#fff", 11)}<div><small>{s["g"]} · Nr. {n}</small><h1>{s["t"]}</h1>'
                f'<u>{s["en"]}</u></div>{hx}</header><div class="key"><strong>{s["n"]}</strong>'
                f'<span>{s["u"]}</span>{badge(s)}</div>{pic}{inner}'
                '<a class="back" href="#menu">▲ zurück zum Menü</a></section>')
    return out


CSS = '''*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:KartenRoboto,Roboto,sans-serif;font-stretch:condensed;color:#0f1b26;line-height:1.25}
.card{width:148mm;height:209.8mm;position:relative;overflow:hidden;break-after:page;padding:5mm;background:#eef3f7;line-height:normal}
.head{height:19mm;background:#0c2233;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 6mm;clip-path:polygon(0 0,100% 0,100% 62%,95% 100%,0 100%);border-left:4mm solid #19a7e0}
.head h1{font-size:24pt;text-transform:uppercase;letter-spacing:1.5pt;line-height:1}.head small{display:block;font-size:9pt;color:#7fd6ff;letter-spacing:2pt;text-transform:uppercase;margin-top:1mm}
.no{font-size:20pt;font-weight:800;color:#19a7e0}
.red .head{background:#3a1008;border-color:#ff6a2b}.red .head small,.red .no{color:#ff9b6b}.card.red{background:#fbefea}
.red.card:before{content:"";position:absolute;inset:0;border:2.5mm solid transparent;border-image:repeating-linear-gradient(45deg,#ff6a2b 0 3mm,#3a1008 3mm 6mm) 9;pointer-events:none}
.flow{display:flex;gap:1.5mm;margin:2mm 0}.flow span{flex:1;background:#0c2233;color:#fff;font-weight:700;font-size:10pt;text-align:center;padding:2mm 0;clip-path:polygon(0 0,90% 0,100% 50%,90% 100%,0 100%,8% 50%);text-transform:uppercase}.flow span.f{background:#ff6a2b}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:2mm}
.tile{background:#fff;height:30mm;padding:2mm 2.5mm;position:relative;clip-path:polygon(4mm 0,100% 0,100% calc(100% - 4mm),calc(100% - 4mm) 100%,0 100%,0 4mm);border-bottom:1.5mm solid var(--c)}
.tile .t{display:flex;align-items:center;gap:2mm;color:var(--c);font-weight:800;font-size:12pt;text-transform:uppercase;padding-right:13mm;line-height:1}.tile .t small{display:block;font-size:8.5pt;font-weight:500;color:#46586a;text-transform:none}
.tile .n{font-size:27pt;font-weight:900;line-height:1.1;text-align:center;margin-top:1mm}.tile .d{font-size:9.5pt;text-align:center;color:#46586a}
.mh{position:absolute;right:1.5mm;top:1mm;width:12mm;height:13.5mm;background:#0c2233;color:#fff;text-align:center;padding-top:2.2mm;clip-path:polygon(50% 0,100% 22%,100% 78%,50% 100%,0 78%,0 22%);font-size:12pt;font-weight:900;line-height:1}.mh i{display:block;font-style:normal;font-size:6.5pt;color:#7fd6ff;font-weight:600}
.badge{position:absolute;left:2.5mm;bottom:1mm;font-size:7.5pt;font-weight:800;border:.3mm solid #0c2233;padding:0 1.2mm;border-radius:1mm}.badge.l{background:#0c2233;color:#fff}
.tile .wp{position:absolute;right:1.5mm;bottom:.8mm;width:15mm;height:11mm;object-fit:contain}
.band{margin:2.5mm 0 1.5mm;font-weight:800;font-size:11pt;text-transform:uppercase;letter-spacing:2pt;border-bottom:.8mm solid #0c2233}
.long{display:grid;grid-template-columns:repeat(4,1fr);gap:1.5mm}.long .tile{height:31mm;padding:2mm 1mm}.long .t{font-size:9pt;padding:0;gap:1mm}.long .t small{font-size:7pt}.long .t svg{width:5mm;height:5mm}.long .n{font-size:21pt}.long .d{font-size:8.5pt}
.hero{height:64mm;margin-top:2mm;display:flex;gap:3mm}.hero img{width:64mm;height:64mm;object-fit:cover;clip-path:polygon(6mm 0,100% 0,100% calc(100% - 6mm),calc(100% - 6mm) 100%,0 100%,0 6mm)}
.role{flex:1;display:flex;flex-direction:column;justify-content:space-between}.tag{background:#fff;border-left:2mm solid #19a7e0;padding:2.5mm 3mm;font-size:11pt}.tag b{display:block;font-size:16pt;text-transform:uppercase;line-height:1.05}
.stats{display:grid;grid-template-columns:repeat(5,1fr);gap:1.5mm;margin-top:3mm}
.hex{background:#0c2233;color:#fff;text-align:center;height:27mm;padding-top:4mm;clip-path:polygon(50% 0,100% 22%,100% 78%,50% 100%,0 78%,0 22%)}.hex b{display:block;font-size:24pt;line-height:1}.hex span{font-size:8.5pt;color:#7fd6ff;text-transform:uppercase;display:block}
.neben{grid-template-columns:repeat(6,1fr);margin-top:1.5mm}.neben .hex{height:20mm;padding-top:3.2mm;background:#19384f}.neben .hex b{font-size:18pt;line-height:1.1}.neben .hex span{font-size:8pt}
.minor{text-align:center;font-size:10pt;margin:1.5mm 0}
.w{background:#fff;margin-bottom:2mm;display:flex;align-items:center;gap:2mm;padding:1mm 2mm;height:22mm}
.w img{width:24mm;height:20mm;object-fit:contain}.wb{flex:1}.w h3{font-size:11pt;text-transform:uppercase}
.r{display:flex;height:13mm;margin-top:1mm}.r div{text-align:center;border-right:.5mm solid #fff;font-size:7.5pt;line-height:1.1;display:flex;flex-direction:column;justify-content:center}.r b{font-size:17pt;line-height:1}
.g{background:#7ee0a0}.y{background:#ffd36b}.o{background:repeating-linear-gradient(45deg,#f5a08a 0 1.5mm,#f8b7a6 1.5mm 3mm)}.x{background:#d5dbe0}
.warn{margin-top:2mm;background:#3a1008;color:#fff;padding:3mm 4mm;font-size:11pt;border-left:4mm solid #ff6a2b}
.stand{position:absolute;right:5mm;bottom:1.5mm;font-size:6pt;color:#64727f}
.m{font-size:11.5pt}.m header{background:#0c2233;color:#fff;display:flex;align-items:center;gap:3.5mm;padding:2mm 3mm;border-left:4mm solid #19a7e0;min-height:21mm}.m header>div:nth-of-type(1){flex:1}
.m header small{color:#7fd6ff;text-transform:uppercase;letter-spacing:1.2pt;font-size:8pt}.m h1{font-size:17pt;text-transform:uppercase;line-height:1.05}.m u{text-decoration:none;font-size:10pt;color:#b9d3e3}
.hx{width:18mm;height:20mm;background:#19384f;text-align:center;padding-top:4mm;font-size:17pt;font-weight:900;line-height:1;clip-path:polygon(50% 0,100% 22%,100% 78%,50% 100%,0 78%,0 22%)}.hx i{display:block;font-style:normal;font-size:8pt;color:#7fd6ff}
.red2 header{background:#3a1008;border-color:#ff6a2b}.red2 header small{color:#ff9b6b}.red2 .hx{background:#5e2214}
.key{display:flex;align-items:center;gap:4mm;background:var(--c);color:#fff;padding:1mm 4mm;margin:1.2mm 0}.key strong{font-size:25pt;line-height:1.15}.key span{font-size:11pt;flex:1}
mark{font-size:8pt;font-weight:800;border:.3mm solid #0c2233;border-radius:1mm;padding:0 1.5mm;background:#fff;color:#0c2233}mark.LANG{background:#0c2233;color:#fff}.key mark{border-color:#fff}
.pic{display:block;height:36mm;width:100%;object-fit:contain;margin-bottom:.5mm}
.b{margin-top:1.5mm;break-inside:avoid}.m h3{font-size:10.5pt;text-transform:uppercase;color:var(--c);border-bottom:.5mm solid var(--c);margin-bottom:.8mm}
.m p{margin:.6mm 0}.m ul,.m ol{padding-left:5mm}.m table{width:100%;border-collapse:collapse;margin:.8mm 0;font-size:11pt}.m th{background:#0c2233;color:#fff;text-align:left;padding:.6mm 1.5mm;font-size:9pt;text-transform:uppercase}.m td{border-bottom:.3mm solid #c5d2dc;padding:.6mm 1.5mm}.m tr:nth-child(even) td{background:#eef3f7}
.back{display:block;text-align:right;font-size:8pt;color:#64727f;text-decoration:none;margin-top:1mm}
#menu header{min-height:0;padding:2.5mm 4mm}#menu h2{color:#fff;font-size:10pt;text-transform:uppercase;letter-spacing:1.5pt;padding:.6mm 3mm;margin:1.5mm 0 .3mm}
#menu h2{break-after:avoid}#menu a{break-inside:avoid;display:flex;align-items:center;gap:2.5mm;text-decoration:none;color:#0f1b26;padding:.45mm 1.5mm;border-bottom:.3mm solid #c5d2dc;font-size:11pt;line-height:1.05}#menu a span{flex:1}#menu a small{color:#64727f;margin-left:2mm;font-size:8pt}#menu a b{font-size:12.5pt;color:var(--c);width:7mm;text-align:right}'''
BILDSCHIRM = '''@media screen{body{width:148mm;margin:0 auto;padding:2mm 0}html{background:#2b3742}
section{margin:0 0 4mm}.m{background:#fff;padding:4mm}
.leiste{display:flex;gap:2mm;margin:0 0 3mm}.leiste a{flex:1;background:#0c2233;color:#fff;text-align:center;text-decoration:none;font-weight:700;padding:3mm 0;font-size:11pt}}
@media print{.leiste{display:none}}
.eingebettet .leiste{display:none}'''
# Im Fenster der Missionsseite: ohne Kopfleiste, Wischen blättert von Karte zu Karte.
WISCHEN = '''<script>if(window.parent!==window){document.documentElement.classList.add('eingebettet');
let x,y;addEventListener('touchstart',e=>{x=e.touches[0].clientX;y=e.touches[0].clientY},{passive:true});
addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-x,dy=e.changedTouches[0].clientY-y;
if(Math.abs(dx)<60||Math.abs(dx)<1.5*Math.abs(dy))return;
const s=[...document.querySelectorAll('.card,#menu')],o=s.map(c=>c.getBoundingClientRect().top+scrollY);
let i=0;o.forEach((t,n)=>{if(t<=scrollY+50)i=n});
scrollTo({top:o[Math.max(0,Math.min(s.length-1,i+(dx<0?1:-1)))],behavior:'smooth'})},{passive:true})}</script>'''


def schrift():
    """Gleiche Schrift am Handy wie im PDF (eingebettet, falls auf diesem Rechner vorhanden)."""
    if not ROBOTO.exists():
        return ''
    from fontTools import subset
    opt = subset.Options(); opt.flavor = 'woff'
    f = subset.load_font(str(ROBOTO), opt)
    s = subset.Subsetter(opt)
    s.populate(unicodes=list(range(32, 0x180)) + [0x2013, 0x2014, 0x2019, 0x201c, 0x201e, 0x2022,
               0x2026, 0x2032, 0x2033, 0x2192, 0x2212, 0x2264, 0x2265, 0x25b2, 0x2605, 0x2715])
    s.subset(f); b = io.BytesIO(); subset.save_font(f, b, opt)
    return ("@font-face{font-family:KartenRoboto;font-weight:100 900;font-stretch:75% 100%;src:url(data:font/woff;base64,"
            + base64.b64encode(b.getvalue()).decode() + ") format('woff')}")


def quellen():
    return sorted(QUELLEN.glob('*.md')) if QUELLEN.exists() else []


def seite(pfad, stempel, font):
    b, secs = lies(pfad)
    name = eins(b['Kopf'], 'Name')
    pdf = pdf_name(name, pfad.stem)
    missionen = kurz(eins(b['Kopf'], 'Listen').split(';'))
    titel = f'{name} — Spielkarten' + (f' ({missionen})' if missionen else '')
    nr = eins(b['Kopf'], 'Nr')
    return (f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=580"><title>{html.escape(titel)}</title>'
            f'<style>{font}{CSS}{BILDSCHIRM}</style></head><body>'
            f'<nav class="leiste"><a href="charaktere.html{"#figur-" + nr if nr else ""}">← Charaktere</a><a href="#menu">Was will ich tun?</a>'
            + (f'<a href="pdf/{pdf}" download>PDF</a>' if (ROOT / "docs/pdf" / pdf).exists() else '') + '</nav>'
            + karten(b, stempel) + menue(name, secs) + WISCHEN + '</body></html>'), name, pdf


def web_dateien():
    """Skripte und Seiten für die Karten auf der Missionsseite nach docs/ legen."""
    for name, ziel in (("listen.js", "assets/listen.js"), ("listen.css", "assets/listen.css"),
                       ("sw.js", "sw.js"), ("drucken.html", "drucken.html")):
        shutil.copyfile(ROOT / "tools/karten/web" / name, ROOT / "docs" / ziel)


def baue_web():
    """Nur die HTML-Seiten; Stempel = der des letzten PDF-Baus."""
    web_dateien()
    stand = json.loads((ROOT / "docs/pdf/STAND.json").read_text(encoding="utf-8"))
    font = schrift()
    for q in quellen():
        b, _ = lies(q)
        pdf = pdf_name(eins(b['Kopf'], 'Name'), q.stem)
        zeit = stand.get(pdf, {}).get('zeit')
        h, name, _ = seite(q, f'Stand {zeit}' if zeit else '', font)
        (ROOT / f"docs/spielkarte-{q.stem}.html").write_text(h, encoding="utf-8")
        print(name, "Web")


def main():
    """PDF, Web und Vorschaubild der Karte 1."""
    import sys
    from playwright.sync_api import sync_playwright
    from pypdf import PdfReader
    from stand import STEMPEL, JETZT, DATEI
    font = schrift()
    web_dateien()
    zwischen = Path(tempfile.gettempdir()) / "karte.png"
    wahl = [a for a in sys.argv[1:] if not a.startswith('--')]  # z. B. esteban-ibarra
    nur_web = '--nur-web' in sys.argv
    for q in quellen():
        if wahl and q.stem not in wahl:
            continue
        h, name, pdf = seite(q, '' if nur_web else STEMPEL, font)
        (ROOT / f"docs/spielkarte-{q.stem}.html").write_text(h, encoding="utf-8")
        ziel = ROOT / "docs/pdf" / pdf
        with sync_playwright() as p:
            br = p.chromium.launch(); g = br.new_page(device_scale_factor=2)
            g.set_content(h)
            g.evaluate("document.fonts.ready")
            ueber = g.evaluate("[...document.querySelectorAll('.card')].map(c=>Math.round(Math.max(...[...c.children]"
                               ".filter(x=>x.className!='stand').map(x=>x.getBoundingClientRect().bottom))-c.getBoundingClientRect().bottom))")
            assert max(ueber) <= 0, f"{name}: Karte läuft über {ueber}"
            g.locator('#karte-1').screenshot(path=str(zwischen))
            if not nur_web:
                g.emulate_media(media='print')
                # Übersichtskarten randlos, Menü und Detailkarten mit Rand (@page je Abschnitt)
                g.add_style_tag(content="@page{size:148mm 210mm;margin:7mm}@page karte{margin:0}"
                                        ".card{page:karte}.m{break-before:page}.card:last-of-type{break-after:auto}")
                g.pdf(path=str(ziel), prefer_css_page_size=True, print_background=True)
            br.close()
        im = Image.open(zwischen).convert('RGB'); im.thumbnail((900, 1300))
        im.save(ROOT / f"docs/assets/img/spielkarten/karte-{q.stem}.webp", quality=88)
        if nur_web:
            print(name, "Web")
            continue
        # die Seite noch einmal schreiben: jetzt gibt es das PDF und den Link dazu
        (ROOT / f"docs/spielkarte-{q.stem}.html").write_text(seite(q, STEMPEL, font)[0], encoding="utf-8")
        stand = json.loads(DATEI.read_text(encoding="utf-8"))
        stand[pdf] = {"seiten": len(PdfReader(ziel).pages), "zeit": JETZT,
                      "mb": f"{ziel.stat().st_size / 1e6:.1f}".replace('.', ',')}
        DATEI.write_text(json.dumps(stand, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(name, stand[pdf])


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(ROOT / "tools"))
    main()
