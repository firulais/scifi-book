#!/usr/bin/env python3
"""Gemeinsames Hochladen aller publish-Dateien, ohne Rückfrage.

Zeigt, was online geht, committet docs, bilder und Kartentexte und pusht
Commit für Commit (GitHub nimmt je Push höchstens 2 GB). Mit --ton werden
am Ende die Fehler aus publish-fehler.txt gezeigt."""
import subprocess
import sys
from pathlib import Path

ROOT = Path.cwd()
ORDNER = ["docs", "bilder", "charakterbuch/karten"]
LINK = "https://firulais.github.io/scifi-book/"


def git(*a, check=True):
    r = subprocess.run(["git", "-c", "core.quotepath=off", *a], cwd=ROOT,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and r.returncode:
        sys.exit(f"FEHLER bei git {' '.join(a)}:\n{r.stdout}{r.stderr}")
    return r.stdout


def art(name):
    if name.endswith(".mp3"):
        return "Tondateien"
    if name.endswith(".pdf"):
        return "PDFs"
    if name.endswith(".html"):
        return "Seiten"
    if name.lower().endswith((".webp", ".png", ".jpg", ".jpeg")):
        return "Bilder"
    return "sonstige Dateien"


def main():
    git("add", *[o for o in ORDNER if (ROOT / o).exists()])
    neu = git("diff", "--cached", "--name-only").splitlines()
    zahl = {}
    for n in neu:
        zahl[art(n)] = zahl.get(art(n), 0) + 1
    text = ", ".join(f"{v} {k}" for k, v in sorted(zahl.items()))
    print("\nOnline geht:", text or "nichts Neues aus diesem Bau")

    gross = sum(p.stat().st_size for p in (ROOT / "docs").rglob("*") if p.is_file())
    if gross > 1_000_000_000:
        print(f"WARNUNG: docs ist {gross / 1e9:.1f} GB gross, GitHub erlaubt fuer Webseiten 1 GB.")

    if neu:
        git("commit", "-q", "-m", f"Veröffentlicht: {text}")
    git("pull", "--rebase", "--autostash")

    offen = git("status", "--porcelain").splitlines()
    if offen:
        print("\nNICHT hochgeladen (eigene Aenderungen ausserhalb der Webseite):")
        for z in offen[:20]:
            print("  ", z[3:])

    remote, zweig = git("rev-parse", "--abbrev-ref", "@{u}").strip().split("/", 1)
    commits = git("rev-list", "--reverse", "--first-parent", "@{u}..HEAD").split()
    for i, c in enumerate(commits, 1):
        print(f"Lade hoch {i}/{len(commits)} ...", flush=True)
        git("push", remote, f"{c}:refs/heads/{zweig}")

    fehler = ROOT / "publish-fehler.txt"
    if "--ton" in sys.argv and fehler.exists():
        print("\nFERTIG MIT FEHLERN beim Ton:")
        print(fehler.read_text(encoding="utf-8", errors="replace"))
        sys.exit(1)
    print(f"\nHochgeladen. Die Seite sollte in etwa 10 Minuten aktuell sein: {LINK}")


if __name__ == "__main__":
    main()
