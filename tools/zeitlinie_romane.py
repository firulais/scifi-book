#!/usr/bin/env python3
"""Erinnerungs-Absätze Zeitlinie in vorhandene Roman-Abschnitte einfügen.
Keine Abschnittsnummern/Graph ändern, nur Fließtext vor den Entscheidungen.
Idempotent über Textanfang. Liste ZEITLINIE-EINFUEGUNGEN.md."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

# (band, akt, abschnitt, ereignis, text)
E = [
 ("band1",1,3,"Paradiso","Mara erinnerte sich an die Ausbildung, in der Paradiso kein Ort gewesen war, sondern ein Wort auf Folien: Front, Verlustlisten, Sepsoris-Angst in jeder Akte. Niemand in ihrem Kurs war dort gewesen. Alle hatten so getan, als wüssten sie, wie es sich anfühlte. Jetzt stand sie im Regen von Porto Azul und wusste nur: Wer einen Cube hatte, starb anders als die Menschen ohne."),
 ("band1",2,59,"Silk/Resurrection","In der Klinik dachte Mara an die alten Nachrichten vom Paradiso-Krieg, an Verwundete, die zurückkamen, weil Silk und Cube es bezahlten, und an die anderen, deren Namen nur in Akten weiterlebten. Resurrection war nie Gnade gewesen. Es war eine Rechnung mit Wartezeit. Hier, ohne Namen an der Tür, galt dieselbe Rechnung, nur kleiner und schmutziger."),
 ("band1",3,115,"Flamestrike","Denis sagte einmal, Flamestrike habe ihn gelehrt, dass Menschen auch im Alien-Krieg zuerst gegeneinander kämpften. Mara hatte gelacht, damals. Jetzt, als Wegwerfagenten mit fremden Befehlen, verstand sie den Satz anders: Die Politik war immer der eigentliche Gegner gewesen, die Aliens nur das Wetter, in dem sie stattfand."),
 ("band1",4,171,"Uprising","Lina erinnerte sich an die Nachrichten vom Uprising, an japanische Uniformen, die plötzlich eine Aussage waren, und an ihren Vater, der am Tisch geschwiegen hatte. Sie war zu jung gewesen, um Partei zu ergreifen, und alt genug, um das Schweigen zu behalten. Samen, dachte sie, waren auch so: Man sah ihnen nicht an, wem sie gehörten."),
 ("band1",5,227,"Wotan/B4ckd00r","Ibarra hatte Wotan nie erzählt, nur einmal gesagt, ein Tor und eine Akte hätten gereicht, um kleine Leute groß zu machen und große klein. Mara verstand jetzt, warum er Warnungen wie Rechnungen schrieb. Wer die Wahrheit gegen den Befehl stellte, zahlte zuerst selbst."),
 ("band1-shasvastii",1,3,"EI-Krieg","Sshae kannte keinen Frieden, an den sie sich hätte erinnern können. Der Krieg des EI war kein Ereignis, er war die Luft: Paradiso als Einsatzraum, menschliche Fronten als Wetter, Tarnung als Alltag. Ithil fragte nie, wie es vorher gewesen sei. Es gab kein Vorher, nur Samen, die überleben mussten."),
 ("band1-shasvastii",2,59,"Paradiso-Offensiven","Vorn erinnerte sich an die Offensiven, in denen Menschen ihre Toten zurückholten, wenn Silk es erlaubte, und ihre Lebenden vergaßen, wenn es sich nicht rechnete. Er hatte das nie grausam gefunden. Nur ehrlich. Die Shasvastii machten es umgekehrt: Sie versteckten, was leben sollte, und ließen die Namen fallen."),
 ("band1-shasvastii",3,115,"Flamestrike","Als die Menschen auf Flamia Island nebeneinander gegen das EI und gegeneinander um Boden gekämpft hatten, war Sshae noch jung gewesen und hatte gelernt, was Wegwerfvolk bedeutete. Jede Seite hatte ihre eigenen. Der Unterschied war nur, wer die Liste schrieb."),
 ("band1-shasvastii",4,171,"Uprising","Der Uprising der Japaner war für Othae nur ein Riss im menschlichen Lager gewesen, nützlich, nicht betrauert. Menschen spalteten sich um Namen und Flaggen. Samen spalteten sich, um zu wachsen. Othae hielt den Unterschied für den ganzen Krieg."),
 ("band1-shasvastii",5,227,"Gegenwart/Sandtrap","Ithil hörte von Shinju und Sandtrap wie von fernem Wetter: neue Sektor-Armeen, neue Uniformen, dieselbe Angst. Sshae sagte nichts dazu. Was tötete und was rettete, entschied sich nicht an Großereignissen. Es entschied sich hier, an einem Samen, an einer Hand, die zögerte."),
 ("band2",1,3,"Sandtrap","Akari Shimada stand unter der Papierflagge und erinnerte sich, dass Shinju für den Rest der Sphere nur ein Rahmen war: Operation Sandtrap, neue Sektor-Armeen, Berichte nach oben. Für ihre Leute war es Zuhause. Mara, die befohlen gekommen war, sah die Flagge an wie eine Rechnung, die jemand anderes geschrieben hatte."),
 ("band2",2,59,"Uprising","Als Gäste des Kaisers lächelten alle, und Akari dachte an den Uprising, an jene Wochen vor drei Jahren, in denen eine Uniform plötzlich eine Aussage geworden war. Daichi Mori trug dieselbe Erinnerung im Dienst, Rin Hoshino nur aus der Schule. Dieselbe Wunde, drei Generationen, ein Tisch."),
 ("band2",3,115,"Uprising/Third Offensive","Shohei Iwata erzählte von alten Narben, ohne Namen zu nennen, und Yuna Kisaragi hörte zu wie jemand, der die Third Offensive als Druck von außen kannte: Morat-Offensive, Raveneye, widersprüchliche Berichte. Niemand am Tisch kannte die ganze Lage. Das war die ehrlichste Gemeinsamkeit, die sie hatten."),
 ("band2",4,171,"Sandtrap","Im Sandtrap-Gelände dachte Vivian Cross an Kestrel als neue Hierarchie mit alten Schulden. Sektor-Armeen wurden gegründet, um Gegenwart zu behaupten, nicht um Vergangenheit zu heilen. Mara war ihr Werkzeug dafür, und Cross wusste, was Werkzeuge kosteten, wenn man sie ablegte."),
 ("band2",5,227,"Uprising","Rin Hoshino las die Namensliste und dachte an ihr letztes Schuljahr und den Uprising, an Flaggen aus Papier und Namen aus Stein. Was ein Name kostete, hatte sie gelernt, bevor sie je einen Befehl bekommen hatte. Jetzt stand sie selbst in einer Akte und wusste nicht, auf welcher Liste."),
 ("band3",1,3,"Wotan","Lucia Ferrer erinnerte sich an die Schiffsakten von Wotan, an ein Sprungtor, Daten und Verrat als Währung der Nomads. Eine Liste mit vierzehn Namen und zwei Lieutenants passte in diese Tradition wie ein falscher Schlüssel in ein bekanntes Schloss. Mario hatte das gewusst. Darum war er verschwunden."),
 ("band3",2,59,"B4ckd00r","Elena Quintana sagte, B4ckd00r habe den Nomads gelehrt, dass Wahrheit gegen Befehl immer zuerst die Kleinen traf. Tobias Rehn schwieg dazu, wie er zu allem schwieg, was ihn festlegte. Auf der La Vuelta war Schweigen auch eine Fraktion."),
 ("band3",3,115,"Treason","Zwei Befehle, dachte Mara, und erinnerte sich an Treason als Warnung aus Dire-Foes-Akten: Friendly Fire als Auslöser, Wahrheit als Munition. Sie hatte Porto Azul als Akte mitgebracht, nicht als Ruhm. Hier, zwischen Bakunin, Corregidor und Tunguska in einem Rumpf, war eine Akte ein Zuhause."),
 ("band3",4,171,"Paradiso","Anselm Vogt wartete, wie er immer wartete, und Ruth Kaminski dachte an den Paradiso-Krieg als ferne Front, die trotzdem jeden Cube und jede Angst auf dem Schiff bestimmt hatte. Sepsoris brauchte keinen Beweis. Verdacht reichte, um eine Liste zu schreiben."),
 ("band3",5,227,"Gegenwart","293 Punkte, dachte Lucia, und an Sandtrap und Shinju als Gegenwart, in der neue Armeen neue Namen bekamen, während alte Schiffe ihre Toten selbst zählten. Die fehlende Person auf der Liste war keine Zahl. Sie war der Preis dafür, dass jemand die Rechnung nicht zu Ende geschrieben hatte."),
]

def einfuegen(band, akt, abschnitt, text):
    p = ROOT / band / "manuskript" / f"akt{akt}.md"
    t = p.read_text(encoding="utf-8")
    if text[:60] in t:
        return "vorhanden"
    m = re.search(rf"(?m)^## {abschnitt}\n", t)
    if not m:
        raise SystemExit(f"Abschnitt {abschnitt} fehlt in {p}")
    rest = t[m.end():]
    nxt = re.search(r"(?m)^## \d+\n", rest)
    body = rest[:nxt.start()] if nxt else rest
    # vor erster Entscheidungszeile **[n]** oder Weiter-Zeile einfügen
    d = re.search(r"(?m)^\*\*\[", body)
    pos = m.end() + (d.start() if d else len(body.rstrip()))
    t = t[:pos].rstrip() + f"\n\n{text}\n\n" + t[pos:]
    p.write_text(t, encoding="utf-8")
    return "eingefügt"

def main():
    zeilen = ["# Zeitlinie-Einfügungen in den Romanen", "",
              "Erinnerungs-Absätze an Kanon-Ereignisse, nur Fließtext in vorhandenen",
              "Abschnitten, keine Abschnittsnummern/Graph geändert. Nur Reihenfolge,",
              "keine Jahre, keine Kanon-Figuren (Konzept KONZEPT-ZEITLINIE.md).", ""]
    for band, akt, abschnitt, ereignis, text in E:
        status = einfuegen(band, akt, abschnitt, text)
        zeilen.append(f"- {band} Akt {akt}, Abschnitt {abschnitt}, {ereignis} ({status}): {text}")
    (ROOT / "inhalt/ZEITLINIE-EINFUEGUNGEN.md").write_text("\n".join(zeilen) + "\n", encoding="utf-8")
    print(f"{len(E)} Einfügungen, Liste ZEITLINIE-EINFUEGUNGEN.md")

if __name__ == "__main__":
    main()
