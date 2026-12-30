#!/usr/bin/env python3
"""Zeitlinie-Abschnitt je Figur generisch erzeugen und in CHARAKTERBUCH.md eintragen.
Kanon nur als Reihenfolge (Konzept KONZEPT-ZEITLINIE.md), keine Jahre, keine Kanon-Figuren.
Idempotent: vorhandene **Zeitlinie:**-Zeilen werden ersetzt."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def generation(f):
    frak, rolle, nr = f["fraktion"], f["rolle"], f["nr"]
    besch = f.get("abschnitte", {}).get("Beschreibung", "")
    m = re.match(r"(\d{2})\b", besch)
    alter = int(m.group(1)) if m else None
    if "Shasvastii" in frak or "Combined" in frak:
        return ("außerhalb menschlicher Generationen: Der EI-Krieg ist kein Ereignis, "
                "sondern Dauerzustand; der Uprising ist für sie nur ein Riss im menschlichen Lager, "
                "den man nutzt, nicht betrauert")
    if "ALEPH" in frak:
        return "keine Generation: Auditinstanz über den Ereignissen, vom Paradiso-Krieg bis Sandtrap nur als Akte und Prüfung anwesend"
    if any(x in rolle for x in ["Dronbot", "Drones", "Dronbot", "Aibōt", "Pangguling", "Rui Shi", "Lù Duān", "Taigha", "Creatures"]):
        return ("ohne eigene Erinnerung an die großen Ereignisse; was Paradiso, "
                "Wotan und Uprising bedeuten, trägt die Crew, die sie wartet, füttert und beim Rufnamen ruft")
    if "JSA" in frak or "Shindenbutai" in frak:
        if nr in (47, 48, 49, 50, 53, 143, 145, 153) or (alter and alter >= 40):
            return "Uprising-Generation: vor drei Jahren dabei, als Japan sich von Yu Jing trennte; die Wunde ist frisch, und jede Uniform ist seither eine Aussage"
        return "Den Uprising vor drei Jahren aus der Ferne erlebt: über Familie, Küchentisch und Nachrichten; Shinju und Sandtrap sind die eigene Gegenwart"
    if "Yu Jing" in frak:
        return "Uprising-Generation auf der anderen Seite: Der Verlust Japans ist Dienstwunde und Akte, nicht Gründungsmythos"
    if "Nomad" in frak:
        if alter and alter >= 45:
            return "Wotan-Generation: Tore, Daten und Verrat als erlebte Geschichte der Nomads, nicht als Erzählung"
        return "Generation nach Wotan: B4ckd00r und Treason kennt sie aus Schiffsakten und Warnungen der Älteren, Sandtrap ist Gegenwart"
    if alter and alter >= 55:
        return "Generation vor dem Uprising: Paradiso-Krieg und Flamestrike als erlebte Dienst- und Nachrichtenzeit, Uprising als späterer Riss"
    if alter and alter <= 20:
        return "Paradiso und den Uprising aus Nachrichten und Familiengesprächen erlebt, die Gegenwart heißt Sandtrap"
    return ("Generation des Uprising als Nachrichtenlage: Paradiso-Krieg als Ausbildung, Dienstgerücht "
            "und Akte, Uprising aus den Nachrichten, Gegenwart nach Band 1 in Richtung Sandtrap")

def kreuzung(f):
    frak, nr = f["fraktion"], f["nr"]
    if "Shasvastii" in frak or "Combined" in frak:
        return ("Kreuzung: Infiltration während der Paradiso-Offensiven ist der Beruf; in Porto Azul "
                "kreuzt sich diese Zeitlinie mit Maras Team, ohne dass ein Großereignis daraus wird. "
                "Samen und Tarnung sind der Preis, den das EI verlangt.")
    if "JSA" in frak or "Shindenbutai" in frak:
        return ("Kreuzung: Vom Uprising führt ihre Linie nach Shinju und in den Sandtrap-Rahmen von "
                "Band 2; dort kreuzt sie Maras Kestrel-Team. Der Planet wird von uns nicht entschieden, "
                "nur die Menschen darin.")
    if "Nomad" in frak:
        return ("Kreuzung: Wotan und B4ckd00r sind die Tradition, in der Tore und Daten Währung sind; "
                "in Band 3 kreuzt sie auf der La Vuelta Maras Weg, Yara Solano ist die Tür aus Band 1.")
    if "Kestrel" in frak or "Kestrel" in f["rolle"]:
        return ("Kreuzung: Neue Sektor-Armee im Sandtrap-Rahmen auf Shinju; ihre Linie kreuzt in Band 2 "
                "die Shindenbutai und Mara, die befohlen kommt, nicht eingeladen.")
    if "Haqqislam" in frak:
        return ("Kreuzung: Silk und Klinik sind ihre Zeitlinie: Verwundete des Paradiso-Kriegs, "
                "Resurrection als Rechnung, in Porto Azul als Schmuggel, Schuld und Behandlung.")
    if "O-12" in frak or "ALEPH" in frak:
        return ("Kreuzung: Ordnung über den Blöcken, von Paradiso bis Sandtrap; sie kreuzt unsere "
                "Figuren als Beobachterin, Audit und Akte, nie als handelnde Kanon-Figur.")
    if "Ariadna" in frak:
        return "Kreuzung: Dawn und das Abgeschnittensein sind ihre Herkunft; in der Sphere kreuzt sie Porto Azul als Verbindung, nicht als Großereignis."
    if "Tohaa" in frak:
        return "Kreuzung: Der Krieg gegen das EI ist ihre Zeitlinie; sie kreuzt die Menschen als Verbündete mit eigenem Preis, nicht als Erklärung."
    if nr <= 46:
        return ("Kreuzung: Porto Azul auf Acontecimento, Gegenwart nach Uprising und Paradiso-Offensiven, "
                "vor Band 2. Cube, Silk und Klinik bestimmen, wer stirbt und wer eine Rechnung bekommt.")
    return ("Kreuzung: Verstärkung in den Missionen der Bände; ihre Anwesenheit im Roman ist die "
            "Statisten-Gruppe, ihre Zeitlinie kreuzt die benannten Figuren am Tisch, nicht im Kanon.")

def erlebt(f):
    frak = f["fraktion"]
    if "Shasvastii" in frak or "Combined" in frak:
        return "Erlebt/erinnert: Combined-Army-Krieg und Paradiso als Einsatzraum, Flamestrike als menschliche Politik nebenbei, Gegenwart als Samenwache und Tarnung."
    if "JSA" in frak or "Shindenbutai" in frak:
        return "Erlebt/erinnert: Uprising als frische Wunde oder Nachricht am Küchentisch, Third Offensive als Druck von außen, Sandtrap auf Shinju als eigene Gegenwart."
    if "Nomad" in frak:
        return "Erlebt/erinnert: Strikezone Wotan und B4ckd00r als Schiffs- und Familiengeschichte, Treason als Warnung, Gegenwart auf Nomads-Routen."
    if "Yu Jing" in frak:
        return "Erlebt/erinnert: Uprising als Verlust, Wotan als Tor und Akte, Gegenwart als Schatten über Shinju und Porto Azul."
    return ("Erlebt/erinnert: Paradiso-Krieg als Ausbildung, Gerücht und Akte, Flamestrike und Wotan aus "
            "Nachrichten, Uprising als Riss in der Sphere, Gegenwart in Porto Azul beziehungsweise Shinju.")

def zeitlinie_text(f):
    return f"{generation(f)}. {erlebt(f)} {kreuzung(f)}"

def main():
    figuren = json.loads((ROOT / "tools/hoerbuch/figuren.json").read_text(encoding="utf-8"))
    texte = {f["nr"]: zeitlinie_text(f) for f in figuren}
    p = ROOT / "charakterbuch/CHARAKTERBUCH.md"
    text = p.read_text(encoding="utf-8")
    teile = re.split(r"(?m)(?=^## \d+\. )", text)
    n = 0
    for i, teil in enumerate(teile):
        m = re.match(r"## (\d+)\. ", teil)
        if not m or int(m.group(1)) not in texte:
            continue
        nr = int(m.group(1))
        zeile = f"**Zeitlinie:** {texte[nr]}"
        if re.search(r"(?m)^\*\*Zeitlinie:\*\*.*$", teil):
            teil = re.sub(r"(?m)^\*\*Zeitlinie:\*\*.*$", zeile, teil, count=1)
        elif "**Freizeit:**" in teil:
            teil = teil.replace("**Freizeit:**", zeile + "\n\n**Freizeit:**", 1)
        elif "**Prompt-Profil" in teil:
            teil = teil.replace("**Prompt-Profil", zeile + "\n\n**Prompt-Profil", 1)
        else:
            teil = teil.rstrip() + "\n\n" + zeile + "\n"
        teile[i] = teil; n += 1
    p.write_text("".join(teile), encoding="utf-8")
    print(f"Zeitlinie in CHARAKTERBUCH.md: {n} Figuren")

if __name__ == "__main__":
    main()
