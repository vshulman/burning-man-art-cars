#!/usr/bin/env python3
# python3 hook.py <site folder> : far cars get dust, shadows and a little sway. Run once, on a copy first.
# Checks every edit before it writes anything.
import sys,os
site=sys.argv[1];E=[]
def ed(f,a,b,n=1):E.append((f,a,b,n))

# ---- 1. dust behind the far cars: one wide, coarse patch of the same simulated dust, ahead of the camera
ed('kickup.js',""" // the body slams the ground at x,z.""",""" // a far car seen as one source: from (x0,z0) to (x1,z1), r metres wide
 plume(x0,z0,x1,z1,vx,vz,amt,r,dt,gain=1){const D=DUSTS[this.st];if(!D.m||!this.q||amt<=0)return;const s=this._s();if(!s)return;const l=Math.hypot(x1-x0,z1-z0);s[0].set(x0,z0,x1,z1);s[1].set(r,gain*D.m*(amt/(1+.9*amt))*Math.min(1,l/(r*1.6)+dt*1.5),(.22+.55*amt)*(.35+.65*D.h),Math.abs(x0*1.7+z0*2.3)%9);s[2].set(vx*.22,vz*.22,Math.min(1,l/r),0);this.live=D.life*3;this.pass=1}
 // the body slams the ground at x,z.""")
ed('kickup.js',"""const L=[this,...this.more].filter(k=>k.on);if(!L.length)return!!under;for(const k of L)k.far=k==this?0:Math.hypot(k.C.x-cam.position.x,k.C.y-cam.position.z);""",
 """const L=[this,...this.more,...(this.wide?[this.wide]:[])].filter(k=>k.on);if(!L.length)return!!under;for(const k of L)k.far=k==this?0:k==this.wide?1e9:Math.hypot(k.C.x-cam.position.x,k.C.y-cam.position.z);""")
ed('kickup.js',"""constructor(R,{low=false,lite=0,noise,""","""constructor(R,{low=false,lite=0,n=0,noise,""")
ed('kickup.js',"""N=this.N=lite?(low?80:112):low?120:168,""","""N=this.N=n||(lite?(low?80:112):low?120:168),""")
ed('kickup.js',"""u.uP.value.set(D.h,D.life*(.21+.79*Math.min(1,Math.max(this.roll,this.pass*.55))),D.thin,0);""","""u.uP.value.set(D.h,D.life*(this.lk||1)*(.21+.79*Math.min(1,Math.max(this.roll,this.pass*.55))),D.thin,0);""")
ed('kickup.js',"""uStorm:shared.uStorm,uT:{value:0}},vertexShader:vs,""","""uStorm:shared.uStorm,uT:{value:0},uTn:{value:new THREE.Vector3(1,1,1)}},vertexShader:vs,""")
ed('kickup.js',"""uniform float uShOn,uStorm,uT;${FOG}uniform float uG,uE;""","""uniform float uShOn,uStorm,uT;uniform vec3 uTn;${FOG}uniform float uG,uE;""")
ed('kickup.js',"""c*=al;float o=1.-tr;""","""c*=al*uTn;float o=1.-tr;""")
ed('app.js',"""k.set(OV.st);kd.more.push(k)}}""","""k.set(OV.st);kd.more.push(k)}if(OV.wide){const k=kd.wide=new KickUp(R,{low,lite:OV.wide,n:low?192:224,noise:n3t,noise2:nzT,amb:u.uAmb,keyC:u.uKey,gl:u.uGL,gc:u.uGC,ug:u.uGl,ugC:u.uGlC});k.set(OV.st);k.lk=OV.wl}}""")
ed('app.js',"""const OV={n:low?1:3,st:2},OD={};function othersDust(dt){if(mud.dry<.02||dt<=0||state.mode=='row'){for(const k of kd.more)k.live=0;return}""",
 """const OV={n:low?1:3,st:2,wide:new URLSearchParams(location.search).get('wide')=='0'?0:low?200:240,wk:1.5,wl:2.3},OD={},WC=[0,0,0];function othersDust(dt){if(mud.dry<.02||dt<=0||state.mode=='row'){for(const k of kd.more)k.live=0;if(kd.wide)kd.wide.live=0;return}""")
ed('app.js',""" for(const k of kd.more)if(k.live>0&&k.at)k.update(dt,k.at[0],k.at[1],state.wind*.75+state.dust*3,state.wind*.25+state.dust)}""",
 """ for(const k of kd.more)if(k.live>0&&k.at)k.update(dt,k.at[0],k.at[1],state.wind*.75+state.dust*3,state.wind*.25+state.dust);
 // every other moving car in front of the camera shares one wide patch
 const K=kd.wide;if(K){const G=K.G,cell=G/K.N,cx=cam.position.x+tmp.x*G*.42,cz=cam.position.z+tmp.z*G*.42,f=WC[2]?1-Math.exp(-dt*1.2):1;WC[0]+=(cx-WC[0])*f;WC[1]+=(cz-WC[1])*f;WC[2]=1;
  {const y=clamp((key.userData.y-.08)/.37,0,1),t=K.w.uniforms.uTn.value;t.set(.74+.2*y,.68+.25*y,.60+.31*y)}
  for(const e of L){const{q,o}=e;if(e.k&&e.d<85){o.p=null;continue}const c=CARS[q.i],cs=Math.cos(q.h),sn=Math.sin(q.h),b=c.wb*.5,w=c.box[2]*.72,rr=Math.max(cell*.85,.34+.16*c.k);if(Math.abs(q.x-WC[0])>G*.46||Math.abs(q.z-WC[1])>G*.46){o.p=null;continue}
   const P=[-1,1].map(s=>[q.x-cs*b+sn*w*s,q.z+sn*b+cs*w*s]),a=clamp((o.v-.8)/3.5,0,1)*OV.wk*(e.k?1-ss(e.d,115,85):1)*mud.dry,gn=clamp(.3+.42*c.k,.55,1.5);if(o.p&&a>0)P.forEach((p,i)=>{const f=o.p[i];if(Math.hypot(p[0]-f[0],p[1]-f[1])<3)K.plume(f[0],f[1],p[0],p[1],e.dx/dt,e.dz/dt,a,rr,dt,gn)});o.p=P}
  if(K.live>0)K.update(dt,WC[0],WC[1],state.wind*.75+state.dust*3,state.wind*.25+state.dust)}}""")

# ---- 2. far moving cars cast long shadows on phones too. The wide shadow is now two layers: everything that stands still is drawn
# only when the sun or the middle moves, and the moving things are drawn over a copy of it. So a moving car no longer costs a redraw of all the art
ed('root.js',"""rootU.uFar.value=dt;rootU.uFarR.value.set(1/n,1/n);""","""rootU.uFar.value=dt;rootU.uFarR.value.set(1/n,1/n);{const d2=new THREE.DepthTexture(n,n,THREE.UnsignedIntType);this.frs=new THREE.WebGLRenderTarget(n,n,{depthTexture:d2,generateMipmaps:false,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter});this.cs=new THREE.Scene()}""")
ed('root.js',"""const k={id,cell:this.n++,x:(x0+x1)/2,z:(z0+z1)/2,half:""","""const k={id,cell:this.n++,h:y1,x:(x0+x1)/2,z:(z0+z1)/2,half:""")
ed('root.js',"""if(car!=null){o.frustumCulled=false;this.mv.push([o,car])}this.fs.add(o);this.stale=true}""","""if(car!=null){o.frustumCulled=false;this.mv.push([o,car]);this.cs.add(o)}else this.fs.add(o);this.stale=true}""")
ed('root.js',"""const o=new THREE.Mesh(m.geometry,m.customDepthMaterial);o.frustumCulled=false;o.matrixAutoUpdate=false;this.fs.add(o)}}""","""const o=new THREE.Mesh(m.geometry,m.customDepthMaterial);o.frustumCulled=false;o.matrixAutoUpdate=false;this.cs.add(o)}}""")
ed('root.js',"""mv=this.mv.length&&(!this.low||this.max)&&(this.k&1)==0;if(far||turn||this.stale||mv)this.wide(foc,d,far||turn)}}""","""still=far||turn||this.stale,mv=this.mv.length&&(this.max||(this.k&1)==0)&&(!this.low||this.max||!this.noCopy);if(still||mv)this.wide(foc,d,far||turn,still)}}""")
ed('root.js',""" wide(foc,d,move){this.stale=false;""",""" wide(foc,d,move,still){this.stale=false;""")
ed('root.js',"""for(const[o,i]of this.mv){let n=0;if(!this.low||this.max)for(const w of this.wideCars)if(w[0]==i&&n<16)o.setMatrixAt(n++,M.makeRotationY(w[3]).setPosition(w[1],0,w[2]));o.count=n;o.visible=n>0;if(n)o.instanceMatrix.needsUpdate=true}""",
"""const now=[];c.updateMatrixWorld();c.matrixWorldInverse.copy(c.matrixWorld).invert();for(const[o,i]of this.mv){let n=0;if(!this.low||this.max||!this.noCopy)for(const w of this.wideCars)if(w[0]==i&&n<16&&Math.abs(w[1]-this.cen.x)<H+40&&Math.abs(w[2]-this.cen.z)<H+40){o.setMatrixAt(n++,M.makeRotationY(w[3]).setPosition(w[1],0,w[2]));const k=this.f&&this.f.rigs[i]&&this.f.rigs[i].k_,r=((k?k.half:9)+1)*this.N/(2*Math.min(H,top))+3,S=this.N*.5;V.set(w[1],0,w[2]).project(c);const ax=(V.x+1)*S,ay=(V.y+1)*S;V.set(w[1],k&&k.h?k.h+1:24,w[2]).project(c);const bx=(V.x+1)*S,by=(V.y+1)*S;now.push([Math.max(0,Math.floor(Math.min(ax,bx)-r)),Math.max(0,Math.floor(Math.min(ay,by)-r)),Math.min(this.N,Math.ceil(Math.max(ax,bx)+r)),Math.min(this.N,Math.ceil(Math.max(ay,by)+r))])}o.count=n;o.visible=n>0;if(n)o.instanceMatrix.needsUpdate=true}""")
ed('root.js',"""R.shadowMap.autoUpdate=false;R.setRenderTarget(this.frt);R.clear();R.render(this.fs,c);R.setRenderTarget(o);R.shadowMap.autoUpdate=a}""",
"""R.shadowMap.autoUpdate=false;const ac=R.autoClear;R.autoClear=false;if(still||!this.sok){R.setRenderTarget(this.frs);R.clear();R.render(this.fs,c);this.sok=true}
  // copy the still layer's depth, then draw what moves on top
  R.setRenderTarget(this.frt);const gl=R.getContext(),P=R.properties,fa=P.get(this.frs).__webglFramebuffer,fb=P.get(this.frt).__webglFramebuffer,n=this.N;
  if(fa&&fb&&!this.noCopy){R.state.buffers.depth.setMask(true);R.state.bindFramebuffer(gl.READ_FRAMEBUFFER,fa);R.state.bindFramebuffer(gl.DRAW_FRAMEBUFFER,fb);if(this.tried==null)while(gl.getError());// only the patches the cars stood on last time need the still layer back, unless something else moves too
   if(still||!this.was||this.cs.children.length>this.mv.length)gl.blitFramebuffer(0,0,n,n,0,0,n,n,gl.DEPTH_BUFFER_BIT,gl.NEAREST);else for(const q of this.was)if(q[2]>q[0]&&q[3]>q[1])gl.blitFramebuffer(q[0],q[1],q[2],q[3],q[0],q[1],q[2],q[3],gl.DEPTH_BUFFER_BIT,gl.NEAREST);this.was=now;if(this.tried==null){this.tried=1;if(gl.getError()){this.noCopy=true;console.warn('root: no depth copy')}}}if(fa&&fb&&!this.noCopy)R.render(this.cs,c);else{R.clear();R.render(this.fs,c);R.render(this.cs,c)}
  R.setRenderTarget(o);R.autoClear=ac;R.shadowMap.autoUpdate=a}""")

# ---- 3. the light versions of cars sway, lean into turns and dip when they brake, like the detailed ones (which now dip too)
ed('traffic.js',"""   if(r.root.visible){c.settle(r);if(a.v>0){if(!c.calm){const h=a.v*.0030,t=this.t0+a.ph;r.body.rotation.x=h*Math.sin(t*5.3)-a.tr*.05*Math.min(1,a.v/4);r.body.rotation.z=h*Math.sin(t*6.7+1);r.root.updateMatrixWorld(true)}""",
"""   {const h=a.v*.0030,t=this.t0+a.ph,ac=dt>0?cl((a.v-(a.pv??a.v))/dt,-4,3):0;a.pv=a.v;a.dp=(a.dp||0)+(ac-(a.dp||0))*Math.min(1,dt*3.5);const on=c.calm?0:1;a.rx=on*(h*Math.sin(t*5.3)-a.tr*.05*Math.min(1,a.v/4));a.rz=on*(h*Math.sin(t*6.7+1)+a.dp*.0085)}
   if(r.root.visible){c.settle(r);if(a.v>0||Math.abs(a.dp)>.02){if(!c.calm){r.body.rotation.x=a.rx;r.body.rotation.z=a.rz;r.root.updateMatrixWorld(true)}}if(a.v>0){""")
ed('traffic.js',"""if(n[0]=='F')q.rotation.y=cl(a.tr*X.wb/Math.max(a.v,1),-.5,.5)}c.trail(r,a,k)}}""","""if(n[0]=='F')q.rotation.y=cl(a.tr*X.wb/Math.max(a.v,1),-.5,.5)}c.trail(r,a,k)}}""")
ed('crowd.js',"""const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),UP=new THREE.Vector3(0,1,0),P=new THREE.Vector3(),ONE=new THREE.Vector3(1,1,1);""","""const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),UP=new THREE.Vector3(0,1,0),P=new THREE.Vector3(),ONE=new THREE.Vector3(1,1,1),EU=new THREE.Euler(0,0,0,'YXZ');""")
ed('crowd.js',""" add(i,x,z,h,y=0){const r=this.rigs[i];if(!r||r.k>=this.cap)return;M.compose(P.set(x,y,z),Q.setFromAxisAngle(UP,h),ONE);""",""" add(i,x,z,h,y=0,rx=0,rz=0){const r=this.rigs[i];if(!r||r.k>=this.cap)return;if(rx||rz)Q.setFromEuler(EU.set(rx,h,rz));else Q.setFromAxisAngle(UP,h);M.compose(P.set(x,y,z),Q,ONE);""")
ed('app.js',"""farCars.add(i,q.x,q.z,q.h);if(r)r.lit=true;""","""{const a=traffic.A[i];farCars.add(i,q.x,q.z,q.h,0,a&&a.rx||0,a&&a.rz||0)}if(r)r.lit=true;""")

# ---- 4. Max on computers: six cars get their own fine dust patch instead of three
ed('app.js',"""for(let i=0;i<OV.n;i++){const k=new KickUp(R,{low,lite:40,""","""for(let i=0;i<(low?1:6);i++){const k=new KickUp(R,{low,lite:40,""")
ed('app.js',""" const top=L.slice(0,OV.n).filter(e=>e.d<115);""",""" const top=L.slice(0,low?OV.n:maxed?6:OV.n).filter(e=>e.d<115);""")

# ---- 5. switches for comparing on a real phone: ?wide=0 no far dust, ?farsh=0 no far car shadows on phones
ed('app.js',"""root_=new Root(R,scene,gr,low);""","""root_=new Root(R,scene,gr,low);if(new URLSearchParams(location.search).get('farsh')=='0')root_.noCopy=true;""")

T={}
for f,a,b,n in E:
    s=T.get(f) or open(os.path.join(site,f)).read()
    if s.count(a)!=n: sys.exit('stop: %s expects %d of: %s (found %d)'%(f,n,a[:70],s.count(a)))
    T[f]=s.replace(a,b)
for f,s in T.items(): open(os.path.join(site,f),'w').write(s)
print('ok',list(T))
