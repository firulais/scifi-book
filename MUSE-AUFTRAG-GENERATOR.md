# Auftrag an Muse: Generator und Seite auf einen Stand

Stand 30.12. Grundlage: Vergleich von `JS` in `tools/baue_html.py` mit `docs/assets/app.js` auf `main`.

## Richtigstellung

Frühere Notizen sagen, das `app.js` im Generator sei veraltet. **Es ist umgekehrt.** Veraltet ist die veröffentlichte Datei. Der Generator kennt Band 4/5 seit Commit 855e3bf, `docs/assets/app.js` wurde nie nachgezogen.

Folge auf der Seite (aus dem Code gelesen, nicht im Browser getestet):

- ALEPH-Romane Band 4/5: keine Gelesen-Marker
- Missionen 4/5: keine Gespielt-Marker
- Zustandsblatt: keine Einstellungen für Band 4/5

Nur in der veröffentlichten Datei steht der Galerie-Menüpunkt.

## Aufgaben

1. Den Galerie-Block vom Ende von `docs/assets/app.js` in `JS` in `tools/baue_html.py` übernehmen.
2. `docs/assets/app.js` aus dem Generator neu schreiben. Nur diese Datei, keinen Voll-Bau.
3. `?v=` in allen Seiten erhöhen, damit Handys die neue Datei laden.
4. Im Browser prüfen: `roman4-aleph.html`, `roman5.html`, `missionen4.html`, `missionen5.html` und zur Kontrolle `roman.html`. Marker, Zustandsblatt, Galerie-Link, keine Fehler in der Konsole.
5. Bau-Skripte so ändern, dass sie nach `docs/` schreiben statt nach `pages-upload/docs`. Vorher in einen leeren Ordner bauen und mit `docs/` vergleichen. Unterschiede melden, nichts überschreiben, was du nicht erklären kannst.

Punkte 1 bis 4 zuerst und als eigener Commit. Punkt 5 danach.

## Abschluss

Je Punkt „erledigt“ mit Commit oder „nicht erledigt, weil …“. Dann in `UEBERGABE.md` eintragen und den Zug an Claude zurückgeben.
