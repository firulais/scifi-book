#!/usr/bin/env python3
"""Namen-Overlay (KONZEPT-NAMEN-OVERLAY.md): je Romanseite ein Datenfile aus dem
Charakterbuch, Ausweisbilder verkleinern, Skripte in die Seiten einhängen.
Läuft am Ende von tools/baue.py. Prüfen: python3 tools/baue_figuren.py --pruefen"""
import hashlib, html, json, re, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools/bildprogramm"))
from ausweis import slug  # gleiche Dateinamen wie der lokale Bildjob

SEITEN = {"1": "roman", "1s": "roman-shasvastii", "2": "roman2", "2g": "roman2-shindenbutai",
          "3": "roman3", "3g": "roman3-nomads", "4": "roman4", "4a": "roman4-aleph",
          "5": "roman5", "5a": "roman5-aleph"}
# Statisten, die mit dem Vor- oder Nachnamen einer Figur beginnen: nie markieren.
SPERRE = ["June Park", "Ines Duarte", "Tomas Brek", "Elias Rocha", "Emil Rahn", "Emil Vargas",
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


def main():
    (ROOT / "docs/assets/figuren.js").write_bytes((ROOT / "tools/figuren.js").read_bytes())
    figuren = list(buch())
    bilder = ausweisbilder(figuren)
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
