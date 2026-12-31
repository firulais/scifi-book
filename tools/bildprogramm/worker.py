"""Worker: ruft die Module nacheinander auf und behält die Kontrolle. Ohne --echt kostet nichts."""
import argparse, datetime, os, sys
from gemeinsam import ARBEIT, Fehler, config, lade, register_zeilen, speichere
import kontaktbogen, m_abschnitt, m_bild, m_figuren, m_ort, m_prompt_deepseek, m_prompt_liste
import m_referenzen, m_register, m_stil, m_text


def quelle_fuer(a, wahl):
    if wahl != "auto":
        return wahl
    return "liste" if len(a["abschnitt"]["zeile"].get("Prompt", "")) >= 40 else "deepseek"


def bearbeite(a, o, sichern):
    """Ein Abschnitt. Schritte, die schon in der Arbeitsdatei stehen, werden nicht wiederholt."""
    m_abschnitt.run(a)
    quelle = quelle_fuer(a, o.prompts)
    if a.get("prompt") and a["prompt"]["quelle"] != quelle and not a.get("eingereicht"):
        del a["prompt"]
    try:
        m_text.run(a)
    except Fehler:
        if quelle == "deepseek":
            raise
    m_figuren.run(a); sichern()
    m_referenzen.run(a); m_ort.run(a); m_stil.run(a); sichern()
    if not a.get("prompt"):
        if quelle == "liste":
            m_prompt_liste.run(a)
        elif o.echt or o.nur_prompt:
            m_prompt_deepseek.run(a)
        else:
            a["prompt"] = {"quelle": "deepseek", "text": "(Probelauf: DeepSeek nicht aufgerufen)"}
        sichern()
    if not o.echt:
        return
    a["_sichern"] = sichern
    m_bild.run(a); a.pop("_sichern", None); sichern()
    m_register.run(a)


def main(argv=None):
    c = config()
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--satz", default="g3", choices=list(c["saetze"]))
    p.add_argument("--prompts", default="auto", choices=["auto", "liste", "deepseek"])
    p.add_argument("--echt", action="store_true", help="Bilder erzeugen (kostet Buzz)")
    p.add_argument("--nur-prompt", action="store_true", help="DeepSeek aufrufen, aber kein Bild")
    p.add_argument("--probe", type=int, help="nur N Abschnitte")
    p.add_argument("--von", type=int, default=1)
    p.add_argument("--bis", type=int, default=999)
    p.add_argument("--max-buzz", type=int, default=500)
    p.add_argument("--referenzen", type=int, default=c["max_referenzen"])
    p.add_argument("--neu-senden", action="store_true")
    o = p.parse_args(argv)

    try:
        offen = list(m_abschnitt.offene(o.satz, o.von, o.bis))
    except Fehler as e:
        sys.exit(str(e))
    if o.probe is not None:
        offen = offen[: o.probe]
    art = "ECHT" if o.echt else "PROBELAUF (kein Bild, kein Buzz)"
    print(f"{art}: Satz {o.satz}, {len(offen)} offene Abschnitte, Prompts: {o.prompts}, "
          f"geschätzt {len(offen) * c['buzz_je_bild']} Buzz, Grenze {o.max_buzz}")
    fertig, fehler, folge, buzz = [], [], 0, 0
    for nr in offen:
        if o.echt and buzz + c["buzz_je_bild"] > o.max_buzz:
            print(f"Budget erreicht ({buzz} von {o.max_buzz} Buzz). Stopp.")
            break
        name = f"{o.satz}-{nr:03d}"
        datei = ARBEIT / ("arbeit" if o.echt else "probe") / f"{name}.json"
        a = lade(datei) if o.echt and datei.exists() else {"satz": o.satz, "nummer": nr}
        a["max_referenzen"] = o.referenzen
        if o.neu_senden:
            a.pop("eingereicht", None)
        sichern = lambda: speichere(datei, {k: v for k, v in a.items() if k != "_sichern"})
        try:
            bearbeite(a, o, sichern)
        except Fehler as e:
            a.pop("_sichern", None)
            a["fehler"] = str(e)
            sichern()
            fehler.append(nr)
            folge += 1
            if isinstance(e, m_bild.Unklar):
                buzz += c["buzz_je_bild"]
            print(f"[{name}] FEHLER: {e}")
            if isinstance(e, m_bild.Gesperrt):
                print("Anmeldung oder Guthaben: Lauf gestoppt.")
                break
            if folge >= 3:
                print("3 Fehler hintereinander. Stopp.")
                break
            continue
        folge = 0
        a.pop("fehler", None)
        sichern()
        refs = len(a.get("referenzen", []))
        print(f"[{name}] ok, Prompt aus {a['prompt']['quelle']}, {refs} Referenzen")
        if o.echt:
            buzz += c["buzz_je_bild"]
            fertig.append(a["bild"]["datei"])
            zeit = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
            speichere(ARBEIT / "laeufe" / f"{name}-{zeit}.json", lade(datei))
            datei.unlink()
    bogen = kontaktbogen.baue(fertig)
    print(f"Fertig: {len(fertig)} Bilder, {len(fehler)} Fehler {fehler if fehler else ''}, ca. {buzz} Buzz"
          + (f", Kontaktbogen: {bogen}" if bogen else ""))
    return 1 if fehler else 0


if __name__ == "__main__":
    for strom in (sys.stdout, sys.stderr):
        strom.reconfigure(errors="replace")
    sys.exit(main())
