# Konzept: Repository-Struktur

Stand 02.01.2027. **Nur Vorschlag. Nichts verschoben, umbenannt oder gelöscht.**

## 1. Befund

- Hauptordner: 94 `.md`, 18 `.bat`, 19 Ordner.
- 3,1 GB Arbeitsstand plus 3,5 GB `.git`. `docs/` 2,3 GB (Audio 1,6 GB), `bilder/` 850 MB.
- Keine Lizenzdatei.
- Bände uneinheitlich abgelegt, Bauprogramme je Band verschieden.

## 2. Vor der Veröffentlichung zu klären (Recht und Datenschutz)

Das ist keine Rechtsberatung. Eine Struktur schützt nicht vor Klagen, diese Punkte senken das Risiko.

| Punkt | Befund | Vorschlag |
|---|---|---|
| Echter Name | Nachname und Gmail-Adresse stehen in 12 Commits (nicht in den Dateien). Der Vorname stand in 86 Dateien, ist ersetzt. | History neu (Abschnitt 8), Vorname ist entfernt (A5). Auf dem PC `git config user.name/user.email` auf unclesrouge umstellen. |
| Lizenz | fehlt | `LICENSE` (Code: MIT), `LICENSE-TEXTE` (Texte, Bilder, Ton: CC BY-NC-SA 4.0), `NOTICE` |
| Corvus Belli | Hinweis „inoffiziell“ steht im README. Spielkarten enthalten Werte aus der Army-API und Regelangaben. | README-Aussage „keine Regeltexte“ prüfen. Die eigene Lizenz gilt ausdrücklich nicht für Namen, Werte und Regeln von Corvus Belli. Fanregeln von Corvus Belli suchen oder dort anfragen (noch nicht gefunden). |
| Referenzbilder | Bildaufträge nutzen Vorlagen aus Infinity-Büchern. | Prüfen, dass keine Buchseiten oder Scans im Repo liegen (`bilder/referenz/`, `konzept-karten/`). Noch nicht angesehen. |
| Schriften | Liberation und Roboto, Lizenztexte liegen bei | Zuordnung in `NOTICE` |
| Stimmen | Piper (offline), dazu alter Code für edge-tts und Google | Lizenz jeder Stimme in `NOTICE`; edge-tts entfernen, falls ungenutzt |
| Bild-KI | Bilder aus KI-Diensten | In `NOTICE` nennen |
| Schlüssel | Stichprobe in den Dateien: kein echter Schlüssel erkannt | Vor dem Neustart mit `gitleaks` prüfen |

## 3. Was passiert mit welchem Ordner

| Heute | Aktion | Wohin / Grund |
|---|---|---|
| `band1/`, `band1-shasvastii/` bis `band5/` | verschieben | `baende/bandNN/`, beide Sichtweisen zusammen |
| `missionsbuch*/` | verschieben | `baende/bandNN/missionen/` |
| `bilder/` | verschieben | `medien/bilder/`, Methoden-`.md` nach `wissen/` |
| `charakterbuch/`, `charakter-sheets/` | zusammenlegen | `figuren/` |
| `tools/` | behalten, ordnen | `bauen/`, `pruefen/`, `bilder/`, `hoerbuch/`, `army/`, `karten/`, `web/` |
| `docs/` | behalten | muss so heißen (GitHub Pages), URLs bleiben |
| `konzept-karten/` | archivieren | Entwürfe, von keinem Programm genannt |
| `layout-screenshots/` | löschen | alte Ansichten, von keinem Programm genannt |
| `hoerbuch-build/` | erst Programme anpassen, dann löschen | 3 Programme nennen den Pfad |
| `html/` | erst Programme anpassen | viele Programme nennen den Namen, Zweck je Stelle prüfen |
| `spielkarten-probe/` | umbenennen | `figuren/spielkarten/`; Programme schreiben dorthin |

## 4. Dateien im Hauptordner

| Gruppe | Anzahl ca. | Wohin |
|---|---|---|
| `README.md`, neu `LICENSE`, `LICENSE-TEXTE`, `NOTICE`, `CONTRIBUTING.md` | 5 | bleiben |
| Gültige Regeln (Lesbarkeit, Namen, Roman-Workflow, Bat, Publish, Produktionswissen) | 8 | `wissen/` |
| Gültige Konzepte je Band (`KONZEPT-BANDn`, Statisten) | 10 | `baende/bandNN/` |
| Erledigte oder überholte Konzepte | 40 | `archiv/konzepte/` |
| `ANWEISUNG-MUSE-*`, `UEBERGABE`, `PROTOKOLL`, `RUECKMELDUNG*`, `UPLOAD-*`, Prüflisten | 20 | `arbeit/` (offen) oder `archiv/` |
| Von Programmen gelesen (`STARTSEITE`, `ZEITLINIE*`, `BILDUNTERSCHRIFTEN`, Listen) | 8 | `inhalt/`, Pfade anpassen |
| `.bat` | 18 | `build_web`, `publish_all`, `publish_web`, `start_player` bleiben, Rest nach `windows/` |

Die genaue Zuordnung Datei für Datei ist Schritt A1. „erledigt/überholt“ ist noch nicht je Datei geprüft.

## 5. Zielstruktur

```
README.md  LICENSE  LICENSE-TEXTE  NOTICE  CONTRIBUTING.md
build_web.bat  publish_web.bat  publish_all.bat  start_player.bat
baende/
  band01/
    band.json                 Titel, Sichtweisen, Pfade
    konzept/
    pano/manuskript/akt1-5.md
    shasvastii/manuskript/akt1-5.md
    missionen/
  band02/ ... band05/
  band06/ ... band11/         gleicher Aufbau
  _vorlage/                   kopieren für neuen Band
figuren/                      Charakterbuch, Daten, Spielkarten
inhalt/                       Startseite, Zeitlinie
medien/bilder/
tools/
windows/
wissen/                       gültige Regeln und Abläufe
docs/                         fertige Webseite
.github/
```

Namen: Ordner klein mit Bindestrich, Band immer zweistellig.

`arbeit/` und `archiv/` liegen in einem privaten Repo, nicht hier. Die Zuordnung in Abschnitt 4 gilt dafür.

## 6. Programme, die angepasst werden müssen

- Wichtigster Schritt: eine Datei `tools/pfade.py`, die `band.json` liest. Dann steht kein Bandpfad mehr fest im Code.
- `tools/baue*.py`, `band*/baue_*.py` (nach `tools/`), `lesezeit.py`, `bildquelle.py`, `bilder_web.py`, `zeitlinie_*.py`, `stimmungsbilder_band45.py`
- `tools/army/`, `tools/karten/`, `tools/bildprogramm/config.json`, `tools/hoerbuch/`, `tools/publish.py`
- `tools/bat/`, alle `.bat`, `.gitignore`, `README.md`
- `.github/workflows/zug-an-claude.yml`: nennt keine Pfade, kann weg, wenn Muse nicht mehr so arbeitet.

## 7. Ton und große Bilder

- Ton kommt in eigene Pages-Repos, eines je Band: `scifi-audio-1` bis `scifi-audio-5` (Nummer = Band, beide Sichtweisen). Band 6 bekommt `scifi-audio-6`. GitHub Pages erlaubt je Seite 1 GB, `docs/` hat 2,3 GB.
- Originalbilder (`bilder/`) in ein eigenes Repo oder lokal mit Sicherung. Im Hauptrepo nur Webfassungen.
- Damit sinkt das Hauptrepo auf grob 0,6 GB.

## 8. History wegwerfen

- Nach dem Umbau und nach dem Auslagern, nicht vorher.
- Vorher vollständige Sicherung: `git clone --mirror` auf eine externe Platte.
- **Entschieden: Force-Push** eines neuen Stands ohne Vorgeschichte (`git checkout --orphan`). Issues, Sterne und Pages-Einstellungen bleiben.
- Alle anderen Branches und Tags auf GitHub löschen, sonst bleibt die alte History darüber erreichbar.
- Einschränkung: Alte Commits sind bei GitHub über ihre Kennung noch eine Zeit abrufbar, samt Name und Mailadresse. Danach den GitHub-Support bitten, sie zu entfernen. Forks und fremde Kopien bleiben.
- Ein Push darf höchstens 2 GB groß sein: in mehreren Commits hochladen, falls noch alles drin ist.
- Danach den PC-Ordner `G:\Infinity.Missions` neu klonen.

## 9. Aufgaben (jede einzeln prüfbar)

- [ ] A1 Liste Datei für Datei: behalten, verschieben, archivieren, löschen
- [ ] A2 Sicherung anlegen; Prüfung: Klon aus der Sicherung läuft
- [ ] A3 Lizenzen und NOTICE; Referenzbilder ansehen
- [ ] A4 `tools/pfade.py` und `band.json`, noch ohne Verschieben; Prüfung: `py_compile`
- [x] A5 Vorname aus allen Dateien entfernt (02.01.2027, durch „unclesrouge“ ersetzt)
- [ ] A6 Konzepte und Listen mit `git mv` einsortieren, Verweise mitziehen
- [ ] A7 Band 1 verschieben; Prüfung: `pruefe_graph.py`, Autor baut, Webseite unverändert
- [ ] A8 Band 2 bis 5 ebenso, einzeln
- [ ] A9 Figuren, Bilder, Tools, `.bat`
- [ ] A10 Ton in eigene Pages-Repos, Originalbilder auslagern
- [ ] A11 Arbeitsunterlagen in ein privates Repo verschieben
- [ ] A12 Schlüsselprüfung
- [ ] A13 Force-Push mit frischer History, PC-Ordner neu klonen, GitHub-Support anschreiben

## 10. Entschieden (02.01.2027)

1. Arbeitsunterlagen (`arbeit/`, `archiv/`) kommen in ein privates Repo.
2. Texte, Bilder und Ton: CC BY-NC-SA 4.0.
3. Ton in eigene Pages-Repos.
4. Force-Push, kein neues Repository.
5. Der Vorname wird aus allen Dateien entfernt.
