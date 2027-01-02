# Konzept: Benachrichtigung bei „Zug an Claude“ (30.12.2026)

Status: eingerichtet am 30.12.2026 (`.github/workflows/zug-an-claude.yml`). Zustellung am Handy noch nicht bestätigt.

## Ziel
unclesrouge erfährt ohne Claude-Credits, wann Muse fertig ist, und schreibt Claude dann „Zug“.

## Lösung
- GitHub Action im Repo, läuft bei jedem Push auf `main`.
- Enthält eine Commit-Nachricht „Zug an Claude“, legt sie ein Issue an und erwähnt darin den Repo-Inhaber.
- Die GitHub-App am Handy meldet die Erwähnung. Nach der Prüfung wird das Issue geschlossen.

## Voraussetzungen
- GitHub-App mit aktivierten Benachrichtigungen.
- Muse schreibt „Zug an Claude“ in die Commit-Nachricht.
- Beim Einrichten prüfen: Schreibrecht für Workflow-Dateien und Issues; Meldung kommt am Handy an.

## Kosten
Öffentliches Repo: keine GitHub-Kosten, keine Claude-Credits für die Meldung.

## Verworfen
Stündlicher Weckruf von Claude: kostet bei jedem Nachsehen Credits.
