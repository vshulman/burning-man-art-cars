# art4.py in out : adds Mariposa and Dream Slide to the page's art.js. Run after round3/art3.py. Every text must be found exactly once
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
assert 'mariposa' not in s
r("export const PIECES=[\n","""export const PIECES=[
 {id:'mariposa',n:'Mariposa',y:2023,by:'Christopher Schardt',d:"A porch swing beneath a butterfly of 39,000 lights. Swing, and its wings beat.",x:124,z:26,r:-.5,rad:6,h:6.4,hit:[[0,.8,4.2],[-4.3,4.2,.7],[4.3,4.2,.7],[-5,-.6,.7],[5,-.6,.7],[-1.46,-2.7,.4],[1.46,-2.7,.4],[-2.7,-4.6,.3],[2.7,-4.6,.3]],lamps:[[2.1,4.6,1.6,13,C(1,.5,.5)],[-2.1,4.6,1.6,13,C(1,.5,.5)],[0,2.2,1.5,9,C(.5,.5,.5)]],pool:[[2.4,4.2,1.8,26,60,'w'],[-2.4,4.2,1.8,26,60,'w']]},
 {id:'dream-slide',n:'Dream Slide',y:2024,by:'William Nemitoff',d:"A unicorn you climb from the inside, then ride its glowing mane back down.",x:-130,z:22,r:.5,rad:5,h:6.2,hit:[[0,0,1.4],[-1.75,-.9,.9],[-2.05,.4,.7],[-1.6,1.6,.75],[-.4,-1.7,.7]],lamps:[[-2.6,1.1,.4,9,C(1,.5,.5)],[.3,1.6,-2.5,9,C(1,.5,.5)],[0,4,.1,6,C(1,.8,.7)]],pool:[[-2.4,1.2,.6,18,40,'w'],[.2,1.5,-2.2,18,34,'w'],[.6,2.4,1.2,14,14,'w']]},
""")
# the butterfly's patterns: slow scenes that melt into each other. The same colours, roughly, light the ground
r("// the piece's own lamps: soft pools","""// coated film: what it doesn't mirror it lets through, and both change with the angle. l: path in nanometres
const FILM='vec3 film(float l){return .5+.5*cos(6.2832*l/vec3(625.,535.,455.));}\\nvec3 mane(vec2 u,float t){return mix(vec3(1.),hq(u.x*.95+u.y*.32-t*.045),.86);}\\n';
const FLY=`vec3 fly(float k,vec2 p,float t){float r=length(p),an=atan(p.y,abs(p.x)),sd=sign(p.x);vec2 c=vec2(abs(p.x)-.50,p.y-.13);float q=length(c),b=atan(c.y,c.x*sd);
  if(k<.5)return hq(r*1.35-t*.11)*(.55+.45*sin(r*9.-t*1.5));
  if(k<1.5){float w=smoothstep(-.25,.75,sin(b*2.+q*13.-t*1.7));return mix(hq(.62+.06*sin(t*.3)),hq(.92+.08*sin(t*.21)),w)*(.22+.95*w);}
  if(k<2.5){float ce=abs(fract(an*2.9+.25)-.5)*2.,ri=smoothstep(.80,.96,q*2.1+.25*sin(an*7.)),v=smoothstep(.10,.34,ce)*(1.-ri)*smoothstep(.10,.2,r);vec3 m=mix(vec3(1.,.20,.01),vec3(1.,.50,.04),.5+.5*sin(r*7.-t*.9))*v;float dt_=step(.55,fract(sin(dot(floor(vec2(an*13.,q*16.)),vec2(12.99,78.23)))*437.5));return m+vec3(.8,.85,1.)*ri*dt_*(.6+.4*sin(t*2.+an*20.))+vec3(.04,.01,.09);}
  if(k<3.5){float w=pow(.5+.5*sin(r*8.-t*2.1+sin(an*3.)*.6),4.);return mix(vec3(.02,.10,1.)*(.35+.65*smoothstep(.2,1.,r)),vec3(1.,.95,.9),w);}
  if(k<4.5){float n=sin(p.x*5.+t*.7)+sin(p.y*6.3-t*.53+p.x*3.)+sin((p.x-p.y)*4.1+t*.41);return hq(n*.16+t*.04)*(.30+.80*smoothstep(-.6,1.6,sin(n*3.+t)));}
  float e=smoothstep(.02,.0,abs(fract(q*2.4-t*.22)-.5)-.17);return mix(vec3(.05,.55,.28),vec3(.95,.10,.60),step(0.,sd))*(.18+.95*e)+vec3(.9,.85,.6)*smoothstep(.12,.02,q);}
 vec3 flies(vec2 p,float t){float k=t/19.,m=smoothstep(.80,1.,fract(k)),a=mod(floor(k),6.);vec3 c=max(mix(fly(a,p,t),fly(mod(a+1.,6.),p,t),m),0.);return c*.85/(.45+dot(c,vec3(.25,.65,.1)));}\\n`;
const HQ=h=>[0,.667,.333].map(o=>Math.min(1,Math.max(0,Math.abs((((h+o)%1)+1)%1*6-3)-1))),flyC=(t,i)=>{const f=k=>k==0?HQ(.75-t*.11).map(v=>v*.7+.12):k==1?HQ(.75+.15*Math.sin(t*1.7+i)).map(v=>v*.6+.05):k==2?[.75,.24,.04]:k==3?[.25,.32,.95].map(v=>v*(.75+.35*Math.sin(t*2.1))):k==4?HQ(t*.04+i*.2+.1*Math.sin(t*.5)).map(v=>v*.6+.12):i?[.08,.42,.24]:[.62,.10,.42],k=t/19,a=Math.floor(k)%6,m=Math.min(1,Math.max(0,(k%1-.8)*5)),A=f(a),B=f((a+1)%6);const c=A.map((v,j)=>v+(B[j]-v)*m),l=.8/(.45+c[0]*.25+c[1]*.65+c[2]*.1);return c.map(v=>v*l)};
// how far the porch swing is from rest, -1 to 1
const SWG=t=>Math.sin(t*1.85)*(.8+.2*Math.sin(t*.13));
// the piece's own lamps: soft pools""")
r("side:/leaf|birds|glow|cut/","side:/leaf|birds|glow|cut|led|dic/")
r("   if(kind=='leaf'){s.vertexShader","""   // lamps you can count from close by, one line of light from further away. vPk: along the strip, what it is, its length, how bright
   if(kind=='led'){s.vertexShader=s.vertexShader.replace('vAu=uv;','vAu=uv;if(determinant(modelMatrix)<0.)vAu.x=-vAu.x;');
    f=f.replace(HOLE,HOLE+'\\n'+HUE+FILM+FLY).replace('#include <color_fragment>',`vec4 pk=clamp(vPk,0.,1.);vec2 au=clamp(vAu,-1.2,1.2);float md=pk.g;vec3 q=vColor.rgb*vColor.rgb;diffuseColor.rgb=q*(md>.93?.8:1.);`)
     .replace('#include <roughnessmap_fragment>','float roughnessFactor=md<.37?.5:md>.93?.28:.45;').replace('#include <metalnessmap_fragment>','float metalnessFactor=md<.3?.45:0.;')
     .replace('#include <normal_fragment_begin>',`vec3 fn_=normalize(cross(dFdx(vAw),dFdy(vAw)));fn_*=dot(fn_,cameraPosition-vAw)>0.?1.:-1.;vec3 normal=md>.93?normalize((viewMatrix*vec4(fn_,0.)).xyz):normalize(vNormal);if(dot(normal,vViewPosition)<0.)normal=-normal;vec3 nonPerturbedNormal=normal;`)
     .replace('#include <emissivemap_fragment>',`{vec3 e;float t=uTime;
      if(md<.3){float u=pk.r*pk.b*4.*30.,fw=fwidth(u),d=mix(smoothstep(.36,.16,abs(fract(u)-.5))*2.1+.06,1.,smoothstep(.25,.8,fw));vec2 g=au;e=max(flies(g,t),0.)*d*pk.a*(abs(g.x)>.06?.10+1.25*smoothstep(.03,.62,length(g)):.75);}
      else if(md<.37){float d=pk.r,k=exp(-d*2.6)*1.35+.13;e=mane(au,t)*k*(.8+.35*texture2D(uG,vAw.zy*.35).g)*.42;}
      else if(md<.46){float u=pk.r*pk.b*8.*30.,dd=mix(smoothstep(.4,.15,abs(fract(u)-.5))*1.9+.15,1.,smoothstep(.25,.8,fwidth(u)));e=mix(mane(au,t),vec3(1.),.2)*dd*1.7;}
      else if(md<.65){float w=pow(.5+.5*sin(pk.r*9.-t*3.1+vAu.x*17.),6.),u=pk.r*2.4*30.,d=mix(smoothstep(.4,.15,abs(fract(u)-.5))*1.6+.2,1.,smoothstep(.25,.8,fwidth(u)));e=(vec3(.02,.80,.16)*.55+hq(au.x*4.+t*.06)*w*1.8)*d;}
      else if(md<.82)e=pk.b>.3?mix(vec3(1.,.95,.85),hq(t*.03+.05),.25)*1.3:vec3(.55,.25,1.)*(2.+3.*step(.5,fract(sin(floor(t*17.)+vAw.y*91.)*43.7)));
      else if(md<.93){float ri=smoothstep(.30,.5,abs(vAu.y-.5)),ve=smoothstep(.16,.03,abs(fract(pk.r*5.+abs(vAu.y-.5)*1.4)-.5))+smoothstep(.06,.01,abs(vAu.y-.5));e=q*(.25+ri*1.5+ve*.6);}
      else{float bl=.65+.35*sin(t*.9+vAw.x*2.);vec3 h=mix(q,hq(dot(q,vec3(.4,.9,.2))+t*.05),.35);e=h*(.22+1.5*exp(-pk.r*4.)+.45*pow(pk.r,4.))*bl*(.55+.6*abs(dot(normal,normalize(vViewPosition))));}
      e=clamp(e,vec3(0.),vec3(6.));totalEmissiveRadiance+=e*uNight*(1.+uBt*.2)+(md<.3?e*.05*(1.-uNight):md<.46?e*.10*(1.-uNight):vec3(0.));diffuseColor.rgb*=mix(1.,.5,uNight);
      #if NUM_DIR_LIGHTS>0
      if(md>.3&&md<.37)totalEmissiveRadiance+=q*directionalLights[0].color*max(0.,-dot(normal,directionalLights[0].direction))*.06*(1.-uNight);
      if(md>.83)totalEmissiveRadiance+=q*directionalLights[0].color*max(0.,-dot(normal,directionalLights[0].direction))*.16*(1.-uNight);
      #endif
      }`)}
   // film, second pass: what it mirrors, and at night the light from inside. The first pass (film_) has already coloured everything seen through it
   if(kind=='dic')f=f.replace(HOLE,HOLE+'\\n'+HUE+FILM).replace('#include <color_fragment>',`vec4 pk=clamp(vPk,0.,1.);vec2 fu=vAu*10.;float g0=texture2D(uG,fu*.16).g;vec2 gd=vec2(texture2D(uG,fu*.16+vec2(.012,0.)).g,texture2D(uG,fu*.16+vec2(0.,.012)).g)-g0;`)
     .replace('#include <roughnessmap_fragment>','float roughnessFactor=.13;').replace('#include <metalnessmap_fragment>','float metalnessFactor=.86;')
     .replace('#include <normal_fragment_begin>',`vec3 normal=normalize(vNormal);if(dot(normal,vViewPosition)<0.)normal=-normal;vec3 nonPerturbedNormal=normal;{vec3 tx=normalize(dFdx(-vViewPosition)),ty=normalize(cross(normal,tx));normal=normalize(normal+(tx*gd.x+ty*gd.y)*.55);}
      float ca=clamp(dot(normal,normalize(vViewPosition)),0.,1.),ct=sqrt(1.-(1.-ca*ca)/2.2),pl=(1035.+120.*pk.r+70.*g0)*ct;vec3 fR=film(pl);diffuseColor.rgb=fR*.80+.02;float bk=0.;
      #if NUM_DIR_LIGHTS>0
      {vec3 sd=directionalLights[0].direction;bk=smoothstep(-.05,.45,-dot(normal,sd))*smoothstep(.55,.2,inverseTransformDirection(sd,viewMatrix).y)*(1.-uNight);diffuseColor.rgb*=1.-.75*bk;}
      #endif`)
     .replace('#include <emissivemap_fragment>',`{vec3 T=1.-fR*.92;float up=pk.g,gl=.10+.95*exp(-pow((up-.66)*3.4,2.))+.22*exp(-up*5.);vec3 l=mix(vec3(1.,.90,.80),hq(up*.5-uTime*.045+.2),.25);T=T*T*T;totalEmissiveRadiance+=T*l*gl*(.25+1.1*g0*g0)*uNight*.42;diffuseColor.rgb*=mix(1.,.12,uNight);
      #if NUM_DIR_LIGHTS>0
      totalEmissiveRadiance+=T*directionalLights[0].color*(max(0.,-dot(normal,directionalLights[0].direction))*.02+bk*.05*g0)*(1.-uNight);
      #endif
      }`).replace('#include <fog_fragment>','gl_FragColor.rgb=max(gl_FragColor.rgb,vec3(0.))*(1.-fogAmt(vFogDir));');
   if(kind=='leaf'){s.vertexShader""")
r("if(!/leaf|glow/.test(kind))dusty(s)","if(!/leaf|glow|led|dic/.test(kind))dusty(s)")
r("ex.key='art'+kind;return haze(m,ex)}","""ex.key='art'+kind;if(kind=='dic'){m.transparent=true;m.depthWrite=false;m.blending=THREE.CustomBlending;m.blendSrc=m.blendDst=THREE.OneFactor}return haze(m,ex)}
 // film, first pass: everything behind it takes on the colour the film lets through
 film_(){if(this.fm)return this.fm;const m=new THREE.MeshBasicMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.ZeroFactor,blendDst:THREE.SrcColorFactor}),u={uG:{value:this.tG}};
  const ex=s=>{Object.assign(s.uniforms,u);s.vertexShader=s.vertexShader.replace(HOLE,HOLE+'\\nattribute vec4 _pack;varying vec4 vPk;varying vec3 vAw,vAn;varying vec2 vAu;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvPk=_pack;vAu=uv;vAw=(modelMatrix*vec4(position,1.)).xyz;vAn=normalize(mat3(modelMatrix)*normal);');
   s.fragmentShader=s.fragmentShader.replace(HOLE,HOLE+'\\nvarying vec4 vPk;varying vec3 vAw,vAn;varying vec2 vAu;uniform sampler2D uG;'+HUE+FILM).replace('#include <opaque_fragment>','float ca=abs(dot(normalize(vAn),normalize(cameraPosition-vAw))),ct=sqrt(1.-(1.-ca*ca)/2.2);vec3 T=1.-film((1035.+120.*clamp(vPk.r,0.,1.)+70.*texture2D(uG,vAu*1.6).g)*ct)*.95;T=pow(T,vec3(1.5))*.92;gl_FragColor=vec4(T,1.);').replace('#include <tonemapping_fragment>','').replace('#include <colorspace_fragment>','').replace('#include <fog_fragment>','gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(1.),fogAmt(vFogDir));')};ex.key='artfilm';return this.fm=haze(m,ex)}""")
# moving parts: the wings turn on the body, the bench hangs from its beam
r("  to.visible=false;P.G.updateMatrixWorld(true);await prebuild","""  for(const o of L)if(/dic/.test(o.name)){const c=o.clone();c.material=this.film_();c.name='fx';c.castShadow=c.receiveShadow=false;c.renderOrder=2;o.renderOrder=3;to.add(c)}
  if(P.id=='mariposa'){const B=new THREE.Group(),g=[1,-1].map(i=>{const w=new THREE.Group();w.position.x=.17*i;w.scale.x=i;B.add(w);return w}),S=new THREE.Group();B.position.set(0,4.95,1.25);B.rotation.x=-.227;S.position.set(0,3.48,-.05);
   for(const o of L)if(/_1$/.test(o.name)){g[0].add(o);g[1].add(o.clone())}else if(/_3$/.test(o.name))S.add(o);to.add(B,S);to.mv=[...g,S];g.forEach((w,i)=>w.rotation.z=i?-.4:.4)}
  to.visible=false;P.G.updateMatrixWorld(true);await prebuild""")
r("for(const o of P.near.children.slice()){o.geometry.dispose();o.removeFromParent()}}","P.near.mv=null;P.near.traverse(o=>o.isMesh&&o.geometry.dispose());P.near.clear()}")
r("e:[1.25,.62,.72]","w:[1,.8,.7],e:[1.25,.62,.72]")
r("   if(P.id=='looners-balloon'){","""   if(P.id=='mariposa'){// calm from afar; come close and the swing gets going
    const k=.35+.65*Math.min(1,Math.max(0,(34-Math.hypot(foc.x-P.x,foc.z-P.z))/16));P.sw=(P.sw===undefined?k:P.sw)+(k-(P.sw===undefined?k:P.sw))*Math.min(1,dt*.5);const M=(n?P.near:P.far).mv,s=SWG(t)*P.sw;
    if(M&&d<260){M[0].rotation.z=.36+.40*s+.05*P.sw*Math.sin(t*3.7);M[1].rotation.z=-(.36+.40*s+.05*P.sw*Math.sin(t*3.7+.5));M[2].rotation.x=.40*Math.sin(t*1.85-.35)*(.8+.2*Math.sin(t*.13))*P.sw}
    if(nt>.01)for(let i=0;i<3;i++){const c=flyC(t,i%2);P.U.uAC.value[i].setRGB(...c).multiplyScalar(i<2?1.7:.6);if(i<2)P.pl[i][0][4].setRGB(...c).multiplyScalar(.9)}}
   if(P.id=='dream-slide'&&nt>.01){const q=(x,y)=>HQ(x*.95+y*.32-t*.045).map(v=>.14+.86*v);[[.86,.7],[.75,.2],[.35,.5]].forEach(([x,y],i)=>{const c=q(x,y);P.U.uAC.value[i].setRGB(...c).multiplyScalar(i<2?.8:.3);P.pl[i][0][4].setRGB(...c).multiplyScalar(.75)})}
   if(P.id=='looners-balloon'){""")
open(sys.argv[2],'w').write(s)
