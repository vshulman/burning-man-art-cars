// Links to a scene: ?car=robot-heart&place=temple&time=night&weather=dust&drive
// Every part is optional. A word that fits nothing is ignored, and the page starts as it always does.
import {CARS} from './cars.js';
import {PIECES} from './art.js';
import {at,CITY_R} from './world.js';
import {PS,grow} from './size.js';
import {man} from './man.js';
export const back=(()=>{try{const v=JSON.parse(sessionStorage.getItem('artcars-back'));sessionStorage.removeItem('artcars-back');return v&&Date.now()-v.at<90000?v:null}catch(e){return null}})();
const Q=new URLSearchParams(back?back.q:location.search),get=(...k)=>{for(const n of k)if(Q.get(n))return Q.get(n).slice(0,60);return''};
const touch=matchMedia('(pointer:coarse)').matches;
const flat=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]/g,'');
// the whole word first, then a name that starts with it, then one that has it somewhere
const find=(q,L)=>{q=flat(q);if(!q)return-1;for(const f of[n=>n==q,n=>n.startsWith(q),n=>q.length>2&&n.includes(q)]){const i=L.findIndex(a=>a.some(n=>n&&f(flat(n))));if(i>=0)return i}return-1};
const NICK={'golden-mean':'snail',retroman:'pacman','sepia-lux':'cuttlefish','baaahs':'sheep','mister-fusion':'steel lattice'};
const car=find(get('car'),CARS.map(c=>[c.id,c.n,NICK[c.id]]));
function clock(s){const m=/^(\d\d?)(?:[:.](\d\d))?\s*([ap]m?)?$/i.exec(s.trim());if(!m||m[2]>59)return null;return{h:+m[1],m:+(m[2]||0)/60,p:(m[3]||'')[0]?.toLowerCase(),only:!m[3]}}
// time of day in hours. The page's day runs from 5:36 in the morning to 10 at night; deeper night looks like ten
const HOURS={sunrise:6.42,dawn:6.1,morning:8,noon:13,midday:13,day:13,afternoon:16,sunset:19.84,dusk:20.3,night:21.8,midnight:22};
function hour(s){const n=HOURS[flat(s)];if(n)return n;const c=clock(s);if(!c||c.h>24||c.p&&(c.h>12||!c.h))return null;let h=c.p?c.h%12+(c.p=='p'?12:0):c.h;h+=c.m;return h<4?22:Math.min(22,Math.max(5.6,h))}
const AIRS=[['calm','clear','still'],['wind','windy','light wind'],['bank','dust','dust storm','storm','whiteout','rolling dust','dust bank','dust wall','plumes'],['rain','after rain','mud','wet']],air=find(get('weather','air'),AIRS);
// a place: a piece of art, the Man, the Temple, the Esplanade, deep playa, or a clock position such as 3:00 (where that street meets the Esplanade). r: its size
const T=at(12,CITY_R),PLACES=[{a:['man','the man'],x:0,z:0,r:man.hit+1},{a:['temple','the temple'],x:T.x,z:T.z,r:38},{a:['esplanade'],...at(6,CITY_R-34),r:0},{a:['deep playa'],...at(12.7,660*PS),r:0},...PIECES.map(p=>({a:[p.id,p.n],x:p.x,z:p.z,r:p.rad}))];
// the last number of a spot in a link is the size of the playa it was made on, in hundredths. Links without it are from size 1: the spot moves along with the piece it was near, or else with the ground
const SZ=Math.round(PS*100);
function moved(x,z,h){let b=null,d=1e9;for(const p of PIECES){const q=Math.hypot(p.x0-x,p.z0-z)-p.rad;if(q<d){d=q;b=p}}const T0=Math.hypot(x,z+430)-12;let X,Z,a=0;
 if(T0<35&&T0<d){X=x;Z=z+430-CITY_R}else if(b&&d<35){a=b.da;const u=x-b.x0,v=z-b.z0,c=Math.cos(a),s=Math.sin(a);X=b.x+u*c-v*s;Z=b.z+u*s+v*c}else if(Math.hypot(x,z)<45){X=x;Z=z}else{const R=Math.hypot(x,z);if(R>365&&R<432&&!(z<0&&Math.abs(x)<-z*1.7)){const k=(R+CITY_R-430)/R;X=x*k;Z=z*k}else{const g=grow(x,z);X=g.x;Z=g.z;a=g.da}}return{x:X,z:Z,h:h-a}}
export function where(s){const m=/^(-?\d{1,4}),(-?\d{1,4})(?:,(-?\d{1,3})(?:,(\d{3}))?)?$/.exec(s.trim());if(m){let x=+m[1],z=+m[2],h=(+m[3]||0)*Math.PI/180;if(+m[4]!=SZ)({x,z,h}=moved(x,z,h));const k=Math.min(1,880*PS/(Math.hypot(x,z)||1));return{x:x*k,z:z*k,h}}const c=clock(s);if(c){if(c.h<1||c.h>12||!c.only)return null;const p=at(c.h+c.m,CITY_R-34);return{x:p.x,z:p.z,r:0}}return PLACES[find(s,PLACES.map(p=>p.a))]||null}
const pl=get('place','location','at'),row=flat(pl)=='lineup';
const moon=['none','crescent','half','full'].find(k=>k==flat(get('moon')))||null;
export const link={car,moon,time:hour(get('time')),air:air<0?null:air,storm:air==2&&/^(dust|dust ?storm|storm|whiteout)$/.test(flat(get('weather','air'))),place:row?null:where(pl),row,drive:Q.has('drive')&&!/^(0|no|false)$/.test(Q.get('drive'))};
// the start when the address names no scene: beside Pulse & Bloom, the Man behind it, at late dusk. A phone looks straight ahead, a computer from the side, so they stand turned differently
if(!location.hash&&!['car','place','location','at','time','weather','air'].some(k=>Q.has(k))){link.time=20.62;link.place=link.home=where(touch?'128,-28,183,135':'122,-52,186,135')}
// where to park car c so that the camera, which looks at its best side, has the place behind it. When driving starts at once the car stands so that the driving camera sees the place: from behind and off to one side on a computer, from behind on a touch screen.
// solid: things to keep clear of [x,z,radius], cars: the other cars {x,z,c}
// the words for the scene on screen, the other way round
export const toLink=s=>{let m=Math.round(s.t*60);const n=v=>Math.round(v)||0;return'?car='+s.car+'&place='+(s.row?'lineup':[n(s.x),n(s.z),((n(s.h*180/Math.PI)%360)+360)%360,SZ].join())+'&time='+Math.floor(m/60)+':'+String(m%60).padStart(2,'0')+'&weather='+AIRS[s.air][0]+(s.moon&&(s.t>20||s.t<6.2)?'&moon='+s.moon:'')+(s.drive?'&drive':'')};
// an exact spot is kept, unless something stands there now: then the nearest free one
function parkExact(p,c,solid,cars){const B=[...solid,...PIECES.map(q=>[q.x,q.z,q.rad])];for(const e of[0,2,4,7,11,16,22,30])for(let i=0;i<(e?12:1);i++){const x=p.x+Math.cos(i*Math.PI/6)*e,z=p.z+Math.sin(i*Math.PI/6)*e;if(Math.hypot(x,z)<890*PS&&B.every(b=>Math.hypot(b[0]-x,b[1]-z)>b[2]+c.hit)&&cars.every(k=>Math.hypot(k.x-x,k.z-z)>k.c.hit+c.hit+1))return{x,z,h:p.h}}return p}
// to: a place other than the one in the address: {x,z,r}, gap: metres further out, side: how far the camera stands to the side, turn: how the car is turned from the line to the place
export function parkAt(c,solid,cars,drive,to){if(!to&&link.place.h!=null)return parkExact(link.place,c,solid,cars);const p=to||link.place,R=Math.hypot(p.x,p.z),city=!p.r&&R<CITY_R,far=drive?c.chase*1.06:Math.hypot(c.view[0],c.view[2]);
 // out: from the place towards the camera
 let o=R<1?Math.PI/2:Math.atan2(-p.z,-p.x);if(!p.r&&!city)o+=Math.PI;
 const block=[...solid,...PIECES.map(q=>[q.x,q.z,q.rad])],free=(x,z,m)=>block.every(b=>Math.hypot(b[0]-x,b[1]-z)>b[2]+m)&&Math.hypot(x,z)<(R<CITY_R+5?CITY_R-10-c.hit:890*PS);
 // an open place, driving at once: turned as little as needed for a clear way ahead
 const near=PIECES.flatMap(q=>{const C=Math.cos(q.r||0),S=Math.sin(q.r||0);return q.hit?q.hit.filter(h=>!h[3]).map(h=>[q.x+h[0]*C+h[1]*S,q.z-h[0]*S+h[1]*C,h[2]]):[]}).concat(block),clearWay=(h,x,z)=>{if(!drive||p.r)return h;const way=t=>{const u=Math.cos(t),v=-Math.sin(t);let m=130;for(const k of near){const a=k[0]-x,b=k[1]-z,f=a*u+b*v,s=Math.abs(a*v-b*u),r=k[2]+c.hit*.6+1.5;if(f>0&&s<r)m=Math.min(m,f-Math.sqrt(r*r-s*s))}return m};let best=h,l=way(h);for(let i=1;i<25&&l<130;i++)for(const t of[i*.06,-i*.06]){const w=way(h+t);if(w>l+15){l=w;best=h+t}}return Math.atan2(Math.sin(best),Math.cos(best))};
 const sd=c.sf||(c.view[2]<0?-1:1);let first=null;for(const pass of[1,0])for(const e of[0,4,8,13])for(const t of[0,.35,-.35,.7,-.7,1.1,-1.1,1.6,-1.6,2.2,-2.2,Math.PI]){const a=o+t,d=p.r?p.r+c.hit+4+(p.gap||0)+e:e,x=p.x+Math.cos(a)*d,z=p.z+Math.sin(a)*d;
  // the camera stands a little to the side, so that the place shows beside the car and not only behind it
  const b=(p.r?a:o)+(p.side??(drive&&!touch?-sd*.4:.22)),h=drive?-b-Math.PI+(p.turn??(touch?.8:-sd*.55)):-b-Math.atan2(-c.view[2],c.view[0]),q={x,z,h:clearWay(Math.atan2(Math.sin(h),Math.cos(h)),x,z)};first=first||q;
  if(free(x,z,c.hit+1.5)&&cars.every(k=>Math.hypot(k.x-x,k.z-z)>k.c.hit+c.hit+3)&&(!pass||free(x+Math.cos(b)*far,z+Math.sin(b)*far,1.5)))return q}
 return first}
