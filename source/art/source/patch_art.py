# python patch_art.py <site>/ : hooks art.js into app.js and world.js. Stops if a text it needs has changed. Run once
import sys
D=sys.argv[1]
def ed(f,rs):
    s=open(D+f).read()
    for a,b in rs:
        assert s.count(a)==1,(f,s.count(a),a[:80]);s=s.replace(a,b)
    open(D+f,'w').write(s)
ed('app.js',[("import {CARS} from './cars.js';","import {CARS} from './cars.js';\nimport {Art} from './art.js';"),
 ("const lit=()=>fl.load('models/flame.json')","art=new Art({R,scene,world,low,model,parse,views,fl});art.load(foc);const lit=()=>fl.load('models/flame.json')"),
 ("let kd,mud,GL_,mir,gr,world,","let art,kd,mud,GL_,mir,gr,world,"),
 ("caption();gr.u.uTrkC.value.x=foc.x;","caption();if(art){const s=key.shadow.camera;if(state.to!=null)art.stale=true;art.update(dt,t,cam,foc,uBeat.value,{w:s.right,h:s.top,t:state.t,sun:sunAt(state.t).el>-1.2?1-state.dust:0})}gr.u.uTrkC.value.x=foc.x;"),
 ("comp:{get:()=>comp}","art:{get:()=>art},comp:{get:()=>comp}")])
ed('world.js',[("import {man,manWood} from './man.js';","import {man,manWood} from './man.js';\nimport {PIECES} from './art.js';")])
s=open(D+'world.js').read();a=s.index(" const art=[['art_bloom'");b=s.index(" // bikes leaning around the art");s=s[:a]+s[b:]
x="for(const a of art){const p=at(a[1],a[2]);for(let i=0;i<7;i++){const t=rnd()*TAU,r=7.5+rnd()*5;";assert s.count(x)==1
s=s.replace(x,"for(const p of PIECES){for(let i=0;i<9;i++){const t=rnd()*TAU,r=p.rad+1.5+rnd()*5;");open(D+'world.js','w').write(s)
