# python3 install.py <site folder> : adds the sparkle ponies, once. Writes nothing if a line is not as expected.
import sys,os,shutil
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));T={f:open(S+'/'+f,encoding='utf8').read() for f in('people.js','night.js','lying.js','app.js')}
if 'ponies.js' in T['app.js']:sys.exit('already installed')
def r(f,x,y,n=1):
    if T[f].count(x)!=n:sys.exit(f'{f}: expected {n}, found {T[f].count(x)}: {x}')
    T[f]=T[f].replace(x,y)
p=lambda x,y,n=1:r('people.js',x,y,n)
p("import{Fans,","import{PV,PF,PONIES}from'./ponies.js';\nimport{Fans,")
# room for their movement, filled in when they arrive
p("this.base=np*r;const rows=np*r,","this.base=(np+PONIES)*r;const rows=this.base,")
p("const q=new Q(),qs=Array.from({length:NB},()=>new Q()),jp=Array.from({length:NB},()=>new V()),at=new V();\n  for(let pi=0;pi<np;pi++){const p=H.people[pi],RE=","for(let pi=0;pi<np;pi++)await this.play(H.people[pi],pi);\n  this.tex=@@\n }\n async play(p,pi){const qs=Array.from({length:NB},()=>new Q()),jp=Array.from({length:NB},()=>new V()),at=new V();{const RE=")
q=T['people.js'];a=q.index("  this.tex=new THREE.DataTexture(");b=q.index("\n",a);t=q[a+len("  this.tex="):b];assert t.endswith("needsUpdate=true}")
q=q[:a]+"  if(this.tex){const a=Math.floor(pi*this.fr/this.tw),b=Math.ceil((pi+1)*this.fr/this.tw);if(this.up)for(let y=a;y<b;y++)this.tex.addUpdateRange(y*W*4,W*4);this.tex.onUpdate=()=>{this.up=1};this.tex.needsUpdate=true}}"+q[b:];T['people.js']=q.replace("this.tex=@@\n }","this.tex="+t)
# shapes: their own file, one more block of numbers for each person (mane and tail)
p("const L=p.lod[l],b=this.b,D=this.D,g=","const L=p.lod[l],b=p._b||this.b,D=p._b?p._D:this.D,PO=p.pony,ST=PO?32:28,g=")
p("new Float32Array(max*28),28)","new Float32Array(max*ST),ST)")
p("for(let i=0;i<7;i++)g.setAttribute('i'+i","for(let i=0;i<ST/4;i++)g.setAttribute('i'+i")
p("m=new THREE.Mesh(g,this.look(T,l,pi)),box","m=new THREE.Mesh(g,this.look(T,l,pi,p)),box")
p("m.customDepthMaterial=this.depth(l,T,pi);","m._st=ST;m.customDepthMaterial=this.depth(l,T,pi,PO);")
p(" vs(l){return`"," vs(l,PO){return`${PO?PV.decl:''}")
p(" grip();vec3 p="," grip();${PO?PV.pose:''}vec3 p=")
p("${l==2?'.016':'.034*aY'}","${l==2?'.016':PO?'.050*aY':'.034*aY'}")
p(" look(T,l,pi){"," look(T,l,pi,po){const PO=po&&po.pony;");p("src=this.vs(l);const ex","src=this.vs(l,PO);const ex")
p("...this.hold(pi),...FAN_U});","...this.hold(pi),...FAN_U,...(PO?{uUm:{value:po.uvm}}:{})});")
p(" depth(l,T,pi){"," depth(l,T,pi,PO){");p("src=this.vs(l);m.onBeforeCompile","src=this.vs(l,PO);m.onBeforeCompile")
p("()=>'folkD'+l","()=>'folkD'+l+(PO?'q':'')")
p("ex.key='folk'+l+(this.o.low?'p':'');","ex.key='folk'+l+(this.o.low?'p':'')+(PO?'q':'');if(PO){const e0=ex,k=ex.key,w=s=>{e0(s);pony(s)};w.key=k;return this.o.haze(m,w)}")
p("export async function loadFolk","""// sequins, mirror tiles, foil (ponies.js) go into the same shader
function pony(s){const f=(a,b)=>{if(!s.fragmentShader.includes(a))throw Error('pony '+a);s.fragmentShader=s.fragmentShader.replace(a,b)};
 f('#include <map_pars_fragment>','#include <map_pars_fragment>\\n'+PF.decl);f('vMapUv*560.','vMapUv*uUm*300.');f('#include <color_fragment>','#include <color_fragment>\\n'+PF.color);f('#include <metalnessmap_fragment>','#include <metalnessmap_fragment>\\n'+PF.rough+PF.metal);f('#include <clearcoat_normal_fragment_begin>',PF.normal+'\\n#include <clearcoat_normal_fragment_begin>');f('if(vFn>=0){vec3 E',PF.glow+'if(vFn>=0){vec3 E')}
export async function loadFolk""")
p("const A=m.geometry._b.array,o=i*28,","const Z=m._st,A=m.geometry._b.array,o=i*Z,")
p("A[o+23]=a.glow;","A[o+23]=a.glow;if(Z==32){const w=a.sw;for(let k=0;k<4;k++)A[o+28+k]=w?w[k]:0}")
p("const A=p[0],B=p[1],k=","const A=p[0],B=p[1],Z=A._st,k=");p("subarray(0,k*28),B._n*28)","subarray(0,k*Z),B._n*Z)");p("a.addUpdateRange(0,n*28)","a.addUpdateRange(0,n*Z)")
# nobody of the people who lie at Paraluna is one of them
l=lambda x,y:r('lying.js',x,y)
l("all=n.map((_,i)=>i),long","all=n.map((_,i)=>i).filter(i=>!n[i].pony),long")
n=lambda x,y:r('night.js',x,y)
n('pi=void 0;this.pl=void 0;','pi=void 0;this.po=void 0;this.pn=void 0;this.sg_=void 0;this.pl=void 0;')
# who: three friends who always walk together, and one in eight of the others. They change clothes while nobody looks
n("if(!c0)a.suit=j;","if(!c0)a.suit=j;else if(c0==1)a.po=[1,5,4][j]+.5;");n("const m=c?Math.min(n.walk-c,pick([1,2,2,3,4])):3;","const m=c0<2?Math.min(n.walk-c,3):Math.min(n.walk-c,pick([1,2,2,3,4]));")
n("if(a.an){this.handle(a,dt);","if(a.po===undefined)a.po=a.suit==null&&!a.totem&&(a.k=='ride'||a.k=='dance'||a.k=='walk')&&a.i%8==5?1+Math.floor(a.i/8)%5:0;if(a.po&&!a.pn&&this.folk&&this.folk.ponies&&(a.pi==null||a.fade<=.01||!this.sees(a.x,a.z,e)&&(a.R||99)>7)){a.pn=1;a.pi=a.kind=a.pr=a.lr=null}if(a.an){this.handle(a,dt);")
n("ok=n.map((p,i)=>i).filter(i=>a.fan?","ok=n.map((p,i)=>i).filter(i=>n[i].pony?false:a.fan?")
n("a.cf=rnd()*60;a.rate=.92+rnd()*.16}","a.cf=rnd()*60;a.rate=.92+rnd()*.16;if(a.pn){d.push(a.pi);let k=Math.floor(a.po)-1;if(a.po%1==0){let bs=99;for(let t=0;t<5;t++){const q=(a.po-1+t)%5;if(q==3&&a.k=='ride')continue;let c=0;for(const b of this.a)if(b!==a&&b.pn&&b.pi===F.ponies.at+q)c+=Math.hypot(b.x-a.x,b.z-a.z)<30?4:1;if(c<bs){bs=c;k=q}}}a.pi=F.ponies.at+k;a.lit=1;a.tint=[1,1,1]}}")
n("const at=a.pi*F.fr;a.r0=at+r0;","const at=a.pi*F.fr,sw=a.pn?F.ponies.swing(a,dt):null;a.r0=at+r0;");n("a:a.k=='ride'" if 0 else "j:a.k=='ride'?a:null,","sw,j:a.k=='ride'?a:null,")
a_=lambda x,y:r('app.js',x,y)
a_("root_.folk(f.mesh.flat());costumes(l,f)}","root_.folk(f.mesh.flat());costumes(l,f).then(()=>ponies(l,f))}\n// ---- sparkle ponies, after the costumes\nasync function ponies(l,f){try{await next();while(pace.rest)await nap(250);const{loadPonies}=await import('./ponies.js'),c=await loadPonies(f),M=c.meshes;for(const m of M)for(const x of views()){await prebuild(R,scene,x,m);await next()}for(const o of c.list)for(const t of[o.m[0].material.map,o.m[0].material.normalMap]){R.initTexture(t);await next()}const g=new THREE.Group();g.add(...M);await prepare(g,1);for(const m of M){m.visible=false;m.userData.first=1}root_.folk(M);c.enter();folkMore?.()}catch(e){console.error(e)}}")
T['app.js']=T['app.js'].replace("folkMore?.()","0")
for f in T:open(S+'/'+f,'w',encoding='utf8').write(T[f])
for f in os.listdir(H+'/tex/people'):shutil.copy(H+'/tex/people/'+f,S+'/tex/people/'+f)
shutil.copy(H+'/models/ponies.json',S+'/models/ponies.json');shutil.copy(H+'/ponies.js',S+'/ponies.js');print('installed: ponies.js, models/ponies.json, 10 pictures; people.js, night.js, lying.js, app.js')
