// Makes things stand on the playa instead of floating over it.
// 1  soft contact shade: how much sky each patch of ground loses to the thing above it, worked out once per model from its real shape
// 2  long sun and moon shadows for everything beyond the detailed shadow around your car
// 3  wind-blown dust: low mounds against the base and a dusty lower edge
import * as THREE from 'three';
import {shared} from './sky.js';
import {PS} from './size.js';
import {wetU} from './mud.js';
import {n2Shape} from './nextcars.js';
const CELL=[8,12],MAXI=1400,V=new THREE.Vector3(),M=new THREE.Matrix4(),I=new THREE.Matrix4(),WD=[.94,.34];
export const rootU={uFar:{value:null},uFarM:{value:new THREE.Matrix4()},uFarK:{value:0},uFarR:{value:new THREE.Vector2(1/2048,1/2048)},uBase:{value:0},uAO:{value:null},uAK:{value:.8}};
// goes into the ground's shader: beyond the detailed shadow, look in the wide one
export function farShadow(s){Object.assign(s.uniforms,{uFar:rootU.uFar,uFarM:rootU.uFarM,uFarK:rootU.uFarK,uFarR:rootU.uFarR});
 const L=THREE.ShaderChunk.lights_fragment_begin,a=/directLight\.color \*= \( directLight\.visible && receiveShadow \) \? getShadow\( directionalShadowMap\[ i \][^;]*;/;if(!a.test(L))console.error('root: no anchor');
 s.fragmentShader=s.fragmentShader.replace('void main() {',`uniform highp sampler2DShadow uFar;uniform mat4 uFarM;uniform float uFarK;uniform vec2 uFarR;
float farLit(vec3 w,vec2 nc){if(uFarK<.5)return 1.;vec2 e=abs(nc-.5);float out_=smoothstep(.455,.495,max(e.x,e.y));if(out_<=0.)return 1.;vec3 q=(uFarM*vec4(w,1.)).xyz;vec2 b=abs(q.xy-.5);float in_=1.-smoothstep(.44,.5,max(b.x,b.y));if(in_<=0.||q.z>=1.)return 1.;
 float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2832,s=0.;for(int i=0;i<6;i++){float a=j+float(i)*2.4,r=sqrt((float(i)+.5)/6.)*1.5;s+=texture(uFar,vec3(q.xy+vec2(cos(a),sin(a))*r*uFarR,q.z));}return mix(1.,s/6.,out_*in_);}
void main() {`).replace('#include <lights_fragment_begin>',L.replace(a,m=>m+'\n#if defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX == 0\ndirectLight.color*=mix(1.,farLit(vW,vDirectionalShadowCoord[ i ].xy),directionalLightShadows[ i ].shadowIntensity);\n#endif'))}
// a dusty lower edge for anything that stands on the ground
export function dusty(s){s.uniforms.uBase=rootU.uBase;s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vDy;').replace('#include <project_vertex>','#include <project_vertex>\n{vec4 q=vec4(transformed,1.);\n#ifdef USE_INSTANCING\nq=instanceMatrix*q;\n#endif\nvDy=(modelMatrix*q).xyz;}');
 s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vDy;uniform float uBase;').replace('#include <lights_physical_fragment>',`if(uBase>.01){float n=.5+.25*sin(vDy.x*5.3+sin(vDy.z*3.7)*1.7)+.25*sin(vDy.z*7.1+vDy.x*2.3+vDy.y*9.),b=exp(-max(vDy.y,0.)/(.07+.30*n))*uBase;
#ifdef USE_INSTANCING
b*=.4;
#endif
diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.40,.335,.255),b*.80);metalnessFactor*=1.-b*.8;roughnessFactor=mix(roughnessFactor,.95,b*.8);}\n#include <lights_physical_fragment>`)}
export class Root{
 constructor(R,scene,gr,low){this.R=R;this.low=low;this.gr=gr;this.scene=scene;this.level=0;this.kinds={};this.n=0;this.stat=[];this.cars=[];this.q=[];this.dirty=true;this.k=0;
  const c=this.c=low?128:256,fl={depthBuffer:false,type:THREE.HalfFloatType,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,generateMipmaps:false};
  this.hr=new THREE.WebGLRenderTarget(c,c,fl);this.at=new THREE.WebGLRenderTarget(c*CELL[0],c*CELL[1],{depthBuffer:false,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});this.at.texture.anisotropy=4;rootU.uAO.value=this.at.texture;
  // lowest and highest point above every spot, in one go
  this.hm=new THREE.ShaderMaterial({side:THREE.DoubleSide,depthTest:false,depthWrite:false,transparent:true,blending:THREE.CustomBlending,blendEquation:THREE.MaxEquation,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,uniforms:{uSl:{value:new THREE.Vector2()}},vertexShader:'varying float vY;uniform vec2 uSl;void main(){vec4 p=modelMatrix*vec4(position,1.);vY=p.y;p.xz+=uSl*clamp(p.y,0.,1.2);gl_Position=projectionMatrix*viewMatrix*p;}',fragmentShader:'varying float vY;void main(){gl_FragColor=vec4(-vY,vY,0.,1.);}'});
  this.hs=new THREE.Scene();this.hc=new THREE.OrthographicCamera(-1,1,1,-1,0,200);this.hc.up.set(0,0,-1);this.hc.position.y=100;this.hc.lookAt(0,0,0);
  this.am=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{uH:{value:this.hr.texture},uS:{value:1}},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',
   fragmentShader:`varying vec2 v;uniform sampler2D uH;uniform float uS;float s2(float t){return t*t/(1.+t*t);}
   void main(){float occ=0.,ct=0.,dr=0.,cw=0.,dw=0.;float R=min(uS*2.,14.);
    for(int a=0;a<28;a++){float an=float(a)*.2243995;vec2 d=vec2(cos(an),sin(an));float up=0.,lo=1e3;bool any_=false;
     for(int i=0;i<18;i++){float r=.04+R*pow((float(i)+.5)/18.,2.);vec2 h=texture2D(uH,v+d*r/(2.*uS)).rg;vec2 u=v+d*r/(2.*uS);if(u.x<0.||u.y<0.||u.x>1.||u.y>1.)break;
      float f=h.x>-90.&&-h.x<.3?1.:0.,w1=exp(-r*r*7.)*r,w2=exp(-r*r*1.6)*r*(1.+.0*r);ct+=f*w1;cw+=w1;dr+=f*w2;dw+=w2;
      if(h.x>-90.){lo=min(lo,max(-h.x-.22,0.)/r);up=max(up,h.y/r);any_=true;}}
     if(any_)occ+=max(0.,s2(up)-s2(lo));}
    occ/=28.;vec2 e=abs(v-.5)*2.;float k=1.-smoothstep(.80,.99,max(e.x,e.y));gl_FragColor=vec4(occ*k,ct/cw*k,dr/dw*k,1.);}`});
  this.quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2),this.am);this.quad.frustumCulled=false;this.as=new THREE.Scene();this.as.add(this.quad);this.ac=new THREE.Camera();
  // one flat patch per thing, all in one draw
  const p=new THREE.PlaneGeometry(2,2).rotateX(-Math.PI/2),g=this.g=new THREE.InstancedBufferGeometry();g.index=p.index;g.setAttribute('position',p.attributes.position);this.A=new THREE.InstancedBufferAttribute(new Float32Array(MAXI*4),4).setUsage(THREE.DynamicDrawUsage);this.B=new THREE.InstancedBufferAttribute(new Float32Array(MAXI*4),4).setUsage(THREE.DynamicDrawUsage);g.setAttribute('iA',this.A);g.setAttribute('iB',this.B);g.instanceCount=0;
  this.mesh=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,toneMapped:false,blending:THREE.CustomBlending,blendSrc:THREE.ZeroFactor,blendDst:THREE.SrcColorFactor,blendEquation:THREE.AddEquation,uniforms:{uAO:rootU.uAO,uAK:rootU.uAK,uFog:shared.uFog},
   vertexShader:`attribute vec4 iA,iB;varying vec2 vU;varying vec3 vP;varying float vK;void main(){vec2 l=position.xz;vec2 c=vec2(mod(iA.w,${CELL[0]}.),floor(iA.w/${CELL[0]}.));vU=(c+vec2(l.x,-l.y)*.498+.5)/vec2(${CELL[0]}.,${CELL[1]}.);l*=iA.z;vP=vec3(iA.x+l.x*iB.x+l.y*iB.y,.012,iA.y-l.x*iB.y+l.y*iB.x);vK=iB.z;gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`,
   fragmentShader:`varying vec2 vU;varying vec3 vP;varying float vK;uniform sampler2D uAO;uniform float uAK;uniform vec4 uFog;
   float fogAmt(vec3 v){float L=length(v);float y0=max(cameraPosition.y,0.),y1=0.;float dy=y1-y0;float e0=exp(-y0/uFog.z);float m=abs(dy)<.01?e0:uFog.z*(e0-1.)/dy;return 1.-exp(-L*(uFog.x+uFog.y*m));}
   void main(){vec3 a=texture2D(uAO,vU).rgb;float f=1.-fogAmt(vP-cameraPosition);float o=clamp(1.-pow(max(0.,1.-a.r*uAK),1.5)*(1.-.68*min(1.,a.g*2.6)),0.,1.)*vK*f*f;gl_FragColor=vec4(mix(vec3(1.),vec3(.07,.075,.09),o),1.);}`}));
  this.mesh.frustumCulled=false;this.mesh.renderOrder=1;this.mesh.visible=false;scene.add(this.mesh);
  // the wide shadow
  const n=low?1024:2048;this.N=n;this.H=low?130:230;const dt=new THREE.DepthTexture(n,n,THREE.UnsignedIntType);dt.compareFunction=THREE.LessEqualCompare;dt.minFilter=dt.magFilter=THREE.LinearFilter;
  this.frt=new THREE.WebGLRenderTarget(n,n,{depthTexture:dt,generateMipmaps:false,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter});rootU.uFar.value=dt;rootU.uFarR.value.set(1/n,1/n);
  this.fs=new THREE.Scene();this.fc=new THREE.OrthographicCamera(-1,1,1,-1,1,1500);this.fm=new THREE.MeshBasicMaterial({side:THREE.DoubleSide,colorWrite:false});this.px=[];this.cen=new THREE.Vector3(1e9,0,0);this.dir=new THREE.Vector3();this.mv=[];this.wideCars=[];this.max=false;const o=R.getRenderTarget();R.setRenderTarget(this.frt);R.clear();R.setRenderTarget(o)}
 // a thing's shape seen from above. rel: meshes with the matrix that puts them in the thing's own space
 shape(id,rel){if(this.kinds[id])return this.kinds[id];let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9,y1=0;for(const[g,m]of rel){const p=g.attributes.position;for(let i=0;i<p.count;i++){V.fromBufferAttribute(p,i).applyMatrix4(m);if(V.y>26)continue;x0=Math.min(x0,V.x);x1=Math.max(x1,V.x);z0=Math.min(z0,V.z);z1=Math.max(z1,V.z);y1=Math.max(y1,V.y)}}
  const k={id,cell:this.n++,x:(x0+x1)/2,z:(z0+z1)/2,half:Math.max(x1-x0,z1-z0)/2+Math.min(4.5,.5+y1*.4)};if(k.cell>=CELL[0]*CELL[1]){console.error('root: full');return null}this.kinds[id]=k;this.q.push([k,rel]);return k}
 cook(){const j=this.q.shift();if(!j)return;const[k,rel]=j,R=this.R,o=R.getRenderTarget(),ac=R.autoClear,al=R.getClearAlpha(),cc=R.getClearColor(new THREE.Color());this.hs.clear();for(const[g,m]of rel){const x=new THREE.Mesh(g,this.hm);x.matrixAutoUpdate=false;x.matrix.copy(m);x.frustumCulled=false;this.hs.add(x)}
  const c=this.hc;c.left=c.bottom=-k.half;c.right=c.top=k.half;c.position.set(k.x,100,k.z);c.updateProjectionMatrix();R.autoClear=false;R.setRenderTarget(this.hr);R.setClearColor(new THREE.Color().setRGB(-99,-99,0,THREE.LinearSRGBColorSpace),1);const gl=R.getContext();gl.clearBufferfv(gl.COLOR,0,[-99,-99,0,1]);// leaning a little each way, so that upright walls, which have no width from above, are seen too
  for(const[a,b]of[[0,0],[.3,0],[-.3,0],[0,.3],[0,-.3]]){this.hm.uniforms.uSl.value.set(a,b);R.render(this.hs,c)}
  this.am.uniforms.uS.value=k.half;const n=this.c;this.at.viewport.set(k.cell%CELL[0]*n,Math.floor(k.cell/CELL[0])*n,n,n);this.at.scissor.copy(this.at.viewport);this.at.scissorTest=true;R.setRenderTarget(this.at);R.render(this.as,this.ac);R.setRenderTarget(o);R.autoClear=ac;R.setClearColor(cc,al);this.hs.clear();k.ok=true;this.dirty=true}
 rel(root){root.updateWorldMatrix(true,true);I.copy(root.matrixWorld).invert();const a=[];root.traverse(o=>{if(o.isMesh&&o.name!='flames'&&o.name!='fx')a.push([o.geometry,I.clone().multiply(o.matrixWorld)])});return a}
 own(id,root,skip=[]){if(id in this.kinds)return this.kinds[id];root.updateWorldMatrix(true,true);I.copy(root.matrixWorld).invert();const a=[],go=o=>{if(skip.includes(o))return;if(o.isMesh&&!o.material.isShaderMaterial&&o.geometry.attributes.position)a.push([o.geometry,I.clone().multiply(o.matrixWorld)]);o.children.forEach(go)};go(root);const k=this.shape(id,a);if(!k)this.kinds[id]=null;return k}
 // things that never move: list of {p, r, s}
 still(id,root,list,big){const k=this.shape(id,this.rel(root));if(k)for(const e of list)this.stat.push({k,x:e.p.x,z:e.p.z,r:e.r||0,s:e.s||1,big});this.dirty=true}
 // shape for the wide shadow. m: mesh or instanced mesh that is already in place
 caster(m,car){const o=m.isInstancedMesh?new THREE.InstancedMesh(m.geometry,this.fm,car!=null?16:1):new THREE.Mesh(m.geometry,this.fm);if(car!=null)o.count=0;else if(m.isInstancedMesh){o.instanceMatrix=m.instanceMatrix;o.count=m.count;o.boundingSphere=m.boundingSphere}o.matrixAutoUpdate=o.matrixWorldAutoUpdate=false;m.updateWorldMatrix(true,false);o.matrixWorld.copy(m.matrixWorld);if(car!=null){o.frustumCulled=false;this.mv.push([o,car])}this.fs.add(o);this.stale=true}
 world(w){for(const[n,root,list]of w.kinds){const l=/^camp/.test(n)?list.filter(e=>Math.hypot(e.p.x,e.p.z)<430*PS+45):list;if(l.length)this.still(n,root,l,/man|temple/.test(n))}for(const c of w.casters)if(!c.bike)this.caster(c.im)}
 piece(P){this.still(P.id,P.far,[{p:{x:P.x,z:P.z},r:P.r,s:P.s||1}],true);P.far.traverse(o=>{if(o.isMesh)this.caster(o)})}
 crowd(f){this.f=f;f.rigs.forEach((r,i)=>{if(!r)return;const ms=r.mesh.filter(m=>m.material.name=='far');r.k_=this.shape('car-'+r.c.id,ms.map(m=>[n2Shape(r.c,m.geometry),new THREE.Matrix4()]));for(const m of ms)this.caster(m,i)})}
 // people and bikes: they bend in their own shader, so they bring it along. The numbers are the ones already on screen
 folk(L){if(!this.low)for(const m of L){const o=new THREE.Mesh(m.geometry,m.customDepthMaterial);o.frustumCulled=false;o.matrixAutoUpdate=false;this.fs.add(o)}}
 set(n){this.level=n;this.mesh.visible=n>0;rootU.uFarK.value=n>1?1:0;rootU.uBase.value=n>2?1:0;this.stale=true;for(const s of this.stat)if(s.mound)s.mound.visible=false;this.dirty=true}
 // cars: [[number in CARS, x, z, heading, strength]], foc: middle of the detailed shadow, d: towards the sun or moon, sun: how much of the light comes straight from it
 update(cars,foc,cam,d,sun){if(!this.level)return;this.cook();{const b=1-Math.min(1,wetU.uWet.value*1.3);if(b!=this.bw){this.bw=b;this.dirty=true}}const A=this.A.array,B=this.B.array;let n=0;const put=(k,x,z,r,s,w)=>{if(!k||!k.ok||n>=MAXI)return;const c=Math.cos(r),q=Math.sin(r);A.set([x+(k.x*c+k.z*q)*s,z+(-k.x*q+k.z*c)*s,k.half*s,k.cell],n*4);B.set([c,q,w,1],n*4);n++};
  const nk=1-.6*shared.uNight.value;for(const[i,x,z,h,w,o]of cars){if(o){const id=o.c.id;put(this.own('own-'+id,o.root,o.loose),x,z,h,1,w*nk);for(const p of o.loose)if(p.visible){const e=p.matrixWorld.elements;put(this.own('part-'+(p.userData.shade||id+p.id),p),e[12],e[14],Math.atan2(-e[2],e[0]),1,nk)}continue}const r=this.f&&this.f.rigs[i];if(r)put(r.k_,x,z,h,1,w*nk)}const dy=n;for(const s of this.stat)put(s.k,s.x,s.z,s.r,s.s,s.mound&&s.mound.visible?0:s.k&&s.k.id=='bike'?this.bw:1);this.g.instanceCount=n;this.A.clearUpdateRanges();this.B.clearUpdateRanges();const u=this.dirty?n:dy;this.A.addUpdateRange(0,(this.dirty||this.ln!=dy?n:u)*4);this.B.addUpdateRange(0,(this.dirty||this.ln!=dy?n:u)*4);this.ln=dy;this.A.needsUpdate=this.B.needsUpdate=true;this.dirty=false;rootU.uBase.value=this.level>2?1-.85*wetU.uWet.value:0;rootU.uAK.value=.95-.35*sun;
  if(this.level>2)for(const s of this.stat)if(s.big&&s.k.ok&&s.k.id!='hybycozo'){const v=Math.hypot(cam.x-s.x,cam.z-s.z)<s.k.half+75;if(v&&!s.mound)this.pile(s);if(s.mound&&s.mound.visible!=v){s.mound.visible=v;this.dirty=true}}
  if(this.level>1){this.k++;const far=Math.hypot(foc.x-this.cen.x,foc.z-this.cen.z)>25,turn=this.dir.dot(d)<.999995,mv=this.mv.length&&(!this.low||this.max)&&(this.k&1)==0;if(far||turn||this.stale||mv)this.wide(foc,d,far||turn)}}
 wide(foc,d,move){this.stale=false;const R=this.R,c=this.fc,H=this.H;if(move||this.cen.x>1e8){this.cen.set(foc.x,0,foc.z);this.dir.copy(d)}const top=H*Math.max(.02,this.dir.y)+34;c.left=-H;c.right=H;c.top=top;c.bottom=-top;c.updateProjectionMatrix();c.position.copy(this.cen).addScaledVector(this.dir,700);c.up.set(0,1,0);c.lookAt(this.cen);c.updateMatrixWorld();
  rootU.uFarM.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(c.projectionMatrix).multiply(c.matrixWorldInverse);this.top=top;for(const[o,i]of this.mv){let n=0;if(!this.low||this.max)for(const w of this.wideCars)if(w[0]==i&&n<16)o.setMatrixAt(n++,M.makeRotationY(w[3]).setPosition(w[1],0,w[2]));o.count=n;o.visible=n>0;if(n)o.instanceMatrix.needsUpdate=true}
  const o=R.getRenderTarget(),a=R.shadowMap.autoUpdate;R.shadowMap.autoUpdate=false;R.setRenderTarget(this.frt);R.clear();R.render(this.fs,c);R.setRenderTarget(o);R.shadowMap.autoUpdate=a}
 // dust the wind left against the base: a real, low mound in the ground's own material
 pile(s){const k=s.k,n=this.low?56:120,g=new THREE.PlaneGeometry(2,2,n,n).rotateX(-Math.PI/2),cx=k.cell%CELL[0],cy=Math.floor(k.cell/CELL[0]);const c=Math.cos(s.r),q=Math.sin(s.r);
  const m=this.gr.make(sh=>{Object.assign(sh.uniforms,{uAO:rootU.uAO,uAK:rootU.uAK,uCl:{value:new THREE.Vector3(cx,cy,k.half*s.s)},uCs:{value:new THREE.Vector2(c,q)}});
   const H=`uniform sampler2D uAO;uniform vec3 uCl;uniform vec2 uCs;vec2 cu(vec2 l){return(uCl.xy+vec2(l.x,-l.y)*.498+.5)/vec2(${CELL[0]}.,${CELL[1]}.);}float nz(vec2 p){return .5+.2*sin(p.x*1.7+sin(p.y*1.1)*1.3)+.18*sin(p.y*2.3+p.x*.7+2.)+.12*sin(p.x*4.1-p.y*3.3);}
float pileAt(vec2 l,vec2 w){vec2 wd=vec2(${WD}),b=vec2(wd.x*uCs.x-wd.y*uCs.y,wd.x*uCs.y+wd.y*uCs.x)/uCl.z;float a=textureLod(uAO,cu(l),0.).b,t=textureLod(uAO,cu(l-b*.9),0.).b,t2=textureLod(uAO,cu(l-b*1.8),1.).b;float m=.44*(a*.75+t*.55+t2*.30)*(.35+1.1*nz(w));return .19*(1.-exp(-m/.19));}`;
   sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec2 vL;'+H).replace('#include <begin_vertex>','vec3 transformed=position;vL=position.xz;transformed.y=pileAt(vL,(modelMatrix*vec4(position,1.)).xz)+.004;').replace('vW=(modelMatrix','vW=(modelMatrix');
   sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nvarying vec2 vL;uniform float uAK;'+H);return sh});
  m.polygonOffset=true;m.polygonOffsetFactor=m.polygonOffsetUnits=-1;const o=new THREE.Mesh(g,m);o.visible=false;o.position.set(s.x+(k.x*c+k.z*q)*s.s,0,s.z+(-k.x*q+k.z*c)*s.s);o.rotation.y=s.r;o.scale.set(k.half*s.s,1,k.half*s.s);o.receiveShadow=true;o.frustumCulled=true;o.geometry.computeBoundingSphere();this.scene.add(o);s.mound=o}
}
