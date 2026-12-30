#!/usr/bin/env python3
# Smooth, sharp start with real loading progress, and the "Better with audio" hints.
# python3 install.py <site folder>/   Once, on a copy first. Every text it changes must be found exactly once, or nothing is written.
import sys,os
D=sys.argv[1];F={}
def rd(f):
    if f not in F:F[f]=open(os.path.join(D,f),encoding='utf-8').read()
    return F[f]
def sub(f,a,b):
    t=rd(f);n=t.count(a)
    if n!=1:sys.exit('%s: found %d times, wanted once: %s'%(f,n,a[:90]))
    F[f]=t.replace(a,b)
if 'function rehearse(' in rd('app.js'):sys.exit('already installed')

# ---- load.js: no waiting for frames while the loading screen is up, and pictures shrink off the main thread
# some browsers say a shader is done when it isn't, so after the start a new one always gets 0.3 s
sub('load.js',"export function prebuild(R","const BUILT=new WeakSet();\nexport function prebuild(R")
# compileAsync only watches the newest shader of each material. The car is built for two views in a row, so the first view's shaders were never waited for, and drawing with them froze the page.
sub('load.js',"try{return R.compileAsync(o,cam,scene).catch(()=>{})}finally","try{const P=new Set();for(const m of R.compile(o,cam,scene))for(const p of R.properties.get(m).programs?.values()||[])P.add(p);let neu=0;for(const p of P)if(!BUILT.has(p)){BUILT.add(p);neu=1}const end=performance.now()+9000;return new Promise(r=>{const look=()=>{for(const p of P)if(!p.isReady())return performance.now()>end?r():setTimeout(look,15);r()};setTimeout(look,neu&&!pace.fast?300:0)})}catch(e){console.error(e);return Promise.resolve()}finally")
sub('load.js',"export const pace={ms:40};","// fast: nothing is on screen yet, so don't wait for frames, only let the page breathe\nexport const pace={ms:40,fast:false};const ch=new MessageChannel();")
sub('load.js',"h=setTimeout(go,250);requestAnimationFrame(go)","if(pace.fast){ch.port1.onmessage=go;ch.port2.postMessage(0);return}h=setTimeout(go,250);requestAnimationFrame(go)")

sub('load.js',"export async function model(u,seen){u=modelUrl(u);let o=await grab(u,seen);","// ahead: start a download now, model() picks it up later\nconst AH={};export const ahead=(u,seen)=>{u=modelUrl(u);if(!AH[u]){AH[u]=grab(u,seen);AH[u].catch(()=>{})}};\nexport async function model(u,seen){u=modelUrl(u);let o=AH[u];delete AH[u];o=await(o?o.catch(()=>grab(u,seen)):grab(u,seen));")
sub('app.js',"model,again,shrink,","model,ahead,again,shrink,")

# ---- people.js, fx.js: smaller bites
# unzipping 5 MB in one go froze the page: hand it over in slices
sub('load.js',"const gunzip=async u=>u[0]==31&&u[1]==139?new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()):u;","export const inflate=async u=>{const d=new DecompressionStream('gzip'),w=d.writable.getWriter(),rd=d.readable.getReader(),out=[];let n=0;const put=(async()=>{for(let i=0;i<u.length;i+=49152){const b=bite();if(b)await b;await w.write(u.subarray(i,i+49152))}await w.close()})();put.catch(()=>{});for(;;){const{done,value}=await rd.read();if(done)break;out.push(value);n+=value.length;const b=bite();if(b)await b}await put;const o=new Uint8Array(n);let i=0;for(const c of out){o.set(c,i);i+=c.length}return o};\nconst gunzip=async u=>u[0]==31&&u[1]==139?inflate(u):u;\n// a packed file in either form: text with base64 inside, or on the hosted site gzip( u32 length | json | bytes )\nexport const open=async(u,key)=>{if(u[0]!=31||u[1]!=139)return unpack(u,key);const b=await inflate(u),n=new DataView(b.buffer).getUint32(0,true);return[JSON.parse(TD.decode(b.subarray(4,4+n))),b.subarray(4+n)]};")
sub('flame.js',"await unpack(await grab(url),'z')","await open(await grab(url),'z')")
sub('flame.js',"{unpack,grab,bite,next,sendVolume}","{open,grab,bite,next,sendVolume,inflate}")
sub('flame.js',"new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer())","await inflate(u)")

# ---- fx.js: the sound is built behind the loading screen too. It stays asleep until the first touch
sub('fx.js',"tick(rpm,load,v,fire,bass,drive,rattle=0,wind=0){if(!this.c)return;","tick(rpm,load,v,fire,bass,drive,rattle=0,wind=0){if(!this.c||this.c.state!='running')return;")
sub('people.js',"import{model,next,again}","import{model,next,again,bite}")
sub('people.js',"  this.moves();await next();","  await this.moves();await next();")
sub('people.js'," moves(){const{H,b,D}=this"," async moves(){const{H,b,D}=this")
sub('people.js',"H.people.forEach((p,pi)=>{const RE=p.rest.map(a=>new V(...a)),lg","for(let pi=0;pi<np;pi++){const p=H.people[pi],RE=p.rest.map(a=>new V(...a)),lg")
sub('people.js',"for(const c of this.clips){const low=[];","for(const c of this.clips){const w=bite();if(w)await w;const low=[];")
sub('people.js',"this.write(pi*this.fr+this.ride.at+f,RE,qs,jp)}});","this.write(pi*this.fr+this.ride.at+f,RE,qs,jp)}}")
sub('people.js',"let m=await createImageBitmap(b,c);if(this.o.low){","let m=this.o.low?await createImageBitmap(b,{...c,resizeWidth:512,resizeHeight:512,resizeQuality:'high'}).catch(()=>null):null;const small=!!m;m=m||await createImageBitmap(b,c);if(this.o.low&&!small){")
sub('art.js',"await this.one(P)}catch(e){console.error(P.id,e)}await new Promise(r=>setTimeout(r,120))","await this.one(P)}catch(e){console.error(P.id,e)}await next();await next()")
# its three pictures are read one per frame, not in one go
sub('art.js',"return Promise.all([load('tex/art_d.webp'),load('tex/art_g.webp'),load('tex/art_d2.webp')]).then(([d,g,d2])=>{","return(async()=>{const o=[];for(const u of['tex/art_d.webp','tex/art_g.webp','tex/art_d2.webp']){o.push(await load(u));await next()}return o})().then(([d,g,d2])=>{")

# ---- perf.js: a floor for the resolution
sub('perf.js',"step(raw,now,dpr,max,loading){","step(raw,now,dpr,max,loading,floor=.7){")
sub('perf.js',"if(m>35.5){this.good=this.ok=0;","if(m>35.5){this.good=this.ok=0;if(loading)return 0;")
sub('perf.js',"if(dpr<=.7){if(++this.low>2){this.low=0;this.slow=1}return 0}const to=Math.max(.7,","if(dpr<=floor+.005){this.hold=now+1200;this.far=m>45;return-1}const to=Math.max(floor,")
sub('perf.js'," Returns a new pixel ratio, or 0 to stay\n"," Returns a new pixel ratio, 0 to stay, or -1 when it is at its floor and still slow: something else has to give\n")

# ---- app.js: shaders. Two materials with the same code share one program, whatever they are called
sub('app.js',"function finish(m,nm,rg){const g=GLOW[nm],em=nm in EMIT,amt=DUST[nm]??(em?.08:1);const ex=s=>{Object.assign(s.uniforms,{uBP,","""// the program is known by the code it ends up with, not by the material's name: about 60 names on the light cars come down to a third as many programs to build
const PROBE={v:THREE.ShaderLib.physical.vertexShader,f:THREE.ShaderLib.physical.fragmentShader},KEYS={},codeKey=(n,x)=>KEYS[n]||(KEYS[n]=(()=>{const s={uniforms:{},vertexShader:PROBE.v,fragmentShader:PROBE.f};x(s);const t=s.vertexShader+s.fragmentShader;let a=5381,b=52711;for(let i=0;i<t.length;i++){const c=t.charCodeAt(i);a=a*33^c;b=b*31+c|0}return'c'+(a>>>0).toString(36)+(b>>>0).toString(36)+t.length})());
function finish(m,nm,rg){const g=GLOW[nm],em=nm in EMIT,amt=DUST[nm]??(em?.08:1);const ex=s=>{Object.assign(s.uniforms,{uAmt:{value:amt},uBP,""")
sub('app.js',"uniform float uDustA,uTime,uBeat,uFG;","uniform float uDustA,uAmt,uTime,uBeat,uFG;")
sub('app.js',"d*uDustA*${amt.toFixed(2)}","d*uDustA*uAmt")
sub('app.js',"x.key='far'+nm+amt;","x.key=codeKey('far'+nm,x);")
sub('app.js',"ex.key='car'+nm+amt;","ex.key=codeKey('car'+nm,ex);")
sub('app.js',"},{key:'holo'}))","},{key:'holo'+(rg.far?1:0)}))")

# ---- app.js: sharpness. Phones get about 1.3 million pixels, up to 2 per point (was 1.25). Auto never goes below three quarters of the full size
sub('app.js',"let dprCap=low?1.25:1.75,","let dprCap=low?Math.min(2,Math.max(1.25,Math.sqrt(1.3e6/(innerWidth*innerHeight)))):1.75,")
sub('app.js',"const topDpr=()=>Math.min(devicePixelRatio||1,lite<0?2:dprCap);","const topDpr=()=>Math.min(devicePixelRatio||1,lite<0?2:dprCap);\n// the lowest Auto may go: 75% of full size, a little more on a screen with one pixel per point, where every step down shows\nconst floorDpr=()=>{const d=devicePixelRatio||1,t=Math.min(d,dprCap);return Math.min(t,Math.max(t*.75,Math.min(1,d)*.85))};")
sub('app.js',"CARS.some((c,i)=>jobs[i]&&!rigs[i]));if(q&&q<dpr&&(q<SOFT||lite<1)&&lite<LEAN&&!maxed){q=0;auto_.from=null;lighter();backs++}","!!behind||CARS.some((c,i)=>jobs[i]&&!rigs[i]),maxed?1:floorDpr());if(q<0||q&&q<dpr&&lite<1&&!maxed){q=0;if(!maxed&&lite<(auto_.far?LEAN:3)){auto_.from=null;lighter();backs++}}")
sub('app.js',"if(!maxed)level(LEAN)}","if(!maxed)level(Math.max(lite,3))}")
sub('app.js',"const LEAN=3,SOFT=1.05,","const LEAN=5,")
sub('app.js',"LOAD=n=>n>2?1.2:","LOAD=n=>n>2?[1.2,1.12,1.05][n-3]:")
sub('app.js',"// 1: two cars in detail, fire with fewer rays. 2: softer edges, far people simpler. 3: no reflections.","// 1: two cars in detail, fire with fewer rays. Then the resolution, down to floorDpr(). 2: softer edges, far people simpler. 3: no reflections. 4: no glow, simple wind dust. 5: no shadows.")
sub('app.js',"setQ('refl',n>2?0:1);","setQ('refl',n>2?0:1);setQ('glow',n>3?0:1);setQ('shad',n>4?0:1);")
sub('app.js',"while(lite<LEAN&&fit()<[.8,.7,.62][lite])lighter();","while(lite<3&&fit()<[.8,.75,.7][lite])lighter();")
sub('app.js',"dpr=max*clamp(fit(),.55,1);resize();","dpr=clamp(max*fit(),Math.min(max,floorDpr()),max);resize();")

# ---- app.js: loading
sub('app.js',"const prog=()=>{bar.style.transform=`scaleX(${clamp((got.g+got.w+got.m)/(sizes.g+sizes.w+sizes.m),0,1)})`};","""// the loading bar: each part of the start and its share. part: how much of it is done, 0 to 1. window.__load (index.html) shows the sum
const SHARE={models:62,shaders:30},DONE={};const part=(k,f)=>{DONE[k]=Math.max(DONE[k]||0,clamp(f,0,1));let n=4;for(const q in SHARE)n+=SHARE[q]*(DONE[q]||0);window.__load?.(n)};
const prog=()=>{if(!document.body.classList.contains('ready'))part('models',(got.g+got.w+got.m)/(sizes.g+sizes.w+sizes.m))};""")
sub('app.js',"load=$('#load'),bar=$('#bar'),sizes","load=$('#load'),sizes")
sub('app.js',"async function boot(){if(low)picSize(512);","let behind=1;const nap=t=>new Promise(r=>setTimeout(r,t));\nasync function boot(){pace.fast=true;if(low)picSize(512);")
sub('app.js',"mark('models read');","mark('models read');\n // the line is free while the shaders are built: fetch what comes next. It gets unpacked after the start\n ahead('models/crowd.json');for(const P of PIECES)ahead('models/art/'+(P.id+'_far')+'.json');ahead('models/people.json');")
sub('app.js'," resize();applyQ();applyTime();{const v=views(),b="," resize();applyQ();applyTime();autoHdr().catch(console.error);{const v=views(),b=")
sub('app.js',"await Promise.all([w0,...b,...pics])}\n mark('shaders asked');reflectDue=9;tick(0);reflect(true);reflectDue=4;mark('first picture');gauge();pace.ms=3;","await Promise.all([w0,...b,...pics])}\n mark('shaders asked');part('shaders',1);await nap(0);\n reflectDue=9;tick(0);reflect(true);reflectDue=4;mark('first picture');await nap(0);rehearse();if(want)try{snd.start();snd.set(false)}catch(e){console.error(e)}mark('rehearsed');await nap(0);gauge();pace.fast=false;pace.ms=3;window.__load?.(100);")
sub('app.js',"requestAnimationFrame(frame);setTimeout(autoHdr,1500);if(link.drive)","requestAnimationFrame(frame);if(!link.drive||!tour.on)hearHint();if(link.drive)")
sub('app.js',"art.load(foc);const lit=()=>fl.load('models/flame.json').then(()=>uFT.value=fl.sheet).catch(e=>{console.error(e);setTimeout(lit,30000)});lit();if(state.mode!='row')spread();queue();","""if(state.mode!='row')spread();
 // one thing after the other and in small bites, so that nothing here is felt while driving. Side by side it made the first 20 seconds stutter
 const lit=()=>fl.load('models/flame.json').then(()=>{uFT.value=fl.sheet;return fire0()}).catch(e=>{console.error(e);setTimeout(lit,30000)}),far=(async()=>{for(const f of[()=>art.load(foc),loadFar,lit,people,()=>life&&!/[?&]old\\b/.test(location.search)&&folk(life)]){try{await f()}catch(e){console.error(e)}mark('then')}behind=0})();queue(far);""")
sub('app.js',"catch(e=>console.error(e));people()}","""catch(e=>console.error(e))}
// Everything that is loaded gets drawn once, out of sight, with a little wheel dust: a phone finishes a shader the first time it draws with it, and that is a freeze if it happens while driving
// the three shaders of the fire, built before the first flame
const fire0=()=>Promise.all([prebuild(R,scene,[cam,fl.pass.rt],fl.mesh),...[[fl.pass.t,fl.pass.hist[0]],[fl.pass.q,comp.renderTarget1]].map(([q,t])=>prebuild(R,scene,[cam,t],q._mesh))]);
function rehearse(){const O=[],G=[],keepOut=o=>{let l=0;o.traverse(q=>l|=q.isLight?1:0);return l};kd.wheel(S.pos.x,S.pos.z,S.pos.x+.3,S.pos.z,0,0,.01,1,.016);tick(.016);
 const show=o=>{if(o==mud.mesh&&mud.wet<.01)return;if(!o.visible&&!o.isMesh&&keepOut(o))return;O.push([o,o.visible,o.frustumCulled]);o.visible=true;o.frustumCulled=false;if(o.isInstancedMesh&&!o.count){G.push([o,'count',0]);o.count=1}const g=o.geometry;if(g&&g.isInstancedBufferGeometry&&!g.instanceCount){G.push([g,'instanceCount',0]);g.instanceCount=1}for(const c of o.children)if(!c.isLight)show(c)};
 for(const o of scene.children)if(!o.isLight)show(o);try{key.shadow.needsUpdate=head.shadow.needsUpdate=neck.shadow.needsUpdate=true;comp.render();mir.draw(scene,cam,false,[])}finally{for(const[o,v,f]of O){o.visible=v;o.frustumCulled=f}for(const[o,k,v]of G)o[k]=v;key.shadow.needsUpdate=head.shadow.needsUpdate=neck.shadow.needsUpdate=true}}
// "Better with audio" in the middle of the picture. It pulses with the beat, then shrinks into the music icon. Not for someone who turned the sound off before
let hear=null;function hearHint(){if(!want||!song)return;const h=$('#hear');h.hidden=false;requestAnimationFrame(()=>h.classList.add('on'));const go=()=>{if(hear!=h)return;hear=null;clearTimeout(t);const a=h.getBoundingClientRect(),q=$('#trk'),b=q.getBoundingClientRect();if(calm||!b.width)h.classList.remove('on');else{h.style.transform=`translate(${b.left+b.width/2-a.left-a.width/2}px,${b.top+b.height/2-a.top-a.height/2}px) scale(.12)`;h.classList.add('fly');setTimeout(()=>q.classList.add('pop'),620);setTimeout(()=>q.classList.remove('pop'),1500)}setTimeout(()=>h.remove(),1400)},t=setTimeout(go,5500);hear=h;h.go=go;h.onclick=go}""")
sub('app.js',"async function people(){try{await new Promise(r=>setTimeout(r,1500));const{Life}","async function people(){try{const{Life}")
# the light cars' shaders are asked for one a frame, then waited for together
sub('app.js',"for(const r of c.rigs)if(r)for(const s of r.mesh){s.count=1;s.setMatrixAt(","const jobs=[];for(const r of c.rigs)if(r)for(const s of r.mesh){s.count=1;s.setMatrixAt(")
sub('app.js',"await Promise.all([prebuild(R,scene,views()[0],s)]);await next()}","jobs.push(prebuild(R,scene,views()[0],s));await next()}await Promise.all(jobs);")
# their shadows come one kind at a time: each needs a shader of its own, and four in one frame froze the page for a third of a second
sub('app.js',"await Promise.all(jobs);scene.add(l.group);","await Promise.all(jobs);const sh=[];l.group.traverse(o=>{if(o.castShadow){sh.push(o);o.castShadow=false}});scene.add(l.group);")
sub('app.js',"if(!/[?&]old\\b/.test(location.search))await folk(l)}catch","for(const o of sh){await next();await next();await next();o.castShadow=true}}catch")
sub('app.js',"async function queue(){await loadFar().catch(console.error);","async function queue(far){await far;")
sub('app.js',"window.__app.quick){camera(dt,t);return}","window.__app.quick){camera(dt,t);return}if(hear)hear.style.setProperty('--b',calm?0:Math.min(1,uBeat.value).toFixed(2));")
sub('app.js',"function setTour(v,leave){if(v==tour.on)return;if(v){","function setTour(v,leave){if(v==tour.on)return;if(v){if(hear){const h=hear;hear=null;h.remove()}")

# ---- index.html
HP='<svg viewBox="0 0 28 28" aria-hidden="true"><path d="M5 19v-4a9 9 0 0 1 18 0v4M5 17.500h2.500a1 1 0 0 1 1 1v5a1 1 0 0 1-1 1H6.500A1.500 1.500 0 0 1 5 23zM23 17.500h-2.500a1 1 0 0 0-1 1v5a1 1 0 0 0 1 1h1a1.500 1.500 0 0 0 1.500-1.500z"/></svg>'
sub('index.html','<p id="msg">&nbsp;</p><div><i id="bar"></i></div></div>','<p id="ldl"><span id="msg">&nbsp;</span><b id="pct">0%</b></p><div><i id="bar"></i></div><p id="hp">'+HP+'Better with audio</p></div>')
sub('index.html',"const L=['Securing tents','Picking up MOOP','Refilling generator','Digging up boots']","const L=['Securing tents','Picking up MOOP','Refilling generator','Digging up boots','Untangling EL wire','Icing the pickles','Charging the fur coat']")
sub('index.html',"// what is keeping us, a new line every moment while the page loads\n","""// how much is here, in percent. The code itself counts for the first few
{const b=document.querySelector('#bar'),t=document.querySelector('#pct');let to=1,at=0;const h=setInterval(()=>{if(to<4)to+=.12;at+=(to-at)*.22;if(to>=100&&at>99.4)at=100;b.style.transform='scaleX('+at/100+')';t.textContent=Math.round(at)+'%';if(at==100||document.body.classList.contains('failed'))clearInterval(h)},60);
window.__load=p=>{to=Math.max(to,Math.min(100,p));if(p>=100){at=100;b.style.transform='none';t.textContent='100%'}}}
// what is keeping us, a new line every moment while the page loads
""")
sub('index.html',"#msg{margin:8px 0 16px}#load div{height:4px;background:#fbf1e240;overflow:hidden;max-width:420px}#bar{display:block;height:100%;background:var(--hot);transform:scaleX(0);transform-origin:0 0}","#ldl{display:flex;justify-content:space-between;align-items:baseline;gap:16px;max-width:420px;margin:8px 0 10px}#pct{font-size:24px;font-variant-numeric:tabular-nums}.failed #pct,.failed #hp{display:none}#load div{height:6px;border-radius:6px;background:#fbf1e240;overflow:hidden;max-width:420px}#bar{display:block;height:100%;background:var(--hot);transform:scaleX(0);transform-origin:0 0}#hp{display:flex;align-items:center;gap:9px;margin:16px 0 0;font-weight:600}#load svg,#hear svg{width:24px;height:24px;flex:none;fill:none;stroke:currentColor;stroke-width:1.900;stroke-linecap:round;stroke-linejoin:round}\n#hear{position:fixed;left:0;right:0;top:26px;width:max-content;margin:auto;display:flex;align-items:center;gap:7px;padding:7px 14px 8px;border-radius:99px;background:#140b0752;font:600 17px/1.1 'Barlow Condensed',sans-serif;letter-spacing:.02em;text-shadow:0 1px 6px #140b0799;opacity:0;transition:opacity .7s;z-index:4}#hear.on{opacity:.82}#hear span{display:contents}#hear svg{width:18px;height:18px}#hear.on:not(.fly){scale:calc(1 + var(--b,0)*.035)}#hear.fly{opacity:0;transition:transform .8s cubic-bezier(.6,0,.3,1),opacity .3s .55s;pointer-events:none}@keyframes pop{35%{scale:1.45;color:#ffb27a;opacity:1}}#sun #trk.pop{animation:pop .8s ease-out}@media(max-width:600px) and (min-height:561px){#hear{top:60%}}")
sub('index.html','<div id="aud" role="status">','<button id="hear" hidden>'+HP+'Better with audio</button><div id="aud" role="status">')
for f,t in F.items():open(os.path.join(D,f),'w',encoding='utf-8').write(t)
print('done:',', '.join(sorted(F)))
