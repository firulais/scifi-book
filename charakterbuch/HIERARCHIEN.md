# Hierarchien

Quelle für die Seite „Hierarchien“ und für „Umfeld“ auf den Charakterkarten
(gebaut von `tools/baue_hierarchien.py`). Nummern = Nummern im Charakterbuch.

- `## kurzname | Titel | Band` beginnt eine Kette, darunter ein Satz dazu.
- `- 31 | Satz` eine Figur, zwei Leerzeichen Einrückung je Stufe darunter.
- `- @Amt | Satz` eine Stelle ohne Figur.
- `- +Überschrift: 73-78, 80` eine zugeklappte Gruppe.
- `~ 4 40 | Satz` Querverbindung zwischen zwei Figuren.
- `! 1 | Satz` spätere Wendung, zugeklappt mit Warnung.

Die erste Kette, in der eine Figur steht, ist ihre Hauptkette.

## porto-azul | Befehlskette Porto Azul | 1
PanOceania, von der Regierung bis zum Team im Hafen.

- @Regierung | Hier fallen die politischen Entscheidungen.
  - @Oberkommando | Es führt die Streitkräfte im Auftrag der Regierung.
    - @Generalstab | Er plant und vergibt die Kommandos.
      - 32 | Sie will, dass der Bereich ruhig bleibt.
        - 31 | Sie gibt den Druck weiter und bestimmt, was in die Berichte kommt.
          - 4 | Er ist der Chef vor Ort und weiß mehr, als er sagt.
            - 1 | Sie führt das Team im Einsatz.
              - 2 | Er ist der Hacker und schreibt mit, was geschieht.
                - 3 | Sie ist die Jüngste und will dazugehören.
              - +Verstärkungen im Team: 73-78, 80-82, 84-90, 92, 93, 96-106, 108-110, 119-122, 126, 128, 130-132, 168-170
~ 4 40 | Baltasar Coelho, der Hafenmeister, schuldet Hauptmann Ibarra einen Gefallen.
~ 1 5 | Tomas ist Maras kranker Bruder. Sie will ihn retten, er will selbst entscheiden.
~ 1 17 | Selin, die Ärztin, stand Mara einmal nahe.
~ 31 39 | Die Bürgermeisterin Graciela Prado bittet Oberst Braga, ihre Stadt aus den Berichten herauszuhalten.
~ 32 35 | Die Botschafterin Amara Diallo warnt Generalin Andrade, dass man den Hafen beobachtet.
~ 32 46 | Generalin Andrade lässt alle Beteiligten vom künstlichen Prüfer A-12 überprüfen.
~ 2 18 | Aisha ist Denis' Frau und arbeitet nachts in der Klinik.
~ 3 19 | June ist Linas Freundin und wartet zu Hause auf sie.
! 1 | Ab Band 2 wird Mara an die Kestrel-Truppe ausgeliehen.
! 1 | Ab Band 4 kündigt Mara. Denis führt dann das Team.
! 1 | Ab Band 5 ist Hauptmannin Hedda Lindqvist ihre Vorgesetzte.

## stadt | Porto Azul: Rathaus und Hafen | 1
Die Stadt, in der alles beginnt. Hier gilt kein militärischer Rang.

- @Wähler und Stadtrat | Sie haben die Bürgermeisterin ins Amt gebracht.
  - 39 | Sie ist die Bürgermeisterin und steht zwischen Stadt und Militär.
    - 40 | Er leitet den Hafen.
      - 21 | Sie fährt den Kran und spricht für die Arbeiter.
        - 22 | Er ist Elektriker und kümmert sich um die Wasseranlage.
          - 25 | Er arbeitet im Hafen.
        - 24 | Er ist ein junger Arbeiter im Hafen.
        - 29 | Er arbeitet im Hafen und braucht die Klinik.
      - 12 | Er arbeitet beim Zoll.
        - 13 | Sie ist Ruis Frau und wird bedroht.
~ 26 13 | Emil Kovac überbringt Ana eine Drohung, weil er Schulden hat.
~ 28 24 | Petra Lind ermittelt und braucht Jonas Feld als Zeugen.
~ 30 14 | Rafael Couto wartet am Hafen, und Claire Vasseur nimmt sich seiner an.

## klinik | Klinik und Ärzte | 1
Wer in Porto Azul und darüber hinaus die Kranken versorgt.

- 36 | Sie leitet ein Netz von Kliniken.
  - 41 | Sie leitet die Klinik von Porto Azul.
    - 17 | Sie ist Ärztin und nimmt auch Menschen ohne Geld auf.
      - 18 | Sie ist Krankenschwester im Nachtdienst.
    - 20 | Sie behandelt Tomas als Physiotherapeutin.
  - 15 | Er ist Arzt in einer Klinik, die nicht nach Namen fragt.
    - 27 | Er hilft in der Klinik.
~ 44 36 | Omar Selim handelt mit Silk, dem wichtigsten Rohstoff, und arbeitet mit Dr. al-Rashid.
~ 41 39 | Die Klinikleiterin Dr. Rocha ist auf die Bürgermeisterin Graciela Prado angewiesen.

## o12 | O-12, die Weltversammlung | 1
O-12 beobachtet, ob sich die Mächte an die Regeln halten.

- @Rat von O-12 | Er vertritt die Mitgliedsstaaten.
  - 35 | Sie ist die Botschafterin und meldet ihre Sorge.
    - 14 | Sie beobachtet vor Ort, vor allem Mara.
~ 14 1 | Claire Vasseur beobachtet Mara und warnt manchmal zu spät.

## shasvastii | Die Shasvastii | 1
Ein fremdes Volk im Dienst der Combined Army. Seine Zelle arbeitet verdeckt im Hafen.

- 45 | Die EI ist die fremde Intelligenz an der Spitze.
  - @Combined Army | Die vereinte Armee der fremden Völker.
    - 34 | Er verbindet die Zelle mit dem Militär und setzt sie unter Druck.
      - 33 | Er spricht für die Zelle.
        - 6 | Sie führt das Bergungsteam.
          - 7 | Er ist der Späher.
          - 8 | Sie ist die junge Beobachterin.
          - 9 | Er bewacht die Samen, aus denen neue Shasvastii entstehen.
          - +Verstärkungen der Zelle: 79, 83, 91, 94, 95, 107, 111-118, 123-125, 127, 129, 133-135, 137
~ 9 8 | Othae beschützt Ithil wie eine Tochter.
~ 6 1 | Sshae und Mara stehen auf verschiedenen Seiten und haben doch ein ähnliches Problem: Sie tragen Verantwortung für ihre Leute.

## jsa | Shindenbutai, die Japaner | 2
Japan hat sich von Yu Jing gelöst. Diese Einheit schützt Siedler auf Shinju.

- @Kaiser | Er steht an der Spitze des neuen Japan.
  - @Kaiserhof | Hier werden die Wünsche des Kaisers zu Befehlen.
    - @Generalstab | Er führt die Armee.
      - 47 | Sie ist die Kommandantin der Shindenbutai.
        - 48 | Er ist der Sergeant und führt einen Trupp.
          - 50 | Er ist Bauer und Reservist.
          - +Gedenkliste: 184-186
        - 49 | Sie ist die erfahrene Veteranin.
          - 51 | Sie ist die Aufklärerin.
        - 54 | Sie ist die Ärztin und hilft Verwundeten beider Seiten.
        - 23 | Sie ist die Technikerin.
        - +Verstärkungen: 143, 145-150, 152-158, 160, 162
        - +Gedenkliste: 182, 183
    - 52 | Er gehört zur Leibgarde des Kaisers.
    - 53 | Sie beobachtet für die Militärpolizei, auch die eigene Kommandantin.
~ 53 1 | Reiko Amamiya legt eine Akte über Mara an.
~ 51 3 | Rin Hoshino und Lina Park stehen einander gegenüber, jede auf ihrer Seite.
~ 179 50 | Akiko Iwata bewirtschaftet das Feld, auf dem auch Shohei Iwata zu Hause ist.
~ 180 50 | Sora ist der Enkel der Iwatas.
! 179 | Ab Band 2, Mission 5, vertritt Akiko den toten Shohei im Team.

## kestrel | Die Kestrel-Truppe | 2
Eine Truppe von PanOceania für die Kolonien. Mara wird ihr zugeteilt.

- @Oberkommando | Es führt die Streitkräfte im Auftrag der Regierung.
  - 32 | Sie steht auch über dieser Truppe.
    - 55 | Die Oberstin führt die Kestrel vor Ort.
      - 1 | Sie führt ihr altes Team jetzt unter Oberstin Cross.
        - 2 | Er geht mit.
        - 3 | Sie geht mit.
        - +Verstärkungen: 136, 138-142, 144, 151, 159, 161, 163, 164
      - 56 | Er ist der Aufklärer der Kestrel und meldet an Mara.
~ 55 1 | Cross setzt Mara ein, weil sie mit schwierigen Leuten kann.

## vuelta | Die La Vuelta, das Nomaden-Schiff | 3
Die Nomaden leben auf Raumschiffen. An Bord zählt das Schiff, nicht der Rang von außen.

- @Schiffsrat | Er entscheidet für das ganze Schiff.
  - 38 | Sie ist die Kapitänin.
    - 59 | Sie führt die erste Gruppe.
      - 60 | Er ist Soldat.
      - 61 | Sie ist Soldatin.
      - 62 | Er ist Scharfschütze.
      - 63 | Sie ist Soldatin in schwerer Rüstung.
      - 64 | Er ist der Hacker.
      - 65 | Sie ist die Heilerin.
    - 66 | Er führt die zweite Gruppe.
      - 67 | Er ist ein junger Soldat.
      - 68 | Sie ist Soldatin.
      - 69 | Sie ist Agentin mit Tarnumhang.
      - 70 | Er kämpft mit der Kraft seiner Gedanken.
      - 71 | Sie kämpft mit einem Tarngerät.
    - 72 | Sie ist Scharfschützin und steht für sich.
    - 57 | Er ist der Quartiermeister und führt die Listen.
    - 58 | Sie kocht und versorgt Wunden, ganz ohne Rang.
    - +Weitere Besatzung: 165-167
    - +Familien und Kinder an Bord: 10, 11, 192, 193, 195, 196
    - +Gedenkliste: 197
~ 57 58 | Mario und Elena Quintana halten das Leben an Bord zusammen.
~ 11 10 | Noa ist Yaras Kind.
~ 197 196 | Fjodor Lenkov und Funmi Okafor stehen als Namen auf den Gedenk- und Aktenlisten.

## tunguska | Das Prüfteam aus Tunguska | 3
Es kommt an Bord, um Schulden und Akten zu prüfen.

- @Dmitri Kholod | Er ist nur als Stimme zu hören und zahlt.
  - 198 | Sie ist die Prüferin und leitet das Team.
    - 199 | Er sorgt für die Sicherheit.
    - 200 | Er ist der Techniker.
    - 201 | Er ist der Scharfschütze.
  - 194 | Er war Wartungstechniker und hat Zeiten verkauft.
~ 64 198 | Nulo hat Schulden bei Tunguska.

## aleph | ALEPH, die Sondereinheit | 4
ALEPH ist die künstliche Intelligenz, die fast alles verwaltet. Dieses Team greift für sie ein.

- @ALEPH | Die künstliche Intelligenz steht an der Spitze.
  - 171 | Sie führt das Team.
    - 172 | Er ist der Aufklärer.
    - 173 | Sie ist Ärztin und Ingenieurin.
      - 174 | Der Kampfroboter hat eine eigene Stimme und gehört zum Team.
    - 175 | Er verbindet das Team mit anderen und schreibt die Berichte.
  - 46 | Dieser künstliche Prüfer kontrolliert Menschen und Befehle.
~ 171 1 | Sela Armitage und Mara stehen einander gegenüber und verstehen sich doch.

## garde | Lizenzrat und Garde | 5
Wer entscheidet, wessen gespeichertes Leben zurückkehren darf.

- @Lizenzrat der Kirche | Er vergibt die Erlaubnis zur Rückkehr.
  - 203 | Sie bildet die Swiss Guard aus.
    - 1 | Sie dient nun in der Garde.
      - 2 | Er steht unter dem Schutz der Garde.
      - 176 | Er ist Rekrut.
  - 202 | Er ist Arzt und Beobachter. Befehle gibt er nicht, er bezeugt.
  - 177 | Sie ist die Archivarin und prüft jeden Stempel.
~ 178 177 | Caspar Roux verkauft Plätze auf der Warteliste, die Noemi Sartor in keiner Akte findet.
~ 202 19 | Pater Benedikt sorgt dafür, dass June als Angehörige gehört wird.

## rand | Am Rand der Geschichte | 1
Menschen ohne feste Befehlskette, die trotzdem dazugehören.

- +Händler und Geheimdienste: 16, 37, 178, 190, 191
- +Verbündete: 42, 43
- +Siedler von Shinju: 179-181, 187-189
- +Im Hafen und in der Klinik: 5, 19, 26, 28, 30, 44
~ 37 16 | Zhou Wei beobachtet Mei-Lin Zhao für die Staatssicherheit von Yu Jing.
~ 191 190 | Silas Vane bezahlt den Söldner Viktor Orlov.
~ 42 1 | Fiona MacAllister aus Ariadna ist Maras Verbündete.
~ 43 6 | Die Tohaa Tsaeli ist eine Feindin der Shasvastii.
~ 16 1 | Mei-Lin Zhao macht Geschäfte, auch mit Mara.
