#!/usr/bin/env python3
from PIL import Image
from pathlib import Path
import shutil
home=Path.home(); roh=home/"workspace/scifi-book/band3/bilder-roh-akt4"; out=home/"workspace/scifi-book/bilder/abschnitte-band3"; out.mkdir(parents=True,exist_ok=True)
panels=sorted([p for p in roh.glob("media-generation-*.webp")],key=lambda p:p.stat().st_mtime)
assert len(panels)==14, len(panels)
# (motiv, figuren, unterschrift)
data=[
("Anselm in der Kapellen-Nische, Mara in der Messetür, Audit-Stille","Anselm Vogt, Mara Voss","Der Sin-Eater wartet, und das Schiff hält den Atem an."),
("Mara sitzt neben Anselm, Lina trägt Stühle vorbei, Anselm winkt","Mara Voss, Anselm Vogt, Lina Park","Wer winkt, ist kein Ziel."),
("Miriam und Céleste streiten in der Kapelle um die Seele der Liste","Miriam Kade, Céleste Arnaud","Zwei Reverendinnen, eine Seele, kein leichtes Gebet."),
("Rafael am Terminal, Denis mit Papierbuch dahinter","Joaquín „Nulo“ Ibáñez, Denis Adeyemi","Der Datenkern ist ein Tresor mit Gedächtnis."),
("Elena evakuiert die Messe mit der Suppenkelle","Elena Quintana, Mara Voss, Yara Solano","Kinder in die Kapelle, Suppe hat Vorrang vor Panik."),
("Ruth und Ilya auf den Wartungsstegen, kein Ziel","Ruth Kaminski, Ilya Sorokin","Zwei Gewehre, ein Korridor, keiner dumm genug."),
("Elena in der Küchentür, Lucia und Tobias von beiden Seiten, Carmen dahinter","Elena Quintana, Lucia Ferrer, Tobias Rehn, Carmen Ruiz","Niemand versiegelt eine Kapelle mit Kindern darin."),
("Carmen trägt Vorräte und Stühle, kaputtes Knie, Miriam mit Verbandskasten","Carmen Ruiz, Miriam Kade","Die Rüstung hält sie, sie hält die anderen."),
("Rafael öffnet das erste Schloss, Denis zählt auf Papier mit","Joaquín „Nulo“ Ibáñez, Denis Adeyemi","Wer die Suppe hat, hat das Schiff."),
("Lucia vor der Juristin, Bruno hinter ihr","Lucia Ferrer, Bruno Salas","Ich führe über Namen und über Suppe."),
("Tobias und Lucia, zwei Befehle, Miriam in der Kapellentür","Tobias Rehn, Lucia Ferrer, Miriam Kade","Ein Ja und ein Nein, beide für die Menschen."),
("Pablo zittert, Inés hält ihn am Ärmel und gibt ihm Wasser","Pablo Reyes, Inés Duarte","Ungern und gut — das ist die ganze Kunst."),
("Engstelle vor der Kapelle: Anselm, Sicherheitsleute, Elena, Ruth und Ilya oben","Anselm Vogt, Elena Quintana, Ruth Kaminski, Ilya Sorokin","Der Schuss fällt nicht."),
("Anselm nennt Jonas Feld beim Namen, Jonas hebt die Hände, Ruth oben","Anselm Vogt, Jonas Feld, Ruth Kaminski","Kein Ziel. Ein Jonas."),
("Céleste flimmernd vor den Sicherheitsleuten, Miriam in der Tür","Céleste Arnaud, Miriam Kade","Schießen Sie auf ein Flimmern — und auf eine Priesterin."),
("Bruno mit offenen Händen, Lucia neben ihm, alle einen Schritt zurück","Bruno Salas, Lucia Ferrer, Jonas Feld","Manchmal reicht Platz, damit ein Schuss nicht fällt."),
("Vera wird sichtbar, E/Mauler stoppt Waffen, Anselm hält Feuer","Vera Antonova, Anselm Vogt","Waffen stoppen statt Körper öffnen."),
("Kholod allein mit kaltem Tee und ungeöffneter Akte","Dmitri Kholod","Familien sind die teuersten Akten."),
("Vor der Datenkern-Tür als Vorratskammer, drei Schlüssel und Rafael","Elena Quintana, Joaquín „Nulo“ Ibáñez, Denis Adeyemi, Lucia Ferrer, Tobias Rehn, Mara Voss","Vorrat — Elena fragen."),
("Drei Hände auf dem Schloss: Lucia, Tobias, Elena darüber","Lucia Ferrer, Tobias Rehn, Elena Quintana, Joaquín „Nulo“ Ibáñez","Herz, Gewissen und Suppe."),
("Vera sichtbar hinter Rafael, Hand auf seiner Schulter, Denis streicht eine Zeile","Vera Antonova, Joaquín „Nulo“ Ibáñez, Denis Adeyemi","Endlich gesagt, nicht auf Papier."),
("Denis stellt sein Papierbuch gegen das System","Denis Adeyemi, Mara Voss, Joaquín „Nulo“ Ibáñez","Papier lügt langsamer."),
("Yara mit Kühlbehälter und Decke im Korridor, Lina und Mara daneben (Noa nicht dargestellt: nur Erwachsene)","Yara Solano, Lina Park, Mara Voss","Eine Akte ist nicht das Kind."),
("Miriam und Céleste beten ehrlich in der Kapelle","Miriam Kade, Céleste Arnaud","Nicht rein — nur noch nicht verkauft."),
("Zweite Evakuierung in Hitze, Carmen dirigiert, Elena mit Topf","Carmen Ruiz, Elena Quintana, Mara Voss, Lina Park","Links die Kleinen, rechts die Alten, Mitte frei für Suppe."),
("Carmen sitzend als Schwelle in der Werkstatt-Tür, Miriam versorgt das Knie","Carmen Ruiz, Miriam Kade","Türen werden benutzt, bis sie kaputt sind."),
("Elenas Küche als Verbandplatz, Piotr Lan wird verbunden","Elena Quintana, Piotr Lan","Tunguska ist ein Wort. Hände sind echt."),
("Nadia hinter dem Wassertank, Hände über den Ohren, Mara daneben","Nadia Okafor, Mara Voss","Stille ist für sie der Anfang vom Verschwinden."),
("Inés bei ihrer Mutter in der Kabine, Pablo an der Tür","Inés Duarte, Pablo Reyes","Geh nicht sterben für eine Akte, Kind."),
("Ilya, Ruth und Marek erkennen einander durchs Glas","Ilya Sorokin, Ruth Kaminski, S. Marek","Ein Duell ohne Schuss."),
("Anselm starrt auf seine Hände, Mara mit blutigem Ärmel","Anselm Vogt, Mara Voss","Heiligkeit oder Feigheit — beides ist wahr."),
("Anselm verlässt die Nische, Nadia auf dem Küchentisch","Anselm Vogt, Nadia Okafor, Miriam Kade, Céleste Arnaud, Elena Quintana","Der Priester verlässt den Altar, weil es richtig ist."),
("Miriam näht Nadias Arm in Elenas Küche","Miriam Kade, Nadia Okafor, Céleste Arnaud, Elena Quintana, Mara Voss","Medizin wie auf einem Schiff."),
("Céleste sichtbar ohne Tarnung vor der Küchentür","Céleste Arnaud, Jonas Feld, Piotr Lan","Sie müssen mich ansehen, während Sie es tun."),
("Lucia und Tobias geben gemeinsam denselben Befehl","Lucia Ferrer, Tobias Rehn","Keine weiteren Schüsse."),
("Durch Ruths Zielfernrohr: Jonas, Piotr, Juristin, Marek als Menschen","Ruth Kaminski, Jonas Feld, Piotr Lan, S. Marek","Menschen statt Ziele."),
("Der Datenkern öffnet sich in Schichten vor der ganzen Gruppe","Joaquín „Nulo“ Ibáñez, Denis Adeyemi, Vera Antonova, Lucia Ferrer, Tobias Rehn, Elena Quintana, Mara Voss, Yara Solano","Wie eine Beichte, wie ein Schiff."),
("Elena zählt auf drei, Mara liest die ersten Zeilen","Elena Quintana, Lucia Ferrer, Tobias Rehn, Joaquín „Nulo“ Ibáñez, Mara Voss","Eins für die Kinder, zwei für die Verwundeten, drei für Mario."),
("Rafael beichtet seine Schulden laut","Joaquín „Nulo“ Ibáñez, Vera Antonova, Denis Adeyemi, Mara Voss","Öffne dich selbst."),
("Vera legt ihre Knöpfe auf den Tisch","Vera Antonova, Joaquín „Nulo“ Ibáñez","Menschen gehen, Knöpfe bleiben."),
("Denis kündigt Maras Akte an, Lina daneben","Denis Adeyemi, Mara Voss, Lina Park","Freunde sagen die Wahrheit zuerst."),
("Ilya zittert nach dem Nicht-Schuss, Ruth und Marek daneben","Ilya Sorokin, Ruth Kaminski, S. Marek","Mir wird nichts mangeln, außer Schlaf."),
("Offener Kern, Druck von außen über Bildschirme und Lautsprecher","Mara Voss, Lucia Ferrer, Tobias Rehn, Elena Quintana","Lesen laut, aber ehrlich."),
("Lucia lehnt Kholods Angebot laut ab","Lucia Ferrer, Elena Quintana, Tobias Rehn","Wir verkaufen nicht."),
("Tobias und Miriam vor dem offenen Kern, alte Geschichte","Tobias Rehn, Miriam Kade","Heilen ist nicht dasselbe wie lieben."),
("Bruno trägt Stuhl und Wasser, Lucia lässt Nähe zu","Bruno Salas, Lucia Ferrer","Weniger über Liebe, mehr tragen."),
("Carmen sitzend, Knie geschient, leerer Stuhl daneben","Carmen Ruiz","Mein Knie sagt Ja, meine Seele nicht."),
("Yara mit Decke und Kühlbehälter an leerer Koje (Noa nicht dargestellt: nur Erwachsene)","Yara Solano","Preise, die Mütter zahlen."),
("Anselm wartet wieder in der Nische — auf das Lesen","Anselm Vogt, Lucia Ferrer, Tobias Rehn, Elena Quintana","Diesmal kein Ziel. Nur Namen."),
("Anselm legt die Mk12 neben Elenas Suppe ab","Anselm Vogt, Elena Quintana, Bruno Salas, Jonas Feld","Ein Werkzeug macht Pause."),
("Miriam und Céleste sprechen die Seele der Liste aus","Miriam Kade, Céleste Arnaud","Alle noch nicht verkauft."),
("Elena öffnet die Messe wieder, Waffen abgelegt","Elena Quintana","Öffnen ist die stärkste Versiegelung."),
("Ilya, Ruth und Marek legen die Gewehre auf einen Tisch","Ilya Sorokin, Ruth Kaminski, S. Marek","Entscheide dich für Suppe."),
("Mara vor ihrer geschlossenen Akte, Lina, Denis und Elena daneben","Mara Voss, Lina Park, Denis Adeyemi, Elena Quintana","Jetzt tragt ihr mit."),
("Offener Kern als gedeckter Tisch mit leeren Namenskarten","Mara Voss, Lucia Ferrer, Tobias Rehn, Elena Quintana","Jeder Teller mit einem Namen."),
("Alle am zu kleinen Messetisch, Suppe und Akten","Lucia Ferrer, Tobias Rehn, Elena Quintana, Mara Voss","293 Punkte — und Elena, und Mario, und Kinder, die Suppe stehlen."),
]
assert len(data)==56
for i,p in enumerate(panels):
    start=169+i*4
    renamed=roh/f"tafel-{start}-{start+3}.webp"
    if p!=renamed: shutil.copy2(p,renamed)
    im=Image.open(renamed).convert("RGB"); w,h=im.size
    boxes=[(0,0,w//2,h//2),(w//2,0,w,h//2),(0,h//2,w//2,h),(w//2,h//2,w,h)]
    for j,(x0,y0,x1,y1) in enumerate(boxes):
        n=start+j; crop=im.crop((x0+6,y0+6,x1-6,y1-6))
        crop.thumbnail((1000,1000),Image.LANCZOS)
        crop.save(out/f"abschnitt-{n}.webp","WEBP",quality=85,method=6)
lines=["# Band 3 „Two Lieutenants“ — Bilder-Register Akt 4 (Abschnitte 169–224)","",
"Stil: Infinity-Stil, farbige Anime-Sci-Fi-Illustration, Schiff *La Vuelta* (Kapelle/Korridore/Messe/Küche/Werkstatt), Nomads-Farben (Bakunin schwarz/weiß/rot, Corregidor orange/grau, Tunguska dunkel), kein Text/keine Logos, nur Erwachsene. Erzeugt je 4 Abschnitte als 2×2-Tafel mit Referenzbildern (`bilder/referenz/`, Slugs u. a. benedikt-vogt, elena-quintana, lucia-ferrer, bruno-salas, nadia-okafor, ilya-sorokin, carmen-ruiz, joaquin-nulo, miriam-kade, tobias-rehn, pablo-reyes, ines-duarte, vera-antonova, celeste-arnaud, ruth-kaminski, mara-voss, denis-adeyemi, lina-park, yara), geschnitten nach `bilder/abschnitte-band3/abschnitt-<n>.webp` (WebP, max. 1000 px). Roh-Tafeln: `band3/bilder-roh-akt4/tafel-<von>-<bis>.webp` (plus Generator-Originale/JSON daneben).","",
"Abweichungen ehrlich: Kinder/Jugendliche des Manuskripts (Noa, Sibila, Carmens 16-jährige Tochter u. a.) sind wegen der Vorgabe „nur Erwachsene“ nicht dargestellt; ihre Stellen sind durch Erwachsene, leere Stühle/Kojen, Decke/Kühlbehälter ersetzt (bes. 173, 176, 191, 194, 215, 216). Mario Quintana und Solana Reyes treten in Akt 4 nicht als dargestellte Figuren auf (Mario nur Spur/Akte, Solana nur Erwähnung); Referenz-Slugs mario-quintana vorhanden, für Solana kein eigener Slug (nur `nomaden-kapitaen.webp`). Kholod (186) und Marek/Piotr/Jonas/Juristin sind ohne eigene Referenz generiert. Gesichter/Kostüme können trotz Referenzen von Tafel zu Tafel leicht abweichen; Bildschirme/Akten sind bewusst leer/abstrakt (kein Text).",""]
for i,(motiv,fig,cap) in enumerate(data):
    n=169+i
    lines += [f"## Abschnitt {n}",f"- Motiv: {motiv}",f"- Figuren: {fig}",f"- Abschnitt {n} — {cap}",""]
(home/"workspace/scifi-book/band3/bilder-register-akt4.md").write_text("\n".join(lines))
print("panels",len(panels),"data",len(data))
