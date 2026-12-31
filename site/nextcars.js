// The next wave of cars. One file for all of them: what glows, how, how dusty, and the colours their lamps follow.
import * as THREE from 'three';
// ---------------------------------------------------------------- Walter the Bus: colour runs through the light lines and over the paint beside them, as in the night photos
const WAL_DEFS=`vec3 wh(float h){return clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);}
vec3 walK(vec3 p){vec3 c=wh(.20+.21*p.y+.068*p.x-uTime*.035);return c*c*.97+.012;}
// how much light the lines throw on the paint: belt and V, arches, sill
float walL(vec3 p){float z=min(abs(p.z)/1.2,1.),v=p.x>4.?1.10+1.46*(1.-pow(1.-z,1.7)):2.57,d=abs(p.y-v)*(p.x>4.?.72:1.);float a=min(abs(length(p.xy-vec2(2.35,.62))-.86),abs(length((p.xy-vec2(-2.47,.55))*vec2(1.,1.35))-.84));
 return p.y>2.75?.30:exp(-d*3.)+.45*exp(-a*5.)+.35*exp(-abs(p.y-.6)*5.)+.035;}`;
const lit=`e=emissiveK>.002?walK(vEP)*walL(vEP)*diffuseColor.rgb*emissiveK*mix(.4,1.,vEC.g):vec3(0.);`;
export const N2=/^(wal(body|blue|alu|led|lamp|amb)|rhi(led|lamp)|mar(hide|face|fib|rust|lamp|red)|cup(wire|fur|pile)|ser(blk|blks|poly|slit|lens|eye|ext|gem))$/;
// ---------------------------------------------------------------- the Serpent Twins: colours run down the bodies, as in the makers' night photos
const SER_DEFS='vec3 sh(float h){vec3 c=clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);return c*c*(3.-2.*c);}';
export const N2_DEFS=nm=>/^wal/.test(nm)?WAL_DEFS:/^ser/.test(nm)?SER_DEFS:'';
export const N2_GLOW={walbody:lit,walblue:lit,walalu:lit,
 // Maria del Camino: white and pink light inside the body leaks out through the drilled holes, red under the frame
 marhide:`if(!gl_FrontFacing)diffuseColor.rgb=vec3(.035,.032,.032);e=gl_FrontFacing?vec3(0.):mix(vec3(1.,.34,.40),vec3(1.,.80,.78),vEC.g)*emissiveK*(.50+.35*uBeat);`,marfib:`float nt=smoothstep(0.,.3,emissiveK);e=vec3(1.,.27,.40)*emissiveK*(.12+.88*vEC.g)*(.8+.3*uBeat);diffuseColor.rgb*=1.-.7*nt;`,
 marrust:`e=diffuseColor.rgb*vec3(1.,.07,.08)*emissiveK*smoothstep(.95,1.6,vEP.y);`,
 walled:`{float w=step(4.55,vEP.x)*step(abs(vEP.z),.36)*step(1.88,vEP.y)*step(vEP.y,2.56);vec3 k=walK(vEP);e=mix(k,vec3(1.,.80,.58)*1.5,w)*emissiveK*(1.+uBeat*.35);}`};
N2_GLOW.marface=N2_GLOW.marhide;
Object.assign(N2_GLOW,{
 // white barrels: the plastic itself lights up, a band of rainbow slides from head to tail
 serpoly:`{float q=vEU.x*2.6-uTime*.11+.035*sin(vEU.y*12.566+uTime*.7);vec3 c=mix(sh(q),vec3(1.),.16+.16*sin(vEU.x*9.-uTime*.5));e=c*emissiveK*(.62+.30*sin(vEU.x*21.-uTime*1.3))*(1.+uBeat*.5);diffuseColor.rgb*=1.-.75*smoothstep(0.,.25,emissiveK);}`,
 // black barrels: light through the slits under the scales, embers and blue
 serslit:`{float w=smoothstep(-.35,.35,sin(vEP.x*1.7+vEP.z*.9+uTime*.9));e=mix(vec3(.10,.16,1.),vec3(1.,.20,.03),w)*emissiveK*(.55+.45*sin(vEP.x*5.+uTime*2.6))*(1.+uBeat*.9);}`,
 serlens:`e=vEC*vec3(.92,.90,1.12)*emissiveK;`,
 // eyes: mottled glass with a slit
 sereye:`{vec2 p=(vEU-.5)*2.;float s=1.-smoothstep(.0,.07,abs(p.x)-.15*(1.-p.y*p.y*.85)),d=length(p),n=.5+.5*sin(p.x*41.+sin(p.y*37.)*2.)*sin(p.y*43.);vec3 g=vEC*(.72+.5*n)*(1.-.55*smoothstep(.55,1.,d));vec3 k=mix(vec3(.10,.30,.10),vec3(.62,.72,.95),smoothstep(.2,.8,.5+.5*sin(p.y*3.+uTime*.6)));diffuseColor.rgb=mix(g,k,s*.85);e=mix(g*1.3,k*1.5,s)*emissiveK;}`,
 // the scooped tips of the fan, lit from under the flutes
 serext:`e=vec3(.60,.52,1.)*emissiveK*pow(1.-clamp(vEU.x,0.,1.),1.5)*(.8+.2*sin(uTime*1.1+vEP.y*4.));`,
 sergem:`e=sh(uTime*.07+vEP.y)*emissiveK;`});
export const N2_EMIT={walbody:1,walblue:1,walalu:1,walled:1,wallamp:1,walamb:1,rhiled:1,rhilamp:1,marhide:1,marface:1,marfib:1,marrust:1,marlamp:1,marred:1,cupwire:1,serpoly:1,serslit:1,serlens:1,sereye:1,serext:1,sergem:1};
export const N2_DUST={walbody:.42,walblue:.42,walalu:.42,walgrey:.5,wallens:.3,walled:0,wallamp:.12,walamb:.1,bam:.45,flag:.3,flagy:.3,flagd:.3,rhihide:.22,rhihead:.22,rhimesh:.4,rhisteel:.4,rhilamp:.12,rhiled:.05,marhide:.30,marface:.30,marfib:.25,marrust:.34,marroof:.3,marlug:.5,mardust:.6,marpnt:.4,markit:.3,marlamp:.12,marred:.15,cuptin:.3,cupvin:.09,cuppile:.2,cupfur:.11,cupcloth:.16,cupface:.05,cupwire:0,serblk:.07,serblks:.08,sersil:.13,sersils:.15,serpoly:.14,serslit:0,serlens:.06,sereye:.02,serext:.12,sergem:0};
export function n2Mat(m,nm){if(N2_GLOW[nm])m.emissive.set(1,1,1);if(nm=='walled'||nm=='rhiled'){m.vertexColors=false;m.userData.noCast=true}if(nm=='walbody'||nm=='walblue')m.color.multiplyScalar(1.25);if(nm=='marhide'||nm=='marface'){m.color.multiplyScalar(1.4);m.side=THREE.DoubleSide;m.shadowSide=THREE.BackSide;m.alphaToCoverage=true;m.alphaTest=0;m.transparent=false;m.forceSinglePass=true}}
// ---------------------------------------------------------------- colours for the lamps and the glow on the dust, once a frame
const hu=h=>[0,.667,.333].map(o=>{const c=Math.min(1,Math.max(0,Math.abs((((h+o)%1+1)%1)*6-3)-1));return c*c*.94+.03}),walC=(x,y,t)=>hu(.20+.21*y+.068*x-t*.035),mx=(a,b,k)=>a.map((x,i)=>x+(b[i]-x)*k);
// ---------------------------------------------------------------- Maria del Camino: the arm lifts, the car tips up on its tail, and the track pads run round
const AX=new THREE.Vector3(0,0,1),A0=[.73,.72],PC=[-2.10,1.48],E0=Math.atan2(PC[1]-A0[1],A0[0]-PC[0]),AL=Math.hypot(PC[1]-A0[1],A0[0]-PC[0]),E1=.536,ez=(x,a,b)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
const TX=.97,TR=.265,ZT=.295,PER=4*TX+2*Math.PI*TR,RUN=2*TX,ARC=Math.PI*TR,sag=x=>.018*Math.sin(Math.PI*Math.min(1,Math.max(0,(x+TX)/RUN)));
function at(q){q=((q%PER)+PER)%PER;if(q<RUN)return[TX-q,ZT-TR,0,-1];if(q<RUN+ARC){const t=(q-RUN)/TR;return[-TX-Math.sin(t)*TR,ZT-Math.cos(t)*TR,-Math.sin(t),-Math.cos(t)]}if(q<2*RUN+ARC){const x=-TX+q-RUN-ARC;return[x,ZT+TR-sag(x),0,1]}const t=(q-2*RUN-ARC)/TR;return[TX+Math.sin(t)*TR,ZT+Math.cos(t)*TR,Math.sin(t),Math.cos(t)]}
function pads(o){ // each pad keeps its place on the belt: q along it, h away from it
 const g=o.geometry=o.geometry.clone(),P=g.attributes.position,N=g.attributes.normal,n=P.count,v=new THREE.Vector3(),nm=new THREE.Matrix3().getNormalMatrix(o.matrix),D=[];const fp=new THREE.BufferAttribute(new Float32Array(n*3),3),fn=new THREE.BufferAttribute(new Float32Array(n*3),3),NL=34;
 const C=[];for(let i=0;i<NL;i++)C.push(at(PER*i/NL));
 for(let i=0;i<n;i++){v.fromBufferAttribute(P,i).applyMatrix4(o.matrix);let b=0,bd=9;C.forEach((c,k)=>{const d=Math.hypot(v.x-c[0]-c[2]*.014,v.y-c[1]-c[3]*.014);if(d<bd)bd=d,b=k});const c=C[b],dx=v.x-c[0],dy=v.y-c[1],tx=c[3],ty=-c[2],z=v.z;v.fromBufferAttribute(N,i).applyMatrix3(nm).normalize();D.push([PER*b/NL,dx*tx+dy*ty,dx*c[2]+dy*c[3],z,v.x*tx+v.y*ty,v.x*c[2]+v.y*c[3],v.z])}
 g.setAttribute('position',fp);g.setAttribute('normal',fn);o.position.set(0,0,0);o.quaternion.identity();o.scale.set(1,1,1);o.updateMatrix();g.boundingSphere=new THREE.Sphere(new THREE.Vector3(0,ZT,D[0][3]),2);
 return s=>{const M={};for(let i=0;i<n;i++){const d=D[i],c=M[d[0]]||(M[d[0]]=at(d[0]+s)),tx=c[3],ty=-c[2];fp.setXYZ(i,c[0]+tx*d[1]+c[2]*d[2],c[1]+ty*d[1]+c[3]*d[2],d[3]);fn.setXYZ(i,tx*d[4]+c[2]*d[5],ty*d[4]+c[3]*d[5],d[6])}fp.needsUpdate=fn.needsUpdate=true}}
const mp=new THREE.Vector3();
// ---------------------------------------------------------------- soft shade on the ground under followers, which move on their own and so cannot share the shade of the first car
let shg,shm;function shade(o,l,w,x=0,k=.8){shg=shg||new THREE.PlaneGeometry(2,2).rotateX(-Math.PI/2);
 shm=shm||new THREE.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,toneMapped:false,blending:THREE.CustomBlending,blendSrc:THREE.ZeroFactor,blendDst:THREE.SrcColorFactor,blendEquation:THREE.AddEquation,
  vertexShader:'varying vec2 v;varying float d;void main(){v=position.xz;vec4 p=modelViewMatrix*vec4(position,1.);d=-p.z;gl_Position=projectionMatrix*p;}',
  fragmentShader:'varying vec2 v;varying float d;void main(){float r=length(v),a=.86*(1.-smoothstep(.34,.62,r))+.34*pow(1.-smoothstep(.3,1.,r),1.6);a=min(a,.92)*exp(-d*.006);gl_FragColor=vec4(mix(vec3(1.),vec3(.07,.075,.09),a),1.);}'});
 const m=new THREE.Mesh(shg,shm);m.name='fx';m.scale.set(l,1,w);m.position.set(x,.014,0);m.renderOrder=1;o.add(m);return m}
// the part of a light version that belongs to the first car: only that is measured for its shade
export function n2Shape(c,g){const b=c.solo;if(!b)return g;const P=g.attributes.position,I=g.index,v=new THREE.Vector3(),o=[],n=I?I.count:P.count;for(let i=0;i<n;i+=3){const t=[];let ok=true;for(let j=0;j<3;j++){v.fromBufferAttribute(P,I?I.getX(i+j):i+j);if(v.x<b[0]||v.x>b[1]||v.z<b[2]||v.z>b[3])ok=false;t.push(v.x,v.y,v.z)}if(ok)o.push(...t)}
 const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(o,3));return q}
// ---------------------------------------------------------------- Cupcake cars: five friends follow the first one like ducklings, each behind the one before, and give each other room
const CGAP=2.0,CMIN=1.58;
function cupTick(t,r){const M=r.root.matrixWorld.elements,x=M[12],z=M[14],hx=M[0],hz=M[2];let c=r.cup;
 if(!c){c=r.cup={t,n:[],P:null};for(let i=1;i<6;i++){const o=r.by['cup_'+i];if(o){r.root.add(o);o.userData.shade='cupcake';c.n.push(o)}}r.loose=c.n}
 const dt=Math.min(.1,Math.max(1e-4,t-c.t));c.t=t;let P=c.P;
 if(!P||Math.hypot(x-P[0].x,z-P[0].z)>4){P=c.P=[{x,z}];c.n.forEach((o,i)=>{const l=-1.9*(i+1),s=(i%2?-.5:.5);P.push({x:x+hx*l-hz*s,z:z+hz*l+hx*s,h:Math.atan2(-hz,hx),v:0})})}
 P[0].x=x;P[0].z=z;const O=P.map(p=>[p.x,p.z]);
 for(let i=1;i<P.length;i++){const p=P[i],q=P[i-1],dx=p.x-q.x,dz=p.z-q.z,d=Math.hypot(dx,dz)||1;if(d>CGAP){const k=(d-CGAP)/d*Math.min(1,dt*9);p.x-=dx*k;p.z-=dz*k}}
 for(let e=0;e<4;e++)for(let i=1;i<P.length;i++)for(let j=0;j<i;j++){const a=P[i],b=P[j],dx=a.x-b.x,dz=a.z-b.z,d=Math.hypot(dx,dz)||.01;if(d<CMIN){const k=(CMIN-d)/d*(j?.5:1);a.x+=dx*k;a.z+=dz*k;if(j){b.x-=dx*k;b.z-=dz*k}}}
 c.n.forEach((o,i)=>{const p=P[i+1],q=P[i],vx=p.x-O[i+1][0],vz=p.z-O[i+1][1];p.v+=(Math.hypot(vx,vz)/dt-p.v)*Math.min(1,dt*5);const w=Math.atan2(-(q.z-p.z),q.x-p.x),e=Math.atan2(Math.sin(w-p.h),Math.cos(w-p.h));p.h+=e*Math.min(1,dt*3*Math.min(1,p.v));
  const k=Math.min(1,p.v/6),dx=p.x-x,dz=p.z-z;o.position.set(dx*M[0]+dz*M[2],k*.012*Math.abs(Math.sin(t*(7+i*.6)+i*2)),dx*M[8]+dz*M[10]);
  o.rotation.set(k*.018*Math.sin(t*(5+i*.7)+i*1.7),p.h-Math.atan2(-hz,hx),k*.022*Math.sin(t*(6.1+i*.5)+i),'YXZ')})}
// ---------------------------------------------------------------- the Serpent Twins: every barrel rolls along the path its own head took; the white one keeps the black one company
const SN=10,S0=1.57,SD=1.18,SL=.98,SMAX=19,SLAT=2.7;
function trail(x,z,hx,hz,wob){const P=[];for(let d=SMAX;d>=0;d-=.15){const w=wob*Math.sin(d*.52)*Math.min(1,d/4);P.push([x-hx*d-hz*w,z-hz*d+hx*w])}return P}
// adds the new place of the back wheels, and takes the path back up when the car reverses
function lay(P,x,z,hx,hz){while(P.length>2){const e=P[P.length-1];if((e[0]-x)*hx+(e[1]-z)*hz>.02)P.pop();else break}const e=P[P.length-1];if(Math.hypot(x-e[0],z-e[1])>.15)P.push([x,z]);if(P.length>220)P.splice(0,P.length-200)}
// places at the given distances behind (x,z), straight on past the end of the path
function along(P,x,z,D){const o=[];let i=P.length-1,a=[x,z],b=P[i],l=Math.hypot(a[0]-b[0],a[1]-b[1]),s=0;for(const d of D){while(s+l<d&&i>0){s+=l;a=b;b=P[--i];l=Math.hypot(a[0]-b[0],a[1]-b[1])}const k=l>1e-5?(d-s)/l:0;o.push([a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k])}return o}
const SDI=[];for(let i=0;i<SN;i++)SDI.push(S0+SD*i-SL,S0+SD*i); // hitch, axle, hitch, axle
export function serStep(c,x,z,h,dt){ // all in world metres; h turns from +x towards -z. Returns nothing, moves c.w (the white head) and c.a, c.b (hitches and axles)
 const hx=Math.cos(h),hz=-Math.sin(h),bx=x-hx*.54,bz=z-hz*.54;let W=c.w;
 if(!W||Math.hypot(x-c.x,z-c.z)>4){c.w=W={x:x-hx*.6+hz*SLAT,z:z-hz*.6-hx*SLAT,h,v:0};c.A=trail(bx,bz,hx,hz,.45);c.B=trail(W.x-hx*.54,W.z-hz*.54,hx,hz,.45);c.x=x;c.z=z;c.v=0}
 const v=((x-c.x)*hx+(z-c.z)*hz)/dt;c.v+=(v-c.v)*Math.min(1,dt*6);c.x=x;c.z=z;lay(c.A,bx,bz,hx,hz);
 // which side of the black one it is on: it stays there
 const lx=hz,lz=-hx,lat=(W.x-x)*lx+(W.z-z)*lz,sd=lat>=0?1:-1,tx=x-hx*.6+lx*SLAT*sd,tz=z-hz*.6+lz*SLAT*sd;let wx=Math.cos(W.h),wz=-Math.sin(W.h);
 const e=(tx-W.x)*wx+(tz-W.z)*wz,far=Math.hypot(tx-W.x,tz-W.z);let go=Math.max(0,Math.min(Math.max(0,c.v)+7,c.v+e*1.3));if(c.v<.25&&far<1.1)go=0;
 let ax=tx+hx*(2.4+Math.abs(c.v)*.35)-W.x,az=tz+hz*(2.4+Math.abs(c.v)*.35)-W.z;
 // keeps clear of the black one's head and barrels: steers away, and waits if one is right in front
 const O=c.a?c.a.filter((_,i)=>i&1):[];O.push([x,z],[x+hx*1.1,z+hz*1.1]);for(const f of[0,1.2,2.6]){const px=W.x+wx*f,pz=W.z+wz*f;for(const q of O){const dx=px-q[0],dz=pz-q[1],d=Math.hypot(dx,dz)||.01,R=2.15;if(d<R){const k=(R-d)/R;ax+=dx/d*k*7;az+=dz/d*k*7;if((q[0]-W.x)*wx+(q[1]-W.z)*wz>.2)go*=1-Math.min(1,k*(f<2?2.2:1.5))}}}
 // and of its own tail
 if(c.b)for(let i=7;i<c.b.length;i+=2){const q=c.b[i],dx=W.x+wx*1.6-q[0],dz=W.z+wz*1.6-q[1],d=Math.hypot(dx,dz)||.01;if(d<1.9){const k=(1.9-d)/1.9;ax+=dx/d*k*6;az+=dz/d*k*6}}
 if(c.v<-.25)go=c.v; // backs up together with the black one, along its own path
 W.v+=Math.max(-dt*9,Math.min(dt*5,go-W.v));if(Math.abs(W.v)<.02)W.v=0;if(W.v<0){const q=along(c.B,W.x-wx*.54,W.z-wz*.54,[1.2])[0];ax=W.x-wx*.54-q[0];az=W.z-wz*.54-q[1]}const w=Math.atan2(-az,ax),q=Math.atan2(Math.sin(w-W.h),Math.cos(w-W.h)),m=Math.abs(W.v)/2.0*dt;W.h+=Math.max(-m,Math.min(m,q*Math.min(1,dt*3.5)));wx=Math.cos(W.h);wz=-Math.sin(W.h);W.x+=wx*W.v*dt;W.z+=wz*W.v*dt;lay(c.B,W.x-wx*.54,W.z-wz*.54,wx,wz);
 c.a=along(c.A,bx,bz,SDI);c.b=along(c.B,W.x-wx*.54,W.z-wz*.54,SDI)}
function serTick(t,r){const M=r.root.matrixWorld.elements,x=M[12],z=M[14],h=Math.atan2(-M[2],M[0]);let c=r.ser;
 if(!c){c=r.ser={t,x:1e9,z:0,v:0,n:[]};for(let k=0;k<2;k++)for(let i=0;i<SN;i++)c.n.push(r.by[`s${k}_${i}`]);c.tw=r.by.twin;for(const o of c.n)if(o){r.root.add(o);shade(o,1.05,.72,.13)}if(c.tw){r.root.add(c.tw);shade(c.tw,2.35,1.05,.1)}}
 const dt=Math.min(.1,Math.max(1e-4,t-c.t));c.t=t;serStep(c,x,z,h,dt);const L=(o,p,q,H)=>{const dx=p-x,dz=q-z;o.position.set(dx*M[0]+dz*M[2],0,dx*M[8]+dz*M[10]);o.rotation.y=H-h};
 if(c.tw)L(c.tw,c.w.x,c.w.z,c.w.h);for(let k=0;k<2;k++){const P=k?c.b:c.a;for(let i=0;i<SN;i++){const o=c.n[k*SN+i],f=P[2*i],a=P[2*i+1];if(o)L(o,a[0],a[1],Math.atan2(-(f[1]-a[1]),f[0]-a[0]))}}}
const TICK={'serpent-twins'(t,r,me,L){serTick(t,r);const a=hu(.62-t*.03),b=hu(.12-t*.11);r.und=mx(a,[.5,.4,1],.5).map(x=>x*.16+.01);if(me){L.a.color.setRGB(...mx(b,[1,1,1],.2));L.b.color.setRGB(...mx(hu(.45-t*.11),[1,1,1],.2));L.c.color.setRGB(1,.35,.10);L.d.color.setRGB(.6,.5,1);}},'cupcake-cars'(t,r){cupTick(t,r);r.und=[.16,.13,.12]},'maria-del-camino'(t,r,me,L){const B=r.by,W=B.lift_car,A=B.lift_arm;if(!W)return;
 if(!r.mar){r.mar={t,l:0,s:[0,0],w:[null,null],p:[]};B.body?.parent.updateMatrixWorld(true);['L','R'].forEach((k,i)=>{let o=null;r.root.traverse(q=>{if(!o&&q.isMesh&&(q.name.startsWith('trk_'+k)||q.parent.name.startsWith('trk_'+k)))o=q});r.mar.p[i]=o?pads(o):null;r.mar.p[i]?.(0)})}
 const m=r.mar,dt=Math.min(.1,Math.max(0,t-m.t));m.t=t;const up=(r.open||0)>.45?1:0;m.l=Math.min(1,Math.max(0,m.l+(up?dt/6:-dt/4)));const e=E0+(E1-E0)*ez(m.l,0,.62),f=Math.PI/2*ez(m.l,.22,1);
 A.quaternion.setFromAxisAngle(AX,E0-e);W.position.set(A0[0]-Math.cos(e)*AL,A0[1]+Math.sin(e)*AL,0);W.quaternion.setFromAxisAngle(AX,f);
 ['L','R'].forEach((k,i)=>{if(!m.p[i])return;mp.set(0,0,i?.78:-.78).applyMatrix4(r.root.matrixWorld);const a=r.root.matrixWorld.elements;if(m.w[i]){const d=(mp.x-m.w[i].x)*a[0]+(mp.z-m.w[i].z)*a[2];if(Math.abs(d)>.002&&Math.abs(d)<3){m.s[i]+=d;m.p[i](m.s[i]);m.w[i].copy(mp)}else if(Math.abs(d)>=3)m.w[i].copy(mp)}else m.w[i]=mp.clone()});
 r.und=[.27,.016,.024];r.uKC.value.setRGB(1,.1,.12);if(me){L.a.color.setRGB(1,.08,.10);L.b.color.setRGB(1,.10,.14);L.c.color.setRGB(1,.62,.60);L.d.color.setRGB(1,.72,.68)}},
walter(t,r,me,L){const s=walC(0,.6,t),f=walC(4.8,.8,t),c=walC(2.6,3.4,t),k=walC(-2,3.2,t);r.und=mx(s,f,.35).map(x=>x*.30+.01);r.uKC.value.setRGB(...s);r.tint=s;if(me){L.a.color.setRGB(...s);L.b.color.setRGB(...s);L.c.color.setRGB(...c);L.d.color.setRGB(...k)}}};
export function n2Tick(t,CARS,rigs,rig,L){for(const k in rigs){const f=TICK[CARS[k].id];if(f)f(t,rigs[k],rigs[k]==rig,L)}}
