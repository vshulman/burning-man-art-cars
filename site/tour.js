// The art tour: your car drives itself from one art piece to the next, stops beside each for a while, while the camera films it.
// It uses the ordinary driving (dust, tracks, bumps, music), only the hands on the wheel and the camera are its own.
import {PIECES} from './art.js';
import {CITY_R} from './world.js';
import {PS} from './size.js';
const {hypot,cos,sin,atan2,min,max,abs,PI}=Math,TAU=PI*2,cl=(v,a,b)=>min(b,max(a,v)),wrap=a=>atan2(sin(a),cos(a)),R=(a,b)=>a+Math.random()*(b-a),mix=(a,b,k)=>a+(b-a)*k;
// how far out a piece reaches on the ground, everything you can bump into included
const reach=p=>{const q=PIECES.find(q=>q.x==p.x&&q.z==p.z);if(!q)return{e:p.r||(p.k=='man'?9:p.k=='temple'?12:4),h:12};const s=q.s||1;return{e:max(q.rad,...q.hit.map(h=>(hypot(h[0],h[1])+h[2])*s)),h:q.h}};
// when each piece looks best. The lit ones at night; those whose night lamps are a guess, or that are about sun and sky, by day
const HOUR={sunset:19.55,night:21.8,sunrise:6.75},BEST={apotheneum:'night','sonic-runway':'night',paraluna:'night',medusa:'night',uchronia:'night',homouroboros:'night',bijou:'night','pier-2':'night',love:'night',naga:'night','baba-yaga':'night','tree-of-tenere':'night','serpent-mother':'night','pulse-and-bloom':'night','pulse-bloom':'night',hybycozo:'night','shrumen-lumen':'night','black-rock-lighthouse':'night','space-whale':'sunrise','big-rig-jig':'sunrise','church-trap':'sunrise','im-fine':'sunrise','rose-wonders':'sunrise','looners-balloon':'sunrise'};
const best4=p=>BEST[PIECES.find(q=>q.x==p.x&&q.z==p.z)?.id]||'sunset',LINGER=27,CLOSE=[7,21],ARC=15; // seconds it stands beside a piece, metres it rolls along the circle before it stops

const open=(x,z,m)=>{const r=hypot(x,z);let c=atan2(x,-z)/PI*6;if(c<0)c+=12;return r<(c>1.9&&c<10.1?CITY_R-m:880*PS)};
// E: {S, car() -> the car's entry in cars.js, world(), cars() -> the others, calm, hop(fn) covers a jump, arrive(), touch}
// where a passenger sits to look out to the side [x, y, how far from the middle] and between which angles nothing of the car is in the way (0 is ahead, 90 straight out). From tests/open.js; one: only that side is free
const SIDE={'la-contessa':[3.4,6.1,.5,38,98,-1],'neverwas-haul':[2.2,3.4,1.05,48,102],abraxas:[-2.2,4.7,.5,38,130],'golden-mean':[-.22,2.36,.28,35,84],'robot-heart':[1.7,5.4,1,52,125],'el-pulpo-mecanico':[.82,2.18,.78,50,128],'mayan-warrior':[4.5,5.75,.25,40,125],'mister-fusion':[-.75,1.9,0,35,104],'walking-pod':[1.25,2.3,.12,40,98],baaahs:[1.8,4.78,1.6,45,108],ghost:[.22,1.7,.97,30,110],'valyrian-steel':[1.12,1.3,0,35,118],axolotl:[-1.1,7.4,.1,45,125],'burnstream-lighthouse':[.25,7.05,.8,35,135],'sepia-lux':[.3,2.6,.45,48,135],'el-pulpo-magnifico':[2.16,2.02,.52,45,108],'lucy-escargo':[1.9,2.25,.95,50,106],'mayan-warrior-galaxyer':[6.55,5.75,.7,30,130,-1],retroman:[.08,1.68,.9,30,110],'dont-panic':[.2,5.1,.4,34,130],'the-bull':[1.75,3.45,0,60,130],walter:[2.64,3.28,1.02,40,130],'rhino-redemption':[2.72,2.86,.27,40,98],'cupcake-cars':[-.52,1.43,0,40,110],'maria-del-camino':[-4.05,2.98,0,35,130],'serpent-twins':[-1.12,1.42,0,35,120],'heavy-meta':[.5,4.45,1.07,40,130],airpusher:[.97,1.49,.67,45,92],nautilus:[.3,3.9,.6,42,122],'gon-kirin':[-.78,1.92,.02,58,112],'titanics-end':[5.3,5.55,0,70,110]};
export function makeTour(E){const S=E.S,T={on:false,hold:false,riding:0,q:[],path:[],i:0,stop:null,next:null,left:[],sh:null,shots:[]};let fading=0,car=null,blk=0,slow=0,best=0,since=0,fired=0,hopping=0;
 const stops=()=>E.world().places.filter(p=>p.k=='art'&&p.d);
 // two or three pieces with one car at one time of day, then the next car, at the next time of day that still has art to show
 // ahead: only choose, so that it can be loaded while the last stop of this car is still on show
 function leg(first,ahead){if(!first&&!ahead&&T.nq&&T.nq.length){const now=E.now();if(T.set!=null&&abs(now-T.set)>.05)T.fixed=true;T.q=T.nq;T.nq=null;if(!T.fixed&&T.nt){T.when=T.nt;E.time(HOUR[T.nt])}T.set=E.now();T.legs++;return true}
  if(ahead){const w=T.when,s=T.set,q=T.q,f=T.fixed;T.nt=null;T.look=1;const ok=leg(false);T.look=0;T.nq=ok?T.q:null;T.nt=T.when;T.q=q;T.when=w;T.set=s;T.fixed=f;T.legs--;return ok}
  T.known||=new Set();for(const p of stops())if(!T.known.has(p)){T.known.add(p);if(!T.past.has(p.n))T.left.push(p)}if(!T.left.length)T.left=stops().filter(p=>p!=T.stop);if(!T.left.length)return false;
  const O=['sunset','night','sunrise'],now=E.now();if(!first&&T.set!=null&&abs(now-T.set)>.05)T.fixed=true;let L=T.left;
  if(first)T.when=now>20.6||now<5.9?'night':now<9?'sunrise':'sunset';if(!T.fixed){for(let k=first?0:1;k<4;k++){const w=O[(O.indexOf(T.when)+k)%3],q=T.left.filter(p=>best4(p)==w);if(q.length){if(!first||k){T.when=w;if(!T.look)E.time(HOUR[w])}L=q;break}}}T.set=E.now();
  const near4=(x,z,n)=>{const l=L.filter(p=>T.left.includes(p)),f=l.filter(p=>!T.old.includes(p.n)),o=(f.length>1?f:l).sort((a,b)=>hypot(a.x-x,a.z-z)-hypot(b.x-x,b.z-z)).slice(0,n),b=o[Math.floor(Math.random()*o.length)];if(b){T.left=T.left.filter(p=>p!=b);E.note(b.n)}return b};if(E.ride){
   // somewhere else every time: any piece to begin with, then one of the four nearest to it
   const A=near4(0,0,99),B=near4(A.x,A.z,4),C=B&&Math.random()<.5?near4(B.x,B.z,4):null;T.q=[A,B,C].filter(Boolean);T.legs++;return true}
  const take=(x,z)=>{let b=null,d=1e9;for(const p of L){const q=hypot(p.x-x,p.z-z);if(T.left.includes(p)&&q<d)d=q,b=p}if(b)T.left=T.left.filter(p=>p!=b);return b};const A=take(S.pos.x,S.pos.z),B=take(A.x,A.z),C=B&&Math.random()<.5?take(B.x,B.z):null;T.q=[A,B,C].filter(Boolean);T.legs++;return true}
 const gap=()=>max(5.5,car.hit*1.7),ring=p=>{const q=reach(p);return max(min(max(p.r||4,q.e)+car.hit+gap()*.8,(p.r||4)+26),car.wb/.6)};
 const blocks=not=>E.world().places.filter(p=>p.k!='camp'&&p!=not).map(p=>[p.x,p.z,reach(p).e+car.hit+3]);
 // straight there, or around whatever stands in between
 function way(a,b,O,n=0){let hit=null,ht=2;const dx=b[0]-a[0],dz=b[1]-a[1],l=hypot(dx,dz)||1;for(const o of O){const u=((o[0]-a[0])*dx+(o[1]-a[1])*dz)/l/l;if(u<=.02||u>=.98)continue;const px=a[0]+dx*u,pz=a[1]+dz*u;if(hypot(px-o[0],pz-o[1])<o[2]&&u<ht)ht=u,hit=[o,px,pz]}
  if(!hit||n>4)return[b];const[o,px,pz]=hit;let s=((px-o[0])*-dz+(pz-o[1])*dx)/l>=0?1:-1;let m=[o[0]-dz/l*s*(o[2]+2),o[1]+dx/l*s*(o[2]+2)];if(!open(m[0],m[1],20)){s=-s;m=[o[0]-dz/l*s*(o[2]+2),o[1]+dx/l*s*(o[2]+2)]}return[...way(a,m,O,n+1),...way(m,b,O,n+1)]}
 // the whole way as points 2 m apart: even steps, then rounded corners, pushed off anything solid
 function line(P,n0,p,r,b,W){P=P.slice();const n=Math.ceil(b.sw/.22);for(let i=1;i<=n;i++){const a=b.s+b.dir*b.sw*i/n;P.push([p.x+cos(a)*r,p.z+sin(a)*r])}
  let L=[],near=0;for(let i=0;i<P.length-1;i++){const[ax,az]=P[i],[bx,bz]=P[i+1],l=hypot(bx-ax,bz-az),k=max(1,Math.round(l/2));if(i==n0)near=L.length;for(let j=0;j<k;j++)L.push([mix(ax,bx,j/k),mix(az,bz,j/k)])}L.push(P[P.length-1]);
  for(let g=0;g<16;g++){L=L.map((c,i)=>i&&i<L.length-1?[(L[i-1][0]+c[0]*2+L[i+1][0])/4,(L[i-1][1]+c[1]*2+L[i+1][1])/4]:c);if(g>5)for(const c of L.slice(3))for(const s of W){const dx=c[0]-s[0],dz=c[1]-s[1],m=s[2]+car.hit+1.3;if(abs(dx)<m&&abs(dz)<m){const l=hypot(dx,dz)||1;if(l<m){c[0]=s[0]+dx/l*m;c[1]=s[1]+dz/l*m}}}}
  return{L,near}}
 const ahead=v=>max(4,car.wb*.8)+abs(v)*.6;
 // drives a line in thought, with this car's turning circle, and counts how often it would touch something
 function trial(L,W){let x=S.pos.x,z=S.pos.z,h=S.h,i=0,n=0;const v=min(cruise(),6);for(let k=0;k<400&&i<L.length-5;k++){let bd=1e9,bi=i;for(let j=i;j<min(i+9,L.length);j++){const d=hypot(L[j][0]-x,L[j][1]-z);if(d<bd)bd=d,bi=j}i=bi;const c=L[min(L.length-1,i+Math.round(ahead(v)/2))],e=cl(wrap(atan2(z-c[1],c[0]-x)-h),-1.5,1.5),l=max(3,hypot(c[0]-x,c[1]-z)),st=cl(Math.atan(2*sin(e)/l*car.wb),-.72,.72);
   h+=v*.3/car.wb*Math.tan(st);x+=cos(h)*v*.3;z-=sin(h)*v*.3;for(const s of W){const m=s[2]+car.hit+.5;if(abs(s[0]-x)<m&&hypot(s[0]-x,s[1]-z)<m)n++}}return n}
 function plan(out){const t0=performance.now();car=E.car();out||=car.wb*.9;const p=T.q.shift();if(!p)return false;T.stop=p;p.seen=0;const q=T.q[0]||p,r=ring(p),sw0=cl(ARC/r,.5,1.6),O=blocks(p);let x=S.pos.x,z=S.pos.z;const P=[[x,z]];
  {x+=cos(S.h)*out;z-=sin(S.h)*out;P.push([x,z])}
  const d=hypot(x-p.x,z-p.z),a0=atan2(z-p.z,x-p.x),off=d>r?Math.acos(r/d):0,exit=atan2(q.z-p.z,q.x-p.x);let b=null,bc=1e9;
  // both ways round, short or long: the one that stays clear, meets the car's heading and ends facing the next piece
  for(const dir of[1,-1])for(const sw of[sw0*.94,sw0,sw0*1.1]){const s=a0+dir*off,e=s+dir*sw;let c=abs(sw-sw0)*2;for(let i=0;i<=8;i++){const a=s+dir*sw*i/8,u=p.x+cos(a)*r,v=p.z+sin(a)*r;if(!open(u,v,car.hit+12))c+=9;for(const o of O)if(hypot(u-o[0],v-o[1])<o[2]-1)c+=6}
   if(q!=p)c+=abs(wrap(e+dir*PI/2-exit))*3;const tx=p.x+cos(s)*r-x,tz=p.z+sin(s)*r-z;c+=abs(wrap(atan2(-tz,tx)-S.h))*2.5;if(c<bc)bc=c,b={dir,s,sw}}
  const e=[p.x+cos(b.s)*r,p.z+sin(b.s)*r],mx=(x+e[0])/2,mz=(z+e[1])/2,l=hypot(e[0]-x,e[1]-z)||1,W=E.world().solid.concat((E.world().allBikes?.()||[]).map(b=>[b.x,b.z,.55])).filter(s=>hypot(s[0]-mx,s[1]-mz)<l*.75+r*2+20);let L=null,near=0,lc=1e9;
  // straight, or bent a little to one side: the first line that slips between the lamp posts
  for(const o of[0,4,-4,8,-8,12,-12,17,-17,23,-23,30,-30]){if(abs(o)>l*.45)continue;const Q=[...P,...(o?[...way([x,z],[mx-(e[1]-z)/l*o,mz+(e[0]-x)/l*o],O),...way([mx-(e[1]-z)/l*o,mz+(e[0]-x)/l*o],e,O)]:way([x,z],e,O))],q=line(Q,Q.length-1,p,r,b,W);let c=abs(o)*.02;c+=trial(q.L,W);if(c<lc){lc=c;L=q.L;near=q.near}if(c<1)break}
  T.tight=lc>2;T.path=L;T.near=near;T.r=r;T.dir=b.dir;T.i=0;T.h=reach(p).h;T.rad=p.r||4;fired=0;best=0;since=0;T.time=0;T.wait=0;T.late=0;T.parked=false;T.takes=0;T.rideAt=E.ride&&!E.calm&&!((T.drives=(T.drives||0)+1)%2)==T.even?4:1e9;T.ms=max(T.ms||0,performance.now()-t0);if(E.ahead&&!T.q.length&&!T.nq)leg(false,true);return true}
 const cruise=()=>min(car.top*.85,9),stroll=()=>min(car.top*.85,3.3);
 // onward by a cut: long empty stretches are skipped, as a film would, and so is a car that is in the way
 function hop(stuck){if(hopping||!T.path.length)return;hopping=1;const fresh=(stuck||T.i>T.near)&&!T.q.length;E.hop(()=>{hopping=0;T.riding=0;if(!T.on)return;if(fresh)E.swap();car=E.car();if(fresh&&!leg())return;
   if((fresh||stuck||T.i>T.near)&&T.q[0])arriveAt(T.q[0],fresh&&E.ride?7:0);else{const L=T.path;let k=max(T.i,T.near-(E.ride?cl(Math.round(cruise()*1.4),4,11):11));for(let n=0;n<16;n++,k=min(k+1,L.length-6)){const c=L[k];if(clearOf(c[0],c[1],2))break}const c=L[k],e=L[min(k+2,L.length-1)];put(c[0],c[1],atan2(-(e[1]-c[1]),e[0]-c[0]));T.i=best=k}
   since=0;T.sh=null;T.first=fresh?1:0;E.landed(fresh);if(fresh)E.ready()},fresh)}
 const fade=fn=>{fading=1;const n=T.legs;E.fade(()=>{fading=0;if(T.on&&!hopping&&n==T.legs)fn()})};
 const clearOf=(x,z,m)=>E.cars().every(o=>hypot(o.x-x,o.z-z)>o.hit+car.hit+m);
 function put(x,z,h){S.pos.x=x;S.pos.z=z;S.h=h;const v=stroll();S.vx=cos(h)*v;S.vz=-sin(h)*v;S.v=v;S.st=0}
 // starts about 25 m out, on open ground, already rolling towards the piece
 // far: that many seconds of driving out instead, at full speed, with a clear way there
 function arriveAt(p,far){const r=ring(p),O=blocks(p),W=E.world().solid,D=r+(far?max(12,cruise()*far+8):min(26,10+cruise()*2));let b=null,bc=1e9;for(let i=0;i<24;i++){const a=i/24*TAU+Math.random()*.2,x=p.x+cos(a)*D,z=p.z+sin(a)*D;let c=Math.random()*2;if(far)for(const o of O){const u=cl((o[0]-x)*-cos(a)+(o[1]-z)*-sin(a),0,D-r);if(hypot(x-cos(a)*u-o[0],z-sin(a)*u-o[1])<o[2]+2)c+=9}if(!open(x,z,car.hit+16))c+=50;if(!clearOf(x,z,6))c+=30;if(far&&E.look){const A=[];for(const k of[5,7,9]){const u=min(D-r,k*cruise());A.push([x-cos(a)*u,z-sin(a)*u,atan2(sin(a),-cos(a))])}c-=9*(sights(0,A)||{n:0}).n}for(const o of O)if(hypot(x-o[0],z-o[1])<o[2])c+=20;for(const s of W)if(hypot(x-s[0],z-s[1])<s[2]+car.hit+3)c+=20;if(c<bc)bc=c,b=[x,z,a]}
  const t=b[2]+PI-Math.asin(min(1,r/D))*(Math.random()<.5?1:-1);put(b[0],b[1],atan2(-sin(t),cos(t)));if(far){const v=cruise()*.9;S.vx=cos(S.h)*v;S.vz=-sin(S.h)*v;S.v=v}plan(0)}
 T.seen=()=>stops().filter(p=>!T.left.includes(p)&&!(T.nq&&T.nq.includes(p))&&!T.q.includes(p)&&p!=T.stop).map(p=>p.n);T.start=(out,seen)=>{T.on=true;T.left=[];T.known=null;T.past=new Set(seen||[]);T.stop=T.sh=T.set=null;T.q=[];T.legs=0;T.nq=null;T.late=0;T.fixed=false;hopping=0;fading=0;T.riding=0;T.drives=0;T.even=false;T.old=E.ride?E.old():[];car=E.car();T.path=[];T.first=1;if(!leg(true))return;if(E.ride)arriveAt(T.q[0],12);else if(!plan(out))return;E.ready()};
 T.stopIt=()=>{T.on=T.hold=false;T.riding=0;T.path=[];T.sh=null};T.skip=()=>hop(true);
 // once a frame, before the car moves
 T.tick=dt=>{if(!T.on)return;if(hopping)T.time=0;if(!T.path.length){if(!leg(true)||!plan(20))return;E.ready();T.sh=null;T.first=1}else if(E.car()!=car&&!hopping){T.q.unshift(T.stop);if(!plan(0))return;T.sh=null}T.time+=dt;const L=T.path;
  let bd=1e9,bi=T.i;for(let i=T.i;i<min(T.i+9,L.length);i++){const d=hypot(L[i][0]-S.pos.x,L[i][1]-S.pos.z);if(d<bd)bd=d,bi=i}T.i=bi;
  if(L.length-1-T.i<=5&&abs(S.v)<.35){T.parked=true;since=0;if(!hopping)T.wait+=dt}
  if(T.parked&&T.wait>LINGER){if(T.q.length){if(plan(0)&&T.tight){T.q.unshift(T.stop);hop(true)}}else if(!E.ahead||E.there(T.nq&&T.nq[0],true)||(T.late+=dt)>8)hop(false);return}
  if(T.i>best){best=T.i;since=0}else if(!T.parked&&(since+=dt)>(abs(S.v)<.4&&T.lim>90?2:7)&&!hopping){T.stuck=(T.stuck||0)+1;T.why=[car.id,T.stop.n,T.i-T.near,T.lim,+S.v.toFixed(1)];if(T.i<T.near)T.q.unshift(T.stop);return hop(true)}
  // a slow car, or a far piece: ride along for a while, then cut to the arrival
  if(T.time>13&&(T.near-T.i)*2/max(1,cruise())>9&&(!E.ahead||E.there(T.stop)||(T.late+=dt)>8))hop(false);
  // every other drive: along as a passenger for a while, and out again before the piece fills the window
  if(!hopping&&!fading){if(T.riding){T.riding+=dt;if((T.near-T.i)*2<max(6,cruise()*2.4)||T.riding>10||T.parked)fade(()=>{T.riding=0;T.sh=null})}
   else if(T.time>T.rideAt){const left=(T.near-T.i)*2;if(left>max(6,cruise()*2.4)+cruise()*3.5&&abs(S.v)>.4&&(!E.look||(sights()||{n:0}).n>(T.time<8?.12:.05))){fade(()=>{T.riding=1;T.ry=null;T.sight=null});T.rideAt=1e9}else if(T.time>(E.look?11:9)){T.rideAt=1e9;if(E.look)T.even=!T.even}}}
  if(!fired&&T.i>T.near+4){fired=1;E.arrive()}
  // who is ahead
  const cs=cos(S.h),sn=sin(S.h);T.side=0;T.lim=99;for(const o of E.world().solid.concat((E.world().near?.(S.pos.x,S.pos.z)||[]).map(b=>[b.x,b.z,.55]))){if(o[2]>.7)continue;const x=o[0]-S.pos.x,z=o[1]-S.pos.z,u=x*cs-z*sn,s=x*sn+z*cs,m=o[2]+car.hit+.7;if(u>-car.wb*.3&&u<m+15&&abs(s)<m)T.side+=(s>0?1:-1)*(m+.5-abs(s))*cl(1.4-u/(m+15),0,1)*1.6}for(const o of E.cars()){const x=o.x-S.pos.x,z=o.z-S.pos.z,u=x*cs-z*sn,s=x*sn+z*cs,m=o.hit+car.hit;if(u<-1||u>m+14||abs(s)>m+1.2)continue;T.side+=(s>0?1:-1)*(m+1.8-abs(s))*cl(1.3-(u-m)/14,0,1);T.lim=min(T.lim,max(u-m<2.5&&abs(s)<m*.75?0:1.4,(u-m)*.45))}};
 // for the driving itself: {st: steering angle, a: how hard to speed up}
 T.wheel=f=>{const L=T.path,n=L.length;if(!n)return{st:0,a:-f};const la=ahead(f),k=min(n-1,T.i+Math.round(la/2)),c=L[k];let dx=c[0]-S.pos.x,dz=c[1]-S.pos.z;if(T.side){const l=hypot(dx,dz)||1,x=dx/l,z=dz/l;dx+=z*T.side;dz-=x*T.side}
  const e=wrap(atan2(-dz,dx)-S.h),l=max(3,hypot(dx,dz)),st=Math.atan(2*sin(cl(e,-1.5,1.5))/l*car.wb),to=max(0,(T.near-T.i)*2-6);let v=min(cruise(),Math.sqrt(stroll()**2+2*1.1*to));if(T.i>T.near)v=stroll();{const left=(n-3-T.i)*2+.3;v=T.parked?0:min(v,Math.sqrt(max(0,1.8*left)))};v*=1-.45*min(1,abs(e));v=min(v,T.lim);return{st,a:cl((v-f)*1.6,-4,min(2.6,car.acc))}};
 // ---- the camera: one calm eye in the air, no cuts. It follows the car from above and at a distance, always from the far side, so that the piece the car is heading for is in the picture
 // beyond it, and sweeps slowly from one side to the other,
 // glides over to the piece when the car gets there, circles it, and glides back to the car when that drives on
 const V={on:false},CIRCLE=.165,SWEEP=.17; // radians a second round a piece, and how fast it sweeps from side to side
 // towards b without a jolt: v is the speed it has, t about how long it takes, top the most speed
 const ease=(o,k,b,t,dt,top=1e9)=>{const v='v'+k,w=2/t,x=w*dt,e=1/(1+x+.48*x*x+.235*x*x*x),c=cl(o[k]-b,-top*t,top*t),q=(o[v]+w*c)*dt;const to=o[k]-c;o[v]=(o[v]-w*q)*e;o[k]=to+(c+q)*e};
 const smooth=x=>{x=cl(x,0,1);return x*x*(3-2*x)};
 // things that stand up in the air: [x, z, radius, height]. Near them the camera goes higher, and it rises until it can look over them
 const tall=()=>{const o=[];for(const p of E.world().places)if(p.k!='camp'){const q=reach(p);o.push([p.x,p.z,q.e,p.k=='man'?24:p.k=='temple'?22:q.h,p])}for(const c of E.cars())o.push([c.x,c.z,c.hit,c.tall||8,c]);o.push([S.pos.x,S.pos.z,car.hit,car.tall||4,car]);return o};
 // what a passenger could look at: how big it stands there over the next seconds, inside the free part of the view. Returns the best on either side, or only on side s
 const sideOf=()=>SIDE[car.id]||[...(car.ride||[car.seat[0]-.1,car.seat[1],car.seat[2]]).slice(0,2),abs((car.ride||car.seat)[2]),45,110];
 function sights(s0,A){const C=sideOf(),lo=C[3]*PI/180,hi=C[4]*PI/180,v=max(1,abs(S.v));if(!A){A=[];for(const k of[.5,2.5,4.5,6.5]){const i=min(T.path.length-2,T.i+Math.round(k*v/2)),a=T.path[max(0,i)],b=T.path[min(T.path.length-1,i+2)];if(a&&b)A.push([a[0],a[1],atan2(-(b[1]-a[1]),b[0]-a[0])])}}
  const m=innerWidth<innerHeight?-.03:.11;let best=null;for(const q of tall()){if(q[4]==car||!q[4]||q[4].k&&!q[4].n)continue;const c=q[4]&&q[4].k?1:.45;for(const s of[1,-1]){if(s0&&s!=s0||C[5]&&s!=C[5])continue;let n=0,k=0,late=1;for(const[x,z,h]of A){k++;const l=hypot(q[0]-x,q[1]-z),o=s*wrap(atan2(z-q[1],q[0]-x)-h);if(k<3&&o<lo-m)late*=m>0?.5:.15;if(l>q[2]+4&&o>lo-m&&o<hi+m)n+=min(.5,max(q[3],q[2]*1.2)/l)*Math.exp(-l/260)}n*=late*c/max(1,A.length)*(q[4]==T.stop?1.5:1);if(n>(best?best.n:0))best={n,s,q}}}return best}
 // the passenger's view. eye: where the seat is now. Looks ahead, turned a little towards the piece, and keeps the horizon steady while the car rocks
 T.seat=(dt,P,asp,yaw,at,mid)=>{if(E.look){if(T.ry==null||!T.sight){T.sight=sights()||{n:0,s:sideOf()[5]||-1,q:null};T.gone=0}
  const C=sideOf(),g=T.sight,lo=C[3]*PI/180,hi=C[4]*PI/180,e=at(C[0],C[1],-g.s*C[2]);let o=(lo+hi)/2,big=.2,y=e.y;if(g.q){const q=g.q,l=max(2,hypot(q[0]-e.x,q[1]-e.z));o=g.s*wrap(atan2(e.z-q[1],q[0]-e.x)-S.h);big=max(q[3],q[2]*1.2)/l;y=q[3]*.45;
    // out of the window's reach: over to the next thing on this side
    if(o>hi+.12||o<lo-(asp<1.05?.12:.25)){if((T.gone+=dt)>.5){T.gone=0;const n=sights(g.s);if(n&&n.n>.1&&n.q[4]!=q[4])g.q=n.q;else if(T.riding>3)T.riding=11}}else T.gone=0;
    const u=cl((y-e.y)/l,-.12,.2);if(T.ry==null)Object.assign(T,{ru:u,vru:0});ease(T,'ru',u,1.8,dt,.2)}else{if(T.ry==null)Object.assign(T,{ru:-.02,vru:0})}
  const to=g.s*cl(o,lo,hi),f=cl(big*1.9*180/PI+8,asp<1.05?52:42,asp<1.05?70:58);if(T.ry==null)Object.assign(T,{ry:to,vry:0,rf:f,vrf:0});ease(T,'ry',to,1.5,dt,.6);ease(T,'rf',f,3,dt,5);
  const h=S.h+T.ry+yaw;P.p.copy(e);P.t.set(e.x+cos(h)*10,e.y+T.ru*10,e.z-sin(h)*10);P.fov=T.rf;P.ox=P.oy=0;P.roll=-S.roll*.3*cos(T.ry);return}
  const eye=at(mid[0],mid[1],mid[2]),p=T.stop,l=hypot(p.x-eye.x,p.z-eye.z),d=wrap(atan2(eye.z-p.z,p.x-eye.x)-S.h),lim=car.ride?.[3]??.5,to=cl(d,-lim,lim)*smooth((2.4-abs(d))/1.2),up=cl((reach(p).h*.35-eye.y)/max(20,l),-.1,.05);if(T.ry==null)Object.assign(T,{ry:to,vry:0,ru:up,vru:0});ease(T,'ry',to,2.2,dt,.3);ease(T,'ru',up,2.2,dt);
  const h=S.h+T.ry+yaw;P.p.copy(eye);P.t.set(eye.x+cos(h)*10,eye.y+T.ru*10-.25,eye.z-sin(h)*10);P.fov=asp<1.05?72:60;P.ox=P.oy=0;P.roll=-S.roll*.4};
 T.at=()=>T.i>T.near-7;
 T.cut=()=>{if(T.riding){T.riding=0;T.sh=null;return}V.p=V.p>PI?V.p-PI:V.p+PI};
 T.camera=(dt,P,asp,yaw)=>{if(!car||!T.stop)return false;const port=T.port=asp<1.05,fov=port?56:44,hh=Math.atan(Math.tan(fov*PI/360)*asp),half=min(fov*PI/360,hh),wide=min(.5,hh*.8),slow=E.calm?.5:1,at=T.at()&&T.path.length>0;
  const away=()=>-atan2(S.pos.z-T.stop.z,S.pos.x-T.stop.x),fresh=!T.sh||!V.on;if(fresh){Object.assign(V,{on:true,m:at?1:0,vm:0,h:away(),vh:0,p:(Math.random()<.5?0:PI)+.3,o:null,vo:0,va:0,up:0,vup:0,lift:0,vlift:0,art:T.stop,spin:0,age:0,z:0,vz:0});V.a=V.h+wide*sin(V.p)}
  V.age+=dt;if(at&&V.m<.02||fresh)V.art=T.stop;const c=V.art||T.stop,held=at&&c==T.stop;
  ease(V,'m',held?1:0,held?2.6:2.2,dt);ease(V,'z',held&&T.wait>CLOSE[0]&&T.wait<CLOSE[1]?1:0,2.4,dt);const z=smooth(V.z);const m=smooth(V.m);
  {if(!held){const to=V.h+wrap(away()-V.h);ease(V,'h',to,1.6,dt,.5)}}
  // where it stands around what it looks at, as an angle in the world
  if(held&&V.m>.25){if(!V.spin){V.spin=V.va<0?-1:1;V.rate=CIRCLE;const q=PIECES.find(p=>p.x==c.x&&p.z==c.z);if(q){const D=wrap(atan2(-cos(q.r||0),sin(q.r||0))-V.a);V.spin=D<0?-1:1;V.rate=cl(abs(D)/15,.07,.19)}} // the way round, and how fast, that has the front of the piece in the close-up
   V.va+=cl((T.wait<CLOSE[1]?V.spin*V.rate:(V.spin=T.q[0]&&T.wait<LINGER-1?wrap(-atan2(c.z-T.q[0].z,c.x-T.q[0].x)-V.a)<0?-1:1:V.spin)*CIRCLE)*slow*(1-.42*z)-V.va,-.12*dt,.12*dt);V.a+=V.va*dt;V.back=true}
  else{if(V.back){V.back=false;V.spin=0;V.h=away();V.vh=0;V.p=wrap(V.a-V.h)<0?PI*1.5:PI/2}
   V.p=(V.p+dt*SWEEP*slow*(held?0:1))%TAU;const to=V.a+wrap(V.h+wide*sin(V.p)-V.a);const a0=V.a,v0=V.va;ease(V,'a',to,3.2,dt,.36);V.va=cl(V.va,v0-.22*dt,v0+.22*dt);V.a=a0+V.va*dt}
  // how far: the whole car with plenty of ground around it, or the whole piece
  const{h,e:out}=reach(c||{x:0,z:0}),rad=max((c&&c.r)||4,3),Rc=car.w*.5+(car.tall||4)*.2,Ra=max(rad*1.02,h*.56),dc=cl(Rc*(port?1.45:1.9)/sin(half),20,66),da=cl(Ra*(port?1.12:1.3)/sin(half),15,85),dn=min(da*.8,max(out+3,da*.45,h>20?h*1.15:0)),fz_=cl((T.wait-CLOSE[0]-1)/(CLOSE[1]-CLOSE[0]-1),0,1);
  const d=mix(dc,mix(da,dn,z),m),fx=mix(S.pos.x,c?c.x:0,m),fz=mix(S.pos.z,c?c.z:0,m),fy=mix((car.tall||4)*.42,h*mix(.44,mix(.7,.36,smooth(fz_)),z),m);
  let e=mix((port?.42:.35)+.05*sin(V.age*.09),(port?.33:.25)+.06*sin(V.age*.13),m),a=-V.a+yaw;e=mix(e,.13,z*m);const Q=tall(),spot=e=>[fx+cos(a)*d*cos(e),fy+d*sin(e),fz+sin(a)*d*cos(e)];
  // over the top of whatever stands in between
  const looks=p=>{const dx=fx-p[0],dz=fz-p[2],l=hypot(dx,dz)||1;return Q.every(o=>{if(o[4]==c&&m>.35||o[4]==car&&m<.65)return true;const u=((o[0]-p[0])*dx+(o[1]-p[2])*dz)/l/l;if(u<=0||u>=1)return true;const off=abs((o[0]-p[0])*dz-(o[1]-p[2])*dx)/l;if(o[4]==car)return off>o[2]+rad*.45||p[1]+(fy*.6-p[1])*u>o[3]*.95;return off>o[2]*.8||p[1]+(fy-p[1])*u>o[3]*.92})};
  let up=0;for(;up<.72;up+=.08)if(looks(spot(e+up)))break;ease(V,'up',up>=.72?.3:up,2,dt);e+=V.up;let p=spot(e);
  let lift=0;for(const o of Q){const g=hypot(o[0]-p[0],o[1]-p[2])-o[2];const w=mix(14,6,z);if(g<w)lift=max(lift,(o[3]+3-p[1])*(1-smooth((g-3+z*2)/(w-3)))*(o[4]==c?1-z:1))}ease(V,'lift',lift,.9,dt);if(fresh)V.lift=lift;p[1]=max(mix(2.5,1.9,z),p[1]+V.lift);
  T.sh={k:m>.5?'art':'car',at,m,a:V.age};
  P.roll=0;P.ox=0;P.oy=.05*m+.02;P.p.set(p[0],p[1],p[2]);
  // on the way it looks past the car: turned towards the piece as far as the car stays well inside the picture, with the car low in it and the horizon above
  const df=hypot(fx-p[0],fz-p[2]),b=atan2(fz-p[2],fx-p[0]),q=wrap(atan2(T.stop.z-p[2],T.stop.x-p[0])-b),to=cl(q*.5,-.55*hh,.55*hh)*smooth((2.6-abs(q))/1.4);if(V.o==null)V.o=to;ease(V,'o',to,1.2,dt);
  const n=b+V.o*(1-m),u=atan2(fy-p[1],df)+(1-m)*(port?.25:.23)*fov*PI/180;P.t.set(p[0]+cos(n)*df,p[1]+Math.tan(u)*df,p[2]+sin(n)*df);P.fov=mix(fov,port?43:30,z*m);T.sh.z=z;return fresh};
 // the wheel is handed back: where the ordinary camera can stand without art in between, and whether to cut there instead of flying through it.
 // angs: angles from straight behind to try, d: its distance, c: where the camera is now
 T.release=(angs,d,c)=>{const W=E.world().solid.filter(s=>s[2]>.3&&hypot(s[0]-S.pos.x,s[1]-S.pos.z)<d+s[2]+60),free=(ax,az,bx,bz)=>{const dx=bx-ax,dz=bz-az,l=hypot(dx,dz)||1;return W.every(s=>{const u=cl(((s[0]-ax)*dx+(s[1]-az)*dz)/l/l,0,1);return hypot(ax+dx*u-s[0],az+dz*u-s[1])>s[2]+.8})};
  let b=null;for(const g of angs){const h=S.h+g,x=S.pos.x-cos(h)*d,z=S.pos.z+sin(h)*d;if(free(S.pos.x,S.pos.z,x,z)){b={a:g,cut:!free(c.x,c.z,x,z)};break}}return b||{a:angs[0],cut:true}};
 return T}
