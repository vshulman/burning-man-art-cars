// Cars get dusty from driving, muddy after the rain, and the rain washes the dust off. Four numbers per car and a few sums in the
// shader the cars already have: no new pictures, no extra drawing, no memory. At 0 the shader skips it.
import * as THREE from 'three';
const q=new URLSearchParams(location.search).get('wear'),U={};
// x: dust 0-1, y: mud 0-1, z: how wet that mud still is 0-1, w: middle of the car to its wheels, for the splashes behind them
export const wear={off:q=='0',max:.7,dust:900,mud:110,flake:700,dry:25,
 of(c){const k=c&&c.id||'-';return U[k]||(U[k]={value:new THREE.Vector4(q=='dust'||q=='all'?.7:0,q=='mud'||q=='all'?1:0,0,(c&&c.wb||5)/2)})},
 set(id,x,y,z=1){const v=U[id]?.value;if(v){v.x=x;v.y=y;v.z=z}},
 // cars: [{id, v}], wet: how soaked the playa is, air: how much dust is in the air (0 calm to 1 storm)
 step(cars,dt,wet,air){if(this.off||!(dt>0))return;for(const c of cars){const u=U[c.id];if(!u)continue;const p=u.value,m=Math.abs(c.v||0)*dt;
  if(wet>.3){p.x*=Math.exp(-dt*wet/14);p.y+=(1-p.y)*(1-Math.exp(-m*wet/this.mud));if(p.y>.001)p.z+=(1-p.z)*Math.min(1,dt*.7)}
  else{p.x+=Math.max(0,this.max-p.x)*(1-Math.exp(-m*(1+air*2)/this.dust-air*dt/150));p.y*=Math.exp(-m*(1-.8*p.z)/this.flake);if(p.y<.004)p.y=0;p.z=Math.max(0,p.z-dt/this.dry)}}}};
// lumps of clay. Worked out, not read from the noise picture, whose repeats show along the side of a long car. Whole-number hash: the usual fract one tears on real graphics cards
export const wearFn=`float clodH(ivec2 i){uvec2 q=uvec2(i)*uvec2(1597334673u,3812015801u);uint n=(q.x^q.y)*1597334673u;return float((n^(n>>15))&65535u)/65535.;}
float clod(vec2 p){vec2 i=floor(p),f=p-i;f=f*f*(3.-2.*f);ivec2 j=ivec2(i);return mix(mix(clodH(j),clodH(j+ivec2(1,0)),f.x),mix(clodH(j+ivec2(0,1)),clodH(j+ivec2(1,1)),f.x),f.y);}`;
// inside the block that already puts the standing dust on a car: on (normal), nz (noise), vO (place on the car) and vEP (turns with the wheel) are there
export const wearGLSL=(glass,far)=>`
  if(uWr.x>.002){float rg=clod(vEP.xy*3.1+vEP.z*vec2(2.3,1.7))*.45+clod(vEP.xy*10.7-vEP.z*vec2(7.9,9.1))*.30+nz*.35,cv=1.-smoothstep(.30,.85,max(vEC.r,max(vEC.g,vEC.b))),up=smoothstep(.15,.95,on.y),w;
   if(uWw>0.){float r=length(vEP.xy)/uWw;w=uWm*(.34+.34*smoothstep(.95,.55,r)+.35*cv)*(.35+1.25*rg);}
   else{float lo=1.-smoothstep(0.,min(3.4,.8+.75*uWr.w),vO.y+(rg-.5)*1.5),a=.10+.55*up+.50*lo+.34*cv*(.4+.6*lo),mt=metalnessFactor*(1.-.7*up);w=uWm*a*smoothstep(.22+.14*mt,.80,rg+a*.16);w*=1.-mt*(.66-.34*smoothstep(.60,.98,cv))*(1.25-.5*smoothstep(.25,.65,roughnessFactor));w*=mix(1.,.55+.9*rg,mt);}
   w=min(uWr.x*w*1.3,.52);
   diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.43,.365,.285)*(.78+.40*rg),w);roughnessFactor=mix(roughnessFactor,.95,w);metalnessFactor*=1.-w*.9;${glass?'diffuseColor.a=mix(diffuseColor.a,.55,w*.8);':''}}
  if(uWr.y>.002){vec2 mp=vEP.xy+vEP.z*vec2(.63,.37);float k1=texture2D(uNz,mp*1.3).r,k2=clod(mp*13.+k1*3.)*.62+clod(mp*31.+nz*5.)*.38,k=k1*.26+k2*.62+nz*.12,c;
   if(uWw>0.){float r=length(vEP.xy)/uWw;c=uWr.y*(.40+.80*smoothstep(.42,.95,r));}
   else{float b=abs(abs(vO.x+.35)-uWr.w),h=(.26+.55*exp(-b*b*1.3))*(.42+.15*uWr.w);c=uWr.y*min(1.,uWm*1.6)*(1.22*exp(-max(vO.y-.25,0.)*max(vO.y-.25,0.)/(h*h)))*(on.y>.7?.5:1.);}
   float e=.80-c*.66,sf=uWw>0.?0.:.17,w=smoothstep(e-.07-sf,e+.13+sf,k)*smoothstep(.0,.12,c),film=min(.6,c*.75)*(1.-w);
   vec3 mc=mix(vec3(.34,.29,.222),vec3(.175,.142,.104),uWr.z);diffuseColor.rgb=mix(diffuseColor.rgb,mc*1.1,film);diffuseColor.rgb=mix(diffuseColor.rgb,mc*(.55+.85*k2),w*.97);
   roughnessFactor=mix(roughnessFactor,mix(.97,.64,uWr.z),max(w,film));metalnessFactor*=1.-max(w,film);${far?'':'gMud=uWw>0.?w*(.5+.5*k2):w*.25;'}}`;
// thickness: the clay stands off the tyre, so its edges catch light
export const wearBump=`if(uWr.y>.002){vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),a=cross(sy,normal),b=cross(normal,sx);float dt_=dot(sx,a);vec3 g=sign(dt_)*(dFdx(gMud)*a+dFdy(gMud)*b)*.018;normal=normalize(abs(dt_)*normal-g);}`;
