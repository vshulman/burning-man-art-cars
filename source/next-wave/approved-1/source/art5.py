# python3 art5.py in.js out.js : the next wave of art. Runs after art/round3/art3.py and art-closeup/source/art4.py
import sys,os
s=open(sys.argv[1]).read();here=os.path.dirname(os.path.abspath(__file__))
if "id:'coyote'" in s:sys.exit('already in')
def r(a,b):
    global s
    if s.count(a)!=1:sys.exit(f'does not fit ({s.count(a)}x): {a[:90]}')
    s=s.replace(a,b)
r("export const PIECES=[\n","export const PIECES=[\n"+open(here+'/pieces.txt').read())
# turn:[x,z,n]: n pictures on a wheel. By day it turns slowly; at night it jumps one picture at a time, 12 a second, as under the real strobes, so the figures stay in place and move (no flashing)
# a part called ..._9 can turn around an upright axis (Coyote's head)
r("to.add(o)}","if(/_9$/.test(o.name))o.userData.p0=o.position.clone();to.add(o)}")
r("P.hi.add(o)}P.hi.visible=false;","if(/_9$/.test(o.name))o.userData.p0=o.position.clone();P.hi.add(o)}P.hi.visible=false;")
r("   if(P.fx)P.fx.visible=","   if(P.turn&&d<400){const[X,Z,M]=P.turn,a=M?nt>.35?-Math.floor(t*12)%M*2*Math.PI/M:-t*.42%(2*Math.PI):.34*Math.sin(t*.13)+.22*Math.sin(t*.051+1),c=Math.cos(a),q=Math.sin(a);for(const g of[P.near,P.far,P.hi])for(const o of g.children){const p=o.userData.p0;if(p){const x=p.x-X,z=p.z-Z;o.position.set(X+x*c+z*q,p.y,Z-x*q+z*c);o.rotation.y=a}}}\n   if(P.fx)P.fx.visible=")
# lamps can be a line: a seventh value in a lamp is the vector to its other end, for the row of lamps along the pier
r("uAC:{value:Array.from({length:3},()=>C(0,0,0))}","uAC:{value:Array.from({length:3},()=>C(0,0,0))},uAE:{value:Array.from({length:3},()=>new THREE.Vector3())}")
r("uniform vec4 uAL[3];uniform vec3 uAC[3];","uniform vec4 uAL[3];uniform vec3 uAC[3],uAE[3];")
r("vec3 L=uAL[i].xyz-vAw;","vec3 ab=uAE[i],L=uAL[i].xyz+ab*clamp(dot(vAw-uAL[i].xyz,ab)/max(dot(ab,ab),1e-4),0.,1.)-vAw;")
# own flames: fire: file name. Its lamps flicker only where the fifth value says so
r("if(P.id=='serpent-mother')await this.fire(P,G);","if(P.id=='serpent-mother')await this.fire(P,G);if(P.fire)await this.fire(P,G,P.fire);")
# surfaces of the new pieces: [clear coat, dust, rain streaks, size of the fine detail]
r("const SURF={","const SURF={wood:[0,.5,.55,2.9],hemp:[0,.35,0,0],weave:[0,.25,0,3.3],")
r("U.uAC.value[i].copy(l[4])});","U.uAC.value[i].copy(l[4]);if(l[5]){const[a,b]=wx(l[0]+l[5][0],l[2]+l[5][2]);U.uAE.value[i].set(a-x,l[5][1]*sz,b-z)}});")
r("const PC={v:","const PC={g:[.08,1.1,.22],n:[.9,.93,1.05],c:[.10,.95,1.1],w:[1.6,.92,.4],v:")
r("multiplyScalar(J?i<2?.03+J[i]*(.85+.15*Math.sin(t*17)):1:fk));P.pl","multiplyScalar(J?i<2?.03+J[i]*(.85+.15*Math.sin(t*17)):1:P.fire&&i<2?1:fk));P.pl")
r("multiplyScalar(J?i<2?.05+J[i]*(.85+.15*Math.sin(t*17)):1:fk));const","multiplyScalar(J?i<2?.05+J[i]*(.85+.15*Math.sin(t*17)):1:P.fire&&e[2]!='f'?1:fk));const")
r("P.fl.visible=!!(s&&s.image.width>8)&&d<700","P.fl.visible=!!(s&&s.image.width>8)&&d<700&&(!P.fire||nt>.02)")
# lights in their own colour. Close-up: glow .16 full, .20 dim, .24 neon that slowly runs through the colours (red of the tint is where it starts). Lighter versions: .35 full (was there), .37 dim, .39 neon
HUE="clamp(abs(fract(%s+uTime*.05+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.)"
r("if(em>.01&&!cl_){vec3 c=em>.6?","if(em>.01&&em<.28&&!cl_){vec3 q=vColor.rgb*vColor.rgb*2.,c=em<.13?q*vec3(1.,.64,.12)*.85:em<.18?q*q*.55+q*.35:em<.22?q0*.5:mix(vec3(1.),"+HUE%"q.r"+",.97)*q.g*q.g*3.4;totalEmissiveRadiance+=c*(uNight*2.2+.05);if(em>.22)diffuseColor.rgb=vec3(q.g*.85);diffuseColor.rgb*=mix(1.,.3,uNight);}else if(em>.01&&!cl_){vec3 c=em>.6?")
r("else if(em>.3)k=1.1;","else if(em>.38&&em<.396){c=mix(vec3(1.),"+HUE%"c.r"+",.97);k=3.*vColor.g*2.;}else if(em>.36&&em<.38)k=.5;else if(em>.3)k=1.1;")
r("const SURF={","const SURF={brick:[0,.02,.05,3.7],")
open(sys.argv[2],'w').write(s);print('ok')
