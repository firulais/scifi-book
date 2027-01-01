#!/usr/bin/env python3
"""Alle PDFs nach docs/pdf bauen. Schreibt keine .md-Dateien. Danach: python3 tools/baue.py"""
import json, shutil, subprocess, sys, traceback
from pathlib import Path

# Windows liest Dateien sonst nicht als UTF-8
if not sys.flags.utf8_mode:
    sys.exit(subprocess.call([sys.executable, "-X", "utf8", __file__, *sys.argv[1:]]))

ROOT = Path(__file__).resolve().parent.parent
for d in ["tools", "tools/army", "band2", "band3", "band1-shasvastii"]:
    sys.path.insert(0, str(ROOT / d))
import stand
from pypdf import PdfReader
import baue_drei_buecher as b1
import baue_band2, baue_band3, baue_band45, baue_shasvastii
import baue_spielkarten as karten1
import baue_spielkarten_schema as karten2


def ablegen(pfad):
    ziel = stand.PDFDIR / Path(pfad).name
    if Path(pfad).resolve() != ziel.resolve():
        shutil.move(pfad, ziel)
    return ziel.name


# QR-Bilder für die PDFs liegen nicht im Repository: aus den Listen erzeugen
import listen_design
for f in sorted(ROOT.glob("band[1-5]/LISTEN.json")):
    listen_design.qr_dateien(json.loads(f.read_text(encoding="utf-8"))["listen"])

fertig, fehler = [], []


def versuche(name, schritt):
    """Ein Fehler bei einem PDF hält die anderen nicht auf."""
    try:
        schritt()
    except Exception as e:
        traceback.print_exc()
        fehler.append(f"{name}: {type(e).__name__}: {e}")


def band1_roman():
    a = b1.roman_sections()
    fertig.append(ablegen(b1.build_roman({n: b1.roman_caption(n, *a[n]) for n in sorted(a)})))


def shasvastii():
    akte, entscheidungen = baue_shasvastii.lese_manuskript()
    caps, _ = baue_shasvastii.unterschriften(akte)
    _, fehlend, _ = baue_shasvastii.bilder_bereitstellen()
    fertig.append(ablegen(baue_shasvastii.baue_pdf(akte, set(baue_shasvastii.haupttrack(entscheidungen)), caps, fehlend)))


def band45(band):
    for p in baue_band45.baue(band)[1]:
        fertig.append(p.name)
        for doppel in (ROOT / f"band{band}" / p.name, ROOT / f"missionsbuch-band{band}" / p.name):
            doppel.unlink(missing_ok=True)


versuche("Band 1 Roman", band1_roman)
versuche("Band 1 Missionsbuch", lambda: fertig.append(ablegen(b1.build_missions())))
versuche("Charakterbuch", lambda: fertig.append(ablegen(b1.build_characters({}))))
versuche("Band 1 Shasvastii", shasvastii)
for f in [baue_band2.build_roman2, baue_band2.build_missions2, baue_band3.build_roman3, baue_band3.build_missions3]:
    versuche(f.__name__, lambda: fertig.append(ablegen(f())))
for band in (4, 5):
    versuche(f"Band {band}", lambda: band45(band))
for modul, quelle_ in [(karten1, karten1.figuren_felder), (karten2, karten2.daten)]:
    for name in modul.FIGUREN:
        def karte():
            daten = quelle_()
            f = daten[name][1] if isinstance(daten[name], tuple) else daten[name]
            ziel = stand.PDFDIR / modul.PDFS[modul.slug(name)]
            modul.karte_pdf(name, f, ziel)
            fertig.append(ziel.name)
        versuche(f"Spielkarte {name}", karte)

# Nicht neu gebaute PDFs behalten ihren alten Eintrag
werte = json.loads(stand.DATEI.read_text(encoding="utf-8")) if stand.DATEI.exists() else {}
for n in fertig:
    p = stand.PDFDIR / n
    werte[n] = {"seiten": len(PdfReader(str(p)).pages),
                "mb": f"{p.stat().st_size / 1e6:.1f}".replace(".", ","), "zeit": stand.JETZT}
stand.DATEI.write_text(json.dumps(werte, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
def neue_karten():
    import baue_karten  # Karten im neuen Design, ergänzen STAND.json selbst
    baue_karten.main()


versuche("Spielkarten (neues Design)", neue_karten)
for c in ["tools/img-cache", "spielkarten-probe/pdf-cache", "band1-shasvastii/.pdf-bild-cache"]:
    shutil.rmtree(ROOT / c, ignore_errors=True)
for png in (ROOT / "docs/assets/qr").glob("*.png"):
    png.unlink()
for n, e in werte.items():
    print(n, e["seiten"], e["mb"])
if fehler:
    print("\nNICHT gebaut:")
    for f in fehler:
        print("  -", f)
    sys.exit(1)
