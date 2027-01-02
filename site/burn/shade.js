// What a big fire does with the shadows of the people round it. A fire is not a lamp but a wall of flames many metres wide and high: a shadow is dark and sharp only
// at the feet, a metre on its edges swim, and towards the head it dissolves, because the low flames throw it far and the tips of the fire hardly at all. And it never
// holds still. Worked out for every dot on the ground from six tongues of flame at different heights, instead of a shadow picture from one point
import * as THREE from 'three';
// where the feet and the hips of somebody are in this frame, seen from the spot they stand on: left x z, right x z, hips x z. q: 6 numbers
const J=[[12,.07],[19,.07],[0,0]];
export function stance(F,a,q,o=0){const H=F.H.people[a.pi].rest,c=Math.cos(a.h),s=Math.sin(a.h),z=a.s||1,N=60,at=(row,b,f,k)=>{const lv=row>=F.base,r=lv?row-F.base:row,M=lv?F.lm:F.mat,e=((lv?r*N:Math.floor(r/F.tw)*1020+(r%F.tw)*N)+b*3+k)*4;return M[e]*(H[b][0]+f)+M[e+1]*(f?0:H[b][1])+M[e+2]*H[b][2]+M[e+3]};
 for(let i=0;i<3;i++){const[b,f]=J[i],v=k=>{const u=at(a.r0,b,f,k);return(a.w>.01?u*(1-a.w)+at(a.r1,b,f,k)*a.w:u)*z},x=v(0),y=v(2);q[o+i*2]=x*c+y*s;q[o+i*2+1]=-x*s+y*c}}
export class Shade{
 constructor(max){const g=this.g=new THREE.InstancedBufferGeometry(),p=[],x=[],n=6;for(let i=0;i<=n;i++)p.push(i/n,0,-1,i/n,0,1);for(let i=0;i<n;i++){const a=i*2;x.push(a,a+1,a+3,a,a+3,a+2)}g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setIndex(x);
  this.at=[4,4,4,2].map((k,i)=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(max*k),k);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute('abef'[i],a);return a});g.instanceCount=0;this.max=max;this.n=0;
  this.U={uF:{value:new THREE.Vector3()},uT:{value:Array.from({length:6},()=>new THREE.Vector4())},uK:{value:0},uL:{value:14},uC:{value:.5}};
  /* a: spot, height, arms up. b: strength, facing. e: both feet. f: hips */
  this.m=new THREE.ShaderMaterial({uniforms:this.U,transparent:true,depthWrite:false,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,toneMapped:false,vertexShader:`attribute vec4 a,b,e;attribute vec2 f;uniform vec3 uF;uniform vec4 uT[6];uniform float uL,uK;varying vec2 q;varying float D;varying vec3 vb;varying float vz;varying vec4 vF;varying vec3 vH;
void main(){vec2 d=a.xy-uF.xz;D=max(4.,length(d));d/=D;vec2 n=vec2(-d.y,d.x);float L=uK>.004?uL:.6,s=-.6+position.x*(L+.6),w=.62+max(0.,s)/(D+s)*7.;q=vec2(s,position.z*w);vec2 p=a.xy+d*s+n*q.y;vb=vec3(a.z,a.w,b.x);vF=vec4(dot(e.xy,d),dot(e.xy,n),dot(e.zw,d),dot(e.zw,n));vec2 ac=vec2(sin(b.y),cos(b.y));vH=vec3(dot(f,n),.09*dot(ac,n),abs(dot(ac,n)));vec4 v=viewMatrix*vec4(p.x,.03,p.y,1.);vz=-v.z;gl_Position=projectionMatrix*v;}`,
   fragmentShader:`uniform vec4 uT[6];uniform float uK,uL,uC;varying vec2 q;varying float D;varying vec3 vb;varying float vz;varying vec4 vF;varying vec3 vH;
float er(float x){x*=1.1;return x/sqrt(1.+x*x);}float bar(float x,float w,float s){return .5*(er((x+w)/s)-er((x-w)/s));}
/* one leg: on the ground it is where the foot is, higher up where the hip is */float leg(vec2 f,float hip,float h,float sw,float g,float e,float H){float s=q.x-f.x,k=max(s,0.)/(D+max(s,0.)),z=h*k/H;return bar(q.y+sw*k-mix(f.y,hip,clamp(z/.48,0.,1.)),.062+.02*clamp(z/.48,0.,1.),g)*smoothstep(-.17,-.04,s)*(1.-smoothstep(.45-e,.50+e,z));}
float spot(vec2 f){vec2 d=(q-f)*vec2(1.,1.15);return exp(-dot(d,d)*26.);}
void main(){float s=max(q.x,.0),H=vb.x,o=0.;/* uT: height, sideways, width of a tongue, its share of the light */if(uK>.004){float bw=mix(.13,.215,vH.z);for(int i=0;i<6;i++){vec4 t=uT[i];float k=s/(D+s),z=t.x*k/H,x=q.y+t.y*k-vH.x,g=.025+t.z*k,c=0.;float e=.02+t.z*.5*k/H;/* how high up the body this ray passes: between the legs, the body, the head, arms in the air */
c+=leg(vF.xy,vH.x-vH.y,t.x,t.y,g,e,H)+leg(vF.zw,vH.x+vH.y,t.x,t.y,g,e,H);c+=bar(x,bw,g)*smoothstep(.45-e,.50+e,z)*(1.-smoothstep(.83-e,.86+e,z));c+=bar(x,.10,g)*smoothstep(.83-e,.86+e,z)*(1.-smoothstep(1.-e,1.01+e,z));
if(vb.y>.02)c+=vb.y*(bar(x-.27*vH.z,.05,g)+bar(x+.27*vH.z,.05,g))*smoothstep(.80-e,.84+e,z)*(1.-smoothstep(1.16-e,1.2+e,z));o+=t.w*min(1.,c);}
o*=1.-smoothstep(uL*.55,uL,q.x);}/* and close round the soles hardly any light gets in at all */float n=uC*min(1.,spot(vF.xy)+spot(vF.zw)),f=vb.z*(1.-(1.-uK*o)*(1.-n))*exp(-vz*.006);if(f<.004)discard;gl_FragColor=vec4(0.,0.,0.,min(.96,f));}`});
  this.mesh=new THREE.Mesh(g,this.m);this.mesh.frustumCulled=false;this.mesh.renderOrder=1;this.mesh.visible=false;this.mesh.castShadow=this.mesh.receiveShadow=false;this.mesh.userData.now=1;this.q=new Float32Array(6)}
 begin(){this.n=0}
 // F: the page's people, a: one of them, posed for this frame
 add(F,a,h,up,k){const i=this.n;if(i>=this.max)return;this.n++;const[A,B,E,G]=this.at,q=this.q;stance(F,a,q);A.setXYZW(i,a.x,a.z,h,up);B.setXYZW(i,k,a.h,0,0);E.setXYZW(i,q[0],q[1],q[2],q[3]);G.setXY(i,q[4],q[5])}
 // p: where the fire is as a whole. R: how wide it is, top: how high it stands, k: how much of the light on the ground comes from it
 end(p,R,top,k,t){this.mesh.visible=this.n>0;this.g.instanceCount=this.n;if(!this.mesh.visible)return;for(const a of this.at){a.clearUpdateRanges();a.addUpdateRange(0,this.n*a.itemSize);a.needsUpdate=true}this.U.uF.value.copy(p);this.U.uK.value=k;
  const w=(f,a)=>Math.sin(6.2832*f*t+a),T=this.U.uT.value;let W=0;for(let i=0;i<6;i++){const u=(i+.5)/6,l=Math.max(.12,(1.25-.75*u)*(1+.55*(.5*w(.9+.37*i,i*2.1)+.5*w(2.3+.61*i,i*4.7)+.45*w(5.1+.9*i,i))));T[i].set(top*(.16+.95*u)*(1+.12*w(.7+.3*i,i*3.3)),R*(.50*w(.23+.07*i,i*1.9)+.30*w(1.1+.23*i,i*5.1)),R*(.62-.30*u),l);W+=l}for(const q of T)q.w/=W}
 dispose(){this.g.dispose();this.m.dispose()}
}
