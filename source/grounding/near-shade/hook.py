# python3 hook.py <site folder>   run once. Finds every line first and writes nothing if one has moved.
import sys,os
os.chdir(sys.argv[1]);F={}
def R(f,a,b):
    s=F.get(f) or open(f).read()
    assert s.count(a)==1,(f,a[:80],s.count(a));F[f]=s.replace(a,b)
assert 'r.loose' not in open('app.js').read(),'already hooked'
A='app.js';T='root.js'
# the four nearest cars keep the soft shade made from their real shape, on top of the plain box in the ground's shader
R(A,"w=carW[i]=clamp((carW[i]??(near?0:1))+(near?-dt:dt)*3,0,1);if(w>0&&!(r&&!r.lit))L.push([i,x,z,me?S.h:q.h,w])});",
    "g=near?.7:1,p=carW[i]??g,w=carW[i]=p+clamp(g-p,-dt*3,dt*3);if(!(r&&!r.lit))L.push([i,x,z,me?S.h:q.h,w,r&&r.loose&&r.root.visible?r:null])});")
# parts that drive along on their own (r.loose: a list of objects) each get their own patch. Those with the same userData.shade share one picture
R(T,"for(const[i,x,z,h,w]of cars){const r=this.f&&this.f.rigs[i];if(r)put(r.k_,x,z,h,1,w*(1-.6*shared.uNight.value))}",
    "const nk=1-.6*shared.uNight.value;for(const[i,x,z,h,w,o]of cars){if(o){const id=o.c.id;put(this.own('own-'+id,o.root,o.loose),x,z,h,1,w*nk);for(const p of o.loose)if(p.visible){const e=p.matrixWorld.elements;put(this.own('part-'+(p.userData.shade||id+p.id),p),e[12],e[14],Math.atan2(-e[2],e[0]),1,nk)}continue}const r=this.f&&this.f.rigs[i];if(r)put(r.k_,x,z,h,1,w*nk)}const dy=n;")
R(T,"const u=this.dirty?n:cars.length;","const u=this.dirty?n:dy;")
s=F[T];assert s.count("this.ln!=cars.length")==2 and s.count("this.ln=cars.length")==1
F[T]=s.replace("this.ln!=cars.length","this.ln!=dy").replace("this.ln=cars.length","this.ln=dy")
R(T," // things that never move: list of"," own(id,root,skip=[]){if(id in this.kinds)return this.kinds[id];root.updateWorldMatrix(true,true);I.copy(root.matrixWorld).invert();const a=[],go=o=>{if(skip.includes(o))return;if(o.isMesh&&!o.material.isShaderMaterial&&o.geometry.attributes.position)a.push([o.geometry,I.clone().multiply(o.matrixWorld)]);o.children.forEach(go)};go(root);const k=this.shape(id,a);if(!k)this.kinds[id]=null;return k}\n // things that never move: list of")
# room for 96 shapes instead of 64: cars, art, and the parts above
import re
s=F[T];m=re.search(r"const CELL=\[8,(\d+)\]",s);assert m,"CELL";F[T]=s.replace(m[0],f"const CELL=[8,{max(12,int(m[1]))}]")
# a firmer dark line where something meets the ground
C="(1.-.55*min(1.,a.g*2.2))";R(T,C,"(1.-CONTACT*min(1.,a.g*2.6))".replace('CONTACT','.68'))
R('world.js',C.replace('a.g','a_.g'),"(1.-.68*min(1.,a_.g*2.6))")
# the cupcakes that follow the first one, if they are on the page: shade from their real shape instead of one drawn patch each
N='nextcars.js';a="r.root.add(o);shade(o,1.12,1.12);c.n.push(o)}}}"
if os.path.exists(N) and a in open(N).read():R(N,a,"r.root.add(o);o.userData.shade='cupcake';c.n.push(o)}}r.loose=c.n}")
for f,s in F.items():open(f,'w').write(s)
print('ok',list(F))
