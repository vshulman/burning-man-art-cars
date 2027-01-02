// Foil stickers. One canvas, one shader. Each sticker: picture c (what is printed) + picture d (red: how much foil, green: embossing, blue: which way the foil is brushed).
const VS=`attribute vec2 p0;uniform vec2 uC,uV;uniform float uS,uPeel,uLift,uRot;uniform mat3 uR;uniform float uShadow;varying vec2 t;varying vec3 P,cn;varying float back;
void main(){vec2 p=p0*(1.+.16*uShadow);t=vec2(p.x+.5,.5-p.y);vec2 D=normalize(vec2(-.86,.5));float r=.11,ext=.64;float fold=mix(ext+.02,-ext-.3,uPeel);float s=dot(p,D),d=s-fold;vec3 q=vec3(p,0.);cn=vec3(0,0,1);back=0.;
if(d>0.){float a=d/r,ns;if(a<3.14159){ns=fold+r*sin(a);q.z=r*(1.-cos(a));cn=vec3(-D*sin(a),cos(a));}else{ns=fold-(d-3.14159*r);q.z=2.*r;cn=vec3(0,0,-1);}q.xy+=D*(ns-s);}
float c=cos(uRot),n=sin(uRot);q.xy=mat2(c,n,-n,c)*q.xy;cn.xy=mat2(c,n,-n,c)*cn.xy;q=uR*q;q.z+=uLift;P=q;
if(uShadow>0.){q.xy+=vec2(.018,-.03)*(1.+q.z*9.)*uShadow;q.z=0.;}
float w=1.-q.z*.32;vec2 x=(uC+q.xy*uS/w)/uV*2.;gl_Position=vec4(x*w,-q.z*.2*w,w);}`;
const FS=`precision highp float;varying vec2 t;varying vec3 P,cn;uniform sampler2D c,d;uniform mat3 uR;uniform vec2 uL;uniform float uShadow,uT,uA,uRot;uniform vec4 uF,uG;uniform float uP;
float h1(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
vec2 h2(vec2 p){float n=h1(p);return vec2(n,h1(p+n+7.1));}
vec3 b3(vec3 x,vec3 y){return clamp(1.-x*x-y,0.,1.);}
vec3 spec(float w){float x=(w-400.)/300.;if(x<0.||x>1.)return vec3(0);return b3(vec3(3.54585,2.93225,2.41593)*(x-vec3(.69549,.49228,.27699)),vec3(.02312,.15225,.52607))+b3(vec3(3.9031,3.21183,3.96587)*(x-vec3(.11748,.86755,.66077)),vec3(.84897,.88445,.73949));}
// the evening playa the foil mirrors: dust below, a bright horizon, deep sky above
float pk(float x,float w){return exp(-x*x/(w*w));}
vec3 env(vec3 r){float y=r.y;vec3 s=mix(vec3(1.,.72,.46),vec3(.2,.27,.5),smoothstep(0.,.75,y));vec3 g=mix(vec3(.62,.44,.32),vec3(.12,.09,.1),smoothstep(0.,-.7,y));vec3 e=mix(g,s,smoothstep(-.03,.03,y));e+=vec3(1.,.82,.55)*exp(-abs(y)*9.)*.9;e*=.55;e+=vec3(1.,.9,.72)*1.9*pk(r.x-r.y*.35-.28,.13)+vec3(.55,.75,1.)*1.1*pk(r.x+r.y*.5+.5,.16);return e;}
void main(){vec4 C=texture2D(c,t);if(uShadow>0.){float a=texture2D(c,t,4.).a*.5+texture2D(c,t,3.).a*.5;gl_FragColor=vec4(0,0,0,a*.55*uA*(1.-smoothstep(-.02,.075,length(max(abs(t-.5)-.5,0.)))));return;}
if(C.a<.02)discard;C.rgb/=C.a;
vec3 V=normalize(vec3(0,0,3.1)-P);vec3 n0=normalize(uR*cn);if(dot(n0,V)<0.){float l=.55+.45*max(dot(-n0,normalize(vec3(.3,.6,.7))),0.);float g=h1(floor(t*260.))*.05;gl_FragColor=vec4((vec3(.93,.91,.86)-g)*l*C.a,C.a)*uA;return;}
float e=1.4/1024.;vec3 D=texture2D(d,t).rgb;float hx=texture2D(d,t+vec2(e,0)).g-texture2D(d,t-vec2(e,0)).g,hy=texture2D(d,t+vec2(0,e)).g-texture2D(d,t-vec2(0,e)).g;float F=D.r;
// fine grain of the vinyl, so nothing is perfectly flat
float gr=h1(floor(t*700.))-.5;vec3 Nl=normalize(vec3(-hx*1.5+gr*.02,hy*1.5+gr*.02,1.));float cr=cos(uRot),sr=sin(uRot);Nl.xy=mat2(cr,sr,-sr,cr)*Nl.xy;vec3 N=normalize(uR*Nl+(n0-uR[2]));
// shards: cracked ice
float ang=D.b;vec3 sn=vec3(0);if(uG.x>0.){vec2 g=t*uG.x,ip=floor(g),fp=fract(g);float m=9.;vec2 id=ip;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 o=vec2(float(i),float(j)),q=o+h2(ip+o)-fp;float l=dot(q,q);if(l<m){m=l;id=ip+o;}}vec2 r=h2(id+3.3);ang+=(r.x-.5)*uG.y;sn=vec3((r-.5)*uG.z,0.);}
N=normalize(N+sn*F);float a=ang*3.14159+uRot;vec2 T=vec2(cos(a),sin(a)),X=vec2(-T.y,T.x);
N=normalize(N+vec3(T*.16,0.)*F*(1.-step(.001,uG.x)));
vec3 L0=normalize(vec3(uL.x*1.1-.25,uL.y*1.1+.55,1.1)),L1=normalize(vec3(-.9-uL.x*.4,-.25+uL.y*.5,.9)),L2=normalize(vec3(.8,-.5-uL.y*.6,1.2));
vec3 di=vec3(0);for(int k=0;k<3;k++){vec3 L=k==0?L0:k==1?L1:L2;float I=k==0?1.:k==1?.7:.55;vec2 H=L.xy+V.xy-N.xy*(1.6);float u=abs(dot(H,T)),s=dot(H,X);float f=exp(-s*s*uF.y*2.2);vec3 q=vec3(0);for(int o=1;o<4;o++)q+=spec(uF.x*u/float(o))*(1.15-.22*float(o));q+=vec3(1.,.96,.9)*exp(-u*u*160.)*.9;di+=q*f*I;}
// pearl
vec3 pe=.5+.5*cos(6.283*(vec3(0.,.33,.67)+ang*1.3+dot(N.xy-V.xy,vec2(1.7,1.2))*1.6+t.y*.5));
// glitter in two sizes
vec3 gl=vec3(0);for(int k=0;k<2;k++){vec2 g=t*(k==0?95.:210.);vec2 id=floor(g),r=h2(id+float(k)*17.);vec2 o=fract(g)-.5-(r-.5)*.5;float dot_=smoothstep(.42,.12,length(o));vec3 m=normalize(N+vec3((h2(id+5.1)-.5)*1.1,0.));float s=max(pow(max(dot(m,normalize(L0+V)),0.),420.),.8*pow(max(dot(m,normalize(L1+V)),0.),420.));gl+=s*dot_*mix(vec3(1.),.6+.6*cos(6.283*(r.x+vec3(0,.33,.67))),.55)*(k==0?3.2:2.2);}
vec3 alb=pow(C.rgb,vec3(1.9));float df=.5+.5*max(dot(N,L0),0.);vec3 pr=alb*df*1.12;
vec3 rf=reflect(-V,N);vec3 en=env(normalize(rf+vec3(uL*.55,0.)));
vec3 tint=mix(alb*1.7+.02,vec3(dot(alb,vec3(.33))+.35),.16);
di*=di*.9+.25;vec3 fo=alb*(.24+.22*df)+tint*en*.62*uG.w+di*(tint*1.1+.1)*uF.z+gl*uF.w*(.4+tint);
fo=mix(fo,fo*(.6+pe)+pe*tint*.35,uP);
vec3 col=mix(pr,fo,F);
// clear coat over everything
float fr=.035+.5*pow(1.-max(dot(N,V),0.),4.);vec3 Ng=normalize(N*.25+n0*.75);vec3 rg=reflect(-V,Ng);float band=smoothstep(.03,.0,abs(rg.x*.8+rg.y*.6-uL.x*.5-uL.y*.35-.22)-.05)*.5+smoothstep(.012,.0,abs(rg.x*.8+rg.y*.6-uL.x*.5-uL.y*.35-.34)-.008)*.35;
col+=env(rg)*fr*.5+band*.085*vec3(1.,.97,.92)+pow(max(dot(Ng,normalize(L0+V)),0.),900.)*.8;
col*=1.12;col=mix(col,1.-.35*exp(-(col-.65)/.35),step(.65,col));col=pow(max(col,0.),vec3(1./2.1));gl_FragColor=vec4(col*C.a,C.a)*uA;}`;
// F: line spacing in nm, how narrow the streaks are, strength, glitter.  G: shards, how much they turn the foil, how much they tip, mirror
const KIND={mariposa:{F:[1750,2.6,2.6,.6],G:[0,0,0,.7]},naga:{P:.8,F:[1500,2.2,1.4,.7],G:[0,0,0,.9]},raygun:{F:[1900,3.2,1.5,1.1],G:[13,.9,.34,.9]},babayaga:{F:[1350,2.2,2.3,.4],G:[0,0,0,1]},airpusher:{F:[1100,7,.55,.55],G:[0,0,0,1.5]},pulpo:{F:[1600,3,1.7,.6],G:[0,0,0,1.05]},mayan:{F:[1500,4,1.1,.25],G:[0,0,0,1.5]},ghost:{F:[1700,2.8,2,.9],G:[0,0,0,1]},burnstream:{F:[1400,4,1.5,.3],G:[0,0,0,1.4]},mecanico:{F:[1250,4,1,.5],G:[0,0,0,1.35]},robotheart:{F:[1600,2.2,2,.3],G:[9,.9,.3,1]},paraluna:{F:[1900,2.4,2.3,1.2],G:[0,0,0,.9]},serpent:{F:[1450,3,1.2,.5],G:[0,0,0,1.1]},believe:{F:[1650,2.4,1.6,.4],G:[0,0,0,1]},lighthouse:{F:[1550,2.6,1.5,.4],G:[0,0,0,1]},shrumen:{P:.5,F:[1800,2.4,1.8,.5],G:[0,0,0,1.1]},plane:{F:[1200,7,.45,.3],G:[0,0,0,1.6]}};
export function makeFoil(cv){const g=cv.getContext('webgl',{alpha:true,antialias:true,premultipliedAlpha:true,preserveDrawingBuffer:false});if(!g)return null;
 const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(o));return o},pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,VS));g.attachShader(pr,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(pr);if(!g.getProgramParameter(pr,g.LINK_STATUS))throw Error(g.getProgramInfoLog(pr));g.useProgram(pr);
 const U={};for(const n of['uC','uV','uS','uPeel','uLift','uRot','uR','uShadow','c','d','uL','uT','uA','uF','uG','uP'])U[n]=g.getUniformLocation(pr,n);
 const n=44,v=[],ix=[];for(let j=0;j<=n;j++)for(let i=0;i<=n;i++)v.push(i/n-.5,j/n-.5);for(let j=0;j<n;j++)for(let i=0;i<n;i++){const a=j*(n+1)+i;ix.push(a,a+1,a+n+1,a+1,a+n+2,a+n+1)}
 g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array(v),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(pr,0,'p0');g.vertexAttribPointer(g.getAttribLocation(pr,'p0'),2,g.FLOAT,false,0,0);g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),g.STATIC_DRAW);
 g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);g.uniform1i(U.c,0);g.uniform1i(U.d,1);const T={};let gone=false;
 const tex=im=>{const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);for(const k of[g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T])g.texParameteri(g.TEXTURE_2D,k,g.CLAMP_TO_EDGE);const x=g.getExtension('EXT_texture_filter_anisotropic');if(x)g.texParameterf(g.TEXTURE_2D,x.TEXTURE_MAX_ANISOTROPY_EXT,4);return t};
 const load=(s,m)=>new Promise((y,n)=>{const i=new Image;i.onload=()=>{if(!m||i.width<=m)return y(i);const c=document.createElement('canvas'),q=c.getContext('2d');c.width=c.height=m;q.imageSmoothingQuality='high';q.drawImage(i,0,0,m,m);y(c)};i.onerror=n;i.src=s});
 return{has:id=>!!T[id],// m: pictures larger than this are made smaller, to save the card's memory. A name that ends in + is the same sticker, sharper
  async add(id,c,d,m){if(T[id])return;const[a,b]=await Promise.all([load(c,m),load(d,m)]);if(!gone)T[id]=[tex(a),tex(b)]},drop(id){if(T[id])for(const t of T[id])g.deleteTexture(t);delete T[id]},free(){gone=true;for(const k in T)this.drop(k);const x=g.getExtension('WEBGL_lose_context');if(x)x.loseContext()},
  begin(w,h,r){const W=Math.round(w*r),H=Math.round(h*r);if(cv.width!=W||cv.height!=H){cv.width=W;cv.height=H}g.viewport(0,0,W,H);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT|g.DEPTH_BUFFER_BIT);g.uniform2f(U.uV,w,h);this.w=w;this.h=h},
  // x,y,size in css pixels; rx,ry tilt; rot; peel 0..1; lift above the page
  draw(id,{x,y,size,rx=0,ry=0,rot=0,peel=0,lift=0,a=1,lx=0,ly=0}){const t=T[id],K=KIND[id.replace('+','')];if(!t||gone)return;for(const i of[0,1]){g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,t[i])}
   const cx=Math.cos(rx),sx=Math.sin(rx),cy=Math.cos(ry),sy=Math.sin(ry);g.uniformMatrix3fv(U.uR,false,[cy,sx*sy,-cx*sy, 0,cx,sx, sy,-sx*cy,cx*cy]);
   g.uniform2f(U.uC,x-this.w/2,this.h/2-y);g.uniform1f(U.uS,size);g.uniform1f(U.uPeel,peel);g.uniform1f(U.uLift,lift);g.uniform1f(U.uRot,rot);g.uniform2f(U.uL,lx,ly);g.uniform1f(U.uA,a);g.uniform4fv(U.uF,K.F);g.uniform4fv(U.uG,K.G);g.uniform1f(U.uP,K.P||0);
   g.disable(g.DEPTH_TEST);g.uniform1f(U.uShadow,1);g.drawElements(g.TRIANGLES,ix.length,g.UNSIGNED_SHORT,0);g.clear(g.DEPTH_BUFFER_BIT);g.enable(g.DEPTH_TEST);g.depthFunc(g.LEQUAL);g.uniform1f(U.uShadow,0);g.drawElements(g.TRIANGLES,ix.length,g.UNSIGNED_SHORT,0)}}}
