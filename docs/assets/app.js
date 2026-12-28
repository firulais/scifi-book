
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
