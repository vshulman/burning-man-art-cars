// The menu in the drawer at the right edge. Each row presses the button that computers show, and says how it stands.
const $=q=>document.querySelector(q),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
// menu(v): shut it
export function makePhoneMenu({menu}){const pm=el('section','ui');pm.id='pm';pm.setAttribute('aria-label','Menu');
 const after=q=>()=>$(q).title.replace(/^[^:]*: /,''),on=q=>()=>$(q).getAttribute('aria-pressed')=='true'?'On':'Off',press=q=>()=>$(q).click();
 // name, what it says, the button it presses, close: the menu goes away. dr: only while driving. ph: only on phones, computers show it as an icon
 const rows=[['Find art',null,'#dirb',1],['Stickers',null,'#stkb',1],['Drive with friends',null,'#tgb',1],['Share',null,'#share',1],['Camera',after('#view'),'#view',0,1,1],['Track',after('#trk'),'#trk',0],['Music',on('#mus'),'#mus'],['Sound',on('#snd'),'#snd'],['Lights',on('#lit'),'#lit',0,1],['HDR',on('#hdx'),'#hdx',0,0,1],['Art tour',null,'#trb',1,1],['Burn night',null,'#brb',1,1],['Settings',null,'#perfb',1],['Credits',null,'#crb',1]].map(([n,f,q,close,d,ph])=>{const b=el('button',[d&&'dr',ph&&'ph'].filter(Boolean).join(' ')),v=el('b');b.append(el('span','',n),v);b.onclick=()=>{if(close)menu(false);press(q)()};pm.append(b);return{b,v,f,q}});
 document.body.append(pm);
 const read=()=>{if(!document.body.classList.contains('tm'))return;for(const r of rows){if(r.f){const t=r.f();if(r.v.textContent!=t)r.v.textContent=t;r.v.classList.toggle('dot',t=='On'||t=='Off');r.v.classList.toggle('no',t=='Off')}r.b.hidden=$(r.q).hidden}};
 const o=new MutationObserver(read);o.observe(document.body,{attributes:true,attributeFilter:['class']});for(const r of rows)o.observe($(r.q),{attributes:true,attributeFilter:['aria-pressed','title','hidden']});read()}
