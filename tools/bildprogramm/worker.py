"""Worker: ruft die Module nacheinander auf und behält die Kontrolle. Ohne --echt kostet nichts."""
import argparse
import json, datetime, os, sys, time
from pathlib import Path
from gemeinsam import ARBEIT, ROOT, Fehler, config, lade, register_zeilen, speichere
import kontaktbogen, m_abschnitt, m_bild, m_figuren, m_ort, m_prompt_deepseek, m_prompt_liste
import itertools
import m_referenzen, m_register, m_stil, m_text


def melde(text):
    """Auf den Bildschirm und in arbeit/lauf.log (zum Nachlesen am Morgen)."""
    print(text, flush=True)
    ARBEIT.mkdir(parents=True, exist_ok=True)
    with (ARBEIT / "lauf.log").open("a", encoding="utf-8") as f:
        f.write(f"{datetime.datetime.now():%d.%m. %H:%M:%S} {text}\n")


def wach_bleiben():
    """Windows: Rechner während des Laufs nicht in den Ruhezustand schicken."""
    if os.name == "nt":
        import ctypes
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)


def quelle_fuer(a, wahl):
    if wahl != "auto":
        return wahl
    return "liste" if len(a["abschnitt"]["zeile"].get("Prompt", "")) >= 40 else "deepseek"


def ersatz_fuer(name):
    """Von Hand festgelegtes Motiv aus ersatz.json, z. B. nach einem abgelehnten Prompt."""
    datei = Path(__file__).with_name("ersatz.json")
    return json.loads(datei.read_text(encoding="utf-8")).get(name) if datei.exists() else None


def bearbeite(a, o, sichern):
    """Ein Abschnitt. Schritte, die schon in der Arbeitsdatei stehen, werden nicht wiederholt."""
    m_abschnitt.run(a)
    ersatz = ersatz_fuer(f"{a['satz']}-{a['nummer']:03d}")
    if ersatz:
        a["abschnitt"]["zeile"]["Figuren"] = ersatz["figuren"]
    quelle = "ersatz" if ersatz else quelle_fuer(a, o.prompts)
    if a.get("prompt") and a["prompt"]["quelle"] != quelle and not a.get("eingereicht"):
        del a["prompt"]
    if ersatz:
        a["text"] = ""  # keine weiteren Figuren aus dem Abschnittstext
    else:
        try:
            m_text.run(a)
        except Fehler:
            if quelle == "deepseek":
                raise
    m_figuren.run(a); sichern()
    m_referenzen.run(a); m_ort.run(a); m_stil.run(a); sichern()
    if not a.get("prompt"):
        if ersatz:
            s = a["stil"]
            a["prompt"] = {"quelle": "ersatz", "szene": ersatz["szene"],
                           "text": f"{s['stilzeile']}. {a['ort']['welt']}. {ersatz['szene']} {s['regeln']}"}
        elif quelle == "liste":
            m_prompt_liste.run(a)
        elif o.echt or o.nur_prompt:
            m_prompt_deepseek.run(a)
        else:
            a["prompt"] = {"quelle": "deepseek", "text": "(Probelauf: DeepSeek nicht aufgerufen)"}
        sichern()
    if "anwesend" in a["prompt"]:  # nur Vorlagen von Personen, die wirklich in der Szene sind
        a["figuren"] = [f for f in a["figuren"] if f["name"] in a["prompt"]["anwesend"]]
        m_referenzen.run(a); sichern()
    if not o.echt:
        return
    a["_sichern"] = sichern
    m_bild.run(a); a.pop("_sichern", None); sichern()
    m_register.run(a)


def main(argv=None):
    c = config()
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--satz", default="g3", choices=list(c["saetze"]) + ["alle"])
    p.add_argument("--nacht", action="store_true", help="bei Fehlerserien warten statt abbrechen")
    p.add_argument("--prompts", default="auto", choices=["auto", "liste", "deepseek"])
    p.add_argument("--echt", action="store_true", help="Bilder erzeugen (kostet Buzz)")
    p.add_argument("--nur-prompt", action="store_true", help="DeepSeek aufrufen, aber kein Bild")
    p.add_argument("--probe", type=int, help="nur N Abschnitte")
    p.add_argument("--liste", help="nur die Abschnitte aus dieser JSON-Datei: {Satz: {Nummer: ...}}")
    p.add_argument("--von", type=int, default=1)
    p.add_argument("--bis", type=int, default=999)
    p.add_argument("--max-buzz", type=int, default=500)
    p.add_argument("--referenzen", type=int, default=c["max_referenzen"])
    p.add_argument("--neu-senden", action="store_true")
    p.add_argument("--muse2", action="store_true", help="Muse Image 2 statt Muse Image")
    o = p.parse_args(argv)

    saetze = list(c["saetze"]) if o.satz == "alle" else [o.satz]
    nur = lade(o.liste) if o.liste else None
    offen, gruppen = [], []
    try:
        for satz in saetze:
            if nur is not None and satz not in nur:
                continue
            teil = [nr for nr in m_abschnitt.offene(satz, o.von, o.bis) if nur is None or str(nr) in nur[satz]]
            gruppen.append([(satz, nr) for nr in (teil if o.probe is None else teil[: o.probe])])
        # reihum je Satz ein Bild, damit Fehler in jedem Satz früh sichtbar sind
        offen = [x for runde in itertools.zip_longest(*gruppen) for x in runde if x]
    except Fehler as e:
        sys.exit(str(e))
    braucht_deepseek = o.prompts == "deepseek" or any(
        satz not in ("g2", "g3") for satz, _ in offen) and o.prompts == "auto"
    if (o.echt or o.nur_prompt) and braucht_deepseek and not os.environ.get("DEEPSEEK_API_KEY", "").strip():
        sys.exit("DEEPSEEK_API_KEY fehlt (nötig für Band 4/5). Nichts gestartet.")
    wach_bleiben()
    art = "ECHT" if o.echt else "PROBELAUF (kein Bild, kein Buzz)"
    melde(f"{art}: Satz {o.satz}, {len(offen)} offene Abschnitte, Prompts: {o.prompts}, "
          f"geschätzt {len(offen) * c['buzz_je_bild']} Buzz, Grenze {o.max_buzz}")
    fertig, fehler, folge, buzz, unklar, abgelehnt = [], [], 0, 0, 0, 0
    for satz, nr in offen:
        if o.echt and buzz + c["buzz_je_bild"] > o.max_buzz:
            melde(f"Budget erreicht ({buzz} von {o.max_buzz} Buzz). Stopp.")
            break
        name = f"{satz}-{nr:03d}"
        start = time.time()
        datei = ARBEIT / ("arbeit" if o.echt else "probe") / f"{name}.json"
        a = lade(datei) if o.echt and datei.exists() else {"satz": satz, "nummer": nr}
        a["max_referenzen"] = o.referenzen
        a["muse2"] = o.muse2
        if o.neu_senden:
            a.pop("abgelehnt", None)
            a.pop("eingereicht", None)
        ersatz = ersatz_fuer(name)
        if ersatz and a.get("prompt", {}).get("szene") != ersatz["szene"]:
            for alt in ("abgelehnt", "eingereicht", "prompt"):  # neues Motiv, neuer Versuch
                a.pop(alt, None)
        if o.echt and a.get("abgelehnt"):
            melde(f"[{name}] übersprungen: Prompt wurde schon abgelehnt (mit --neu-senden erzwingen)")
            continue
        sichern = lambda: speichere(datei, {k: v for k, v in a.items() if k != "_sichern"})
        try:
            bearbeite(a, o, sichern)
        except Exception as e:  # ein Fehler beendet nie den ganzen Lauf unbemerkt
            a.pop("_sichern", None)
            a["fehler"] = str(e)
            sichern()
            fehler.append(name)
            folge += 1
            if isinstance(e, m_bild.Unklar):
                buzz += c["buzz_je_bild"]
                unklar += 1
            melde(f"[{name}] FEHLER: {e}")
            if isinstance(e, m_bild.Abgelehnt):
                a["abgelehnt"] = True
                sichern()
                abgelehnt += 1
                if abgelehnt >= 3:
                    melde("3 abgelehnte Prompts: Stopp, damit das Konto nicht gesperrt wird.")
                    break
                folge -= 1
            if isinstance(e, m_bild.Gesperrt):
                melde("Guthaben oder Anmeldung (Grund siehe oben): Lauf gestoppt.")
                break
            if unklar >= 5:
                melde("5 Aufträge mit unklarem Ergebnis: Stopp, bitte auf civitai.com nachsehen.")
                break
            if folge >= 3:
                if not o.nacht:
                    melde("3 Fehler hintereinander. Stopp.")
                    break
                if folge >= 30:
                    melde("30 Fehler hintereinander. Stopp.")
                    break
                if folge % 3 == 0:
                    melde("Fehlerserie: 10 Minuten Pause, dann weiter.")
                    time.sleep(float(os.environ.get("BILD_NACHTPAUSE", 600)))
            continue
        folge = 0
        a.pop("fehler", None)
        sichern()
        refs = len(a.get("referenzen", []))
        melde(f"[{name}] ok, Prompt aus {a['prompt']['quelle']}, {refs} Referenzen, {time.time() - start:.0f} s")
        if o.echt:
            buzz += c["buzz_je_bild"]
            fertig.append(a["bild"]["datei"])
            kontaktbogen.baue(fertig[-20:])  # schon während des Laufs ansehen
            melde(f"          Bild: {ROOT / a['bild']['datei']}")
            zeit = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
            speichere(ARBEIT / "laeufe" / f"{name}-{zeit}.json", lade(datei))
            datei.unlink()
    bogen = kontaktbogen.baue(fertig)
    melde(f"Fertig: {len(fertig)} Bilder, {len(fehler)} Fehler {fehler if fehler else ''}, ca. {buzz} Buzz"
          + (f", Kontaktbogen: {bogen}" if bogen else ""))
    return 1 if fehler else 0


if __name__ == "__main__":
    for strom in (sys.stdout, sys.stderr):
        strom.reconfigure(errors="replace")
    sys.exit(main())
