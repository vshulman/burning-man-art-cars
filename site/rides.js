// What the moving bikes do to the ground, and the ground to them: thin tyre lines, small wisps of dust, a slight jolt.
// night.js moves the riders. This reads where they are, so there is nothing to keep in step.
import * as THREE from 'three';
import {shared,FOG} from './sky.js';
import {looseU,looseGLSL} from './loose.js';
const {hypot,cos,sin,floor,min,max,random}=Math,ss=(x,a,b)=>{const t=min(1,max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
const h2=(i,j)=>{const s=sin(i*127.1+j*311.7)*43758.5453;return s-floor(s)},n2=(x,y)=>{const i=floor(x),j=floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);const a=h2(i,j),b=h2(i,j+1);return a+(h2(i+1,j)-a)*f+(b+(h2(i+1,j+1)-b)*f-a-(h2(i+1,j)-a)*f)*g};
export const RIDE={jolt:1,tracks:1,dust:1}; // each part has its own switch
const REAR=-.52,FRONT=.52;
// how high the crust is under a tyre, in metres: small chatter and, now and then, a real lump
export const rough=(x,z)=>.015*(n2(x*1.25,z*1.25)-.5)+.013*(n2(x*.42+9,z*.42)-.5)+lump(x,z)*.020;
const lump=(x,z)=>ss(n2(x*.8+31,z*.8+17),.80,.95);
// a: a rider of night.js. Sets how high the bike rides (by) and how far its nose is up (bp); wob is added to its lean
export function jolt(a,dt){const k=RIDE.jolt*ss(a.v,.4,2.4);if(!k){a.by=a.bp=a.wob=0;return}const c=cos(a.h),s=-sin(a.h),r=rough(a.x+c*REAR,a.z+s*REAR),f=rough(a.x+c*FRONT,a.z+s*FRONT),e=min(1,dt*28);
 a.by=(a.by||0)+((r+f)/2*k-(a.by||0))*e;a.bp=(a.bp||0)+((f-r)/1.04*k-(a.bp||0))*e;
 // nobody rides dead straight
 const t=shared.uTime.value;a.wob=(sin(t*2.3+a.seed*50)*.011+sin(t*5.1+a.seed*90)*.006)*k}
jolt.n2=n2; // bounce.js puts its bumps where the wisps fly
export class Rides{
 // kd: which way the sun or moon stands. u: the uniforms of the page's dust puffs (light, ground light map), n3: the 3D noise
 constructor(tracks,u,n3,kd,low){this.t=tracks;this.low=low;this.w=new Map();this.hs=new Map();this.hq=[];this.q=[];this.due=0;const M=this.M=low?140:640;this.i=0;this.now=0;this.end=-1;
  const g=new THREE.InstancedBufferGeometry(),p=new THREE.PlaneGeometry(2,2);g.index=p.index;g.setAttribute('position',p.attributes.position);
  this.A=new THREE.InstancedBufferAttribute(new Float32Array(M*4).fill(-99),4).setUsage(THREE.DynamicDrawUsage);this.B=new THREE.InstancedBufferAttribute(new Float32Array(M*4),4).setUsage(THREE.DynamicDrawUsage);g.setAttribute('iA',this.A);g.setAttribute('iB',this.B);g.instanceCount=M;
  // iA: x, z, when, how strong. iB: speed x, speed z, size, a number of its own. The card works out the rest of each wisp's life
  this.mesh=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,uniforms:{...looseU,uNow:{value:0},uAir:{value:new THREE.Vector2()},uN:{value:n3},uAmb:u.uAmb,uKey:u.uKey,uGL:u.uGL,uGC:u.uGC,uKd:kd,uFog:shared.uFog,uGlow:shared.uGlow,tSky:shared.tSky},
   vertexShader:looseGLSL+`attribute vec4 iA,iB;uniform float uNow;uniform vec2 uAir;varying vec3 vP;varying vec4 vC;varying vec2 vK;
void main(){float t=uNow-iA.z,L=1.5+1.1*iB.w,a=t/L;if(iA.w<=0.||a<0.||a>=1.){gl_Position=vec4(2.,2.,2.,1.);return;}
 float e=(1.-exp(-2.6*t))/2.6,ld=dustAt(iA.xy)*mix(1.,uLk.w,looseAt(iA.xy)),R=iB.z*(.42+1.25*sqrt(a))*(.7+.3*min(ld,2.));vec3 c=vec3(iA.x+iB.x*e,0.,iA.y+iB.y*e);c.y=R*.18+.10*e*(1.+iB.w);c.xz+=uAir*t*.35*a;
 vC=vec4(c,R);vK=vec2(ld*iA.w*smoothstep(0.,.07,a)*pow(1.-a,1.7),iB.w);vec3 d=normalize(cameraPosition-c),s=normalize(cross(vec3(0.,1.,0.),d)),u=cross(d,s);
 vP=c+(s*position.x+u*position.y)*R*1.03+d*min(R*.5,.2);gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`,
   // one look through a soft ball of dust that stops at the ground, so there is no edge where the two meet
   fragmentShader:`precision highp sampler3D;uniform sampler3D uN;uniform sampler2D uGL;uniform vec4 uGC;uniform vec3 uAmb,uKey,uKd;uniform float uNow;varying vec3 vP;varying vec4 vC;varying vec2 vK;${FOG}
void main(){vec3 rd=normalize(vP-cameraPosition),oc=cameraPosition-vC.xyz;float b=dot(oc,rd),h=vC.w*vC.w-dot(oc,oc)+b*b;if(h<=0.)discard;float q=sqrt(h),t0=-b-q,t1=-b+q;if(rd.y<-1e-4)t1=min(t1,cameraPosition.y/-rd.y);if(t1<=t0)discard;
 float ch=(t1-t0)/(2.*vC.w);vec3 p=cameraPosition+rd*(t0+t1)*.5,k=(p-vC.xyz)*vec3(.9,1.5,.9)+vK.y*vec3(7.,3.,5.);k.y-=uNow*.05;float n=texture(uN,k*.55).g*.6+texture(uN,k*1.5+.3).g*.4,low=exp(-max(p.y,0.)/(vC.w*.55));
 float o=vK.x*ch*ch*low*smoothstep(.30,.78,n+ch*.22);if(o<.003)discard;float fw=pow(max(0.,dot(rd,uKd)),4.);
 vec3 c=mix(vec3(.62,.52,.41),vec3(1.22,1.10,.95),smoothstep(.08,.45,uKd.y))*(uAmb*1.15*(.8+.35*n)+uKey*(.62+1.1*fw)*(.55+.75*n));vec2 g=(vC.xz-uGC.xy)*uGC.z;if(max(abs(g.x),abs(g.y))<.5)c+=vec3(.62,.52,.41)*textureLod(uGL,g+.5,0.).rgb*uGC.w*.5;
 vec3 fv=vP-cameraPosition;c=mix(c,fogCol(fv),fogAmt(fv));gl_FragColor=vec4(c,o);}`}));
  this.mesh.frustumCulled=false;this.mesh.renderOrder=4;this.mesh.visible=false}
 wisp(x,z,vx,vz,k,r){const i=this.i=(this.i+1)%this.M;this.A.array.set([x,z,this.now,k],i*4);this.B.array.set([vx,vz,r,random()],i*4);for(const a of[this.A,this.B]){a.addUpdateRange(i*4,4);a.needsUpdate=true}this.end=this.now+2.7}
 // life: night.js, cam: where the camera is, dry: 0 in mud, wx wz: the wind
 update(dt,life,cam,dry,wx,wz){this.now+=dt;const U=this.mesh.material.uniforms;U.uNow.value=this.now;U.uAir.value.set(wx,wz);
  for(const a of[this.A,this.B])if(this.clear)a.clearUpdateRanges();this.clear=0;
  if(life&&!life.off&&dt>0&&dry>.3){const T=this.low?45:95,D=this.low?22:48;
   for(const a of life.a){if(a.k!='ride')continue;const d=hypot(a.x-cam.x,a.z-cam.z);let w=this.w.get(a);if(a.fade<.6||a.hid||d>T||a.v<.3){if(w)w.on=0;continue}
    const c=cos(a.h),s=-sin(a.h),X=a.x+c*REAR,Z=a.z+s*REAR,FX=a.x+c*FRONT,FZ=a.z+s*FRONT;if(!w)this.w.set(a,w={on:0,o:0});if(a.hit&&d<D&&RIDE.dust)for(const o of[1,2])if(a.hit&o)this.wisp(o>1?X:FX,o>1?Z:FZ,c*a.v*.35+(random()-.5)*.5,s*a.v*.35+(random()-.5)*.5,RIDE.dust*(.22+.5*a.hk)*a.fade,.20+.14*a.hk);if(!w.on||hypot(X-w.x,Z-w.z)>3){w.on=1;w.x=X;w.z=Z;w.fx=FX;w.fz=FZ;continue}
    const m=hypot(X-w.x,Z-w.z);if(m<.22)continue;if(d<D)for(let u=w.on==1?1:7;u<7.3;u+=.3){const h=jolt.holeAt?.(a.x+c*u,a.z+s*u);if(h&&!(this.now-this.hs.get(h[3])<12)){this.hs.set(h[3],this.now);if(this.hs.size>900)this.hs.clear();this.hq.push(h)}}w.on=2;
    // a line fades in and out with how loose the dust is there, so it is never a drawn stripe
    if(RIDE.tracks)this.q.push(a.b,w.x,w.z,X,Z,w.fx,w.fz,FX,FZ,.72+.28*n2(X*.31,Z*.31));
    if(RIDE.dust&&d<D){const go=ss(a.v,1,4.6),jt=lump(X,Z),tn=min(1,Math.abs(a.tr||0)*.7);w.o+=m*(1.0+1.5*go+1.6*tn)*(1-.45*ss(d,D*.4,D));
     if(w.o>1||jt>.5&&!w.j){w.o=w.o>1?w.o%1:w.o;const near=1-ss(d,D*.7,D),k=RIDE.dust*(.18+.23*go+.18*tn+.34*jt)*near*(.6+.8*random())*a.fade;this.wisp(X-c*.05,Z-s*.05+(random()-.5)*.06,c*a.v*.30+(random()-.5)*.35,s*a.v*.30+(random()-.5)*.35,k,.20+.16*go+.12*jt+.10*random())}w.j=jt>.5}
    w.x=X;w.z=Z;w.fx=FX;w.fz=FZ}}
  // the lines go into the map of tracks a few times a second, or along with a car's
  if((this.due-=dt)<0||this.t.k){this.due=this.low?.45:.12;const q=this.q,A={},B={},t=this.t;for(const h of this.hq){t.dent(h[0],h[1],h[2],h[3]);h[4]=(h[4]||0)+1}this.hq=this.hq.filter(h=>h[4]<(this.low?2:4));const w=this.low?.11:.095;for(let i=0;i<q.length;i+=10){A.x=q[i+1];A.z=q[i+2];B.x=q[i+3];B.z=q[i+4];t.seg('br'+q[i],A,B,w,q[i+9]);A.x=q[i+5];A.z=q[i+6];B.x=q[i+7];B.z=q[i+8];t.seg('bf'+q[i],A,B,w*.85,q[i+9]*.8)}q.length=0}
  this.mesh.visible=this.now<this.end;this.clear=1}
}
