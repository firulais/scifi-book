"""Folgen einer Entscheidung: eigene Zeile in ganzen Sätzen, klein und grau.
Die .md-Texte behalten die Kurzform in eckigen Klammern; hier ändert sich nur die Darstellung.
Die Kurzform steht zusätzlich in data-roh, daraus füllt app.js den Spielstand."""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r'(<a href="#abschnitt-\d+" data-abschnitt="abschnitt-\d+">)((?:(?!</a>).)*?)'
                  r'\s*\[([^\[\]]*)\]\s*→ (Abschnitt \d+)</a>', re.S)
MD = re.compile(r'^(.*?)\s*\[([^\[\]]+)\]\s*→\s*(\S.*)$')

# Punkte, die das Buchende unter genau diesem Namen zählt
PUNKTE = ("Herz/Beziehung", "Vorschrift/Information", "Preis/Schulden", "Vorschrift", "Samen", "Befehl beide",
          "Befehl Tobias", "Befehl Lucia", "Befehl", "Preis", "Namen", "Zählmarke")
ORT = {"Arm": "am Arm", "Bein": "am Bein", "Fuß": "am Fuß", "Hand": "an der Hand", "Schulter": "an der Schulter",
       "Kopf": "am Kopf", "Rumpf": "am Oberkörper"}


def _satz(teil):
    """Ein Eintrag -> ganzer Satz; leer, wenn er weder zählt noch etwas erklärt."""
    m = re.match(r"^(.*?)(?::\s*(.*))?$", teil.strip())
    kopf, wert = m.group(1).strip(), (m.group(2) or "").strip()
    minus = bool(re.search(r"[−-](?:\d|$)|sinkt", f"{kopf} {wert}".replace("-12", "")))
    plus = bool(re.search(r"\+|steigt", f"{kopf} {wert}"))
    name = re.sub(r"\s*(?:[+−-]\s*\d*|sinkt|steigt)$", "", wert).strip()
    basis = re.sub(r"\s*[+−]\s*\d*$", "", kopf).strip()

    if basis == "Zustand":
        return saetze(wert.replace(",", ";"))
    if basis == "Beziehung":
        wie = "wird schlechter" if minus else "wird besser"
        return f"Deine Beziehung zu {name} {wie}." if name else f"Eine Beziehung {wie}."
    if basis.startswith("Information"):
        return f"Du erfährst etwas: {name}." if name else "Du erfährst etwas Wichtiges."
    if basis.startswith("Schuld"):
        if minus:
            return "Du begleichst eine Schuld."
        return f"Eine Schuld bleibt offen: {name}." if name not in ("", "offen") else "Eine Schuld bleibt offen."
    if basis.startswith("Ruf"):
        bei = basis[3:].strip().removeprefix("bei ") or name
        wie = "sinkt" if minus else "steigt" if plus else "ändert sich"
        return f"Dein Ruf {wie} ({bei})." if bei else f"Dein Ruf {wie}."
    if basis in ("Zeit", "Zeitverlust"):
        if minus or basis == "Zeitverlust":
            return "Du verlierst Zeit."
        return "Du gewinnst Zeit." if plus else "Die Zeit wird knapp."
    if basis.startswith(("Alarm", "EI-Druck")):
        was = "Der Druck der EI" if basis.startswith("EI") else "Dein Alarm"
        if re.search(r"möglich|Fehl|Misserfolg|prüfen|Kampf", teil):
            return f"{was} kann steigen."
        return f"{was} sinkt." if minus else f"{was} bleibt gleich." if "unverändert" in teil else f"{was} steigt."
    if basis == "Tarnung":
        return "Deine Tarnung wird schlechter." if minus else "Deine Tarnung wird besser." if plus else \
            "Es geht um deine Tarnung."
    if basis == "Verletzung":
        teile = [t.strip() for t in wert.split(",")]
        if len(teile) >= 2:
            schwer = " schwer" if "schwer" in wert else ""
            return f"{teile[0]} wird{schwer} verletzt, {ORT.get(teile[1], teile[1])}."
        return "Jemand wird verletzt."
    if basis == "Heilung":
        return "Eine Verletzung heilt."
    if basis == "Gedenkliste":
        return f"Für deine Liste der Toten: {name}." if name else "Deine Liste der Toten wächst."
    if basis in PUNKTE:
        wofuer = f" ({name})" if name else ""
        return f"Ein Punkt für „{basis}“{wofuer}." if not minus else f"Ein Punkt weniger für „{basis}“."
    return ""


def saetze(roh):
    aus = []
    for teil in roh.split(";"):
        for einzel in re.split(r",\s*(?=(?:Alarm|Information|Beziehung|Schuld|Ruf|Zeit|Herz/|Vorschrift|Preis|"
                               r"Gedenkliste|Befehl|Namen|Samen|EI-Druck|Tarnung)\b)", teil):
            s = _satz(einzel)
            if s and s not in aus:
                aus.append(s)
    return " ".join(aus)


def _web(m):
    anfang, text, roh, ziel = m.groups()
    roh = html.unescape(re.sub(r"<[^>]+>", "", roh))
    satz = saetze(roh)
    return (f'{anfang}{text} <span class="hinweis" data-roh="{html.escape(roh)}">'
            f'{html.escape(satz, quote=False) + " " if satz else ""}→ {ziel}</span></a>')


def web():
    for p in (ROOT / "docs").glob("*.html"):
        s = p.read_text(encoding="utf-8")
        t = LINK.sub(_web, s)
        if t != s:
            p.write_text(t, encoding="utf-8")


def pdf(zeile, inline):
    """Markup für eine Entscheidungszeile im PDF."""
    m = MD.match(zeile)
    if not m:
        return inline(zeile)
    text, roh, ziel = m.groups()
    satz = saetze(roh)
    return (f'{inline(text)}<br/><font size="9" color="#6b757e">'
            f'{inline(satz) + " " if satz else ""}→ {inline(ziel)}</font>')
