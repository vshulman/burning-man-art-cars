// The night drone show: 1,000 small quadcopters flying in formation over the open playa past the Temple, facing the city.
// It runs the way real ones do: a grid on the ground, takeoff in four coloured sheets, shapes and words with dimmed flights between them, then landing.
// Every drone keeps its own place in each shape. The processor moves 1,000 points a frame; the card draws them in one call (two when you stand near the launch grid).
import * as THREE from 'three';
import {PS} from './size.js';
import {FOG,shared} from './sky.js';
export const N=1000,PAD={x:-160*PS,z:-520*PS,w:78,d:32};
const TAU=Math.PI*2,{sin,cos,abs,min,max,floor,hypot,sqrt,PI}=Math,clamp=(x,a,b)=>x<a?a:x>b?b:x,lerp=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{const t=clamp((x-a)/(b-a),0,1);return t*t*(3-2*t)},fr=x=>x-floor(x);
const hash=i=>fr(sin(i*127.1+11.7)*43758.5453),H1=Float32Array.from({length:N},(_,i)=>hash(i)),H2=Float32Array.from({length:N},(_,i)=>hash(i+5000)),H3=Float32Array.from({length:N},(_,i)=>hash(i+9000));
// ---- colour. LEDs are red, green and blue lamps, so colours stay pure
const O=[0,0,0,0,0,0]; // what a shape writes for one drone: x right, y up, z towards the audience, r g b
const rgb=(r,g,b,k=1)=>{O[3]=r*k;O[4]=g*k;O[5]=b*k},hue=(h,k=1,w=.06)=>{const c=o=>{const v=clamp(abs(fr(h+o)*6-3)-1,0,1);return(v*v*(1-w)+w)*k};O[3]=c(0);O[4]=c(2/3);O[5]=c(1/3)},mixc=(a,b,t,k=1)=>rgb(lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t),k);
const AMBER=[1,.42,.05],PINK=[1,.06,.35],WHITE=[1,.86,.7],ICE=[.35,.7,1],RED=[1,.02,.02],BLUE=[.04,.16,1],TEAL=[.02,.9,.6];
// ---- drawing with evenly spaced drones
const len=p=>{let l=0;for(let i=1;i<p.length;i++)l+=hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);return l};
// n points spread over some lines. Each point: x, y, which line, how far along it (0 to 1)
function spread(lines,n){const L=lines.map(len),T=L.reduce((a,b)=>a+b,0);let left=n;const cnt=L.map(l=>{const c=max(2,floor(l/T*n));left-=c;return c});for(let k=0;left!=0;k=(k+1)%L.length){if(left>0){cnt[k]++;left--}else if(cnt[k]>2){cnt[k]--;left++}}
 const out=[];lines.forEach((p,s)=>{const c=cnt[s],closed=hypot(p[0][0]-p.at(-1)[0],p[0][1]-p.at(-1)[1])<1e-3;let j=1,a=0,d=hypot(p[1][0]-p[0][0],p[1][1]-p[0][1]);for(let i=0;i<c;i++){const u=i/(closed?c:c-1),w=u*L[s];while(j<p.length-1&&a+d<w){a+=d;j++;d=hypot(p[j][0]-p[j-1][0],p[j][1]-p[j-1][1])}const f=d?clamp((w-a)/d,0,1):0;out.push([lerp(p[j-1][0],p[j][0],f),lerp(p[j-1][1],p[j][1],f),s,u])}});return out}
const arc=(cx,cy,rx,ry,a,b,n=20)=>Array.from({length:n+1},(_,i)=>{const t=lerp(a,b,i/n)*TAU;return[cx+cos(t)*rx,cy+sin(t)*ry]}),ring=(x,y,r,ry=r)=>arc(x,y,r,ry,0,1,40);
// smooth line through a few points
const curve=(p,closed,k=10)=>{const q=[],n=p.length,g=i=>closed?p[(i+n)%n]:p[clamp(i,0,n-1)];for(let i=0;i<(closed?n:n-1);i++){const[a,b,c,d]=[g(i-1),g(i),g(i+1),g(i+2)];for(let j=0;j<k;j++){const t=j/k,f=m=>.5*(2*b[m]+(c[m]-a[m])*t+(2*a[m]-5*b[m]+4*c[m]-d[m])*t*t+(3*b[m]-a[m]-3*c[m]+d[m])*t*t*t);q.push([f(0),f(1)])}}q.push(closed?q[0].slice():p[n-1]);return q};
// single-line letters, one unit tall: [width, lines]
const FONT={W:[.92,[[[0,1],[.23,0],[.46,.72],[.69,0],[.92,1]]]],E:[.56,[[[.56,1],[0,1],[0,0],[.56,0]],[[.05,.52],[.46,.52]]]],L:[.52,[[[0,1],[0,0],[.52,0]]]],C:[.66,[arc(.36,.5,.36,.5,.13,.87)]],O:[.74,[ring(.37,.5,.37,.5)]],M:[.84,[[[0,0],[0,1],[.42,.3],[.84,1],[.84,0]]]],H:[.64,[[[0,0],[0,1]],[[.64,0],[.64,1]],[[.06,.5],[.58,.5]]]],
 P:[.58,[[[0,0],[0,1],[.32,1],...arc(.32,.74,.26,.26,.25,-.25,12).slice(1),[.05,.48]]]],S:[.60,[curve([[.57,.84],[.42,.98],[.2,.98],[.04,.80],[.12,.60],[.32,.5],[.52,.39],[.58,.20],[.42,.02],[.18,.02],[.02,.17]])]],Y:[.68,[[[0,1],[.34,.5],[.68,1]],[[.34,.43],[.34,0]]]],U:[.66,[[[0,1],[0,.33],...arc(.33,.33,.33,.33,.5,1,12).slice(1),[.66,1]]]],I:[0,[[[0,0],[0,1]]]],N:[.66,[[[0,0],[0,1],[.66,0],[.66,1]]]],T:[.68,[[[0,1],[.68,1]],[[.34,.93],[.34,0]]]],D:[.66,[[[0,0],[0,1],[.26,1],...arc(.26,.5,.40,.5,.25,-.25,16).slice(1),[0,0]]]],
 5:[.58,[[[.54,1],[.08,1],[.04,.56],...arc(.27,.32,.31,.32,.36,-.40,20)]]]};
function words(rows,h,y0,gap=.30,lead=1.36){const L=[],B=[];rows.forEach((t,r)=>{let x=0;const S=[];for(const c of t){if(c==' '){x+=.42;continue}const[w,p]=FONT[c];for(const q of p)S.push(q.map(v=>[v[0]+x,v[1]]));x+=w+gap}x-=gap;const y=y0+(rows.length-1-r)*h*lead;for(const q of S)L.push(q.map(v=>[(v[0]-x/2)*h,v[1]*h+y]));B.push(x*h)});return{L,w:max(...B),b:y0,t:y0+((rows.length-1)*lead+1)*h}}
// the drones the letters don't need run around them as a string of lights, two deep
function sign(rows,h,y0,look,step=1.75){const W=words(rows,h,y0),T=W.L.reduce((a,l)=>a+len(l),0),n=min(N-160,floor(T/step)),P=spread(W.L,n),m=N-n,cy=(W.b+W.t)/2,rx=W.w/2+19,ry=(W.t-W.b)/2+17;
 // rounded frame
 const F=[],e=.42;for(let i=0;i<=240;i++){const a=i/240*TAU,c=cos(a),s=sin(a);F.push([Math.sign(c)*abs(c)**e*rx,cy+Math.sign(s)*abs(s)**e*ry])}const row=m>420?3:2,Q=spread(Array.from({length:row},(_,k)=>F.map(p=>[p[0]*(1+k*.03),cy+(p[1]-cy)*(1+k*.055)])),m);
 return(i,t)=>{if(i<n){const p=P[i];O[0]=p[0];O[1]=p[1];O[2]=0;look(p,t,(p[0]+W.w/2)/W.w,(p[1]-W.b)/(W.t-W.b))}else{const q=Q[i-n],a=fr(q[3]*7-t*.32+q[2]*.06);O[0]=q[0];O[1]=q[1];O[2]=-3-q[2]*2;look(q,t,(q[0]+W.w/2)/W.w,.5,1);const k=.10+1.1*max(0,1-a*2.2);O[3]*=k;O[4]*=k;O[5]*=k}}}
// ---- the shapes. Each is (drone, seconds in the shape) -> O
function orb(){const R=40,g=PI*(3-sqrt(5));return(i,t)=>{const y=1-(i+.5)/N*2,r=sqrt(1-y*y),a=i*g+t*.32;O[0]=cos(a)*r*R;O[1]=94+y*R;O[2]=sin(a)*r*R;const w=sin(y*5-t*1.5+sin(a)*.8);hue(.58+.30*y+.10*sin(t*.35),.55+.75*ss(.1,1,w));const k=ss(-1,.5,O[2]/R)*.8+.2;O[3]*=k;O[4]*=k;O[5]*=k}}
function butterfly(){// one side, wing root at 0,0
 const up=curve([[2,4],[10,24],[30,44],[52,48],[60,36],[52,16],[30,2],[12,-1]],true),lo=curve([[2,-3],[16,-5],[34,-9],[42,-24],[34,-42],[20,-44],[10,-28]],true),sc=(p,k,c)=>p.map(v=>[c[0]+(v[0]-c[0])*k,c[1]+(v[1]-c[1])*k]);
 const L=[up,sc(up,.76,[22,17]),sc(up,.50,[30,24]),ring(46,37,4.2),lo,sc(lo,.70,[22,-19]),sc(lo,.38,[27,-25])],n=463,P=spread(L,n),B=spread([ring(0,0,2.4,21),curve([[1,20],[5,32],[13,40]]),curve([[-1,20],[-5,32],[-13,40]])],N-2*n);
 return(i,t)=>{const bob=3*sin(t*1.35-.8);if(i>=2*n){const b=B[i-2*n];O[0]=b[0];O[1]=94+b[1]+bob;O[2]=0;return rgb(...WHITE,.9)}const s=i<n?1:-1,p=P[i%n],f=.25+.75*(.5+.5*sin(t*1.35));O[0]=s*(1.5+p[0]*cos(f));O[2]=p[0]*sin(f);O[1]=94+p[1]+bob;const s_=p[2];
  if(s_==3||s_==6)rgb(1,.75,.25,1.1);else if(s_==0||s_==4)mixc(BLUE,[.25,.12,1],.5+.5*sin(p[3]*TAU*2+t),1.2);else hue(lerp(.52,.90,ss(0,60,p[0]))+.05*sin(t+p[1]*.08),.95)}}
function bicycle(){// wheels turn, the rider pedals, and the ground runs past
 const R=23,A=[-36,62],B=[38,62],K=[-4,58],S=[-15,98],Hb=[26,102],n=[];const st=(k,c)=>{for(let i=0;i<c;i++)n.push([k,i/(c-1)])},wh=(k,c)=>{for(let i=0;i<c;i++)n.push([k,i/c])};
 wh('ra',108);wh('rb',108);wh('sa',90);wh('sb',90);[['f0',24],['f1',26],['f2',27],['f3',24],['f4',26],['f5',24],['bar',12],['seat',9]].forEach(q=>st(...q));wh('hd',30);[['to',30],['ar',26],['la',34],['lb',34],['cr',12],['tail',40]].forEach(q=>st(...q));while(n.length<N)n.push(['gr',(n.length*.61803)%1]);
 const seg=(a,b,u)=>{O[0]=lerp(a[0],b[0],u);O[1]=lerp(a[1],b[1],u)},hip=[-15,101],sh=[2,133],l=26,HB=[24,106];
 const leg=(a,u)=>{const f=[K[0]+cos(a)*9,K[1]+sin(a)*9],dx=f[0]-hip[0],dy=f[1]-hip[1],d=min(hypot(dx,dy),2*l-.1),m=sqrt(l*l-d*d/4),k=[hip[0]+dx/2-dy/d*m,hip[1]+dy/2+dx/d*m];u<.5?seg(hip,k,u*2):seg(k,f,u*2-1);return f};
 const F={f0:[A,K],f1:[A,[-13,90]],f2:[K,[31,92]],f3:[K,S],f4:[[-13,90],[30,95]],f5:[B,Hb],bar:[[20,107],Hb],seat:[[-21,100],[-9,100]],to:[hip,sh],ar:[sh,HB]};
 return(i,t)=>{const[k,u]=n[i],w=-t*.85;O[2]=0;if(F[k]){seg(...F[k],u);return k=='to'||k=='ar'?rgb(1,.10,.45,1.1):rgb(...WHITE,.8)}
  if(k=='ra'||k=='rb'){const c=k=='ra'?A:B,a=u*TAU+w;O[0]=c[0]+cos(a)*R;O[1]=c[1]+sin(a)*R;return hue(u*2+t*.1,1.15)}
  if(k=='sa'||k=='sb'){const c=k=='sa'?A:B,j=floor(u*6),f=fr(u*6),a=j/6*TAU+w;O[0]=c[0]+cos(a)*R*(.1+.8*f);O[1]=c[1]+sin(a)*R*(.1+.8*f);return hue(f*.5+t*.25,.75)}
  if(k=='hd'){O[0]=9+cos(u*TAU)*8;O[1]=145+sin(u*TAU)*8;return rgb(...AMBER,1.1)}
  if(k=='la'||k=='lb'){leg(w+(k=='lb'?PI:0),u);O[2]=k=='la'?3:-3;return k=='la'?rgb(.1,.75,1,1.1):rgb(.1,.75,1,.5)}
  if(k=='cr'){const a=w;O[0]=K[0]+cos(a)*9*(u*2-1);O[1]=K[1]+sin(a)*9*(u*2-1);return rgb(...WHITE,.8)}
  if(k=='tail'){O[0]=lerp(-8,-46,u);O[1]=lerp(126,120,u)+sin(u*7+t*5)*5*u;return mixc(PINK,AMBER,u,1)}
  const h=H1[i];O[0]=(u*2-1)*88;O[1]=36+(i%2)*1-2.5*(i%3);O[2]=(h-.5)*10;rgb(...AMBER,.75*ss(88,60,abs(O[0]))*(fr((O[0]+t*20)/22)<.55?1:.15))}}
function jelly(){const D=520,T=10,g=PI*(3-sqrt(5));return(i,t)=>{const beat=sin(t*1.7),lift=4*sin(t*1.7-1.1);if(i<D){const u=sqrt((i+.5)/D),a=i*g+t*.12,q=u*1.62,R=38*(1+.13*beat*u*u);O[0]=sin(q)*cos(a)*R;O[2]=sin(q)*sin(a)*R;O[1]=106+cos(q)*30*(1-.10*beat)+lift+(u>.93?2.4*sin(a*10):0);mixc([.55,.08,1],[.05,.65,1],ss(.2,1,u),.45+.9*max(0,sin(u*7-t*2.6)));if(u>.93)rgb(1,.2,.7,1.2)}
  else{const j=i-D,k=j%T,u=floor(j/T)/(floor((N-D)/T)-1),a=k/T*TAU+t*.12,r=(k%2?25:15)*(1-.45*u)*(1+.13*sin(t*1.7-u*2)),s=sin(t*1.7-u*5+k)*7*u;O[0]=cos(a)*r+s;O[2]=sin(a)*r+cos(t*1.3-u*4+k)*6*u;O[1]=104-u*(k%2?52:62)+lift*(1-u);mixc([1,.2,.75],[.08,.5,1],u,.35+.95*max(0,sin(u*9-t*3+k)))}}}
function flock(){// a loose swarm that folds and streams like starlings, brighter where it is dense
 return(i,t)=>{const u=H1[i]*2-1,a=H2[i]*TAU,r=Math.cbrt(H3[i]),q=sqrt(1-u*u);let x=q*cos(a)*r*62,y=u*r*21,z=q*sin(a)*r*30;const T=t*.42;
  const w1=sin(x*.045+T*1.7)+.6*sin(z*.07-T*1.1),w2=sin(x*.031-T*1.3+y*.05),w3=cos(z*.05+T*1.5+x*.02);const e=1+.35*sin(T*1.1+x*.02);y=y*e*.8+w1*15;z=z/e+w2*20;x=x*(1+.18*w3)+w1*7;const tw=(x*.012)*sin(T*.8),c=cos(tw),s=sin(tw);const y2=y*c-z*s*.6;z=z*c+y*s*.6;
  O[0]=x+34*sin(T*.62);O[1]=98+y2+10*sin(T*.9);O[2]=z+18*cos(T*.62);const d=ss(.2,1.8,w1*w3+1);mixc([.06,.16,1],[.75,.30,1],d,.35+.75*d)}}
function heart(){const n=N,L=[];const f=k=>{const p=[];for(let i=0;i<=60;i++){const a=i/60*TAU;p.push([k*16*sin(a)**3,k*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))])}return p};for(const k of[2.9,2.45,2,1.55,1.1,.65])L.push(f(k));const P=spread(L,n);return(i,t)=>{const p=P[i],h=fr(t*.92),b=1+.035*sin(h*TAU),a=.5*sin(t*.5),d=(i%2?1:-1)*(2+p[2]*3.2);const x=p[0]*b;O[0]=x*cos(a)+d*sin(a);O[2]=-x*sin(a)+d*cos(a);O[1]=97+p[1]*b;mixc(RED,PINK,p[2]/5,.5+.85*Math.exp(-abs(h*8-(5-p[2]))*1.1))}}
function snail(){// the first art car on the page is a snail, so the sky gets one too
 const sp=[];for(let i=0;i<=110;i++){const a=i/110*TAU*2.75,r=48*Math.exp(-a*.135);sp.push([-14+cos(-a-.9)*r,95-sin(-a-.9)*-r*.98])}const ribs=[];for(let i=2;i<62;i+=5){const p=sp[i],q=sp[i+40]||sp.at(-1);ribs.push([[lerp(p[0],q[0],.16),lerp(p[1],q[1],.16)],[lerp(p[0],q[0],.82),lerp(p[1],q[1],.82)]])}
 const body=[curve([[-72,49],[-40,53],[0,54],[28,57],[42,72],[47,92],[58,100],[70,95],[72,82],[64,68],[56,52],[44,46],[0,45],[-40,46],[-72,49]]),curve([[55,99],[58,112],[55,124]]),curve([[63,99],[70,110],[72,122]]),ring(55,127,3),ring(73,125,3)],L=[sp,...ribs,...body],P=spread([...L,sp.map(p=>[p[0]*.985-.4,p[1]*.985+1.6])],N),b0=1+ribs.length;
 return(i,t)=>{const p=P[i],s=p[2],w=s>=b0&&s<b0+5;O[0]=p[0]+(w?1.6*sin(t*1.6-p[0]*.06):0);O[1]=p[1]+(w&&s>b0?1.8*sin(t*1.3+s):0)+(w?0:1.2*sin(t*1.6));O[2]=w?0:(s==0?0:i%2?5:-5);if(w)s>=b0+3?rgb(...WHITE,1.3):mixc(TEAL,[.1,.5,1],ss(-70,70,p[0]),.75+.4*sin(p[0]*.12-t*3));else if(s==0||s>b0)mixc(AMBER,[1,.12,.03],p[3],.75+.6*max(0,sin(p[3]*22-t*3)));else rgb(1,.30,.05,.45)}}
function helix(){return(i,t)=>{const m=i%10,u=(i+.5)/N,y=48+u*96;if(m<7){const s=i&1?0:PI,a=u*TAU*2.2+t*.8+s;O[0]=cos(a)*27;O[2]=sin(a)*27;O[1]=y;hue(s?.93:.55,.7+.5*sin(u*30-t*4))}else{const v=floor(u*26)/26+.5/26,a=v*TAU*2.2+t*.8,f=(fr(u*26)*2-1)*.92;O[0]=cos(a)*27*f;O[2]=sin(a)*27*f;O[1]=48+v*96;rgb(...WHITE,.5)}}}
function dancer(){// a figure with raised arms. It fills with fire from the feet up, then falls back to the ground as embers
 const side=curve([[0,79],[2.5,66],[3.5,46],[10,45],[10,58],[13,74],[13.5,84],[8.5,97],[11.5,108],[22,117],[30,131],[36,149],[41,148],[37,128],[27,111.5],[14,121.5],[4.5,125],[3.5,128.5]]),mir=p=>p.map(v=>[-v[0],v[1]]),big=p=>p.map(v=>[v[0]*1.0+(v[0]>0?1.1:-1.1),v[1]+.5]),P=spread([side,mir(side),big(side),big(mir(side)),ring(0,138.5,8.5,10),ring(0,138.5,7,8.4)],N);
 return(i,t)=>{const p=P[i],sw=sin(t*1.25),k=ss(45,150,p[1]),y=p[1];O[0]=p[0]+sw*7*k*k+(p[1]>112?sin(t*2.5+(p[0]>0?0:1.5))*3*ss(112,150,p[1]):0);O[1]=y;O[2]=(i%2?2.2:-2.2);const f=ss(5,13,t)*1.25-.12-(y-45)/105,hot=ss(0,.16,f);
  if(hot<=0)return mixc(WHITE,ICE,.5+.5*sin(y*.06-t*1.4),.6);const n=.5+.5*sin(y*.22-t*7+H1[i]*5)*sin(p[0]*.3+t*3+H2[i]*3);const r=Math.sign(hot)*n;O[1]+=hot*n*3;O[0]+=hot*sin(t*5+H2[i]*9)*.8;mixc([1,.05,.005],[1,.42,.05],n,lerp(.8,.55+1.1*n,hot))}}
// the launch grid: four blocks of 25 by 10
const cell=i=>{const c=floor(i/250),j=i%250;return[(j%25-12)*2.9+(c%2?37.8:-37.8),((j/25|0)-4.5)*2.9+(c<2?-15.5:15.5),c]};
const LED=[[.05,.18,1],[1,.03,.03],[.05,1,.12],[1,.55,.03]];
function ground(look){return(i,t)=>{const[x,z]=cell(i);O[0]=x;O[1]=.17;O[2]=z;look(i,t)}}
// four upright sheets, one after another, like cards fanned open
function sheets(){return(i,t)=>{const c=floor(i/250),j=i%250;O[0]=(j%25-12)*3.6+(c-1.5)*20;O[1]=62+(j/25|0)*3.6+(c-1.5)*13;O[2]=(1.5-c)*15;rgb(...LED[c],.9+.4*sin(j%25*.35-t*3+c))}}
// ---- the running order: name, seconds held, shape. The words are public copy
export const ACTS=[
 ['power up',4.5,ground((i,t)=>{const[x,z,c]=cell(i),k=ss(0,.3,t*1.1-(x+z+90)/70);mixc(WHITE,LED[c],ss(2.2,3.4,t),k*.8)})],
 ['sheets',5,sheets()],
 ['orb',11,orb()],
 ['WELCOME HOME',12,sign(['WELCOME','HOME'],27,66,(p,t,x,y)=>mixc(AMBER,PINK,.5+.5*sin(x*3-t*.7),1.15))],
 ['butterfly',12,butterfly()],
 ['bicycle',14,bicycle()],
 ['5 MPH',9,sign(['5 MPH'],40,74,(p,t,x,y,edge)=>edge?rgb(1,.03,.02,1.3):rgb(1,.80,.55,1.05),1.4)],
 ['snail',12,snail()],
 ['jellyfish',14,jelly()],
 ['swarm',22,flock()],
 ['heart',11,heart()],
 ['helix',10,helix()],
 ['dancer',16,dancer()],
 ['SEE YOU IN THE DUST',13,sign(['SEE YOU','IN THE DUST'],25,68,(p,t,x)=>hue(x*.55+.98-t*.05,1.1))],
 ['land',5,ground((i,t)=>mixc(WHITE,LED[cell(i)[2]],.5,.7*(1-ss(1,4,t+H1[i]))))]];
export const REST=35;
// ---- who flies where. Both shapes are cut in half the same way, over and over, so neighbours stay neighbours and paths rarely cross
const key=(P,i,a)=>P[i*3+a];
function match(A,B){const to=new Int32Array(N),a=Array.from({length:N},(_,i)=>i),b=a.slice();(function go(a,b){if(a.length==1){to[a[0]]=b[0];return}const e=[0,1,2].map(k=>{let s=0;for(const[P,l]of[[A,a],[B,b]]){let lo=1e9,hi=-1e9;for(const i of l){const v=key(P,i,k);if(v<lo)lo=v;if(v>hi)hi=v}s+=hi-lo}return s*(k==2?.7:1)}),k=e.indexOf(max(...e)),m=a.length>>1;a.sort((p,q)=>key(A,p,k)-key(A,q,k));b.sort((p,q)=>key(B,p,k)-key(B,q,k));go(a.slice(0,m),b.slice(0,m));go(a.slice(m),b.slice(m))})(a,b);return to}
const PXY=`uniform float uPx;uniform vec3 uO;`;
export class DroneShow{
 constructor(o={}){this.group=new THREE.Group();this.group.name='drones';this.group.position.set(PAD.x,0,PAD.z);
  this.pos=new Float32Array(N*3);this.col=new Float32Array(N*3);this.from=Int32Array.from({length:N},(_,i)=>i);this.to=this.from.slice();this.A=new Float32Array(N*3);this.B=new Float32Array(N*3);
  this.u={uPx:{value:.001},uK:{value:0},uH:{value:1},tSky:shared.tSky,uFog:shared.uFog,uGlow:shared.uGlow};
  const at=(C,n)=>{const a=new C(this[n],3);a.setUsage(THREE.DynamicDrawUsage);return a},g=new THREE.BufferGeometry();g.setAttribute('position',this.ap=at(THREE.BufferAttribute,'pos'));g.setAttribute('aC',this.ac=at(THREE.BufferAttribute,'col'));
  // a lamp is a small bright core with a soft glow. It never gets thinner than the core can show, and a smaller picture (reflections) gets smaller dots
  this.pts=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,toneMapped:false,uniforms:this.u,vertexShader:`attribute vec3 aC;varying vec3 vC;uniform float uPx,uK,uH;${FOG}
   void main(){vec4 w=modelMatrix*vec4(position,1.);vec4 p=viewMatrix*w;gl_Position=projectionMatrix*p;float D=max(length(p.xyz),.5),px=1./(D*uPx);float small=abs(projectionMatrix[1][1])<1.02?.3:1.;float nr=smoothstep(15.,260.,D);float s=max(mix(.42,1.5,nr)*px,mix(1.6,4.6,nr)*uH*small);gl_PointSize=min(s,90.);float far=clamp(1.5*px/(4.6*uH),.40,1.);
    vC=aC*uK*far*mix(.16,1.,smoothstep(8.,200.,D))*(1.-fogAmt(w.xyz-cameraPosition));if(dot(aC,aC)<1e-6)gl_Position=vec4(0.,0.,9.,1.);}`,
   fragmentShader:'varying vec3 vC;void main(){float r=length(gl_PointCoord-.5)*2.;if(r>1.)discard;float c=exp(-r*r*9.),h=(1.-r)*(1.-r);gl_FragColor=vec4(vC*(c*3.9+h*.30)+vec3(max(vC.r,max(vC.g,vC.b)))*c*c*.35,1.);}'}));this.pts.frustumCulled=false;this.group.add(this.pts);
  // the machines themselves, seen only from near the grid
  const P=[],K=[],I=[],box=(x,y,z,a,b,c,r,k)=>{const o=P.length/3,cs=cos(r),sn=sin(r);for(let i=0;i<8;i++){const X=(i&1?a:-a),Y=(i&2?b:-b),Z=(i&4?c:-c);P.push(x+X*cs+Z*sn,y+Y,z-X*sn+Z*cs);K.push(k)}for(const q of[0,1,3,0,3,2,4,7,5,4,6,7,0,4,5,0,5,1,2,3,7,2,7,6,0,2,6,0,6,4,1,5,7,1,7,3])I.push(o+q)};
  box(0,0,0,.075,.035,.055,0,0);box(0,-.055,0,.028,.022,.028,0,1);for(const r of[PI/4,-PI/4])box(0,.01,0,.24,.010,.012,r,0);for(const[x,z]of[[1,1],[1,-1],[-1,1],[-1,-1]]){box(x*.17,.035,z*.17,.012,.03,.012,0,0);box(x*.17,.064,z*.17,.115,.002,.012,x*z*.7,2);box(x*.13,-.08,z*.13,.008,.08,.008,0,0)}
  const b=new THREE.InstancedBufferGeometry();b.setAttribute('position',new THREE.Float32BufferAttribute(P,3));b.setAttribute('k',new THREE.Float32BufferAttribute(K,1));b.setIndex(I);b.setAttribute('aP',this.bp=at(THREE.InstancedBufferAttribute,'pos'));b.setAttribute('aC',this.bc=at(THREE.InstancedBufferAttribute,'col'));b.instanceCount=N;
  this.body=new THREE.Mesh(b,new THREE.ShaderMaterial({side:THREE.DoubleSide,toneMapped:false,uniforms:{...this.u,uTime:shared.uTime},vertexShader:'attribute vec3 aP,aC;attribute float k;varying vec3 vP;varying vec3 vC;varying float vK;uniform float uTime;void main(){vec3 q=position;if(k>1.5&&aP.y>.3){vec2 c=sign(q.xz)*.17,d=q.xz-c;float a=uTime*47.+aP.x;q.xz=c+mat2(cos(a),-sin(a),sin(a),cos(a))*d;}vC=aC;vK=k;vec4 w=modelMatrix*vec4(q+aP,1.);vP=(viewMatrix*w).xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
   fragmentShader:'varying vec3 vP,vC;varying float vK;uniform float uK;void main(){vec3 n=normalize(cross(dFdx(vP),dFdy(vP)));vec3 c=vec3(.0035,.0038,.0045)*(.5+.8*abs(n.y))+vC*uK*(vK>.5&&vK<1.5?2.5:.022);gl_FragColor=vec4(c,1.);}'}));this.body.frustumCulled=false;this.body.visible=false;this.group.add(this.body);
  this.place={k:'show',x:PAD.x,z:PAD.z,n:'Drone show'};this.yaw=[0,0];this.reset()}
 reset(){this.i=0;this.t=0;this.fly=0;this.rest=0;this.T=0;this.group.visible=false;this.from.forEach((_,i,a)=>a[i]=i);this.to.set(this.from)}
 // where drone j stands in act a, turned to face the audience it was aimed at
 one(a,j,t,yaw){ACTS[a][2](j,t);if(a&&a<ACTS.length-1)O[1]-=14;if(yaw){const c=cos(yaw),s=sin(yaw),x=O[0],z=O[2];O[0]=x*c+z*s;O[2]=z*c-x*s}}
 snap(a,m,t,yaw,out){for(let i=0;i<N;i++){this.one(a,m[i],t,yaw);out[i*3]=O[0];out[i*3+1]=O[1];out[i*3+2]=O[2]}}
 aim(a,cam){return a<1||a==ACTS.length-1?0:Math.atan2(cam.x-PAD.x,cam.z-PAD.z)}
 // plan the flight to the next shape: who goes where, and for how long at about 10 metres a second, faster midway
 next(cam){const a=this.i,b=a+1;this.yaw[1]=this.aim(b,cam);this.snap(a,this.from,this.t,this.yaw[0],this.A);const id=Int32Array.from({length:N},(_,i)=>i);if(b==1)this.to=id;else{this.snap(b,id,0,this.yaw[1],this.B);this.to=match(this.A,this.B)}this.snap(b,this.to,0,this.yaw[1],this.B);let m=0;for(let i=0;i<N;i++)m=max(m,hypot(this.A[i*3]-this.B[i*3],this.A[i*3+1]-this.B[i*3+1],this.A[i*3+2]-this.B[i*3+2]));this.dur=clamp(m/7.5,7.5,15)+(b==1?5:0);this.fly=1e-6}
 // for tests and stills: jump to a shape, s seconds in
 seek(a,s=0,cam={x:PAD.x,z:PAD.z+500}){if(typeof a=='string')a=ACTS.findIndex(q=>q[0]==a);this.i=a;this.t=s;this.fly=0;this.rest=0;this.from.forEach((_,i,q)=>q[i]=i);this.yaw[0]=this.aim(a,cam)}
 // cam: camera position, px: size of a pixel at one metre, night 0 to 1, wind 0 to 1, near: [[x,z],...] cars that may drive through the grid, h: picture height in pixels
 update(dt,{cam,px,night,wind=0,near=[],h=800,places}){const on=night>.35;if(!on){if(this.group.visible||this.T)this.reset();this.mark(places,0);return}
  this.T+=dt;this.group.visible=true;const last=ACTS.length-1;
  if(this.rest>0){this.rest-=dt;if(this.rest<=0){this.i=0;this.t=0;this.from.forEach((_,i,q)=>q[i]=i)}}
  else if(this.fly){this.fly+=dt/this.dur;if(this.fly>=1){this.fly=0;this.i++;this.t=0;this.from=this.to;this.yaw[0]=this.yaw[1]}}
  else{this.t+=dt;if(this.t>=ACTS[this.i][1]){if(this.i==last)this.rest=REST;else this.next(cam)}}
  const P=this.pos,C=this.col,f=this.fly,a=this.i,W=.12+wind*.22,T=this.T,out=this.rest>0,burn=ACTS[a][0]=='dancer';
  for(let i=0;i<N;i++){const k=i*3;let x,y,z,r,g,b;this.one(a,this.from[i],this.t,this.yaw[0]);[x,y,z,r,g,b]=O;
   if(f){// late starters, and one drone in a hundred that takes its time
    const c=a==0?floor(this.from[i]/250):0,late=a==0?c*.13+.10*H1[i]:.16*H1[i]+(H2[i]>.99?.10:0),span=a==0?.50:.74,u=clamp((f-late)/span,0,1),e=u*u*u*(u*(u*6-15)+10);this.one(a+1,this.to[i],0,this.yaw[1]);
    let q=e;if(burn){const v=ss(0,1,u);y=lerp(y,O[1],v)-sin(v*PI)*(14+22*H3[i]);x=lerp(x,O[0],v)+sin(v*PI)*(H1[i]-.5)*46;z=lerp(z,O[2],v)+sin(v*PI)*(H2[i]-.5)*30}
    else{const lift=a+1==last?0:sin(e*PI)*4*(H2[i]-.5);x=lerp(x,O[0],e);z=lerp(z,O[2],e)+sin(e*PI)*(H3[i]-.5)*9;y=a==0?lerp(y,O[1],ss(0,.85,u)):a+1==last?lerp(y,O[1],ss(.12,1,u)):lerp(y,O[1],e)+lift}
    // lights go down in flight and come up as the shape closes
    const d=a==0||a+1==last?1:1-.80*ss(0,.16,u)*(1-ss(.80,1,u));const m=ss(.35,.9,u);r=lerp(r,O[3],m)*d;g=lerp(g,O[4],m)*d;b=lerp(b,O[5],m)*d;if(burn&&u>0&&u<1){const v=(1-u)*(.5+.5*sin(T*9+H1[i]*40));r+=v*.9;g+=v*.22}}
   // a little sway in the air
   const s=W*ss(1,12,y);x+=s*sin(T*.9+H1[i]*40);y+=s*.6*sin(T*1.3+H2[i]*40);z+=s*sin(T*.7+H3[i]*40);
   if(y<3)for(const n of near){const dx=x+PAD.x-n[0],dz=z+PAD.z-n[1],d=dx*dx+dz*dz;if(d<64){y=max(y,5.5*(1-ss(16,64,d)))}}
   P[k]=x;P[k+1]=max(.17,y);P[k+2]=z;if(out)r=g=b=0;C[k]=max(0,r);C[k+1]=max(0,g);C[k+2]=max(0,b)}
  this.ap.needsUpdate=this.ac.needsUpdate=true;this.u.uPx.value=px;this.u.uK.value=ss(.35,.9,night);this.u.uH.value=clamp(h/900,.8,2);
  const D=hypot(cam.x-PAD.x,cam.z-PAD.z);this.body.visible=D<170;if(this.body.visible)this.bp.needsUpdate=this.bc.needsUpdate=true;this.pts.visible=!out;this.mark(places,1)}
 mark(places,on){if(!places)return;const i=places.indexOf(this.place);if(on&&i<0)places.push(this.place);else if(!on&&i>=0)places.splice(i,1)}
}
