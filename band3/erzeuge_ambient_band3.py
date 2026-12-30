#!/usr/bin/env python3
"""Ambient-Loops Band 3 La Vuelta Schiff je Akt für das Hörbuch erzeugen (Weg C).

Eigene, rechtefreie Klangflächen, nur Python-Standardbibliothek.
Ergebnis: docs/assets/audio/ambient-band3-akt1..5.mp3 (Loop etwa 2 Minuten),
mit ffmpeg; ohne ffmpeg als .wav daneben.

Aufruf: python tools/hoerbuch/erzeuge_ambient.py
"""
import math
import random
import shutil
import struct
import subprocess
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ZIEL = ROOT / "docs" / "assets" / "audio"
import os
if os.environ.get("AMBIENT_ZIEL"): ZIEL = Path(os.environ["AMBIENT_ZIEL"])
RATE = 22050
DAUER = 120  # Sekunden je Loop

# Akkorde je Akt (Frequenzen in Hz), Grundton + Farbe
AKTE = {
    1: dict(akkord=[110.0, 164.81, 220.0, 293.66], regen=0.22, puls=0.25,
            glocke=587.33, hell=0.55),         # Schiffsmesse, Liste
    2: dict(akkord=[130.81, 196.0, 261.63, 392.0], regen=0.05, puls=0.5,
            glocke=659.25, hell=0.8),          # Mario Spur, Kapelle
    3: dict(akkord=[82.41, 123.47, 185.0, 246.94], regen=0.10, puls=0.5,
            glocke=0.0, hell=0.35),            # Zwei Befehle, Streit
    4: dict(akkord=[65.41, 98.0, 146.83, 220.0], regen=0.18, puls=2.0,
            glocke=0.0, hell=0.3),             # Sin-Eater wartet, Puls
    5: dict(akkord=[98.0, 146.83, 196.0, 293.66], regen=0.08, puls=0.25,
            glocke=587.33, hell=0.65),         # 293 Punkte, Küche
}


def erzeuge(akt, cfg):
    random.seed(2000 + akt)
    n = RATE * DAUER
    samples = [0.0] * n
    # Pad-Akkord mit langsamem Atmen, Frequenzen auf Loop-Länge gerundet
    for i, freq in enumerate(cfg["akkord"]):
        zyklen = round(freq * DAUER)
        f = zyklen / DAUER
        phase = random.uniform(0, 6.283)
        amp = 0.16 / (i + 1)
        for s in range(n):
            t = s / RATE
            atmen = 0.75 + 0.25 * math.sin(2 * math.pi * t / 24 + phase)
            samples[s] += amp * atmen * math.sin(2 * math.pi * f * t + phase)
            samples[s] += amp * 0.3 * cfg["hell"] * math.sin(
                4 * math.pi * f * t + phase)
    # Regen: gefiltertes Rauschen
    if cfg["regen"]:
        wert = 0.0
        for s in range(n):
            wert += 0.08 * (random.uniform(-1, 1) - wert)
            samples[s] += cfg["regen"] * wert
    # Puls: weicher tiefer Schlag
    if cfg["puls"]:
        abstand = int(RATE / cfg["puls"])
        for start in range(0, n, abstand):
            for s in range(start, min(n, start + RATE // 3)):
                t = (s - start) / RATE
                samples[s] += 0.20 * math.exp(-9 * t) * math.sin(
                    2 * math.pi * 55 * t)
    # Ferne Glocke alle 30 Sekunden
    if cfg["glocke"]:
        for start in range(RATE * 7, n, RATE * 30):
            for s in range(start, min(n, start + RATE * 3)):
                t = (s - start) / RATE
                samples[s] += 0.05 * math.exp(-1.6 * t) * (
                    math.sin(2 * math.pi * cfg["glocke"] * t)
                    + 0.4 * math.sin(2 * math.pi * cfg["glocke"] * 2.76 * t))
    # Nahtloser Loop: Ende mit Anfang überblenden
    blende = RATE * 2
    for s in range(blende):
        anteil = s / blende
        samples[s] = samples[s] * anteil + samples[n - blende + s] * (1 - anteil)
    samples = samples[:n - blende]
    # Normalisieren auf -14 dB Spitze
    spitze = max(abs(x) for x in samples) or 1.0
    faktor = 0.20 / spitze
    return [max(-1.0, min(1.0, x * faktor)) for x in samples]


def main():
    ZIEL.mkdir(parents=True, exist_ok=True)
    ffmpeg = shutil.which("ffmpeg")
    for akt, cfg in AKTE.items():
        samples = erzeuge(akt, cfg)
        wav = ZIEL / f"ambient-band3-akt{akt}.wav"
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(RATE)
            w.writeframes(b"".join(
                struct.pack("<h", int(x * 32767)) for x in samples))
        if ffmpeg:
            mp3 = ZIEL / f"ambient-band3-akt{akt}.mp3"
            subprocess.run([ffmpeg, "-y", "-i", str(wav), "-ac", "1",
                            "-b:a", "64k", str(mp3)],
                           check=True, capture_output=True)
            wav.unlink()
            print(f"Akt {akt}: {mp3.name} ({mp3.stat().st_size // 1024} KB)")
        else:
            print(f"Akt {akt}: {wav.name} (ffmpeg fehlt, WAV statt MP3)")


if __name__ == "__main__":
    sys.exit(main())
