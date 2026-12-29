# adds Lucy to app.js; run on a copy, prints anything it could not place
import sys
p=sys.argv[1]; s=open(p).read(); assert 'lucy.js' not in s
E=[("import FM from './firemeta.js';","import FM from './firemeta.js';\nimport {uLC,LUCY_DEFS,LUCY_GLOW,LUCY_DUST,LUCY_EMIT,lucySkin,lucyMat,lucyTick} from './lucy.js';"),
("const DUST={","Object.assign(EMIT,LUCY_EMIT);Object.assign(GLOW,LUCY_GLOW);\nconst DUST={...LUCY_DUST,"),
("if(nm=='led'){m.roughness=.5}","if(nm=='led'){m.roughness=.5}\n  if(/^lucy/.test(nm)){lucyMat(m,nm);if(m.userData.noCast)o.castShadow=false}"),
("Object.assign(s.uniforms,{uCarInv:rg.inv,","Object.assign(s.uniforms,{uLC,uCarInv:rg.inv,"),
("${nm=='skin'?SK_:''}`);","${nm=='skin'?SK_:''}\n${/^lucy/.test(nm)?LUCY_DEFS:''}`);\n  if(nm=='lucyskin')f=lucySkin(f);"),
("function chase(dt){galaxy();","function chase(dt){galaxy();{const i=CARS.findIndex(c=>c.id=='lucy-escargo'),r=rigs[i];if(r)lucyTick(dt,shared.uTime.value,r,r==rig,!!((keys.fire||inp.fire)&&document.activeElement?.type!='range'),{neck,a:jarA,b:jarB,d:cowl})}")]
for a,b in E:
    if s.count(a)!=1: print('COULD NOT PLACE',s.count(a),a[:70]); continue
    s=s.replace(a,b)
open(p,'w').write(s)
