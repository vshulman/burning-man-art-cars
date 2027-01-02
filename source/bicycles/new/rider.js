// The person on your own bike, close up: one of two, picked at random each time you get on. velo.js works out the pose, this file draws it.
// Everyone else on a bike is one of the small people of people.js, and so are you until this is loaded.
import * as THREE from 'three';
import {model} from './load.js';
import {haze} from './sky.js';
const V=THREE.Vector3,ss=(x,a,b)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
const WHO=['w','m'],HAVE={},FILE={w:['models/rider-w.json','models/rider-w-s.json'],m:['models/rider-m.json','models/rider-m-s.json']};
// kinds of surface: 0 skin, 1 denim, 2 cloth, 3 leather, 4 hair, 5 eyes, 6 mirrored lens, 7 brass, 8 plastic
const U={uShow:{value:1},uHd:{value:1},uBk:{value:1}};
const GONE='{float q=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));float s=uShow*HD;if(q>=s)discard;}';
function look(T,head){const m=new THREE.MeshStandardMaterial({map:T[0],normalMap:T[1],roughness:1,metalness:0,side:THREE.DoubleSide,alphaTest:head?.42:0});m.shadowSide=THREE.DoubleSide;m.normalScale.set(1,1);
 const ex=s=>{Object.assign(s.uniforms,U,{uLA:{value:new V(...T.a)},uLB:{value:new V(...T.b)}});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute float kind;varying float vKd;varying vec3 vAt;varying vec2 vPt;').replace('#include <begin_vertex>',`#include <begin_vertex>\nvKd=kind;
 {vec4 i=skinIndex+.5,c=step(2.,i)*step(i,vec4(7.))+step(13.,i)*step(i,vec4(14.)),u=step(7.,i)*step(i,vec4(8.))+step(14.,i)*step(i,vec4(15.));vPt=vec2(dot(c,skinWeight),dot(u,skinWeight));}`).replace('#include <project_vertex>','#include <project_vertex>\nvAt=mvPosition.xyz;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vKd;varying vec3 vAt;varying vec2 vPt;uniform float uShow,uHd,uBk;uniform vec3 uLA,uLB;')
   .replace('#include <map_fragment>',`#ifdef USE_ALPHATEST\n${GONE.replace('HD','uHd')}\n#else\n${GONE.replace('HD','smoothstep(.20,.34,length(vAt))*mix(1.,uHd,vPt.x)*mix(1.,uBk,vPt.y)')}\n#endif
 #include <map_fragment>\nfloat kd=floor(vKd+.5);vec4 nT=texture2D(normalMap,vNormalMapUv);`)
   .replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(nT.z,.04,1.);')
   .replace('#include <metalnessmap_fragment>',`float metalnessFactor=0.;if(kd==7.)metalnessFactor=1.-smoothstep(.55,.85,roughnessFactor);
 if(kd==6.){float cl=1.-smoothstep(.10,.55,roughnessFactor);metalnessFactor=cl*.96;roughnessFactor=mix(roughnessFactor,.045,cl);float f=pow(1.-abs(dot(normalize(vNormal),normalize(vViewPosition))),1.4);diffuseColor.rgb=mix(diffuseColor.rgb,mix(uLA,uLB,f),cl);}`)
   .replace('#include <normal_fragment_maps>',`vec3 mapN=texture2D(normalMap,vNormalMapUv).xyz*2.-1.;mapN.xy*=normalScale;mapN.z=sqrt(max(.05,1.-dot(mapN.xy,mapN.xy)));normal=normalize(tbn*mapN);`)
   .replace('#include <aomap_fragment>',`float ao=nT.w;reflectedLight.indirectDiffuse*=ao*.9+.1;reflectedLight.indirectSpecular*=ao*ao;reflectedLight.directDiffuse*=.45+.55*smoothstep(.1,.7,ao);reflectedLight.directSpecular*=smoothstep(.15,.7,ao);
 {float nv=clamp(dot(normal,normalize(vViewPosition)),0.,1.),rim=pow(1.-nv,3.);vec3 amb=reflectedLight.indirectDiffuse,d0=diffuseColor.rgb;
 if(kd<.5){
 #if NUM_DIR_LIGHTS>0
  float nl=dot(normal,directionalLights[0].direction),sc=smoothstep(-.32,.10,nl)*(1.-smoothstep(.05,.55,nl));reflectedLight.directDiffuse+=directionalLights[0].color*d0*vec3(.30,.075,.035)*sc*.32*ao;
 #endif
  reflectedLight.indirectDiffuse*=vec3(1.07,.99,.96);}
 // loose fibres catch light along the edge of cloth, hair glows at its rim
 else if(kd<2.5)reflectedLight.indirectDiffuse+=(amb+reflectedLight.directDiffuse*.5)*rim*.55;else if(kd==4.)reflectedLight.indirectDiffuse+=(amb*.5+reflectedLight.directDiffuse*.6)*rim;}`)};ex.key='rider'+(head?'h':'b');return haze(m,ex)}
async function pic(b){const t=new THREE.Texture(await createImageBitmap(new Blob([b],{type:'image/webp'}),{premultiplyAlpha:'none',colorSpaceConversion:'none'}));t.flipY=false;t.anisotropy=8;t.needsUpdate=true;return t}
class Rider{
 constructor(H,B){this.p={rest:H.rest,tail:H.tail};const v=a=>new V(...a);this.gr=H.gr.map(g=>({f:v(g[0]),n:v(g[1]),len:.18,kx:g[2],ky:g[3],kz:g[4]}));this.H=H;this.B=B;this.group=new THREE.Group();this.group.rotation.order='YXZ';this.group.visible=false;
  this.bones=H.rest.map(()=>{const b=new THREE.Bone();b.matrixAutoUpdate=b.matrixWorldAutoUpdate=false;return b});this.sk=new THREE.Skeleton(this.bones,H.inv.map(m=>new THREE.Matrix4().fromArray(m)));this.t=new THREE.Matrix4()}
 async make(){const{H,B}=this,I=new THREE.Matrix4(),at=(q,T,k,n)=>new THREE.InterleavedBufferAttribute(new THREE.InterleavedBuffer(new T(B.buffer,B.byteOffset+q[0],q[1]/T.BYTES_PER_ELEMENT),k),n??k,0);
  for(const p of H.parts){const head=p.name=='head',T=[await pic(B.subarray(p.c[0],p.c[0]+p.c[1])),await pic(B.subarray(p.m[0],p.m[0]+p.m[1]))];T[0].colorSpace=THREE.SRGBColorSpace;[T.a,T.b]=this.id=='m'?[[1,.36,.07],[.95,.12,.55]]:[[.62,.36,.12],[.20,.42,.50]];
   const g=new THREE.BufferGeometry(),n=p.n,q=new Int16Array(B.buffer,B.byteOffset+p.pos[0],n*4),P=new Float32Array(n*3),K=new Float32Array(n);for(let i=0;i<n;i++){P[i*3]=q[i*4]/16000;P[i*3+1]=q[i*4+1]/16000;P[i*3+2]=q[i*4+2]/16000;K[i]=q[i*4+3]}
   const raw=(a,T,k,norm)=>new THREE.BufferAttribute(new T(B.buffer.slice(B.byteOffset+a[0],B.byteOffset+a[0]+a[1])),k,norm);
   g.setAttribute('position',new THREE.BufferAttribute(P,3));g.setAttribute('kind',new THREE.BufferAttribute(K,1));g.setAttribute('normal',raw(p.nor,Int8Array,4,true));g.setAttribute('uv',raw(p.uv,Uint16Array,2,true));g.setAttribute('skinIndex',raw(p.ix,Uint8Array,4));g.setAttribute('skinWeight',raw(p.w,Uint8Array,4,true));g.setIndex(raw(p.tri,p.n>65535?Uint32Array:Uint16Array,1));
   const m=new THREE.SkinnedMesh(g,look(T,head));m.bindMode='detached';m.bind(this.sk,I);m.frustumCulled=false;m.castShadow=m.receiveShadow=true;m.name='rider_'+p.name;m.userData.now=1;this.group.add(m);this[p.name]=m}
  this.B=null;return this}
 // where every bone is, seen from the bike
 put(RE,qs,jp){for(let i=0;i<20;i++){const b=this.bones[i].matrixWorld;b.makeRotationFromQuaternion(qs[i]).setPosition(jp[i]);this.t.makeTranslation(-RE[i].x,-RE[i].y,-RE[i].z);b.multiply(this.t)}}
 show(S,B,e,fade,eye){const g=this.group;g.visible=fade>.01;this.on=1;if(!g.visible)return;g.position.set(S.pos.x,0,S.pos.z);g.rotation.set(S.roll,S.h,0);U.uShow.value=fade;
  // on the way into the saddle view the head, neck and chest fade together as the camera flies through them, and come back together on the way out
  if(this.env)for(const m of g.children)this.env(m.material);const d=eye.distanceTo(e.cam),k=ss(d,.40,1.0);U.uHd.value=k;U.uBk.value=Math.max(k,1-ss(d,.10,.28))}
}
// o: {R, scene, cam, low, prebuild(mesh)}
export function riders(o){const all={group:new THREE.Group(),cur:null,next:null,want:null,who:null};
 const get=id=>HAVE[id]||(HAVE[id]=(async()=>{const b=new Uint8Array(await model(FILE[id][o.low?1:0])),n=new DataView(b.buffer).getUint32(0,true),H=JSON.parse(new TextDecoder().decode(b.subarray(4,4+n))),r=new Rider(H,b.subarray(4+n));r.id=id;r.env=o.env;await r.make();if(o.env)for(const m of r.group.children)o.env(m.material);for(const m of r.group.children)for(const t of[m.material.map,m.material.normalMap])o.R.initTexture(t);if(o.prebuild)for(const m of r.group.children)await o.prebuild(m);all.group.add(r.group);return r})().catch(e=>{delete HAVE[id];throw e}));
 // heads or tails, each time you get on
 // early: already while the bike itself is loading
 all.pick=async(id,early)=>{if(!early&&all.fresh){all.fresh=0;return all.cur}all.fresh=early?1:0;id=all.force||id||WHO[Math.random()<.5?0:1];all.want=id;try{const r=await get(id);if(all.want==id){for(const q in HAVE)HAVE[q].then(x=>{if(x!=r)x.group.visible=false},()=>{});all.cur=r}return r}catch(e){console.error(e);all.cur=null}};
 all.other=()=>get(all.want=='w'?'m':'w').catch(()=>{});
 all.begin=()=>{if(all.cur)all.cur.on=0};all.end=()=>{if(all.cur&&!all.cur.on)all.cur.group.visible=false};
 return all}
