#!/usr/bin/env python3
"""Erzeugt docs/zeitlinie.html aus ZEITLINIE.md (einzige Textquelle)."""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

STIL = """.karte img,.epoche img{width:100%;border-radius:.5rem}
.epoche{margin:.4rem 0 .6rem}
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
.filter select{width:100%;border:1px solid var(--linie);background:var(--karte);color:var(--text);border-radius:.6rem;padding:.55rem;font:inherit}
.alter{display:none;margin-top:.4rem;font-weight:700;color:var(--akzent)}
.alter.an{display:inline-block}
"""

SKRIPT = """<script>
(function(){
var fraktion='',wer=document.getElementById('wer');
function zeige(){
var o=wer.options[wer.selectedIndex],geb=o.value===''?null:+o.value,name=o.dataset.n;
document.querySelectorAll('.linie li').forEach(function(li){
var nc=li.dataset.nc,a=li.querySelector('.alter'),blass=!!fraktion&&li.dataset.t.split(' ').indexOf(fraktion)<0,t='';
if(geb!==null&&li.dataset.j){
if(nc===''||+nc<geb){t=name+' ist noch nicht geboren';blass=true;}
else{var j=+nc-geb;t=name+(+nc===72?' ist ':' war ')+(li.dataset.j==='v'?'etwa ':'')+j;}
}
a.textContent=t;a.classList.toggle('an',!!t);li.classList.toggle('blass',blass);
});
}
document.querySelectorAll('.filter button').forEach(function(b){b.addEventListener('click',function(){
document.querySelectorAll('.filter button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});
fraktion=b.dataset.f;zeige();
})});
wer.addEventListener('change',zeige);
})();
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
<script src="assets/app.js?v=20270102a"></script>
</body>
</html>
'''


GEGENWART = 72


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
    o.append('<select id="wer" aria-label="Figur wählen"><option value="">Wie alt war …? Figur wählen</option>')
    for zeile in teil["Alter"].strip().split("\n"):
        zellen = [z.strip() for z in zeile.strip("|").split("|")]
        if len(zellen) == 2 and zellen[1].isdigit():
            name = zellen[0]
            o.append(f'<option value="{GEGENWART - int(zellen[1])}" data-n="{name.split()[0]}">{name}</option>')
    o.append('</select></div>\n<ol class="linie">')
    zeitalter = {"vor NC 1": (1, "Entstehung und Abspaltung"), "NC 29": (2, "Expansion und Kolonialkriege"),
                 "NC 60": (3, "Die Combined Army"), "vermutlich NC 67": (4, "Von Flamestrike bis Shinju")}
    for kopf, absaetze in bloecke(teil["Ereignisse"]):
        jahr, titel, tags = (kopf + [""])[:3]
        zahl = re.search(r"NC (\d+)", jahr)
        # data-j: leer = kein Alter anzeigen, v = unsicheres Jahr
        art = "v" if "vermutlich" in jahr else ("s" if zahl or jahr == "vor NC 1" else "")
        epoche = ""
        if jahr in zeitalter:
            nr, name = zeitalter.pop(jahr)
            epoche = f'<figure class="epoche"><img loading="lazy" src="assets/img/zeit-{nr}.webp" alt="{name}"></figure>'
        o.append(f'<li data-t="{tags}" data-nc="{zahl.group(1) if zahl else ""}" data-j="{art}"><span class="jahr">{jahr}</span>{epoche}<h3>{inline(titel)}</h3><p>{inline(absaetze[0])}</p><span class="alter"></span></li>')
    o.append('</ol>\n<p><small>NC = Neuer Kalender. Mit „vermutlich“ markierte Jahre sind nicht offiziell belegt.</small></p>')
    o.append('<h2>Die offiziellen Bücher</h2>\n<p>Romane, Spielbände und Comic von Corvus Belli und Partnern, ungefähr in der Reihenfolge der Handlung. Die meisten Jahre sind Schätzungen.</p>\n<div class="karten">')
    for (titel, art, zeit), absaetze in bloecke(teil["Bücher"]):
        o.append(f'<section class="karte mensch"><p><span class="jahr">{inline(zeit)}</span></p><p><strong>{inline(titel)}</strong> · <small>{inline(art)}</small></p><p>{inline(absaetze[0])}</p></section>')
    o.append('</div>\n')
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
    ziel.write_text(seite((ROOT / "inhalt/ZEITLINIE.md").read_text(encoding="utf-8")), encoding="utf-8")
    print(ziel)


if __name__ == "__main__":
    main()
