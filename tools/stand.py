"""Datum und Uhrzeit des PDF-Baus: Stempel in den PDFs und neben den Download-Links."""
import json, re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
PDFDIR = ROOT / "docs/pdf"
DATEI = PDFDIR / "STAND.json"
JETZT = datetime.now(ZoneInfo("Europe/Vienna")).strftime("%d.%m.%Y, %H:%M")
STEMPEL = f"Stand {JETZT}"


def karten_stempel(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 6)
    canvas.setFillGray(0.45)
    canvas.drawRightString(doc.pagesize[0] - 25, 10, STEMPEL)
    canvas.restoreState()


def links_aktualisieren():
    """Seitenzahl, Größe und Stand neben jedem PDF-Link in docs/*.html."""
    if not DATEI.exists():
        return
    stand = json.loads(DATEI.read_text(encoding="utf-8"))
    muster = re.compile(r'(href="pdf/([^"]+\.pdf)"(?:(?!href=).){0,120}?)'
                        r'(\d+ Seiten · [\d,]+ MB)(?: · Stand [\d.]+, \d\d:\d\d)?', re.S)

    def neu(m):
        e = stand.get(m.group(2))
        if not e:
            return m.group(0)
        return f"{m.group(1)}{e['seiten']} Seiten · {e['mb']} MB · Stand {e['zeit']}"

    for p in (ROOT / "docs").glob("*.html"):
        s = p.read_text(encoding="utf-8")
        t = muster.sub(neu, s)
        if t != s:
            p.write_text(t, encoding="utf-8")
