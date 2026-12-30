# adds Don't Panic to app.js, cars.js and, if it has a SONGS table with bt: basses, music.js. usage: dontpanicpatch.py <site folder>. Prints anything it could not place
import sys,os
d=sys.argv[1]; p=d+'/app.js'; s=open(p).read(); assert 'dontpanic.js' not in s; here=os.path.dirname(os.path.abspath(__file__))
E=[("from './baaahs.js';","from './baaahs.js';\nimport {uDP,DP_DEFS,DP_GLOW,DP_DUST,DP_EMIT,dpMat,dpTick} from './dontpanic.js';"),
("Object.assign(EMIT,LUCY_EMIT,BAA_EMIT","Object.assign(EMIT,DP_EMIT,LUCY_EMIT,BAA_EMIT"),("Object.assign(GLOW,LUCY_GLOW,BAA_GLOW","Object.assign(GLOW,DP_GLOW,LUCY_GLOW,BAA_GLOW"),
("...LUCY_DUST,","...LUCY_DUST,...DP_DUST,"),
("if(/^baa/.test(nm)){baaMat","if(/^dp/.test(nm)){dpMat(m,nm);if(m.userData.noCast)o.castShadow=false}\n  if(/^baa/.test(nm)){baaMat"),
("Object.assign(s.uniforms,{uLC,","Object.assign(s.uniforms,{uDP,uLC,"),
("${/^baa/.test(nm)?BAA_DEFS:''}","${/^baa/.test(nm)?BAA_DEFS:''}\n${/^dp/.test(nm)?DP_DEFS:''}"),
("function chase(dt){galaxy();","function chase(dt){galaxy();{const i=CARS.findIndex(c=>c.id=='dont-panic'),r=rigs[i];if(r)dpTick(dt,shared.uTime.value,r,r==rig,!!((keys.fire||inp.fire)&&document.activeElement?.type!='range'),{neck,a:jarA,b:jarB,d:cowl},{scene,cam,night:L.night,lights:state.lights,wind:state.wind,calm})}")]
for a,b in E:
    if s.count(a)!=1: print('COULD NOT PLACE',s.count(a),a[:70]); continue
    s=s.replace(a,b)
open(p,'w').write(s)
p=d+'/cars.js'; s=open(p).read(); e=open(here+'/dontpanicentry.txt').read().rstrip().rstrip(','); s=s.rstrip()
if not s.endswith('];'): print('COULD NOT PLACE the cars.js entry')
else: s=s[:-2]+',\n'+e+'];\n'
p2=d+'/music.js'; m=open(p2).read()
if "bt:'" in m and 'const SONGS={\n' in m:
    if ' guide:{' not in m: open(p2,'w').write(m.replace('const SONGS={\n','const SONGS={\n'+open(here+'/dontpanicsong.txt').read(),1))
else: s=s.replace("song:'guide'","song:'galaxy'"); print('music.js has no per-car songs yet: borrowing the Galaxyer song')
open(p,'w').write(s)
