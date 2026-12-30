import sys
D=sys.argv[1]+'/app.js'; s=open(D).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("function settle(r,dx=0,dz=0){r.root.position.set(r.x+dx,0,r.z+dz);r.root.rotation.y=r.h;","function settle(r,dx=0,dz=0,dh=0){r.root.position.set(r.x+dx,0,r.z+dz);r.root.rotation.y=r.h+dh;")
r("if(!calm&&(state.mode=='row'&&Math.abs(i-rowF)<2.2||state.mode=='drive'&&pend!=i)){inl.push({r,t:0});settle(r,-Math.cos(r.h)*26,Math.sin(r.h)*26)}else settle(r);",
  "if(!calm&&(state.mode=='row'?Math.abs(i-rowF)<2.2:pend!=i&&state.sel!=i)){const q=entry(r);inl.push(q);roll1(q,0)}else settle(r);")
a=s.index("function roll(dt){chase(dt);"); b=s.index("// a phone keeps the car in use",a)
s=s[:a]+"""// a new car starts where the camera can't see it, somewhere behind its place in the row, and drives in on a curve. l: how far back, o: how far to the side
const fru=new THREE.Frustum(),ball=new THREE.Sphere(new V3(),1);function entry(r){cam.updateMatrixWorld();fru.setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse));let best=null,bc=1e9;ball.radius=Math.max(r.c.w*.6,r.c.tall||4)+1;
 for(const l of[26,40,55,75])for(const o of[0,-14,14,-28,28,-45,45,-65,65,-90,90]){const c=l+Math.abs(o)*1.05;if(c>=bc)continue;ball.center.set(r.x-Math.cos(r.h)*l+Math.sin(r.h)*o,2,r.z+Math.sin(r.h)*l+Math.cos(r.h)*o);if(!fru.intersectsSphere(ball)){bc=c;best={l,o}}}
 const{l,o}=best||{l:75,o:0};return{r,t:0,l,o,T:clamp(Math.hypot(l,o)/8,3.6,9)}}
// where a car on its way in is at time q.t, 0 to 1. Returns how far it moved
function roll1(q){const r=q.r,d=Math.pow(1-q.t,2.4),b=q.l*d,s=q.o*d*d,dx=-Math.cos(r.h)*b+Math.sin(r.h)*s,dz=Math.sin(r.h)*b+Math.cos(r.h)*s,h=Math.atan2(2*q.o*d,q.l),m=q.x==null?0:Math.hypot(dx-q.x,dz-q.z);q.x=dx;q.z=dz;q.h=h;if(r==rig){S.pos.set(r.x+dx,0,r.z+dz);S.h=r.h+h}else settle(r,dx,dz,h);return m}
function roll(dt){chase(dt);for(let i=inl.length;i--;){const q=inl[i],r=q.r;if(r==rig&&(state.mode=='drive'||state.mode=='show'&&Math.hypot(q.x,q.z)>3)){settle(r);S.pos.set(r.x,0,r.z);S.h=r.h;inl.splice(i,1);continue}q.t=Math.min(1,q.t+dt/q.T);const m=roll1(q);for(const w of r.wheelList)w.rotation.z-=m/w.userData.y;
 const v=m/Math.max(dt,.001),h=r.h+q.h;if(Math.random()<dt*Math.min(v,9)*4*mud.dry)dustP.emit({x:r.x+q.x-Math.cos(h)*r.c.wb*.5,y:.1,z:r.z+q.z+Math.sin(h)*r.c.wb*.5+(Math.random()-.5)*2,vx:(Math.random()-.5)*2,vy:.6,vz:-1,s:.5,g:3+Math.random()*2,l:2.4,o:.12,d:1});if(q.t>=1){if(r==rig){S.pos.set(r.x,0,r.z);S.h=r.h}else settle(r);inl.splice(i,1)}}}
"""+s[b:]
r("if(inl[i].r==rig){S.pos.set(rig.x,0,rig.z);inl.splice(i,1)}sound();","if(inl[i].r==rig){S.pos.set(rig.x,0,rig.z);S.h=rig.h;inl.splice(i,1)}sound();")
open(D,'w').write(s)
