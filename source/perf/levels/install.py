#!/usr/bin/env python3
"""install.py <site folder> : the levels Low, Medium, High and Auto on computers as the owner approved them (card, 2027-01-01, 17:33 Pacific). Phones and tablets are untouched.
Run once, on 40 or later, before or after the size patch. ?cheap=0 shows full fire and full reflections everywhere, for comparing."""
import sys,os
D=sys.argv[1]
def sub(f,L):
    p=os.path.join(D,f);s=open(p,encoding='utf-8').read()
    if 'cheapQ' in s: sys.exit(f+': already in')
    for a,b in L:
        if s.count(a)!=1: sys.exit(f'{f}: {s.count(a)} times: {a[:90]}')
        s=s.replace(a,b)
    return p,s
W=[sub('app.js',[
# ---- lamps: a lamp that doesn't reach a spot, or shines on it from behind, is skipped there. No pixel changes
("R.info.autoReset=false;","// computers: a lamp that doesn't reach a spot, or shines on it from behind, is skipped there. The picture stays the same to the last pixel\n"
 "if(!low){const C=THREE.ShaderChunk,k='lights_fragment_begin',s=(a,b)=>{if(!C[k].includes(a))console.error('lamps: no anchor '+a);C[k]=C[k].split(a).join(b)};for(const a of['getPointLightInfo( pointLight, geometryPosition, directLight );','getSpotLightInfo( spotLight, geometryPosition, directLight );','getDirectionalLightInfo( directionalLight, directLight );'])s(a,a+'\\n\\t\\tdirectLight.visible = directLight.visible && ( dot( geometryNormal, directLight.direction ) > 0.0 || dot( geometryClearcoatNormal, directLight.direction ) > 0.0 );');\n"
 " s('RE_Direct( directLight, geometryPosition','if( directLight.visible && any( greaterThan( directLight.color, vec3( 0.0 ) ) ) ) RE_Direct( directLight, geometryPosition')}\nR.info.autoReset=false;"),
# ---- Low: fewer pixels, sharpened by the same last pass that phones have
("outDpr=()=>up&&!up.off?Math.max(dpr,Math.min(devicePixelRatio||1,dprCap)):dpr;","lo=low?null:new Sharp(),outDpr=()=>up?up.off?dpr:Math.max(dpr,Math.min(devicePixelRatio||1,dprCap)):loOn&&!Q.res?Math.max(dpr,Math.min(devicePixelRatio||1,dprCap)):dpr;let loOn=false;"),
("if(up){dpr*=UPK;up.off=false;const old=","if(up||lo){const U=up||lo;if(up){dpr*=UPK;up.off=false}const old="),
("grade._fsQuad.material=grade.material;up.draw(r,","grade._fsQuad.material=grade.material;U.draw(r,"),
("await nx(1500);await prebuild(R,kd.sc,[kd.cam,up.rt],","await nx(up?1500:9000);await prebuild(R,kd.sc,[kd.cam,U.rt],"),
("await prebuild(R,kd.sc,[kd.cam,null],up.q._mesh)})()","await prebuild(R,kd.sc,[kd.cam,null],U.q._mesh)})()"),
("if(up)up.size(w*dpr,H*dpr)}","if(up||lo)(up||lo).size(w*dpr,H*dpr)}"),
# ---- fire
("function setFire(g){fl.ease=mine.fgrade==null&&!maxed?fease:0;","function setFire(g){fl.cheapQ=mine.fgrade==null&&light(0);fl.ease=mine.fgrade==null&&!maxed?fease:0;"),
# ---- rain reflections
("function mirSize(){const q=dpr*(low?.3:.5)*(mirW?1:.5);","// light(n): on computers, from step n on, never on High. 0: flames with fewer rays (Medium, Low, Auto). 2: the wet ground's reflection is drawn smaller and every second frame, without distant cars behind the camera (Low, and Auto when it has to)\nconst cheapQ=window.__app.cheap={on:!/[?&]cheap=0\\b/.test(location.search)},light=n=>cheapQ.on&&!maxed&&!low&&lite>=n,mirAt=new THREE.Vector3(1e9),mirTo=new THREE.Quaternion();\n"
 "function mirDue(){const c=cam.position,q=cam.quaternion;if(light(2)&&nF_&1&&mirAt.distanceToSquared(c)<4&&Math.abs(mirTo.dot(q))>.99)return false;mirAt.copy(c);mirTo.copy(q);return true}\n"
 "function mirSize(){mirAt.set(1e9,0,0);const q=dpr*(low?.3:.5)*(mirW?light(2)?.7:1:.5);"),
("if(wm||(k>.01&&!(nF_&1))){mir.draw(","if(wm?mirDue():k>.01&&!(nF_&1)){mir.draw("),
("aa()}\n","aa();if(mir)mirSize()}\n"),
("if(farCars){farCars.begin();CARS.forEach(","if(farCars){const see=mirW&&light(2)&&!row?inView():null;farCars.begin();CARS.forEach("),
("{const a=traffic.A[i];farCars.add(i,q.x,q.z,q.h,0,a&&a.rx||0,a&&a.rz||0)}","if(!see||see(q.x,q.z)){const a=traffic.A[i];farCars.add(i,q.x,q.z,q.h,0,a&&a.rx||0,a&&a.rz||0)}"),
("function cull(){","const vM=new THREE.Matrix4(),vF=new THREE.Frustum(),vS=new THREE.Sphere(),seen_=(x,z)=>{const d=Math.hypot(x-cam.position.x,z-cam.position.z);if(d<90)return true;vS.center.set(x,5,z);vS.radius=d*.25;return vF.intersectsSphere(vS)};function inView(){cam.updateMatrixWorld();vF.setFromProjectionMatrix(vM.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse));return seen_}\nfunction cull(){"),
# ---- the steps
("const ROOM=28;","const ROOM=low?28:36;"),
("// 1: two cars in detail, fire with fewer rays.","// On computers: -2 is High, only after the picture ran at 52 frames a second or more for a while, and never again once it was too much. 1: two cars in detail and only within 26 m, smallest fire, far people simpler. 2: softer edges, simple reflections. Then the resolution. 3 and up only if it still runs under 20. Phones:\n// 1: two cars in detail, fire with fewer rays."),
("const LEAN=5,","const LEAN=5,LAST=low?1:2,END=low?3:2;let hi=!low;const "),
("function level(n){lite=n;","function level(n){if(maxed&&pick=='auto')setMax(false);if(n<-1){lite=-2;setMax(true);return}lite=n;if(!low)NEAR=n>0?26:44;"),
("lite<=(small||low?0:-1))return;level(lite-1)}","lite<=(small||low?0:hi&&auto_.m<19&&!auto_.busy?-2:-1))return;level(lite-1)}"),
("lite>1&&!maxed?0:1;if(f.amLv==m)","lite>(low?1:0)&&!maxed?0:1;if(f.amLv==m)"),
("for(const k in MAXQ)if(k in Q)Q[k]=MAXQ[k]}else{","for(const k in MAXQ)if(k in Q&&(k!='res'||pick!='auto'))Q[k]=MAXQ[k];if(pick=='auto'&&!Q.res){dpr=topDpr();resize()}}else{"),
(".setAttribute('aria-pressed',on)}\n// ---- the quality slider",".setAttribute('aria-pressed',on&&pick=='high')}\n// ---- the quality slider"),
("pick=v;if(v=='high'){setMax(true);return}if(maxed)setMax(false);level(v=='auto'?ownA.lite:v=='low'?3:0);if(v=='low'){setQ('refl',0);applyQ()}","if(maxed)setMax(false);pick=v;loOn=!low&&v=='low';if(v=='high'){setMax(true);return}level(v=='auto'?ownA.lite:v=='low'?low?3:2:0);if(v=='low'&&low){setQ('refl',0);applyQ()}"),
("// medium: a fixed, full picture with the usual effects.","// On computers low keeps simple reflections and is sharpened. medium: a fixed, full picture with the usual effects."),
("return s?k<.65?'low':k<.9?'medium':'high':","if(maxed)return'high';return s?k<.65?'low':k<.9?'medium':'high':"),
("quality.choose(maxed?'auto':'high')","quality.choose(pick=='high'?'auto':'high')"),
("while(lite<3&&fit()<[.8,.75,.7][lite])lighter();","while(lite<END&&fit()<[.8,.75,.7][lite])lighter();"),
# ---- Auto while driving
("let q=auto_.step(raw,now,dpr,topDpr(),!!behind||","auto_.lim=low?35.5:41.7;let q=auto_.step(raw,now,dpr,topDpr(),auto_.busy=!!behind||"),
("if(q<0||q&&q<dpr&&lite<1&&!maxed){q=0;if(!maxed&&lite<(auto_.far?LEAN:3)){","if(maxed){if(q){q=0;auto_.from=null;hi=false;level(-1)}}else if(q<0||q&&q<dpr&&lite<LAST){q=0;if(lite<(auto_.far?LEAN:END)){"),
("settled=1;if(!maxed)level(Math.max(lite,3))}","settled=1;if(!maxed)level(Math.max(lite,END))}"),
]),sub('perf.js',[
("this.slow=0;this.ok=0;this.rich=0}","this.slow=0;this.ok=0;this.rich=0;this.lim=35.5;this.cheapQ=0}"),
("m=loading?s[16]:s.reduce((x,y)=>x+y)/s.length;this.a=[];\n  if(m>35.5){","m=this.m=loading?s[16]:s.reduce((x,y)=>x+y)/s.length;this.a=[];\n  if(m>this.lim){"),
("this.far=m>45;","this.far=m>this.lim+9.5;"),
]),sub('flame.js',[
("this.m.uniforms.uSt.value=mn(L.st,18);this.scale=mn(L.scale,.7);this.floor=mn(L.floor,640);","const c=this.cheapQ&&L.shade;this.cheap=c?[.45,900]:0;this.m.uniforms.uSt.value=c?Math.min(L.st,18):mn(L.st,18);this.scale=mn(L.scale,.7);this.floor=mn(L.floor,640);"),
("const F=this.F,s=Math.min(F.cap??1.25,Math.max(F.scale,F.floor/Math.max(1,Math.min(w,h)))),","const F=this.F,mh=Math.max(1,Math.min(w,h)),s=Math.min(F.cap??1.25,Math.max(F.scale,F.floor/mh),F.cheap?Math.max(F.cheap[0],F.cheap[1]/mh):9),"),
])]
for p,s in W: open(p,'w',encoding='utf-8').write(s.replace(';this.cheapQ=0}','}/*cheapQ*/') if p.endswith('perf.js') else s)
print('in')
