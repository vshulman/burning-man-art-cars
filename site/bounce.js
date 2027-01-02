// What uneven ground does to a moving bike. Every wheel asks for the ground below it: the same dusty and trodden places the ground is drawn with.
// All of it is a few sums per bike on the processor; the card only bends the rider a little.
import {shared} from './sky.js';
import {RIDE,jolt as before} from './rides.js';
import {artNear} from './world.js';
const {cos,sin,floor,min,max,abs,ceil,exp,hypot,imul}=Math,cl=(x,a,b)=>x<a?a:x>b?b:x,ss=(x,a,b)=>{const t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t)};
RIDE.way=1; // 0: as before. 1: single potholes, calm in between. 2: choppy ground, a steady patter. 3: both
export const FEEL={bump:1,body:1,bar:1,holes:1,chop:1};
const REAR=-.52,FRONT=.52,SEAT=-.22;
// the hash and noise of the ground's shader, number for number
const H=(i,j)=>{let h=imul(i+40000,374761393)+imul(j+40000,668265263)|0;h=imul(h^(h>>>13),1274126177);h^=h>>>16;return(h&0xffffff)/16777215},N=(x,y)=>{const i=floor(x),j=floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);const a=H(i,j),b=H(i+1,j),c=H(i,j+1),d=H(i+1,j+1);return a+(b-a)*f+(c-a+(a-b-c+d)*f)*g};
// ---- the two maps of the ground (how trodden, how dusty), 3072 m wide, fetched from the card once, without waiting for it
const GW=3072,MN=1024;let map=null;
export async function readGround(R,gt){try{const get=async t=>{const b=new Uint8Array(MN*MN*4);await R.readRenderTargetPixelsAsync(t,0,0,MN,MN,b);return b},B=await get(gt[0]),m=new Uint8Array(MN*MN*2);for(let i=0;i<MN*MN;i++)m[i*2]=B[i*4+3];const A=await get(gt[1]);for(let i=0;i<MN*MN;i++)m[i*2+1]=A[i*4+3];map=m}catch(e){console.warn('bikes: plain ground',e)}}
const O=[0,0];
// how trodden [0] and how dusty [1] a spot is, 0 to 1, as the ground draws it
export function groundAt(x,z){if(!map){O[0]=.3;O[1]=.3;return O}const u=cl((x/GW+.5)*MN-.5,0,MN-2),v=cl((z/GW+.5)*MN-.5,0,MN-2),i=floor(u),j=floor(v),f=u-i,g=v-j,o=(j*MN+i)*2,q=k=>((map[o+k]*(1-f)+map[o+2+k]*f)*(1-g)+(map[o+MN*2+k]*(1-f)+map[o+MN*2+2+k]*f)*g)/255,mB=q(0),mA=q(1);
 let px=x*.09+mA*.5,pz=z*.09+mA*.5,e=0,a=.46;for(let n=0;n<3;n++){e+=a*(N(px,pz)-.5);a*=.68;const X=(.8*px-.6*pz)*2.07+17.3;pz=(.6*px+.8*pz)*2.07+17.3;px=X}
 O[0]=ss(mB+e*.48,.33,.67);O[1]=ss(mA-.13+e*.96,.22,.78);return O}
// ---- what the wheels meet. Potholes lie at fixed spots, the same for every bike, only where the ground is trodden or dusty
const CELL=1.35,R=.34,KIND=[null,{hole:1,chop:.15,up:.8},{hole:0,chop:1,up:.8},{hole:1.25,chop:.7,up:1.05}];
// how low a hole lets a round wheel sink, in metres: it rolls in over the near edge, and the far edge stops it short. That corner is the knock
function hole(x,z,r){const i=floor(x/CELL),j=floor(z/CELL),q=H(i*3+11,j*3+5);if(q>.25+.75*r||H(i*7+2,j*5+9)>thin(i*CELL,j*CELL))return 0;const l=.16+.11*H(i+71,j+9),cx=(i+.25+.5*H(i+5,j+33))*CELL,cz=(j+.25+.5*H(i+47,j+2))*CELL,s=hypot(x-cx,z-cz);
 if(s>l+.16)return 0;if(s>=l)return .007*sin((s-l)/.16*3.14);const e=l-s;return-min(e*e/(2*R),.030+.022*H(i+3,j+60))}
// the share of holes a place keeps: all of them by the art, THIN far out. Worked out once for every 12 m
export const THIN={far:.22};const TH=new Map();
export function thin(x,z){const i=floor(x/12),j=floor(z/12),k=i*4099+j;let v=TH.get(k);if(v===undefined){if(TH.size>6e3)TH.clear();v=artNear((i+.5)*12,(j+.5)*12)*(.75+.5*N(i*.31+3,j*.31+8));v=min(1,v*1.15);TH.set(k,v)}return THIN.far+(1-THIN.far)*v}
// the hole a wheel will meet at x, z, for whoever draws it: [middle x, middle z, half its length], or null
export function holeAt(x,z){if(!KIND[RIDE.way]||!KIND[RIDE.way].hole)return null;const g=groundAt(x,z),r=max(g[0],g[1]*.6),i=floor(x/CELL),j=floor(z/CELL),p=ss(r,.22,.7);if(!p||H(i*3+11,j*3+5)>.25+.75*p||H(i*7+2,j*5+9)>thin(i*CELL,j*CELL))return null;const l=.16+.11*H(i+71,j+9),X=(i+.25+.5*H(i+5,j+33))*CELL,Z=(j+.25+.5*H(i+47,j+2))*CELL;return hypot(x-X,z-Z)<l*.8?[X,Z,l,i*7919+j]:null}
before.holeAt=holeAt;
function high(x,z,r,K){const p=ss(r,.22,.7);return .003*(N(x*2.1,z*2.1)-.5)+(p?p*(K.chop*FEEL.chop*(.030*(N(x*3.1,z*3.1+5)-.5)+.010*(N(x*1.3+7,z*1.3)-.5))+(K.hole?hole(x,z,p)*K.hole*FEEL.holes:0)):0)}
// a wheel with its share of bike and rider on a tyre: it falls into a hole no faster than weight pulls it, is thrown up by the far edge, and may hop
const G=19,W2=2300,C=21,SAG=G/W2;
// a: a rider of night.js. by, bp: how high the bike rides and how far its nose is up. wob: added to its lean. st: how far the bar is turned. sag, nod, sway: the rider's upper body against the bike. hit: a wheel has just struck something: 1 front, 2 rear, and hk how hard
export function jolt(a,dt){const way=RIDE.way;if(!way){before(a,dt);a.st=a.sag=a.nod=a.sway=a.hit=0;return}
 const k=RIDE.jolt*ss(a.v,.4,2.4)*FEEL.bump;if(!k){a.by=a.bp=a.wob=a.st=a.sag=a.nod=a.sway=a.hit=0;a.jp=null;return}
 const t=shared.uTime.value,w=sin(t*2.3+a.seed*50)*.011+sin(t*5.1+a.seed*90)*.006;a.wob=w*k;a.hit=0;if(dt<=0)return;
 const c=cos(a.h),s=-sin(a.h),K=KIND[way];
 // what kind of ground it is changes slowly, so it is asked for every half metre
 if(a.jx==null||abs(a.x-a.jx)+abs(a.z-a.jz)>.5){const g=groundAt(a.x,a.z);a.jx=a.x;a.jz=a.z;a.jw=max(g[0],g[1]*.6)}a.je=(a.je??a.jw)+(a.jw-(a.je??a.jw))*min(1,dt*6);
 // [height, speed, ground before, time since the last knock] of the rear and the front wheel, then rider, nod, bar
 const p=a.jp||(a.jp=new Float64Array(14)),T=min(dt,.1),n=ceil(T/.0045),q=T/n;
 for(let i=1;i<=n;i++){const back=a.v*(n-i)*q;
  for(let o=0;o<8;o+=4){const d=(o?FRONT:REAR)-back,g=high(a.x+c*d,a.z+s*d,a.je,K)*k,vg=cl((g-p[o+2])/q,-1.5,1.5);p[o+2]=g;
   const gap=g-p[o]+SAG;let f=gap>0?W2*gap+C*(vg-p[o+1]):0;f=cl(f,0,110);p[o+1]=min(K.up,p[o+1]+(f-G)*q);p[o]+=p[o+1]*q;if(p[o]<-.055){p[o]=-.055;p[o+1]=max(0,p[o+1])}p[o+3]+=q;
   if(f>36&&p[o+3]>.22){p[o+3]=0;a.hit|=o?2:1;a.hk=cl((f-26)/40,.2,1);if(o)p[13]+=(H(floor(a.x*1.7),floor(a.z*1.7)+a.b*7)>.5?1:-1)*7*a.hk}}
  const ys=(p[0]+p[4])/2+(p[4]-p[0])/1.04*SEAT,yb=(p[0]+p[4])/2+(p[4]-p[0])*.34;
  // arms and legs are springs: the body comes after the bike, the head nods after the body, the bar shakes itself straight
  p[9]+=(330*(ys-p[8])-11*p[9])*q;p[8]+=p[9]*q;p[11]+=(260*(1.5*(p[8]-yb)-p[10])-13*p[11])*q;p[10]+=p[11]*q;p[13]+=(-900*p[12]-17*p[13])*q;p[12]+=p[13]*q}
 a.by=(p[0]+p[4])/2;a.bp=(p[4]-p[0])/1.04;const ys=a.by+a.bp*SEAT;
 a.sag=cl(p[8]-ys,-.05,.05)*FEEL.body;a.nod=cl(p[10]*1.3+a.bp*.3,-.10,.10)*FEEL.body;a.sway=w*.7*k*FEEL.body;a.st=(cl(p[12],-.09,.09)+sin(t*1.7+a.seed*70)*.010*k-a.wob*.5)*FEEL.bar}
export{high,KIND,N as noiseAt};
