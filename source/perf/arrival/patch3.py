# python3 patch3.py <site folder ending in />: fast start and phone memory. Every replacement must match exactly once. Run it on a copy first.
import sys,re
D=sys.argv[1]
def P(f,L):
  s=open(D+f).read()
  for a,b in L:
    assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
  return s
a=open(D+'app.js').read()
def cut(s,a,b): # whole text from a up to b
  assert s.count(a)==1,(s.count(a),a);i=s.index(a);return s[i:s.index(b,i)]
boot=cut(a,"async function boot(){","\nfunction noiseTex()")
mid=cut(boot," nzT=noiseTex();","\n const[g,w]=") # everything that needs no model
tracks=boot[boot.index(" // the tracks each car left"):boot.index("tracks.flush();\n")+len("tracks.flush();")]
new="""// The start, in order of what is slow: downloads all begin at once (index.html already asked for the models), the ground, sky, dust and fire are made while those travel,
// and every shader is handed over before the first one is used, so the graphics driver can build them side by side.
const mark=n=>performance.mark(n);
async function boot(){sizes.g=PACK[CARS[first].file]||CARS[first].size;sizes.w=PACK['models/playa.json']||sizes.w;mark('boot');
 const A=glb(CARS[first].file,'g').then(b=>(mark('car here'),parse(b))),B=glb('models/playa.json','w').then(b=>(mark('playa here'),parse(b))),pics=[];const early=u=>{let ok;pics.push(new Promise(r=>ok=r));return TL.load(u,ok,undefined,()=>{console.error('missing '+u);ok()})};
 A.catch(()=>{});B.catch(()=>{});await next();const c1=early('tex/playa_c.webp'),c2=early('tex/playa_n.webp'),pf=early('tex/puff.webp');
"""+mid.replace("fl.load('models/flame.json').then(()=>uFT.value=fl.sheet).catch(console.error);","")+"""
 // an empty reflection of the right size, and the lamps, so that these shaders fit the finished scene
 carEnv=pm.fromCubemap(cubeRT.texture,carEnv);scene.add(head,neck,jarA,jarB,inside,cowl,flame);applyTime();mark('ground made');await next();const w0=prebuild(R,scene,views()[0],scene);
 const[g,w]=await Promise.all([A,B]);mark('models read');world=build(w,low);scene.add(world.group);rigs[first]=makeRig(g,CARS[first]);rigs[first].low=await lowest(rigs[first].body);for(const m of rigs[first].mats){m.envMap=carEnv.texture;m.envMapIntensity=scene.environmentIntensity*(1+.7*L.night)}park(first);rowF=state.sel=first;useRig(first);
"""+tracks+"""
 resize();applyQ();applyTime();{const v=views(),b=[prebuild(R,scene,v[0],scene),prebuild(R,scene,v[1],rig.root)];for(const[m,t]of[[kd.sim,kd.a],[kd.w,kd.out]]){kd.quad.material=m;b.push(prebuild(R,kd.sc,[kd.cam,t],kd.quad))}await Promise.all([w0,...b,...pics])}
 mark('shaders asked');reflectDue=9;tick(0);reflect(true);reflectDue=4;mark('first picture');gauge();pace.ms=3;caps[first].ready();sync();document.body.classList.add('ready');mark('ready');load.addEventListener('transitionend',()=>load.remove());requestAnimationFrame(frame);
 // the rest arrives behind the picture
 """+"FIRE_LOAD;queue()}"
a=a.replace(boot,new)
m=re.search(r"fl\.load\('models/flame\.json'\)\.then\(\(\)=>uFT\.value=fl\.sheet\)\.catch\(console\.error\)",mid)
assert m,'fire line';a=a.replace("FIRE_LOAD",m.group(0))
open(D+'app.js','w').write(a)
s=P('app.js',[
("async function bin(u,k){","PLACEHOLDER_BIN"),
])
i=s.index("PLACEHOLDER_BIN");j=s.index("// the two cameras that look at cars",i)
s=s[:i]+"""// packed sizes in bytes, for the loading bars
const PACK={'models/axolotl.json':2809195,'models/baaahs.json':2811856,'models/el-pulpo-magnifico.json':2833257,'models/el-pulpo-mecanico.json':3818107,'models/ghost.json':2671932,'models/golden-mean.json':1546028,'models/la-contessa.json':2353139,'models/lucy-escargo.json':2678997,'models/mayan-warrior-galaxyer.json':2473929,'models/mayan-warrior.json':3075879,'models/mister-fusion.json':2790563,'models/neverwas-haul.json':3677269,'models/playa.json':1289284,'models/retroman.json':2525296,'models/robot-heart.json':3772142,'models/sepia-lux.json':2629397};
const glb=(u,k)=>model(u,n=>{got[k]=n;prog()});
"""+s[j:]
s=s.replace("GL=new GLTFLoader(),parse=b=>GL.parseAsync(b,'');","GL=new GLTFLoader(),dec=MeshoptDecoder.ready.then(()=>MeshoptDecoder,()=>import('https://cdn.jsdelivr.net/npm/meshoptimizer@1.3.0/meshopt_decoder_reference.js').then(m=>m.MeshoptDecoder)),parse=async b=>{GL.setMeshoptDecoder(await dec);const g=await GL.parseAsync(b,'');return low?shrink(g,512):g};")
open(D+'app.js','w').write(s)
s=P('app.js',[
("import {pace,unpack,lowest,warm,prebuild} from './load.js';","import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';\nimport {pace,next,model,shrink,unload,lowest,warm,prebuild} from './load.js';"),
("got[k]/c.size*100","got[k]/(PACK[c.file]||c.size)*100"),
("async function queue(){for(;;){","""// a phone keeps the car in use, the one it chases and the few nearest; the others give their memory back and load again when wanted
const KEEP=4;function trim(){const f=state.sel,p=C.pal?CARS.findIndex(c=>c.pal&&c!=C):-1,L=Object.keys(rigs).map(Number).filter(i=>rigs[i]!=rig&&i!=f&&i!=pend&&i!=p&&!inl.some(q=>q.r==rigs[i])).sort((a,b)=>Math.abs(b-f)-Math.abs(a-f));let n=Object.keys(rigs).length;for(const i of L){if(n--<=KEEP)break;if(Math.abs(i-f)<2)continue;const r=rigs[i];delete rigs[i];delete jobs[i];unload(r);caps[i].idle?.()}}
async function queue(){for(;;){if(low)trim();"""),
])
open(D+'app.js','w').write(s)

h=open(D+'index.html').read()
def R_(a,b):
  global h
  assert h.count(a)==1,(h.count(a),a);h=h.replace(a,b)
R_('<link rel="stylesheet" href="https://fonts.googleapis.com','<meta name="models" content="json"><link rel="preload" as="fetch" crossorigin href="models/golden-mean.json"><link rel="preload" as="fetch" crossorigin href="models/playa.json">\n<link rel="stylesheet" media="print" onload="this.media=\'all\'" href="https://fonts.googleapis.com')
R_('url(poster.jpg)','url(poster.webp)')
import os
js=[f for f in sorted(os.listdir(D)) if f.endswith('.js') and f!='hdr.js']
T='https://cdn.jsdelivr.net/npm/three@0.186.1/'
R_('<script type="module" src="app.js"></script>',''.join(f'<link rel="modulepreload" href="{f}">' for f in js)+''.join(f'<link rel="modulepreload" href="{T}{f}">' for f in ['build/three.module.js','build/three.core.js'])+'\n<script type="module" src="app.js"></script>')
open(D+'index.html','w').write(h)
