// Propane flames as real volumes. One gas jet was simulated in 3D (source/fire3d/jet.py) and stored as 80 little blocks of heat, 64 x 64 x 160
// cells each: 40 frames of lighting up, then 40 that loop. Every flame on screen marches through those blocks, so it has a front, a back and
// an inside. They are drawn small, after the scene, with the scene's depth: arms and heads cut into the fire instead of hiding or showing it whole.
import {open,grab,bite,next,sendVolume,inflate} from './load.js';
import * as THREE from 'three';import {Pass,FullScreenQuad} from 'three/addons/postprocessing/Pass.js';import {shared} from './sky.js';
export const FIRE_LAYER=2,NS=80,H=5.183,W=2.17;const COLS=10,ROWS=8,LOOP=40,FPS=30,Y0=.11;
const VERT=`attribute vec4 ia,ib,ic;attribute vec3 ix;varying vec3 vX;varying vec3 vP;varying vec4 vA,vB,vC;
uniform vec3 uFat;
#define FAT uFat
mat3 bas(vec3 a){float k=1./(1.+a.y);return mat3(1.-a.x*a.x*k,-a.x,-a.x*a.z*k,a,-a.x*a.z*k,-a.z,1.-a.z*a.z*k);}
void main(){vX=ix;vA=ia;vB=ib;vC=ic;float y=position.y*ib.w,pad=.13*length(ic.xy)*${H};float r=min(${(W/2).toFixed(2)},.16+y*.46)+pad;vec3 p=vec3(position.x*r,y-${Y0},position.z*r);p.xz+=ic.xy*max(0.,p.y);vP=ia.xyz+bas(ix)*(ix.y<.98?p*FAT:p)*ia.w;gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`;
const FRAG=`precision highp float;precision highp sampler3D;uniform sampler3D uV,uN,uO;uniform sampler2D uD,uS;uniform float uHot;uniform mat4 uIV;uniform vec2 uRes;uniform float uFr,uUseD,uSt,uTime,uNight,uGain;uniform float uNew;varying vec3 vP,vX;varying vec4 vA,vB,vC;
uniform vec3 uFat;
#define FAT uFat
mat3 bas(vec3 a){float k=1./(1.+a.y);return mat3(1.-a.x*a.x*k,-a.x,-a.x*a.z*k,a,-a.x*a.z*k,-a.z,1.-a.z*a.z*k);}
const mat3 TW=mat3(.36,.48,-.8,-.8,.6,0.,.48,.64,.6);
// a: base xyz, scale. b: frame, seconds since the valve shut (-1 while open), seed, height. c: lean xz, turn cos sin
float cell(float f,vec3 u){f=floor(f+.5);u.xy=clamp(u.xy,vec2(VX),vec2(1.-VX));return texture(uV,vec3((vec2(mod(f,${COLS}.),floor(f/${COLS}.))+u.xy)/vec2(${COLS}.,${ROWS}.),u.z)).r;}
void main(){vec3 ro=(cameraPosition-vA.xyz)/vA.w,rd=normalize(vP-cameraPosition);{mat3 b=bas(normalize(vX));ro=ro*b;rd=rd*b;if(vX.y<.98){ro/=FAT;rd/=FAT;}}vec2 ln=vC.xy;float top=vB.w-${Y0};
 // straighten the lean, then clip the ray to a box that widens upwards like the flame does
 ro.xz-=ln*ro.y;rd.xz-=ln*rd.y;float k_=length(rd);float pad=.13*length(ln)*${H};float t0=0.,t1=1e4;
 vec4 pl[7];pl[0]=vec4(0,1,0,-top);pl[1]=vec4(0,-1,0,-${Y0});float a=.16+pad+.46*${Y0};pl[2]=vec4(1,-.46,0,-a);pl[3]=vec4(-1,-.46,0,-a);pl[4]=vec4(0,-.46,1,-a);pl[5]=vec4(0,-.46,-1,-a);
 for(int i=0;i<6;i++){float d=dot(pl[i].xyz,rd),n=-(dot(pl[i].xyz,ro)+pl[i].w);if(abs(d)<1e-5){if(n<0.)discard;}else if(d>0.)t1=min(t1,n/d);else t0=max(t0,n/d);}
 {vec2 iv=1./(rd.xz+vec2(1e-6)),m=(-vec2(${(W/2).toFixed(2)}+pad)-ro.xz)*iv,n=(vec2(${(W/2).toFixed(2)}+pad)-ro.xz)*iv,lo=min(m,n),hi=max(m,n);t0=max(t0,max(lo.x,lo.y));t1=min(t1,min(hi.x,hi.y));}
 if(uUseD>.5){vec2 s=gl_FragCoord.xy/uRes;float z=texture(uD,s).r;vec4 q=uIV*vec4(s*2.-1.,z*2.-1.,1.);t1=min(t1,distance(q.xyz/q.w,cameraPosition)/vA.w);}
 if(t1<=t0)discard;

#ifdef CARD
 // cheapest of all: one flat picture of the flame on a card that turns to face the camera
 {vec2 n=normalize(ro.xz);float dn=dot(rd.xz,n);if(abs(dn)<1e-4)discard;float t=-dot(ro.xz,n)/dn;if(t<=0.||t>t1)discard;vec3 p=ro+rd*t;float y=p.y+${Y0},u=dot(p.xz,vec2(n.y,-n.x))/${W}+.5,v=y/${H};if(u<.01||u>.99||v<.004||v>.99)discard;
  float fr=vB.x,f0=floor(fr),k=fr-f0,f1=f0+1.;if(f1>${NS-1}.)f1=${LOOP}.;
  float h=mix(texture(uS,vec2((mod(f0,${COLS}.)+u)/${COLS}.,(floor(f0/${COLS}.)+v)/${ROWS}.)).r,texture(uS,vec2((mod(f1,${COLS}.)+u)/${COLS}.,(floor(f1/${COLS}.)+v)/${ROWS}.)).r,k);
  if(vB.y>=0.)h*=smoothstep(vB.y*6.2-.65,vB.y*6.2+.05,y)*max(0.,1.-vB.y*1.1);
  h*=h;float a=smoothstep(.015,.22,h);if(a<.004)discard;vec3 c=mix(vec3(1.,.13,.012),vec3(1.,.5,.15),smoothstep(.08,.6,h))*(.25+2.6*h);float root=1.-smoothstep(.14,.46,y);c=mix(c,vec3(.05,.22,1.)*(.9+.6*uNight),root*.8);gl_FragColor=vec4(c*a*uGain,a);return;}
#endif
 float ds=1.6/uSt/k_,fr=vB.x,f0=floor(fr),k=fr-f0,f1=f0+1.;if(f1>${NS-1}.)f1=${LOOP}.;

#ifdef NOJIT
 float j=.5;
#else
 float j=fract(52.9829189*fract(dot(gl_FragCoord.xy+5.588238*uFr,vec2(.06711056,.00583715))));
#endif

 float th=step(vX.y,.98)*uNew;float off=vB.y,cut=off<0.?-9.:off*6.2-.3,tr=1.;vec3 col=vec3(0.);
 float t=t0+ds*j;for(int i=0;i<220;i++){if(t>=t1)break;float t_=t;t+=ds;vec3 p=ro+rd*t_;float y=p.y+${Y0},yn=y/${H};p.xz-=ln*(p.y*p.y/${H}-p.y);vec3 q=vec3(p.x*vC.z-p.z*vC.w,p.x*vC.w+p.z*vC.z,y);
  // a rough map says where a frame has any fire near, and the ray strides over the rest
  {vec3 c=vec3(clamp(q.xy/${W}+.5,.01,.99),clamp(q.z/${H},.01,.99));if(texture(uO,vec3((vec2(mod(f0,${COLS}.),floor(f0/${COLS}.))+c.xy)/vec2(${COLS}.,${ROWS}.),c.z)).r<.5&&(th<.5||y>1.9)){t+=max(0.,.24/k_-ds);continue;}}

#ifdef BARE
  vec3 wq=q;
#else
  // curls finer than a cell come from noise that rises with the gas. It also bends the lookup below, so the edges of the cells never line up
  float fx=mix(1.,uFat.x*.857,th),fy=mix(1.,uFat.y*1.04,th);vec3 nq=vec3(q.xy*fx,(y*fy-uTime*4.8/sqrt(vA.w))*.62)*.72+vB.z;nq=TW*nq;vec4 n=texture(uN,nq);
  vec3 wq=q+(n.rgb-.5)*vec3(.17,.17,.13)*smoothstep(.1,.6,y);

#endif
  // follow the gas between two frames instead of fading one into the other
  float v=(4.1+1.3*yn+4.*exp(-y*3.))/${FPS}.;vec2 u=wq.xy/${W}+.5;float h=cell(f0,vec3(u,(wq.z-v*k)/${H}));if(h<.004&&y>mix(.75,1.9,th))continue;h=mix(h,cell(f1,vec3(u,(wq.z+v*(1.-k))/${H})),k);
  // the stem right above the burner is thinner than a cell
  float yb=y-.10,stem=(1.-smoothstep(.03,.055+.16*yb,length(q.xy)))*smoothstep(0.,.03,yb)*(1.-smoothstep(.25,.75,yb))*step(y,vB.w);h=max(h,stem*.34);if(th>.5&&y<1.9)h=max(h,(1.-smoothstep(.0,.045+.17*yb,length(wq.xy+(wq.xy-q.xy)*2.)))*smoothstep(-.02,.02,yb)*(1.-smoothstep(.7,1.8,yb))*step(y,vB.w)*.52);if(h<.05)continue;

#ifdef BARE
  float nn=0.;
#else
  vec4 n2=texture(uN,TW*nq*2.3+.37);float nn=(n.b-.5)*.6+(n2.r-.5)*1.0;h+=nn*(.10+.10*yn)*smoothstep(.02,.18,h);
#if FRINGE>0
  // fine threads drawn out along the flow, for the feathered edge real propane has
  {vec3 fq=vec3(mat2(.8,.6,-.6,.8)*q.xy*3.6*fx,(y*fy-uTime*5.6/sqrt(vA.w))*.95)+vB.z*1.7;vec4 n3=texture(uN,fq);float th=n3.g-.5;
#if FRINGE>1
   th+=(texture(uN,fq.yzx*vec3(2.1,.9,2.1)+.21).r-.5)*.7;
#endif
   h+=th*(.07+.13*yn)*smoothstep(.03,.16,h)*(1.-.6*smoothstep(.3,.6,h));}
#endif
#endif
#ifdef DEEP
  // how much fire is around this point: light from deep inside a billow, dimmer thin skin
  float hb=(cell(f0,vec3((wq.xy+vec2(.13,0.))/${W}+.5,(wq.z+.10)/${H}))+cell(f0,vec3((wq.xy+vec2(-.065,.115))/${W}+.5,(wq.z-.10)/${H}))+cell(f0,vec3((wq.xy+vec2(-.065,-.115))/${W}+.5,(wq.z+.02)/${H})))/3.;float core=smoothstep(.10,.40,hb);
#endif
  if(off>=0.)h-=off*.20+(1.-smoothstep(cut-.35,cut+.35,y+nn*.8))*.9;
  float e=smoothstep(.15,.22,h);if(e<=0.)continue;

#if SHADE>0
  // a thin orange skin over a body bright enough to burn out to yellow-white, as it does in photos and to the eye
  float hot=smoothstep(.15,.36,h),root=1.-smoothstep(.10,.55,y+nn*.5),to=step(vX.y,.98);root*=1.-mix(.6,.82,uNew)*to;
#ifdef DEEP
  hot*=mix(.5,1.2,core);
#endif
  float a_=1.-exp(-e*mix(1.5,3.0,hot)*mix(1.,.5,root)*ds*k_*(1.+2.6*th));
  vec3 c=mix(mix(vec3(1.,.12,.01)*.55,vec3(1.,.20,.012)*1.5,to),mix(vec3(1.,.47,.13)*uHot,vec3(1.,.60,.11)*uHot*mix(2.4,mix(1.5,1.05,uNew),uNight),to),hot*hot);
  c=mix(c,vec3(.06,.24,1.)*(1.6+.8*uNight),root*.85*(1.-.5*hot*step(.3,y)));
#else
  float hot=smoothstep(.16,.50,h),root=1.-smoothstep(.14,.46,y+nn*.5);
  float a_=1.-exp(-e*mix(2.2,5.2,hot)*mix(1.,.45,root)*ds*k_*1.);
  vec3 c=mix(vec3(1.,.13,.012),mix(vec3(1.,.27,.035),vec3(1.,.50,.15),smoothstep(.45,1.,hot)),smoothstep(0.,.45,hot))*(.22+6.2*hot*hot);
  c=mix(c,vec3(.05,.22,1.)*(.9+.6*uNight),root*.8);

#endif
  col+=tr*a_*c;tr*=1.-a_;if(tr<.05)break;}
 float al=1.-tr;if(al<.004)discard;gl_FragColor=vec4(col*uGain,al);}`;
// three independent channels of smooth turbulence that tiles. Gradient noise, because the page's cloud noise shows its square grid when a flame is seen side on
function curls(N=48){const g=new Float32Array(768);for(let i=0;i<256;i++){const z=Math.random()*2-1,a=Math.random()*6.283,q=Math.sqrt(1-z*z);g.set([q*Math.cos(a),q*Math.sin(a),z],i*3)}const P=Uint8Array.from({length:256},(_,i)=>i);for(let i=255;i>0;i--){const j=Math.floor(Math.random()*(i+1));[P[i],P[j]]=[P[j],P[i]]}
 const f=t=>t*t*t*(t*(t*6-15)+10),n=(x,y,z,m,o)=>{const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z);x-=X;y-=Y;z-=Z;const u=f(x),v=f(y),w=f(z);let s=0;for(let k=0;k<8;k++){const a=k&1,b=k>>1&1,c=k>>2,h=P[(P[(P[(X+a)%m+o]+(Y+b)%m)&255]+(Z+c)%m)&255]*3;s+=(a?u:1-u)*(b?v:1-v)*(c?w:1-w)*(g[h]*(x-a)+g[h+1]*(y-b)+g[h+2]*(z-c))}return s};
 const d=new Uint8Array(N*N*N*4);let i=0;for(let z=0;z<N;z++)for(let y=0;y<N;y++)for(let x=0;x<N;x++){for(let c=0;c<3;c++)d[i++]=Math.max(0,Math.min(255,127.5+255*(.95*n(x/N*5,y/N*5,z/N*5,5,c*50)+.6*n(x/N*11,y/N*11,z/N*11,11,c*50+20))));d[i++]=255}
 const t=new THREE.Data3DTexture(d,N,N,N);t.format=THREE.RGBAFormat;t.minFilter=t.magFilter=THREE.LinearFilter;t.wrapS=t.wrapT=t.wrapR=THREE.RepeatWrapping;t.unpackAlignment=1;t.needsUpdate=true;return t}
export const LEVELS=[null,{card:1,st:1,scale:.45,floor:400,thin:.6},{bare:1,st:8,scale:.4,floor:300,thin:.5,hk:0},{st:11,scale:.45,floor:400,thin:.6},{st:16,scale:.6,floor:600,thin:.67},{st:26,scale:.9,floor:900,thin:1},
 {shade:1,st:16,scale:.6,floor:600,thin:.67},{shade:1,fr:1,st:26,scale:.9,floor:900,thin:1},{shade:1,fr:1,st:26,scale:.9,floor:900,thin:1,halo:1,shim:1},{shade:1,fr:1,st:40,scale:1,floor:1080,thin:1,halo:1,shim:1,fine:1},{shade:1,fr:2,deep:1,st:64,scale:1,floor:2160,thin:1,halo:1,shim:1,fine:1}];
const UP=[0,1,0],FATV=[2.1,.72];export const setFat=(F,q,n)=>{const[x,y]=q||[2.1,.72],u=F.m.uniforms;FATV[0]=x;FATV[1]=y;u.uFat.value.set(x,y,x);u.uNew.value=n?1:0};
// from the flame's own frame, where it runs along y, to the world. For a flame that stands upright the two are the same
const turn=(a,x,y,z)=>{if(a!==UP){x*=FATV[0];y*=FATV[1];z*=FATV[0]}const k=1/(1+a[1]);return[(1-a[0]*a[0]*k)*x+a[0]*y-a[0]*a[2]*k*z,-a[0]*x+a[1]*y-a[2]*z,-a[0]*a[2]*k*x+a[2]*y+(1-a[2]*a[2]*k)*z]};
// everything the fire needs worked out from its file. It runs in the background (a worker), where it can't hold up the picture; if the browser refuses that, here in small bites
async function cook(j,d,rest,NS,COLS,ROWS,LOOP){const X=j.x,Y=j.y;
  // blocks go side by side in one volume; the same loop adds up a flat view of each frame, for the reflections in the cars
  const w=X*COLS,h=X*ROWS,v=new Uint8Array(w*h*Y),s=new Float32Array(w*Y*ROWS);let i=0;
  for(let f=0;f<NS;f++){const cx=(f%COLS)*X,cy=Math.floor(f/COLS);for(let z=0;z<Y;z++){for(let y=0;y<X;y++){const o=(z*h+cy*X+y)*w+cx,p=(cy*Y+z)*w+cx;v.set(d.subarray(i,i+X),o);for(let x=0;x<X;x++){const e=d[i+x];if(e>40)s[p+x]+=e-40}i+=X}if(z%16==15)await rest()}}
  const oz=Math.ceil(Y/8),ox=8,B=X/ox,oc=new Uint8Array(NS*oz*ox*ox);i=0;for(let f=0;f<NS;f++)for(let z=0;z<Y;z++){for(let y=0;y<X;y++)for(let x=0;x<X;x++,i++)if(d[i]>8)oc[((f*oz+Math.floor(z/Y*oz))*ox+Math.floor(y/B))*ox+Math.floor(x/B)]=1;if(z%16==15)await rest()}
  const ow=ox*COLS,oh=ox*ROWS,om=new Uint8Array(ow*oh*oz);for(let f=0;f<NS;f++){const f2=f+1<NS?f+1:LOOP;for(let z=0;z<oz;z++)for(let y=0;y<ox;y++)for(let x=0;x<ox;x++){let v=z<4&&Math.abs(x-3.5)<1&&Math.abs(y-3.5)<1?1:0;for(const g of[f,f2])for(let a=-1;a<2&&!v;a++)for(let b=-1;b<2&&!v;b++)for(let c=-1;c<2&&!v;c++){const X_=x+c,Y_=y+b,Z=z+a;if(X_>=0&&Y_>=0&&Z>=0&&X_<ox&&Y_<ox&&Z<oz)v=oc[((g*oz+Z)*ox+Y_)*ox+X_]}om[(z*oh+Math.floor(f/COLS)*ox+y)*ow+(f%COLS)*ox+x]=v*255}await rest()}
  const c=new Uint8Array(s.length);for(let q=0;q<c.length;q++){c[q]=255*Math.sqrt(Math.min(1,s[q]/(23*X)));if(!(q&65535))await rest()}
  return{X,Y,w,h,v,ow,oh,oz,om,c}}
const BG=cook=>{self.onmessage=async({data:[u,j,a]})=>{try{const gz=async u=>new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());if(!j){const b=await gz(u),n=new DataView(b.buffer).getUint32(0,true);j=JSON.parse(new TextDecoder().decode(b.subarray(4,4+n)));u=b.subarray(4+n)}const r=await cook(j,await gz(u),()=>{},...a);postMessage([j,r],[r.v.buffer,r.om.buffer,r.c.buffer])}catch(e){postMessage([null,String(e)])}}};
async function cooked(u){const a=[NS,COLS,ROWS,LOOP];let j=null;const bin=u[0]==31&&u[1]==139;if(!bin)[j,u]=await open(u,'z');
 try{const url=URL.createObjectURL(new Blob(['('+BG+')('+cook+')'],{type:'text/javascript'})),w=new Worker(url);try{return await new Promise((ok,no)=>{const h=setTimeout(()=>no(Error('no answer')),20000);w.onmessage=e=>{clearTimeout(h);e.data[0]?ok(e.data):no(Error(e.data[1]))};w.onerror=e=>{clearTimeout(h);no(Error(e.message||'worker refused'))};w.postMessage([u,j,a])})}finally{w.terminate();URL.revokeObjectURL(url)}}
 catch(e){console.warn('fire in the foreground: '+(e.message||e));if(bin)[j,u]=await open(u,'z');return[j,await cook(j,await inflate(u),async()=>{const w=bite();if(w)await w},...a)]}}
export class Flames{
 constructor(R,low,noise){this.R=R;this.n=low?12:20;this.list=[];this.held={};this.lum=0;this.at=new THREE.Vector3();this.ready=false;this.scale=low?.5:.8;this.floor=low?400:600;this.thin=.67;
  const g=new THREE.InstancedBufferGeometry(),q=new THREE.BoxGeometry(2,1,2,1,3,1).translate(0,.5,0);g.index=q.index;g.attributes.position=q.attributes.position;
  const at=k=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(this.n*4),4);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute(k,a);return a};this.A=at('ia');this.B=at('ib');this.C=at('ic');this.X=new THREE.InstancedBufferAttribute(new Float32Array(this.n*3),3);this.X.setUsage(THREE.DynamicDrawUsage);g.setAttribute('ix',this.X);g.instanceCount=0;this.g=g;
  this.m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,depthTest:false,side:THREE.BackSide,defines:{VX:(.6/64).toFixed(5),SHADE:0,FRINGE:0},toneMapped:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,vertexShader:VERT,fragmentShader:FRAG,
   uniforms:{uNew:{value:0},uFat:{value:new THREE.Vector3(2.1,.72,2.1)},uV:{value:null},uO:{value:null},uN:{value:curls(48)},uD:{value:null},uIV:{value:new THREE.Matrix4()},uRes:{value:new THREE.Vector2(1,1)},uUseD:{value:0},uSt:{value:low?14:22},uFr:{value:0},uS:{value:null},uHot:{value:4.2},uTime:shared.uTime,uNight:shared.uNight,uGain:{value:1}}});
  this.mesh=new THREE.Mesh(g,this.m);this.mesh.frustumCulled=false;this.mesh.renderOrder=6;this.mesh.visible=false;this.mesh.layers.set(FIRE_LAYER);
  this.sheet=new THREE.DataTexture(new Uint8Array(4),1,1);this.pass=new FirePass(this)}
 async load(url,b){const[j,{X,Y,w,h,v,ow,oh,oz,om,c}]=await cooked(await(b?b.catch(()=>grab(url)):grab(url)));
  const t=new THREE.Data3DTexture(v,w,h,Y);t.format=THREE.RedFormat;t.minFilter=t.magFilter=THREE.LinearFilter;t.unpackAlignment=1;await sendVolume(this.R,t);
  const O=new THREE.Data3DTexture(om,ow,oh,oz);O.format=THREE.RedFormat;O.minFilter=O.magFilter=THREE.NearestFilter;O.unpackAlignment=1;O.needsUpdate=true;this.R.initTexture(O);await next();
  const f=new THREE.DataTexture(c,w,Y*ROWS,THREE.RedFormat);f.minFilter=f.magFilter=THREE.LinearFilter;f.unpackAlignment=1;f.needsUpdate=true;this.sheet.dispose();this.sheet=f;this.m.uniforms.uS.value=f;
  {const u=this.m.uniforms,o=[u.uV.value,u.uO.value];u.uV.value=t;u.uO.value=O;for(const x of o)x?.dispose()}this.m.defines.VX=(.6/X).toFixed(5);this.fine=X>64;this.m.needsUpdate=true;this.top=j.top;this.L=j.lum;this.ready=true;return this}
 // ten grades, cheapest to dearest. 9 and 10 want the fine volume loaded
 setLevel(n){const L=LEVELS[n],d=this.m.defines,P=this.pass;for(const k of['CARD','BARE','NOJIT','DEEP'])delete d[k];if(L.card)d.CARD=1;if(L.bare)d.BARE=d.NOJIT=1;if(L.deep)d.DEEP=1;d.SHADE=L.shade||0;d.FRINGE=L.fr||0;this.m.needsUpdate=true;
  // eased: the same look for a device that can't keep up, from fewer rays and steps
  const e=this.ease&&L.shade,mn=(x,y)=>e?Math.min(x,y):x;const c=this.cheapQ&&L.shade;this.cheap=c?[.45,900]:0;this.m.uniforms.uSt.value=c?Math.min(L.st,18):mn(L.st,18);this.scale=mn(L.scale,.7);this.floor=mn(L.floor,640);this.thin=mn(L.thin,.8);P.hk=L.hk??1;P.halo=L.halo||0;P.shim=L.shim||0;const mm=!!(L.halo||L.shim);for(const t of P.hist){t.texture.generateMipmaps=mm;t.texture.minFilter=mm?THREE.LinearMipmapLinearFilter:THREE.LinearFilter;t.dispose()}P.setSize(P.w,P.h);this.level=n;this.setBright(this.bright??1)}
 // 1 is full strength. The hot-core grades dim their core, so the orange skin and the edges keep their look; the older grades dim as a whole
 setBright(b){this.bright=b;const u=this.m.uniforms,hc=this.m.defines.SHADE>0;u.uHot.value=4.2*(hc?b:1);u.uGain.value=hc?.75+.25*b:.4+.6*b}
 // call every frame while a valve is open. o: x y z, s size, tx tz lean, vx vz speed of the car
 hold(id,o){let p=this.held[id];if(!p||p.off>=0){const r=Math.random()*6.283;p=this.held[id]={a:0,off:-1,seed:Math.random()*7,c:Math.cos(r),q:Math.sin(r),lx:o.tx,lz:o.tz,sp:.92+Math.random()*.16,sz:.88+Math.random()*.24};this.list.push(p);if(this.list.length>this.n)this.list.shift()}
  p.live=1;p.ax=o.ax||UP;p.x=o.x;p.y=o.y;p.z=o.z;p.s=o.s*p.sz;p.tx=o.tx;p.tz=o.tz;p.vx=o.vx||0;p.vz=o.vz||0;return p.a==0}
 update(dt,cam,wind){const k=1-Math.exp(-dt*5);let L=0;const P=this.at.set(0,0,0);
  this.list=this.list.filter(p=>{const w=p.sp/Math.sqrt(Math.max(.3,p.s));p.a+=dt*w;if(!p.live&&p.off<0)p.off=0;if(p.off>=0){p.off+=dt*w;const d=Math.exp(-p.off*2);p.x+=p.vx*dt*d;p.z+=p.vz*dt*d}p.live=0;
   // moving air bends the flame over time, not at once
   let wx=(wind[0]-p.vx)*.045/Math.sqrt(p.s),wz=(wind[1]-p.vz)*.045/Math.sqrt(p.s);if(p.ax!==UP){const a=p.ax,q=1/(1+a[1]),x=wx,z=wz;wx=(1-a[0]*a[0]*q)*x-a[0]*a[2]*q*z;wz=-a[0]*a[2]*q*x+(1-a[2]*a[2]*q)*z}
   p.lx+=(p.tx+wx-p.lx)*k;p.lz+=(p.tz+wz-p.lz)*k;let f=p.a*FPS;if(f>=NS)f=LOOP+(f-LOOP)%(NS-LOOP);p.f=f;p.l=(this.ready?this.L[Math.floor(f)]:0)*p.s*p.s*(p.off<0?1:Math.max(0,1-p.off*1.35));p.h=this.ready?Math.min(1,Math.max(this.top[Math.floor(f)],this.top[Math.min(NS-1,Math.floor(f)+1)])+.05):0;
   L+=p.l;const m=turn(p.ax,p.lx*2*p.s,p.h*.5*H*p.s,p.lz*2*p.s);P.x+=(p.x+m[0])*p.l;P.y+=(p.y+m[1])*p.l;P.z+=(p.z+m[2])*p.l;return p.off<.85});
  this.lum=L;if(L>0)P.multiplyScalar(1/L);const q=this.list.slice().sort((a,b)=>(b.x-cam.x)**2+(b.z-cam.z)**2-(a.x-cam.x)**2-(a.z-cam.z)**2);
  q.forEach((p,i)=>{this.A.setXYZW(i,p.x,p.y,p.z,p.s);this.B.setXYZW(i,p.f,p.off,p.seed,Math.max(.12,p.h)*H);this.C.setXYZW(i,p.lx,p.lz,p.c,p.q);this.X.setXYZ(i,...p.ax)});this.X.needsUpdate=true;
  this.g.instanceCount=this.ready?q.length:0;this.mesh.visible=this.g.instanceCount>0;this.A.needsUpdate=this.B.needsUpdate=this.C.needsUpdate=true}
 // the brightest few, for the light and reflections on the cars
 lights(pos,par,max){const F=this.list.filter(p=>p.l>.01).sort((a,b)=>b.l-a.l);let n=0;for(;n<max&&n<F.length&&this.ready;n++){const p=F[n],g=p.ax===UP?0:p.h*H*p.s*.5*(FATV[1]==.72?1:Math.min(1,.72/FATV[1]*1.2));pos[n].set(p.x+p.ax[0]*g,Math.max(.1,p.y+p.ax[1]*g-g*.8),p.z+p.ax[2]*g,p.s);par[n].set(p.f,p.l,p.h,p.off)}return n}
}
class FirePass extends Pass{
 constructor(F){super();this.F=F;this.needsSwap=true;this.enabled=false;const T=()=>new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,depthBuffer:false});this.rt=T();this.hist=[T(),T()];this.w=this.h=4;this.cc=new THREE.Color();this.vp=new THREE.Matrix4();this.inv=new THREE.Matrix4();this.d=new THREE.Vector3();this.last=-9;this.fr=0;
  const V='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',S=(u,f)=>new FullScreenQuad(new THREE.ShaderMaterial({toneMapped:false,depthTest:false,depthWrite:false,uniforms:u,vertexShader:V,fragmentShader:f}));
  // each frame marches only a few steps, from a different start; this adds it to what the last frames saw, moved along with the camera and the rising gas
  this.t=S({f:{value:this.rt.texture},p:{value:null},px:{value:new THREE.Vector2()},uK:{value:0},uIV:{value:new THREE.Matrix4()},uPV:{value:new THREE.Matrix4()},uC:{value:new THREE.Vector4()},uD:{value:new THREE.Vector3()},uUp:{value:0},uJ:{value:new THREE.Vector2()}},
   `varying vec2 v;uniform sampler2D f,p;uniform vec2 px,uJ;uniform float uK,uUp;uniform mat4 uIV,uPV;uniform vec4 uC;uniform vec3 uD;vec4 g(vec4 c){return vec4(c.rgb/(1.+max(c.r,max(c.g,c.b))),c.a);}
    void main(){vec4 c=vec4(0.),c2=vec4(0.);float W=0.;vec2 tp=(v+uJ)/px-.5,b0=floor(tp+.5);for(int x=-1;x<2;x++)for(int y=-1;y<2;y++){vec2 q=b0+vec2(x,y),d=q-tp;vec4 a=g(texture2D(f,(q+.5)*px));float w=exp(-1.1*dot(d,d));c+=a*w;c2+=a*a*w;W+=w;}
     // what the old picture may say is limited by the spread of the rays around here. Weighted by distance, or the coarser grid of rays prints through as rows of dots
     c/=W;vec4 sd=sqrt(max(vec4(0.),c2/W-c*c))*1.3+.002,cur=c,o=c;
     if(uK>0.){vec4 q=uIV*vec4(v*2.-1.,.5,1.);vec3 r=normalize(q.xyz/q.w-cameraPosition);float k=uC.w/max(.05,dot(r,uD));vec4 s=uPV*vec4(cameraPosition+r*k-vec3(0.,uUp,0.),1.);vec2 b=s.xy/s.w*.5+.5;if(b==clamp(b,0.,1.)){vec4 h=g(texture2D(p,b))-c,z=abs(h)/sd;o=mix(cur,max(vec4(0.),c+h/max(1.,max(max(z.r,z.g),max(z.b,z.a)))),uK);}}
     gl_FragColor=vec4(o.rgb/max(.004,1.-max(o.r,max(o.g,o.b))),o.a);}`);
  this.hk=1;this.halo=this.shim=0;this.q=S({a:{value:null},f:{value:null},uH:{value:0},uW:{value:0},uT:shared.uTime},`varying vec2 v;uniform sampler2D a,f;uniform float uH,uW,uT;void main(){vec2 w=v;
   // hot air above the flames bends what is behind it; dust in the air glows around them
   if(uW>0.){float m=max(textureLod(f,v-vec2(0.,.035),4.).a,textureLod(f,v-vec2(0.,.08),5.).a*.8);w+=vec2(sin(v.y*150.+uT*11.+2.*sin(v.x*95.+uT*6.)),sin(v.x*130.-uT*8.+2.*sin(v.y*75.-uT*5.)))*m*uW*.0022;}
   vec4 c=texture2D(f,v),b=texture2D(a,w);vec3 o=b.rgb*(1.-c.a)+c.rgb;if(uH>0.)o+=(textureLod(f,v,4.5).rgb*.35+textureLod(f,v,6.).rgb*.65)*uH;gl_FragColor=vec4(o,b.a);}`)}
 // the fire keeps a floor under its own resolution, counted across the shorter side so an upright phone gets it too, and may be drawn a little finer than the page. It stays sharp when the page lowers everything else to keep up
 setSize(w,h){this.w=w;this.h=h;const F=this.F,mh=Math.max(1,Math.min(w,h)),s=Math.min(F.cap??1.25,Math.max(F.scale,F.floor/mh),F.cheap?Math.max(F.cheap[0],F.cheap[1]/mh):9),a=Math.max(2,Math.round(w*s)),b=Math.max(2,Math.round(h*s));for(const t of this.hist)t.setSize(a,b);this.rt.setSize(Math.max(2,Math.round(a*F.thin)),Math.max(2,Math.round(b*F.thin)));this.last=-9}
 dispose(){for(const t of[this.rt,...this.hist])t.dispose();this.q.dispose();this.t.dispose()}
 bind(scene,cam){this.scene=scene;this.cam=cam;return this}
 // the part of the picture the flames cover, so the rest costs nothing
 crop(cam,T){const w=T.width,h=T.height,p=this.b||(this.b=new THREE.Vector4()),m=this.vm||(this.vm=new THREE.Matrix4());m.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);let x0=1,x1=-1,y0=1,y1=-1;for(const f of this.F.list){const r=1.15*f.s;for(let i=0;i<8;i++){const t=i>3?f.h*H*f.s:-.15*f.s,l=i>3?f.h*H*f.s:0;const v=turn(f.ax,(i&1?r:-r)+f.lx*l,t,(i&2?r:-r)+f.lz*l);p.set(f.x+v[0],f.y+v[1],f.z+v[2],1).applyMatrix4(m);if(p.w<.2)return[0,0,w,h];const x=p.x/p.w,y=p.y/p.w;x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}}
  const a=Math.max(0,Math.floor((x0*.5+.5)*w)-4),b=Math.max(0,Math.floor((y0*.5+.5)*h)-4),c=Math.min(w,Math.ceil((x1*.5+.5)*w)+4),d=Math.min(h,Math.ceil((y1*.5+.5)*h)+4);return[a,b,Math.max(1,c-a),Math.max(1,d-b)]}
 render(R,wb,rb){const F=this.F,u=F.m.uniforms,cam=this.cam,al=R.getClearAlpha(),m=cam.layers.mask,sh=R.shadowMap.autoUpdate,now=shared.uTime.value;R.getClearColor(this.cc);
  // fewer rays than pixels: they land between the pixels in a new place each frame, and the history below fills in the rest
  const pe=cam.projectionMatrix.elements,e8=pe[8],e9=pe[9],fk=this.fr%16+1,ha=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r-.5},jx=ha(fk,2)/this.rt.width,jy=ha(fk,3)/this.rt.height;this.vn=(this.vn||new THREE.Matrix4()).multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);this.vi=(this.vi||new THREE.Matrix4()).copy(this.vn).invert();const cA=[this.hist[1],this.rt].map(t=>this.crop(cam,t));pe[8]+=2*jx;pe[9]+=2*jy;cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
  u.uD.value=rb.depthTexture;u.uUseD.value=rb.depthTexture?1:0;u.uRes.value.set(this.rt.width,this.rt.height);u.uIV.value.copy(cam.projectionMatrixInverse).premultiply(cam.matrixWorld);u.uFr.value=this.fr=(this.fr+1)%64;R.setClearColor(0,0);for(const t of[this.rt,...this.hist]){t.scissorTest=false}for(const t of[this.hist[1],this.rt]){R.setRenderTarget(t);R.clear()}[this.hist[1],this.rt].forEach((t,i)=>{t.scissor.set(...cA[i]);t.scissorTest=true});R.setRenderTarget(this.rt);R.shadowMap.autoUpdate=false;cam.layers.set(FIRE_LAYER);
  if(!this.S)this.S=new THREE.Scene();const par=F.mesh.parent;this.S.add(F.mesh);R.render(this.S,cam);par?.add(F.mesh);pe[8]=e8;pe[9]=e9;cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();cam.layers.mask=m;R.shadowMap.autoUpdate=sh;R.setClearColor(this.cc,al);u.uUseD.value=0;u.uD.value=null;
  const t=this.t.material.uniforms,dt=now-this.last,[o,n]=this.hist;t.p.value=o.texture;t.px.value.set(1/this.rt.width,1/this.rt.height);t.uIV.value.copy(this.vi);t.uJ.value.set(-jx,-jy);t.uPV.value.copy(this.vp);cam.getWorldDirection(this.d);t.uD.value.copy(this.d);t.uC.value.w=Math.max(.5,(F.at.x-cam.position.x)*this.d.x+(F.at.y-cam.position.y)*this.d.y+(F.at.z-cam.position.z)*this.d.z);
  t.uUp.value=5*dt;t.uK.value=dt>0&&dt<.2?this.hk*.8*Math.min(1,Math.pow(.78,dt*60-1)):0;R.setRenderTarget(n);this.t.render(R);this.hist=[n,o];this.vp.copy(this.vn);this.last=now;
  const q=this.q.material.uniforms;q.a.value=rb.texture;q.f.value=n.texture;q.uH.value=this.halo*.16*(this.hz??1);q.uW.value=this.shim;R.setRenderTarget(this.renderToScreen?null:wb);this.q.render(R)}
}
