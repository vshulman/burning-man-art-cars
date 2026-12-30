# python3 hook.py   run once inside the site folder. Changes fx.js, kickup.js and app.js.
# soft sheets for everyone, one layer as a setting on computers (Settings > Advanced > Wind dust: Soft / Full).
import os
H=os.path.dirname(os.path.abspath(__file__))
s=open('fx.js').read();assert 'DriftLayer' not in s,'already hooked'
a=s.index('// Low sheets of dust that the wind lifts');b=s.index('export class Sound{')
s=s[:a]+open(H+'/drift.js.part').read()+s[b:]
k=open('kickup.js').read()
def R(t,x,y,n=1):
    assert t.count(x)==n,(x,t.count(x)); return t.replace(x,y)
k=R(k,'render(cam,depth,key,lamp){if(!this.on)return false;const u','render(cam,depth,key,lamp,under){if(under){const u=under.uniforms,c=this.cam;u.tDepth.value=depth;u.uInv.value.copy(cam.projectionMatrixInverse);u.uCamW.value.copy(cam.matrixWorld);c.matrixWorld.copy(cam.matrixWorld);this._draw(under,this.out);c.matrixWorld.identity()}if(this.w.transparent!=!!under){const w=this.w;w.transparent=!!under;w.blending=under?THREE.CustomBlending:THREE.NoBlending;w.blendSrc=THREE.OneFactor;w.blendDst=THREE.OneMinusSrcAlphaFactor}if(!this.on)return!!under;const u')
p=open('app.js').read()
p=R(p,'import {Puffs,Drift,Sound}','import {Puffs,Drift,DriftLayer,Sound}')
p=R(p,'kd.render(cam,rd.depthTexture,key,neck)','kd.render(cam,rd.depthTexture,key,neck,drift&&drift.st==3&&drift.mesh.visible?drift.layer.m:null)')
p=R(p,'drift=new Drift(low?46:130,nzT,dustP);','drift=new Drift(low?46:130,nzT,dustP);drift.layer=new DriftLayer(drift,low);')
p=R(p,"['res','Resolution',","...(small?[]:[['drft','Wind dust',[['Soft',1],['Full',3]]]]),['res','Resolution',")
p=R(p,"fps:0,res:0};","fps:0,res:0,drft:0};")
p=R(p,"if(kd.st!=4)kd.set(4);","if(kd.st!=4)kd.set(4);if(drift)drift.set(small?1:qv('drft'));")
p=R(p,"ADV=['fgrade','fbri','res','fps']","ADV=['fgrade','fbri','drft','res','fps']")
for f,t in(('fx.js',s),('kickup.js',k),('app.js',p)):open(f,'w').write(t)
