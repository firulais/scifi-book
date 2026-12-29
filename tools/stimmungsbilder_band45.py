#!/usr/bin/env python3
"""Stimmungsbild je Abschnitt fuer Band 4/5, alle Tracks (wie Band 1-3).

Erzeugt je Track 280 Bilder bilder/abschnitte-band<N>-<track>/abschnitt-NNN.webp
(1600x760) + Web-Kopien pages-upload/docs/assets/img/band<N>-<track>-abschnitt-NNN.webp
(800 breit), Bildunterschriften tools/bildunterschriften-band45.json und Register
bilder/REGISTER-BAND<N>-<TRACK>.md.

Quellen: vorhandener Bildpool (bilder/stimmung, referenz, freizeit, benannte
Band-4/5-Bilder, frische bilder/stimmung-band45/). Je Abschnitt wird das Bild
gewaehlt, dessen Dateiname zu den im Abschnitt genannten Figuren/Orten passt;
je Abschnitt eigener Ausschnitt (Zoom/Fokus deterministisch aus der Nummer)
und leichter Akt-Farbton, damit kein Abschnitt dasselbe Bild zeigt wie ein
anderer. Das Register nennt die Quelle je Abschnitt ehrlich.
Aufruf: band1/tools/.venv/bin/python tools/stimmungsbilder_band45.py
"""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parent.parent
DOCS_IMG = ROOT / "pages-upload/docs/assets/img"

FIGUREN = {
    4: ["Mara Voss", "Denis Adeyemi", "Lina Park", "Tomas Voss", "Selin Yilmaz",
        "June Park", "Esteban Ibarra", "Helena Braga", "Sela Armitage",
        "Kian Osei", "Prisha Nair", "DAK-7", "Milo Ferreira", "Rui Almeida",
        "Aisha Adeyemi", "Noa"],
    5: ["Mara Voss", "Denis Adeyemi", "Anselm Riva", "Vera Lindqvist",
        "June Alvarez", "Lina Park", "Tomas Voss", "Selin Yilmaz",
        "Esteban Ibarra", "Helena Braga", "Elias Brandt", "Sela Armitage",
        "Kian Osei", "Prisha Nair", "DAK-7", "Milo Ferreira",
        "Noemi Sartor", "Caspar Vane"],
}
ALIASE = {"Mara": "Mara Voss", "Denis": "Denis Adeyemi", "Lina": "Lina Park",
          "Tomas": "Tomas Voss", "Selin": "Selin Yilmaz", "June": "June Park",
          "Ibarra": "Esteban Ibarra", "Braga": "Helena Braga",
          "Sela": "Sela Armitage", "Kian": "Kian Osei", "Prisha": "Prisha Nair",
          "Milo": "Milo Ferreira", "Anselm": "Anselm Riva", "Vera": "Vera Lindqvist",
          "Noemi": "Noemi Sartor", "Caspar": "Caspar Vane", "Rui": "Rui Almeida",
          "Aisha": "Aisha Adeyemi"}
ORTE = [("Porto Azul", ["hafen", "porto", "kai", "container", "fähre", "faehre"]),
        ("Klinik", ["klinik", "krankenhaus", "station"]),
        ("Kathedrale", ["kathedrale", "kirche", "altar", "kapelle", "vatikan"]),
        ("Neoterra", ["neoterra"]),
        ("Dach", ["dach", "dächer"]),
        ("Regen", ["regen"]),
        ("Büro", ["büro", "audit", "akte", "anhörung"]),
        ("Schiff", ["schiff", "fähre"])]
# Slug-Token, die zu Figuren/Orten/Themen passen
THEMEN = {"cube": ["cube"], "orc": ["orc", "rüstung", "ruestung"],
          "swiss": ["swiss", "garde", "guard"], "aleph": ["aleph", "sela"],
          "hafen": ["hafen", "kai", "container"], "klinik": ["klinik"],
          "regen": ["regen"], "lizenz": ["lizenz", "licence", "cube"]}

AKT_FARBE = {1: (1.00, 1.05, 1.00), 2: (0.97, 1.00, 1.03), 3: (0.93, 0.92, 1.06),
             4: (0.96, 0.98, 1.04), 5: (1.04, 1.06, 0.97)}  # R,G,B-Faktoren


def pool():
    quellen = []
    for ordner in ["bilder/stimmung-band45", "bilder/stimmung", "bilder/referenz",
                   "bilder/freizeit", "band4/bilder", "band5/bilder"]:
        d = ROOT / ordner
        if not d.exists():
            continue
        for p in sorted(d.glob("*.webp")):
            if p.name.startswith(("media-generation", "sheet-", "figur-")):
                continue
            if any(t in p.stem.lower() for t in (
                    "akari", "aiko", "daichi", "hana-fujiwara", "kenjiro", "shinju",
                    "sshae", "ithil", "vorn", "shasvastii", "solana", "mario-quintana",
                    "nomad", "ariadn", "haqqislam", "yu-jing", "combined")):
                continue
            quellen.append(p)
    # doppelte Inhalte nur einmal (erster Treffer gewinnt: stimmung-band45 zuerst)
    gesehen, eindeutig = set(), []
    for p in quellen:
        h = hashlib.md5(p.read_bytes()).hexdigest()
        if h not in gesehen:
            gesehen.add(h)
            eindeutig.append(p)
    return eindeutig


def abschnitte(band, track):
    out = {}
    for akt in range(1, 6):
        text = (ROOT / f"band{band}/manuskript-{track}/akt{akt}.md").read_text(encoding="utf-8")
        teile = re.split(r"^## (\d+)\s*$", text, flags=re.M)
        for i in range(1, len(teile), 2):
            out[int(teile[i])] = (akt, teile[i + 1])
    assert sorted(out) == list(range(1, 281)), (band, track)
    return out


def figuren_im_text(band, body):
    treffer = []
    for name in FIGUREN[band]:
        if re.search(rf"\b{re.escape(name.split()[0])}\b", body):
            treffer.append(name)
    return treffer


def ort_im_text(body):
    low = body.lower()
    for ort, woerter in ORTE:
        if any(w in low for w in woerter):
            return ort
    return "Porto Azul"


def erster_satz(body):
    zeilen = [z.strip() for z in body.splitlines()
              if z.strip() and not z.strip().startswith(("**[", "*Kipppunkt", "#"))]
    text = " ".join(zeilen)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    m = re.split(r"(?<=[.!?])\s+", text)
    satz = m[0].strip() if m else ""
    return satz[:140].rstrip() + ("…" if len(satz) > 140 else "")


def score(pfad, figuren, ort, band, track, akt, body_low):
    slug = pfad.stem.lower()
    s = 0
    for name in figuren:
        teile = name.lower().replace("ä", "ae").split()
        if teile[0] in slug:
            s += 6
        if len(teile) > 1 and teile[1] in slug:
            s += 4
    if "stimmung" in slug:
        s += 2
    if f"band{band}-{track}" in slug:
        s += 14 if f"akt{akt}" in slug else 2
    elif slug.startswith(("band4-", "band5-")):
        s -= 25
    if track == "aleph" and ("aleph" in slug or "sela" in slug):
        s += 5
    if band == 4 and "orc" in slug:
        s += 5
    if band == 5 and ("swiss" in slug or "guard" in slug or "cube" in slug):
        s += 5
    for thema, woerter in THEMEN.items():
        if thema in slug and any(w in body_low for w in woerter):
            s += 3
    return s


def rendern(src, ziel, nummer, akt):
    with Image.open(src) as im:
        im = im.convert("RGB")
        ziel_ratio = 1600 / 760
        # deterministischer Ausschnitt: Zoom 1.00-1.35, Fokus wandert mit Nummer
        zoom = 1.0 + ((nummer * 37) % 36) / 100.0
        w = int(im.width / zoom)
        h = int(w / ziel_ratio)
        if h > im.height:
            h = im.height
            w = int(h * ziel_ratio)
        fx = ((nummer * 53) % 100) / 100.0
        fy = ((nummer * 29) % 100) / 100.0
        x = int((im.width - w) * fx)
        y = int((im.height - h) * fy)
        im = im.crop((x, y, x + w, y + h)).resize((1600, 760), Image.LANCZOS)
        r, g, b = AKT_FARBE[akt]
        kanäle = im.split()
        im = Image.merge("RGB", [kanäle[0].point(lambda v: min(255, int(v * r))),
                                 kanäle[1].point(lambda v: min(255, int(v * g))),
                                 kanäle[2].point(lambda v: min(255, int(v * b)))])
        im = ImageEnhance.Color(im).enhance(1.04)
        ziel.parent.mkdir(parents=True, exist_ok=True)
        im.save(ziel, "WEBP", quality=78)
        web = DOCS_IMG / ziel.name.replace("abschnitt-", f"{ziel.parent.name.replace('abschnitte-', '')}-abschnitt-")
        im.resize((800, 380), Image.LANCZOS).save(web, "WEBP", quality=75)
    return web


def main():
    quellen = pool()
    print(f"Pool: {len(quellen)} eindeutige Bilder")
    unterschriften = {}
    global_nutzung = Counter()
    for band in (4, 5):
        for track in ("pano", "aleph"):
            secs = abschnitte(band, track)
            nutzung = Counter()
            register = [f"# Register — Stimmungsbilder Band {band} {track.upper()}",
                        "", "Abschnitte: 280 · ein Bild je Abschnitt, eigener Ausschnitt "
                        "und Akt-Farbton; Quelle je Abschnitt unten (Pool: vorhandene "
                        "Stimmungs-/Referenzbilder + frische Band-4/5-Bilder).", "",
                        "| Abschnitt | Akt | Figuren | Ort | Quelle | Datei |",
                        "|---|---|---|---|---|---|"]
            unterschriften[f"band{band}-{track}"] = {}
            for n in range(1, 281):
                akt, body = secs[n]
                figuren = figuren_im_text(band, body)
                ort = ort_im_text(body)
                body_low = body.lower()
                # frische Akt-Bilder an den Akt-Anfang (erster Abschnitt des Akts)
                frisch = ROOT / f"bilder/stimmung-band45/band{band}-{track}-akt{akt}.webp"
                if n == (akt - 1) * 56 + 1 and frisch.exists():
                    src = frisch
                else:
                    src = max(quellen, key=lambda p: (
                        score(p, figuren, ort, band, track, akt, body_low)
                        - 7 * nutzung[p] - 1.5 * global_nutzung[p],
                        -hash(p.name) % 1000))
                nutzung[src] += 1
                global_nutzung[src] += 1
                ziel = ROOT / f"bilder/abschnitte-band{band}-{track}/abschnitt-{n:03d}.webp"
                rendern(src, ziel, n + band * 1000 + (0 if track == "pano" else 500), akt)
                namen = " und ".join(f.split()[0] for f in figuren[:3]) or (
                    "Mara" if track == "pano" else "Sela")
                caption = f"Abschnitt {n} · {namen} · {ort} — {erster_satz(body)}"
                unterschriften[f"band{band}-{track}"][str(n)] = caption
                register.append(
                    f"| {n} | {akt} | {', '.join(figuren) or '—'} | {ort} | "
                    f"`{src.relative_to(ROOT)}` | `bilder/abschnitte-band{band}-{track}/abschnitt-{n:03d}.webp` |")
            reg = ROOT / f"bilder/REGISTER-BAND{band}-{track.upper()}.md"
            reg.write_text("\n".join(register) + "\n", encoding="utf-8")
            print(f"Band {band} {track}: 280 Bilder, {len(nutzung)} verschiedene Quellen, "
                  f"max. {max(nutzung.values())}x dieselbe Quelle, Register {reg.name}")
    (ROOT / "tools/bildunterschriften-band45.json").write_text(
        json.dumps(unterschriften, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Bildunterschriften: tools/bildunterschriften-band45.json")


if __name__ == "__main__":
    main()
