// The crowd at Paraluna: people who lie on their backs in the dust under the wheel and look up, a few who sit, and some who stand at the edge.
// They come after dark, keep still and breathe, and take their light from the wheel. Bodies are those of people.js.
import * as THREE from 'three';
import{PIECES}from'./art.js';
import{bite,model,prebuild}from'./load.js';
// the dark under each body: middle, half length, half width, strength
const SH=[[-.20,.86,.36,.8],[-.20,.88,.42,.8],[-.02,1.02,.36,.8],[-.0,1.06,.42,.8],[-.20,.86,.36,.8],[0,1.06,.48,.75],[-.20,.86,.42,.8],[.05,.62,.42,.8],[.15,.46,.34,.8],[-.0,1.02,.36,.8],[.03,.26,.30,.6]];
export function dark(n){const g=new THREE.InstancedBufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([-1,0,-1,-1,0,1,1,0,1,1,0,-1],3));g.setIndex([0,1,2,0,2,3]);for(const k of['iS','iT']){const a=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute(k,a)}g.instanceCount=0;
 const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-4,blending:THREE.CustomBlending,blendSrc:THREE.ZeroFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:{uIn:{value:1}},vertexShader:'attribute vec4 iS,iT;varying vec2 q;varying float k;void main(){q=position.xz*1.25;k=iT.z;vec2 p=q*iT.xy;gl_Position=projectionMatrix*viewMatrix*vec4(iS.x+iS.z*p.x+iS.w*p.y,.014,iS.y-iS.w*p.x+iS.z*p.y,1.);}',fragmentShader:'varying vec2 q;varying float k;uniform float uIn;void main(){float r=pow(pow(abs(q.x),3.)+pow(abs(q.y),2.4),.4);gl_FragColor=vec4(0.,0.,0.,uIn*k*smoothstep(1.2,.35,r));}'});
 const o=new THREE.Mesh(g,m);o.frustumCulled=false;o.visible=false;o.renderOrder=-1;return o}
const V=THREE.Vector3,Q=THREE.Quaternion,TAU=Math.PI*2,D=Math.PI/180,Z=new V(0,0,1),Y=new V(0,1,0),X=new V(1,0,0);
// ---- poses. Hip at 0, feet towards +x, y up, one arm and leg at -z (0) and one at +z (1).
// t: tilt of pelvis, back, neck and head (90 is flat on the back) | f: feet [x,y,z] and what they do | h: hands [x,y,z] and where the elbow points
const UP=(x=.41,z=.10)=>[x,.07,z,'flat'],LONG=(z=.12)=>[.80,.09,z,'up'],BELLY=(x=-.15,y=.245,z=.05)=>[x,y,z,[.1,-.25,1]],HEAD=[-.655,.085,.075,[-.75,.12,1]],SIDE=(x=-.02,z=.33)=>[x,.05,z,[-.2,-.3,1]];
const P_=[
 {n:'knees up, hands on the belly',y:.106,t:[90,90,84,78],f:[UP(.42),UP(.36,.11)],h:[BELLY(),BELLY(-.10,.24,.03)]},
 {n:'knees up, hands behind the head',y:.106,t:[90,87,78,70],f:[UP(.38,.11),UP(.44,.09)],h:[HEAD,HEAD]},
 {n:'one knee up',y:.106,t:[90,90,84,80],f:[LONG(.10),UP(.36,.15)],h:[BELLY(-.18),SIDE()]},
 {n:'long, hands behind the head',y:.106,t:[90,86,76,68],f:[LONG(.06),LONG(.09)],h:[HEAD,HEAD]},
 {n:'one foot on the other knee',y:.106,t:[90,90,84,78],f:[UP(.40,.10),[.42,.47,-.03,'shin',[.2,.6,1]]],h:[BELLY(-.13),BELLY(-.17)]},
 {n:'long, arms out',y:.106,t:[90,90,86,84],f:[LONG(.17),LONG(.19)],h:[SIDE(-.10,.46),SIDE(-.03,.36)]},
 {n:'knees up, one arm over',y:.106,t:[90,90,86,82],f:[UP(.34,.12),UP(.37,.11)],h:[SIDE(-.30,.52),BELLY(-.12)]},
 {n:'sitting, leaning back',y:.100,t:[30,32,30,46],f:[UP(.50,.15),UP(.44,.17)],h:[[-.52,.055,.27,[-1,.1,.5]],[-.50,.055,.30,[-1,.1,.5]]]},
 {n:'sitting, arms round the knees',y:.100,t:[8,-16,4,32],f:[UP(.44,.10),UP(.42,.11)],h:[[.37,.36,.02,[0,-.5,1]],[.40,.33,-.02,[0,-.5,1]]]},
 {n:'propped on the elbows',y:.104,t:[72,56,42,48],f:[LONG(.08),UP(.42,.16)],h:[[-.12,.055,.20,[-1,-.6,.2]],[-.12,.055,.22,[-1,-.6,.2]]]},
 // on a seat: the hip is at seat height, the last number of a foot is how far below that the floor is
 {n:'on a bench, hands on the knees',y:.10,t:[6,0,-6,-2],f:[[.44,.07,.13,'flat',,.35],[.38,.07,.15,'flat',,.35]],h:[[.33,.15,.15,[-.8,-.1,1]],[.30,.15,.13,[-.8,-.1,1]]]},
 {n:'on a bench, one hand up',y:.10,t:[14,12,4,0],f:[[.48,.07,.10,'flat',,.35],[.36,.07,.17,'flat',,.35]],h:[[.34,.46,.16,[-.2,-1,.6]],[.26,.15,.14,[-.8,-.1,1]]]},
 {n:'on a high seat',y:.10,t:[4,-4,-4,4],f:[[.38,.07,.12,'flat',,.48],[.34,.07,.14,'flat',,.48]],h:[[.28,.15,.12,[-.8,-.1,1]],[.10,.05,.30,[-.8,.1,.8]]]},
 {n:'on the edge, legs hanging',y:.10,t:[6,2,-4,2],f:[[.50,.07,.10,'flat',,.46],[.44,.07,.12,'flat',,.44]],h:[[.02,.04,.28,[-.9,.1,.7]],[.04,.04,.27,[-.9,.1,.7]]]}];
export const REST=P_.length*2;
// pose k of one body, b: 0 breathed out, 1 breathed in with the head a little to the side
export function rest(F,RE,k,b,qs,at,jp,L_,R_){const p=P_[k],zr=(a,y=0)=>new Q().setFromAxisAngle(Z,a*D).multiply(new Q().setFromAxisAngle(Y,y)),flat=p.t[1]>60,br=b*(flat?1.4:.9),T=[p.t[0],(p.t[0]+p.t[1])/2,p.t[1]-br,p.t[1]-br,p.t[2]-br*.4,p.t[3]];
 at.set(0,p.y,0);T.forEach((a,j)=>qs[j].copy(zr(a,j==5?(b?.26:-.12):j==4?(b?.10:-.04):0)));const S=[[L_,-1],[R_,1]];
 for(const[s,m]of S){const h=p.h[m<0?0:1],up=h===HEAD;qs[s.cla].copy(qs[3]);if(up)qs[s.cla].premultiply(new Q().setFromAxisAngle(Y,m*.42));for(const k of['up','lo','ha','th','ca','fo'])qs[s[k]].identity()}F.fk(RE,qs,at,jp);
 for(const[s,m]of S){const h=p.h[m<0?0:1],f=p.f[m<0?0:1],belly=h[1]>.2&&flat,to=new V(h[0],h[1]+(belly?.016*b:0),h[2]*m),pole=new V(h[3][0],h[3][1],h[3][2]*m);
  // an arm turns from where it hangs on this tilted chest, so that the shoulder never winds up
  bend(RE,qs,jp,s.up,s.lo,s.ha,to,pole,qs[s.cla]);qs[s.ha].copy(qs[s.lo]);
  const kn=f[4]?new V(f[4][0],f[4][1],f[4][2]*m):new V(.25,1,(-.02+.07*b*(m>0?1:.3))*m);F.limb(RE,qs,jp,s,s.th,s.ca,s.fo,new V(f[0],f[1]*RE[s.fo].y/.07-(f[5]||0),f[2]*m),kn);
  if(f[3]=='flat')qs[s.fo].setFromAxisAngle(Y,-.16*m);else if(f[3]=='up')qs[s.fo].setFromAxisAngle(X,m*(.55+.08*b)).multiply(new Q().setFromAxisAngle(Z,72*D));else qs[s.fo].copy(qs[s.ca])}}
function bend(RE,qs,jp,a,b,c,to,pole,base){const S=jp[a],l1=RE[a].distanceTo(RE[b]),l2=RE[b].distanceTo(RE[c]),d=new V().subVectors(to,S);let L=Math.min(d.length(),(l1+l2)*.995);d.normalize();const x=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(0,l1*l1-x*x)),p=pole.clone().addScaledVector(d,-pole.dot(d)).normalize(),k=S.clone().addScaledVector(d,x).addScaledVector(p,h),e=S.clone().addScaledVector(d,L);
 const turn=(i,A,B,R1,R2,q0)=>{const u=new V().subVectors(R2,R1).normalize().applyQuaternion(q0),v=new V().subVectors(B,A).normalize();qs[i].setFromUnitVectors(u,v).multiply(q0)};turn(a,S,k,RE[a],RE[b],base);turn(b,k,e,RE[b],RE[c],qs[a]);jp[b].copy(k);jp[c].copy(e)}
// ---- who is where: groups of friends side by side, close together, with room left for the lift
const RIM=10.8;let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
function places(n,st){const o=[],pt=[],free=q=>q.every(a=>pt.every(b=>(a[0]-b[0])**2+(a[1]-b[1])**2>.43*.43)),lift=(x,z)=>Math.abs(x)<2.4&&z<-4.1;
 const body=a=>{const c=Math.cos(a.h),s=Math.sin(a.h),sit=a.k==7||a.k==8;return(sit?[-.35,.05,.45]:[-.80,-.40,.02,[0,1,4,6].includes(a.k)?.42:.80]).map(u=>[a.x+c*u,a.z-s*u])};
 for(let t=0;t<16000&&o.length<n;t++){const r=.3+Math.sqrt(rnd())*8.9,w=rnd()*TAU,x=Math.cos(w)*r,z=Math.sin(w)*r,g=1+Math.floor(rnd()*3.6),out=Math.atan2(-z,x),h=(rnd()<.62?out:out+Math.PI)+(rnd()-.5)*1.7;
  for(let j=0;j<g&&o.length<n;j++){const u=(j-(g-1)/2)*(.60+rnd()*.12),H=h+(rnd()-.5)*.30,a={x:x+Math.sin(h)*u+(rnd()-.5)*.2,z:z+Math.cos(h)*u+(rnd()-.5)*.2,h:H},R=Math.hypot(a.x,a.z),q=rnd();a.k=R>5&&q<.30?(q<.20?7:8):q<.38?9*(q>.33)||0:Math.floor(rnd()*7);if(a.k>6)a.h=Math.atan2(a.z,-a.x)+(rnd()-.5)*.8;const b=body(a);if(R>9.1||b.some(p=>lift(p[0],p[1])||Math.hypot(p[0],p[1])>9.5)||!free(b))continue;pt.push(...b);o.push(a)}}
 for(let t=0;t<900&&st>0;t++){const w=rnd()*TAU,r=9.7+rnd()*.8,a={x:Math.cos(w)*r,z:Math.sin(w)*r,k:-1};if(lift(a.x,a.z)||!free([[a.x,a.z],[a.x+.2,a.z]]))continue;a.h=Math.atan2(a.z,-a.x)+(rnd()-.5)*.5;pt.push([a.x,a.z],[a.x+.2,a.z]);o.push(a);st--}
 return o}
// ---- the same bodies as still shapes, one per character, for everyone who is not right in front of the camera (on Max everybody stays a full body).
// Each body is put in its place once, breathed out, with the way to breathed in beside it: no bones, no layers of fur, no shadow. The corners are those of the middle bodies in people.json, models/people-rest.json only says which triangles to keep
const NS=32,UL={value:new THREE.Vector3()};
export function stillLook(F,pi){const m=new THREE.MeshLambertMaterial({map:F.mesh[pi][1].material.map,side:THREE.DoubleSide}),v=()=>Array.from({length:NS},()=>new THREE.Vector4()),b=v(),g=v();m.userData={b,g};
 const ex=s=>{Object.assign(s.uniforms,{uB:{value:b},uG:{value:g},uL:UL,...F.o.u});
  s.vertexShader=s.vertexShader.replace('#include <common>',`#include <common>
attribute vec4 iD,iC;attribute vec2 aE;uniform vec4 uB[${NS}],uG[${NS}];uniform vec3 uL;uniform float uPx,uNight,uTime,uPulse;varying vec3 vE,vF,vT;varying vec2 vX;varying float vFd;vec3 gP;${F.o.wire}`)
  .replace('#include <beginnormal_vertex>','vec3 objectNormal=normal;')
  .replace('#include <begin_vertex>',`int bi=int(iC.w*255.+.5),fl=int(aE.y+.5);vec4 B=uB[bi],G=uG[bi];bool fur=(fl&1)==1,led=(fl&2)==2;gP=(modelMatrix*vec4(position+iD.xyz*(.128*B.y),1.)).xyz;float dim=1.;
 if(led){float r=.0042,w=max(r,uPx*distance(gP,cameraPosition)*.55);dim=mix(1.,r/w,.5);gP+=normal*(w-r);}if(B.x<=0.)gP=vec3(0.,-90.,0.);
 vE=vec3(0.);if(led&&B.w>.5)vE=wire(G.rgb,G.w,aE.x/4000.,B.z,uL)*dim*uNight*B.x;vec3 q=B.w>.5?G.rgb:uL;vF=mix(q*.12+uL*.88,vec3(.75,.68,.6),.08)*(iD.w*1.1*uNight);vT=iC.rgb*1.5;vX=vec2(fur?1.:0.,B.z);vFd=B.x;vec3 transformed=gP-modelMatrix[3].xyz;`);
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vE,vF,vT;varying vec2 vX;varying float vFd;float hh(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}')
  .replace('#include <map_fragment>',`if(vFd<.995&&fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))>=vFd)discard;vec4 tx=texture2D(map,vMapUv);if(vX.x<.5&&tx.a<.42)discard;float fr=1.;if(vX.x>.5){vec2 q=vMapUv*560.;fr=mix(.55+.75*hh(floor(q)),.92,smoothstep(.5,1.8,length(fwidth(q))));}diffuseColor.rgb*=tx.rgb*vT*fr;`)
  .replace('#include <emissivemap_fragment>',`{float up=(vec4(normal,0.)*viewMatrix).y;totalEmissiveRadiance+=vE*3.1+vF*((diffuseColor.rgb*1.35+.075)*(.50+.62*up)+diffuseColor.rgb*vX.x*.4+.10*pow(1.-abs(dot(normal,normalize(vViewPosition))),3.));}`)};ex.key='folkS';return F.o.haze(m,ex)}
const attrs=(g,n,o)=>{const S=(k,a,z,q)=>g.setAttribute(k,new THREE.BufferAttribute(a,z,q));o=o||{};S('position',o.p=new Float32Array(n*3),3);S('normal',o.n=new Int8Array(n*4),4,true);S('uv',o.u=new Uint16Array(n*2),2,true);S('iD',o.d=new Int8Array(n*4),4,true);S('iC',o.c=new Uint8Array(n*4),4,true);S('aE',o.e=new Uint16Array(n*2),2);return o};
// an empty one, so that its shader is ready long before anybody comes near
export function seed(F){const g=new THREE.BufferGeometry();attrs(g,3);g.setIndex([0,1,2]);const o=new THREE.Mesh(g,stillLook(F,0));o.frustumCulled=false;o.receiveShadow=true;o.visible=false;return o}
// near bodies come with more triangles than far ones. The bodies of a shape are sorted round the wheel, so that a few draws in one set-up do it. a.lo: 0 not drawn from here, 1 near, 2 far
function runs(e,L,n1,n2){const c=new Int32Array(NS),o=new Int32Array(NS);let X,n=0;e.geometry.setDrawRange(0,0);
 e.sort=()=>{n=0;let k=0;for(let j=0;j<L.length;j++){const l=L[j].lo;if(!l)continue;const q=l==1?n1:n2,at=(l==1?0:L.length*n1)+j*q;if(l==k&&n){c[n-1]=at+q-o[n-1]/4}else{o[n]=at*4;c[n++]=q;k=l}}e.visible=n>0};
 // the gate in load.js can hold a mesh back for a few frames while its shader is being built. three calls onAfterRender all the same, and then nothing is set up to draw with
 let seen=0;e.onBeforeRender=R=>{seen=R.info.render.calls};
 e.onAfterRender=R=>{if(R.info.render.calls==seen)return;const gl=R.getContext();if(X===undefined)X=gl.getExtension('WEBGL_multi_draw');if(X)X.multiDrawElementsWEBGL(gl.TRIANGLES,c,0,gl.UNSIGNED_INT,o,0,n);else for(let i=0;i<n;i++)gl.drawElements(gl.TRIANGLES,c[i],gl.UNSIGNED_INT,o[i])}}
async function stills(F,P,list){const fb=await model('models/people-rest.json'),dv=new DataView(fb),hn=dv.getUint32(0,true),T=JSON.parse(new TextDecoder().decode(new Uint8Array(fb,4,hn))).p,at=4+hn,out=[],by=F.H.people.map(()=>[]),b=F.b,D=F.D;list.forEach(a=>by[a.pi].push(a));for(const l of by)l.sort((a,b)=>Math.atan2(a.x-P.x,a.z-P.z)-Math.atan2(b.x-P.x,b.z-P.z));const cl=v=>Math.max(-127,Math.min(127,Math.round(v)));
 for(let pi=0;pi<by.length;pi++)for(let c=0;c<by[pi].length;c+=NS){const L=by[pi].slice(c,c+NS),t=T[pi],l=F.H.people[pi].lod[1],A=(C,o,n)=>new C(b.slice(D+o,D+o+n*C.BYTES_PER_ELEMENT)),pos=A(Int16Array,l.pos,l.n*3),nor=A(Int8Array,l.nor,l.n*4),uv=A(Uint16Array,l.uv,l.n*2),ix=A(Uint8Array,l.ix,l.n*4),we=A(Uint8Array,l.w,l.n*4),ext=A(Uint16Array,l.ext,l.n*2),vi=new Uint16Array(fb.slice(at+t.v,at+t.v+t.n*2)),ni=(t.t+t.t2)*3,ti=new Uint16Array(fb.slice(at+t.i,at+t.i+ni*2));
  const n=t.n*L.length,g=new THREE.BufferGeometry(),o=attrs(g,n),I=new Uint32Array(ni*L.length),M=F.mat,R0=new Float32Array(12),R1=new Float32Array(12);g.setIndex(new THREE.BufferAttribute(I,1));
  for(let j=0;j<L.length;j++){const w=bite();if(w)await w;const a=L[j],v0=j*t.n,ch=Math.cos(a.h),sh=Math.sin(a.h),r=Math.hypot(a.x-P.x,a.z-P.z),gl=(1.05-.055*r)*(a.k<0?.7:1)/1.1*127;let r0,r1;if(a.k<0){const k=a.clip;r0=k.at+Math.floor(a.cf)%k.n;r1=k.at+(Math.floor(a.cf)+14)%k.n}else{r0=F.lie.at+a.k*2;r1=r0+1}const row=[r0,r1].map(q=>{q+=pi*F.fr;return(Math.floor(q/F.tw)*1020+(q%F.tw)*60)*4});
   for(let i=0;i<t.n;i++){const s=vi[i],d=v0+i;R0.fill(0);R1.fill(0);let sum=0;for(let k=0;k<4;k++){const q=we[s*4+k];if(!q)continue;sum+=q;const u=ix[s*4+k]*12;for(let e=0;e<12;e++){R0[e]+=M[row[0]+u+e]*q;R1[e]+=M[row[1]+u+e]*q}}const x=pos[s*3]/8000,y=pos[s*3+1]/8000,z=pos[s*3+2]/8000,nx=nor[s*4],ny=nor[s*4+1],nz=nor[s*4+2],f=a.s/sum;
    const N=[0,4,8].map(e=>R0[e]*nx+R0[e+1]*ny+R0[e+2]*nz),nl=Math.hypot(...N)||1,ou=ext[s*2+1]&1?.018:0;const p=[0,4,8].map((e,q)=>(R0[e]*x+R0[e+1]*y+R0[e+2]*z+R0[e+3])*f+N[q]/nl*ou),z2=[0,4,8].map((e,q)=>(R1[e]*x+R1[e+1]*y+R1[e+2]*z+R1[e+3])*f+N[q]/nl*ou-p[q]);
    o.p[d*3]=a.x-P.x+ch*p[0]+sh*p[2];o.p[d*3+1]=p[1];o.p[d*3+2]=a.z-P.z-sh*p[0]+ch*p[2];o.n[d*4]=cl((ch*N[0]+sh*N[2])/nl*127);o.n[d*4+1]=cl(N[1]/nl*127);o.n[d*4+2]=cl((ch*N[2]-sh*N[0])/nl*127);o.d[d*4]=cl((ch*z2[0]+sh*z2[2])/.128*127);o.d[d*4+1]=cl(z2[1]/.128*127);o.d[d*4+2]=cl((ch*z2[2]-sh*z2[0])/.128*127);o.d[d*4+3]=cl(gl);
    o.u[d*2]=uv[s*2];o.u[d*2+1]=uv[s*2+1];o.e[d*2]=ext[s*2];o.e[d*2+1]=ext[s*2+1];for(let q=0;q<3;q++)o.c[d*4+q]=Math.min(255,Math.round(a.tint[q]/1.5*255));o.c[d*4+3]=j}
   const n1=t.t*3,k1=j*n1,k2=L.length*n1+j*t.t2*3-n1;for(let i=0;i<ni;i++)I[(i<n1?k1:k2)+i]=ti[i]+v0}
  const m=stillLook(F,pi),e=new THREE.Mesh(g,m);g.boundingSphere=new THREE.Sphere(new V(0,1,0),13);e.position.set(P.x,0,P.z);e.receiveShadow=true;e.visible=false;runs(e,L,t.t*3,t.t2*3);L.forEach((a,j)=>{a.b=m.userData.b[j];a.b.set(0,0,a.seed,a.lit);m.userData.g[j].set(...a.g,a.m)});F.group.add(e);out.push(e)}
 return out}
export class Lying{constructor(low,solid){this.low=low;this.solid=solid;this.on=0;this.t=0}
 // night: 0 to 1, N: also 0 to 1. Called while the frame's people are being dealt out
 tick(F,e,dt,night,wet){const P=this.P||(this.P=PIECES.find(p=>p.id=='paraluna'));if(!P||!P.wx||!P.led)return;this.t+=dt;
  const far=Math.hypot(e.cam.x-P.x,e.cam.z-P.z);
  if(!this.a){sd=7;this.a=places(this.low?56:168,this.low?7:22);const n=F.H.people,all=n.map((_,i)=>i).filter(i=>!n[i].pony),long=all.filter(i=>['skirt','robe'].includes(n[i].id));const deck=()=>[...all,...all.filter(i=>!['coat','furhat','afro'].includes(n[i].id))].sort(()=>rnd()-.5);let d=[];this.a.forEach((a,i)=>{const[x,z]=P.wx(a.x,a.z);a.x=x;a.z=z;a.h+=P.r;if(!d.length)d=deck();
    // nobody lies next to their double
    const near=this.a.slice(0,i).filter(b=>Math.hypot(b.x-x,b.z-z)<2.6).map(b=>b.pi);let j=d.findIndex(v=>!near.includes(v));if(j<0){d=[...d,...deck()];j=Math.max(0,d.findIndex(v=>!near.includes(v)))}a.pi=d.splice(j,1)[0];
    // a long skirt or robe lies flat
    if(long.includes(a.pi)&&[0,1,4,6].includes(a.k))a.k=[3,5][i&1];a.s=.93+rnd()*.13;a.seed=rnd();a.tint=[0,0,0].map(()=>.62+rnd()*.75);a.lit=rnd()<.10&&!['coat','furhat'].includes(n[a.pi].id)?1:0;a.f=0;a.cf=rnd()*60;a.g=[rnd(),rnd(),rnd()].map(v=>.15+v);a.m=Math.floor(rnd()*4);if(a.k<0)a.clip=F.of('idle')[Math.floor(a.seed*997)%F.of('idle').length]});
   this.ring=[P.x,P.z,.01];this.ring.max=RIM;this.solid.push(this.ring)}
  if(!this.st&&!this.no&&far<240){this.no=1;stills(F,P,this.a).then(s=>this.st=s).catch(e=>{console.error(e);setTimeout(()=>this.no=0,30000)})}
  const d0=Math.hypot(e.foc.x-P.x,e.foc.z-P.z),inside=()=>d0<RIM+3.2||e.cars.some(c=>Math.hypot(c.x-P.x,c.z-P.z)<RIM+2.6),want=night>.14||this.on&&night>.07;
  if(want&&!this.on&&!inside()){this.on=1;this.ring[2]=RIM}else if(!want&&this.on)this.on=0;
  if(!this.on&&this.ring[2]>1&&this.a.every(a=>a.f<=0))this.ring[2]=.01;const jump=!(this.was<170)||Math.abs(night-this.n0)>.3;this.was=far;this.n0=night;if(far>170&&!(this.on===0&&this.ring[2]>1)){F.dark.visible=false;if(this.st)for(const m of this.st)m.visible=false;return}
  if(!this.st)return;const full=F.amLv==2,NR=this.low?4:F.amLv==0?4.5:6,LO=this.low?8:11;
  const S=F.dark,sa=S.geometry.attributes.iS.array,sb=S.geometry.attributes.iT.array;let ns=0;const c=P.pl[0][0][4],mx=Math.max(c.r,c.g,c.b,.01),g=[c.r,c.g,c.b].map(v=>1.25*Math.pow(v/mx,1.2)),B=F.lie.at;UL.value.set(...g);for(const a of this.a)a.lo=0;
  for(let i=0;i<this.a.length;i++){const a=this.a[i],to=this.on&&!(wet&&(a.k>=0||a.seed>.4))?1:0;if(jump)a.f=to;else if(a.f!=to&&(a.f>0||this.t%23>a.seed*20||!to))a.f=Math.max(0,Math.min(1,a.f+(to?dt*.8:-dt*.8)));if(a.f<=0){a.b.x=0;continue}
   const dx=a.x-e.cam.x,dz=a.z-e.cam.z,R=Math.hypot(dx,dz),still=!full&&R>NR+(a.st?-.4:0);a.st=still;a.b.x=still?a.f:0;if(R>5){v4.set(a.x,.5,a.z,1).applyMatrix4(e.cp);const m=1.1+3/R;if(v4.w<0||Math.abs(v4.x)>v4.w*m||Math.abs(v4.y)>v4.w*(m+.3))continue}
   if(still)a.lo=R<LO?1:2;if(R<60&&ns<sb.length){const q=SH[a.k<0?10:a.k],co=Math.cos(a.h),si=Math.sin(a.h),j=ns*4;sa[j]=a.x+co*q[0];sa[j+1]=a.z-si*q[0];sa[j+2]=co;sa[j+3]=si;sb[j]=q[1];sb[j+1]=q[2];sb[j+2]=q[3]*a.f*Math.min(1,(60-R)/20);ns++}
   const at=a.pi*F.fr;let r0,r1,w;if(a.k<0){if(still){a.b.y=.5+.5*Math.sin(this.t*(.35+a.seed*.3)+a.seed*40);continue}const k=a.clip;a.cf=(a.cf+dt*16)%k.n;const f=Math.floor(a.cf);r0=k.at+f;r1=k.at+(f+1)%k.n;w=a.cf-f}else{r0=B+a.k*2;r1=r0+1;w=.5+.5*Math.sin(this.t*(1.1+a.seed*.5)+a.seed*40);w=.02+w*.42+.5*Math.max(0,Math.sin(this.t*.09*(1+a.seed)+a.seed*90)-.4);if(still){a.b.y=Math.min(1,w);continue}}
   const r=Math.hypot(a.x-P.x,a.z-P.z);F.add({pi:a.pi,x:a.x,y:0,z:a.z,h:a.h,lean:0,s:a.s,seed:a.seed,r0:at+r0,r1:at+r1,w:Math.min(1,w),fade:a.f,lit:a.lit,g:a.lit?a.g:g,m1:a.m,g2:g,m2:a.m,tint:a.tint,glow:-(1.05-.055*r)*(a.k<0?.7:1)},R<(this.low?6:8.5)||F.H.people[a.pi].id=='robe'?Math.min(R*3.4,F.mid*.98):R*3.4)}
  for(const m of this.st)m.sort();S.geometry.instanceCount=ns;S.visible=ns>0;for(const k of['iS','iT']){const A=S.geometry.attributes[k];A.clearUpdateRanges();A.addUpdateRange(0,ns*4);A.needsUpdate=true}}}
const v4=new THREE.Vector4();
