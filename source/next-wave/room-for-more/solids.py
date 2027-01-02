# solids.py <site folder>: people, bikes and cars look only at the obstacles near them. Same movements, less work per frame. Before the size patch, any order with the art
import sys,os,shutil,re
d=sys.argv[1];P=lambda f:os.path.join(d,f);T={}
def sub(f,a,b,n=1):
    s=T.get(f) or open(P(f)).read();c=s.count(a)
    if c!=n:sys.exit(f'{f}: {a[:70]!r} found {c} times instead of {n}, nothing changed')
    T[f]=s.replace(a,b)
sub('night.js',"import {jolt} from './bounce.js';","import {jolt} from './bounce.js';\nimport {nearby} from './solids.js';")
sub('night.js','return false;for(const s of this.o.solid)if(','return false;for(const s of m<=8?nearby(this.o.solid,x,z):this.o.solid)if(')
sub('night.js','if(!rd&&!still){let hit=null,hd=2.2;for(const s of this.o.solid){','if(!rd&&!still){let hit=null,hd=2.2;for(const s of nearby(this.o.solid,a.x,a.z)){')
sub('night.js','if(rd)for(const s of this.o.solid){','if(rd)for(const s of nearby(this.o.solid,a.x,a.z)){')
sub('lying.js','this.ring=[P.x,P.z,.01];','this.ring=[P.x,P.z,.01];this.ring.max=RIM;')
sub('traffic.js',"import {at,CITY_R} from './world.js';","import {at,CITY_R} from './world.js';\nimport {nearby} from './solids.js';")
# cars: one grid for the ground, the few things overhead stay a short list for each height
sub('traffic.js',"AR.set(c,a={k,l:w.solid.concat(f.filter(q=>q[3]<t))});return a.l};","AR.set(c,a={k,l:w.solid.concat(f.filter(q=>q[3]<t))});return a.l};\nconst RF=new Map(),about=(w,c,x,z)=>{const l=nearby(w.solid,x,z,32),f=w.roof;if(!f||!f.length)return l;const t=c.tall||4;let a=RF.get(t);if(!a||a.n!=f.length)RF.set(t,a={n:f.length,l:f.filter(q=>q[3]<t)});return a.l.length?l.concat(a.l):l};")
sub('traffic.js','for(const[x,z,q]of around(w,r.c))dodge(','for(const[x,z,q]of about(w,r.c,r.x,r.z))dodge(')
sub('traffic.js','for(const[x,z,q]of around(w,r.c))if(Math.abs','for(const[x,z,q]of about(w,r.c,r.x,r.z))if(Math.abs',2)
s=open(P('index.html')).read();m='<link rel="modulepreload" href="app.js">'
if s.count(m)!=1:sys.exit('index.html: no preload line, nothing changed')
T['index.html']=s.replace(m,m+'<link rel="modulepreload" href="solids.js">')
for f,s in T.items():open(P(f),'w').write(s)
shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)),'solids.js'),P('solids.js'))
print('obstacles are looked up by place')
