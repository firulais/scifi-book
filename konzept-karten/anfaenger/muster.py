import os,re
here=os.path.dirname(os.path.abspath(__file__))
src=open(here+'/../profi/muster.py').read()
src=src.split("html=f'<!doctype")[0].replace("os.path.abspath(__file__)","here+'/x'")
exec(src)
css+='''.learn .e{background:#fff;border-left:2.5mm solid var(--c);padding:2.5mm 3.5mm;margin-top:2.5mm;font-size:14pt;line-height:1.3}
.e h3{display:flex;align-items:center;gap:2mm;color:var(--c);font-size:15.5pt;text-transform:uppercase;margin-bottom:1mm}.e p{margin-top:1mm}
.e .bsp{background:#e3f4fc;padding:1.5mm 2mm;font-size:13pt}'''
B,G,R,V,O,T,Gr='#0b6f9a','#1b8f55','#c62f2f','#7a50b0','#a85a12','#0b7fa8','#64727f'
def e(c,title,text,bsp='',i=None):
    return f'<div class="e" style="--c:{c}"><h3>{ic(i,s=7) if i else ""}{title}</h3>{text}'+(f'<p class="bsp"><b>Beispiel:</b> {bsp}</p>' if bsp else '')+'</div>'
pages=[
('So läuft dein Zug','Lernseite 1',[
 e(B,'Befehle','Jede deiner regulären Figuren legt pro Zug 1 Befehl in einen gemeinsamen Topf. Jede Figur darf daraus nehmen, auch mehrmals. Mara hat als Lieutenant zusätzlich 1 eigenen.'),
 e(B,'Aktivieren','Du nimmst 1 Befehl und wählst eine Figur. Sie macht <b>2 kurze Aktionen</b> oder <b>1 lange</b>.','Bewegen, dann Schießen.'),
 e(R,'Der Gegner reagiert','Sieht dich ein Feind oder bist du nah an ihm (20 cm), darf er reagieren. Das heißt ARO und kostet ihn keinen Befehl.'),
 e(Gr,'Die Grenze','Pro Befehl höchstens eine Aktion aus Schießen, Nahkampf, Ausweichen, Reset.')]),
('Würfeln','Lernseite 2',[
 e(B,'Die eine Regel','Würfle mit dem W20. <b>Gleich oder kleiner</b> als deine Zahl ist ein Erfolg.','Deine Zahl ist 15. Die 4 und die 15 sind Erfolge, die 16 nicht.'),
 e(R,'Vergleichswurf','Handelt ihr gegeneinander, würfeln beide. Nur Erfolge zählen. Der höhere Erfolg streicht den niedrigeren.','Du hast 11, er hat 7: Du gewinnst.'),
 e(V,'Kritisch','Du würfelst <b>genau deine Zahl</b>: Das schlägt jeden normalen Wurf, und das Ziel muss einen Rettungswurf mehr machen. Haben beide einen Kritischen, passiert nichts.'),
 e(Gr,'Plus und Minus','Entfernung und Deckung ändern deine Zahl. Auf der Karte ist die Entfernung schon eingerechnet. Ziel in Deckung: selbst noch −3 rechnen.')]),
('Deine Werte','Lernseite 3',[
 e(B,'MOV 10-10','So weit gehst du: erste Bewegung 10 cm, zweite 10 cm.'),
 e(R,'BS 12 · CC 13','BS ist Schießen, CC ist Nahkampf. Höher ist besser.'),
 e(V,'PH 10 · WIP 12','PH ist dein Körper (Ausweichen). WIP ist dein Kopf (Entdecken, Reset, Nerven behalten).'),
 e(O,'ARM 1 · BTS 0','ARM schützt gegen Kugeln, BTS gegen Hacker und Spezialmunition.'),
 e(Gr,'VITA 1 · S 2','VITA: so viele Wunden bis bewusstlos. Eine Wunde mehr und du bist tot. S ist die Größe deiner Figur.')]),
('Bewegen und Deckung','Lernseite 4',[
 e(G,'Bewegen','Miss bis zu 10 cm und stelle die Figur hin. Du darfst zweimal bewegen.',i='move'),
 e(B,'Deckung','Berührst du Gelände, das dich teilweise verdeckt, hast du Deckung: Der Schütze hat −3, du rettest mit +3.',i='shield'),
 e(Gr,'Hinlegen','Zu Beginn oder Ende einer Bewegung darfst du dich hinlegen oder aufstehen. Liegend gehst du nur halb so weit. Liegen allein ist keine Deckung.'),
 e(G,'Springen und Klettern','Lange Aktionen: Sie brauchen den ganzen Befehl. Bis 15 cm, ohne Wurf.',i='jump')]),
('Deine Aktionen','Lernseite 5',[
 e(R,'Schießen','Du musst das Ziel sehen. Miss die Entfernung, lies die Zahl im Balken auf Karte 1 ab, würfle 3 Würfel mit dem Gewehr.','Ziel auf 30 cm: Zahl 15. In Deckung: 12.',i='shoot'),
 e(T,'Entdecken','Deckt einen getarnten Marker auf. Bis 20 cm würfelst du gegen 15, bis 80 cm gegen 12.',i='eye'),
 e(V,'Ausweichen','Wurf gegen 10 (PH). Schaffst du ihn, entgehst du dem Angriff und darfst 5 cm rücken.',i='dodge'),
 e(O,'Nahkampf','Nur wenn sich die Bases berühren. Wurf gegen 13.',i='cc'),
 e(Gr,'Nichts','Du tust nichts. Manchmal ist stehen bleiben richtig.',i='idle')]),
('Wenn der Feind handelt','Lernseite 6',[
 e(R,'Zurückschießen','Meist nur 1 Würfel. Gewinnst du den Vergleich, trifft er dich nicht.',i='shoot'),
 e(V,'Ausweichen','Die sichere Wahl, wenn deine Zahl beim Schießen schlecht ist.',i='dodge'),
 e(T,'Reset','Wurf gegen 12 (WIP). Hilft gegen Hacker.',i='reset'),
 e(R,'Unterdrückungsfeuer','Lange Aktion in deinem Zug. Danach reagierst du mit 3 Würfeln, Gegner bis 60 cm haben −3. Es endet, sobald du selbst einen Befehl nutzt, anders reagierst oder die Nerven verlierst.',i='supp')]),
('Du wirst getroffen','Lernseite 7',[
 e(R,'1. Rettungswurf','Pro Treffer 1 W20. Deine Zahl ist <b>Waffenstärke (PS) + ARM</b>, in Deckung +3. Gleich oder kleiner: nichts passiert.','Gewehr PS 7 + ARM 1 = 8. Eine 8 rettet, eine 9 verwundet.'),
 e(O,'2. Wunde','Mara hat VITA 1. Eine Wunde: bewusstlos. Zwei: tot.'),
 e(V,'3. Nerven (Guts Roll)','Hast du den Angriff überstanden, würfle am Ende des Befehls gegen WIP 12. Erfolg: Du bleibst stehen. Misserfolg: Du weichst bis 5 cm aus der Sicht oder in Deckung. Geht beides nicht, legst du dich hin.')]),
('Ein ganzer Befehl','Lernseite 8',[
 e(B,'1. Bewegen','Mara geht 10 cm an eine Mauer. Jetzt hat sie Deckung.',i='move'),
 e(R,'2. Schießen','Der Feind steht 30 cm entfernt, offen. Maras Zahl: 15. Er schießt zurück, seine Zahl ist 9.',i='shoot'),
 e(V,'3. Würfeln','Mara: <b>4, 11, 17</b>. Er: <b>7</b>.<p>Die 17 ist daneben. Seine 7 streicht ihre 4. Ihre 11 ist höher als seine 7: <b>1 Treffer</b>, er trifft nicht.</p>'),
 e(O,'4. Er rettet','PS 7 + ARM 1 = 8. Er würfelt 12: eine Wunde. Bei VITA 1 ist er bewusstlos.')]),
('Mara spielen','Lernseite 9',[
 e(B,'Dein Auftrag','Halte Stellung an Deckung. Decke Denis, er öffnet die Ziele. Spezialistin ist Mara nicht.'),
 e(G,'Gute erste Befehle','Bewegen + Schießen. Bewegen + Bewegen. Entdecken + Schießen.'),
 e(R,'Wenn Mara fällt','In deinem nächsten Zug gibt es keinen gemeinsamen Befehlstopf: Jede Figur nutzt nur ihren eigenen Befehl. Am Zugende wird ein neuer Lieutenant bestimmt.'),
 e(V,'Wer sie ist','Sie führt und hält stand. Ihre Schwäche: Sie kann niemanden zurücklassen.<p><i>Kein Tod ohne Namen.</i></p>')])]
learn=''.join('<section class="card learn">'+head(t,s,str(n+4))+''.join(x)+'</section>' for n,(t,s,x) in enumerate(pages))
p1=c1.replace('>1/3<','>1<');p2=c2.replace('>2/3<','>2<');p3=c3.replace('>3/3<','>3<')
os.chdir(here)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.set_content(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{p1}{p2}{p3}{learn}')
    print('Überlauf:',g.evaluate("[...document.querySelectorAll('.card')].map((c,i)=>[i+1,[...c.children].some(x=>x.getBoundingClientRect().bottom>c.getBoundingClientRect().bottom-8)]).filter(a=>a[1]).map(a=>a[0])"))
    g.pdf(path='Mara-Voss-Anfaenger.pdf',prefer_css_page_size=True,print_background=True); b.close()
