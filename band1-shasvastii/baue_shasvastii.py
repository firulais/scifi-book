#!/usr/bin/env python3
"""Baut den Shasvastii-Track von Band 1 (HTML + PDF), analog roman.html.

Erzeugt/aktualisiert (alles idempotent, nichts wird hochgeladen):
- docs/roman-shasvastii.html
    Akte aufklappbar, Spotify-Playlists Band 1 (IDs aus roman.html gelesen),
    Figuren zu diesem Akt nur Sshae/Vorn/Ithil/Othae (Chips figur-06..09),
    Hauptweg-Markierung (Default-Pfad, 100 Abschnitte),
    Pseudo-Mission nach jedem Akt mit Link missionen.html#mission-N,
    Track-Auswahl mit Link auf roman.html (PanO-Track) plus Spoiler-Warnung.
- docs/assets/img/shasvastii-abschnitt-NNN.webp (max. 800 px breit)
  und titel-shasvastii.webp (Titelbild, ebenfalls max. 800 px breit).
  Fehlende Abschnittsbilder brechen den Bau nicht ab: HTML/PDF zeigen dann
  Unterschrift plus Vermerk "Stimmungsbild folgt", der Bau meldet die Nummern.
  Nach Fertigstellung der Bilder einfach erneut laufen lassen.
- docs/pdf/Open-or-Burn-Shasvastii.pdf
    US Letter, zweispaltig, Fließtext 11 pt, nur bunte Schrift/Linien
    (Shasvastii-Grün), Bild + Unterschrift je Abschnitt.
    Unterschriften aus den Registern BILDER-AKT*.md (Bildunterschrift-Spalte),
    sonst erster Satz des Abschnitts.
- docs/assets/app.js (+ tools/baue_html.py als JS-Quelle synchron):
    Gelesen-Marker eigener Speicher, Dateiname roman-shasvastii.html
    -> Speicher-Schlüssel band1-shasvastii (getrennt vom PanO-Track band1).
- docs/index.html: Shasvastii-Karte im Band-1-Block (Online/PDF).
- band1-shasvastii/hoerbuch/: Manuskript-Kopie akt1..5.md + README
    (zwei Hauptwege, lokaler Build, Piper Thorsten, 32 kbit/s).
- charakterbuch/CHARAKTERBUCH.md: Eintrag "Roman: Shasvastii-Track" bei
    Sshae/Vorn/Ithil/Othae, falls noch nicht vorhanden.
- band1-shasvastii/UPLOAD-LISTE.md: Bündel mit höchstens 40 Dateien.

Aufruf: band1/tools/.venv/bin/python band1-shasvastii/baue_shasvastii.py
"""
import html
import json
import re
import shutil
from pathlib import Path

from PIL import Image

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
from lesezeit import lesezeiten, lesezeit_text
from baue_html import erst_register_links, ZUSTAND_PLATZHALTER

ROOT = Path(__file__).resolve().parent.parent
HIER = ROOT / "band1-shasvastii"
DOCS = ROOT / "docs"
IMG_OUT = DOCS / "assets" / "img"
BILDER = ROOT / "bilder" / "abschnitte-band1-shasvastii"
GRUEN = "#2E6B3E"  # Shasvastii-Grün wie in tools/baue_drei_buecher.py (SHAS)

MISSIONEN = [
    ("Der warme Container", "Container öffnen, Silk sichern und Yara und Noa herausholen."),
    ("Die Klinik ohne Namen", "Das Ledger der Klinik holen, bevor es jemand anderes tut."),
    ("Wegwerfagenten", "Den Hafen schützen und beweisen, wer die Sabotage bezahlt."),
    ("Samen", "Den Namen über den toten Briefkasten sichern oder löschen."),
    ("Was rettet und tötet", "Die Silk-Charge retten und den Datenkern stoppen."),
]
FIGUREN_NR = (6, 7, 8, 9)  # Sshae, Vorn, Ithil, Othae


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import wurf  # noqa: E402


def esc(s):
    return html.escape(s, quote=True)


def inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def md_html(text):
    """Kleiner Markdown-Renderer wie tools/baue_html.py (Absätze, Listen, Tabellen)."""
    out, lines, i = [], text.splitlines(), 0
    while i < len(lines):
        line = lines[i].rstrip()
        if line.startswith("```wurf"):
            block = []
            i += 1
            while i < len(lines) and lines[i].strip() != "```":
                block.append(lines[i])
                i += 1
            out.append(wurf.als_html(wurf.lies("\n".join(block)), shas=True))
            i += 1
            continue
        if not line.strip() or line.strip() == "---":
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            lvl = min(len(m.group(1)) + 1, 5)
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            i += 1
            continue
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            head = [c.strip() for c in line.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            th = "".join(f"<th>{inline(c)}</th>" for c in head)
            tr = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f'<div class="tabelle"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')
            continue
        if re.match(r"^\s*[-*]\s+", line) or re.match(r"^\s*\d+\.\s+", line):
            ordered = bool(re.match(r"^\s*\d+\.\s+", line))
            items = []
            while i < len(lines) and (re.match(r"^\s*[-*]\s+", lines[i]) or re.match(r"^\s*\d+\.\s+", lines[i])):
                items.append(re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", lines[i]))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        if re.match(r"^!\[", line):
            i += 1
            continue
        para = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|\||\s*[-*]\s|\s*\d+\.\s|!\[|---$)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


# ---------------------------------------------------------------- Manuskript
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

def lese_manuskript():
    """{akt: (akt_titel, {abschnitt: body})} plus Entscheidungen je Abschnitt."""
    akte, entscheidungen = {}, {}
    for akt in range(1, 6):
        text = (HIER / "manuskript" / f"akt{akt}.md").read_text(encoding="utf-8")
        titel_akt = akt_titel(akt, text.splitlines()[0])
        teile = re.split(r"^## (\d+)\s*$", text, flags=re.M)
        abschnitte = {}
        for i in range(1, len(teile), 2):
            n, body = int(teile[i]), teile[i + 1]
            abschnitte[n] = body
            ziele = []
            for zeile in body.splitlines():
                mm = re.match(r"^\*\*(?:\[(\d+)\]|\[Weiter → (\d+)\])\*\*\s*(.*?)(?:\s*→\s*(\d+))?$", zeile.strip())
                if mm:
                    ziele.append((int(mm.group(4) or mm.group(2)), mm.group(3) or "Weiter"))
            entscheidungen[n] = ziele
        akte[akt] = (titel_akt, abschnitte)
    return akte, entscheidungen


def haupttrack(entscheidungen):
    """Default-Pfad (erste Entscheidung je Abschnitt), wie Hörbuch/PanO-Track."""
    pfad, n = [], 1
    while n in entscheidungen and n not in pfad:
        pfad.append(n)
        if not entscheidungen[n]:
            break
        n = entscheidungen[n][0][0]
    return pfad


def erster_satz(body, limit=180):
    text = re.sub(r"^\*\*\[.*$", "", body, flags=re.M)
    text = re.sub(r"[*`#]", "", text)
    text = re.sub(r"\s+", " ", text).strip().strip("„“\"")
    s = text
    for _ in range(3):
        m = re.match(r"(.{8,}?[.!?])(\s|$)", s)
        if not m:
            break
        if len(m.group(1)) >= 45:
            s = m.group(1)
            break
        s = s[m.end():].strip(" „“\"")
    if len(s) > limit:
        s = s[:limit].rsplit(" ", 1)[0].rstrip(",;:") + " …"
    return s


def unterschriften(akte):
    """Bildunterschrift je Abschnitt: Register-Spalte Bildunterschrift, sonst erster Satz.

    Nur echte Unterschrift-Spalten zählen (Akt 1/2); Motiv-/Prompt-Spalten
    (Akt 3/4/5) sind Produktionsnotizen und keine Unterschriften.
    """
    caps = {}
    register = sorted(HIER.glob("BILDER-AKT*.md")) + sorted(BILDER.glob("BILDER-AKT*.md"))
    for pfad in register:
        spalte = None
        for zeile in pfad.read_text(encoding="utf-8").splitlines():
            if not zeile.startswith("|"):
                continue
            zellen = [c.strip() for c in zeile.strip().strip("|").split("|")]
            if zellen and zellen[0] == "Abschnitt":
                spalte = next((i for i, c in enumerate(zellen) if c.startswith("Bildunterschrift")), None)
                continue
            if spalte is None or not zellen or not zellen[0].isdigit():
                continue
            if spalte < len(zellen) and zellen[spalte]:
                caps[int(zellen[0])] = zellen[spalte]
    aus_register = len(caps)
    for _akt, (_titel, abschnitte) in akte.items():
        for n, body in abschnitte.items():
            if n not in caps:
                caps[n] = erster_satz(body)
    return caps, aus_register


# ---------------------------------------------------------------- Bilder
def bild_kopieren(src, zielname, max_breite=800):
    """Verkleinertes WebP (max. 800 px breit) nach docs/assets/img, rel. Pfad zurück."""
    ziel = IMG_OUT / zielname
    ziel.parent.mkdir(parents=True, exist_ok=True)
    if ziel.exists():
        return f"assets/img/{zielname}"
    if not src.exists():
        raise FileNotFoundError(f"Bild fehlt: {src} und {ziel}")
    if True:
        with Image.open(src) as im:
            im = im.convert("RGB")
            if im.width > max_breite:
                im = im.resize((max_breite, round(im.height * max_breite / im.width)), Image.LANCZOS)
            im.save(ziel, "WEBP", quality=75)
    return f"assets/img/{zielname}"


def bilder_bereitstellen():
    """{abschnitt: rel. Pfad oder None}, Liste fehlender Nummern, Titel-Pfad."""
    pfade, fehlend = {}, []
    for n in range(1, 281):
        src = BILDER / f"abschnitt-{n:03d}.webp"
        if src.exists() or (IMG_OUT / f"shasvastii-abschnitt-{n:03d}.webp").exists():
            pfade[n] = bild_kopieren(src, f"shasvastii-abschnitt-{n:03d}.webp", 800)
        else:
            pfade[n] = None
            fehlend.append(n)
    titel = bild_kopieren(ROOT / "bilder" / "titel" / "titel-shasvastii.webp",
                          "titel-shasvastii.webp", 800)
    return pfade, fehlend, titel


# ---------------------------------------------------------------- HTML
def details(titel, inhalt, offen=False, id_=""):
    idattr = f' id="{id_}"' if id_ else ""
    return (f'<details class="klapp "{idattr}{" open" if offen else ""}>'
            f"<summary>{titel}</summary><div class=\"klapp-inhalt\">{inhalt}</div></details>")


def figure(pfad, unterschrift):
    return (f'<figure><img loading="lazy" src="{pfad}" alt="{esc(unterschrift)}">'
            f"<figcaption>{esc(unterschrift)}</figcaption></figure>")


def figuren_daten():
    pfad = ROOT / "tools" / "hoerbuch" / "figuren.json"
    from leserfassung import figuren
    alle = figuren(json.loads(pfad.read_text(encoding="utf-8")))
    return [f for f in alle if f["nr"] in FIGUREN_NR]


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
function zeigeFigurRoman(nr, knopf){
  const f = FIGUREN.find(x => x.nr === nr);
  if(!f) return;
  const ziel = knopf.closest('.klapp-inhalt').querySelector('.figurkarte');
  const bilder = f.bilder.map((b,i) =>
    '<figure><img loading="lazy" src="' + b + '" alt="' + f.name + '"><figcaption>'
    + ['Referenz','Stimmung','Freizeit'][i] + '</figcaption></figure>').join('');
  const teile = Object.entries(f.abschnitte).map(([k,v]) =>
    '<details class="klapp"><summary>' + k + '</summary><div class="klapp-inhalt"><p>'
    + v + '</p></div></details>').join('');
  ziel.innerHTML = '<h3>' + f.name + '</h3><p><strong>' + f.rolle + '</strong></p>'
    + '<div class="drei-bilder-roman">' + bilder + '</div>' + teile
    + '<p><a href="charaktere.html">Ganze Figur auf der Charaktere-Seite</a></p>';
}
</script>
"""


def spotify_ids():
    """Playlist-IDs Band 1 aus der gebauten roman.html, in Akt-Reihenfolge."""
    roman = (DOCS / "roman.html").read_text(encoding="utf-8")
    ids = re.findall(r"open\.spotify\.com/embed/playlist/([A-Za-z0-9]+)", roman)
    assert len(ids) == 5, f"Spotify-IDs in roman.html: {len(ids)} statt 5"
    return ids


def spotify_embed(akt, pid):
    return ('<details class="klapp"><summary>Musik zu Akt ' + str(akt) + ' (Spotify)</summary>'
            '<div class="klapp-inhalt"><iframe style="border-radius:12px" '
            f'src="https://open.spotify.com/embed/playlist/{pid}?utm_source=generator&theme=0" '
            'width="100%" height="352" frameborder="0" loading="lazy" '
            'allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"></iframe>'
            '<p>Ohne Spotify-Login etwa 30 Sekunden Vorschau je Song, eingeloggt ganz.</p>'
            '</div></details>')


def pseudo_mission(akt):
    titel, ziel = MISSIONEN[akt - 1]
    weiter = (f"Danach hier mit Akt {akt + 1} weiterlesen." if akt < 5
              else "Danach den Ausgang eintragen, er geht in den Folgeband.")
    inhalt = (f"<p>Jetzt wird gespielt, was Akt {akt} erzählt hat — aus Sicht der Zelle. "
              f"Ziel: {esc(ziel)}</p>"
              f'<p><a href="missionen.html#mission-{akt}" style="display:inline-block;padding:.6rem 1rem;'
              f'border:1px solid var(--akzent);border-radius:.5rem;color:var(--akzent);'
              f'font-weight:800;text-decoration:none">Mission {akt} — {esc(titel)} spielen →</a></p>'
              "<p>150 Punkte für die Geschichte, 300 Punkte für das volle Spiel. "
              f"Ausgang und Zustand eintragen. {weiter}</p>")
    return details(f"Mission {akt} — {titel} spielen", inhalt, id_=f"mission-{akt}-spielen")


def baue_html(akte, entscheidungen, haupt, caps, bildpfade, titelbild):
    figuren = figuren_daten()
    assert [f["nr"] for f in figuren] == list(FIGUREN_NR), [f["nr"] for f in figuren]
    ids = spotify_ids()
    akt_html = []
    vorspaenne = {}
    for nr in range(1, 6):
        t = (HIER / "manuskript" / f"akt{nr}.md").read_text(encoding="utf-8")
        t = re.split(r"(?m)^## \d+\s*$", t)[0]
        vorspaenne[nr] = "\n".join(t.splitlines()[1:]).strip()
    for akt in range(1, 6):
        akt_titel, abschnitte = akte[akt]
        teile = []
        for n in sorted(abschnitte):
            body = abschnitte[n]
            rest = [z for z in body.splitlines()
                    if not re.match(r"^\*\*(?:\[\d+\]|\[Weiter → \d+\])\*\*", z.strip())]
            wahl, wirkung = "", ""
            if entscheidungen[n]:
                wahl = '<ul class="entscheidungen">' + "".join(
                    f'<li><a href="#abschnitt-{z}" data-abschnitt="abschnitt-{z}">{inline(l)} → Abschnitt {z}</a></li>'
                    for z, l in entscheidungen[n]) + "</ul>"
                zeilen = "".join(
                    f"<li>{inline(l)}"
                    + (" <strong>Hauptweg · Auto weiter</strong>" if i == 0 else "")
                    + f" → Abschnitt {z}</li>"
                    for i, (z, l) in enumerate(entscheidungen[n]))
                wirkung = ('<details class="klapp"><summary>Was deine Wahl verändert</summary>'
                           '<div class="klapp-inhalt"><p>Dein Spielstand trägt das selbst ein.</p><ul>' + zeilen + "</ul></div></details>")
            cap = f"Abschnitt {n} · {caps[n]}"
            if bildpfade[n]:
                bild_html = figure(bildpfade[n], cap)
            else:
                bild_html = (f"<figure><figcaption>{esc(cap)} "
                             f"(Stimmungsbild zu Abschnitt {n} folgt.)</figcaption></figure>")
            treffer = [f for f in figuren
                       if f["name"].split(",")[0] in body or (f["nr"] == 9 and "Othae" in body)]
            marke = ' <span style="color:var(--text);text-transform:none">Hauptweg</span>' if n in haupt else ""
            inhalt = bild_html + chips_feld(treffer, "Figuren in diesem Abschnitt") \
                + md_html("\n".join(rest)) + wahl + wirkung
            teile.append(details(f"Abschnitt {n}{marke}", inhalt, id_=f"abschnitt-{n}"))
        akt_html.append(details(
            esc(akt_titel) + ' <span style="color:var(--text);text-transform:none;font-weight:400">· '
            + esc(lesezeit_text(lesezeiten(HIER / 'manuskript')[akt])) + '</span>',
            spotify_embed(akt, ids[akt - 1])
            + chips_feld(figuren, f"Figuren zu diesem Akt ({len(figuren)})")
            + md_html(vorspaenne[akt]) + "".join(teile) + pseudo_mission(akt),
            offen=(akt == 1)))

    zustand = ZUSTAND_PLATZHALTER  # ZB-01, app.js baut das Blatt
    erst = erst_register_links(md_html((HIER / "ERSTVORKOMMEN-REGISTER.md").read_text(encoding="utf-8")))

    auswahl = ('<div class="gelesen-fortschritt"><p><strong>Track-Auswahl:</strong> '
               'Du liest den <strong>Shasvastii-Track</strong> — dieselbe Nacht in Porto Azul, '
               'aus Sicht der Zelle: Sshae, Vorn, Ithil und Othae. '
               '<a href="roman.html">Zum PanO-Track wechseln (Roman mit Mara Voss)</a>. '
               '<strong>Spoiler-Warnung:</strong> Die andere Seite verrät, was diese Seite '
               'noch nicht weiß — wer beide Tracks lesen will, liest erst einen zu Ende '
               'und spielt die Missionen dazwischen.</p></div>')

    inhalt = (figure(titelbild, "Titelbild Shasvastii-Track · Die Zelle im Regen von Porto Azul, "
                                 "der warme Container von der anderen Seite.")
              + auswahl
              + '<p><button id="weiterlesen" type="button" hidden>Weiterlesen, wo du warst</button></p>'
              + '<div class="lesespalte">' + "".join(akt_html)
              + details("Dein Spielstand", zustand, id_="zustandsblatt")
              + details("Begriffe nachschlagen", erst) + "</div>"
              + FIGUR_SCRIPT.replace("__FIGUREN__", json.dumps(figuren, ensure_ascii=False)))

    nav = "".join(
        f'<a href="{d}"{" class=aktiv" if d == "roman-shasvastii.html" else ""}>{n}</a>'
        for d, n in [("index.html", "Start"), ("roman.html", "1 Roman"),
                     ("roman-shasvastii.html", "1 Shasvastii"),
                     ("missionen.html", "1 Missionen"), ("roman2.html", "2 Roman"),
                     ("missionen2.html", "2 Missionen"), ("roman3.html", "3 Roman"),
                     ("missionen3.html", "3 Missionen"), ("roman4.html", "4 PanO"),
                     ("roman4-aleph.html", "4 ALEPH"), ("missionen4.html", "4 Missionen"),
                     ("roman5.html", "5 PanO"), ("roman5-aleph.html", "5 ALEPH"),
                     ("missionen5.html", "5 Missionen"), ("charaktere.html", "Charaktere"),
                     ("charaktere4.html", "4 Charaktere"), ("charaktere5.html", "5 Charaktere"),
                     ("zeitlinie.html", "Zeitlinie"), ("hoerbuch.html", "1 Hörbuch"), ("hoerbuch2.html", "2 Hörbuch"), ("hoerbuch3.html", "3 Hörbuch"), ("hoerbuch-shasvastii.html", "Shas Hörbuch"), ("hoerbuch4.html", "4 Hörbuch"), ("hoerbuch4-aleph.html", "4 ALEPH Hörbuch"), ("hoerbuch5.html", "5 Hörbuch"), ("hoerbuch5-aleph.html", "5 ALEPH Hörbuch")])
    import baue_html
    kopf = "".join(f'<p class="untertitel">{a}</p>' for a in baue_html.kopftext(
        "Dieselbe Nacht in Porto Azul, erzählt aus Sicht von Sshae und ihrer kleinen Gruppe der Shasvastii, "
        "eines außerirdischen Volkes.", shas=True).split("\n\n"))
    seite = f"""<!DOCTYPE html>
<html lang="de" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Roman Shasvastii-Track — Open or Burn</title>
<link rel="stylesheet" href="assets/style.css?v=20270101a">
</head>
<body>
<header>
<div class="kopf"><a class="marke" href="index.html">Open or Burn</a>
<nav>{nav}</nav>
<button id="thema" type="button" aria-label="Hell oder dunkel umschalten">Hell/Dunkel</button></div>
</header>
<main>
<p class="reihe">Band 1 · Shasvastii</p>
<h1>Der warme Container</h1>
{kopf}
{inhalt}
</main>
<footer>
<p>Gratis, inoffizieller Fan-Artikel. Eigener Text, eigene Figuren, eigene Bilder.
Keine offiziellen Logos, Artworks oder Regeltexte. Nicht von Corvus Belli herausgegeben oder geprüft.</p>
</footer>
<script src="assets/app.js?v=20270101a"></script>
</body>
</html>
"""
    ziel = DOCS / "roman-shasvastii.html"
    ziel.write_text(seite, encoding="utf-8")
    return ziel


# ---------------------------------------------------------------- app.js
APPJS_ALT = """  const m=datei.match(/^roman([0-9])?\\.html$/);
  const abschnitte=[...document.querySelectorAll('details[id^="abschnitt-"]')];
  if(!m||!abschnitte.length)return;
  const band=m[1]?parseInt(m[1],10):1;"""
APPJS_NEU = """  const m=datei.match(/^roman([0-9])?\\.html$/);
  const abschnitte=[...document.querySelectorAll('details[id^="abschnitt-"]')];
  if((!m&&datei!=='roman-shasvastii.html')||!abschnitte.length)return;
  // Shasvastii-Track: eigener Gelesen-Speicher (roman-shasvastii -> band1-shasvastii),
  // getrennt vom PanO-Track (band1).
  const band=datei==='roman-shasvastii.html'?'1-shasvastii':(m[1]?parseInt(m[1],10):1);"""


def patch_appjs():
    geaendert = []
    for pfad in (DOCS / "assets" / "app.js", ROOT / "tools" / "baue_html.py"):
        text = pfad.read_text(encoding="utf-8")
        if "roman-shasvastii" in text:
            continue
        assert APPJS_ALT in text, f"Gelesen-Marker-Block nicht gefunden in {pfad}"
        pfad.write_text(text.replace(APPJS_ALT, APPJS_NEU, 1), encoding="utf-8")
        geaendert.append(str(pfad.relative_to(ROOT)))
    return geaendert


# ---------------------------------------------------------------- PDF
def baue_pdf(akte, haupt, caps, fehlend):
    sys.path.insert(0, str(ROOT / "tools"))
    from stand import STEMPEL
    from bildquelle import quelle
    import hinweis
    from reportlab.lib.colors import HexColor
    from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
    from reportlab.lib.pagesizes import LETTER
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (BaseDocTemplate, Frame, Image as RLImage,
                                    KeepTogether, PageBreak, PageTemplate,
                                    Paragraph, Spacer)

    W, H = LETTER  # US Letter, 612 x 792 pt
    margin, top, bottom = 14 * mm, 20 * mm, 16 * mm
    content_w = W - 2 * margin
    col_w = (content_w - 7 * mm) / 2
    frame_h = H - top - bottom
    ink, grey, gruen = HexColor("#1a2332"), HexColor("#5a6577"), HexColor(GRUEN)

    for name, datei in (("LibSans", "LiberationSans-Regular.ttf"),
                        ("LibSans-Bold", "LiberationSans-Bold.ttf"),
                        ("LibSans-Italic", "LiberationSans-Italic.ttf"),
                        ("LibSans-BoldItalic", "LiberationSans-BoldItalic.ttf")):
        if name not in pdfmetrics.getRegisteredFontNames():
            pdfmetrics.registerFont(TTFont(name, f"/usr/share/fonts/truetype/liberation/{datei}"))
    pdfmetrics.registerFontFamily("LibSans", normal="LibSans", bold="LibSans-Bold",
                                  italic="LibSans-Italic", boldItalic="LibSans-BoldItalic")

    body = ParagraphStyle("body", fontName="LibSans", fontSize=11, leading=14.5,
                          alignment=TA_JUSTIFY, textColor=ink, spaceAfter=6)
    cap = ParagraphStyle("cap", parent=body, fontSize=8.5, leading=11, alignment=TA_LEFT,
                         fontName="LibSans-Italic", textColor=grey, spaceAfter=8)
    choice = ParagraphStyle("choice", parent=body, leftIndent=8, spaceAfter=3, alignment=TA_LEFT)

    def heading(text, size=17, before=10, after=6):
        st = ParagraphStyle(f"h{size}", fontName="LibSans-Bold", fontSize=size,
                            leading=size + 4, textColor=gruen,
                            spaceBefore=before, spaceAfter=after)
        return Paragraph(text, st)

    def pdf_inline(s):
        s = html.escape(s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
        s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", s)
        return re.sub(r"`([^`]+)`", r"\1", s)

    cache = HIER / ".pdf-bild-cache"
    cache.mkdir(exist_ok=True)

    def bild_flow(src, caption, width_mm=None, max_h_mm=62):
        src = quelle(src)
        tmp = cache / (src.stem + ".jpg")
        if not tmp.exists() or tmp.stat().st_mtime < src.stat().st_mtime:
            with Image.open(src) as im:
                im = im.convert("RGB")
                im.thumbnail((620, 620))
                im.save(tmp, quality=64)
        with Image.open(tmp) as im:
            iw, ih = im.size
        w = (width_mm * mm) if width_mm else col_w
        h = w * ih / iw
        if h > max_h_mm * mm:
            h = max_h_mm * mm
            w = h * iw / ih
        return KeepTogether([RLImage(str(tmp), width=w, height=h),
                             Paragraph(pdf_inline(caption), cap)])

    def deco(c, d):
        # Nur bunte Schrift und bunte Linien, keine Farbflächen.
        c.saveState()
        c.setFillColor(ink)
        c.setFont("LibSans-Bold", 11)
        c.drawString(margin, H - 10 * mm, "OPEN OR BURN — SHASVASTII-TRACK")
        c.setFillColor(grey)
        c.setFont("LibSans", 9)
        c.drawRightString(W - margin, H - 10 * mm, "Band 1 · Roman")
        c.setStrokeColor(gruen)
        c.setLineWidth(1.4)
        c.line(margin, H - 12.5 * mm, W - margin, H - 12.5 * mm)
        c.line(margin, 12.5 * mm, W - margin, 12.5 * mm)
        c.setFillColor(grey)
        c.setFont("LibSans", 9)
        c.drawString(margin, 8 * mm, f"Playable Books Human Sphere · unclesrouge · gratis Fan-Artikel · {STEMPEL}")
        c.setFillColor(gruen)
        c.setFont("LibSans-Bold", 10)
        c.drawRightString(W - margin, 8 * mm, str(d.page))
        c.restoreState()

    ziel = DOCS / "pdf" / "Open-or-Burn-Shasvastii.pdf"
    ziel.parent.mkdir(parents=True, exist_ok=True)
    doc = BaseDocTemplate(str(ziel), pagesize=LETTER, leftMargin=margin, rightMargin=margin,
                          topMargin=top, bottomMargin=bottom,
                          title="Open or Burn — Shasvastii-Track (Band 1)",
                          author="unclesrouge",
                          subject="Gratis, inoffizieller Infinity-Fan-Artikel von unclesrouge")
    doc.addPageTemplates([PageTemplate(
        id="two",
        frames=[Frame(margin, bottom, col_w, frame_h, id="l"),
                Frame(margin + col_w + 7 * mm, bottom, col_w, frame_h, id="r")],
        onPage=deco)])

    fl = [bild_flow(ROOT / "bilder" / "titel" / "titel-shasvastii.webp",
                    "Titelbild Shasvastii-Track · Die Zelle im Regen von Porto Azul, "
                    "der warme Container von der anderen Seite.",
                    width_mm=82, max_h_mm=105),
          heading("OPEN OR BURN — SHASVASTII-TRACK", 24, before=0),
          Paragraph("<b>Band 1 der Infinity-Fan-Reihe · von unclesrouge</b>", body),
          Paragraph("Gratis, inoffizieller Fan-Artikel. Eigener Text, eigene Figuren, eigene "
                    "Bilder. Keine offiziellen Logos, Artworks oder Regeltexte. Infinity und alle "
                    "Fraktionsnamen sind Marken beziehungsweise geistiges Eigentum von Corvus "
                    "Belli. Dieses Buch ist nicht von Corvus Belli herausgegeben oder geprüft.", body),
          heading("SO LIEST DU DIESES BUCH", 14.5),
          Paragraph("Du bist Sshae, Anführerin einer Shasvastii-Zelle in Porto Azul — mit Vorn, "
                    "Ithil und Othae, dem Samenwächter. Dieselbe Nacht wie im PanO-Track, von der "
                    "anderen Seite: Lies die nummerierten Abschnitte und wähle am Ende, wie es "
                    "weitergeht. <b>Spoiler-Warnung:</b> Wer beide Tracks lesen will, liest erst "
                    "einen zu Ende und spielt die Missionen dazwischen.", body),
          Paragraph("Bei manchen Herausforderungen würfelst du mit einem Würfel, der 20 Seiten hat. "
                    "Bei jeder steht, was du brauchst. Gelingt der Wurf, sinkt der Druck der EI um 1, "
                    "sonst steigt er um 1. Er beginnt bei 1 und bleibt zwischen 1 und 3. Am Ende "
                    "jedes Akts schreibst du deinen Spielstand auf; er gilt in der Mission.", body),
          Paragraph("Zu jedem Abschnitt gehört ein Stimmungsbild mit Unterschrift. Die "
                    "Missionen zu den fünf Akten stehen im eigenen Missionsbuch, die Figuren "
                    "im Charakterbuch.", body)]
    import baue_drei_buecher as B
    for akt in range(1, 6):
        akt_titel, abschnitte = akte[akt]
        fl.append(heading(akt_titel.upper(), 19, before=16))
        fl.append(Paragraph(lesezeit_text(lesezeiten(HIER / 'manuskript')[akt]) + '.', body))
        for n in sorted(abschnitte):
            marke = " · HAUPTWEG" if n in haupt else ""
            fl.append(heading(f"{n}{marke}", 20 if not marke else 16, before=12, after=4))
            for block in re.split(r"\n\s*\n", wurf.ersetze_durch_text(abschnitte[n], shas=True).strip()):
                block = block.strip()
                if not block:
                    continue
                if block.startswith("**["):
                    for zeile in block.splitlines():
                        fl.append(Paragraph(hinweis.pdf(zeile.strip(), pdf_inline), choice))
                else:
                    fl.append(Paragraph(pdf_inline(" ".join(block.splitlines())), body))
            caption = f"Abschnitt {n} · {caps[n]}"
            src = BILDER / f"abschnitt-{n:03d}.webp"
            if src.exists() or n not in fehlend:
                fl.append(bild_flow(src, caption))
            else:
                fl.append(Paragraph(pdf_inline(caption + " (Stimmungsbild folgt.)"), cap))
        titel_m, ziel_m = MISSIONEN[akt - 1]
        fl.append(heading(f"MISSION {akt} — {titel_m.upper()} SPIELEN", 14.5, before=14))
        fl.append(Paragraph(
            f"Jetzt wird gespielt, was Akt {akt} erzählt hat — aus Sicht der Zelle. "
            f"Ziel: {html.escape(ziel_m)} Die Mission steht im Missionsbuch "
            f"(online: missionen.html#mission-{akt}). 150 Punkte für die Geschichte, "
            "300 Punkte für das volle Spiel. Ausgang und Zustand eintragen.", body))
        fl += B.spielstand_flow(akt, GRUEN, shas=True)
    fl.append(heading("ENDE VON BAND 1 — SHASVASTII-TRACK", 16, before=16))
    fl.append(Paragraph("Was die Zelle gerettet hat und was es gekostet hat, geht in den "
                        "Folgeband. Trage Tarnung, EI-Druck, Samen, Namen, Beziehungen, "
                        "Schulden und die Gedenkliste in deinen Spielstand ein.", body))
    doc.build(fl)
    return ziel


def pdf_info(pfad):
    try:
        from pypdf import PdfReader
        seiten = len(PdfReader(str(pfad)).pages)
    except Exception:
        seiten = 0
    mb = pfad.stat().st_size / 1_000_000
    return seiten, f"{mb:.1f}".replace(".", ",") + " MB"


# ---------------------------------------------------------------- Index
def patch_index(seiten, groesse):
    pfad = DOCS / "index.html"
    text = pfad.read_text(encoding="utf-8")
    karte = ("<!-- SHASVASTII-KARTE-START -->"
             '<div class="karte"><h2>Roman: Shasvastii-Track</h2>'
             "<p>Dieselbe Nacht, die andere Seite: Sshae, Vorn, Ithil und Othae kämpfen um ihre Samen "
             "und ihre Familie, während die Menschen näher kommen. Lies erst eine Seite zu Ende — "
             "die andere verrät ihre Geheimnisse.</p>"
             '<a class="pdf" href="roman-shasvastii.html">Online lesen</a> '
             f'<a class="pdf" href="pdf/Open-or-Burn-Shasvastii.pdf" download>PDF herunterladen · {seiten} Seiten · {groesse}</a></div>'
             "<!-- SHASVASTII-KARTE-ENDE -->")
    if "SHASVASTII-KARTE-START" in text:
        text = re.sub(r"<!-- SHASVASTII-KARTE-START -->.*?<!-- SHASVASTII-KARTE-ENDE -->",
                      karte, text, flags=re.S)
    else:
        anker = '<div class="karte"><h2>Missionsbuch</h2>'
        assert anker in text, "Band-1-Block in index.html nicht gefunden"
        # Nur die erste Missionsbuch-Karte ist Band 1.
        text = text.replace(anker, karte + "\n" + anker, 1)
    pfad.write_text(text, encoding="utf-8")


# ---------------------------------------------------------------- Hörbuch
HOERBUCH_README = """# Hörbuch-Daten — Band 1, Shasvastii-Track

Manuskript-Kopie des Shasvastii-Tracks (`manuskript/akt1..5.md`, 280 Abschnitte,
5 Akte à 56). Quelle bleibt `band1-shasvastii/manuskript/`; diese Kopie wird vom
Bau-Programm `band1-shasvastii/baue_shasvastii.py` bei jedem Lauf erneuert.

## Zwei Hauptwege

Band 1 hat zwei gleichwertige Tracks mit je eigenem Hauptweg (Default-Pfad,
erste Entscheidung je Abschnitt, 100 Abschnitte):

- **PanO-Track** (Mara Voss): `band1/manuskript/akt1..5.md`, Hauptweg 100.
- **Shasvastii-Track** (Sshae, Vorn, Ithil, Othae): diese Kopie, Hauptweg 100.

Der Spieler wählt eine Seite; Auto-weiter folgt dem Hauptweg der gewählten
Seite, die Mission nach jedem Akt ist das gemeinsame Zwischenkapitel.
Gehört zählt je Track getrennt als gelesen (Speicher `band1` bzw.
`band1-shasvastii`, wie der Gelesen-Marker der HTML-Seiten).

## Lokaler Build

Audio entsteht lokal bei Rinaldo, nicht bei Muse und nicht im Git:

- Engine: **Piper** (offline), Stimme **Thorsten** (`de_DE-thorsten-medium`),
  wie in `hoerbuch-build/tools/hoerbuch/einstellungen.json` eingestellt —
  für beide Tracks dieselbe Stimme.
- Bitrate: **32 kbit/s** (Mono, 24 kHz), wie der bestehende Hörbuch-Build
  (`hoerbuch-build/tools/hoerbuch/baue_hoerbuch.py`, `-b:a 32k`).
- Phase 1: nur die 100 Hauptweg-Abschnitte je Track; Phase 2: die übrigen
  180 Abschnitte je Track, danach 280/280 spielbar.
- Start wie bisher über `hoerbuch-build/build-hoerbuch.bat`
  (Menü: Prüfen, Stimmproben, Phase 1, Phase 2); der Shasvastii-Track nutzt
  dieselben Werkzeuge mit dieser Manuskript-Kopie als Eingabe.
- Aussprache-Namen (Sshae, Ithil, Othae, Shasvastii, Acontecimento) stehen in
  `hoerbuch-build/tools/hoerbuch/aussprache.json` und gelten für beide Tracks.

Audiodateien, Cache und Modelle gehören nicht ins Git. Veröffentlichung nur
auf Rinaldos Wort.
"""


def hoerbuch_daten():
    ziel = HIER / "hoerbuch" / "manuskript"
    ziel.mkdir(parents=True, exist_ok=True)
    for akt in range(1, 6):
        shutil.copyfile(HIER / "manuskript" / f"akt{akt}.md", ziel / f"akt{akt}.md")
    (HIER / "hoerbuch" / "README.md").write_text(HOERBUCH_README, encoding="utf-8")


# ---------------------------------------------------------------- Charakterbuch
CHARAKTER_EINTRAEGE = {
    "Sshae": ("**Roman: Shasvastii-Track:** Sshae führt die Zelle durch dieselbe Nacht, "
              "die Mara von der anderen Seite erlebt: Sie verzögert den EI-Befehl zum "
              "warmen Container, lernt über Ithil die Namen der Menschen und entscheidet "
              "Akt für Akt, was sie meldet, was sie verschweigt und welchen Preis die "
              "Zelle trägt. Ihr Hauptweg (100 Abschnitte) ist der Default-Pfad des "
              "Shasvastii-Tracks; Spoiler-Warnung: erst einen Track zu Ende lesen."),
    "Vorn": ("**Roman: Shasvastii-Track:** Vorn ist die Geduld der Zelle: Kameras blind "
             "machen, Spuren verwischen, Menschen wie Wetter beobachten — und sich "
             "erinnern, weil Vergessen ohne Cube sein Preis ist. Im Shasvastii-Track "
             "bekommt sein falsch gesungenes Kinderlied einen Namen und eine Hörerin; "
             "was er der EI nicht meldet, steht nur hier."),
    "Ithil": ("**Roman: Shasvastii-Track:** Ithil lernt die Namen der Menschen am Hafen "
              "und macht aus Zielen Leute — genau das Problem, vor dem Sshae sie warnt. "
              "Ihre Neugier trägt den Track: Sie riecht den warmen Container zuerst, "
              "schreibt Gedächtnis auf menschliches Papier und muss am Ende ein eigenes "
              "Urteil tragen statt nur eine Lehre."),
    "Othae": ("**Roman: Shasvastii-Track:** Othae, der Samenwächter, entscheidet im "
              "Track, was gerettet werden darf und was nicht: Samen gegen Kind, Zukunft "
              "gegen Gegenwart, ein Name mehr in der Gedenkliste. Er spricht die Namen "
              "der Toten — und im Shasvastii-Track auch die der Lebenden, die seine "
              "Zelle verschont hat."),
}


def charakterbuch_ergaenzen():
    pfad = ROOT / "charakterbuch" / "CHARAKTERBUCH.md"
    text = pfad.read_text(encoding="utf-8")
    neu = []
    for name, eintrag in CHARAKTER_EINTRAEGE.items():
        # Abschnitt der Figur: "## N. Name" bis zur nächsten "## "-Überschrift.
        m = re.search(rf"^## \d+\. {re.escape(name)}.*?(?=^## \d+\. |\Z)", text,
                      flags=re.M | re.S)
        assert m, f"Charakterbuch-Abschnitt {name} nicht gefunden"
        if "Roman: Shasvastii-Track" in m.group(0):
            continue
        # Nach dem vorhandenen "Roman: Open or Burn"-Absatz einfügen.
        ziel = re.search(r"^\*\*Roman: Open or Burn:\*\*.*$", m.group(0), flags=re.M)
        assert ziel, f"Roman-Eintrag bei {name} nicht gefunden"
        pos = m.start() + ziel.end()
        text = text[:pos] + "\n\n" + eintrag + text[pos:]
        neu.append(name)
    if neu:
        pfad.write_text(text, encoding="utf-8")
    return neu


# ---------------------------------------------------------------- Upload-Liste
def upload_liste(fehlend, seiten, groesse, appjs_geaendert, charakter_neu):
    bilder = [f"docs/assets/img/shasvastii-abschnitt-{n:03d}.webp"
              for n in range(1, 281) if n not in fehlend]
    buendel = [bilder[i:i + 40] for i in range(0, len(bilder), 40)]
    zeilen = [
        "# Upload-Liste Shasvastii-Track Band 1",
        "",
        "Nichts hochgeladen. Erzeugt von `band1-shasvastii/baue_shasvastii.py`; "
        "nach Fertigstellung fehlender Bilder Bau erneut laufen lassen und Liste neu erzeugen.",
        "",
        f"Stand: 280 Abschnitte, Hauptweg 100, Bilder {len(bilder)}/280"
        + (f", fehlend: {', '.join(str(n) for n in fehlend)}" if fehlend else ", vollständig")
        + f", PDF {seiten} Seiten · {groesse}.",
        "",
        "## HTML/PDF ersetzen bzw. neu (docs/ -> docs/)",
        "",
        "- `docs/roman-shasvastii.html` (neu)",
        "- `docs/index.html` (Band-1-Block: Shasvastii-Karte Online/PDF)",
        "- `docs/assets/app.js` (Gelesen-Marker eigener Speicher: "
        "roman-shasvastii -> band1-shasvastii)",
        "- `docs/assets/img/titel-shasvastii.webp` (neu, max. 800 px breit)",
        "- `docs/pdf/Open-or-Burn-Shasvastii.pdf` (neu, US Letter, zweispaltig, 11 pt)",
        "",
        f"## Abschnittsbilder neu (docs/assets/img/shasvastii-abschnitt-NNN.webp, "
        f"max. 800 px breit, {len(bilder)} Dateien in {len(buendel)} Bündeln à höchstens 40)",
        "",
    ]
    for i, b in enumerate(buendel, 1):
        zeilen.append(f"### Bündel {i} ({len(b)} Dateien)")
        zeilen += [f"- `{p}`" for p in b]
        zeilen.append("")
    zeilen += [
        "## Bau-Programm und Daten (Repository, nicht Pages)",
        "",
        "- `band1-shasvastii/baue_shasvastii.py` (Bau HTML+PDF+Bilder+Listen)",
        "- `band1-shasvastii/hoerbuch/README.md` und `band1-shasvastii/hoerbuch/manuskript/akt1..5.md` "
        "(Manuskript-Kopie, zwei Hauptwege, lokaler Build Piper Thorsten 32 kbit/s)",
        "- `charakterbuch/CHARAKTERBUCH.md` (Eintrag Roman: Shasvastii-Track bei "
        "Sshae/Vorn/Ithil/Othae)",
        "- `tools/baue_html.py` (JS-Konstante synchron zu app.js: Gelesen-Speicher "
        "roman-shasvastii -> band1-shasvastii)",
        "- `band1-shasvastii/UPLOAD-LISTE.md` (diese Liste)",
        "",
        "## Nicht hochladen",
        "",
        "- Keine Audiodateien (Hörbuch entsteht lokal), keine Rohbilder aus "
        "`bilder/abschnitte-band1-shasvastii/` (nur die verkleinerten WebP oben), "
        "kein PDF-Bild-Cache `band1-shasvastii/.pdf-bild-cache/`.",
        "",
    ]
    if appjs_geaendert:
        zeilen.append(f"app.js-Anpassung in diesem Lauf geändert: {', '.join(appjs_geaendert)}.")
    if charakter_neu:
        zeilen.append(f"Charakterbuch-Einträge in diesem Lauf ergänzt: {', '.join(charakter_neu)}.")
    (HIER / "UPLOAD-LISTE.md").write_text("\n".join(zeilen) + "\n", encoding="utf-8")
    return len(buendel)


# ---------------------------------------------------------------- Main
def main():
    akte, entscheidungen = lese_manuskript()
    alle = sorted(n for _t, a in akte.values() for n in a)
    assert alle == list(range(1, 281)), f"Abschnitte: {len(alle)}"
    for akt in range(1, 6):
        assert len(akte[akt][1]) == 56, f"Akt {akt}: {len(akte[akt][1])} Abschnitte"
    haupt = haupttrack(entscheidungen)
    assert len(haupt) == 100, f"Hauptweg: {len(haupt)} statt 100"
    caps, aus_register = unterschriften(akte)
    assert len(caps) == 280
    bildpfade, fehlend, titelbild = bilder_bereitstellen()

    html_pfad = baue_html(akte, entscheidungen, haupt, caps, bildpfade, titelbild)
    appjs_geaendert = patch_appjs()
    pdf_pfad = baue_pdf(akte, set(haupt), caps, fehlend)
    seiten, groesse = pdf_info(pdf_pfad)
    patch_index(seiten, groesse)
    hoerbuch_daten()
    charakter_neu = charakterbuch_ergaenzen()
    buendel = upload_liste(fehlend, seiten, groesse, appjs_geaendert, charakter_neu)

    print(f"HTML: {html_pfad.relative_to(ROOT)} "
          f"(280 Abschnitte, Hauptweg {len(haupt)}, 5 Pseudo-Missionen)")
    print(f"Bilder: {280 - len(fehlend)}/280 Abschnittsbilder + Titelbild "
          f"(max. 800 px), fehlend: {fehlend if fehlend else 'keine'}")
    print(f"Unterschriften: {aus_register} aus Registern BILDER-AKT*.md, "
          f"{280 - aus_register} erster Satz")
    print(f"PDF: {pdf_pfad.relative_to(ROOT)} ({seiten} Seiten, {groesse})")
    print(f"app.js angepasst: {appjs_geaendert or 'war schon angepasst'}")
    print(f"Charakterbuch ergänzt: {charakter_neu or 'war schon ergänzt'}")
    print(f"Upload-Liste: band1-shasvastii/UPLOAD-LISTE.md "
          f"({280 - len(fehlend)} Bilder in {buendel} Bündeln à max. 40), nichts hochgeladen")


if __name__ == "__main__":
    main()


def baue_web():
    """Nur roman-shasvastii.html (kein PDF/Index/Upload-Liste)."""
    akte, entscheidungen = lese_manuskript()
    haupt = haupttrack(entscheidungen)
    caps, _ = unterschriften(akte)
    bildpfade, fehlend, titelbild = bilder_bereitstellen()
    pfad = baue_html(akte, entscheidungen, haupt, caps, bildpfade, titelbild)
    print("HTML Shasvastii gebaut:", pfad, "fehlende Bilder:", fehlend or "keine")
    return pfad
