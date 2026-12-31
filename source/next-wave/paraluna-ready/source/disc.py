# disc.py: gives art.js what Paraluna needs: moving lift and wheel, and the light show on the wheel. python: disc(s, need) -> new text of art.js
CODE=r'''
/*PARALUNA*/// The wheel of lights by Christopher Schardt. The lift bends (1), the wheel hangs from it, tips and spins (2), a cylinder and its rod follow (3, 4). Places are those of the model at rest, y up
const PL={K:V(0,3.563,-8.722),H:V(0,9.308,-.349),C:V(0,3.043,-8.562),A:V(0,4.547,-7.259),HC:V(0,8.35,0),t0:.34907,R:4.267,
 // seconds the scene lasts, how fast the wheel turns, its mean colour for the ground
 S:[[17,3.1,1.0,.33,.30],[15,.42,.34,.58,.92],[17,3.1,1.0,.44,.26],[14,.30,.72,.20,1.0],[15,2.2,.80,.60,.95],[14,3.1,1.0,.05,.07],[14,2.6,.86,.12,.86]],m:[0,1,2,3,4].map(()=>new THREE.Matrix4()),a:new THREE.Matrix4(),b:new THREE.Matrix4(),v:V(),X:V(1,0,0),N:V()};
const PLT=PL.S.reduce((a,s)=>a+s[0],0);
// the pivots at time t: k is how much of the show is on, 0 by day, when the wheel hangs still
function plPose(t,k,phi){const{K,H,C,A,HC,m,a,b,v,X,N}=PL,c=Math.cos(PL.t0),s=Math.sin(PL.t0);N.set(0,c,-s);
 const be=k*(.055*Math.sin(t*.21)+.030*Math.sin(t*.13+1.7)),ti=k*(.17*Math.sin(t*.157+.6)+.07*Math.sin(t*.31)),about=(o,p,r)=>o.makeTranslation(p.x,p.y,p.z).multiply(b.makeRotationX(r)).multiply(b.makeTranslation(-p.x,-p.y,-p.z));
 about(m[1],K,be);v.copy(H).applyMatrix4(m[1]);
 m[2].makeTranslation(v.x,v.y,v.z).multiply(b.makeRotationX(ti)).multiply(b.makeRotationAxis(N,phi)).multiply(b.makeTranslation(-H.x,-H.y,-H.z));
 v.copy(A).applyMatrix4(m[1]);const r=Math.atan2(A.y-C.y,A.z-C.z)-Math.atan2(v.y-C.y,v.z-C.z);about(m[3],C,r);
 m[4].makeTranslation(v.x,v.y,v.z).multiply(b.makeRotationX(r)).multiply(b.makeTranslation(-A.x,-A.y,-A.z))}
function plMove(G){for(const o of G.children){const k=+(/_([1-4])$/.exec(o.name)||[])[1];if(!k)continue;if(!o.userData.m0){o.updateMatrix();o.userData.m0=o.matrix.clone();o.matrixAutoUpdate=false}o.matrix.multiplyMatrices(PL.m[k],o.userData.m0);o.matrixWorldNeedsUpdate=true}}
'''
METHOD=r''' // the lights of the wheel: 48 spokes that leave their colour hanging in the air as they pass, as on the real one
 disc(P){const nr=20,na=96,p=[],q=[],ix=[],n=PL.N.set(0,Math.cos(PL.t0),-Math.sin(PL.t0)),u=V(1,0,0),w=n.clone().cross(u);for(let i=0;i<=nr;i++)for(let j=0;j<=na;j++){const r=.10+(PL.R-.10)*i/nr,a=j/na*Math.PI*2,h=-.012-.30*Math.pow(r/PL.R,1.6),c=Math.cos(a)*r,s=Math.sin(a)*r;p.push(PL.HC.x+u.x*c+w.x*s+n.x*h,PL.HC.y+u.y*c+w.y*s+n.y*h,PL.HC.z+u.z*c+w.z*s+n.z*h);q.push(c,s)}
  for(let i=0;i<nr;i++)for(let j=0;j<na;j++){const a=i*(na+1)+j,b=a+na+1;ix.push(a,b,a+1,a+1,b,b+1)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(q,2));g.setIndex(ix);g.computeBoundingSphere();
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,toneMapped:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:{uNight:shared.uNight,uT:{value:0},uPh:{value:0},uSm:{value:0},uSc:{value:new THREE.Vector3()}},
   vertexShader:'varying vec2 vP;varying vec3 vW;void main(){vP=uv;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
   fragmentShader:`varying vec2 vP;varying vec3 vW;uniform float uNight,uT,uPh,uSm;uniform vec3 uSc;const float T=6.2831853,R=4.267;
    vec3 hue(float h){return clamp(abs(fract(h+vec3(0.,.6667,.3333))*6.-3.)-1.,0.,1.);}
    float h1(float n){return fract(sin(n*127.1)*43758.5453);}
    float ns(vec2 p,float w){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float a=mod(i.x,w),b=mod(i.x+1.,w);return mix(mix(h1(a+i.y*57.),h1(b+i.y*57.),f.x),mix(h1(a+i.y*57.+57.),h1(b+i.y*57.+57.),f.x),f.y);}
    vec3 img(float s,float r,float a){float x=r/R,t=uT;
     // small neat blocks, as at the edges in the photos
     float ca_=floor(a*240./T+.5),cr=floor(x*104.+.5),ce=h1(ca_*1.31+cr*7.7),od=mod(ca_+cr,2.);vec3 cw=od<.5?vec3(1.,.74,.82)*(.55+.45*ce):ce<.45?vec3(.015,.02,.03):ce<.75?vec3(.02,.24,.15):vec3(.95,.04,.12);
     if(s<.5){// three flowers of stained glass, eight petals each, that turn round the middle
      vec2 P=x*vec2(cos(a),sin(a)),q=vec2(9.);float l1=9.,ca=0.,z0=t*.05;for(int i=0;i<3;i++){float z=z0+float(i)*T/3.;vec2 e=P-(.57+.03*sin(t*.19))*vec2(cos(z),sin(z));float l=length(e);if(l<l1){l1=l;q=e;ca=z;}}
      float f=atan(q.y,q.x)-ca,w=abs(cos(f*4.+.35*sin(t*.13))),rp=(.47+.04*sin(t*.23))*pow(w,.62),e=min(rp-l1,l1*(w-.10)*.42),k=l1/.47;
      vec3 A=k<.26?mix(vec3(.05,.04,1.),vec3(.0,.62,1.),smoothstep(.06,.26,k)):k<.55?mix(vec3(.0,.62,1.),vec3(.12,1.,.25),smoothstep(.30,.55,k)):mix(vec3(.12,1.,.25),vec3(1.,.90,.02),smoothstep(.55,.70,k));
      float o=clamp(-e/.24,0.,1.);vec3 B=o<.35?mix(vec3(1.,.30,.0),vec3(1.,.01,.03),smoothstep(.0,.22,o)):o<.65?mix(vec3(1.,.01,.03),vec3(.95,.0,.62),smoothstep(.35,.62,o)):mix(vec3(.95,.0,.62),vec3(.10,.03,.95),smoothstep(.65,.95,o));
      float m=smoothstep(.15,.85,-cos((a-z0)*3.))*smoothstep(.60,.66,x);vec3 C=x<.80?mix(vec3(1.,.03,.0),vec3(1.,.42,.0),smoothstep(.62,.80,x)):mix(vec3(1.,.42,.0),mix(vec3(1.,.80,.0),vec3(.45,1.,.02),smoothstep(.95,1.,x)),smoothstep(.84,.95,x));
      vec3 c=mix(B,C,m);c=mix(c,A,step(0.,e));float g=.30+.055*cos((a-z0)*3.),h=x/g;// the eye in the middle
      vec3 D=h<.62?mix(vec3(1.,.97,.70),vec3(.0,.70,1.),smoothstep(.45,.62,h)):h<.80?mix(vec3(.0,.70,1.),vec3(1.,.88,.05),smoothstep(.62,.74,h)):mix(vec3(1.,.88,.05),vec3(1.,.02,.20),smoothstep(.80,.92,h));
      float in_=step(h,1.),dd=in_>.5?(g-x)*1.1:min(abs(e),(x-g)*1.1);if(in_>.5)c=D;
      c=mix(c,vec3(.80,.74,1.),smoothstep(.030,.024,dd)*.9);c=mix(c,vec3(.03,.015,.03),smoothstep(.014,.010,dd));return mix(c,vec3(1.,.98,.86),smoothstep(.15,.07,x));}
     if(s<1.5){float b=.5+.5*sin(a+t*.12);vec3 c=mix(mix(vec3(1.,.42,.10),vec3(.05,.42,1.),smoothstep(.25,.75,b)),vec3(.08,1.,.32),smoothstep(.55,1.,sin(a*1.+t*.12+1.9)));c=mix(c,vec3(1.),.55*smoothstep(.45,1.,sin(a*2.-t*.31+x*2.)));return mix(c,vec3(1.,.72,.40),smoothstep(.6,.1,x));}
     if(s<2.5){// a slow whirl: orange, red, black, blue, cyan, then brown, gold and white, white hot in the middle
      float v=fract(a/T+pow(x,.8)*1.02-t*.045);vec3 c=v<.14?mix(vec3(1.,.40,.03),vec3(1.,.05,.0),smoothstep(.05,.14,v)):v<.26?mix(vec3(1.,.05,.0),vec3(.015,.0,.03),smoothstep(.14,.22,v)):v<.44?mix(vec3(.015,.0,.03),mix(vec3(.0,.10,.95),vec3(.0,.72,1.),smoothstep(.35,.44,v)),smoothstep(.24,.35,v)):v<.52?mix(vec3(.0,.72,1.),vec3(.75,.95,1.),smoothstep(.45,.52,v)):v<.72?mix(vec3(.05,.02,.0),vec3(.80,.42,.07),smoothstep(.55,.72,v)):mix(vec3(.80,.42,.07),vec3(1.,.84,.90),smoothstep(.72,.90,v));
      float ck=max(smoothstep(.040,.034,min(v,1.-v)),smoothstep(.026,.021,abs(v-.53)));c=mix(c,cw,ck);return mix(c,vec3(1.25),smoothstep(.31,.24,x+.05*sin(a-t*.28+1.)));}
     if(s<3.5){// short dashes that run outwards
      float v=fract(x*9.-t*.55),b=smoothstep(.0,.06,v)*(1.-smoothstep(.48,.54,v));vec3 c=x<.22?mix(vec3(1.,.75,.25),vec3(1.,.35,.75),x/.22):mix(mix(vec3(.75,.35,1.),vec3(.06,.22,1.),smoothstep(.22,.5,x)),vec3(1.,.20,.72),smoothstep(.62,.95,x));return c*b*1.15+c*.03;}
     if(s<4.5){// a pinwheel of curved arms with a rainbow edge
      float v=fract(a/T*8.+x*1.15+t*.10),w=mix(.62,.40,x),b=smoothstep(0.,.10,v)*(1.-smoothstep(w,w+.12,v));float k=smoothstep(.30,.62,x);vec3 c=mix(vec3(1.),hue(x*1.9+v*.45-t*.06)*.95+.05,k);return c*b*(1.-.45*smoothstep(.72,1.,x));}
     if(s<5.5){// red petals
      float b=a+.35*sin(t*.11),f=ns(vec2(b/T*18.,x*3.2-t*.16),18.)*.65+ns(vec2(b/T*42.,x*8.-t*.3),42.)*.35,p=.5+.5*cos(b*6.+sin(t*.2)*x*2.),e=smoothstep(.52,.62,f*.55+p*.45);vec3 c=mix(vec3(.75,.01,.02),vec3(1.,.42,.36),smoothstep(.45,.85,f));return mix(c*e,vec3(1.,.36,.34),smoothstep(.26,.16,x));}
     // streaks
     float f=ns(vec2(a/T*96.,x*7.-t*.9),96.),g=ns(vec2(a/T*30.+3.,x*3.-t*.4),30.);vec3 c=mix(vec3(.18,.03,.95),vec3(1.,.08,.62),smoothstep(.25,.6,g));c=mix(c,vec3(1.,.34,.04),smoothstep(.55,.75,g+.18*x));return c*(.15+1.05*smoothstep(.35,.7,f))+vec3(1.,.6,.9)*smoothstep(.2,.02,x);}
    void main(){if(uNight<.02)discard;float r=length(vP),fr=fwidth(r);if(r<.115||r>R)discard;float an=atan(vP.y,vP.x),sp=T/48.,wa=an+uPh;
     // the picture is written spoke by spoke, so it is made of small steps
     float st=T/240.,fa=max(fwidth(vP.x),fwidth(vP.y))/r,qa=mix((floor(wa/st)+.5)*st,wa,smoothstep(.3,.9,fa/st)),pr=R/104.,qr=mix((floor(r/pr)+.5)*pr,r,smoothstep(.3,.9,fr/pr));
     vec3 c=img(uSc.x,qr,qa);if(uSc.z>.001)c=mix(c,img(uSc.y,qr,qa),uSc.z);
     // how lately a spoke went by here
     float d=mod(-an,sp),hw=.017/r,f=clamp(fa*.75,.0006,sp*.5),sm=uSm,k=smoothstep(-hw-f,-hw+f,d)*(1.-smoothstep(sm+hw-f,sm+hw+f,d))*(1.-.45*smoothstep(0.,max(sm,.0001),d)*step(.03,sm)),d2=d-sp,k2=smoothstep(-hw-f,-hw+f,d2)*(1.-smoothstep(sm+hw-f,sm+hw+f,d2));k=min(1.,k+k2);
     {float u=d/sp,ss=1.6*smoothstep(.17,.12,u)+.16+.62*exp(-u*2.6);float q=smoothstep(.06,.12,sm);float sf=mix(uSc.x<.5?.32:1.,uSc.y<.5?.32:1.,uSc.z);ss=mix(.80+.45*smoothstep(.52,.46,u),ss,sf);k=mix(k,ss*(.86+.28*h1(floor(wa/sp)+3.)),q);float w=fr/.043;k*=1.-.62*smoothstep(.10,.42,abs(fract(r/.043)-.5))*smoothstep(.65,.25,w);}
     float me=min(1.,(2.*hw+sm)/sp);k=mix(k,me*.72,smoothstep(.35,1.1,fa/sp));
     float fast=smoothstep(.03,.12,sm),I=mix(1.5,.72,fast)*(1.+1.5*smoothstep(1.0,.15,r)),e=1.-smoothstep(R-max(fr,.01)*1.5,R,r);
     // seen from above only a little of it comes through
     c=c*c*(.35+.65*c);gl_FragColor=vec4(c*k*I*e*uNight*(gl_FrontFacing?.035:1.)*exp(-length(vW-cameraPosition)*.0016),gl_FrontFacing?0.:k*e*uNight*.86);}`});
  const o=new THREE.Mesh(g,m);o.name='fx';o.renderOrder=2;o.matrixAutoUpdate=false;P.G.add(o);P.led=o;P.ph=0;P.sp=0;const f=()=>{};f(); }
'''
UPD=r'''   if(P.led){const k=Math.min(1,Math.max(0,(nt-.04)*4)),u=P.led.material.uniforms;P.led.visible=nt>.02&&d<1500;let x=t%PLT,i=0;while(x>PL.S[i][0]){x-=PL.S[i][0];i++}const A=PL.S[i],B=PL.S[(i+1)%PL.S.length],f=Math.max(0,(x-A[0]+2.4)/2.4),sm=f*f*(3-2*f),v=(A[1]+(B[1]-A[1])*sm)*k;P.sp+=(v-P.sp)*Math.min(1,dt*1.5);P.ph=(P.ph+P.sp*dt)%(Math.PI*2);
    if(P.sp>.001||P.k0!=k||!P.lv||P.lv!=(P.near.children.length*100+P.hi.children.length)){P.k0=k;P.lv=P.near.children.length*100+P.hi.children.length;plPose(t,k,P.ph);for(const g of[P.near,P.far,P.hi])plMove(g);P.led.matrix.copy(PL.m[2]);P.led.matrixWorldNeedsUpdate=true}
    u.uT.value=t;u.uPh.value=P.ph;u.uSm.value=P.sp*.042;u.uSc.value.set(i,(i+1)%PL.S.length,sm);if(nt>.01){const c=[2,3,4].map(j=>A[j]+(B[j]-A[j])*sm);P.U.uAC.value[0].setRGB(...c).multiplyScalar(1.5);P.U.uAC.value[1].setRGB(...c).multiplyScalar(.9);const mx=Math.max(...c,.01),q=c.map(v=>v*Math.pow(v/mx,.42));P.pl.forEach(e=>e[0][4].setRGB(...q).multiplyScalar(1.6))}}
'''
def disc(s,need):
    if '/*PARALUNA*/' in s:return s
    need('export class Art{' in s,'class Art');s=s.replace('export class Art{',CODE.replace("const f=()=>{};f(); ","")+'export class Art{',1)
    a=' // foc: what the camera looks at, day: how strong the sun is';need(a in s,'update comment');s=s.replace(a,METHOD.replace("const f=()=>{};f(); ","")+a,1)
    a="if(P.id=='black-rock-lighthouse')this.beam(P);";need(a in s,'beam');s=s.replace(a,a+"if(P.id=='paraluna')this.disc(P);",1)
    a="   if(P.id=='looners-balloon'){const x=(t*.115)%1,k=x<.27?1:.06";need(a in s,'balloon');s=s.replace(a,UPD+a,1)
    return s
