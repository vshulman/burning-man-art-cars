// Sky, haze and the key light. One small sky texture feeds the dome, the fog and the reflections, so they always agree.
import * as THREE from 'three';
import {moonU,moonGLSL,uMoonA} from './moon.js';
// uCld: how far the clouds have moved round, in turns
export const shared={uCld:{value:0},tSky:{value:null},uFog:{value:new THREE.Vector4(4.2e-5,6e-4,14,0)},uSunDir:{value:new THREE.Vector3(0,1,0)},uSunCol:{value:new THREE.Color(1,1,1)},uNight:{value:0},uTime:{value:0},uWind:{value:new THREE.Vector3(0,0,0)},uGlow:{value:new THREE.Color(0,0,0)},uStorm:{value:0}};
export const SKYLOOK=`
uniform sampler2D tSky;
vec3 skyAt(vec3 d){ d.y=max(d.y,.0015); d=normalize(d); float u=atan(d.z,d.x)*.15915494+.5; float v=sqrt(asin(clamp(d.y,0.,1.))*.63661977); return textureLod(tSky,vec2(u,v),0.).rgb; }`;
const ATMO=`
uniform vec3 uSunDir; uniform float uDust,uNight,uStorm,uMoonA; uniform vec3 uCity;
const float Re=6360e3,Ra=6430e3; const vec3 bR=vec3(5.8,13.5,33.1)*1e-6; const vec3 bO=vec3(.65,1.881,.085)*1e-6;
float hit(vec3 o,vec3 d,float r){float b=dot(o,d),c=dot(o,o)-r*r,h=b*b-c;if(h<0.)return -1.;return -b+sqrt(h);}
vec3 dens(float h){return vec3(exp(-h/8000.),exp(-h/1300.),max(0.,1.-abs(h-25000.)/15000.));}
vec3 tau(vec3 o,vec3 d){float L=hit(o,d,Ra);vec3 s=vec3(0.);float n=8.;for(float i=0.;i<n;i++){float a=(i+.5)/n;a*=a;float w=2.*(i+.5)/n/n*L;s+=dens(max(0.,length(o+d*L*a)-Re))*w;}return bR*s.x+vec3(uDust*4.4e-6)*s.y+bO*s.z;}
vec3 atmo(vec3 rd){
 vec3 o=vec3(0.,Re+60.,0.);float L=hit(o,rd,Ra);float mu=dot(rd,uSunDir);
 float pR=.0596831*(1.+mu*mu);float g=.78,g2=g*g;float pM=.1193662*((1.-g2)*(1.+mu*mu))/((2.+g2)*pow(1.+g2-2.*g*mu,1.5));
 vec3 od=vec3(0.),R=vec3(0.),Mi=vec3(0.),Ms=vec3(0.);float n=28.;
 for(float i=0.;i<n;i++){float a=(i+.5)/n;float dl=2.*a/n*L;vec3 p=o+rd*L*a*a;float h=max(0.,length(p)-Re);vec3 de=dens(h)*dl;od+=de*.5;
  vec3 T=exp(-(bR*od.x+vec3(uDust*4.4e-6)*od.y*1.1+bO*od.z));od+=de*.5;
  float b=dot(p,uSunDir);float near=sqrt(max(0.,dot(p,p)-b*b));float dn=-b/length(p);float vis=mix(1.,smoothstep(-9e3,14e3,near-Re),smoothstep(0.,.02,dn));
  vec3 ts=tau(p,normalize(uSunDir+normalize(p)*max(0.,dn+.012)));
  vec3 S=exp(-ts)*vis;R+=T*S*de.x;Mi+=T*S*de.y;
  vec3 S2=exp(-ts*.32)*(b>0.?1.:exp(b/length(p)*16.));Ms+=T*S2*(bR*de.x+vec3(uDust*4.e-6)*de.y);}
 return 21.*(R*bR*pR+Mi*uDust*4.e-6*pM+Ms*.052);
}
vec3 skyFull(vec3 rd){vec3 c=atmo(rd);float h=max(rd.y,0.);{float s=uSunDir.y,g=smoothstep(.0,.06,s)*(1.-smoothstep(.12,.34,s))*(1.-uStorm),m=max(0.,dot(rd,uSunDir));g*=exp(-h*3.2)*(.25+.75*m*m);c*=mix(vec3(1.),vec3(1.20,.84,.52),g);}c+=vec3(.0011,.0017,.0036)*(.35+.65*exp(-h*3.))*(.25+uNight*1.6*uMoonA);
 float az=dot(normalize(rd.xz+1e-5),normalize(vec2(-.25,1.)));c+=uNight*uCity*exp(-h*9.)*smoothstep(-.75,.9,az);if(uStorm>0.){float l=dot(c,vec3(.25,.6,.15));c=mix(c,vec3(l)*vec3(1.20,.98,.74),uStorm*.72);c*=1.+uStorm*.5;c/=1.+uStorm*l*2.6;}return c;}`;
const NOISE=`
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
// whole numbers on purpose: with decimals, graphics cards round the shared corner of two cells differently and the clouds get straight cuts
float hi(ivec2 i){uvec2 q=uvec2(i)*uvec2(1597334673u,3812015801u);uint n=(q.x^q.y)*1597334673u;n^=n>>15u;n*=2246822519u;return float(n>>8u)*(1./16777216.);}
float vn(vec2 p){vec2 g=floor(p),f=p-g;ivec2 i=ivec2(g);f=f*f*(3.-2.*f);return mix(mix(hi(i),hi(i+ivec2(1,0)),f.x),mix(hi(i+ivec2(0,1)),hi(i+1),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*vn(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.5;}return s;}`;
// what the clouds are like: scattered clumps, the bank over the sunset, thin ice cloud, haze at the mountains
const CL=[.9,.0,.7,0],HZ=.55;
// the clouds' thickness all around (r: solid cloud, g: thin ice cloud), drawn once on the card. Across: direction, up: root of the height
function cloudSeed(){const q=new URLSearchParams(location.search).get('clouds'),n=q==null?1+Math.floor(Math.random()*400):+q||0;return new THREE.Vector2(n*7.31%61,n*11.87%53)}
function cloudPic(r){const ph=/iPhone|iPad|iPod|Android/.test(navigator.userAgent)||navigator.maxTouchPoints>1&&/Mac/.test(navigator.platform),rt=new THREE.WebGLRenderTarget(ph?2048:4096,ph?512:1024,{wrapS:THREE.RepeatWrapping,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false});
 const m=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{K:{value:new THREE.Vector4(...CL)},Sd:{value:cloudSeed()}},vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 vUv;uniform vec4 K;uniform vec2 Sd;'+NOISE+`
 float h3(ivec3 i){uvec3 q=uvec3(i)*uvec3(1597334673u,3812015801u,2798796415u);uint n=(q.x^q.y^q.z)*1597334673u;n^=n>>15u;n*=2246822519u;return float(n>>8u)*(1./16777216.);}
 float v3(vec3 p){vec3 g=floor(p),f=p-g;ivec3 i=ivec3(g);f=f*f*(3.-2.*f);vec4 a=vec4(h3(i),h3(i+ivec3(1,0,0)),h3(i+ivec3(0,1,0)),h3(i+ivec3(1,1,0))),b=vec4(h3(i+ivec3(0,0,1)),h3(i+ivec3(1,0,1)),h3(i+ivec3(0,1,1)),h3(i+1));a=mix(a,b,f.z);vec2 c=mix(a.xy,a.zw,f.y);return mix(c.x,c.y,f.x);}
 const mat3 M=mat3(0.,.8,.6,-.8,.36,-.48,-.6,-.48,.64);
 float f3(vec3 p,int o){float s=0.,a=.5;for(int i=0;i<o;i++){s+=a*v3(p);p=M*p*2.03+5.3;a*=.5;}return s;}
 float puff(vec3 p){float s=0.,a=.5;for(int i=0;i<6;i++){s+=a*(1.-abs(2.*v3(p)-1.));p=M*p*2.07+3.1;a*=.52;}return s;} // round heads
 void main(){float a=(vUv.x-.5)*6.2831853,el=vUv.y*vUv.y*90.;vec3 P=vec3(cos(a)*57.3+Sd.x*9.,sin(a)*57.3+Sd.y*9.,el);
  // W: 1 towards the sunset, 0 towards the sunrise
  float W=.5+.5*dot(vec2(cos(a),sin(a)),normalize(vec2(-.82,.57)));
  vec3 w=vec3(f3(P*.16,3),f3(P*.16+31.,3),f3(P*.16+57.,3))-.44;P+=w*vec3(5.,5.,2.);
  float pf=puff(P*vec3(.16,.16,.34)),big=f3(P*vec3(.030,.030,.07)+9.,3),n=f3(P*vec3(.11,.11,.30)+21.,6);
  // the bank: a flat foot, a heaped top, holes
  float foot=3.9+5.*(f3(vec3(P.xy*.035,3.),3)-.44),head=foot+1.3+7.5*smoothstep(.30,.62,f3(vec3(P.xy*.030,8.),3))*K.y;
  float s=min((P.z-foot)*.75,(head-P.z)*.42)+(pf-.56)*2.6+(n-.47)*2.4-1.9*(1.-smoothstep(.45,.9,W))-(1.-K.y)*3.;
  float th=smoothstep(-.1,2.6,s);
  // loose clumps higher up and all around, larger overhead
  vec3 d=vec3(cos(a)*cos(radians(el)),sin(radians(el)),sin(a)*cos(radians(el)));vec2 p=d.xz/(d.y+.16)+Sd;
  float cov=fbm(p*.55+4.),q=fbm(p*1.9+vec2(3.,9.)+cov*1.4),q2=puff(vec3(p*3.1,1.))*.5+fbm(p*5.3)*.3;
  float c2=cov*.60+q*.55+q2*.34+.10*K.x-.03*W-.875;c2=smoothstep(.0,.26,c2)*.72*smoothstep(1.6,4.5,el)*(1.-.6*smoothstep(35.,75.,el));
  float c3=big*.9+n*.75+pf*.30-1.03+.10*K.x;c3=smoothstep(.0,.30,c3)*.75*smoothstep(1.,2.4,el)*(1.-smoothstep(13.,20.,el));
  th=max(th,max(c2,c3)*min(1.,K.x*1.5));
  // ice cloud: long combed threads with a few bends
  vec2 r=mat2(.83,.56,-.56,.83)*p;r+=vec2(fbm(r*.8),fbm(r*.8+17.))*.75;float ci=fbm(vec2(r.x*.9,r.y*5.))*.55+fbm(vec2(r.x*3.,r.y*17.))*.30+fbm(r*.6+40.)*.55;ci=smoothstep(.56,.98,ci)*K.z*smoothstep(3.,9.,el);
  gl_FragColor=vec4(th,ci,0.,1.);}`});
 const q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m),s=new THREE.Scene();q.frustumCulled=false;s.add(q);const o=r.getRenderTarget();r.setRenderTarget(rt);const oc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);r.render(s,oc);
 // the same once more, tiny, for the sun's light on the ground: is the sun behind a cloud? Comes back in its own time, nothing waits for it
 const lo=new THREE.WebGLRenderTarget(256,64,{depthBuffer:false}),D=new Uint8Array(65536);r.setRenderTarget(lo);r.render(s,oc);r.setRenderTarget(o);m.dispose();q.geometry.dispose();
 r.readRenderTargetPixelsAsync(lo,0,0,256,64,D).then(()=>{COVER.d=D;COVER.on&&COVER.on()}).catch(()=>{}).then(()=>lo.dispose());return rt.texture}
// 0 to 1: how much cloud is in front of the sun (d: way to the sun)
export const COVER={d:null,on:null,at(d){const D=this.d,el=Math.asin(d.y)*180/Math.PI;if(!D||el<-1)return 0;const x=((Math.atan2(d.z,d.x)*.15915494+.5+shared.uCld.value)%1+1)%1*256-.5,y=Math.sqrt(Math.max(el,.3)/90)*64-.5,i=Math.floor(x),j=Math.max(0,Math.floor(y)),u=x-i,v=Math.max(0,y-j),g=(a,b)=>D[(Math.min(63,b)*256+(a+256)%256)*4]/255,t=(g(i,j)*(1-u)+g(i+1,j)*u)*(1-v)+(g(i,j+1)*(1-u)+g(i+1,j+1)*u)*v;
 return(1-Math.exp(-t*6))*(1-shared.uStorm.value)*(1-THREE.MathUtils.smoothstep(el,20,30))}};
export class Sky{
 constructor(renderer){
  this.r=renderer;this.rt=new THREE.WebGLRenderTarget(512,192,{type:THREE.HalfFloatType,wrapS:THREE.RepeatWrapping,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false});
  shared.tSky.value=this.rt.texture;
  this.u={uMoonA,uStorm:shared.uStorm,uSunDir:shared.uSunDir,uDust:{value:1},uNight:shared.uNight,uCity:{value:new THREE.Color(.020,.0115,.0085)},uHz:{value:new THREE.Vector4()}};
  this.quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({uniforms:this.u,depthTest:false,depthWrite:false,toneMapped:false,
   vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',
   fragmentShader:'varying vec2 vUv;uniform vec4 uHz;'+ATMO+'void main(){float a=(vUv.x-.5)*6.2831853;if(vUv.y<.0209){vec3 q=vec3(cos(a),.035,sin(a));vec3 h=skyFull(normalize(q));float m=max(0.,dot(normalize(q),uSunDir)),l=dot(h,vec3(.25,.6,.15));h=mix(h,vec3(l)*vec3(1.55,.86,.42),.6*uHz.w)*(.34+.22*m)+uHz.rgb*(.010+.035*pow(m,3.)+.05*pow(m,24.));gl_FragColor=vec4(h,uHz.w*(.55+.45*m*m)*(.72+.38*sin(a*3.+1.)*sin(a*7.3+.4)+.25*sin(a*17.+2.)));return;}float e=vUv.y*vUv.y*1.5707963;gl_FragColor=vec4(skyFull(vec3(cos(a)*cos(e),sin(e),sin(a)*cos(e))),1.);}'}));this.quad.frustumCulled=false;
  this.qs=new THREE.Scene();this.qs.add(this.quad);this.qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
  this.moon=new THREE.Vector3(.62,.52,-.58).normalize();
  this.mat=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,depthTest:true,toneMapped:false,fog:false,
   uniforms:{tSky:shared.tSky,uSunDir:shared.uSunDir,uSunCol:shared.uSunCol,uNight:shared.uNight,uTime:shared.uTime,uMoon:{value:this.moon},...moonU,uGround:{value:new THREE.Color(.2,.16,.12)},uDisc:{value:1},uCloud:{value:1},tCloud:{value:cloudPic(renderer)},uCld:shared.uCld,uCSun:this.cs={value:new THREE.Color()}},
   vertexShader:'varying vec3 vD;void main(){vD=position;vec4 p=projectionMatrix*vec4(mat3(viewMatrix)*position,1.);gl_Position=p.xyww;}',
   fragmentShader:'varying vec3 vD;uniform vec3 uSunDir,uSunCol,uMoon,uGround;uniform float uNight,uTime,uDisc,uCloud;uniform sampler2D tCloud;uniform vec3 uCSun;uniform float uCld;'+SKYLOOK+NOISE+moonGLSL+`
   void main(){vec3 d=normalize(vD);vec3 c=skyAt(d);
    if(d.y<-.002){gl_FragColor=vec4(uGround,1.);return;}
    // stars and a faint Milky Way
    float n=uNight*smoothstep(.0,.22,d.y);
    if(n>.01&&uDisc>.5){vec3 a=abs(d);vec3 q=d*170.;vec3 i=floor(q);vec3 f=fract(q)-.5;float r=h21(i.xy+i.z*17.13);vec3 o=vec3(h21(i.yz+3.1),h21(i.zx+5.7),h21(i.xy+9.2))-.5;float s=smoothstep(.16,.0,length(f-o*.6))*step(.965,r);
     float b=pow(h21(i.zy+1.7),7.)*1.1+.05;s*=b*(.8+.2*sin(uTime*(2.+5.*o.x)+r*90.));vec3 sc=mix(vec3(1.,.82,.66),vec3(.68,.8,1.),h21(i.xz));c+=sc*s*n*2.6*uStars.x;
     vec3 ax=normalize(vec3(.55,.42,.72));float band=dot(d,ax);vec3 mt_=normalize(vec3(0.,1.,0.)-ax*ax.y),mo_=cross(ax,mt_);vec2 mu=vec2(atan(dot(d,mo_),dot(d,mt_))*2.,band*3.4);float mw=exp(-band*band*22.)*(.35+1.1*fbm(mu*3.))*smoothstep(.95,.35,fbm(mu*5.+3.)*1.5*exp(-band*band*60.)+.15);c+=vec3(.0062,.0058,.0072)*2.4*mw*n*uStars.y;}
    // clouds: thickness comes from a picture drawn once at the start (cloudPic), light is worked out here. Thin edges near the sun glow, thick parts stay dark
    float thru=1.;if(uCloud>0.&&d.y>.002){float wetK=0.,el=asin(d.y)*57.29578,az=atan(d.z,d.x);vec2 uv=vec2(az*.15915494+.5+uCld,sqrt(el/90.));
     vec2 e2=vec2(az*57.29578+uCld*360.,el*1.7);float fine=vn(e2*2.6)*.6+vn(e2*6.1+3.7)*.4-.5;
     vec4 k=textureLod(tCloud,uv,0.);k.g=textureLod(tCloud,uv-vec2(uCld*.55,0.),0.).g;float edge=1.-smoothstep(.05,.55,k.r);float th=max(0.,k.r+fine*.16*edge*smoothstep(0.,.10,k.r)+wetK*.22*smoothstep(.0,.3,k.r));
     float mu=dot(d,uSunDir),mp=max(mu,0.),low=smoothstep(.34,.0,uSunDir.y);
     // the way to the sun inside the picture: is there less cloud on that side? then this side is lit
     vec3 rt=normalize(vec3(-d.z,0.,d.x)),upv=cross(rt,d);upv*=sign(upv.y);vec2 sd=vec2(dot(uSunDir,rt),dot(uSunDir,upv));sd/=max(length(sd),.15);
     vec2 st=vec2(sd.x/360.,sd.y*.5/90./max(uv.y,.08));float t1=textureLod(tCloud,uv+st*.55,0.).r,t2=textureLod(tCloud,uv+st*1.6,0.).r;
     float lit=clamp(.5+(th-t1)*1.6+(th-t2)*.9,0.,1.5)*exp(-t2*1.3);
     float fw=.05+2.1*pow(mp,9.)+12.*pow(mp,40.)+22.*pow(mp,400.),bk=.5-.5*mu;
     vec3 air=skyAt(vec3(d.x,max(d.y,.05),d.z)),top=skyAt(normalize(vec3(d.x*.6,.75,d.z*.6)));
     float rim=th*exp(1.-th*13.)*13.*smoothstep(.02,.07,th)*clamp(.85+(th-t2)*1.8,.15,1.);
     vec3 body=(top*.62+air*.14)*mix(1.,.50,smoothstep(.1,.8,th)*low*(1.-.75*smoothstep(-.02,-.11,uSunDir.y)))+uCSun*(lit*mix(.34,.060+.105*bk+.05*pow(mp,6.),low)+.010);
     vec3 cl=body*mix(vec3(1.),vec3(.30,.27,.33),low*smoothstep(.70,.96,mp)*smoothstep(.06,.40,th))+mix(vec3(1.),vec3(.34,.17,.05),low)*uCSun*exp(-th*3.6)*fw*.05*low;
     // gold: a hair-thin line where a cloud ends towards the sun, and wisps lit from behind. Gold close to the sun, orange further off, and only in some places
     float gA=low*uCloud*smoothstep(.70,.96,mp)*smoothstep(.0,.03,d.y)*smoothstep(-.06,.0,uSunDir.y),gM=0.;vec3 gold=vec3(0.);
     if(gA*th>.0002){float some=max(smoothstep(-.35,.15,sin(uv.x*43.9823+el*.37)*sin(uv.x*69.115-el*.29+1.)),smoothstep(.985,.998,mp)),t3=textureLod(tCloud,uv-st*.9,0.).r-t2;
      float line=smoothstep(.02,.045,th)*exp(-max(0.,th-.055)*30.)*smoothstep(.02,.14,abs(t3))*mix(.55,1.,step(0.,t3)),wisp=smoothstep(.02,.10,th)*exp(-max(0.,th-.1)*6.);
      gold=dot(c,vec3(.3,.55,.15))*mix(vec3(6.0,1.75,.12),vec3(9.0,3.9,.25),smoothstep(.90,.995,mp));gM=gA*clamp(line*some*.95+wisp*(.05+.16*some),0.,1.);}
     float a=(1.-exp(-th*th*60.-th*3.))*uCloud*smoothstep(.0,.012,d.y);
     // high thin ice cloud: never dark, catches the color around the sun
     float ci=k.g*uCloud;vec3 cc=top*.55+air*.45+uCSun*(.035+.05*bk+.26*pow(mp,4.)+.8*pow(mp,30.));c=mix(c,cc,ci*.62);
     // distance: clouds low over the mountains fade into the air
     a*=mix(.55,1.,smoothstep(.01,.09,d.y));cl+=vec3(.0010,.0013,.002)*uNight;c=mix(c,cl,a)+mix(vec3(1.),vec3(1.,.66,.30),low)*uCSun*rim*fw*.24*(1.-.72*low)*uCloud*mix(.35,1.,low)*smoothstep(.0,.03,d.y);c=mix(c,gold,gM);thru=exp(-th*15.*uCloud*uCloud)*(1.-.35*ci);}
    if(uDisc>.5){float mu=dot(d,uSunDir);float sd=smoothstep(.99990,.99996,mu);c+=uSunCol*sd*190.*thru;c+=uSunCol*mix(.30-.20*smoothstep(.34,.0,uSunDir.y),1.,thru)*(.9*pow(max(mu,0.),2600.)+.22*pow(max(mu,0.),420.)+.030*pow(max(mu,0.),48.));
     c=mix(c,moonOn(c,skyAt(d),d,uMoon),thru);}
    gl_FragColor=vec4(c,1.);}`});
  this.dome=new THREE.Mesh(new THREE.SphereGeometry(1,48,32),this.mat);this.dome.frustumCulled=false;this.dome.renderOrder=-10;
  this.pm=new THREE.PMREMGenerator(renderer);this.envScene=new THREE.Scene();const em=this.mat.clone();em.uniforms=Object.assign({},this.mat.uniforms,{uDisc:{value:0}});em.vertexShader='varying vec3 vD;void main(){vD=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';em.depthTest=false;
  const e=new THREE.Mesh(new THREE.SphereGeometry(10,48,32),em);this.envScene.add(e);this.env=null;
 }
 // direct sunlight that survives the air at this height above the horizon
 static sunColor(el,dust){const s=Math.sin(Math.max(el,-.6)*Math.PI/180),am=1/(Math.max(s,0)+.15*Math.pow(Math.max(el,-.6)+3.885,-1.253));const t=[5.8e-6,13.5e-6,33.1e-6].map((b,i)=>Math.exp(-(b*8000*am*.80+dust*4.4e-6*1300*am+[.65,1.881,.085][i]*1e-6*15000*Math.min(am,14)*.7)));return new THREE.Color(t[0],t[1],t[2]);}
 bake(ground,keep){{const el=Math.asin(shared.uSunDir.value.y)*180/Math.PI,ss=THREE.MathUtils.smoothstep,st=shared.uStorm.value,mix_=e=>e<14?e*.55+1.2:e-5.1,k=ss(el,-5.5,-.5)*(1-.9*st),c=Sky.sunColor(Math.max(mix_(el),.3),this.u.uDust.value);this.cs.value.copy(c).lerp(new THREE.Color(.50,.34,.36).multiplyScalar(c.r),.45*ss(-el,-.5,2.5)).multiplyScalar(3.2*k);this.u.uHz.value.set(c.r*3*k,c.g*3*k,c.b*3*k,HZ*ss(el,-7,-1)*(1-.72*ss(el,9,26))*(1-st))}const r=this.r,p=r.getRenderTarget();r.setRenderTarget(this.rt);r.render(this.qs,this.qc);r.setRenderTarget(p);this.mat.uniforms.uGround.value.copy(ground);
  if(keep&&this.env)return this.env.texture;const old=this.env;this.env=this.pm.fromScene(this.envScene,0,.1,100);if(old)old.dispose();return this.env.texture;}
}
// fog that fades into the sky behind it, plus a thin layer of dust near the ground
THREE.ShaderChunk.fog_pars_vertex='#ifdef USE_FOG\nvarying vec3 vFogDir;\n#endif';
THREE.ShaderChunk.fog_vertex='#ifdef USE_FOG\nvFogDir=(vec4(mvPosition.xyz,0.)*viewMatrix).xyz;\n#endif';
export const FOG='uniform vec4 uFog;uniform vec3 uGlow;'+SKYLOOK+`
float fogAmt(vec3 v){float L=length(v);float y0=max(cameraPosition.y,0.),y1=max(cameraPosition.y+v.y,0.);float dy=y1-y0;float e0=exp(-y0/uFog.z),e1=exp(-y1/uFog.z);float m=abs(dy)<.01?e0:uFog.z*(e0-e1)/dy;return max(1.-exp(-L*(uFog.x+uFog.y*m)),smoothstep(.55,1.1,L*uFog.w));}
vec3 fogCol(vec3 v){vec3 d=normalize(v);return skyAt(vec3(d.x,max(d.y,0.)*.6+.012,d.z))*.97+uGlow;}
`;
THREE.ShaderChunk.fog_pars_fragment='#ifdef USE_FOG\nuniform float uOut;varying vec3 vFogDir;'+FOG+'\n#endif';
THREE.ShaderChunk.fog_fragment='#ifdef USE_FOG\ngl_FragColor.rgb=mix(max(gl_FragColor.rgb,vec3(0.)),fogCol(vFogDir),max(uOut*min(.6,length(vFogDir)*.0025),fogAmt(vFogDir)));{float L_=length(vFogDir);if(L_>350.){vec3 q_=vFogDir/L_;vec4 h_=textureLod(tSky,vec2(atan(q_.z,q_.x)*.15915494+.5,.0078),0.);gl_FragColor.rgb=mix(gl_FragColor.rgb,h_.rgb,h_.a*smoothstep(350.,4200.,L_)*exp(-max(q_.y,0.)*max(q_.y,0.)*420.));}}if(uOut>0.)gl_FragColor.a*=clamp(1.-uOut+(fract(52.9829*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))))-.5)*.3,0.,1.);\n#endif';
export const lightFx={f:null};
// uOut: 1 = still hidden in the haze, 0 = there. enter(o) brings an object out of it over about a second and a half; enterTick runs once a frame
export const pop=/[?&]pop=(old|fade|haze|cars)/.exec(location.search)?.[1]||(/[?&]smooth=0/.test(location.search)||/iPhone|iPad|iPod|Android/.test(navigator.userAgent)||navigator.maxTouchPoints>1&&/Mac/.test(navigator.platform)||new URLSearchParams(location.search).has('phone')?'cars':'fade');
// the distant cars on phones: alpha to coverage on from the first time they are drawn, and for good, see patch-phone-less-stutter.py
export function always(r){if(pop!='cars')return;r.userData.cars=1;r.traverse(o=>{if(!o.isMesh||[].concat(o.material).some(m=>m.transparent))return;o.a2c=true;o.userData.a2c=1;const a=o.onBeforeRender,b=o.onAfterRender;
 o.onBeforeRender=function(R,...q){a.call(this,R,...q);const g=R.getContext();R.state.disable(g.SAMPLE_ALPHA_TO_COVERAGE);g.enable(g.SAMPLE_ALPHA_TO_COVERAGE)};o.onAfterRender=function(R,...q){const g=R.getContext();g.disable(g.SAMPLE_ALPHA_TO_COVERAGE);b.call(this,R,...q)}})}
const keepA2C=!/[?&]same=0\b/.test(location.search);const COME=[];export function enter(o,t=1.6,more){if(pop=='old'||pop=='cars'&&!o.userData?.cars)return;const U=new Set(),H=[];for(const g of[].concat(o))g.traverse(o=>{let y=0;for(const m of[].concat(o.material||[]))if(m.uOut){U.add(m.uOut);y=!m.transparent&&!enter.plain}
  // solid things dissolve: the card turns their alpha into how many of a pixel's edge samples they cover. Set around three's own bookkeeping, so that no shader has to be built again
  if(y&&!o.userData.a2c){o.a2c=keepA2C;const a=o.onBeforeRender,b=o.onAfterRender;H.push(()=>{o.onBeforeRender=a;o.onAfterRender=b});o.onBeforeRender=function(R,...q){a.call(this,R,...q);const g=R.getContext();R.state.disable(g.SAMPLE_ALPHA_TO_COVERAGE);g.enable(g.SAMPLE_ALPHA_TO_COVERAGE)};o.onAfterRender=function(R,...q){const g=R.getContext();g.disable(g.SAMPLE_ALPHA_TO_COVERAGE);b.call(this,R,...q)}}});for(const u of U)u.value=1;COME.push({U,H,t,k:0,more});more&&more(0)}
export function enterTick(dt){for(let i=COME.length;i--;){const c=COME[i];c.k=Math.min(1,c.k+Math.min(dt,.05)/c.t);const e=c.k*c.k*(3-2*c.k);for(const u of c.U)u.value=1-e;c.more&&c.more(e);if(c.k>=1){if(!keepA2C)for(const h of c.H)h();COME.splice(i,1)}}}
export function haze(m,extra){const uOut=m.uOut||(m.uOut={value:0});const prev=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{s.uniforms.uOut=uOut;s.uniforms.tSky=shared.tSky;s.uniforms.uFog=shared.uFog;s.uniforms.uGlow=shared.uGlow;if(extra)extra(s,r);if(!extra||!/^(ground|mound)/.test(extra.key||''))lightFx.f&&lightFx.f(s,extra&&extra.key);};m.customProgramCacheKey=()=>'hz'+(extra?extra.key||extra.toString().length:'');return m;}
