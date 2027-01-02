// Driving together: everyone who opens the same link (?with=…) is on one playa, each in a car of their own, or riding along with a friend.
// worker.js passes the messages on. This file: who is here, where their cars are, the list, the names over the cars, the arrows, riding along.
import {Voice} from './voice.js';
import {feet} from './directory.js';
const TAU=Math.PI*2,$=q=>document.querySelector(q),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e},cl=(v,a,b)=>Math.min(b,Math.max(a,v)),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
// one colour per person: in the list, over the car, on the arrows and on the map
export const COL=['#e8956a','#86bccf','#dcc078','#d793b4','#98bf93','#b3a2d6','#d47c70','#e6dfd2'];
const Q=new URLSearchParams(location.search),SMALL='(max-width:820px),(max-height:560px)',ROOM=/^[a-z0-9]{10,24}$/,get=(s,k)=>{try{return s().getItem(k)||''}catch(e){return''}},put=(s,k,v)=>{try{s().setItem(k,v)}catch(e){}},L_=()=>localStorage,S_=()=>sessionStorage;
let LOOK=['dot','name','edge'].includes(Q.get('look'))?Q.get('look'):'dot';// the three looks of the marks over friends' cars
const TN=/^[a-z0-9-]{1,40}$/;
const rid=n=>{let s='';while(s.length<n)for(const b of crypto.getRandomValues(new Uint8Array(n)))if(b<252&&s.length<n)s+='abcdefghijklmnopqrstuvwxyz0123456789'[b%36];return s};
// which cars a friend gets when the link doesn't say
const FIRST=['robot-heart','baaahs','el-pulpo-mecanico','abraxas','golden-mean','lucy-escargo','axolotl','sepia-lux','mayan-warrior'];
const FIRE=1,HORN=2,LIT=4,LAS=8,DRIVE=16,SHOWN=32;
// where a car was, as the messages came in, and where it is now: a moment behind, so that there is always a next place to glide to
export class Track{
 constructor(delay){this.d=delay;this.b=[];this.off=null}
 push(t,s,now){const o=now-t;if(this.off==null||Math.abs(o-this.off)>4000){this.off=o;this.b.length=0}else this.off=o<this.off?o:this.off+(o-this.off)*.004;// the quickest messages show how the two clocks stand
  const l=this.b[this.b.length-1];if(l&&t<=l.t)return;// after standing still only the newest step counts
  if(l&&t-l.t>260&&Math.abs(l.v)<.05)this.b.push({...l,t:t-90});this.b.push({t,...s});if(this.b.length>24)this.b.shift()}
 at(now){const B=this.b,n=B.length;if(!n)return null;const t=now-this.off-this.d;if(t<=B[0].t)return{...B[0]};
  for(let i=n-1;i>0;i--){const a=B[i-1],b=B[i];if(t<a.t||t>b.t)continue;const T=(b.t-a.t)/1e3,k=(t-a.t)/(b.t-a.t),D=Math.hypot(b.x-a.x,b.z-a.z);if(D>Math.max(6,T*45))return{...b,v:0};
   // a curve through both places that leaves and arrives in the direction the car is heading
   const k2=k*k,k3=k2*k,m=s=>{const c=Math.cos(s.h),q=-Math.sin(s.h);return[c*s.v*T,q*s.v*T]},[ax,az]=m(a),[bx,bz]=m(b),h0=2*k3-3*k2+1,h1=k3-2*k2+k,h2=-2*k3+3*k2,h3=k3-k2,o={x:h0*a.x+h1*ax+h2*b.x+h3*bx,z:h0*a.z+h1*az+h2*b.z+h3*bz,h:wrap(a.h+wrap(b.h-a.h)*k)};for(const q of['v','st','ro','pi'])o[q]=(a[q]||0)+((b[q]||0)-(a[q]||0))*k;o.yr=wrap(b.h-a.h)/T;return o}
  // nothing newer yet: roll on for a moment, then come to rest
  const b=B[n-1],a=B[n-2],e=(t-b.t)/1e3,u=e<.35?e:.35+.35*(1-Math.exp(-(e-.35)/.35)),yr=a&&b.t-a.t<400?cl(wrap(b.h-a.h)/((b.t-a.t)/1e3),-1.5,1.5):0,h=b.h+yr*Math.min(u,.3),m=b.h+yr*Math.min(u,.3)*.5;return{...b,x:b.x+Math.cos(m)*b.v*u,z:b.z-Math.sin(m)*b.v*u,h:wrap(h),v:b.v*Math.exp(-Math.max(0,e-.2)*3),yr:e<.35?yr:0}}}
const packCar=(t,s,fl)=>{const b=new ArrayBuffer(21),d=new DataView(b);d.setUint8(0,1);d.setUint32(1,t>>>0);d.setFloat32(5,s.x);d.setFloat32(9,s.z);d.setInt16(13,wrap(s.h)*1e4);d.setInt16(15,cl(s.v*100,-32e3,32e3));for(const[o,v]of[[17,s.st*150],[18,s.ro*400],[19,s.pi*400]])d.setInt8(o,cl(v,-127,127));d.setUint8(20,fl);return b};
const readCar=d=>({x:d.getFloat32(6),z:d.getFloat32(10),h:d.getInt16(14)/1e4,v:d.getInt16(16)/100,st:d.getInt8(18)/150,ro:d.getInt8(19)/400,pi:d.getInt8(20)/400}),sane=s=>Math.abs(s.x)<1600&&Math.abs(s.z)<1600&&Math.abs(s.v)<60;
const packAll=(t,L)=>{const b=new ArrayBuffer(5+L.length*8),d=new DataView(b);d.setUint8(0,2);d.setUint32(1,t>>>0);L.forEach((c,i)=>{const o=5+i*8;d.setUint8(o,c.i);d.setInt16(o+1,cl(c.x*20,-32e3,32e3));d.setInt16(o+3,cl(c.z*20,-32e3,32e3));d.setInt16(o+5,wrap(c.h)*1e4);d.setUint8(o+7,cl(c.v*20+40,0,255))});return b};
const and=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1];

export function makeTogether({CARS,link}){
 // bikes: everybody may have one of the same kind. On the line it is called <car>--<number of its rider>-<how it looks>
 const base=c=>String(c||'').split('--')[0],num=c=>+(/--(\d+)-/.exec(c)?.[1]||0),bike=i=>!!CARS[i]?.bike,wire=i=>bike(i)?CARS[i].id+'--'+me.id+'-'+(A?.look?.(i)||'0'):CARS[i]?.id||'',sits=c=>!!A&&!!c&&CARS[A.state.sel]?.id==base(c),spot=c=>sits(c)?A.state.sel:idx(c),
  // here each friend's bike is a copy, the real entry stays yours. mine: whose copy is which. gone: the copies of those who just left, for whoever takes over the bar
  mine=new Map(),gone=new Map(),idle={},free_=k=>k!=null&&!(A&&k==A.state.sel&&!me.ride)&&![...mine.values()].includes(k);
 function place(id,car){const b=idx(car);if(!bike(b)){drop(id);return b}let i=mine.get(id);if(i!=null&&CARS[i].id==CARS[b].id)return i;i=gone.get(num(car));if(!(free_(i)&&CARS[i].id==CARS[b].id)){i=CARS.findIndex((c,k)=>c.of==b&&k!=A?.state.sel&&free_(k)&&![...gone.values()].includes(k));if(i<0)i=tg.more?tg.more(b):b;while(N.length<CARS.length)N.push(new Track(330))}gone.delete(num(car));mine.set(id,i);return i}
 function drop(id){if(mine.has(id)){gone.set(id,mine.get(id));mine.delete(id)}}
 let look_=0;function tidy(t){if(t>look_){look_=t+500;let b=null,d=95;for(const p of P.values()){if(p.ride||!p.pos||!bike(p.i))continue;const q=Math.hypot(p.pos.x-A.S.pos.x,p.pos.z-A.S.pos.z);if(q<d&&!tg.here?.(p.i))d=q,b=p}if(b)tg.need?.(b.i)}
  for(let i=CARS.length;i--&&CARS[i].of!=null;){if(i==A.state.sel||[...mine.values()].includes(i)){idle[i]=0;continue}idle[i]||=t;if(t-idle[i]>3000){for(const[k,v]of gone)if(v==i)gone.delete(k);tg.less?.(i)}}}
 const idx=id=>CARS.findIndex(c=>c.id==base(id)),short=i=>CARS[i]?.sn||CARS[i]?.n||'',P=new Map(),me={id:0,c:1,o:1e15,n:get(L_,'artcars-name').slice(0,18),car:'',ride:0,mic:0};
 let ack=null,room=ROOM.test(Q.get('with')||'')?Q.get('with'):'',ws=null,A=null,open=false,tries=0,world=null,wSent='',wDue=0,wOwn=false,greeted=false,full=false,boarding=0,home=-1,hostWas=0,hornT=0,claimT=0,was1='';
 const N=CARS.map(()=>new Track(330)),now=()=>performance.now(),others=()=>[...P.values()],who=p=>p.n||(p.i>=0&&!p.ride?short(p.i):'Your friend'),first=!!room;
 const voice=new Voice({ended:()=>endVoice(),send:b=>{if(open)ws.send(b)},ctx:()=>A?.audio(),duck:v=>A?.duck(v)});
 const say=o=>{if(open)ws.send(JSON.stringify(o))};
 const tg={COL,get live(){return open||tries>0&&tries<6&&!!room&&!!me.id},get room(){return room},me,peers:P,voice,get riding(){return me.ride?P.get(me.ride):null},
  // who drives car i, if it is somebody else
  driver(i){if(i<0)return null;for(const p of P.values())if(p.i==i&&!p.ride)return p;return null},taken(i){return!!tg.driver(i)},
  // is this car moved by someone else's computer, and not by this one?
  away(i){return tg.taken(i)||!!host()&&N[i].b.length>0},
  free(near){const ok=i=>i>=0&&!tg.taken(i),s=Math.floor(Math.random()*FIRST.length);near=CARS[near]?.of??near;if(ok(near))return near;for(let k=0;k<FIRST.length;k++){const i=idx(FIRST[(s+k)%FIRST.length]);if(ok(i))return i}return CARS.findIndex((c,i)=>ok(i))}};
 // the self-driving cars are steered by one computer, the one that has been driving longest, so that everybody sees the same playa. null: it's this one
 function host(){if(!open)return null;const t=now();let h=null,o=A&&A.state.mode=='drive'&&!document.hidden?me.o:1e16;for(const p of P.values())if(p.o<o&&p.drive&&t-p.seen<2600){o=p.o;h=p}return h}
 // ---- the line to the others
 const ready=new Promise(r=>{tg.hi=r});
 function connect(){if(!room)return;let k=get(S_,'artcars-me-'+room);if(!k)put(S_,'artcars-me-'+room,k=rid(16));const s=ws=new WebSocket(location.origin.replace(/^http/,'ws')+'/room/'+room+'?k='+k);s.binaryType='arraybuffer';
  s.onmessage=e=>{if(s!=ws)return;if(typeof e.data!='string'){raw(e.data);return}if(e.data=='q')return;let m;try{m=JSON.parse(e.data)}catch(x){return}if(m.t=='full'){full=true;s.close();return}hear(m)};
  s.onclose=e=>{if(s!=ws)return;open=false;tg.hi();if(e.code==4001||full){full=true;toast('This playa is full: eight people are already driving here.',9000);draw();return}if(e.code==4002){toast('You opened this playa in another window.');return}tries++;for(const p of P.values())p.drive=0;if(tries==6){toast('Your friends can’t be reached right now. You can keep driving.',6000);alone()}draw();setTimeout(()=>s==ws&&connect(),(tries>5?12e4:Math.min(8000,500*2**Math.min(tries,4)))*(.7+Math.random()*.6))}}
 setInterval(()=>{if(open&&ws.readyState==1)ws.send('p')},1e4);
 // the line broke: who sat where, so that nobody loses their seat. A rider waits a moment for a driver who was cut off as well
 let seatWas=null,seatT=0,crew=[];const kept=()=>{const w=seatWas,D=w?others().filter(p=>!p.ride&&p.car&&base(p.car)==base(w.car)):[],p=D.find(p=>p.car==w.car)||D.find(p=>num(w.car)&&(num(p.car)==num(w.car)||w.n&&p.n==w.n));if(!p||!A)return false;if(A.state.sel!=p.i){if(!sits(p.car)||!bike(p.i))return false;mine.set(p.id,p.i=A.state.sel)}me.ride=p.id;me.car='';seatWas=null;seatT=0;return true};
 // nobody to follow any more: a car of your own, your own music
 function alone(){if(me.ride){const d=P.get(me.ride);if(d?.car)seatWas={car:d.car,n:d.n};me.ride=0;me.car=wire(A?.state.sel??0)}if(me.mic)endVoice();P.clear();mine.clear();gone.clear();tune=null;closeAsk();draw()}
 // the line about someone new: once they drive or ride, not while they still choose
 const came=p=>{p.hi=1;toast((p.n||'A friend')+(p.ride?p.ride==me.id?' is riding with you':' is riding along':' joined in '+CARS[p.i].n))};
 function know(q,quiet){if(q.id==me.id){if(ack&&q.car)ack(1);const was={...me};Object.assign(me,{c:q.c,o:q.o,ride:q.ride});if(!q.ride&&q.car&&was.ride){me.car=q.car;const d=P.get(was.ride);if(sits(q.car))toast((d?who(d):'Your friend')+' got out. You’re driving now.');wake()}else if(q.car||q.ride)me.car=q.car;if(q.ride&&was.ride&&q.ride!=was.ride&&P.get(q.ride))board(P.get(q.ride));draw();return}
  let p=P.get(q.id);const nu=!p;if(!p)P.set(q.id,p={id:q.id,tr:new Track(150),fl:0,seen:0,drive:0,hi:0});const i=q.ride?(drop(q.id),q.ride==me.id?spot(me.car):P.get(q.ride)?.i??-1):place(q.id,q.car),sw=!nu&&p.i!=i&&i>=0&&!q.ride&&!p.ride;
  const was=p.ride;Object.assign(p,{c:q.c,o:q.o,n:String(q.n||'').slice(0,18),car:String(q.car||''),ride:q.ride|0,mic:q.mic?1:0,i});
  if(!p.hi&&!quiet&&greeted&&i>=0&&(q.ride||p.drive))came(p);else if(!quiet&&p.ride&&p.ride!=was&&p.ride==me.id)toast(who(p)+' is riding with you');
  if(sw&&me.ride==p.id)board(p);if(A&&!me.ride&&me.car&&p.car==me.car&&!p.ride)me.car='';for(const r of P.values())if(r.ride)r.i=r.ride==me.id?spot(me.car):P.get(r.ride)?.i??-1;draw()}
 function hear(m){if(m.t=='hi'){const back=me.id>0,d0=P.get(me.ride);if(d0&&d0.car)seatWas={car:d0.car,n:d0.n};open=true;tries=0;const id0=me.id;me.id=m.me;const had=me.car;crew=had?others().filter(p=>p.ride==id0).map(p=>p.n+'|'+p.c):[];me.ride=(m.p||[]).find(q=>q.id==me.id)?.ride|0;P.clear();for(const q of m.p||[])if(q.id!=me.id)know(q,true);for(const q of m.p||[])know(q,true);for(const id of[...mine.keys()])if(!P.has(id))drop(id);N.forEach(t=>{t.b.length=0;t.off=null});let again=false;if(me.ride)seatWas=null;else if(back&&seatWas){again=kept();if(!again){if(sits(seatWas.car)&&!tg.taken(A.state.sel))seatT=now()+9000;else seatWas=null}}
   // someone who rode with you has the wheel now: you sit beside them
   const heir=back&&!me.ride&&had&&crew.length?others().find(p=>!p.ride&&p.car&&base(p.car)==base(had)&&crew.includes(p.n+'|'+p.c)):null;if(m.w)setWorld(m.w);else wSent='';setTune(m.tune,true);if(m.art&&!back)point(m.art,true);clockRun();
   say({t:'me',n:me.n,mic:me.mic,deaf:voice.deaf?1:0,...(again?{ride:me.ride}:me.ride||heir||seatT?{}:had||me.car?{car:me.car=wire(spot(had||me.car))}:{})});if(heir){me.car='';board(heir,true)}tg.hi();for(const p of P.values())p.hi=1;if(back)toast('Connected again',2200);else if(started&&!tg.joining)hello();draw()}
  else if(m.t=='is'&&m.p){know(m.p);if(seatT&&!me.ride&&kept()){say({t:'me',ride:me.ride});draw()}}
  else if(m.t=='time')timeIs(m);else if(m.t=='tune')setTune(m.v);else if(m.t=='art')point(m);
  else if(m.t=='bye'){const p=P.get(m.id);if(!p)return;P.delete(m.id);drop(m.id);voice.gone(m.id);const s=(p.n||'Your friend'+(p.i>=0?' in '+CARS[p.i].n:''))+' left';if(!greeted)was1=s;else if(me.ride!=m.id&&p.hi)toast(s);draw()}
  else if(m.t=='world'&&m.w)setWorld(m.w,P.get(m.by));
  else if(m.t=='no'){if(ack){ack(0);return}if(m.ride){me.ride=0;toast('There is no seat there right now.')}else{me.car='';if(A&&A.state.mode!='row'&&tg.taken(A.state.sel)){const d=tg.driver(A.state.sel);toast(who(d)+' was first in '+CARS[A.state.sel].n+'. You get another one.');A.go(tg.free(-1))}}}}
 function raw(b){const d=new DataView(b);if(b.byteLength<3)return;const p=P.get(d.getUint8(0)),ty=d.getUint8(1),t=now();if(!p)return;
  if(ty==1&&b.byteLength==22){const s=readCar(d);if(!sane(s))return;p.tr.push(d.getUint32(2),s,t);p.pos=s;p.fl=d.getUint8(21);if(p.fl&HORN&&!p.hn)A?.horn(s);p.hn=p.fl&HORN;p.seen=t;p.drive=p.fl&DRIVE;if(p.drive&&!p.hi&&greeted&&p.i>=0)came(p)}
  else if(ty==4){p.fl=d.getUint8(2);p.seen=t;p.drive=p.fl&DRIVE;if(p.drive&&!p.hi&&greeted&&p.i>=0)came(p)}
  else if(ty==2){if(host()!=p)return;const T=d.getUint32(2);for(let o=6;o+8<=b.byteLength;o+=8){const i=d.getUint8(o);if(i>=CARS.length||bike(i))continue;N[i].push(T,{x:d.getInt16(o+1)/20,z:d.getInt16(o+3)/20,h:d.getInt16(o+5)/1e4,v:(d.getUint8(o+7)-40)/20,st:0,ro:0,pi:0},t)}}
  else if(ty==3)voice.hear(p.id,new Uint8Array(b,2))}
 // ---- music: whoever has been driving longest picks it, and everybody hears the same bar at the same moment
 let tune=null,asked='',times=[],off=null,tT=0;
 const timeIs=m=>{const t=now(),d=t-m.c;if(!(d>=0&&d<4000)||!Number.isFinite(m.s))return;times.push({d,o:m.s+d/2-t});if(times.length>12)times.shift();off=times.reduce((a,b)=>b.d<a.d?b:a).o;tg.trip=Math.min(...times.map(t=>t.d))};
 const clockRun=()=>{times=[];off=null;clearTimeout(tT);let n=0;const go=()=>{say({t:'time',c:now()});tT=setTimeout(go,n++<10?250+n*150:6e4)};go()};
 const lead=()=>{let h=me.ride||!me.car?null:me;for(const p of P.values())if(p.car&&!p.ride&&(!h||p.o<h.o))h=p;return h};
 function setTune(v,first){const was=tune;tune=v&&TN.test(v.k||'')?{s:TN.test(v.s||'')?v.s:'',k:v.k,a:+v.a||0}:null;if(tune&&A&&!A.track(tune.k))tune=null;asked=tune?tune.k+'|'+tune.s:'';if(tune&&started&&lead()==me)A.pick(tune.k);if(tune&&started&&!first&&was&&(was.k!=tune.k||tune.k=='own'&&was.s!=tune.s)&&A.playing())toast('Now playing: '+song(),2600);deck()}
 // the host's own choice, or their next car, goes to everyone
 function syncTune(){if(lead()!=me)return;const w=A.want(),k=w.k+'|'+w.s;if(k==asked)return;asked=k;say({t:'tune',k:w.k,s:w.s})}
 tg.tap=p=>{if(!open)return false;if(!p){if(!tapped&&P.size){tapped=1;toast('Tap an art piece to point everyone to it.',4000)}return false}const q=A.at(p);if(!q)return false;A.guide(q);tg.point(q);return true};let tapped=0;
 const song=()=>{const k=tune?tune.k:A.want().k,h=lead();return k=='own'&&h&&h!=me?short(h.i)+'’s song':A.track(k)};
 tg.tune=()=>open?tune:null;tg.song=()=>open&&tune?.s||'';tg.same=i=>open&&!!tune&&(i==A?.state.sel||tg.taken(i));tg.dj=()=>!open||lead()==me||!lead();
 // for music.js: at the sound card's time t, which sixteenth is it. late: how long the sound takes to the ear
 tg.sync=c=>open&&tune&&off!=null?{name:tune.s,track:tune.k,p:(t,bpm)=>384+(now()+off-tune.a+(t-c.currentTime+Math.min(.4,c.outputLatency||0))*1e3)*bpm/15e3}:null;
 // ---- an art piece for everyone: the newest pick wins, and the arrow goes when you get there. l is a list, so a tour can follow later
 let stops=[];function point(m,quiet){const l=(m.l||[]).filter(i=>A?A.piece(i):true);if(!l.length)return;stops=l;if(!started)return;const p=A.piece(l[0]);A.guide(p);if(!quiet)toast((P.get(m.by)?.n||'Your friend')+' picked '+p.n+'.',4500)}
 tg.point=p=>{if(!open)return;stops=[p.id];say({t:'art',l:stops});if(P.size)toast('Shared with your friends.',2500)};tg.there=p=>{if(stops[0]!=p.id)return;if(open)say({t:'art',l:[],done:p.id});stops=stops.slice(1);const n=stops[0]&&A.piece(stops[0]);if(n)setTimeout(()=>{if(stops[0]==n.id)A.guide(n)},4000)};
 // ---- hour and weather are the same for everybody. Whoever changes them last decides
 const wKey=w=>w.h.toFixed(2)+'|'+w.air+'|'+(w.m||'');
 // one clock for the light programs of the cars, in seconds of the hour. cloud: where the clouds stand on that clock
 let offK=null;tg.cloud=null;tg.clock=()=>{offK=off??offK;return open&&offK!=null?(now()+offK)%36e5/1e3:null};
 function setWorld(w,by){if(!Number.isFinite(w.h)||w.h<5||w.h>23||![0,1,2,3].includes(w.air))return;world=w;wSent=wKey({...w,m:w.m||A?.sky().m});if(!A)return;if(Math.abs((A.state.to??A.state.t)-w.h)>.02)A.hour(w.h);if(A.air()!=w.air)A.setAir(w.air);if(w.m)A.moon(w.m);if(Number.isFinite(w.c))tg.cloud=w.c}
 function syncWorld(){if(off==null)return;const s=A.sky(),w={h:A.state.to??A.state.t,air:A.air(),m:s.m};const k=wKey(w);if(k==wSent||now()<wDue)return;if(tg.cloud==null)tg.cloud=s.c;w.c=tg.cloud;wSent=k;wDue=now()+400;say({t:'world',...w})}
 // ---- before the page starts: wait a moment for the friends, take a free car and stand next to them
 tg.before=async()=>{if(!room)return;connect();await Promise.race([ready,new Promise(r=>setTimeout(r,2500))]);if(!open)return;if(world){link.time=world.h;link.air=world.air}if(link.car<0||link.car==null||tg.taken(link.car))link.car=tg.free(link.car??-1);const p=others().find(p=>p.pos)||null;
  if(!Q.get('place')&&!Q.get('at')&&others().length){for(let i=0;i<18&&!others().some(p=>p.pos);i++)await new Promise(r=>setTimeout(r,100));const q=others().find(p=>p.pos)?.pos;if(q){const c=Math.cos(q.h),s=-Math.sin(q.h);link.place={x:q.x-c*9+s*13,z:q.z-s*9-c*13,h:q.h};delete link.home}}// two people who come in at the same moment may pick the same car: wait for the answer
  for(let n=0;n<4&&open;n++){const c=wire(link.car),a=new Promise(r=>{ack=r});say({t:'me',car:c});if(await Promise.race([a,new Promise(r=>setTimeout(()=>r(1),1500))])){me.car=c;break}link.car=tg.free(-1)}ack=null;asking=openAsk()};let asking=false;
 // ---- what to say when you come in
 const told=()=>{const D=others().filter(p=>p.i>=0&&!p.ride),n=D.filter(p=>p.n);if(!D.length)return'';const cars=and(D.map(p=>CARS[p.i].n));if(D.length==1)return(D[0].n||'Your friend')+' is driving '+cars+'.';return n.length==D.length?'Your friends are driving: '+and(D.map(p=>p.n+' in '+CARS[p.i].n))+'.':'Your friends are driving '+cars+'.'};
 function hello(){greeted=true;const t=told();if(t)toast(t,8000);else if(was1)toast(was1,6000);else if(first&&!me.ride)toast('You’re the first one here. Your friends join with the same link.',6000)}
 // ---- things on the screen
 document.head.append(el('style','',CSS));
 const box=el('section','ui'),note=el('div'),lay=el('div'),tag=new Map();box.id='tgl';box.setAttribute('aria-label','Driving together');note.id='tgt';note.setAttribute('role','status');lay.id='tgo';lay.setAttribute('aria-hidden','true');document.body.append(lay,box,note);
 let nT=0;function toast(s,ms=4200){note.textContent=s;note.classList.add('on');clearTimeout(nT);nT=setTimeout(()=>note.classList.remove('on'),ms)}tg.toast=toast;
 const MIC='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM5 11a7 7 0 0 0 14 0M12 18v3"/></svg>';
 const btn=$('#tgb');if(btn)btn.onclick=()=>invite(btn);
 // two more tabs beside the cog: friends above it, and while you are together the turntable below it
 const pal=el('button'),dj=el('button'),dk=el('section','ui'),tab=el('button','ui');pal.id='tgf';dj.id='tgd';dk.id='tgp';tab.id='tgs';dk.setAttribute('aria-label','Music');pal.innerHTML='<svg viewBox="0 0 26 24" aria-hidden="true"><path d="M3.500 20.500v-4.800l2.300-5.200a2 2 0 0 1 1.800-1.200h7.800a2 2 0 0 1 1.800 1.200l2.300 5.200v4.800h-3v-2H6.500v2zM4 15.200h15M7 17.100h.01M16 17.100h.01M21.500 2v6.500M18.250 5.250h6.500"/></svg><b></b>';dj.innerHTML='<svg viewBox="0 0 32 28" aria-hidden="true">'+DJ+'</svg>';
 $('#tools').append(pal,dj);document.body.append(dk,tab);pal.onclick=()=>{if(!room||full)invite(pal);else fold(!box.classList.contains('fold'))};
 // the card steps aside by itself and leaves a small tab with everyone's colour at the left edge
 let fT=0;const phone=()=>matchMedia(SMALL).matches,later=(ms=6000)=>{clearTimeout(fT);fT=setTimeout(()=>{if(sel||document.activeElement==nm)later();else fold(true)},ms)};
 function fold(v){clearTimeout(fT);box.classList.toggle('fold',v);tab.classList.toggle('on',v&&!!room&&!full);pal.setAttribute('aria-expanded',!!room&&!v);if(!v)later()}
 tab.setAttribute('aria-label','Show friends');tab.onclick=()=>fold(false);box.addEventListener('pointerdown',()=>later(9000));
 // the turntable
 const dh=el('h3'),dl=el('div','dl'),me_=el('button','mm');dk.append(dh,dl,me_);me_.append(el('span','','Music for me'),el('b'));me_.onclick=()=>{A.mute();deck()};dj.onclick=()=>{dk.classList.toggle('on');deck()};addEventListener('keydown',e=>{if(e.key?.toLowerCase()=='n')setTimeout(deck,60)});
 addEventListener('pointerdown',e=>{if(dk.classList.contains('on')&&!e.target.closest('#tgp,#tgd'))dk.classList.remove('on'),deck()},true);
 function deck(){const live=!!room&&!full&&open,on=!!A;dj.hidden=!on;const t=$('#trk');if(t)t.hidden=on;if(!on)dk.classList.remove('on');const o=dk.classList.contains('on');dj.setAttribute('aria-expanded',o);dj.title='Music';dj.setAttribute('aria-label','Music');if(!o)return;const mine=tg.dj(),h=lead(),k=tune&&live?tune.k:A.want().k;me_.firstChild.textContent=live?'Music for me':'Music';dh.textContent=!live?'Track':mine?'Music for everyone':(h.n||'Your friend')+' picks the music';
  dl.replaceChildren(...(mine?A.tracks():[[k,song()]]).map(([id,n])=>{const b=el(mine?'button':'p',id==k?'now':'',n);if(mine){b.setAttribute('aria-pressed',id==k);b.onclick=()=>{A.pick(id);if(!A.playing())A.mute();deck()}}return b}));me_.lastChild.textContent=A.playing()?'On':'Off'}
 // ---- someone opens the link while friends are driving: a car of your own, or a seat with one of them
 const ask=el('dialog');ask.id='tgj';let chose=null,own=false,started=false;document.body.append(ask);
 const drivers=()=>others().filter(p=>p.i>=0&&!p.ride);
 function fillAsk(){if(!ask.open)return;const D=drivers();if(!D.length){closeAsk();return}const f=ask.querySelector('input')===document.activeElement;if(f)return;const h=el('h2','',told()),n=nm.cloneNode(),b=el('div','bs');n.id='tgm';n.hidden=false;n.value=me.n;n.onkeydown=e=>{e.stopPropagation();if(e.key=='Enter')n.blur()};n.onchange=()=>{nm.value=n.value;nm.onchange()};n.onblur=()=>setTimeout(fillAsk);
  for(const p of D)b.append(bt('Ride with '+(p.n?p.n+' in ':'')+CARS[p.i].n,()=>{chose=p.id;closeAsk();if(started&&!tg.joining)seat()},'go'));b.append(bt('Drive your own car',()=>{own=true;closeAsk()},'alt'));ask.replaceChildren(h,n,b)}
 const bt=(t,f,c)=>{const b=el('button',c,t);b.onclick=f;return b};
 function openAsk(){if(!drivers().length)return false;if(!ask.open)ask.showModal();fillAsk();ask.tabIndex=-1;ask.focus({preventScroll:true});return true}
 function closeAsk(){if(ask.open)ask.close()}ask.addEventListener('cancel',()=>own=true);ask.addEventListener('close',()=>{if(A&&A.state.mode=='drive')$('#c').focus({preventScroll:true});later()});addEventListener('keydown',e=>{if(ask.open&&e.key!='Escape'&&!e.target.matches?.('input'))e.stopImmediatePropagation()},true);
 // whoever comes in by a link sees the loading screen until they sit beside their friend or drive their own car. The start screen comes only when nobody is there
 tg.joining=first;document.body.classList.toggle('joining',first);
 // whose car is likely needed next: the one they picked, or else the first friend's
 tg.next=()=>{const p=tg.joining&&!own&&(P.get(chose)||drivers()[0]);return p?p.i:-1};
 // the friend's car comes before the art and everything else far away
 tg.busy=()=>tg.joining&&!ask.open;
 const release=()=>{tg.joining=false;document.body.classList.remove('joining');window.__load?.(100)};
 async function arrive(){const nap=t=>new Promise(r=>setTimeout(r,t)),till=async(f,ms)=>{const t=now();while(!f()&&now()-t<ms)await nap(100)};let sat=false;
  try{await till(()=>open||full,6000);if(open)await till(()=>drivers().length||!P.size,1500);
   while(open&&drivers().length){greeted=true;if(chose==null&&!own)openAsk();await till(()=>!ask.open,1/0);if(own)break;const p=P.get(chose);chose=null;if(!p||p.ride||p.i<0)continue;await Promise.race([board(p,true),nap(60000)]);sat=!!me.ride;break}
   chose=null;if(own&&!sat){A.drive();await nap(300)}}catch(e){console.error(e)}
  release();if(full)toast('This playa is full: eight people are already driving here.',9000);else if(!open)toast('Your friends can’t be reached right now. You can keep driving.',6000);else if(!greeted)hello();if(!sat&&!own)A.hint();later()}
 const seat=()=>{const p=P.get(chose);chose=null;if(p&&!p.ride&&p.i>=0)board(p,true)};
 let sel=0,naming=!me.n&&!matchMedia(SMALL).matches;const rowsEl=el('ul'),foot=el('div','ft'),mic=el('button','mc'),inv=el('button','iv','Invite'),out=el('button','ot','Drive your own car'),nm=el('input');mic.innerHTML=MIC;const micT=el('span','','Voice');mic.append(micT);nm.id='tgn';nm.maxLength=18;nm.placeholder='Your name (optional)';nm.setAttribute('aria-label','Your name, for your friends');nm.value=me.n;nm.autocomplete='off';nm.enterKeyHint='done';foot.append(mic,inv,out);box.append(rowsEl,nm,foot);
 nm.onkeydown=e=>{e.stopPropagation();if(e.key=='Enter')nm.blur()};nm.onkeyup=e=>e.stopPropagation();nm.onblur=()=>{if(naming&&me.n&&sel!=-1){naming=false;draw()}};nm.onchange=()=>{me.n=nm.value.trim().slice(0,18);put(L_,'artcars-name',me.n);naming=!me.n&&naming;say({t:'me',n:me.n});draw()};
 inv.onclick=()=>invite(inv);out.onclick=()=>leave();mic.onclick=async()=>{if(me.mic){endVoice();return}mic.disabled=true;const r=await voice.start();mic.disabled=false;if(r){if(r!='off')toast(r,6000);return}me.mic=1;toast('Your friends can hear you now.',4000);say({t:'me',mic:1,deaf:0});draw()};
 function endVoice(){if(!me.mic&&!voice.on)return;voice.stop();me.mic=0;say({t:'me',mic:0,deaf:1});toast('Call ended. Your microphone is off.',3000);draw()}
 const url=()=>location.origin+location.pathname.replace(/[^/]*$/,'')+'ride/'+room;
 async function invite(at){if(!room){room=rid(10);const u=new URL(location.href);u.searchParams.set('with',room);history.replaceState(history.state,'',u);me.car=A&&A.state.mode!='row'?wire(A.state.sel):'';greeted=true;connect();draw();fold(false)}
  // the link is copied first, also on phones, where the share sheet comes on top. Said again when that sheet is gone
  const u=url();let c;try{c=navigator.clipboard.writeText(u).then(()=>true,()=>false)}catch(e){c=Promise.resolve(false)}c.then(ok=>ok&&copied());
  if(matchMedia('(pointer:coarse)').matches&&navigator.share)try{await navigator.share({title:'Ride with '+(me.n||'me')+' on the playa',url:u});if(await c)copied();return}catch(e){if(e.name=='AbortError'){if(await c)copied();return}}
  if(!await c)toast(u,2e4)}
 let cT=0;function copied(){toast('Link copied',6000);inv.textContent='Link copied';inv.classList.add('ok');later(9000);clearTimeout(cT);cT=setTimeout(()=>{inv.textContent='Invite';inv.classList.remove('ok')},5000)}
 const act=(t,f)=>{const b=el('button','',t);b.onclick=()=>{sel=0;naming=!me.n&&!phone();f();draw()};return b};
 // out of the group, and on alone
 function quit(){const s=ws;if(me.mic)endVoice();ws=null;open=false;room='';try{s?.close(1000)}catch(e){}alone();me.id=0;me.car='';stops=[];tg.cloud=null;A.alone();const u=new URL(location.href);u.searchParams.delete('with');history.replaceState(history.state,'',u);naming=false;draw();toast('You’re driving on your own again.',3000)}
 let sig='';function draw(){const on=!!room&&!full,n=on?P.size+1:0;box.classList.toggle('on',on);document.body.classList.toggle('tgon',on);document.body.classList.toggle('tgwith',n>1);if(btn)btn.textContent=on?'Invite friends':'Drive with friends';pal.title=on?'Friends':'Drive with friends';pal.setAttribute('aria-label',pal.title);pal.lastChild.textContent=n>1?n:'';tab.classList.toggle('on',on&&box.classList.contains('fold'));deck();fillAsk();if(!on){sig='';document.body.classList.remove('along');return}
  const L=[me,...others().sort((a,b)=>a.o-b.o)],s=JSON.stringify([open,sel,naming,me.mic,L.map(p=>[p.id,p.c,p.n,p.car,p.ride,p.i,p.mic])]);if(s==sig)return;sig=s;
  rowsEl.replaceChildren(...L.map(p=>{const li=el('li'),mine=p==me,i=mine?(me.ride?P.get(me.ride)?.i??-1:idx(me.car)):p.i,b=el('button','rw'),d=el('i');d.style.setProperty('--c',COL[(p.c-1)%8]);b.append(d,el('b','',mine?'You':p.n||'Friend'),el('span','',i<0?(open?'choosing a car':'connecting'):(p.ride?'with ':'')+(p.ride?(p.ride==me.id?'you':who(P.get(p.ride)||{i})):short(i))));li.dataset.id=p.id;li.append(b);
    if(!mine){b.setAttribute('aria-expanded',sel==p.id);b.onclick=()=>{sel=sel==p.id?0:p.id;draw()};if(sel==p.id){const a=el('div','ac'),d=p.ride?P.get(p.ride):p;const near=p.ride==me.id||me.ride==(d||p).id;if(!near)a.append(act('Visit',()=>A?.beside(d||p)));if(d&&!near)a.append(act('Ride along',()=>board(d,true)));if(!near)li.append(a)}}else{b.setAttribute('aria-expanded',sel==-1);b.title='Change your name';b.onclick=()=>{sel=sel==-1?0:-1;naming=sel==-1||!me.n&&!phone();draw();if(sel==-1&&!phone())nm.focus()};if(sel==-1){const a=el('div','ac');a.append(act('Leave group',quit));li.append(a)}}return li}));tab.replaceChildren(...L.map(p=>{const d=el('i');d.style.setProperty('--c',COL[(p.c-1)%8]);return d}));
  mic.classList.toggle('end',!!me.mic);micT.textContent=me.mic?'End call':'Voice';out.hidden=!me.ride;nm.hidden=!naming;document.body.classList.toggle('along',!!me.ride)}
 // ---- riding along: this page shows the friend's car as if it were yours, and their computer moves it
 async function board(p,ask){if(!A||p.i<0)return;if(ask){if(!me.ride){home=A.state.sel}toast('Getting in …',8000)}const i=p.i,n=++boarding;const ok=await A.enter(i,()=>{me.ride=p.id;me.car='';if(ask)say({t:'me',ride:p.id})});if(n!=boarding)return;boarding=0;if(!ok){if(me.ride==p.id&&!ask)leave();else toast('Could not get in. Try again.');return false}if(ask&&A.fine?.()!==false)toast('You’re riding along'+(p.n?' with '+p.n:'')+' in '+CARS[i].n+'. Drag to look around.',5000);draw()}
 async function leave(){const p=P.get(me.ride);if(!p)return;const i=tg.free(home),n=++boarding;const ok=await A.enter(i,()=>{me.ride=0;me.car=wire(i);say({t:'me',car:me.car})});if(n!=boarding)return;boarding=0;if(ok)A.beside(p);draw()}tg.leave=leave;
 const wake=()=>{boarding=0;draw()};
 // ---- called by the page
 tg.init=a=>{A=a;tg.A=a;if(open){if(world)setWorld(world);}deck();draw()};tg.started=()=>{started=true;if(tune)setTune(tune,true);if(stops.length)point({l:stops},true);if(tg.joining){arrive();return}if(room&&open&&!greeted){if(asking)greeted=true;else hello()}if(chose)seat();later()};
 // the page asks where car i is. null: it drives itself here
 tg.where=i=>{const p=tg.driver(i);if(p)return p.tr.at(now())||{x:null};if(host())return N[i].at(now());return null};
 // a car for the one who rides along. true: the page must not steer
 tg.step=dt=>{const p=tg.riding;if(!p||p.i!=A.state.sel)return!!me.ride||seatT>0;const s=p.tr.at(now());if(s)A.carried(s,dt);if(p.seen){if(!lampWas)lampWas=[A.state.lights,!!A.state.las];A.lamps(!!(p.fl&LIT),!!(p.fl&LAS))}return true};let lampWas=null;
 tg.fire=()=>me.ride?!!((tg.riding?.fl||0)&FIRE):others().some(p=>p.ride==me.id&&p.fl&FIRE);
 tg.burning=()=>others().filter(p=>p.i>=0&&!p.ride&&p.fl&FIRE&&p.i!=A.state.sel).map(p=>p.i);
 tg.honk=()=>{hornT=now()+450};
 let sT=0,sF=-1,sV=0,nT_=0;tg.tick=(dt,fireOn)=>{if(lampWas&&A&&!me.ride){A.lamps(...lampWas);lampWas=null}if(!room||!A)return;const t=now(),st=A.state,S=A.S,dr=st.mode=='drive';lay.classList.toggle('on',dr&&!A.tour());if(!open){tags();return}
  // the car under you is yours, unless somebody has it
  if(seatT&&(t>seatT||!sits(seatWas?.car))){seatT=0;seatWas=null}
  if(!me.ride&&!boarding&&!seatT&&!ask.open&&chose==null&&st.mode!='row'&&A.has()&&t>claimT){const id=wire(st.sel);if(me.car!=id){claimT=t+700;if(tg.taken(st.sel))A.go(tg.free(-1));else{me.car=id;say({t:'me',car:id})}}}
  const fl=(fireOn?FIRE:0)|(t<hornT?HORN:0)|(st.lights?LIT:0)|(st.las?LAS:0)|(dr&&!(boarding&&!me.ride)&&chose==null&&!tg.joining?DRIVE:0);
  if(me.ride){if(fl!=sF||t-sT>1000){sT=t;sF=fl;ws.send(new Uint8Array([4,fl]).buffer)}}
  else if(st.mode!='row'&&A.has()){const mv=Math.abs(S.v)>.02||Math.abs(S.rv)+Math.abs(S.pv)>.03,g=mv||sV?78:1000;if(t-sT>=g||fl!=sF){sT=t;sF=fl;sV=mv?4:Math.max(0,sV-1);ws.send(packCar(t,{x:S.pos.x,z:S.pos.z,h:S.h,v:S.v,st:S.st,ro:S.roll,pi:S.pitch},fl))}}
  tidy(t);syncWorld();syncTune();const h=host(),hi=h?h.id:me.id;if(hi!=hostWas){hostWas=hi;N.forEach(q=>{q.b.length=0;q.off=null})}
  if(!h&&dr&&P.size&&t-nT_>250){nT_=t;const C=A.cars().filter(c=>!c.me&&!bike(c.i)&&!tg.taken(c.i));if(C.length)ws.send(packAll(t,C))}tags()};
 // quiet marks for friends. dot: a small see-through dot, the name only at first, far away or out of sight. name: small words. edge: only an arrow for those out of sight
 const ARROW='<svg viewBox="0 0 24 24"><path d="M15 5 7.500 12l7.500 7"/></svg>',far=feet;
 let rT=0,boxR=null,cogR=null;tg.look=v=>{lay.classList.remove('lk-'+LOOK);LOOK=v;lay.classList.add('lk-'+v)};lay.className='lk-'+LOOK;function tags(){const seen=new Set(),dr=lay.classList.contains('on'),W=innerWidth,H=innerHeight,v=A.v3,used={l:[],r:[]},coarse=W<820||H<560,t0=now();if(t0-rT>400){rT=t0;const f=box.classList.contains('fold');boxR=(f?tab:box).getBoundingClientRect();cogR=$('#tools')?.getBoundingClientRect();if(!boxR.width)boxR=null;if(!cogR?.width)cogR=null;else cogR={left:W-58,top:cogR.top-44,bottom:cogR.top+(dj.hidden?80:144)}}if(dr)for(const p of[...P.values()].sort((a,b)=>a.id-b.id)){if(p.ride||p.i<0||!p.pos||me.ride==p.id)continue;const s=p.tr.at(t0);if(!s)continue;seen.add(p.id);if(p.nI!=p.i||p.nN!=p.n){p.nI=p.i;p.nN=p.n;p.nT=t0+7000}let g=tag.get(p.id);if(!g){g=el('div','tg');g.append(el('u'),el('i'),el('b'),el('small'));g.firstChild.innerHTML=ARROW;tag.set(p.id,g);lay.append(g)}
   const c=COL[(p.c-1)%8],d=Math.hypot(s.x-A.S.pos.x,s.z-A.S.pos.z),R=others().filter(r=>r.ride==p.id),t=who(p)+(R.length?' +'+R.length:''),talk=voice.talks(p.id)||R.some(r=>voice.talks(r.id));
   v.set(s.x,(CARS[p.i].tall||4)+.9,s.z);const w=v.clone().applyMatrix4(A.cam.matrixWorldInverse);v.project(A.cam);const x=(v.x*.5+.5)*W,y=(.5-v.y*.5)*H,mx=coarse?20:40,inn=w.z<-.5&&x>mx&&x<W-mx&&!(cogR&&x>cogR.left-8&&y>cogR.top-10&&y<cogR.bottom+10),fresh=t0<p.nT,nm_=!inn||fresh||(LOOK=='name'?d>30:d>150),show=!inn?fresh||d>28:LOOK=='edge'?fresh:fresh||talk||d>30,ds=nm_&&d>60?far(d):'';if(g._c!=c)g.style.setProperty('--c',g._c=c);if(g._t!=t)g.children[2].textContent=g._t=t;if(ds&&g._d!=ds)g.children[3].textContent=g._d=ds;
   let X=x,Y=cl(y,coarse?(H<560?100:170):120,H*.62);
   if(!inn){const a=Math.atan2(w.x,-w.z),r=a>0,l=used[r?'r':'l'];Y=H*(coarse?.40:.42)+H*.14*cl((Math.abs(a)-.5)/2.4,0,1);while(l.some(q=>Math.abs(q-Y)<34))Y+=34;l.push(Y);X=r?W-(coarse?8:16):coarse?8:16;const q=r?cogR:boxR;if(q&&Y>q.top-16&&Y<q.bottom+16)X=r?q.left-6:q.right+6}
   g.className='tg on'+(inn?'':w.x>0?' ed rt':' ed')+(talk?' sp':'')+(nm_?' nm':'')+(ds?' ds':'')+(show?' sh':'');g.style.transform=`translate(${X.toFixed(1)}px,${Y.toFixed(1)}px)`}
  for(const[id,g]of tag)if(!seen.has(id)){if(P.has(id))g.classList.remove('on');else{g.remove();tag.delete(id)}}
  for(const li of rowsEl.children)li.classList.toggle('sp',+li.dataset.id==me.id?voice.mine():voice.talks(+li.dataset.id))}
 // how the bike of a friend looks. null: it is yours, or nobody's
 // one e-bike per playa wears the googly eyes: of two who got them at the same moment, the one who came first keeps them
 const eyed=()=>{let n=0;for(const p of P.values())if(!p.ride&&/--\d+-\d+g/.test(p.car)){const k=num(p.car);if(!n||k<n)n=k}return n};tg.eyed=mine=>{const n=eyed();return !!n&&(!mine||n<me.id)};
 tg.looks=i=>{const p=tg.driver(i);if(!p)return null;const q=/--\d+-(.*)$/.exec(p.car)?.[1]||'0',n=q.includes('g')?eyed():0;return n&&(n!=num(p.car)||!me.ride&&me.id<n&&/g$/.test(me.car))?q.replace('g',''):q};
 tg.color=i=>{const p=tg.driver(i);return p?COL[(p.c-1)%8]:null};tg.mine=()=>room&&me.id?COL[(me.c-1)%8]:null;
 // everybody who sits in a car: {i, slot: 0 drives, 1.. ride along, c: colour number, me}
 tg.sitting=()=>{if(!room||!me.id)return[];const o=[],n={};const L=[me,...others()];for(const p of L)if(!p.ride){const i=p==me?A.state.sel:p.i;if(i>=0)o.push({i,slot:0,c:p.c,me:p==me,id:p.id})}for(const p of L.sort((a,b)=>a.id-b.id))if(p.ride){const i=p.ride==me.id?A.state.sel:P.get(p.ride)?.i??-1;if(i>=0)o.push({i,slot:n[i]=(n[i]||0)+1,c:p.c,me:p==me,id:p.id})}return o};
 tg.seatNo=()=>tg.sitting().find(q=>q.me)?.slot||1;
 return tg}
// the turntable, seen from above
const DJ='<circle class="f" cx="13.500" cy="15" r="11.500"/><circle class="k" cx="13.500" cy="15" r="8.400"/><circle class="k" cx="13.500" cy="15" r="5.700"/><circle class="h" cx="13.500" cy="15" r="2.400"/><path class="o" d="M28.500 3.500v11l-8 6.500"/><path stroke-width="2.400" d="M28.500 3.500v11l-8 6.500"/><circle class="f" cx="28.500" cy="3.500" r="2.300"/>';
const CSS=`
#tgl{left:calc(20px + var(--sl));top:calc(330px + var(--st));width:236px;padding:6px;border-radius:12px;background:#1a100b8c;font-size:15px;line-height:1.2;z-index:2;display:none;text-shadow:0 1px 4px #100a}#tgl.on{display:block}body:not(.driving) #tgl{top:calc(72px + var(--st))}@media(max-width:820px){.tgon:not(.driving) #hear{top:calc(215px + var(--st))!important}}.lineup #tgl,.touring #tgl{display:none}body:has(#map.big) #tgl{display:none}
#tgl ul{list-style:none;margin:0;padding:0}#tgl .rw{display:flex;align-items:center;gap:9px;width:100%;min-height:34px;padding:0 8px;border-radius:8px;text-align:left}#tgl button.rw:hover,#tgl .rw[aria-expanded=true]{background:#fbf1e21f}#tgl i{flex:none;width:12px;height:12px;border-radius:50%;background:var(--c)}#tgl .sp i{box-shadow:0 0 0 2px #1a100b,0 0 0 4.500px var(--c)}#tgl .rw b{font:700 18px/1 'Barlow Condensed',sans-serif;flex:none;max-width:104px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#tgl .rw span{color:var(--dim);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#tgl [hidden]{display:none!important}.along #stick,.along #keys{visibility:hidden}.along #swp,.along #swx{visibility:hidden}#tgl .ac,#tgl .ft{display:flex;flex-wrap:wrap;gap:6px;padding:4px 4px 6px}#tgl .ac button,#tgl .ft button{flex:1;min-height:36px;padding:0 8px;border-radius:8px;background:#fbf1e21f;font:700 17px/1 'Barlow Condensed',sans-serif;white-space:nowrap}#tgl .ac button:hover,#tgl .ft button:hover{background:#fbf1e23d}#tgl .mc{display:flex;align-items:center;justify-content:center;gap:5px}#tgl .mc svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round}#tgl .mc.end{background:#c9473a!important;color:#fff;text-shadow:none}#tgl .ot{flex-basis:100%!important;background:var(--hot)!important;color:#1d0b03;text-shadow:none}
#tgn{width:calc(100% - 8px);height:36px;margin:4px;padding:0 10px;border:0;border-radius:8px;background:#fbf1e21f;font-size:16px}#tgn::placeholder{color:#e3d3bdc0}
#tgt{position:fixed;left:50%;top:calc(84px + var(--st));transform:translate(-50%,-8px);width:max-content;max-width:min(520px,calc(100vw - 32px));padding:11px 20px 12px;border-radius:12px;background:#1a100be0;font:700 21px/1.2 'Barlow Condensed',sans-serif;text-align:center;text-wrap:balance;opacity:0;visibility:hidden;transition:opacity .35s,transform .35s,visibility .35s;pointer-events:none;z-index:8;overflow-wrap:anywhere}#tgt.on{opacity:1;visibility:visible;transform:translate(-50%,0)}
#tgo{position:fixed;inset:0;pointer-events:none;overflow:hidden;z-index:1;visibility:hidden}#tgo.on{visibility:visible}#tgo .tg{position:absolute;left:0;top:0;display:none;align-items:center;gap:5px;white-space:nowrap;color:#f6ead8;opacity:0;transition:opacity .6s;text-shadow:0 0 4px #140b07b0,0 1px 2px #140b07c0}#tgo .tg.on{display:flex}#tgo .sh{opacity:.78}#tgo .tg b{font:600 15px/1 'Barlow Condensed',sans-serif;letter-spacing:.01em}#tgo .tg small{font:500 12px/1 Barlow,sans-serif;opacity:.8}#tgo b,#tgo small{transition:opacity .6s}#tgo .tg:not(.nm) b,#tgo .tg:not(.ds) small{opacity:0}
#tgo i{flex:none;width:9px;height:9px;border-radius:50%;background:var(--c);opacity:.85;box-shadow:0 0 0 1px #140b0766,0 0 6px #140b0755}#tgo .sp i{opacity:1;animation:tgtalk .7s ease-in-out infinite alternate}@keyframes tgtalk{to{box-shadow:0 0 0 1px #140b0766,0 0 0 5px color-mix(in srgb,var(--c) 45%,transparent)}}
#tgo .tg:not(.ed){width:0;height:0;flex-direction:column-reverse;justify-content:flex-start;gap:3px}#tgo.lk-name .tg:not(.ed) i{width:7px;height:7px}#tgo u,#tgo .ed i{display:none}#tgo .ed u{display:block;width:16px;height:20px}#tgo .ed svg{display:block;width:16px;height:20px;fill:none;stroke:var(--c);stroke-width:3.200;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 0 2px #140b07a0)}#tgo .rt{flex-direction:row-reverse;right:100%;left:auto;width:max-content}#tgo .rt u{transform:scaleX(-1)}#tgo .ed.sp b{color:var(--c)}
#tools#tools#tools#tools>:is(#tgf,#tgd){display:flex!important;position:absolute;right:0;top:-42px;width:calc(54px + var(--sr));height:56px;padding:0 var(--sr) 0 0;align-items:center;justify-content:center;border-radius:14px 0 0 14px;background:#1a100ba6;color:var(--ink);opacity:1;transition:background .2s}#tools#tools#tools#tools>#tgd{top:82px}#tools#tools#tools#tools>[hidden],body:not(.driving) #tools#tools#tools#tools>#tgd{display:none!important}#tools :is(#tgf,#tgd):hover{background:#1a100bd9}:is(#tgf,#tgd) svg{width:32px;height:30px;fill:none;stroke:currentColor;stroke-width:1.700;stroke-linecap:round;stroke-linejoin:round}#tools#tools#tools :is(#tgf,#tgd)::after{content:none}.tgwith #tgf,.tgwith #tools #tgd{color:var(--hot)!important}#tgd[aria-expanded=true]{background:#1a100bf0!important}#tools #tgd svg{width:36px;height:32px}#tgd .f{fill:currentColor;stroke:none}#tgd .k{stroke:#1a100bb0;stroke-width:1.100}#tgd .h{fill:#1a100b;stroke:none}#tgd .o{stroke:#1a100b;stroke-width:5.600}#tgf b{position:absolute;left:5px;top:4px;min-width:17px;height:17px;border-radius:9px;background:var(--hot);color:#1d0b03;font:700 13px/17px 'Barlow Condensed',sans-serif;text-align:center}#tgf b:empty{display:none}
#tgp{right:calc(64px + var(--sr));top:calc(50% - 10px);width:212px;padding:10px 8px 8px;border-radius:12px;background:#1a100be0;z-index:6;display:none;transform:translateY(-34%)}#tgp.on{display:block}body:not(.driving) #tgp{display:none}#tgp h3{margin:0;padding:0 8px 8px;font:600 14px/1.15 Barlow,sans-serif;color:var(--dim)}#tgp .dl>*{display:block;width:100%;margin:0;min-height:38px;padding:8px;border-radius:8px;text-align:left;font:700 19px/1.1 'Barlow Condensed',sans-serif}#tgp .dl button:hover{background:#fbf1e21f}#tgp .now{color:#ffb27a}#tgp .dl button.now{background:#fbf1e21a}#tgp .mm{display:flex;justify-content:space-between;align-items:center;width:100%;min-height:40px;margin-top:4px;padding:6px 8px 0;border-top:1px solid #fbf1e22e;font-size:15px}#tgp .mm b{font-size:16px;color:#ffe0bf}
#tgs{left:0;top:calc(330px + var(--st));padding:9px 8px 9px calc(7px + var(--sl));border-radius:0 12px 12px 0;background:#1a100ba6;z-index:2;display:none;flex-direction:column;align-items:center;gap:7px;min-width:44px;min-height:48px;justify-content:center}#tgs i{width:11px;height:11px;border-radius:50%;background:var(--c)}.driving #tgs.on{display:flex}#tgs::after{content:none}.touring #tgs{display:none!important}body:has(#map.big) #tgs{display:none!important}
#tgl{transition:transform .3s cubic-bezier(.2,.8,.3,1),opacity .25s,visibility .3s}#tgl.fold{transform:translateX(-112%);opacity:0;visibility:hidden}
body:has(#tgj[open]) :is(#info,#row,#hear,#tgl,#tgo){opacity:0!important;visibility:hidden!important;transition:none}
#tgj{width:min(420px,calc(100vw - 32px));max-height:calc(100dvh - 32px);margin:auto;padding:22px;border:0;border-radius:16px;background:#1a100bf0;color:var(--ink);overflow:auto;outline:0}#tgj::backdrop{background:#140b0766}#tgj h2{margin:0 0 14px;font:700 27px/1.1 'Barlow Condensed',sans-serif;text-wrap:balance}#tgm{display:block;width:100%;height:44px;margin:0 0 12px;padding:0 12px;border:0;border-radius:10px;background:#fbf1e21f;font-size:16px}#tgj .bs{display:grid;gap:8px}#tgj .bs button{min-height:50px;padding:8px 14px;border-radius:10px;font:700 20px/1.1 'Barlow Condensed',sans-serif}#tgj .alt{background:#fbf1e21f}
.tgon #guide:not(.here) b{display:block!important}@media(max-width:820px),(max-height:560px) and (orientation:landscape){.tgon #guide b{font-size:16px;max-width:150px;text-shadow:0 0 6px #100c}}
@media(max-width:820px),(max-aspect-ratio:21/20){#tgs{top:calc(198px + var(--st))}#tgl{left:calc(8px + var(--sl));top:calc(198px + var(--st));width:180px;padding:3px;font-size:13px}#tgl .rw{min-height:30px;gap:6px;padding:0 6px}#tgl .rw b{font-size:16px;max-width:74px}#tgl .ac button,#tgl .ft button{min-height:38px;font-size:15px;padding:0 3px}#tgl .ft .ot{flex:1 0 100%}body:not(.driving) #tgl{top:calc(84px + var(--st))}#tgt{font-size:18px;top:calc(128px + var(--st))}body:not(.driving) #tgt{top:30%}}
@media(max-height:560px) and (orientation:landscape){#tgl{left:calc(8px + var(--sl));top:calc(86px + var(--st));width:172px;padding:3px;font-size:13px;max-height:calc(100vh - 230px);overflow:auto}#tgl .rw{min-height:28px}#tgl .rw b{font-size:16px;max-width:74px}#tgt{font-size:18px;top:calc(12px + var(--st))}body:not(.driving) #tgt{top:44%}body:not(.driving) #tgl{top:calc(48px + var(--st))}}
@media(max-height:560px) and (orientation:landscape){#tgs{top:calc(86px + var(--st))}#tgp{top:50%;transform:translateY(-50%);max-height:calc(100vh - 20px);overflow:auto}}
.under :is(#tgo,#tgt,#tgs){position:absolute}`;
