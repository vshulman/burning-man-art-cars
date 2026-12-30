#!/usr/bin/env python3
"""Auto graphics + Max button. Run once inside the site folder: python3 install.py [folder]
Every match must be found exactly once, otherwise nothing is written."""
import sys,os
D=sys.argv[1] if len(sys.argv)>1 else '.'
P={}
def rep(f,a,b):
    s=P.get(f) or open(os.path.join(D,f)).read()
    n=s.count(a)
    if n!=1: sys.exit(f'STOP, nothing written: {n} matches in {f} for: {a[:90]}')
    P[f]=s.replace(a,b)
A='app.js'
# --- the button, on one line with Settings
rep('index.html','<button id="perfb" aria-expanded="false" aria-controls="perf">Settings</button>','<div id="gfx"><button id="max" aria-pressed="false" title="Everything at its highest. Press again for automatic.">Max</button><button id="perfb" aria-expanded="false" aria-controls="perf">Settings</button></div>')
rep('index.html','#tools button:hover{opacity:1}','#tools button:hover{opacity:1}#gfx{display:flex;gap:4px;flex:none}')
# --- resolution limit follows the level
rep(A,"if(!qv('res')){const q=auto_.step(raw,now,dpr,Math.min(devicePixelRatio||1,dprCap),","if(!qv('res')){let q=auto_.step(raw,now,dpr,topDpr(),")
rep(A,"if(q){dpr=q;resize()}if(auto_.slow){auto_.slow=0;settled=1;lighter()}if(auto_.rich){auto_.rich=0;richer()}}",
 # first fewer rays in the fire, the rest before the picture gets soft
 "if(q&&q<dpr&&(q<SOFT||lite<1)&&lite<LEAN&&!maxed){q=0;auto_.from=null;lighter();backs++}if(q){dpr=q;resize()}if(auto_.slow){auto_.slow=0;settled=1;if(!maxed)level(LEAN)}if(auto_.rich){auto_.rich=0;richer()}}")
# --- rows: Resolution back to Auto uses the level's limit
rep(A,"if(k=='res'&&!Q[k]){dpr=Math.min(devicePixelRatio||1,dprCap);resize()}","if(k=='res'&&!Q[k]){dpr=topDpr();resize()}")
rep(A,"const r=qv('res');if(r){dpr=Math.min(devicePixelRatio||1,2)*r;resize()}}","const r=qv('res');if(r){dpr=Math.min(devicePixelRatio||1,2,small?Math.sqrt(2.4e6/(innerWidth*innerHeight)):2)*r;resize()}aa()}")
rep(A,"function setFire(g){fl.ease=mine.fgrade==null?fease:0;","function setFire(g){fl.ease=mine.fgrade==null&&!maxed?fease:0;")
rep(A,"const setQ=(k,v)=>{if(mine[k]!=null||Q[k]==v)return;Q[k]=v;","const setQ=(k,v)=>{if(maxed||mine[k]!=null||Q[k]==v)return;Q[k]=v;")
s=P[A]
a=s.index("const LOAD=[1.6,1.35,1.2],ROOM=28;"); b=s.index("// before the first picture: time a few hidden frames"); 
if s.count("const LOAD=[1.6,1.35,1.2],ROOM=28;")!=1: sys.exit('STOP: LOAD')
P[A]=s[:a]+r"""const ROOM=28;
// Auto: -1 has everything a fast computer can carry, 0 is the normal picture, each step up to LEAN gives up what costs most and shows least (timed on a real card, perf/auto-max/README.md).
// 1: two cars in detail, fire with fewer rays. 2: softer edges, far people simpler. 3: no reflections. LOAD: how much a busy night costs compared with the first quiet picture
const LEAN=3,SOFT=1.05,LOAD=n=>n>2?1.2:[1.6,1.35,1.28][Math.max(0,n)];
let lite=0,settled=0,backs=0,maxed=false;
const topDpr=()=>Math.min(devicePixelRatio||1,lite<0?2:dprCap);
function aa(){const n=!maxed&&lite>1?2:4,t=comp.renderTarget2;if(t.samples!=n){t.samples=n;t.dispose()}}
function level(n){lite=n;setQ('cars',n<0?2:n<1?1:0);fease=n>0?1:0;setQ('refl',n>2?0:1);applyQ()}
// extras return one step at a time while there is room. A step that had to be taken back three times, or didn't help, stays back
function richer(){if(maxed||settled||backs>2||lite<=(small||low?0:-1))return;level(lite-1)}
function lighter(){if(!maxed&&lite<LEAN)level(lite+1)}
// people: how close they are drawn in full, and how many at once
function folkDetail(){const f=life&&life.folk;if(!f)return;const m=maxed&&!small?2:lite>1&&!maxed?0:1;if(f.amLv==m)return;f.amLv=m;f.amBase=f.amBase||[f.near,f.mid,f.cap];const k=[.6,1,1.8][m];f.near=f.amBase[0]*k;f.mid=f.amBase[1]*k;f.cap=Math.round(f.amBase[2]*k)}
// Max: everything at its highest until the button is pressed again. Not remembered, so a visit always starts on Auto
const MAXQ={cars:2,fgrade:small?4:6,fbri:4,shad:1,refl:1,glow:1,res:3,drft:1};let was=null;
const rowText=()=>{for(const[k,,v]of PF){const w=$('#perf [data-q='+k+'] b');if(w)w.textContent=v[Q[k]][0]}};
function setMax(on){if(on==maxed)return;if(on){was={Q:{...Q},dpr};maxed=true;for(const k in MAXQ)if(k in Q)Q[k]=MAXQ[k]}else{maxed=false;Object.assign(Q,was.Q,mine);if(!qv('res')){dpr=Math.min(was.dpr,topDpr());resize()}auto_.a.length=0;auto_.from=null;auto_.hold=performance.now()+600}NEAR=low?26:on?70:44;if(art)art.MAX=low?2:on?8:4;rowText();applyQ();$('#max').setAttribute('aria-pressed',on)}
$('#max').onclick=()=>setMax(!maxed);
"""+s[b:]
rep(A,"while(lite<2&&fit()<[.8,.65][lite])lighter();if(fit()>1.4){setQ('cars',2);applyQ()}","while(lite<LEAN&&fit()<[.8,.7,.62][lite])lighter();if(fit()>1.4&&!small&&!low)level(-1);")
rep(A,"fit=()=>Math.sqrt(ROOM/(ms*LOAD[lite]))","fit=()=>Math.sqrt(ROOM/(ms*LOAD(lite)))")
rep(A,"const NEAR=low?26:44;","let NEAR=low?26:44;")
rep(A,"function cull(){const n=qv('cars'),","function cull(){folkDetail();const n=qv('cars'),")
# a slow processor: try a lower resolution less and less often, since it never helps there
rep('perf.js',"{this.hold=now+20000;this.slow=1;","{this.hold=now+(this.wait=Math.min(80000,(this.wait||10000)*2));this.slow=1;")
for f,s in P.items(): open(os.path.join(D,f),'w').write(s)
print('installed: auto levels and Max button')
