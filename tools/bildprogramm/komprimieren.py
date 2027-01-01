#!/usr/bin/env python3
"""Neue Bilder unter bilder/ verkleinern (WebP, gleiche Auflösung), bevor sie committet werden.

Bearbeitet nur, was noch in keinem Commit steht: mit `git add` vorgemerkte neue und
noch nicht vorgemerkte Dateien. Die Originale bleiben unter _originale/ (nicht im Git).
Vorgemerkte Dateien werden danach neu vorgemerkt. Es wird nichts committet.
"""
import io, os, shutil, subprocess, sys
from pathlib import Path

from PIL import Image

QUALITAET = 82
ROOT = Path(__file__).resolve().parents[2]
ABLAGE = ROOT / "_originale"


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True,
                          capture_output=True).stdout.decode("utf-8")


def liste(*args):
    return [p for p in git(*args).split("\0") if p.lower().endswith(".webp")]


def main():
    vorgemerkt = liste("diff", "--cached", "--name-only", "--diff-filter=A", "-z", "--", "bilder")
    neu = liste("ls-files", "--others", "--exclude-standard", "-z", "--", "bilder")
    dateien = sorted(set(vorgemerkt + neu))
    if not dateien:
        print("Keine neuen Bilder gefunden. Schon committete Bilder werden nicht angefasst.")
        return 0
    vorher = nachher = anzahl = 0
    fehler = []
    for i, name in enumerate(dateien, 1):
        datei, original = ROOT / name, ABLAGE / name
        try:
            zeit = datei.stat().st_mtime_ns
            if original.exists():
                if original.stat().st_mtime_ns == zeit:
                    continue  # schon verkleinert
                n = 2  # neu erzeugtes Bild am selben Platz: altes Original behalten
                while original.with_stem(f"{Path(name).stem}-{n}").exists():
                    n += 1
                original = original.with_stem(f"{Path(name).stem}-{n}")
            alt = datei.stat().st_size
            puffer = io.BytesIO()
            with Image.open(datei) as bild:
                bild.convert("RGB").save(puffer, "WEBP", quality=QUALITAET, method=6)
            if len(puffer.getvalue()) >= alt * 0.9:
                continue  # lohnt nicht
            original.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(datei, original)
            datei.write_bytes(puffer.getvalue())
            stand = original.stat().st_mtime_ns
            os.utime(datei, ns=(stand, stand))
            vorher += alt
            nachher += len(puffer.getvalue())
            anzahl += 1
        except Exception as e:  # ein defektes Bild hält die anderen nicht auf
            fehler.append(f"{name}: {e}")
        if i % 50 == 0:
            print(f"  {i} von {len(dateien)} geprüft")
    for i in range(0, len(vorgemerkt), 100):
        git("add", "--", *vorgemerkt[i:i + 100])
    mb = 1024 * 1024
    print(f"{len(dateien)} neue Bilder, {anzahl} verkleinert: {vorher / mb:.0f} MB -> {nachher / mb:.0f} MB")
    if anzahl:
        print(f"Originale: {ABLAGE}")
    for f in fehler:
        print("FEHLER", f)
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="replace")
    sys.exit(main())
