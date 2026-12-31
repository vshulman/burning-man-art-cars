#!/usr/bin/env python3
# python3 patch-ahead.py <site> [undo], after patch-ride.py: the next stop of the art tour is chosen, loaded and drawn before the fade to it opens.
# Exact text swaps in tour.js and app.js, writes nothing if a text has moved. ?ahead=0 = as before
import sys,os
E={}
def r(f,a,b): E.setdefault(f,[]).append((a,b))
t='tour.js';a='app.js'
r(t," function leg(first){T.known||=new Set();",""" // ahead: only choose, so that it can be loaded while the last stop of this car is still on show
 function leg(first,ahead){if(!first&&!ahead&&T.nq&&T.nq.length){const now=E.now();if(T.set!=null&&abs(now-T.set)>.05)T.fixed=true;T.q=T.nq;T.nq=null;if(!T.fixed&&T.nt){T.when=T.nt;E.time(HOUR[T.nt])}T.set=E.now();T.legs++;return true}
  if(ahead){const w=T.when,s=T.set,q=T.q,f=T.fixed;T.nt=null;T.look=1;const ok=leg(false);T.look=0;T.nq=ok?T.q:null;T.nt=T.when;T.q=q;T.when=w;T.set=s;T.fixed=f;T.legs--;return ok}
  T.known||=new Set();""")
r(t,"T.when=w;E.time(HOUR[w])}","T.when=w;if(!T.look)E.time(HOUR[w])}")
r(t,"T.ms=max(T.ms||0,performance.now()-t0);return true}","T.ms=max(T.ms||0,performance.now()-t0);if(E.ahead&&!T.q.length&&!T.nq)leg(false,true);return true}")
r(t,"T.seen=()=>stops().filter(p=>!T.left.includes(p)&&","T.seen=()=>stops().filter(p=>!T.left.includes(p)&&!(T.nq&&T.nq.includes(p))&&")
r(t,"T.legs=0;T.fixed=false;","T.legs=0;T.nq=null;T.late=0;T.fixed=false;")
r(t,"T.time=0;T.wait=0;T.parked=false;","T.time=0;T.wait=0;T.late=0;T.parked=false;")
# the tour's own cuts wait for the next stop, up to 8 s
r(t,"plan(0)&&T.tight){T.q.unshift(T.stop);hop(true)}}else hop(false);return}","plan(0)&&T.tight){T.q.unshift(T.stop);hop(true)}}else if(!E.ahead||E.there(T.nq&&T.nq[0],true)||(T.late+=dt)>8)hop(false);return}")
r(t,"/max(1,cruise())>9)hop(false);","/max(1,cruise())>9&&(!E.ahead||E.there(T.stop)||(T.late+=dt)>8))hop(false);")
r(a,"const tourTo=()=>tour.on?[tour.stop,tour.q&&tour.q[0]].filter(Boolean):[]","const tourTo=()=>tour.on?[tour.stop,tour.q&&tour.q[0]||tour.nq&&tour.nq[0]].filter(Boolean):[]")
r(a," hop(fn,long){const b=$('#dip');b.classList.add('on');setTimeout(()=>{"," hop(fn,long){const b=$('#dip');b.classList.add('on');if(AHEAD){behind_(fn);return}setTimeout(()=>{")
r(a,"const tour=makeTour({S,calm,touch,ride:RIDE,","""const AHEAD=RIDE&&!/[?&]ahead=0\\b/.test(location.search+(window.__try||'')),artOf=p=>p&&art&&art.list.find(P=>P.x==p.x&&P.z==p.z);
// is this stop here, close-up included?
const there=(p,car)=>{if(car&&tourN>=0&&!rigs[tourN]&&jobs[tourN])return false;const P=artOf(p);return!p||!P&&!!art&&art.list.length>=PIECES.length||!!P&&P.has==2&&(!P.hq||!!P.hOk||P.hNo>performance.now())};
// a phone holds one close-up at a time: once the camera has moved back from this one, it makes room for the next
// for art.js: the piece on show and the one before it (all parts of it). Only these get their close-up on the tour, and the one on show wears it from far away, so that it never changes in plain view
let onShow=null,lastShow=null;const tourArt=()=>{const P=AHEAD&&tour.on?artOf(tour.stop):null;if(P!=onShow){lastShow=P&&onShow;onShow=P}art.tour=P?[P,...art.list.filter(Q=>Q!=P&&(P.m&&Q.m==P.m||Q==lastShow||lastShow&&lastShow.m&&Q.m==lastShow.m))]:null};
// a phone has room for one close-up, and it is in use up to the fade: only download the next one, so that behind the black it just has to be unpacked
let gotHq=null;const fetchHq=N=>{if(gotHq==N)return;gotHq=N;ahead('models/art/'+(N.m||N.id)+(N.lite?'_hql':'_hq')+'.json');(async()=>{for(const k of N.hq)for(const e of['_a','_b'])try{await(await fetch('tex/hq/'+k+e+'.webp')).blob()}catch(e){}})()};
const swapHq=()=>{if(!AHEAD||!low||!art||!tour.on||tour.wait<21.5||art.hqBusy)return;const now=performance.now(),P=artOf(tour.stop),N=artOf(tourTo()[1]);if(!N||!N.hq||N.has!=2||N.hOk||N.hNo>now)return;if(P&&P.hOn){fetchHq(N);return}if(P&&P.hOk){P.hNo=now+15000;art.dropHq(P)}art.wantHq(N)};
// behind the black: jump, wait until what the camera sees there has loaded, draw the close-up once, and only then open. The car waits as well
async function behind_(fn){const fr=async n=>{while(n--)await new Promise(r=>{let d=0;const g=()=>d++||r();requestAnimationFrame(g);setTimeout(g,300)})},b=$('#dip');await new Promise(r=>setTimeout(r,380));
 try{if(state.mode!='drive'||!tour.on)return;fn();const t0=performance.now(),id=tour.legs,gone=()=>!tour.on||state.mode!='drive';tour.hold=true;await fr(2);
  const near=()=>art&&art.list.every(P=>P.has==2||P.dist>art.NEAR+P.rad),full=()=>{const P=artOf(tour.stop);return there(tour.stop)&&(!P||!P.hq||P.hOk||P.hNo>performance.now())};
  // nobody sees a slow frame here, so loading may take most of each
  const ms=pace.ms;pace.ms=80;pace.fast=low;while(!gone()&&performance.now()-t0<(low?2600:1300)&&!(near()&&full()))await fr(1);pace.ms=ms;pace.fast=false;
  const P=artOf(tour.stop);if(P&&P.hOk&&!gone()){const h=P.r||0,l=Math.max(6,P.rad*1.25);peek=[P.x+Math.sin(h)*l,Math.max(2,P.h*.4),P.z+Math.cos(h)*l,P.x,P.h*.4,P.z];await fr(2);peek=null;await fr(2)}
  window.__app.wait=performance.now()-t0}catch(e){console.error(e)}finally{peek=null;tour.hold=false;await fr(2);b.classList.remove('on')}}
const tour=makeTour({S,calm,touch,ride:RIDE,ahead:AHEAD,there,""")
r(a,"if(state.to!=null)art.stale=true;art.coming=","if(state.to!=null)art.stale=true;tourArt();swapHq();art.coming=")
b='art.js'
r(b,"P.dist<this.NEAR+P.rad+(P.isNear?6:0)).sort((a,b)=>a.dist-(a.isNear?4:0)-b.dist+(b.isNear?4:0))","P.dist<this.NEAR+P.rad+(P.isNear?6:0)+(this.tour&&P==this.tour[0]?140:0)).sort((a,b)=>a.dist-(a.isNear?4:0)-b.dist+(b.isNear?4:0)-(this.tour?(a==this.tour[0]?200:0)-(b==this.tour[0]?200:0):0))")
r(b,"<hd&&d<this.HL){","<hd&&d<this.HL&&(!this.tour||this.tour.includes(P))){")
r(b,"{const h=P==hP&&n;","{const h=(P==hP||!!this.tour&&P==this.tour[0]&&!!P.hOk)&&n;")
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
