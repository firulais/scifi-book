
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
  box.innerHTML='<button class="lb-knopf" id="lb-zu" aria-label="Schließen">×</button>'
    +'<button class="lb-knopf" id="lb-zurueck" aria-label="Vorheriges Bild">‹</button>'
    +'<figure><img alt=""><figcaption></figcaption></figure>'
    +'<button class="lb-knopf" id="lb-weiter" aria-label="Nächstes Bild">›</button>';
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
    const bild=e.target.closest('img');
    if(bild&&!bild.closest('#lightbox')&&!bild.closest('.chip')){oeffnen(bild);return;}
    if(e.target===box||e.target===gross)schliessen();
  });
  box.querySelector('#lb-zu').addEventListener('click',schliessen);
  box.querySelector('#lb-zurueck').addEventListener('click',()=>{index=(index-1+bilder.length)%bilder.length;zeigen();});
  box.querySelector('#lb-weiter').addEventListener('click',()=>{index=(index+1)%bilder.length;zeigen();});
  document.addEventListener('keydown',e=>{
    if(!box.classList.contains('offen'))return;
    if(e.key==='Escape')schliessen();
    if(e.key==='ArrowLeft')box.querySelector('#lb-zurueck').click();
    if(e.key==='ArrowRight')box.querySelector('#lb-weiter').click();
  });
  let startX=null;
  box.addEventListener('touchstart',e=>startX=e.touches[0].clientX,{passive:true});
  box.addEventListener('touchend',e=>{
    if(startX===null||bilder.length<2)return;
    const dx=e.changedTouches[0].clientX-startX;
    if(Math.abs(dx)>50)(dx<0?box.querySelector('#lb-weiter'):box.querySelector('#lb-zurueck')).click();
    startX=null;
  },{passive:true});
})();

