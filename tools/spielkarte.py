"""Spielkarte (A5) aus CHARAKTERBUCH.md rendern. Einzige Quelle: Abschnitt
'### Spielkarte (A5)' je Figur. Feedback E (2026-12-29): Aktionsknöpfe mit
großer Zahl (Weite/Zielzahl) + kurzem Satz, fertige Zielzahlen je Waffe,
cm und Zoll, MOV/BS/PH/WIP/ARM groß, CC/BTS/VITA/S klein, eigene Seiten
'Ich bin dran' / 'Ich reagiere' (ARO), Stärke/Schwäche/Preis/Merksatz unten,
Marker statt Ankreuzfelder, Spielbeispiel je Kartensatz.
"""
import html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS = {"MOV": "icon-mov", "CC": "icon-cc", "BS": "icon-bs", "PH": "icon-ph",
         "WIP": "icon-wip", "ARM": "icon-arm", "BTS": "icon-bts",
         "VITA": "icon-vita", "STR": "icon-vita", "S": "icon-s"}
ERKLAERUNG = {"MOV": "Bewegen", "CC": "Nahkampf", "BS": "Schießen",
              "PH": "Ausweichen, Klettern, Springen", "WIP": "Entdecken, Spezialisten",
              "ARM": "Rüstung", "BTS": "Spezialmunition, Hacken",
              "VITA": "Wunden", "STR": "Struktur (reparierbar)",
              "S": "Größe / Silhouette"}
GROSS = ["MOV", "BS", "PH", "WIP", "ARM"]
KLEIN = ["CC", "BTS", "VITA", "STR", "S"]
AKTION_ICON = [("Zurückschießen", "aktion-zurueckschiessen"), ("Bewegen", "aktion-bewegen"),
               ("Schießen", "aktion-schiessen"), ("Entdecken", "aktion-entdecken"),
               ("Klettern", "aktion-klettern"), ("Springen", "aktion-klettern"),
               ("Nahkampf", "aktion-nahkampf"), ("Reset", "aktion-reset"),
               ("Unterdrückungsfeuer", "aktion-feuerunterstuetzung"),
               ("Lieutenant", "aktion-lieutenant"), ("Ausweichen", "aktion-ausweichen"),
               ("Nichts", "aktion-nichts"), ("Warten", "aktion-nichts"),
               ("Stellung", "aktion-nichts")]
SLUGS = {"Mara Voss": "mara-voss", "Osshae": "osshae"}
PDFS = {"mara-voss": "Mara-Voss-Spielkarten-A5.pdf",
        "osshae": "Osshae-Spielkarten-A5.pdf",
        "orbit": "Orbit-Spielkarten-A5.pdf",
        "denis-adeyemi": "Denis-Adeyemi-Spielkarten-A5.pdf",
        "lina-park": "Lina-Park-Spielkarten-A5.pdf"}


def slug(name):
    if name in SLUGS:
        return SLUGS[name]
    if name.startswith("Orbit"):
        return "orbit"
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def felder(text):
    m = re.search(r"### Spielkarte \(A5\)\n(.*?)(?=\n## \d+\. |\Z)", text, re.S)
    if not m:
        return {}
    out = {}
    for zeile in m.group(1).splitlines():
        fm = re.match(r"- ([^:]+): (.*)", zeile.strip())
        if fm:
            out[fm.group(1).strip()] = fm.group(2).strip()
    return out


def knoepfe(text):
    """'Verb [EN] | große Zahl | Satz; ...' -> [(verb, en, zahl, satz)]"""
    out = []
    for teil in text.split(";"):
        bits = [b.strip() for b in teil.split("|")]
        if len(bits) != 3:
            continue
        m = re.match(r"(.+?)\s*\[(.+?)\]$", bits[0])
        verb, en = (m.group(1), m.group(2)) if m else (bits[0], "")
        out.append((verb, en, bits[1], bits[2]))
    return out


def _icon(name, alt, px=22):
    return (f'<img src="assets/img/spielkarten/icons/{name}.svg" alt="{html.escape(alt)}" '
            f'width="{px}" height="{px}" style="vertical-align:-5px">')


def _knopf_html(text):
    out = []
    for verb, en, zahl, satz in knoepfe(text):
        icon = next((i for k, i in AKTION_ICON if k in verb), "aktion-befehl")
        out.append(
            '<div style="display:flex;gap:.7em;align-items:center;border:1px solid #c9d4da;'
            'border-radius:.5em;padding:.45em .7em;margin:.35em 0">'
            f'<div>{_icon(icon, verb, 28)}</div>'
            f'<div style="flex:1"><strong>{html.escape(verb)}</strong> '
            f'<small style="color:#6b757e">{html.escape(en.upper())}</small><br>'
            f'{html.escape(satz)}</div>'
            f'<div style="font-size:1.35em;font-weight:700;text-align:right;white-space:nowrap">'
            f'{html.escape(zahl)}</div></div>')
    return "".join(out)


def spielen_html(f, name="Mara Voss"):
    profil = dict(re.findall(r"(MOV|CC|BS|PH|WIP|ARM|BTS|VITA|STR|S) ([\d-]+)",
                             f.get("Profil", "")))
    def wert(k, gross):
        if k not in profil:
            return ""
        fs = "1.5em" if gross else "1em"
        return (f'<span style="display:inline-block;margin:.2em .6em .2em 0">'
                f'{_icon(ICONS[k], k)} <strong>{k}</strong> '
                f'<strong style="font-size:{fs}">{profil[k]}</strong> '
                f'<small>{ERKLAERUNG[k]}</small></span>')
    gross = "".join(wert(k, True) for k in GROSS)
    klein = "".join(wert(k, False) for k in KLEIN)
    waffen = ""
    for k, v in f.items():
        if k.startswith("Waffe "):
            bild = re.search(r"Bild \S+/([^/ ]+\.webp)", v)
            img = (f'<img src="assets/img/spielkarten/{bild.group(1)}" '
                   f'alt="{html.escape(k)}" width="120" height="120">') if bild else ""
            text = re.sub(r"Bild \S+, ", "", v)
            waffen += (f"<li>{img}<br><strong>{html.escape(k[6:])}</strong>: "
                       f"{html.escape(text)}</li>")
    ausweis = re.search(r"([^/ ]+\.webp)", f.get("Ausweisbild", ""))
    ausweis_img = (f'<img src="assets/img/spielkarten/{ausweis.group(1)}" '
                   f'alt="Ausweisbild {html.escape(name)}" width="160" height="160">') if ausweis else ""
    s = slug(name)
    faehigkeiten = "".join(f"<p>{html.escape(f[k])}</p>" for k in f
                           if k.startswith("Fähigkeit"))
    return f"""<div class="spielkarte">
<p>{ausweis_img}</p>
<p><strong>{html.escape(f.get('Einheit',''))} · {html.escape(f.get('Kosten',''))}</strong></p>
<p>{html.escape(f.get('Spielsatz',''))}</p>
<p><strong>Fast immer: W20 ≤ Wert.</strong> {html.escape(f.get('Werte-Erklärung',''))}</p>
<p>{gross}</p>
<p>{klein}</p>
<p><strong>Spezialist:</strong> {html.escape(f.get('Spezialist',''))}</p>
{faehigkeiten}
<h4>Ich bin dran — was kann ich jetzt tun?</h4>
<p><strong>AKTIVIEREN → Befehl ausgeben → 1. Aktion → Feind sieht dich? Er reagiert (ARO) → 2. Aktion</strong></p>
<p>Zwei kurze Aktionen oder eine lange. Pro Befehl höchstens eine Aktion aus
Schießen, Nahkampf, Ausweichen, Reset.</p>
{_knopf_html(f.get('Knöpfe eigener Zug',''))}
<p><strong>Lange Aktion (ganzer Befehl):</strong></p>
{_knopf_html(f.get('Knöpfe lange Aktion',''))}
<p>{_icon('aktion-befehl','Befehl')} <strong>Befehl:</strong> {html.escape(f.get('Befehl',''))}</p>
<p>{_icon('aktion-empfohlen','Empfohlen')} <strong>Empfohlen:</strong> {html.escape(f.get('Empfohlen',''))}</p>
<h4>Ich reagiere — Gegnerzug (ARO), genau eine Reaktion</h4>
{_knopf_html(f.get('Knöpfe Reaktion (ARO)',''))}
<h4>Waffen und fertige Zielzahlen</h4><ul>{waffen}</ul>
<p><strong>Zielzahlen</strong> (ohne weitere Modifikatoren): {html.escape(f.get('Zielzahlen',''))}</p>
<p><strong>Entdecken:</strong> {html.escape(f.get('Entdecken',''))}</p>
<p><strong>Würfel:</strong> {html.escape(f.get('Würfel',''))}</p>
<p><strong>Marker statt Ankreuzen:</strong> {html.escape(f.get('Marker',''))}</p>
<p><strong>Spielbeispiel:</strong> {html.escape(f.get('Spielbeispiel',''))}</p>
<p><strong>Am Tisch:</strong> {html.escape(f.get('Am Tisch',''))}</p>
<p><strong>Warnung:</strong> {html.escape(f.get('Warnung',''))}</p>
<p>{html.escape(f.get('Stärke',''))}</p>
<p><em>{html.escape(f.get('Merksatz',''))}</em></p>
<p><a href="spielkarte-{s}.html">Spielkarten ansehen (Karte 1/3 bis 3/3)</a> ·
<a href="pdf/{PDFS.get(s, s + '-Spielkarten-A5.pdf')}" download>Spielkarten A5 als PDF herunterladen</a></p>
</div>"""
