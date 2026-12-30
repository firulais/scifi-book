#!/usr/bin/env python3
"""Ein Befehl baut alle Bände als Web: python3 tools/baue.py

Aus den .md-Quellen entstehen docs/*.html und docs/assets/{style.css,app.js}.
Bilder: veröffentlichte WebP in docs/assets/img gelten und werden benutzt;
Quellbilder unter bilder/ sind nicht im Repository und werden nur gebraucht,
wenn ein Bild in docs/ noch fehlt (dann meldet der Bau den Namen).
Startseite: STARTSEITE.md. Charaktere: tools/baue_html.py.
Nicht hier: PDF und Hörbuch (siehe UEBERGABE.md, Punkt 5) und die
Hörbuch-Spieler-Seiten docs/hoerbuch*.html (Audio-Bau, tools/hoerbuch/).
Abhängigkeit: Pillow.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "band1-shasvastii"))
sys.path.insert(0, str(ROOT / "band2"))
sys.path.insert(0, str(ROOT / "band3"))


def schritt(name, fn):
    print(f"== {name}")
    fn()


def main():
    import baue_html
    schritt("Band 1 + Startseite + Assets", baue_html.main)

    import baue_shasvastii
    schritt("Band 1 Shasvastii", baue_shasvastii.baue_web)

    import baue_html_band2
    schritt("Band 2", baue_html_band2.main)

    import baue_html_band3
    schritt("Band 3", baue_html_band3.main)

    import baue_band45
    schritt("Band 4", lambda: baue_band45.baue(4, web_only=True))
    schritt("Band 5", lambda: baue_band45.baue(5, web_only=True))

    import baue_zeitlinie
    schritt("Zeitlinie", baue_zeitlinie.main)

    import baue_spielkarten
    schritt("Spielkarten Osshae/Orbit", baue_spielkarten.baue_web)
    # Mara/Denis/Lina nach Osshae-Schema überschreibt die alte Mara-Karte
    import baue_spielkarten_schema
    schritt("Spielkarten Mara/Denis/Lina", baue_spielkarten_schema.baue_web)

    # Hörbuch-Seiten laden nav.js statt app.js: dort dasselbe Menü anhängen
    nav = ROOT / "docs/assets/nav.js"
    marke = "// Buch-Menü (Handy)"
    alt = nav.read_text(encoding="utf-8").split(marke)[0].rstrip("\n")
    nav.write_text(alt + "\n\n" + (ROOT / "tools/menue.js").read_text(encoding="utf-8"), encoding="utf-8")

    # Galerie liest die fertigen Seiten, läuft als eigenes Skript
    print("== Galerie")
    subprocess.run([sys.executable, str(ROOT / "tools/baue_galerie.py")],
                   check=True, cwd=ROOT)
    print("Web gebaut: docs/")


if __name__ == "__main__":
    main()
