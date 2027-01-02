// Ties people and bikes to the ground and to the light around them.
// 1  soft shade where they touch the ground, and a soft shadow leading away from whatever glows brightest near them
// 2  the light map of the playa (glow.js) also falls on everything that stands in it: from the side it comes from, and back up from the ground
import * as THREE from 'three';
import {shared} from './sky.js';
const MAX=2048,SM=(x,a,b)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
export const kinU={tGl:{value:null},uGlC:{value:new THREE.Vector4(0,0,1/150,0)},uGlK:{value:1},uNkP:{value:new THREE.Vector3(0,-9,0)},uNkC:{value:new THREE.Vector3()}};
// into a shader that has fog: vGl is the light arriving there, vGd points to where most of it comes from
export function lightUp(s,key=''){const G=/^(folk|life)/.test(key)?[4.6,5]:[2.6,4];if(!s.vertexShader.includes('#include <fog_vertex>')||!s.fragmentShader.includes('#include <lights_fragment_end>'))return;Object.assign(s.uniforms,kinU);
 s.vertexShader=s.vertexShader.replace('void main() {',`uniform sampler2D tGl;uniform vec4 uGlC;uniform vec3 uNkP,uNkC;varying vec4 vGl;varying vec2 vGd;varying vec3 vGu;
vec3 glAt(vec2 p){vec2 q=(p-uGlC.xy)*uGlC.z;return textureLod(tGl,q+.5,0.).rgb*(1.-smoothstep(.36,.5,max(abs(q.x),abs(q.y))));}
void main() {`).replace('#include <fog_vertex>',`#include <fog_vertex>
{vec3 w=vFogDir+cameraPosition;vGl=vec4(0.,0.,0.,w.y);vGd=vec2(0.);vGu=vec3(0.);if(uGlC.w>.0){vec3 c=glAt(w.xz),k=vec3(.4,.4,.2);float e=2.2;vec2 g=vec2(dot(glAt(w.xz+vec2(e,0.))-glAt(w.xz-vec2(e,0.)),k),dot(glAt(w.xz+vec2(0.,e))-glAt(w.xz-vec2(0.,e)),k));vGl.rgb=c;g/=dot(c,k)*1.2+.004;vGd=g/max(1.,length(g));vGu=c*${G[0].toFixed(1)};if(uNkP.y>0.){vec2 q=w.xz-uNkP.xz;float d2=dot(q,q)+uNkP.y*uNkP.y;vGu+=uNkC*uNkP.y*pow(d2,-1.35)*(1.-smoothstep(120.,256.,d2));}}}`);
 s.fragmentShader=s.fragmentShader.replace('void main() {','varying vec4 vGl;varying vec2 vGd;varying vec3 vGu;uniform vec4 uGlC;\nvoid main() {').replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
if(uGlC.w>.0){vec3 wn=normalize((vec4(normal,0.)*viewMatrix).xyz);float y=max(vGl.w,0.),up=.5-.5*wn.y,sd=max(0.,dot(wn,vec3(vGd.x,.28,vGd.y))*.85+.15)*length(vGd);
 vec3 q=vGu*up*exp(-y*.24)+vGl.rgb*sd*${(1.7*G[1]).toFixed(1)}*exp(-y*.12);float m=max(q.r,max(q.g,q.b));
 // strong light is held back: people next to a fire already carry some light of their own
 reflectedLight.indirectDiffuse+=material.diffuseColor*uGlC.w*q/(1.+m*.55);}`)}
export class Kin{
 constructor(scene){const p=new THREE.PlaneGeometry(2,2).rotateX(-Math.PI/2),g=this.g=new THREE.InstancedBufferGeometry();g.index=p.index;g.setAttribute('position',p.attributes.position);this.at=['iA','iB','iC'].map(n=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(MAX*4),4).setUsage(THREE.DynamicDrawUsage);g.setAttribute(n,a);return a});g.instanceCount=0;this.n=0;
  // iA: x, z, and the unit direction the patch is laid out along. iB: half length, half width, length of the shadow (0: contact shade), strength. iC: kind, start width
  this.mesh=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3,toneMapped:false,blending:THREE.CustomBlending,blendSrc:THREE.ZeroFactor,blendDst:THREE.SrcColorFactor,blendEquation:THREE.AddEquation,uniforms:{uFog:shared.uFog},
   vertexShader:`attribute vec4 iA,iB,iC;varying vec2 v;varying vec3 vP;varying vec4 vB,vC;void main(){vB=iB;vC=iC;vec2 l=position.xz*iB.xy;l.x+=iB.z>0.?iB.z*.5:0.;v=l;vP=vec3(iA.x+l.x*iA.z-l.y*iA.w,.016,iA.y+l.x*iA.w+l.y*iA.z);gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`,
   fragmentShader:`varying vec2 v;varying vec3 vP;varying vec4 vB,vC;uniform vec4 uFog;float g2(vec2 p,vec2 s){p/=s;return exp(-dot(p,p));}
   void main(){float o;if(vB.z>0.){float t=clamp(v.x/vB.z,-.2,1.2),w=vC.y+max(t,0.)*vB.z*.20;float a=v.y/w;o=exp(-a*a)*smoothstep(-.12,.03,t)*(1.-smoothstep(.15,1.,t))*mix(1.,vC.y/w,.75);}
    else if(vC.x>.5)o=max(max(g2(v-vec2(.52,0.),vec2(.17,.075)),g2(v+vec2(.52,0.),vec2(.17,.075))),.42*g2(v,vec2(.72,.20)));
    else if(vC.x<-.5)o=g2(v-vec2(.05,0.),vec2(.17,.085));
    else o=.42*g2(v,vec2(.42,.36))+.16*g2(v,vec2(.85,.75));
    float f=exp(-length(vP-cameraPosition)*(uFog.x+uFog.y));gl_FragColor=vec4(mix(vec3(1.),vec3(.05,.055,.07),clamp(o*vB.w,0.,.93)*f*f),1.);}`}));
  this.mesh.frustumCulled=false;this.mesh.renderOrder=1;scene.add(this.mesh)}
 put(x,z,c,s,hl,hw,len,k,kind,w){if(this.n>=MAX||k<.02)return;const i=this.n++*4,[A,B,C]=this.at.map(a=>a.array);A[i]=x;A[i+1]=z;A[i+2]=c;A[i+3]=s;B[i]=hl;B[i+1]=hw;B[i+2]=len;B[i+3]=k;C[i]=kind;C[i+1]=w}
 // the lamp or lit side that gives a spot most of its light. L: glow.js uniforms, P/Q: lamps on posts
 src(x,z,L,P,Q,nl){let best=0,sum=.02,bx=0,bz=0,bh=2;const n=L.nS.value;for(let i=0;i<this.ns;i++){const a=L.sA.value[i],b=L.sB.value[i],c=L.sC.value[i],ex=b.x-a.x,ez=b.z-a.z,t=Math.min(1,Math.max(0,((x-a.x)*ex+(z-a.z)*ez)/Math.max(ex*ex+ez*ez,.01))),px=a.x+ex*t,pz=a.z+ez*t,d=Math.max(0,Math.hypot(x-px,z-pz)-b.w),h=a.y,e=(c.x*.4+c.y*.4+c.z*.2)*h/(d*d+h*h*.55+1);sum+=e;if(e>best&&d>.2){best=e;bx=px;bz=pz;bh=h*1.1}}
  for(let i=0;i<nl;i++){const p=P[i],c=Q[i],d2=(x-p.x)**2+(z-p.z)**2,r2=p.w*p.w;if(d2>=r2)continue;const w=1-d2*d2/(r2*r2),e=(c.x*.4+c.y*.4+c.z*.2)*w*w*p.y/((d2+p.y*p.y+1)*Math.sqrt(d2+p.y*p.y));sum+=e;if(e>best){best=e;bx=p.x;bz=p.z;bh=p.y}}
  for(const a of this.fires){const d=Math.hypot(x-a.x,z-a.z);if(d<.3||d>14)continue;const q=Math.max(0,1-d*d/42),w=.72*2.6*q*q/(1+d*d*.21);sum+=w;if(w>best){best=w;bx=a.x;bz=a.z;bh=1.7}}
  return best>.004?[bx,bz,bh,best/sum]:null}
 // e: life, cam, night (0-1), sun (how much light comes straight from the sun or moon), gl: glow.js, P, Q, nl, wet
 update(e){this.n=0;this.ns=e.gl.ns;const L=e.life;if(L&&!L.off){this.fires=e.night>.02?L.a.filter(a=>a.k=='spin'&&a.fade>.5):[];const k0=.62+.30*Math.max(e.night,1-e.sun),R=e.low?34:75;
   const d2=a=>(a.x-e.cam.x)**2+(a.z-e.cam.z)**2,one=(x,z,h,fd,bike,contact)=>{const d=Math.hypot(x-e.cam.x,z-e.cam.z);if(d>R)return;const f=fd*(1-SM(d,R*.7,R)),c=Math.cos(h),s=-Math.sin(h);if(contact)bike?this.put(x,z,c,s,1.35,.5,0,k0*f,1,0):this.put(x,z,c,s,1.5,1.4,0,k0*f,0,0);
    if(e.night>.02){const q=this.src(x,z,e.gl.u,e.P,e.Q,e.nl);if(!q)return;const dx=x-q[0],dz=z-q[1],l=Math.hypot(dx,dz)||1,H=bike?1.05:1.75,len=Math.min(4.2,Math.max(.9,H*l/Math.max(1.1,q[2]-H*.35)*.8)),side=bike?Math.abs((dx*c+dz*s)/l):0,w=bike?.62-.45*side:.21;this.put(x,z,dx/l,dz/l,len*.5+.35,w+len*.42,len,q[3]*e.night*f*(bike?.55:.85),0,w)}};
   // the dinosaur puppet: dark under the feet and the long body, and a shadow away from the light, like everyone else
   const D=L.dino;if(D&&D.mesh.visible){const d=Math.hypot(D.pos.x-e.cam.x,D.pos.z-e.cam.z);if(d<R*1.3){const f=1-SM(d,R*.9,R*1.3),c=Math.cos(D.h),s=-Math.sin(D.h);for(const t of D.foot){const a=Math.cos(t.h),b=-Math.sin(t.h),w=Math.max(0,1-t.y*6);for(const o of[0,.17*t.s])this.put(t.x-b*o+a*.05,t.z+a*o+b*.05,a,b,.45,.28,0,k0*1.15*f*w,-1,0)}
    for(const[o,w]of[[-2,.35],[-1.2,.6],[-.4,.9],[.35,1],[1.1,.6],[1.8,.4]])this.put(D.pos.x+c*o,D.pos.z+s*o,c,s,1.5,1.4,0,k0*1.5*w*f,0,0);
    if(e.night>.02)for(const[o,w,H]of[[-1.7,.20,1.5],[-.8,.30,1.8],[0,.36,1.95],[.8,.26,1.7],[1.7,.20,1.9]]){const x=D.pos.x+c*o,z=D.pos.z+s*o,q=this.src(x,z,e.gl.u,e.P,e.Q,e.nl);if(!q)continue;const dx=x-q[0],dz=z-q[1],l=Math.hypot(dx,dz)||1,len=Math.min(5.5,Math.max(1.8,H*l/Math.max(1.2,q[2]-H*.35)*.8));this.put(x,z,dx/l,dz/l,len*.5+.35,w+len*.42,len,Math.max(.6,q[3])*e.night*f*.95,0,w)}}}
   for(const a of L.a){if(a.fade<=.02||a.hid)continue;if(a.k!='ride'){const q=L.folk&&d2(a)<900?L.folk.feet(a):null;if(q){for(let i=0;i<2;i++)this.put(q[i*3],q[i*3+2],Math.cos(a.h),-Math.sin(a.h),.4,.25,0,k0*1.05*a.fade*Math.max(0,1-q[i*3+1]*7),-1,0);one((q[0]+q[3])/2,(q[2]+q[5])/2,a.h,a.fade,0,1)}else one(a.x,a.z,a.h,a.fade,0,1)}else one(a.x,a.z,a.h,a.fade,1,1)}
   for(const p of L.pk)if(!p.off&&p.wf>0&&!(p.lean>1))one(p.x,p.z,p.h,p.wf,1,0);for(const p of L.ex)if(!p.off&&p.r>=0&&p.wf>0){if(Math.abs(p.lean)<1)one(p.x,p.z,p.h,p.wf,1,1);else{const d=Math.hypot(p.x-e.cam.x,p.z-e.cam.z),c=Math.cos(p.h),s=-Math.sin(p.h);if(p.lean>2&&d<R*.6){const q=k0*p.wf*(1-SM(d,R*.4,R*.6));this.put(p.x-c*.07,p.z-s*.07,c,s,.24,.17,0,q*1.5,-1,0);for(const m of[-.25,.25])this.put(p.x+c*.38-s*m,p.z+s*.38+c*m,c,s,.18,.15,0,q*1.4,-1,0)}const o=p.lean>2?0:p.lean>0?.45:-.45;if(d<R)this.put(p.x-s*o,p.z+c*o,c,s,1.6,1.3,0,k0*.8*p.wf*(1-SM(d,R*.7,R)),0,0)}}}
  this.g.instanceCount=this.n;this.mesh.visible=this.n>0;for(const a of this.at){a.clearUpdateRanges();a.addUpdateRange(0,this.n*4);a.needsUpdate=true}}
}
