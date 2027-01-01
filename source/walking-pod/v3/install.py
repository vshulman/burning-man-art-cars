# python3 install.py <site folder> : repaints the Walking Pod from the newer video. The site must already have v2 (footprints). Run once.
# Needs node with @gltf-transform/core, @gltf-transform/extensions and meshoptimizer reachable from splice.mjs (node_modules beside it or NODE_MODULES=<folder>).
import sys,os,re,shutil,subprocess,tempfile
from PIL import Image
S=os.path.abspath(sys.argv[1]); H=os.path.dirname(os.path.abspath(__file__)); A=lambda *p:os.path.join(H,'site',*p); D=lambda *p:os.path.join(S,*p)
rd=lambda f:open(D(f),encoding='utf8').read(); T={f:rd(f) for f in('world.js','app.js','load.js','cars.js')}
if 'uFoot' not in T['world.js'] or 'wpda_orm' not in T['load.js']: sys.exit('v2 is missing: run walking-pod/v2/install.py first')
if "'models/walking-pod.json':220103" in T['app.js']: sys.exit('already installed')
def rx(f,a,b):
    T[f],n=re.subn(a,lambda m:b,T[f])
    if n!=1: sys.exit(f'{f}: pattern found {n} times, nothing was written: {a}')
rx('app.js',r"'models/walking-pod.json':\d+","'models/walking-pod.json':220103")
ids=re.findall(r"id:'([\w-]+)'",T['cars.js']); g=Image.open(D('garage.webp')).convert('RGBA'); k=8
if g.width%400 or g.height!=300: sys.exit('garage.webp is not a strip of 400x300 pictures')
# far view: only the pod changes, every other car is compared bit for bit
t=tempfile.mkdtemp(); shutil.copy(D('models/crowd.json'),t); shutil.copy(os.path.join(H,'splice.mjs'),t)
nm=os.environ.get('NODE_MODULES') or os.path.join(H,'node_modules'); os.symlink(nm,os.path.join(t,'node_modules'))
r=subprocess.run(['node','splice.mjs','crowd.json',A('pod-far.json')],cwd=t,capture_output=True,text=True); print(r.stdout.strip())
if r.returncode or 'unchanged: true' not in r.stdout: sys.exit('far view failed, nothing was written: '+r.stderr[:600])
for f,s in T.items():
    if f=='app.js': open(D(f),'w',encoding='utf8').write(s)
shutil.copy(os.path.join(t,'crowd.json'),D('models/crowd.json')); shutil.copy(A('models/walking-pod.json'),D('models'))
for x in('c','n','orm'): shutil.copy(A('tex','cars',f'wpda_{x}.webp'),D('tex','cars'))
g.paste(Image.open(A('garage-tile.png')).convert('RGBA'),(k*400,0)); g.save(D('garage.webp'),'WEBP',quality=84,method=6)
shutil.rmtree(t); print('installed')
