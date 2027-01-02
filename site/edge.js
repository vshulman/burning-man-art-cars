// The front of the city: camps shoulder to shoulder along the Esplanade, with a street between them at every half hour.
// Nothing here is anybody's real camp. All of it arrives after the first picture, and the fronts are drawn in a handful of calls:
// a light version of every front in one call, and the full version of those close by in one call for each kind of material.
import * as THREE from 'three';
import {haze,shared,enter} from './sky.js';
import {CITY_R,at} from './world.js';
import {model,again,prebuild,next} from './load.js';
import {body} from './traffic.js';
import {PS} from './size.js';
// front: every street is closed off. streets: the first street of the city is open, at 5 mph. old: as it was
export const MODE=/[?&]edge=(front|streets|old)/.exec(location.search)?.[1]||'front',ON=MODE!='old',OPEN=MODE=='streets';
const TAU=Math.PI*2,{sin,cos,hypot,abs,min,max,sqrt,atan2,round}=Math,cl=(v,a,b)=>min(b,max(a,v)),sm=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)};
const HALF=8,A0=CITY_R+37,A1=CITY_R+51,END=910*PS,STEP=TAU/24,MPH5=2.24; // half a street's width, the cross street, how far out it is open
const clock=(x,z)=>{let c=atan2(x,-z)/TAU*12;return c<0?c+12:c};
// ---- where a car may be. How many metres are left before it gets tight, less than 0 outside. w: half its width, h: its radius
const disc=(x,z,h)=>CITY_R-4-h-hypot(x,z);
const open=(x,z,h=7)=>{const r=hypot(x,z),a=TAU/6-abs(atan2(x,-z));return a<=0?-r*min(1,-a):min(END-r,(a<1.57?r*sin(a):r)+3-h)};
const street=(x,z,w)=>{const r=hypot(x,z),t=atan2(x,-z),i=cl(round((t<0?t+TAU:t)/STEP),4,20)*STEP,u=x*cos(i)+z*sin(i),v=x*sin(i)-z*cos(i);return min(HALF-.4-w-abs(u),v-CITY_R+40,A1-w-.6-r)};
const wide=(x,z)=>{const t=atan2(x,-z),i=cl(round((t<0?t+TAU:t)/STEP),4,20)*STEP;return x*cos(i)+z*sin(i)};
const cross=(x,z,w)=>{const r=hypot(x,z),c=clock(x,z);return c<1.97||c>10.03?-99:min(r-A0-w-.3,A1-w-.6-r)};
export const inside=(x,z)=>OPEN&&hypot(x,z)>CITY_R-7&&max(street(x,z,0),cross(x,z,0))>0;
const depth=(x,z,w,h)=>{let d=max(disc(x,z,h),open(x,z,h));if(OPEN&&hypot(x,z)>CITY_R-40){const a=street(x,z,w),b=cross(x,z,w);/* corners are cut a little, so nobody gets caught on them */d=max(d,a,b,(a+b+5)*.707,(a+d+5)*.707*(hypot(x,z)<CITY_R+12?1:0)-(hypot(x,z)<CITY_R+12?0:99))}return d};
const N=[0,0],grad=(x,z,w,h)=>{const e=.25,a=depth(x+e,z,w,h)-depth(x-e,z,w,h),b=depth(x,z+e,w,h)-depth(x,z-e,w,h),l=hypot(a,b)||1;N[0]=-a/l;N[1]=-b/l;return N};
const size=c=>{const b=body(c);return[b.o.length>1?b.r:c.hit*.6,max(c.hit*.8,b.r+max(abs(b.o[0]),abs(b.o[b.o.length-1]))*.9)]};
// brakes gently before the edge. f, s: speed along the car and sideways, n: which way it points. Gives both back
const Q={f:0,s:0};export function slow(p,c,f,s,n,dt){Q.f=f;Q.s=s;if(!ON)return Q;const r=hypot(p.x,p.z);if(r<CITY_R-60)return Q;const[w,h]=size(c);let vx=n.x*f-n.z*s,vz=n.z*f+n.x*s;
 const d=depth(p.x,p.z,w,h);if(d<30){const[nx,nz]=grad(p.x,p.z,w,h),vn=vx*nx+vz*nz,m=sqrt(2*4.2*max(0,d-.15));if(vn>m){const k=(vn-m)*(1-Math.exp(-dt*(d<3?30:9)));const v=hypot(vx,vz)||1,j=.45*k;vx-=nx*(k-j)+vx/v*j;vz-=nz*(k-j)+vz/v*j}}
 Q.f=vx*n.x+vz*n.z;Q.s=-vx*n.z+vz*n.x;
 // walking pace between the camps
 if(OPEN){const k=max(street(p.x,p.z,w),cross(p.x,p.z,w))>-1&&d>-1?CITY_R-3-h-r:99,m=k>30?99:sqrt(MPH5*MPH5+2*3.2*max(0,k));if(abs(Q.f)>m)Q.f-=(Q.f-Math.sign(Q.f)*m)*(1-Math.exp(-dt*(abs(Q.f)-m<1.5?40:6)))}
 return Q}
// holding the gas toward the camps: the wheel comes round by itself, along the edge. st: what the driver steers, 1 is left
export function steer(p,c,hd,f,g,st){if(!ON||g<=0||abs(st)>.3||f<.4)return st;const[w,h]=size(c),d=depth(p.x,p.z,w,h);if(d>28||hypot(p.x,p.z)<CITY_R-60)return st;if(inside(p.x,p.z))return st;
 const[nx,nz]=grad(p.x,p.z,w,h),fx=cos(hd),fz=-sin(hd),o=fx*nx+fz*nz;if(o<.02)return st;/* straight at a street: into it, or to a stop in front of its barricades */{const q=CITY_R+6-hypot(p.x,p.z);if(o>.8&&HALF-abs(wide(p.x+fx*q,p.z+fz*q))>3)return st}
 const side=fx*-nz+fz*nx;/* more than 0: already leaning toward the tangent (-nz, nx) */const t=side>=0?1:-1,want=atan2(-(nx*t),-nz*t),e=atan2(sin(want-hd),cos(want-hd));return cl(st+cl(e*1.6,-1,1)*sm(28,7,d),-1,1)}
// never outside, whatever happens: a jump, a change of car, a shove from another one
export function keep(p,c){const[w,h]=size(c);for(let i=0;i<6;i++){const d=depth(p.x,p.z,w,h);if(d>=-.02)return;if(d<-30||open(p.x,p.z)<0&&hypot(p.x,p.z)>CITY_R+90){const r=hypot(p.x,p.z),k=clock(p.x,p.z);if(k>1.9&&k<10.1){const m=(CITY_R-4.1-h)/r;p.x*=m;p.z*=m}else{const m=min(1,(END-.1)/r);p.x*=m;p.z*=m}continue}const[nx,nz]=grad(p.x,p.z,w,h);p.x+=nx*d;p.z+=nz*d}}
// the camera stays out of the tents too, and looks over them when there is no room behind the car
export function lens(q){if(!ON)return;const x=q.x,z=q.z,r=hypot(x,z);if(r<CITY_R-12)return;let d=max(CITY_R-2.5-r,open(x,z));if(OPEN)d=max(d,street(x,z,.3),cross(x,z,.3));if(d>=0)return;
 let X=x,Z=z;for(let i=0;i<5&&d<0;i++){const f=(a,b)=>{let d=max(CITY_R-2.5-hypot(a,b),open(a,b));if(OPEN)d=max(d,street(a,b,.3),cross(a,b,.3));return d},e=.2,a=f(X+e,Z)-f(X-e,Z),b=f(X,Z+e)-f(X,Z-e),l=hypot(a,b)||1;d=f(X,Z);X-=a/l*d;Z-=b/l*d}
 q.x=X;q.z=Z;q.y+=min(3,hypot(X-x,Z-z)*.2)}
export const near=(x,z)=>OPEN?sm(CITY_R-26,CITY_R-8,hypot(x,z))*(max(street(x,z,0),cross(x,z,0))>0?1:0):0;
// the way out for a car that was left between the camps
export const wayOut=(x,z)=>{const r=hypot(x,z),t=atan2(x,-z),i=cl(round((t<0?t+TAU:t)/STEP),4,20)*STEP,q=[],P=(a,r)=>({x:sin(a)*r,z:-cos(a)*r,via:2}),R=(A0+A1)/2;if(r>CITY_R+30&&street(x,z,2)<0){const a=t<0?t+TAU:t;for(let k=1;k<4;k++)q.push(P(a+(i-a)*k/3,R))}q.push(P(i,CITY_R+12),P(i,CITY_R-22));return q};
// how far out people walk, and back onto the street for those who stray
const walk=(x,z)=>{let d=max(CITY_R-3.5-hypot(x,z),open(x,z));if(OPEN)d=max(d,street(x,z,.3),cross(x,z,.3));return d};
export const reach=(x,z)=>OPEN&&walk(x,z)>0?1e9:CITY_R-3.5;
export const stray=a=>{if(hypot(a.x,a.z)<CITY_R-5)return false;let d=walk(a.x,a.z);if(d>=0)return false;for(let i=0;i<4&&d<0;i++){const e=.2,u=walk(a.x+e,a.z)-walk(a.x-e,a.z),v=walk(a.x,a.z+e)-walk(a.x,a.z-e),l=hypot(u,v)||1;a.x-=u/l*d;a.z-=v/l*d;d=walk(a.x,a.z)}return true};
// ---- what stands where
const FR=['sails','bar','dome','trucks','bells','bus','ribbons','stage'],BK=['camp1','camp2','camp3'],GLOW={sails:['#ff8a4a',110],bar:['#ffb060',110],dome:['#b06cff',110],trucks:['#ffb060',115],bells:['#ffc080',110],bus:['#ff9a60',110],ribbons:['#ffb070',120],stage:['#ff5a8a',150],gate:['#ff8a3a',34]};
let sd=77;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
export const SLOTS=[],spots=[];
if(ON){let last=[];const put=(k,a,r,t=0,fx=0)=>{const x=sin(a)*r,z=-cos(a)*r;SLOTS.push({k,x,z,r:atan2(-x,-z)+t,a,R:r})};
 for(let b=0;b<16;b++){const a0=(4+b)*STEP+HALF/CITY_R,w=(STEP-2*HALF/CITY_R)/5;
  for(let i=0;i<5;i++){let k;do k=FR[Math.floor(rnd()*FR.length)];while(last.includes(k));last=[...last,k].slice(-4);put(k,a0+(i+.5)*w,CITY_R+.8+rnd()*1.6,(rnd()-.5)*.05);if(i%2==0){const p=at(0,0),a=a0+(i+.5)*w;spots.push([sin(a)*(CITY_R-7),-cos(a)*(CITY_R-7),1.5])}}
  // behind them a quiet row that looks onto the cross street, and one across from it
  const r1=A0-1,r2=A1+1.5;for(const[r,t,n]of[[r1-.5,Math.PI,5],[r2,0,6],[CITY_R+77,Math.PI,6]]){const e=HALF/r,w=(STEP-2*e)/n;for(let i=0;i<n;i++)put(BK[Math.floor(rnd()*3)],(4+b)*STEP+e+(i+.5)*w,r,t+(rnd()-.5)*.06)}}
 // the closed end of each street: on the Esplanade itself, or behind the cross street
 for(let i=4;i<=20;i++)put('gate',i*STEP,OPEN?A1+3:CITY_R+2.2);
 // where the open part of a street ends, somebody has parked right across it
 if(OPEN)for(let i=4;i<=20;i++){const a=i*STEP;put(['bus','bar','dome','trucks','bells'][i%5],a,A1+11);for(const d of[20,44])spots.push([sin(a)*(CITY_R+d),-cos(a)*(CITY_R+d),1.5])}
 // the two open flanks of the city, at 2:00 and 10:00
 for(const s of[1,-1])for(let i=0;i<9;i++){const v=CITY_R+70+i*27.5,a=s*TAU/6,u=s*13;SLOTS.push({k:BK[(i+(s>0?1:0))%3],x:sin(a)*v+cos(a)*u,z:-cos(a)*v+sin(a)*u,r:atan2(-cos(a)*u,-sin(a)*u),a,R:v})}}
// bikes left along the streets, in the form world.js uses for its own
export const bikes=[];if(OPEN)for(let i=4;i<=20;i++)for(const s of[-1,1])for(const d of[9,24,31]){if(rnd()<.2)continue;const a=i*STEP,n=2+Math.floor(rnd()*4),t=rnd()*.5;for(let k=0;k<n;k++){const v=CITY_R+d+(k-n/2)*.95+rnd()*.3,u=s*(HALF+.35+rnd()*.3);bikes.push({p:new THREE.Vector3(sin(a)*v+cos(a)*u,0,-cos(a)*v+sin(a)*u),r:-a+(s>0?0:Math.PI)+t+(rnd()-.5)*.3,k:new THREE.Color().setHSL(rnd(),.15+rnd()*.5,.25+rnd()*.35)})}}
// true where one of the plain camps of the city would stand in one of these
export const taken=p=>{if(!ON)return false;const r=hypot(p.x,p.z);if(r<CITY_R+81)return true;const c=clock(p.x,p.z),a=min(abs(c-2),abs(c-10))*TAU/12*r;return a<30&&r<CITY_R+330};
// ---- drawing
const KIND={solid:[.5,0],pole:[.42,.55],cloth:[.92,0],timber:[.92,0],bulb:[.9,0],neon:[.9,0],far:[.8,0]},NIGHT=11;
function skin(kind,tex){const[ro,me]=KIND[kind],m=new THREE.MeshStandardMaterial({vertexColors:true,roughness:ro,metalness:me,side:kind=='cloth'||kind=='far'?THREE.DoubleSide:THREE.FrontSide});m.name='edge_'+kind;const glow=kind=='bulb'||kind=='neon';
 if(kind=='cloth'||kind=='timber'){m.map=tex[0];m.normalMap=tex[1];m.normalScale.set(.8,.8)}
 const ex=s=>{s.uniforms.uNight=shared.uNight;s.uniforms.uTime=shared.uTime;
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 color_1;varying vec3 vNt;varying float vHt;uniform float uTime;').replace('#include <project_vertex>',`vNt=color_1;{mat4 q=modelMatrix*batchingMatrix;vec3 w=(q*vec4(transformed,1.)).xyz;vHt=w.y;
   ${kind=='cloth'?'float a=smoothstep(1.2,6.,w.y)*(.018+.03*sin(uTime*.37+w.x*.05)*sin(uTime*.37+w.x*.05));transformed+=normalize(normal)*a*(sin(uTime*2.3+w.x*1.1+w.z*.9+w.y*.7)+.5*sin(uTime*4.1+w.y*2.1-w.x*1.7))/length(q[0].xyz);':''}}\n#include <project_vertex>`);
  let f=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vNt;varying float vHt;uniform float uNight,uTime;').replace('#include <emissivemap_fragment>',glow?`diffuseColor.rgb*=.5;totalEmissiveRadiance+=vColor.rgb*uNight*${kind=='bulb'?'8.':'4.4'};`:`totalEmissiveRadiance+=(vNt*vNt*${NIGHT}.+diffuseColor.rgb*vec3(.085,.055,.040)*smoothstep(9.,0.,vHt*.8))*uNight;{float b=exp(-max(vHt,0.)/.35)*.55;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.40,.335,.255),b);}`);
  // cloth lets the sun through, and its inside sees less of the sky
  if(kind=='cloth'||kind=='far')f=f.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
#if NUM_DIR_LIGHTS>0
{float bk=max(0.,-dot(normal,directionalLights[0].direction));reflectedLight.directDiffuse+=directionalLights[0].color*diffuseColor.rgb*bk*${kind=='far'?'.04':'.10'};}
#endif
if(!gl_FrontFacing)reflectedLight.indirectDiffuse*=.45;`);
  s.fragmentShader=f};ex.key='edge-'+kind;return haze(m,ex)}
// street signs with the clock, on the corners
function signs(){const n=17,S=128,c=document.createElement('canvas');c.width=S*4;c.height=S*5;const g=c.getContext('2d');g.fillStyle='#8a6a43';g.fillRect(0,0,c.width,c.height);g.textAlign='center';g.textBaseline='middle';
 const P=[],U=[],I=[],quad=(o,t,x0,x1,y0,y1,z,uv)=>{const b=P.length/3;for(const[x,y]of[[x0,y0],[x1,y0],[x1,y1],[x0,y1]])P.push(o.x+x*cos(t)+z*sin(t),y,o.z-x*sin(t)+z*cos(t));U.push(uv[0],uv[1],uv[2],uv[1],uv[2],uv[3],uv[0],uv[3]);I.push(b,b+1,b+2,b,b+2,b+3)};
 for(let i=0;i<n;i++){const X=i%4*S,Y=Math.floor(i/4)*S,t=2+i/2,s=Math.floor(t)+':'+(t%1?'30':'00');g.fillStyle='#e9e2d0';g.fillRect(X+3,Y+5,S-6,70);g.fillStyle='#8f2f1c';g.font="700 62px 'Barlow Condensed',sans-serif";g.fillText(s,X+S/2,Y+42);g.fillStyle='#8f2f1c';g.fillRect(X+3,Y+80,S-6,34);g.fillStyle='#f0e8d6';g.font="600 27px 'Barlow Condensed',sans-serif";g.fillText('ESPLANADE',X+S/2,Y+98);
  const uv=[(X+3)/c.width,1-(Y+115)/c.height,(X+S-3)/c.width,1-(Y+4)/c.height],a=(4+i)*STEP,o={x:sin(a)*(CITY_R-2.2)+cos(a)*(HALF-.3),z:-cos(a)*(CITY_R-2.2)+sin(a)*(HALF-.3)},h=atan2(-o.x,-o.z),wd=[.006,1-1/c.height*120,.008,1-1/c.height*119];
  for(const k of[0,Math.PI]){quad(o,h+k,-.52,.52,2.35,3.27,.05,uv);quad(o,h+k,-.045,.045,0,3.35,.045,wd);quad(o,h+k+Math.PI/2,-.045,.045,0,3.35,.045,wd)}}
 const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(P,3));q.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));q.setIndex(I);q.computeVertexNormals();const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;const ex=s=>{s.uniforms.uNight=shared.uNight;s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float uNight;').replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=diffuseColor.rgb*vec3(.10,.065,.03)*uNight;')};ex.key='edge-sign';return new THREE.Mesh(q,haze(new THREE.MeshStandardMaterial({map:t,roughness:.9}),ex))}
export class Edge{
 constructor(world,low){this.low=low;this.w=world;this.ready=false;this.N=low?30:80;if(!ON)return;
  for(const s of SLOTS){const g=GLOW[s.k];if(!g)continue;const d=s.k=='gate'?1:5;world.lights.push([sin(s.a)*(s.R-d),3.2,-cos(s.a)*(s.R-d),s.k=='gate'?14:26,new THREE.Color(g[0]),g[1]])}
  if(OPEN)for(let b=0;b<16;b++)for(const u of[.25,.75]){const a=(4+b+u)*STEP,r=(A0+A1)/2;world.lights.push([sin(a)*r,3.2,-cos(a)*r,22,new THREE.Color(u<.5?'#ffb060':'#ff8a60'),60])}}
 async load(R,scene,views,parse){if(!ON)return;const L=u=>new Promise((ok,no)=>new THREE.TextureLoader().load(u,ok,undefined,no)),tex=await Promise.all(['tex/cloth_c.webp','tex/cloth_n.webp'].map(u=>again(n=>L(n?u+'?again='+n:u))));tex.forEach((t,i)=>{t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;if(!i)t.colorSpace=THREE.NoColorSpace});
  const G={},types=[...new Set(SLOTS.map(s=>s.k))];for(const k of types){const g=await parse(await model('models/edge-'+k+'.json'));g.scene.updateMatrixWorld(true);g.scene.traverse(o=>{if(!o.isMesh)return;const n=o.material.name,t=n=='cloth'||n=='timber',q=new THREE.BufferGeometry();q.index=o.geometry.index;for(const a of['position','normal','color','color_1'])q.setAttribute(a,o.geometry.attributes[a]);if(t){const u=o.geometry.attributes.uv,b=new Float32Array(u.count*2);for(let i=0;i<u.count;i++){b[i*2]=u.getX(i);b[i*2+1]=u.getY(i)}q.setAttribute('uv',new THREE.BufferAttribute(b,2))}(G[n]??={})[k]={q,L:o.matrixWorld.clone()}});await next()}
  const root=this.root=new THREE.Group();root.name='edge';const M=new THREE.Matrix4(),O=new THREE.Object3D();this.full=[];
  for(const n in G){const T=G[n],all=Object.keys(T),v=all.reduce((a,k)=>a+T[k].q.attributes.position.count,0),i=all.reduce((a,k)=>a+T[k].q.index.count,0),B=new THREE.BatchedMesh(SLOTS.filter(s=>T[s.k]).length,v,i,skin(n,tex)),id={};B.name='edge-'+n;B.sortObjects=false;for(const k of all){id[k]=B.addGeometry(T[k].q);await next()}
   B.ids=SLOTS.map(s=>{if(!T[s.k])return-1;const j=B.addInstance(id[s.k]);O.position.set(s.x,0,s.z);O.rotation.set(0,s.r,0);O.scale.set(s.f||1,1,1);O.updateMatrix();B.setMatrixAt(j,M.multiplyMatrices(O.matrix,T[s.k].L));if(n!='far')B.setVisibleAt(j,false);return j});
   B.frustumCulled=false;B.receiveShadow=n!='far'&&n!='bulb'&&n!='neon';if(n=='far')this.far=B;else this.full.push(B);root.add(B)}
  root.add(signs());root.position.y=-80;scene.add(root);for(const v of views())await prebuild(R,scene,v,root);await next();root.position.y=0;this.on=SLOTS.map(()=>false);enter(root);this.ready=true;this.due=0}
 // N: metres from the camera at which the full version takes over
 update(cam,foc){if(!this.ready||(this.due=(this.due+1)%4)!=1)return;let any=0,cast=0;const N=this.N;for(let i=0;i<SLOTS.length;i++){const s=SLOTS[i],d=hypot(cam.x-s.x,cam.z-s.z)-12,n=this.on[i]?d<N+6:d<N;any|=n;if(n&&hypot(foc.x-s.x,foc.z-s.z)<62)cast=1;if(n==this.on[i])continue;this.on[i]=n;this.far.setVisibleAt(this.far.ids[i],!n);for(const B of this.full)if(B.ids[i]>=0)B.setVisibleAt(B.ids[i],n)}
  for(const B of this.full){B.visible=!!any;B.castShadow=!!cast&&!this.low&&B.receiveShadow}}}
