# python3 install.py <site folder> : puts the reworked Walking Pod and its footprints into a copy of the site. Run once.
# Needs node with @gltf-transform/core, @gltf-transform/extensions and meshoptimizer reachable from splice.mjs (node_modules beside it or NODE_MODULES=<folder>).
import sys,os,re,shutil,subprocess,tempfile
from PIL import Image
S=os.path.abspath(sys.argv[1]); H=os.path.dirname(os.path.abspath(__file__)); A=lambda *p:os.path.join(H,'site',*p); D=lambda *p:os.path.join(S,*p)
rd=lambda f:open(D(f),encoding='utf8').read(); T={f:rd(f) for f in('world.js','app.js','load.js','cars.js')}
if 'uFoot' in T['world.js']: sys.exit('already installed')
if 'class Feet' in rd('walkingpod.js'): sys.exit('walkingpod.js is already the new one')
def one(f,a,b):
    n=T[f].count(a)
    if n!=1: sys.exit(f'{f}: found {n} times, nothing was written: {a[:90]}')
    T[f]=T[f].replace(a,b)
def rx(f,a,b):
    T[f],n=re.subn(a,lambda m:b,T[f])
    if n!=1: sys.exit(f'{f}: pattern found {n} times, nothing was written: {a}')
one('world.js','uTrkC:{value:new THREE.Vector3(0,0,1/4096)},','uTrkC:{value:new THREE.Vector3(0,0,1/4096)},uFoot:{value:null},uFt:{value:new THREE.Vector4(0,0,1/30,0)},uFe:{value:1/2048},')
one('world.js','uniform vec3 uTrkC;uniform vec4 uTk;','uniform vec3 uTrkC;uniform sampler2D uFoot;uniform vec4 uFt;uniform float uFe;uniform vec4 uTk;')
one('world.js',' gBare=gWear*smoothstep('," // the Walking Pod's feet: a finer map of the ground around it, one pressed print for every foot that lands\n if(uFt.w>0.){vec2 fu=(p-uFt.xy)*uFt.z,fx=dFdx(fu),fy=dFdy(fu);float fm=max(abs(fu.x),abs(fu.y));if(fm<.495){fu+=.5;fm=1.-smoothstep(.45,.49,fm);\n  #define FT(o) textureGrad(uFoot,fu+o,fx,fy).r\n  float f0=FT(0.),fh=(f0-.502)*2.*fm;gTrk=fh<0.?min(gTrk,fh):max(gTrk*(1.-fh),fh);gRut+=(vec2(FT(vec2(uFe*1.5,0.)),FT(vec2(0.,uFe*1.5)))-f0)*fm*mix(2.9,3.5,uWet);}}\n gBare=gWear*smoothstep(")
one('app.js','tracks.wk=lerp(k[1],1,mud.wet);if(','tracks.wk=lerp(k[1],1,mud.wet);tracks.tau=0;if(')
one('app.js','tracks.fade(dt,1/lerp(','tracks.fade(dt,tracks.tau=1/lerp(')
one('app.js','{tracks,kd,mud,cam,calm})}','{tracks,kd,mud,cam,calm,gu:gr.u})}')
rx('load.js',r"'walking-pod':\[[^\]]*\]","'walking-pod':['wpda_n','wpda_c','wpda_orm']")
rx('app.js',r"'models/walking-pod.json':\d+","'models/walking-pod.json':220962")
ids=re.findall(r"id:'([\w-]+)'",T['cars.js']); g=Image.open(D('garage.webp')).convert('RGBA'); k=8
if g.width%400 or g.height!=300: sys.exit('garage.webp is not a strip of 400x300 pictures')
# far view: only the pod changes, every other car is compared bit for bit
t=tempfile.mkdtemp(); shutil.copy(D('models/crowd.json'),t); shutil.copy(os.path.join(H,'splice.mjs'),t)
nm=os.environ.get('NODE_MODULES') or os.path.join(H,'node_modules'); os.symlink(nm,os.path.join(t,'node_modules'))
r=subprocess.run(['node','splice.mjs','crowd.json',A('pod-far.json')],cwd=t,capture_output=True,text=True); print(r.stdout.strip())
if r.returncode or 'unchanged: true' not in r.stdout: sys.exit('far view failed, nothing was written: '+r.stderr[:600])
for f,s in T.items():
    if f!='cars.js': open(D(f),'w',encoding='utf8').write(s)
shutil.copy(os.path.join(t,'crowd.json'),D('models/crowd.json')); shutil.copy(A('walkingpod.js'),S); shutil.copy(A('models/walking-pod.json'),D('models'))
for x in('c','n','orm'): shutil.copy(A('tex','cars',f'wpda_{x}.webp'),D('tex','cars'))
g.paste(Image.open(A('garage-tile.png')).convert('RGBA'),(k*400,0)); g.save(D('garage.webp'),'WEBP',quality=84,method=6)
shutil.rmtree(t); print('installed')
