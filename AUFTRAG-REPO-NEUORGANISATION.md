# Auftrag: Repository neu organisieren

Stand 02.01.2027. Diese Datei ist der Einstieg für einen neuen Chat.

## Ziel

Das Repository soll so aufgeräumt sein, dass man sich auch bei weiteren Bänden auskennt: klare Ordner, wenige Dateien im Hauptordner, gleiche Namen für gleiche Dinge.

**Zuerst nur analysieren und vorschlagen. Nichts verschieben, umbenennen oder löschen, bis unclesrouge es freigibt.**

## Das Projekt

- Deutsche, inoffizielle Infinity-Fanreihe „Playable Books Human Sphere“, Autor **unclesrouge**. Öffentliches Repository: kein richtiger Name in Dateien.
- Webseite: https://firulais.github.io/scifi-book/ (GitHub Pages aus `docs/` auf `main`)
- 5 Bände mit je zwei Sichtweisen, 280 Abschnitte je Fassung, dazu Missionsbücher, Charakterbuch, Spielkarten, Hörbücher.

## Regeln für die Zusammenarbeit

- Deutsch, kurze Antworten (unclesrouge liest oft am Handy). Lesertexte ohne Insiderwissen.
- **Claude baut nichts** (kein `tools/baue.py`, kein Test-Bau). Nur Quellen ändern, committen, pushen. Gebaut und veröffentlicht wird lokal unter Windows.
- `docs/` nie von Hand ändern und nicht selbst committen.
- Keine Unteragenten, außer unclesrouge verlangt es. Guthaben sparen.
- Muse (ein zweiter KI-Helfer) arbeitet zeitweise mit. Vor dem Schreiben `git pull`. Übergaben stehen in `UEBERGABE.md`, der oberste Eintrag gilt.

## Befund

- Hauptordner: 94 `.md`-Dateien (davon 56 `KONZEPT-…`) und 18 `.bat`-Dateien. Konzepte, Listen, Protokolle und Anleitungen liegen durcheinander, viele sind erledigt oder überholt.
- `docs/` 2,3 GB (davon Ton 1,6 GB), `bilder/` 850 MB, `.git` 3,5 GB. GitHub erlaubt für Webseiten 1 GB. Siehe `KONZEPT-REPO-PAGES-GROESSE.md`.
- Bände sind uneinheitlich abgelegt: `band1/` und `band1-shasvastii/`, aber `band2/manuskript-shindenbutai/`, `band3/manuskript-nomads/`, `band4/manuskript-pano|aleph/`. Missionsbücher liegen in eigenen Ordnern.
- Bauprogramme sind je Band verschieden (`tools/baue_*.py`, `band*/baue_*.py`).
- Möglicherweise Altlasten: `html/`, `hoerbuch-build/`, `konzept-karten/`, `spielkarten-probe/`, `layout-screenshots/`. **Vor dem Löschen prüfen:** Programme schreiben teils dorthin.

## Erledigt, bitte nicht neu aufrollen

- `.bat`-Dateien: `KONZEPT-BAT.md` und `KONZEPT-PUBLISH.md` (umgesetzt, unter Windows noch nicht getestet). Namen beibehalten.
- `README.md` ist am 02.01.2027 neu geschrieben.

## Worauf zu achten ist

- Programme und `.bat`-Dateien nennen Pfade fest, auch einzelne `.md`-Namen (z. B. `STARTSEITE.md`, `BILDUNTERSCHRIFTEN.md`, `ZEITLINIE.md`, Listen-Prüfungen). Vor jedem Verschieben nach Verweisen suchen, auch in `.github/workflows/`.
- Dateinamen der Webseiten nicht ändern: Lesezeichen und Spielstände hängen daran.
- Verweise zwischen den `.md`-Dateien mitziehen.
- Verschieben mit `git mv`. Keine Git-Geschichte umschreiben ohne ausdrückliche Freigabe.
- Prüfen ohne Bau: `python3 tools/pruefe_graph.py`, geänderte Programme mit `python3 -m py_compile`.

## Erwartetes Ergebnis

`KONZEPT-REPO-STRUKTUR.md` mit:

1. Liste aller Ordner und Dateigruppen: behalten, verschieben, archivieren oder löschen, mit Begründung.
2. Zielstruktur als Baum, inklusive Platz für Band 6 und weitere.
3. Welche Programme dafür angepasst werden müssen.
4. Vorschlag, wohin Ton und große Bilder kommen.
5. Aufgabenliste in kleinen Schritten, jeder einzeln prüfbar.
6. Offene Entscheidungen für unclesrouge, wenige und klar.

## Zum Einlesen

`README.md`, oberster Eintrag in `UEBERGABE.md`, `PRODUKTIONSWISSEN.md`, `KONZEPT-REPO-PAGES-GROESSE.md`, `KONZEPT-BAT.md`, `KONZEPT-PUBLISH.md`. Die übrigen Dateien nur bei Bedarf.
