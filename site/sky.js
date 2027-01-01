// Sky, haze and the key light. One small sky texture feeds the dome, the fog and the reflections, so they always agree.
import * as THREE from 'three';
export const shared={tSky:{value:null},uFog:{value:new THREE.Vector4(4.2e-5,6e-4,14,0)},uSunDir:{value:new THREE.Vector3(0,1,0)},uSunCol:{value:new THREE.Color(1,1,1)},uNight:{value:0},uTime:{value:0},uWind:{value:new THREE.Vector3(0,0,0)},uGlow:{value:new THREE.Color(0,0,0)},uStorm:{value:0}};
export const SKYLOOK=`
uniform sampler2D tSky;
vec3 skyAt(vec3 d){ d.y=max(d.y,.0015); d=normalize(d); float u=atan(d.z,d.x)*.15915494+.5; float v=sqrt(asin(clamp(d.y,0.,1.))*.63661977); return textureLod(tSky,vec2(u,v),0.).rgb; }`;
const ATMO=`
uniform vec3 uSunDir; uniform float uDust,uNight,uStorm; uniform vec3 uCity;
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
vec3 skyFull(vec3 rd){vec3 c=atmo(rd);float h=max(rd.y,0.);c+=vec3(.0011,.0017,.0036)*(.35+.65*exp(-h*3.))*(.25+uNight*1.6);
 float az=dot(normalize(rd.xz+1e-5),normalize(vec2(-.25,1.)));c+=uNight*uCity*exp(-h*9.)*smoothstep(-.75,.9,az);if(uStorm>0.){float l=dot(c,vec3(.25,.6,.15));c=mix(c,vec3(l)*vec3(1.20,.98,.74),uStorm*.72);c*=1.+uStorm*.5;c/=1.+uStorm*l*2.6;}return c;}`;
const NOISE=`
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
// whole numbers on purpose: with decimals, graphics cards round the shared corner of two cells differently and the clouds get straight cuts
float hi(ivec2 i){uvec2 q=uvec2(i)*uvec2(1597334673u,3812015801u);uint n=(q.x^q.y)*1597334673u;n^=n>>15u;n*=2246822519u;return float(n>>8u)*(1./16777216.);}
float vn(vec2 p){vec2 g=floor(p),f=p-g;ivec2 i=ivec2(g);f=f*f*(3.-2.*f);return mix(mix(hi(i),hi(i+ivec2(1,0)),f.x),mix(hi(i+ivec2(0,1)),hi(i+1),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*vn(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.5;}return s;}`;
export class Sky{
 constructor(renderer){
  this.r=renderer;this.rt=new THREE.WebGLRenderTarget(512,192,{type:THREE.HalfFloatType,wrapS:THREE.RepeatWrapping,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false});
  shared.tSky.value=this.rt.texture;
  this.u={uStorm:shared.uStorm,uSunDir:shared.uSunDir,uDust:{value:1},uNight:shared.uNight,uCity:{value:new THREE.Color(.020,.0115,.0085)}};
  this.quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({uniforms:this.u,depthTest:false,depthWrite:false,toneMapped:false,
   vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',
   fragmentShader:'varying vec2 vUv;'+ATMO+'void main(){float a=(vUv.x-.5)*6.2831853;float e=vUv.y*vUv.y*1.5707963;gl_FragColor=vec4(skyFull(vec3(cos(a)*cos(e),sin(e),sin(a)*cos(e))),1.);}'}));this.quad.frustumCulled=false;
  this.qs=new THREE.Scene();this.qs.add(this.quad);this.qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
  this.moon=new THREE.Vector3(.62,.52,-.58).normalize();
  this.mat=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,depthTest:true,toneMapped:false,fog:false,
   uniforms:{tSky:shared.tSky,uSunDir:shared.uSunDir,uSunCol:shared.uSunCol,uNight:shared.uNight,uTime:shared.uTime,uMoon:{value:this.moon},uGround:{value:new THREE.Color(.2,.16,.12)},uDisc:{value:1},uCloud:{value:1}},
   vertexShader:'varying vec3 vD;void main(){vD=position;vec4 p=projectionMatrix*vec4(mat3(viewMatrix)*position,1.);gl_Position=p.xyww;}',
   fragmentShader:'varying vec3 vD;uniform vec3 uSunDir,uSunCol,uMoon,uGround;uniform float uNight,uTime,uDisc,uCloud;'+SKYLOOK+NOISE+`
   void main(){vec3 d=normalize(vD);vec3 c=skyAt(d);
    if(d.y<-.002){gl_FragColor=vec4(uGround,1.);return;}
    // stars and a faint Milky Way
    float n=uNight*smoothstep(.0,.22,d.y);
    if(n>.01&&uDisc>.5){vec3 a=abs(d);vec3 q=d*170.;vec3 i=floor(q);vec3 f=fract(q)-.5;float r=h21(i.xy+i.z*17.13);vec3 o=vec3(h21(i.yz+3.1),h21(i.zx+5.7),h21(i.xy+9.2))-.5;float s=smoothstep(.16,.0,length(f-o*.6))*step(.965,r);
     float b=pow(h21(i.zy+1.7),7.)*1.1+.05;s*=b*(.8+.2*sin(uTime*(2.+5.*o.x)+r*90.));vec3 sc=mix(vec3(1.,.82,.66),vec3(.68,.8,1.),h21(i.xz));c+=sc*s*n*2.6;
     vec3 ax=normalize(vec3(.55,.42,.72));float band=dot(d,ax);vec3 mt_=normalize(vec3(0.,1.,0.)-ax*ax.y),mo_=cross(ax,mt_);vec2 mu=vec2(atan(dot(d,mo_),dot(d,mt_))*2.,band*3.4);float mw=exp(-band*band*22.)*(.35+1.1*fbm(mu*3.))*smoothstep(.95,.35,fbm(mu*5.+3.)*1.5*exp(-band*band*60.)+.15);c+=vec3(.0062,.0058,.0072)*2.4*mw*n;}
    // scattered high cloud, lit from below when the sun is low
    if(uCloud>0.&&d.y>.012){vec2 p=d.xz/(d.y+.09);p+=vec2(uTime*.0016,0.);float cover=fbm(p*.42+11.);float q=fbm(p*2.3+vec2(3.,9.)+cover);float de=smoothstep(.56,.80,q*.62+cover*.52)*smoothstep(.012,.10,d.y)*uCloud;
     float q2=fbm((p+uSunDir.xz*.05)*2.3+vec2(3.,9.)+cover);float lit=clamp(.55+(q-q2)*4.,0.,1.5);float mu=max(0.,dot(d,uSunDir));
     vec3 cl=skyAt(normalize(vec3(d.x,.55,d.z)))*.75+uSunCol*vec3(1.,.8,.85)*((.030+.10*smoothstep(.25,.0,uSunDir.y))*lit*(1.+3.*pow(mu,6.)));cl+=vec3(.0010,.0013,.002)*uNight;c=mix(c,cl,de*.72);}
    if(uDisc>.5){float mu=dot(d,uSunDir);float sd=smoothstep(.99990,.99996,mu);c+=uSunCol*sd*190.;c+=uSunCol*(.9*pow(max(mu,0.),2600.)+.22*pow(max(mu,0.),420.)+.030*pow(max(mu,0.),48.));
     float mm=dot(d,uMoon);vec3 mt=normalize(cross(uMoon,vec3(0.,1.,0.)));vec3 mb=cross(mt,uMoon);vec2 m2=vec2(dot(d,mt),dot(d,mb))/.0072;float r=length(m2);float disc=smoothstep(1.,.94,r)*step(0.,mm);float ph=smoothstep(-.35,.25,m2.x*.8+m2.y*.5+.35);
     c+=uNight*(disc*ph*(.55+.5*fbm(m2*2.2+4.))*vec3(1.,.95,.86)*1.15+vec3(.6,.7,1.)*.010*pow(max(mm,0.),700.));}
    gl_FragColor=vec4(c,1.);}`});
  this.dome=new THREE.Mesh(new THREE.SphereGeometry(1,48,32),this.mat);this.dome.frustumCulled=false;this.dome.renderOrder=-10;
  this.pm=new THREE.PMREMGenerator(renderer);this.envScene=new THREE.Scene();const em=this.mat.clone();em.uniforms=Object.assign({},this.mat.uniforms,{uDisc:{value:0}});em.vertexShader='varying vec3 vD;void main(){vD=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';em.depthTest=false;
  const e=new THREE.Mesh(new THREE.SphereGeometry(10,48,32),em);this.envScene.add(e);this.env=null;
 }
 // direct sunlight that survives the air at this height above the horizon
 static sunColor(el,dust){const s=Math.sin(Math.max(el,-.6)*Math.PI/180),am=1/(Math.max(s,0)+.15*Math.pow(Math.max(el,-.6)+3.885,-1.253));const t=[5.8e-6,13.5e-6,33.1e-6].map((b,i)=>Math.exp(-(b*8000*am*.80+dust*4.4e-6*1300*am+[.65,1.881,.085][i]*1e-6*15000*Math.min(am,14)*.7)));return new THREE.Color(t[0],t[1],t[2]);}
 bake(ground){const r=this.r,p=r.getRenderTarget();r.setRenderTarget(this.rt);r.render(this.qs,this.qc);r.setRenderTarget(p);this.mat.uniforms.uGround.value.copy(ground);
  const old=this.env;this.env=this.pm.fromScene(this.envScene,0,.1,100);if(old)old.dispose();return this.env.texture;}
}
// fog that fades into the sky behind it, plus a thin layer of dust near the ground
THREE.ShaderChunk.fog_pars_vertex='#ifdef USE_FOG\nvarying vec3 vFogDir;\n#endif';
THREE.ShaderChunk.fog_vertex='#ifdef USE_FOG\nvFogDir=(vec4(mvPosition.xyz,0.)*viewMatrix).xyz;\n#endif';
export const FOG='uniform vec4 uFog;uniform vec3 uGlow;'+SKYLOOK+`
float fogAmt(vec3 v){float L=length(v);float y0=max(cameraPosition.y,0.),y1=max(cameraPosition.y+v.y,0.);float dy=y1-y0;float e0=exp(-y0/uFog.z),e1=exp(-y1/uFog.z);float m=abs(dy)<.01?e0:uFog.z*(e0-e1)/dy;return max(1.-exp(-L*(uFog.x+uFog.y*m)),smoothstep(.55,1.1,L*uFog.w));}
vec3 fogCol(vec3 v){vec3 d=normalize(v);return skyAt(vec3(d.x,max(d.y,0.)*.6+.012,d.z))*.97+uGlow;}
`;
THREE.ShaderChunk.fog_pars_fragment='#ifdef USE_FOG\nuniform float uOut;varying vec3 vFogDir;'+FOG+'\n#endif';
THREE.ShaderChunk.fog_fragment='#ifdef USE_FOG\ngl_FragColor.rgb=mix(max(gl_FragColor.rgb,vec3(0.)),fogCol(vFogDir),max(uOut*min(.6,length(vFogDir)*.0025),fogAmt(vFogDir)));if(uOut>0.)gl_FragColor.a*=clamp(1.-uOut+(fract(52.9829*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))))-.5)*.3,0.,1.);\n#endif';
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
