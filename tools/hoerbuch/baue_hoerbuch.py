#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hörbuch-Build Band 1 "Open or Burn" - läuft lokal auf Rinaldos Rechner.

Erzeugt aus denselben Manuskript-Dateien wie Buch und HTML-Seite:
  - Phase 1: die 100 Default-Abschnitte des Haupttracks (je Akt 20)
  - Phase 2: die übrigen 180 Abschnitte (spielbar 280/280)
  - 280 Tracks spielbar (Haupttext + Entscheidungs-Outro)
  - 5 lineare Akt-Dateien + M4B + Default-Playlist (.m3u) für "Auto weiter"
  - docs/hoerbuch.html Spieler mit Auto-weiter-Schalter

Engines: edge (edge-tts, Stimme online von Microsoft) oder piper (offline).
Cache mit Prüfsumme: Abbruch und Wiederaufnahme kosten keine fertigen Abschnitte.

Aufruf über build-hoerbuch.bat oder direkt:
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
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOL_DIR = Path(__file__).resolve().parent
MANUSKRIPT = ROOT / "band1" / "manuskript"
OUT = ROOT / "hoerbuch"
CACHE = OUT / "cache"
DOCS = ROOT / "docs"
AUDIO_DOCS = DOCS / "assets" / "audio"

AKTE = [
    (1, "Der warme Container", 1, 56),
    (2, "Die Klinik ohne Namen", 57, 112),
    (3, "Wegwerfagenten", 113, 168),
    (4, "Samen", 169, 224),
    (5, "Was rettet und tötet", 225, 280),
]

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
    # Wirkungen und Zahlen sprechbar machen
    t = re.sub(r"\+\s*(\d+)", lambda m: f"plus {zahlwort(int(m.group(1)))}", t)
    t = re.sub(r"[−-]\s*(\d+)", lambda m: f"minus {zahlwort(int(m.group(1)))}", t)
    t = re.sub(r"\bW20\b", "W zwanzig", t)
    t = re.sub(r"\b(\d+)\s*%", lambda m: f"{zahlwort(int(m.group(1)))} Prozent", t)
    t = re.sub(r"\b(\d+)\s*Grad\b", lambda m: f"{zahlwort(int(m.group(1)))} Grad", t)
    # Aussprache-Liste (längste zuerst, damit Teiltreffer nicht gewinnen)
    for wort in sorted((w for w in AUSSPRACHE if not w.startswith("_")), key=len, reverse=True):
        t = re.sub(rf"\b{re.escape(wort)}\b", AUSSPRACHE[wort], t)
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
        return ("Ende von Band eins. Open or Burn, von unclesrouge. "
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
        return ("Open or Burn. Band eins. Von unclesrouge. "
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
            "Danach Fenster schließen, build-hoerbuch.bat neu starten.")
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


def zusammenfuegen(dateien, ziel: Path, pause_ms=450, bitrate="64k",
                   metadaten=None):
    """Audiodateien mit Pause dazwischen zu einer MP3 zusammenfügen."""
    ziel.parent.mkdir(parents=True, exist_ok=True)
    if len(dateien) == 1 and not metadaten and pause_ms == 0:
        shutil.copyfile(dateien[0], ziel)
        return ziel
    liste = ziel.with_suffix(".liste.txt")
    zeilen = []
    stille = None
    if pause_ms:
        stille = CACHE / f"stille-{pause_ms}ms.mp3"
        if not stille.exists():
            CACHE.mkdir(parents=True, exist_ok=True)
            lauf([ffmpeg(), "-y", "-f", "lavfi",
                  "-i", "anullsrc=r=24000:cl=mono",
                  "-t", str(pause_ms / 1000), "-b:a", bitrate, str(stille)])
    for i, d in enumerate(dateien):
        if i and stille:
            zeilen.append(f"file '{stille.resolve()}'")
        zeilen.append(f"file '{Path(d).resolve()}'")
    liste.write_text("\n".join(zeilen), encoding="utf-8")
    cmd = [ffmpeg(), "-y", "-f", "concat", "-safe", "0", "-i", str(liste),
           "-ac", "1", "-ar", "24000", "-b:a", bitrate]
    for schluessel, wert in (metadaten or {}).items():
        cmd += ["-metadata", f"{schluessel}={wert}"]
    cmd.append(str(ziel))
    try:
        lauf(cmd)
    finally:
        liste.unlink(missing_ok=True)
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
                elif engine == "piper":
                    wav = teil_pfad.with_suffix(".wav")
                    piper_stueck(teil, stimme, tempo, wav)
                    lauf([ffmpeg(), "-y", "-i", str(wav),
                          "-ac", "1", "-ar", "24000", "-b:a", "64k",
                          str(teil_pfad)])
                    wav.unlink(missing_ok=True)
                else:
                    sys.exit(f"FEHLER: Unbekannte Engine '{engine}' "
                             "(edge oder piper in einstellungen.json)")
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


MISSIONEN = [
    (1, "Der warme Container", "mission1-hafen.svg",
     "Zwischenkapitel. Mission eins: Der warme Container. "
     "Container am Hafen von Porto Azul sichern und den Inhalt identifizieren, "
     "bevor andere ihn holen. Zweite Sicht: Die Shasvastii schützen, was darin lebt."),
    (2, "Die Klinik ohne Namen", "mission2-klinik.svg",
     "Zwischenkapitel. Mission zwei: Die Klinik ohne Namen. "
     "Patienten und Daten sichern, ohne die Klinik zum Schlachtfeld zu machen. "
     "Zweite Sicht: Die Shasvastii beobachten, wer hier wirklich behandelt wird."),
    (3, "Wegwerfagenten", "mission3-wegwerfagenten.svg",
     "Zwischenkapitel. Mission drei: Wegwerfagenten. "
     "Die eigenen Leute herausholen, bevor sie geopfert werden. "
     "Zweite Sicht: Die Zelle entscheidet, wen sie verrät und wen sie rettet."),
    (4, "Samen", "mission4-samen.svg",
     "Zwischenkapitel. Mission vier: Samen. "
     "Den Samen sichern oder vernichten, jede Seite zahlt einen Preis. "
     "Zweite Sicht: Für die Shasvastii ist der Samen kein Ziel, sondern ein Zeuge."),
    (5, "Was rettet und tötet", "mission5-silk-anlage.svg",
     "Zwischenkapitel. Mission fünf: Was rettet und tötet. "
     "Die Silk-Anlage entscheidet, wer lebt und wer zahlt. "
     "Zweite Sicht: Auch die Shasvastii müssen wählen, was sie retten."),
]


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
    print(f"Vertont: {len(vorhanden)} von 280 Abschnitten "
          f"(Haupttrack {sum(1 for n in pfad if n in vorhanden)} von {len(pfad)})")
    if not vorhanden:
        sys.exit("Noch nichts vertont. Zuerst Phase 1 laufen lassen.")

    # Spielbare Tracks + Haupttext-Dateien für den Spieler
    for nr, (haupt, outro) in sorted(vorhanden.items()):
        akt = abschnitte[nr].akt
        track = OUT / "spielbar" / f"akt{akt}" / f"abschnitt-{nr:03d}.mp3"
        zusammenfuegen([haupt, outro], track, pause_ms=600, metadaten={
            "title": f"Abschnitt {nr}", "artist": "unclesrouge",
            "album": "Open or Burn", "track": str(nr)})
        ziel_docs = AUDIO_DOCS / f"abschnitt-{nr:03d}.mp3"
        ziel_docs.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(track, ziel_docs)
        haupt_docs = AUDIO_DOCS / "haupt" / f"abschnitt-{nr:03d}.mp3"
        haupt_docs.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(haupt, haupt_docs)

    # Missions-Briefings als eigene Snippets
    for akt_nr, titel, _svg, text in MISSIONEN:
        briefing, _ = synthetisiere(f"mission{akt_nr}-briefing", text,
                                    engine, stimme, tempo)
        ziel = AUDIO_DOCS / f"mission{akt_nr}-briefing.mp3"
        ziel.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(briefing, ziel)

    # Lineare Akt-Dateien aus dem Default-Pfad
    linear_dateien = []
    for akt_nr, titel, von, bis in AKTE:
        nummern = [n for n in pfad if von <= n <= bis and n in vorhanden]
        if not nummern:
            continue
        ansage, _ = synthetisiere(f"akt{akt_nr}-ansage", akt_ansage(akt_nr),
                                  engine, stimme, tempo)
        dateien = [ansage] + [vorhanden[n][0] for n in nummern]
        if akt_nr < 5:
            briefing = AUDIO_DOCS / f"mission{akt_nr}-briefing.mp3"
            if briefing.exists():
                dateien.append(briefing)
        ziel = OUT / "linear" / f"akt{akt_nr}-{titel.lower().replace(' ', '-')}.mp3"
        zusammenfuegen(dateien, ziel, pause_ms=700, bitrate="96k", metadaten={
            "title": f"Akt {akt_nr}: {titel}", "artist": "unclesrouge",
            "album": "Open or Burn", "track": str(akt_nr)})
        linear_dateien.append((akt_nr, titel, ziel))
        print(f"  Linear Akt {akt_nr}: {len(nummern)} Abschnitte -> {ziel.name}")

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

    # M4B mit Kapitelmarken aus den linearen Akten
    if linear_dateien:
        meta = OUT / "linear" / "kapitel.txt"
        start = 0
        meta_zeilen = [";FFMETADATA1", "title=Open or Burn",
                       "artist=unclesrouge"]
        for akt_nr, titel, datei in linear_dateien:
            dauer = int(dauer_sekunden(datei) * 1000)
            meta_zeilen += ["[CHAPTER]", "TIMEBASE=1/1000",
                            f"START={start}", f"END={start + dauer}",
                            f"title=Akt {akt_nr}: {titel}"]
            start += dauer
        meta.write_text("\n".join(meta_zeilen), encoding="utf-8")
        liste = OUT / "linear" / "m4b-liste.txt"
        liste.write_text("\n".join(
            f"file '{d.resolve()}'" for _a, _t, d in linear_dateien),
            encoding="utf-8")
        m4b = OUT / "linear" / "open-or-burn.m4b"
        lauf([ffmpeg(), "-y", "-f", "concat", "-safe", "0", "-i", str(liste),
              "-i", str(meta), "-map_metadata", "1", "-c:a", "aac",
              "-b:a", "80k", str(m4b)])
        print(f"  M4B: {m4b}")
    print("Assemble fertig.")
    return vorhanden


# ---------------------------------------------------------------- Spieler

def figuren_im_text(text, figuren):
    treffer = []
    for figur in figuren:
        namen = [figur["name"]]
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
    figuren = lade_json("figuren.json", [])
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
    daten = {
        "akte": [{"nr": n, "titel": t, "von": v, "bis": b}
                 for n, t, v, b in AKTE],
        "haupttrack": pfad,
        "abschnitte": daten_abschnitte,
        "figuren": figuren,
        "missionen": [{"akt": a, "titel": t, "svg": s}
                      for a, t, s, _x in MISSIONEN],
    }
    vorlage = (TOOL_DIR / "spieler-vorlage.html").read_text(encoding="utf-8")
    html = vorlage.replace("/*__DATEN__*/null",
                           json.dumps(daten, ensure_ascii=False))
    DOCS.mkdir(parents=True, exist_ok=True)
    ziel = DOCS / "hoerbuch.html"
    ziel.write_text(html, encoding="utf-8")
    print(f"Spieler geschrieben: {ziel} "
          f"({len(pfad)} Haupttrack-Abschnitte, {len(figuren)} Figuren)")
    return ziel


# ---------------------------------------------------------------- Hauptprogramm

PROBEN = [
    ("edge", "de-DE-KatjaNeural"),
    ("edge", "de-AT-IngridNeural"),
    ("edge", "de-DE-ConradNeural"),
    ("piper", "de_DE-kerstin-low"),
    ("piper", "de_DE-ramona-low"),
    ("piper", "de_DE-thorsten-medium"),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("befehl", choices=[
        "check", "probe", "phase1", "phase2", "alles", "assemble", "player", "ambient"])
    parser.add_argument("--engine", default=einstellung("engine", "edge"))
    parser.add_argument("--stimme", default=einstellung("stimme", "de-DE-KatjaNeural"))
    parser.add_argument("--tempo", type=int, default=einstellung("tempo", 0))
    args = parser.parse_args()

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
        print(f"Engine/Stimme aus einstellungen.json: "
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
        produziere(abschnitte, nummern, args.engine, args.stimme, args.tempo)
        assemble(abschnitte, args.engine, args.stimme, args.tempo)
        baue_player(abschnitte)
        print("\nFertig. Spieler lokal öffnen mit start-player.bat, "
              "lineare Dateien in hoerbuch/linear/, Tracks in hoerbuch/spielbar/.")
        return

    if args.befehl == "assemble":
        assemble(abschnitte, args.engine, args.stimme, args.tempo)
        baue_player(abschnitte)


if __name__ == "__main__":
    main()
