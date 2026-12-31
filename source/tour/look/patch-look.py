#!/usr/bin/env python3
# python3 patch-look.py <site> [undo], after patch-ride.py (and patch-ahead.py): the passenger looks out to the side, at the art or whatever else stands out there, not ahead.
# Exact text swaps in tour.js and app.js, writes nothing if a text has moved. ?look=0 = straight ahead as before
import sys,os,re
E={}
def r(f,a,b): E.setdefault(f,[]).append((a,b))
t='tour.js';a='app.js'
r(t,"export function makeTour(E){","""// where a passenger sits to look out to the side [x, y, how far from the middle] and between which angles nothing of the car is in the way (0 is ahead, 90 straight out). From tests/open.js; one: only that side is free
const SIDE={'la-contessa':[3.4,6.1,.5,38,98,-1],'neverwas-haul':[2.2,3.4,1.05,48,102],abraxas:[-2.2,4.7,.5,38,130],'golden-mean':[-.22,2.36,.28,35,84],'robot-heart':[1.7,5.4,1,52,125],'el-pulpo-mecanico':[.82,2.18,.78,50,128],'mayan-warrior':[4.5,5.75,.25,40,125],'mister-fusion':[-.75,1.9,0,35,104],'walking-pod':[1.25,2.3,.12,40,98],baaahs:[1.8,4.78,1.6,45,108],ghost:[.22,1.7,.97,30,110],'valyrian-steel':[1.12,1.3,0,35,118],axolotl:[-1.1,7.4,.1,45,125],'burnstream-lighthouse':[.25,7.05,.8,35,135],'sepia-lux':[.3,2.6,.45,48,135],'el-pulpo-magnifico':[2.16,2.02,.52,45,108],'lucy-escargo':[1.9,2.25,.95,50,106],'mayan-warrior-galaxyer':[6.55,5.75,.7,30,130,-1],retroman:[.08,1.68,.9,30,110],'dont-panic':[.2,5.1,.4,34,130],'the-bull':[1.75,3.45,0,60,130],walter:[2.64,3.28,1.02,40,130],'rhino-redemption':[2.72,2.86,.27,40,98],'cupcake-cars':[-.52,1.43,0,40,110],'maria-del-camino':[-4.05,2.98,0,35,130],'serpent-twins':[-1.12,1.42,0,35,120],'heavy-meta':[.5,4.45,1.07,40,130],airpusher:[.97,1.49,.67,45,92],nautilus:[.3,3.9,.6,42,122],'gon-kirin':[-.78,1.92,.02,58,112],'titanics-end':[5.3,5.55,0,70,110]};
export function makeTour(E){""")
r(t," // the passenger's view."," // what a passenger could look at: how big it stands there over the next seconds, inside the free part of the view. Returns the best on either side, or only on side s\n"
""" const sideOf=()=>SIDE[car.id]||[...(car.ride||[car.seat[0]-.1,car.seat[1],car.seat[2]]).slice(0,2),abs((car.ride||car.seat)[2]),45,110];
 function sights(s0,A){const C=sideOf(),lo=C[3]*PI/180,hi=C[4]*PI/180,v=max(1,abs(S.v));if(!A){A=[];for(const k of[.5,2.5,4.5,6.5]){const i=min(T.path.length-2,T.i+Math.round(k*v/2)),a=T.path[max(0,i)],b=T.path[min(T.path.length-1,i+2)];if(a&&b)A.push([a[0],a[1],atan2(-(b[1]-a[1]),b[0]-a[0])])}}
  const m=innerWidth<innerHeight?-.03:.11;let best=null;for(const q of tall()){if(q[4]==car||!q[4]||q[4].k&&!q[4].n)continue;const c=q[4]&&q[4].k?1:.45;for(const s of[1,-1]){if(s0&&s!=s0||C[5]&&s!=C[5])continue;let n=0,k=0,late=1;for(const[x,z,h]of A){k++;const l=hypot(q[0]-x,q[1]-z),o=s*wrap(atan2(z-q[1],q[0]-x)-h);if(k<3&&o<lo-m)late*=m>0?.5:.15;if(l>q[2]+4&&o>lo-m&&o<hi+m)n+=min(.5,max(q[3],q[2]*1.2)/l)*Math.exp(-l/260)}n*=late*c/max(1,A.length)*(q[4]==T.stop?1.5:1);if(n>(best?best.n:0))best={n,s,q}}}return best}
 // the passenger's view.""")
r(t,"T.seat=(dt,P,asp,yaw,eye)=>{const p=T.stop,","""T.seat=(dt,P,asp,yaw,at,mid)=>{if(E.look){if(T.ry==null||!T.sight){T.sight=sights()||{n:0,s:sideOf()[5]||-1,q:null};T.gone=0}
  const C=sideOf(),g=T.sight,lo=C[3]*PI/180,hi=C[4]*PI/180,e=at(C[0],C[1],-g.s*C[2]);let o=(lo+hi)/2,big=.2,y=e.y;if(g.q){const q=g.q,l=max(2,hypot(q[0]-e.x,q[1]-e.z));o=g.s*wrap(atan2(e.z-q[1],q[0]-e.x)-S.h);big=max(q[3],q[2]*1.2)/l;y=q[3]*.45;
    // out of the window's reach: over to the next thing on this side
    if(o>hi+.12||o<lo-(asp<1.05?.12:.25)){if((T.gone+=dt)>.5){T.gone=0;const n=sights(g.s);if(n&&n.n>.1&&n.q[4]!=q[4])g.q=n.q;else if(T.riding>3)T.riding=11}}else T.gone=0;
    const u=cl((y-e.y)/l,-.12,.2);if(T.ry==null)Object.assign(T,{ru:u,vru:0});ease(T,'ru',u,1.8,dt,.2)}else{if(T.ry==null)Object.assign(T,{ru:-.02,vru:0})}
  const to=g.s*cl(o,lo,hi),f=cl(big*1.9*180/PI+8,asp<1.05?52:42,asp<1.05?70:58);if(T.ry==null)Object.assign(T,{ry:to,vry:0,rf:f,vrf:0});ease(T,'ry',to,1.5,dt,.6);ease(T,'rf',f,3,dt,5);
  const h=S.h+T.ry+yaw;P.p.copy(e);P.t.set(e.x+cos(h)*10,e.y+T.ru*10,e.z-sin(h)*10);P.fov=T.rf;P.ox=P.oy=0;P.roll=-S.roll*.3*cos(T.ry);return}
  const eye=at(mid[0],mid[1],mid[2]),p=T.stop,""")
# where the next car comes in from: past something worth seeing on the side
r(t,"if(!clearOf(x,z,6))c+=30;for(const o of O)","if(!clearOf(x,z,6))c+=30;if(far&&E.look){const A=[];for(const k of[5,7,9]){const u=min(D-r,k*cruise());A.push([x-cos(a)*u,z-sin(a)*u,atan2(sin(a),-cos(a))])}c-=9*(sights(0,A)||{n:0}).n}for(const o of O)")
# the moment: while something worth seeing is out there, at the latest nine seconds after the cut
r(t,"if(left>max(6,cruise()*2.4)+cruise()*3.5&&abs(S.v)>.4){fade(()=>{T.riding=1;T.ry=null});","if(left>max(6,cruise()*2.4)+cruise()*3.5&&abs(S.v)>.4&&(!E.look||(sights()||{n:0}).n>(T.time<8?.12:.05))){fade(()=>{T.riding=1;T.ry=null;T.sight=null});")
r(t,"else if(T.time>9)T.rideAt=1e9}}","else if(T.time>(E.look?11:9)){T.rideAt=1e9;if(E.look)T.even=!T.even}}}") # nothing to see on this drive: the next one gets the shot
r(a,"applyMatrix4(rig.body.matrixWorld));bl=1}","applyMatrix4(rig.body.matrixWorld),q);bl=1}")
r(a,"tour.seat(dt,P,wide,cc.yaw,tmp.set(q[0],q[1],q[2]).","tour.seat(dt,P,wide,cc.yaw,(x,y,z)=>tmp.set(x,y,z).")
r(a,"const tour=makeTour({S,calm,touch,ride:RIDE,","const tour=makeTour({S,calm,touch,ride:RIDE,look:RIDE&&!/[?&]look=0\\b/.test(location.search),")
r(a,"tour.riding=1;tour.ry=null;await fr(3)","tour.riding=1;tour.ry=tour.sight=null;await fr(3)")
if __name__=='__main__':
    site=sys.argv[1];undo='undo' in sys.argv[2:];out={};bad=0
    for f,L in E.items():
        s=open(os.path.join(site,f),encoding='utf8').read()
        for x,y in (L[::-1] if undo else L):
            if undo:x,y=y,x
            if s.count(x)!=1: print('MOVED',f,s.count(x),x[:90]);bad=1
            s=s.replace(x,y)
        out[f]=s
    if bad: sys.exit('nothing written')
    for f,s in out.items(): open(os.path.join(site,f),'w',encoding='utf8').write(s)
    print('undone' if undo else 'done')
