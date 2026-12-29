"""Spielkarte (A5) aus CHARAKTERBUCH.md rendern. Einzige Quelle: Abschnitt
'### Spielkarte (A5)' je Figur. Pilot: Mara Voss (2026-12-29).
Erzeugt den Abschnitt 'Spielen' fuer Charakter-HTML; Karten-HTML/PDF
liegen als spielkarte-mara-voss.html / pdf/Mara-Voss-Spielkarten-A5.pdf.
"""
import html, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS = {"MOV": "icon-mov", "CC": "icon-cc", "BS": "icon-bs", "PH": "icon-ph",
         "WIP": "icon-wip", "ARM": "icon-arm", "BTS": "icon-bts",
         "VITA": "icon-vita", "S": "icon-s"}
ERKLAERUNG = {"MOV": "Bewegen", "CC": "Nahkampf", "BS": "Schießen",
              "PH": "Ausweichen, Klettern, Springen", "WIP": "Entdecken, Spezialisten",
              "ARM": "Rüstung", "BTS": "Spezialmunition, Hacken",
              "VITA": "Wunden", "S": "Größe / Silhouette"}
AKTION_ICON = [("Zurückschießen", "aktion-zurueckschiessen"), ("Bewegen", "aktion-bewegen"), ("Schießen", "aktion-schiessen"),
               ("Entdecken", "aktion-entdecken"), ("Klettern", "aktion-klettern"),
               ("Nahkampf", "aktion-nahkampf"), ("Reset", "aktion-reset"), ("Unterdrückungsfeuer", "aktion-feuerunterstuetzung"), ("Klettern", "aktion-klettern"),
               ("Lieutenant", "aktion-lieutenant"),
               ("Ausweichen", "aktion-ausweichen"), ("Nichts", "aktion-nichts")]

def felder(text):
    """Spielkarte-Felder einer Figur aus CHARAKTERBUCH.md (dict, Reihenfolge)."""
    m = re.search(r"### Spielkarte \(A5\)\n(.*?)(?=\n## \d+\. |\Z)", text, re.S)
    if not m:
        return {}
    out = {}
    for zeile in m.group(1).splitlines():
        fm = re.match(r"- ([^:]+): (.*)", zeile.strip())
        if fm:
            out[fm.group(1).strip()] = fm.group(2).strip()
    return out

def _icon(name, alt):
    return (f'<img src="assets/img/spielkarten/icons/{name}.svg" alt="{alt}" '
            f'width="22" height="22" style="vertical-align:-5px">')

def _aktionen(text):
    teile = [t.strip() for t in text.split(";") if t.strip()]
    out = []
    for t in teile:
        icon = next((i for k, i in AKTION_ICON if k in t), "aktion-befehl")
        out.append(f'<li>{_icon(icon, t.split("(")[0].strip())} {html.escape(t)}</li>')
    return "<ul>" + "".join(out) + "</ul>"

def spielen_html(f, name="Mara Voss"):
    """Abschnitt 'Spielen' (details-Inhalt) aus den MD-Feldern."""
    profil = dict(re.findall(r"(MOV|CC|BS|PH|WIP|ARM|BTS|VITA|S) ([\d-]+)", f.get("Profil", "")))
    zeilen = "".join(
        f'<tr><td>{_icon(ICONS[k], k)}</td><td><strong>{k}</strong></td>'
        f'<td><strong>{profil.get(k, "")}</strong></td><td>{ERKLAERUNG[k]}</td></tr>'
        for k in ICONS)
    waffen = ""
    for k, v in f.items():
        if k.startswith("Waffe "):
            bild = re.search(r"Bild \S+/([^/ ]+\.webp)", v)
            img = (f'<img src="assets/img/spielkarten/{bild.group(1)}" '
                   f'alt="{html.escape(k)}" width="120" height="120">') if bild else ""
            waffen += f"<li>{img}<br><strong>{html.escape(k[6:])}</strong>: {html.escape(re.sub(r'Bild \S+, ', '', v))}</li>"
    return f"""<div class="spielkarte">
<p><img src="assets/img/spielkarten/mara-voss-ausweis.webp" alt="Ausweisbild {name}" width="160" height="160"></p>
<p><strong>{html.escape(f.get('Einheit',''))} · {html.escape(f.get('Kosten',''))}</strong></p>
<p>{html.escape(f.get('Spielsatz',''))}</p>
<p>{html.escape(f.get('Stärke',''))}</p>
<p><strong>Fast immer: W20 ≤ Wert.</strong> {html.escape(f.get('Werte-Erklärung',''))}</p>
<div class="tabelle"><table><tbody>{zeilen}</tbody></table></div>
<p><strong>Spezialist:</strong> {html.escape(f.get('Spezialist',''))}</p>
<p>{html.escape(f.get('Fähigkeit 1',''))}</p>
<p>{html.escape(f.get('Fähigkeit 2',''))}</p>
<h4>Was kann ich jetzt tun?</h4>
<p><strong>AKTIVIEREN → Befehl ausgeben → 1. Aktion → Feind sieht dich? Er reagiert (ARO) → 2. Aktion</strong></p>
<p><strong>Dein Zug</strong> — zwei kurze Aktionen oder eine lange:</p>
{_aktionen(f.get('Aktionen eigener Zug',''))}
<p>{_icon('aktion-klettern','Lange Aktion')} <strong>Lange Aktion (ganzer Befehl):</strong> {html.escape(f.get('Lange Aktion',''))}</p>
<p>{_icon('aktion-lieutenant','Lieutenant-Befehl')} <strong>Befehl:</strong> {html.escape(f.get('Befehl',''))}</p>
<p>{_icon('aktion-empfohlen','Empfohlen')} <strong>Empfohlen:</strong> {html.escape(f.get('Empfohlen',''))}</p>
<p><strong>Gegnerzug — Reaktion (ARO), genau eine:</strong></p>
{_aktionen(f.get('Reaktion (ARO)',''))}
<h4>Waffen</h4><ul>{waffen}</ul>
<p><strong>Entdecken:</strong> {html.escape(f.get('Entdecken',''))}</p>
<p><strong>Unterdrückungsfeuer:</strong> {html.escape(f.get('Unterdrückungsfeuer (Suppressive Fire, lange Aktion)',''))}</p>
<p><strong>Würfel:</strong> {html.escape(f.get('Würfel',''))}</p>
<p><strong>Am Tisch:</strong> {html.escape(f.get('Am Tisch',''))}</p>
<p><strong>Warnung:</strong> {html.escape(f.get('Warnung',''))}</p>
<p><em>{html.escape(f.get('Merksatz',''))}</em></p>
<p><a href="spielkarte-mara-voss.html">Spielkarten ansehen (Karte 1/2 und 2/2)</a> ·
<a href="pdf/Mara-Voss-Spielkarten-A5.pdf" download>Spielkarten A5 als PDF herunterladen</a></p>
</div>"""
