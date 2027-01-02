# Konzept: die publish-Dateien neu ordnen

Stand 02.01.2027. **Vorschlag, noch nicht umgesetzt.**

## Heute

| Datei | Baut | Lädt hoch | Ton |
|---|---|---|---|
| `publish_web.bat` | Webseite | alles Fertige in `docs` | nein |
| `publish_all.bat` | PDFs und Webseite | ja | nein |
| `build_and_publish_all.bat` | Hörbücher, PDFs, Webseite | ja | ja |

Probleme:

1. Fehler beim Ton gehen unter, am Ende steht trotzdem „Fertig“.
2. `build_hoerbuch_alle.bat` stellt selbst online, obwohl `build_` nur bauen soll.
3. Vor dem Hochladen gibt es keine Rückfrage.
4. Niemand prüft, ob die Seite wirklich aktualisiert wurde.
5. Eigene Änderungen an Texten werden nicht mit hochgeladen.
6. Im Verlauf steht immer nur „Web neu gebaut“.
7. Die Namen sagen nicht klar, was „alles“ ist.

## Ziel

- Nur `publish_…` stellt online.
- Der Name sagt, was gebaut wird.
- Vor dem Hochladen sieht man, was online geht.
- Fehler stehen am Ende gesammelt da.

## Vorschlag

| Neue Datei | Was sie tut | Früher |
|---|---|---|
| `publish.bat` | nur hochladen, was schon gebaut ist | neu |
| `publish_web.bat` | Webseite bauen, hochladen | wie bisher |
| `publish_pdf.bat` | PDFs und Webseite bauen, hochladen | `publish_all.bat` |
| `publish_hoerbuch.bat` | alle Hörbücher bauen, hochladen | neu |
| `publish_all.bat` | wirklich alles: Ton, PDFs, Webseite | `build_and_publish_all.bat` |

Jede `publish_…`-Datei besteht aus zwei Schritten: die passende `build_…`-Datei aufrufen, dann `tools/bat/hochladen.bat`.

## Gemeinsames Hochladen (`tools/bat/hochladen.bat`)

1. **Zeigen:** wie viele Seiten, PDFs, Tondateien und Bilder neu sind.
2. **Warnen:** wenn `docs` größer als 1 GB ist (Grenze von GitHub für Webseiten).
3. **Eigene Texte:** Gibt es geänderte Texte außerhalb von `docs`, werden sie aufgelistet. Frage: mit hochladen?
4. **Fragen:** „Jetzt online stellen? j/n“. Mit `/ja` entfällt die Frage, für den Nachtlauf.
5. **Notiz:** zum Beispiel „Veröffentlicht: 12 Seiten, 3 PDFs“.
6. **Ende:** Link zur Seite und Liste der Fehler.

## Ton

- `build_hoerbuch_alle.bat` baut nur. Mit dem Zusatz `/hochladen` (setzt nur `publish_hoerbuch.bat`) lädt sie wie heute nach jedem Hörbuch hoch. So geht bei einem Abbruch nichts verloren, und kein Upload wird zu groß.
- Jeder Fehler wird in `publish-fehler.txt` gesammelt. Gebaute Teile gehen online, am Ende steht aber „mit Fehlern“.

## Aufgaben

| Nr. | Aufgabe |
|---|---|
| P1 | `hochladen.bat`: Übersicht, Rückfrage, Notiz |
| P2 | `build_hoerbuch_alle.bat`: ohne Zusatz nur bauen, Fehler sammeln |
| P3 | Dateien nach der Tabelle anlegen und umbenennen |
| P4 | `README.md` und `KONZEPT-BAT.md` nachführen |
| P5 | Unter Windows testen, zuerst `publish_web.bat` |

## Nicht Teil davon

- Wohin der Ton kommt, weil die Seite zu groß ist: siehe `KONZEPT-REPO-PAGES-GROESSE.md`. Das ist das dringendere Problem.
- Nur geänderte Abschnitte neu vertonen.
- Automatisch prüfen, ob die Seite wirklich aktualisiert wurde (Problem 4). Das kann später dazukommen.

## Zu entscheiden

1. Passen die Namen, vor allem `publish_all.bat` als „wirklich alles, mit Ton“?
2. Rückfrage vor dem Hochladen: ja oder nein?
