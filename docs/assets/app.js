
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
  document.querySelectorAll('[data-figur]').forEach(el=>{
    el.style.display=(!q||el.dataset.figur.includes(q))&&(!f||el.dataset.fraktion===f)?'':'none';});
  const z=document.getElementById('treffer');
  if(z)z.textContent=[...document.querySelectorAll('[data-figur]')].filter(e=>e.style.display!=='none').length+' Charaktere';
}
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
    if(bild&&!bild.closest('#lightbox')&&!bild.closest('.chip')){oeffnen(bild);return;}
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


// Gelesen-Marker je Abschnitt (KONZEPT-GELESEN-MARKER.md, Rinaldo 2026-12-28):
// automatisch plus manuell, Hörbuch zählt mit, Fortschritt anzeigen.
(function(){
  const datei=location.pathname.split('/').pop()||'';
  const m=datei.match(/^roman([0-9])?\.html$/);
  const abschnitte=[...document.querySelectorAll('details[id^="abschnitt-"]')];
  if((!m&&datei!=='roman-shasvastii.html')||!abschnitte.length)return;
  // Shasvastii-Track: eigener Gelesen-Speicher (roman-shasvastii -> band1-shasvastii),
  // getrennt vom PanO-Track (band1).
  const band=datei==='roman-shasvastii.html'?'1-shasvastii':(m[1]?parseInt(m[1],10):1);
  const schluessel='open-or-burn-gelesen-band'+band;
  const missionSchluessel='open-or-burn-gespielt-band'+band;
  function laden(k){try{return new Set(JSON.parse(localStorage.getItem(k)||'[]'));}catch(e){return new Set();}}
  let gelesen=laden(schluessel), gespielt=laden(missionSchluessel);
  const speichern=()=>{localStorage.setItem(schluessel,JSON.stringify([...gelesen].sort((a,b)=>a-b)));
    localStorage.setItem(missionSchluessel,JSON.stringify([...gespielt].sort((a,b)=>a-b)));};
  const nrVon=el=>parseInt(el.id.replace('abschnitt-',''),10);
  const haupt=abschnitte.filter(el=>el.querySelector(':scope > summary')?.textContent.includes('Haupttrack'));
  const hauptNrn=haupt.map(nrVon);
  // Fortschrittsanzeige
  const box=document.createElement('div');box.className='gelesen-fortschritt';box.id='gelesen-fortschritt';
  box.innerHTML='<p class="gelesen-stand"></p><p class="gelesen-akte"></p>'
    +'<p><button type="button" id="gelesen-weiter">Weiterlesen: erster ungelesener Haupttrack-Abschnitt</button> '
    +'<button type="button" id="gelesen-reset">Gelesen-Marker zurücksetzen</button></p>';
  const weiterAlt=document.getElementById('weiterlesen');
  if(weiterAlt)weiterAlt.after(box);else document.querySelector('main')?.prepend(box);
  function fortschritt(){
    const hauptGelesen=hauptNrn.filter(n=>gelesen.has(n)).length;
    box.querySelector('.gelesen-stand').textContent=
      'Gelesen: '+gelesen.size+' von '+abschnitte.length+' Abschnitten · Haupttrack: '+hauptGelesen+' von '+hauptNrn.length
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
  document.querySelectorAll('details[id^="mission-"][id$="-spielen"]').forEach(el=>{
    const n=parseInt(el.id.replace(/[^0-9]/g,''),10), summary=el.querySelector(':scope > summary');
    if(!summary)return;
    const knopf=document.createElement('button');
    knopf.type='button';knopf.className='gelesen-knopf';
    const zeigen=()=>{knopf.textContent=gespielt.has(n)?'✓ Gespielt':'○ Gespielt';
      knopf.setAttribute('aria-pressed',gespielt.has(n)?'true':'false');
      el.classList.toggle('gelesen',gespielt.has(n));};
    knopf.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();
      gespielt.has(n)?gespielt.delete(n):gespielt.add(n);speichern();zeigen();fortschritt();});
    summary.appendChild(knopf);zeigen();
  });
  box.querySelector('#gelesen-weiter').addEventListener('click',()=>{
    const ziel=hauptNrn.find(n=>!gelesen.has(n));
    if(ziel===undefined){alert('Haupttrack komplett gelesen.');return;}
    oeffne('abschnitt-'+ziel);
  });
  box.querySelector('#gelesen-reset').addEventListener('click',()=>{
    if(!confirm('Alle Gelesen- und Gespielt-Marker für Band '+band+' löschen?'))return;
    gelesen.clear();gespielt.clear();speichern();
    abschnitte.forEach(el=>{el.classList.remove('gelesen');
      const k=el.querySelector(':scope > summary .gelesen-knopf');
      if(k){k.textContent='○ Gelesen';k.setAttribute('aria-pressed','false');}});
    document.querySelectorAll('details[id^="mission-"][id$="-spielen"]').forEach(el=>{
      el.classList.remove('gelesen');
      const k=el.querySelector(':scope > summary .gelesen-knopf');
      if(k){k.textContent='○ Gespielt';k.setAttribute('aria-pressed','false');}});
    fortschritt();
  });
  fortschritt();
})();

// Mobile Navigation kompakt (KONZEPT-MOBILE-NAVIGATION.md, Rinaldo 2026-12-28):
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

// Auswahl automatisch ins Zustandsblatt (KONZEPT-ZUSTANDSBLATT-AUTO.md,
// Rinaldo 2026-12-28): Entscheidung antippen speichert sie im Browser
// (je Band/Track getrennt, wie Gelesen-Marker) und trägt die Wirkungen
// aus den eckigen Klammern ins Zustandsblatt ein. Jedes Feld händisch
// überschreibbar; händische Änderungen fasst die Automatik nicht an.
(function(){
  const datei=location.pathname.split('/').pop()||'';
  const m=datei.match(/^roman([0-9])?\.html$/);
  const abschnitte=[...document.querySelectorAll('details[id^="abschnitt-"]')];
  if((!m&&datei!=='roman-shasvastii.html')||!abschnitte.length)return;
  const band=datei==='roman-shasvastii.html'?'1-shasvastii':(m[1]?parseInt(m[1],10):1);
  const auswahlSchluessel='open-or-burn-auswahl-band'+band;
  const manuellSchluessel='open-or-burn-zustand-manuell-band'+band;
  function laden(k){try{return JSON.parse(localStorage.getItem(k)||'{}');}catch(e){return {};}}
  let auswahl=laden(auswahlSchluessel), manuell=laden(manuellSchluessel);
  const speichern=()=>{localStorage.setItem(auswahlSchluessel,JSON.stringify(auswahl));
    localStorage.setItem(manuellSchluessel,JSON.stringify(manuell));};
  // Zustandsblatt finden und Automatik-Feld oben einsetzen
  const blatt=[...document.querySelectorAll('details.klapp')].find(d=>
    (d.querySelector(':scope > summary')?.textContent||'').trim().startsWith('Zustandsblatt'));
  if(!blatt)return;
  const inhalt=blatt.querySelector(':scope > .klapp-inhalt')||blatt;
  const panel=document.createElement('div');panel.className='zustand-auto';panel.id='zustand-auto';
  inhalt.prepend(panel);
  const KATEGORIEN=['Informationen','Beziehungen','Schulden','Ruf','Zeit','Alarmstufe',
    'Tarnung','EI-Druck','Samen','Risiko','Verletzungen','Belastung','Erinnerungen',
    'Gedenkliste','Zweite Sicht','Mission','Zustand','Sonstiges','Getroffene Entscheidungen'];
  // Erklärung je Wert (Rinaldo 2026-12-28): zum Aufklappen an jedem
  // Feld, mehr Text darin, plus Übersicht „Was bedeuten die Werte?".
  const ERKLAERUNG={
    'Alarmstufe':'Wie sehr die Gegenseite schon auf dich aufmerksam geworden ist. 0 heißt: Niemand weiß, dass du da bist. 3 heißt: Sie jagen dich offen. Steigt durch laute Aktionen, Fehler und Verrat — und entscheidet, wie schwer die nächste Mission wird.',
    'Zeit':'Wie viel Zeit dir noch bleibt, bis eine Frist abläuft. Zeit verliert man durch Umwege, Gespräche und Warten. Ist sie weg, entscheidet die Geschichte ohne dich weiter.',
    'Zielpunkte':'Punkte aus den Missionen für erreichte Ziele. Sie zeigen am Ende, wie gut deine Seite war — und ob der Sieg einer war oder nur Überleben.',
    'Ruf':'Was diese Seite von dir hält. Guter Ruf öffnet Türen, Gespräche und Hilfe. Schlechter Ruf schließt sie — Menschen erinnern sich, was du getan hast.',
    'Schulden':'Wer wem etwas schuldet: Geld, einen Gefallen, ein Leben. Schulden kann man einfordern, wenn man sie braucht — und sie holen einen ein, wenn man es am wenigsten will.',
    'Informationen':'Was du weißt und andere nicht: Namen, Codes, Pläne. Wissen hilft in Gesprächen und Missionen und senkt Zielzahlen, weil du vorbereitet bist.',
    'Ausrüstung':'Was du dabeihast. Das Richtige zur Hand zu haben entscheidet manche Szene — was du nicht hast, kannst du nicht benutzen.',
    'Beziehungen':'Wie nah dir ein Mensch steht. Vertrauen bringt Hilfe, Warnungen und zweite Chancen. Gebrochenes Vertrauen kostet all das — oft für immer.',
    'Verletzungen':'Wer verwundet ist und wie schwer. Verletzte kämpfen schlechter, brauchen Hilfe und können an einer Wunde sterben, wenn niemand sich kümmert.',
    'Belastung':'Wie viel ein Mensch innerlich schon trägt: Angst, Schuld, Trauer. Zu viel Belastung macht Fehler wahrscheinlicher — irgendwann bricht jeder.',
    'Gedenkliste':'Die Namen der Toten und wer sie waren. Kein Tod ohne Namen: Hier bleibt, was von ihnen bleibt, und andere Figuren reagieren darauf.',
    'Tarnung':'Wie gut die Zelle verborgen bleibt. 3 heißt unsichtbar, 0 heißt aufgeflogen. Fällt die Tarnung, wird aus Jägern Gejagte.',
    'EI-Druck':'Wie stark die Evolved Intelligence auf die Zelle drückt. Mehr Druck heißt weniger eigene Entscheidungen — irgendwann gehorcht man nur noch.',
    'Samen':'Der Zustand der Samen: lebend, sterbend oder lernend. Was aus ihnen wird, entscheidet, ob die Zelle eine Zukunft hat.',
    'Risiko':'Wie gefährlich deine Lage gerade ist. Mehr Risiko heißt: Mehr kann schiefgehen, und der Preis für Fehler steigt.',
    'Erinnerungen':'Was dich geprägt hat — Kindheit, Verlust, Liebe. Erinnerungen verändern, wie Figuren auf dich reagieren und was du selbst erträgst.',
    'Zweite Sicht':'Was die andere Seite gerade tut, während du handelst. Sie wartet nicht auf dich — ihre Pläne laufen weiter.',
    'Mission':'Stand und Ergebnis der Missionen zwischen den Akten. Ihr Ausgang verändert den Roman: Wer lebt, wer weiß was, wer schuldet wem.',
    'Zustand':'Die allgemeine Lage deiner Seite. Der schnelle Überblick: Steht es gerade gut — oder kippt alles?',
    'Sonstiges':'Alles, was in keine andere Schublade passt. Trotzdem wichtig: Kleine Dinge entscheiden später oft große Szenen.',
    'Getroffene Entscheidungen':'Dein Weg durch die Geschichte, Abschnitt für Abschnitt. Hier kannst du nachsehen, was du gewählt hast — und was es gekostet hat.',
    'Namen gelernt':'Namen, die du kennst und richtig aussprechen kannst. Wer einen Namen kennt, kann einen Menschen erreichen statt nur eine Figur.',
    'Missionsergebnisse':'Wie die fünf Missionen ausgegangen sind. Siege und Niederlagen wirken in den Roman zurück und in den nächsten Band.',
    'Ausgangsstufe':'Wie deine Geschichte endet. Die Stufe entscheidet, was in den nächsten Band mitgeht: Ruf, Schulden, Überlebende, offene Fäden.',
    'Datenkern':'Der Kern mit den Daten aller an Bord. Geschlossen, offen, gelöscht oder verkauft — jede Wahl verändert, wer Macht über wen hat.',
    'Liste':'Die Namensliste der Einheit. Wer draufsteht, zählt und wird bezahlt. Wer fehlt, wurde vergessen, gestrichen — oder ist die fehlende Person.'};
  function erklaerungKlapp(satz){
    const d=document.createElement('details');d.className='zustand-erklaerung-klapp';
    const s=document.createElement('summary');s.textContent='Was bedeutet das?';
    const p=document.createElement('p');p.textContent=satz;
    d.append(s,p);return d;
  }
  function erklaerungFuer(name){
    const n=name.toLowerCase();
    for(const k in ERKLAERUNG)if(n.includes(k.toLowerCase()))return ERKLAERUNG[k];
    return '';
  }
  // Übersicht aller Werte oben im Zustandsblatt (auch Band 2/3 ohne Eingabefelder)
  const werte=document.createElement('details');werte.className='zustand-werte';
  const wsum=document.createElement('summary');wsum.textContent='Was bedeuten die Werte?';
  const wliste=document.createElement('ul');
  ['Alarmstufe','Zeit','Zielpunkte','Ruf','Schulden','Informationen','Ausrüstung',
   'Beziehungen','Verletzungen','Belastung','Gedenkliste','Tarnung','EI-Druck',
   'Samen','Risiko','Ausgangsstufe'].forEach(k=>{
    const li=document.createElement('li');
    const d=erklaerungKlapp(ERKLAERUNG[k]);
    d.querySelector('summary').textContent=k;
    li.appendChild(d);wliste.appendChild(li);});
  werte.append(wsum,wliste);panel.appendChild(werte);
  // Erklärung unter jedes händische Feld (Band 1 / Shasvastii)
  blatt.querySelectorAll('[data-zustand]').forEach(feld=>{
    const satz=erklaerungFuer(feld.dataset.zustand);
    if(!satz)return;
    feld.before(erklaerungKlapp(satz));
  });
  function kategorie(name){
    const n=name.trim().toLowerCase();
    if(n.startsWith('information'))return 'Informationen';
    if(n.startsWith('beziehung'))return 'Beziehungen';
    if(n.startsWith('schuld'))return 'Schulden';
    if(n.startsWith('ruf'))return 'Ruf';
    if(n==='zeit'||n.startsWith('zeit '))return 'Zeit';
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
    if(n.startsWith('zustand'))return 'Zustand';
    return 'Sonstiges';
  }
  function berechnen(){
    const summen={}, texte={};
    const eintraege=Object.entries(auswahl).sort((a,b)=>a[0]-b[0]);
    eintraege.forEach(([von,e])=>{
      (e.wirkungen||[]).forEach(w=>{
        w.split(/,\s*(?=[A-ZÄÖÜ][^:]{0,30}:)/).forEach(teil=>{
          teil=teil.trim();if(!teil)return;
          const zahl=teil.match(/^(.*?)\s*([+−-])\s*(\d+)$/);
          const kopf=teil.split(':')[0];
          const kat=kategorie(kopf);
          if(zahl){
            let label=zahl[1].trim();
            if(label.includes(':'))label=label.split(':').slice(1).join(':').trim()||kopf.trim();
            if(label.toLowerCase()===kopf.trim().toLowerCase()||label.toLowerCase()===kat.toLowerCase())label='Summe';
            const wert=(zahl[2]==='+'?1:-1)*parseInt(zahl[3],10);
            summen[kat]=summen[kat]||{};summen[kat][label]=(summen[kat][label]||0)+wert;
          }else{
            let label=teil.includes(':')?teil.split(':').slice(1).join(':').trim():teil;
            if(!label)label=teil;
            texte[kat]=texte[kat]||[];
            const zeile=label+' (§'+von+')';
            if(!texte[kat].includes(zeile))texte[kat].push(zeile);
          }
        });
      });
    });
    const felder={};
    KATEGORIEN.forEach(kat=>{
      const zeilen=[];
      Object.entries(summen[kat]||{}).forEach(([label,wert])=>
        zeilen.push(label+' '+(wert>0?'+'+wert:wert)));
      (texte[kat]||[]).forEach(z=>zeilen.push(z));
      if(zeilen.length)felder[kat]=zeilen.join('\n');
    });
    if(eintraege.length)felder['Getroffene Entscheidungen']=eintraege.map(([von,e])=>
      '§'+von+' → §'+e.ziel+': '+e.text).join('\n');
    return felder;
  }
  function zeigen(){
    const auto=berechnen();
    const anzahl=Object.keys(auswahl).length;
    panel.innerHTML='';
    const kopf=document.createElement('p');
    kopf.innerHTML='<strong>Automatisch aus deinen Entscheidungen:</strong> '
      +anzahl+' Entscheidung'+(anzahl===1?'':'en')+' getroffen. '
      +'Die Wirkungen in den eckigen Klammern stehen unten im Zustandsblatt. '
      +'Händisch ändern geht immer — deine Änderung bleibt stehen.';
    panel.appendChild(kopf);panel.appendChild(werte);
    if(!anzahl&&!Object.keys(manuell).length){
      const leer=document.createElement('p');leer.className='zustand-auto-leer';
      leer.textContent='Noch keine Entscheidung angetippt. Sobald du eine Auswahl triffst, trägt sie sich hier ein.';
      panel.appendChild(leer);
    }
    KATEGORIEN.forEach(kat=>{
      if(!(kat in auto)&&!(kat in manuell))return;
      const label=document.createElement('label');label.className='zustand-auto-feld';
      const titel=document.createElement('span');
      titel.textContent=kat+(kat in manuell?' · händisch geändert':'');
      const feld=document.createElement('textarea');
      feld.value=(kat in manuell)?manuell[kat]:auto[kat];
      feld.rows=Math.min(12,Math.max(1,feld.value.split('\n').length));
      feld.setAttribute('aria-label',kat);
      feld.addEventListener('input',()=>{
        manuell[kat]=feld.value;speichern();
        titel.textContent=kat+' · händisch geändert';});
      label.appendChild(titel);
      const satz=erklaerungFuer(kat);
      if(satz)label.appendChild(erklaerungKlapp(satz));
      label.appendChild(feld);panel.appendChild(label);
    });
    const knoepfe=document.createElement('p');
    const neu=document.createElement('button');neu.type='button';
    neu.textContent='Automatisch neu berechnen';
    neu.title='Händische Änderungen verwerfen und Werte aus der Auswahl neu eintragen';
    neu.addEventListener('click',()=>{manuell={};speichern();zeigen();});
    const reset=document.createElement('button');reset.type='button';
    reset.textContent='Auswahl zurücksetzen';
    reset.addEventListener('click',()=>{
      if(!confirm('Alle getroffenen Entscheidungen und Einträge für Band '+band+' löschen?'))return;
      auswahl={};manuell={};speichern();markieren();zeigen();});
    knoepfe.append(neu,document.createTextNode(' '),reset);
    panel.appendChild(knoepfe);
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
      const klammer=roh.match(/\[(.*?)\]\s*→/);
      const text=roh.replace(/\s*\[.*?\]\s*→.*$/,'').replace(/\s*→\s*Abschnitt\s*\d+\s*$/,'').trim();
      auswahl[von]={ziel:ziel,text:text,
        wirkungen:klammer?klammer[1].split(';').map(s=>s.trim()).filter(Boolean):[]};
      speichern();markieren();zeigen();
    });
  });
  markieren();zeigen();
})();
