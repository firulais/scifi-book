#!/usr/bin/env python3
"""Textdatei für eine Spielkarte erzeugen (charakterbuch/karten/<figur>.md).

  python tools/karten/neue_karte.py "Esteban Ibarra"     eine Figur
  python tools/karten/neue_karte.py --liste              welche Figuren gehen
  python tools/karten/neue_karte.py --alle               alle noch fehlenden
  Zusätze: --bauen (Webkarte gleich bauen), --pdf (dazu das PDF), --neu (vorhandene Datei überschreiben), --ohne-deepseek

Werte, Waffen und Reichweiten kommen ausschließlich aus den offiziellen
Army-Daten (werden nach quellen/army/ geladen, nicht ins Git). DeepSeek
schreibt nur zwei kurze Sätze ohne Zahlen und ohne Regeln
(Schlüssel: Umgebungsvariable DEEPSEEK_API_KEY). Ohne Schlüssel gibt es
Standardsätze. Die Regelerklärungen sind feste Bausteine aus diesem Programm.
"""
import json
import os
import re
import subprocess
import sys
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/army"))
from baue_listen import decode_list, fraktion, metadata  # noqa: E402

ZIEL = ROOT / "charakterbuch/karten"
BILDER = ROOT / "bilder/spielkarten"
WAFFENBILD = {"Combi Rifle": "waffe-combi-rifle", "Pistol": "waffe-pistole",
              "Assault Pistol": "waffe-assault-pistol", "Missile Launcher": "waffe-missile-launcher"}


def slug(text):
    t = text.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss"), ("ø", "o")):
        t = t.replace(a, b)
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def zoll(cm):
    return int(round(cm / 2.5))


# ---------- Wer spielt welche Army-Einheit? ----------
def figuren():
    """Name -> (Nummer, Fraktion, Auswahl aus dem Army-Code)."""
    slots = json.loads((ROOT / "charakter-sheets/slot-zuordnung.json").read_text(encoding="utf-8"))
    listen = {}
    for b in range(1, 6):
        for l in json.loads((ROOT / f"band{b}/LISTEN.json").read_text(encoding="utf-8"))["listen"]:
            listen[l["name"]] = l
    out = {}
    for s in sorted(slots, key=lambda s: (s["band"], s["mission"], s["punkte"])):
        l = listen[s["liste"]]
        d = decode_list(l["code"])
        opts = [o for g in d["groups"] for o in g["options"]]
        if s["band"] == 3 and s["team"] == "Liste" and len(opts) >= 14:
            opts = opts[:13] + [opts[-1]] + opts[13:-1]  # Ruth steht im Code am Ende
        for m, o in zip(s["mitglieder"], opts):
            name = re.sub(r" \(.*\)$", "", m["name"]).split(",")[0]
            name = re.sub(r"^(Hauptmann|Oberstin|Oberst|Generalin|Kommandantin|Pater|Dr\.) ", "", name)
            out.setdefault(name, (m["nr"], d["faction"], o))
    return out


# ---------- Army-Daten einer Auswahl ----------
def daten(fid, wahl):
    meta = metadata()
    fac = fraktion(fid)
    unit = next(u for u in fac["units"] if u["id"] == wahl["unit"])
    pg = next(p for p in unit["profileGroups"] if p["id"] == wahl["profileGroup"])
    opt = next(o for o in pg["options"] if o["id"] == wahl["option"])
    prof = pg["profiles"][0]
    extra = {e["id"]: e for e in fac["filters"]["extras"]}
    typ = {t["id"]: t["name"] for t in fac["filters"].get("type", [])}
    klasse = {t["id"]: t["name"] for t in fac["filters"].get("category", [])}
    armee = next(f["name"] for f in meta["factions"] if f["id"] == fid)

    def zusaetze(eintrag):
        out = []
        for i in eintrag.get("extra") or []:
            e = extra.get(i)
            if e:
                out.append(f'{zoll(float(e["name"]))}″' if e.get("type") == "DISTANCE" else e["name"])
        return out

    def namen(feld, quelle):
        tab = {x["id"]: x["name"] for x in meta[quelle]}
        return [(tab[e["id"]], zusaetze(e)) for e in (prof.get(feld) or []) + (opt.get(feld) or []) if e["id"] in tab]

    waffen = []
    for e in sorted((prof.get("weapons") or []), key=lambda x: x.get("order", 0)) + \
            sorted((opt.get("weapons") or []), key=lambda x: x.get("order", 0)):
        modi = [w for w in meta["weapons"] if w["id"] == e["id"]]
        if modi:
            modus = next((w for w in modi if "Suppressive Fire" in (w.get("properties") or [])), modi[0])
            waffen.append({**modus, "zusatz": zusaetze(e), "modi": len(modi)})
    skills = namen("skills", "skills")
    equip = namen("equip", "equips")
    return {"armee": armee, "einheit": unit["name"].title(), "auswahl": opt["name"],
            "typ": typ.get(prof.get("type"), ""), "klasse": klasse.get(unit.get("category"), ""),
            "p": prof, "punkte": opt["points"], "swc": opt["swc"], "waffen": waffen,
            "skills": skills, "equip": equip,
            "lt": any(n == "Lieutenant" for n, _ in skills),
            "regulaer": all(o.get("type") != "IRREGULAR" for o in opt.get("orders", []))}


def fernwaffen(d):
    return [w for w in d["waffen"] if w.get("distance") and str(w.get("burst", "")).isdigit()
            and str(w.get("damage", "")).isdigit()]


def schuss(d, w):
    """Reichweiten als (von, bis, Zahl) in Zoll; BS oder WIP laut Waffeneigenschaft."""
    eig = w.get("properties") or []
    basis = d["p"]["wip"] if "BS Weapon (WIP)" in eig else d["p"]["ph"] if "BS Weapon (PH)" in eig else d["p"]["bs"]
    baender = sorted((v["max"], int(v["mod"])) for v in w["distance"].values() if v)
    out, von = [], 0
    for bis, mod in baender:
        zahl = basis + mod
        if out and out[-1][2] == zahl:
            out[-1] = (out[-1][0], zoll(bis), zahl)
        else:
            out.append((von, zoll(bis), zahl))
        von = zoll(bis)
    return out


def salven(w):
    b = int(w["burst"])
    for z in w["zusatz"]:
        m = re.fullmatch(r"\+(\d)B", z)
        if m:
            b += int(m.group(1))
    return b


def rettet(w):
    art, mal = w.get("saving") or "ARM", int(w.get("savingNum") or 1)
    text = f"≤ {w['damage']} + {art}"
    return text + (f", {mal} Würfe" if mal > 1 else "")


def mit_zusatz(name, z):
    return f"{name} ({', '.join(z)})" if z else name


# ---------- Kurze Texte: DeepSeek oder Standard ----------
STANDARD = {"rolle_titel": "Dein Platz", "rolle_satz": "Bleib in Deckung.",
            "kniff_titel": "Im Team", "kniff_satz": "Rück gemeinsam vor."}


def texte(name, d, buchtext, ohne):
    key = os.environ.get("DEEPSEEK_API_KEY", "").strip().strip("\"'“”„ ")
    if ohne or not key:
        return STANDARD
    cfg = json.loads((ROOT / "tools/bildprogramm/config.json").read_text(encoding="utf-8"))
    system = ("Du schreibst zwei Merksätze für die Spielkarte einer Romanfigur, für Anfänger, auf Deutsch. "
              "Antworte nur mit JSON: rolle_titel, rolle_satz, kniff_titel, kniff_satz. "
              "rolle_* beschreibt, wer die Figur ist; kniff_* gibt einen einfachen Spieltipp passend zu den Waffen. "
              "Titel höchstens 16 Zeichen, Sätze höchstens 40 Zeichen. Keine Zahlen, keine Regeln, nichts erfinden.")
    paket = {"name": name, "einheit": d["einheit"], "waffen": [w["name"] for w in d["waffen"]],
             "buch": buchtext[:1200]}
    koerper = {"model": cfg["deepseek_model"], "response_format": {"type": "json_object"},
               "messages": [{"role": "system", "content": system},
                            {"role": "user", "content": json.dumps(paket, ensure_ascii=False)}]}
    anfrage = urllib.request.Request(
        os.environ.get("DEEPSEEK_URL", cfg["deepseek_url"]), json.dumps(koerper).encode("utf-8"),
        {"Content-Type": "application/json", "Authorization": "Bearer " + key})
    try:
        with urllib.request.urlopen(anfrage, timeout=120) as r:
            j = json.loads(json.load(r)["choices"][0]["message"]["content"])
        out = {}
        for k, laenge in (("rolle_titel", 18), ("rolle_satz", 44), ("kniff_titel", 18), ("kniff_satz", 44)):
            v = " ".join(str(j[k]).replace("|", " ").split())
            out[k] = v if 0 < len(v) <= laenge and not re.search(r"\d", v) else STANDARD[k]
        return out
    except Exception as e:  # Karte soll auch ohne DeepSeek entstehen
        print(f"  DeepSeek nicht verwendbar ({e.__class__.__name__}), nehme Standardsätze")
        return STANDARD


def buchtext(nr):
    t = (ROOT / "charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8")
    m = re.search(rf"(?ms)^## {nr}\. .*?(?=^## \d+\. |\Z)", t)
    return re.sub(r"!\[[^\]]*\]\([^)]*\)", "", m.group(0)) if m else ""


def ausweis(name, nr):
    for s in (f"{slug(name)}-ausweis",):
        if (BILDER / f"{s}.webp").exists():
            return s
    for pfad in (f"docs/assets/img/figur-{nr:02d}-1.webp", f"docs/assets/img/figur-{nr}-1.webp"):
        if (ROOT / pfad).exists():
            return pfad
    return "-"


# ---------- Textdatei zusammensetzen ----------
def karte(name, nr, d, t):
    p = d["p"]
    move = "-".join(str(zoll(x)) for x in p["move"])
    erst = zoll(p["move"][0])
    struktur = "STR" if p.get("str") else "VITA"
    fern = fernwaffen(d)
    haupt = fern[:2]
    nah = next((w for w in d["waffen"] if "CC" in (w.get("properties") or []) and w.get("damage", "").isdigit()), None)
    swc = str(d["swc"]).replace(".", ",")
    rolle = f"{d['armee']} · {d['einheit']}" + (" · Lieutenant" if d["lt"] else "")
    z = ["# " + name + ": Spielkarten", "",
         "Erzeugt mit tools/karten/neue_karte.py aus den Army-Daten. Texte dürfen geändert werden.", "",
         "@Kopf", f"Name: {name}", f"Nr: {nr}", f"Unterzeile: {rolle}", f"Ausweis: {ausweis(name, nr)}",
         f"Rolle: {t['rolle_titel']} | {t['rolle_satz']}",
         f"Rolle: {t['kniff_titel']} | {t['kniff_satz']} | shield"]
    z.append("Rolle: ★ Lieutenant | +1 eigener Befehl." if d["lt"] else
             "Rolle: Befehl | " + ("Deiner geht in den Team-Topf." if d["regulaer"] else "Irregulär: nur für diese Figur."))
    z += [f"Wert: MOV | {move} | Inch", f"Wert: BS | {p['bs']} | Schuss", f"Wert: PH | {p['ph']} | Körper",
          f"Wert: WIP | {p['wip']} | Kopf", f"Wert: ARM | {p['arm']} | Panzer",
          f"Klein: CC {p['cc']} · BTS {p['bts']} · {struktur} {p['w']} · S {p['s']} · {d['punkte']} Pkt · {swc} SWC"]
    for w in haupt:
        bild = WAFFENBILD.get(w["name"], "-")
        zellen = []
        for von, bis, zahl in schuss(d, w):
            farbe = "g" if zahl >= 13 else "y" if zahl >= 9 else "o"
            zellen.append(f"{farbe} 1 {zahl} {von}–{bis}″")
        zellen.append("x 1 ✕ weiter")
        z.append(f"Waffe: {bild} | {mit_zusatz(w['name'], w['zusatz'])} · {salven(w)} Würfel | " + " ; ".join(zellen))
    ziel = " · ".join(f"{w['name']} {rettet(w)}" for w in haupt)
    z.append("Fuß: Ziel in Deckung: jede Zahl −3" + (f" · Ziel rettet: {ziel}" if ziel else ""))

    def schusskachel(w, reaktion):
        a = max(schuss(d, w), key=lambda x: x[2])
        dice = "1 Würfel" if reaktion else f"{salven(w)} Würfel"
        return (f"Kachel: shoot | {w['name']} | BS Attack | rot | ≤{a[2]} | {a[0]}–{a[1]}″ · {dice} | "
                f"BS {p['bs']} | {WAFFENBILD.get(w['name'], '-')}")

    allgemein = [f"Kachel: dodge | Ausweichen | Dodge | violett | ≤{p['ph']} | dann 2″ weg | PH {p['ph']}"]
    nahk = [f"Kachel: cc | Nahkampf | CC Attack | orange | ≤{p['cc']} | nur Base an Base | CC {p['cc']}"]
    reset = [f"Kachel: reset | Reset | Reset | blau | ≤{p['wip']} | gegen Hacker | WIP {p['wip']}"]
    sehen = [f"Kachel: eye | Entdecken | Discover | blau | ≤{p['wip'] + 3} | bis 8″ | WIP {p['wip']}"]
    nichts = "Kachel: idle | Nichts | Idle | grau | — | stehen bleiben | -"
    z += ["", "@Zug", "Titel: Dein Zug", f"Unterzeile: {name} · 2 kurze oder 1 lange Aktion",
          f"Kachel: move | Bewegen | Move | grün | {erst}″ | 2 × Move: {move.replace('-', '″ + ')}″ | MOV {move}"]
    z += sehen + [schusskachel(w, False) for w in haupt] + nahk + allgemein + reset + [nichts]
    z += [f"Lang: move | Vorsichtig | Cautious Move | blau | {erst}″ | ungesehen",
          f"Lang: jump | Springen | Jump | grün | {erst + 2}″ | über Lücken",
          f"Lang: climb | Klettern | Climb | grün | {erst + 2}″ | Wände hoch"]
    z.append("Lang: supp | Sperrfeuer | Suppressive Fire | rot | 3 W | bis 24″"
             if any("Suppressive Fire" in (w.get("properties") or []) for w in fern) else
             "Lang: idle | Warten | Idle | grau | — | nichts tun")
    z.append("Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset")

    rette = (f"Kachel: shield | Getroffen | Saving Roll | blau | ≤{7 + p['arm']} | gegen Gewehr, Deckung "
             f"{10 + p['arm']} | ARM {p['arm']}")
    z += ["", "@Reaktion", "Titel: Reaktion!", "Unterzeile: Feind handelt · du wählst 1 · kostet nichts",
          "Schritte: Siehst du ihn? ; Wähle 1 ; Würfeln",
          "Kachel: idle | Nichts | Idle | grau | — | nicht auffallen | -"]
    z += allgemein + [schusskachel(w, True) for w in haupt] + nahk + sehen + reset + [rette]
    if d["lt"]:
        z += [f"Band: {name} fällt?",
              "Warnung: Nächster Zug: kein gemeinsamer Befehlspool. Am Zugende neuer Lieutenant."]
    else:
        z += ["Band: Nicht vergessen", "Warnung: Eine Reaktion je Befehl des Gegners. Sag sie sofort an."]

    def teil(gruppe, titel, en, icon, farbe, zahl, unter, frage, hx="-", badge="-", pic="-", text=""):
        z.extend(["", f"## {gruppe} | {titel} | {en} | {icon} | {farbe} | {zahl} | {unter} | {frage} | "
                      f"{hx} | {badge} | {pic}", "", text.strip()])

    teil("Ich bin dran", "So läuft mein Zug", "Order", "idle", "blau", "2", "kurze Aktionen oder 1 lange",
         "Wie funktioniert mein Zug?", text=f"""
### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere {name}.
2. Sag die **1. Aktion** an. Bei Bewegung: Figur ans Ziel stellen.
3. Der Gegner sagt seine **Reaktion (ARO)** an.
4. Sag die **2. Aktion** an.
5. Jetzt erst messen, würfeln, Wirkung anwenden.""")
    teil("Ich bin dran", "Laufen", "Move", "move", "grün", f"{erst}″", "kurz · kein Wurf", "Ich will wohin",
         f"MOV:{move}", "KURZ", text=f"""
### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell {name} ans Ziel.

| Ich sage | Ich komme |
|---|---|
| 1 × Bewegen | bis {erst}″ |
| 2 × Bewegen | bis {move.replace('-', '″ + ')}″ |""")
    for w in haupt:
        zeilen = "\n".join(f"| {a}–{b}″ | **{n}** | {n - 3} |" for a, b, n in schuss(d, w))
        teil("Ich bin dran", f"Schießen: {w['name']}", "BS Attack", "shoot", "rot",
             f"≤{max(x[2] for x in schuss(d, w))}", f"{salven(w)} Würfel", f"Ich will mit {w['name']} schießen",
             f"BS:{p['bs']}", "KURZ", WAFFENBILD.get(w["name"], "-"), f"""
### Darf ich?
- {name} **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
{zeilen}

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **{rettet(w)}**, in Deckung +3.""")
    teil("Ich bin dran", "Entdecken", "Discover", "eye", "blau", f"≤{p['wip'] + 3}", "kurz · WIP-Wurf",
         "Da ist ein getarnter Marker", f"WIP:{p['wip']}", "KURZ", text=f"""
| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **{p['wip'] + 3}** | **{p['wip']}** |
| 8–32″ | **{p['wip']}** | **{p['wip'] - 3}** |
| 32–48″ | **{p['wip'] - 3}** | **{p['wip'] - 6}** |""")
    teil("Ich bin dran", "Nahkampf", "CC Attack", "cc", "orange", f"≤{p['cc']}", "kurz · 1 Würfel",
         "Ich stehe direkt am Feind", f"CC:{p['cc']}", "KURZ", text=f"""
### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **{p['cc']}** ist ein Treffer.
{f"3. Das Ziel rettet: W20 **{rettet(nah)}** ({nah['name']})." if nah else ""}""")
    teil("Der Feind handelt", "Reagieren", "ARO", "shoot", "rot", "1", "Reaktion, kostet nichts",
         "Der Feind tut etwas. Was darf ich?", text=f"""
| Lage | Was geht |
|---|---|
| {name} **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |""")
    teil("Der Feind handelt", "Ausweichen", "Dodge", "dodge", "violett", f"≤{p['ph']}", "PH-Wurf · dann 2″",
         "Ich will ausweichen", f"PH:{p['ph']}", "KURZ", text=f"""
### So geht's
1. W20 ≤ **{p['ph']}**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und bis **2″** bewegen.""")
    teil("Mir passiert etwas", "Getroffen", "Saving Roll", "shield", "rot", f"≤{7 + p['arm']}",
         "Rettungswurf gegen ein Gewehr", "Ich werde getroffen", f"ARM:{p['arm']}", text=f"""
### Retten: 1 W20 je Treffer
Zahl = **Stärke der feindlichen Waffe + ARM {p['arm']}** (oder BTS {p['bts']}, wenn die Waffe das verlangt).
In Deckung +3.

### Aushalten
| Wunden | Zustand |
|---|---|
| {p['w']} | bewusstlos: liegt, keine Befehle, keine Reaktion |
| {p['w'] + 1} | tot |""")
    alle_s = [mit_zusatz(n, x) for n, x in d["skills"] if n != "Lieutenant"]
    alle_e = [mit_zusatz(n, x) for n, x in d["equip"]]
    rest = [mit_zusatz(w["name"], w["zusatz"]) for w in d["waffen"] if w not in haupt]
    zeilen = "".join(f"\n### {titel}\n" + "\n".join(f"- {x}" for x in werte) + "\n"
                     for titel, werte in (("Fähigkeiten", alle_s), ("Ausrüstung", alle_e), ("Weitere Waffen", rest))
                     if werte)
    if zeilen:
        teil("Mir passiert etwas", "Was kann ich noch?", "Skills", "idle", "blau", "+",
             "steht so in der Army", "Habe ich Besonderes?",
             text=zeilen + "\nDie genauen Regeln dazu stehen im Infinity-Wiki.")
    return "\n".join(z) + "\n"


def main(argv):
    alle = figuren()
    neu, ohne = "--neu" in argv, "--ohne-deepseek" in argv
    wunsch = [a for a in argv if not a.startswith("--")]
    if "--liste" in argv:
        for n in sorted(alle):
            print(("  fertig " if (ZIEL / f"{slug(n)}.md").exists() else "  offen  ") + n)
        print(len(alle), "Figuren mit Army-Werten")
        return
    if "--alle" in argv:
        wunsch = sorted(alle)
    stems = []
    if not wunsch:
        raise SystemExit(__doc__)
    for w in wunsch:
        treffer = [n for n in alle if slug(n) == slug(w)] or [n for n in alle if slug(w) in slug(n)]
        if len(treffer) != 1:
            print(f"{w}: " + ("nicht eindeutig: " + ", ".join(treffer) if treffer else "keine Army-Werte"))
            continue
        name = treffer[0]
        ziel = ZIEL / f"{slug(name)}.md"
        if ziel.exists() and not neu:
            if "--alle" not in argv:
                stems.append(ziel.stem)
            print(f"{name}: gibt es schon ({ziel.name}), bleibt unverändert")
            continue
        nr, fid, wahl = alle[name]
        d = daten(fid, wahl)
        ziel.write_text(karte(name, nr, d, texte(name, d, buchtext(nr), ohne)), encoding="utf-8")
        print(f"{name}: {ziel.relative_to(ROOT)}")
        stems.append(ziel.stem)
    if "--bauen" in argv and stems:
        subprocess.run([sys.executable, str(ROOT / "tools/baue_karten.py"), *stems]
                       + ([] if "--pdf" in argv else ["--nur-web"]), check=True)


if __name__ == "__main__":
    main(sys.argv[1:])
