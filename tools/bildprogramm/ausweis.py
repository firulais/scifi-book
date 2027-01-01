"""Ausweisbilder (quadratisch, Kopf und Schultern) für alle Figuren der Romane.
Ohne --echt kostet nichts. Nutzt m_bild.py und config.json. Committet nie."""
import argparse, re, shutil, sys, unicodedata
from gemeinsam import ARBEIT, ROOT, config, lade, speichere
import m_bild

NEU_MACHEN = {"denis-adeyemi", "lina-park"}  # vorhandene, misslungene Bilder
TITEL = r"^(Dr\.|Pater|Hauptmann|Hauptmännin|Oberst|Oberstin|Generalin|Sergeant|Leutnant) +"
ZIEL = "bilder/spielkarten"


def slug(name):
    n = re.split(r",| \(", name)[0]
    n = re.sub(TITEL, "", n).lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        n = n.replace(a, b)
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", n).strip("-")


def figuren():
    buch = (ROOT / "charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8")
    teile = re.split(r"(?m)^## (\d+)\. (.+)$", buch)
    for i in range(1, len(teile), 3):
        nr, name, rumpf = int(teile[i]), teile[i + 1].strip(), teile[i + 2]
        profil = re.search(r"\*\*Prompt-Profil:\*\*\s*(.+)", rumpf)
        profil = re.sub(r"\s*Full body.*$", "", profil.group(1)) if profil else ""
        yield {"nr": nr, "name": name, "slug": slug(name), "profil": profil.strip()}


def romantext():
    return "\n".join(p.read_text(encoding="utf-8")
                     for p in sorted(ROOT.glob("band*/manuskript*/**/*.md")))


def kommt_vor(f, text, alle):
    """Voller Name, sonst Vor- oder Nachname, wenn er nur einer Figur gehört."""
    kurz = re.sub(TITEL, "", re.split(r",| \(", f["name"])[0]).strip()
    ohne_spitz = re.sub(r" ?[„\"'][^“\"']+[“\"'] ?", " ", kurz).strip()
    formen = [kurz, ohne_spitz]
    for teil in ohne_spitz.split():
        if len(teil) > 2 and sum(teil in g["name"].split() for g in alle) == 1:
            formen.append(teil)
    return any(re.search(rf"(?<!\w){re.escape(x)}(?!\w)", text) for x in formen if x)


def referenz_ganz(datei):
    """Ganzes Figurenbild als PNG, ohne Zuschnitt (quadratisch wird erst das Ergebnis)."""
    from PIL import Image
    ziel = ARBEIT / "ref" / ((ROOT / datei).stem + "-ganz.png")
    ziel.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(ROOT / datei) as bild:
        bild.convert("RGB").save(ziel, "PNG")
    return ziel


def prompt(f):
    return ("Quadratisches Ausweisbild wie ein Dienstausweis-Foto. Genau eine Figur, einmal, "
            "Kopf und Schultern, Gesicht mittig, Blick in die Kamera, ruhiger einfarbiger Hintergrund. "
            "Gesicht, Haare, Kleidung und Zeichenstil wie im Referenzbild. Das Referenzbild kann ein "
            "Blatt mit mehreren Ansichten sein: keine Ansichten, Kästchen oder Farbfelder übernehmen. "
            "Bei Wesen oder Maschinen ohne Kopf das Wesen mittig und groß. "
            f"Figur: {f['name']}. {f['profil']} Kinder altersgerecht als Kinder. "
            "Keine Schrift, keine Logos, keine Markenzeichen.")


def quadrat(pfad):
    from PIL import Image
    with Image.open(pfad) as bild:
        b, h = bild.size
        s = min(b, h)
        links, oben = (b - s) // 2, int((h - s) * 0.15)
        klein = bild.convert("RGB").crop((links, oben, links + s, oben + s))
    klein.save(pfad, "WEBP", quality=config()["webp_qualitaet"])


def bogen(liste):
    from PIL import Image, ImageDraw
    da = [f for f in liste if (ROOT / ZIEL / f"{f['slug']}-ausweis.webp").exists()]
    for seite in range(0, len(da), 40):
        blatt = Image.new("RGB", (8 * 240, 5 * 260), "white")
        stift = ImageDraw.Draw(blatt)
        for i, f in enumerate(da[seite:seite + 40]):
            x, y = (i % 8) * 240, (i // 8) * 260
            with Image.open(ROOT / ZIEL / f"{f['slug']}-ausweis.webp") as bild:
                blatt.paste(bild.convert("RGB").resize((240, 240)), (x, y))
            stift.text((x + 4, y + 244), f"{f['nr']} {f['slug']}", fill="black")
        ARBEIT.mkdir(parents=True, exist_ok=True)
        blatt.save(ARBEIT / f"ausweis-bogen-{seite // 40 + 1}.jpg", quality=85)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--echt", action="store_true", help="Bilder erzeugen (kostet Buzz)")
    p.add_argument("--probe", type=int, help="nur N Figuren")
    p.add_argument("--max-buzz", type=int, default=500)
    p.add_argument("--nur", type=int, nargs="+", help="Figurennummern")
    p.add_argument("--neu", action="store_true", help="mit --nur: vorhandenes Bild ersetzen")
    o = p.parse_args(argv)
    if o.neu and not o.nur:
        sys.exit("--neu nur zusammen mit --nur.")
    alle = list(figuren())
    text = romantext()
    if not text:
        sys.exit("Keine Manuskripte gefunden.")
    imroman = [f for f in alle if kommt_vor(f, text, alle)]
    merker = ARBEIT / "ausweis"
    offen = []
    for f in (alle if o.nur else imroman):
        if o.nur and f["nr"] not in o.nur:
            continue
        ziel = ROOT / ZIEL / f"{f['slug']}-ausweis.webp"
        ersetzt = f["slug"] in NEU_MACHEN and not (merker / f"{f['nr']:03d}.fertig").exists()
        if not ziel.exists() or ersetzt or o.neu:
            offen.append(f)
    offen = offen[: o.probe] if o.probe is not None else offen
    je = config()["buzz_je_bild"]
    print(f"Figuren in den Romanen: {len(imroman)} von {len(alle)}. "
          f"Offen in diesem Lauf: {len(offen)}, geschätzt {len(offen) * je} Buzz.")
    ARBEIT.mkdir(parents=True, exist_ok=True)
    (ARBEIT / "ausweis-liste.txt").write_text(
        "".join(f"{f['nr']}\t{f['name']}\n" for f in offen), encoding="utf-8")
    (ARBEIT / "ausweis-nicht-gefunden.txt").write_text(
        "".join(f"{f['nr']}\t{f['name']}\n" for f in alle if f not in imroman), encoding="utf-8")
    if not o.echt:
        print("Probelauf, kein Bild. Liste: arbeit/ausweis-liste.txt")
        return 0

    m_bild.als_png = referenz_ganz
    buzz = folge = abgelehnt = fehler = 0
    for f in offen:
        if buzz + je > o.max_buzz:
            print(f"Grenze {o.max_buzz} Buzz erreicht.")
            break
        stand = merker / f"{f['nr']:03d}.json"
        rel = f"{ZIEL}/{f['slug']}-ausweis.webp"
        ziel, alt = ROOT / rel, ARBEIT / "alt" / f"{f['slug']}-ausweis.webp"
        roh = ARBEIT / "roh" / f"ausweis-{f['nr']:03d}"
        if o.neu:
            stand.unlink(missing_ok=True)
            shutil.rmtree(roh, ignore_errors=True)
        a = lade(stand) if stand.exists() else {}
        if a.get("abgelehnt"):
            print(f"[{f['nr']}] übersprungen: Prompt wurde abgelehnt")
            continue
        a.update({"satz": "ausweis", "nummer": f["nr"], "muse2": True,
                  "abschnitt": {"datei": rel}, "prompt": {"quelle": "ausweis", "text": prompt(f)},
                  "referenzen": [{"name": f["name"], "datei": f"docs/assets/img/figur-{f['nr']:02d}-1.webp"}]})
        sichern = lambda: speichere(stand, {k: v for k, v in a.items() if k != "_sichern"})
        a["_sichern"] = sichern
        if ziel.exists():
            alt.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(ziel, alt)
        try:
            m_bild.run(a)
            quadrat(ziel)
        except Exception as e:
            if alt.exists() and not ziel.exists():
                shutil.copy(alt, ziel)
            fehler += 1
            folge += 1
            print(f"[{f['nr']} {f['name']}] FEHLER: {e}")
            if isinstance(e, m_bild.Unklar):
                buzz += je
            if isinstance(e, m_bild.Abgelehnt):
                a["abgelehnt"] = True
                abgelehnt += 1
            sichern()
            if isinstance(e, m_bild.Gesperrt) or abgelehnt >= 3 or folge >= 3:
                print("Stopp. Ursache siehe oben.")
                break
            continue
        folge = 0
        buzz += je
        stand.unlink(missing_ok=True)
        merker.mkdir(parents=True, exist_ok=True)
        (merker / f"{f['nr']:03d}.fertig").write_text("ok", encoding="utf-8")
        print(f"[{f['nr']} {f['name']}] ok: {rel}")
        bogen(imroman)
    bogen(imroman)
    print(f"Fertig. Ca. {buzz} Buzz, {fehler} Fehler. Prüfen: arbeit/ausweis-bogen-*.jpg")
    return 1 if fehler else 0


if __name__ == "__main__":
    for strom in (sys.stdout, sys.stderr):
        strom.reconfigure(errors="replace")
    sys.exit(main())
