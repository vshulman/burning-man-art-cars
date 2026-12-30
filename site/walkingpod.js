// Walking Pod: twelve legs of Theo Jansen's design, worked out joint by joint every frame, so that a foot on the ground stays where it stands.
import * as THREE from 'three';
export const WPD=/^wpd/,WPD_GLOW={
 // dull gold sheet with pale runs where the rain and dust came down, darker where the inside shows through
 wpdwin:`float n1=texture2D(uNz,vEP.zy*.16+vEP.xx*.11).r,n3=texture2D(uNz,vEP.yz*.55+vEP.x*.3).r,wb=texture2D(uNz,vec2(vEU.x*.4,vEU.y*.5)).r*.10,n2=texture2D(uNz,vec2(vEU.x*1.3+wb,vEU.y*.16)).r*.55+texture2D(uNz,vec2(vEU.x*4.1+wb,vEU.y*.30+.4)).r*.45;float run=smoothstep(.54,.70,n2)*smoothstep(.42,.66,n1*.5+n3*.5);
  diffuseColor.rgb*=mix(vec3(.30,.29,.30),vec3(1.12,1.08,1.),smoothstep(.36,.62,n1*.6+n3*.4));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.50,.47,.39),run*.7);e=vec3(0.);`,
 wpdleg:`float n1=texture2D(uNz,vEU*.55).r,n2=texture2D(uNz,vEU*vec2(2.6,.8)+.3).r;float w=smoothstep(.55,.70,n1*.55+n2*.45);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.44,.40,.35),w*.55);e=vec3(0.);`,
 wpdlens:`float r=length(vEP.yz-vec2(2.12,0.));e=vec3(1.,.93,.74)*emissiveK*(.5+2.*exp(-r*r*900.));`};
export const WPD_EMIT={wpdlens:1},WPD_DUST={wpdskin:.30,wpdleg:.55,wpdwin:.38,wpdtrim:.35,wpdblack:.55,wpdlens:.12};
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
const w=new THREE.Vector3(),pr=new THREE.Vector3();
// call once a frame for the pod's rig, after the cars have moved. E: {tracks, kd, mud, cam, calm}
export function wpdTick(dt,r,E){const pod=r.pod||init(r),R=r.root,h=R.rotation.y,x=R.position.x,z=R.position.z,l=pod.last;pod.last=[x,z,h];if(!R.visible)return;let mv=false;
 if(l){let dh=h-l[2];dh=Math.atan2(Math.sin(dh),Math.cos(dh));const c=Math.cos(h),s=-Math.sin(h),f=(x-l[0])*c+(z-l[1])*s;if(Math.abs(f)<3&&Math.abs(dh)<1){[f-dh*.975,f+dh*.975].forEach((d,i)=>{if(Math.abs(d)<1e-5)return;mv=true;const k=Math.max(1,Math.ceil(Math.abs(d)/.05));pod.a[i]+=Math.max(-.9,Math.min(.9,d/gain(pod,i)))});if(mv)solve(pod)}}
 // the body rides on whatever feet are down
 pod.y+=(-pod.min-pod.y)*Math.min(1,dt*30);r.body.position.y=r.body.position.y*.3+pod.y;r.body.rotation.x*=.35;r.body.rotation.z*=.35;r.body.updateMatrixWorld(true);
 if(R.position.distanceTo(E.cam.position)>95)return;
 pod.feet.forEach((f,i)=>{const d=f[1]-pod.min<.022;if(d&&!pod.down[i]&&mv){w.set(f[0],0,f[2]).applyMatrix4(R.matrixWorld);const c=Math.cos(h),s=-Math.sin(h);
   // a boot-sized print: the foot is a flat box 18 cm wide
   E.tracks.seg('pod',{x:w.x-c*.07,z:w.z-s*.07},{x:w.x+c*.07,z:w.z+s*.07},.095,1);delete E.tracks.e.pod;if(!E.calm)E.kd.hit(w.x,w.z,c*.4,s*.4,.035*E.mud.dry,.35)}pod.down[i]=d})}
// the prints it left walking to its place in the line
export function wpdTrail(tracks,q){const c=Math.cos(q.h),s=-Math.sin(q.h);for(let k=0;k<46;k++)for(let i=0;i<12;i++){const l=LEG[i],a=(k+((l.ph/6.283)%1))*.78+l.sx*.35,x=q.x-c*a-s*l.y*-1,z=q.z-s*a+c*l.y*-1;tracks.seg('pod',{x:x-c*.07,z:z-s*.07},{x:x+c*.07,z:z+s*.07},.095,.85);delete tracks.e.pod}}
