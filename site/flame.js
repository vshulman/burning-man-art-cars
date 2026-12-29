// Propane flames as real volumes. One gas jet was simulated in 3D (source/fire3d/jet.py) and stored as 96 little blocks of heat, 48 x 48 x 104
// cells each: 40 frames of lighting up, then 56 that loop. Every flame on screen marches through those blocks, so it has a front, a back and
// an inside. They are drawn small, after the scene, with the scene's depth: arms and heads cut into the fire instead of hiding or showing it whole.
import * as THREE from 'three';import {Pass,FullScreenQuad} from 'three/addons/postprocessing/Pass.js';import {shared} from './sky.js';
export const FIRE_LAYER=2,NS=96,H=4.9,W=2.25;const X=48,Y=104,COLS=12,ROWS=8,LOOP=40,FPS=30,Y0=.11;
const VERT=`attribute vec4 ia,ib,ic;varying vec3 vP;varying vec4 vA,vB,vC;
void main(){vA=ia;vB=ib;vC=ic;float y=position.y*ib.w,pad=.13*length(ic.xy)*${H};float r=min(${(W/2).toFixed(2)},.22+y*.62)+pad;vec3 p=vec3(position.x*r,y-${Y0},position.z*r);p.xz+=ic.xy*max(0.,p.y);vP=ia.xyz+p*ia.w;gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`;
const FRAG=`precision highp float;precision highp sampler3D;uniform sampler3D uV,uN;uniform sampler2D uD;uniform mat4 uIV;uniform vec2 uRes;uniform float uUseD,uSt,uTime,uNight,uGain;varying vec3 vP;varying vec4 vA,vB,vC;
// a: base xyz, scale. b: frame, seconds since the valve shut (-1 while open), seed, height. c: lean xz, turn cos sin
float cell(float f,vec3 u){f=floor(f+.5);u.xy=clamp(u.xy,vec2(${(.6/X).toFixed(5)}),vec2(${(1-.6/X).toFixed(5)}));return texture(uV,vec3((vec2(mod(f,${COLS}.),floor(f/${COLS}.))+u.xy)/vec2(${COLS}.,${ROWS}.),u.z)).r;}
void main(){vec3 ro=(cameraPosition-vA.xyz)/vA.w,rd=normalize(vP-cameraPosition);vec2 ln=vC.xy;float top=vB.w-${Y0};
 // straighten the lean, then clip the ray to a box that widens upwards like the flame does
 ro.xz-=ln*ro.y;rd.xz-=ln*rd.y;float k_=length(rd);float pad=.13*length(ln)*${H};float t0=0.,t1=1e4;
 vec4 pl[7];pl[0]=vec4(0,1,0,-top);pl[1]=vec4(0,-1,0,-${Y0});float a=.22+pad+.62*${Y0};pl[2]=vec4(1,-.62,0,-a);pl[3]=vec4(-1,-.62,0,-a);pl[4]=vec4(0,-.62,1,-a);pl[5]=vec4(0,-.62,-1,-a);
 for(int i=0;i<6;i++){float d=dot(pl[i].xyz,rd),n=-(dot(pl[i].xyz,ro)+pl[i].w);if(abs(d)<1e-5){if(n<0.)discard;}else if(d>0.)t1=min(t1,n/d);else t0=max(t0,n/d);}
 {vec2 iv=1./(rd.xz+vec2(1e-6)),m=(-vec2(${(W/2).toFixed(2)}+pad)-ro.xz)*iv,n=(vec2(${(W/2).toFixed(2)}+pad)-ro.xz)*iv,lo=min(m,n),hi=max(m,n);t0=max(t0,max(lo.x,lo.y));t1=min(t1,min(hi.x,hi.y));}
 if(uUseD>.5){vec2 s=gl_FragCoord.xy/uRes;float z=texture(uD,s).r;vec4 q=uIV*vec4(s*2.-1.,z*2.-1.,1.);t1=min(t1,distance(q.xyz/q.w,cameraPosition)/vA.w);}
 if(t1<=t0)discard;
 float ds=max((t1-t0)/uSt,.05),fr=vB.x,f0=floor(fr),k=fr-f0,f1=f0+1.;if(f1>${NS-1}.)f1=${LOOP}.;
 ivec2 g=ivec2(gl_FragCoord.xy)&1;float j=(float(g.x*2+(g.x^g.y))+.5)*.25;
 float off=vB.y,cut=off<0.?-9.:off*6.2-.3,tr=1.;vec3 col=vec3(0.);
 for(float t=t0+ds*j;t<t1;t+=ds){vec3 p=ro+rd*t;float y=p.y+${Y0},yn=y/${H};p.xz-=ln*(p.y*p.y/${H}-p.y);vec3 q=vec3(p.x*vC.z-p.z*vC.w,p.x*vC.w+p.z*vC.z,y);
  // follow the gas between two frames instead of fading one into the other
  float v=mix(3.8,6.2,min(1.,y*.7))/${FPS}.;vec3 u=vec3(q.xy/${W}+.5,0.);float h=mix(cell(f0,vec3(u.xy,(y-v*k)/${H})),cell(f1,vec3(u.xy,(y+v*(1.-k))/${H})),k);
  // the stem right above the burner is thinner than a block can hold
  float yb=y-.10,stem=(1.-smoothstep(.03,.055+.16*yb,length(q.xy)))*smoothstep(0.,.03,yb)*(1.-smoothstep(.25,.75,yb))*step(y,vB.w);h=max(h,stem*.34);if(h<.03)continue;
  // finer curls than the blocks can hold, carried upwards by the same gas
  vec3 nq=vec3(q.xy,(y-uTime*6./sqrt(vA.w))*.62)*.72+vB.z;vec4 n=texture(uN,nq),n2=texture(uN,nq*2.7+.37);float nn=(n.g-.5)*.55+(n2.g-.5)*.85;
  h+=nn*(.15+.17*yn)*smoothstep(.02,.18,h);if(off>=0.)h-=off*.20+(1.-smoothstep(cut-.35,cut+.35,y+nn*.8))*.9;
  float e=smoothstep(.15,.22,h);if(e<=0.)continue;
  float hot=smoothstep(.17,.56,h),root=1.-smoothstep(.14,.46,y+nn*.5);
  float a_=1.-exp(-e*mix(2.2,5.2,hot)*mix(1.,.45,root)*ds*k_*1.);
  vec3 c=mix(vec3(1.,.13,.012),mix(vec3(1.,.27,.035),vec3(1.,.50,.15),smoothstep(.45,1.,hot)),smoothstep(0.,.45,hot))*(.22+6.6*hot*hot);
  c=mix(c,vec3(.05,.22,1.)*(.9+.6*uNight),root*.8);
  col+=tr*a_*c;tr*=1.-a_;if(tr<.03)break;}
 float al=1.-tr;if(al<.004)discard;gl_FragColor=vec4(col*uGain,al);}`;
export class Flames{
 constructor(R,low,noise){this.n=low?12:20;this.list=[];this.held={};this.lum=0;this.at=new THREE.Vector3();this.ready=false;this.scale=low?.4:.5;
  const g=new THREE.InstancedBufferGeometry(),q=new THREE.BoxGeometry(2,1,2,1,3,1).translate(0,.5,0);g.index=q.index;g.attributes.position=q.attributes.position;
  const at=k=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(this.n*4),4);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute(k,a);return a};this.A=at('ia');this.B=at('ib');this.C=at('ic');g.instanceCount=0;this.g=g;
  this.m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,depthTest:false,side:THREE.BackSide,toneMapped:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,vertexShader:VERT,fragmentShader:FRAG,
   uniforms:{uV:{value:null},uN:{value:noise},uD:{value:null},uIV:{value:new THREE.Matrix4()},uRes:{value:new THREE.Vector2(1,1)},uUseD:{value:0},uSt:{value:low?14:22},uTime:shared.uTime,uNight:shared.uNight,uGain:{value:1}}});
  this.mesh=new THREE.Mesh(g,this.m);this.mesh.frustumCulled=false;this.mesh.renderOrder=6;this.mesh.visible=false;this.mesh.layers.set(FIRE_LAYER);
  this.sheet=new THREE.DataTexture(new Uint8Array(4),1,1);this.pass=new FirePass(this)}
 async load(url){const j=await(await fetch(url)).json(),b=atob(j.z),u=new Uint8Array(b.length);for(let i=0;i<u.length;i++)u[i]=b.charCodeAt(i);
  const d=new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
  // blocks go side by side in one volume; the same loop adds up a flat view of each frame, for the reflections in the cars
  const w=X*COLS,h=X*ROWS,v=new Uint8Array(w*h*Y),s=new Float32Array(w*Y*ROWS);let i=0;
  for(let f=0;f<NS;f++){const cx=(f%COLS)*X,cy=Math.floor(f/COLS);for(let z=0;z<Y;z++)for(let y=0;y<X;y++){const o=(z*h+cy*X+y)*w+cx,p=(cy*Y+z)*w+cx;v.set(d.subarray(i,i+X),o);for(let x=0;x<X;x++){const e=d[i+x];if(e>40)s[p+x]+=e-40}i+=X}if(f%16==15)await new Promise(r=>setTimeout(r))}
  const t=new THREE.Data3DTexture(v,w,h,Y);t.format=THREE.RedFormat;t.minFilter=t.magFilter=THREE.LinearFilter;t.unpackAlignment=1;t.needsUpdate=true;this.m.uniforms.uV.value=t;
  const c=new Uint8Array(s.length);for(let q=0;q<c.length;q++)c[q]=255*Math.sqrt(Math.min(1,s[q]/1100));const f=new THREE.DataTexture(c,w,Y*ROWS,THREE.RedFormat);f.minFilter=f.magFilter=THREE.LinearFilter;f.unpackAlignment=1;f.needsUpdate=true;this.sheet=f;
  this.top=j.top;this.L=j.lum;this.ready=true;return this}
 // call every frame while a valve is open. o: x y z, s size, tx tz lean, vx vz speed of the car
 hold(id,o){let p=this.held[id];if(!p||p.off>=0){const r=Math.random()*6.283;p=this.held[id]={a:0,off:-1,seed:Math.random()*7,c:Math.cos(r),q:Math.sin(r),lx:o.tx,lz:o.tz,sp:.92+Math.random()*.16,sz:.88+Math.random()*.24};this.list.push(p);if(this.list.length>this.n)this.list.shift()}
  p.live=1;p.x=o.x;p.y=o.y;p.z=o.z;p.s=o.s*p.sz;p.tx=o.tx;p.tz=o.tz;p.vx=o.vx||0;p.vz=o.vz||0;return p.a==0}
 update(dt,cam,wind){const k=1-Math.exp(-dt*5);let L=0;const P=this.at.set(0,0,0);
  this.list=this.list.filter(p=>{const w=p.sp/Math.sqrt(Math.max(.3,p.s));p.a+=dt*w;if(!p.live&&p.off<0)p.off=0;if(p.off>=0){p.off+=dt*w;const d=Math.exp(-p.off*2);p.x+=p.vx*dt*d;p.z+=p.vz*dt*d}p.live=0;
   // moving air bends the flame over time, not at once
   p.lx+=(p.tx+(wind[0]-p.vx)*.045/Math.sqrt(p.s)-p.lx)*k;p.lz+=(p.tz+(wind[1]-p.vz)*.045/Math.sqrt(p.s)-p.lz)*k;let f=p.a*FPS;if(f>=NS)f=LOOP+(f-LOOP)%(NS-LOOP);p.f=f;p.l=(this.ready?this.L[Math.floor(f)]:0)*p.s*p.s*(p.off<0?1:Math.max(0,1-p.off*1.35));p.h=this.ready?Math.min(1,Math.max(this.top[Math.floor(f)],this.top[Math.min(NS-1,Math.floor(f)+1)])+.05):0;
   L+=p.l;P.x+=(p.x+p.lx*2*p.s)*p.l;P.y+=(p.y+p.h*.5*H*p.s)*p.l;P.z+=(p.z+p.lz*2*p.s)*p.l;return p.off<.85});
  this.lum=L;if(L>0)P.multiplyScalar(1/L);const q=this.list.slice().sort((a,b)=>(b.x-cam.x)**2+(b.z-cam.z)**2-(a.x-cam.x)**2-(a.z-cam.z)**2);
  q.forEach((p,i)=>{this.A.setXYZW(i,p.x,p.y,p.z,p.s);this.B.setXYZW(i,p.f,p.off,p.seed,Math.max(.12,p.h)*H);this.C.setXYZW(i,p.lx,p.lz,p.c,p.q)});
  this.g.instanceCount=this.ready?q.length:0;this.mesh.visible=this.g.instanceCount>0;this.A.needsUpdate=this.B.needsUpdate=this.C.needsUpdate=true}
 // the brightest few, for the light and reflections on the cars
 lights(pos,par,max){const F=this.list.filter(p=>p.l>.01).sort((a,b)=>b.l-a.l);let n=0;for(;n<max&&n<F.length&&this.ready;n++){const p=F[n];pos[n].set(p.x,p.y,p.z,p.s);par[n].set(p.f,p.l,p.h,p.off)}return n}
}
class FirePass extends Pass{
 constructor(F){super();this.F=F;this.needsSwap=true;this.enabled=false;this.rt=new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,depthBuffer:false});this.w=this.h=4;this.cc=new THREE.Color();
  this.q=new FullScreenQuad(new THREE.ShaderMaterial({toneMapped:false,depthTest:false,depthWrite:false,uniforms:{a:{value:null},f:{value:this.rt.texture},uT:shared.uTime,px:{value:new THREE.Vector2()}},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',
   // a four-tap average hides the marching pattern; hot air above and around a flame bends what is behind it
   fragmentShader:`varying vec2 v;uniform sampler2D a,f;uniform vec2 px;uniform float uT;void main(){vec2 o=px*.5;vec4 c=.25*(texture2D(f,v+vec2(o.x,o.y))+texture2D(f,v+vec2(-o.x,o.y))+texture2D(f,v+vec2(o.x,-o.y))+texture2D(f,v-o));vec4 b=texture2D(a,v);gl_FragColor=vec4(b.rgb*(1.-c.a)+c.rgb,b.a);}`}))}
 setSize(w,h){this.w=w;this.h=h;const s=this.F.scale;this.rt.setSize(Math.max(2,Math.round(w*s)),Math.max(2,Math.round(h*s)))}
 dispose(){this.rt.dispose();this.q.dispose()}
 bind(scene,cam){this.scene=scene;this.cam=cam;return this}
 render(R,wb,rb){const F=this.F,u=F.m.uniforms,cam=this.cam,al=R.getClearAlpha(),m=cam.layers.mask,sh=R.shadowMap.autoUpdate,bg=this.scene.background;R.getClearColor(this.cc);
  u.uD.value=rb.depthTexture;u.uUseD.value=rb.depthTexture?1:0;u.uRes.value.set(this.rt.width,this.rt.height);u.uIV.value.copy(cam.projectionMatrixInverse).premultiply(cam.matrixWorld);R.setRenderTarget(this.rt);R.setClearColor(0,0);R.clear();R.shadowMap.autoUpdate=false;cam.layers.set(FIRE_LAYER);
  if(!this.S){this.S=new THREE.Scene();}const par=F.mesh.parent;this.S.add(F.mesh);R.render(this.S,cam);par?.add(F.mesh);cam.layers.mask=m;R.shadowMap.autoUpdate=sh;R.setClearColor(this.cc,al);u.uUseD.value=0;u.uD.value=null;
  const q=this.q.material.uniforms;q.a.value=rb.texture;q.px.value.set(1/this.rt.width,1/this.rt.height);R.setRenderTarget(this.renderToScreen?null:wb);this.q.render(R)}
}
