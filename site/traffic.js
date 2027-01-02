// The other cars drive around by themselves while you drive: to the Man, the art, the Temple, along the Esplanade and out to deep playa.
// They stop for a while where they arrive, the sound cars longest, so people and bikes can gather.
import {at,CITY_R} from './world.js';
import {PS} from './size.js';
import {nearby} from './solids.js';
import {inside,wayOut} from './edge.js';
// on a larger playa more cars head for deep playa, and stay there longer
const WILD=Math.min(1,(PS-1)*3);
export const SOUND={'mayan-warrior':1,'mayan-warrior-galaxyer':1,'robot-heart':1,baaahs:1};const R=(a,b)=>a+Math.random()*(b-a),cl=(v,a,b)=>Math.min(b,Math.max(a,v)),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
// cars: every loaded car, yours too, renewed each frame: {i,id,x,z,h,v,moving,music,me}. Empty while the lineup is up
// RetroMan (duo[0]) chases the Ghost (duo[1]) whenever you drive neither. The Ghost picks the way, never to deep playa, and hurries when RetroMan gets close; RetroMan never quite gets there
// the real outline of each car, measured from its model: back end, front end, half the width at a person's height, half the width up to 5 m. A new car without a line here counts as one circle (`hit`)
const HULL={'beater-bike':[-.9,.9,.33,.35],'e-bike':[-.95,.9,.35,.35],'rainbow-truck':[-4.7,4.4,1.15,1.1],'la-contessa':[-6.2,6.7,2.3,2.7],'neverwas-haul':[-4.3,4.3,1.9,2],abraxas:[-7.5,8.5,2.2,2.7],'golden-mean':[-2.3,2.3,1,1],'robot-heart':[-8.1,6.9,1.7,1.8],'el-pulpo-mecanico':[-3.3,5.1,1.3,2.5],'mayan-warrior':[-7.3,7.3,1.6,1.9],'mister-fusion':[-4.2,4.2,1.3,1.4],'walking-pod':[-2.2,2.2,1.5,1.5],baaahs:[-7,6,2.7,2.8],ghost:[-2.2,2.2,1,1],'valyrian-steel':[-4.3,4.3,1.35,1.4],axolotl:[-8.2,7,2.1,2.8],'burnstream-lighthouse':[-3.3,3.3,1.4,1.5],'sepia-lux':[-5.3,5.3,2.3,2.3],'el-pulpo-magnifico':[-5.3,6.1,1.5,2.7],'lucy-escargo':[-8.1,4.3,1.8,2.3],'mayan-warrior-galaxyer':[-11.3,12.3,2.4,3],retroman:[-2.2,2.2,.9,.95],'dont-panic':[-4.3,4.3,1.4,1.6],'the-bull':[-2.4,4.3,1.1,1.5],walter:[-6,5.2,1.3,1.5],'rhino-redemption':[-3.3,5.1,1.3,1.5],'maria-del-camino':[-4.2,2.2,1.1,1.1],'heavy-meta':[-6.2,3.3,1.8,1.8],airpusher:[-4.3,5.1,1.7,2],nautilus:[-3.3,4.2,1.2,1.3],'gon-kirin':[-8.6,8.6,2,2.4],'titanics-end':[-10.2,10.2,2.4,2.5]},BODY=new Map();
// a car as a row of circles. o: where they are along its length, r: their size for other cars, me: for you driving it, it: for you driving into it, box: for people, bikes and the dinosaur: middle, half the length, half the width
export const body=c=>{let b=BODY.get(c);if(!b){const q=HULL[c.id];if(!q)b={o:[0],r:c.hit,me:c.hit,it:c.hit*.72,box:c.box};
  else{const r=q[3]+.15,a=q[0]+r*.75,l=Math.max(0,q[1]-r*.75-a),n=Math.ceil(l/(r*1.2));b={o:Array.from({length:n+1},(_,i)=>n?a+l*i/n:(q[0]+q[1])/2),r,me:r,it:r,box:[(q[0]+q[1])/2,(q[1]-q[0])/2,q[2]]}}BODY.set(c,b)}return b};
// the room between two cars {x,z,h}, less than 0 when they touch
export const room=(c,p,C,q)=>{const a=body(c),b=body(C);let m=1e9;for(const u of a.o)for(const v of b.o)m=Math.min(m,Math.hypot(p.x+Math.cos(p.h)*u-q.x-Math.cos(q.h)*v,p.z-Math.sin(p.h)*u-q.z+Math.sin(q.h)*v));return m-a.r-b.r};
// what stands in the way of a car: world.solid, and for tall ones also what hangs over the ground, such as wings (world.roof: x, z, radius, free height)
const AR=new Map();export const around=(w,c)=>{const f=w.roof;if(!f||!f.length)return w.solid;const t=c.tall||4,k=w.solid.length+'/'+f.length;let a=AR.get(c);if(!a||a.k!=k)AR.set(c,a={k,l:w.solid.concat(f.filter(q=>q[3]<t))});return a.l};
const RF=new Map(),about=(w,c,x,z)=>{const l=nearby(w.solid,x,z,32),f=w.roof;if(!f||!f.length)return l;const t=c.tall||4;let a=RF.get(t);if(!a||a.n!=f.length)RF.set(t,a={n:f.length,l:f.filter(q=>q[3]<t)});return a.l.length?l.concat(a.l):l};
const spots=(c,x,z,h)=>body(c).o.map(o=>[x+Math.cos(h)*o,z-Math.sin(h)*o]);
export const traffic={on:false,cars:[],A:{},duo:null,hunt:0,
 start(){if(!this.on){this.on=true;this.A={};this.t0=0}},stop(){this.on=false;this.A={};this.cars=[]},
 // forget where a car was going, after it was put somewhere else
 drop(i){delete this.A[i]},
 free(x,z,m,solid){return!solid.some(s=>Math.hypot(s[0]-x,s[1]-z)<s[2]+m)},
 // nothing solid between two places
 clear(x,z,X,Z,m,solid){const dx=X-x,dz=Z-z,L=dx*dx+dz*dz||1;return!solid.some(s=>{const t=cl(((s[0]-x)*dx+(s[1]-z)*dz)/L,0,1);return t>0&&Math.hypot(x+dx*t-s[0],z+dz*t-s[1])<s[2]+m})},
 // where to next. Deep playa is reached through the gap beside the Temple, never across the city
 plan(a,r,w,home){const deep=Math.hypot(r.x,r.z)>CITY_R,gate=()=>({x:R(35,90)*(r.x<0?-1:1),z:45-CITY_R,via:1});if(deep&&!a.out){a.out=1}a.q=[];if(deep)a.q.push(gate());
  for(let n=0;n<12;n++){const k=!home&&Math.random()<(deep?.5:.25)*WILD?.9:Math.random();let g;if(k<.22){const c=R(0,12),p=at(c,R(34,60));g=p}else if(k<.50){const l=w.places.filter(p=>p.k=='art'&&Math.hypot(p.x,p.z)<CITY_R),p=l[Math.floor(Math.random()*l.length)];if(!p)continue;const t=R(0,6.28),d=(p.r||6)+R(8,14);g={x:p.x+Math.cos(t)*d,z:p.z+Math.sin(t)*d}}
   else if(k<.62)g={x:R(22,45)*(Math.random()<.5?-1:1),z:-CITY_R+R(20,50)};else if(k<.84)g=at(R(2.4,9.6),R(CITY_R-55,CITY_R-34));else{if(home)continue;const l=w.places.filter(p=>p.k=='art'&&Math.hypot(p.x,p.z)>CITY_R+30&&(!deep||Math.hypot(p.x-r.x,p.z-r.z)>30)),p=l[Math.floor(Math.random()*l.length)];if(deep){if(!p)continue;a.q=[]}else a.q.push(gate());if(p&&Math.random()<.8){const t=R(0,6.28),d=(p.r||6)+R(9,16);g={x:p.x+Math.cos(t)*d,z:p.z+Math.sin(t)*d}}else g=at((R(11.1,12.9)+12)%12,R(520,760)*PS)}
   if(this.free(g.x,g.z,r.c.hit+5,around(w,r.c))){a.q.push({x:g.x,z:g.z});break}a.q=a.q.filter(q=>q.via&&deep).slice(0,1)}
  a.best=1e9;a.stuck=0},
 // the nearest open place in a straight line, to get out of a tight spot
 out(a,r,w){let b=1e9,g=null;for(let i=0;i<48;i++){const t=i*.1309,x0=Math.cos(t),z0=Math.sin(t);for(const e of[16,26])for(const m of[.8,.1]){const x=r.x+x0*e,z=r.z+z0*e,u=e+(m<.5?40:0)+4*Math.abs(wrap(Math.atan2(-z0,x0)-r.h));if(u<b&&this.free(x,z,r.c.hit+2,around(w,r.c))&&this.clear(r.x,r.z,x,z,r.c.hit*(m<.5?.8:1)+m,around(w,r.c))){b=u;g={x,z,via:1}}}}if(g){a.q.unshift(g);a.rev=9}},
 // c: {rigs, me (your car), skip (a car driven by the chase), S, world, settle, calm, trail}
 tick(dt,c){const{rigs,me,S,world:w,world:world_}=c,cars=[];if(!this.on){this.cars=cars;return}this.t0+=dt;let n=0;
  const du=c.duo,P=du&&rigs[du[0]],H=du&&rigs[du[1]],duo=P&&H&&P!=me&&H!=me&&!c.away?.(du[0])&&!c.away?.(du[1])&&!c.busy(P)&&!c.busy(H)&&!c.inRow(P,du[0])&&!c.inRow(H,du[1]),gap=duo?Math.hypot(P.x-H.x,P.z-H.z):0;this.hunt=duo&&gap<70?1:0;
  for(const k in rigs){const r=rigs[k],X=r.c,mus=!!SOUND[X.id];if(r==me){cars.push({i:+k,id:X.id,x:S.pos.x,z:S.pos.z,h:S.h,v:S.v,moving:Math.abs(S.v)>.5,music:mus,me:true});delete this.A[k];continue}
   {const a=c.net?.(+k,r,dt);if(a){cars.push({i:+k,id:X.id,x:r.x,z:r.z,h:r.h,v:a.v,moving:Math.abs(a.v)>.5,music:mus,me:false});continue}}
   if(k==c.skip||c.busy(r)){delete this.A[k];cars.push({i:+k,id:X.id,x:r.x,z:r.z,h:r.h,v:0,moving:k==c.skip,music:mus,me:false});continue}
   let a=this.A[k];if(!a||a.net){a=this.A[k]={v:0,tr:0,q:[],wait:c.inRow(r,k)?this.t0<5?1+n*R(2.5,5):R(0,2):R(0,6),cruise:Math.min(X.top*.8,R(3.2,5)),ph:R(0,6)};
     // out of the row first, straight ahead
     if(c.inRow(r,k)){a.q=[{x:r.x+Math.cos(r.h)*24,z:r.z-Math.sin(r.h)*24,via:1}];n++}a.best=1e9;a.stuck=0}
   let go=0,want=r.h,acc=1.1;const pac=duo&&r==P,gho=duo&&r==H,cs=Math.cos(r.h),sn=Math.sin(r.h);
   if(pac){// straight at the Ghost, or along the way round it took when something kept RetroMan from getting closer
    acc=2.4;a.wait=0;const deep=Math.hypot(r.x,r.z)>CITY_R&&r.z<-CITY_R*.8,g=a.q[0]||(deep&&Math.hypot(H.x,H.z)<CITY_R?{x:60*(r.x<0?-1:1),z:45-CITY_R}:H),dx=g.x-r.x,dz=g.z-r.z,d=Math.hypot(dx,dz),keep=14+4*Math.sin(this.t0*.31)+3*Math.sin(this.t0*.83);
    want=Math.atan2(-dz,dx);go=g==H?cl((this.A[du[1]]?.v||0)+(gap-keep)*.32,0,gap>60?7.5:6.5):5;if(a.q.length&&d<8)a.q.shift();
    a.ck=(a.ck||0)+dt;if(a.ck>7){if(gap>26&&a.lg!=null&&gap>a.lg-8){let b=1e9;a.q=[];for(let i=0;i<24;i++){const t=R(0,6.28),e=R(16,46),x=r.x+Math.cos(t)*e,z=r.z+Math.sin(t)*e,l=Math.hypot(H.x-x,H.z-z);if(l<b&&this.clear(r.x,r.z,x,z,X.hit+.6,around(w,r.c))&&this.free(x,z,X.hit+3,around(w,r.c))&&(l<gap||i>11)){b=l;a.q=[{x,z}]}}a.lg=null}else a.lg=gap;a.ck=0}}
   else if(gho&&a.wait>0&&gap<45){a.wait=0;if(!a.q.length)this.plan(a,r,w,1)}
   else if(a.wait>0){a.wait-=dt;if(a.wait<=0&&!a.q.length)this.plan(a,r,w,gho)}
   else{const g=a.q[0];if(!g){this.plan(a,r,w,gho)}else{const dx=g.x-r.x,dz=g.z-r.z,d=Math.hypot(dx,dz),near=(g.via==2?3:g.via?10:7)+X.wb;want=Math.atan2(-dz,dx);go=a.cruise;if(gho){acc=2.4;go=gap<45?4.6+cl((17-gap)*.3,0,1.9):3}else if(a.q.length==1&&!g.via)go=Math.min(go,1.2+(d-near)*.35);
     if(d<near){a.q.shift();a.best=1e9;a.stuck=0;if(!a.q.length&&!g.via)a.wait=mus?R(40,90):R(12,30);if(gho)a.wait=gap<45?0:6}
     // no closer for a while: go somewhere else
     if(d<a.best-1){a.best=d;a.stuck=0}else if((a.stuck+=dt)>14){const wedged=a.px!=null&&Math.hypot(a.px-r.x,a.pz-r.z)<4;a.px=r.x;a.pz=r.z;a.q=[];this.plan(a,r,w,gho);if(wedged)this.out(a,r,w)}}}
   {const q=inside(r.x,r.z);if(q&&!(a.city&&a.q[0]&&a.q[0].via==2)){a.city=1;a.q=wayOut(r.x,r.z);a.wait=a.wait>0?Math.min(a.wait,8):0;a.rev=0;a.best=1e9;a.stuck=0}else if(!q&&a.city&&Math.hypot(r.x,r.z)<CITY_R-12)a.city=0;if(a.city){go=Math.min(go,2.2);a.rev=0}}
   if(a.rev>0){a.rev-=dt;const e=a.q[0];go=-1.6;want=e?Math.atan2(r.z-e.z,e.x-r.x):r.h;if(!e||Math.abs(wrap(want-r.h))<.35)a.rev=0}
   if(!(a.wait>0)&&!(a.rev>0)){
    // turn away from what is ahead, whichever way is shorter
    let near=1e9;const dodge=(x,z,m,far)=>{const ox=x-r.x,oz=z-r.z,l=Math.hypot(ox,oz);if(l>m+far)return 0;const u=ox*cs-oz*sn,s=ox*sn+oz*cs;if(u>0&&Math.abs(s)<m+.8&&l<near){near=l;want=r.h+(s>0?1:-1)*1.1;return l-m}return u>0&&Math.abs(s)<m+.8?l-m:0};
    for(const[x,z,q]of about(w,r.c,r.x,r.z))dodge(x,z,q+X.hit,9);if(w.near)for(const b of w.near(r.x,r.z))dodge(b.x,b.z,.6+X.hit,5);
    for(const j in rigs){const o=rigs[j];if(o==r||duo&&(pac&&o==H||gho&&o==P)&&gap>9)continue;if(Math.hypot((o==me?S.pos.x:o.x)-r.x,(o==me?S.pos.z:o.z)-r.z)>30)continue;const m=body(o.c).r+X.hit;let l=0;for(const[x,z]of spots(o.c,o==me?S.pos.x:o.x,o==me?S.pos.z:o.z,o==me?S.h:o.h)){const q=dodge(x,z,m,9);if(q&&(!l||q<l))l=q}
     // give way to you, and to the car with the lower number
     if(l&&l<6&&(o==me||+j<+k)&&(a.held||0)<5&&(o==me||!(a.off>0))){go=0;a.hold=1}}
    a.held=a.hold?(a.held||0)+dt:Math.max(0,(a.held||0)-dt*.5);a.hold=0}
   a.v+=cl(go-a.v,-3.5*dt,acc*dt);if(a.v<.02&&go==0)a.v=0;
   const tr=cl(wrap(want-r.h)*1.6,-1,1)*Math.abs(a.v)/X.wb*.55;a.tr+=(tr-a.tr)*Math.min(1,dt*3);r.h=wrap(r.h+a.tr*dt);r.x+=Math.cos(r.h)*a.v*dt;r.z-=Math.sin(r.h)*a.v*dt;
   const A=body(X),far=b=>b.r+Math.max(Math.abs(b.o[0]),Math.abs(b.o[b.o.length-1])),push=(x,z,m,o)=>{const ox=x-r.x-Math.cos(r.h)*o,oz=z-r.z+Math.sin(r.h)*o,l=Math.hypot(ox,oz);if(l<m&&l>.01){r.x-=ox/l*(m-l);r.z-=oz/l*(m-l);return 1}},away=(c,x,z,h)=>{const B=body(c);if(Math.hypot(x-r.x,z-r.z)<far(A)+far(B)){let t=0;for(const o of A.o)for(const[u,w]of spots(c,x,z,h))if(push(u,w,A.r+B.r,o))t=1;if(t)rub=[x,z]}};let rub=0;
   if(a.v||!(a.wait>0)){for(const[x,z,q]of about(w,r.c,r.x,r.z))if(Math.abs(x-r.x)<q+20&&Math.abs(z-r.z)<q+20)for(const o of A.o)push(x,z,q+A.r,o);away(me.c,S.pos.x,S.pos.z,S.h);for(const j in rigs){const o=rigs[j];if(o!=r&&o!=me&&this.t0>12)away(o.c,o.x,o.z,o.h)}}
   if(rub&&a.v)for(const[x,z,q]of about(w,r.c,r.x,r.z))if(Math.abs(x-r.x)<q+20&&Math.abs(z-r.z)<q+20)for(const o of A.o)push(x,z,q+A.r,o);
   a.off=Math.max(0,(a.off||0)-dt);if(a.wait>0&&this.t0>12)for(const j in rigs){const o=rigs[j];if(o!=r&&o!=me&&+j<+k&&Math.hypot(o.x-r.x,o.z-r.z)<30&&room(X,r,o.c,o)<-.1){rub=[o.x,o.z];break}}
   if(!rub)a.rub=Math.max(0,(a.rub||0)-dt*.3);else if((a.rub=(a.rub||0)+dt)>1.5&&!(a.rev>0)&&!pac&&!gho){const ox=r.x-rub[0],oz=r.z-rub[1],l=Math.hypot(ox,oz)||1;a.rub=0;a.wait=0;if(a.off>0)for(const j in rigs){const o=rigs[j],u=this.A[j];if(o!=me&&u&&u.wait>0&&o.x==rub[0]&&o.z==rub[1]){u.wait=0;u.q=[]}}let b=-1e9,g=null;const w0=Math.atan2(oz,ox);for(let i=-4;i<=4;i++){const w=w0+i*.35,x=r.x+Math.cos(w)*22,z=r.z+Math.sin(w)*22;let u=-Math.abs(i)*(a.off>0?0:1)+(this.clear(r.x,r.z,x,z,A.r+.3,around(world_,X))?6:0)-Math.abs(wrap(Math.atan2(r.z-z,x-r.x)-r.h))*(a.off>0?2:.6);if(a.off>0&&a.og===i)u-=8;for(const j in rigs){const o=rigs[j];if(o==r)continue;const p=o==me?S.pos:o;if(Math.hypot(p.x-x,p.z-z)<A.r+body(o.c).r+6)u-=4}if(u>b){b=u;g={x,z,via:1};a.og=i}}a.off=8;a.q.unshift(g);a.q.length=Math.min(a.q.length,3);a.rev=6;a.best=1e9;a.stuck=0}
   // the same limits as yours: the Esplanade, and the open end past the Temple
   {const l=Math.hypot(r.x,r.z);let ck=Math.atan2(r.x,-r.z)/Math.PI*6;if(ck<0)ck+=12;const lim=ck>1.9&&ck<10.1?CITY_R-8-X.hit:900*PS;if(l>lim&&!a.city){r.x*=lim/l;r.z*=lim/l}}
   {const h=a.v*.0030,t=this.t0+a.ph,ac=dt>0?cl((a.v-(a.pv??a.v))/dt,-4,3):0;a.pv=a.v;a.dp=(a.dp||0)+(ac-(a.dp||0))*Math.min(1,dt*3.5);const on=c.calm?0:1;a.rx=on*(h*Math.sin(t*5.3)-a.tr*.05*Math.min(1,a.v/4));a.rz=on*(h*Math.sin(t*6.7+1)+a.dp*.0085)}
   if(r.root.visible){c.settle(r);if(a.v>0||Math.abs(a.dp)>.02){if(!c.calm){r.body.rotation.x=a.rx;r.body.rotation.z=a.rz;r.root.updateMatrixWorld(true)}}if(a.v>0){
     for(const n in r.wheels){const q=r.wheels[n];q.rotation.z-=a.v*dt/q.userData.y;if(n[0]=='F')q.rotation.y=cl(a.tr*X.wb/Math.max(a.v,1),-.5,.5)}c.trail(r,a,k)}}
   else{r.root.position.set(r.x,0,r.z);r.root.rotation.y=r.h}
   cars.push({i:+k,id:X.id,x:r.x,z:r.z,h:r.h,v:a.v,moving:a.v>.5,music:mus,me:false})}
  this.cars=cars}};
