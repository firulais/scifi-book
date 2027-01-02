# Konzept: Repository-Struktur

Stand 02.01.2027. Entscheidungen in Abschnitt 10, **Stand der Umsetzung in Abschnitt 11.** Die Abschnitte 1 bis 4 beschreiben den Zustand vor dem Umbau.

## 1. Befund

- Hauptordner: 94 `.md`, 18 `.bat`, 19 Ordner.
- 3,1 GB Arbeitsstand plus 3,5 GB `.git`. `docs/` 2,3 GB (Audio 1,6 GB), `bilder/` 850 MB.
- Keine Lizenzdatei.
- Bände uneinheitlich abgelegt, Bauprogramme je Band verschieden.

## 2. Vor der Veröffentlichung zu klären (Recht und Datenschutz)

Das ist keine Rechtsberatung. Eine Struktur schützt nicht vor Klagen, diese Punkte senken das Risiko.

| Punkt | Befund | Vorschlag |
|---|---|---|
| Echter Name | Nachname und Gmail-Adresse stehen in 12 Commits (nicht in den Dateien). Der Vorname stand in 86 Dateien, ist lokal ersetzt, noch nicht gepusht. | History neu (Abschnitt 8). Auf dem PC `git config user.name/user.email` auf unclesrouge umstellen. |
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
| `bilder/` | auslagern | privates Repo `scifi-bilder`; Anleitungen (`METHODE-BILDER.md`, Register) bleiben dort beisammen |
| `charakterbuch/`, `charakter-sheets/` | zusammenlegen | `figuren/` |
| `tools/` | behalten, ordnen | `bauen/`, `pruefen/`, `bilder/`, `hoerbuch/`, `army/`, `karten/`, `web/` |
| `docs/` | behalten | muss so heißen (GitHub Pages), URLs bleiben |
| `konzept-karten/` | archivieren | nach `scifi-arbeit`; Entwürfe, von keinem Programm genannt |
| `layout-screenshots/` | löschen | alte Ansichten, von keinem Programm genannt |
| `hoerbuch-build/` | Pfade berichtigen, dann löschen | 3 Programme nennen den Ordner, die gesuchten Dateien liegen dort nicht im Git |
| `html/` | prüfen, dann löschen | enthält nur eine SVG, kein Programm nennt den Pfad |
| `spielkarten-probe/` | umbenennen | `figuren/spielkarten/`; Programme schreiben dorthin |

## 4. Dateien im Hauptordner (95 `.md`, ohne dieses Konzept)

Zuordnung nach Titel, Stand-Zeile und Verweisen aus Programmen. Nicht jede Datei ganz gelesen: vor dem Archivieren prüft A1 jede auf offene Punkte.

### bleibt im Hauptordner: 1
Einstieg für Leser und Helfer.

`README`

### `inhalt/` (öffentlich): 8
Programme lesen oder schreiben sie.

`STARTSEITE`, `ZEITLINIE`, `ZEITLINIE-STIMMEN`, `ZEITLINIE-EINFUEGUNGEN`, `BILDUNTERSCHRIFTEN`, `LISTEN-BESETZUNG`, `LISTEN-PRUEFUNG`, `LISTEN-PRUEFUNG-BAND45`

### `wissen/` (öffentlich): 9
Gültige Regeln und Anleitungen.

`KONZEPT-LESBARKEIT`, `KONZEPT-NAMEN-EINDEUTIG`, `KONZEPT-ROMAN-WORKFLOW`, `KONZEPT-FOLGEBAENDE`, `KONZEPT-BAT`, `KONZEPT-PUBLISH`, `KONZEPT-BILDER-UPLOAD`, `PRODUKTIONSWISSEN`, `README-HOERBUCH`

### `baende/bandNN/konzept/` (öffentlich): 13
Gehören zu einem Band.

`KONZEPT-BAND1`, `KONZEPT-BAND1-ZWEI-TRACKS`, `KONZEPT-BAND2`, `KONZEPT-BAND3`, `KONZEPT-BAND4`, `KONZEPT-BAND5`, `KONZEPT-GEGENSEITE-BAND23`, `KONZEPT-REVISION-BAND1`, `STATISTEN-BAND1`, `STATISTEN-BAND2`, `STATISTEN-BAND3`, `STATISTEN-EINFUEGUNGEN`, `REVISION-BAND1-GEAENDERT`

### `scifi-arbeit`, Ordner `arbeit/`: 12
Laufende oder offene Arbeit, Pläne für neue Bände.

`AUFGABEN`, `AUFGABEN-LESBARKEIT`, `PROTOKOLL`, `UEBERGABE`, `MARKETING`, `ARBEITSLISTE-WIEDERHOLUNGEN`, `GESAMT-INDEX`, `AUFTRAG-REPO-NEUORGANISATION`, `KONZEPT-REPO-PAGES-GROESSE`, `KONZEPT-BAND6-11-ABRISS`, `KONZEPT-CHARAKTERKARTEN-UMFELD`, `KONZEPT-NAMEN-OVERLAY`

### `scifi-arbeit`, Ordner `archiv/`: 52
Umgesetzt, überholt oder einmalig.

`ANWEISUNG-MUSE-AUFGABEN`, `ANWEISUNG-MUSE-BILDER-BAND45`, `ANWEISUNG-MUSE-GEGENSEITE-BILDER`, `KONZEPT-A5-CHARAKTERKARTEN`, `KONZEPT-ARMY-LISTEN`, `KONZEPT-BAND4-5-AUFGABENKATALOG`, `KONZEPT-BEFEHLSKETTE`, `KONZEPT-BENACHRICHTIGUNG`, `KONZEPT-BILDER-BAND45-ANALYSE`, `KONZEPT-BILDER-CIVITAI`, `KONZEPT-BILDER-LOKAL-DEEPSEEK-SD`, `KONZEPT-CHARAKTERBILDER`, `KONZEPT-ERWEITERUNG`, `KONZEPT-FIGUREN-TEAMS`, `KONZEPT-FIGUREN`, `KONZEPT-FORM-TON`, `KONZEPT-GELESEN-MARKER`, `KONZEPT-HAUPT`, `KONZEPT-HOERBUCH-BAND4-5`, `KONZEPT-HOERBUCH`, `KONZEPT-HTML`, `KONZEPT-INTRIGEN`, `KONZEPT-KLEINE-AENDERUNGEN`, `KONZEPT-LAYOUT`, `KONZEPT-MECHANIKEN`, `KONZEPT-MENUE-DESKTOP`, `KONZEPT-MISSION-FIGURENKARTEN`, `KONZEPT-MISSION-NACH-ROMAN`, `KONZEPT-MISSIONSZIELE-ABHAKEN`, `KONZEPT-MOBILE-NAVIGATION`, `KONZEPT-NEUVERTOUNG-GEAENDERTE`, `KONZEPT-POLITIK`, `KONZEPT-SAMMLUNG-ARBEITSLISTE`, `KONZEPT-SPIELANLEITUNG`, `KONZEPT-SPRACHE-AUTOR-SCHUTZ`, `KONZEPT-STARTSEITE`, `KONZEPT-STIMMUNGSBILDER`, `KONZEPT-ZEITLINIE`, `KONZEPT-ZUSTANDSBLATT-AUTO`, `KONZEPT-ZUSTANDSBLATT-VERBESSERUNG`, `MUSE-GALERIE`, `MUSIK-KONZEPT`, `MUSTER-UMFELD`, `PROBEKAPITEL-MINI`, `RUECKMELDUNG-MUSE-GEGENSEITE`, `STIMMUNGSBILDER-BAND45-UPLOAD-LISTE`, `UPLOAD-AUSSTEHEND-BAND2-4`, `UPLOAD-BUENDEL`, `UPLOAD-QUELLBILDER-534`, `VERZWEIGUNGEN-INDEX`, `WUERFEL-INDEX`, `ZUSTANDSBLATT-VERBESSERUNG-UPLOAD-LISTE`

Neu im Hauptordner: `LICENSE`, `LICENSE-TEXTE`, `NOTICE`, `CONTRIBUTING.md`. Dieses Konzept geht nach dem Umbau nach `scifi-arbeit`.

`.bat` (18): `build_web`, `publish_web`, `publish_all`, `start_player` bleiben. Die anderen 14 kommen nach `windows/`, Namen unverändert.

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
inhalt/                       Startseite, Zeitlinie, Listen
tools/
windows/
wissen/                       gültige Regeln und Abläufe
docs/                         fertige Webseite
.github/
```

Namen: Ordner klein mit Bindestrich, Band immer zweistellig.

Auf GitHub und auf dem PC:

| Repo | Inhalt |
|---|---|
| `scifi-book` (öffentlich) | Quellen, Programme, Webseite ohne Ton |
| `scifi-audio-1` bis `-5` (öffentlich) | Ton je Band |
| `scifi-bilder` (privat) | Originalbilder |
| `scifi-arbeit` (privat) | `arbeit/`, `archiv/` |

Auf dem PC liegen die Repos nebeneinander im selben Ordner. So finden die Programme sie ohne feste Laufwerksbuchstaben.

### Neuer Band

1. `baende/_vorlage/` nach `baende/bandNN/` kopieren und `band.json` ausfüllen.
2. Öffentliches Repo `scifi-audio-N` anlegen, Pages einschalten.
3. Nichts weiter eintragen: Die Programme finden Bände über `band.json`.

## 6. Programme, die angepasst werden müssen

- Wichtigster Schritt: eine Datei `tools/pfade.py`. Sie liest alle `band.json` und kennt die Orte von `scifi-bilder`, `scifi-arbeit` und den Audio-Repos. Dann steht kein Pfad mehr fest im Code.
- Fast 30 Programme und `.bat`-Dateien lesen `bilder/`. Das ist der größte Posten.
- Ton: `tools/hoerbuch/baue_hoerbuch.py` (Ausgabe und Adresse `audio_basis`), `erzeuge_ambient*.py`, `tools/opus.py`, `build_hoerbuch_alle.bat` und `publish_hoerbuch.bat` (committen ins Audio-Repo).
- `tools/pruefe_wiederholung.py` schreibt seine Liste künftig nach `scifi-arbeit`.
- `tools/baue*.py`, `band*/baue_*.py` (nach `tools/`), `lesezeit.py`, `bildquelle.py`, `bilder_web.py`, `zeitlinie_*.py`, `stimmungsbilder_band45.py`
- `tools/army/`, `tools/karten/`, `tools/bildprogramm/config.json`, `tools/hoerbuch/`, `tools/publish.py`
- `tools/bat/`, alle `.bat`, `.gitignore`, `README.md`
- `.github/workflows/zug-an-claude.yml`: nennt keine Pfade, kann weg, wenn Muse nicht mehr so arbeitet.

## 7. Ton und große Bilder

| Repo | Ton aus `docs/assets/audio/` | Größe etwa |
|---|---|---|
| `scifi-audio-1` | Hauptordner ohne `ambient-band2/3`, `haupt/`, `shasvastii/` | 420 MB |
| `scifi-audio-2` | `band2/`, `ambient-band2-*` | 200 MB |
| `scifi-audio-3` | `band3/`, `ambient-band3-*` | 240 MB |
| `scifi-audio-4` | `band4/`, `band4-aleph/` | 320 MB |
| `scifi-audio-5` | `band5/`, `band5-aleph/` | 360 MB |

Reihenfolge je Band: kopieren, Pages prüfen, Links umstellen, am Handy testen, erst dann aus `scifi-book` entfernen.

- Originalbilder kommen nach `scifi-bilder`. In `scifi-book` bleiben nur die Webfassungen in `docs/`.
- Die Webseite sinkt damit von 2,3 GB auf rund 0,7 GB (Grenze 1 GB). Nach der Schätzung in `KONZEPT-REPO-PAGES-GROESSE.md` wächst sie je Band um rund 60 MB. Ab etwa Band 10 wird es wieder eng.

## 8. History wegwerfen

- Nach dem Umbau und nach dem Auslagern, nicht vorher.
- Vorher vollständige Sicherung: `git clone --mirror` auf eine externe Platte.
- **Entschieden: Force-Push** eines neuen Stands ohne Vorgeschichte (`git checkout --orphan`). Issues, Sterne und Pages-Einstellungen bleiben.
- Alle anderen Branches und Tags auf GitHub löschen, sonst bleibt die alte History darüber erreichbar.
- Pull Request Nr. 1 verweist auf die alte History, und diesen Verweis kann man nicht selbst löschen.
- Einschränkung: Alte Commits sind bei GitHub über ihre Kennung noch eine Zeit abrufbar, samt Name und Mailadresse. Danach den GitHub-Support bitten, Verweis und alte Commits zu entfernen. Forks und fremde Kopien bleiben.
- Danach alle Arbeitskopien neu klonen (PC, Muse). Ein Push aus einer alten Kopie bringt die alte History zurück.

## 9. Aufgaben (der Reihe nach, jede einzeln prüfbar)

Erledigt: Vorname lokal ersetzt, Repos angelegt, Schreibzugriff per Probelauf geprüft.

| Nr. | Aufgabe | Fertig, wenn |
|---|---|---|
| A1 | Sicherung: `git clone --mirror` auf eine externe Platte | ein Klon aus der Sicherung läuft |
| A2 | Schlüsselprüfung mit `gitleaks`, Referenzbilder ansehen | keine Funde |
| A3 | `LICENSE`, `LICENSE-TEXTE`, `NOTICE` | Dateien liegen im Hauptordner |
| A4 | Lokale Commits pushen | Name ist auf GitHub in den Dateien weg |
| A5 | Ton je Band in die Audio-Repos, Links umstellen | alle Bände spielen am Handy |
| A6 | Ton aus `scifi-book` entfernen | Webseite unter 1 GB |
| A7 | `tools/pfade.py` und `band.json`, noch ohne Verschieben | Autor baut, Webseite unverändert |
| A8 | Band 1 verschieben | `pruefe_graph.py` ohne Fehler, Autor baut |
| A9 | Band 2 bis 5, einzeln | wie A8 |
| A10 | `figuren/`, `tools/`, `windows/` | alle `.bat` laufen beim Autor |
| A11 | Originalbilder nach `scifi-bilder` | Bau läuft mit dem Nachbarordner |
| A12 | `.md` einsortieren, Arbeitsunterlagen nach `scifi-arbeit` | Hauptordner wie in Abschnitt 5 |
| A13 | Neue History (Abschnitt 8), alle Kopien neu klonen | nur noch der neue Stand sichtbar |

## 10. Entschieden (02.01.2027)

1. Arbeitsunterlagen (`arbeit/`, `archiv/`) kommen in ein privates Repo.
2. Texte, Bilder und Ton: CC BY-NC-SA 4.0.
3. Ton in eigene Pages-Repos.
4. Force-Push, kein neues Repository.
5. Der Vorname wird aus allen Dateien entfernt.
6. Ein Audio-Repo je Band.
7. Kein Löschen und Neuanlegen, es bleibt beim Force-Push. Deshalb den GitHub-Support bitten, den Verweis von Pull Request Nr. 1 und die alten Commits zu entfernen.
8. Muse arbeitet weiter mit und bekommt Zugriff auf `scifi-arbeit` und `scifi-bilder`.

Freigabe zum Abarbeiten am 02.01.2027, Entscheidungen trifft Claude und hält sie in Abschnitt 11 fest.

## 11. Stand der Umsetzung (02.01.2027)

| Nr. | Stand | Anmerkung |
|---|---|---|
| A1 Sicherung | entfällt | Der Autor behält seine lokale Kopie und klont den neuen Stand in ein anderes Verzeichnis. |
| A2 Schlüssel, Referenzbilder | teilweise | Suche nach Schlüsselmustern in der History (ohne `docs/*.html`): keine Funde. `gitleaks` nicht gelaufen. Referenzbilder nur stichprobenweise angesehen: eigene Figurenblätter. |
| A3 Lizenzen | erledigt | Dazu `CONTRIBUTING.md`. |
| A4 Push | erledigt | |
| A5 Ton | **Quellen umgestellt, alle 5 Bände** | Wirkt erst nach `publish_web.bat`. Geprüft: alle Dateien der Seiten liegen in den Audio-Repos, Stichprobe live abrufbar. |
| A6 Ton entfernen | offen | erst wenn der Autor die neue Webseite am Handy getestet hat |
| A7 `pfade.py`, `band.json` | erledigt, noch nicht benutzt | `python tools/pfade.py`: 5 Bände, keine fehlenden Ordner. Die Bauprogramme lesen die Dateien noch nicht. |
| A8, A9 Bände verschieben | offen | nach dem Bildlauf, mit Bau-Test beim Autor |
| A10 `figuren/`, `tools/`, `windows/` | offen | `.bat` lassen sich nur unter Windows prüfen |
| A11 Originalbilder | kopiert | 1824 Dateien in `scifi-bilder`. `bilder/` bleibt, bis das Bildprogramm fertig ist, danach neue Bilder nachkopieren. |
| A12 `.md` einsortieren | erledigt | Pfade in den Programmen nachgezogen, nur mit `py_compile` geprüft, nicht gebaut. |
| A13 Neue History | offen | zuletzt, nach A1 |

### Entscheidungen bei der Umsetzung

- **Kein Band und kein Bild verschoben,** solange das Bildprogramm läuft: Es liest die Bandordner und schreibt nach `bilder/`.
- `konzept-karten/`, `layout-screenshots/` und `html/` liegen jetzt in `scifi-arbeit/archiv/`. `hoerbuch-build/` ist ebenfalls dort, die drei Programme zeigen jetzt auf `tools/`. `spielkarten-probe/` bleibt.
- **Ton:** Gesteuert über `ton_aktiv` und `ton` in `baende/bandNN/band.json`. `build_web.bat` schreibt die Adressen in die Hörbuchseiten. Zurück geht es nur über die alte Fassung der Seiten aus Git, `false` allein stellt nichts zurück.
- **Hintergrundmusik** (`ambient-*`) bleibt in `scifi-book`: Sie ist klein.
- **Neue Hörbücher:** Nach dem Ton-Bau `python tools/ton_hochladen.py --push`. Vor A6 in die `.bat`-Dateien einbauen.
- **Audio-Repos** haben denselben Aufbau wie `docs/assets/audio/`, Dateinamen bleiben.
- `KONZEPT-REPO-STRUKTUR.md` bleibt bis zum Ende des Umbaus im Hauptordner.
- Verweise in Kommentaren und älteren Texten auf verschobene `.md` bleiben, wie sie sind.
- `build_release.bat` packt `KONZEPT-HOERBUCH.md` nicht mehr mit (jetzt privat).
- Der Ablauf „Zug an Claude“ löst nur bei Commits in `scifi-book` aus, nicht bei einer Übergabe in `scifi-arbeit`.
- Lizenztext der CC-Lizenz ist verlinkt, nicht eingefügt. Angaben zu den Piper-Stimmen in `NOTICE` noch je Modell prüfen.

