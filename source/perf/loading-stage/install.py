#!/usr/bin/env python3
"""Longer "Loading playa...": up to 15 s, and in that time everything is drawn once, out of sight, for each place it will show up in (picture, reflections, shadow). Then the camera rises slightly.
Runs after perf/follow-start, perf/fire-first, iphone-perf/patch-phone-shader-queue.py and perf/mac-stutter, before playa-size/patch-size.py. python3 install.py <site folder> [undo]. Writes nothing if a line has moved. ?stage=0 plays without the drawing ahead, on the same build."""
import sys,os
site=sys.argv[1];undo=len(sys.argv)>2 and sys.argv[2]=='undo'
E=[]
def e(f,a,b,n=1):E.append((f,a,b,n))
e('index.html','<span>Loading playa</span>','<span>Loading playa...</span>')
e('app.js',"import {Kin,kinU,lightUp} from './kin.js';","import {Ahead} from './ahead.js';import {Kin,kinU,lightUp} from './kin.js';")
e('app.js',"// After 12 s in any case. Loading faster in that time was tried: no sooner done, more stutter\nconst near_={on:false,k:0,t:0,max:12,","""// After 15 s in any case. When it's over the camera ends up slightly higher
const near_={on:false,k:0,t:0,r:0,p:0,max:15,""")
e('app.js',"function follow(dt){const o=near_,b=$('#lpl');if(o.on){o.t+=dt;const p=playaIn();","""// everything is drawn once before it is needed, see ahead.js. n: how many in one frame, fewer as soon as the picture gets slow
let ahead_=null,aN=1,aS=0;const aq=location.search+(window.__try||''),aheadOn=!/[?&]stage=0\\b/.test(aq)&&(!small||/[?&]stage=1\\b/.test(aq)); // not on phones: no gain there in the tests of 2026-12-31
let aT=0,aX=0,aD=0;
const aheadGet=()=>ahead_||(ahead_=window.__app.ahead=new Ahead(R,scene,key,()=>{mir.cam.layers.mask=2;const m=[['main',cam,comp.readBuffer,0,'a']];if(state.sheen&&!same)m.push(['mir',mir.cam,mir.rt,40,'b'],['cube',cube.children[0],cubeRT,40,'b']);return m})),prepare=(g,fade)=>aheadOn&&early&&!document.hidden?aheadGet().prepare(g,S.pos,fade&&pop=='fade'&&!enter.plain):null;
function drawAhead(raw){if(!aheadOn||!early||!document.body.classList.contains('ready')||document.hidden)return;aheadGet();
 const calm_=state.mode!='drive'||!!tour.hold,free=near_.on||calm_;aN=clamp(raw>42?aN*.6:raw<26?aN+.15:aN,near_.on?.5:.25,2);const now=performance.now();if(aD){aX+=(Math.max(0,raw-20)-aX)*.3;aT=now+aX*(ahead_.due?4:10);aD=0} // aX: what one costs on this machine. While driving at most a tenth of the time goes into it, a quarter for things about to appear
 aS=Math.min(9,aS+(free?aN:Math.abs(S.v)<.5?.5:ahead_.due?.25:.1));let n=Math.floor(aS);aS-=n;if(!free&&n){n=now<aT?0:1}if(ahead_.step(S.pos,n,free?3:ahead_.due?1:n)&&!free)aD=1}
function follow(dt){const o=near_,b=$('#lpl');if(o.on){o.t=(performance.now()-o.t0)/1000;const A=ahead_,p=o.p=Math.max(o.p,A?playaIn()*.4+(behind?0:.1)+.5*(o.n0=Math.max(o.n0||400,A.total),A.done/o.n0):playaIn());""")
e('app.js',"if(!behind||p>.99||o.t>o.max||state.mode!='drive'||tour.on)","if(!behind&&o.t>1&&!(ahead_&&ahead_.left)||o.t>o.max||state.mode!='drive'||tour.on)")
e('app.js',"o.k+=((o.on&&!calm?1:0)-o.k)*(1-Math.exp(-dt*(o.on?3:.9)))}","o.k+=((o.on&&!calm?1:0)-o.k)*(1-Math.exp(-dt*(o.on?3:.9)));if(state.mode=='drive'&&o.up)o.r+=((o.on?0:1)-o.r)*(1-Math.exp(-dt*1.1));else o.r=0}")
e('app.js',"+(qv?cc.up:0);P.p.set(","+(qv?cc.up:0)+(show?0:.065*near_.r);P.p.set(")
e('app.js',"if(near_.ok&&behind&&!tour.on&&playaIn()<.8){near_.on=true;near_.t=0;","near_.up=false;if(near_.ok&&!tour.on&&(behind||ahead_&&ahead_.left>20)){near_.on=near_.up=true;near_.t=near_.p=0;near_.t0=performance.now();")
e('app.js',"tick(dt);fps(raw);","raw_=raw;tick(dt);fps(raw);")
e('app.js',"let dirty=0,paused=","let raw_=16,dirty=0,paused=")
e('app.js',"top:(C.tall||6)+1}}}comp.render();","top:(C.tall||6)+1}}}drawAhead(raw_);comp.render();")
e('app.js',"topDpr(),!!behind||","topDpr(),!!behind||near_.on||")
e('app.js',"follow(dt);pace.idle=state.mode!='drive'||!!tour.hold;if(!tour.hold)pace.ms=pace.idle?8:3","follow(dt);pace.rush=gate.rush=near_.on&&aheadOn;enter.plain=aheadOn&&small;pace.idle=state.mode!='drive'||!!tour.hold||pace.rush;if(!tour.hold)pace.ms=pace.rush?7:pace.idle?8:3")
e('app.js',"for(const r of c.rigs)if(r)for(const s of r.mesh){s.visible=true;await next();s.visible=false}enter(c.root,2);","c.root.updateMatrixWorld(true);const pr=prepare(c.root,1);if(pr)await pr;else for(const r of c.rigs)if(r)for(const s of r.mesh){s.visible=true;await next();s.visible=false}enter(c.root,2);")
e('app.js',"await Promise.all(jobs);const sh=[];","await Promise.all(jobs);await prepare(l.group,1);const sh=[];")
e('app.js',"{R.initTexture(t);await next()}scene.add(f.group);","{R.initTexture(t);await next()}await prepare(f.group,1);scene.add(f.group);")
e('app.js',"new Art({R,scene,world,low,model,parse,views,fl,gl:GL_})","new Art({R,scene,world,low,model,parse,views,fl,gl:GL_,prepare})")
e('app.js',"r.low=await lowest(r.body);await warm(","r.low=await lowest(r.body);if(state.sel!=i&&pend!=i)await prepare(r.root);await warm(")
# dissolving in is a drawing state that an iPhone has to build for every material: not on phones. a2c tells ahead.js to draw a thing the way it will be drawn from now on
e('sky.js',"if(m.uOut){U.add(m.uOut);y=!m.transparent}","if(m.uOut){U.add(m.uOut);y=!m.transparent&&!enter.plain}")
e('sky.js',"if(y){const a=o.onBeforeRender","if(y){o.a2c=keepA2C;const a=o.onBeforeRender")
# three.js must believe it is off already, or it switches it off again for the first thing drawn after a material that has it on
e('sky.js',"const g=R.getContext();g.enable(g.SAMPLE_ALPHA_TO_COVERAGE)","const g=R.getContext();R.state.disable(g.SAMPLE_ALPHA_TO_COVERAGE);g.enable(g.SAMPLE_ALPHA_TO_COVERAGE)")
e('load.js',"if(sc!==scene||FINE.has(m))return old.call(R,cam,sc,geo,m,o,grp);","if(gate.pass){old.call(R,cam,sc,geo,m,o,grp);const p=P.get(m).currentProgram;if(p)SEEN.add(p);FINE.add(m);WANT.delete(m);gate.last=performance.now();return}if(sc!==scene||FINE.has(m))return old.call(R,cam,sc,geo,m,o,grp);")
e('art.js'," P.far.visible=true;P.near.visible=false;if(pop=="," await this.prepare?.(P.far,1);P.far.visible=true;P.near.visible=false;if(pop==")
e('art.js',"const run=async()=>{const l=lane(true);try{for(let P;P=L.shift();){","const run=async(_,i)=>{while(i>2&&!pace.rush&&L.length)await next();const l=lane(true);try{for(let P;P=L.shift();){")
e('art.js',"Array.from({length:pace.idle?3:1},run)","Array.from({length:pace.idle?6:1},run)")
# in that time a wait for the next frame is only a wait if this frame's share is used up
e('load.js',"export const next=()=>new Promise(","export const next=()=>pace.rush&&performance.now()-t0<pace.ms?Promise.resolve():new Promise(")
# an object that serves as a prototype is slow for good in the browser, and these did that to every mesh they prepared. Now the mesh itself is used, without its children for that moment
e('load.js',"function build(R,scene,[cam,target],o){const old=R.getRenderTarget(),v=o.visible;","function build(R,scene,[cam,target],o,solo){const old=R.getRenderTarget(),v=o.visible,kids=o.children;if(solo)o.children=[];")
e('load.js',"finally{o.visible=v;R.setRenderTarget(old)}}","finally{o.visible=v;if(solo)o.children=kids;R.setRenderTarget(old)}}")
e('load.js',"jobs.push(prebuild(R,scene,v,Object.create(o,{children:{value:[]}})))","jobs.push(prebuild(R,scene,v,o,1))")
e('load.js',"prebuild(this.R,this.scene,this.view(),Object.create(o,{children:{value:[]}}))","prebuild(this.R,this.scene,this.view(),o,1)")
e('load.js',"for(const x of R.compile(Object.create(o,{material:{value:d},children:{value:[]}}),cam,scene))out.push(x)","const m0=o.material,k0=o.children;o.material=d;o.children=[];try{for(const x of R.compile(o,cam,scene))out.push(x)}finally{o.material=m0;o.children=k0}")
NEW=r'''// Draws every kind of thing once before it is needed. A Mac or an iPhone finishes a drawing program only at the first real draw with it (for each target: picture, reflections, shadow),
// 10 to 30 ms each, and that is a stutter if it happens while driving. So each mesh is drawn here with one triangle, under the ground, into one pixel of the target it will be seen in.
import * as THREE from 'three';
import {prebuild,gate} from './load.js';
// the mesh itself is drawn, changed for that one moment. (A copy made with Object.create would be simpler, but the browser handles an object more slowly for good once it has served as a prototype.)
const with_=(o,p,U)=>{for(const k in p){U.push([o,k,o[k]]);o[k]=p[k]}},back=U=>{for(let i=U.length;i--;){const[o,k,v]=U[i];o[k]=v}};
// what dissolves in, by the same rule as enter() in sky.js
const fades=o=>{let y=0;for(const m of[].concat(o.material))if(m.uOut)y=!m.transparent;return y};
const IDS=new WeakMap();let ids=0;const idOf=o=>IDS.get(o)||(IDS.set(o,++ids),ids);
// how the numbers of a shape lie in memory is part of a program too
const lay=g=>{let s='';const A=g.attributes;for(const k in A){const a=A[k],b=a.isInterleavedBufferAttribute?a.data:a;s+=k+a.itemSize+(b.array?b.array.constructor.name:'')+(a.normalized?'n':'')+(b.stride||'')+(b.meshPerAttribute?'i':'')+';'}return s};
const st=m=>[m.side,m.transparent,m.blending,m.blendSrc,m.blendDst,m.blendEquation,m.premultipliedAlpha,m.alphaToCoverage,m.depthWrite,m.depthTest,m.colorWrite,m.forceSinglePass].join();
export class Ahead{
 // ctx: () => [[name,camera,target,how late]], the places things are drawn into
 constructor(R,scene,key,ctx){Object.assign(this,{R,scene,key,ctx});this.seen=new Set();this.drawn=new Set();this.same=new WeakMap();this.jobs=new Map();this.wait=[];this.ready=[];this.open=0;this.total=0;this.done=0;this.scanT=0}
 get left(){return this.wait.length+this.open+this.ready.length}
 // looks for meshes that have not been seen before, the nearest first
 scan(at,root=this.scene,hit){const C=this.ctx(),out=[],p=new THREE.Vector3();root.traverse(o=>{if(!o.isMesh||!o.geometry||!o.material||o.userData.noAhead)return;const g=o.geometry;if(!g.attributes.position||!g.attributes.position.count)return;
   const f=(o.castShadow?1:0)+(o.receiveShadow?2:0)+(o.material.alphaToCoverage?4:0)+(o.material.transparent?8:0)+(o.a2c?16:0)+o.layers.mask*32,z=this.same.get(o);if(z&&z[0]==f&&z[1]==o.material&&z[2]==g&&z[3]==C.length)return;this.same.set(o,[f,o.material,g,C.length]);const L=lay(g),M=[].concat(o.material);if(M.some(m=>!m||m.visible===false))return;const id=M.map(m=>idOf(m)+st(m)).join('|')+L+!!o.receiveShadow+!!o.castShadow+!!o.isInstancedMesh+!!o.instanceColor+!!o.a2c;
   const d=o.isInstancedMesh?60:p.setFromMatrixPosition(o.matrixWorld).distanceToSquared(at)**.5;
   for(const c of C){if(!o.layers.test(c[1].layers))continue;const k=c[0]+id;if(this.seen.has(k)){const j=this.jobs.get(k);j&&hit?.push([j,o]);continue}this.seen.add(k);const j=[d<15?d-2e4:d+c[3],c,o,L];j[8]=k;this.jobs.set(k,j);out.push(j)}
   if(o.castShadow){const k='shadow'+id;if(!this.seen.has(k)){this.seen.add(k);const j=[d+20,null,o,L];j[8]=k;this.jobs.set(k,j);out.push(j)}else{const j=this.jobs.get(k);j&&hit?.push([j,o])}}});
  if(out.length){this.total+=out.length;this.wait.push(...out);this.wait.sort((a,b)=>a[0]-b[0])}}
 // something that is about to appear: everything in it goes first. Resolves when all of it has been drawn once
 // fade: it will dissolve in, which is a state of its own
 prepare(root,at,fade){root.updateMatrixWorld(true);const hit=[];this.scan(at,root,hit);const own=new Set();root.traverse(o=>own.add(o));const J=this.wait.filter(j=>own.has(j[2]));
  // the same kind of thing may still be waiting for its turn on behalf of another mesh: then that one goes first too
  for(const[j,o]of hit){if(J.includes(j))continue;if(fade&&j[1]&&!j[7]&&fades(o)){const q=[j[0],j[1],o,j[3]+'fade'];q[7]=1;this.total++;this.wait.push(q);J.push(q)}else J.push(j)}
  if(!J.length)return Promise.resolve();for(const j of J)if(j[0]>-5e3)j[0]-=1e4;if(fade)for(const j of[...J])if(j[1]&&!j[7]&&fades(j[2])){j[3]+='fade';j[7]=1}this.wait.sort((a,b)=>a[0]-b[0]);
  return new Promise(ok=>{let n=J.length;const h=setTimeout(ok,60000);for(const j of J){const f=j[6];j[6]=()=>{f?.();if(!--n){clearTimeout(h);ok()}}}})}
 get due(){return this.ready.some(j=>j[6])||this.wait.length&&this.wait[0][0]<-5e3}
 pose(j,U){const o=j[2],g=o.geometry,w=o.matrixWorld.clone();w.elements[13]=-60;with_(g,{drawRange:{start:0,count:3}},U);if(Array.isArray(o.material))with_(g,{groups:o.material.map((_,i)=>({start:0,count:3,materialIndex:i}))},U);if(g.isInstancedBufferGeometry)with_(g,{instanceCount:1},U);
  const gl=this.R.getContext();with_(o,{visible:true,frustumCulled:false,children:[],matrixWorld:w,onBeforeRender:j[7]?()=>{this.R.state.disable(gl.SAMPLE_ALPHA_TO_COVERAGE);gl.enable(gl.SAMPLE_ALPHA_TO_COVERAGE)}:()=>{},onAfterRender:j[7]?()=>gl.disable(gl.SAMPLE_ALPHA_TO_COVERAGE):()=>{}},U);if(o.isInstancedMesh)with_(o,{count:1},U);return o}
 // has the shaders built in the background, then queues the draw
 ask(j){this.open++;const o=j[2],c=j[1],end=()=>{this.open--;j[6]?this.ready.unshift(j):this.ready.push(j)};if(!o.parent){this.open--;this.done++;this.jobs.delete(j[8]);j[6]?.();return}if(o.a2c&&c&&!j[7]){j[7]=1;j[3]+='fade'}if(!c){end();return}const f=()=>{j[5]=c[0]+j[3]+[].concat(o.material).map(m=>(this.R.properties.get(m).currentProgram?.id??idOf(m))+st(m)).join('|');end()};prebuild(this.R,this.scene,[c[1],c[2]],o,1).then(f,f)}
 // n: how many to draw in this frame, ask: how many to have built. Call right before the frame is drawn
 step(at,n,ask){const now=performance.now();if(now>this.scanT){this.scanT=now+500;this.scan(at)}while(ask-->0&&this.wait.length&&this.open<40)this.ask(this.wait.shift());if(!this.ready.length||n<1)return 0;
  const by=new Map();let k=0;while(k<n&&this.ready.length){const j=this.ready.shift();this.done++;this.jobs.delete(j[8]);j[6]?.();if(!j[2].parent||j[5]&&this.drawn.has(j[5]))continue;j[5]&&this.drawn.add(j[5]);if(j[1]&&!by.has(j[1]))by.set(j[1],[]);if(!j[1]&&!by.has(null))by.set(null,[]);by.get(j[1]).push(j);k++}
  const R=this.R,S=this.scene,lights=[],old=S.children,bg=S.background,ac=R.autoClear,rt=R.getRenderTarget(),wu=S.matrixWorldAutoUpdate,sm=R.shadowMap.autoUpdate;const U=[];S.traverseVisible(o=>o.isLight&&lights.push(o));for(const l of lights)with_(l,{children:[]},U);
  S.background=null;S.matrixWorldAutoUpdate=false;R.autoClear=false;R.shadowMap.autoUpdate=false;
  if(gate)gate.pass=true;try{for(const[c,J]of by){const V=[];S.children=[...lights,...J.map(j=>this.pose(j,V))];try{
    if(!c){this.shade(J,lights,V);continue}const t=c[2],view=c[1],T=t.scissorTest,s=t.scissor.clone();t.scissor.set(0,0,1,1);t.scissorTest=true;try{R.setRenderTarget(t);R.render(S,view)}finally{t.scissor.copy(s);t.scissorTest=T}}finally{back(V)}}}
  catch(e){console.error(e)}finally{if(gate)gate.pass=false;back(U);S.children=old;S.background=bg;S.matrixWorldAutoUpdate=wu;R.autoClear=ac;R.shadowMap.autoUpdate=sm;R.setRenderTarget(rt)}return k}
 // the shadow is drawn anew with everything in it right after this, in the same frame. The stand-ins show themselves to the shadow only: the picture asks first, and gets a no
 shade(J,L,V){const l=this.key,R=this.R;if(!l.shadow.map||!R.shadowMap.enabled)return;const sh=L.filter(x=>x.shadow&&x.castShadow).map(x=>[x.shadow,x.shadow.autoUpdate,x.shadow.needsUpdate]);for(const[x]of sh)x.autoUpdate=x.needsUpdate=false;l.shadow.needsUpdate=true;R.shadowMap.autoUpdate=true;
  const c=this.ctx()[0],t=c[2],T=t.scissorTest,s=t.scissor.clone();t.scissor.set(0,0,1,1);t.scissorTest=true;for(const j of J){let n=0;with_(j[2],{layers:{mask:1,test:()=>n++>0}},V)}
  try{R.setRenderTarget(t);R.render(this.scene,c[1])}finally{t.scissor.copy(s);t.scissorTest=T;for(const[x,u,n]of sh){x.autoUpdate=u;x.needsUpdate=n}l.shadow.needsUpdate=true;R.shadowMap.autoUpdate=false}}
}
'''
src={};bad=[]
for f,a,b,n in E:
    p=os.path.join(site,f);src.setdefault(f,open(p,encoding='utf8').read());x,y=(b,a) if undo else (a,b)
    if not undo and b in src[f] and b!=a: bad.append(f+' already has: '+b[:70]);continue
    if src[f].count(x)!=n: bad.append(f'{f}: found {src[f].count(x)} times, wanted {n}: {x[:90]}');continue
    src[f]=src[f].replace(x,y)
if bad: print('NOTHING WRITTEN');print('\n'.join(bad));sys.exit(1)
p=os.path.join(site,'ahead.js')
if undo: os.path.exists(p) and os.remove(p)
else: open(p,'w',encoding='utf8').write(NEW)
for f,s in src.items(): open(os.path.join(site,f),'w',encoding='utf8').write(s)
print('undone' if undo else 'installed',len(E),'edits in',', '.join(src))
