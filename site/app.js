import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {Sky,shared,haze} from './sky.js';
import {ground,mountains,build,CITY_R,NL,at} from './world.js';
import {Puffs,Sound} from './fx.js';
window.__app={};const $=s=>document.querySelector(s),V3=THREE.Vector3,lerp=THREE.MathUtils.lerp,clamp=THREE.MathUtils.clamp,ss=(x,a,b)=>{const t=clamp((x-a)/(b-a),0,1);return t*t*(3-2*t)};
const touch=matchMedia('(pointer:coarse)').matches,low=touch||new URLSearchParams(location.search).has('low'),calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const canvas=$('#c');let R;
try{R=new THREE.WebGLRenderer({canvas,antialias:false,powerPreference:'high-performance'})}catch(e){document.body.classList.add('nogl');throw e}
R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.NoToneMapping;
let dprCap=low?1.25:1.75,dpr=Math.min(devicePixelRatio||1,dprCap);
const scene=new THREE.Scene();scene.fog=new THREE.FogExp2(0,1);const cam=new THREE.PerspectiveCamera(36+Math.max(0,1.05-innerWidth/innerHeight)*46,1,.12,18000);cam.layers.enable(1);
const sky=new Sky(R);scene.add(sky.dome);
// ---- lights
const key=new THREE.DirectionalLight(0xffffff,1);key.castShadow=true;key.shadow.mapSize.set(low?2048:4096,low?1024:2048);key.shadow.bias=-.00012;key.shadow.normalBias=.022;key.shadow.radius=2.2;scene.add(key,key.target);
const spot=(c,a,p,sz)=>{const l=new THREE.SpotLight(c,0,60,a,p,1.7);l.castShadow=true;l.shadow.mapSize.set(sz,sz);l.shadow.bias=-.0006;l.shadow.normalBias=.01;l.shadow.camera.near=.05;return l};
const head=spot(0xffd9a0,.46,.65,1024),neck=spot(0xff1a08,1.22,.35,low?1024:2048);neck.shadow.camera.far=16;neck.shadow.radius=1.2;head.shadow.camera.near=.25;
const pt=(c,d)=>new THREE.PointLight(c,0,d,1.8),jarA=pt(0xff9a30,9),jarB=pt(0xff9a30,12),inside=pt(0xff9c4a,3.2),cowl=pt(0xff1606,2.6),flame=pt(0xff7a22,42);
// ---- car
const car=new THREE.Group(),bodyG=new THREE.Group();car.add(bodyG);scene.add(car);const uCarInv={value:new THREE.Matrix4()},uDust={value:.55},wheels={};let steer,knobs=[],eyes=[],jarM,lampM,coneM,bulbM,perfM,carMats=[],hl=[];
const S={v:0,vx:0,vz:0,h:0,st:0,roll:0,pitch:0,rv:0,pv:0,bob:0,pos:new V3(),rpm:.1,load:0,yaw:0};
const HOME={p:at(6.35,168),h:-1.30};
// ---- post
const rt=new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,samples:4});const comp=new EffectComposer(R,rt);comp.addPass(new RenderPass(scene,cam));const bloom=new UnrealBloomPass(new THREE.Vector2(256,256),.4,.75,1.0);comp.addPass(bloom);
const grade=new ShaderPass(new THREE.ShaderMaterial({toneMapped:false,uniforms:{tDiffuse:{value:null},toneMappingExposure:{value:1},uT:{value:0},uTint:{value:new THREE.Vector3(1,1,1)}},vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader:'varying vec2 vUv;uniform sampler2D tDiffuse;uniform float uT;uniform vec3 uTint;\n'+THREE.ShaderChunk.tonemapping_pars_fragment.replace('uniform float toneMappingExposure;','uniform float toneMappingExposure;')+`
 float hh(vec2 p){p=fract(p*vec2(443.897,441.423));p+=dot(p,p.yx+19.19);return fract((p.x+p.y)*p.x);}
 void main(){vec3 c=max(texture2D(tDiffuse,vUv).rgb,0.);vec2 q=vUv-.5;c*=1.-dot(q,q)*.62;c*=uTint;c=AgXToneMapping(c);
  c=max(c,0.);float l=dot(c,vec3(.2126,.7152,.0722));c=pow(c,vec3(1.24));c*=1.13;float l2=dot(c,vec3(.2126,.7152,.0722));c=max(mix(vec3(l2),c,1.26),0.);
  c+=vec3(.0010,.0011,.0020)*(1.-l);vec3 s=mix(c*12.92,1.055*pow(max(c,1e-5),vec3(1./2.4))-.055,step(.0031308,c));
  s+=(hh(gl_FragCoord.xy+fract(uT)*61.)-.5)*(.012+.010*(1.-l));gl_FragColor=vec4(s,1.);}`}));comp.addPass(grade);
// ---- time of day. t runs from before sunrise (5.4) to full night (21.8)
const D=Math.PI/180;const state={t:19.84,to:null,dust:0,dustTo:0,mode:'show',view:0,sel:0,lights:true};
function sunAt(t){const u=(t-6.05)/13.9;let el=u<0?u*160:u>1?-(u-1)*160:50*Math.sin(Math.PI*u);el=Math.max(el,-19);const az=32+206*clamp((t-6.4)/13.2,-.05,1.05);return{el,az}}
const dir=(el,az)=>new V3(Math.sin(az*D)*Math.cos(el*D),Math.sin(el*D),-Math.cos(az*D)*Math.cos(el*D));
let L={night:0,exp:1},gcol=new THREE.Color();
function applyTime(){const{el,az}=sunAt(state.t),s=dir(el,az),dust=1+state.dust*7;shared.uSunDir.value.copy(s);const night=1-ss(el,-13,-3.5);shared.uNight.value=night;sky.u.uDust.value=dust*(state.t<12?.85:1.15);
 const sc=Sky.sunColor(el,dust),up=ss(el,-.9,1.4);const sunI=15.5*up*(1-.75*state.dust);const day=ss(el,3,28);
 shared.uSunCol.value.copy(sc).multiplyScalar(up*3.2);
 const useSun=el>-1.2;key.position.copy(useSun?s:sky.moon);if(useSun){key.color.copy(sc);const m=Math.max(sc.r,sc.g,sc.b)||1;key.color.multiplyScalar(1/m);key.intensity=sunI*lerp(m,Math.pow(m,.55),.8)*lerp(1,.62,day)}else{key.color.set(.58,.72,1);key.intensity=.30*ss(el,-1.2,-9)*(1-.8*state.dust)}
 key.userData=key.position.clone().normalize();
 const sinK=Math.max(0,key.userData.y);const e=new THREE.Color(.05,.075,.12).multiplyScalar(ss(el,-9,12)*2.2);const irr=new THREE.Color(key.color.r*key.intensity*sinK+e.r,key.color.g*key.intensity*sinK+e.g,key.color.b*key.intensity*sinK+e.b);gcol.setRGB(.40,.35,.29).multiply(irr).multiplyScalar(.318);gcol.r+=.0012*night;gcol.g+=.001*night;gcol.b+=.0012*night;
 const f=shared.uFog.value;f.x=2.6e-5+state.dust*7e-4;f.y=(1.5e-4+(el<10?1.2e-4:0))*(1+state.dust*60);f.z=lerp(13,60,state.dust);shared.uGlow.value.setRGB(.004,.0026,.0019).multiplyScalar(night*(1+state.dust*3));
 const env=sky.bake(gcol);scene.environment=env;scene.environmentIntensity=lerp(1.25,1,day)+night*.6;
 L.night=night;L.exp=lerp(lerp(.80,.56,day),1.5,ss(el,2.5,-13));if(el<2.5&&el>-13)L.exp*=1+1.1*Math.sin(Math.PI*ss(el,2.5,-13));grade.uniforms.toneMappingExposure.value=L.exp;
 {const k=ss(el,9,1)*ss(el,-12,-3);grade.uniforms.uTint.value.set(1+.13*k,1-.05*k,1+.07*k)}bloom.strength=lerp(.14,.32,night);bloom.threshold=lerp(1.6,.8,night);bloom.radius=.72;
 setCarLights();reflectDue=0;for(const p of[dustP]){const k=el>-1?1:.25;p.m.uniforms.uAmb.value.setRGB(.30,.31,.36).multiplyScalar(ss(el,-12,15)*.55+.012);p.m.uniforms.uKey.value.copy(key.color).lerp(new THREE.Color(.9,.75,.62),.6).multiplyScalar(key.intensity*.16)}}
function setCarLights(){const n=state.lights?L.night:0,dusk=state.lights?ss(sunAt(state.t).el,6,-3):0,x=1/Math.max(L.exp,1);
 head.intensity=26*n+6*dusk*(1-n);neck.intensity=62*n+7*dusk*(1-n);jarA.intensity=jarB.intensity=6.5*n+2.*dusk*(1-n);inside.intensity=1.5*n+.5*dusk*(1-n);cowl.intensity=.6*n+.5*dusk*(1-n);
 if(jarM){jarM.emissiveIntensity=.25+5*dusk;bulbM.emissiveIntensity=.1+3*dusk;coneM.emissiveIntensity=.05+2.4*dusk;lampM.emissiveIntensity=.05+7*dusk;carReflect.forEach(m=>{m.emissiveIntensity=2.2*dusk})}
 beamsC.forEach(b=>{b.visible=n>.05;b.material.uniforms.k.value=.016*n*(1+state.dust*4)});gr.u.uUnder.value.set(.04,.05,.85).multiplyScalar(n*2.2)}
let carReflect=[],beamsC=[],reflectDue=0;
// live reflections: the real lights, fire and camps around the car, in its own metal
const cubeRT=new THREE.WebGLCubeRenderTarget(low?64:160,{type:THREE.HalfFloatType,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter}),cube=new THREE.CubeCamera(.3,16000,cubeRT);let carEnv=null;const pm=new THREE.PMREMGenerator(R);
let face=-1;function reflect(all){if(all||face<0){cube.position.set(S.pos.x,1.5,S.pos.z);cube.updateMatrixWorld(true);if(cube.coordinateSystem!==R.coordinateSystem){cube.coordinateSystem=R.coordinateSystem;cube.updateCoordinateSystem();cube.updateMatrixWorld(true)}face=0}
 const a=R.shadowMap.autoUpdate,old=R.getRenderTarget(),n=all?6:1;R.shadowMap.autoUpdate=false;for(let i=0;i<n&&face<6;i++,face++){cubeRT.texture.generateMipmaps=face==5;R.setRenderTarget(cubeRT,face);R.clear();R.render(scene,cube.children[face])}R.setRenderTarget(old);R.shadowMap.autoUpdate=a;if(face<6)return;face=-1;
 const o=carEnv;carEnv=pm.fromCubemap(cubeRT.texture);if(o)o.dispose();for(const m of carMats){m.envMap=carEnv.texture;m.envMapIntensity=scene.environmentIntensity*(1+.7*L.night)}}
// ---- load
const load=$('#load'),bar=$('#bar'),sizes={g:6.5e6,w:7.3e6},got={g:0,w:0};const prog=()=>{bar.style.transform=`scaleX(${clamp((got.g+got.w)/(sizes.g+sizes.w),0,1)})`};
async function bin(u,k){const r=await fetch(u);if(!r.ok)throw Error(u+' '+r.status);const rd=r.body.getReader(),ch=[];let n=0;for(;;){const{done,value}=await rd.read();if(done)break;ch.push(value);n+=value.length;got[k]=n;prog()}const o=new Uint8Array(n);let i=0;for(const c of ch){o.set(c,i);i+=c.length}return o.buffer}
// models travel as base64 text so that people on a shared link can load them too
async function glb(u,k){const t=atob(JSON.parse(new TextDecoder().decode(await bin(u,k))).glb),o=new Uint8Array(t.length);for(let i=0;i<o.length;i++)o[i]=t.charCodeAt(i);return o.buffer}
const TL=new THREE.TextureLoader(),tex=u=>TL.loadAsync(u),GL=new GLTFLoader(),parse=b=>GL.parseAsync(b,'');
let gr,world,fireP,dustP;const snd=new Sound(),trk=document.createElement('canvas');trk.width=trk.height=low?1024:2048;const tc=trk.getContext('2d',{willReadFrequently:false}),TRK=160;tc.fillStyle='#000';tc.fillRect(0,0,trk.width,trk.width);const trkT=new THREE.CanvasTexture(trk);trkT.colorSpace=THREE.NoColorSpace;const tcen=new THREE.Vector2();
function dustPatch(m,amt=1){const ex=s=>{s.uniforms.uCarInv=uCarInv;s.uniforms.uDustA=uDust;s.uniforms.uNz=gr.u.uNz;s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform mat4 uCarInv;varying vec3 vO,vON;').replace('#include <begin_vertex>','#include <begin_vertex>\nvO=(uCarInv*modelMatrix*vec4(position,1.)).xyz;vON=mat3(uCarInv)*mat3(modelMatrix)*objectNormal;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vO,vON;uniform float uDustA;uniform sampler2D uNz;').replace('#include <metalnessmap_fragment>',`#include <metalnessmap_fragment>
  {vec3 on=normalize(vON);if(!gl_FrontFacing)on=-on;float nz=texture2D(uNz,vO.xz*.21+vO.y*.13).r*.6+texture2D(uNz,vO.xy*.63+vO.z*.2).r*.4;float d=smoothstep(.45,1.,on.y+nz*.45-.12)*.85+smoothstep(.95,.1,vO.y+nz*.5-.2)*.55+(nz-.32)*.18;d=clamp(d*uDustA*${amt.toFixed(2)},0.,.92);
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.36,.30,.235)*(.7+.5*nz),d);roughnessFactor=mix(roughnessFactor,.95,d);metalnessFactor=mix(metalnessFactor,0.,d);}`)};ex.key='dust'+amt;return haze(m,ex)}
async function boot(){
 const[a,b,c1,c2,pf]=await Promise.all([glb('models/golden-mean.json','g'),glb('models/playa.json','w'),tex('tex/playa_c.jpg'),tex('tex/playa_n.jpg'),tex('tex/puff.png')]);
 const nz=noiseTex();gr=ground(c1,c2,nz);gr.u.uTrk.value=trkT;scene.add(gr.mesh,mountains());fireP=new Puffs(260,pf,true);dustP=new Puffs(low?120:240,pf,false);scene.add(fireP.mesh,dustP.mesh);
 const[g,w]=await Promise.all([parse(a),parse(b)]);world=build(w,low);scene.add(world.group);setupCar(g);
 S.pos.copy(HOME.p);S.h=HOME.h;place();resize();applyTime();reflectDue=9;tick(0);reflect(true);if(R.compileAsync)await R.compileAsync(scene,cam);document.body.classList.add('ready');load.addEventListener('transitionend',()=>load.remove());requestAnimationFrame(frame)}
function noiseTex(){const n=256,d=new Uint8Array(n*n*4),v=(x,y,p)=>{const h=(i,j)=>{const s=Math.sin(((i%p+p)%p)*127.1+((j%p+p)%p)*311.7+p)*43758.5453;return s-Math.floor(s)};const i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);return lerp(lerp(h(i,j),h(i+1,j),f),lerp(h(i,j+1),h(i+1,j+1),f),g)};for(let y=0;y<n;y++)for(let x=0;x<n;x++){let s=0,a=.5;for(let p=4;p<=128;p*=2){s+=a*v(x/n*p,y/n*p,p);a*=.55}s=clamp((s/1.05-.5)*1.7+.5,0,1);const i=(y*n+x)*4;d[i]=d[i+1]=d[i+2]=s*255;d[i+3]=255}const t=new THREE.DataTexture(d,n,n);t.generateMipmaps=true;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.needsUpdate=true;return t}
function setupCar(g){const by={};g.scene.updateMatrixWorld(true);const seen={};
 g.scene.traverse(o=>{by[o.name]=o;if(!o.isMesh)return;o.layers.set(1);o.castShadow=o.receiveShadow=true;let m=o.material;if(seen[m.name]){o.material=seen[m.name];return}
  if(m.name=='copper'){{const ph=new THREE.MeshPhysicalMaterial();THREE.MeshStandardMaterial.prototype.copy.call(ph,m);ph.defines={STANDARD:'',PHYSICAL:''};m=ph}m.clearcoat=.32;m.clearcoatRoughness=.28;m.name='copper';m.color.multiplyScalar(.82)}
  for(const t of[m.map,m.normalMap,m.roughnessMap])if(t)t.anisotropy=8;m.vertexColors=true;
  if(m.name=='copper'||m.name=='perf'){m.side=THREE.DoubleSide;m.normalScale&&m.normalScale.setScalar(.8)}
  if(m.name=='perf'){m.alphaToCoverage=true;m.alphaTest=0;m.transparent=false;perfM=m;m.forceSinglePass=true}
  if(m.name=='glass'){m.transparent=true;m.opacity=.16;m.depthWrite=false;m.vertexColors=false;o.castShadow=false}
  if(m.name=='jar')jarM=m;if(m.name=='bulb')bulbM=m;if(m.name=='cone')coneM=m;if(m.name=='lamp')lampM=m;
  if(/jar|bulb|cone|lamp/.test(m.name)){m.vertexColors=false;o.castShadow=false}
  if(m.name=='reflect'){m.emissive=new THREE.Color(1,.72,.38);carReflect.push(m)}
  if(m.name=='bulb'){const ex=s=>{s.uniforms.uTime=shared.uTime;s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float uTime;').replace('#include <emissivemap_fragment>','{float i=floor(vMapUv.x*28.)*.61+floor(uTime*.35+vMapUv.x*9.)*.27;vec3 h=clamp(abs(fract(i+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);totalEmissiveRadiance=emissiveColorBulb(h);}').replace('void main() {','uniform float emK;vec3 emissiveColorBulb(vec3 h){return mix(vec3(1.),h,.88)*emissive*1.4;}\nvoid main() {')};
   const t=new THREE.DataTexture(new Uint8Array([255,255,255,255]),1,1);t.needsUpdate=true;m.map=t;m.emissive.set(1,1,1);ex.key='bulb';haze(m,ex)}
  else dustPatch(m,{paint:.5,rubber:.62,rim:.6,perf:.7,leather:.5,glass:.25,jar:.2,cone:.2,lamp:0,reflect:.15,chrome:.45,soot:.4}[m.name]??1);
  o.material=seen[m.name||'x']=m;carMats.push(m)});
 for(const n of['FL','FR','RL','RR']){const o=by['wheel_'+n];o.rotation.order='YXZ';wheels[n]=o;car.attach(o)}gr.u.uWh.value.set(Math.abs(wheels.FL.position.x),Math.abs(wheels.FL.position.z));steer=by.steer;const q0=steer.quaternion.clone();steer.userData.q=q0;
 for(const o of[...g.scene.children])bodyG.attach(o);
 const wp=n=>{const v=new V3();by[n].getWorldPosition(v);return v};eyes=[by.eye_L,by.eye_R];
 const add=(l,p,t)=>{l.position.copy(p);bodyG.add(l);if(t){l.target.position.copy(t);bodyG.add(l.target)}};
 add(head,new V3(1.52,.80,0),new V3(12,-.35,0));add(neck,wp('neck_light').add(new V3(-.02,.02,0)),new V3(1.75,-1,0));add(jarA,new V3(-.10,2.85,0));add(jarB,new V3(-1.65,2.85,0));add(inside,new V3(-.9,1.55,0));add(cowl,new V3(.95,1.25,0));scene.add(flame);
 const cg=new THREE.ConeGeometry(1,1,32,1,true).translate(0,-.5,0).rotateZ(Math.PI/2);
 for(const n of['head_L','head_R']){const b=new THREE.Mesh(cg,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,uniforms:{k:{value:0}},vertexShader:'varying float vX;varying vec3 vN,vP;void main(){vX=position.x;vN=normalMatrix*normal;vec4 p=modelViewMatrix*vec4(position,1.);vP=p.xyz;gl_Position=projectionMatrix*p;}',fragmentShader:'varying float vX;varying vec3 vN,vP;uniform float k;void main(){float e=abs(dot(normalize(vN),normalize(vP)));gl_FragColor=vec4(vec3(1.,.78,.46)*k*pow(e,2.2)*pow(1.-vX,2.6)*smoothstep(0.,.02,vX),1.);}'}));b.scale.set(11,2.6,2.6);b.position.copy(wp(n));b.rotation.z=-.05;b.renderOrder=4;b.layers.set(1);bodyG.add(b);beamsC.push(b)}}
// ---- driving
const keys={},inp={gas:0,steer:0,fire:false,brake:0};const K={KeyW:'up',ArrowUp:'up',KeyS:'dn',ArrowDown:'dn',KeyA:'l',ArrowLeft:'l',KeyD:'r',ArrowRight:'r',Space:'fire',ShiftLeft:'hb'};
addEventListener('keydown',e=>{if(e.target.matches('input,button')&&e.code=='Space')return;if(K[e.code]){if(state.mode=='drive'||e.code=='Space')e.preventDefault();keys[K[e.code]]=1}if(e.repeat)return;if(state.mode=='drive'){if(e.code=='KeyC')nextView();if(e.code=='KeyH')snd.horn();if(e.code=='KeyL')toggleLights();if(e.code=='KeyR')reset();if(e.code=='Escape')setMode('show')}if(e.code=='Digit1')goTime('sunrise');if(e.code=='Digit2')goTime('sunset');if(e.code=='Digit3')goTime('night')});
addEventListener('keyup',e=>{if(K[e.code])keys[K[e.code]]=0});addEventListener('blur',()=>{for(const k in keys)keys[k]=0;inp.fire=false});
function reset(){S.pos.copy(HOME.p);S.h=HOME.h;S.v=S.vx=S.vz=S.st=0;last=null}
const fw=new V3(),tmp=new V3(),tmp2=new V3();let last=null,trkDirty=0;
function drive(dt){let g=(keys.up?1:0)-(keys.dn?1:0),st=(keys.l?1:0)-(keys.r?1:0);if(inp.touch){g=inp.gas;st=-inp.steer}if(state.mode!='drive'){g=0;st=0}
 fw.set(Math.cos(S.h),0,-Math.sin(S.h));let f=S.vx*fw.x+S.vz*fw.z,s=S.vx*-fw.z+S.vz*fw.x;const mx=.60/(1+Math.abs(f)*.085);S.st+=clamp(st*mx-S.st,-dt*1.9,dt*1.9);
 const acc=g>0?(f<-.5?9:4.6*(1-Math.pow(clamp(f/28,0,1),1.6))):g<0?(f>.5?-9.5:f>-5?-3:0):0;const f0=f;f+=acc*dt;f-=f*.045*dt*(1+Math.abs(f)*.03)+(g==0?Math.sign(f)*Math.min(Math.abs(f),1.1*dt):0);if(keys.hb)f-=Math.sign(f)*Math.min(Math.abs(f),7*dt);
 const grip=keys.hb?1.6:lerp(9,3.6,clamp(Math.abs(f)/22,0,1));s*=Math.exp(-grip*dt);const yr=f/2.4*Math.tan(S.st)*(keys.hb&&Math.abs(f)>4?1.5:1);S.yaw=yr;S.h+=yr*dt;const nf=tmp.set(Math.cos(S.h),0,-Math.sin(S.h));
 const wx=fw.x*f-fw.z*s,wz=fw.z*f+fw.x*s;f=wx*nf.x+wz*nf.z;s=wx*-nf.z+wz*nf.x;S.vx=nf.x*f-nf.z*s;S.vz=nf.z*f+nf.x*s;S.pos.x+=S.vx*dt;S.pos.z+=S.vz*dt;
 for(const[x,z,r]of world.solid){const dx=S.pos.x-x,dz=S.pos.z-z,q=Math.hypot(dx,dz),m=r+1.35;if(q<m&&q>.001){const nx=dx/q,nz=dz/q;S.pos.x=x+nx*m;S.pos.z=z+nz*m;const vn=S.vx*nx+S.vz*nz;if(vn<0){S.vx-=nx*vn*1.35;S.vz-=nz*vn*1.35;S.pv+=vn*.05}}}
 const rr=Math.hypot(S.pos.x,S.pos.z);let ck=Math.atan2(S.pos.x,-S.pos.z)/Math.PI*6;if(ck<0)ck+=12;const lim=ck>1.9&&ck<10.1?CITY_R-10:910;if(rr>lim&&!(rr>CITY_R+40&&lim<500&&false)){const nx=S.pos.x/rr,nz=S.pos.z/rr;S.pos.x=nx*lim;S.pos.z=nz*lim;const vn=S.vx*nx+S.vz*nz;if(vn>0){S.vx-=nx*vn*1.1;S.vz-=nz*vn*1.1}}
 S.v=f;S.slip=s;const ax=(f-f0)/dt,ay=yr*f;S.rv+=((-ay*.0075)-S.roll)*70*dt-S.rv*7*dt;S.roll+=S.rv*dt;S.pv+=((ax*.0075)-S.pitch)*80*dt-S.pv*7*dt;S.pitch+=S.pv*dt;S.load=Math.abs(g);const top=Math.abs(f)/28,gear=top<.16?.16:top<.36?.36:top<.62?.62:1;S.rpm+=(clamp(.12+(top/gear)*.75+(g>0?.08:0),0,1)-S.rpm)*Math.min(1,dt*7);
 for(const n in wheels){const w=wheels[n];w.rotation.z-=f*dt/.33;if(n[0]=='F')w.rotation.y=S.st}steer.quaternion.copy(steer.userData.q).multiply(qq.setFromAxisAngle(yAx,S.st*5));
 marks(f,s,dt)}
const qq=new THREE.Quaternion(),yAx=new V3(0,1,0);
function place(){const v=Math.abs(S.v),t=shared.uTime.value;S.bob=Math.min(.012,v*.0011)*(Math.sin(t*23)+Math.sin(t*31.7)*.7)+(state.mode=='drive'&&v<1?Math.sin(t*41)*.0007:0);car.position.copy(S.pos);car.rotation.y=S.h;bodyG.rotation.set(S.roll,0,S.pitch);bodyG.position.y=S.bob;car.updateMatrixWorld(true);uCarInv.value.copy(car.matrixWorld).invert();gr.u.uCar.value.set(S.pos.x,S.pos.z,Math.cos(S.h),Math.sin(S.h))}
const toTrk=p=>[((p.x-tcen.x)/TRK+.5)*trk.width,((p.z-tcen.y)/TRK+.5)*trk.width];
function marks(f,s,dt){if(Math.abs(S.pos.x-tcen.x)>TRK*.3||Math.abs(S.pos.z-tcen.y)>TRK*.3||!last){const ox=S.pos.x-tcen.x,oz=S.pos.z-tcen.y,k=trk.width/TRK,dx=Math.round(ox*k),dz=Math.round(oz*k);if(last){const c=document.createElement('canvas');c.width=c.height=trk.width;c.getContext('2d').drawImage(trk,-dx,-dz);tc.fillRect(0,0,trk.width,trk.width);tc.drawImage(c,0,0)}tcen.x+=dx/k;tcen.y+=dz/k;gr.u.uTrkC.value.set(tcen.x,tcen.y,1/TRK,0);trkT.needsUpdate=true}
 const W=['FL','FR','RL','RR'].map(n=>wheels[n].getWorldPosition(new V3()));if(last&&Math.abs(f)>.15&&W[0].distanceTo(last[0])<4){tc.lineWidth=.15*trk.width/TRK;tc.lineCap='butt';tc.strokeStyle=`rgba(255,255,255,${Math.min(.75,.32+Math.abs(s)*.2)})`;W.forEach((w,i)=>{const a=toTrk(last[i]),b=toTrk(w);tc.beginPath();tc.moveTo(...a);tc.lineTo(...b);tc.stroke()});trkDirty+=dt;if(trkDirty>.05){trkT.needsUpdate=true;trkDirty=0}}last=W;
 const v=Math.abs(f)+Math.abs(s)*2.5;if(v>1.6)for(const i of[0,1,2,3])if(Math.random()<dt*(4+v*1.5)*(i>1?1:.4)){const w=W[i];dustP.emit({x:w.x,y:.12,z:w.z,vx:S.vx*.25+(Math.random()-.5)*1.4,vy:.4+Math.random()*.7,vz:S.vz*.25+(Math.random()-.5)*1.4,s:.35,g:1.2+v*.16+Math.random()*1.6,l:1.6+Math.random()*2.2,o:clamp(v*.011,.02,.17),d:1.1})}}
let fireLvl=0;function fire(dt){const on=(keys.fire||inp.fire)&&document.activeElement?.type!='range';fireLvl+=((on?1:0)-fireLvl)*Math.min(1,dt*(on?16:5));if(on)for(const e of eyes){e.getWorldPosition(tmp);for(let i=0;i<Math.ceil(dt*62);i++){tmp2.set(Math.cos(S.h)*.55,1,-Math.sin(S.h)*.55).normalize();const v=7.5+Math.random()*3.5;fireP.emit({x:tmp.x+(Math.random()-.5)*.05,y:tmp.y+.03,z:tmp.z+(Math.random()-.5)*.05,vx:tmp2.x*v+S.vx+(Math.random()-.5)*1.7,vy:tmp2.y*v+(Math.random()-.5)*1.2,vz:tmp2.z*v+S.vz+(Math.random()-.5)*1.7,s:.16,g:1.5+Math.random()*1.5,l:.5+Math.random()*.62,d:2.3,u:3.2,w:(Math.random()-.5)*5})}}
 const n=L.night;eyes[0].getWorldPosition(tmp);flame.position.set(S.pos.x+Math.cos(S.h)*2.5,4.1,S.pos.z-Math.sin(S.h)*2.5);flame.intensity=fireLvl*(lerp(26,30,n))*(.8+.35*Math.random());fireP.m.uniforms.uAmb.value.setScalar(0);return on}
// ---- cameras
const orb=new OrbitControls(cam,canvas);orb.enableDamping=true;orb.dampingFactor=.06;orb.enablePan=false;orb.minDistance=3.2;orb.maxDistance=26;orb.maxPolarAngle=1.545;orb.minPolarAngle=.5;orb.autoRotate=!calm;orb.autoRotateSpeed=.32;orb.addEventListener('start',()=>{orb.autoRotate=false});
const cc={yaw:0,pitch:.17,d:8.6,h:0,p:new V3(),look:0,idle:9};let drag=null;canvas.addEventListener('pointerdown',e=>{if(state.mode=='drive')drag=[e.clientX,e.clientY,e.pointerId]});addEventListener('pointermove',e=>{if(drag&&drag[2]==e.pointerId){cc.yaw-=(e.clientX-drag[0])*.005;cc.pitch=clamp(cc.pitch+(e.clientY-drag[1])*.004,.015,1.1);drag=[e.clientX,e.clientY,e.pointerId];cc.idle=0}});addEventListener('pointerup',()=>drag=null);addEventListener('pointercancel',()=>drag=null);canvas.addEventListener('wheel',e=>{if(state.mode=='drive')cc.d=clamp(cc.d*(1+e.deltaY*.001),5,22)},{passive:true});
function camera(dt,t){const fc=window.__app.freecam;if(fc){cam.clearViewOffset();tmp.set(fc[0],0,fc[2]).applyAxisAngle(yAx,S.h);cam.position.copy(S.pos).add(tmp).setY(fc[1]);cam.fov=fc[4];cam.lookAt(S.pos.x,fc[3],S.pos.z);cam.updateProjectionMatrix();return}const wide=innerWidth/innerHeight;if(state.mode=='show'){orb.target.set(S.pos.x,1.52,S.pos.z);const n=Math.max(0,1.05-wide);cam.fov=lerp(cam.fov,36+n*46,.1);orb.update();const off=wide>1.05?-.13:0;cam.setViewOffset(innerWidth,innerHeight,off*innerWidth,wide>1.05?0:innerHeight*.13,innerWidth,innerHeight);if(cam.position.y<.35)cam.position.y=.35}
 else{cam.clearViewOffset();cc.idle+=dt;if(cc.idle>2.2&&Math.abs(S.v)>1)cc.yaw*=Math.exp(-dt*1.6);if(state.view==1){car.updateMatrixWorld();tmp.set(-.12,1.66,-.28).applyMatrix4(bodyG.matrixWorld);cam.position.copy(tmp);const h=S.h+cc.yaw+S.st*.35;cam.fov=lerp(cam.fov,66,.12);cam.lookAt(tmp.x+Math.cos(h)*10,tmp.y-1.0-(cc.pitch-.17)*9,tmp.z-Math.sin(h)*10);cam.rotateZ(-S.roll*.4)}
  else{let dh=S.h-cc.h;dh=Math.atan2(Math.sin(dh),Math.cos(dh));cc.h+=dh*(1-Math.exp(-dt*3.2));const v=Math.abs(S.v),a=(state.view==2?S.h+t*.12:cc.h)+cc.yaw,d=(state.view==2?9.5:cc.d+v*.09)*(wide<.8?1.25:1);const pit=state.view==2?.05:cc.pitch;
   cam.position.set(S.pos.x-Math.cos(a)*Math.cos(pit)*d,1.35+Math.sin(pit)*d,S.pos.z+Math.sin(a)*Math.cos(pit)*d);cam.position.y=Math.max(.4,cam.position.y);if(v>8&&!calm){const k=(v-8)*.0009;cam.position.y+=Math.sin(t*37)*k;cam.position.x+=Math.sin(t*29)*k}cam.fov=lerp(cam.fov,46+v*.55,.08);cam.lookAt(S.pos.x+Math.cos(S.h)*v*.06,1.75,S.pos.z-Math.sin(S.h)*v*.06)}}
 cam.updateProjectionMatrix()}
// ---- shadows follow the car; a low sun needs a wide, shallow box
const lx=new V3(),ly=new V3();function shadows(){const d=key.userData,c=key.shadow.camera,h=low?30:46;const top=h*Math.max(.02,d.y)+7.5;c.left=-h;c.right=h;c.top=top;c.bottom=-top;c.near=1;c.far=520;c.updateProjectionMatrix();lx.set(d.z,0,-d.x).normalize();ly.crossVectors(d,lx);const px=2*h/key.shadow.mapSize.x,py=2*top/key.shadow.mapSize.y;tmp.copy(S.pos).setY(1.5);const a=tmp.dot(lx),b=tmp.dot(ly);tmp.addScaledVector(lx,Math.round(a/px)*px-a).addScaledVector(ly,Math.round(b/py)*py-b);key.target.position.copy(tmp);key.position.copy(tmp).addScaledVector(d,260)}
function groundLights(){const P=gr.u.uLp.value,C=gr.u.uLc.value;if(L.night<.01){C.forEach(c=>c.set(0,0,0));return}const px=S.pos.x,pz=S.pos.z;const a=world.lights.map(l=>{const d=Math.hypot(l[0]-px,l[2]-pz);return[d/(l[3]*.06+1),l]}).sort((x,y)=>x[0]-y[0]);for(let i=0;i<NL;i++){const[l0,l]=a[i],f=i>NL-6?(NL-i)/6:1;P[i].set(l[0],l[1],l[2],l[3]);C[i].set(l[4].r,l[4].g,l[4].b).multiplyScalar(l[5]*.11*L.night*f)}}
// ---- frame loop
let shT=0,pt0=0,acc=0,slow=0,nFr=0,glT=0;const mph=$('#mph'),lim=$('#lim');
function tick(dt){const t=shared.uTime.value+=dt;if(state.to!=null){const d=state.to-state.t,s=Math.abs(state.to-state.from)/(calm?.6:3.4);state.t+=Math.sign(d)*Math.min(Math.abs(d),dt*s);if(Math.abs(state.to-state.t)<1e-3)state.to=null;dirty=1;slider.value=state.t}
 if(Math.abs(state.dust-state.dustTo)>.002){state.dust+=clamp(state.dustTo-state.dust,-dt*.35,dt*.35);dirty=1}if(dirty){applyTime();dirty=0;syncTime()}
 const n=Math.max(1,Math.ceil(dt/.017));for(let i=0;i<n&&dt>0;i++)drive(dt/n);place();const f=fire(dt);fireP.update(dt);dustP.update(dt);if(state.dust>.1&&Math.random()<dt*14*state.dust){const a=Math.random()*6.3,r=6+Math.random()*28;dustP.emit({x:cam.position.x+Math.cos(a)*r,y:.5+Math.random()*2,z:cam.position.z+Math.sin(a)*r,vx:5,vy:.2,vz:2,s:4,g:7,l:4,o:.12*state.dust,d:.05})}
 if(window.__app.quick){camera(dt,t);return}camera(dt,t);shadows();const mvg=Math.abs(S.v)>.02||Math.abs(S.rv)+Math.abs(S.pv)>.002||(shT-=dt)<0;if(mvg)shT=.6;for(const l of[head,neck]){l.shadow.autoUpdate=!l.shadow.map||(mvg&&l.intensity>.01)}world.update(t,cam.position,L.night);glT-=dt;if(glT<=0){groundLights();glT=.15}reflectDue-=dt;if(face>=0)reflect();else if(reflectDue<=0){reflect();reflectDue=state.to!=null?.5:L.night>.3?(Math.abs(S.v)>2?.9:2.5):4}
 sky.dome.position.set(0,0,0);grade.uniforms.uT.value=t;snd.tick(S.rpm,S.load,Math.abs(S.v),f,L.night*clamp(1.15-Math.abs(Math.hypot(S.pos.x,S.pos.z)-CITY_R)/420,.08,.9),state.mode=='drive');
 if(state.mode=='drive'){const m=Math.round(Math.abs(S.v)*2.237);if(mph.textContent!=m){mph.textContent=m;lim.classList.toggle('over',m>6)}}comp.render()}
let dirty=0,paused=new URLSearchParams(location.search).has('still');function frame(now){requestAnimationFrame(frame);if(document.hidden||paused)return;const dt=Math.min(.05,(now-pt0)/1000||0);const raw=now-pt0;pt0=now;tick(dt);
 // keep it smooth: step the resolution down when frames run long
 if(raw<400){acc+=raw;nFr++;if(nFr==45){const a=acc/45;if(a>27&&dpr>.7){dpr=Math.max(.7,dpr*.85);resize()}else if(a<13&&dpr<Math.min(devicePixelRatio||1,dprCap)&&slow++>3){slow=0;dpr=Math.min(dpr*1.1,devicePixelRatio,dprCap);resize()}acc=nFr=0}}}
function resize(){const w=innerWidth,h=innerHeight;cam.aspect=w/h;R.setPixelRatio(dpr);R.setSize(w,h,false);comp.setPixelRatio(dpr);comp.setSize(w,h);world.points.value=dpr*clamp(h/800,.8,1.5);cam.updateProjectionMatrix()}
addEventListener('resize',()=>world&&resize());
// ---- interface
const slider=$('#time'),CARS=[
 {y:2008,n:'The Golden Mean',by:'Kyrsten Mate, Jon Sarriugarte and friends',d:'A snail on a 1960s Volkswagen Beetle chassis. Mate dreamed it, then the two drew it on a napkin and built it in West Oakland. The shell follows the golden ratio, and leather reins fire the eye stalks.',f:[['Length','15 ft 7 in'],['Seats','6 (record: 19)'],['Top speed','63 mph']],src:['Builder’s page','https://formandreform.com/golden-mean/'],ok:1},
 {y:2008,n:'Robot Heart',by:'George Mueller and the Robot Heart crew',d:'A 1972 Bristol double-decker bus with a giant heart of lights and a sound system the crew has rebuilt for years. It parks far out on the playa and plays until after sunrise.',f:[['Base','1972 Bristol bus'],['Known for','Sunrise sets']],src:['Billboard on Robot Heart','https://www.billboard.com/music/music-news/burning-man-robot-heart-george-mueller-geo-founder-died-9630680']},
 {y:2011,n:'El Pulpo Mecanico',by:'Duane Flatmo and Jerry Kunkel',d:'A 25-foot octopus of scrap metal on a 1973 Ford truck. One big cam works all eight arms, the bulging eyes and the mouths, and fire shoots from the tips of its tentacles.',f:[['Height','About 25 ft'],['Propane','200 gallons a night']],src:['Artist’s page','https://www.elpulpomecanico.com/about.html']},
 {y:2012,n:'Mayan Warrior',by:'Pablo González Vargas and a Mexico City crew',d:'A truck turned into a glowing Maya mask, with lasers and a sound system that could be seen and heard across the playa. The original burned in 2023, and a new car took its place in 2024.',f:[['Length','About 49 ft'],['First car lost','April 2023']],src:['LA Times on the rebuild','https://www.latimes.com/entertainment-arts/story/2025-10-23/from-ashes-to-dust-how-pablo-gonzalez-vargas-and-mayan-warrior-lived-to-fight-another-burning-man']}];
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const rail=$('#rail');CARS.forEach((c,i)=>{const b=el('button');b.id='car'+i;b.append(el('b','',c.y),el('span','',c.n));if(!c.ok)b.append(el('i','','Coming next'));b.onclick=()=>select(i);rail.append(b)});
function select(i){state.sel=i;const c=CARS[i];$('#yr').textContent=c.y;$('#nm').textContent=c.n;$('#by').textContent=c.by;$('#ds').textContent=c.d;const f=$('#fx');f.replaceChildren(...c.f.flatMap(([a,b])=>{const d=el('div');d.append(el('dt','',a),el('dd','',b));return d}));$('#src').textContent=c.src[0];$('#src').href=c.src[1];$('#go').hidden=!c.ok;$('#wait').hidden=!!c.ok;[...rail.children].forEach((b,k)=>b.setAttribute('aria-pressed',k==i))}
const T={sunrise:6.42,sunset:19.84,night:21.8};function goTime(k){state.from=state.t;state.to=T[k];}
document.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>goTime(b.dataset.t));slider.oninput=()=>{state.to=null;state.t=+slider.value;dirty=1};
function syncTime(){let k=null;for(const n in T)if(Math.abs(state.t-T[n])<.35)k=n;document.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t==k));const h=Math.floor(state.t),m=Math.floor((state.t-h)*60);slider.setAttribute('aria-valuetext',`${(h+11)%12+1}:${String(m).padStart(2,'0')} ${h<12?'AM':'PM'}`)}
function setMode(m){state.mode=m;document.body.classList.toggle('driving',m=='drive');if(m=='drive'){snd.start();$('#snd').setAttribute('aria-pressed',true);cc.h=S.h;cc.yaw=0;cc.pitch=.17;state.view=0;orb.enabled=false;canvas.focus({preventScroll:true})}else{orb.enabled=true;S.vx=S.vz=0;tmp.set(6.3,1.2,5.4).applyAxisAngle(yAx,S.h);cam.position.copy(S.pos).add(tmp);inp.touch=false}}
const nextView=()=>{state.view=(state.view+1)%3;cc.yaw=0},toggleLights=()=>{state.lights=!state.lights;setCarLights();$('#lit').setAttribute('aria-pressed',state.lights)};
$('#go').onclick=()=>setMode('drive');$('#exit').onclick=()=>setMode('show');$('#view').onclick=nextView;$('#lit').onclick=toggleLights;$('#dust').onclick=e=>{state.dustTo=state.dustTo?0:1;e.currentTarget.setAttribute('aria-pressed',!!state.dustTo)};$('#snd').onclick=e=>{if(!snd.c)snd.start();else snd.set(!snd.on);e.currentTarget.setAttribute('aria-pressed',snd.on)};
for(const b of document.querySelectorAll('.fire')){b.addEventListener('pointerdown',e=>{e.preventDefault();b.setPointerCapture(e.pointerId);inp.fire=true;if(!snd.c)snd.start()});for(const x of['pointerup','pointercancel','lostpointercapture'])b.addEventListener(x,()=>inp.fire=false);b.addEventListener('keydown',e=>{if(e.code=='Enter'||e.code=='Space')inp.fire=true});b.addEventListener('keyup',()=>inp.fire=false)}
const st=$('#stick'),kn=st.firstElementChild;let sid=null;const mv=e=>{const r=st.getBoundingClientRect(),x=clamp((e.clientX-r.left)/r.width*2-1,-1,1),y=clamp((e.clientY-r.top)/r.height*2-1,-1,1);inp.touch=true;inp.steer=Math.abs(x)<.1?0:x;inp.gas=Math.abs(y)<.14?0:-y;kn.style.transform=`translate(${x*38}px,${y*38}px)`};st.addEventListener('pointerdown',e=>{sid=e.pointerId;st.setPointerCapture(sid);mv(e)});st.addEventListener('pointermove',e=>e.pointerId==sid&&mv(e));for(const x of['pointerup','pointercancel'])st.addEventListener(x,()=>{sid=null;inp.steer=inp.gas=0;kn.style.transform=''});
select(0);cam.position.copy(HOME.p).add(new V3(7.0,1.1,6.0).applyAxisAngle(yAx,HOME.h));
const start=d=>{if(d&&d.t)state.t=d.t;slider.value=state.t;boot().catch(e=>{console.error(e);document.body.classList.add('failed');$('#msg').textContent='The 3D scene could not load. Reload the page to try again.'})};
window.claude?.hot?.snapshot?.(()=>({t:state.t}));window.claude?.hot?.ready?window.claude.hot.ready(start):start(window.claude?.hot?.data);
Object.assign(window.__app,{scene,car,state,S,cam,cc,orb,R,keys,inp,setMode,L,tick,goTime,reset,set(t,d=0){state.t=t;state.to=null;state.dust=state.dustTo=d;dirty=1}});
