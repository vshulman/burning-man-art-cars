# python3 install.py <site folder> [look]: adds the drifting dust bank as weather, with its button. Run once. look: 1 Low bank, 2 Bank and plumes (default), 3 Rolling wall
import sys,shutil,os
d=sys.argv[1];K=int(sys.argv[2])if len(sys.argv)>2 else 2;assert K in(1,2,3);here=os.path.dirname(os.path.abspath(__file__))
def ed(f,*rs):
    p=os.path.join(d,f);s=open(p).read()
    for a,b in rs:
        assert s.count(a)==1,(f,s.count(a),a[:70]);s=s.replace(a,b)
    open(p,'w').write(s)
assert not os.path.exists(os.path.join(d,'bank.js')),'already there'
ed('app.js',
 ("import {Puffs,Drift,DriftLayer,Sound} from './fx.js';","import {Puffs,Drift,DriftLayer,Sound} from './fx.js';import {Bank,bankG} from './bank.js';"),
 ("drift&&drift.st==3&&drift.mesh.visible?drift.layer.m:null)","bank&&bank.on?bank.m:drift&&drift.st==3&&drift.mesh.visible?drift.layer.m:null)"),
 # the glow of a bright sky or lamp is added after the dust, so the dust has to dim it too
 ("tBloom:{value:bloomOnly(bloom)},","tBloom:{value:bloomOnly(bloom)},uBk:bankG,"),
 ("uniform sampler2D tDiffuse,tBloom;uniform float uBl;void main(){","uniform sampler2D tDiffuse,tBloom,tDust;uniform float uBl,uBk;void main(){"),
 ("vOcc=o/16.*uSun.z;","vOcc=o/16.*uSun.z;if(uBk>.004)vOcc*=1.-uBk*textureLod(tDust,clamp(uSun.xy,0.,1.),0.).a;"),
 ("uniform float uT,uHdr,uBl,uPhone,uGr;uniform vec3 uTint,uSunC;","uniform float uT,uHdr,uBl,uPhone,uGr,uBk;uniform vec3 uTint,uSunC;"),
 ("+fin(texture2D(tBloom,vUv).rgb*uBl);","+fin(texture2D(tBloom,vUv).rgb*uBl)*(uBk>.004?1.-.94*uBk*texture2D(tDust,vUv).a:1.);"),
 ("fl,n3t,drift,","fl,n3t,drift,bank,"),
 ("drift.layer=new DriftLayer(drift,low);","drift.layer=new DriftLayer(drift,low);bank=window.__app.bank=new Bank(drift,n3t,dustP.m.uniforms.uGL,dustP.m.uniforms.uGC,low);if(AIR[air][4])bank.set(AIR[air][4],cam);"),
 ("kd.px(cam);wear.step","kd.px(cam);bank.update(dt,cam);bank.shade(key,shOn,foc.x,foc.z,dt);wear.step"),
 ("['After rain',0,0,1]]","['After rain',0,0,1],['Rolling dust',1,0,0,%d]]"%K),
 ("const[n,w,d,r]=AIR[air];","const[n,w,d,r,k]=AIR[air];if(bank)bank.set(k||0,cam);"))
ed('fx.js',
 ("import {Music} from './music.js';","import {Music} from './music.js';import {bankK} from './bank.js';"),
 ("const U=this.u={uKeep:{value:0},","const U=this.u={uBk:bankK,uKeep:{value:0},"),
 ("`uniform float uStorm;uniform sampler2D uNz;uniform vec3 uAmb,uKey,uSunDir,uWind;uniform float uTime;varying vec2 vU;varying vec4 vI;","`uniform float uStorm,uBk;uniform sampler2D uNz;uniform vec3 uAmb,uKey,uSunDir,uWind;uniform float uTime;varying vec2 vU;varying vec4 vI;"),
 ("o*=1.-.6*uStorm;gl_FragColor=vec4(dcol(vV,a),o);}`});","o*=(1.-.6*uStorm)*(1.-uBk);gl_FragColor=vec4(dcol(vV,a),o);}`});"))
# other cars' dust that stands in the bank is drawn before it, not over it
ed('kickup.js',
 ("c.matrixWorld.copy(cam.matrixWorld);this._draw(under,this.out);c.matrixWorld.identity()}const L=","c.matrixWorld.copy(cam.matrixWorld);if(!under.bank)this._draw(under,this.out);c.matrixWorld.identity()}let L="),
 ("  L.sort((a,b)=>b.far-a.far).forEach(","  if(under&&under.bank){const B=under.bank,c=this.cam,F=L.filter(k=>k==this?B.near(cam):B.hides(k.C.x,k.C.y,cam)).sort((a,b)=>b.far-a.far);F.forEach((k,i)=>k._ray(cam,depth,key,lamp,this.out,i>0));L=L.filter(k=>!F.includes(k));under.transparent=F.length>0;under.blending=F.length?THREE.CustomBlending:THREE.NoBlending;under.blendSrc=THREE.OneFactor;under.blendDst=THREE.OneMinusSrcAlphaFactor;c.matrixWorld.copy(cam.matrixWorld);this._draw(under,this.out);c.matrixWorld.identity()}\n  L.sort((a,b)=>b.far-a.far).forEach("),
 ("if(!L.length)return!!under;for","if(!L.length&&!(under&&under.bank))return!!under;for"))
ed('link.js',("['rain','after rain','mud','wet']]","['rain','after rain','mud','wet'],['bank','rolling dust','dust bank','dust wall','plumes']]"))
ed('index.html',('<button data-a="3" aria-label="After rain"','<button data-a="4" aria-label="Rolling dust" title="Rolling dust" aria-pressed="false"><svg viewBox="0 0 28 22" aria-hidden="true"><path d="M3 19h22M4 15.500a3.200 3.200 0 0 1 2.500-5.300 4.300 4.300 0 0 1 7.700-2.200 3.600 3.600 0 0 1 5.800 2.700 2.900 2.900 0 0 1 3.500 4.800M10.500 15.500a2.600 2.600 0 0 1 4.600-1.700M9 4.500c.8-1.300 2.200-1.600 3.300-.9M17 3.800c.9-1 2-1.200 3-.6"/></svg></button><button data-a="3" aria-label="After rain"'))
shutil.copy(os.path.join(here,'bank.js'),d)
