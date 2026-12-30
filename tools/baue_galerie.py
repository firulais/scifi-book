#!/usr/bin/env python3
"""Erzeugt docs/galerie.html aus den Bildern (und Bildtexten) der Web-Seiten.

Aufruf aus dem Repo-Ordner:  python3 tools/baue_galerie.py
"""
import html
import json
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"

GRUPPEN = [
    ("Charaktere", ["charaktere.html", "charaktere4.html", "charaktere5.html"]),
    ("Band 1 · PanO", ["roman.html"]),
    ("Band 1 · Shasvastii", ["roman-shasvastii.html"]),
    ("Band 2", ["roman2.html"]),
    ("Band 3", ["roman3.html"]),
    ("Band 4 · PanO", ["roman4.html"]),
    ("Band 4 · ALEPH", ["roman4-aleph.html"]),
    ("Band 5 · PanO", ["roman5.html"]),
    ("Band 5 · ALEPH", ["roman5-aleph.html"]),
    ("Missionen", ["missionen.html", "missionen2.html", "missionen3.html",
                   "missionen4.html", "missionen5.html"]),
]

IMG = re.compile(r"<img\b[^>]*>")
ATTR = re.compile(r'(src|alt)="([^"]*)"')


# Abschnittsbilder, die (noch) nicht alle in einer Seite eingebunden sind
ORDNER = {"Band 4 · PanO": "band4-pano", "Band 4 · ALEPH": "band4-aleph",
          "Band 5 · PanO": "band5-pano", "Band 5 · ALEPH": "band5-aleph"}


def dazu(name, liste):
    if name not in ORDNER:
        return liste
    da = {src.split("?")[0] for src, _ in liste}
    # Band 4 PanO: im Ordner liegen auch 228 ungepruefte Pool-Bilder;
    # nur die 52 Knoten-/Probe-Bilder gehoeren in die Galerie.
    knoten = {1, 131, 261, 7, 137, 267, 13, 143, 273, 19, 149, 280, 25, 155, 31, 161, 37, 40, 168, 169, 43, 175, 49, 181, 182, 56, 57, 187, 63, 193, 69, 199, 75, 205, 81, 211, 87, 217, 93, 224, 225, 99, 231, 105, 237, 112, 113, 243, 119, 249, 125, 255} | {*range(2,7),*range(8,13),*range(14,19),*range(20,25),*range(26,31),*range(32,37),38,39,41,42,*range(44,49),*range(50,56)} | __import__("baue_band45")._AKT2BIS4_PANO | __import__("baue_band45")._AKT5_PANO if name == "Band 4 · PanO" else None
    for datei in sorted((DOCS / "assets/img").glob(ORDNER[name] + "-abschnitt-*.webp")):
        if knoten is not None and int(datei.stem.rsplit("-", 1)[1]) not in knoten:
            continue
        src = "assets/img/" + datei.name
        if src not in da:
            liste.append([src, "Abschnitt %d" % int(datei.stem.rsplit("-", 1)[1])])
    liste.sort(key=lambda b: ("abschnitt-" in b[0], b[0]))
    return liste


def bilder(seiten):
    gesehen, liste = set(), []
    for seite in seiten:
        pfad = DOCS / seite
        if not pfad.exists():
            continue
        for tag in IMG.findall(pfad.read_text(encoding="utf-8")):
            a = dict(ATTR.findall(tag))
            src = a.get("src", "")
            if not src.startswith("assets/img/") or src.endswith(".svg") or src in gesehen:
                continue
            if not (DOCS / src.split("?")[0]).exists():
                continue
            gesehen.add(src)
            liste.append([src, html.unescape(a.get("alt", ""))])
    return liste


daten = [[name, dazu(name, bilder(seiten))] for name, seiten in GRUPPEN]
daten = [g for g in daten if g[1]]
nav = re.search(r"<nav>.*?</nav>", (DOCS / "index.html").read_text(encoding="utf-8"), re.S).group(0)
nav = nav.replace(" class=aktiv", "")

SEITE = """<!DOCTYPE html>
<html lang="de" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Galerie — Playable Books Human Sphere</title>
<link rel="stylesheet" href="assets/style.css">
<style>
.filter{display:flex;flex-wrap:wrap;gap:.4rem;margin:1rem 0}
.filter button{padding:.45rem .8rem;border:1px solid var(--akzent);border-radius:2rem;background:none;color:var(--akzent);font:inherit;cursor:pointer}
.filter button[aria-pressed=true]{background:var(--akzent);color:#111;font-weight:700}
#suche{width:100%;max-width:28rem;padding:.5rem .7rem;font:inherit}
#raster{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,17rem),1fr));gap:.6rem;margin:1rem 0}
#raster button{padding:0;border:0;background:#0003;border-radius:.5rem;overflow:hidden;cursor:zoom-in;aspect-ratio:16/10}
#raster img{width:100%;height:100%;object-fit:contain;display:block}
dialog{border:0;padding:0;background:#000;color:#eee;max-width:100vw;max-height:100vh;width:100vw;height:100vh}
dialog figure{margin:0;height:100%;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:.6rem}
dialog img{max-width:96vw;max-height:74vh}
dialog figcaption{max-width:60rem;padding:0 1rem;text-align:center;font-size:.95rem}
.steuer{display:flex;gap:.6rem}
.steuer button{font-size:1.4rem;padding:.3rem 1.2rem;background:#222;color:#eee;border:1px solid #666;border-radius:.4rem}
</style>
</head>
<body>
<header>
<div class="kopf"><a class="marke" href="index.html">Playable Books Human Sphere</a>
__NAV__
<button id="thema" type="button" aria-label="Hell oder dunkel umschalten">Hell/Dunkel</button></div>
</header>
<main>
<h1>Galerie</h1>
<div class="filter" id="gruppen"></div>
<input id="suche" type="search" placeholder="Suchen: Name, Abschnitt 137 …" aria-label="Bilder suchen">
<p id="zahl" class="reihe"></p>
<div id="raster"></div>
</main>
<dialog id="gross"><figure><img alt=""><figcaption></figcaption>
<div class="steuer"><button data-s="-1" aria-label="Vorheriges Bild">‹</button><button data-s="0" aria-label="Schließen">✕</button><button data-s="1" aria-label="Nächstes Bild">›</button></div></figure></dialog>
<script src="assets/app.js?v=20261230g"></script>
<script>
const DATEN=__DATEN__;
const raster=document.getElementById('raster'),dlg=document.getElementById('gross'),
  such=document.getElementById('suche'),gr=document.getElementById('gruppen');
let gruppe=0,liste=[],nr=0;
function zeige(){
  const q=such.value.trim().toLowerCase();
  liste=DATEN[gruppe][1].filter(b=>!q||(b[1]+' '+b[0]).toLowerCase().includes(q));
  raster.textContent='';
  liste.forEach((b,i)=>{const k=document.createElement('button'),im=new Image();
    k.type='button';im.loading='lazy';im.alt=b[1];im.src=b[0];k.append(im);
    k.onclick=()=>{oeffneBild(i);dlg.showModal();};raster.append(k);});
  document.getElementById('zahl').textContent=liste.length+' Bilder';
  [...gr.children].forEach((k,i)=>k.setAttribute('aria-pressed',i===gruppe));
}
function oeffneBild(i){nr=(i+liste.length)%liste.length;
  dlg.querySelector('img').src=liste[nr][0];dlg.querySelector('img').alt=liste[nr][1];
  dlg.querySelector('figcaption').textContent=liste[nr][1];}
DATEN.forEach((g,i)=>{const k=document.createElement('button');k.type='button';k.textContent=g[0];
  k.onclick=()=>{gruppe=i;zeige();};gr.append(k);});
such.oninput=zeige;
dlg.querySelectorAll('[data-s]').forEach(k=>k.onclick=()=>{const s=+k.dataset.s;s?oeffneBild(nr+s):dlg.close();});
dlg.addEventListener('keydown',e=>{if(e.key==='ArrowRight')oeffneBild(nr+1);if(e.key==='ArrowLeft')oeffneBild(nr-1);});
zeige();
</script>
</body>
</html>
"""

seite = SEITE.replace("__NAV__", nav).replace(
    "__DATEN__", json.dumps(daten, ensure_ascii=False).replace("</", "<\\/"))
(DOCS / "galerie.html").write_text(seite, encoding="utf-8")
print("docs/galerie.html:", ", ".join(f"{n} {len(b)}" for n, b in daten))
