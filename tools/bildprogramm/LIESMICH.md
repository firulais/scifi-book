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

## Alle Sätze über Nacht

`nacht_alle.bat` starten, einmal mit `j` bestätigen. Danach keine Rückfragen mehr.

- Grenze 10.000 Buzz. Vorher das Guthaben auf civitai.com prüfen.
- Bei 3 Fehlern hintereinander 10 Minuten Pause, dann weiter. Stopp bei fehlendem Guthaben oder Anmeldung, 30 Fehlern in Folge oder 5 unklaren Aufträgen.
- Der Rechner bleibt wach (Deckel nicht zuklappen, Netzstecker).
- Nachlesen: `arbeit/lauf.log`. Ein neuer Start macht dort weiter, wo der letzte aufgehört hat.

