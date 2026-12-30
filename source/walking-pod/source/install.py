# python3 install.py <site folder> : adds Walking Pod (2012) and Burnstream Point Lighthouse (2017). Try it on a copy first. Run once.
# Nothing is written unless every line it changes is found exactly once. Made for the site with the many-cars patch in it.
import sys,os,re,json,shutil
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1].rstrip('/')+'/'; F={}
rd=lambda f:F.setdefault(f,open(S+f).read()); bad=[]
def R(f,a,b):
    s=rd(f)
    if s.count(a)!=1: bad.append((f,s.count(a),a[:80])); return
    F[f]=s.replace(a,b)
assert 'walkingpod.js' not in rd('app.js'),'already installed'
SZ=json.load(open(H+'/list.json')); A='app.js'
R(A,"import {uLC,LUCY_DEFS","import {WPD,WPD_GLOW,WPD_DUST,WPD_EMIT,wpdMat,wpdTick,wpdTrail} from './walkingpod.js';\nimport {uBP,BPL,BPL_DEFS,BPL_GLOW,BPL_DUST,BPL_EMIT,bplMat,bplTick} from './lighthouse.js';\nimport {uLC,LUCY_DEFS")
R(A,"Object.assign(EMIT,","Object.assign(EMIT,WPD_EMIT,BPL_EMIT,"); R(A,"Object.assign(GLOW,","Object.assign(GLOW,WPD_GLOW,BPL_GLOW,"); R(A,"...LUCY_DUST,","...LUCY_DUST,...BPL_DUST,...WPD_DUST,")
R(A,"  if(VAL.test(nm))valMat(m);","  if(WPD.test(nm))wpdMat(m,nm);\n  if(BPL.test(nm)){bplMat(m,nm,o);if(m.userData.noCast)o.castShadow=false}\n  if(VAL.test(nm))valMat(m);")
R(A,"if(seen[nm]){o.material=seen[nm];","if(seen[nm]){o.material=seen[nm];if(nm=='bplperf')bplMat(seen[nm],nm,o);")
R(A,"Object.assign(s.uniforms,{","Object.assign(s.uniforms,{uBP,"); R(A,"${VAL.test(nm)?VAL_DEFS:''}","${VAL.test(nm)?VAL_DEFS:''}\n${BPL.test(nm)?BPL_DEFS:''}")
R(A,"function chase(dt){galaxy();","function chase(dt){galaxy();{const i=CARS.findIndex(c=>c.id=='burnstream-lighthouse'),r=rigs[i];if(r)bplTick(dt,shared.uTime.value,r,r==rig,!!((keys.fire||inp.fire)&&document.activeElement?.type!='range'),{a:jarA,b:jarB,c:inside,d:cowl},{scene,cam,night:L.night,dusk:ss(sunAt(state.t).el,6,-3),lights:state.lights,wind:state.wind,gl:GL_,snd,calm})}")
# Walking Pod leaves footprints, not tyre tracks or wheel dust, and its legs are set after every car has moved
R(A,"SLOT.forEach((q,i)=>{const c=CARS[i],t=","SLOT.forEach((q,i)=>{const c=CARS[i];if(c.walk){wpdTrail(tracks,q);return}const t=")
R(A,"function marks(f,s,dt){","function marks(f,s,dt){if(C.walk)return;"); R(A,"function trail(r,a,k){","function trail(r,a,k){if(r.c.walk)return;"); R(A,"function wheelDust(dt){if(state.mode!='drive'||","function wheelDust(dt){if(state.mode!='drive'||C.walk||")
R(A,"function roll(dt){","function roll(dt){roll_(dt);for(const k in rigs)if(rigs[k].c.walk)wpdTick(dt,rigs[k],{tracks,kd,mud,cam,calm})}\nfunction roll_(dt){")
R(A,"const PACK={","const PACK={"+''.join(f"'models/{k}.json':{v}," for k,v in SZ['SIZE'].items()))
R('load.js',"export const PICS={","export const PICS={"+''.join(f"'{k}':[{','.join(repr(x) for x in v)}]," for k,v in SZ['LIST'].items()))
R('traffic.js',"cruise:R(3.2,5)","cruise:Math.min(X.top*.8,R(3.2,5))")
R('music.js',"const SONGS={\n","const SONGS={\n"+open(H+'/songs.txt').read())
ids=re.findall(r"\{id:'([\w-]+)'",rd('cars.js')); L=re.findall(r"\n? \{id:'([\w-]+)'.*?y:(\d+)",rd('cars.js'),re.S); im=Image.open(S+'icons.webp').convert('RGBA'); W,HH=im.width//len(ids),im.height; assert W==144,'icons.webp does not match cars.js'
ic={n:im.crop((i*W,0,i*W+W,HH)) for i,n in enumerate(ids)}
for n,y in(('walking-pod',2012),('burnstream-lighthouse',2017)):
    nx=[i for i,yy in L if int(yy)>y][0]; R('cars.js'," {id:'%s'"%nx,open(f'{H}/{n}.entry.txt').read()+" {id:'%s'"%nx); ids.insert(ids.index(nx),n); ic[n]=Image.open(f'{H}/icon-{n}.png').convert('RGBA').resize((W,HH),Image.LANCZOS)
n=len(ids); g='index.html'
for a,b in(('repeat(%d,minmax(0,92px)'%n,'repeat(%d,minmax(0,92px)'%(n+2)),('0 0/%d00%% 100%%'%(n-2),'0 0/%d00%% 100%%'%n),('repeat(9,minmax(0,1fr)','repeat(%d,minmax(0,1fr)'%((n+2)//2))): R(g,a,b)
if bad: print('NOTHING WRITTEN. Could not place:'); [print(' ',*b) for b in bad]; sys.exit(1)
for f,s in F.items(): open(S+f,'w').write(s)
o=Image.new('RGBA',(W*n,HH)); [o.paste(ic[k],(i*W,0)) for i,k in enumerate(ids)]; o.save(S+'icons.webp',quality=88,method=6,exact=False)
shutil.copytree(H+'/../site',S,dirs_exist_ok=True); print('installed,',n,'cars:',*ids)
