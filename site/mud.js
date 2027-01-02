// After the rain: soaked clay, standing water that mirrors the cars and the sky, ruts that fill up, and mud off the wheels.
// Everything runs from one number, wet, 0 to 1. At 0 the ground shader skips all of it.
import * as THREE from 'three';
import {shared} from './sky.js';
const G=9.8,LV=.545; // LV: height of the water surface in the ground's own noise
export const wetU={uWet:{value:0},uWetK:{value:0},uKick:{value:new THREE.Vector4(0,0,9,0)}};
// last line of the ground's onBeforeCompile. Only leans on three's own include names plus p, dist, gTrk, gRut, uNz, uMir and uMirM
export function wetGround(s){Object.assign(s.uniforms,wetU);let f=s.fragmentShader;const put=(a,b)=>{if(!f.includes(a))console.error('mud: no anchor '+a);f=f.replace(a,()=>b+'\n'+a)};
 f=f.replace(/uniform float ([\w,]*),uWet;/,'uniform float $1;');
 put('void main() {',`uniform float uWet,uWetK;uniform vec4 uKick;uniform float uTime;float gPud,gFilm,gDip;vec2 gRdg;
float lump(vec2 p){float a=texture2D(uNz,p*.19,1.6).r,b=texture2D(uNz,p.yx*.57+.3,1.3).r;return smoothstep(.30,.72,a)*.62+smoothstep(.42,.66,b)*.38;}
// each layer is turned its own way and pushed about by the one before, or the noise's square grid shows from the air
float basin(vec2 p){float a=texture2D(uNz,vec2(p.x*.921+p.y*.391,p.y*.921-p.x*.391)*.0067+.13).r,b=texture2D(uNz,vec2(p.x*.8+p.y*.6,p.y*.8-p.x*.6)*.021+.51+a*vec2(1.,-.6)).r;return a*.24+b*.42+texture2D(uNz,vec2(p.x*.292-p.y*.956,p.y*.292+p.x*.956)*.083+.77+b*vec2(1.4,.98)).r*.34;}`);
 // colour: damp clay is dark and grey, the last high spots are drying out pale, the water is milky with silt
 put('#include <color_fragment>',` gPud=gFilm=gDip=0.;gRdg=vec2(0.);float near_=0.;
 if(uWet>.001){near_=1.-smoothstep(18.,85.,dist);float lu=lump(p),h=basin(p)+(lu-.5)*.10*near_+(gTrk<0.?gTrk*.42:gTrk*.10);float lv=mix(.10,${LV},uWet),w=.010+.05*smoothstep(30.,400.,dist);
  gPud=smoothstep(lv+w,lv-w,h)*smoothstep(0.,.35,uWet);gFilm=uWet*smoothstep(lv+.30,lv+.02,h);
  vec3 c=diffuseColor.rgb,mud=vec3(dot(c,vec3(.3,.5,.2)))*vec3(1.08,1.0,.90);mud=mix(mix(c,mud,.55),vec3(.40,.352,.285)*(.72+.5*n1),.72*near_+.1)*mix(.95,.62,gFilm)*(1.-.24*near_*smoothstep(.6,.2,lu));
  float dp=clamp((lv-h)*9.,0.,1.);vec3 wa=mix(mud,vec3(.30,.262,.215),clamp(dp*1.6,0.,.92));diffuseColor.rgb=mix(c,mix(mud,wa,gPud),uWet);
// where a tire stands: dark water around the print, a lip of clay squeezed up beside it
  if(dist<45.)for(int i=0;i<4;i++){vec2 q=p-uCar[i].xy;vec2 w=abs(vec2(dot(q,vec2(uCar[i].z,-uCar[i].w))-uWh[i].w,dot(q,vec2(uCar[i].w,uCar[i].z))))-uWh[i].xy;if(max(abs(w.x),abs(w.y))>.95)continue;
   w=abs(w)-vec2(.15,uWh[i].z-.03);float a=gV(mat2(.8,.6,-.6,.8)*p*9.),b=gV(mat2(.5,.866,-.866,.5)*p*21.+a*2.5)*.65+gV(mat2(.94,-.34,.34,.94)*p*47.+a*3.)*.35,d=length(max(w,0.))+min(max(w.x,w.y),0.)+(a-.5)*.10+(b-.5)*.035;
   float in_=1.-smoothstep(-.01,.05,d),lip=smoothstep(-.01,.06,d)*(1.-smoothstep(.06,.24,d))*smoothstep(.15,.55,a*.6+b*.5),ht=lip*(.020+.012*b)*uWet;
   vec2 px=dFdx(p),py=dFdy(p);float hx=dFdx(ht),hy=dFdy(ht),dt_=px.x*py.y-px.y*py.x;if(abs(dt_)>1e-9)gRdg+=clamp(vec2(hx*py.y-hy*px.y,hy*px.x-hx*py.x)/dt_,-.30,.30);
   gDip=max(gDip,max(.85*exp(-max(d,0.)*7.)*(1.-lip),lip*.6)*uWet);gPud*=1.-max(lip,in_);gFilm=mix(gFilm,1.,in_*uWet);
   diffuseColor.rgb*=1.-uWet*(.55*in_+.34*exp(-max(d,0.)*6.)*(1.-lip));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.225,.180,.118)*(.75+.6*b),lip*.75*uWet);}}`);
 // shape: rain melts the cracks and leaves lumps; water lies flat apart from a breath of wind and the bass
 put('#include <emissivemap_fragment>',` vec2 rip=vec2(0.);if(uWet>.001){vec3 n0=normalize((vec4(normal,0.)*viewMatrix).xyz);vec2 g=vec2(0.);
  if(near_>.01){float e=.045,a=lump(p);g=vec2(lump(p+vec2(e,0.))-a,lump(p+vec2(0.,e))-a)/e*.042*near_;}
  vec3 nm=normalize(vec3(n0.x*.3-g.x+gRut.x*-.5-gRdg.x,1.,n0.z*.3-g.y+gRut.y*-.5-gRdg.y));
  if(dist<120.){vec2 t=vec2(uTime*.021,uTime*.013);rip=(vec2(texture2D(uNz,p*.31+t).r,texture2D(uNz,p.yx*.37-t).r)-.5)*.010;
   vec2 q=p-uKick.xy;float r=length(q),x=r-1.5-uKick.z*9.;rip+=q/max(r,.1)*sin(x*7.)*exp(-x*x*.35)*uKick.w*exp(-uKick.z*2.2)*.035;}
  vec3 wn_=normalize(mix(nm,vec3(rip.x,1.,rip.y),gPud));wn_=normalize(mix(n0,wn_,uWet));normal=normalize((viewMatrix*vec4(wn_,0.)).xyz);
  roughnessFactor=mix(roughnessFactor,mix(mix(.72,.36,gFilm),.10,gPud),uWet);}`);
 // reflections: a clear picture in the water, a smear on the film of wet clay. With mirrors off, both read the sky
 put('vec3 totalDiffuse =',` if(uWet>.001){vec3 vd=normalize(-vFogDir),wv=normalize((vec4(normal,0.)*viewMatrix).xyz);float cs=clamp(vd.y,0.,1.),fr=pow(1.-cs,5.);
  vec3 sk=skyAt(vec3(-vd.x+rip.x*3.,max(vd.y,.01),-vd.z+rip.y*3.)),sh=skyAt(vec3(-vd.x+wv.x*.6,max(vd.y,.01)+.12,-vd.z+wv.z*.6));
  if(uWetK>.001){vec4 mp=uMirM*vec4(vW,1.);vec2 q=mp.xy/mp.w,sl=wv.xz*near_*.06;float far_=smoothstep(4.,60.,dist);
   vec3 m0=min(max(vec3(0.),textureLod(uMir,q+rip*mix(1.6,.5,far_),mix(.4,0.,far_)).rgb),40.);
   vec3 m1=vec3(0.);if(gPud<.99)for(int i=0;i<4;i++){float o=(float(i)-1.2)*.030;m1+=min(max(vec3(0.),textureLod(uMir,q+sl+vec2(0.,o),3.3).rgb),14.)*.25;}
   sk=mix(sk,m0,uWetK);sh=mix(sh,m1,uWetK);}
  float Fw=.022+.978*fr,Fm=(.018+.42*fr)*gFilm;float keep=1.-uWet*mix(.55*gFilm,1.,gPud);
  reflectedLight.indirectSpecular*=1.-uWet;reflectedLight.directSpecular*=mix(1.,keep,uWetK);
  reflectedLight.directDiffuse*=1.-uWet*gPud*Fw;reflectedLight.indirectDiffuse*=1.-uWet*gPud*Fw;
  reflectedLight.indirectSpecular+=uWet*mix(sh*Fm,sk*Fw,gPud)*(1.-gDip);}`);
 s.uniforms.uTime=shared.uTime;s.fragmentShader=f}
// heavier, broken cloud left over from the storm. Call once, right after new Sky(R)
export function wetSky(sky){for(const m of[sky.mat,sky.envScene.children[0].material]){m.uniforms.uWet=wetU.uWet;m.fragmentShader=m.fragmentShader.replace('uniform float uNight,uTime,','uniform float uWet,uNight,uTime,').replace('float wetK=0.','float wetK=uWet');m.needsUpdate=true}}
export class Mud{
 // dust: the dust Puffs, whose light the mud shares. nz: the ground's noise texture, so wheels know where the water is
 constructor(nz,dust,low){this.to=0;this.wet=0;this.t=0;this.nz=nz.image;this.n=low?140:360;this.i=0;
  const n=this.n,g=this.g=new THREE.BufferGeometry();this.P=new THREE.BufferAttribute(new Float32Array(n*4).fill(-99),4);this.V=new THREE.BufferAttribute(new Float32Array(n*4),4);for(const a of[this.P,this.V])a.setUsage(THREE.DynamicDrawUsage);
  g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(n*3),3));g.setAttribute('a',this.P);g.setAttribute('v',this.V);const u=dust.m.uniforms;
  // each drop flies its own arc in the vertex shader, so the page only writes the ones it throws
  this.m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,uniforms:{uT:{value:0},uH:{value:800},uAmb:u.uAmb,uKey:u.uKey,uGL:u.uGL,uGC:u.uGC},
   vertexShader:`attribute vec4 a,v;varying vec3 vL;varying float vA;uniform float uT,uH;uniform vec3 uAmb,uKey;uniform sampler2D uGL;uniform vec4 uGC;void main(){float t=uT-a.w,sz=abs(v.w);vec3 p=a.xyz+v.xyz*t;p.y-=${(G/2).toFixed(1)}*t*t;vA=t<0.||t>2.||p.y<0.?0.:1.;vec4 q=viewMatrix*vec4(p,1.);gl_Position=projectionMatrix*q;if(vA<.5)gl_Position=vec4(2.,2.,2.,1.);
    float s=sz*uH*projectionMatrix[1][1]*.5/max(.1,-q.z);gl_PointSize=clamp(s,1.,26.);vA*=min(1.,s);vec2 g=(p.xz-uGC.xy)*uGC.z+.5;vec3 li=uAmb+uKey*.55+textureLod(uGL,clamp(g,0.,1.),0.).rgb*.5;vL=li*(v.w<0.?vec3(.62,.60,.56):vec3(.23,.19,.14));}`,
   fragmentShader:'varying vec3 vL;varying float vA;void main(){vec2 c=gl_PointCoord*2.-1.;float r=dot(c,c);if(r>1.)discard;gl_FragColor=vec4(vL*(.65+.6*max(0.,-c.y)+1.2*pow(max(0.,1.-length(c-vec2(-.3,-.4))*2.2),2.)),vA*smoothstep(1.,.6,r));}'});
  this.mesh=new THREE.Points(g,this.m);this.mesh.frustumCulled=false;this.mesh.renderOrder=5;this.mesh.visible=false}
 get dry(){return 1-this.wet}
 tex(x,y){const{data,width:w}=this.nz,X=(x-Math.floor(x))*w-.5,Y=(y-Math.floor(y))*w-.5,i=Math.floor(X),j=Math.floor(Y),f=X-i,g=Y-j,r=(a,b)=>data[(((b+w)%w)*w+(a+w)%w)*4]/255;return(r(i,j)*(1-f)+r(i+1,j)*f)*(1-g)+(r(i,j+1)*(1-f)+r(i+1,j+1)*f)*g}
 // 1 in standing water, 0 on clay: the same sum the shader does
 pool(x,z){if(this.wet<.35)return 0;const a=this.tex((x*.921+z*.391)*.0067+.13,(z*.921-x*.391)*.0067+.13),b=this.tex((x*.8+z*.6)*.021+.51+a,(z*.8-x*.6)*.021+.51-a*.6),h=a*.24+b*.42+this.tex((x*.292-z*.956)*.083+.77+b*1.4,(z*.292+x*.956)*.083+.77+b*.98)*.34;return THREE.MathUtils.smoothstep(LV-h,-.012,.03)}
 // how the clay changes the driving: less bite, less push, more drag
 get grip(){return 1-.62*this.wet}get push(){return 1-.30*this.wet}get drag(){return .55*this.wet}
 // one wheel throwing mud. w: its place, vx vz: the car's speed, sp: wheel speed with sliding, k: size of the car
 fling(w,vx,vz,sp,dt,k=1){if(this.wet<.3||sp<1)return;const pl=this.pool(w.x,w.z),l=Math.hypot(vx,vz)||1;let n=dt*(sp*5+pl*sp*14)*this.wet;while(n>Math.random()){n--;const wa=Math.random()<pl*.75,up=(.5+Math.random()*.9)*Math.min(4.2,1+sp*.26),bk=(.05+Math.random()*.35)*sp,sd=(Math.random()-.5)*(wa?.7:.28)*Math.min(sp,7),i=this.i=(this.i+1)%this.n;
   this.P.setXYZW(i,w.x+(Math.random()-.5)*.2*k,.05,w.z+(Math.random()-.5)*.2*k,this.t);this.V.setXYZW(i,vx*.55-vx/l*bk-vz/l*sd,up,vz*.55-vz/l*bk+vx/l*sd,(.008+Math.random()**3*.034)*(wa?-1:1));this.hot=1}}
 // the bass runs a ring across the puddles
 kick(x,z,a=1){wetU.uKick.value.set(x,z,0,a)}
 // returns true while the wetness is changing, when the sky light has to be worked out again
 update(dt,h){this.t+=dt;const c=this.wet!=this.to;if(c){this.wet+=THREE.MathUtils.clamp(this.to-this.wet,-dt*.4,dt*.4)}wetU.uWet.value=this.wet;wetU.uKick.value.z+=dt;this.m.uniforms.uT.value=this.t;this.m.uniforms.uH.value=h;this.mesh.visible=this.wet>.02;if(this.hot){this.P.needsUpdate=this.V.needsUpdate=true;this.hot=0}return c}
 // tyres hissing and sucking at the clay
 sound(snd,v,pool){const c=snd.c;if(!c||!snd.nb)return;if(!this.sg){if(!this.wet)return;const s=c.createBufferSource(),f=this.sf=c.createBiquadFilter(),g=this.sg=c.createGain();s.buffer=snd.nb;s.loop=true;f.type='bandpass';f.frequency.value=800;f.Q.value=.8;g.gain.value=0;s.connect(f);f.connect(g);g.connect(snd.m);s.start()}
  this.sg.gain.setTargetAtTime(this.wet*Math.min(.15,v*.012)*(.75+.8*pool),c.currentTime,.12);this.sf.frequency.setTargetAtTime(300+v*24+pool*420,c.currentTime,.08)}
}
