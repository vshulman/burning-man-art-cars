#!/usr/bin/env python3
# python3 patch-ride.py <site folder> [undo] : passenger shots, intro with loading bar, start on the move, other art and cars each time.
# Exact text swaps in tour.js, app.js, cars.js, index.html. Writes nothing if a text has moved. ?ride=0 in the address gives the tour as it was
import sys,os
E={}
def r(f,a,b): E.setdefault(f,[]).append((a,b))
# ---------- tour.js
t='tour.js'
r(t,"T={on:false,path:[],i:0,stop:null,next:null,left:[],","T={on:false,hold:false,riding:0,q:[],path:[],i:0,stop:null,next:null,left:[],")
r(t,"const take=(x,z)=>{let b=null","const near4=(x,z,n)=>{const l=L.filter(p=>T.left.includes(p)),f=l.filter(p=>!T.old.includes(p.n)),o=(f.length>1?f:l).sort((a,b)=>hypot(a.x-x,a.z-z)-hypot(b.x-x,b.z-z)).slice(0,n),b=o[Math.floor(Math.random()*o.length)];if(b){T.left=T.left.filter(p=>p!=b);E.note(b.n)}return b};if(E.ride){\n   // somewhere else every time: any piece to begin with, then one of the four nearest to it\n   const A=near4(0,0,99),B=near4(A.x,A.z,4),C=B&&Math.random()<.5?near4(B.x,B.z,4):null;T.q=[A,B,C].filter(Boolean);T.legs++;return true}\n  const take=(x,z)=>{let b=null")
r(t,"T.time=0;T.wait=0;T.parked=false;T.takes=0;","T.time=0;T.wait=0;T.parked=false;T.takes=0;T.rideAt=E.ride&&!E.calm&&!((T.drives=(T.drives||0)+1)%2)==T.even?4:1e9;")
r(t,"E.hop(()=>{hopping=0;if(!T.on)return;","E.hop(()=>{hopping=0;T.riding=0;if(!T.on)return;")
r(t,"&&T.q[0])arriveAt(T.q[0]);else{","&&T.q[0])arriveAt(T.q[0],fresh&&E.ride?7:0);else{")
r(t," function arriveAt(p){const r=ring(p),O=blocks(p),W=E.world().solid,D=r+min(26,10+cruise()*2);let b=null,bc=1e9;for(let i=0;i<24;i++){const a=i/24*TAU+Math.random()*.2,x=p.x+cos(a)*D,z=p.z+sin(a)*D;let c=Math.random()*2;",
" // far: that many seconds of driving out instead, at full speed, with a clear way there\n function arriveAt(p,far){const r=ring(p),O=blocks(p),W=E.world().solid,D=r+(far?max(12,cruise()*far+8):min(26,10+cruise()*2));let b=null,bc=1e9;for(let i=0;i<24;i++){const a=i/24*TAU+Math.random()*.2,x=p.x+cos(a)*D,z=p.z+sin(a)*D;let c=Math.random()*2;if(far)for(const o of O){const u=cl((o[0]-x)*-cos(a)+(o[1]-z)*-sin(a),0,D-r);if(hypot(x-cos(a)*u-o[0],z-sin(a)*u-o[1])<o[2]+2)c+=9}")
r(t,"put(b[0],b[1],atan2(-sin(t),cos(t)));plan(0)}","put(b[0],b[1],atan2(-sin(t),cos(t)));if(far){const v=cruise()*.9;S.vx=cos(S.h)*v;S.vz=-sin(S.h)*v;S.v=v}plan(0)}")
r(t,"T.legs=0;T.fixed=false;hopping=0;car=E.car();T.path=[];T.first=1;if(leg(true)&&plan(out))E.ready()};",
"T.legs=0;T.fixed=false;hopping=0;fading=0;T.riding=0;T.drives=0;T.even=false;T.old=E.ride?E.old():[];car=E.car();T.path=[];T.first=1;if(!leg(true))return;if(E.ride)arriveAt(T.q[0],12);else if(!plan(out))return;E.ready()};")
r(t,"T.stopIt=()=>{T.on=false;","T.stopIt=()=>{T.on=T.hold=false;T.riding=0;")
r(t,"k=max(T.i,T.near-11);","k=max(T.i,T.near-(E.ride?cl(Math.round(cruise()*1.4),4,11):11));")
r(t,"let car=null,blk=0,","let fading=0,car=null,blk=0,")
r(t,"  if(T.time>13&&(T.near-T.i)*2/max(1,cruise())>9)hop(false);",
"""  if(T.time>13&&(T.near-T.i)*2/max(1,cruise())>9)hop(false);
  // every other drive: along as a passenger for a while, and out again before the piece fills the window
  if(!hopping&&!fading){if(T.riding){T.riding+=dt;if((T.near-T.i)*2<max(6,cruise()*2.4)||T.riding>10||T.parked)fade(()=>{T.riding=0;T.sh=null})}
   else if(T.time>T.rideAt){const left=(T.near-T.i)*2;if(left>max(6,cruise()*2.4)+cruise()*3.5&&abs(S.v)>.4){fade(()=>{T.riding=1;T.ry=null});T.rideAt=1e9}else if(T.time>9)T.rideAt=1e9}}""")
r(t," const clearOf=(x,z,m)=>"," const fade=fn=>{fading=1;const n=T.legs;E.fade(()=>{fading=0;if(T.on&&!hopping&&n==T.legs)fn()})};\n const clearOf=(x,z,m)=>")
r(t," T.at=()=>T.i>T.near-7;",""" // the passenger's view. eye: where the seat is now. Looks ahead, turned a little towards the piece, and keeps the horizon steady while the car rocks
 T.seat=(dt,P,asp,yaw,eye)=>{const p=T.stop,l=hypot(p.x-eye.x,p.z-eye.z),d=wrap(atan2(eye.z-p.z,p.x-eye.x)-S.h),lim=car.ride?.[3]??.5,to=cl(d,-lim,lim)*smooth((2.4-abs(d))/1.2),up=cl((reach(p).h*.35-eye.y)/max(20,l),-.1,.05);if(T.ry==null)Object.assign(T,{ry:to,vry:0,ru:up,vru:0});ease(T,'ry',to,2.2,dt,.3);ease(T,'ru',up,2.2,dt);
  const h=S.h+T.ry+yaw;P.p.copy(eye);P.t.set(eye.x+cos(h)*10,eye.y+T.ru*10-.25,eye.z-sin(h)*10);P.fov=asp<1.05?72:60;P.ox=P.oy=0;P.roll=-S.roll*.4};
 T.at=()=>T.i>T.near-7;""")
r(t," T.cut=()=>{V.p="," T.cut=()=>{if(T.riding){T.riding=0;T.sh=null;return}V.p=")
# ---------- cars.js: where a passenger sits or stands, when that isn't simply beside the driver
R={'abraxas':(-2.2,4.7,.5),'axolotl':(-.7,7.1,-.1),'burnstream-lighthouse':(.25,7.35,1.0),'dont-panic':(.2,5.1,.4),'heavy-meta':(.5,4.45,.95),'la-contessa':(3.4,6.1,.5),'mayan-warrior':(4.5,5.75,0),'mister-fusion':(-.75,1.9,0),'neverwas-haul':(1.3,3.4,.45),'robot-heart':(2.6,5.4,1.0),'sepia-lux':(.3,2.6,.45),'nautilus':(-.6,3.6,.6),'baaahs':(2.4,2.08,.25,.35),
 # a fourth number: how far the view may turn to the side, where a wall is close
 'retroman':(.08,1.68,.3,.12),'ghost':(.22,1.7,.12,.25),'lucy-escargo':(1.5,2.25,.55,.25)}
c='cars.js';CARS=R
# ---------- app.js
a='app.js'
r(a,"const s=state.mode=='drive'&&state.view==3&&!tour.on?rig:null;","const s=state.mode=='drive'&&(tour.on?tour.riding:state.view==3)?rig:null;")
r(a,"const wide=innerWidth/innerHeight,n=Math.max(0,1.05-wide);P.roll=0;","const wide=innerWidth/innerHeight,n=Math.max(0,1.05-wide);if(peek){cam.clearViewOffset();cam.position.set(peek[0],peek[1],peek[2]);cam.fov=44;cam.lookAt(peek[3],peek[4],peek[5]);cam.updateProjectionMatrix();return}P.roll=0;")
r(a,"let seated=null;function camera(","let peek=null,seated=null;function camera(")
r(a,"  if(tour.on&&tour.path.length){","  if(tour.riding&&tour.stop){const q=C.ride||[C.seat[0]-.1,C.seat[1],-C.seat[2]];tour.seat(dt,P,wide,cc.yaw,tmp.set(q[0],q[1],q[2]).applyMatrix4(rig.body.matrixWorld));bl=1}\n  else if(tour.on&&tour.path.length){")
r(a," if(tour.on&&dt>0)try{tour.tick(dt)}"," if(tour.on&&dt>0&&!tour.hold)try{tour.tick(dt)}")
r(a,"for(let i=0;i<n&&dt>0;i++)drive(dt/n);place();","for(let i=0;i<n&&dt>0&&!tour.hold;i++)drive(dt/n);place();")
r(a,"const tour=makeTour({S,calm,touch,","""const RIDE=!/[?&]ride=0\\b/.test(location.search+(window.__try||''));
// what the last tours showed on this device, so that the next one goes somewhere else
const past=(k,v,n)=>{let a=[];try{a=JSON.parse(kept(k)||'[]')}catch(e){}if(v!=null){a=[...a.filter(x=>x!=v),v].slice(-n);keep(k,JSON.stringify(a))}return a};
const tour=makeTour({S,calm,touch,ride:RIDE,old:()=>past('artcars-tour-art'),note:n=>past('artcars-tour-art',n,18),
 fade(fn){const b=$('#dip');b.classList.add('on');setTimeout(()=>{fn();requestAnimationFrame(()=>requestAnimationFrame(()=>b.classList.remove('on')))},360)},""")
r(a,"tourD=CARS.map((_,i)=>i).sort(()=>Math.random()-.5);","{const o=RIDE?past('artcars-tour-car'):[],k=i=>o.includes(CARS[i].id)?1+o.indexOf(CARS[i].id):0;tourD=CARS.map((_,i)=>i).sort(()=>Math.random()-.5).sort((a,b)=>k(a)-k(b))}")
r(a,"tourD=tourD.filter(k=>k!=i);go(i);S.vy=S.pv=0}","tourD=tourD.filter(k=>k!=i);go(i);if(RIDE)past('artcars-tour-car',CARS[i].id,14);S.vy=S.pv=0}")
r(a,"function setTour(v,leave,seen){if(v==tour.on)return;if(v){","""// before the tour: a card about the car that was picked, while the car, the first stops, their close-ups and the next car load and are drawn once out of sight.
// Ends as soon as all is there, never before the card can be read, and after 10 s in any case (later only if the car itself is still on its way)
let intro=0;async function startTour(){const id=++intro,t0=performance.now(),sec=()=>(performance.now()-t0)/1000,ti=$('#ti'),bar=$('#tib'),wait=m=>new Promise(r=>setTimeout(r,m)),gone=()=>id!=intro||!tour.on,fr=async n=>{while(n--)await new Promise(r=>{let d=0;const g=()=>d++||r();requestAnimationFrame(g);setTimeout(g,400)})};
 const was=state.sel,o=past('artcars-tour-car'),fresh=CARS.map((_,i)=>i).filter(i=>i!=was&&!o.includes(CARS[i].id));let n=fresh[Math.floor(Math.random()*fresh.length)]??(was+7)%CARS.length;
 const card=i=>{const c=CARS[i],q=ti.querySelector('.pic').style;q.backgroundPosition=i*100/(CARS.length-1)+'% 0';q.backgroundSize=CARS.length*100+'% 100%';ti.querySelector('h2').textContent=c.n;ti.querySelector('.by').textContent=c.y+', '+c.by;ti.querySelector('.tx').textContent=c.b;ti.querySelector('dl').replaceChildren(...facts(c))};
 let top=0;const show=v=>{top=Math.max(top,Math.min(1,v));bar.style.transform=`scaleX(${top.toFixed(3)})`;ti.setAttribute('aria-valuenow',Math.round(top*100))};bar.style.transition='none';bar.style.transform='scaleX(0)';bar.offsetWidth;bar.style.transition='';
 card(n);ti.classList.add('on');tour.on=tour.hold=true;document.body.classList.add('touring');$('#trb').setAttribute('aria-pressed',true);const ms=pace.ms;pace.ms=80;tourN=n;tourD=[];
 try{const got_=i=>rigs[i]?1:Math.min(.9,(got['c'+i]||0)/(PACK[CARS[i].file]||CARS[i].size)*.9);await wait(420);if(gone())return;ensure(n);while(!rigs[n]&&(sec()<20||jobs[n]&&sec()<90)){show(got_(n)*.4);await wait(60);if(gone())return}
  if(!rigs[n]){n=was;card(n)}if(state.mode!='drive')setMode('drive');if(state.mode!='drive'){tour.hold=false;tour.on=false;return setTour(false,true)}
  inp.touch=false;cc.yaw=0;artOff();for(const p of world.places)p.seen=0;map.set(false);window.__app.introLog=[['car',+sec().toFixed(1)]];if(n!=state.sel)go(n);S.vy=S.pv=0;past('artcars-tour-car',CARS[n].id,14);tour.start(0);last=null;kd.lw=null;dug=0;cc.h=S.h;bl=1;glT=csT=0;reflectDue=.1;
  const find=p=>p&&art&&art.list.find(P=>P.x==p.x&&P.z==p.z),A=(p,hq)=>{if(!p)return 1;const P=find(p);return!P?0:P.has!=2?.3:!hq||!P.hq||P.hOk||P.hNo>performance.now()?1:.6};
  for(;;){const v=[A(tour.stop,true),A(tour.q[0],!low),life?1:0,tourN>=0?got_(tourN):1],s=.4+v[0]*.25+v[1]*.12+v[2]*.04+v[3]*.14;show(s);(window.__app.introLog||=[]).push([+sec().toFixed(1),...v.map(x=>+x.toFixed(1))]);if(v.every(x=>x==1)||sec()>9)break;await wait(60);if(gone())return}
  // everything is drawn once where nobody sees it: the first use of a shader or a picture makes a frame late
  for(const p of[tour.q[0],tour.stop]){const P=find(p);if(!P)continue;const h=P.r||0;for(const d of[2.2,1.25]){const l=Math.max(6,P.rad*d);peek=[P.x+Math.sin(h)*l,Math.max(2,P.h*.4),P.z+Math.cos(h)*l,P.x,P.h*.4,P.z];await fr(3);if(gone())return}}
  peek=null;window.__app.introLog.push(['drawn',+sec().toFixed(1)]);tour.riding=1;tour.ry=null;await fr(3);tour.riding=0;tour.sh=null;show(1);{let k=0,p=performance.now();while(k<5&&sec()<10){await fr(1);const q=performance.now();k=q-p<45?k+1:0;p=q}}while(sec()<4.5){await wait(60);if(gone())return}await wait(250)
 }catch(e){console.error(e)}finally{pace.ms=ms;peek=null;if(id==intro){tour.riding=0;tour.hold=false;tour.sh=null;ti.classList.remove('on');window.__app.intro=sec();loud()}}}
addEventListener('keydown',e=>{if(e.code=='Escape'&&tour.on&&tour.hold){e.stopImmediatePropagation();setTour(false)}},true);
function setTour(v,leave,seen){if(v==tour.on)return;if(!v){intro++;peek=null;if(state.mode!='drive')leave=true;$('#ti').classList.remove('on')}if(v&&RIDE&&!seen){if(!rigs[state.sel]||rig!=rigs[state.sel])return;if(hear){const h=hear;hear=null;h.remove()}startTour();return}if(v){""")
r(a,"(async()=>{const K=['','&smooth=0'],N=['new','old'],","(async()=>{const K=['','&ride=0','&smooth=0&ride=0'],N=['new','as before','oldest'],")
r(a,"put('artcars-try',K[(i+1)%2])","put('artcars-try',K[(i+1)%3])")
# ---------- index.html
h='index.html'
r(h,"#aud{position:fixed;","#ti{position:fixed;inset:0;z-index:8;background:#140b07;display:grid;place-content:center;justify-items:stretch;padding:24px calc(24px + var(--sr)) calc(24px + var(--sb)) calc(24px + var(--sl));opacity:0;visibility:hidden;transition:opacity .4s,visibility .4s}#ti.on{opacity:1;visibility:visible}#ti>div{width:min(420px,calc(100vw - 48px))}#ti .pic{aspect-ratio:4/3;border-radius:8px;background-image:url(garage.webp);margin-bottom:18px}#ti small{font-size:15px;color:#ffb27a}#ti h2{font-size:clamp(34px,5vw,46px);margin:2px 0 4px}#ti p{margin:0}#ti .by{color:var(--dim);font-size:15px}#ti .tx{margin-top:12px;font-size:18px;line-height:1.4}#ti dl{display:flex;flex-wrap:wrap;gap:6px 28px;margin:14px 0 0}#ti dt{font-size:13px;color:var(--dim)}#ti dd{margin:0;font-weight:600}#ti .tb{height:6px;border-radius:6px;background:#fbf1e240;overflow:hidden;margin:22px 0 12px}#tib{display:block;height:100%;background:var(--hot);transform:scaleX(0);transform-origin:0 0;transition:transform .35s linear}#ti .hp{font-weight:600;font-size:15px}@media(max-height:620px) and (min-aspect-ratio:1/1){#ti>div{width:min(760px,calc(100vw - 48px));display:grid;grid-template-columns:42% 1fr;column-gap:26px;align-items:center}#ti .pic{margin:0}#ti .tx{margin-top:8px;font-size:16px}#ti .tb{margin:14px 0 8px}#ti dl{margin-top:8px}}\n#aud{position:fixed;")
r(h,"#load,#hear,#dip,#aud,#shn)","#load,#hear,#dip,#aud,#ti,#shn)")
r(h,":is(.shade,#dip,#load){top",":is(.shade,#dip,#load,#ti){top")
r(h,'<div id="load">','<div id="ti" role="progressbar" aria-label="Getting the art tour ready" aria-valuemin="0" aria-valuemax="100"><div><div class="pic"></div><div><small>Your ride for this tour</small><h2></h2><p class="by"></p><p class="tx"></p><dl></dl><div class="tb"><i id="tib"></i></div><p class="hp">Better with audio</p></div></div></div><div id="load">')
if __name__=='__main__':
    site=sys.argv[1];undo='undo' in sys.argv[2:];out={};bad=0
    # live: a site without the try-out's "Art tour: new / old" button
    if 'live' in sys.argv[2:]: E[a]=[q for q in E[a] if 'artcars-try' not in q[0] and 'const K=[' not in q[0]]
    s=open(os.path.join(site,c),encoding='utf8').read()
    import re
    for i,p in CARS.items():
        m=re.search(r"\{id:'"+re.escape(i)+r"'.*?(seat:\[[^\]]*\])",s,re.S)
        if not m: print('no such car here, skipped:',i);continue
        k=m.group(1);w=k+',ride:['+','.join(f'{x:g}' for x in p)+']'
        st=m.start(1)
        if undo: s=s[:m.end(1)]+re.sub(r'^,ride:\[[^\]]*\]','',s[m.end(1):])
        elif s[m.end(1):].startswith(',ride:'): print('already in',i);bad=1
        else: s=s[:st]+w+s[m.end(1):]
    out[c]=s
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
