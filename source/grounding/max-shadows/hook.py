# python3 hook.py <site folder>   run once. Finds every line first and writes nothing if one has moved.
import sys,os
os.chdir(sys.argv[1]);F={}
def R(f,a,b):
    s=F.get(f) or open(f).read()
    assert s.count(a)==1,(f,a[:70],s.count(a));F[f]=s.replace(a,b)
assert 'setReach' not in open('app.js').read(),'already hooked'
# --- app.js: on Max the detailed shadow reaches farther at the same sharpness
A='app.js'
R(A,"function shadows(){const d=key.userData,c=key.shadow.camera,h=low?30:46;","let SR=low?30:46;\n// how far around your car the detailed sun and moon shadow reaches. The picture grows with it, so it stays as sharp\nfunction setReach(on){const s=key.shadow,k=on?1.5:1;SR=(low?30:46)*k;s.mapSize.set((low?2048:4096)*k,(low?1024:2048)*k);if(s.map){s.map.dispose();s.map=null}csT=0;if(root_)root_.max=on}\nfunction shadows(){const d=key.userData,c=key.shadow.camera,h=SR;")
R(A,"world.cast(foc.x,foc.z,key.userData,low?30:46)","world.cast(foc.x,foc.z,key.userData,SR)")
R(A,"{w:s.right,h:s.top,t:state.t,","{w:s.right,h:s.top,d:key.userData,t:state.t,")
R(A,"if(art)art.MAX=low?2:on?8:4;","if(art)art.MAX=low?2:on?8:4;setReach(on);")
# every car goes into the wide shadow, detailed or not
R(A,"function rootTick(dt){if(!root_.level)return;const L=[];","function rootTick(dt){if(!root_.level)return;const L=[],W=root_.wideCars;W.length=0;CARS.forEach((c,i)=>{const r=rigs[i],q=r||gh[i];if(!q||r&&r.hid||r&&!r.lit||!r&&i==state.sel&&state.mode!='row')return;const me=r==rig&&r;W.push([i,me?S.pos.x:q.x,me?S.pos.z:q.z,me?S.h:q.h])});for(const q of extra)W.push([q.i,q.x,q.z,q.h]);")
R(A,"scene.add(l.group);GL_.s.add(l.pool);life=l;","scene.add(l.group);GL_.s.add(l.pool);life=l;root_.folk([l.pn,l.pf,l.bn,l.bf]);")
R(A,"scene.add(f.group);l.folk=f}","scene.add(f.group);l.folk=f;root_.folk(f.mesh.flat())}")
# --- people and bikes keep their shadow in the simpler version too
R('night.js',"this.pf=mk(person(0),NP,M,PERSON,this.P.t,false)","this.pf=mk(person(0),NP,M,PERSON,this.P.t,true)")
R('night.js',"this.bf=mk(bicycle(0),NB,N,BIKE,this.B.t,false)","this.bf=mk(bicycle(0),NB,N,BIKE,this.B.t,true)")
R('people.js',"m.castShadow=l<2;","m.castShadow=true;")
R('people.js',"if(l<2)m.customDepthMaterial=this.depth(l,T);","m.customDepthMaterial=this.depth(l,T);")
# --- art: a long shadow from far off is no longer cut where the detailed shadow begins
R('art.js',"cast=fd<60+P.rad+P.h;","cast=fd<box.w+14+P.rad+P.h||(()=>{const d=box.d,l=Math.hypot(d.x,d.z)||1,a=P.x-foc.x,b=P.z-foc.z,u=(a*d.x+b*d.z)/l,v=Math.abs(b*d.x-a*d.z)/l,R=box.w*1.45+P.rad;return v<R&&u>0&&u<250&&(u-R)*Math.max(.002,d.y/l)<P.h})();")
# --- root.js: the wide shadow keeps its own list of cars, and takes people and bikes
T='root.js'
R(T,"this.mv=[];const o=R.getRenderTarget()","this.mv=[];this.wideCars=[];this.max=false;const o=R.getRenderTarget()")
R(T,"new THREE.InstancedMesh(m.geometry,this.fm,1):","new THREE.InstancedMesh(m.geometry,this.fm,car!=null?16:1):")
R(T,"if(m.isInstancedMesh){o.instanceMatrix=m.instanceMatrix;o.count=m.count;o.boundingSphere=m.boundingSphere}","if(car!=null)o.count=0;else if(m.isInstancedMesh){o.instanceMatrix=m.instanceMatrix;o.count=m.count;o.boundingSphere=m.boundingSphere}")
R(T,"if(car){o.frustumCulled=false;this.mv.push([o,m])}","if(car!=null){o.frustumCulled=false;this.mv.push([o,car])}")
R(T,"if(!this.low)for(const m of ms)this.caster(m,true)})}","for(const m of ms)this.caster(m,i)})}\n // people and bikes: they bend in their own shader, so they bring it along. The numbers are the ones already on screen\n folk(L){if(!this.low)for(const m of L){const o=new THREE.Mesh(m.geometry,m.customDepthMaterial);o.frustumCulled=false;o.matrixAutoUpdate=false;this.fs.add(o)}}")
R(T,"mv=this.mv.length&&(this.k&1)==0;","mv=this.mv.length&&(!this.low||this.max)&&(this.k&1)==0;")
R(T,"for(const[o,m]of this.mv){o.count=m.count;o.visible=m.visible&&m.count>0}","for(const[o,i]of this.mv){let n=0;if(!this.low||this.max)for(const w of this.wideCars)if(w[0]==i&&n<16)o.setMatrixAt(n++,M.makeRotationY(w[3]).setPosition(w[1],0,w[2]));o.count=n;o.visible=n>0;if(n)o.instanceMatrix.needsUpdate=true}")
for f,s in F.items():open(f,'w').write(s)
print('ok',list(F))
