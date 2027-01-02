// Valyrian Steel: the colour-changing lamps hidden inside its steel, the gear cage on top that rolls round its crown gear, and fenders that steer with the front wheels.
// It shows subdued white work light from inside the frame (2027-01-01, after a CNBC picture of the car) and stays that way. The action button steps through
// three colour programs and back to white. They come from photos of the car at night: blue hood under a violet cage (2018), pink cage over white steel (2017 or 2018), red cage and cockpit with a green-white back (2017).
import * as THREE from 'three';
const N=9,P=[[-2.11,2.2,0],[.0,1.45,0],[-.45,1.42,0],[.95,.34,0],[-.55,.40,0],[-2.05,.72,-.62],[-2.05,.72,.62],[3.35,.52,0],[-3.1,.62,0]],W=[1.0,.75,.12,.75,.65,.42,.42,.55,.60];
const L=[[[.12,.12,.11],[.10,.10,.095],[.06,.06,.055],[.25,.28,.24],[.17,.185,.16],[.26,.285,.25],[.26,.285,.25],[.07,.07,.065],[.17,.185,.16]],
 [[.55,.04,1],[.01,.20,1],[1,.30,.04],[.01,.42,1],[.01,.16,1],[1,.05,.18],[1,.05,.18],[.65,.03,1],[.16,.30,1]],
 [[1,.03,.55],[.50,.52,.40],[.6,.5,.3],[.75,.60,.32],[.65,.60,.36],[.55,.62,.58],[.55,.62,.58],[.12,.10,.9],[.42,.72,.44]],
 [[1,.03,.02],[.9,.10,.02],[1,.35,.06],[1,.05,.01],[1,.18,.02],[.45,1,.25],[.45,1,.25],[1,.75,.35],[.90,1,.60]]];
export const uVC={value:Array.from({length:N},()=>new THREE.Vector3())};
export const VAL=/^v(steel|hose|plate|dark)$/;
export const VAL_DEFS=`uniform vec3 uVC[${N}];float gVN=0.;`;
// what the steel mirrors: a little more contrast by day. The night sky lights it evenly, which reads as matte paint, so at night most of that goes and the lamps inside do the work
export const VAL_SHINE='{vec3 w=vec3(.3,.59,.11);float y=dot(reflectedLight.indirectSpecular,w);reflectedLight.indirectSpecular*=mix(mix(.70,1.22,smoothstep(.10,.75,y)),.32,gVN);}';
const G=k=>`float k=max(0.,emissiveK-.03);gVN=min(1.,k);vec3 q=vec3(0.);if(k>.001){vec3 n=normalize(vON);if(!gl_FrontFacing)n=-n;vec3 v=normalize(vCO-vEP);float ao=clamp(vEC.r*1.5,0.,1.);${P.map((p,i)=>`{vec3 l=vec3(${p.map(x=>x.toFixed(2)).join(',')})-vEP;float d=dot(l,l);l*=inversesqrt(d+1e-4);float a=max(0.,dot(n,l)*.72+.28);vec3 h=normalize(l+v);float s=pow(max(0.,dot(n,h)),${k[2]||'14.'});q+=uVC[${i}]*(a*${k[0]}+s*${k[1]})/(d*d*1.3+d*.9+.10);}`).join('')}q*=mix(.35,1.,ao);}e=q*k*(1.+uBeat*.18);`;
export const VAL_GLOW={vsteel:G(['.14','2.4','40.']),vhose:G(['.15','1.5','30.']),vplate:G(['.14','1.6','26.']),vdark:G(['.020','.05'])};
export const VAL_EMIT={vsteel:1,vhose:1,vplate:1,vdark:1};
export const VAL_DUST={vsteel:.03,vhose:.08,vplate:.07,vdark:.25,skinw:.75,rope:.6,rimk:.6,bone:.4,pod:.12};
// polished stainless: smoother than the model file says
const SHINE={vsteel:.09,vhose:.18,vplate:.18};
export function valMat(m){const s=SHINE[(m.name||'').split('.')[0]];if(s)m.roughness=s;m.color.multiplyScalar(1/.75);m.emissive.set(1,1,1)}
const Y=new THREE.Vector3(0,1,0),X=new THREE.Vector3(1,0,0),q=new THREE.Quaternion();let k=0,m=0,was=false,th=0;
const turn=(o,ax,a)=>{if(!o)return;const b=o.userData.q||(o.userData.q=o.quaternion.clone());o.quaternion.copy(b).multiply(q.setFromAxisAngle(ax,a))};
// call once a frame. r: its rig, me: it is the car on show, press: the action button is down, A: the lamps to colour, v: speed
export function valTick(dt,t,r,me,press,A,v,calm){if(!me){k=0;m=0}if(m<=0&&me&&press&&!was)m=1e-4;was=press;if(m>0){m+=dt/(press?.6:2.2);if(m>=1){k=(k+1)%4;m=0}}const s=m*m*(3-2*m),a=L[k],b=L[(k+1)%4];
 const c=i=>a[i].map((x,j)=>x+(b[i][j]-x)*s);for(let i=0;i<N;i++){const z=c(i),w=W[i]*(k||m?.92+.08*Math.sin(t*.7+i*1.9):1);uVC.value[i].set(z[0]*w,z[1]*w,z[2]*w)}
 // the wheels roll on the crown gear, so they turn 2.07 times for each turn of the cage
 if(!calm)th+=dt*(.16+Math.min(1,Math.abs(me?v:0)/9)*.30);const B=r.by;turn(B.tb_cage,Y,th);turn(B.tb_dragon,X,-th*2.07);turn(B.tb_rose,X,th*2.07);turn(B.tb_mid,X,th*1.37);turn(B.tb_in,Y,-th*1.9);
 turn(B.fender_L,Y,r.wheels.FL.rotation.y);turn(B.fender_R,Y,r.wheels.FR.rotation.y);
 const h=c(3),e=c(4),g=c(0),f=c(7),bk=c(8);r.tint=h.map((x,i)=>x*.6+e[i]*.4);r.und=h.map((x,i)=>x*.30+f[i]*.10+bk[i]*.10);r.uKC.value.setRGB(...h);
 if(me){const o=(l,z)=>l.color.setRGB(...z);o(A.neck,g);o(A.a,f);o(A.b,h);o(A.c,e);o(A.d,bk)}}
