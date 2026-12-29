// Lucy EsCarGo: the rainbow shell, its net, the colour-shifting film on her body, and the light the shell throws around her.
// Four light programs, each taken from photos of the car: rainbow panels (2023), red heart to blue hem (2018), a running spiral (2022), red meeting blue (2024).
import * as THREE from 'three';
export const uLC={value:new THREE.Vector4(0,1,0,0)};
export const LUCY_DEFS=`uniform vec4 uLC;vec3 lh(float h){return clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);}
vec3 lp(float k,float a,float v,vec3 p,float t){float r=length(vec2(p.x+3.9,p.y-3.25));
 if(k<.5){float q=floor(a*7.),h=a*.86+.07*sin(q*2.4)+v*.22-t*.045;return mix(lh(h),vec3(1.,.93,.80),.34*smoothstep(.35,1.,sin(a*5.3-t*.21)));}
 if(k<1.5){float d=clamp(.17*r+.19*(3.25-p.y)+.05*sin(p.x*1.7+t*.8),0.,1.);return lh(.68*d)*mix(1.,.30,smoothstep(3.3,5.2,p.y));}
 if(k<2.5){float w=a<1.?smoothstep(.17,.10,v):smoothstep(.20,.28,v);w=max(w,step(2.9,a));return lh(mix(.86,.38,smoothstep(2.7,.7,a)))*(w*(.62+.38*sin(a*19.+t*4.))+.035);}
 float m=smoothstep(-1.3,1.3,p.x+3.9+1.5*sin(t*.27)+.5*sin(p.y*1.3+t*.5));vec3 c=mix(vec3(1.,.02,.10),mix(vec3(.05,.12,1.),vec3(.42,.08,1.),.5+.5*sin(p.y*1.8-t*.6)),m);return mix(vec3(1.,.42,.04),c,smoothstep(.25,.75,r));}
vec3 lc(vec2 uv,vec3 p,float t){float a=uv.x*4.6-.2;vec3 c=mix(lp(uLC.x,a,uv.y,p,t),lp(uLC.y,a,uv.y,p,t),uLC.z);return c*c;}
`;
export const LUCY_GLOW={
 lucyled:`vec3 c=lc(vEU,vEP,uTime);float nt=smoothstep(0.,.3,emissiveK);diffuseColor.rgb*=mix(1.,.3,nt);e=c*emissiveK*(1.+uBeat*.55);`,
 // the wire net between the tubes: fine mesh up close, a faint veil that catches the lights from further away
 lucynet:`vec3 an=abs(vON);vec2 g=(an.z>.62?vEP.xy:an.y>.55?vEP.xz:vEP.zy)*30.;vec2 fw=fwidth(g),l=smoothstep(.10+fw,.04*(1.-min(fw,1.)),abs(fract(g)-.5));float near=1.-smoothstep(.25,.7,max(fw.x,fw.y));diffuseColor.a=mix(.075,max(l.x,l.y)*.42,near);e=lc(vEU,vEP,uTime)*emissiveK*.30;`};
export const LUCY_DUST={lucyskin:.30,lucytube:.35,lucyled:0,lucynet:0,blue:.5};
export const LUCY_EMIT={lucyled:1,lucynet:1};
export function lucyMat(m,nm){if(nm=='lucynet'){m.transparent=true;m.depthWrite=false;m.side=THREE.DoubleSide;m.forceSinglePass=true;m.vertexColors=false;m.userData.noCast=true;m.emissive.set(1,1,1)}
 if(nm=='lucyled'){m.vertexColors=false;m.userData.noCast=true;m.emissive.set(1,1,1)}
 if(nm=='lucyskin'){m.side=THREE.DoubleSide;m.normalScale.setScalar(.55)}}
// colour-shifting film: each sheet runs from violet blue through teal to green with the angle you see it at; the vertex tint carries shade (red) and how worn and grey it is (green)
export const lucySkin=f=>f.replace('#include <color_fragment>','diffuseColor.rgb=vec3(0.);').replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
{float dd=clamp(1.-metalnessFactor/metalness,0.,1.);float ao=vEC.r,fi=clamp(2.*(1.-vEC.g/max(vEC.r,.01)),0.,1.),id=floor(vEU.x/4.),h=fract(sin(id*12.9898+4.1)*43758.5453),cv=abs(dot(normal,normalize(vViewPosition)));
 float w=.5+.5*sin(6.2832*(cv*.62+h*.52+.10*sin(vO.x*1.3+vO.y*2.1+h*9.)));vec3 c=mix(vec3(.025,.11,.60),mix(vec3(.015,.36,.64),vec3(.04,.62,.34),smoothstep(.26,.74,w)),smoothstep(.02,.42,w));
 c=mix(c,vec3(.36,.38,.46),fi*.72);diffuseColor.rgb+=c*ao*(1.-dd);metalnessFactor=mix(.86,.55,fi)*(1.-dd);roughnessFactor=mix(mix(.30,.46,fi),.95,dd);}`);
// ---- the same colours on the CPU, for the lamps and the glow on the dust
const cl=(x,a,b)=>Math.min(b,Math.max(a,x)),sm=(x,a,b)=>{const t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t)},hu=h=>[0,.667,.333].map(o=>cl(Math.abs((((h+o)%1+1)%1)*6-3)-1,0,1)),mx=(a,b,k)=>a.map((x,i)=>x+(b[i]-x)*k);
function prog(k,a,x,y,t){const r=Math.hypot(x+3.9,y-3.25);if(k==0)return mx(hu(a*.86+.055-t*.045),[1,.93,.8],.12);if(k==1)return hu(.68*cl(.17*r+.19*(3.25-y),0,1));if(k==2)return hu(.42+.44*sm(a,.7,2.7)).map(q=>q*.45);return mx([1,.02,.1],[.22,.1,1],sm(x+3.9+1.5*Math.sin(t*.27),-1.3,1.3))}
export const lucyAt=(a,x,y,t)=>{const u=uLC.value;return mx(prog(u.x,a,x,y,t),prog(u.y,a,x,y,t),u.z).map(q=>q*q*.94+.06)};
let k=0,m=0,hold=0,was=false;
// call once a frame. r: Lucy's rig, me: she is the car on show, press: the action button is down, L: the lamps to colour
export function lucyTick(dt,t,r,me,press,L){const u=uLC.value;hold+=dt;if(m<=0&&(hold>15||(me&&press&&!was))){m=.0001;hold=0}was=press;if(m>0){m+=dt/(press?.5:1.6);if(m>=1){k=(k+1)%4;m=0}}u.set(k,(k+1)%4,sm(m,0,1),0);
 const b=lucyAt(.72,-3.9,.9,t),f=lucyAt(.98,-1.6,2.2,t),bk=lucyAt(.52,-6.4,2.6,t),tp=lucyAt(.25,-3.9,5.6,t);r.und=b.map((x,i)=>x*.26+f[i]*.10+bk[i]*.10+.015);r.uKC.value.setRGB(...mx(b,f,.5));r.tint=b;if(me){const n=(l,c)=>l.color.setRGB(...c);n(L.neck,tp);n(L.a,mx(b,bk,.4));n(L.b,mx(b,f,.4));n(L.d,bk)}}
