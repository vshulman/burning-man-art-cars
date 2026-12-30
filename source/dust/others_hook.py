# others_hook.py <site folder>: a modest dust trail behind the other cars that drive around. Checks everything before writing
import sys
F={n:open(sys.argv[1]+'/'+n).read() for n in('app.js','kickup.js','fx.js')}
def rp(n,a,b):
    assert F[n].count(a)==1,(n,F[n].count(a),a[:90]);F[n]=F[n].replace(a,b)
rp('app.js',"function wheelDust(dt){","""// the other cars trail a little dust too. Close to you it goes into the same ground dust as yours, which reaches about 25 m; farther out it is a few soft puffs.
// Only the nearest moving cars get it, so the cost stays the same however many are out there
const OD={},OL=[];function othersDust(dt){if(mud.dry<.02||dt<=0||state.mode=='row')return;OL.length=0;for(const q of traffic.cars){if(q.me||CARS[q.i].walk)continue;const o=OD[q.i]||(OD[q.i]={x:q.x,z:q.z,d:0,n:0,s:1}),dx=q.x-o.x,dz=q.z-o.z,m=Math.hypot(dx,dz),ox=o.x,oz=o.z;o.x=q.x;o.z=q.z;if(m<.001||m>3)continue;
  const d=Math.hypot(q.x-S.pos.x,q.z-S.pos.z);if(d<150)OL.push([d,q,o,dx,dz,m,ox,oz])}
 OL.sort((a,b)=>a[0]-b[0]);OL.length=Math.min(OL.length,low?3:6);let sim=0;for(const[d,q,o,dx,dz,m]of OL){const c=CARS[q.i],v=Math.min(m/dt,12),a=clamp((v-.8)/3.5,0,1)*mud.dry;if(a<=0)continue;const cs=Math.cos(q.h),sn=Math.sin(q.h),bx=-c.wb*.5,w=c.box[2]*.72,near=clamp((26-d)/7,0,1);
  if(near>0&&sim<2){sim++;for(const s of[1,-1]){const x=q.x+cs*bx+sn*s*w,z=q.z-sn*bx+cs*s*w;kd.wheel(x-dx,z-dz,x,z,dx/dt,dz/dt,.30*a*near,c.k,dt,1)}}
  o.d+=m;const gap=1.1+.35*c.k;if(o.d>gap){o.d=Math.min(o.d-gap,gap);if(near<1){o.s=-o.s;const x=q.x+cs*bx+sn*o.s*w,z=q.z-sn*bx+cs*o.s*w,r=Math.sqrt(c.k);dustP.emit({x,y:.22*r,z,vx:dx/dt*.25+(Math.random()-.5)*.5,vy:.32,vz:dz/dt*.25+(Math.random()-.5)*.5,s:1.0*r,g:2.0*r,l:2.6+Math.random()*1.4,o:1.1*a*(1-near)*ss(d,150,100),d:.9,f:9})}}}}
function wheelDust(dt){""")
rp('app.js',"wheelDust(dt);kd.update(","wheelDust(dt);othersDust(dt);kd.update(")
# dust of a passing car hangs like yours, without weakening the bass dust of the car you are in
rp('kickup.js'," wheel(x0,z0,x1,z1,vx,vz,amt,k,dt){"," wheel(x0,z0,x1,z1,vx,vz,amt,k,dt,other){")
rp('kickup.js',"this.live=D.life*3;this.roll=Math.max(this.roll||0,1);","this.live=D.life*3;if(other)this.pass=1;else this.roll=Math.max(this.roll||0,1);")
rp('kickup.js',"this.roll=Math.max(0,(this.roll||0)-dt*.5);u.uP.value.set(D.h,D.life*(.21+.79*Math.min(1,this.roll)),","this.roll=Math.max(0,(this.roll||0)-dt*.5);this.pass=Math.max(0,(this.pass||0)-dt*.5);u.uP.value.set(D.h,D.life*(.21+.79*Math.min(1,Math.max(this.roll,this.pass*.55))),")
# sunlit trail dust is paler than smoke: a puff marked f:9 is drawn as bright as the dust under your own car
rp('fx.js',"     // in a storm the puffs are the same air as everything around them","     if(vB.z>8.)col*=2.1;\n     // in a storm the puffs are the same air as everything around them")
for n in F:open(sys.argv[1]+'/'+n,'w').write(F[n])
