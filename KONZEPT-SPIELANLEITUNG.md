# Konzept Spielanleitung (unclesrouge 2026-12-28)

Allgemeine Spielanleitung für alle Bände, verbindlich für Folgebände. Sie steht am Anfang jedes Missionsbuchs und als aufklappbares Feld „So wird gespielt“ oben auf jeder Missions-HTML-Seite vor Mission 1. Keine Doppelung: Sie ersetzt/integriert das frühere „So benutzt du dieses Buch“.

## So wird eine Mission gespielt

1. **Lesen.** Lest den Roman-Akt oder nur Briefing und zweite Sicht der Mission. Die zweite Sicht ist kein Schmuck: Sie sagt euch, was die andere Seite fürchtet und was sie zu verlieren hat.
2. **Listen wählen.** 150 Punkte für die Geschichte, 300 für das volle Spiel. Die benannten Figuren sind die Menschen aus dem Roman und bekommen ihre Rollen in euren Listen; alles andere ist Verstärkung und Statisten für den Tisch, austauschbar durch eigene Modelle. Dieses Buch kopiert keine Profile und keine Regeltexte.
3. **Aufstellen.** Stellt nach der Karte der Mission auf und platziert Zivilisten und Auto-Player dort, wo die Mission sie vorsieht. Sie sind Menschen mit Namen, keine Dekoration.
4. **Spielen.** Drei Runden, wenn nichts anderes steht. Ziele statt Vernichtung: Zielpunkte entscheiden, nicht Abschüsse. Spezialisten bedienen Konsolen, Tresore und Datenkerne; Zivilisten werden per CivEvac herausgebracht, Verletzte und medizinische Behälter per CASEVAC in Sicherheit gebracht.
5. **Classified.** Jede Seite zieht vor der Mission geheim ein Classified Objective. Es zählt einen Zielpunkt, wird erst am Ende aufgedeckt und zählt in der Kampagnenwertung mit.
6. **Auto-Player.** Die dritte Kraft handelt am Ende der ersten und zweiten Runde nach der Tabelle der Mission. Niemand steuert sie, alle müssen mit ihr rechnen.
7. **Ausgang eintragen.** Lest die Ausgangsstufen und tragt den Zustand ein: Alarmstufe, Ruf, Schulden, Beziehungen, psychische Belastung, Andenken und Gedenkliste. Ausgang und Zustand gehen in die nächste Mission, den nächsten Akt und den Folgeband. Kein Tod ohne Namen, kein Sieg ohne Rechnung.

## Regeln dahinter
- Roman zuerst, Mission als Challenge darin; ohne Roman spielbar, mit Roman tiefer.
- 150 Punkte = Geschichte (Kern benannte Figuren), 300 = volles Spiel; Verstärkung/Statisten austauschbar, im Roman als namenlose Gruppe anwesend.
- Ziele statt Vernichtung, Classified zählt mit, Auto-Player mit eigenem Ziel.
- Ausgang verändert Welt: Zustand, Schulden, Beziehungen, Gedenkliste in nächste Mission/Akt/Folgeband.
- Ehrlich: nicht playgetestet, Zielzahlen gesetzt nicht balanciert.

## Mission nach Aktende, Pseudo-Abschnitt im Roman (unclesrouge 2026-12-28)
- Die Mission eines Akts wird nach dem ganzen Akt gespielt, also nach Abschnitt 56/112/168/224/280, vor dem nächsten Akt. Grund: Der Roman erzählt erst, warum die Figuren fürchten und handeln; wer vorher spielt, kennt die Menschen noch nicht.
- Im Roman-HTML steht an jeder dieser Stellen ein Pseudo-Abschnitt: aufklappbares Feld "Mission X — <Titel> spielen" im Stil der Abschnitte, mit Ziel in einem Satz, Link-Knopf zur Mission auf der Missionsseite (Anker #mission-X), Hinweis 150 Punkte Geschichte / 300 Punkte volles Spiel, Ausgang und Zustand eintragen, danach mit nächstem Akt weiterlesen.
- Kein echter Abschnitt: keine Nummer im Graphen, keine Entscheidung, Abschnitte bleiben 280. Im Hörbuch entspricht dem das Missions-Zwischenkapitel nach jedem Akt.
- Für Folgebände von Anfang an einplanen, Bau-Programme erzeugen das Feld (pseudo_mission in tools/baue_html.py).

## Haupttrack im Roman markieren (unclesrouge 2026-12-28)
Die 100 Default-Abschnitte je Band (Default-Pfad, erste Entscheidung, wie im Hörbuch) werden in der Roman-HTML an der Abschnitts-Überschrift farbig mit „Haupttrack" markiert, wie im Hörbuch-Spieler. Ableitung aus den Manuskripten im Bau-Programm (`haupttrack()` in `tools/baue_html.py`), nicht von Hand gepflegt.

## Missions-Stimmungsbilder und Karten (unclesrouge 2026-12-28)
- Je Mission ein Stimmungsbild Hochformat wie im Roman, Figuren beider Teams, Schauplatz der Mission, kein Text/Logo.
- Je Mission Karte beschreiben und wie gewohnt als SVG erstellen: Spielfeld, Aufstellungszonen, Ziele, Auto-Player, Zivilisten, Gelände. Beschreibung im Missionsbuch/HTML neben der Karte, damit Spieler sie mit eigenem Gelände nachbauen können.
- Gilt für Band 1-3 und Folgebände, beide Tracks teilen dieselbe Mission/Karte.
