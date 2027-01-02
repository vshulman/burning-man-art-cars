#!/usr/bin/env python3
# install.py <site> [undo]: computers start as before, with a second line under "Loading playa..." until the drive is smooth. See README.md
import sys,os,shutil
site=sys.argv[1];undo=sys.argv[2:]==['undo'];here=os.path.dirname(os.path.abspath(__file__))
L,A,H,R='load.js','app.js','ahead.js','art.js';T={}
def rd(f):
    if f not in T:T[f]=open(os.path.join(site,f),encoding='utf8',newline='').read()
    return T[f]
E=[]
def e(f,a,b):E.append((f,a,b))
# ---- the switch: computers only. ?ease=0 gives the old start
e(L,"export const pace={ms:40,fast:false};","export const pace={ms:40,fast:false,ease:false,rest:false};")
e(A,"const near_={on:false,","const EASE=pace.ease=early&&!small&&!low&&!/[?&](ease|stage)=0\\b/.test(location.search+(window.__try||''));\nconst near_={on:false,")
# ---- pace.rest: while it is on nothing is loaded except what is about to be reached
e(L,"while(early&&!pace.idle&&LN[0]!=l)await next()","while(early&&(pace.rest||!pace.idle&&LN[0]!=l))await next()")
e(H," get due(){return "," get due(){if(pace.rest)return this.ready.some(j=>j[0]<-4e4)||this.wait.length&&this.wait[0][0]<-4e4;return ")
e(H,"setTimeout(ok,60000)","setTimeout(ok,pace.ease?150000:60000)")
e(A,"function drawAhead(raw){if(!aheadOn","function drawAhead(raw){if(pace.rest){if(ahead_)ahead_.ready.sort((a,b)=>a[0]-b[0]);if(!(ahead_&&ahead_.due))return}if(!aheadOn")
e(R," wantHq(P){if(this.hqBusy)return;"," wantHq(P){if(this.hqBusy||pace.rest)return;")
# ---- the art: first what is within 400 m, the rest after the first minute of driving, or as soon as you come near it
e(R,"  this.todo=L;if(early){const run","  if(pace.ease){this.rest=L.filter(a=>!this.first?.includes(a)&&this.goal!=a&&Math.hypot(a.x-from.x,a.z-from.z)>400);for(const a of this.rest)L.splice(L.indexOf(a),1)}\n  this.todo=L;if(early){const run")
e(R," async load(from,home){",""" // the pieces far away, after everything else. near_: a piece you come near goes ahead of its turn
 async load2(l){while(this.todo&&this.todo.length)await next();this.todo=this.rest||[];for(let P;await l?.go(),P=this.todo.shift();){try{await this.one(P)}catch(e){P.no=1;console.error(P.id,e)}await next()}}
 async near_(p){const d=P=>Math.hypot(P.x-p.x,P.z-p.z)-(P.rad||0),P=(this.rest||[]).reduce((a,b)=>d(b)<(a?d(a):300)?b:a,null);if(!P)return;this.rest.splice(this.rest.indexOf(P),1);(this.first||(this.first=[])).push(P);pace.first=pace.first||new Set();try{await this.one(P)}catch(e){P.no=1;console.error(P.id,e)}}
 async load(from,home){""")
e(R," rush(p){const q="," rush(p){const w=this.rest&&this.rest!=this.todo?this.rest.findIndex(P=>P.x==p.x&&P.z==p.z):-1;if(w>=0)(this.todo||(this.todo=[])).push(this.rest.splice(w,1)[0]);const q=")
e(A,"const F=[()=>art.load(foc,link.home),loadFar,people,()=>life&&!/[?&]old\\b/.test(location.search)&&folk(life)];","let art0;const later_=async()=>{await art0?.catch(()=>{});enough=true;while(EASE&&!burn_()&&(near_.on||pace.rest))await nap(200)};if(EASE)(async()=>{while(behind){await nap(500);if(state.mode!='drive')continue;if(art)await art.near_(S.pos);if(enough&&Math.abs(S.v)<2){const i=CARS.findIndex((_,i)=>!rigs[i]&&!jobs[i]&&!(bad[i]>performance.now())&&away(i)<14);if(i>=0)await ensure(i)}}})();const F=[()=>art0=art.load(foc,link.home),loadFar,people,later_,()=>life&&!/[?&]old\\b/.test(location.search)&&folk(life),l=>EASE&&art.load2(l)];")
e(A,"behind=0})();queue(far);","while(pace.rest)await nap(200);behind=0})();queue(far);")
# a car you come close to still gets its detailed version
e(A,"(low?Math.abs(i-f)<2||wants(i):!early||tour.on||!farCars||nearBy(i)))","(low?Math.abs(i-f)<2||wants(i):!early||tour.on||!farCars||(pace.rest?away(i)<14:nearBy(i))))")
e(A,"async function costumes(l,f){try{await next();","async function costumes(l,f){try{await next();while(pace.rest)await nap(250);")
# ---- the note
e('index.html','<span>Loading playa...</span>','<span>Loading playa...<small>Smooth driving in a few seconds</small></span>')
e('index.html','#lpl.on{opacity:1;visibility:visible}','#lpl.on{opacity:1;visibility:visible}#lpl span{text-align:center}#lpl small{display:none;margin-top:4px;font-size:.8em;font-weight:500;opacity:.85}#lpl.sm small{display:block}')
e(A,"if(t>500)b.classList.add('on');","if(t>500){b.classList.remove('sm');b.classList.add('on')}")
e(A,"max:15,ok:early&&","max:EASE?45:15,hT:0,ok:early&&")
e(A,"function follow(dt){const o=near_,b=$('#lpl');if(o.on){","""// the first drive on a computer: for 8 s only what is about to appear is loaded, then everything nearby while the note shows, then nothing for a minute
// enough: near art, distant cars and people are in. The note goes when all of it has been drawn and 1.5 s went by without a hitch
// Burn night, waited for or running, is no quiet drive: it needs the people at once
let enough=false,rsT=0;const burn_=()=>document.body.classList.contains('burnw')||!!window.__burn?.on;const held=()=>EASE?!enough:behind;
function ease(){const now=performance.now(),d=state.mode=='drive'&&!tour.on&&!taking&&pend<0&&!burn_();if(!d||near_.on)rsT=near_.on||state.mode!='drive'||tour.on?0:rsT;else if(!rsT)rsT=now;
 pace.rest=d&&(near_.on?now-near_.t0<8000:now-rsT<6e4&&!CARS.some((_,i)=>jobs[i]&&!rigs[i]&&!bad[i]));if(pace.rest&&near_.on){pace.rush=gate.rush=pace.idle=false;pace.ms=3}}
function follow(dt){const o=near_,b=$('#lpl');if(o.on){if(EASE){b.classList.add('sm');if(raw_>100||o.hT<o.t0)o.hT=performance.now()}""")
e(A,"style.transform=`scaleX(${p.toFixed(3)})`;if(!behind&&o.t>1&&!(ahead_&&ahead_.left)||","style.transform=`scaleX(${(EASE?held()||A&&A.left?.9*(1-Math.exp(-o.t/11)):1:p).toFixed(3)})`;if(!held()&&o.t>1&&!(ahead_&&ahead_.left)&&(!EASE||performance.now()-o.hT>1500)||")
e(A,"if(near_.ok&&!tour.on&&(behind||ahead_","if(near_.ok&&!tour.on&&(held()||ahead_")
e(A,"if(!tour.hold)pace.ms=pace.rush?7:pace.idle?8:3}","if(!tour.hold)pace.ms=pace.rush?7:pace.idle?8:3;if(EASE)ease()}")
# ---- the light patterns of the distant cars in one shader (uber.js) instead of about 50. Same look
e(A,"g=GLOW[nm],em=","g0=GLOW[nm],g=ub!=null?UB.code:g0,em=")
e(A,"uWw:{value:!g&&","uGi:{value:ub??0},uWw:{value:!g0&&")
e(A,"codeKey('far'+nm,x)","codeKey('far'+(ub!=null?'uber':nm),x)")
e(A,"const g=await parse(await model('models/crowd.json')),c=new Crowd(","const g=await parse(await model('models/crowd.json'));if(EASE){const N=new Set();g.scene.traverse(o=>{if(o.isMesh)N.add(o.material.name.replace(/\\.\\d+$/,''))});UB=uber([...N].filter(n=>!UNO.test(n)).sort(),GLOW,DEFS_)}const c=new Crowd(")
e(A,"import {grab as fetch_} from './load.js';","import {grab as fetch_} from './load.js';import {uber} from './uber.js';")
P0,P1="let UB=null;const DEFS_=nm=>`","`,UNO=/^(far|sail|skin|hex|mane|lucyskin|woof|holo|glass)$/;\n"
F0,F1="function finish(m,nm,rg){","const ub=rg.far&&UB?UB.ix[nm]:null;";CALL="${ub!=null?UB.defs:DEFS_(nm)}"
def defs():
    s=rd(A)
    if undo:
        i=s.index(P0);j=s.index(P1+F0+F1,i);blk=s[i+len(P0):j];s=s[:i]+F0+s[j+len(P1+F0+F1):];assert s.count(CALL)==1;s=s.replace(CALL,blk)
    else:
        i=s.index("${/skin|eyed|dots|ax[onw]/.test(nm)?HUE:''}");k="${BPL.test(nm)?BPL_DEFS:''}";j=s.index(k,i)+len(k);blk=s[i:j];assert s.count(blk)==1 and s.count(F0)==1;s=s.replace(blk,CALL).replace(F0,P0+blk+P1+F0+F1)
    T[A]=s
if undo:defs()
for f,a,b in(E[::-1] if undo else E):
    if undo:a,b=b,a
    n=rd(f).count(a)
    if n!=1:sys.exit(f'{f}: expected 1, found {n}: {a[:110]}')
    T[f]=T[f].replace(a,b)
if not undo:defs()
for f,s in T.items():open(os.path.join(site,f),'w',encoding='utf8',newline='').write(s)
u=os.path.join(site,'uber.js')
if undo:os.path.exists(u) and os.remove(u)
else:shutil.copyfile(os.path.join(here,'uber.js'),u)
print('undone' if undo else 'installed')
