# python3 add.py <site folder>: Apotheneum into art.js and tour.js. Run once. Writes nothing if something doesn't fit
import sys,os,math
S=sys.argv[1].rstrip('/');here=os.path.dirname(os.path.abspath(__file__));F={n:open(f'{S}/{n}.js').read() for n in('art','tour')};P=open(here+'/pieces.txt').read()
if 'apotheneum' in F['art']:sys.exit('already in')
H=[]
# towers, nets on both sides of each door, the cylinder between its doors, ropes at the ground, benches. x and z as the page has them
for sx in(-1,1):
    for sz in(-1,1):H+=[(sx*5.86,sz*5.86,.5),(sx*16.4,sz*6.5,.3),(sx*5.7,sz*16.5,.3),(sx*15.1,sz*6.4,.25),(sx*5.7,sz*15.2,.25),(sx*4.6,sz*4.6,1.2)]
for k in range(4):
    c,s=[(1,0),(0,1),(-1,0),(0,-1)][k]
    for u in(-4.9,-4.1,-3.3,-2.5,-1.75,1.75,2.5,3.3,4.1,4.9):H.append((c*5.86-s*u,s*5.86+c*u,.5))
for i in range(40):
    a=2*math.pi*i/40;q=abs(((math.degrees(a)-45)+45)%90-45)
    if q>15:H.append((math.sin(a)*4.34,math.cos(a)*4.34,.42))
H+=[(0,0,2.3)]+[(x+e,z,.8) for x,z in((-3.3,18.3),(2.9,18.4),(-3.4,-18.6)) for e in(-.55,.55)]+[(x,z+e,.8) for x,z in((-18.2,-2.6),(17.6,-3)) for e in(-.55,.55)]
P=P.replace('HITS',','.join('[%g,%g,%g]'%(round(a,2),round(b,2),c) for a,b,c in H))
def r(f,a,b):
    if F[f].count(a)!=1:sys.exit(f'does not fit: {f}.js {F[f].count(a)}x {a[:80]}')
    F[f]=F[f].replace(a,b)
r('art',"export const PIECES=[\n","export const PIECES=[\n"+P)
r('art',"import {Runway} from './runway.js';","import {Runway} from './runway.js';\nimport {Apotheneum} from './apotheneum.js';")
r('art',"this.group.add(G);G.updateMatrixWorld(true);","this.group.add(G);G.updateMatrixWorld(true);if(P.id=='apotheneum')this.apo=new Apotheneum(this,P);")
r('art',"  if(this.run)this.run.tick(dt,t,cam,nt,beat||0);\n","  if(this.run)this.run.tick(dt,t,cam,nt,beat||0);\n  if(this.apo&&this.apo.P.pl)this.apo.tick(dt,t,cam,nt,beat||0);\n")
r('tour',"BEST={","BEST={apotheneum:'night',")
for n in F:open(f'{S}/{n}.js','w').write(F[n])
print('added apotheneum')
