"""fix.py <site>, once, before or after patch-size. Three faults of 53:
1. velo.js: when the art tour picked a bike, its sounds were asked for before the first step of driving, with values not there yet ("setTargetAtTime non-finite", every picture until the tour began).
2. app.js: the tour's card showed a lone "," for the bikes, which have no year and maker, and ", Maker unknown" for the Rainbow Truck.
3. app.js: since the bikes, the people sitting on the Rainbow Truck never appeared on computers (found by the thread with the three new cars)."""
import sys
S=sys.argv[1].rstrip('/')+'/'
def r(f,a,b):
    s=open(S+f,encoding='utf8').read();assert s.count(a)==1,(f,s.count(a),a[:60]);open(S+f,'w',encoding='utf8').write(s.replace(a,b))
r('velo.js',"if(!q||q.c.state!='running'||!E.snd.on)return;const t=q.c.currentTime,s=(p,x,k=.06)","if(!q||q.c.state!='running'||!E.snd.on)return;B.Ls??=0;B.ps??=0;B.skid??=0;B.eff??=0;B.hard??=0;B.je??=0;const t=q.c.currentTime,s=(p,x,k=.06)")
r('app.js',"ti.querySelector('.by').textContent=c.y+', '+c.by","ti.querySelector('.by').textContent=[c.y,c.by].filter(Boolean).join(', ')")
r('app.js',"l.o.ride=(F,e,dt)=>velo.rider(F,e,dt)","l.o.ride=(F,e,dt)=>{velo.rider(F,e,dt);rideAlong(F,e,CARS,rigs,shared.uTime.value,dt)}")
print('tour with bikes: repaired')
