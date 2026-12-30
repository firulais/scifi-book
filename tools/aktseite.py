"""Romanseiten im Web: Haupttrack-Zeichen, kurze Bildunterschrift, Missionskarte am Aktende.
Läuft nach allen Romanbauten über docs/roman*.html; die .md-Texte bleiben unverändert."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZEICHEN = ('<span class="haupt" role="img" aria-label="Haupttrack" title="Haupttrack">'
           '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="w" d="M12 1l9.5 5.5v11L12 23l-9.5-5.500v-11z"/>'
           '<path class="p" d="M7 7.500l4.500 4.500L7 16.500M12.500 7.500L17 12l-4.500 4.500"/></svg></span>')
SUMMARY = re.compile(r'(<summary>Abschnitt \d+) <span style="[^"]*">Haupttrack</span>')
AKT = re.compile(r'(<summary>Akt \d[^<]*?) ?<span style="[^"]*">· Haupttrack (ca\. \d+ Min\.)[^<]*</span>')
BILD = re.compile(r'(<details class="klapp[^"]*" id="abschnitt-(\d+)">.*?<figcaption>)Abschnitt \2 ·[^<]*(</figcaption>)', re.S)
MISSION = re.compile(r'<details class="klapp[^"]*" id="mission-(\d)-spielen"><summary>(.*?) spielen</summary>'
                     r'<div class="klapp-inhalt">(.*?)</div></details>', re.S)


def _bild(datei, nr):
    """Stimmungsbild der Mission; Fehlt es, das erste Bild des Akts."""
    m = re.match(r'roman([2345])?(-aleph|-shasvastii|-shindenbutai|-nomads)?\.html$', datei)
    band, track = m.group(1) or '1', m.group(2)
    if band in '45':
        spur = 'aleph' if track else 'pano'
        kandidaten = [f'mission-band{band}-{nr}.webp', f'band{band}-{spur}-abschnitt-{(nr - 1) * 56 + 1:03}.webp']
    else:
        kandidaten = [f'mission-band{band}-{nr}.webp']
    return next((f'assets/img/{k}' for k in kandidaten if (ROOT / 'docs/assets/img' / k).exists()), None)


def _karte(datei, m):
    nr, titel, inhalt = int(m.group(1)), m.group(2), m.group(3)
    inhalt = re.sub(r'<p>Jetzt wird gespielt, was Akt \d erzählt hat( — [^.]*)?\. Ziel: ', '<p>', inhalt)
    inhalt = re.sub(r'<a href="([^"]+)" style="[^"]*">[^<]*</a>',
                    r'<a class="mission-los" href="\1"><span>Mission spielen</span><span>→</span></a>', inhalt)
    bild = _bild(datei, nr)
    img = f'<img loading="lazy" src="{bild}" alt="">' if bild else ''
    return (f'<div class="mission-karte" id="mission-{nr}-spielen"><div class="mission-kopf">{img}'
            f'<div><small>NACH AKT {nr} · AM TISCH</small><b>{titel}</b></div></div>'
            f'<div class="mission-text">{inhalt}</div></div>')


def web():
    for p in (ROOT / "docs").glob("roman*.html"):
        s = p.read_text(encoding="utf-8")
        t = SUMMARY.sub(rf'\1 {ZEICHEN}', s)
        t = AKT.sub(rf'\1<span class="akt-zeit">{ZEICHEN} \2 Lesezeit</span>', t)
        t = t.replace('<strong>Haupttrack · Auto weiter</strong>', f'<strong>{ZEICHEN} Auto weiter</strong>')
        # je Abschnitt einzeln, damit die Ersetzung nie in den nächsten Abschnitt greift
        stuecke = re.split(r'(?=<details class="klapp[^"]*" id="(?:abschnitt|mission)-)', t)
        t = ''.join(BILD.sub(r'\1Abschnitt \2\3', x, count=1) for x in stuecke)
        t = MISSION.sub(lambda m: _karte(p.name, m), t)
        if t != s:
            p.write_text(t, encoding="utf-8")
