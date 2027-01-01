"""Wuerfelstellen in den Manuskripten: ```wurf-Bloecke lesen und ausgeben.

Eine Form fuer alle Baende (KONZEPT-LESBARKEIT.md, Abschnitte 5, 6 und 9).
Web, PDF und Spielstand lesen nur diese Bloecke.
"""
import html
import json
import re

BLOCK = re.compile(r"^```wurf[ \t]*\n(.*?)\n```[ \t]*$", re.M | re.S)


def lies(inhalt):
    d = {"frage": "", "wer": "", "zahl": 12, "vorteile": [], "ja": "", "nein": "",
         "ja_eintrag": [], "nein_eintrag": []}
    for zeile in inhalt.splitlines():
        if not zeile.strip():
            continue
        schluessel, _, wert = zeile.partition(":")
        wert = wert.strip()
        s = schluessel.strip()
        if s == "Frage":
            d["frage"] = wert
        elif s == "Wer":
            d["wer"] = wert
        elif s == "Zahl":
            d["zahl"] = int(wert)
        elif s == "Vorteil":
            d["vorteile"].append(wert)
        elif s == "Geschafft":
            d["ja"] = wert
        elif s == "Nicht geschafft":
            d["nein"] = wert
        elif s == "Eintrag geschafft":
            d["ja_eintrag"] = [x.strip() for x in wert.split(";") if x.strip()]
        elif s == "Eintrag nicht geschafft":
            d["nein_eintrag"] = [x.strip() for x in wert.split(";") if x.strip()]
        else:
            raise ValueError("unbekannte Zeile im wurf-Block: " + zeile)
    assert d["frage"] and d["ja"] and d["nein"], "wurf-Block unvollstaendig: " + inhalt
    return d


def messer(shas):
    return "Druck der EI" if shas else "Alarm"


def eintrag_text(kurz):
    """Kurzform aus dem Block -> Text, wie er im Spielstand steht."""
    m = re.match(r"^(Zeit|Info|Tarn)([+-]\d)$", kurz)
    if m:
        return {"Zeit": "Zeit", "Info": "Information", "Tarn": "Tarnung"}[m[1]] + " " + m[2].replace("-", "−")
    m = re.match(r"^(Ruf|Bez|Befehl):(.+?)([+-]\d)$", kurz)
    if m:
        art = {"Ruf": "Ruf", "Bez": "Beziehung", "Befehl": "Befehl"}[m[1]]
        return f"{art}: {m[2]} " + m[3].replace("-", "−")
    if kurz.startswith("Schuld:"):
        return "Schuld: " + kurz[7:]
    if kurz.startswith("Verl:"):
        return "Verletzung: " + ", ".join(kurz[5:].split(","))
    if kurz == "Heil":
        return "Wunden geheilt"
    if kurz == "Name":
        return "Gedenkliste: Name verloren"
    raise ValueError("unbekannter Eintrag: " + kurz)


def folgen(d, shas=False):
    m = "der " + messer(shas) if shas else "dein Alarm"
    return d["ja"] + f" {m[0].upper() + m[1:]} sinkt.", d["nein"] + f" {m[0].upper() + m[1:]} steigt."


def _leichter(d):
    return (f"Leichter wird es, wenn du schon etwas hast. Für jeden Punkt darfst du 3 zur "
            f"{d['zahl']} dazuzählen, aber höchstens 6:")


def _schwerer(shas):
    m = messer(shas)
    return f"Schwerer wird es, wenn der Wert „{m}“ hoch ist: Bei {m} 2 ziehst du 3 ab, bei {m} 3 ziehst du 6 ab."


def absaetze(d, shas=False):
    """Fuer PDF und reinen Text: Liste von (Art, Text); Art = titel|text|punkt."""
    ja, nein = folgen(d, shas)
    wer = f"Würfle für {d['wer']}." if d["wer"] else "Würfle."
    aus = [("titel", d["frage"]),
           ("text", f"{wer} Du schaffst es mit {d['zahl']} oder weniger.")]
    if d["vorteile"]:
        aus.append(("text", _leichter(d)))
        aus += [("punkt", v) for v in d["vorteile"]]
    aus += [("text", _schwerer(shas)), ("text", "Geschafft: " + ja), ("text", "Nicht geschafft: " + nein)]
    return aus


def als_html(d, shas=False):
    e = html.escape
    ja, nein = folgen(d, shas)
    daten = {"zahl": d["zahl"], "ja": [eintrag_text(x) for x in d["ja_eintrag"]],
             "nein": [eintrag_text(x) for x in d["nein_eintrag"]], "shas": shas}
    wer = f"Würfle für {e(d['wer'])}." if d["wer"] else "Würfle."
    vorteile = ""
    if d["vorteile"]:
        vorteile = (f'<p class="wurf-hilfe">{e(_leichter(d))}</p><ul class="wurf-vorteile">'
                    + "".join(f"<li>{e(v)}</li>" for v in d["vorteile"]) + "</ul>")
    return ('<div class="wurf" data-wurf="' + e(json.dumps(daten, ensure_ascii=False), quote=True) + '">'
            f'<p class="wurf-frage">{e(d["frage"])}</p>'
            f'<p class="wurf-ziel">{wer} Du schaffst es mit <strong class="wurf-zahl">{d["zahl"]} oder weniger</strong>. '
            '<span class="wurf-gut">Niedrig ist gut.</span></p>'
            f'{vorteile}<p class="wurf-hilfe wurf-schwer">{e(_schwerer(shas))}</p>'
            f'<p class="wurf-ja"><strong>Geschafft:</strong> {e(ja)}</p>'
            f'<p class="wurf-nein"><strong>Nicht geschafft:</strong> {e(nein)}</p></div>')


def als_text(inhalt, shas=False):
    d = lies(inhalt)
    return "\n\n".join(("- " if a == "punkt" else "") + t for a, t in absaetze(d, shas))


def ersetze_durch_text(md, shas=False):
    """Fuer Werkzeuge, die nur reines Markdown verstehen."""
    return BLOCK.sub(lambda m: als_text(m.group(1), shas), md)
