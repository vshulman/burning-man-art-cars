// The car picker: arrows beside the name, and the garage, a page where every car stands, ready or still loading.
import {KINDS} from './kinds.js';
const $=q=>document.querySelector(q),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
// go(i): switch to car i. step(d): the next or previous one. lineup(): the row of cars on the playa. mode(): 'show', 'row' or 'drive'
export function makeGarage({CARS,go,step,lineup,mode,share}){const n=CARS.length;
 const arrow=(d,l)=>{const b=el('button','ar');b.setAttribute('aria-label',l);b.innerHTML=`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d<0?'M15.500 3.500 7 12l8.500 8.500':'M8.500 3.500 17 12l-8.500 8.500'}"/></svg>`;b.onclick=()=>step(d);return b};
 const pk=el('nav','ui');pk.id='pk';pk.setAttribute('aria-label','Change car');pk.append(arrow(-1,'Previous car'),arrow(1,'Next car'));$('#info').after(pk);
 const gb=el('button','alt','Garage');gb.id='gb';gb.onclick=()=>open(true);$('#go').after(gb);
 // links to more about the car stand under its description: its source, and its entry in the art car archive if it has one
 const lk=el('p'),ca=el('a');lk.id='lks';ca.id='cat';ca.target='_blank';ca.rel='noopener';ca.append(el('span','','Mutant Vehicles archive'),el('span','','Archive'));lk.append($('#src'),ca);$('#ds').after(lk);
 const gar=el('dialog');gar.id='gar';gar.setAttribute('aria-labelledby','garh');const hd=el('header'),h=el('h2','','Garage'),cnt=el('p'),ln=el('button','alt','See the lineup'),x=el('button','alt','Close'),list=el('div','cars');
 h.id='garh';hd.append(h,cnt,ln,x);ln.onclick=()=>{open(false);lineup()};x.onclick=()=>open(false);const kn=el('nav','kn');kn.setAttribute('aria-label','Kinds of cars');gar.append(hd,kn,list);document.body.append(gar);
 const cells=[];let up=0;const count=()=>cnt.textContent=up<n?`${up} of ${n} ready, the rest are still rolling in`:`All ${n} cars are ready`;
 const dock=CARS.map((c,i)=>{const b=el('button','car ld'),p=el('span','pic'),s=el('small'),name=c.y+' '+c.n;p.style.backgroundPosition=i*100/(n-1)+'% 0';p.style.backgroundSize=n*100+'% 100%';b.append(p,el('b','',c.y),el('strong','',c.n),s,el('i'));const w=el('div','cw'),sh=el('button','csh');sh.title='Share '+c.n;sh.setAttribute('aria-label','Share '+c.n);sh.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 15V3M7.500 7.500 12 3l4.500 4.500M6 11.500H4.500V21h15v-9.500H18"/></svg>';sh.onclick=()=>share(i,sh);w.append(b,sh);cells.push(w);b.onclick=()=>{open(false);go(i)};let ok=0;
  const st=(k,say,x,q)=>{b.className='car '+k;b.setAttribute('aria-label',name+say);b.style.setProperty('--p',q||0);if(s.textContent!=x)s.textContent=x},set=v=>{if(v!=ok){up+=v-ok;ok=v;count()}};st('ld',', not loaded yet','');
  return{b,p(q){set(0);st('ld in',', loading',q>=99?'Almost ready':'Loading '+q+'%',Math.max(4,q))},ready(){set(1);st('','','')},idle(){set(0);st('ld',', not loaded yet','')},fail(){set(0);st('no',', could not load. Try again','Could not load, try again')}}});count();
 // one heading per kind, its cars by year, and a button that jumps to it
 const ids=new Set(KINDS.map(k=>k[0])),secs=[];for(const[id,name]of[...KINDS,['','More cars']]){const m=CARS.map((c,i)=>i).filter(i=>id?CARS[i].kind==id:!ids.has(CARS[i].kind)).sort((a,b)=>(CARS[a].y||9999)-(CARS[b].y||9999)||a-b);if(!m.length)continue;
  const h=el('h3','',name),b=el('button','',name);h.tabIndex=-1;b.onclick=()=>{want={h,b};mark();h.focus({preventScroll:true});h.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})};kn.append(b);list.append(h,...m.map(i=>cells[i]));secs.push({h,b})}
 // the last groups can't always reach the top, so the button you pressed stays lit until you scroll yourself
 let cur,want;const mark=()=>{const t=kn.getBoundingClientRect().bottom+24,end=gar.scrollTop+gar.clientHeight>=gar.scrollHeight-2;let s=secs[0];for(const q of secs)if(q.h.getBoundingClientRect().top<=t)s=q;if(end&&gar.scrollTop>2)s=secs.at(-1);if(want)s=want;if(cur&&s.h==cur.h)return;cur&&cur.b.removeAttribute('aria-current');cur=s;s.b.setAttribute('aria-current','true');kn.scrollLeft=s.b.offsetLeft-kn.offsetLeft-(kn.clientWidth-s.b.offsetWidth)/2};gar.addEventListener('scroll',mark,{passive:true});for(const t of['wheel','touchmove','keydown'])gar.addEventListener(t,()=>want=0,{passive:true});
 function open(v){if(v==gar.open)return;if(!v)return gar.close();list.classList.add('on');dispatchEvent(new Event('blur'));gar.showModal();const e=list.querySelector('[aria-pressed=true]');if(e)e.focus({preventScroll:true});gar.scrollTop=0;want=0;mark()}
 // back to the keys that drive
 gar.addEventListener('close',()=>{if(mode()=='drive')$('#c').focus({preventScroll:true})});
 addEventListener('keydown',e=>{if(gar.open){e.stopImmediatePropagation();return}
  if(mode()=='show'&&!$('#cred').open&&(e.code=='ArrowLeft'||e.code=='ArrowRight')&&!e.target.matches('input')&&!e.repeat){e.preventDefault();step(e.code=='ArrowLeft'?-1:1)}},true);
 return{dock,open}}
