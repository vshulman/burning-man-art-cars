#!/usr/bin/env python3
"""hold.py <site before the size patch> [undo]. "Take me there" stays dark, with the caption "Loading playa..." after half a second, until the piece and the art around it are loaded
and everything of them in the picture was drawn once. At most 8 s (phones 9 s, 12 s right after Drive while the playa still loads). ?hold=0 : as before. Changes app.js and art.js, writes nothing if a line moved."""
import sys,os
S=sys.argv[1];U='undo' in sys.argv[2:]
E={'art.js':[
 ("  if(early){const run=async(_,i)=>{while(i>2&&!pace.rush&&L.length)","  this.todo=L;if(early){const run=async(_,i)=>{while(i>2&&!pace.rush&&L.length)"),
],'app.js':[
 ("pace.rush=gate.rush=near_.on&&aheadOn;","pace.rush=gate.rush=near_.on&&aheadOn||!!taking;"),
 ("// ---- find art: go to a piece at once, or be led there\n","""// ---- find art: go to a piece at once, or be led there
// After a jump the picture stays dark until the piece and the art around it are there and all of it in the picture was drawn once. Not longer than the limit, so nobody gets stuck. ?hold=0 : as before
let taking=null;const HOLD=early&&!/[?&]hold=0\\b/.test(location.search+(window.__try||''));
async function arrive(p){const t0=performance.now(),max=near_.on?12000:low?9000:8000,me=taking={},b=$('#lpl'),bar=b.firstElementChild.firstElementChild,fr=()=>new Promise(r=>{let d=0;const g=()=>d++||r();requestAnimationFrame(g);setTimeout(g,300)}),F=new THREE.Frustum(),M=new THREE.Matrix4(),on=()=>taking==me&&state.mode=='drive'&&!tour.on;
 const near=q=>Math.hypot(q.x-p.x,q.z-p.z)-(q.rad||0),ALL=PIECES.filter(q=>near(q)<(low?140:260)),ms=pace.ms;let seen=0,top=0,bad=0;
 // what shows in the picture and was not drawn yet
 const miss=P=>{let n=0;P.G.traverseVisible(o=>{if(o.isMesh&&(!o.frustumCulled||F.intersectsObject(o))&&!gate.drawn(o))n++});return n};
 art&&art.todo&&art.todo.sort((a,b)=>near(a)-near(b));tour.hold=true;
 try{while(on()&&performance.now()-t0<max){pace.ms=60;await fr();cam.updateMatrixWorld();F.setFromProjectionMatrix(M.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse));
   const P=artOf(p),L=ALL.map(artOf).filter(Boolean);for(const q of L)if(q==P||q.isNear)q.G.traverse(o=>{if(o.isMesh)o.userData.first=1});bad=L.reduce((n,q)=>n+miss(q),0);
   const parts=[L.length/ALL.length,L.filter(q=>q.has==2||q.dist>art.LOAD*.8+q.rad).length/ALL.length,P&&P.isNear?1:0,!P||P.hq&&!P.hOk&&!(P.hNo>performance.now())?0:1,bad||L.length<ALL.length?0:1],all=parts.reduce((a,c)=>a+c)/parts.length;
   if(!near_.on){const t=performance.now()-t0;if(t>500)b.classList.add('on');top=Math.max(top,all*.9,t/max*.9);bar.style.transform=`scaleX(${top.toFixed(3)})`}
   if(all>.999){if(++seen>2)break}else seen=0}}
 catch(e){console.error(e)}finally{window.__app.took={ms:Math.round(performance.now()-t0),done:seen>2,bad};if(taking==me){taking=null;pace.ms=ms;if(!tour.on)tour.hold=false;last=null;if(!near_.on)b.classList.remove('on')}}}
"""),
 ("!!behind||near_.on||CARS.some(","!!behind||near_.on||!!taking||CARS.some("),
 ("reflectDue=.1;if(art)art.stale=true;artOff();palNear()}\n  finally{requestAnimationFrame(()=>requestAnimationFrame(()=>b.classList.remove('on')))}}});","reflectDue=.1;if(art)art.stale=true;artOff();palNear();if(HOLD)await arrive(p)}\n  finally{requestAnimationFrame(()=>requestAnimationFrame(()=>{if(!taking)b.classList.remove('on')}))}}});"),
]}
out={}
for f,L in E.items():
    t=open(os.path.join(S,f),encoding='utf-8').read()
    for a,b in L:
        if U:a,b=b,a
        if t.count(a)!=1: sys.exit(f"{f}: {t.count(a)}x {a[:70]!r}, nothing written")
        t=t.replace(a,b)
    out[f]=t
for f,t in out.items(): open(os.path.join(S,f),'w',encoding='utf-8').write(t)
print('undone' if U else 'installed')
