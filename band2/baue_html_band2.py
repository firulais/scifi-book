#!/usr/bin/env python3
import json,re,shutil,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"tools"))
import baue_html as H
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"tools/army"))
from listen_design import listen_html
ROOT=H.ROOT
DOCS=ROOT/"docs"
SPOTIFY2={1:'6l7Rf3ljyktx7TnUV7V9BW',2:'5iGM9LzaJItk7dJYQy7Dip',3:'3Qmo4XbMiDM6MOa3LNxj75',4:'40XQdaj6vUKz3qcOXacwPW',5:'5a5sOIu0fULVQbSVa5G0N8'}

def figuren56():
    text=(ROOT/"charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8")
    secs=re.split(r"\n(?=## \d+\. )",text)[1:]
    out=[]
    slugs47=["akari-tanabe","daichi-mori","yuna-kisaragi","shohei-iwata","rin-hoshino","kenjiro-sato","reiko-amamiya","hana-fujiwara","vivian-cross","noah-bennett"]
    for sec in secs:
        m=re.match(r"## (\d+)\. (.+)",sec); nr=int(m.group(1)); name=m.group(2).strip()
        if nr>56: continue  # Band 2 kennt 56 Figuren, Charakterbuch hat inzwischen 72
        role=""
        abschnitte={}
        for key in ["Beschreibung","Werdegang","Hierarchie","Roman: Open or Burn","Roman: Paper Flag","Freizeit"]:
            mm=re.search(rf"\*\*{re.escape(key)}[^*]*:\*\*\s*(.+?)(?:\n\n|\Z)",sec,re.S)
            if mm: abschnitte[key]=re.sub(r"\s+"," ",mm.group(1)).strip()
        for line in sec.splitlines()[1:4]:
            if line.strip().startswith("**") and ":" not in line:
                role=line.strip().strip("*")
        if nr<=46:
            bilder=[f"assets/img/figur-{nr:02d}-{i}.webp" for i in (1,2,3)]
        else:
            slug=slugs47[nr-47]
            bilder=[f"assets/img/figur-{nr:02d}-{i}.webp" for i in (1,2,3)]
            srcs=[ROOT/f"bilder/referenz/{slug}.webp",ROOT/f"bilder/stimmung/{slug}.webp",ROOT/f"bilder/freizeit/{slug}-freizeit.webp"]
            for src,dst in zip(srcs,bilder):
                d=DOCS/dst
                if src.exists() and not d.exists():
                    d.parent.mkdir(parents=True,exist_ok=True); shutil.copy(src,d)
        out.append({"nr":nr,"name":name,"rolle":role,"fraktion":role.split("·")[0].strip(),
                    "bilder":bilder,"abschnitte":abschnitte})
    return out

def treffer(text,figuren):
    out=[]
    for f in figuren:
        namen=[f["name"]]+([f["name"].split()[-1]] if len(f["name"].split())>1 else [])
        for name in namen:
            pos=text.find(name)
            if pos>=0: out.append((pos,f));break
    return [f for _,f in sorted(out,key=lambda x:x[0])]

def chips_feld(liste,titel):
    if not liste:return ""
    c="".join(f'<button class="chip" type="button" onclick="zeigeFigurRoman({f["nr"]},this)"><img loading="lazy" src="{f["bilder"][0]}" alt="{H.esc(f["name"])}">{H.esc(f["name"])}</button>' for f in liste)
    return ('<details class="klapp"><summary>'+titel+'</summary><div class="klapp-inhalt"><div class="chips">'
            +c+'</div><div class="figurkarte"></div></div></details>')

def chips(text,figuren):
    return chips_feld(treffer(text,figuren),"Figuren in diesem Abschnitt")

def figuren_akt(abschnitt_figuren):
    gesehen=set();liste=[]
    for teil in abschnitt_figuren:
        for f in teil:
            if f["nr"] not in gesehen: gesehen.add(f["nr"]);liste.append(f)
    return chips_feld(liste,f"Figuren zu diesem Akt ({len(liste)})")

def spotify(akt):
    pid=SPOTIFY2[akt]
    return ('<details class="klapp"><summary>Musik zu Akt '+str(akt)+' (Spotify)</summary><div class="klapp-inhalt">'
      f'<iframe style="border-radius:12px" src="https://open.spotify.com/embed/playlist/{pid}?utm_source=generator&theme=0" width="100%" height="352" frameborder="0" loading="lazy" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"></iframe>'
      '<p>Ohne Spotify-Login etwa 30 Sekunden Vorschau je Song, eingeloggt ganz. Playlist muss öffentlich sein.</p></div></details>')

def bildunterschriften():
    text=(ROOT/"band2/BILDUNTERSCHRIFTEN.md").read_text(encoding="utf-8")
    caps={int(n):c.strip() for n,c in re.findall(r"^- Abschnitt (\d+) — (.+)$",text,re.M)}
    assert sorted(caps)==list(range(1,281)), len(caps)
    return caps

def roman2(figuren):
    haupt=H.haupttrack(2)
    caps=bildunterschriften()
    akte=[]
    for nr in range(1,6):
        text=(ROOT/f"band2/manuskript/akt{nr}.md").read_text(encoding="utf-8")
        titel=H.akt_titel(nr,text.splitlines()[0])
        teile=re.split(r"^## (\d+)\s*$",text,flags=re.M); abschnitte=[]; akt_figuren=[]
        for i in range(1,len(teile),2):
            n,body=int(teile[i]),teile[i+1]; entscheidungen=[];rest=[]
            for zeile in body.splitlines():
                m=re.match(r"^\*\*(?:\[(\d+)\]|\[Weiter → (\d+)\])\*\*\s*(.*?)(?:\s*→\s*(\d+))?$",zeile.strip())
                if m: entscheidungen.append((int(m.group(4) or m.group(2)),m.group(3) or "Weiter"))
                else: rest.append(zeile)
            wahl=""
            if entscheidungen:
                wahl='<ul class="entscheidungen">'+"".join(f'<li><a href="#abschnitt-{z}" data-abschnitt="abschnitt-{z}">{H.inline(l)} → Abschnitt {z}</a></li>' for z,l in entscheidungen)+"</ul>"
                zeilen="".join(f'<li>{H.inline(l)}'+(' <strong>Default · Auto weiter</strong>' if j==0 else '')+f' → Abschnitt {z}</li>' for j,(z,l) in enumerate(entscheidungen))
                wirkung=('<details class="klapp"><summary>Auswirkungen für die Mission</summary><div class="klapp-inhalt"><p>Was deine Entscheidung hier für die Mission des Akts verändert.</p><ul>'+zeilen+'</ul></div></details>')
            else: wirkung=""
            bild=H.figure(f"assets/img/band2-abschnitt-{n:03d}.webp",caps[n])
            tr=treffer(body,figuren); akt_figuren.append(tr)
            inhalt=chips_feld(tr,"Figuren in diesem Abschnitt")+bild+H.md_html("\n".join(rest))+wahl+wirkung
            abschnitte.append(H.details(H.abschnitt_titel(n,haupt),inhalt,id_=f"abschnitt-{n}"))
        akte.append(H.details(H.esc(titel)+H.lesezeit_span('band2/manuskript',nr),spotify(nr)+figuren_akt(akt_figuren)+"".join(abschnitte)+H.pseudo_mission(2,nr),offen=(nr==1)))
    erst=H.erst_register_links(H.md_html((ROOT/"band2/ERSTVORKOMMEN-REGISTER.md").read_text(encoding="utf-8")))
    zustand=H.ZUSTAND_PLATZHALTER  # ZB-01, app.js baut das Blatt
    inhalt=(H.figure("assets/img/titel-paper-flag.webp","Titelbild Paper Flag · Mara Voss und Akari Tanabe auf Shinju.")
      +'<div class="lesespalte">'+"".join(akte)+H.details("Zustandsblatt",zustand,id_="zustandsblatt")+H.details("Erstvorkommen-Register",erst)+"</div>"
      +H.FIGUR_SCRIPT.replace("__FIGUREN__",json.dumps(figuren,ensure_ascii=False)))
    html=H.seite("Paper Flag — Roman Band 2","280 Abschnitte in fünf Akten auf Shinju. Mara Voss und die Shindenbutai. Entscheidungen sind Links, Würfel verändern nur die Missionslage.",inhalt,"roman2.html")
    return html.replace("Band 1 ·","Band 2 ·").replace("Open or Burn</a>","Paper Flag</a>")

def missionen2():
    text=(ROOT/"missionsbuch-band2/MISSIONSBUCH-BAND2.md").read_text(encoding="utf-8")
    parts=re.split(r"\n(?=# Mission \d|# Anhang)",text)
    svgs={1:"mission1-konvoi.svg",2:"mission2-zeremonie.svg",3:"mission3-veteranenlager.svg",4:"mission4-sandtrap.svg",5:"mission5-namensliste.svg"}
    inhalt=H.figure("assets/img/titel-paper-flag-missionen.webp","Titelbild Missionsbuch Paper Flag · Konvoi auf Shinju.")
    inhalt+=H.details("Einführung",H.md_html(parts[0]),offen=True)
    for part in parts[1:]:
        m=re.match(r"# (Mission \d[^\n]*|Anhang[^\n]*)",part)
        titel=m.group(1) if m else "Mission"
        mm=re.match(r"# Mission (\d)",part)
        body=((H.figure(f"assets/img/mission-band2-{mm.group(1)}.webp", f"Stimmungsbild Mission {mm.group(1)}: beide Teams am Schauplatz.") if (mm:=re.match(r"# Mission (\d)",part)) else ""))+(H.mission_html(2,int(mm.group(1)),part) if mm else H.briefing_details(part))
        mm=re.match(r"# Mission (\d)",part)
        if mm:
            svg=svgs[int(mm.group(1))]
            body+=H.figure(f"assets/{svg}",f"Karte Mission {mm.group(1)} auf Shinju.")
            body+=H.details("Listen (Infinity Army)",listen_html(2,int(mm.group(1))))
        inhalt+=H.details(H.esc(titel),body,id_=(f"mission-{mm.group(1)}" if mm else ""))
    html=H.seite("Paper Flag — Missionsbuch Band 2","Fünf spielbare Missionen, PanOceania/Kestrel gegen Shindenbutai, Auto-Player, Classified zählt mit.",inhalt,"missionen2.html")
    return html.replace("Band 1 ·","Band 2 ·").replace("Open or Burn</a>","Paper Flag</a>")

def main():
    figuren=figuren56()
    (DOCS/"assets/img").mkdir(parents=True,exist_ok=True)
    for src,name in [(ROOT/"bilder/titel/titel-paper-flag.webp","titel-paper-flag.webp"),
                     (ROOT/"bilder/titel/titel-paper-flag-missionen.webp","titel-paper-flag-missionen.webp")]:
        dst=DOCS/"assets/img"/name
        if src.exists() and not dst.exists(): shutil.copy(src,dst)
    for svg in (ROOT/"missionsbuch-band2/svg").glob("*.svg"):
        name = svg.stem + "-band2.svg" if svg.name in ("marker.svg","zustandsblatt.svg") else svg.name
        dst=DOCS/"assets"/name
        if not dst.exists() or dst.read_bytes()!=svg.read_bytes(): shutil.copy(svg,dst)
    for n in range(1,281):
        src=ROOT/f"bilder/abschnitte-band2/abschnitt-{n:03d}.webp"
        dst=DOCS/f"assets/img/band2-abschnitt-{n:03d}.webp"
        if dst.exists(): continue
        if not src.exists(): raise FileNotFoundError(f"Bild fehlt: {src} und {dst}")
        from PIL import Image
        im=Image.open(src).convert("RGB"); im.thumbnail((800,800)); im.save(dst,quality=80)
    (DOCS/"roman2.html").write_text(roman2(figuren),encoding="utf-8")
    (DOCS/"missionen2.html").write_text(missionen2(),encoding="utf-8")
    print("HTML Band2 gebaut, Figuren",len(figuren))

if __name__=="__main__":
    main()
