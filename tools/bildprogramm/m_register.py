"""Ergebnis festhalten: Laufprotokoll, bei der Gegenseite zusätzlich die Status-Spalte."""
import datetime, re
from gemeinsam import ROOT, config, zellen, als_programm

KOPF = ("# Laufprotokoll Bildprogramm\n\n| Datum | Satz | Abschnitt | Prompt-Quelle | Modell | Buzz (geschätzt) "
        "| Referenzen | Datei | Prompt |\n|---|---|---:|---|---|---:|---|---|---|\n")


def run(a):
    heute = datetime.date.today().isoformat()
    prot = ROOT / "bilder/LAUF-BILDPROGRAMM.md"
    if not prot.exists():
        prot.write_text(KOPF, encoding="utf-8")
    b, p = a["bild"], a["prompt"]
    refs = ", ".join(r["name"] for r in a.get("referenzen", [])) or "-"
    prompt = " ".join(p["text"].split()).replace("|", "/")
    with prot.open("a", encoding="utf-8") as f:
        f.write(f"| {heute} | {a['satz']} | {a['nummer']} | {p['quelle']} | {b['modell']} | "
                f"{b['buzz_geschaetzt']} | {refs} | `{b['datei']}` | {prompt} |\n")
    register = ROOT / config()["saetze"][a["satz"]]["register"]
    zeilen = register.read_text(encoding="utf-8").split("\n")
    kopf = next((z for z in zeilen if z.startswith("| Abschnitt")), "")
    if zellen(kopf)[-1:] == ["Status"]:
        for i, z in enumerate(zeilen):
            if re.match(rf"\|\s*{a['nummer']}\s*\|", z):
                teile = z.rstrip().rstrip("|").split("|")
                teile[-1] = f" generiert {heute} (lokal) "
                zeilen[i] = "|".join(teile) + "|"
        register.write_text("\n".join(zeilen), encoding="utf-8")


if __name__ == "__main__":
    als_programm(run)
