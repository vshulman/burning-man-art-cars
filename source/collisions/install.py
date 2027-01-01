# collisions/install.py <site>: every car takes up its real length and width, for you, other cars, people, bikes and Doloresaurus.
# For versions where the 747 is not a car (live-next/21 or later, try-out). Once per copy, before or after patch-size.py. Changes traffic.js, app.js, doloresaurus.js, night.js; no new files
import sys; S=sys.argv[1].rstrip('/')+'/'; W={}
def R(f,*ab):
    s=W.get(f) or open(S+f,encoding='utf8').read()
    for a,b in ab: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    W[f]=s
R('traffic.js',
 ("export const traffic={on:false,","""// the real outline of each car, measured from its model: back end, front end, half the width at a person's height, half the width up to 5 m. A new car without a line here counts as one circle (`hit`)
const HULL={'la-contessa':[-6.2,6.7,2.3,2.7],'neverwas-haul':[-4.3,4.3,1.9,2],abraxas:[-7.5,8.5,2.2,2.7],'golden-mean':[-2.3,2.3,1,1],'robot-heart':[-8.1,6.2,1.7,1.8],'el-pulpo-mecanico':[-3.3,5.1,1.3,2.5],'mayan-warrior':[-7.3,7.3,1.6,1.9],'mister-fusion':[-4.2,4.2,1.3,1.4],'walking-pod':[-2.2,2.2,1.5,1.5],baaahs:[-7,6,2.7,2.8],ghost:[-2.2,2.2,1,1],'valyrian-steel':[-4.3,4.3,1.35,1.4],axolotl:[-8.2,7,2.1,2.8],'burnstream-lighthouse':[-3.3,3.3,1.4,1.5],'sepia-lux':[-5.3,5.3,2.3,2.3],'el-pulpo-magnifico':[-5.3,6.1,1.5,2.7],'lucy-escargo':[-8.1,4.3,1.8,2.3],'mayan-warrior-galaxyer':[-11.3,12.3,2.4,3],retroman:[-2.2,2.2,.9,.95],'dont-panic':[-4.3,4.3,1.4,1.6],'the-bull':[-2.4,4.3,1.1,1.5],walter:[-6,5.2,1.3,1.5],'rhino-redemption':[-3.3,5.1,1.3,1.5],'maria-del-camino':[-4.2,2.2,1.1,1.1],'heavy-meta':[-6.2,3.3,1.8,1.8],airpusher:[-4.3,5.1,1.7,2],nautilus:[-3.3,4.2,1.2,1.3],'gon-kirin':[-8.6,8.6,2,2.4],'titanics-end':[-10.2,10.2,2.4,2.5]},BODY=new Map();
// a car as a row of circles. o: where they are along its length, r: their size for other cars, me: for you driving it, it: for you driving into it, box: for people, bikes and the dinosaur: middle, half the length, half the width
export const body=c=>{let b=BODY.get(c);if(!b){const q=HULL[c.id];if(!q)b={o:[0],r:c.hit,me:c.hit,it:c.hit*.72,box:c.box};
  else{const r=q[3]+.15,a=q[0]+r*.75,l=Math.max(0,q[1]-r*.75-a),n=Math.ceil(l/(r*1.2));b={o:Array.from({length:n+1},(_,i)=>n?a+l*i/n:(q[0]+q[1])/2),r,me:r,it:r,box:[(q[0]+q[1])/2,(q[1]-q[0])/2,q[2]]}}BODY.set(c,b)}return b};
// the room between two cars {x,z,h}, less than 0 when they touch
export const room=(c,p,C,q)=>{const a=body(c),b=body(C);let m=1e9;for(const u of a.o)for(const v of b.o)m=Math.min(m,Math.hypot(p.x+Math.cos(p.h)*u-q.x-Math.cos(q.h)*v,p.z-Math.sin(p.h)*u-q.z+Math.sin(q.h)*v));return m-a.r-b.r};
// what stands in the way of a car: world.solid, and for tall ones also what hangs over the ground, such as wings (world.roof: x, z, radius, free height)
const AR=new Map();export const around=(w,c)=>{const f=w.roof;if(!f||!f.length)return w.solid;const t=c.tall||4,k=w.solid.length+'/'+f.length;let a=AR.get(c);if(!a||a.k!=k)AR.set(c,a={k,l:w.solid.concat(f.filter(q=>q[3]<t))});return a.l};
const spots=(c,x,z,h)=>body(c).o.map(o=>[x+Math.cos(h)*o,z-Math.sin(h)*o]);
export const traffic={on:false,"""),
 # turning away from every part of another car
 ("const m=o.c.hit+X.hit,x=o==me?S.pos.x:o.x,z=o==me?S.pos.z:o.z,l=dodge(x,z,m,9);","if(Math.hypot((o==me?S.pos.x:o.x)-r.x,(o==me?S.pos.z:o.z)-r.z)>30)continue;const m=body(o.c).r+X.hit;let l=0;for(const[x,z]of spots(o.c,o==me?S.pos.x:o.x,o==me?S.pos.z:o.z,o==me?S.h:o.h)){const q=dodge(x,z,m,9);if(q&&(!l||q<l))l=q}"),
 ("const push=(x,z,m)=>{const ox=x-r.x,oz=z-r.z,l=Math.hypot(ox,oz);if(l<m&&l>.01){r.x=x-ox/l*m;r.z=z-oz/l*m}};","const A=body(X),far=b=>b.r+Math.max(Math.abs(b.o[0]),Math.abs(b.o[b.o.length-1])),push=(x,z,m,o)=>{const ox=x-r.x-Math.cos(r.h)*o,oz=z-r.z+Math.sin(r.h)*o,l=Math.hypot(ox,oz);if(l<m&&l>.01){r.x-=ox/l*(m-l);r.z-=oz/l*(m-l);return 1}},away=(c,x,z,h)=>{const B=body(c);if(Math.hypot(x-r.x,z-r.z)<far(A)+far(B)){let t=0;for(const o of A.o)for(const[u,w]of spots(c,x,z,h))if(push(u,w,A.r+B.r,o))t=1;if(t)rub=[x,z]}};let rub=0;"),
 ("if(Math.abs(x-r.x)<20&&Math.abs(z-r.z)<20)push(x,z,q+X.hit);push(S.pos.x,S.pos.z,X.hit+me.c.hit);","if(Math.abs(x-r.x)<q+20&&Math.abs(z-r.z)<q+20)for(const o of A.o)push(x,z,q+A.r,o);away(me.c,S.pos.x,S.pos.z,S.h);"),
 # also while held up in a jam, not only while rolling
 ("if(a.v){for(const[x,z,q]of w.solid)","if(a.v||!(a.wait>0)){for(const[x,z,q]of w.solid)"),
 ("push(o.x,o.z,(X.hit+o.c.hit)*.88)","away(o.c,o.x,o.z,o.h)"),
 # touching another car for a while: back off, away from it
 ("   // the same limits as yours:","   if(!rub)a.rub=Math.max(0,(a.rub||0)-dt);else if((a.rub=(a.rub||0)+dt)>2&&!(a.rev>0)&&!pac&&!gho){const ox=r.x-rub[0],oz=r.z-rub[1],l=Math.hypot(ox,oz)||1;a.rub=0;a.q.unshift({x:r.x+ox/l*26,z:r.z+oz/l*26,via:1});a.q.length=Math.min(a.q.length,3);a.rev=6;a.best=1e9;a.stuck=0}\n   // the same limits as yours:"))
R('app.js',
 ("import {traffic,SOUND} from './traffic.js';","import {traffic,SOUND,body,room,around} from './traffic.js';"),
 ("for(const[x,z,r]of solids()){const dx=S.pos.x-x,dz=S.pos.z-z,q=Math.hypot(dx,dz),m=r+C.hit;if(q<m&&q>.001){const nx=dx/q,nz=dz/q;S.pos.x=x+nx*m;S.pos.z=z+nz*m;","const me_=body(C);for(const[x,z,r]of solids())if(Math.abs(x-S.pos.x)<r+30&&Math.abs(z-S.pos.z)<r+30)for(const o of me_.o){const ox=Math.cos(S.h)*o,oz=-Math.sin(S.h)*o,dx=S.pos.x+ox-x,dz=S.pos.z+oz-z,q=Math.hypot(dx,dz),m=r+me_.me;if(q<m&&q>.001){const nx=dx/q,nz=dz/q;S.pos.x=x+nx*m-ox;S.pos.z=z+nz*m-oz;"),
 ("const c=r.c,l=Math.max(0,c.w*.42-c.hit*.55);for(const q of l>1?[-l,0,l]:[0])o.push([r.x+Math.cos(r.h)*q,r.z-Math.sin(r.h)*q,c.hit*.72])","const b=body(r.c);for(const q of b.o)o.push([r.x+Math.cos(r.h)*q,r.z-Math.sin(r.h)*q,b.it])"),
 ("h:r.root.rotation.y,box:r.c.box,song:","h:r.root.rotation.y,box:body(r.c).box,song:"),
 ("v:e.drive?S.v:0,box:C.box,","v:e.drive?S.v:0,box:body(C).box,"),
 ("if(r.c.box)L.push([k,{x:me?S.pos.x:r.x,z:me?S.pos.z:r.z,h:me?S.h:r.h,box:r.c.box}])","if(r.c.box)L.push([k,{x:me?S.pos.x:r.x,z:me?S.pos.z:r.z,h:me?S.h:r.h,box:body(r.c).box}])"),
 ("if(Math.hypot(q.x-S.pos.x,q.z-S.pos.z)<c.hit+C.hit&&!row)return;","if(!row&&Math.hypot(q.x-S.pos.x,q.z-S.pos.z)<c.hit+C.hit&&room(c,q,C,{x:S.pos.x,z:S.pos.z,h:S.h})<-.5)return;"),
 ("if(l<m+7&&ox*Math.cos(b.h)-oz*Math.sin(b.h)>0)want=b.h+(ox*Math.sin(b.h)+oz*Math.cos(b.h)>0?1:-1)*1.2;if(l<m&&l>.01){b.x=r.x-ox/l*m;b.z=r.z-oz/l*m}}","if(l<m+7&&ox*Math.cos(b.h)-oz*Math.sin(b.h)>0)want=b.h+(ox*Math.sin(b.h)+oz*Math.cos(b.h)>0?1:-1)*1.2;if(l<30)apart(b,r.c,r.x,r.z,r.h)}"),
 ("const nd=Math.hypot(S.pos.x-b.x,S.pos.z-b.z),mn=C.hit+X.hit*.8;if(nd<mn&&nd>.01){b.x=S.pos.x+(b.x-S.pos.x)/nd*mn;b.z=S.pos.z+(b.z-S.pos.z)/nd*mn}","apart(b,C,S.pos.x,S.pos.z,S.h);"),
 ("const solids=()=>{const o=world.solid.slice(),","const solids=()=>{const o=around(world,C).slice(),"),
 ("const solids=()=>","// moves car b out of car c\nfunction apart(b,c,x,z,h){const A=body(b.c),B=body(c);for(const u of A.o)for(const v of B.o){const ox=b.x+Math.cos(b.h)*u-x-Math.cos(h)*v,oz=b.z-Math.sin(b.h)*u-z+Math.sin(h)*v,l=Math.hypot(ox,oz),m=A.r+B.r;if(l<m&&l>.01){b.x+=ox/l*(m-l);b.z+=oz/l*(m-l)}}}\nconst solids=()=>"))
# Doloresaurus is 4.6 m long: nose, middle and tail all stay out of things, and it turns away with whichever end touches
R('doloresaurus.js',
 ("  for(const[x,z,r]of e.solid){const l=hypot(p.x-x,p.z-z),m=r+.9;if(l<m&&l>.01){p.x=x+(p.x-x)/l*m;p.z=z+(p.z-z)/l*m}}\n","""  // its whole length keeps out of things: out(x,z) gives how deep a point is in something and which way is out
  const keep=out=>{for(const o of SPINE){const c=cos(this.h),s=-sin(this.h),q=out(p.x+c*o,p.z+s*o);if(!q)continue;const k=q[0]*min(1,dt*9);p.x+=q[1]*k;p.z+=q[2]*k;if(o)this.h=wrap(this.h-cl((c*q[2]-s*q[1])*Math.sign(o)*k*.3,-.9*dt,.9*dt))}};
  for(const[x,z,r]of e.solid)if(abs(p.x-x)<r+4&&abs(p.z-z)<r+4)keep((X,Z)=>{const l=hypot(X-x,Z-z),m=r+.5;return l<m&&l>.01?[m-l,(X-x)/l,(Z-z)/l]:null});
"""),
 ("  for(const q of e.cars){const c=cos(q.h),s=-sin(q.h),b=q.box||[0,q.hit,q.hit*.6],ox=p.x-q.x,oz=p.z-q.z,u=ox*c+oz*s-b[0],w=-ox*s+oz*c,mu=b[1]+.9,mw=b[2]+.8;if(abs(u)<mu&&abs(w)<mw){if(mw-abs(w)<mu-abs(u)){const g=(w>=0?mw-abs(w):abs(w)-mw)*min(1,dt*9);p.x-=s*g;p.z+=c*g}else{const g=(u>=0?mu-abs(u):abs(u)-mu)*min(1,dt*9);p.x+=c*g;p.z+=s*g}}}",
  "  for(const q of e.cars){const c=cos(q.h),s=-sin(q.h),b=q.box||[0,q.hit,q.hit*.6];if(hypot(p.x-q.x,p.z-q.z)>b[1]+abs(b[0])+b[2]+4)continue;keep((X,Z)=>{const ox=X-q.x,oz=Z-q.z,u=ox*c+oz*s-b[0],w=-ox*s+oz*c,a=b[1]+.5-abs(u),d=b[2]+.5-abs(w);if(a<=0||d<=0)return null;const g=(d<a?w:u)>=0?1:-1;return d<a?[d,-s*g,c*g]:[a,c*g,s*g]})}"),
 ("for(const q of e.cars)dodge(q.x,q.z,q.hit)}","for(const q of e.cars){const b=q.box||[0,0,q.hit],n=Math.ceil(max(0,b[1]-b[2])/b[2]);for(let i=-n;i<=n;i++){const o=b[0]+(n?i/n*(b[1]-b[2]):0);dodge(q.x+cos(q.h)*o,q.z-sin(q.h)*o,b[2]+.4)}}}"),
 ("export class Doloresaurus{","const SPINE=[-2.2,-1.1,0,1,1.9];\n// how far a place is from the outside of a car\nconst off=(p,q)=>{const c=cos(q.h),s=-sin(q.h),b=q.box||[0,q.hit,q.hit*.6],x=p.x-q.x,z=p.z-q.z;return hypot(max(0,abs(x*c+z*s-b[0])-b[1]),max(0,abs(-x*s+z*c)-b[2]))};\nexport class Doloresaurus{"),
 # it comes up to you, and dances by the music, measured from the car's side and not from its middle
 ("const d=dy-e.hit-2.6;if(d>.6","const d=(e.me?off(p,e.me):dy-e.hit)-3.2;if(d>.6"),
 ("const d=near-this.away,a=atan2","const d=min(near-this.away,off(p,e.song)-3.4),a=atan2"))
R('app.js',("E.cars.push(q);const l=","E.cars.push(q);if(me)E.me=q;const l="),("E.cars.length=0;let b=26;","E.cars.length=0;E.me=null;let b=26;"))
# people and bikes steer around cars; whoever still ends up inside one is moved out
R('night.js',("const[d,nx,nz]=this.gap(a.x,a.z,c),m=gy+(rd?3.5:1);","const[d,nx,nz]=this.gap(a.x,a.z,c),m=gy+(rd?3.5:1);if(d<gy*.7){const k=Math.min(gy*.7-d,dt*(2.5+(c.sp||0)));a.x+=nx*k;a.z+=nz*k}"))
W['traffic.js']=W['traffic.js'].replace('w.solid)','around(w,r.c))').replace('of w.solid)','of around(w,r.c))')
for f,s in W.items(): open(S+f,'w',encoding='utf8').write(s)
print('collisions: installed')
