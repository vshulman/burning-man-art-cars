# python3 add.py <site folder>: the Sleeping Fox takes the place of the lattice spire at 12:00. Run once, BEFORE playa-size/patch-size.py. Writes nothing if something doesn't fit
import sys,os,json
S=sys.argv[1].rstrip('/');here=os.path.dirname(os.path.abspath(__file__));T={}
def rep(f,a,b,n=1):
    t=T.get(f) or open(S+'/'+f,encoding='utf8').read()
    if t.count(a)!=n:sys.exit(f'{f} does not fit ({t.count(a)}): '+a[:90])
    T[f]=t.replace(a,b)
if "id:'sleeping-fox'" in open(S+'/art.js',encoding='utf8').read():sys.exit('already in')
if os.path.exists(S+'/size.js'):sys.exit('this copy already has the larger playa: install before patch-size.py')
A='art.js'
rep(A,"export const PIECES=[\n","export const PIECES=[\n"+open(here+'/piece.txt',encoding='utf8').read().rstrip()+"\n")
rep(A,'const SURF={','const SURF={foxwood:[0,.12,.16,2.9],')
rep(A,"SURF[P.hq[i]]","SURF[P.fox?'foxwood':P.hq[i]]")
rep(A,"const HEAD='varying vec4 vPk;",open(here+'/fox-shader.js',encoding='utf8').read().rstrip()+"\nconst HEAD='varying vec4 vPk;")
rep(A,"   // lit from inside: lotus petals, folded mushrooms, balloon cloth\n","   if(U.fox&&(kind=='solid'||kind=='hq')){f=foxLit(f,kind=='hq');if(kind=='hq')s.vertexShader='invariant gl_Position;\\n'+s.vertexShader}\n   // lit from inside: lotus petals, folded mushrooms, balloon cloth\n")
rep(A,"...(P.or?{or:P.or}:{}),","...(P.or?{or:P.or}:{}),...(P.fox?{fox:1,uFox:{value:new THREE.Vector4(P.x,P.z,Math.cos(P.r),Math.sin(P.r))}}:{}),")
rep(A,"+(U.mz?'mz':'')","+(U.mz?'mz':'')+(U.fox?'fox':'')")
rep(A,"if(P.mz)this.sea(P);","if(P.mz)this.sea(P);if(P.fox)this.den(P);")
rep(A," // the sea Mazu crosses:",open(here+'/fox-den.js',encoding='utf8').read().rstrip()+"\n // the sea Mazu crosses:")
rep(A,"{k:'art',x:P.x,z:P.z,n:P.n||undefined,","{k:'art',...(P.fox?{temple:1}:{}),x:P.x,z:P.z,n:P.n||undefined,")
# the pass that only draws depth and the real one must land on exactly the same depth, or planks tear
rep(A,"z.material=this.zm||(this.zm=new THREE.MeshBasicMaterial({colorWrite:false,side:THREE.DoubleSide}));","z.material=this.zm||(this.zm=new THREE.MeshBasicMaterial({colorWrite:false,side:THREE.DoubleSide}));if(P.fox){z.material=z.material.clone();z.material.onBeforeCompile=s=>{s.vertexShader='invariant gl_Position;\\n'+s.vertexShader};z.material.customProgramCacheKey=()=>'foxz'}")
# at night no hard moon shadow next to a house that glows from inside
rep(A,"cast=fd<box.w+14+P.rad+P.h||(()=>","cast=!(P.fox&&nt>.5)&&(fd<box.w+14+P.rad+P.h||(()=>");rep(A,"<P.h})();if(cast!=P.cast","<P.h})());if(cast!=P.cast")
# the spire, its light and its place on the map go
rep('world.js',"inst('temple',[{p:T}]);","");rep('world.js',",{k:'temple',x:T.x,z:T.z,n:'The Temple'}]","]");rep('world.js',"solid.push([T.x,T.z,9.6]);lights.push([T.x,8,T.z,60,new THREE.Color(1.6,.85,.35),230]);","")
# the map keeps the triangle of the Temple
rep('map.js',"c=COL[p.k]||INK;if(p.k=='man'||p.k=='temple')","c=p.temple?COL.temple:COL[p.k]||INK;if(p.k=='man'||p.temple)");rep('map.js',"(b.k=='man'||b.k=='temple')-(a.k=='man'||a.k=='temple')","(b.k=='man'||!!b.temple)-(a.k=='man'||!!a.temple)")
# the camera beside the car tucks in behind it while the car goes through a doorway or stands inside, or it would pass through the wall
rep('app.js',"const want=qv?cc.q*sw*(1-.35*clamp(-S.st*cc.side/.4,0,1)):show?lerp(1.98,.42,busy):0;cc.ang+=(want-cc.ang)*(1-Math.exp(-dt*(busy>.4?1.5:.8)))","const den=world.den?world.den(S.pos,C):0,want=(1-den)*(qv?cc.q*sw*(1-.35*clamp(-S.st*cc.side/.4,0,1)):show?lerp(1.98,.42,busy):0);cc.ang+=(want-cc.ang)*(1-Math.exp(-dt*(den>.2?1.9:busy>.4?1.5:.8)))")
rep('app.js',"P.fov=cc.fov}}\n if(bl<1){","P.fov=cc.fov}\n  if(world.swing&&!tour.on&&state.view!=3)world.swing(P.p,S.pos,C,dt)}\n if(bl<1){")
# links with place=temple: far enough out to see the whole fox
rep('link.js',"{a:['temple','the temple'],x:T.x,z:T.z,r:12}","{a:['temple','the temple'],x:T.x,z:T.z,r:38}")
import shutil,glob
root=os.path.dirname(here)
for a,b in(('models/*.json','/models/art/'),('tex/*.webp','/tex/'),('art-cards/*.webp','/art-cards/')):
    for f in glob.glob(root+'/'+a):shutil.copyfile(f,S+b+os.path.basename(f))
for f,t in T.items():open(S+'/'+f,'w',encoding='utf8').write(t)
print('the Sleeping Fox is in')
