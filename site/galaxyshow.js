// The new Mayan Warrior's light show. The builders list 17 moving lights, eight 30 W lasers, one 400 W laser and LED screens; all of
// them are here and follow the car's song: one look per eight bars, a new pose on the beat, everything at once on the drop.
// Looks come from photos and one video of real shows. The order of the looks and the moves between them are ours.
import * as THREE from 'three';
const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),sm=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
export const uSh={value:new THREE.Vector4(0,0,0,0)},uNe={value:new THREE.Vector4(1,.6,.3,0)};
// the 17 moving lights: where the base is, which way the lamp rests by day, which way it is mounted, size
const HEADS=[[1.95,3.42,-3.02,0.191,0.477,-0.858,0.0,1.0,-0.0,0.55],[-1.95,3.42,-3.02,-0.191,0.477,-0.858,0.0,1.0,-0.0,0.55],[2.45,8.2,1.12,0.0,0.932,-0.362,0.0,1.0,-0.0,1.2],[3.24,7.33,1.12,0.393,0.889,-0.234,1.0,0.0,-0.0,1.1],[2.43,6.55,1.12,0.0,-0.966,-0.26,0.0,-1.0,-0.0,1.15],[-2.45,8.2,1.12,0.0,0.932,-0.362,0.0,1.0,-0.0,1.2],[-3.24,7.33,1.12,0.0,0.967,-0.254,-1.0,0.0,-0.0,1.1],[-2.43,6.55,1.12,0.342,-0.908,-0.244,0.0,-1.0,-0.0,1.15],[0.0,12.98,1.12,0.0,0.989,-0.148,0.0,1.0,-0.0,1.25],[0.84,12.05,1.12,0.709,0.689,-0.148,1.0,0.0,-0.0,1.1],[-0.84,12.05,1.12,-0.709,0.689,-0.148,-1.0,0.0,-0.0,1.1],[7.14,7.42,-1.42,0.0,0.975,-0.221,1.0,0.0,-0.0,1.2],[5.54,7.42,-1.42,0.0,0.975,-0.221,-1.0,0.0,-0.0,1.2],[6.24,8.15,-1.75,-0.617,0.746,-0.249,0.0,1.0,-0.0,1.25],[-5.54,7.42,-1.42,0.0,0.975,-0.221,1.0,0.0,-0.0,1.2],[-7.14,7.42,-1.42,0.0,0.975,-0.221,-1.0,0.0,-0.0,1.2],[-6.44,8.15,-1.75,0.617,0.746,-0.249,0.0,1.0,-0.0,1.25]];
// group and side of each: 0 booth, 1 side diamonds, 2 top diamond, 3 speaker towers. n runs from -1 to 1 across the car
const GR=HEADS.map(h=>Math.abs(h[0])>5?3:h[1]>11?2:h[1]<4?0:1);
// the eight lasers, found in a video of the night show: one in the middle of each diamond, one on each speaker tower, one low at each end
const LAS=[[0,12.15,.86],[0,8.62,.76],[-2.43,7.36,.88],[2.43,7.36,.88],[-6.24,8.4,-1.75],[6.44,8.4,-1.75],[-7.1,3.7,-2.85],[7.1,3.7,-2.85]],NL=5,NH=HEADS.length,N=NH+LAS.length*NL;
// one look per part of the song. s: screen picture, a and b: its colours, n: lamp bars, ch: do the bars chase, c and d: light beams, l: laser colour,
// ln: laser lines, nl: how many from each laser, sh: flat laser sheets, w: how wide they open, e: how far they lean outwards, pose: what the moving lights do
const TQ=[.04,.58,.64],LOOK=[
 {s:0,a:[.10,.16,1],b:[.50,.16,1],n:[1,.30,.06],ch:0,c:[.30,.88,1],d:[.62,.90,1],l:TQ,ln:0,nl:3,sh:0,w:.5,e:.4,pose:'vee',bw:2.6},             // groove: stars on dark screens, two beams in a V
 {s:1,a:[.02,.17,1],b:[.35,.80,1],n:[1,.52,.14],ch:0,c:[.16,.42,1],d:[.40,.70,1],l:[.05,.34,1],ln:.7,nl:2,sh:0,w:.45,e:.7,pose:'open'},         // bass: blue screens, blue beams
 {s:6,a:[1,.84,.96],b:[1,.05,.10],n:[.05,.035,.05],ch:0,c:[1,.84,.66],d:[1,.90,.80],l:TQ,ln:0,nl:3,sh:0,w:.5,e:.4,pose:'vee',bw:2},             // chords: white maze, red hull, pale V
 {s:0,a:[.12,.22,1],b:[.55,.40,1],n:[1,.56,.20],ch:0,c:[.30,.88,1],d:[.62,.90,1],l:TQ,ln:1.25,nl:5,sh:0,w:.62,e:.50,pose:'dark'},                // full: all eight lasers, dark screens
 {s:3,a:[1,.03,.17],b:[1,.22,.55],n:[.80,.84,1],ch:1,c:[.60,.18,1],d:[.85,.40,1],l:[.42,.07,1],ln:.3,nl:2,sh:1,w:.85,e:.35,pose:'cross'},          // full: magenta screens, violet sheets
 {s:7,a:[.24,.09,.55],b:[.10,.35,.70],n:[1.1,.42,2.3],ch:0,c:[.10,.80,.80],d:[.20,.55,1],l:[.02,.62,.66],ln:0,nl:3,sh:.9,w:.55,e:.35,pose:'lift',bw:1.7}, // break: only the lamp bars, then slow teal sheets
 {s:4,a:[1,.42,.08],b:[1,.86,.60],n:[1,.88,.70],ch:1,c:[1,.86,.70],d:[.60,.85,1],l:TQ,ln:.9,nl:3,sh:0,w:.30,e:.95,pose:'gather'},               // build: bars climb, beams close in
 {s:5,a:[.02,.20,1],b:[1,.26,.03],n:[.70,.86,1],ch:1,c:[.18,.48,1],d:[1,.50,.16],l:[.05,.45,1],ln:1.2,nl:5,sh:.55,w:.80,e:.45,pose:'punch'},       // drop: blue against orange, everything on
 // every second time round the chords and the first full part are gold instead
 {s:1,a:[1,.34,.03],b:[1,.74,.30],n:[1,.80,.52],ch:0,c:[1,.66,.34],d:[1,.80,.55],l:[1,.45,.08],ln:0,nl:3,sh:0,w:.5,e:.4,pose:'breathe'},
 {s:2,a:[1,.34,.03],b:[1,.74,.30],n:[1,.88,.70],ch:0,c:[.22,.70,1],d:[.40,.85,1],l:[.08,.55,1],ln:1.1,nl:5,sh:0,w:.70,e:.45,pose:'wave'}];
// where a lamp points: a sideways, e up. n: place across the car, s: side, q: beats into this part, i: which lamp
const POSE={
 dark:(n,s,q,i,g)=>[s*(.98+.10*Math.sin(q*.2)),.86,g==3&&Math.abs(n)>.95?.22:0],
 vee:(n,s,q,i,g)=>[s*(.98+.10*Math.sin(q*.2)),.86+.05*Math.sin(q*.17+s),g==3&&Math.abs(n)>.95?1:g==2?.22:0],
 open:(n,s,q,i,g)=>{const k=Math.floor(q/4)%4;return[[n*.5,n*1.25,-n*.6,n*.95][k],[.95,.55,.80,.40][k]+.10*(i%3),g==0?.5:.85]},
 breathe:(n,s,q,i,g)=>[n*(.75+.45*Math.sin(q*Math.PI/16)),.72+.22*Math.sin(q*Math.PI/16+n*1.5)+(g==2?.25:0),.62],
 wave:(n,s,q,i)=>[n*.95+.35*Math.sin(q*Math.PI/4),.62+.40*Math.sin(q*Math.PI/4+n*2.6+i*.3),1],
 cross:(n,s,q,i)=>{const k=Math.floor(q/2)%4;return[[-n*1.15,n*1.05,s*.15+n*.2,-n*.55][k],[.62,.42,1.15,.85][k]+.07*(i%4),.9]},
 lift:(n,s,q,i)=>{const k=sm(q/28);return[n*(.05+1.05*k),1.5-.95*k+.06*Math.sin(q*.3+i),.75*sm((q-14)/5)]},
 gather:(n,s,q,i)=>{const k=sm(q/30);return[n*(1.25-1.75*k),.35+.80*k,Math.floor(q*(q<16?1:2)+i)%3?.35:1.1]},
 punch:(n,s,q,i)=>{const k=Math.floor(q)%8,o=Math.floor(q/16)%2;return[[n*1.3,-n*.8,n*.4,s*(.9+.2*(i%3)),-n*1.25,n*1.1,-n*.3,n*.9][k]*(o?-1:1),[.40,.75,1.2,.50,.62,.30,1.05,.70][k]+.09*(i%3),1.15]}};
// the screens. vEU is in metres on the car: x sideways, y up. uSh: picture now, picture next, how far between them, beats
export const MLED=`vec2 gP=vEU*26.,cP=floor(gP),fP=fract(gP)-.5;float fw=fwidth(gP.x)+fwidth(gP.y),px=mix(smoothstep(.48,.30,max(abs(fP.x),abs(fP.y)))*1.5,1.,clamp(fw*1.5-.35,0.,1.)),far=clamp(fw*.9-.5,0.,1.);vec2 q=vec2(cP.x/26.,1.-cP.y/26.);float t=uTime,ph=uSh.w;vec3 A=uG0,B=uG1,A2=A*A,ac=vec3(0.);
  float w=sin(q.x*1.9+t*.5+sin(q.y*1.3-t*.35)*1.6)+sin(q.y*2.6-t*.9+sin(q.x*1.1+t*.2)*1.9)+sin((q.x-q.y)*4.3+t*.7)*.6;w=smoothstep(-1.5,2.2,w);w=w*w;
  float h=fract(sin(dot(cP,vec2(12.9898,78.233)))*43758.5453),tw=pow(.5+.5*sin(t*(1.5+4.*h)+h*40.),7.)*step(.72,fract(h*57.3));tw=mix(tw,.055,far);float dm=abs(q.x)+abs(q.y-5.6);
  for(int k=0;k<2;k++){float am=k==0?1.-uSh.z:uSh.z;if(am<.004)continue;int s=int((k==0?uSh.x:uSh.y)+.5);vec3 a;
   if(s==0){vec2 u=(q+vec2(t*.30,-t*.17))*7.,c=floor(u),f=fract(u)-.5;float r=fract(sin(dot(c,vec2(41.3,289.1)))*4375.85),r2=fract(r*91.7),d=length(f-(vec2(r2,fract(r*37.1))-.5)*.5);float st=step(.58,r)*smoothstep(mix(.20,.34,r2)+far*.15,.05,d)*(.45+.55*sin(t*(1.+3.*r2)+r*30.));
    vec2 v=vec2(q.x*.8+q.y*.6,q.y*.8-q.x*.6);float y=floor(v.y*11.),rr=fract(sin(y*78.2)*4375.5),tr=fract(v.x*.22-t*(.10+.16*rr)+rr*7.);float cm=step(.80,rr)*pow(tr,9.);a=A2*.05+(mix(A,B,r2)*st*2.2+mix(A,vec3(.7,.85,1.),.35)*cm*2.6)*(1.+uBeat*.6);}
   else if(s==1){float r=length(q-vec2(0.,4.2)),wave=smoothstep(.75,1.,sin(r*2.2-ph*1.5708))*(.25+uBeat*.9);a=mix(A2*.06,mix(A2*1.1,B,w*w*.22),w)+B*(tw*3.4+wave*.5*w);}
   else if(s==2){float b=pow(.5+.5*cos(6.28318*(dm*.40-ph*.25)),3.);a=A2*(.08+1.05*b)+B*(pow(b,7.)*.55+tw*1.4*b);}
   else if(s==3){float b=smoothstep(.0,.9,fract(q.y*.16+abs(q.x)*.05-ph*.125));a=A*(.10+.80*b*b)*(.6+.7*w)+B*(pow(b,14.)*.9+tw*.9);}
   else if(s==4){float b=pow(fract(dm*.30+ph*.5),5.),g=step(.5,fract(q.x*2.2))*.35+.65;a=A2*.06+mix(A,B,b)*b*1.25*g;}
   else if(s==6){float S=sin(q.x*24.+3.1*sin(q.y*3.7+t*.31)+2.3*sin(q.x*2.9-q.y*5.3+t*.23)+t*.5)+.55*sin(q.y*27.+2.7*sin(q.x*4.3-t*.27)+2.*sin(q.x*3.1+q.y*2.3)-t*.4);
    float fz=smoothstep(1.1,2.4,fw*.38),z=mix(smoothstep(-.85,-.1,S),.72,fz),x=abs(q.x),hull=step(q.y,4.3)*smoothstep(2.7,4.6,x+(q.y<3.62?1.3:0.)),d=mix(step(.45,fract((q.x+q.y)*2.6-t*.5)),.55,fz),mid=smoothstep(3.6,4.6,x)*(1.-smoothstep(5.8,6.6,x));
    a=mix(A*(.35+1.75*z),mix(B*(.35+.5*z),B*.10+B*1.2*d,mid)+vec3(1.,.8,.85)*pow(z,3.)*.55*(1.-mid)*step(6.,x),hull)*(.85+.3*uBeat);}
   else if(s==7)a=A2*.012;
   else{float b=step(.5,fract(dm*.26-floor(ph)*.5-.12)),e=abs(fract(dm*.52-floor(ph)-.24)-.5);a=mix(A*.95,B*.80,b)*(.35+.65*w+uBeat*.55)+vec3(1.)*smoothstep(.44,.5,e)*.35;}
   ac+=a*am;}
  vec3 a=max(mix(vec3(dot(ac,vec3(.3,.6,.1))),ac,1.4),0.);diffuseColor.rgb*=mix(1.,.3,smoothstep(0.,.25,emissiveK));e=a*emissiveK*px*(1.+uBeat*.45);`;
export const NEO=`float ch=pow(.5+.5*cos(6.28318*(vEP.y*.33+abs(vEP.x)*.16-uSh.w*.5)),4.);e=uNe.rgb*emissiveK*mix(.70+.18*sin(vEP.y*3.1-uTime*1.7),.12+1.5*ch,uNe.w)*(1.+uBeat*1.1);`;
const NOISE='uniform sampler2D uNz;uniform vec3 uW;float smk(vec3 p){vec2 a=p.xy*.021+p.z*vec2(.013,.017)-uW.x*vec2(.006,.002),b=p.zy*.055+p.x*.03+uW.x*vec2(.004,-.003);return .45+.9*texture2D(uNz,a).r*(.5+texture2D(uNz,b).r);}';
const add=o=>new THREE.ShaderMaterial(Object.assign({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending},o));
const inst=(g,list,n)=>{const o={};for(const k of list){const a=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute(k,a);o[k]=a}return o};
export class Show{
 constructor(mid,uNz,wind,dark){this.mid=mid;this.group=new THREE.Group();const u=this.u={uK:{value:0},uPx:{value:.001},uNz,uW:wind};
  const quad=()=>{const g=new THREE.InstancedBufferGeometry();g.setIndex([0,1,2,2,1,3]);g.setAttribute('position',new THREE.Float32BufferAttribute([-1,0,0,1,0,0,-1,1,0,1,1,0],3));return g};
  // light beams and laser lines: flat strips that turn to the camera, all in one draw
  const g=quad();this.A=inst(g,['iO','iD','iC'],N);this.B=new THREE.Mesh(g,add({uniforms:u,vertexShader:`attribute vec4 iO,iD,iC;uniform float uPx;varying vec3 vC,vP;varying vec2 vU;varying float vS;
void main(){vec3 o=iO.xyz,d=iD.xyz;float L=iO.w,y=position.y*L;vec3 p=o+d*y,v=cameraPosition-p,s=cross(d,v);s/=max(length(s),1e-4);float w=iD.w+y*iC.w,m=length(v)*uPx*1.3,W=max(w,m);vC=iC.rgb*w/W;vU=vec2(position.x,position.y);vS=iC.w;p+=s*position.x*W;vP=p;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);if(dot(iC.rgb,iC.rgb)<1e-6)gl_Position=vec4(2.,2.,2.,1.);}`,
   fragmentShader:`varying vec3 vC,vP;varying vec2 vU;varying float vS;uniform float uK;${NOISE}
void main(){float x=abs(vU.x),c=clamp(1.-x,0.,1.);float b=c*c*(3.-2.*c)*.55+exp(-x*x*22.)*.75;gl_FragColor=vec4(vC*uK*b*pow(clamp(1.-vU.y,1e-4,1.),1.5)*smoothstep(0.,.006,vU.y)*smk(vP),1.);}`}));
  // laser sheets: open fans of light, brightest when you look along them
  const sg=new THREE.InstancedBufferGeometry(),P=[],I=[];for(let i=0;i<=16;i++){P.push(i/8-1,0,0,i/8-1,1,0);if(i<16){const k=i*2;I.push(k,k+1,k+2,k+2,k+1,k+3)}}sg.setIndex(I);sg.setAttribute('position',new THREE.Float32BufferAttribute(P,3));
  this.C=inst(sg,['iO','iD','iS','iC'],LAS.length);this.S=new THREE.Mesh(sg,add({uniforms:u,vertexShader:`attribute vec4 iO,iD,iS,iC;varying vec3 vC,vP,vN;varying vec2 vU;
void main(){float a=position.x*iS.w;vec3 d=iD.xyz*cos(a)+iS.xyz*sin(a),p=iO.xyz+d*position.y*iO.w;vC=iC.rgb;vU=position.xy;vP=p;vN=cross(iD.xyz,iS.xyz);gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);if(dot(iC.rgb,iC.rgb)<1e-6)gl_Position=vec4(2.,2.,2.,1.);}`,
   fragmentShader:`varying vec3 vC,vP,vN;varying vec2 vU;uniform float uK;${NOISE}
void main(){float g=abs(dot(normalize(cameraPosition-vP),normalize(vN)));float f=.10/(g+.09),y=vU.y,k=smk(vP);gl_FragColor=vec4(vC*uK*f*k*k*(1.-.45*vU.x*vU.x)*smoothstep(1.,.80,abs(vU.x))*(.35/(y*7.+.35)+.10)*(1.-y)*smoothstep(0.,.004,y),1.);}`}));
  // the lamps themselves: a hot spot that flares when a beam swings past you
  const fg=quad();this.D=inst(fg,['iO','iD','iC'],NH+LAS.length);this.F=new THREE.Mesh(fg,add({uniforms:u,vertexShader:`attribute vec4 iO,iD,iC;varying vec3 vC;varying vec2 vU;varying float vF;
void main(){vec3 v=cameraPosition-iO.xyz;float D=length(v);v/=D;float f=max(0.,dot(v,iD.xyz));f=pow(f,iD.w);vF=f;vC=iC.rgb;vec3 r=normalize(cross(vec3(0.,1.,0.),v)),q=cross(v,r);vU=vec2(position.x,position.y*2.-1.);float s=iO.w*(1.+f*7.)*(1.+D*.006);vec3 p=iO.xyz+v*.12+(r*vU.x+q*vU.y)*s;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);if(dot(iC.rgb,iC.rgb)<1e-6)gl_Position=vec4(2.,2.,2.,1.);}`,
   fragmentShader:`varying vec3 vC;varying vec2 vU;varying float vF;uniform float uK;void main(){float r=length(vU);if(r>1.)discard;float c=exp(-r*r*mix(9.,60.,vF)),h=(1.-r)*(1.-r)*(1.-r);gl_FragColor=vec4((mix(vC,vec3(1.),.5)*c*(1.1+vF*2.)+vC*h*(.25+vF*.6))*uK,1.);}`}));
  let k=6;for(const m of[this.S,this.B,this.F]){m.frustumCulled=false;m.layers.set(1);m.visible=false;m.renderOrder=k++;this.group.add(m)}this.B.geometry.instanceCount=N;this.S.geometry.instanceCount=LAS.length;this.F.geometry.instanceCount=NH+LAS.length;
  if(mid)this.group.add(mid);
  this.heads=dark?makeHeads(dark):null;
  this.H=HEADS.map((h,i)=>({p:V(h[0],h[1],h[2]),rest:V(h[3],h[4],h[5]),d:V(h[3],h[4],h[5]),up:V(h[6],h[7],h[8]),s:h[9],g:GR[i],n:Math.max(-1,Math.min(1,h[0]/7)),sd:Math.sign(h[0])||(i%2?1:-1),k:0,side:V(1,0,0),o:V()}));
  this.look=2;this.prev=2;this.mx=0;this.col={a:[1,.34,.03],b:[1,.74,.30],n:[1,.8,.5],c:[1,.7,.4],d:[1,.8,.5],l:[1,.5,.1]};this.ln=this.sh=this.ch=0;this.w=.5;this.e=.4;this.bw=1;this.moved=1;this.turn()}
 // steps: where the song is, in sixteenths. on: how much of the show can be seen (night 1, dusk less). big: the Lasers button
 tick(o){const{dt,beat,big,calm,body,cam,gl,px,hl}=o,on=o.on,steps=this.at??o.steps,bar=steps/16,sec=((Math.floor(bar/8)%16)+16)%16,L_=sec==10?8:sec==11?9:sec%8,q=((steps/4)%32+32)%32,ph=(steps/4)%64;
  if(L_!=this.look){this.prev=this.look;this.look=L_;this.mx=0}this.mx=Math.min(1,this.mx+dt*1.7);const K=LOOK[this.look],r=1-Math.exp(-dt*5);
  for(const k in this.col)for(let j=0;j<3;j++)this.col[k][j]+=(K[k][j]-this.col[k][j])*r;this.ln+=(Math.max(K.ln,big*.9)-this.ln)*r;const late=this.look==5?sm((q-14)/5):1;this.sh+=(Math.max(K.sh*late,big*(K.ln>.7?.35:.55))-this.sh)*r;this.ch+=((calm?0:K.ch)-this.ch)*r;this.w+=(K.w-this.w)*r;this.e+=(K.e-this.e)*r;this.bw+=((K.bw||1)-this.bw)*r;
  uSh.value.set(LOOK[this.prev].s,K.s,sm(this.mx),calm?Math.floor(ph/8)*8:ph);uNe.value.set(...this.col.n,this.ch);
  const vis=on>.02&&o.show;for(const m of[this.B,this.S,this.F])m.visible=vis;if(this.S.visible)this.S.visible=this.sh>.02;if(this.heads)this.heads.visible=o.root;
  if(!o.root)return;
  // the lamps swing like real ones: quick, but never a jump
  const f=1-Math.exp(-dt*(K.pose=='punch'||K.pose=='cross'?9:4.5)),slow=calm?.25:1,T=this.T||(this.T=V());let mv=0;
  this.H.forEach((h,i)=>{let k=0;if(vis){const[a,e,b]=POSE[K.pose](h.n,h.sd,q*slow,i,h.g),E=Math.max(.06,Math.min(1.56,e));T.set(Math.sin(a)*Math.cos(E),Math.sin(E),-Math.cos(a)*Math.cos(E));if(h.up.y<-.5)T.y=Math.min(T.y,.35);k=Math.max(b,big*.6)}else T.copy(h.rest);
   if(h.up.y>-.5||T.y<.36)T.normalize();const c=h.d.dot(T);if(c<.99999){if(c<-.98)h.d.x+=.05;h.d.lerp(T,f).normalize();mv=1}h.k+=(k-h.k)*f});
  if(mv||this.moved){this.moved=mv;this.turn()}
  if(!vis)return;const M=body.matrixWorld,P=this.P||(this.P=V()),D=this.Q||(this.Q=V()),Cc=this.Cc||(this.Cc=new THREE.Color()),{A,C,D:Z}=this;this.u.uK.value=on*hl;this.u.uPx.value=px;const c=this.col,hit=(p,d,L)=>d.y<-.012?Math.min(L,p.y/-d.y):L;
  this.H.forEach((h,i)=>{P.copy(h.o).applyMatrix4(M);D.copy(h.d).transformDirection(M);const u=(i%2&&h.g!=0)?c.d:c.c,k=h.k*(.72+.75*beat),L=hit(P,D,230),s=h.s;A.iO.setXYZW(i,P.x,P.y,P.z,L);A.iD.setXYZW(i,D.x,D.y,D.z,.10*s*this.bw);A.iC.setXYZW(i,u[0]*k*.62,u[1]*k*.62,u[2]*k*.62,.0085*this.bw);
   Z.iO.setXYZW(i,P.x,P.y,P.z,.20*s);Z.iD.setXYZW(i,D.x,D.y,D.z,24);Z.iC.setXYZW(i,u[0]*k,u[1]*k,u[2]*k,0);if(gl&&k>.02)gl.beam(P,D,L,Cc.setRGB(...u),k*on*.22,L<229?.6:0)});
  // each laser throws a few lines that open and close together and turn slowly. The two low ones are the strongest, and their first line sweeps on its own
  const S2=this.S2||(this.S2=V()),tq=calm?1:q*Math.PI/16,nl=big>0?5:K.nl;this.nl=(this.nl??nl)+(nl-(this.nl??nl))*r;LAS.forEach((l,j)=>{P.set(...l).applyMatrix4(M);const low=j>5,tower=j>3,sd=Math.sign(l[0])||(j?-1:1),
    ca=tower?sd*(this.e+.32*Math.sin(tq*2+(low?0:1.1))):(j<2?.30*sd*Math.sin(tq*2+j):sd*(this.e*.55+.22*Math.sin(tq*2+.6))),W=this.w*(.72+.28*Math.cos(tq*2+j*.35))*(tower?1:.75),lk=this.ln*(low?1.35:tower?1:.62)*(.80+.55*beat);
   for(let m=0;m<NL;m++){const i=NH+j*NL+m,on1=Math.max(0,Math.min(1,this.nl-m)),k=lk*on1,own=low&&m==0;let a=own?sd*(.10+.85*Math.sin(tq*2-.5)):ca+(((m*2)%5)-2)/2*W+.05*Math.sin(tq*3+m*2+j);a=Math.max(-1.47,Math.min(1.47,a));
    D.set(Math.sin(a),Math.cos(a),-.34+.16*Math.sin(tq+m*1.7+j)).normalize().transformDirection(M);const L=hit(P,D,280),w=own?2.3:low?1.35:1;A.iO.setXYZW(i,P.x,P.y,P.z,L);A.iD.setXYZW(i,D.x,D.y,D.z,.032*w);A.iC.setXYZW(i,c.l[0]*k,c.l[1]*k,c.l[2]*k,.0008*w);if(gl&&k>.03&&m<3)gl.beam(P,D,L,Cc.setRGB(...c.l),k*on*.36,0)}
   // sheets: the same lasers drawing a whole fan, from the towers, the low ends and the top diamond
   const hv=tower||j==0,a=ca*.8,roll=(sd*.35+.35*Math.sin(tq*2+j*.9))*(j?1:.4);D.set(Math.sin(a),Math.cos(a),-.45).normalize();S2.set(Math.cos(a),-Math.sin(a),0);P2.crossVectors(S2,D).normalize();S2.multiplyScalar(Math.cos(roll)).addScaledVector(P2,Math.sin(roll));D.transformDirection(M);S2.transformDirection(M);
   const sk=(hv?1:0)*this.sh*(.75+.45*beat);C.iO.setXYZW(j,P.x,P.y,P.z,190);C.iD.setXYZW(j,D.x,D.y,D.z,0);C.iS.setXYZW(j,S2.x,S2.y,S2.z,W*(j?.62:.5));C.iC.setXYZW(j,c.l[0]*sk,c.l[1]*sk,c.l[2]*sk,0);
   const fk=Math.max(Math.min(1.2,this.ln),sk)*(low?1.7:.9),z=NH+j;D.set(-sd*.12*Math.sin(tq*2),.10+.10*Math.sin(tq*4+j),-1).normalize().transformDirection(M);Z.iO.setXYZW(z,P.x,P.y,P.z,low?.23:.14);Z.iD.setXYZW(z,D.x,D.y,D.z,low?9:14);Z.iC.setXYZW(z,c.l[0]*fk,c.l[1]*fk,c.l[2]*fk,0)});
  for(const s of[A,C,Z])for(const k in s)s[k].needsUpdate=true}
 // turn the lamp housings: yoke round its mount, lamp in the yoke
 turn(){const T=V(),F=V();if(this.heads)HG.i=0;for(const h of this.H){T.crossVectors(h.d,h.up);if(T.lengthSq()>.004){T.normalize();h.side.copy(T)}else h.side.addScaledVector(h.up,-h.side.dot(h.up)).normalize();h.o.copy(h.p).addScaledVector(h.up,.37*h.s).addScaledVector(h.d,.27*h.s)}
  const m=this.heads;if(!m)return;const p=m.geometry.attributes.position.array,n=m.geometry.attributes.normal.array;let i=0;const X=V(),Y=V(),Z=V(),C=V(),put=(g,s)=>{for(let k=0;k<g.p.length;k+=3){const a=g.p[k]*s,b=g.p[k+1]*s,c=g.p[k+2]*s,x=g.n[k],y=g.n[k+1],z=g.n[k+2];p[i]=C.x+X.x*a+Y.x*b+Z.x*c;p[i+1]=C.y+X.y*a+Y.y*b+Z.y*c;p[i+2]=C.z+X.z*a+Y.z*b+Z.z*c;n[i]=X.x*x+Y.x*y+Z.x*z;n[i+1]=X.y*x+Y.y*y+Z.y*z;n[i+2]=X.z*x+Y.z*y+Z.z*z;i+=3}};
  for(const h of this.H){C.copy(h.p);Y.copy(h.side);Z.copy(h.up);X.crossVectors(Y,Z);put(HG.yoke,h.s);C.addScaledVector(h.up,.37*h.s);X.copy(h.d);Z.crossVectors(X,Y).normalize();put(HG.lamp,h.s)}
  m.geometry.attributes.position.needsUpdate=m.geometry.attributes.normal.needsUpdate=true}
}
const P2=V();
// lamp housing: a rounded box with a dark lens rim, and a yoke of two arms. x is where the lamp looks
const HG=(()=>{const tri=(P,o)=>{for(let i=0;i<P.length;i+=3){const[a,b,c]=[P[i],P[i+1],P[i+2]],e=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],f=[c[0]-a[0],c[1]-a[1],c[2]-a[2]],n=[e[1]*f[2]-e[2]*f[1],e[2]*f[0]-e[0]*f[2],e[0]*f[1]-e[1]*f[0]],l=Math.hypot(...n)||1;for(const v of[a,b,c]){o.p.push(...v);o.n.push(n[0]/l,n[1]/l,n[2]/l)}}};
 const loft=(R,o)=>{for(let k=0;k<R.length-1;k++){const A=R[k],B=R[k+1],m=A.length;for(let i=0;i<m;i++){const j=(i+1)%m;tri([A[i],A[j],B[j],A[i],B[j],B[i]].reverse(),o)}}};
 const oct=(x,w,h,c)=>[[-w+c,-h],[w-c,-h],[w,-h+c],[w,h-c],[w-c,h],[-w+c,h],[-w,h-c],[-w,-h+c]].map(([y,z])=>[x,y,z]),lamp={p:[],n:[]},yoke={p:[],n:[]};
 loft([oct(-.20,.001,.001,0),oct(-.20,.075,.075,.02),oct(-.16,.115,.115,.035),oct(.06,.130,.130,.035),oct(.235,.118,.118,.045),oct(.235,.095,.095,.036),oct(.205,.090,.090,.034),oct(.205,.001,.001,0)],lamp);
 const box=(x,y,z,a,b,c)=>loft([[[x,y,z]].length&&sq(x-a,0,0),sq(x-a,1,1),sq(x+a,1,1),sq(x+a,0,0)].map(r=>r.map(([X,Y,Z])=>[X,y+Y*b,z+Z*c])),yoke);function sq(x,s,t){return[[x,-s,-t],[x,s,-t],[x,s,t],[x,-s,t]]}
 for(const s of[-1,1])box(0,s*.17,.23,.045,.028,.19);box(0,0,.07,.07,.195,.03);return{lamp,yoke}})();
function makeHeads(dark){const n=(HG.lamp.p.length+HG.yoke.p.length)/3*HEADS.length,g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(n*3),3).setUsage(THREE.DynamicDrawUsage));g.setAttribute('normal',new THREE.BufferAttribute(new Float32Array(n*3),3).setUsage(THREE.DynamicDrawUsage));
 g.setAttribute('uv',new THREE.BufferAttribute(new Float32Array(n*2),2));const s=dark.size||4,c=new Float32Array(n*s).fill(.05);if(s==4)for(let i=3;i<c.length;i+=4)c[i]=1;g.setAttribute('color',new THREE.BufferAttribute(c,s));const m=new THREE.Mesh(g,dark.m);m.frustumCulled=false;m.castShadow=m.receiveShadow=true;m.layers.set(1);m.name='moving heads';return m}
// where a car's song is, in sixteenths. Works with both versions of music.js, and by the clock when nothing plays
export function songAt(M,key,name,bpm,t,live){if(live&&M){const x=M.deck&&M.deck(key),n=M.c.currentTime-(M.c.outputLatency||0),C=x?x.C:M.clocks&&M.clocks[name];if(C&&C.bpm)return C.p+(n-C.t)*C.bpm/15;if(!M.deck&&M.name==name&&M.s)return M.step-(M.next-n)*M.s.bpm/15}return 256+t*bpm/15}
