// Sharing: the button that names the car, the note that says what the link holds, and the share icons in the garage
import {PIECES} from './art.js';
import {at,CITY_R} from './world.js';
import {toLink} from './link.js';
const $=q=>document.querySelector(q),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const Tm=at(12,CITY_R),low1=n=>/^[A-Z][a-z]+( [a-z]+)+$/.test(n)?'the '+n.toLowerCase():n.replace(/^The /,'the ');
// where a car stands, in words
export function whereIs(x,z){const d=(q)=>Math.hypot(q.x-x,q.z-z);if(Math.hypot(x,z)<45)return'at the Man';if(d(Tm)<50)return'at the Temple';
 let b=null,m=30;for(const p of PIECES)if(p.n&&d(p)-p.rad<m){m=d(p)-p.rad;b=p}if(b)return'by '+low1(b.n);
 const c=(Math.atan2(x,-z)/Math.PI*6+12)%12,R=Math.hypot(x,z);return c>1.9&&c<10.1&&R>CITY_R-55?'on the Esplanade':R>CITY_R+60?'in deep playa':'on the playa'}
export const whenIs=t=>t<5.9?'before sunrise':t<7.5?'sunrise':t<11?'morning':t<14.5?'midday':t<18.8?'afternoon':t<20.15?'sunset':t<20.9?'dusk':'night';
export const SKY=['','',', dust storm',', after rain',', rolling dust'];
// now(): the scene on screen, as toLink wants it. touch: a phone or tablet, which has a share sheet of its own
export function makeShare({CARS,now,touch}){const b=$('#share'),full=el('span','fn'),sn=el('span','sn'),note=el('div'),say=el('span'),shl=el('input');let T=0;
 b.textContent='Share ';b.append(full,sn);note.id='shn';say.setAttribute('role','status');shl.id='shl';shl.readOnly=true;shl.hidden=true;shl.setAttribute('aria-label','Link');note.append(say,shl);document.body.append(note);
 const home=()=>/(^|\.)driveplaya\.com$/.test(location.hostname)?location.origin+location.pathname:'https://driveplaya.com/';
 const hide=()=>{note.classList.remove('on');shl.hidden=true};
 // the note stands left of the button; on small screens under the buttons, in the garage under the icon
 const show=(t,at)=>{say.textContent=t;const g=at.closest('dialog');(g||document.body).append(note);const small=matchMedia('(max-width:820px),(max-height:560px) and (orientation:landscape)').matches,r=(at.offsetWidth?at:$('#tools')).getBoundingClientRect();
  const under=g||small,box=g?r:$('#tools').getBoundingClientRect(),w=note.offsetWidth,h=note.offsetHeight,x=under?box.right-w:r.left-w-12,y=under?box.bottom+6:r.top+r.height/2-h/2;
  note.style.left=Math.max(8,Math.min(innerWidth-w-8,x))+'px';note.style.top=Math.max(8,Math.min(innerHeight-h-8,y))+'px';note.classList.add('on');clearTimeout(T);T=setTimeout(hide,shl.hidden?3600:20000)};
 async function send(url,what,at){hide();shl.value=url;
  if(touch&&navigator.share)try{await navigator.share({title:what,url});show('Shared: '+what,at);return}catch(e){if(e.name=='AbortError')return}
  try{await navigator.clipboard.writeText(url);show('Link copied: '+what,at);return}catch(e){}
  shl.hidden=false;show('Copy this link: '+what,at);shl.focus({preventScroll:true});shl.select();let ok=false;try{ok=document.execCommand('copy')}catch(e){}if(ok){shl.hidden=true;show('Link copied: '+what,at)}}
 b.onclick=()=>{const s=now(),c=CARS[s.i];send(home()+toLink({...s,car:c.id}),c.n+' '+(s.row?'in the lineup':whereIs(s.x,s.z))+', '+whenIs(s.t)+SKY[s.air],b)};
 shl.onkeydown=e=>e.stopPropagation();$('#c').addEventListener('pointerdown',hide);
 return{hide,car:(i,at)=>send(home()+'?car='+CARS[i].id,CARS[i].n,at),
  // the button names the car on show, a short name (sn in cars.js) on small screens
  name(i){const c=CARS[i];full.textContent=c.n;sn.textContent=c.sn||c.n.replace(/^The /,'');b.title='Share a link to '+c.n+', here and now'}}}
