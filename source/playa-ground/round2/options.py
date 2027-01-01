# python3 options.py <site> <1..4>, once, on a copy of live version 33 (after patch-size). Only world.js.
# 1 Torn pale crust, 2 Churned dust, 3 Trails and trodden ground, 4 Hardpan and drifts. Needs torn.webp or cracks.webp from churn.py beside it: becomes tex/ground.webp.
# The patches come from two maps of the whole playa, drawn on the card once at the start with noise that never repeats. They sit in the spare fourth channels of the two ground textures.
import sys,re
f=sys.argv[1]+'/world.js';K=int(sys.argv[2]);s=open(f,encoding='utf8').read()
def cut(a,b,new,inc=False):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j+(len(b) if inc else 0):]
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
# --- the maps
cut("function dustMap(){","export function ground(texC",r"""const GW=3072; // metres the maps cover
function crowd(){const h=(i,j)=>{const q=Math.sin(i*127.1+j*311.7)*43758.5453;return q-Math.floor(q)},T=at(12,CITY_R);return[[0,0,16,1],[T.x,T.z,18,1],...PIECES.map((p,i)=>[p.x,p.z,p.rad,DUSTY.loved.includes(p.id)?.62+.38*h(i,3):.12+.38*h(i,5)])].map(([x,z,r,k],i)=>{const a=h(i,11)*6.283,o=(3+9*h(i,17))*k;return new THREE.Vector4(x+Math.cos(a)*o,z+Math.sin(a)*o,r,k)})}
// ways people and cars take: from the city to the Man, on to the Temple, loops and shortcuts between the pieces
function trails(on){const N=1024,c=document.createElement('canvas');c.width=c.height=on?N:2;const g=c.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,N,N);if(on){let sd=91;const r=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},X=v=>(v/GW+.5)*N,T=at(12,CITY_R),P=crowd().filter((p,i)=>i>1);g.lineCap='round';g.globalCompositeOperation='lighten';
 const way=(a,b,k,w,bow)=>{const dx=b.x-a.x,dz=b.y-a.y,l=Math.hypot(dx,dz)||1,n=Math.max(2,Math.round(l/14)),ph=r()*6.283,o=(r()-.5)*bow*l,o2=(r()-.5)*bow*l*.6;let px=a.x,py=a.y;for(let i=1;i<=n;i++){const t=i/n,q=Math.sin(t*3.1416)*o+Math.sin(t*6.283)*o2+Math.sin(t*l/63+ph)*2.6,x=a.x+dx*t-dz/l*q,y=a.y+dz*t+dx/l*q,v=Math.round(255*k*(.46+.54*Math.pow(.5+.5*Math.sin(t*l/95+ph)*Math.sin(t*l/41+ph*3),.8)));g.strokeStyle='rgb('+v+','+v+','+v+')';g.lineWidth=w*(.9+.45*Math.sin(t*l/70+ph*2));g.beginPath();g.moveTo(X(px),X(py));g.lineTo(X(x),X(y));g.stroke();px=x;py=y}};
 const ring=(x,y,R,k,a0,a1)=>{const n=Math.ceil(R*(a1-a0)/14);let u,v;for(let i=0;i<=n;i++){const a=a0+(a1-a0)*i/n,q=R*(1+.03*Math.sin(a*3+R)+.02*Math.sin(a*7)),X1=X(x+Math.cos(a)*q),Y1=X(y+Math.sin(a)*q);if(i){const c=Math.round(255*k*(.5+.5*r()));g.strokeStyle='rgb('+c+','+c+','+c+')';g.lineWidth=1.1;g.beginPath();g.moveTo(u,v);g.lineTo(X1,Y1);g.stroke()}u=X1;v=Y1}};
 const V=(x,y)=>({x,y}),man=V(0,0),tem=V(T.x,T.z);for(const[a,b]of[[-31,-16],[-9,4],[2,-5],[26,13]])way(V(a,CITY_R),V(b,20),.85,.85,.10);for(const[a,b]of[[-15,8],[3,-12],[19,15]])way(V(a,-20),V(tem.x+b,tem.y+24),.85,.85,.10);
 ring(0,0,62,.95,0,6.28);ring(0,0,74,.6,.4,5.1);ring(tem.x,tem.y,58,.8,.6,6.5);
 for(let h=2;h<=10;h+=.5){const a=h/12*6.2832,e=V(Math.sin(a)*CITY_R,-Math.cos(a)*CITY_R);way(e,V(Math.sin(a)*50,-Math.cos(a)*50),h%1?.5:.72,1,.10);if(r()<.8){const q=P[Math.floor(r()*P.length)];way(e,q,.6,1,.22)}}
 for(const p of P){const q=P.slice().sort((a,b)=>Math.hypot(a.x-p.x,a.y-p.y)-Math.hypot(b.x-p.x,b.y-p.y));way(p,q[1],.5+.35*p.w,1,.2);if(q[2])way(p,q[2],.45+.3*p.w,1,.3);way(p,r()<.5?man:tem,.42+.35*p.w,1,.16);if(p.w>.5)ring(p.x,p.y,p.z+9+8*r(),.55+.3*r(),r()*6,r()*6+7)}
 for(let i=0;i<34;i++){const a=r()*6.283,R=250+r()*950,b=a+.5+r()*1.6,Q=250+r()*950;way(V(Math.cos(a)*R,Math.sin(a)*R),V(Math.cos(b)*Q,Math.sin(b)*Q),.42+.3*r(),.9,.7)}}
 const t=new THREE.CanvasTexture(c);t.flipY=false;t.generateMipmaps=false;t.minFilter=THREE.LinearFilter;t.colorSpace=THREE.NoColorSpace;return t}
const MAPS=`
uniform vec4 L[64];uniform int nL;uniform sampler2D tr;
float H(vec2 p){uvec2 q=uvec2(ivec2(floor(p))+40000);uint h=q.x*374761393u+q.y*668265263u;h=(h^(h>>13))*1274126177u;h^=h>>16;return float(h&0xffffffu)/16777215.;}
float V(vec2 p){vec2 i=floor(p),f=p-i;f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(H(i),H(i+vec2(1,0)),f.x),mix(H(i+vec2(0,1)),H(i+vec2(1,1)),f.x),f.y);}
const mat2 RT=mat2(.80,.60,-.60,.80);
float F(vec2 p,int n){float a=.5,s=0.,t=0.;for(int i=0;i<n;i++){s+=a*V(p);t+=a;a*=.61;p=RT*p*2.07+17.3;}return s/t;}
// how busy a place is: near the art, uneven and off to one side
float busy(vec2 p,float reach){vec2 w=p+(vec2(F(p/46.,3),F(p/46.+31.,3))-.5)*46.;float m=1.;for(int i=0;i<nL;i++){float q=max(0.,length(w-L[i].xy)-L[i].z);m*=1.-L[i].w*exp(-q/(reach*(.5+.5*L[i].w)));}return 1.-m;}
// single scuffed spots lying about, each with its own size, shape and turn
float spots(vec2 p,float cell,float keep,vec2 sz){vec2 g=floor(p/cell);float o=0.;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 c=g+vec2(i,j);float h=H(c+.5);if(h>keep)continue;vec2 q=p-(c+vec2(H(c+91.5),H(c+37.5)))*cell;float a=.35+(H(c+53.5)-.5)*1.5,s=mix(sz.x,sz.y,pow(H(c+71.5),2.));q=mat2(cos(a),-sin(a),sin(a),cos(a))*q;q.y*=1.4+2.2*H(c+13.5);q+=(vec2(F(p/(s*.9)+c,3),F(p/(s*.9)+c+9.,3))-.5)*s*1.5;o=max(o,(1.-smoothstep(.2,1.,length(q)/s))*(.55+.45*H(c+7.5)));}return o;}
vec2 maps(vec2 p){vec2 w=p+(vec2(F(p/170.,4),F(p/170.+53.,4))-.5)*190.;float far=1.-smoothstep(1330.,1500.,length(p));float A=.5,B=0.;
#if GROUND==1
 vec2 q=vec2(dot(p,vec2(.94,.34))*.55,dot(p,vec2(-.34,.94)));A=.44+busy(p,34.)*.34+(F(q/24.+F(w/90.,3)*3.,7)-.5)*.9+(F(w/210.,5)-.5)*1.1;B=.10+.42*busy(p,22.)+.30*(F(p/17.,4)-.5);B=max(B,texture2D(tr,gl_FragCoord.xy/1024.).r*.50);
#elif GROUND==2
 float b=busy(p,80.);A=.42+b*.26+(F(w/130.,8)-.5)*3.2;B=.06+b*.50+(F(w/56.,8)-.5)*2.5;B=max(B,texture2D(tr,gl_FragCoord.xy/1024.).r*.52);
#elif GROUND==3
 float b=busy(p,52.);A=.36+b*.3+(F(w/130.,8)-.5)*1.6;B=b*.50+(F(w/80.,8)-.5)*(1.5+.6*b)+.17;B=max(B,.74*spots(p,76.,.42,vec2(3.,14.)));B=max(B,texture2D(tr,gl_FragCoord.xy/1024.).r*(.98+.25*F(p/26.,4)));
#else
 float b=busy(p,70.);vec2 q=vec2(dot(w,vec2(.94,.34))*.72,dot(w,vec2(-.34,.94)));float ed=F(p/30.,5)-.5,th=F(vec2(dot(p,vec2(.94,.34))*.22,dot(p,vec2(-.34,.94)))/13.+9.,4)-.5;A=.38+(F(q/240.,9)-.5)*3.1+ed*1.5+th*1.1+b*.22;B=.12+.3*b*F(p/20.,4);B=max(B,texture2D(tr,gl_FragCoord.xy/1024.).r*.46);
#endif
 return clamp(vec2(mix(.5,A,far),mix(.1,B,far)),0.,1.);}
`;
export const GROUND="""+str(K)+";\n")
r("uniforms:{t:{value:t},du:{value:dustMap()},k:{value:0}}","defines:{GROUND},uniforms:{t:{value:t},L:{value:Array.from({length:64},(_,i)=>crowd()[i]||new THREE.Vector4())},nL:{value:Math.min(64,PIECES.length+2)},tr:{value:trails(true)},k:{value:0}}")
r("fragmentShader:'uniform sampler2D t,du;uniform int k;void main(){","fragmentShader:'uniform sampler2D t;uniform int k;'+MAPS+'void main(){vec2 mp=maps((gl_FragCoord.xy/1024.-.5)*3072.);")
r("k==1?texture2D(du,gl_FragCoord.xy/1024.).r:1.)","k==1?mp.x:mp.y)")
r("m.uniforms.du.value.dispose();","m.uniforms.tr.value.dispose();")
cut(" vec2 pw=p+n3","\n",""" vec2 pw=p;float ix=gV(p*.13+4.7)*9.,ia=floor(ix),od=mod(ia,2.),zx=mix(ix-ia,1.-(ix-ia),od);vec2 oa=fract((ia+od)*vec2(.3819,.7236)+.1),ob=fract((ia+1.-od)*vec2(.5698,.2451)+.6),gx=dFdx(p),gy=dFdy(p);mat2 Ra=mat2(.799,.602,-.602,.799),Rb=mat2(.454,.891,-.891,.454);
 vec4 k1=vec4(.6957,.5,.5,1.),k2=k1,d1=k1,d2=k1;if(dist<191.){if(zx<.66){k1=textureGrad(uC,p*.24+oa,gx*.24,gy*.24);d1=textureGrad(uN,p*.20+oa,gx*.20,gy*.20);}if(zx>.34){k2=textureGrad(uC,Ra*p*.31+ob,Ra*gx*.31,Ra*gy*.31);d2=textureGrad(uN,Rb*p*.157+ob,Rb*gx*.157,Rb*gy*.157);}}""")
r("vec2 gSl;float gTrk,","float gH(vec2 p){uvec2 q=uvec2(ivec2(floor(p))+40000);uint h=q.x*374761393u+q.y*668265263u;h=(h^(h>>13))*1274126177u;h^=h>>16;return float(h&0xffffffu)/16777215.;}float gV(vec2 p){vec2 i=floor(p),f=p-i;f=f*f*(3.-2.*f);return mix(mix(gH(i),gH(i+vec2(1,0)),f.x),mix(gH(i+vec2(0,1)),gH(i+vec2(1,1)),f.x),f.y);}vec2 gSl;float gTrk,")
r("smoothstep(.46,.54,n2*.6+lo*.4)","smoothstep(.38,.62,zx)")
LOOK={ # crust, dust, worn; cracks; soft edge; detail; how much worn shows; relief; how far the crust's own shade frays the edge
1:dict(c=(.560,.458,.326),d=(.405,.322,.222),w=(.370,.294,.204),ck=.9,fs=.14,ds=1.05,wm=.70,fw=.16,far=(.490,.396,.278),rl=.62,fy=1.1),
2:dict(c=(.535,.434,.304),d=(.435,.345,.236),w=(.355,.280,.190),ck=.9,fs=.22,ds=.8,wm=.90,fw=.20,far=(.475,.380,.262),rl=1.05,fy=.8),
3:dict(c=(.530,.430,.302),d=(.470,.378,.264),w=(.330,.262,.182),ck=.9,fs=.20,ds=.8,wm=1.0,fw=.10,far=(.500,.404,.283),rl=.80,fy=.9),
4:dict(c=(.345,.270,.182),d=(.540,.432,.300),w=(.420,.332,.228),ck=1.0,fs=.17,ds=.75,wm=.75,fw=.24,far=(.465,.368,.250),rl=.95,fy=.30),
}[K]
v=lambda t:'vec3(%.3f,%.3f,%.3f)'%(t[0]*1.01,t[1]*.99,t[2]*.91)   # the photos are creamier than the first colours
g=lambda x:('%.3f'%x)
# --- the blown dust streaks: same look, but from hash noise, so they no longer stand in rows
cut("float w1=texture2D(uNz,","c0=mix(c0,vec3(.52","float w1=.6*gV(vec2(al*.022-uWind.x*.19,ac*.13))+.4*gV(vec2(al*.05-uWind.x*.43+9.,ac*.34)),w2=gV(vec2(al*.07-uWind.x*.43,ac*.6+3.));w1*=.55+.75*gV(p*.011+5.);")
r("smoothstep(.50,.86,w1*.62+w2*.46)","smoothstep(.50,.92,w1*.72+w2*.34)")
r("c0=mix(c0,vec3(.52,.42,.31),smooth",f"c0=mix(c0,{v(LOOK['c'])}*.96,smooth")
r("uWind.z*.42*","uWind.z*.30*");r("if(uWind.z>.01){vec2 wd","if(uWind.z>.01&&dist<220.){vec2 wd")

r("float n1=texture2D(uNz,vec2(p.x*.83+p.y*.56,p.y*.83-p.x*.56)*.0043).r,n2=","vec2 mu=p*(1./3072.)+.5;float mA=texture2D(uN,mu).a,mB=texture2D(uC,mu).a,n1=texture2D(uN,mu,3.5).a,n2=")
cut(" // how much loose dust lies here: patches, long streaks"," vec2 pw=p;",(" // the maps say how dusty and how worn a place is; the fine noise only frays the edges\n // all of it is hash noise, so nothing repeats; each octave fades out once it is smaller than a pixel\n float fp=max(length(dFdx(p)),length(dFdy(p))),lo=.5;{vec2 q=p*.09+mA*.5;float a=.46,c=11.;for(int i=0;i<5&&fp<c*.9;i++){lo+=a*(gV(q)-.5)*(1.-smoothstep(.3,.9,fp/c));a*=.68;c*=.48;q=mat2(.80,.60,-.60,.80)*q*2.07+17.3;}}\n").replace("vec2 q=p*.09+mA*.5;float a=.46,c=11.;","vec2 q=vec2(dot(p,vec2(.94,.34))*.42,dot(p,vec2(-.34,.94)))*.20;float a=.36,c=6.;" if K==1 else "vec2 q=p*.09+mA*.5;float a=.46,c=11.;").replace("a*=.68;","a*=.84;" if K==1 else "a*=.68;"))
cut(" float cv=lo*.20+sk"," {float nf=1.-smoothstep(15.,130.,dist)",f""" float sf=1.-smoothstep(40.,190.,dist),fd=1.-smoothstep(60.,170.,dist),e1=(lo-.5),e2=(lo-.5)*fd,wd_={g(LOOK['fs'])}+.10*(1.-sf),du=smoothstep(.5-wd_,.5+wd_,mA+e1*{g(LOOK['ds'])}+e2*.16+(1.-min(kr,1.1))*{g(LOOK['fy'])}*sf),ww={g(LOOK['fw'])}+.08*(1.-sf),wr=smoothstep(.5-ww,.5+ww,mB+e1*.34+e2*.14)*{g(LOOK['wm'])};
 float dx_=smoothstep(.34,.66,zx),g1=mix(1.,mix(d1.r,d2.r,dx_)*1.4375,.9*fd),g2=1.,ckk=mix(1.,kr*mix(1.,kr,.5),{g(LOOK['ck'])}*mix(.25,1.,fd));
 vec3 c0=mix({v(LOOK['c'])}*ckk,{v(LOOK['d'])}*g1*g2*mix(ckk,1.,smoothstep(.15,.75,du)),du);c0=mix(c0,{v(LOOK['w'])}*g1,wr);du=max(du,wr*.75);
""")
cut(" gSl=-(mix(","\n",f" vec2 dg=mix(d1.gb*2.-1.,mat2(.454,.891,-.891,.454)*(d2.gb*2.-1.),dx_);gSl=-mix(ks*{'.95' if K==4 else '.8'}*mix(.3,1.,ls),dg*{g(LOOK['rl'])}*(dist<130.?mix(.30,1.15,smoothstep(.28,.62,gV(p*.061+21.)*.6+gV(p*.17+3.)*.4)):1.)*mix(.55,1.35,wr)*{'max(ls,.32)' if K==2 else 'max(ls,.20)' if K==3 else 'ls'},du)*nf*uPG.z*(1.-.45*uWet);}}")
cut(" c0=mix(c0,vec3(.427,.334,.222)*mix(.66,1.2,du)","\n",f" c0=mix(c0,mix({v(LOOK['far'])},c0,.55),smoothstep(60.,420.,dist));")
r("c0*=.87+.20*n1+.10*(n2-.5)+.10*(n3-.5);c0=mix(c0,c0*vec3(1.05,.99,.90),n3);","c0*=.97+.16*(n1-.5)+.07*e2;c0=mix(c0,c0*vec3(1.05,.99,.90),.5);")
r("smoothstep(.018,.0,l)*n2*.5;}","smoothstep(.018,.0,l)*n2*.5*smoothstep(70.,20.,dist);}")
# only the chosen option's map goes into the site
i=s.index('#if GROUND==1\n');j=s.index('#endif\n return clamp');bl=re.split(r'#(?:if|elif) GROUND==\d\n|#else\n',s[i:j])[1:];assert len(bl)==4;s=s[:i]+bl[K-1]+s[j+7:]
r("defines:{GROUND},","");r("export const GROUND=%d;\n"%K,"")
open(f,'w',encoding='utf8').write(s)
import os,shutil
h=os.path.dirname(os.path.abspath(__file__));t=sys.argv[1]+'/tex/ground.webp';os.path.lexists(t) and os.remove(t);shutil.copy(h+('/cracks.webp' if K==4 else '/torn.webp'),t);print('ok',K)
