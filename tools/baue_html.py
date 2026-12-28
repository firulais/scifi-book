#!/usr/bin/env python3
"""Baut die lesbare HTML-Seite aus denselben .md-Dateien wie die PDFs.
SF-K13, Konzept KONZEPT-HTML.md. Keine Veröffentlichung, nur statische Dateien.
"""
import html, json, re, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "army"))
from listen_design import listen_html
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lesezeit import lesezeiten, lesezeit_text
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "html"
IMG = OUT / "assets" / "img"

FARBEN = {
    "PanOceania": "#4da3ff", "Shasvastii": "#57d977", "Nomads": "#ff9f43",
    "O-12": "#ffd166", "Haqqislam": "#2ed3b7", "Yu Jing": "#ff6b6b",
    "JSA": "#ff8fab", "Ariadna": "#c0a062", "Tohaa": "#b388ff",
    "Combined Army": "#e5484d", "ALEPH": "#9ad1ff", "Zivil": "#b8c4ce",
    "Hafen": "#7fb3d5", "Porto Azul": "#7fb3d5",
}

def esc(s): return html.escape(s, quote=True)

# Hierarchie-Namen als Links zum Charakter-Profil (Rinaldo 2026-12-28).
# Generisch aus der Figurenliste (figuren.json): neue Figuren werden automatisch
# verlinkt. Erkannt werden voller Name, Kernname ohne Beiname/Titel, Spitzname
# und eindeutiger Vor-/Nachname allein, längste Form zuerst. Einzelname wird
# nicht verlinkt, wenn er erkennbar eine andere Person meint (fremder Vorname
# vor Nachname, fremder Nachname nach Vorname) oder ein Hauptwort ist
# (Artikel/Possessiv davor, z. B. "im Feld"). Eigener Name fett ohne Link.
HIERARCHIE_TITEL = ("Hauptmann ", "Oberstin ", "Oberst ", "Generalin ",
                    "General ", "Dr. ", "Kommandantin ", "Kommandant ")
HIERARCHIE_STOPVOR = {"im", "in", "sein", "seine", "seinem", "seinen", "ihr",
                      "ihre", "ihrem", "ihren", "der", "die", "das", "dem",
                      "den", "des", "zur", "zum", "von", "mit", "für", "Familie"}

def _figur_kern(name):
    kern = name.split(",")[0].split(" (")[0].strip()
    for titel in HIERARCHIE_TITEL:
        if kern.startswith(titel):
            kern = kern[len(titel):]
    return kern

def hierarchie_html(text, eigene_nr, figuren, ziel=""):
    """Hierarchie-Text als HTML: Namen -> Link auf #figur-<nr> (ziel = Prefix
    wie "charaktere.html"), eigener Name fett, **-Reste entfernt."""
    kandidaten = {}
    for f in figuren:
        name = f["name"]
        kern0 = name.split(",")[0].split(" (")[0].strip()
        kern = _figur_kern(name)
        formen = {name, kern0, kern}
        teile = kern.split()
        formen |= {t.strip("„“\"") for t in teile if t.startswith("„")}
        if len(teile) >= 2:
            formen |= {teile[0].strip("„“\""), teile[-1].strip("„“\"")}
        for form in formen:
            if len(form) >= 3:
                kandidaten.setdefault(form, set()).add(f["nr"])
    alias = {a: next(iter(n)) for a, n in kandidaten.items() if len(n) == 1}
    if not alias:
        return esc(text.replace("**", ""))
    muster = re.compile(r"(?<![\wÀ-ÿ-])(" + "|".join(
        re.escape(a) for a in sorted(alias, key=len, reverse=True)) + r")(?![\wÀ-ÿ-])")
    nach_nr = {f["nr"]: f for f in figuren}
    roh = text.replace("**", "")

    def verlinkbar(m):
        form = m.group(1)
        kern = _figur_kern(nach_nr[alias[form]]["name"])
        teile = kern.split()
        if " " in form or form == kern or len(teile) < 2:
            return True
        vor = roh[:m.start()].rstrip().split()
        vor = vor[-1].strip("→/(:;,„") if vor else ""
        nach = roh[m.end():].lstrip().split()
        nach = nach[0].strip("→/):;,.“") if nach else ""
        if form == teile[-1] and form != teile[0]:  # Nachname allein
            if vor in HIERARCHIE_STOPVOR:
                return False
            if vor[:1].isupper() and vor not in (
                    "Familie", "Hauptmann", "Oberst", "Oberstin",
                    "Generalin", "General", "Dr", "Sergeant", "Leutnantin",
                    "Leutnant", "Kapitänin", "Kapitän") and not re.search(
                    r"(führerin|führer|leitung|kommandantin|kommandant)$", vor):
                return False
        if form == teile[0]:  # Vorname allein
            if nach[:1].isupper() and nach != teile[-1]:
                return False
        return True

    aus, pos = [], 0
    for m in muster.finditer(roh):
        if not verlinkbar(m):
            continue
        aus.append(esc(roh[pos:m.start()]))
        nr = alias[m.group(1)]
        if nr == eigene_nr:
            aus.append(f"<strong>{esc(m.group(1))}</strong>")
        else:
            aus.append(f'<a class="hierarchie-link" href="{ziel}#figur-{nr}">'
                       f"{esc(m.group(1))}</a>")
        pos = m.end()
    aus.append(esc(roh[pos:]))
    return "".join(aus)

def inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s

def md_html(text, skip_prompt=True):
    """Kleiner Markdown-Renderer: Überschriften, Absätze, Listen, Tabellen, Bilder."""
    out, lines, i = [], text.splitlines(), 0
    while i < len(lines):
        line = lines[i].rstrip()
        if skip_prompt and line.startswith("**Prompt-Profil:**"):
            i += 1; continue
        if not line.strip() or line.strip() == "---":
            i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            lvl = min(len(m.group(1)) + 1, 5)
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>"); i += 1; continue
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i+1].strip()):
            head = [c.strip() for c in line.strip("|").split("|")]
            i += 2; rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            th = "".join(f"<th>{inline(c)}</th>" for c in head)
            tr = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f'<div class="tabelle"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')
            continue
        if re.match(r"^\s*[-*]\s+", line) or re.match(r"^\s*\d+\.\s+", line):
            ordered = bool(re.match(r"^\s*\d+\.\s+", line)); items = []
            while i < len(lines) and (re.match(r"^\s*[-*]\s+", lines[i]) or re.match(r"^\s*\d+\.\s+", lines[i])):
                items.append(re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", lines[i])); i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        if re.match(r"^!\[", line):
            i += 1; continue  # Bilder werden gesondert mit Unterschrift gesetzt
        if line.startswith("*") and line.endswith("*") and len(line) > 2 and "Bild" in line:
            i += 1; continue  # alte Bildunterschrift aus .md, neue kommt aus BILDUNTERSCHRIFTEN.md
        para = [line]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|\||\s*[-*]\s|\s*\d+\.\s|!\[|---$)", lines[i]):
            para.append(lines[i].strip()); i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)

def erst_register_links(html_text):
    """Erstvorkommen-Register: Begriff und Abschnittsnummern als Sprunglinks
    (#abschnitt-N, oeffne() in app.js klappt Akt/Abschnitt auf). Begriff
    springt zur Haupttrack-Erklaerung, sonst zur ersten Erklaerung.
    Regel Rinaldo 2026-12-28, gilt alle Baende/Folgebaende."""
    muster = re.compile(r"(?<![\w/.-])(§\s*)?(\d{1,3})(?!\d)(?![\w])")
    def nummer(text):
        for m in muster.finditer(re.sub(r"<[^>]+>", " ", text)):
            if text[:m.start()].rstrip().endswith(("Option", "Akt")):
                continue
            if 1 <= int(m.group(2)) <= 280:
                return int(m.group(2))
        return None
    def zelle_links(zelle):
        if '<a href="#abschnitt-' in zelle:
            return zelle
        def ersetze(m):
            n = int(m.group(2))
            if not 1 <= n <= 280:
                return m.group(0)
            return (f'<a href="#abschnitt-{n}" data-abschnitt="abschnitt-{n}">'
                    f"{m.group(0)}</a>")
        teile = re.split(r"(<[^>]+>)", zelle)
        for i, teil in enumerate(teile):
            if teil.startswith("<"):
                continue
            # "Option 3" / "Akt 3" sind keine Abschnittsnummern
            teil = re.sub(r"\b(Option|Akt)(\s+)(\d{1,3})\b",
                          lambda m: m.group(1) + m.group(2) + "\x00" + m.group(3), teil)
            teil = muster.sub(ersetze, teil).replace("\x00", "")
            teile[i] = teil
        return "".join(teile)
    def tabelle(m):
        kopf, koerper = m.group(1), m.group(2)
        ths = [re.sub(r"<[^>]+>", "", t) for t in re.findall(r"<th>(.*?)</th>", kopf, re.S)]
        ziel_spalte = next((i for i, t in enumerate(ths)
                            if "Erklärung" in t and "Haupttrack" in t), None)
        if ziel_spalte is None:
            ziel_spalte = next((i for i, t in enumerate(ths) if "eingeführt" in t), 1)
        def zeile(zm):
            zellen = re.findall(r"<td>(.*?)</td>", zm.group(1), re.S)
            if not zellen:
                return zm.group(0)
            ziel = nummer(zellen[ziel_spalte]) if ziel_spalte < len(zellen) else None
            if ziel is None:
                ziel = next((nummer(z) for z in zellen[1:] if nummer(z)), None)
            if ziel and '<a href="#abschnitt-' not in zellen[0]:
                zellen[0] = (f'<a href="#abschnitt-{ziel}" '
                             f'data-abschnitt="abschnitt-{ziel}">{zellen[0]}</a>')
            zellen[1:] = [zelle_links(z) for z in zellen[1:]]
            return "<tr>" + "".join(f"<td>{z}</td>" for z in zellen) + "</tr>"
        koerper = re.sub(r"<tr>(.*?)</tr>", zeile, koerper, flags=re.S)
        return f"<table><thead>{kopf}</thead><tbody>{koerper}</tbody></table>"
    return re.sub(r"<table><thead>(.*?)</thead><tbody>(.*?)</tbody></table>",
                  tabelle, html_text, flags=re.S)

def bild(src: Path, zielname: str, max_breite=800):
    """Verkleinertes WebP nach html/assets/img, gibt relativen Pfad zurück."""
    ziel = IMG / zielname
    ziel.parent.mkdir(parents=True, exist_ok=True)
    if not ziel.exists() or ziel.stat().st_mtime < src.stat().st_mtime:
        with Image.open(src) as im:
            im = im.convert("RGB")
            if im.width > max_breite:
                im = im.resize((max_breite, round(im.height * max_breite / im.width)), Image.LANCZOS)
            im.save(ziel, "WEBP", quality=75)
    return f"assets/img/{zielname}"

def figure(pfad, unterschrift):
    return (f'<figure><img loading="lazy" src="{pfad}" alt="{esc(unterschrift)}">'
            f"<figcaption>{esc(unterschrift)}</figcaption></figure>")

def details(titel, inhalt, klasse="", offen=False, id_="", farbe=""):
    style = f' style="--akzent:{farbe}"' if farbe else ""
    idattr = f' id="{id_}"' if id_ else ""
    return (f'<details class="klapp {klasse}"{idattr}{style}{" open" if offen else ""}>'
            f"<summary>{titel}</summary><div class=\"klapp-inhalt\">{inhalt}</div></details>")

def seite(titel, untertitel, inhalt, aktiv):
    nav = "".join(
        f'<a href="{d}"{" class=aktiv" if d == aktiv else ""}>{n}</a>'
        for d, n in [("index.html", "Start"), ("roman.html", "1 Roman"),
                     ("missionen.html", "1 Missionen"), ("roman2.html", "2 Roman"),
                     ("missionen2.html", "2 Missionen"), ("roman3.html", "3 Roman"),
                     ("missionen3.html", "3 Missionen"), ("charaktere.html", "Charaktere"),
                     ("zeitlinie.html", "Zeitlinie"), ("hoerbuch.html", "1 Hörbuch"), ("hoerbuch2.html", "2 Hörbuch"), ("hoerbuch3.html", "3 Hörbuch"), ("hoerbuch-shasvastii.html", "Shas Hörbuch")])
    return f"""<!DOCTYPE html>
<html lang="de" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titel) if titel == "Open or Burn" else esc(titel) + " — Open or Burn"}</title>
<link rel="stylesheet" href="assets/style.css?v=20261228b">
</head>
<body>
<header>
<div class="kopf"><a class="marke" href="index.html">Open or Burn</a>
<nav>{nav}</nav>
<button id="thema" type="button" aria-label="Hell oder dunkel umschalten">Hell/Dunkel</button></div>
</header>
<main>
<p class="reihe">Band 1 · Infinity-Fan-Reihe · Autor: unclesrouge</p>
<h1>{esc(titel)}</h1>
<p class="untertitel">{esc(untertitel)}</p>
{inhalt}
</main>
<footer>
<p>Gratis, inoffizieller Fan-Artikel. Eigener Text, eigene Figuren, eigene Bilder.
Keine offiziellen Logos, Artworks oder Regeltexte. Nicht von Corvus Belli herausgegeben oder geprüft.</p>
</footer>
<script src="assets/app.js?v=20261228b"></script>
</body>
</html>
"""

CSS = r"""
:root{--bg:#101418;--text:#e8edf2;--muted:#a7b4c0;--linie:#2c3944;--karte:#171e25;--akzent:#4da3ff}
html[data-theme=light]{--bg:#fbfbf8;--text:#1c242c;--muted:#5a6a76;--linie:#d8dee3;--karte:#fff}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.65 system-ui,-apple-system,'Segoe UI',sans-serif}
header{border-bottom:2px solid var(--akzent);position:sticky;top:0;background:var(--bg);z-index:5}
.kopf{max-width:1080px;margin:auto;padding:.6rem 1rem;display:flex;gap:1rem;align-items:center;flex-wrap:wrap}
.marke{font-weight:800;color:var(--akzent);text-decoration:none;text-transform:uppercase;letter-spacing:.04em}
nav{display:flex;gap:.9rem;flex-wrap:wrap;margin-left:auto}
nav a{color:var(--text);text-decoration:none}nav a.aktiv{color:var(--akzent);font-weight:700}
button,input,select{font:inherit;color:var(--text);background:var(--karte);border:1px solid var(--linie);border-radius:.4rem;padding:.35rem .6rem}
main{max-width:1080px;margin:auto;padding:1rem}
.reihe{color:var(--akzent);text-transform:uppercase;letter-spacing:.08em;font-size:.85rem;font-weight:700}
h1{font-size:2.4rem;line-height:1.1;margin:.2rem 0;text-transform:uppercase}
.untertitel{color:var(--muted);font-size:1.1rem}
.karten{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem;margin:1.5rem 0}
.karte{border:1px solid var(--linie);border-top:3px solid var(--akzent);border-radius:.6rem;padding:1rem;background:var(--karte);color:var(--text);text-decoration:none}
.karte h2{color:var(--akzent);margin:.2rem 0}
details.klapp{border:1px solid var(--linie);border-radius:.6rem;margin:.7rem 0;background:var(--karte)}
details.klapp>summary{cursor:pointer;padding:.8rem 1rem;font-weight:800;color:var(--akzent);text-transform:uppercase;letter-spacing:.03em;list-style:none}
details.klapp>summary::-webkit-details-marker{display:none}
details.klapp>summary::after{content:'▾';float:right}
details.klapp[open]>summary::after{content:'▴'}
.klapp-inhalt{padding:0 1rem 1rem;border-top:1px solid var(--akzent)}
.klapp .klapp{background:transparent}
figure{margin:1rem 0}img{max-width:100%;height:auto;border-radius:.5rem;display:block}
figcaption{color:var(--muted);font-size:.9rem;margin-top:.35rem}
.drei-bilder{display:grid;grid-template-columns:repeat(3,1fr);gap:.7rem}
.drei-bilder figure{margin:0}
.drei-bilder img{width:100%;aspect-ratio:3/4;object-fit:cover}
.entscheidungen{list-style:none;padding:0}
.entscheidungen a{display:block;border:1px solid var(--linie);border-left:3px solid var(--akzent);border-radius:.4rem;padding:.6rem .8rem;margin:.5rem 0;color:var(--text);text-decoration:none}
.entscheidungen a:hover{border-color:var(--akzent)}
.tabelle{overflow-x:auto}table{border-collapse:collapse;width:100%}
th,td{border-bottom:1px solid var(--linie);padding:.4rem .6rem;text-align:left;vertical-align:top}
th{color:var(--akzent)}
.filter{display:flex;gap:.7rem;flex-wrap:wrap;margin:1rem 0}
.filter input[type=search]{flex:1;min-width:180px}
.zustand label{display:block;margin:.5rem 0}.zustand input{width:100%}
footer{max-width:1080px;margin:2rem auto;padding:1rem;border-top:2px solid var(--akzent);color:var(--muted);font-size:.9rem}
.lesespalte{max-width:760px}
@media(max-width:640px){h1{font-size:1.8rem}.drei-bilder{grid-template-columns:1fr 1fr 1fr;gap:.4rem}figcaption{font-size:.75rem}}

img{cursor:zoom-in}
#lightbox{position:fixed;inset:0;background:rgba(0,0,0,.94);z-index:9999;display:none;flex-direction:column;align-items:center;justify-content:center;padding:12px}
#lightbox.offen{display:flex}
#lightbox img{max-width:100%;max-height:82vh;width:auto;height:auto;object-fit:contain;cursor:zoom-out;border-radius:8px}
#lightbox figcaption{color:#eee;max-width:90vw;text-align:center;margin-top:10px;font-size:14px}
#lightbox .lb-knopf{position:absolute;top:14px;z-index:2;background:rgba(255,255,255,.12);color:#fff;border:none;border-radius:50%;width:46px;height:46px;font-size:24px;cursor:pointer}
#lightbox #lb-zu{right:14px;top:14px;z-index:3}#lightbox #lb-zurueck{left:14px;top:50%;transform:translateY(-50%)}#lightbox #lb-weiter{right:14px;top:50%;transform:translateY(-50%)}

/* Gelesen-Marker */
.gelesen-knopf{float:right;margin-left:.6rem;font-size:.8rem;padding:.15rem .5rem;text-transform:none;letter-spacing:0}
details.klapp.gelesen>summary{opacity:.55}
details.klapp.gelesen>summary .gelesen-knopf{opacity:1;color:var(--akzent);border-color:var(--akzent)}
.gelesen-fortschritt{border:1px solid var(--linie);border-left:3px solid var(--akzent);border-radius:.6rem;padding:.6rem 1rem;margin:1rem 0;background:var(--karte)}
.gelesen-fortschritt p{margin:.3rem 0}
.gelesen-akte{color:var(--muted);font-size:.9rem}
.hierarchie-link{color:var(--akzent);font-weight:700;text-decoration:none;border-bottom:1px dotted var(--akzent)}

/* Mobile Navigation kompakt (KONZEPT-MOBILE-NAVIGATION.md, Rinaldo 2026-12-28):
   eine Zeile Titel + ☰ + ◐, Menü klappt auf, Scroll runter Leiste weg,
   rauf zurück. Desktop unverändert. Regeln greifen nur mit .hat-menue
   (setzt app.js/nav.js), damit Seiten ohne Skript nichts verlieren. */
#menue-knopf{display:none}
header{transition:transform .25s ease}
details[id],section[id],h2[id],h3[id]{scroll-margin-top:70px}
@media(max-width:760px){
header.hat-menue.versteckt{transform:translateY(-110%)}
header.hat-menue .kopf{flex-wrap:nowrap;gap:.5rem;padding:.45rem .7rem;min-height:52px;position:relative}
header.hat-menue .marke{flex:1 1 auto;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:.95rem}
header.hat-menue #menue-knopf{display:block;flex:none;width:44px;height:44px;padding:0;font-size:1.35rem;line-height:1}
header.hat-menue #thema{flex:none;width:44px;height:44px;padding:0;font-size:1.2rem}
header.hat-menue nav{display:none;position:absolute;top:100%;left:0;right:0;margin:0;padding:.4rem 1rem .8rem;background:var(--bg);border-bottom:2px solid var(--akzent);flex-direction:column;gap:0;max-height:calc(100dvh - 54px);overflow-y:auto;box-shadow:0 12px 24px rgba(0,0,0,.35)}
header.hat-menue.menue-offen nav{display:flex}
header.hat-menue nav a{display:block;padding:.7rem .2rem;min-height:44px;border-top:1px solid var(--linie)}
header.hat-menue nav a:first-child{border-top:none}
}
/* Auswahl automatisch ins Zustandsblatt (KONZEPT-ZUSTANDSBLATT-AUTO.md) */
.entscheidungen a.gewaehlt{border-color:var(--akzent);border-left-width:6px;font-weight:700}
.entscheidungen a.gewaehlt::before{content:'✓ ';color:var(--akzent);font-weight:800}
.zustand-auto{border:1px solid var(--linie);border-left:3px solid var(--akzent);border-radius:.6rem;padding:.6rem 1rem;margin:0 0 1rem;background:var(--karte)}
.zustand-auto p{margin:.3rem 0}
.zustand-auto-leer{color:var(--muted)}
.zustand-auto-feld{display:block;margin:.5rem 0}
.zustand-auto-feld span{display:block;font-weight:700;color:var(--akzent);margin-bottom:.2rem}
.zustand-auto-feld textarea{width:100%;box-sizing:border-box;font:inherit;padding:.4rem .6rem;border:1px solid var(--linie);border-radius:.4rem;background:var(--bg);color:var(--text)}
.zustand-erklaerung{display:block;color:var(--muted);font-size:.88em;line-height:1.35;margin:.15rem 0 .35rem;font-weight:400}
.zustand-werte{margin:.4rem 0}
.zustand-werte summary{cursor:pointer;font-weight:700;color:var(--akzent)}
.zustand-werte li{margin:.25rem 0}
.zustand-erklaerung-klapp{margin:.15rem 0 .4rem;font-weight:400}
.zustand-erklaerung-klapp summary{cursor:pointer;color:var(--akzent);font-size:.9em}
.zustand-erklaerung-klapp p{color:var(--muted);margin:.3rem 0;line-height:1.45}
"""

JS = r"""
const wurzel=document.documentElement;
const gespeichert=localStorage.getItem('dwc-thema');
if(gespeichert)wurzel.dataset.theme=gespeichert;
document.getElementById('thema').addEventListener('click',()=>{
  wurzel.dataset.theme=wurzel.dataset.theme==='dark'?'light':'dark';
  localStorage.setItem('dwc-thema',wurzel.dataset.theme);});
function oeffne(id){
  const ziel=document.getElementById(id); if(!ziel)return;
  let el=ziel; while(el){ if(el.tagName==='DETAILS')el.open=true; el=el.parentElement; }
  ziel.scrollIntoView({behavior:'smooth',block:'start'});
  localStorage.setItem('dwc-abschnitt',id);
}
document.querySelectorAll('a[data-abschnitt]').forEach(a=>{
  a.addEventListener('click',e=>{e.preventDefault();oeffne(a.dataset.abschnitt);
    history.replaceState(null,'','#'+a.dataset.abschnitt);});});
if(location.hash)oeffne(location.hash.slice(1));
else{const letzte=localStorage.getItem('dwc-abschnitt');
  const knopf=document.getElementById('weiterlesen');
  if(letzte&&knopf){knopf.hidden=false;knopf.addEventListener('click',()=>oeffne(letzte));}}
document.querySelectorAll('[data-zustand]').forEach(feld=>{
  const schluessel='dwc-zustand-'+feld.dataset.zustand;
  feld.value=localStorage.getItem(schluessel)||'';
  feld.addEventListener('input',()=>localStorage.setItem(schluessel,feld.value));});
const suche=document.getElementById('suche'), fraktion=document.getElementById('fraktion');
function filtern(){
  const q=(suche?.value||'').toLowerCase(), f=fraktion?.value||'';
  document.querySelectorAll('[data-figur]').forEach(el=>{
    el.style.display=(!q||el.dataset.figur.includes(q))&&(!f||el.dataset.fraktion===f)?'':'none';});
  const z=document.getElementById('treffer');
  if(z)z.textContent=[...document.querySelectorAll('[data-figur]')].filter(e=>e.style.display!=='none').length+' Charaktere';
}
suche?.addEventListener('input',filtern); fraktion?.addEventListener('change',filtern); filtern();
// Lightbox: Bild antippen zeigt es bildschirmfüllend, wie heute üblich.
(function(){
  const box=document.createElement('div');box.id='lightbox';
  box.innerHTML='<button type="button" class="lb-knopf" id="lb-zu" aria-label="Schließen">×</button>'
    +'<button type="button" class="lb-knopf" id="lb-zurueck" aria-label="Vorheriges Bild">‹</button>'
    +'<figure><img alt=""><figcaption></figcaption></figure>'
    +'<button type="button" class="lb-knopf" id="lb-weiter" aria-label="Nächstes Bild">›</button>';
  document.body.appendChild(box);
  const gross=box.querySelector('img'), text=box.querySelector('figcaption');
  let bilder=[], index=0;
  function zeigen(){
    gross.src=bilder[index].src; gross.alt=bilder[index].alt||'';
    const cap=bilder[index].closest('figure')?.querySelector('figcaption');
    text.textContent=cap?cap.textContent:(bilder[index].alt||'');
    box.querySelector('#lb-zurueck').style.visibility=bilder.length>1?'visible':'hidden';
    box.querySelector('#lb-weiter').style.visibility=bilder.length>1?'visible':'hidden';
  }
  function oeffnen(bild){
    const gruppe=bild.closest('.drei-bilder,.drei-bilder-roman,details,main,body');
    bilder=[...(gruppe||document).querySelectorAll('img')].filter(b=>b.src&&!b.closest('#lightbox'));
    index=Math.max(0,bilder.indexOf(bild));
    zeigen(); box.classList.add('offen'); document.body.style.overflow='hidden';
  }
  function schliessen(){box.classList.remove('offen');document.body.style.overflow='';}
  document.addEventListener('click',e=>{
    if(e.target.closest('#lightbox .lb-knopf'))return;
    const bild=e.target.closest('img');
    if(bild&&!bild.closest('#lightbox')&&!bild.closest('.chip')){oeffnen(bild);return;}
    if(e.target===box||e.target===gross)schliessen();
  });
  box.querySelector('#lb-zu').addEventListener('click',e=>{e.preventDefault();e.stopPropagation();schliessen();});
  box.querySelector('#lb-zurueck').addEventListener('click',e=>{e.preventDefault();e.stopPropagation();index=(index-1+bilder.length)%bilder.length;zeigen();});
  box.querySelector('#lb-weiter').addEventListener('click',e=>{e.preventDefault();e.stopPropagation();index=(index+1)%bilder.length;zeigen();});
  document.addEventListener('keydown',e=>{
    if(!box.classList.contains('offen'))return;
    if(e.key==='Escape')schliessen();
    if(e.key==='ArrowLeft')box.querySelector('#lb-zurueck').click();
    if(e.key==='ArrowRight')box.querySelector('#lb-weiter').click();
  });
  let startX=null;
  box.addEventListener('touchstart',e=>startX=e.touches[0].clientX,{passive:true});
  box.addEventListener('touchend',e=>{
    if(e.target.closest('.lb-knopf')){startX=null;return;}
    if(startX===null||bilder.length<2)return;
    const dx=e.changedTouches[0].clientX-startX;
    if(Math.abs(dx)>50)(dx<0?box.querySelector('#lb-weiter'):box.querySelector('#lb-zurueck')).click();
    startX=null;
  },{passive:true});
})();


// Gelesen-Marker je Abschnitt (KONZEPT-GELESEN-MARKER.md, Rinaldo 2026-12-28):
// automatisch plus manuell, Hörbuch zählt mit, Fortschritt anzeigen.
(function(){
  const datei=location.pathname.split('/').pop()||'';
  const m=datei.match(/^roman([0-9])?\.html$/);
  const abschnitte=[...document.querySelectorAll('details[id^="abschnitt-"]')];
  if((!m&&datei!=='roman-shasvastii.html')||!abschnitte.length)return;
  // Shasvastii-Track: eigener Gelesen-Speicher (roman-shasvastii -> band1-shasvastii),
  // getrennt vom PanO-Track (band1).
  const band=datei==='roman-shasvastii.html'?'1-shasvastii':(m[1]?parseInt(m[1],10):1);
  const schluessel='open-or-burn-gelesen-band'+band;
  const missionSchluessel='open-or-burn-gespielt-band'+band;
  function laden(k){try{return new Set(JSON.parse(localStorage.getItem(k)||'[]'));}catch(e){return new Set();}}
  let gelesen=laden(schluessel), gespielt=laden(missionSchluessel);
  const speichern=()=>{localStorage.setItem(schluessel,JSON.stringify([...gelesen].sort((a,b)=>a-b)));
    localStorage.setItem(missionSchluessel,JSON.stringify([...gespielt].sort((a,b)=>a-b)));};
  const nrVon=el=>parseInt(el.id.replace('abschnitt-',''),10);
  const haupt=abschnitte.filter(el=>el.querySelector(':scope > summary')?.textContent.includes('Haupttrack'));
  const hauptNrn=haupt.map(nrVon);
  // Fortschrittsanzeige
  const box=document.createElement('div');box.className='gelesen-fortschritt';box.id='gelesen-fortschritt';
  box.innerHTML='<p class="gelesen-stand"></p><p class="gelesen-akte"></p>'
    +'<p><button type="button" id="gelesen-weiter">Weiterlesen: erster ungelesener Haupttrack-Abschnitt</button> '
    +'<button type="button" id="gelesen-reset">Gelesen-Marker zurücksetzen</button></p>';
  const weiterAlt=document.getElementById('weiterlesen');
  if(weiterAlt)weiterAlt.after(box);else document.querySelector('main')?.prepend(box);
  function fortschritt(){
    const hauptGelesen=hauptNrn.filter(n=>gelesen.has(n)).length;
    box.querySelector('.gelesen-stand').textContent=
      'Gelesen: '+gelesen.size+' von '+abschnitte.length+' Abschnitten · Haupttrack: '+hauptGelesen+' von '+hauptNrn.length
      +' · Missionen gespielt: '+gespielt.size+' von 5';
    const akte=[];
    for(let akt=1;akt<=5;akt++){
      const imAkt=abschnitte.map(nrVon).filter(n=>Math.ceil(n/56)===akt);
      akte.push('Akt '+akt+': '+imAkt.filter(n=>gelesen.has(n)).length+' von '+imAkt.length+' gelesen');
    }
    box.querySelector('.gelesen-akte').textContent=akte.join(' · ');
  }
  function markieren(el,an){
    const n=nrVon(el);
    if(an)gelesen.add(n);else gelesen.delete(n);
    el.classList.toggle('gelesen',an);
    const knopf=el.querySelector(':scope > summary .gelesen-knopf');
    if(knopf){knopf.textContent=an?'✓ Gelesen':'○ Gelesen';knopf.setAttribute('aria-pressed',an?'true':'false');}
    speichern();fortschritt();
  }
  abschnitte.forEach(el=>{
    const n=nrVon(el), summary=el.querySelector(':scope > summary');
    if(!summary)return;
    const knopf=document.createElement('button');
    knopf.type='button';knopf.className='gelesen-knopf';
    knopf.title='Als gelesen markieren oder Markierung entfernen';
    knopf.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();markieren(el,!gelesen.has(n));});
    summary.appendChild(knopf);
    el.classList.toggle('gelesen',gelesen.has(n));
    knopf.textContent=gelesen.has(n)?'✓ Gelesen':'○ Gelesen';
    knopf.setAttribute('aria-pressed',gelesen.has(n)?'true':'false');
  });
  // Automatisch: Abschnitt geöffnet und Entscheidung sichtbar
  if('IntersectionObserver' in window){
    const beobachter=new IntersectionObserver(eintraege=>{
      eintraege.forEach(e=>{
        if(!e.isIntersecting)return;
        const el=e.target.closest('details[id^="abschnitt-"]');
        if(el&&el.open&&!gelesen.has(nrVon(el)))markieren(el,true);
      });
    },{threshold:0.1});
    abschnitte.forEach(el=>{
      const ziel=el.querySelector('.entscheidungen')||el.querySelector(':scope > .klapp-inhalt')?.lastElementChild;
      if(ziel)beobachter.observe(ziel);
    });
  }
  // Missionen: Gespielt-Marker
  document.querySelectorAll('details[id^="mission-"][id$="-spielen"]').forEach(el=>{
    const n=parseInt(el.id.replace(/[^0-9]/g,''),10), summary=el.querySelector(':scope > summary');
    if(!summary)return;
    const knopf=document.createElement('button');
    knopf.type='button';knopf.className='gelesen-knopf';
    const zeigen=()=>{knopf.textContent=gespielt.has(n)?'✓ Gespielt':'○ Gespielt';
      knopf.setAttribute('aria-pressed',gespielt.has(n)?'true':'false');
      el.classList.toggle('gelesen',gespielt.has(n));};
    knopf.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();
      gespielt.has(n)?gespielt.delete(n):gespielt.add(n);speichern();zeigen();fortschritt();});
    summary.appendChild(knopf);zeigen();
  });
  box.querySelector('#gelesen-weiter').addEventListener('click',()=>{
    const ziel=hauptNrn.find(n=>!gelesen.has(n));
    if(ziel===undefined){alert('Haupttrack komplett gelesen.');return;}
    oeffne('abschnitt-'+ziel);
  });
  box.querySelector('#gelesen-reset').addEventListener('click',()=>{
    if(!confirm('Alle Gelesen- und Gespielt-Marker für Band '+band+' löschen?'))return;
    gelesen.clear();gespielt.clear();speichern();
    abschnitte.forEach(el=>{el.classList.remove('gelesen');
      const k=el.querySelector(':scope > summary .gelesen-knopf');
      if(k){k.textContent='○ Gelesen';k.setAttribute('aria-pressed','false');}});
    document.querySelectorAll('details[id^="mission-"][id$="-spielen"]').forEach(el=>{
      el.classList.remove('gelesen');
      const k=el.querySelector(':scope > summary .gelesen-knopf');
      if(k){k.textContent='○ Gespielt';k.setAttribute('aria-pressed','false');}});
    fortschritt();
  });
  fortschritt();
})();

// Mobile Navigation kompakt (KONZEPT-MOBILE-NAVIGATION.md, Rinaldo 2026-12-28):
// ☰-Knopf erzeugen, Menü auf-/zuklappen, Kopfleiste beim Runterscrollen
// ausblenden und beim Raufscrollen zurückholen. Nur mobil (max. 760 px),
// Desktop unverändert. Gleicher Block in assets/nav.js für die Hörbuch-Seiten.
(function(){
  const kopf=document.querySelector('header .kopf');
  if(!kopf||document.getElementById('menue-knopf'))return;
  const header=kopf.closest('header'), nav=kopf.querySelector('nav'),
        thema=document.getElementById('thema');
  if(!header||!nav)return;
  const knopf=document.createElement('button');
  knopf.id='menue-knopf';knopf.type='button';knopf.textContent='☰';
  knopf.setAttribute('aria-label','Menü öffnen');knopf.setAttribute('aria-expanded','false');
  kopf.insertBefore(knopf,thema||null);
  header.classList.add('hat-menue');
  const mobil=window.matchMedia('(max-width:760px)');
  function themaText(){if(thema)thema.textContent=mobil.matches?'◐':'Hell/Dunkel';}
  function schliessen(){header.classList.remove('menue-offen');
    knopf.setAttribute('aria-expanded','false');knopf.setAttribute('aria-label','Menü öffnen');}
  knopf.addEventListener('click',()=>{
    const offen=header.classList.toggle('menue-offen');
    if(offen)header.classList.remove('versteckt');
    knopf.setAttribute('aria-expanded',offen?'true':'false');
    knopf.setAttribute('aria-label',offen?'Menü schließen':'Menü öffnen');});
  nav.addEventListener('click',e=>{if(e.target.closest('a'))schliessen();});
  document.addEventListener('click',e=>{
    if(header.classList.contains('menue-offen')&&!header.contains(e.target))schliessen();});
  document.addEventListener('keydown',e=>{if(e.key==='Escape')schliessen();});
  function wechsel(){themaText();if(!mobil.matches){schliessen();header.classList.remove('versteckt');}}
  if(mobil.addEventListener)mobil.addEventListener('change',wechsel);else mobil.addListener(wechsel);
  themaText();
  let letzteY=window.scrollY, wartet=false;
  window.addEventListener('scroll',()=>{
    if(wartet)return;wartet=true;
    requestAnimationFrame(()=>{wartet=false;const y=window.scrollY;
      if(mobil.matches&&!header.classList.contains('menue-offen')){
        if(y>140&&y>letzteY+6)header.classList.add('versteckt');
        else if(y<letzteY-6||y<=140)header.classList.remove('versteckt');
      }else header.classList.remove('versteckt');
      letzteY=y;});
  },{passive:true});
})();

// Auswahl automatisch ins Zustandsblatt (KONZEPT-ZUSTANDSBLATT-AUTO.md,
// Rinaldo 2026-12-28): Entscheidung antippen speichert sie im Browser
// (je Band/Track getrennt, wie Gelesen-Marker) und trägt die Wirkungen
// aus den eckigen Klammern ins Zustandsblatt ein. Jedes Feld händisch
// überschreibbar; händische Änderungen fasst die Automatik nicht an.
(function(){
  const datei=location.pathname.split('/').pop()||'';
  const m=datei.match(/^roman([0-9])?\.html$/);
  const abschnitte=[...document.querySelectorAll('details[id^="abschnitt-"]')];
  if((!m&&datei!=='roman-shasvastii.html')||!abschnitte.length)return;
  const band=datei==='roman-shasvastii.html'?'1-shasvastii':(m[1]?parseInt(m[1],10):1);
  const auswahlSchluessel='open-or-burn-auswahl-band'+band;
  const manuellSchluessel='open-or-burn-zustand-manuell-band'+band;
  function laden(k){try{return JSON.parse(localStorage.getItem(k)||'{}');}catch(e){return {};}}
  let auswahl=laden(auswahlSchluessel), manuell=laden(manuellSchluessel);
  const speichern=()=>{localStorage.setItem(auswahlSchluessel,JSON.stringify(auswahl));
    localStorage.setItem(manuellSchluessel,JSON.stringify(manuell));};
  // Zustandsblatt finden und Automatik-Feld oben einsetzen
  const blatt=[...document.querySelectorAll('details.klapp')].find(d=>
    (d.querySelector(':scope > summary')?.textContent||'').trim().startsWith('Zustandsblatt'));
  if(!blatt)return;
  const inhalt=blatt.querySelector(':scope > .klapp-inhalt')||blatt;
  const panel=document.createElement('div');panel.className='zustand-auto';panel.id='zustand-auto';
  inhalt.prepend(panel);
  const KATEGORIEN=['Informationen','Beziehungen','Schulden','Ruf','Zeit','Alarmstufe',
    'Tarnung','EI-Druck','Samen','Risiko','Verletzungen','Belastung','Erinnerungen',
    'Gedenkliste','Zweite Sicht','Mission','Zustand','Sonstiges','Getroffene Entscheidungen'];
  // Erklärung je Wert (Rinaldo 2026-12-28): zum Aufklappen an jedem
  // Feld, mehr Text darin, plus Übersicht „Was bedeuten die Werte?".
  const ERKLAERUNG={
    'Alarmstufe':'Wie sehr die Gegenseite schon auf dich aufmerksam geworden ist. 0 heißt: Niemand weiß, dass du da bist. 3 heißt: Sie jagen dich offen. Steigt durch laute Aktionen, Fehler und Verrat — und entscheidet, wie schwer die nächste Mission wird.',
    'Zeit':'Wie viel Zeit dir noch bleibt, bis eine Frist abläuft. Zeit verliert man durch Umwege, Gespräche und Warten. Ist sie weg, entscheidet die Geschichte ohne dich weiter.',
    'Zielpunkte':'Punkte aus den Missionen für erreichte Ziele. Sie zeigen am Ende, wie gut deine Seite war — und ob der Sieg einer war oder nur Überleben.',
    'Ruf':'Was diese Seite von dir hält. Guter Ruf öffnet Türen, Gespräche und Hilfe. Schlechter Ruf schließt sie — Menschen erinnern sich, was du getan hast.',
    'Schulden':'Wer wem etwas schuldet: Geld, einen Gefallen, ein Leben. Schulden kann man einfordern, wenn man sie braucht — und sie holen einen ein, wenn man es am wenigsten will.',
    'Informationen':'Was du weißt und andere nicht: Namen, Codes, Pläne. Wissen hilft in Gesprächen und Missionen und senkt Zielzahlen, weil du vorbereitet bist.',
    'Ausrüstung':'Was du dabeihast. Das Richtige zur Hand zu haben entscheidet manche Szene — was du nicht hast, kannst du nicht benutzen.',
    'Beziehungen':'Wie nah dir ein Mensch steht. Vertrauen bringt Hilfe, Warnungen und zweite Chancen. Gebrochenes Vertrauen kostet all das — oft für immer.',
    'Verletzungen':'Wer verwundet ist und wie schwer. Verletzte kämpfen schlechter, brauchen Hilfe und können an einer Wunde sterben, wenn niemand sich kümmert.',
    'Belastung':'Wie viel ein Mensch innerlich schon trägt: Angst, Schuld, Trauer. Zu viel Belastung macht Fehler wahrscheinlicher — irgendwann bricht jeder.',
    'Gedenkliste':'Die Namen der Toten und wer sie waren. Kein Tod ohne Namen: Hier bleibt, was von ihnen bleibt, und andere Figuren reagieren darauf.',
    'Tarnung':'Wie gut die Zelle verborgen bleibt. 3 heißt unsichtbar, 0 heißt aufgeflogen. Fällt die Tarnung, wird aus Jägern Gejagte.',
    'EI-Druck':'Wie stark die Evolved Intelligence auf die Zelle drückt. Mehr Druck heißt weniger eigene Entscheidungen — irgendwann gehorcht man nur noch.',
    'Samen':'Der Zustand der Samen: lebend, sterbend oder lernend. Was aus ihnen wird, entscheidet, ob die Zelle eine Zukunft hat.',
    'Risiko':'Wie gefährlich deine Lage gerade ist. Mehr Risiko heißt: Mehr kann schiefgehen, und der Preis für Fehler steigt.',
    'Erinnerungen':'Was dich geprägt hat — Kindheit, Verlust, Liebe. Erinnerungen verändern, wie Figuren auf dich reagieren und was du selbst erträgst.',
    'Zweite Sicht':'Was die andere Seite gerade tut, während du handelst. Sie wartet nicht auf dich — ihre Pläne laufen weiter.',
    'Mission':'Stand und Ergebnis der Missionen zwischen den Akten. Ihr Ausgang verändert den Roman: Wer lebt, wer weiß was, wer schuldet wem.',
    'Zustand':'Die allgemeine Lage deiner Seite. Der schnelle Überblick: Steht es gerade gut — oder kippt alles?',
    'Sonstiges':'Alles, was in keine andere Schublade passt. Trotzdem wichtig: Kleine Dinge entscheiden später oft große Szenen.',
    'Getroffene Entscheidungen':'Dein Weg durch die Geschichte, Abschnitt für Abschnitt. Hier kannst du nachsehen, was du gewählt hast — und was es gekostet hat.',
    'Namen gelernt':'Namen, die du kennst und richtig aussprechen kannst. Wer einen Namen kennt, kann einen Menschen erreichen statt nur eine Figur.',
    'Missionsergebnisse':'Wie die fünf Missionen ausgegangen sind. Siege und Niederlagen wirken in den Roman zurück und in den nächsten Band.',
    'Ausgangsstufe':'Wie deine Geschichte endet. Die Stufe entscheidet, was in den nächsten Band mitgeht: Ruf, Schulden, Überlebende, offene Fäden.',
    'Datenkern':'Der Kern mit den Daten aller an Bord. Geschlossen, offen, gelöscht oder verkauft — jede Wahl verändert, wer Macht über wen hat.',
    'Liste':'Die Namensliste der Einheit. Wer draufsteht, zählt und wird bezahlt. Wer fehlt, wurde vergessen, gestrichen — oder ist die fehlende Person.'};
  function erklaerungKlapp(satz){
    const d=document.createElement('details');d.className='zustand-erklaerung-klapp';
    const s=document.createElement('summary');s.textContent='Was bedeutet das?';
    const p=document.createElement('p');p.textContent=satz;
    d.append(s,p);return d;
  }
  function erklaerungFuer(name){
    const n=name.toLowerCase();
    for(const k in ERKLAERUNG)if(n.includes(k.toLowerCase()))return ERKLAERUNG[k];
    return '';
  }
  // Übersicht aller Werte oben im Zustandsblatt (auch Band 2/3 ohne Eingabefelder)
  const werte=document.createElement('details');werte.className='zustand-werte';
  const wsum=document.createElement('summary');wsum.textContent='Was bedeuten die Werte?';
  const wliste=document.createElement('ul');
  ['Alarmstufe','Zeit','Zielpunkte','Ruf','Schulden','Informationen','Ausrüstung',
   'Beziehungen','Verletzungen','Belastung','Gedenkliste','Tarnung','EI-Druck',
   'Samen','Risiko','Ausgangsstufe'].forEach(k=>{
    const li=document.createElement('li');
    const d=erklaerungKlapp(ERKLAERUNG[k]);
    d.querySelector('summary').textContent=k;
    li.appendChild(d);wliste.appendChild(li);});
  werte.append(wsum,wliste);panel.appendChild(werte);
  // Erklärung unter jedes händische Feld (Band 1 / Shasvastii)
  blatt.querySelectorAll('[data-zustand]').forEach(feld=>{
    const satz=erklaerungFuer(feld.dataset.zustand);
    if(!satz)return;
    feld.before(erklaerungKlapp(satz));
  });
  function kategorie(name){
    const n=name.trim().toLowerCase();
    if(n.startsWith('information'))return 'Informationen';
    if(n.startsWith('beziehung'))return 'Beziehungen';
    if(n.startsWith('schuld'))return 'Schulden';
    if(n.startsWith('ruf'))return 'Ruf';
    if(n==='zeit'||n.startsWith('zeit '))return 'Zeit';
    if(n.startsWith('alarm'))return 'Alarmstufe';
    if(n.startsWith('tarnung'))return 'Tarnung';
    if(n.startsWith('ei-druck'))return 'EI-Druck';
    if(n.startsWith('samen'))return 'Samen';
    if(n.startsWith('risiko'))return 'Risiko';
    if(n.startsWith('verletzung'))return 'Verletzungen';
    if(n.includes('belastung'))return 'Belastung';
    if(n.startsWith('erinnerung'))return 'Erinnerungen';
    if(n.startsWith('gedenkliste'))return 'Gedenkliste';
    if(n.startsWith('zweite sicht'))return 'Zweite Sicht';
    if(n.startsWith('mission')||n.startsWith('challenge'))return 'Mission';
    if(n.startsWith('zustand'))return 'Zustand';
    return 'Sonstiges';
  }
  function berechnen(){
    const summen={}, texte={};
    const eintraege=Object.entries(auswahl).sort((a,b)=>a[0]-b[0]);
    eintraege.forEach(([von,e])=>{
      (e.wirkungen||[]).forEach(w=>{
        w.split(/,\s*(?=[A-ZÄÖÜ][^:]{0,30}:)/).forEach(teil=>{
          teil=teil.trim();if(!teil)return;
          const zahl=teil.match(/^(.*?)\s*([+−-])\s*(\d+)$/);
          const kopf=teil.split(':')[0];
          const kat=kategorie(kopf);
          if(zahl){
            let label=zahl[1].trim();
            if(label.includes(':'))label=label.split(':').slice(1).join(':').trim()||kopf.trim();
            if(label.toLowerCase()===kopf.trim().toLowerCase()||label.toLowerCase()===kat.toLowerCase())label='Summe';
            const wert=(zahl[2]==='+'?1:-1)*parseInt(zahl[3],10);
            summen[kat]=summen[kat]||{};summen[kat][label]=(summen[kat][label]||0)+wert;
          }else{
            let label=teil.includes(':')?teil.split(':').slice(1).join(':').trim():teil;
            if(!label)label=teil;
            texte[kat]=texte[kat]||[];
            const zeile=label+' (§'+von+')';
            if(!texte[kat].includes(zeile))texte[kat].push(zeile);
          }
        });
      });
    });
    const felder={};
    KATEGORIEN.forEach(kat=>{
      const zeilen=[];
      Object.entries(summen[kat]||{}).forEach(([label,wert])=>
        zeilen.push(label+' '+(wert>0?'+'+wert:wert)));
      (texte[kat]||[]).forEach(z=>zeilen.push(z));
      if(zeilen.length)felder[kat]=zeilen.join('\n');
    });
    if(eintraege.length)felder['Getroffene Entscheidungen']=eintraege.map(([von,e])=>
      '§'+von+' → §'+e.ziel+': '+e.text).join('\n');
    return felder;
  }
  function zeigen(){
    const auto=berechnen();
    const anzahl=Object.keys(auswahl).length;
    panel.innerHTML='';
    const kopf=document.createElement('p');
    kopf.innerHTML='<strong>Automatisch aus deinen Entscheidungen:</strong> '
      +anzahl+' Entscheidung'+(anzahl===1?'':'en')+' getroffen. '
      +'Die Wirkungen in den eckigen Klammern stehen unten im Zustandsblatt. '
      +'Händisch ändern geht immer — deine Änderung bleibt stehen.';
    panel.appendChild(kopf);panel.appendChild(werte);
    if(!anzahl&&!Object.keys(manuell).length){
      const leer=document.createElement('p');leer.className='zustand-auto-leer';
      leer.textContent='Noch keine Entscheidung angetippt. Sobald du eine Auswahl triffst, trägt sie sich hier ein.';
      panel.appendChild(leer);
    }
    KATEGORIEN.forEach(kat=>{
      if(!(kat in auto)&&!(kat in manuell))return;
      const label=document.createElement('label');label.className='zustand-auto-feld';
      const titel=document.createElement('span');
      titel.textContent=kat+(kat in manuell?' · händisch geändert':'');
      const feld=document.createElement('textarea');
      feld.value=(kat in manuell)?manuell[kat]:auto[kat];
      feld.rows=Math.min(12,Math.max(1,feld.value.split('\n').length));
      feld.setAttribute('aria-label',kat);
      feld.addEventListener('input',()=>{
        manuell[kat]=feld.value;speichern();
        titel.textContent=kat+' · händisch geändert';});
      label.appendChild(titel);
      const satz=erklaerungFuer(kat);
      if(satz)label.appendChild(erklaerungKlapp(satz));
      label.appendChild(feld);panel.appendChild(label);
    });
    const knoepfe=document.createElement('p');
    const neu=document.createElement('button');neu.type='button';
    neu.textContent='Automatisch neu berechnen';
    neu.title='Händische Änderungen verwerfen und Werte aus der Auswahl neu eintragen';
    neu.addEventListener('click',()=>{manuell={};speichern();zeigen();});
    const reset=document.createElement('button');reset.type='button';
    reset.textContent='Auswahl zurücksetzen';
    reset.addEventListener('click',()=>{
      if(!confirm('Alle getroffenen Entscheidungen und Einträge für Band '+band+' löschen?'))return;
      auswahl={};manuell={};speichern();markieren();zeigen();});
    knoepfe.append(neu,document.createTextNode(' '),reset);
    panel.appendChild(knoepfe);
  }
  function markieren(){
    document.querySelectorAll('.entscheidungen a[data-abschnitt]').forEach(a=>{
      const von=a.closest('details[id^="abschnitt-"]')?.id.replace('abschnitt-','');
      const ziel=a.dataset.abschnitt.replace('abschnitt-','');
      const gewaehlt=von&&auswahl[von]&&String(auswahl[von].ziel)===ziel;
      a.classList.toggle('gewaehlt',!!gewaehlt);
      if(gewaehlt)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current');
    });
  }
  document.querySelectorAll('.entscheidungen a[data-abschnitt]').forEach(a=>{
    a.addEventListener('click',()=>{
      const von=a.closest('details[id^="abschnitt-"]')?.id.replace('abschnitt-','');
      if(!von)return;
      const ziel=parseInt(a.dataset.abschnitt.replace('abschnitt-',''),10);
      const roh=a.textContent.replace(/\s+/g,' ').trim();
      const klammer=roh.match(/\[(.*?)\]\s*→/);
      const text=roh.replace(/\s*\[.*?\]\s*→.*$/,'').replace(/\s*→\s*Abschnitt\s*\d+\s*$/,'').trim();
      auswahl[von]={ziel:ziel,text:text,
        wirkungen:klammer?klammer[1].split(';').map(s=>s.trim()).filter(Boolean):[]};
      speichern();markieren();zeigen();
    });
  });
  markieren();zeigen();
})();
"""

def unterschriften():
    text = (ROOT / "BILDUNTERSCHRIFTEN.md").read_text(encoding="utf-8")
    roman = {}
    for m in re.finditer(r"^- Abschnitt (\d+) · (.+)$", text, re.M):
        roman[int(m.group(1))] = f"Abschnitt {m.group(1)} · {m.group(2)}"
    missionen = re.findall(r"^- ((?:Karte zu Mission|Marker|Zustandsblatt|Befehlsketten|Das politische).+)$", text, re.M)
    figuren, aktuell = {}, None
    teil = text.split("## Charakterbuch", 1)[1]
    for zeile in teil.splitlines():
        if zeile.startswith("### "):
            aktuell = zeile[4:].strip(); figuren[aktuell] = []
        elif aktuell and zeile.startswith("- "):
            figuren[aktuell].append(zeile[2:].strip())
    return roman, missionen, figuren

FIGUR_JEN = None
def figuren_daten():
    global FIGUR_JEN
    if FIGUR_JEN is None:
        pfad = ROOT / "hoerbuch-build/tools/hoerbuch/figuren.json"
        FIGUR_JEN = [f for f in json.loads(pfad.read_text(encoding="utf-8")) if f["nr"] <= 46] if pfad.exists() else []  # Band 1 kennt 46 Figuren, figuren.json hat inzwischen 72
    return FIGUR_JEN

def figuren_treffer(text):
    treffer = []
    for figur in figuren_daten():
        namen = [figur["name"]]
        teile = figur["name"].split()
        if len(teile) > 1:
            namen.append(teile[-1])
        for name in namen:
            pos = text.find(name)
            if pos >= 0:
                treffer.append((pos, figur))
                break
    return [f for _pos, f in sorted(treffer, key=lambda x: x[0])]

def chips_feld(figuren, titel):
    if not figuren:
        return ""
    chips = "".join(
        f'<button class="chip" type="button" onclick="zeigeFigurRoman({f["nr"]},this)">'
        f'<img loading="lazy" src="{f["bilder"][0]}" alt="{esc(f["name"])}">{esc(f["name"])}</button>'
        for f in figuren)
    return (f'<details class="klapp"><summary>{titel}</summary>'
            f'<div class="klapp-inhalt"><div class="chips">{chips}</div>'
            '<div class="figurkarte"></div></div></details>')

def figuren_chips(text):
    return chips_feld(figuren_treffer(text), "Figuren in diesem Abschnitt")

def figuren_akt(abschnitt_figuren):
    gesehen, figuren = set(), []
    for liste in abschnitt_figuren:
        for f in liste:
            if f["nr"] not in gesehen:
                gesehen.add(f["nr"]); figuren.append(f)
    return chips_feld(figuren, f"Figuren zu diesem Akt ({len(figuren)})")

FIGUR_SCRIPT = """
<style>
.chips{display:flex;gap:12px;flex-wrap:wrap;margin:10px 0}
.chip{display:flex;flex-direction:column;align-items:center;gap:4px;width:76px;background:none;border:none;color:inherit;cursor:pointer;font-size:12px}
.chip img{width:66px;height:66px;object-fit:cover;border-radius:50%;border:2px solid var(--akzent)}
.drei-bilder-roman{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin:10px 0}
.drei-bilder-roman img{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:8px}
.drei-bilder-roman figcaption{font-size:11px;opacity:.75;text-align:center}
</style>
<script>
const FIGUREN = __FIGUREN__;
// Hierarchie-Namen als Links zum Charakter-Profil, generisch aus FIGUREN
// (gleiche Regeln wie hierarchie_html in tools/baue_html.py).
function figurKern(name){
  let kern = name.split(',')[0].split(' (')[0].trim();
  for(const t of ['Hauptmann ','Oberstin ','Oberst ','Generalin ','General ','Dr. ','Kommandantin ','Kommandant '])
    if(kern.startsWith(t)) kern = kern.slice(t.length);
  return kern;
}
function hierarchieHTML(text, eigeneNr){
  const kandidaten = {};
  for(const f of FIGUREN){
    const kern0 = f.name.split(',')[0].split(' (')[0].trim(), kern = figurKern(f.name);
    const formen = new Set([f.name, kern0, kern]);
    const teile = kern.split(' ');
    for(const t of teile) if(t.startsWith('„')) formen.add(t.replace(/[„“"]/g,''));
    if(teile.length >= 2){ formen.add(teile[0].replace(/[„“"]/g,'')); formen.add(teile[teile.length-1].replace(/[„“"]/g,'')); }
    for(const form of formen) if(form.length >= 3) (kandidaten[form] = kandidaten[form] || new Set()).add(f.nr);
  }
  const alias = {};
  for(const [form, nrs] of Object.entries(kandidaten)) if(nrs.size === 1) alias[form] = [...nrs][0];
  const roh = text.replace(/\\*\\*/g, '');
  const escH = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  const formen = Object.keys(alias).sort((a,b) => b.length - a.length)
    .map(a => a.replace(/[.*+?^${}()|[\\]\\\\]/g, '\\\\$&'));
  if(!formen.length) return escH(roh);
  const muster = new RegExp('(?<![\\\\wÀ-ÿ-])(' + formen.join('|') + ')(?![\\\\wÀ-ÿ-])', 'g');
  const stopvor = new Set(['im','in','sein','seine','seinem','seinen','ihr','ihre','ihrem','ihren','der','die','das','dem','den','des','zur','zum','von','mit','für','Familie']);
  let aus = '', pos = 0, m;
  while((m = muster.exec(roh)) !== null){
    const form = m[1], nr = alias[form];
    const kern = figurKern(FIGUREN.find(x => x.nr === nr).name), teile = kern.split(' ');
    let ok = true;
    if(!form.includes(' ') && form !== kern && teile.length >= 2){
      const vorW = roh.slice(0, m.index).trimEnd().split(/\\s+/);
      const vor = (vorW[vorW.length-1] || '').replace(/[→/(:;,„]/g,'');
      const nachW = roh.slice(m.index + form.length).trimStart().split(/\\s+/);
      const nach = (nachW[0] || '').replace(/[→/):;,.“]/g,'');
      if(form === teile[teile.length-1] && form !== teile[0]){
        if(stopvor.has(vor)) ok = false;
        if(/^[A-ZÀ-Þ]/.test(vor) && !['Familie','Hauptmann','Oberst','Oberstin','Generalin','General','Dr','Sergeant','Leutnantin','Leutnant','Kapitänin','Kapitän'].includes(vor) && !/(führerin|führer|leitung|kommandantin|kommandant)$/.test(vor)) ok = false;
      }
      if(form === teile[0] && /^[A-ZÀ-Þ]/.test(nach) && nach !== teile[teile.length-1]) ok = false;
    }
    if(!ok) continue;
    aus += escH(roh.slice(pos, m.index));
    aus += nr === eigeneNr ? '<strong>' + escH(form) + '</strong>'
      : '<a class="hierarchie-link" href="charaktere.html#figur-' + nr + '">' + escH(form) + '</a>';
    pos = m.index + form.length;
  }
  return aus + escH(roh.slice(pos));
}
function zeigeFigurRoman(nr, knopf){
  const f = FIGUREN.find(x => x.nr === nr);
  if(!f) return;
  const ziel = knopf.closest('.klapp-inhalt').querySelector('.figurkarte');
  const bilder = f.bilder.map((b,i) =>
    '<figure><img loading="lazy" src="' + b + '" alt="' + f.name + '"><figcaption>'
    + ['Referenz','Stimmung','Freizeit'][i] + '</figcaption></figure>').join('');
  const teile = Object.entries(f.abschnitte).map(([k,v]) =>
    '<details class="klapp"><summary>' + k + '</summary><div class="klapp-inhalt"><p>'
    + (k === 'Hierarchie' ? hierarchieHTML(v, f.nr) : v.replace(/\\*\\*/g, ''))
    + '</p></div></details>').join('');
  ziel.innerHTML = '<h3>' + f.name + '</h3><p><strong>' + f.rolle + '</strong></p>'
    + '<div class="drei-bilder-roman">' + bilder + '</div>' + teile
    + '<p><a href="charaktere.html#figur-' + f.nr + '">Ganze Figur auf der Charaktere-Seite</a></p>';
}
</script>
"""


SPOTIFY_AKTE = {1: '408STC21xpDS91DBPj534W', 2: '6uCndvqO1FeqAr1bZQVDzF', 3: '2wTq4ojObGp0cpd4V1q0M8', 4: '4dg42arBMh9YbONXzWLAcw', 5: '3WnlX633u4g69IETGrWF3G'}
def spotify_embed(akt):
    pid = SPOTIFY_AKTE.get(akt)
    if not pid:
        return ""
    return ('<details class="klapp"><summary>Musik zu Akt ' + str(akt) + ' (Spotify)</summary>'
            '<div class="klapp-inhalt"><iframe style="border-radius:12px" '
            f'src="https://open.spotify.com/embed/playlist/{pid}?utm_source=generator&theme=0" '
            'width="100%" height="352" frameborder="0" loading="lazy" '
            'allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"></iframe>'
            '<p>Ohne Spotify-Login etwa 30 Sekunden Vorschau je Song, eingeloggt ganz.</p>'
            '</div></details>')


MISSIONEN_ROMAN = {
 1: [("Der warme Container", "Container öffnen, Silk sichern und Yara und Noa herausholen."),
     ("Die Klinik ohne Namen", "Das Ledger der Klinik holen, bevor es jemand anderes tut."),
     ("Wegwerfagenten", "Den Hafen schützen und beweisen, wer die Sabotage bezahlt."),
     ("Samen", "Den Namen über den toten Briefkasten sichern oder löschen."),
     ("Was rettet und tötet", "Die Silk-Charge retten und den Datenkern stoppen.")],
 2: [("Der Konvoi", "Wasser, Medizin und Ersatzteile gemeinsam nach Shinju-Stadt bringen."),
     ("Die Zeremonie", "Die Zeremonie sichern, ohne Shinju zur Bühne zu machen."),
     ("Das Veteranenlager", "Im Veteranenlager den Verräter finden, ohne Unschuldige zu opfern."),
     ("Sandtrap", "Konvoi, Delegation und Siedler auf derselben Straße durchbringen."),
     ("Die Namensliste", "Entscheiden, wer auf der Namensliste steht und wer nicht existiert.")],
 3: [("Die Liste sichern", "Die Liste sichern, bevor Tunguska sie zum Beweisstück macht."),
     ("Mario finden", "Mario finden, tot oder lebend, und die Wahrheit über die Liste."),
     ("Zwei Befehle", "Den Zugriff auf den Datenkern vorbereiten, gegen zwei Befehle."),
     ("Der Sin-Eater wartet", "Durch Anselms Korridor zum Depot, Kinder an Bord."),
     ("293 Punkte", "Über Datenkern, Schulden und Cube-Akten entscheiden.")],
}

def haupttrack(band):
    """Default-Pfad (erste Entscheidung) aus den Manuskripten, wie Hoerbuch."""
    entscheidungen = {}
    for nr in range(1, 6):
        text = (ROOT / f"band{band}/manuskript/akt{nr}.md").read_text(encoding="utf-8")
        teile = re.split(r"^## (\d+)\s*$", text, flags=re.M)
        for i in range(1, len(teile), 2):
            ziele = []
            for zeile in teile[i + 1].splitlines():
                m = re.match(r"^\*\*(?:\[(\d+)\]|\[Weiter → (\d+)\])\*\*\s*(.*?)(?:\s*→\s*(\d+))?$", zeile.strip())
                if m:
                    ziele.append(int(m.group(4) or m.group(2)))
            entscheidungen[int(teile[i])] = ziele
    pfad, n = [], 1
    while n in entscheidungen and n not in pfad:
        pfad.append(n)
        if not entscheidungen[n]:
            break
        n = entscheidungen[n][0]
    return set(pfad)

def akt_titel(nr, roh):
    """Einheitlich 'Akt N: Titel', ohne Band-Angabe, Doppelpunkt statt Gedankenstrich."""
    roh = roh.lstrip("# ").strip()
    m = re.search(rf"Akt {nr}\s*[:\u2014-]\s*(.+)$", roh)
    if m:
        titel = m.group(1).strip()
    else:
        m = re.match(r"Band \d+:\s*(.+?)\s*\u2014\s*Akt \d+$", roh)
        titel = m.group(1).strip() if m else roh
    return f"Akt {nr}: {titel}"

_LESEZEIT_CACHE = {}
def lesezeit_span(manuskript_rel, akt):
    """Geschätzte Haupttrack-Lesezeit je Akt, generisch aus dem Manuskript."""
    if manuskript_rel not in _LESEZEIT_CACHE:
        _LESEZEIT_CACHE[manuskript_rel] = lesezeiten(ROOT / manuskript_rel)
    eintrag = _LESEZEIT_CACHE[manuskript_rel][akt]
    return (' <span style="color:var(--text);text-transform:none;font-weight:400">· '
            + esc(lesezeit_text(eintrag)) + '</span>')

def abschnitt_titel(n, haupt):
    marke = ' <span style="color:var(--text);text-transform:none">Haupttrack</span>' if n in haupt else ""
    return f"Abschnitt {n}{marke}"

def pseudo_mission(band, akt):
    titel, ziel = MISSIONEN_ROMAN[band][akt - 1]
    seite = "missionen.html" if band == 1 else f"missionen{band}.html"
    weiter = (f"Danach hier mit Akt {akt + 1} weiterlesen." if akt < 5
              else "Danach den Ausgang eintragen, er geht in den Folgeband.")
    inhalt = (f"<p>Jetzt wird gespielt, was Akt {akt} erzählt hat. Ziel: {esc(ziel)}</p>"
              f'<p><a href="{seite}#mission-{akt}" style="display:inline-block;padding:.6rem 1rem;'
              f'border:1px solid var(--akzent);border-radius:.5rem;color:var(--akzent);'
              f'font-weight:800;text-decoration:none">Mission {akt} — {esc(titel)} spielen →</a></p>'
              "<p>150 Punkte für die Geschichte, 300 Punkte für das volle Spiel. "
              f"Ausgang und Zustand eintragen. {weiter}</p>")
    return details(f"Mission {akt} — {titel} spielen", inhalt, id_=f"mission-{akt}-spielen")


def baue_roman(caps):
    haupt = haupttrack(1)
    akte = []
    for nr in range(1, 6):
        text = (ROOT / f"band1/manuskript/akt{nr}.md").read_text(encoding="utf-8")
        titel = akt_titel(nr, text.splitlines()[0])
        teile = re.split(r"^## (\d+)\s*$", text, flags=re.M)
        abschnitte = []
        akt_figuren = []
        for i in range(1, len(teile), 2):
            n, body = int(teile[i]), teile[i + 1]
            entscheidungen, rest = [], []
            for zeile in body.splitlines():
                m = re.match(r"^\*\*(?:\[(\d+)\]|\[Weiter → (\d+)\])\*\*\s*(.*?)(?:\s*→\s*(\d+))?$", zeile.strip())
                if m:
                    ziel = m.group(4) or m.group(2)
                    label = m.group(3) or "Weiter"
                    entscheidungen.append((int(ziel), label))
                else:
                    rest.append(zeile)
            img = bild(ROOT / f"bilder/abschnitte/abschnitt-{n:03d}.webp", f"abschnitt-{n:03d}.webp")
            wahl = ""
            if entscheidungen:
                wahl = '<ul class="entscheidungen">' + "".join(
                    f'<li><a href="#abschnitt-{z}" data-abschnitt="abschnitt-{z}">{inline(l)} → Abschnitt {z}</a></li>'
                    for z, l in entscheidungen) + "</ul>"
            wirkung = ""
            if entscheidungen:
                zeilen = "".join(
                    f'<li>{inline(l)}'
                    + (' <strong>Default · Auto weiter</strong>' if i == 0 else '')
                    + f' → Abschnitt {z}</li>'
                    for i, (z, l) in enumerate(entscheidungen))
                wirkung = ('<details class="klapp"><summary>Auswirkungen für die Mission</summary>'
                           '<div class="klapp-inhalt"><p>Was deine Entscheidung hier für die '
                           'Mission des Akts verändert. Würfel verändern nur die Missionslage, '
                           'nie direkt den Textweg.</p><ul>' + zeilen + '</ul></div></details>')
            treffer = figuren_treffer(body); akt_figuren.append(treffer)
            inhalt = figure(img, caps.get(n, f"Abschnitt {n}")) + chips_feld(treffer, "Figuren in diesem Abschnitt") + md_html("\n".join(rest)) + wahl + wirkung
            abschnitte.append(details(abschnitt_titel(n, haupt), inhalt, id_=f"abschnitt-{n}"))
        akte.append(details(esc(titel) + lesezeit_span('band1/manuskript', nr), spotify_embed(nr) + figuren_akt(akt_figuren) + "".join(abschnitte) + pseudo_mission(1, nr), offen=(nr == 1)))
    zustand_felder = ["Alarmstufe (0–3)", "Zeit / Frist", "Zielpunkte", "Ruf PanOceania",
                      "Ruf Shasvastii", "Schulden (wer, bei wem)", "Informationen",
                      "Ausrüstung", "Verletzungen und psychische Belastung", "Gedenkliste"]
    zustand = ('<div class="zustand"><p>Wird lokal in deinem Browser gespeichert.</p>' + "".join(
        f'<label>{esc(f)}<input data-zustand="{esc(f)}"></label>' for f in zustand_felder) +
        md_html((ROOT / "band1/ZUSTANDSBLATT.md").read_text(encoding="utf-8")) + "</div>")
    erst = erst_register_links(md_html((ROOT / "band1/ERSTVORKOMMEN-REGISTER.md").read_text(encoding="utf-8")))
    inhalt = (figure(bild(ROOT/"bilder/titel/titel-roman.webp","titel-roman.webp",1000),"Titelbild Roman · Mara Voss und Sshae im Regen von Porto Azul.")+'<p><button id="weiterlesen" type="button" hidden>Weiterlesen, wo du warst</button></p>'
              '<div class="lesespalte">' + "".join(akte) +
              details("Zustandsblatt", zustand) +
              details("Erstvorkommen-Register", erst) + "</div>" + FIGUR_SCRIPT.replace("__FIGUREN__", json.dumps(figuren_daten(), ensure_ascii=False)))
    return seite("Roman", "280 Abschnitte in fünf Akten. Entscheidungen sind Links, "
                 "Würfel verändern nur die Missionslage, nie direkt den Textweg.", inhalt, "roman.html")

def baue_missionen(caps):
    text = (ROOT / "missionsbuch/MISSIONSBUCH.md").read_text(encoding="utf-8")
    kopf, rest = text.split("# Mission 1", 1)
    rest = "# Mission 1" + rest
    teile = re.split(r"^# Mission (\d+) — (.+)$", rest, flags=re.M)
    zuordnung = [("Mission Objectives", ["Ziele und Zielpunkte"]),
                 ("Forces and Deployment", ["Schauplatz und Aufstellung", "Karte beschreiben und nachbauen", "Teams und Figuren"]),
                 ("Scenario Special Rules", ["Ablauf", "Spezialisten und Zivilisten"]),
                 ("End of the Mission", ["Ausgangsstufen"])]
    bloecke = []
    einfuehrung = re.split(r"^## ", kopf, flags=re.M)[1:]
    for teil in einfuehrung:
        t, _, b = teil.partition("\n")
        bloecke.append(details(esc(t.strip()), md_html(b)))
    for i in range(1, len(teile), 3):
        nr, titel, body = int(teile[i]), teile[i + 1].strip(), teile[i + 2]
        schluss = ""
        if nr == 5 and "## Wertung" in body:
            body, schluss = body.split("## Wertung", 1)
            schluss = "## Wertung" + schluss
        abschnitte = {}
        for teil in re.split(r"^## ", body, flags=re.M)[1:]:
            t, _, b = teil.partition("\n")
            abschnitte[t.strip()] = b
        innen = figure(f"assets/img/mission-band1-{nr}.webp", f"Stimmungsbild Mission {nr} — {titel}: beide Teams am Schauplatz.")
        briefing = ""
        for name in ["Zweite Sicht", "Briefing"]:
            if name in abschnitte:
                briefing += f"<h3>{name}</h3>" + md_html(abschnitte.pop(name))
        innen += details("Briefing — zweite Sicht", briefing)
        for ziel, quellen in zuordnung:
            inhalt = ""
            for q in quellen:
                for name in list(abschnitte):
                    if name == q or name.startswith("Auto-Player"):
                        if ziel == "Scenario Special Rules" or name == q:
                            inhalt += f"<h3>{esc(name)}</h3>" + md_html(abschnitte.pop(name))
            if ziel == "Forces and Deployment":
                svg = sorted((ROOT / "missionsbuch/svg").glob(f"mission{nr}-*.svg"))[0]
                shutil.copy(svg, OUT / "assets" / svg.name)
                cap = caps[nr - 1] if nr - 1 < len(caps) else f"Karte zu Mission {nr}"
                inhalt += (f'<figure><img loading="lazy" src="assets/{svg.name}" alt="{esc(cap)}">'
                           f"<figcaption>{esc(cap)}</figcaption></figure>")
            if inhalt:
                innen += details(ziel, inhalt)
        for name, b in abschnitte.items():  # nichts verlieren
            innen += details(esc(name), md_html(b))
        innen += details("Listen (Infinity Army)", listen_html(1, nr))
        bloecke.append(details(f"Mission {nr} — {esc(titel)}", innen, offen=(nr == 1), id_=f"mission-{nr}",
                               farbe="#57d977" if nr % 2 == 0 else "#4da3ff"))
        if schluss:
            for teil in re.split(r"^## ", schluss, flags=re.M)[1:]:
                t, _, b = teil.partition("\n")
                bloecke.append(details(esc(t.strip()), md_html(b)))
    for name, cap_i in [("marker.svg", 5), ("zustandsblatt.svg", 6)]:
        shutil.copy(ROOT / "missionsbuch/svg" / name, OUT / "assets" / name)
        cap = caps[cap_i] if cap_i < len(caps) else name
        bloecke.append(details(esc(cap.split(":")[0]),
                       f'<figure><img loading="lazy" src="assets/{name}" alt="{esc(cap)}">'
                       f"<figcaption>{esc(cap)}</figcaption></figure>"))
    bloecke.insert(0, figure(bild(ROOT/"bilder/titel/titel-missionsbuch.webp","titel-missionsbuch.webp",1000),"Titelbild Missionsbuch · Mara, Denis und Lina am warmen Container."))
    return seite("Missionsbuch", "Fünf Missionen, PanOceania gegen Shasvastii, immer mit "
                 "zweiter Sicht und Auto-Player. Classified-Punkte zählen mit, Maximum 55.",
                 "".join(bloecke), "missionen.html")

def baue_charaktere(caps):
    text = (ROOT / "charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8")
    teile = re.split(r"^## (\d+)\. (.+)$", text, flags=re.M)
    namen = [{"nr": int(teile[i]), "name": teile[i + 1].strip()}
             for i in range(1, len(teile), 3)]
    figuren, fraktionen = [], set()
    for i in range(1, len(teile), 3):
        nr, name, body = int(teile[i]), teile[i + 1].strip(), teile[i + 2]
        bilder = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", body)
        rolle_m = re.search(r"^\*\*(.+?)\*\*$", body, re.M)
        rolle = rolle_m.group(1) if rolle_m else ""
        fraktion = rolle.split("·")[0].strip()
        fraktionen.add(fraktion)
        farbe = next((v for k, v in FARBEN.items() if fraktion.startswith(k)), "#b8c4ce")
        unterschriften = caps.get(name, [])
        figuren_html = '<div class="drei-bilder">'
        for j, (alt, pfad) in enumerate(bilder[:3]):
            src = (ROOT / "charakterbuch" / pfad).resolve()
            cap = unterschriften[j] if j < len(unterschriften) else alt
            figuren_html += figure(bild(src, f"figur-{nr:02d}-{j+1}.webp", 600), cap)
        figuren_html += "</div>"
        # Felder nach **Label:** trennen
        felder, aktuell, puffer = {}, "Beschreibung", []
        for zeile in body.splitlines():
            m = re.match(r"^\*\*([^*]+):\*\*\s*(.*)$", zeile)
            if m and not zeile.startswith("**Prompt-Profil"):
                felder.setdefault(aktuell, []).extend(puffer); puffer = []
                aktuell = m.group(1).strip()
                if m.group(2): puffer.append(m.group(2))
            elif zeile.startswith("**Prompt-Profil"):
                continue
            else:
                puffer.append(zeile)
        felder.setdefault(aktuell, []).extend(puffer)
        gruppen = [("Beschreibung", ["Beschreibung", "Leben und Familie", "Preis", "Andenken", "Beziehungen"]),
                   ("Werdegang", [k for k in felder if k.startswith("Werdegang")]),
                   ("Hierarchie", ["Hierarchie"]),
                   ("Roman: Open or Burn", ["Roman: Open or Burn", "Der warme Container"]),
                   ("Freizeit", ["Freizeit"])]
        innen = f"<p><strong>{esc(rolle)}</strong></p>" + figuren_html
        verwendet = set()
        for titel, keys in gruppen:
            inhalt = ""
            for k in keys:
                if k in felder:
                    verwendet.add(k)
                    if k == "Hierarchie":
                        inhalt += ("<p>" + hierarchie_html(
                            " ".join(x.strip() for x in felder[k] if x.strip()),
                            nr, namen) + "</p>")
                    else:
                        inhalt += md_html("\n".join(felder[k]))
            if inhalt:
                innen += details(titel, inhalt)
        for k, v in felder.items():
            if k not in verwendet and md_html("\n".join(v)).strip():
                innen += details(esc(k), md_html("\n".join(v)))
        suchtext = esc((name + " " + rolle).lower())
        figuren.append(
            f'<div data-figur="{suchtext}" data-fraktion="{esc(fraktion)}">'
            + details(f"{nr}. {esc(name)}", innen, farbe=farbe,
                      id_=f"figur-{nr}") + "</div>")
    optionen = "".join(f'<option>{esc(f)}</option>' for f in sorted(fraktionen))
    kopf = (f'<div class="filter"><input type="search" id="suche" placeholder="Name oder Rolle suchen">'
            f'<select id="fraktion"><option value="">Alle Fraktionen</option>{optionen}</select>'
            f'<span id="treffer"></span></div>')
    grafiken = ""
    for datei, titel in [("befehlskette.svg", "Befehlsketten"), ("politik.svg", "Politisches System")]:
        shutil.copy(ROOT / "charakterbuch/svg" / datei, OUT / "assets" / datei)
        grafiken += details(titel, f'<figure><img loading="lazy" src="assets/{datei}" '
                            f'alt="{titel}"><figcaption>{titel} — Grafik aus dem Charakterbuch.</figcaption></figure>')
    return seite("Charakterbuch", "46 Charaktere mit Beschreibung, Werdegang, Hierarchie, "
                 "Container-Kontakt und Freizeit. Drei Bilder je Figur.",
                 figure(bild(ROOT/"bilder/titel/titel-charakterbuch.webp","titel-charakterbuch.webp",1000),"Titelbild Charakterbuch · Mara, Sshae, Ithil und Vorn.") + kopf + "".join(figuren) + grafiken, "charaktere.html")

def main():
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    IMG.mkdir(parents=True, exist_ok=True)
    roman_caps, mission_caps, figur_caps = unterschriften()
    (OUT / "assets/style.css").write_text(CSS, encoding="utf-8")
    (OUT / "assets/app.js").write_text(JS, encoding="utf-8")
    karten = "".join(
        f'<div class="karte"><a href="{d}"><h2>{t}</h2></a><p>{b}</p>'
        f'<a class="pdf" href="{d}">{online}</a> '
        + (f'<a class="pdf" href="pdf/{pdf}" download>PDF herunterladen · {info}</a>' if pdf else '')
        + '</div>' for d, t, b, pdf, info, online in [
            ("roman.html", "Roman", "Mara Voss öffnet in Porto Azul einen warmen Container — und findet Menschen, "
             "die es offiziell nicht geben darf. Du entscheidest, wen sie rettet, wem sie glaubt "
             "und welchen Preis sie dafür zahlt.",
             "Open-or-Burn-Band1.pdf", "185 Seiten · 18 MB", "Online lesen"),
            ("missionen.html", "Missionsbuch", "Spiele die Einsätze selbst am Tisch: den Container öffnen, eine Mutter und ihr Kind "
             "retten, die Klinik halten — PanOceania gegen Shasvastii, und nicht jeder kommt nach Hause.",
             "Open-or-Burn-Missionsbuch.pdf", "21 Seiten · 0,2 MB", "Online spielen"),
            ("charaktere.html", "Charakterbuch", "Wer sind diese Menschen? Soldaten, Ärzte, Händler, Aliens und ihre Familien, "
             "mit Bildern, Leben, Liebe, Fehlern und dem Preis, den sie zahlen.",
             "Open-or-Burn-Charakterbuch.pdf", "51 Seiten · 14 MB", "Online ansehen"),
            ("hoerbuch.html", "Hörbuch", "Höre Maras Geschichte in Porto Azul. Lass sie einfach laufen oder entscheide selbst, "
             "wie es weitergeht.", "", "", "Online hören")])
    karten = ('<style>.karte a{text-decoration:none}.pdf{display:inline-block;margin-top:.6rem;'
              'padding:.55rem .9rem;border:1px solid var(--akzent);border-radius:.5rem;'
              'color:var(--akzent);font-weight:700}</style>') + karten
    cover = bild(ROOT / "bilder/titel/titel-roman.webp", "titel-roman.webp", 1000)
    titel_m = bild(ROOT / "bilder/titel/titel-missionsbuch.webp", "titel-missionsbuch.webp", 1000)
    titel_c = bild(ROOT / "bilder/titel/titel-charakterbuch.webp", "titel-charakterbuch.webp", 1000)
    start = figure(cover, "Titelbild Roman · Mara Voss und Sshae im Regen von Porto Azul.") + figure(titel_m, "Titelbild Missionsbuch · Mara, Denis und Lina am warmen Container.") + figure(titel_c, "Titelbild Charakterbuch · Mara, Sshae, Ithil und Vorn.") + f'<div class="karten">{karten}</div>'
    (OUT / "index.html").write_text(seite(
        "Open or Burn", "Band 1: PanOceania gegen Shasvastii in Porto Azul. "
        "Schön, aber mit Preis. Ein playable book für Erwachsene.", start, "index.html"), encoding="utf-8")
    (OUT / "roman.html").write_text(baue_roman(roman_caps), encoding="utf-8")
    (OUT / "missionen.html").write_text(baue_missionen(mission_caps), encoding="utf-8")
    (OUT / "charaktere.html").write_text(baue_charaktere(figur_caps), encoding="utf-8")
    print("HTML gebaut:", OUT)

if __name__ == "__main__":
    main()
