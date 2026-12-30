"""Hinweis einer Entscheidung: eigene Zeile, runde Klammern, klein und grau.
Die .md-Texte behalten die eckigen Klammern; hier ändert sich nur die Darstellung."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r'(<a href="#abschnitt-\d+" data-abschnitt="abschnitt-\d+">)((?:(?!</a>).)*?)'
                  r'\s*\[([^\[\]]*)\]\s*→ (Abschnitt \d+)</a>', re.S)
ZEILE = re.compile(r'<li>((?:(?!</li>|<a ).)*?)\s*\[([^\[\]]*)\]'
                   r'((?: <strong>[^<]*</strong>)?) → (Abschnitt \d+)</li>', re.S)
MD = re.compile(r'^(.*?)\s*\[([^\[\]]+)\]\s*→\s*(\S.*)$')


def web():
    for p in (ROOT / "docs").glob("*.html"):
        s = p.read_text(encoding="utf-8")
        t = LINK.sub(r'\1\2 <span class="hinweis">(\3) → \4</span></a>', s)
        t = ZEILE.sub(r'<li>\1 <span class="hinweis">(\2)\3 → \4</span></li>', t)
        if t != s:
            p.write_text(t, encoding="utf-8")


def pdf(zeile, inline):
    """Markup für eine Entscheidungszeile im PDF."""
    m = MD.match(zeile)
    if not m:
        return inline(zeile)
    text, hinweis, ziel = m.groups()
    return (f'{inline(text)}<br/><font size="9" color="#6b757e">'
            f'({inline(hinweis)}) → {inline(ziel)}</font>')
