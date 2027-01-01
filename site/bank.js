// A low pale bank of dust that drifts across the playa, with taller plumes that rise out of it and tear apart.
// One walk through the air at low resolution, with the scene's depth, so art and cars stand in it and fade in and out. Shares the wheel dust's picture and its smooth upscaling.
// The walk only covers the strip of ground the bank is on, so it costs nothing while the bank is out of sight.
import * as THREE from 'three';
import {shared,FOG} from './sky.js';
// how much of the bank is there, 0 to 1: the old far haze and the lens glow step back for it
export const bankK={value:0},bankG={value:0};
const W=[.9404,.3401];
// v: metres a second, len: how deep the bank is along the wind, k: how thick, h: height of the low layer, p: how much plume, ph: how high those reach, edge: metres over which the front thickens
export const BANKS=[null,
 {n:'Low bank',v:5,len:190,k:.024,h:4,p:.55,ph:17,edge:48},
 {n:'Bank and plumes',v:5.5,len:230,k:.034,h:6,p:1,ph:38,edge:42},
 {n:'Rolling wall',v:7.5,len:300,k:.044,h:12,p:1.1,ph:44,edge:24}];
export class Bank{
 constructor(D,noise3,gl,gc,low){this.i=0;this.f=0;this.k=0;this.seed=0;this.rest=0;this.time=0;
  this.m=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{...D.u,uN:{value:noise3},uGL:gl,uGC:gc,tDepth:{value:null},uInv:{value:new THREE.Matrix4()},uCamW:{value:new THREE.Matrix4()},uA:{value:new THREE.Vector4(0,200,.02,4)},uB:{value:new THREE.Vector4(1,30,40,0)},uC:{value:new THREE.Vector3(0,0,0)}},
   vertexShader:'varying vec2 vU;void main(){vU=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}',
   fragmentShader:`precision highp sampler3D;${FOG}varying vec2 vU;uniform sampler2D uNz,tDepth,uGL;uniform sampler3D uN;uniform mat4 uInv,uCamW;uniform float uStorm,uNight;uniform vec3 uAmb,uKey,uSunDir;uniform vec4 uGC,uA,uB;uniform vec3 uC;
   const int N=${low?14:26};const vec2 WD=vec2(${W});
   // s: metres behind the front edge, a: metres along it. x: how much bank there is, y: where the plumes stand
   vec2 plan(float s,float a,float lod){float w=textureLod(uNz,vec2(a*.0021+uC.y,uC.y*.7),0.).r+.35*textureLod(uNz,vec2(a*.0093,s*.0031+uC.y),0.).r;s+=(w-.68)*150.;float e=smoothstep(0.,uB.z,s)*smoothstep(uA.y,uA.y*.35,s);if(e<=0.)return vec2(0.);
    vec2 q=mat2(.80,.60,-.60,.80)*vec2(s,a);float n=textureLod(uNz,q*vec2(.0052,.0040)+uC.y,lod*.5).r,f=textureLod(uNz,q*.0171+vec2(uC.x*.004,uC.y),lod).r;
    return vec2(e*(.20+1.25*smoothstep(.36,.68,n*.66+f*.34)),e*smoothstep(.41,.60,n*.45+f*.55));}
   float gT;float dens(vec3 p,float lod,out float fl){float al=dot(p.xz,WD),ac=dot(p.xz,vec2(-WD.y,WD.x)),s=uA.x-al,y=max(p.y,0.);
    fl=.5;gT=0.;if(s<-120.||s>uA.y+90.)return 0.;
    // big slow rolls push the small ones about, so edges curl and tear instead of sliding along
    vec3 q=vec3(s,y-uC.x*1.6,ac)*vec3(.0165,.0150,.0165);vec3 c=texture(uN,q*.47+.31).rgb-.5;vec3 d=texture(uN,q*1.31+vec3(.7,-uC.x*.004,.2)).rgb-.5;float aw=ac+c.g*(20.+y*1.6)+d.r*(12.+y*.9),sw=s+c.r*22.+d.g*14.;
    vec2 g=plan(sw,aw,lod);
    // higher air is ahead of the ground: a plume leans the way the wind blows
    vec2 g2=plan(sw+y*.5,aw,lod);gT=g.x;if(g.x+g2.y<=.001)return 0.;
    q+=c.rgr*vec3(.55,.40,-.55)+d.grr*vec3(-.16,.12,.16);
    vec3 n1=texture(uN,q).rgb,n2=texture(uN,q*2.9+vec3(0.,-uC.x*.010,.4)).rgb;float n=n1.r*.58+n2.r*.30+n1.g*.18;fl=n;
    float H=uA.w*(.55+.6*g.x+.5*(n-.5)),r=y/max(H,.5),lo=g.x*exp(-r*sqrt(r));
    float h=uB.y*(.35+.65*g2.y),u=y/h,pl=0.;if(u<1.2){float t=.43+.20*u;pl=g2.y*smoothstep(t,t+.17,n)*smoothstep(1.2,.5,u)*exp(-u*.7)*(.35+.9*smoothstep(.35,.75,n2.r));}
    return uA.z*(lo*max(.10,1.+4.2*(n-.53))+uB.x*pl*1.5);}
   void main(){gl_FragColor=vec4(0.);vec4 v=uInv*vec4(vU*2.-1.,textureLod(tDepth,vU,0.).r*2.-1.,1.);v.xyz/=v.w;float L=length(v.xyz);vec3 rd=mat3(uCamW)*(v.xyz/L),ro=cameraPosition;
    float top=uB.y*1.1,a=.6,b=min(L,700.);
    if(abs(rd.y)>1e-4){float g=-ro.y/rd.y,h=(top-ro.y)/rd.y;a=max(a,min(g,h));b=min(b,max(g,h));}else if(ro.y>top)return;
    {float d=dot(rd.xz,WD),o=dot(ro.xz,WD),x0=uA.x-uA.y-95.,x1=uA.x+125.;if(abs(d)>1e-4){float g=(x0-o)/d,h=(x1-o)/d;a=max(a,min(g,h));b=min(b,max(g,h));}else if(o<x0||o>x1)return;}
    if(b<=a)return;float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
    // steps grow with distance, but less so than the distance itself
    float pa=sqrt(a),pb=sqrt(b),tr=1.,zd=0.,zw=0.,lt=0.;vec3 lm=vec3(0.);float sd=dot(rd,uSunDir),ph=pow(max(0.,sd),4.);
    for(int i=0;i<N;i++){float r0=pa+(pb-pa)*float(i)/float(N),r1=pa+(pb-pa)*float(i+1)/float(N),ds=r1*r1-r0*r0,r=mix(r0,r1,j),t=r*r;vec3 p=ro+rd*t;float n,lod=clamp(log2(ds*.017*64.)-1.,0.,3.),s=dens(p,lod,n);if(s<1e-5)continue;s*=smoothstep(700.,480.,t);
     // lit from the sun's side: the same wisps, one look further on
     vec3 pl=p+uSunDir*5.;vec3 q=vec3(uA.x-dot(pl.xz,WD),pl.y-uC.x*1.6,dot(pl.xz,vec2(-WD.y,WD.x)));float m=texture(uN,q*vec3(.0165,.0150,.0165)).r;// thick parts shade themselves, thin parts let the sun through: that is what makes the inside uneven
     float li=clamp((.70+(n-m)*2.6+.010*p.y)*mix(1.38,.66,smoothstep(.15,1.35,gT)),.12,1.6);
     float k=1.-exp(-s*ds);zd+=tr*k*t;zw+=tr*k;lt+=tr*k*li;
     // lamps on the ground: three looks within each step, because a pool of light is smaller than a far step, and low over the ground, or every lamp becomes a tall striped column
     if(uNight>.02)for(int e=0;e<3;e++){float w=mix(r0,r1,(float(e)+j)/3.);vec3 o=ro+rd*w*w;vec2 g=(o.xz-uGC.xy)*uGC.z;if(max(abs(g.x),abs(g.y))<.5)lm+=tr*k*.333*textureLod(uGL,g+.5,0.).rgb*exp(-max(o.y,0.)*.55);}
     tr*=1.-k;if(tr<.02)break;}
    if(zw<.002)return;lt/=zw;lm*=uGC.w*3./zw;lm/=1.+max(lm.r,max(lm.g,lm.b))*2.;vec3 fv=rd*(zd/zw);float o=(1.-tr)*uC.z;
    float dy=smoothstep(.10,.50,uSunDir.y);vec3 al=mix(vec3(1.03,1.01,.965),vec3(1.16,1.13,.93),dy),c=al*(uAmb*1.5+skyAt(vec3(.2,.8,.2))*.45+uKey*(.30+.70*lt)*(.70+.34*(.5+.5*sd)+1.5*ph)*mix(.42,1.,smoothstep(.0,.45,uSunDir.y))+lm);
    c=mix(c,fogCol(fv)*mix(vec3(1.),al,.8)*(.9+.2*lt),max(uStorm*.9,fogAmt(fv)*mix(.6,.35,dy)));gl_FragColor=vec4(c*o,o);}`});
  this.m.uniforms.uNight=shared.uNight;this.m.blending=THREE.NoBlending;this.m.bank=this}
 // is this spot in or behind the bank, seen from the camera? Then the bank lies over the dust that is there
 hides(x,z,cam){const a=x*W[0]+z*W[1];return a<this.f-20||this.near(cam)}
 // your own trail: from the moment the first wisps can reach the camera, while there is next to nothing in front of it, so the change of order does not show
 near(cam){return cam.position.x*W[0]+cam.position.z*W[1]<this.f+45}
 // how thick the bank stands at a spot, 0 to about 1.4: the shader's plan, read from the same noise picture, without the small detail
 thick(x,z){const I=this.m.uniforms.uNz.value.image,D=I&&I.data;if(!this.on)return 0;const B=BANKS[this.i],n=(u,v)=>{if(!D)return .5;const w=I.width,h=I.height,X=(u-Math.floor(u))*w-.5,Y=(v-Math.floor(v))*h-.5,i=Math.floor(X),j=Math.floor(Y),f=X-i,g=Y-j,p=(a,b)=>D[((b+h)%h*w+(a+w)%w)*(D.length/w/h)]/255;return(p(i,j)*(1-f)+p(i+1,j)*f)*(1-g)+(p(i,j+1)*(1-f)+p(i+1,j+1)*f)*g},ss=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)},y=this.seed;
  let s=this.f-x*W[0]-z*W[1];const a=-x*W[1]+z*W[0];s+=(n(a*.0021+y,y*.7)+.35*n(a*.0093,s*.0031+y)-.68)*150;const e=ss(0,B.edge,s)*(1-ss(B.len*.35,B.len,s));return e<=0?0:e*(.20+1.25*ss(.36,.68,n((.8*s-.6*a)*.0052+y,(.6*s+.8*a)*.0040+y)*.66+.17))*bankK.value}
 // in thick dust the light comes from all around, so the sharp shadows around you soften away with it
 shade(key,on,x,z,dt){const was=this.sf||0,B=BANKS[this.i],to=this.on?1-Math.exp(-4*B.k*B.h*this.thick(x,z)/Math.max(.25,shared.uSunDir?shared.uSunDir.value.y:.5)):0;this.sf=was+(to-was)*Math.min(1,dt*2.5);if(this.sf<.002&&!this.on)this.sf=0;if(was||this.sf)key.shadow.intensity=on?(key.userData.sh??1)*(1-this.sf):0}
 get on(){return this.k>.004}
 // i: which one, 0 to let it thin out and go. at: metres from the viewer to its front, upwind is negative
 set(i,cam,at){this.to=i;if(i){this.i=i;if(this.k<.01||at!=null)this._start(cam,at)}}
 _start(cam,at=-110){this.f=(cam?cam.position.x*W[0]+cam.position.z*W[1]:0)+at;this.seed=Math.random();this.rest=0}
 update(dt,cam){if(!this.i)return;const B=BANKS[this.i],o=cam.position.x*W[0]+cam.position.z*W[1];if(this.o!=null&&Math.abs(o-this.o)>60&&this.to)this._start(cam);this.o=o;// the viewer jumped, or a shared link has just put the car in its place: the bank starts from there
  this.time=(this.time+dt)%3000;this.f+=B.v*dt;
  // gone past: thin out, then a new one comes from upwind
  const past=this.f-B.len-95-o>150,want=this.to&&!past?1:0;this.k+=Math.max(-dt/5,Math.min(dt/5,want-this.k));if(past&&this.to&&this.k<.005&&(this.rest+=dt)>14)this._start(cam,-330);if(!this.to&&this.k<.005){this.i=0;this.k=bankK.value=bankG.value=0;return}
  const u=this.m.uniforms,k=this.k;u.uA.value.set(this.f,B.len,B.k,B.h);u.uB.value.set(B.p,B.ph,B.edge,0);bankK.value=k*k*(3-2*k);bankG.value=bankK.value*(1-.7*shared.uNight.value);u.uC.value.set(this.time,this.seed,bankK.value)}
}
