# Konzept: Bilder über Civitai statt über den Muse-Agenten (31.12.2026)

Stand: nur Recherche, **nichts umsetzen, bis Rinaldo es sagt.**
Vorbild: Bild-Werkzeuge aus Rinaldos Tai-Chi-Projekt (privat).

## Verfahren
- Civitai-Kommandozeilenprogramm auf Rinaldos PC, angemeldet mit seinem Konto.
- Eine Liste mit einem Prompt je Zeile, ein Stapellauf erzeugt die fehlenden Bilder. Erst Probelauf, dann echt, mit Kostenlimit.
- Verbraucht **keine Muse-Tokens**, sondern Buzz (Civitai-Guthaben).
- „MuseImage“ ist dort der Name eines Bildmodells, nicht der Agent Muse.

## Kosten (Schätzung)
| Modell | Buzz je Bild | 950 Bilder | etwa |
|---|---:|---:|---:|
| SDXL | 4 | 3.800 | 4 USD |
| MuseImage | 13 | 12.350 | 12 USD |

1.000 Buzz ≈ 1 USD. Werte aus den Läufen im Tai-Chi-Projekt; vor dem Kauf mit Probelauf prüfen.
Fehlversuche, Neuerzeugungen und Referenzbilder kosten zusätzlich.

## Risiken
- Gleiche Figur über viele Bilder: mit Referenzbildern arbeiten. Im Tai-Chi-Projekt geschah das bereits (Angabe Rinaldo), nicht neu untersuchen.
- Stil muss zu den vorhandenen Bildern passen.
- Moderationsfilter kann einzelne Prompts sperren.

## Aufgaben
- [ ] CV-01 Claude: aus den Registern die Prompt-Liste und das Stapelskript bauen (33 Gegenseite zuerst).
- [ ] CV-02 Rinaldo: Probe mit 6 Bildern, je Modell 3, eine Figur mehrfach.
- [ ] CV-03 Gemeinsam: Stil und Figurentreue prüfen, Modell wählen.
- [ ] CV-04 Rest erzeugen, ins Git, einbauen.
