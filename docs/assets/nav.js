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
