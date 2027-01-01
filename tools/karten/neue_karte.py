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
sys.path.insert(0, str(ROOT / "tools/karten"))
import faehigkeiten  # noqa: E402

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
def auftritte():
    """Name -> (Nummer, [(Fraktion, Auswahl aus dem Army-Code, Listenname), …])."""
    slots = json.loads((ROOT / "charakter-sheets/slot-zuordnung.json").read_text(encoding="utf-8"))
    listen = {}
    for b in range(1, 6):
        for l in json.loads((ROOT / f"band{b}/LISTEN.json").read_text(encoding="utf-8"))["listen"]:
            listen[l["name"]] = l
    nach_nr = {}
    for s in sorted(slots, key=lambda s: (s["band"], s["mission"], s["punkte"])):
        l = listen[s["liste"]]
        d = decode_list(l["code"])
        opts = [o for g in d["groups"] for o in g["options"]]
        if s["band"] == 3 and s["team"] == "Liste" and len(opts) >= 14:
            opts = opts[:13] + [opts[-1]] + opts[13:-1]  # Ruth steht im Code am Ende
        for m, o in zip(s["mitglieder"], opts):
            name = re.sub(r" \(.*\)$", "", m["name"]).split(",")[0]
            name = re.sub(r"^(Hauptmann|Oberstin|Oberst|Generalin|Kommandantin|Pater|Dr\.) ", "", name)
            nach_nr.setdefault(m["nr"], (name, []))[1].append((d["faction"], o, l["name"]))
    return {name: (nr, wo) for nr, (name, wo) in nach_nr.items()}


def kennung(d):
    """Gleiche Ausrüstung und gleiche Werte = dieselbe Karte."""
    werte = {k: d["p"].get(k) for k in ("move", "cc", "bs", "ph", "wip", "arm", "bts", "w", "s")}
    return json.dumps([d["einheit"], werte, sorted((w["name"], w["zusatz"]) for w in d["waffen"]),
                       sorted(map(str, d["skills"])), sorted(map(str, d["equip"])), d["punkte"], d["swc"]],
                      sort_keys=True)


def ausruestungen(wo):
    """Die verschiedenen Ausrüstungen einer Figur, in der Reihenfolge der Bände."""
    out = {}
    for fid, wahl, liste in wo:
        d = daten(fid, wahl)
        out.setdefault(kennung(d), {"d": d, "listen": []})["listen"].append(liste)
    return list(out.values())


def passt(text, d):
    """Passt eine Datei ohne „Listen:“-Zeile (von früher oder von Hand) zu dieser Ausrüstung?"""
    swc = str(d["swc"]).replace(".", ",")
    return f"· {d['punkte']} Pkt · {swc} SWC" in text


def dateien(name, var):
    """Jeder Ausrüstung eine Datei geben: vorhandene behalten, neue bekommen -2, -3, …"""
    basis = slug(name)
    da = {}
    for q in ZIEL.glob(f"{basis}*.md"):
        if re.fullmatch(rf"{re.escape(basis)}(-\d+)?", q.stem):
            da[q.stem] = q.read_text(encoding="utf-8")
    offen = list(var)
    for stem, text in sorted(da.items()):
        m = re.search(r"(?m)^Listen: (.+)$", text)
        if m:
            bisher = {x.strip() for x in m.group(1).split(";")}
            treffer = [v for v in offen if bisher & set(v["listen"])]
        else:
            treffer = [v for v in offen if passt(text, v["d"])]
        if treffer:
            treffer[0]["stem"] = stem
            offen.remove(treffer[0])
    nr = 1
    for v in offen:
        while True:
            stem = basis if nr == 1 else f"{basis}-{nr}"
            nr += 1
            if stem not in da and all(x.get("stem") != stem for x in var):
                break
        v["stem"] = stem
    return var


def kopfzeilen(pfad, nr, listen):
    """„Nr:“ und „Listen:“ im Kopf setzen. Der übrige Text bleibt unberührt."""
    alt = pfad.read_text(encoding="utf-8")
    neu = re.sub(r"(?m)^(Nr|Listen): .*\n", "", alt)
    zeilen = f"Nr: {nr}\nListen: {'; '.join(listen)}\n"
    neu = re.sub(r"(?m)^(Name: .*\n)", lambda m: m.group(1) + zeilen, neu, count=1)
    if neu != alt:
        pfad.write_text(neu, encoding="utf-8")


def uebernehmen(text, vorlage):
    """Rollensätze und Ausweisbild der ersten Karte der Figur weiterverwenden."""
    for muster, anzahl in ((r"(?m)^Rolle: .*$", 2), (r"(?m)^Ausweis: .*$", 1)):
        alt = re.findall(muster, vorlage)[:anzahl]
        if len(alt) == anzahl:
            it = iter(alt)
            text = re.sub(muster, lambda m: next(it), text, count=anzahl)
    return text


# ---------- Army-Daten einer Auswahl ----------
def daten(fid, wahl):
    meta = metadata()
    fac = fraktion(fid)
    unit = next(u for u in fac["units"] if u["id"] == wahl["unit"])
    pg = next(p for p in unit["profileGroups"] if p["id"] == wahl["profileGroup"])
    opt = next(o for o in pg["options"] if o["id"] == wahl["option"])
    prof = pg["profiles"][0]
    if len(pg["profiles"]) > 1 and prof["move"][0] < 0:  # Keim zuerst: die Karte zeigt die ausgewachsene Form
        keim, form = prof, pg["profiles"][1]
        skill_namen = {x["id"]: x["name"] for x in meta["skills"]}
        mit = [e for e in keim.get("skills") or [] if skill_namen.get(e["id"]) == "Transmutation"]
        prof = {**form, "skills": (form.get("skills") or []) + mit}
    extra = {e["id"]: e for e in fac["filters"]["extras"]}
    typ = {t["id"]: t["name"] for t in fac["filters"].get("type", [])}
    klasse = {t["id"]: t["name"] for t in fac["filters"].get("category", [])}
    armee = next(f["name"] for f in meta["factions"] if f["id"] == fid)

    def zusaetze(eintrag):
        out = []
        for i in eintrag.get("extra") or []:
            e = extra.get(i)
            if e:
                plus = "+" if e["name"].startswith("+") else ""
                out.append(f'{plus}{zoll(float(e["name"]))}″' if e.get("type") == "DISTANCE" else e["name"])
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
    skilltab = {x["id"]: x["name"] for x in meta["skills"]}
    roh = {}
    for e in (prof.get("skills") or []) + (opt.get("skills") or []):
        for i in e.get("extra") or []:
            if i in extra:
                roh.setdefault(skilltab.get(e["id"]), []).append((extra[i].get("type"), extra[i]["name"]))
    chartab = {c["id"]: c["name"] for c in fac["filters"].get("chars", [])}
    chars = {chartab.get(c) for c in prof.get("chars") or []}
    equip = namen("equip", "equips")
    return {"fid": fid, "slug": unit.get("slug", ""), "armee": armee, "einheit": unit["name"].title(), "auswahl": opt["name"],
            "typ": typ.get(prof.get("type"), ""), "klasse": klasse.get(unit.get("category"), ""),
            "p": prof, "punkte": opt["points"], "swc": opt["swc"], "waffen": waffen,
            "skills": skills, "equip": equip, "roh": roh, "chars": chars,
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
    xvisor = any(n == "X Visor" for n, _ in d["equip"])
    for bis, mod in baender:
        if xvisor:
            mod = {-3: 0, -6: -3}.get(mod, mod)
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


# ---------- Was darf die Figur? (Quellen: tools/karten/REGELN.md) ----------
# Springen/Klettern: Das Regelbuch N5 v1 sagt fest 6″. Seit N5.3 gilt erster
# MOV-Wert + 2″, und die Army-Daten sind auf N5.3 abgestimmt (Jump/Climb mit
# Klammerwert ersetzt die 2″). Wer nach v1 spielt: SPRUNG_V1 = True.
SPRUNG_V1 = False


def regeln(d):
    sk = {n for n, _ in d["skills"]}
    eq = {n for n, _ in d["equip"]}
    typ = d["typ"]
    moto, aerial = "Motorcycle" in eq, "Aerial" in sk
    erst = zoll(d["p"]["move"][0])

    def strecke(skill):
        if skill == "Jump" and "Super-Jump" in sk:
            skill = "Super-Jump" if d["roh"].get("Super-Jump") and any(a == "DISTANCE" for a, _ in d["roh"]["Super-Jump"]) else "Jump"
        bonus = [zoll(float(n)) for art, n in d["roh"].get(skill, []) if art == "DISTANCE"]
        if SPRUNG_V1:
            return bonus[0] if bonus else 6
        return erst + (bonus[0] if bonus else 2)

    ausweich_ph, ausweich_weit = d["p"]["ph"], 2
    for art, n in d["roh"].get("Dodge", []):
        if art == "DISTANCE" and n.startswith("+"):
            ausweich_weit = max(ausweich_weit, 2 + zoll(float(n)))
        elif n == "+3":
            ausweich_ph = d["p"]["ph"] + 3
        elif n.startswith("PH="):
            ausweich_ph = int(n[3:])
    return {
        "hinlegen": typ not in ("TAG", "VH") and not moto and not aerial,
        "vorsichtig": typ not in ("TAG", "REM") and not moto and not aerial,
        "klettern": not moto, "moto": moto,
        "sprung": strecke("Jump"), "kletter": strecke("Climb"),
        "superjump": "Super-Jump" in sk, "sprung_lang": erst + 4, "kletterplus": "Climbing Plus" in sk,
        "deckung": "No Cover" not in sk, "deckung_mod": "No Cover" not in sk and "Limited Cover" not in sk,
        "ph": ausweich_ph, "dodge": ausweich_weit, "sk": sk,
        "hackbar": "Hackable" in d["chars"], "impetuous": "Impetuous" in d["chars"],
    }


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
    r = regeln(d)
    sk = r["sk"]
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
        voll = reaktion and sk & {"Total Reaction", "Neurocinetics"}
        eins = (reaktion and not voll) or (not reaktion and "Neurocinetics" in sk)
        dice = "1 Würfel" if eins else f"{salven(w)} Würfel"
        return (f"Kachel: shoot | {w['name']} | BS Attack | rot | ≤{a[2]} | {a[0]}–{a[1]}″ · {dice} | "
                f"BS {p['bs']} | {WAFFENBILD.get(w['name'], '-')}")

    allgemein = [f"Kachel: dodge | Ausweichen | Dodge | violett | ≤{r['ph']} | dann {r['dodge']}″ weg | PH {p['ph']}"]
    stufe = next((int(n[-1]) for n in sk if n.startswith("Martial Arts")), 0)
    cc = p["cc"] + (3 if stufe > 1 else 0)
    nahk = [f"Kachel: cc | Nahkampf | CC Attack | orange | ≤{cc} | nur Base an Base | CC {p['cc']}"]
    reset = [f"Kachel: reset | Reset | Reset | blau | ≤{p['wip']} | gegen Hacker | WIP {p['wip']}"]
    sehen = [f"Kachel: eye | Entdecken | Discover | blau | ≤{p['wip'] + 3} | bis 8″ | WIP {p['wip']}"]
    nichts = "Kachel: idle | Nichts | Idle | grau | — | stehen bleiben | -"
    z += ["", "@Zug", "Titel: Dein Zug", f"Unterzeile: {name} · 2 kurze oder 1 lange Aktion",
          f"Kachel: move | Bewegen | Move | grün | {erst}″ | 2 × Move: {move.replace('-', '″ + ')}″ | MOV {move}"]
    extra_kacheln, lang = [], []
    if r["vorsichtig"]:
        lang.append(f"Lang: move | Vorsichtig | Cautious Move | blau | {erst}″ | ungesehen")
    if r["superjump"]:
        extra_kacheln.append(f"Kachel: jump | Springen | Jump | grün | {r['sprung']}″ | auch mit Schuss | MOV {move}")
    else:
        lang.append(f"Lang: jump | Springen | Jump | grün | {r['sprung']}″ | über Lücken")
    if r["klettern"] and r["kletterplus"]:
        extra_kacheln.append(f"Kachel: climb | Klettern | Climb | grün | {r['kletter']}″ | auch mit Schuss | MOV {move}")
    elif r["klettern"]:
        lang.append(f"Lang: climb | Klettern | Climb | grün | {r['kletter']}″ | Wände hoch")
    sperr = next((w for w in fern if "Suppressive Fire" in (w.get("properties") or [])), None)
    if sperr:
        lang.append("Lang: supp | Sperrfeuer | Suppressive Fire | rot | 3 W | bis 24″")
    kacheln = sehen + [schusskachel(w, False) for w in haupt] + nahk + allgemein + extra_kacheln + reset + [nichts]
    for weg in (nichts, *reset):  # mehr als 7 Kacheln neben "Bewegen" passen nicht auf die Karte
        if len(kacheln) > 7 and weg in kacheln:
            kacheln.remove(weg)
    z += kacheln
    z += lang
    z.append("Fuß: Nur eines pro Befehl: Schießen · Nahkampf · Ausweichen · Reset")

    rette = (f"Kachel: shield | Getroffen | Saving Roll | blau | ≤{7 + p['arm']} | gegen Gewehr"
             + (f", Deckung {10 + p['arm']}" if r["deckung"] else "") + f" | ARM {p['arm']}")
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

    lange = []
    if not r["superjump"]:
        lange.append("Springen")
    if r["klettern"] and not r["kletterplus"]:
        lange.append("Klettern")
    if r["vorsichtig"]:
        lange.append("Vorsichtig bewegen")
    if sperr:
        lange.append("Unterdrückungsfeuer")
    hinweise = ""
    if r["impetuous"]:
        hinweise += f"\n\n**Ungestüm (Impetuous):** Vor den Befehlen darfst du {name} einmal ohne Befehl aktivieren."
    if not d["regulaer"]:
        hinweise += f"\n\n**Irregulär:** Der Befehl von {name} gehört nur {name}."
    teil("Ich bin dran", "So läuft mein Zug", "Order", "idle", "blau", "2", "kurze Aktionen oder 1 lange",
         "Wie funktioniert mein Zug?", text=f"""
### Schritt für Schritt
1. Nimm **1 Befehl** und aktiviere {name}.
2. Sag die **1. Aktion** an. Bei Bewegung: Figur ans Ziel stellen.
3. Der Gegner sagt seine **Reaktion (ARO)** an.
4. Sag die **2. Aktion** an.
5. Jetzt erst messen, würfeln, Wirkung anwenden.

### Was ich kombinieren darf
| 1. Aktion | 2. Aktion |
|---|---|
| Bewegen, Entdecken, Nichts | Bewegen, Entdecken, Nichts |
| Bewegen, Entdecken, Nichts | Schießen, Nahkampf, Ausweichen, Reset |
| **oder 1 lange Aktion** | {", ".join(lange) or "keine"} |{hinweise}""")
    terrain = "\n\nIn passendem Gelände (Terrain) ist dein erster Wert **1″ größer**." if "Terrain" in sk else ""
    liegend = f"\n| 1 × Bewegen, liegend | bis {(erst + 1) // 2}″ |" if r["hinlegen"] else ""
    teil("Ich bin dran", "Laufen", "Move", "move", "grün", f"{erst}″", "kurz · kein Wurf", "Ich will wohin",
         f"MOV:{move}", "KURZ", text=f"""
### So geht's
1. Miss den **ganzen Weg**, auch um Ecken.
2. Miss immer mit derselben Stelle der Base.
3. Stell {name} ans Ziel.

| Ich sage | Ich komme |
|---|---|
| 1 × Bewegen | bis {erst}″ |
| 2 × Bewegen | bis {move.replace('-', '″ + ')}″ |{liegend}{terrain}""")
    zeilen = [f"| **Niedrig:** nicht höher als deine Silhouette (S {p['s']}) | **Bewegen** | {erst}″ |",
              f"| **Höher**, oder eine Lücke | **Springen** | {r['sprung']}″ |"]
    if r["klettern"]:
        zeilen.append(f"| **Senkrechte Wand** | **Klettern** | {r['kletter']}″ |")
    teil("Ich bin dran", "Hindernis", "Move / Jump / Climb", "jump", "grün", "?", "erst die Höhe prüfen",
         "Da ist etwas im Weg", text="| Was ist da? | Was ich tue | Wie weit |\n|---|---|---|\n" + "\n".join(zeilen)
         + ("" if r["klettern"] else "\n\nMit dem Motorrad kannst du **nicht klettern** und nicht nach oben springen."))
    sj = r["superjump"]
    teil("Ich bin dran", "Springen", "Jump", "jump", "grün", f"{r['sprung']}″",
         "kurz · auch mit Schuss" if sj else "lang · kein Wurf", "Ich will springen",
         badge="KURZ" if sj else "LANG", text=f"""
### So geht's
1. „Springen“ ansagen.
2. Miss höchstens **{r['sprung']}″**: weit{"" if r["moto"] else ", hinauf"}, hinunter oder im Bogen.
3. Am Ziel muss die ganze Base Platz haben.

### Achtung
- Passt die Weite nicht: {name} bleibt stehen.
- Keine Deckung während dieses Befehls.""" + ("\n- Liegst du, stehst du durch den Sprung auf." if r["hinlegen"] else "")
         + (f"\n\n**Super-Jump:** Kurz darfst du dabei auch schießen. Als lange Aktion springst du bis **{r['sprung_lang']}″**." if sj else ""))
    if r["klettern"]:
        kp = r["kletterplus"]
        teil("Ich bin dran", "Klettern", "Climb", "climb", "grün", f"{r['kletter']}″",
             "kurz · auch mit Schuss" if kp else "lang · kein Wurf", "Ich will hinauf oder hinunter",
             badge="KURZ" if kp else "LANG", text=f"""
### So geht's
1. Deine Base **berührt** die Wand schon.
2. Miss die Höhe, bis **{r['kletter']}″**.
3. Ist oben Platz für die ganze Base, endet die Bewegung dort.

### Achtung
- Reicht ein Befehl nicht, bleibst du an der Wand hängen. Dort keine Deckung.
""" + ("- **Climbing Plus:** Du darfst an der Wand schießen und reagieren." if kp else
       "- An der Wand kannst du **nur weiterklettern** und nicht reagieren."))
    if r["vorsichtig"]:
        extra = ""
        if r["hackbar"] and "Stealth" not in sk:
            extra += "\n- Start und Ziel liegen in keinem Hacking-Bereich eines Feindes (du bist hackbar)."
        zk = "" if "Stealth" in sk else " und ihrer Kontrollzone (8″)"
        teil("Ich bin dran", "Vorsichtig bewegen", "Cautious Movement", "move", "blau", f"{erst}″",
             "lang · keine Reaktion", "Ich will ungesehen weiter", f"MOV:{move}", "LANG", text=f"""
### Darf ich?
- **Start und Ziel** liegen außerhalb der Sicht aller Feinde und Feindmarker{zk}.{extra}
- Du bist nicht markiert (Targeted).
""" + ("\n**Stealth:** Kontrollzonen und Hackbereiche der Feinde stören nicht." if "Stealth" in sk else "")
             + f"\n\n### Wirkung\nBis {erst}″ bewegen, und **niemand darf reagieren**.")
    for w in haupt:
        mm = "Marksmanship" in sk
        zeilen = "\n".join(f"| {a}–{b}″ | **{n}** | {n if mm else n - 3} |" for a, b, n in schuss(d, w))
        anzahl = 1 if "Neurocinetics" in sk else salven(w)
        besonders = "".join(f"\n- Army-Zusatz: **{mit_zusatz(n, x)}**" for n, x in d["skills"] if n == "BS Attack")
        teil("Ich bin dran", f"Schießen: {w['name']}", "BS Attack", "shoot", "rot",
             f"≤{max(x[2] for x in schuss(d, w))}", f"{anzahl} Würfel", f"Ich will mit {w['name']} schießen",
             f"BS:{p['bs']}", "KURZ", WAFFENBILD.get(w["name"], "-"), f"""
### Darf ich?
- {name} **sieht** das Ziel und ist nicht im Nahkampf.

### Meine Zahl
| Entfernung | Ziel offen | in Deckung |
|---|---|---|
{zeilen}

### Nach dem Treffer
- Je Treffer rettet das Ziel: W20 **{rettet(w)}**, in Deckung +3.{besonders}""")
    if sperr:
        zeilen = "\n".join(f"| {von} | **{w}** | {w if 'Marksmanship' in sk else w - 3} |"
                             for von, w in (("bis 16″", p["bs"]), ("16–24″", p["bs"] - (0 if any(n == "X Visor" for n, _ in d["equip"]) else 3))))
        teil("Ich bin dran", "Unterdrückungsfeuer", "Suppressive Fire", "supp", "rot", f"≤{p['bs']}",
             "lang · dann 3 Würfel", "Ich will einen Weg sperren", f"BS:{p['bs']}", "LANG", text=f"""
### So geht's
1. „Unterdrückungsfeuer“ mit **{sperr['name']}** ansagen. Kein Wurf.
2. Marker neben {name} legen.
3. Reagierst du später mit Schießen: **3 Würfel**, alle auf **ein** Ziel.

| Entfernung | Ziel offen | in Deckung |
|---|---|---|
{zeilen}

Feinde bis 24″ haben **−3** im Vergleichswurf gegen dich.

### Wann ist es vorbei?
- Du gibst {name} wieder einen Befehl oder reagierst anders.
- Nervenprobe misslungen, Nahkampf, bewusstlos oder kein Lieutenant mehr.""")
    xv = any(n == "X Visor" for n, _ in d["equip"])
    teil("Ich bin dran", "Entdecken", "Discover", "eye", "blau", f"≤{p['wip'] + 3}", "kurz · WIP-Wurf",
         "Da ist ein getarnter Marker", f"WIP:{p['wip']}", "KURZ", text=f"""
| Entfernung | Marker offen | Marker in Deckung |
|---|---|---|
| bis 8″ | **{p['wip'] + 3}** | **{p['wip']}** |
| 8–32″ | **{p['wip']}** | **{p['wip'] - 3}** |
| 32–48″ | **{p['wip'] + (0 if xv else -3)}** | **{p['wip'] + (-3 if xv else -6)}** |
| 48–96″ | **{p['wip'] + (-3 if xv else -6)}** | **{p['wip'] + (-6 if xv else -9)}** |""")
    teil("Ich bin dran", "Nahkampf", "CC Attack", "cc", "orange", f"≤{cc}", "kurz · 1 Würfel",
         "Ich stehe direkt am Feind", f"CC:{p['cc']}", "KURZ", text=f"""
### So geht's
1. Die Bases **berühren** sich.
2. W20 ≤ **{cc}** ist ein Treffer.{" Dein Gegner hat −3 (Martial Arts)." if stufe else ""}
{f"3. Das Ziel rettet: W20 **{rettet(nah)}** ({nah['name']})." if nah else ""}""")
    if "Doctor" in sk:
        teil("Ich bin dran", "Arzt", "Doctor", "shield", "grün", f"≤{p['wip']}", "kurz · WIP-Wurf",
             "Ein Freund liegt bewusstlos", f"WIP:{p['wip']}", "KURZ", text=f"""
1. Deine Base berührt die bewusstlose Figur (mit VITA, nicht STR).
2. W20 ≤ **{p['wip']}**.
3. Erfolg: eine Wunde weg, sie ist wieder da.
4. Misserfolg: **Sie ist tot.**""")
    if "Engineer" in sk:
        teil("Ich bin dran", "Ingenieur", "Engineer", "shield", "grün", f"≤{p['wip']}", "kurz · WIP-Wurf",
             "Eine Maschine ist beschädigt", f"WIP:{p['wip']}", "KURZ", text=f"""
1. Deine Base berührt ein Ziel mit **STR**.
2. W20 ≤ **{p['wip']}**.
3. Erfolg: eine Wunde weg. Bei Remote Presence reicht ein Erfolg, um es aufzuwecken.
4. Misserfolg: **eine Wunde mehr.**""")
    if "Sensor" in sk:
        teil("Ich bin dran", "Sensor", "Sensor", "eye", "blau", f"≤{p['wip'] + 6}", "kurz · WIP +6",
             "Versteckt sich jemand in der Nähe?", f"WIP:{p['wip']}", "KURZ", text=f"""
W20 ≤ **{p['wip'] + 6}** deckt alle getarnten und versteckten Feinde bis **8″** auf. Du musst sie nicht sehen.""")
    if "Forward Observer" in sk:
        teil("Ich bin dran", "Ziel markieren", "Forward Observer", "eye", "orange", f"≤{p['wip']}",
             "kurz oder Reaktion", "Ich will ein Ziel markieren", f"WIP:{p['wip']}", "KURZ", text=f"""
| Entfernung | Meine Zahl |
|---|---|
| bis 24″ | **{p['wip']}** (2 Würfel im eigenen Zug) |
| 24–48″ | **{p['wip'] - 3}** |

Erfolg: Das Ziel ist **markiert** (Targeted). Wer darauf schießt, hat **+3**.""")
    if r["hinlegen"] or r["deckung"]:
        text = ""
        if r["deckung"]:
            text += "### Deckung\nDeine Base berührt Gelände, das dich **teilweise** verdeckt:\n"
            text += "- Der Schütze hat **−3**.\n" if r["deckung_mod"] else "- Der Schütze hat **keinen** Abzug (Limited Cover).\n"
            text += "- Du rettest mit **+3**."
        else:
            text += "Du bekommst **keine Deckung** (No Cover)."
        for n, x in d["skills"]:
            if n == "Mimetism" and x:
                text += f"\n\n**Mimetism:** Wer auf dich schießt oder dich entdecken will, hat **{x[0].replace('-', '−')}**."
        if r["hinlegen"]:
            text += ("\n\n### Hinlegen und Aufstehen\n- Nur am Anfang oder Ende einer Bewegung.\n"
                     f"- Liegend läufst du halb so weit ({(erst + 1) // 2}″).")
        teil("Ich bin dran", "Hinlegen und Deckung" if r["hinlegen"] else "Deckung", "Prone / Partial Cover",
             "shield", "blau", "−3" if r["deckung_mod"] else "+3", "für den Schützen" if r["deckung_mod"] else "beim Retten",
             "Ich will mich schützen", text=text)
    teil("Der Feind handelt", "Reagieren", "ARO", "shoot", "rot", "1", "Reaktion, kostet nichts",
         "Der Feind tut etwas. Was darf ich?", text=f"""
| Lage | Was geht |
|---|---|
| {name} **sieht** ihn | alles auf der Reaktionskarte |
| Sieht ihn nicht, aber er ist **näher als 8″** | Ausweichen, Reset |
| Weder noch | nichts (Ausnahme: Schablone oder Hackerangriff) |

Eine Reaktion pro feindlichem Befehl. Wer sie nicht ansagt, verliert sie.""")
    weit = f"bis **{r['dodge']}″**"
    teil("Der Feind handelt", "Ausweichen", "Dodge", "dodge", "violett", f"≤{r['ph']}", f"PH-Wurf · dann {r['dodge']}″",
         "Ich will ausweichen", f"PH:{p['ph']}", "KURZ", text=f"""
### So geht's
1. W20 ≤ **{r['ph']}**.
2. Ein Wurf gilt gegen **alle** Angriffe dieses Befehls.
3. Erfolg: nicht getroffen und {weit} bewegen.

### Meine Zahl ist nur {r['ph'] - 3}, wenn
- der Feind näher als 8″ ist, ich ihn aber **nicht sehe**, oder
- ich einer Schablone ohne Sicht auf den Schützen ausweiche, oder
- die Schablone von einer Mine oder anderen Falle kommt.""")
    teil("Der Feind handelt", "Reset und Warnen", "Reset / Look Out!", "reset", "blau", f"≤{p['wip']}",
         "WIP-Wurf", "Hacker oder ein Freund in Gefahr", f"WIP:{p['wip']}", "KURZ", text=f"""
### Reset: W20 ≤ {p['wip']}
- Gegen Hacker-Angriffe und gelenkte Schüsse. Du bist {"**hackbar**" if r["hackbar"] else "nicht hackbar"}.
- Damit wirst du auch eine **Markierung** los (Zahl {p['wip'] - 3}) oder ein **Festsetzen** IMM-B (Zahl {p['wip'] - 3}).

### Kameraden warnen (Look Out!)
- Du siehst den Feind.
- Deine anderen Figuren würfeln Ausweichen mit **PH −3** und dürfen sich zu ihm drehen.""")
    teil("Mir passiert etwas", "Würfeln", "Roll / Face to Face", "idle", "blau", "W20", "gleich oder kleiner gewinnt",
         "Wie wird gewürfelt?", text="""
### Normaler Wurf
Niemand hält dagegen: **gleich oder kleiner** als deine Zahl = Erfolg.

### Vergleichswurf
1. Beide würfeln.
2. Fehlwürfe wegräumen.
3. Ein höherer Erfolg streicht die niedrigeren des Gegners.

### Kritisch
Genau deine Zahl: schlägt jeden normalen Wurf. Haben beide einen Kritischen, scheitern beide.""")
    struktur_text = []
    if p.get("str") and "Remote Presence" in sk:
        struktur_text = [(p["w"], "bewusstlos (Stufe 1)"), (p["w"] + 1, "bewusstlos (Stufe 2)"), (p["w"] + 2, "tot")]
    else:
        struktur_text = [(p["w"], "bewusstlos: liegt, keine Befehle, keine Reaktion"), (p["w"] + 1, "tot")]
    tabelle = "\n".join(f"| {a} | {b} |" for a, b in struktur_text)
    zaeh = ""
    if "No Wound Incapacitation" in sk:
        zaeh += "\n\n**No Wound Incapacitation:** Statt bewusstlos kannst du normal weitermachen. Die nächste Wunde tötet."
    if "Dogged" in sk:
        zaeh += "\n\n**Dogged:** Statt bewusstlos kannst du diesen Zug weitermachen. Danach bist du tot."
    heil = "Nur ein Ingenieur" if p.get("str") else "Nur ein Arzt"
    teil("Mir passiert etwas", "Getroffen", "Saving Roll", "shield", "rot", f"≤{7 + p['arm']}",
         "Rettungswurf gegen ein Gewehr", "Ich werde getroffen", f"ARM:{p['arm']}", text=f"""
### Retten: 1 W20 je Treffer
Zahl = **Stärke der feindlichen Waffe + ARM {p['arm']}** (oder BTS {p['bts']}, wenn die Waffe das verlangt).{" In Deckung +3." if r["deckung"] else ""}

### Aushalten
| Wunden | Zustand |
|---|---|
{tabelle}{zaeh}

Bewusstlos: {heil} an deiner Base oder eine Sonderregel holt dich zurück.""")
    if "Religious Troop" in sk:
        nerv = ("Du **bestehst immer**, ohne Wurf, und bleibst stehen.\n\nWillst du trotzdem weg: "
                f"WIP-Wurf (≤ **{p['wip']}**). Bei Erfolg machst du, was unten steht.")
    elif "Courage" in sk:
        nerv = f"**Courage:** Du darfst ohne Wurf bestehen und stehen bleiben. Sonst WIP-Wurf ≤ **{p['wip']}**."
    else:
        nerv = f"WIP-Wurf ≤ **{p['wip']}**. Erfolg: Du bleibst stehen. Du darfst auch **absichtlich** scheitern."
    letzte = "hinlegen" if r["hinlegen"] else "nichts (du kannst dich nicht hinlegen)"
    teil("Mir passiert etwas", "Nervenprobe", "Guts Roll", "dodge", "violett", f"≤{p['wip']}", "Guts Roll · WIP",
         "Ich habe den Treffer überstanden", f"WIP:{p['wip']}", text=f"""
### Wann?
Am Ende des Befehls, wenn du retten musstest und noch stehst. Nicht im Nahkampf.

{nerv}

### Bei Misserfolg: das Erste, was geht
| Wahl | Was du tust |
|---|---|
| 1. | bis 2″ aus der Sicht der Angreifer |
| 2. | sonst bis 2″ in Deckung |
| 3. | sonst {letzte} |""")
    if d["lt"]:
        teil("Mir passiert etwas", f"{name} als Lieutenant", "Lieutenant", "idle", "orange", "+1", "eigener Befehl",
             f"Was, wenn {name} fällt?", text=f"""
### Solange du stehst
1 zusätzlicher Befehl, nur für {name}.

### Wenn du fällst
- Im nächsten Zug sind alle Figuren **irregulär**: kein gemeinsamer Befehlstopf.
- Am Ende dieses Zuges bestimmst du einen neuen Lieutenant.""")
    sktab, eqtab = {}, {}
    for tab, eintraege in ((sktab, d["skills"]), (eqtab, d["equip"])):
        for n, x in eintraege:
            tab.setdefault(n, []).extend(x)
    faehigkeiten.hacken(d, sktab, eqtab, name, teil)
    faehigkeiten.fireteam(d, sktab, name, teil)
    faehigkeiten.sonder(d, sktab, eqtab, r, name, teil)
    alle_s = [mit_zusatz(n, x) for n, x in d["skills"] if n != "Lieutenant"]
    alle_e = [mit_zusatz(n, x) for n, x in d["equip"]]
    rest = [mit_zusatz(w["name"], w["zusatz"]) for w in d["waffen"] if w not in haupt]
    zeilen = "".join(f"\n### {titel}\n" + "\n".join(f"- {x}" for x in werte) + "\n"
                     for titel, werte in (("Fähigkeiten", alle_s), ("Ausrüstung", alle_e), ("Weitere Waffen", rest))
                     if werte)
    if zeilen:
        teil("Mir passiert etwas", "Was kann ich noch?", "Skills", "idle", "blau", "+",
             "steht so in der Army", "Habe ich Besonderes?",
             text=zeilen + "\nZu Waffen ohne eigene Karte stehen die Regeln im Infinity-Wiki.")
    return "\n".join(z) + "\n"


def main(argv):
    alle = auftritte()
    neu, ohne = "--neu" in argv, "--ohne-deepseek" in argv
    wunsch = [a for a in argv if not a.startswith("--")]
    if "--liste" in argv:
        gesamt = fertig = 0
        for n in sorted(alle):
            var = dateien(n, ausruestungen(alle[n][1]))
            da = sum((ZIEL / f"{v['stem']}.md").exists() for v in var)
            gesamt, fertig = gesamt + len(var), fertig + da
            print(f"  {'fertig' if da == len(var) else 'offen '}  {n}  ({da} von {len(var)} Karten)")
        print(f"{len(alle)} Figuren, {fertig} von {gesamt} Karten vorhanden")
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
        nr, wo = alle[name]
        var = dateien(name, ausruestungen(wo))
        # zuerst die erste Karte der Figur: von ihr kommen die Rollensätze
        var.sort(key=lambda v: v["stem"] != slug(name))
        vorlage = ""
        for v in var:
            ziel = ZIEL / f"{v['stem']}.md"
            if ziel.exists() and not neu:
                if "--alle" not in argv:
                    stems.append(ziel.stem)
                print(f"{name}: gibt es schon ({ziel.name}), Text bleibt unverändert")
            else:
                d = v["d"]
                t = texte(name, d, buchtext(nr), ohne) if not vorlage else STANDARD
                text = karte(name, nr, d, t)
                ziel.write_text(uebernehmen(text, vorlage) if vorlage else text, encoding="utf-8")
                print(f"{name}: {ziel.relative_to(ROOT)}")
                stems.append(ziel.stem)
            kopfzeilen(ziel, nr, v["listen"])
            vorlage = vorlage or ziel.read_text(encoding="utf-8")
    if "--bauen" in argv and stems:
        subprocess.run([sys.executable, str(ROOT / "tools/baue_karten.py"), *stems]
                       + ([] if "--pdf" in argv else ["--nur-web"]), check=True)


if __name__ == "__main__":
    main(sys.argv[1:])
