#!/usr/bin/env python3
"""Erzeugt docs/zeitlinie.html aus ZEITLINIE.md (einzige Textquelle)."""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

STIL = """.karte img{width:100%;border-radius:.5rem}
.filter{position:sticky;top:0;z-index:2;background:var(--bg);display:flex;flex-wrap:wrap;gap:.4rem;padding:.6rem 0}
.filter button{border:1px solid var(--linie);background:var(--karte);color:var(--text);border-radius:2rem;padding:.45rem .8rem;font:inherit}
.filter button[aria-pressed=true]{background:var(--akzent);border-color:var(--akzent);color:#fff}
.linie{list-style:none;margin:1rem 0;padding:0 0 0 1.6rem;border-left:3px solid var(--linie)}
.linie li{position:relative;margin:0 0 1.6rem;transition:opacity .25s}
.linie li::before{content:"";position:absolute;left:calc(-1.6rem - 9.5px);top:.3rem;width:16px;height:16px;border-radius:50%;background:var(--akzent);box-shadow:0 0 0 4px var(--bg)}
.linie li.blass{opacity:.22}
.jahr{font-weight:800;color:var(--akzent);letter-spacing:.04em}
.linie h3{margin:.1rem 0 .3rem}.linie p{margin:0}
.mensch p{margin:.3rem 0}
.karte a{color:var(--akzent)}
"""

SKRIPT = """<script>
document.querySelectorAll('.filter button').forEach(function(b){b.addEventListener('click',function(){
document.querySelectorAll('.filter button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});
var f=b.dataset.f;
document.querySelectorAll('.linie li').forEach(function(li){li.classList.toggle('blass',!!f&&li.dataset.t.split(' ').indexOf(f)<0)});
})});
</script>
"""

KOPF = r'''<!DOCTYPE html>
<html lang="de" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Zeitlinie — Playable Books Human Sphere</title>
<link rel="stylesheet" href="assets/style.css">
<style>
.karten .karte h2{font-size:1.25rem}
</style>
</head>
<body>
<header>
<div class="kopf"><a class="marke" href="index.html">Playable Books Human Sphere</a>
<nav><a href="index.html">Start</a><a href="roman.html">1 Roman</a><a href="missionen.html">1 Missionen</a><a href="roman2.html">2 Roman</a><a href="missionen2.html">2 Missionen</a><a href="roman3.html">3 Roman</a><a href="missionen3.html">3 Missionen</a><a href="roman4.html">4 PanO</a><a href="roman4-aleph.html">4 ALEPH</a><a href="missionen4.html">4 Missionen</a><a href="roman5.html">5 PanO</a><a href="roman5-aleph.html">5 ALEPH</a><a href="missionen5.html">5 Missionen</a><a href="charaktere.html">Charaktere</a><a href="charaktere4.html">4 Charaktere</a><a href="charaktere5.html">5 Charaktere</a><a href="zeitlinie.html" class=aktiv>Zeitlinie</a><a href="hoerbuch.html">1 Hörbuch</a><a href="hoerbuch2.html">2 Hörbuch</a><a href="hoerbuch3.html">3 Hörbuch</a><a href="hoerbuch-shasvastii.html">Shas Hörbuch</a><a href="hoerbuch4.html">4 Hörbuch</a><a href="hoerbuch4-aleph.html">4 ALEPH Hörbuch</a><a href="hoerbuch5.html">5 Hörbuch</a><a href="hoerbuch5-aleph.html">5 ALEPH Hörbuch</a></nav>
<button id="thema" type="button" aria-label="Hell oder dunkel umschalten">Hell/Dunkel</button></div>
</header>
'''

FUSS = r'''</main>
<footer>
<p>Gratis, inoffizieller Fan-Artikel. Eigener Text, eigene Figuren, eigene Bilder.
Keine offiziellen Logos, Artworks oder Regeltexte. Nicht von Corvus Belli herausgegeben oder geprüft.</p>
</footer>
<script src="assets/app.js?v=20261230a"></script>
</body>
</html>
'''


def inline(text):
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', html.escape(text, quote=False))


def bloecke(abschnitt):
    for block in re.split(r"(?m)^### ", abschnitt)[1:]:
        kopf, _, rest = block.partition("\n")
        yield [t.strip() for t in kopf.split("|")], [p.strip() for p in rest.strip().split("\n\n")]


def seite(md):
    teil = dict((t.split("\n", 1)[0].strip(), t.split("\n", 1)[1]) for t in re.split(r"(?m)^## ", md)[1:])
    o = ['<main>\n<p class="reihe">Infinity-Fan-Reihe · Autor: unclesrouge</p>\n<h1>Zeitlinie</h1>',
         f'<p class="untertitel">{inline(teil["Einleitung"].strip())}</p>',
         '<div class="filter"><button type="button" data-f="" aria-pressed="true">Alles</button>']
    for wert, name in (("PanO", "PanOceania"), ("Nomads", "Nomaden"), ("JSA", "Japan / Yu Jing"),
                       ("Shasvastii", "Shasvastii"), ("ALEPH", "ALEPH")):
        o.append(f'<button type="button" data-f="{wert}" aria-pressed="false">{name}</button>')
    o.append('</div>\n<ol class="linie">')
    for kopf, absaetze in bloecke(teil["Ereignisse"]):
        jahr, titel, tags = (kopf + [""])[:3]
        o.append(f'<li data-t="{tags}"><span class="jahr">{jahr}</span><h3>{inline(titel)}</h3><p>{inline(absaetze[0])}</p></li>')
    o.append('</ol>\n<p><small>NC = Neuer Kalender. Mit „vermutlich“ markierte Jahre sind nicht offiziell belegt.</small></p>')
    o.append('<h2>Unsere Geschichten darin</h2>\n<div class="karten">')
    for (titel, bild), absaetze in bloecke(teil["Geschichten"]):
        o.append(f'<section class="karte"><img loading="lazy" src="assets/img/{bild}.webp" alt="Titelbild {titel}"><h2>{inline(titel)}</h2>'
                 + "".join(f"<p>{inline(a)}</p>" for a in absaetze) + "</section>")
    o.append('</div>\n<h2>Wer was erlebt hat</h2>\n<div class="karten">')
    for zeile in teil["Menschen"].strip().split("\n")[2:]:
        wer, erlebt, heute = [z.strip() for z in zeile.strip("|").split("|")]
        o.append(f'<section class="karte mensch"><p><strong>{inline(wer)}</strong></p><p>{inline(erlebt)}</p><p><em>{inline(heute)}</em></p></section>')
    o.append("</div>\n")
    return KOPF.replace("</style>", STIL + "</style>") + "\n".join(o) + FUSS.replace("<script src", SKRIPT + "<script src")


def main():
    ziel = ROOT / "docs" / "zeitlinie.html"
    ziel.write_text(seite((ROOT / "ZEITLINIE.md").read_text(encoding="utf-8")), encoding="utf-8")
    print(ziel)


if __name__ == "__main__":
    main()
