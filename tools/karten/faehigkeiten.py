"""Eigene Detailkarten für Hackerprogramme, Fireteams, Fähigkeiten und Ausrüstung.
Regelstand N5.3 laut infinitythewiki.com (Seiten in tools/karten/REGELN.md).
Jede Karte entsteht nur, wenn die Figur die Sache laut Army-Daten hat."""
import json
from pathlib import Path

ARMY = Path(__file__).resolve().parents[2] / "quellen/army"
DRAN, FEIND, PASSIERT = "Ich bin dran", "Der Feind handelt", "Mir passiert etwas"


def m(wert):
    """Zusatz mit echtem Minuszeichen."""
    return wert.replace("-", "−")


# ---------- Hacken ----------
# Name: (Ziel, Angriffs-MOD, Salve, PS, Rettung, Rettungswürfe, Folge, Kurzfrage)
ANGRIFF = {
    "Carbonite": ("Hacker oder hackbare Truppe", 0, 2, 7, "BTS", 2, "**festgesetzt** (Immobilized-B): nur noch Reset mit −3", "Ich will ein Ziel lahmlegen"),
    "Oblivion": ("Hacker oder hackbare Truppe", 0, 2, 4, "halber BTS", 1, "**abgeschnitten** (Isolated): keine Befehle aus dem Topf", "Ich will ein Ziel abschneiden"),
    "Spotlight": ("jede feindliche Figur", 0, 2, 5, "halber BTS", 1, "**markiert** (Targeted): wer angreift, hat +3", "Ich will ein Ziel per Hack markieren"),
    "Total Control": ("feindlicher TAG", 0, 1, 4, "BTS", 2, "**übernommen** (Possessed)", "Ich will einen TAG übernehmen"),
    "Trinity": ("feindlicher Hacker", 3, 3, 6, "BTS", 1, "**verwundet**: 1 Wunde je misslungenem Rettungswurf", "Ich will einen Hacker angreifen"),
}
GERAETE = {"Hacking Device": ["Carbonite", "Spotlight", "Total Control", "Oblivion"],
           "Hacking Device Plus": ["Carbonite", "Spotlight", "Total Control", "Oblivion", "White Noise", "Cybermask"],
           "Killer Hacking Device": ["Trinity", "Cybermask"],
           "EVO Hacking Device": ["Assisted Fire", "Enhanced Reaction", "Fairy Dust", "Controlled Jump"]}
# Name: (Art, Badge, Frage, Text)
HILFE = {
    "White Noise": ("kurz · WIP-Wurf", "KURZ", "Ich will die Sicht stören",
                    "Nur in deinem Zug. Gelingt der WIP-Wurf, legst du am Ende des Befehls eine runde Schablone ganz in deinen Hackbereich. Durch sie sehen Multispektralvisiere und Marksmanship nicht. Sie bleibt bis zur Statusphase."),
    "Cybermask": ("lang · kein Wurf", "LANG", "Ich will mich tarnen",
                  "Kein Feind darf dich sehen. Du ersetzt deine Figur durch einen Tarnmarker (Impersonation-2)."),
    "Assisted Fire": ("lang · kein Wurf", "LANG", "Ich helfe einem Remote beim Zielen",
                      "Ziel: ein eigener REM in deinem Hackbereich. Er bekommt **Marksmanship** (keine Abzüge für Deckung)."),
    "Enhanced Reaction": ("lang · kein Wurf", "LANG", "Ich mache einen Remote wachsam",
                          "Ziel: ein eigener REM in deinem Hackbereich. Er schießt beim Reagieren mit **2 Würfeln**."),
    "Fairy Dust": ("lang · kein Wurf", "LANG", "Ich schütze gegen Hacker",
                   "Ziele: eigene TAG, HI, REM oder Fahrzeuge. Sie bekommen den Schutz einer **Firewall**."),
    "Controlled Jump": ("kurz oder Reaktion", "KURZ", "Jemand springt aus der Luft",
                        "Jede Figur, die einen Luftlandesprung macht, bekommt **+3 oder −3** auf PH."),
}


def hacken(d, sk, ausr, name, teil):
    geraete = [g for g in GERAETE if g in ausr]
    if not geraete:
        return
    wip = d["p"]["wip"]
    programme = list(dict.fromkeys(p for g in geraete for p in GERAETE[g]))
    zusatz = "".join(f"\n\n**{g}** mit {', '.join(m(x) for x in ausr[g])}." for g in geraete if ausr[g])
    teil(DRAN, "Hacken", "Hacking", "reset", "violett", f"≤{wip}", "WIP gegen WIP",
         "Wie hacke ich?", f"WIP:{wip}", "-", text=f"""
### Wohin reiche ich?
- Dein **Hackbereich** ist deine Kontrollzone (8″), auch ohne Sicht.
- Jeder eigene **Repeater** erweitert ihn um seine 8″.
- Durch einen **feindlichen Repeater** erreichst du feindliche Hacker, mit **−3**.

Nur Figuren als Modell, keine Marker. Ist das Ziel markiert, hast du +3. Das Ziel darf immer **Reset** würfeln.

**Deine Programme:** {", ".join(programme)}.{zusatz}""")
    for p in programme:
        if p in ANGRIFF:
            ziel, mod, salve, ps, art, wuerfe, folge, frage = ANGRIFF[p]
            zahl = wip + mod
            rett = f"{art} + {ps}"
            teil(DRAN, p, "Hacking Program", "reset", "violett", f"≤{zahl}",
                 f"{salve} Würfel · auch als Reaktion", frage, f"WIP:{wip}", "KURZ", text=f"""
| Was | Wert |
|---|---|
| Ziel | {ziel} |
| Meine Zahl | **{zahl}**{" (WIP +3)" if mod else ""} |
| Würfel in meinem Zug | **{salve}** |
| Als Reaktion | 1 |
| Das Ziel rettet je Treffer | {wuerfe} × W20 ≤ **{rett}** |

### Wenn die Rettung misslingt
Das Ziel ist {folge}.

Reichweite: dein Hackbereich. Bei einem Kritischen ein Rettungswurf mehr.""")
        else:
            art, badge, frage, text = HILFE[p]
            teil(DRAN, p, "Hacking Program", "reset", "violett", f"≤{wip}" if "WIP" in art else "✓", art, frage,
                 f"WIP:{wip}", badge, text=text)


# ---------- Fireteam ----------
def fireteam(d, sk, name, teil):
    if sk.keys() & {"Infiltration", "Combat Jump", "Parachutist", "Peripheral"}:
        return
    chart = json.loads((ARMY / f"faction-{d['fid']}.json").read_text(encoding="utf-8")).get("fireteamChart") or {}
    teams = chart.get("teams", [])
    spec = chart.get("spec", {})

    def passt(e):
        return e["slug"] == d["slug"] and ("FTO" not in e.get("comment", "") or "FTO" in d["auswahl"])

    joker = any(passt(e) for t in teams if t["name"] == "Wildcards" for e in t["units"])
    meine = [t for t in teams if t["name"] != "Wildcards" and (joker or any(passt(e) for e in t["units"]))]
    wort = {"DUO": "Duo (2)", "HARIS": "Haris (3)", "CORE": "Core (3 bis 5)"}
    zeilen, arten = [], set()
    for t in meine:
        typen = [x for x in t["type"] if spec.get(x, 0)]
        if not typen:
            continue
        arten.update(typen)
        partner = ", ".join(e["name"].replace(" FTO", "").strip().title().replace("Mk-Ii", "Mk-II") for e in t["units"])
        zeilen.append(f"**{t['name']}** ({', '.join(wort[x] for x in typen)}): {partner}.")
    if not zeilen:
        return
    teil(DRAN, "Fireteam bilden", "Fireteam", "move", "orange", f"{5 if 'CORE' in arten else 3 if 'HARIS' in arten else 2}",
         "Figuren höchstens", "Mit wem gehe ich als Team?", text="\n\n".join(zeilen) + """

### So geht's
- Beim Aufstellen einen **Anführer** markieren. Später kostet ein neues Team 1 Command-Token.
- **1 regulärer Befehl** aktiviert das ganze Team.
- Alle bleiben in der Kontrollzone (8″) des Anführers.
- Bewegen, Ausweichen und Reset machen alle. Alles andere macht nur der Anführer.""")
    stufen = """| Stufe | Dafür nötig | Bonus für alle |
|---|---|---|
| 1 | verschiedene Einheiten | ein Befehl für alle |
| 2 | 2 aus derselben Einheit | Schießen: 1 Würfel mehr, 1 streichen |
| 3 | 3 aus derselben Einheit | +3 Entdecken, +1 Ausweichen |"""
    if "CORE" in arten:
        stufen += "\n| 4 | 4 aus derselben Einheit | +1 BS |\n| 5 | 5 aus derselben Einheit | Sixth Sense |"
    teil(DRAN, "Fireteam Boni", "Fireteam Bonuses", "shield", "orange", "+", "gelten zusammen",
         "Was bringt mir das Team?", text=stufen + """

### Das Team endet oder du fliegst raus
- Anführer bewusstlos, tot oder abgeschnitten: Team aufgelöst.
- Du bist weiter als 8″ vom Anführer weg.
- Du gehst in Unterdrückungsfeuer oder wirst zum Marker.
- Du sagst eine andere Reaktion an als das Team.

Zurück kannst du am Ende der nächsten Statusphase, wenn du wieder nah genug bist.""")


# ---------- Fähigkeiten und Ausrüstung ----------
def sonder(d, sk, ausr, r, name, teil):
    p = d["p"]
    wip, ph, bs = p["wip"], p["ph"], p["bs"]

    def z(tab, key, sonst=""):
        return ", ".join(tab.get(key) or []) or sonst

    def k(key, gruppe, titel, zahl, unter, frage, text, icon="idle", farbe="blau", badge="-", quelle=None):
        if key in (quelle if quelle is not None else sk):
            teil(gruppe, titel, key, icon, farbe, zahl, unter, frage, "-", badge, text=text)

    def g(key, *a, **kw):
        k(key, *a, quelle=ausr, **kw)

    # Vor dem Spiel
    k("Camouflage", DRAN, "Tarnung", "?", "Marker statt Figur", "Ich will getarnt sein", f"""
- Beim Aufstellen legst du statt der Figur einen **Tarnmarker**{" (einmal im Spiel)" if "1 Use" in z(sk, "Camouflage") else ""}.
- Wer dich angreifen will, muss dich erst **entdecken**.
- Gegen den Marker gehen nur Entdecken, Ausweichen, Warnen und Reset.
- Später erneut tarnen: lange Aktion, und kein Feind darf dich sehen.
- Als Marker gehörst du zu keinem Fireteam.""", icon="eye", farbe="grün")
    k("Hidden\xa0Deployment", DRAN, "Versteckt aufstellen", "?", "vor dem Spiel", "Wo stehe ich am Anfang?", """
Du darfst **versteckt** beginnen: nichts steht auf dem Tisch, du merkst dir die Stelle. Der Gegner erfährt davon erst, wenn du auftauchst.""", icon="eye", farbe="grün")
    inf = z(sk, "Infiltration")
    wurf = int(inf[3:]) if inf.startswith("PH=") else ph
    k("Infiltration", DRAN, "Infiltrieren", f"≤{wurf - 3}", "PH−3 für die Feindhälfte", "Darf ich weiter vorne starten?", f"""
- Überall in **deiner** Tischhälfte: ohne Wurf.
- In der Feindhälfte: W20 ≤ **{wurf - 3}**. Nie in seiner Aufstellzone.
- Misserfolg: Du startest am Tischrand deiner Zone, als Figur, nicht getarnt.
- Mit Infiltration kommst du in kein Fireteam.""", icon="move", farbe="grün")
    k("Forward Deployment", DRAN, "Vorgeschoben starten", z(sk, "Forward Deployment"), "über die Aufstellzone hinaus",
      "Wie weit vorne darf ich starten?", f"""
Du darfst **{z(sk, "Forward Deployment")}** weiter vorne aufgestellt werden als deine Aufstellzone. Nicht Base an Base mit Feinden oder Missionszielen.""", icon="move", farbe="grün")
    k("Decoy", DRAN, "Attrappen", z(sk, "Decoy", "2"), "falsche Ziele", "Ich will den Gegner täuschen", f"""
Beim Aufstellen kommen **{z(sk, "Decoy", "2")}** Attrappen dazu, jede nah bei dir (8″). Nur du weißt, welche echt ist. Eine Attrappe verschwindet, sobald sie auffliegt.""", icon="eye", farbe="grün")
    k("Minelayer", DRAN, "Minen legen", "✓", "beim Aufstellen", "Lege ich vorab eine Mine?", """
Beim Aufstellen darfst du eine Mine oder ein anderes Gerät in deine Kontrollzone (8″) legen. Im Auslösebereich darf kein Feind sein. Es zählt von deinem Vorrat ab.""", icon="shield", farbe="grün")
    k("Sapper", DRAN, "Schützenloch", "−3", "Tarnwert im Loch", "Ich will mich eingraben", """
Beim Aufstellen oder als **lange Aktion**. Im Loch hast du:
- Deckung rundum, Mimetism (−3) und Courage.
- Du liegst und kannst dich nicht bewegen.
- Verlassen: mit der nächsten Bewegung.""", icon="shield", farbe="grün", badge="LANG")
    k("Booty", DRAN, "Beute", "W20", "vor dem Spiel", "Was habe ich gefunden?", ("Du darfst den Wurf wiederholen.\n\n" if "ReRoll" in z(sk, "Booty") else "") + """
Nach dem Aufstellen würfelst du einmal auf die Booty-Tabelle. Der Fund kommt **zusätzlich** dazu.

| W20 | Fund | W20 | Fund |
|---|---|---|---|
| 1–2 | +1 ARM | 13 | Panzerfaust |
| 3–4 | Light Flamethrower | 14 | Monofilament CC |
| 5–6 | Granaten | 15 | MOV 8-4 |
| 7–8 | DA CC Weapon | 16 | MULTI Rifle |
| 9 | Multispectral Visor L1 | 17 | MULTI Sniper |
| 10 | EXP CC Weapon | 18 | +4 ARM |
| 11 | Adhesive Launcher | 19 | Mimetism (−6) |
| 12 | +2 ARM | 20 | HMG |""")
    k("Combat Jump", DRAN, "Luftlandung", f"≤{ph}", "lang · PH-Wurf", "Ich springe ins Spiel", f"""
- Du wartest neben dem Tisch und gibst bis dahin keinen Befehl ab.
- Mit deinem eigenen Befehl landest du auf einer freien, waagrechten Fläche, nicht in Gebäuden.
- W20 ≤ **{ph}**: Du landest dort. Sonst am Rand deiner Aufstellzone.""", icon="jump", farbe="grün", badge="LANG")

    # Angreifen
    bsx = sk.get("BS Attack") or []
    if bsx:
        erkl = {"+1SD": "Du wirfst 1 Würfel mehr und streichst danach 1. Nicht bei langen Aktionen.",
                "SR-1": "Das Ziel hat beim Retten −1.", "Shock": "Alle deine Schüsse haben Shock-Munition.",
                "Guided": "Du darfst auf ein **markiertes** Ziel ohne Sicht schießen: 1 Würfel, mit Sprengmodus."}
        teil(DRAN, "Schuss-Extra", "BS Attack", "shoot", "rot", "+", "gilt beim Schießen", "Was ist an meinem Schuss besonders?",
             text="\n".join(f"- **{m(x)}:** {erkl.get(x, 'siehe Wiki')}" for x in dict.fromkeys(bsx)))
    if "CC Attack" in sk:
        teil(DRAN, "Nahkampf-Extra", "CC Attack", "cc", "orange", "+", "gilt im Nahkampf", "Was ist an meinem Nahkampf besonders?",
             text="\n".join("- **Shock:** Alle Nahkampftreffer haben Shock-Munition." if x == "Shock" else f"- **{m(x)}**"
                            for x in dict.fromkeys(sk["CC Attack"])))
    k("Triangulated Fire", DRAN, "Dreieckspeilung", f"≤{bs}", "lang · ohne Abzüge", "Ich will trotz Deckung treffen", f"""
Lange Aktion. Du schießt mit deiner reinen **BS {bs}**: kein Reichweiten-, Deckungs- oder Tarnabzug. Nicht weiter als die Waffe reicht.""", icon="shoot", farbe="rot", badge="LANG")
    k("Neurocinetics", DRAN, "Neurocinetics", "1", "Würfel in meinem Zug", "Wie viele Würfel habe ich?", """
- In deinem Zug schießt du immer nur mit **1 Würfel**.
- Beim Reagieren nutzt du die **volle** Salve gegen ein Ziel.""", icon="shoot", farbe="rot")
    k("Total Reaction", FEIND, "Volle Reaktion", "+", "volle Salve als Reaktion", "Wie viel schieße ich zurück?", """
Schießt du als Reaktion, nutzt du die **volle Salve** deiner Waffe, auf eine der aktivierten Figuren.""", icon="shoot", farbe="rot")
    k("Marksmanship", DRAN, "Scharfschütze", "0", "Abzug für Deckung", "Stört mich Deckung?", """
Beim Schießen ignorierst du den Abzug für **Deckung** und Nanoscreen. Gegen Albedo und weißes Rauschen hilft das nicht.""", icon="shoot", farbe="rot")
    ma = next((n for n in sk if n.startswith("Martial Arts")), None)
    if ma:
        stufe = int(ma[-1])
        angriff, wuerfel = (3 if stufe > 1 else 0), {3: "1 Würfel mehr, 1 streichen", 4: "1 Würfel mehr", 5: "2 Würfel mehr, 1 streichen"}.get(stufe, "keine Änderung")
        teil(DRAN, "Kampfkunst", ma, "cc", "orange", f"≤{p['cc'] + angriff}", "Nahkampf", "Wie kämpfe ich am Feind?", text=f"""
| Was | Wirkung |
|---|---|
| Meine Zahl | **{p['cc'] + angriff}** |
| Der Gegner | **−3** |
| Würfel | {wuerfel} |

Gilt in deinem Zug und beim Reagieren.""")
    k("Berserk", DRAN, "Berserker", "!", "lang · Lauf und Schlag", "Ich stürme auf den Feind", f"""
Lange Aktion: laufen und im selben Befehl zuschlagen. Du darfst **beide** MOV-Werte zusammen nutzen. Du musst den Feind sehen. Erreichst du ihn nicht, passiert nichts.""", icon="cc", farbe="orange", badge="LANG")
    k("Natural Born Warrior", FEIND, "Geborener Kämpfer", "0", "Abzüge im Nahkampf", "Jemand greift mich im Nahkampf an", """
Greift dich jemand im Nahkampf an und du schlägst zurück, ignorierst du **alle** seine Abzüge gegen dich.""", icon="cc", farbe="orange")
    k("Protheion", DRAN, "Protheion", "+1", "Leben je Wunde", "Heile ich im Nahkampf?", """
Für jede Wunde, die du im Nahkampf zufügst, heilst du **1 eigene**. Ohne Wunde steigt dein VITA, höchstens um 2. Nur gegen Ziele mit VITA.""", icon="cc", farbe="orange")
    k("Surprise Attack", DRAN, "Überraschung", m(z(sk, "Surprise Attack", "-3")), "für das Ziel", "Ich greife aus der Tarnung an", f"""
Greifst du **als Marker** oder aus dem Versteck an (Schuss, Nahkampf oder Hack), hat das Ziel zusätzlich **{m(z(sk, "Surprise Attack", "-3"))}**. Nur in deinem Zug.""", icon="eye", farbe="rot")
    k("Frenzy", PASSIERT, "Raserei", "!", "nach der ersten Wunde", "Ich habe jemanden verwundet", """
Hast du selbst eine Wunde zugefügt, bist du ab der nächsten Statusphase für den Rest des Spiels:
- **Ungestüm** (Impetuous),
- ohne Deckungsabzug für Angreifer (Limited Cover),
- nicht mehr getarnt.""", icon="cc", farbe="rot")
    k("Impetuous", DRAN, "Ungestüm", "0", "Befehle nötig", "Was mache ich ohne Befehl?", """
Vor den Befehlen darfst du einmal gratis handeln:
- Bewegen mit Schlag, Schuss, Ausweichen oder nochmal Bewegen,
- oder Springen, Klettern, Berserk.

Dabei läufst du immer **voll** Richtung Feind.""", icon="move", farbe="orange")

    # Helfen und Technik
    for key in ("MediKit", "Paramedic"):
        if key in ausr or key in sk:
            teil(DRAN, "MediKit", key, "shield", "grün", "PH", "kurz · PH-Wurf des Freundes", "Ich verarzte einen Freund", "-", "KURZ", text=f"""
Ziel: eine bewusstlose Figur mit VITA.
- **Berühren:** kein Wurf von dir.
- **Aus der Ferne:** Schuss mit BS {bs} und den üblichen Abzügen.

Dann würfelt das Ziel auf **sein PH**. Erfolg: wieder wach. Misserfolg: **tot**.""")
            break
    gk = z(sk, "Gizmokit")
    if "GizmoKit" in ausr or gk:
        teil(DRAN, "GizmoKit", "GizmoKit", "shield", "grün", "PH", "kurz · PH-Wurf des Ziels", "Ich repariere einen Remote", "-", "KURZ", text=f"""
Ziel: eigene Figur mit **STR**.
- **Berühren:** kein Wurf von dir.
- **Aus der Ferne:** Schuss mit BS {bs} und den üblichen Abzügen.

Dann würfelt das Ziel auf sein PH{f" (hier **{gk[3:]}**)" if gk.startswith("PH=") else ""}. Erfolg: eine Wunde weg. Misserfolg: **eine Wunde mehr**.""")
    g("Deactivator", DRAN, "Entschärfen", f"≤{wip}", "kurz · WIP-Wurf", "Da liegt ein feindliches Gerät", f"""
Ziel: Mine, Repeater oder anderes Gerät des Gegners, in Sicht oder Kontrollzone. Keine Tarnmarker.
Reichweite: bis 8″ **{wip + 6}**, 8–16″ **{wip + 3}**, 16–24″ **{wip - 6}**. Erfolg: Gerät weg. Es kann in diesem Befehl noch auslösen.""", icon="reset", farbe="grün", badge="KURZ")
    g("Deployable Repeater", DRAN, "Repeater legen", "3", "Stück im Spiel", "Ich lege einen Repeater", """
Kurze Aktion „Gerät ablegen“. Er erweitert den Hackbereich deiner Hacker um **8″** um den Marker. Er hat STR 1.""", icon="reset", farbe="violett", badge="KURZ")
    g("Repeater", DRAN, "Repeater", "8″", "immer an", "Wozu mein Repeater?", """
Deine Hacker erreichen alles in **deiner** Kontrollzone (8″). Er läuft von selbst, außer du bist bewusstlos oder abgeschnitten.""", icon="reset", farbe="violett")
    g("Baggage", DRAN, "Nachschub", "8″", "Umkreis", "Ist ein Freund leergeschossen?", """
Eigene Figuren in deiner Kontrollzone füllen ihre Einweg-Waffen wieder auf: mit der Aktion „Nachladen“ oder von selbst in der Statusphase.""", icon="shield", farbe="grün")

    # Befehle und Team
    k("NCO", DRAN, "Unteroffizier", "+1", "Befehl vom Lieutenant", "Darf ich den Lt-Befehl nutzen?", """
Du darfst den besonderen Befehl des Lieutenants als taktischen Befehl selbst verwenden.""")
    k("Tactical Awareness", DRAN, "Taktikgespür", "+1", "eigener Befehl", "Habe ich einen Extra-Befehl?", """
Du bekommst **zusätzlich** einen taktischen Befehl, nur für dich (als Teamführer auch für das Fireteam).""")
    k("Chain of Command", PASSIERT, "Nachfolge", "✓", "du übernimmst", "Der Lieutenant fällt aus", """
Fällt der Lieutenant aus und du stehst noch, wirst **du** sofort Lieutenant. Die Armee bleibt regulär.""")
    k("Number 2", PASSIERT, "Stellvertreter", "✓", "du führst weiter", "Der Teamführer fällt aus", """
Im Fireteam: Fällt der Anführer aus, darfst du sofort neuer Anführer werden. Das Team bleibt bestehen.""")
    k("FT Master", DRAN, "Teammeister", "+2″", "oder alle regulär", "Was bringe ich dem Team?", f"""
Im Fireteam sind alle Mitglieder **regulär**. Sind sie es schon, darf das Team bis **10″** von dir entfernt sein.

Gilt für: {z(sk, "FT Master", "alle")}.""")
    k("Specialist Operative", DRAN, "Spezialist", "✓", "für Missionsziele", "Darf ich das Missionsziel bedienen?", """
In Missionen zählst du als **Spezialist**.""")
    k("Counterintelligence", PASSIERT, "Gegenspionage", "1", "Befehl statt mehr", "Der Gegner stört meine Befehle", """
Stört der Gegner eure Befehle mit einem Command-Token, verliert ihr nur **einen**. Gilt, solange du auf dem Tisch stehst.""")

    # Wahrnehmen und Schutz
    g("360º Visor", FEIND, "Rundumsicht", "360°", "Sichtfeld", "Sehe ich auch nach hinten?", "Du siehst **rundum**, nicht nur nach vorne.", icon="eye")
    for key in ("Multispectral Visor L1", "Multispectral Visor L2"):
        zeilen = ("| Mimetism (−3) | 0 |\n| Mimetism (−6) | −3 |" if key.endswith("1") else
                  "| Mimetism (−3) | 0 |\n| Mimetism (−6) | 0 |")
        g(key, DRAN, "Spezialvisier", "0" if key.endswith("2") else "+3", "gegen Tarnung und Rauch", "Das Ziel ist getarnt oder im Rauch", f"""
| Gegen | Dein Abzug |
|---|---|
{zeilen}

Du kannst auch **durch Rauch** sehen{", mit −6" if key.endswith("1") else " ohne Abzug"}.""", icon="eye")
    g("X Visor", DRAN, "Zielfernrohr", "+3", "auf weite Distanz", "Was bringt mein X Visor?", """
Reichweiten-Abzug **−3 wird 0**, **−6 wird −3**. Die Zahlen auf deinen Karten rechnen das schon ein, auch beim Entdecken.""", icon="eye")
    g("Biometric Visor", DRAN, "Gesichtsprüfung", "0", "Abzug gegen Verkleidete", "Ist das wirklich ein Freund?", """
Gegen Verkleidete (Impersonation-1) hast du keinen Abzug. Ihr Überraschungsangriff wirkt nicht, wenn du sie siehst.""", icon="eye")
    k("Combat Instinct", FEIND, "Kampfinstinkt", "0", "Überraschungsabzug", "Jemand überrascht mich", """
Du ignorierst den Abzug von **Überraschungsangriffen**. Schleichen hilft nicht gegen dich.""", icon="eye")
    k("Sixth Sense", FEIND, "Sechster Sinn", "360°", "gegen Angreifer", "Angriff von hinten", """
Auf Angreifer darfst du auch **außerhalb deiner Sicht** reagieren. Ausweichen und Reset haben dabei keine Abzüge.""", icon="eye")
    k("Stealth", DRAN, "Schleichen", "✓", "nur in deinem Zug", "Ich will unbemerkt näher", """
- Bei Bewegen oder Nichts reagiert nur, wer dich **sieht**.
- Vorsichtig bewegen geht auch in feindlichen Kontrollzonen und Hackbereichen.
- Nicht gegen Sixth Sense, Combat Instinct oder Minen. Nicht, wenn du markiert bist.""", icon="move", farbe="grün")
    k("Mimetism", FEIND, "Tarnanzug", m(z(sk, "Mimetism", "-3")), "für den Schützen", "Wie schwer bin ich zu treffen?", f"""
Wer auf dich schießt oder dich entdecken will, hat **{m(z(sk, "Mimetism", "-3"))}**. Im Nahkampf hilft das nicht.""", icon="eye", farbe="grün")
    g("Albedo", FEIND, "Albedo", m(z(ausr, "Albedo", "-6")), "für Visiere", "Jemand zielt mit Spezialvisier", f"""
Feinde mit Multispektralvisier oder Marksmanship haben **{m(z(ausr, "Albedo", "-6"))}**, wenn sie auf dich schießen oder dich entdecken wollen.""", icon="shield")
    g("Nanoscreen", FEIND, "Nanoschild", "−3", "für den Schützen", "Man schießt auf mich", """
Schützen haben **−3**, du rettest mit **+3**. Nicht im Nahkampf.""", icon="shield", farbe="grün")
    for key in list(ausr):
        if key.startswith("ECM"):
            art = "Hackerangriffe" if "Hacker" in key else "gelenkte Angriffe"
            g(key, FEIND, "Störsender", m(z(ausr, key)), f"gegen {art}", f"Es kommen {art}", f"""
Wer dich mit **{art}** angreift, hat **{m(z(ausr, key))}**.""", icon="shield", farbe="violett")
    g("TinBot: Firewall", FEIND, "TinBot Firewall", m(z(ausr, "TinBot: Firewall", "-3")), "für Hacker", "Jemand hackt mich", f"""
Hacker haben gegen dich **{m(z(ausr, "TinBot: Firewall", "-3"))}**, und du rettest mit **+3**. Im Fireteam gilt das für alle. Nicht, wenn du abgeschnitten oder bewusstlos bist.""", icon="shield", farbe="violett")
    bomb = z(ausr, "Bangbomb") or z(sk, "Bangbomb")
    if bomb:
        teil(FEIND, "Blendbombe", "Bangbomb", "dodge", "violett", m(bomb), "beim Ausweichen", "Hilft mir die Bangbomb?", text=f"""
Beim **Ausweichen** hast du **{m(bomb)}** gegen Angreifer, die du siehst oder die in 8″ sind. Nicht gegen Schablonenwaffen.""")
    dx = sk.get("Dodge") or []
    if dx:
        erkl = {"-3": "Dein Gegner hat −3 im Vergleich.", "+3": "Du hast +3 auf PH (schon eingerechnet).",
                "ARM +3": "Weichst du aus und wirst trotzdem getroffen, rettest du mit ARM +3."}
        zeilen = [f"- **{m(x)}:** " + erkl.get(x, f"Du weichst mit PH {x[3:]} aus (schon eingerechnet)." if x.startswith("PH=")
                  else "Nach dem Ausweichen darfst du weiter laufen als sonst (schon eingerechnet).") for x in dict.fromkeys(dx)]
        teil(FEIND, "Ausweich-Extra", "Dodge", "dodge", "violett", "+", "gilt beim Ausweichen", "Was kann ich beim Ausweichen extra?",
             text="\n".join(zeilen))
    k("Aerial", DRAN, "Flieger", "✓", "immer schwebend", "Was heißt Fliegen für mich?", """
- Du kannst nicht liegen und nicht vorsichtig bewegen.
- Niemand kann dich Base an Base binden, solange du wach bist.
- Heilen geht dann nur mit GizmoKit aus der Ferne.""", icon="jump", farbe="grün")

    # Wenn es dich trifft
    k("Immunity", PASSIERT, "Immunität", "✓", z(sk, "Immunity"), "Wirkt die Spezialmunition?", f"""
Gegen **{z(sk, "Immunity")}** gilt: Der Treffer zählt wie normale Munition, ohne Sonderwirkung. Bei einem Kritischen machst du den Zusatzwurf trotzdem. Nicht gegen Hackerangriffe.""", icon="shield", farbe="grün")
    k("Shasvastii", PASSIERT, "Shasvastii-Keim", "✓", "statt bewusstlos", "Ich gehe zu Boden", """
Statt bewusstlos wirst du auf Wunsch zum **Keim**. Er zählt während des Spiels weiter mit, am Spielende nicht. Shock-Munition tötet dich sofort.""", icon="shield", farbe="grün")
    k("Regeneration", PASSIERT, "Selbstheilung", f"≤{ph}", "Statusphase · PH-Wurf", "Kann ich mich selbst heilen?", f"""
In der Statusphase darfst du würfeln, auch bewusstlos: W20 ≤ **{ph}**.
- Erfolg: eine Wunde weg.
- Misserfolg: **eine Wunde mehr**.""", icon="shield", farbe="grün")
    k("Warhorse", PASSIERT, "Alter Haudegen", "✓", "bleibt einsatzbereit", "Der Lieutenant ist weg", """
- Du bleibst **regulär**, auch ohne Lieutenant und beim Rückzug.
- Du kannst nicht abgeschnitten (Isolated) werden.
- Schuss-Abzüge von Gegnern (BS Attack −X) wirken nicht.""", icon="shield")
    k("Tech-recovery", PASSIERT, "Technik-Neustart", f"≤{ph}", "PH-Wurf", "Ein GizmoKit trifft mich", f"""
Trifft dich ein eigenes GizmoKit, würfle W20 ≤ **{ph}**: Erfolg löscht Markierung, Festsetzen und Abschneiden. Nicht gegen Bewusstlosigkeit.""", icon="reset", farbe="grün")
    if "Transmutation" in sk:
        art = z(sk, "Transmutation")
        text = ("Du beginnst als **Keim**. Sagst du als erste Aktion eine Bewegung an oder weichst als Reaktion erfolgreich aus, "
                "wirst du zur ausgewachsenen Form." if "Hatching" in art else
                f"Deine Figur wechselt auf ein zweites Profil ({art}). Bedingung siehe Wiki.")
        teil(DRAN, "Verwandlung", "Transmutation", "reset", "violett", "!", art or "zweite Form", "Wann verwandle ich mich?", text=text)
