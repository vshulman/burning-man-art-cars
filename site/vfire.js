// Fire with real depth: each burst is a small volume of hot gas that the shader walks through, so it has a lit core, dark soot and
// folds that shift as the camera moves. One shader makes all the styles; the numbers in STYLES tell them apart.
import * as THREE from 'three';import {shared} from './sky.js';
export const STYLES=[
 {n:'Fireball'},
 {n:'Rolling',life:1.55,k:[1.0,.55,1.0,0]},          // k: size, soot, raggedness, mode (0 burst, 1 jet)
 {n:'Torch',jet:1,k:[1.0,.18,.85,1]},
 {n:'Smoky',life:2.7,k:[1.05,2.3,1.05,0]},
 {n:'Embers',jet:1,k:[.72,.05,1.7,1],spark:1}];
// tiling noise volume: r soft clouds, g cauliflower billows
export function noise3(N=48){const d=new Uint8Array(N*N*N*4),rnd=s=>{let x=s;return()=>(x=(x*16807)%2147483647)/2147483647},r=rnd(77);
 const lat=f=>{const a=new Float32Array(f*f*f);for(let i=0;i<a.length;i++)a[i]=r();return(x,y,z)=>{const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z),s=t=>t*t*(3-2*t),u=s(x-X),v=s(y-Y),w=s(z-Z),g=(i,j,k)=>a[((X+i)%f)+((Y+j)%f)*f+((Z+k)%f)*f*f],l=(p,q,t)=>p+(q-p)*t;return l(l(l(g(0,0,0),g(1,0,0),u),l(g(0,1,0),g(1,1,0),u),v),l(l(g(0,0,1),g(1,0,1),u),l(g(0,1,1),g(1,1,1),u),v),w)}};
 const cell=f=>{const P=new Float32Array(f*f*f*3);for(let i=0;i<P.length;i++)P[i]=r();return(x,y,z)=>{const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z);let m=9;for(let i=-1;i<2;i++)for(let j=-1;j<2;j++)for(let k=-1;k<2;k++){const o=(((X+i+f)%f)+((Y+j+f)%f)*f+((Z+k+f)%f)*f*f)*3,a=X+i+P[o]-x,b=Y+j+P[o+1]-y,c=Z+k+P[o+2]-z;m=Math.min(m,a*a+b*b+c*c)}return Math.max(0,1-Math.sqrt(m))}};
 const L=[4,8,16].map(lat),C=[4,9].map(cell);let o=0;for(let z=0;z<N;z++)for(let y=0;y<N;y++)for(let x=0;x<N;x++){const q=(f,g)=>g(x/N*f,y/N*f,z/N*f);const a=q(4,L[0])*.55+q(8,L[1])*.3+q(16,L[2])*.15,b=q(4,C[0])*.65+q(9,C[1])*.35;d[o++]=Math.min(255,Math.max(0,(a-.5)*1.5+.5)*255);d[o++]=Math.min(255,b*1.35*255);d[o++]=0;d[o++]=255}
 const t=new THREE.Data3DTexture(d,N,N,N);t.format=THREE.RGBAFormat;t.minFilter=t.magFilter=THREE.LinearFilter;t.wrapS=t.wrapT=t.wrapR=THREE.RepeatWrapping;t.unpackAlignment=1;t.needsUpdate=true;return t}
export class VFire{
 constructor(n,low,noise,amb,key){this.n=n;this.b=[];this.jets={};this.lum=0;this.noise=noise;
  const g=new THREE.InstancedBufferGeometry(),q=new THREE.PlaneGeometry(2,2);g.index=q.index;g.attributes.position=q.attributes.position;const at=k=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute(k,a);return a};this.A=at('ia');this.B=at('ib');this.C=at('ic');this.K=at('ik');g.instanceCount=0;this.g=g;
  this.m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:{uN:{value:noise},uSt:{value:low?16:34},uTime:shared.uTime,uNight:shared.uNight,uAmb:amb,uKey:key,uSunDir:shared.uSunDir},
   vertexShader:`attribute vec4 ia,ib,ic,ik;varying vec3 vW;varying vec4 vA,vB,vC,vK,vS;
    // vS: centre height, puff radius, tail height, top
    void main(){vA=ia;vB=ib;vC=ic;vK=ik;float s=ia.w,a=ib.x;float R,cy,tl,top;
     if(ik.w<.5){float t=a*ib.y;R=s*(.26+1.15*(1.-exp(-2.3*t)))*(1.+.16*t);cy=s*(.25+4.1*(1.-exp(-1.45*t))+.35*t);tl=s*max(0.,t-.20)*3.6;top=cy+R*1.35;}
     else{top=s*5.4*(1.-exp(-7.*a))*(.93+.07*sin(a*17.+ib.z*30.));R=s*.75;cy=top*.5;tl=ib.y>0.?ib.y*s*10.:0.;}
     vS=vec4(cy,R,tl,top);float H=(top+.2)*.5;vec3 c=ia.xyz+vec3(ic.xy*(ik.w<.5?cy:H),H).xzy;float sz=max(H,R*1.6)*1.12+length(ic.xy)*H;
     vec3 f=normalize(cameraPosition-c),r=normalize(vec3(f.z,0.,-f.x)+vec3(1e-5,0.,0.)),u=cross(f,r);vec3 w=c+(r*position.x+u*position.y)*sz;vW=w;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,
   fragmentShader:`precision highp sampler3D;uniform sampler3D uN;uniform int uSt;uniform float uTime,uNight;uniform vec3 uAmb,uKey,uSunDir;varying vec3 vW;varying vec4 vA,vB,vC,vK,vS;
    vec3 heat(float t){vec3 c=mix(vec3(.40,.010,.0),vec3(1.,.085,.002),smoothstep(.12,.42,t));c=mix(c,vec3(1.,.20,.008),smoothstep(.38,.70,t));return mix(c,vec3(1.,.36,.05),smoothstep(.70,1.,t));}
    float fd(vec3 p,out float T){float s=vA.w,rg=vK.z,sd=vB.z;
     if(vK.w<.5){float t=vB.x*vB.y,cy=vS.x,R=vS.y;vec3 c=vec3(vC.x*cy,cy,vC.y*cy);vec3 q=(p-c)/R;
      // the ball turns itself inside out as it climbs, like a smoke ring
      float rh=length(q.xz);vec2 v=vec2(rh-.52,q.y);float an=1.7*(1.-exp(-1.1*t))*smoothstep(1.7,.0,length(v));float cs=cos(an),sn=sin(an);v=mat2(cs,-sn,sn,cs)*v;vec2 dr=q.xz/max(rh,1e-3);vec3 r=vec3(dr.x*(v.x+.52),v.y,dr.y*(v.x+.52));
      float d=1.-length(q*vec3(1.,1.08,1.));d-=smoothstep(.86,1.28,length(q))*1.5;float y=(p.y-vS.z)/max(.01,cy-vS.z);vec2 ax=p.xz-vC.xy*p.y;float st=1.-length(ax)/(R*(.16+.42*smoothstep(0.,1.,p.y/cy)));d=max(d,min(st,1.)*.75-(1.-smoothstep(0.,.40,y))*1.1-smoothstep(cy-R*.35,cy+R*.45,p.y)*1.3);
      if(d*1.+.97*rg<.1)return 0.;
      float n=texture(uN,r*.21+sd*vec3(1.,3.7,7.1)).r,w=texture(uN,r*.36+sd*vec3(5.3,1.9,2.3)-vec3(0.,t*.05,0.)).g,w2=texture(uN,r*.86+sd*vec3(2.1,8.3,4.7)).g;
      float f=d+((n-.5)*.75+(w-.55)*.85+(w2-.5)*.42)*rg-.10-.16*t*t/(1.+.5*vK.y)-smoothstep(1.0,1.28,length(q.xz))*1.5;f=min(f,(s*.10+p.y*.95-length(ax))/s*2.2);
      T=clamp(.80+f*.30-t*(.42+.03*vK.y)+(w-.55)*1.25+(w2-.5)*.55-(1.-smoothstep(.0,.34,f))*.22,0.,1.);return smoothstep(.0,.20,f)*smoothstep(1.,.72,vB.x*1.0)*1.0;}
     float L=max(vS.w,.01),y=p.y/L;if(y<0.||y>1.35)return 0.;float ph=uTime*7.5+sd*40.;
     vec2 ax=vC.xy*pow(y,1.6)*L+vec2(sin(y*5.-ph*.55),cos(y*4.3-ph*.47))*.13*y*s;float r=s*(.07+.78*pow(y,.72)*(1.-.45*smoothstep(.6,1.2,y)));vec3 q=vec3(p.xz-ax,p.y*.52-uTime*s*3.6).xzy/s;
float d=1.-length(p.xz-ax)/r;
     float br=.25+.95*y;if(d*.95+1.25*br*rg*max(1.,rg)<.04)return 0.;
     float n=texture(uN,q*.24+sd).r,w=texture(uN,q*.46+sd*3.1).g,w2=texture(uN,q*1.05+sd*5.7).g;float f=d*.95+((n-.5)*1.25+(w-.52)*.9+(w2-.5)*.45*rg)*br*rg-smoothstep(.40,1.04,y)*1.55-.04;f*=smoothstep(vS.z,vS.z+.5*s,p.y+.02);
     T=clamp(.86-.42*y+f*.30+(w-.55)*1.0*br+(w2-.5)*.4*br-(1.-smoothstep(0.,.4,f))*.22,0.,1.);return smoothstep(0.,.24,f);}
    void main(){vec3 ro=cameraPosition-vA.xyz,rd=normalize(vW-cameraPosition);float R=vS.y,H=vS.w+.15*vA.w;vec3 sh=vec3(vC.x,0.,vC.y)*(vK.w<.5?vS.x:H*.9);float pad=vK.w<.5?R*1.35:R*1.25;
     vec3 lo=min(vec3(0.),sh)-vec3(pad,0.,pad),hi=max(vec3(0.),sh)+vec3(pad,H,pad);lo.y=0.;vec3 iv=1./(rd+vec3(1e-6)),a=(lo-ro)*iv,b=(hi-ro)*iv,mn=min(a,b),mx=max(a,b);float t0=max(max(mn.x,mn.y),max(mn.z,0.)),t1=min(mx.x,min(mx.y,mx.z));if(t1<=t0)discard;
     int N=uSt;float ds=(t1-t0)/float(N),j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))+uTime*3.1));vec3 col=vec3(0.);float tr=1.,s=vA.w;float gE=mix(3.6,1.25,uNight),so=vK.y;
     vec3 sky=uAmb*.9+uKey*(.35+.5*max(0.,dot(rd,uSunDir)));
     for(int i=0;i<N;i++){vec3 p=ro+rd*(t0+(float(i)+j)*ds);float T,d=fd(p,T);if(d>.003){float hot=smoothstep(.20,.58,T);float sg=d*(4.2+so*2.6*(1.-hot))/s;float k=1.-exp(-sg*ds);
       // soot is lit by the sky and by the fire below it
       vec3 smk=vec3(.055,.047,.042)*(1.+.6*(1.-so*.3))*(sky+vec3(1.,.26,.05)*.55*exp(-max(0.,p.y-vS.z)/(s*2.6)));vec3 e=heat(T)*(.05+1.9*pow(T,4.4))*gE*hot+smk*(1.-hot);col+=tr*k*e;tr*=1.-k;if(tr<.02)break;}}
     float al=(1.-tr);if(al<.004)discard;if(vK.w>.5){float y=clamp(dot(vW-vA.xyz,vec3(0.,1.,0.))/s,0.,1.);col=mix(vec3(.05,.16,.9)*al*mix(.5,1.2,uNight),col,smoothstep(.10,.55,y));}
     gl_FragColor=vec4(col,al*mix(1.,.72+.28*min(1.,so),uNight));}`});
  this.mesh=new THREE.Mesh(g,this.m);this.mesh.frustumCulled=false;this.mesh.renderOrder=6;this.mesh.visible=false;
  // sparks: short bright streaks thrown up by the heat
  const S=this.S=low?120:420;this.sp=Array.from({length:S},()=>({l:0}));this.si=0;const h=new THREE.BufferGeometry();this.P=new THREE.BufferAttribute(new Float32Array(S*6),3).setUsage(THREE.DynamicDrawUsage);this.Q=new THREE.BufferAttribute(new Float32Array(S*2),1).setUsage(THREE.DynamicDrawUsage);h.setAttribute('position',this.P);h.setAttribute('q',this.Q);
  this.sparks=new THREE.LineSegments(h,new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,blending:THREE.AdditiveBlending,uniforms:{uNight:shared.uNight},vertexShader:'attribute float q;varying float v;void main(){v=q;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}',fragmentShader:'varying float v;uniform float uNight;void main(){if(v<.01)discard;gl_FragColor=vec4(mix(vec3(1.,.12,.01),vec3(1.,.55,.16),v)*v*mix(9.,7.,uNight),1.);}'}));this.sparks.frustumCulled=false;this.sparks.renderOrder=7;this.sparks.visible=false}
 spark(x,y,z,s,vx,vz){const p=this.sp[this.si=(this.si+1)%this.S],a=Math.random()*6.28,r=Math.random()*1.5*s;Object.assign(p,{x:x+Math.cos(a)*r*.15,y,z:z+Math.sin(a)*r*.15,vx:vx+Math.cos(a)*r,vy:s*(4.5+Math.random()*5),vz:vz+Math.sin(a)*r,l:1,d:.35+Math.random()*.5,w:Math.random()*6})}
 // one fireball
 burst(o,st){const T=STYLES[st];if(this.b.length>=this.n)this.b.shift();this.b.push({a:0,life:T.life,seed:Math.random(),k:T.k,...o});if(o.s)for(let i=0;i<7;i++)this.spark(o.x,o.y+o.s*.6,o.z,o.s,o.vx||0,o.vz||0)}
 // a flame that burns for as long as the button is held
 hold(id,o,st,dt){const T=STYLES[st];let j=this.jets[id];if(!j||j.rel>0)j=this.jets[id]={a:0,rel:0,seed:Math.random(),k:T.k,st};Object.assign(j,o,{live:1});if(Math.random()<dt*(T.spark?95:9))this.spark(o.x,o.y+o.s*(.4+Math.random()),o.z,o.s,o.vx||0,o.vz||0)}
 update(dt,cam,wind){const L=[];this.b=this.b.filter(p=>(p.a+=dt)<p.life);for(const p of this.b){p.x+=(p.vx||0)*dt*Math.exp(-p.a*1.5);p.z+=(p.vz||0)*dt*Math.exp(-p.a*1.5);L.push([p.x,p.y,p.z,p.s*p.k[0],p.a/p.life,p.life,p.seed,0,p.tx+wind[0]*p.a*.10,p.tz+wind[1]*p.a*.10,0,0,...p.k])}
  for(const n in this.jets){const p=this.jets[n];p.a+=dt;if(!p.live)p.rel+=dt;p.live=0;if(p.rel>.75){delete this.jets[n];continue}L.push([p.x,p.y,p.z,p.s*p.k[0],p.a,p.rel,p.seed,0,p.tx+wind[0]*.12,p.tz+wind[1]*.12,0,0,...p.k])}
  L.sort((a,b)=>(b[0]-cam.x)**2+(b[2]-cam.z)**2-(a[0]-cam.x)**2-(a[2]-cam.z)**2);const n=Math.min(this.n,L.length);for(let i=0;i<n;i++){const q=L[i];this.A.array.set(q.slice(0,4),i*4);this.B.array.set(q.slice(4,8),i*4);this.C.array.set(q.slice(8,12),i*4);this.K.array.set(q.slice(12,16),i*4)}this.g.instanceCount=n;this.mesh.visible=n>0;for(const a of[this.A,this.B,this.C,this.K])a.needsUpdate=true;
  let on=false;this.sp.forEach((p,i)=>{if(p.l>0){on=true;p.l-=dt/p.d;p.vy-=dt*2.2;const k=Math.exp(-dt*1.4);p.vx=p.vx*k+(wind[0]*.9+Math.sin(p.w+p.l*9)*2)*dt;p.vz=p.vz*k+(wind[1]*.9+Math.cos(p.w+p.l*8)*2)*dt;p.vy*=k;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;this.P.array.set([p.x,p.y,p.z,p.x-p.vx*.028,p.y-p.vy*.028,p.z-p.vz*.028],i*6);const v=Math.max(0,p.l)**1.5;this.Q.array[i*2]=v;this.Q.array[i*2+1]=v*.15}else this.Q.array[i*2]=this.Q.array[i*2+1]=0});this.sparks.visible=on;if(on)this.P.needsUpdate=this.Q.needsUpdate=true}
}
