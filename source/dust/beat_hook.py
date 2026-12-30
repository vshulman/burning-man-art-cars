# beat_hook.py <site folder>: bass dust also with the sound off, as strong in the morning, stronger for the three big systems. Checks everything before writing
import sys
F={n:open(sys.argv[1]+'/'+n).read() for n in('app.js','music.js')}
def rp(n,a,b):
    assert F[n].count(a)==1,(n,F[n].count(a),a[:90]);F[n]=F[n].replace(a,b)
# with the sound off or not started yet the lights already follow the clock; now the dust does too
rp('app.js',"r.uBeat.value=calm?0:Math.max(0,.5-e*2.6)}","r.uBeat.value=calm?0:Math.max(0,.5-e*2.6);const h=Math.floor(t/T);if(h!==r.beatN){r.beatN=h;if(!live&&!calm&&e<.12&&dt>0&&(r==rig||r.lit))dustKick(r,r.cd,p)}}")
i="function thump(r,d,p){const c=r.c,sb=subs(c.song),near=Math.exp(-Math.max(0,d-18)/45);if(!calm)shk=Math.max(shk,.05*near*p);if(sb&&mud.wet>.3&&!calm)mud.kick"
rp('app.js',i,"""function thump(r,d,p){if(!calm)shk=Math.max(shk,.05*Math.exp(-Math.max(0,d-18)/45)*p);dustKick(r,d,p)}
// what one kick lifts off the ground. The soft morning drum still moves as much air as the car's own song. A car with its speakers on one side lifts a little on the other
function dustKick(r,d,p){const c=r.c,sb=subs(c.song),near=Math.exp(-Math.max(0,d-18)/45);p=Math.max(p,punch(c.song));if(sb&&mud.wet>.3&&!calm)mud.kick""")
rp('app.js',"for(const sd of c.sf?[c.sf]:[1,-1]){const l=c.w*.31","for(const sd of[1,-1]){const l=c.w*.31")
rp('app.js',"kd.thump(tmp,tmp2,dirF,p*sb)","kd.thump(tmp,tmp2,dirF,p*sb*(c.sf&&sd!=c.sf?.4:1))")
rp('music.js',"SUBS={galaxy:1,heart:1,maya:1,","SUBS={galaxy:1.3,heart:1.3,maya:1.3,")
for n in F:open(sys.argv[1]+'/'+n,'w').write(F[n])
