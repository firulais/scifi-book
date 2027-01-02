# Konzept Hörbuch Band 1 „Der warme Container“

Stand: 2026-12-28, erstellt auf unclesrouges Frage „Kannst du je Kapitel des Romans ein Hörbuch machen. Erstelle ein Konzept“.
Status: H-01 entschieden 2026-12-28: Form C Hybrid (spielbar und linear), unclesrouge. Build erfolgt lokal auf unclesrouges Rechner, nicht bei Muse (unclesrouge 2026-12-28). Muse liefert Konzept, Bau-Skript und Aussprache-Liste ins Repository, unclesrouge startet den Build selbst. Stimme/Engine offen (H-02/H-07). Keine Produktion aller Abschnitte bei Muse, keine Veröffentlichung. Aufgabe SF-K14. unclesrouge 2026-12-28: erst nur Konzept lassen, Bau-Skript noch nicht erstellen.
Autor unclesrouge, gratis, nicht-kommerziell, klar inoffizieller Fan-Artikel wie die Bücher.

## Ja, geht — aber der Roman ist kein normaler Roman

Band 1 hat 5 Kapitel/Akte mit je 56 nummerierten Abschnitten, zusammen 280 Abschnitte und 72.854 Worte:

1. Der warme Container (1–56, 14.632 Worte)
2. Die Klinik ohne Namen (57–112, 13.505 Worte)
3. Wegwerfagenten (113–168, 13.971 Worte)
4. Samen (169–224, 16.843 Worte)
5. Was rettet und tötet (225–280, 13.889 Worte)

Das Problem: Die Abschnitte verzweigen sich. Wer alle 280 Abschnitte einfach hintereinander vorliest, hört Alternativen doppelt und widersprüchlich — Tomas einmal weggebracht und einmal nicht, Entscheidungen und ihre Gegenstücke im selben Kapitel. Ein Hörbuch muss sich deshalb für eine Form entscheiden.

## Was ein Snippet ist

Ja: Die Snippets entstehen direkt aus dem Roman, kein neuer Text. Jeder der 280 nummerierten Abschnitte des Manuskripts wird ein Snippet. Je Abschnitt erzeugt der lokale Build zwei Tonstücke im Cache: den Haupttext und getrennt das Entscheidungs-Outro. Zusammen sind das 560 Tonstücke, aus denen der Build zusammensetzt:

- spielbare Fassung: 280 Tracks, je Abschnitt Haupttext plus Outro;
- lineare Fassung: 5 Akt-Dateien, nur die Haupttexte des Hauptwegs hintereinander, ohne Outros.

Ein Kapitel/Akt hat 56 Abschnitte, also 56 Snippets. Ändert sich ein Abschnitt im Manuskript, wird nur sein Snippet neu erzeugt.

## Default-Regel für den Haupttrack (unclesrouge 2026-12-28)

unclesrouge: „Warum kann für den hauptrack nicht einfach der haupttrack Default wert automatisch verwendet werden“ — kann er, das ist einfacher als ein handverlesener Hauptweg.

- Jeder Abschnitt mit Entscheidungen bekommt einen Default-Wert: die erste Entscheidung im Abschnitt. Abschnitte mit „Weiter“ haben nur ein Ziel, das ist ihr Default.
- Der Haupttrack entsteht automatisch: Start Abschnitt 1, immer dem Default folgen. Geprüft am Manuskript: Das ergibt 100 Abschnitte und endet bei Abschnitt 280, ohne Schleife und ohne Sackgasse.
- Lineare Fassung: Der Build setzt automatisch die Haupttexte dieser 100 Default-Abschnitte zu den 5 Akt-Dateien zusammen. Keine Handliste, keine Einzelentscheidung je Abschnitt. `hauptweg.json` wird vom Skript erzeugt, nicht von Hand gepflegt; nur wer einen anderen Weg will, ändert dort einen Default.
- Spielbare Fassung: Nach einem Track spielt in der HTML-Seite automatisch der Default-Track weiter, wenn der Hörer nichts antippt. Tippt er eine andere Entscheidung, geht es dort weiter und danach wieder per Default. So kann man auch ohne Tippen durchhören und jederzeit abbiegen.
- Als Datei-Playlist (`.m3u`) kann der Default-Weg dieselben 280 Track-Dateien in Default-Reihenfolge referenzieren, ohne doppelte Audiodateien.
- Offen bleibt nur, ob der Default-Weg erzählerisch der gewünschte ist (welcher Ausgang/Zustand am Ende steht). Das prüft Muse am Text und meldet es, bevor produziert wird; ändern heißt dann nur, einzelne Defaults umzuhängen.

### Option „Auto weiter“ (unclesrouge 2026-12-28)

- Schalter „Auto weiter“ im Hörbuch-Spieler der HTML-Seite. Ist er an, liest das Hörbuch den Haupttrack per Default-Regel ohne Unterbrechung bis zu Ende durch, von Abschnitt 1 bis 280 über die 100 Default-Abschnitte.
- Mit „Auto weiter“ werden die Entscheidungs-Outros übersprungen, es läuft nur der Haupttext wie ein normaler Roman. Pause und Weiterhören an derselben Stelle gehen jederzeit; die Position wird lokal im Browser gespeichert.
- Abbiegen bleibt möglich: Wer während „Auto weiter“ eine andere Entscheidung antippt, hört ab dort diesen Weg, danach folgt wieder der Default. „Auto weiter“ bleibt dabei an, bis es ausgeschaltet wird.
- Ist „Auto weiter“ aus, stoppt das Hörbuch nach jedem Abschnitt und wartet auf die Entscheidung des Hörers, wie im Buch.
- Start ist an jedem Abschnitt möglich: „Auto weiter“ ab hier folgt ab diesem Abschnitt dem Default bis zum Ende.
- Als Dateien entspricht „Auto weiter“ den 5 linearen Akt-Dateien und der Default-Playlist (`.m3u`); im Spieler ist es derselbe Ablauf ohne Dateiewechsel.

## Produktionsreihenfolge: zuerst Haupttrack (unclesrouge 2026-12-28)

unclesrouge: „Wir produzieren zuerst die für den Hauptrack aus den 280. Für das Konzept“ — also nicht alle 280 auf einmal, sondern zuerst die Abschnitte des Haupttracks.

- **Phase 1 Haupttrack:** Nur die 100 Default-Abschnitte aus den 280 produzieren, je Akt genau 20 Abschnitte, zusammen 25.299 Worte Haupttext, etwa 2,7 Stunden Hörzeit. Je Abschnitt Haupttext plus Entscheidungs-Outro, damit auch die spielbare Fassung auf dem Default-Weg funktioniert.
- Ergebnis Phase 1: „Auto weiter“ und die 5 linearen Akt-Dateien sind vollständig hörbar, dazu die 100 Tracks des Default-Wegs. Entscheidungen, die zu noch nicht vertonten Abschnitten führen, sind im Spieler als „noch nicht vertont“ markiert und nicht antippbar, statt ins Leere zu laufen.
- Prüfung Phase 1: unclesrouge hört den Haupttrack als Ganzes, prüft Stimme, Aussprache, Tempo und ob der Default-Ausgang stimmt. Fehler werden an den 100 Abschnitten korrigiert, bevor der Rest produziert wird.
- **Phase 2 Rest:** Danach die übrigen 180 Abschnitte produzieren, 43.047 Worte Haupttext. Erst dann ist die spielbare Fassung mit allen 280 Tracks vollständig. Der Cache aus Phase 1 wird wiederverwendet, nichts wird doppelt erzeugt.
- Vorteil: Das erste vollständige Hörbuch (Haupttrack) ist nach gut einem Drittel der Synthese fertig und prüfbar, statt erst nach allen 280 Abschnitten.

## Oberfläche Hörbuch-Spieler (2026-12-28)

Eigene Seite `hoerbuch.html` auf der HTML-Seite, gleicher dunkler Stil, Fraktionsfarben nur als Schrift und Linie, keine bunten Blöcke. Handy zuerst.

- Oben: Titel „Der warme Container“, Autor unclesrouge, Fan-Hinweis klein, Umschalter dunkel/hell wie die anderen Seiten.
- Spieler-Karte: Titelbild klein links, daneben Akt und Abschnitt („Akt 1 · Abschnitt 1“), darunter Stimmungsbild des Abschnitts groß, Fortschrittsbalken mit Zeit (gehört/gesamt), große Play/Pause-Taste, 15 Sekunden zurück/vor, Tempo-Auswahl (0,9×/1×/1,1×/1,25×).
- Schalter „Auto weiter“ direkt unter dem Spieler, gut sichtbar: an = Haupttrack läuft per Default bis zu Ende, Outros übersprungen; aus = Stopp nach jedem Abschnitt. Daneben Anzeige „Haupttrack: Abschnitt X von 100“ im Auto-Modus.
- Entscheidungen unter dem Spieler als Kartenliste: jede Entscheidung mit Zielabschnitt, die Default-Entscheidung mit Kennzeichnung „Default · Auto weiter“. Antippen springt zu diesem Abschnitt und spielt ihn. Noch nicht vertonte Ziele (Phase 1) grau mit „noch nicht vertont“, nicht antippbar.
- Aufklappbares Textfeld „Text mitlesen“ unter den Entscheidungen (unclesrouge 2026-12-28): Klappt den vollständigen Text des gerade laufenden Abschnitts auf, denselben Text wie im Roman, inklusive der Entscheidungen am Ende. So kann man hören oder lesen oder beides. Der Text wechselt automatisch mit dem Abschnitt, auch bei „Auto weiter“ und beim Abbiegen. Entscheidungen sind im Textfeld genauso antippbar wie die Entscheidungskarten. Eingeklappt als Standard, damit der Spieler im Vordergrund bleibt; ob offen oder zu, merkt sich der Browser lokal. Kein zweiter Textbestand: Das Feld liest aus denselben Manuskript-Daten wie Roman und Hörbuch.
- Aufklappbares Feld „Auswirkungen für die Mission“ (unclesrouge 2026-12-28): Zeigt, was die bisherigen Entscheidungen und Würfelstellen für die kommende Mission bedeuten. Oben die Wirkung der gerade gehörten Entscheidung, darunter der gesammelte Stand aus dem Zustandsblatt: Informationen, Beziehungen, Zeit, Alarmstufe, Verletzungen, Ruf, Schulden, psychische Belastung, zusätzliche Figuren und Ausrüstung, dazu die veränderten Zielzahlen der Mission (zum Beispiel Tresor öffnen leichter durch Information). Quelle sind die Wirkungen in den Entscheidungen des Manuskripts und das Zustandsblatt, kein zweiter Datenbestand. Eingeklappt als Standard, Zustand offen/zu lokal gespeichert. Bei „Auto weiter“ aktualisiert sich das Feld bei jedem Abschnitt mit, ohne den Lauf zu unterbrechen.
- Zwischenkapitel Missionen (unclesrouge 2026-12-28): An geeigneter Stelle zwischen den Kapiteln/Akten steht die Mission des jeweiligen Akts als eigenes Zwischenkapitel im Spieler: nach dem letzten Abschnitt eines Akts und vor dem ersten des nächsten, also fünfmal, passend zum Missionsbuch (Der warme Container, Die Klinik ohne Namen, Wegwerfagenten, Samen, Was rettet und tötet). Inhalt aufklappbar: Briefing, zweite Sicht, Missionsziele, Aufstellung mit SVG-Karte, Auto-Player und die gesammelten Auswirkungen als Startlage der Mission, dazu Link zur Mission auf der Missionen-Seite. Als Audio ein eigenes kurzes Briefing-Snippet je Akt, nicht Teil der 280 Abschnitte; bei „Auto weiter“ wird es angesagt und kann übersprungen werden, ohne Auto bleibt der Spieler am Zwischenkapitel stehen, bis der Hörer weitergeht. So hört man Roman, sieht die Auswirkungen und spielt dann die Mission, wie im playable book vorgesehen.

- Figuren im Spieler (unclesrouge 2026-12-28: Charakter-Texte und Bilder einbringen):
  - Aufklappbares Feld „Figuren in diesem Abschnitt“: Der Spieler erkennt die Namen der 46 Figuren im Abschnittstext und zeigt sie als Bild-Chips mit Porträt und Name, in der Reihenfolge ihres Auftretens. Die Sichtfigur des Abschnitts (Mara oder zweite Sicht wie Sshae) steht zusätzlich klein neben dem Spieler, damit man immer weiß, aus wessen Sicht man hört.
  - Antippen eines Chips oder eines Namens im Textfeld öffnet die Figurenkarte als aufklappbares Feld im Spieler, ohne die Seite zu verlassen und ohne das Audio zu stoppen: drei Bilder nebeneinander (Referenz, Stimmung, Freizeit, dieselben `figur-XX-1/2/3.webp` wie auf der Charaktere-Seite), darunter aufklappbar Beschreibung, Werdegang, Hierarchie, „Der warme Container:“ und Freizeit, plus Link „Ganze Figur auf der Charaktere-Seite“.
  - Im Textfeld „Text mitlesen“ sind Figurennamen markiert und antippbar und öffnen dieselbe Figurenkarte.
  - Am Aktanfang und im Zwischenkapitel Mission stehen die Teams als Porträt-Reihen: PanO gegen Shasvastii, dazu Auto-Player und Zivilisten der Mission, jeder mit Bild und Name, antippbar zur Figurenkarte.
  - Im Feld „Auswirkungen für die Mission“ stehen Beziehungsänderungen mit kleinem Porträt der betroffenen Figur statt nur als Name.
  - Figurenliste des ganzen Bands als eigenes aufklappbares Feld mit Suche und Fraktionsfilter wie auf der Charaktere-Seite, für alle 46 Figuren.
  - Kein zweiter Datenbestand: Texte aus denselben Charakterbuch-Daten, Bilder dieselben Dateien auf der HTML-Seite; die Zuordnung Name zu Bild erzeugt der Build aus der Figurenliste.

- Aktliste aufklappbar wie im Roman: 5 Akte, darin die Abschnitte mit Play-Knopf; Haupttrack-Abschnitte gekennzeichnet, in Phase 1 nur die 100 Default-Abschnitte aktiv, der Rest grau.
- Weiterhören: Position, Abschnitt, Auto-weiter-Stellung und Tempo werden lokal im Browser gespeichert; beim Öffnen „Weiterhören bei Akt …, Abschnitt …“.
- Zustandsblatt wie im Roman daneben/aufklappbar, Würfelstellen im Text markiert; kein eigenes Konto, keine Cloud.
- Unten Navigation wie die anderen Seiten: Start, Roman, Missionen, Charaktere, Hörbuch.

## Drei Formen

### A. Lineares Hörbuch, ein Weg durchs Buch

Ein festgelegter „Hauptweg“ durch alle Entscheidungen, je Akt eine Audiodatei, dazu eine M4B-Datei mit Kapitelmarken.

- Länge: Der kürzeste Weg hat 100 Abschnitte, ein sinnvoller Hauptweg etwa 110–130 Abschnitte, also grob 29.000–34.000 Worte.
- Hörzeit bei normalem Hörbuchtempo (ca. 150 Worte/Minute): insgesamt etwa 3,5 Stunden, je Akt etwa 40–50 Minuten.
- Vorteil: Hört sich wie ein echter Warhammer-Roman, einfach am Handy, im Auto, beim Malen.
- Nachteil: Die anderen Wege fehlen. Wer nur hört, spielt nicht. Der Hauptweg wird dadurch faktisch zur „wahren“ Geschichte für Folgebände — das muss unclesrouge entscheiden, nicht Muse.

### B. Spielbares Hörbuch, jeder Abschnitt ein Track

Alle 280 Abschnitte einzeln vertont, je Akt als Ordner/Playlist. Am Ende jedes Abschnitts liest die Stimme die Entscheidungen mit Zielnummer vor („Entscheidung eins: … Weiter mit Abschnitt zwei“). Der Hörer tippt den nächsten Track.

- Länge: alle 72.854 Worte, etwa 8 Stunden Audio. Ein Durchlauf bleibt wie im Buch etwa 2,5–3,5 Stunden, der Rest ist Wiederspielwert.
- Dateigröße bei MP3 64 kbit/s mono (für Sprache ausreichend): etwa 230 MB für alles, je Abschnitt im Schnitt unter 1 MB.
- Vorteil: Das playable book bleibt spielbar, auch mit geschlossenen Augen. Passt zur HTML-Seite: Jeder Abschnitt bekommt einen Play-Knopf, die Entscheidungs-Links führen zum nächsten Abschnitt mit seinem Audio.
- Nachteil: 280 kleine Dateien, am Handy nur mit Playlist/HTML-Seite bequem. Entscheidungen muss man antippen statt nur zuzuhören.

### C. Hybrid (Empfehlung)

Beides aus derselben Produktion:

1. Jeder Abschnitt wird einmal vertont, aber in zwei Teilen: Haupttext und Entscheidungs-Outro getrennt.
2. Spielbare Fassung: Haupttext + Outro = 280 Tracks (Form B).
3. Lineare Fassung: Nur die Haupttexte des Hauptwegs hintereinander, ohne Entscheidungs-Outros, mit Kapitelansage je Akt = 5 Dateien plus M4B (Form A).
4. Kein doppeltes Einsprechen, keine doppelte Synthese. Der Mehraufwand ist nur das Zusammensetzen.

Damit gibt es das Hörbuch zum Zuhören und das Hörbuch zum Spielen, und die HTML-Seite kann beides anbieten: „Akt anhören“ und „Abschnitt anhören und selbst entscheiden“.

## Stimme

Deutsch wird von der Sprachsynthese unterstützt, es gibt auch österreichische deutsche Stimmen (weiblich und männlich, warm/tief). Drei Besetzungsformen:

1. **Eine Erzählerstimme (Empfehlung für den Start):** Eine Stimme liest alles, Dialoge werden durch Tonfall unterschieden. Wie die meisten Warhammer-Hörbücher. Konsistent über 8 Stunden, kein Besetzungsbruch zwischen Akten.
2. **Zwei Stimmen:** Eine Stimme für PanO/Mara-Sicht, eine zweite für die Shasvastii-Sicht. Stärkt die „immer zweite Sicht“-Regel hörbar. Risiko: Dialoge zwischen beiden Teams klingen nach Erzählerwechsel statt nach Szene.
3. **Hörspiel mit Besetzung je Figur:** 46 Figuren, jede mit eigener Stimme. Machbar, aber großer Aufwand: Dialoge müssen Satz für Satz zugeordnet werden, Stimmkonsistenz über 280 Abschnitte ist die eigentliche Arbeit, Fehler fallen sofort auf. Nicht für Band 1 als ersten Schritt, allenfalls später für ein Probekapitel.

Vorschlag Ablauf Stimme: Zuerst Hörproben desselben Anfangs (Abschnitt 1) mit den Kandidaten-Stimmen der lokalen Engine, je etwa 2 Minuten. unclesrouge wählt, erst dann wird produziert. Keine Stimme wird ohne seine Wahl für 8 Stunden festgeschrieben.

Die drei Proben, die Muse am 2026-12-28 erstellt hat (Frau Österreich, Mann Österreich, Frau Deutschland, unter `hoerbuch/proben/`), sind nur eine Klang-Referenz. Die endgültige Stimme kommt aus der lokalen Engine auf unclesrouges Rechner und wird dort als Probe erzeugt, damit Probe und Produktion dieselbe Stimme sind.

## Was vorgelesen wird und was nicht

- Kapitelansage je Akt: „Der warme Container. Akt eins: Der warme Container. Von unclesrouge.“ Fan-Hinweis kurz am Anfang von Akt 1 und im Outro von Akt 5, nicht vor jedem Abschnitt.
- Abschnittsnummern: In der spielbaren Fassung ja („Abschnitt eins“), weil man sich orientieren muss. In der linearen Fassung nein, dort nur Szenenpausen.
- Entscheidungen: Nur in der spielbaren Fassung, als eigenes Outro, inklusive der Wirkungen in eckigen Klammern (Information, Beziehung, Zeit), weil sie die Missionslage verändern. In der linearen Fassung fallen sie weg.
- Würfelstellen: Werden als Erzählerhinweis gelesen („Hier entscheidet ein W20 über die Missionslage, nicht über den Weg“), Zielzahlen in der spielbaren Fassung mit angesagt, in der linearen nur der erzählerische Teil.
- Erstvorkommen-Absätze: Werden mitgelesen, sie sind Teil des Romans und für Hörer ohne Buchwissen wichtiger als für Leser. Kein Weglassen ohne Entscheidung.
- Bildunterschriften, Zustandsblatt, Register: Werden nicht vorgelesen. Das Zustandsblatt gibt es als Bild/Text in der HTML-Seite daneben.
- Markdown-Zeichen, Pfeile und Klammern werden nie vorgelesen; Zahlen und Abkürzungen werden so geschrieben, wie sie klingen sollen.

## Aussprache-Liste (vor Produktion festlegen)

Eigennamen sind die größte Fehlerquelle. Vor der Produktion eine kurze Aussprache-Liste erstellen und an einer Probe prüfen, zum Beispiel: PanOceania, Shasvastii, Sshae, Ithil, Vorn, Othae, Acontecimento, Porto Azul, ALEPH, Comlog, Mara Voss, Denis Adeyemi, Lina Park, Esteban Ibarra, Tomas, Selin, Silk, Cube, Sepsoris, Ateks. Für jeden Namen festhalten, wie er klingen soll; die Synthese bekommt die Schreibweise, die diesen Klang erzeugt, der Romantext selbst bleibt unverändert.

## Lokaler Build auf unclesrouges Rechner (Entscheidung 2026-12-28)

unclesrouge: „Nimm das in das Konzept auf, damit der build bei mir lokal am Rechner erfolgt und nicht bei dir.“ Dazu seine Übersicht der Python-TTS-Bibliotheken (edge-tts, gTTS, pyttsx3, piper-tts, Coqui TTS/XTTS v2, kokoro, parler-tts).

Das heißt: Muse produziert kein Audio. Muse liefert Konzept, Bau-Skript, Aussprache-Liste und Hauptweg-Datei ins Repository (`firulais/scifi-book`), unclesrouge holt sie sich und startet den Build auf seinem Windows-Rechner. Die Audiodateien entstehen bei ihm und bleiben erst einmal bei ihm.

### Engine-Vergleich für unseren Fall (Deutsch, 8 Stunden, Roman)

- **edge-tts** (`pip install edge-tts`): Skript läuft lokal, die Stimme kommt aber online von Microsofts Edge-Vorlesedienst, ohne API-Key. Deutsche Stimmen u. a. `de-AT-IngridNeural` und `de-AT-JonasNeural` (Österreich), `de-DE-KatjaNeural`, `de-DE-ConradNeural`, `de-DE-AmalaNeural`, `de-DE-KillianNeural`, dazu Florian/Seraphina Multilingual. Klang am natürlichsten von allen Kandidaten, Tempo und Tonhöhe einstellbar. Nachteile ehrlich: Text geht an Microsoft, Internet nötig, kein offizieller Dienst für diesen Zweck — Microsoft kann ihn jederzeit ändern oder drosseln, und ob man die erzeugten Audios öffentlich weitergeben darf, ist nicht sauber geklärt. Für den eigenen Hörgenuss unproblematisch, für die öffentliche HTML-Seite eine Entscheidung (H-07).
- **piper-tts** (`pip install piper-tts`): Wirklich lokal und offline, neuronales Modell auf der CPU, läuft auf normaler Hardware. Deutsche Stimmen u. a. thorsten (männlich, auch emotional-Variante), kerstin, ramona, eva_k, karlsson, pavoque. Modell je Stimme etwa 60 MB, wird einmal heruntergeladen. Klang gut, aber hörbar weniger ausdrucksstark als Edge, keine österreichische Stimme. Dafür: keine Cloud, keine Drosselung, keine Rechtefrage am Dienst, reproduzierbar auch in Jahren.
- **Coqui TTS / XTTS v2**: Natürlichste lokale Stimmen und Voice Cloning, aber GPU empfohlen, Installation schwer (große Abhängigkeiten, Python-Versionsgrenzen), Modell-Lizenz nur nicht-kommerziell (passt zu gratis Fan-Artikel, bleibt aber eine Einschränkung). Voice Cloning nur mit eigener Stimme oder ausdrücklicher Erlaubnis. Nur sinnvoll, wenn unclesrouges Rechner eine starke Grafikkarte hat und er das will (H-08).
- **kokoro**: Schlank und gut, aber offiziell kein Deutsch; deutsche Stimmen nur als Community-Finetunes. Nicht als Hauptweg, zu unsicher für 8 Stunden.
- **gTTS**: Online bei Google, robotischer Klang, Rate-Limits. Nicht für ein Hörbuch.
- **pyttsx3**: Offline Systemstimmen, mechanisch. Nicht für ein Hörbuch.
- **parler-tts**: Stimme per Textbeschreibung steuerbar, aber Deutsch-Qualität und Rechenbedarf für 8 Stunden nicht belegt. Nicht als Hauptweg.

### Empfehlung Engine

Das Bau-Skript unterstützt zwei Engines mit derselben Textaufbereitung:

1. `edge` für die beste Klangqualität, Kandidaten Ingrid (AT weiblich), Jonas (AT männlich), Katja (DE weiblich), Conrad (DE männlich).
2. `piper` als echte Offline-Engine, Kandidaten thorsten (männlich) und kerstin/ramona (weiblich).

Ablauf: `build-hoerbuch.bat` erzeugt zuerst Proben von Abschnitt 1 mit allen Kandidaten, unclesrouge hört lokal und wählt Engine und Stimme in einer kleinen Einstellungsdatei. Erst dann läuft die Produktion. So ist die Entscheidung H-07 (Cloud-Stimme mit Rechte-Grauzone gegen Offline-Stimme mit schwächerem Klang) eine gehörte Entscheidung, keine theoretische.

### Bau-Skript und Dateien im Repository

- `tools/hoerbuch/baue_hoerbuch.py` — Hauptprogramm: Textaufbereitung, Synthese, Prüfung, Zusammensetzen.
- `tools/hoerbuch/aussprache.json` — Aussprache-Liste, von unclesrouge editierbar.
- `tools/hoerbuch/hauptweg.json` — Abschnittsfolge der linearen Fassung, von Muse vorgeschlagen, von unclesrouge änderbar.
- `tools/hoerbuch/einstellungen.json` — Engine, Stimme, Tempo, Ausgabeformate.
- `tools/hoerbuch/requirements.txt` — Python-Pakete (edge-tts, piper-tts, mutagen für Metadaten).
- `build-hoerbuch.bat` — Doppelklick-Start unter Windows mit Menü: 1 Proben erzeugen, 2 nur Akt 1, 3 alles produzieren, 4 nur neu zusammensetzen. Legt beim ersten Start eine eigene Python-Umgebung (`.venv-hoerbuch`) an und installiert die Pakete; prüft, ob ffmpeg vorhanden ist, und sagt sonst genau, was fehlt, statt still zu scheitern.
- Nicht ins Git: erzeugte Audios, Cache, Piper-Modelle, `.venv-hoerbuch` (`.gitignore`). Ins Git kommen nur Skript, Listen und Konzept (KI-01/KI-02).

### Cache und Wiederaufnahme

8 Stunden Synthese dürfen nicht bei einem Abbruch von vorn beginnen:

- Jeder Abschnitt (Haupttext und Outro getrennt) wird als eigene Datei im Cache gespeichert, Dateiname mit Prüfsumme aus Text, Engine, Stimme und Tempo.
- Vorhandene Cache-Dateien werden übersprungen. Ändert unclesrouge einen Abschnitt oder die Aussprache-Liste, wird nur der betroffene Abschnitt neu erzeugt.
- Bei edge-tts: wenige parallele Verbindungen, automatische Wiederholung mit Wartezeit bei Drosselung, Fortschrittsanzeige je Akt („Akt 2: 34 von 56 Abschnitten“).
- Bei piper: CPU-Kerne nutzen, kein Internet nach dem Modell-Download.
- Zusammensetzen (Tracks, Akt-Dateien, M4B) ist ein eigener Schritt aus dem Cache und kann jederzeit wiederholt werden, ohne neu zu synthetisieren.

### Ausgabe auf unclesrouges Rechner

- `hoerbuch/spielbar/akt1/abschnitt-001.mp3` bis `akt5/abschnitt-280.mp3`, Haupttext plus Entscheidungs-Outro.
- `hoerbuch/linear/akt1-der-warme-container.mp3` bis `akt5-...mp3` plus `der-warme-container.m4b` mit Kapitelmarken und Titelbild.
- MP3 64 kbit/s mono für Tracks, lineare Fassung auf Wunsch höher. Metadaten: Titel, Akt, Abschnitt, Autor unclesrouge.
- Lautstärke-Normalisierung und Pausen über ffmpeg beim Zusammensetzen, damit alle Abschnitte gleich laut sind.

### Was Muse liefert und was unclesrouge tut

- Muse: Konzept, Bau-Skript, `.bat`, Aussprache-Liste, Hauptweg-Vorschlag, Anleitung im Repository; Fehler im Skript nach unclesrouges Rückmeldung korrigieren.
- unclesrouge: Repository holen, `build-hoerbuch.bat` starten, Proben hören, Engine/Stimme wählen, Produktion laufen lassen, Stichproben hören.
- Veröffentlichung (HTML-Seite, Download) erst danach und nur auf unclesrouges Wort; dann entscheidet sich auch, ob Edge-Audio öffentlich geht oder für die Öffentlichkeit mit Piper neu gebaut wird.


## Produktion

1. Skript liest dieselben `.md`-Dateien wie PDF und HTML (`band1/manuskript/akt1.md` bis `akt5.md`). Keine zweite Textfassung, die auseinanderlaufen kann.
2. Das Skript zerlegt jeden Abschnitt in Haupttext und Entscheidungs-Outro, entfernt Markdown, ersetzt Zahlen/Abkürzungen durch Sprechform, wendet die Aussprache-Liste an.
3. Synthese abschnittsweise in kleinen Stücken (Satzgrenzen) lokal auf unclesrouges Rechner, damit ein Fehler nur einen Abschnitt kostet und nicht einen ganzen Akt. Jeder Abschnitt wird als eigene Cache-Datei gespeichert und geprüft: Dauer gegen Wortzahl, Stille am Anfang/Ende, keine abgebrochenen Sätze.
4. Pausen: kurze Pause zwischen Abschnitten, längere vor Kapitelansagen. Lautstärke aller Dateien auf ein Niveau bringen, damit kein Abschnitt lauter ist als der nächste.
5. Zusammensetzen: 280 Tracks spielbar, 5 Akt-Dateien linear, 1 M4B mit Kapitelmarken und Titelbild (`bilder/titel/titel-roman.webp`) als Cover in den Metadaten. MP3-Metadaten: Titel, Akt, Abschnitt, Autor unclesrouge, Album „Der warme Container“.
6. Prüfung: Stichproben je Akt anhören (Anfang, Dialogszene, Shasvastii-Szene, Würfelstelle, Entscheidungen), Aussprache-Liste gegenprüfen, Dateizahl 280/280 und 5/5, keine Produktionsreste in den Metadaten.
7. Programme ins Repository wie bei den Büchern, Build lokal bei unclesrouge (siehe „Lokaler Build“). Audiodateien entstehen bei ihm und kommen nicht ins Git; Veröffentlichung nur auf sein Wort, dann als Release-Anhang oder auf der HTML-Seite.

## Wo das Hörbuch liegt

- HTML-Seite (GitHub Pages): Play-Knopf je Abschnitt und „Akt anhören“ je Kapitel. Das ist der bequemste Weg am Handy und braucht keine App.
- Download: ZIP je Akt (spielbare Tracks) und M4B/MP3 der linearen Fassung, gratis wie alles andere.
- Größe beachten: 280 Tracks sind etwa 230 MB. Das ist für GitHub Pages viel, aber machbar; die lineare Fassung allein wäre etwa 100 MB. Upload in Bündeln wie bei den Bildern, oder Audiodateien als Release-Anhänge und die HTML-Seite verlinkt dorthin. Entscheidung erst nach der Formwahl.
- Kein Verkauf, keine Podcast-Plattform, keine Veröffentlichung über die freigegebene HTML-Seite hinaus ohne neue Entscheidung. Ein öffentlicher Podcast-Feed wäre eine eigene Entscheidung (H-06).

## Reihenfolge und Aufwand

1. Entscheidung Form A, B oder C (H-01).
2. Bau-Skript und `build-hoerbuch.bat` ins Repository, unclesrouge erzeugt lokal die Stimmproben (Edge- und Piper-Kandidaten) und wählt Engine/Stimme (H-02/H-07).
3. Probeproduktion Akt 1 Anfang: Abschnitte 1–7 als Tracks plus lineares Stück, unclesrouge hört und gibt frei oder korrigiert Aussprache/Tempo.
4. Erst dann alle 280 Abschnitte produzieren, aktweise abliefern: Akt 1 zuerst hörbar, nicht erst nach 8 Stunden alles auf einmal.
5. HTML-Einbindung und Download danach.

Ehrliche Grenzen: Synthese-Stimme ist kein Schauspieler; Betonung in Dialogen, Ironie und Trauer wird flacher sein als bei einem professionellen Hörbuch. Namen können trotz Aussprache-Liste vereinzelt falsch klingen. 8 Stunden Audio sind nicht Satz für Satz gegengehört, nur Stichproben plus Dauerprüfung je Abschnitt.

## Offene Fragen

- H-01 Form: ENTSCHIEDEN 2026-12-28: C Hybrid, spielbar und linear (unclesrouge).
- H-02 Stimme: Richtung entschieden 2026-12-28: unclesrouge wählte von den Claude-Proben Probe 3, Frau Deutschland warm. Für den lokalen Build heißt das: weibliche deutsche Stimme, erster Kandidat Edge `de-DE-KatjaNeural`, Offline-Kandidaten Piper kerstin/ramona; Ingrid (AT) als Vergleich in den Proben. Endgültige Stimme erst nach lokalen Proben.
- H-03 Hauptweg: Default-Regel (erste Entscheidung, automatisch 100 Abschnitte bis 280) ist der Haupttrack. Offen nur: Ist der Ausgang/Zustand dieses Default-Wegs der gewünschte für Folgebände, oder einzelne Defaults umhängen? Muse prüft und meldet den Ausgang.
- H-04 Tempo: normales Hörbuchtempo oder etwas langsamer für Entscheidungen? Empfehlung normal, Entscheidungen im Outro langsamer.
- H-05 Musik/Geräusche: keine (Empfehlung, reine Lesung), oder kurze Klangsignale an Kapitelanfängen? Keine fremde Musik ohne Rechteklärung.
- H-06 Veröffentlichung: nur HTML-Seite/Download wie die Bücher, oder zusätzlich öffentlicher Podcast-Feed? Empfehlung erst HTML, Feed später eigene Entscheidung.
- H-07 Engine: edge-tts (beste Stimme, aber Cloud und Rechte-Grauzone für Veröffentlichung) oder piper-tts (echt offline, schwächerer Klang, keine österreichische Stimme)? Empfehlung: beide ins Skript, Entscheidung nach lokalen Proben. Möglich auch: privat Edge, für die Öffentlichkeit Piper.
- H-08 Hardware: Hat unclesrouges Rechner eine starke Grafikkarte, falls Coqui/XTTS als dritte Engine geprüft werden soll? Empfehlung: nur prüfen, wenn Edge und Piper beide nicht gefallen.

## Aufgabenliste SF-K14

- SF-K14a Konzept Hörbuch (dieses Dokument), Fragen H-01 bis H-06 klären. Status: Konzept erstellt 2026-12-28, H-01=C entschieden, H-02 bis H-06 offen.
- SF-K14b Lokaler Build: Bau-Skript, `build-hoerbuch.bat`, Aussprache-Liste, Hauptweg-Datei ins Repository; unclesrouge erzeugt Proben lokal (Edge Ingrid/Jonas/Katja/Conrad, Piper thorsten/kerstin) und wählt Engine/Stimme. Status: Konzept ergänzt 2026-12-28, Skript noch nicht erstellt, drei Claude-Proben nur Referenz.
- SF-K14c Bau-Skript fertigstellen: Abschnitte zerlegen, Sprechform, Synthese (edge/piper), Cache/Wiederaufnahme, Prüfung, Zusammensetzen, Anleitung. Erst nach H-07, Produktion läuft bei unclesrouge.
- SF-K14d Produktion Phase 1 bei unclesrouge: nur 100 Default-Abschnitte des Haupttracks (je Akt 20), „Auto weiter“/linear vollständig, Prüfung durch unclesrouge.
- SF-K14e Produktion Phase 2 bei unclesrouge: übrige 180 Abschnitte, spielbare Fassung 280/280 vollständig, danach HTML-Einbindung/Download nur auf sein Wort.


## Git und lokale Build-/Release-Dateien (unclesrouge 2026-12-28)

- Alles einzeln ins Git-Repository `firulais/scifi-book`, keine ZIP im Repository: Manuskript `band1/manuskript/akt1..5.md`, Missionsbuch, `tools/hoerbuch/` mit Bau-Programm, Spieler-Vorlage, Einstellungen, Aussprache-Liste, Figuren-Daten, Konzept, Anleitung, `docs/hoerbuch.html` als Spieler-Seite.
- unclesrouge klont das Repository lokal und baut dort: `build.bat` im Wurzelverzeichnis ist der Einstieg (Menü oder Argument: `build.bat check|probe|phase1|phase2|alles|assemble|player`), `build-hoerbuch.bat` bleibt als Alias, `start-player.bat` startet den Spieler lokal.
- `release.bat` im Wurzelverzeichnis erstellt lokal ein Release-Paket unter `release/` als ZIP mit Spieler-Seite, HTML-Seiten, Audiodateien falls vorhanden, linearen Akt-Dateien/M4B falls vorhanden, Anleitung und SHA-256-Prüfsummen. Kein Upload, keine Veröffentlichung durch die Datei; ein GitHub-Release macht unclesrouge selbst, wenn er will.
- Nicht ins Git: Audiodateien, Cache, Piper-Modelle, `.venv-hoerbuch`, Release-ZIPs (`.gitignore`).
- Quellen aus dem Netz und Infinity-Regelwerke bleiben lokal ausserhalb des Repositorys und werden nicht mitcommittet.


## Titel Band 1: OPEN OR BURN (unclesrouge 2026-12-28)

- unclesrouge fand „Der warme Container“ als Romantitel zu schwach und wählte nach Dire-Foes-Vorbildern (Flee or Die, Blindspot, Datacash) den Codenamen-Titel **Open or Burn**.
- Gilt für Roman, Missionsbuch, Charakterbuch, Hörbuch, HTML-Seite und PDFs (Dateinamen `Open-or-Burn-*.pdf`).
- Akt 1 und Mission 1 behalten den Titel „Der warme Container“, ebenso der Figuren-Abschnitt „Der warme Container:“ im Charakterbuch, weil dort der Container selbst das Thema ist.

## Hintergrundmusik je Akt über Spotify (Konzept, unclesrouge 2026-12-28)

Idee: Je Akt eine passende Hintergrundmusik aus Spotify einbinden, im Hörbuch-Spieler und/oder auf der Roman-Seite am Aktanfang.

### Wie es technisch geht

- Offizieller Spotify-Embed: ein `iframe` auf `open.spotify.com/embed/playlist/<id>` oder `.../track/<id>`, kein API-Schlüssel, kein Download, Musik bleibt bei Spotify (Rechte bleiben dort, für unsere gratis Fan-Seite der saubere Weg).
- Besucher ohne Spotify-Login hören nur etwa 30 Sekunden Vorschau je Song; eingeloggt/Premium läuft der Song ganz. Das entscheidet Spotify, nicht unsere Seite.
- Kein Autoplay: Der Besucher muss selbst auf Play drücken (Browser-Regel). Musik startet also nie von allein und nie synchron zum Hörbuch.
- Keine Lautstärke-Steuerung oder Ducking aus unserer Seite: Spotify-Player und Hörbuch laufen nebeneinander, der Hörer stellt die Lautstärke in Spotify selbst leise. Zwei Player gleichzeitig sind ehrlich nur „Musik dazu anmachen“, kein gemischter Soundtrack.
- Playlist muss öffentlich sein, sonst kein Embed. Änderungen an der Playlist erscheinen automatisch auf der Seite.

### Platzierung

- Hörbuch-Spieler: aufklappbares Feld „Musik zu Akt X“ unter dem Spieler, Inhalt wechselt mit dem Akt wie Text und Figuren. Kompakter Player (152 px Höhe).
- Roman-Seite: am Anfang jedes aufgeklappten Akts derselbe Embed, damit man beim Lesen Musik anmachen kann.
- Startseite: keine Musik, nur Verweis.

### Stimmung je Akt (Auswahlkriterien)

Instrumental oder fast ohne Gesang, keine plötzlichen Lautstärke-Sprünge, eher Ambient/Electronic/Score als Pop, loopbar über die Aktdauer (Hörbuch je Akt etwa 30 Minuten, Playlist also mindestens 30–45 Minuten).

- Akt 1 Der warme Container: warmer Regen, Hafen, Ankunft. Ruhige elektronische Ambient-Flächen, tropisch, Melancholie.
- Akt 2 Die Klinik ohne Namen: steril, Herzmonitor, kaltes Licht. Minimal, Puls, helle Töne, Unruhe unter der Oberfläche.
- Akt 3 Wegwerfagenten: Verfolgung, Verrat, Tempo. Treibender Rhythmus, dunkler Synth, Spannung.
- Akt 4 Samen: fremd, organisch, Shasvastii-Sicht. Dunkle Drones, fremde Klangfarben, langsam.
- Akt 5 Was rettet und tötet: Entscheidung, Preis, Feuer. Score mit Steigerung, dann stiller Ausklang.

### Wege zur Auswahl

- A: unclesrouge stellt fünf öffentliche Playlists in seinem Spotify zusammen und gibt die Links; Muse baut die Embeds ein. Seine Musik, sein Geschmack.
- B: Muse schlägt je Akt eine Titelliste vor (Künstler/Titel, auf Spotify verfügbar), unclesrouge legt die Playlists an oder korrigiert die Auswahl.
- C: Statt Spotify eigene generierte Ambient-Loops je Akt als Audiodateien im Spieler, mit Auto-Start-Knopf, Lautstärke und Ducking unter der Stimme. Rechtefrei, funktioniert für jeden Besucher gleich, aber keine echten Songs.

### Offene Fragen

- M-01 entschieden 2026-12-28: Hörbuch Weg C (eigene Ambient-Loops), Roman Weg A (unclesrouges Spotify-Playlists). Recherche und Playlists-Bauplan in MUSIK-KONZEPT.md.
- M-02 entschieden: Ambient im Hörbuch-Spieler, Spotify-Embeds auf der Roman-Seite je Akt.
- M-03: 30-Sekunden-Vorschau für Besucher ohne Spotify akzeptabel, oder ist das ein K.-o. für Spotify?

## Hörbuch-Bereich im Web: Gestaltung (Konzept, unclesrouge 2026-12-28)

Nur Konzept, noch keine Umsetzung. Anlass: Die Hörbuch-Dateien erscheinen nach dem `build_all.bat`-Push im Repository, aber im Web gibt es noch keinen eigenen Hörbuch-Bereich, der sie als Ganzes zeigt.

### Grundsatz für Leser
Lesertexte, kein internes Konzept. Der Leser will wissen: Welche Geschichte kann ich hören, wer spricht, wie lange dauert sie, ist sie fertig, wo tippe ich drauf. Keine Begriffe wie Phase 1/2, Haupttrack-Produktion, Piper, Cache oder build_all auf der Seite.

### Eigene Übersichtsseite `hoerbuch-uebersicht.html`
- Titel: „Hörbücher“. Ein Satz: „Vier Geschichten, vier Stimmen. Lass sie einfach laufen oder entscheide selbst, wie es weitergeht.“
- Vier Karten, je Band/Track eine, in Reihenfolge Band 1 PanO, Band 1 Shasvastii, Band 2, Band 3:
  - Band 1 · Open or Burn · PanO Track — Stimme Thorsten — ca. 2,5 Std. Hauptgeschichte, alle Wege hörbar — Stand: fertig / wird gerade vertont — Knopf „Online hören“ → `hoerbuch.html`
  - Band 1 · Open or Burn · Shasvastii-Track — Stimme Kerstin — ca. 2,5 Std. — Stand wie oben — „Online hören“ → `hoerbuch-shasvastii.html`
  - Band 2 · Paper Flag — Stimme Ramona — ca. 2,6 Std. — Stand — „Online hören“ → `hoerbuch2.html`
  - Band 3 · Two Lieutenants — Stimme Karlsson — ca. 2,7 Std. — Stand — „Online hören“ → `hoerbuch3.html`
- Jede Karte: Titelbild des Bands, ein Satz Geschichte für Leser, Stimme, Dauer, Stand, ein Knopf. Keine weiteren Knöpfe, keine Download-Liste einzelner MP3s.
- Stand ehrlich und einfach: „Fertig zum Hören“ oder „Wird gerade vertont“. Kein Prozentbalken, keine Abschnittszahlen auf der Karte.

### Startseite
- Die vier Hörbuch-Karten in den Band-Blöcken bleiben, bekommen aber Stimme, Dauer und Stand dazu, z. B. „Stimme: Thorsten · ca. 2,5 Std. · Fertig zum Hören“.
- Zusätzlich im Reihenweit-Block eine Karte „Hörbücher“ mit Link auf die Übersicht, wie Charaktere und Zeitlinie. Ein Satz: „Vier Geschichten, vier Stimmen — einfach laufen lassen oder selbst entscheiden.“

### Navigation
- Statt vier einzelner Punkte „1 Hörbuch / 2 Hörbuch / 3 Hörbuch / Shas Hörbuch“ nur noch ein Punkt „Hörbücher“ auf die Übersicht. Navigation wird kürzer und bleibt am Handy lesbar.
- In jedem Spieler oben kleine Band-Auswahl: 1 PanO · 1 Shasvastii · 2 · 3, aktiver farbig, damit man ohne Umweg wechseln kann.

### Spieler je Band
- Bleibt wie gebaut: ein Spieler je Band/Track, Auto weiter, Entscheidungen, Text mitlesen, Figuren, Auswirkungen, Musik.
- Kopf des Spielers zeigt Band, Track, Stimme und Dauer, z. B. „Band 2 · Paper Flag — Stimme Ramona“.
- Fehlt Audio noch (vor dem Push), sagt der Spieler ehrlich „Dieses Hörbuch wird gerade vertont“ statt leerer Fehler.

### Dateien erscheinen automatisch
- Nach `build_all.bat` und Push liegen Audios unter `docs/assets/audio/` (Band 1), `band2/`, `band3/`, `shasvastii/` und die Spieler verweisen darauf. Kein Handgriff an der Seite nötig: Karte und Spieler funktionieren, sobald die Dateien da sind.
- Stand auf Karten/Übersicht wird beim Bau aus den vorhandenen Audios abgeleitet (alle Abschnitte da = „Fertig zum Hören“, sonst „Wird gerade vertont“), nicht von Hand gepflegt. So stimmt er nach jedem Push von selbst.
- Folgebände: neue Karte in Übersicht und Band-Block, eigene Stimme, gleiches Muster.

### Offene Fragen
- HB-W01: Übersicht als eigene Seite wie oben, oder nur Karten auf der Startseite? Empfehlung: eigene Seite, Navigation kürzer.
- HB-W02: Dauer als „ca. 2,5 Std.“ Hauptgeschichte, oder zusätzlich „alle Wege ca. 8 Std.“? Empfehlung: nur Hauptgeschichte, Rest überfordert.
- HB-W03: Stand automatisch aus Audios ableiten wie oben? Empfehlung: ja.

## Regel: große Dateien (RG-06, 30.12.2026)

In Bündeln je Track oder Ordner pushen, unter 2 GB je Push, keine Datei über 100 MB. Vor dem Commit `git status` zählen. Kein Force-Push, kein Umschreiben der Geschichte.
