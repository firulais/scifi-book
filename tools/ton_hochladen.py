#!/usr/bin/env python3
"""Neue oder geänderte MP3 aus docs/assets/audio/ in die Audio-Repos kopieren.

python tools/ton_hochladen.py          nur kopieren und anzeigen
python tools/ton_hochladen.py --push   zusätzlich committen und hochladen
Die Audio-Repos (scifi-audio-1 bis -5) liegen neben diesem Ordner.
"""
import filecmp
import shutil
import subprocess
import sys

import pfade

QUELLE = pfade.WURZEL / "docs" / "assets" / "audio"
ORDNER = {1: ["haupt", "shasvastii"], 2: ["band2"], 3: ["band3"],
          4: ["band4", "band4-aleph"], 5: ["band5", "band5-aleph"]}


def dateien(nr):
    for name in ORDNER[nr]:
        yield from (QUELLE / name).glob("*.mp3")
    if nr == 1:  # Band 1 liegt zusätzlich direkt im Hauptordner
        yield from (p for p in QUELLE.glob("*.mp3") if not p.name.startswith("ambient-band"))


for nr in ORDNER:
    ziel = pfade.WURZEL.parent / f"scifi-audio-{nr}"
    if not (ziel / ".git").is_dir():
        print(f"Band {nr}: {ziel.name} fehlt, bitte neben diesen Ordner klonen")
        continue
    neu = 0
    for datei in dateien(nr):
        nach = ziel / datei.relative_to(QUELLE)
        if nach.exists() and filecmp.cmp(datei, nach, shallow=False):
            continue
        nach.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(datei, nach)
        neu += 1
    print(f"Band {nr}: {neu} neue oder geänderte Dateien")
    if neu and "--push" in sys.argv:
        for befehl in (["add", "-A"], ["commit", "-m", f"Ton Band {nr}"], ["push"]):
            subprocess.run(["git", "-C", str(ziel), *befehl], check=True)
