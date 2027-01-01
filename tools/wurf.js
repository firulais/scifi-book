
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
    wuerfel.textContent='20';wuerfel.setAttribute('aria-label','Würfeln');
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
