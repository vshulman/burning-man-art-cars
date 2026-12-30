# adds Valyrian Steel to app.js; run on a copy, prints anything it could not place
import sys
p=sys.argv[1]; s=open(p).read(); assert 'valyrian.js' not in s
E=[("import {uLC,LUCY_DEFS","import {uVC,VAL,VAL_DEFS,VAL_GLOW,VAL_DUST,VAL_EMIT,valMat,valTick} from './valyrian.js';\nimport {uLC,LUCY_DEFS"),
("Object.assign(EMIT,LUCY_EMIT,BAA_EMIT);Object.assign(GLOW,LUCY_GLOW,BAA_GLOW);","Object.assign(EMIT,LUCY_EMIT,BAA_EMIT,VAL_EMIT);Object.assign(GLOW,LUCY_GLOW,BAA_GLOW,VAL_GLOW);"),
("...LUCY_DUST,...BAA_DUST,","...LUCY_DUST,...BAA_DUST,...VAL_DUST,"),
("  if(/^lucy/.test(nm)){lucyMat(m,nm)","  if(VAL.test(nm))valMat(m);\n  if(/^lucy/.test(nm)){lucyMat(m,nm)"),
("Object.assign(s.uniforms,{uLC,","Object.assign(s.uniforms,{uLC,uVC,"),
("${/^baa/.test(nm)?BAA_DEFS:''}`);","${/^baa/.test(nm)?BAA_DEFS:''}\n${VAL.test(nm)?VAL_DEFS:''}`);"),
("function chase(dt){galaxy();","function chase(dt){galaxy();{const i=CARS.findIndex(c=>c.id=='valyrian-steel'),r=rigs[i];if(r)valTick(dt,shared.uTime.value,r,r==rig,!!((keys.fire||inp.fire)&&document.activeElement?.type!='range'),{neck,a:jarA,b:jarB,c:inside,d:cowl},S.v,calm)}")]
for a,b in E:
    if s.count(a)!=1: print('COULD NOT PLACE',s.count(a),a[:70]); continue
    s=s.replace(a,b)
open(p,'w').write(s)
# the dock: one more picture in the strip, one more column, and 9 in a row on phones so it stays at two rows
if len(sys.argv)>2:
    p=sys.argv[2]; s=open(p).read()
    for a,b in (("icons.webp) 0 0/1500% 100%","icons.webp) 0 0/1600% 100%"),("grid-template-columns:repeat(17,minmax(0,92px))","grid-template-columns:repeat(18,minmax(0,92px))"),("#rail{grid-template-columns:repeat(8,minmax(0,1fr))","#rail{grid-template-columns:repeat(9,minmax(0,1fr))")):
        if s.count(a)!=1: print('COULD NOT PLACE',s.count(a),a); continue
        s=s.replace(a,b)
    open(p,'w').write(s)
    import os; d=os.path.dirname(p) or '.'
    q=os.path.join(d,'app.js'); s=open(q).read(); s=s.replace("const PACK={","const PACK={'models/valyrian-steel.json':1542844,"); open(q,'w').write(s)
    q=os.path.join(d,'cars.js'); s=open(q).read(); a=" {id:'axolotl'"; e=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cars-entry.txt')).read(); assert s.count(a)==1 and 'valyrian-steel' not in s; open(q,'w').write(s.replace(a,e+a))
