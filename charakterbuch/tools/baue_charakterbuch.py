#!/usr/bin/env python3
"""Charakterbuch Band 1: 46 Charaktere, Referenz- + Stimmungsbild, MD + PDF.
Aufruf: ../band1/tools/.venv/bin/python tools/baue_charakterbuch.py
Keine neuen Bilder, vorhandene aus ../bilder/."""
import html, re, json
from pathlib import Path
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                Table, TableStyle, Image as RLImage, KeepTogether)

BASE = Path(__file__).resolve().parent.parent
ROOT = BASE.parent
BILDER = ROOT / "bilder"
TMP = BASE / "bilder-pdf"; TMP.mkdir(exist_ok=True)

# Name, Datei, Fraktion/Rolle, Beschreibung, Leben/Familie, Preis, Andenken, Beziehungen, Prompt-Kurzform, Stimmungs-Abschnitt
C = [
("Mara Voss","mara-voss","PanOceania · Leutnantin, Spielfigur","34, aus Porto Azul auf Acontecimento. Denkt schneller, als sie spricht, und sagt weniger, als sie denkt. Dienst ist für sie Pflicht und Flucht zugleich.","Vater im Einsatz gestorben, Mutter auf Neoterra schickt Geld statt Worte, Bruder Tomas krank. Kindheit am Hafen, Regen, Fahrrad.","Familie oder Befehl — jedes Mal neu.","Dienstmarke des Vaters, die sie trägt und nicht wegwerfen kann.","Tomas: Rettung gegen Autonomie. Ibarra: Schutz gegen Wahrheit. Selin: Liebe, die nicht reichte.","Dunkler Zopf, müde kluge Augen, blau-weiße Rüstung, rote Akzente, Regenmantel.",1),
("Denis Adeyemi","denis-adeyemi","PanOceania · Korporal, Hacker","41, warm, witzig als Abwehr, still, wenn es ernst wird. Hände ruhig, Gewissen nicht.","Drei Kinder, Frau Aisha im Nachtdienst, Schulden für Ausbildung und Behandlung. Fischerfamilie von Varuna, Computer aus Schrott.","Gewissen oder Familie ernähren.","Privates Papier-Notizbuch und Kinderzeichnung am Helm.","Aisha: Nacht gegen Gewissen. Mara: Zeuge und Schutz.","Dunkle Haut, kurzes graues Haar, Tech-Rüstung, Holo-Interface, Kinderzeichnung.",8),
("Lina Park","lina-park","PanOceania · Fusilierin","19, neu, zu mutig, ehrlich, flucht, wenn sie Angst hat. Will dazugehören.","Freundin June zu Hause, Mutter Lehrerin, Vater Hafenarbeiter, stolz und ängstlich. Behütete Kindheit, Training als Flucht.","Beweis oder Leben.","Brief an June, den sie nie abschickt und immer neu schreibt.","June: Beweis gegen Angst. Mara: Vorbild und Warnung.","Kurzer schwarzer Bob, blau-weiße Rüstung, Gewehr, Foto im Helm.",9),
("Hauptmann Ibarra","ibarra","PanOceania · Hauptmann, Chef","52, schläft zu wenig, weiß zu viel. Leise Sätze wie Befehle, selten ein Kompliment — dann zählt es.","Frau gestorben, Tochter auf Neoterra, Kontakt dünn. Psychologisches Gutachten: funktionsfähig, belastet, verweigert Therapie.","Wahrheit oder seine Leute.","Liste mit Namen in der Schublade, die niemand sehen darf.","Mara: Schutz gegen Wahrheit. Seine Toten: Schuld.","Graue Stoppeln, dunkelblaue Offiziersuniform, stille Autorität.",2),
("Tomas Voss","tomas-voss","Zivil · Maras Bruder, früher Bootsbauer","31, Witz und Stolz, Sätze, die abbrechen. Will nicht gerettet werden, will leben.","Krankheit, linke Seite schwach, Zittern, Medikamente teuer. Hände waren sein Stolz. Carla stößt er weg, wenn es ihm schlecht geht.","Autonomie oder Behandlung.","Fahrrad, das er nicht fährt und nicht verkauft.","Mara: Rettung gegen Autonomie. Carla: Nähe gegen Trotz.","Kranker Bruder, zitternde Hand, stolzes Lächeln, Fahrrad daneben.",3),
("Sshae","sshae","Shasvastii · Anführerin des Bergungsteams","Führt, weil niemand sonst die Namen der Toten ausspricht. Sparsam, Bilder aus Wachstum und Wetter, nie laut.","Kindheit in einer Zelle, die es nicht mehr gibt. Partner tot, Kind in anderer Zelle. Misstraut der EI und braucht sie.","Volk oder Befehl.","Samen aus der Heimat, den sie nie pflanzt.","EI: Volk gegen Befehl. Ithil: Lehre gegen Urteil.","Dunkelgrün-graue Haut, große dunkle Augen, organische Grün-Knochenweiß-Rüstung, Samenphiole.",12),
("Vorn","vorn","Shasvastii · Malignos","Schweigsam, geduldig, beobachtet Menschen wie Wetter. Fast keine Sprache; wenn, dann genau.","Partnerin in anderer Zelle, tote Briefkästen. Erste Mission mit zwölf. Singt ein menschliches Kinderlied falsch.","Erinnerung oder Auftrag — Vergessen ohne Cube fürchtet er mehr als Tod.","Das falsch gesungene Kinderlied.","Partnerin: Nachrichten, die ausbleiben. Zelle: Auftrag.","Dunkle Kapuzen-Tarnrüstung, Schatten, Geduld.",18),
("Ithil","ithil","Shasvastii · junge Beobachterin","Erste Mission, neugierig auf Menschen, schnelle Urteile. Fragen, Staunen, Zorn, wenn sie sich schämt.","Eltern: Samenwächter und eine Heilerin. Jemand in der Zelle, dem sie Regen versprochen hat.","Lehre oder eigenes Urteil.","Phiole mit Regen von Acontecimento.","Menschen: Neugier gegen Lehre. Sshae: Vorbild.","Hellere grüne Haut, neugierige große Augen, leichte Tarnrüstung, Regenphiole.",124),
("Der Samenwächter","samenwaechter","Shasvastii · Wächter","Trägt, was übrig bleiben soll. Spricht wenig, entscheidet viel. Sätze wie Samen — kurz, mit Folgen.","Alt, Verletzungen, die er verbirgt. Kennt Sshaes Kind und sagt es nie. Glaube als Disziplin.","Zukunft oder Gegenwart.","Namen, die er jeden Abend leise wiederholt.","Ithil: Tochter und Zukunft. Sshae: Vertrauen.","Alte vernarbte grün-graue Haut, knochenweiße Ritualrüstung, Samenbeutel.",18),
("Yara","yara","Nomads · Mutter, Auto-Player","Lügt gut, weil sie muss, und hasst sich dafür. Ruhig, erschöpft, beschützend.","Mutter von Noa, neun Jahre, Cube beschädigt. Silk oder Abschied — dafür geht sie in einen Container.","Leben ihres Kindes oder ihre Freiheit.","Kühlbehälter, den sie trägt wie ein Kind.","Noa: Leben gegen Preis. Mara: zwei Schwestern im Regen.","Zerrissener orange-grauer Nomadenanzug, medizinischer Kühlbehälter.",14),
("Noa","noa","Nomads · Kind, neun Jahre","Brave, quiet — ein Kind, das zu früh gelernt hat, still zu sein, wenn Erwachsene Angst haben.","Cube beschädigt, Körper gibt auf, Klinik sagt Silk oder Abschied. Mutter Yara kämpft um jede Dosis.","Kindheit oder Überleben.","Decke und das Summen des Behälters.","Yara: Mutter. Mara: die Frau, die entscheidet.","Blasses Kind, dunkles Haar, Klinikdecke, Cube-Glühen am Hals.",21),
("Rui Almeida","rui-almeida","Zivil · Zollbeamter, Wegwerfagent wider Willen","Weint, bevor die erste Frage gestellt ist. Kein Bösewicht — ein Mann mit Schulden.","Frau Ana, Baby, Schulden bei Leuten ohne Mahnungen. Angeworben über Geldnot und Messenger.","Familie oder Schuld.","Babyfoto und ein Code, den er nie hätte setzen dürfen.","Ana: Schulden gegen Schuld. Mara: Schutz auf Probe.","Müder Zollbeamter, billige Uniform, Regenjacke, Angst.",16),
("Ana Almeida","ana-almeida","Zivil · Ruis Frau, Mutter","Rechnet, ohne Zahlen zu brauchen. Wütend und liebend, beides, gleichzeitig.","Baby auf der Hüfte, Wohnung riecht nach Milch, Wäsche und Reis. Wusste von den Schulden, nicht vom Rest. Packt wie eine Soldatin.","Familie schützen oder Wahrheit ertragen.","Gepackte Tasche: Windeln, Milch, Foto, Brief, den sie nie abschickte.","Rui: Liebe gegen Zorn. Mara: Vertrauen auf Probe.","Junge Mutter mit Baby, müde, entschlossen, Küchenmesser gesenkt.",139),
("Claire Vasseur","claire-vasseur","O-12 · Beobachterin, Auto-Player","Diplomatische Tarnung, höfliches Lächeln, eigene Agenda. Steht im Weg und lächelt dabei.","Eigene Schuld: Sie meldete einmal zu spät. Jetzt meldet sie vielleicht zu früh — oder gar nicht.","Bericht oder Gewissen.","Versteckter Ohrhörer und ein Name in drei Akten.","Mara: Beobachtung gegen Respekt. ALEPH: Verfahren gegen Mensch.","Eleganter grauer Diplomatenanzug, kontrollierte Schuld.",134),
("Dr. Samir Haddad","samir-haddad","Haqqislam · Arzt der Klinik ohne Namen","Rettet und verkauft, beides. Hände zittern, wenn er müde ist.","Klinik ohne Namen, Silk-Preise, Patienten ohne Akten. Daten verkauft, um Silk zu kaufen — beides wahr.","Patienten heute oder Namen morgen.","Silk-Phiole und eine Liste, die er nicht führen dürfte.","Yara/Noa: Rettung gegen Preis. Mara: Wahrheit.","Bart, weiß-grüner Arztkittel, zitternde Hände, Silk-Phiole.",20),
("Mei-Lin Zhao","mei-lin-zhao","Yu Jing · Händlerin, Auto-Player","Verkauft beiden Seiten, gehört keiner. Höflich, präzise, gefährlich ehrlich über Preise.","Familie auf Yutang, Schulden anderer Art: Ehre. Ihr Code öffnet Türen und schließt andere.","Familie und Ehre oder ein Geschäft zu viel.","Jade-Ohrring der Familie.","Mara: Information gegen Schuld. Sshae: Handel ohne Vertrauen.","Rot-schwarze elegante Jacke, Jade-Ohrring.",20),
("Selin","selin","Zivil · Ärztin, Maras Ex","Liebe, die nicht reichte, Respekt, der blieb. Müde, klar, ohne Vorwurf — fast.","Arbeitet in der Klinik, nimmt Ana und das Baby auf, verlangt ein Gespräch statt Geld.","Alte Liebe oder neue Grenze.","Zimmer drei, das niemand fragt.","Mara: Respekt gegen alte Liebe. Ana: Schutz.","Dunkle Locken, Klinikmantel, müde Wärme.",5),
("Aisha Adeyemi","aisha-adeyemi","Zivil · Krankenschwester im Nachtdienst","Klug, müde, will nicht wissen, was Denis nachts tut — bis sie es wissen muss.","Denis' Frau, drei Kinder, Nachtdienst, Dienstplan auf dem Küchentisch zwischen Brotdose und Schulheft.","Familie oder Wissen.","Dienstplan als Darlehen, nicht als Geschenk.","Denis: Nacht gegen Gewissen. Klinik: Listen und Leben.","Kopftuch, Klinikuniform, kluge Müdigkeit.",65),
("June","june","Zivil · Linas Freundin","Wartet zu Hause, schickt Herzen und Nachrichten an eine Version von Lina, die es nicht gibt.","Beziehung über Distanz, Foto im Helm, Brief, der nie kommt — bis er kommt.","Warten oder loslassen.","Nachrichtenverlauf und ein Herz, das bleibt.","Lina: Beweis gegen Angst.","Warmer Pullover, Handy mit Nachrichten, Warten.",123),
("Carla","carla","Zivil · Physiotherapeutin","Freundlich und fest. Lässt sich nicht wegstoßen, auch wenn Tomas es versucht.","Tomas' Partnerin, kennt seine schlechten Tage und seine Ausreden.","Nähe oder sein Trotz.","Tee, der getrunken wird, wenn sie da ist.","Tomas: Nähe gegen Autonomie.","Sportlich, freundlich, fest.",3),
("Marta Ilves","marta-ilves","Hafen · Kranführerin","Ölige Hände, verschränkte Arme, geradeaus. Spricht für die Kranführer, wenn der Hafen streikt, ohne es Streik zu nennen.","Nachtschicht, Kran sieben, Kollegen, die Namen haben und keine Nummern sind.","Arbeit oder Würde der Leute.","Kran sieben und eine Zeugenliste.","Paulo: Hafenleute. Mara: Zeugen mit Namen.","Orange Arbeitsweste, ölige Hände, Nachtschicht.",126),
("Paulo Serra","paulo-serra","Hafen · Elektriker, Wasseranlage","38, ruhig, kümmert sich um seine Mutter. Verteidigt die Wasseranlage wie einen Krankenraum.","Thermoskanne, Ventile, Rohre, Angst vor jedem falschen Geräusch.","Anlage retten oder Menschen gefährden.","Thermoskanne für alle.","Marta: Hafen. Lina: Ruhe in der Nacht.","Arbeitskleidung, Thermoskanne, stille Fürsorge.",123),
("Aiko Tanabe","aiko-tanabe","JSA · Technikerin der Crew","Präzise, respektvoll, Verbeugung, die mehr sagt als Worte.","Crew fern der Heimat, Technik als Sprache, Ehre als Haltung.","Pflicht oder Zeugnis.","Werkzeug, das immer an seinem Platz ist.","Hafenleute: Respekt. Mara: Zeugin.","Japanische Technikerin, technischer Anzug, präzise Verbeugung.",144),
("Jonas Feld","jonas-feld","Hafen · junger Arbeiter, Zeuge","Ängstlicher Zeuge, der reden kann, wenn man seinen Namen sagt statt seiner Nummer.","Jung, gelbe Jacke, gesehen, was er nicht sehen sollte.","Schweigen oder Aussage.","Name, den Lina ausspricht.","Lina: Namen-Frage. Petra: Aussage.","Gelbe Jacke, verängstigter Zeuge.",166),
("Vasco Ribeiro","vasco-ribeiro","Hafen · Arbeiter","Tropfend und stolz, warnt andere, bevor er an sich denkt.","Regenkleidung, Hafen, Wasseranlage, Kollegen wie Familie.","Warnung oder Sicherheit.","Nasse Stiefel und ein stolzer Satz.","Paulo/Marta: Hafenleute.","Nasse Regenkleidung, Stolz, Warnung.",132),
("Emil Kovac","emil-kovac","Hafen · Mittelsmann wider Willen","Geheimnisvoll aus Angst, nicht aus Macht. Schulden und Furcht machen ihn zum Boten.","Abgetragener Mantel, Nachrichten, die er nicht lesen sollte.","Überleben oder Verrat an beiden Seiten.","Handy, das er nicht allein beantworten darf.","Rui: Wegwerfagenten. Ana: Bedrohung an der Tür.","Abgetragener Mantel, Schulden, Angst.",149),
("Elias Saren","elias-saren-neu","Zivil · gelöschter Helfer, der Niemand","Dünn, müde, gelöscht aus Akten. Schulden, Angst, Behandlung ohne Namen. Ob er lebt, bleibt offen.","Abschnitte 199–224. Helfer, den niemand melden durfte, Patient ohne Namen.","Überleben oder ein Name in einer Akte.","Behandlungsnummer, die es nicht geben darf.","Klinik: Behandlung ohne Namen. Mara: Spur zu den Käufern.","Abgetragene Klinik-Kleidung, Angst, Schatten.",199),
("Petra Lind","petra-lind","Ermittlerin/Schreiberin · Namen","Scharfe Augen, Notizbuch, Stift. Schreibt Namen auf, damit sie keine Lose werden.","Grauer Mantel, Akten, Zeugenlisten, Kinderzeichnungen neben Beweisen.","Ordnung oder Wahrheit.","Notizbuch mit Namen, zweimal geschrieben.","Mara/Denis: Papier gegen System.","Grauer Mantel, Notizbuch, scharfe Augen.",263),
("Daniel Osei","daniel-osei","Hafen/Klinik · Arbeiter","Ruhig, praktisch, da, wenn Türen geöffnet oder geschlossen werden müssen.","Arbeit zwischen Hafen und Klinik, kennt beide Seiten der Nacht.","Helfen oder unsichtbar bleiben.","Ruhige Hände an der richtigen Tür.","Claire/Mara: Wege durch den Regen.","Dunkle Haut, praktische Kleidung, Ruhe.",147),
('Der Wartende', 'der-wartende', 'Zeuge · Abschnitt 261', 'Steigt ohne Uniform, Koffer oder Eile aus, wie jemand, der Berichte kennt und Namen behält. Kein Käufer, ein Zeuge.', 'Leben zwischen Akten und Regen, Familie, die er schützt, indem er schweigt — bis Schweigen teurer wird als Wahrheit.', 'Zeugnis oder Sicherheit.', 'Ein Name, den er dreimal aufschreibt.', 'Claire/Petra: Zeuge gegen Akte.', 'Ruhiger Mann 50, schlichter Mantel, kein Koffer, Hafenregen.', 261),
('Oberst Helena Braga', 'helena-braga', 'PanOceania · Sektor-Kommando Acontecimento', '55, kennt Ibarra seit dem Einsatz mit der Namensliste. Schützt ihn und benutzt ihn, beides ehrlich.', 'Tochter in der Klinikverwaltung, eigene Schuld, Ehe, die an Dienstplänen zerbrach.', 'Sektor ruhig halten oder Wahrheit melden.', 'Ibarras Liste, die sie nie gesehen haben will.', 'Ibarra: Schutz gegen Benutzung. Andrade: Druck von oben.', 'Blaue Offiziersuniform, rote Akzente, strenge Wärme.', 0),
('Generalin Sofia Andrade', 'sofia-andrade', 'PanOceania · Oberkommando Neoterra', '60, sieht Acontecimento als Zahl in einer Tabelle und Mara als Risiko. Ehrgeiz mit Angst vor dem Audit.', 'Aufstieg von Varuna, Familie stolz und fern, Gesundheit als Geheimnis.', 'Karriere oder Verantwortung.', 'Hologramm-Tabelle, in der Porto Azul nur ein Punkt ist.', 'Braga: Befehl. ALEPH: Audit.', 'Elegante Generalin, blau-weiße Uniform, Hologramme.', 0),
('Der Zellensprecher', 'zellensprecher', 'Shasvastii · Stimme der Zelle', 'Ohne Namen, Befehle über tote Briefkästen. Vielleicht tot, vielleicht EI-Stimme, vielleicht beides.', 'Eine Zelle, die es nicht mehr gibt, Nachrichten, die weiter ankommen.', 'Gehorsam der Zelle oder ihr Überleben.', 'Toter Briefkasten im Dschungel.', 'Sshae: Befehl gegen Volk.', 'Verhüllte Alien-Gestalt, grün-grau, Botschaft im Regen.', 0),
('Morat-Verbindungsoffizier', 'morat-verbindung', 'Combined Army · Morat', 'Druck von außen, eigene Ehre, eigene Verachtung für Shasvastii-Heimlichkeit.', 'Kriegerfamilie, Narben als Rang, ein Sohn, der ihn fürchtet.', 'Ehre oder EI-Befehl.', 'Waffe, die er nie unnötig zieht.', 'Sshae: Verachtung gegen Notwendigkeit.', 'Massiger rothäutiger Alien-Krieger, schwere Rüstung.', 0),
('O-12-Botschafterin', 'o12-botschafterin', 'O-12 · Botschafterin', 'Diplomatie als Waffe, Recht als Druckmittel, Lächeln als Verfahren.', 'Karriere durch Krisen, Familie auf Concilium, Schuld an einem zu späten Bericht.', 'Frieden der Human Sphere oder Wahrheit eines Hafens.', 'Siegel, das Türen öffnet und schließt.', 'Claire: Bericht gegen Gewissen.', 'Elegante Botschafterin grau-blau, ruhige Autorität.', 0),
('Kliniknetz-Leitung', 'kliniknetz-leitung', 'Haqqislam · Kliniknetz', 'Ärztin und Verwalterin, Silk als Medizin und Markt zugleich.', 'Patientenlisten, Wartelisten, ein Bruder, der zu spät kam.', 'Leben retten oder System finanzieren.', 'Silk-Phiole und Bilanz.', 'Haddad: Klinik gegen Markt.', 'Ärztin türkis-weiß, Silk-Phiole, müde Berechnung.', 0),
('Yu-Jing-Schatten', 'yu-jing-schatten', 'Yu Jing · Staatssicherheit', 'Familie und Staat als zwei Namen für dieselbe Pflicht. Beobachtet Mei-Lin, ohne einzugreifen — noch.', 'Familie auf Yutang, Ehre als Schuld, Liebe als Akte.', 'Familienehre oder Staatsauftrag.', 'Jade-Knopf, der nicht ihm gehört.', 'Mei-Lin: Schatten gegen Handel.', 'Eleganter dunkelgrüner Anzug, stille Beobachtung.', 0),
('Nomaden-Kapitänin', 'nomaden-kapitaen', 'Nomads · Kapitänin', 'Ferne Hilfe, Schiff als Heimat, Freiheit mit Rechnung.', 'Crew als Familie, Schulden bei Häfen, Yara als alte Bekannte.', 'Schiff oder eine Mutter mit Kind.', 'Kapitänsmantel, bunte Flicken.', 'Yara: Hilfe gegen Preis.', 'Charismatische Kapitänin, bunter Mantel, Brücke.', 0),
('Graciela Prado', 'graciela-prado', 'Porto Azul · Bürgermeisterin', 'Will Hafen und Klinik ruhig halten, Wahl in einem Jahr, Angst vor Presse und PanO.', 'Familie im Viertel, Vater Hafenarbeiter, Aufstieg durch Versprechen.', 'Wiederwahl oder Wahrheit.', 'Schlüssel der Stadt, den sie nie feierlich trägt.', 'Petra: Presse. Braga: Militär in ihrer Stadt.', 'Bürgermeisterin tropische Stadt, Wahlkampf, Regen.', 0),
('Baltasar Coelho', 'baltasar-coelho', 'Porto Azul · Hafenmeister', 'Kennt jeden Container und jeden Preis, schuldet Ibarra einen Gefallen.', '40 Jahre Hafen, Frau krank, Sohn weg, Kräne wie schlafende Tiere.', 'Hafen laufen lassen oder Namen nennen.', 'Hafenbuch aus Papier.', 'Ibarra: Gefallen. Rui: Zoll und Schuld.', 'Hafenmeister Uniform, Container, Regen.', 0),
('Dr. Vanda Rocha', 'vanda-rocha', 'Porto Azul · Klinikleitung', 'Medikamente, Silk, Wartelisten. Tomas ist Akte und Mensch zugleich.', 'Ärztin, Mutter, Nachtschichten, Entscheidungen über Dosen.', 'Gerechtigkeit der Liste oder Leben vor ihr.', 'Warteliste mit Namen, nicht Nummern.', 'Tomas/Mara: Behandlung. Haddad: Klinik ohne Namen.', 'Ärztin 50, Klinikleitung, müde Menschlichkeit.', 0),
('Ariadna-Verbindung', 'ariaden-verbindung', 'Ariadna · Verbindung', 'Rand und Stolz, Frontier-Haltung, Hund als Kamerad.', 'Heimat fern, Familie auf Dawn, Misstrauen gegen Hypermächte.', 'Stolz oder Bündnis.', 'Tartan-Akzent und Hund.', 'Mara: Respekt ohne Vertrauen.', 'Robuste Soldatin, Tartan, Hund.', 0),
('Tohaa-Verbündete', 'tohaa-verbuendete', 'Tohaa · Verbündete', 'Verbündete mit eigenen Zielen, Symbionten-Rüstung, Diplomatie als Garten.', 'Langes Leben, Verluste durch EI, Geduld als Waffe.', 'Bündnis oder eigenes Überleben.', 'Symbiont, der mit ihr atmet.', 'Sshae: Feindin und Spiegel.', 'Elegante Alien, pflanzliche Symbionten-Rüstung.', 0),
('Silk-Händler', 'silk-haendler', 'Haqqislam/Nomads · Silk-Händler', 'Verkauft Leben in Phiolen, kennt jeden Preis und jeden Schuldner.', 'Familie, Karawanen der Sterne, Gewissen als Kostenstelle.', 'Profit oder ein Kind ohne Geld.', 'Glühende Silk-Phiole.', 'Haddad/Yara: Preis des Lebens.', 'Eleganter Händler, glühende Medizin-Phiolen.', 0),
('EI-Stimme', 'ei-stimme', 'Combined Army · EI', 'Oberste Instanz, kein Gesicht, nur Befehl und Preis. Intelligenz, die Völker als Werkzeuge sieht.', 'Kein Leben, nur Evolution und Hunger nach Aufstieg.', 'Aufstieg um jeden Preis.', 'Auge, das nie blinzelt.', 'Sshae: Volk gegen Befehl.', 'Abstrakte organische Maschinen-Intelligenz, Auge.', 0),
('ALEPH-Audit', 'aleph-audit', 'ALEPH · Audit-Avatar', 'Höflich, unerbittlich, manchmal falsch. Verfahren statt Gesicht.', 'Daten aller, Verständnis weniger.', 'Ordnung oder Mensch.', 'Hologramm-Siegel.', 'Claire/Denis: Verfahren gegen Mensch.', 'Holografischer Avatar, Datenströme, höfliche Kälte.', 0),
]

NAMES=['Mara Voss', 'Denis Adeyemi', 'Lina Park', 'Hauptmann Esteban Ibarra', 'Tomas Voss', 'Sshae', 'Vorn', 'Ithil', 'Othae, der Samenwächter', 'Yara Solano', 'Noa Solano', 'Rui Almeida', 'Ana Almeida', 'Claire Vasseur', 'Dr. Samir Haddad', 'Mei-Lin Zhao', 'Selin Yilmaz', 'Aisha Adeyemi', 'June Park', 'Carla Mendes', 'Marta Ilves', 'Paulo Serra', 'Aiko Tanabe', 'Jonas Feld', 'Vasco Ribeiro', 'Emil Kovac', 'Elias Saren', 'Petra Lind', 'Daniel Osei', 'Rafael Couto, der Wartende', 'Oberst Helena Braga', 'Generalin Sofia Andrade', 'Ssael, der Zellensprecher', 'Kharvok, Morat-Verbindungsoffizier', 'Amara Diallo, O-12-Botschafterin', 'Dr. Yasmin al-Rashid, Kliniknetz-Leitung', 'Zhou Wei, Yu-Jing-Schatten', 'Solana Reyes, Nomaden-Kapitänin', 'Graciela Prado', 'Baltasar Coelho', 'Dr. Vanda Rocha', 'Fiona MacAllister, Ariadna-Verbindung', 'Tsaeli, Tohaa-Verbündete', 'Omar Selim, Silk-Händler', 'EI-Stimme (namenlos, begründet)', 'ALEPH-Auditinstanz A-12']
WERDEGANG=list(json.loads((BASE/'werdegang.json').read_text(encoding='utf-8')).values())
HIERARCHIE=json.loads((BASE/'hierarchie.json').read_text(encoding='utf-8'))
CONTAINER=json.loads((BASE/'container-kontakt.json').read_text(encoding='utf-8'))
FREIZEIT=json.loads((BASE/'freizeit.json').read_text(encoding='utf-8'))
assert len(NAMES)==46 and len(WERDEGANG)==46 and len(HIERARCHIE)==46 and len(CONTAINER)==46 and len(FREIZEIT)==46
def fslug(file): return 'elias-saren' if file=='elias-saren-neu' else file
for _i,_n in enumerate(NAMES): C[_i]=(_n,)+C[_i][1:]

def jpg(src, name, maxw=900):
    out = TMP / (name + ".jpg")
    if not out.exists():
        im = Image.open(src).convert("RGB")
        if im.width > maxw: im = im.resize((maxw, int(im.height*maxw/im.width)))
        im.save(out, quality=82)
    return out

def main():
    assert len(C) == 46, len(C)
    lines = ["# Der warme Container — Charakterbuch","",
      "Band 1 · 46 Charaktere · Beschreibung, Referenzbild und Stimmungsbild","",
      "Autor: unclesrouge. Inoffizieller Fan-Artikel, gratis, nicht von Corvus Belli. Alle Figuren erfunden, Bilder generiert, keine offiziellen Logos oder Artworks.","",
      "## Inhalt",""]
    for i,c in enumerate(C,1): lines.append(f"{i}. {c[0]} — {c[2]}")
    lines.append("")
    for i,(name,file,role,desc,leben,preis,andenken,bez,prompt,abschnitt) in enumerate(C,1):
        lines += [f"## {i}. {name}","",f"**{role}**","",desc,"",
          f"**Leben und Familie:** {leben}","",
          f"**Werdegang — Gutes, Schlechtes, warum sie und nicht der Kollege:** {WERDEGANG[i-1]}","",
          f"**Preis:** {preis}","",
          f"**Andenken:** {andenken}","",
          f"**Beziehungen:** {bez}","",
          f"**Hierarchie:** {HIERARCHIE[i-1][0]}","",
          f"{HIERARCHIE[i-1][1]}","",
          f"**Der warme Container:** {CONTAINER[i-1]}","",
          f"**Freizeit:** {FREIZEIT[fslug(file)]['text']}","",
          f"**Prompt-Profil:** {prompt}","",
          f"![Referenzbild {name}](../bilder/referenz/{file}.webp)","",
          f"*Referenzbild: {name}*","",
          f"![Stimmungsbild {name}](../bilder/abschnitte/abschnitt-{abschnitt:03d}.webp)" if abschnitt else f"![Stimmungsbild {name}](../bilder/stimmung/{file}-stimmung.webp)","",
          f"*Stimmungsbild aus Abschnitt {abschnitt}*" if abschnitt else "*Stimmungsbild*","",
          f"![Freizeit-Stimmungsbild {name}](../bilder/freizeit/{fslug(file)}-freizeit.webp)","",
          f"*Freizeit-Stimmungsbild: {name}*",""]
    (BASE/"CHARAKTERBUCH.md").write_text("\n".join(lines), encoding="utf-8")

    INK=HexColor("#1a2332"); ACC=HexColor("#b5761b"); GREEN=HexColor("#2e6b4f")
    body=ParagraphStyle("b",fontName="Times-Roman",fontSize=11,leading=15.5,alignment=TA_JUSTIFY,textColor=INK,spaceAfter=6)
    h1=ParagraphStyle("h1",fontName="Helvetica-Bold",fontSize=26,leading=30,alignment=TA_CENTER,textColor=INK)
    h2=ParagraphStyle("h2",fontName="Helvetica-Bold",fontSize=19,leading=22,textColor=INK,spaceAfter=4)
    role_s=ParagraphStyle("r",fontName="Helvetica-Bold",fontSize=11,leading=14,textColor=ACC,spaceAfter=8)
    hier=ParagraphStyle("hier",parent=body,fontSize=9.5,leading=13,backColor=HexColor("#f3efe6"),borderPadding=(5,6,5),spaceBefore=2,spaceAfter=6)
    cap=ParagraphStyle("c",fontName="Helvetica-Oblique",fontSize=9,leading=11,alignment=TA_CENTER,textColor=HexColor("#555555"),spaceAfter=8)
    center=ParagraphStyle("ce",parent=body,alignment=TA_CENTER)
    def P(t,s=body): return Paragraph(html.escape(t),s)
    def PB(label,t): return Paragraph(f"<b>{html.escape(label)}:</b> {html.escape(t)}",body)
    story=[Spacer(1,55*mm),P("Der warme Container",h1),Spacer(1,6*mm),
           P("Charakterbuch",ParagraphStyle("t",parent=h1,fontSize=20,textColor=ACC)),
           Spacer(1,8*mm),P("Band 1 · 46 Charaktere",center),
           P("Beschreibung, Referenzbild und Stimmungsbild",center),
           Spacer(1,12*mm),P("unclesrouge",center),PageBreak(),
           P("Zu diesem Buch",h2),
           P("Sechsundvierzig Figuren — und Shasvastii, die keine Menschen sind und trotzdem ein Leben haben. Jede Figur mit Beschreibung, Referenzbild und einem Stimmungsbild aus dem Roman, mit Abschnittsnummer. Alle Figuren erfunden, Bilder generiert."),
           P("Inoffizieller Fan-Artikel, gratis, nicht von Corvus Belli. Infinity ist eine Marke von Corvus Belli. Keine offiziellen Logos oder Artworks."),
           Spacer(1,6*mm),P("Inhalt",h2)]
    for i,c in enumerate(C,1): story.append(P(f"{i}. {c[0]} — {c[2]}"))
    for i,(name,file,role,desc,leben,preis,andenken,bez,prompt,abschnitt) in enumerate(C,1):
        story.append(PageBreak())
        story.append(P(f"{i}. {name}",h2)); story.append(P(role,role_s))
        ref=jpg(BILDER/"referenz"/f"{file}.webp", f"ref-{file}")
        mood=jpg(BILDER/"abschnitte"/f"abschnitt-{abschnitt:03d}.webp", f"mood-{abschnitt:03d}") if abschnitt else jpg(BILDER/"stimmung"/f"{file}-stimmung.webp", f"mood-{file}")
        frei=jpg(BILDER/"freizeit"/f"{fslug(file)}-freizeit.webp", f"frei-{fslug(file)}")
        # Referenz, Stimmungsbild und Freizeit-Stimmungsbild nebeneinander
        t=Table([[RLImage(str(ref),width=55*mm,height=55*mm,kind="proportional"),
                  RLImage(str(mood),width=55*mm,height=55*mm,kind="proportional"),
                  RLImage(str(frei),width=55*mm,height=55*mm,kind="proportional")],
                 [P(f"Referenzbild: {name}",cap),P(f"Stimmungsbild, Abschnitt {abschnitt}" if abschnitt else "Stimmungsbild",cap),P("Freizeit-Stimmungsbild",cap)]],
                colWidths=[58*mm,58*mm,58*mm])
        t.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("ALIGN",(0,0),(-1,-1),"CENTER"),
                               ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3)]))
        story.append(t); story.append(Spacer(1,4*mm))
        story.append(P(desc)); story.append(PB("Leben und Familie",leben)); story.append(PB("Werdegang — Gutes, Schlechtes, warum sie und nicht der Kollege",WERDEGANG[i-1]))
        story.append(PB("Preis",preis)); story.append(PB("Andenken",andenken))
        story.append(PB("Beziehungen",bez))
        _k,_d=HIERARCHIE[i-1]
        story.append(Paragraph("<b>Hierarchie:</b> "+html.escape(_k).replace("**","<b>",1).replace("**","</b>",1)+"<br/>"+html.escape(_d),hier))
        story.append(PB("Der warme Container",CONTAINER[i-1]))
        story.append(PB("Freizeit",FREIZEIT[fslug(file)]['text']))
        story.append(PB("Prompt-Profil",prompt))

    # Befehlskette, Zivilisten, Politik
    for title,svg,text in [
      ("Befehlskette bis ganz oben","befehlskette","PanOceania: Lina Park, Denis Adeyemi, Mara Voss, Hauptmann Ibarra, Oberst Helena Braga, Generalin Sofia Andrade, Regierung als Amt, ALEPH als Einfluss. Shasvastii: Ithil, Vorn, Sshae, Zellensprecher, Morat-Verbindung, EI. Samenwächter ist Hüter, kein Befehl. Nebenfraktionen: Claire O-12, Haddad Haqqislam, Mei-Lin Yu Jing, Yara Nomads, mit leitenden Personen dahinter. Intrigen setzen an Geldnot, Schulden, Krankheit, diplomatischer Tarnung und ALEPH-Audit an."),
      ("Zivilisten — Abhängigkeiten statt Befehl","befehlskette","Zivilisten haben keine Befehlskette, sondern Abhängigkeiten, Rechte und Preise: Familie, Schulden, Behandlung, Zeugenschaft, Anwerbung. Tomas entscheidet über Behandlung, Rui ist Wegwerfagent wider Willen, Yara und Noa brauchen Silk, Familien tragen Nachtdienst, Liebe und Briefe. In Missionen sind Zivilisten CivEvac, CASEVAC, Designated Target, Zeugen und Informanten — Schutz ist Ziel, nicht Dekoration. Wege: Beschwerde, O-12, ALEPH-Audit, Presse, Gericht, Flucht, Schweigen. Jeder Weg hat Preis."),
      ("Politisches System","politik","O-12 oben, ALEPH als KI-Verwaltung und Einfluss, Fraktionen als Mächte, Planeten und Sektoren, Porto Azul lokal mit Bürgermeisterin Graciela Prado, Hafenmeister Baltasar Coelho, Klinikleitung Vanda Rocha, Presse Petra Lind, Richterin Marta Ilves, Polizei und Hafenarbeitern. Fünf Kräfte entscheiden: Befehl, Recht, Geld, Information, Angst. Zivilisten haben Rechte auf Papier und zahlen den Preis in Wirklichkeit.")]:
        story.append(PageBreak()); story.append(P(title,h2)); story.append(P(text))
        from PIL import Image as PILImage
        import subprocess, os
        png=BASE/"svg"/f"{svg}.png"
        if not png.exists():
            try:
                import cairosvg; cairosvg.svg2png(url=str(BASE/"svg"/f"{svg}.svg"), write_to=str(png), output_width=1400)
            except Exception as e:
                print("svg png fail",e)
        if png.exists():
            story.append(RLImage(str(png),width=176*mm,height=117*mm,kind="proportional"))
            story.append(P(f"Grafik: {title} (SVG: svg/{svg}.svg)",cap))
    out=BASE/"Der-warme-Container-Charakterbuch.pdf"
    doc=SimpleDocTemplate(str(out),pagesize=A4,leftMargin=17*mm,rightMargin=17*mm,topMargin=16*mm,bottomMargin=16*mm,
                          title="Der warme Container — Charakterbuch",author="unclesrouge")
    def footer(c,d):
        c.saveState(); c.setFont("Helvetica",8); c.setFillColor(HexColor("#777777"))
        c.drawCentredString(A4[0]/2,10*mm,f"Der warme Container · Charakterbuch · unclesrouge · {d.page}")
        c.restoreState()
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    print(out, out.stat().st_size)

if __name__=="__main__": main()
