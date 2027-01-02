// Fire, dust and the engine sound.
import * as THREE from 'three';
import {shared,FOG} from './sky.js';
import {Music} from './music.js';import {bankK} from './bank.js';
export class Puffs{
 constructor(n,tex,fire,noise,low){this.n=n;this.i=0;this.fire=fire;this.p=Array.from({length:n},()=>({a:9,l:1,x:0,y:0,z:0,vx:0,vy:0,vz:0,s:1,g:1,r:0,o:1}));
  const g=new THREE.InstancedBufferGeometry(),q=new THREE.PlaneGeometry(1,1);g.index=q.index;g.attributes.position=q.attributes.position;g.attributes.uv=q.attributes.uv;
  this.A=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);this.B=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);this.A.setUsage(THREE.DynamicDrawUsage);this.B.setUsage(THREE.DynamicDrawUsage);g.setAttribute('ia',this.A);g.setAttribute('ib',this.B);g.instanceCount=n;
  this.m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,...(fire?{blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor}:{}),uniforms:{t:{value:tex},tSky:shared.tSky,uAmb:{value:new THREE.Color()},uKey:{value:new THREE.Color()},uGl:{value:new THREE.Vector4()},uGlC:{value:new THREE.Color(0,0,0)},uSunDir:shared.uSunDir,uTime:shared.uTime,uN:{value:noise},uGL:{value:null},uGC:{value:new THREE.Vector4(0,0,1/150,0)},uStorm:shared.uStorm,uFog:shared.uFog,uGlow:shared.uGlow},
   vertexShader:'attribute vec4 ia,ib;varying vec2 vU;varying vec4 vB;varying vec3 vV,vW;varying vec4 vC;void main(){vU=uv;vB=ib;vC=ia;float c=cos(ib.y),s=sin(ib.y);vec2 q='+(fire?'mat2(c,-s,s,c)*':'')+'position.xy*ia.w;vec4 v=viewMatrix*vec4(ia.xyz,1.);vV=(vec4(v.xyz,0.)*viewMatrix).xyz;v.xy+=q;vW=(vec4(v.xyz,0.)*viewMatrix).xyz+cameraPosition;gl_Position=projectionMatrix*v;}',
   fragmentShader:'uniform sampler2D t;varying vec2 vU;varying vec4 vB;varying vec3 vV,vW;varying vec4 vC;uniform float uTime;uniform vec3 uAmb,uKey,uSunDir,uGlC;uniform vec4 uGl;'+(fire?'':`precision highp sampler3D;uniform sampler3D uN;uniform sampler2D uGL;uniform vec4 uGC;uniform float uStorm;const int NS=${low?3:5};${FOG}`)+(fire?`
    float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
    float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
    void main(){float a=vB.x;vec3 q=vW*2.1;q.y-=uTime*7.;q+=1.3*vec3(n3(q*.7+3.),n3(q*.7+9.),n3(q*.7+17.));float n=n3(q)*.52+n3(q*2.1+5.)*.30+n3(q*4.4+11.)*.18;
     float r=length(vU-.5)*2.;float d=(1.-r*r)*(1.05-.55*a)-(.62-n)*(1.1+2.2*a);float k=smoothstep(.0,.38,d)*smoothstep(1.,.8,r);if(k<.004)discard;float h=clamp(d*1.25-a*.32,0.,1.);
     vec3 col=mix(vec3(.55,.025,.002),vec3(1.,.17,.012),smoothstep(.0,.22,h));col=mix(col,vec3(1.,.36,.045),smoothstep(.18,.5,h));col=mix(col,vec3(1.,.66,.24),smoothstep(.45,.95,h));
     float al=k*vB.w*(.55-.3*a);gl_FragColor=vec4(col*al*(.35+2.6*h*h),al*.85);}`:`
    float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
    float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
    void main(){float a=vB.x,R=vC.w*.5;if(R<.01)discard;vec3 rd=normalize(vW-cameraPosition),oc=cameraPosition-vC.xyz;float b=dot(oc,rd),h=R*R-dot(oc,oc)+b*b;if(h<0.)discard;h=sqrt(h);float t0=max(-b-h,.15),t1=-b+h;if(rd.y<-1e-4)t1=min(t1,cameraPosition.y/-rd.y);if(t1<=t0)discard;
     float ds=(t1-t0)/float(NS),j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))+uTime*3.7);float tr=1.,lt=0.,sm=0.;float fq=.20+.10/max(R,.5);vec3 dr=vec3(uTime*.05,uTime*.045,-uTime*.03)+vB.y*vec3(.37,.11,.71);
     for(int i=0;i<NS;i++){vec3 p=cameraPosition+rd*(t0+(float(i)+j)*ds),q=(p-vC.xyz)/R;float r=length(q);vec3 n=texture(uN,p*fq-dr).rgb,n2=texture(uN,p*fq*2.9+dr*2.).rgb;float w=n.g*.5+n.r*.35+n2.g*.35;float d=smoothstep(0.,.42,(1.-r)*1.15+(w-.62)*(.95+.5*a)-.12)*smoothstep(0.,.35,p.y+.05);
      if(d>.004){float s=texture(uN,(p+uSunDir*R*.38)*fq-dr).g;float sh=clamp(.55+(n.g-s)*1.7+.28*dot(q,uSunDir)+.18*q.y,.12,1.5);float k=1.-exp(-d*ds*vB.w*3.4/max(R,.3));lt+=tr*k*sh;sm+=tr*k;tr*=1.-k;}}
     float o=(1.-tr)*smoothstep(0.,.045,a)*pow(1.-a,1.35);if(o<.003)discard;lt/=max(sm,.001);float s=max(0.,dot(rd,uSunDir));
     vec3 col=vec3(.62,.52,.41)*(uAmb*(.7+.5*lt)+uKey*(.55*lt+.9*pow(s,6.)*(1.-.5*sm)));vec3 gd=vC.xyz-uGl.xyz;col+=vec3(.62,.52,.41)*uGlC*(.5+lt*.7)*uGl.w/(dot(gd,gd)+5.);
     {vec2 q=(vC.xz-uGC.xy)*uGC.z;if(max(abs(q.x),abs(q.y))<.5)col+=vec3(.62,.52,.41)*textureLod(uGL,q+.5,0.).rgb*uGC.w*(.35+.5*lt)*.5;}
     // in a storm the puffs are the same air as everything around them
     vec3 fv=vW-cameraPosition;col=mix(col,fogCol(fv)*(.8+.35*lt),max(fogAmt(fv),uStorm*.85));gl_FragColor=vec4(col,o*(1.-.45*uStorm));}`)});
  this.mesh=new THREE.Mesh(g,this.m);this.mesh.frustumCulled=false;this.mesh.renderOrder=fire?6:5;}
 emit(o){const p=this.p[this.i=(this.i+1)%this.n];Object.assign(p,{a:0,r:Math.random()*6.3,w:(Math.random()-.5)*1.6,f:Math.floor(Math.random()*4),o:1,d:1.5,u:0},o)}
 update(dt){const A=this.A.array,B=this.B.array;let on=false;this.p.forEach((p,i)=>{if(p.a<1){on=true;p.a+=dt/p.l;const k=Math.exp(-p.d*dt);p.vx*=k;p.vy=p.vy*k+p.u*dt;p.vz*=k;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;p.r+=p.w*dt;A.set([p.x,p.y,p.z,p.s+p.g*Math.pow(Math.min(1,p.a),this.fire?.85:.5)],i*4);B.set([Math.min(p.a,1),p.r,p.f,p.o],i*4)}else{A[i*4+3]=0}});this.mesh.visible=on;this.A.needsUpdate=this.B.needsUpdate=true}
}
// Low dust that the wind lifts off the playa in the distance, and one lazy dust devil.
// st 1: upright sheets that thin out with the air left between them and the ground. 3: one continuous layer (drawn by DriftLayer), a choice in Settings
const DCOL='vec3 dcol(vec3 v,float a){float p=max(0.,dot(normalize(v),uSunDir));vec3 c=vec3(.74,.63,.51)*(uAmb+uKey*(.40+.9*pow(p,5.)+2.2*pow(p,40.)));return mix(c,fogCol(v)*(.92+.25*a),max(uStorm*.9,fogAmt(v)*.7));}\n';
export class Drift{
 constructor(n,noise,dust){const g=new THREE.InstancedBufferGeometry(),q=new THREE.PlaneGeometry(1,1,6,1).translate(0,.5,0);g.index=q.index;g.attributes.position=q.attributes.position;g.attributes.uv=q.attributes.uv;const a=new Float32Array((n+26)*4);for(let i=0;i<a.length;i++)a[i]=Math.random();for(let i=n;i<n+26;i++){a[i*4]=(i-n)/26;a[i*4+3]=2}
  const ia=new THREE.InstancedBufferAttribute(a,4);g.setAttribute('ia',ia);g.instanceCount=n;const u=dust.m.uniforms;
  const U=this.u={uBk:bankK,uKeep:{value:0},uSt:{value:0},uNz:{value:noise},uAmb:u.uAmb,uKey:u.uKey,uSunDir:shared.uSunDir,uWind:shared.uWind,uTime:shared.uTime,tSky:shared.tSky,uFog:shared.uFog,uGlow:shared.uGlow,uStorm:shared.uStorm};
  this.m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,uniforms:U,
   vertexShader:`attribute vec4 ia;varying vec2 vU;varying vec4 vI;varying vec3 vV;varying float vA;uniform vec3 uWind;uniform float uTime,uSt,uKeep;void main(){vU=uv;vI=ia;vec3 b;vec2 S;float L=760.;
    if(ia.w>1.5){float h=ia.x;vec2 c=vec2(-170.+90.*sin(uTime*.021),-150.+110.*cos(uTime*.017));{vec2 e=c-cameraPosition.xz;float l=length(e);if(l<uKeep)c=cameraPosition.xz+e/max(l,.01)*uKeep;}float r=1.+h*h*9.;float w=uTime*(2.6-h*1.2)+h*21.;b=vec3(c.x+cos(w)*r*.55+h*h*14.,h*46.,c.y+sin(w)*r*.55);S=vec2(5.+h*17.,9.);vA=.55*(1.-h*.75);}
    else{if(uSt>1.5){gl_Position=vec4(2.,2.,2.,1.);return;}vec2 p=ia.xy*L+vec2(.94,.34)*uWind.x*(4.5+4.*ia.z);p=mod(p-cameraPosition.xz+L*.5,L)-L*.5;float d=length(p);b=vec3(cameraPosition.x+p.x,-.15,cameraPosition.z+p.y);S=vec2(34.+46.*ia.z,(6.+17.*ia.w*ia.w)*(.75+.25*sin(uTime*.3+ia.x*30.)));vA=smoothstep(22.,70.,d)*smoothstep(L*.5,L*.36,d)*(.5+.5*ia.y);}
    vec3 to=cameraPosition-b;vec3 rt=normalize(vec3(to.z,0.,-to.x));vec3 w=b+rt*position.x*S.x+vec3(0.,position.y*S.y,0.);vV=w-cameraPosition;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,
   fragmentShader:FOG+`uniform float uStorm,uBk;uniform sampler2D uNz;uniform vec3 uAmb,uKey,uSunDir,uWind;uniform float uTime;varying vec2 vU;varying vec4 vI;varying vec3 vV;varying float vA;${DCOL}void main(){float t=uTime;vec2 s=vI.xy*7.;float a=texture2D(uNz,vec2(vU.x*.55-t*.03,vU.y*.22+t*.012)+s).r,b=texture2D(uNz,vec2(vU.x*1.5-t*.07,vU.y*.5-t*.01)+s*1.7).r;
    float e=smoothstep(0.,.28,vU.x)*smoothstep(1.,.72,vU.x);float m=vI.w>1.5?smoothstep(0.,.5,vU.x)*smoothstep(1.,.5,vU.x)*smoothstep(0.,.3,vU.y)*smoothstep(1.,.5,vU.y)*(.4+b):smoothstep(.34,.92,a*.72+b*.42)*e*pow(max(0.,1.-vU.y),1.4);float o=m*vA*uWind.z*1.9;if(o<.003)discard;
    if(vI.w<1.5){// how far the eye still sees past the sheet before it meets the ground: nothing at the foot, so nothing to cut off
     float h=max(0.,cameraPosition.y+vV.y),gap=h*length(vV)/max(-vV.y,.02*length(vV));float k=1.-exp(-gap/(9.+14.*b));o=.70*(1.-exp(-o*2.1))*k*k;}
    else o=min(o,.62);o*=(1.-.6*uStorm)*(1.-uBk);gl_FragColor=vec4(dcol(vV,a),o);}`});
  this.mesh=new THREE.Mesh(g,this.m);this.mesh.frustumCulled=false;this.mesh.renderOrder=3;
  this.set(1)}
 set(i){this.st=i;this.u.uSt.value=i}
}
// the third way: one layer of dust over the whole playa, walked through at low resolution with the scene's depth, so towers and cars stand in it. Shares the wheel dust's picture and its smooth upscaling
export class DriftLayer{
 constructor(D,low){this.D=D;this.m=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{...D.u,tDepth:{value:null},uInv:{value:new THREE.Matrix4()},uCamW:{value:new THREE.Matrix4()}},vertexShader:'varying vec2 vU;void main(){vU=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader:FOG+`varying vec2 vU;uniform sampler2D uNz,tDepth;uniform mat4 uInv,uCamW;uniform float uStorm,uTime;uniform vec3 uAmb,uKey,uSunDir,uWind;${DCOL}const int N=${low?10:16};
  void main(){gl_FragColor=vec4(0.);vec4 v=uInv*vec4(vU*2.-1.,textureLod(tDepth,vU,0.).r*2.-1.,1.);v.xyz/=v.w;float L=length(v.xyz);vec3 rd=mat3(uCamW)*(v.xyz/L),ro=cameraPosition;const float T=26.;float a=25.,b=min(L,620.);
   if(abs(rd.y)>1e-4){float g=-ro.y/rd.y,h=(T-ro.y)/rd.y;a=max(a,min(g,h));b=min(b,max(g,h));}else if(ro.y>T)return;if(b<=a)return;
   float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))),tr=1.,zd=0.,zw=0.,wa=0.;vec2 dr=vec2(.94,.34)*uWind.x*6.;float la=log(a),r=(log(b)-la)/float(N);
   for(int i=0;i<N;i++){float t=exp(la+(float(i)+j)*r),ds=t*r;vec3 p=ro+rd*t;vec2 q=p.xz-dr;float lod=max(0.,log2(ds*.008*256.)-1.5);
    float n=textureLod(uNz,q*.0037,lod*.5).r*.62+textureLod(uNz,q*.0105+vec2(p.y*.02,p.y*.03-uTime*.006),lod).r*.44,f=textureLod(uNz,q*.041+vec2(p.y*.07,p.y*.1-uTime*.02),lod+1.).r;
    float w=smoothstep(.49,.78,n);if(w<.002)continue;float H=1.2+5.5*w*(.6+.8*f),s=w*exp(-max(p.y,0.)/H)*(.45+1.1*f)*.017*smoothstep(25.,85.,t)*smoothstep(620.,420.,t);float k=1.-exp(-s*uWind.z*ds);zd+=tr*k*t;wa+=tr*k*f;zw+=tr*k;tr*=1.-k;}
   if(zw<.003)return;float o=min(1.-tr,.8)*(1.-.6*uStorm);gl_FragColor=vec4(dcol(rd*(zd/zw),wa/zw)*o,o);}`})}
}
export class Sound{
 constructor(){this.on=false}
 start(){if(this.c){this.c.resume();this.set(true);return}const c=this.c=new(window.AudioContext||window.webkitAudioContext)();const G=(v,to)=>{const g=c.createGain();g.gain.value=v;g.connect(to);return g};this.m=G(0,c.destination);
  const nb=this.nb=c.createBuffer(1,c.sampleRate*2,c.sampleRate),d=nb.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;const noise=()=>{const s=c.createBufferSource();s.buffer=nb;s.loop=true;s.start();return s};const F=(ty,f,q,to)=>{const b=c.createBiquadFilter();b.type=ty;b.frequency.value=f;b.Q.value=q;b.connect(to);return b};
  // the engine: a low uneven rumble that pulses with each firing. tick() sets its size, so a bus is deeper than a cart
  this.eg=G(0,this.m);const lp=this.lp=F('lowpass',200,.9,this.eg),lope=this.lope=G(.75,lp);this.o=[1,.5,2,3.01].map((k,i)=>{const o=c.createOscillator();o.type=['sawtooth','triangle','sawtooth','triangle'][i];o.connect(G([.42,.55,.20,.10][i],lope));o.start();return[o,k]});
  this.am=c.createOscillator();this.am.type='sine';this.am.connect(G(.25,lope.gain));this.am.start();noise().connect(F('lowpass',150,.7,G(.5,lope)));
  this.wg=G(.02,this.m);noise().connect(this.wf=F('lowpass',300,.4,this.wg));this.fg=G(0,this.m);noise().connect(this.ff=F('lowpass',700,.5,this.fg));noise().connect(F('bandpass',110,.8,G(2.2,this.fg)));
  this.wd=G(0,this.m);noise().connect(this.wdf=F('bandpass',300,.7,F('lowpass',700,.5,this.wd)));this.r0=this.r1=this.hitAt=this.walked=0;
  this.music=new Music(c,G(1.35,this.m),matchMedia('(pointer:coarse)').matches?1:2);
  // a sound camp far away, heard through the dust
  this.bg=G(0,F('lowpass',150,.6,this.m));const beat=()=>{if(this.c.state=='running'&&this.on){const t=c.currentTime+.05;for(let i=0;i<2;i++){const o=c.createOscillator(),g=G(0,this.bg),s=t+i*.5;o.frequency.setValueAtTime(120,s);o.frequency.exponentialRampToValueAtTime(42,s+.09);g.gain.setValueAtTime(.9,s);g.gain.exponentialRampToValueAtTime(.001,s+.32);o.connect(g);o.start(s);o.stop(s+.34);const b=c.createOscillator(),h=G(0,this.bg);b.type='triangle';b.frequency.value=[55,55,65.4,49][(Math.floor(t)+i)%4];h.gain.setValueAtTime(0,s+.24);h.gain.linearRampToValueAtTime(.4,s+.27);h.gain.linearRampToValueAtTime(0,s+.47);b.connect(h);b.start(s+.2);b.stop(s+.5)}}};setInterval(beat,1000);this.set(true)}
 set(v){this.on=v;if(this.c)this.m.gain.setTargetAtTime(v?.55:0,this.c.currentTime,.15)}
 // car: its entry in cars.js. k is its size, el marks an electric car, walk one with legs instead of wheels
 tick(rpm,load,v,fire,bass,drive,rattle=0,wind=0,car=null){if(!this.c||this.c.state!='running')return;const t=this.c.currentTime,s=(p,x,k=.05)=>p.setTargetAtTime(x,t,k),big=Math.min(1,Math.max(0,((car?.k??1)-.9)/1.9)),el=car?.el,walk=car?.walk;
  const f=el?70+rpm*120:(27-5*big)+rpm*(44-16*big);for(const[o,k]of this.o)s(o.frequency,f*k,.09);s(this.am.frequency,el?6:f*.5,.09);s(this.lp.frequency,(el?230:190-40*big)+rpm*190+load*110,.09);
  s(this.eg.gain,drive&&!walk&&!car?.bike?(el?.07:.15+.02*big)*(.62+.25*load+.35*rpm):0,.15);
  s(this.wg.gain,.010+Math.min(.05,v*.0035),.25);s(this.wf.frequency,170+v*11);s(this.fg.gain,Math.min(1.1,fire),.05);s(this.bg.gain,bass,.4);
  // the suspension: one soft thump at the top of a real jolt, never a constant hiss
  if(drive&&!walk&&!car?.bike&&this.r1>this.r0&&this.r1>=rattle&&this.r1>.085&&v>.7&&t-this.hitAt>.24+.25*Math.random()){this.hitAt=t;this.bump(Math.min(1,.22+this.r1*1.5),big)}this.r0=this.r1;this.r1=rattle;
  if(walk&&drive&&v>.15){const n=Math.floor(this.legs=(this.legs||0)+Math.min(.1,t-(this.lt||t))*(1.6+v*2.2));if(n!=this.walked){this.walked=n;this.bump(n%3?.20:.30,.1)}}this.lt=t;
  s(this.wd.gain,wind*wind*(.10+.05*Math.sin(t*.7)*Math.sin(t*.23)),.4);s(this.wdf.frequency,270+90*Math.sin(t*.31),.4);this.music.tick()}
 bump(v,big){if(!this.on)return;const c=this.c,t=c.currentTime,o=c.createOscillator(),g=c.createGain(),b=c.createBiquadFilter(),s=c.createBufferSource(),h=c.createGain(),f=(96-26*big)*(.92+.16*Math.random());o.frequency.setValueAtTime(f*1.5,t);o.frequency.exponentialRampToValueAtTime(f*.62,t+.11);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.34*v,t+.007);g.gain.exponentialRampToValueAtTime(.001,t+.24);o.connect(g);g.connect(this.m);o.start(t);o.stop(t+.26);
  s.buffer=this.nb;b.type='lowpass';b.frequency.value=300;h.gain.setValueAtTime(.30*v,t);h.gain.exponentialRampToValueAtTime(.001,t+.09);s.connect(b);b.connect(h);h.connect(this.m);s.start(t,Math.random()*1.5);s.stop(t+.1)}
 whoomp(v,pan=0){if(!this.c||!this.on)return;const c=this.c,t=c.currentTime,g=c.createGain(),b=c.createBiquadFilter(),s=c.createBufferSource();s.buffer=this.nb;b.type='lowpass';b.frequency.setValueAtTime(240,t);b.frequency.exponentialRampToValueAtTime(1500,t+.12);b.frequency.exponentialRampToValueAtTime(180,t+1.1);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.05);g.gain.exponentialRampToValueAtTime(.001,t+1.2);s.connect(b);b.connect(g);g.connect(this.m);s.start(t,Math.random()*.7);s.stop(t+1.25);const o=c.createOscillator(),h=c.createGain();o.frequency.setValueAtTime(78,t);o.frequency.exponentialRampToValueAtTime(34,t+.35);h.gain.setValueAtTime(v*.8,t);h.gain.exponentialRampToValueAtTime(.001,t+.4);o.connect(h);h.connect(this.m);o.start(t);o.stop(t+.42)}
 // three-note steam whistle that sounds while the button is held
 whistle(){if(!this.c)return;const c=this.c,t=c.currentTime,g=this.wh=c.createGain();g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.13,t+.12);g.connect(this.m);this.whO=[466,587,698].map(f=>{const o=c.createOscillator();o.type='triangle';o.frequency.setValueAtTime(f*.82,t);o.frequency.exponentialRampToValueAtTime(f,t+.22);const l=c.createOscillator(),lg=c.createGain();l.frequency.value=5.5;lg.gain.value=f*.006;l.connect(lg);lg.connect(o.frequency);o.connect(g);o.start(t);l.start(t);return[o,l]});const n=c.createBufferSource();n.buffer=this.nb;n.loop=true;const f=c.createBiquadFilter();f.type='bandpass';f.frequency.value=2600;f.Q.value=.7;const ng=c.createGain();ng.gain.value=.8;n.connect(f);f.connect(ng);ng.connect(g);n.start(t);this.whO.push([n])}
 whistleOff(){if(!this.wh)return;const t=this.c.currentTime;this.wh.gain.cancelScheduledValues(t);this.wh.gain.setTargetAtTime(0,t,.09);for(const a of this.whO)for(const o of a)o.stop(t+.6);this.wh=null}
 horn(){if(!this.c)return;const c=this.c,t=c.currentTime;for(const f of[311,392]){const o=c.createOscillator(),g=c.createGain();o.type='sawtooth';o.frequency.setValueAtTime(f*.8,t);o.frequency.linearRampToValueAtTime(f,t+.07);o.frequency.linearRampToValueAtTime(f*.72,t+.55);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.16,t+.03);g.gain.linearRampToValueAtTime(0,t+.58);const b=c.createBiquadFilter();b.type='bandpass';b.frequency.value=900;b.Q.value=.9;o.connect(b);b.connect(g);g.connect(this.m);o.start(t);o.stop(t+.6)}}
}
