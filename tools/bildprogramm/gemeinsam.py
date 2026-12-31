"""Gemeinsame Hilfen: Konfiguration, Arbeitsdatei, Register."""
import json, os, re, sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("BILD_ROOT", HIER.parent.parent))
ARBEIT = Path(os.environ.get("BILD_ARBEIT", HIER / "arbeit"))


class Fehler(Exception):
    """Fehler eines Moduls: Abschnitt wird nicht weiterbearbeitet."""


def config():
    pfad = Path(os.environ.get("BILD_CONFIG", HIER / "config.json"))
    return json.loads(pfad.read_text(encoding="utf-8"))


def lade(pfad):
    return json.loads(Path(pfad).read_text(encoding="utf-8"))


def speichere(pfad, daten):
    pfad = Path(pfad)
    pfad.parent.mkdir(parents=True, exist_ok=True)
    tmp = pfad.with_suffix(".tmp")
    tmp.write_text(json.dumps(daten, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(pfad)


def zellen(zeile):
    return [z.strip() for z in zeile.strip().strip("|").split("|")]


def register_zeilen(satz):
    """Liefert (spalten, {nummer: {spalte: wert}})."""
    pfad = ROOT / config()["saetze"][satz]["register"]
    spalten, zeilen = None, {}
    for z in pfad.read_text(encoding="utf-8").splitlines():
        if z.startswith("| Abschnitt"):
            spalten = [s.split(" (")[0] for s in zellen(z)]
        elif spalten and re.match(r"\|\s*\d+\s*\|", z):
            werte = zellen(z)
            if len(werte) != len(spalten):
                raise Fehler(f"Registerzeile hat {len(werte)} statt {len(spalten)} Spalten: {z[:60]}")
            zeilen[int(werte[0])] = dict(zip(spalten, werte))
    if not zeilen:
        raise Fehler(f"Keine Zeilen in {pfad}")
    return spalten, zeilen


def als_programm(funktion):
    """Jedes Modul ist einzeln startbar: python m_xyz.py arbeit.json"""
    if len(sys.argv) != 2:
        sys.exit("Aufruf: python <modul>.py <arbeit.json>")
    daten = lade(sys.argv[1])
    funktion(daten)
    speichere(sys.argv[1], daten)
    print("ok")
