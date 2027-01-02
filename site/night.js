// The people of the playa: riders on lit bikes, friends on foot, dancers at the sound cars, fire spinners and a balloon chain.
// Everyone is posed on the processor (a few joints each) and drawn from two small shapes, so a crowd costs a handful of draw calls and no downloads.
import * as THREE from 'three';
import{Lying}from'./lying.js';
import {haze,shared} from './sky.js';
import {jolt} from './bounce.js';
import {Fans,FAN_WHO} from './fans.js';
const TAU=Math.PI*2,V3=THREE.Vector3,clamp=(x,a,b)=>x<a?a:x>b?b:x,lerp=(a,b,t)=>a+(b-a)*t,ss=(x,a,b)=>{const t=clamp((x-a)/(b-a),0,1);return t*t*(3-2*t)};
const wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
let sd=4242;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},pick=a=>a[Math.floor(rnd()*a.length)],chance=p=>rnd()<p;
const lin=c=>{const k=new THREE.Color(c);return[k.r,k.g,k.b]};
// EL wire and LED strip colours
const NEON=['#00d8ff','#14ff5a','#ff1f9a','#ff6a00','#8a2bff','#1f5bff','#fff0d8','#ff2222','#c8ff14','#ff3df0'].map(lin);
const CLOTH=['#d9d0bf','#2a2624','#6f2136','#43315f','#2a5560','#94602f','#a88a3c','#6d6358','#8c3857','#38482f','#dcd6ca','#6b2a24','#35302c','#8a7a62','#3d4a63'].map(lin),FUR=['#efe9de','#6b4a34','#b98a5a','#3a2f3d','#d9568f','#5b3fae','#2aa39a','#c9c2ba'].map(lin),SKIN=['#f0c7a4','#d9a57c','#b57a50','#8a5636','#5d3823','#e5b48c'].map(lin),HAIR=['#1b1411','#4a2f1d','#8a5a2e','#c99a55','#d13b7a','#2f8fb0','#7a7a78'].map(lin),PAINT=['#c23b2e','#2f7fb8','#e0b32f','#3a8a4f','#d9d4c8','#26242a','#d2649a','#6a4fb0'].map(lin);
// what someone wears or a bike carries, one bit each
const COAT=1,COWBOY=2,FURHAT=4,PACK=8,TUTU=16,GOGGLES=32,WIRE=64,MASK=128,LONG=256,LAMP=512,CROWN=1024,TOTEM=2048,SHORTS=4096,VEST=8192;
const RIMS=1,FRAME=2,WHIP=4,BASKET=8,HEAD=16,TAIL=32,SPOKES=64;
// bones of a person. Each has a start, an end and a direction it faces
const PEL=0,TOR=1,HD=2,UA=3,FA=5,TH=7,SH=9,FT=11,ST=13,NBONE=14,PW=NBONE*2+7,BW=7;
const glsl=x=>x.toFixed(4);
class Shape{constructor(){this.p=[];this.n=[];this.b=[];this.i=[]}
 // rings: [t along the bone, half width, half depth, sideways offset, forward offset]
 loft(bone,cls,item,len,rings,seg,cap=3){if(this.lo){if(rings.length>3)rings=rings.filter((_,i)=>i%2==0||i==rings.length-1);if(bone>=UA&&bone<ST)cap=0;seg=Math.min(seg,5)}const o=this.p.length/3,R=rings.length;for(let j=0;j<R;j++){const[t,a,c,x=0,z=0]=rings[j],A=rings[Math.max(0,j-1)],B=rings[Math.min(R-1,j+1)],sl=-((B[1]+B[2]-A[1]-A[2])/2)/Math.max(1e-3,Math.abs(B[0]-A[0])*len)*Math.sign(B[0]-A[0]||1);
   for(let k=0;k<seg;k++){const w=k/seg*TAU,cs=Math.cos(w),sn=Math.sin(w);let nx=cs*c,nz=sn*a;const l=Math.hypot(nx,nz)||1;nx/=l;nz/=l;const m=Math.hypot(1,sl);this.p.push(x+cs*a,t,z+sn*c);this.n.push(nx/m,sl/m,nz/m);this.b.push(bone,cls,item,0)}}
  for(let j=0;j<R-1;j++)for(let k=0;k<seg;k++){const a=o+j*seg+k,b=o+j*seg+(k+1)%seg;this.i.push(a,a+seg,b,b,a+seg,b+seg)}
  for(const[on,j,s]of[[cap&1,0,-1],[cap&2,R-1,1]])if(on){const c=this.p.length/3,r=rings[j];this.p.push(r[3]||0,r[0],r[4]||0);this.n.push(0,s,0);this.b.push(bone,cls,item,0);for(let k=0;k<seg;k++){const a=o+j*seg+k,b=o+j*seg+(k+1)%seg;s<0?this.i.push(c,a,b):this.i.push(c,b,a)}}}
 // a thin tube along points. The shader keeps it at least a pixel wide, so wire never breaks up far away
 tube(part,cls,item,pts,r,seg,closed){const o=this.p.length/3,N=pts.length,T=new V3(),A=new V3(),B=new V3(),q=pts.map(p=>new V3(...p));let up=null;
  for(let j=0;j<N;j++){const a=q[closed?(j+N-1)%N:Math.max(0,j-1)],b=q[closed?(j+1)%N:Math.min(N-1,j+1)];T.subVectors(b,a).normalize();if(!up)up=Math.abs(T.y)<.8?new V3(0,1,0):new V3(1,0,0);A.crossVectors(T,up).normalize();B.crossVectors(A,T);up.copy(B);
   for(let k=0;k<seg;k++){const w=k/seg*TAU,c=Math.cos(w),s=Math.sin(w);this.p.push(q[j].x,q[j].y,q[j].z);this.n.push(A.x*c+B.x*s,A.y*c+B.y*s,A.z*c+B.z*s);this.b.push(part,cls,item,r)}}
  for(let j=0;j<(closed?N:N-1);j++)for(let k=0;k<seg;k++){const a=o+j*seg+k,b=o+j*seg+(k+1)%seg,c=o+((j+1)%N)*seg+k,d=o+((j+1)%N)*seg+(k+1)%seg;this.i.push(a,b,c,b,d,c)}}
 box(part,cls,item,c,h){const o=this.p.length/3;let n=0;for(let ax=0;ax<3;ax++)for(const s of[-1,1]){const u=(ax+1)%3,v=(ax+2)%3;for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,1]]){const p=[...c];p[ax]+=h[ax]*s;p[u]+=h[u]*a;p[v]+=h[v]*b;const N=[0,0,0];N[ax]=s;this.p.push(...p);this.n.push(...N);this.b.push(part,cls,item,0)}const q=o+n*4;s>0?this.i.push(q,q+1,q+2,q,q+2,q+3):this.i.push(q,q+2,q+1,q,q+3,q+2);n++}}
 done(max){this.tris=this.i.length/3;const g=new THREE.InstancedBufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(this.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(this.n,3));g.setAttribute('aB',new THREE.Float32BufferAttribute(this.b,4));g.setIndex(this.i);const a=new THREE.InstancedBufferAttribute(new Float32Array(max),1);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute('iI',a);g.instanceCount=0;return g}}
// classes: 0 skin 1 top 2 trousers 3 boots 4 hair or fur 5 wire 6 second wire 7 dark 8 lamp
function person(q){const s=new Shape();s.lo=!q;const S=q?10:6,L=q?1:0;
 s.loft(PEL,2,-1,.20,[[-.45,.10,.085],[-.1,.158,.118],[.5,.150,.112],[1.05,.130,.100]],S);
 s.loft(TOR,1,-1,.42,L?[[-.06,.128,.098],[.2,.132,.102],[.5,.160,.118],[.76,.184,.114],[.88,.188,.098],[.97,.130,.080],[1.06,.060,.060]]:[[-.06,.13,.10],[.6,.165,.118],[.92,.14,.09],[1.03,.06,.06]],S);
 // head: neck, jaw, cheeks, crown. The bone runs from the base of the neck to the top of the head
 s.loft(HD,0,-1,.31,[[-.12,.056,.056],[.26,.052,.054,0,.004],[.34,.050,.062,0,.018],[.48,.068,.088,0,.010],[.68,.077,.098,0,.004],[.86,.066,.086,0,-.004],[1.0,.012,.02,0,-.01]],S);
 if(L)s.loft(HD,0,-1,.31,[[.50,.014,.012,0,.098],[.66,.007,.007,0,.098]],4);
 s.loft(HD,4,-1,.31,[[.40,.058,.050,0,-.052],[.62,.084,.088,0,-.022],[.82,.080,.092,0,-.014],[.96,.052,.062,0,-.010],[1.05,.010,.012,0,-.01]],S);
 s.loft(HD,4,LONG,.31,[[-.55,.085,.030,0,-.100],[.0,.092,.040,0,-.082],[.5,.092,.066,0,-.050],[.8,.07,.06,0,-.03]],S);
 for(const d of[0,1]){const m=d?-1:1;
  s.loft(UA+d,1,-1,.28,[[-.20,.030,.034],[-.10,.056,.060],[.08,.064,.066],[.5,.052,.052],[.95,.043,.043],[1.05,.036,.036]],S-2);
  s.loft(FA+d,1,-1,.26,[[-.04,.041,.041],[.3,.043,.043],[.86,.034,.034]],S-2);s.loft(FA+d,0,-1,.26,[[.84,.028,.022],[1.0,.036,.022],[1.16,.036,.020],[1.32,.018,.012]],q?6:4);
  s.loft(TH+d,2,-1,.44,[[-.05,.070,.075],[.12,.088,.092],[.5,.074,.076],[1.02,.054,.056]],S-1);
  s.loft(SH+d,2,-1,.43,[[-.03,.053,.055],[.25,.056,.062,0,-.010],[.62,.050,.050]],S-2);s.loft(SH+d,3,-1,.43,[[.46,.064,.068],[.62,.062,.066],[1.02,.048,.055]],S-2);
  s.loft(FT+d,3,-1,.25,[[-.22,.030,.030,0,.0],[-.10,.044,.055,0,.018],[.35,.046,.050,0,.012],[.80,.050,.034,0,-.004],[1.05,.030,.020,0,-.012]],S-2);
  // fur on the sleeves, and wire down the arms and legs
  s.loft(UA+d,4,COAT,.28,[[-.30,.05,.06],[-.12,.098,.10],[.1,.102,.104],[.6,.084,.084],[1.05,.078,.078]],S-2);s.loft(FA+d,4,COAT,.26,[[-.06,.078,.078],[.5,.076,.076],[.82,.088,.088],[.9,.06,.06]],S-2);
  const W=(b,x,z,a=0,c=1)=>s.tube(b,5+(b==TH+d||b==SH+d?1:0),WIRE,Array.from({length:q?4:2},(_,i)=>[x,lerp(a,c,i/(q?3:1)),z]),.0045,3);
  W(UA+d,m*.054,0);W(FA+d,m*.044,0,0,.85);W(TH+d,m*.088,0);W(SH+d,m*.060,0,0,.95)}
 // fur coat: body, collar and a skirt that swings below the hips
 s.loft(TOR,4,COAT,.42,[[-.1,.180,.150],[.35,.190,.160],[.75,.215,.160],[.90,.205,.145],[.99,.150,.125],[1.08,.110,.110]],S+2);s.loft(PEL,4,COAT,.20,[[-2.1,.250,.225],[-1.2,.225,.195],[0,.196,.166],[1,.184,.152]],S+2);
 s.loft(PEL,9,TUTU,.20,[[-.55,.33,.31],[-.25,.36,.34],[.1,.27,.25],[.6,.15,.12]],S+4,0);s.loft(PEL,9,TUTU,.20,[[-.55,.33,.31],[-.1,.25,.23],[.4,.15,.12]].reverse(),S+4,0);
 // hats
 s.loft(HD,7,COWBOY,.31,[[.80,.150,.185],[.84,.155,.190],[.87,.082,.100],[1.10,.070,.092],[1.18,.052,.078],[1.17,.02,.03]],S+2);s.tube(HD,5,COWBOY,Array.from({length:q?16:7},(_,i,n=q?16:7)=>[Math.cos(i/n*TAU)*.155,.83,Math.sin(i/n*TAU)*.19]),.005,3,true);
 s.loft(HD,4,FURHAT,.31,[[.62,.10,.115,0,-.012],[.76,.128,.140,0,-.012],[1.0,.122,.132],[1.22,.085,.09],[1.3,.02,.02]],S+1);for(const m of[-1,1])s.loft(HD,4,FURHAT,.31,[[1.08,.034,.022,m*.075],[1.3,.040,.020,m*.088],[1.55,.008,.008,m*.10]],5);
 s.loft(HD,7,GOGGLES,.31,[[.62,.082,.103,0,.002],[.66,.084,.108,0,.004],[.76,.084,.106,0,.002],[.79,.080,.100]],S,0);
 s.loft(HD,2,MASK,.31,[[.10,.062,.070,0,.012],[.34,.064,.082,0,.018],[.50,.076,.098,0,.012],[.59,.079,.103,0,.007]],S,0);
 s.loft(HD,8,LAMP,.31,[[.80,.022,.012,0,.104],[.90,.022,.012,0,.104]],6);
 if(q||1){const n=q?20:10;s.tube(HD,5,CROWN,Array.from({length:n},(_,i)=>[Math.cos(i/n*TAU)*.10,.92+.10*(i&1),Math.sin(i/n*TAU)*.115]),.006,3,true)}
 s.box(TOR,7,PACK,[0,.55,-.17],[.13,.42,.065]);for(const m of[-1,1])s.tube(TOR,6,PACK,[[m*.135,.15,-.20],[m*.135,.95,-.20]],.006,3);s.tube(TOR,6,PACK,[[-.13,.96,-.21],[.13,.96,-.21]],.006,3);
 // a lit staff, so friends can find each other
 s.tube(ST,7,TOTEM,[[0,0,0],[0,1,0]],.012,5);{const n=q?18:9;for(const[r,c]of[[.24,5],[.15,6]])s.tube(ST,c,TOTEM,Array.from({length:n},(_,i)=>[Math.cos(i/n*TAU)*r,1.02+(r*Math.sin(i/n*TAU)+.24)/2.4,0]),.008,3,true)}
 return s}
const RW=-.52,FW_=.52,WR=.34,BB=[-.10,.30];
function bicycle(q){const s=new Shape(),n=q?26:10,k=q?5:3,ring=(part,cls,it,cx,r,rad,z=0,seg=k)=>s.tube(part,cls,it,Array.from({length:n},(_,i)=>[cx+Math.cos(i/n*TAU)*r,WR+Math.sin(i/n*TAU)*r,z]),rad,seg,true);
 for(const[p,x]of[[1,RW],[2,FW_]]){ring(p,7,-1,x,.322,.019);ring(p,2,-1,x,.300,.009,0,4);const m=q?9:2;for(let i=0;i<m;i++){const a=i/m*Math.PI+(p==2?.2:0),c=Math.cos(a)*.295,d=Math.sin(a)*.295;s.tube(p,2,-1,[[x-c,WR-d,.012],[x+c,WR+d,-.012]],.0016,3)}s.tube(p,2,-1,[[x,WR,-.05],[x,WR,.05]],.018,5);
  ring(p,5,RIMS,x,.285,.0065,0,3);for(let i=0;i<6;i++){const a=i/6*TAU;s.tube(p,6,SPOKES,[[x+Math.cos(a)*.05,WR+Math.sin(a)*.05,.014],[x+Math.cos(a)*.26,WR+Math.sin(a)*.26,.014]],.006,3)}}
 const F=[[[RW,WR,.05],[BB[0],BB[1],.02]],[[RW,WR,-.05],[BB[0],BB[1],-.02]],[[RW,WR,.05],[-.21,.76,.02]],[[RW,WR,-.05],[-.21,.76,-.02]],[[BB[0],BB[1],0],[-.24,.90,0]],[[BB[0],BB[1],0],[.34,.74,0]],[[-.205,.76,0],[.32,.86,0]],[[.35,.70,0],[.30,.96,0]]];
 F.forEach(([a,b],i)=>s.tube(0,1,-1,[a,b],i<4?.009:.016,q?6:3));for(const z of[-.05,.05])s.tube(0,1,-1,[[.35,.70,z*.8],[.40,.56,z],[FW_,WR,z]],.010,4);
 const bar=[[.10,1.05,.31],[.20,1.07,.28],[.30,1.04,.16],[.31,.98,0],[.30,1.04,-.16],[.20,1.07,-.28],[.10,1.05,-.31]];s.tube(0,2,-1,bar,.011,4);for(const m of[1,-1])s.tube(0,7,-1,[[.10,1.05,.31*m],[.19,1.07,.285*m]],.017,5);
 s.box(0,7,-1,[-.27,.935,0],[.10,.022,.062]);s.box(0,7,-1,[-.15,.935,0],[.06,.016,.022]);
 ring;s.tube(3,2,-1,Array.from({length:12},(_,i)=>[BB[0]+Math.cos(i/12*TAU)*.09,BB[1]+Math.sin(i/12*TAU)*.09,.045]),.008,3,true);
 for(const m of[1,-1]){s.tube(3,2,-1,[[BB[0],BB[1],.055*m],[BB[0]+.17*m,BB[1],.07*m]],.010,4)}
 s.tube(0,7,-1,[[RW,WR+.035,.045],[BB[0],BB[1]+.09,.045]],.004,3);s.tube(0,7,-1,[[RW,WR-.035,.045],[BB[0],BB[1]-.09,.045]],.004,3);
 // wire wound along the frame, a flag pole of light, a basket with fairy lights, lamps
 const wind=(a,b,t,r)=>Array.from({length:q?t*6+1:t*2+1},(_,i,N=q?t*6:t*2)=>{const f=i/N,w=f*t*TAU;return[lerp(a[0],b[0],f)+Math.cos(w)*r*.6,lerp(a[1],b[1],f)+Math.cos(w)*r*.8,Math.sin(w)*r]});
 s.tube(0,5,FRAME,wind([BB[0],BB[1]],[.34,.74],4,.024),.005,3);s.tube(0,5,FRAME,wind([-.205,.76],[.32,.86],4,.024),.005,3);s.tube(0,5,FRAME,wind([BB[0],BB[1]],[-.235,.88],3,.024),.005,3);s.tube(0,6,FRAME,[[RW,WR+.02,.065],[-.21,.77,.035]],.005,3);
 s.tube(0,6,WHIP,Array.from({length:9},(_,i)=>[RW-.02-.10*(i/8)**2,.42+i*.24,-.06]),.009,4);
 const by=[.80,.90,1.0];for(const y of by){const w=.12+(y-.8)*.15,d=.09+(y-.8)*.12;s.tube(0,2,BASKET,[[.43-d+.04,y,-w],[.43+d+.04,y,-w],[.43+d+.04,y,w],[.43-d+.04,y,w]],.005,3,true)}for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,1],[1,0],[0,1],[0,-1]])s.tube(0,2,BASKET,[[.47+a*.09,.80,b*.12],[.47+a*.114,1.0,b*.15]],.004,3);s.tube(0,5,BASKET,[[.355,1.0,-.15],[.585,1.0,-.15],[.585,1.0,.15],[.355,1.0,.15]],.006,3,true);
 s.box(0,8,HEAD,[.37,.93,0],[.022,.022,.022]);s.box(0,10,TAIL,[-.29,.82,0],[.014,.018,.024]);return s}
class Rows{constructor(w,n){this.w=w;this.a=new Float32Array(w*n*4);this.t=new THREE.DataTexture(this.a,w,n,THREE.RGBAFormat,THREE.FloatType);this.t.needsUpdate=true}
 set(r,c,x,y,z,w){const i=(r*this.w+c)*4,a=this.a;a[i]=x;a[i+1]=y;a[i+2]=z;a[i+3]=w}}
// ---- shaders
const uPx={value:.001},uN=shared.uNight,uT=shared.uTime,uPulse={value:0};
const HEADV=`attribute vec4 aB;attribute float iI;uniform highp sampler2D tL;uniform float uPx,uNight,uTime,uPulse;varying vec3 vC,vE,vF;varying vec4 vL;varying float vFd;vec3 gP,gN;
vec4 L(int c){return texelFetch(tL,ivec2(c,int(iI+.5)),0);}
vec3 hue(float h){return clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);}
bool has(float bits,float item){return item<0.||(int(bits+.5)&int(item+.5))!=0;}
float fat(vec3 p,float r){return max(r,uPx*distance(p,cameraPosition)*.55);}
// what a strip or wire does. s: metres along it, sd: this one's own number, o: its second colour
float h1(float x){return fract(sin(x*127.1)*43758.5453);}
vec3 wire(vec3 c,float m,float s,float sd,vec3 o){int q=int(m+.5);float t=uTime*(.75+.5*sd)+sd*40.;if(q==0)return c;
 if(q==1)return c*(.35+.65*pow(.5+.5*sin(t*2.4),1.5));                                     // breathing
 if(q==2)return c*(.10+1.2*smoothstep(.2,1.,sin(s*16.-t*8.)));                              // running lights
 if(q==3){vec3 h=hue(s*.45+t*.14);return h*h;}                                              // rainbow
 if(q==4){float f=fract(s*.62-t*.75);return mix(o*.10,c*1.5,f*f*f*f)+vec3(.7)*smoothstep(.965,1.,f);} // comet with a tail
 if(q==5){float k=floor(s*18.),a=h1(k+floor(t*3.+h1(k)*9.)*7.);return c*.10+mix(c,vec3(1.),.6)*step(.72,a)*1.4;}                 // twinkle
 if(q==6)return mix(c,o,step(.5,fract(s*3.2-t*.9)))*1.05;                                   // barber stripes
 if(q==7){float f=h1(floor(s*14.)+floor(t*11.)*3.1)*.6+.4*sin(s*7.-t*6.);return mix(vec3(1.,.05,.0),vec3(1.,.50,.06),clamp(f,0.,1.))*(.35+.9*max(f,0.));}     // fire
 if(q==8)return hue(floor(t*1.6)*.381+sd)*(.5+.5*step(.12,fract(t*1.6)));                    // whole strip jumps from colour to colour
 if(q==9){float f=abs(fract(t*.45)*2.-1.),d=abs(fract(s*.62)-f);return c*.05+mix(o,c,.7)*1.6*exp(-d*d*260.);}                    // scanner, back and forth
 if(q==10)return c*(.22+1.3*uPulse);                                                       // on the beat
 return mix(c,o,.5+.5*sin(s*5.-t*1.6))*1.05;}                                               // two colours flowing
`;
export const FOLK_U={uPx,uNight:uN,uTime:uT,uPulse},LEDTXT=HEADV.slice(HEADV.indexOf('vec3 hue('));const STAFF=16384;
const PERSON=HEADV+`void pose(){int b=int(aB.x+.5),c=int(aB.y+.5);vec4 A=L(b*2),B=L(b*2+1),K=L(${NBONE*2}),k1=L(${NBONE*2+1}),k2=L(${NBONE*2+2}),k3=L(${NBONE*2+3}),k4=L(${NBONE*2+4}),g1=L(${NBONE*2+5}),g2=L(${NBONE*2+6});
 float yaw=K.x+B.w;vec3 f=vec3(cos(yaw),0.,-sin(yaw)),d=B.xyz-A.xyz;float len=max(length(d),1e-4);vec3 a=d/len;if(b>=${FT}&&b<${ST})f=vec3(0.,1.,0.);if(abs(dot(a,f))>.93)f=vec3(0.,1.,0.)*sign(dot(a,f)+.001);f=normalize(f-a*dot(a,f));vec3 s=cross(a,f);float r=A.w;
 float x=position.x,z=position.z;float sway=0.;if(b==0&&aB.y>3.5&&position.y<0.){sway=sin(uTime*3.+K.z*40.)*.02*-position.y;}
 gP=A.xyz+a*(position.y*len)+s*(x*r+sway)+f*z*r;gN=normalize(s*normal.x+a*normal.y+f*normal.z);
 float tube=aB.w,dim=1.;if(tube>0.){float w=fat(gP,tube);dim=mix(1.,tube/w,.55);gP+=gN*w;}
 if(!has(K.y,aB.z)||(b==${ST}&&len<.01)||has(K.y,${STAFF}.)&&b!=${ST})gP=vec3(0.,-50.,0.);
 bool coat=has(K.y,${COAT}.);vC=c==0||c==1&&b>=${UA}&&has(K.y,${VEST}.)||c==2&&b>=${SH}&&has(K.y,${SHORTS}.)?k1.rgb:c==1?k2.rgb:c==2?k3.rgb:c==5?mix(g1.rgb,vec3(.7),.6):c==6?mix(g2.rgb,vec3(.7),.6):c==3?vec3(.055,.045,.038):c==4?(aB.z==${COAT}.||aB.z==${FURHAT}.?k4.rgb:vec3(k1.w,k2.w,k3.w)):c==9?mix(k2.rgb,vec3(.9),.3):c==7&&aB.z==${COWBOY}.&&K.z<.55?vec3(.60,.45,.25):vec3(.03,.028,.027);
 float sc=c==5?position.y*.5+float(b)*.3:position.y*.5+float(b)*.3+.4;vE=vec3(0.);if(c==5)vE=wire(g1.rgb,g1.w,sc,K.z,g2.rgb)*dim;if(c==6)vE=wire(g2.rgb,g2.w,sc,K.z,g1.rgb)*dim;if(c==8)vE=vec3(1.,.95,.85)*2.2;
 // lights sewn under fur and tulle make the whole coat glow
 if((c==4&&aB.z==${COAT}.||c==9)&&k4.w>0.){vec3 q=k4.w>1.5?hue(gP.y*.45-uTime*.10+K.z):g1.rgb;vE=q*q*(.05+.13*pow(.5+.5*sin(gP.y*9.+x*14.-uTime*1.7+K.z*30.),2.))*(1.+uPulse*.8);}
vFd=L(${ST*2+1}).w;vE*=uNight*vFd;vF=(g1.rgb*.6+g2.rgb*.4)*K.w*uNight;vL=vec4(position.x,position.y*len,position.z,c==4?1.:c==9?4.:c==1||c==2?3.:c==7&&aB.z==${GOGGLES}.?2.:0.);}
`;
const BIKE=HEADV+`void pose(){int b=int(aB.x+.5),c=int(aB.y+.5);vec4 A=L(0),K=L(1),k1=L(2),g1=L(3),g2=L(4),X=L(5);vec3 p=position,n=normal;float an=b==3?K.y:b>0?K.x:0.;
 if(b>0){vec2 o=b==1?vec2(${glsl(RW)},${glsl(WR)}):b==2?vec2(${glsl(FW_)},${glsl(WR)}):vec2(${glsl(BB[0])},${glsl(BB[1])});float cs=cos(an),sn=sin(an);p.xy=o+mat2(cs,sn,-sn,cs)*(p.xy-o);n.xy=mat2(cs,sn,-sn,cs)*n.xy;}
 float st=L(6).x;if(st!=0.&&(b==2||b==0&&(p.x>.345+(.75-p.y)*.25||p.y>.97&&p.x>.0))){float ax=.39-.25*(p.y-.60),dx=p.x-ax;p.x=ax+dx*cos(st)+p.z*sin(st);p.z=p.z*cos(st)-dx*sin(st);}float cp=cos(k1.w),sp=sin(k1.w);p.xy=mat2(cp,sp,-sp,cp)*p.xy;n.xy=mat2(cp,sp,-sp,cp)*n.xy;float cl=cos(X.x),sl=sin(X.x);p.yz=mat2(cl,sl,-sl,cl)*p.yz;n.yz=mat2(cl,sl,-sl,cl)*n.yz;float ch=cos(A.w),sh=sin(A.w);mat3 M=mat3(ch,0.,-sh,0.,1.,0.,sh,0.,ch);gP=A.xyz+M*p;gN=normalize(M*n);
 float tube=aB.w,dim=1.;if(tube>0.){float w=fat(gP,tube);dim=mix(1.,tube/w,.55);if(c!=5&&c!=6)w=min(w,tube*3.);gP+=gN*w;}
 if(!has(K.z,aB.z))gP=vec3(0.,-50.,0.);
 vC=c==1?k1.rgb:c==2?vec3(.42,.41,.40):c==5?mix(g1.rgb,vec3(.7),.6):c==6?mix(g2.rgb,vec3(.7),.6):vec3(.030,.028,.027);float s=c==5?position.x+position.y*.6:position.y*.8-position.x*.4;if(b==1||b==2)s=atan(position.y-${glsl(WR)},position.x-(b==1?${glsl(RW)}:${glsl(FW_)}))*.32;
 vE=vec3(0.);if(c==5)vE=wire(g1.rgb,g1.w,s,K.w,g2.rgb)*dim;if(c==6)vE=wire(g2.rgb,g2.w,s,K.w,g1.rgb)*dim;if(c==8)vE=vec3(1.,.96,.88)*2.6;if(c==10)vE=vec3(1.,.02,.01)*2.*step(0.,sin(uTime*9.+K.w*40.)+.4);
 vFd=X.w;vE*=uNight*X.y;vF=(g1.rgb*.6+g2.rgb*.4)*X.z*uNight;vL=vec4(p*9.,0.);}
`;
const LIT=`varying vec3 vC,vE,vF;varying vec4 vL;varying float vFd;float gFur=1.;float h3(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);vec2 e=vec2(0.,1.);return mix(mix(mix(h3(i),h3(i+e.yxx),f.x),mix(h3(i+e.xyx),h3(i+e.yyx),f.x),f.y),mix(mix(h3(i+e.xxy),h3(i+e.yxy),f.x),mix(h3(i+e.xyy),h3(i+e.yyy),f.x),f.y),f.z);}`;
function look(m,src,tex,key){const ex=s=>{Object.assign(s.uniforms,{tL:{value:tex},uPx,uNight:uN,uTime:uT,uPulse});
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+src).replace('#include <beginnormal_vertex>','pose();vec3 objectNormal=gN;').replace('#include <begin_vertex>','vec3 transformed=gP;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+LIT).replace('#include <color_fragment>',`if(vFd<.995&&fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))>=vFd)discard;vec3 alb=vC;if(vL.w>.5&&vL.w<1.5){vec3 q=vL.xyz;q.xz+=(n3(q*22.)-.5)*.05;float t=n3(q*vec3(95.,17.,95.))*.6+n3(q*vec3(38.,11.,38.)+7.)*.5;gFur=clamp(t*1.5-.28,.05,1.3);alb*=.30+.95*gFur;}
   if(vL.w>2.5){float t=n3(vL.xyz*vec3(16.,30.,16.))*.6+n3(vL.xyz*vec3(40.,12.,40.)+3.)*.4;alb*=.72+.52*t;}
   alb=mix(alb,vec3(.42,.34,.25),.13);diffuseColor.rgb=alb;`)
  // the light someone carries falls on them too, mostly from the lit ground below
  .replace('#include <emissivemap_fragment>',`{vec3 wn=normalize((vec4(normal,0.)*viewMatrix).xyz);totalEmissiveRadiance+=vE*3.1*gFur*(vL.w>.5&&vL.w<1.5?.35+1.0*pow(1.-abs(dot(normal,normalize(vViewPosition))),1.5):1.)+alb*vF*(.42-.58*wn.y);if(vL.w>1.5&&vL.w<2.5)totalEmissiveRadiance+=vF*.3;}`)};ex.key=key;return haze(m,ex)}
const depthOf=(src,tex)=>{const m=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking});m.onBeforeCompile=s=>{Object.assign(s.uniforms,{tL:{value:tex},uPx:{value:0},uNight:uN,uTime:uT,uPulse});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+src).replace('#include <begin_vertex>','pose();vec3 transformed=gP;')};m.customProgramCacheKey=()=>'lifeD'+src.length;return m};
const ADD={transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,toneMapped:false};
// ---- joints
const J=Array.from({length:24},()=>new V3()),t1=new V3(),t2=new V3(),t3=new V3();
// where the elbow or knee goes, given both ends and the way it bends
function bend(out,a,b,l1,l2,px,py,pz){t1.subVectors(b,a);let d=t1.length();const m=(l1+l2)*.999;if(d>m){b.copy(a).addScaledVector(t1,m/d);d=m;t1.subVectors(b,a)}t1.divideScalar(d||1);const x=(l1*l1-l2*l2+d*d)/(2*d||1),h=Math.sqrt(Math.max(0,l1*l1-x*x));t2.set(px,py,pz).addScaledVector(t1,-(px*t1.x+py*t1.y+pz*t1.z)).normalize();return out.copy(a).addScaledVector(t1,x).addScaledVector(t2,h)}
export class Life{
 // o: R, low, solid (things to go around: x, z, radius), parked (bikes left standing: {p, r}), limit(x,z) (how far out it is open), spots (places people gather: x, z, radius)
 constructor(o){this.o=o;const low=o.low;this.n={ride:low?14:38,walk:low?8:24,dance:low?9:26,spin:low?1:3,fan:low?1:3,...o.n};const n=this.n,NP=this.NP=n.ride+n.walk+n.dance+n.spin+n.fan+1,PK=(o.parked||[]).slice(0,low?40:90),EX=low?6:18,NB=this.NB=n.ride+PK.length+EX;
  this.P=new Rows(PW,NP);this.B=new Rows(BW,NB);this.group=new THREE.Group();this.a=[];this.k=1;this.pulse=0;this.ph=0;this.beatN=0;
  const pm=()=>look(new THREE.MeshStandardMaterial({roughness:.88,metalness:0}),PERSON,this.P.t,'lifeP'),bm=()=>look(new THREE.MeshStandardMaterial({roughness:.5,metalness:.15}),BIKE,this.B.t,'lifeB');
  const mk=(shape,max,mat,src,tex,near)=>{const m=new THREE.Mesh(shape.done(max),mat);m.userData.tris=shape.tris;m.frustumCulled=false;m.receiveShadow=true;m.castShadow=near;if(near)m.customDepthMaterial=depthOf(src,tex);this.group.add(m);return m};
  const M=pm(),N=bm();this.pn=mk(person(1),NP,M,PERSON,this.P.t,true);this.pf=mk(person(0),NP,M,PERSON,this.P.t,true);this.bn=mk(bicycle(1),NB,N,BIKE,this.B.t,true);this.bf=mk(bicycle(0),NB,N,BIKE,this.B.t,true);
  this.pools(NP+NB);this.discs(NB);this.poi();this.fans=new Fans(this.group,n.fan,{uPx,uTime:uT},low);this.chain();
  // ---- who is here
  let id=0,bk=0;const add=(k,x={})=>{const a={k,i:id++,x:0,z:0,h:0,v:0,ph:rnd()*9,s:.93+rnd()*.14,seed:rnd(),fade:0,tx:0,tz:0,wait:0,st:0,crank:rnd()*6,spin:0,lean:0,hy:0,dry:k=='ride'||k=='spin'?1:x.lead?x.lead.dry:0,...x};this.a.push(a);this.dress(a);return a};
  for(let g=0;bk<n.ride;){const m=Math.min(n.ride-bk,pick([1,1,2,2,3,4,6]));let lead=null;for(let j=0;j<m;j++){const a=add('ride',{b:bk++,cr:2.2+rnd()*1.2});if(lead){a.lead=lead;a.off=[-1.5-1.3*j-rnd(),((j&1)?1:-1)*(.7+rnd()*.9)]}else lead=a}g++}
  let kw=0;for(let c=0,c0=0;c<n.walk;c0++){const m=c?Math.min(n.walk-c,pick([1,2,2,3,4])):3;let lead=null;for(let j=0;j<m;j++){const a=add('walk',{cr:.90+rnd()*.28});if(!c0)a.suit=j;a.j=j;a.m=m;if(!lead){a.dry=kw+m/2>n.walk*.42?1:0;if(!a.dry)kw+=m}if(lead){a.lead=lead;a.dry=lead.dry;a.off=[-.25*j-rnd()*.4,((j&1)?1:-1)*(.62+.35*(j>>1)+rnd()*.15)]}else lead=a;c++;if(a.suit!=null){a.dry=1;a.cr=.86;a.s=1;if(j)a.off=[-.5-.3*j,j>1?-1.9:1.9]}}}
  for(let i=0,j=0;i<n.dance;i++)add('dance',{fj:i%5<4?j++:null,style:Math.floor(rnd()*5),cr:.88+rnd()*.32,mill:i%5>1?(i&1?1:-1):0,mt:rnd()*12,dry:i%5==0||i%5==2?0:1});
  for(let i=0;i<n.spin;i++)add('spin',{fi:i});
  // dancers with fire fans: two who dance together, mirrored, and one alone
  {let m=null;for(let i=0;i<n.fan;i++){const a=add('spin',{fan:i+1,mir:i&1,duo:n.fan>1&&i<2?1:0});if(a.duo)if(m){a.mate=m;a.seed=m.seed}else m=a}}
  add('kite');
  this.pk=PK.map((e,i)=>{const r=n.ride+i;this.bike(r,i%4!=3);return{x:e.p.x,z:e.p.z,h:e.r||0,r,lean:.16,on:i%4!=3?1:0,wf:1,sd:i%9==4?1:0,fall:i%2}});for(const p of this.pk)this.bikeAt(p.r,p.x,p.z,p.h,p.lean,0,rnd()*6,.8);
  this.ex=Array.from({length:EX},(_,i)=>{const r=n.ride+PK.length+i;this.bike(r,i%5!=4);return{x:0,z:0,h:0,r,off:1,ex:1,wf:1,lean:.16,sd:i%7==3?1:0,fall:i%2}});this.all=this.pk.concat(this.ex);this.started=0}
 // ---- clothes and lights
 dress(a){const P=this.P,r=a.i,N=NBONE*2;let g1=pick(NEON),g2=chance(.45)?g1:pick(NEON),bits=0;const f=x=>{bits|=x};if(chance(.36))f(COAT);const h=rnd();if(h<.20)f(COWBOY);else if(h<.42)f(FURHAT);else if(h<.56)f(CROWN);else if(h<.66)f(LAMP);if(chance(.35))f(GOGGLES);if(chance(.34))f(MASK);if(chance(.42))f(LONG);if(!(bits&COAT)&&chance(.55))f(PACK);if(!(bits&COAT)&&chance(.22))f(TUTU);if(chance(.62))f(WIRE);if(chance(.55))f(SHORTS);if(chance(.58))f(VEST);if(a.k=='walk'&&!a.lead&&chance(.45)||a.k=='dance'&&chance(.08)){f(TOTEM);a.totem=1}
  if(a.k=='ride')bits&=~TUTU;if(a.k=='spin'){bits=chance(.5)?GOGGLES:LONG;g1=[1,.30,.05];g2=[1,.22,.03]}if(a.k=='kite')bits=COWBOY|MASK;
  const sk=pick(SKIN),top=pick(CLOTH),bot=pick(CLOTH),hair=pick(HAIR),fur=pick(FUR),md=()=>pick([0,0,0,0,1,2,3,4,5,10,11]);a.bits=bits;a.g=g1;a.g2=g2;const dark=!(bits&(WIRE|CROWN|TOTEM|TUTU))&&!(bits&COAT);a.glow=a.k=='spin'?.55:dark?.02:.05;
  a.set=(b=bits)=>P.set(r,N,a.h,b,a.seed,a.glow*a.fade);P.set(r,N+1,...sk,hair[0]);P.set(r,N+2,...top,hair[1]);P.set(r,N+3,...bot,hair[2]);P.set(r,N+4,...fur,chance(.5)?1:chance(.5)?2:0);a.m1=md();a.m2=md();P.set(r,N+5,...g1,a.m1);P.set(r,N+6,...g2,a.m2);if(a.k=='ride')this.bike(a.b,true,g1,g2)}
 bike(r,lit,g1=pick(NEON),g2=pick(NEON)){const B=this.B,h=rnd();let b=0;if(lit){b=h<.36?RIMS|SPOKES:h<.52?RIMS|FRAME:h<.66?FRAME:h<.76?RIMS:h<.90?SPOKES|FRAME:RIMS|SPOKES|FRAME;if(chance(.20))b|=WHIP;if(chance(.7))b|=HEAD;if(chance(.6))b|=TAIL}if(chance(.4))b|=BASKET;const md=()=>pick([0,1,2,3,3,4,4,5,6,7,8,9,10,11,11]);(this.bk||(this.bk=[]))[r]={b,g1,g2,seed:rnd(),lit,art:Math.floor(rnd()*12)};B.set(r,2,...pick(PAINT),0);B.set(r,3,...g1,md());B.set(r,4,...g2,md())}
 bikeAt(r,x,z,h,lean,spin,crank,fade,fd=1){const B=this.B,k=this.bk[r];k.x=x;k.z=z;k.h=h;k.fade=fade;k.spin=spin;B.set(r,0,x,0,z,h);B.set(r,1,-spin,-crank,k.b,k.seed);B.set(r,5,lean,k.lit?fade:.0,k.lit?.10*fade:0,fd)}
 // ---- light on the ground: soft pools drawn straight into the page's ground light map
 pools(n){const g=new THREE.InstancedBufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);const m=n*2+8;this.pA=new THREE.InstancedBufferAttribute(new Float32Array(m*4),4);this.pB=new THREE.InstancedBufferAttribute(new Float32Array(m*4),4);for(const a of[this.pA,this.pB])a.setUsage(THREE.DynamicDrawUsage);g.setAttribute('a',this.pA);g.setAttribute('b',this.pB);g.instanceCount=0;this.poolU={value:new THREE.Vector2()};
  this.pool=new THREE.Mesh(g,new THREE.ShaderMaterial({...ADD,depthTest:false,side:THREE.DoubleSide,uniforms:{uC:this.poolU},vertexShader:`attribute vec4 a,b;uniform vec2 uC;varying vec2 v;varying vec3 c;void main(){v=position.xy;c=b.rgb;float r=b.w,l=max(1.,length(a.zw)),e=length(a.zw)<.01?1.:l;vec2 d=length(a.zw)<.01?vec2(1.,0.):a.zw/length(a.zw);vec2 q=d*position.x*r*e+vec2(-d.y,d.x)*position.y*r;gl_Position=vec4((a.xy+q-uC)/75.,0.,1.);}`,fragmentShader:'varying vec2 v;varying vec3 c;void main(){float r=dot(v,v),e=max(0.,1.-r);gl_FragColor=vec4(c*e*e/(1.+r*9.),1.);}'}));this.pool.frustumCulled=false;this.np=0}
 // x, z, colour, strength, radius, and a direction to stretch it in
 puddle(x,z,c,k,r,dx=0,dz=0){const i=this.np;if(k<.004||i>=this.pA.count||Math.abs(x-this.fx)>80||Math.abs(z-this.fz)>80)return;this.np++;const A=this.pA.array,B=this.pB.array,j=i*4;A[j]=x;A[j+1]=z;A[j+2]=dx;A[j+3]=dz;B[j]=c[0]*k;B[j+1]=c[1]*k;B[j+2]=c[2]*k;B[j+3]=r}
 // turning wheels smear their lights into rings
 discs(n){const g=new THREE.InstancedBufferGeometry(),q=new THREE.CircleGeometry(.30,20);g.setAttribute('position',q.attributes.position);g.setIndex(q.index);const m=n*2;this.dA=new THREE.InstancedBufferAttribute(new Float32Array(m*4),4);this.dB=new THREE.InstancedBufferAttribute(new Float32Array(m*4),4);this.dC=new THREE.InstancedBufferAttribute(new Float32Array(m*4),4);for(const a of[this.dA,this.dB,this.dC])a.setUsage(THREE.DynamicDrawUsage);g.setAttribute('a',this.dA);g.setAttribute('b',this.dB);g.setAttribute('d',this.dC);g.instanceCount=0;
  const mt=new THREE.ShaderMaterial({...ADD,side:THREE.DoubleSide,uniforms:{uNight:uN,uTime:uT},vertexShader:`attribute vec4 a,b,d;varying vec2 v;varying vec3 c1,c2;varying float vS,vA;void main(){v=position.xy/.30;c1=b.rgb;c2=d.rgb;vS=b.w;vA=d.w;float cl=cos(a.w),sl=sin(a.w);vec3 p=vec3(position.xy,0.);vec3 q=vec3(cos(a.z)*p.x+sin(a.z)*sl*(p.y+.34),(p.y+.34)*cl,-sin(a.z)*p.x+cos(a.z)*sl*(p.y+.34));gl_Position=projectionMatrix*viewMatrix*vec4(a.x+q.x,q.y,a.y+q.z,1.);}`,
   // wheel lights draw pictures as the wheel turns: twelve of them, each in the bike's own two colours, made of small LED rows
   fragmentShader:`varying vec2 v;varying vec3 c1,c2;varying float vS,vA;uniform float uNight,uTime;
#define TAU 6.2831853
vec3 hu(float h){vec3 q=clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);return q*q;}float h1(float x){return fract(sin(x*127.1)*43758.5453);}
float star(vec2 p,float n,float d){float a=atan(p.y,p.x),k=TAU/n;a=mod(a+k*.5,k)-k*.5;return length(p)*(cos(a)+d*abs(sin(a)));}
void main(){float sd=fract(vA),R=length(v),pw=fwidth(R),t=uTime*(.7+.6*sd)+sd*50.;int q=int(vA);
 // LED rows: the picture is sampled ring by ring while the wheel is close enough to see them
 float N=11.,ro=clamp(1.5-pw*N*1.6,0.,1.),rr=mix(R,(floor(R*N)+.5)/N,ro),dot_=mix(1.,smoothstep(.5,.26,abs(fract(R*N)-.5))*1.6,ro);vec2 p=v*rr/max(R,.001);float a=atan(p.y,p.x),r=rr;vec3 c=vec3(0.);
 if(q==0){float s=sin(a*3.+r*9.-t*4.);c=mix(c2,c1,smoothstep(-.1,.3,s))*(.25+.9*smoothstep(-.3,.5,s));}                                     // spiral
 else if(q==1)c=hu(a/TAU+r*.5-t*.25);                                                                                              // rainbow wheel
 else if(q==2){vec2 h=p*1.55*(1.+.12*sin(t*5.));h.y=-h.y*1.05+.55*sqrt(abs(h.x)+.001)-.28;h.y=-h.y;float d=length(vec2(p.x*1.5,p.y*1.5+.12-.62*sqrt(abs(p.x*1.5))))*(1.+.10*sin(t*5.));c=mix(c2*.12,c1*1.5,smoothstep(.92,.84,d));} // beating heart
 else if(q==3){float d=star(p*mat2(cos(t*.5),sin(t*.5),-sin(t*.5),cos(t*.5)),5.,.75);c=mix(c2*.16,mix(vec3(1.),c1,.7)*1.4,smoothstep(.62,.56,d));}                 // star
 else if(q==4){float f=r+.16*sin(a*7.+t*5.)+.10*sin(a*13.-t*8.);c=mix(vec3(1.,.55,.07),vec3(1.,.05,.0),smoothstep(.35,.8,f))*(1.-smoothstep(.72,1.02,f))*1.4;}   // flames
 else if(q==5){float g=smoothstep(.42,.5,abs(fract(r*3.-t*.55)-.5)*2.*.5+.25);c=mix(c1,c2,step(.5,fract(r*1.5-t*.275)))*(.15+1.1*g);}                         // rings flying outward
 else if(q==6){float g=step(0.,sin(a*8.+t*1.2)*sin(r*15.));c=mix(c2,c1,g)*(.35+.75*g);}                                                     // checkers
 else if(q==7){float k=floor((a/TAU+.5)*18.)+floor(r*N)*19.,b=h1(k+floor(t*4.+h1(k)*6.)*3.7);c=hu(h1(k*1.7))*step(.66,b)*1.7;}                         // confetti
 else if(q==8){float l=.62+.24*cos(a*6.+t*.8),m=.36+.14*cos(a*6.-t*.8);c=c1*smoothstep(.10,.02,abs(r-l))*1.6+c2*smoothstep(.09,.02,abs(r-m))*1.6+c1*smoothstep(.16,.10,r)+c2*.05;} // flower
 else if(q==9){vec2 e=vec2(p.x,p.y*1.75);float w=smoothstep(.92,.86,length(e)),i=smoothstep(.45,.40,length(p-vec2(.16*sin(t),0.))),u=smoothstep(.19,.14,length(p-vec2(.16*sin(t),0.)));c=mix(vec3(.55)*w,c1*1.4,i*w)*(1.-u*w)+c2*.10*(1.-w);}      // an eye that looks around
 else if(q==10){float k=fract((a/TAU+t*.45));c=c1*pow(k,5.)*1.8+c2*pow(fract(k+.5),5.)*1.8;}                                                 // two comets chasing
 else{float z=abs(p.x+.16*(abs(fract(p.y*1.6+.25)-.5)*4.-1.)),f=step(.35,h1(floor(t*7.)));c=mix(c2*.14,mix(vec3(1.),c1,.45)*1.7,smoothstep(.17,.08,z)*(.35+.65*f));}      // lightning
 float in_=smoothstep(.07,.13,R)*smoothstep(.985,.93,R);gl_FragColor=vec4(max(c,0.)*dot_*in_*vS*uNight*1.15,1.);}`});
  this.disc=new THREE.Mesh(g,mt);this.disc.frustumCulled=false;this.group.add(this.disc)}
 // ---- fire spinners: two burning wicks on chains each, with the streak the eye sees behind them
 poi(){const n=this.n.spin*2,S=this.TS=26,g=new THREE.BufferGeometry();this.tp=new THREE.BufferAttribute(new Float32Array(n*S*2*3),3);this.tp.setUsage(THREE.DynamicDrawUsage);const u=new Float32Array(n*S*2*3),ix=[];for(let p=0;p<n;p++)for(let i=0;i<S;i++){for(let e=0;e<2;e++){const j=(p*S+i)*2+e;u.set([i/(S-1),e*2-1,p*7.7],j*3)}if(i<S-1){const a=(p*S+i)*2;ix.push(a,a+1,a+2,a+1,a+3,a+2)}}
  g.setAttribute('position',this.tp);g.setAttribute('u3',new THREE.BufferAttribute(u,3));g.setIndex(ix);const NZ='float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}';
  this.trail=new THREE.Mesh(g,new THREE.ShaderMaterial({...ADD,side:THREE.DoubleSide,uniforms:{uTime:uT},vertexShader:'attribute vec3 u3;varying vec3 v;void main(){v=u3;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 v;uniform float uTime;${NZ}void main(){float t=v.x,y=v.y,q=n(vec2(t*9.-uTime*7.+v.z,y*1.6+v.z))*.6+n(vec2(t*22.-uTime*15.,y*3.+v.z))*.4;float w=1.-abs(y);float b=smoothstep(0.,.5,w)*smoothstep(t*1.02-.02,t*1.02+.28,q+(1.-t)*.42)*(1.-t);vec3 c=mix(vec3(1.,.13,.012),vec3(1.,.55,.13),b);gl_FragColor=vec4(c*b*(1.2+5.*pow(1.-t,4.)),1.);}`}));this.trail.frustumCulled=false;this.group.add(this.trail);
  const cg=new THREE.BufferGeometry();this.cp=new THREE.BufferAttribute(new Float32Array(n*2*3),3);cg.setAttribute('position',this.cp);this.cords=new THREE.LineSegments(cg,haze(new THREE.MeshBasicMaterial({color:0x2a2622})));this.cords.frustumCulled=false;this.group.add(this.cords)}
 // ---- the balloon chain: a long string of lit balloons leaning on the wind, walked slowly across the playa
 chain(){const n=this.CN=this.o.low?60:96,g=new THREE.InstancedBufferGeometry(),q=new THREE.IcosahedronGeometry(1,2);g.setAttribute('position',q.attributes.position);g.setAttribute('normal',q.attributes.normal);g.setAttribute('k',new THREE.InstancedBufferAttribute(Float32Array.from({length:n},(_,i)=>i),1));g.instanceCount=n;this.cu={uO:{value:new V3()},uW:{value:new THREE.Vector2(1,.3)}};
  const POS=`attribute float k;uniform vec3 uO;uniform vec2 uW;uniform float uTime,uPx,uNight;varying float vK;varying float vD;vec3 at(float i){float s=i*2.6+1.2,L=${glsl(n*2.6)};float f=s/L;float x=L*(.30*f+.26*f*f*(1.-.25*f)),y=L*(.86*f-.20*f*f);return uO+vec3(uW.x*x,y,uW.y*x)+vec3(-uW.y,0.,uW.x)*(sin(uTime*.23+f*5.)*7.*f*f*2.+sin(uTime*.7-f*17.)*1.1*f)+vec3(0.,sin(uTime*.4+f*9.)*1.6*f,0.);}`;
  const m=new THREE.MeshStandardMaterial({color:0xf3efe8,roughness:.45});const ex=s=>{Object.assign(s.uniforms,this.cu,{uTime:uT,uPx,uNight:uN});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+POS).replace('#include <begin_vertex>','vec3 q=at(k);float D=distance(q,cameraPosition);float r=max(.17,uPx*D*1.25);vK=k;vD=.17/r;vec3 transformed=position*vec3(1.,1.18,1.)*r+q;');
   s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vK,vD;uniform float uNight,uTime;').replace('#include <emissivemap_fragment>',`{float c=fract(vK*.021-uTime*.035);vec3 h=clamp(abs(fract(c+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);totalEmissiveRadiance+=mix(h*h,vec3(1.),.10)*uNight*(.9+1.4*max(0.,dot(normal,normalize(vViewPosition))))*mix(1.,vD,.35);}`)};ex.key='lifeC';this.ball=new THREE.Mesh(g,haze(m,ex));this.ball.frustumCulled=false;this.group.add(this.ball);
  this.line=new THREE.Vector3()}
 // ---- where to go
 // a new place, near friends if there are any
 settle(a,e,any){if(a.lead){const l=a.lead,c=Math.cos(l.h),q=-Math.sin(l.h);for(const k of[1,-1,1.8]){a.x=l.x+c*a.off[0]*k-q*a.off[1];a.z=l.z+q*a.off[0]*k+c*a.off[1];if(this.open(a.x,a.z,1)&&!this.inView(a.x,a.z,e))break}a.h=l.h;a.v=l.v;if(this.inView(a.x,a.z,e)){a.fade=0;a.out=0}}else this.spawn(a,e,any);a.fade=0}
 spawn(a,e,any){const o=this.o;for(let t=0;t<14;t++){const w=e.drive&&Math.abs(e.v)>3?Math.atan2(-Math.sin(e.h)*Math.sign(e.v),Math.cos(e.h)*Math.sign(e.v))+(rnd()-.5)*2.6:rnd()*TAU,r=any?12+Math.pow(rnd(),.7)*(a.k=='ride'?135:75):(a.k=='ride'?115:80)+rnd()*45;a.x=this.fx+Math.cos(w)*r;a.z=this.fz+Math.sin(w)*r;if(a.fan){if(any&&!a.mate){const r=13+rnd()*22;a.x=this.fx+Math.cos(w)*r;a.z=this.fz+Math.sin(w)*r}if(a.mate&&t<8){const q=rnd()*TAU;a.x=a.mate.x+Math.cos(q)*2.9;a.z=a.mate.z+Math.sin(q)*2.9}if(e.cars.some(c=>this.gap(a.x,a.z,c)[0]<4))continue;if(!this.open(a.x,a.z,3))continue}if(this.open(a.x,a.z,1.5)&&!this.inView(a.x,a.z,e))break}a.fade=any?1:0;a.gone=1;a.v=0;a.wait=0;this.goal(a,e);a.h=Math.atan2(-(a.tz-a.z),a.tx-a.x)}
 open(x,z,m){const r=Math.hypot(x,z);if(r>this.o.limit(x,z))return false;for(const s of this.o.solid)if((x-s[0])**2+(z-s[1])**2<(s[2]+m)**2)return false;return true}
 // the space between the camera and the car stays clear, and so does the front of the lineup
 inView(x,z,e,pad=0){if(e.mode=='row'&&z>e.rowz-4.5&&z<e.rowz+70&&Math.abs(x)<e.roww+12)return true;const ax=e.cam.x,az=e.cam.z,bx=this.fx-ax,bz=this.fz-az,L=bx*bx+bz*bz||1,t=clamp(((x-ax)*bx+(z-az)*bz)/L,-.15,1);return Math.hypot(x-ax-bx*t,z-az-bz*t)<lerp(5.5,2.6,Math.max(0,t))+pad}
 // someone on foot decides where to go next: closer to the music, over to a friend, to a piece of art, or a little farther out to look around
 plan(a,e){const sp=this.sp,o=this.o,ds=sp?Math.hypot(sp.x-a.x,sp.z-a.z):1e9,ok=(x,z)=>this.free(x,z,e.cars,1.1)&&!this.inView(x,z,e,1),P=a.pl||(a.pl={});a.dw=0;a.bd=1e9;a.bt=0;a.tk=null;a.pace=.78+rnd()*.42;P.d=0;P.b=null;
  const put=(x,z,fx,fz,T,k,at)=>{P.x=a.tx=x;P.z=a.tz=z;P.fx=fx;P.fz=fz;P.T=T;P.k=k;P.s=at;return true},u=rnd(),near=a.k=='dance'?.42:.22;
  // the same piece from one more side, once
  if(P.k=='art'&&!P.again&&chance(.35)){const s=P.s,w0=Math.atan2(a.z-s[1],a.x-s[0]),r=Math.max(s[2]+2,Math.hypot(a.x-s[0],a.z-s[1])+(rnd()-.5)*3);for(let t=0;t<4;t++){const w=w0+(rnd()<.5?-1:1)*(.45+rnd()*.5),x=s[0]+Math.cos(w)*r,z=s[1]+Math.sin(w)*r;if(ok(x,z)){P.again=1;return put(x,z,s[0],s[1],9+rnd()*15,'art',s)}}}
  const last=P.k=='art'?P.s:P.was;P.was=last;P.again=0;
  if(ds<75&&u<near+(ds>30?.2:0)){const c=Math.cos(sp.h),q=Math.sin(sp.h),dx=a.x-sp.x,dz=a.z-sp.z,w=Math.atan2(dx*q+dz*c,dx*c-dz*q),t={};for(let i=0;i<8;i++){t.ri=w+(rnd()-.5)*(1.1+i*.2);t.rr=3.5+Math.pow(rnd(),1.2)*12;this.ringAt(t,sp);if(ok(t.tx,t.tz)&&Math.hypot(t.tx-a.x,t.tz-a.z)>2){P.d=chance(.5)?1:0;return put(t.tx,t.tz,sp.x,sp.z,14+rnd()*30,'car',null)}}}
  if(u<near+.24){let b=null,n=0;for(const c of this.a){if(c===a||c.k!='walk'&&c.k!='dance'||c.hid||c.fade<.9||c.v>.1||!(c.dw>4)||c.lead||c.tk||c.dance)continue;const d=Math.hypot(c.x-a.x,c.z-a.z);if(d<3||d>38)continue;n++;if(rnd()*n<1)b=c}
   if(b){const w=Math.atan2(a.z-b.z,a.x-b.x)+(rnd()-.5)*.6,x=b.x+Math.cos(w)*1.15,z=b.z+Math.sin(w)*1.15;if(ok(x,z)){P.b=b;return put(x,z,b.x,b.z,12+rnd()*22,'friend',null)}}}
  if(u<.86){let c=null,n=0;for(const s of o.spots){if(s===last)continue;const d=Math.hypot(s[0]-a.x,s[1]-a.z)-s[2];if(d<4||d>75||Math.hypot(s[0]-this.fx,s[1]-this.fz)>125)continue;const w=1/(12+d);n+=w;if(rnd()*n<w)c=s}
   if(c)for(let i=0;i<6;i++){const w=Math.atan2(a.z-c[1],a.x-c[0])+(rnd()-.5)*1.7,r=c[2]+2.2+rnd()*5.5,x=c[0]+Math.cos(w)*r,z=c[1]+Math.sin(w)*r;if(ok(x,z))return put(x,z,c[0],c[1],13+rnd()*26,'art',c)}}
  for(let i=0;i<10;i++){const out=Math.hypot(a.x-this.fx,a.z-this.fz)>62,h=(out?Math.atan2(-(this.fz-a.z),this.fx-a.x):a.h)+(rnd()-.5)*(1.3+i*.5),r=10+rnd()*26,x=a.x+Math.cos(h)*r,z=a.z-Math.sin(h)*r;if(ok(x,z)){const v=h+(rnd()-.5)*2.4;return put(x,z,x+Math.cos(v)*30,z-Math.sin(v)*30,4+rnd()*8,'out',null)}}
  put(a.x,a.z,a.x+Math.cos(a.h)*9,a.z-Math.sin(a.h)*9,3+rnd()*4,'out',null)}
 // no closer to a place for a while: something is in the way
 stuck(a,d,dt){if(d<a.bd-.25||!(a.bd<1e9)){a.bd=d;a.bt=0}else a.bt=(a.bt||0)+dt;return a.bt>2.6}
 // walking there, then standing around. Gives: speed, where to, standing or not
 visit(a,dt,e,run){const P=a.pl;if(!P||!P.k){this.plan(a,e);return[0,a.x,a.z,1]}
  if(a.dw>0){a.dw-=dt;if(a.tk&&(a.tk.t-=dt)<=0)a.tk=null;let x=P.fx,z=P.fz;if(P.b){x=P.b.x;z=P.b.z;if(P.b.v>.4)a.dw=Math.min(a.dw,1+a.seed*2)}else if(a.tk){x=a.tk.o.x;z=a.tk.o.z}a.fh=Math.atan2(-(z-a.z),x-a.x);a.dance=P.d&&!a.tk?1:0;if(a.dw<=0)this.plan(a,e);return[0,a.x,a.z,1]}
  const b=P.b;if(b){if(b.v>.35||b.hid||b.fade<.5){this.plan(a,e);return[0,a.x,a.z,1]}}
  const d=Math.hypot(P.x-a.x,P.z-a.z),st=this.stuck(a,d,dt);if(d<.55||st&&d<5){a.dw=P.T;a.arr=(a.arr||0)+1;a.stand=(a.stand||0)+1;if(b){const o=a;b.tk={o,t:P.T};b.dw=Math.max(b.dw,P.T+.5+rnd()*3)}return[0,a.x,a.z,1]}
  if(st){this.plan(a,e);return[0,a.x,a.z,1]}if(a.m>1&&(a.i+Math.floor(uT.value*2))%2==0)a.slow=this.a.some(f=>f.lead===a&&!f.hid&&(f.x-a.x)**2+(f.z-a.z)**2>36);if(a.slow){a.bt=0;return[.3,P.x,P.z,0]}return[Math.min(run*a.pace,.4+d*.55),P.x,P.z,0]}
 // friends of someone who walks: beside them on the way; where they stop, each finds one place, in a row in front of what they look at or in a circle to talk
 along(a,dt,e,run){const l=a.lead,P=l.pl;if(l.dw>0&&P){if(a.sn!==l.stand){a.sn=l.stand;a.bd=1e9;a.bt=0;const h=Math.atan2(-(P.fz-l.z),P.fx-l.x),c=Math.cos(h),q=-Math.sin(h);a.ring=a.m>2&&P.k!='car'&&(P.k=='out'||(l.stand+l.i)%3==0)||P.k=='out';
    if(a.ring){const R=a.wear?1.75:a.m>3?.95:.72,w=Math.PI+a.j/a.m*TAU,u=R+Math.cos(w)*R,v=Math.sin(w)*R;a.sx=l.x+c*u-q*v;a.sz=l.z+q*u+c*v;a.lx=l.x+c*R;a.lz=l.z+q*R}else{const v=((a.j&1)?1:-1)*Math.ceil(a.j/2)*(a.wear?2.35:.82+a.seed*.35),u=-.15-a.seed*.45;a.sx=l.x+c*u-q*v;a.sz=l.z+q*u+c*v;a.lx=P.fx;a.lz=P.fz}a.at=0}
   const d=Math.hypot(a.sx-a.x,a.sz-a.z);if(a.at||d<.35||this.stuck(a,d,dt)){a.at=1;a.wt=rnd()*1.4;a.fh=Math.atan2(-(a.lz-a.z),a.lx-a.x);a.dance=P.d&&a.seed<.7?1:0;return[0,a.x,a.z,1]}return[clamp(d*.8,.3,run),a.sx,a.sz,0]}
  if(a.wt>0){a.wt-=dt;return[0,a.x,a.z,1]}
  const c=Math.cos(l.h),s=-Math.sin(l.h),x=l.x+c*a.off[0]-s*a.off[1],z=l.z+s*a.off[0]+c*a.off[1],f=(x-a.x)*c+(z-a.z)*s;if(l.v<.15&&Math.hypot(x-a.x,z-a.z)<1.6)return[0,a.x,a.z,1];const d=Math.hypot(x-a.x,z-a.z);if(d>5&&this.stuck(a,d,dt)){a.bd=1e9;a.bt=0;if(this.sees(a.x,a.z,e))a.wt=2+rnd()*3;else a.out=1}return d>3?[Math.min(run*1.3,.5+d*.5),x,z,0]:[clamp(l.v+f*.6,0,run*1.25),x+c*Math.max(2,l.v*2),z+s*Math.max(2,l.v*2),0]}
 goal(a,e){const o=this.o,far=a.k=='ride';if(!a.lead&&(a.k=='walk'||a.k=='dance'))return this.plan(a,e);for(let t=0;t<10;t++){const s=chance(.5)&&o.spots.length?pick(o.spots):null;if(s&&(s[0]-a.x)**2+(s[1]-a.z)**2<(far?260:110)**2){const w=rnd()*TAU,r=s[2]+2.5+rnd()*5;a.tx=s[0]+Math.cos(w)*r;a.tz=s[1]+Math.sin(w)*r;a.face=s;a.lap=2+Math.floor(rnd()*4);a.way=rnd()<.5?-1:1}else{const w=rnd()*TAU,r=far?60+rnd()*120:20+rnd()*50;a.tx=lerp(a.x,this.fx,.45)+Math.cos(w)*r;a.tz=lerp(a.z,this.fz,.45)+Math.sin(w)*r;a.face=null}if(this.open(a.tx,a.tz,1.5)&&!this.inView(a.tx,a.tz,e,1))return}}
 // e: cam, cp (projection), foc, mode, drive, x z h v (the car you drive), box, cars [{x,z,h,box}], song {x,z,h,box}|null, kick (seconds since the last kick, or null), rowz, roww, wind, px
 update(dt,e){const n=this.n;this.fx=e.foc.x;this.fz=e.foc.z;this.camP=e.cam;uPx.value=e.px;const N=uN.value;
  // the beat: the time between kicks sets how fast people dance
  if(e.kick!=null){if(e.kick<this.lk){const g=this.kg+this.lk;if(g>.3&&g<1.1)this.iv=lerp(this.iv||g,g,.3);this.beatN++}this.lk=e.kick;this.kg=dt;this.ph=this.beatN+Math.min(1,e.kick/(this.iv||.5))}else{this.lk=0;this.kg=0;this.ph+=dt*1.9;this.beatN=Math.floor(this.ph)}
  {const b=e.bpm||112;this.bpm=b;this.bt=(this.bt||0)+dt*b/60;if(e.beat!=null){const d=e.beat-this.bt;if(Math.abs(d)>.6){const j=Math.round(d/16)*16;this.bt+=j;if(Math.abs(d-j)>.6){this.bt=e.beat;this.cut=(this.cut||0)+1}}else this.bt+=d*Math.min(1,dt*4)}}
  uPulse.value=Math.exp(-(this.ph%1)*4);
  this.track(e,dt);const sp=e.song&&e.song.still>1?e.song:null,cars=e.cars;if(!this.started){for(const a of this.a)this.spawn(a,e,true);this.started=1}this.sp=sp;this.floor(sp,e,dt);this.np=0;this.age=(this.age||0)+dt;this.leave(sp,e);
  // the view leaps to another car, or the lineup glides far: everyone fades out, and once it has come to rest a new crowd fades in there
  {const o=this.ff||(this.ff={x:this.fx,z:this.fz,v:0,c:0}),d=Math.hypot(this.fx-o.x,this.fz-o.z);o.x=this.fx;o.z=this.fz;if(dt>0){const v=d/dt;o.v=v;if(d>25||e.mode=='row'&&v>20)this.away=1;o.c=v<5?o.c+dt:0;if(this.away&&o.c>.2&&this.a.every(a=>a.fade<=0)){this.away=0;for(const a of this.a){a.fol=a.slot=null;a.ri=null;a.out=0;this.settle(a,e,true)}}}}
  const wet=this.wet=e.wet>(this.wet?.25:.4);if(!wet)this.join(dt,e);
  for(const a of this.a){const d0=Math.hypot(a.x-this.fx,a.z-this.fz),mx=a.k=='ride'?185:a.k=='kite'?420:a.k=='spin'?150:135;if(a.fol){if(d0>mx+60){a.fol=null;this.spawn(a,e,false)}}else if(!a.lead&&d0>mx||a.lead&&Math.hypot(a.x-a.lead.x,a.z-a.lead.z)>70){if(a.lead){a.x=a.lead.x+(rnd()-.5)*5;a.z=a.lead.z+(rnd()-.5)*5;a.h=a.lead.h;a.v=a.lead.v;a.fade=0}else this.spawn(a,e,false)}
   if(a.suit!=null){const on=this.suits&&uN.value<(a.wear?.75:.6)?1:0;if(on!=(a.wear||0)&&(a.fade<=.01||!this.sees(a.x,a.z,e)&&(a.R||99)>7)){a.wear=on;a.pi=a.kind=a.pr=a.lr=null}}if(this.away){a.fade=Math.max(0,a.fade-dt*4);if(!a.fade)continue}else if(wet&&a.dry){a.fol=a.slot=null;a.out=0;a.fade=Math.max(0,a.fade-dt*.8);if(!a.fade){a.hid=1;continue}}else if(a.hid){a.hid=0;this.settle(a,e,true)}else if(a.out){a.fade=Math.max(0,a.fade-dt*3);if(!a.fade){a.out=0;this.settle(a,e,false)}}else a.fade=Math.min(1,a.fade+dt*(1.1+a.seed));let want=0,wx=a.tx,wz=a.tz,dn=0,run=(a.cr||1.1)*(wet?.72:1);a.dance=0;
   if(a.fol){const f=this.follow(a,dt,e);want=f[0];wx=f[1];wz=f[2];dn=f[3]}
   else if(a.lead&&a.k=='walk'){const f=this.along(a,dt,e,run);want=f[0];wx=f[1];wz=f[2];dn=f[3]}
   else if(a.lead){const l=a.lead,c=Math.cos(l.h),s=-Math.sin(l.h);wx=l.x+c*a.off[0]-s*a.off[1];wz=l.z+s*a.off[0]+c*a.off[1];const f=(wx-a.x)*c+(wz-a.z)*s;want=clamp(l.v+f*.6,0,run*1.25);if(l.v<.3&&Math.hypot(wx-a.x,wz-a.z)<.8)want=0;else{wx+=c*Math.max(2,l.v*2);wz+=s*Math.max(2,l.v*2)}if(!want)dn=1}
   else if(a.k=='dance'){// a place in the crowd, on the ring around the sound car
    if(sp&&a.fj!=null&&this.fl){const f=this.onFloor(a,sp,e,dt,run);want=f[0];wx=f[1];wz=f[2];dn=f[3]}else if(sp){if(a.src!=sp.id||a.ri==null){a.src=sp.id;const far=Math.hypot(sp.x-a.x,sp.z-a.z)>25&&(this.age<3||!this.sees(a.x,a.z,e));for(let t=0;t<12;t++){a.ri=rnd()*TAU;a.rr=a.mill?4+rnd()*13:3+Math.pow(rnd(),1.1)*9;this.ringAt(a,sp);if(!this.inView(a.tx,a.tz,e)&&this.free(a.tx,a.tz,cars,1.1)&&(!far||this.age<3||!this.sees(a.tx,a.tz,e)))break}if(far&&(this.age<3||!this.sees(a.tx,a.tz,e))){a.x=a.tx;a.z=a.tz;a.v=0;a.fade=0;if(a.mill){this.plan(a,e);const P=a.pl;P.k='car';P.b=null;P.fx=sp.x;P.fz=sp.z;P.x=a.x;P.z=a.z;P.d=chance(.4)?1:0;a.dw=3+rnd()*25;a.stand=(a.stand||0)+1}}}else if(a.mill);else if((a.chk=(a.chk||rnd())-dt)<0){a.chk=.7+rnd();if(this.inView(a.tx,a.tz,e)){a.ri+=1.1+rnd()*2}}if(a.mill){const f=this.visit(a,dt,e,run);want=f[0];wx=f[1];wz=f[2];dn=f[3]}else{if((a.mt-=dt)<0){a.mt=25+rnd()*40;a.ri+=(rnd()-.5)*.9;a.at=0;a.bd=1e9;a.bt=0}this.ringAt(a,sp);wx=a.tx;wz=a.tz;const d=Math.hypot(wx-a.x,wz-a.z);if(d>6)a.at=0;if(d<1||d<4&&this.stuck(a,d,dt))a.at=1;want=a.at?0:clamp(d*.6,.4,run*1.15);if(!want){dn=1;a.dance=1;a.fh=Math.atan2(-(sp.z-a.z),sp.x-a.x)}}}
    else{a.ri=null;const f=this.visit(a,dt,e,run);want=f[0];wx=f[1];wz=f[2];dn=f[3]}}
   else if(a.k=='walk'){const f=this.visit(a,dt,e,run);want=f[0];wx=f[1];wz=f[2];dn=f[3]}
   else if(a.k=='spin'||a.k=='kite'){want=a.k=='kite'?.35:0;const d=Math.hypot(wx-a.x,wz-a.z);if(a.k=='kite'&&d<3)this.goal(a,e);if(a.fan){dn=1;const b=Math.atan2(-(e.cam.z-a.z),e.cam.x-a.x);if((a.tt=(a.tt??6+a.seed*12)-dt)<0){a.tt=15+rnd()*12;a.tn=TAU}if(a.tn>0){a.tn-=Math.max(0,a.tr||0)*dt;a.fh=a.h+1.1}else if(a.fb==null||Math.abs(wrap(b-a.fb))>.75){a.fb=b+(rnd()-.5)*.5;a.fh=a.fb}else a.fh=a.fb+.28*Math.sin(uT.value*.55+a.i)}else if(a.k=='spin'){dn=1;a.fh=Math.atan2(-(e.cam.z-a.z),e.cam.x-a.x)}}
   else{const d=Math.hypot(wx-a.x,wz-a.z);if(a.wait>0){a.wait-=dt;dn=1;if(a.face)a.fh=Math.atan2(-(a.face[1]-a.z),a.face[0]-a.x);if(a.wait<=0)this.goal(a,e)}else if(d<(a.k=='ride'?4:1.2)){this.goal(a,e)}else want=Math.min(run,.5+d*.5)}
   if(a.wear){const l=a.lead||a;if(l===a&&a.dw>0)a.dw+=dt*.6;if(l.dw>0&&!want&&(a.at||l===a)&&((l.stand||0)+l.i)%4)a.dance=1}this.steer(a,e,want,wx,wz,dt,cars,dn);
   a.R=Math.hypot(a.x-e.cam.x,a.z-e.cam.z)}
  // ---- draw lists: what is close gets the fine shape and a shadow, what is behind the camera is left out
  const F=this.folk;if(F){F.group.visible=true;F.begin();if(this.suits)this.suits.begin()}
  const L={pn:0,pf:0,bn:0,bf:0};const put=(m,r)=>{this[m].geometry.attributes.iI.array[L[m]++]=r};let nd=0;const seen=(x,z,r)=>{t3.set(x,1,z);const d=t3.distanceTo(e.cam);if(d<9)return true;t3.applyMatrix4(e.cp);return t3.z<1.02&&Math.abs(t3.x)<1.06+4/d&&Math.abs(t3.y)<1.2+6/d||(r&&d<26)};
  const nr=this.o.low?16:26,wheel=(r,x,z,h,ln)=>{const k=this.bk[r];if(!k.lit||!(k.b&(RIMS|SPOKES)))return;const c=Math.cos(h),s=-Math.sin(h),v=clamp(Math.abs(k.v||0)/2.6,0,1)*k.fade*(k.b&SPOKES?1:.45);if(v<.02)return;for(const w of[RW,FW_]){const j=nd++*4,A=this.dA.array,B=this.dB.array,D=this.dC.array;A[j]=x+c*w;A[j+1]=z+s*w;A[j+2]=h;A[j+3]=ln;B[j]=k.g1[0];B[j+1]=k.g1[1];B[j+2]=k.g1[2];B[j+3]=v;D[j]=k.g2[0];D[j+1]=k.g2[1];D[j+2]=k.g2[2];D[j+3]=k.art+Math.min(.99,k.seed)}};
  const night=N>.01,bl=r=>{const k=this.bk[r];if(!night||!k.lit)return;const b=k.b,s=((b&RIMS?.8:0)+(b&SPOKES?.7:0)+(b&FRAME?.6:0)+(b&WHIP?.5:0))*k.fade;const c=[0,1,2].map(i=>k.g1[i]*.6+k.g2[i]*.4);this.puddle(k.x,k.z,c,s*N*.62,2.1);this.puddle(k.x,k.z,c,s*N*.10,5.2);if(b&HEAD&&(k.v||0)>.4){const x=Math.cos(k.h),z=-Math.sin(k.h);this.puddle(k.x+x*3.4,k.z+z*3.4,[1,.93,.80],N*.55*k.fade,1.0,x*2.6,z*2.6)}};
  this.fans.begin();for(const a of this.a){if(a.fan&&(!F||a.fade<=0||a.R>130)){a.gone=1;continue}if(a.fade<=0){if(a.k=='spin'){const n=this.TS*12;this.tp.array.fill(0,a.fi*n,a.fi*n+n);this.cp.array.fill(0,a.fi*12,a.fi*12+12)}continue}if(!seen(a.x,a.z,1)&&a.k!='spin'&&a.k!='kite')continue;this.pose(a,dt,e);if(F)this.real(a,dt,put,e);else{a.set();put(a.R<nr?'pn':'pf',a.i)}if(a.k=='ride'){put(a.R<nr?'bn':'bf',a.b);wheel(a.b,a.x,a.z,a.h,a.lean);bl(a.b)}
   if(a.fan){const k=Math.max(N,this.fans.lit*.35);if(k>.01&&a.gx!=null){const f=.88+.07*Math.sin(uT.value*19+a.i*5)+.05*Math.sin(uT.value*31+a.i);this.puddle(a.gx,a.gz,[1,.40,.09],k*1.05*f*a.fade*clamp(1.9-a.gy*.5,.6,1.3),6)}}else if(night&&a.glow>.03){if(a.k=='spin'){const f=.85+.15*Math.sin(uT.value*23+a.i*5);this.puddle(a.x,a.z,[1,.42,.10],N*2.6*f*a.fade,6.5)}else if(a.k!='ride')this.puddle(a.x,a.z,a.g,N*(a.totem?.34:.15)*a.fade,a.totem?2.6:1.5)}}
  this.fans.end();for(const p of this.all){{const t=p.ws!=wet&&(p.ws||wet)?0:wet&&!p.sd?0:1;if(p.wf!=t){p.wf=t>p.wf?Math.min(t,p.wf+dt*1.2):Math.max(t,p.wf-dt*1.2);this.bikeAt(p.r,p.x,p.z,p.h,p.lean,0,p.cr||0,(p.ws&&p.sd?.2:.8)*p.wf,p.wf)}else if(!p.wf&&p.ws!=wet){p.ws=wet;p.lean=.16}}if(p.off||p.wf<=0)continue;if(p.ex&&!this.free(p.x,p.z,e.cars,-1.5)){p.off=1;continue}const d=Math.hypot(p.x-e.cam.x,p.z-e.cam.z);if(d>230||!seen(p.x,p.z,1))continue;put(d<nr?'bn':'bf',p.r);bl(p.r)}
  for(const k in L){const g=this[k].geometry;g.instanceCount=L[k];g.attributes.iI.needsUpdate=true;this[k].visible=L[k]>0}
  if(F&&e.more)try{e.more(F)}catch(x){console.error(x)}
  if(F){(this.lie||(this.lie=new Lying(this.o.low,this.o.solid))).tick(F,e,dt,uN.value,wet);this.o.ride?.(F,e,dt);F.end()}
  this.P.t.needsUpdate=this.B.t.needsUpdate=true;this.disc.geometry.instanceCount=nd;this.disc.visible=nd>0&&night;for(const a of[this.dA,this.dB,this.dC])a.needsUpdate=true;this.pool.geometry.instanceCount=this.np;this.pA.needsUpdate=this.pB.needsUpdate=true;this.pool.visible=this.np>0;this.trail.visible=this.cords.visible=night;this.tp.needsUpdate=this.cp.needsUpdate=true}
 sees(x,z,e){t3.set(x,1,z).applyMatrix4(e.cp);return t3.z<1&&t3.z>-1&&Math.abs(t3.x)<1.05&&Math.abs(t3.y)<1.3}
 // how fast each car moves, worked out from where it was a moment ago. still: seconds since it last rolled
 track(e,dt){const M=this.mv||(this.mv={});for(const c of e.cars){const m=M[c.id]||(M[c.id]={x:c.x,z:c.z,vx:0,vz:0,still:9}),dx=c.x-m.x,dz=c.z-m.z;if(dt>0){if(Math.hypot(dx,dz)>5){m.vx=m.vz=0}else{const k=Math.min(1,dt*6);m.vx+=(dx/dt-m.vx)*k;m.vz+=(dz/dt-m.vz)*k}}m.x=c.x;m.z=c.z;c.vx=m.vx;c.vz=m.vz;c.sp=Math.hypot(m.vx,m.vz);m.still=c.sp>.7?0:m.still+dt;m.fast=c.sp>5.6?(m.fast||0)+dt:0;c.fast=m.fast;c.still=m.still}}
 // a music car on the move picks up a pack of riders. They swarm behind and beside it, and gather round when it stops
 join(dt,e){if((this.jt=(this.jt||0)-dt)>0)return;this.jt=.4;const L=e.cars.filter(c=>c.song&&c.play!==false&&Math.hypot(c.x-this.fx,c.z-this.fz)<170).sort((a,b)=>Math.hypot(a.x-this.fx,a.z-this.fz)-Math.hypot(b.x-this.fx,b.z-this.fz)),max=Math.round((this.o.low?4:10)*(uN.value>.3?1:.5)),byId={};for(const c of e.cars)byId[c.id]=c;const n={};
  for(const a of this.a)if(a.fol){const c=byId[a.fol];if(!c||!c.song||c.play===false||Math.hypot(a.x-c.x,a.z-c.z)>78||c.still>18+a.seed*40||c.fast>2.5){a.fol=null;a.slot=null;this.goal(a,e)}else n[a.fol]=(n[a.fol]||0)+1}
  let left=max-Object.values(n).reduce((x,y)=>x+y,0);for(const c of L){if(c.still>6||c.sp>4.8)continue;const want=Math.min(left,Math.ceil(max*.7)-(n[c.id]||0));if(want<=0)continue;const R=this.a.filter(a=>a.k=='ride'&&!a.fol).map(a=>[Math.hypot(a.x-c.x,a.z-c.z),a]).sort((x,y)=>x[0]-y[0]);let k=Math.min(want,1);
   for(const[d,a]of R){if(k<=0)break;if(d>75){ // riders far off show up behind the car if nobody is looking there
     const h=Math.atan2(-c.vz,c.vx),w=26+rnd()*24,o=(rnd()-.5)*24,x=c.x-Math.cos(h)*w+Math.sin(h)*o,z=c.z+Math.sin(h)*w+Math.cos(h)*o;if(this.sees(a.x,a.z,e)&&d<150||this.sees(x,z,e)||!this.free(x,z,e.cars,1.2))continue;a.out=0;a.x=x;a.z=z;a.h=h;a.v=c.sp;a.fade=0}
    a.fol=c.id;a.slot=null;a.lag=rnd()*1.5;k--;left--}}}
 follow(a,dt,e){const c=e.cars.find(c=>c.id==a.fol);if(!c)return[0,a.x,a.z,1];if(!a.slot){const sg=rnd()<.5?-1:1;a.slot={b:-8-rnd()*24,o:sg*(2+rnd()*11),w:rnd()*9,ri:null,go:rnd()<.35?sg:0,lap:0}}const s=a.slot,t=uT.value;
  if(c.still>.9+a.lag){if(s.ri==null){for(let i=0;i<14;i++){s.ri=Math.atan2(a.z-c.z,a.x-c.x)+c.h+(rnd()-.5)*(3.4+i*.25);s.rr=8+rnd()*11;a.ri=s.ri;a.rr=s.rr;this.ringAt(a,c);if(this.free(a.tx,a.tz,e.cars,1.2)&&!this.inView(a.tx,a.tz,e,.8))break}s.tx=a.tx;s.tz=a.tz}if(s.go){a.ri=s.ri;a.rr=s.rr;this.ringAt(a,c);if(Math.hypot(a.tx-a.x,a.tz-a.z)<5){const q=2.6*dt/(s.rr+(c.box[1]+c.box[2])*.5);s.ri+=s.go*q;if((s.lap+=q)>4.4){s.go=0;s.tx=a.x;s.tz=a.z;s.in=1}a.ri=s.ri;this.ringAt(a,c)}return[clamp(Math.hypot(a.tx-a.x,a.tz-a.z)*.45,1.5,a.cr*.85),a.tx,a.tz,0]}const d=Math.hypot(s.tx-a.x,s.tz-a.z);if(d<1.3||s.in&&d<2.6){s.in=1;a.fh=Math.atan2(-(c.z-a.z),c.x-a.x);return[0,a.x,a.z,1]}s.in=0;return[clamp(d*.5,.9,a.cr),s.tx,s.tz,0]}
  if(c.still==0){s.ri=null;s.in=0}else if(s.ri!=null&&s.in)return[0,a.x,a.z,1];
  const ux=c.sp>.3?c.vx/c.sp:Math.cos(c.h),uz=c.sp>.3?c.vz/c.sp:-Math.sin(c.h),b=s.b+1.6*Math.sin(t*.31+s.w),o=s.o+Math.sign(s.o)*(c.box[2]+.4)+.9*Math.sin(t*.47+s.w*2),X=c.x+ux*b-uz*o,Z=c.z+uz*b+ux*o,f=(X-a.x)*ux+(Z-a.z)*uz;return[clamp(c.sp+f*.22,.8,5.4),X+ux*Math.max(3,c.sp*1.6),Z+uz*Math.max(3,c.sp*1.6),0]}
 // friends leave their bikes in a loose ring outside the crowd. The ring moves only when the music starts somewhere else
 leave(sp,e){const s=sp;if(s&&(this.exs!=s.id||Math.hypot(s.x-this.exx,s.z-this.exz)>14)&&(this.age<3||this.ex.every(p=>p.off||!this.sees(p.x,p.z,e)||Math.hypot(p.x-s.x,p.z-s.z)>90))){this.exs=s.id;this.exx=s.x;this.exz=s.z;const q={};for(const p of this.ex){for(let t=0;t<10;t++){q.ri=rnd()*TAU;q.rr=10.5+rnd()*3.5;this.ringAt(q,s);p.off=this.free(q.tx,q.tz,e.cars,1.4)&&!this.inView(q.tx,q.tz,e,1)&&(this.age<3||!this.sees(q.tx,q.tz,e))?0:1;if(!p.off)break}p.x=q.tx;p.z=q.tz;p.h=rnd()*TAU;p.cr=rnd()*6;this.bikeAt(p.r,p.x,p.z,p.h,p.lean,0,p.cr,.8*p.wf,p.wf)}}}
 // places in front of the speakers, in rows, a little uneven. It moves along the car when the camera needs the room
 // look-alikes don't stand next to each other on the floor
 mixFloor(){this.mixed=1;const l=this.a.filter(a=>a.fj!=null).sort((a,b)=>a.fj-b.fj),n={},o=[];for(const a of l)n[a.pi]=(n[a.pi]||0)+1;for(let j=0;l.length;j++){let b=0,best=-1;l.forEach((a,i)=>{let d=9;o.forEach((q,m)=>{if(q.pi==a.pi)d=Math.min(d,Math.hypot(m%6-j%6,Math.floor(m/6)-Math.floor(j/6)))});d+=n[a.pi]*.3;if(d>best){best=d;b=i}});const a=l.splice(b,1)[0];n[a.pi]--;a.fj=j;o.push(a)}}
 floor(sp,e,dt){if(!sp||!(sp.loud>=.9)){this.fl=null;return}if(!this.mixed)this.mixFloor();let f=this.fl;const N=this.a.filter(a=>a.fj!=null).length;if(f&&f.id==sp.id&&(f.t-=dt)>0)return;const wide=e.wild>.3?1:1.3,at=(j,sd,u0)=>{const k=Math.floor(j/6),h=x=>{x=Math.sin(j*12.9898+x*78.233)*43758.5453;return x-Math.floor(x)-.5},u=((j%6)-2.5+(k&1?.5:0))*1.12*wide+u0+h(1)*.45,v=2.5+k*1.12*wide+h(2)*.45,lx=sp.box[0]+u,lz=sd*(sp.box[2]+v),c=Math.cos(sp.h),s=Math.sin(sp.h);return[sp.x+lx*c+lz*s,sp.z-lx*s+lz*c]},bad=p=>p.filter(q=>this.inView(q[0],q[1],e,.5)||!this.open(q[0],q[1],.6)||e.cars.some(c=>c.id!=sp.id&&this.gap(q[0],q[1],c)[0]<1)).length,all=(s,u)=>Array.from({length:N},(_,j)=>at(j,s,u));
  if(f&&f.id==sp.id){f.t=1.5;if(Math.hypot(f.x-sp.x,f.z-sp.z)<1.5&&bad(f.p)<N*.35)return}
  const cs=Math.sign((e.cam.x-sp.x)*Math.sin(sp.h)+(e.cam.z-sp.z)*Math.cos(sp.h))||1,m=Math.max(0,sp.box[1]-2);let b=null,bn=1e9;for(const s of sp.sf?[sp.sf]:[cs,-cs])for(const u of[0,2.5,-2.5,5,-5,7.5,-7.5]){if(Math.abs(u)>m)continue;const p=all(s,u),n=bad(p)+Math.abs(u)*.1;if(n<bn-.5){bn=n;b=p}}this.fl={id:sp.id,x:sp.x,z:sp.z,p:b,t:1.5,v:this.fn=(this.fn||0)+1}}
 // the nearest place to the floor nobody can see right now: out of the picture or behind the car. A dancer far away comes in from there
 comeIn(a,sp,e){if(!this.sees(a.tx,a.tz,e))return[a.tx,a.tz];const cx=e.cam.x,cz=e.cam.z,out=this.gap(cx,cz,sp)[0]>1,c=Math.cos(sp.h),s=Math.sin(sp.h),lx=(cx-sp.x)*c-(cz-sp.z)*s-sp.box[0],lz=(cx-sp.x)*s+(cz-sp.z)*c,X=sp.box[1]*.85,Z=sp.box[2]*.85;
  const hid=(x,z)=>{if(!out)return false;const mx=(x-sp.x)*c-(z-sp.z)*s-sp.box[0]-lx,mz=(x-sp.x)*s+(z-sp.z)*c-lz;let t0=0,t1=1;for(const[o,d,h]of[[lx,mx,X],[lz,mz,Z]]){if(Math.abs(d)<1e-6){if(Math.abs(o)>h)return false;continue}const u=(-h-o)/d,v=(h-o)/d;t0=Math.max(t0,Math.min(u,v));t1=Math.min(t1,Math.max(u,v))}return t1-t0>.02};
  let b=null,m=1e9;const q={};for(let t=0;t<24;t++){q.ri=rnd()*TAU;q.rr=1.6+rnd()*(t<14?4:15);this.ringAt(q,sp);const d=this.round(q.tx,q.tz,a.tx,a.tz,sp)[0];if(d<m&&!this.inView(q.tx,q.tz,e)&&this.free(q.tx,q.tz,e.cars,1.1)&&(!this.sees(q.tx,q.tz,e)||hid(q.tx,q.tz))){m=d;b=[q.tx,q.tz]}}return b}
 // the way from one place to another around the car: how long, and where to go first
 round(x,z,tx,tz,s){const c=Math.cos(s.h),q=Math.sin(s.h),X=s.box[1],Z=s.box[2],L=(x,z)=>[(x-s.x)*c-(z-s.z)*q-s.box[0],(x-s.x)*q+(z-s.z)*c],W=(x,z)=>[s.x+(x+s.box[0])*c+z*q,s.z-(x+s.box[0])*q+z*c],a=L(x,z),b=L(tx,tz),g=Math.sign(b[1])||1,dd=Math.hypot(tx-x,tz-z);
  if(a[1]*g>Z+.5||Math.abs(b[1])<Z)return[dd,tx,tz];const o=e=>Math.hypot(a[0]-e,a[1]-g*(Z+1.3))+Math.hypot(b[0]-e,b[1]-g*(Z+1.3)),E=X+1.6,e=o(E)<o(-E)?E:-E,w=W(e,a[0]*Math.sign(e)>X+1?g*(Z+1.3):Math.min(-g*a[1],Z+1.5)*-g);return[o(e),w[0],w[1]]}
 // one dancer on the floor: walks to the place, stays, faces the speakers
 onFloor(a,sp,e,dt,run){const f=this.fl,p=f.p[a.fj];a.tx=p[0];a.tz=p[1];if(a.fv!=f.id+'_'+f.v){a.fv=f.id+'_'+f.v;a.src=null;a.at=0;a.bd=1e9;a.bt=0;a.jt=0}if(Math.hypot(a.tx-a.x,a.tz-a.z)>14&&(a.jt=(a.jt||0)-dt)<=0){a.jt=.4+rnd()*.5;const q=this.age<3?[a.tx,a.tz]:this.sees(a.x,a.z,e)?null:this.comeIn(a,sp,e);if(q){a.x=q[0];a.z=q[1];a.v=0;a.fade=0;a.bd=1e9;a.bt=0}}
  const d=Math.hypot(a.tx-a.x,a.tz-a.z);if(d>1.9)a.at=0;if(d<.35||d<1.9&&this.stuck(a,d,dt))a.at=1;if(a.at){a.dance=1;const c=Math.cos(sp.h),s=Math.sin(sp.h),lx=(a.x-sp.x)*c-(a.z-sp.z)*s,k=lx*.55,x=sp.x+k*c,z=sp.z-k*s;a.fh=Math.atan2(-(z-a.z),x-a.x)+(a.seed-.5)*.5}const w=a.at||d<2?null:this.round(a.x,a.z,a.tx,a.tz,sp);return[a.at?0:clamp(d*.6,.4,run*1.15),w?w[1]:a.tx,w?w[2]:a.tz,a.at?1:0]}
 ringAt(a,s){const c=Math.cos(a.ri),q=Math.sin(a.ri),hl=s.box[1]+a.rr,hw=s.box[2]+a.rr,lx=s.box[0]+c*hl,lz=q*hw,ch=Math.cos(s.h),sh=Math.sin(s.h);a.tx=s.x+lx*ch+lz*sh;a.tz=s.z-lx*sh+lz*ch}
 // how far a point is outside a car's body, and which way is out
 gap(x,z,c){const dx=x-c.x,dz=z-c.z,ch=Math.cos(c.h),sh=Math.sin(c.h),lx=dx*ch-dz*sh-c.box[0],lz=dx*sh+dz*ch,qx=Math.abs(lx)-c.box[1],qz=Math.abs(lz)-c.box[2];let nx,nz,d;if(qx>0||qz>0){const a=Math.max(qx,0),b=Math.max(qz,0);d=Math.hypot(a,b);nx=a/d*Math.sign(lx);nz=b/d*Math.sign(lz)}else if(qx>qz){d=qx;nx=Math.sign(lx)||1;nz=0}else{d=qz;nx=0;nz=Math.sign(lz)||1}return[d,nx*ch+nz*sh,-nx*sh+nz*ch]}
 free(x,z,cars,m){for(const c of cars)if((x-c.x)**2+(z-c.z)**2<900&&this.gap(x,z,c)[0]<m)return false;return this.open(x,z,m)}
 steer(a,e,want,wx,wz,dt,cars,still){const rd=a.k=='ride',gy=rd?1.0:a.wear?1.05:.45;let dx=wx-a.x,dz=wz-a.z,l=Math.hypot(dx,dz)||1;dx/=l;dz/=l;if(still)dx=dz=0;let px=0,pz=0,hurry=0;const slide=(nx,nz)=>{if(dx*nx+dz*nz>.12)return;const m=a.wl>this.age,c=m?nx*a.wz-nz*a.wx:dz*nx-dx*nz,w=c<0?-1:1;a.wl=this.age+3;a.wx=-nz*w;a.wz=nx*w;dx=a.wx*.985+nx*.17;dz=a.wz*.985+nz*.17};
  // around things in the way
  if(!rd&&!still){let hit=null,hd=2.2;for(const s of this.o.solid){const ox=a.x-s[0],oz=a.z-s[1],R=s[2]+gy;if(Math.abs(ox)>R+2.2||Math.abs(oz)>R+2.2)continue;const d=Math.hypot(ox,oz)||1;if(d<R-.05){px+=ox/d*1.3;pz+=oz/d*1.3}if(l<d-R)continue;const al=-(ox*dx+oz*dz);if(al>0&&Math.abs(ox*dz-oz*dx)<R&&d-R<hd){hd=d-R;hit=s}}if(hit){const ox=a.x-hit[0],oz=a.z-hit[1],d=Math.hypot(ox,oz)||1;if(a.ob!==hit){if(!(a.obt>this.age))a.sg=Math.sign(ox*dz-oz*dx)||1;a.ob=hit}a.obt=this.age+2.5;const k=clamp(1-hd/2.2,0,1),n=.25+.35*k,tx=oz/d*a.sg,tz=-ox/d*a.sg;dx=lerp(dx,tx*-1+ox/d*n,k);dz=lerp(dz,tz*-1+oz/d*n,k)}}
  if(rd)for(const s of this.o.solid){const ox=a.x-s[0],oz=a.z-s[1],R=s[2]+gy+(rd?5:1.6),q=ox*ox+oz*oz;if(q<R*R){const d=Math.sqrt(q)||1,k=(1-(d-s[2]-gy)/(R-s[2]-gy)),sg=Math.sign(ox*dz-oz*dx)||1;px+=(ox/d*.9-oz/d*sg*-.9)*k*1.6;pz+=(oz/d*.9+ox/d*sg*-.9)*k*1.6}}
  for(const c of cars){if((a.x-c.x)**2+(a.z-c.z)**2>900)continue;const[d,nx,nz]=this.gap(a.x,a.z,c),m=gy+(rd?3.5:1);if(d<gy*.7){const k=Math.min(gy*.7-d,dt*(2.5+(c.sp||0)));a.x+=nx*k;a.z+=nz*k}if(d<m&&!rd&&!still&&c.sp<.5&&d>gy*.6){slide(nx,nz);continue}if(d<m){const k=1-(d-gy)/(m-gy);px+=nx*k*1.6;pz+=nz*k*1.6}}
  // a moving car: get out of its path in good time
  for(const c of cars){const av=c.sp;if(!(av>1))continue;const ux=c.vx/av,uz=c.vz/av,rx=a.x-c.x,rz=a.z-c.z,f=rx*ux+rz*uz,q=rx*-uz+rz*ux,w=c.box[2]+gy+1.5;if(f>-c.box[1]-1&&f<c.box[1]+av*2.4+4&&Math.abs(q)<w+av*.08){const sg=Math.sign(q)||1,k=1.4+2.2*(1-Math.abs(q)/(w+av*.08));px+=-uz*sg*k;pz+=ux*sg*k;if(f>0||Math.abs(q)<w-1){hurry=1;a.scare=1.2}}}
  a.scare=Math.max(0,(a.scare||0)-dt);
  if(this.inView(a.x,a.z,e,rd?1.5:.4)){const ax=e.cam.x,az=e.cam.z,bx=this.fx-ax,bz=this.fz-az,L=Math.hypot(bx,bz)||1,sg=Math.sign((a.x-ax)*-bz+(a.z-az)*bx)||1;if(e.mode=='row'&&a.z>e.rowz-5&&Math.abs(a.x)<e.roww+12)a.out=1;if(rd||still||a.out)px+=-bz/L*sg*1.6,pz+=bx/L*sg*1.6;else slide(-bz/L*sg,bx/L*sg);hurry=Math.max(hurry,.4);if(still&&(a.k!='dance'||a.mill&&!(this.fl&&a.fj!=null)))this.goal(a,e)}
  // room for each other
  for(let k=a.i+1;k<this.a.length;k++){const b=this.a[k];if(b.hid)continue;const ox=a.x-b.x,oz=a.z-b.z,m=rd&&b.k=='ride'?1.25:a.wear&&b.wear?2.3:a.wear||b.wear?1.55:gy+.35;if(Math.abs(ox)<m&&Math.abs(oz)<m){const q=ox*ox+oz*oz;if(q<m*m&&q>1e-6){const d=Math.sqrt(q),u=(m-d)*.12;a.x+=ox/d*u;a.z+=oz/d*u;b.x-=ox/d*u;b.z-=oz/d*u}}}
  const pl=Math.hypot(px,pz),mv=pl>.05||!still;let tx=dx+px,tz=dz+pz;const tl=Math.hypot(tx,tz);let tv=still&&pl<.05?0:Math.max(want,Math.min(1,pl)*(rd?2.6:1.2));if(hurry)tv=Math.max(tv,rd?3.8:2*Math.max(hurry,.5));
  a.v+=clamp(tv-a.v,-dt*(rd?2.4:2.2),dt*(hurry?4:rd?1.1:1.2));if(a.v<.02&&!tv)a.v=0;
  let th=mv&&tl>.02?Math.atan2(-tz,tx):a.fh??a.h;const dh=wrap(th-a.h),mr=rd?Math.min(2.1,.5+a.v*.6)*(hurry?1.6:1):hurry?5:a.v<.25?1.3:2.4,tr=clamp(dh*(rd?2:5),-mr,mr);a.tr=lerp(a.tr||0,tr,Math.min(1,dt*6));a.h+=a.tr*dt;if(rd&&Math.abs(dh)>1.6)a.v=Math.min(a.v,2);
  a.x+=Math.cos(a.h)*a.v*dt;a.z-=Math.sin(a.h)*a.v*dt;
  for(const c of cars){if((a.x-c.x)**2+(a.z-c.z)**2>900)continue;const[d,nx,nz]=this.gap(a.x,a.z,c);if(d<gy*.8){a.x+=nx*(gy*.8-d);a.z+=nz*(gy*.8-d)}}
  const r=Math.hypot(a.x,a.z),lm=this.o.limit(a.x,a.z);if(r>lm){a.x*=lm/r;a.z*=lm/r;if(!a.lead)this.goal(a,e)}}
 // ---- the realistic bodies (people.js): which recorded movement each one is in, and how far along
 // what this dancer does next. wild: 0 easy, 1 the front of a big sound system at night. Poles and wide sleeves don't go with both arms up
 move(a,e){const F=this.folk,s=this.sp,d=s?Math.max(0,this.gap(a.x,a.z,s)[0]):20,w=(e.wild||0)*(1.06-.045*Math.min(d,16))+(a.seed-.5)*.30;
  const l=w>.62?['jump','pogo','leap','leap','skip','fist','fist','wave','roof','stomp','nod']:w>.36?['fist','wave','roof','step','nod','stomp','nod','','']:['sway','float','step','nod','sway','',''];let k;for(let t=0;t<6;t++){k=pick(l);if(k!=a.mvn&&!((a.totem||F.H.people[a.pi].id=='robe')&&['jump','leap','skip','roof','wave'].includes(k)))break}
  a.mvn=k;a.mvt=Math.ceil(this.bt/4)*4+(['jump','pogo','leap','skip'].includes(k)?8:12)+4*Math.floor(rnd()*4);if(!k){const o=F.of('dance').filter(c=>(w>.36?['120_06','55_02','111_05']:['120_06','55_02']).includes(c.name));a.clip=pick(o);a.cf=rnd()*a.clip.n}else a.clip=F.mv[k];a.mlag=(rnd()-.5)*.20;a.bar=Math.floor(rnd()*4)}
 real(a,dt,put,e){const F=this.folk;if(a.pi==null){const n=F.H.people,ok=n.map((p,i)=>i).filter(i=>a.fan?FAN_WHO.includes(n[i].id):a.k=='ride'?!['skirt','robe'].includes(n[i].id):a.k=='spin'?['bare','vest','kilt','suit','afro'].includes(n[i].id):true);this.deal=this.deal||{};const dk=a.fan?'fan':a.k,d=this.deal[dk]=this.deal[dk]?.length?this.deal[dk]:ok.slice().sort(()=>rnd()-.5);a.pi=d.pop();a.tint=[0,0,0].map(()=>.7+rnd()*.65);if(a.fan){const t=.42+rnd()*.2;a.tint=[t*1.05,t,t*.95]}a.lit=!(a.bits&STAFF)&&(a.bits&(WIRE|CROWN|COAT|TOTEM)||chance(.55))?1:0;if(a.k=='spin')a.lit=0;a.cf=rnd()*60;a.rate=.92+rnd()*.16}
  const FP=20,lg=F.leg[a.pi]*a.s;let c,r0,r1,w=0;
  if(a.k=='ride'){const go=a.v>=.35;if(!go)a.crank-=((a.crank%TAU+TAU)%TAU)*Math.min(1,dt*3);const f=((a.crank/TAU%1)+1)%1*32;c=F.ride;r0=c.at+(go?Math.floor(f)%32:32);r1=go?c.at+(Math.floor(f)+1)%32:r0;w=f%1;if(a.go!==go){a.go=go;a.pr=a.lr;a.ct=.4}}
  else if(a.fan){r0=r1=this.fans.pose(a,dt,F,this)-a.pi*F.fr;c=null}
  else if(a.k=='spin'||a.k=='kite'){const sl=a.k=='kite'?5:a.fi;r0=r1=F.own(sl,a.pi,a.hl.map(h=>new V3(h[0]/a.s,h[1]/a.s,h[2]/a.s)),[new V3(-.3,-1,.6),new V3(-.3,-1,-.6)],Math.sin(uT.value*3.3)*.25,uT.value)-a.pi*F.fr;c=null}
  else{const kind=a.v>.18?'walk':a.dance?'dance':'idle';if(kind=='idle'&&(a.sw=(a.sw??4+rnd()*9)-dt)<0){a.sw=6+rnd()*10;a.vr=(a.vr||0)+1;a.kind=null}if(a.kind!=kind){a.kind=kind;const o=F.of(kind);a.clip=o[(Math.floor(a.seed*997)+(kind=='idle'?a.vr||0:0))%o.length];a.pr=a.lr;a.ct=.35;if(kind!='walk')a.cf=rnd()*a.clip.n;if(kind=='dance'&&a.suit==null){this.move(a,e);a.cutn=this.cut}}else if(kind=='dance'&&a.suit==null&&(this.bt-(a.mlag||0)>=a.mvt||a.cutn!=this.cut||a.mvt-this.bt>40)){a.pr=a.lr;a.ct=.3;if(a.cutn==this.cut||a.mvt-this.bt>40)this.move(a,e);a.cutn=this.cut}
   c=a.clip;let sp=1;if(kind=='walk')sp=clamp(a.v/(c.speed*lg),.4,1.55);else if(c.pb);else if(kind=='dance'&&a.suit==null){const b=this.bpm/60;sp=1.05;let bd=.30;for(const k of[.5,1,2]){const q=b*k/c.bounce,o=Math.abs(Math.log(q/1.08));if(o<bd){bd=o;sp=q}}}else if(kind=='dance'){const b=1/(this.iv||.5);sp=a.rate*.8;let bd=.3;for(const k of[.25,.5,1]){const q=b*k/c.bounce,o=Math.abs(q-.8);if(o<bd){bd=o;sp=q}}}
   if(c.pb)a.cf=(((this.bt-a.mlag+a.bar)*c.pb)%c.n+c.n)%c.n;else a.cf=(a.cf+dt*FP*sp)%c.n;const f=Math.floor(a.cf);r0=c.at+f;r1=c.at+(f+1)%c.n;w=a.cf-f}
  if(a.wear){this.suits.wear(a,c,r0-c.at,r1-c.at,w,dt,this,e);return}a.lr=w>.5?r1:r0;if(a.ct>0&&a.pr!=null){a.ct-=dt;const k=clamp(a.ct/.35,0,1);r0=a.lr;r1=a.pr;w=k*k*(3-2*k)}else a.pr=null;
  const at=a.pi*F.fr;a.r0=at+r0;a.r1=at+r1;a.w=w;F.add({pi:a.pi,x:a.x,y:a.k=='ride'?a.by:0,z:a.z,h:a.h,lean:a.k=='ride'?a.lean+(a.wob||0):0,j:a.k=='ride'?a:null,s:a.k=='ride'?1:a.s,seed:a.seed,r0:a.r0,r1:a.r1,w,fade:a.fade,lit:a.lit,g:a.g,m1:a.m1,g2:a.g2,m2:a.m2,tint:a.tint,glow:(a.fan?.03:a.k=='spin'?.8:.12+a.seed*.07)*a.fade},a.R);
  if(a.totem){const h=F.hand(a.pi,a.lr,0),co=Math.cos(a.h),q=Math.sin(a.h),b=(A,B)=>{const P=this.P;P.set(a.i,ST*2,A.x,A.y,A.z,1);P.set(a.i,ST*2+1,B.x,B.y,B.z,a.fade)};J[13].set(a.x+(h[0]*co+h[2]*q)*a.s,h[1]*a.s,a.z+(-h[0]*q+h[2]*co)*a.s);J[16].copy(J[13]);J[16].y=Math.max(.05,J[13].y-1);J[17].copy(J[13]);J[17].y+=1.4;b(J[16],J[17]);a.set(a.bits|STAFF);put('pf',a.i)}}
 // ---- bodies
 pose(a,dt,e){const P=this.P,r=a.i,s=a.s,c=Math.cos(a.h),q=Math.sin(a.h),t=uT.value,rd=a.k=='ride';let ln=0;
  if(rd){a.spin+=a.v*dt/WR;const cad=a.v>.4?a.v/2.15:0;if(!(a.coast>0)){a.crank+=cad*dt/ .36*.9;if(chance(dt*.12))a.coast=.8+rnd()*1.6}else a.coast-=dt;ln=a.lean=lerp(a.lean,clamp(-(a.tr||0)*a.v*.075,-.38,.38),Math.min(1,dt*5));this.bk[a.b].v=a.v;jolt(a,dt);ln=a.lean+a.wob;this.bikeAt(a.b,a.x,a.z,a.h,ln,a.spin,a.crank,a.fade,a.fade);const o=a.b*this.B.w*4;this.B.a[o+1]=a.by;this.B.a[o+11]=a.bp;this.B.a[o+24]=a.st||0}
  const cl=Math.cos(ln),sl=Math.sin(ln),W=(o,x,y,z)=>{const y2=y*cl-z*sl+(rd?a.by:0),z2=y*sl+z*cl;return o.set(a.x+x*c+z2*q,y2,a.z-x*q+z2*c)};
  const bone=(b,A,B,yaw=0,rad=1)=>{P.set(r,b*2,A.x,A.y,A.z,rad);P.set(r,b*2+1,B.x,B.y,B.z,yaw)};const lim=(j,A,Bp,l1,l2,p)=>{bend(j,A,Bp,l1,l2,p[0]*c+p[2]*q,p[1],-p[0]*q+p[2]*c)};
  const hip=J[0],wst=J[1],nck=J[2],top=J[3];let hx=0,hy=.972*s,hz=0,lx=.02,lz=0,tw=0;
  // people turn their heads to a car close by
  const dc=Math.hypot(e.foc.x-a.x,e.foc.z-a.z),look=dc<28&&dc>1&&(a.k!='dance')?clamp(wrap(Math.atan2(-(e.foc.z-a.z),e.foc.x-a.x)-a.h),-1.1,1.1)*(Math.abs(wrap(Math.atan2(-(e.foc.z-a.z),e.foc.x-a.x)-a.h))<2?1:0):Math.sin(t*.3+a.seed*30)*.35;a.hy+=(look-a.hy)*Math.min(1,dt*3);
  const hands=[J[4],J[5]],feet=[J[6],J[7]],sho=[J[8],J[9]],el=J[10],kn=J[11],toe=J[12],hj=J[13];let armP=[[-.3,-1,.5],[-.3,-1,-.5]],fy=[0,0],Ty=[0,0];
  if(rd){hx=-.235;hy=.995;lx=.235+.02*Math.sin(a.crank);const bob=.008*Math.sin(a.crank*2);hy+=bob;lz=.012*Math.sin(a.crank);for(let d=0;d<2;d++){const m=d?-1:1;W(hands[d],.145,1.085,.295*m);const w=-a.crank+(d?Math.PI:0),px=BB[0]+Math.cos(w)*.17,py=BB[1]+Math.sin(w)*.17;W(feet[d],px-.075,py+.105,.105*m);W(J[14+d],px+.115,py+.03+.03*Math.cos(w),.112*m)}
   if(a.v<.35){W(feet[0],-.05,.10,.26);W(J[14],.12,.055,.29)}}
  else{const v=a.v,wk=clamp(v/.5,0,1),dnc=a.dance||a.k=='spin'?1-wk:0,st=lerp(.42,.85,clamp(v/2.6,0,1))*s*.5;a.ph+=v*dt/(st*4)*TAU*.5*2;const p=a.ph,b=this.ph+a.seed*.10,bt=b*Math.PI,k=a.style||0;
   if(dnc){const hit=Math.pow(Math.abs(Math.cos(bt)),1.6);hy-=(.035+.045*(1-hit)+(k==3?.05:0))*s*dnc;hz=Math.sin(bt)*(.05+.03*(k%3))*dnc;tw=Math.sin(bt+k)*.22*dnc;lz=-Math.sin(bt)*.05*dnc;lx=.03+.05*(1-hit)}
   else hy-=.012;hy-=wk*(.022+.018*Math.cos(p*2))*s;lx+=wk*.03+clamp(v-1.6,0,2)*.08;
   for(let d=0;d<2;d++){const m=d?-1:1,w=p+(d?Math.PI:0),sw=Math.sin(w),li=Math.max(0,Math.cos(w));let fx=sw*st*wk,f=.085*s+li*.10*wk*(1+clamp(v-1.4,0,1)),z=(.095+.05*dnc*(1+(k&1)))*m;if(dnc){const lf=Math.max(0,Math.sin(bt)*m);f+=lf*lf*.10*dnc*(k==2?1.6:.8);fx+=(k==4?.10*m*Math.cos(bt):0)*dnc}W(feet[d],fx-.03,f,z);W(J[14+d],fx+.17,f-.045+wk*(sw>.4?.05:0)-li*.05*wk,z+.02*m);
    const sy=1.40*s+hy-.972*s;if(dnc&&a.k!='spin'){const u=t*2.1+a.seed*20,g=[()=>[.16+.05*Math.cos(bt),sy+.42+.10*Math.sin(bt*2+m),.26*m],()=>[.30,sy-.12+.12*Math.sin(bt+d*Math.PI),.18*m],()=>[.20+.12*Math.sin(u+m),sy+.12+.24*Math.sin(u*.7+d*2),(.40+.10*Math.cos(u))*m],()=>[.24,sy-.22+.10*Math.sin(bt*2),.24*m],()=>d?[.05,sy+.50+.05*Math.sin(bt*2),-.16]:[.16,sy-.35,.26]][k]();W(hands[d],g[0]*s,g[1],g[2]*s+hz);armP[d]=[-.2,-.5,m*1.2]}
    else{const as=-sw*wk*.24*s;W(hands[d],.05+as+(still_(a)?.02:0),(.80+Math.abs(as)*.35)*s,(.235+.02*Math.sin(t+a.i))*m);armP[d]=[-1,-.1,.25*m]}}}
  W(hip,hx,hy,hz);W(wst,hx+lx*.32,hy+.17*s,hz+lz*.4);W(nck,hx+lx*1.35,hy+(rd?.55:.58)*s,hz*.6+lz);W(top,hx+lx*1.35+.02+(rd?.03:0),hy+(rd?.835:.865)*s,hz*.5+lz*1.2);
  if(a.k=='spin'&&!a.fan)this.spinner(a,W,hands,armP,s,hy);if(a.totem&&!a.dance){W(hands[0],.24,1.18*s,.24);armP[0]=[-.4,-1,.6]}if(a.k=='kite'){W(hands[0],.22,1.72*s,.10);W(hands[1],.18,1.52*s,-.08);a.hl=[[.22,1.72*s,.10],[.18,1.52*s,-.08]];armP=[[.2,-.5,1],[.2,-.5,-1]]}
  bone(PEL,hip,wst,tw*.4,s);bone(TOR,wst,nck,tw,s);bone(HD,nck,top,a.hy+tw*.5,s*1.13);
  for(let d=0;d<2;d++){const m=d?-1:1,ct=Math.cos(tw),sn=Math.sin(tw);W(sho[d],hx+lx*1.2+sn*.165*m*s,hy+(rd?.485:.50)*s,hz*.6+lz+ct*.165*m*s);lim(el,sho[d],hands[d],.285*s,.275*s,armP[d]);bone(UA+d,sho[d],el,0,s);bone(FA+d,el,hands[d],0,s);
   W(hj,hx,hy-.02,hz+.088*m*s);lim(kn,hj,feet[d],.445*s,.435*s,rd?[1,.35,.12*m]:[1,.1,.10*m]);bone(TH+d,hj,kn,0,s);bone(SH+d,kn,feet[d],0,s);bone(FT+d,feet[d],J[14+d],0,s)}
  if(a.totem){J[16].copy(hands[0]);J[16].y=Math.max(.05,hands[0].y-1.0);J[17].copy(hands[0]);J[17].y+=1.4;bone(ST,J[16],J[17],a.fade)}else bone(ST,hip,hip,a.fade);
  if(a.k=='kite'){this.cu.uO.value.copy(hands[0]);const w=this.cu.uW.value,g=t*.004;w.set(Math.cos(.35+g),Math.sin(.35+g))}}
 spinner(a,W,hands,armP,s,hy){const t=uT.value*(1+a.seed*.12),S=this.TS,T=this.tp.array,C=this.cp.array,w=6.6,L=.62,mv=Math.floor(t/7+a.seed*5)%3,mx=ss((t/7+a.seed*5)%1,.0,.12);
  // where a wick is at time q. Three moves: side circles, a weave in front, and wide open arms
  const hand=(d,q,m)=>m==0?[.16,1.18*s,.34*(d?-1:1)]:m==1?[.34,1.22*s+.06*Math.sin(q*w*.5),(d?-1:1)*.13*Math.cos(q*w*.5)+.05]:[.08,1.45*s,.66*(d?-1:1)];
  const wick=(d,q,m,o)=>{const h=hand(d,q,m),p=q*w+(d?(m==0?Math.PI:m==1?.5:Math.PI*.5):0);const k=m==1?[Math.cos(p)*.25*Math.sin(q*w*.5),Math.sin(p),Math.cos(p)]:m==0?[Math.cos(p),Math.sin(p),.18*(d?-1:1)]:[.25*Math.cos(p),Math.sin(p),Math.cos(p)*(d?-1:1)];return[h[0]+k[0]*L,h[1]+k[1]*L,h[2]+k[2]*L]};
  const A=new V3(),B=new V3(),D=new V3();for(let d=0;d<2;d++){const m0=(mv+2)%3,hh=hand(d,t,mv),h0=hand(d,t,m0);(a.hl||(a.hl=[]))[d]=[lerp(h0[0],hh[0],mx),lerp(h0[1],hh[1],mx),lerp(h0[2],hh[2],mx)];W(hands[d],...a.hl[d]);armP[d]=[-.3,-1,d?-.6:.6];const pt=(q,o)=>{const x=wick(d,q,mv),y=wick(d,q,m0);return W(o,lerp(y[0],x[0],mx),lerp(y[1],x[1],mx),lerp(y[2],x[2],mx))};const base=(a.fi*2+d);pt(t,A);C.set([hands[d].x,hands[d].y,hands[d].z,A.x,A.y,A.z],base*6);
   for(let i=0;i<S;i++){const q=t-i/(S-1)*.36;pt(q,A);pt(q-.012,B);D.subVectors(A,B).normalize();B.copy(A).sub(this.camP);D.cross(B).normalize();const f=i/(S-1),wd=(.058+.016*Math.sin(uT.value*31+d*4+i*.9))*(1-.35*f)*Math.min(1,.25+i*.4),up=f*f*.10;for(let e=0;e<2;e++){const j=((base*S+i)*2+e)*3,g=e?wd:-wd;T[j]=A.x+D.x*g;T[j+1]=A.y+D.y*g+up;T[j+2]=A.z+D.z*g}}}}
}
const still_=a=>a.v<.05;
