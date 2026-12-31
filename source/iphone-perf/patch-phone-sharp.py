#!/usr/bin/env python3
"""patch-phone-sharp.py <site folder> [undo]: TRY-OUT ONLY, a switch for the sharpened picture on phones.
Off at the start: the game runs as before. On: the phone draws 62.5% of its full size (31% fewer pixels than the lowest size today)
and enlarges that with sharp edges (FSR 1, sharp.js). A small button shows on/off and the frame rate of the last 5 seconds.
Only phones (`low` and `small`). Computers, Max included, get no button and run the same lines as before. ?up=1 starts with it on."""
import sys,os,shutil
S=sys.argv[1];undo='undo' in sys.argv[2:];H=os.path.dirname(os.path.abspath(__file__))
BTN="""
// try-out: the switch for the sharpened picture, phones only
if(up)(async()=>{const nx=t=>new Promise(r=>setTimeout(r,t));while(!document.body.classList.contains('ready'))await nx(300);await nx(1500);
 // both shaders are built before the button shows, so the first tap does not stop the picture
 await prebuild(R,kd.sc,[kd.cam,up.rt],grade._fsQuad._mesh);await prebuild(R,kd.sc,[kd.cam,null],up.q._mesh);
 const b=el('button','ui');b.id='upb';b.style.cssText='left:calc(16px + var(--sl));top:calc(192px + var(--st));z-index:4;height:44px;padding:0 14px;border-radius:22px;background:#1a100bd9;font-size:14px;font-weight:600;font-variant-numeric:tabular-nums;opacity:1;visibility:visible';
 let was=dpr,T=[],n0=up.n,t0=performance.now();const say=()=>{b.textContent='Sharpened picture '+(up.off?'off':'on')+(T.length?', '+Math.round(T.reduce((a,x)=>a+x[0],0)*1000/T.reduce((a,x)=>a+x[1],0))+' fps':'');b.setAttribute('aria-pressed',!up.off)};
 const set=on=>{if(on)was=dpr;up.off=!on;if(!qv('res')){dpr=on?topDpr():Math.min(was,topDpr());auto_.a.length=0;auto_.from=null;auto_.hold=performance.now()+600}resize();T=[];n0=up.n;t0=performance.now();say()};
 b.onclick=()=>set(up.off);document.body.append(b);if(new URLSearchParams(location.search).get('up')=='1')set(true);else say();
 setInterval(()=>{const t=performance.now();if(t-t0<3000&&!document.hidden)T.push([up.n-n0,t-t0]);if(T.length>5)T.shift();n0=up.n;t0=t;say()},1000)})();
"""
P=[("import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';","import {Sharp} from './sharp.js';\nimport {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';"),
("grade.needsSwap=false;comp.addPass(grade);","grade.needsSwap=false;comp.addPass(grade);\nconst up=low&&small?new Sharp():null,outDpr=()=>up&&!up.off?Math.max(dpr,Math.min(devicePixelRatio||1,dprCap)):dpr;grade.uniforms.uGr={value:1};\nif(up){up.off=true;up.n=0;const old=grade.render.bind(grade);grade.render=(r,w,rd,...a)=>{up.n++;const on=outDpr()>dpr*1.03;grade.uniforms.uGr.value=on?0:1;if(!on)return old(r,w,rd,...a);grade.uniforms.tDiffuse.value=rd.texture;grade._fsQuad.material=grade.material;up.draw(r,q=>grade._fsQuad.render(q),grade.uniforms.uT.value,grade.uniforms.uHdr.value)}}"),
("uniform float uT,uHdr,uBl,uPhone;","uniform float uT,uHdr,uBl,uPhone,uGr;"),
("*(.012+.010*(1.-l));","*(.012+.010*(1.-l))*uGr;"),
("R.setPixelRatio(dpr);R.setSize(w,H,false);","{const o=outDpr();R.setPixelRatio(o);R.setSize(w,H,false);if(up)up.size(w*dpr,H*dpr)}"),
("mud.update(dt,R.domElement.height)","mud.update(dt,up?fullH()*dpr:R.domElement.height)"),
# while it is on, Auto keeps the size
("const topDpr=()=>Math.min(","const topDpr=()=>(up&&!up.off?.625:1)*Math.min("),
("const floorDpr=()=>{","const floorDpr=()=>{if(up&&!up.off)return topDpr();")]
f=os.path.join(S,'app.js');s=open(f,encoding='utf8').read()
if undo:
    if s.count(BTN)!=1:sys.exit('the button is not in there once')
    s=s.replace(BTN,'');P=[(b,a) for a,b in reversed(P)]
for a,b in P:
    if s.count(a)!=1:sys.exit(f'{s.count(a)} times instead of once: {a[:70]}')
    s=s.replace(a,b)
if not undo:s+=BTN
open(f,'w',encoding='utf8').write(s)
g=os.path.join(S,'sharp.js')
os.remove(g) if undo and os.path.exists(g) else None if undo else shutil.copy(os.path.join(H,'sharp','sharp.js'),g)
print('undone' if undo else 'done')
