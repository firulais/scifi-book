"""Feste Stilzeile und Regeln aus der Konfiguration."""
from gemeinsam import config, als_programm


def run(a):
    c = config()
    a["stil"] = {"stilzeile": c["stilzeile"], "regeln": c["regeln"], "format": c["aspect_ratio"]}


if __name__ == "__main__":
    als_programm(run)
