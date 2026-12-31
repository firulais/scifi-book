"""Fertigen Prompt aus der Spalte 'Prompt' des Registers nehmen."""
from gemeinsam import Fehler, als_programm


def run(a):
    text = a["abschnitt"]["zeile"].get("Prompt", "").strip(" „“\"")
    if len(text) < 40:
        raise Fehler("Kein fertiger Prompt im Register")
    a["prompt"] = {"quelle": "liste", "text": text}


if __name__ == "__main__":
    als_programm(run)
