# Produktionswissen (Stand 31.12.2026)

Gesammelt von Claude aus der Arbeit im Chat und aus den Dateien im Repository, damit keine KI
und kein neuer Chat bei null anfängt. Ältere Teile des Chats sind aus einer Zusammenfassung
übernommen, nicht Zeile für Zeile nachgelesen. Bei Widerspruch gilt die neuere Fachdatei.

**Seit 02.01.2027:** Übergabe, Protokoll, Aufgaben und alte Konzepte liegen im privaten Repo `firulais/scifi-arbeit` (`arbeit/`, `archiv/`). Regeln liegen in `wissen/`, Startseite, Zeitlinie und Listen in `inhalt/`. Aufbau: `KONZEPT-REPO-STRUKTUR.md`.

## 1. Projekt
- „Playable Books Human Sphere“, freie inoffizielle Infinity-Fanreihe von unclesrouge.
- Repo `firulais/scifi-book`, live: https://firulais.github.io/scifi-book (GitHub Pages aus `docs/`).
- Bände: 1 „Open or Burn“ (+ Shasvastii), 2 „Paper Flag“ (+ Shindenbutai „No Return Address“),
  3 „Two Lieutenants“ (+ Nomads „The Fifteenth“), 4 „No Orders“ (PanO + ALEPH), 5 „The Licence“ (PanO + ALEPH).
- Je Track: 280 Abschnitte, 5 Akte zu 56, Haupttrack 100 Abschnitte (20 je Akt), Ende §280.

## 2. Rollen
- **unclesrouge:** entscheidet, gibt frei, leitet Meldungen weiter, baut Audio am eigenen PC.
- **Muse** (günstiger, kreativ): Texte, Bilder, Figuren. Arbeitet iterativ ohne Zwischenfreigaben,
  meldet „Zug an Claude“.
- **Claude** (zuverlässiger Techniker): prüft, baut Web/PDF, Seiten, Werkzeuge, Protokoll.
- Was Muse verhaut, biegt Muse gerade. Claude schreibt dafür die Rückmeldung.

## 3. unclesrouges Vorgaben
- Antworten: Deutsch, kurz, direkt, ehrlich. Erst nachdenken, erst nachsehen, dann entscheiden.
- Jedes Verfahren als Konzept + Aufgabenliste in `.md` ins Git.
- Jede Änderung ins `PROTOKOLL.md`, Offenes in `AUFGABEN.md`, bei Bedarf Konzept nachziehen.
- Token-Kosten beachten (keine Kontaktbögen durch Claude, keine unnötigen Voll-Läufe).
- Gestaltung muss vor allem gut aussehen, nicht technisch wirken. Erst Entwurf zeigen.
- Romane auch für Anfänger lesbar (Erklärblöcke bleiben). Keine Boote mehr, kreativ, überraschend.
- Maße in Zoll, wie bei Infinity üblich.
- PDFs nur auf Wunsch bauen; jedes PDF trägt Datum und Uhrzeit.
- Nichts löschen oder verschieben ohne Freigabe (228 ungenutzte Pool-Bilder bleiben).
- Besseres Audio hat niedrigste Priorität. Keine Schlüssel/Passwörter in Chat oder Git.

## 4. Feste Abläufe (Details dort)
| Thema | Datei |
|---|---|
| Wer ist am Zug | `UEBERGABE.md` |
| Romane und Gegenseite schreiben | `KONZEPT-ROMAN-WORKFLOW.md` |
| Bilder erzeugen | `bilder/METHODE-BILDER.md` |
| Bilder hochladen | `KONZEPT-BILDER-UPLOAD.md` |
| Größe von Repo und Pages | `KONZEPT-REPO-PAGES-GROESSE.md` |
| Hörbuch lokal bauen | `README-HOERBUCH.md` |
| Zeitlinie (Gegenwart NC 72) | `ZEITLINIE.md`, `KONZEPT-ZEITLINIE.md` |

## 5. Bauen und Prüfen
- Web: `python3 tools/baue.py` (braucht Pillow). Quelle sind die `.md`; `docs/` nie von Hand ändern.
- PDF (auf Wunsch): `python3 tools/baue_pdf.py`, danach `python3 tools/baue.py`.
- Gegenseite: `tools/baue_gegenseite.py` (noch ohne Abschnittsbilder, Audio, Zustandsblatt, PDF).
- Manuskript: `python3 tools/pruefe_wiederholung.py <Ordner>` (Fülltext),
  `python3 tools/pruefe_graph.py <Ordner>` (280 Abschnitte, Sprünge, Haupttrack).
- Bei Änderung an JS/CSS die Versionsnummer `?v=` in den Bauprogrammen hochzählen.
- Ansehen: `python3 -m http.server`, Screenshot in Handy-Breite; nach dem Push live prüfen
  (Seite wirklich bedienen, nicht nur Dateien abfragen).
- Git: `git pull --rebase` vor dem Push, kein Force-Push, keine Historie umschreiben,
  keine Datei über 100 MB.

## 6. Fehler, aus denen gelernt wurde
| Fehler | Regel |
|---|---|
| Konfliktmarker in `docs/hoerbuch.html`, Band-1-Player tot (Claude hatte nur die Audiodateien geprüft) | Nach Merge nach `<<<<<<<` suchen, Seite selbst bedienen |
| Muse lud Bilder als Base64-Text hoch | Binärdateien nur per Browser-Upload oder echtem git push |
| Muse überschrieb `UEBERGABE.md` mit altem Stand | Vorher pullen, ändern statt ersetzen; Claude prüft den Diff |
| Zeitlinie-Stimmen: gleicher Satz mit wechselnder Einleitung | Stichproben lesen, nicht nur Zahlen glauben |
| 1120 Bilder behauptet, 16 neu erzeugt | Meldungen nachzählen und Bilder ansehen |
| Prompts alter Bilder nicht gespeichert | Prompt je Bild ins Register |
| Arbeitsnotizen standen im Lesertext | Lesertext enthält keine Prompts, Prüfvermerke, Dateinamen |
| Claude schlug ZIP vor, ohne nach dem früheren Verfahren zu suchen | Erst im Repo und in der Historie suchen |

## 7. Spielkarten
- Quelle der Werte: Charakterbuch (Stand 29.12.); Abgleich mit Infinity Army noch offen.
- Regeln N5, die früher falsch waren: Klettern/Springen sind lange Aktionen; Hinlegen geht nur
  zusammen mit einer Bewegung und gibt keine Deckung; bei Loss of Lieutenant werden alle irregulär;
  kein „Schießen + Schießen“ in einem Befehl.
- Layout: Design von Mara/Osshae (`tools/baue_karten.py`), für Anfänger verständlich.

## 8. Offen
Siehe `AUFGABEN.md`. Stand heute: 46 Bilder im Git und im Web (`tools/bilder_web.py`), von 560 Gegenseiten-Bildern fehlen 33 (Band 3 248–280), Zeitlinie-Stimmen neu, Audio-Ablage, Alter Shasvastii/ALEPH/Yara.

## Token sparen: neuer Chat oder weiterarbeiten (31.12.)

- Bei jedem Arbeitsschritt wird der bisherige Verlauf mitgelesen. Lange Chats sind deshalb pro Schritt teurer.
- Ein neuer Chat hat Startaufwand: Er liest PRODUKTIONSWISSEN.md, UEBERGABE.md, AUFGABEN.md und das betroffene Konzept. Das Klonen selbst (Download) zählt kaum.
- Neuer Chat lohnt sich für Pakete mit vielen Schritten (z. B. K1–K6), nicht für ein, zwei kurze Fragen.
- Wurde ein langer Chat automatisch zusammengefasst, ist der Vorteil kleiner.
- Nachmessen: Prozentstand auf der Nutzungsseite vorher und nachher vergleichen.
