// Walking Pod: twelve legs of Theo Jansen's design, worked out joint by joint every frame, so that a foot on the ground stays where it stands.
import * as THREE from 'three';
export const WPD=/^wpd/,WPD_GLOW={ // sheets, frames and legs are painted in tex/cars/wpda_*
 wpdlens:`float r=length(vEP.yz-vec2(1.797,0.));e=vec3(1.,.93,.74)*emissiveK*(.5+2.*exp(-r*r*900.));`};
export const WPD_EMIT={wpdlens:1},WPD_DUST={wpdskin:.16,wpdleg:.30,wpdwin:.10,wpdlens:.12};
export function wpdMat(m,nm){m.side=THREE.DoubleSide;if(nm=='wpdlens'){m.emissive.set(1,1,1);m.vertexColors=false}}
// ---- the leg. Lengths are Jansen's; SC metres to a unit. Same numbers as jan.py, which drew the model
const SC=.0122,HIP=.36,ZA=91.83*SC,LY=[.585,.975,1.365],BP=[-38,-7.8],o_=[0,0];
function ci(p,r,q,s,g){const dx=q[0]-p[0],dy=q[1]-p[1],d=Math.hypot(dx,dy),a=(r*r-s*s+d*d)/(2*d),h=Math.sqrt(Math.max(0,r*r-a*a));return[p[0]+(a*dx-g*h*dy)/d,p[1]+(a*dy+g*h*dx)/d]}
function leg(t){const P=[15*Math.cos(t),15*Math.sin(t)],C=ci(P,50,BP,41.5,-1),D=ci(P,61.9,BP,39.3,1),E=ci(BP,40.1,C,55.8,1),F=ci(E,39.4,D,36.7,-1),H=ci(F,65.7,D,49,-1);return{O:o_,P,B:BP,C,D,E,F,H}}
// each part: the joint it hangs on, and the joint that gives its direction
const PARTS={U:['B','C'],L:['D','F'],J:['P','C'],K:['P','D'],F:['E','F'],D:['B','D'],Q:['O','P']};
const LEG=[...Array(12)].map((_,i)=>{const front=(i/3|0)%2==0,side=i<6?1:-1,g=i%3;return{sx:front?1:-1,side,y:side*LY[g],ph:2*Math.PI*g/3+(side<0?Math.PI/3:0)+(front?0:Math.PI/6)}});
const at=(l,p)=>[l.sx*(HIP-p[0]*SC),ZA+p[1]*SC];
const pose=(l,L,k)=>{const[a,b]=PARTS[k],p=at(l,L[a]),q=at(l,L[b]);return[p[0],p[1],Math.atan2(q[1]-p[1],q[0]-p[0])]};
function init(r){const T={},inv=new THREE.Matrix4().copy(r.body.matrixWorld).invert(),m4=new THREE.Matrix4(),n3=new THREE.Matrix3(),v=new THREE.Vector3(),kill=[];
 r.body.traverse(o=>{if(!o.isMesh)return;let q=o,x;while(q&&!(x=/^leg(\d+)_([ULJKFDQ])/.exec(q.name||'')))q=q.parent;if(!x)return;(T[o.material.uuid]||(T[o.material.uuid]={m:o.material,L:[]})).L.push([o,+x[1],x[2]]);kill.push(o)});
 const pod={M:[],a:[0,0],down:Array(12).fill(true),y:0,last:null};
 for(const t of Object.values(T)){let nv=0,ni=0;for(const[o]of t.L){nv+=o.geometry.attributes.position.count;ni+=o.geometry.index.count}
  const P=new Float32Array(nv*3),N=new Float32Array(nv*3),U=new Float32Array(nv*2),K=new Float32Array(nv*3).fill(1),I=new Uint32Array(ni),R=[];let a=0,b=0;
  for(const[o,i,k]of t.L){const g=o.geometry,A=g.attributes,n=A.position.count,p0=pose(LEG[i],leg(LEG[i].ph),k);m4.multiplyMatrices(inv,o.matrixWorld);n3.getNormalMatrix(m4);
   for(let j=0;j<n;j++){v.fromBufferAttribute(A.position,j).applyMatrix4(m4);const c=Math.cos(-p0[2]),s=Math.sin(-p0[2]),x=v.x-p0[0],y=v.y-p0[1];P.set([x*c-y*s,x*s+y*c,v.z],(a+j)*3);v.fromBufferAttribute(A.normal,j).applyMatrix3(n3).normalize();N.set([v.x*c-v.y*s,v.x*s+v.y*c,v.z],(a+j)*3);
    if(A.uv)U.set([A.uv.getX(j),A.uv.getY(j)],(a+j)*2);if(A.color)K.set([A.color.getX(j),A.color.getY(j),A.color.getZ(j)],(a+j)*3)}
   for(let j=0;j<g.index.count;j++)I[b+j]=g.index.getX(j)+a;R.push([a,a+n,i,k]);a+=n;b+=g.index.count}
  const g=new THREE.BufferGeometry(),pa=new THREE.BufferAttribute(new Float32Array(nv*3),3).setUsage(THREE.DynamicDrawUsage),na=new THREE.BufferAttribute(new Float32Array(nv*3),3).setUsage(THREE.DynamicDrawUsage);
  g.setAttribute('position',pa);g.setAttribute('normal',na);g.setAttribute('uv',new THREE.BufferAttribute(U,2));if(t.m.vertexColors)g.setAttribute('color',new THREE.BufferAttribute(K,3));g.setIndex(new THREE.BufferAttribute(I,1));g.boundingSphere=new THREE.Sphere(new THREE.Vector3(0,.9,0),2.6);g.boundingBox=new THREE.Box3(new THREE.Vector3(-2.2,-.2,-1.7),new THREE.Vector3(2.2,2,1.7));
  const o=new THREE.Mesh(g,t.m);o.name='legs_'+t.m.name;o.layers.mask=t.L[0][0].layers.mask;o.castShadow=o.receiveShadow=true;r.body.add(o);pod.M.push({P,N,R,pa,na})}
 for(const o of kill){o.removeFromParent();o.geometry.dispose()}r.low=[];r.rest=[9,9,9,9];r.pod=pod;solve(pod);return pod}
// puts every part where it belongs for the two crank angles, and finds the feet
function solve(pod){const L=LEG.map(l=>leg(l.ph+l.sx*pod.a[l.side>0?0:1])),S=LEG.map((l,i)=>{const o={};for(const k in PARTS)o[k]=pose(l,L[i],k);return o});
 for(const m of pod.M){const p=m.pa.array,n=m.na.array,P=m.P,N=m.N;for(const[a,b,i,k]of m.R){const[x,y,w]=S[i][k],c=Math.cos(w),s=Math.sin(w);for(let j=a*3;j<b*3;j+=3){p[j]=x+P[j]*c-P[j+1]*s;p[j+1]=y+P[j]*s+P[j+1]*c;p[j+2]=P[j+2];n[j]=N[j]*c-N[j+1]*s;n[j+1]=N[j]*s+N[j+1]*c;n[j+2]=N[j+2]}}m.pa.needsUpdate=m.na.needsUpdate=true}
 pod.feet=LEG.map((l,i)=>{const h=at(l,L[i].H);return[h[0],h[1],-l.y]});pod.min=Math.min(...pod.feet.map(f=>f[1]));return pod}
// how far a side moves for a small turn of its crank: the average of the feet that stand
function gain(pod,s){const e=.01,a=pod.a[s];let n=0,d=0;LEG.forEach((l,i)=>{if((l.side>0?0:1)!=s)return;const f=pod.feet[i],w=Math.max(0,1-(f[1]-pod.min)/.035);if(!w)return;const g=at(l,leg(l.ph+l.sx*(a+e)).H);n+=w;d+=w*(f[0]-g[0])/e});return n?Math.max(.12,d/n):.4}
// ---- footprints. Each foot is a steel edge 18 cm wide and 4.5 cm long; the page's track map has 6 cm to a dot, too coarse for it.
// So the ground around the pod gets a fine map of its own. Prints that fall out of it go on as marks in the track map.
const FS=30,FN=640;
class Feet{
 constructor(T){const n=T.n>2048?2048:1024;this.T=T;this.n=n;this.L=[];this.add_=[];this.c=null;this.old=0;
  this.rt=new THREE.WebGLRenderTarget(n,n,{format:THREE.RedFormat,type:THREE.UnsignedByteType,depthBuffer:false,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,magFilter:THREE.LinearFilter,anisotropy:4});
  const g=this.g=new THREE.InstancedBufferGeometry(),at=()=>new THREE.InstancedBufferAttribute(new Float32Array(FN*4),4).setUsage(THREE.DynamicDrawUsage);g.setAttribute('position',new THREE.BufferAttribute(new Float32Array([-1,-1,0,1,-1,0,1,1,0,-1,1,0]),3));g.setIndex([0,1,2,0,2,3]);g.setAttribute('a',this.a=at());g.setAttribute('b',this.b=at());
  this.u={uC:{value:new THREE.Vector3(0,0,1/FS)}};
  const m=new THREE.ShaderMaterial({uniforms:this.u,transparent:true,depthTest:false,depthWrite:false,toneMapped:false,side:THREE.DoubleSide,vertexShader:`attribute vec4 a,b;uniform vec3 uC;varying vec2 q;varying vec3 k;void main(){q=position.xy*vec2(.21,.24);k=b.xyz;gl_Position=vec4((a.xy+a.zw*q.x+vec2(-a.w,a.z)*q.y-uC.xy)*uC.z*2.,0.,1.);}`,
   // q: metres from the middle of the foot, along the walk and across it. k: how deep, which one, how wet the ground was
   fragmentShader:`varying vec2 q;varying vec3 k;float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7))+k.y*57.)*43758.5453);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1.,0.)),f.x),mix(hs(i+vec2(0.,1.)),hs(i+1.),f.x),f.y);}
    float bx(vec2 p,vec2 b){vec2 d=abs(p)-b;return length(max(d,0.))+min(max(d.x,d.y),0.);}
    void main(){float n1=vn(q*34.),n2=vn(q*80.),w=k.z;vec2 p=q+(vec2(vn(q*26.+9.),vn(q*26.+31.))-.5)*mix(.020,.012,w);
     float d=bx(p,vec2(.026+.010*w,.086))-.012,fl=smoothstep(.014,-.012,d),bk=smoothstep(.03,-.07,q.x);
     float rim=smoothstep(.000,.028,d)*smoothstep(.088+.018*w,.030,d)*(.45+.85*n1)*(.65+.75*bk);
     // leaving, the edge drags a shallow scrape forward
     float sc=smoothstep(.088,.060,abs(p.y))*smoothstep(.02,.05,q.x)*smoothstep(.17,.06,q.x+.05*n1)*(1.-.5*w);
     float h=.502+k.x*(rim*mix(.32,.50,w)*(1.-sc*.7)-sc*.10*(1.-fl)-fl*mix(.36+.05*(n2-.5),.34+.26*(vn(q*19.+5.)-.5)+1.6*q.x+.06*(n2-.5),w));
     gl_FragColor=vec4(h,0.,0.,smoothstep(.112,.060,d));}`});
  const o=new THREE.Mesh(g,m);o.frustumCulled=false;this.s=new THREE.Scene();this.s.add(o);this.k=new THREE.Camera()}
 print(x,z,c,s,d,wet){const e=[x,z,c,s,d*(.88+Math.random()*.2),Math.random(),wet];this.L.push(e);this.add_.push(e)}
 mark(e){const[x,z,c,s,d]=e;if(d<.08)return;this.T.seg('pod',{x:x-c*.07,z:z-s*.07},{x:x+c*.07,z:z+s*.07},.095,d);delete this.T.e.pod}
 // (x,z) the pod, (c,s) the way it faces
 tick(dt,x,z,c,s,gu){const L=this.L,tau=this.T.tau;if(tau>0&&L.length){const f=Math.exp(-dt/tau);for(const e of L)e[4]*=f;this.old+=dt}
  const C=this.c,cx=x-c*5,cz=z-s*5;let all=!C||Math.hypot(cx-C[0],cz-C[1])>2.5||this.old>1.2||L.length>FN;
  if(!all&&!this.add_.length)return;
  if(all){const q=FS/this.n;this.c=[Math.round(cx/q)*q,Math.round(cz/q)*q];this.old=0;const[X,Z]=this.c;let over=L.length-FN+40;this.L=L.filter((e,i)=>{if(L.length>FN&&i<over||Math.max(Math.abs(e[0]-X),Math.abs(e[1]-Z))>FS*.455){this.mark(e);return false}return e[4]>.03})}
  const D=all?this.L:this.add_,A=this.a.array,B=this.b.array;this.add_=[];D.forEach((e,i)=>{A.set(e.slice(0,4),i*4);B.set([e[4],e[5],e[6],0],i*4)});this.a.needsUpdate=this.b.needsUpdate=true;this.g.instanceCount=D.length;
  this.u.uC.value.set(this.c[0],this.c[1],1/FS);const R=this.T.R,o=R.getRenderTarget(),ac=R.autoClear,sa=R.shadowMap.autoUpdate;R.autoClear=false;R.shadowMap.autoUpdate=false;R.setRenderTarget(this.rt);
  if(all){const cc=R.getClearColor(new THREE.Color()),ca=R.getClearAlpha();R.setClearColor(new THREE.Color().setRGB(.50196,0,0,THREE.LinearSRGBColorSpace),1);R.clear();R.setClearColor(cc,ca)}
  if(D.length)R.render(this.s,this.k);R.setRenderTarget(o);R.autoClear=ac;R.shadowMap.autoUpdate=sa;
  gu.uFoot.value=this.rt.texture;gu.uFe.value=1/this.n;gu.uFt.value.set(this.c[0],this.c[1],1/FS,this.L.length?1:0)}
}
const feet=T=>T.feet||(T.feet=new Feet(T));
const w=new THREE.Vector3(),pr=new THREE.Vector3();
// call once a frame for the pod's rig, after the cars have moved. E: {tracks, kd, mud, cam, calm}
export function wpdTick(dt,r,E){const pod=r.pod||init(r),R=r.root,h=R.rotation.y,x=R.position.x,z=R.position.z,l=pod.last,F=feet(E.tracks);pod.last=[x,z,h];F.tick(dt,x,z,Math.cos(h),-Math.sin(h),E.gu);if(!R.visible)return;let mv=false;
 if(l){let dh=h-l[2];dh=Math.atan2(Math.sin(dh),Math.cos(dh));const c=Math.cos(h),s=-Math.sin(h),f=(x-l[0])*c+(z-l[1])*s;if(Math.abs(f)<3&&Math.abs(dh)<1){[f-dh*.975,f+dh*.975].forEach((d,i)=>{if(Math.abs(d)<1e-5)return;mv=true;const k=Math.max(1,Math.ceil(Math.abs(d)/.05));pod.a[i]+=Math.max(-.9,Math.min(.9,d/gain(pod,i)))});if(mv)solve(pod)}}
 // the body rides on whatever feet are down
 pod.y+=(-pod.min-pod.y)*Math.min(1,dt*30);r.body.position.y=r.body.position.y*.3+pod.y;r.body.rotation.x*=.35;r.body.rotation.z*=.35;r.body.updateMatrixWorld(true);
 if(R.position.distanceTo(E.cam.position)>95)return;
 const c=Math.cos(h),s=-Math.sin(h),wet=E.mud.wet;
 // it weighs tonnes: wherever it stands, the feet on the ground have sunk in
 if(!pod.sunk){pod.sunk=true;pod.down.fill(false)}
 pod.feet.forEach((f,i)=>{const d=f[1]-pod.min<.022;if(d&&!pod.down[i]){w.set(f[0]+LEG[i].sx*-.004,0,f[2]).applyMatrix4(R.matrixWorld);
   F.print(w.x,w.z,c,s,1,wet);if(mv){if(!E.calm)E.kd.hit(w.x,w.z,c*.4,s*.4,.035*E.mud.dry,.35);if(wet>.3)E.mud.fling(w,c*.6,s*.6,1.8,.22,.7)}}pod.down[i]=d})}
// the prints it left walking to its place in the line
export function wpdTrail(tracks,q){const c=Math.cos(q.h),s=-Math.sin(q.h),F=feet(tracks);for(let k=22;k>=0;k--)for(let i=0;i<12;i++){const l=LEG[i],a=(k+((l.ph/6.283)%1))*1.6+.3+l.sx*.35;F.print(q.x-c*a+s*l.y,q.z-s*a-c*l.y,c,s,.9,0)}}
