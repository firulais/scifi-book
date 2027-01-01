#!/usr/bin/env python3
"""Geschätzte Lesezeit des Hauptwege je Akt, generisch aus dem Manuskript.

Regel (Rinaldo 2026-12-28): Wortzahl der 20 Default-Abschnitte je Akt
(Default-Pfad = erste Entscheidung), 190 Worte/Minute, gerundete Minuten,
als Schätzung gekennzeichnet. Gezählt werden Fließtext und Entscheidungstexte
(inkl. Wirkungen in eckigen Klammern), ohne Markdown-Marker, Pfeile und
Zielnummern. Keine Handzahlen: Bau-Programme rufen lesezeiten() auf.
"""
import re
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import wurf  # noqa: E402

WORTE_PRO_MINUTE = 190
ENTSCHEIDUNG = re.compile(
    r"^\*\*(?:\[(\d+)\]|\[Weiter → (\d+)\])\*\*\s*(.*?)(?:\s*→\s*(\d+))?$")


def _abschnitte(manuskript_dir):
    """{nr: (akt, body, [ziele])} aus akt1..5.md."""
    out = {}
    for akt in range(1, 6):
        text = wurf.ersetze_durch_text((Path(manuskript_dir) / f"akt{akt}.md").read_text(encoding="utf-8"))
        teile = re.split(r"^## (\d+)\s*$", text, flags=re.M)
        for i in range(1, len(teile), 2):
            body = teile[i + 1]
            ziele = []
            for zeile in body.splitlines():
                m = ENTSCHEIDUNG.match(zeile.strip())
                if m:
                    ziele.append(int(m.group(4) or m.group(2)))
            out[int(teile[i])] = (akt, body, ziele)
    return out


def _worte(body):
    zeilen = []
    for zeile in body.splitlines():
        m = ENTSCHEIDUNG.match(zeile.strip())
        zeilen.append(m.group(3) if m else zeile)
    text = " ".join(zeilen)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)  # Bilder zählen nicht
    text = text.replace("*", " ").replace("#", " ").replace("→", " ")
    return len([w for w in text.split() if re.search(r"[A-Za-zÄÖÜäöüß0-9]", w)])


def lesezeiten(manuskript_dir):
    """{akt: {"abschnitte": n, "worte": w, "minuten": m}} für den Hauptweg."""
    secs = _abschnitte(manuskript_dir)
    pfad, n = [], 1
    while n in secs and n not in pfad:
        pfad.append(n)
        ziele = secs[n][2]
        if not ziele:
            break
        n = ziele[0]
    out = {}
    for akt in range(1, 6):
        ns = [n for n in pfad if secs[n][0] == akt]
        worte = sum(_worte(secs[n][1]) for n in ns)
        out[akt] = {"abschnitte": len(ns), "worte": worte,
                    "minuten": round(worte / WORTE_PRO_MINUTE)}
    return out


def lesezeit_text(eintrag):
    """Einheitlicher Anzeigetext, z. B. für Akt-Überschrift und PDF-Aktanfang."""
    return (f"Hauptweg ca. {eintrag['minuten']} Min. Lesezeit "
            f"(Schätzung, {eintrag['abschnitte']} Abschnitte)")


if __name__ == "__main__":
    import sys
    root = Path(__file__).resolve().parent.parent
    for name, rel in [("Band 1 PanO", "band1/manuskript"),
                      ("Band 1 Shasvastii", "band1-shasvastii/manuskript"),
                      ("Band 2", "band2/manuskript"),
                      ("Band 3", "band3/manuskript")]:
        zeiten = lesezeiten(root / rel)
        print(name, " ".join(
            f"Akt{a}: {z['worte']} Worte, ca. {z['minuten']} Min."
            for a, z in zeiten.items()),
            f"| gesamt {sum(z['worte'] for z in zeiten.values())} Worte, "
            f"ca. {sum(z['minuten'] for z in zeiten.values())} Min.")
