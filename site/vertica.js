// VERTICA: a three-sided needle of mirror steel, 12 metres high, with 81 rows of five milky windows on each side.
// Everything is worked out in the shader, there is no model to load. The steel sheets are slightly wavy, so the sun comes back from them as
// small blinding points close by and as burning gold clumps far away, and both wander as you drive past.
import * as THREE from 'three';
import {shared,FOG} from './sky.js';
export const H=12,SIDE=2.7;const AP=SIDE*.288675,LEAN=Math.atan2(AP,H);
// the steel, shared by the tower and by the light it throws on the ground. p: metres across and up on a face
const STEEL=`
const float H=${H}.,SIDE=${SIDE},CL=${Math.cos(LEAN).toFixed(6)},SL=${Math.sin(LEAN).toFixed(6)};
uniform vec3 uS,uE;uniform vec2 uRot;
vec3 rotW(vec3 v){return vec3(v.x*uRot.x+v.z*uRot.y,v.y,-v.x*uRot.y+v.z*uRot.x);}
vec3 rotL(vec3 v){return vec3(v.x*uRot.x-v.z*uRot.y,v.y,v.x*uRot.y+v.z*uRot.x);}
void face(float f,out vec3 N,out vec3 T,out vec3 B){float a=f*2.0943951;vec2 o=vec2(sin(a),cos(a));N=vec3(o.x*CL,SL,o.y*CL);T=vec3(o.y,0.,-o.x);B=vec3(-o.x*SL,CL,-o.y*SL);}
float h11(float n){return fract(sin(n*91.345)*47453.5453);}
// how much of a stretch of length f around t is window. d: part of a cell that is window, n: number of cells
float cum(float t,float d,float n){t=clamp(t,0.,n);float i=floor(t);return i*d+min(t-i,d);}
float cov(float t,float f,float d,float n){f=max(f,1e-3);return clamp((cum(t+f*.5,d,n)-cum(t-f*.5,d,n))/f,0.,1.);}
// three sections with their own row pitch, measured on a photo taken straight on. u=-log(1-height)
vec3 rows(float u){return u<.487?vec3(.0253,.0360,13.):u<1.1255?vec3(.4917,.0304,21.):vec3(1.1297,.0350,47.);}
float sect(float u){return u<.487?0.:u<1.1255?1.:2.;}
float win(vec2 p,vec2 f,out vec4 c){float v=clamp(p.y/H,0.,.9995),w=SIDE*(1.-v),u=-log(1.-v);vec3 r=rows(u);c=vec4((p.x/w+.4255)/.1825,(u-r.x)/r.y,w,r.y*H*(1.-v));
 return cov(c.x,f.x/(w*.1825),.663,5.)*cov(c.y,f.y/c.w,.685,r.z);}
// slope of the sheet. What is too fine for a pixel comes back as roughness in s2
vec2 warp(vec2 p,float k,vec2 f,inout vec2 s2,out float curv){float v=clamp(p.y/H,0.,.999),u=-log(1.-v),j=sect(u)+k*3.;vec2 g=vec2((h11(j+1.)-.5)*.055,mix(-.036,.016,sect(u)*.5)+(h11(j+7.)-.5)*.02);curv=0.;
 float am=.80+.9*exp(-p.y*.9);p+=.22*sin(p.yx*vec2(1.7,2.3)+j);
 for(int i=0;i<10;i++){float n=float(i),q=n/9.,a=i<6?1.5708+(h11(n*3.1+j*.37)-.5)*1.5:h11(n*3.1+j*.37)*6.2832,L=mix(2.9,.17,sqrt(q))*(.8+.4*h11(n+j)),m=am*mix(.0245,.0085,q)*(i<6?1.4:1.);vec2 d=vec2(cos(a),sin(a)),K=d*6.2832/L;
  float e=exp(-.11*dot(K*K,f*f)),ph=dot(K,p)+h11(n*7.7+j)*6.2832;g+=d*(m*e*cos(ph));curv-=m*6.2832/L*sin(ph)*e;s2+=d*d*(.5*m*m*(1.-e*e));}
 return g;}
`;
const LIGHTS=`
// the lamps inside. Red for most of the night, then blue and white climbing to the tip (both on photos). The order and the speed are made up
vec3 lampC(float y,float t){float c=fract(t/64.),b=smoothstep(.62,.66,c)*smoothstep(1.,.96,c),h=y/12.;
 float pr=.70+.30*sin(t*.9-h*5.),pb=.62+.38*sin(t*1.5-h*7.);vec3 r=vec3(1.,.010,.085)*pr;
 vec3 w=mix(vec3(.62,.60,1.),vec3(.06,.07,1.),smoothstep(.25,.95,h+.18*sin(t*.5)))*pb;return mix(r,w,b);}
`;
export class Vertica{
 constructor(A,P){this.A=A;this.P=P;const cs=Math.cos(P.r),sn=Math.sin(P.r);
  const u=this.u={uS:{value:new THREE.Vector3(0,1,0)},uE:{value:new THREE.Color()},uRot:{value:new THREE.Vector2(cs,sn)},uOn:{value:0},uTime:shared.uTime,uG:{value:A.tG},uGr:{value:A.gcol},tSky:shared.tSky,uFog:shared.uFog,uGlow:shared.uGlow,uOut:{value:0},uAt:{value:new THREE.Vector2(P.x,P.z)},uCap:{value:140}};
  const p=[],q=[],ix=[],add=(a,b)=>{p.push(...a);q.push(...b);return p.length/3-1};
  for(let f=0;f<3;f++){const a=f*Math.PI*2/3,o=[Math.sin(a),Math.cos(a)],t=[o[1],-o[0]],h=SIDE/2,c=s=>[o[0]*AP+t[0]*s,0,o[1]*AP+t[1]*s];ix.push(add(c(-h),[-h,0,f]),add(c(h),[h,0,f]),add([0,H,0],[0,H,f]))}
  // the rod on the tip and the three small lamps on stakes around the foot. q.z: 3 steel, 4 black, 5 lamp glass
  const rod=(a,b,r0,r1,k,n=7)=>{const A=new THREE.Vector3(...a),B=new THREE.Vector3(...b),D=B.clone().sub(A).normalize(),X=new THREE.Vector3(0,1,.1).cross(D).normalize(),Y=D.clone().cross(X),b0=p.length/3;for(let i=0;i<=n;i++)for(const[C,r]of[[A,r0],[B,r1]]){const w=i/n*6.2832,v=C.clone().addScaledVector(X,Math.cos(w)*r).addScaledVector(Y,Math.sin(w)*r);add(v.toArray(),[Math.cos(w),Math.sin(w),k])}for(let i=0;i<n;i++){const c=b0+i*2;ix.push(c,c+2,c+1,c+1,c+2,c+3)}const e=add(B.toArray(),[0,0,k]);for(let i=0;i<n;i++)ix.push(b0+i*2+1,b0+i*2+3,e)};
  rod([0,H-.12,0],[0,H+.42,0],.011,.004,3);
  for(let i=0;i<3;i++){const a=(i+.5)*Math.PI*2/3+.12,x=Math.sin(a),z=Math.cos(a),R=2.55,d=[-x*.87,.5,-z*.87],at=(r,y)=>[x*r,y,z*r];rod(at(R,-.02),at(R,.24),.011,.011,4,5);const h=at(R,.27);rod(h.map((v,j)=>v-d[j]*.05),h.map((v,j)=>v+d[j]*.065),.034,.05,4,9);rod(h.map((v,j)=>v+d[j]*.06),h.map((v,j)=>v+d[j]*.067),.042,.042,5,9);rod(at(R+.09,.30),at(R+.1,.315),.075,.075,4,4)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('q',new THREE.Float32BufferAttribute(q,3));g.setIndex(ix);g.computeVertexNormals();g.computeBoundingSphere();
  const m=new THREE.ShaderMaterial({name:'vertica',side:THREE.DoubleSide,toneMapped:false,uniforms:u,
   vertexShader:'attribute vec3 q;varying vec3 vQ,vW,vM;void main(){vQ=q;vM=mat3(modelMatrix)*normal;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
   fragmentShader:`varying vec3 vQ,vW,vM;uniform float uOn,uTime,uOut,uCap;uniform sampler2D uG;uniform vec3 uGr;uniform vec2 uAt;${FOG}${STEEL}${LIGHTS}
// what the mirror sees: the playa with its dust, the hills, the sky
vec3 seen(vec3 o,vec3 d){
 float az=atan(d.z,d.x),hill=.030+.016*sin(az*3.+1.)+.010*sin(az*7.+2.)+.006*sin(az*17.)+.003*sin(az*41.);
 vec3 far=d*6000.;vec3 sky=skyAt(d),hl=mix(uGr*vec3(.55,.55,.68),fogCol(far),.45);vec3 c=mix(hl,sky,smoothstep(-.0015,.0015,d.y-hill));
 if(d.y<0.){float t=-o.y/d.y;vec2 g=o.xz+d.xz*t;float n=texture2D(uG,g*.045).g,n2=texture2D(uG,g*.31).g,n3=texture2D(uG,g*1.3).g;vec2 l=g-uAt;
  vec3 a=uGr*(.52+.34*n+.36*n2+.26*n3)*(1.-.45*exp(-dot(l,l)*.22));a+=vec3(.44,.35,.27)*lampC(1.5,uTime)*uOn*.30/(1.+dot(l,l)*.35);
  vec3 fv=d*t;c=mix(a,fogCol(fv),fogAmt(fv));}
 return c;}
void main(){vec3 L=vW-cameraPosition,V=-normalize(L),c;
 if(vQ.z>2.5){vec3 n=normalize(vM);if(dot(n,V)<0.)n=-n;vec3 al=vQ.z<3.5?vec3(.5):vec3(.03);c=al*(uE*max(dot(n,uS),0.)*.318+.6*skyAt(normalize(n+vec3(0.,1.1,0.)))+.3*uGr);if(vQ.z>4.5)c+=vec3(1.,.93,.80)*2.6*uOn+.1*skyAt(reflect(-V,n));}
 else{float f=floor(vQ.z+.5),y=vQ.y;vec3 N,T,B;face(f,N,T,B);vec3 v=rotL(V),s=rotL(uS);vec2 p=vQ.xy,fp=max(fwidth(p),vec2(1e-4));vec4 cc;float w=win(p,fp,cc),dist=length(L),near=1.-smoothstep(10.,26.,dist);
  float h=y/H,ww=cc.z,u=-log(max(1e-4,1.-h));bool fr=gl_FrontFacing;
  // the steel sheet
  vec2 s2=vec2(1.1e-5);float cv;vec2 g=warp(p,f,fp,s2,cv);
  vec3 n=normalize(N-T*g.x-B*g.y),r=reflect(-v,n);if(dot(r,N)<.01)r=normalize(r+N*(.02-dot(r,N)));vec3 rw=rotW(r);
  float nv=max(dot(n,v),0.),ns=max(dot(N,s),0.);
  vec3 mir=seen(vW,rw)*mix(vec3(.55,.555,.565),vec3(.95),pow(1.-nv,5.));
  // the sun in it
  vec3 hv=normalize(v+s);vec2 sl=vec2(dot(hv,T),dot(hv,B))/max(dot(hv,N),.05)+g;float D=ns>0.&&dot(v,N)>0.?exp(-.5*dot(sl*sl,1./s2))/(6.2832*sqrt(s2.x*s2.y)):0.;
  float gl=.62*.25*D;
  // dust: a film everywhere, thick at the foot where rain and boots splash it, wiped in places
  float n1=texture2D(uG,p*vec2(.9,.16)+f*.31).g,n2=texture2D(uG,p*.7+f*.57).g,du=clamp(.012+.085*smoothstep(.48,.85,n1)+(.55*exp(-y*3.2)+.16*exp(-y*.7))*(.35+n2),0.,.8);
  vec3 amb=.50*skyAt(normalize(rotW(N)*.7+vec3(0.,.75,0.)))+.30*uGr/.318*.318,sun=uE*ns*.318,dust=vec3(.52,.44,.34)*(sun+amb);
  mir=mix(mir,dust,du);gl*=1.-du*.8;
  // seams between the three sections, the folded corners, the door
  float e1=min(abs(u-.487),abs(u-1.1255))*H*(1.-h),ed=ww*.5-abs(p.x),ln=clamp(.007/(fp.y+.007),0.,1.)*(1.-smoothstep(.0035,.0035+fp.y,e1));ln=max(ln,.5*clamp(.005/(fp.x+.005),0.,1.)*(1.-smoothstep(.003,.003+fp.x,ed)));
  if(f>1.5&&y<1.1){vec2 q=abs(p-vec2(.02,.50))-vec2(.80,.455);float d=abs(max(q.x,q.y)),fw=max(fp.x,fp.y);ln=max(ln,clamp(.009/(fw+.009),0.,1.)*(1.-smoothstep(.004,.004+fw,d)));vec2 k=abs(p-vec2(.735,.50))-vec2(.012,.05);ln=max(ln,.8*(1.-smoothstep(0.,.004+fw,max(k.x,k.y))));}
  mir*=1.-.9*ln;gl*=1.-ln;
  // the milky sheets behind the openings, 2 cm back: the cut edge of the steel shows on one side
  float ap=.28868*ww;vec3 vt=vec3(dot(v,T),dot(v,B),max(dot(v,N),.12));
  vec2 rc=p-vt.xy/vt.z*.022;vec4 c2;float w2=near>0.?win(rc,fp,c2):w,rim=near*w*(1.-w2);
  float id=floor(cc.x)+floor(cc.y)*5.+sect(u)*71.+f*400.,hh=h11(id);
  // behind them: the ladder in the middle, blurred by the milk
  vec2 q=p-vt.xy/vt.z*ap*.9;float lad=exp(-pow((abs(q.x)-.20)*9.,2.))*.5+.28*exp(-pow((fract(q.y/.3)-.5)*3.6,2.))*smoothstep(.26,.14,abs(q.x));lad*=near*step(y,10.);
  vec3 al=vec3(.70,.69,.66)*(.88+.16*hh)*(1.-.18*n2);al=mix(al,vec3(.52,.44,.34),clamp(du*1.5+.06,0.,.7));
  float back=max(-dot(N,s),0.),top=uE.g>0.?.05:0.;
  vec3 win_=al*(sun*.80+amb)+uE*vec3(1.,.80,.50)*(back*.17*(.75+.5*hh)+.012)*(1.-.55*lad);win_*=1.-.10*lad;
  // its surface is flat and a little glossy, so a low sun lies on it too
  vec2 sg=s2+vec2(.0032);float Dg=exp(-.5*dot(sl*sl,1./sg))/(6.2832*sqrt(sg.x*sg.y))*step(.0001,ns);float fz=.04+.96*pow(1.-clamp(dot(v,N),0.,1.),5.);win_=mix(win_,skyAt(rotW(reflect(-v,N))*vec3(1.,sign(rw.y)*.5+.5,1.)),fz*.55);float gw=.055*.25*Dg*(1.-du);
  // lit from inside
  if(uOn>.002){float on=uOn;vec3 lc=lampC(y,uTime);float hot=0.;for(int i=0;i<5;i++){float k=float(i);vec2 d=q-vec2((h11(k+f*9.)-.5)*.5*(1.-h),H*(.10+k*.155+.05*h11(k*3.)));hot+=exp(-dot(d,d)*mix(5.,22.,h));}
   float lv=(.72+.28*hh)*(.80+.35*smoothstep(ap*2.,0.,abs(q.x)))*(1.-.5*lad);win_*=mix(1.,.5,on);win_+=(lc*1.25*lv+(lc*.9+vec3(.9,.34,.06)*.55)*hot*1.2)*on*(1.-.35*du);mir+=lc*.02*on;}
  win_=mix(win_,win_*.10,rim*.9);
  float tot=mix(gl,gw,w);c=mix(mir,win_,w);vec3 sunL=uE*mix(vec3(1.,.90,.72),vec3(1.,.72,.34),smoothstep(.42,.74,uE.g/max(uE.r,1e-4)))*tot;float mx=max(sunL.r,max(sunL.g,sunL.b)),cap=uCap*(1.+dist*dist/2500.);if(mx>0.)c+=sunL*(cap/(cap+mx));}
 c=mix(max(c,vec3(0.)),fogCol(L),fogAmt(L));
 gl_FragColor=vec4(c,1.);if(uOut>0.)gl_FragColor.a=clamp(1.-uOut+(fract(52.9829*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))))-.5)*.3,0.,1.);}`});
  m.uOut=u.uOut;const o=this.mesh=new THREE.Mesh(g,m);o.name='vertica';P.far.add(o);o.castShadow=true;
  // there is only one version of it, near and far
  Object.defineProperty(P.far,'visible',{get:()=>true,set(){}});
  // the light it throws back on the dust when the sun is high: bright nets with the windows missing (aerial photo). Brightens the ground that is there
  const gd=this.net=new THREE.Mesh(new THREE.PlaneGeometry(60,60).rotateX(-Math.PI/2),new THREE.ShaderMaterial({name:'vertica-net',transparent:true,depthWrite:false,toneMapped:false,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4,blending:THREE.CustomBlending,blendSrc:THREE.DstColorFactor,blendDst:THREE.OneFactor,uniforms:u,
   vertexShader:'varying vec3 vP,vW;void main(){vP=position;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
   fragmentShader:`varying vec3 vP,vW;uniform vec3 uGr;${FOG}${STEEL}
void main(){vec3 s=rotL(uS),p=vec3(vP.x,0.,vP.z);float k=0.;float fw=length(fwidth(vP.xz));
 for(int i=0;i<3;i++){vec3 N,T,B;face(float(i),N,T,B);float ns=dot(N,s);if(ns<.05)continue;vec3 r=reflect(-s,N);if(r.y>-.04)continue;
  float t=dot(p-vec3(0.,H,0.),N)/ns;if(t<0.)continue;vec3 q=p-r*t;vec2 a=vec2(dot(q,T),q.y/CL);if(a.y<-1.||a.y>H+1.)continue;
  float cv;vec2 s2=vec2(0.),bl=vec2(.012*t+fw);vec2 g=warp(a,float(i),bl*.7,s2,cv);a+=g*2.*t*vec2(1.,1.);vec4 c;float w=win(a,bl,c),e=smoothstep(0.,bl.x,c.z*.5-abs(a.x))*smoothstep(0.,bl.x+.01,a.y)*step(a.y,H);
  k+=e*(1.-w)*.60*(-r.y)/max(s.y,.06)*clamp(1./max(abs(1.+2.*t*cv),.16),.35,5.)*.8;}
 vec3 L=vW-cameraPosition;k*=smoothstep(30.,24.,length(vP.xz))*(1.-fogAmt(L));gl_FragColor=vec4(vec3(k)*vec3(1.,.98,.94),1.);}`}));
  gd.position.y=.02;gd.name='fx';gd.renderOrder=1;P.G.add(gd);
  // after dark its colour lies on the dust around it. Goes into the page's own picture of light on the ground
  const gw=this.glow=new THREE.Mesh(new THREE.PlaneGeometry(36,36),new THREE.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,toneMapped:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,uniforms:{...u,uC:A.gl.u.uC},vertexShader:'uniform vec2 uC,uAt,uRot;varying vec2 v;void main(){v=position.xy;gl_Position=vec4((uAt+vec2(v.x*uRot.x+v.y*uRot.y,v.y*uRot.x-v.x*uRot.y)-uC)/75.,0.,1.);}',
   fragmentShader:`varying vec2 v;uniform float uOn,uTime;${LIGHTS}void main(){float d=-9.;for(int i=0;i<3;i++){float a=float(i)*2.0943951;d=max(d,dot(v,vec2(sin(a),cos(a)))-${AP.toFixed(4)});}d=max(d,.0);vec3 c=lampC(1.2,uTime)*.34/(1.+d*d*.55)+lampC(4.5,uTime)*.13/(1.+d*d*.07);gl_FragColor=vec4(c*uOn*smoothstep(18.,7.,length(v)),1.);}`}));
  gw.frustumCulled=false;gw.visible=false;A.gl.s.add(gw)}
 tick(t,cam,nt){const u=this.u,k=this.A.key,P=this.P;u.uS.value.copy(k.userData);u.uE.value.copy(k.color).multiplyScalar(k.intensity*(nt>.9?.35:1));const fd=Math.hypot(cam.position.x-P.x,cam.position.z-P.z);this.glow.visible=u.uOn.value>.01&&fd<110;this.net.visible=nt<.5&&k.userData.y>.12&&fd<160;
  // it is lit from sunset on. The colour it gives the dust around it
  const y=Math.min(1,Math.max(0,(.015-shared.uSunDir.value.y)/.065));u.uOn.value=y*y*(3-2*y);if(nt>.01&&P.pl&&P.pl[0]){const c=t/64%1,ss=(a,b)=>{const x=Math.min(1,Math.max(0,(c-a)/(b-a)));return x*x*(3-2*x)},b=ss(.62,.66)*ss(1,.96),p=.7+.3*Math.sin(t*.9-1),q=.62+.38*Math.sin(t*1.5-1.5);P.pl[0][0][4].setRGB(1.5*p*(1-b)+.5*q*b,.03*p*(1-b)+.5*q*b,.07*p*(1-b)+1.5*q*b)}}
}
