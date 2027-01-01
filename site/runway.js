// The lights of the Sonic Runway: 32 hoops of LEDs, and their glow on the dust. What the first gate hears runs down the row at the speed of sound,
// so the far end shows it nine tenths of a second later, as the real one did. The patterns follow photos; their order and timing are made up.
import * as THREE from 'three';
import {shared} from './sky.js';
import {haze} from './sky.js';
import {prebuild} from './load.js';
const N=32,STEP=9.83,SOUND=343,R2=2.0315,A2=2.26718,ZC=1.48039,HD=8,// HD: how far the named spot lies in front of the first gate
 // how each of the eight gates of a model stands: turn, lean, height (a_sonic.py)
 J=[[.00403,.00699,.00279],[-.00345,-.00257,.00551],[.00496,.00888,-.00562],[.00657,-.00116,.00206],[.01178,-.00404,.00225],[.00401,-.00514,.00307],[-.00316,-.01669,-.00777],[.00017,.01055,.00561]];
// s: place on the hoop, -1 left foot, 0 top, 1 right foot. t: the moment this gate is showing. e: kick, loudness. The same thing twice: once for the card, once for the lamps
const PAT=`
vec3 hue(float h){return clamp(abs(fract(h+vec3(0.,.6667,.3333))*6.-3.)-1.,0.,1.);}
// the page washes bright colours out to pastel, so they start purer than they look in the photos
vec3 pure(vec3 c,float k){float m=max(c.r,max(c.g,c.b))+1e-4;return c*pow(c/m,vec3(k));}
float bump(float x,float a,float w){return smoothstep(a+w,a,abs(x));}
vec3 scn(int k,float s,float t,vec2 e){float b=abs(s);
 if(k==0){vec3 c=mix(vec3(.02,.30,.34),vec3(.36,.82,1.),smoothstep(.26,.46,b+.05*sin(t*.7)));c=mix(c,vec3(.10,1.,.36),.85*bump(b-.50-.10*sin(t*.43),.05,.12));return c*(mix(.34,.62,smoothstep(.26,.46,b))+1.1*e.x*smoothstep(.1,.5,b));}
 if(k==1){float w=.5+.5*sin(s*3.-t*1.6);return mix(vec3(.05,.30,1.),vec3(.42,.76,1.),clamp(.25*w+.9*e.x,0.,1.))*(.40+.15*w+1.35*e.x);}
 if(k==2){float sd=smoothstep(.36,.50,b),tp=1.-smoothstep(.15,.24+.05*e.x,b);return vec3(.62,.36,1.)*sd*(.55+.95*e.x)+vec3(1.,.13,.34)*tp*(.55+.9*e.x)+vec3(.08,.10,.85)*.22*(1.-sd)*(1.-tp);}
 if(k==3){float x=fract((s*.5+.5)*22.+floor(t*4.)*.5),d=smoothstep(.40,.32,abs(x-.5));return vec3(.04,.62,1.)*d*(.55+1.1*e.x)+vec3(.02,.05,.12);}
 if(k==4){float a=s*.36+t*.11,x=fract(a*3.),d=smoothstep(0.,.05,x)*(1.-smoothstep(.70,.78,x));return hue(floor(a*3.)/6.+x*.16+t*.03)*d*(.62+.85*e.x);}
 if(k==5){float l=.16+.86*e.x+.14*sin(t*1.3),on=smoothstep(1.-l-.03,1.-l+.03,b);return mix(vec3(1.,.07,.62),vec3(.10,.28,1.),smoothstep(.35,1.,b))*on*(.75+.5*e.x)+vec3(.07,.02,.12);}
 float v=.5+.5*sin(b*9.-t*3.1);return mix(vec3(.55,.05,1.),vec3(1.,.30,.72),v)*(.16+.62*v*v+.8*e.x*v);}
vec3 pat(float s,float t,vec2 e){float x=t/15.,f=smoothstep(.95,1.,fract(x));int k=int(mod(floor(x),7.));vec3 c=scn(k,s,t,e);if(f>0.)c=mix(c,scn(int(mod(floor(x)+1.,7.)),s,t,e),f);return c;}
`;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
// one colour for the whole hoop, for the lamps that light the steel
const MID=[[.26,.80,.86],[.22,.55,1],[.55,.28,.92],[.04,.50,.85],null,[.42,.16,.85],[.75,.16,.86]];
const mid=(t,e,o)=>{const x=t/15,k=Math.floor(x)%7,c=i=>{const m=MID[i%7];if(m)return m;const h=(t*.055)%1;return[0,.6667,.3333].map(q=>.12+.7*cl(Math.abs(((h+q)%1)*6-3)-1))},f=ss(.95,1,x%1),a=c(k),b=c(k+1),l=.45+1.1*e;return o.setRGB(...a.map((v,i)=>(v+(b[i]-v)*f)*l))};
export class Runway{
 // P: the named spot in front of the first gate, S: the four pieces with eight gates each
 constructor(A,P){this.A=A;this.P=P;const u=this.u={uNight:shared.uNight,uPx:{value:.001},uOn:{value:0},uC:A.gl.u.uC};this.x=Array.from({length:N},(_,i)=>P.wx(0,-HD-i*STEP));this.hist=[];this.last=-9;this.at=new THREE.Vector3(P.x,1.4,P.z);this.col=new THREE.Color();
  const cs=Math.cos(P.r),sn=Math.sin(P.r),geo=(m,k,n)=>{const g=new THREE.InstancedBufferGeometry(),p=[],ix=[];for(let i=0;i<=m;i++)for(let j=0;j<=k;j++)p.push(i/m*2-1,j/k*Math.PI*2,0);for(let i=0;i<m;i++)for(let j=0;j<k;j++){const a=i*(k+1)+j,b=a+k+1;ix.push(a,b,a+1,a+1,b,b+1)}g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setIndex(ix);for(const q of['iA','iB']){const a=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute(q,a)}g.instanceCount=0;return g};
  const dir=`const vec2 K=vec2(${cs.toFixed(6)},${sn.toFixed(6)});`,m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,side:THREE.BackSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:u,
   // iA: x, z, turn, lean. iB: moment, kick, loudness, height
   vertexShader:`attribute vec4 iA,iB;uniform float uPx;varying vec4 vS;varying vec3 vN,vD;varying vec2 vE;varying float vT;${dir}
void main(){float a=position.x*${A2.toFixed(5)},c=cos(position.y),s=sin(position.y);vec3 o=vec3(sin(a),cos(a),0.),p=o*${R2.toFixed(4)};vec4 q0=viewMatrix*vec4(iA.x,1.5,iA.y,1.);float z=max(.3,-q0.z),w=.0222,r=max(w,uPx*z*.62);
 vec3 n=o*c+vec3(0.,0.,1.)*s,l=p+n*r;float x=l.x+l.z*iA.z,y=l.y+${ZC.toFixed(5)}+iB.w,d=l.z-l.x*iA.z-y*iA.w;vec3 W=vec3(iA.x+x*K.x+d*K.y,y,iA.y-x*K.y+d*K.x);
 vN=vec3(n.x*K.x+n.z*K.y,n.y,-n.x*K.y+n.z*K.x);vD=W-cameraPosition;vS=vec4(position.x,c,w/r,z);vT=iB.x;vE=iB.yz;gl_Position=projectionMatrix*viewMatrix*vec4(W,1.);}`,
   fragmentShader:`varying vec4 vS;varying vec3 vN,vD;varying vec2 vE;varying float vT;uniform float uNight,uOn;${PAT}
void main(){vec3 c=pat(vS.x,vT,vE);c=pure(c,1.1);float l=max(c.r,max(c.g,c.b)),f=abs(dot(normalize(vN),normalize(vD)));
 // the single lights show through the milky tube when you stand close, most on the inside where they shine
 float u=vS.x*277.,fw=fwidth(u),d=(1.-smoothstep(.35,.9,fw))*smoothstep(.55,.0,l);float g=mix(1.,.45+1.5*exp(-pow((fract(u)-.5)*3.6,2.))*smoothstep(.9,-.6,vS.y),d);
 // bright LEDs burn out to white in the middle and keep their colour at the rim
 vec3 k=mix(c,vec3(l),.62*smoothstep(.35,1.1,l)*pow(f,3.))*(1.6+1.9*l*f)*g*(.72+.28*smoothstep(.6,-.8,vS.y));
 float t=mix(.55,1.,vS.z)*vS.z*1.15;t=min(1.,t);gl_FragColor=vec4(k*uOn*t*exp(-length(vD)*.0011),uOn*t*smoothstep(.0,.35,l)*.85);}`});
  this.near=new THREE.Mesh(geo(132,10,8),m);this.far=new THREE.Mesh(geo(56,5,N),m);this.G=new THREE.Group();for(const o of[this.near,this.far]){o.frustumCulled=false;o.name='fx';o.renderOrder=2;this.G.add(o)}A.group.add(this.G);
  // the glow on the ground goes into the page's own picture of light on the ground, so dust, tyres and tracks all get it
  const pg=new THREE.InstancedBufferGeometry();pg.setAttribute('position',new THREE.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));pg.setIndex([0,1,2,0,2,3]);pg.setAttribute('iA',this.far.geometry.attributes.iA);pg.setAttribute('iB',this.far.geometry.attributes.iB);pg.instanceCount=0;this.pg=pg;
  this.pool=new THREE.Mesh(pg,new THREE.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,toneMapped:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,uniforms:u,
   vertexShader:`attribute vec4 iA,iB;uniform vec2 uC;varying vec2 v;varying vec3 cL,cR,cT;${dir}${PAT}
void main(){v=position.xy*vec2(9.,8.);vec2 e=iB.yz;cL=(pat(-.92,iB.x,e)*1.3+pat(-.72,iB.x,e)+pat(-.50,iB.x,e)*.6)*.40;cR=(pat(.92,iB.x,e)*1.3+pat(.72,iB.x,e)+pat(.50,iB.x,e)*.6)*.40;cT=(pat(0.,iB.x,e)+pat(.25,iB.x,e)+pat(-.25,iB.x,e))*.33;
 vec2 q=vec2(iA.x+v.x*K.x+v.y*K.y,iA.y-v.x*K.y+v.y*K.x);gl_Position=vec4((q-uC)/75.,0.,1.);}`,
   // light from an arc on either side, and from the top
   fragmentShader:`varying vec2 v;varying vec3 cL,cR,cT;uniform float uOn;vec3 pure(vec3 c,float k){float m=max(c.r,max(c.g,c.b))+1e-4;return c*pow(c/m,vec3(k));}float f(vec2 p,float h){float d=dot(p,p)+h*h;return h*(h+.35)/(d*sqrt(d));}
void main(){float e=smoothstep(8.,4.,length(v*vec2(.9,1.)));vec3 c=cL*(f(v+vec2(1.62,0.),.38)*.42+f(v+vec2(2.,0.),1.35)*1.5)+cR*(f(v-vec2(1.62,0.),.38)*.42+f(v-vec2(2.,0.),1.35)*1.5)+cT*f(v,3.4)*2.6;c*=1.3;gl_FragColor=vec4(pure(c/(1.+.35*max(c.r,max(c.g,c.b))),.9)*e*uOn,1.);}`}));
  this.pool.frustumCulled=false;this.pool.visible=false;A.gl.s.add(this.pool);this.G.visible=false;
  this.ready=Promise.all([...A.views().map(v=>prebuild(A.R,A.scene,v,this.G)),prebuild(A.R,A.gl.s,[A.gl.c,A.gl.rt],this.pool)]).catch(()=>{}).then(()=>this.ok=1)}
 // beat: the kick of the music that is playing. Without music it plays a slow beat of its own
 tick(dt,t,cam,nt,beat){const h=this.hist,p=cam.position,on=ss(.03,.35,nt);let d=1e9;for(const[x,z]of this.x)d=Math.min(d,Math.hypot(p.x-x,p.z-z));this.d=d;
  if(beat>.04)this.last=t;if(t<(h[0]?h[0][0]:0)||t-(h[0]?h[0][0]:t)>.5)h.length=0;const own=Math.exp(-((t*1.8)%1)/1.8*5)*.8,b=t-this.last<3?Math.min(1,beat):own;h.unshift([t,b]);while(h.length>160||h.length>2&&h[h.length-2][0]<t-1.1)h.pop();
  const show=!!this.ok&&on>.002&&d<900;this.G.visible=show;this.pool.visible=show&&d<90;if(!show)return;
  this.u.uOn.value=on;this.u.uPx.value=2*Math.tan(cam.fov*Math.PI/360)/this.A.R.domElement.height;
  const at=q=>{for(let i=1;i<h.length;i++)if(h[i][0]<=q){const[a,x]=h[i],[c,y]=h[i-1];return x+(y-x)*cl((q-a)/Math.max(1e-4,c-a))}return h[h.length-1][1]};
  const T=window.RT??t,L=this.x.map(([x,z],i)=>({i,x,z,d:Math.hypot(p.x-x,p.z-z)})),F=this.far.geometry,W=this.near.geometry,NR=this.A.low?14:26,put=(g,n,q)=>{const a=g.attributes.iA.array,b=g.attributes.iB.array,j=J[q.i%8],w=q.i*STEP/SOUND;a.set([q.x,q.z,j[0],j[1]],n*4);b.set([(T-w+3150)%3150,q.e=at(t-w),0,j[2]],n*4)};
  // far first, so that the light tubes blend from back to front
  L.sort((a,b)=>b.d-a.d);let nf=0,nn=0;for(const q of L)put(F,nf++,q);for(const q of L.slice(-8))if(q.d<NR)put(W,nn++,q);F.instanceCount=nf-nn;W.instanceCount=nn;this.pg.instanceCount=nf;this.near.visible=nn>0;for(const g of[F,W])for(const k of['iA','iB'])g.attributes[k].needsUpdate=true;
  // the three hoops nearest to the camera light the steel of their own piece
  for(const S of this.A.list)if(S.m=='sonic-runway'){let n=0;for(let k=L.length-1;k>=0&&n<3;k--){const q=L[k];if((q.i>>3)!=S.run)continue;S.U.uAL.value[n].set(q.x,1.5,q.z,6.5);mid((T-q.i*STEP/SOUND+3150)%3150,q.e,S.U.uAC.value[n]).multiplyScalar(1.25*on);n++}}}
}
