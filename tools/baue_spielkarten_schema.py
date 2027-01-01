#!/usr/bin/env python3
"""Spielerkarten nach Osshae-Schema (PDF von Claude, 2026-12-29) für Mara/Denis/Lina.
Schema: 1 Übersicht (große Werte, Waffen-Zielzahlen in Zoll) · 2 Dein Zug ·
3 Reaktion (ARO) · 4 Was will ich tun? (Menü) · nummerierte Detailkarten.
Quelle: charakterbuch/CHARAKTERBUCH.md, Abschnitt '### Spielkarte (A5)'.
Aufruf: band3/.venv/bin/python tools/baue_spielkarten_schema.py
"""
import html, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from spielkarte import felder, knoepfe, slug

FIGUREN = ["Denis Adeyemi", "Lina Park"]  # Mara: tools/baue_karten.py
PDFS = {"mara-voss": "Mara-Voss-Spielkarten-A5.pdf",
        "denis-adeyemi": "Denis-Adeyemi-Spielkarten-A5.pdf",
        "lina-park": "Lina-Park-Spielkarten-A5.pdf"}
AKZENT = {"mara-voss": "#527a94", "denis-adeyemi": "#7a5a94", "lina-park": "#4a8a7a"}
SLOGANS = {
    "Mara Voss": [("DIE ANFÜHRERIN", "Halte die Stellung. Schütz Denis."),
                  ("LIEUTENANT", "Ein eigener Befehl nur für sie — er verrät sie."),
                  ("KEIN TOD OHNE NAMEN", "Familie oder Befehl, jedes Mal neu.")],
    "Denis Adeyemi": [("DER HACKER", "Öffne die Tür. Lass dich decken."),
                      ("SPEZIALIST", "Konsolen und Datenkerne sind seine Arbeit."),
                      ("PAPIER LÜGT LANGSAMER", "Gewissen oder Familie ernähren.")],
    "Lina Park": [("DIE FUSILIERIN", "Deck die Tür. Bleib bei Mara."),
                  ("WARTEN IST EINE AKTION", "Cover-Gelände, gute Entfernung."),
                  ("DAZUGEHÖREN HEISST BLEIBEN", "Beweis oder Leben.")],
}
# Fertige Zielzahlen (BS 12 / WIP 12), Zoll wie im Osshae-Schema
COMBI = [("0–16″", "15", "12"), ("16–32″", "9", "6"), ("32–48″", "6", "3")]
PISTOLE = [("0–8″", "15", "12"), ("8–16″", "12", "9"), ("16–24″", "6", "3")]
ENTDECKEN = [("0–8″", "15", "12"), ("8–32″", "12", "9"), ("32–48″", "9", "6"), ("48–96″", "6", "3")]


def daten():
    text = (ROOT / "charakterbuch/CHARAKTERBUCH.md").read_text(encoding="utf-8")
    teile = re.split(r"^## (\d+)\. (.+)$", text, flags=re.M)
    out = {}
    for i in range(1, len(teile), 3):
        if teile[i + 1].strip() in FIGUREN:
            out[teile[i + 1].strip()] = felder(teile[i + 2])
    return out


def details(name, f):
    """Nummerierte Detailkarten wie im Osshae-Schema, an Figur angepasst."""
    hacker = "Hacker" in f.get("Einheit", "")
    lt = "Lieutenant" in f.get("Einheit", "")
    d = [
        ("So läuft mein Zug", "Order", [
            "1. Nimm 1 Befehl und aktiviere die Figur.",
            "2. Sag die 1. Aktion an. 3. Der Gegner sagt seine Reaktion (ARO) an.",
            "4. Sag die 2. Aktion an. 5. Messen, würfeln, Wirkung anwenden.",
            "Zwei kurze Aktionen oder 1 lange. Pro Befehl höchstens eine Aktion aus "
            "Schießen, Nahkampf, Ausweichen, Reset — die zweite ist Bewegen, Entdecken oder Nichts."]),
    ]
    if lt:
        d.append(("Lieutenant", "Lieutenant", [
            "Eigener Lieutenant-Befehl nur für Mara, zusätzlich zum gemeinsamen Pool.",
            "Nutzt sie ihn, weiß der Gegner, wer Lieutenant ist.",
            "Fällt Mara: „Loss of Lieutenant“ — alle Trupps irregulär, jeder nur sein "
            "eigener Befehl, kein Pool. Am Zugende wird ein neuer Lieutenant bestimmt."]))
    if hacker:
        d.append(("Hacken", "Hacking", [
            "Kurze Aktion oder ARO, WIP ≤12, 2 Würfel. Ziel rettet mit BTS.",
            "Carbonite: PS 7, DA, IMM-B — gegen TAG, HI, REM, Hacker.",
            "Oblivion: PS 4, AP, ISOLATED. Spotlight: PS 5, TARGETED.",
            "Reichweite: eigene Kontrollzone (8″) und Repeater-Netz; Sichtlinie oder Ziel im Netz.",
            "Als Spezialist bedient Denis auch Konsolen, Tresore und Datenkerne: "
            "kurze Aktion im Basenkontakt, WIP ≤12."]))
    if not lt and not hacker:
        d.append(("Keine Sonderfähigkeit", "Fusilier", [
            "Linas Stärke ist die Position: Cover-Gelände, Entfernung 0–16″, "
            "Unterdrückungsfeuer, wenn sie eine Tür sperren soll.",
            "Ziele öffnen andere — Denis hackt, Lina deckt ihn dabei."]))
    d += [
        ("Laufen", "Move", [
            "Kein Wurf, 4″ (10 cm). Miss den ganzen Weg, auch um Ecken, immer mit "
            "derselben Stelle der Base. Blickrichtung am Ziel frei.",
            "1 × Move bis 4″, 2 × Move bis 4″ + 4″. Liegend (Prone) halb so weit.",
            "Wer sie sieht oder in 8″ ist, darf reagieren (ARO)."]),
        ("Vorsichtig bewegen", "Cautious Movement", [
            "Lange Aktion, 4″, keine Reaktion. Start und Ziel liegen außerhalb der "
            "Sicht aller Feinde und Feindmarker."]),
        ("Hindernis", "Move / Jump / Climb", [
            "Nicht höher als die Silhouetten-Schablone (S 2): Move, einfach drüber.",
            "Höher oder eine Lücke: Jump, 6″, lange Aktion, kein Wurf. Am Ziel muss "
            "die ganze Base Platz haben, sonst passiert nichts. Keine Deckung in diesem Befehl.",
            "Senkrechte Wand: Climb, 6″, lange Aktion, kein Wurf. Base muss die Wand "
            "schon berühren. An der Wand nur weiterklettern, keine Reaktion, keine Deckung.",
            "Treppe oder Leiter: Move, 4″."]),
        ("Schießen: Combi Rifle", "BS Attack", [
            "3 Würfel, kurze Aktion, nur einmal pro Befehl. Beste Weite 0–16″: ≤15.",
            "Entfernung offen / in Deckung: " +
            " · ".join(f"{a} {b}/{c}" for a, b, c in COMBI) + ".",
            "Ziel rettet je Treffer: ≤ 7 + ARM, in Deckung +3. Die 3 Würfel darfst du "
            "auf mehrere Ziele verteilen, alle vom selben Punkt."]),
        ("Schießen: Pistole", "BS Attack", [
            "2 Würfel, kurze Aktion. Bis 8″: ≤15.",
            "Entfernung offen / in Deckung: " +
            " · ".join(f"{a} {b}/{c}" for a, b, c in PISTOLE) + ". Weiter geht nicht.",
            "Ziel rettet je Treffer: ≤ 9 + ARM, in Deckung +3. Gut nah, wenn das Gewehr zu lang ist."]),
        ("Unterdrückungsfeuer", "Suppressive Fire", [
            "Lange Aktion. Bis 16″: ≤12, 16–24″: ≤9, weiter geht nicht.",
            "In der ARO dann 3 Würfel statt 1, Gegner bis 24″ haben −3 auf ihre Würfe."]),
        ("Entdecken", "Discover", [
            "WIP-Wurf, kurze Aktion. Getarnten Marker aufdecken.",
            "Entfernung offen / in Deckung: " +
            " · ".join(f"{a} {b}/{c}" for a, b, c in ENTDECKEN) + ".",
            "Misserfolg: denselben Marker erst im nächsten Zug wieder versuchen."]),
        ("Nahkampf", "CC Attack", [
            "1 Würfel, kurze Aktion, nur Base an Base. W20 ≤13 ist ein Treffer.",
            "Ziel rettet: ≤ 8 + ARM. Je Kamerad, der dasselbe Ziel berührt: +1 Würfel.",
            "Bewusstloser Feind: Gnadenstoß ohne Wurf. Weg kommst du nur mit Dodge."]),
        ("Hinlegen und Deckung", "Prone / Partial Cover", [
            "Deckung: Base berührt Gelände, das sie teilweise verdeckt — Schütze −3, Rettung +3.",
            "Hinlegen (Prone) kostet nichts, nur am Anfang oder Ende einer Bewegung. "
            "Liegend halbe Bewegungsweite. Liegen allein ist keine Deckung."]),
        ("Reagieren", "ARO", [
            "Der Feind handelt in Sichtlinie oder Kontrollzone (8″): genau eine Reaktion, "
            "kein Befehl nötig.",
            "Zurückschießen 1 Würfel (im Unterdrückungsfeuer 3) · Ausweichen ≤10 · "
            "Nahkampf ≤13 · Entdecken · Reset ≤12 · Nichts tun.",
            "Look Out!: Freund in Gefahr — andere Figuren dürfen sich mit Dodge −3 zum Feind drehen."]),
        ("Ausweichen", "Dodge", [
            "PH-Wurf ≤10, kurze Aktion oder ARO, dann bis 2″ bewegen.",
            "Gilt gegen alle Angriffe dieses Befehls. Nur ≤7, wenn der Feind nah ist, "
            "sie ihn aber nicht sieht, oder bei Schablone ohne Sicht und Minen."]),
        ("Reset und Warnen", "Reset / Look Out!", [
            "Reset: WIP ≤12 gegen Hacker-Angriffe und gelenkte Schüsse. Mit Zielmarkierung nur ≤10.",
            "Look Out!: Sie sieht den Feind — deine anderen Figuren dürfen sich mit "
            "Dodge −3 zu ihm drehen."]),
        ("Würfeln", "Roll / Face to Face", [
            "W20 gleich oder kleiner als die Zahl gewinnt.",
            "Vergleichswurf: Beide würfeln, Fehlwürfe weg. Der höhere Erfolg streicht den "
            "niedrigeren, gleich hoch: beide weg. Was vom Angreifer übrig bleibt, trifft.",
            "Kritisch: Genau deine Zahl schlägt jeden normalen Wurf, Ziel rettet einmal "
            "mehr. Zwei Kritische gegeneinander: beide scheitern."]),
        ("Getroffen", "Saving Roll", [
            "ARM 1. Gegen Combi Rifle ≤8, in Deckung ≤11. Gegen Pistole ≤10, in Deckung ≤13. "
            "Gegen Nahkampfwaffe ≤9.",
            "VITA 1: 1 Wunde bewusstlos, 2 Wunden tot."]),
        ("Nervenprobe", "Guts Roll", [
            "Nach überlebtem Angriff: WIP ≤12 stehen bleiben.",
            "Oder absichtlich scheitern: bis 2″ aus der Sicht, sonst in Deckung, sonst hinlegen (Prone)."]),
    ]
    return d


def menu(name, f):
    hacker = "Hacker" in f.get("Einheit", "")
    lt = "Lieutenant" in f.get("Einheit", "")
    m = [("Wie funktioniert mein Zug?", "Order", "kurz/kurz oder lang")]
    if lt:
        m.append(("Ich bin Lieutenant", "Lieutenant", "eigener Befehl"))
    if hacker:
        m.append(("Ich will hacken oder ein Ziel öffnen", "Hacking / Specialist", "kurz"))
    if not lt and not hacker:
        m.append(("Was kann ich besonders?", "Fusilier", "Position"))
    m += [("Ich will wohin", "Move", "kurz"),
          ("Ich will ungesehen weiter", "Cautious Movement", "lang"),
          ("Da ist etwas im Weg", "Move / Jump / Climb", "kurz/lang"),
          ("Ich will mit dem Gewehr schießen", "BS Attack", "kurz"),
          ("Ich will mit der Pistole schießen", "BS Attack", "kurz"),
          ("Ich will einen Bereich sperren", "Suppressive Fire", "lang"),
          ("Da ist ein getarnter Feind", "Discover", "kurz"),
          ("Ich stehe direkt am Feind", "CC Attack", "kurz"),
          ("Ich will mich schützen", "Prone / Partial Cover", "frei"),
          ("Der Feind tut etwas — was darf ich?", "ARO", "Reaktion"),
          ("Ich will ausweichen", "Dodge", "kurz"),
          ("Hacker oder ein Freund in Gefahr", "Reset / Look Out!", "kurz"),
          ("Wie wird gewürfelt?", "Roll / Face to Face", "W20"),
          ("Ich werde getroffen", "Saving Roll", "ARM 1"),
          ("Ich habe den Treffer überstanden", "Guts Roll", "WIP 12")]
    return m


CSS = """
body{font-family:system-ui,sans-serif;background:#ece9e2;color:#24303a;margin:0;padding:1em}
.karte{background:#fbfaf7;max-width:560px;margin:1em auto;padding:1.1em 1.2em;border-radius:.8em;
 border-top:6px solid var(--akzent);box-shadow:0 2px 10px rgba(0,0,0,.12)}
.karte.reagiere{border:4px solid #96504a;border-top:10px solid #96504a;background:#fdf6f4}
h1{font-size:1.6em;margin:.1em 0;letter-spacing:.02em} h2{font-size:1.1em;margin:.8em 0 .4em}
.nr{float:right;font-weight:700;color:#6b757e}
.slogan{border-left:5px solid var(--akzent);padding:.2em .7em;margin:.5em 0}
.gross{display:flex;gap:.6em;text-align:center;margin:.6em 0}
.gross div{flex:1;background:#fff;border:1px solid #c9d4da;border-radius:.5em;padding:.4em 0}
.gross b{font-size:1.7em;display:block}.gross small{color:#6b757e}
table{width:100%;border-collapse:collapse;background:#fff}
td,th{border:1px solid #c9d4da;padding:.35em .5em;text-align:left}
.zahl{font-size:1.25em;font-weight:800;text-align:right;white-space:nowrap}
.en{color:#6b757e;font-size:.75em;letter-spacing:.05em}
img.ausweis{width:150px;height:150px;object-fit:cover;border-radius:.5em;float:right;margin:0 0 .5em .8em}
.warn{background:#f9efec;border-left:5px solid #96504a;padding:.5em .8em;border-radius:.3em}
.menu a{color:inherit;text-decoration:none}
"""


def ziel_tabelle(titel, wuerfel, zeilen):
    rows = "".join(f"<tr><td>{a}</td><td class='zahl'>{b}</td><td class='zahl'>{c}</td></tr>"
                   for a, b, c in zeilen)
    return (f"<h2>{titel} · {wuerfel}</h2><table><tr><th>Entfernung</th>"
            f"<th>offen</th><th>in Deckung</th></tr>{rows}</table>")


def karte_html(name, f, img_prefix):
    s = slug(name); e = html.escape
    ausweis = re.search(r"([^/ ]+\.webp)", f.get("Ausweisbild", ""))
    img = (f'<img class="ausweis" src="{img_prefix}{ausweis.group(1)}" '
           f'alt="Ausweisbild {e(name)}">') if ausweis else ""
    slogans = "".join(f'<div class="slogan"><strong>{e(a)}</strong><br>{e(b)}</div>'
                      for a, b in SLOGANS[name])
    gross = "".join(f"<div><small>{k}</small><b>{v}</b><small>{u}</small></div>"
                    for k, v, u in [("MOV", "4-4", "Zoll"), ("BS", "12", "Schuss"),
                                    ("PH", "10", "Körper"), ("WIP", "12", "Kopf"),
                                    ("ARM", "1", "Panzer")])
    faeh = "".join(f"<p>{e(f[k])}</p>" for k in f if k.startswith("Fähigkeit"))

    def aktionen(text):
        rows = ""
        for verb, en, zahl, satz in knoepfe(text):
            rows += (f"<tr><td><strong>{e(verb)}</strong> <span class='en'>{e(en.upper())}</span>"
                     f"<br>{e(satz)}</td><td class='zahl'>{e(zahl)}</td></tr>")
        return f"<table>{rows}</table>"

    men = "".join(
        f'<tr><td class="menu"><a href="#detail-{i+1}"><strong>{i+1}.</strong> {e(a)}</a></td>'
        f'<td><span class="en">{e(b.upper())}</span></td><td>{e(c)}</td></tr>'
        for i, (a, b, c) in enumerate(menu(name, f)))
    det = ""
    for i, (titel, en, zeilen) in enumerate(details(name, f)):
        det += (f'<section class="karte" id="detail-{i+1}"><span class="nr">Nr. {i+1}</span>'
                f'<h2>{e(titel)} <span class="en">{e(en.upper())}</span></h2>'
                + "".join(f"<p>{e(z)}</p>" for z in zeilen)
                + '<p><a href="#menu">▲ zurück zum Menü</a></p></section>')
    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(name)} — Spielerkarten</title><style>{CSS}:root{{--akzent:{AKZENT[s]}}}</style></head><body>
<section class="karte"><span class="nr">1/4 · Übersicht</span>
<h1>{e(name.upper())}</h1>
<p><strong>PANOCEANIA · {e(f.get('Einheit','').upper())} · {e(f.get('Kosten',''))}</strong></p>
{img}{slogans}
<div class="gross">{gross}</div>
<p><strong>CC 13 · BTS 0 · VITA 1 · S 2</strong> · Spezialist: {e(f.get('Spezialist',''))}</p>
{faeh}
<p><strong>Würfle diese Zahl oder weniger · W20.</strong> Ziel in Deckung: −3.
Ziel rettet: Combi Rifle PS 7 + ARM · Pistole PS 9 + ARM · Nahkampf PS 8 + ARM.</p>
{ziel_tabelle("COMBI RIFLE", "3 Würfel", COMBI)}
{ziel_tabelle("PISTOLE", "2 Würfel", PISTOLE)}
<p>{e(f.get('Spielsatz',''))}</p></section>

<section class="karte"><span class="nr">2/4 · Dein Zug</span>
<h1>DEIN ZUG · {e(name.upper())}</h1>
<p><strong>2 kurze oder 1 lange Aktion.</strong> Befehl → Aktion 1 → Gegner reagiert (ARO) → Aktion 2.</p>
{aktionen(f.get('Knöpfe eigener Zug',''))}
<h2>Lange Aktion = ganzer Befehl</h2>
{aktionen(f.get('Knöpfe lange Aktion',''))}
<p><strong>Befehl:</strong> {e(f.get('Befehl',''))} · <strong>Empfohlen:</strong> {e(f.get('Empfohlen',''))}</p>
<p class="warn"><strong>Warnung:</strong> {e(f.get('Warnung',''))}</p></section>

<section class="karte reagiere"><span class="nr">3/4 · Reaktion</span>
<h1>DER FEIND HANDELT · ARO</h1>
<p>Feind handelt in Sichtlinie oder Kontrollzone (8″)? <strong>Genau eine Reaktion,
kostet keinen Befehl.</strong></p>
{aktionen(f.get('Knöpfe Reaktion (ARO)',''))}
<p><strong>Getroffen?</strong> ARM 1: gegen Combi Rifle ≤8, in Deckung ≤11 · Pistole ≤10/≤13 ·
Nahkampf ≤9. VITA 1: 1 Wunde bewusstlos, 2 tot.</p>
<p><strong>Nervenprobe (Guts Roll):</strong> WIP ≤12 stehen bleiben oder bis 2″ in Deckung/Prone.</p>
<p>{e(f.get('Spielbeispiel',''))}</p>
<p>{e(f.get('Stärke',''))}<br><em>{e(f.get('Merksatz',''))}</em></p></section>

<section class="karte" id="menu"><span class="nr">4/4 · Menü</span>
<h1>WAS WILL ICH TUN?</h1>
<table>{men}</table></section>
{det}
</body></html>"""


def karte_pdf(name, f, out_path):
    from stand import karten_stempel
    from PIL import Image as PILImage
    from reportlab.lib.colors import HexColor, white
    from reportlab.lib.pagesizes import A5
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (BaseDocTemplate, Frame, Image as RLImage,
                                    PageBreak, PageTemplate, Paragraph, Spacer,
                                    Table, TableStyle)
    s = slug(name); akzent = HexColor(AKZENT[s]); rot = HexColor("#96504a")
    dunkel, grau, linie = HexColor("#24303a"), HexColor("#6b757e"), HexColor("#c9d4da")
    cache = ROOT / "spielkarten-probe/pdf-cache"; cache.mkdir(exist_ok=True)
    pdfmetrics.registerFont(TTFont("LS", str(Path(__file__).resolve().parent / "schrift" / 'LiberationSans-Regular.ttf')))
    pdfmetrics.registerFont(TTFont("LSB", str(Path(__file__).resolve().parent / "schrift" / 'LiberationSans-Bold.ttf')))
    pdfmetrics.registerFont(TTFont("LSI", str(Path(__file__).resolve().parent / "schrift" / 'LiberationSans-Italic.ttf')))
    pdfmetrics.registerFontFamily("LS", normal="LS", bold="LSB", italic="LSI")

    def st(n, size, color=dunkel, bold=False):
        return ParagraphStyle(n, fontName="LSB" if bold else "LS", fontSize=size,
                              leading=size * 1.25, textColor=color)
    H1, H2, TXT, KLEIN = st("h1", 17, bold=True), st("h2", 11.5, bold=True), st("t", 9.5), st("k", 8.5, grau)
    e = html.escape

    def kopf(titel, nr, farbe):
        t = Table([[Paragraph(f"<b>{e(titel)}</b>", st("kt", 10.5, white, True)),
                    Paragraph(nr, st("kn", 10, white, True))]], colWidths=[100 * mm, 30 * mm])
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), farbe),
                               ("LEFTPADDING", (0, 0), (-1, -1), 6),
                               ("TOPPADDING", (0, 0), (-1, -1), 5),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                               ("ALIGN", (1, 0), (1, 0), "RIGHT")]))
        return [t, Spacer(1, 4 * mm)]

    def tabelle(rows, widths):
        t = Table(rows, colWidths=widths)
        t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), .6, linie),
                               ("INNERGRID", (0, 0), (-1, -1), .4, linie),
                               ("BACKGROUND", (0, 0), (-1, -1), white),
                               ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 6),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                               ("TOPPADDING", (0, 0), (-1, -1), 3),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
        return t

    def aktionen(text):
        return tabelle([[Paragraph(f"<b>{e(v)}</b> <font color='#6b757e' size=7>{e(en.upper())}</font>"
                                    f"<br/><font size=8.5>{e(satz)}</font>", TXT),
                         Paragraph(f"<b>{e(z)}</b>", st("z", 11, bold=True))]
                        for v, en, z, satz in knoepfe(text)], [92 * mm, 38 * mm])

    def ziel(titel, wuerfel, zeilen):
        rows = [[Paragraph(f"<b>{titel} · {wuerfel}</b>", TXT),
                 Paragraph("<b>offen</b>", TXT), Paragraph("<b>Deckung</b>", TXT)]]
        rows += [[Paragraph(a, TXT), Paragraph(f"<b>{b}</b>", st("zz", 13, bold=True)),
                  Paragraph(f"<b>{c}</b>", st("zz2", 13, bold=True))] for a, b, c in zeilen]
        return tabelle(rows, [50 * mm, 40 * mm, 40 * mm])

    story = []
    # 1 Übersicht
    story += kopf(name.upper(), "1/4", akzent)
    ausweis = re.search(r"([^/ ]+\.webp)", f.get("Ausweisbild", ""))
    if ausweis:
        src = ROOT / "bilder/spielkarten" / ausweis.group(1)
        dst = cache / (Path(ausweis.group(1)).stem + ".jpg")
        im = PILImage.open(src).convert("RGB"); im.thumbnail((500, 500)); im.save(dst, quality=82)
        story.append(RLImage(str(dst), 21 * mm, 21 * mm))
    story += [Paragraph(f"<b>PANOCEANIA · {e(f.get('Einheit','').upper())} · {e(f.get('Kosten',''))}</b>", TXT)]
    for a, b in SLOGANS[name]:
        story.append(Paragraph(f"<b>{e(a)}</b> — {e(b)}", TXT))
    gross = [[Paragraph(f"<font size=8 color='#6b757e'>{k}</font><br/><font size=19><b>{v}</b></font>"
                         f"<br/><font size=7.5 color='#6b757e'>{u}</font>",
                         ParagraphStyle("gross", parent=TXT, leading=20))
              for k, v, u in [("MOV", "4-4", "Zoll"), ("BS", "12", "Schuss"), ("PH", "10", "Körper"),
                              ("WIP", "12", "Kopf"), ("ARM", "1", "Panzer")]]]
    story += [Spacer(1, 2 * mm), tabelle(gross, [26 * mm] * 5),
              Paragraph("<b>CC 13 · BTS 0 · VITA 1 · S 2</b>", TXT),
              Paragraph(f"<b>Spezialist:</b> {e(f.get('Spezialist',''))}", TXT)]
    for k in f:
        if k.startswith("Fähigkeit"):
            story.append(Paragraph(e(f[k].split(". ")[0] + "."), TXT))
    story += [Paragraph("<b>Würfle diese Zahl oder weniger · W20.</b> Ziel in Deckung: −3. "
                        "Ziel rettet: Combi Rifle PS 7 + ARM · Pistole PS 9 + ARM · Nahkampf PS 8 + ARM.", TXT),
              Spacer(1, 2 * mm), ziel("COMBI RIFLE", "3 Würfel", COMBI),
              Spacer(1, 2 * mm), ziel("PISTOLE", "2 Würfel", PISTOLE),
              Paragraph(e(f.get("Spielsatz", "")), TXT), PageBreak()]
    # 2 Dein Zug
    story += kopf(f"DEIN ZUG · {name.upper()}", "2/4", akzent)
    story += [Paragraph("<b>2 kurze oder 1 lange Aktion.</b> Befehl → Aktion 1 → "
                        "Gegner reagiert (ARO) → Aktion 2.", TXT), Spacer(1, 2 * mm),
              aktionen(f.get("Knöpfe eigener Zug", "")),
              Paragraph("Lange Aktion = ganzer Befehl", H2),
              aktionen(f.get("Knöpfe lange Aktion", "")),
              Paragraph(f"<b>Befehl:</b> {e(f.get('Befehl',''))} · "
                        f"<b>Empfohlen:</b> {e(f.get('Empfohlen',''))}", TXT),
              Paragraph(f"<b>Warnung:</b> {e(f.get('Warnung',''))}", TXT), PageBreak()]
    # 3 Reaktion
    story += kopf("DER FEIND HANDELT · ARO", "3/4", rot)
    story += [Paragraph("Feind handelt in Sichtlinie oder Kontrollzone (8″)? "
                        "<b>Genau eine Reaktion, kostet keinen Befehl.</b>", TXT),
              Spacer(1, 2 * mm), aktionen(f.get("Knöpfe Reaktion (ARO)", "")),
              Paragraph("<b>Getroffen?</b> ARM 1: Combi Rifle ≤8, Deckung ≤11 · Pistole ≤10/≤13 · "
                        "Nahkampf ≤9. VITA 1: 1 Wunde bewusstlos, 2 tot.", TXT),
              Paragraph("<b>Nervenprobe (Guts Roll):</b> WIP ≤12 stehen bleiben oder bis 2″ in Deckung/Prone.", TXT),
              Paragraph(e(f.get("Spielbeispiel", "")), TXT),
              Paragraph(e(f.get("Stärke", "")), KLEIN),
              Paragraph(f"<i>{e(f.get('Merksatz',''))}</i>", KLEIN), PageBreak()]
    # 4 Menü
    story += kopf("WAS WILL ICH TUN?", "4/4", akzent)
    story.append(tabelle([[Paragraph(f"<b>{i+1}.</b> {e(a)}", TXT),
                            Paragraph(f"<font size=7.5 color='#6b757e'>{e(b.upper())}</font>", TXT),
                            Paragraph(e(c), TXT)]
                           for i, (a, b, c) in enumerate(menu(name, f))],
                          [72 * mm, 38 * mm, 20 * mm]))
    # Detailkarten, je eine Seite wie im Osshae-Schema (kompakt: 2 je Seite wo kurz)
    for i, (titel, en, zeilen) in enumerate(details(name, f)):
        story.append(PageBreak())
        story += kopf(f"{name.upper()} · NR. {i+1}", en.upper(), akzent)
        story.append(Paragraph(e(titel), H1))
        for z in zeilen:
            story.append(Paragraph(e(z), TXT))
            story.append(Spacer(1, 1.5 * mm))
        story.append(Paragraph("▲ zurück zum Menü (Seite 4)", KLEIN))

    doc = BaseDocTemplate(str(out_path), pagesize=A5, leftMargin=9 * mm, rightMargin=9 * mm,
                          topMargin=9 * mm, bottomMargin=9 * mm,
                          title=f"{name} Spielerkarten", author="unclesrouge")
    frame = Frame(9 * mm, 9 * mm, A5[0] - 18 * mm, A5[1] - 18 * mm, id="f")
    doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=karten_stempel)])
    doc.build(story)


def baue_web():
    """Nur docs/spielkarte-*.html, kein PDF/Probe-Ordner."""
    daten_ = figuren_felder() if "figuren_felder" in globals() else daten()
    for name in FIGUREN:
        f = daten_[name][1] if isinstance(daten_[name], tuple) else daten_[name]
        s_ = slug(name)
        try:
            html = karte_html(name, f, "assets/img/spielkarten/icons/", "assets/img/spielkarten/")
        except TypeError:
            html = karte_html(name, f, "assets/img/spielkarten/")
        (ROOT / f"docs/spielkarte-{s_}.html").write_text(html, encoding="utf-8")
        print(name, "Web")

def main():
    daten_ = daten()
    for name in FIGUREN:
        f = daten_[name]
        assert f.get("Knöpfe eigener Zug"), f"{name}: Spielkarte fehlt in CHARAKTERBUCH.md"
        s = slug(name)
        (ROOT / f"spielkarten-probe/{s}-spielkarte.html").write_text(
            karte_html(name, f, "bilder/"), encoding="utf-8")
        (ROOT / f"docs/spielkarte-{s}.html").write_text(
            karte_html(name, f, "assets/img/spielkarten/"), encoding="utf-8")
        pdf = ROOT / f"spielkarten-probe/{s}-spielkarten-a5.pdf"
        karte_pdf(name, f, pdf)
        shutil.copy(pdf, ROOT / f"docs/pdf/{PDFS[s]}")
        print(name, pdf.stat().st_size)


if __name__ == "__main__":
    main()
