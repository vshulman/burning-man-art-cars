// Fire fan dancers. Each hand holds a wire fan of three petals with a burning wick at every tip.
// The legs and back follow a recorded dance, slowed down; the arms follow a little choreography of eight moves, through springs, so nothing snaps.
// Every flame is a small volume bent along the path its wick has just taken, and both fans light the dancer as real lamps do.
import * as THREE from 'three';
import {haze,shared} from './sky.js';
const V=THREE.Vector3,Q=THREE.Quaternion,TAU=Math.PI*2,cl=(x,a,b)=>x<a?a:x>b?b:x,ss=(x,a,b)=>{const t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t)};
export const FAN_MAX=3,FAN_SLOT=6;                               // places in the table of live poses, after the spinners and the balloon walker
export const FAN_U={uFn:{value:Array.from({length:FAN_MAX*2},()=>new THREE.Vector4(0,-99,0,0))}};
const WN=3,RC=.047,RR=.052,TIP=.325,ANG=[-.86,0,.86];            // wicks a fan, middle and radius of the ring you hold, where the tips are, which way they point
const WHO=['skirt','afro','suit'];
// ---- what the arms do. m: 1 right hand, -1 left. q: seconds into the move. Hand from the shoulders (x forward, y up, z right), which way the fan points, which way it faces
const MOVES={
 open:(o,m,q)=>{o.p.set(.10,.12+.10*Math.sin(q*1.7),.47*m);o.u.set(.02,.55+.5*Math.sin(q*1.7-.7),.85*m);o.n.set(1,.0,-.15*m)},
 wheel:(o,m,q)=>{const f=q*3.0-.6,c=Math.cos(f),s=Math.sin(f);o.p.set(.33,.02+.20*s,m*(.24+.17*c));o.u.set(.12,s+.15,m*c);o.n.set(1,0,0)},
 crown:(o,m,q)=>{const k=Math.sin(q*2.3),w=Math.sin(q*1.7+.6);o.p.set(.07+.03*m,.42+.04*k,-.075*m+.09*w);o.u.set(.06,.60+.34*k+.25*w*m,-.80*m);o.n.set(1,0,.12*m)},
 eights:(o,m,q)=>{const f=-(q*4.1+(m>0?0:Math.PI)),c=Math.cos(f),s=Math.sin(f);o.p.set(.20+.19*c,-.06+.24*s,m*(.40+.05*Math.cos(f*.5)));o.u.set(Math.cos(f-.5),Math.sin(f-.5),.50*m);o.n.set(-.2*c,-.2*s,m)},
 updown:(o,m,q)=>{const k=Math.sin(q*1.25+.9)*m;if(1){const h=.5+.5*k;o.p.set(.10+.14*(1-Math.abs(k)),-.36+.84*h,m*(.34-.22*h));o.u.set(.12*(1-Math.abs(k)),k,m*(.75-.45*h));o.n.set(1,0,0)}},
 halo:(o,m,q)=>{const f=q*3.4+(m>0?0:Math.PI),c=Math.cos(f),s=Math.sin(f);o.p.set(.04+.15*c,.42,.15*s);o.u.set(c,.10,s);o.n.set(.05,1,0)},
 scoop:(o,m,q)=>{const f=1.15*Math.sin(q*2.5+.25*m),c=Math.cos(f),s=Math.sin(f);o.p.set(.27,-.26-.10*c,.19*m+.30*s);o.u.set(.25,-c*.8,s+.35*m);o.n.set(1,.25,0)},
 part:(o,m,q)=>{o.p.set(.14,.20,.54*m);o.u.set(.10,.55,.85*m);o.n.set(1,0,0)},
 bloom:(o,m,q)=>{const k=.5-.5*Math.cos(q*1.6);o.p.set(.30-.16*k,.02+.26*k,m*(.10+.38*k));o.u.set(.10,.95-.35*k,m*(.34+.5*k));o.n.set(1,0,0)},
 rest:(o,m,q)=>{o.p.set(.10,-.43,.26*m);o.u.set(.25,-.75,.6*m);o.n.set(1,.2,0)}};
const ORDER=[['bloom',3.9],['crown',4.2],['wheel',4.3],['open',3.7],['eights',4.5],['part',.9],['crown',3.6],['updown',5],['halo',3.8],['part',.9],['scoop',5]],LONG=ORDER.reduce((a,b)=>a+b[1],0);
const PAR=[-1,0,1,2,3,4,3,6,7,8,0,10,11,3,13,14,15,0,17,18],ARM={1:[13,14,15,16],[-1]:[6,7,8,9]};
const quad=()=>{const g=new THREE.InstancedBufferGeometry(),b=new THREE.BoxGeometry(1,1,1);g.setAttribute('position',b.attributes.position);g.setIndex(b.index);return g};
// noise that tiles in all directions, three kinds in one picture
function noise3(n=32){const d=new Uint8Array(n*n*n*4);let s=77;const r=()=>(s=s*16807%2147483647)/2147483647;const lat=[4,8,16].map(k=>Array.from({length:4},()=>Float32Array.from({length:k*k*k},r)).map(a=>({k,a})));
 const at=(L,x,y,z)=>{const{k,a}=L,X=x/n*k,Y=y/n*k,Z=z/n*k,i=Math.floor(X),j=Math.floor(Y),l=Math.floor(Z),f=X-i,g=Y-j,h=Z-l,S=t=>t*t*(3-2*t),u=S(f),v=S(g),w=S(h),G=(a_,b,c)=>a[((c%k)*k+(b%k))*k+(a_%k)],m=(p,q,t)=>p+(q-p)*t;return m(m(m(G(i,j,l),G(i+1,j,l),u),m(G(i,j+1,l),G(i+1,j+1,l),u),v),m(m(G(i,j,l+1),G(i+1,j,l+1),u),m(G(i,j+1,l+1),G(i+1,j+1,l+1),u),v),w)};
 let o=0;for(let z=0;z<n;z++)for(let y=0;y<n;y++)for(let x=0;x<n;x++)for(let c=0;c<4;c++)d[o++]=255*cl((at(lat[0][c],x,y,z)*.5+at(lat[1][c],x,y,z)*.32+at(lat[2][c],x,y,z)*.18-.5)*1.5+.5,0,1);
 const t=new THREE.Data3DTexture(d,n,n,n);t.wrapS=t.wrapT=t.wrapR=THREE.RepeatWrapping;t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;return t}
// the fan, flat: x outwards from the hand, y along the grip. Wire as tubes that never get thinner than a pixel, wicks as rolls of woven cord
function shape(lowP){const P=[],N=[],X=[],I=[];const tube=(pts,r,seg,kind,closed,rad)=>{const o=P.length/3,n=pts.length,T=new V(),A=new V(),B=new V(),q=pts.map(p=>new V(...p));for(let j=0;j<n;j++){const a=q[closed?(j+n-1)%n:Math.max(0,j-1)],b=q[closed?(j+1)%n:Math.min(n-1,j+1)];T.subVectors(b,a).normalize();B.set(0,0,1);A.crossVectors(T,B).normalize();for(let k=0;k<seg;k++){const w=k/seg*TAU,c=Math.cos(w),s=Math.sin(w);P.push(q[j].x,q[j].y,q[j].z);N.push(A.x*c+B.x*s,A.y*c+B.y*s,A.z*c+B.z*s);X.push(rad?rad(j/(n-1)):r,kind,j/(n-1))}}
  for(let j=0;j<(closed?n:n-1);j++)for(let k=0;k<seg;k++){const a=o+j*seg+k,b=o+j*seg+(k+1)%seg,c=o+((j+1)%n)*seg+k,d=o+((j+1)%n)*seg+(k+1)%seg;I.push(a,b,c,b,d,c)}};
 const ring=(cx,r,n,t,z=0)=>tube(Array.from({length:n},(_,i)=>[cx+Math.cos(i/n*TAU)*r,Math.sin(i/n*TAU)*r,z]),t,5,0,true);const q=lowP?.6:1,M=Math.round(16*q);
 ring(RC,RR,Math.round(30*q),.0027,.0026);ring(RC,RR,Math.round(30*q),.0027,-.0026);ring(RC+RR+.016,.0145,Math.round(16*q),.0018);
 // a petal: two bowed wires from the ring to the tip. Inner ones are shorter and end on their neighbours
 const petal=(a,wide,len,z,hook)=>{const c=Math.cos(a),s=Math.sin(a);for(const m of[-1,1]){const b=a+m*wide,x0=RC+Math.cos(b)*RR,y0=Math.sin(b)*RR,x1=RC+c*len,y1=s*len,pts=[];for(let i=0;i<=M;i++){const t=i/M,bow=m*len*(hook?.20:.155)*Math.sin(Math.PI*Math.pow(t,.72))*(1-.25*t);pts.push([x0+(x1-x0)*t-s*bow,y0+(y1-y0)*t+c*bow,z*Math.sin(Math.PI*t)*m])}tube(pts,.0016,4,0)}};
 for(const a of ANG)petal(a,.50,TIP-.030,.004,0);for(const a of[-.43,.43])petal(a,.34,.195,.006,1);
 for(const a of ANG){const c=Math.cos(a),s=Math.sin(a),at=t=>[RC+c*(TIP-.036+t*.066),s*(TIP-.036+t*.066),0];tube([at(-.35),at(.1)],.0022,5,0);tube(Array.from({length:9},(_,i)=>at(i/8)),0,lowP?7:10,1,false,t=>.0185*Math.sqrt(Math.max(.0,1-Math.pow(Math.abs(t*2-1),6)))+.0002)}
 const g=new THREE.InstancedBufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('aX',new THREE.Float32BufferAttribute(X,3));g.setIndex(I);return g}
export class Fans{
 // group: where to put the meshes. n: dancers. u: the page's uniforms (uPx uTime)
 constructor(group,n,u,low){this.n=n;this.low=low;this.st=[];this.rows=0;
  const g=this.g=shape(low);this.iA=['m0','m1','m2'].map(k=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(n*2*4),4).setUsage(THREE.DynamicDrawUsage);g.setAttribute(k,a);return a});g.instanceCount=0;
  const m=new THREE.MeshStandardMaterial({color:0xffffff,roughness:.42,metalness:.75});const ex=s=>{Object.assign(s.uniforms,{uPx:u.uPx,uTime:u.uTime,uFire:this.uFire});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec4 m0,m1,m2;attribute vec3 aX;uniform float uPx;varying vec3 vK;varying vec3 vL;').replace('#include <beginnormal_vertex>','mat4 mF=transpose(mat4(m0,m1,m2,vec4(0.,0.,0.,1.)));vec3 objectNormal=mat3(mF)*normal;').replace('#include <begin_vertex>','vec3 transformed=(mF*vec4(position,1.)).xyz;float rf=max(aX.x,aX.y>.5?aX.x:uPx*distance(transformed,cameraPosition)*.5);transformed+=objectNormal*rf;vK=vec3(aX.y,aX.z,aX.y>.5?1.:aX.x/rf);vL=position+normal*aX.x;');
   s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
varying vec3 vK,vL;uniform float uTime,uFire;float hq(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float nq(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hq(i),hq(i+vec2(1,0)),f.x),mix(hq(i+vec2(0,1)),hq(i+1.),f.x),f.y);}`)
   .replace('#include <color_fragment>',`float wv=0.;if(vK.x>.5){vec2 q=vec2(vK.y*26.,atan(vL.z,vL.y)*5.);wv=.5+.5*sin(q.x+sin(q.y)*1.2)*sin(q.y+q.x*.5);diffuseColor.rgb=mix(vec3(.012,.010,.009),vec3(.060,.046,.036),wv*nq(q*.8));}else diffuseColor.rgb=mix(vec3(.30,.17,.10),vec3(.16,.12,.10),nq(vL.xy*60.));`)
   .replace('#include <roughnessmap_fragment>','float roughnessFactor=vK.x>.5?.95:roughness;').replace('#include <metalnessmap_fragment>','float metalnessFactor=vK.x>.5?0.:metalness;')
   // wires shine in the light of their own flames, the more the closer to a tip. Wicks glow where the cord is hottest
   .replace('#include <emissivemap_fragment>',`if(vK.x>.5){float h=nq(vec2(vK.y*7.+uTime*.7,atan(vL.z,vL.y)*2.)+vec2(0.,uTime*.3));totalEmissiveRadiance+=vec3(1.,.16,.02)*uFire*(smoothstep(.45,.9,h)*2.2*(.3+.7*wv)+.05)*smoothstep(1.,.35,vK.y);}
 else{vec3 vn=normalize(normal);float e=pow(1.-abs(dot(vn,normalize(vViewPosition))),2.),r=length(vL.xy-vec2(${RC},0.));totalEmissiveRadiance+=vec3(1.,.34,.08)*uFire*vK.z*(.05+.34*smoothstep(.03,.30,r))*(.35+e+.8*step(.72,nq(vL.xy*90.+vn.xy*3.)));}`)};ex.key='fanW';this.uFire={value:0};
  this.wire=new THREE.Mesh(g,haze(m,ex));this.wire.frustumCulled=false;group.add(this.wire);
  // the flames
  const k=n*2*WN,f=this.fg=quad();this.fA=['f0','f1','f2','f3'].map(s=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(k*4),4).setUsage(THREE.DynamicDrawUsage);f.setAttribute(s,a);return a});f.instanceCount=0;
  this.flame=new THREE.Mesh(f,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,toneMapped:false,side:THREE.BackSide,uniforms:{tN:{value:noise3()},uGain:{value:1},uS:{value:18},uJ:{value:1},uE:{value:.13}},
   // f0: wick, radius. f1: where the gas is halfway, strength. f2: where it ends, seed. f3: how far the gas has come, length of the wick's way
   vertexShader:`attribute vec4 f0,f1,f2,f3;varying vec3 vP;flat varying vec3 vO,vB;flat varying vec4 vS;flat varying vec2 vI;flat varying mat3 vM;
void main(){vec3 a=f2.xyz-f0.xyz;float L=max(length(a),.02);a/=L;vec3 b=f1.xyz-.5*(f0.xyz+f2.xyz);float al=dot(b,a);b-=a*al;float bl=length(b);vec3 c=bl>1e-3?b/bl:normalize(cross(a,abs(a.y)<.9?vec3(0.,1.,0.):vec3(1.,0.,0.)));bl=min(bl,L*.6);vec3 d=cross(a,c);
 float r=f0.w,w=r*2.9+L*.10;vec3 lo=vec3(-r*1.6,-w,-w),hi=vec3(L*1.08,w+bl,w),q=mix(lo,hi,position+.5);vM=mat3(a,c,d);vec3 p=f0.xyz+vM*q;vP=p;vO=f0.xyz;vB=vec3(w,bl,L);vS=vec4(r,f1.w,f2.w,f3.x);vI=f3.yz;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);
 // one depth for the whole flame, that of its middle line: a hand or a head in front hides it, the one behind does not
 vec4 e=projectionMatrix*viewMatrix*vec4(f0.xyz+vM*vec3(cl_(q.x,L),0.,0.),1.);gl_Position.z=e.z/e.w*gl_Position.w;}`.replace('cl_(q.x,L)','clamp(q.x,0.,L)'),
   fragmentShader:`precision highp sampler3D;uniform sampler3D tN;uniform float uGain;uniform int uS;uniform float uJ,uE;varying vec3 vP;flat varying vec3 vO,vB;flat varying vec4 vS;flat varying vec2 vI;flat varying mat3 vM;
void main(){vec3 rd=normalize(vP-cameraPosition),ro=(cameraPosition-vO)*vM;rd=rd*vM;float r=vS.x,w=vB.x,bl=vB.y,L=vB.z;vec3 lo=vec3(-r*1.6,-w,-w),hi=vec3(L*1.08,w+bl,w),iv=1./(rd+vec3(1e-6)),t0=(lo-ro)*iv,t1=(hi-ro)*iv,a=min(t0,t1),b=max(t0,t1);float s=max(max(a.x,max(a.y,a.z)),0.),e=min(b.x,min(b.y,b.z));if(e<=s)discard;
 float ds=(e-s)/float(uS),j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));j=.5+(j-.5)*uJ;float sum=0.,hot=0.;vec3 p=ro+rd*(s+ds*j),st=rd*ds;
 for(int i=0;i<uS;i++,p+=st){float x=p.x/L;if(x>1.08)continue;float u=clamp(x,0.,1.);vec2 q=p.yz-vec2(4.*u*(1.-u)*bl,0.);
  float R=r*(1.05+1.25*smoothstep(0.,.30,u))*pow(max(0.,1.-u*.93),.55)+.004,g=smoothstep(.02,.55,u),lq=length(q)-(.035+.11*L)*g;if(lq>R*(1.16+1.44*g))continue;
  vec3 nc=vec3((p.x-vS.w)*2.0,q*4.8)+vS.z*vec3(1.,.37,.71);vec4 n=texture(tN,nc);q+=(n.rg-.5)*(.05+.16*L)*g;
  vec4 n2=texture(tN,nc*vec3(2.1,2.6,2.6)+.31);
  float f=1.-length(q)/R+(n.b-.5)*2.9*g+(n2.g-.5)*1.3*(.25+g)-.55*u*u;f-=1.5*smoothstep(-.1*r,-1.3*r,p.x);
  float d=smoothstep(.13-uE,.13+uE,f);sum+=d;hot+=d*smoothstep(.1,.8,f);}
 sum*=ds/r;hot*=ds/r;float o=1.-exp(-sum*2.1);if(o<.004)discard;float h=1.-exp(-hot*1.5);
 vec3 c=mix(vec3(1.,.15,-.02),vec3(1.,.50,.11),h);gl_FragColor=vec4(c*o*(.8+h*h*h*15.)*vS.y*uGain,1.);}`}));this.flame.frustumCulled=false;this.flame.renderOrder=3;group.add(this.flame);this.o_={p:new V(),u:new V(),n:new V()}}
 // how the fingers of each body lie at rest, so that they can close around the grip
 static grips(F){return F.H.people.map((p,pi)=>{const L=p.lod[0],A=(C,o,n)=>new C(F.b.slice(F.D+o,F.D+o+n*C.BYTES_PER_ELEMENT)),pos=A(Int16Array,L.pos,L.n*3),ix=A(Uint8Array,L.ix,L.n*4),w=A(Uint8Array,L.w,L.n*4);return[9,16].map(b=>{const o=new V(...p.rest[b]),f=new V(...p.tail[b]).sub(o).normalize(),pts=[];for(let i=0;i<L.n;i++){let k=0;for(let j=0;j<4;j++)if(ix[i*4+j]==b)k=w[i*4+j];if(k>150)pts.push(new V(pos[i*3]/8000,pos[i*3+1]/8000,pos[i*3+2]/8000).sub(o))}
   // the widest direction across the hand is the row of knuckles, the thinnest is the palm's own
   const e1=new V(0,1,0).addScaledVector(f,-f.y).normalize(),e2=new V().crossVectors(f,e1);let a=0,c=0,d=0,mx=0,my=0;const far=pts.filter(v=>v.dot(f)>.03);for(const v of far){mx+=v.dot(e1);my+=v.dot(e2)}mx/=far.length;my/=far.length;for(const v of far){const x=v.dot(e1)-mx,y=v.dot(e2)-my;a+=x*x;c+=x*y;d+=y*y}const t=.5*Math.atan2(2*c,a-d),lat=e1.clone().multiplyScalar(Math.cos(t)).addScaledVector(e2,Math.sin(t)),n=new V().crossVectors(f,lat);if(n.y>0)n.negate();const len=Math.max(...pts.map(v=>v.dot(f)));let y0=0,k=0;for(const v of far)if(v.dot(f)>len*.5){y0+=v.dot(n);k++}return{o,f,n,w:new V().crossVectors(n,f),len,y0:y0/Math.max(1,k)}})})}
 reset(s){for(const S of s.sp)S.e=S.o=null;s.h=[];s.n=0;s.T=null;s.t=0}
 // the whole dancer for this frame. F: people.js. Gives the row of the pose
 pose(a,dt,F,e){const s=this.st[a.fan-1]||(this.st[a.fan-1]={h:[],n:0,ph:new Float32Array(WN*2),sp:[0,1].map(()=>({p:new V(),vp:new V(),q:new Q(),w:new V(),h:new Q(),push:0,cx:0,cy:0,cz:0,side:1,sg:1,e:null})),tl:[new V(),new V()]}),B=this.B||(this.B={q:Array.from({length:20},()=>new Q()),j:Array.from({length:20},()=>new V()),t:new V(),m:new THREE.Matrix4(),q1:new Q(),v1:new V(),v2:new V(),v3:new V(),v4:new V()}),p=F.H.people[a.pi],RE=p._r||(p._r=p.rest.map(v=>new V(...v)));this.gr||(this.gr=Fans.grips(F));
  if(a.gone||!s.n)this.reset(s);a.gone=0;
  // ---- legs and back: the recording, slower, and a walk blended in when stepping aside
  const mat=F.mat,row=(r,first,w)=>{const x0=(r%F.tw)*60,y=Math.floor(r/F.tw);for(let b=0;b<20;b++){const o=(y*1020+x0+b*3)*4;B.m.set(mat[o],mat[o+1],mat[o+2],0,mat[o+4],mat[o+5],mat[o+6],0,mat[o+8],mat[o+9],mat[o+10],0,0,0,0,1);B.q1.setFromRotationMatrix(B.m);if(first)B.q[b].copy(B.q1);else B.q[b].slerp(B.q1,w);if(!b){const R=RE[0];B.v1.set(mat[o]*R.x+mat[o+1]*R.y+mat[o+2]*R.z+mat[o+3],mat[o+4]*R.x+mat[o+5]*R.y+mat[o+6]*R.z+mat[o+7],mat[o+8]*R.x+mat[o+9]*R.y+mat[o+10]*R.z+mat[o+11]);if(first)B.t.copy(B.v1);else B.t.lerp(B.v1,w)}}};
  const D=F.clips,C=this.C||(this.C=CLIPS.map(n=>D.find(c=>c.name==n))),base=a.pi*F.fr;s.cf=s.cf??a.seed*60;const cl_=C[(a.duo||a.fan)%C.length],W=F.of('walk')[1];s.cf=(s.cf+dt*20*SPEED)%cl_.n;s.wf=((s.wf||0)+dt*20*cl(a.v/(W.speed*F.leg[a.pi]),0,1.4))%W.n;s.w=cl((s.w||0)+dt*(a.v>.2?3:-2.5),0,1);
  let f=Math.floor(s.cf);row(base+cl_.at+f,1);row(base+cl_.at+(f+1)%cl_.n,0,s.cf-f);if(s.w>0){const k=s.w*s.w*(3-2*s.w);f=Math.floor(s.wf);row(base+W.at+f,0,k)}
  const lg=F.leg[a.pi];F.fk(RE,B.q,B.t,B.j);
  // ---- arms
  const time=(a.duo?uT()*PACE:uT()*PACE+a.seed*LONG),mir=a.mir?-1:1,sub=Math.min(16,Math.max(1,Math.ceil(dt*75))),h=dt*PACE/sub,ar=(RE[7].distanceTo(RE[8])+RE[8].distanceTo(RE[9]))/.50,o=this.o_,c=Math.cos(a.h),q=Math.sin(a.h),z=a.s;
  const now=t=>{let k=((t%LONG)+LONG)%LONG,i=0;while(k>ORDER[i][1]){k-=ORDER[i][1];i=(i+1)%ORDER.length}return[ORDER[i][0],k]};
  const QH=B.q1.copy(B.q[3]);B.m.makeRotationFromQuaternion(QH);const qh=(this.qh||(this.qh=new Q())).identity().slerp(B.q[3],.6),sy=RE[7].y-RE[3].y;
  // the head and the chest, as the arms see them: nothing of a fan may come inside
  const hd=ev_.set(0,.10,0).applyQuaternion(B.q[5]).add(B.j[5]).sub(B.j[3]).applyQuaternion(dq_.copy(qh).conjugate()),hx=hd.x/ar,hy=(hd.y-sy)/ar,hz=hd.z/ar,kp=1/ar;
  const lit=this.lit;let rest=s.w>.3||a.fade<.02;
  for(let i=1;i<=sub;i++){const t=time-dt*PACE+h*i,[mv,k]=rest?['rest',0]:now(t);
   for(const d of[0,1]){const m=(d?-1:1),S=s.sp[d];MOVES[mv](o,m*mir,k);if(mir<0){o.p.z*=-1;o.u.z*=-1;o.n.z*=-1}o.u.normalize();o.n.normalize();
    // a little life of its own
    o.p.x+=.018*Math.sin(t*2.3+d*2+a.seed*9);o.p.y+=.022*Math.sin(t*1.9+d+a.seed*5);
    o.p.x+=S.push;o.p.z+=S.push*.7*m;
    // the fan is the same from both sides, so it turns to whichever is nearer, and stays with that choice
    o.n.addScaledVector(o.u,-o.n.dot(o.u)).normalize();const wt=qv_.crossVectors(o.n,o.u),T=qt_.setFromRotationMatrix(bm_.makeBasis(o.u,wt,o.n));if(!s.n){S.p.copy(o.p);S.q.copy(T);S.vp.set(0,0,0);S.w.set(0,0,0);S.h.w=9;S.push=0;continue}
    if(S.side<0)T.multiply(HALF);let D=dq_.copy(S.q).conjugate().premultiply(T);if(D.w<0)D.set(-D.x,-D.y,-D.z,-D.w);if(D.w<.46){S.side=-S.side;T.multiply(HALF);D=dq_.copy(S.q).conjugate().premultiply(T);if(D.w<0)D.set(-D.x,-D.y,-D.z,-D.w)}
    const A=2*Math.acos(Math.min(1,D.w)),sn=Math.sqrt(Math.max(1e-9,1-D.w*D.w)),e=ev_.set(D.x,D.y,D.z).multiplyScalar(A/sn);S.w.multiplyScalar(Math.max(0,1-2*.8*8*h)).addScaledVector(e,64*h);let l=S.w.length();if(l>5)S.w.multiplyScalar(5/l),l=5;if(l>1e-5)S.q.premultiply(dq_.setFromAxisAngle(ev_.copy(S.w).divideScalar(l),l*h)).normalize();
    for(const k of['x','y','z'])S.vp[k]+=((o.p[k]-S.p[k])*56-2*.88*7.5*S.vp[k])*h;this.clear(S,hx,hy,hz,kp,h);l=S.vp.length();if(l>2.2)S.vp.multiplyScalar(2.2/l);S.p.addScaledVector(S.vp,h)}
   if(!s.n)s.n=1}
  const G=this.gr[a.pi],Rw=(v,out)=>out.set(a.x+(v.x*c+v.z*q)*z,v.y*z,a.z+(-v.x*q+v.z*c)*z),Rd=(v,out)=>out.set(v.x*c+v.z*q,v.y,-v.x*q+v.z*c);
  const fi=(a.fan-1)*2,w0=[];
  for(const d of[0,1]){const m=d?-1:1,[CA,UP,LO,HA]=ARM[m],S=s.sp[d],g=G[d?0:1],u=B.v1.set(1,0,0).applyQuaternion(S.q),n=B.v2.set(0,0,1).applyQuaternion(S.q),to=new V(S.p.x*ar,S.p.y*ar+sy,S.p.z*ar).applyQuaternion(qh).add(B.j[3]);
   // the shoulder comes up with the arm
   const lift=ss(S.p.y,-.1,.42)*.50;B.q[CA].copy(B.q[3]).multiply(new Q().setFromAxisAngle(new V(1,0,0),-m*lift));B.j[UP].copy(RE[UP]).sub(RE[CA]).applyQuaternion(B.q[CA]).add(B.j[CA]);
   // never quite stretched, and the elbow swings over instead of flipping
   {const S0=B.j[UP],l=to.distanceTo(S0),M=(RE[UP].distanceTo(RE[LO])+RE[LO].distanceTo(RE[HA]))*.965,z0=M*.8;if(l>z0)to.sub(S0).multiplyScalar((z0+(M-z0)*(1-Math.exp(-(l-z0)/(M-z0))))/l).add(S0);
    const pole=new V(-.45+.35*lift,-.75+1.1*lift,m*(.75+.5*lift)).normalize(),ax=to.clone().sub(S0).normalize();if(!S.e)S.e=pole.clone();else S.e.lerp(pole,1-Math.exp(-dt*5));S.e.addScaledVector(ax,-S.e.dot(ax)*.9);if(S.e.lengthSq()<.01)S.e.copy(pole);S.e.normalize();F.limb(RE,B.q,B.j,CA,UP,LO,HA,to,S.e)}
   // the grip lies across the fingers. If the fan asks for too sharp a wrist, the fan gives way
   const A=B.v3.subVectors(B.j[HA],B.j[LO]).normalize(),wv=B.v4.crossVectors(n,u);let k=A.dot(wv);wv.addScaledVector(A,-k*ss(Math.abs(k),.45,1)*.62).normalize();k=A.dot(wv);u.addScaledVector(wv,-u.dot(wv)).normalize();
   {const T=qt_.setFromRotationMatrix(bm_.makeBasis(u,wv,ev_.crossVectors(u,wv)));if(!S.o)S.o=T.clone();else S.o.rotateTowards(T,Math.min(S.o.angleTo(T)*(1-Math.exp(-dt*22)),dt*8));u.set(1,0,0).applyQuaternion(S.o);wv.set(0,1,0).applyQuaternion(S.o);k=A.dot(wv)}
   const fd=A.clone().addScaledVector(wv,-k).normalize().addScaledVector(u,.45).normalize();
   // rest hand (fingers, across, palm) onto the wanted one. The palm looks up into the grip from below when the fan stands up
   const pal=new V().crossVectors(fd,wv);const pu=pal.dot(u);if(pu*S.sg>.45)S.sg=pu>0?-1:1;const sn=S.sg;const wd=wv.clone().multiplyScalar(sn);pal.crossVectors(fd,wd).negate();
   const m0=new THREE.Matrix4().makeBasis(g.f,g.w,new V().crossVectors(g.f,g.w)),m1=new THREE.Matrix4().makeBasis(fd,wd,new V().crossVectors(fd,wd));{const T=qt_.setFromRotationMatrix(m1.multiply(m0.transpose()));if(S.h.w>1.5)S.h.copy(T);else S.h.rotateTowards(T,Math.min(S.h.angleTo(T)*(1-Math.exp(-dt*18)),dt*10));B.q[HA].copy(S.h)}
   const pn=g.n.clone().applyQuaternion(B.q[HA]),x0=g.len*.5,Rr=g.len*.5/2.9,gr=B.j[HA].clone().addScaledVector(g.f.clone().applyQuaternion(B.q[HA]),x0+Rr*.55).addScaledVector(pn,Rr+g.y0*.3),nn=new V().crossVectors(u,wv);
   // the fan itself, out in the world. Rows of its matrix
   const U=Rd(u,new V()),WW=Rd(wv,new V()),N2=Rd(nn,new V()),O=Rw(gr,new V());O.addScaledVector(U,-.002);const at=(fi+d)*4,[a0,a1,a2]=this.iA.map(x=>x.array),vis=a.fade>.5?1:a.fade*2;[a0,a1,a2].forEach((M,r)=>{const K='xyz'[r];M[at]=U[K]*vis;M[at+1]=WW[K]*vis;M[at+2]=N2[K]*vis;M[at+3]=O[K]});
   w0[d]=ANG.map(b=>new V().copy(O).addScaledVector(U,RC+Math.cos(b)*(TIP-.004)).addScaledVector(WW,Math.sin(b)*(TIP-.004)));s.c=s.c||[];(s.c[d]=s.c[d]||new V()).copy(O).addScaledVector(U,.25);
   // no fire near the body or the hair: a fan that comes too close is held further out
   let pen=0;for(const P of w0[d]){const y=P.y/z,b=y>B.j[3].y?B.j[5]:y>B.j[0].y?B.j[2]:B.j[0],X=a.x+(b.x*c+b.z*q)*z,Z=a.z+(-b.x*q+b.z*c)*z;if(y<B.j[5].y+.22&&y>.3)pen=Math.max(pen,.42-Math.hypot(P.x-X,P.z-Z))}S.push=cl(S.push+(pen>0?pen*20:-S.push*1.3)*dt,0,.38)}
  // ---- where every wick has been. The gas left behind rises
  const T0=uT();if(s.h.length&&(T0-s.h[0].t>.5||s.h[0].w[0][0].distanceTo(w0[0][0])>2))s.h.length=0;if(dt>0||!s.h.length)s.h.unshift({t:T0,w:w0});else s.h[0].w=w0;while(s.h.length>3&&s.h[s.h.length-1].t<T0-.5)s.h.pop();
  const H=s.h,past=(d,i,ta,out)=>{const t=T0-ta;for(let k=1;k<H.length;k++)if(H[k].t<=t){const A=H[k-1],b=H[k],x=(A.t-t)/Math.max(1e-4,A.t-b.t);return out.copy(A.w[d][i]).lerp(b.w[d][i],x)}return out.copy(H[H.length-1].w[d][i])};
  const X=this.fA.map(x=>x.array),A1=new V(),A2=new V(),pw=lit*a.fade*(a.fade>.3?1:0);let li=[0,0];
  for(let d=0;d<2;d++)for(let i=0;i<WN;i++){const k=((fi+d)*WN+i)*4,P0=w0[d][i],sd=(fi+d)*7.31+i*2.77+a.seed*5,fl=.86+.10*Math.sin(T0*17+sd*3)+.08*Math.sin(T0*29+sd*7);past(d,i,.10,A1);const v=A1.distanceTo(P0)/.10,life=.295*fl/(1+v*.34);past(d,i,life*.5,A1);past(d,i,life,A2);const up=t=>1.15*t*(1+1.1*t);A1.y+=up(life*.5);A2.y+=up(life);A2.x+=.10*life*Math.sin(T0*.7+sd);A2.z+=.10*life*Math.sin(T0*.9+sd*2);const L=A2.distanceTo(P0);s.ph[d*WN+i]=(s.ph[d*WN+i]+L/life*dt*.85)%32;
   const Z=X;Z[0][k]=P0.x;Z[0][k+1]=P0.y;Z[0][k+2]=P0.z;Z[0][k+3]=.028*(.9+.2*Math.sin(sd*9));Z[1][k]=A1.x;Z[1][k+1]=A1.y;Z[1][k+2]=A1.z;Z[1][k+3]=pw;Z[2][k]=A2.x;Z[2][k+1]=A2.y;Z[2][k+2]=A2.z;Z[2][k+3]=(sd*.173)%1;Z[3][k]=s.ph[d*WN+i];Z[3][k+1]=v;li[d]+=fl/WN*(1-.25*ss(v,1,4))}
  for(let d=0;d<2;d++){const c_=s.c[d];FAN_U.uFn.value[fi+d].set(c_.x,c_.y+.07,c_.z,li[d]*pw*this.dim)}
  a.gx=(s.c[0].x+s.c[1].x)/2;a.gz=(s.c[0].z+s.c[1].z)/2;a.gy=(s.c[0].y+s.c[1].y)/2;
  F.write(F.base+FAN_SLOT+a.fan-1,RE,B.q,B.j);F.touched=1;this.used=Math.max(this.used||0,a.fan);this.on[a.fan-1]=1;return F.base+FAN_SLOT+a.fan-1}
 // pushes a hand so that its fan goes around the head and the body, a little ahead of time. Nine spots on the fan and the hand itself against a pin from the crown down to the belt
 clear(S,hx,hy,hz,kp,h){const u=ca_.set(1,0,0).applyQuaternion(S.q),w=cb_.set(0,1,0).applyQuaternion(S.q);let m=0,X=0,Y=0,Z=0;
  for(let i=-1;i<9;i++){const t=i<0?0:(i%3+1)/3,b=i<0?0:ANG[i/3|0],c=i<0?0:(RC+Math.cos(b)*TIP)*t*kp,q=i<0?0:Math.sin(b)*TIP*t*kp,x=S.p.x+S.vp.x*AHEAD+u.x*c+w.x*q,y=S.p.y+S.vp.y*AHEAD+u.y*c+w.y*q,z=S.p.z+S.vp.z*AHEAD+u.z*c+w.z*q;
   const k=cl((hy-y)/(hy+.45),0,1),dx=x-hx*(1-k),dy=y-(hy-k*(hy+.45)),dz=z-hz*(1-k),d=Math.hypot(dx,dy,dz),n=(i<0?NEAR0:NEAR1+NEAR2*t)-d;if(n>m){m=n;const e=Math.hypot(dx+.10,dy,dz)||1;X=(dx+.10)/e;Y=dy/e;Z=dz/e}}
  S.cx+=(X*m-S.cx)*Math.min(1,h*30);S.cy+=(Y*m-S.cy)*Math.min(1,h*30);S.cz+=(Z*m-S.cz)*Math.min(1,h*30);
  S.vp.x+=S.cx*PUSH*h;S.vp.y+=S.cy*PUSH*h;S.vp.z+=S.cz*PUSH*h}
 begin(){this.on=[];this.used=0;const y=shared.uSunDir.value.y;this.lit=1-ss(y,-.02,.055);
  // the picture is exposed for the dark at night, and the glow around bright things grows with it
  const N=shared.uNight.value;this.dim=.62-.33*N;this.flame.material.uniforms.uS.value=this.steps??(globalThis.__app?.quality?.get?.()=='high'?18:this.low?9:12);{const U=this.flame.material.uniforms,n=U.uS.value;U.uJ.value=n>12?1:this.jit??.5;U.uE.value=n>12?.13:this.edge??.22}this.flame.material.uniforms.uGain.value=.50-.37*Math.sqrt(N)}
 end(){for(let i=0;i<this.n;i++)if(!this.on[i]){for(const A of this.iA)A.array.fill(0,i*8,i*8+8);this.fA[1].array.fill(0,i*2*WN*4,(i+1)*2*WN*4);for(const d of[0,1])FAN_U.uFn.value[i*2+d].set(0,-99,0,0)}const u=this.used;this.g.instanceCount=u*2;this.fg.instanceCount=u*2*WN;this.wire.visible=u>0;this.flame.visible=u>0&&this.lit>.01;this.uFire.value=this.lit;if(u)for(const A of[...this.iA,...this.fA])A.needsUpdate=true}
}
let NEAR0=.30,NEAR1=.42,NEAR2=.18,PUSH=900,AHEAD=.2;if(globalThis.FT)[NEAR0,NEAR1,NEAR2,PUSH,AHEAD]=globalThis.FT;const ca_=new V(),cb_=new V(),qv_=new V(),ev_=new V(),qt_=new Q(),dq_=new Q(),bm_=new THREE.Matrix4(),HALF=new Q(1,0,0,0),uT=()=>shared.uTime.value,CLIPS=['111_05','55_02','113_04'],SPEED=.72*.74,PACE=.62;
export {WHO as FAN_WHO};
