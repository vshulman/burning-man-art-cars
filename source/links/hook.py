# python3 hook.py <site folder>: adds links to a scene. Run once. Writes nothing unless every spot it looks for is found exactly once.
import sys,os,shutil
D=sys.argv[1]; rd=lambda f:open(os.path.join(D,f),encoding='utf8').read()
A,H=rd('app.js'),rd('index.html')
if "from './link.js'" in A: sys.exit('already in')
def sub(t,a,b,f):
    if t.count(a)!=1: sys.exit(f'{f}: found {t.count(a)} times, nothing written: {a[:90]}')
    return t.replace(a,b)
for a,b in [
 ("import {CARS} from './cars.js';","import {CARS} from './cars.js';\nimport {link,parkAt} from './link.js';"),
 # weather is there from the first picture, not eased in
 ("scene.add(head,neck,jarA,jarB,inside,cowl,flame);applyTime();mark('ground made')","scene.add(head,neck,jarA,jarB,inside,cowl,flame);if(link.air!=null){setAir(link.air);state.wind=state.windTo;state.dust=state.dustTo;wetU.uWet.value=mud.wet=mud.to}applyTime();mark('ground made')"),
 ("useRig(first);setMode('show');bl=1;","useRig(first);if(link.place){const q=parkAt(C,world.solid,gh.filter((g,i)=>i!=first),link.drive);S.pos.set(q.x,0,q.z);S.h=q.h;foc.copy(S.pos)}setMode('show');bl=1;"),
 ("requestAnimationFrame(frame);setTimeout(autoHdr,1500);","requestAnimationFrame(frame);setTimeout(autoHdr,1500);if(link.drive)setMode('drive');else if(link.row)setMode('row');"),
 ("if(first<0)first=HOME_;","if(link.car>=0)first=link.car;if(first<0)first=HOME_;"),
 ("const start=d=>{if(d&&d.t)state.t=d.t;","const start=d=>{if(link.time!=null){state.t=link.time;dirty=1}if(d&&d.t)state.t=d.t;"),
]: A=sub(A,a,b,'app.js')
# the first car is asked for early, but only when it is the usual one
H=sub(H,'<link rel="preload" as="fetch" crossorigin href="models/golden-mean.json">','''<script>if(!/[?&]car=/.test(location.search)&&location.hash.length<2){const l=document.createElement('link');l.rel='preload';l.as='fetch';l.crossOrigin='';l.href='models/golden-mean.json';document.head.append(l)}</script>''','index.html')
H=sub(H,'<link rel="modulepreload" href="load.js">','<link rel="modulepreload" href="link.js"><link rel="modulepreload" href="load.js">','index.html')
shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)),'link.js'),os.path.join(D,'link.js'))
for f,t in(('app.js',A),('index.html',H)): open(os.path.join(D,f),'w',encoding='utf8').write(t)
print('links are in')
