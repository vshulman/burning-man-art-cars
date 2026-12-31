#!/usr/bin/env python3
# Find art: a page with every piece on the playa, "Take me there" and "Guide me".
# python3 install.py <site folder>, once. Writes nothing if a spot it needs has changed.
import sys,os,shutil
if len(sys.argv)<2: sys.exit('which site folder?')
d=sys.argv[1];me=os.path.dirname(os.path.abspath(__file__))
F={n:open(os.path.join(d,n),encoding='utf8').read() for n in('index.html','app.js','map.js')}
if "'./directory.js'" in F['app.js']: sys.exit('already in')
def r(f,a,b):
    if F[f].count(a)!=1: sys.exit(f'{f}: stopped, nothing written: found {F[f].count(a)} times: {a[:90]}')
    F[f]=F[f].replace(a,b)
# page
END='</style><script>\n// iPhone Safari' if '</style><script>\n// iPhone Safari' in F['index.html'] else '</style></head>'
r('index.html',END,''.join(open(os.path.join(me,n),encoding='utf8').read() for n in('directory.css','phone.css'))+END)
r('index.html','<button id="share">Share</button>','<button id="share">Share</button><button id="dirb" aria-haspopup="dialog">Find art</button>')
r('index.html',':not(#exit):not(#share)',':not(#exit):not(#dirb):not(#share)')
r('index.html','<button id="hear" hidden>','<div id="guide" class="ui"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1.500 21.500 22 12 17.200 2.500 22z"/></svg><div><b></b><span></span></div><button aria-label="Stop guiding" title="Stop guiding"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5 5 19"/></svg></button><i role="status"></i></div><button id="hear" hidden>')
r('index.html','<link rel="modulepreload" href="garage.js">','<link rel="modulepreload" href="garage.js"><link rel="modulepreload" href="directory.js"><link rel="modulepreload" href="phone.js">')
# map: a ring around the piece you are being led to, and a line to it
r('map.js','function draw(me,cars){','function draw(me,cars,to){')
r('map.js',"  // the other cars, on top of the places.","""  if(to){const x=to.x*k,y=to.z*k;g.strokeStyle=HOT;g.lineWidth=big?2:1.5;g.setLineDash([3,4]);g.beginPath();g.moveTo(me.x*k,me.z*k);g.lineTo(x,y);g.stroke();g.setLineDash([]);dot(x,y,2.6*s,HOT);g.lineWidth=big?2.5:2;g.beginPath();g.arc(x,y,(W<90?4.5:6)*s,0,TAU);g.stroke()}
  // the other cars, on top of the places.""")
r('map.js',"places.filter(p=>p.n).sort((a,b)=>(b.k","places.filter(p=>p.n).sort((a,b)=>!!to&&(b.n==to.n)-(a.n==to.n)||(b.k")
r('map.js','tick(dt,me,cars){if((due-=dt)>0)return;due=.1;draw(me,cars())}','tick(dt,me,cars,to){if((due-=dt)>0)return;due=.1;draw(me,cars(),to)}')
# code
r('app.js',"import {makeGarage} from './garage.js';","import {makeGarage} from './garage.js';\nimport {makeDirectory} from './directory.js';\nimport {makePhoneMenu} from './phone.js';")
# the speed sign rests beside the map where the camera icon is hidden
r('app.js',"if(x<96){x=s.left+4;y=s.top+64}","if(!s.width){const e=$('#exit').getBoundingClientRect();const l=innerHeight<561;x=e.right+(l?134:84);y=e.top+(l?82:2)}else if(x<96){x=s.left+4;y=s.top+64}")
r('app.js',"$('#stick').addEventListener('pointerdown',()=>menu(false));","$('#stick').addEventListener('pointerdown',()=>menu(false));makePhoneMenu({menu});")
r('app.js','map.tick(dt,{x:S.pos.x,z:S.pos.z,h:S.h},mapCars)}','map.tick(dt,{x:S.pos.x,z:S.pos.z,h:S.h},mapCars,guide.to);if(guide.to)guide.tick(dt,S.pos,cam.getWorldDirection(gdir),C.hit)}')
r('app.js',"$('#swn').onclick=()=>garage(true);","""// ---- find art: go to a piece at once, or be led there
const gdir=new V3(),wheel=async()=>{if(!rigs[state.sel]){await ensure(state.sel);if(!rigs[state.sel])return false}if(rig!=rigs[state.sel])select(state.sel);if(tour.on)setTour(false);if(state.mode!='drive')setMode('drive');map.set(false);return state.mode=='drive'};
const guide=makeDirectory({PIECES,me:()=>S.pos,driving:()=>state.mode=='drive',
 async lead(p){if(await wheel())guide.start(p)},
 async take(p){guide.stop();const b=$('#dip');b.classList.add('on');const t=performance.now();try{if(!await wheel())return;await new Promise(r=>setTimeout(r,Math.max(0,380-performance.now()+t)));if(state.mode!='drive')return;
  // far enough back for the whole piece, but near enough for its text. The showcase camera stands beside the car, the others behind it
  // the triangle of camera, car and piece
  const A=everyCar(),tall=innerWidth<innerHeight,gap=clamp(p.h*2.6-C.chase-p.rad-C.hit-4,0,17),D=p.rad+C.hit+4+gap,c=C.chase*1.06,
   // f: how far from the middle of the picture the piece shows, further beside a long car. w: the turn that puts it there
   f=tall?.15:.30+clamp(C.w*.01,.03,.15),w=f+Math.asin(Math.min(1,c*Math.sin(f)/D)),to={x:p.x,z:p.z,r:p.rad,gap,...(state.view?{turn:w+.22}:{side:w})};
  if(!state.view)cc.side=C.sf||(C.view[2]<0?-1:1);const q=parkAt(C,world.solid,Object.values(A).filter(r=>r!=rig),true,to);S.pos.set(q.x,0,q.z);S.h=q.h;S.v=S.vx=S.vz=S.st=S.y=S.vy=S.roll=S.pitch=S.rv=S.pv=0;
  for(const w of world.places)if(w.x==p.x&&w.z==p.z)w.seen=0;last=null;kd.lw=null;dug=0;cc.h=S.h;cc.yaw=0;shot.t=0;bl=1;glT=csT=0;reflectDue=.1;if(art)art.stale=true;artOff();palNear()}
  finally{requestAnimationFrame(()=>requestAnimationFrame(()=>b.classList.remove('on')))}}});window.__app.guide=guide;
$('#swn').onclick=()=>garage(true);""")
F['link.js']=open(os.path.join(d,'link.js'),encoding='utf8').read()
r('link.js',"export function parkAt(c,solid,cars,drive){if(link.place.h!=null)return parkExact(link.place,c,solid,cars);const p=link.place,","// to: a place other than the one in the address: {x,z,r}, gap: metres further out, side: how far the camera stands to the side, turn: how the car is turned from the line to the place\nexport function parkAt(c,solid,cars,drive,to){if(!to&&link.place.h!=null)return parkExact(link.place,c,solid,cars);const p=to||link.place,")
r('link.js','p.r+c.hit+4+e','p.r+c.hit+4+(p.gap||0)+e')
r('link.js','const b=(p.r?a:o)+.22,','const b=(p.r?a:o)+(p.side??.22),')
r('link.js','-b-Math.PI+(touch?.8:','-b-Math.PI+(p.turn??(touch?.8:')
r('link.js','*1.98):-b-Math.atan2','*1.98)):-b-Math.atan2')
for n in F: open(os.path.join(d,n),'w',encoding='utf8').write(F[n])
shutil.copy(os.path.join(me,'directory.js'),d);shutil.copy(os.path.join(me,'phone.js'),d);shutil.copytree(os.path.join(me,'art-cards'),os.path.join(d,'art-cards'),dirs_exist_ok=True)
print('Find art is in')
