#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hörbuch-Build Playable Books Human Sphere (Band 1/2/3/Shasvastii, Band 4/5 je PanO+ALEPH) - läuft lokal auf unclesrouges Rechner.

Erzeugt aus denselben Manuskript-Dateien wie Buch und HTML-Seite:
  - Phase 1: die 100 Default-Abschnitte des Haupttracks (je Akt 20)
  - Phase 2: die übrigen 180 Abschnitte (spielbar 280/280)
  - 280 Tracks spielbar (Haupttext + Entscheidungs-Outro)
  - 5 lineare Akt-Dateien + M4B + Default-Playlist (.m3u) für "Auto weiter"
  - docs/hoerbuch.html Spieler mit Auto-weiter-Schalter

Engines: edge (edge-tts, Stimme online von Microsoft) oder piper (offline).
Cache mit Prüfsumme: Abbruch und Wiederaufnahme kosten keine fertigen Abschnitte.

Aufruf über build_hoerbuch.bat oder direkt:
  python baue_hoerbuch.py check|probe|phase1|phase2|alles|assemble|player
"""
import argparse
import asyncio
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(os.environ.get("HOERBUCH_ROOT") or Path(__file__).resolve().parents[2])
TOOL_DIR = Path(__file__).resolve().parent
MANUSKRIPT = ROOT / "band1" / "manuskript"
OUT = ROOT / "hoerbuch"
CACHE = OUT / "cache"
DOCS = Path(os.environ.get("HOERBUCH_DOCS") or ROOT / "docs")
AUDIO_DOCS = DOCS / "assets" / "audio"

# Band-Konfiguration: --band band1|band2|band3|shasvastii|band4|band4-aleph|band5|band5-aleph
# Audio getrennt: Band 1 wie bisher docs/assets/audio/, andere darunter.
# Stimme je Band (unclesrouge 2026-12-28): Band 1 Thorsten, Shasvastii Kerstin,
# Band 2 Ramona, Band 3 Karlsson. --stimme ueberschreibt ausdruecklich.
BAENDER = {
 "band1": dict(titel="Open or Burn", label="Band 1 · PanO Track", band_wort="eins", stimme="de_DE-thorsten-medium",
   manuskript="band1/manuskript", audio="", spieler="hoerbuch.html",
   ambient="ambient-akt", bild="abschnitt-", missionen="missionen.html",
   gelesen="band1", svg=["mission1-hafen.svg","mission2-klinik.svg","mission3-wegwerfagenten.svg","mission4-samen.svg","mission5-silk-anlage.svg"]),
 "band2": dict(titel="Paper Flag", label="Band 2", band_wort="zwei", stimme="de_DE-ramona-low",
   manuskript="band2/manuskript", audio="band2", spieler="hoerbuch2.html",
   ambient="ambient-band2-akt", bild="band2-abschnitt-", missionen="missionen2.html",
   gelesen="band2", svg=["mission1-konvoi.svg","mission2-zeremonie.svg","mission3-veteranenlager.svg","mission4-sandtrap.svg","mission5-namensliste.svg"]),
 "band3": dict(titel="Two Lieutenants", label="Band 3", band_wort="drei", stimme="de_DE-karlsson-low",
   manuskript="band3/manuskript", audio="band3", spieler="hoerbuch3.html",
   ambient="ambient-band3-akt", bild="band3-abschnitt-", missionen="missionen3.html",
   gelesen="band3", svg=["mission1-liste.svg","mission2-mario.svg","mission3-zwei-befehle.svg","mission4-sin-eater.svg","mission5-293-punkte.svg"]),
 "shasvastii": dict(titel="Open or Burn — Shasvastii-Track", label="Band 1 · Shasvastii-Track", band_wort="eins", stimme="de_DE-kerstin-low",
   manuskript="band1-shasvastii/manuskript", audio="shasvastii", spieler="hoerbuch-shasvastii.html",
   ambient="ambient-akt", bild="shasvastii-abschnitt-", missionen="missionen.html",
   gelesen="band1-shasvastii", svg=["mission1-hafen.svg","mission2-klinik.svg","mission3-wegwerfagenten.svg","mission4-samen.svg","mission5-silk-anlage.svg"]),
 # Band 4/5 (Vorbereitung 2026-12-29, kein Audio): Stimmen sind VORSCHLAG
 # aus KONZEPT-HOERBUCH-BAND4-5.md (HB45-01/HB45-02), erst nach Hoerproben
 # Abschnitt 1 je Track festlegen. PanO eva_k, ALEPH pavoque, Band 5 gleiche
 # Track-Stimmen wie Band 4 (Mara/Sela-Kontinuitaet) statt neuer Stimmen.
 "band4": dict(titel="No Orders", label="Band 4 · PanO-Track", band_wort="vier", stimme="de_DE-eva_k-x_low",
   manuskript="band4/manuskript-pano", audio="band4", spieler="hoerbuch4.html",
   ambient="ambient-band4-akt", bild="band4-abschnitt-", missionen="missionen4.html",
   gelesen="band4", svg=["mission1-band4-stellung.svg","mission2-band4-enge-tuer.svg","mission3-band4-cube.svg","mission4-band4-unterschrift.svg","mission5-band4-zivilistin.svg"]),
 "band4-aleph": dict(titel="No Orders — ALEPH-Track", label="Band 4 · ALEPH-Track", band_wort="vier", stimme="de_DE-pavoque-low",
   manuskript="band4/manuskript-aleph", audio="band4-aleph", spieler="hoerbuch4-aleph.html",
   ambient="ambient-band4-akt", bild="band4-aleph-abschnitt-", missionen="missionen4.html",
   gelesen="band4-aleph", svg=["mission1-band4-stellung.svg","mission2-band4-enge-tuer.svg","mission3-band4-cube.svg","mission4-band4-unterschrift.svg","mission5-band4-zivilistin.svg"]),
 "band5": dict(titel="The Licence", label="Band 5 · PanO-Track", band_wort="fünf", stimme="de_DE-eva_k-x_low",
   manuskript="band5/manuskript-pano", audio="band5", spieler="hoerbuch5.html",
   ambient="ambient-band5-akt", bild="band5-abschnitt-", missionen="missionen5.html",
   gelesen="band5", svg=["mission1-band5-lizenz.svg","mission2-band5-garde.svg","mission3-band5-name.svg","mission4-band5-preis.svg","mission5-band5-porto-azul.svg"]),
 "band5-aleph": dict(titel="The Licence — ALEPH-Track", label="Band 5 · ALEPH-Track", band_wort="fünf", stimme="de_DE-pavoque-low",
   manuskript="band5/manuskript-aleph", audio="band5-aleph", spieler="hoerbuch5-aleph.html",
   ambient="ambient-band5-akt", bild="band5-aleph-abschnitt-", missionen="missionen5.html",
   gelesen="band5-aleph", svg=["mission1-band5-lizenz.svg","mission2-band5-garde.svg","mission3-band5-name.svg","mission4-band5-preis.svg","mission5-band5-porto-azul.svg"]),
}
BAND = "band1"
CFG = BAENDER[BAND]
AKTE = [(1,"",1,56),(2,"",57,112),(3,"",113,168),(4,"",169,224),(5,"",225,280)]
def setze_band(band):
    global BAND, CFG, MANUSKRIPT, OUT, CACHE, AUDIO_DOCS, AKTE
    BAND = band; CFG = BAENDER[band]
    MANUSKRIPT = ROOT / CFG["manuskript"]
    OUT = ROOT / "hoerbuch" / band
    CACHE = OUT / "cache"
    AUDIO_DOCS = DOCS / "assets" / "audio" / CFG["audio"] if CFG["audio"] else DOCS / "assets" / "audio"
    akte=[]
    for n,von,bis in [(1,1,56),(2,57,112),(3,113,168),(4,169,224),(5,225,280)]:
        pfad = MANUSKRIPT / f"akt{n}.md"; titel=f"Akt {n}"
        if pfad.exists():
            m=re.search(r"^# (?:.*?[—-]\s*)?Akt \d+:\s*(.+)$", pfad.read_text(encoding="utf-8"), re.M)
            if m: titel=m.group(1).strip()
        akte.append((n,titel,von,bis))
    AKTE = akte


ZAHLWORTE = {
    0: "null", 1: "eins", 2: "zwei", 3: "drei", 4: "vier", 5: "fünf",
    6: "sechs", 7: "sieben", 8: "acht", 9: "neun", 10: "zehn",
    11: "elf", 12: "zwölf", 13: "dreizehn", 14: "vierzehn", 15: "fünfzehn",
    16: "sechzehn", 17: "siebzehn", 18: "achtzehn", 19: "neunzehn",
    20: "zwanzig", 30: "dreißig", 40: "vierzig", 50: "fünfzig",
    60: "sechzig", 70: "siebzig", 80: "achtzig", 90: "neunzig",
}


def zahlwort(n: int) -> str:
    if n in ZAHLWORTE:
        return ZAHLWORTE[n]
    if n < 100:
        rest, zehner = n % 10, n - n % 10
        return f"{'ein' if rest == 1 else ZAHLWORTE[rest]}und{ZAHLWORTE[zehner]}"
    if n < 1000:
        h, rest = n // 100, n % 100
        anfang = "einhundert" if h == 1 else f"{ZAHLWORTE[h]}hundert"
        return anfang + (zahlwort(rest) if rest else "")
    return str(n)


def lade_json(name, standard):
    pfad = TOOL_DIR / name
    if pfad.exists():
        return json.loads(pfad.read_text(encoding="utf-8"))
    return standard


EINSTELLUNGEN = lade_json("einstellungen.json", {})
AUSSPRACHE = lade_json("aussprache.json", {})


def einstellung(schluessel, standard):
    return EINSTELLUNGEN.get(schluessel, standard)


# ---------------------------------------------------------------- Manuskript

class Abschnitt:
    def __init__(self, nummer, akt, koerper_roh, entscheidungen):
        self.nummer = nummer
        self.akt = akt
        self.koerper_roh = koerper_roh
        # entscheidungen: Liste von (text, wirkung, ziel)
        self.entscheidungen = entscheidungen

    @property
    def default_ziel(self):
        return self.entscheidungen[0][2] if self.entscheidungen else None


def lade_manuskript():
    abschnitte = {}
    for akt_nr, _titel, von, bis in AKTE:
        pfad = MANUSKRIPT / f"akt{akt_nr}.md"
        if not pfad.exists():
            sys.exit(f"FEHLER: Manuskript fehlt: {pfad}")
        text = pfad.read_text(encoding="utf-8")
        teile = re.split(r"^## (\d+)\s*$", text, flags=re.M)
        for nr_s, koerper in zip(teile[1::2], teile[2::2]):
            nr = int(nr_s)
            entscheidungen = []
            # Zeilen wie: **[1]** Text. [Wirkung] → 2   oder   **[Weiter → 7]**
            for zeile in koerper.splitlines():
                z = zeile.strip()
                m = re.match(r"\*\*\[Weiter\s*→\s*(\d+)\]\*\*", z)
                if m:
                    entscheidungen.append(("Weiter", "", int(m.group(1))))
                    continue
                m = re.match(r"\*\*\[\d+\]\*\*\s*(.*?)\s*→\s*(\d+)\s*$", z)
                if m:
                    rest, ziel = m.group(1), int(m.group(2))
                    wirkung = ""
                    wm = re.search(r"\[([^\]]+)\]\s*$", rest)
                    if wm:
                        wirkung = wm.group(1)
                        rest = rest[: wm.start()].strip()
                    entscheidungen.append((rest, wirkung, ziel))
            # Haupttext = alles vor der ersten Entscheidungszeile
            haupt = re.split(r"^\*\*\[(?:\d+|Weiter)", koerper, flags=re.M)[0]
            abschnitte[nr] = Abschnitt(nr, akt_nr, haupt.strip(), entscheidungen)
    return abschnitte


def default_pfad(abschnitte):
    pfad, cur, gesehen = [], 1, set()
    while cur in abschnitte and cur not in gesehen:
        pfad.append(cur)
        gesehen.add(cur)
        ziel = abschnitte[cur].default_ziel
        if ziel is None:
            break
        cur = ziel
    return pfad


# ---------------------------------------------------------------- Sprechtext

def sprechform(text: str) -> str:
    t = text
    # Markdown entfernen
    t = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    t = t.replace("**", "").replace("*", "").replace("`", "")
    t = re.sub(r"^#+\s*", "", t, flags=re.M)
    # Zeichen, die man nicht vorliest
    t = t.replace("→", " ").replace("—", ", ").replace("–", " bis ")
    t = t.replace("„", "").replace("“", "").replace("‚", "").replace("‘", "")
    t = t.replace("«", "").replace("»", "")
    # Aussprache-Liste zuerst (längste zuerst), sonst macht die
    # Minus-Regel unten aus DAK-7 / O-12 ein "minus sieben/zwölf".
    for wort in sorted((w for w in AUSSPRACHE if not w.startswith("_")), key=len, reverse=True):
        t = re.sub(rf"(?<![A-Za-zÄÖÜäöüß0-9]){re.escape(wort)}(?![A-Za-zÄÖÜäöüß0-9])", AUSSPRACHE[wort], t)
    # Wirkungen und Zahlen sprechbar machen
    t = re.sub(r"Kipppunkt §\s*(\d+)", lambda m: f"Kipppunkt Abschnitt {zahlwort(int(m.group(1)))}", t)
    t = re.sub(r"§\s*(\d+)", lambda m: f"Paragraf {zahlwort(int(m.group(1)))}", t)
    t = re.sub(r"\+\s*(\d+)", lambda m: f"plus {zahlwort(int(m.group(1)))}", t)
    t = re.sub(r"[−-]\s*(\d+)", lambda m: f"minus {zahlwort(int(m.group(1)))}", t)
    t = re.sub(r"\bW20\b", "W zwanzig", t)
    t = re.sub(r"\b(\d+)\s*%", lambda m: f"{zahlwort(int(m.group(1)))} Prozent", t)
    t = re.sub(r"\b(\d+)\s*Grad\b", lambda m: f"{zahlwort(int(m.group(1)))} Grad", t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def haupttext(a: Abschnitt, ansage: bool) -> str:
    teile = []
    if ansage:
        teile.append(f"Abschnitt {zahlwort(a.nummer)}.")
    teile.append(sprechform(a.koerper_roh))
    return "\n\n".join(x for x in teile if x)


def outro_text(a: Abschnitt) -> str:
    if not a.entscheidungen:
        return (f"Ende von Band {CFG['band_wort']}. {CFG['titel']}, von unclesrouge. "
               "Ein gratis Fan-Artikel, inoffiziell.")
    if len(a.entscheidungen) == 1 and a.entscheidungen[0][0] == "Weiter":
        return f"Weiter mit Abschnitt {zahlwort(a.entscheidungen[0][2])}."
    saetze = ["Entscheidung."]
    for i, (text, wirkung, ziel) in enumerate(a.entscheidungen, 1):
        satz = f"{zahlwort(i).capitalize()}: {sprechform(text)}"
        if wirkung:
            satz += f" Wirkung: {sprechform(wirkung)}."
        satz += f" Weiter mit Abschnitt {zahlwort(ziel)}."
        saetze.append(satz)
    return " ".join(saetze)


def akt_ansage(akt_nr: int) -> str:
    titel = AKTE[akt_nr - 1][1]
    if akt_nr == 1:
        return (f"{CFG['titel']}. Band {CFG['band_wort']}. Von unclesrouge. "
                "Ein gratis Fan-Artikel, inoffiziell, eigener Text, eigene Figuren. "
                f"Akt eins: {titel}.")
    return f"Akt {zahlwort(akt_nr)}: {titel}."


def stuecke(text: str, max_zeichen=1100):
    """Text an Satzgrenzen in Stücke für die Synthese zerlegen."""
    saetze = re.split(r"(?<=[.!?…])\s+", text.replace("\n\n", " "))
    ergebnis, aktuell = [], ""
    for satz in saetze:
        if len(aktuell) + len(satz) + 1 > max_zeichen and aktuell:
            ergebnis.append(aktuell.strip())
            aktuell = satz
        else:
            aktuell = f"{aktuell} {satz}".strip()
    if aktuell:
        ergebnis.append(aktuell.strip())
    return [s for s in ergebnis if s]


# ---------------------------------------------------------------- Werkzeuge

def ffmpeg():
    pfad = shutil.which("ffmpeg")
    if not pfad:
        sys.exit(
            "FEHLER: ffmpeg nicht gefunden.\n"
            "Installieren unter Windows:  winget install Gyan.FFmpeg\n"
            "Danach Fenster schließen, build_hoerbuch.bat neu starten.")
    return pfad


def lauf(cmd, **kw):
    ergebnis = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if ergebnis.returncode != 0:
        raise RuntimeError(f"Befehl fehlgeschlagen: {' '.join(map(str, cmd))}\n"
                           f"{ergebnis.stderr[-2000:]}")
    return ergebnis


def dauer_sekunden(pfad: Path) -> float:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        return 0.0
    r = subprocess.run([ffprobe, "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(pfad)], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def cache_pfad(engine, stimme, tempo, name, text):
    schluessel = hashlib.sha256(
        f"{engine}|{stimme}|{tempo}|{text}".encode("utf-8")).hexdigest()[:12]
    ordner = CACHE / f"{engine}-{re.sub(r'[^A-Za-z0-9_.-]', '_', stimme)}"
    ordner.mkdir(parents=True, exist_ok=True)
    return ordner / f"{name}-{schluessel}.mp3"


# ---------------------------------------------------------------- Synthese

async def edge_stueck(text, stimme, tempo, ziel: Path):
    import edge_tts
    rate = f"{tempo:+d}%" if isinstance(tempo, int) else str(tempo)
    kommunikation = edge_tts.Communicate(text, stimme, rate=rate)
    await kommunikation.save(str(ziel))


def google_schluessel():
    """Nur lokal: Umgebungsvariable GOOGLE_TTS_KEY oder google-key.txt (steht in .gitignore)."""
    datei = TOOL_DIR / "google-key.txt"
    schluessel = os.environ.get("GOOGLE_TTS_KEY") or (
        datei.read_text(encoding="utf-8").strip() if datei.exists() else "")
    if not schluessel:
        raise RuntimeError("Kein Google-Schlüssel. Datei tools/hoerbuch/google-key.txt anlegen.")
    return schluessel


def google_stueck(text, stimme, tempo, ziel: Path):
    import base64
    import urllib.request
    koerper = {
        "input": {"text": text},
        "voice": {"languageCode": stimme[:5], "name": stimme},
        "audioConfig": {"audioEncoding": "MP3",
                        "speakingRate": 1 + (tempo or 0) / 100},
    }
    anfrage = urllib.request.Request(
        "https://texttospeech.googleapis.com/v1/text:synthesize",
        data=json.dumps(koerper).encode("utf-8"),
        headers={"Content-Type": "application/json",
                 "X-Goog-Api-Key": google_schluessel()})
    with urllib.request.urlopen(anfrage, timeout=120) as antwort:
        ziel.write_bytes(base64.b64decode(json.load(antwort)["audioContent"]))


def piper_modell(stimme):
    """Piper-Modell bei Bedarf herunterladen, Pfad zur .onnx-Datei."""
    ordner = OUT / "modelle"
    ordner.mkdir(parents=True, exist_ok=True)
    modell = ordner / f"{stimme}.onnx"
    if modell.exists() and (ordner / f"{stimme}.onnx.json").exists():
        return modell
    print(f"  Piper-Modell {stimme} wird einmal heruntergeladen ...")
    try:
        from piper.download_voices import download_voice
        download_voice(stimme, ordner)
    except Exception:
        lauf([sys.executable, "-m", "piper.download_voices",
              "--download-dir", str(ordner), stimme])
    if not modell.exists():
        raise RuntimeError(f"Piper-Modell nicht gefunden: {modell}")
    return modell


def piper_stueck(text, stimme, tempo, ziel_wav: Path):
    from piper import PiperVoice
    if not hasattr(piper_stueck, "_cache"):
        piper_stueck._cache = {}
    if stimme not in piper_stueck._cache:
        piper_stueck._cache[stimme] = PiperVoice.load(str(piper_modell(stimme)))
    voice = piper_stueck._cache[stimme]
    # tempo: Prozent, +10 = schneller -> length_scale kleiner
    length_scale = 1.0
    if isinstance(tempo, int) and tempo:
        length_scale = max(0.5, 1.0 - tempo / 100.0)
    try:
        from piper.config import SynthesisConfig
        config = SynthesisConfig(length_scale=length_scale)
        with wave.open(str(ziel_wav), "wb") as wav:
            voice.synthesize_wav(text, wav, syn_config=config)
    except Exception:
        with wave.open(str(ziel_wav), "wb") as wav:
            voice.synthesize_wav(text, wav)


def zusammenfuegen(dateien, ziel: Path, pause_ms=450, bitrate="32k",
                   metadaten=None):
    """Audiodateien mit Pause dazwischen zu einer MP3 zusammenfügen.

    WAV-Zwischenstufe statt MP3-Concat direkt in libmp3lame: ffmpeg 8.1
    bricht sonst mit "inadequate AVFrame plane padding" ab (MP3-Priming/
    negative Startzeit der Teilstücke). Jeder Teil wird erst als WAV
    (24 kHz mono, aresample async) dekodiert, dann zusammengefügt und
    erst am Ende einmal als MP3 kodiert.
    """
    ziel.parent.mkdir(parents=True, exist_ok=True)
    if len(dateien) == 1 and not metadaten and pause_ms == 0:
        shutil.copyfile(dateien[0], ziel)
        return ziel
    liste = ziel.with_suffix(".liste.txt")
    temps = []
    try:
        stille = None
        if pause_ms:
            CACHE.mkdir(parents=True, exist_ok=True)
            stille = CACHE / f"stille-{pause_ms}ms.wav"
            if not stille.exists():
                lauf([ffmpeg(), "-y", "-f", "lavfi",
                      "-i", "anullsrc=r=24000:cl=mono",
                      "-t", str(pause_ms / 1000),
                      "-c:a", "pcm_s16le", str(stille)])
        zeilen = []
        for i, d in enumerate(dateien):
            if i and stille:
                zeilen.append(f"file '{stille.resolve()}'")
            wav = ziel.with_name(f"{ziel.stem}-zwischen{i}.wav")
            temps.append(wav)
            lauf([ffmpeg(), "-y", "-i", str(d), "-vn",
                  "-af", "aresample=24000:async=1:first_pts=0",
                  "-ac", "1", "-ar", "24000",
                  "-c:a", "pcm_s16le", str(wav)])
            zeilen.append(f"file '{wav.resolve()}'")
        liste.write_text("\n".join(zeilen), encoding="utf-8")
        cmd = [ffmpeg(), "-y", "-f", "concat", "-safe", "0",
               "-i", str(liste), "-vn",
               "-af", "aresample=24000:async=1:first_pts=0,"
                      "asetnsamples=n=1152:p=1",
               "-ac", "1", "-ar", "24000",
               "-c:a", "libmp3lame", "-b:a", bitrate]
        for schluessel, wert in (metadaten or {}).items():
            cmd += ["-metadata", f"{schluessel}={wert}"]
        cmd.append(str(ziel))
        lauf(cmd)
    finally:
        liste.unlink(missing_ok=True)
        for t in temps:
            t.unlink(missing_ok=True)
    return ziel


def synthetisiere(name, text, engine, stimme, tempo):
    """Ein Tonstück erzeugen oder aus dem Cache holen. Gibt MP3-Pfad zurück."""
    ziel = cache_pfad(engine, stimme, tempo, name, text)
    if ziel.exists() and ziel.stat().st_size > 1000:
        return ziel, True
    teile = stuecke(text)
    roh = []
    for i, teil in enumerate(teile):
        teil_pfad = ziel.with_name(f"{ziel.stem}-teil{i}.mp3")
        versuche = 0
        while True:
            versuche += 1
            try:
                if engine == "edge":
                    asyncio.run(edge_stueck(teil, stimme, tempo, teil_pfad))
                elif engine == "google":
                    google_stueck(teil, stimme, tempo, teil_pfad)
                elif engine == "piper":
                    # WAV direkt weitergeben, zusammenfuegen kodiert
                    # erst am Ende einmal MP3 (kein MP3-Concat).
                    teil_pfad = teil_pfad.with_suffix(".wav")
                    piper_stueck(teil, stimme, tempo, teil_pfad)
                else:
                    sys.exit(f"FEHLER: Unbekannte Engine '{engine}' "
                             "(edge, google oder piper in einstellungen.json)")
                break
            except Exception as fehler:
                if versuche >= 4:
                    raise RuntimeError(
                        f"Synthese fehlgeschlagen bei {name}, Teil {i + 1}: "
                        f"{fehler}") from fehler
                warte = 5 * versuche
                print(f"  Wiederholung {versuche} für {name} "
                      f"in {warte} s ({fehler})")
                import time
                time.sleep(warte)
        roh.append(teil_pfad)
    zusammenfuegen(roh, ziel, pause_ms=250)
    for r in roh:
        r.unlink(missing_ok=True)
    return ziel, False


def produziere(abschnitte, nummern, engine, stimme, tempo, ansage=True):
    """Haupttext und Outro je Abschnitt erzeugen. Gibt dict nummer -> (haupt, outro)."""
    ergebnis = {}
    for pos, nr in enumerate(nummern, 1):
        a = abschnitte[nr]
        haupt, aus_cache = synthetisiere(
            f"abschnitt-{nr:03d}-haupt", haupttext(a, ansage),
            engine, stimme, tempo)
        outro, _ = synthetisiere(
            f"abschnitt-{nr:03d}-outro", outro_text(a), engine, stimme, tempo)
        ergebnis[nr] = (haupt, outro)
        print(f"  [{pos}/{len(nummern)}] Abschnitt {nr} "
              f"{'(Cache)' if aus_cache else 'fertig'}")
    return ergebnis


def missionen():
    return [(n, titel, CFG["svg"][n-1],
             f"Zwischenkapitel. Mission {zahlwort(n)}: {titel}. "
             f"Die Mission zu Akt {zahlwort(n)} von {CFG['titel']} wird am Tisch gespielt; "
             "beide Seiten haben ihre Sicht, ihren Preis und ihre Geheimnisse.")
            for n, titel, _v, _b in AKTE]


def assemble(abschnitte, engine, stimme, tempo):
    pfad = default_pfad(abschnitte)
    # Alle vorhandenen Cache-Stücke einsammeln, fehlende melden
    vorhanden = {}
    for nr, a in abschnitte.items():
        haupt = cache_pfad(engine, stimme, tempo,
                           f"abschnitt-{nr:03d}-haupt", haupttext(a, True))
        outro = cache_pfad(engine, stimme, tempo,
                           f"abschnitt-{nr:03d}-outro", outro_text(a))
        if haupt.exists() and outro.exists():
            vorhanden[nr] = (haupt, outro)
        elif (AUDIO_DOCS / f"abschnitt-{nr:03d}.mp3").exists() and \
                (AUDIO_DOCS / "haupt" / f"abschnitt-{nr:03d}.mp3").exists():
            vorhanden[nr] = (AUDIO_DOCS / "haupt" / f"abschnitt-{nr:03d}.mp3", None)
    print(f"Vertont: {len(vorhanden)} von 280 Abschnitten "
          f"(Haupttrack {sum(1 for n in pfad if n in vorhanden)} von {len(pfad)})")
    if not vorhanden:
        sys.exit("Noch nichts vertont. Zuerst Phase 1 laufen lassen.")

    # Spielbare Tracks + Haupttext-Dateien für den Spieler
    for nr, (haupt, outro) in sorted(vorhanden.items()):
        if outro is None:
            continue  # schon in docs/assets/audio, nichts kopieren
        akt = abschnitte[nr].akt
        track = OUT / "spielbar" / f"akt{akt}" / f"abschnitt-{nr:03d}.mp3"
        zusammenfuegen([haupt, outro], track, pause_ms=600, metadaten={
            "title": f"Abschnitt {nr}", "artist": "unclesrouge",
            "album": CFG["titel"], "track": str(nr)})
        ziel_docs = AUDIO_DOCS / f"abschnitt-{nr:03d}.mp3"
        ziel_docs.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(track, ziel_docs)
        haupt_docs = AUDIO_DOCS / "haupt" / f"abschnitt-{nr:03d}.mp3"
        haupt_docs.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(haupt, haupt_docs)

    # Missions-Briefings als eigene Snippets
    for akt_nr, titel, _svg, text in missionen():
        ziel = AUDIO_DOCS / f"mission{akt_nr}-briefing.mp3"
        if not (ziel.exists() and ziel.stat().st_size > 1000):
            briefing, _ = synthetisiere(f"mission{akt_nr}-briefing", text,
                                        engine, stimme, tempo)
            ziel.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(briefing, ziel)

    # Keine linearen Duplikate (Platz sparen, unclesrouge 2026-12-28):
    # Auto-weiter nutzt dieselben Haupttext-Dateien ueber die Playlist.
    # Default-Playlist (.m3u) auf die Haupttext-Dateien
    playlist = OUT / "linear" / "haupttrack-auto-weiter.m3u"
    playlist.parent.mkdir(parents=True, exist_ok=True)
    zeilen = ["#EXTM3U"]
    for nr in pfad:
        if nr in vorhanden:
            zeilen.append(f"#EXTINF:-1,Abschnitt {nr}")
            zeilen.append(str((AUDIO_DOCS / "haupt" /
                               f"abschnitt-{nr:03d}.mp3").resolve()))
    playlist.write_text("\n".join(zeilen), encoding="utf-8")

    # Cache loeschen (Platz sparen): geaenderte Abschnitte werden neu erzeugt.
    if CACHE.exists():
        shutil.rmtree(CACHE)
        print('  Cache geloescht.')
    print("Assemble fertig.")
    return vorhanden


# ---------------------------------------------------------------- Spieler

def figuren_im_text(text, figuren):
    treffer = []
    for figur in figuren:
        namen = [figur["name"]] + list(figur.get("alias", []))
        teile = figur["name"].split()
        if len(teile) > 1:
            namen.append(teile[-1])
        for name in namen:
            pos = text.find(name)
            if pos >= 0:
                treffer.append((pos, figur["nr"]))
                break
    return [nr for _pos, nr in sorted(treffer)]


def baue_player(abschnitte):
    import sys as _sys
    _sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from leserfassung import figuren as _leserfassung
    figuren = _leserfassung(lade_json("figuren.json", []))
    pfad = default_pfad(abschnitte)
    daten_abschnitte = {}
    for nr, a in abschnitte.items():
        daten_abschnitte[str(nr)] = {
            "akt": a.akt,
            "text": a.koerper_roh,
            "default": a.default_ziel,
            "figuren": figuren_im_text(a.koerper_roh, figuren),
            "entscheidungen": [
                {"text": t, "wirkung": w, "ziel": z}
                for t, w, z in a.entscheidungen],
        }
    # Geschätzte Lesezeit Haupttrack je Akt: Wortzahl der 20 Default-
    # Abschnitte (Fließtext + Entscheidungstexte), 190 Worte/Minute.
    def _worte(a):
        text = a.koerper_roh + " " + " ".join(
            (t + " " + w) for t, w, _z in a.entscheidungen if t != "Weiter")
        text = text.replace("*", " ").replace("#", " ")
        return len([w for w in text.split()
                    if re.search(r"[A-Za-zÄÖÜäöüß0-9]", w)])
    lesezeit = {}
    for n, _t, _v, _b in AKTE:
        worte = sum(_worte(abschnitte[nr]) for nr in pfad
                    if abschnitte[nr].akt == n)
        lesezeit[n] = (worte, round(worte / 190))
    daten = {
        "config": {k: CFG[k] for k in ("titel","label","spieler","ambient","bild","missionen","gelesen")},
        "audio_basis": "assets/audio/" + (CFG["audio"] + "/" if CFG["audio"] else ""),
        "akte": [{"nr": n, "titel": t, "von": v, "bis": b,
                  "lesezeit_worte": lesezeit[n][0],
                  "lesezeit_minuten": lesezeit[n][1]}
                 for n, t, v, b in AKTE],
        "haupttrack": pfad,
        "abschnitte": daten_abschnitte,
        "figuren": figuren,
        "missionen": [{"akt": a, "titel": t, "svg": s}
                      for a, t, s, _x in missionen()],
    }
    vorlage = (TOOL_DIR / "spieler-vorlage.html").read_text(encoding="utf-8")
    html = vorlage.replace("/*__DATEN__*/null",
                           json.dumps(daten, ensure_ascii=False))
    html = html.replace("__TITEL__", CFG["titel"]).replace("__LABEL__", CFG["label"])
    html = html.replace("__SPIELER__", CFG["spieler"])
    DOCS.mkdir(parents=True, exist_ok=True)
    import pfade
    html = pfade.ton_umstellen(html, CFG["spieler"])
    ziel = DOCS / CFG["spieler"]
    ziel.write_text(html, encoding="utf-8")
    print(f"Spieler geschrieben: {ziel} "
          f"({len(pfad)} Haupttrack-Abschnitte, {len(figuren)} Figuren)")
    return ziel


# ---------------------------------------------------------------- Hauptprogramm

PROBEN = [
    ("google", "de-DE-Chirp3-HD-Kore"),
    ("google", "de-DE-Chirp3-HD-Charon"),
    ("edge", "de-DE-KatjaNeural"),
    ("edge", "de-AT-IngridNeural"),
    ("edge", "de-DE-ConradNeural"),
    ("piper", "de_DE-kerstin-low"),
    ("piper", "de_DE-ramona-low"),
    ("piper", "de_DE-thorsten-medium"),
    ("piper", "de_DE-karlsson-low"),
    # Band 4/5 Kandidaten (KONZEPT-HOERBUCH-BAND4-5.md HB45-01)
    ("piper", "de_DE-eva_k-x_low"),
    ("piper", "de_DE-pavoque-low"),
    ("piper", "de_DE-mls-medium"),
    ("piper", "de_DE-thorsten_emotional-medium"),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("befehl", choices=[
        "check", "probe", "phase1", "phase2", "alles", "assemble", "player", "ambient", "geaendert"])
    parser.add_argument("--engine", default=einstellung("engine", "edge"))
    parser.add_argument("--stimme", default=None,
                        help="Standard: Stimme des Bands (BAENDER), sonst einstellungen.json")
    parser.add_argument("--tempo", type=int, default=einstellung("tempo", 0))
    parser.add_argument("--band", choices=sorted(BAENDER), default="band1")
    parser.add_argument("--abschnitte", default="",
                        help="nur geaendert: Kommaliste, z. B. 1,2,7 (build_changed.json)")
    parser.add_argument("--force", action="store_true",
                        help="auch schon vorhandene Audios neu erzeugen")
    args = parser.parse_args()
    setze_band(args.band)
    if args.stimme is None:
        args.stimme = CFG.get("stimme") or einstellung("stimme", "de-DE-KatjaNeural")
    print(f"Band: {args.band} ({CFG['titel']}), Manuskript {MANUSKRIPT}, "
          f"Audio {AUDIO_DOCS}, Spieler docs/{CFG['spieler']}")
    abschnitte = lade_manuskript()
    pfad = default_pfad(abschnitte)

    if args.befehl == "check":
        worte_haupt = sum(len(haupttext(abschnitte[n], False).split())
                          for n in pfad)
        worte_alle = sum(len(haupttext(a, False).split())
                         for a in abschnitte.values())
        print(f"Abschnitte: {len(abschnitte)} (erwartet 280)")
        print(f"Haupttrack Default: {len(pfad)} Abschnitte, "
              f"{pfad[0]} bis {pfad[-1]}, {worte_haupt} Worte Haupttext")
        for akt_nr, titel, von, bis in AKTE:
            n = [x for x in pfad if von <= x <= bis]
            print(f"  Akt {akt_nr} {titel}: {len(n)} Haupttrack-Abschnitte")
        print(f"Alle Abschnitte: {worte_alle} Worte Haupttext")
        print(f"Engine/Stimme (Band-Standard, --stimme ueberschreibt): "
              f"{args.engine} / {args.stimme}, Tempo {args.tempo:+d}%")
        print("ffmpeg:", shutil.which("ffmpeg") or "FEHLT")
        return

    if args.befehl == "ambient":
        import erzeuge_ambient
        erzeuge_ambient.main()
        return

    if args.befehl == "player":
        baue_player(abschnitte)
        return

    ffmpeg()  # früh prüfen, nicht erst nach der Synthese

    if args.befehl == "probe":
        text = haupttext(abschnitte[1], True)
        ordner = OUT / "proben"
        ordner.mkdir(parents=True, exist_ok=True)
        for engine, stimme in PROBEN:
            try:
                datei, _ = synthetisiere("probe-abschnitt-001", text,
                                         engine, stimme, args.tempo)
                ziel = ordner / f"probe-{engine}-{stimme}.mp3"
                shutil.copyfile(datei, ziel)
                print(f"Probe fertig: {ziel.name} "
                      f"({dauer_sekunden(ziel):.0f} s)")
            except Exception as fehler:
                print(f"Probe {engine}/{stimme} fehlgeschlagen: {fehler}")
        print(f"\nProben liegen in {ordner}. Anhören, dann Engine und Stimme "
              "in tools/hoerbuch/einstellungen.json eintragen.")
        return

    if args.befehl == "geaendert":
        # Neuvertonung nur geaenderter Abschnitte (KONZEPT-NEUVERTOUNG-
        # GEAENDERTE.md, Liste tools/hoerbuch/build_changed.json).
        # Haupttext neu, Outro wird mit erzeugt (Cache-Schluessel enthaelt
        # den Text, Unveraendertes kommt aus dem Cache bzw. bleibt liegen).
        nummern = sorted({int(x) for x in args.abschnitte.split(",") if x.strip()})
        if not nummern:
            sys.exit("FEHLER: geaendert braucht --abschnitte 1,2,7,...")
        fehlend = [n for n in nummern if n not in abschnitte]
        if fehlend:
            sys.exit(f"FEHLER: Abschnitte nicht im Manuskript: {fehlend}")
        print(f"Neuvertonung {len(nummern)} Abschnitte, {args.engine}/{args.stimme}: {nummern}")
        produziere(abschnitte, nummern, args.engine, args.stimme, args.tempo)
        assemble(abschnitte, args.engine, args.stimme, args.tempo)
        baue_player(abschnitte)
        print("\nFertig. Geaenderte Abschnitte neu vertont, Spieler frisch.")
        return

    if args.befehl in ("phase1", "phase2", "alles"):
        if args.befehl == "phase1":
            nummern = pfad
            print(f"Phase 1 Haupttrack: {len(nummern)} Abschnitte, "
                  f"{args.engine}/{args.stimme}")
        elif args.befehl == "phase2":
            nummern = [n for n in sorted(abschnitte) if n not in pfad]
            print(f"Phase 2 Rest: {len(nummern)} Abschnitte, "
                  f"{args.engine}/{args.stimme}")
        else:
            nummern = sorted(abschnitte)
            print(f"Alle {len(nummern)} Abschnitte, "
                  f"{args.engine}/{args.stimme}")
        if not args.force:
            offen = [n for n in nummern if not (
                (AUDIO_DOCS / f"abschnitt-{n:03d}.mp3").exists() and
                (AUDIO_DOCS / "haupt" / f"abschnitt-{n:03d}.mp3").exists())]
            if len(offen) < len(nummern):
                print(f"  {len(nummern)-len(offen)} Abschnitte schon vertont, "
                      "uebersprungen (--force erzeugt neu).")
            nummern = offen
        if nummern:
            produziere(abschnitte, nummern, args.engine, args.stimme, args.tempo)
        assemble(abschnitte, args.engine, args.stimme, args.tempo)
        baue_player(abschnitte)
        print("\nFertig. Spieler lokal öffnen mit start_player.bat, "
              "lineare Dateien in hoerbuch/linear/, Tracks in hoerbuch/spielbar/.")
        return

    if args.befehl == "assemble":
        assemble(abschnitte, args.engine, args.stimme, args.tempo)
        baue_player(abschnitte)


if __name__ == "__main__":
    main()
