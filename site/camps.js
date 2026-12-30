// Real camps along the Esplanade. Each has a full version for close by and a far version of a few thousand triangles, and nothing here is needed for the first picture.
import * as THREE from 'three';
import {haze,shared} from './sky.js';
import {CITY_R,at} from './world.js';
import {model,again,prebuild,next} from './load.js';
// None are on the playa for now. An entry here needs the fields that the code below reads.
export const CAMPS=[];
const TAU=Math.PI*2,NIGHT=6;
export const place=c=>{const p=at(c.clock,CITY_R+(c.off||0)),r=Math.atan2(-p.x,-p.z);return{p,r,to:(x,y)=>new THREE.Vector3(p.x+x*Math.cos(r)-y*Math.sin(r),0,p.z-x*Math.sin(r)-y*Math.cos(r))}};
// true where an ordinary camp would stand in one of these
const boxes=CAMPS.map(c=>({c,...place(c)}));
export const taken=p=>boxes.some(({c,p:o,r})=>{const dx=p.x-o.x,dz=p.z-o.z,x=dx*Math.cos(r)-dz*Math.sin(r),y=-(dx*Math.sin(r)+dz*Math.cos(r));return Math.abs(x)<c.hw+5&&y>-16&&y<c.dep+4});
// parked bikes, in the form world.js uses for its own
const PAINT=['#8a3b52','#4a6a8a','#c9b38a','#5a7a4a','#a86a3a','#6a5a8a'];
export const bikes=boxes.flatMap(({c,to,r},i)=>c.bikes.map(([x,y,a],j)=>({p:to(x,y),r:r+a,k:new THREE.Color(PAINT[(i*5+j)%PAINT.length])})));
const LAMP={value:1};
// flames: noise that climbs on three crossed sheets
const fire=()=>{const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,uniforms:{uT:shared.uTime,uNight:shared.uNight},
 vertexShader:'varying vec2 vU;varying float vS;void main(){vU=uv;vec3 w=(modelMatrix*vec4(position,1.)).xyz;vS=floor(w.x*.2)+floor(w.z*.2)*7.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`varying vec2 vU;varying float vS;uniform float uT,uNight;float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
 void main(){float y=vU.y,t=uT+vS*3.1;vec2 q=vec2((vU.x-.5)*3.,y*2.6-t*3.2);float a=n(q*1.4+vS)*.62+n(q*3.1+7.)*.38;float x=abs(vU.x-.5+(n(vec2(y*2.-t*2.2,vS))-.5)*.42*y)*2.;
  float w=mix(.34,.62,smoothstep(0.,.25,y))*(1.-y*.75);float d=(1.-x/max(w,.02))*.9+(a-.55)*1.7-y*.25;float k=smoothstep(.0,.55,d)*(1.-smoothstep(.72,1.,y))*smoothstep(0.,.03,y);
  vec3 c=mix(vec3(1.5,.20,.012),vec3(3.2,1.25,.18),smoothstep(.25,.9,d));gl_FragColor=vec4(c*k*(.25+.95*uNight),1.);}`});m.name='camp_fire';return m};
// laser fans, all beams of a camp in one draw. Each beam is a flat strip that turns to the camera
function fan(list){const g=new THREE.InstancedBufferGeometry(),n=list.reduce((a,l)=>a+l[4],0),o=new Float32Array(n*3),s=new Float32Array(n*3),c=new Float32Array(n*3),C=new THREE.Color();g.setAttribute('position',new THREE.Float32BufferAttribute([-.5,0,0,.5,0,0,.5,1,0,-.5,1,0],3));g.setIndex([0,1,2,0,2,3]);let i=0;
 list.forEach((l,j)=>{C.set(l[3]);for(let k=0;k<l[4];k++,i++){o.set([l[0],l[2],l[1]],i*3);s.set([(k/(l[4]-1)-.5)*2,j,l[5]||0],i*3);c.set([C.r,C.g,C.b],i*3)}});for(const[k,a]of[['aO',o],['aS',s],['aC',c]])g.setAttribute(k,new THREE.InstancedBufferAttribute(a,3));g.instanceCount=n;
 const m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,uniforms:{uT:shared.uTime,uNight:shared.uNight},
  vertexShader:`attribute vec3 aO,aS,aC;varying vec2 vU;varying vec3 vC;uniform float uT;void main(){vU=vec2(position.x+.5,position.y);float t=uT*.35+aS.y*2.4,sp=.34+.26*sin(t*.9),e=.10+.16*(.5+.5*sin(t*.53+1.))+.10*sin(t*1.7+aS.x*2.)*aS.x,a=aS.z*(.55+.6*sin(t*.41))+aS.x*sp;
   vec3 d=vec3(sin(a)*cos(e),sin(e),cos(a)*cos(e)),w=(modelMatrix*vec4(aO,1.)).xyz;d=normalize(mat3(modelMatrix)*d);vec3 p=w+d*position.y*320.;vec3 v=cameraPosition-p;vec3 x=normalize(cross(d,v)+vec3(1e-5));p+=x*position.x*(.05+length(v)*.0035);vC=aC*(.65+.35*sin(uT*7.+aS.x*9.));gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
  fragmentShader:'varying vec2 vU;varying vec3 vC;uniform float uNight;void main(){float x=abs(vU.x-.5)*2.;gl_FragColor=vec4(vC*uNight*.42*pow(max(0.,1.-x),2.4)*pow(max(0.,1.-vU.y),1.5),1.);}'}));m.frustumCulled=false;m.name='laser';return m}
function skin(kind,tex){if(kind=='fire')return fire();const m=new THREE.MeshStandardMaterial({vertexColors:true,roughness:kind=='solid'?.5:kind=='pole'?.42:kind=='far'?.8:.92,metalness:kind=='pole'?.55:0,side:kind=='cloth'||kind=='far'?THREE.DoubleSide:THREE.FrontSide});m.name='camp_'+kind;
 const soft=kind=='cloth'||kind=='timber',fur=kind=='fur'||kind=='pile',glow=kind=='bulb'||kind=='neon',rink=kind=='rink';
 if(soft){m.map=tex.cc;m.normalMap=tex.cn;m.normalScale.set(.8,.8)}if(fur){m.map=tex.fc;m.normalMap=tex.fn}
 const ex=s=>{s.uniforms.uNight=shared.uNight;s.uniforms.uLamp=LAMP;s.uniforms.uTime=shared.uTime;
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 color_1;varying vec3 vNt;'+(kind=='pile'?'varying float vK;':'')+(rink?'varying vec2 vRk;':'')).replace('#include <begin_vertex>','#include <begin_vertex>\nvNt=color_1;'+(rink?'vRk=(modelMatrix*vec4(position,1.)).xz;':'')+(kind=='pile'?`vK=(float(gl_InstanceID)+1.)/${LAY}.;transformed+=normalize(normal)*vK*.05/length(modelMatrix[0].xyz);`:''));
  let f=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vNt;uniform float uNight,uLamp,uTime;'+(kind=='pile'?'varying float vK;':'')+(rink?'varying vec2 vRk;':''));
  if(fur)f=f.replace('#include <map_fragment>',`vec4 fT=texture2D(map,vMapUv*1.6);${kind=='pile'?'if(fT.r<.40+.50*vK)discard;':''}diffuseColor.rgb*=fT.r*1.25*${kind=='pile'?'(.62+.62*vK)':'.62'};`);
  f=f.replace('#include <emissivemap_fragment>',glow?`diffuseColor.rgb*=.5;totalEmissiveRadiance+=vColor.rgb*uNight*${kind=='bulb'?'6.':'3.6'};`:`totalEmissiveRadiance+=vNt*vNt*${NIGHT}.*uNight*uLamp${kind=='pile'?'*(.6+.6*vK)*fT.r*1.4':''};`);
  // the disco: coloured spots that wander over the rink
  if(rink)f=f.replace('totalEmissiveRadiance+=vNt',`{vec3 s=vec3(0.);for(int i=0;i<9;i++){float q=float(i);vec2 c=vec2(sin(uTime*(.31+.05*q)+q*2.1),cos(uTime*(.27+.04*q)+q*1.3))*vec2(9.,6.)+uRk;float d=length((vRk-c)*vec2(1.,1.15));vec3 k=i%3==0?vec3(1.,.05,.03):i%3==1?vec3(.03,.9,.12):vec3(.06,.22,1.);s+=k*(1.-smoothstep(.5,2.1,d))*.6;}totalEmissiveRadiance+=s*diffuseColor.rgb*uNight*3.2;}totalEmissiveRadiance+=vNt`).replace('uniform float uNight','uniform vec2 uRk;uniform float uNight'),s.uniforms.uRk={value:RK};
  // cloth lets the sun through, and its inside sees less of the sky
  if(kind=='cloth'||kind=='far')f=f.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
#if NUM_DIR_LIGHTS>0
{float bk=max(0.,-dot(normal,directionalLights[0].direction));reflectedLight.directDiffuse+=directionalLights[0].color*diffuseColor.rgb*bk*${kind=='far'?'.04':'.10'};}
#endif
if(!gl_FrontFacing)reflectedLight.indirectDiffuse*=.45;`);
  s.fragmentShader=f};ex.key='camp-'+kind;return haze(m,ex)}
const LAY=7,RK=new THREE.Vector2();{const b=boxes.find(b=>b.c.id=='roller-disco');if(b){const p=b.to(0,-10);RK.set(p.x,p.z)}}
export class Camps{
 constructor(world,low){this.low=low;this.w=world;this.list=[];
  // what cars bump into, and the light the camps throw on the ground, are there from the start
  for(const b of boxes){const{c,to}=b;for(const[x,y,r]of c.solid){const p=to(x,y);world.solid.push([p.x,p.z,r])}
   for(const[x,y,h,rng,col,k]of c.glow){const p=to(x,y);world.lights.push([p.x,h,p.z,rng,new THREE.Color(col),k])}
   world.places&&world.places.push({k:'camp',x:b.p.x,z:b.p.z,n:c.name})}}
 async load(R,scene,views,parse,wait){if(!boxes.length){this.done=true;return}const L=u=>new Promise((ok,no)=>new THREE.TextureLoader().load(u,ok,undefined,no)),tx=await Promise.all(['tex/cloth_c.webp','tex/cloth_n.webp','tex/fur_c.webp','tex/fur_n.webp'].map(u=>again(n=>L(n?u+'?again='+n:u))));
  tx.forEach((t,i)=>{t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;if(!(i&1))t.colorSpace=THREE.NoColorSpace});const tex={cc:tx[0],cn:tx[1],fc:tx[2],fn:tx[3]},M={};
  for(const b of boxes){if(wait)await wait();const c=b.c,g=await parse(await model(`models/camp-${c.id}.json`));const root=new THREE.Group();root.position.copy(b.p);root.rotation.y=b.r;root.name=c.id;const e={c,root,full:[],pile:null,far:null,near:0,p:b.p};
   const all=[];g.scene.updateMatrixWorld(true);g.scene.traverse(o=>o.isMesh&&all.push(o));
   for(const o of all){const k=o.material.name;o.material=M[k]??=skin(k,tex);o.matrixWorld.decompose(o.position,o.quaternion,o.scale);root.add(o);if(k=='far')e.far=o;else if(k=='fire')e.fire=o;else{o.receiveShadow=true;e.full.push(o);
     if(k=='fur'&&!this.low){const q=new THREE.InstancedBufferGeometry();q.index=o.geometry.index;Object.assign(q.attributes,o.geometry.attributes);q.instanceCount=LAY;const s=new THREE.Mesh(q,M.pile??=skin('pile',tex));s.position.copy(o.position);s.quaternion.copy(o.quaternion);s.scale.copy(o.scale);o.geometry.computeBoundingSphere();q.boundingSphere=o.geometry.boundingSphere;s.receiveShadow=true;root.add(s);e.pile=s}}}
   for(const o of[...e.full,e.pile])if(o)o.visible=false;
   if(c.laser.length)root.add(e.laser=fan(c.laser.map(l=>[l[0],-l[1],...l.slice(2)])));
   // shaders and shapes go to the card out of sight, one at a time
   root.position.y=-80;scene.add(root);for(const v of views())await prebuild(R,scene,v,root);
   for(const o of[...e.full,e.pile,e.far,e.fire,e.laser]){if(!o)continue;const v=o.visible,f=o.frustumCulled;o.visible=true;o.frustumCulled=false;await next();o.visible=v;o.frustumCulled=f}
   root.position.y=0;this.list.push(e)}
  this.done=true}
 // near: metres from the camera at which the full version takes over
 update(cam,foc){const N=this.low?25:60;for(const e of this.list){const d=Math.max(0,Math.hypot(cam.x-e.p.x,cam.z-e.p.z)-e.c.hw*.5);const n=e.near?d<N+6:d<N;e.near=n;for(const o of e.full){o.visible=n;o.castShadow=n&&!this.low&&!/bulb|neon|rink/.test(o.material.name)}if(e.pile)e.pile.visible=d<24;e.far.visible=!n;if(e.laser)e.laser.visible=shared.uNight.value>.02}}
}
