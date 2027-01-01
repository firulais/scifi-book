"""Wandelt die Hörbuch-MP3 in Opus (WebM) um. Originale bleiben unverändert.

Aufruf:  python tools/opus.py [--kbit 20] [--quelle ORDNER] [--ziel ORDNER]
Braucht ffmpeg im Suchpfad. Vorhandene Zieldateien werden übersprungen.
"""
import argparse, os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]


def wandle(mp3, ziel, kbit):
    aus = ziel / (mp3.stem + ".webm")
    if aus.exists() and aus.stat().st_mtime >= mp3.stat().st_mtime:
        return mp3, aus, True
    tmp = aus.with_suffix(".tmp")
    ok = subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3), "-vn", "-ac", "1",
         "-c:a", "libopus", "-b:a", f"{kbit}k", "-application", "audio", "-f", "webm", str(tmp)]
    ).returncode == 0
    if ok:
        os.replace(tmp, aus)
    else:
        tmp.unlink(missing_ok=True)
    return mp3, aus, ok


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--kbit", type=int, default=20)
    p.add_argument("--quelle", type=Path, default=WURZEL / "docs/assets/audio")
    p.add_argument("--ziel", type=Path, default=WURZEL / "_opus")
    a = p.parse_args()
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg fehlt. Unter Windows:  winget install Gyan.FFmpeg  (danach cmd neu öffnen)")
    dateien = sorted(a.quelle.glob("*.mp3"))
    a.ziel.mkdir(parents=True, exist_ok=True)
    alt = neu = fehler = 0
    with ThreadPoolExecutor(os.cpu_count() or 4) as pool:
        for i, (mp3, aus, ok) in enumerate(pool.map(lambda f: wandle(f, a.ziel, a.kbit), dateien), 1):
            if ok:
                alt += mp3.stat().st_size
                neu += aus.stat().st_size
            else:
                fehler += 1
                print("Fehler:", mp3.name)
            if i % 250 == 0:
                print(f"{i}/{len(dateien)}")
    print(f"{len(dateien)} Dateien, Fehler: {fehler}")
    print(f"MP3 {alt/1048576:.0f} MiB -> Opus {neu/1048576:.0f} MiB ({a.ziel})")


if __name__ == "__main__":
    main()
