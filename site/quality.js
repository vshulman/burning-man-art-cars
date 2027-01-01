// The picture quality switch left of the camera icon (on phones an icon under the weather that opens it): Auto, Low, Medium, High. And the message that says Auto has made the picture smaller.
// What each level changes is in app.js (setPick). This file only shows the switch, remembers the choice and decides when the message comes.
const $=q=>document.querySelector(q),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const LV=['auto','low','medium','high'],NAME={auto:'Auto',low:'Low',medium:'Medium',high:'High'},KEY='artcars-quality',SEEN='artcars-quality-note';
const store=(s,k,v)=>{try{if(v===undefined)return s().getItem(k);v==null?s().removeItem(k):s().setItem(k,v)}catch(e){return null}},L=()=>localStorage,S=()=>sessionStorage;
// pick(level): change the picture. lowered(ms): Auto draws clearly fewer pixels than this screen has room for; ms is how long a frame takes now. phone: no message. calm: no movement. back: the page restarted because the graphics memory ran out
// the phone's icon: a gauge that fills from low to high, with the level's first letter. Other takes: icon-takes.js
const PT=a=>{const t=a*Math.PI/180;return(14+11.5*Math.sin(t)).toFixed(2)+' '+(14-11.5*Math.cos(t)).toFixed(2)},ARC=(a,b)=>`M${PT(a)}A11.5 11.5 0 ${b-a>180?1:0} 1 ${PT(b)}`;
const icon=v=>{const n=LV.indexOf(v);return`<path d="${ARC(-135,135)}"${n?' opacity=".4"':''}/>${n?`<path class="q" d="${ARC(-135,-135+90*n)}"/>`:''}<text x="14" y="19.4" text-anchor="middle">${NAME[v][0]}</text>`};
// near(): on Auto, the level that the picture comes closest to now, or null if that says nothing
export function makeQuality({pick,near,lowered,phone,calm,back,home}){
 const qb=$('#qb'),box=el('div');box.id='ql';box.setAttribute('role','radiogroup');box.setAttribute('aria-label','Picture quality');
 let now='auto',soft=false,shutT=0,drag=false;const knob=el('i');
 const B=LV.map(v=>{const b=el('button','',NAME[v]);b.type='button';b.setAttribute('role','radio');b.onclick=e=>{if(!e.detail)choose(v)};box.append(b);return b});box.append(knob);qb.after(box);
 const show=v=>{const i=LV.indexOf(v);box.style.setProperty('--k',i);if(qb.dataset.l!=v||!qb.dataset.i){qb.dataset.i=1;qb.querySelector('svg').innerHTML=icon(v)}qb.dataset.l=v;B.forEach((b,j)=>{b.setAttribute('aria-checked',i==j);b.tabIndex=i==j?0:-1});mark()};
 // a dot and a faint name at the level that Auto comes closest to. A new one counts only after it held for 2 s, so it doesn't flicker
 let is=null,cand=null,held=0,look=0;function mark(){const n=qb.dataset.l=='auto'?is:null;B.forEach((b,j)=>b.classList.toggle('near',LV[j]==n));qb.title='Picture quality: '+NAME[qb.dataset.l]+(n?', now about '+NAME[n]:'');qb.setAttribute('aria-label',qb.title)}
 function sense(raw){if((look+=raw)<500)return;const v=near();if(v!=cand){cand=v;held=0}else held+=look;look=0;if(cand!=is&&(!is||held>=2000)){is=cand;mark()}};
 const open=ms=>{box.classList.add('open');qb.setAttribute('aria-expanded',true);clearTimeout(shutT);if(ms)shutT=setTimeout(shut,ms)},shut=()=>{clearTimeout(shutT);box.classList.remove('open');qb.setAttribute('aria-expanded',false)};
 // own: the visitor chose it, so it is remembered. Without own it counts for this visit, and gives way to Auto if the device can't keep up
 function set(v,own){if(!NAME[v])return;soft=!own&&v!='auto';if(own)store(L,KEY,v=='auto'?null:v);if(own)hush();if(v!=now){now=v;pick(v)}show(v)}
 const choose=v=>{set(v,true);open(phone?3500:2200)};
 // the knob follows the pointer, the picture changes when it is let go
 const at=e=>{const r=box.getBoundingClientRect();return LV[Math.max(0,Math.min(3,Math.floor((e.clientX-r.left)/r.width*4)))]};
 box.addEventListener('pointerdown',e=>{if(e.button)return;e.preventDefault();drag=true;try{box.setPointerCapture(e.pointerId)}catch(x){}open();show(at(e))});
 box.addEventListener('pointermove',e=>{if(drag)show(at(e))});
 box.addEventListener('pointerup',e=>{if(!drag)return;drag=false;choose(at(e));home()});box.addEventListener('pointercancel',()=>{drag=false;show(now);open(1500)});
 for(const x of[qb,box]){x.addEventListener('pointerenter',e=>{if(e.pointerType=='mouse')open()});x.addEventListener('pointerleave',e=>{if(e.pointerType=='mouse'&&!drag)open(500)})}
 box.addEventListener('keydown',e=>{const d={ArrowUp:1,ArrowRight:1,ArrowDown:-1,ArrowLeft:-1}[e.code];if(d){const i=Math.max(0,Math.min(3,LV.indexOf(now)+d));choose(LV[i]);B[i].focus();e.preventDefault()}if(d||e.code=='Space')e.stopPropagation()});
 box.addEventListener('focusin',()=>box.matches(':has(:focus-visible)')&&open());box.addEventListener('focusout',()=>drag||open(400));
 // phones: the icon opens the slider. Computers always show it, with the name of the chosen level; the other names come with the pointer
 qb.onclick=()=>box.classList.contains('open')?shut():open(8000);
 // ---- the message
 let note=null,low=0,slow=0,avg=16,asked=false;
 function hush(){asked=true;store(S,SEEN,1);if(note)fly()}
 function fly(){const n=note;if(!n)return;note=null;clearTimeout(n.t);n.style.pointerEvents='none';n.classList.add('fly');setTimeout(()=>n.remove(),1200);setTimeout(()=>open(4500),calm?0:520)}
 function tell(){if(note)return;asked=true;store(S,SEEN,1);note=el('div','ui');note.id='qn';note.setAttribute('role','status');const b=el('button','','Try higher resolution instead');b.type='button';b.onclick=()=>{set('medium',true);home()};note.append(el('span','','The game is running in lower resolution to maintain performance.'),b);document.body.append(note);const n=note;n.offsetWidth;n.classList.add('on');const wait=()=>{if(note!=n)return;if(n.matches(':hover,:focus-within'))n.t=setTimeout(wait,1500);else fly()};n.t=setTimeout(wait,12000)}
 asked=!!store(S,SEEN);show('auto');
 return{get:()=>now,set:v=>set(v,false),choose,tell,
  // once the first picture is ready: a link's level first, then the one from last time. After a restart for lack of memory always Auto
  start(){let u=new URLSearchParams(location.search).get("quality");const k=store(L,KEY);if(back){if(k=='high')store(L,KEY,null);if(k!='low')return}if(!back&&u&&NAME[u=u.toLowerCase()]){set(phone&&u=='high'?'medium':u,false);return}if(NAME[k])set(k,true)},
  // every frame. raw: how long the last one took
  tick(raw){if(now=='auto')sense(Math.min(raw,500));if(raw>1000)return;if(soft&&now!='low'){slow=raw>45?slow+raw:Math.max(0,slow-raw*2);if(slow>6000){slow=0;set('auto',false)}}
   // not on phones: they draw smaller all the time and sharpen it, and a bigger picture makes a slow one slower
   if(asked||phone||now!='auto')return;avg+=(raw-avg)*.03;// while "Loading playa" shows, a low picture says little, and the two would lie on each other. The same for the arrow to a chosen piece of art and the audio hint. After it the time starts from zero
   if($('#lpl.on,#guide.on,#hear.on')){low=0;return}low=lowered(avg)?low+raw:Math.max(0,low-raw*3);if(low>10000)tell()}}
}
