// Mobile Navigation für die Hörbuch-Seiten (laden kein app.js).
// Gleicher Block wie am Ende von assets/app.js.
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
    [2,'Paper Flag','titel-paper-flag',[['','roman2.html','hoerbuch2.html']],'missionen2.html'],
    [3,'Two Lieutenants','titel-two-lieutenants',[['','roman3.html','hoerbuch3.html']],'missionen3.html'],
    [4,'No Orders','band4/titel-mara-orc',[['PanO','roman4.html','hoerbuch4.html'],['ALEPH','roman4-aleph.html','hoerbuch4-aleph.html']],'missionen4.html'],
    [5,'The Licence','band5/titel-mara-swiss-guard',[['PanO','roman5.html','hoerbuch5.html'],['ALEPH','roman5-aleph.html','hoerbuch5-aleph.html']],'missionen5.html']];
  const a=(ziel,text,klasse)=>'<a href="'+ziel+'" class="'+(klasse||'')+(ziel.split('#')[0]===hier?' hier':'')+'">'+text+'</a>';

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
.bm-spur span{width:70px;flex:none;font-size:12px;color:#c3ced8;overflow:hidden}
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
    '<div class="bm-figuren" hidden>'+a('charaktere.html','Band 1–3')+a('charaktere4.html','Band 4')+a('charaktere5.html','Band 5')+'</div>'+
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
  new MutationObserver(()=>{knopf.textContent=header.classList.contains('menue-offen')?'✕':'☰';})
    .observe(header,{attributes:true,attributeFilter:['class']});
})();
