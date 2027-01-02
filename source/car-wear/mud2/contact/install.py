# Run ONCE on a copy of the site folder:  python3 install.py <folder>
# Made on live-next/45-shinier-steel. Works on a copy with or without the new tire mud (mud2): it includes it. Replaces wear.js, patches app.js, mud.js, world.js.
import sys,os
H=os.path.dirname(os.path.abspath(__file__));D=sys.argv[1].rstrip('/')+'/'
t={n:open(D+n+'.js').read() for n in('app','mud','world')}
if 'uSnk' in t['app']:sys.exit('already installed')
has='wearVert' in t['app']
def put(n,x,y):
    assert t[n].count(x)==1,(n,t[n].count(x),x[:80]);t[n]=t[n].replace(x,y)
if has:put('app',"uniform float uWoof,uWw;uniform vec4 uWr;varying","uniform float uWoof,uWw,uSnk;uniform vec4 uWr;varying")
else:
    put('app',"import {wear,wearFn,wearGLSL,wearBump}","import {wear,wearFn,wearGLSL,wearBump,wearVert}")
    put('app',"uniform mat4 uCarInv;uniform float uWoof,uWw;varying","uniform mat4 uCarInv;uniform float uWoof,uWw,uSnk;uniform vec4 uWr;varying")
    put('app',"vEP=uWw>0.?position*length(modelMatrix[0].xyz):vO;","vEP=uWw>0.?position*length(modelMatrix[0].xyz):vO;'+wearVert+'")
put('app',"uWr:wear.of(rg.c),uWm:","uWr:wear.of(rg.c),uSnk:wear.wet,uWm:")
put('app',"u.uWh.value[i].set(c.wb/2,Math.abs(r.wheels.FL.position.z));","u.uWh.value[i].set(...foot(r));")
put('app',"function contacts(){","""// where the wheels of a car stand: half the wheelbase, half the track, half the width of a tire, how far the middle of the axles is from the middle of the car
function foot(r){if(r.foot)return r.foot;const w=r.wheels,f=w.FL.position,b=w.RL?.position,z=Math.abs(f.z);if(!b||!w.FL.traverse)return[r.c.wb/2,z,.16,0];let h=0;w.FL.traverse(m=>{if(m.isMesh){m.geometry.boundingBox||m.geometry.computeBoundingBox();const g=m.geometry.boundingBox;h=Math.max(h,(g.max.z-g.min.z)/2*m.getWorldScale(tmp).z)}});return r.foot=[(f.x-b.x)/2,z,clamp(h||.16,.07,.5),(f.x+b.x)/2]}
function contacts(){""")
put('app',"uniform vec4 uWr;uniform float uWm,uWw;${","uniform vec4 uWr;uniform float uWm,uWw,uSnk;${")
put('world',"new THREE.Vector2(1.2,.7)","new THREE.Vector4(1.2,.7,.16,0)")
put('world',"uniform vec2 uWh[${NC}]","uniform vec4 uWh[${NC}]")
put('world',"vec2 wq=(abs(cp)-uWh[i])*vec2(1.,1.7)","vec2 wq=(abs(cp-vec2(uWh[i].w,0.))-uWh[i].xy)*vec2(1.,1.7)")
g=open(H+'/dip.glsl').read().strip()
put('mud',"uniform float uTime;float gPud,gFilm;","uniform float uTime;float gPud,gFilm,gDip;vec2 gRdg;")
put('mud'," gPud=gFilm=0.;float near_=0.;"," gPud=gFilm=gDip=0.;gRdg=vec2(0.);float near_=0.;")
put('mud',"diffuseColor.rgb=mix(c,mix(mud,wa,gPud),uWet);}`);","diffuseColor.rgb=mix(c,mix(mud,wa,gPud),uWet);\n"+g+"}`);")
put('mud',"vec3(n0.x*.3-g.x+gRut.x*-.5,1.,n0.z*.3-g.y+gRut.y*-.5)","vec3(n0.x*.3-g.x+gRut.x*-.5-gRdg.x,1.,n0.z*.3-g.y+gRut.y*-.5-gRdg.y)")
put('mud',"reflectedLight.indirectSpecular+=uWet*mix(sh*Fm,sk*Fw,gPud);","reflectedLight.indirectSpecular+=uWet*mix(sh*Fm,sk*Fw,gPud)*(1.-gDip);")
for n in t:open(D+n+'.js','w').write(t[n])
open(D+'wear.js','w').write(open(H+'/wear.js').read())
print('done')
