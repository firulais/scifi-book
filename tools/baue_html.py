#!/usr/bin/env python3
"""Baut die lesbare HTML-Seite aus denselben .md-Dateien wie die PDFs.
SF-K13, Konzept KONZEPT-HTML.md. Keine Veröffentlichung, nur statische Dateien.
"""
import collections
import html, json, re, shutil, sys
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leserfassung
sys.path.insert(0, str(Path(__file__).resolve().parent / "army"))
from listen_design import listen_html
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lesezeit import lesezeiten, lesezeit_text
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs"
IMG = OUT / "assets" / "img"

FARBEN = {
    "PanOceania": "#4da3ff", "Shasvastii": "#57d977", "Nomads": "#ff9f43",
    "O-12": "#ffd166", "Haqqislam": "#2ed3b7", "Yu Jing": "#ff6b6b",
    "JSA": "#ff8fab", "Ariadna": "#c0a062", "Tohaa": "#b388ff",
    "Combined Army": "#e5484d", "ALEPH": "#9ad1ff", "Zivil": "#b8c4ce",
    "Hafen": "#7fb3d5", "Porto Azul": "#7fb3d5",
}

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wurf  # noqa: E402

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
        if line.startswith("```wurf"):
            block = []; i += 1
            while i < len(lines) and lines[i].strip() != "```":
                block.append(lines[i]); i += 1
            out.append(wurf.als_html(wurf.lies("\n".join(block)))); i += 1; continue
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
                while i < len(lines) and lines[i].startswith("  ") and lines[i].strip() \
                        and not re.match(r"^\s*(?:[-*]|\d+\.)\s+|^\s*\|", lines[i]):
                    items[-1] += " " + lines[i].strip(); i += 1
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
    springt zur Hauptweg-Erklaerung, sonst zur ersten Erklaerung.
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
                            if "Erklärung" in t and "Hauptweg" in t), None)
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
    verlinkt = re.sub(r"<table><thead>(.*?)</thead><tbody>(.*?)</tbody></table>",
                      tabelle, html_text, flags=re.S)
    return nachschlagen(verlinkt)

def nachschlagen(html_text):
    """Leserfassung des Registers: Begriff und erklärender Abschnitt, sonst nichts."""
    zeilen = []
    for tr in re.findall(r"<tr>(.*?)</tr>", html_text, re.S):
        zellen = re.findall(r"<td>(.*?)</td>", tr, re.S)
        ziel = re.search(r'href="#(abschnitt-(\d+))"', zellen[0]) if zellen else None
        if ziel:
            zeilen.append(f'<tr><td>{zellen[0]}</td><td><a href="#{ziel.group(1)}" '
                          f'data-abschnitt="{ziel.group(1)}">Abschnitt {ziel.group(2)}</a></td></tr>')
    return ('<div class="tabelle"><table><thead><tr><th>Begriff</th><th>Erklärt in</th></tr></thead>'
            f'<tbody>{"".join(zeilen)}</tbody></table></div>')

def bild(src: Path, zielname: str, max_breite=800):
    """WebP nach docs/assets/img. Veröffentlichte Fassung in docs/ gilt:
    existiert sie, wird sie benutzt (Quellbilder unter bilder/ sind nicht
    im Repository). Neu erzeugen nur mit BAUE_BILDER_NEU=1 und Quelle."""
    import os
    ziel = IMG / zielname
    ziel.parent.mkdir(parents=True, exist_ok=True)
    if ziel.exists() and not os.environ.get("BAUE_BILDER_NEU"):
        return f"assets/img/{zielname}"
    if not src.exists():
        raise FileNotFoundError(f"Bild fehlt: Quelle {src} und docs/assets/img/{zielname}")
    if True:
        with Image.open(src) as im:
            im = im.convert("RGB")
            if im.width > max_breite:
                im = im.resize((max_breite, round(im.height * max_breite / im.width)), Image.LANCZOS)
            im.save(ziel, "WEBP", quality=75)
    return f"assets/img/{zielname}"

def figure(pfad, unterschrift):
    unterschrift = leserfassung.bildtext(unterschrift)
    return (f'<figure><img loading="lazy" src="{pfad}" alt="{esc(unterschrift)}">'
            f"<figcaption>{esc(unterschrift)}</figcaption></figure>")

def details(titel, inhalt, klasse="", offen=False, id_="", farbe=""):
    style = f' style="--akzent:{farbe}"' if farbe else ""
    idattr = f' id="{id_}"' if id_ else ""
    return (f'<details class="klapp {klasse}"{idattr}{style}{" open" if offen else ""}>'
            f"<summary>{titel}</summary><div class=\"klapp-inhalt\">{inhalt}</div></details>")

def briefing_details(text):
    """## Briefing <Seite> je Seite als eigenes aufklappbares Details."""
    teile = re.split(r"^## (Briefing [^\n]+)\n", text, flags=re.M)
    if len(teile) == 1:
        return md_html(text)
    out = md_html(teile[0])
    for i in range(1, len(teile), 2):
        rest = teile[i + 1]
        m = re.search(r"^## ", rest, flags=re.M)
        body, danach = (rest[:m.start()], rest[m.start():]) if m else (rest, "")
        out += details(esc(teile[i].strip()), md_html(body))
        if danach:
            out += briefing_details(danach)
    return out


MZ_SEITEN = {
    1: [("pano", "PanOceania", "PanOceania"), ("shasvastii", "Shasvastii", "Shasvastii")],
    2: [("pano", "PanOceania/Kestrel", "PanO/Kestrel"), ("shindenbutai", "Shindenbutai (JSA)", "Shindenbutai")],
    3: [("gaeste", "Mara und die Gäste", "Gäste"), ("nomads", "Nomads — die Liste", "Liste")],
    4: [("pano", "PanOceania", "PanO"), ("aleph", "ALEPH SSS", "ALEPH")],
    5: [("pano", "PanOceania / Swiss Guard", "PanO"), ("aleph", "ALEPH SSS", "ALEPH")],
}

def ziele_html(band, nr, text):
    """Ziele und Zielpunkte als abhakbare Liste je Seite (KONZEPT-MISSIONSZIELE-
    ABHAKEN.md, Rinaldo 2026-12-29). Quelle ist die strukturierte Liste in der
    Missionsbuch-.md (- ☐ Text — N Punkte); PDF zeigt dieselben Kästchen leer.
    Classified-Text steht verdeckt im HTML und wird erst per Aufdecken sichtbar."""
    gruppen, aktuell, notizen, tisch = {}, None, [], []
    for zeile in text.splitlines():
        zeile = zeile.strip()
        # Unterabschnitt „Mission N am Tisch“ als zusammenhängenden Markdown-
        # Block erhalten, damit Tabelle, Fettdruck und Listen nicht zerfallen.
        if zeile.startswith("### ") or tisch:
            tisch.append(zeile)
            continue
        m = re.match(r"^\*\*(Primärziele|Sekundärziele|Classified Objectives|Gesamt)[^*]*:\*\*\s*(.*)$", zeile)
        if m:
            aktuell = m.group(1)
            gruppen.setdefault(aktuell, {"kopf": zeile.split(":**")[0] + ":**", "items": []})
            if aktuell == "Gesamt" and m.group(2):
                notizen.append(zeile)
            continue
        m = re.match(r"^- ☐ (.+?) — (\d+) Punkte?$", zeile)
        if m and aktuell:
            gruppen[aktuell]["items"].append((m.group(1), int(m.group(2))))
        elif zeile and aktuell and not zeile.startswith("**"):
            notizen.append(zeile)
    def kopf(name):
        return "<p>" + inline(gruppen[name]["kopf"]) + "</p>" if name in gruppen else ""
    def haken(gruppe, praefix):
        return "".join(
            f'<label class="mz-ziel"><input type="checkbox" class="mz-haken" '
            f'data-id="{praefix}{i+1}" data-gruppe="{gruppe}" data-punkte="{punkte}"> '
            f'<span>{inline(txt)}</span> <strong>— {punkte} Punkte</strong></label>'
            for i, (txt, punkte) in enumerate(gruppen.get(
                "Primärziele" if gruppe == "primaer" else "Sekundärziele", {}).get("items", [])))
    classified = gruppen.get("Classified Objectives", {}).get("items", [])
    alt = next((txt for txt, _ in classified if txt.startswith("Alternativ")), "")
    alt_text = re.sub(r"^Alternativ(?: für beide)?:\s*", "", alt)
    seiten_html = ""
    for seite_id, seite_name, label in MZ_SEITEN[band]:
        eigen = next((re.sub(r"^" + re.escape(label) + r":\s*", "", txt)
                      for txt, _ in classified if txt.startswith(label + ":")), "")
        cl = ""
        if eigen or alt_text:
            cl = (f'<div class="mz-classified" data-eigen-text="{esc(eigen)}" '
                  f'data-alt-text="{esc(alt_text)}">'
                  '<p><strong>Classified, geheim — 1 Punkt.</strong> Wähle verdeckt, '
                  'decke erst am Ende auf, dann abhaken.</p>'
                  '<button type="button" class="mz-waehlen" data-wahl="eigen">Eigenes Classified wählen</button> '
                  + ('<button type="button" class="mz-waehlen" data-wahl="alternativ">Alternativ wählen</button> ' if alt_text else '')
                  + '<button type="button" class="mz-aufdecken">Aufdecken</button>'
                  '<p class="mz-classified-status"></p><p class="mz-geheim" hidden></p>'
                  '<label class="mz-ziel"><input type="checkbox" class="mz-classified-haken" disabled> '
                  '<span>Classified erfüllt</span> <strong>— 1 Punkt</strong></label></div>')
        seiten_html += (f'<div class="mz-seite" data-seite="{seite_id}" data-name="{esc(seite_name)}">'
                        f'<h4>{esc(seite_name)}</h4>' + kopf("Primärziele") + haken("primaer", "p")
                        + kopf("Sekundärziele") + haken("sekundaer", "s") + cl
                        + '<p class="mz-stand"></p>'
                        '<button type="button" class="mz-abschluss">Mission abgeschlossen</button> '
                        '<button type="button" class="mz-reset">Mission zurücksetzen</button></div>')
    notiz_html = "".join(md_html(n) for n in notizen) + md_html("\n".join(tisch))
    return (f'<div class="mz" data-band="{band}" data-mission="{nr}">'
            '<p class="mz-kampagne"></p>'
            + seiten_html + notiz_html
            + '<button type="button" class="mz-band-reset">Alle Ziele Band zurücksetzen</button></div>')

def mission_html(band, nr, text):
    """Missions-Text mit Briefing je Seite und abhakbaren Zielen."""
    m = re.search(r"^## Ziele und Zielpunkte\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        return briefing_details(text)
    platzhalter = "\n\n@@MISSIONSZIELE@@\n\n"
    rest = text[:m.start()] + platzhalter + text[m.end():]
    return briefing_details(rest).replace(
        "<p>@@MISSIONSZIELE@@</p>",
        details("Mission Objectives", ziele_html(band, nr, m.group(1))))

def vorspann_ohne_rueckblick(kopf):
    """Vorspann eines Akts ohne Titelzeile; "Was bisher geschah" hat einen eigenen Kasten."""
    return "\n".join(kopf.split("## Was bisher geschah")[0].splitlines()[1:]).strip()


def kopftext(story, shas=False):
    """Seitenkopf der Romane: Worum geht es, So liest du, Umfang (Konzept, Abschnitt 3)."""
    wert = "der Druck der EI" if shas else "dein Alarm"
    return (story + "\n\nSo liest du: Am Ende eines Abschnitts tippst du auf „Weiter“ oder auf eine von mehreren "
            f"Möglichkeiten. Manchmal musst du eine Herausforderung bestehen. Dafür würfelst du. Schaffst du sie, sinkt {wert}, "
            "sonst steigt er. Er entscheidet am Ende mit, wie deine Geschichte ausgeht. Spielst du die Mission, macht ein "
            "Fehlschlag auch sie schwerer.\n\n280 Abschnitte in fünf Akten.")


def seite(titel, untertitel, inhalt, aktiv, reihe="Band 1"):
    nav = "".join(
        f'<a href="{d}"{" class=aktiv" if d == aktiv else ""}>{n}</a>'
        for d, n in [("index.html", "Start"), ("roman.html", "1 Roman"),
                     ("missionen.html", "1 Missionen"), ("roman2.html", "2 Roman"),
                     ("missionen2.html", "2 Missionen"), ("roman3.html", "3 Roman"),
                     ("missionen3.html", "3 Missionen"), ("roman4.html", "4 PanO"),
                     ("roman4-aleph.html", "4 ALEPH"), ("missionen4.html", "4 Missionen"),
                     ("roman5.html", "5 PanO"), ("roman5-aleph.html", "5 ALEPH"),
                     ("missionen5.html", "5 Missionen"), ("charaktere.html", "Charaktere"),
                     ("charaktere4.html", "4 Charaktere"), ("charaktere5.html", "5 Charaktere"),
                     ("zeitlinie.html", "Zeitlinie"), ("hoerbuch.html", "1 Hörbuch"), ("hoerbuch2.html", "2 Hörbuch"), ("hoerbuch3.html", "3 Hörbuch"), ("hoerbuch-shasvastii.html", "Shas Hörbuch"), ("hoerbuch4.html", "4 Hörbuch"), ("hoerbuch4-aleph.html", "4 ALEPH Hörbuch"), ("hoerbuch5.html", "5 Hörbuch"), ("hoerbuch5-aleph.html", "5 ALEPH Hörbuch")])
    return f"""<!DOCTYPE html>
<html lang="de" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titel) if titel == "Open or Burn" else esc(titel) + " — Open or Burn"}</title>
<link rel="stylesheet" href="assets/style.css?v=20261231a">
</head>
<body>
<header>
<div class="kopf"><a class="marke" href="index.html">Open or Burn</a>
<nav>{nav}</nav>
<button id="thema" type="button" aria-label="Hell oder dunkel umschalten">Hell/Dunkel</button></div>
</header>
<main>
<p class="reihe">{esc(reihe)}</p>
<h1>{esc(titel)}</h1>
{"".join(f'<p class="untertitel">{esc(a)}</p>' for a in untertitel.split(chr(10)+chr(10)))}
{inhalt}
</main>
<footer>
<p>Gratis, inoffizieller Fan-Artikel. Eigener Text, eigene Figuren, eigene Bilder.
Keine offiziellen Logos, Artworks oder Regeltexte. Nicht von Corvus Belli herausgegeben oder geprüft. Infinity-Fan-Reihe von unclesrouge.</p>
</footer>
<script src="assets/app.js?v=20261231a"></script>
</body>
</html>
"""

CSS = (Path(__file__).resolve().parent / "wurf.css").read_text(encoding="utf-8") + r"""
main a{color:var(--akzent)}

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
.untertitel{font-size:1.05rem;max-width:760px}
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
figure.szene figcaption{display:none}
.hinweis{display:block;margin-top:.25rem;font-size:.8em;line-height:1.4;font-weight:400;opacity:.6}
.tabelle{overflow-x:auto}table{border-collapse:collapse;width:100%}
th,td{border-bottom:1px solid var(--linie);padding:.4rem .6rem;text-align:left;vertical-align:top}
th{color:var(--akzent)}
.filter{display:flex;gap:.7rem;flex-wrap:wrap;margin:1rem 0}
.filter input[type=search]{flex:1;min-width:180px}
.bandfilter{display:flex;flex-wrap:wrap;gap:.4rem;margin:1rem 0 -.4rem}
.bandfilter button{font:inherit;font-size:.9rem;padding:.4rem .8rem;border-radius:99px;border:1px solid var(--linie);background:var(--karte);color:var(--text);cursor:pointer}
.bandfilter button[aria-pressed=true]{background:var(--akzent);border-color:var(--akzent);color:#08111a;font-weight:700}
@media(min-width:641px){figure.szene img{max-height:75vh;width:auto;margin-inline:auto}}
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
.haupt{display:inline-block;vertical-align:-.2em;line-height:1}.haupt svg{width:1.25em;height:1.25em}
.haupt .w{fill:#ffc857}.haupt .p{fill:none;stroke:#1b1405;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.akt-zeit{display:block;color:var(--muted);text-transform:none;font-weight:400;font-size:.9rem}
.haupt-legende{color:var(--muted);font-size:.9rem}
.akt-weiter{display:flex;justify-content:space-between;width:100%;background:var(--akzent);color:#08111c;border:0;border-radius:.7rem;padding:.8rem 1rem;margin:.2rem 0 .8rem;font:inherit;font-weight:800;cursor:pointer}
.akt-weiter[hidden]{display:none}
.mission-karte{border:2px solid #57d977;border-radius:.9rem;overflow:hidden;margin:1rem 0 .3rem}
.mission-kopf{position:relative;min-height:9.5rem;background:#101a14;display:flex;align-items:flex-end}
.mission-kopf img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;margin:0;border-radius:0}
.mission-kopf div{position:relative;width:100%;padding:2.5rem .9rem .6rem;background:linear-gradient(transparent,rgba(8,13,10,.95));color:#fff;line-height:1.25}
.mission-kopf small{display:block;color:#57d977;font-weight:800;font-size:.7rem;letter-spacing:.14em}.mission-kopf b{font-size:1.2rem}
.mission-text{padding:.2rem .9rem .8rem}.mission-text p{margin:.6rem 0;font-size:.95rem}
.mission-los{display:flex;justify-content:space-between;background:#57d977;color:#06140b!important;border-radius:.6rem;padding:.75rem 1rem;font-weight:800;text-decoration:none}
.mission-karte .gelesen-knopf{float:none;margin:0 .9rem .9rem;padding:.45rem .9rem;font-size:.9rem}
.mission-karte.gelesen .gelesen-knopf{color:#57d977;border-color:#57d977}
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
header.hat-menue .marke{flex:1 1 auto;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:.85rem;letter-spacing:.02em}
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

/* Zustandsblatt verbessert (KONZEPT-ZUSTANDSBLATT-VERBESSERUNG.md, ZB-01 bis ZB-10).
   Nur additive Regeln; Hörbuch-Seiten nutzen keine zb-Klassen. */
.zb-kern{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:.6rem;margin:.6rem 0}
.zb-kernkarte{border:1px solid var(--linie);border-top:3px solid var(--akzent);border-radius:.6rem;padding:.6rem;background:var(--bg)}
.zb-kernkarte.zb-gut{border-top-color:#57d977}
.zb-kernkarte.zb-warn{border-top-color:#ffd166}
.zb-kernkarte.zb-gefahr{border-top-color:#e5484d}
.zb-kern-titel{display:block;color:var(--muted);font-size:.82rem;text-transform:uppercase;letter-spacing:.04em}
.zb-kern-wert{display:block;font-size:1.35rem;line-height:1.2}
.zb-kern-wort{display:block;color:var(--muted);font-size:.9rem}
.zb-warnung{border:1px solid #e5484d;border-left:4px solid #e5484d;border-radius:.5rem;padding:.5rem .8rem}
.zb-warnung a{color:var(--akzent);font-weight:700}
.zb-gruppe{border:1px solid var(--linie);border-radius:.6rem;margin:.6rem 0;padding:.4rem .8rem}
.zb-gruppe>summary{cursor:pointer;font-weight:800;color:var(--akzent);text-transform:uppercase;letter-spacing:.03em;padding:.3rem 0}
.zb-akt{margin:.4rem 0}
.zb-akt>summary{cursor:pointer;font-weight:700}
.zb-entscheidungen{margin:.3rem 0;padding-left:1.2rem}
.zb-entscheidungen a{color:var(--akzent);font-weight:700}
.zb-feldkopf{display:flex;align-items:flex-start;gap:.5rem}
.zb-feldkopf>span:first-child{flex:1}
.zb-hilfe{display:inline-block}
.zb-hilfe summary{cursor:pointer;list-style:none;border:1px solid var(--linie);border-radius:50%;width:1.5rem;height:1.5rem;text-align:center;line-height:1.5rem;color:var(--akzent);font-weight:800}
.zb-hilfe summary::-webkit-details-marker{display:none}
.zb-hilfe p{color:var(--muted);margin:.3rem 0;line-height:1.45;font-weight:400}
.zb-figuren{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:.5rem;margin:.5rem 0}
.zb-figur{border:1px solid var(--linie);border-radius:.5rem;padding:.5rem .7rem;background:var(--bg)}
.zb-figur a{color:var(--akzent);font-weight:700}
.zb-uebertrag,.zb-ausgang{border:1px solid var(--akzent);border-radius:.6rem;padding:.6rem .8rem;margin:.6rem 0}
.zb-knoepfe{display:flex;flex-wrap:wrap;gap:.4rem}
.zb-hinweis{color:var(--muted);font-size:.9rem}
.zb-mission{margin:1rem 0}
@media print{
  html.zb-druck body *{visibility:hidden}
  html.zb-druck #zustand-auto,html.zb-druck #zustand-auto *{visibility:visible}
  html.zb-druck #zustand-auto{position:absolute;inset:0;border:none;background:#fff;color:#000;font-size:11pt}
  html.zb-druck #zustand-auto .zb-knoepfe,html.zb-druck #zustand-auto .zb-hilfe,
  html.zb-druck #zustand-auto .zustand-werte{display:none}
  html.zb-druck #zustand-auto details{display:block}
  html.zb-druck #zustand-auto textarea{border:none;background:#fff;color:#000}
}
/* Missionsziele abhaken (KONZEPT-MISSIONSZIELE-ABHAKEN.md) */
.mz-kampagne{font-weight:700;color:var(--akzent)}
.mz-seite{border:1px solid var(--linie);border-radius:.6rem;padding:.6rem .9rem;margin:.7rem 0}
.mz-seite h4{margin:.2rem 0;color:var(--akzent)}
.mz-ziel{display:flex;gap:.6rem;align-items:flex-start;border:1px solid var(--linie);border-radius:.4rem;padding:.55rem .7rem;margin:.45rem 0;cursor:pointer}
.mz-ziel input{width:1.6rem;height:1.6rem;flex:none;margin-top:.1rem;accent-color:var(--akzent)}
.mz-ziel span{flex:1}
.mz-classified{border:1px dashed var(--linie);border-radius:.5rem;padding:.5rem .7rem;margin:.6rem 0}
.mz-classified button{margin:.2rem .2rem .2rem 0}
.mz-waehlen.aktiv{border-color:var(--akzent);color:var(--akzent);font-weight:800}
.mz-stand{font-weight:700}
"""

WURF_JS = (Path(__file__).resolve().parent / "wurf.js").read_text(encoding="utf-8")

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
  const b=document.querySelector('.bandfilter [aria-pressed=true]')?.dataset.band||'';
  document.querySelectorAll('[data-figur]').forEach(el=>{
    el.style.display=(!q||el.dataset.figur.includes(q))&&(!f||el.dataset.fraktion===f)&&(!b||(el.dataset.baende||'').split(' ').includes(b))?'':'none';});
  const z=document.getElementById('treffer');
  if(z)z.textContent=[...document.querySelectorAll('[data-figur]')].filter(e=>e.style.display!=='none').length+' Charaktere';
}
document.querySelectorAll('.bandfilter button').forEach(k=>k.addEventListener('click',()=>{
  document.querySelectorAll('.bandfilter button').forEach(x=>x.setAttribute('aria-pressed',x===k));filtern();}));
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
  const m=datei.match(/^roman([0-9])?(-aleph|-shindenbutai|-nomads)?\.html$/);
  const abschnitte=[...document.querySelectorAll('details[id^="abschnitt-"]')];
  if((!m&&datei!=='roman-shasvastii.html')||!abschnitte.length)return;
  // Zweit-Track: eigener Gelesen-Speicher (roman-shasvastii -> band1-shasvastii,
  // roman4-aleph -> band4-aleph, roman5-aleph -> band5-aleph), getrennt vom PanO-Track.
  const band=datei==='roman-shasvastii.html'?'1-shasvastii':((m[1]||'1')+(m[2]||''));
  const schluessel='open-or-burn-gelesen-band'+band;
  const missionSchluessel='open-or-burn-gespielt-band'+band;
  function laden(k){try{return new Set(JSON.parse(localStorage.getItem(k)||'[]'));}catch(e){return new Set();}}
  let gelesen=laden(schluessel), gespielt=laden(missionSchluessel);
  const speichern=()=>{localStorage.setItem(schluessel,JSON.stringify([...gelesen].sort((a,b)=>a-b)));
    localStorage.setItem(missionSchluessel,JSON.stringify([...gespielt].sort((a,b)=>a-b)));};
  const nrVon=el=>parseInt(el.id.replace('abschnitt-',''),10);
  const haupt=abschnitte.filter(el=>el.querySelector(':scope > summary .haupt'));
  const hauptNrn=haupt.map(nrVon);
  // Fortschrittsanzeige
  const box=document.createElement('div');box.className='gelesen-fortschritt';box.id='gelesen-fortschritt';
  box.innerHTML='<p class="gelesen-stand"></p><p class="gelesen-akte"></p>'
    +'<p><button type="button" id="gelesen-weiter">Erster ungelesener Abschnitt im Hauptweg</button> '
    +'<button type="button" id="gelesen-reset">Gelesen-Marker zurücksetzen</button></p>';
  const zeichen=haupt[0]?.querySelector(':scope > summary .haupt');
  if(zeichen){const l=document.createElement('p');l.className='haupt-legende';
    l.append(zeichen.cloneNode(true),' Hauptweg: der Hauptweg der Geschichte');box.appendChild(l);}
  const weiterAlt=document.getElementById('weiterlesen');
  if(weiterAlt)weiterAlt.after(box);else document.querySelector('main')?.prepend(box);
  // Weiterlesen je Akt: zuletzt geöffneter Abschnitt, sonst erster ungelesener Hauptweg-Abschnitt
  const zuletztSchluessel='open-or-burn-zuletzt-band'+band;
  const zuletzt=()=>parseInt(localStorage.getItem(zuletztSchluessel)||'',10);
  const aktKnoepfe=[];
  for(let akt=1;akt<=5;akt++){
    const imAkt=abschnitte.filter(el=>Math.ceil(nrVon(el)/56)===akt);
    if(!imAkt.length)continue;
    const k=document.createElement('button');k.type='button';k.className='akt-weiter';
    imAkt[0].parentElement.prepend(k);
    const ziel=()=>{const z=zuletzt();
      if(Math.ceil(z/56)===akt)return z;
      return hauptNrn.find(n=>Math.ceil(n/56)===akt&&!gelesen.has(n));};
    k.addEventListener('click',()=>oeffne('abschnitt-'+ziel()));
    aktKnoepfe.push(()=>{const n=ziel();k.hidden=n===undefined;
      k.innerHTML='<span>'+(gelesen.size?'Weiterlesen':'Lesen ab')+' · Abschnitt '+n+'</span><span>→</span>';});
  }
  abschnitte.forEach(el=>el.addEventListener('toggle',()=>{
    if(el.open){localStorage.setItem(zuletztSchluessel,nrVon(el));aktKnoepfe.forEach(f=>f());}}));
  function fortschritt(){
    aktKnoepfe.forEach(f=>f());
    const hauptGelesen=hauptNrn.filter(n=>gelesen.has(n)).length;
    box.querySelector('.gelesen-stand').textContent=
      'Gelesen: '+gelesen.size+' von '+abschnitte.length+' Abschnitten · Hauptweg: '+hauptGelesen+' von '+hauptNrn.length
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
  document.querySelectorAll('[id^="mission-"][id$="-spielen"]').forEach(el=>{
    const n=parseInt(el.id.replace(/[^0-9]/g,''),10);
    const knopf=document.createElement('button');
    knopf.type='button';knopf.className='gelesen-knopf';
    const zeigen=()=>{knopf.textContent=gespielt.has(n)?'✓ Gespielt':'○ Gespielt';
      knopf.setAttribute('aria-pressed',gespielt.has(n)?'true':'false');
      el.classList.toggle('gelesen',gespielt.has(n));};
    knopf.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();
      gespielt.has(n)?gespielt.delete(n):gespielt.add(n);speichern();zeigen();fortschritt();});
    el.appendChild(knopf);zeigen();
  });
  box.querySelector('#gelesen-weiter').addEventListener('click',()=>{
    const ziel=hauptNrn.find(n=>!gelesen.has(n));
    if(ziel===undefined){alert('Hauptweg komplett gelesen.');return;}
    oeffne('abschnitt-'+ziel);
  });
  box.querySelector('#gelesen-reset').addEventListener('click',()=>{
    if(!confirm('Alle Gelesen- und Gespielt-Marker für Band '+band+' löschen?'))return;
    gelesen.clear();gespielt.clear();speichern();
    abschnitte.forEach(el=>{el.classList.remove('gelesen');
      const k=el.querySelector(':scope > summary .gelesen-knopf');
      if(k){k.textContent='○ Gelesen';k.setAttribute('aria-pressed','false');}});
    document.querySelectorAll('[id^="mission-"][id$="-spielen"]').forEach(el=>{
      el.classList.remove('gelesen');
      const k=el.querySelector('.gelesen-knopf');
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

// Zustandsblatt verbessert (KONZEPT-ZUSTANDSBLATT-VERBESSERUNG.md,
// ZB-01 bis ZB-10, Rinaldo 2026-12-28, Empfehlungen ZB-F01 bis ZB-F04: ja):
// Ein Blatt, ein Stand — Automatik-Felder sind das Blatt, alte händische
// Felder und Druck-Tabelle entfallen (Werte werden übernommen, Drucken
// per Knopf). Oben Lage auf einen Blick, jeder Wert mit Maßstab und
// Folge, Ruf je Seite getrennt, Entscheidungsliste je Akt mit Links,
// Spoiler-Schutz (Band 1 PanO: keine Shasvastii-Namen vor Abschnitt 113),
// Export/Import/Kopieren, Übertrag in den nächsten Band mit Bestätigung,
// Figuren als Karten. Gilt für Band 1 PanO, Band 1 Shasvastii, Band 2,
// Band 3 und als WIP-Vorteil auf den Missionsseiten.
// Würfelregel (Rinaldo 2026-12-29): W20 ≤ WIP, keine festen Erschwernisse
// und keine festen Zielzahlen; Vorteil +3, höchstens +6, Alarm −3 je Stufe über 1.
// Hörbuch-Seiten laden app.js nicht und bleiben unangetastet.
(function(){
  const datei=location.pathname.split('/').pop()||'';
  const ZB={
    '1':{titel:'Band 1 · Der warme Container',roman:'roman.html',mission:'missionen.html',
      naechster:'2',naechsterTitel:'Band 2 · Paper Flag',
      ruf:['PanOceania','Shasvastii','O-12','Nomads','Haqqislam','Yu Jing'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Ausrüstung','Verletzungen','Belastung','Gedenkliste','Zielpunkte','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Samen','Asche'],spoilerAb:113,spoilerRuf:'Ruf Shasvastii',
      figuren:[[1,'Mara Voss',1,'Dienstmarke des Vaters'],[2,'Denis Adeyemi',2,'Kinderzeichnung'],
        [3,'Lina Park',2,'Brief an June'],[4,'Ibarra',1,'Namensliste'],[5,'Tomas Voss',1,'Fahrrad'],
        [6,'Sshae',113,'Samen'],[7,'Vorn',113,'Kinderlied'],[8,'Ithil',113,'Regenphiole'],
        [9,'Othae, der Samenwächter',113,'Namen']]},
    '1-shasvastii':{titel:'Band 1 · Shasvastii-Track',roman:'roman-shasvastii.html',mission:'missionen.html',
      naechster:'2',naechsterTitel:'Band 2 · Paper Flag',
      ruf:['Shasvastii','EI','PanOceania','O-12'],
      werte:['Tarnung','EI-Druck','Samen','Zeit','Beziehungen','Informationen','Ruf','Schulden','Namen gelernt','Gedenkliste','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Samen','Asche'],
      figuren:[[6,'Sshae',1,'Samen'],[7,'Vorn',1,'Kinderlied'],[8,'Ithil',1,'Regenphiole'],
        [9,'Othae, der Samenwächter',1,'Namen'],[1,'Mara Voss',228,''],[5,'Tomas Voss',228,''],
        [2,'Denis Adeyemi',237,''],[3,'Lina Park',237,'']]},
    '2':{titel:'Band 2 · Paper Flag',roman:'roman2.html',mission:'missionen2.html',
      naechster:'3',naechsterTitel:'Band 3 · Two Lieutenants',
      ruf:['PanOceania/Kestrel','JSA/Shindenbutai','Yu Jing','O-12','Siedler','Kempeitai'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Ausrüstung','Verletzungen','Belastung','Gedenkliste','Zielpunkte','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Samen','Asche'],
      figuren:[[1,'Mara Voss',1,''],[47,'Akari Tanabe',3,''],[51,'Rin Hoshino',12,''],
        [3,'Lina Park',1,''],[2,'Denis Adeyemi',1,''],[18,'Aisha Adeyemi',1,''],
        [5,'Tomas Voss',1,''],[55,'Vivian Cross',2,''],[50,'Shohei Iwata',3,'']]},
    '3':{titel:'Band 3 · Two Lieutenants',roman:'roman3.html',mission:'missionen3.html',
      naechster:'4',naechsterTitel:'Band 4 · No Orders',
      ruf:['PanOceania','Nomads/Corregidor','Bakunin','Tunguska','O-12','Besatzung'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Datenkern','Liste','Verletzungen','Belastung','Gedenkliste','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Befehl','Namen'],
      figuren:[[1,'Mara Voss',1,''],[59,'Lucia Ferrer',1,''],[66,'Tobias Rehn',1,''],
        [65,'Miriam Kade',1,''],[64,'Rafael „Nulo“ Ibáñez',1,''],[58,'Elena Quintana',1,''],
        [57,'Mario Quintana',2,''],[11,'Noa Solano',1,''],[10,'Yara Solano',1,''],[5,'Tomas Voss',1,'']]},
    '4':{titel:'Band 4 · No Orders (PanO)',roman:'roman4.html',mission:'missionen4.html',charaktere:'charaktere4.html',
      naechster:'5',naechsterTitel:'Band 5 · The Licence',
      ruf:['PanOceania','ALEPH SSS','Zivilisten','Hafenbehörde','Klinik'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Verletzungen','Belastung','Gedenkliste','Zielpunkte','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Unterschrift','Name'],
      figuren:[['mara-voss','Mara Voss',1,'Dienstmarke des Vaters'],['denis-adeyemi','Denis Adeyemi',1,'Papierbuch'],
        ['lina-park','Lina Park',1,'Nachricht an June'],['tomas-voss','Tomas Voss',1,''],['sela-armitage','Sela Armitage',1,'faires Angebot'],
        ['june-park','June Park',1,'Linas Halstuch']]},
    '4-aleph':{titel:'Band 4 · No Orders (ALEPH SSS)',roman:'roman4-aleph.html',mission:'missionen4.html',charaktere:'charaktere4.html',
      naechster:'5-aleph',naechsterTitel:'Band 5 · The Licence (ALEPH)',
      ruf:['ALEPH SSS','PanOceania','Zivilisten','Hafenbehörde','Klinik'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Verletzungen','Belastung','Gedenkliste','Zielpunkte','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Unterschrift','Name'],
      figuren:[['sela-armitage','Sela Armitage',1,''],['kian-osei','Kian Osei',1,''],['prisha-nair','Prisha Nair',1,''],
        ['dak-7','DAK-7 „Sieben“',1,''],['milo-ferreira','Milo Ferreira',1,''],['mara-voss','Mara Voss',1,'']]},
    '5':{titel:'Band 5 · The Licence (PanO / Swiss Guard)',roman:'roman5.html',mission:'missionen5.html',charaktere:'charaktere5.html',
      naechster:'',naechsterTitel:'Folgeband',
      ruf:['PanOceania','ALEPH SSS','Kirche','Zivilisten','Lizenzrat'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Verletzungen','Belastung','Gedenkliste','Zielpunkte','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Lizenz','Name'],
      figuren:[['mara-voss','Mara Voss',1,'Dienstmarke des Vaters'],['denis-adeyemi','Denis Adeyemi',1,'Papierbuch'],
        ['anselm-riva','Pater Anselm Riva',1,''],['vera-lindqvist','Vera Lindqvist',1,''],['june-park','June Park',1,'Linas Cube'],
        ['sela-armitage','Sela Armitage',1,'']]},
    '5-aleph':{titel:'Band 5 · The Licence (ALEPH SSS)',roman:'roman5-aleph.html',mission:'missionen5.html',charaktere:'charaktere5.html',
      naechster:'',naechsterTitel:'Folgeband',
      ruf:['ALEPH SSS','PanOceania','Kirche','Zivilisten','Lizenzrat'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Verletzungen','Belastung','Gedenkliste','Zielpunkte','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Lizenz','Name'],
      figuren:[['sela-armitage','Sela Armitage',1,''],['kian-osei','Kian Osei',1,''],['prisha-nair','Prisha Nair',1,''],
        ['dak-7','DAK-7 „Sieben“',1,''],['milo-ferreira','Milo Ferreira',1,''],['mara-voss','Mara Voss',1,'']]}
  };
  const ERKLAERUNG={
    'Alarmstufe':['Bei 2 ziehst du beim Würfeln 3 ab, bei 3 ziehst du 6 ab.','1 heißt: Sie ahnen etwas. 2: Sie suchen dich. 3: Sie jagen dich offen. Schaffst du einen Wurf, sinkt der Alarm, sonst steigt er.'],
    'Zeit':['Wirkt nur auf die Mission.','Gewonnene Zeit bringt dir in Runde 1 einen Befehl mehr, verlorene Zeit einen weniger.'],
    'Zielpunkte':['bewirkt: die Wertung am Ende.','Punkte aus den Missionen für erreichte Ziele. Sie zeigen, ob der Sieg einer war oder nur Überleben.'],
    'Ruf':['bewirkt: ob Türen und Gespräche offen stehen.','Getrennt je Seite, von −3 bis +3: −3 Feind, −1 misstrauisch, 0 fremd, +1 geachtet, +3 vertraut. Menschen erinnern sich, was du getan hast.'],
    'Schulden':['bewirkt: Hilfe, die du einfordern kannst — und Forderungen an dich.','Wer wem etwas schuldet: Geld, einen Gefallen, ein Leben. Schulden holen einen ein, wenn man es am wenigsten will.'],
    'Informationen':['Einmal je Mission darfst du bei einem Wurf 3 dazuzählen.','Was du weißt und andere nicht: Namen, Codes, Pläne. Wissen hilft in Gesprächen und Missionen, weil du vorbereitet bist.'],
    'Ausrüstung':['bewirkt: welche Szenen du lösen kannst.','Was du dabeihast. Was du nicht hast, kannst du nicht benutzen.'],
    'Beziehungen':['bewirkt: Hilfe, Warnungen und zweite Chancen.','Von −3 bis +3: gebrochen, angespannt, fremd, vertraut, nah, Familie. Gebrochenes Vertrauen kostet all das — oft für immer.'],
    'Verletzungen':['bewirkt: wer kämpfen, helfen oder überleben kann.','Wer verwundet ist und wie schwer. Verletzte brauchen Hilfe und können an einer Wunde sterben, wenn niemand sich kümmert.'],
    'Belastung':['bewirkt: wie fehleranfällig ein Mensch wird.','Wie viel jemand innerlich schon trägt: Angst, Schuld, Trauer. Irgendwann bricht jeder.'],
    'Gedenkliste':['bewirkt: dass kein Tod namenlos bleibt.','Die Namen der Toten und wer sie waren. Andere Figuren reagieren darauf, und der Stand geht in den nächsten Band.'],
    'Tarnung':['bewirkt: ob die Zelle Jäger bleibt oder Gejagte wird.','Start 2, Skala 0–3: 3 unsichtbar, 0 aufgeflogen.'],
    'EI-Druck':['bewirkt: wie viel eigene Entscheidung übrig bleibt.','Skala 0–3. Mehr Druck heißt weniger eigene Entscheidungen — irgendwann gehorcht man nur noch.'],
    'Samen':['bewirkt: ob die Zelle eine Zukunft hat.','Der Zustand der Samen: lebend, sterbend oder lernend.'],
    'Risiko':['bewirkt: wie teuer Fehler werden.','Wie gefährlich deine Lage gerade ist. Mehr Risiko heißt: Mehr kann schiefgehen.'],
    'Erinnerungen':['bewirkt: wie Figuren auf dich reagieren.','Was dich geprägt hat — Kindheit, Verlust, Liebe.'],
    'Zweite Sicht':['bewirkt: was die andere Seite parallel tut.','Sie wartet nicht auf dich — ihre Pläne laufen weiter.'],
    'Mission':['bewirkt: den Romanverlauf nach jedem Akt.','Stand und Ergebnis der Missionen. Ihr Ausgang verändert, wer lebt, wer was weiß und wer wem schuldet.'],
    'Zustand':['bewirkt: den schnellen Überblick.','Die allgemeine Lage deiner Seite: Steht es gerade gut — oder kippt alles?'],
    'Sonstiges':['bewirkt: oft später große Szenen.','Alles, was in keine andere Schublade passt. Kleine Dinge entscheiden später oft große Szenen.'],
    'Namen gelernt':['bewirkt: dass du Menschen erreichen kannst statt nur Figuren.','Namen, die du kennst und richtig aussprechen kannst.'],
    'Missionsergebnisse':['bewirkt: was in den nächsten Band mitgeht.','Wie die fünf Missionen ausgegangen sind.'],
    'Ausgangsstufe':['bewirkt: was in den nächsten Band mitgeht.','Wie deine Geschichte endet: Ruf, Schulden, Überlebende, offene Fäden. Der Vorschlag am Ende ist nicht erzwungen.'],
    'Datenkern':['bewirkt: wer Macht über wen hat.','Geschlossen, offen, gelöscht oder verkauft — jede Wahl verändert die Lage an Bord.'],
    'Liste':['bewirkt: wer zählt und wer vergessen wird.','Wer draufsteht, zählt und wird bezahlt. Wer fehlt, wurde vergessen, gestrichen — oder ist die fehlende Person.']};
  function erklaerungFuer(name){
    const n=name.toLowerCase();
    for(const k in ERKLAERUNG)if(n.includes(k.toLowerCase()))return ERKLAERUNG[k];
    return null;
  }
  function laden(k,fallback){try{const v=JSON.parse(localStorage.getItem(k)||'null');return v==null?fallback:v;}catch(e){return fallback;}}
  const klemme=(v,a,b)=>Math.max(a,Math.min(b,v));
  const vorzeichen=v=>(v>0?'+'+v:''+v).replace('-','−');
  const aktVon=n=>klemme(Math.ceil(n/56),1,5);
  function rufSeite(teil,band){
    const cfg=ZB[band],t=teil.toLowerCase();
    const regeln=[[/shasvastii/,'Shasvastii'],[/tunguska/,'Tunguska'],[/bakunin/,'Bakunin'],
      [/nomad|corregidor/,'Nomads/Corregidor'],[/haqqislam/,'Haqqislam'],[/yu ?jing/,'Yu Jing'],
      [/o-12/,'O-12'],[/kempeitai/,'Kempeitai'],[/siedler/,'Siedler'],
      [/jsa|shindenbutai|tanabe|kaiserhof/,'JSA/Shindenbutai'],
      [/aleph|sss|sela/,'ALEPH SSS'],[/kirche|garde|vatikan/,'Kirche'],
      [/zivil|hafenbewohner|klinikpersonal/,'Zivilisten'],[/lizenzrat|archiv/,'Lizenzrat'],
      [/hafenbehörde/,'Hafenbehörde'],[/klinik/,'Klinik'],
      [/pan ?o|kestrel|cross|ibarra/,band==='2'?'PanOceania/Kestrel':'PanOceania'],
      [/besatzung|gast|an bord/,'Besatzung'],[/\bei\b/,'EI']];
    for(const [re,seite] of regeln)if(re.test(t)&&cfg.ruf.includes(seite))return seite;
    if(/nomad/.test(t)&&cfg.ruf.includes('Nomads'))return 'Nomads';
    return '';
  }
  function teileVon(wirkungen){
    const teile=[];
    (wirkungen||[]).forEach(w=>String(w).split(';').forEach(s=>{
      s=s.trim();if(/^zustand:/i.test(s))s=s.replace(/^zustand:\s*/i,'');
      s.split(/,\s*(?=(?:Information|Beziehung|Schuld|Ruf|Zeit|Alarmstufe|Alarm|Tarnung|EI-Druck|Samen|Risiko|Verletzung|Belastung|psychische Belastung|Erinnerung|Gedenkliste|Zweite Sicht|Mission|Challenge|Ausrüstung|Zielpunkte|Ausgangsstufe|Namen|Datenkern|Liste)\b)/)
        .forEach(x=>{x=x.trim();if(x)teile.push(x);});
    }));
    return teile;
  }
  function kategorie(teil,band){
    const n=teil.trim().toLowerCase();
    if(n.startsWith('information'))return 'Informationen';
    if(n.startsWith('beziehung'))return 'Beziehungen';
    if(n.startsWith('schuld'))return 'Schulden';
    if(n.startsWith('ruf')){const s=rufSeite(teil,band);return s?'Ruf '+s:'Ruf allgemein';}
    if(n==='zeit'||n.startsWith('zeit ')||n.startsWith('zeit+')||n.startsWith('zeit−')||n.startsWith('zeit-'))return 'Zeit';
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
    if(n.startsWith('ausrüstung'))return 'Ausrüstung';
    if(n.startsWith('zielpunkte')||n.startsWith('zielzahl'))return 'Zielpunkte';
    if(n.startsWith('ausgangsstufe'))return 'Ausgangsstufe';
    if(n.startsWith('namen'))return 'Namen gelernt';
    if(n.startsWith('datenkern'))return 'Datenkern';
    if(n.startsWith('liste'))return 'Liste';
    if(n.startsWith('zustand'))return 'Zustand';
    return 'Sonstiges';
  }
  function wuerfeLaden(band){return laden('open-or-burn-wurf-band'+band,{});}
  // Alarm bzw. Druck der EI: Start 1, Bereich 1 bis 3, in Lesereihenfolge.
  function alarmLauf(auswahl,wuerfe,band,bis){
    const name=band==='1-shasvastii'?'EI-Druck':'Alarmstufe';
    const ereignisse=[];
    Object.entries(wuerfe||{}).forEach(([k,w])=>ereignisse.push([parseInt(k,10),0,w.ok?-1:1]));
    Object.entries(auswahl||{}).forEach(([von,e])=>teileVon(e.wirkungen).forEach(t=>{
      if(kategorie(t,band)!==name||/bei |oder |möglich|gefahr/i.test(t))return;
      const m=t.match(/([+−-])\s*(\d+)\s*$/);
      if(m)ereignisse.push([parseInt(von,10),1,(m[1]==='+'?1:-1)*parseInt(m[2],10)]);}));
    ereignisse.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
    return ereignisse.filter(e=>e[0]<bis).reduce((a,e)=>klemme(a+e[2],1,3),1);
  }
  function berechnen(auswahl,band){
    const summen={},texte={},infos=[],zeitAkt={1:0,2:0,3:0,4:0,5:0};
    let infoZahl=0;
    const wuerfe=wuerfeLaden(band);
    const eintraege=Object.entries(auswahl||{}).map(([von,e])=>[parseInt(von,10),e])
      .filter(([von])=>von>0).sort((a,b)=>a[0]-b[0]);
    const alle=eintraege.concat(Object.entries(wuerfe).map(([k,w])=>
      [parseInt(k,10),{wirkungen:w.wirkungen||[]}])).sort((a,b)=>a[0]-b[0]);
    alle.forEach(([von,e])=>{
      teileVon(e.wirkungen).forEach(teil=>{
        const kat=kategorie(teil,band);
        const bedingt=/bei |oder |möglich|gefahr|fehlschlag|misserfolg/i.test(teil);
        const zahl=bedingt?null:teil.match(/([+−-])\s*(\d+)\s*$/);
        if(zahl){
          const wert=(zahl[1]==='+'?1:-1)*parseInt(zahl[2],10);
          let label=teil.replace(/\s*[+−-]\s*\d+\s*$/,'').trim();
          if(label.includes(':'))label=label.split(':').slice(1).join(':').trim();
          label=label.replace(/^(information|beziehung|schuld|ruf( bei)?|zeit|alarmstufe|tarnung|ei-druck|samen|risiko|verletzung|belastung|psychische belastung|erinnerung|gedenkliste|zweite sicht|mission|ausrüstung|zielpunkte|ausgangsstufe|namen gelernt|datenkern|liste)\s*/i,'').trim();
          if(kat.startsWith('Ruf '))label='Summe';
          if(!label||label.toLowerCase()===kat.toLowerCase())label='Summe';
          if(kat==='Zeit')zeitAkt[aktVon(von)]+=wert;
          if(kat==='Informationen'){infoZahl+=wert;infos.push({text:'Information '+vorzeichen(wert),von:von});}
          summen[kat]=summen[kat]||{};summen[kat][label]=(summen[kat][label]||0)+wert;
        }else{
          let label=teil.includes(':')?teil.split(':').slice(1).join(':').trim():teil;
          if(!label)label=teil;
          if(kat.startsWith('Ruf')&&label.toLowerCase()===teil.toLowerCase())label=teil;
          texte[kat]=texte[kat]||[];
          const zeile=label+' (§'+von+')';
          if(!texte[kat].includes(zeile))texte[kat].push(zeile);
          if(kat==='Informationen')infos.push({text:label,von:von});
        }
      });
    });
    const summeKat=kat=>Object.values(summen[kat]||{}).reduce((a,b)=>a+b,0);
    return {summen:summen,texte:texte,infos:infos,infoZahl:infoZahl,zeitAkt:zeitAkt,
      eintraege:eintraege,wuerfe:wuerfe,alle:alle,
      alarm:alarmLauf(auswahl,wuerfe,band,9999),
      tarnung:klemme(2+summeKat('Tarnung'),0,3),eiDruck:alarmLauf(auswahl,wuerfe,band,9999),
      summeKat:summeKat};
  }
  function feldText(auto,kat){
    const zeilen=[];
    Object.entries(auto.summen[kat]||{}).forEach(([label,wert])=>zeilen.push(label+' '+vorzeichen(wert)));
    (auto.texte[kat]||[]).forEach(z=>zeilen.push(z));
    return zeilen.join('\n');
  }
  function beziehungWort(v){
    return v<=-3?'gebrochen':v===-2?'belastet':v===-1?'angespannt':v===0?'fremd':
      v===1?'vertraut':v===2?'nah':'Familie';
  }
  function rufWort(v){
    return v<=-3?'Feind':v===-2?'abgelehnt':v===-1?'misstrauisch':v===0?'fremd':
      v===1?'geachtet':v===2?'geschätzt':'vertraut';
  }
  // „Für die Mission“: was der gerade gelesene Akt in die Mission mitgibt
  // (KONZEPT-LESBARKEIT.md, 2b).
  function fuerMission(auswahl,band,akt){
    const shas=band==='1-shasvastii';
    const imAkt=([k])=>aktVon(parseInt(k,10))===akt;
    const wahl=Object.fromEntries(Object.entries(auswahl||{}).filter(imAkt));
    const wurf=Object.entries(wuerfeLaden(band)).filter(imAkt);
    const teile=[];
    Object.values(wahl).forEach(e=>teile.push(...teileVon(e.wirkungen)));
    wurf.forEach(([,w])=>teile.push(...teileVon(w.wirkungen)));
    const summe={};let info=0,zeit=0,schuld=0;const verletzt={};
    teile.forEach(t=>{
      const kat=kategorie(t,band);
      const m=t.match(/([+−-])\s*(\d+)\s*$/);
      const w=m?(m[1]==='+'?1:-1)*parseInt(m[2],10):1;
      if(kat==='Informationen')info+=w;
      else if(kat==='Zeit')zeit+=m?w:0;
      else if(kat==='Schulden')schuld++;
      else if(kat==='Verletzungen'){
        const x=t.replace(/^verletzung:?\s*/i,'').split(',').map(v=>v.trim());
        if(x.length>1&&!/möglich/i.test(t))verletzt[x[0]]={teil:x[1],schwer:x.includes('schwer')};
      }else if((kat==='Beziehungen'||kat.startsWith('Ruf '))&&m){
        const n=t.replace(/\s*[+−-]\s*\d+\s*$/,'').replace(/^[^:]*:\s*/,'').trim();
        const key=(kat==='Beziehungen'?'B|':'R|')+n;summe[key]=(summe[key]||0)+w;
      }
    });
    const alarm=alarmLauf(auswahl,wuerfeLaden(band),band,akt*56+1);
    const zeilen=[(shas?'Druck der EI':'Alarm')+': Du beginnst die Mission mit '+alarm+'.'];
    const werte={Bein:'Bewegung −1',Fuß:'Bewegung −1',Arm:'Schießen −1',Hand:'Schießen −1',
      Schulter:'Schießen −1',Kopf:'Willenskraft −1',Rumpf:'Körper −1'};
    Object.entries(verletzt).slice(0,2).forEach(([wer,v])=>{
      const s=werte[v.teil]||'Körper −1';
      zeilen.push(wer+': '+(v.schwer?s.replace('−1','−2'):s)+' (verletzt: '+v.teil+').');});
    if(zeit>0)zeilen.push('Zeit gewonnen: In Runde 1 hast du einen Befehl mehr.');
    if(zeit<0)zeilen.push('Zeit verloren: In Runde 1 hast du einen Befehl weniger.');
    if(info>0)zeilen.push('Information: Einmal in dieser Mission darfst du bei einem Wurf 3 dazuzählen.');
    if(schuld)zeilen.push('Schuld: Einmal verzögert der Auto-Player eine deiner Aktionen.');
    Object.entries(summe).forEach(([k,v])=>{
      const n=k.slice(2);
      if(k[0]==='B'&&v>=2)zeilen.push(n+' steht dir nah: Einmal darfst du einen misslungenen Wurf wiederholen.');
      if(k[0]==='R'&&v>=2)zeilen.push('Guter Ruf ('+n+'): Der Auto-Player handelt erst ab Runde 2.');
      if(k[0]==='R'&&v<=-2)zeilen.push('Schlechter Ruf ('+n+'): Der Auto-Player darf einmal zusätzlich handeln.');
    });
    if(shas&&berechnen(wahl,band).tarnung>=3)zeilen.push('Gute Tarnung: Eine Figur beginnt getarnt.');
    return {zeilen:zeilen,gelesen:Object.keys(wahl).length+wurf.length};
  }
  function missionsBlock(titel,daten){
    const box=document.createElement('div');box.className='fuer-mission';
    const k=document.createElement('p');const s=document.createElement('strong');s.textContent=titel;k.appendChild(s);
    const ul=document.createElement('ul');
    daten.zeilen.forEach(z=>{const li=document.createElement('li');li.textContent=z;ul.appendChild(li);});
    box.append(k,ul);return box;
  }
  // Missionsseiten: je Mission die Liste aus dem passenden Akt.
  const missionTreffer=datei.match(/^missionen([2-5])?\.html$/);
  if(missionTreffer){
    const nr=missionTreffer[1]||'1';
    const baende=[nr];
    if(nr==='1')baende.push('1-shasvastii');
    if(nr==='4'||nr==='5')baende.push(nr+'-aleph');
    const box=document.createElement('div');box.className='zustand-auto zb-mission';
    baende.forEach(band=>{
      const cfg=ZB[band],auswahl=laden('open-or-burn-auswahl-band'+band,{});
      if(!Object.keys(auswahl).length&&!Object.keys(wuerfeLaden(band)).length)return;
      const k=document.createElement('p');const a=document.createElement('a');
      a.href=cfg.roman+'#zustandsblatt';a.textContent='Dein Spielstand: '+cfg.titel;
      k.appendChild(a);box.appendChild(k);
      for(let m=1;m<=5;m++){
        const d=fuerMission(auswahl,band,m);
        if(d.gelesen)box.appendChild(missionsBlock('Für Mission '+m,d));}
    });
    if(!box.children.length){
      const p=document.createElement('p');
      p.textContent='Dein Spielstand ist noch leer. Liest du zuerst den Akt im Roman, steht hier, was du in die Mission mitnimmst.';
      box.appendChild(p);}
    const main=document.querySelector('main');
    if(main)main.prepend(box);
    return;
  }
  const romanTreffer=datei.match(/^roman([0-9])?(-aleph)?\.html$/);
  const abschnitte=[...document.querySelectorAll('details[id^="abschnitt-"]')];
  if((!romanTreffer&&datei!=='roman-shasvastii.html')||!abschnitte.length)return;
  const band=datei==='roman-shasvastii.html'?'1-shasvastii':((romanTreffer[1]||'1')+(romanTreffer[2]||''));
  const cfg=ZB[band];
  const auswahlSchluessel='open-or-burn-auswahl-band'+band;
  const manuellSchluessel='open-or-burn-zustand-manuell-band'+band;
  let auswahl=laden(auswahlSchluessel,{}),manuell=laden(manuellSchluessel,{});
  const speichern=()=>{localStorage.setItem(auswahlSchluessel,JSON.stringify(auswahl));
    localStorage.setItem(manuellSchluessel,JSON.stringify(manuell));};
  const blatt=[...document.querySelectorAll('details.klapp')].find(d=>
    (d.querySelector(':scope > summary')?.textContent||'').trim().startsWith('Dein Spielstand'));
  if(!blatt)return;
  blatt.id='zustandsblatt';
  const inhalt=blatt.querySelector(':scope > .klapp-inhalt')||blatt;
  // ZB-01: alte händische Felder übernehmen, dann ein Blatt statt dreimal.
  const legacyMap={'Alarmstufe (0–3)':'Alarmstufe','Zeit / Frist':'Zeit','Zielpunkte':'Zielpunkte',
    'Schulden (wer, bei wem)':'Schulden','Informationen':'Informationen','Ausrüstung':'Ausrüstung',
    'Verletzungen und psychische Belastung':'Verletzungen','Gedenkliste':'Gedenkliste'};
  blatt.querySelectorAll('[data-zustand]').forEach(feld=>{
    const name=feld.dataset.zustand||'';
    let kat=legacyMap[name]||name.replace(/^Shasvastii\s+/,'').replace(/\s*\(.*\)\s*$/,'').trim();
    if(kat.startsWith('Ruf '))kat=kat; // Ruf je Seite bleibt getrennt
    const wert=(feld.value||localStorage.getItem('dwc-zustand-'+name)||'').trim();
    if(wert&&!(kat in manuell))manuell[kat]=wert;
  });
  speichern();
  inhalt.innerHTML='';
  const panel=document.createElement('div');panel.className='zustand-auto';panel.id='zustand-auto';
  inhalt.appendChild(panel);
  function erreicht(){
    const gelesen=laden('open-or-burn-gelesen-band'+band,[]);
    let max=0;
    (Array.isArray(gelesen)?gelesen:[]).forEach(n=>{max=Math.max(max,parseInt(n,10)||0);});
    Object.entries(auswahl).forEach(([von,e])=>{max=Math.max(max,parseInt(von,10)||0,e.ziel||0);});
    return max;
  }
  function hilfe(name){
    const e=erklaerungFuer(name);if(!e)return null;
    const d=document.createElement('details');d.className='zb-hilfe';
    const s=document.createElement('summary');s.textContent='?';
    s.title='Was bedeutet das?';s.setAttribute('aria-label','Was bedeutet '+name+'?');
    const p=document.createElement('p');
    const stark=document.createElement('strong');stark.textContent=e[0]+' ';
    p.append(stark,document.createTextNode(e[1]));d.append(s,p);return d;
  }
  function exportieren(){
    const daten={typ:'open-or-burn-zustand',version:2,band:band,titel:cfg.titel,
      datum:new Date().toISOString(),auswahl:auswahl,manuell:manuell,wuerfe:wuerfeLaden(band),ziele:laden('open-or-burn-ziele-band'+band.replace('-shasvastii',''),{})};
    const blob=new Blob([JSON.stringify(daten,null,2)],{type:'application/json'});
    const a=document.createElement('a');a.href=URL.createObjectURL(blob);
    a.download='zustandsblatt-band'+band+'.json';a.click();
    setTimeout(()=>URL.revokeObjectURL(a.href),1000);
    return daten;
  }
  function zeigen(){
    const auto=berechnen(auswahl,band);
    const max=erreicht(),aktAktuell=aktVon(Math.max(1,max));
    const anzahl=auto.eintraege.length;
    panel.innerHTML='';
    const kopf=document.createElement('p');
    kopf.innerHTML='<strong>'+cfg.titel+'.</strong> '+anzahl
      +' Entscheidung'+(anzahl===1?'':'en')+' getroffen. Nur in diesem Browser gespeichert; '
      +'anderes Gerät = Export unten. Händisch ändern geht immer, deine Änderung bleibt stehen.';
    panel.appendChild(kopf);
    // Übertrag aus dem vorigen Band: automatisch vorschlagen, mit Bestätigung (ZB-04/F03).
    const uebertrag=laden('open-or-burn-uebertrag-band'+band,null);
    if(uebertrag&&!uebertrag.uebernommen){
      const box=document.createElement('div');box.className='zb-uebertrag';
      const p=document.createElement('p');
      p.textContent='Stand aus '+uebertrag.vonTitel+' gefunden (Ruf, Schulden, Beziehungen, '
        +'Gedenkliste, Ausgangsstufe). In dieses Blatt übernehmen?';
      const ja=document.createElement('button');ja.type='button';ja.textContent='Übernehmen';
      ja.addEventListener('click',()=>{
        Object.entries(uebertrag.werte||{}).forEach(([kat,wert])=>{
          if(!wert)return;
          const zeile='Übertrag aus '+uebertrag.vonTitel+': '+wert;
          manuell[kat]=manuell[kat]&&manuell[kat].includes(zeile)?manuell[kat]
            :((manuell[kat]?manuell[kat]+'\n':'')+zeile);});
        uebertrag.uebernommen=true;
        localStorage.setItem('open-or-burn-uebertrag-band'+band,JSON.stringify(uebertrag));
        speichern();zeigen();});
      const nein=document.createElement('button');nein.type='button';nein.textContent='Nicht übernehmen';
      nein.addEventListener('click',()=>{uebertrag.uebernommen=true;
        localStorage.setItem('open-or-burn-uebertrag-band'+band,JSON.stringify(uebertrag));zeigen();});
      box.append(p,ja,document.createTextNode(' '),nein);panel.appendChild(box);
    }
    // ZB-02: Lage auf einen Blick.
    const manuellZahl=kat=>{const m=String(manuell[kat]||'').match(/-?\d+/);return m?parseInt(m[0],10):null;};
    const alarmAnzeige=klemme(manuellZahl('Alarmstufe')??auto.alarm,1,3);
    const zeitAnzeige=auto.zeitAkt[aktAktuell];
    const bezEintraege=Object.entries(auto.summen['Beziehungen']||{}).sort((a,b)=>b[1]-a[1]);
    const infoAnzeige=auto.infos.length;
    const kern=document.createElement('div');kern.className='zb-kern';
    function kernKarte(titel,wert,wort,stufe){
      const k=document.createElement('div');k.className='zb-kernkarte zb-'+stufe;
      const t=document.createElement('span');t.className='zb-kern-titel';t.textContent=titel;
      const w=document.createElement('strong');w.className='zb-kern-wert';w.textContent=wert;
      const s=document.createElement('span');s.className='zb-kern-wort';s.textContent=wort;
      k.append(t,w,s);kern.appendChild(k);
    }
    if(band==='1-shasvastii'){
      kernKarte('Tarnung',auto.tarnung+' / 3',auto.tarnung>=3?'unsichtbar':auto.tarnung===2?'verborgen':auto.tarnung===1?'Spuren sichtbar':'aufgeflogen',auto.tarnung<=1?'gefahr':auto.tarnung===2?'warn':'gut');
      kernKarte('EI-Druck',auto.eiDruck+' / 3',auto.eiDruck===0?'eigene Entscheidung':auto.eiDruck===1?'der EI hört mit':auto.eiDruck===2?'der EI drängt':'nur noch Gehorsam',auto.eiDruck>=2?'gefahr':auto.eiDruck===1?'warn':'gut');
    }else{
      kernKarte('Alarmstufe',alarmAnzeige+' / 3',
        ['sie ahnen etwas','sie suchen dich','sie jagen dich offen'][alarmAnzeige-1],
        alarmAnzeige>=3?'gefahr':alarmAnzeige===2?'warn':'gut');
    }
    kernKarte('Zeit Akt '+aktAktuell,vorzeichen(zeitAnzeige),
      zeitAnzeige<0?'in der Mission ein Befehl weniger':zeitAnzeige>0?'in der Mission ein Befehl mehr':'ausgeglichen',
      zeitAnzeige<0?'warn':'gut');
    kernKarte('Informationen',String(infoAnzeige),
      infoAnzeige?'in der Mission einmal 3 dazuzählen':'noch kein Wissen gesammelt',
      infoAnzeige?'gut':'warn');
    if(bezEintraege.length){
      const [name,wert]=bezEintraege[0];
      kernKarte('Beziehung',name+' '+vorzeichen(wert),beziehungWort(wert),wert<0?'gefahr':'gut');
    }else{
      kernKarte('Beziehungen','—','noch niemand steht dir nah','warn');
    }
    const schuldenZeilen=(auto.texte['Schulden']||[]).length+Object.keys(auto.summen['Schulden']||{}).length;
    kernKarte('Schulden',String(schuldenZeilen),schuldenZeilen?'offen — jemand wartet':'keine offene Schuld',schuldenZeilen?'warn':'gut');
    panel.appendChild(kern);
    for(let m=1;m<=aktAktuell;m++){
      const d=fuerMission(auswahl,band,m);
      if(d.gelesen)panel.appendChild(missionsBlock('Für Mission '+m,d));}
    if(!anzahl&&!Object.keys(manuell).length){
      const leer=document.createElement('p');leer.className='zustand-auto-leer';
      leer.textContent='Noch nichts eingetragen. Sobald du eine Auswahl angetippt hast, trägt sie sich hier ein.';
      panel.appendChild(leer);
    }
    // ZB-03: Schwellen und Warnungen mit Folge und Link.
    const warnungen=[];
    if(band!=='1-shasvastii'&&alarmAnzeige>=2)warnungen.push(['Alarmstufe '+alarmAnzeige+': '
      +(alarmAnzeige>=3?'Sie jagen dich offen — nächste Mission −6 auf WIP (Alarmstufe 3, −3 je Stufe über 1).'
        :'Sie suchen dich — nächste Mission −3 auf WIP (Alarmstufe 2, −3 je Stufe über 1).'),cfg.mission,'Zur Mission']);
    if(band==='1-shasvastii'&&auto.tarnung<=1)warnungen.push(['Tarnung '+auto.tarnung
      +': Die Zelle ist fast aufgeflogen.',cfg.mission,'Zur Mission']);
    if(band==='1-shasvastii'&&auto.eiDruck>=2)warnungen.push(['EI-Druck '+auto.eiDruck
      +': Kaum noch eigene Entscheidung.',null,'']);
    if(zeitAnzeige<=1)warnungen.push(['Zeit Akt '+aktAktuell+': '+zeitAnzeige+' von 3 — '
      +(zeitAnzeige<=0?'die Frist ist weg, die Geschichte entscheidet ohne dich.':'es wird eng.'),null,'']);
    bezEintraege.filter(([,w])=>w<=-2).forEach(([name,w])=>
      warnungen.push(['Beziehung '+name+' '+vorzeichen(w)+' ('+beziehungWort(w)+'): Hilfe und zweite Chancen sind weg.',null,'']));
    cfg.ruf.forEach(seite=>{
      const w=auto.summeKat('Ruf '+seite);
      if(w<=-2)warnungen.push(['Ruf '+seite+' '+vorzeichen(w)+' ('+rufWort(w)+'): Türen bleiben zu.',null,'']);});
    warnungen.forEach(([text,href,linkText])=>{
      const p=document.createElement('p');p.className='zb-warnung';p.textContent=text+' ';
      if(href){const a=document.createElement('a');a.href=href;a.textContent=linkText;p.appendChild(a);}
      panel.appendChild(p);});
    // ZB-09: Übersicht nur mit Werten dieses Bands.
    const werte=document.createElement('details');werte.className='zustand-werte';
    const wsum=document.createElement('summary');wsum.textContent='Was bedeuten die Werte?';
    const wliste=document.createElement('ul');
    cfg.werte.forEach(k=>{
      const e=erklaerungFuer(k);if(!e)return;
      const li=document.createElement('li');
      const d=document.createElement('details');d.className='zustand-erklaerung-klapp';
      const s=document.createElement('summary');s.textContent=k;
      const p=document.createElement('p');
      const stark=document.createElement('strong');stark.textContent=e[0]+' ';
      p.append(stark,document.createTextNode(e[1]));d.append(s,p);li.appendChild(d);wliste.appendChild(li);});
    werte.append(wsum,wliste);panel.appendChild(werte);
    // ZB-02/01: Details je Gruppe, leere Werte nicht gezeigt.
    const gruppen=[
      ['Menschen',['Beziehungen']],
      ['Lage',band==='1-shasvastii'
        ?['Tarnung','EI-Druck','Samen','Zeit','Risiko','Mission','Zielpunkte','Ausgangsstufe','Zustand']
        :['Alarmstufe','Zeit','Risiko','Mission','Zielpunkte','Ausgangsstufe','Zustand']],
      ['Wissen',['Informationen','Zweite Sicht','Namen gelernt','Datenkern','Liste']],
      ['Preis',['Schulden','Verletzungen','Belastung','Gedenkliste','Erinnerungen','Ausrüstung','Sonstiges']]];
    const rufKats=cfg.ruf.map(s=>'Ruf '+s).concat(['Ruf allgemein']);
    gruppen[1][1]=gruppen[1][1].concat(rufKats);
    const gezeigt=new Set();
    function feldBauen(kat){
      const autoText=feldText(auto,kat);
      if(!autoText&&!(kat in manuell))return null;
      if(cfg.spoilerRuf===kat&&max<(cfg.spoilerAb||0)&&!autoText&&!manuell[kat])return null;
      gezeigt.add(kat);
      const label=document.createElement('label');label.className='zustand-auto-feld';
      const kopfZeile=document.createElement('span');kopfZeile.className='zb-feldkopf';
      const titel=document.createElement('span');
      let massstab='';
      if(kat==='Alarmstufe')massstab=' · Skala 0–3, Start 0, Stand '+alarmAnzeige;
      if(kat==='Tarnung')massstab=' · Skala 0–3, Start 2, Stand '+auto.tarnung;
      if(kat==='EI-Druck')massstab=' · Skala 0–3, Start 0, Stand '+auto.eiDruck;
      if(kat==='Zeit')massstab=' · Start 3 je Akt: '+[1,2,3,4,5].map(a=>'Akt '+a+' '+(3+auto.zeitAkt[a])+'/3').join(' · ');
      if(kat==='Beziehungen')massstab=' · Skala −3…+3 (fremd/vertraut/Familie)';
      if(kat.startsWith('Ruf'))massstab=' · Skala −3…+3, Stand '+vorzeichen(auto.summeKat(kat))+' ('+rufWort(auto.summeKat(kat))+')';
      if(kat==='Informationen')massstab=' · in der Mission einmal 3 dazuzählen';
      titel.textContent=kat+massstab+(kat in manuell?' · händisch geändert':'');
      kopfZeile.appendChild(titel);
      const h=hilfe(kat);if(h)kopfZeile.appendChild(h);
      label.appendChild(kopfZeile);
      const feld=document.createElement('textarea');
      feld.value=(kat in manuell)?manuell[kat]:autoText;
      feld.rows=Math.min(12,Math.max(1,feld.value.split('\n').length));
      feld.setAttribute('aria-label',kat);
      feld.addEventListener('input',()=>{manuell[kat]=feld.value;speichern();
        titel.textContent=kat+massstab+' · händisch geändert';});
      label.appendChild(feld);
      if(kat in manuell){
        const autoKnopf=document.createElement('button');autoKnopf.type='button';
        autoKnopf.textContent='Automatik für '+kat;
        autoKnopf.title='Händische Änderung dieses Felds verwerfen';
        autoKnopf.addEventListener('click',()=>{delete manuell[kat];speichern();zeigen();});
        label.appendChild(autoKnopf);
      }
      return label;
    }
    gruppen.forEach(([gruppenName,kats])=>{
      const felder=kats.map(feldBauen).filter(Boolean);
      const istMenschen=gruppenName==='Menschen';
      const d=document.createElement('details');d.className='zb-gruppe';
      if(gruppenName==='Lage'||gruppenName==='Menschen')d.open=true;
      const s=document.createElement('summary');s.textContent=gruppenName;
      d.appendChild(s);
      felder.forEach(f=>d.appendChild(f));
      if(!felder.length&&!istMenschen){
        const leer=document.createElement('p');leer.className='zustand-auto-leer';
        leer.textContent='Noch nichts.';d.appendChild(leer);}
      if(istMenschen){
        // ZB-10 + ZB-07: Figuren als Karten, nur schon vorgekommene.
        const sichtbare=cfg.figuren.filter(([,name,ab])=>
          max>=ab||bezEintraege.some(([n])=>n.includes(name.split(' ')[0])));
        if(sichtbare.length){
          const liste=document.createElement('div');liste.className='zb-figuren';
          sichtbare.forEach(([nr,name,,andenken])=>{
            const kurz=name.split(' ')[0].replace(',','');
            const bez=bezEintraege.find(([n])=>n.includes(kurz));
            const karte=document.createElement('div');karte.className='zb-figur';
            const a=document.createElement('a');a.href=(cfg.charaktere||'charaktere.html')+'#figur-'+nr;a.textContent=name;
            const zeile=document.createElement('span');
            const teile=[];
            if(bez)teile.push(beziehungWort(bez[1])+' ('+vorzeichen(bez[1])+')');
            ['Verletzungen','Belastung'].forEach(kat=>{
              (auto.texte[kat]||[]).filter(z=>z.includes(kurz))
                .forEach(z=>teile.push(kat+': '+z));});
            if(andenken)teile.push('Andenken: '+andenken);
            zeile.textContent=teile.length?' — '+teile.join(' · '):'';
            karte.append(a,zeile);liste.appendChild(karte);});
          d.appendChild(liste);
        }
      }
      panel.appendChild(d);
    });
    // Händisch ergänzen: leere Felder nur hier, nicht in der Hauptansicht.
    const ergaenzenKats=['Ausrüstung','Gedenkliste','Zielpunkte','Ausgangsstufe',
      ...(band==='1-shasvastii'?['Namen gelernt','Missionsergebnisse']:[]),
      ...(band==='3'?['Datenkern','Liste']:[])].filter(k=>!gezeigt.has(k));
    if(ergaenzenKats.length){
      const d=document.createElement('details');d.className='zb-gruppe';
      const s=document.createElement('summary');s.textContent='Händisch ergänzen';
      d.appendChild(s);
      ergaenzenKats.forEach(kat=>{
        const label=document.createElement('label');label.className='zustand-auto-feld';
        const kopfZeile=document.createElement('span');kopfZeile.className='zb-feldkopf';
        const titel=document.createElement('span');titel.textContent=kat;
        kopfZeile.appendChild(titel);const h=hilfe(kat);if(h)kopfZeile.appendChild(h);
        const feld=document.createElement('textarea');feld.value=manuell[kat]||'';
        feld.rows=2;feld.setAttribute('aria-label',kat);
        feld.addEventListener('input',()=>{manuell[kat]=feld.value;speichern();});
        label.append(kopfZeile,feld);d.appendChild(label);});
      panel.appendChild(d);
    }
    // ZB-04: Ausgangsstufe vorschlagen, nicht erzwingen.
    if(max>=225||anzahl>=80){
      const bezPos=bezEintraege.filter(([,w])=>w>0).reduce((a,[,w])=>a+w,0);
      let vorschlag=cfg.ausgang[0],grund='Alarm '+alarmAnzeige+', Informationen '+infoAnzeige+'.';
      if(alarmAnzeige>=3){
        vorschlag=(band==='1'||band==='2'||band==='1-shasvastii')?'Asche':'Preis';
        grund=(band==='1-shasvastii'?'Druck der EI ':'Alarm ')+alarmAnzeige+': Der Ausgang kostet.';
      }else if(infoAnzeige>=6&&bezPos>=2){
        vorschlag=band==='3'?'Namen':(band==='2'?'Vorschrift':'Samen');
        grund='Informationen '+infoAnzeige+' und Beziehungen +'+bezPos
          +': Wissen und Menschen tragen den Ausgang.';
      }else if(band==='3'){vorschlag='Befehl';}
      const box=document.createElement('div');box.className='zb-ausgang';
      const p=document.createElement('p');
      p.innerHTML='<strong>Ausgangsstufe-Vorschlag: '+vorschlag+'.</strong> '+grund
        +' Vorschlag, nicht erzwungen — Stufen: '+cfg.ausgang.join(' / ')+'.';
      const knopf=document.createElement('button');knopf.type='button';
      knopf.textContent='Vorschlag übernehmen';
      knopf.addEventListener('click',()=>{
        manuell['Ausgangsstufe']=vorschlag+' — '+grund;speichern();zeigen();});
      box.append(p,knopf);panel.appendChild(box);
    }
    // ZB-06: Entscheidungen je Akt, Link zurück, Wirkung daneben.
    if(anzahl){
      const d=document.createElement('details');d.className='zb-gruppe';
      const s=document.createElement('summary');
      s.textContent='Getroffene Entscheidungen ('+anzahl+')';d.appendChild(s);
      for(let akt=1;akt<=5;akt++){
        const imAkt=auto.eintraege.filter(([von])=>aktVon(von)===akt);
        if(!imAkt.length)continue;
        const mitWirkung=imAkt.filter(([,e])=>(e.wirkungen||[]).length&&!/^weiter$/i.test(e.text||''));
        const weg=imAkt.length-mitWirkung.length;
        const ad=document.createElement('details');ad.className='zb-akt';
        const as=document.createElement('summary');
        as.textContent='Akt '+akt+': '+mitWirkung.length+' mit Wirkung'+(weg?', '+weg+' Weg':'');
        ad.appendChild(as);
        const ul=document.createElement('ul');ul.className='zb-entscheidungen';
        mitWirkung.forEach(([von,e])=>{
          const li=document.createElement('li');
          const a=document.createElement('a');a.href='#abschnitt-'+von;
          a.dataset.abschnitt='abschnitt-'+von;a.textContent='§'+von;
          a.addEventListener('click',ev=>{ev.preventDefault();oeffne('abschnitt-'+von);
            history.replaceState(null,'','#abschnitt-'+von);});
          li.append(a,document.createTextNode(' → §'+e.ziel+': '+e.text
            +' ('+(e.wirkungen||[]).join('; ')+')'));
          ul.appendChild(li);});
        ad.appendChild(ul);d.appendChild(ad);
      }
      panel.appendChild(d);
    }
    // Knöpfe: Druck, Export/Import/Kopieren, Übertrag, Rückgängig, Reset (ZB-01/04/06/08).
    const knoepfe=document.createElement('p');knoepfe.className='zb-knoepfe';
    function knopf(text,titel,aktion){
      const b=document.createElement('button');b.type='button';b.textContent=text;
      if(titel)b.title=titel;b.addEventListener('click',aktion);knoepfe.appendChild(b);
      knoepfe.appendChild(document.createTextNode(' '));return b;
    }
    knopf('Spielstand drucken / als PDF','Aktuellen Stand sauber auf eine Seite setzen',()=>{
      document.documentElement.classList.add('zb-druck');
      const fertig=()=>{document.documentElement.classList.remove('zb-druck');
        window.removeEventListener('afterprint',fertig);};
      window.addEventListener('afterprint',fertig);window.print();setTimeout(fertig,1000);});
    knopf('Stand exportieren','JSON-Datei für anderes Gerät oder Sicherung',exportieren);
    knopf('Stand kopieren','JSON in die Zwischenablage',async()=>{
      const daten={typ:'open-or-burn-zustand',version:2,band:band,titel:cfg.titel,
        datum:new Date().toISOString(),auswahl:auswahl,manuell:manuell,wuerfe:wuerfeLaden(band),ziele:laden('open-or-burn-ziele-band'+band.replace('-shasvastii',''),{})};
      try{await navigator.clipboard.writeText(JSON.stringify(daten,null,2));
        alert('Stand kopiert. Auf dem anderen Gerät im Spielstand importieren.');}
      catch(e){prompt('Stand kopieren:',JSON.stringify(daten));}});
    const dateiFeld=document.createElement('input');dateiFeld.type='file';
    dateiFeld.accept='.json,application/json';dateiFeld.hidden=true;
    dateiFeld.addEventListener('change',()=>{
      const f=dateiFeld.files[0];if(!f)return;
      f.text().then(text=>{
        const daten=JSON.parse(text);
        if(daten.typ!=='open-or-burn-zustand')throw new Error('falsche Datei');
        if(String(daten.band)!==String(band)&&!confirm('Stand ist von Band '+daten.band
          +', dieses Blatt ist Band '+band+'. Trotzdem importieren?'))return;
        auswahl=daten.auswahl||{};manuell=daten.manuell||{};if(daten.ziele)localStorage.setItem('open-or-burn-ziele-band'+band.replace('-shasvastii',''),JSON.stringify(daten.ziele));
        localStorage.setItem('open-or-burn-wurf-band'+band,JSON.stringify(daten.wuerfe||{}));speichern();markieren();zeigen();alert('Stand importiert.');
      }).catch(()=>alert('Import fehlgeschlagen: keine gültige Spielstand-Datei.'));
    });
    knoepfe.appendChild(dateiFeld);
    knopf('Stand importieren','JSON-Datei von einem anderen Gerät',()=>dateiFeld.click());
    if(cfg.naechster)knopf('Stand in '+cfg.naechsterTitel+' übernehmen',
      'Ruf, Schulden, Beziehungen, Gedenkliste und Ausgangsstufe werden dort vorgeschlagen',()=>{
        const werte={};
        Object.keys(manuell).forEach(kat=>{
          if(kat.startsWith('Ruf')||['Schulden','Beziehungen','Gedenkliste','Ausgangsstufe'].includes(kat))
            werte[kat]=manuell[kat];});
        rufKats.concat(['Schulden','Beziehungen','Gedenkliste','Ausgangsstufe']).forEach(kat=>{
          const t=feldText(auto,kat);if(t&&!werte[kat])werte[kat]=t;});
        localStorage.setItem('open-or-burn-uebertrag-band'+cfg.naechster,JSON.stringify(
          {von:band,vonTitel:cfg.titel,datum:new Date().toISOString(),werte:werte,uebernommen:false}));
        alert('Übertrag gespeichert. In '+cfg.naechsterTitel+' fragt der Spielstand, ob er ihn übernehmen soll.');});
    if(anzahl)knopf('Letzte Entscheidung rückgängig','',()=>{
      const eintraege=Object.entries(auswahl);
      eintraege.sort((a,b)=>((a[1].zeit||0)-(b[1].zeit||0))||(a[0]-b[0]));
      const letzte=eintraege[eintraege.length-1];
      if(!letzte)return;
      delete auswahl[letzte[0]];speichern();markieren();zeigen();});
    knopf('Automatisch neu berechnen','Händische Änderungen verwerfen',()=>{
      if(!confirm('Alle händischen Änderungen verwerfen und Werte aus der Auswahl neu eintragen?'))return;
      manuell={};speichern();zeigen();});
    knopf('Auswahl zurücksetzen','',()=>{
      if(confirm('Vor dem Zurücksetzen den Stand exportieren? OK = erst exportieren, Abbrechen = ohne Export weiter.'))
        exportieren();
      if(!confirm('Alle getroffenen Entscheidungen und Einträge für '+cfg.titel+' löschen?'))return;
      auswahl={};manuell={};localStorage.removeItem('open-or-burn-wurf-band'+band);speichern();markieren();zeigen();document.dispatchEvent(new Event('ob-stand'));});
    panel.appendChild(knoepfe);
    const hinweis=document.createElement('p');hinweis.className='zb-hinweis';
    hinweis.textContent='Dein Spielstand bleibt auf diesem Gerät. Löschst du die Browserdaten, ist er weg.';
    panel.appendChild(hinweis);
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
      const h=a.querySelector('.hinweis');
      const hText=h?h.textContent.replace(/\s+/g,' ').trim():'';
      const klammer=h?hText.match(/^\((.*)\)\s*→/):roh.match(/\[(.*?)\]\s*→/);
      const text=roh.replace(hText,'').trim().replace(/\s*\[.*?\]\s*→.*$/,'').replace(/\s*→\s*Abschnitt\s*\d+\s*$/,'').trim();
      auswahl[von]={ziel:ziel,text:text,zeit:Date.now(),
        wirkungen:klammer?klammer[1].split(';').map(s=>s.trim()).filter(Boolean):[]};
      speichern();markieren();zeigen();document.dispatchEvent(new Event('ob-stand'));
    });
  });
  const wurfSchluessel='open-or-burn-wurf-band'+band;
  const wurfAendern=f=>{const w=wuerfeLaden(band);f(w);
    localStorage.setItem(wurfSchluessel,JSON.stringify(w));zeigen();
    document.dispatchEvent(new Event('ob-stand'));};
  window.OB={
    alarmVor:nr=>alarmLauf(auswahl,wuerfeLaden(band),band,nr),
    wurfLesen:(nr,i)=>wuerfeLaden(band)[nr+'#'+i],
    wurfSpeichern:(nr,i,g)=>wurfAendern(w=>{w[nr+'#'+i]=g;}),
    wurfLoeschen:(nr,i)=>wurfAendern(w=>{delete w[nr+'#'+i];})
  };
  markieren();zeigen();
  if(location.hash==='#zustandsblatt'){blatt.open=true;}
})();

// Missionsziele abhaken (KONZEPT-MISSIONSZIELE-ABHAKEN.md, Rinaldo 2026-12-29):
// Jedes Ziel Kästchen+Punkte, je Seite getrennt, Classified verdeckt wählen
// und erst am Ende aufdecken, Abschluss-Knopf zählt für Kampagne (max. 11 je
// Mission, 55 je Band) und trägt in deinen Spielstand ein. Solo: Gegenseite
// leer = nicht gespielt. Speicher wie Gelesen, Export/Import mit Zustandsblatt.
(function(){
  const bloecke=[...document.querySelectorAll('.mz')];
  if(!bloecke.length)return;
  const band=bloecke[0].dataset.band;
  const schluessel='open-or-burn-ziele-band'+band;
  function laden(){try{return JSON.parse(localStorage.getItem(schluessel)||'{}')||{};}catch(e){return {};}}
  let stand=laden();
  const speichern=()=>localStorage.setItem(schluessel,JSON.stringify(stand));
  const seiten=[...bloecke[0].querySelectorAll('.mz-seite')].map(el=>
    ({id:el.dataset.seite,name:el.dataset.name}));
  function zustand(mission,seite){
    stand[mission]=stand[mission]||{};
    stand[mission][seite]=stand[mission][seite]||
      {haken:[],classifiedWahl:'',classifiedAufgedeckt:false,classifiedErfuellt:false,abgeschlossen:false,punkte:0};
    return stand[mission][seite];
  }
  function punkteVon(block,seiteEl,st){
    let primaer=0,sekundaer=0;
    seiteEl.querySelectorAll('.mz-haken').forEach(k=>{
      if(!st.haken.includes(k.dataset.id))return;
      if(k.dataset.gruppe==='primaer')primaer+=parseInt(k.dataset.punkte,10);
      else sekundaer+=parseInt(k.dataset.punkte,10);
    });
    return Math.min(6,primaer)+Math.min(4,sekundaer)+(st.classifiedErfuellt?1:0);
  }
  function gespielt(st){return st.haken.length||st.classifiedWahl||st.abgeschlossen;}
  function kampagne(){
    return seiten.map(s=>{
      let punkte=0,fertig=0;
      for(let m=1;m<=5;m++){
        const st=stand[m]&&stand[m][s.id];
        if(st&&st.abgeschlossen){punkte+=st.punkte||0;fertig++;}
      }
      let text='Band '+band+' · '+s.name+': '+punkte+' von 55 Punkten · '
        +fertig+' von 5 Missionen abgeschlossen';
      if(fertig===5)text+=' · Wertung: '+(punkte>=44?'44–55 — stark, aber lies die Gedenkliste laut vor'
        :punkte>=28?'28–43 — erreicht, mit Preis':'unter 28 — überlebt ist auch ein Ausgang')
        +' · Ausgangsvorschlag steht in deinem Spielstand, überschreibbar';
      else if(!fertig)text+=' · noch nicht gespielt';
      return text;
    }).join('  |  ');
  }
  function blattEintrag(mission,seiteEl,st,entfernen){
    const romanBand=band==='1'?(seiteEl.dataset.seite==='shasvastii'?'1-shasvastii':'1')
      :((band==='4'||band==='5')&&seiteEl.dataset.seite==='aleph'?band+'-aleph':band);
    const mk='open-or-burn-zustand-manuell-band'+romanBand;
    let manuell={};try{manuell=JSON.parse(localStorage.getItem(mk)||'{}')||{};}catch(e){}
    const praefix='Mission '+mission+' · '+seiteEl.dataset.name+' (automatisch):';
    const zeile=praefix+' '+st.punkte+' von 11 Punkten, Classified '
      +(st.classifiedErfuellt?'erfüllt':st.classifiedWahl?'nicht erfüllt':'nicht gewählt')
      +', Mission abgeschlossen.';
    ['Zielpunkte','Missionsergebnisse'].forEach(kat=>{
      let zeilen=String(manuell[kat]||'').split('\n').filter(z=>z.trim()&&!z.startsWith(praefix));
      if(!entfernen)zeilen.push(zeile);
      if(zeilen.length)manuell[kat]=zeilen.join('\n');else delete manuell[kat];
    });
    localStorage.setItem(mk,JSON.stringify(manuell));
  }
  function zeigen(){
    bloecke.forEach(block=>{
      const mission=block.dataset.mission;
      block.querySelectorAll('.mz-seite').forEach(seiteEl=>{
        const st=zustand(mission,seiteEl.dataset.seite);
        seiteEl.querySelectorAll('.mz-haken').forEach(k=>{k.checked=st.haken.includes(k.dataset.id);});
        const punkte=punkteVon(block,seiteEl,st);
        if(st.abgeschlossen&&st.punkte!==punkte){st.punkte=punkte;speichern();blattEintrag(mission,seiteEl,st,false);}
        const cl=seiteEl.querySelector('.mz-classified');
        if(cl){
          cl.querySelectorAll('.mz-waehlen').forEach(b=>{
            const aktiv=st.classifiedWahl===b.dataset.wahl;
            b.classList.toggle('aktiv',aktiv);
            b.textContent=(aktiv?'✓ ':'')+(b.dataset.wahl==='eigen'?'Eigenes Classified wählen':'Alternativ wählen');
          });
          const status=cl.querySelector('.mz-classified-status');
          status.textContent=!st.classifiedWahl?'Noch kein Classified gewählt.'
            :st.classifiedAufgedeckt?'Classified aufgedeckt:':'Classified gewählt ✓ — verdeckt bis zum Aufdecken.';
          const geheim=cl.querySelector('.mz-geheim');
          geheim.hidden=!st.classifiedAufgedeckt;
          geheim.textContent=st.classifiedAufgedeckt
            ?(st.classifiedWahl==='alternativ'?cl.dataset.altText:cl.dataset.eigenText):'';
          const haken=cl.querySelector('.mz-classified-haken');
          haken.disabled=!st.classifiedAufgedeckt;
          haken.checked=!!st.classifiedErfuellt;
          cl.querySelector('.mz-aufdecken').disabled=!st.classifiedWahl||st.classifiedAufgedeckt;
        }
        seiteEl.querySelector('.mz-stand').textContent=gespielt(st)
          ?seiteEl.dataset.name+': '+punkte+' von 11 Punkten'
            +(st.abgeschlossen?' · Mission abgeschlossen ✓':' · Zwischenstand, noch nicht abgeschlossen')
          :seiteEl.dataset.name+': nicht gespielt';
        seiteEl.querySelector('.mz-abschluss').textContent=
          st.abgeschlossen?'Abschluss zurücknehmen':'Mission abgeschlossen';
      });
      const k=block.querySelector('.mz-kampagne');
      if(k)k.textContent=kampagne();
    });
  }
  bloecke.forEach(block=>{
    const mission=block.dataset.mission;
    block.querySelectorAll('.mz-seite').forEach(seiteEl=>{
      const st=()=>zustand(mission,seiteEl.dataset.seite);
      seiteEl.querySelectorAll('.mz-haken').forEach(k=>{
        k.addEventListener('change',()=>{
          const s=st();
          s.haken=k.checked?[...new Set([...s.haken,k.dataset.id])]
            :s.haken.filter(id=>id!==k.dataset.id);
          s.punkte=punkteVon(block,seiteEl,s);speichern();
          if(s.abgeschlossen)blattEintrag(mission,seiteEl,s,false);
          zeigen();
        });
      });
      const cl=seiteEl.querySelector('.mz-classified');
      if(cl){
        cl.querySelectorAll('.mz-waehlen').forEach(b=>b.addEventListener('click',()=>{
          const s=st();s.classifiedWahl=b.dataset.wahl;
          s.classifiedAufgedeckt=false;s.classifiedErfuellt=false;
          s.punkte=punkteVon(block,seiteEl,s);speichern();zeigen();
        }));
        cl.querySelector('.mz-aufdecken').addEventListener('click',()=>{
          st().classifiedAufgedeckt=true;speichern();zeigen();
        });
        cl.querySelector('.mz-classified-haken').addEventListener('change',e=>{
          const s=st();s.classifiedErfuellt=e.target.checked;
          s.punkte=punkteVon(block,seiteEl,s);speichern();
          if(s.abgeschlossen)blattEintrag(mission,seiteEl,s,false);
          zeigen();
        });
      }
      seiteEl.querySelector('.mz-abschluss').addEventListener('click',()=>{
        const s=st();
        s.abgeschlossen=!s.abgeschlossen;s.zeit=Date.now();
        s.punkte=punkteVon(block,seiteEl,s);speichern();
        blattEintrag(mission,seiteEl,s,!s.abgeschlossen);zeigen();
      });
      seiteEl.querySelector('.mz-reset').addEventListener('click',()=>{
        if(!confirm('Mission '+mission+' für '+seiteEl.dataset.name+' zurücksetzen?'))return;
        const s=st();blattEintrag(mission,seiteEl,s,true);
        delete stand[mission][seiteEl.dataset.seite];speichern();zeigen();
      });
    });
    const bandReset=block.querySelector('.mz-band-reset');
    if(bandReset)bandReset.addEventListener('click',()=>{
      if(!confirm('Alle Missionsziele für Band '+band+' zurücksetzen?'))return;
      bloecke.forEach(b=>b.querySelectorAll('.mz-seite').forEach(seiteEl=>{
        const st=stand[b.dataset.mission]&&stand[b.dataset.mission][seiteEl.dataset.seite];
        if(st&&st.abgeschlossen)blattEintrag(b.dataset.mission,seiteEl,st,true);
      }));
      stand={};speichern();zeigen();
    });
  });
  zeigen();
})();

// Menüeintrag Galerie (zur Laufzeit, übersteht das Neubauen der Seiten)
(function(){
  const nav=document.querySelector('header .kopf nav');
  if(!nav||nav.querySelector('a[href="galerie.html"]'))return;
  const a=document.createElement('a');a.href='galerie.html';a.textContent='Galerie';
  if(location.pathname.endsWith('/galerie.html'))a.className='aktiv';
  nav.insertBefore(a,nav.children[1]||null);
})();
"""
# Buch-Menü (Handy), eigene Quelle
JS += (Path(__file__).resolve().parent / "menue.js").read_text(encoding="utf-8")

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
        pfad = ROOT / "tools/hoerbuch/figuren.json"
        FIGUR_JEN = leserfassung.figuren([f for f in json.loads(pfad.read_text(encoding="utf-8")) if f["nr"] <= 46])  # Band 1 kennt 46 Figuren, figuren.json hat inzwischen 72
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
 4: [("Die Stellung", "Evakuierungslinie und Liste halten, Sela hilft."),
     ("Enge Tür", "Klinik, Medikamente und ein Kind hinter der engen Tür."),
     ("Cube", "Lina und ihr Cube: Person oder Akte."),
     ("Unterschrift", "Testakte, Denis' Akte und die Zeugin sichern."),
     ("Zivilistin", "Evakuierungstor, Linas Cube an June, herausreden statt schießen.")],
 5: [("Die Lizenz", "Archivschlüssel, Lizenzakte und Zeugin Noemi sichern."),
     ("Die Garde", "Gardebanner, Ausbildungsdaten und Rekrut Elias schützen."),
     ("Der Name", "Cube-Tresor, Lizenzantrag und June schützen."),
     ("Der Preis", "Andockkonsole, Medizin für Denis, Milo retten."),
     ("Porto Azul", "Klinikkonsole, Linas Cube, June und Noa in Sicherheit.")],
}

def haupttrack(band, track=None):
    """Default-Pfad (erste Entscheidung) aus den Manuskripten, wie Hoerbuch.
    track='pano'/'aleph' liest band<N>/manuskript-<track>/ (Band 4/5)."""
    entscheidungen = {}
    for nr in range(1, 6):
        rel = f"band{band}/manuskript-{track}" if track else f"band{band}/manuskript"
        text = (ROOT / rel / f"akt{nr}.md").read_text(encoding="utf-8")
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
    """Geschätzte Hauptweg-Lesezeit je Akt, generisch aus dem Manuskript."""
    if manuskript_rel not in _LESEZEIT_CACHE:
        _LESEZEIT_CACHE[manuskript_rel] = lesezeiten(ROOT / manuskript_rel)
    eintrag = _LESEZEIT_CACHE[manuskript_rel][akt]
    return (' <span style="color:var(--text);text-transform:none;font-weight:400">· '
            + esc(lesezeit_text(eintrag)) + '</span>')

def abschnitt_titel(n, haupt):
    marke = ' <span style="color:var(--text);text-transform:none">Hauptweg</span>' if n in haupt else ""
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


ZUSTAND_PLATZHALTER = ('<div class="zustand"><p>Dein Stand wird hier aus deinen '
    'Entscheidungen aufgebaut: Lage auf einen Blick, Werte mit Maßstab, '
    'Entscheidungen je Akt. Nur in diesem Browser gespeichert.</p>'
    '<noscript><p>Ohne JavaScript bleibt das Blatt leer; die Wirkungen stehen '
    'in den eckigen Klammern bei jeder Entscheidung.</p></noscript></div>')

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
                    + (' <strong>Hauptweg · Auto weiter</strong>' if i == 0 else '')
                    + f' → Abschnitt {z}</li>'
                    for i, (z, l) in enumerate(entscheidungen))
                wirkung = ('<details class="klapp"><summary>Was deine Wahl verändert</summary>'
                           '<div class="klapp-inhalt"><p>Dein Spielstand trägt das selbst ein.</p><ul>' + zeilen + '</ul></div></details>')
            treffer = figuren_treffer(body); akt_figuren.append(treffer)
            inhalt = figure(img, caps.get(n, f"Abschnitt {n}")) + chips_feld(treffer, "Figuren in diesem Abschnitt") + md_html("\n".join(rest)) + wahl + wirkung
            abschnitte.append(details(abschnitt_titel(n, haupt), inhalt, id_=f"abschnitt-{n}"))
        akte.append(details(esc(titel) + lesezeit_span('band1/manuskript', nr), spotify_embed(nr) + figuren_akt(akt_figuren) + md_html(vorspann_ohne_rueckblick(teile[0])) + "".join(abschnitte) + pseudo_mission(1, nr), offen=(nr == 1)))
    # ZB-01: ein Blatt, ein Stand — app.js baut das Zustandsblatt aus den
    # Entscheidungen (KONZEPT-ZUSTANDSBLATT-VERBESSERUNG.md), kein Druckblatt.
    zustand = ZUSTAND_PLATZHALTER
    erst = erst_register_links(md_html((ROOT / "band1/ERSTVORKOMMEN-REGISTER.md").read_text(encoding="utf-8")))
    inhalt = (figure(bild(ROOT/"bilder/titel/titel-roman.webp","titel-roman.webp",1000),"Titelbild Roman · Mara Voss und Sshae im Regen von Porto Azul.")+'<p><button id="weiterlesen" type="button" hidden>Weiterlesen, wo du warst</button></p>'
              '<div class="lesespalte">' + "".join(akte) +
              details("Dein Spielstand", zustand, id_="zustandsblatt") +
              details("Begriffe nachschlagen", erst) + "</div>" + FIGUR_SCRIPT.replace("__FIGUREN__", json.dumps(figuren_daten(), ensure_ascii=False)))
    return seite("Der warme Container", kopftext("In der Hafenstadt Porto Azul stößt Leutnantin Mara Voss auf einen warmen "
                 "Container und muss entscheiden, wen sie schützt."), inhalt, "roman.html", reihe="Band 1 · PanO")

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
        for name in [n for n in list(abschnitte) if n.startswith("Briefing")]:
            innen += details(esc(name), md_html(abschnitte.pop(name)))
        for ziel, quellen in zuordnung:
            inhalt = ""
            for q in quellen:
                for name in list(abschnitte):
                    if name == q or name.startswith("Auto-Player"):
                        if ziel == "Scenario Special Rules" or name == q:
                            if name == "Ziele und Zielpunkte":
                                inhalt += ziele_html(1, nr, abschnitte.pop(name))
                            else:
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
    return seite("Missionsbuch", "Fünf Missionen, PanOceania gegen Shasvastii, mit "
                 "Briefing beider Seiten und Auto-Player. Classified-Punkte zählen mit, Maximum 55.",
                 "".join(bloecke), "missionen.html")

def figuren_baende(teile):
    """Nummer -> Bände, in denen die Figur vorkommt: Manuskripte, Missionsbücher,
    Spiellisten (slot-zuordnung.json) und die Figurenlisten von Band 4/5."""
    titel = {"Dr.", "Hauptmann", "Oberst", "Generalin", "Pater", "Frau", "Die", "der", "O-12-Botschafterin"}
    namen = {int(teile[i]): teile[i + 1].strip() for i in range(1, len(teile), 3)}

    def kern(n):
        n = re.sub(r"[„(].*?[“)]", "", n.split(",")[0])
        return [w for w in n.split() if w not in titel]

    haeufig = collections.Counter(w for n in namen.values() for w in set(kern(n)))
    texte = {}
    for b in range(1, 6):
        buch = "missionsbuch" if b == 1 else f"missionsbuch-band{b}"
        dateien = list(ROOT.glob(f"band{b}/**/akt*.md")) + list(ROOT.glob(f"{buch}/**/*.md"))
        if b == 1:
            dateien += ROOT.glob("band1-shasvastii/**/akt*.md")
        texte[b] = "\n".join(p.read_text(encoding="utf-8") for p in dateien)
    ergebnis = {}
    for nr, n in namen.items():
        k = kern(n)
        muster = [" ".join(k)] + [w for w in k if haeufig[w] == 1 and len(w) > 2]
        ergebnis[nr] = {b for b, t in texte.items()
                        if any(re.search(rf"(?<![\w-]){re.escape(m)}(?![\w-])", t) for m in muster)}
    for s in json.loads((ROOT / "charakter-sheets/slot-zuordnung.json").read_text(encoding="utf-8")):
        for m in s["mitglieder"]:
            ergebnis.setdefault(m["nr"], set()).add(s["band"])
    for b in (4, 5):
        liste = (ROOT / f"band{b}/FIGUREN.md").read_text(encoding="utf-8")
        liste = re.search(r"^## Liste im Charakterbuch\n(.*?)(?=^## |\Z)", liste, re.M | re.S).group(1)
        for nr in re.findall(r"^- (\d+)\.", liste, re.M):
            ergebnis.setdefault(int(nr), set()).add(b)
    for i in range(1, len(teile), 3):
        nr = int(teile[i])
        if not ergebnis.get(nr):
            ergebnis[nr] = {int(x) for x in re.findall(r"Band ([1-5])", teile[i + 2])} or {1}
    return ergebnis

def baue_charaktere(caps):
    text = leserfassung.lese((ROOT / "charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8"))
    teile = re.split(r"^## (\d+)\. (.+)$", text, flags=re.M)
    namen = [{"nr": int(teile[i]), "name": teile[i + 1].strip()}
             for i in range(1, len(teile), 3)]
    figuren, fraktionen = [], set()
    baende = figuren_baende(teile)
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
        for zeile in body.split("### Spielkarte (A5)")[0].splitlines():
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
        # Spielkarte oben sichtbar, nicht unten versteckt
        if "### Spielkarte (A5)" in body:
            from spielkarte import felder as sk_felder, spielen_html
            slug = name.lower().replace(" ", "-")
            if (ROOT / f"charakterbuch/karten/{slug}.md").exists():
                innen += details("Spielen — Spielkarte",
                    f'<div class="spielkarte"><p><a href="spielkarte-{slug}.html"><img loading="lazy" '
                    f'style="width:100%;max-width:560px;border-radius:.5em" src="assets/img/spielkarten/karte-{slug}.webp" '
                    f'alt="Spielkarte {esc(name)}, Karte 1 von 3"></a></p>'
                    f'<p><a href="spielkarte-{slug}.html">Alle Karten ansehen</a> · '
                    f'<a href="pdf/{name.replace(" ", "-")}-Spielkarten-A5.pdf" download>PDF herunterladen</a></p></div>')
            else:
                innen += details("Spielen — Spielkarte", spielen_html(sk_felder(body), name))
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
            f'<div data-figur="{suchtext}" data-fraktion="{esc(fraktion)}" '
            f'data-baende="{" ".join(map(str, sorted(baende[nr])))}">'
            + details(f"{nr}. {esc(name)}", innen, farbe=farbe,
                      id_=f"figur-{nr}") + "</div>")
    optionen = "".join(f'<option>{esc(f)}</option>' for f in sorted(fraktionen))
    knoepfe = "".join(
        f'<button type="button" data-band="{w}" aria-pressed="{str(not w).lower()}">{t}</button>'
        for w, t in [("", "Alle")] + [(str(b), f"Band {b}") for b in range(1, 6)])
    kopf = (f'<div class="bandfilter" role="group" aria-label="Band">{knoepfe}</div>'
            f'<div class="filter"><input type="search" id="suche" placeholder="Name oder Rolle suchen">'
            f'<select id="fraktion"><option value="">Alle Fraktionen</option>{optionen}</select>'
            f'<span id="treffer"></span></div>')
    grafiken = ""
    for datei, titel in [("befehlskette.svg", "Befehlsketten"), ("politik.svg", "Politisches System")]:
        shutil.copy(ROOT / "charakterbuch/svg" / datei, OUT / "assets" / datei)
        grafiken += details(titel, f'<figure><img loading="lazy" src="assets/{datei}" '
                            f'alt="{titel}"><figcaption>{titel} — Grafik aus dem Charakterbuch.</figcaption></figure>')
    return seite("Charakterbuch", f"{len(figuren)} Charaktere mit Werdegang, Hierarchie und Freizeit. Drei Bilder je Figur.",
                 figure(bild(ROOT/"bilder/titel/titel-charakterbuch.webp","titel-charakterbuch.webp",1000),"Titelbild Charakterbuch · Mara, Sshae, Ithil und Vorn.") + kopf + "".join(figuren) + grafiken, "charaktere.html")

def baue_startseite():
    """Startseite aus STARTSEITE.md (veröffentlichte Fassung gilt)."""
    text = (ROOT / "STARTSEITE.md").read_text(encoding="utf-8")
    def block(name):
        m = re.search(rf"<!-- {name} -->\n(.*?)\n<!-- /{name} -->", text, re.S)
        assert m, f"STARTSEITE.md: Block {name} fehlt"
        return m.group(1)
    nav = "".join(
        f'<a href="{d}"{" class=aktiv" if d == "index.html" else ""}>{n}</a>'
        for d, n in [("index.html", "Start"), ("roman.html", "1 Roman"),
                     ("missionen.html", "1 Missionen"), ("roman2.html", "2 Roman"),
                     ("missionen2.html", "2 Missionen"), ("roman3.html", "3 Roman"),
                     ("missionen3.html", "3 Missionen"), ("roman4.html", "4 PanO"),
                     ("roman4-aleph.html", "4 ALEPH"), ("missionen4.html", "4 Missionen"),
                     ("roman5.html", "5 PanO"), ("roman5-aleph.html", "5 ALEPH"),
                     ("missionen5.html", "5 Missionen"), ("charaktere.html", "Charaktere"),
                     ("charaktere4.html", "4 Charaktere"), ("charaktere5.html", "5 Charaktere"),
                     ("zeitlinie.html", "Zeitlinie"), ("hoerbuch.html", "1 Hörbuch"), ("hoerbuch2.html", "2 Hörbuch"), ("hoerbuch3.html", "3 Hörbuch"), ("hoerbuch-shasvastii.html", "Shas Hörbuch"), ("hoerbuch4.html", "4 Hörbuch"), ("hoerbuch4-aleph.html", "4 ALEPH Hörbuch"), ("hoerbuch5.html", "5 Hörbuch"), ("hoerbuch5-aleph.html", "5 ALEPH Hörbuch")])
    return f"""<!DOCTYPE html>
<html lang="de" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{block("TITEL")}</title>
<link rel="stylesheet" href="assets/style.css?v=20261231a">
<style>
{block("STIL")}
</style>
</head>
<body>
<header>
<div class="kopf"><a class="marke" href="index.html">Open or Burn</a>
<nav>{nav}</nav>
<button id="thema" type="button" aria-label="Hell oder dunkel umschalten">Hell/Dunkel</button></div>
</header>
<main>
{block("INHALT")}
</main>
<footer>
<p>Gratis, inoffizieller Fan-Artikel. Eigener Text, eigene Figuren, eigene Bilder.
Keine offiziellen Logos, Artworks oder Regeltexte. Nicht von Corvus Belli herausgegeben oder geprüft.</p>
</footer>
<script src="assets/app.js?v=20261231a"></script>
</body>
</html>
"""

def main():
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    IMG.mkdir(parents=True, exist_ok=True)
    roman_caps, mission_caps, figur_caps = unterschriften()
    (OUT / "assets/style.css").write_text(CSS, encoding="utf-8")
    (OUT / "assets/app.js").write_text(JS + WURF_JS, encoding="utf-8")
    (OUT / "index.html").write_text(baue_startseite(), encoding="utf-8")
    (OUT / "roman.html").write_text(baue_roman(roman_caps), encoding="utf-8")
    (OUT / "missionen.html").write_text(baue_missionen(mission_caps), encoding="utf-8")
    (OUT / "charaktere.html").write_text(baue_charaktere(figur_caps), encoding="utf-8")
    print("HTML gebaut:", OUT)

if __name__ == "__main__":
    main()
