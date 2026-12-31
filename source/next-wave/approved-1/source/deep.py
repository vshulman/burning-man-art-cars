# python3 deep.py <site folder> : lets self-driving cars, the large map and the art tour use the deep playa. Run once per copy
import sys
S=sys.argv[1].rstrip('/')
def ed(f,*P):
    s=open(f'{S}/{f}').read()
    for a,b in P:
        if s.count(a)!=1:sys.exit(f'{f}: does not fit ({s.count(a)}x) {a[:70]}')
        s=s.replace(a,b)
    return f,s
O=[ed('traffic.js',
 # a car wedged between the legs of a piece backs out, turning towards the nearest open ground, then goes on
 ("else if((a.stuck+=dt)>14){a.q=[];this.plan(a,r,w,gho)}}}","else if((a.stuck+=dt)>14){const wedged=a.px!=null&&Math.hypot(a.px-r.x,a.pz-r.z)<4;a.px=r.x;a.pz=r.z;a.q=[];this.plan(a,r,w,gho);if(wedged)this.out(a,r,w)}}}\n   if(a.rev>0){a.rev-=dt;const e=a.q[0];go=-1.6;want=e?Math.atan2(r.z-e.z,e.x-r.x):r.h;if(!e||Math.abs(wrap(want-r.h))<.35)a.rev=0}"),
 ("   if(!(a.wait>0)){\n","   if(!(a.wait>0)&&!(a.rev>0)){\n"),
 ("const tr=cl(wrap(want-r.h)*1.6,-1,1)*a.v/X.wb*.55","const tr=cl(wrap(want-r.h)*1.6,-1,1)*Math.abs(a.v)/X.wb*.55"),
 ("if(a.v>0){for(const[x,z,q]of w.solid)","if(a.v){for(const[x,z,q]of w.solid)"),
 (" // c: {rigs, me (your car)",""" // the nearest open place in a straight line, to get out of a tight spot
 out(a,r,w){let b=1e9,g=null;for(let i=0;i<48;i++){const t=i*.1309,x0=Math.cos(t),z0=Math.sin(t);for(const e of[16,26])for(const m of[.8,.1]){const x=r.x+x0*e,z=r.z+z0*e,u=e+(m<.5?40:0)+4*Math.abs(wrap(Math.atan2(-z0,x0)-r.h));if(u<b&&this.free(x,z,r.c.hit+2,w.solid)&&this.clear(r.x,r.z,x,z,r.c.hit*(m<.5?.8:1)+m,w.solid)){b=u;g={x,z,via:1}}}}if(g){a.q.unshift(g);a.rev=9}},
 // c: {rigs, me (your car)"""),
 ("else if(k<.90)g=at(R(2.4,9.6),R(CITY_R-55,CITY_R-34));else{if(deep||home)continue;a.q.push(gate());g=at((R(11.1,12.9)+12)%12,R(520,760))}",
 # one trip in six goes out past the Temple, mostly to a piece of art there; a car that is out there may visit another piece before it goes home
 "else if(k<.84)g=at(R(2.4,9.6),R(CITY_R-55,CITY_R-34));else{if(home)continue;const l=w.places.filter(p=>p.k=='art'&&Math.hypot(p.x,p.z)>CITY_R+30&&(!deep||Math.hypot(p.x-r.x,p.z-r.z)>30)),p=l[Math.floor(Math.random()*l.length)];if(deep){if(!p)continue;a.q=[]}else a.q.push(gate());if(p&&Math.random()<.8){const t=R(0,6.28),d=(p.r||6)+R(9,16);g={x:p.x+Math.cos(t)*d,z:p.z+Math.sin(t)*d}}else g=at((R(11.1,12.9)+12)%12,R(520,760))}")),
 # the large map fits the city and everything out past the Temple, so its middle lies a bit north of the Man
 ed('map.js',("key='',view=0;","key='',view=0,mid=0;"),
 ("b.clearRect(0,0,W,W);b.translate(m,m);","b.clearRect(0,0,W,W);b.translate(m,m-mid*k);"),
 ("far=Math.hypot(me.x,me.z)+70,want=Math.max(big?EDGE*(m-2)/Math.max(40,m-34):EDGE+20,far);","top=big?Math.max(EDGE,...places.map(p=>25-p.z)):0;mid=big?(EDGE-top)/2:0;const far=Math.hypot(me.x,me.z-mid)+70,want=Math.max(big?(EDGE+top)/2*(m-2)/Math.max(40,m-34):EDGE+20,far);"),
 ("id=W+'|'+big+'|'+k.toFixed(4)","id=W+'|'+big+'|'+mid+'|'+k.toFixed(4)"),
 ("g.setTransform(dp,0,0,dp,m*dp,m*dp);","g.setTransform(dp,0,0,dp,m*dp,(m-mid*k)*dp);"),
 ("q[1]<-m||q[3]>m||","q[1]<mid*k-m||q[3]>mid*k+m||")),
 ed('tour.js',("BEST={","BEST={homouroboros:'night',bijou:'night','pier-2':'night',love:'night',naga:'night','baba-yaga':'night',"),("p!=not&&hypot(p.x,p.z)<CITY_R+30)","p!=not)"),
  # a cut that lands after the last piece of a leg has nothing to go to yet: stay on this one
  ("if(fresh||stuck||T.i>T.near)arriveAt(T.q[0]);","if((fresh||stuck||T.i>T.near)&&T.q[0])arriveAt(T.q[0]);"))]
for f,s in O:open(f'{S}/{f}','w').write(s)
print('ok')
