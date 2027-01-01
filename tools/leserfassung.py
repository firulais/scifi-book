#!/usr/bin/env python3
"""Leserfassung: Was Leser sehen, ohne interne Notizen.

Die .md-Quellen dürfen Arbeitsnotizen enthalten (Bildprompts, Begründungen,
Konzept, Prüfvermerke). Jeder Web-Bau liest Figurentexte über diesen Filter.
Neue interne Felder nur hier in INTERN eintragen.
"""
import re

INTERN = ("Rufnamen", "Prompt-Profil", "Zeitlinie", "Roman: Listen-Verstärkung",
          "Spielkarte-Hinweis", "Band 4 und Band 5 — Hierarchie und Spielkarte")


def rolle(s):
    return s.replace("Listen-Verstärkung", "Verstärkung")


def lese(text):
    """Markdown ohne interne Felder (Feld endet an Leerzeile oder nächstem Feld)."""
    text = re.sub(r"(?ms)^## Zeitlinie[ \t]*$.*?(?=^## |\Z)", "", text)  # Konzeptnotiz; Web hat eine eigene Zeitlinie
    aus, weg = [], False
    for zeile in text.split("\n"):
        m = re.match(r"\*\*([^*]+?):\*\*", zeile)
        if m:
            weg = m.group(1).strip() in INTERN
        elif weg and (not zeile.strip() or zeile.startswith(("#", "![", "**"))):
            weg = False
        if not weg:
            aus.append(zeile)
    t = "\n".join(z for z in aus if not re.match(r"\*[^*].*[Bb]ild.*\*\s*$", z))
    t = re.sub(r"\*\*Werdegang —[^*]*:\*\*", "**Werdegang:**", t)
    return rolle(re.sub(r"\n{3,}", "\n\n", t))


def figuren(liste):
    """Dieselbe Regel für die fertigen Einträge aus figuren.json."""
    for f in liste:
        f["rolle"] = rolle(f.get("rolle", ""))
        f["abschnitte"] = {("Werdegang" if k.startswith("Werdegang") else k): v
                           for k, v in f.get("abschnitte", {}).items() if k not in INTERN}
    return liste


def bildtext(s):
    """Bildunterschrift ohne Produktionsbegriffe."""
    s = rolle(s).replace(" So tritt die Figur im Buch auf.", "").replace(" (Ausschnitt-Variante)", "")
    s = re.sub(r"^Referenzbild:? ", "", s)
    s = re.sub(r"^Freizeit-Stimmungsbild: (.+)$", r"\1 in der Freizeit", s)
    s = re.sub(r"^Stimmungsbild: (.+?)( im Einsatz)?$", r"\1 im Einsatz", s)
    s = s.replace("Stimmungsbild aus Abschnitt", "Szene aus Abschnitt")
    s = re.sub(r"^Freizeit-Stimmungsbild (.+)$", r"\1 in der Freizeit", s)
    s = re.sub(r"^Stimmungsbild (.+)$", r"\1", s)
    return s
