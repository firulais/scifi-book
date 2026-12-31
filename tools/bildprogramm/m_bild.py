"""Civitai CLI aufrufen und das Bild als WebP unter dem Register-Namen speichern.
Wiederholung nur bei Netzfehler, wenn nachweislich nichts eingereicht wurde."""
import json
import re, subprocess, sys, time
from pathlib import Path
from gemeinsam import ARBEIT, ROOT, Fehler, config, als_programm


class Unklar(Fehler):
    """Auftrag wurde eingereicht, Ergebnis unbekannt: nicht erneut senden."""


class Gesperrt(Fehler):
    """Anmeldung/Guthaben: ganzer Lauf stoppt."""


def als_png(datei):
    """Die CLI nimmt nur PNG/JPEG. Muse leitet beim Bearbeiten das Format aus den
    Referenzen ab, --aspect-ratio zählt dann nicht: daher auf 2:3 zuschneiden (graue Ränder
    wurden von Muse ins Bild übernommen)."""
    from PIL import Image, ImageOps
    quelle = ROOT / datei
    ziel = ARBEIT / "ref" / (quelle.stem + "-2x3z.png")
    if not ziel.exists() or ziel.stat().st_mtime < quelle.stat().st_mtime:
        ziel.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(quelle) as bild:
            ImageOps.fit(bild.convert("RGB"), (1024, 1536), centering=(0.5, 0.15)).save(ziel, "PNG")
    return ziel


class Abgelehnt(Fehler):
    """Prompt vom Inhaltsfilter abgelehnt: nie erneut senden."""


def befehl(a, ordner):
    c = config()
    exe = c["civitai_exe"]
    if not Path(exe).exists():
        raise Gesperrt(f"Civitai CLI nicht gefunden: {exe} (config.json, civitai_exe)")
    text = a["prompt"]["text"]
    if a.get("referenzen"):
        namen = ", ".join(f"Bild {i + 1} = {r['name']}" for i, r in enumerate(a["referenzen"]))
        text += f" {c['referenz_hinweis']} {namen}."
    cmd = [exe] if not exe.endswith(".py") else [sys.executable, exe]
    inhalt = [text, "--ecosystem", c["ecosystem"], "--aspect-ratio", c["aspect_ratio"]]
    for r in a.get("referenzen", []):
        inhalt += ["--image", str(als_png(r["datei"]))]
    if a.get("muse2"):
        inhalt = ["--input", str(muse2_auftrag(cmd, inhalt, ordner))]
    return cmd + ["generate", *inhalt, "--yes", "--max-cost", str(c["max_cost_je_bild"]),
                  "--out-dir", str(ordner), "--out-name", "roh-{n}{ext}"]


def muse2_auftrag(cmd, inhalt, ordner):
    """--checkpoint scheitert bei Muse 2 (404 "Missing model file"): den Auftrag von
    der CLI bauen lassen (lädt die Referenzen hoch, kostenlos), Version eintragen."""
    r = subprocess.run(cmd + ["generate", *inhalt, "--print-input"], capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=900)
    try:
        auftrag = json.loads(r.stdout)
    except ValueError:
        aus = r.stdout + r.stderr
        art = Gesperrt if re.search(r"unauthorized|not logged in|forbidden|scope", aus, re.I) else Fehler
        raise art("Civitai (Auftrag bauen): " + aus[-400:])
    auftrag["model"] = {"id": config()["checkpoint_muse2"]}
    datei = ordner / "auftrag.json"
    datei.write_text(json.dumps(auftrag, ensure_ascii=False), encoding="utf-8")
    return datei


def run(a):
    from PIL import Image
    c = config()
    ziel = ROOT / a["abschnitt"]["datei"]
    if ziel.exists():
        raise Fehler(f"Zieldatei existiert schon: {ziel}")
    ordner = ARBEIT / "roh" / f"{a['satz']}-{a['nummer']:03d}"
    ordner.mkdir(parents=True, exist_ok=True)
    fertig = sorted(ordner.glob("roh-*"))
    if not fertig:
        if a.get("eingereicht"):
            raise Unklar("War schon eingereicht, kein Bild vorhanden. Auf civitai.com nachsehen; "
                         "danach mit --neu-senden wiederholen.")
        cmd = befehl(a, ordner)
        for versuch in (1, 2):
            a["eingereicht"] = True
            a.get("_sichern", lambda: None)()
            try:
                r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                                   errors="replace", timeout=900)
            except subprocess.TimeoutExpired:
                raise Unklar("Civitai CLI antwortet seit 15 Minuten nicht")
            aus = r.stdout + r.stderr
            (ordner / f"civitai-{int(time.time())}.log").write_text(aus, encoding="utf-8")
            fertig = sorted(ordner.glob("roh-*"))
            if fertig:
                break
            gesendet = "Generation submitted" in aus
            netz = r.returncode == 5 or re.search(r"deadline exceeded|Client\.Timeout|connection reset|timeout", aus, re.I)
            if netz and gesendet:
                raise Unklar("Netzfehler nach dem Einreichen: " + aus[-300:])
            a["eingereicht"] = False
            if re.search(r"prompt[^\n]*(flagged|refused)|content moderation", aus, re.I):
                raise Abgelehnt("Prompt abgelehnt: " + aus[-400:])
            if re.search(r"insufficient|not enough buzz|enough funds|exceeds your [^\n]*balance|unauthorized|not logged in|forbidden|scope", aus, re.I):
                raise Gesperrt(aus[-400:])
            if not (netz and versuch == 1):
                raise Fehler("Civitai: " + aus[-400:])
            time.sleep(float(__import__("os").environ.get("BILD_PAUSE", 20)))
    if not fertig:
        raise Fehler("Kein Bild erhalten")
    ziel.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(fertig[0]) as bild:
        bild.convert("RGB").save(ziel, "WEBP", quality=c["webp_qualitaet"])
        groesse = f"{bild.width}x{bild.height}"
    a["bild"] = {"datei": a["abschnitt"]["datei"], "modell": c["ecosystem"] + (" 2" if a.get("muse2") else ""), "groesse": groesse,
                 "buzz_geschaetzt": c["buzz_je_bild"]}


if __name__ == "__main__":
    als_programm(run)
