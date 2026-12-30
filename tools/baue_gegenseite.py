#!/usr/bin/env python3
"""Gegenseiten Band 2 und 3 als Webseiten (roman2-shindenbutai.html, roman3-nomads.html).
Quelle: band<N>/manuskript-<seite>/akt1-5.md. Bilder erscheinen, sobald sie da sind. Noch ohne Hörbuch."""
import re
from pathlib import Path

import baue_html as H

SEITEN = {
    2: ("shindenbutai", "Shindenbutai", "Paper Flag — No Return Address",
        "Rin Hoshino trägt die Feldpost eines Staates, den niemand anerkennt. 280 Abschnitte in fünf Akten. "
        "Die andere Seite zu Band 2 — sie verrät Handlung.",
        "titel-paper-flag", "Mara Voss und Akari Tanabe auf Shinju"),
    3: ("nomads", "Nomads", "Two Lieutenants — The Fifteenth",
        "Die Liste aus der Sicht derer, die darauf stehen. 280 Abschnitte in fünf Akten. "
        "Die andere Seite zu Band 3 — sie verrät Handlung.",
        "titel-two-lieutenants", "Die Liste auf dem Tisch an Bord der La Vuelta"),
}
ZEILE = re.compile(r"^\*\*(?:\[(\d+)\]|\[Weiter → (\d+)\])\*\*\s*(.*?)(?:\s*→\s*(\d+))?$")


def seite_bauen(band):
    seite, name, titel, unter, bild, alt = SEITEN[band]
    rel = f"band{band}/manuskript-{seite}"
    haupt = H.haupttrack(band, seite)
    assert len(haupt) == 100, (band, len(haupt))
    akte = []
    for nr in range(1, 6):
        text = (H.ROOT / rel / f"akt{nr}.md").read_text(encoding="utf-8")
        akt_titel = H.akt_titel(nr, text.splitlines()[0])
        teile = re.split(r"^## (\d+)\s*$", text, flags=re.M)
        kopf = "\n".join(teile[0].splitlines()[1:]).strip()
        abschnitte = []
        for i in range(1, len(teile), 2):
            n, wahl, rest = int(teile[i]), [], []
            for zeile in teile[i + 1].splitlines():
                m = ZEILE.match(zeile.strip())
                if m:
                    wahl.append((int(m.group(4) or m.group(2)), m.group(3) or "Weiter"))
                else:
                    rest.append(zeile)
            liste = "".join(f'<li><a href="#abschnitt-{z}" data-abschnitt="abschnitt-{z}">'
                            f"{H.inline(l)} → Abschnitt {z}</a></li>" for z, l in wahl)
            web = f"assets/img/band{band}-{seite}-abschnitt-{n:03d}.webp"
            szene = ""
            if (H.ROOT / "docs" / web).exists():
                szene = H.figure(web, f"Abschnitt {n}").replace("<figure", '<figure class="szene"', 1)
            abschnitte.append(H.details(
                H.abschnitt_titel(n, haupt),
                szene + H.md_html("\n".join(rest)) + (f'<ul class="entscheidungen">{liste}</ul>' if wahl else ""),
                id_=f"abschnitt-{n}"))
        akte.append(H.details(H.esc(akt_titel) + H.lesezeit_span(rel, nr),
                              H.md_html(kopf) + "".join(abschnitte) + H.pseudo_mission(band, nr),
                              offen=(nr == 1)))
    inhalt = (H.figure(f"assets/img/{bild}.webp", alt)
              + '<p><button id="weiterlesen" type="button" hidden>Weiterlesen, wo du warst</button></p>'
              + '<div class="lesespalte">' + "".join(akte) + "</div>")
    datei = f"roman{band}-{seite}.html"
    (H.ROOT / "docs" / datei).write_text(
        H.seite(titel, unter, inhalt, datei, reihe=f"Band {band} · {name}"), encoding="utf-8")


def main():
    for band in SEITEN:
        seite_bauen(band)


if __name__ == "__main__":
    main()
