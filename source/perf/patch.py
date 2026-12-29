import sys
D=sys.argv[1]
def ed(f,*prs):
    p=f'{D}/{f}';s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('world.js',
 ("for(const t of[texC,texN,noise]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=12}","for(const t of[texC,texN,noise]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=t==noise?2:8}"),
 ("uMirK:{value:0}};","uMirK:{value:0},uMirL:{value:0},uLn:{value:NL}};"),
 ("uniform float uNight,uMirK,uWet;","uniform float uNight,uMirK,uMirL,uWet;uniform int uLn;"),
 ("for(int i=0;i<${NL};i++){vec3 L=uLp[i].xyz-vW;float d2=dot(L,L);float r=uLp[i].w;","for(int i=0;i<uLn;i++){vec3 L=uLp[i].xyz-vW;float d2=dot(L,L);float r=uLp[i].w;if(d2>=r*r)continue;"),
 ("3.2+o*1.8)","3.2+o*1.8-uMirL)"),
 ("const G=new THREE.Group(),lights=[],","const casters=[],G=new THREE.Group(),lights=[],"),
 ("im.computeBoundingSphere();im.castShadow=im.receiveShadow=true;G.add(im)}})};","im.computeBoundingSphere();im.castShadow=im.receiveShadow=true;G.add(im);o.geometry.computeBoundingBox();const bb=o.geometry.boundingBox.clone().applyMatrix4(L);casters.push({im,h:bb.max.y*1.25,r:Math.hypot(Math.max(-bb.min.x,bb.max.x),Math.max(-bb.min.z,bb.max.z))*1.25,p:s.map(e=>[e.p.x,e.p.z])})}})};\n // only things whose shadow can land near the cars are drawn into the shadow maps. d: direction to the sun or moon\n const cast=(x,z,d,h)=>{const l=Math.hypot(d.x,d.z)||1,sx=d.x/l,sz=d.z/l,tn=Math.max(.002,d.y/l),R=h*1.45;for(const c of casters)c.im.castShadow=c.p.some(q=>{const a=q[0]-x,b=q[1]-z,u=a*sx+b*sz,v=Math.abs(b*sx-a*sz);return a*a+b*b<(30+c.r)**2||v<R+c.r&&u>-R-c.r&&u<270+c.r&&(u-R-c.r)*tn<c.h})};"),
 ("return{group:G,lights,solid,update,","return{group:G,lights,solid,update,cast,"))
ed('tracks.js',
 ("this.max=6000;","this.mip=0;this.max=6000;"),
 (" flush(){if(!this.k)return;"," // the far-away copies are only rebuilt twice a second: up close the ground always reads the full-size map\n flush(){const n=performance.now(),tx=this.rt.texture;if(!this.k)return;tx.generateMipmaps=n-this.mip>500;if(tx.generateMipmaps)this.mip=n;"))
ed('app.js',
 ("import {canHDR,makeHDR} from './hdr.js';","import {canHDR,makeHDR} from './hdr.js';\nimport {bloomOnly,AutoRes} from './perf.js';"),
 ("uSunC:{value:new THREE.Color()},uHdr:{value:0}}","uSunC:{value:new THREE.Color()},uHdr:{value:0},tBloom:{value:bloomOnly(bloom)},uBl:{value:1}}"),
 ("uniform vec4 uSun;uniform sampler2D tDiffuse;void main(){vUv=uv;","uniform vec4 uSun;uniform sampler2D tDiffuse,tBloom;uniform float uBl;void main(){vUv=uv;"),
 ("dot(textureLod(tDiffuse,clamp(q,0.,1.),0.).rgb,vec3(.03))","dot(textureLod(tDiffuse,clamp(q,0.,1.),0.).rgb+textureLod(tBloom,clamp(q,0.,1.),0.).rgb*uBl,vec3(.03))"),
 ("uniform sampler2D tDiffuse;uniform float uT,uHdr;","uniform sampler2D tDiffuse,tBloom;uniform float uT,uHdr,uBl;"),
 ("vec3 c=fin(texture2D(tDiffuse,vUv).rgb);","vec3 c=fin(texture2D(tDiffuse,vUv).rgb+texture2D(tBloom,vUv).rgb*uBl);"),
 ("comp.addPass(grade);","grade.needsSwap=false;comp.addPass(grade);"),
 ("const o=carEnv;carEnv=pm.fromCubemap(cubeRT.texture);if(o)o.dispose();","carEnv=pm.fromCubemap(cubeRT.texture,carEnv);"),
 ("CC.forEach(c=>c.set(0,0,0));if(fl){","CC.forEach(c=>c.set(0,0,0));gr.u.uLn.value=fl?1:0;if(fl){"),
 ("multiplyScalar(flame.intensity*.020)}return}","multiplyScalar(flame.intensity*.020)}return}gr.u.uLn.value=NL;"),
 ("for(const l of[head,neck]){l.shadow.autoUpdate=!l.shadow.map||(mvg&&l.intensity>.01)}",
  """nF_++;
 for(const l of[head,neck]){l.shadow.autoUpdate=!l.shadow.map||(mvg&&l.intensity>.01)}
 // parked cars only sway, so the sun or moon shadow is redrawn every other frame, in turn with the reflection
 key.shadow.autoUpdate=!key.shadow.map||state.to!=null||(state.mode=='drive'&&mvg)||(nF_&1)==1;if((csT-=dt)<=0||state.to!=null){csT=.25;world.cast(foc.x,foc.z,key.userData,low?30:46)}"""),
 ("m.uMirK.value=k*(1-mud.wet);const wm=mud.wet>.01&&state.sheen;","m.uMirK.value=k*(1-mud.wet);const wm=mud.wet>.01&&state.sheen;if(!!wm!=mirW){mirW=!!wm;mirSize()}m.uMirL.value=wm?0:1;"),
 ("if(wm||k>.01){mir.draw(","if(wm||(k>.01&&!(nF_&1))){mir.draw("),
 ("{const q=dpr*(low?.3:.5);mir.size(w*q,h*q)}","mirSize();"),
 ("function resize(){","// on dry ground the reflection is only ever read blurred, so half the size gives the same picture\nlet mirW=false,nF_=0,csT=0;function mirSize(){const q=dpr*(low?.3:.5)*(mirW?1:.5);mir.size(innerWidth*q,innerHeight*q)}\nfunction resize(){"),
 ("if(raw<400&&!qv('res')){acc+=raw;nFr++;if(nFr==45){const a=acc/45;if(a>27&&dpr>.7){dpr=Math.max(.7,dpr*.85);resize()}else if(a<13&&dpr<Math.min(devicePixelRatio||1,dprCap)&&slow++>3){slow=0;dpr=Math.min(dpr*1.1,devicePixelRatio,dprCap);resize()}acc=nFr=0}}}",
  "if(!qv('res')){const q=auto_.step(raw,now,dpr,Math.min(devicePixelRatio||1,dprCap),inl.length>0||CARS.some((c,i)=>jobs[i]&&!rigs[i]));if(q){dpr=q;resize()}}}\nconst auto_=new AutoRes();"),
 ("let shT=0,pt0=0,acc=0,slow=0,nFr=0,glT=0;","let shT=0,pt0=0,glT=0;"),
 ("bloom.enabled=!!qv('glow');","bloom.enabled=!!qv('glow');grade.uniforms.uBl.value=bloom.enabled?1:0;"))
