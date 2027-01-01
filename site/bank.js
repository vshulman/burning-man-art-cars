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
// irregular dither for the start of the steps, 64 x 64
const DI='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';
const dither=()=>{const t=new THREE.DataTexture(Uint8Array.from(atob(DI),c=>c.charCodeAt(0)),64,64,THREE.RedFormat);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.needsUpdate=true;return t};
export class Bank{
 constructor(D,noise3,gl,gc,low){this.i=0;this.f=0;this.k=0;this.seed=0;this.rest=0;this.time=0;
  this.m=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{...D.u,uN:{value:noise3},tDi:{value:dither()},uGL:gl,uGC:gc,tDepth:{value:null},uInv:{value:new THREE.Matrix4()},uCamW:{value:new THREE.Matrix4()},uA:{value:new THREE.Vector4(0,200,.02,4)},uB:{value:new THREE.Vector4(1,30,40,0)},uW:{value:0},uC:{value:new THREE.Vector3(0,0,0)}},
   vertexShader:'varying vec2 vU;void main(){vU=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}',
   fragmentShader:`precision highp sampler3D;${FOG}varying vec2 vU;uniform sampler2D uNz,tDepth,uGL,tDi;uniform sampler3D uN;uniform mat4 uInv,uCamW;uniform float uStorm,uNight,uW;uniform vec3 uAmb,uKey,uSunDir;uniform vec4 uGC,uA,uB;uniform vec3 uC;
   const int N=${low?22:44};const vec2 WD=vec2(${W});
   // s: metres behind the front edge, a: metres along it. x: how much bank there is, y: where the plumes stand
   vec2 plan(float s,float a,float lod){float w=textureLod(uNz,vec2(a*.0021+uC.y,uC.y*.7),0.).r+.35*textureLod(uNz,vec2(a*.0093,s*.0031+uC.y),0.).r;s+=(w-.68)*150.;float e=smoothstep(0.,uB.z,s)*smoothstep(uA.y,uA.y*.35,s);if(e<=0.)return vec2(0.);
    vec2 q=mat2(.80,.60,-.60,.80)*vec2(s,a);float n=textureLod(uNz,q*vec2(.0052,.0040)+uC.y,lod*.5).r,f=textureLod(uNz,q*.0171+vec2(uC.x*.004,uC.y),lod).r;
    return vec2(e*(.20+.45*uW+1.25*smoothstep(.36,.68,n*.66+f*.34)),e*max(smoothstep(.41,.60,n*.45+f*.55),.55*uW));}
   float gT,gF;float dens(vec3 p,float lod,out float fl){float al=dot(p.xz,WD),ac=dot(p.xz,vec2(-WD.y,WD.x)),s=uA.x-al,y=max(p.y,0.);
    fl=.5;gT=0.;if(s<-120.||s>uA.y+90.)return 0.;
    // big slow rolls push the small ones about, so edges curl and tear instead of sliding along
    vec3 q=vec3(s,y-uC.x*1.6,ac)*vec3(.0165,.0150,.0165);vec3 c=texture(uN,q*.47+.31).rgb-.5;vec3 d=texture(uN,q*1.31+vec3(.7,-uC.x*.004,.2)).rgb-.5;float aw=ac+c.g*(20.+y*1.6)+d.r*(12.+y*.9),sw=s+c.r*22.+d.g*14.;
    vec2 g=plan(sw,aw,lod);
    // higher air is ahead of the ground: a plume leans the way the wind blows
    vec2 g2=plan(sw+y*.5,aw,lod);gT=g.x;if(g.x+g2.y<=.001)return 0.;
    q+=c.rgr*vec3(.55,.40,-.55)+d.grr*vec3(-.16,.12,.16);
    vec3 n1=texture(uN,q).rgb,n2=texture(uN,q*2.9+vec3(0.,-uC.x*.010,.4)).rgb;n2=mix(n2,vec3(.5),gF);float n=n1.r*.58+n2.r*.30+n1.g*.18;fl=n;
    float H=uA.w*(.55+.6*g.x+.5*(n-.5)),r=y/max(H,.5),lo=g.x*exp(-r*sqrt(r));
    float h=uB.y*(.35+.65*g2.y),u=y/h,pl=0.;if(u<1.2){float t=.43+.20*u;pl=g2.y*smoothstep(t,t+.17,n)*smoothstep(1.2,.5,u)*exp(-u*.7)*(.35+.9*smoothstep(.35,.75,n2.r));}
    return uA.z*(lo*max(.10,1.+4.2*(n-.53))+uB.x*pl*1.5);}
   void main(){gl_FragColor=vec4(0.);vec4 v=uInv*vec4(vU*2.-1.,textureLod(tDepth,vU,0.).r*2.-1.,1.);v.xyz/=v.w;float L=length(v.xyz);vec3 rd=mat3(uCamW)*(v.xyz/L),ro=cameraPosition;
    float top=uB.y*1.1,a=.6,b=min(L,700.);
    if(abs(rd.y)>1e-4){float g=-ro.y/rd.y,h=(top-ro.y)/rd.y;a=max(a,min(g,h));b=min(b,max(g,h));}else if(ro.y>top)return;
    {float d=dot(rd.xz,WD),o=dot(ro.xz,WD),x0=uA.x-uA.y-95.,x1=uA.x+125.;if(abs(d)>1e-4){float g=(x0-o)/d,h=(x1-o)/d;a=max(a,min(g,h));b=min(b,max(g,h));}else if(o<x0||o>x1)return;}
    if(b<=a)return;float j=texelFetch(tDi,ivec2(gl_FragCoord.xy)&63,0).r+.002;
    // steps grow with distance, but less so than the distance itself
    float pa=sqrt(a),pb=sqrt(b),tr=1.,zd=0.,zw=0.,lt=0.;vec3 lm=vec3(0.);float sd=dot(rd,uSunDir),ph=pow(max(0.,sd),4.);
    for(int i=0;i<N;i++){float r0=pa+(pb-pa)*float(i)/float(N),r1=pa+(pb-pa)*float(i+1)/float(N),ds=r1*r1-r0*r0,r=mix(r0,r1,j),t=r*r;vec3 p=ro+rd*t;gF=.7*smoothstep(3.,11.,ds);float n,lod=clamp(log2(ds*.017*64.)-1.,0.,3.),s=dens(p,lod,n);if(s<1e-5)continue;s*=smoothstep(700.,480.,t);
     // lit from the sun's side: the same wisps, one look further on
     vec3 pl=p+uSunDir*5.;vec3 q=vec3(uA.x-dot(pl.xz,WD),pl.y-uC.x*1.6,dot(pl.xz,vec2(-WD.y,WD.x)));float m=texture(uN,q*vec3(.0165,.0150,.0165)).r;// thick parts shade themselves, thin parts let the sun through: that is what makes the inside uneven
     float li=clamp((.70+(n-m)*2.6+.010*p.y)*mix(1.38,.66,smoothstep(.15,1.35,gT)),.12,1.6);
     float k=1.-exp(-s*ds);zd+=tr*k*t;zw+=tr*k;lt+=tr*k*li;
     // lamps on the ground: two looks within each step, because a pool of light is smaller than a far step, and low over the ground, or every lamp becomes a tall striped column
     if(uNight>.02)for(int e=0;e<2;e++){float w=mix(r0,r1,(float(e)+j)*.5);vec3 o=ro+rd*w*w;vec2 g=(o.xz-uGC.xy)*uGC.z;if(max(abs(g.x),abs(g.y))<.5)lm+=tr*k*.5*textureLod(uGL,g+.5,0.).rgb*exp(-max(o.y,0.)*.55);}
     tr*=1.-k;if(tr<.02)break;}
    if(zw<.002)return;lt/=zw;lm*=uGC.w*3./zw;lm/=1.+max(lm.r,max(lm.g,lm.b))*2.;vec3 fv=rd*(zd/zw);float o=(1.-tr)*uC.z;
    float dy=smoothstep(.10,.50,uSunDir.y);vec3 al=mix(vec3(1.03,1.01,.965),vec3(1.16,1.13,.93),dy),c=al*(uAmb*1.5+skyAt(vec3(.2,.8,.2))*.45+uKey*(.30+.70*lt)*(.70+.34*(.5+.5*sd)+1.5*ph)*mix(.42,1.,smoothstep(.0,.45,uSunDir.y))+lm);
    c*=mix(vec3(1.),vec3(.60,.48,.355),uW);c=mix(c,fogCol(fv)*mix(vec3(1.),vec3(1.07,1.,.89),uW)*mix(vec3(1.),al,.8)*(.9+.2*lt),max(uStorm*.9,fogAmt(fv)*mix(.6,.35,dy)));gl_FragColor=vec4(c*o,o);}`});
  this.m.uniforms.uNight=shared.uNight;this.m.blending=THREE.NoBlending;this.m.bank=this}
 // is this spot in or behind the bank, seen from the camera? Then the bank lies over the dust that is there
 hides(x,z,cam){const a=x*W[0]+z*W[1];return a<this.f-20||this.near(cam)}
 // your own trail: from the moment the first wisps can reach the camera, while there is next to nothing in front of it, so the change of order does not show
 near(cam){return cam.position.x*W[0]+cam.position.z*W[1]<this.f+45}
 // how thick the bank stands at a spot, 0 to about 1.4: the shader's plan, read from the same noise picture, without the small detail
 thick(x,z){const I=this.m.uniforms.uNz.value.image,D=I&&I.data;if(!this.on)return 0;const B=BANKS[this.i],n=(u,v)=>{if(!D)return .5;const w=I.width,h=I.height,X=(u-Math.floor(u))*w-.5,Y=(v-Math.floor(v))*h-.5,i=Math.floor(X),j=Math.floor(Y),f=X-i,g=Y-j,p=(a,b)=>D[((b+h)%h*w+(a+w)%w)*(D.length/w/h)]/255;return(p(i,j)*(1-f)+p(i+1,j)*f)*(1-g)+(p(i,j+1)*(1-f)+p(i+1,j+1)*f)*g},ss=(a,b,t)=>{t=Math.min(1,Math.max(0,(t-a)/(b-a)));return t*t*(3-2*t)},y=this.seed;
  let s=this.f-x*W[0]-z*W[1];const a=-x*W[1]+z*W[0];s+=(n(a*.0021+y,y*.7)+.35*n(a*.0093,s*.0031+y)-.68)*150;const e=ss(0,B.edge,s)*(1-ss(this.len*.35,this.len,s));return e<=0?0:e*(.20+1.25*ss(.36,.68,n((.8*s-.6*a)*.0052+y,(.6*s+.8*a)*.0040+y)*.66+.17))*bankK.value}
 // in thick dust the light comes from all around, so the sharp shadows around you soften away with it
 shade(key,on,x,z,dt){const was=this.sf||0,B=BANKS[this.i],to=this.on?1-Math.exp(-4*B.k*B.h*this.thick(x,z)/Math.max(.25,shared.uSunDir?shared.uSunDir.value.y:.5)):0;this.sf=was+(to-was)*Math.min(1,dt*2.5);if(this.sf<.002&&!this.on)this.sf=0;if(was||this.sf)key.shadow.intensity=on?(key.userData.sh??1)*(1-this.sf):0}
 get on(){return this.k>.004}
 // i: which one, 0 to let it thin out and go. at: metres from the viewer to its front, upwind is negative
 // mix: now and then a bank thickens to a storm. big: it does so at once, otherwise the first plumes pass before the first one closes in
 set(i,cam,at,mix,big){if(i&&(!this.to||big)){this.n=0;this.late=!big;this.at0=big?-20:null}this.mix=!!(i&&mix);if(big)at=-20;this.to=i;if(i){this.i=i;if(this.k<.01||at!=null)this._start(cam,at)}}
 // the first bank after the button is longer, because it turns into a storm later
 get len(){return BANKS[this.i].len+(this.mix&&this.late?90:0)}
 // 0 to 1 where the viewer stands. gust: how much of a storm it is, rises behind the front of a thick bank, gone again before its end. warm: the color of its plumes, a little ahead of it
 _in(a,b,c,d){if(!this.mix||!this.on||this.n%3)return 0;const s=this.f-this.o,e=(a,b)=>{const t=Math.min(1,Math.max(0,(s-a)/(b-a)));return t*t*(3-2*t)},l=this.late?85:0,m=this.late?40:0;return e(a+l,b+l)*(1-e(c+m,d+m))*Math.min(1,this.k*1.5)}
 get gust(){return this._in(20,85,165,220)}
 get warm(){return this._in(-30,60,190,270)*(1-.7*shared.uNight.value)}
 _start(cam,at=this.at0??-110){this.f=(cam?cam.position.x*W[0]+cam.position.z*W[1]:0)+at;this.seed=Math.random();this.rest=0}
 update(dt,cam){if(!this.i)return;const B=BANKS[this.i],o=cam.position.x*W[0]+cam.position.z*W[1];if(this.o!=null&&Math.abs(o-this.o)>60&&this.to)this._start(cam);this.o=o;// the viewer jumped, or a shared link has just put the car in its place: the bank starts from there
  this.time=(this.time+dt)%3000;this.f+=B.v*dt;
  // gone past: thin out, then a new one comes from upwind
  const past=this.f-this.len-95-o>150,want=this.to&&!past?1:0;this.k+=Math.max(-dt/5,Math.min(dt/5,want-this.k));if(past&&this.to&&this.k<.005&&(this.rest+=dt)>14){this.n++;this.late=false;this.at0=null;this._start(cam,-330)};if(!this.to&&this.k<.005){this.i=0;this.k=bankK.value=bankG.value=0;return}
  const u=this.m.uniforms,k=this.k;const w=u.uW.value=this.warm;u.uA.value.set(this.f,this.len,B.k*(1+.7*w),B.h*(1+.8*w));u.uB.value.set(B.p*(1+.5*w),B.ph*(1+.35*w),B.edge,0);bankK.value=k*k*(3-2*k);bankG.value=bankK.value*(1-.7*shared.uNight.value);u.uC.value.set(this.time,this.seed,bankK.value)}
}
