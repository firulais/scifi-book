"""Ort und Farben: Registerspalte 'Ort' plus Angaben zum Satz."""
from gemeinsam import config, als_programm


def run(a):
    a["ort"] = {"ort": a["abschnitt"]["zeile"].get("Ort", ""), "welt": config()["saetze"][a["satz"]]["ort"]}


if __name__ == "__main__":
    als_programm(run)
