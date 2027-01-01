// Three friends in inflatable dinosaur costumes, out by day. They are people of the crowd (night.js decides where they go, when they stop and when they dance),
// move with the same recorded steps, and wear a soft shell that is a moment behind everything they do.
import * as THREE from 'three';
import{model,next}from'./load.js';
const V=THREE.Vector3,Q=THREE.Quaternion,E=THREE.Euler,M4=THREE.Matrix4,{sin,cos,abs,min,max,exp,PI,ceil,floor}=Math,cl=(x,a,b)=>x<a?a:x>b?b:x,ss=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)};
const NB=20,SLOT=9,L_={up:7,lo:8,ha:9,th:10,ca:11,fo:12},R_={up:14,lo:15,ha:16,th:17,ca:18,fo:19};
const BODY=0,NECK=1,HEAD=2,JAW=3,T1=4,T2=5,LEG=6,ARM=12,BOOT=16,TUTU=18;
// where each soft part hangs on, and on what: part, hangs on, place. Then how fast it swings, how long it keeps swinging (small: long), and how much it gives
const RIG={
 trex:{soft:[[NECK,BODY,.24,1.05,0,2.0,.30,.5],[HEAD,NECK,.44,1.20,0,1.55,.20,1.0],[JAW,HEAD,.50,1.08,0,2.3,.16,1.5],[T1,BODY,-.26,.94,0,1.5,.20,1.0],[T2,T1,-.58,.86,0,1.9,.20,1.3],[BOOT,BODY,0,1.03,-.27,1.7,.13,1.5],[BOOT+1,BODY,0,1.03,.27,1.7,.13,1.5]],leg:1},
 horned:{soft:[[NECK,BODY,-.10,1.12,0,1.35,.22,.9],[HEAD,NECK,.10,1.36,0,1.7,.20,.9],[T1,BODY,-.28,.62,0,1.6,.18,1.1],[T2,T1,-.56,.42,0,2.1,.18,1.3],[ARM,BODY,-.02,1.30,-.34,2.0,.16,1.6],[ARM+1,ARM,.16,1.05,-.45,2.4,.18,1.3],[ARM+2,BODY,-.02,1.30,.34,2.0,.16,1.6],[ARM+3,ARM+2,.16,1.05,.45,2.4,.18,1.3]],leg:.8},
 raptor:{soft:[[NECK,BODY,.70,1.18,0,1.7,.20,.9],[HEAD,NECK,.86,1.50,0,1.45,.17,1.0],[JAW,HEAD,.92,1.45,0,2.2,.15,1.5],[T1,BODY,-.26,.92,0,1.5,.18,1.1],[T2,T1,-.62,.99,0,1.9,.18,1.4],[ARM,BODY,.42,.82,-.24,2.0,.15,1.3],[ARM+1,ARM,.43,.52,-.30,2.4,.16,1.5],[ARM+2,BODY,.42,.82,.24,2.0,.15,1.3],[ARM+3,ARM+2,.43,.52,.30,2.4,.16,1.5],[BOOT,BODY,.02,1.04,-.15,1.9,.16,1.0],[BOOT+1,BODY,.02,1.04,.15,1.9,.16,1.0]],leg:1}};
export async function loadCostumes(F,o){const c=new Costumes(F,o);await c.init();return c}
export class Costumes{
 // F: the people of people.js, whose bodies and steps are used. o: {dusty}
 constructor(F,o={}){this.F=F;this.o=o;this.low=F.o.low;this.near=this.low?6:13;this.group=new THREE.Group();this.W=[];this.n=0}
 async init(){const b=await model('models/costumes.json'),dv=new DataView(b),n=dv.getUint32(0,true),H=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))),D=4+n;await next();
  for(const s of H.suits){const[c,t]=await Promise.all(['c','n'].map(k=>this.F.pic('dino-'+s.id+'_'+k)));c.colorSpace=THREE.SRGBColorSpace;c.anisotropy=this.low?1:4;
   const U={uB:{value:Array.from({length:NB*3},()=>new THREE.Vector4(1,0,0,0))},uFd:{value:1},uT:{value:0},uSoft:{value:.5}},m=this.look(c,t,U),d=this.depth(U),w={id:s.id,pi:this.F.H.people.findIndex(p=>p.id==s.person),show:s.id!='horned',U,rig:RIG[s.id],mesh:[]};
   for(const l of s.lod){const g=new THREE.BufferGeometry(),A=(C,o,n)=>new C(b.slice(D+o,D+o+n*C.BYTES_PER_ELEMENT)),S=(k,a,z,q)=>g.setAttribute(k,new THREE.BufferAttribute(a,z,q)),p=A(Int16Array,l.pos,l.n*3),P=new Float32Array(p.length);for(let i=0;i<p.length;i++)P[i]=p[i]/8000;
    // a little more air round the shins, so that the wearer's own trousers stay inside when the knee bends
    if(s.id!='horned'){const N=A(Int8Array,l.nor,l.n*4),I=A(Uint8Array,l.ix,l.n*4),G=A(Uint8Array,l.w,l.n*4);for(let i=0;i<l.n;i++){let g=0;for(let k=0;k<4;k++){const b=I[i*4+k];if(b>=LEG&&b<ARM)g+=G[i*4+k]/255*((b-LEG)%3?1:.5)}const y=P[i*3+1],h=.042*g*ss(.02,.12,y)*(1-ss(.62,.85,y)*.6);if(h)for(let k=0;k<3;k++)P[i*3+k]+=N[i*4+k]/127*h*(k==1?.3:1)}}
    S('position',P,3);S('normal',A(Int8Array,l.nor,l.n*4),4,true);S('uv',A(Uint16Array,l.uv,l.n*2),2,true);S('color',A(Uint8Array,l.col,l.n*4).filter((_,i)=>i%4<3),3,true);S('aI',A(Uint8Array,l.ix,l.n*4),4);S('aW',A(Uint8Array,l.w,l.n*4),4,true);g.setIndex(new THREE.BufferAttribute(A(Uint16Array,l.tri,l.t*3),1));g.boundingSphere=new THREE.Sphere(new V(),1e6);
    const o=new THREE.Mesh(g,m);o.customDepthMaterial=d;o.frustumCulled=false;o.castShadow=o.receiveShadow=true;o.visible=false;o.userData.tris=l.t;w.mesh.push(o);this.group.add(o)}
   this.W.push(w);await next()}}
 vs(){return`attribute vec4 aI,aW;uniform vec4 uB[${NB*3}];uniform float uT,uSoft;vec3 gP,gN;void pose(){vec4 A=vec4(0.),B=vec4(0.),C=vec4(0.);for(int k=0;k<4;k++){int i=int(aI[k]+.5)*3;A+=uB[i]*aW[k];B+=uB[i+1]*aW[k];C+=uB[i+2]*aW[k];}
 vec3 q=position;float w=sin(q.x*7.+q.y*5.-uT*9.)*sin(q.y*6.5-abs(q.z)*6.+uT*7.3);q+=normal.xyz*(w*.011*uSoft+.003*sin(uT*2.1+q.y*3.))*smoothstep(.10,.35,q.y);vec4 p=vec4(q,1.);gP=vec3(dot(A,p),dot(B,p),dot(C,p));gN=normalize(vec3(dot(A.xyz,normal.xyz),dot(B.xyz,normal.xyz),dot(C.xyz,normal.xyz)));}
`}
 look(c,t,U){const m=new THREE.MeshStandardMaterial({map:c,normalMap:t,vertexColors:true,roughness:.6,metalness:0,side:THREE.DoubleSide}),ex=s=>{Object.assign(s.uniforms,U);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+this.vs()).replace('#include <beginnormal_vertex>','pose();vec3 objectNormal=gN;').replace('#include <begin_vertex>','vec3 transformed=gP;');
   s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float uFd;').replace('#include <map_fragment>','if(uFd<.995&&fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))>=uFd)discard;\n#include <map_fragment>')
    .replace('#include <roughnessmap_fragment>','vec3 nT=texture2D(normalMap,vNormalMapUv).xyz;float roughnessFactor=nT.z;').replace('#include <normal_fragment_maps>','{vec3 mapN;mapN.xy=nT.xy*2.-1.;mapN.z=sqrt(max(0.,1.-dot(mapN.xy,mapN.xy)));normal=normalize(tbn*mapN);}')};ex.key='suit';return this.F.o.haze(m,ex)}
 depth(U){const m=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking});m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+this.vs()).replace('#include <begin_vertex>','pose();vec3 transformed=gP;')};m.customProgramCacheKey=()=>'suitD';return m}
 begin(){for(const w of this.W)for(const m of w.mesh)m.visible=false}
 // how far a clip has to be lifted so that the soles stand on the ground, the same way people.js does it
 lift(k,c,RE,lg){const S=this.up||(this.up={}),n=k+'_'+c.at;if(S[n]!=null)return S[n];const{qs,jp}=this.tmp(),at=new V(),low=[];for(let f=0;f<c.n;f++){this.clip(c,f,f,0,qs,at,RE,lg);this.F.fk(RE,qs,at,jp);low.push(min(jp[L_.fo].y,jp[R_.fo].y)-RE[L_.fo].y)}low.sort((a,b)=>a-b);return S[n]=-low[floor(low.length*.12)]}
 tmp(){return this._t||(this._t={qs:Array.from({length:NB},()=>new Q()),jp:Array.from({length:NB},()=>new V()),q:new Q(),v:new V()})}
 clip(c,f0,f1,w,qs,at,RE,lg){const q=this.tmp().q;for(let j=0;j<NB;j++){const a=(f0*NB+j)*4,b=(f1*NB+j)*4,A=c.Q;qs[j].set(A[a],A[a+1],A[a+2],A[a+3]).normalize();if(w>0)qs[j].slerp(q.set(A[b],A[b+1],A[b+2],A[b+3]).normalize(),w)}const P=c.P,g=i=>(P[f0*3+i]*(1-w)+P[f1*3+i]*w)/8000*lg;at.set(g(0),RE[0].y+g(1),g(2))}
 // one wearer, one frame. a: the person in night.js, c: the recorded movement, f0 f1 w: where in it, e: the scene
 wear(a,c,f0,f1,w,dt,life,e){const F=this.F,k=a.suit,W=this.W[k],pi=W.pi,p=F.H.people[pi],RE=p._r||(p._r=p.rest.map(a=>new V(...a))),{qs,jp,q,v}=this.tmp(),lg=F.leg[pi],S=W.s||(W.s={from:RE.map(()=>new Q()),last:RE.map(()=>new Q()),pf:new V(),pl:new V(),k:0,t:k*3.7,sp:{},M:Array.from({length:NB},()=>new M4()),h:a.h}),at=new V();dt=min(dt,.1);S.t+=dt;const T=S.t,go=ss(.1,.6,a.v),dance=a.dance?1:0;
  // ---- the person: recorded legs and back, arms that hold on or wave
  this.clip(c,f0,f1,w,qs,at,RE,lg);at.y+=this.lift(pi,c,RE,lg);
  if(S.c!==c){if(S.c){for(let j=0;j<NB;j++)S.from[j].copy(S.last[j]);S.pf.copy(S.pl);S.k=1}S.c=c}if(S.k>0){S.k=max(0,S.k-dt/.4);const u=ss(0,1,S.k);for(let j=0;j<NB;j++)qs[j].slerp(S.from[j],u);at.lerp(S.pf,u)}for(let j=0;j<NB;j++)S.last[j].copy(qs[j]);S.pl.copy(at);
  // dancers turn a lot in the recordings: here only a third of it, or the long snouts would hit the neighbours
  {v.set(1,0,0).applyQuaternion(qs[0]);S.dy=(S.dy||0)+((dance?-.68*Math.atan2(-v.z,v.x):0)-(S.dy||0))*min(1,S.ok?dt*9:1);if(abs(S.dy)>.01){q.setFromAxisAngle(Y,S.dy);for(let j=0;j<NB;j++)qs[j].premultiply(q);at.applyQuaternion(q)}}
  if(S.hy==null)S.hy=0;S.hy+=((a.hy||0)-S.hy)*min(1,dt*4);qs[5].premultiply(q.setFromAxisAngle(Y,S.hy*.7));qs[4].premultiply(q.setFromAxisAngle(Y,S.hy*.3));
  F.fk(RE,qs,at,jp);const d=min(jp[L_.fo].y,jp[R_.fo].y)-RE[L_.fo].y;if(d<-.012)for(const j of jp)j.y-=d+.012;
  // ---- the shell: springs, pushed by what the hips do
  if(!S.ok){S.hp=jp[0].clone();S.hv=new V();S.av=a.v;S.ah=a.h;S.tr=0}const hv=v.subVectors(jp[0],S.hp).divideScalar(max(dt,1e-3)),i1=1/max(dt,1e-3);let ay=(hv.y-S.hv.y)*i1,az=(hv.z-S.hv.z)*i1,ax=(hv.x-S.hv.x)*i1+(a.v-S.av)*i1;const tr=Math.atan2(sin(a.h-S.ah),cos(a.h-S.ah))*i1;let aw=(tr-S.tr)*i1;
  const f=1-exp(-dt*22);S.ay=(S.ay||0)+(cl(ay,-16,16)-(S.ay||0))*f;S.az=(S.az||0)+(cl(az,-12,12)-(S.az||0))*f;S.ax=(S.ax||0)+(cl(ax,-10,10)-(S.ax||0))*f;S.aw=(S.aw||0)+(cl(aw,-8,8)-(S.aw||0))*f;S.hp.copy(jp[0]);S.hv.copy(hv);S.av=a.v;S.ah=a.h;S.tr=tr;if(!S.ok||dt<=0)S.ay=S.az=S.ax=S.aw=0;
  const spr=(n,to,f,z,push)=>{const s=S.sp[n]||(S.sp[n]={x:to,v:0}),w=f*PI*2;for(let i=0,m=max(1,ceil(dt/.012)),h=dt/m;i<m;i++){s.v+=(w*w*(to-s.x)-2*z*w*s.v+push)*h;s.x+=s.v*h}return s.x};
  const E_=S.e||(S.e=new E(0,0,0,'YZX')),yaw=j=>{v.set(1,0,0).applyQuaternion(qs[j]);return Math.atan2(-v.z,v.x)},lean=j=>{v.set(0,1,0).applyQuaternion(qs[j]);return[v.x,v.z]},l0=lean(0),l1=lean(2),G=S.ok?1:0,M=S.M,live=.5+.5*max(go,dance);
  const by=spr('by',(yaw(0)+yaw(3))*.5*(1-.4*go),1.9,.35,-S.aw*.5),bz=spr('bz',-(l0[0]*.3+l1[0]*.45)*.8,2.0,.22,(S.ay*.55+S.ax*1.1)*G),bx=spr('bx',(l0[1]*.5+l1[1]*.5)*1.1,1.8,.2,S.az*1.6*G),py=spr('py',0,3.0,.2,-S.ay*.8*G),pz=spr('pz',0,2.6,.25,-S.az*.5*G);
  const piv=(W.id=='horned'?.45:.98)*RE[0].y,loc=(m,X,Y_,Z,ry,rz,rx,ox=0,oy=0,oz=0)=>{E_.set(rx,ry,rz,'YZX');m.makeRotationFromEuler(E_);const e=m.elements,x=X+ox,y=Y_+oy,z=Z+oz;e[12]=x-(e[0]*X+e[4]*Y_+e[8]*Z);e[13]=y-(e[1]*X+e[5]*Y_+e[9]*Z);e[14]=z-(e[2]*X+e[6]*Y_+e[10]*Z);return m};
  const sq=cl(py,-.05,.06);loc(M[BODY],RE[0].x,piv,0,by,cl(bz,-.35,.35),cl(bx,-.35,.35),jp[0].x-RE[0].x,jp[0].y-RE[0].y+sq,jp[0].z+cl(pz,-.06,.06));
  const beat=life.ph||0,bt=cos(beat*PI*2)*dance,rel=S.hy,chomp=max(0,sin(T*.9+k*2))**6*max(0,sin(T*9)),roar=ss(.55,.9,sin(T*.23+k*1.9));
  for(const[b,par,X,Y_,Z,f_,z_,g]of W.rig.soft){const s=Z<0?-1:1;let ry=0,rz=0,rx=0,pz_=(S.ay*.50+S.ax*.9)*g,py_=-S.aw*.55*g-S.az*.5*g,px_=S.az*.8*g;
   if(b==NECK){ry=rel*.35;rz=-cl(bz,-.3,.3)*.5+bt*.10;rx=-bx*.3}else if(b==HEAD){ry=rel*.45+.10*sin(T*.7);rz=-.3*bz-.05+.05*sin(T*1.1)+bt*.13+roar*.16*(W.id!='horned');rx=.10*sin(T*.83)+dance*.16*sin(beat*PI);pz_*=-1}
   else if(b==JAW){rz=.10-chomp*.34-roar*.16-bt*.08;pz_*=-1.3}else if(b==T1){ry=-tr*.25+.16*sin(T*1.3)*live+dance*.28*sin(beat*PI);rz=-.04;pz_*=-1;py_*=-1}else if(b==T2){ry=-tr*.25+.20*sin(T*1.3-.9)*live+dance*.30*sin(beat*PI-.9);pz_*=-1;py_*=-1}
   else if(b>=BOOT){rz=-.5*bz;rx=-.5*bx-s*.02;pz_=-S.ax*1.1-S.ay*.25*g;px_=S.az*1.2+s*abs(S.ay)*.30;py_=S.ay*.25*s}
   else{const fore=b&1;rz=.06*sin(T*1.7+s)+(W.id=='horned'?.10:0)+dance*(fore?.45:.30)*max(0,sin(beat*PI+(s>0?0:PI)));rx=(fore?0:-s*.06)-dance*s*.22;pz_=(S.ay*.9+S.ax)*g;px_=S.az*g+s*S.ay*.22*g}
   const q0=spr('y'+b,ry,f_,z_,py_*G),q1=spr('z'+b,rz,f_,z_,pz_*G),q2=spr('x'+b,rx,f_*1.1,z_,px_*G);loc(M[b],X,Y_,Z,cl(q0,-.8,.8),cl(q1,-.75,.75),cl(q2,-.6,.6)).premultiply(M[par])}
  loc(M[TUTU],0,1,0,spr('ut',-tr*.05,2.6,.12,-S.aw*.8*G),0,0,0,cl(spr('uy',0,3.1,.12,-S.ay*1.5*G),-.05,.07),0).premultiply(M[BODY]);
  // legs: the person's own, inside the padding
  for(const[i,s]of[[0,L_],[3,R_]])for(let n=0;n<3;n++){const j=[s.th,s.ca,s.fo][n],m=M[LEG+i+n].makeRotationFromQuaternion(qs[j]);v.copy(RE[j]).applyQuaternion(qs[j]);m.setPosition(jp[j].x-v.x,jp[j].y-v.y,jp[j].z-v.z)}S.ok=1;
  // ---- arms, now that it is known where the shell is
  if(W.show){const H=(b,x,y,z)=>new V(x,y,z).applyMatrix4(M[b]),wave=S.w=(S.w||0)+((((T*.11+k*.37)%1)<(dance?.8:go>.5?.22:.42)?1:0)-(S.w||0))*min(1,dt*3.5),both=dance?ss(.2,.7,sin(T*.45+k)):0;
   for(const[s,m,u]of[[L_,-1,W.id=='trex'?1:0],[R_,1,W.id=='trex'?0:1]]){const up=u?wave:wave*both,S0=jp[s.up],hold=W.id=='trex'?H(HEAD,.33,1.44,.12*m):H(NECK,.58,1.25,.13*m),B_=W.id=='trex'?6.1:7,t=T*B_+m,arc=dance?sin(beat*PI*2+(m>0?1:0)):sin(t),air=new V(S0.x+.06+.05*cos(t*.5),S0.y+.43+.03*arc+(dance?.03*bt:0),S0.z+m*(.17+.15*arc));
    const to=hold.lerp(air,ss(0,1,up)),pole=new V(-.35+.2*up,-1+.8*up,(.55+.3*up)*m);F.limb(RE,qs,jp,s,s.up,s.lo,s.ha,to,pole);qs[s.ha].copy(qs[s.lo])}}
  // the wearer's shins and feet a little forward and up, deeper inside the padding
  if(W.show)for(const s of[L_,R_]){jp[s.ca].add(v.set(.035,0,0).applyQuaternion(qs[s.ca]));jp[s.fo].add(v.set(.055,.05,0).applyQuaternion(qs[s.fo]))}
  F.write(F.base+SLOT+k,RE,qs,jp);F.touched=1;const r=F.base+SLOT+k;a.r0=a.r1=r;a.w=0;a.pi=pi;a.lr=null;
  if(W.show)F.add({pi,x:a.x,y:0,z:a.z,h:a.h,lean:0,s:a.s,seed:a.seed,r0:r,r1:r,w:0,fade:a.fade,lit:0,g:a.g,m1:a.m1,g2:a.g2,m2:a.m2,tint:a.tint||[1,1,1],glow:.1*a.fade},a.R);
  // ---- to the graphics card
  const C=cos(a.h)*a.s,N=sin(a.h)*a.s,U=W.U.uB.value;for(let b=0;b<NB;b++){const m=M[b].elements,o=b*3;U[o].set(C*m[0]+N*m[2],C*m[4]+N*m[6],C*m[8]+N*m[10],C*m[12]+N*m[14]+a.x);U[o+1].set(m[1]*a.s,m[5]*a.s,m[9]*a.s,m[13]*a.s);U[o+2].set(-N*m[0]+C*m[2],-N*m[4]+C*m[6],-N*m[8]+C*m[10],-N*m[12]+C*m[14]+a.z)}
  W.U.uFd.value=a.fade;W.U.uT.value=T;S.so=(S.so||0)+(cl(abs(S.ay)*.10+abs(S.az)*.05+.25,0,1.3)-(S.so||0))*min(1,dt*5);W.U.uSoft.value=S.so;W.mesh[a.R<this.near?0:1].visible=a.fade>0;W.a=a}
}
const Y=new V(0,1,0);
