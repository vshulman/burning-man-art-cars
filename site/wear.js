// Cars get dusty from driving, muddy after the rain, and the rain washes the dust off. Four numbers per car and a few sums in the
// shader the cars already have: no new pictures, no extra drawing, no memory. At 0 the shader skips it.
import * as THREE from 'three';
const q=new URLSearchParams(location.search).get('wear'),U={};
// x: dust 0-1, y: mud 0-1, z: how wet that mud still is 0-1, w: middle of the car to its wheels, for the splashes behind them
export const wear={wet:{value:0},off:q=='0',max:.7,dust:900,mud:110,flake:700,dry:25,
 of(c){const k=c&&c.id||'-';return U[k]||(U[k]={value:new THREE.Vector4(q=='dust'||q=='all'?.7:0,q=='mud'||q=='all'?1:0,0,(c&&c.wb||5)/2)})},
 set(id,x,y,z=1){const v=U[id]?.value;if(v){v.x=x;v.y=y;v.z=z}},
 // cars: [{id, v}], wet: how soaked the playa is, air: how much dust is in the air (0 calm to 1 storm)
 step(cars,dt,wet,air){this.wet.value=wet;if(this.off||!(dt>0))return;for(const c of cars){const u=U[c.id];if(!u)continue;const p=u.value,m=Math.abs(c.v||0)*dt;
  if(wet>.3){p.x*=Math.exp(-dt*wet/14);p.y+=(1-p.y)*(1-Math.exp(-m*wet/this.mud));if(p.y>.001)p.z+=(1-p.z)*Math.min(1,dt*.7)}
  else{p.x+=Math.max(0,this.max-p.x)*(1-Math.exp(-m*(1+air*2)/this.dust-air*dt/150));p.y*=Math.exp(-m*(1-.8*p.z)/this.flake);if(p.y<.004)p.y=0;p.z=Math.max(0,p.z-dt/this.dry)}}}};
// lumps of clay. Worked out, not read from the noise picture, whose repeats show along the side of a long car. Whole-number hash: the usual fract one tears on real graphics cards
export const wearFn=`float clodH(ivec2 i){uvec2 q=uvec2(i)*uvec2(1597334673u,3812015801u);uint n=(q.x^q.y)*1597334673u;return float((n^(n>>15))&65535u)/65535.;}
float clod(vec2 p){vec2 i=floor(p),f=p-i;f=f*f*(3.-2.*f);ivec2 j=ivec2(i);return mix(mix(clodH(j),clodH(j+ivec2(1,0)),f.x),mix(clodH(j+ivec2(0,1)),clodH(j+ivec2(1,1)),f.x),f.y);}
// clods: domed cells of every size. x: distance to the nearest middle, y: chance number of that cell. n: cells around the tire, so that the ring closes
vec2 cell(vec2 p,float n){vec2 i=floor(p),f=p-i;vec2 b=vec2(9.,0.);for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 o=vec2(x,y),c=i+o;if(n>0.)c.x=mod(c.x,n);uvec2 q=uvec2(ivec2(c)+4096)*uvec2(1597334673u,3812015801u);uint h=(q.x^q.y)*1597334673u;h^=h>>15;h*=2246822519u;h^=h>>13;
 vec2 d=o+vec2(float(h&255u),float((h>>8)&255u))/255.*.8+.1-f;float l=dot(d,d);if(l<b.x)b=vec2(l,float(h>>16)/65535.);}return vec2(sqrt(b.x),b.y);}`;
// inside the block that already puts the standing dust on a car: on (normal), nz (noise), vO (place on the car) and vEP (turns with the wheel) are there
export const wearGLSL=(glass,far)=>`
  if(uWr.x>.002){float rg=clod(vEP.xy*3.1+vEP.z*vec2(2.3,1.7))*.45+clod(vEP.xy*10.7-vEP.z*vec2(7.9,9.1))*.30+nz*.35,cv=1.-smoothstep(.30,.85,max(vEC.r,max(vEC.g,vEC.b))),up=smoothstep(.15,.95,on.y),w;
   if(uWw>0.){float r=length(vEP.xy)/uWw;w=uWm*(.34+.34*smoothstep(.95,.55,r)+.35*cv)*(.35+1.25*rg);}
   else{float lo=1.-smoothstep(0.,min(3.4,.8+.75*uWr.w),vO.y+(rg-.5)*1.5),a=.10+.55*up+.50*lo+.34*cv*(.4+.6*lo),mt=metalnessFactor*(1.-.7*up);w=uWm*a*smoothstep(.22+.14*mt,.80,rg+a*.16);w*=1.-mt*(.66-.34*smoothstep(.60,.98,cv))*(1.25-.5*smoothstep(.25,.65,roughnessFactor));w*=mix(1.,.55+.9*rg,mt);}
   w=min(uWr.x*w*1.3,.52);
   diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.43,.365,.285)*(.78+.40*rg),w);roughnessFactor=mix(roughnessFactor,.95,w);metalnessFactor*=1.-w*.9;${glass?'diffuseColor.a=mix(diffuseColor.a,.55,w*.8);':''}}
  if(uWr.y>.002){float wt=uWr.z,c,k,w,sp,film,rk=uWw>0.?smoothstep(.35,.10,max(diffuseColor.r,diffuseColor.b))*(1.-metalnessFactor):0.,cr=1.-smoothstep(.30,.85,max(vEC.r,max(vEC.g,vEC.b)));vec2 g1,g2,q,wv;float b=abs(abs(vO.x+.35)-uWr.w),h=(.26+.60*exp(-b*b*1.3))*(.42+.15*uWr.w),y=max(vO.y-.25,0.);c=uWw>0.?uWr.y:uWr.y*min(1.,uWm*1.6)*exp(-y*y/(h*h))*(on.y>.7?.5:1.);if(c>.012){vec3 mc=mix(vec3(.45,.385,.29),vec3(.235,.182,.112),wt);
   float R=length(vEP.xy),an=atan(vEP.y,vEP.x);vec2 mp=uWw>0.?vec2(abs(an)*uWw,abs(vEP.z)-R+9.):vEP.xy+vEP.z*vec2(.63,.37);wv=vec2(clod(mp*21.),clod(mp*21.+37.))-.5;float px=length(fwidth(vEP)),fn=1.-smoothstep(.006,.020,px);wv+=.5*vec2(clod(mp*63.),clod(mp*63.+71.))-.25;if(uWw>0.)wv*=min(1.,min(abs(an),3.1416-abs(an))*12.);
   if(uWw>0.){float r=R/uWw,n1=floor(uWw*50.),n2=floor(uWw*190.);q=vec2(an/6.28318+.5,(abs(vEP.z)-R)/(6.28318*uWw));
    g1=cell(q*n1+wv*.75,n1);g2=cell(q*n2+wv*1.5,n2);k=clamp((1.05-g1.x*1.05)*.50+(1.-mix(.5,g2.x,fn))*.30+(wv.x+wv.y)*.22+.06,0.,1.);
    w=smoothstep(-.010-px,.020+px,r-mix(1.05,.815,c)-(nz-.4)*.20-wv.x*.05+(k-.55)*.12);
    sp=c*.5*smoothstep(.48,.95,r);film=c*mix(.10+.55*cr,.50+.37*cr,1.-wt)*smoothstep(.20,.74,nz*1.15+wv.x*.5+.12*cr+.10*smoothstep(.6,.95,r));}
   else{    q=vec2(mp.x,mp.y*.75);g1=cell(q*13.+wv*.8,0.);g2=cell(q*58.+wv*1.2,0.);k=clamp((1.-g1.x)*.45+(1.-mix(.5,g2.x,fn))*.35+(wv.x+wv.y)*.2+.08,0.,1.);
    w=smoothstep(.0,.07,c-1.15+(k-.5)*.35+(nz-.4)*.5);sp=c*.8;film=c*mix(.55,.70,1.-wt)*smoothstep(.10,.62,nz+wv.x*.25+c*.25-.05);}
   float s1=step(g1.y,sp*.30)*smoothstep(-px*9.,.06+px*9.,.08+.22*fract(g1.y*37.)-g1.x),s2=step(g2.y,sp)*smoothstep(-px*35.,.14+px*35.,.10+.42*fract(g2.y*53.)*fract(g2.y*53.)-g2.x),s=max(s1,s2)*(1.-w);
   diffuseColor.rgb*=1.-.45*rk*wt*uWr.y;roughnessFactor=mix(roughnessFactor,.42,rk*wt*uWr.y*.8);
   diffuseColor.rgb=mix(diffuseColor.rgb,mc*mix(.85+.4*nz,.42+.55*nz,(1.-wt)*step(.5,uWw*9.)*(1.-cr)),film*(1.-w));diffuseColor.rgb=mix(diffuseColor.rgb,mc*mix(.95,.38+1.25*k*k+.35*wv.y,w),max(w,s*.9));
   float m=max(max(w,s),film);roughnessFactor=mix(roughnessFactor,mix(.97,.62+.35*wv.y,wt),m);metalnessFactor*=1.-m;${far?'':'gMud=w*(.20+k*1.1)+s*.05;'}}}
  // the clay the tire stands in is squeezed up its side, unevenly, so the line where it meets the ground is not straight
  if(uWw>0.&&uSnk>.01){float y=vFW.y-.08*uWw*uSnk,n=clod(vFW.xz*11.+y*5.),n2=clod(vFW.xz*34.-y*21.);if(y<.16){float w=uSnk*(1.-smoothstep(-.012,.012,y-uWw*(.02+.15*n*n+.05*n2)));diffuseColor.rgb=mix(diffuseColor.rgb*(1.-.35*uSnk*(1.-smoothstep(0.,.16,y))),vec3(.225,.180,.118)*(.65+.6*n2),w);roughnessFactor=mix(roughnessFactor,.55,w);metalnessFactor*=1.-w;${far?'':'gMud=mix(gMud,.5+.7*n2,w);'}}}`;
// thickness: the clay stands off the tyre, so its edges catch light
export const wearBump=`if(uWr.y>.002||uWw>0.&&uSnk>.01){vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),a=cross(sy,normal),b=cross(normal,sx);float dt_=dot(sx,a);vec3 g=sign(dt_)*(dFdx(gMud)*a+dFdy(gMud)*b)*.026;g*=abs(dt_)/(abs(dt_)+.7*length(g)+1e-12);normal=normalize(abs(dt_)*normal-g);}`;
// on wet ground the wheels sink in a little. The clay packs the gaps of the tread and stands off the tire, so its outline is lumpy. Whole lumps, the same at every corner that meets, so nothing tears open
export const wearVert=`if(uWw>0.&&uSnk>.01){mat3 M=mat3(modelMatrix);transformed+=vec3(0.,-.08*uWw*uSnk,0.)*M/dot(M[0],M[0]);}if(uWw>0.&&uWr.y>.01){float R=length(vEP.xy),r=R/uWw,t=smoothstep(.80,.93,r)*uWr.y;if(t>0.){float a=atan(vEP.y,vEP.x),l=sin(a*9.+vEP.z*7.)*.5+sin(a*23.+vEP.z*19.)*.3+sin(a*41.-vEP.z*31.)*.2;transformed.xy*=1.+t*(max(0.,1.-r)*.75*(.7+.3*l)+(.018+.022*l));}}`;
