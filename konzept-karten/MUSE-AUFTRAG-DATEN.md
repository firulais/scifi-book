# Auftrag an Muse: Army-Daten holen und in Karten-PDFs bringen

Stand 29.12.2026. Ziel: **Kein Wert wird abgetippt oder geschätzt.**

## Was schon da ist
| Datei | Inhalt |
|---|---|
| `charakter-sheets/slot-zuordnung.json` | 60 Listen mit Army-Code, jede Position einer Figur zugeordnet |
| `tools/army/baue_listen.py` | `decode_list()` liest den Code; `metadata()` und `fraktion()` lesen Army-JSON aus `quellen/army/` |
| `konzept-karten/profi/muster*.py` | Layout Profikarten (Werte noch fest im Code) |
| `konzept-karten/menue/baue_menue_v3.py` | Profikarten + Menü + Detailseiten aus einer `.md` |
| `konzept-karten/menue/VERBESSERUNGEN.md` | Vorgaben R1–R6 |

Geprüft: alle 60 Codes lassen sich dekodieren. **132 Figuren, 192 verschiedene Profile, 222 Paare Figur/Profil.**

## Wichtig: eine Figur hat mehrere Profile
Mara Voss hat in den Listen **drei** verschiedene. Ein Kartensatz gehört deshalb zu **Figur + Profil**, nicht zur Figur.

## 1. Daten holen
- Quelle: HAR-Datei, die unclesrouge am PC beim normalen Benutzen der Army-Webseite speichert.
- Benötigte Fraktionen (ID): PanOceania (101), Kestrel Colonial Force (107), Nomads (501), Shasvastii (603), Shindenbutai (1102), dazu die Stammdaten (`metadata`).
- Zu bauen: `tools/army/har_nach_quellen.py`: zieht diese Antworten aus der HAR und speichert sie als `quellen/army/metadata.json` und `faction-<id>.json`. Die HAR selbst nicht ins Git.
- **Nicht** die Schnittstelle per Skript abrufen und dabei `Origin`/`Referer` der Army-Seite vortäuschen (so macht es `baue_listen.py` derzeit). Den Abruf in `hole()` entfernen: fehlt die Datei, mit klarer Meldung abbrechen.
- Datenstand (`version`) speichern und auf jede Karte drucken.

## 2. Profile auflösen
Zu bauen: `tools/karten/profile.py`
1. Je Liste `decode_list(code)`; die Reihenfolge der Einträge entspricht `mitglieder`.
2. `unit`, `profileGroup`, `option` in `faction-<id>.json` nachschlagen.
3. Werte aus dem Profil; Fertigkeiten, Ausrüstung und Waffen aus **Profil und Option zusammen**.
4. IDs über `metadata.json` in Namen übersetzen, samt Zusätzen in Klammern (z. B. Mimetism −3, +1B).
5. Sonderfälle nicht vergessen: mehrere Profile je Einheit (TAG und Pilot, Transmutation), Peripherals.
6. Ergebnis: eine `karten-daten/<figur>-<profil>.json`.

**Die Feldnamen und Einheiten zuerst an den echten Dateien prüfen**, nicht annehmen. Ausgabe immer in Inch.

## 3. Zahlen berechnen
Zu bauen: `tools/karten/rechne.py`
- Waffenwerte (Reichweitenbänder, PS, B, Munition, Traits) aus den Daten.
- Zielzahl = Attribut + Reichweite; offen und in Deckung (−3).
- Fertigkeiten und Ausrüstung, die Zahlen ändern (X-Visor: −3 → 0, −6 → −3; BS/CC-Zusätze; Burst-Zusätze; Mimetism).
- Rettungswurf: PS + ARM oder BTS, +3 Deckung; AP halbiert aufgerundet; EXP 3 Würfe.
- Jede Regel als eigene Funktion mit Test und Seitenzahl im Regelbuch.

## 4. Karten erzeugen
Zu bauen: `tools/karten/baue_karten.py`
- Ein Generator für alle: Profikarten, dann Menü, dann Detailseiten.
- Texte je Aktion, Fertigkeit und Zustand **einmal** in `karten-texte/*.md`, mit Platzhaltern für Zahlen. Vorlage: `MENUE-Osshae.md`.
- Eine Schieß-Karte je Schusswaffe mit Waffenbild.

## Abbrechen statt raten
Der Bau bricht ab und nennt Figur und Grund, wenn
- eine ID, Waffe oder Fertigkeit keinen Namen, keine Regel oder keinen Text hat,
- ein Bild fehlt,
- eine Seite überläuft,
- Punkte oder SWC einer Liste nicht mit 150/300 und dem SWC-Limit stimmen.

## Reihenfolge und Abnahme
1. [ ] HAR eingelesen, fünf Fraktionen und Stammdaten vorhanden.
2. [ ] Alle 60 Listen aufgelöst, Punktesummen stimmen.
3. [ ] **Nur Osshae** erzeugt und mit `Osshae-Karten.pdf` verglichen. Abweichungen erklären.
4. [ ] Claude prüft jede Fertigkeit und Waffe einmal.
5. [ ] Erst dann alle Figuren.
