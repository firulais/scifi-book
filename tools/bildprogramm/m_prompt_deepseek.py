"""Alles an DeepSeek geben, Prompt zurückbekommen. Schlüssel: Umgebungsvariable DEEPSEEK_API_KEY."""
import json, os, urllib.error, urllib.request
from gemeinsam import Fehler, config, als_programm

SYSTEM = ("Du bist Bild-Prompt-Autor für ein Fan-Buch. Antworte nur mit JSON: {\"szene\": \"...\", \"anwesend\": [\"Name\"]}. "
          "anwesend: die Namen aus der Figurenliste, die in dieser Szene körperlich dabei sind, genau so "
          "geschrieben. Wer nur erwähnt wird, fehlt in anwesend und in szene. "
          "szene: 2 bis 4 deutsche Sätze für EIN Bild: wer ist zu sehen (mit Aussehen und Alter), wo, "
          "welche eine Handlung, was muss sichtbar sein, Licht. Nichts erfinden, keine Dialoge zitieren, "
          "keine Ausrüstungslisten. Kinder aus dem Text ausdrücklich als Kinder benennen.")


def run(a):
    c = config()
    key = os.environ.get("DEEPSEEK_API_KEY", "").strip().strip("\"'“”„ ")
    if not key:
        raise Fehler("DEEPSEEK_API_KEY fehlt")
    paket = {k: a[k] for k in ("text", "figuren", "ort", "stil")}
    koerper = {"model": c["deepseek_model"], "response_format": {"type": "json_object"},
               "messages": [{"role": "system", "content": SYSTEM},
                            {"role": "user", "content": json.dumps(paket, ensure_ascii=False)}]}
    anfrage = urllib.request.Request(
        os.environ.get("DEEPSEEK_URL", c["deepseek_url"]), json.dumps(koerper).encode("utf-8"),
        {"Content-Type": "application/json", "Authorization": "Bearer " + key})
    for versuch in (1, 2):
        try:
            with urllib.request.urlopen(anfrage, timeout=120) as r:
                antwort = json.load(r)
            szene = json.loads(antwort["choices"][0]["message"]["content"])["szene"].strip()
            if len(szene) < 40:
                raise ValueError("Szene zu kurz")
            break
        except (urllib.error.URLError, TimeoutError, KeyError, ValueError, TypeError, AttributeError) as e:
            if versuch == 2:
                raise Fehler(f"DeepSeek: {e}")
    s = a["stil"]
    a["prompt"] = {"quelle": "deepseek",
                   "text": f"{s['stilzeile']}. {a['ort']['welt']}. {szene} {s['regeln']}"}
    anwesend = json.loads(antwort["choices"][0]["message"]["content"]).get("anwesend")
    if isinstance(anwesend, list):
        a["prompt"]["anwesend"] = [str(n).strip() for n in anwesend]


if __name__ == "__main__":
    als_programm(run)
