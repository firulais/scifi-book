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
import re
import shutil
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


def hoerbuch_daten_bereinigen():
    """Hörbuch-Seiten werden nicht neu gebaut: interne Felder in ihren Daten entfernen."""
    import json
    import re
    import leserfassung
    for p in (ROOT / "docs").glob("hoerbuch*.html"):
        s = p.read_text(encoding="utf-8")
        m = re.search(r"const DATEN = ", s)
        if not m:
            continue
        daten, ende = json.JSONDecoder().raw_decode(s, m.end())
        liste = daten.get("figuren")
        if not liste:
            continue
        leserfassung.figuren(list(liste.values()) if isinstance(liste, dict) else liste)
        neu = json.dumps(daten, ensure_ascii=False).replace("</", "<\\/")
        neu = neu.replace("EI-Stimme (namenlos, begründet)", "EI-Stimme")
        p.write_text(s[:m.end()] + neu + s[ende:], encoding="utf-8")


def hoerbuch_ton():
    """Hörbuch-Seiten auf die Audio-Repos umstellen (baende/bandNN/band.json)."""
    import pfade
    for p in (ROOT / "docs").glob("hoerbuch*.html"):
        s = p.read_text(encoding="utf-8")
        t = pfade.ton_umstellen(s, p.name)
        if t != s:
            p.write_text(t, encoding="utf-8")


SERIE = "Playable Books Human Sphere"


def markdown_reste():
    """Stehengebliebene **fett**-Zeichen im sichtbaren Text in <strong> wandeln."""
    for p in (ROOT / "docs").glob("*.html"):
        s = p.read_text(encoding="utf-8")
        teile = re.split(r"(<script\b.*?</script>|<style\b.*?</style>|<[^>]*>)", s, flags=re.S)
        for i in range(0, len(teile), 2):
            teile[i] = re.sub(r"\*\*([^*\n]+?)\*\*", r"<strong>\1</strong>", teile[i])
        t = "".join(teile)
        if t != s:
            p.write_text(t, encoding="utf-8")


def serientitel():
    """Kopfzeile und Fenstertitel tragen den Serientitel, nie den Titel eines Bands."""
    for p in (ROOT / "docs").glob("*.html"):
        s = p.read_text(encoding="utf-8")
        t = re.sub(r'(<a class="marke" href="index.html">)[^<]*</a>', rf"\g<1>{SERIE}</a>", s)
        t = re.sub(r"— Open or Burn</title>", f"— {SERIE}</title>", t)
        if t != s:
            p.write_text(t, encoding="utf-8")


def main():
    from figuren_aus_buch import angleichen
    angleichen()

    import baue_html
    schritt("Band 1 + Startseite + Assets", baue_html.main)

    import baue_shasvastii
    schritt("Band 1 Shasvastii", baue_shasvastii.baue_web)

    import baue_html_band2
    schritt("Band 2", baue_html_band2.main)

    import baue_html_band3
    schritt("Band 3", baue_html_band3.main)

    import baue_gegenseite
    schritt("Gegenseite Band 2 und 3", baue_gegenseite.main)

    import baue_band45
    schritt("Band 4", lambda: baue_band45.baue(4, web_only=True))
    schritt("Band 5", lambda: baue_band45.baue(5, web_only=True))

    import baue_zeitlinie
    schritt("Zeitlinie", baue_zeitlinie.main)

    import baue_spielkarten
    schritt("Spielkarten Osshae/Orbit", baue_spielkarten.baue_web)
    # Mara/Denis/Lina nach Osshae-Schema überschreibt die alte Mara-Karte
    import baue_spielkarten_schema
    schritt("Spielkarten Denis/Lina", baue_spielkarten_schema.baue_web)
    import baue_karten
    schritt("Spielkarten neues Design", baue_karten.baue_web)

    # Hörbuch-Seiten laden nav.js statt app.js: dort dasselbe Menü anhängen
    nav = ROOT / "docs/assets/nav.js"
    marke = "// Buch-Menü (Handy)"
    alt = nav.read_text(encoding="utf-8").split(marke)[0].rstrip("\n")
    nav.write_text(alt + "\n\n" + (ROOT / "tools/menue.js").read_text(encoding="utf-8"), encoding="utf-8")

    hoerbuch_daten_bereinigen()
    hoerbuch_ton()

    serientitel()
    markdown_reste()

    import hinweis
    hinweis.web()
    import aktseite
    aktseite.web()

    import stand
    stand.links_aktualisieren()

    # Ein Syntaxfehler in app.js schaltet Menü, Wahlen und Spielstand ab: abbrechen
    if shutil.which("node"):
        for js in sorted((ROOT / "docs/assets").glob("*.js")):
            if subprocess.run(["node", "--check", str(js)]).returncode:
                sys.exit(f"FEHLER: {js.name} ist kaputt. Nicht veröffentlichen.")

    # Galerie liest die fertigen Seiten, läuft als eigenes Skript
    print("== Galerie")
    subprocess.run([sys.executable, str(ROOT / "tools/baue_galerie.py")],
                   check=True, cwd=ROOT)

    import zaehler
    zaehler.main()
    import baue_figuren
    baue_figuren.main()
    print("Web gebaut: docs/")


if __name__ == "__main__":
    main()
