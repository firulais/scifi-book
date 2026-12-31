# Bildprogramm (Stimmungsbilder, lokal)

Erzeugt die fehlenden Stimmungsbilder über die Civitai CLI. Aufbau und Entscheidungen: `KONZEPT-BILDER-LOKAL-DEEPSEEK-SD.md`, Abschnitte 17 bis 20.

## Start unter Windows

1. Repository holen, Python 3 installiert.
2. Civitai CLI unter `D:\Civitai\civitai.exe` (sonst `config.json` anpassen), einmal `civitai login --scopes generate`.
3. Nur für DeepSeek-Prompts (Band 4/5): `set DEEPSEEK_API_KEY=...` bzw. als Umgebungsvariable. Nie ins Git.
4. `build_bilder.bat` starten.

## Aufrufe

| Zweck | Befehl |
|---|---|
| Probelauf, kostet nichts | `python worker.py --satz g3` |
| 3 echte Bilder | `python worker.py --satz g3 --probe 3 --echt` |
| Alle 33 aus Band 3 | `python worker.py --satz g3 --echt --max-buzz 450` |
| Prompt ansehen, ohne Bild | `python worker.py --satz b5-pano --probe 3 --nur-prompt` |
| Ohne Referenzbilder | `... --referenzen 0` |

Danach: `arbeit/kontaktbogen.jpg` ansehen, Bilder prüfen, erst dann committen (das Programm committet nie). Protokoll: `bilder/LAUF-BILDPROGRAMM.md`.

Nicht gefällt ein Bild: Datei löschen und neu starten, der Abschnitt gilt dann wieder als offen.
