// The art tour: your car drives itself from one art piece to the next, stops beside each for a while, while the camera films it.
// It uses the ordinary driving (dust, tracks, bumps, music), only the hands on the wheel and the camera are its own.
import {PIECES} from './art.js';
import {CITY_R} from './world.js';
const {hypot,cos,sin,atan2,min,max,abs,PI}=Math,TAU=PI*2,cl=(v,a,b)=>min(b,max(a,v)),wrap=a=>atan2(sin(a),cos(a)),R=(a,b)=>a+Math.random()*(b-a),mix=(a,b,k)=>a+(b-a)*k;
// how far out a piece reaches on the ground, everything you can bump into included
const reach=p=>{const q=PIECES.find(q=>q.x==p.x&&q.z==p.z);if(!q)return{e:p.r||(p.k=='man'?9:p.k=='temple'?12:4),h:12};const s=q.s||1;return{e:max(q.rad,...q.hit.map(h=>(hypot(h[0],h[1])+h[2])*s)),h:q.h}};
// when each piece looks best. The lit ones at night; those whose night lamps are a guess, or that are about sun and sky, by day
const HOUR={sunset:19.55,night:21.8,sunrise:6.75},BEST={uchronia:'night',homouroboros:'night',bijou:'night','pier-2':'night',love:'night',naga:'night','baba-yaga':'night','tree-of-tenere':'night','serpent-mother':'night','pulse-and-bloom':'night','pulse-bloom':'night',hybycozo:'night','shrumen-lumen':'night','black-rock-lighthouse':'night','space-whale':'sunrise','big-rig-jig':'sunrise','church-trap':'sunrise','im-fine':'sunrise','rose-wonders':'sunrise','looners-balloon':'sunrise'};
const best4=p=>BEST[PIECES.find(q=>q.x==p.x&&q.z==p.z)?.id]||'sunset',LINGER=25,ARC=15; // seconds it stands beside a piece, metres it rolls along the circle before it stops

const open=(x,z,m)=>{const r=hypot(x,z);let c=atan2(x,-z)/PI*6;if(c<0)c+=12;return r<(c>1.9&&c<10.1?CITY_R-m:880)};
// E: {S, car() -> the car's entry in cars.js, world(), cars() -> the others, calm, hop(fn) covers a jump, arrive(), touch}
export function makeTour(E){const S=E.S,T={on:false,path:[],i:0,stop:null,next:null,left:[],sh:null,shots:[]};let car=null,blk=0,slow=0,best=0,since=0,fired=0,hopping=0;
 const stops=()=>E.world().places.filter(p=>p.k=='art'&&p.d);
 // two pieces with one car at one time of day, then the next car, at the next time of day that still has art to show
 function leg(first){T.known||=new Set();for(const p of stops())if(!T.known.has(p)){T.known.add(p);if(!T.past.has(p.n))T.left.push(p)}if(!T.left.length)T.left=stops().filter(p=>p!=T.stop);if(!T.left.length)return false;
  const O=['sunset','night','sunrise'],now=E.now();if(!first&&T.set!=null&&abs(now-T.set)>.05)T.fixed=true;let L=T.left;
  if(first)T.when=now>20.6||now<5.9?'night':now<9?'sunrise':'sunset';if(!T.fixed){for(let k=first?0:1;k<4;k++){const w=O[(O.indexOf(T.when)+k)%3],q=T.left.filter(p=>best4(p)==w);if(q.length){if(!first||k){T.when=w;E.time(HOUR[w])}L=q;break}}}T.set=E.now();
  const take=(x,z)=>{let b=null,d=1e9;for(const p of L){const q=hypot(p.x-x,p.z-z);if(T.left.includes(p)&&q<d)d=q,b=p}if(b)T.left=T.left.filter(p=>p!=b);return b};const A=take(S.pos.x,S.pos.z),B=take(A.x,A.z);T.q=B?[A,B]:[A];T.legs++;return true}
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
  const e=[p.x+cos(b.s)*r,p.z+sin(b.s)*r],mx=(x+e[0])/2,mz=(z+e[1])/2,l=hypot(e[0]-x,e[1]-z)||1,W=E.world().solid.filter(s=>hypot(s[0]-mx,s[1]-mz)<l*.75+r*2+20);let L=null,near=0,lc=1e9;
  // straight, or bent a little to one side: the first line that slips between the lamp posts
  for(const o of[0,4,-4,8,-8,12,-12,17,-17,23,-23,30,-30]){if(abs(o)>l*.45)continue;const Q=[...P,...(o?[...way([x,z],[mx-(e[1]-z)/l*o,mz+(e[0]-x)/l*o],O),...way([mx-(e[1]-z)/l*o,mz+(e[0]-x)/l*o],e,O)]:way([x,z],e,O))],q=line(Q,Q.length-1,p,r,b,W);let c=abs(o)*.02;c+=trial(q.L,W);if(c<lc){lc=c;L=q.L;near=q.near}if(c<1)break}
  T.tight=lc>2;T.path=L;T.near=near;T.r=r;T.dir=b.dir;T.i=0;T.h=reach(p).h;T.rad=p.r||4;fired=0;best=0;since=0;T.time=0;T.wait=0;T.parked=false;T.takes=0;T.ms=max(T.ms||0,performance.now()-t0);return true}
 const cruise=()=>min(car.top*.85,9),stroll=()=>min(car.top*.85,3.3);
 // onward by a cut: long empty stretches are skipped, as a film would, and so is a car that is in the way
 function hop(stuck){if(hopping||!T.path.length)return;hopping=1;const fresh=(stuck||T.i>T.near)&&!T.q.length;E.hop(()=>{hopping=0;if(!T.on)return;if(fresh)E.swap();car=E.car();if(fresh&&!leg())return;
   if((fresh||stuck||T.i>T.near)&&T.q[0])arriveAt(T.q[0]);else{const L=T.path;let k=max(T.i,T.near-11);for(let n=0;n<16;n++,k=min(k+1,L.length-6)){const c=L[k];if(clearOf(c[0],c[1],2))break}const c=L[k],e=L[min(k+2,L.length-1)];put(c[0],c[1],atan2(-(e[1]-c[1]),e[0]-c[0]));T.i=best=k}
   since=0;T.sh=null;T.first=fresh?1:0;E.landed(fresh);if(fresh)E.ready()},fresh)}
 const clearOf=(x,z,m)=>E.cars().every(o=>hypot(o.x-x,o.z-z)>o.hit+car.hit+m);
 function put(x,z,h){S.pos.x=x;S.pos.z=z;S.h=h;const v=stroll();S.vx=cos(h)*v;S.vz=-sin(h)*v;S.v=v;S.st=0}
 // starts about 25 m out, on open ground, already rolling towards the piece
 function arriveAt(p){const r=ring(p),O=blocks(p),W=E.world().solid,D=r+min(26,10+cruise()*2);let b=null,bc=1e9;for(let i=0;i<24;i++){const a=i/24*TAU+Math.random()*.2,x=p.x+cos(a)*D,z=p.z+sin(a)*D;let c=Math.random()*2;if(!open(x,z,car.hit+16))c+=50;if(!clearOf(x,z,6))c+=30;for(const o of O)if(hypot(x-o[0],z-o[1])<o[2])c+=20;for(const s of W)if(hypot(x-s[0],z-s[1])<s[2]+car.hit+3)c+=20;if(c<bc)bc=c,b=[x,z,a]}
  const t=b[2]+PI-Math.asin(min(1,r/D))*(Math.random()<.5?1:-1);put(b[0],b[1],atan2(-sin(t),cos(t)));plan(0)}
 T.seen=()=>stops().filter(p=>!T.left.includes(p)&&!T.q.includes(p)&&p!=T.stop).map(p=>p.n);T.start=(out,seen)=>{T.on=true;T.left=[];T.known=null;T.past=new Set(seen||[]);T.stop=T.sh=T.set=null;T.q=[];T.legs=0;T.fixed=false;hopping=0;car=E.car();T.path=[];T.first=1;if(leg(true)&&plan(out))E.ready()};
 T.stopIt=()=>{T.on=false;T.path=[];T.sh=null};T.skip=()=>hop(true);T.cut=()=>T.sh=null;
 // once a frame, before the car moves
 T.tick=dt=>{if(!T.on)return;if(hopping)T.time=0;if(!T.path.length){if(!leg(true)||!plan(20))return;E.ready();T.sh=null;T.first=1}else if(E.car()!=car&&!hopping){T.q.unshift(T.stop);if(!plan(0))return;T.sh=null}T.time+=dt;const L=T.path;
  let bd=1e9,bi=T.i;for(let i=T.i;i<min(T.i+9,L.length);i++){const d=hypot(L[i][0]-S.pos.x,L[i][1]-S.pos.z);if(d<bd)bd=d,bi=i}T.i=bi;
  if(L.length-1-T.i<=5&&abs(S.v)<.35){T.parked=true;since=0;if(!hopping)T.wait+=dt}
  if(T.parked&&T.wait>LINGER){if(T.q.length){if(plan(0)&&T.tight){T.q.unshift(T.stop);hop(true)}}else hop(false);return}
  if(T.i>best){best=T.i;since=0}else if(!T.parked&&(since+=dt)>(abs(S.v)<.4&&T.lim>90?2:7)&&!hopping){T.stuck=(T.stuck||0)+1;T.why=[car.id,T.stop.n,T.i-T.near,T.lim,+S.v.toFixed(1)];if(T.i<T.near)T.q.unshift(T.stop);return hop(true)}
  // a slow car, or a far piece: ride along for a while, then cut to the arrival
  if(T.time>13&&(T.near-T.i)*2/max(1,cruise())>9)hop(false);
  if(!fired&&T.i>T.near+4){fired=1;E.arrive()}
  // who is ahead
  const cs=cos(S.h),sn=sin(S.h);T.side=0;T.lim=99;for(const o of E.world().solid){if(o[2]>.7)continue;const x=o[0]-S.pos.x,z=o[1]-S.pos.z,u=x*cs-z*sn,s=x*sn+z*cs,m=o[2]+car.hit+.7;if(u>-car.wb*.3&&u<m+15&&abs(s)<m)T.side+=(s>0?1:-1)*(m+.5-abs(s))*cl(1.4-u/(m+15),0,1)*1.6}for(const o of E.cars()){const x=o.x-S.pos.x,z=o.z-S.pos.z,u=x*cs-z*sn,s=x*sn+z*cs,m=o.hit+car.hit;if(u<-1||u>m+14||abs(s)>m+1.2)continue;T.side+=(s>0?1:-1)*(m+1.8-abs(s))*cl(1.3-(u-m)/14,0,1);T.lim=min(T.lim,max(u-m<2.5&&abs(s)<m*.75?0:1.4,(u-m)*.45))}};
 // for the driving itself: {st: steering angle, a: how hard to speed up}
 T.wheel=f=>{const L=T.path,n=L.length;if(!n)return{st:0,a:-f};const la=ahead(f),k=min(n-1,T.i+Math.round(la/2)),c=L[k];let dx=c[0]-S.pos.x,dz=c[1]-S.pos.z;if(T.side){const l=hypot(dx,dz)||1,x=dx/l,z=dz/l;dx+=z*T.side;dz-=x*T.side}
  const e=wrap(atan2(-dz,dx)-S.h),l=max(3,hypot(dx,dz)),st=Math.atan(2*sin(cl(e,-1.5,1.5))/l*car.wb),to=max(0,(T.near-T.i)*2-6);let v=min(cruise(),Math.sqrt(stroll()**2+2*1.1*to));if(T.i>T.near)v=stroll();{const left=(n-3-T.i)*2+.3;v=T.parked?0:min(v,Math.sqrt(max(0,1.8*left)))};v*=1-.45*min(1,abs(e));v=min(v,T.lim);return{st,a:cl((v-f)*1.6,-4,min(2.6,car.acc))}};
 // ---- the camera
 const solid=(x,z,m)=>E.world().solid.some(s=>abs(s[0]-x)<s[2]+m&&hypot(s[0]-x,s[1]-z)<s[2]+m);
 // can the car be seen from there, past the art and the other cars?
 const sees=(x,z,y=2)=>{const dx=S.pos.x-x,dz=S.pos.z-z,l=hypot(dx,dz)||1,off=(o,r)=>{const u=((o.x-x)*dx+(o.z-z)*dz)/l;return u<0||u>l-car.hit||abs((o.x-x)*dz-(o.z-z)*dx)/l>r};for(const o of E.cars())if((y<9||hypot(o.x-x,o.z-z)<o.hit+16)&&(!off(o,o.hit*.8)||hypot(o.x-x,o.z-z)<o.hit+1.5))return false;for(const s of E.world().solid)if(s[2]>.7&&!off({x:s[0],z:s[1]},s[2]*.8))return false;return true};
 // too close to the car itself, or inside it
 const inside=p=>{const x=p[0]-S.pos.x,z=p[2]-S.pos.z,c=cos(S.h),n=sin(S.h);return p[1]<(car.tall||4)+1&&abs(x*c-z*n)<car.w*.5+1.2&&abs(x*n+z*c)<max(car.hit,car.box[2])+1.2};
 // nothing big between the lens and the piece
 const bare=p=>{const a=T.stop,dx=a.x-p[0],dz=a.z-p[2],l=hypot(dx,dz)||1,off=(x,z,r)=>{const u=((x-p[0])*dx+(z-p[2])*dz)/l;return u<0||u>l-T.rad||abs((x-p[0])*dz-(z-p[2])*dx)/l>r};return hides(p)<.2&&E.cars().every(o=>off(o.x,o.z,o.hit*.8)&&hypot(o.x-p[0],o.z-p[2])>o.hit+1.5)&&E.world().solid.every(s=>s[2]<=.7||hypot(s[0]-a.x,s[1]-a.z)<T.r||off(s[0],s[1],s[2]*.8))};
 const fine=(p,of)=>!inside(p)&&open(p[0],p[2],7)&&!solid(p[0],p[2],1.3)&&(of==2?bare(p):sees(p[0],p[2],p[1]));
 // nobody right in front of the lens when a shot begins
 const clear=p=>p[1]>4||!E.folk().some(a=>abs(a.x-p[0])<5&&hypot(a.x-p[0],a.z-p[2])<5);
 // the direction and lens that hold all these points
 function frame(p,pts,asp,lo,hi,m,keep){let mx=0,mz=0;for(const q of pts){const l=hypot(q[0]-p[0],q[2]-p[2])||1;mx+=(q[0]-p[0])/l;mz+=(q[2]-p[2])/l}const y0=atan2(mz,mx);let a=9,b=-9,c=9,d=-9;for(const q of pts){const l=hypot(q[0]-p[0],q[2]-p[2]),y=wrap(atan2(q[2]-p[2],q[0]-p[0])-y0),e=atan2(q[1]-p[1],l);a=min(a,y);b=max(b,y);c=min(c,e);d=max(d,e)}
  // a little more room below, where the words are
  c-=(d-c)*.16;const hv=max((d-c)/2,Math.atan(Math.tan(min(1.4,(b-a)/2))/asp))*m;const f=cl(hv*2*180/PI,lo,hi),o={y:y0+(a+b)/2,e:(c+d)/2,f};if(keep&&hv*2*180/PI>hi){const q=frame(p,keep,asp,1,170,1),V=f*PI/360,H=Math.atan(Math.tan(V)*asp),x=max(0,H-Math.atan(Math.tan(q.f*PI/360)*asp)*1.02),y=max(0,V-q.v);o.y=q.y+cl(wrap(o.y-q.y),-x,x);o.e=q.e+cl(o.e-q.e,-y,y)}o.v=(d-c)/2;return o}
 const carPts=()=>{const l=car.w*.5,c=cos(S.h)*l,s=-sin(S.h)*l,t=car.tall||4;return[[S.pos.x+c,0,S.pos.z+s],[S.pos.x-c,0,S.pos.z-s],[S.pos.x+c,t,S.pos.z+s],[S.pos.x-c,t,S.pos.z-s]]};
 const artPts=p=>{const a=T.stop,l=hypot(a.x-p[0],a.z-p[2])||1,x=(a.z-p[2])/l*T.rad,z=-(a.x-p[0])/l*T.rad;return[[a.x+x,T.h*.3,a.z+z],[a.x-x,T.h*.3,a.z-z],[a.x,T.h,a.z],[a.x,0,a.z]]};
 // each shot: where the camera stands at age a (seconds), what it holds (1 car, 2 art, 3 both), lens limits, room around it
 const K=()=>car.chase,rel=(s,g,d,y)=>{const h=s.h+s.sd*g;return[S.pos.x-cos(h)*d*K(),max(.45,y*K()+.3),S.pos.z+sin(h)*d*K()]};
 const outw=()=>{const a=T.stop,x=S.pos.x-a.x,z=S.pos.z-a.z,l=hypot(x,z)||1;return[x/l,z/l]};
 const side=()=>T.port?.38:1;
 const GO={follow:{at:(s,a)=>rel(s,.42+a*.03,1.7,.34),of:1,lo:30,hi:52,m:1.35},side:{at:(s,a)=>rel(s,1.5+a*.02,1.75,.15),of:1,lo:20,hi:34,m:1.5},lead:{at:(s,a)=>rel(s,2.55+a*.025,1.15,.09),of:1,lo:26,hi:46,m:1.35},
  pass:{fix:s=>{const c=T.path[min(T.path.length-1,T.i+Math.round((abs(S.v)*3.6+K()*.7)/2))],x=-sin(s.h),z=-cos(s.h);return[c[0]+x*s.sd*K()*.5,.5+Math.random()*1.1,c[1]+z*s.sd*K()*.5]},of:1,lo:16,hi:52,m:1.5,most:9},
  crane:{at:(s,a)=>rel(s,.5+a*.05,1.9,.62-a*.03),of:1,lo:30,hi:50,m:1.7},reveal:{at:(s,a)=>rel(s,.30,1.35,.34+a*.012),of:3,lo:34,hi:62,m:1.12},wheel:{at:(s,a)=>rel(s,2.1+a*.03,.66,.035),of:0}};
 const AT={over:{at:(s,a)=>{const o=outw(),k=K();return[S.pos.x+o[0]*k*1.0-cos(s.h)*k*(.85-a*.03)*side(),(car.ty||2)*.8+1.8+a*.12,S.pos.z+o[1]*k*1.0+sin(s.h)*k*(.85-a*.03)*side()]},of:3,lo:30,hi:64,m:1.1},
  hero:{at:(s,a)=>{const o=outw(),k=K();return[S.pos.x+o[0]*k*.75+cos(s.h)*k*(1.05+a*.02)*side(),.75,S.pos.z+o[1]*k*.75-sin(s.h)*k*(1.05+a*.02)*side()]},of:3,lo:30,hi:66,m:1.1},
  wide:{fix:s=>{const a=T.stop,g=atan2(S.pos.z-a.z,S.pos.x-a.x)+T.dir*min(.9,stroll()*2.6/T.r)*(T.port?.6:1),d=T.r*(T.port?1.35:1)+max(K()*1.1,T.h*.9,T.rad*.8);s.g=g;return[a.x+cos(g)*d,1.2+Math.random()*1.2+max(0,(car.tall||4)-4)*.5,a.z+sin(g)*d]},drift:.22,of:3,lo:24,hi:58,m:1.12},
  high:{at:(s,a)=>{const c=T.stop;const n=atan2(S.pos.z-c.z,S.pos.x-c.x);if(s.g==null)s.g=n-T.dir*.35;const g=T.port?n-T.dir*(.16-a*.03):s.g+T.dir*a*stroll()/T.r*.6,d=T.r+K()*1.05;return[c.x+cos(g)*d,max(min(13,T.h*.4+(car.tall||4)*.4+2.5),T.port?(car.tall||4)+2:0)+a*.15,c.z+sin(g)*d]},of:3,lo:30,hi:58,m:1.1}};
 // both in one picture, side by side: from further along the circle, the car coming round towards the lens
 AT.round={at:(s,a)=>{const c=T.stop,n=atan2(S.pos.z-c.z,S.pos.x-c.x),g=n+T.dir*((T.port?.42:1.15)-a*.02),d=T.port?max(T.r*1.6+K()*.8,T.h*1.2):max(T.r*1.05+K()*.45,T.h*1.25,T.rad*1.5);return[c.x+cos(g)*d,1.5+a*.12,c.z+sin(g)*d]},of:3,lo:26,hi:64,m:1.1};
 // the piece itself, the camera walking slowly round it: from a little way off, and from close by, looking up
 const about=(s,a,d,y,w)=>{const c=T.stop;if(s.g==null)s.g=atan2(S.pos.z-c.z,S.pos.x-c.x)+s.sd*(.75+Math.random()*.5);const g=s.g+s.sd*a*w;return[c.x+cos(g)*d,y,c.z+sin(g)*d]};
 AT.orbit={at:(s,a)=>about(s,a,max(T.h*1.5,T.rad*(T.port?3.2:2.3),9),min(5,1.6+T.h*.16)+a*.08,.05),of:2,lo:22,hi:56,m:1.15};
 AT.near={at:(s,a)=>about(s,a,max(T.h*.95,T.rad*(T.port?2.4:1.7),6),1.3+a*.05,.06),of:2,lo:28,hi:64,m:1.08};
 T.at=()=>T.i>T.near-7;
 // how much of the piece the car hides from there, 0 to 1. A low car in front of something tall hides little
 const hides=p=>{const a=T.stop,da=hypot(a.x-p[0],a.z-p[2]),ds=hypot(S.pos.x-p[0],S.pos.z-p[2]);if(ds>da)return 0;const g=atan2(a.z-p[2],a.x-p[0]),w=atan2(T.rad*.75,da);let lo=9,hi=-9;for(const q of carPts()){const y=wrap(atan2(q[2]-p[2],q[0]-p[0])-g);lo=min(lo,y);hi=max(hi,y)}const o=max(0,min(hi,w)-max(lo,-w))/(2*w),t=cl(((car.tall||4)-p[1])/ds/max(.02,(T.h-p[1])/da),0,1);return o*t};
 // is the car (its middle, and most of its length) inside the picture with this direction and lens?
 const holds=(p,f,asp,loose)=>{const H=Math.atan(Math.tan(f.f*PI/360)*asp),o=q=>abs(wrap(atan2(q[2]-p[2],q[0]-p[0])-f.y)),c=carPts();const V=f.f*PI/360,e=atan2((car.tall||4)*.45-p[1],hypot(S.pos.x-p[0],S.pos.z-p[2]));return o([S.pos.x,0,S.pos.z])<H*(loose?.97:.85)&&abs(e-f.e)<V*.92&&(loose||max(o(c[0]),o(c[1]))<H*1.03)};
 const aim=(p,d,asp)=>frame(p,[...(d.of&1?carPts():[]),...(d.of&2?artPts(p):[])],asp,d.lo,(d.hi||58)+(T.port?14:0),d.m,d.of==3?artPts(p):null);
 // seen from there, does the picture hold the car now and a little later?
 const fits=(s,d)=>!(d.of&1)||d.fix&&d.of==1||holds(s.p||d.at(s,0),aim(s.p||d.at(s,0),d,T.asp),T.asp);
 function pick(){const at=T.at(),tab=at?AT:GO,last=T.shots.slice(-(at?2:3));let N=Object.keys(tab);if(!at&&T.time>3&&(T.near-T.i)*2<90)N.push('reveal');if(at)N=N.filter(k=>k!='orbit'&&k!='near');
  // the first picture always follows the car. Standing at the piece, every other one is of the piece alone
  if(T.first){T.first=0;if(!at)N=['follow']}else N=N.filter(k=>k!='follow');const alone=at&&T.parked&&T.takes++%2==0;if(alone)N=['orbit','near'];
  N=N.map(k=>[k,Math.random()+(last.includes(k)?2:0)+(at&&T.time&&T.i<T.near+3&&(k=='wide'||k=='high')?-.4:0)]).sort((a,b)=>a[1]-b[1]);let s=null;
  for(const turn of[0,1,2,3])for(const k of turn==2?(alone?['wide','high','round','hero','over']:['crane']):turn>2?['follow','crane','lead','side','wheel']:N.map(q=>q[0]))for(const sd of car.sf?[car.sf,-car.sf]:Math.random()<.5?[1,-1]:[-1,1]){const d=tab[k]||GO[k];s={k,d,sd,pk:T.parked,a:0,h:S.h,at,bad:0,turn,len:E.calm?14:at&&T.parked?R(7.5,9):R(6,8.5)};if(d.fix)s.p=d.fix(s);const p0=s.p||d.at(s,0);if(fine(p0,d.of)&&fits(s,d)&&(turn||clear(p0)&&!(at&&d.of==3&&(hides(p0)>.4||hides(s.p||d.at(s,3))>.4)))&&(s.p||fine(d.at(s,5),d.of))){T.sh=s;T.shots.push(k);T.shots=T.shots.slice(-8);return s}}
  T.sh=s={k:'high',d:GO.crane,sd:1,pk:T.parked,a:0,h:S.h,at,bad:0,len:5,last:1};T.shots.push(s.k);return s}
 // writes the pose it wants into P: p where, t what it looks at, fov
 T.camera=(dt,P,asp,yaw)=>{T.port=asp<1.05;T.asp=asp;let s=T.sh,cut=false;if(!car)return;if(!s||s.a>s.len||!(s.last&&s.a<2.5)&&(s.bad>.7&&s.a>1.6||s.bad>8||s.hid>2&&!s.turn||s.lost>.5&&s.a>1.2||(T.at()!=s.at&&s.a>3.2)||(T.parked&&!s.pk&&s.a>4)||(s.d.most&&s.a>2&&hypot(s.p[0]-S.pos.x,s.p[2]-S.pos.z)>K()*3.2))){s=pick();cut=true}s.a+=dt;s.h+=wrap(S.h-s.h)*(1-Math.exp(-dt*1.6));
  let p=s.p||s.d.at(s,s.a);if(s.p&&s.d.drift)p=[s.p[0]-sin(s.g)*T.dir*s.a*s.d.drift,s.p[1]+s.a*.05,s.p[2]+cos(s.g)*T.dir*s.a*s.d.drift];
  s.bad=fine(p,s.d.of)?0:inside(p)||s.a>.3&&solid(p[0],p[2],.5)?9:s.bad+dt;P.roll=0;P.ox=0;P.oy=s.at?.06:.02;if(s.at&&s.d.of==3)s.hid=hides(p)>.45?(s.hid||0)+dt:0;const port=asp<1.05;let f;
  if(!s.d.of){const e=atan2((car.ty||2)*.72-p[1],hypot(S.pos.x-p[0],S.pos.z-p[2]));f={y:atan2(S.pos.z-p[2],S.pos.x-p[0]),e,f:port?72:58}}
  else f=aim(p,s.d,asp);
  if(cut||!s.f)s.f=f;else{const k=1-Math.exp(-dt*(s.p&&!s.d.drift?6:2.4));s.f={y:s.f.y+wrap(f.y-s.f.y)*k,e:mix(s.f.e,f.e,k),f:mix(s.f.f,f.f,k*.6)}}
  if(s.d.of&1)s.lost=holds(p,s.f,asp,1)?0:(s.lost||0)+dt;const g=s.f,D=20;P.p.set(p[0],p[1],p[2]);P.t.set(p[0]+cos(g.y)*cos(g.e)*D,p[1]+sin(g.e)*D,p[2]+sin(g.y)*cos(g.e)*D);P.fov=g.f;
  // drag to look around: the camera swings about the car
  if(abs(yaw)>.002){const c=cos(yaw),n=sin(yaw);for(const v of[P.p,P.t]){const x=v.x-S.pos.x,z=v.z-S.pos.z;v.x=S.pos.x+x*c+z*n;v.z=S.pos.z-x*n+z*c}}return cut};
 // the wheel is handed back: where the ordinary camera can stand without art in between, and whether to cut there instead of flying through it.
 // angs: angles from straight behind to try, d: its distance, c: where the camera is now
 T.release=(angs,d,c)=>{const W=E.world().solid.filter(s=>s[2]>.3&&hypot(s[0]-S.pos.x,s[1]-S.pos.z)<d+s[2]+60),free=(ax,az,bx,bz)=>{const dx=bx-ax,dz=bz-az,l=hypot(dx,dz)||1;return W.every(s=>{const u=cl(((s[0]-ax)*dx+(s[1]-az)*dz)/l/l,0,1);return hypot(ax+dx*u-s[0],az+dz*u-s[1])>s[2]+.8})};
  let b=null;for(const g of angs){const h=S.h+g,x=S.pos.x-cos(h)*d,z=S.pos.z+sin(h)*d;if(free(S.pos.x,S.pos.z,x,z)){b={a:g,cut:!free(c.x,c.z,x,z)};break}}return b||{a:angs[0],cut:true}};
 return T}
