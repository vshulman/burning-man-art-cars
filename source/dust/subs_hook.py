# subs_hook.py <site folder>: bass dust follows how big each car's sound system is. Patches music.js and app.js; checks everything before writing
import sys,re
F={n:open(sys.argv[1]+'/'+n).read() for n in('app.js','music.js')}
def rp(n,a,b):
    assert F[n].count(a)==1,(n,F[n].count(a),a[:90]);F[n]=F[n].replace(a,b)
rp('music.js',"export const size=name=>SIZE[name]??.68;","""export const size=name=>SIZE[name]??.68;
// how hard each car's subwoofers hit the ground: this sets the dust each kick lifts. A car that is not listed lifts none
const SUBS={galaxy:1,heart:1,maya:1,cumbia:.65,disco:.65,sepia:.55,guide:.4,rainbow:.35,pulpo:.12,pans:.12};
export const subs=name=>SUBS[name]??0;""")
m=re.findall(r"import \{([^}]*)\} from './music\.js'",F['app.js'])or re.findall(r"import\{([^}]*)\}from'./music\.js'",F['app.js']);assert len(m)==1,m
F['app.js']=re.sub(r"(import ?\{)([^}]*)(\} ?from ?'./music\.js')",r"\1\2,subs\3",F['app.js'],count=1)
rp('app.js',"function thump(r,d,p){const c=r.c,","function thump(r,d,p){const c=r.c,sb=subs(c.song),")
rp('app.js',"mud.kick(r.root.position.x,r.root.position.z,near*p)","mud.kick(r.root.position.x,r.root.position.z,near*p*sb)")
rp('app.js',"if(d<90&&mud.wet<.5)for(const sd of","if(sb&&d<90&&mud.wet<.5)for(const sd of")
rp('app.js',"kd.thump(tmp,tmp2,dirF,p)","kd.thump(tmp,tmp2,dirF,p*sb)")
rp('app.js',"if(mud.wet>.3&&!calm)mud.kick","if(sb&&mud.wet>.3&&!calm)mud.kick")
for n in F:open(sys.argv[1]+'/'+n,'w').write(F[n])
