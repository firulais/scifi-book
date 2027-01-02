

const wurzel=document.documentElement;
const gespeichert=localStorage.getItem('dwc-thema');
if(gespeichert)wurzel.dataset.theme=gespeichert;
document.getElementById('thema').addEventListener('click',()=>{
  wurzel.dataset.theme=wurzel.dataset.theme==='dark'?'light':'dark';
  localStorage.setItem('dwc-thema',wurzel.dataset.theme);});
function oeffne(id){
  const ziel=document.getElementById(id); if(!ziel)return;
  let el=ziel; while(el){ if(el.tagName==='DETAILS')el.open=true; el=el.parentElement; }
  ziel.scrollIntoView({behavior:'smooth',block:'start'});
  localStorage.setItem('dwc-abschnitt',id);
}
document.querySelectorAll('a[data-abschnitt]').forEach(a=>{
  a.addEventListener('click',e=>{e.preventDefault();oeffne(a.dataset.abschnitt);
    history.replaceState(null,'','#'+a.dataset.abschnitt);});});
if(location.hash)oeffne(location.hash.slice(1));
else{const letzte=localStorage.getItem('dwc-abschnitt');
  const knopf=document.getElementById('weiterlesen');
  if(letzte&&knopf){knopf.hidden=false;knopf.addEventListener('click',()=>oeffne(letzte));}}
document.querySelectorAll('[data-zustand]').forEach(feld=>{
  const schluessel='dwc-zustand-'+feld.dataset.zustand;
  feld.value=localStorage.getItem(schluessel)||'';
  feld.addEventListener('input',()=>localStorage.setItem(schluessel,feld.value));});
const suche=document.getElementById('suche'), fraktion=document.getElementById('fraktion');
function filtern(){
  const q=(suche?.value||'').toLowerCase(), f=fraktion?.value||'';
  const b=document.querySelector('.bandfilter [aria-pressed=true]')?.dataset.band||'';
  document.querySelectorAll('[data-figur]').forEach(el=>{
    el.style.display=(!q||el.dataset.figur.includes(q))&&(!f||el.dataset.fraktion===f)&&(!b||(el.dataset.baende||'').split(' ').includes(b))?'':'none';});
  const z=document.getElementById('treffer');
  if(z)z.textContent=[...document.querySelectorAll('[data-figur]')].filter(e=>e.style.display!=='none').length+' Charaktere';
}
document.querySelectorAll('.bandfilter button').forEach(k=>k.addEventListener('click',()=>{
  document.querySelectorAll('.bandfilter button').forEach(x=>x.setAttribute('aria-pressed',x===k));filtern();}));
suche?.addEventListener('input',filtern); fraktion?.addEventListener('change',filtern); filtern();
// Lightbox: Bild antippen zeigt es bildschirmfüllend, wie heute üblich.
(function(){
  const box=document.createElement('div');box.id='lightbox';
  box.innerHTML='<button type="button" class="lb-knopf" id="lb-zu" aria-label="Schließen">×</button>'
    +'<button type="button" class="lb-knopf" id="lb-zurueck" aria-label="Vorheriges Bild">‹</button>'
    +'<figure><img alt=""><figcaption></figcaption></figure>'
    +'<button type="button" class="lb-knopf" id="lb-weiter" aria-label="Nächstes Bild">›</button>';
  document.body.appendChild(box);
  const gross=box.querySelector('img'), text=box.querySelector('figcaption');
  let bilder=[], index=0;
  function zeigen(){
    gross.src=bilder[index].src; gross.alt=bilder[index].alt||'';
    const cap=bilder[index].closest('figure')?.querySelector('figcaption');
    text.textContent=cap?cap.textContent:(bilder[index].alt||'');
    box.querySelector('#lb-zurueck').style.visibility=bilder.length>1?'visible':'hidden';
    box.querySelector('#lb-weiter').style.visibility=bilder.length>1?'visible':'hidden';
  }
  function oeffnen(bild){
    const gruppe=bild.closest('.drei-bilder,.drei-bilder-roman,details,main,body');
    bilder=[...(gruppe||document).querySelectorAll('img')].filter(b=>b.src&&!b.closest('#lightbox'));
    index=Math.max(0,bilder.indexOf(bild));
    zeigen(); box.classList.add('offen'); document.body.style.overflow='hidden';
  }
  function schliessen(){box.classList.remove('offen');document.body.style.overflow='';}
  document.addEventListener('click',e=>{
    if(e.target.closest('#lightbox .lb-knopf'))return;
    const bild=e.target.closest('img');
    if(bild&&!bild.closest('#lightbox')&&!bild.closest('.chip,.lk-rund,.kf')){oeffnen(bild);return;}
    if(e.target===box||e.target===gross)schliessen();
  });
  box.querySelector('#lb-zu').addEventListener('click',e=>{e.preventDefault();e.stopPropagation();schliessen();});
  box.querySelector('#lb-zurueck').addEventListener('click',e=>{e.preventDefault();e.stopPropagation();index=(index-1+bilder.length)%bilder.length;zeigen();});
  box.querySelector('#lb-weiter').addEventListener('click',e=>{e.preventDefault();e.stopPropagation();index=(index+1)%bilder.length;zeigen();});
  document.addEventListener('keydown',e=>{
    if(!box.classList.contains('offen'))return;
    if(e.key==='Escape')schliessen();
    if(e.key==='ArrowLeft')box.querySelector('#lb-zurueck').click();
    if(e.key==='ArrowRight')box.querySelector('#lb-weiter').click();
  });
  let startX=null;
  box.addEventListener('touchstart',e=>startX=e.touches[0].clientX,{passive:true});
  box.addEventListener('touchend',e=>{
    if(e.target.closest('.lb-knopf')){startX=null;return;}
    if(startX===null||bilder.length<2)return;
    const dx=e.changedTouches[0].clientX-startX;
    if(Math.abs(dx)>50)(dx<0?box.querySelector('#lb-weiter'):box.querySelector('#lb-zurueck')).click();
    startX=null;
  },{passive:true});
})();


// Gelesen-Marker je Abschnitt (KONZEPT-GELESEN-MARKER.md, 2026-12-28):
// automatisch plus manuell, Hörbuch zählt mit, Fortschritt anzeigen.
(function(){
  const datei=location.pathname.split('/').pop()||'';
  const m=datei.match(/^roman([0-9])?(-aleph|-shindenbutai|-nomads)?\.html$/);
  const abschnitte=[...document.querySelectorAll('details[id^="abschnitt-"]')];
  if((!m&&datei!=='roman-shasvastii.html')||!abschnitte.length)return;
  // Zweit-Track: eigener Gelesen-Speicher (roman-shasvastii -> band1-shasvastii,
  // roman4-aleph -> band4-aleph, roman5-aleph -> band5-aleph), getrennt vom PanO-Track.
  const band=datei==='roman-shasvastii.html'?'1-shasvastii':((m[1]||'1')+(m[2]||''));
  const schluessel='open-or-burn-gelesen-band'+band;
  const missionSchluessel='open-or-burn-gespielt-band'+band;
  function laden(k){try{return new Set(JSON.parse(localStorage.getItem(k)||'[]'));}catch(e){return new Set();}}
  let gelesen=laden(schluessel), gespielt=laden(missionSchluessel);
  const speichern=()=>{localStorage.setItem(schluessel,JSON.stringify([...gelesen].sort((a,b)=>a-b)));
    localStorage.setItem(missionSchluessel,JSON.stringify([...gespielt].sort((a,b)=>a-b)));};
  const nrVon=el=>parseInt(el.id.replace('abschnitt-',''),10);
  const haupt=abschnitte.filter(el=>el.querySelector(':scope > summary .haupt'));
  const hauptNrn=haupt.map(nrVon);
  // Fortschrittsanzeige
  const box=document.createElement('div');box.className='gelesen-fortschritt';box.id='gelesen-fortschritt';
  box.innerHTML='<p class="gelesen-stand"></p><p class="gelesen-akte"></p>'
    +'<p><button type="button" id="gelesen-weiter">Erster ungelesener Abschnitt im Hauptweg</button> '
    +'<button type="button" id="gelesen-reset">Gelesen-Marker zurücksetzen</button></p>';
  const zeichen=haupt[0]?.querySelector(':scope > summary .haupt');
  if(zeichen){const l=document.createElement('p');l.className='haupt-legende';
    l.append(zeichen.cloneNode(true),' Hauptweg: der Weg, wenn du immer die erste Möglichkeit wählst');box.appendChild(l);}
  const weiterAlt=document.getElementById('weiterlesen');
  if(weiterAlt)weiterAlt.after(box);else document.querySelector('main')?.prepend(box);
  // Weiterlesen je Akt: zuletzt geöffneter Abschnitt, sonst erster ungelesener Hauptweg-Abschnitt
  const zuletztSchluessel='open-or-burn-zuletzt-band'+band;
  const zuletzt=()=>parseInt(localStorage.getItem(zuletztSchluessel)||'',10);
  const aktKnoepfe=[];
  for(let akt=1;akt<=5;akt++){
    const imAkt=abschnitte.filter(el=>Math.ceil(nrVon(el)/56)===akt);
    if(!imAkt.length)continue;
    const k=document.createElement('button');k.type='button';k.className='akt-weiter';
    imAkt[0].parentElement.prepend(k);
    const ziel=()=>{const z=zuletzt();
      if(Math.ceil(z/56)===akt)return z;
      return hauptNrn.find(n=>Math.ceil(n/56)===akt&&!gelesen.has(n));};
    k.addEventListener('click',()=>oeffne('abschnitt-'+ziel()));
    aktKnoepfe.push(()=>{const n=ziel();k.hidden=n===undefined;
      k.innerHTML='<span>'+(gelesen.size?'Weiterlesen':'Lesen ab')+' · Abschnitt '+n+'</span><span>→</span>';});
  }
  abschnitte.forEach(el=>el.addEventListener('toggle',()=>{
    if(el.open){localStorage.setItem(zuletztSchluessel,nrVon(el));aktKnoepfe.forEach(f=>f());}}));
  function fortschritt(){
    aktKnoepfe.forEach(f=>f());
    const hauptGelesen=hauptNrn.filter(n=>gelesen.has(n)).length;
    box.querySelector('.gelesen-stand').textContent=
      'Gelesen: '+gelesen.size+' von '+abschnitte.length+' Abschnitten · Hauptweg: '+hauptGelesen+' von '+hauptNrn.length
      +' · Missionen gespielt: '+gespielt.size+' von 5';
    const akte=[];
    for(let akt=1;akt<=5;akt++){
      const imAkt=abschnitte.map(nrVon).filter(n=>Math.ceil(n/56)===akt);
      akte.push('Akt '+akt+': '+imAkt.filter(n=>gelesen.has(n)).length+' von '+imAkt.length+' gelesen');
    }
    box.querySelector('.gelesen-akte').textContent=akte.join(' · ');
  }
  function markieren(el,an){
    const n=nrVon(el);
    if(an)gelesen.add(n);else gelesen.delete(n);
    el.classList.toggle('gelesen',an);
    const knopf=el.querySelector(':scope > summary .gelesen-knopf');
    if(knopf){knopf.textContent=an?'✓ Gelesen':'○ Gelesen';knopf.setAttribute('aria-pressed',an?'true':'false');}
    speichern();fortschritt();
  }
  abschnitte.forEach(el=>{
    const n=nrVon(el), summary=el.querySelector(':scope > summary');
    if(!summary)return;
    const knopf=document.createElement('button');
    knopf.type='button';knopf.className='gelesen-knopf';
    knopf.title='Als gelesen markieren oder Markierung entfernen';
    knopf.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();markieren(el,!gelesen.has(n));});
    summary.appendChild(knopf);
    el.classList.toggle('gelesen',gelesen.has(n));
    knopf.textContent=gelesen.has(n)?'✓ Gelesen':'○ Gelesen';
    knopf.setAttribute('aria-pressed',gelesen.has(n)?'true':'false');
  });
  // Automatisch: Abschnitt geöffnet und Entscheidung sichtbar
  if('IntersectionObserver' in window){
    const beobachter=new IntersectionObserver(eintraege=>{
      eintraege.forEach(e=>{
        if(!e.isIntersecting)return;
        const el=e.target.closest('details[id^="abschnitt-"]');
        if(el&&el.open&&!gelesen.has(nrVon(el)))markieren(el,true);
      });
    },{threshold:0.1});
    abschnitte.forEach(el=>{
      const ziel=el.querySelector('.entscheidungen')||el.querySelector(':scope > .klapp-inhalt')?.lastElementChild;
      if(ziel)beobachter.observe(ziel);
    });
  }
  // Missionen: Gespielt-Marker
  document.querySelectorAll('[id^="mission-"][id$="-spielen"]').forEach(el=>{
    const n=parseInt(el.id.replace(/[^0-9]/g,''),10);
    const knopf=document.createElement('button');
    knopf.type='button';knopf.className='gelesen-knopf';
    const zeigen=()=>{knopf.textContent=gespielt.has(n)?'✓ Gespielt':'○ Gespielt';
      knopf.setAttribute('aria-pressed',gespielt.has(n)?'true':'false');
      el.classList.toggle('gelesen',gespielt.has(n));};
    knopf.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();
      gespielt.has(n)?gespielt.delete(n):gespielt.add(n);speichern();zeigen();fortschritt();});
    el.appendChild(knopf);zeigen();
  });
  box.querySelector('#gelesen-weiter').addEventListener('click',()=>{
    const ziel=hauptNrn.find(n=>!gelesen.has(n));
    if(ziel===undefined){alert('Hauptweg komplett gelesen.');return;}
    oeffne('abschnitt-'+ziel);
  });
  box.querySelector('#gelesen-reset').addEventListener('click',()=>{
    if(!confirm('Alle Gelesen- und Gespielt-Marker für Band '+band+' löschen?'))return;
    gelesen.clear();gespielt.clear();speichern();
    abschnitte.forEach(el=>{el.classList.remove('gelesen');
      const k=el.querySelector(':scope > summary .gelesen-knopf');
      if(k){k.textContent='○ Gelesen';k.setAttribute('aria-pressed','false');}});
    document.querySelectorAll('[id^="mission-"][id$="-spielen"]').forEach(el=>{
      el.classList.remove('gelesen');
      const k=el.querySelector('.gelesen-knopf');
      if(k){k.textContent='○ Gespielt';k.setAttribute('aria-pressed','false');}});
    fortschritt();
  });
  fortschritt();
})();

// Mobile Navigation kompakt (KONZEPT-MOBILE-NAVIGATION.md, 2026-12-28):
// ☰-Knopf erzeugen, Menü auf-/zuklappen, Kopfleiste beim Runterscrollen
// ausblenden und beim Raufscrollen zurückholen. Nur mobil (max. 760 px),
// Desktop unverändert. Gleicher Block in assets/nav.js für die Hörbuch-Seiten.
(function(){
  const kopf=document.querySelector('header .kopf');
  if(!kopf||document.getElementById('menue-knopf'))return;
  const header=kopf.closest('header'), nav=kopf.querySelector('nav'),
        thema=document.getElementById('thema');
  if(!header||!nav)return;
  const knopf=document.createElement('button');
  knopf.id='menue-knopf';knopf.type='button';knopf.textContent='☰';
  knopf.setAttribute('aria-label','Menü öffnen');knopf.setAttribute('aria-expanded','false');
  kopf.insertBefore(knopf,thema||null);
  header.classList.add('hat-menue');
  const mobil=window.matchMedia('(max-width:760px)');
  function themaText(){if(thema)thema.textContent=mobil.matches?'◐':'Hell/Dunkel';}
  function schliessen(){header.classList.remove('menue-offen');
    knopf.setAttribute('aria-expanded','false');knopf.setAttribute('aria-label','Menü öffnen');}
  knopf.addEventListener('click',()=>{
    const offen=header.classList.toggle('menue-offen');
    if(offen)header.classList.remove('versteckt');
    knopf.setAttribute('aria-expanded',offen?'true':'false');
    knopf.setAttribute('aria-label',offen?'Menü schließen':'Menü öffnen');});
  nav.addEventListener('click',e=>{if(e.target.closest('a'))schliessen();});
  document.addEventListener('click',e=>{
    if(header.classList.contains('menue-offen')&&!header.contains(e.target))schliessen();});
  document.addEventListener('keydown',e=>{if(e.key==='Escape')schliessen();});
  function wechsel(){themaText();if(!mobil.matches){schliessen();header.classList.remove('versteckt');}}
  if(mobil.addEventListener)mobil.addEventListener('change',wechsel);else mobil.addListener(wechsel);
  themaText();
  let letzteY=window.scrollY, wartet=false;
  window.addEventListener('scroll',()=>{
    if(wartet)return;wartet=true;
    requestAnimationFrame(()=>{wartet=false;const y=window.scrollY;
      if(mobil.matches&&!header.classList.contains('menue-offen')){
        if(y>140&&y>letzteY+6)header.classList.add('versteckt');
        else if(y<letzteY-6||y<=140)header.classList.remove('versteckt');
      }else header.classList.remove('versteckt');
      letzteY=y;});
  },{passive:true});
})();

// Zustandsblatt verbessert (KONZEPT-ZUSTANDSBLATT-VERBESSERUNG.md,
// ZB-01 bis ZB-10, 2026-12-28, Empfehlungen ZB-F01 bis ZB-F04: ja):
// Ein Blatt, ein Stand — Automatik-Felder sind das Blatt, alte händische
// Felder und Druck-Tabelle entfallen (Werte werden übernommen, Drucken
// per Knopf). Oben Lage auf einen Blick, jeder Wert mit Maßstab und
// Folge, Ruf je Seite getrennt, Entscheidungsliste je Akt mit Links,
// Spoiler-Schutz (Band 1 PanO: keine Shasvastii-Namen vor Abschnitt 113),
// Export/Import/Kopieren, Übertrag in den nächsten Band mit Bestätigung,
// Figuren als Karten. Gilt für Band 1 PanO, Band 1 Shasvastii, Band 2,
// Band 3 und als WIP-Vorteil auf den Missionsseiten.
// Würfelregel (2026-12-29): W20 ≤ WIP, keine festen Erschwernisse
// und keine festen Zielzahlen; Vorteil +3, höchstens +6, Alarm −3 je Stufe über 1.
// Hörbuch-Seiten laden app.js nicht und bleiben unangetastet.
(function(){
  const datei=location.pathname.split('/').pop()||'';
  const ZB={
    '1':{titel:'Band 1 · Der warme Container',roman:'roman.html',mission:'missionen.html',
      naechster:'2',naechsterTitel:'Band 2 · Paper Flag',
      ruf:['PanOceania','Shasvastii','O-12','Nomads','Haqqislam','Yu Jing'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Ausrüstung','Verletzungen','Belastung','Gedenkliste','Zielpunkte','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Samen','Asche'],spoilerAb:113,spoilerRuf:'Ruf Shasvastii',
      figuren:[[1,'Mara Voss',1,'Dienstmarke des Vaters'],[2,'Denis Adeyemi',2,'Kinderzeichnung'],
        [3,'Lina Park',2,'Brief an June'],[4,'Ibarra',1,'Namensliste'],[5,'Tomas Voss',1,'Fahrrad'],
        [6,'Sshae',113,'Samen'],[7,'Vorn',113,'Kinderlied'],[8,'Ithil',113,'Regenphiole'],
        [9,'Othae, der Samenwächter',113,'Namen']]},
    '1-shasvastii':{titel:'Band 1 · Shasvastii-Track',roman:'roman-shasvastii.html',mission:'missionen.html',
      naechster:'2',naechsterTitel:'Band 2 · Paper Flag',
      ruf:['Shasvastii','EI','PanOceania','O-12'],
      werte:['Tarnung','EI-Druck','Samen','Zeit','Beziehungen','Informationen','Ruf','Schulden','Namen gelernt','Gedenkliste','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Samen','Asche'],
      figuren:[[6,'Sshae',1,'Samen'],[7,'Vorn',1,'Kinderlied'],[8,'Ithil',1,'Regenphiole'],
        [9,'Othae, der Samenwächter',1,'Namen'],[1,'Mara Voss',228,''],[5,'Tomas Voss',228,''],
        [2,'Denis Adeyemi',237,''],[3,'Lina Park',237,'']]},
    '2':{titel:'Band 2 · Paper Flag',roman:'roman2.html',mission:'missionen2.html',
      naechster:'3',naechsterTitel:'Band 3 · Two Lieutenants',
      ruf:['PanOceania/Kestrel','JSA/Shindenbutai','Yu Jing','O-12','Siedler','Kempeitai'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Ausrüstung','Verletzungen','Belastung','Gedenkliste','Zielpunkte','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Samen','Asche'],
      figuren:[[1,'Mara Voss',1,''],[47,'Akari Shimada',3,''],[51,'Rin Hoshino',12,''],
        [3,'Lina Park',1,''],[2,'Denis Adeyemi',1,''],[18,'Aisha Adeyemi',1,''],
        [5,'Tomas Voss',1,''],[55,'Vivian Cross',2,''],[50,'Shohei Iwata',3,'']]},
    '3':{titel:'Band 3 · Two Lieutenants',roman:'roman3.html',mission:'missionen3.html',
      naechster:'4',naechsterTitel:'Band 4 · No Orders',
      ruf:['PanOceania','Nomads/Corregidor','Bakunin','Tunguska','O-12','Besatzung'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Datenkern','Liste','Verletzungen','Belastung','Gedenkliste','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Befehl','Namen'],
      figuren:[[1,'Mara Voss',1,''],[59,'Lucia Ferrer',1,''],[66,'Tobias Rehn',1,''],
        [65,'Miriam Kade',1,''],[64,'Joaquín „Nulo“ Ibáñez',1,''],[58,'Elena Quintana',1,''],
        [57,'Mario Quintana',2,''],[11,'Noa Solano',1,''],[10,'Yara Solano',1,''],[5,'Tomas Voss',1,'']]},
    '4':{titel:'Band 4 · No Orders (PanO)',roman:'roman4.html',mission:'missionen4.html',charaktere:'charaktere4.html',
      naechster:'5',naechsterTitel:'Band 5 · The Licence',
      ruf:['PanOceania','ALEPH SSS','Zivilisten','Hafenbehörde','Klinik'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Verletzungen','Belastung','Gedenkliste','Zielpunkte','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Unterschrift','Name'],
      figuren:[['mara-voss','Mara Voss',1,'Dienstmarke des Vaters'],['denis-adeyemi','Denis Adeyemi',1,'Papierbuch'],
        ['lina-park','Lina Park',1,'Nachricht an June'],['tomas-voss','Tomas Voss',1,''],['sela-armitage','Sela Armitage',1,'faires Angebot'],
        ['june-park','June Park',1,'Linas Halstuch']]},
    '4-aleph':{titel:'Band 4 · No Orders (ALEPH SSS)',roman:'roman4-aleph.html',mission:'missionen4.html',charaktere:'charaktere4.html',
      naechster:'5-aleph',naechsterTitel:'Band 5 · The Licence (ALEPH)',
      ruf:['ALEPH SSS','PanOceania','Zivilisten','Hafenbehörde','Klinik'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Verletzungen','Belastung','Gedenkliste','Zielpunkte','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Unterschrift','Name'],
      figuren:[['sela-armitage','Sela Armitage',1,''],['kian-boateng','Kian Boateng',1,''],['prisha-nair','Prisha Nair',1,''],
        ['dak-7','DAK-7 „Sieben“',1,''],['milo-ferreira','Milo Ferreira',1,''],['mara-voss','Mara Voss',1,'']]},
    '5':{titel:'Band 5 · The Licence (PanO / Swiss Guard)',roman:'roman5.html',mission:'missionen5.html',charaktere:'charaktere5.html',
      naechster:'',naechsterTitel:'Folgeband',
      ruf:['PanOceania','ALEPH SSS','Kirche','Zivilisten','Lizenzrat'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Verletzungen','Belastung','Gedenkliste','Zielpunkte','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Lizenz','Name'],
      figuren:[['mara-voss','Mara Voss',1,'Dienstmarke des Vaters'],['denis-adeyemi','Denis Adeyemi',1,'Papierbuch'],
        ['benedikt-riva','Pater Benedikt Riva',1,''],['hedda-lindqvist','Hedda Lindqvist',1,''],['june-park','June Park',1,'Linas Cube'],
        ['sela-armitage','Sela Armitage',1,'']]},
    '5-aleph':{titel:'Band 5 · The Licence (ALEPH SSS)',roman:'roman5-aleph.html',mission:'missionen5.html',charaktere:'charaktere5.html',
      naechster:'',naechsterTitel:'Folgeband',
      ruf:['ALEPH SSS','PanOceania','Kirche','Zivilisten','Lizenzrat'],
      werte:['Alarmstufe','Zeit','Beziehungen','Informationen','Ruf','Schulden','Verletzungen','Belastung','Gedenkliste','Zielpunkte','Ausgangsstufe'],
      ausgang:['Vorschrift','Preis','Lizenz','Name'],
      figuren:[['sela-armitage','Sela Armitage',1,''],['kian-boateng','Kian Boateng',1,''],['prisha-nair','Prisha Nair',1,''],
        ['dak-7','DAK-7 „Sieben“',1,''],['milo-ferreira','Milo Ferreira',1,''],['mara-voss','Mara Voss',1,'']]}
  };
  const ERKLAERUNG={
    'Alarmstufe':['Bei 2 ziehst du beim Würfeln 3 ab, bei 3 ziehst du 6 ab.','1 heißt: Sie ahnen etwas. 2: Sie suchen dich. 3: Sie jagen dich offen. Schaffst du einen Wurf, sinkt der Alarm, sonst steigt er.'],
    'Zeit':['Wirkt nur auf die Mission.','Gewonnene Zeit bringt dir in Runde 1 einen Befehl mehr, verlorene Zeit einen weniger.'],
    'Zielpunkte':['bewirkt: die Wertung am Ende.','Punkte aus den Missionen für erreichte Ziele. Sie zeigen, ob der Sieg einer war oder nur Überleben.'],
    'Ruf':['bewirkt: ob Türen und Gespräche offen stehen.','Getrennt je Seite, von −3 bis +3: −3 Feind, −1 misstrauisch, 0 fremd, +1 geachtet, +3 vertraut. Menschen erinnern sich, was du getan hast.'],
    'Schulden':['bewirkt: Hilfe, die du einfordern kannst — und Forderungen an dich.','Wer wem etwas schuldet: Geld, einen Gefallen, ein Leben. Schulden holen einen ein, wenn man es am wenigsten will.'],
    'Informationen':['Einmal je Mission darfst du bei einem Wurf 3 dazuzählen.','Was du weißt und andere nicht: Namen, Codes, Pläne. Wissen hilft in Gesprächen und Missionen, weil du vorbereitet bist.'],
    'Ausrüstung':['bewirkt: welche Szenen du lösen kannst.','Was du dabeihast. Was du nicht hast, kannst du nicht benutzen.'],
    'Beziehungen':['bewirkt: Hilfe, Warnungen und zweite Chancen.','Von −3 bis +3: gebrochen, angespannt, fremd, vertraut, nah, Familie. Gebrochenes Vertrauen kostet all das — oft für immer.'],
    'Verletzungen':['bewirkt: wer kämpfen, helfen oder überleben kann.','Wer verwundet ist und wie schwer. Verletzte brauchen Hilfe und können an einer Wunde sterben, wenn niemand sich kümmert.'],
    'Belastung':['bewirkt: wie fehleranfällig ein Mensch wird.','Wie viel jemand innerlich schon trägt: Angst, Schuld, Trauer. Irgendwann bricht jeder.'],
    'Gedenkliste':['bewirkt: dass kein Tod namenlos bleibt.','Die Namen der Toten und wer sie waren. Andere Figuren reagieren darauf, und der Stand geht in den nächsten Band.'],
    'Tarnung':['bewirkt: ob die Zelle Jäger bleibt oder Gejagte wird.','Start 2, Skala 0–3: 3 unsichtbar, 0 aufgeflogen.'],
    'EI-Druck':['bewirkt: wie viel eigene Entscheidung übrig bleibt.','Skala 0–3. Mehr Druck heißt weniger eigene Entscheidungen — irgendwann gehorcht man nur noch.'],
    'Samen':['bewirkt: ob die Zelle eine Zukunft hat.','Der Zustand der Samen: lebend, sterbend oder lernend.'],
    'Risiko':['bewirkt: wie teuer Fehler werden.','Wie gefährlich deine Lage gerade ist. Mehr Risiko heißt: Mehr kann schiefgehen.'],
    'Erinnerungen':['bewirkt: wie Figuren auf dich reagieren.','Was dich geprägt hat — Kindheit, Verlust, Liebe.'],
    'Zweite Sicht':['bewirkt: was die andere Seite parallel tut.','Sie wartet nicht auf dich — ihre Pläne laufen weiter.'],
    'Mission':['bewirkt: den Romanverlauf nach jedem Akt.','Stand und Ergebnis der Missionen. Ihr Ausgang verändert, wer lebt, wer was weiß und wer wem schuldet.'],
    'Zustand':['bewirkt: den schnellen Überblick.','Die allgemeine Lage deiner Seite: Steht es gerade gut — oder kippt alles?'],
    'Sonstiges':['bewirkt: oft später große Szenen.','Alles, was in keine andere Schublade passt. Kleine Dinge entscheiden später oft große Szenen.'],
    'Namen gelernt':['bewirkt: dass du Menschen erreichen kannst statt nur Figuren.','Namen, die du kennst und richtig aussprechen kannst.'],
    'Missionsergebnisse':['bewirkt: was in den nächsten Band mitgeht.','Wie die fünf Missionen ausgegangen sind.'],
    'Ausgangsstufe':['bewirkt: was in den nächsten Band mitgeht.','Wie deine Geschichte endet: Ruf, Schulden, Überlebende, offene Fäden. Der Vorschlag am Ende ist nicht erzwungen.'],
    'Datenkern':['bewirkt: wer Macht über wen hat.','Geschlossen, offen, gelöscht oder verkauft — jede Wahl verändert die Lage an Bord.'],
    'Liste':['bewirkt: wer zählt und wer vergessen wird.','Wer draufsteht, zählt und wird bezahlt. Wer fehlt, wurde vergessen, gestrichen — oder ist die fehlende Person.']};
  function erklaerungFuer(name){
    const n=name.toLowerCase();
    for(const k in ERKLAERUNG)if(n.includes(k.toLowerCase()))return ERKLAERUNG[k];
    return null;
  }
  function laden(k,fallback){try{const v=JSON.parse(localStorage.getItem(k)||'null');return v==null?fallback:v;}catch(e){return fallback;}}
  const klemme=(v,a,b)=>Math.max(a,Math.min(b,v));
  const vorzeichen=v=>(v>0?'+'+v:''+v).replace('-','−');
  const aktVon=n=>klemme(Math.ceil(n/56),1,5);
  function rufSeite(teil,band){
    const cfg=ZB[band],t=teil.toLowerCase();
    const regeln=[[/shasvastii/,'Shasvastii'],[/tunguska/,'Tunguska'],[/bakunin/,'Bakunin'],
      [/nomad|corregidor/,'Nomads/Corregidor'],[/haqqislam/,'Haqqislam'],[/yu ?jing/,'Yu Jing'],
      [/o-12/,'O-12'],[/kempeitai/,'Kempeitai'],[/siedler/,'Siedler'],
      [/jsa|shindenbutai|tanabe|kaiserhof/,'JSA/Shindenbutai'],
      [/aleph|sss|sela/,'ALEPH SSS'],[/kirche|garde|vatikan/,'Kirche'],
      [/zivil|hafenbewohner|klinikpersonal/,'Zivilisten'],[/lizenzrat|archiv/,'Lizenzrat'],
      [/hafenbehörde/,'Hafenbehörde'],[/klinik/,'Klinik'],
      [/pan ?o|kestrel|cross|ibarra/,band==='2'?'PanOceania/Kestrel':'PanOceania'],
      [/besatzung|gast|an bord/,'Besatzung'],[/\bei\b/,'EI']];
    for(const [re,seite] of regeln)if(re.test(t)&&cfg.ruf.includes(seite))return seite;
    if(/nomad/.test(t)&&cfg.ruf.includes('Nomads'))return 'Nomads';
    return '';
  }
  function teileVon(wirkungen){
    const teile=[];
    (wirkungen||[]).forEach(w=>String(w).split(';').forEach(s=>{
      s=s.trim();if(/^zustand:/i.test(s))s=s.replace(/^zustand:\s*/i,'');
      s.split(/,\s*(?=(?:Information|Beziehung|Schuld|Ruf|Zeit|Alarmstufe|Alarm|Tarnung|EI-Druck|Samen|Risiko|Verletzung|Belastung|psychische Belastung|Erinnerung|Gedenkliste|Zweite Sicht|Mission|Challenge|Ausrüstung|Zielpunkte|Ausgangsstufe|Namen|Datenkern|Liste)\b)/)
        .forEach(x=>{x=x.trim();if(x)teile.push(x);});
    }));
    return teile;
  }
  function kategorie(teil,band){
    const n=teil.trim().toLowerCase();
    if(n.startsWith('information'))return 'Informationen';
    if(n.startsWith('beziehung'))return 'Beziehungen';
    if(n.startsWith('schuld'))return 'Schulden';
    if(n.startsWith('ruf')){const s=rufSeite(teil,band);return s?'Ruf '+s:'Ruf allgemein';}
    if(n==='zeit'||n.startsWith('zeit ')||n.startsWith('zeit+')||n.startsWith('zeit−')||n.startsWith('zeit-'))return 'Zeit';
    if(n.startsWith('alarm'))return 'Alarmstufe';
    if(n.startsWith('tarnung'))return 'Tarnung';
    if(n.startsWith('ei-druck'))return 'EI-Druck';
    if(n.startsWith('samen'))return 'Samen';
    if(n.startsWith('risiko'))return 'Risiko';
    if(n.startsWith('verletzung'))return 'Verletzungen';
    if(n.includes('belastung'))return 'Belastung';
    if(n.startsWith('erinnerung'))return 'Erinnerungen';
    if(n.startsWith('gedenkliste'))return 'Gedenkliste';
    if(n.startsWith('zweite sicht'))return 'Zweite Sicht';
    if(n.startsWith('mission')||n.startsWith('challenge'))return 'Mission';
    if(n.startsWith('ausrüstung'))return 'Ausrüstung';
    if(n.startsWith('zielpunkte')||n.startsWith('zielzahl'))return 'Zielpunkte';
    if(n.startsWith('ausgangsstufe'))return 'Ausgangsstufe';
    if(n.startsWith('namen'))return 'Namen gelernt';
    if(n.startsWith('datenkern'))return 'Datenkern';
    if(n.startsWith('liste'))return 'Liste';
    if(n.startsWith('zustand'))return 'Zustand';
    return 'Sonstiges';
  }
  function wuerfeLaden(band){return laden('open-or-burn-wurf-band'+band,{});}
  // Alarm bzw. Druck der EI: Start 1, Bereich 1 bis 3, in Lesereihenfolge.
  function alarmLauf(auswahl,wuerfe,band,bis){
    const name=band==='1-shasvastii'?'EI-Druck':'Alarmstufe';
    const ereignisse=[];
    Object.entries(wuerfe||{}).forEach(([k,w])=>ereignisse.push([parseInt(k,10),0,w.ok?-1:1]));
    Object.entries(auswahl||{}).forEach(([von,e])=>teileVon(e.wirkungen).forEach(t=>{
      if(kategorie(t,band)!==name||/bei |oder |möglich|gefahr/i.test(t))return;
      const m=t.match(/([+−-])\s*(\d+)\s*$/);
      if(m)ereignisse.push([parseInt(von,10),1,(m[1]==='+'?1:-1)*parseInt(m[2],10)]);}));
    ereignisse.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
    return ereignisse.filter(e=>e[0]<bis).reduce((a,e)=>klemme(a+e[2],1,3),1);
  }
  function berechnen(auswahl,band){
    const summen={},texte={},infos=[],zeitAkt={1:0,2:0,3:0,4:0,5:0};
    let infoZahl=0;
    const wuerfe=wuerfeLaden(band);
    const eintraege=Object.entries(auswahl||{}).map(([von,e])=>[parseInt(von,10),e])
      .filter(([von])=>von>0).sort((a,b)=>a[0]-b[0]);
    const alle=eintraege.concat(Object.entries(wuerfe).map(([k,w])=>
      [parseInt(k,10),{wirkungen:w.wirkungen||[]}])).sort((a,b)=>a[0]-b[0]);
    alle.forEach(([von,e])=>{
      teileVon(e.wirkungen).forEach(teil=>{
        const kat=kategorie(teil,band);
        const bedingt=/bei |oder |möglich|gefahr|fehlschlag|misserfolg/i.test(teil);
        const zahl=bedingt?null:teil.match(/([+−-])\s*(\d+)\s*$/);
        if(zahl){
          const wert=(zahl[1]==='+'?1:-1)*parseInt(zahl[2],10);
          let label=teil.replace(/\s*[+−-]\s*\d+\s*$/,'').trim();
          if(label.includes(':'))label=label.split(':').slice(1).join(':').trim();
          label=label.replace(/^(information|beziehung|schuld|ruf( bei)?|zeit|alarmstufe|tarnung|ei-druck|samen|risiko|verletzung|belastung|psychische belastung|erinnerung|gedenkliste|zweite sicht|mission|ausrüstung|zielpunkte|ausgangsstufe|namen gelernt|datenkern|liste)\s*/i,'').trim();
          if(kat.startsWith('Ruf '))label='Summe';
          if(!label||label.toLowerCase()===kat.toLowerCase())label='Summe';
          if(kat==='Zeit')zeitAkt[aktVon(von)]+=wert;
          if(kat==='Informationen'){infoZahl+=wert;infos.push({text:'Information '+vorzeichen(wert),von:von});}
          summen[kat]=summen[kat]||{};summen[kat][label]=(summen[kat][label]||0)+wert;
        }else{
          let label=teil.includes(':')?teil.split(':').slice(1).join(':').trim():teil;
          if(!label)label=teil;
          if(kat.startsWith('Ruf')&&label.toLowerCase()===teil.toLowerCase())label=teil;
          texte[kat]=texte[kat]||[];
          const zeile=label+' (§'+von+')';
          if(!texte[kat].includes(zeile))texte[kat].push(zeile);
          if(kat==='Informationen')infos.push({text:label,von:von});
        }
      });
    });
    const summeKat=kat=>Object.values(summen[kat]||{}).reduce((a,b)=>a+b,0);
    return {summen:summen,texte:texte,infos:infos,infoZahl:infoZahl,zeitAkt:zeitAkt,
      eintraege:eintraege,wuerfe:wuerfe,alle:alle,
      alarm:alarmLauf(auswahl,wuerfe,band,9999),
      tarnung:klemme(2+summeKat('Tarnung'),0,3),eiDruck:alarmLauf(auswahl,wuerfe,band,9999),
      summeKat:summeKat};
  }
  function feldText(auto,kat){
    const zeilen=[];
    Object.entries(auto.summen[kat]||{}).forEach(([label,wert])=>zeilen.push(label+' '+vorzeichen(wert)));
    (auto.texte[kat]||[]).forEach(z=>zeilen.push(z));
    return zeilen.join('\n');
  }
  function beziehungWort(v){
    return v<=-3?'gebrochen':v===-2?'belastet':v===-1?'angespannt':v===0?'fremd':
      v===1?'vertraut':v===2?'nah':'Familie';
  }
  function rufWort(v){
    return v<=-3?'Feind':v===-2?'abgelehnt':v===-1?'misstrauisch':v===0?'fremd':
      v===1?'geachtet':v===2?'geschätzt':'vertraut';
  }
  // „Für die Mission“: was der gerade gelesene Akt in die Mission mitgibt
  // (KONZEPT-LESBARKEIT.md, 2b).
  function fuerMission(auswahl,band,akt){
    const shas=band==='1-shasvastii';
    const imAkt=([k])=>aktVon(parseInt(k,10))===akt;
    const wahl=Object.fromEntries(Object.entries(auswahl||{}).filter(imAkt));
    const wurf=Object.entries(wuerfeLaden(band)).filter(imAkt);
    const teile=[];
    Object.values(wahl).forEach(e=>teile.push(...teileVon(e.wirkungen)));
    wurf.forEach(([,w])=>teile.push(...teileVon(w.wirkungen)));
    const summe={};let info=0,zeit=0,schuld=0;const verletzt={};
    teile.forEach(t=>{
      const kat=kategorie(t,band);
      const m=t.match(/([+−-])\s*(\d+)\s*$/);
      const w=m?(m[1]==='+'?1:-1)*parseInt(m[2],10):1;
      if(kat==='Informationen')info+=w;
      else if(kat==='Zeit')zeit+=m?w:0;
      else if(kat==='Schulden')schuld++;
      else if(kat==='Verletzungen'){
        const x=t.replace(/^verletzung:?\s*/i,'').split(',').map(v=>v.trim());
        if(x.length>1&&!/möglich/i.test(t))verletzt[x[0]]={teil:x[1],schwer:x.includes('schwer')};
      }else if((kat==='Beziehungen'||kat.startsWith('Ruf '))&&m){
        const n=t.replace(/\s*[+−-]\s*\d+\s*$/,'').replace(/^[^:]*:\s*/,'').trim();
        const key=(kat==='Beziehungen'?'B|':'R|')+n;summe[key]=(summe[key]||0)+w;
      }
    });
    const alarm=alarmLauf(auswahl,wuerfeLaden(band),band,akt*56+1);
    const zeilen=[(shas?'Druck der EI':'Alarm')+': Du beginnst die Mission mit '+alarm+'.'];
    const werte={Bein:'Bewegung −1',Fuß:'Bewegung −1',Arm:'Schießen −1',Hand:'Schießen −1',
      Schulter:'Schießen −1',Kopf:'Willenskraft −1',Rumpf:'Körper −1'};
    Object.entries(verletzt).slice(0,2).forEach(([wer,v])=>{
      const s=werte[v.teil]||'Körper −1';
      zeilen.push(wer+': '+(v.schwer?s.replace('−1','−2'):s)+' (verletzt: '+v.teil+').');});
    if(zeit>0)zeilen.push('Zeit gewonnen: In Runde 1 hast du einen Befehl mehr.');
    if(zeit<0)zeilen.push('Zeit verloren: In Runde 1 hast du einen Befehl weniger.');
    if(info>0)zeilen.push('Information: Einmal in dieser Mission darfst du bei einem Wurf 3 dazuzählen.');
    if(schuld)zeilen.push('Schuld: Einmal verzögert der Auto-Player eine deiner Aktionen.');
    Object.entries(summe).forEach(([k,v])=>{
      const n=k.slice(2);
      if(k[0]==='B'&&v>=2)zeilen.push(n+' steht dir nah: Einmal darfst du einen misslungenen Wurf wiederholen.');
      if(k[0]==='R'&&v>=2)zeilen.push('Guter Ruf ('+n+'): Der Auto-Player handelt erst ab Runde 2.');
      if(k[0]==='R'&&v<=-2)zeilen.push('Schlechter Ruf ('+n+'): Der Auto-Player darf einmal zusätzlich handeln.');
    });
    if(shas&&berechnen(wahl,band).tarnung>=3)zeilen.push('Gute Tarnung: Eine Figur beginnt getarnt.');
    return {zeilen:zeilen,gelesen:Object.keys(wahl).length+wurf.length};
  }
  function missionsBlock(titel,daten){
    const box=document.createElement('div');box.className='fuer-mission';
    const k=document.createElement('p');const s=document.createElement('strong');s.textContent=titel;k.appendChild(s);
    const ul=document.createElement('ul');
    daten.zeilen.forEach(z=>{const li=document.createElement('li');li.textContent=z;ul.appendChild(li);});
    box.append(k,ul);return box;
  }
  // Missionsseiten: je Mission die Liste aus dem passenden Akt.
  const missionTreffer=datei.match(/^missionen([2-5])?\.html$/);
  if(missionTreffer){
    const nr=missionTreffer[1]||'1';
    const baende=[nr];
    if(nr==='1')baende.push('1-shasvastii');
    if(nr==='4'||nr==='5')baende.push(nr+'-aleph');
    const box=document.createElement('div');box.className='zustand-auto zb-mission';
    baende.forEach(band=>{
      const cfg=ZB[band],auswahl=laden('open-or-burn-auswahl-band'+band,{});
      if(!Object.keys(auswahl).length&&!Object.keys(wuerfeLaden(band)).length)return;
      const k=document.createElement('p');const a=document.createElement('a');
      a.href=cfg.roman+'#zustandsblatt';a.textContent='Dein Spielstand: '+cfg.titel;
      k.appendChild(a);box.appendChild(k);
      for(let m=1;m<=5;m++){
        const d=fuerMission(auswahl,band,m);
        if(d.gelesen)box.appendChild(missionsBlock('Für Mission '+m,d));}
    });
    if(!box.children.length){
      const p=document.createElement('p');
      p.textContent='Dein Spielstand ist noch leer. Liest du zuerst den Akt im Roman, steht hier, was du in die Mission mitnimmst.';
      box.appendChild(p);}
    const main=document.querySelector('main');
    if(main)main.prepend(box);
    return;
  }
  const romanTreffer=datei.match(/^roman([0-9])?(-aleph)?\.html$/);
  const abschnitte=[...document.querySelectorAll('details[id^="abschnitt-"]')];
  if((!romanTreffer&&datei!=='roman-shasvastii.html')||!abschnitte.length)return;
  const band=datei==='roman-shasvastii.html'?'1-shasvastii':((romanTreffer[1]||'1')+(romanTreffer[2]||''));
  const cfg=ZB[band];
  const auswahlSchluessel='open-or-burn-auswahl-band'+band;
  const manuellSchluessel='open-or-burn-zustand-manuell-band'+band;
  let auswahl=laden(auswahlSchluessel,{}),manuell=laden(manuellSchluessel,{});
  const speichern=()=>{localStorage.setItem(auswahlSchluessel,JSON.stringify(auswahl));
    localStorage.setItem(manuellSchluessel,JSON.stringify(manuell));};
  const blatt=[...document.querySelectorAll('details.klapp')].find(d=>
    (d.querySelector(':scope > summary')?.textContent||'').trim().startsWith('Dein Spielstand'));
  if(!blatt)return;
  blatt.id='zustandsblatt';
  const inhalt=blatt.querySelector(':scope > .klapp-inhalt')||blatt;
  // ZB-01: alte händische Felder übernehmen, dann ein Blatt statt dreimal.
  const legacyMap={'Alarmstufe (0–3)':'Alarmstufe','Zeit / Frist':'Zeit','Zielpunkte':'Zielpunkte',
    'Schulden (wer, bei wem)':'Schulden','Informationen':'Informationen','Ausrüstung':'Ausrüstung',
    'Verletzungen und psychische Belastung':'Verletzungen','Gedenkliste':'Gedenkliste'};
  blatt.querySelectorAll('[data-zustand]').forEach(feld=>{
    const name=feld.dataset.zustand||'';
    let kat=legacyMap[name]||name.replace(/^Shasvastii\s+/,'').replace(/\s*\(.*\)\s*$/,'').trim();
    if(kat.startsWith('Ruf '))kat=kat; // Ruf je Seite bleibt getrennt
    const wert=(feld.value||localStorage.getItem('dwc-zustand-'+name)||'').trim();
    if(wert&&!(kat in manuell))manuell[kat]=wert;
  });
  speichern();
  inhalt.innerHTML='';
  const panel=document.createElement('div');panel.className='zustand-auto';panel.id='zustand-auto';
  inhalt.appendChild(panel);
  function erreicht(){
    const gelesen=laden('open-or-burn-gelesen-band'+band,[]);
    let max=0;
    (Array.isArray(gelesen)?gelesen:[]).forEach(n=>{max=Math.max(max,parseInt(n,10)||0);});
    Object.entries(auswahl).forEach(([von,e])=>{max=Math.max(max,parseInt(von,10)||0,e.ziel||0);});
    return max;
  }
  function hilfe(name){
    const e=erklaerungFuer(name);if(!e)return null;
    const d=document.createElement('details');d.className='zb-hilfe';
    const s=document.createElement('summary');s.textContent='?';
    s.title='Was bedeutet das?';s.setAttribute('aria-label','Was bedeutet '+name+'?');
    const p=document.createElement('p');
    const stark=document.createElement('strong');stark.textContent=e[0]+' ';
    p.append(stark,document.createTextNode(e[1]));d.append(s,p);return d;
  }
  function exportieren(){
    const daten={typ:'open-or-burn-zustand',version:2,band:band,titel:cfg.titel,
      datum:new Date().toISOString(),auswahl:auswahl,manuell:manuell,wuerfe:wuerfeLaden(band),ziele:laden('open-or-burn-ziele-band'+band.replace('-shasvastii',''),{})};
    const blob=new Blob([JSON.stringify(daten,null,2)],{type:'application/json'});
    const a=document.createElement('a');a.href=URL.createObjectURL(blob);
    a.download='zustandsblatt-band'+band+'.json';a.click();
    setTimeout(()=>URL.revokeObjectURL(a.href),1000);
    return daten;
  }
  function zeigen(){
    const auto=berechnen(auswahl,band);
    const max=erreicht(),aktAktuell=aktVon(Math.max(1,max));
    const anzahl=auto.eintraege.length;
    panel.innerHTML='';
    const kopf=document.createElement('p');
    kopf.innerHTML='<strong>'+cfg.titel+'.</strong> '+anzahl
      +' Entscheidung'+(anzahl===1?'':'en')+' getroffen. Nur in diesem Browser gespeichert; '
      +'anderes Gerät = Export unten. Händisch ändern geht immer, deine Änderung bleibt stehen.';
    panel.appendChild(kopf);
    // Übertrag aus dem vorigen Band: automatisch vorschlagen, mit Bestätigung (ZB-04/F03).
    const uebertrag=laden('open-or-burn-uebertrag-band'+band,null);
    if(uebertrag&&!uebertrag.uebernommen){
      const box=document.createElement('div');box.className='zb-uebertrag';
      const p=document.createElement('p');
      p.textContent='Stand aus '+uebertrag.vonTitel+' gefunden (Ruf, Schulden, Beziehungen, '
        +'Gedenkliste, Ausgangsstufe). In dieses Blatt übernehmen?';
      const ja=document.createElement('button');ja.type='button';ja.textContent='Übernehmen';
      ja.addEventListener('click',()=>{
        Object.entries(uebertrag.werte||{}).forEach(([kat,wert])=>{
          if(!wert)return;
          const zeile='Übertrag aus '+uebertrag.vonTitel+': '+wert;
          manuell[kat]=manuell[kat]&&manuell[kat].includes(zeile)?manuell[kat]
            :((manuell[kat]?manuell[kat]+'\n':'')+zeile);});
        uebertrag.uebernommen=true;
        localStorage.setItem('open-or-burn-uebertrag-band'+band,JSON.stringify(uebertrag));
        speichern();zeigen();});
      const nein=document.createElement('button');nein.type='button';nein.textContent='Nicht übernehmen';
      nein.addEventListener('click',()=>{uebertrag.uebernommen=true;
        localStorage.setItem('open-or-burn-uebertrag-band'+band,JSON.stringify(uebertrag));zeigen();});
      box.append(p,ja,document.createTextNode(' '),nein);panel.appendChild(box);
    }
    // ZB-02: Lage auf einen Blick.
    const manuellZahl=kat=>{const m=String(manuell[kat]||'').match(/-?\d+/);return m?parseInt(m[0],10):null;};
    const alarmAnzeige=klemme(manuellZahl('Alarmstufe')??auto.alarm,1,3);
    const zeitAnzeige=auto.zeitAkt[aktAktuell];
    const bezEintraege=Object.entries(auto.summen['Beziehungen']||{}).sort((a,b)=>b[1]-a[1]);
    const infoAnzeige=auto.infos.length;
    const kern=document.createElement('div');kern.className='zb-kern';
    function kernKarte(titel,wert,wort,stufe){
      const k=document.createElement('div');k.className='zb-kernkarte zb-'+stufe;
      const t=document.createElement('span');t.className='zb-kern-titel';t.textContent=titel;
      const w=document.createElement('strong');w.className='zb-kern-wert';w.textContent=wert;
      const s=document.createElement('span');s.className='zb-kern-wort';s.textContent=wort;
      k.append(t,w,s);kern.appendChild(k);
    }
    if(band==='1-shasvastii'){
      kernKarte('Tarnung',auto.tarnung+' / 3',auto.tarnung>=3?'unsichtbar':auto.tarnung===2?'verborgen':auto.tarnung===1?'Spuren sichtbar':'aufgeflogen',auto.tarnung<=1?'gefahr':auto.tarnung===2?'warn':'gut');
      kernKarte('EI-Druck',auto.eiDruck+' / 3',auto.eiDruck===0?'eigene Entscheidung':auto.eiDruck===1?'der EI hört mit':auto.eiDruck===2?'der EI drängt':'nur noch Gehorsam',auto.eiDruck>=2?'gefahr':auto.eiDruck===1?'warn':'gut');
    }else{
      kernKarte('Alarmstufe',alarmAnzeige+' / 3',
        ['sie ahnen etwas','sie suchen dich','sie jagen dich offen'][alarmAnzeige-1],
        alarmAnzeige>=3?'gefahr':alarmAnzeige===2?'warn':'gut');
    }
    kernKarte('Zeit Akt '+aktAktuell,vorzeichen(zeitAnzeige),
      zeitAnzeige<0?'in der Mission ein Befehl weniger':zeitAnzeige>0?'in der Mission ein Befehl mehr':'ausgeglichen',
      zeitAnzeige<0?'warn':'gut');
    kernKarte('Informationen',String(infoAnzeige),
      infoAnzeige?'in der Mission einmal 3 dazuzählen':'noch kein Wissen gesammelt',
      infoAnzeige?'gut':'warn');
    if(bezEintraege.length){
      const [name,wert]=bezEintraege[0];
      kernKarte('Beziehung',name+' '+vorzeichen(wert),beziehungWort(wert),wert<0?'gefahr':'gut');
    }else{
      kernKarte('Beziehungen','—','noch niemand steht dir nah','warn');
    }
    const schuldenZeilen=(auto.texte['Schulden']||[]).length+Object.keys(auto.summen['Schulden']||{}).length;
    kernKarte('Schulden',String(schuldenZeilen),schuldenZeilen?'offen — jemand wartet':'keine offene Schuld',schuldenZeilen?'warn':'gut');
    panel.appendChild(kern);
    for(let m=1;m<=aktAktuell;m++){
      const d=fuerMission(auswahl,band,m);
      if(d.gelesen)panel.appendChild(missionsBlock('Für Mission '+m,d));}
    if(!anzahl&&!Object.keys(manuell).length){
      const leer=document.createElement('p');leer.className='zustand-auto-leer';
      leer.textContent='Noch nichts eingetragen. Sobald du eine Auswahl angetippt hast, trägt sie sich hier ein.';
      panel.appendChild(leer);
    }
    // ZB-03: Schwellen und Warnungen mit Folge und Link.
    const warnungen=[];
    if(band!=='1-shasvastii'&&alarmAnzeige>=2)warnungen.push(['Alarmstufe '+alarmAnzeige+': '
      +(alarmAnzeige>=3?'Sie jagen dich offen — nächste Mission −6 auf WIP (Alarmstufe 3, −3 je Stufe über 1).'
        :'Sie suchen dich — nächste Mission −3 auf WIP (Alarmstufe 2, −3 je Stufe über 1).'),cfg.mission,'Zur Mission']);
    if(band==='1-shasvastii'&&auto.tarnung<=1)warnungen.push(['Tarnung '+auto.tarnung
      +': Die Zelle ist fast aufgeflogen.',cfg.mission,'Zur Mission']);
    if(band==='1-shasvastii'&&auto.eiDruck>=2)warnungen.push(['EI-Druck '+auto.eiDruck
      +': Kaum noch eigene Entscheidung.',null,'']);
    if(zeitAnzeige<=1)warnungen.push(['Zeit Akt '+aktAktuell+': '+zeitAnzeige+' von 3 — '
      +(zeitAnzeige<=0?'die Frist ist weg, die Geschichte entscheidet ohne dich.':'es wird eng.'),null,'']);
    bezEintraege.filter(([,w])=>w<=-2).forEach(([name,w])=>
      warnungen.push(['Beziehung '+name+' '+vorzeichen(w)+' ('+beziehungWort(w)+'): Hilfe und zweite Chancen sind weg.',null,'']));
    cfg.ruf.forEach(seite=>{
      const w=auto.summeKat('Ruf '+seite);
      if(w<=-2)warnungen.push(['Ruf '+seite+' '+vorzeichen(w)+' ('+rufWort(w)+'): Türen bleiben zu.',null,'']);});
    warnungen.forEach(([text,href,linkText])=>{
      const p=document.createElement('p');p.className='zb-warnung';p.textContent=text+' ';
      if(href){const a=document.createElement('a');a.href=href;a.textContent=linkText;p.appendChild(a);}
      panel.appendChild(p);});
    // ZB-09: Übersicht nur mit Werten dieses Bands.
    const werte=document.createElement('details');werte.className='zustand-werte';
    const wsum=document.createElement('summary');wsum.textContent='Was bedeuten die Werte?';
    const wliste=document.createElement('ul');
    cfg.werte.forEach(k=>{
      const e=erklaerungFuer(k);if(!e)return;
      const li=document.createElement('li');
      const d=document.createElement('details');d.className='zustand-erklaerung-klapp';
      const s=document.createElement('summary');s.textContent=k;
      const p=document.createElement('p');
      const stark=document.createElement('strong');stark.textContent=e[0]+' ';
      p.append(stark,document.createTextNode(e[1]));d.append(s,p);li.appendChild(d);wliste.appendChild(li);});
    werte.append(wsum,wliste);panel.appendChild(werte);
    // ZB-02/01: Details je Gruppe, leere Werte nicht gezeigt.
    const gruppen=[
      ['Menschen',['Beziehungen']],
      ['Lage',band==='1-shasvastii'
        ?['Tarnung','EI-Druck','Samen','Zeit','Risiko','Mission','Zielpunkte','Ausgangsstufe','Zustand']
        :['Alarmstufe','Zeit','Risiko','Mission','Zielpunkte','Ausgangsstufe','Zustand']],
      ['Wissen',['Informationen','Zweite Sicht','Namen gelernt','Datenkern','Liste']],
      ['Preis',['Schulden','Verletzungen','Belastung','Gedenkliste','Erinnerungen','Ausrüstung','Sonstiges']]];
    const rufKats=cfg.ruf.map(s=>'Ruf '+s).concat(['Ruf allgemein']);
    gruppen[1][1]=gruppen[1][1].concat(rufKats);
    const gezeigt=new Set();
    function feldBauen(kat){
      const autoText=feldText(auto,kat);
      if(!autoText&&!(kat in manuell))return null;
      if(cfg.spoilerRuf===kat&&max<(cfg.spoilerAb||0)&&!autoText&&!manuell[kat])return null;
      gezeigt.add(kat);
      const label=document.createElement('label');label.className='zustand-auto-feld';
      const kopfZeile=document.createElement('span');kopfZeile.className='zb-feldkopf';
      const titel=document.createElement('span');
      let massstab='';
      if(kat==='Alarmstufe')massstab=' · Skala 0–3, Start 0, Stand '+alarmAnzeige;
      if(kat==='Tarnung')massstab=' · Skala 0–3, Start 2, Stand '+auto.tarnung;
      if(kat==='EI-Druck')massstab=' · Skala 0–3, Start 0, Stand '+auto.eiDruck;
      if(kat==='Zeit')massstab=' · Start 3 je Akt: '+[1,2,3,4,5].map(a=>'Akt '+a+' '+(3+auto.zeitAkt[a])+'/3').join(' · ');
      if(kat==='Beziehungen')massstab=' · Skala −3…+3 (fremd/vertraut/Familie)';
      if(kat.startsWith('Ruf'))massstab=' · Skala −3…+3, Stand '+vorzeichen(auto.summeKat(kat))+' ('+rufWort(auto.summeKat(kat))+')';
      if(kat==='Informationen')massstab=' · in der Mission einmal 3 dazuzählen';
      titel.textContent=kat+massstab+(kat in manuell?' · händisch geändert':'');
      kopfZeile.appendChild(titel);
      const h=hilfe(kat);if(h)kopfZeile.appendChild(h);
      label.appendChild(kopfZeile);
      const feld=document.createElement('textarea');
      feld.value=(kat in manuell)?manuell[kat]:autoText;
      feld.rows=Math.min(12,Math.max(1,feld.value.split('\n').length));
      feld.setAttribute('aria-label',kat);
      feld.addEventListener('input',()=>{manuell[kat]=feld.value;speichern();
        titel.textContent=kat+massstab+' · händisch geändert';});
      label.appendChild(feld);
      if(kat in manuell){
        const autoKnopf=document.createElement('button');autoKnopf.type='button';
        autoKnopf.textContent='Automatik für '+kat;
        autoKnopf.title='Händische Änderung dieses Felds verwerfen';
        autoKnopf.addEventListener('click',()=>{delete manuell[kat];speichern();zeigen();});
        label.appendChild(autoKnopf);
      }
      return label;
    }
    gruppen.forEach(([gruppenName,kats])=>{
      const felder=kats.map(feldBauen).filter(Boolean);
      const istMenschen=gruppenName==='Menschen';
      const d=document.createElement('details');d.className='zb-gruppe';
      if(gruppenName==='Lage'||gruppenName==='Menschen')d.open=true;
      const s=document.createElement('summary');s.textContent=gruppenName;
      d.appendChild(s);
      felder.forEach(f=>d.appendChild(f));
      if(!felder.length&&!istMenschen){
        const leer=document.createElement('p');leer.className='zustand-auto-leer';
        leer.textContent='Noch nichts.';d.appendChild(leer);}
      if(istMenschen){
        // ZB-10 + ZB-07: Figuren als Karten, nur schon vorgekommene.
        const sichtbare=cfg.figuren.filter(([,name,ab])=>
          max>=ab||bezEintraege.some(([n])=>n.includes(name.split(' ')[0])));
        if(sichtbare.length){
          const liste=document.createElement('div');liste.className='zb-figuren';
          sichtbare.forEach(([nr,name,,andenken])=>{
            const kurz=name.split(' ')[0].replace(',','');
            const bez=bezEintraege.find(([n])=>n.includes(kurz));
            const karte=document.createElement('div');karte.className='zb-figur';
            const a=document.createElement('a');a.href=(cfg.charaktere||'charaktere.html')+'#figur-'+nr;a.textContent=name;
            const zeile=document.createElement('span');
            const teile=[];
            if(bez)teile.push(beziehungWort(bez[1])+' ('+vorzeichen(bez[1])+')');
            ['Verletzungen','Belastung'].forEach(kat=>{
              (auto.texte[kat]||[]).filter(z=>z.includes(kurz))
                .forEach(z=>teile.push(kat+': '+z));});
            if(andenken)teile.push('Andenken: '+andenken);
            zeile.textContent=teile.length?' — '+teile.join(' · '):'';
            karte.append(a,zeile);liste.appendChild(karte);});
          d.appendChild(liste);
        }
      }
      panel.appendChild(d);
    });
    // Händisch ergänzen: leere Felder nur hier, nicht in der Hauptansicht.
    const ergaenzenKats=['Ausrüstung','Gedenkliste','Zielpunkte','Ausgangsstufe',
      ...(band==='1-shasvastii'?['Namen gelernt','Missionsergebnisse']:[]),
      ...(band==='3'?['Datenkern','Liste']:[])].filter(k=>!gezeigt.has(k));
    if(ergaenzenKats.length){
      const d=document.createElement('details');d.className='zb-gruppe';
      const s=document.createElement('summary');s.textContent='Händisch ergänzen';
      d.appendChild(s);
      ergaenzenKats.forEach(kat=>{
        const label=document.createElement('label');label.className='zustand-auto-feld';
        const kopfZeile=document.createElement('span');kopfZeile.className='zb-feldkopf';
        const titel=document.createElement('span');titel.textContent=kat;
        kopfZeile.appendChild(titel);const h=hilfe(kat);if(h)kopfZeile.appendChild(h);
        const feld=document.createElement('textarea');feld.value=manuell[kat]||'';
        feld.rows=2;feld.setAttribute('aria-label',kat);
        feld.addEventListener('input',()=>{manuell[kat]=feld.value;speichern();});
        label.append(kopfZeile,feld);d.appendChild(label);});
      panel.appendChild(d);
    }
    // ZB-04: Ausgangsstufe vorschlagen, nicht erzwingen.
    if(max>=225||anzahl>=80){
      const bezPos=bezEintraege.filter(([,w])=>w>0).reduce((a,[,w])=>a+w,0);
      let vorschlag=cfg.ausgang[0],grund='Alarm '+alarmAnzeige+', Informationen '+infoAnzeige+'.';
      if(alarmAnzeige>=3){
        vorschlag=(band==='1'||band==='2'||band==='1-shasvastii')?'Asche':'Preis';
        grund=(band==='1-shasvastii'?'Druck der EI ':'Alarm ')+alarmAnzeige+': Der Ausgang kostet.';
      }else if(infoAnzeige>=6&&bezPos>=2){
        vorschlag=band==='3'?'Namen':(band==='2'?'Vorschrift':'Samen');
        grund='Informationen '+infoAnzeige+' und Beziehungen +'+bezPos
          +': Wissen und Menschen tragen den Ausgang.';
      }else if(band==='3'){vorschlag='Befehl';}
      const box=document.createElement('div');box.className='zb-ausgang';
      const p=document.createElement('p');
      p.innerHTML='<strong>Ausgangsstufe-Vorschlag: '+vorschlag+'.</strong> '+grund
        +' Vorschlag, nicht erzwungen — Stufen: '+cfg.ausgang.join(' / ')+'.';
      const knopf=document.createElement('button');knopf.type='button';
      knopf.textContent='Vorschlag übernehmen';
      knopf.addEventListener('click',()=>{
        manuell['Ausgangsstufe']=vorschlag+' — '+grund;speichern();zeigen();});
      box.append(p,knopf);panel.appendChild(box);
    }
    // ZB-06: Entscheidungen je Akt, Link zurück, Wirkung daneben.
    if(anzahl){
      const d=document.createElement('details');d.className='zb-gruppe';
      const s=document.createElement('summary');
      s.textContent='Getroffene Entscheidungen ('+anzahl+')';d.appendChild(s);
      for(let akt=1;akt<=5;akt++){
        const imAkt=auto.eintraege.filter(([von])=>aktVon(von)===akt);
        if(!imAkt.length)continue;
        const mitWirkung=imAkt.filter(([,e])=>(e.wirkungen||[]).length&&!/^weiter$/i.test(e.text||''));
        const weg=imAkt.length-mitWirkung.length;
        const ad=document.createElement('details');ad.className='zb-akt';
        const as=document.createElement('summary');
        as.textContent='Akt '+akt+': '+mitWirkung.length+' mit Wirkung'+(weg?', '+weg+' Weg':'');
        ad.appendChild(as);
        const ul=document.createElement('ul');ul.className='zb-entscheidungen';
        mitWirkung.forEach(([von,e])=>{
          const li=document.createElement('li');
          const a=document.createElement('a');a.href='#abschnitt-'+von;
          a.dataset.abschnitt='abschnitt-'+von;a.textContent='§'+von;
          a.addEventListener('click',ev=>{ev.preventDefault();oeffne('abschnitt-'+von);
            history.replaceState(null,'','#abschnitt-'+von);});
          li.append(a,document.createTextNode(' → §'+e.ziel+': '+e.text
            +' ('+(e.wirkungen||[]).join('; ')+')'));
          ul.appendChild(li);});
        ad.appendChild(ul);d.appendChild(ad);
      }
      panel.appendChild(d);
    }
    // Knöpfe: Druck, Export/Import/Kopieren, Übertrag, Rückgängig, Reset (ZB-01/04/06/08).
    const knoepfe=document.createElement('p');knoepfe.className='zb-knoepfe';
    function knopf(text,titel,aktion){
      const b=document.createElement('button');b.type='button';b.textContent=text;
      if(titel)b.title=titel;b.addEventListener('click',aktion);knoepfe.appendChild(b);
      knoepfe.appendChild(document.createTextNode(' '));return b;
    }
    knopf('Spielstand drucken / als PDF','Aktuellen Stand sauber auf eine Seite setzen',()=>{
      document.documentElement.classList.add('zb-druck');
      const fertig=()=>{document.documentElement.classList.remove('zb-druck');
        window.removeEventListener('afterprint',fertig);};
      window.addEventListener('afterprint',fertig);window.print();setTimeout(fertig,1000);});
    knopf('Stand exportieren','JSON-Datei für anderes Gerät oder Sicherung',exportieren);
    knopf('Stand kopieren','JSON in die Zwischenablage',async()=>{
      const daten={typ:'open-or-burn-zustand',version:2,band:band,titel:cfg.titel,
        datum:new Date().toISOString(),auswahl:auswahl,manuell:manuell,wuerfe:wuerfeLaden(band),ziele:laden('open-or-burn-ziele-band'+band.replace('-shasvastii',''),{})};
      try{await navigator.clipboard.writeText(JSON.stringify(daten,null,2));
        alert('Stand kopiert. Auf dem anderen Gerät im Spielstand importieren.');}
      catch(e){prompt('Stand kopieren:',JSON.stringify(daten));}});
    const dateiFeld=document.createElement('input');dateiFeld.type='file';
    dateiFeld.accept='.json,application/json';dateiFeld.hidden=true;
    dateiFeld.addEventListener('change',()=>{
      const f=dateiFeld.files[0];if(!f)return;
      f.text().then(text=>{
        const daten=JSON.parse(text);
        if(daten.typ!=='open-or-burn-zustand')throw new Error('falsche Datei');
        if(String(daten.band)!==String(band)&&!confirm('Stand ist von Band '+daten.band
          +', dieses Blatt ist Band '+band+'. Trotzdem importieren?'))return;
        auswahl=daten.auswahl||{};manuell=daten.manuell||{};if(daten.ziele)localStorage.setItem('open-or-burn-ziele-band'+band.replace('-shasvastii',''),JSON.stringify(daten.ziele));
        localStorage.setItem('open-or-burn-wurf-band'+band,JSON.stringify(daten.wuerfe||{}));speichern();markieren();zeigen();alert('Stand importiert.');
      }).catch(()=>alert('Import fehlgeschlagen: keine gültige Spielstand-Datei.'));
    });
    knoepfe.appendChild(dateiFeld);
    knopf('Stand importieren','JSON-Datei von einem anderen Gerät',()=>dateiFeld.click());
    if(cfg.naechster)knopf('Stand in '+cfg.naechsterTitel+' übernehmen',
      'Ruf, Schulden, Beziehungen, Gedenkliste und Ausgangsstufe werden dort vorgeschlagen',()=>{
        const werte={};
        Object.keys(manuell).forEach(kat=>{
          if(kat.startsWith('Ruf')||['Schulden','Beziehungen','Gedenkliste','Ausgangsstufe'].includes(kat))
            werte[kat]=manuell[kat];});
        rufKats.concat(['Schulden','Beziehungen','Gedenkliste','Ausgangsstufe']).forEach(kat=>{
          const t=feldText(auto,kat);if(t&&!werte[kat])werte[kat]=t;});
        localStorage.setItem('open-or-burn-uebertrag-band'+cfg.naechster,JSON.stringify(
          {von:band,vonTitel:cfg.titel,datum:new Date().toISOString(),werte:werte,uebernommen:false}));
        alert('Übertrag gespeichert. In '+cfg.naechsterTitel+' fragt der Spielstand, ob er ihn übernehmen soll.');});
    if(anzahl)knopf('Letzte Entscheidung rückgängig','',()=>{
      const eintraege=Object.entries(auswahl);
      eintraege.sort((a,b)=>((a[1].zeit||0)-(b[1].zeit||0))||(a[0]-b[0]));
      const letzte=eintraege[eintraege.length-1];
      if(!letzte)return;
      delete auswahl[letzte[0]];speichern();markieren();zeigen();});
    knopf('Automatisch neu berechnen','Händische Änderungen verwerfen',()=>{
      if(!confirm('Alle händischen Änderungen verwerfen und Werte aus der Auswahl neu eintragen?'))return;
      manuell={};speichern();zeigen();});
    knopf('Auswahl zurücksetzen','',()=>{
      if(confirm('Vor dem Zurücksetzen den Stand exportieren? OK = erst exportieren, Abbrechen = ohne Export weiter.'))
        exportieren();
      if(!confirm('Alle getroffenen Entscheidungen und Einträge für '+cfg.titel+' löschen?'))return;
      auswahl={};manuell={};localStorage.removeItem('open-or-burn-wurf-band'+band);speichern();markieren();zeigen();document.dispatchEvent(new Event('ob-stand'));});
    panel.appendChild(knoepfe);
    const hinweis=document.createElement('p');hinweis.className='zb-hinweis';
    hinweis.textContent='Dein Spielstand bleibt auf diesem Gerät. Löschst du die Browserdaten, ist er weg.';
    panel.appendChild(hinweis);
  }
  function markieren(){
    document.querySelectorAll('.entscheidungen a[data-abschnitt]').forEach(a=>{
      const von=a.closest('details[id^="abschnitt-"]')?.id.replace('abschnitt-','');
      const ziel=a.dataset.abschnitt.replace('abschnitt-','');
      const gewaehlt=von&&auswahl[von]&&String(auswahl[von].ziel)===ziel;
      a.classList.toggle('gewaehlt',!!gewaehlt);
      if(gewaehlt)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current');
    });
  }
  document.querySelectorAll('.entscheidungen a[data-abschnitt]').forEach(a=>{
    a.addEventListener('click',()=>{
      const von=a.closest('details[id^="abschnitt-"]')?.id.replace('abschnitt-','');
      if(!von)return;
      const ziel=parseInt(a.dataset.abschnitt.replace('abschnitt-',''),10);
      const roh=a.textContent.replace(/\s+/g,' ').trim();
      const h=a.querySelector('.hinweis');
      const hText=h?h.textContent.replace(/\s+/g,' ').trim():'';
      const klammer=h?['',h.dataset.roh||'']:roh.match(/\[(.*?)\]\s*→/);
      const text=roh.replace(hText,'').trim().replace(/\s*\[.*?\]\s*→.*$/,'').replace(/\s*→\s*Abschnitt\s*\d+\s*$/,'').trim();
      auswahl[von]={ziel:ziel,text:text,zeit:Date.now(),
        wirkungen:klammer?klammer[1].split(';').map(s=>s.trim()).filter(Boolean):[]};
      speichern();markieren();zeigen();document.dispatchEvent(new Event('ob-stand'));
    });
  });
  const wurfSchluessel='open-or-burn-wurf-band'+band;
  const wurfAendern=f=>{const w=wuerfeLaden(band);f(w);
    localStorage.setItem(wurfSchluessel,JSON.stringify(w));zeigen();
    document.dispatchEvent(new Event('ob-stand'));};
  window.OB={
    alarmVor:nr=>alarmLauf(auswahl,wuerfeLaden(band),band,nr),
    wurfLesen:(nr,i)=>wuerfeLaden(band)[nr+'#'+i],
    wurfSpeichern:(nr,i,g)=>wurfAendern(w=>{w[nr+'#'+i]=g;}),
    wurfLoeschen:(nr,i)=>wurfAendern(w=>{delete w[nr+'#'+i];})
  };
  markieren();zeigen();
  if(location.hash==='#zustandsblatt'){blatt.open=true;}
})();

// Missionsziele abhaken (KONZEPT-MISSIONSZIELE-ABHAKEN.md, 2026-12-29):
// Jedes Ziel Kästchen+Punkte, je Seite getrennt, Classified verdeckt wählen
// und erst am Ende aufdecken, Abschluss-Knopf zählt für Kampagne (max. 11 je
// Mission, 55 je Band) und trägt in deinen Spielstand ein. Solo: Gegenseite
// leer = nicht gespielt. Speicher wie Gelesen, Export/Import mit Zustandsblatt.
(function(){
  const bloecke=[...document.querySelectorAll('.mz')];
  if(!bloecke.length)return;
  const band=bloecke[0].dataset.band;
  const schluessel='open-or-burn-ziele-band'+band;
  function laden(){try{return JSON.parse(localStorage.getItem(schluessel)||'{}')||{};}catch(e){return {};}}
  let stand=laden();
  const speichern=()=>localStorage.setItem(schluessel,JSON.stringify(stand));
  const seiten=[...bloecke[0].querySelectorAll('.mz-seite')].map(el=>
    ({id:el.dataset.seite,name:el.dataset.name}));
  function zustand(mission,seite){
    stand[mission]=stand[mission]||{};
    stand[mission][seite]=stand[mission][seite]||
      {haken:[],classifiedWahl:'',classifiedAufgedeckt:false,classifiedErfuellt:false,abgeschlossen:false,punkte:0};
    return stand[mission][seite];
  }
  function punkteVon(block,seiteEl,st){
    let primaer=0,sekundaer=0;
    seiteEl.querySelectorAll('.mz-haken').forEach(k=>{
      if(!st.haken.includes(k.dataset.id))return;
      if(k.dataset.gruppe==='primaer')primaer+=parseInt(k.dataset.punkte,10);
      else sekundaer+=parseInt(k.dataset.punkte,10);
    });
    return Math.min(6,primaer)+Math.min(4,sekundaer)+(st.classifiedErfuellt?1:0);
  }
  function gespielt(st){return st.haken.length||st.classifiedWahl||st.abgeschlossen;}
  function kampagne(){
    return seiten.map(s=>{
      let punkte=0,fertig=0;
      for(let m=1;m<=5;m++){
        const st=stand[m]&&stand[m][s.id];
        if(st&&st.abgeschlossen){punkte+=st.punkte||0;fertig++;}
      }
      let text='Band '+band+' · '+s.name+': '+punkte+' von 55 Punkten · '
        +fertig+' von 5 Missionen abgeschlossen';
      if(fertig===5)text+=' · Wertung: '+(punkte>=44?'44–55 — stark, aber lies die Gedenkliste laut vor'
        :punkte>=28?'28–43 — erreicht, mit Preis':'unter 28 — überlebt ist auch ein Ausgang')
        +' · Ausgangsvorschlag steht in deinem Spielstand, überschreibbar';
      else if(!fertig)text+=' · noch nicht gespielt';
      return text;
    }).join('  |  ');
  }
  function blattEintrag(mission,seiteEl,st,entfernen){
    const romanBand=band==='1'?(seiteEl.dataset.seite==='shasvastii'?'1-shasvastii':'1')
      :((band==='4'||band==='5')&&seiteEl.dataset.seite==='aleph'?band+'-aleph':band);
    const mk='open-or-burn-zustand-manuell-band'+romanBand;
    let manuell={};try{manuell=JSON.parse(localStorage.getItem(mk)||'{}')||{};}catch(e){}
    const praefix='Mission '+mission+' · '+seiteEl.dataset.name+' (automatisch):';
    const zeile=praefix+' '+st.punkte+' von 11 Punkten, Classified '
      +(st.classifiedErfuellt?'erfüllt':st.classifiedWahl?'nicht erfüllt':'nicht gewählt')
      +', Mission abgeschlossen.';
    ['Zielpunkte','Missionsergebnisse'].forEach(kat=>{
      let zeilen=String(manuell[kat]||'').split('\n').filter(z=>z.trim()&&!z.startsWith(praefix));
      if(!entfernen)zeilen.push(zeile);
      if(zeilen.length)manuell[kat]=zeilen.join('\n');else delete manuell[kat];
    });
    localStorage.setItem(mk,JSON.stringify(manuell));
  }
  function zeigen(){
    bloecke.forEach(block=>{
      const mission=block.dataset.mission;
      block.querySelectorAll('.mz-seite').forEach(seiteEl=>{
        const st=zustand(mission,seiteEl.dataset.seite);
        seiteEl.querySelectorAll('.mz-haken').forEach(k=>{k.checked=st.haken.includes(k.dataset.id);});
        const punkte=punkteVon(block,seiteEl,st);
        if(st.abgeschlossen&&st.punkte!==punkte){st.punkte=punkte;speichern();blattEintrag(mission,seiteEl,st,false);}
        const cl=seiteEl.querySelector('.mz-classified');
        if(cl){
          cl.querySelectorAll('.mz-waehlen').forEach(b=>{
            const aktiv=st.classifiedWahl===b.dataset.wahl;
            b.classList.toggle('aktiv',aktiv);
            b.textContent=(aktiv?'✓ ':'')+(b.dataset.wahl==='eigen'?'Eigenes Classified wählen':'Alternativ wählen');
          });
          const status=cl.querySelector('.mz-classified-status');
          status.textContent=!st.classifiedWahl?'Noch kein Classified gewählt.'
            :st.classifiedAufgedeckt?'Classified aufgedeckt:':'Classified gewählt ✓ — verdeckt bis zum Aufdecken.';
          const geheim=cl.querySelector('.mz-geheim');
          geheim.hidden=!st.classifiedAufgedeckt;
          geheim.textContent=st.classifiedAufgedeckt
            ?(st.classifiedWahl==='alternativ'?cl.dataset.altText:cl.dataset.eigenText):'';
          const haken=cl.querySelector('.mz-classified-haken');
          haken.disabled=!st.classifiedAufgedeckt;
          haken.checked=!!st.classifiedErfuellt;
          cl.querySelector('.mz-aufdecken').disabled=!st.classifiedWahl||st.classifiedAufgedeckt;
        }
        seiteEl.querySelector('.mz-stand').textContent=gespielt(st)
          ?seiteEl.dataset.name+': '+punkte+' von 11 Punkten'
            +(st.abgeschlossen?' · Mission abgeschlossen ✓':' · Zwischenstand, noch nicht abgeschlossen')
          :seiteEl.dataset.name+': nicht gespielt';
        seiteEl.querySelector('.mz-abschluss').textContent=
          st.abgeschlossen?'Abschluss zurücknehmen':'Mission abgeschlossen';
      });
      const k=block.querySelector('.mz-kampagne');
      if(k)k.textContent=kampagne();
    });
  }
  bloecke.forEach(block=>{
    const mission=block.dataset.mission;
    block.querySelectorAll('.mz-seite').forEach(seiteEl=>{
      const st=()=>zustand(mission,seiteEl.dataset.seite);
      seiteEl.querySelectorAll('.mz-haken').forEach(k=>{
        k.addEventListener('change',()=>{
          const s=st();
          s.haken=k.checked?[...new Set([...s.haken,k.dataset.id])]
            :s.haken.filter(id=>id!==k.dataset.id);
          s.punkte=punkteVon(block,seiteEl,s);speichern();
          if(s.abgeschlossen)blattEintrag(mission,seiteEl,s,false);
          zeigen();
        });
      });
      const cl=seiteEl.querySelector('.mz-classified');
      if(cl){
        cl.querySelectorAll('.mz-waehlen').forEach(b=>b.addEventListener('click',()=>{
          const s=st();s.classifiedWahl=b.dataset.wahl;
          s.classifiedAufgedeckt=false;s.classifiedErfuellt=false;
          s.punkte=punkteVon(block,seiteEl,s);speichern();zeigen();
        }));
        cl.querySelector('.mz-aufdecken').addEventListener('click',()=>{
          st().classifiedAufgedeckt=true;speichern();zeigen();
        });
        cl.querySelector('.mz-classified-haken').addEventListener('change',e=>{
          const s=st();s.classifiedErfuellt=e.target.checked;
          s.punkte=punkteVon(block,seiteEl,s);speichern();
          if(s.abgeschlossen)blattEintrag(mission,seiteEl,s,false);
          zeigen();
        });
      }
      seiteEl.querySelector('.mz-abschluss').addEventListener('click',()=>{
        const s=st();
        s.abgeschlossen=!s.abgeschlossen;s.zeit=Date.now();
        s.punkte=punkteVon(block,seiteEl,s);speichern();
        blattEintrag(mission,seiteEl,s,!s.abgeschlossen);zeigen();
      });
      seiteEl.querySelector('.mz-reset').addEventListener('click',()=>{
        if(!confirm('Mission '+mission+' für '+seiteEl.dataset.name+' zurücksetzen?'))return;
        const s=st();blattEintrag(mission,seiteEl,s,true);
        delete stand[mission][seiteEl.dataset.seite];speichern();zeigen();
      });
    });
    const bandReset=block.querySelector('.mz-band-reset');
    if(bandReset)bandReset.addEventListener('click',()=>{
      if(!confirm('Alle Missionsziele für Band '+band+' zurücksetzen?'))return;
      bloecke.forEach(b=>b.querySelectorAll('.mz-seite').forEach(seiteEl=>{
        const st=stand[b.dataset.mission]&&stand[b.dataset.mission][seiteEl.dataset.seite];
        if(st&&st.abgeschlossen)blattEintrag(b.dataset.mission,seiteEl,st,true);
      }));
      stand={};speichern();zeigen();
    });
  });
  zeigen();
})();

// Menüeintrag Galerie (zur Laufzeit, übersteht das Neubauen der Seiten)
(function(){
  const nav=document.querySelector('header .kopf nav');
  if(!nav||nav.querySelector('a[href="galerie.html"]'))return;
  const a=document.createElement('a');a.href='galerie.html';a.textContent='Galerie';
  if(location.pathname.endsWith('/galerie.html'))a.className='aktiv';
  nav.insertBefore(a,nav.children[1]||null);
})();
// Buch-Menü (Handy): eine Karte je Band. Quelle: tools/menue.js
(function(){
  const header=document.querySelector('header.hat-menue'), knopf=document.getElementById('menue-knopf');
  if(!header||!knopf||header.querySelector('.bm'))return;
  const hier=location.pathname.split('/').pop()||'index.html';
  const B=[
    [1,'Open or Burn','titel-roman',[['PanO','roman.html','hoerbuch.html'],['Shasvastii','roman-shasvastii.html','hoerbuch-shasvastii.html']],'missionen.html'],
    [2,'Paper Flag','titel-paper-flag',[['PanO','roman2.html','hoerbuch2.html'],['Shindenbutai','roman2-shindenbutai.html',null]],'missionen2.html'],
    [3,'Two Lieutenants','titel-two-lieutenants',[['Gäste','roman3.html','hoerbuch3.html'],['Nomads','roman3-nomads.html',null]],'missionen3.html'],
    [4,'No Orders','band4/titel-mara-orc',[['PanO','roman4.html','hoerbuch4.html'],['ALEPH','roman4-aleph.html','hoerbuch4-aleph.html']],'missionen4.html'],
    [5,'The Licence','band5/titel-mara-swiss-guard',[['PanO','roman5.html','hoerbuch5.html'],['ALEPH','roman5-aleph.html','hoerbuch5-aleph.html']],'missionen5.html']];
  const a=(ziel,text,klasse)=>!ziel?'':'<a href="'+ziel+'" class="'+(klasse||'')+(ziel.split('#')[0]===hier?' hier':'')+'">'+text+'</a>';

  // Weiterlesen: zuletzt aufgeklappten Abschnitt je Roman merken
  const roman=B.flatMap(b=>b[3].map(t=>({band:b[0],spur:t[0],seite:t[1]}))).find(r=>r.seite===hier);
  function merke(id){
    if(!roman||!/^abschnitt-\d+$/.test(id))return;
    try{localStorage.setItem('dwc-letzte',JSON.stringify({seite:hier,id:id}));}catch(e){}
    baueWeiter();
  }
  document.addEventListener('toggle',e=>{if(e.target.open)merke(e.target.id);},true);
  document.addEventListener('click',e=>{const l=e.target.closest('a[data-abschnitt]');if(l)merke(l.dataset.abschnitt);});

  const stil=document.createElement('style');
  stil.textContent=`.bm{display:none}
@media(max-width:760px){
header.hat-menue nav,header.hat-menue.menue-offen nav{display:none}
header.hat-menue.menue-offen .bm{display:block}
.bm{position:absolute;top:100%;left:0;right:0;max-height:calc(100dvh - 54px);overflow-y:auto;background:#101418;border-bottom:2px solid #4da3ff;padding:10px 12px;box-shadow:0 12px 24px rgba(0,0,0,.45);font-size:15px;line-height:1.3;text-align:left}
.bm a{text-decoration:none;color:#e8edf2}
.bm-oben{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-bottom:10px}
.bm-oben a,.bm-oben button{display:block;background:#171e25;border:1px solid #2c3944;border-radius:10px;text-align:center;padding:8px 0;font:inherit;font-size:12px;color:#e8edf2}
.bm-oben i{display:block;font-style:normal;font-size:18px}
.bm-figuren{display:flex;gap:6px;margin-bottom:10px}.bm-figuren[hidden]{display:none}
.bm-figuren a{flex:1;text-align:center;padding:10px 0;border:1px solid #43566a;border-radius:8px;background:#23303d;font-size:13px}
.bm a.bm-weiter{display:block;background:#4da3ff;color:#08131f;border-radius:12px;padding:12px 14px;font-weight:700;margin-bottom:10px}
.bm-band{border:1px solid #2c3944;border-radius:14px;padding:11px 14px;margin-bottom:10px;background-size:cover;background-position:center 30%;text-shadow:0 1px 6px #000;color:#e8edf2}
.bm-band small{display:block;color:#4da3ff;font-weight:800;letter-spacing:.1em}
.bm-band b{display:block;font-size:19px;margin:1px 0 8px}
.bm-reihe{display:flex;gap:6px}
.bm-spuren{flex:2;min-width:0;display:flex;flex-direction:column;gap:6px}
.bm-spur{display:flex;gap:6px;align-items:center}
.bm-spur span{width:82px;flex:none;font-size:12px;color:#c3ced8;overflow:hidden}
.bm-reihe a{display:flex;align-items:center;justify-content:center;min-height:40px;border:1px solid #43566a;border-radius:8px;background:rgba(35,48,61,.9);font-weight:600;font-size:13px}
.bm-spur a{flex:1}
.bm-reihe>a{flex:0 0 72px}
.bm a.hier{border-color:#4da3ff;box-shadow:0 0 0 2px #4da3ff inset}
}`;
  document.head.appendChild(stil);

  const box=document.createElement('div');box.className='bm';
  box.innerHTML='<div class="bm-oben">'+a('index.html','<i>⌂</i>Start')+
    '<button type="button" aria-expanded="false"><i>☺</i>Figuren</button>'+
    a('galerie.html','<i>▦</i>Galerie')+a('zeitlinie.html','<i>⟟</i>Zeitlinie')+'</div>'+
    '<div class="bm-figuren" hidden>'+a('charaktere.html','Band 1–3')+a('charaktere4.html','Band 4')+a('charaktere5.html','Band 5')+a('hierarchien.html','Hierarchien')+'</div>'+
    '<div class="bm-w"></div>'+
    B.map(([n,titel,bild,spuren,mission])=>
      '<div class="bm-band" style="background-image:linear-gradient(90deg,rgba(13,17,22,.92) 30%,rgba(13,17,22,.12)),url(assets/img/'+bild+'.webp)">'+
      '<small>BAND '+n+'</small><b>'+titel+'</b><div class="bm-reihe"><div class="bm-spuren">'+
      spuren.map(([s,r,h])=>'<div class="bm-spur"><span>'+s+'</span>'+a(r,'Lesen')+a(h,'Hören')+'</div>').join('')+
      '</div>'+a(mission,'Spielen')+'</div></div>').join('');
  header.appendChild(box);

  function baueWeiter(){
    let l=null;try{l=JSON.parse(localStorage.getItem('dwc-letzte'));}catch(e){}
    const w=box.querySelector('.bm-w');if(!w)return;
    const r=l&&B.flatMap(b=>b[3].map(t=>({band:b[0],spur:t[0],seite:t[1]}))).find(x=>x.seite===l.seite);
    w.innerHTML=r&&/^abschnitt-\d+$/.test(l.id)?'<a class="bm-weiter" href="'+r.seite+'#'+l.id+'">▶ Weiterlesen · Band '+r.band+
      (r.spur?' '+r.spur:'')+', Abschnitt '+l.id.split('-')[1]+'</a>':'';
  }
  baueWeiter();

  const fig=box.querySelector('button'), liste=box.querySelector('.bm-figuren');
  fig.addEventListener('click',()=>{liste.hidden=!liste.hidden;fig.setAttribute('aria-expanded',String(!liste.hidden));});
  function zu(){header.classList.remove('menue-offen');knopf.setAttribute('aria-expanded','false');knopf.setAttribute('aria-label','Menü öffnen');}
  box.addEventListener('click',e=>{
    const l=e.target.closest('a');if(!l)return;zu();
    // gleiche Seite mit Abschnitt: neu laden, damit er aufklappt
    const h=l.getAttribute('href');
    if(h.includes('#')&&h.split('#')[0]===hier){e.preventDefault();location.hash=h.split('#')[1];location.reload();}
  });
  // Computer (ab 761px): eine Zeile, Bände als Karten, auf Buchseiten eine zweite Zeile
  const ds=document.createElement('style');
  ds.textContent=`.dm,.dm-buch,.dm-feld{display:none}
@media(min-width:761px){
header.hat-menue nav{display:none}
.dm{display:flex;margin-left:auto;gap:1.2rem;align-items:center;font-size:15px}
.dm a,.dm button{color:var(--text);text-decoration:none;background:none;border:0;padding:.3rem 0;font:inherit;cursor:pointer}
.dm a.hier,.dm button[aria-expanded=true]{color:var(--akzent);font-weight:700}
.dm a.dm-weiter{background:var(--akzent);color:#08131f;border-radius:.5rem;padding:.35rem .8rem;font-weight:700}
.dm-feld{position:absolute;top:100%;left:0;right:0;background:#101418;border-bottom:2px solid #4da3ff;box-shadow:0 14px 28px rgba(0,0,0,.5);padding:14px 1rem;z-index:6}
.dm-feld.offen{display:block}
.dm-karten{max-width:1080px;margin:auto;display:grid;grid-template-columns:repeat(5,1fr);gap:10px}
.dm-karte{border:1px solid #2c3944;border-radius:12px;padding:110px 10px 10px;background-size:cover;background-position:center 20%;text-shadow:0 1px 6px #000;color:#e8edf2;display:flex;flex-direction:column;gap:6px}
.dm-karte small{color:#4da3ff;font-weight:800;letter-spacing:.1em;font-size:11px}
.dm-karte b{font-size:15px;line-height:1.2;min-height:36px}
.dm-zeile{display:flex;gap:4px;align-items:center;flex-wrap:wrap}
.dm-zeile span{flex:0 0 100%;font-size:11px;color:#c3ced8}
.dm-zeile a{flex:1;text-align:center;text-decoration:none;color:#e8edf2;border:1px solid #43566a;border-radius:7px;background:rgba(35,48,61,.92);font-size:12px;font-weight:600;padding:5px 0}
.dm-karte a.hier,.dm-buch a.hier{border-color:#4da3ff;box-shadow:0 0 0 2px #4da3ff inset}
.dm-buch{display:flex;max-width:1080px;margin:auto;padding:0 1rem .45rem;gap:.5rem;align-items:center;font-size:14px}
.dm-buch b{color:var(--akzent);margin-right:.5rem}
.dm-buch a{color:var(--text);text-decoration:none;border:1px solid var(--linie);border-radius:.45rem;padding:.15rem .8rem}
.dm-buch .dm-seite{margin-left:auto;display:flex;gap:.5rem;align-items:center;color:var(--muted)}
}`;
  document.head.appendChild(ds);
  const kopf=header.querySelector('.kopf'), thema=kopf.querySelector('#thema');
  const dm=document.createElement('div');dm.className='dm';
  dm.innerHTML='<span class="dm-w"></span><button type="button" aria-expanded="false">Bände ▾</button>'+
    a('charaktere.html','Figuren')+a('hierarchien.html','Hierarchien')+a('galerie.html','Galerie')+a('zeitlinie.html','Zeitlinie');
  kopf.insertBefore(dm,thema);
  const feld=document.createElement('div');feld.className='dm-feld';
  feld.innerHTML='<div class="dm-karten">'+B.map(([n,titel,bild,spuren,mission])=>
    '<div class="dm-karte" style="background-image:linear-gradient(180deg,rgba(13,17,22,0) 20%,rgba(13,17,22,.95) 62%),url(assets/img/'+bild+'.webp)">'+
    '<small>BAND '+n+'</small><b>'+titel+'</b>'+
    spuren.map(([sp,r,h])=>'<div class="dm-zeile">'+(sp?'<span>'+sp+'</span>':'')+a(r,'Lesen')+a(h,'Hören')+'</div>').join('')+
    '<div class="dm-zeile">'+a(mission,'Spielen')+'</div></div>').join('')+'</div>';
  header.appendChild(feld);
  const auf=dm.querySelector('button');
  function feldZu(){feld.classList.remove('offen');auf.setAttribute('aria-expanded','false');}
  auf.addEventListener('click',()=>{const o=feld.classList.toggle('offen');auf.setAttribute('aria-expanded',String(o));});
  document.addEventListener('click',e=>{if(!feld.contains(e.target)&&e.target!==auf)feldZu();});
  document.addEventListener('keydown',e=>{if(e.key==='Escape')feldZu();});

  const buch=B.find(b=>b[4]===hier||b[3].some(t=>t[1]===hier||t[2]===hier));
  if(buch){
    const [n,titel,,spuren,mission]=buch;
    const spur=spuren.find(t=>t[1]===hier||t[2]===hier)||spuren[0];
    const andere=spuren.find(t=>t!==spur);
    const z=document.createElement('div');z.className='dm-buch';
    z.innerHTML='<b>Band '+n+' · '+titel+(spur[0]?' · '+spur[0]:'')+'</b>'+a(spur[1],'Lesen')+a(spur[2],'Hören')+a(mission,'Spielen')+
      (andere?'<span class="dm-seite">Andere Seite (verrät Handlung): <a href="'+(spur[2]===hier&&andere[2]?andere[2]:andere[1])+'">'+andere[0]+'</a></span>':'');
    header.appendChild(z);
  }
  function baueWeiterBreit(){
    let l=null;try{l=JSON.parse(localStorage.getItem('dwc-letzte'));}catch(e){}
    const gut=l&&/^abschnitt-\d+$/.test(l.id)&&B.some(b=>b[3].some(t=>t[1]===l.seite));
    dm.querySelector('.dm-w').innerHTML=gut?'<a class="dm-weiter" href="'+l.seite+'#'+l.id+'">▶ Weiterlesen</a>':'';
  }
  baueWeiterBreit();
  document.addEventListener('toggle',()=>baueWeiterBreit(),true);
  new MutationObserver(()=>{knopf.textContent=header.classList.contains('menue-offen')?'✕':'☰';})
    .observe(header,{attributes:true,attributeFilter:['class']});
})();

/* Wuerfelfeld am Abschnitt (KONZEPT-LESBARKEIT.md, Abschnitt 5).
   Laeuft nach dem Spielstand und benutzt dessen window.OB. */
(function(){
  const felder=[...document.querySelectorAll('.wurf[data-wurf]')];
  if(!felder.length)return;
  const OB=window.OB||(function(){
    // Seiten ohne Spielstand (Gegenseiten): Wuerfe nur je Seite merken.
    const k='open-or-burn-wurf-'+(location.pathname.split('/').pop()||'');
    const lies=()=>{try{return JSON.parse(localStorage.getItem(k)||'{}')||{};}catch(e){return {};}};
    const setz=f=>{const w=lies();f(w);try{localStorage.setItem(k,JSON.stringify(w));}catch(e){}
      document.dispatchEvent(new Event('ob-stand'));};
    return {alarmVor:nr=>Object.entries(lies()).map(([x,w])=>[parseInt(x,10),w.ok?-1:1])
        .filter(e=>e[0]<nr).sort((a,b)=>a[0]-b[0]).reduce((a,e)=>Math.max(1,Math.min(3,a+e[1])),1),
      wurfLesen:(nr,i)=>lies()[nr+'#'+i],wurfSpeichern:(nr,i,g)=>setz(w=>{w[nr+'#'+i]=g;}),
      wurfLoeschen:(nr,i)=>setz(w=>{delete w[nr+'#'+i];})};
  })();
  function bauen(feld,idx){
    let d;try{d=JSON.parse(feld.dataset.wurf);}catch(e){return;}
    const abschnitt=feld.closest('details[id^="abschnitt-"]');
    if(!abschnitt)return;
    const nr=parseInt(abschnitt.id.split('-')[1],10);
    const wert=d.shas?'Druck der EI':'Alarm';
    const vorteile=new Set();
    let alarm=1,alarmSelbst=false;
    feld.classList.add('an');
    feld.querySelector('.wurf-schwer').hidden=true;
    const liste=feld.querySelector('.wurf-vorteile');
    if(liste)[...liste.children].forEach((li,i)=>{
      const b=document.createElement('button');b.type='button';b.textContent=li.textContent;
      b.setAttribute('aria-pressed','false');
      b.addEventListener('click',()=>{vorteile.has(i)?vorteile.delete(i):vorteile.add(i);
        b.setAttribute('aria-pressed',vorteile.has(i));rechnen();});
      li.textContent='';li.appendChild(b);});
    const zeile=document.createElement('div');zeile.className='wurf-alarm';
    const minus=document.createElement('button'),plus=document.createElement('button'),stand=document.createElement('span');
    minus.type=plus.type='button';minus.textContent='−';plus.textContent='+';
    minus.setAttribute('aria-label',wert+' senken');plus.setAttribute('aria-label',wert+' erhöhen');
    minus.addEventListener('click',()=>{alarm=Math.max(1,alarm-1);alarmSelbst=true;rechnen();});
    plus.addEventListener('click',()=>{alarm=Math.min(3,alarm+1);alarmSelbst=true;rechnen();});
    zeile.append(minus,stand,plus);
    const los=document.createElement('div');los.className='wurf-los';
    const wuerfel=document.createElement('button');wuerfel.type='button';wuerfel.className='wurf-wuerfel';
    wuerfel.textContent='?';wuerfel.setAttribute('aria-label','Würfeln');
    const knopf=document.createElement('button');knopf.type='button';knopf.className='wurf-knopf';knopf.textContent='Würfeln';
    los.append(wuerfel,knopf);
    const selbst=document.createElement('p');selbst.className='wurf-hilfe wurf-hilfe-selbst';
    selbst.textContent='Selbst gewürfelt? Tippe deine Zahl an.';
    const pyramide=document.createElement('div');pyramide.className='wurf-pyramide';
    const tasten=[];let z=1;
    [2,3,4,5,6].forEach(breite=>{
      const r=document.createElement('div');r.className='wurf-reihe';
      for(let i=0;i<breite;i++,z++){
        const t=document.createElement('button');t.type='button';t.textContent=z;const n=z;
        t.addEventListener('click',()=>ergebnis(n));tasten.push(t);r.appendChild(t);}
      pyramide.appendChild(r);});
    const aus=document.createElement('div');aus.setAttribute('aria-live','polite');
    const ja=feld.querySelector('.wurf-ja');
    feld.insertBefore(zeile,ja);feld.insertBefore(los,ja);
    feld.insertBefore(selbst,ja);feld.insertBefore(pyramide,ja);feld.insertBefore(aus,ja);
    const ziel=()=>d.zahl+Math.min(6,3*vorteile.size)-3*(alarm-1);
    function rechnen(){
      if(!alarmSelbst)alarm=OB.alarmVor(nr);
      stand.textContent=wert+' '+alarm+' von 3';
      feld.querySelector('.wurf-zahl').textContent=ziel()+' oder weniger';
      tasten.forEach((t,i)=>t.classList.toggle('gut',i+1<=ziel()));
    }
    function zeigen(g){
      feld.classList.add('fertig');aus.innerHTML='';
      const box=document.createElement('div');box.className='wurf-ergebnis'+(g.ok?'':' schlecht');
      const kopf=document.createElement('p');const s=document.createElement('strong');
      s.textContent=(g.ok?'Geschafft':'Nicht geschafft')+' · du hast '+g.zahl+' gewürfelt ('+g.ziel+' oder weniger war nötig).';
      kopf.appendChild(s);
      const text=document.createElement('p');
      text.textContent=(g.ok?ja:feld.querySelector('.wurf-nein')).textContent.replace(/^[^:]+:\s*/,'');
      box.append(kopf,text);
      const knoepfe=document.createElement('div');knoepfe.className='wurf-knoepfe';
      const weiter=document.createElement('button');weiter.type='button';weiter.textContent='Weiter ↓';
      weiter.addEventListener('click',()=>{const w=abschnitt.querySelector('.entscheidungen');
        if(w)w.scrollIntoView({behavior:'smooth',block:'center'});});
      const neu=document.createElement('button');neu.type='button';neu.textContent='Zurücksetzen';
      neu.addEventListener('click',()=>{OB.wurfLoeschen(nr,idx);feld.classList.remove('fertig');aus.innerHTML='';
        tasten.forEach(t=>t.classList.remove('gewaehlt'));alarmSelbst=false;rechnen();});
      knoepfe.append(weiter,neu);box.appendChild(knoepfe);aus.appendChild(box);
    }
    function ergebnis(n){
      const ok=n<=ziel();
      const g={ok:ok,zahl:n,ziel:ziel(),alarm:alarm,wirkungen:ok?d.ja:d.nein};
      OB.wurfSpeichern(nr,idx,g);zeigen(g);
    }
    const wuerfeln=()=>ergebnis(1+Math.floor(Math.random()*20));
    wuerfel.addEventListener('click',wuerfeln);knopf.addEventListener('click',wuerfeln);
    const alt=OB.wurfLesen(nr,idx);
    if(alt){alarm=alt.alarm;rechnen();zeigen(alt);}else rechnen();
    document.addEventListener('ob-stand',()=>{if(!feld.classList.contains('fertig'))rechnen();});
  }
  const zaehler={};
  felder.forEach(f=>{const a=f.closest('details[id^="abschnitt-"]');const k=a?a.id:'';
    zaehler[k]=(zaehler[k]||0)+1;bauen(f,zaehler[k]);});
})();
