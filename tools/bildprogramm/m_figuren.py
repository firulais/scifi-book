"""Figuren des Abschnitts: aus der Registerzeile und aus dem Text, mit Beschreibung und Bild."""
import html, re
from gemeinsam import ROOT, als_programm

_CACHE = None


def alle_figuren():
    """Name -> {nr, rolle} aus der Charaktere-Seite, Profile aus PROMPT-PROFILE.md."""
    global _CACHE
    if _CACHE is None:
        _CACHE = {}
        seite = ROOT / "docs/charaktere.html"
        if seite.exists():
            s = seite.read_text(encoding="utf-8")
            muster = r'id="figur-(\d+)"[^>]*><summary>\d+\.\s*(.*?)</summary>(.*?)</p>'
            for nr, name, rest in re.findall(muster, s, re.S):
                rolle = html.unescape(re.sub(r"<[^>]+>", " ", rest)).strip()
                _CACHE[html.unescape(name).strip()] = {"nr": int(nr), "profil": rolle[:300]}
        profile = ROOT / "bilder/PROMPT-PROFILE.md"
        if profile.exists():
            for name, p in re.findall(r"^## (.+?)\n.*?Prompt-Profil:\s*(.+?)$",
                                      profile.read_text(encoding="utf-8"), re.M | re.S):
                p = re.sub(r"\s*Full body character reference.*$", "", p)
                _CACHE.setdefault(name.strip(), {"nr": None})["profil"] = p
    return _CACHE


def run(a):
    bekannt = alle_figuren()
    namen = [n.strip() for n in re.split(r",", a["abschnitt"]["zeile"].get("Figuren", "")) if n.strip()]
    text = a.get("text", "")
    vergeben = {t for n in namen for t in n.split()}
    vornamen = {}
    for name in bekannt:
        vornamen.setdefault(name.split()[0], []).append(name)
    for vorname, treffer in vornamen.items():
        # nur eindeutige Vornamen, die die Registerzeile noch nicht abdeckt
        if len(treffer) == 1 and len(vorname) > 3 and vorname not in vergeben \
                and vorname not in ("Hauptmann", "Frau", "Herr", "Doktor") and re.search(rf"\b{re.escape(vorname)}\b", text):
            namen.append(treffer[0])
    figuren = []
    for n in namen:
        treffer = bekannt.get(n) or next((v for k, v in bekannt.items() if n in k.split()), {})
        figuren.append({"name": n, "nr": treffer.get("nr"), "profil": treffer.get("profil", "")})
    a["figuren"] = figuren


if __name__ == "__main__":
    als_programm(run)
