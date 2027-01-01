// Tyre tracks, drawn by the wheels into a height map that tiles across the playa. Low is the rut, high is the dust pushed up beside it.
import * as THREE from 'three';
import {later} from './load.js';
export class Tracks{
 constructor(R,n,size){this.R=R;this.n=n;this.size=size;this.rt=new THREE.WebGLRenderTarget(n,n,{format:THREE.RGFormat,type:THREE.UnsignedByteType,depthBuffer:false,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,magFilter:THREE.LinearFilter,wrapS:THREE.RepeatWrapping,wrapT:THREE.RepeatWrapping,anisotropy:12});
  this.mip=0;this.wk=1;this.ft=0;this.fi=0;this.max=6000;this.P=new Float32Array(this.max*18);this.U=new Float32Array(this.max*24);this.k=0;const g=this.g=new THREE.BufferGeometry();this.pa=new THREE.BufferAttribute(this.P,3).setUsage(THREE.DynamicDrawUsage);this.ua=new THREE.BufferAttribute(this.U,4).setUsage(THREE.DynamicDrawUsage);g.setAttribute('position',this.pa);g.setAttribute('uw',this.ua);
  const m=new THREE.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,toneMapped:false,side:THREE.DoubleSide,blending:THREE.NormalBlending,vertexShader:'attribute vec4 uw;varying vec4 vU;void main(){vU=uw;gl_Position=vec4(position.xy*2.-1.,0.,1.);}',
   fragmentShader:`varying vec4 vU;void main(){float u=abs(vU.x),w=vU.w;float tr=.5+.5*sin(vU.y*34.+u*7.);float rut=smoothstep(.62,.50,u),rim=smoothstep(.50,.68,u)*smoothstep(1.,.74,u);float h=.502-rut*(.30+.16*tr)*w+rim*.34*w;float a=max(rut,rim)*mix(.75,1.,w);gl_FragColor=vec4(h,0.,0.,a);}`});
  this.s=new THREE.Scene();const o=new THREE.Mesh(g,m);o.frustumCulled=false;this.s.add(o);this.c=new THREE.OrthographicCamera(-1,1,1,-1,0,1);this.e={};
  const old=R.getRenderTarget(),cc=R.getClearColor(new THREE.Color()),ca=R.getClearAlpha();R.setRenderTarget(this.rt);R.setClearColor(new THREE.Color().setRGB(.502,0,0,THREE.LinearSRGBColorSpace),1);R.clear();R.setRenderTarget(old);R.setClearColor(cc,ca)}
 // one stretch of track from a to b, w metres half width, joined to the previous stretch of the same wheel
 seg(id,a,b,w,d=1){const dx=b.x-a.x,dz=b.z-a.z,l=Math.hypot(dx,dz);if(l<1e-4)return;const hw=w*1.75*(id=='pod'?1:this.wk),nx=-dz/l*hw,nz=dx/l*hw,p=this.e[id];const j=p&&Math.abs(p.x-a.x)+Math.abs(p.z-a.z)<.02&&p.nx*nx+p.nz*nz>0;const v0=j?p.v:0,v1=v0+l;
  this.quad(a.x+(j?p.nx:nx),a.z+(j?p.nz:nz),a.x-(j?p.nx:nx),a.z-(j?p.nz:nz),b.x+nx,b.z+nz,b.x-nx,b.z-nz,v0,v1,d);this.e[id]={x:b.x,z:b.z,nx,nz,v:v1%200}}
 // one kick from speakers between a and b (n points out), wearing the ground a little further: r metres of reach, k 0..1 how deep it can get, q how much of that this kick adds
 wear(a,b,n,r,k,q,noise,y){if(!this.ws){const v=()=>({value:new THREE.Vector4()});this.wm=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,toneMapped:false,side:THREE.DoubleSide,uniforms:{uA:v(),uB:v(),uD:v(),uS:v(),uE:v(),uNz:{value:noise}},
   vertexShader:'uniform vec4 uA,uB,uD;varying vec2 vL,vP;void main(){vL=vec2(position.x*(uB.x+9.),mix(-1.6,uB.y*2.7,position.y+.5));vP=uA.xy+uA.zw*vL.x+uB.zw*vL.y;gl_Position=vec4((vP/uD.z-uD.xy)*2.-1.,0.,1.);}',
   fragmentShader:`uniform vec4 uA,uB,uD,uS,uE;uniform sampler2D uNz;varying vec2 vL,vP;void main(){float s=dot(vP,uA.zw),L=uB.x*.5;
    // every stretch of the wall blows a tongue of its own length; past the ends it wraps round
    float o=dot(vP,uB.zw);vec2 wp=vec2(texture2D(uNz,vP*.043).r,texture2D(uNz,vP*.043+.41).r)-.5;
    float to=texture2D(uNz,vec2(s*.055,.31+o*.006)).r,fi=texture2D(uNz,vec2(s*.23+wp.x*.5,o*.035)).r,gr=texture2D(uNz,vP*.31+wp).r,br=texture2D(uNz,vP*.12+wp*.6).r*.55+texture2D(uNz,vP*.47).r*.45;
    // one kick only lifts dust here and there, somewhere else each time
    float km=smoothstep(.38,.60,texture2D(uNz,vec2(s*.085+uE.x,uE.y+vL.y*.03)).r*.7+texture2D(uNz,vP*.23+uE.yx).r*.3);
    float st=smoothstep(.42,.60,texture2D(uNz,vec2(s*.40+wp.y*.7,o*.045+wp.x*.3)).r),pa=smoothstep(.34,.56,br);
    float e=max(0.,abs(vL.x)-L+.6),d=length(vec2(e*uB.y/2.4,max(vL.y,0.)))/(uB.y*(.45+to))+(fi-.5)*.7+(br-.5)*.5;float in_=smoothstep(-1.6,-.2,vL.y);
    float bare=smoothstep(1.,.15,d)*in_*mix(1.,pa,uS.w)*mix(1.,.25+.75*st,uS.z),rim=smoothstep(.45,1.05,d)*smoothstep(1.9,.95,d)*in_*mix(1.,st,uS.z)*mix(1.,smoothstep(.68,.44,br),uS.w*.8);
    float ed=smoothstep(L+4.4,L+2.6,abs(vL.x))*smoothstep(uB.y*2.65,uB.y*1.9,vL.y);bare*=ed*uS.x;rim*=ed*uS.y;
    float h=.502-.46*bare*uD.w+.42*rim*uD.w,w=clamp(max(bare,rim)*1.5,0.,1.);gl_FragColor=vec4(h,w,0.,uK*km*smoothstep(0.,.25,w));}`.replace('void main','uniform float uK;void main')}));this.wm.material.uniforms.uK={value:0};this.wm.frustumCulled=false;this.ws=new THREE.Scene();this.ws.add(this.wm)}
  const u=this.wm.material.uniforms,s=this.size,dx=b.x-a.x,dz=b.z-a.z,L=Math.hypot(dx,dz)||1,cx=(a.x+b.x)/2,cz=(a.z+b.z)/2,R=L/2+5+r*2.8;u.uA.value.set(cx,cz,dx/L,dz/L);u.uB.value.set(L,r,n.x,n.z);u.uK.value=q;u.uS.value.set(...y);u.uE.value.set(Math.random(),Math.random(),0,0);
  for(let i=Math.floor((cx-R)/s);i<=Math.floor((cx+R)/s);i++)for(let j=Math.floor((cz-R)/s);j<=Math.floor((cz+R)/s);j++){u.uD.value.set(i,j,s,k);this.draw(this.ws,500)}}
 line(f,n,w,d){const id='l'+Math.random();let a=null;for(let i=0;i<=n;i++){const[x,z]=f(i),b={x,z};if(a)this.seg(id,a,b,w,d);a=b}delete this.e[id]}
 quad(x0,z0,x1,z1,x2,z2,x3,z3,v0,v1,d){const s=this.size,fx=Math.floor(Math.min(x0,x1,x2,x3)/s),fz=Math.floor(Math.min(z0,z1,z2,z3)/s),tx=Math.floor(Math.max(x0,x1,x2,x3)/s),tz=Math.floor(Math.max(z0,z1,z2,z3)/s);
  for(let i=fx;i<=tx;i++)for(let j=fz;j<=tz;j++){if(this.k>=this.max)this.flush();const q=[[x0,z0,1,v0],[x1,z1,-1,v0],[x2,z2,1,v1],[x2,z2,1,v1],[x1,z1,-1,v0],[x3,z3,-1,v1]],o=this.k++;q.forEach((e,n)=>{const p=o*18+n*3,u=o*24+n*4;this.P[p]=e[0]/s-i;this.P[p+1]=e[1]/s-j;this.P[p+2]=0;this.U[u]=e[2];this.U[u+1]=e[3];this.U[u+2]=0;this.U[u+3]=d})}}
 // wind wears the tracks away: tau is the seconds in which they lose two thirds. One of 16 strips a time, so it costs next to nothing
 fade(dt,tau){if(!(tau>0))return;if(!this.fs){this.fm=new THREE.Mesh(new THREE.PlaneGeometry(2,2/16),new THREE.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,toneMapped:false,vertexShader:'void main(){gl_Position=vec4((modelMatrix*vec4(position,1.)).xy,0.,1.);}',fragmentShader:'void main(){gl_FragColor=vec4(.50196,0.,0.,.12);}'}));this.fm.frustumCulled=false;this.fs=new THREE.Scene();this.fs.add(this.fm);later(this.R,this.fs,this.c,this.rt,this.fm,()=>this.fo=1,1)}if(!this.fo)return;
  this.ft+=dt/(tau*.128/16);if(this.ft<1)return;this.ft=Math.min(this.ft-1,1);this.fm.position.y=-1+(this.fi+.5)/8;this.fi=(this.fi+1)%16;this.draw(this.fs,2000)}
 draw(s,ms){const n=performance.now(),tx=this.rt.texture,R=this.R,o=R.getRenderTarget(),ac=R.autoClear,sa=R.shadowMap.autoUpdate;tx.generateMipmaps=n-this.mip>ms;if(tx.generateMipmaps)this.mip=n;R.autoClear=false;R.shadowMap.autoUpdate=false;R.setRenderTarget(this.rt);R.render(s,this.c);R.setRenderTarget(o);R.autoClear=ac;R.shadowMap.autoUpdate=sa}
 // the far-away copies are only rebuilt twice a second: up close the ground always reads the full-size map
 flush(){const n=performance.now(),tx=this.rt.texture;if(!this.k)return;tx.generateMipmaps=n-this.mip>500;if(tx.generateMipmaps)this.mip=n;const R=this.R,o=R.getRenderTarget(),ac=R.autoClear,sa=R.shadowMap.autoUpdate;this.pa.needsUpdate=this.ua.needsUpdate=true;this.g.setDrawRange(0,this.k*6);R.autoClear=false;R.shadowMap.autoUpdate=false;R.setRenderTarget(this.rt);R.render(this.s,this.c);R.setRenderTarget(o);R.autoClear=ac;R.shadowMap.autoUpdate=sa;this.k=0}
}
