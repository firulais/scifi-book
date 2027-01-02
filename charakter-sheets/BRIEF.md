# Brief Charakter-Sheets (Teilpakete)

Lies die Roster-Datei deines Teilpakets in `charakter-sheets/chunks/roster-<von>-<bis>.json`
(Name, Einheit, Teams, Vorkommen). Für JEDE Figur voll wie Romanfigur, Deutsch,
Erwachsenenbuch, keine Plastik-Menschen:

- beschreibung: Alter/Herkunft/Aussehen/Charakter, 3–4 Sätze
- leben: Leben und Familie
- werdegang: Gutes, Schlechtes, warum sie/er es wurde und nicht der Kollege
- preis, andenken, beziehungen
- hierarchie: 3 Stufen über, 3 unter, mit Namen (PanO: Mara Voss/Ibarra/Braga/Andrade;
  Shasvastii: Sshae/Ssael/Kharvok/EI; Kestrel: Vivian Cross/Mara;
  Shindenbutai: Akari Shimada; Liste: Lucia/Tobias/Solana; unterstellte erfundene Namen)
- roman: Statisten-Anwesenheit in den Missionen, ohne Roman zu widersprechen
- freizeit: was, mit wem, Kollegen/Bekannte, Kreis, Hobby, Kleidung, ohne Waffe/Rüstung
- prompt_profil: Aussehen konstant

Dronen/Taigha: Rufname, Betreuer/Crew als Familie, Dienstgeschichte als Werdegang,
Wartungsritual/Freizeit mit Crew. Keine offiziellen Profilwerte/Waffenwerte, nur Einheitenname.

JSON-Liste nach `charakter-sheets/chunks/text-<von>-<bis>.json`, Felder:
nr,name,rolle,fraktion,beschreibung,leben,werdegang,preis,andenken,beziehungen,
hierarchie,roman,freizeit,prompt_profil. Rolle: `Fraktion · Einheit, Listen-Verstärkung`.

Je Figur 3 ECHTE Bilder Hochformat, keine Ausschnitte/Varianten desselben Bildes:
Referenz (Porträt Dienstkleidung/Rüstung zur Einheit, Infinity-inspirierter Sci-Fi-Stil,
kein Text/Logo), Stimmung (Einsatzszene, Referenz als Identitätsvorlage),
Freizeit (zivil, ohne Waffe/Rüstung, mit Begleitern, Referenz als Vorlage).
Alle Erwachsene, Aliens erwachsen, Dronen als Maschine/Tier.

Speichern als WebP Hochformat (PIL, Breite ca. 900):
`bilder/referenz/sheet-<nr>.webp`, `bilder/stimmung/sheet-<nr>.webp`,
`bilder/freizeit/sheet-<nr>-freizeit.webp` unter `~/workspace/scifi-book/`.
Prüfen: existieren, Hochformat, paarweise verschieden (Hash). Kurz berichten.
