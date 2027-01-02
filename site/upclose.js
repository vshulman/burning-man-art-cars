// Cars reworked for a close look: what glows and how, how dusty, and small helpers for their materials
import * as THREE from 'three';
import {BAA_GLOW} from './baaahs.js';
export const UPC=/^(may(face|hole|disc|win|hex|cloth|scr|to|tb|tr)|rh(led|flw|horn|spk|case|ply|in)|con(tim|wd|pt|fg)|baafrm)$|^gx[sg]$|^dp(side|duct|foil|foil2|body|dull)$|^lucy(skin|led)$|^(skin|eyed|sepsil|seppan|sepwht|sepzeb|dots)$/;
// the light that tubes throw on what is next to them is worked out when the car is built and sits in the alpha of the colour
export const UPC_DEFS=`
#ifdef USE_MAP
#define UPPIC texture2D(map,vMapUv).rgb
#else
#define UPPIC vec3(.2)
#endif
#if defined(USE_COLOR_ALPHA)
#define TUBE vColor.a
#else
#define TUBE .25
#endif
// round holes on a honeycomb, in metres. Near, real gaps; where they are smaller than a pixel the sheet just gets see-through evenly
float upHole(vec2 p,float P,float r){vec2 s=vec2(1.,1.7320508)*P,a=mod(p,s)-.5*s,b=mod(p+.5*s,s)-.5*s;float d=min(length(a),length(b)),w=max(length(dFdx(p)),length(dFdy(p)));return mix(clamp(.5-(d-r)/max(w,1e-5),0.,1.),.62,smoothstep(.35*P,.8*P,w));}`;
export const UPC_GLOW={
 // the mask: blue light inside the brow, orange everywhere else. The holes for the two screens are cut here, and the inside is plain dark board
 mayface:`{  if(!gl_FrontFacing&&vEP.x>3.)diffuseColor.rgb=vec3(.050,.041,.034)*(1.-.7*clamp(emissiveK,0.,1.));
  vec3 dc=diffuseColor.rgb,tx=UPPIC;float k=TUBE,lt=smoothstep(-.030,.006,tx.b-tx.r)*step(4.1,vEU.x*5.12)*step(vEU.y*5.12,3.),pn=smoothstep(.09,.26,dc.r-dc.b);roughnessFactor=mix(.84,.52,pn);
  float er=length(vec2(vEU.x*5.12-3.85,1.65-vEU.y*5.12));   // the glass in the middle of the ear
  vec3 c=vEP.y>3.08&&vEP.x>3.2&&vEP.y<3.9?vec3(.012,.028,1.)*(dot(dc,vec3(.45,.8,.5))+.07)*4.6:(dc+.012)*vec3(1.30,.40,.035);float q=smoothstep(.30,.97,k);e=c*(.035+2.6*q*q*q);
  if(er<.235)e=mix(vec3(.03,.34,1.)*.75,vec3(1.,.20,.02)*.5,smoothstep(.10,.30,dc.r-dc.b));
  e=(e+vec3(.02,.42,1.)*lt*1.15)*emissiveK*(gl_FrontFacing?1.:.0);diffuseColor.rgb*=1.-(vEP.y>3.08?.93:.84)*clamp(emissiveK,0.,1.);}`,
 maydisc:`{float g=dot(diffuseColor.rgb,vec3(.3,.5,.2)),l=smoothstep(.09,.25,g)*step(.5,abs(vON.z)),j=smoothstep(1.5,5.5,vEP.x-vEP.y*.6);e=(vec3(.016,.0006,.0003)*step(.5,abs(vON.z))+mix(vec3(1.,.085,.012),vec3(1.,.24,.022),j)*l*1.4)*emissiveK*(.86+.14*sin(uTime*1.3+vEP.x*1.7+vEP.y));diffuseColor.rgb*=1.-.6*clamp(emissiveK,0.,1.);}`,
 maywin:`{vec3 tx=UPPIC;float l=smoothstep(-.035,.006,tx.b-tx.r);e=mix(vec3(.001,.004,.014),vec3(.06,.50,1.),l)*emissiveK*(.9+.2*uBeat);diffuseColor.rgb*=1.-.55*clamp(emissiveK,0.,1.);}`,
 mayhex:`{float g=dot(diffuseColor.rgb,vec3(.3,.5,.2)),l=smoothstep(.10,.42,g);e=(mix(vec3(1.,.045,.006),vec3(1.,.11,.012),.5+.5*sin(vEP.x*.8+uTime*.35))*l*.62+vec3(.03,.001,.001))*emissiveK*(.40+.8*smoothstep(-.4,.9,sin(vEP.x*1.3+uTime*1.1)+sin(vEP.y*4.-uTime*.8+vEP.x*3.)*.6));diffuseColor.rgb*=1.-.6*clamp(emissiveK,0.,1.);}`,
 maycloth:`{float k=TUBE,n=clamp(emissiveK,0.,1.);if(vEP.x>2.6&&vEP.y<5.6){e=(vec3(.62,.012,.006)*(.012+.8*k)+vec3(1.,.085,.010)*k*k*k*1.3)*emissiveK;diffuseColor.rgb*=1.-.6*n;}else e=vEC*emissiveK*.30;}`,
 // the light tubes: white plastic by day, at night nothing but their own color
 mayto:`{e=vec3(1.,.165,.002)*emissiveK;diffuseColor.rgb*=1.-.97*clamp(emissiveK*2.,0.,1.);}`,
 maytb:`{e=vec3(.035,.030,1.)*emissiveK;diffuseColor.rgb*=1.-.97*clamp(emissiveK*2.,0.,1.);}`,
 maytr:`{e=vec3(1.,.032,.002)*emissiveK;diffuseColor.rgb*=1.-.97*clamp(emissiveK*2.,0.,1.);}`,
 // drilled sheet over the eyes and the mouth: seen through by day, lit amber from the front at night
 mayscr:`{float h=upHole(vEU,.021,.0078),n=clamp(emissiveK,0.,1.);bool f=gl_FrontFacing&&n>.3;if(h>.5&&!f)discard;e=f?vec3(1.,.20,.012)*emissiveK*(.50-.34*h):vec3(0.);}`};
// the few pieces of the mask that the rims of the two screen holes cross are cut out dot by dot; all others stay solid, which a graphics chip draws faster
UPC_GLOW.mayhole='{'+`if(vEP.x>4.4&&vEP.y<3.04&&vEP.y>2.1){vec2 q=vec2(vEU.x*5.12,3.99-vEU.y*5.12);vec2 A=vec2(.70,2.545),B=vec2(2.53,2.885),C=vec2(2.64,2.755),D=vec2(.80,2.145);
  #define SD(a,b) ((b.x-a.x)*(q.y-a.y)-(b.y-a.y)*(q.x-a.x))
  if(SD(A,B)<0.&&SD(B,C)<0.&&SD(C,D)<0.&&SD(D,A)<0.)discard;}
`+UPC_GLOW.mayface.slice(1);
// Robot Heart's screen: grey panels by day. At night soft discs of blue and violet drift along it, now and then it goes orange with a beating heart
UPC_GLOW.rhled=`{vec2 q=vEU*40.,c=(floor(q)+.5)/40.,f=fract(q)-.5;float fw=max(fwidth(q.x),fwidth(q.y)),px=mix(smoothstep(.46,.30,max(abs(f.x),abs(f.y))),.62,smoothstep(.25,.7,fw)),t=uTime;
  float pn=abs(fract(vEP.x/.5167+.13)-.5),n=texture2D(uNz,vec2(vEP.x*.9,vEP.y*.06)).r,n2=texture2D(uNz,vEP.xy*.35).g;
  diffuseColor.rgb=vec3(.058,.062,.068)*(.80+.5*n)*(1.-.35*(1.-px))+vec3(.060,.054,.044)*smoothstep(.45,.8,n2)*.7;diffuseColor.rgb*=1.-.85*clamp(emissiveK,0.,1.);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.16,.16,.155)*(1.-.8*clamp(emissiveK,0.,1.)),smoothstep(.488,.496,pn)*.55);
  float ph=smoothstep(.62,.70,fract(t/36.))*(1.-smoothstep(.93,1.,fract(t/36.)));vec3 A=mix(vec3(.002,.008,.13),vec3(.045,.002,.15),.5+.5*sin(c.x*1.1+t*.4));
  for(int k=0;k<2;k++){float K=float(k),S=2.2+K*1.9;vec2 g=c*S+vec2(t*(.10+.07*K)+K*3.7,sin(t*.13+K)*.4),i=floor(g),h=fract(sin(vec2(dot(i,vec2(127.1,311.7)),dot(i,vec2(269.5,183.3)))+K*9.)*43758.5);float d=length(fract(g)-.5-(h-.5)*.35),R=.20+.22*h.x,b=.5+.5*sin(t*(.6+h.y)+h.x*40.);
   vec3 C=h.y<.45?vec3(.03,.10,1.):h.y<.75?vec3(.34,.03,1.):h.y<.9?vec3(1.,.04,.45):vec3(.75,.80,1.);A+=C*C*smoothstep(R,R-.10,d)*b*(k==0?.95:.7);}
  vec2 hq=vec2(fract(c.x/2.2+t*.05)*2.2-1.1,c.y-.46)*2.5;float hy=hq.y*1.15-.55*sqrt(abs(hq.x)),hd=hq.x*hq.x+hy*hy,bt=1.+.25*uBeat;vec3 B=mix(vec3(1.,.17,.008)*(.34+.2*sin(c.x*2.-t)),vec3(1.,.02,.08)*1.5,smoothstep(.9*bt,.78*bt,hd));
  e=mix(A,B,ph)*px*emissiveK*smoothstep(.25,.9,emissiveK)*(1.+.6*uBeat);}`;
// pressed steel: a little sheen along the petals, duller where dust lies
UPC_GLOW.rhflw=`{float n=texture2D(uNz,vEP.xy*2.3+vEP.z).r;roughnessFactor=.50+.36*n;metalnessFactor=.30*(1.-n*.5);e=vec3(0.);}`;
// old cream paint inside the cab: hand grease low down, dust, dull patches
// steel frame between the wool panels: dusty grey by day, and at night black against the lit cloth
UPC_GLOW.baafrm=`diffuseColor.rgb*=mix(1.,.012,smoothstep(0.,.3,emissiveK));e=vec3(0.);`;
// the new Mayan Warrior: black steel and gold paint after days in the dust. Tan specks on the black, rust coming through the gold
const gxP='vec3 gn=abs(normalize(vON));vec2 p=gn.y>.6?vEP.xz:gn.x>gn.z?vEP.zy:vEP.xy;float fw=length(fwidth(p)),nr=smoothstep(.016,.004,fw),pa=bn(p*1.3)*.5+bn(p*4.3)*.3+bn(p*13.)*.2,sp=mix(.5,bn(p*88.)*.5+bn(p.yx*203.)*.5,nr);';
UPC_GLOW.gxs=`{${gxP}float t=mix(.86,.52,smoothstep(.25,.85,pa)),s=smoothstep(t-mix(.45,.05,nr),t+mix(.45,.09,nr),sp);diffuseColor.rgb=mix(diffuseColor.rgb*(.90+.24*pa),vec3(.36,.28,.17)*(.7+.5*sp),s*.42);roughnessFactor=mix(mix(.42,.62,pa),.95,s);metalnessFactor*=1.-s;if(vEP.x>7.7){float q=smoothstep(.30,.80,pa*.75+sp*.25);diffuseColor.rgb=mix(diffuseColor.rgb*vec3(1.05,1.12,.95),vec3(.30,.285,.225),.08+.42*q*q);roughnessFactor=.93;metalnessFactor=0.;}e=vec3(0.);}`;
// the gold panels are painted board, not metal: every panel its own tone, a film of playa dust that stops at a hard line, drips, fine scratches and chips
UPC_GLOW.gxg=`{vec3 on=normalize(vON),gn=abs(on);vec2 p=gn.y>.6?vEP.xz:gn.x>gn.z?vEP.zy:vEP.xy;float fw=length(fwidth(p)),nr=smoothstep(.014,.003,fw),ph=fract(sin(dot(floor(on*31.+.37),vec3(12.99,78.23,37.72)))*437.58);
 float A=bn(mat2(.91,.42,-.42,.91)*p*.72+ph*17.),B=bn(mat2(.80,.60,-.60,.80)*p*3.9),C=bn(mat2(.94,-.34,.34,.94)*p*23.),G=mix(.5,bn(p*150.),nr),st=bn(vec2(p.x*34.+A*3.,p.y*1.7+ph*9.)),f=A*.60+B*.20+C*.13+G*.07;
 float up=smoothstep(.25,.75,on.y),tide=smoothstep(.49+ph*.10,.53+ph*.10,f),film=tide*(1.-.75*smoothstep(.0,.22,f-.51-ph*.10)),run=smoothstep(.66,.80,st)*smoothstep(.30,.62,B);
 vec3 o=diffuseColor.rgb*mix(vec3(.74,.64,.46),vec3(1.00,.90,.70),ph)*(.80+.26*B+.16*(G-.5)),du=vec3(.62,.475,.335)*(.86+.28*G*C+.10*B);
 float d=clamp(.10+.17*film+.30*smoothstep(.35,.75,A)*(.5+B)+.20*run+.26*(C-.5)*B*2.+.74*up,0.,.93);o=mix(o,du,d);
 float sc=smoothstep(.80,.86,bn(vec2(p.x*120.+p.y*14.,p.y*2.6+ph*5.)))*nr*smoothstep(.45,.7,B),ch=smoothstep(.79,.86,G*.55+C*.45)*nr;o=mix(o,du*1.15,sc*.45);o=mix(o,vec3(.10,.075,.05),ch*.55);
 diffuseColor.rgb=o;roughnessFactor=mix(.74,.97,d);metalnessFactor=0.;e=vec3(0.);}`;
// RetroMan: rows of LEDs behind white plastic. Each row is a soft bright line, the rows end bluntly at the mouth, and some light creeps into the dark part
UPC_GLOW.pac=`{vec2 p=vec2(vEU.x,1.-vEU.y)*2.-1.;float mo=uPM.x,N=25.,ry=(floor(p.y*N)+.5)/N,rw=p.y*N-floor(p.y*N)-.5,fw=fwidth(p.y*N),nr=smoothstep(.55,.15,fw);vec2 g=vec2(p.x,mix(p.y,ry,.8*nr));
 float an=abs(atan(g.y,g.x+.02)),ra=length(g),w=.035/max(ra,.12),on=smoothstep(uPM.y-w,uPM.y+w,an),sp=smoothstep(uPM.y-.30/max(ra,.3),uPM.y,an);vec2 ep=g-vec2(.13,.50);on*=smoothstep(.075,.125,length(ep));sp*=mix(.4,1.,smoothstep(.02,.12,length(ep)));vec3 c=uPac0.rgb;
 if(mo>1.5){ivec2 q=ivec2(floor(vec2(g.x/.135+5.5,g.y/.135+4.)));int w8[8]=int[8](216,1285,1533,2047,886,508,136,260);on=(q.x>=0&&q.x<11&&q.y>=0&&q.y<8)?float((w8[q.y]>>q.x)&1):0.;sp=.35;}
 else if(mo>.5){vec2 b=g-vec2(-.42,.70);float r=max(1.-smoothstep(.13,.16,length(b*vec2(1.,1.25)-vec2(.17,.03))),1.-smoothstep(.13,.16,length(b*vec2(1.,1.25)+vec2(.17,-.03))));r=max(r,1.-smoothstep(.05,.08,length(b)));c=mix(c,vec3(1.,.02,.03),r);on=max(on,r);}
 float nt=smoothstep(.0,.3,emissiveK),sm=smoothstep(.0025,.006,abs(p.y-.125)),line=mix(.62,exp(-rw*rw*26.)*.95+.16,nr),dt=mix(1.,.86+.28*(.5+.5*cos(p.x*6.2832*62.)),smoothstep(.45,.12,fwidth(p.x*62.))*exp(-rw*rw*40.)),rm=1.-smoothstep(.90,.985,length(p));
 float du=bn(vEP.xy*3.1)*.6+bn(vEP.xy*11.)*.4,lo=smoothstep(-.35,-1.,p.y);vec3 base=vec3(.62,.61,.57)*(.86+.2*du);base=mix(base,vec3(.44,.37,.28),clamp(smoothstep(.52,.78,du)*.35+lo*.5,0.,.7));
 diffuseColor.rgb=diffuseColor.rgb*mix(base*mix(.52,1.,sp),base*.22+c*.66,on)*1.3*mix(1.,mix(.07,.20,on),nt)*mix(.55,1.,sm);roughnessFactor=.46+.3*du;
 vec3 hot=mix(c,vec3(dot(c,vec3(.35,.5,.15))+.35),mix(.16,.05,nt)*line);e=(hot*on*mix(.66+1.35*line,.40+.86*line,nt)*dt*mix(.55,1.,rm)+c*sp*(1.-on)*.045+vec3(.006))*emissiveK*mix(.45,1.,sm)*(1.+.5*(1.-nt))*(1.02-.16*dot(p,p))*(.94+.12*du);}`;
// The ghost: two white plastic light boxes, lit evenly from inside, a little darker where the sheets meet and along the outline
UPC_GLOW.gho=`{vec2 g=vec2(vEU.x,1.-vEU.y)*14.;vec3 c=uPac1.rgb;float sc=uPM.z,w=0.,k=0.;vec2 q=floor(g);for(int i=0;i<2;i++){float x=q.x-(i==0?2.:8.),y=q.y-6.;if(sc<.5){float in_=step(0.,x)*step(x,3.)*step(0.,y)*step(y,4.);if((x<.5||x>2.5)&&(y<.5||y>3.5))in_=0.;w=max(w,in_);k=max(k,step(2.,x)*step(x,3.)*step(1.,y)*step(y,2.));}else w=max(w,step(2.,x+float(i))*step(x+float(i),3.)*step(1.,y)*step(y,2.));}
 if(sc>.5&&q.x>0.&&q.x<13.&&abs(q.y-3.5)<1.){float z=mod(floor((q.x-1.)/2.),2.);w=max(w,1.-abs(q.y-3.-z));}
 const int R[14]=int[14](9009,14139,16383,16383,16383,16383,16383,16383,8190,8190,8190,4092,2040,480);float ed=0.;{vec2 h=g-.5;ivec2 b=ivec2(floor(h));vec2 f=fract(h);f=f*f*(3.-2.*f);for(int j=0;j<4;j++){ivec2 o=b+ivec2(j&1,j>>1);float v=(o.x<0||o.x>13||o.y<0||o.y>13)?0.:float((R[o.y]>>o.x)&1);ed+=v*((j&1)==1?f.x:1.-f.x)*((j>>1)==1?f.y:1.-f.y);}}
 float face=step(.5,abs(vON.z)),fl=mix(1.,smoothstep(.30,1.,ed),face),du=bn(vEP.xy*2.6+vEP.z)*.6+bn(vEP.xy*9.)*.4,lo=smoothstep(1.3,.15,vEP.y),seam=mix(1.,smoothstep(.006,.016,abs(vEP.y-1.605)),face),vs=mix(1.,smoothstep(.002,.006,abs(abs(vEP.x)-.615)),face*.5),hz=.5+.5*sin(vEP.y*7.4+1.)*sin(vEP.x*5.1+.7);
 vec3 ey=sc>.5?vec3(1.,.55,.30):vec3(.86,.93,1.10);float nt=smoothstep(0.,.3,emissiveK);vec3 bs=mix(c*.70+.012,vec3(.82),w)*(.90+.16*du);bs=mix(bs,vec3(.42,.35,.26),clamp(lo*.34*(.4+du),0.,.4));diffuseColor.rgb*=mix(bs,vec3(.018),k)*mix(1.,.16,nt)*mix(.45,1.,seam)*mix(.8,1.,vs);roughnessFactor=mix(.52,.70,du);
 vec3 dc=c*c*.75+c*.25,lc=mix(dc,c*mix(vec3(1.),c,.35)+vec3(dot(c,vec3(.006,.03,.01))),fl*(.45+.55*hz));e=mix(lc*mix(.42,1.0,fl)*(.80+.30*hz),ey*mix(.80,1.02,fl)*mix(.52,1.,nt),w)*mix(.72,1.,nt)*(1.-k)*mix(.35,1.,seam)*mix(.82,1.,vs)*(.95+.1*du)*(1.-.18*lo)*emissiveK*(sc>.5&&uPM.w>.5?1.6:1.);}`;
// Don't Panic: the painted side is lit by the two lamps over it. The vent hose is thin cloth that creases between its wires
for(const k of['dpfoil','dpfoil2'])UPC_GLOW[k]=`diffuseColor.rgb*=mix(vec3(1.),vec3(.12,.15,.26),smoothstep(0.,.3,emissiveK));e=vec3(0.);`;
for(const k of['dpbody','dpdull'])UPC_GLOW[k]=`diffuseColor.rgb*=mix(1.,.38,smoothstep(0.,.3,emissiveK));e=vec3(0.);`;
UPC_GLOW.dpside=`{diffuseColor.rgb*=mix(1.,.42,smoothstep(0.,.3,emissiveK));float a=exp(-pow(vEP.x+3.25,2.)*.55),b=exp(-pow(vEP.x+1.35,2.)*.55),l=(a+b)*(.35+.65*smoothstep(1.,3.2,vEP.y))+.16;e=diffuseColor.rgb*vec3(1.,.90,.76)*l*emissiveK*.95;}`;
UPC_GLOW.dpduct=`{float nr=smoothstep(.012,.003,length(fwidth(vEP))),a=bn(vec2(vEP.x*13.+vEP.y*9.,vEP.z*31.+vEP.y*17.)),b=bn(vec2(vEP.x*47.-vEP.y*23.,vEP.z*58.)),h=(abs(a-.5)*.030+b*.006)*nr;
 vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),r1=cross(sy,normal),r2=cross(normal,sx);float dt=dot(sx,r1);normal=normalize(abs(dt)*normal-sign(dt)*(dFdx(h)*r1+dFdy(h)*r2)*.8);
 float s=bn(vEP.xy*3.+vEP.z);diffuseColor.rgb*=(.82+.34*a)*mix(vec3(.80,.74,.70),vec3(1.06),s);e=diffuseColor.rgb*emissiveK*.05;}`;
// Sepia Lux. The eye is a dome with a projector behind it: a yellow iris full of grain, a violet starburst round the wavy pupil, streaks of blue and green outside. Now and then blue threads of light. The rim stays a mirror
UPC_GLOW.eyed=`{diffuseColor.rgb*=mix(1.,.22,smoothstep(0.,.3,emissiveK)*smoothstep(1.,.88,length(vEU*2.-1.)));vec2 q=vec2(vEU.x,1.-vEU.y)*2.-1.;float t=uTime,r=length(q);vec2 g=q-vec2(.11*sin(t*.31)+.05*sin(t*.83),.06*sin(t*.23));float gr=bn(g*34.)*.55+bn(g*83.)*.45,an=atan(g.y,g.x);
 vec3 ye=mix(vec3(.34,.30,.004),vec3(1.,.92,.05),gr)*(.55+.45*gr),ou=mix(vec3(.004,.09,.62),vec3(.02,.55,.34),smoothstep(.3,.7,bn(vec2(an*3.,r*6.))))*(.30+1.*bn(vec2(an*26.,r*9.)));
 float ir=smoothstep(.70,.58,length(g*vec2(.92,1.30))+.10*(bn(g*8.)-.5)),w=g.y-.02-.10*cos(g.x*8.2),wd=.075+.05*max(0.,1.-g.x*g.x*4.),pd=max(abs(w)-wd*sqrt(max(0.,1.-g.x*g.x*3.1)),abs(g.x)-.56),pu=smoothstep(.0,.03,pd),ha=exp(-max(pd,0.)*7.5),ry=bn(vec2(an*17.,r*2.5-t*.3));
 vec3 A=mix(ou,ye,ir);A=mix(A,mix(vec3(.10,.008,.62),vec3(.52,.46,1.),ry*ry*ha),ha*(.55+.45*ry));A=mix(vec3(.012,.012,.02),A,pu);
 vec2 p=q*2.6+vec2(t*.07,-t*.05);p+=.7*vec2(bn(p*1.3+t*.11),bn(p*1.3-t*.09+7.));float l1=abs(bn(p*1.9)-.5),l2=abs(bn(p*2.7+9.)-.5),l3=abs(bn(p.yx*1.4+3.)-.5);vec3 B=vec3(.05,.10,1.)*(exp(-l1*26.)+exp(-l3*30.)*.8)+vec3(.30,.03,.90)*exp(-l2*22.)*.8+vec3(.5,.6,1.)*(exp(-l1*95.)+exp(-l3*110.))*.7+vec3(.002,.006,.07);
 e=mix(A,B,smoothstep(.60,.68,fract(t/46.))*(1.-smoothstep(.93,1.,fract(t/46.))))*emissiveK*.62*smoothstep(.95,.86,r)*(1.+.3*uBeat);}`;
UPC_GLOW.sepwht=`diffuseColor.rgb*=mix(1.,.16,smoothstep(0.,.3,emissiveK));e=vec3(0.);`;
// the plate behind the suckers: violet petals, black between them
UPC_GLOW.seppan=`{vec2 q=vEU;q.y/=.86;float r=length(q),a=atan(q.y,q.x)-.417*(r-.07),pe=smoothstep(-.55,.25,cos(a*11.)+.35*smoothstep(.35,.0,r));e=vec3(.20,.012,.62)*pe*emissiveK*.42*smoothstep(1.05,.55,r);}`;
// the boat below the fins: dull silver sheet with a breath of colour by day. At night it picks up the light of the fins over it
UPC_GLOW.sepsil=`{float a=dot(normalize(vCO-vO),normalize(vON+vec3(.25*sin(vO.x*2.3),.3*sin(vO.y*7.+vO.x),0.))),n=texture2D(uNz,vEP.xy*vec2(.45,.9)).r,m=texture2D(uNz,vEP.xy*vec2(1.7,3.1)).g;diffuseColor.rgb*=(.94+.34*n+.18*m)*mix(vec3(1.),.72+.40*cos(6.283*(a*1.3+vO.x*.08+vec3(0.,.33,.67))),.22);roughnessFactor=.36+.24*m;metalnessFactor*=.62;e=vec3(0.);}`;
UPC_GLOW.rhin=`{float n=texture2D(uNz,vEP.xy*.55+vEP.zx*.37).r,m=texture2D(uNz,vEP.zy*1.9+vEP.x*.7).g;diffuseColor.rgb*=mix(vec3(.50,.45,.38),vec3(1.04,1.02,.98),smoothstep(.25,.65,n*.65+m*.35))*mix(.62,1.,smoothstep(.95,1.9,vEP.y));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.10,.065,.045),smoothstep(.66,.70,texture2D(uNz,vEP.zy*5.3+vEP.x*3.1).g*.7+n*.3)*.6);roughnessFactor=.62+.3*n;e=vec3(0.);}`;
export const UPC_EMIT={sepwht:1,dpfoil:1,dpfoil2:1,dpbody:1,dpdull:1,seppan:1,sepsil:1,lucyled:1,dpside:1,dpduct:1,gxs:1,gxg:1,baafrm:1,rhin:1,rhled:1,rhflw:1,mayto:1,maytb:1,maytr:1,mayface:1,mayhole:1,maydisc:1,maywin:1,mayhex:1,maycloth:1,mayscr:1};
export const UPC_DUST={sepsil:.16,seppan:.1,gxs:.22,gxg:.26,mayface:.22,mayhole:.22,maydisc:.24,maywin:.12,mayhex:.30,maycloth:.22,mayscr:.2,rhled:.10,rhflw:.24,rhhorn:.34,rhspk:.34,rhcase:.4,rhply:.45,rhin:.22,contim:.30,baafrm:.30,conwd:.34,conpt:.30,confg:.34};
export function upcMat(m,nm){if(nm in UPC_GLOW)m.emissive.set(1,1,1);if(/^may[^t]/.test(nm)&&nm!='mayscr')m.color.multiplyScalar(1.12);if(nm=='maycloth'||nm=='mayface'||nm=='mayhole'||nm=='mayscr'){m.side=THREE.DoubleSide;m.shadowSide=THREE.DoubleSide}if(nm=='maycloth')m.sheen=0;if(nm=='lucyskin')m.normalScale.setScalar(.60);if(nm=='contim')m.color.multiplyScalar(1.22);if(nm=='baafrm')m.color.setRGB(.88,.86,.80);if(nm=='conwd')m.color.setRGB(.92,1.04,1.16);if(nm=='rhflw'||nm=='rhin'||nm=='sepzeb')m.side=THREE.DoubleSide;if(nm=='skin')m.color.setRGB(.90,.90,.90);if(nm=='seppan'||nm=='dots')m.side=m.shadowSide=THREE.FrontSide}

// The sheep's wool: thick grey-white felt, pulled over the frame so that it gathers along the edges, with playa dust in it. At night the fibres show against the light from behind
// smooth random dots: 256 x 256 random numbers in a picture, read with one look instead of working out four of them for every dot
export const uWh={value:(()=>{const d=new Uint8Array(65536);let s=7;for(let i=0;i<65536;i++){s=(s*16807)%2147483647;d[i]=s>>>8&255}const t=new THREE.DataTexture(d,256,256,THREE.RedFormat);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;return t})()};
const BN='uniform sampler2D uWh;float bn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return textureLod(uWh,(i+f+.5)/256.,0.).r;}';export const UPB_DEFS=BN;
const spk=BAA_GLOW.baapanel.match(/float sp=(\([^;]*?\)\?1\.:0\.);/)[1];
BAA_GLOW.baapanel=BAA_GLOW.baapanel.slice(0,BAA_GLOW.baapanel.indexOf('float sp='))+`float sp=${spk};
 {vec2 gx=dFdx(g),gy=dFdy(g);float dx=dFdx(d),dy=dFdy(d),D=gx.x*gy.y-gx.y*gy.x;vec2 G=vec2(dx*gy.y-dy*gx.y,dy*gx.x-dx*gy.x)/(abs(D)<1e-12?1e-12:D);float gl=length(G);vec2 T=gl>1e-3?vec2(-G.y,G.x)/gl:vec2(1.,0.);
 float al=dot(g,T),fw=length(gx)+length(gy),nr=smoothstep(.02,.004,fw);
 vec2 w1=g*mat2(.8,.6,-.6,.8);float fb=bn(w1*11.)*.55+bn(g*29.)*.45,fi=bn(vec2(w1.x*190.,w1.y*70.))*.5+bn(vec2(g.x*60.,g.y*170.))*.5;fi=mix(.5,smoothstep(.15,.85,fi),nr);float bl=texture2D(uNz,g*.42+id*.13).r,cr=texture2D(uNz,vec2(al*1.9+id*.31,d*.35)).r,st=texture2D(uNz,vec2(g.x*1.1+id*.37,g.y*.09)).g;
 float pull=exp(-d*7.),h=(.0016*fi+.0030*fb)*nr+.022*cr*pull*smoothstep(.0,.03,d)*smoothstep(.06,.012,fw)+.010*bl;
 vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),r1=cross(sy,normal),r2=cross(normal,sx);float dt=dot(sx,r1);vec3 gr=sign(dt)*(dFdx(h)*r1+dFdy(h)*r2);normal=normalize(abs(dt)*normal-gr*.85);
 diffuseColor.rgb*=(.80+.22*fb+.16*fi)*(.90+.18*bl)*mix(1.,.80+.34*cr,pull*.8);
 float dirt=clamp(smoothstep(.52,.72,st*.6+bl*.4)*.30+smoothstep(2.2,.5,vEP.y)*.34*(.5+bl)+smoothstep(.03,.0,d)*.12,0.,.8);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.40,.335,.255)*(.8+.4*fb),dirt*.62)*mix(1.,.30,nt);
 vec3 c=baa(uBA.x,id,d,vEP,g,uTime,nz,uBeat,sp);if(uBA.z>0.)c=mix(c,baa(uBA.y,id,d,vEP,g,uTime,nz,uBeat,sp),uBA.z);c*=mix(1.,.36+.95*fi+.35*fb,max(nr,.35))*(.78+.5*cr*pull)*(.86+.8*exp(-d*11.));
 e=max(mix(vec3(dot(c,vec3(.3,.6,.1))),c,1.15),0.)*emissiveK*smoothstep(.0,.03,d)*(gl_FrontFacing?1.:1.5);}`;

// Lucy: stretched vinyl film. Its colour turns from violet over teal to green with the angle, so every crisp fold shows another colour. Worn grey where the sun and the dust got at it
UPC_GLOW.lucyled=`vec3 c=lc(vEU,vEP,uTime);float nt=smoothstep(0.,.3,emissiveK);diffuseColor.rgb*=mix(1.,.3,nt);e=mix(c,vec3(dot(c,vec3(.45))+.08),.20)*emissiveK*.72*(1.+uBeat*.55);`;
export const upLucy=f=>f.replace('#include <color_fragment>','diffuseColor.rgb=vec3(0.);').replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
{float dd=clamp(1.-metalnessFactor/metalness,0.,1.);float ao=vEC.r,fi=clamp(2.*(1.-vEC.g/max(vEC.r,.01)),0.,1.),id=floor(vEU.x/4.),h=fract(sin(id*12.9898+4.1)*43758.5453),cv=abs(dot(normal,normalize(vViewPosition)));
 vec2 p=vO.xy*1.3+vO.z*.9;float wr=bn(p*2.1)*.5+bn(p*6.7)*.3+bn(p*vec2(31.,23.))*.2,scr=smoothstep(.60,.84,wr),lo=smoothstep(1.5,.5,vO.y);
 float w=.5+.5*sin(6.2832*(cv*.62+h*.52+.10*sin(vO.x*1.3+vO.y*2.1+h*9.)));
 vec3 c=mix(vec3(.020,.10,.60),mix(vec3(.012,.36,.62),vec3(.05,.64,.28),smoothstep(.26,.74,w)),smoothstep(.02,.42,w));
 float wn=smoothstep(.25,.8,fi);fi=clamp(fi*1.3-.35*(1.-wr)+scr*.34+lo*.15,0.,1.);c=mix(c*(.80+.4*wr),mix(vec3(.36,.345,.33),vec3(.40,.335,.265)*(.72+.5*wr),wn),fi*mix(.78,.95,wn));diffuseColor.rgb+=c*ao*(1.-dd);metalnessFactor=mix(.84,mix(.30,.04,wn),fi)*(1.-dd);roughnessFactor=mix(mix(.15+.13*wr,mix(.64,.86,wn),fi),.95,dd);}`);
