#!/usr/bin/env python3
# python3 devil_hook.py <site folder> : in the art tour the dust devil keeps 55 m away from the camera, so the car never films from inside it.
# Run once, on a copy first. Checks every edit before it writes anything. Changes fx.js and app.js.
import sys,os
site=sys.argv[1];E=[]
def ed(f,a,b,n=1):E.append((f,a,b,n))
ed('fx.js',"""const U=this.u={uSt:{value:0},""","""const U=this.u={uKeep:{value:0},uSt:{value:0},""")
ed('fx.js',"""uniform vec3 uWind;uniform float uTime,uSt;void main(){vU=uv;vI=ia;vec3 b;vec2 S;float L=760.;""","""uniform vec3 uWind;uniform float uTime,uSt,uKeep;void main(){vU=uv;vI=ia;vec3 b;vec2 S;float L=760.;""")
ed('fx.js',"""vec2 c=vec2(-170.+90.*sin(uTime*.021),-150.+110.*cos(uTime*.017));""","""vec2 c=vec2(-170.+90.*sin(uTime*.021),-150.+110.*cos(uTime*.017));{vec2 e=c-cameraPosition.xz;float l=length(e);if(l<uKeep)c=cameraPosition.xz+e/max(l,.01)*uKeep;}""")
ed('app.js',"""wheelDust(dt);othersDust(dt);""","""wheelDust(dt);othersDust(dt);if(drift){const u=drift.u.uKeep;u.value+=((tour.on?55:0)-u.value)*Math.min(1,dt*.5)}""")
T={}
for f,a,b,n in E:
    s=T.get(f) or open(os.path.join(site,f)).read()
    if s.count(a)!=n: sys.exit('stop: %s expects %d of: %s (found %d)'%(f,n,a[:70],s.count(a)))
    T[f]=s.replace(a,b)
for f,s in T.items(): open(os.path.join(site,f),'w').write(s)
print('ok',list(T))
