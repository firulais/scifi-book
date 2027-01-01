// Namen im Roman antippen (KONZEPT-NAMEN-OVERLAY.md). Daten: figuren-<Seite>.js
(function(){
const D=window.FIGUREN_DATEN; if(!D)return;
const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
const sperre=new Set(D.sperre);
const alle=[...Object.keys(D.formen),...D.sperre].sort((a,b)=>b.length-a.length);
const muster=new RegExp('(?<![\\p{L}\\p{N}-])('+alle.map(esc).join('|')+')(s|’|\')?(?![\\p{L}\\p{N}-])','gu');
const AUS='a,button,summary,figcaption,h1,h2,h3,h4,h5,h6,table,.wurf,.entscheidungen,.chips,.figurkarte,.mission-karte,.fig';

function markiere(abschnitt){
  if(abschnitt.dataset.namen)return; abschnitt.dataset.namen='1';
  abschnitt.querySelectorAll('p').forEach(p=>{
    const gang=document.createTreeWalker(p,NodeFilter.SHOW_TEXT), texte=[];
    while(gang.nextNode()){const k=gang.currentNode; if(!k.parentElement.closest(AUS))texte.push(k);}
    texte.forEach(k=>{
      const t=k.nodeValue; let ende=0, teile=null;
      for(const m of t.matchAll(muster)){
        if(sperre.has(m[1]))continue;
        teile=teile||document.createDocumentFragment();
        teile.append(t.slice(ende,m.index));
        const s=document.createElement('span');
        s.className='fig'; s.dataset.fig=D.formen[m[1]]; s.textContent=m[0];
        s.tabIndex=an?0:-1; if(an)s.setAttribute('role','button');
        teile.append(s); ende=m.index+m[0].length;
      }
      if(teile){teile.append(t.slice(ende)); k.replaceWith(teile);}
    });
  });
}

const stil=document.createElement('style');
stil.textContent=`
.namen-an .fig{text-decoration:underline dotted color-mix(in srgb,var(--akzent) 75%,transparent) 1.5px;text-underline-offset:4px;cursor:pointer}
.namen-an .fig.aktiv{background:color-mix(in srgb,var(--akzent) 20%,transparent);border-radius:4px}
#namen-schalter{text-decoration:underline dotted var(--akzent) 2px;text-underline-offset:4px}
#namen-schalter[aria-pressed=false]{opacity:.5;text-decoration:none}
#fig-grund{position:fixed;inset:0;z-index:60;background:rgba(5,8,11,.5);display:none;align-items:flex-end;justify-content:center}
#fig-grund.offen{display:flex}
#fig-blatt{position:relative;width:100%;max-width:440px;max-height:85vh;overflow:auto;background:var(--karte);color:var(--text);border-top:1px solid var(--linie);border-radius:24px 24px 0 0;padding:10px 22px calc(20px + env(safe-area-inset-bottom));box-shadow:0 -12px 40px #0008}
#fig-blatt .griff{width:44px;height:5px;border-radius:3px;background:var(--linie);margin:0 auto 16px}
#fig-zu{position:absolute;right:16px;top:16px;width:40px;height:40px;border-radius:50%;border:0;background:var(--bg);color:var(--muted);font-size:1.1rem;cursor:pointer}
#fig-blatt .kopf-zeile{display:flex;gap:16px;align-items:center;padding-right:40px;margin-bottom:14px}
#fig-bild{width:96px;height:96px;flex:none;border-radius:50%;border:3px solid var(--akzent);overflow:hidden;display:grid;place-items:center;font-size:1.8rem;font-weight:800;color:var(--akzent)}
#fig-bild img{width:100%;height:100%;object-fit:cover;margin:0;border-radius:0}
#fig-name{font-size:1.5rem;line-height:1.2;margin:0}
#fig-rolle{color:var(--akzent);font-size:.9rem;font-weight:600;margin:4px 0 0;line-height:1.35}
#fig-text{margin:0 0 18px;line-height:1.6}
#fig-blatt a.ganz{display:block;border:1.5px solid var(--akzent);color:var(--akzent);border-radius:12px;text-align:center;padding:10px;font-weight:700;text-decoration:none}
#fig-blatt .warnung{text-align:center;color:var(--muted);font-size:.82rem;margin:6px 0 0}
@media(min-width:700px){#fig-grund{align-items:center}#fig-blatt{border-radius:20px;border:1px solid var(--linie)}#fig-blatt .griff{visibility:hidden}}`;
document.head.append(stil);

const grund=document.createElement('div'); grund.id='fig-grund';
grund.innerHTML='<div id="fig-blatt" role="dialog" aria-modal="true" aria-labelledby="fig-name"><div class="griff"></div>'
 +'<button type="button" id="fig-zu" aria-label="Schließen">✕</button>'
 +'<div class="kopf-zeile"><div id="fig-bild"></div><div><h2 id="fig-name"></h2><p id="fig-rolle"></p></div></div>'
 +'<p id="fig-text"></p><a class="ganz">Ganze Figur ansehen</a><p class="warnung">Achtung, dort stehen Spoiler.</p></div>';
document.body.append(grund);
const $=id=>grund.querySelector('#'+id);
let zurueck=null;
function zeige(nr,von){
  const f=D.figuren[nr]; if(!f)return false;
  zurueck=von||null; von?.classList.add('aktiv');
  $('fig-name').textContent=f.n; $('fig-rolle').textContent=f.r; $('fig-text').textContent=f.t;
  const b=$('fig-bild');
  if(f.b){const i=new Image(); i.src=f.b; i.alt=f.n; b.replaceChildren(i);}
  else b.textContent=f.n.replace(/^((Dr\.|Die|Hauptmann|Hauptmännin|Hauptmannin|Leutnant|Leutnantin|Oberleutnant|Sergeant|Korporal|Major|Oberst|Inspektorin|Inspektor|Frau|Herr) )+/,'').split(' ').map(w=>w.replace(/[^\p{L}\p{N}]/gu,'')[0]||'').slice(0,2).join('');
  grund.querySelector('a.ganz').href='charaktere.html#figur-'+nr;
  grund.classList.add('offen'); document.body.style.overflow='hidden';
  $('fig-zu').focus({preventScroll:true}); return true;
}
function zu(){
  grund.classList.remove('offen'); document.body.style.overflow='';
  zurueck?.classList.remove('aktiv'); zurueck?.focus?.({preventScroll:true}); zurueck=null;
}
grund.addEventListener('click',e=>{if(e.target===grund||e.target.closest('#fig-zu'))zu();});
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'&&grund.classList.contains('offen'))zu();
  const s=e.target.closest?.('.fig');
  if(an&&s&&(e.key==='Enter'||e.key===' ')){e.preventDefault();zeige(s.dataset.fig,s);}
});
document.addEventListener('click',e=>{const s=e.target.closest('.fig'); if(an&&s)zeige(s.dataset.fig,s);});
// Figuren-Chips zeigen dasselbe wie das Overlay (ersetzt die Karte mit den langen Texten)
const alt=window.zeigeFigurRoman;
window.zeigeFigurRoman=(nr,knopf)=>{if(!zeige(nr,knopf)&&alt)alt(nr,knopf);};

let an=true; try{an=localStorage.getItem('dwc-namen')!=='aus';}catch(e){}
const schalter=document.createElement('button'); schalter.type='button'; schalter.id='namen-schalter'; schalter.textContent='Aa';
const thema=document.getElementById('thema');
if(thema){schalter.className=thema.className; thema.before(schalter);}
function stelle(){
  document.documentElement.classList.toggle('namen-an',an);
  schalter.setAttribute('aria-pressed',an); schalter.title='Namen markieren';
  schalter.setAttribute('aria-label','Namen im Text markieren: '+(an?'an':'aus'));
  document.querySelectorAll('.fig').forEach(s=>{s.tabIndex=an?0:-1; an?s.setAttribute('role','button'):s.removeAttribute('role');});
}
schalter.addEventListener('click',()=>{an=!an; try{localStorage.setItem('dwc-namen',an?'an':'aus');}catch(e){} stelle();});
stelle();

const ist=el=>el.tagName==='DETAILS'&&el.id.startsWith('abschnitt-');
document.addEventListener('toggle',e=>{if(ist(e.target)&&e.target.open)markiere(e.target);},true);
document.querySelectorAll('details[open][id^="abschnitt-"]').forEach(markiere);
})();
