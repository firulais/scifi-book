"""Abschnittstext aus der Akt-Datei, ohne Überschriften, Wahlzeilen und Erklärblöcke."""
import re
from gemeinsam import ROOT, Fehler, config, als_programm


def run(a):
    ordner = ROOT / config()["saetze"][a["satz"]]["manuskript"]
    akt = ordner / f"akt{a['abschnitt']['akt']}.md"
    if not akt.exists():
        raise Fehler(f"Akt-Datei fehlt: {akt}")
    s = akt.read_text(encoding="utf-8")
    m = re.search(rf"^##\s+0*{a['nummer']}\b[^\n]*\n(.*?)(?=^##?\s|\Z)", s, re.M | re.S)
    if not m:
        raise Fehler(f"Abschnitt {a['nummer']} nicht in {akt.name}")
    zeilen = [z for z in m.group(1).splitlines()
              if not re.match(r"\s*(>|\[|[-*]\s*\[|→|---|###|\*\*(Weiter|Wenn))", z)]
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(zeilen)).strip()
    if len(text) < 40:
        raise Fehler("Abschnittstext ist leer")
    a["text"] = text[:6000]


if __name__ == "__main__":
    als_programm(run)
