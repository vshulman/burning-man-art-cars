# python3 install.py <site folder>: puts the signpost and the Drive plank on the start screen. Writes nothing if a spot has changed.
import sys,os,shutil
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/'
a=open(S+'app.js').read();h=open(S+'index.html').read()
if 'signs.js' in a:sys.exit('already installed')
def r(t,o,n,what):
    if t.count(o)!=1:sys.exit(f'{what}: found {t.count(o)} times, expected 1. Nothing written.')
    return t.replace(o,n)
a=r(a,"camera(dt,t);caption();","camera(dt,t);extra_(signTick,dt);caption();",'tick')
a=r(a,"P.ox=0;P.oy=wide>1.05?.13:C.k>1.2?.2:.13}","P.ox=signs?signs.ox():0;P.oy=(wide>1.05?.13:C.k>1.2?.2:.13)+(signs?wide>1.05?.045:.045:0)}",'picture height')
a=r(a,"multiplyScalar(innerWidth/innerHeight<1.05?C.pz||(C.k>1.2?1.12:1):1)","multiplyScalar(innerWidth/innerHeight<1.05?C.pz||(C.k>1.2?1.12:1):1.1)",'distance')
a=r(a," // the rest arrives behind the picture\n",""" putSigns();
 // the rest arrives behind the picture
""",'start')
a+="""
// the start screen's buttons made of wood and photos. Until they are here, or if they can't come, the flat ones do the job
var signs;const tmp2_=new THREE.Vector3();function signTick(dt){signs&&signs.tick(dt)}
async function putSigns(){try{const{makeSigns}=await import('./signs.js');signs=window.__app.signs=await makeSigns({scene,cam,calm,cars:CARS.length,pieces:PIECES.filter(p=>p.n).length,night:()=>L.night,sun:()=>tmp2_.copy(key.position).sub(key.target.position),open:()=>state.mode=='show'&&!tour.on,screen:()=>({w:innerWidth,h:innerHeight,top:XB.t,H:fullH()}),build:l=>Promise.all(l.map(o=>prebuild(R,scene,views()[0],o)))})}catch(e){console.error(e)}}
"""
k='</style>';i=h.rfind(k)
if i<0:sys.exit('no style')
h=h[:i]+open(H+'signs.css').read()+h[i:]
open(S+'app.js','w').write(a);open(S+'index.html','w').write(h)
shutil.copyfile(H+'signs.js',S+'signs.js')
for f in('signs.webp','signs_n.webp'):shutil.copyfile(H+f,S+'tex/'+f)
print('installed')
