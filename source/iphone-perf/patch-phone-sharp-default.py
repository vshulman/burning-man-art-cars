#!/usr/bin/env python3
"""patch-phone-sharp-default.py <site folder> [undo]: the sharpened picture is the normal picture on phones (2026-12-31).
A phone draws 62.5% of its full size and enlarges that with sharp edges (FSR 1, sharp.js). Settings, Advanced has a row to switch it off, remembered on that phone.
?up=0 in the address switches it off for one visit. Max on a phone draws the full size without it. Computers run the same lines as before.
A site that has the try-out button (patch-phone-sharp.py) needs `patch-phone-sharp.py <site> undo` first."""
import sys,os,shutil
S=sys.argv[1];undo='undo' in sys.argv[2:];H=os.path.dirname(os.path.abspath(__file__))
P=[("import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';","import {Sharp} from './sharp.js';\nimport {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';"),
("grade.needsSwap=false;comp.addPass(grade);","""grade.needsSwap=false;comp.addPass(grade);
// phones: fewer pixels are drawn, and the last pass enlarges them with sharp edges (sharp.js). up.off: switched off, or Max
const up=low&&small?new Sharp():null,UPK=.625,outDpr=()=>up&&!up.off?Math.max(dpr,Math.min(devicePixelRatio||1,dprCap)):dpr;grade.uniforms.uGr={value:1};
if(up){dpr*=UPK;up.off=false;const old=grade.render.bind(grade);grade.render=(r,w,rd,...a)=>{const on=outDpr()>dpr*1.03;grade.uniforms.uGr.value=on?0:1;if(!on)return old(r,w,rd,...a);grade.uniforms.tDiffuse.value=rd.texture;grade._fsQuad.material=grade.material;up.draw(r,q=>grade._fsQuad.render(q),grade.uniforms.uT.value,grade.uniforms.uHdr.value)};
 // the shaders for the other setting are built after the start, so that switching does not stop the picture
 (async()=>{const nx=t=>new Promise(r=>setTimeout(r,t));while(!document.body.classList.contains('ready'))await nx(300);await nx(1500);await prebuild(R,kd.sc,[kd.cam,up.rt],grade._fsQuad._mesh);await prebuild(R,kd.sc,[kd.cam,null],grade._fsQuad._mesh);await prebuild(R,kd.sc,[kd.cam,null],up.q._mesh)})().catch(console.error)}"""),
("uniform float uT,uHdr,uBl,uPhone;","uniform float uT,uHdr,uBl,uPhone,uGr;"),
("*(.012+.010*(1.-l));","*(.012+.010*(1.-l))*uGr;"),
("R.setPixelRatio(dpr);R.setSize(w,H,false);","{const o=outDpr();R.setPixelRatio(o);R.setSize(w,H,false);if(up)up.size(w*dpr,H*dpr)}"),
("mud.update(dt,R.domElement.height)","mud.update(dt,up?fullH()*dpr:R.domElement.height)"),
("const topDpr=()=>Math.min(","const topDpr=()=>(up&&!up.off?UPK:1)*Math.min("),
("const floorDpr=()=>{","const floorDpr=()=>{if(up&&!up.off)return topDpr();"),
("['res','Resolution',[['Auto',0],['50%',.5],['75%',.75],['Full',1]]]],Q={","['res','Resolution',[['Auto',0],['50%',.5],['75%',.75],['Full',1]]],...(up?[['up','Sharpened picture',[['Off',0],['On',1]]]]:[])],Q={up:1,"),
("const qv=k=>","{const u=new URLSearchParams(location.search).get('up');if(up&&u)Q.up=u=='0'?0:1}\nconst qv=k=>"),
("function applyQ(){if(!fl)return;","function applyQ(){if(!fl)return;if(up&&up.off==!!Q.up){up.off=!Q.up;if(!qv('res'))dpr=topDpr();resize()}"),
("const ADV=['fgrade','fbri','drft','res','fps'];","const ADV=['fgrade','fbri','drft','res','fps','up'];"),
("const MAXQ={","const MAXQ={up:0,")]
f=os.path.join(S,'app.js');s=open(f,encoding='utf8').read()
if not undo and "from './sharp.js'" in s:sys.exit('sharp.js is already in use here: undo patch-phone-sharp.py first')
if undo:P=[(b,a) for a,b in reversed(P)]
for a,b in P:
    if s.count(a)!=1:sys.exit(f'{s.count(a)} times instead of once: {a[:70]}')
    s=s.replace(a,b)
open(f,'w',encoding='utf8').write(s);g=os.path.join(S,'sharp.js')
if undo:os.path.exists(g) and os.remove(g)
else:shutil.copy(os.path.join(H,'sharp','sharp.js'),g)
print('undone' if undo else 'done')
