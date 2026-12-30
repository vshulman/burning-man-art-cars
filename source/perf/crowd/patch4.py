# python3 patch4.py <site>/ : shared car pictures and the light far-away cars. Run once, on a copy first. Every replacement must match exactly once.
import sys,json,os
D=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));J=json.load(open(H+'/list.json'))
F={f:open(D+f).read() for f in('app.js','load.js','glow.js','index.html')}
def R(f,a,b):
  assert F[f].count(a)==1,(f,F[f].count(a),a[:100]);F[f]=F[f].replace(a,b)
import re
# ---- shared pictures
R('load.js',"// phones: pictures at half the size","""// Pictures that several cars use are files of their own, fetched and sent to the graphics card once. PICS: which ones each car needs
export const PICS="""+json.dumps(J['LIST'],separators=(',',':')).replace('"',"'")+""";
const PC={};let picMax=0;export const picSize=n=>picMax=n;
export const pic=n=>PC[n]||(PC[n]=(async()=>{const r=await fetch('tex/cars/'+n+'.webp');if(!r.ok)throw Error(n+' '+r.status);const b=await r.blob(),o={premultiplyAlpha:'none',colorSpaceConversion:'none'};let m=await createImageBitmap(b,o);if(picMax&&m.width>picMax){const s=await createImageBitmap(m,{...o,resizeWidth:picMax,resizeHeight:Math.max(1,Math.round(picMax*m.height/m.width)),resizeQuality:'high'}).catch(()=>null);if(s){m.close();m=s}}
 const t=new THREE.Texture(m);t.name=n;t.flipY=false;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.userData.shared=1;t.needsUpdate=true;return t})().catch(e=>{delete PC[n];throw e}));
export const picPlugin=p=>({name:'shared_pictures',loadTexture(i){const u=p.json.images[p.json.textures[i].source]?.uri;return u?pic(u.replace('.webp','')):null}});
// phones: pictures at half the size""")
R('load.js',"if(v&&v.isTexture&&k!='envMap')X.add(v)","if(v&&v.isTexture&&k!='envMap'&&!v.userData.shared)X.add(v)")
R('app.js',"GL=new GLTFLoader(),","GL=new GLTFLoader().register(picPlugin),")
R('app.js',"import {pace,next,","import {Crowd,FAR_LAYER,farVertex} from './crowd.js';\nimport {pic,picPlugin,picSize,PICS,pace,next,")
R('app.js',"async function boot(){","async function boot(){if(low)picSize(512);for(const n of PICS[CARS[first].id]||[])pic(n).catch(()=>{});")
a=F['app.js']
for k,v in J['SIZE'].items():
  a,n=re.subn(r"('models/"+re.escape(k)+r"\.json':)\d+",lambda m:m[1]+str(v),a);assert n==1,k
F['app.js']=a
# ---- far cars. The part of makeRig that dresses one mesh becomes a function of its own
R('app.js'," g.scene.traverse(o=>{by[o.name]=o;if(!o.isMesh)return;o.layers.set(1);o.castShadow=o.receiveShadow=true;let m=o.material;"," g.scene.traverse(o=>{by[o.name]=o;if(o.isMesh)dress(o,r,seen)});\nREST_")
a=F['app.js'];i=a.index("\nREST_");j=a.index("finish(m,nm,r);o.material=seen[nm]=m;r.mats.push(m)});",i);e=j+len("finish(m,nm,r);o.material=seen[nm]=m;r.mats.push(m)});")
body=a[i+6:e-2];a=a[:i]+a[e:]
k=a.index("function makeRig(g,c){")
a=a[:k]+"function dress(o,r,seen){const c=r.c;o.layers.set(1);o.castShadow=o.receiveShadow=true;let m=o.material;"+body+"\n"+a[k:]
F['app.js']=a
R('app.js',"  finish(m,nm,r);o.material=seen[nm]=m;r.mats.push(m)}","  if(nm=='far'){m.side=THREE.DoubleSide;m.roughness=m.metalness=1}finish(m,nm,r);o.material=seen[nm]=m;r.mats.push(m)}")
R('app.js',"ex.key='car'+nm+amt;return haze(m,ex)}","""if(rg.far){const o=ex,x=s=>{o(s);s.vertexShader=farVertex(s.vertexShader);if(nm=='far')s.fragmentShader=s.fragmentShader.replace('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\\nroughnessFactor=vEU.x;metalnessFactor=vEU.y;')};x.key='far'+nm+amt;return haze(m,x)}ex.key='car'+nm+amt;return haze(m,ex)}""")
R('app.js',"cam.layers.enable(1);","cam.layers.enable(1);cam.layers.enable(FAR_LAYER);")
R('glow.js',"(all?3:2)","(all?11:2)")
# lights and reflections reach the far cars too
R('app.js'," for(const k in rigs){const r=rigs[k],on=r==rig,N="," for(const r of every()){const on=r==rig,N=")
R('app.js',"carEnv=pm.fromCubemap(cubeRT.texture,carEnv);for(const k in rigs)for(const m of rigs[k].mats){","carEnv=pm.fromCubemap(cubeRT.texture,carEnv);for(const r of every())for(const m of r.mats){")
R('app.js',"const jobs={},bad={}","""// ---- the light cars. extra: more copies can be put here, [{i,x,z,h}], i is the number in CARS; they are drawn from the next frame on
let farCars=null;const extra=[],every=()=>farCars?[...Object.values(rigs),...farCars.rigs.filter(Boolean)]:Object.values(rigs);
async function loadFar(){const g=await parse(await model('models/crowd.json')),c=new Crowd(g,CARS,dress,low?4:12);for(const r of c.rigs)if(r){const a=r.c.rig.neck;if(typeof a[2]!='string')r.uKL.value.set(a[2][0]+(r.c.k>1.2?r.c.wb*.25:0),a[2][1]+.4,a[2][2],0);else r.uKL.value.set(0,r.c.ty||2,0,0);for(const m of r.mats){m.envMap=carEnv.texture;m.envMapIntensity=scene.environmentIntensity*(1+.7*L.night)}}
 // build its shaders and send its shapes before anything shows
 for(const r of c.rigs)if(r)for(const s of r.mesh){s.count=1;s.setMatrixAt(0,new THREE.Matrix4().makeTranslation(0,-60,0));await Promise.all([prebuild(R,scene,views()[0],s)]);await next()}
 for(const r of c.rigs)if(r)for(const s of r.mesh)s.visible=false;scene.add(c.root);for(const r of c.rigs)if(r)for(const s of r.mesh){s.visible=true;await next();s.visible=false}farCars=c;setCarLights()}
// detailed cars: the one in use and the nearest ones, no farther than NEAR metres; every other car shows its light version
const NEAR=low?26:44;
// gh: a car that isn't loaded (yet, or any more on a phone) still has a place and drives around; its light version is what you see
const gh=CARS.map((c,i)=>({c,...SLOT[i],wheels:{},root:{visible:false,position:new THREE.Vector3(),rotation:{y:0}}})),gput=(q,o)=>{q.x=o.x;q.z=o.z;q.h=o.h};
const everyCar=()=>{if(!farCars)return rigs;const o={};CARS.forEach((c,i)=>{if(rigs[i]){gput(gh[i],rigs[i]);o[i]=rigs[i]}else if(i!=state.sel&&i!=pend)o[i]=gh[i]});return o};
const jobs={},bad={}""")
R('app.js',"a.forEach(([d,r],i)=>r.root.visible=i<n&&!(r.tuck&&tucked(r)))}","""const row=state.mode=='row',m=low?2:3;a.forEach(([d,r],i)=>{const t=r.tuck&&tucked(r),far=farCars&&r!=rig&&(row?d>m:d>(NEAR*(r.root.visible?1.12:1))**2);r.root.visible=i<n&&!far&&!t;r.hid=t;r.lit=r.root.visible;const f=r!=rig&&!row&&d>(low?15:26)**2?FAR_LAYER:1;if(r.root.visible&&(r.lay||1)!=f){r.lay=f;r.root.traverse(o=>o.isMesh&&o.layers.set(f))}});
 if(farCars){farCars.begin();CARS.forEach((c,i)=>{const r=rigs[i];if(r?r.root.visible||r.hid||r==rig:i==state.sel&&state.mode!='row')return;const q=r||gh[i];if(Math.hypot(q.x-S.pos.x,q.z-S.pos.z)<c.hit+C.hit&&!row)return;farCars.add(i,q.x,q.z,q.h);if(r)r.lit=true;const f=farCars.rigs[i];if(f)f.uBeat.value=r?r.uBeat.value:uBeat.value*.6});for(const q of extra)farCars.add(q.i,q.x,q.z,q.h);farCars.end()}}""")
# (a detailed car more than 26 m away leaves the reflection on dry ground: layer 1 is what the ground mirrors)
# light on the ground, the shade under a car and its lasers don't care which version is showing
R('app.js',"Object.values(rigs).filter(r=>r.root.visible).map(r=>{const p=r.root.position;","Object.values(rigs).filter(r=>r.lit).map(r=>{const p=r.root.position;")
R('app.js',"if(!on||!r.root.visible||dusk<.01)continue;","if(!on||!r.lit||dusk<.01)continue;")
a='m.visible=vis>.3&&r.root.visible&&';assert F['app.js'].count(a) in(1,2);F['app.js']=F['app.js'].replace(a,'m.visible=vis>.3&&r.lit&&')
F['app.js']=F['app.js'].replace('root:r.root.visible,show:r.root.visible&&','root:r.root.visible,show:r.lit&&') # the new Mayan Warrior's light show
R('app.js',"if(!r.c.song||!r.root.visible&&r!=rig)continue;","if(!r.c.song||!r.lit&&r!=rig)continue;")
# cars that aren't loaded drive around too, block the way, and a car that finishes loading takes over from its light version where that is
R('app.js',"const tctx={get rigs(){return rigs}","const tctx={get rigs(){return everyCar()}")
R('app.js',"o=world.solid.slice();for(const k in rigs){const r=rigs[k];if(r==rig)continue;","o=world.solid.slice(),A=traffic.on?everyCar():rigs;for(const k in A){const r=A[k];if(r==rig)continue;")
R('app.js',"traffic.stop();for(const k in rigs)","traffic.stop();gh.forEach((q,i)=>gput(q,SLOT[i]));for(const k in rigs)")
R('app.js',"function join(i){const r=rigs[i];","function join(i){const r=rigs[i];if(farCars&&gh[i]){gput(r,gh[i]);settle(r);return}")
R('app.js',"['cars','Cars shown',","['cars','Cars in full detail',")
# phones: while driving, the nearest cars get loaded, not the neighbours in the row
R('app.js',"const KEEP=4;function trim(){","const KEEP=5,away=i=>Math.hypot(gh[i].x-S.pos.x,gh[i].z-S.pos.z),wants=i=>{if(state.mode!='drive'||!farCars||away(i)>40)return false;const L=Object.keys(rigs).map(Number).filter(k=>rigs[k]!=rig&&Math.abs(k-state.sel)>1);return Object.keys(rigs).length<KEEP||L.some(k=>away(k)>away(i)+15)};function trim(){")
R('app.js',".sort((a,b)=>Math.abs(b-f)-Math.abs(a-f));let n=",".sort((a,b)=>state.mode=='drive'&&farCars?away(b)-away(a):Math.abs(b-f)-Math.abs(a-f));let n=")
R('app.js',"(!low||Math.abs(i-f)<2)","(!low||Math.abs(i-f)<2||wants(i))")
R('app.js',"i=>Math.hypot(SLOT[i].x-S.pos.x,SLOT[i].z-S.pos.z)","away")
# a car whose light version already stands in its place is swapped in, not rolled in
R('app.js',"if(!calm&&(state.mode=='row'?Math.abs(i-rowF)<2.2:pend!=i&&state.sel!=i)){","if(!calm&&!farCars&&(state.mode=='row'?Math.abs(i-rowF)<2.2:pend!=i&&state.sel!=i)){")
R('app.js',"async function queue(){for(;;){","async function queue(){await loadFar().catch(console.error);for(;;){")
R('app.js',"Object.assign(window.__app,{","Object.assign(window.__app,{extra,")
R('index.html','<link rel="modulepreload" href="flame.js">','<link rel="modulepreload" href="crowd.js"><link rel="modulepreload" href="flame.js">')
for f in F: open(D+f,'w').write(F[f])
