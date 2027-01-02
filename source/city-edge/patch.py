# before or after patch-size.py and portos, either way. Stops with nothing written in the file whose line has changed
import sys
d=sys.argv[1]
def sub(f,L):
    s=open(d+'/'+f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(d+'/'+f,'w').write(s)
sub('app.js',[
("import {Camps,taken,bikes as campBikes} from './camps.js';","import {Camps,taken as campTaken,bikes as campBikes} from './camps.js';\nimport {Edge,ON as EDGE,taken as edgeTaken,slow,steer as edgeSteer,keep as edgeKeep,lens as edgeLens,near as edgeNear,reach as edgeReach,stray as edgeStray,spots as edgeSpots} from './edge.js';let rim=null;const taken=p=>campTaken(p)||edgeTaken(p);"),
("scene.add(world.group);root_.world(world);","rim=window.__app.edge=new Edge(world,low);scene.add(world.group);root_.world(world);"),
("F=[()=>art0=art.load(foc,link.home),loadFar,","F=[()=>art0=art.load(foc,link.home),loadFar,()=>rim.load(R,scene,views,parse),"),
("S.st+=clamp(st*mx-S.st,-dt*1.9,dt*1.9);","else if(state.mode=='drive')st=edgeSteer(S.pos,C,S.h,f,g,st);S.st+=clamp(st*mx-S.st,-dt*1.9,dt*1.9);"),
("s=wx*-nf.z+wz*nf.x;S.vx=","s=wx*-nf.z+wz*nf.x;{const q=slow(S.pos,C,f,s,nf,dt);f=q.f;s=q.s}S.vx="),
(" const rr=Math.hypot(S.pos.x,S.pos.z);let ck="," if(EDGE)edgeKeep(S.pos,C);else{const rr=Math.hypot(S.pos.x,S.pos.z);let ck="),
("if(vn>0){S.vx-=nx*vn*1.1;S.vz-=nz*vn*1.1}}}\n","if(vn>0){S.vx-=nx*vn*1.1;S.vz-=nz*vn*1.1}}}}\n"),
# the two bicycles steer and brake in velo.js
("velo.ride(dt,g,st);return}","else if(state.mode=='drive')st=edgeSteer(S.pos,C,S.h,S.v,g,st);velo.ride(dt,g,st);return}"),
("const velo=makeVelo({S,","const velo=makeVelo({slow:(f,s,n,dt)=>slow(S.pos,C,f,s,n,dt),S,"),
("const den=world.den?world.den(S.pos,C):0,want","const den=Math.max(edgeNear(S.pos.x,S.pos.z),world.den?world.den(S.pos,C):0),want"),
("&&state.view!=3)world.swing(P.p,S.pos,C,dt)}","&&state.view!=3)world.swing(P.p,S.pos,C,dt)}\n  if(!tour.on&&state.view!=3)edgeLens(P.p);"),
("return c>1.9&&c<10.1?CITY_R-9:880","return EDGE&&c>1.9&&c<10.1?edgeReach(x,z):c>1.9&&c<10.1?CITY_R-9:880"),
("solid:world.solid,parked:world.bikes,limit:lim,","solid:world.solid,parked:world.bikes,limit:lim,stray:EDGE?edgeStray:null,"),
("}return s.big}","}if(!s.big.e){s.big=s.big.concat(edgeSpots);s.big.e=1}return s.big}"),
("camps.update(cam.position);","camps.update(cam.position);rim.update(cam.position,foc);"),
])
import re
LIM=re.search(r'CITY_R-8-[^;]{5,24}:900(\*PS)?;if\(l>lim\)\{',open(d+'/traffic.js').read()).group(0)
sub('traffic.js',[
("import {nearby} from './solids.js';","import {nearby} from './solids.js';\nimport {inside,wayOut} from './edge.js';"),
# left between the camps: out through the nearest street, slowly
("   if(a.rev>0){a.rev-=dt;const e=a.q[0];","   {const q=inside(r.x,r.z);if(q&&!(a.city&&a.q[0]&&a.q[0].via==2)){a.city=1;a.q=wayOut(r.x,r.z);a.wait=a.wait>0?Math.min(a.wait,8):0;a.rev=0;a.best=1e9;a.stuck=0}else if(!q&&a.city&&Math.hypot(r.x,r.z)<CITY_R-12)a.city=0;if(a.city){go=Math.min(go,2.2);a.rev=0}}\n   if(a.rev>0){a.rev-=dt;const e=a.q[0];"),
("near=(g.via?10:7)+X.wb","near=(g.via==2?3:g.via?10:7)+X.wb"),
(LIM,LIM.replace("if(l>lim){","if(l>lim&&!a.city){")),
])
sub('night.js',[("if(r>lm){a.x*=lm/r;a.z*=lm/r;if(!a.lead)","const st_=this.o.stray;if(st_?st_(a):r>lm){if(!st_){a.x*=lm/r;a.z*=lm/r}if(!a.lead)")])
sub('velo.js',[("s=wx*-nz+wz*nx;S.vx=","s=wx*-nz+wz*nx;{const q=E.slow(f,s,{x:nx,z:nz},dt);f=q.f;s=q.s}S.vx=")])
