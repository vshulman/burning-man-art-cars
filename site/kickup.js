// Dust kicked up by wheels and by the bass.
// One small wind simulation on the ground around the car holds all of it (how much dust, how high, which way it moves). The picture is
// one low-resolution walk through that layer, so the cost stays the same however much dust there is. Grains are ballistic points.
import * as THREE from 'three';
import {shared,FOG} from './sky.js';
import {looseU,looseGLSL} from './loose.js';
// h: how high it billows, m: how much, thin: streaky sheet instead of billows, g: grains, life: how long it hangs (s)
export const DUSTS=[
 {n:'Off',m:0,g:0},
 {n:'Cloud',h:1,m:1,thin:0,g:0,life:3.4},
 {n:'Skim',h:.46,m:1.15,thin:1,g:0,life:2.6},
 {n:'Grit',h:.5,m:.42,thin:.3,g:1.6,life:1.3},
 {n:'Full',h:1,m:.95,thin:0,g:.8,life:2.3}];
// Your own trail while you drive: r source width, h height, w how fast it spreads sideways, m amount (1: as before).
// After dark all four go back to 1, so the night trail stays as it was
export const TRAIL={r:.85,h:.8,w:.25,m:1.45},tr=k=>TRAIL[k]+(1-TRAIL[k])*dark();
// 0 by day, 1 once the sun is well down
const dark=()=>{const d=Math.min(1,Math.max(0,(.03-shared.uSunDir.value.y)/.16));return d*d*(3-2*d)};
// Fine dust that stays in the air behind your own car by day: m how fast the trail turns into it, l how long (s), up how fast it rises, top height where that slows, out how fast it spreads.
// Smooth and thin on purpose. Nothing of it after dark
export const HANG={m:1.1,l:10,up:.85,top:2.2,out:1.5},hang=()=>HANG.m*(1-dark());
const G=60,NS=14,V4=THREE.Vector4,vs='varying vec2 vU;void main(){vU=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}';
export class KickUp{
 constructor(R,{low=false,lite=0,n=0,noise,noise2,amb,keyC,gl,gc,ug,ugC}){this.R=R;this.low=low;this.st=4;this.q=1;this.C=new THREE.Vector2();this.live=0;this.S=[];this.time=0;
  this.more=[];this.lite=lite;this.vw=new THREE.Vector2();const V=lite?'':'#define VEIL\n';const uG={value:this.G=lite||G},N=this.N=n||(lite?(low?80:112):low?120:168),uE={value:1/N},mk=()=>new THREE.WebGLRenderTarget(N,N,{count:lite?2:3,type:THREE.HalfFloatType,depthBuffer:false,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});this.a=mk();this.b=mk();
  this.cam=new THREE.Camera();this.cam.matrixWorldAutoUpdate=false;this.sc=new THREE.Scene();this.quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2));this.quad.frustumCulled=false;this.sc.add(this.quad);
  const v=()=>({value:Array.from({length:NS},()=>new V4())});
  // t0: dust, dust x height, velocity x, velocity z. t1: two drifting offsets that carry the billows along with the air
  this.sim=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,depthTest:false,depthWrite:false,toneMapped:false,uniforms:{...looseU,uG,uE,t0:{value:null},t1:{value:null},t2:{value:null},uV:{value:new V4()},uV2:{value:new THREE.Vector2()},uC:{value:new THREE.Vector2()},uO:{value:new THREE.Vector2()},uDt:{value:0},uW:{value:new THREE.Vector2()},uP:{value:new V4()},uK:{value:new THREE.Vector2(1,1)},uR:{value:new THREE.Vector2()},uNz:{value:noise2},uT:{value:0},sA:v(),sB:v(),sC:v(),nS:{value:0}},vertexShader:'out vec2 vU;void main(){vU=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}',
   fragmentShader:V+`precision highp float;in vec2 vU;
#ifdef VEIL
layout(location=2) out vec4 o2;uniform sampler2D t2;uniform vec4 uV;uniform vec2 uV2;
#endif
layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;uniform sampler2D t0,t1,uNz;uniform vec2 uC,uO,uW,uR;uniform vec4 uP;uniform float uDt,uT;uniform vec4 sA[${NS}],sB[${NS}],sC[${NS}];uniform int nS;uniform float uG,uE;uniform vec2 uK;
#define G uG
#define E uE

`+looseGLSL+`
   vec4 at(vec2 p){vec2 u=(p-uO)/G+.5;vec2 e=smoothstep(vec2(.5),vec2(.47),abs(u-.5));vec4 v=textureLod(t0,u,0.);return dot(abs(v),vec4(1.))<1e3?v*e.x*e.y:vec4(0.);}
#ifdef VEIL
   vec2 hz(vec2 p){vec2 u=(p-uO)/G+.5,e=smoothstep(vec2(.5),vec2(.47),abs(u-.5)),v=textureLod(t2,u,0.).xy;return abs(v.x)+abs(v.y)<1e3?v*e.x*e.y:vec2(0.);}
#endif
   void main(){vec2 P=uC+(vU-.5)*G;vec4 s=at(P);float H=s.y/max(s.x,1e-3);vec2 w=s.zw+uW*smoothstep(.0,1.2,H);vec2 Q=P-w*uDt;float c=G*E;
    s=at(Q);vec4 l=at(Q-vec2(c,0.)),r=at(Q+vec2(c,0.)),d=at(Q-vec2(0.,c)),u=at(Q+vec2(0.,c));vec4 av=(l+r+d+u)*.25;s=mix(s,av,vec4(vec2(min(.5,uDt*2.4*uK.y)),vec2(min(.5,uDt*3.))));
    H=s.y/max(s.x,1e-3);
    // a pile of dust pushes itself outwards, and the shear between moving and still air rolls it up
    s.zw-=vec2(r.x-l.x,u.x-d.x)/(2.*c)*uDt*2.2*uP.x*uK.y;float cl=((r.w-l.w)-(u.z-d.z))/(2.*c);vec2 ed=texture(uNz,P*.045+vec2(uT*.013,-uT*.011)).rr-.5;s.zw+=vec2(-s.w,s.z)*clamp(cl,-3.,3.)*uDt*.5+(vec2(ed.x,texture(uNz,P.yx*.05+.37).r-.5))*uDt*uK.y*(.8+length(s.zw)*4.2)*step(.004,s.x);
    s.zw*=exp(-uDt*1.55);float sp=length(s.zw);
    s.y+=s.x*uDt*uP.x*uK.x*(.27+.20*sp)*exp(-H/(1.5*uP.x*uK.x));s.xy*=exp(-uDt/uP.y*(1.+1.2*exp(-H*3.)))*(1.-smoothstep(.0,1.,1.-s.x*400.));
    float ld=-1.;for(int i=0;i<nS;i++){vec2 a=sA[i].xy,b=sA[i].zw-a;float t=clamp(dot(P-a,b)/max(dot(b,b),1e-4),0.,1.);vec2 q=P-a-b*t;float R=sB[i].x,D=length(q),g=exp(-D*D/(R*R)),lk=1.;if(g>.002&&(sC[i].w<.5||sC[i].w>1.5)){if(ld<0.)ld=dustAt(P);lk=sC[i].w>1.5?max(ld,uLk.z):ld;}// a bass hit keeps its own strength
     if(sC[i].w>1.5){float k=(.5+texture(uNz,P*.4+sB[i].w).r)*lk;s.x+=sB[i].y*g*k;s.y+=sB[i].y*g*k*sB[i].z;s.zw+=(sC[i].xy*.6+q/max(D,.05)*smoothstep(0.,R*.5,D)*(sC[i].w-1.))*g*.9;}
     else if(sC[i].w>.5){// a bass hit: the front lifts in tongues, uneven along the ground, and is shoved away from the speakers
      vec2 n=sC[i].xy;float o=dot(P-a-b*t,n),k=texture(uNz,P*.21+sB[i].w).r,k2=texture(uNz,P*.067+sB[i].w*1.7).r;float f=g*smoothstep(-.25*R,.35*R,o+.2*R)*smoothstep(.30,.80,k*.6+k2*.5);s.x+=sB[i].y*f;s.y+=sB[i].y*f*sB[i].z;s.zw+=(n*.8+normalize(q+n*.3)*.35)*sC[i].z*g*(.45+.9*k);
      float near=exp(-D*D/(R*R*5.));s.y+=s.x*near*.30*uP.x;s.zw+=n*near*sC[i].z*.24;}
     else{float k=texture(uNz,P*.13+sB[i].w*.002).r*.7+texture(uNz,P*.31+uT*.7).r*.6;k=(.12+1.7*k*k)*(1.-smoothstep(.15,1.,s.x))*lk;s.x+=sB[i].y*g*k;s.y+=sB[i].y*g*k*sB[i].z*(.45+.55*min(1.,lk));s.zw=mix(s.zw,sC[i].xy,g*sC[i].z);}}
    s.x=min(s.x,2.2);s.y=clamp(s.y,0.,s.x*2.6);vec2 uq=(Q-uO)/G+.5;vec4 f=textureLod(t1,uq,0.)-(s.zw+uW*smoothstep(0.,1.2,H)).xyxy*uDt;f.xy*=uR.x;f.zw*=uR.y;o0=dot(abs(s),vec4(1.))<1e3?s:vec4(0.);o1=dot(abs(f),vec4(1.))<1e4?f:vec4(0.);
#ifdef VEIL
    if(uV2.x<=0.){o2=vec4(0.);return;}// after dark only: a car that stops keeps its dust in the air
    vec2 vq=P-(s.zw*.6+uW)*uDt,ve=vec2(2.*c,0.);vec2 v=hz(vq),va=(hz(vq-ve)+hz(vq+ve)+hz(vq-ve.yx)+hz(vq+ve.yx))*.25;v=mix(v,va,min(.5,uDt*uV2.y));
    v.y+=v.x*uDt*uV.z*exp(-v.y/max(v.x,1e-4)/uV.w);v*=exp(-uDt/uV.y)*smoothstep(0.,.0006,v.x);
    {float w=texture(uNz,P*.083+.19).r*.6+texture(uNz,P*.21+.53).r*.4;v+=s.xy*min(1.,.2/max(s.x,1e-3))*uDt*uV.x*(.15+1.9*smoothstep(.3,.75,w))*max(0.,1.-v.x/.3);}// the trail thins out into it, so there is none at the wheels yet. Capped, so a fast car does not leave a wall, and circles in one spot do not fill up
    v.x=min(v.x,1.);v.y=clamp(v.y,0.,v.x*3.5);o2=vec4(v,0.,0.);
#endif
    }`});
  this.w=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{uG,uE,t0:{value:null},t1:{value:null},t2:{value:null},uBs:{value:0},uVe:{value:0},uVw:{value:new THREE.Vector2()},uC:{value:this.C},tDepth:{value:null},uInv:{value:new THREE.Matrix4()},uCamW:{value:new THREE.Matrix4()},uP:this.sim.uniforms.uP,uF:{value:new THREE.Vector2()},uN:{value:noise},uAmb:amb,uKey:keyC,uSunDir:shared.uSunDir,uKd:{value:new THREE.Vector3(0,1,0)},tSh:{value:null},uShM:{value:new THREE.Matrix4()},uShOn:{value:0},uGL:gl,uGC:gc,uUg:ug,uUgC:ugC,uNk:{value:new V4()},uNkC:{value:new THREE.Color(0,0,0)},uFog:shared.uFog,uGlow:shared.uGlow,tSky:shared.tSky,uStorm:shared.uStorm,uT:{value:0},uTn:{value:new THREE.Vector3(1,1,1)}},vertexShader:vs,
   fragmentShader:V+`precision highp sampler3D;precision highp sampler2DShadow;varying vec2 vU;uniform sampler2D t0,t1,tDepth,uGL;uniform sampler3D uN;uniform sampler2DShadow tSh;uniform mat4 uInv,uCamW,uShM;uniform vec2 uC,uF;uniform vec4 uP,uGC,uUg,uNk;uniform vec3 uAmb,uKey,uKd,uUgC,uNkC;uniform float uShOn,uStorm,uT,uBs;uniform vec3 uTn;${FOG}uniform float uG,uE;
#define G uG
const int N=${low?11:16};
#ifdef VEIL
uniform sampler2D t2;uniform float uVe;uniform vec2 uVw;
#endif
   vec4 sm(vec2 p){return textureLod(t0,(p-uC)/G+.5,0.);}
   void main(){gl_FragColor=vec4(0.);float z=textureLod(tDepth,vU,0.).r;vec4 v=uInv*vec4(vU*2.-1.,z*2.-1.,1.);v.xyz/=v.w;float L=length(v.xyz);vec3 rd=mat3(uCamW)*(v.xyz/L),ro=cameraPosition;
    float top=4.6*max(.35,uP.x);vec3 lo=vec3(uC.x-G*.5,-.02,uC.y-G*.5),hi=vec3(uC.x+G*.5,top,uC.y+G*.5),iv=1./(rd+vec3(1e-6)),a=(lo-ro)*iv,b=(hi-ro)*iv,mn=min(a,b),mx=max(a,b);float t0_=max(max(mn.x,mn.y),max(mn.z,.12)),t1_=min(min(mx.x,L),min(mx.y,mx.z));if(t1_<=t0_)return;
    // first a quick look along the ground for where the dust starts and ends
    float A=1e9,B=0.,ds=(t1_-t0_)/20.,j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));float vt=1.,vz=0.,vw=0.;
#ifdef VEIL
    // fine dust shows mostly with the sun behind it
    float vs=uVe*mix(.42,1.,smoothstep(.35,.9,dot(rd,uKd)));
#endif
    float lod=clamp(log2(ds*length(rd.xz)/(uG*uE)),0.,4.);for(int i=0;i<20;i++){float t=t0_+(float(i)+.5)*ds;vec3 p=ro+rd*t;vec4 s=textureLod(t0,(p.xz-uC)/G+.5,lod);if(s.x>.0015&&p.y-abs(rd.y)*ds<s.y/s.x*2.9+.25){A=min(A,t-ds);B=max(B,t+ds);}
#ifdef VEIL
     if(uVe>0.){float tv=t0_+(float(i)+j)*ds;p=ro+rd*tv;vec2 vu=(p.xz-uC)/G+.5,h=textureLod(t2,vu,lod*.5).xy;if(h.x>.0008){float H=max(h.y/h.x,.15),y=p.y/H;vec2 e=smoothstep(vec2(.5),vec2(.36),abs(vu-.5));float nz=texture(uN,vec3(p.x-uVw.x,p.y*1.7-uT*.1,p.z-uVw.y)*.085).g,k=1.-exp(-h.x/H*(.12+1.75*smoothstep(.3,.72,nz-.10*y))*exp(-y*y*.75)*smoothstep(4.6,2.6,p.y)*e.x*e.y*vs*smoothstep(2.,14.,tv)*ds);vz+=vt*k*tv;vw+=vt*k;vt*=1.-k;}}
#endif
    }if(B<=0.&&vw<.003)return;if(B<=0.){A=t0_;B=t0_;}A=max(A,t0_);B=min(B,t1_);ds=(B-A)/float(N);
    // thin things (Lucy's wire frame, railings) would print sharp stripes into the dust, so each step looks at three spots within a metre or so
    vec2 sx=vec2(0.),sy=vec2(0.);if(uShOn>.5){vec3 e1=normalize(vec3(uKd.y,-uKd.x,1e-5)),e2=cross(uKd,e1);sx=(uShM*vec4(e1,0.)).xy*.8;sy=(uShM*vec4(e2,0.)).xy*.8;}
    float tr=1.,ph=.75+1.5*pow(max(0.,dot(rd,uKd)),5.);vec3 c=vec3(0.);float zd=0.,zw=0.;
    for(int i=0;i<N&&ds>0.;i++){float t=A+(float(i)+j)*ds;vec3 p=ro+rd*t;vec4 s=sm(p.xz);if(s.x<.004)continue;float H=max(s.y/s.x,.05),y=p.y/H;if(y>2.8)continue;float pr=exp(-y*y*.75);
     vec4 f=textureLod(t1,(p.xz-uC)/G+.5,0.);vec3 st=mix(vec3(1.),vec3(.62,2.6,.62),uP.z),q=vec3(p.x,p.y-uT*.16,p.z)*st;vec3 qa=(q+vec3(f.x,0.,f.y)*st)*.17,qb=(q+vec3(f.z,0.,f.w)*st)*.17+.37;
     vec4 n=mix(texture(uN,qb),texture(uN,qa),uF.x),n2=mix(texture(uN,qb*2.7),texture(uN,qa*2.7),uF.x);float w=mix(n.g*.62+n2.g*.38,n.r*.7+n2.r*.35,uP.z*.8);
     // the noise eats the thin edges first, so the outline breaks up and the middle stays full
     float bd=(1.-exp(-s.x*3.4))*pr,de=smoothstep(.0,.55,bd*1.3-(1.-w)*1.45+.20)*pr;float sg=s.x/H*de*4.2*(.35+w);if(sg<.002)continue;
     float k=1.-exp(-sg*ds);vec3 pl=p+uKd*max(.3,H*.55);vec4 s2=sm(pl.xz);float H2=max(s2.y/max(s2.x,1e-3),.05),y2=pl.y/H2,T=exp(-s2.x/H2*exp(-y2*y2*.75)*1.9)*(.40+.95*w);
     if(uShOn>.5){vec4 q4=uShM*vec4(p,1.);vec3 u3=q4.xyz/q4.w;if(all(greaterThan(u3,vec3(0.)))&&all(lessThan(u3,vec3(1.)))){float a3=(float(i)*.618+j)*6.2832,sh=0.;for(int m=0;m<3;m++){float r3=sqrt((float(m)+fract(j+float(i)*.618))/3.);sh+=texture(tSh,vec3(u3.xy+(sx*cos(a3)+sy*sin(a3))*r3,u3.z-.0015));a3+=2.4;}T*=sh/3.;}}
     vec2 g=(p.xz-uGC.xy)*uGC.z;vec3 li=max(abs(g.x),abs(g.y))<.5?textureLod(uGL,g+.5,0.).rgb*uGC.w*1.1*exp(-p.y*.33):vec3(0.);vec3 ud=p-uUg.xyz,nd=p-uNk.xyz;li+=uUgC*uUg.w*.8/(dot(ud,ud)+3.)+uNkC*uNk.w/(pow(dot(nd,nd)+.5,.85));
     vec3 e=uAmb*1.55*(.62+.38*min(1.,p.y/(H*1.4)))*(.75+.35*w)+uKey*T*ph*1.45*mix(1.,.70,uBs)+li*mix(.15+1.25*w*w,.04+.33*w,uBs)*mix(1.,T,.35);c+=tr*k*e;zd+=tr*k*t;zw+=tr*k;tr*=1.-k;if(tr<.03)break;}
#ifdef VEIL
    if(vw>.003){vec3 e=uAmb*1.45+uKey*.8*ph*1.45;float a=1.-tr,f=vz/vw<(zw>.003?zd/zw:1e9)?1.:0.;f=clamp(.5+(zd/max(zw,1e-3)-vz/vw)*.12,0.,1.);if(zw<.003)f=1.;
     c=c*mix(1.,vt,f)+e*vw*mix(1.,tr,1.-f);zd+=vz;zw+=vw;tr*=vt;}
#endif
    if(zw<.003)return;float dy=smoothstep(.08,.45,uKd.y);vec3 al=mix(vec3(.62,.52,.41),vec3(1.45,1.32,1.14),dy);c*=al*uTn;float o=1.-tr;vec3 fv=rd*(zd/zw);float fa=max(fogAmt(fv),uStorm*.7);c=mix(c,fogCol(fv)*o,fa);gl_FragColor=vec4(c,o);}`});
  this.out=new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,depthBuffer:false});
  // grains: thrown once, then the graphics card works out the whole flight
  const M=this.M=lite?1:low?1500:5000;this.gi=0;const g=this.gg=new THREE.BufferGeometry();this.ga=new THREE.BufferAttribute(new Float32Array(M*3),3).setUsage(THREE.DynamicDrawUsage);this.gb=new THREE.BufferAttribute(new Float32Array(M*4).fill(-99),4).setUsage(THREE.DynamicDrawUsage);g.setAttribute('position',this.ga);g.setAttribute('vt',this.gb);
  this.grain=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,uniforms:{...looseU,uNow:{value:0},uPx:{value:1},uAmb:amb,uKey:keyC,uGL:gl,uGC:gc,uKd:this.w.uniforms.uKd,uFog:shared.uFog,uGlow:shared.uGlow,tSky:shared.tSky},
   vertexShader:looseGLSL+`attribute vec4 vt;uniform float uNow,uPx;uniform vec3 uAmb,uKey,uKd;uniform vec4 uGC;uniform sampler2D uGL;varying vec4 vC;void main(){float t=uNow-vt.w,k=2.1;vec3 p=position;float e=(1.-exp(-k*t))/k;p+=vt.xyz*e;p.y-=9.8*(t-e)/k;float on=step(0.,t)*step(t,2.2)*step(0.,p.y+.01);vec4 v=viewMatrix*vec4(p,1.);float h=fract(sin(dot(position.xz,vec2(12.98,78.23)))*43758.5);if(on>.5&&position.y>.01){float l=dustAt(position.xz);if(position.y<.025)l=max(l,uLk.z);on*=step(fract(h*57.31),l);}float s=(.014+.026*h*h*h)*uPx/max(.2,-v.z);gl_PointSize=clamp(s,1.4,max(1.4,.0045*uPx));
    vec2 g=(p.xz-uGC.xy)*uGC.z;vec3 li=max(abs(g.x),abs(g.y))<.5?textureLod(uGL,g+.5,0.).rgb*uGC.w*1.2:vec3(0.);vC=vec4(mix(vec3(.50,.40,.31),vec3(1.0,.89,.75),smoothstep(.08,.45,uKd.y))*(uAmb*.8+uKey*(.55+.7*h)+li),on*min(1.,s/1.4+.18));gl_Position=on>.5?projectionMatrix*v:vec4(2.,2.,2.,1.);}`,
   fragmentShader:'varying vec4 vC;void main(){vec2 q=gl_PointCoord-.5;float a=smoothstep(.25,.12,dot(q,q))*vC.a;if(a<.02)discard;gl_FragColor=vec4(vC.rgb,a);}'}));this.grain.frustumCulled=false;this.grain.renderOrder=4;this.grain.visible=false;this.gEnd=-9;this.lo=1e9;this.hi=-1}
 get on(){return this.st>0&&this.q>0&&(this.live>0||this.vl>0)}
 set(i){this.st=i;if(!i){this.live=this.vl=0;this.S.length=0;this.grain.visible=false}}
 _s(){return this.S.length<NS?(this.S.push([new V4(),new V4(),new V4()]),this.S[this.S.length-1]):null}
 // one wheel rolling from (x0,z0) to (x1,z1). amt 0..1 how hard it digs, vx/vz the car's velocity, k car size
 wheel(x0,z0,x1,z1,vx,vz,amt,k,dt,other){const D=DUSTS[this.st];if(!D.m||!this.q||amt<=0)return;const s=this._s();if(!s)return;const l=Math.hypot(x1-x0,z1-z0),r=(.34+.16*k)*(other?1:tr('r'));s[0].set(x0,z0,x1,z1);s[1].set(r,(other?1:tr('m'))*D.m*(amt/(1+.9*amt))*1.0*Math.min(1,l/(r*1.6)+dt*1.5),(.22+.55*amt)*(.35+.65*D.h)*(other?1:tr('h')),Math.random()*9);s[2].set(vx*.22,vz*.22,Math.min(1,l/r),0);this.live=D.life*3;if(!this.lite&&!other)this.vl=Math.max(this.live,hang()>0?HANG.l*3:0);if(other)this.pass=1;else this.roll=Math.max(this.roll||0,1);
  const v=Math.hypot(vx,vz);if(D.g&&v>.5&&!this.lite){let n=dt*D.g*amt*(this.low?260:900);while(n>Math.random()){n--;const u=Math.random(),b=(.1+Math.random()*.5);this._g(x0+(x1-x0)*u+(Math.random()-.5)*.25*k,.03,z0+(z1-z0)*u+(Math.random()-.5)*.25*k,vx*(.55-b)+(Math.random()-.5)*1.6,(.7+Math.random()*Math.random()*3.4)*(.35+amt*.75),vz*(.55-b)+(Math.random()-.5)*1.6)}}}
 // a far car seen as one source: from (x0,z0) to (x1,z1), r metres wide
 plume(x0,z0,x1,z1,vx,vz,amt,r,dt,gain=1){const D=DUSTS[this.st];if(!D.m||!this.q||amt<=0)return;const s=this._s();if(!s)return;const l=Math.hypot(x1-x0,z1-z0);s[0].set(x0,z0,x1,z1);s[1].set(r,gain*D.m*(amt/(1+.9*amt))*Math.min(1,l/(r*1.6)+dt*1.5),(.22+.55*amt)*(.35+.65*D.h),Math.abs(x0*1.7+z0*2.3)%9);s[2].set(vx*.22,vz*.22,Math.min(1,l/r),0);this.live=D.life*3;this.pass=1}
 // the body slams the ground at x,z. pow 0..1, k car size
 hit(x,z,vx,vz,pow,k){const D=DUSTS[this.st];if(!D.m||!this.q||pow<=0)return;const s=this._s(),r=.4+.22*k;if(s){s[0].set(x-vx*.02,z-vz*.02,x+vx*.02,z+vz*.02);s[1].set(r,(.35+.65*D.m)*(.10+1.15*pow),.22+.3*pow,Math.random()*9);s[2].set(vx*.35,vz*.35,.7,2+pow*2.6)}this.live=Math.max(1,D.life)*2.2;this.roll=Math.max(this.roll||0,.8);
  let c=(this.low?40:130)*(.3+pow);while(c-->0){const a=Math.random()*6.283,q=Math.random()*r,v=.5+Math.random()*2.4;this._g(x+Math.cos(a)*q,.02,z+Math.sin(a)*q,vx*.45+Math.cos(a)*v,(.6+Math.random()*2.6)*(.6+.7*pow),vz*.45+Math.sin(a)*v)}}
 // a kick drum under a row of speakers from a to b (Vector3), n points out into the crowd
 thump(a,b,n,pow){const D=DUSTS[this.st];if(!D.m||!this.q)return;const s=this._s();if(s){s[0].set(a.x+n.x*.5,a.z+n.z*.5,b.x+n.x*.5,b.z+n.z*.5);pow*=1-.8*Math.min(1,this.roll||0);s[1].set(1.15,D.m*.70*pow,.14+.24*D.h,Math.random()*9);s[2].set(n.x,n.z,4.6*pow*(D.thin>.8?1.5:1),1)}this.live=D.life*2.2;
  if(D.g){let c=(this.low?130:520)*D.g*pow;while(c-->0){const u=Math.random(),o=.1+Math.pow(Math.random(),1.6)*3.6,f=Math.exp(-o*.42);this._g(a.x+(b.x-a.x)*u+n.x*o,.0,a.z+(b.z-a.z)*u+n.z*o,n.x*(.2+Math.random()*1.3)*f+(Math.random()-.5)*.7,(.9+Math.random()*2.5)*f*(.6+.4*pow),n.z*(.2+Math.random()*1.3)*f+(Math.random()-.5)*.7,-o*.016)}}}
 _g(x,y,z,vx,vy,vz,t=0){const i=this.gi=(this.gi+1)%this.M;this.ga.array.set([x,y,z],i*3);this.gb.array.set([vx,vy,vz,this.time-t],i*4);this.lo=Math.min(this.lo,i);this.hi=Math.max(this.hi,i);this.gEnd=this.time+2.2}
 _draw(m,to){const R=this.R,o=R.getRenderTarget(),s=R.shadowMap.autoUpdate,ac=R.autoClear;R.shadowMap.autoUpdate=false;R.autoClear=false;this.quad.material=m;R.setRenderTarget(to);R.render(this.sc,this.cam);R.setRenderTarget(o);R.shadowMap.autoUpdate=s;R.autoClear=ac}
 // once per frame: x,z is the middle of the patch of ground that can hold dust
 update(dt,x,z,wx,wz){this.time+=dt;this.bs=(this.bs??1)+(1-Math.min(1,(this.roll||0)*2)-(this.bs??1))*(1-Math.exp(-Math.max(0,dt)*4));const D=DUSTS[this.st];if(this.hi>=0){for(const[a,n]of[[this.ga,3],[this.gb,4]]){a.clearUpdateRanges();a.addUpdateRange(this.lo*n,(this.hi-this.lo+1)*n);a.needsUpdate=true}this.lo=1e9;this.hi=-1}this.grain.visible=this.time<this.gEnd&&this.st>0&&this.q>0;this.grain.material.uniforms.uNow.value=this.time;
  if(!this.on||dt<=0){this.S.length=0;return}this.live-=dt;if(this.vl>0)this.vl-=dt;const c=this.G/this.N,u=this.sim.uniforms,ph=this.time/2.4;u.uO.value.copy(this.C);this.C.set(Math.round(x/c)*c,Math.round(z/c)*c);u.uC.value.copy(this.C);u.uDt.value=dt;u.uT.value=this.time;u.uW.value.set(wx,wz);// under the speakers dust drops between beats so each kick reads as its own puff; behind a moving car it hangs
  this.roll=Math.max(0,(this.roll||0)-dt*.5);this.pass=Math.max(0,(this.pass||0)-dt*.5);u.uP.value.set(D.h,D.life*(this.lk||1)*(.21+.79*Math.min(1,Math.max(this.roll,this.pass*.55))),D.thin,0);{const k=this.lite?0:Math.min(1,this.roll*1.25);u.uK.value.set(1+(tr('h')-1)*k,1+(tr('w')-1)*k)}
  const f=q=>q-Math.floor(q),p0=f(ph),p1=f(ph+.5),o0=f((this.time-dt)/2.4),o1=f((this.time-dt)/2.4+.5);u.uR.value.set(p0<o0?0:1,p1<o1?0:1);this.w.uniforms.uF.value.x=1-Math.abs(p0*2-1);
  u.nS.value=this.S.length;this.S.forEach((s,i)=>{u.sA.value[i].copy(s[0]);u.sB.value[i].copy(s[1]);u.sC.value[i].copy(s[2])});this.S.length=0;u.t0.value=this.a.textures[0];u.t1.value=this.a.textures[1];if(!this.lite){const m=hang();this.vw.x+=wx*dt;this.vw.y+=wz*dt;u.t2.value=this.a.textures[2];u.uV.value.set(m*Math.min(1,Math.max(0,this.roll*5-3.5)),HANG.l*(.5+.5*Math.min(1,this.roll*1.25)),HANG.up,HANG.top);u.uV2.value.set(m,HANG.out)}this._draw(this.sim,this.b);[this.a,this.b]=[this.b,this.a]}
 size(w,h){const k=this.low?.28:.36;this.out.setSize(Math.max(2,Math.round(w*k)),Math.max(2,Math.round(h*k)));this.pxh=h}
 // after the scene is drawn, before the grade: reads the scene's depth so dust wraps around wheels and people instead of cutting through them
 render(cam,depth,key,lamp,under){if(under){const u=under.uniforms,c=this.cam;u.tDepth.value=depth;u.uInv.value.copy(cam.projectionMatrixInverse);u.uCamW.value.copy(cam.matrixWorld);c.matrixWorld.copy(cam.matrixWorld);if(!under.bank)this._draw(under,this.out);c.matrixWorld.identity()}let L=[this,...this.more,...(this.wide?[this.wide]:[])].filter(k=>k.on);if(!L.length&&!(under&&under.bank))return!!under;for(const k of L)k.far=k==this?0:k==this.wide?1e9:Math.hypot(k.C.x-cam.position.x,k.C.y-cam.position.z);
  // farthest first, each laid over what is behind it
  if(under&&under.bank){const B=under.bank,c=this.cam,F=L.filter(k=>k==this?B.near(cam):B.hides(k.C.x,k.C.y,cam)).sort((a,b)=>b.far-a.far);F.forEach((k,i)=>k._ray(cam,depth,key,lamp,this.out,i>0));L=L.filter(k=>!F.includes(k));under.transparent=F.length>0;under.blending=F.length?THREE.CustomBlending:THREE.NoBlending;under.blendSrc=THREE.OneFactor;under.blendDst=THREE.OneMinusSrcAlphaFactor;c.matrixWorld.copy(cam.matrixWorld);this._draw(under,this.out);c.matrixWorld.identity()}
  L.sort((a,b)=>b.far-a.far).forEach((k,i)=>k._ray(cam,depth,key,lamp,this.out,!!under||i>0));return true}
 _ray(cam,depth,key,lamp,out,over){const w=this.w;w.transparent=over;w.blending=over?THREE.CustomBlending:THREE.NoBlending;w.blendSrc=THREE.OneFactor;w.blendDst=THREE.OneMinusSrcAlphaFactor;const u=this.w.uniforms;u.t0.value=this.a.textures[0];u.t1.value=this.a.textures[1];u.uBs.value=this.lite?0:(this.bs??1)*(this.dim??1);if(!this.lite){u.t2.value=this.a.textures[2];u.uVe.value=this.vl>0?1-dark():0;u.uVw.value.copy(this.vw)}u.tDepth.value=depth;{const e=lamp.matrixWorld.elements;u.uNk.value.set(e[12],e[13],e[14],lamp.intensity*.055)}u.uNkC.value.copy(lamp.color);u.uInv.value.copy(cam.projectionMatrixInverse);u.uCamW.value.copy(cam.matrixWorld);u.uT.value=this.time;u.uKd.value.copy(key.userData);const sh=key.castShadow&&key.shadow.intensity>0&&key.shadow.map&&key.shadow.map.depthTexture;u.uShOn.value=sh?1:0;if(sh){u.tSh.value=sh;u.uShM.value.copy(key.shadow.matrix)}
  const c=this.cam;c.matrixWorld.copy(cam.matrixWorld);this._draw(this.w,out);c.matrixWorld.identity()}
 px(cam){this.grain.material.uniforms.uPx.value=this.pxh/(2*Math.tan(cam.fov*Math.PI/360))}
}
// for the last pass: lays the dust over the picture, following the edges of whatever stands in it
export const LAY=`uniform sampler2D tDust,tDepthD;uniform float uDustOn;uniform vec2 uDustPx,uNF;float lz(float d){return uNF.x*uNF.y/(uNF.y-d*(uNF.y-uNF.x));}
vec3 layDust(vec3 c,vec2 u){if(uDustOn<.5)return c;float z=lz(textureLod(tDepthD,u,0.).r);vec2 g=u/uDustPx-.5,b=floor(g),f=g-b;vec4 s=vec4(0.);float w=0.;for(int y=-1;y<3;y++)for(int x=-1;x<3;x++){vec2 o=vec2(float(x),float(y)),q=(b+o+.5)*uDustPx,d=o-f;float k=exp(-dot(d,d)*.62)/(.02+abs(lz(textureLod(tDepthD,q,0.).r)-z)/max(z,.5));s+=textureLod(tDust,q,0.)*k;w+=k;}s/=w;return c*(1.-s.a)+s.rgb;}
`;
export const layU=()=>({tDust:{value:null},tDepthD:{value:null},uDustOn:{value:0},uDustPx:{value:new THREE.Vector2(1,1)},uNF:{value:new THREE.Vector2(.1,1000)}});
