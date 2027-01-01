// The next wave of cars. One file for all of them: what glows, how, how dusty, and the colours their lamps follow.
import * as THREE from 'three';
// ---------------------------------------------------------------- Walter the Bus: colour runs through the light lines and over the paint beside them, as in the night photos
const WAL_DEFS=`vec3 wh(float h){return clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);}
vec3 walK(vec3 p){vec3 c=wh(.20+.21*p.y+.068*p.x-uTime*.035);return c*c*.97+.012;}
// how much light the lines throw on the paint: belt and V, arches, sill
float walL(vec3 p){float z=min(abs(p.z)/1.2,1.),v=p.x>4.?1.10+1.46*(1.-pow(1.-z,1.7)):2.57,d=abs(p.y-v)*(p.x>4.?.72:1.);float a=min(abs(length(p.xy-vec2(2.35,.62))-.86),abs(length((p.xy-vec2(-2.47,.55))*vec2(1.,1.35))-.84));
 return p.y>2.75?.30:exp(-d*3.)+.45*exp(-a*5.)+.35*exp(-abs(p.y-.6)*5.)+.035;}`;
const lit=`e=emissiveK>.002?walK(vEP)*walL(vEP)*diffuseColor.rgb*emissiveK*mix(.4,1.,vEC.g):vec3(0.);`;
// Titanic's End: four fans of eleven beams from the projectors under the bridge, all in one sweep. Flat over the crowd, then tilted, then straight up. Gives angle to the side, angle up, which projector
export function n2Fan(i,t,big=0){const f=i%4,n=((i>>2)-5)/5,q=(t/11)%3,ez=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)},j=Math.floor(q),b=ez((q-j-.82)/.18),S=[[.21,.13,.62,.10,0],[.30,.50,.42,.20,.45],[.17,1.02,.30,.36,0]],A=S[j],B=S[(j+1)%3],[h,e0,sw,sp,ro]=A.map((v,k)=>v+(B[k]-v)*b),
 s=Math.sin(t*(.42+big*.9)),l=s*sw*(1+big*.5)+(f-1.5)*sp+n*h*(1+big*.6)*Math.cos(ro),e=e0+.05*Math.sin(t*.7)+n*h*Math.sin(ro)*(s>0?1:-1)+big*.10*Math.sin(t*1.9),x=Math.sin(l),y=Math.cos(l)*Math.sin(e),z=Math.cos(l)*Math.cos(e);return[Math.atan2(x,z),Math.asin(y),4+f]}
export const N2=/^(rbw(cloth|cloud|hem|blk|led|lamp|amb|ply|cush|paint|rub)|wal(body|blue|alu|led|lamp|amb)|rhi(led|lamp)|mar(hide|face|fib|rust|pan|pod|lamp|red|lug|dust)|cup(wire|fur|pile)|ser(blk|blks|sil|sils|poly|slit|lens|eye|ext|gem|rub)|hev(hide|plate|white|sail|mesh|bus|rod|glass|pane|cloth|led|lamp|ball|wood|sign|chain)|nau(hull|teal|riv|dark|brass|iris|glass|pane|lens|led|lamp|canv|wood|rub)|gon(rust|leafrust|tyre|panpaint|mesh|paint|steel|dark|led|lamp|claw|rub)|tit(panel|tube|led|white|blk|sail|ice|deck|steel|red|lamp|sign|rub)|jet(hull|grey|paint|prim|alu|steel|blk|gril|glass|win|rub|yel|led|rib|carp|floor|sign|cock|lamp)|air(wood|rope|pnt|side|art|fab|umb|steel|blk|box|gril|tread|brass|alu|glass|pane|cloth|lamp|led|bulb))$/;
// ---------------------------------------------------------------- the Serpent Twins: colours run down the bodies, as in the makers' night photos
const SER_DEFS='vec3 sh(float h){vec3 c=clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);return c*c*(3.-2.*c);}';
// Maria's drilled holes: a grid measured in metres on the metal. Near, they are real gaps; far away, where they are smaller than a pixel, the metal just gets darker
const MAR_DEFS=`vec2 marO(vec2 p,float P,float r,float st){vec2 g=vec2(P,P*mix(1.,.866,st));float j=floor(p.y/g.y+.5),o=mod(j,2.)*.5*st;vec2 c=vec2((floor(p.x/g.x-o+.5)+o)*g.x,j*g.y);
 float d=length(p-c)-r,w=max(length(dFdx(p)),length(dFdy(p))),s=smoothstep(.30*P,.75*P,w);return vec2(clamp(.5-d/max(w,1e-5),0.,1.)*(1.-s),3.1416*r*r/(g.x*g.y)*s);}`;
// Maria's rough skin: grit, pits and rubbed spots finer than her picture, from the noise the page already has. m: metres on the metal, k: how much
const MAR_GRIT=(m,k,b='.007')=>`{vec2 gp=${m};float gw=max(length(dFdx(gp)),length(dFdy(gp))),gn=1.-smoothstep(.002,.009,gw);float g1=texture2D(uNz,gp*1.9).r,g2=texture2D(uNz,gp*5.3+.31).r,g3=texture2D(uNz,gp*vec2(3.,11.)+.7).r,g=(g1*.45+g2*.35+g3*.2-.5)*2.;
 diffuseColor.rgb*=clamp(1.+g*${k}*.75,.35,1.7);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.055,.043,.038),smoothstep(.12,.42,-g)*${k}*.55);roughnessFactor=clamp(roughnessFactor+.20-g*.45,.3,1.);metalnessFactor*=.8;
 if(gn>0.){vec2 dx=dFdx(gp),dy=dFdy(gp);
#define MH(q) (texture2D(uNz,(q)*5.3+.31).r*.62+texture2D(uNz,(q)*17.+.13).r*.38)
 float h0=MH(gp),hx=MH(gp+dx)-h0,hy=MH(gp+dy)-h0;vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),r1=cross(sy,normal),r2=cross(normal,sx);float dt=dot(sx,r1)*(gl_FrontFacing?1.:-1.);normal=normalize(abs(dt)*normal-sign(dt)*(hx*r1+hy*r2)*${b}*gn);}}`;
// Heavy Meta at night, as in the makers' photos: violet light on the neck, blue and teal washing over the flanks from below, warm floodlights on the shoulders
const HEV_DEFS=MAR_DEFS+`vec3 hV=vec3(0.,1.,0.);float hS=0.,hF=1.;
// a lamp near the steel: a pool of soft light, and with hS the shine a brushed sheet throws back at the eye
vec3 hevP(vec3 p,vec3 n,vec3 l,float k){vec3 d=l-p;float r=dot(d,d);d*=inversesqrt(r);return vec3((max(0.,dot(n,d))*hF+.02+hS*(pow(max(0.,dot(n,normalize(d+hV))),22.)*1.6+pow(max(0.,dot(n,normalize(d+hV))),130.)*4.))*k/(r+.25));}
// spots of light the mirror ball in the chest throws around, turning with it: soft, no two alike, weaker further off
vec3 hevD(vec3 p){vec3 d=p-vec3(2.40,2.12,0.);float R=length(d);d/=R;vec3 s=vec3(0.);
 for(int i=0;i<2;i++){float g=float(i),N=6.+3.*g,a=atan(d.z,d.x)+uTime*(.5-.13*g)+g,h=asin(clamp(d.y,-1.,1.))*N/3.1416*2.+g*.4,r=floor(h),k=max(3.,floor(cos((r+.5-g*.4)/N*1.5708)*N*2.6));float x=a/6.2832*k,c=floor(x);vec3 f=fract(sin(vec3(r*37.+mod(c,k)*17.+g*5.)+vec3(0.,1.7,4.1))*4375.5);
 vec2 q=vec2(x-c,h-r)-.5-(f.xy-.5)*.45;float w=mix(.10,.27,f.z*f.z);s+=mix(vec3(1.,.55,.22),vec3(.75,.80,1.),step(.72,f.y))*exp(-dot(q,q)/(w*w)*1.6)*f.x*f.x*1.7*(1.-smoothstep(.36,.5,max(abs(q.x),abs(q.y))));}
 return s*1.5/(.6+R*R*.55);}
vec3 hevL(vec3 p,vec3 n){float s=p.z<0.?-1.:1.,t=uTime*.35,q=.5+.5*sin(t),b=.85+.4*uBeat;vec3 B=vec3(.006,.12,1.25),T=vec3(.004,.62,.66),V=vec3(.30,.06,1.),c;
 c=hevP(p,n,vec3(-1.55,.75,s*2.15),.95)*mix(B,T,q)*b;c+=hevP(p,n,vec3(.75,.85,s*2.05),.75)*mix(T,B,q);c+=hevP(p,n,vec3(-4.35,.45,s*1.5),.62)*mix(B,V,.5+.5*sin(t+2.));
 c+=hevP(p,n,vec3(1.35,3.15,s*1.25),.26)*V*b*step(1.2,p.x+p.y*.1);c+=hevP(p,n,vec3(3.7,2.7,s*1.05),.52)*mix(V,vec3(1.,.10,.45),.35+.35*sin(t*1.7));c+=hevP(p,n,vec3(-.9,3.25,0.),.30)*mix(V,B,.5)*step(3.,p.y);
 c+=(hevP(p,n,vec3(2.40,2.12,0.),.40)*vec3(1.,.36,.10)+hevD(p)*max(0.,dot(n,normalize(vec3(2.40,2.12,0.)-p))+.1))*(1.-smoothstep(2.45,2.6,p.y))*smoothstep(.7,1.2,p.x);return c;}
// a direction seen from the camera, turned into the car's own axes
vec3 hevT(vec3 v,vec3 a,vec3 b,vec3 A,vec3 B){vec3 c=cross(a,b);float k=1./max(dot(c,c),1e-30);return dot(v,cross(b,c))*k*A+dot(v,cross(c,a))*k*B+dot(v,c)*k*cross(A,B);}`;
// ---------------------------------------------------------------- Airpusher: a balloon lit from inside that slides from one color to the next, umbrellas in many colors, oil lanterns along the rope
const AIR_DEFS=MAR_DEFS+`vec3 aP(float k){k=mod(k,6.);vec3 c[6];c[0]=vec3(.0,.045,1.);c[1]=vec3(.17,.0,1.);c[2]=vec3(1.,.0,.09);c[3]=vec3(1.,.16,.0);c[4]=vec3(.30,.70,.0);c[5]=vec3(.0,.50,.62);int i=int(k);vec3 a=c[i],b=c[i==5?0:i+1];return mix(a,b,smoothstep(.45,1.,fract(k)));}
// g: 0 at the tail, 1 at the nose; both ends drift apart and meet again
vec3 aB(float g){float s=uTime/17.;return aP(s+(.5+.5*sin(uTime*.083))*1.5*g);}
vec3 aU(float id){float k=fract(uTime/26.),r=floor(uTime/26.),f=smoothstep(.86,1.,k);vec3 o=vec3(0.);for(int i=0;i<2;i++){float m=mod(r+float(i),3.),h=fract(sin((id+1.)*(m*7.3+12.7))*437.5);vec3 c;if(m<.5){float q=mod(id,12.)/11.+(h-.5)*.12;c=q<.10?vec3(.10,1.,.0):q<.27?vec3(1.,.66,.08):q<.46?vec3(1.,.10,.20):q<.74?vec3(.30+.3*h,.0,1.):vec3(.60,.72,1.);}else c=m<1.5?mix(vec3(.75,.84,1.),vec3(.0,.09,1.),step(.35,h)):aP(id*.55+h*.6);
 o+=c*(i==0?1.-f:f);}return o;}
vec3 airQ(vec3 p,vec3 n,vec3 l,float k){vec3 d=l-p;float r=dot(d,d);return vec3((max(0.,dot(n,d)*inversesqrt(r+1e-4))+.04)*k/(r+.04));}
vec3 airL(vec3 p,vec3 n){float s=p.z<0.?-1.:1.;vec3 c=vec3(0.);
 // seven lanterns a side
 if(p.y>2.7&&p.y<4.6){vec2 L[7];L[0]=vec2(-2.36,1.51);L[1]=vec2(-1.27,1.51);L[2]=vec2(-.18,1.37);L[3]=vec2(.91,1.18);L[4]=vec2(2.01,1.02);L[5]=vec2(3.12,.85);L[6]=vec2(4.48,.52);for(int i=0;i<7;i++)c+=airQ(p,n,vec3(L[i].x,3.60,s*(L[i].y+.07)),.085)*vec3(1.,.52,.10)*(.9+.1*sin(uTime*(5.+float(i))+float(i)*2.));}
 // floodlights on the front beam wash the flat bow, more of them the lower planks
 vec3 a=vec3(1.,.70,.0);c+=(airQ(p,n,vec3(2.98,1.0,s*.62),1.35)+airQ(p,n,vec3(2.98,1.0,-s*.62),1.35))*a*smoothstep(1.2,1.9,p.y)*mix(.12,1.,smoothstep(.12,.5,max(n.x,0.)));
 if(s<0.)c+=(airQ(p,n,vec3(1.9,1.35,-2.3),2.1)+airQ(p,n,vec3(-1.6,1.5,-2.6),1.7))*vec3(1.,.23,.035)*smoothstep(1.5,2.0,p.y);
 // what the umbrellas throw on the truck and the hull above
 vec3 u1=aU(s>0.?8.:20.),u2=aU(s>0.?2.:13.);if(p.x<2.7)c+=airQ(p,n,vec3(1.35,1.0,s*1.55),.85)*u1+airQ(p,n,vec3(-1.75,1.0,s*1.55),.70)*u2+airQ(p,n,vec3(-.1,.9,s*1.5),.20)*mix(u1,u2,.5);
 // bulbs in the lounge
 if(p.x<-.15&&p.y<2.72&&p.y>.9)c+=(airQ(p,n,vec3(-1.05,2.42,-.55),.42)+airQ(p,n,vec3(-2.45,2.36,-.45),.34)+airQ(p,n,vec3(-.52,2.3,.55),.20))*vec3(1.,.40,.08)*smoothstep(-.74,-.67,-p.z);
 if(p.x<-3.0)c+=airQ(p,n,vec3(-4.5,2.9,s*2.),.55)*vec3(1.,.30,.05);
 // the balloon shines down on the deck and the rail, the chandelier on the tip
 c+=aB(.55)*(airQ(p,n,vec3(-.6,6.2,0.),3.4)+airQ(p,n,vec3(2.9,6.4,s*1.2),1.2))*smoothstep(2.2,3.6,p.y);c+=airQ(p,n,vec3(5.36,3.42,0.),.42)*vec3(1.,.50,.10);return c;}`;
// ---------------------------------------------------------------- Nautilus: strips of light in the belt, light behind the frame of the eye, under the deck and in the louvres; a warm room behind the round windows
const NAU_DEFS=HEV_DEFS+`float nauE(float x){x=abs(x);return .165+.58*exp(-pow(x/.60,2.3));}
vec3 nauZ(float k){float a=.5+.5*sin(uTime*.23+k*1.9),b=.5+.5*sin(uTime*.31+k*2.7+2.);return mix(mix(vec3(.17,.0,1.),vec3(.0,.05,1.),a*a),vec3(.62,.0,.62),b*b*b*.55);}
vec3 nauL(vec3 p,vec3 n){float s=p.z<0.?-1.:1.,az=abs(p.z),bt=.9+.35*uBeat;vec3 c=vec3(0.);
 // spill of the belt strips on the sheets above and below
 {float d=max(0.,abs(p.y-.91)-.08),f=smoothstep(1.55,1.95,p.x)*step(p.x,3.3)+smoothstep(-1.6,-1.9,p.x)*step(-3.35,p.x);c+=nauZ(p.x>0.?0.:1.)*f*(exp(-d*13.)*.85+exp(-d*4.)*.14)*step(.05,abs(n.z)+.3*abs(n.y))*step(p.y,1.75);}
 // the light behind the eye frame falls on the hull around it
 {float dx=p.x-.04,h=nauE(dx),d=(p.y-.86)*(p.y>.86?1.:-1.)-h;float w=smoothstep(1.75,1.3,abs(dx))*step(.55,az)*step(p.y,1.75);c+=nauZ(2.)*w*step(-.03,d)*(exp(-max(d,0.)*15.)*1.25+exp(-max(d,0.)*4.5)*.22);}
 // under the deck
 if(p.y<2.26&&p.y>1.2&&p.x<.2){c+=(hevP(p,n,vec3(-.45,2.13,s*.80),.16)+hevP(p,n,vec3(-1.05,2.13,s*.78),.16)+hevP(p,n,vec3(-1.62,2.12,s*.45),.13))*nauZ(3.)*2.2;}
 // louvres of the skirt on the shoulder
 if(p.y<2.05&&p.x>-.7&&p.x<1.6){for(int i=0;i<5;i++){float x=1.25-float(i)*.42;c+=hevP(p,n,vec3(x,1.99+.12*abs(x-.35),s*(.62+.36*(1.-abs(x-.2)*.75))),.035)*vec3(.55,.62,1.);}}
 // dust under the hull glows and lights the bottom sheets
 c+=nauZ(4.)*.22*exp(-max(0.,p.y-.05)*3.2)*(.35+.65*max(0.,-n.y+.35));
 // front of the tower and arch: a small lamp at the foot of the opening; the lamps in the cockpit reach the hatch, the rails and the canopy
 c+=hevP(p,n,vec3(1.72,2.08,0.),.16)*nauZ(5.)*1.6*step(1.2,p.x);
 if(p.y>2.2)c+=(hevP(p,n,vec3(-.35,2.75,0.),.42)*vec3(1.,.40,.10)+hevP(p,n,vec3(-1.15,3.05,0.),.25)*vec3(1.,.40,.10)+hevP(p,n,vec3(.75,3.1,0.),.10)*vec3(1.,.06,.02))*1.2;
 c+=hevP(p,n,vec3(-3.55,.9,s*.35),.10)*nauZ(1.)*step(p.x,-2.6);
 return c*bt;}
`;
// ---------------------------------------------------------------- Gon KiRin: ropes of light along every plate. How much of it falls on each spot is baked (vertex alpha), the colour comes from here:
// three schemes seen in the makers' and visitors' night photos (blue to green with a violet head; all red; teal with a red heart), drifting from one to the next
const GON_DEFS=HEV_DEFS+`vec3 gonC(vec3 p){float az=abs(p.z),q=mod(uTime/38.,3.);vec3 w=vec3(max(smoothstep(.82,1.,1.-q),smoothstep(2.82,3.,q)),0.,0.);w.x=q<1.?1.-smoothstep(.82,1.,q):smoothstep(2.82,3.,q);w.y=smoothstep(.82,1.,q)*(1.-smoothstep(1.82,2.,q));w.z=1.-w.x-w.y;
 float hd=smoothstep(4.75,5.15,p.x)*step(az,1.75),nk=smoothstep(2.35,2.75,p.x)*(1.-hd)*step(1.95,p.y)*step(az,1.02),bo=smoothstep(2.6,2.3,p.x)*smoothstep(-2.3,-1.8,p.x)*step(3.35,p.y)*step(p.y,min(4.78,3.92+.30*(p.x+1.66)))*smoothstep(1.12,1.04,az),un=step(p.y,p.x>-4.6?3.35:2.1)*smoothstep(1.02,.90,az)*step(p.x,2.9),lg=step(p.y,3.42)*smoothstep(.95,1.05,az),bk=smoothstep(-1.2,-3.6,p.x),b0=smoothstep(2.6,-1.2,p.x);
 vec3 a=mix(mix(vec3(.0,.11,1.),vec3(.0,.36,.95),b0),vec3(.0,.72,.34),bk),b=vec3(1.,.012,.010),c=vec3(.0,.72,.66);
 a=mix(a,vec3(.03,.24,1.),lg);a=mix(a,vec3(.16,.05,1.),un);a=mix(a,vec3(.03,.80,.14),bo);a=mix(a,vec3(.03,.10,1.),nk);a=mix(a,mix(vec3(.10,.035,1.),vec3(.26,.09,.85),smoothstep(5.6,8.2,p.x)),hd);
 c=mix(c,vec3(1.,.07,.025),max(bo*smoothstep(4.5,3.9,p.y),un));c=mix(c,vec3(1.,.11,.02),nk);c=mix(c,vec3(.10,.72,.26),hd*.8);
 return a*w.x+b*w.y+c*w.z;}
// where much light falls it runs towards white, as on the eye and on film
vec3 gonH(vec3 c,float g){return mix(c,vec3(dot(c,vec3(.25,.55,.2)))*.6+vec3(.42,.46,.62)*step(c.r,.9)+vec3(.55,.12,.06)*step(.9,c.r),smoothstep(.25,1.1,g)*.38)*1.0;}`;
// ---------------------------------------------------------------- Titanic's End: LED boards and LED edges. Four looks, each from a photo: pink with drifting streaks, blue with white and green, teal with pink edges, all yellow
const TIT_DEFS=HEV_DEFS+`vec4 titW(){float q=mod(uTime/26.,4.);vec4 w;for(int i=0;i<4;i++){float d=abs(q-float(i)-.42);d=min(d,4.-d);w[i]=1.-smoothstep(.42,.58,d);}return w/max(1e-3,dot(w,vec4(1.)));}
float titN(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(fract(sin(i*12.9898)*43758.5453),fract(sin((i+1.)*12.9898)*43758.5453),f);}
vec3 titV(vec3 c,float s){return mix(vec3(dot(c,vec3(.333))),c,s);}
vec3 titP(vec3 p,vec4 w){float s=p.x*.62*sign(-p.x)+p.y*1.05,t=uTime;vec3 c=vec3(0.);
 if(w.x>0.){float k=pow(titN(s*2.3-t*.8),3.)*1.5+.5*pow(titN(s*6.1-t*1.7+9.),4.),h=smoothstep(5.2,1.6,p.y+.5*sin(p.x*1.3+t*.3));c+=w.x*(mix(vec3(.07,.06,1.15),vec3(.80,.03,.66),h)*(.44+.25*uBeat)+vec3(1.,.50,1.)*k*(.7+.6*h));}
 if(w.y>0.){float v=.5+.5*sin(s*1.15-t*.75),g=smoothstep(.55,.95,.5+.5*sin(p.x*.5+p.y*.9+t*.5));c+=w.y*(vec3(.0,.008,.07)+vec3(.0,.09,1.15)*smoothstep(.22,.75,v)*.8+mix(vec3(.75,.9,1.),vec3(.10,1.,.05),g)*smoothstep(.66,.92,v)*(1.5+.5*uBeat));}
 if(w.z>0.)c+=w.z*vec3(.0,.20,.27)*(1.+.22*uBeat+.12*sin(p.x*.6-t*.8));
 if(w.w>0.)c+=w.w*vec3(.44,.475,.0)*(1.+.25*uBeat+.12*sin(s*1.4-t*1.1));
 return c;}
vec3 titE(vec3 p,vec4 w,float o,float u){float t=uTime;vec3 c=w.x*mix(vec3(.20,.15,1.)*(.8+.3*sin(u*2.+t)),vec3(1.,.012,.42)*1.5,o);
 float g=titN(p.x*1.1+p.y*.8-t*1.4);c+=w.y*mix(mix(vec3(.05,.25,1.),vec3(.05,1.,.10),smoothstep(.25,.6,g)),vec3(1.,.85,.35),smoothstep(.62,.9,g));
 float k=smoothstep(.55,.80,titN(p.x*.55-p.y*.9+t*.9));c+=w.z*mix(vec3(.0,.13,1.),vec3(1.,.05,.34),k)*1.15;c+=w.w*vec3(.50,.52,.01);return c;}
// the lamps under the bridge flood the stage
vec3 titS(vec3 p,vec4 w){float z=smoothstep(4.,2.5,abs(p.x))*smoothstep(1.7,2.1,p.y)*smoothstep(5.2,4.4,p.y)*smoothstep(2.4,1.7,abs(p.z));return z*(w.x*vec3(.10,.10,1.)+w.y*vec3(.55,.06,.42)+w.z*vec3(.32,.015,.10)+w.w*vec3(.34,.02,.17));}`;
// ---------------------------------------------------------------- the 747: white paint with seams, rivets and stains drawn in the plane's own metres; at night patterns thrown on the hull, then blue lines, patterns again, then amber lines
const JET_DEFS=HEV_DEFS+`vec4 jW(){float q=mod(uTime/26.,4.);vec4 w;for(int i=0;i<4;i++){float d=abs(q-float(i)-.42);d=min(d,4.-d);w[i]=1.-smoothstep(.42,.58,d);}return w/max(1e-3,dot(w,vec4(1.)));}
float jH(vec2 i){return fract(sin(dot(i,vec2(127.1,311.7)))*43758.5453);}
float jN(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(jH(vec2(i,3.)),jH(vec2(i+1.,3.)),f);}
vec2 jP(vec3 p){float x=p.x-19.;return vec2(x,p.y+.024*x);}
float jLn(float d,float w,float f){return (1.-smoothstep(w,w+f,abs(d)))*clamp(2.*w/f,0.,1.);}
float jBx(vec2 p,vec2 h,float r){vec2 q=abs(p)-h+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
float jSg(vec2 p,vec2 a,vec2 b){vec2 d=b-a,q=p-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.));}
// one tile of the thrown pattern: quarter rings, chevrons, eyes and slanted bars, all drawn with the same thick brush
float jT(vec2 q,float f){q+=.13*vec2(sin(q.y*1.7),sin(q.x*1.3+q.y*.6));vec2 i=floor(q),c=fract(q);float h=jH(i+.5),g,v,W=.25;if(h>.58){q*=2.;f*=2.;i=floor(q)+31.;c=fract(q);}c-=.5;h=jH(i);g=jH(i+7.3);if(g>.75)c=c.yx;else if(g>.5)c=vec2(-c.y,c.x);else if(g>.25)c=-c;
 if(h<.36)v=length(c+.5)*3.;else if(h<.58)v=(abs(c.x)+c.y)*3.+.5;else if(h<.72){float r=length(c);v=r<.19?(abs(c.x)+abs(c.y)<.13?.5:0.):r*3.-.55;}else if(h<.86)v=(c.x+c.y)*2.;else{v=min(abs(c.x),abs(c.y))*3.+.5;v=max(abs(c.x),abs(c.y))>.40?0.:v;W=.21;}
 float a=abs(fract(v)-.5);return smoothstep(W+f*1.6,W-f*1.6,a);}
vec3 jA(vec3 p,vec4 w){vec2 q=vec2(p.x+uTime*.06,p.y+abs(p.z)*.42);float f=max(length(dFdx(q)),length(dFdy(q)))/1.5*1.5,m=mix(jT(q/2.6,f/1.7),.46,smoothstep(.22,.6,f))*(1.-.80*smoothstep(.54,.64,texture2D(uNz,q*.052+.37).r)),a=jN(p.x*.17+uTime*.07),b=jN(p.x*.23-p.y*.35-uTime*.09+20.);
 vec3 B=mix(mix(vec3(.006,.0,.80),vec3(.0,.10,.42),smoothstep(.5,.85,a)),vec3(.13,.0,.55),smoothstep(.5,.8,b)),L=mix(mix(vec3(.50,.46,1.),vec3(.10,.78,.95),smoothstep(.40,.70,a)),vec3(1.,.36,.60),smoothstep(.62,.9,b));
 vec3 B2=mix(mix(vec3(.42,.0,.05),vec3(.55,.06,.0),smoothstep(.4,.8,a)),vec3(.13,.0,.55),smoothstep(.5,.85,b)),L2=mix(vec3(1.,.62,.22),vec3(1.,.36,.46),smoothstep(.35,.75,b));
 float s1=(p.x-10.5)/6.2,s2=(p.x+2.5)/7.,s3=(p.x+15.)/5.6,pl=.16+.84*max(max(exp(-s1*s1),exp(-s2*s2)),.85*exp(-s3*s3));pl*=smoothstep(2.6,5.6,p.y)*.93+.07;pl*=1.-.35*smoothstep(8.6,10.6,p.y);
 return (w.x*mix(B*.36,L*.80,m)+w.z*mix(B2*.30,L2*.80,m))*pl*(.86+.32*uBeat*m);}
// colour of the light lines at a place along the hull
vec3 jC(float x,vec4 w){float k=pow(.5+.5*sin(x*.55+uTime*1.6),4.);return w.x*vec3(.10,.03,.80)*.45+w.z*vec3(.75,.03,.28)*.45+w.y*mix(vec3(.004,.13,1.),vec3(.03,.55,1.),k)+w.w*mix(vec3(1.,.27,.015),vec3(1.,.48,.08),k);}
// light the lines throw on the skin, and the amber strips under the belly
vec3 jB(vec3 p,vec3 n,vec4 w){vec2 q=jP(p);float a=q.y-6.405,b=q.y-5.645;return jC(p.x,w)*(w.y+w.w+.35)*(.034/(a*a+.030)/(1.+a*a*1.2)+.034/(b*b+.030)/(1.+b*b*1.2)+.002)*step(abs(p.x+8.),30.)+vec3(1.,.33,.0)*(.80*(w.x+w.z)+.22)*smoothstep(4.6,1.7,p.y)*max(0.,-n.y+.22)*smoothstep(-16.,-8.,p.x)*smoothstep(19.,12.,p.x)*.45;}
// light inside the cockpit at night: the dials' warm glow, a dim map lamp overhead, a little moonlight through the panes
vec3 jK(vec3 p,vec3 n){vec3 a=vec3(16.55,8.72,p.z*.75)-p,b=vec3(15.75,9.78,-.30)-p,c=vec3(18.2,9.5,0.)-p;float A=dot(a,a),B=dot(b,b);return vec3(.95,.62,.38)*.030*(.75+.25*n.y+.35*smoothstep(15.,17.,p.x))+vec3(1.,.50,.16)*.075*(.25+.75*max(0.,dot(n,a)/sqrt(A)))/(A+.10)+vec3(1.,.70,.40)*.26*(.22+.88*max(0.,dot(n,b)/sqrt(B)))/(B+.12)+vec3(.14,.24,.52)*.13*max(0.,.35+dot(n,normalize(c)));}
float jI(vec3 p){return step(14.2,p.x)*step(7.95,p.y)*step(abs(p.z),2.4)*step(p.x,17.6);}
vec3 jR(vec3 p,vec4 w){if(p.x<-13.)return w.x*vec3(.22,.02,.75)+w.y*vec3(.05,.075,.085)+w.z*vec3(.80,.02,.18)+w.w*vec3(1.,.16,.30);return w.x*vec3(.30,.02,.95)+w.y*vec3(.0,.10,1.)+w.z*vec3(.95,.02,.22)+w.w*vec3(1.,.16,.30);}`;
export const N2_DEFS=nm=>/^jet/.test(nm)?JET_DEFS:/^tit/.test(nm)?TIT_DEFS:/^gon/.test(nm)?GON_DEFS:/^nau/.test(nm)?NAU_DEFS:/^air/.test(nm)?AIR_DEFS:/^hev/.test(nm)?HEV_DEFS:/^mar/.test(nm)?MAR_DEFS:/^wal/.test(nm)?WAL_DEFS:/^ser/.test(nm)?SER_DEFS:'';
export const N2_GLOW={
// the rainbow truck: lines of light behind coloured cloth. The picture's alpha says how much light comes through at each spot; warm bands take the cloth's colour, blue and violet go pale on the line itself
 rbwcloth:`{float a=clamp((diffuseColor.a-.157)*1.186,0.,1.),m=max(max(diffuseColor.r,diffuseColor.g),diffuseColor.b),cool=smoothstep(.15,.5,(diffuseColor.b-max(diffuseColor.r,diffuseColor.g)*.75)/(m+.01)),h=min(a/.5,1.),c=smoothstep(.54,.95,a);vec3 k=diffuseColor.rgb/(m+.015);k.r*=mix(1.,1.75,cool);k.g*=1.+.38*smoothstep(.3,.45,k.g)*step(k.g,.9)*step(.9,k.r);k=mix(k*k,k*vec3(1.,1.+.75*step(k.g,.3)*(1.-cool),1.),max(smoothstep(.05,.11,k.g)*step(.9,k.r),smoothstep(.45,.65,k.g)+.35*cool));e=emissiveK*(k*(.035+.52*h*h)*mix(1.,.42,cool)+mix(k*1.15+vec3(.10,.07,.03),vec3(.80,.74,1.),cool)*c*2.6);}`,
 rbwcloud:`{float a=clamp((diffuseColor.a-.118)*1.13,0.,1.);e=emissiveK*(vec3(1.,.72,.44)*(a*a*1.25)+vec3(.95,.90,.86)*.085);}`,
 rbwled:`e=vec3(1.,.74,.42)*2.6*emissiveK;`,rbwlamp:`e=vec3(1.,.90,.72)*2.2*emissiveK;`,rbwamb:`e=vec3(1.,.30,.02)*.35*emissiveK;`,walbody:lit,walblue:lit,walalu:lit,
 // Maria del Camino: white and pink light inside the body leaks out through the drilled holes, red under the frame
 marhide:`{vec2 h=marO(vEU*5.5,.025,.0042,1.);diffuseColor.a=1.-h.x;if(h.x>.96)discard;diffuseColor.rgb*=1.-h.y*.85;}if(!gl_FrontFacing)diffuseColor.rgb=vec3(.035,.032,.032);e=gl_FrontFacing?vec3(0.):mix(vec3(1.,.20,.46),vec3(.95,.66,.95),vEC.g)*emissiveK*(.30+.16*uBeat);`,marfib:`float nt=smoothstep(0.,.3,emissiveK);e=mix(vec3(1.,.05,.20),vec3(1.,.42,.60),vEC.g*vEC.g)*emissiveK*(.16+1.25*vEC.g*vEC.g)*(.8+.3*uBeat);diffuseColor.rgb*=1.-.7*nt;`,
 marrust:`e=diffuseColor.rgb*vec3(1.,.07,.08)*emissiveK*smoothstep(.95,1.6,vEP.y);`,
 walled:`{float w=step(4.55,vEP.x)*step(abs(vEP.z),.36)*step(1.88,vEP.y)*step(vEP.y,2.56);vec3 k=walK(vEP);e=mix(k,vec3(1.,.80,.58)*1.5,w)*emissiveK*(1.+uBeat*.35);}`};
N2_GLOW.marface=`{float T=clamp((diffuseColor.a-.17)/.80,0.,1.);vec2 h=marO(vEU*vec2(1.10,1.52),.0165,.0165*.535*sqrt(T),0.);if(T<.02)h=vec2(0.);h.x+=h.y;diffuseColor.a=1.-h.x;if(h.x>.96)discard;}`+N2_GLOW.marhide.slice(N2_GLOW.marhide.indexOf('if(!gl'));
N2_GLOW.marrust=MAR_GRIT('vEU','1.15')+N2_GLOW.marrust;N2_GLOW.marroof=MAR_GRIT('vEU','1.15');N2_GLOW.marpod=MAR_GRIT('vEU','.9');N2_GLOW.marlug=MAR_GRIT('vEU*.8','1.4');N2_GLOW.mardust=MAR_GRIT('vEU','1.1');N2_GLOW.marpan=MAR_GRIT('vEU*5.5','.35','.002');N2_GLOW.marhide=MAR_GRIT('vEU*5.5','1.')+N2_GLOW.marhide;N2_GLOW.marface=MAR_GRIT('vEU*vec2(1.10,1.52)','.8')+N2_GLOW.marface;
// the serpents are polished, hammered steel: keep the reflections crisp, with only smudges and faint drag marks in them
const SER_MET=(m,k)=>`{vec2 gp=${m};float s=(texture2D(uNz,gp*1.3).r*.5+texture2D(uNz,gp*4.7+.31).r*.3+texture2D(uNz,gp*vec2(2.,11.)+.7).r*.2-.5)*2.;roughnessFactor=clamp(roughnessFactor+s*${k},.07,.6);diffuseColor.rgb*=1.+s*.22;}`;
// at night the mouth is lit from inside, blue-white: only what faces the lamp catches it, so the outside of the head stays dark. The material's own glow colour says where the lamp is (x+10, 1, z+10)
const SER_MTH=`{vec3 k=totalEmissiveRadiance/max(1e-5,totalEmissiveRadiance.g),l=vec3(k.r-10.,.50,k.b-10.)-vEP;float I=totalEmissiveRadiance.g,d2=dot(l,l);vec3 on=normalize(vON)*(gl_FrontFacing?1.:-1.);float nl=max(0.,dot(on,l)*inversesqrt(d2+1e-5));
#ifdef USE_NORMALMAP
vec2 hm=(texture2D(normalMap,vNormalMapUv).rg-.5)*3.2;
#else
vec2 hm=vec2(0.);
#endif
e=mix(vec3(.80,.90,1.),vec3(.16,.44,1.),smoothstep(.20,.52,sqrt(d2)))*I*nl*clamp(1.+hm.x*2.6+hm.y*2.,.1,3.)*.050/(d2*d2*3.+d2+.035)*step(k.r,30.)*step(1.5,k.r);}`;
N2_GLOW.serblk=SER_MET('vEU*.4','.10')+SER_MTH;N2_GLOW.serblks=SER_MET('vEP.xy*.7','.12')+SER_MTH;N2_GLOW.sersil=SER_MET('vEU*.4','.12')+SER_MTH;N2_GLOW.sersils=SER_MET('vEP.xy*.7','.14')+SER_MTH;
// a sealed-beam lamp: fluted glass over a bright bowl
N2_GLOW.marlamp=`{vec2 p=(vEU-.5)*2.;float d=length(p),f=.5+.5*sin(p.x*46.),q=smoothstep(.16,.30,d);diffuseColor.rgb=mix(vec3(.16,.17,.18),mix(vec3(.42,.45,.47),vec3(.86,.89,.90),f*.55+.45*smoothstep(-.6,.8,p.y+.35*sin(p.x*5.))),q)*(1.-.45*smoothstep(.86,1.,d))*(.8+.2*step(.06,abs(fract(p.y*3.)-.5)));e=vec3(1.,.93,.78)*emissiveK*(1.1-.5*d);}`;
Object.assign(N2_GLOW,{
 // white barrels: the plastic itself lights up, a band of rainbow slides from head to tail
 serpoly:`{float q=vEU.x*2.6-uTime*.11+.035*sin(vEU.y*12.566+uTime*.7);vec3 c=mix(sh(q),vec3(1.),.16+.16*sin(vEU.x*9.-uTime*.5));e=c*emissiveK*(.62+.30*sin(vEU.x*21.-uTime*1.3))*(1.+uBeat*.5);diffuseColor.rgb*=1.-.75*smoothstep(0.,.25,emissiveK);}`,
 // black barrels: light through the slits under the scales, embers and blue
 serslit:`{float w=smoothstep(-.35,.35,sin(vEP.x*1.7+vEP.z*.9+uTime*.9));e=mix(vec3(.10,.16,1.),vec3(1.,.20,.03),w)*emissiveK*(.55+.45*sin(vEP.x*5.+uTime*2.6))*(1.+uBeat*.9);}`,
 serlens:`{vec2 q=(vEU-.5)/2.3;float d=length(q),a=atan(q.y,q.x),big=step(.055,d),sw=texture2D(uNz,vec2(d*3.+a*.12,a*.35)).r-.5,gr=texture2D(uNz,q*7.).r;diffuseColor.rgb*=vec3(.86,.83,.77)*(1.+sw*.30+(gr-.5)*.16)*(1.-.42*smoothstep(.150,.212,d+(gr-.5)*.05)*big);roughnessFactor=.42+sw*.3;vec3 w=mix(vec3(.62,.60,1.),vec3(1.,.50,.16),smoothstep(.35,.65,.5+.5*sin(uTime*.13+vEP.z*.6)));e=(vEC.r>.95?vEC:w)*emissiveK*(1.+sw*.22)*(1.08-.55*big*smoothstep(.05,.212,d));}`,
 // eyes: mottled glass with a slit
 sereye:`{vec2 p=(vEU-.5)*2.;float w=.17*(1.-p.y*p.y*.85),s=1.-smoothstep(.0,.05,abs(p.x)-w),q=1.-smoothstep(.015,.05,abs(abs(p.x)-w)),d=length(p),n=.5+.5*sin(p.x*61.+sin(p.y*47.)*2.)*sin(p.y*63.);vec3 g=vEC*(.42+.42*n)*(1.-.7*smoothstep(.45,1.,d));vec3 k=mix(vec3(.10,.30,.10),vec3(.62,.72,.95),smoothstep(.2,.8,.5+.5*sin(p.y*3.+uTime*.6)));diffuseColor.rgb=mix(g,k*.55,s*.8)*(1.-.6*q);e=mix(g*1.3,k*1.2,s)*(1.-.7*q)*emissiveK;}`,
 // the scooped tips of the fan, lit from under the flutes
 serext:`e=vec3(1.,.16,.05)*emissiveK*.10*pow(1.-clamp(vEU.x,0.,1.),2.)*(.8+.2*sin(uTime*1.1+vEP.y*4.));`,
 sergem:`{float q=.5+.5*sin(atan(vEU.y-.5,vEU.x-.5)*9.+vEU.y*40.);diffuseColor.rgb*=.55+.6*q;e=mix(vec3(.45,.75,1.),sh(uTime*.07),.25)*emissiveK*(.45+.6*q);}`});
// ---------------------------------------------------------------- Heavy Meta
// thin cloth lets the sky through: it is as bright below as above
const HU=k=>`normal=normalize(mix(normal,normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz),${k}));`;
const HN='normalize(vON)*(gl_FrontFacing?1.:-1.)',HB='if(!gl_FrontFacing)diffuseColor.rgb*=vec3(.30,.25,.21);',HL=(k,s='0.')=>`{vec3 hn=${HN};
#ifdef USE_NORMALMAP
{vec3 a=dFdx(vViewPosition),b=dFdy(vViewPosition),A=-dFdx(vEP),B=-dFdy(vEP);hn=normalize(hevT(normal,a,b,A,B));hV=normalize(hevT(vViewPosition,a,b,A,B));hS=${s};hF=.26;}
#endif
e=diffuseColor.rgb*hevL(vEP,hn)*emissiveK*${k};}`;
// brushed sheets: the clean grey ones shine, brown and burnt places are dull
const STEEL=`{float sx=max(diffuseColor.r,max(diffuseColor.g,diffuseColor.b)),sn=min(diffuseColor.r,min(diffuseColor.g,diffuseColor.b)),sr=clamp((1.-sn/max(sx,.001))*1.9+smoothstep(.22,.05,sx)*.7,0.,1.);float g=texture2D(uNz,vEU*vec2(1.1,1.3)).r-.5;roughnessFactor=clamp(mix(.41,.76,sr)+g*.22,.24,.9);metalnessFactor=mix(.90,.55,sr);diffuseColor.rgb*=1.10;}`;
N2_GLOW.hevhide=STEEL+HB+HL('.55','.8');N2_GLOW.hevplate=MAR_GRIT('vEU','.20','.0015')+HL('.8');N2_GLOW.hevwhite=HL('.8');N2_GLOW.hevbus=MAR_GRIT('vEP.xy*.9+vEP.z*.7','.5','.002')+HL('1.4');N2_GLOW.hevcloth=`diffuseColor.rgb*=mix(1.,.25,clamp(emissiveK,0.,1.));{float k=step(4.4,vEP.y)*step(vEP.x,.6);normal=normalize(mix(normal,normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz),.7*k));vec2 q=vEP.xz;float w=texture2D(uNz,vec2(q.x*.35,q.y*1.7)).r*.6+texture2D(uNz,q*vec2(1.3,3.1)+.4).r*.4,s=min(abs(fract(q.x/.62)-.5)*2.,1.);diffuseColor.rgb*=mix(1.,(.62+.62*w)*(1.-.25*smoothstep(.95,.99,s))*mix(.72,1.,smoothstep(.0,.25,1.-abs(q.y)/1.08)),k);}`+HL('.45');
const HM=(p,r)=>`{vec2 h=marO(vEU,${p},${r},1.);diffuseColor.a=1.-min(1.,h.x+h.y);if(h.x>.96)discard;}`;
N2_GLOW.hevsail=HM('.030','.0098')+HU('.45')+HL('.9');N2_GLOW.hevmesh=HM('.026','.0086')+`{vec3 hn=normalize(vON);float d=length(vEP-vec3(2.35,1.95,0.));e=diffuseColor.rgb*emissiveK*(vec3(1.,.34,.09)*.85/(d*d*1.6+.22)+hevD(vEP)*3.2+hevP(vEP,hn,vec3(3.9,2.3,vEP.z<0.?-.9:.9),.5)*vec3(.34,.07,1.));}`;
Object.assign(N2_GLOW,{hevled:`e=vEC*emissiveK*(.75+.35*sin(vEP.x*2.2+vEP.y*1.7-uTime*1.6)+uBeat*.6);`,hevlamp:`e=vEC*emissiveK*(vEC.b<.2&&vEP.x<-2.?.35:1.);`,
 hevball:`{vec3 n=${HN};float a=fract(sin(dot(floor(n*9.),vec3(12.9,78.2,37.7)))*43758.5),k=pow(max(0.,sin(a*40.+uTime*2.2)),14.);e=mix(vec3(1.,.50,.20),vec3(1.,.85,.6),fract(a*7.))*emissiveK*(.22+2.4*k);}`});
// ---------------------------------------------------------------- Airpusher
const AIL=k=>`{vec3 hn=${HN};e=diffuseColor.rgb*airL(vEP,hn)*emissiveK*${k};}`;
N2_GLOW.airwood=`{float l=dot(diffuseColor.rgb,vec3(.3,.6,.1)),w=texture2D(uNz,vec2(vEP.x*.16+vEP.z*.5,vEP.y*.62)).r,w2=texture2D(uNz,vec2(vEP.x*.5,vEP.y*1.7+vEP.z)).r;diffuseColor.rgb=mix(l*vec3(1.16,1.,.84),diffuseColor.rgb,.88-.34*smoothstep(.5,.72,w2))*mix(.58,1.12,smoothstep(.32,.68,w*.6+w2*.4));}`+MAR_GRIT('vEU*vec2(4.,1.44)','.34','.0015')+AIL('1.');N2_GLOW.airrope=AIL('1.');N2_GLOW.airpnt=MAR_GRIT('vEU','.30','.0015')+AIL('1.');N2_GLOW.airside=MAR_GRIT('vEU*vec2(5.8,1.45)','.30','.0015')+AIL('1.');
for(const k of['steel','blk','box','cloth','brass','alu','art'])N2_GLOW['air'+k]=(k=='steel'?MAR_GRIT('vEP.xy*.9+vEP.z*.7','.7','.002'):'')+AIL('1.');
N2_GLOW.airbrass+=`e+=step(4.9,vEP.x)*vec3(1.,.55,.02)*emissiveK*.07;`;N2_GLOW.airgril=`{vec2 h=marO(vEU,.0125,.0042,1.);diffuseColor.rgb*=1.-.85*min(1.,h.x+h.y);float g=texture2D(uNz,vEU*.9+vEP.yz*.3).r*.6+texture2D(uNz,vEU*3.1).r*.4;diffuseColor.rgb*=mix(1.5,.45,smoothstep(.40,.62,g));}`+AIL('1.');
N2_GLOW.airtread=`{vec2 h=marO(vEU,.056,.0155,0.);if(h.x>.5)discard;diffuseColor.rgb*=1.-h.y*.8;}`+AIL('1.');
// thin white cloth: brightest where the lamp sits behind it, ribs and folds show against the light
N2_GLOW.airumb=`{float id=floor(vEU.x*32.),r=vEU.y,q8=(fract(vEU.x*32.)-.1)*10.,sc=fract(q8),an=q8*.7854;vec3 c=aU(id);float nt=clamp(emissiveK,0.,1.),h=fract(id*.618+.1);
 float nv=abs(dot(normalize(normal),normalize(vViewPosition)));normal=normalize(mix(normal,normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz),.18));
 float wv=texture2D(uNz,vEP.xy*1.7+vEP.z).r,rb=min(sc,1.-sc)*.7854*max(r,.04),rw=max(fwidth(rb),.004),rib=1.-smoothstep(.003,.003+rw*1.1,rb),pan=sin(3.1416*sc);
 diffuseColor.rgb*=mix(.74,.10,nt)*(.93+.14*wv);
 vec2 d=r*vec2(cos(an),sin(an))-.42*vec2(cos(id*2.4),sin(id*2.4));float hot=exp(-dot(d,d)*(3.2+2.*h)),q=.5+.5*sin(uTime*.6+id*2.1);
 float I=(.27+.95*hot)*(.80+.45*h)*(.45+.55*smoothstep(.2,1.,nv))*mix(1.,.90+.13*pan,smoothstep(.1,.5,r))*(.90+.2*wv)*(1.-.45*rib)*(1.-.35*smoothstep(.93,1.,r));
 e=mix(c,vec3(1.),.62*hot*hot)*emissiveK*I*(.84+.16*q)*(1.+uBeat*.35);}`;
N2_GLOW.airlamp=`diffuseColor.rgb=mix(vec3(.34,.31,.26),diffuseColor.rgb*.4,clamp(emissiveK,0.,1.));e=vEC*emissiveK*(.86+.14*sin(uTime*7.+vEP.x*9.+vEP.z*5.)*step(3.3,vEP.y));`;N2_GLOW.airbulb=`diffuseColor.rgb=mix(vec3(.62,.58,.50),diffuseColor.rgb*.5,clamp(emissiveK,0.,1.));e=vEC*emissiveK*(1.+1.4*step(4.6,vEP.x));`;
N2_GLOW.airled=`diffuseColor.rgb=mix(vec3(.42,.40,.36),diffuseColor.rgb*.3,clamp(emissiveK,0.,1.));e=vec3(1.,.30,.03)*emissiveK*(.75+.25*sin(vEP.y*5.-uTime*2.4)+uBeat*.4);`;
// the balloon: white coated cloth in long gores, seams, faint stains; at night two big lamps low inside it, and the badge thrown on its left side
N2_GLOW.airfab=`{float t=vEU.x,a=vEU.y,R=length(vEP.zy-vec2(0.,6.96+(vEP.x+10.22)*.0274));vec2 fw=vec2(length(vec2(dFdx(t),dFdy(t)))*16.8,0.);float av=abs(fract(a*12.+.5)-.5)/12.*6.2832*max(R,.05);fw.y=max(length(vec2(dFdx(vEP.x),dFdy(vEP.x))),length(dFdx(vEP.zy))+length(dFdy(vEP.zy)))*.7;
 float rg=9.;rg=min(rg,abs(t-.155));rg=min(rg,abs(t-.29));rg=min(rg,abs(t-.43));rg=min(rg,abs(t-.565));rg=min(rg,abs(t-.70));rg=min(rg,abs(t-.845));rg*=16.8;
 float se=max(1.-smoothstep(.006,.006+fw.y*1.2+.006,av)*step(0.,av),1.-smoothstep(.006,.006+fw.y*1.2+.006,rg))*(1./(1.+fw.y*26.));
 float sR=smoothstep(.15,1.5,R);
 float n1=texture2D(uNz,vec2(vEP.x*.11,a*2.3)).r,n2=texture2D(uNz,vec2(vEP.x*.37+.3,a*7.1)).r,n3=texture2D(uNz,vec2(vEP.x*1.9,a*3.)).r,st=(n1*.5+n2*.35+n3*.15-.5)*2.;
 float pu=(texture2D(uNz,vec2(vEP.x*3.1,a*1.3)).r-.5)*exp(-av*5.)*(1.-smoothstep(.02,.06,fw.y)); // little puckers along the long seams
 float nt=clamp(emissiveK,0.,1.),lo=smoothstep(8.6,5.0,vEP.y);
 diffuseColor.rgb=vec3(.66,.64,.605)*vEC*(1.+st*.10)*(1.-se*.30*sR)*(1.+pu*.30);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.50,.43,.34),smoothstep(.05,.5,st)*.12+lo*.06);
 {vec3 ux=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz);normal=normalize(normal+ux*st*.05+normalize(dFdx(-vViewPosition)+1e-6)*pu*.22);}
 vec3 c=aB(t);float l1=1./(dot(vEP-vec3(-1.35,5.55,0.),vEP-vec3(-1.35,5.55,0.))*.26+.16),l2=1./(dot(vEP-vec3(.95,5.70,0.),vEP-vec3(.95,5.70,0.))*.26+.16),l=l1+l2*.8;
 float I=.30+.17*max(0.,l-.22)*(.66+.68*n2);vec3 w=mix(c,min(vec3(1.),c+vec3(.10,.42,.18)*(c.b>.5?1.:.35)),clamp(l*.42-.16,0.,1.));w=mix(w,vec3(1.),clamp(l*.16-.30,0.,.45));
 {float cl=texture2D(uNz,vEP.xy*vec2(.10,.17)+.2).r*.6+texture2D(uNz,vEP.xy*.41).r*.4;vec2 h1=(vEP.xy-vec2(-4.5,5.75))/vec2(1.7,.9),h2=(vEP.xy-vec2(-1.35,6.0))/vec2(1.0,1.15);float hs=(exp(-dot(h1,h1))+.8*exp(-dot(h2,h2)))*smoothstep(.22,.70,cl)*smoothstep(.5,1.3,abs(vEP.z));w=mix(w,min(vec3(1.),c+(c.b>.5?vec3(.0,.62,.05):vec3(.12,.30,.06))),clamp(hs*1.5,0.,1.));I+=hs*.55;}
 e=w*I*(1.+st*.16)*(1.-se*.40*sR)*(1.+pu*.55)*emissiveK*(1.+uBeat*.10);
 if(vEP.z<0.){vec2 q=vec2(-(vEP.x-.45),vEP.y-6.95)/1.4;q=vec2(q.x*.966-q.y*.259,-(q.x*.259+q.y*.966));if(max(abs(q.x),abs(q.y))<1.){float g=smoothstep(.0,1.,texture2D(map,q*.5+.5).r),on=smoothstep(.15,.45,sin(uTime*.19+1.2))*1.*step(vEP.z,-.9);e=mix(e,vec3(1.,.97,1.)*emissiveK*.9,g*on*.92*smoothstep(.35,1.,nt));}}
 diffuseColor.rgb*=1.-.97*nt;roughnessFactor=mix(roughnessFactor,1.,nt);}`;
// ---------------------------------------------------------------- Nautilus
const NAU_GRIT=`{vec2 g=vEU*1.6;float a=texture2D(uNz,g*3.7).r,b=texture2D(uNz,mat2(.8,.6,-.6,.8)*g*11.).r,c=texture2D(uNz,mat2(.6,.8,-.8,.6)*g*29.).r,k=(texture2D(uNz,g*vec2(1.3,1.9)+a*.06).r*.5+texture2D(uNz,g*5.3+vec2(a,b)*.11).r*.5-.5)*2.+(c-.5)*.12,top=smoothstep(.35,.85,normalize(vON).y);diffuseColor.rgb*=clamp(1.+k*.17,.5,1.5);
 // the upper half is dusty: a pale even film, a little thinner where people brushed past
 {float up=smoothstep(.93,1.05,vEP.y),w=texture2D(uNz,vEP.xy*vec2(.9,1.3)+vEP.z*.2).r*.5+a*.5,d=mix(.05,.33,up)*(.55+.9*w);float L=dot(diffuseColor.rgb,vec3(.3,.6,.1));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.37,.34,.30)*(.42+1.5*L),d);roughnessFactor=clamp(roughnessFactor+d*.35,.28,.95);metalnessFactor*=1.-d*.6;}
 // dust lies on what faces the sky and dulls it
 roughnessFactor=clamp(roughnessFactor+k*.20+top*.36,.28,.95);metalnessFactor*=1.-.55*top;}`;
const NAU_ROOM=(s)=>`vec3 vd;{vec3 a=dFdx(vViewPosition),b=dFdy(vViewPosition),A=-dFdx(vEP),B=-dFdy(vEP);vd=hevT(vViewPosition,a,b,A,B);}
 vec2 rp=vEP.xy-vd.xy/max(.12,abs(vd.z))*(rp_far)*${s}-vec2(.04,.86);float rr=length(rp),nt2=clamp(emissiveK,0.,1.);
 vec3 s1=vec3(rp-vec2(.68,.30),0.),s2=vec3(rp-vec2(-.68,.30),0.),s3=vec3(rp-vec2(0.,.80),0.);float wl=1./(1.+dot(s1,s1)*16.)+1./(1.+dot(s2,s2)*16.)+1./(1.+dot(s3,s3)*14.),co=exp(-dot(s1,s1)*420.)+exp(-dot(s2,s2)*420.)+exp(-dot(s3,s3)*420.);
 float rib=.62+.38*smoothstep(.08,.20,abs(fract(rp.x*3.2)-.5)),dr=smoothstep(.62,.60,rr),rg=smoothstep(.03,.015,abs(rr-.40)),gl=smoothstep(.375,.365,rr),fl=smoothstep(-.50,-.52,rp.y);
 vec3 rc=vec3(1.,.34,.055)*(.012+.42*wl*wl)*mix(rib,.35,dr);rc=mix(rc,vec3(.17,.0,1.)*.025+vec3(1.,.4,.1)*.03,gl);rc+=vec3(1.,.5,.12)*rg*.16*(1.+wl);rc=mix(rc,vec3(.9,.05,.02)*(.10+.12*wl)+vec3(.12,.05,.01),fl);rc+=vec3(1.,.62,.2)*co*1.5;`.replace('rp_far','2.2');
const NL=(k,sh='.5')=>`{vec3 hn=${HN};
#ifdef USE_NORMALMAP
{vec3 a=dFdx(vViewPosition),b=dFdy(vViewPosition),A=-dFdx(vEP),B=-dFdy(vEP);hn=normalize(hevT(normal,a,b,A,B));hV=normalize(hevT(vViewPosition,a,b,A,B));hS=${sh};hF=.55;}
#endif
e=diffuseColor.rgb*nauL(vEP,hn)*emissiveK*${k};}`;
Object.assign(N2_GLOW,{nauhull:NAU_GRIT+NL('1.'),nauteal:NAU_GRIT+NL('1.'),nauriv:NL('1.'),naudark:NL('(vEP.y>2.3?.55:1.6)'),naubrass:NL('(vEP.y>2.3?.6:1.)'),naucanv:NL('.5')+'diffuseColor.rgb*=1.-.80*clamp(emissiveK,0.,1.);',nauwood:NL('1.'),
 nauiris:`{vec2 q=vec2(vEU.x,1.-vEU.y);float r=length(q);if(r>1.)discard;float a=mix(.16,.60,smoothstep(-.75,.75,sin(uTime*.27))),ph=atan(q.y,q.x),nt=clamp(emissiveK,0.,1.);
 float b=(ph-acos(clamp(a/max(r,a),0.,1.)))*1.909859,u=fract(b),id=mod(floor(b),12.),w=max(fwidth(q.x)+fwidth(q.y),.002);
 float in_=1.-smoothstep(a-w,a+w,r),sea=smoothstep(0.,.05+w*2.,u)*mix(.52,1.,smoothstep(0.,.42,u)),br=texture2D(uNz,vec2(u*.35+id*.13,r*2.4)).r;
 vec3 bc=diffuseColor.rgb*sea*(.80+.40*br)*(.92+.16*fract(id*.618));
 // the room behind the opening, seen in depth: lamps on the ribs, the other door, red cushions
 ${NAU_ROOM('1.')}vec3 room=rc*mix(.10,.0,nt);
 diffuseColor.rgb=mix(bc,room,in_);roughnessFactor=mix(clamp(.24+br*.30,.2,.6),.08,in_);metalnessFactor=mix(.85,.1,in_);normal=normalize(mix(normal+(1.-in_)*.10*(u-.5)*normalize(vec3(-q.y,q.x,.001)),normal,in_));
 vec3 hn=${HN};e=(in_*rc+(1.-in_)*bc*(nauL(vEP,hn)+vec3(1.,.40,.08)*exp(-(r-a)*9.)*.35))*emissiveK;}`,
 naupane:`{${NAU_ROOM('1.')}diffuseColor.rgb=mix(vec3(.010,.011,.013)+rc*.10,vec3(.004),nt2);e=rc*emissiveK;}`,
 naulens:`diffuseColor.rgb=mix(vec3(.80,.80,.76)*min(vec3(1.),vEC*1.05),diffuseColor.rgb*.30,clamp(emissiveK,0.,1.));e=vEC*emissiveK*(vEP.y>2.95&&vEP.x>1.2?1.5:vEC.b<.68?.09:vEP.y>2.2?.34:.5);`,
 naulamp:`e=vEC*emissiveK;`,
 nauled:`{float nt=clamp(emissiveK,0.,1.);bool rd=vEC.r>.7&&vEC.b<.4,bl=vEP.y<1.1;vec3 c=rd?vec3(1.,.02,.01):bl?nauZ(vEP.x>0.?0.:1.):vEU.x>1.5?nauZ(3.):vec3(.55,.66,1.);float a=rd?.8:bl?.34+.12*sin(vEP.x*2.6+uTime*1.3)+.16*uBeat:vEU.x>1.5?.55:.62;
 diffuseColor.rgb=mix(rd?vec3(.42,.02,.015):bl?vec3(.105,.088,.078):vec3(.20,.23,.25),vec3(.02),nt);roughnessFactor=.9;metalnessFactor=0.;e=c*a*emissiveK;}`});
// light of the ropes on a surface: baked amount, colour by place, and the dents of the sheet catching it
const GL=(k,s='.5')=>`{float ga=0.;
#ifdef USE_COLOR_ALPHA
ga=vColor.a;ga=ga/(1.02-ga);
#endif
float rl=1.;
#ifdef USE_NORMALMAP
{vec3 a=dFdx(vViewPosition),b=dFdy(vViewPosition),A=-dFdx(vEP),B=-dFdy(vEP);vec3 hn=normalize(hevT(normal,a,b,A,B)),g0=normalize(vON)*(gl_FrontFacing?1.:-1.),d=hn-g0;rl=clamp(1.+(d.y*.9+d.x*sign(-vEP.x+2.)*.5)*${s}*2.,.35,1.9);}
#endif
e=mix(diffuseColor.rgb,vec3(dot(diffuseColor.rgb,vec3(.34,.5,.16)))*vec3(1.05,1.05,1.),.72)*gonH(gonC(vEP),ga)*ga*rl*(.9+.3*uBeat)*emissiveK*${k};}`;
// tread rubber: black, dull where it is rubbed, playa dust only in the grooves and on what faces the sky
const GON_RUB=`{float g1=texture2D(uNz,vEP.xz*.55+vEP.y*.4).r,g2=texture2D(uNz,vEU*vec2(1.3,2.9)).r,up=(vON.y*(gl_FrontFacing?1.:-1.));float l=dot(diffuseColor.rgb,vec3(.33));diffuseColor.rgb=mix(vec3(l)*vec3(1.,.985,.97),vec3(.30,.265,.22),smoothstep(.35,.95,up+(g1-.5)*1.5)*(.25+.55*g2)*.13);roughnessFactor=clamp(.74+(g2-.5)*.4,.5,.95);}`;
Object.assign(N2_GLOW,{gonrust:'if(!gl_FrontFacing&&vEP.x>4.6)diffuseColor.rgb*=vec3(.34,.29,.27);roughnessFactor=clamp(roughnessFactor-.10+(texture2D(uNz,vEU*3.1).r-.5)*.5,.30,.9);'+GL('4.6'),gonleafrust:GL('4.5'),gontyre:GON_RUB+GL('115.','.8'),gonpanpaint:GL('2.5'),gonpaint:GL('2.5'),gonsteel:GL('3.'),gondark:'if(vEP.x>7.3&&length(vEP.yz-vec2(3.66,0.))<.25){diffuseColor.rgb*=.12;roughnessFactor=1.;}'+GL('6.'),
 gonmesh:`{vec2 h=marO(vEP.xy,.021,.0062,1.);diffuseColor.a=1.-min(1.,h.x+h.y);if(h.x>.96)discard;}`+GL('4.'),
 gonled:`{vec3 c=gonC(vEP);float a=.85+.25*sin(vEP.x*1.7+vEP.y*2.3-uTime*1.5)+.45*uBeat;c+=vec3(.30,.10,.0)*smoothstep(4.8,5.1,vEP.x)*step(.9,c.b)*step(1.6,vEP.y);e=(c*1.15+vec3(.09,.10,.13)*(1.-.8*step(.9,c.r)))*emissiveK*a;diffuseColor.rgb*=1.-.6*clamp(emissiveK,0.,1.);}`,
 gonlamp:`e=vEC*emissiveK;`,
 // gauze over wire: crumpled, thin enough for the light inside to show, brightest where one looks straight at it
 gonclaw:`{vec2 g=vEU*vec2(2.1,1.);float n1=texture2D(uNz,g*vec2(.55,.8)).r,n2=texture2D(uNz,g*vec2(1.7,2.3)+.37).r,n3=texture2D(uNz,g*vec2(5.,6.)+.11).r,n=n1*.45+n2*.38+n3*.17;
 vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),r1=cross(sy,normal),r2=cross(normal,sx);float dt=dot(sx,r1)*(gl_FrontFacing?1.:-1.),nw=1.-smoothstep(.01,.05,max(length(dFdx(g)),length(dFdy(g))));normal=normalize(abs(dt)*normal-sign(dt)*(dFdx(n)*r1+dFdy(n)*r2)*.06*nw);
 float fc=abs(dot(normalize(vViewPosition),normalize(normal))),tip=smoothstep(.42,.08,vEP.y);diffuseColor.rgb*=(.96+.30*(n-.5))*(.93+.07*smoothstep(.0,.35,abs(fract(vEU.x*9.)-.5)))*mix(1.,.88,tip);roughnessFactor=.62;
 vec3 c=gonC(vEP);c=mix(c,vec3(.30,.75,1.),.45*step(c.r,.5));e=c*emissiveK*(.16+1.15*fc*fc*fc)*(1.+.9*(n-.5))*(1.-.5*tip)*(.9+.3*uBeat);diffuseColor.rgb*=1.-.5*clamp(emissiveK,0.,1.);}`});
const TL=(k,a='')=>`{${a}float ga=0.;
#ifdef USE_COLOR_ALPHA
ga=vColor.a;ga=ga/(1.02-ga);
#endif
if(emissiveK>.002){vec4 w=titW();vec3 q=titP(vEP,w)*.75+titE(vEP,w,.6,0.)*.35,sd=normalize(vON)*(gl_FrontFacing?1.:-1.);e=diffuseColor.rgb*(q*ga*${k}*(1.-.65*step(8.4,abs(vEP.x)))+titS(vEP,w)*(.30+.55*max(0.,sd.y)+.35*max(0.,sd.z))*(.8+.4*uBeat))*emissiveK;e=titV(e,1.25);diffuseColor.rgb*=1.-.86*clamp(emissiveK*1.3,0.,1.);}}`;
// playa dust and rain runs on white paint
const TIW=`{float a=texture2D(uNz,vEP.xz*.31+vEP.y*.27).r,b=texture2D(uNz,vec2((vEP.x+vEP.z)*1.7,vEP.y*.16)).r;diffuseColor.rgb*=mix(vec3(1.),vec3(.80,.72,.60),clamp((a*.6+b*.8-.46)*1.2+.45*smoothstep(1.7,.2,vEP.y)*(.4+a),0.,.85));roughnessFactor=clamp(roughnessFactor+(a-.5)*.25,.25,.9);}`;
Object.assign(N2_GLOW,{titpanel:TIW+`{vec2 q=vEU/.0625,s=vec2(1.,1.7320508),a=mod(q,s)-.5*s,b=mod(q+.5*s,s)-.5*s;float d=min(length(a),length(b)),f=max(length(dFdx(q)),length(dFdy(q))),k=smoothstep(.30,.95,f),o=1.-smoothstep(.27-f*.4,.33+f*.4,d);diffuseColor.rgb*=mix(1.-.13*o,.96,k);
 if(emissiveK>.002){vec4 w=titW();vec3 c=titP(vEP,w);e=titV(c,1.42)*mix(.30+2.1*o,1.,k)*emissiveK;}diffuseColor.rgb*=1.-.93*clamp(emissiveK*2.5,0.,1.);}`,
 titled:`{vec4 w=titW();e=titV(titE(vEP,w,1.-vEU.y,vEU.x),1.32)*emissiveK*(.92+.25*uBeat);diffuseColor.rgb*=1.-.6*clamp(emissiveK,0.,1.);}`,
 titlamp:`e=vEC*emissiveK*(.85+.4*uBeat);`,titsign:`e=vec3(.03,.10,1.)*emissiveK;`,tittube:TIW+TL('.28'),titwhite:TIW+TL('.24'),titblk:`if(vON.z>.6&&abs(vEP.x)>8.5&&vEP.y<4.4&&vEP.y>1.8){vec2 q=vec2(vEP.x*1.06,vEP.y)/.026,s=vec2(1.,1.7320508),a=mod(q,s)-.5*s,b=mod(q+.5*s,s)-.5*s;float d=min(length(a),length(b)),f=max(length(dFdx(q)),length(dFdy(q))),o=1.-smoothstep(.30-f*.4,.36+f*.4,d);diffuseColor.rgb*=mix(mix(1.25,.18,o),.80,smoothstep(.35,1.,f));}`+TL('1.'),titsail:TL('1.4'),titice:TL('1.'),titdeck:TL('.8'),titsteel:TL('1.'),titred:TL('1.')});
// light of the ribs and lines on whatever stands near them, kept in the vertex colour's alpha
const JL=(k,a='')=>`{${a}float ga=0.;
#ifdef USE_COLOR_ALPHA
ga=vColor.a;ga=ga/(1.02-ga);
#endif
if(emissiveK>.002){vec4 w=jW();if(jI(vEP)>.5){e=diffuseColor.rgb*jK(vEP,normalize(vON))*emissiveK;diffuseColor.rgb*=1.-.995*clamp(emissiveK*1.5,0.,1.);metalnessFactor=mix(metalnessFactor,1.,clamp(emissiveK*1.5,0.,1.));}else e=diffuseColor.rgb*jR(vEP,w)*ga*${k}*emissiveK*(.85+.35*uBeat);${a.includes('/*r*/')?'float R_=smoothstep(-17.6,-16.9,vEP.x)*smoothstep(-6.,-8.,vEP.x)*step(5.2,vEP.y)*step(abs(vEP.z),3.05);if(R_>0.){vec2 g=vec2(vEP.z,vEP.y)*2.6,c_=fract(g)-.5;float h=jH(floor(g)+floor(uTime*.8));e+=(vec3(.0045,.0,.0002)+vec3(1.,.015,.01)*.16*smoothstep(.14,.04,length(c_))*step(.80,h))*R_*(.4+w.y)*emissiveK;}':''}}}`;
const JD=`float jx=max(length(dFdx(vEP)),length(dFdy(vEP)));vec2 jq=jP(vEP);float jn=texture2D(uNz,vec2(vEP.x*.11,vEP.y*.13+vEP.z*.07)).r,jm=texture2D(uNz,vec2(vEP.x*.9,vEP.y*.07+.3)).r,jk=texture2D(uNz,vEP.xy*.031+vEP.z*.02).r;`;
Object.assign(N2_GLOW,{jethull:`{${JD}vec3 E=vec3(0.),n=normalize(vON);float X=jq.x,Z=jq.y,L=0.,sd=smoothstep(.25,.5,abs(n.z));
 float gr=smoothstep(3.42+jx,3.42-jx,Z)*step(X,1.65);vec3 c=diffuseColor.rgb*mix(vec3(1.),vec3(.50,.525,.52),gr);
 // sheets: joints around the body every few metres, laps along it, each sheet a slightly different white
 float fx=(X+36.32)/5.08,ix=floor(fx),dx=(fract(fx+.5)-.5)*5.08;float lz=9.;for(int i=0;i<7;i++){float z=i==0?2.55:i==1?3.42:i==2?4.55:i==3?7.48:i==4?8.35:i==5?9.15:5.12;lz=min(lz,abs(Z-z));}
 float iz=Z<2.55?0.:Z<4.55?1.:Z<7.48?2.:Z<8.35?3.:4.;c*=.935+.105*jH(vec2(ix,iz+vEP.z*0.+(vEP.z>0.?9.:0.)));
 if(X<1.6){L+=.62*jLn(dx,.009,jx)+.50*jLn(lz,.008,jx);
  if(jx<.012){vec2 r=vec2(mod(X,.0762)-.0381,lz-.045);float rv=1.-smoothstep(.007,.007+jx,length(r)),s2=1.-smoothstep(.007,.007+jx,length(vec2(abs(dx)-.05,mod(Z,.0762)-.0381)));L+=(rv+s2)*.42*smoothstep(.012,.004,jx);}
  // the riveted band under the windows
  float bd=smoothstep(5.27,5.29,Z)*smoothstep(5.60,5.58,Z)*sd;c*=1.-.045*bd;if(jx<.02){vec2 r=abs(mod(vec2(X,Z),vec2(.127,.068))-vec2(.0635,.034));L+=bd*.30*(1.-smoothstep(.009,.009+jx,length(r)))*smoothstep(.02,.006,jx);}
  L+=.80*sd*(jLn(Z-6.47,.012,jx)+jLn(Z-5.585,.012,jx));
  for(int i=0;i<2;i++){vec2 d=vec2(X+(i==0?7.375:16.70),Z-6.015);float b=jBx(d,vec2(.53,1.055),.17);L+=sd*(1.25*jLn(b,.022,jx)+.40*jLn(b-.07,.009,jx));vec2 wq=d-vec2(i==0?-.245:-.06,.02);float wd=jBx(wq,vec2(.142,.197),.10);float in_=smoothstep(jx,-jx,wd)*sd;c=mix(c,vec3(.035,.04,.045),in_);L+=sd*.35*jLn(wd-.02,.01,jx)+sd*.6*jLn(jBx(d-vec2(-.33,-.32),vec2(.10,.035),.02),.006,jx);if(emissiveK>.002){vec4 w=jW();E+=in_*((w.x+w.z)*vec3(1.,.04,.02)*.7+(w.y+w.w)*jR(vEP,w)*.8)*emissiveK;}}
  // edge of the wing's fairing, and the old one behind it
  L+=sd*.42*(jLn(jSg(jq,vec2(-14.55,3.42),vec2(-18.55,5.18)),.007,jx)+jLn(jSg(jq,vec2(-18.55,5.18),vec2(-27.4,5.22)),.006,jx)+jLn(jSg(jq,vec2(-34.8,5.33),vec2(-37.2,4.30)),.007,jx)+jLn(jSg(jq,vec2(-37.2,4.30),vec2(-38.15,3.57)),.007,jx)+jLn(jSg(jq,vec2(-29.6,5.2),vec2(-34.8,5.33)),.006,jx));}
 // yellowed paint on top, rain streaks, dust and grease below
 float up=smoothstep(7.2,8.6,Z),st=smoothstep(.40,.72,jk*.75+jm*.35)*up;c*=mix(vec3(1.),vec3(1.,.955,.83),clamp(st*1.2+.10*up,0.,1.));
 float sk=smoothstep(.52,.80,jm)*smoothstep(.35,.62,jn);{float s5=texture2D(uNz,vec2(vEP.x*.55,vEP.y*.025+.7)).r,s6=texture2D(uNz,vec2(vEP.x*2.3+.4,vEP.y*.05)).r;float s7=smoothstep(.54,.78,s5*.62+s6*.42)*sd*smoothstep(9.2,6.4,Z)*smoothstep(1.8,3.2,Z);c*=mix(vec3(1.),vec3(.80,.755,.67),.62*s7);c*=mix(vec3(1.),vec3(.90,.86,.78),.5*smoothstep(.50,.72,jk));}c*=1.-.12*sk*sd*smoothstep(8.8,6.,Z);c*=mix(vec3(1.),vec3(.86,.78,.66),(.18+.50*jn)*smoothstep(4.6,2.2,Z));c*=1.-.10*smoothstep(.55,.85,jn);
 c*=1.-clamp(L,0.,.92)*.72;diffuseColor.rgb=c;roughnessFactor=clamp(.40+(jn-.5)*.30+.18*st+.15*gr,.28,.9);
 if(emissiveK>.002){vec4 w=jW();float b=pow(clamp(abs(n.z)*1.05,0.,1.),.8);E+=c*(jA(vEP,w)*b*.60+jB(vEP,n,w)*.62)*emissiveK;float dk=clamp(emissiveK,0.,1.)*(w.x+w.z);diffuseColor.rgb*=1.-.95*dk-.18*(w.y+w.w)*clamp(emissiveK,0.,1.);metalnessFactor=mix(metalnessFactor,1.,dk*.8);}e=E;}`,
 jetgrey:`{${JD}float s=jLn((fract(vEP.x/1.9)-.5)*1.9,.006,jx)*.5+jLn((fract(vEP.z/2.35)-.5)*2.35,.006,jx)*.4;if(abs(vEP.z)<1.6)s=0.;diffuseColor.rgb*=(1.-.5*s)*(1.-.22*smoothstep(.45,.8,jn));diffuseColor.rgb*=mix(vec3(1.),vec3(.90,.82,.68),.35*jm);if(emissiveK>.002){vec4 w=jW();float ud=max(0.,-normalize(vON).y);e=diffuseColor.rgb*(jA(vEP,w)*mix(.45,.22,ud)+(w.x+w.z)*vec3(1.,.34,.0)*.13*ud+w.y*vec3(.0,.03,.25)+w.w*vec3(.16,.04,.0))*emissiveK;diffuseColor.rgb*=1.-(.90*(w.x+w.z)+.3*(w.y+w.w))*clamp(emissiveK,0.,1.);}}`,
 jetalu:`{${JD}diffuseColor.rgb*=.86+.28*jm;roughnessFactor=clamp(.34+.30*jn+.12*jm,.25,.75);float s=jLn((fract(vEP.z/1.7)-.5)*1.7,.006,jx);diffuseColor.rgb*=1.-.45*s;if(emissiveK>.002){vec4 w=jW();float ud=max(0.,-normalize(vON).y),dk=clamp(emissiveK,0.,1.)*(w.x+w.z);e=(jA(vEP,w)*mix(.30,.12,ud)+(w.x+w.z)*vec3(1.,.34,.0)*.12*ud)*emissiveK;diffuseColor.rgb*=1.-.88*dk;}}`,
 jetcarp:`{vec2 q=vEU*2.4;float f=max(length(dFdx(q)),length(dFdy(q)));vec2 i=floor(q/1.6),c=(fract(q/1.6)-.5)*1.6;float h=mod(i.x+i.y*2.,4.),n=texture2D(uNz,q*.6).r,L=0.;vec3 k=vec3(.012,.040,.30)*(.78+.44*n);
  if(h<.5||h>1.5&&h<2.5){float r=length(c);float d=(fract(r/.09)-.5)*.09,a=atan(c.y,c.x)*max(1.,floor(r/.09))*2.4;L=.55*jLn(d,.007,f)*step(r,.72)*mix(smoothstep(-.2,.3,sin(a)),.5,smoothstep(.01,.03,f));}
  else if(h<1.5){vec2 p=vec2(abs(c.x),c.y);float b=min(min(jSg(p,vec2(0.,.52),vec2(0.,-.46))-.045,jSg(p,vec2(0.,.10),vec2(.50,-.16))-.035),jSg(p,vec2(0.,-.38),vec2(.19,-.50))-.022);L=.9*jLn(b,.008,f);}
  else{float r=length(c*vec2(1.,1.25));L=jLn(r-.36,.016,f)+step(r,.33)*(jLn((fract(c.y/.075)-.5)*.075,.012,f)*.9*step(.10,abs(c.y)));L=max(L,step(r,.33)*jLn(abs(abs(c.x)-.10)+abs(c.y)-.10,.016,f));}
  k=mix(k,vec3(.55,.60,.68),clamp(L,0.,1.));diffuseColor.rgb=k*(.45+.55*vEC.r);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.30,.26,.20),.16*n);if(emissiveK>.002){vec4 w=jW();e=diffuseColor.rgb*jR(vEP,w)*.10*emissiveK;}}`,
 jetwin:`{float i=floor(vEU.x*1.97),h=jH(vec2(i,vEP.z>0.?1.:2.));if(emissiveK>.002){vec4 w=jW();vec3 m=h<.34?vec3(.26,.03,1.):h<.62?vec3(.0,.30,.85):h<.82?vec3(.0,.62,.22):vec3(.85,.03,.40);float k=.55+.45*sin(uTime*(.5+h)+h*40.);e=(w.x*vec3(1.,.03,.03)*(.5+.7*h)+w.z*vec3(1.,.10,.02)*(.5+.7*h)+w.y*m*(.4+.6*k)+w.w*mix(vec3(1.,.06,.45),vec3(.55,.05,1.),step(.6,h))*(.45+.5*k))*emissiveK*.75*(.8+.4*uBeat);diffuseColor.rgb*=1.-.7*clamp(emissiveK,0.,1.);}}`,
 jetled:`{diffuseColor.rgb=vec3(.62,.62,.60);if(emissiveK>.002){vec4 w=jW();float f=length(dFdx(vEP))+length(dFdy(vEP));e=jC(vEP.x,w)*2.4*(w.y+w.w+.35*(w.x+w.z))*(1.+.25*uBeat)*emissiveK*clamp(1.+f*4.,1.,2.);diffuseColor.rgb*=.2;}}`,
 jetrib:`{diffuseColor.rgb=vec3(.60,.60,.55);if(emissiveK>.002){vec4 w=jW();float x=vEU.y*7.,i=floor(x),f=fwidth(x),d=mix(smoothstep(.5,.2,abs(fract(x)-.5)),.55,smoothstep(.4,1.2,f)),h=jH(vec2(i,floor(vEU.x*2.+uTime*.7)));vec3 dots=h<.46?vec3(.01,1.,.16):h<.60?vec3(.45,.62,.9):h<.68?vec3(1.,.72,.30):vec3(1.,.02,.02);float run=.45+.55*pow(.5+.5*sin(vEU.x*2.4+uTime*2.2),2.);e=(jR(vEP,w)*(w.x+w.z+w.w)+w.y*mix(dots,vec3(.0,.12,1.)*1.3,step(0.,vEP.x)))*mix(d,1.,step(0.,vEP.x))*run*emissiveK*2.2*(.85+.4*uBeat);diffuseColor.rgb*=.2;}}`,
 jetprim:JL('1.',`float a_=texture2D(uNz,vEP.xz*.7+vEP.y*.5).r;diffuseColor.rgb*=.80+.42*a_;roughnessFactor=.62;`),jetpaint:JL('1.',`float a_=texture2D(uNz,vEP.xz*.5+vEP.y*.37).r,b_=texture2D(uNz,vec2((vEP.x+vEP.z)*2.1,vEP.y*.21)).r;diffuseColor.rgb*=mix(vec3(1.),vec3(.80,.72,.60),clamp((a_*.6+b_*.8-.52)*1.1+.35*smoothstep(1.4,.1,vEP.y),0.,.8));`),
 jetsteel:JL('.9',`float a_=texture2D(uNz,vEP.xz*.9+vEP.y*.8).r;diffuseColor.rgb*=.74+.5*a_;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.40,.34,.26),.30*smoothstep(1.5,.1,vEP.y)*(.4+a_));`),jetblk:JL('1.','/*r*/'),jetfloor:JL('.9','/*r*/'),jetcock:JL('.2',`float a_=texture2D(uNz,vEP.xz*1.9+vEP.y*1.3).r;diffuseColor.rgb*=(.86+.28*a_)*mix(1.,.20,clamp(emissiveK,0.,1.));`),
 jetgril:`{vec2 q=vec2((abs(vON.x)>.6?vEP.z:vEP.x),vEP.y)/.016,s=vec2(1.,1.7320508),a=mod(q,s)-.5*s,b=mod(q+.5*s,s)-.5*s;float d=min(length(a),length(b)),f=max(length(dFdx(q)),length(dFdy(q))),o=1.-smoothstep(.28-f*.4,.36+f*.4,d);diffuseColor.rgb*=mix(mix(1.5,.25,o),.95,smoothstep(.35,1.,f));}`+JL('1.'),
 jetyel:`{float a=texture2D(uNz,vEP.xy*.9+vEP.z*.7).r,b=texture2D(uNz,vEP.xy*3.1+vEP.z*2.3).r,c=smoothstep(.70,.80,b)*smoothstep(.56,.70,a);diffuseColor.rgb*=.84+.28*a;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.16,.09,.05)*vEC.r*1.6,c*.8);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.44,.38,.30),.20*smoothstep(1.4,.3,vEP.y)*a*1.6);roughnessFactor=clamp(.42+.35*a+.2*c,.3,.95);}`,
 jetlamp:`if(jI(vEP)>.5){diffuseColor.rgb=vec3(.72,.71,.66);e=vec3(1.,.66,.34)*.055*emissiveK;diffuseColor.rgb*=1.-.9*clamp(emissiveK,0.,1.);}else e=vec3(1.,.86,.62)*emissiveK;`});
export const N2_EMIT={rbwcloth:1,rbwcloud:1,rbwled:1,rbwlamp:1,rbwamb:1,jethull:1,jetgrey:1,jetalu:1,jetcarp:1,jetwin:1,jetled:1,jetrib:1,jetprim:1,jetpaint:1,jetsteel:1,jetblk:1,jetfloor:1,jetcock:1,jetgril:1,jetlamp:1,titpanel:1,tittube:1,titled:1,titwhite:1,titblk:1,titsail:1,titice:1,titdeck:1,titsteel:1,titred:1,titlamp:1,titsign:1,gonrust:1,gonleafrust:1,gontyre:1,gonpanpaint:1,gonpaint:1,gonsteel:1,gondark:1,gonmesh:1,gonled:1,gonlamp:1,gonclaw:1,nauhull:1,nauteal:1,nauriv:1,naudark:1,naubrass:1,naucanv:1,nauwood:1,nauiris:1,naupane:1,naulens:1,naulamp:1,nauled:1,airwood:1,airrope:1,airpnt:1,airside:1,airart:1,airfab:1,airumb:1,airsteel:1,airblk:1,airbox:1,airgril:1,airtread:1,airbrass:1,airalu:1,aircloth:1,airlamp:1,airled:1,airbulb:1,hevhide:1,hevplate:1,hevwhite:1,hevbus:1,hevcloth:1,hevsail:1,hevmesh:1,hevled:1,hevlamp:1,hevball:1,walbody:1,walblue:1,walalu:1,walled:1,wallamp:1,walamb:1,rhiled:1,rhilamp:1,marhide:1,marface:1,marfib:1,marrust:1,marlamp:1,marred:1,cupwire:1,serpoly:1,serslit:1,serlens:1,serblk:1,serblks:1,sersil:1,sersils:1,sereye:1,serext:1,sergem:1};
export const N2_DUST={rbwcloth:.13,rbwcloud:.16,rbwhem:.20,rbwblk:.05,rbwled:0,rbwlamp:.08,rbwamb:.12,rbwply:.34,rbwcush:.30,rbwpaint:.42,rbwrub:.36,jethull:.10,jetgrey:.16,jetpaint:.14,jetprim:.14,jetalu:.14,jetsteel:.30,jetblk:.22,jetgril:.22,jetglass:.14,jetwin:.10,jetrub:.55,jetyel:.16,jetled:.05,jetrib:.05,jetcarp:.22,jetfloor:.34,jetsign:.08,jetcock:.10,jetlamp:.03,nevcream:.26,nevplank:.30,nevroof:.26,nevzinc:.26,nevband:.16,nevtrim:.26,nevcrest:.10,nevflag:.14,nevglob:.2,win:.12,skin:.16,eyed:.06,holo:.62,sepzeb:.08,sepwht:.14,titpanel:.10,tittube:.12,titled:.05,titwhite:.14,titblk:.24,titsail:.16,titice:.12,titdeck:.4,titsteel:.3,titred:.28,titlamp:.03,titsign:.05,titrub:.5,gonrust:.27,gonleafrust:.28,gontyre:.05,gonpanpaint:.28,gonpaint:.24,gonsteel:.24,gondark:.34,gonmesh:.26,gonled:.12,gonlamp:.08,gonclaw:.16,gonrub:.5,nauhull:.20,nauteal:.18,nauriv:.12,naudark:.13,naubrass:.12,nauiris:.10,nauglass:.12,naupane:.16,naulens:.10,nauled:.12,naulamp:.05,naucanv:.22,nauwood:.12,naurub:.5,airwood:.16,airrope:.16,airpnt:.5,airside:.46,airart:.16,airfab:.03,airumb:.08,airsteel:.26,airblk:.36,airbox:.34,airgril:.3,airtread:.3,airbrass:.14,airalu:.2,airglass:.3,airpane:.2,aircloth:.2,airlamp:.08,airled:0,airbulb:0,hevhide:.16,hevplate:.12,hevwhite:.10,hevsail:.12,hevmesh:.2,hevbus:.34,hevrod:.2,hevglass:.30,hevpane:.2,hevcloth:.2,hevled:0,hevlamp:.08,hevball:.04,hevwood:.5,hevsign:.12,hevchain:.12,walbody:.42,walblue:.42,walalu:.42,walgrey:.5,wallens:.3,walled:0,wallamp:.12,walamb:.1,bam:.45,flag:.3,flagy:.3,flagd:.3,rhihide:.22,rhihead:.22,rhimesh:.4,rhisteel:.4,rhilamp:.12,rhiled:.05,marhide:.30,marface:.30,marfib:.25,marrust:.34,marroof:.3,marpan:.22,marpod:.12,marlug:.26,mardust:.6,marpnt:.4,markit:.3,marlamp:.12,marred:.15,cuptin:.3,cupvin:.09,cuppile:.2,cupfur:.11,cupcloth:.16,cupface:.05,cupwire:0,serblk:.07,serblks:.08,sersil:.13,sersils:.15,serpoly:.14,serslit:0,serlens:.06,sereye:.02,serext:.12,sergem:0,serrub:.17};
export function n2Mat(m,nm){if(/^rbw/.test(nm)){if(N2_EMIT[nm]){m.emissive.set(1,1,1);m.color.multiplyScalar(nm=='rbwcloth'?.80:nm=='rbwcloud'?.98:4/3)}if(nm=='rbwled')m.userData.noCast=true;return}if(/^jet/.test(nm)){if(N2_EMIT[nm])m.emissive.set(1,1,1);if(/hull|glass|grey|win/.test(nm)){m.side=THREE.FrontSide;m.shadowSide=THREE.DoubleSide}if(/led|rib/.test(nm))m.userData.noCast=true;return}if(/^tit/.test(nm)){if(N2_EMIT[nm])m.emissive.set(1,1,1);if(nm=='titled')m.userData.noCast=true;return}if(/^gon/.test(nm)){if(N2_EMIT[nm])m.emissive.set(1,1,1);if(/rust|tyre|steel|paint|dark/.test(nm))m.color.multiplyScalar(/leaf/.test(nm)?1.05:/rust/.test(nm)?1.08:/tyre/.test(nm)?.17:/dark/.test(nm)?.9:1.3);if(nm=='gonmesh'){m.side=THREE.DoubleSide;m.alphaToCoverage=true;m.alphaTest=0;m.transparent=false;m.forceSinglePass=true}if(nm=='gonled')m.userData.noCast=true;return}if(/^nau/.test(nm)){if(N2_EMIT[nm])m.emissive.set(1,1,1);if(/hull|teal/.test(nm))m.color.multiplyScalar(1.15);if(nm=='nauled'||nm=='nauiris')m.userData.noCast=true;return}if(/^air/.test(nm)){if(N2_EMIT[nm])m.emissive.set(1,1,1);if(/wood|rope|pnt|side|art/.test(nm))m.color.multiplyScalar(1.25);if(nm=='airtread')m.side=THREE.DoubleSide;if(nm=='airled')m.userData.noCast=true;return}if(/^hev/.test(nm)){if(N2_EMIT[nm])m.color.multiplyScalar(4/3);if(/hide|plate|sail|mesh|cloth/.test(nm)){m.side=THREE.DoubleSide;m.shadowSide=THREE.DoubleSide}if(/sail|mesh/.test(nm)){m.alphaToCoverage=true;m.alphaTest=0;m.transparent=false;m.forceSinglePass=true}if(nm=='hevled')m.userData.noCast=true}if(/^ser(blk|sil)/.test(nm)){m.color.multiplyScalar(4/3);m.emissive.set(nm[3]=='b'?11.32:-9,1,10)}else if(N2_GLOW[nm]&&N2_EMIT[nm])m.emissive.set(1,1,1);if(nm=='walled'||nm=='rhiled'){m.vertexColors=false;m.userData.noCast=true}if(nm=='walbody'||nm=='walblue')m.color.multiplyScalar(1.25);if(nm=='marhide'||nm=='marface'){m.color.multiplyScalar(1.4);m.side=THREE.DoubleSide;m.shadowSide=THREE.BackSide;m.alphaToCoverage=true;m.alphaTest=0;m.transparent=false;m.forceSinglePass=true}}
// ---------------------------------------------------------------- colours for the lamps and the glow on the dust, once a frame
const hu=h=>[0,.667,.333].map(o=>{const c=Math.min(1,Math.max(0,Math.abs((((h+o)%1+1)%1)*6-3)-1));return c*c*.94+.03}),walC=(x,y,t)=>hu(.20+.21*y+.068*x-t*.035),mx=(a,b,k)=>a.map((x,i)=>x+(b[i]-x)*k);
// ---------------------------------------------------------------- Maria del Camino: the arm lifts, the car tips up on its tail, and the track pads run round
const AX=new THREE.Vector3(0,0,1),A0=[.73,.72],PC=[-2.10,1.48],E0=Math.atan2(PC[1]-A0[1],A0[0]-PC[0]),AL=Math.hypot(PC[1]-A0[1],A0[0]-PC[0]),E1=.536,ez=(x,a,b)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
const TX=.97,TR=.240,ZT=.279,PER=4*TX+2*Math.PI*TR,RUN=2*TX,ARC=Math.PI*TR,sag=x=>.018*Math.sin(Math.PI*Math.min(1,Math.max(0,(x+TX)/RUN)));
function at(q){q=((q%PER)+PER)%PER;if(q<RUN)return[TX-q,ZT-TR,0,-1];if(q<RUN+ARC){const t=(q-RUN)/TR;return[-TX-Math.sin(t)*TR,ZT-Math.cos(t)*TR,-Math.sin(t),-Math.cos(t)]}if(q<2*RUN+ARC){const x=-TX+q-RUN-ARC;return[x,ZT+TR-sag(x),0,1]}const t=(q-2*RUN-ARC)/TR;return[TX+Math.sin(t)*TR,ZT+Math.cos(t)*TR,Math.sin(t),Math.cos(t)]}
function pads(o){ // each pad keeps its place on the belt: q along it, h away from it
 const g=o.geometry=o.geometry.clone(),P=g.attributes.position,N=g.attributes.normal,n=P.count,v=new THREE.Vector3(),nm=new THREE.Matrix3().getNormalMatrix(o.matrix),D=[];const fp=new THREE.BufferAttribute(new Float32Array(n*3),3),fn=new THREE.BufferAttribute(new Float32Array(n*3),3),NL=34;
 const C=[];for(let i=0;i<NL;i++)C.push(at(PER*i/NL));
 for(let i=0;i<n;i++){v.fromBufferAttribute(P,i).applyMatrix4(o.matrix);let b=0,bd=9;C.forEach((c,k)=>{const d=Math.hypot(v.x-c[0]-c[2]*.022,v.y-c[1]-c[3]*.022);if(d<bd)bd=d,b=k});const c=C[b],dx=v.x-c[0],dy=v.y-c[1],tx=c[3],ty=-c[2],z=v.z;v.fromBufferAttribute(N,i).applyMatrix3(nm).normalize();D.push([PER*b/NL,dx*tx+dy*ty,dx*c[2]+dy*c[3],z,v.x*tx+v.y*ty,v.x*c[2]+v.y*c[3],v.z])}
 g.setAttribute('position',fp);g.setAttribute('normal',fn);o.position.set(0,0,0);o.quaternion.identity();o.scale.set(1,1,1);o.updateMatrix();g.boundingSphere=new THREE.Sphere(new THREE.Vector3(0,ZT,D[0][3]),2);
 return s=>{const M={};for(let i=0;i<n;i++){const d=D[i],c=M[d[0]]||(M[d[0]]=at(d[0]+s)),tx=c[3],ty=-c[2];fp.setXYZ(i,c[0]+tx*d[1]+c[2]*d[2],c[1]+ty*d[1]+c[3]*d[2],d[3]);fn.setXYZ(i,tx*d[4]+c[2]*d[5],ty*d[4]+c[3]*d[5],d[6])}fp.needsUpdate=fn.needsUpdate=true}}
const mp=new THREE.Vector3();
// the part of a light version that belongs to the first car: only that is measured for its shade
export function n2Shape(c,g){const b=c.solo;if(!b)return g;const P=g.attributes.position,I=g.index,v=new THREE.Vector3(),o=[],n=I?I.count:P.count;for(let i=0;i<n;i+=3){const t=[];let ok=true;for(let j=0;j<3;j++){v.fromBufferAttribute(P,I?I.getX(i+j):i+j);if(v.x<b[0]||v.x>b[1]||v.z<b[2]||v.z>b[3])ok=false;t.push(v.x,v.y,v.z)}if(ok)o.push(...t)}
 const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(o,3));return q}
// ---------------------------------------------------------------- Cupcake cars: five friends follow the first one like ducklings, each behind the one before, and give each other room
const CGAP=2.0,CMIN=1.58;
function cupTick(t,r){const M=r.root.matrixWorld.elements,x=M[12],z=M[14],hx=M[0],hz=M[2];let c=r.cup;
 if(!c){c=r.cup={t,n:[],P:null};for(let i=1;i<6;i++){const o=r.by['cup_'+i];if(o){r.root.add(o);o.userData.shade='cupcake';c.n.push(o)}}r.loose=c.n}
 const dt=Math.min(.1,Math.max(1e-4,t-c.t));c.t=t;let P=c.P;
 if(!P||Math.hypot(x-P[0].x,z-P[0].z)>4){P=c.P=[{x,z}];c.n.forEach((o,i)=>{const l=-1.9*(i+1),s=(i%2?-.5:.5);P.push({x:x+hx*l-hz*s,z:z+hz*l+hx*s,h:Math.atan2(-hz,hx),v:0})})}
 P[0].x=x;P[0].z=z;const O=P.map(p=>[p.x,p.z]);
 for(let i=1;i<P.length;i++){const p=P[i],q=P[i-1],dx=p.x-q.x,dz=p.z-q.z,d=Math.hypot(dx,dz)||1;if(d>CGAP){const k=(d-CGAP)/d*Math.min(1,dt*9);p.x-=dx*k;p.z-=dz*k}}
 for(let e=0;e<4;e++)for(let i=1;i<P.length;i++)for(let j=0;j<i;j++){const a=P[i],b=P[j],dx=a.x-b.x,dz=a.z-b.z,d=Math.hypot(dx,dz)||.01;if(d<CMIN){const k=(CMIN-d)/d*(j?.5:1);a.x+=dx*k;a.z+=dz*k;if(j){b.x-=dx*k;b.z-=dz*k}}}
 c.n.forEach((o,i)=>{const p=P[i+1],q=P[i],vx=p.x-O[i+1][0],vz=p.z-O[i+1][1];p.v+=(Math.hypot(vx,vz)/dt-p.v)*Math.min(1,dt*5);const w=Math.atan2(-(q.z-p.z),q.x-p.x),e=Math.atan2(Math.sin(w-p.h),Math.cos(w-p.h));p.h+=e*Math.min(1,dt*3*Math.min(1,p.v));
  const k=Math.min(1,p.v/6),dx=p.x-x,dz=p.z-z;o.position.set(dx*M[0]+dz*M[2],k*.012*Math.abs(Math.sin(t*(7+i*.6)+i*2)),dx*M[8]+dz*M[10]);
  o.rotation.set(k*.018*Math.sin(t*(5+i*.7)+i*1.7),p.h-Math.atan2(-hz,hx),k*.022*Math.sin(t*(6.1+i*.5)+i),'YXZ')})}
// ---------------------------------------------------------------- the Serpent Twins: every barrel rolls along the path its own head took; the white one keeps the black one company
const SN=10,S0=1.57,SD=1.18,SL=.98,SMAX=19,SLAT=2.7;
function trail(x,z,hx,hz,wob){const P=[];for(let d=SMAX;d>=0;d-=.15){const w=wob*Math.sin(d*.52)*Math.min(1,d/4);P.push([x-hx*d-hz*w,z-hz*d+hx*w])}return P}
// adds the new place of the back wheels, and takes the path back up when the car reverses
function lay(P,x,z,hx,hz){while(P.length>2){const e=P[P.length-1];if((e[0]-x)*hx+(e[1]-z)*hz>.02)P.pop();else break}const e=P[P.length-1];if(Math.hypot(x-e[0],z-e[1])>.15)P.push([x,z]);if(P.length>220)P.splice(0,P.length-200)}
// places at the given distances behind (x,z), straight on past the end of the path
function along(P,x,z,D){const o=[];let i=P.length-1,a=[x,z],b=P[i],l=Math.hypot(a[0]-b[0],a[1]-b[1]),s=0;for(const d of D){while(s+l<d&&i>0){s+=l;a=b;b=P[--i];l=Math.hypot(a[0]-b[0],a[1]-b[1])}const k=l>1e-5?(d-s)/l:0;o.push([a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k])}return o}
const SDI=[];for(let i=0;i<SN;i++)SDI.push(S0+SD*i-SL,S0+SD*i); // hitch, axle, hitch, axle
export function serStep(c,x,z,h,dt){ // all in world metres; h turns from +x towards -z. Returns nothing, moves c.w (the white head) and c.a, c.b (hitches and axles)
 const hx=Math.cos(h),hz=-Math.sin(h),bx=x-hx*.54,bz=z-hz*.54;let W=c.w;
 if(!W||Math.hypot(x-c.x,z-c.z)>4){c.w=W={x:x-hx*.6+hz*SLAT,z:z-hz*.6-hx*SLAT,h,v:0};c.A=trail(bx,bz,hx,hz,.45);c.B=trail(W.x-hx*.54,W.z-hz*.54,hx,hz,.45);c.x=x;c.z=z;c.v=0}
 const v=((x-c.x)*hx+(z-c.z)*hz)/dt;c.v+=(v-c.v)*Math.min(1,dt*6);c.x=x;c.z=z;lay(c.A,bx,bz,hx,hz);
 // which side of the black one it is on: it stays there
 const lx=hz,lz=-hx,lat=(W.x-x)*lx+(W.z-z)*lz,sd=lat>=0?1:-1,tx=x-hx*.6+lx*SLAT*sd,tz=z-hz*.6+lz*SLAT*sd;let wx=Math.cos(W.h),wz=-Math.sin(W.h);
 const e=(tx-W.x)*wx+(tz-W.z)*wz,far=Math.hypot(tx-W.x,tz-W.z);let go=Math.max(0,Math.min(Math.max(0,c.v)+7,c.v+e*1.3));if(c.v<.25&&far<1.1)go=0;
 let ax=tx+hx*(2.4+Math.abs(c.v)*.35)-W.x,az=tz+hz*(2.4+Math.abs(c.v)*.35)-W.z;
 // keeps clear of the black one's head and barrels: steers away, and waits if one is right in front
 const O=c.a?c.a.filter((_,i)=>i&1):[];O.push([x,z],[x+hx*1.1,z+hz*1.1]);for(const f of[0,1.2,2.6]){const px=W.x+wx*f,pz=W.z+wz*f;for(const q of O){const dx=px-q[0],dz=pz-q[1],d=Math.hypot(dx,dz)||.01,R=2.15;if(d<R){const k=(R-d)/R;ax+=dx/d*k*7;az+=dz/d*k*7;if((q[0]-W.x)*wx+(q[1]-W.z)*wz>.2)go*=1-Math.min(1,k*(f<2?2.2:1.5))}}}
 // and of its own tail
 if(c.b)for(let i=7;i<c.b.length;i+=2){const q=c.b[i],dx=W.x+wx*1.6-q[0],dz=W.z+wz*1.6-q[1],d=Math.hypot(dx,dz)||.01;if(d<1.9){const k=(1.9-d)/1.9;ax+=dx/d*k*6;az+=dz/d*k*6}}
 if(c.v<-.25)go=c.v; // backs up together with the black one, along its own path
 W.v+=Math.max(-dt*9,Math.min(dt*5,go-W.v));if(Math.abs(W.v)<.02)W.v=0;if(W.v<0){const q=along(c.B,W.x-wx*.54,W.z-wz*.54,[1.2])[0];ax=W.x-wx*.54-q[0];az=W.z-wz*.54-q[1]}const w=Math.atan2(-az,ax),q=Math.atan2(Math.sin(w-W.h),Math.cos(w-W.h)),m=Math.abs(W.v)/2.0*dt;W.h+=Math.max(-m,Math.min(m,q*Math.min(1,dt*3.5)));wx=Math.cos(W.h);wz=-Math.sin(W.h);W.x+=wx*W.v*dt;W.z+=wz*W.v*dt;lay(c.B,W.x-wx*.54,W.z-wz*.54,wx,wz);
 c.a=along(c.A,bx,bz,SDI);c.b=along(c.B,W.x-wx*.54,W.z-wz*.54,SDI)}
function serTick(t,r){const M=r.root.matrixWorld.elements,x=M[12],z=M[14],h=Math.atan2(-M[2],M[0]);let c=r.ser;
 if(!c){c=r.ser={t,x:1e9,z:0,v:0,n:[]};for(let k=0;k<2;k++)for(let i=0;i<SN;i++)c.n.push(r.by[`s${k}_${i}`]);c.tw=r.by.twin;for(const o of c.n)if(o){r.root.add(o);o.userData.shade='barrel'+(/_9$/.test(o.name)?'t':'')}if(c.tw){r.root.add(c.tw);c.tw.userData.shade='twin'}r.loose=[...c.n,c.tw].filter(Boolean)}
 if(!c.ms)c.ms=r.mats.filter(m=>/^sersil/.test(m.name));const dt=Math.min(.1,Math.max(1e-4,t-c.t));c.t=t;serStep(c,x,z,h,dt);const L=(o,p,q,H)=>{const dx=p-x,dz=q-z;o.position.set(dx*M[0]+dz*M[2],0,dx*M[8]+dz*M[10]);o.rotation.y=H-h};
 if(c.tw){L(c.tw,c.w.x,c.w.z,c.w.h);const p=c.w.x+Math.cos(c.w.h)*1.32-x,q=c.w.z-Math.sin(c.w.h)*1.32-z;for(const m of c.ms)m.emissive.setRGB(10+p*M[0]+q*M[2],1,10+p*M[8]+q*M[10])}for(let k=0;k<2;k++){const P=k?c.b:c.a;for(let i=0;i<SN;i++){const o=c.n[k*SN+i],f=P[2*i],a=P[2*i+1];if(o)L(o,a[0],a[1],Math.atan2(-(f[1]-a[1]),f[0]-a[0]))}}}
// ---------------------------------------------------------------- Heavy Meta: the head looks about, the jaw drops for fire, the wings work on their winches, the mirror ball turns
function hevTick(t,r){const B=r.by,q=r.hev||(r.hev={t,v:0,w:0,j:0,x:0,z:0,B:{}}),dt=Math.min(.1,Math.max(1e-4,t-q.t)),M=r.root.matrixWorld.elements;q.t=t;const v=Math.hypot(M[12]-q.x,M[14]-q.z)/dt;q.x=M[12];q.z=M[14];q.v+=(Math.min(9,v)-q.v)*Math.min(1,dt*2);const k=q.v/9;
 q.w+=dt*(.55+k*2.2);if(B.head){B.head.rotation.set(0,.20*Math.sin(t*.37)+.07*Math.sin(t*.93),.045*Math.sin(t*.61)-.02);B.jaw.rotation.z=.07*Math.sin(t*.8)-.02}
 const a=.055*Math.sin(q.w)+k*.05*Math.sin(q.w*1.9+1.);if(B.wing_L){B.wing_L.rotation.set(.05*Math.sin(q.w*.8),-.05*Math.sin(q.w*.8+.6),a);B.wing_R.rotation.set(-.05*Math.sin(q.w*.8),.05*Math.sin(q.w*.8+.6),a)}if(B.heart)B.heart.rotation.y=t*.5}
// ---------------------------------------------------------------- Airpusher: the balloon leans in its cradles, the chandelier swings
const APC=[[0,.045,1],[.17,0,1],[1,0,.09],[1,.16,0],[.30,.70,0],[0,.50,.62]],apC=k=>{k=((k%6)+6)%6;const i=Math.floor(k),f=ez(k-i,.45,1);return mx(APC[i],APC[(i+1)%6],f)};
function airTick(t,r){const B=r.by,M=r.root.matrixWorld.elements,q=r.air||(r.air={t,x:M[12],z:M[14],v:0,p:[0,0],s:[0,0],c:[0,0],d:[0,0]}),dt=Math.min(.05,Math.max(1e-4,t-q.t));q.t=t;const v=((M[12]-q.x)*M[0]+(M[14]-q.z)*M[2])/dt,a=Math.max(-4,Math.min(4,(v-q.v)/dt));q.x=M[12];q.z=M[14];q.v=Math.abs(v)<30?v:0;
 // two damped swings: slow for the balloon, quick for the chandelier
 q.s[0]+=(-q.p[0]*9-q.s[0]*1.6-a*.10)*dt;q.p[0]+=q.s[0]*dt;q.d[0]+=(-q.c[0]*24-q.d[0]*.9-a*.9+Math.sin(t*4.7)*Math.min(1,Math.abs(q.v)/4)*1.5)*dt;q.c[0]+=q.d[0]*dt;q.d[1]+=(-q.c[1]*24-q.d[1]*.9+Math.sin(t*4.1+1)*Math.min(1,Math.abs(q.v)/4)*1.8+Math.sin(t*.9)*.35)*dt;q.c[1]+=q.d[1]*dt;
 const k=x=>Math.max(-.35,Math.min(.35,x));if(B.sway)B.sway.rotation.set(.007*Math.sin(t*.71),0,Math.max(-.02,Math.min(.02,q.p[0]))+.004*Math.sin(t*.53));if(B.chandelier)B.chandelier.rotation.set(k(q.c[1]),.3*Math.sin(t*.23),k(q.c[0]))}
// Nautilus: the propeller turns with the car, and idles slowly when it stands
function nauTick(t,r){const M=r.root.matrixWorld.elements,q=r.nau||(r.nau={t,x:M[12],z:M[14],a:0,v:0}),dt=Math.min(.05,Math.max(1e-4,t-q.t));q.t=t;const v=((M[12]-q.x)*M[0]+(M[14]-q.z)*M[2])/dt;q.x=M[12];q.z=M[14];if(Math.abs(v)<30)q.v+=(v-q.v)*Math.min(1,dt*3);q.a+=(.6+q.v*2.2)*dt;if(r.by.prop)r.by.prop.rotation.x=q.a}
const nauZ=(t,k)=>{const a=.5+.5*Math.sin(t*.23+k*1.9),b=.5+.5*Math.sin(t*.31+k*2.7+2);return mx(mx([.17,0,1],[0,.05,1],a*a),[.62,0,.62],b*b*b*.55)};
const gonW=t=>{const q=(t/38)%3,s=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},x=q<1?1-s(.82,1,q):s(2.82,3,q),y=s(.82,1,q)*(1-s(1.82,2,q));return[x,y,1-x-y]},gon3=(w,a,b,c)=>a.map((v,i)=>v*w[0]+b[i]*w[1]+c[i]*w[2]);
// the row of lamps and projectors seen from the crowd: a blinding core, rays and a haze around each; and the dust between the beams of every fan
const TITS=[[-6.7,3.69,2.0,.5],[-4.8,3.69,2.0,.5],[4.8,3.69,2.0,.5],[6.7,3.69,2.0,.5],[-3.1,4.68,1.28,1],[-2.35,4.8,1.45,.8],[-1.65,4.68,1.28,1],[-.95,4.8,1.45,.8],[0,4.68,1.28,1],[.95,4.8,1.45,.8],[1.65,4.68,1.28,1],[2.35,4.8,1.45,.8],[3.1,4.68,1.28,1]];
function titFx(t,r,w){if(!r.titX){let m=null;r.body.traverse(o=>{if(o.isMesh&&o.material.name=='titled')m=o.material});if(!m)return;
  const P=[],U=[],K=[],I=[];TITS.forEach((q,i)=>{for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,1]]){P.push(q[0],q[1],q[2]);U.push(a,b);K.push(q[3],i)}const k=i*4;I.push(k,k+1,k+2,k,k+2,k+3)});
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setAttribute('k',new THREE.Float32BufferAttribute(K,2));g.setIndex(I);
  const u={uK:{value:0},uC:{value:new THREE.Color()},uS:{value:1}},o={transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,toneMapped:false};
  const b=new THREE.Mesh(g,new THREE.ShaderMaterial({...o,uniforms:u,vertexShader:'attribute vec2 k;varying vec2 vU;varying float vK,vI;void main(){vec4 w=modelMatrix*vec4(position,1.);vec3 v=normalize(cameraPosition-w.xyz),d=normalize(mat3(modelMatrix)*vec3(0.,-.10,1.));vK=k.x*pow(clamp(dot(v,d),0.,1.),1.6);vI=k.y;vU=uv;vec4 m=viewMatrix*w;float s=3.2+.03*length(m.xyz);m.xyz+=vec3(uv*s,0.);m.xyz*=1.-1.2/max(3.,length(m.xyz));gl_Position=projectionMatrix*m;}',
   fragmentShader:'varying vec2 vU;varying float vK,vI;uniform float uK,uS;uniform vec3 uC;void main(){float r=length(vU);if(r>1.||vK<.004)discard;float a=atan(vU.y,vU.x),f=(1.-r)*(1.-r);float ray=pow(abs(cos(a*4.+vI*.7)),90.)+.6*pow(abs(cos(a*7.+vI*1.9)),140.);float h=.012/(r*r+.012)*f*.42+.05*f*f+ray*f*f*1.5/(1.+r*7.);float c=.0011/(r*r+.0006)*f;gl_FragColor=vec4((uC*h+(uC*.35+.65)*c)*uK*uS*vK,1.);}'}));
  const V=new Float32Array(4*12*3),X=[],J=[];for(let f=0;f<4;f++)for(let k=0;k<12;k++){X.push(k?1:0,k?(k-1)/10:.5);if(k>1){const q=f*12;J.push(q,q+k-1,q+k)}}
  const h=new THREE.BufferGeometry();h.setAttribute('position',new THREE.BufferAttribute(V,3));h.setAttribute('uv',new THREE.Float32BufferAttribute(X,2));h.setIndex(J);const v=new THREE.Mesh(h,new THREE.ShaderMaterial({...o,uniforms:{...u,uT:{value:0}},vertexShader:'varying vec2 vU;varying vec3 vP;void main(){vU=uv;vP=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
   fragmentShader:'varying vec2 vU;varying vec3 vP;uniform float uK,uT;uniform vec3 uC;void main(){float x=vU.x,n=.62+.38*sin(vP.x*.31+uT*.5+sin(vP.z*.23-uT*.3)*2.)*sin(vP.z*.17+vP.y*.3);gl_FragColor=vec4(uC*uK*.055*n*pow(clamp(1.-x,1e-4,1.),2.2)*sqrt(max(0.,4.*vU.y*(1.-vU.y)))*smoothstep(0.,.02,x),1.);}'}));
  for(const q of[b,v]){q.frustumCulled=false;q.layers.set(1);q.renderOrder=5;r.body.add(q)}r.titX={m,u,b,v}}
 const X=r.titX,k=Math.min(1.2,X.m.emissiveIntensity/2.6);X.u.uK.value=k*(1+.35*(r.uBeat?.value||0));X.b.visible=X.v.visible=k>.02;if(k<=.02)return;
 const c=tit4(w,[.30,.27,1],[.34,.52,1.],[.55,.62,1],[.0,.14,1]);X.u.uC.value.setRGB(...c);X.u.uS.value=1*w[0]+.7*w[1]+.45*w[2]+.45*w[3];X.v.material.uniforms.uT.value=t;const p=X.v.geometry.attributes.position,LZ=r.c.lz,sf=r.c.sf;
 for(let f=0;f<4;f++){const o=LZ[4+f];p.setXYZ(f*12,o[0],o[1],o[2]);for(let q=0;q<11;q++){const[a,e]=n2Fan(q*4+f,t,0),L=60;p.setXYZ(f*12+1+q,o[0]+Math.sin(a)*Math.cos(e)*L,o[1]+Math.sin(e)*L,o[2]+sf*Math.cos(a)*Math.cos(e)*L)}}p.needsUpdate=true;
 for(const m of r.lasers||[])m.material.uniforms.uC?.value.setRGB(...c.map(x=>x*.62))}
const titW=t=>{const q=(t/26)%4,w=[0,1,2,3].map(i=>{let d=Math.abs(q-i-.42);d=Math.min(d,4-d);const x=Math.min(1,Math.max(0,(d-.42)/.16));return 1-x*x*(3-2*x)}),s=w[0]+w[1]+w[2]+w[3]||1;return w.map(x=>x/s)},tit4=(w,...c)=>[0,1,2].map(i=>c.reduce((a,q,k)=>a+q[i]*w[k],0));
const jW4=t=>{const q=(t/26)%4,w=[0,1,2,3].map(i=>{let d=Math.abs(q-i-.42);d=Math.min(d,4-d);const x=Math.min(1,Math.max(0,(d-.42)/.16));return 1-x*x*(3-2*x)}),s=w[0]+w[1]+w[2]+w[3]||1;return w.map(x=>x/s)};
// the tow tractor swings with the nose wheels
const jetTug=r=>{const g=r.by.body_tug,w=r.wheels.FL;if(!g||!w)return;const a=Math.atan(r.c.wb/r.c.tw*Math.tan(w.rotation.y));w.rotation.y=r.wheels.FR.rotation.y=a;g.rotation.y=a};
const TICK={'jumbo-747'(t,r,me,L){jetTug(r);const w=jW4(t),g=tit4(w,[.80,.34,.0],[.02,.16,.9],[.80,.32,.0],[.9,.34,.0]);r.und=g.map(x=>x*.45);r.tint=g.map(x=>x*1.5);r.uKC?.value.setRGB(...g.map(x=>x*.02));if(me){L.a.color.setRGB(...tit4(w,[.55,.24,.0],[.07,.14,.38],[.55,.22,.0],[1,.36,.01]));L.b.color.copy(L.a.color);L.c.color.setRGB(...tit4(w,[.01,.004,.03],[.05,.10,.30],[.04,.004,.01],[1,.16,.32]));L.d.color.copy(L.c.color);L.neck?.color.setRGB(...tit4(w,[.10,.05,.03],[.10,.2,.5],[.10,.05,.03],[.6,.3,.12]))}},"titanics-end"(t,r,me,L){const w=titW(t),g=tit4(w,[.62,.08,.62],[.06,.34,.95],[0,.42,.55],[.85,.74,.0]);r.und=g.map(x=>x*.75+.01);r.tint=g.map(x=>x*3.2);r.uKC?.value.setRGB(...g.map(x=>x*.35));titFx(t,r,w);if(me){L.neck?.color.setRGB(...tit4(w,[.42,.34,1],[.6,.8,1],[.7,.5,.9],[.8,.85,.0]));L.a.color.setRGB(...g);L.b.color.setRGB(...g);L.c.color.setRGB(...tit4(w,[.12,.10,1],[.8,.10,.6],[1,.05,.25],[1,.08,.45]));L.d.color.setRGB(...tit4(w,[.2,.16,1],[.2,.5,1],[.02,.2,.9],[.8,.75,.1]))}},'gon-kirin'(t,r,me,L){const w=gonW(t),R=[1,.03,.02],f=gon3(w,[.02,.2,1],R,[0,.75,.68]),u=gon3(w,[.12,.10,1],R,[1,.12,.04]);r.und=f.map(x=>x*.55+.01);r.uKC?.value.setRGB(...gon3(w,[.3,.1,1],R,[.1,.8,.4]));if(me){L.a.color.setRGB(...f.map(x=>x*.3));L.b.color.setRGB(...f.map(x=>x*.3));L.c.color.setRGB(...u.map(x=>x*.3));L.d.color.setRGB(...gon3(w,[.3,.08,1],R,[.1,.7,.4]).map(x=>x*.3));L.neck?.color.setRGB(...gon3(w,[.12,.10,1],R,[1,.2,.05]))}},nautilus(t,r,me,L){nauTick(t,r);const c=nauZ(t,4),d=nauZ(t,2);r.und=c.map(x=>x*.42+.01);r.uKC?.value.setRGB(...d);if(me){L.a.color.setRGB(...d.map(x=>x*.16));L.b.color.setRGB(...d.map(x=>x*.16));L.c.color.setRGB(.5,.21,.06);L.d.color.setRGB(...nauZ(t,1).map(x=>x*.3))}},airpusher(t,r,me,L){airTick(t,r);const c=apC(t/17+.4*(.5+.5*Math.sin(t*.083)));r.und=mx(c,[.5,.55,1],.35).map(x=>x*.62+.02);r.uKC?.value.setRGB(...c);if(me){L.a.color.setRGB(...mx(c,[.5,.6,1],.4).map(x=>x*.22));L.b.color.setRGB(...mx(c,[1,.5,.9],.4).map(x=>x*.22));L.c.color.setRGB(1,.46,.06);L.d.color.setRGB(...c.map(x=>x*.45))}},'heavy-meta'(t,r,me,L){hevTick(t,r);const x=.5+.5*Math.sin(t*.35),w=mx([.02,.22,1],[.02,.8,.75],x*x);r.und=w.map(c=>c*.24+.01);if(me){L.a.color.setRGB(...w);L.b.color.setRGB(...w);L.c.color.setRGB(1,.62,.30);L.d.color.setRGB(.5,.24,1)}},'serpent-twins'(t,r,me,L){serTick(t,r);const a=hu(.62-t*.03),b=hu(.12-t*.11);r.und=mx(a,[.5,.4,1],.5).map(x=>x*.16+.01);if(me){L.a.color.setRGB(...mx(b,[1,1,1],.2));L.b.color.setRGB(...mx(hu(.45-t*.11),[1,1,1],.2));L.c.color.setRGB(1,.35,.10);L.d.color.setRGB(1,.50,.20);}},'cupcake-cars'(t,r){cupTick(t,r);r.und=[.16,.13,.12]},'maria-del-camino'(t,r,me,L){const B=r.by,W=B.lift_car,A=B.lift_arm;if(!W)return;
 if(!r.mar){r.mar={t,l:0,s:[0,0],w:[null,null],p:[]};B.body?.parent.updateMatrixWorld(true);['L','R'].forEach((k,i)=>{let o=null;r.root.traverse(q=>{if(!o&&q.isMesh&&(q.name.startsWith('trk_'+k)||q.parent.name.startsWith('trk_'+k)))o=q});r.mar.p[i]=o?pads(o):null;r.mar.p[i]?.(0)})}
 const m=r.mar,dt=Math.min(.1,Math.max(0,t-m.t));m.t=t;const up=(r.open||0)>.45?1:0;m.l=Math.min(1,Math.max(0,m.l+(up?dt/6:-dt/4)));const e0=E0+.075,e=e0+(E1-e0)*ez(m.l,0,.62),f=Math.PI/2*ez(m.l,.22,1)-.10*(1-ez(m.l,0,.4));
 A.quaternion.setFromAxisAngle(AX,E0-e);W.position.set(A0[0]-Math.cos(e)*AL,A0[1]+Math.sin(e)*AL,0);W.quaternion.setFromAxisAngle(AX,f);
 ['L','R'].forEach((k,i)=>{if(!m.p[i])return;mp.set(0,0,i?.78:-.78).applyMatrix4(r.root.matrixWorld);const a=r.root.matrixWorld.elements;if(m.w[i]){const d=(mp.x-m.w[i].x)*a[0]+(mp.z-m.w[i].z)*a[2];if(Math.abs(d)>.002&&Math.abs(d)<3){m.s[i]+=d;m.p[i](m.s[i]);m.w[i].copy(mp)}else if(Math.abs(d)>=3)m.w[i].copy(mp)}else m.w[i]=mp.clone()});
 r.und=[.27,.016,.024];r.uKC.value.setRGB(1,.1,.12);if(me){L.a.color.setRGB(1,.08,.10);L.b.color.setRGB(1,.10,.14);L.c.color.setRGB(1,.62,.60);L.d.color.setRGB(1,.72,.68)}},
'rainbow-truck'(t,r,me,L){r.und=[.085,.060,.062];r.uKC.value.setRGB(.34,.28,.23);r.tint=[.60,.50,.44]},
walter(t,r,me,L){const s=walC(0,.6,t),f=walC(4.8,.8,t),c=walC(2.6,3.4,t),k=walC(-2,3.2,t);r.und=mx(s,f,.35).map(x=>x*.30+.01);r.uKC.value.setRGB(...s);r.tint=s;if(me){L.a.color.setRGB(...s);L.b.color.setRGB(...s);L.c.color.setRGB(...c);L.d.color.setRGB(...k)}}};
export function n2Tick(t,CARS,rigs,rig,L){for(const k in rigs){const f=TICK[CARS[k].id];if(f)f(t,rigs[k],rigs[k]==rig,L)}}
// ---- people who ride along (the bodies of people.js, no new download). Place in metres: x forward, y up, z to the right; h: 0 looks forward, -90 to the right.
// k: a seat pose of lying.js, or -1 for standing. Made up, nobody from a photo
const RIDE={'rainbow-truck':[
 {p:'coat',x:-1.22,y:1.50,z:-.50,h:-96,k:10,c:[1.5,.86,.42]},{p:'vest',x:-.55,y:1.50,z:-.50,h:-78,k:11,c:[1.05,.95,1.1]},{p:'suit',x:.12,y:1.50,z:-.50,h:-104,k:10,c:[1.1,1.1,1]},
 {p:'hat',x:.42,y:1.63,z:.36,h:112,k:12,c:[1.1,1,.9]},{p:'furhat',x:-2.22,y:1.54,z:.60,h:-84,k:13,c:[1.1,1,1]},
 {p:'coat',x:-2.34,y:1.15,z:-.60,h:-62,k:-1,i:2,c:[.62,.60,.72],s:1.02},{p:'afro',x:-2.63,y:1.15,z:-.12,h:-76,k:-1,i:0,c:[1,1,1]}]},rv=new THREE.Vector3(),rq=new THREE.Vector4();
export function rideAlong(F,e,CARS,rigs,t,dt){for(const k in rigs){const r=rigs[k],L=RIDE[CARS[k].id];if(!L)continue;if(!r.root.visible){r.rf=0;continue}
 const q=r.root.position,d=Math.hypot(q.x-e.cam.x,q.z-e.cam.z);rq.set(q.x,2,q.z,1).applyMatrix4(e.cp);if(d>170||d>14&&(rq.w<0||Math.abs(rq.x)>rq.w*1.1+9))continue;r.rf=Math.min(1,(r.rf||0)+dt*1.5);r.body.updateWorldMatrix(true,false);
 L.forEach((a,i)=>{const pi=a.pi??(a.pi=F.H.people.findIndex(p=>p.id==a.p)),b=pi*F.fr,o=a.o||(a.o={g:[1,.72,.42],g2:[1,.72,.42],m1:0,m2:0,lit:0,lean:0,seed:.13+i*.117,s:a.s||1,tint:a.c,glow:.15});rv.set(a.x,a.y,a.z).applyMatrix4(r.body.matrixWorld);o.pi=pi;o.x=rv.x;o.y=rv.y;o.z=rv.z;o.h=r.root.rotation.y+a.h*Math.PI/180;o.fade=r.rf;
  if(a.k<0){const C=F.of('idle'),c=C[a.i%C.length],f=(t*20+i*37)%c.n,j=Math.floor(f);o.r0=b+c.at+j;o.r1=b+c.at+(j+1)%c.n;o.w=f-j}else{o.r0=b+F.lie.at+a.k*2;o.r1=o.r0+1;const w=.5+.5*Math.sin(t*(.5+i*.07)+i*2.1);o.w=.02+.96*w*w*(3-2*w)}
  F.add(o,rv.distanceTo(e.cam))})}}
