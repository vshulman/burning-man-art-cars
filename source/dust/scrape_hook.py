# scrape_hook.py <site folder>: dust from every end of the car that dips into the ground. Patches app.js only
import sys
p=sys.argv[1]+'/app.js';s=open(p).read()
def rp(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
# a finer list of low points, so a nose or a bumper edge is not missed
rp("const k=Math.round(v.x)+(v.z>0?'a':'b');","const k=Math.round(v.x*4)+'|'+Math.round(v.z*1.5);")
rp("const g=rig.dig||0;if(g>.004&&rig.digAt){tmp.copy(rig.digAt).applyMatrix4(car.matrixWorld);if(!dug)kd.hit(tmp.x,tmp.z,S.vx,S.vz,clamp(g*9+Math.abs(S.vy)*.5,.12,1)*mud.dry,C.k);else if(v>1)kd.wheel(tmp.x-S.vx*dt,tmp.z-S.vz*dt,tmp.x,tmp.z,S.vx,S.vz,clamp(.25+g*6,0,1)*mud.dry,C.k,dt)}dug=g>.004?1:0}","scrape(v,dt)}")
rp("let dug=0;function wheelDust(dt){","""let dug=0;
// four corners are watched on their own, so a nose that dives under braking throws dust even while the tail is already dragging. A corner that all but touches counts too
const ZN=[0,1,2,3].map(()=>({y:9,x:0,z:0}));function scrape(v,dt){const a=Math.sin(S.pitch),b=Math.sin(S.roll),by=rig.body.position.y;if(!rig.rest){rig.rest=[9,9,9,9];for(const q of rig.low){const i=(q.x>0?0:2)+(q.z>0?0:1);rig.rest[i]=Math.min(rig.rest[i],q.y)}}
 for(const z of ZN)z.y=9;for(const q of rig.low){const y=q.y+q.x*a-q.z*b+by,z=ZN[(q.x>0?0:2)+(q.z>0?0:1)];if(y<z.y){z.y=y;z.x=q.x;z.z=q.z}}
 if(!dug||dug.r!=rig)dug={r:rig,g:[0,0,0,0]};ZN.forEach((z,i)=>{const g=Math.min(clamp(rig.rest[i]*.32,0,.07),rig.rest[i]-.01)-z.y,o=dug.g[i];dug.g[i]=g;if(g<=0||v<.8)return;tmp.set(z.x,0,z.z).applyMatrix4(car.matrixWorld);const sink=(g-Math.max(0,o))/dt;
  if(o<=0)kd.hit(tmp.x,tmp.z,S.vx,S.vz,clamp(.28+sink*.45+v*.012,0,1)*mud.dry,C.k);else kd.wheel(tmp.x-S.vx*dt,tmp.z-S.vz*dt,tmp.x,tmp.z,S.vx*1.5,S.vz*1.5,clamp(.18+g*2.4+Math.max(0,sink)*.5,0,1)*Math.min(1,v/4)*mud.dry,C.k*1.15,dt)})}
function wheelDust(dt){""")
open(p,'w').write(s)
# grains close to the lens stay small
p=sys.argv[1]+'/kickup.js';s=open(p).read()
rp("gl_PointSize=max(1.4,s);","gl_PointSize=clamp(s,1.4,max(1.4,.0045*uPx));")
open(p,'w').write(s)
