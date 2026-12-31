# Konzept: Bilder über Civitai

Zusammengeführt in `KONZEPT-BILDER-LOKAL-DEEPSEEK-SD.md` (Abschnitt 16 und Anhang A, 31.12.2026).

## Modellvergleich 31.12. (Gegenseite, Abschnitt 248)

Gleicher deutscher Prompt, Civitai-Generator, Test von Rinaldo. Je ein Bild pro Modell, also ein Anhaltspunkt, keine Messreihe.

| Modell | Buzz | Format | Ergebnis |
|---|---|---|---|
| FLUX Dev fp32 + Add Micro Details + Niji semi realism | 15 | quer | Szene verfehlt: zwei Frauen, kein Kind, keine Katze, rotstichig |
| wie oben + Niji anime style | 15 | quer | Szene verfehlt, rotstichig |
| Muse Image 2 | 13 | quer | Szene richtig, sehr belebt, viel Beiwerk, Pseudoschrift |
| Muse Image | 13 | quer | Szene richtig, ruhiger, Figuren klar im Mittelpunkt (**Favorit Claude**) |
| Nano Banana (alte Version) | 60 | quadratisch | Kind richtig, Fraktionsfarben fehlen fast, Figuren blass, Stoffkatze verunglückt |
| Seedream 5.5 | 53 | quadratisch | Sauber gezeichnet, aber Sibila fast erwachsen und wie eine Braut getragen, echte statt Stoffkatze |

**Folgerung:** bei Muse bleiben. Kosten für rund 950 Bilder: Muse ca. 12 $, die anderen ca. 50–57 $ (1000 Buzz ≈ 1 $).

**Weitere Preise laut Civitai-Hilfeseite (nicht selbst getestet):** Nano Banana 2.1 ca. 44 Buzz bei 1K (bis 7 Referenzbilder), Seedream 5.0 Lite ca. 52, Muse Image bis 4 Referenzbilder.

**Vor der nächsten Produktion (Vorschlag, noch nicht getestet):**

- „alle erwachsen“ streichen, wo ein Kind vorkommt; stattdessen z. B. „Sibila ist ein kleines Kind“.
- Hochformat einstellen.
- Referenzbilder der Figuren mitgeben (Pablo sieht zwischen den Muse-Bildern verschieden aus).
- FLUX-Probe nicht als Urteil über FLUX werten: mögliche Ursachen (langer deutscher Erzählsatz, LoRAs) sind nicht geprüft.

