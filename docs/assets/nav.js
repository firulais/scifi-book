// Mobile Navigation für die Hörbuch-Seiten (laden kein app.js).
// Gleicher Block wie am Ende von assets/app.js.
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
