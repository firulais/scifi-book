#!/usr/bin/env python3
"""Teilregister bilder-register-akt*.md -> BILDER-REGISTER.md + BILDUNTERSCHRIFTEN.md (280)."""
import glob, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BAND2 = ROOT / "band2"

def clean(s):
    s = re.sub(r"`[^`]*\.webp`", "", s or "")
    s = re.sub(r"\s+", " ", s).strip(" ,;")
    return s

def caption_aus_prompt(prompt):
    s = re.sub(r"\([^)]*\)", "", prompt)
    s = re.sub(r"\s+", " ", s).strip(" ,;")
    s = re.sub(r"\s+([,.;:])", r"\1", s)
    if len(s) > 190:
        s = s[:190].rsplit(",", 1)[0].rstrip(" ,;")
    if s and s[-1] not in ".!?“":
        s += "."
    return s[:1].upper() + s[1:] if s else s

def sammeln():
    entries = {}
    for f in sorted(glob.glob(str(BAND2 / "bilder-register-akt*.md"))):
        name = Path(f).name
        lines = Path(f).read_text(encoding="utf-8").splitlines()
        header = None
        for line in lines:
            if line.startswith("|") and ("Abschnitt" in line or "Nr." in line):
                header = [c.strip() for c in line.strip().strip("|").split("|")]
                continue
            m = re.match(r"\| (\d+) \|", line)
            if m and header:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) != len(header):
                    continue
                d = dict(zip(header, cells))
                n = int(m.group(1))
                prompt = next((d[k] for k in d if k in ("Prompt-Kurzform", "Motiv", "Szene")), "")
                caption = d.get("Bildunterschrift", "")
                fig = next((d[k] for k in d if k.startswith("Figuren") or k == "Referenzbilder"), "")
                score = (2 if caption else 0) + (1 if re.match(r"bilder-register-akt\d\.md$", name) else 0)
                if n not in entries or score > entries[n]["score"]:
                    entries[n] = {"prompt": clean(prompt), "caption": clean(caption),
                                  "figuren": clean(fig), "quelle": name, "score": score}
        t = "\n".join(lines)
        for m in re.finditer(r"^## (\d+)[^\n]*\n(.*?)(?=^## \d+|\Z)", t, re.M | re.S):
            n, body = int(m.group(1)), m.group(2)
            cap = re.search(r"\*\*Bildunterschrift:\*\*\s*(.+)", body)
            if cap:
                pr = re.search(r"\*\*Prompt-Kurzform:\*\*\s*(.+)", body)
                fg = re.search(r"\*\*Figuren:\*\*\s*(.+)", body)
                entries[n] = {"prompt": clean(pr.group(1)) if pr else "",
                              "caption": clean(cap.group(1)),
                              "figuren": clean(fg.group(1)) if fg else "",
                              "quelle": name, "score": 3}
    for e in entries.values():
        if not e["caption"]:
            e["caption"] = caption_aus_prompt(e["prompt"])
            e["caption_abgeleitet"] = True
    return entries

def main():
    e = sammeln()
    assert sorted(e) == list(range(1, 281)), [i for i in range(1, 281) if i not in e]
    abgeleitet = sum(1 for v in e.values() if v.get("caption_abgeleitet"))
    reg = ["# Bilder-Register — Paper Flag, Band 2", "",
           "Stand: 2026-12-28. 280 Stimmungsbilder, eines je Abschnitt, "
           "`bilder/abschnitte-band2/abschnitt-001.webp` bis `abschnitt-280.webp`, "
           "WebP max. 1000 px, Qualität ca. 80, PIL-geprüft (280/280 vorhanden, keine korrupt).",
           "Stil: farbig, Anime-realistisch, Infinity-inspiriert, Shinju/Wüste/JSA, "
           "Figuren mit Referenzbildern aus `bilder/referenz/`, kein Text/keine Logos angestrebt, nur Erwachsene.",
           f"Zusammengeführt aus den Teilregistern `bilder-register-akt*.md`; bei {abgeleitet} Abschnitten "
           "ohne eigene Bildunterschrift im Teilregister ist die Unterschrift aus der Motivbeschreibung abgeleitet.",
           "Ehrlich: nicht jedes Bild endgeprüft; einzelne Bilder Hochformat, kleine erfundene Embleme/"
           "Pseudo-Schrift trotz Vorgabe möglich, Abschnitt 101 mit weißem Balken, 79 schmaler (825 px).", ""]
    for akt in range(1, 6):
        reg += [f"## Akt {akt} (Abschnitte {(akt-1)*56+1}–{akt*56})", "",
                "| Abschnitt | Prompt-Kurzform | Bildunterschrift | Figuren im Bild |",
                "|---|---|---|---|"]
        for n in range((akt - 1) * 56 + 1, akt * 56 + 1):
            v = e[n]
            reg.append(f"| {n} | {v['prompt']} | {v['caption']} | {v['figuren']} |")
        reg.append("")
    (BAND2 / "BILDER-REGISTER.md").write_text("\n".join(reg), encoding="utf-8")
    cap = ["# Bildunterschriften — Paper Flag, Band 2", "",
           "Stand: 2026-12-28. 280 Stimmungsbilder, eines je Abschnitt.", ""]
    for akt in range(1, 6):
        cap += [f"## Akt {akt}", ""]
        for n in range((akt - 1) * 56 + 1, akt * 56 + 1):
            cap.append(f"- Abschnitt {n} — {e[n]['caption']}")
        cap.append("")
    (BAND2 / "BILDUNTERSCHRIFTEN.md").write_text("\n".join(cap), encoding="utf-8")
    print("Register 280, abgeleitete Unterschriften:", abgeleitet)

if __name__ == "__main__":
    main()
