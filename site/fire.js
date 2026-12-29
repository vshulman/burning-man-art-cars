// Propane bursts. Each one plays back a 3D gas simulation (two different ones, mirrored for variety), stored as a sheet of 56 HDR frames.
import * as THREE from 'three';
import {shared} from './sky.js';
export class Bursts{
 // meta: {n frames, c columns, r rows, fps, w, h metres, max, top:[flame height per frame], lum:[light per frame]}
 constructor(n,texs,meta){this.n=n;this.meta=meta;this.i=0;this.b=Array.from({length:n},()=>({a:99,l:1,x:0,y:0,z:0,s:1}));
  const g=new THREE.InstancedBufferGeometry(),q=new THREE.PlaneGeometry(1,1,1,8).translate(0,.5,0);g.index=q.index;g.attributes.position=q.attributes.position;g.attributes.uv=q.attributes.uv;
  const at=(k,s)=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(n*s),s);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute(k,a);return a};this.A=at('ia',4);this.B=at('ib',4);this.C=at('ic',4);g.instanceCount=n;
  const F=meta.n,tops=[0,1].map(v=>meta.v[v].top);
  this.m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,side:THREE.DoubleSide,
   uniforms:{t0:{value:texs[0]},t1:{value:texs[1]},uTop:{value:[...tops[0],...tops[1]]},uTime:shared.uTime,uGain:{value:5},uNight:shared.uNight},
   vertexShader:`attribute vec4 ia,ib,ic;varying vec2 vU;varying vec4 vB;varying float vS;void main(){vU=uv;vB=ib;vS=ia.w;vec2 S=vec2(${meta.w.toFixed(3)},${meta.h.toFixed(3)})*ia.w;float y=position.y;
    vec3 up=normalize(vec3(ic.x,1.,ic.y));vec3 base=ia.xyz;vec3 c=base+up*(y-${meta.y0.toFixed(4)})*S.y;c.xz+=ic.zw*y*y;vec3 to=cameraPosition-base;vec3 rt=normalize(cross(up,to)+vec3(1e-5));c+=rt*position.x*S.x*(mod(ib.w,2.)>.5?-1.:1.);gl_Position=projectionMatrix*viewMatrix*vec4(c,1.);}`,
   fragmentShader:`uniform sampler2D t0,t1;uniform float uTop[${F*2}];uniform float uTime,uGain,uNight;varying vec2 vU;varying vec4 vB;varying float vS;
    vec3 fr(float f,vec2 u,bool v){f=clamp(f,0.,${(F-1).toFixed(1)});vec2 c=vec2(mod(f,${meta.c.toFixed(1)}),floor(f/${meta.c.toFixed(1)}));u=clamp(u,vec2(.006),vec2(.994));vec2 q=vec2((c.x+u.x)/${meta.c.toFixed(1)},1.-(c.y+1.-u.y)/${meta.r.toFixed(1)});vec3 a=v?textureLod(t1,q,0.).rgb:textureLod(t0,q,0.).rgb;return a*a;}
    float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
    float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}
    void main(){float f=vB.x;if(f>=${(F-1).toFixed(1)})discard;bool v=vB.y>.5;int o=v?${F}:0;float f0=floor(f),k=f-f0;float a=uTop[o+int(f0)],b=uTop[o+int(f0)+1],m=mix(a,b,k);
     // break the edges up a little finer than the simulation could
     vec2 w=vec2(vU.x*18.,vU.y*30.-f*.9+vB.z*17.);vec2 d=(vec2(vn(w),vn(w+31.7))-.5)*.011+(vec2(vn(w*2.7),vn(w*2.7+11.3))-.5)*.007;vec2 u=vU+d*min(1.,vU.y*6.);
     // follow the growing flame between two frames, so it moves instead of cross-fading
     vec2 ua=vec2(.5+(u.x-.5)*mix(1.,a/m,.7),u.y*a/m),ub=vec2(.5+(u.x-.5)*mix(1.,b/m,.7),u.y*b/m);
     vec3 c=mix(fr(f0,ua,v),fr(f0+1.,ub,v),k);float l=max(c.r,max(c.g,c.b));if(l<.0015)discard;
     // colour by heat: deep red where it thins and cools, orange in the body, yellow only in the hottest core. The jet at the nozzle stays blue
     vec3 ht=mix(mix(vec3(1.,.085,.0),vec3(1.,.20,.004),smoothstep(.02,.34,l)),vec3(1.,.42,.05),smoothstep(.34,1.,l));float jet=smoothstep(.7,1.15,c.b/max(c.r,.002));c=mix(ht*pow(l,1.45)*1.25,c*mix(.12,1.,uNight),jet);l=mix(pow(l,1.45)*1.25,l,jet);
     float fade=smoothstep(${(F-1).toFixed(1)},${(F-12).toFixed(1)},f);float gn=mix(uGain,uGain*.30,uNight);c*=fade*gn;l=l*fade*uGain;gl_FragColor=vec4(c,clamp(l*.75,0.,mix(.92,.6,uNight)));}`});
  this.mesh=new THREE.Mesh(g,this.m);this.mesh.frustumCulled=false;this.mesh.renderOrder=6;this.mesh.visible=false}
 emit(o){const p=this.b[this.i=(this.i+1)%this.n];Object.assign(p,{a:0,l:1,r:Math.random(),v:Math.random()<.5?0:1,m:Math.random()<.5?0:1,tx:0,tz:0,wx:0,wz:0,s:1,sp:1,vx:0,vz:0},o)}
 update(dt){const F=this.meta.n,fps=this.meta.fps;let on=false,L=0,lx=0,ly=0,lz=0;const cam=this.cam;if(cam)this.b.sort((p,q)=>(q.x-cam.x)**2+(q.z-cam.z)**2-(p.x-cam.x)**2-(p.z-cam.z)**2);
  this.b.forEach((p,i)=>{if(p.a<9)p.a+=dt*p.sp;const f=p.a*fps;if(f<F-1){on=true;p.x+=p.vx*dt;p.z+=p.vz*dt;const V=this.meta.v[p.v],e=V.lum[Math.floor(f)]*p.s*p.s;L+=e;const y=V.top[Math.floor(f)]*this.meta.h*p.s*.65;lx+=p.x*e;ly+=(p.y+y)*e;lz+=p.z*e;this.A.setXYZW(i,p.x,p.y,p.z,p.s);this.B.setXYZW(i,f,p.v,p.r,p.m);this.C.setXYZW(i,p.tx,p.tz,p.wx*p.a,p.wz*p.a)}else this.A.setXYZW(i,0,-50,0,0)});
  this.mesh.visible=on;this.lum=L;if(L>0){this.at=this.at||new THREE.Vector3();this.at.set(lx/L,ly/L,lz/L)}this.A.needsUpdate=this.B.needsUpdate=this.C.needsUpdate=true}
}
