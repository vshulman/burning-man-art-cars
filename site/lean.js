// Calmer screen on phones: four buttons at the right (sky, friends, picture quality, menu), cars at the top right. Computers and tablets never get past the first test.
// Every control presses the one that is there already, so app.js stays as it is and the old buttons must keep their ids.
const q=s=>document.querySelector(s),B=document.body,el=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e};
export function leanScreen(){
if(!matchMedia('(pointer:coarse)').matches||Math.min(innerWidth,innerHeight)>560)return;
const S=(d,v='0 0 28 28')=>`<svg viewBox="${v}" aria-hidden="true">${d}</svg>`,svg=s=>{const e=q(s+' svg');return e?S(e.innerHTML,e.getAttribute('viewBox')):''};
const CAR=S('<path d="M4.500 21v-5.200l2.600-5.600a2.200 2.200 0 0 1 2-1.300h9.800a2.200 2.200 0 0 1 2 1.300l2.600 5.600V21h-3.400v-2.200H7.900V21zM5 15.500h18M8.700 17.200h.01M19.300 17.200h.01"/>'),COG=S('<path d="M10.00 4.77L10.27 1.95L13.73 1.95L14.00 4.77L15.70 5.47L17.89 3.67L20.33 6.11L18.53 8.30L19.23 10.00L22.05 10.27L22.05 13.73L19.23 14.00L18.53 15.70L20.33 17.89L17.89 20.33L15.70 18.53L14.00 19.23L13.73 22.05L10.27 22.05L10.00 19.23L8.30 18.53L6.11 20.33L3.67 17.89L5.47 15.70L4.77 14.00L1.95 13.73L1.95 10.27L4.77 10.00L5.47 8.30L3.67 6.11L6.11 3.67L8.30 5.47zM12 8.8a3.2 3.2 0 1 1 0 6.4 3.2 3.2 0 0 1 0-6.4z"/>','0 0 24 24'),BACK=S('<path d="M20 12H4.500M11 5.500 4.500 12l6.500 6.500"/>','0 0 24 24');
const AR=d=>S(`<path d="M${d<0?'15 5l-7 7 7 7':'9 5l7 7-7 7'}"/>`,'0 0 24 24'),press=s=>q(s).click(),A=()=>[...document.querySelectorAll('#air [data-a]')],air=()=>Math.max(0,A().findIndex(b=>b.getAttribute('aria-pressed')=='true')),AN=['Calm','Light wind','Dust storm','After rain'];
const slider=q('#time'),now=()=>+slider.value,put=v=>{slider.value=v;slider.dispatchEvent(new Event('input'))};
B.classList.add('ln','ln-line');
const R=el('div','ui');R.id='ln';B.append(R);
// ---- the sky: its colour and where the sun stands at any hour
const ST=[[5.6,'#24304f','#4a4a6e'],[6.4,'#7d88b0','#f2a17c'],[8,'#6fb0e0','#cfe3ee'],[15,'#5aa5de','#bfdcec'],[18.6,'#6c9cc8','#ffc27a'],[19.8,'#6a5a8a','#ff8f45'],[20.7,'#2c2350','#8a4a66'],[22,'#0b1030','#1a1c40']],hx=c=>[1,3,5].map(i=>parseInt(c.substr(i,2),16)),mix=(a,b,k)=>'rgb('+hx(a).map((v,i)=>Math.round(v+(hx(b)[i]-v)*k))+')';
const sky=t=>{let i=0;while(i<ST.length-2&&t>ST[i+1][0])i++;const a=ST[i],b=ST[i+1],k=Math.max(0,Math.min(1,(t-a[0])/(b[0]-a[0])));return[mix(a[1],b[1],k),mix(a[2],b[2],k)]},MIN=5.6,MAX=22,NIGHT=20.5;
const body=(t,w,h)=>{const n=t>NIGHT,k=n?(t-NIGHT)/(MAX-NIGHT)*.5+.18:(t-6)/(20-6);return[w*Math.max(.04,Math.min(.96,k)),h*(n?.34:.92-.74*Math.sin(Math.PI*Math.max(0,Math.min(1,k)))),n]};
const WX=['','<path d="M7 20h11a2.300 2.300 0 1 0-2-3.400"/>','<path d="M6 21h16M8 17.500h12"/>','<path d="M10 19v3M14 20v3M18 19v3"/>'];
function disc(){const i='lg'+(disc.n=(disc.n||0)+1);const t=now(),[a,b]=sky(t),[x,y,n]=body(t,28,24);return`<svg viewBox="0 0 28 28" class="disc"><defs><linearGradient id="${i}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="${a}"/><stop offset=".85" stop-color="${b}"/></linearGradient><clipPath id="${i}k"><circle cx="14" cy="14" r="13"/></clipPath></defs><g clip-path="url(#${i}k)"><rect width="28" height="28" fill="url(#${i})"/>${n?'<path d="M18.500 14.500A6 6 0 1 1 13 6a5 5 0 0 0 5.500 8.500z" fill="#fff3dc"/>':`<circle cx="${(4+x*.72).toFixed(1)}" cy="${(y+1).toFixed(1)}" r="4" fill="#fff6dd"/>`}<path d="M0 23h28v5H0z" fill="#3a271c"/><g fill="none" stroke="#fff" stroke-width="1.800" stroke-linecap="round">${WX[air()]}</g></g><circle cx="14" cy="14" r="13" fill="none" stroke="#fbf1e2" stroke-width="1.600"/></svg>`}
let tw=0;// every new hour makes the game light the whole playa again, so phones get about eleven of them a second, not one a picture
let day=0,pT=0,pV=null;const ease=v=>{const n=performance.now();if(n-pT>=90){pT=n;pV=null;put(v)}else{if(pV==null)setTimeout(()=>{if(pV!=null){pT=performance.now();put(pV);pV=null}},95-n+pT);pV=v}};
// one day, from now to the same hour
function playDay(v){day=v;cancelAnimationFrame(tw);if(!v)return;const a=now(),l=MAX-MIN;let t0=performance.now();const f=n=>{if(!day)return;const g=(n-t0)/1000/day;if(g>=1||!B.classList.contains('driving')&&open==null){put(g>=1?a:now());day=0;return}ease(MIN+(a-MIN+g*l)%l);tw=requestAnimationFrame(f)};tw=requestAnimationFrame(f)}
// ---- a line that says what just changed
const say=el('div');say.id='lsay';say.setAttribute('role','status');R.append(say);let sT=0;const tell=(t,ms=2200)=>{say.textContent=t;say.classList.add('on');clearTimeout(sT);sT=setTimeout(()=>say.classList.remove('on'),ms)};
// ---- the slide-out
const pan=el('section');pan.id='lp';R.append(pan);let open=null,oT=0;const keep=()=>{clearTimeout(oT);oT=setTimeout(()=>shut(),7000)};
function shut(){open=null;B.classList.remove('ln-open');clearTimeout(oT);pan.classList.remove('on');R.querySelectorAll('[aria-expanded]').forEach(b=>b.setAttribute('aria-expanded',false))}
const row=(bs)=>{const d=el('div','lrow');bs.forEach(([h,n,f,on])=>{const b=el('button','',h);b.setAttribute('aria-label',n);b.title=n;b.onclick=()=>{f();keep();fresh()};b.on_=on;d.append(b)});return d};
const airRow=()=>row(A().map((b,i)=>[S(b.querySelector('svg').innerHTML,'0 0 28 22')+`<small>${AN[i]}</small>`,AN[i],()=>b.click(),()=>air()==i]));
let band=null;function skyBand(){const d=el('div','band'),c=el('canvas');d.append(c);d.tabIndex=0;d.setAttribute('role','slider');d.setAttribute('aria-label','Time of day');let on=null;
 const at=e=>{const r=d.getBoundingClientRect();ease(MIN+(MAX-MIN)*Math.max(0,Math.min(1,(e.clientX-r.left-10)/(r.width-20))))};
 d.onpointerdown=e=>{playDay(0);on=e.pointerId;d.setPointerCapture(on);B.classList.add('ln-scrub');at(e);keep()};d.onpointermove=e=>{if(e.pointerId===on){at(e);keep()}};d.onpointerup=d.onpointercancel=()=>{on=null;B.classList.remove('ln-scrub')};
 band=()=>{const w=c.clientWidth,h=c.clientHeight;if(!w)return;if(c.width!=w*2){c.width=w*2;c.height=h*2}const g=c.getContext('2d');g.setTransform(2,0,0,2,0,0);const n=Math.ceil(w/3);for(let i=0;i<n;i++){const[a,b]=sky(MIN+(MAX-MIN)*i/(n-1)),G=g.createLinearGradient(0,0,0,h);G.addColorStop(0,a);G.addColorStop(1,b);g.fillStyle=G;g.fillRect(i*3,0,3.5,h)}
  const X=t=>10+(t-MIN)/(MAX-MIN)*(w-20),Y=t=>h*.8-h*.56*Math.sin(Math.PI*(t-MIN)/(MAX-MIN));g.strokeStyle='#fffa';g.lineWidth=1.5;g.setLineDash([2,4]);g.beginPath();for(let t=MIN;t<=MAX;t+=.2)g.lineTo(X(t),Y(t));g.stroke();g.setLineDash([]);g.fillStyle='#fff';for(let i=0;i<9;i++)g.fillRect(w-46+(i*37%44),6+(i*23%34),1.4,1.4);
  const t=now(),x=X(t),y=Y(t),m=t>NIGHT;g.shadowColor=m?'#bcd':'#fff2c0';g.shadowBlur=14;g.fillStyle=m?'#f3f1e6':'#fff7df';g.beginPath();g.arc(x,y,11,0,7);g.fill();g.shadowBlur=0;if(m){g.fillStyle=sky(t)[0];g.beginPath();g.arc(x+4.5,y-3,9,0,7);g.fill()}g.strokeStyle='#1a100b55';g.lineWidth=1;g.beginPath();g.arc(x,y,11.5,0,7);g.stroke();
  d.setAttribute('aria-valuetext',clock(t))};return d}
const clock=t=>{const h=Math.floor(t),m=Math.floor((t-h)*60);return`${(h+11)%12+1}:${String(m).padStart(2,'0')} ${h<12?'AM':'PM'}`};
const QN=['Auto','Low','Medium','High'],qNow=()=>[...document.querySelectorAll('#ql button')].findIndex(b=>b.getAttribute('aria-checked')=='true');
const KIND={quality(){const r=row(QN.map((n,i)=>[n,n,()=>document.querySelectorAll('#ql button')[i].click(),()=>qNow()==i]));r.classList.add('words');return[el('b','hd','Picture quality'),r]},
 sky(){const h=el('div','hd2'),t=el('b','ck'),p=el('button','play','');p.onclick=()=>{playDay(day?0:26);keep();fresh()};p.re=()=>p.textContent=day?'Stop':'Play the day';h.append(t,p);return[h,skyBand(),airRow()]}};
function show(k,b){if(open==k){shut();return}shut();if(B.classList.contains('tm'))press('#tm');if(q('#tgp.on'))press('#tgd');open=k;band=null;pan.replaceChildren(...KIND[k]());pan.dataset.k=k;b?.setAttribute('aria-expanded',true);
 if(b&&b.closest('#lr')){const r=b.getBoundingClientRect(),o=R.getBoundingClientRect(),h=pan.offsetHeight;pan.style.top=Math.max(8,Math.min(innerHeight-h-8,r.top+r.height/2-h/2))-o.top+'px'}else pan.style.top=b&&b.closest('#lh')?'calc(64px + var(--st))':'';B.classList.toggle('ln-open',true);
 requestAnimationFrame(()=>pan.classList.add('on'));keep();fresh()}
// ---- buttons
const MK={sky:['Time of day and weather',()=>disc()],friends:['Drive with friends',()=>svg('#tgf')+`<u>${q('#tgf b')?.textContent||''}</u>`],quality:['Picture quality',()=>svg('#qb')],dj:['Music',()=>svg('#tgd')],photo:['Take a picture',()=>svg('#pho')],menu:['Menu',()=>COG+`<u>${q('#stt b')?.textContent||''}</u>`]},ACT={dj:()=>{shut();if(B.classList.contains('tm'))press('#tm');press('#tgd')},photo:()=>{shut();if(B.classList.contains('tm'))press('#tm');if(q('#tgp.on'))press('#tgd');press('#pho')},friends:()=>{shut();press('#tgf')},menu:()=>{shut();if(q('#tgp.on'))press('#tgd');press('#tm')}};
const mk=k=>{const[n,ic]=MK[k],b=el('button','k-'+k);b.title=n;b.setAttribute('aria-label',n);b.onclick=()=>ACT[k]?ACT[k]():show(k,b);b.re=()=>{const h=ic(),z=h.replace(/lg\d+/g,'');if(b.h!=z){b.h=z;b.innerHTML=h;if(b.lab)b.prepend(b.lab)}};if(!ACT[k])b.setAttribute('aria-expanded',false);return b};
const rail=el('nav');rail.id='lr';for(const k of ['sky','friends','quality','dj','photo','menu'])rail.append(mk(k));R.append(rail);
{const b=rail.querySelector('.k-friends');b.lab=el('span','lab','Drive with friends')}
const ex=el('button','',BACK);ex.id='lx';ex.setAttribute('aria-label','Exit');ex.onclick=()=>{shut();press('#exit')};R.append(ex);
{const m=el('p','','<b>0</b> mph');m.id='lm';R.append(m)}
{const c=el('div'),m=el('button','mid',CAR),s=(d,i)=>{const b=el('button','ar',AR(d));b.setAttribute('aria-label',d<0?'Previous car':'Next car');b.onclick=()=>{shut();press(i);tell(q('#swn').textContent)};return b};c.id='lc';m.setAttribute('aria-label','All cars');m.onclick=()=>{shut();press('#swn')};c.append(s(-1,'#swp'),m,s(1,'#swx'));R.append(c)}
// ---- the start screen: the right side is clear, only the sky (and the picture quality) at the top
const H=el('div');H.id='lh';for(const k of ['sky','quality'])H.append(mk(k));R.append(H);
// ---- the menu gets what left the screen
const menuRows=()=>{const pm=q('#pm');if(!pm||pm.ln)return;pm.ln=1;/* has its own button at the right edge */for(const b of pm.children)if(/^(Drive with|Invite) friends/.test(b.textContent))b.style.display='none'};
addEventListener('pointerdown',e=>{if(!e.target.closest('#ln,#pm,#tgp')){if(open)shut();if(q('#tgp.on'))press('#tgd')}},true);
q('#art').addEventListener('click',()=>B.classList.toggle('ln-read'));
// a new sticker flies to where the old cog is measured: put that one under ours
const aim=()=>{const m=q('#tm'),a=m.getBoundingClientRect(),b=rail.lastChild.getBoundingClientRect();if(b.width)m.style.translate=`0 ${Math.round((parseFloat(m.style.translate.split(' ')[1])||0)+b.top-a.top)}px`};addEventListener('resize',()=>setTimeout(aim,400));
let was='',lab=0;function fresh(){menuRows();const v=+q('#mph').textContent||0,drv=B.classList.contains('driving');R.querySelectorAll('button').forEach(b=>b.re?.());const dj=rail.querySelector('.k-dj'),td=q('#tgd');dj.hidden=!td||td.hidden;dj.setAttribute('aria-expanded',td?.getAttribute('aria-expanded')=='true');pan.querySelectorAll('.lrow button').forEach(b=>b.setAttribute('aria-pressed',!!b.on_?.()));band?.();const ck=pan.querySelector('.ck');if(ck)ck.textContent=clock(now());const m=q('#lm b');if(m)m.textContent=v;
 const nm=q('#swn')?.textContent;if(nm&&nm!=was){if(was&&drv)tell(nm);was=nm}
 if(drv&&!lab){lab=performance.now();aim()}if(!drv)lab=0;B.classList.toggle('ln-lab',!!lab&&(performance.now()-lab<9000));
 if(!q('#art').classList.contains('on'))B.classList.remove('ln-read');}
setInterval(fresh,120);window.__ln={show,shut,fresh,tell,playDay,put,press}}
