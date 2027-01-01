# python3 install.py <site>: VERTICA. On a before-size folder, before playa-size/patch-size.py. Writes nothing if a line has moved
import sys,os,shutil
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/';F={}
if os.path.exists(S+'size.js'):sys.exit('patch-size.py has run already: install this before it')
if os.path.exists(S+'vertica.js'):sys.exit('already in')
def R(f,*ab):
    s=F.get(f) or open(S+f,encoding='utf8').read()
    for a,b in ab:
        if s.count(a)!=1:sys.exit(f'{f} does not fit ({s.count(a)}): {a[:90]}')
        s=s.replace(a,b)
    F[f]=s
R('art.js',("export const PIECES=[\n","export const PIECES=[\n"+open(H+'piece.txt',encoding='utf8').read().rstrip()+"\n"),
 ("import {Runway} from './runway.js';","import {Runway} from './runway.js';import {Vertica} from './vertica.js';"),
 ("await this.part(P,P.far,(P.m||P.id)+'_far');","if(P.sun)this.vert=new Vertica(this,P);else await this.part(P,P.far,(P.m||P.id)+'_far');"),
 (" want(P){"," want(P){if(P.sun){P.has=2;return}"),
 ("  if(this.run)this.run.tick(","  if(this.vert)this.vert.tick(t,cam,nt);\n  if(this.run)this.run.tick("),
 ("// n: name, y: year","// sun: made by vertica.js, no model file\n// n: name, y: year"))
R('app.js',("art=new Art({plane,","art=new Art({plane,key,gcol,"),("for(const P of PIECES)if(!deep.includes(P))ahead(farArt(P));","for(const P of PIECES)if(!deep.includes(P)&&!P.sun)ahead(farArt(P));"),("for(const P of deep)ahead(farArt(P));","for(const P of deep)if(!P.sun)ahead(farArt(P));"))
for f,s in F.items():open(S+f,'w',encoding='utf8').write(s)
shutil.copy(H+'vertica.js',S+'vertica.js')
if os.path.exists(H+'vertica.webp'):shutil.copy(H+'vertica.webp',S+'art-cards/vertica.webp')
print('installed')
