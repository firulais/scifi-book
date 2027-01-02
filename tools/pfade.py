"""Zentrale Pfade. Baende stehen in baende/bandNN/band.json."""
import json
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
# Nachbar-Repos liegen im selben Ordner wie dieses Repo.
ARBEIT = WURZEL.parent / "scifi-arbeit"
BILDER_REPO = WURZEL.parent / "scifi-bilder"


def baende():
    """Alle Baende, nach Nummer sortiert."""
    dateien = sorted(WURZEL.glob("baende/band*/band.json"))
    return [json.loads(d.read_text(encoding="utf-8")) for d in dateien]


def pruefen():
    """Meldet Ordner aus band.json, die es nicht gibt."""
    fehlt = []
    for band in baende():
        pfade = [s["manuskript"] for s in band["sichtweisen"]] + [band["missionen"]]
        fehlt += [p for p in pfade if not (WURZEL / p).is_dir()]
    return fehlt


if __name__ == "__main__":
    fehlt = pruefen()
    print(f"{len(baende())} Baende, fehlende Ordner: {fehlt or 'keine'}")
    raise SystemExit(1 if fehlt else 0)
