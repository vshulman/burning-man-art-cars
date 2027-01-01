# install.py <site>: Big Imagination's 747 as a parked art piece. Before patch-size.py. Stops before writing anything if a line has moved
import sys,os,shutil
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/';F={}
if os.path.exists(S+'size.js'): sys.exit('patch-size.py has run already: install this before it')
if "'jumbo-747'" in open(S+'cars.js',encoding='utf8').read(): sys.exit('this site has the 747 as a car: start from a version without it')
def R(f,*ab):
    s=F.get(f) or open(S+f,encoding='utf8').read()
    for a,b in ab: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    F[f]=s
PIECE=open(H+'piece.txt',encoding='utf8').read().rstrip('\n')
R('art.js',('export const PIECES=[\n','export const PIECES=[\n'+PIECE+'\n'),
 ("async part(P,to,file){const g=await this.parse(await this.model('models/art/'+file+'.json')),L=g.scene.children.slice();for(const o of L){",
  "async part(P,to,file){const g=await this.parse(await this.model('models/art/'+file+'.json')),L=P.own?await this.plane[to==P.far?'far':'near'](g,to):g.scene.children.slice();if(P.own){if(to==P.far)for(const o of L)to.add(o)}else for(const o of L){"),
 ("drop(P){P.has=0;","drop(P){if(P.own)this.plane.drop();P.has=0;"),
 ("for(const h of P.hit){const[x,z]=wx(h[0],h[1]);this.world.solid.push([x,z,h[2]*sz])}","for(const h of P.hit){const[x,z]=wx(h[0],h[1]);(h[3]?this.world.roof||(this.world.roof=[]):this.world.solid).push([x,z,h[2]*sz,h[3]])}"),
 ("// hit: circles cars bump into, x, z, radius, before turning.","// hit: circles cars bump into, x, z, radius, before turning. A fourth number: only cars taller than that.\n// own: drawn with the cars' materials (park.js)."))
R('app.js',("import {Art,PIECES} from './art.js';","import {Art,PIECES} from './art.js';\nimport {makePlane} from './park.js';"),
 ("art=new Art({","art=new Art({plane,"),
 ("const extra=[],every=()=>farCars?[...Object.values(rigs),...farCars.rigs.filter(Boolean)]:Object.values(rigs);",
  "const extra=[],every=()=>farCars?[...Object.values(rigs),...farCars.rigs.filter(Boolean),...plane.rigs]:[...Object.values(rigs),...plane.rigs];\n// the parked 747 is lit like a car\nconst plane=makePlane({dress,makeRig,env(r){if(carEnv)for(const m of r.mats){m.envMap=carEnv.texture;m.envMapIntensity=scene.environmentIntensity*(1+.7*L.night)}requestAnimationFrame(()=>setCarLights())}});\nfunction planeGlow(){const A=plane.rigs;if(!A.length)return;n2Tick(shared.uTime.value,A.map(r=>r.c),A,null,{});for(const r of A)r.uBeat.value=uBeat.value*.6;const g=A[0].tint;for(const r of A)r.uKC.value.setRGB(g[0]*.16,g[1]*.16,g[2]*.16);const r=A[0],p=r.at.parent.position,h=r.at.parent.rotation.y,dusk=ss(sunAt(state.t).el,6,-3);if(dusk<.01||Math.hypot(p.x-cam.position.x,p.z-cam.position.z)>420)return;const cs=Math.cos(h)*18,sn=Math.sin(h)*18;GL_.side(p.x-cs,p.z+sn,p.x+cs,p.z-sn,3.2,2.4,r.tint,(L.night+.12*(1-L.night)*dusk)*.61*(1+r.uBeat.value*.55))}"),
 ("function carGlow(){","function carGlow(){planeGlow();"),)
# the glow and the shade under its belly, which the ground draws for the four nearest cars. up: how high the belly is; 0 for every car
R('app.js',("return[(p.x-cam.position.x)**2+(p.z-cam.position.z)**2,r]}).sort(","return[(p.x-cam.position.x)**2+(p.z-cam.position.z)**2,r]}).concat(planeSpot()).sort("),('u.uBox.value[i].set(...c.box);','u.uBox.value[i].set(...c.box,c.up||0);'),
 ("function planeGlow(){","const PS_={c:{wb:26.6,up:3.4,box:[0,17.5,1.1]},root:{position:new V3(),rotation:{y:0}},wheels:{FL:{position:{z:.45}}},und:[0,0,0]},planeSpot=()=>{if(!plane.rigs.length)return[];const G=plane.rigs[0].at.parent,d=(G.position.x-cam.position.x)**2+(G.position.z-cam.position.z)**2;if(d>160*160)return[];PS_.root.position.copy(G.position);PS_.root.rotation.y=G.rotation.y;PS_.und=(plane.rigs[0].und||PS_.und).map(x=>x*.62);return[[Math.min(d,G.position.distanceToSquared(foc)),PS_]]};\nfunction planeGlow(){"))
R('world.js',('()=>new THREE.Vector3(-.35,1.55,.52)','()=>new THREE.Vector4(-.35,1.55,.52,0)'),('uniform vec3 uBox[','uniform vec4 uBox['),('if(dot(q,q)>420.)continue;','if(dot(q,q)>420.+uBox[i].w*500.)continue;'),('float bb=dot(bx,bx);occ=max(occ,exp(-bb*5.5));','float bb=dot(bx,bx),bh=1.+uBox[i].w*uBox[i].w*.9;occ=max(occ,exp(-bb*5.5/bh)/(1.+.35*uBox[i].w));'),('under+=uUnder[i]*exp(-bb*2.2)','under+=uUnder[i]*exp(-bb*2.2/bh)'),('*(.55+.45*sin(cp.x*2.+1.))','*(.55+(uBox[i].w>0.?.0:.45)*sin(cp.x*2.+1.))'))
# only cars taller than the belly or the wings bump into those. The collision package (showcase/collisions) does this itself, and goes in first
if 'export const around=' not in open(S+'traffic.js',encoding='utf8').read():
    R('app.js',("const solids=()=>{const o=world.solid.slice()","const solids=()=>{const o=world.roof?world.solid.concat(world.roof.filter(q=>C.tall>q[3])):world.solid.slice()"))
    R('traffic.js',("for(const[x,z,q]of w.solid)dodge","const roof=w.roof?w.roof.filter(q=>X.tall>q[3]):[];for(const[x,z,q]of roof)dodge(x,z,q+X.hit,9);for(const[x,z,q]of w.solid)dodge"),
 ("if(a.v){for(const[x,z,q]of w.solid)if","if(a.v){if(w.roof)for(const[x,z,q,t]of w.roof)if(X.tall>t)push(x,z,q+X.hit);for(const[x,z,q]of w.solid)if"))
# the lights of the 747 in nextcars.js
old=open(H+'nextcars-before.js',encoding='utf8').read()
if open(S+'nextcars.js',encoding='utf8').read()!=old: sys.exit('nextcars.js has changed: merge everything with "jet" or "jumbo" in it by hand')
for f,s in F.items(): open(S+f,'w',encoding='utf8').write(s)
for a,b in(('nextcars.js','nextcars.js'),('park.js','park.js'),('big-imagination-747.json','models/art/big-imagination-747.json'),('big-imagination-747_far.json','models/art/big-imagination-747_far.json'),('big-imagination-747.webp','art-cards/big-imagination-747.webp')):
    if os.path.exists(H+a): shutil.copy(H+a,S+b)
print('installed')
