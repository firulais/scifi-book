#!/usr/bin/env python3
"""Namen-Overlay (KONZEPT-NAMEN-OVERLAY.md): je Romanseite ein Datenfile aus dem
Charakterbuch, Ausweisbilder verkleinern, Skripte in die Seiten einhängen.
Läuft am Ende von tools/baue.py. Prüfen: python3 tools/baue_figuren.py --pruefen"""
import hashlib, html, json, re, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools/bildprogramm"))
from ausweis import slug  # gleiche Dateinamen wie der lokale Bildjob
sys.path.insert(0, str(ROOT / "tools"))
import baue_hierarchien

SEITEN = {"1": "roman", "1s": "roman-shasvastii", "2": "roman2", "2g": "roman2-shindenbutai",
          "3": "roman3", "3g": "roman3-nomads", "4": "roman4", "4a": "roman4-aleph",
          "5": "roman5", "5a": "roman5-aleph"}
# Statisten, die mit dem Vor- oder Nachnamen einer Figur beginnen: nie markieren.
SPERRE = ["June Park", "Ines Duarte", "Tomas Brek", "Elias Rocha", "Emil Rahn", "Emil Vargas", "Sara Lindqvist", "Sofia Lindqvist",
          "Rafael Okonkwo", "Herr Okafor", "Samuel Okafor", "Ana Tavares", "Miriam Santos",
          "Sieben Jahre", "Sieben Tage", "Sieben Minuten", "Sieben Stunden"]


def buch():
    text = (ROOT / "charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8")
    teile = re.split(r"(?m)^## (\d+)\. (.+)$", text)
    for i in range(1, len(teile), 3):
        zeilen = [z.strip() for z in teile[i + 2].split("\n") if z.strip()]
        ruf = re.search(r"(?m)^\*\*Rufnamen:\*\* (.+)$", teile[i + 2])
        formen = []
        for stueck in (ruf[1].split(";") if ruf else []):
            m = re.fullmatch(r"\s*(.+?) \[([\w ]+)\]\s*", stueck)
            assert m, f"Figur {teile[i]}: Rufname unlesbar: {stueck!r}"
            formen.append((m[1], m[2].split()))
        yield int(teile[i]), teile[i + 1].strip(), zeilen[0].strip("*"), zeilen[1], formen


def ausweisbilder(figuren):
    """bilder/spielkarten/<slug>-ausweis.webp -> docs/assets/img/ausweis/<slug>.webp (320 px)."""
    from PIL import Image
    ziel = ROOT / "docs/assets/img/ausweis"
    ziel.mkdir(parents=True, exist_ok=True)
    da = {}
    for nr, name, *_ in figuren:
        s = slug(name)
        quelle = ROOT / f"bilder/spielkarten/{s}-ausweis.webp"
        if not quelle.exists():
            continue
        with Image.open(quelle) as bild:
            # alte, misslungene Ausschnitte (600 px) erst nach dem Neuerzeugen zeigen
            if s in ("denis-adeyemi", "lina-park") and bild.size == (600, 600):
                continue
            bild.convert("RGB").resize((320, 320), Image.LANCZOS).save(ziel / f"{s}.webp", "WEBP", quality=82)
        da[nr] = f"assets/img/ausweis/{s}.webp"
    return da


def versioniert(datei):
    h = hashlib.sha1((ROOT / "docs" / datei).read_bytes()).hexdigest()[:8]
    return f'<script src="{datei}?v={h}"></script>'


KOPF_STIL = """<style id="figur-kreise">
details.klapp[id^="figur-"]>summary{display:flex;align-items:center;gap:14px}
details.klapp[id^="figur-"]>summary::after{float:none;margin-left:auto}
summary .kreis{width:56px;height:56px;flex:none;border-radius:50%;border:2px solid var(--akzent);overflow:hidden;display:grid;place-items:center;font-size:1rem;letter-spacing:0}
summary .kreis img{width:100%;height:100%;max-width:none;object-fit:cover;margin:0;border:0;border-radius:0}
</style>"""
TITEL = ("Dr.", "Die", "Hauptmann", "Hauptmännin", "Hauptmannin", "Leutnant", "Leutnantin", "Oberleutnant",
         "Sergeant", "Korporal", "Major", "Oberst", "Inspektorin", "Inspektor", "Frau", "Herr")


def initialen(name):
    woerter = [re.sub(r"[^\w]", "", w) for w in name.split(",")[0].split() if w not in TITEL]
    return "".join(w[0] for w in woerter if w)[:2]


def figurenliste(bilder):
    """charaktere.html: statt der Nummer ein Kreis mit dem Ausweisbild."""
    p = ROOT / "docs/charaktere.html"
    s = p.read_text(encoding="utf-8")

    def kopf(m):
        nr, name = int(m[2]), m[3]
        kreis = (f'<img loading="lazy" src="{bilder[nr]}" alt="">' if nr in bilder
                 else initialen(html.unescape(name)))
        return f'{m[1]}<summary><span class="kreis">{kreis}</span><span>{name}</span></summary>'

    s, n = re.subn(r'(<details class="klapp[^"]*" id="figur-(\d+)"[^>]*>)<summary>\d+\. (.*?)</summary>', kopf, s)
    if n and 'id="figur-kreise"' not in s:
        s = s.replace("</head>", KOPF_STIL + "</head>", 1)
    p.write_text(s, encoding="utf-8")
    return n


TEAMS = {"Gaeste": "Gäste", "Liste": "Die Liste"}


def kern(name):
    name = re.sub(r" ?[„\"][^“\"]+[“\"]", "", name.split(",")[0].split(" (")[0])
    return " ".join(w for w in name.split() if w not in TITEL)


def einsaetze(figuren):
    """Nr -> {(Band, Mission, Team): [Rolle, Punktgrößen]} aus den Army-Listen; dazu unbekannte Namen."""
    nach_name = {kern(name): nr for nr, name, *_ in figuren}
    listen = []  # (band, mission, team, punkte, nr, rolle)
    for x in json.loads((ROOT / "charakter-sheets/slot-zuordnung.json").read_text(encoding="utf-8")):
        listen += [(x["band"], x["mission"], x["team"], x["punkte"], m["nr"], m["rolle"]) for m in x["mitglieder"]]
    unbekannt = set()
    for band in (4, 5):
        daten = json.loads((ROOT / f"band{band}/LISTEN.json").read_text(encoding="utf-8"))
        for x in daten["listen"]:
            for rolle in x["figuren_rollen"]:
                if rolle.startswith("Verstärkung"):
                    continue
                nr = nach_name.get(kern(rolle))
                if nr is None:
                    unbekannt.add(rolle)
                else:
                    listen.append((band, x["mission"], x["team"], x["punkte_limit"], nr, rolle))
    ergebnis = {}
    for band, mission, team, punkte, nr, rolle in listen:
        klammer = re.search(r"\(([^()]*)\)\s*$", rolle)
        if klammer and not rolle.startswith("Verstärkung"):
            rolle = klammer[1]
        eintrag = ergebnis.setdefault(nr, {}).setdefault((band, mission, team), [rolle, set()])
        eintrag[1].add(punkte)
    return ergebnis, sorted(unbekannt)


def missionsseite(band):
    return "missionen.html" if band == 1 else f"missionen{band}.html"


def kommt_vor_in(figuren):
    """charaktere.html: je Karte die Missionen (mit Link) und die Romanbände."""
    titel = {}
    for band in range(1, 6):
        s = (ROOT / "docs" / missionsseite(band)).read_text(encoding="utf-8")
        for nr, t in re.findall(r'id="mission-(\d)"[^>]*><summary>Mission \d — ([^<]+)', s):
            titel[band, int(nr)] = t.strip()
    missionen, unbekannt = einsaetze(figuren)
    if unbekannt:
        print("Listen: kein Charakterbuch-Eintrag für", ", ".join(unbekannt))
    rufe = {nr: ruf for nr, _, _, _, ruf in figuren}
    p = ROOT / "docs/charaktere.html"
    seite = p.read_text(encoding="utf-8")
    if "Kommt vor in" in seite:
        return 0
    teile = re.split(r'(?=<details class="klapp[^"]*" id="figur-\d+")', seite)
    for i, teil in enumerate(teile[1:], 1):
        nr = int(re.search(r'id="figur-(\d+)"', teil)[1])
        gruppen = {}
        for (band, mission, team), (rolle, punkte) in sorted(missionen.get(nr, {}).items()):
            assert (band, mission) in titel, f"Band {band} Mission {mission} fehlt auf der Missionsseite"
            nur = f" · nur {min(punkte)} Punkte" if len(punkte) == 1 else ""
            gruppen.setdefault((band, team, rolle), []).append(
                f'<li><a href="{missionsseite(band)}#mission-{mission}">{mission}. {titel[band, mission]}</a>{nur}</li>')
        anzahl = len({k[:2] for k in missionen.get(nr, {})})
        inhalt = "".join(
            f'<p><strong>Band {band}</strong> · {TEAMS.get(team, team)} · {html.escape(rolle)}</p><ul>{"".join(z)}</ul>'
            for (band, team, rolle), z in gruppen.items()) or "<p>In keiner Army-Liste.</p>"
        baende = {}
        for _, seiten in rufe.get(nr, []):
            for k in sorted(seiten):
                baende.setdefault(k[0], k)
        if baende:
            inhalt += "<p>Im Roman: " + ", ".join(
                f'<a href="{SEITEN[k]}.html">Band {b}</a>' for b, k in sorted(baende.items())) + "</p>"
        zahl = f" ({anzahl} {'Mission' if anzahl == 1 else 'Missionen'})" if anzahl else ""
        block = (f'<details class="klapp "><summary>Kommt vor in{zahl}</summary>'
                 f'<div class="klapp-inhalt">{inhalt}</div></details>')
        stelle = teil.find('<details class="klapp "><summary>')
        assert stelle > 0, f"Figur {nr}: keine Unterabschnitte"
        teile[i] = teil[:stelle] + block + teil[stelle:]
    p.write_text("".join(teile), encoding="utf-8")
    return len(teile) - 1


def main():
    (ROOT / "docs/assets/figuren.js").write_bytes((ROOT / "tools/figuren.js").read_bytes())
    figuren = list(buch())
    bilder = ausweisbilder(figuren)
    print(f"Figurenliste: {figurenliste(bilder)} Kreise")
    print(f"Kommt vor in: {kommt_vor_in(figuren)} Karten")
    baue_hierarchien.bauen(figuren, bilder, kern, initialen)
    for k, seite in SEITEN.items():
        p = ROOT / f"docs/{seite}.html"
        s = p.read_text(encoding="utf-8")
        s = re.sub(r'<script src="assets/figuren[\w-]*\.js\?v=\w+"></script>', "", s)
        chips = {int(x) for x in re.findall(r"zeigeFigurRoman\((\d+),", s)}
        formen, daten = {}, {}
        for nr, name, rolle, text, ruf in figuren:
            eigene = [f for f, seiten in ruf if k in seiten]
            for f in eigene:
                assert formen.get(f, nr) == nr, f"{seite}: „{f}“ gehört zu {formen[f]} und {nr}"
                formen[f] = nr
            if eigene or nr in chips:
                daten[nr] = {"n": name.split(",")[0], "r": rolle, "t": text, "b": bilder.get(nr, "")}
        js = ("window.FIGUREN_DATEN=" + json.dumps({"figuren": daten, "formen": formen, "sperre": SPERRE},
              ensure_ascii=False, separators=(",", ":"), sort_keys=True) + ";\n")
        (ROOT / f"docs/assets/figuren-{k}.js").write_text(js, encoding="utf-8")
        verweise = versioniert(f"assets/figuren-{k}.js") + versioniert("assets/figuren.js")
        assert "</body>" in s, seite
        p.write_text(s.replace("</body>", verweise + "</body>", 1), encoding="utf-8")
    print(f"Namen-Overlay: {len(SEITEN)} Seiten, {len(bilder)} Ausweisbilder")


def pruefen():
    """Je Seite: Treffer je Rufname, nie gefundene Rufnamen, Namen ohne Zuordnung."""
    figuren = list(buch())
    alle = {}
    for nr, name, *_ in figuren:
        for t in re.split(r",| \(", name)[0].split():
            if len(t) > 2:
                alle.setdefault(t, set()).add(nr)
    for k, seite in SEITEN.items():
        s = (ROOT / f"docs/{seite}.html").read_text(encoding="utf-8")
        s = re.sub(r"(?s)<script.*?</script>", "", s)
        text = html.unescape(re.sub(r"<[^>]+>", " ", " ".join(re.findall(r"(?s)<p(?: [^>]*)?>(.*?)</p>", s))))
        formen = {f: nr for nr, _, _, _, ruf in figuren for f, seiten in ruf if k in seiten}
        zahl = lambda f: len(re.findall(rf"(?<![\w-]){re.escape(f)}s?(?![\w-])", text))
        nie = [f for f in formen if not zahl(f)]
        offen = sorted(((zahl(t), t) for t in alle if t not in formen and zahl(t) >= 10
                        and not any(t in f.split() for f in formen)), reverse=True)
        print(f"{seite}: {len(formen)} Rufnamen, nie gefunden {len(nie)}, ohne Zuordnung:",
              ", ".join(f"{t} {n}" for n, t in offen) or "nichts")


if __name__ == "__main__":
    pruefen() if "--pruefen" in sys.argv else main()
