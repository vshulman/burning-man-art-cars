// A fire that is worked out while you watch. Hot gas moves through a grid of cells around the burning piece: burning wood feeds it, heat lifts
// it, wind bends it, and it falls with the wood when that falls. All cells lie side by side in flat pictures (one tile per height).
import * as THREE from 'three';
const FS='in vec3 position;void main(){gl_Position=vec4(position.xy,0.,1.);}';
const GRID_=`precision highp float;precision highp sampler2D;precision highp sampler3D;uniform vec3 G;uniform vec2 T;uniform float h,dt,uUp;
vec2 org(float j){return vec2(mod(j,T.x),floor(j/T.x))*G.xz;}
/*C*/ivec3 cell(){vec2 f=floor(gl_FragCoord.xy),t=floor(f/G.xz);return ivec3(f.x-t.x*G.x,t.y*T.x+t.x,f.y-t.y*G.z);}
// one broken number would spread through all the gas within a tenth of a second and put the fire out for good: such a cell becomes still, cold air, and the wood lights it again
float ok(float x){return x>-6e4&&x<6e4?x:0.;}vec4 ok(vec4 x){return vec4(ok(x.x),ok(x.y),ok(x.z),ok(x.w));}
vec4 F(sampler2D s,ivec3 c){c=clamp(c,ivec3(0),ivec3(G)-1);return texelFetch(s,ivec2(org(float(c.y)))+c.xz,0);}
vec4 S(sampler2D s,vec3 p){vec2 a=clamp(p.xz,vec2(.5),G.xz-.5),q=1./(T*G.xz);float y=clamp(p.y-.5,0.,G.y-1.001),j=floor(y);return mix(textureLod(s,(org(j)+a)*q,0.),textureLod(s,(org(j+1.)+a)*q,0.),y-j);}
`;export const GRID=GRID_.replace('/*C*/','#ifndef VTX\n').replace('-t.y*G.z);}','-t.y*G.z);}\n#endif'),VGRID='#define VTX 1\n'+GRID;
const Q_=typeof location<'u'?new URLSearchParams(location.search):null;export const par=(k,d)=>Q_&&Q_.get(k)!=null?+Q_.get(k):d;// numbers that can be tried out from the address
export class Fire{
 // size: cells across, up, along. box: lowest corner of the grid and the size of a cell, in metres, in the piece's own axes
 constructor(R,{size,min,h,noise,iter=22}){this.R=R;this.G=new THREE.Vector3(...size);this.h=h;this.min=new THREE.Vector3(...min);this.iter=iter;const[x,y,z]=size,mx=Math.min(4096,R.capabilities.maxTextureSize);let t=Math.ceil(Math.sqrt(y*z/x));while(t*x>mx)t--;this.T=new THREE.Vector2(t,Math.ceil(y/t));const w=t*x,H=this.T.y*z;this.w=w;this.H=H;
  const rt=(f=THREE.RGBAFormat,l=true)=>new THREE.WebGLRenderTarget(w,H,{type:THREE.HalfFloatType,format:f,depthBuffer:false,generateMipmaps:false,minFilter:l?THREE.LinearFilter:THREE.NearestFilter,magFilter:l?THREE.LinearFilter:THREE.NearestFilter});
  this.v=[rt(),rt()];this.s=[rt(),rt(),rt(),rt()];this.p=[rt(THREE.RedFormat,false),rt(THREE.RedFormat,false)];this.d=rt(THREE.RedFormat,false);this.c=rt();this.src=rt();
  const U={G:{value:this.G},T:{value:this.T},h:{value:h},dt:{value:1/30},uUp:{value:0}};this.U=U;const q=new THREE.Mesh(new THREE.PlaneGeometry(2,2));q.frustumCulled=false;this.q=q;this.sc=new THREE.Scene().add(q);this.cam=new THREE.Camera();
  const M=(u,f)=>new THREE.RawShaderMaterial({glslVersion:THREE.GLSL3,uniforms:{...U,...u},vertexShader:FS,fragmentShader:GRID+f,depthTest:false,depthWrite:false,blending:THREE.NoBlending});const t_=()=>({value:null});
  this.m={
   curl:M({v:t_()},`uniform sampler2D v;out vec4 o;void main(){ivec3 c=cell();vec3 x0=F(v,c-ivec3(1,0,0)).xyz,x1=F(v,c+ivec3(1,0,0)).xyz,y0=F(v,c-ivec3(0,1,0)).xyz,y1=F(v,c+ivec3(0,1,0)).xyz,z0=F(v,c-ivec3(0,0,1)).xyz,z1=F(v,c+ivec3(0,0,1)).xyz;vec3 w=.5/h*vec3((y1.z-y0.z)-(z1.y-z0.y),(z1.x-z0.x)-(x1.z-x0.z),(x1.y-x0.y)-(y1.x-y0.x));o=vec4(w,length(w));}`),
   // the gas carries its own speed along; then heat lifts it, eddies are kept alive, and near the sides it goes over into the wind
   vel:M({v:t_(),s:t_(),w:t_(),e:{value:.34},uW:{value:new THREE.Vector2()},uT:{value:0},uHi:{value:0},uWt:{value:.5},uB:{value:par('ub',18)},uR:{value:par('roll',7)},uN2:{value:par('neck',5)},uMid:{value:new THREE.Vector4(0,0,9,0)}},`uniform sampler2D v,s,w;uniform float uHi,uWt,e,uT,uB,uR,uN2;uniform vec4 uMid;uniform vec2 uW;out vec4 o;void main(){ivec3 c=cell();vec3 p=vec3(c)+.5,a=F(v,c).xyz;
    vec3 m=p-.5*dt/h*a;a=S(v,m).xyz;vec3 n=S(v,p-dt/h*a).xyz;vec4 q=F(s,c);
    n.y+=dt*(uB*min(q.r,1.6)-uWt*q.b);
    vec3 g=vec3(F(w,c+ivec3(1,0,0)).w-F(w,c-ivec3(1,0,0)).w,F(w,c+ivec3(0,1,0)).w-F(w,c-ivec3(0,1,0)).w,F(w,c+ivec3(0,0,1)).w-F(w,c-ivec3(0,0,1)).w);g/=length(g)+1e-3;n+=dt*e*h*min(14.,60.*q.r+4.)*cross(g,F(w,c).xyz)*smoothstep(0.,.2,q.r+q.b);
    // large rolls, several metres across, climb with the gas: they tear the column into tongues. Cool air rushing in from below pulls it together
    {vec3 x=p*h;float s=uT*5.5;vec3 k=vec3(sin(x.y*.72-s*.72+x.z*.55+1.3*sin(x.x*.4+uT*.7)),0.,sin(x.y*.64-s*.64-x.x*.6+1.7+1.3*sin(x.z*.45-uT*.6)))+.6*vec3(sin(x.y*1.35-s*1.5+x.z*1.1+2.),0.,sin(x.y*1.22-s*1.4+x.x*1.2+.5));float w=smoothstep(.08,.6,q.r)*smoothstep(1.,7.,x.y);n+=dt*uR*w*k;
     n.y+=dt*uR*.55*w*sin(x.x*.8+x.z*.62-s*.35+x.y*.3);}
    float y=p.y*h;vec2 wd=uW*(.45+.55*smoothstep(0.,14.,y));float ed=min(min(p.x,G.x-p.x),min(p.z,G.z-p.z)),k=smoothstep(4.,0.,ed)*.35+.012;if(uHi>0.){float hi=smoothstep(16.,48.,y);k+=uHi*hi;wd*=1.+1.5*hi;}n.xz=mix(n.xz,wd,k*(1.-smoothstep(.05,.3,q.r)));n.y*=1.-.25*smoothstep(4.,0.,ed);n.y*=1.-.1*smoothstep(G.y-10.,G.y,p.y);
    if(c.y==0)n.y=max(0.,n.y);n=clamp(ok(vec4(n,0.)).xyz,vec3(-26.),vec3(26.));o=vec4(n,0.);}`),
   div:M({v:t_(),s:t_(),x:t_(),uE:{value:par('exp',.2)}},`uniform sampler2D v,s,x;uniform float uE;out vec4 o;void main(){ivec3 c=cell();ivec3 g=ivec3(G)-1;vec3 m=F(v,c).xyz;float a=F(v,c+ivec3(1,0,0)).x-F(v,c-ivec3(1,0,0)).x,b=(c.y==g.y?m.y:F(v,c+ivec3(0,1,0)).y)-(c.y==0?-m.y:F(v,c-ivec3(0,1,0)).y),d=F(v,c+ivec3(0,0,1)).z-F(v,c-ivec3(0,0,1)).z;o=vec4(.5*(a+b+d)*h-uE*F(s,c).a*h*h,0.,0.,1.);}`),
   jac:M({p:t_(),d:t_()},`uniform sampler2D p,d;out vec4 o;void main(){ivec3 c=cell();ivec3 g=ivec3(G)-1;float a=c.x>0?F(p,c-ivec3(1,0,0)).r:0.,b=c.x<g.x?F(p,c+ivec3(1,0,0)).r:0.,e=F(p,c-ivec3(0,1,0)).r,f=c.y<g.y?F(p,c+ivec3(0,1,0)).r:0.,i=c.z>0?F(p,c-ivec3(0,0,1)).r:0.,j=c.z<g.z?F(p,c+ivec3(0,0,1)).r:0.;o=vec4((a+b+e+f+i+j-F(d,c).r)/6.,0.,0.,1.);o.x=o.x>-1500.&&o.x<1500.?o.x:0.;}`),
   sub:M({v:t_(),p:t_()},`uniform sampler2D v,p;out vec4 o;void main(){ivec3 c=cell();ivec3 g=ivec3(G)-1;float a=c.x>0?F(p,c-ivec3(1,0,0)).r:0.,b=c.x<g.x?F(p,c+ivec3(1,0,0)).r:0.,e=F(p,c-ivec3(0,1,0)).r,f=c.y<g.y?F(p,c+ivec3(0,1,0)).r:0.,i=c.z>0?F(p,c-ivec3(0,0,1)).r:0.,j=c.z<g.z?F(p,c+ivec3(0,0,1)).r:0.;vec3 n=F(v,c).xyz-.5/h*vec3(b-a,f-e,j-i);if(c.y==0)n.y=max(0.,n.y);o=ok(vec4(n,0.));}`),
   // s: heat, gas still to burn, smoke, how much burns right now. Carried along without blurring (there, back again, and the error taken off)
   adv:M({v:t_(),s:t_(),sg:{value:1}},`uniform sampler2D v,s;uniform float sg;out vec4 o;void main(){ivec3 c=cell();vec3 p=vec3(c)+.5,a=F(v,c).xyz;a=S(v,p-.5*sg*dt/h*a).xyz;o=S(s,p-sg*dt/h*a);}`),
   fin:M({uC0:{value:.09},v:t_(),s:t_(),a:t_(),b:t_(),x:t_(),uCo:{value:par('cool',.55)},uK:{value:2.1},uC:{value:new THREE.Vector4(1.05,.95,.16,.30)}},`uniform sampler2D v,s,a,b,x;uniform float uK,uCo,uC0;uniform vec4 uC;out vec4 o;void main(){ivec3 c=cell();vec3 p=vec3(c)+.5,u=F(v,c).xyz;u=S(v,p-.5*dt/h*u).xyz;vec3 q=p-dt/h*u;vec4 A=F(a,c),r=A+.5*(F(s,c)-F(b,c));ivec3 i=ivec3(floor(q-.5));vec4 lo=vec4(1e9),hi=vec4(-1e9);for(int k=0;k<8;k++){vec4 e=F(s,i+ivec3(k&1,k>>1&1,k>>2));lo=min(lo,e);hi=max(hi,e);}r=clamp(r,lo,hi);
    vec4 e=F(x,c);r.g+=e.r*dt;float f=r.g*(1.-exp(-uK*dt*(.35+1.4*smoothstep(.0,.5,r.r+e.g*.2))));r.g-=f;r.r+=f*1.9+e.g*dt;float t=max(r.r,0.);r.r=max(0.,t-dt*(uC.x*t*t*t*.5+uC.y*t*.75+uC0+uCo*t*(1.-smoothstep(.25,1.1,t))*smoothstep(3.,16.,p.y*h-uUp)));r.b=max(0.,r.b+f*uC.z+e.b*dt-dt*r.b*.05);
    vec3 m=min(p,G-p);float ed=smoothstep(0.,3.,min(min(m.x,m.z),G.y-p.y));r*=mix(.9,1.,ed);r.g=min(r.g,4.);r.r=min(r.r,2.4);r.b=min(r.b,3.);r.a=f/dt;o=ok(r);}`)};
  this.noise=noise;this.acc=0;this.time=0;this.feeds=[];this.f0=true}
 to(m,t){const o=this.q;o.material=m;this.R.setRenderTarget(t);this.R.render(this.sc,this.cam)}
 set(m,o){for(const k in o)m.uniforms[k].value=o[k].texture||o[k];return m}
 clear(){const R=this.R,o=R.getRenderTarget(),c=new THREE.Color(),a=R.getClearAlpha();R.getClearColor(c);R.setClearColor(0,0);for(const t of[...this.v,...this.s,...this.p]){R.setRenderTarget(t);R.clear()}R.setRenderTarget(o);R.setClearColor(c,a)}
 step(dt,wind){const{R,m,v,s,p}=this,ac=R.autoClear;this.U.dt.value=dt;this.time+=dt;R.autoClear=false;const c=this.cc||(this.cc=new THREE.Color()),al=R.getClearAlpha();R.getClearColor(c);
  R.setClearColor(0,0);R.setRenderTarget(this.src);R.clear();for(const f of this.feeds)R.render(f.scene,this.cam);R.setClearColor(c,al);
  this.to(this.set(m.curl,{v:v[0]}),this.c);m.vel.uniforms.uW.value.copy(wind);m.vel.uniforms.uT.value=this.time;this.to(this.set(m.vel,{v:v[0],s:s[0],w:this.c}),v[1]);v.reverse();
  this.to(this.set(m.div,{v:v[0],s:s[0],x:this.src}),this.d);for(let i=0;i<this.iter;i++){this.to(this.set(m.jac,{p:p[0],d:this.d}),p[1]);p.reverse()}this.to(this.set(m.sub,{v:v[0],p:p[0]}),v[1]);v.reverse();
  m.adv.uniforms.sg.value=1;this.to(this.set(m.adv,{v:v[0],s:s[0]}),s[1]);m.adv.uniforms.sg.value=-1;this.to(this.set(m.adv,{v:v[0],s:s[1]}),s[2]);this.to(this.set(m.fin,{v:v[0],s:s[0],a:s[1],b:s[2],x:this.src}),s[3]);const a=s[0];s[0]=s[3];s[3]=a;R.autoClear=ac}
 // a fixed clock: the fire runs at the same pace whatever the page manages to draw
 run(dt,wind,hz=30){const o=this.R.getRenderTarget(),x=this.R.xr.enabled;hz=this.hz||hz;this.acc=Math.min(this.acc+dt,(this.most||3)/hz);let n=0;while(this.acc>=1/hz-1e-6){this.acc-=1/hz;this.step(1/hz,wind);n++}this.R.setRenderTarget(o);return n}
}
// ---- how it looks. Rays go through the cells; finer curls than a cell come from noise that travels with the gas
export const LOOK=GRID.replace(/precision[^;]*;/g,'')+`uniform sampler2D uS,uV;uniform sampler3D uN;uniform vec3 uMin;uniform mat4 uTo;uniform float uDk,uCt,uTime,uGain,uHu,uSee,uSt,uSm,uFi,uNa,uHn,uYs,uEr,uHs,uAg,uGr,uAcc,uWh;uniform vec4 fL[6];uniform vec3 fC[6],uSky,uFxC;uniform float uSl;uniform vec4 uFx;
vec2 nn(vec3 q){vec2 a=texture(uN,q*.17).rg,b=texture(uN,q.zxy*.43+.3).gb,c=texture(uN,q.yzx*1.05+.7).br;vec3 m=mix(vec3(.52,.31,.17),vec3(.28,.36,.36),uFi),k=mix(vec3(.34,.36,.30),vec3(.20,.34,.46),uFi);return vec2(dot(m,vec3(a.r,b.r,c.r)),dot(k,vec3(a.g,b.g,c.g)));}
// heat and smoke at a place, with detail. y: smoke
vec2 gas(vec3 p,out float d){vec3 c=p/h,v=S(uV,c).xyz;c-=v*uAcc/h;// the cells are worked out 30 times a second: in between the gas moves on by itself
 vec4 a=S(uS,c);d=0.;if(a.r+a.b<.02)return vec2(0.);const float P=.62;// every place starts over at its own moment, or the whole fire would grow lighter and darker three times a second
 float t=uTime/P+.6*sin(p.x*.62+p.y*.2)+.6*sin(p.z*.66-p.y*.25+1.)+.4*sin(p.y*.8+p.x*.3-p.z*.35),a0=fract(t),a1=fract(t+.5),w=abs(1.-2.*a0);vec3 o0=vec3(floor(t)*.37,floor(t)*.61,0.),o1=vec3(floor(t+.5)*.41+.2,0.,floor(t+.5)*.53);
 vec3 q=p*vec3(1.,uYs,1.);vec3 vv=v*vec3(1.,uYs,1.)*P;vec2 nq=mix(nn(q-vv*(a0-.5)+o0),nn(q-vv*(a1-.5)+o1),w)-.5;float wn=sqrt(w*w+(1.-w)*(1.-w));nq/=wn;float n=nq.x;d=nq.y;
 // look up again a little to the side, so that the edges of cells never show
 vec4 b=S(uS,c+vec3(n*2.6,n*-3.4,n*-2.2));// both halves of the noise have to fade into each other here too, or the whole fire jumps each time one of them starts over
 float big=mix(texture(uN,(q-vv*(a0-.5))*.055+o0*.3).g,texture(uN,(q-vv*(a1-.5))*.055+o1*.3).g,w)-.5;big/=wn;float hi=smoothstep(9.,24.,p.y-uUp);return vec2(max(0.,b.r+(n*uNa*(1.+.5*hi*uEr)+big*uCt*(1.+hi*uEr))*smoothstep(.02,.5,b.r)-hi*uEr*.18),max(0.,b.b*(1.+n*1.6)));}
vec3 hue(float t){// the colours of soot that glows: deep red at the tips, orange, yellow, and close to white where it is thick and hot
 vec3 c=mix(vec3(.05,.0008,-.001),vec3(.42,.020,-.010),smoothstep(.02,.34,t));c=mix(c,vec3(1.22,.145,-.045),smoothstep(.28,.66,t));c=mix(c,vec3(2.3,.54,-.09),smoothstep(.62,1.05,t));c=mix(c,vec3(4.2,1.62*uGr,-.03),smoothstep(1.,1.5,t));c=mix(c,vec3(7.5,4.7*uGr,1.3*uGr),smoothstep(1.45,2.1,t));return mix(c,vec3(13.,10.5,6.),uWh*smoothstep(1.3,2.3,t));}// the core is too bright for a camera and goes white
vec4 march(vec3 ro,vec3 rd,float far,float j){vec3 B=G*h,iv=1./rd,a=-ro*iv,b=(B-ro)*iv,lo=min(a,b),hi=max(a,b);float t0=max(0.,max(lo.x,max(lo.y,lo.z))),t1=min(far,min(hi.x,min(hi.y,hi.z)));if(t1<=t0)return vec4(0.);
 float ds=uSt,tr=1.,sh=far<t1+.01&&ro.y+rd.y*far>-uMin.y+.25?uSee:1.,t=t0+ds*j;vec3 c=vec3(0.);for(int i=0;i<190;i++){if(t>=t1||tr<.02)break;vec3 p=ro+rd*t;float n;vec2 g=gas(p,n);if(g.x+g.y<.015){t+=ds*1.6;continue;}
  float e=smoothstep(.09,.34,g.x),kf=e*(.25+1.1*smoothstep(.2,1.3,g.x))*uDk*sh,ks=g.y*uSm*(1.-.8*e)*smoothstep(0.,4.,min(min(p.x,B.x-p.x),min(p.z,B.z-p.z)))*smoothstep(0.,7.,B.y-p.y),k=kf+ks;if(k>.001){float A=1.-exp(-k*ds);vec3 sm=uSky;
   if(ks>.004)for(int l=0;l<6;l++){vec3 d=fL[l].xyz-uMin-p;sm+=uSl*fC[l]*fL[l].w/(dot(d,d)+14.);}
   if(ks>.004&&uFx.w>.001){vec3 d=uFx.xyz-uMin-p;float hi=max(uFxC.r,max(uFxC.g,uFxC.b)),lo=min(uFxC.r,min(uFxC.g,uFxC.b));sm+=uFxC*uFx.w*mix(1.25,.4,clamp(lo/max(hi,1e-4)*1.5,0.,1.))/(dot(d,d)+25.);}
   vec3 col=(hue(g.x*uHs+n*uHn+uHu-.013*max(0.,p.y-uUp-9.))*uGain*kf+sm*ks)/k;c+=tr*A*col;tr*=1.-A;}t+=ds;}
 return vec4(c,1.-tr);}
// dust in the air lit by the fire: a red glow around it
vec3 air(vec3 ro,vec3 rd,float far){vec3 c=vec3(0.);for(int l=0;l<6;l++){vec3 d=fL[l].xyz-uMin-ro;float b=dot(d,rd),D=sqrt(max(0.,dot(d,d)-b*b)+30.);c+=fL[l].w/D*(atan((min(far,300.)-b)/D)+atan(b/D));}return c.x*vec3(1.,.085,.006)*uAg;}
`;
// Points all over the wood that give off burning gas. V: shader text that says where a point is and how hard it burns (vec3 place, float a)
export function feed(fire,geo,U,V){const g=new THREE.InstancedBufferGeometry();for(const k in geo)g.setAttribute(k,geo[k]);g.setAttribute('position',new THREE.BufferAttribute(new Float32Array([-1,-1,0,1,-1,0,1,1,0,-1,1,0]),3));g.setIndex([0,1,2,0,2,3]);const n=Object.values(geo)[0].count;const sc=new THREE.Scene();
 const mats=[-1,0,1].map(o=>new THREE.RawShaderMaterial({glslVersion:THREE.GLSL3,depthTest:false,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,transparent:true,uniforms:{...fire.U,...U,uO:{value:o},uMin:{value:fire.min}},
  vertexShader:VGRID+`in vec3 position;uniform vec3 uMin;uniform float uO;out vec2 q;out vec4 c;flat out vec4 box;${V}
  void main(){vec4 gas_;vec3 p=(spot(gas_)-uMin)/h;float j=floor(p.y)+uO;if(gas_.r+gas_.g+gas_.b<.002||any(lessThan(p,vec3(.5)))||any(greaterThan(p,G-.5))||j<0.||j>G.y-1.){gl_Position=vec4(9.,9.,9.,1.);return;}
   float dy=j+.5-p.y;c=ok(gas_)*exp(-dy*dy*.9);vec2 o=org(j);box=vec4(o,o+G.xz);q=position.xy*2.2;gl_Position=vec4((o+p.xz+q)/(T*G.xz)*2.-1.,0.,1.);}`,
  fragmentShader:`precision highp float;in vec2 q;in vec4 c;flat in vec4 box;out vec4 o;void main(){if(gl_FragCoord.x<box.x||gl_FragCoord.y<box.y||gl_FragCoord.x>box.z||gl_FragCoord.y>box.w)discard;o=c*exp(-dot(q,q)*.9);}`}));
 g.instanceCount=n;for(const m of mats){const x=new THREE.Mesh(g,m);x.frustumCulled=false;sc.add(x)}const f={scene:sc,geo:g,mats};fire.feeds.push(f);return f}
// the same look for phones, with about half the reading from memory: cells without gas are found before anything else is worked out, two layers of detail rather than three, and the big lumps just rise
export const lighter=s=>{const put=(a,b)=>{if(!s.includes(a))throw Error('lighter: '+a.slice(0,40));s=s.replace(a,b)};
 put('vec2 nn(vec3 q){vec2 a=texture(uN,q*.17).rg,b=texture(uN,q.zxy*.43+.3).gb,c=texture(uN,q.yzx*1.05+.7).br;','vec2 nn(vec3 q){vec2 a=texture(uN,q*.19).rg,c=texture(uN,q.yzx*.58+.7).br,b=c.yx;');
 put('mix(vec3(.52,.31,.17),vec3(.28,.36,.36),uFi)','vec3(.46,.33,.33)');put('mix(vec3(.34,.36,.30),vec3(.20,.34,.46),uFi)','vec3(.34,.36,.36)');
 put('{vec3 c=p/h,v=S(uV,c).xyz;c-=v*uAcc/h;','{vec3 c=p/h;vec4 a=S(uS,c);d=0.;if(a.r+a.b<.006)return vec2(0.);vec3 v=S(uV,c).xyz;c-=v*uAcc/h;');
 put(' vec4 a=S(uS,c);d=0.;if(a.r+a.b<.02)return vec2(0.);const float P=.62;',' const float P=.62;');
 s=s.replace(/ float big=mix\([^;]*;big\/=wn;/,' float big=(texture(uN,q*.055-vec3(0.,uTime*.16,0.)).g-.5)*1.25;');
 if(s.includes('marchDay')){put('vec3 v=S2(uV2,c).xyz;c-=v*uAc2/h2;float b=S2(uS2,c).b;if(b<.004)return 0.;','if(S2(uS2,c).b<.003)return 0.;vec3 v=S2(uV2,c).xyz;c-=v*uAc2/h2;');put('clamp(-m*.5,uSt*1.5,1.05)','clamp(-m*.5,uSt*1.5,1.7)');put('t+=ds*1.7;continue','t+=ds*2.;continue')}
 return s};
