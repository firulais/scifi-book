#!/usr/bin/env python3
"""Erzeugt docs/zeitlinie.html. Texte für Leser, kein internes Konzept."""
from pathlib import Path

HTML = r'''<!DOCTYPE html>
<html lang="de" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Zeitlinie — Playable Books Human Sphere</title>
<link rel="stylesheet" href="assets/style.css">
<style>
.karten .karte h2{font-size:1.25rem}
table{border-collapse:collapse;width:100%}th,td{border:1px solid var(--linie);padding:.5rem;text-align:left;vertical-align:top}
</style>
</head>
<body>
<header>
<div class="kopf"><a class="marke" href="index.html">Playable Books Human Sphere</a>
<nav><a href="index.html">Start</a><a href="roman.html">1 Roman</a><a href="missionen.html">1 Missionen</a><a href="roman2.html">2 Roman</a><a href="missionen2.html">2 Missionen</a><a href="roman3.html">3 Roman</a><a href="missionen3.html">3 Missionen</a><a href="roman4.html">4 PanO</a><a href="roman4-aleph.html">4 ALEPH</a><a href="missionen4.html">4 Missionen</a><a href="roman5.html">5 PanO</a><a href="roman5-aleph.html">5 ALEPH</a><a href="missionen5.html">5 Missionen</a><a href="charaktere.html">Charaktere</a><a href="charaktere4.html">4 Charaktere</a><a href="charaktere5.html">5 Charaktere</a><a href="zeitlinie.html" class=aktiv>Zeitlinie</a><a href="hoerbuch.html">1 Hörbuch</a><a href="hoerbuch2.html">2 Hörbuch</a><a href="hoerbuch3.html">3 Hörbuch</a><a href="hoerbuch-shasvastii.html">Shas Hörbuch</a><a href="hoerbuch4.html">4 Hörbuch</a><a href="hoerbuch4-aleph.html">4 ALEPH Hörbuch</a><a href="hoerbuch5.html">5 Hörbuch</a><a href="hoerbuch5-aleph.html">5 ALEPH Hörbuch</a></nav>
<button id="thema" type="button" aria-label="Hell oder dunkel umschalten">Hell/Dunkel</button></div>
</header>
<main>
<p class="reihe">Infinity-Fan-Reihe · Autor: unclesrouge</p>
<h1>Zeitlinie</h1>
<p class="untertitel">Die großen Ereignisse der Human Sphere — und die Menschen, die darin leben, kämpfen, lieben und zahlen.</p>
<p>Von Paradiso bis Sandtrap: Kriege, Aufstände und Tore, die eine ganze Sphere verändern. Unsere Geschichten spielen mittendrin, in einem Hafen, auf einer Wüstenwelt, auf einem Schiff. Wer hier lebt, hat diese Ereignisse erlebt, ist danach geboren oder kennt sie als Befehl, Gerücht und Narbe.</p>
<h2>Die Human Sphere, Ereignis für Ereignis</h2>
<div class="karten"><section class="karte"><h2>1. Die Human Sphere entsteht</h2><p>Aus Machtblöcken werden PanOceania und Yu Jing, Kolonien wachsen, O-12 steht als Ordnung darüber. Ariadna strandet abgeschnitten auf Dawn, die Nomads leben auf Schiffen statt auf einem Planeten, Haqqislam hütet das Silk von Bourak und ALEPH wird zur Infrastruktur-KI der Sphere. Mit Cube und Resurrection wird Tod teuer statt endgültig — aber nie für alle gleich.</p></section><section class="karte"><h2>2. Kontakt und Krieg mit der Combined Army</h2><p>Die EI und ihre Combined Army treten in die Sphere ein, Paradiso wird Front. Shasvastii infiltrieren, statt offen zu marschieren, und die Angst vor Sepsoris läuft in jeder Akte mit.</p></section><section class="karte"><h2>3. Paradiso-Offensiven und Flamestrike</h2><p>Selbst im Krieg gegen die Combined Army bekriegen sich die menschlichen Mächte nebenbei um Inseln, Häfen und Einfluss. Die Nomads halten, was sie genommen haben. Menschliche Politik bleibt oft der eigentliche Gegner.</p></section><section class="karte"><h2>4. Strikezone Wotan</h2><p>Der Kampf um ein Sprungtor, Yu Jing gegen Nomads. Ein Tor, eine Akte — und kleine Menschen lösen Folgen aus, die größer sind als sie.</p></section><section class="karte"><h2>5. B4ckd00r, Treason, Defiant Truth</h2><p>Wahrheit gegen Befehl, Friendly Fire als Auslöser. Wer die Akte kennt, kennt nicht automatisch die Schuld.</p></section><section class="karte"><h2>6. Japanese Uprising</h2><p>Japan spaltet sich von Yu Jing ab, die JSA entsteht. Gründungsmythos und Wunde zugleich: Danach ist jede japanische Uniform eine Aussage, ob ihre Trägerin will oder nicht.</p></section><section class="karte"><h2>7. Third Offensive, Raveneye, Durgama</h2><p>Der Druck der Combined Army steigt, Berichte widersprechen sich, geheime Forschung läuft im Schatten der Front. Niemand kennt die ganze Lage.</p></section><section class="karte"><h2>8. Kurage, Asteroid Blues, Shattergrounds</h2><p>Weitere Krisen erschüttern die Sphere: Stationen, Tore und alte Rechnungen, die plötzlich wieder offen sind.</p></section><section class="karte"><h2>9. Gegenwart: Sandtrap und Shinju</h2><p>Neue Sektor-Armeen treten auf: Shindenbutai der JSA und Kestrel Colonial Force von PanOceania, beide auf Shinju. Hier, in dieser Gegenwart, spielen unsere Geschichten.</p></section></div>
<h2>Unsere Geschichten darin</h2>
<p>Band 1 spielt vor Band 2. Der Shasvastii-Track läuft gleichzeitig zu Band 1, Band 3 danach auf Nomads-Routen.</p>
<div class="karten"><section class="karte"><h2>Band 1 · Open or Burn — Porto Azul, Acontecimento</h2><p>Ein Hafen im Regen, klein genug, dass ein warmer Container Geschichte macht. <a href="charaktere.html#figur-1">Mara Voss</a>, <a href="charaktere.html#figur-2">Denis Adeyemi</a> und <a href="charaktere.html#figur-3">Lina Park</a> kennen den großen Krieg als Ausbildung, Dienstgerücht und Akte. Wer einen Cube hat, stirbt anders als <a href="charaktere.html#figur-10">Yara Solano</a> und ihr Kind.</p><p><a href="roman.html">Roman lesen</a></p></section><section class="karte"><h2>Band 1 · Shasvastii-Track — dieselben Tage, andere Seite</h2><p>Gleichzeitig mit Band 1, nicht danach. <a href="charaktere.html#figur-6">Sshae</a>, <a href="charaktere.html#figur-7">Vorn</a>, <a href="charaktere.html#figur-8">Ithil</a> und <a href="charaktere.html#figur-9">Othae</a> erleben Porto Azul als Bergung und Samenwache. Für sie ist der Krieg kein Ereignis, sondern Alltag und Beruf.</p><p><a href="roman-shasvastii.html">Roman lesen</a></p></section><section class="karte"><h2>Band 2 · Paper Flag — Shinju, Shindenbutai und Kestrel</h2><p>Nach Band 1, auf Shinju. Mara wird befohlen, nicht eingeladen, und bringt Porto Azul mit. <a href="charaktere.html#figur-47">Akari Tanabe</a>, <a href="charaktere.html#figur-48">Daichi Mori</a> und <a href="charaktere.html#figur-49">Yuna Kisaragi</a> haben den Uprising selbst erlebt, jeder anders; für <a href="charaktere.html#figur-50">Shohei Iwata</a>, <a href="charaktere.html#figur-51">Rin Hoshino</a> und <a href="charaktere.html#figur-52">Kenjiro Sato</a> ist er Familie, Schule und Hof. <a href="charaktere.html#figur-55">Vivian Cross</a> führt Kestrel über Mara, <a href="charaktere.html#figur-56">Noah Bennett</a> klärt für sie auf.</p><p><a href="roman2.html">Roman lesen</a></p></section><section class="karte"><h2>Band 3 · Two Lieutenants — La Vuelta, Mario und die Liste</h2><p>Danach, auf Nomads-Routen. Ein Schiff statt Planet: Bakunin, Corregidor und Tunguska als drei Kulturen in einem Rumpf. Wotan und B4ckd00r sind für Nomads erlebte Geschichte — Tore, Daten und Verrat als Währung. <a href="charaktere.html#figur-57">Mario Quintana</a> fehlt, seine Liste hat zwei Lieutenants. <a href="charaktere.html#figur-58">Elena Quintana</a>, <a href="charaktere.html#figur-59">Lucia Ferrer</a>, <a href="charaktere.html#figur-66">Tobias Rehn</a> und <a href="charaktere.html#figur-72">Ruth Kaminski</a> zahlen den Preis. <a href="charaktere.html#figur-10">Yara Solano</a> aus Band 1 ist die Tür: Wer in Porto Azul überlebt hat, schuldet den Nomads etwas.</p><p><a href="roman3.html">Roman lesen</a></p></section></div>
<h2>Wer was erlebt hat</h2>
<p>Wo unsere Menschen die großen Ereignisse erlebt haben — dabei, danach geboren oder nur als Akte gelesen. Namen führen zu ihrem Profil.</p>
<table><thead><tr><th>Menschen</th><th>Erlebt als</th><th>Was es heute bedeutet</th></tr></thead><tbody><tr><td><a href="charaktere.html#figur-1">Mara Voss</a> · <a href="charaktere.html#figur-2">Denis Adeyemi</a> · <a href="charaktere.html#figur-3">Lina Park</a></td><td>Paradiso-Krieg als Ausbildung und Dienstgerücht, Uprising als Nachrichtenlage</td><td>Befehlskette, ALEPH-Audit, Cube-Frage bei jedem Toten</td></tr><tr><td><a href="charaktere.html#figur-6">Sshae</a> · <a href="charaktere.html#figur-7">Vorn</a> · <a href="charaktere.html#figur-8">Ithil</a> · <a href="charaktere.html#figur-9">Othae</a></td><td>Krieg als Alltag, Infiltration als Beruf</td><td>Samen vor Menschen verstecken; Ithil kennt nur Tarnung als Kindheit</td></tr><tr><td><a href="charaktere.html#figur-47">Akari Tanabe</a> · <a href="charaktere.html#figur-48">Daichi Mori</a> · <a href="charaktere.html#figur-49">Yuna Kisaragi</a></td><td>Uprising selbst erlebt, jeder anders</td><td>Papierflagge als Eid und als Falle</td></tr><tr><td><a href="charaktere.html#figur-50">Shohei Iwata</a> · <a href="charaktere.html#figur-51">Rin Hoshino</a> · <a href="charaktere.html#figur-52">Kenjiro Sato</a></td><td>Uprising als Familie, Schule, Hof</td><td>Shinju als Zuhause, nicht als Posten</td></tr><tr><td><a href="charaktere.html#figur-55">Vivian Cross</a> · <a href="charaktere.html#figur-56">Noah Bennett</a></td><td>Neue Sektor-Armee Kestrel auf Shinju</td><td>Mara als Werkzeug, das man benutzt und ablegt</td></tr><tr><td><a href="charaktere.html#figur-57">Mario Quintana</a> · <a href="charaktere.html#figur-58">Elena Quintana</a> · <a href="charaktere.html#figur-59">Lucia Ferrer</a> · <a href="charaktere.html#figur-66">Tobias Rehn</a> · <a href="charaktere.html#figur-72">Ruth Kaminski</a></td><td>Wotan und B4ckd00r: Tore und Daten</td><td>Liste mit zwei Befehlen, Schiff als Familie und Firma</td></tr><tr><td><a href="charaktere.html#figur-14">Claire Vasseur</a> · <a href="charaktere.html#figur-46">ALEPH-Auditinstanz A-12</a></td><td>O-12-Ordnung über den Blöcken, Audit als Waffe</td><td>Niemand ist unbeobachtet, auch nicht die Guten</td></tr></tbody></table>
</main>
<footer>
<p>Gratis, inoffizieller Fan-Artikel. Eigener Text, eigene Figuren, eigene Bilder.
Keine offiziellen Logos, Artworks oder Regeltexte. Nicht von Corvus Belli herausgegeben oder geprüft.</p>
</footer>
<script src="assets/app.js"></script>
</body>
</html>
'''

def main():
    ziel = Path(__file__).resolve().parent.parent / "pages-upload" / "docs" / "zeitlinie.html"
    ziel.write_text(HTML, encoding="utf-8")
    print(ziel)

if __name__ == "__main__":
    main()
