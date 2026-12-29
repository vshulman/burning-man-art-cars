# adds BAAAHS to app.js and cars.js. usage: baaahspatch.py <site folder>. Prints anything it could not place
import sys,os
d=sys.argv[1]; p=d+'/app.js'; s=open(p).read(); assert 'baaahs.js' not in s
E=[("from './lucy.js';","from './lucy.js';\nimport {uBA,BAA_DEFS,BAA_GLOW,BAA_DUST,BAA_EMIT,baaMat,baaTick} from './baaahs.js';"),
("Object.assign(EMIT,LUCY_EMIT);Object.assign(GLOW,LUCY_GLOW);","Object.assign(EMIT,LUCY_EMIT,BAA_EMIT);Object.assign(GLOW,LUCY_GLOW,BAA_GLOW);"),
("...LUCY_DUST,","...LUCY_DUST,...BAA_DUST,"),
("if(/^lucy/.test(nm)){lucyMat(m,nm);","if(/^baa/.test(nm)){baaMat(m,nm);if(m.userData.noCast)o.castShadow=false}\n  if(/^lucy/.test(nm)){lucyMat(m,nm);"),
("Object.assign(s.uniforms,{uLC,","Object.assign(s.uniforms,{uLC,uBA,"),
("${/^lucy/.test(nm)?LUCY_DEFS:''}`);","${/^lucy/.test(nm)?LUCY_DEFS:''}\n${/^baa/.test(nm)?BAA_DEFS:''}`);"),
("function chase(dt){galaxy();","function chase(dt){galaxy();{const i=CARS.findIndex(c=>c.id=='baaahs'),r=rigs[i];if(r)baaTick(dt,shared.uTime.value,r,r==rig,!!((keys.fire||inp.fire)&&document.activeElement?.type!='range'),{neck,a:jarA,b:jarB,d:cowl},{scene,cam,night:L.night,lights:state.lights,speed:S.v,wind:state.wind,gl:GL_,calm})}")]
for a,b in E:
    if s.count(a)!=1: print('COULD NOT PLACE',s.count(a),a[:70]); continue
    s=s.replace(a,b)
open(p,'w').write(s)
p=d+'/cars.js'; s=open(p).read(); e=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'baaahsentry.txt')).read(); a=" {id:'ghost',"
if s.count(a)!=1: print('COULD NOT PLACE the cars.js entry')
else: open(p,'w').write(s.replace(a,e+a))
