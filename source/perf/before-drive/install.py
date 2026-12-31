#!/usr/bin/env python3
"""Gets the first minute of driving ready while the start screen is up. Runs after tour/smooth. python3 install.py <site folder> [undo]. Writes nothing if a line has moved.
?early=0 in the address (or in the try-out's switch) plays the old way, on the same build."""
import sys,os
site=sys.argv[1];undo=len(sys.argv)>2 and sys.argv[2]=='undo'
E=[]
def e(f,a,b,n=1):E.append((f,a,b,n))
# load.js: the switch, and lanes: on the start screen several things get ready side by side, on the move only the first of them goes on
e('load.js',"// The first use of a new shader makes the page wait","""// ?early=0 : as it was before 2026-12-31, when most things only got ready after Drive
export const early=smooth&&!/[?&]early=0\\b/.test(location.search+(window.__try||''));pace.early=early;
// lanes: while nobody drives (pace.idle) jobs run side by side. On the move only the first unfinished one goes on, so that a drive never carries two
const LN=[];export const lane=()=>{const l={async go(){while(early&&!pace.idle&&LN[0]!=l)await next()},end(){const i=LN.indexOf(l);if(i>=0)LN.splice(i,1)}};LN.push(l);return l};
// The first use of a new shader makes the page wait""")
e('art.js',"import {next,prebuild,prebuildAll,bite,again,smooth} from './load.js';","import {next,prebuild,prebuildAll,bite,again,smooth,early,lane,pace} from './load.js';")
e('art.js',"const L=PIECES.slice().sort((a,b)=>far(a)-far(b));for(const P of L){try{await this.one(P)}catch(e){console.error(P.id,e)}await next();await next()}}","""const L=PIECES.slice().sort((a,b)=>far(a)-far(b));
  if(early){const run=async()=>{const l=lane();try{for(let P;P=L.shift();){try{await this.one(P)}catch(e){console.error(P.id,e)}await next();await l.go()}}finally{l.end()}};await Promise.all(Array.from({length:pace.idle?3:1},run));return}
  for(const P of L){try{await this.one(P)}catch(e){console.error(P.id,e)}await next();await next()}}""")
# app.js
e('app.js',"prebuild,smooth} from './load.js';","prebuild,smooth,early,lane} from './load.js';")
e('app.js',"for(const f of[()=>art.load(foc),loadFar,lit,people,()=>life&&!/[?&]old\\b/.test(location.search)&&folk(life)]){try{await f()}catch(e){console.error(e)}mark('then')}behind=0})()","""const F=[()=>art.load(foc),loadFar,lit,people,()=>life&&!/[?&]old\\b/.test(location.search)&&folk(life)];if(early){pace.idle=state.mode!='drive';const a=F.shift()().catch(e=>console.error(e)),l=lane();
  // what the opening picture shows gets a head start
  if(pace.idle)await nap(1200);for(const f of F){await l.go();try{await f(l)}catch(e){console.error(e)}mark('then')}l.end();await a}else for(const f of F){try{await f()}catch(e){console.error(e)}mark('then')}behind=0})()""")
e('app.js',"async function loadFar(){","async function loadFar(l){")
e('app.js',"jobs.push(prebuild(R,scene,views()[0],s));await next()}await Promise.all(jobs);","jobs.push(prebuild(R,scene,views()[0],s));await next();if(l)await l.go()}await Promise.all(jobs);")
# the pieces a drive reaches next: the nearest ones, those ahead of the car first. A choice stays until another is clearly better, so that nothing is fetched for nothing
e('app.js',"var seeTo=110;let lastQ=0;","""let soon=[];const comes=()=>{if(!early||state.mode=='row')return null;const x=Math.cos(S.h),z=-Math.sin(S.h),go=state.mode=='drive'?Math.min(1,Math.abs(S.v)/4):.4,w=P=>{const a=P.x-S.pos.x,b=P.z-S.pos.z,d=Math.hypot(a,b)||1;return d-P.rad-go*70*(a*x+b*z)/d-(soon.includes(P)?25:0)};
 return soon=art.list.filter(P=>Math.hypot(P.x-S.pos.x,P.z-S.pos.z)<220+P.rad).map(P=>[w(P),P]).sort((a,b)=>a[0]-b[0]).slice(0,low?1:2).map(q=>q[1])};
var seeTo=110;let lastQ=0;""")
e('app.js',".filter(Boolean):null;art.update(",".filter(Boolean):comes();art.update(")
e('app.js',"if(window.__app.quick){camera(dt,t);return}","if(early){pace.idle=state.mode!='drive'||!!tour.hold;if(!tour.hold)pace.ms=pace.idle?8:3}if(window.__app.quick){camera(dt,t);return}")
# computers: detailed cars only near enough to matter, the rest when the car stands still, and no more than KEEPC of them kept. One is shown up to NEAR metres away, so the picture stays the same
e('app.js',"const KEEP=5,away=","""const KEEPC=14,has=()=>Object.keys(rigs).length,nearBy=i=>state.mode=='row'?Math.abs(i-state.sel)<=6:Math.abs(i-state.sel)<2||away(i)<NEAR+40||has()<KEEPC-2&&(state.mode=='show'||Math.abs(S.v)<1);
const KEEP=5,away=""")
e('app.js',"let n=Object.keys(rigs).length;for(const i of L){if(n--<=KEEP)break;if(Math.abs(i-f)<2)continue;","let n=Object.keys(rigs).length;for(const i of L){if(n--<=(low?KEEP:KEEPC))break;if(Math.abs(i-f)<2||!low&&(state.mode=='row'?Math.abs(i-f)<=6:away(i)<NEAR+60))continue;")
e('app.js',"for(;;){if(low)trim();","for(;;){if(low||early&&farCars&&!tour.on)trim();")
e('app.js',"(!low||Math.abs(i-f)<2||wants(i))),","(low?Math.abs(i-f)<2||wants(i):!early||tour.on||!farCars||nearBy(i))),")
# the low dust mounds against the art had no shader ready: the first one froze the picture for a third of a second, about a second after Drive
e('root.js',"{const v=Math.hypot(cam.x-s.x,cam.z-s.z)<s.k.half+75;if(v&&!s.mound)this.pile(s);","{const d=Math.hypot(cam.x-s.x,cam.z-s.z),v=d<s.k.half+75&&(!this.build||this.built==2);if(this.build&&!this.built){this.built=1;this.pile(s);this.build(s.mound).then(()=>this.built=2)}if(v&&!s.mound)this.pile(s);")
e('app.js',"root_=new Root(R,scene,gr,low);","root_=new Root(R,scene,gr,low);if(pace.early)root_.build=o=>Promise.all(views().map(v=>prebuild(R,scene,v,o)));")
src={};bad=[]
for f,a,b,n in E:
    p=os.path.join(site,f);src.setdefault(f,open(p,encoding='utf8').read());x,y=(b,a) if undo else (a,b)
    if not undo and b in src[f] and b!=a: bad.append(f+' already has: '+b[:70]);continue
    if src[f].count(x)!=n: bad.append(f'{f}: found {src[f].count(x)} times, wanted {n}: {x[:90]}');continue
    src[f]=src[f].replace(x,y)
if bad: print('NOTHING WRITTEN');print('\n'.join(bad));sys.exit(1)
for f,s in src.items(): open(os.path.join(site,f),'w',encoding='utf8').write(s)
print('undone' if undo else 'installed',len(E),'edits in',', '.join(src))
