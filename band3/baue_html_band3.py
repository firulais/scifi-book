#!/usr/bin/env python3
"""HTML Band 3 Two Lieutenants: roman3, missionen3, charaktere (72, Liste/Kacheln), Startseite Band-3-Block."""
import html as htmlmod, json, re, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import baue_html as H
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools/army"))
from listen_design import listen_html
ROOT = H.ROOT
DOCS = ROOT / "pages-upload/docs"
SPOTIFY3 = {1:'1o15JkFViKtcQ6Jtf4UaMn',2:'52uysfFvJrnRlg9y1z9ryv',3:'4bpr3zQbYrTXhOem8S0rgl',4:'7L0ZMiZnqouEF2VwRriywK',5:'64b3yaJOLfUBoKPrZLcSQa'}
SLUGS = {57:"mario-quintana",58:"elena-quintana",59:"lucia-ferrer",60:"bruno-salas",61:"nadia-okafor",
62:"ilya-sorokin",63:"carmen-ruiz",64:"rafael-nulo",65:"miriam-kade",66:"tobias-rehn",67:"pablo-reyes",
68:"ines-duarte",69:"vera-antonova",70:"anselm-vogt",71:"celeste-arnaud",72:"ruth-kaminski"}

def figuren72():
    text = (ROOT/"charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8")
    secs = re.split(r"\n(?=## \d+\. )", text)[1:]
    out = []
    for sec in secs:
        m = re.match(r"## (\d+)\. (.+)", sec); nr = int(m.group(1)); name = m.group(2).strip()
        role = ""; abschnitte = {}
        for key in ["Beschreibung","Leben und Familie","Werdegang","Preis","Andenken","Beziehungen","Hierarchie","Roman: Open or Burn","Roman: Paper Flag","Roman: Two Lieutenants","Roman: Shasvastii-Track","Roman: Listen-Verstärkung","Zeitlinie","Freizeit","Prompt-Profil"]:
            mm = re.search(rf"\*\*{re.escape(key)}[^*]*:\*\*\s*(.+?)(?:\n\n|\Z)", sec, re.S)
            if mm: abschnitte[key] = re.sub(r"\s+", " ", mm.group(1)).strip()
        for line in sec.splitlines()[1:4]:
            if line.strip().startswith("**") and ":" not in line:
                role = line.strip().strip("*")
        # Beschreibung: erster Fliesstext-Absatz nach der Rollenzeile
        paras = [x.strip() for x in sec.split("\n\n")]
        for para in paras[1:]:
            if para and not para.startswith("**") and not para.startswith("![") and not para.startswith("*"):
                abschnitte.setdefault("Beschreibung", re.sub(r"\s+", " ", para).strip())
                break
        bilder = [f"assets/img/figur-{nr:02d}-{i}.webp" for i in (1,2,3)]
        if nr >= 73:
            srcs = [ROOT/f"bilder/referenz/sheet-{nr}.webp", ROOT/f"bilder/stimmung/sheet-{nr}.webp", ROOT/f"bilder/freizeit/sheet-{nr}-freizeit.webp"]
            for src, dst in zip(srcs, bilder):
                d = DOCS/dst; d.parent.mkdir(parents=True, exist_ok=True)
                from PIL import Image as _Im
                im = _Im.open(src).convert("RGB"); im.thumbnail((600, 750)); im.save(d, quality=80)
        elif nr >= 57:
            slug = SLUGS[nr]
            srcs = [ROOT/f"bilder/referenz/{slug}.webp", ROOT/f"bilder/stimmung/{slug}.webp", ROOT/f"bilder/freizeit/{slug}-freizeit.webp"]
            for src, dst in zip(srcs, bilder):
                d = DOCS/dst; d.parent.mkdir(parents=True, exist_ok=True); shutil.copy(src, d)
        out.append({"nr":nr,"name":name,"rolle":role,"fraktion":role.split("·")[0].strip(),
                    "bilder":bilder,"abschnitte":abschnitte})
    return out

def treffer(text, figuren):
    out = []
    for f in figuren:
        namen = [f["name"]] + ([f["name"].split()[-1]] if len(f["name"].split()) > 1 else [])
        for name in namen:
            pos = text.find(name)
            if pos >= 0: out.append((pos, f)); break
    return [f for _, f in sorted(out, key=lambda x: x[0])]

def chips_feld(liste, titel):
    if not liste: return ""
    c = "".join(f'<button class="chip" type="button" onclick="zeigeFigurRoman({f["nr"]},this)"><img loading="lazy" src="{f["bilder"][0]}" alt="{H.esc(f["name"])}">{H.esc(f["name"])}</button>' for f in liste)
    return ('<details class="klapp"><summary>' + titel + '</summary><div class="klapp-inhalt"><div class="chips">'
            + c + '</div><div class="figurkarte"></div></div></details>')

def chips(text, figuren):
    return chips_feld(treffer(text, figuren), "Figuren in diesem Abschnitt")

def figuren_akt(abschnitt_figuren):
    gesehen = set(); liste = []
    for teil in abschnitt_figuren:
        for f in teil:
            if f["nr"] not in gesehen: gesehen.add(f["nr"]); liste.append(f)
    return chips_feld(liste, f"Figuren zu diesem Akt ({len(liste)})")

def spotify(akt):
    pid = SPOTIFY3[akt]
    return ('<details class="klapp"><summary>Musik zu Akt ' + str(akt) + ' (Spotify)</summary><div class="klapp-inhalt">'
      f'<iframe style="border-radius:12px" src="https://open.spotify.com/embed/playlist/{pid}?utm_source=generator&theme=0" width="100%" height="352" frameborder="0" loading="lazy" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"></iframe>'
      '<p>Ohne Spotify-Login etwa 30 Sekunden Vorschau je Song, eingeloggt ganz. Playlist muss öffentlich sein (Rinaldo stellt sie in der Spotify-App öffentlich).</p></div></details>')

def bildunterschriften():
    text = (ROOT/"band3/BILDUNTERSCHRIFTEN.md").read_text(encoding="utf-8")
    caps = {int(n): c.strip() for n, c in re.findall(r"^- Abschnitt (\d+) — (.+)$", text, re.M)}
    assert sorted(caps) == list(range(1, 281)), len(caps)
    return caps

def roman3(figuren):
    haupt = H.haupttrack(3)
    caps = bildunterschriften(); akte = []
    for nr in range(1, 6):
        text = (ROOT/f"band3/manuskript/akt{nr}.md").read_text(encoding="utf-8")
        titel = H.akt_titel(nr, text.splitlines()[0])
        teile = re.split(r"^## (\d+)\s*$", text, flags=re.M); abschnitte = []; akt_figuren = []
        for i in range(1, len(teile), 2):
            n, body = int(teile[i]), teile[i+1]; entscheidungen = []; rest = []
            for zeile in body.splitlines():
                m = re.match(r"^\*\*(?:\[(\d+)\]|\[Weiter → (\d+)\])\*\*\s*(.*?)(?:\s*→\s*(\d+))?$", zeile.strip())
                if m: entscheidungen.append((int(m.group(4) or m.group(2)), m.group(3) or "Weiter"))
                else: rest.append(zeile)
            wahl = ""
            if entscheidungen:
                wahl = '<ul class="entscheidungen">' + "".join(f'<li><a href="#abschnitt-{z}" data-abschnitt="abschnitt-{z}">{H.inline(l)} → Abschnitt {z}</a></li>' for z, l in entscheidungen) + "</ul>"
                zeilen = "".join(f'<li>{H.inline(l)}' + (' <strong>Default · Auto weiter</strong>' if j == 0 else '') + f' → Abschnitt {z}</li>' for j, (z, l) in enumerate(entscheidungen))
                wirkung = ('<details class="klapp"><summary>Auswirkungen für die Mission</summary><div class="klapp-inhalt"><p>Was deine Entscheidung hier für die Mission des Akts verändert.</p><ul>' + zeilen + '</ul></div></details>')
            else: wirkung = ""
            bild = H.figure(f"assets/img/band3-abschnitt-{n:03d}.webp", caps[n])
            tr = treffer(body, figuren); akt_figuren.append(tr)
            inhalt = chips_feld(tr, "Figuren in diesem Abschnitt") + bild + H.md_html("\n".join(rest)) + wahl + wirkung
            abschnitte.append(H.details(H.abschnitt_titel(n, haupt), inhalt, id_=f"abschnitt-{n}"))
        akte.append(H.details(H.esc(titel) + H.lesezeit_span('band3/manuskript', nr), spotify(nr) + figuren_akt(akt_figuren) + "".join(abschnitte) + H.pseudo_mission(3, nr), offen=(nr == 1)))
    erst = H.erst_register_links(H.md_html((ROOT/"band3/ERSTVORKOMMEN-REGISTER.md").read_text(encoding="utf-8")))
    zustand = H.ZUSTAND_PLATZHALTER  # ZB-01, app.js baut das Blatt
    kopf1=(ROOT/"band3/manuskript/akt1.md").read_text(encoding="utf-8").split("## 1")[0]
    was=re.search(r"## Was bisher geschah\n(.*)",kopf1,re.S)
    was_html=H.details("Was bisher geschah",H.md_html(was.group(1)),offen=True) if was else ""
    inhalt = (H.figure("assets/img/titel-two-lieutenants.webp", "Titelbild Two Lieutenants · Mara zwischen Lucia und Tobias, die Liste auf dem Tisch.")
      + '<div class="lesespalte">' + was_html + "".join(akte) + H.details("Zustandsblatt", zustand, id_="zustandsblatt") + H.details("Erstvorkommen-Register", erst) + "</div>"
      + H.FIGUR_SCRIPT.replace("__FIGUREN__", json.dumps(figuren, ensure_ascii=False)))
    html = H.seite("Two Lieutenants — Roman Band 3", "280 Abschnitte in fünf Akten auf der La Vuelta. Mara Voss und die Liste mit zwei Lieutenants. Entscheidungen sind Links, Würfel verändern nur die Missionslage.", inhalt, "roman3.html")
    html = html.replace("Band 1 ·", "Band 3 ·").replace("Open or Burn</a>", "Two Lieutenants</a>")
    return html

def missionen3():
    text = (ROOT/"missionsbuch-band3/MISSIONSBUCH-BAND3.md").read_text(encoding="utf-8")
    parts = re.split(r"\n(?=# Mission \d|# Anhang)", text)
    svgs = {1:"mission1-liste.svg",2:"mission2-mario.svg",3:"mission3-zwei-befehle.svg",4:"mission4-sin-eater.svg",5:"mission5-293-punkte.svg"}
    inhalt = H.figure("assets/img/titel-two-lieutenants-missionen.webp", "Titelbild Missionsbuch Two Lieutenants · Korridor der La Vuelta.")
    inhalt += H.details("Einführung", H.md_html(parts[0]), offen=True)
    for part in parts[1:]:
        m = re.match(r"# (Mission \d[^\n]*|Anhang[^\n]*)", part)
        titel = m.group(1) if m else "Mission"
        mm=re.match(r"# Mission (\d)",part)
        body=(H.figure(f"assets/img/mission-band3-{mm.group(1)}.webp", f"Stimmungsbild Mission {mm.group(1)}: beide Teams am Schauplatz.") if mm else "")+(H.mission_html(3,int(mm.group(1)),part) if mm else H.briefing_details(part))
        mm = re.match(r"# Mission (\d)", part)
        if mm:
            body += H.figure(f"assets/{svgs[int(mm.group(1))]}", f"Karte Mission {mm.group(1)} auf der La Vuelta.")
            body += H.details("Listen (Infinity Army)", listen_html(3, int(mm.group(1))))
        inhalt += H.details(H.esc(titel), body, id_=(f"mission-{mm.group(1)}" if mm else ""))
    html = H.seite("Two Lieutenants — Missionsbuch Band 3", "Fünf spielbare Missionen, Mara gegen die Nomads-Liste, Auto-Player Tunguska, Classified zählt mit.", inhalt, "missionen3.html")
    html = html.replace("Band 1 ·", "Band 3 ·").replace("Open or Burn</a>", "Two Lieutenants</a>")
    return html

def charaktere(figuren):
    esc = lambda s: htmlmod.escape(str(s))
    karten = []
    for f in figuren:
        bilder = ''.join(f'<figure><img loading="lazy" src="{b}" alt="{esc(f["name"])}"><figcaption>{esc(f["name"])} — {esc(f["rolle"])} · {lab}</figcaption></figure>' for b, lab in zip(f['bilder'], ['Referenz','Stimmung','Freizeit']))
        teile = ''.join(f'<details class="klapp"><summary>{esc(k)}</summary><div class="klapp-inhalt"><p>{H.hierarchie_html(v, f["nr"], figuren) if k == "Hierarchie" else esc(v.replace("**", ""))}</p></div></details>' for k, v in f['abschnitte'].items())
        karten.append(f'<details class="klapp figur" id="figur-{f["nr"]}" data-figur="{esc((f["name"]+" "+f["rolle"]).lower())}" data-fraktion="{esc(f.get("fraktion",""))}"><summary>{f["nr"]}. {esc(f["name"])}, {esc(f["rolle"])}</summary><div class="klapp-inhalt"><p>{esc(f.get("fraktion",""))} · {esc(f["rolle"])}</p><div class="drei-bilder">{bilder}</div>{teile}</div></details>')
    kacheln = ''.join(f'<button class="kachel" type="button" data-kachel="1" data-nr="{f["nr"]}" data-suchtext="{esc((f["name"]+" "+f["rolle"]).lower())}" data-fraktion="{esc(f.get("fraktion",""))}"><img loading="lazy" src="{f["bilder"][0]}" alt="{esc(f["name"])}"><span>{esc(f["name"])}</span></button>' for f in figuren)
    fraktionen = sorted(set(f.get('fraktion','') for f in figuren if f.get('fraktion')))
    optionen = ''.join(f'<option>{esc(x)}</option>' for x in fraktionen)
    return f'''<!DOCTYPE html>
<html lang="de" data-theme="dark"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Charaktere — Open or Burn</title>
<link rel="stylesheet" href="assets/style.css">
<style>
[hidden]{{display:none!important}}
.ansicht-wechsel{{display:flex;gap:.5rem;margin:.8rem 0}}
.ansicht-wechsel button{{padding:.45rem .9rem;border:1px solid var(--akzent);border-radius:.5rem;background:none;color:var(--akzent);font-weight:700;cursor:pointer}}
.ansicht-wechsel button.aktiv{{background:var(--akzent);color:#fff}}
.kacheln{{display:grid;grid-template-columns:repeat(auto-fill,minmax(92px,1fr));gap:14px;margin:1rem 0}}
.kachel{{display:flex;flex-direction:column;align-items:center;gap:6px;background:none;border:none;color:inherit;cursor:pointer;font-size:13px}}
.kachel img{{width:82px;height:82px;object-fit:cover;border-radius:50%;border:2px solid var(--akzent)}}
.drei-bilder{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}}
.drei-bilder img{{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:8px}}
</style></head><body>
<header><div class="kopf"><a class="marke" href="index.html">Open or Burn</a>
<nav><a href="index.html">Start</a><a href="roman.html">1 Roman</a><a href="missionen.html">1 Missionen</a><a href="roman2.html">2 Roman</a><a href="missionen2.html">2 Missionen</a><a href="roman3.html">3 Roman</a><a href="missionen3.html">3 Missionen</a><a href="roman4.html">4 PanO</a><a href="roman4-aleph.html">4 ALEPH</a><a href="missionen4.html">4 Missionen</a><a href="roman5.html">5 PanO</a><a href="roman5-aleph.html">5 ALEPH</a><a href="missionen5.html">5 Missionen</a><a href="charaktere.html" class=aktiv>Charaktere</a><a href="charaktere4.html">4 Charaktere</a><a href="charaktere5.html">5 Charaktere</a><a href="zeitlinie.html">Zeitlinie</a><a href="hoerbuch.html">1 Hörbuch</a><a href="hoerbuch2.html">2 Hörbuch</a><a href="hoerbuch3.html">3 Hörbuch</a><a href="hoerbuch-shasvastii.html">Shas Hörbuch</a><a href="hoerbuch4.html">4 Hörbuch</a><a href="hoerbuch4-aleph.html">4 ALEPH Hörbuch</a><a href="hoerbuch5.html">5 Hörbuch</a><a href="hoerbuch5-aleph.html">5 ALEPH Hörbuch</a></nav>
<button id="thema" type="button">Hell/Dunkel</button></div></header>
<main>
<p class="reihe">Charakterbuch · Band 1, 2 und 3</p>
<h1>Charaktere</h1>
<figure><img loading="lazy" src="assets/img/titel-charakterbuch.webp" alt="Titelbild Charakterbuch · Mara, Sshae, Ithil und Vorn."><figcaption>Titelbild Charakterbuch · Mara, Sshae, Ithil und Vorn.</figcaption></figure>
<p><input id="suche" type="search" placeholder="Name oder Rolle suchen" style="width:100%;padding:.7rem;border-radius:.5rem">
<select id="fraktion"><option value="">Alle Fraktionen</option>{optionen}</select>
<span id="treffer">{len(figuren)} Charaktere</span></p>
<div class="ansicht-wechsel" role="group" aria-label="Ansicht wechseln">
<button id="ansicht-liste" type="button" class="aktiv">Liste</button>
<button id="ansicht-kacheln" type="button">Kacheln</button>
</div>
<div id="figuren-ansicht">
<div id="ansicht-liste-inhalt">{''.join(karten)}</div>
<div id="ansicht-kacheln-inhalt" class="kacheln" hidden>{kacheln}</div>
</div>
</main>
<footer><p>Gratis, inoffizieller Fan-Artikel. Eigener Text, eigene Figuren, eigene Bilder. Keine offiziellen Logos, Artworks oder Regeltexte. Nicht von Corvus Belli herausgegeben oder geprüft.</p></footer>
<script src="assets/app.js"></script>
<script>
const liste=document.getElementById('ansicht-liste-inhalt'), kacheln=document.getElementById('ansicht-kacheln-inhalt');
const bListe=document.getElementById('ansicht-liste'), bKacheln=document.getElementById('ansicht-kacheln');
function ansicht(kachel){{
  liste.hidden=kachel; kacheln.hidden=!kachel;
  bListe.classList.toggle('aktiv',!kachel); bKacheln.classList.toggle('aktiv',kachel);
  localStorage.setItem('figuren-ansicht',kachel?'kacheln':'liste');
}}
bListe.onclick=()=>ansicht(false); bKacheln.onclick=()=>ansicht(true);
ansicht(localStorage.getItem('figuren-ansicht')==='kacheln');
kacheln.addEventListener('click',e=>{{
  const k=e.target.closest('.kachel'); if(!k)return;
  ansicht(false);
  const ziel=document.getElementById('figur-'+k.dataset.nr);
  if(ziel){{ziel.open=true; ziel.scrollIntoView({{behavior:'smooth'}});}}
}});
const sucheFeld=document.getElementById('suche'), fraktionFeld=document.getElementById('fraktion');
function filtern2(){{
  const q=(sucheFeld.value||'').toLowerCase(), f=fraktionFeld.value||'';
  let n=0;
  document.querySelectorAll('[data-figur],[data-suchtext]').forEach(el=>{{
    const zeigen=(!q||(el.dataset.figur||el.dataset.suchtext).includes(q))&&(!f||el.dataset.fraktion===f);
    el.style.display=zeigen?'':'none';
    if(zeigen&&el.classList.contains('figur'))n++;
  }});
  document.getElementById('treffer').textContent=n+' Charaktere';
}}
sucheFeld.addEventListener('input',filtern2); fraktionFeld.addEventListener('change',filtern2); filtern2();
// Hierarchie-Links und Anker #figur-<nr>: Figur aufklappen und hinscrollen,
// auch aus Kachel-Ansicht oder mit aktivem Filter.
function figurZeigen(nr){{
  ansicht(false);
  sucheFeld.value=''; fraktionFeld.value=''; filtern2();
  const ziel=document.getElementById('figur-'+nr);
  if(ziel){{ziel.open=true; ziel.scrollIntoView({{behavior:'smooth'}});}}
}}
function figurAusHash(){{
  const m=location.hash.match(/^#figur-(\\d+)$/);
  if(m)figurZeigen(m[1]);
}}
document.addEventListener('click',e=>{{
  const a=e.target.closest('a.hierarchie-link');
  if(!a)return;
  const m=(a.getAttribute('href')||'').match(/^#figur-(\\d+)$/);
  if(m){{e.preventDefault(); history.pushState(null,'','#figur-'+m[1]); figurZeigen(m[1]);}}
}});
window.addEventListener('hashchange',figurAusHash);
figurAusHash();
</script>
</body></html>'''

def pdf_info(p):
    try:
        from pypdf import PdfReader
        return len(PdfReader(str(p)).pages), f"{p.stat().st_size/1e6:.1f}".replace(".", ",")
    except Exception:
        return 0, f"{p.stat().st_size/1e6:.1f}".replace(".", ",")

def main():
    figuren = figuren72()
    (ROOT/"hoerbuch-build/tools/hoerbuch/figuren.json").write_text(json.dumps(figuren, ensure_ascii=False, indent=1), encoding="utf-8")
    (DOCS/"assets/img").mkdir(parents=True, exist_ok=True)
    for name in ["titel-two-lieutenants.webp","titel-two-lieutenants-missionen.webp","titel-two-lieutenants-charaktere.webp"]:
        shutil.copy(ROOT/f"bilder/titel/{name}", DOCS/f"assets/img/{name}")
    for svg in (ROOT/"missionsbuch-band3/svg").glob("*.svg"):
        shutil.copy(svg, DOCS/f"assets/{svg.name}")
    from PIL import Image
    for n in range(1, 281):
        src = ROOT/f"bilder/abschnitte-band3/abschnitt-{n:03d}.webp"
        dst = DOCS/f"assets/img/band3-abschnitt-{n:03d}.webp"
        im = Image.open(src).convert("RGB"); im.thumbnail((800, 800)); im.save(dst, quality=80)
    (DOCS/"roman3.html").write_text(roman3(figuren), encoding="utf-8")
    (DOCS/"missionen3.html").write_text(missionen3(), encoding="utf-8")
    (DOCS/"charaktere.html").write_text(charaktere(figuren), encoding="utf-8")
    (DOCS/"pdf").mkdir(exist_ok=True)
    for src, name in [(ROOT/"band3/Two-Lieutenants-Band3.pdf","Two-Lieutenants-Band3.pdf"),
                      (ROOT/"missionsbuch-band3/Two-Lieutenants-Missionsbuch.pdf","Two-Lieutenants-Missionsbuch.pdf"),
                      (ROOT/"charakterbuch/Open-or-Burn-Charakterbuch.pdf","Open-or-Burn-Charakterbuch.pdf")]:
        shutil.copy(src, DOCS/f"pdf/{name}")
    (DOCS/"assets/audio").mkdir(parents=True, exist_ok=True)
    for mp3 in (ROOT/"band3/docs/assets/audio").glob("*.mp3"):
        shutil.copy(mp3, DOCS/f"assets/audio/{mp3.name}")
    # Startseite: Band-3-Block vor reihenweitem Charakterbuch, Nav + Zahlen
    idx = DOCS/"index.html"; t = idx.read_text(encoding="utf-8")
    if "roman3.html" not in t:
        rs, rm = pdf_info(ROOT/"band3/Two-Lieutenants-Band3.pdf")
        ms, mm = pdf_info(ROOT/"missionsbuch-band3/Two-Lieutenants-Missionsbuch.pdf")
        block = f'''<section class="band">
<p class="reihe">Band 3</p>
<h2>Two Lieutenants</h2>
<p>Mara Voss bekommt eine Nomads-Liste: 14 Namen, zwei Lieutenants, 6,5 SWC und eine fehlende 15. Person. An Bord der La Vuelta entscheidet sich, ob die Liste Akte, Ware, Befehl oder Namen wird.</p>
<figure><img loading="lazy" src="assets/img/titel-two-lieutenants.webp" alt="Titelbild Band 3 Two Lieutenants · Mara zwischen Lucia und Tobias."><figcaption>Titelbild Band 3 · Two Lieutenants, La Vuelta.</figcaption></figure>
<div class="karten">
<div class="karte"><h2>Roman</h2><p>Eine Liste mit vierzehn Namen, zwei Lieutenants — und Mario fehlt. An Bord der La Vuelta muss Mara entscheiden, wem sie glaubt und ob diese Menschen Akte, Ware oder Namen sind.</p><a class="pdf" href="roman3.html">Online lesen</a> <a class="pdf" href="pdf/Two-Lieutenants-Band3.pdf" download>PDF herunterladen · {rs} Seiten · {rm} MB</a></div>
<div class="karte"><h2>Missionsbuch</h2><p>Spiele die Jagd an Bord der La Vuelta selbst: die Liste sichern, Mario finden, zwei Befehlen gehorchen — oder keinem. Tunguska spielt mit, und jemand verrät dich.</p><a class="pdf" href="missionen3.html">Online spielen</a> <a class="pdf" href="pdf/Two-Lieutenants-Missionsbuch.pdf" download>PDF herunterladen · {ms} Seiten · {mm} MB</a></div>
<div class="karte"><h2>Hörbuch</h2><p>Höre die Geschichte der La Vuelta. Lass sie einfach laufen oder entscheide selbst, wie es weitergeht.</p><a class="pdf" href="hoerbuch3.html">Online hören</a></div>
</div>
</section>

'''
        t = t.replace('<section class="band">\n<p class="reihe">Reihenweit</p>', block + '<section class="band">\n<p class="reihe">Reihenweit</p>')
    cs, cm = pdf_info(ROOT/"charakterbuch/Open-or-Burn-Charakterbuch.pdf")
    t = t.replace("56 Charaktere", "72 Charaktere")
    t = re.sub(r"(pdf/Open-or-Burn-Charakterbuch\.pdf\" download>PDF herunterladen · )\d+ Seiten · [\d,]+ MB",
               rf"\g<1>{cs} Seiten · {cm} MB", t)
    idx.write_text(t, encoding="utf-8")
    print("HTML Band3 gebaut, Figuren", len(figuren))

if __name__ == "__main__":
    main()
