// Draws every kind of thing once before it is needed. A Mac or an iPhone finishes a drawing program only at the first real draw with it (for each target: picture, reflections, shadow),
// 10 to 30 ms each, and that is a stutter if it happens while driving. So each mesh is drawn here with one triangle, under the ground, into one pixel of the target it will be seen in.
import * as THREE from 'three';
import {prebuild,gate,pace,urgent} from './load.js';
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
  if(!J.length)return Promise.resolve();if(pace.first&&urgent(root))for(const j of J){pace.first.add(j[2]);j[0]=-5e4}for(const j of J)if(j[0]>-5e3)j[0]-=1e4;if(fade)for(const j of[...J])if(j[1]&&!j[7]&&fades(j[2])){j[3]+='fade';j[7]=1}this.wait.sort((a,b)=>a[0]-b[0]);
  return new Promise(ok=>{let n=J.length;const h=setTimeout(ok,pace.ease?150000:60000);for(const j of J){const f=j[6];j[6]=()=>{f?.();if(!--n){clearTimeout(h);ok()}}}this.ready.sort((a,b)=>!!b[6]-!!a[6])})} // what is built already moves up too, or it waits for everything else in that line
 get due(){if(pace.rest)return this.ready.some(j=>j[0]<-4e4)||this.wait.length&&this.wait[0][0]<-4e4;return this.ready.some(j=>j[6])||this.wait.length&&this.wait[0][0]<-5e3}
 pose(j,U){const o=j[2],g=o.geometry,w=o.matrixWorld.clone();w.elements[13]=-60;with_(g,{drawRange:{start:0,count:3}},U);if(Array.isArray(o.material))with_(g,{groups:o.material.map((_,i)=>({start:0,count:3,materialIndex:i}))},U);if(g.isInstancedBufferGeometry)with_(g,{instanceCount:1},U);
  const gl=this.R.getContext();with_(o,{visible:true,frustumCulled:false,children:[],matrixWorld:w,onBeforeRender:j[7]?()=>{this.R.state.disable(gl.SAMPLE_ALPHA_TO_COVERAGE);gl.enable(gl.SAMPLE_ALPHA_TO_COVERAGE)}:()=>{},onAfterRender:j[7]?()=>gl.disable(gl.SAMPLE_ALPHA_TO_COVERAGE):()=>{}},U);if(o.isInstancedMesh)with_(o,{count:1},U);return o}
 // has the shaders built in the background, then queues the draw
 ask(j){this.open++;const o=j[2],c=j[1],end=()=>{this.open--;j[6]?this.ready.unshift(j):this.ready.push(j)};if(!o.parent){this.open--;this.done++;this.jobs.delete(j[8]);j[6]?.();return}if(o.a2c&&c&&!j[7]){j[7]=1;j[3]+='fade'}if(!c){end();return}const f=()=>{j[5]=c[0]+j[3]+[].concat(o.material).map(m=>(this.R.properties.get(m).currentProgram?.id??idOf(m))+st(m)).join('|');end()};prebuild(this.R,this.scene,[c[1],c[2]],o,1).then(f,f)}
 // n: how many to draw in this frame, ask: how many to have built. Call right before the frame is drawn
 step(at,n,ask){const now=performance.now();if(now>this.scanT){this.scanT=now+500;this.scan(at)}
  while(ask>0&&this.wait.length&&this.wait[0][0]<-5e3){ask--;this.ask(this.wait.shift())} // what is about to appear asks even while forty others are open
  while(ask-->0&&this.wait.length&&(this.open<40||this.wait[0][0]<-4e4))this.ask(this.wait.shift());if(!this.ready.length||n<1)return 0;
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
