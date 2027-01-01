# day.py <site folder>: tighter trail behind your own car by day; after dark the trail stays as it was. Run once, on the original kickup.js. Changes kickup.js only; checks every edit before it writes
import sys
p=sys.argv[1]+'/kickup.js';s=open(p,encoding='utf8').read()
def rp(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
rp("const G=60,NS=14","""// Your own trail while you drive: r source width, h height, w how fast it spreads sideways, m amount (1: as before).
// After dark all four go back to 1, so the night trail stays as it was
export const TRAIL={r:.85,h:.8,w:.25,m:1.45},tr=k=>TRAIL[k]+(1-TRAIL[k])*dark();
// 0 by day, 1 once the sun is well down
const dark=()=>{const d=Math.min(1,Math.max(0,(.03-shared.uSunDir.value.y)/.16));return d*d*(3-2*d)};
const G=60,NS=14""")
# the simulation: uK.x rise and ceiling, uK.y sideways spread. 1,1 when nobody drives, so bass dust and scrapes of a parked car stay as they were
rp("uniform float uG,uE;\n#define G uG\n#define E uE","uniform float uG,uE;uniform vec2 uK;\n#define G uG\n#define E uE")
rp("uP:{value:new V4()},uR:","uP:{value:new V4()},uK:{value:new THREE.Vector2(1,1)},uR:")
rp("vec4(vec2(min(.5,uDt*2.4)),","vec4(vec2(min(.5,uDt*2.4*uK.y)),")
rp("/(2.*c)*uDt*2.2*uP.x;","/(2.*c)*uDt*2.2*uP.x*uK.y;")
rp("uDt*(.8+length(s.zw)*4.2)","uDt*uK.y*(.8+length(s.zw)*4.2)")
rp("(.27+.20*sp)*exp(-H/(1.5*uP.x))","uK.x*(.27+.20*sp)*exp(-H/(1.5*uP.x*uK.x))")
# the source under each wheel of your own car
rp("r=.34+.16*k;s[0].set(x0,z0,x1,z1);s[1].set(r,D.m*","r=(.34+.16*k)*(other?1:tr('r'));s[0].set(x0,z0,x1,z1);s[1].set(r,(other?1:tr('m'))*D.m*")
rp("(.22+.55*amt)*(.35+.65*D.h),Math.random()*9)","(.22+.55*amt)*(.35+.65*D.h)*(other?1:tr('h')),Math.random()*9)")
rp("D.thin,0);\n","D.thin,0);{const k=this.lite?0:Math.min(1,this.roll*1.25);u.uK.value.set(1+(tr('h')-1)*k,1+(tr('w')-1)*k)}\n")
# one broken number (NaN) in the simulation used to spread over the whole patch and switch the dust off for the rest of the visit: such values now count as still air
rp("return textureLod(t0,u,0.)*e.x*e.y;}","vec4 v=textureLod(t0,u,0.);return dot(abs(v),vec4(1.))<1e3?v*e.x*e.y:vec4(0.);}")
rp("o0=s;o1=f;}","o0=dot(abs(s),vec4(1.))<1e3?s:vec4(0.);o1=dot(abs(f),vec4(1.))<1e4?f:vec4(0.);}")
open(p,'w',encoding='utf8').write(s)
