// Fine shade in corners and where things touch, worked out from the depth of the picture (computers only).
// Half the resolution, two small draws: find the shade, smooth it. The last pass of the picture mixes it in.
import * as THREE from 'three';
const VS='varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
const COM='varying vec2 vUv;uniform highp sampler2D tD;uniform vec4 uP;uniform vec2 uNF,uPx;float lz(float d){return uNF.x*uNF.y/(uNF.y-d*(uNF.y-uNF.x));}\n';
// glass: the depth of the picture is what stands behind it, so its shade must not land on the pane. The pane leaves a mark in the alpha of the picture
export const noTouch=m=>{m.blending=THREE.CustomBlending;m.blendSrc=THREE.SrcAlphaFactor;m.blendDst=THREE.OneMinusSrcAlphaFactor;m.blendSrcAlpha=THREE.ZeroFactor;m.blendDstAlpha=THREE.OneMinusSrcAlphaFactor};
export const touchU=()=>({tAo:{value:null},tAoD:{value:null},uAoN:{value:new THREE.Vector2(.1,1000)},uAoP:{value:new THREE.Vector2()},uAoK:{value:0}});
// for the last pass: four nearest shade values, weighted by how well their depth fits this pixel
export const TOUCH=`uniform sampler2D tAo;uniform highp sampler2D tAoD;uniform vec2 uAoN,uAoP;uniform float uAoK;
float touch(vec2 uv,float lum,float a){float k0=uAoK*smoothstep(.86,.99,a);if(k0<=0.)return 1.;float z=uAoN.x*uAoN.y/(uAoN.y-textureLod(tAoD,uv,0.).x*(uAoN.y-uAoN.x));if(z>46.)return 1.;vec2 p=uv/uAoP-.5,f=fract(p),b=(floor(p)+.5)*uAoP;float s=0.,w=1e-4;for(int i=0;i<4;i++){vec2 o=vec2(float(i&1),float(i>>1));vec2 t=textureLod(tAo,b+o*uAoP,0.).rg;vec2 q=mix(1.-f,f,o);float k=q.x*q.y/(.02+abs(t.g-z)/z)+1e-4;s+=t.r*k;w+=k;}
 return mix(1.,s/w,k0*(1.-smoothstep(26.,46.,z))*(1.-.75*smoothstep(.5,2.2,lum)));}
`;
export class Touch{
 constructor(){const rt=()=>new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,format:THREE.RGFormat,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,depthBuffer:false});this.a=rt();this.b=rt();
  this.u={tD:{value:null},uP:{value:new THREE.Vector4()},uNF:{value:new THREE.Vector2()},uPx:{value:new THREE.Vector2()},uR:{value:.6}};
  const mk=f=>new THREE.ShaderMaterial({uniforms:this.u,vertexShader:VS,fragmentShader:COM+f,depthTest:false,depthWrite:false,toneMapped:false,blending:THREE.NoBlending});
  this.m1=mk(`uniform float uR;vec3 at(vec2 uv){float z=lz(textureLod(tD,uv,0.).x);return vec3((uv*2.-1.+uP.zw)*uP.xy*z,-z);}
  void main(){vec3 p=at(vUv);float z=-p.z;if(z>46.){gl_FragColor=vec4(1.,z,0.,1.);return;}
   vec2 e=uPx;vec3 r=at(vUv+vec2(e.x,0.))-p,l=p-at(vUv-vec2(e.x,0.)),t=at(vUv+vec2(0.,e.y))-p,b=p-at(vUv-vec2(0.,e.y));vec3 n=normalize(cross(abs(r.z)<abs(l.z)?r:l,abs(t.z)<abs(b.z)?t:b));
   ivec2 g=ivec2(gl_FragCoord.xy)&3;float j=(float((g.x*5+g.y*11+g.x*g.y*3)&15)+.5)/16.,o=0.;
   vec2 s=.5*uR/(z*uP.xy);s*=min(1.,.11/s.y);float R=uR*min(1.,s.y*z*uP.y*2./uR);
   for(int i=0;i<10;i++){float k=(float(i)+j)/10.,a=float(i)*2.39996+j*6.2832;vec3 v=at(vUv+vec2(cos(a),sin(a))*s*(.06+.94*k*k))-p;float d=dot(v,v);o+=max(0.,dot(v,n)*inversesqrt(d+1e-6)-.10-.0012*z)*max(0.,1.-d/(R*R));}
   gl_FragColor=vec4(max(1.-o*.36,.45),z,0.,1.);}`);
  this.m2=mk(`uniform sampler2D tA;void main(){vec2 c=textureLod(tA,vUv,0.).rg;if(c.g>46.){gl_FragColor=vec4(c,0.,1.);return;}float s=0.,w=0.;for(int y=-2;y<2;y++)for(int x=-2;x<2;x++){vec2 t=textureLod(tA,vUv+(vec2(x,y)+.0)*uPx,0.).rg;float k=max(0.,1.-abs(t.g-c.g)*9./c.g)+1e-3;s+=t.r*k;w+=k;}gl_FragColor=vec4(s/w,c.g,0.,1.);}`);this.m2.uniforms={...this.u,tA:{value:this.a.texture}};
  this.q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),this.m1);this.q.frustumCulled=false;this.c=new THREE.Camera()}
 draw(R,cam,depth,w,h,g){w=Math.max(4,w>>1);h=Math.max(4,h>>1);if(this.a.width!=w||this.a.height!=h){this.a.setSize(w,h);this.b.setSize(w,h)}
  const u=this.u,e=cam.projectionMatrix.elements,old=R.getRenderTarget();u.tD.value=depth;u.uP.value.set(1/e[0],1/e[5],e[8],e[9]);u.uNF.value.set(cam.near,cam.far);u.uPx.value.set(1/w,1/h);
  this.q.material=this.m1;R.setRenderTarget(this.a);R.render(this.q,this.c);this.q.material=this.m2;R.setRenderTarget(this.b);R.render(this.q,this.c);R.setRenderTarget(old);
  g.tAo.value=this.b.texture;g.tAoD.value=depth;g.uAoN.value.copy(u.uNF.value);g.uAoP.value.copy(u.uPx.value)}
}
