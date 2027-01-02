// The smoke that rises above a fire by day: a second, much larger and coarser grid around the first. Where the two overlap it takes over what the fine
// one has worked out; above it the smoke goes on by itself, leans with the wind and is lit by the sun through its own shadow.
import * as THREE from 'three';
import {Fire,GRID,LOOK,par} from './fire.js';
const G2=`uniform vec3 G2,min2;uniform vec2 T2;uniform float h2;uniform vec3 min1;vec4 S2(sampler2D s,vec3 p){vec2 a=clamp(p.xz,vec2(.5),G2.xz-.5),q=1./(T2*G2.xz);float y=clamp(p.y-.5,0.,G2.y-1.001),j=floor(y);vec2 o=vec2(mod(j,T2.x),floor(j/T2.x))*G2.xz;float k=j+1.;vec2 o2=vec2(mod(k,T2.x),floor(k/T2.x))*G2.xz;return mix(textureLod(s,(o+a)*q,0.),textureLod(s,(o2+a)*q,0.),y-j);}
`;
export class Plume extends Fire{
 constructor(R,fine,o){super(R,{iter:16,...o});this.fine=fine;const V={fC:0};const M=(u,f)=>new THREE.RawShaderMaterial({glslVersion:THREE.GLSL3,uniforms:{...this.U,...u},vertexShader:'in vec3 position;void main(){gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:GRID+f,depthTest:false,depthWrite:false,blending:THREE.NoBlending});const t_=()=>({value:null});
  const inn={G2:{value:fine.G},T2:{value:fine.T},h2:{value:fine.h},min2:{value:fine.min},min1:{value:this.min}};
  // what the fine grid knows better
  this.nest=M({...inn,a:t_(),b:t_(),uSz:{value:1}},`uniform sampler2D a,b;uniform float uSz;${G2}out vec4 o;void main(){ivec3 c=cell();vec4 A=F(a,c);vec3 w=(vec3(c)+.5)*h+min1-min2,B=G2*h2;float m=min(min(min(w.x,B.x-w.x),min(w.z,B.z-w.z)),B.y-w.y),k=smoothstep(.6,3.2,m);if(k>0.){vec4 s=vec4(0.);for(int i=0;i<8;i++)s+=S2(b,(w+(vec3(i&1,i>>1&1,i>>2)-.5)*h*.5)/h2);A=mix(A,ok(s*.125),k);}o=A;}`);
  // how much of the sun and of the sky gets to a place through the smoke
  this.lt=new THREE.WebGLRenderTarget(this.w,this.H,{type:THREE.HalfFloatType,format:THREE.RGFormat,depthBuffer:false,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter});this.sun=new THREE.Vector3(.5,.3,.5);
  this.lit=M({s:t_(),uL:{value:this.sun},uSm:{value:1}},`uniform sampler2D s;uniform vec3 uL;uniform float uSm;out vec4 o;void main(){ivec3 c=cell();vec3 p=vec3(c)+.5;float a=0.,b=0.;for(int i=0;i<16;i++){float t=.8+float(i)*1.5;vec3 q=p+uL*t;if(any(lessThan(q,vec3(0.)))||any(greaterThan(q,G)))break;a+=S(s,q).b*1.5;}for(int i=0;i<6;i++){vec3 q=p+vec3(.25*sin(float(i)*2.4),1.,.25*cos(float(i)*2.4))*(1.+float(i)*2.);if(q.y<G.y)b+=S(s,q).b*2.;}o=vec4(exp(-a*h*uSm*.55),exp(-b*h*uSm*.35),0.,1.);}`);
  const f=this.m.fin.uniforms,v=this.m.vel.uniforms;f.uCo.value=0;f.uC={value:new THREE.Vector4(.3,par('pcool',.03),0,0)};v.uB.value=par('pub',38);v.uHi.value=par('phi',0);v.uWt.value=par('pwt',0);f.uC0={value:par('pc0',.03)};v.uR.value=par('proll',0);v.uMid.value.set(0,0,0,0);v.e.value=.5}
 step(dt,wind){super.step(dt,wind);const{R,v,s,nest,lit,fine}=this,ac=R.autoClear;R.autoClear=false;this.to(this.set(nest,{a:v[0],b:fine.v[0]}),v[1]);v.reverse();this.to(this.set(nest,{a:s[0],b:fine.s[0]}),s[3]);const a=s[0];s[0]=s[3];s[3]=a;this.to(this.set(lit,{s:s[0]}),this.lt);R.autoClear=ac}
}
// rays by day: fire and smoke of the fine grid, smoke of the coarse one around it
export const LOOKDAY=LOOK+G2+`uniform sampler2D uS2,uV2,uLt;uniform vec3 uSunD,uSunC,uSkyC,uAlb;uniform float uSd,uBil,uAc2,uPf2,uPa,uPb;
float gas2(vec3 w,vec3 c){vec3 v=S2(uV2,c).xyz;c-=v*uAc2/h2;float b=S2(uS2,c).b;if(b<.004)return 0.;const float P=1.7;float t=uTime/P+.5*sin(w.x*.21+w.y*.08)+.5*sin(w.z*.23-w.y*.09+1.),a0=fract(t),a1=fract(t+.5),k=abs(1.-2.*a0);vec3 q=w*.42,vv=v*.42*P,o0=vec3(floor(t)*.37,floor(t)*.61,0.),o1=vec3(floor(t+.5)*.41+.2,0.,floor(t+.5)*.53);
 float n=mix(nn(q-vv*(a0-.5)+o0).x,nn(q-vv*(a1-.5)+o1).x,k)-.5;n/=sqrt(k*k+(1.-k)*(1.-k));float d=S2(uS2,c+vec3(n,-n,-n)*.9).b;float f=uPf2*smoothstep(uPa,uPb,w.y);if(f>0.){/* high up the smoke is torn apart and thins out */float m=nn(w*.085-vec3(.02*uTime,.05*uTime,0.)).x-.5;n=n*(1.+.9*f)+m*1.5*f;d*=1.-.72*f;return max(0.,d*(1.+n*uBil)-.03*(.5-n)-f*.055*(.75-1.6*n));}return max(0.,d*(1.+n*uBil)-.03*(.5-n));}
vec4 marchDay(vec3 ro,vec3 rd,float far,float j){vec3 B=G*h,L=min2-uMin,B2=G2*h2,iv=1./rd,a=(L-ro)*iv,b=(L+B2-ro)*iv,lo=min(a,b),hi=max(a,b);float t0=max(0.,max(lo.x,max(lo.y,lo.z))),t1=min(far,min(hi.x,min(hi.y,hi.z)));if(t1<=t0)return vec4(0.);
 float tr=1.,sh=far<t1+.01&&ro.y+rd.y*far>-uMin.y+.25?uSee:1.,t=t0+j*.9;vec3 c=vec3(0.);float ph=.55+.9*pow(.5+.5*dot(normalize(rd),uSunD),6.);
 for(int i=0;i<230;i++){if(t>=t1||tr<.015)break;vec3 p=ro+rd*t;float m=min(min(min(p.x,B.x-p.x),min(p.z,B.z-p.z)),B.y-p.y),kF=smoothstep(.2,3.,m),n=0.;vec2 g=vec2(0.);vec3 c2=(p-L)/h2;float ds=m>-1.?uSt:clamp(-m*.5,uSt*1.5,1.05);
  if(kF>0.)g=gas(p,n);if(kF<1.)g=vec2(g.x*kF,mix(gas2(p,c2),g.y,kF));if(g.x+g.y<.012){t+=ds*1.7;continue;}
  float e=smoothstep(.09,.34,g.x)*kF,kf=e*(.25+1.1*smoothstep(.2,1.3,g.x))*uDk*sh,ks=g.y*uSd*(1.-.85*e)*mix(1.,sh,.6*kF),k=kf+ks;if(k>.001){float A=1.-exp(-k*ds);vec3 sm=vec3(0.);if(ks>.004){vec2 l=S2(uLt,c2).rg;sm=uSunC*l.r*ph+uSkyC*(.22+.78*l.g);sm*=.75+.7*clamp(n+.3,0.,1.);for(int q=0;q<6;q++){vec3 d=fL[q].xyz-uMin-p;sm+=fC[q]*fL[q].w/(dot(d,d)+14.)*uGain*1.4;}sm*=uAlb;}
   vec3 col=(hue(g.x*uHs+n*uHn+uHu-.013*max(0.,p.y-uUp-9.))*uGain*kf+sm*ks)/k;c+=tr*A*col;tr*=1.-A;}t+=ds;}
 return vec4(c,1.-tr);}
`;
