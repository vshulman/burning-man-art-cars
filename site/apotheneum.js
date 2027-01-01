// The lights and nets of Apotheneum: 13,280 lights, each shining both ways, on four walls and a cylinder inside them.
// The blue rings with their jolt and shrink are measured from a video of the real piece. The other patterns follow photos and clips; their order and length are made up.
import * as THREE from 'three';
import {shared,SKYLOOK} from './sky.js';
import {prebuild} from './load.js';
const PU=.2286,PV=.222,Y0=.65,HW=5.865,R=4.34,LEN=26;// LEN: seconds a pattern stays
const SEQ=[0,2,3,0,1,5,0,4,6];// the blue rings come back most
const PAT=`
float hi(ivec2 i){uvec2 q=uvec2(i)*uvec2(1597334673u,3812015801u);uint n=(q.x^q.y)*1597334673u;n^=n>>15u;n*=2246822519u;return float(n>>8u)*(1./16777216.);}
float h3(ivec3 i){return hi(ivec2(i.x+i.z*57,i.y+i.z*131));}
float vn(vec2 p){vec2 f=fract(p);ivec2 i=ivec2(floor(p));f=f*f*(3.-2.*f);return mix(mix(hi(i),hi(i+ivec2(1,0)),f.x),mix(hi(i+ivec2(0,1)),hi(i+ivec2(1,1)),f.x),f.y);}
vec3 hue(float h){return clamp(abs(fract(h+vec3(0.,.6667,.3333))*6.-3.)-1.,0.,1.);}
vec3 pure(vec3 c,float k){float m=max(c.r,max(c.g,c.b))+1e-4;return c*pow(c/m,vec3(k));}
// s: wall 0 to 3, 4 the cylinder. p: metres along it from its middle (round the cylinder: as if rolled out) and above the ground. c: column and row. t: seconds, b: kick
// blue rings: a jolt every second and a half, the ring jumps large and shrinks, then it goes to pieces and comes together again
vec3 rings(float s,vec2 p,vec2 c,float t){float q=t/1.5,n=floor(q),f=fract(q)*1.5,k=clamp(1.-f/.62,0.,1.)*step(.25,hi(ivec2(int(n),5))*.5+.5),g=step(.75,f)*clamp(1.-(f-.75)/.58,0.,1.);
 int st=int(floor(t*10.)),si=int(s),w=int(mod(n,5.));
 // pieces: small groups of lights trade places, and now and then whole columns slip
 ivec2 z=ivec2(floor(c/vec2(1.+2.*hi(ivec2(w,1)),1.+2.*hi(ivec2(w,2)))));vec2 d=vec2(hi(z+ivec2(st*7,si*31)),hi(z+ivec2(si*17,st*11)))-.5;p+=d*vec2(2.5,2.1)*g*g;
 float sl=step(1.38,f)*step(.45,hi(ivec2(int(n),9)));p.y+=(hi(ivec2(int(floor(c.x/5.)),st))-.5)*3.6*sl*step(.4,hi(ivec2(int(floor(c.x/5.)),st+3)));
 if(s<3.5){float r=length(p-vec2(0.,5.45)),R0=mix(2.02,2.72,k),W=mix(.25,.98,k),a=smoothstep(W+.18,W-.14,abs(r-R0)),l=.75+.25*sin(atan(p.y-5.45,p.x)*2.+t*.7);
  return mix(vec3(.03,.16,1.),vec3(.06,.52,1.),clamp(a*l+.35*k,0.,1.))*a*(1.38+.38*k)*l+vec3(.0,.011,.085);}
 float a=p.x/${R.toFixed(2)},dr=t*.16,h=4.0-2.3*cos(2.*(a-dr*.5))+.5*sin(a+dr*1.7),fl=smoothstep(.35,.7,vn(vec2(t*.21,3.))),th=mix(.16,1.25,k),e=p.y-h;
 float l1=smoothstep(th+.16,th-.12,abs(e)),l2=smoothstep(.34,.1,abs(p.y-2.4-.45*sin(a*2.+t*.5))),un=smoothstep(.1,-.1,e)*fl*(.22+.16*step(.5,hi(ivec2(int(floor(c.x/6.)),int(floor(t*.66))))));
 return mix(vec3(.03,.12,1.),vec3(.05,.47,1.),smoothstep(1.5,7.,p.y))*(l1*(1.2+.4*k)+l2*.75*(1.-fl)+un*1.7)+vec3(0.,.010,.072);}
vec3 scn(int k,float s,vec2 p,vec2 c,float t,float b){
 if(k==0)return rings(s,p,c,t);
 // rainbow from top to bottom with white columns walking through it
 if(k==1){float y=clamp((p.y-.6)/9.9,0.,1.),x=c.x+(s>3.5?-1.:1.)*t*1.1,w=step(fract(x/12.5),.16)+step(abs(fract(x/25.+.31)-.5),.05),z=.55+.45*hi(ivec2(c)+int(s)*99)*(.6+.4*sin(t*2.+c.x));vec3 q=hue(.74*(1.-y*y*.35-y*.65)+.02);return mix(q*z*(.42+.35*b),vec3(.86,.88,1.)*(.48+.3*b),clamp(w,0.,1.));}
 // clouds of violet, magenta and white
 if(k==2){vec2 q=vec2(p.x+s*17.,p.y)*.30;float n=vn(q+vec2(t*.11,-t*.17))*.65+vn(q*2.3+vec2(-t*.19,t*.13))*.35,m=vn(q*1.25+vec2(9.-t*.14,t*.21))*.6+vn(q*3.1+t*.23)*.4;vec3 r=mix(vec3(.24,.06,1.),vec3(1.,.03,.66),smoothstep(.34,.60,n));r=mix(r,vec3(1.,.05,.06),smoothstep(.60,.74,n)*smoothstep(5.,9.,p.y));r=mix(r,vec3(.92,.78,1.),smoothstep(.56,.74,m)*.62);return r*(.24+.52*smoothstep(.25,.75,m)+.3*b);}
 // rings of every size, wandering and growing, with colours that run round them
 if(k==3){vec3 o=vec3(.004,.0,.016);if(s>3.5)p.x=mod(p.x+6.8,13.6)-6.8;for(int i=0;i<4;i++){float f=float(i),u=fract(t*(.085+.011*f)+f*.27),n=floor(t*(.085+.011*f)+f*.27);vec2 ce=vec2((hi(ivec2(int(n),i))-.5)*7.+sin(t*.4+f*2.)*.8,5.3+(hi(ivec2(int(n)+40,i))-.5)*5.);vec2 d=p-ce;float r=length(d),R0=.3+6.5*u,W=.22+.55*hi(ivec2(int(n),i+9));float a=smoothstep(W+.18,W-.12,abs(r-R0))*smoothstep(0.,.12,u)*smoothstep(1.,.72,u);float w=atan(d.y,d.x)*.159+.5;o+=a*mix(hue(.44+.56*(.5-.5*cos((abs(w*2.-1.)*.55+f*.23+t*.03)*6.283))),vec3(.7,.85,1.),.12)*(.62+.5*b);}return min(o,vec3(1.3));}
 // a window full of violet stars in a field of magenta, white stars on the cylinder
 if(k==4){vec2 q=c+vec2(0.,floor(t*(s>3.5?3.2:1.6)*(1.+mod(c.x,3.))*.5));float h=hi(ivec2(q)+int(s)*77),tw=.6+.4*sin(t*3.+h*90.);if(s>3.5)return vec3(.66,.60,1.)*step(.93,h)*tw*1.15+vec3(.010,.002,.05);float in_=smoothstep(.12,-.12,length(p-vec2(0.,5.45))-3.25-.35*b);return mix(vec3(1.,.02,.44)*(.44+.14*sin(p.y*.9-t*1.3)),vec3(.50,.28,1.)*step(.86,h)*tw+vec3(.008,.0,.022),in_);}
 // every light its own pale colour, warm on the walls and cool on the cylinder
 if(k==5){float h=hi(ivec2(c)+int(s)*131),n=vn(vec2(p.x+s*13.,p.y)*.42+vec2(t*.16,-t*.1)),j=h+n*.9+t*.05;vec3 q=s>3.5?mix(vec3(.22,.60,1.),vec3(.40,1.,.72),smoothstep(.3,.7,n)):mix(vec3(1.,.14,.20),vec3(1.,.48,.22),smoothstep(.3,.7,n));q=mix(q,hue(j),.34);return mix(q,vec3(1.),.34)*(.16+.50*pow(max(0.,.5+.5*sin(t*1.7+h*40.)),3.)+.22*b);}
 // arcs of orange and red, rising like heat
 float d=length(vec2(s>3.5?mod(p.x+6.8,13.6)-6.8:p.x,p.y+.5)),w=.5+.5*sin(d*1.55-t*1.5),x=smoothstep(.34,.86,w);return mix(vec3(1.,.03,.02),vec3(1.,.30,.03),smoothstep(.45,1.,w)*smoothstep(11.,2.,d))*(x*(.78+.4*b)+.02);}
vec3 pat(float s,vec2 p,vec2 c,float t,float b,vec3 k){vec3 o=scn(int(k.x),s,p,c,t,b);
 // the next pattern comes in light by light
 if(k.z>0.)o=mix(o,scn(int(k.y),s,p,c,t,b),smoothstep(-.12,.12,k.z*1.3-.15-hi(ivec2(c)+int(s)*19)));return o;}
`;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},hueJ=h=>[0,.6667,.3333].map(q=>cl(Math.abs((((h+q)%1)+1)%1*6-3)-1));
// what all the lights of a pattern come to together, for the lamps on the steel and the glow on the dust
const sum=(k,t,b)=>{if(k==0){const f=((t/1.5)%1)*1.5,q=cl(1-f/.62);return[.03+.04*q,.24+.30*q,.80+.55*q]}
 if(k==1){const l=.55+.35*b;return[.95*l,.85*l,1.05*l]}if(k==2){const l=.75+.4*b;return[.85*l,.20*l,1.0*l]}
 if(k==3){const c=hueJ(.68+.16*Math.sin(t*.31)),l=.42+.3*b;return c.map(v=>(.18+.82*v)*l)}if(k==4)return[.72,.05,.42];if(k==5){const l=.72+.25*b;return[1.0*l,.58*l,.62*l]}const l=.62+.3*b;return[1.0*l,.15*l,.03*l]};
export class Apotheneum{
 constructor(A,P){this.A=A;this.P=P;const u=this.u={uT:{value:0},uB:{value:0},uK:{value:new THREE.Vector3()},uOn:{value:0},uPx:{value:.001},uE:{value:1},uX:{value:1},uMin:{value:1.5},uFog:shared.uFog,tSky:shared.tSky,uSunCol:shared.uSunCol,uSunDir:shared.uSunDir,uNight:shared.uNight,uG:{value:new THREE.Color()},uSeam:{value:new THREE.Color()},uAir:{value:0}};
  // the lights: first one in four, for when you are far away, then the others
  const L=[],W=[[0,1],[1,0],[0,-1],[-1,0]];
  W.forEach(([nx,nz],s)=>{for(let c=0;c<50;c++)for(let r=0;r<45;r++){if(r<11&&c>19&&c<30)continue;const x=(c-24.5)*PU;L.push([(c%2)||(r%2)?1:0,nx*HW+nz*x,Y0+r*PV,nz*HW-nx*x,nx,nz,s,x,c,r])}});
  for(let c=0;c<120;c++)for(let r=0;r<43;r++){const q=(c+15)%30;if(r<11&&q>=10&&q<20&&0)continue;const k=((c-15+125)%30);if(r<11&&k<10)continue;const a=(c+.5)/120*Math.PI*2;L.push([(c%2)||(r%2)?1:0,Math.sin(a)*R,Y0-.05+r*PV,Math.cos(a)*R,Math.sin(a),Math.cos(a),4,(a>Math.PI?a-2*Math.PI:a)*R,c,r])}
  L.sort((a,b)=>a[0]-b[0]);this.n=L.length;this.q=L.findIndex(l=>l[0]);const g=new THREE.BufferGeometry(),ar=(n,f)=>new THREE.BufferAttribute(new Float32Array(L.flatMap(f)),n);
  g.setAttribute('position',ar(3,l=>[l[1],l[2],l[3]]));g.setAttribute('aN',ar(2,l=>[l[4],l[5]]));g.setAttribute('aP',ar(4,l=>[l[6],l[7],l[8],l[9]]));g.boundingSphere=new THREE.Sphere(new THREE.Vector3(0,5.5,0),11);
  const fog='float fogAmt(vec3 v){float L=length(v),y0=max(cameraPosition.y,0.),y1=max(cameraPosition.y+v.y,0.),dy=y1-y0,e0=exp(-y0/uFog.z),e1=exp(-y1/uFog.z),m=abs(dy)<.01?e0:uFog.z*(e0-e1)/dy;return 1.-exp(-L*(uFog.x+uFog.y*m));}\n';
  const pts=this.pts=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,blending:THREE.AdditiveBlending,uniforms:u,
   vertexShader:`attribute vec2 aN;attribute vec4 aP;uniform float uT,uB,uOn,uPx,uE,uX,uMin;uniform vec3 uK;uniform vec4 uFog;varying vec3 vC;varying vec2 vS;${PAT}${fog}
void main(){vec4 W=modelMatrix*vec4(position,1.);vec3 v=W.xyz-cameraPosition,n=normalize(mat3(modelMatrix)*vec3(aN.x,0.,aN.y));float z=length(v),f=dot(n,v)/z;vec2 p=vec2(aP.y,position.y);
 // both sides carry the same picture; seen from behind, on the far side, it runs a moment later
 vec3 c=pure(pat(aP.x,p,aP.zw,uT,uB,uK),1.35);float l=max(c.r,max(c.g,c.b));
 gl_Position=projectionMatrix*viewMatrix*W;float w=.125/(uPx*max(.4,gl_Position.w)),s=max(uMin,w);
 // a light keeps the same strength however small it gets on the screen
 vS=vec2(smoothstep(4.,14.,w),s);float e=min(1.,w/s);vC=c*(.35+.65*smoothstep(.0,.35,abs(f)))*e*e*uE*uX*uOn*(1.-fogAmt(v))*4.4;gl_PointSize=l<.008?0.:min(64.,s);if(l<.008)gl_Position=vec4(2.,2.,2.,1.);}`,
   fragmentShader:`varying vec3 vC;varying vec2 vS;void main(){vec2 q=gl_PointCoord*2.-1.;float r=dot(q,q);if(r>1.)discard;float k=1.-r,l=max(vC.r,max(vC.g,vC.b));
 // close by: a small bright lens with a halo round it
 float core=smoothstep(.16,.05,r);float sh=mix(k*k*.95,k*k*k*.34+core*1.25,vS.x);vec3 c=mix(vC,vec3(l),.55*vS.x*core);gl_FragColor=vec4(c*sh,1.);}`}));
  pts.name='fx';pts.renderOrder=3;
  // the nets: black rope, straight across and wavy down, a lens in a small case at every crossing, sheer cloth at the bottom
  const np=[],nq=[],ix=[],nn=[],quad=(a,b,y0,y1,f)=>{const m=Math.max(1,Math.ceil(b-a)>40?1:1);f(a,b,y0,y1,m)},put=(P4,Q4,n)=>{const o=np.length/3;for(let i=0;i<4;i++){np.push(...P4[i]);nq.push(...Q4[i]);nn.push(...n[i])}ix.push(o,o+1,o+2,o,o+2,o+3)};
  const D=5.05*PU,TO=10.56,DH=Y0+10.5*PV;
  W.forEach(([nx,nz])=>{const e=5.63,w=(x,y)=>[nx*HW+nz*x,y,nz*HW-nx*x],q=(x,y)=>[x/PU+24.5,(y-Y0)/PV,y];for(const[a,b,c,d]of[[-e,-D,.02,TO],[D,e,.02,TO],[-D,D,DH,TO]])put([w(a,c),w(b,c),w(b,d),w(a,d)],[q(a,c),q(b,c),q(b,d),q(a,d)],Array(4).fill([nx,0,nz]))});
  for(let c=0;c<120;c+=2.5){const k=(c+1.25-15+125)%30,y0=k<10?DH-.05:.02,y1=10.03,a=(c)/120*Math.PI*2,b=(c+2.5)/120*Math.PI*2,w=(a,y)=>[Math.sin(a)*R,y,Math.cos(a)*R],q=(c,y)=>[c-.5,(y-Y0+.05)/PV,y],n=a=>[Math.sin(a),0,Math.cos(a)];put([w(a,y0),w(b,y0),w(b,y1),w(a,y1)],[q(c,y0),q(c+2.5,y0),q(c+2.5,y1),q(c,y1)],[n(a),n(b),n(b),n(a)])}
  const ng=new THREE.BufferGeometry(),fa=(a,n)=>new THREE.BufferAttribute(new Float32Array(a),n);ng.setAttribute('position',fa(np,3));ng.setAttribute('normal',fa(nn,3));ng.setAttribute('aQ',fa(nq,3));ng.setIndex(ix);
  this.net=new THREE.Mesh(ng,new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,side:THREE.DoubleSide,uniforms:u,
   vertexShader:'attribute vec3 aQ;varying vec3 vQ,vW,vN;void main(){vQ=aQ;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vN=mat3(modelMatrix)*normal;gl_Position=projectionMatrix*viewMatrix*w;}',
   fragmentShader:`varying vec3 vQ,vW,vN;uniform float uNight,uOn;uniform vec4 uFog;uniform vec3 uSunCol,uSunDir,uG;${SKYLOOK}${fog}
float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
// how much of this pixel a rope covers: d from its middle, w half its width, f the width of a pixel
float cov(float d,float w,float f){return clamp((w+.5*f-d)/max(f,1e-4),0.,1.)*min(1.,2.*w/max(f,1e-4)+step(f,2.*w));}
void main(){vec2 q=vQ.xy,f=max(fwidth(q),vec2(1e-4));vec2 i=floor(q+.5);float m=floor(q.y),r=hs(vec2(i.x,m));
 // the flat cable hangs in a bow from light to light, not all to the same side
 float y=q.y-m,bow=(r>.5?1.:-1.)*(.05+.09*fract(r*7.))*sin(3.14159*y)+.03*sin(6.283*y+r*9.),sg=.035*sin(q.x*.9+i.y*2.)+.02*sin(q.x*3.1+i.y);
 float a=abs(q.x-i.x-bow),b=abs(q.y-i.y-sg),wv=.044,wh=.034;
 float fx=min(f.x,1.),fy=min(f.y,1.),V=cov(a,wv,fx),H=cov(b,wh,fy);float c=1.-(1.-V)*(1.-H);
 vec2 n=(q-i-vec2(0.,sg))*vec2(1.,.97);float d=length(n),fn=max(fx,fy),box=clamp((.088+.5*fn-max(abs(n.x)*1.1,abs(n.y)*.72))/fn,0.,1.)*min(1.,.18/fn+step(fn,.18)),len=clamp((.056+.5*fn-d)/fn,0.,1.)*min(1.,.11*.11/(fn*fn)*.8+step(fn,.1));
 // far away all of it melts into an even grey
 float av=smoothstep(.45,.95,max(f.x,f.y)),K=mix(max(c,box),1.-(1.-2.*wv)*(1.-2.*wh)*(1.-.022),av);len=clamp(mix(len,.0095/max(K,.01),av),0.,1.);
 float cl=smoothstep(1.28,1.2,vQ.z)*.34;
 vec3 N=normalize(vN),v=vW-cameraPosition;float gr=1./max(.16,abs(dot(N,normalize(v))));K=clamp(K,0.,1.);K=mix(K,1.-pow(max(1.-K,1e-4),gr),av);
 vec3 up=skyAt(vec3(0.,1.,0.)),side=skyAt(vec3(N.x,.25,N.z)),s=uSunCol*max(0.,uSunDir.y+.15)*(.25+.5*abs(dot(N,uSunDir)));
 vec3 lit=(up*.5+side*.5)*.9+s*.55;vec3 col=mix(vec3(.022),vec3(.58),len)*lit+mix(vec3(.05),vec3(.14),len)*uG*.055;
 // cloth in front of or behind the rope
 float A=1.-(1.-K)*(1.-cl);col=mix(vec3(.16)*lit+uG*.014,col,K/max(A,1e-3));
 float F=fogAmt(v);col=mix(col,skyAt(normalize(v)),F);gl_FragColor=vec4(col,A);}`}));
  this.net.name='fx';this.net.renderOrder=2;ng.boundingSphere=g.boundingSphere;
  // light in the seams of the soft floor
  const S=3.62,sp=[],sx=[],seg=(a,b)=>{const dx=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dx,dz),x=-dz/l*.016,z=dx/l*.016,o=sp.length/3;sp.push(a[0]+x,.466,a[1]+z,b[0]+x,.466,b[1]+z,b[0]-x,.466,b[1]-z,a[0]-x,.466,a[1]-z);sx.push(o,o+1,o+2,o,o+2,o+3)};
  for(let d=0;d<3;d++){const a=d*Math.PI/3,ux=Math.cos(a),uz=Math.sin(a),h=S*Math.sqrt(3)/2/4;for(let i=-4;i<=4;i++){const o=i*h,l=S-Math.abs(i)*S/8;seg([ux*-l-uz*o,uz*-l+ux*o],[ux*l-uz*o,uz*l+ux*o])}}
  const sg=new THREE.BufferGeometry();sg.setAttribute('position',fa(sp,3));sg.setIndex(sx);this.seam=new THREE.Mesh(sg,new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,uniforms:u,vertexShader:'varying vec3 vW;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:'varying vec3 vW;uniform vec3 uSeam;uniform float uOn;void main(){gl_FragColor=vec4(uSeam*uOn*exp(-length(vW-cameraPosition)*.012),1.);}'}));this.seam.name='fx';this.seam.renderOrder=2;
  // the dust in the air round it glows in the colour of the moment: one soft sheet that always faces you
  const ag=new THREE.PlaneGeometry(2,2);ag.boundingSphere=new THREE.Sphere(new THREE.Vector3(0,5.5,0),30);this.air=new THREE.Mesh(ag,new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,blending:THREE.AdditiveBlending,uniforms:u,vertexShader:'varying vec2 vQ;varying float vY;void main(){vec3 o=modelMatrix[3].xyz+vec3(0.,5.5,0.),d=o-cameraPosition;vec3 r=normalize(vec3(-d.z,0.,d.x)+vec3(1e-5,0.,0.));vec3 w=o+r*position.x*27.+vec3(0.,position.y*27.,0.);vQ=position.xy;vY=w.y;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',fragmentShader:'varying vec2 vQ;varying float vY;uniform vec3 uG;uniform float uAir;void main(){float gm=max(uG.r,max(uG.g,max(uG.b,.001)));vec3 g=uG*pow(max(uG/gm,0.),vec3(.8));float r=length(vQ),f=max(0.,1.-r);f=f*f*(.35+.65*exp(-r*r*9.))*smoothstep(0.,4.,vY);float n=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453);gl_FragColor=vec4(max(g*f*uAir+(n-.5)*.0015*step(.001,f*uAir),0.),1.);}'}));this.air.name='fx';this.air.renderOrder=2;
  this.G=new THREE.Group();this.G.add(this.net,this.seam,this.air,pts);P.G.add(this.G);P.G.updateMatrixWorld(true);this.G.visible=false;
  this.ready=Promise.all(A.views().map(v=>prebuild(A.R,A.scene,v,this.G))).catch(()=>{}).then(()=>this.ok=1)}
 // beat: the kick of the music that is playing. Without music it keeps a slow beat of its own
 tick(dt,t,cam,nt,beat){const p=cam.position,P=this.P,d=Math.hypot(p.x-P.x,p.z-P.z),on=ss(.03,.35,nt),u=this.u;if(beat>.04)this.last=t;this.G.visible=!!this.ok&&d<1500;if(!this.G.visible)return;
  this.pts.visible=this.seam.visible=on>.002;this.seam.visible&&=d<90;const T=window.RT??t,b=t-(this.last??-9)<3?Math.min(1,beat):Math.exp(-((T*1.8)%1)/1.8*5)*.7,x=Math.max(0,T)/LEN,i=Math.floor(x)%SEQ.length,a=SEQ[i],c=SEQ[(i+1)%SEQ.length],f=ss(.93,1,x%1);
  u.uT.value=T%4680;u.uB.value=b;// eyes adjust: the closer you stand, the less each light dazzles
  const ex=.36+.64*ss(5,26,d);u.uOn.value=on*(1+2.4*ss(45,190,d));u.uAir.value=(.022+.098*((a==0?1-f:0)+(c==0?f:0))+.10*ss(45,190,d))*ss(9,26,d);this.air.visible=on>.002&&d>9;u.uX.value=ex;u.uK.value.set(a,c,f);const H=this.A.R.domElement.height,px=u.uPx.value=2*Math.tan(cam.fov*Math.PI/360)/H;
  // far away a quarter of the lights, each four times as strong, looks the same
  const few=PU/(px*Math.max(1,d-8))<1.55;this.pts.geometry.setDrawRange(0,few?this.q:this.n);u.uE.value=few?4:1;
  const s0=sum(a,T,b),s1=sum(c,T,b),C=this.P.U.uAC.value,s=s0.map((v,j)=>(v+(s1[j]-v)*f)*on);u.uG.value.setRGB(...s);C[0].setRGB(...s).multiplyScalar(2.6);C[1].setRGB(...s).multiplyScalar(2.2);C[2].setRGB(...s).multiplyScalar(2.2);
  const m=Math.max(...s,.01),g=s.map(v=>v*Math.pow(v/m,.35));this.P.pl.forEach(e=>e[0][4].setRGB(...g).multiplyScalar(e[2]=='x'?1.5:1));
  const w=.5+.5*b;if(a==0&&f<.5)u.uSeam.value.setRGB(1.5*w,.55*w,.10*w);else u.uSeam.value.setRGB(1.1*w,.85*w,1.0*w)}
}
