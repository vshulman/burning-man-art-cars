// What a real camera adds, computers only: things that rush past smear a little (motion blur), and in the Cinematic view the far background goes soft.
// Both are worked out in the last pass from the depth of the picture, and cost nothing while they are not needed.
import * as THREE from 'three';
export const lensU=()=>({tLz:{value:null},uLn:{value:new THREE.Vector4(0,0,0,1)},uLf:{value:new THREE.Vector4(0,0,0,0)},uLc:{value:new THREE.Matrix4()},uLi:{value:new THREE.Matrix4()},uLo:{value:new THREE.Vector4()},uLb:{value:new THREE.Vector4()}});
// uLn: near, far, blur on, height in pixels. uLf: focus distance, how soft, limit. uLc: this picture to the one before. uLi: picture to directions
// uLo, uLb: your own car (place against the camera and heading, half length, half width, top), it travels with the camera so it stays sharp
export const LENS=`uniform highp sampler2D tLz;uniform vec4 uLn,uLf,uLo,uLb;uniform mat4 uLc,uLi;
float lnz(vec2 uv){return uLn.x*uLn.y/(uLn.y-textureLod(tLz,uv,0.).x*(uLn.y-uLn.x));}
vec3 lnp(vec2 uv){vec4 q=uLi*vec4(uv*2.-1.,1.,1.);return q.xyz/q.w*lnz(uv);}
float mine(vec3 p){vec2 d=p.xz-uLo.xy;d=abs(vec2(d.x*uLo.z-d.y*uLo.w,d.x*uLo.w+d.y*uLo.z));float h=p.y+uLb.w;return h<.05||h>uLb.z?0.:(1.-smoothstep(uLb.x,uLb.x+.5,d.x))*(1.-smoothstep(uLb.y,uLb.y+.5,d.y));}
float soft(float z){return min(uLf.z,uLf.y*max(0.,1.-uLf.x*1.35/z));}
vec3 lens(sampler2D t,vec2 uv,vec4 c0,float n){vec3 c=c0.rgb;
 // beams and glows add to the alpha of the picture. They have no depth of their own, so they stay as they are
 if(uLf.y>0.&&c0.a<1.02){float r=soft(lnz(uv));if(r>.6){float a=n*6.2832,w=1.;vec3 s=min(c,vec3(40.));for(int i=0;i<20;i++){float k=sqrt((float(i)+.5)/20.);a+=2.39996;vec2 q=uv+vec2(cos(a),sin(a))*k*r*vec2(uLn.w,1.)/uLf.w;float g=smoothstep(k*r-1.5,k*r+.5,soft(lnz(q)));vec4 b=textureLod(t,q,0.);g*=step(b.a,1.02);s+=min(b.rgb,vec3(40.))*g;w+=g;}c=s/w;}}
 if(uLn.z>0.){vec3 p=lnp(uv);if(mine(p)<.5){vec4 b=uLc*vec4(p,1.);vec2 v=(uv-(b.xy/b.w*.5+.5))*uLn.z;float l=length(v*vec2(1.,uLn.w))/1.;if(b.w>0.&&l*uLf.w>1.){v*=min(1.,.045/l);vec3 s=c;float w=1.;for(int i=0;i<10;i++){vec2 q=uv+v*((float(i)+n)/10.-.5);if(q.x<0.||q.y<0.||q.x>1.||q.y>1.)continue;float g=1.-mine(lnp(q));s+=min(textureLod(t,q,0.).rgb,vec3(60.))*g;w+=g;}c=s/w;}}}
 return c;}
`;
const A=new THREE.Matrix4(),B=new THREE.Matrix4(),D=new THREE.Vector3();
export class Lens{
 constructor(){this.pp=new THREE.Vector3();this.ok=0;this.f=0}
 // e: dt, blur (0-1), focus distance (0: all sharp), car {x,z,h,len,wide,top}
 set(u,cam,depth,h,e){u.tLz.value=depth;const as=cam.projectionMatrix.elements[0]/cam.projectionMatrix.elements[5],p=cam.position;
  A.copy(cam.matrixWorldInverse).setPosition(0,0,0);A.premultiply(cam.projectionMatrix);
  // direction with depth 1: the far end of the ray divided by its distance along the view
  B.copy(cam.projectionMatrixInverse);u.uLi.value.copy(cam.matrixWorld).setPosition(0,0,0).multiply(B);
  D.copy(p).sub(this.pp);const cut=!this.ok||D.length()>3||!(e.dt>0);
  if(e.dt>0){// only the way the camera has travelled counts, not how it turned: turning smears the whole picture, art and people too
   u.uLc.value.copy(A).multiply(B.makeTranslation(D.x,D.y,D.z));u.uLn.value.set(cam.near,cam.far,cut?0:e.blur*Math.min(1.6,(1/26)/e.dt),as);this.pp.copy(p);this.ok=1}
  this.f+=((e.focus>0?1:0)-this.f)*Math.min(1,e.dt*3||(e.dt===0?0:1));if(this.f<.01&&!(e.focus>0))this.f=0;if(e.focus>0)this.d=this.d?this.d+(e.focus-this.d)*Math.min(1,e.dt*6):e.focus;
  u.uLf.value.set(this.d||1,this.f*h*.0052,h*.0052,h);const c=e.car;u.uLo.value.set(c.x-p.x,c.z-p.z,Math.cos(c.h),Math.sin(c.h));u.uLb.value.set(c.len,c.wide,c.top,p.y)}
}
