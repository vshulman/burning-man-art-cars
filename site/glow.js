// Light that lands on the playa. A small map seen from above adds up every laser beam and every lit car, and a mirrored view of the
// cars gives the ground its sheen: a soft smear on dry dust, a clear picture in standing water.
import * as THREE from 'three';
export const GM=150,NB=44,NS=12;
export class GroundLight{
 constructor(R,n){this.R=R;const v=k=>Array.from({length:k},()=>new THREE.Vector4());this.u={uC:{value:new THREE.Vector2()},bO:{value:v(NB)},bD:{value:v(NB)},bC:{value:v(NB)},sA:{value:v(NS)},sB:{value:v(NS)},sC:{value:v(NS)},nB:{value:0},nS:{value:0}};
  this.rt=new THREE.WebGLRenderTarget(n,n,{type:THREE.HalfFloatType,depthBuffer:false});this.nb=0;this.ns=0;this.k=0;
  this.q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({toneMapped:false,depthTest:false,uniforms:this.u,vertexShader:'varying vec2 v;void main(){v=position.xy;gl_Position=vec4(position.xy,0.,1.);}',
   fragmentShader:`varying vec2 v;uniform vec2 uC;uniform vec4 bO[${NB}],bD[${NB}],bC[${NB}],sA[${NS}],sB[${NS}],sC[${NS}];uniform int nB,nS;
   void main(){vec3 p=vec3(uC.x+v.x*${GM/2}.,0.,uC.y+v.y*${GM/2}.),c=vec3(0.);
    // bO: start, length. bD: direction. bC: colour, how hard the end strikes the ground
    for(int i=0;i<nB;i++){vec3 o=bO[i].xyz,d=bD[i].xyz;float L=bO[i].w,t=clamp(dot(p-o,d),0.,L);vec3 q=o+d*t-p;float r2=dot(q,q)+.35,f=1.-t/L*.8;c+=bC[i].rgb*f*f*(q.y+.25)/(r2*sqrt(r2))*(1.6+.35*sqrt(r2));
     if(bC[i].w>.0){vec3 e=o+d*L;vec2 g=p.xz-e.xz,h=normalize(d.xz+1e-5);float a=dot(g,h),b=dot(g,vec2(-h.y,h.x));c+=bC[i].rgb*bC[i].w*exp(-a*a*.35-b*b*3.)*5.;}}
    // sA: one end of a lit side, height. sB: other end, half width. sC: colour
    for(int i=0;i<nS;i++){vec2 a=sA[i].xz,b=sB[i].xz-a;float t=clamp(dot(p.xz-a,b)/max(dot(b,b),.01),0.,1.);float d=max(0.,length(p.xz-a-b*t)-sB[i].w),h=sA[i].y;c+=sC[i].rgb*(h*(1./(d*d+h*h*.55+1.))+.35*exp(-d*1.1));}
    gl_FragColor=vec4(c,1.);}`}));this.s=new THREE.Scene();this.s.add(this.q);this.q.frustumCulled=false;this.c=new THREE.Camera()}
 begin(x,z){const s=GM/this.rt.width;this.u.uC.value.set(Math.round(x/s)*s,Math.round(z/s)*s);this.nb=this.ns=0}
 beam(o,d,len,c,k,hit){if(this.nb>=NB)return;const i=this.nb++;this.u.bO.value[i].set(o.x,o.y,o.z,len);this.u.bD.value[i].set(d.x,d.y,d.z,0);this.u.bC.value[i].set(c.r*k,c.g*k,c.b*k,hit)}
 side(x0,z0,x1,z1,h,w,c,k){if(this.ns>=NS)return;const i=this.ns++;this.u.sA.value[i].set(x0,h,z0,0);this.u.sB.value[i].set(x1,0,z1,w);this.u.sC.value[i].set(c[0]*k,c[1]*k,c[2]*k,0)}
 draw(){this.u.nB.value=this.nb;this.u.nS.value=this.ns;const o=this.R.getRenderTarget();this.R.setRenderTarget(this.rt);this.R.render(this.s,this.c);this.R.setRenderTarget(o)}
}
// A Mac's driver builds every shader again for each kind of picture it draws into (smooth edges or not), 50 to 200 ms each, and the page freezes for it.
// So reflections are drawn into the same kind as the main picture. ?same=0 : as before, to compare
export const same=!/[?&]same=0\b/.test(location.search);const FLAT=new Map();let fq=null;
// edge samples of the main picture and of everything drawn into the same kind. app.js sets it, aa()
export const edge={n:4,set(n){this.n=n;if(same)for(const t of FLAT.values()){t.samples=n;t.dispose()}}};
export function drawFace(R,scene,cam,cube,face){if(!same){R.setRenderTarget(cube,face);R.clear();R.render(scene,cam);return}
 const n=cube.width;let t=FLAT.get(n);if(!t)FLAT.set(n,t=new THREE.WebGLRenderTarget(n,n,{type:THREE.HalfFloatType,samples:edge.n}));
 if(!fq){fq={s:new THREE.Scene(),c:new THREE.Camera(),u:{t:{value:null}}};const q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({name:'face',toneMapped:false,depthTest:false,depthWrite:false,blending:THREE.NoBlending,uniforms:fq.u,vertexShader:'void main(){gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'uniform sampler2D t;void main(){gl_FragColor=texelFetch(t,ivec2(gl_FragCoord.xy),0);}'}));q.frustumCulled=false;fq.s.add(q)}
 const m=cube.texture.generateMipmaps;R.setRenderTarget(t);R.clear();R.render(scene,cam);fq.u.t.value=t.texture;R.setRenderTarget(cube,face);cube.texture.generateMipmaps=m;R.render(fq.s,fq.c)}
export class Mirror{
 constructor(R){this.R=R;this.rt=new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,samples:same?edge.n:0,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});this.cam=new THREE.PerspectiveCamera();this.m=new THREE.Matrix4();this.a=new THREE.Vector3();this.b=new THREE.Vector3();this.r=new THREE.Matrix4();this.cc=new THREE.Color()}
 size(w,h){this.rt.setSize(Math.max(2,Math.round(w)),Math.max(2,Math.round(h)))}
 // all: the whole world for wet ground, otherwise only the cars, beams and fire against black
 draw(scene,cam,all,hide){const c=this.cam,R=this.R;cam.updateMatrixWorld();this.a.setFromMatrixPosition(cam.matrixWorld);this.r.extractRotation(cam.matrixWorld);this.b.set(0,0,-1).applyMatrix4(this.r).add(this.a);this.b.y*=-1;this.a.y*=-1;c.position.copy(this.a);c.up.set(0,1,0).applyMatrix4(this.r);c.up.y*=-1;c.up.negate();c.lookAt(this.b);
  c.near=cam.near;c.far=cam.far;c.updateMatrixWorld();c.projectionMatrix.copy(cam.projectionMatrix);c.projectionMatrix.elements[9]*=-1;c.projectionMatrixInverse.copy(c.projectionMatrix).invert();c.layers.mask=(all?11:2)|(this.fire||0);
  this.m.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(c.projectionMatrix).multiply(c.matrixWorldInverse);
  const o=R.getRenderTarget(),s=R.shadowMap.autoUpdate,bg=scene.background,al=R.getClearAlpha();R.getClearColor(this.cc);R.shadowMap.autoUpdate=false;R.setClearColor(0,1);const v=hide.map(h=>h.visible);hide.forEach(h=>h.visible=false);// the lights are left out of this picture. They stay in the list with no strength: leaving them away would need a second version of every shader
  const Z=[];if(same&&!all){if(!this.li||++this.n>120){this.n=0;this.li=[];scene.traverse(o=>{if(o.isLight){o.layers.enable(1);this.li.push(o)}})}for(const l of this.li){Z.push(l.intensity);l.intensity=0}}
  R.setRenderTarget(this.rt);R.clear();R.render(scene,c);for(let i=0;i<Z.length;i++)this.li[i].intensity=Z[i];hide.forEach((h,i)=>h.visible=v[i]);R.setRenderTarget(o);R.setClearColor(this.cc,al);R.shadowMap.autoUpdate=s}
}
