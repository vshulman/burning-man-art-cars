// The two bicycles you can ride. How they roll, lean, bounce and sink in, who sits on them and how that person moves, what they do to the ground, and their sounds.
// The rest of the page sees them as cars with four wheels standing in one line.
import * as THREE from 'three';
import {shared} from './sky.js';import {MODES,LED,lamps,glowOf} from './leds.js';
import {thin,groundAt,holeAt,high,KIND,noiseAt} from './bounce.js';
const {cos,sin,abs,min,max,hypot,exp,atan,atan2,tan,floor,ceil,sqrt,sign,PI,random}=Math,TAU=PI*2,V=THREE.Vector3,Q=THREE.Quaternion,cl=(x,a,b)=>x<a?a:x>b?b:x,ss=(x,a,b)=>{const t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t)},mix=(a,b,t)=>a+(b-a)*t;
// ---------------------------------------------------------------- what they are made of
export const BK=/^bk(red|cream|chrome|rim|rust|alu|black|tyre|tan|crate|rub|fur|plain|steel|led|glow|lamp|tail|refl|lcd|eye|ball)$/;
export const BK_EMIT={bkled:1,bkglow:1,bklamp:0,bktail:0,bklcd:0},BK_DUST={bkred:.55,bkcream:.6,bkchrome:.4,bkrim:.5,bkrust:.5,bkalu:.45,bkblack:.35,bktyre:.35,bktan:.35,bkcrate:.5,bkrub:.6,bkfur:.25,bkplain:.45,bksteel:.35,bkled:.1,bkglow:.1,bklamp:.25,bktail:.3,bkrefl:.3,bklcd:.1,bkeye:.05,bkball:.10};
// strings of small lights: u is metres along the wire. The beater's are bulbs in candy colours, one after the other; the e-bike's are strips, and colour runs along them
export const BK_GLOW={
 bkled:`
#ifdef BKLED
 if(uLed>0){float q=vEU.x*26.,i=floor(q),f=fract(q)-.5,w=clamp(fwidth(q)*1.3-.4,0.,1.);e=ledc((i+.5)/26.,i,uTime)*mix(smoothstep(.34,.08,abs(f))*2.6,.62,w)*emissiveK;}else
#endif
 {float q=vEU.x*26.,i=floor(q),f=fract(q)-.5,h=fract(sin(i*12.99+3.)*43758.5),w=clamp(fwidth(q)*1.3-.4,0.,1.);vec3 c=h<.25?vec3(1.,.10,.30):h<.5?vec3(1.,.52,.06):h<.75?vec3(.10,.55,1.):vec3(.25,1.,.30);float tw=.55+.45*sin(uTime*(1.3+h*2.)+h*40.);e=mix(c*smoothstep(.34,.08,abs(f))*2.6*tw,vec3(.62,.50,.42),w)*emissiveK;}
`,
 bkglow:`
#ifdef BKLED
 if(uLed>0){float q=vEU.x*60.,i=floor(q),f=abs(fract(q)-.5),w=clamp(fwidth(q)*1.4-.4,0.,1.);e=ledc((i+.5)/60.,i,uTime)*mix(smoothstep(.5,.1,f)*1.5+.25,1.,w)*.55*emissiveK;}else
#endif
 {float q=vEU.x*60.,f=abs(fract(q)-.5),w=clamp(fwidth(q)*1.4-.4,0.,1.);float h=vEU.x*.55-uTime*.22;vec3 c=clamp(abs(fract(h*.5+vec3(.5,.17,.83))*6.-3.)-1.,0.,1.);c=mix(vec3(.05,.55,1.),c*c,.55);e=c*mix(smoothstep(.5,.1,f)*1.5+.25,1.,w)*emissiveK;}
`};
export function bkMat(m,nm){if(nm in BK_EMIT){m.emissive.copy(nm=='bkled'||nm=='bkglow'?new THREE.Color(1,1,1):m.emissive);m.userData.noCast=true}
 if(/plain|fur|red|black|cream/.test(nm)){m.side=THREE.DoubleSide;m.shadowSide=THREE.DoubleSide}if(m.normalMap)m.normalScale.setScalar(nm=='bktyre'?1:.7);if(nm=='bklamp')m.roughness=.2;
 // the clear dome over a googly eye: only what it mirrors
 if(nm=='bkball')m.color.setScalar(1.08);// thin white plastic: light comes through it as well
 if(nm=='bkeye'){m.color.setScalar(0);m.roughness=.07;m.transparent=true;m.depthWrite=false;m.blending=THREE.AdditiveBlending;m.userData.noCast=true}}
// ---------------------------------------------------------------- how they ride. pow: what the legs or the motor give per kilo, in watts
// roll, air: what always slows it. sand: how much loose dust slows it. pit: the same for the soft spots in it. sink: how deep the wheels go in
// W, C: how stiff the tyre is and how fast it calms down. rough: how much of the ground comes through
const KINDS={
 beater:{pow:1.5,acc:1.5,roll:.13,air:.0095,sand:.42,pit:2.25,sink:.014,brake:3,lean:.38,turn:.72,quick:3.4,W:2600,C:13,rough:1.25,hole:1.35,gear:2.35,cad:9,hd:[-.05,.124],wob:1,chat:1},
 ebike:{pow:8.2,acc:3.1,roll:.09,air:.0036,sand:.34,pit:.95,sink:.026,brake:6.2,lean:.60,turn:.66,quick:4.6,W:3800,C:60,rough:.8,hole:.8,chat:.45,gear:3.9,cad:5.6,hd:[-.053,.155],wob:.35,spring:[190,11.5]}};
const KN={hole:0,chop:.5,up:1.1},G=9.81;
export const VELO={on:1,bump:1,dust:1,rider:1,chat:1,hi:1};
// the numbers of a rider's body, as in people.js
const NB=20,L_={s:-1,cla:6,up:7,lo:8,ha:9,th:10,ca:11,fo:12},R_={s:1,cla:13,up:14,lo:15,ha:16,th:17,ca:18,fo:19},SLOT=16;
const X=new V(1,0,0),Y=new V(0,1,0),Z=new V(0,0,1),t1=new V(),t2=new V(),t3=new V(),q1=new Q(),q2=new Q(),m1=new THREE.Matrix4();
// the whip with its pennant. The pole springs back when the bike bounces, the cloth hangs, fills and flaps in the wind you make: points held together by threads
const FX=20,FY=7;
function makeFlag(B,by){const o=by.flag,m=o.getObjectByProperty('isMesh',true);if(!m)return;const f=B.fl={P:new Float64Array(FX*FY*3),O:new Float64Array(FX*FY*3),L:[],tip:new V(),tv:new V(),a:new V(),b:new V(),ok:0,sd:Math.sign(o.position.z)||1,mesh:m},N=FX*FY,S=6,K=15,n=N+S*K,pos=new Float32Array(n*3),nor=new Float32Array(n*3),old=m.geometry.attributes,cs=old.color?.itemSize||0,col=new Float32Array(n*(cs||1)).fill(1),ix=[];
 f.R=new Float64Array(N*2);for(let i=0;i<FX;i++)for(let j=0;j<FY;j++){const u=i/(FX-1),k=i*FY+j,h=.26*(1-.62*u);f.R[k*2]=u*.43;f.R[k*2+1]=-.01-(.26-h)*.5-h*j/(FY-1)}
 const link=(a,b,s)=>f.L.push(a,b,hypot(f.R[a*2]-f.R[b*2],f.R[a*2+1]-f.R[b*2+1]),s),id=(i,j)=>i*FY+j;
 for(let i=0;i<FX;i++)for(let j=0;j<FY;j++){if(i<FX-1)link(id(i,j),id(i+1,j),1);if(j<FY-1)link(id(i,j),id(i,j+1),1);if(i<FX-1&&j<FY-1){link(id(i,j),id(i+1,j+1),.5);link(id(i+1,j),id(i,j+1),.5);ix.push(id(i,j),id(i,j+1),id(i+1,j),id(i+1,j),id(i,j+1),id(i+1,j+1))}if(i<FX-2)link(id(i,j),id(i+2,j),.10);if(j<FY-2)link(id(i,j),id(i,j+2),.10)}
 for(let k=0;k<K-1;k++)for(let q=0;q<S;q++){const a=N+k*S+q,b=N+k*S+(q+1)%S;ix.push(a,a+S,b,b,a+S,b+S)}
 // orange, bleached by the sun toward the loose end, with a white stripe along the pole
 if(cs)for(let k=0;k<n;k++){const u=k<N?(k/FY|0)/(FX-1):0,c=k>=N?[.80,.79,.74]:u>.10&&u<.27?[.86,.82,.74]:[mix(.90,.97,u),mix(.17,.33,u*u),mix(.015,.075,u)];for(let q=0;q<3;q++)col[k*cs+q]=c[q];if(cs>3)col[k*cs+3]=1}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3).setUsage(THREE.DynamicDrawUsage));g.setAttribute('normal',new THREE.BufferAttribute(nor,3).setUsage(THREE.DynamicDrawUsage));if(cs)g.setAttribute('color',new THREE.BufferAttribute(col,cs));for(const a in old)if(!g.attributes[a])g.setAttribute(a,new THREE.BufferAttribute(new Float32Array(n*old[a].itemSize),old[a].itemSize));g.setIndex(ix);g.boundingSphere=new THREE.Sphere(new V(0,1.4,0),1.6);m.geometry=g;
 o.parent.attach(m);m.position.set(0,0,0);m.quaternion.identity();m.scale.set(1,1,1);f.p0=new V(-.610,.70,.084*f.sd);f.p1=new V(-.800,1.10,.155*f.sd);f.p2=new V(-.885,1.98,.160*f.sd);wave(B,by,0,0)}
const fw1=new V(),fw2=new V(),fw3=new V(),fm=new THREE.Matrix4();
function wave(B,by,dt,wind){const f=B.fl;if(!f)return;const par=f.mesh.parent;par.updateWorldMatrix(true,false);const M=par.matrixWorld,P=f.P,O=f.O,R=f.R,N=FX*FY;
 // the tip of the pole: a point on a spring, carried along by the bike
 const T=fw1.copy(f.p2).applyMatrix4(M);if(!f.ok||T.distanceTo(f.tip)>1.5){f.tip.copy(T);f.tv.set(0,0,0);f.was=T.clone();f.ok=0}
 const n=dt>0?min(4,ceil(dt/.009)):0,h=n?min(dt,.05)/n:0,bv=fw2.subVectors(T,f.was).divideScalar(max(dt,1e-3));const t=shared.uTime.value,gu=1.5+wind*6.5+.7*sin(t*.7)+.5*sin(t*1.9+1),wx=-.80*gu,wz=.60*gu+.5*sin(t*1.3);
 const poles=(k,out)=>{const u=k,a=1-u;out.set(a*a*f.p0.x+2*a*u*f.p1.x+u*u*f.p2.x,a*a*f.p0.y+2*a*u*(f.p1.y+.16)+u*u*f.p2.y,a*a*f.p0.z+2*a*u*f.p1.z+u*u*f.p2.z).applyMatrix4(M);const q=u*u;out.x+=f.dx*q;out.y-=(f.dx*f.dx+f.dz*f.dz)*.5*q;out.z+=f.dz*q;return out};
 const bend=()=>{const x=f.tip.x-T.x,z=f.tip.z-T.z,l=hypot(x,z),k=l>.42?.42/l:1;f.dx=x*k;f.dz=z*k};bend();
 // where the cloth is tied: along the last quarter metre of the pole
 const tie=[];const tied=()=>{for(let j=0;j<FY;j++)tie[j]=poles(1-.27*j/(FY-1)*.78-.01,tie[j]||new V())};tied();
 if(!f.ok){for(let i=0;i<FX;i++)for(let j=0;j<FY;j++){const k=(i*FY+j)*3,b=tie[j];P[k]=O[k]=b.x-R[(i*FY+j)*2]*.5;P[k+1]=O[k+1]=b.y-R[(i*FY+j)*2]*.75;P[k+2]=O[k+2]=b.z+.02*sin(i)}f.ok=1}
 for(let s=0;s<n;s++){const g=(s+1)/n;
  // spring, calming down against the bike, and the pull of the air
  const ax=(T.x-f.tip.x)*150-(f.tv.x-bv.x)*4.2+(wx-f.tv.x)*.55,az=(T.z-f.tip.z)*150-(f.tv.z-bv.z)*4.2+(wz-f.tv.z)*.55;f.tv.x+=ax*h;f.tv.z+=az*h;f.tip.x+=f.tv.x*h;f.tip.z+=f.tv.z*h;f.tip.y=T.y;bend();tied();
  for(let i=1;i<FX;i++)for(let j=0;j<FY;j++){const k=(i*FY+j)*3,i2=min(FX-1,i+1),j0=max(0,j-1),j1=min(FY-1,j+1),a=((i-1)*FY+j)*3,b=(i2*FY+j)*3,c=(i*FY+j0)*3,d=(i*FY+j1)*3;
   const ux=P[b]-P[a],uy=P[b+1]-P[a+1],uz=P[b+2]-P[a+2],vx=P[d]-P[c],vy=P[d+1]-P[c+1],vz=P[d+2]-P[c+2];let nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;const l=hypot(nx,ny,nz)||1;nx/=l;ny/=l;nz/=l;
   const Vx=(P[k]-O[k])/h,Vy=(P[k+1]-O[k+1])/h,Vz=(P[k+2]-O[k+2])/h,tu=sin(t*13+i*1.1+s*.3)*.9+sin(t*7.3+j+i*.5)*.7,rx=wx-Vx,ry=-Vy+tu*.25,rz=wz-Vz+tu*.5,q=(rx*nx+ry*ny+rz*nz)*min(14,2.2+abs(rx*nx+ry*ny+rz*nz)*3.);
   const X_=P[k],Y_=P[k+1],Z_=P[k+2],da=.994,f2=h*h;P[k]+=(X_-O[k])*da+(q*nx+rx*.9)*f2;P[k+1]+=(Y_-O[k+1])*da+(q*ny-9.8+ry*.9)*f2;P[k+2]+=(Z_-O[k+2])*da+(q*nz+rz*.9)*f2;O[k]=X_;O[k+1]=Y_;O[k+2]=Z_}
  for(let j=0;j<FY;j++){const k=j*3;P[k]=O[k]=tie[j].x;P[k+1]=O[k+1]=tie[j].y;P[k+2]=O[k+2]=tie[j].z}
  for(let it=0;it<7;it++)for(let q=0;q<f.L.length;q+=4){const a=f.L[q]*3,b=f.L[q+1]*3,dx=P[b]-P[a],dy=P[b+1]-P[a+1],dz=P[b+2]-P[a+2],l=sqrt(dx*dx+dy*dy+dz*dz)||1e-6,e=(l-f.L[q+2])/l*f.L[q+3],fa=f.L[q]<FY,fb=f.L[q+1]<FY,wa=fa?0:fb?1:.5,wb=fb?0:fa?1:.5;P[a]+=dx*e*wa;P[a+1]+=dy*e*wa;P[a+2]+=dz*e*wa;P[b]-=dx*e*wb;P[b+1]-=dy*e*wb;P[b+2]-=dz*e*wb}}
 f.was.copy(T);
 // back into the bike's own axes
 fm.copy(M).invert();const pa=f.mesh.geometry.attributes.position,na=f.mesh.geometry.attributes.normal,A=pa.array,C=na.array;for(let k=0;k<N;k++){fw3.set(P[k*3],P[k*3+1],P[k*3+2]).applyMatrix4(fm);A[k*3]=fw3.x;A[k*3+1]=fw3.y;A[k*3+2]=fw3.z}
 for(let i=0;i<FX;i++)for(let j=0;j<FY;j++){const a=(max(0,i-1)*FY+j)*3,b=(min(FX-1,i+1)*FY+j)*3,c=(i*FY+max(0,j-1))*3,d=(i*FY+min(FY-1,j+1))*3,ux=A[b]-A[a],uy=A[b+1]-A[a+1],uz=A[b+2]-A[a+2],vx=A[d]-A[c],vy=A[d+1]-A[c+1],vz=A[d+2]-A[c+2],k=(i*FY+j)*3;let x=vy*uz-vz*uy,y=vz*ux-vx*uz,z=vx*uy-vy*ux;const l=-hypot(x,y,z)||1;C[k]=x/l;C[k+1]=y/l;C[k+2]=z/l}
 for(let q=0;q<15;q++){poles(q/14,fw3).applyMatrix4(fm);const r=mix(.0036,.0022,q/14);for(let e=0;e<6;e++){const a=e/6*TAU,k=(N+q*6+e)*3,x=cos(a),z=sin(a);A[k]=fw3.x+x*r;A[k+1]=fw3.y;A[k+2]=fw3.z+z*r;C[k]=x;C[k+1]=.1;C[k+2]=z}}
 pa.needsUpdate=na.needsUpdate=true}
// turns a bike that has just been loaded into one whose parts can move
export function fitBike(r){const c=r.c,by=r.by,k=KINDS[c.bike],S=by.steer,hd=new V(k.hd[0],k.hd[1],0).normalize(),B=r.bike={k,hd,own:0,wf:by.wheel_FL,wr:by.wheel_RL,p:new Float64Array(8),b:new Float64Array(4),je:null,cr:.6,on:0,foot:1,sit:0,yr:0,lean:0,lv:0,bar:.34,bv:0,eff:0,bog:0,dist:0,hit:0,cad:0,skid:0,sg:0,sv:0,nod:0,nv:0,spin:0,spf:0,eye:new V(),gy:0,t:random()*50};
 // the page's own four wheels: nothing to see, in one line under the bike. The real ones sit in the fork and the frame
 r.wheels={};r.wheelList=[];for(const n of['FL','FR','RL','RR']){const o=new THREE.Object3D();o.name='w_'+n;o.position.set((n[0]=='F'?.5:-.5)*c.wb,c.R,n[1]=='L'?-.02:.02);o.userData.y=c.R;o.userData.h=0;r.root.add(o);r.wheels[n]=o;r.wheelList.push(o)}
 for(const n of['wheel_FR','wheel_RR'])by[n]?.removeFromParent();r.root.updateMatrixWorld(true);(by.forklo||S).attach(B.wf);(by.swing||by.bikebody).attach(B.wr);for(const w of[B.wf,B.wr])w.rotation.order='ZXY';if(c.bike=='beater'){B.wf.rotation.x=.024;B.wr.rotation.x=.011}B.hi=B.hl=0;B.rk=0;if(by.rattle)B.r0=by.rattle.quaternion.clone(); // rims a little buckled: the tilt turns with the wheel, so the tyre swings from side to side

 for(const[n,a]of[['steer','q0'],['crank','cq'],['stand','sq']])B[a]=by[n].quaternion.clone();
 if(by.swing){B.fl0=by.forklo.position.clone();B.arm=abs(B.wr.position.x);const a=pos(by.shk_b,by.bikebody),b=pos(by.shk_a,by.bikebody);B.len=a.distanceTo(b)}
 if(by.flag)makeFlag(B,by);B.tail=r.mats.find(m=>m.name=='bktail');B.lamp=r.mats.find(m=>m.name=='bklamp');parked(r);return r}
const pos=(o,to)=>{o.updateWorldMatrix(true,false);to.updateWorldMatrix(true,false);return to.worldToLocal(o.getWorldPosition(new V()))};
// standing by itself: on its stand, a little to the left, the bar fallen over
function parked(r){const B=r.bike,by=r.by;by.bikebody.rotation.set(-.105,0,0);by.bikebody.position.y=0;by.stand.quaternion.copy(B.sq);turn(B,by,.34);if(by.swing)springs(B,by,0,0);B.rk=0;B.was='parked'}
function turn(B,by,a){by.steer.quaternion.copy(B.q0).multiply(q1.setFromAxisAngle(B.hd,a))}
// fork and swing arm: how far each wheel is above where it sits at rest
function springs(B,by,f,r){by.forklo.position.copy(B.fl0).addScaledVector(B.hd,cl(f,-.05,.06));by.swing.rotation.z=-cl(r,-.06,.06)/B.arm;by.swing.updateMatrix();
 t1.copy(by.shk_b.position).applyMatrix4(by.swing.matrix);t2.copy(by.shk_a.position).sub(t1);by.shock.position.copy(t1);const l=t2.length();by.shock.scale.set(1,l/B.len,1);by.shock.quaternion.setFromUnitVectors(Y,t2.divideScalar(l))}
// full headlight: brightness, half its angle, how slowly it fades, how far it reaches, where it points, the cone seen in the dusty air, the lamp's own glow
const HI={I:170,dec:.78,a:.34,far:240,at:34,y:.3,len:38,k:.020,glow:60};
// ---------------------------------------------------------------- E: what the page lends. S, mud, kd, tracks, rides, snd, calm, rig(), state, limit(), bounds(), tour()
export function makeVelo(E){let S=E.S;const mine=E.S;let cur=null,last=null,ring=0,snd=null;
 const kindOf=(x,z,B)=>{const g=groundAt(x,z);B.trod=g[0];B.dusty=g[1];
  // how loose it is under the wheels: dust that nobody has packed down. Soft spots lie in it here and there
  const L=B.L=g[1]*(1-.45*g[0])*(1-E.mud.wet);B.pit=L*ss(noiseAt(x*.30+40,z*.30),.60,.74)};
 // one short step of your own bike. g: pedal or brake, -1 to 1, st: where you steer, left is more
 function ride(dt,g,st){const r=E.rig(),B=r.bike,k=B.k,c=r.c,mud=E.mud;cur=r;B.own=1;const drive=E.state.mode=='drive';B.t+=dt;
  let fx=cos(S.h),fz=-sin(S.h),f=S.vx*fx+S.vz*fz,s=S.vx*-fz+S.vz*fx;const v=abs(f),f0=f;
  if(B.gx==null||abs(S.pos.x-B.gx)+abs(S.pos.z-B.gz)>.22){B.gx=S.pos.x;B.gz=S.pos.z;kindOf(S.pos.x,S.pos.z,B)}
  B.Ls=mix(B.Ls??B.L,B.L,1-exp(-dt*5));const pit=B.ps=mix(B.ps??0,B.pit,1-exp(-dt*9)),hb=drive&&E.keys.hb;
  // ---- legs and motor
  const go=g>0&&!hb,brk=g<0&&f>.25||hb&&v>.25;B.eff+=((go?g:0)-B.eff)*(1-exp(-dt*(go?4:9)));B.go=go;B.brk=brk;
  const hard=B.hard=mix(B.hard||0,go&&f<2.1&&(pit>.18||B.Ls>.55)?1:0,1-exp(-dt*3)); // stuck: out of the saddle
  let a=0;if(go){const push=B.beat=c.bike=='beater'?1+mix(.38,.62,hard)*cos(2*B.cr+.5):1;a=min(k.acc*(c.bike=='beater'?1+.5*hard:1),k.pow*(1+.45*hard*(c.bike=='beater'?1:0))/max(v,.55))*B.eff*push*(1-.45*mud.wet*(1-mud.push))*(f<-.3?2.5:1)}
  const wet=mud.wet;let drag=k.roll+k.air*v*v+k.sand*B.Ls*(.55+.45*min(1,v/2))+k.pit*pit+wet*(c.bike=='beater'?.30:.22)+mud.drag*v*.4;if(go&&v<.5)drag=min(drag,a*.65);f+=a*dt;
  if(g<0&&f<=.25&&drive)f=max(-.9,f-1.2*dt); // feet on the ground, pushing it back
  else f-=sign(f)*min(abs(f),drag*dt*(go||v>.4?1:2.2));
  const lim=E.free()?99:13.4;if(f>lim)f=max(lim,f-2*dt);
  if(brk)f-=sign(f)*min(abs(f),k.brake*(hb?.75:1)*(1-.45*wet)*dt);
  B.skid+=((brk&&v>1.2&&(c.bike=='beater'||hb)?1:0)-B.skid)*(1-exp(-dt*12));
  // ---- steering: you lean, the bike turns. Slow, it turns as far as the bar goes, fast only as far as it can lean
  const vv=max(abs(f),.01),most=min(vv/c.wb*tan(k.turn),G*tan(k.lean*(1-.35*wet))/max(vv,.5)),soft=ss(v,.6,2.2);
  // nobody rides slow and straight: the front wheel wanders, more in loose dust
  const t=B.t,wob=B.wb=E.calm?0:((sin(t*2.7)*.6+sin(t*4.3+1)*.4)*(k.wob*(.10*ss(v,2.6,.9)+.012)+.16*hard*k.wob)+(sin(t*6.1+2)+sin(t*3.7))*(.10*pit+.035*B.Ls)*min(1,k.wob+.35))*ss(v,.25,.7);
  const want=cl(st,-1,1)*most*(f<0?-1:1)+wob*min(1.3,vv/c.wb*.8)*1.6;B.yr+=(want-B.yr)*(1-exp(-dt*k.quick*(1-.35*B.Ls)));if(v<.02&&!go)B.yr=0;
  const yr=B.yr+(B.skid>.3&&v>1.5?B.skid*(st*.9+sin(t*5)*.25)*min(1,v/5):0);S.yaw=yr;S.h+=yr*dt;
  const nx=cos(S.h),nz=-sin(S.h),grip=mix(hb||B.skid>.4?2.2:13,c.bike=='beater'?6:3.6,B.Ls*(go||brk?1:.5))*(1-.6*wet);s*=exp(-grip*dt);
  const wx=fx*f-fz*s,wz=fz*f+fx*s;f=wx*nx+wz*nz;s=wx*-nz+wz*nx;{const q=E.slow(f,s,{x:nx,z:nz},dt);f=q.f;s=q.s}S.vx=nx*f-nz*s;S.vz=nz*f+nx*s;S.pos.x+=S.vx*dt;S.pos.z+=S.vz*dt;
  const bx=S.vx,bz=S.vz;E.bounds();{const d=hypot(S.vx-bx,S.vz-bz);if(d>.6){B.p[5]+=.12*d;B.nv-=d*.9;B.bang=min(1,d/3)}}
  S.v=f;S.slip=s;B.dist+=f*dt;B.spin+=(f*(1-.97*min(1,B.skid*1.3))+hard*B.eff*B.Ls*(.35+1.3*pit)*max(0,cos(2*B.cr+.5)*.6+.5))*dt;B.spf=(B.spf||0)+f*dt;
  // ---- lean and bar
  const foot=B.foot+=((v<.45&&!go?1:0)-B.foot)*(1-exp(-dt*(v<.45?5:7)));
  const lt=-(atan(cl(yr*f,-9,9)/G))*(1-.0)-.135*foot*(drive?1:0)+(hard*.10*sin(B.cr)+.012*sin(B.cr)*B.eff)*(c.bike=='beater'?1:.3)+wob*.25;B.lv+=((lt-B.lean)*70-B.lv*13)*dt;B.lean+=B.lv*dt;
  const bar=atan(yr*c.wb/max(vv,1.1))*mix(.5,1,ss(v,0,1.4))-B.lv*.05*soft+(v<.5?cl(st,-1,1)*.45:0)*(1-foot*.3)+hard*.07*sin(B.cr)*-1;B.bv+=((bar-B.bar)*420-B.bv*30)*dt;B.bar+=B.bv*dt;S.st=cl(B.bar,-.8,.8);
  // ---- up and down. Both wheels read the ground in small steps, so that every edge of a hole is felt
  const K=E.calm?0:k.rough*VELO.bump*ss(v,.15,1.6),p=B.p,b=B.b,n=ceil(dt/.0045),q=dt/n,c1=cos(S.h),s1=-sin(S.h);const tr=max(B.trod,B.dusty*.6);B.je=B.je==null?tr:B.je+(tr-B.je)*min(1,dt*6);B.fh=0;
  for(let i=1;i<=n;i++){const back=f*(n-i)*q;for(let o=0;o<8;o+=4){const d=(o?.5:-.5)*c.wb-back,X=S.pos.x+c1*d,Z=S.pos.z+s1*d,g=K?(high(X,Z,B.je,KN)+k.hole*dip(X,Z)+wash(X,Z)*(.35+.65*tr)+(k.chat?k.chat*VELO.chat*chat(X,Z,B.Ls):0)-pit*.012*noiseAt(X*5,Z*5))*K:0,vg=cl((g-p[o+2])/q,-1.5,1.5);p[o+2]=g;
    const gap=g-p[o]+19/k.W,h=cl(gap>0?k.W*gap+k.C*(vg-p[o+1]):0,0,120);p[o+1]=min(1.1,p[o+1]+(h-19)*q);p[o]=max(-.06,p[o]+p[o+1]*q);p[o+3]+=q;if(h>34&&p[o+3]>.16){p[o+3]=0;B.hit|=o?2:1;B.hk=cl((h-24)/44,.15,1);if(!o)B.rk=max(B.rk,B.hk);else B.rk=max(B.rk,B.hk*.6);if(o)B.bv+=(random()-.5)*7*B.hk*(k.spring?.3:1)}
    const u=o/2;if(k.spring){const[W,C]=k.spring;b[u+1]+=(W*(p[o]-b[u])+C*(p[o+1]-b[u+1]))*q;b[u]+=b[u+1]*q;const e=p[o]-b[u];if(abs(e)>.058){b[u]=p[o]-sign(e)*.058;b[u+1]=p[o+1]}}else{b[u]=p[o];b[u+1]=p[o+1]}}
   const ys=(b[0]+b[2])/2+(b[2]-b[0])*-.22,vs=(b[1]+b[3])/2;B.sv+=(300*(ys-B.sg)-10*B.sv)*q;B.sg+=B.sv*q;B.nv+=(190*(1.6*(B.sg-ys)-B.nod)-12*B.nv)*q;B.nod+=B.nv*q}
  B.rk*=exp(-dt*5);const ax=(f-f0)/dt;B.gee=mix(B.gee||0,cl(ax,-8,8),1-exp(-dt*(k.spring?7:10)));B.sk=mix(B.sk||0,k.sink*((k.spring?.32:0)+B.Ls*(k.spring?.85:1)+pit*.8)*ss(v+1,0,1),1-exp(-dt*6));
  const oy=S.y;S.y=(b[0]+b[2])/2-B.sk;S.pitch=(b[2]-b[0])/c.wb+(k.spring?B.gee*.0052:0);S.vy=(S.y-oy)/dt;S.roll=B.lean;S.rv=S.pv=0;S.rat=min(.5,(abs(p[1])+abs(p[5]))*.16);S.load=go?1:0;S.rpm+=(cl(.08+.9*v/c.top+(go?.06:0),0,1)-S.rpm)*min(1,dt*5);
  // ---- crank: turns with the wheel while there is push, stands still while it rolls
  const wr=f/c.R/k.gear,level=round(B.cr);let w=go&&f>-.2?min(max(wr,hard*1.5+.25*min(1,B.eff)),k.cad):0;if(go&&k.spring&&v>8.5)w*=ss(v,11.5,8.5);if(brk&&c.bike=='beater')w=-.5*ss(B.skid,.9,.1);if(f<-.1)w=wr;B.cad+=(w-B.cad)*(1-exp(-dt*9));B.cr+=B.cad*dt;if(abs(w)<.1&&abs(B.cad)<.6)B.cr+=(level-B.cr)*(1-exp(-dt*3.5));B.cr-=B.cr>TAU?TAU:B.cr<-TAU?-TAU:0}
 const round=a=>Math.round(a/PI)*PI,wash=(x,z)=>{const q=noiseAt(x*.07+9,z*.07);return q>.5?.0065*sin((x*.8+z*.6)*6.4+noiseAt(x*.3,z*.3)*6)*ss(q,.5,.72):0},
 // what a stiff old bike with hard tyres feels on ground that looks flat: swells a wheelbase or two long, and the curled lips of the crust's plates, which knock. Loose dust rounds the lips off
  chat=(x,z,L)=>{const q=abs(noiseAt(x*1.15+31,z*1.15+7)-.5);return(1+.15*L)*.062*(noiseAt(x*.95+17,z*.95+3)-.5)+.006*(noiseAt(x*2.3+5,z*2.3+21)-.5)+(1-.8*L)*.004*ss(q,.055,.015)};
 // ---- once per picture: puts the parts where they belong, then the ground, the dust, the sounds
 function frame(dt){const rigs=E.rigs(),me=E.rig(),drive=E.state.mode=='drive';for(const i in rigs){const r=rigs[i],B=r.bike;if(!B)continue;const by=r.by,far=r!=me||E.along();
   if(far&&(r==me?drive:B.net=E.net(i))){S=r==me?mine:carry(r,B);follow(r,B,dt);parts(r,B,dt);r.root.updateMatrixWorld(true);r.inv.value.copy(r.root.matrixWorld).invert();if(r==me&&dt>0){ground(r,B,dt);sounds(r,B,dt)}S=mine;continue}
   if(r!=me||!drive){B.on=0;if(r==me){S.v*=.0;S.vx=S.vz=0}if(B.was!='parked'){parked(r);r.body.rotation.set(0,0,0);r.body.position.y=0;B.p.fill(0);B.b.fill(0);B.lean=B.lv=0;B.foot=1;B.eff=B.hard=0;if(r==me){S.roll=S.pitch=S.y=0}}else if(r==me){r.body.rotation.set(0,0,0);r.body.position.y=0}r.root.updateMatrixWorld(true);last=r==me?null:last;continue}
   B.on=min(1,B.on+dt*2.5);parts(r,B,dt);
   r.root.updateMatrixWorld(true);r.inv.value.copy(r.root.matrixWorld).invert();if(dt>0){ground(r,B,dt);sounds(r,B,dt)}B.hit=0;B.bang=0}beam(dt)}
 // the e-bike's headlight on full: the page's one headlight, far brighter, narrower and longer, and it turns with the bar. Off, everything is as the page left it
 let was=null;const css=document.createElement('style');css.textContent='.fire[aria-pressed=true]:not(.knob){background:#f4f8ff;color:#16202c;box-shadow:0 0 26px #cfe0ffb0;text-shadow:none}.fire.knob[aria-pressed=true]{filter:brightness(1.25) drop-shadow(0 0 14px #dbe8ffc0)}';document.head.append(css);
 function beam(dt){const r=E.rig(),B=r?.bike,on=!!B&&r.c.bike=='ebike'&&E.state.mode=='drive';if(was&&(was!=r||!on)){const b=was.bike;b.hi=b.hl=0;show(was,0);was=null}if(!on)return;was=r;
  B.hl+=((B.hi?1:0)-B.hl)*(1-exp(-dt*(B.hi?16:9)));if(B.hl<.004&&!B.hi)B.hl=0;if(B.hl||B.lit_){show(r,B.hl);B.lit_=B.hl>0}}
 function show(r,h){const B=r.bike,H=E.head,n=H.userData.n??0,nt=E.night(),b=r.beams[0];
  if(r==E.rig()){H.intensity=n+h*HI.I;H.angle=mix(.46,HI.a,h);H.decay=mix(1.7,HI.dec,h);H.distance=mix(60,HI.far,h);const a=B.bar*h*.9,[x,y,z]=r.c.rig.head[3],l=mix(x,HI.at,h);H.target.position.set(l*cos(a),mix(y,HI.y,h),-l*sin(a))}
  if(b){const a=B.bar*h*.9,len=mix(r.c.bl,HI.len,h),w=len*mix(.236,HI.a*.9,h);b.scale.set(len,w,w);b.rotation.y=a;b.rotation.z=-.05*(1-h)-.012*h;b.material.uniforms.kc.value.setRGB(mix(1,.80,h),mix(.78,.90,h),mix(.46,1,h));if(h||b.userData.hi){b.userData.k??=b.material.uniforms.k.value;b.material.uniforms.k.value=mix(b.userData.k,HI.k*(.12+.88*nt),h);b.visible=h>0||nt>.05;if(!h)delete b.userData.k;b.userData.hi=h>0}}
  if(B.lamp)B.lamp.emissiveIntensity=(B.lamp.userData.on??1)*(1-h)+h*HI.glow}
 const aria=()=>{const r=E.rig(),v=r?.c.bike=='ebike'?String(!!r.bike.hi):null;if(v===aria.v)return;aria.v=v;for(const b of document.querySelectorAll('.fire'))v==null?b.removeAttribute('aria-pressed'):b.setAttribute('aria-pressed',v)};
 // the action button: the beater rings its bell, the e-bike switches its headlight
 function act(){const r=E.rig(),B=r?.bike;if(!B||r.c.bike!='ebike')return bell();B.hi=B.hi?0:1;const q=setup();if(q&&q.c.state=='running'&&E.snd.on){clack(1900,4,.16,.03);clack(900,3,.10,.05,.012)}}
 // puts wheels, bar, crank, pedals, stand, springs and flag where they belong
 function parts(r,B,dt=0){const by=r.by;
   if(B.was=='parked'){B.was='';B.lean=-.105;B.bar=.34;by.bikebody.rotation.set(0,0,0)}
   const R=r.c.R,p=B.p,b=B.b;turn(B,by,B.bar);B.wf.rotation.z=-(B.spf/R)%TAU;B.wr.rotation.z=-(B.spin/R)%TAU;by.crank.quaternion.copy(B.cq).multiply(q1.setFromAxisAngle(Z,-B.cr));const tilt=.14*sin(B.cr)*B.eff;
   for(const[n,o]of[['ped_L',PI],['ped_R',0]])by[n].quaternion.setFromAxisAngle(Z,B.cr-.10*B.eff+.16*cos(B.cr+o)*min(1,B.eff));
   by.stand.quaternion.copy(B.sq).multiply(q1.setFromAxisAngle(Z,-1.42*ss(B.on,0,.6)));if(by.rattle){const v=abs(S.v),a=min(1,B.rk+.16*ss(v,.4,4)*(.4+.6*(B.je||0))),t=B.t;by.rattle.quaternion.copy(B.r0).multiply(q1.setFromAxisAngle(Z,(.022*sin(t*71)+.012*sin(t*43+1))*a)).multiply(q2.setFromAxisAngle(X,.040*sin(t*57+2)*a))}
   if(by.swing)springs(B,by,p[4]-b[2]-B.gee*.0035,p[0]-b[0]+B.gee*.0035);
   if(by.flag)wave(B,by,dt,E.state.wind||0);
   if(B.tail){const m=B.tail;m.emissiveIntensity=(m.userData.on??.2)*(B.brk?2.4:1)+(B.brk?1.2:0)}}
 // a bike that a friend rides on their own computer: only where it is, how fast and how it turns is known, the rest is worked out here
 const ZS={pos:new V(),vx:0,vz:0,y:0,slip:0};
 function carry(r,B){const a=B.net;ZS.pos.set(r.x,0,r.z);ZS.h=r.h;ZS.v=a.v;ZS.yaw=a.tr||0;ZS.roll=B.lean=a.rx??B.lean;ZS.pitch=0;return ZS}
 function follow(r,B,dt){const k=B.k,c=r.c,v=abs(S.v),yr=S.yaw||0,q=x=>1-exp(-dt*x),push=v>.4&&S.v-(B.v0??0)>-.6*dt;B.v0=S.v;B.t+=dt;B.on=min(1,B.on+dt*2.5);B.eff+=((push?.55:0)-B.eff)*q(3);B.foot+=((v<.4?1:0)-B.foot)*q(5);B.hard*=1-q(3);B.hard=B.hard||0;B.yr=yr;B.gee=0;B.skid=0;B.brk=0;B.Ls??=0;B.ps??=0;
  if(B.net?.rx==null||S!=ZS)B.lean=S!=ZS?S.roll:mix(B.lean,-atan(cl(yr*S.v,-9,9)/G)-.135*B.foot,q(8));B.bar=mix(B.bar,cl(atan(yr*c.wb/max(v,1.1)),-.7,.7),q(8));B.spf=(B.spf||0)+S.v*dt;B.spin+=S.v*dt;B.cad=mix(B.cad,push?min(v/c.R/k.gear,k.cad):0,q(9));B.cr=(B.cr+B.cad*dt)%TAU;
  if(S==ZS){S.roll=B.lean;r.body.rotation.x=B.lean}}
 // ---- lines, dents, dust
 function ground(r,B,dt){const c=r.c,cs=cos(S.h),sn=-sin(S.h),h=c.wb/2,F={x:S.pos.x+cs*h,z:S.pos.z+sn*h},A={x:S.pos.x-cs*h,z:S.pos.z-sn*h},T=E.tracks(),W=E.rides(),kd=E.kd,mud=E.mud,v=abs(S.v),e=c.bike=='ebike';if(!last||last.r!=r||hypot(A.x-last.A.x,A.z-last.A.z)>3){last={r,A,F,o:0};holes.clear();hx=1e9}
  potholes(T,cs,sn,mud.wet);if(last.A==A)return;
  const m=hypot(A.x-last.A.x,A.z-last.A.z);
  if(m>.10){const w=e?.15:.085,d=(e?.78:.62)+(e?.22:.38)*max(B.Ls,mud.wet);T.seg('va',last.A,A,w*(1+.5*B.skid),min(1,d+.3*B.skid));T.seg('vf',last.F,F,w*.9,d*.85);if(mud.wet>.3)for(const q of[A,F])mud.fling({x:q.x,y:.05,z:q.z},S.vx,S.vz,v*(e?1:.5),dt,.5);
   if(mud.dry>.05&&VELO.dust){const go=ss(v,1,e?11:5),L=B.Ls,load=B.eff*(e?.5:.12)+B.skid*1.1,o=((.35+1.3*go)*(.35+L)+load*.8+B.ps*1.2)*(e?1.5:1);last.o+=m*o*2.2;let n=0;while(last.o>1&&n++<4){last.o-=1;const s=n*.2*random(),k=(.10+.30*go+.22*L+.35*B.skid+.25*B.ps)*(.6+.8*random())*mud.dry;
     W?.wisp(A.x-cs*.08+(random()-.5)*.07,A.z-sn*.08+(random()-.5)*.07,S.vx*.28-cs*load*.8+(random()-.5)*.45,S.vz*.28-sn*load*.8+(random()-.5)*.45,k,.17+.22*go+.14*L+.12*random()+(e?.06:0));if(random()<.35)W?.wisp(F.x,F.z,S.vx*.2+(random()-.5)*.5,S.vz*.2+(random()-.5)*.5,k*.5,.15+.12*go)}
    // the same dust the cars stir up, a thin line of it: the fast bike in loose ground, or a locked wheel
    const a=cl((e?.50*go+.16*B.eff*ss(v,.5,4):.07*go)*(.25+1.1*L)+.30*B.skid*ss(v,1,5)+.16*B.ps*go,0,1)*mud.dry;if(a>.012&&kd)kd.wheel(last.A.x,last.A.z,A.x,A.z,S.vx,S.vz,a,e?.42:.34,min(dt,m/max(v,.5)))}
   last.A=A;last.F=F;last.n=1}
  // dug in: the back wheel slips and throws the loose stuff out behind it
  if(B.hard>.3&&B.go&&mud.dry>.05&&VELO.dust&&B.Ls>.3){last.s=(last.s||0)+dt*B.hard*B.eff*B.Ls*(7+26*B.ps);let n=0;while(last.s>1&&n++<4){last.s-=1;const u=.35+.5*random();W?.wisp(A.x-cs*.16+(random()-.5)*.10,A.z-sn*.16+(random()-.5)*.10,S.vx*.3-cs*(.5+.9*random())+(random()-.5)*.35,S.vz*.3-sn*(.5+.9*random())+(random()-.5)*.35,(.20+.38*B.ps)*(.6+.7*random())*mud.dry,.16+.17*u)}}
  if(B.hit&&v>1&&mud.dry>.05)for(const o of[1,2])if(B.hit&o){const q=o>1?A:F;q&&W?.wisp(q.x,q.z,S.vx*.3+(random()-.5)*.5,S.vz*.3+(random()-.5)*.5,(.16+.45*B.hk)*(.5+.6*B.Ls),.17+.16*B.hk)}}
 // ---- potholes. The ones around you are there before you can make them out: they fade in between 26 and 16 m away and then stay.
 // Places and sizes are those bounce.js gives every bike; of those, loose groups with empty ground between them, and a few more right in your way
 const CE=1.35,holes=new Map();let hx=1e9,hz=0;
 function potholes(T,cs,sn,wet){const x=S.pos.x,z=S.pos.z;if(abs(x-hx)+abs(z-hz)<.5)return;const first=hx>1e8;hx=x;hz=z;const now=shared.uTime.value,I=floor(x/CE),J=floor(z/CE);
  for(let a=-19;a<=19;a++)for(let b=-19;b<=19;b++){const d2=(a*a+b*b)*CE*CE;if(d2>660||!first&&d2<250)continue;const i=I+a,j=J+b,id=i*7919+j;if(holes.has(id))continue;const q=noiseAt(i*3+11,j*3+5),u=(i+.5)*CE-x,v=(j+.5)*CE-z,way=u*cs+v*sn>0&&abs(u*sn-v*cs)<.8,keep=.05+.40*ss(noiseAt(i*.13+7,j*.13+2),.50,.72)+(way?.067:0);if(noiseAt(i*5+3,j*7+29)>keep*thin(i*CE,j*CE))continue;
   const X=(i+.25+.5*noiseAt(i+5,j+33))*CE,Z=(j+.25+.5*noiseAt(i+47,j+2))*CE,g=groundAt(X,Z),p=ss(max(g[0],g[1]*.6),.22,.7);if(!p||q>.25+.75*p)continue;holes.set(id,{x:X,z:Z,l:.12+.17*noiseAt(i+71,j+9)**2,p,low:.030+.022*noiseAt(i+3,j+60),n:0,t:now})}
  for(const[id,h]of holes){const d=hypot(h.x-x,h.z-z);if(d>34){holes.delete(id);continue}if(wet)continue;if(h.n>6&&now-h.t>14){h.n=6;}const w=first?7:min(7,floor((27-d)/1.6));while(h.n<w){h.n++;h.t=now;T.dent(h.x,h.z,h.l,id,min(1,h.n*.22))}}}
 // how low a hole lets a wheel sink: in over the near edge, and the far edge stops it short. That corner is the knock
 function dip(x,z){const h=holes.get(floor(x/CE)*7919+floor(z/CE));if(!h)return 0;const s=hypot(x-h.x,z-h.z),l=h.l;if(s>l+.16)return 0;if(s>=l)return h.p*.007*sin((s-l)/.16*3.14);const e=l-s;return-h.p*min(e*e/.68,h.low)}
 // ---------------------------------------------------------------- sounds: tyres on the crust, a loose chain guard, a dry chain, the hub of the motor
 function setup(){const s=E.snd;if(!s?.c||!s.nb||snd)return snd;const c=s.c,G=(v,to)=>{const g=c.createGain();g.gain.value=v;g.connect(to);return g},F=(ty,f,q,to)=>{const b=c.createBiquadFilter();b.type=ty;b.frequency.value=f;b.Q.value=q;b.connect(to);return b},noise=()=>{const n=c.createBufferSource();n.buffer=s.nb;n.loop=true;n.start(0,random());return n};
  snd={c,m:s.m,g:G(0,s.m)};snd.f=F('bandpass',700,.6,snd.g);noise().connect(snd.f);snd.sg=G(0,s.m);noise().connect(F('lowpass',420,.5,snd.sg));snd.mg=G(0,s.m);snd.mf=F('bandpass',900,1.2,snd.mg);snd.o=[1,2.02,5].map((k,i)=>{const o=c.createOscillator();o.type=i?'sine':'triangle';o.connect(G([.7,.35,.12][i],snd.mf));o.start();return[o,k]});return snd}
 const ping=(list,len,vol,at=0,ty='sine')=>{const q=snd,t=q.c.currentTime+at;for(const[f,v,l]of list){const o=q.c.createOscillator(),g=q.c.createGain();o.type=ty;o.frequency.value=f;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v*vol,t+.002);g.gain.exponentialRampToValueAtTime(.0001,t+len*l);o.connect(g);g.connect(q.m);o.start(t);o.stop(t+len*l+.02)}},
  clack=(f,Q_,vol,len,at=0)=>{const q=snd,t=q.c.currentTime+at,n=q.c.createBufferSource(),b=q.c.createBiquadFilter(),g=q.c.createGain();n.buffer=E.snd.nb;b.type='bandpass';b.frequency.value=f;b.Q.value=Q_;g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.0001,t+len);n.connect(b);b.connect(g);g.connect(q.m);n.start(t,random()*1.5);n.stop(t+len+.02)};
 function sounds(r,B,dt){const q=setup();if(!q||q.c.state!='running'||!E.snd.on)return;B.Ls??=0;B.ps??=0;B.skid??=0;B.eff??=0;B.hard??=0;B.je??=0;const t=q.c.currentTime,s=(p,x,k=.06)=>p.setTargetAtTime(x,t,k),v=abs(S.v),e=r.c.bike=='ebike',L=B.Ls;
  s(q.g.gain,min(.10,v*(e?.0075:.013))*(.45+.8*L)+B.skid*.10*min(1,v/3));s(q.f.frequency,520+v*45-L*160);s(q.sg.gain,min(.14,(B.ps*.16+L*.05)*min(1,v*.8)),.08);
  const w=e?B.eff*(.02+.035*min(1,v/6)):0;s(q.mg.gain,w,.09);for(const[o,k]of q.o)s(o.frequency,(95+v*36)*k,.07);s(q.mf.frequency,500+v*90,.1);
  if(B.hit&&v>.8){const k=B.hk*min(1,v/3);E.snd.bump(k*(e?.35:.5),0);if(!e){clack(2300+random()*500,5,.16*k,.07);clack(980,3,.12*k,.09,.018);if(k>.35)ping([[1870,.03,1],[2960,.022,.7],[4210,.012,.5]],.16,k,.01);if(k>.5)clack(620,2.5,.16*k,.12,.05)}else clack(430,1.5,.10*k,.07)}
  // the crate and the chain guard never stop talking on rough ground
  if(!e&&v>1&&(B.rt=(B.rt||0)-dt*v*(.5+1.2*B.je))<0){B.rt=.35+random()*.9;clack(1500+random()*1800,6,.020+.03*random(),.035)}
  if(!e&&B.eff>.3&&B.cad>.4){const n=floor((B.cr+.8)/TAU*2+40);if(n!=B.sq_){B.sq_=n;ping([[n%2?1480:1390,.5,1],[n%2?2975:2790,.18,.7]],.11,.018+.016*B.hard)}}
  if(e&&!B.go&&v>.6){B.fw=(B.fw||0)+v*dt*5;if(B.fw>1){B.fw%=1;clack(3600,9,.022,.012)}}}
 function bell(){const r=E.rig(),q=setup();if(!r?.bike||!q||q.c.state!='running'||!E.snd.on)return;const t=q.c.currentTime;if(t<ring)return;ring=t+.25;if(r.c.bike=='beater')for(const[a,k]of[[0,1],[.13,.8]])ping([[2217,.10,1],[2235,.06,1],[5960,.045,.45],[9100,.018,.2]],1.5,k,a);else for(const a of[0,.17])ping([[740,.055,1],[1110,.04,1],[1480,.03,.8]],.16,1,a,'square');r.bike.ding=1}
 const quiet=()=>{if(!snd)return;const r=E.rig();if(r?.bike&&E.state.mode=='drive')return;for(const g of[snd.g,snd.sg,snd.mg])g.gain.setTargetAtTime(0,snd.c.currentTime,.1)};
 // ---------------------------------------------------------------- the person on it. Everything is worked out from where the saddle, the grips and the pedals are right now
 // places on the bike, seen from the spot on the ground below it, before it leans over
 const at_=(o,out)=>{o.getWorldPosition(out);out.x-=S.pos.x;out.z-=S.pos.z;const c=cos(S.h),s=sin(S.h),x=out.x*c-out.z*s,z=out.x*s+out.z*c,a=-S.roll,ca=cos(a),sa=sin(a);return out.set(x,out.y*ca-z*sa,out.y*sa+z*ca)};
 let qs,jp;const P={at:new V(),h:new V(),g:new V(),d:new V(),p:new V(),e:new V()};
 const LOOK={beater:['hat','bare','afro'],ebike:['coat','vest','furhat']};
 function pose(F,r,B,dt,slot,hero){const by=r.by,e=r.c.bike=='ebike',ids=F.H.people.map(p=>p.id),pi=B.pi??=max(0,ids.indexOf(LOOK[r.c.bike].find(i=>ids.includes(i)))),p=hero?hero.p:F.H.people[pi],RE=p._r||(p._r=p.rest.map(a=>new V(...a)));qs=qs||Array.from({length:NB},()=>new Q());jp=jp||Array.from({length:NB},()=>new V());
  const sad=at_(by.saddle,P.at),up=B.hard,t=B.t,lg=RE[17].y-RE[19].y,foot=B.foot,cr=B.cr;
  // hips: on the saddle, rocking a little from side to side; off it when it gets hard, and a hand's width up over a hole
  const hip=RE[0].y-RE[17].y+.085,lag=cl(B.sg-((B.b[0]+B.b[2])/2+(B.b[2]-B.b[0])*-.22),-.05,.06),crouch=e?ss(abs(S.v),5,12):0;
  sad.x+=.02+up*.20;sad.y+=hip+up*.13+lag*1.1+.004*sin(t*1.9);sad.z+=sin(cr)*(.010*B.eff+.045*up)-foot*.02;
  const ld=.05,ben=(e?.10+.16*crouch:.07)+.05*B.eff+.30*up-cl(B.gee*.02,-.06,.10)*-1,nod=cl(B.nod*1.5,-.14,.16),rl=sin(cr)*(.02*B.eff+.07*up),tw=cl(-B.bar*.35,-.3,.3);
  const T=(a,y=0,x=0)=>new Q().setFromAxisAngle(Z,-a).multiply(new Q().setFromAxisAngle(Y,-y)).multiply(new Q().setFromAxisAngle(X,x));
  const turn_=cl(B.look=mix(B.look||0,cl(B.yr*.55,-.7,.7)+(foot>.6?sin(t*.37)*.5*ss(sin(t*.21),0,.5):0),1-exp(-dt*3.5)),-.9,.9),unroll=-S.roll*.65;
  // the upper body: bends forward until both hands reach the bar with the elbows still a little bent
  const arm=RE[7].distanceTo(RE[8])+RE[8].distanceTo(RE[9]),gl=at_(by.grip_L,new V()),gr_=at_(by.grip_R,new V());
  const torso=b=>{qs[0].copy(T(b*.5-.02,0,rl));qs[1].copy(T(b*.85+nod*.3,tw*.2,rl*.3));qs[2].copy(T(b*1.15+nod*.6,tw*.5,-rl*.4));qs[3].copy(T(b*1.25+nod*.9,tw*.7,-rl*.5));
   qs[4].copy(T(b*.6+nod*.7,-turn_*.5,unroll*.5));qs[5].copy(T(.02+b*.12+crouch*.05+nod*.6,-turn_,unroll));
   for(const s of[L_,R_]){qs[s.cla].copy(qs[3]);for(const n of['up','lo','ha','th','ca','fo'])qs[s[n]].identity()}F.fk(RE,qs,sad,jp);
   return max(jp[7].distanceTo(gl),jp[14].distanceTo(gr_))-.05-arm*(up>.5?.90:.93)};
  let b_=ben+(B.add||0),far=torso(b_);for(let i=0;i<5&&(far>.002||far<-.004&&b_>ben+.002);i++){b_=max(ben,b_+far*1.9);far=torso(b_)}B.add=b_-ben;
  const GR=hero?hero.gr:(F.gr||F.hold(pi)&&F.gr)[pi];
  for(const s of[L_,R_]){const n=s===L_?'L':'R',m=s.s,G=GR[s===L_?0:1];
   // hand: the curled fingers go round the grip, the palm lies on top of it. It follows the forearm as far as the grip allows, so that the wrist stays nearly straight
   const g=at_(by['grip_'+n],P.g),d=at_(by['grip_'+n+'b'],P.d).sub(g).normalize(),pole=new V(-.55-.3*up,-.95,(.50+.3*up)*m),hand=new Q();g.addScaledVector(d,.014);
   const a=m1.makeBasis(G.f,G.n,t3.crossVectors(G.f,G.n)),q=q1.setFromRotationMatrix(a).invert().clone(),kx=G.kx??G.len*.48,ky=G.ky??G.y0+.0265;P.p.copy(g).y+=.06;
   for(let i=0;i<3;i++){F.limb(RE,qs,jp,s,s.up,s.lo,s.ha,P.p,pole);const fa=t3.subVectors(jp[s.ha],jp[s.lo]).normalize();
    t1.copy(fa);t1.y-=.30-.30*abs(d.x);t1.z+=m*abs(d.x);t1.addScaledVector(d,-t1.dot(d)).normalize();t2.crossVectors(d,t1).normalize();if(t2.y>0)t2.negate(); // t1: along the fingers, t2: out of the palm, down
    // a little askew on the grip, toward the forearm
    t1.addScaledVector(d,cl(fa.dot(d),-1,1)*(.38+.32*abs(d.x))).normalize();P.e.crossVectors(t1,t2);hand.setFromRotationMatrix(m1.makeBasis(t1,t2,P.e)).multiply(q);
    P.h.copy(G.f).multiplyScalar(kx).addScaledVector(G.n,ky).addScaledVector(t3.crossVectors(G.f,G.n),G.kz||0).applyQuaternion(hand);P.p.copy(g).sub(P.h)}
   F.limb(RE,qs,jp,s,s.up,s.lo,s.ha,P.p,pole);
   // half of the turn of the hand is in the forearm
   {const ax=new V().subVectors(RE[s.ha],RE[s.lo]).normalize(),rel=qs[s.lo].clone().invert().multiply(hand),k=rel.x*ax.x+rel.y*ax.y+rel.z*ax.z,tw_=new Q(ax.x*k,ax.y*k,ax.z*k,rel.w).normalize();qs[s.lo].multiply(new Q().slerp(tw_,.55))}qs[s.ha].copy(hand);
   // foot: ball on the pedal, heel a little lower at the bottom. The left one goes to the ground when you stop
   const ped=at_(by['ped_'+n],P.g),w=cr+(m>0?0:PI),an=RE[s.fo].y,to=P.p.set(ped.x-.095,ped.y+an+.022,ped.z+.004*m),fq=.10*cos(w+.6)*B.eff+.06;
   const dn=s===L_?foot*ss(B.on,0,1):0;let gr=0;if(dn>.001){const z=-(.27+.02*sin(t)),ca=cos(-S.roll),sa=sin(-S.roll),y=an;t3.set(sad.x+.17,y*ca-z*sa,y*sa+z*ca);to.lerp(t3,ss(dn,0,1));to.y+=.09*sin(PI*dn)*(dn<.98?1:0);gr=dn}
   F.limb(RE,qs,jp,s,s.th,s.ca,s.fo,to,new V(1,.25,(.16+.05*gr)*m));qs[s.fo].copy(T(mix(fq,0,gr),-.10*m,gr?-S.roll*gr:0))}
  B.ding=0;const row=F.base+slot;if(hero)hero.put(RE,qs,jp);else{F.write(row,RE,qs,jp);F.touched=1}
  // where the eyes are, for the view from the saddle
  const ey=P.e.set(.15,.095,0).applyQuaternion(qs[5]).add(jp[5]);{const a=S.roll,y=ey.y*cos(a)-ey.z*sin(a),z=ey.y*sin(a)+ey.z*cos(a);t3.copy(gl).add(gr_).multiplyScalar(.5);B.dip=mix(B.dip??.4,cl(atan2(ey.y-t3.y,max(.05,t3.x-ey.x))-(e?.54:.58),.26,.52),1-exp(-dt*3));B.eye.set(ey.x-(e?.14:.20),y+(e?.02:.05),z);B.seen=1}return row}
 const body={x:0,y:0,z:0,h:0,lean:0,s:1,seed:.37,r0:0,r1:0,w:0,fade:1,lit:0,g:[1,.5,.15],m1:0,g2:[.2,.5,1],m2:0,tint:[1,1,1],glow:0};
 const ev=new V(),ready=F=>F.mesh&&F.base&&F.mesh.flat().length>=F.H.people.length*3;
 function rider(F,e,dt){if(!VELO.rider||!ready(F))return;const rigs=E.rigs(),me=E.rig();VELO.hero?.begin();let n=0;for(const i in rigs){const r=rigs[i],B=r.bike;if(!B||B.was=='parked'||!(r.root.visible||r.lit))continue;const own=r==me;if(own?E.state.mode!='drive':!B.net)continue;S=own?mine:carry(r,B);const d=hypot(S.pos.x-e.cam.x,S.pos.z-e.cam.z);if(own||d<400){const he=own?VELO.hero?.cur:null,row=pose(F,r,B,dt,own?SLOT:SLOT-++n,he);if(he)he.show(S,B,e,ss(B.on,0,.9),eye(ev),E.state.view==3&&!E.tour());else F.add(Object.assign(own?body:{...body},{pi:B.pi,x:S.pos.x,y:0,z:S.pos.z,h:S.h,lean:S.roll,r0:row,r1:own&&E.state.view==3&&!E.tour()&&eye(ev).distanceTo(e.cam)<.42?-2:-1,fade:ss(B.on,0,.9)}),d)}S=mine}VELO.hero?.end()}
 // the view from the saddle: the head takes the worst out of the bumps
 {const h=E.snd.horn?.bind(E.snd);if(h)E.snd.horn=()=>E.rig()?.bike?bell():h()}
 function eye(out){const B=E.rig().bike;if(!B.seen){out.set(-.05,1.55,0).applyMatrix4(E.rig().body.matrixWorld)}else{const c=cos(mine.h),s=sin(mine.h),e=B.eye;out.set(mine.pos.x+e.x*c+e.z*s,e.y,mine.pos.z-e.x*s+e.z*c)}return out}
 const look=()=>Math.tan(E.rig().bike.dip??.4);
 // ---- the button for the string of lights
 // ---- how each bike looks. Yours: your LEDs. A friend's: what their page says. The eyes: on one e-bike in three, dealt again when you come back to it, and only one on the whole playa
 const GR=.0535,SURE=new URLSearchParams(location.search).get('eyes');let miss=0;const deal=()=>{const y=SURE!=null?SURE!='0':Math.random()<1/3||miss>1;miss=y?0:miss+1;return y};
 VELO.code=r=>r?.bike?(LED[r.c.bike]?.value||0)+(r.goog?'g':''):'0';
 function looks(dt){const rigs=E.rigs(),me=E.rig();for(const i in rigs){const r=rigs[i],b=r.bike&&r.c.bike;if(!b)continue;const L=E.look?.(+i),own=LED[b];r.led=L!=null?min(MODES.length-1,parseInt(L)||0):own?own.value:0;if(r.uLed&&r.uLed!=own)r.uLed.value=r.led;
  const g=r.by.eyes;if(!g)continue;const d=Math.hypot(r.x-me.x,r.z-me.z);if(L!=null)r.goog=L.includes('g');else{if(r.goog==null||r.re&&d>45){r.goog=!E.eyed?.()&&deal();r.re=0}if(r.goog&&E.eyed?.(r==me))r.goog=false}if(r==me)r.sat=1;else if(r.sat){r.sat=0;r.re=1}
  g.visible=!!r.goog&&!E.full?.(+i);if(g.visible&&dt>0&&(r==me||r.root.visible))roll(r,g,min(dt,.05))}}
 // each pupil is a loose disc in a round dish: it falls, slides and knocks against the rim as the bike shakes
 const e1=new V(),e2=new V(),e3=new V(),eq=new Q();
 function roll(r,g,dt){r.pup??=['pup_L','pup_R'].map((n,k)=>{const o=r.by[n];return{o,p:o.position.clone(),u:Y.clone().applyQuaternion(o.quaternion),s:Z.clone().applyQuaternion(o.quaternion),a:(k?.5:-.35)*GR,b:-GR*.8,va:0,vb:0,w:new V(),v:new V(),f:new V(),ok:0}});g.updateWorldMatrix(true,false);g.getWorldQuaternion(eq);
  for(const e of r.pup){e1.copy(e.p).applyMatrix4(g.matrixWorld);if(e.ok&&e1.distanceTo(e.w)<2){e2.subVectors(e1,e.w).divideScalar(dt);if(e.ok>1)e.f.lerp(e3.subVectors(e2,e.v).divideScalar(dt).clampLength(0,70),1-exp(-dt*45));e.v.copy(e2);e.ok=2}else{e.ok=1;e.f.set(0,0,0)}e.w.copy(e1);
   e3.set(0,-G,0).sub(e.f);const fb=e3.dot(e1.copy(e.u).applyQuaternion(eq))*.75,fa=e3.dot(e2.copy(e.s).applyQuaternion(eq))*.75,h=dt/4;
   for(let k=0;k<4;k++){e.va+=fa*h;e.vb+=fb*h;const q=exp(-h*1.1);e.va*=q;e.vb*=q;e.a+=e.va*h;e.b+=e.vb*h;const R=Math.hypot(e.a,e.b);if(R>GR){const x=e.a/R,y=e.b/R,n=e.va*x+e.vb*y;e.a=x*GR;e.b=y*GR;if(n>0){const j=n>.12?1.42:1;e.va-=n*x*j;e.vb-=n*y*j;const t=exp(-h*2.2);e.va*=t;e.vb*=t}}}
   e.o.position.copy(e.p).addScaledVector(e.u,e.b).addScaledVector(e.s,e.a);e.o.updateMatrixWorld(true)}}
 let but=null,butOf='';try{for(const k in LED)LED[k].value=max(0,MODES.indexOf(localStorage.getItem('leds-'+k)))}catch{}
 function leds(n){const b=E.rig()?.bike&&E.rig().c.bike;if(!LED[b])return;const u=LED[b];u.value=n??(u.value+1)%MODES.length;try{localStorage.setItem('leds-'+b,MODES[u.value])}catch{}lampsOn(b);const q=setup();if(n==null&&q&&q.c.state=='running'&&E.snd.on){clack(2300,5,.14,.02);clack(1300,4,.10,.03,.045)}}
 const lampsOn=b=>{if(!but)return;const c=lamps(b,LED[b].value);but.style.setProperty('--l1',c[0]);but.style.setProperty('--l2',c[1]);but.title=MODES[LED[b].value]};
 function ledButton(){const acts=document.querySelector('#hud .acts'),b=E.rig()?.bike&&E.state.mode=='drive'&&!E.along()?E.rig().c.bike:'';if(!acts||b==butOf)return;butOf=b;
  if(!but){but=document.createElement('button');but.type='button';but.className='alt leds';but.id='leds';but.textContent='LEDs';acts.append(but);const dn=()=>{but.classList.add('down');setTimeout(()=>but.classList.remove('down'),190)};but.addEventListener('click',()=>{dn();leds();but.blur()});addEventListener('keydown',e=>{if(e.code=='KeyB'&&!e.repeat&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&butOf&&!e.target.matches?.('input,textarea,select,dialog *')){dn();leds()}})}
  but.hidden=!b;if(b){VELO.hero?.pick();window.__dress?.(but,'leds','LEDs',b=='beater'?2:4,'B');lampsOn(b)}}
 // what the lights throw on the rider and on the ground around the bike
 function shine(){const rigs=E.rigs(),me=E.rig(),L=VELO.lights;for(const i in rigs){const r=rigs[i],b=r.bike&&r.c.bike;if(!b)continue;const m=r.led||0;if(!m){if(r.ledOn){r.ledOn=0;r.und=r.tint=undefined;const q=r.c.rig;r.uKC?.value.set(q.neck[0]);if(r==me&&L)for(const k in L)L[k].color.set(q[k][0])}continue}
   const t=shared.uTime.value,g=glowOf(m,t,0),h=glowOf(m,t,1),v=g.map((x,k)=>(x+h[k])/2),w=Math.hypot(...r.c.under)*1.15/max(.3,Math.hypot(...v));r.ledOn=1;r.und=v.map(x=>x*w);r.tint=v;r.uKC?.value.setRGB(...v.map(x=>.25+x*.75));
   if(r==me&&L){L.a.color.setRGB(...h);L.b.color.setRGB(...(b=='ebike'?g.map(x=>x*.5):g));L.c.color.setRGB(...h);L.d.color.setRGB(...g);L.neck.color.setRGB(...v.map(x=>.45+x*.55))}}}
 return{look:()=>look(),leds,ride,frame(dt){frame(dt);looks(dt);aria();quiet();ledButton();shine()},rider,bell,act,HI,eye,VELO,get now(){return cur&&cur.bike}}}
