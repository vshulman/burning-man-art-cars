// The art on the open playa: eight real Burning Man pieces, modelled from photographs (source/art/). Each one is two meshes at most, near and far,
// and loads after the first car. No real lamps: their own light is worked out in the shader, and world.lights carries it to the ground.
import * as THREE from 'three';
import {haze,shared} from './sky.js';
import {next,prebuild,bite} from './load.js';
const C=(...a)=>new THREE.Color(...a),V=(...a)=>new THREE.Vector3(...a);
// n: name, y: year, by: who made it, d: the line shown when driving past
// x, z: where it stands, r: how it is turned (0 faces the lineup), rad: how far out it reaches, h: height
// hit: circles cars bump into, x, z, radius, before turning. lamps: its own lights at night, x, y, z, reach, colour (at most 3)
export const PIECES=[
 {id:'tree-of-tenere',n:'Tree of Ténéré',y:2017,by:'Zachary Smith, Alexander Green, Mark Slee and Patrick Deegan, with Studio Drift',d:"Named for a lone Saharan tree that guided desert caravans. After dark, every leaf lights up.",x:-82,z:44,r:.35,rad:7,h:10.6,hit:[[-2.2,-2.2,2.4],[2.2,-2.2,2.4],[-2.2,2.2,2.4],[2.2,2.2,2.4]],lamps:[[0,6.4,0,13,C(.7,.5,.65)],[0,4,3,9,C(.7,.5,.65)]],pool:[[0,5,0,40,90]]},
 {id:'space-whale',n:'The Space Whale',y:2016,by:'The Pier Group with Matthew Schultz, Android Jones and Andy Tibbetts',d:"A life-size humpback and her calf, in steel and stained glass, diving through the desert sky.",x:84,z:46,r:.25,rad:8,h:14,hit:[[-.9,-2.5,.8],[-1,2.3,.9],[.4,.4,.9],[2.2,.8,1.2],[4,.8,.9]],lamps:[[-.5,3.4,.4,10,C(.35,.55,1.6)],[2,1.2,2,6,C(.8,.25,1.4)]],pool:[[0,4,1,32,90]]},
 {id:'big-rig-jig',n:'Big Rig Jig',y:2007,by:'Mike Ross',d:"Two scrapped tanker trucks, curled into the sky. Visitors climbed through the tanks to a lookout 42 feet up.",x:-104,z:-104,r:.7,rad:5.5,h:13,hit:[[0,0,2.1]],lamps:[[-3.4,.4,4,17,C(1.7,1.15,.62)],[4.6,.4,3.6,17,C(1.5,1.05,.6)],[0,.5,-4.4,16,C(.5,.75,1.5)]],pool:[[-2,1.4,3.6,18,34],[3.5,1.4,3,18,30],[0,1.4,-4,18,26]]},
 {id:'believe',n:'BELIEVE',y:2013,by:'Laura Kimpton and Jeff Schomberg',d:"Twelve-foot steel letters cut full of birds, a remembrance of Kimpton’s father.",x:92,z:-100,r:-.45,rad:11.5,h:3.8,hit:[[-9.2,0,1.3],[-5.7,0,1.2],[-2.5,0,1.1],[.1,0,.8],[2.7,0,1.2],[6,0,1.3],[9.3,0,1.2]],lamps:[[-7,.2,3.6,8,C(1.7,.85,.25)],[1,.2,3.6,8,C(1.7,.75,.22)],[8,.2,3.6,8,C(1.7,.6,.3)]],pool:[[-7.5,1.6,0,20,46,'v'],[-.5,1.6,0,20,46,'v'],[7.5,1.6,0,20,46,'v'],[-4,1.2,4.5,14,16],[5,1.2,4.5,14,16]]},
 {id:'raygun-gothic-rocketship',n:'Raygun Gothic Rocketship',y:2009,by:'Sean Orlando, Nathaniel Taylor, David Shulman and crew',d:"A 40-foot rocket from yesterday’s idea of tomorrow, with three decks to explore.",x:-176,z:70,r:.75,rad:9,h:12.4,hit:[[0,0,2.1],[-1.9,2,.7],[1.7,2.1,.9],[5.2,0,1.4],[7.5,0,1.5]],lamps:[[-2.6,.3,2.6,13,C(1.75,1.15,.5)],[1.6,.3,-2.2,12,C(1.6,.95,.4)],[6.6,1.5,0,8,C(.18,.25,1.7)]],pool:[[-1.8,1.4,2.2,18,42],[1.6,1.4,-2.2,18,30],[6.6,1.4,0,16,40,'b']]},
 {id:'church-trap',n:'Church Trap',y:2013,by:'Rebekah Waites',d:"A whole church set like a box trap: one pole, one rope, and a working organ inside.",x:178,z:74,r:-.6,rad:7,h:11,hit:[[3.3,-1.7,1.6],[3.3,1.7,1.6],[1,-1.5,1.5],[1,1.5,1.5],[-1.5,-1.3,1.3],[-1.5,1.3,1.3],[-3.4,-1.3,1.1],[-3.4,1.3,1.1],[-5.8,0,.4]],lamps:[[-1,2.8,0,8,C(3.4,1.8,.65)],[2.4,2.6,0,7,C(3.2,1.5,.55)],[-7,.3,4.6,11,C(.75,.55,.40)]],pool:[[-1.5,2,0,20,60],[2,1.8,0,14,26]]},
 {id:'serpent-mother',n:'Serpent Mother',y:2006,by:'Flaming Lotus Girls',d:"A steel serpent skeleton, 168 feet long, coiled around her egg. Visitors pushed buttons to light her spine.",x:136,z:-226,r:-.3,rad:14,h:8,hit:[[7.3,.5,5],[-.2,5,1.2],[11.4,-1.6,1.1],[-5,4.6,.5],[-4.3,2.2,.5],[-7.8,3.4,.5],[-6.6,1.2,.5],[-10.2,.2,.5],[-7.8,-1.2,.5],[-6,-4,1.2],[3,-3.8,1.4]],lamps:[[6.7,3.4,.4,9,C(1.9,.75,.2)],[3.6,4.2,5.6,8,C(1.8,.75,.22)],[-6.4,4.2,-.6,11,C(1.8,.72,.2)]],pool:[[6.7,2.4,.4,30,110,'f'],[-6,3,0,32,90,'f'],[2,3.5,4.6,22,50,'f']]},
 {id:'the-orb',n:'The Orb',y:2018,by:'Bjarke Ingels and Jakob Lange',d:"An inflatable mirror 84 feet across. It is the Earth at 1/500,000 scale.",x:-128,z:-272,r:.3,rad:13,h:29.3,hit:[[-5.4,0,3]],lamps:[[-3,.4,3,9,C(1,.8,.6)]],pool:[]}];
const ORB_Y=16.7,ORB_R=12.5,HOLE='#include <common>';
// ---- materials. Paint is kept as a square root so that dark colours survive 8 bits
const lampU=()=>({uAL:{value:Array.from({length:3},()=>new THREE.Vector4(0,-99,0,1))},uAC:{value:Array.from({length:3},()=>C(0,0,0))}});
const VS=s=>{s.vertexShader=s.vertexShader.replace(HOLE,HOLE+'\nattribute vec4 _pack;varying vec4 vPk;varying vec3 vAw,vAn;varying vec2 vAu;').replace('#include <begin_vertex>','#include <begin_vertex>\nvPk=_pack;vAu=uv;vAw=(modelMatrix*vec4(position,1.)).xyz;vAn=normalize(mat3(modelMatrix)*objectNormal);')};
// the piece's own lamps: soft pools of light with a highlight
const LAMP=`{vec3 wn=inverseTransformDirection(normal,viewMatrix),wv=normalize(cameraPosition-vAw);for(int i=0;i<3;i++){vec3 L=uAL[i].xyz-vAw;float d2=dot(L,L),r=uAL[i].w,w=clamp(1.-d2*d2/(r*r*r*r),0.,1.);if(w<=0.)continue;vec3 l=L*inversesqrt(d2+1e-4);float nl=max(0.,dot(wn,l)*.85+.15);vec3 c=uAC[i]*uNight*w*w*(14./(d2+3.));
  reflectedLight.directDiffuse+=c*nl*material.diffuseColor;vec3 h=normalize(l+wv);float a=mix(90.,5.,material.roughness);reflectedLight.directSpecular+=c*material.specularColor*pow(max(0.,dot(wn,h)),a)*(a*.05+.25)*step(0.,dot(wn,l));reflectedLight.directSpecular+=c*material.specularColor*.10*(1.-material.roughness);}}`;
const HEAD='varying vec4 vPk;varying vec3 vAw,vAn;varying vec2 vAu;uniform float uNight,uTime,uBt;uniform vec4 uAL[3];uniform vec3 uAC[3];\n';
export class Art{
 // o: {R,scene,world,low,model,parse,views,fl,orbReflect}
 constructor(o){Object.assign(this,o);this.list=[];this.beat={value:0};this.clk=0;this.near=null;this.group=new THREE.Group();this.scene.add(this.group);this.NEAR=this.low?45:80}
 pics(){const load=async u=>{const i=new Image();i.src=u;await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(i,0,0);return g.getImageData(0,0,c.width,c.height)};
  return Promise.all([load('tex/art_d.webp'),load('tex/art_g.webp')]).then(([d,g])=>{const mk=(t,a)=>{t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.generateMipmaps=true;t.anisotropy=a;t.needsUpdate=true;return t};
   this.tD=mk(new THREE.DataArrayTexture(new Uint8Array(d.data.buffer),512,512,4),this.low?2:4);this.tG=mk(new THREE.DataTexture(new Uint8Array(g.data.buffer),512,512),this.low?2:4);
   // one bird, cut out of the steel of BELIEVE, repeated by the texture
   const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,128,128);x.fillStyle='#000';x.beginPath();x.moveTo(118,64);x.quadraticCurveTo(104,52,86,56);x.quadraticCurveTo(74,40,50,16);x.quadraticCurveTo(56,40,56,57);x.lineTo(34,59);x.lineTo(12,46);x.lineTo(22,64);x.lineTo(12,82);x.lineTo(34,69);x.lineTo(56,71);x.quadraticCurveTo(56,88,50,112);x.quadraticCurveTo(74,88,86,72);x.quadraticCurveTo(104,76,118,64);x.fill();this.tB=mk(new THREE.CanvasTexture(c),8)})}
 mat(kind,U,far){const u={uNight:shared.uNight,uTime:shared.uTime,uBt:this.beat,uD:{value:this.tD},uG:{value:this.tG},uB:{value:this.tB},...U};
  const m=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.5,metalness:0,side:/leaf|birds/.test(kind)?THREE.DoubleSide:THREE.FrontSide});
  const ex=s=>{Object.assign(s.uniforms,u);VS(s);let f=s.fragmentShader.replace(HOLE,HOLE+'\nprecision highp sampler2DArray;uniform sampler2DArray uD;uniform sampler2D uG,uB;'+HEAD);
   if(kind=='solid'){f=f.replace('#include <color_fragment>',`vec4 dt=texture(uD,vec3(vAu*.9,floor(vPk.b*3.+.5)));float em=vPk.a,dn=length(vAw-cameraPosition);
     {vec3 q=vColor.rgb*vColor.rgb;float up=smoothstep(.35,.95,vAn.y),g=texture2D(uG,vAw.xz*.11).g;diffuseColor.rgb=q*(.45+1.1*dt.r);if(em<.01)diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.40,.32,.23)*(.4+.6*max(q.r,max(q.g,q.b))),up*(.22+.35*g));}`)
    .replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(vPk.r+(dt.r-.5)*.35*(1.-vPk.r)+.18*smoothstep(.4,1.,vAn.y)*vPk.g,.04,1.);').replace('#include <metalnessmap_fragment>','float metalnessFactor=vPk.g;')
    .replace('#include <normal_fragment_maps>',`{vec3 dpx=dFdx(-vViewPosition),dpy=dFdy(-vViewPosition);vec2 du=dFdx(vAu),dv=dFdy(vAu);vec3 a=cross(dpy,normal),b=cross(normal,dpx);vec3 T=a*du.x+b*dv.x,B=a*du.y+b*dv.y;float k=max(dot(T,T),dot(B,B));if(k>0.){k=inversesqrt(k);vec2 nn=(dt.gb-.5)*1.1*(1.-smoothstep(15.,60.,dn));normal=normalize(normal+(T*nn.x+B*nn.y)*k);}}`)
    .replace('#include <emissivemap_fragment>',`if(em>.01){vec3 c=vColor.rgb*vColor.rgb;float k=1.;if(em>.95){float i=floor(vAw.y*3.)+floor(vAw.x*2.);vec3 h=clamp(abs(fract(i*.37+floor(uTime*.4+i*.21)*.618+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);c=mix(vec3(1.,.62,.22),h,.55);k=1.5+.5*sin(uTime*(2.+fract(i*.71)*5.)+i);}else if(em>.8){c=vec3(1.,.03,.01);k=3.*step(.5,fract(uTime*.6));}else if(em>.6){c=vec3(1.,.36,.05);k=1.6;}else if(em>.4){c=vec3(1.,.62,.05);k=1.8;}else k=1.1;totalEmissiveRadiance+=c*k*(uNight*2.2+.04);diffuseColor.rgb*=mix(1.,.3,uNight);}`)}
   if(kind=='stain')f=f.replace('#include <color_fragment>',`vec4 gt=texture2D(uG,vAu);vec3 gA=vColor.rgb*vColor.rgb,gB=vPk.rgb*vPk.rgb;vec3 gc=mix(gA,gB,smoothstep(.45,.55,gt.r))*(.55+.9*gt.g);float ld=gt.b;diffuseColor.rgb=mix(vec3(.035),gc*.72,ld);`)
     .replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(.6,.14+.12*gt.g,ld);')
     .replace('#include <emissivemap_fragment>',`{float w=.55+.45*sin(vAw.y*.55-uTime*.7+sin(vAw.x*.6+uTime*.31)*1.3),v=.5+.5*sin(vAw.y*.33+vAw.x*.4+uTime*.23);vec3 wash=mix(vec3(.10,.28,1.),vec3(.55,.10,1.),v);float l=dot(gc,vec3(.3,.5,.2));totalEmissiveRadiance+=(gc*vec3(1.1,1.,1.5)+wash*(l*.9+.02))*ld*uNight*(.35+1.35*w*w)*(.7+.6*gt.g)*1.6*(1.+uBt*.25);diffuseColor.rgb*=mix(1.,.35,uNight);
      #if NUM_DIR_LIGHTS>0
      vec3 sd=directionalLights[0].direction;totalEmissiveRadiance+=gc*ld*directionalLights[0].color*max(0.,-dot(normalize(vNormal),sd))*.05*(1.-uNight);
      #endif
      }`);
   // the birds are drawn, not cut: through each one you see the inside, dark by day and lit at night
   if(kind=='birds')f=f.replace('#include <color_fragment>',`float hb=smoothstep(.25,.75,texture2D(uB,vAu,-.8).r);vec4 dt=texture(uD,vec3(vAu*.034,3.));diffuseColor.rgb=mix(vec3(.022,.017,.013),vec3(.60,.38,.19)*mix(.45,1.,vPk.r)*(.55+.9*dt.r),hb);`)
     .replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(1.,.55+.25*dt.r,hb);').replace('#include <metalnessmap_fragment>','float metalnessFactor=.45*hb;')
     .replace('#include <normal_fragment_begin>','vec3 fn_=normalize(cross(dFdx(vAw),dFdy(vAw)));fn_*=dot(fn_,cameraPosition-vAw)>0.?1.:-1.;vec3 normal=normalize((viewMatrix*vec4(fn_,0.)).xyz);vec3 nonPerturbedNormal=normal;')
     .replace('#include <emissivemap_fragment>',`{float k=sin(vAw.x*.16+vAw.z*.13+uTime*.17)*.5+.5;vec3 c=mix(vec3(.13,.13,1.),vec3(.62,.16,1.),k);totalEmissiveRadiance+=c*(1.-hb)*(.8+2.6*exp(-vAw.y*.5))*uNight*1.5;}`);
   if(kind=='leaf'){s.vertexShader=s.vertexShader.replace(HOLE,HOLE+`\nuniform float uTime,uBt;varying vec3 vLe;vec3 hq(float h){return clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);}
      vec3 look(float a,vec3 p,float id,float t){float r=length(p.xz),an=atan(p.z,p.x);
       if(a<.5){float n=sin(p.x*.9+t*.5)+sin(p.z*1.1-t*.4+p.y*.7)+sin(p.y*1.3+t*.6);return hq(n*.17+id*.12+t*.03)*(.35+.9*step(.25,fract(id*7.+floor(t*.5+id*9.)*.37)));}
       if(a<1.5){float w=pow(.5+.5*sin(length(p-vec3(0.,3.,0.))*1.5-t*1.9),3.);return mix(vec3(.55,.09,.01),vec3(1.4,.62,.10),w)*(.55+.6*fract(id*13.+t*.8));}
       if(a<2.5){float w=.5+.5*sin(p.y*1.1+sin(an*2.+t*.4)*1.4-t*.8);return mix(vec3(.02,.32,.62),vec3(.35,.95,.30),w)*(.35+.8*w);}
       float w=smoothstep(.55,1.,sin(p.y*.9-t*1.2)),s=smoothstep(.75,1.,sin(an-t*.5));return vec3(.16,.09,.24)+vec3(1.2,.55,.75)*w+vec3(.25,1.1,.75)*s;}`)
      .replace('#include <begin_vertex>',`#include <begin_vertex>\n{float id=_pack.r,t=uTime,k=t/16.,m=smoothstep(.82,1.,fract(k)),a=mod(floor(k),4.);vec3 p=(modelMatrix*vec4(position,1.)).xyz-(modelMatrix*vec4(0.,0.,0.,1.)).xyz;vLe=mix(look(a,p,id,t),look(mod(a+1.,4.),p,id,t),m);transformed+=vec3(sin(t*1.7+p.y+id*6.),0.,cos(t*1.4+p.x+id*5.))*.012;}`);
     f=f.replace(HOLE,HOLE+'\nvarying vec3 vLe;').replace('#include <color_fragment>','diffuseColor.rgb=vColor.rgb*vColor.rgb*vec3(.62,.60,.62)*(gl_FrontFacing?1.:1.25);').replace('#include <roughnessmap_fragment>','float roughnessFactor=.62;')
      .replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')
      // seven little lamps along each leaf show from close by, further away they melt into one glow
      .replace('#include <emissivemap_fragment>',`{float fw=fwidth(vAu.x)*7.,d=exp(-pow((fract(vAu.x*7.)-.5)*3.4,2.))*exp(-pow((vAu.y-.5)*9.,2.))*2.2,rb=exp(-pow((vAu.y-.5)*4.2,2.)),g=mix(.16+.75*rb+d,.62,clamp(fw*2.-.1,0.,1.));totalEmissiveRadiance+=mix(vec3(dot(max(vLe,0.),vec3(.3,.55,.15))),max(vLe,0.),.82)*g*uNight*1.15*(.55+.45*vPk.g)*(1.+uBt*.35);diffuseColor.rgb*=mix(1.,.6,uNight);
       #if NUM_DIR_LIGHTS>0
       totalEmissiveRadiance+=diffuseColor.rgb*vec3(.8,.9,.4)*directionalLights[0].color*max(0.,-dot(normal,directionalLights[0].direction))*.10*(1.-uNight);
       #endif
       }`)}
   s.fragmentShader=f.replace('#include <lights_fragment_end>','#include <lights_fragment_end>\n'+LAMP)};ex.key='art'+kind;return haze(m,ex)}
 // the mirror ball: a live picture of the playa seen from its middle, bent so that the ground below lies where it should
 orb(P){this.cube=new THREE.WebGLCubeRenderTarget(this.low?256:512,{type:THREE.HalfFloatType,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});this.cc=new THREE.CubeCamera(1,16000,this.cube);this.cc.position.set(P.x,ORB_Y,P.z);this.cc.updateMatrixWorld(true);this.face=6;this.wait=0;this.redo=3;this.hr0=0;
  const m=new THREE.MeshBasicMaterial(),u={uQ:{value:this.cube.texture},uO:{value:V(P.x,ORB_Y,P.z)},uG:{value:this.tG},uD:{value:this.tD},uNight:shared.uNight};
  const ex=s=>{Object.assign(s.uniforms,u);s.vertexShader=s.vertexShader.replace(HOLE,HOLE+'\nvarying vec3 vAw;').replace('#include <begin_vertex>','#include <begin_vertex>\nvAw=(modelMatrix*vec4(position,1.)).xyz;');
   s.fragmentShader=s.fragmentShader.replace(HOLE,HOLE+'\nprecision highp sampler2DArray;varying vec3 vAw;uniform samplerCube uQ;uniform sampler2D uG;uniform sampler2DArray uD;uniform vec3 uO;').replace('#include <opaque_fragment>',`
    vec3 n=normalize(vAw-uO),v=normalize(vAw-cameraPosition);float an=atan(n.z,n.x),sm_=abs(fract(an*2.5465)-.5)*2.;
    // cloth is never perfectly round: a slow ripple, and a crease at every seam
    n=normalize(n+.006*vec3(sin(vAw.y*1.1+an*3.),sin(an*9.+vAw.y*.5),sin(vAw.y*.9-an*4.))+.02*vec3(-n.z,0.,n.x)*(smoothstep(.94,1.,sm_)*sign(fract(an*2.5465)-.5)));
    vec3 r=reflect(v,n),d=r;if(r.y<-.0005){vec3 h=vAw+r*min(1e4,-vAw.y/r.y);d=h-uO;}
    vec3 c=textureLod(uQ,d,0.).rgb;float fr=.80+.18*pow(1.-max(0.,-dot(n,v)),3.);
    float st=texture(uD,vec3(an*1.9,n.y*.35,3.)).r,sp=texture(uD,vec3(vAw.xy*.05,0.)).r,du=smoothstep(.25,-.75,n.y)*(.10+.30*smoothstep(.48,.72,st))+.05*sp;
    vec3 amb=textureLod(uQ,n,7.).rgb;c=mix(c*fr*vec3(.97,.98,1.),amb*vec3(.55,.46,.36),du);c*=1.-.35*smoothstep(.975,1.,sm_);outgoingLight=min(c,vec3(60.));\n#include <opaque_fragment>`)};ex.key='artorb';return haze(m,ex)}
 // flames on the snake's spine: cards that turn to the camera and play the simulated propane jet. All of them are one draw
 async fire(P,g){const F=await fetch('models/art/serpent_fire.json').then(r=>r.json());const q=new THREE.PlaneGeometry(1,1).translate(0,.5,0),n=F.length,G=new THREE.InstancedBufferGeometry();G.index=q.index;G.setAttribute('position',q.attributes.position);G.setAttribute('uv',q.attributes.uv);const a=new Float32Array(n*4),b=new Float32Array(n*2);
  F.forEach((f,i)=>{a.set([f[0],f[2],-f[1],f[3]],i*4);b.set([i/n,(i*.6180339)%1],i*2)});G.setAttribute('ia',new THREE.InstancedBufferAttribute(a,4));G.setAttribute('ib',new THREE.InstancedBufferAttribute(b,2));G.instanceCount=n;
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,toneMapped:false,uniforms:{uS:{value:null},uTime:shared.uTime,uNight:shared.uNight,uK:{value:1}},
   vertexShader:`attribute vec4 ia;attribute vec2 ib;varying vec2 vU;varying vec3 vF;uniform float uTime;
    void main(){vU=uv;float t=uTime,w=fract(t*.16)*1.5-.2,run=smoothstep(.10,.0,abs(ib.x-w)),all=smoothstep(.93,.97,fract(t*.071))*smoothstep(1.,.985,fract(t*.071)),puff=smoothstep(.75,1.,sin(t*(.5+ib.y*.7)+ib.y*40.));
     float k=max(.34+.10*sin(t*3.+ib.y*20.),max(run,max(all,puff*.7))),s=ia.w*(.55+1.25*k);vF=vec3(40.+mod(t*30.+ib.y*40.,40.),k,ib.y);vec3 b=(modelMatrix*vec4(ia.xyz,1.)).xyz;vec3 d=cameraPosition-b;d.y=0.;d=normalize(d);vec3 r=vec3(d.z,0.,-d.x);
     vec3 p=b+r*position.x*2.17*s+vec3(.06*sin(t*1.3),1.,.0)*position.y*5.183*s*.62-vec3(0.,.12*s,0.);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
   fragmentShader:`varying vec2 vU;varying vec3 vF;uniform sampler2D uS;uniform float uNight,uK;
    float at(float f){return texture(uS,vec2((mod(f,10.)+vU.x)/10.,(floor(f/10.)+vU.y)/8.)).r;}
    void main(){if(vU.x<.01||vU.x>.99||vU.y>.99)discard;float f0=floor(vF.x),k=vF.x-f0,f1=f0+1.;if(f1>79.)f1=40.;float h=mix(at(f0),at(f1),k);h*=h;float a=smoothstep(.015,.22,h);if(a<.004)discard;vec3 c=mix(vec3(1.,.13,.012),vec3(1.,.5,.15),smoothstep(.08,.6,h))*(.25+2.6*h);c=mix(c,vec3(.05,.22,1.)*.7,(1.-smoothstep(.02,.07,vU.y))*.7);gl_FragColor=vec4(c*a*uK*(.7+.5*vF.y),1.);}`});
  const o=new THREE.Mesh(G,m);o.frustumCulled=false;o.name='flames';g.add(o);P.fl=o}
 // soft dark patches where the pieces touch the ground, and the round shadow of the Orb where the sun's own shadow picture doesn't reach
 ground_(){const g=new THREE.PlaneGeometry(1,1).rotateX(-Math.PI/2);this.sh=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,blending:THREE.CustomBlending,blendSrc:THREE.ZeroFactor,blendDst:THREE.SrcColorFactor,blendEquation:THREE.AddEquation,uniforms:{uK:{value:0},uF:{value:V()},uSunDir:shared.uSunDir,uBx:{value:new THREE.Vector2()}},vertexShader:'varying vec2 vU;varying vec3 vW;void main(){vU=uv*2.-1.;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
   fragmentShader:`varying vec2 vU;varying vec3 vW;uniform float uK;uniform vec3 uF,uSunDir;uniform vec2 uBx;void main(){float a=1.-smoothstep(.94,1.,length(vU));vec2 s=normalize(uSunDir.xz),q=vW.xz-uF.xz;float ins=step(abs(dot(q,vec2(s.y,-s.x))),uBx.x)*step(abs(dot(q,s))*uSunDir.y,uBx.y);gl_FragColor=vec4(mix(vec3(1.),vec3(.34,.38,.46),a*uK*(1.-ins)),1.);}`}));this.sh.frustumCulled=false;this.sh.renderOrder=1;this.sh.visible=false;this.scene.add(this.sh)}
 async load(from){await this.pics();const L=PIECES.slice().sort((a,b)=>Math.hypot(a.x-from.x,a.z-from.z)-Math.hypot(b.x-from.x,b.z-from.z));for(const P of L){try{await this.one(P)}catch(e){console.error(P.id,e)}await new Promise(r=>setTimeout(r,120))}}
 async one(P){const g=await this.parse(await this.model('models/art/'+P.id+'.json'));const G=new THREE.Group();G.position.set(P.x,0,P.z);G.rotation.y=P.r;const cs=Math.cos(P.r),sn=Math.sin(P.r),wx=(x,z)=>[P.x+x*cs+z*sn,P.z-x*sn+z*cs];const U=lampU();P.U=U;P.lc=P.lamps.map(l=>l[4].clone());
  P.lamps.forEach((l,i)=>{const[x,z]=wx(l[0],l[2]);U.uAL.value[i].set(x,l[1],z,l[3]);U.uAC.value[i].copy(l[4])});
  const near=new THREE.Group(),far=new THREE.Group();G.add(near,far);for(const o of g.scene.children.slice()){const f=o.name.startsWith('far_'),k=o.name.replace('far_','').replace(/_\d+$/,'');o.material=k=='mir'?(this.mm||(this.mm=this.orb(P))):P['m'+k]||(P['m'+k]=this.mat(k,U));o.receiveShadow=k!='mir';o.castShadow=false;(f?far:near).add(o)}
  P.G=G;P.near=near;P.far=far;if(P.id=='serpent-mother')await this.fire(P,G);if(P.id=='the-orb')this.ground_();
  G.updateMatrixWorld(true);for(const v of[near,far]){v.traverse(o=>o.isMesh&&(o.geometry.boundingSphere||o.geometry.computeBoundingSphere()))}
  // shaders first, then the piece appears, far version first
  G.visible=true;near.visible=far.visible=true;await prebuild(this.R,this.scene,this.views()[0],G);await next();
  far.visible=true;near.visible=false;this.group.add(G);P.isNear=false;
  for(const h of P.hit){const[x,z]=wx(h[0],h[1]);this.world.solid.push([x,z,h[2]])}
  P.pl=[];for(const l of P.pool){const[x,z]=wx(l[0],l[2]);const c=l[5]=='v'?C(.55,.18,1.5):l[5]=='b'?C(.15,.22,1.6):l[5]=='f'?C(1.7,.62,.16):P.lc[0].clone();const e=[x,l[1],z,l[3],c,l[4]];P.pl.push([e,c.clone(),l[5]]);this.world.lights.push(e)}
  this.world.places&&this.world.places.push({k:'art',x:P.x,z:P.z,n:P.n,by:P.by,y:P.y,d:P.d,r:P.rad});this.list.push(P)}
 // foc: what the camera looks at, day: how strong the sun is, box: half width and height of the sun's shadow picture
 update(dt,t,cam,foc,beat,box){this.beat.value=beat||0;this.hr=box.t;const nt=shared.uNight.value;let best=null,bd=1e9;
  for(const P of this.list){const dx=cam.position.x-P.x,dz=cam.position.z-P.z,d=Math.hypot(dx,dz),n=P.isNear?d<this.NEAR+P.rad+6:d<this.NEAR+P.rad;if(n!=P.isNear){P.isNear=n;P.near.visible=n;P.far.visible=!n}
   const fd=Math.hypot(foc.x-P.x,foc.z-P.z),cast=fd<60+P.rad+P.h;if(cast!=P.cast||n!=P.cn){P.cast=cast;P.cn=n;P.G.traverse(o=>{if(o.isMesh&&o.name!='flames')o.castShadow=cast})}
   if(fd-P.rad<bd){bd=fd-P.rad;best=P}
   if(P.id=='tree-of-tenere'&&nt>.01){// the lamps under the tree follow what its leaves are showing
    const k=t/16,a=Math.floor(k)%4,m=Math.max(0,(k%1-.82)/.18),pal=[[.75,.6,.8],[1.7,.75,.15],[.2,1.05,.8],[.75,.5,.75]],A=pal[a],B=pal[(a+1)%4],w=.55+.1*Math.sin(t*1.1);P.lc.forEach((c,i)=>{c.setRGB(...A.map((q,j)=>(q+(B[j]-q)*m)*w));P.U.uAC.value[i].copy(c)});for(const e of P.pl)e[0][4].copy(P.lc[0])}
   if(P.fl){const fk=.8+.2*Math.sin(t*9)*Math.sin(t*5.3)+.35*Math.max(0,1-Math.abs(t*.071%1-.955)/.03);P.lc.forEach((c,i)=>P.U.uAC.value[i].copy(c).multiplyScalar(fk));for(const e of P.pl)e[0][4].copy(e[1]).multiplyScalar(fk);const s=this.fl&&this.fl.sheet;if(s&&s.image.width>8)P.fl.material.uniforms.uS.value=s;P.fl.visible=!!(s&&s.image.width>8)&&d<700;P.fl.material.uniforms.uK.value=2.2+1.4*nt}
   if(P.id=='the-orb'){const s=shared.uSunDir.value,sh=this.sh;sh.visible=s.y>.05&&box.sun>.02;if(sh.visible){const l=Math.hypot(s.x,s.z)||1e-3,q=ORB_Y/s.y;sh.position.set(P.x-s.x*q,.03,P.z-s.z*q);sh.rotation.y=Math.atan2(s.x/l,s.z/l);sh.scale.set(2*ORB_R,1,2*ORB_R/s.y);const u=sh.material.uniforms;u.uK.value=Math.min(1,box.sun)*Math.min(1,(s.y-.05)*12);u.uF.value.set(foc.x,0,foc.z);u.uBx.value.set(box.w,box.h)}
    this.mirror(dt,cam,P,d)}}
  this.close=best&&bd<16?best:null}
 // one side of the reflection per frame. Close by it keeps going, further away it is redrawn now and then
 mirror(dt,cam,P,d){if(Math.abs(this.hr-this.hr0)>.4)this.redo=3;this.hr0=this.hr;this.wait-=dt;if(this.stale){this.wait=0;this.stale=false}// after a jump in time all six at once, two frames later, when the sun's shadows are drawn anew
  if(this.redo&&!--this.redo){for(let i=0;i<6;i++)this.side(P,i);this.face=6;return}if(this.face>5&&this.wait<=0){this.face=0;this.wait=d<90?.35:d<260?3:12}if(this.face>5)return;
  this.skip=!this.skip;if(this.skip&&d>40)return;this.side(P,this.face++)}
 side(P,i){const R=this.R,o=R.getRenderTarget(),a=R.shadowMap.autoUpdate,cs=this.cc.coordinateSystem;if(cs!==R.coordinateSystem){this.cc.coordinateSystem=R.coordinateSystem;this.cc.updateCoordinateSystem();this.cc.updateMatrixWorld(true)}R.shadowMap.autoUpdate=false;const q=P.near.visible,f=P.far.visible,m=[];P.G.traverse(x=>{if(x.isMesh&&x.material===this.mm){m.push([x,x.visible]);x.visible=false}});this.cube.texture.generateMipmaps=i==5;R.setRenderTarget(this.cube,i);R.clear();const c=this.cc.children[i];c.layers.mask=3;R.render(this.scene,c);R.setRenderTarget(o);R.shadowMap.autoUpdate=a;for(const[x,v]of m)x.visible=v}
}
