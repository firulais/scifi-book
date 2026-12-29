# Band 4 „No Orders“: Verbesserungen für Muse

Grundlage: beide Romanfassungen (PanO und ALEPH, je Akt 1–5) vollständig gelesen, Stand `main` f4eaec2. Das Missionsbuch ist hier nicht geprüft.

**Regeln für die Umsetzung**
- Die Erklärblöcke bleiben. Anfänger sollen den Roman lesen können.
- Quelle ändern (`band4/manuskript-*`), dann `baue_band4.py` laufen lassen. Nicht im HTML flicken.
- A vor B vor C. Nach A jede Wahlkette einmal von § 1 bis § 280 durchklicken.

---

## A. Fehler, die Spiel oder Handlung brechen

### A1. ALEPH: Zwei Zählmarken werden nie vergeben
`vollständige Nachricht an June` und `Cube für Linas Familie` werden in § 225 und § 273 gezählt, aber kein Abschnitt vergibt sie. Höchstens 4 Punkte sind erreichbar, **Stufe I ist unmöglich**.
**Tun:** Beide Marken an den passenden Wahlen in Akt 3 vergeben (wie PanO § 133 und § 138/141/142).

### A2. Cube: Die Wahl wird später überschrieben
PanO § 139/140 und ALEPH § 139/140 erlauben, den Cube an PanO zu geben oder die Bergung zu verweigern. Danach steht auf allen Wegen: June hat die Kapsel, Mara hat den Cube „gerettet“ (auch in den Zusammenfassungen am Ende).
**Tun:** Entweder alle Wege sichtbar zu June führen (z. B. Denis holt die Kapsel zurück, eigener Abschnitt), oder zwei Zweige bis Akt 5 mitführen. Die erste Lösung ist billiger.

### A3. Nachricht und „Ja“
Ob Lina die Nachricht abschickt und June „Ja“ sagt, hängt in PanO an der Wahl. Akt 3 setzt beides für alle voraus. In ALEPH antwortet June nie, trotzdem heißt es in § 121, Lina habe „ein Ja bekommen“.
**Tun:** Das „Ja“ auf alle Wege legen oder die Sätze in Akt 3 neutral schreiben.

### A4. PanO: Zwei Menschen namens Rui Almeida
§ 1: Rui Almeida, 52, Hafenarbeiter, stirbt. § 237 ff.: Rui Almeida, 19, Hafenarbeiter, verschanzt sich am Generator. Ein Leser hält das für denselben Mann.
**Tun:** Den jungen Mann umbenennen, samt Bruder Mateus Almeida. Neuer Familienname, der in Band 4 noch nicht vorkommt. Zählmarke „Rui lebend herausgeredet“ und § 225 mitziehen.

### A5. PanO: Jorge Almeida lebt und ist tot
§ 67 überlebt er, § 230 und § 277 führen ihn als in der Klinik gestorben. In ALEPH stirbt er (§ 81).
**Tun:** In PanO aus den Totenlisten streichen.

### A6. ALEPH: Rui Tavares hat zwei Leben
§ 77/78: Rui Tavares, gefangener Fahrer mit Schulden. § 230/236: Capitão Rui Tavares, früher PanO, Mara kennt ihn aus der Ausbildung.
**Tun:** Den Fahrer aus Akt 2 umbenennen.

### A7. ALEPH Akt 5: Szenen passieren doppelt und dreifach
- § 248 und § 249: derselbe SSS-Befehl, dasselbe „Nein“. Weg 243 → 248 → 249 liest es zweimal hintereinander, § 250 ein drittes Mal.
- § 255 wiederholt Sätze aus § 249, § 252 und § 254: DAK-7 wird zweimal abgeschaltet, Ibarra gesteht zweimal.
- § 236–243: Mara beginnt das Gespräch mit Tavares, § 243 lässt es neu beginnen.
**Tun:** § 249 ohne SSS-Befehl beginnen. § 255 auf Stille und Totenliste kürzen. § 243 als Fortsetzung schreiben, nicht als Neustart.

### A8. Dienstmarke
Maras Motiv ist die Marke **ihres Vaters**. In Akt 4 gibt sie „die Dienstmarke“ ab (PanO § 181/182), später fehlt damit auch das Erbstück. PanO trägt sie mal in der Tasche, mal in der Hand. ALEPH zeigt sie sichtbar auf der Brust (z. B. § 13, § 18, § 35), und in § 267/268 wird June die Diensterkennung als Andenken gegeben.
**Tun:** Zwei Dinge klar trennen: **Vaters Marke** (bleibt immer bei ihr, in der Tasche) und **Dienstausweis** (wird abgegeben). Was June bekommt, bewusst entscheiden.

---

## B. Dinge, die den Leser aus der Geschichte werfen

### B1. Figuren reden über Akte und Bände
Betroffen: PanO in 37 Abschnitten, ALEPH in 24 (Zwischentitel nicht mitbereinigt, also einzeln prüfen). Beispiele: „Mara verstand Akt 2“ (PanO § 57), Sela: „Ich habe in Akt 1 geholfen …“, „Band 5 wird hässlich“ (ALEPH § 266, § 278), June: „Band 5: eine Lizenz …“ (ALEPH § 228, § 260).
**Tun:** Aus Fließtext und Dialog alle „Akt n“ und „Band 5“ ersetzen: „am Hafen“, „in der Klinik“, „an dem Tag, an dem Lina starb“, „was jetzt kommt“. In Kapitelüberschriften und im Schlussausblick darf es stehen.

### B2. „Die anderen waren auch da“
§ 1, § 57 und § 113 (beide Fassungen): Sätze über drei Namen, die nichts bedeuten.
**Tun:** Löschen.

### B3. Endzusammenfassungen behaupten Wege
§ 277, § 279, § 280 und die Stufentexte sagen für alle: Cube gerettet, offen gekündigt, Rui herausgeredet, Angebot geprüft. In § 273 wählt der Leser die Stufe zudem frei.
**Tun:** Nur sagen, was auf jedem Weg passiert. Alles andere mit „Wenn du … notiert hast“.

### B4. Folgen zwischen den Fassungen
„Marta“ ist in PanO ein siebenjähriges Mädchen mit dem Hund Bento, in ALEPH heißt eine alte Frau Dona Marta, und Bento ist jemand anderes.
**Tun:** In ALEPH zwei neue Namen.

### B5. Offene Fäden
- Der Konvoi in PanO Akt 2 (§ 87–111) kommt nie an. Ein Satz zu Ziel und Containern zu Beginn von Akt 3 genügt.
- PanO § 145: Mara schickt Sela weg, Sela ist trotzdem da.
- PanO § 72/74: Elias Rocha mit Bauchwunde, gleich darauf bewaffnet und unverletzt.
- PanO § 47: Mara zieht die Orange aus der Tasche, die sie nur nach Wahl § 40 hat.
- PanO § 93: „wie Lina gesagt hatte“. Den Satz sagt Lina nur in ALEPH § 15.
- ALEPH § 19/31: Mara nutzt die Rüstung vor der Unterschrift, in PanO unterschreibt sie vorher. Falls nicht gewollt, angleichen.
- ALEPH § 265/266: „annimm“ → „annehme“.

---

## C. Tempo und Stil

### C1. Akt 4 und Akt 5 stehen still
In Akt 4 wird dieselbe Anhörung mehrfach zusammengefasst, alle fünf Wege enden in der Kündigung. In Akt 5 beginnt der Kampf erst bei § 231, danach folgt langes Nachreden.
**Tun (Kündigung):** Wenn alle Wege kündigen sollen, die Wahlen als „**Wie** kündigt sie?“ beschriften. Dann ist es ehrlich.
**Tun (Ende):** § 256–280 verdichten: je Figur eine Szene mit Handlung, keine Aufzählung. Die Zahl der Abschnitte bleibt.

### C2. Doppelte Absätze
PanO 29 und ALEPH 41 längere Absätze stehen mehr als einmal in einer Fassung (Zählung ohne Wahl- und Würfelzeilen). Vor allem Aktenden und parallele Zweige.
**Tun:** Zweige dürfen gleich enden, aber nicht gleich erzählen. Pro Zweig mindestens eine eigene Beobachtung.

### C3. Leitsätze abgenutzt
| Satz | PanO | ALEPH | Ziel je Fassung |
|---|---|---|---|
| „Kein Tod ohne Namen“ | 14 | 33 | 6, an den Höhepunkten |
| „langsam, wie Braga“ | 5 | 16 | 3 |
| „Schön, aber mit Preis“ | 10 | 6 | 3 |
| „Fast ist ehrlich“ | 4 | 5 | 1 |

Außerdem: die Formel „wusste drei Dinge“ am Aktende höchstens einmal. „Ibarra schnell, Braga langsam“ zeigen (Stift, Seiten), nicht jedes Mal sagen.

### C4. Dramaturgie: eine Sache, die viel bringt
Linas Tod ist der stärkste Moment. Danach wird er oft benannt und erklärt.
**Tun:** In Akt 4 und 5 an zwei Stellen statt der Erklärung ein Gegenstand: das Halstuch, der schiefe Kuchen, die nicht beantwortete Nachricht. Ohne Kommentar.
