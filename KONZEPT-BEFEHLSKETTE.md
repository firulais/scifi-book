# Konzept — Befehlskette der militärischen Charaktere

Stand: 2026-12-28. Ergänzung für das Charakterbuch, in Aufgabenliste aufnehmen, noch nicht umsetzen. Es kommen noch mehr Änderungen.

## Zweck

Im Charakterbuch zeigen, wie die Befehlskette der militärischen Charaktere bis ganz oben geht, mit Beschreibung und Grafik. Leser, die nur ihre Fraktion kennen, verstehen so, wer wem befiehlt, wer verantwortlich ist und wo Intrigen und Verrat ansetzen.

## Inhalt je Fraktion

- PanOceania: Lina Park Fusilierin → Denis Adeyemi Korporal/Hacker → Mara Voss Leutnantin → Hauptmann Ibarra → Sektor-Kommando Acontecimento → PanOceania Oberkommando → Regierung/ALEPH-Beratung als Einfluss, nicht Befehl.
- Shasvastii: Ithil → Vorn → Sshae → Samenwächter als Hüter, nicht Befehl → Zelle → Combined Army/EI als oberste Instanz, mit Misstrauen und Preis.
- Nebenfraktionen und Auto-Player: O-12 Claire, Haqqislam Haddad, Yu Jing Mei-Lin, Nomads Yara — eigene Ketten kurz, Einflusslinien gestrichelt.
- Zivilisten: Tomas, Rui, Familie — keine Befehlskette, aber Abhängigkeiten und Schulden als Linien.

## Beschreibung

- Je Stufe: Rolle, Verantwortung, wem sie gehorcht, wen sie schützen muss, wo Befehl und Gewissen kollidieren.
- Echte Menschen statt Rangliste: Ibarras Liste, Maras Bruder, Denis' Familie, Sshaes Namen der Toten.
- Intrigen-Ansatzpunkte markieren: Geldnot, Schulden, Krankheit, diplomatische Tarnung, ALEPH-Audit.

## Grafik

- Eigene Grafik als SVG für das Charakterbuch: zwei Befehlsketten nebeneinander, PanO blau, Shasvastii grün, Nebenfraktionen grau, Einfluss gestrichelt, Zivilisten als eigene Ebene.
- Namen und Ränge lesbar, keine offiziellen Logos.
- Zusätzlich kleine Kette je Charakter auf seiner Seite: drei Stufen über und unter ihm, hervorgehoben.

## Umsetzung später

- Aufgabe SF-K04 in Sammlung/Arbeitsliste.
- Erst nach unclesrouges „umsetzen“ zusammen mit SF-K01 bis SF-K03 und weiteren Änderungen.
- Charakterbuch neu bauen, Seitenzahl und Grafik prüfen.

## Leitende Personen dahinter (Vorschlag, eigene Figuren)

Über Ibarra und Sshae benannte Personen erfinden, mit Leben und Preis, keine offiziellen Charaktere.

PanOceania:
- Oberst Helena Braga, Sektor-Kommando Acontecimento. Kennt Ibarra seit dem Einsatz mit der Namensliste, schützt ihn und benutzt ihn. Tochter in der Klinikverwaltung, eigene Schuld.
- Generalin Sofia Andrade, PanOceania-Oberkommando Neoterra. Sieht Acontecimento als Zahl in einer Tabelle und Mara als Risiko. Ehrgeiz, Angst vor ALEPH-Audit.
- Präsidentin/Regierung als Amt ohne Romanfigur, ALEPH als Einfluss mit Claire als Gesicht.

Shasvastii:
- Der Zellensprecher ohne Namen, der Sshae Befehle über tote Briefkästen gibt. Vielleicht tot, vielleicht EI-Stimme.
- Morat-Verbindungsoffizier der Combined Army als Druck von außen, eigene Ehre, eigene Verachtung.
- EI als oberste Instanz, kein Gesicht, nur Befehl und Preis.

Nebenfraktionen:
- O-12: Claire Vasseur, darüber ein Botschafter als Amt.
- Haqqislam: Haddad, darüber Kliniknetz und Silk-Händler.
- Yu Jing: Mei-Lin, darüber Familie und Staatssicherheit als Schatten.
- Nomads: Yara, darüber Schiff und Kapitän als ferne Hilfe.

## Zivilisten — wie es für sie funktioniert

Zivilisten haben keine Befehlskette, sondern Abhängigkeiten, Rechte und Preise. Im Charakterbuch als eigene Ebene zeigen, mit Grafiklinien zu Militär, Klinik, Zoll, Familie und Schulden.

- Tomas Voss: Patient, Bruder, Entscheidung über Behandlung gehört ihm. Klinik, Medikamente, Silk-Preise, Mara als Schwester und Leutnantin zugleich.
- Rui Almeida: Zollbeamter, Vorgesetzte, Schulden, Wegwerfagent wider Willen. Anwerbung über Geldnot/Messenger, Familie als Druckmittel.
- Yara und Noa: Nomaden-Mutter und Kind, Cube beschädigt, Klinik ohne Namen, Hilfe gegen Meldung.
- Aisha, June, Carla, Selin, Petra und Familien: Nachtdienst, Liebe, Briefe, Arbeit, Presse/Recht als Schutz.
- Zivilisten in Missionen: CivEvac, CASEVAC, Designated Target, Zeugen, Informanten. Schutz ist Ziel, nicht Dekoration.
- Rechte und Wege: Beschwerde, O-12, ALEPH-Audit, Presse, Gericht, Flucht, Schweigen. Jeder Weg hat Preis.
- Grafik: Zivilisten-Ebene unter den Befehlsketten, Linien für Familie, Schulden, Behandlung, Zeugenschaft, Anwerbung.

## Korrektur umgesetzt 2026-12-28

Kleine Kette je Charakter war vorgesehen, umgesetzt war nur die Gesamtgrafik. Korrigiert: Alle 46 Charaktere im Charakterbuch haben jetzt einen eigenen Abschnitt Hierarchie mit drei Stufen über und unter der Figur (soweit vorhanden, sonst „keine“/Amt), Vorgesetzte, Unterstellte und Einflusslinien; bei Zivilisten Abhängigkeiten statt Befehl. Daten in `charakterbuch/hierarchie.json`, Bau über `charakterbuch/tools/baue_charakterbuch.py`, Regel gilt für Folgebände.
