# collisions/part-cars.py <site>: cars that touch drive apart, also when both are parked. Once, on a site that has collisions/install.py (live-next/26 or later), before or after patch-size.py. Changes only traffic.js
import sys; f=sys.argv[1].rstrip('/')+'/traffic.js'; s=open(f,encoding='utf8').read()
def R(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
# another car never pushes it into something solid
i=s.index("   const A=body(X),far="); k=s.index("for(const[x,z,q]of around(w,r.c))if(Math.abs(x-r.x)<q+20",i); e=s.index("away(me.c,S.pos.x",k); walls=s[k:e]
R("   if(!rub)a.rub=","   if(rub&&a.v)"+walls+"\n   if(!rub)a.rub=")
# a car on its way out of a touch doesn't stop to give way to the car it is leaving
R("(o==me||+j<+k)&&(a.held||0)<5)","(o==me||+j<+k)&&(a.held||0)<5&&(o==me||!(a.off>0)))")
# both parked: the one with the higher number leaves
R("   if(rub&&a.v)"+walls+"\n   if(!rub)a.rub=Math.max(0,(a.rub||0)-dt);else if((a.rub=(a.rub||0)+dt)>2&&!(a.rev>0)&&!pac&&!gho){","   if(rub&&a.v)"+walls+"\n   a.off=Math.max(0,(a.off||0)-dt);if(a.wait>0&&this.t0>12)for(const j in rigs){const o=rigs[j];if(o!=r&&o!=me&&+j<+k&&Math.hypot(o.x-r.x,o.z-r.z)<30&&room(X,r,o.c,o)<-.1){rub=[o.x,o.z];break}}\n   if(!rub)a.rub=Math.max(0,(a.rub||0)-dt*.3);else if((a.rub=(a.rub||0)+dt)>1.5&&!(a.rev>0)&&!pac&&!gho){")
# away from it, and if it is still touching a parked car after a try, that one drives off too; if that didn't help just now, the open side
R("a.rub=0;a.q.unshift({x:r.x+ox/l*26,z:r.z+oz/l*26,via:1});","a.rub=0;a.wait=0;if(a.off>0)for(const j in rigs){const o=rigs[j],u=this.A[j];if(o!=me&&u&&u.wait>0&&o.x==rub[0]&&o.z==rub[1]){u.wait=0;u.q=[]}}let b=-1e9,g=null;const w0=Math.atan2(oz,ox);for(let i=-4;i<=4;i++){const w=w0+i*.35,x=r.x+Math.cos(w)*22,z=r.z+Math.sin(w)*22;let u=-Math.abs(i)*(a.off>0?0:1)+(this.clear(r.x,r.z,x,z,A.r+.3,around(w_,X))?6:0)-Math.abs(wrap(Math.atan2(r.z-z,x-r.x)-r.h))*(a.off>0?2:.6);if(a.off>0&&a.og===i)u-=8;for(const j in rigs){const o=rigs[j];if(o==r)continue;const p=o==me?S.pos:o;if(Math.hypot(p.x-x,p.z-z)<A.r+body(o.c).r+6)u-=4}if(u>b){b=u;g={x,z,via:1};a.og=i}}a.off=8;a.q.unshift(g);".replace('w_','w_0'))
s=s.replace("around(w_0,X)","around(world_,X)"); R("tick(dt,c){const{rigs,me,S,world:w}=c,","tick(dt,c){const{rigs,me,S,world:w,world:world_}=c,")
open(f,'w',encoding='utf8').write(s); print('part-cars: installed')
