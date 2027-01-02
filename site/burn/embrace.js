// Embrace burns (2014, at seven in the morning), after photos of the real one: two puffs of smoke, fire out of the crowns and the eyes, then the boards
// go from the heads down and bare the timber, black smoke leans away with the wind, whirls of dust walk off, the towers fall, and a dust storm closes over it.
// The boards are the ones of the page's own model. Each chars, curls up, lets go, and is carried off burning or drops to the ground
import * as THREE from 'three';
import {feed,par} from './fire.js';
const V3=THREE.Vector3;
// when the fire reaches a place on the skin. The same as skin() in build_embrace.py
export const SKIN=`float skinT(vec3 p){float x=p.x,y=p.y;return x<.25?(y>14.?8.+(21.9-y)*1.9:23.+(14.-y)*1.5)+max(0.,-x-4.)*1.3*(1.-smoothstep(12.,15.,y)):(y>11.?9.5+(17.7-y)*2.1:23.6+(11.-y)*1.5)+max(0.,x-5.)*1.3*(1.-smoothstep(9.5,12.5,y));}
float pat(vec3 p){return (texture(uN,p*.045+.31).r-.5)*11.+(texture(uN,p*.19+.7).g-.5)*4.;}
`;
export class Boards{
 constructor(bn,mesh){const g=mesh.geometry,P=g.attributes.position,N=g.attributes.normal,I=g.index.array,n=P.count,s=mesh.scale.x,o=mesh.position;const par_=new Int32Array(n).map((_,i)=>i),f=i=>{while(par_[i]!=i){par_[i]=par_[par_[i]];i=par_[i]}return i};for(let i=0;i<I.length;i+=3){const a=f(I[i]),b=f(I[i+1]),c=f(I[i+2]);par_[b]=a;par_[f(c)]=a}
  const C=new Map();for(let i=0;i<n;i++){const r=f(i);let c=C.get(r);if(!c)C.set(r,c={n:0,x:0,y:0,z:0,u:0,v:0,w:0,lo:[9e9,9e9,9e9],hi:[-9e9,-9e9,-9e9]});const p=[P.getX(i)*s+o.x,P.getY(i)*s+o.y,P.getZ(i)*s+o.z];c.n++;c.x+=p[0];c.y+=p[1];c.z+=p[2];c.u+=N.getX(i);c.v+=N.getY(i);c.w+=N.getZ(i);for(let k=0;k<3;k++){c.lo[k]=Math.min(c.lo[k],p[k]);c.hi[k]=Math.max(c.hi[k],p[k])}}
  let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};const list=[];
  for(const c of C.values()){c.x/=c.n;c.y/=c.n;c.z/=c.n;const l=Math.hypot(c.u,c.v,c.w)||1;c.u/=l;c.v/=l;c.w/=l;c.d=Math.hypot(c.hi[0]-c.lo[0],c.hi[1]-c.lo[1],c.hi[2]-c.lo[2]);c.r=rnd();const q=(c.x/13)**2+(c.z/9.6)**2;
   // 0 stays, 1 a loose board, 2 eaten where it is (the dark skin under the boards, the gaps, the heart), 3 not there any more on the day of the burn (ropes and their props)
   c.k=c.hi[1]<.35&&c.n<20?0:q>1.18&&c.hi[1]<3.4||c.d>5.2&&c.n<70||c.d>5.5&&c.n<400&&q>1.05?3:c.n>=8&&c.n<=40&&c.d>.12?1:2;if(c.k==1)list.push(c)}
  this.dbg=[...C.values()].filter(c=>c.d>5).map(c=>[c.n,c.k,+c.d.toFixed(1),...[c.x,c.y,c.z].map(v=>+v.toFixed(1))]).slice(0,40);const A=new Float32Array(n*4),B=new Float32Array(n*4);for(let i=0;i<n;i++){const c=C.get(f(i));if(c.k==2&&c.n>40)A.set([P.getX(i)*s+o.x,P.getY(i)*s+o.y,P.getZ(i)*s+o.z,c.r],i*4);else A.set([c.x,c.y,c.z,c.r],i*4);B.set([c.u,c.v,c.w,c.k],i*4)}
  g.setAttribute('aC',new THREE.BufferAttribute(A,4));g.setAttribute('aN',new THREE.BufferAttribute(B,4));this.count=list.length;
  const U=this.U={uN:bn.b.U.uN,uBt2:bn.b.U.uT,uOn:{value:1},uSc:{value:s},uOf:{value:o.clone()},uWd:{value:new THREE.Vector2(...bn.D.wind)}};
  const VH=`precision highp sampler3D;uniform sampler3D uN;attribute vec4 aC,aN;uniform float uBt2,uSc;uniform vec3 uOf;uniform vec2 uWd;varying vec4 vBu;varying vec3 vBp;${SKIN}vec3 rt(vec3 v,vec3 a,float t){float c=cos(t);return v*c+cross(a,v)*sin(t)+a*dot(a,v)*(1.-c);}
  // where a board is and how it lies. a: seconds since the fire got to it
  void board(inout vec3 p,inout vec3 m){vec3 c=aC.xyz,N=normalize(aN.xyz+1e-5);float r=aC.w,k=aN.w,r2=fract(r*71.3),r3=fract(r*313.7),r4=fract(r*1117.1),a=uBt2-skinT(c)-pat(c);vBu=vec4(uBt2-skinT(p)-pat(c*.6+p*.4),k,r,0.);vBp=p;if(k>2.5){p=vec3(0.,-50.,0.);return;}if(k<.5)vBu.x=-9.;if(k<.5||k>1.5)return;
   float R=3.2+4.5*r2*r2+(r3>.93?9.*r4:0.);vec3 d=p-c;p+=N*dot(d,d)*.34*(.3+r4)*smoothstep(.8,R,a);d=p-c;float s=a-R;if(s<=0.){vBu.w=0.;return;}
   vec3 ax=normalize(vec3(r2-.5,r3-.5,r4-.5)+1e-3);float fly=step(r3,.42)*step(2.5,c.y);
   if(fly>.5){float T=5.+6.*r4,v=5.+7.*r2,w=s/T;vBu.w=1.+w;if(w>1.){p=vec3(0.,-50.,0.);return;}d=rt(d,ax,s*(2.+5.*r4))*(1.-.75*w);m=rt(m,ax,s*(2.+5.*r4));vec3 q=c+N*1.6*(1.-exp(-s))+vec3(0.,v*(s-.5*(1.-exp(-s*2.))),0.);q.xz+=uWd*s*s*.5*(.3+r2)*smoothstep(0.,1.5,s);q+=(vec3(texture(uN,q*.03+r).r,texture(uN,q*.03+r+.3).g,texture(uN,q*.03+r+.6).b)-.5)*min(s,4.)*5.;p=q+d;}
   else{float g=.04+.6*r4*r4*smoothstep(13.,4.,length(c.xz)),v=3.+4.5*r2,tl=max(.25,(c.y-g)/v+.35),w=min(1.,s/tl),y=max(g,c.y-v*(s-.35*(1.-exp(-s/.35))));vBu.w=2.+w;float turns=(1.+floor(r4*3.))*6.2832*step(1.2,c.y)*(r2<.5?-1.:1.);vec3 up=vec3(0.,sign(N.y+.01),0.),x=cross(N,up);float l=length(x),an=atan(l,dot(N,up))*smoothstep(0.,1.,w);x=l>1e-3?x/l:vec3(1.,0.,0.);d=rt(rt(d,ax,turns*w),x,an);m=rt(rt(m,ax,turns*w),x,an);d.y*=mix(1.,.35,smoothstep(.8,1.,w));
    vec2 out_=N.xz*(.6+2.6*r3)*(1.-exp(-s*.9));p=vec3(c.x+out_.x+.5*sin(s*3.+r*40.)*(1.-w),y,c.z+out_.y+.5*cos(s*2.6+r*70.)*(1.-w))+d;}
  }
`;
  const FH=`precision highp sampler3D;uniform sampler3D uN;uniform float uBt2;varying vec4 vBu;varying vec3 vBp;
  // hole: how far the edge of a place that is burning away has come
  float eaten(out float hole){float f=texture(uN,vBp*.85+vBu.z).g,g=texture(uN,vBp*.23+vBu.z*5.).r,st=vBu.w>2.9?step(.45,fract(vBu.z*57.3)):0.;float e=vBu.x-(vBu.y>1.5?1.6:6.5+5.*fract(vBu.z*17.7)+st*900.)-(f-.5)*2.6-(g-.5)*9.;hole=smoothstep(-1.,0.,e);return e;}
`;
  const V=s_=>{s_.vertexShader=VH+s_.vertexShader.replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>\nvec3 bp_=position*uSc+uOf,bn_=objectNormal;board(bp_,bn_);objectNormal=bn_;').replace('#include <begin_vertex>','#include <begin_vertex>\ntransformed=(bp_-uOf)/uSc;').replace('vAw=(modelMatrix*vec4(position,1.))','vAw=(modelMatrix*vec4(transformed,1.))')};
  const m=this.mat=mesh.material,ob=m.onBeforeCompile,key=m.customProgramCacheKey();
  m.onBeforeCompile=(s_,r)=>{ob.call(m,s_,r);Object.assign(s_.uniforms,U);V(s_);s_.fragmentShader=FH+s_.fragmentShader.replace('#include <lights_physical_fragment>',`{float ho,e=eaten(ho);if(e>0.)discard;float a=vBu.x+(texture(uN,vBp*.5).b-.5)*2.,br=smoothstep(-1.8,.4,a),ch=smoothstep(.1,2.4,a);diffuseColor.rgb*=mix(vec3(1.),vec3(.50,.36,.24),br);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.012,.011,.010),ch*.97);float gl=.5+.5*sin(uBt2*5.+vBu.z*50.+vBp.y*2.);
   totalEmissiveRadiance+=(vec3(2.6,.62,.05)*ho*ho*1.5+vec3(2.2,.42,.03)*smoothstep(-.3,.4,a)*(1.-smoothstep(.5,1.9,a))*.5*texture(uN,vBp*1.3).r)*step(-1.,a)*(vBu.w>2.9?.35:1.);if(vBu.w>1.&&vBu.w<2.)totalEmissiveRadiance+=vec3(2.,.35,.03)*(2.-vBu.w)*.5*gl;roughnessFactor=mix(roughnessFactor,.95,ch);normal=gl_FrontFacing?normal:normal;}
#include <lights_physical_fragment>`).replace('roughnessFactor=mix(roughnessFactor,.95,ch);normal=gl_FrontFacing?normal:normal;','')};
  m.customProgramCacheKey=()=>key+'boards';m.needsUpdate=true;
  const d=new THREE.MeshDepthMaterial({side:THREE.DoubleSide});d.onBeforeCompile=s_=>{Object.assign(s_.uniforms,U);s_.vertexShader='#define OBJN\n'+s_.vertexShader;s_.vertexShader=VH+s_.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvec3 bp_=position*uSc+uOf,bn_=vec3(0.,1.,0.);board(bp_,bn_);transformed=(bp_-uOf)/uSc;');s_.fragmentShader=FH+s_.fragmentShader.replace('#include <map_fragment>','{float ho;if(eaten(ho)>0.)discard;}')};d.customProgramCacheKey=()=>'boardsD';this.dep=d;
  this.mesh=mesh;
  // the burning boards feed the fire
  const F=bn.b.fire,K=Math.min(3400,list.length),Q=new Float32Array(K*4),W=new Float32Array(K*4);for(let i=list.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[list[i],list[j]]=[list[j],list[i]]}for(let i=0;i<K;i++){const c=list[i];Q.set([c.x,c.y,c.z,c.r],i*4);W.set([c.u,c.v,c.w,Math.min(2,c.d)],i*4)}
  this.f=feed(F,{bq:new THREE.InstancedBufferAttribute(Q,4),bw:new THREE.InstancedBufferAttribute(W,4)},{uN:U.uN,uT:bn.b.U.uT,uTime:bn.b.U.uTime,uKs:{value:par('ks',2.5)},uSmk:{value:par('smk',2)}},`precision highp sampler3D;uniform sampler3D uN;in vec4 bq,bw;uniform float uT,uTime,uKs,uSmk;${SKIN}vec3 spot(out vec4 g){float a=uT-skinT(bq.xyz)-pat(bq.xyz),e=smoothstep(-.3,1.6,a)*(1.-smoothstep(5.5,10.+5.*bq.w,a))*(.35+.5*bw.w);e*=.35+1.3*fract(bq.w*7.3+sin(uTime*(.6+bq.w)+bq.w*50.)*.35);e*=1.+.35*sin(uTime*1.8+bq.x*.5+bq.y*.3+sin(bq.z*.7+uTime*.5)*1.5);float pre=smoothstep(-5.,-1.,a)*(1.-smoothstep(0.,2.,a));
    g=vec4(e*3.2,e*.6,(e*.9+pre*.25)*uSmk,0.)*uKs*.27/(h*h*h*12.);return bq.xyz+bw.xyz*(.25+.6*bq.w);}`)}
}
// whirls of dust that the fire sets off: a slender foot, wider above, pale against the smoke. [from, until, x, z, speed x, speed z, height, width]
export class Whirls{
 constructor(L,b){this.L=L;const n=L.length,g=new THREE.InstancedBufferGeometry(),bx=new THREE.BoxGeometry(1,1,1).translate(0,.5,0);g.index=bx.index;g.setAttribute('position',bx.attributes.position);const a=new Float32Array(n*4),c=new Float32Array(n*4);L.forEach((l,i)=>{a.set([l[2],l[3],l[4],l[5]],i*4);c.set([l[0],l[1],l[6],l[7]],i*4)});g.setAttribute('a',new THREE.InstancedBufferAttribute(a,4));g.setAttribute('c',new THREE.InstancedBufferAttribute(c,4));g.instanceCount=n;
  this.U={uT:{value:0},uW:{value:new THREE.Vector2()},tD:{value:null},uRes:{value:new THREE.Vector2()},uPx:{value:.001},uN:b.U.uN,uSunC:b.U.uSunC,uSkyC:b.U.uSkyC,uSunD:b.U.uSunD,fL:b.U.fL,fC:b.U.fC,uEy:{value:new V3()},uDu:{value:new V3(.62,.50,.37)}};
  this.m=new THREE.ShaderMaterial({side:THREE.BackSide,transparent:true,depthTest:false,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,toneMapped:false,uniforms:this.U,vertexShader:`attribute vec4 a,c;uniform float uT;varying vec3 vP;varying vec4 vC;varying vec3 vO;void main(){float s=uT-c.x,L=c.y-c.x;if(s<0.||s>L){gl_Position=vec4(9.,9.,9.,1.);vP=vO=vec3(0.);vC=vec4(0.);return;}vO=vec3(a.x+a.z*s+1.2*sin(s*.5+a.x),0.,a.y+a.w*s+1.2*cos(s*.43+a.y));vec3 sz=vec3(c.w*5.,c.z,c.w*5.);vP=position*sz;vC=vec4(s,s/L,c.z,c.w);gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(vP+vO,1.);}`,
   fragmentShader:`precision highp sampler3D;uniform sampler3D uN;uniform sampler2D tD;uniform vec2 uRes;uniform vec3 uSunC,uSkyC,uSunD,uEy,uDu,fC[6];uniform vec4 fL[6];uniform mat4 projectionMatrix;varying vec3 vP,vO;varying vec4 vC;
   vec3 fire_(vec3 p){vec3 c=vec3(0.);for(int i=0;i<6;i++){vec3 d=fL[i].xyz-p;c+=fC[i]*fL[i].w/(dot(d,d)+25.);}return c*1.1;}
   void main(){vec3 ro=uEy-vO,rd=normalize(vP-ro),H=vec3(vC.w*2.5,vC.z,vC.w*2.5),a=(vec3(-H.x,0.,-H.z)-ro)/rd,b=(H-ro)/rd,lo=min(a,b),hi=max(a,b);float t0=max(0.,max(lo.x,max(lo.y,lo.z))),t1=min(hi.x,min(hi.y,hi.z));float z=texture2D(tD,gl_FragCoord.xy/uRes).r*2.-1.,ez=projectionMatrix[3][2]/(z+projectionMatrix[2][2]);/* how far the scene is */float fz=abs((viewMatrix*vec4(rd,0.)).z);t1=min(t1,ez/max(fz,.01));if(t1<=t0)discard;
    float A=1.,ds=(t1-t0)/44.,j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));vec3 c=vec3(0.);float life=smoothstep(0.,.14,vC.y)*(1.-smoothstep(.72,1.,vC.y));
    for(int i=0;i<44;i++){vec3 p=ro+rd*(t0+(float(i)+j)*ds);float y=p.y/vC.z,w=vC.w*(.13+.20*y+.16*y*y);vec2 ce=vec2(sin(y*3.1+vC.x*.55)-sin(vC.x*.55),cos(y*2.6+vC.x*.47)-cos(vC.x*.47))*vC.w*.55*smoothstep(0.,.5,y);p.xz-=ce;float r=length(p.xz),an=vC.x*4.2/sqrt(vC.w)+1.7*log(r+.25)+p.y*.16;/* turns as a whole, in arms: nothing winds up */vec2 q=mat2(cos(an),-sin(an),sin(an),cos(an))*p.xz;float n=texture(uN,vec3(q.x*.15,p.y*.085-vC.x*.16,q.y*.15)).r*.55+texture(uN,vec3(q.x*.37,p.y*.24-vC.x*.42,q.y*.37)).g*.30+texture(uN,vec3(q.x*.9,p.y*.6-vC.x*.9,q.y*.9)).b*.15;
     float rr=r/w,d=(exp(-rr*rr*1.3)*.55+exp(-pow((rr-.85)*2.6,2.))*.8)*(.04+.96*smoothstep(.36,.66,n))*(1.-smoothstep(.35,1.,y))*life;d+=exp(-p.y*1.1)*exp(-pow(r/(vC.w*1.3),2.))*smoothstep(.3,.7,n)*.8*life;d*=1.15/max(.6,vC.w*.35);float al=1.-exp(-d*ds);vec3 nn_=vec3(p.x,0.,p.z)/(r+.01);c+=A*al*uDu*(uSunC*(.45+.35*dot(nn_,uSunD))+uSkyC*.9+fire_(p+vec3(ce.x,0.,ce.y)+vO));A*=1.-al;if(A<.02)break;}
    gl_FragColor=vec4(c,1.-A);}`});
  this.mesh=new THREE.Mesh(g,this.m);this.mesh.frustumCulled=false}
}
const ss=(a,b,t)=>{const k=Math.min(1,Math.max(0,(t-a)/(b-a)));return k*k*(3-2*k)};
export const EMBRACE={file:['burn/embrace.json','burn/embrace.bin'],size:[32,42,25],min:[-15.5,0,-12.5],cell:.33,rear:-99,up:9,day:1,hour:6.95,wind:[3.4,-.7],noCore:.35,fall:101,
 plume:{h:1.6,min:[-27,0,-34],size:[108,118,62]},
 anc:(x,y,z)=>y>12.5?(x<.25?5:4):y>5?(x<.25?3:2):x<.25?1:0,make:()=>({shells:[],balls:[]}),
 look:t=>.5-.2*ss(30,55,t),
 // what the crew put inside: first in the crowns, behind the eyes, then in the chests, and the heap on the ground at the end
 stores:[[-3.7,20.6,0,1.5,5.5,24,1.5,.9],[4.1,16.5,0,1.3,7,25,1.3,.9],[-.9,17.5,1.7,.45,8,26,.5,.4],[-.9,17.5,-1.7,.45,8,26,.5,.4],[1.6,14,1.4,.4,10,27,.45,.4],[1.6,14,-1.4,.4,10,27,.45,.4],
  [-3.9,13.5,0,1.7,20,60,1.4,.5],[4.3,10.5,0,1.4,20,58,1.2,.5],[-4,7.5,0,2.5,28,72,4,.5],[4.5,5,0,2.2,28,70,3.6,.5],[-1,1,0,2.6,34,118,3.4,.4],[-5,.8,0,4.5,38,128,4.6,.35],[5,.8,0,4.2,38,128,4.2,.35]],
 whirls:[[31,58,13,-6,1.5,-.5,30,3.0],[36,64,11,7,1.7,.7,34,2.4],[43,66,17,1,1.4,.2,23,1.8],[52,84,12,-3,1.5,-.9,32,2.7],[60,90,-13,9,1.0,.6,24,2.0]],
 storm:t=>.8*ss(108,124,t)*(1-ss(127,160,t)),cheer:[[8.5,3,1],[16,3,.8],[30,4,1.1],[45,4,.9],[72,2,1],[83,2.5,1.4],[94,2.5,1.5],[102,3,1.7]],ring:{r0:46,dr:24,solid:43,hide:72},folk:620};
