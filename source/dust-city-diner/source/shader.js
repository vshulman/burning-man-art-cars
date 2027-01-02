/*DINER*/// The Dust City Diner. Everything that shines is worked out from where it is on the trailer: eight small lamps on the counter, a strip under its edge, three lamps over the kitchen, and the red glow behind the letters.
// l: a place on the trailer, x to the right, y up, z towards the guests
const DCH='\nuniform vec4 uDc;uniform sampler2D uDA,uDW;vec3 dcl_,dcn_;float dcT=0.,dcH=0.;vec3 dcC=vec3(1.);vec3 dcr(vec3 w){return vec3(w.x*uDc.z-w.z*uDc.w,w.y,w.x*uDc.w+w.z*uDc.z);}\n';
const DCE=`{dcl_=dcr(vAw-vec3(uDc.x,0.,uDc.y));dcn_=dcr(inverseTransformDirection(normal,viewMatrix));vec3 l=dcl_;int k=int(dc_*50.+.5);
 if(k==45){// the sign: letters stand in front of it, far away they are only painted. Behind them red light
  vec4 a=texture2D(uDA,vec2((l.x+1.5)/3.,1.-(l.y-2.95)/3.));float h=a.r,on=(1.-a.g)*(1.-a.b)*step(0.,dcn_.z);diffuseColor.rgb=mix(mix(diffuseColor.rgb,vec3(.018,.020,.10),a.b),vec3(.03),a.g);
  vec3 c=mix(vec3(1.,.010,.003),vec3(1.,.21,.018),smoothstep(.35,1.,h));totalEmissiveRadiance+=c*(h*h*3.4+h*.5+.04)*on*uNight*1.15;diffuseColor.rgb*=mix(1.,.45,uNight);}
 else if(k==46){// ribbed glass shades
  float f=fwidth(vAu.x),r=mix(.5+.5*cos(vAu.x*6.2832),.5,smoothstep(.25,.7,f)),v=clamp(vAu.y,0.,1.),in_=step(dcn_.y,0.);diffuseColor.rgb*=.62+.42*r;totalEmissiveRadiance+=vec3(.80,.92,1.)*(mix(1.5,.05,smoothstep(0.,.62,v))*(.25+1.1*r)+in_*.55)*uNight*.34;diffuseColor.rgb*=mix(1.,.25,uNight);}
 else if(k==47)totalEmissiveRadiance+=vec3(.88,.95,1.)*(.10+5.5*uNight);
 else if(k==48)totalEmissiveRadiance+=vec3(.42,.90,1.)*(.05+2.6*uNight);
 else if(k==41){float s_=abs(dcn_.x)>abs(dcn_.z)?l.z*sign(dcn_.x)+9.:l.x+20.,id=floor(s_/.56),f=fract(sin(id*12.99)*43758.5);diffuseColor.rgb=mix(diffuseColor.rgb*vec3(1.95,1.95,3.6),vec3(1.0,.74,.27),.82)*(.90+.16*f);}
 else if(k==44){float t=texture2D(uDA,vec2(20.+256.*vAu.x,12.+325.*(1.-vAu.y))/1024.).g;diffuseColor.rgb=mix(vec3(.02,.024,.024),vec3(.62),t);}
 else if(k==40){vec2 u=vAu;bool q=u.x<.40&&u.y>.4615;float s=mod(floor(u.y*13.),2.);vec3 c=s<.5?vec3(.36,.022,.030):vec3(.62,.57,.48);if(q){vec2 g=vec2(u.x/.40*8.,(u.y-.4615)/.5385*6.);vec2 e=(fract(g)-.5)*vec2(.065,.066);float r=length(e),an=atan(e.x,e.y),st=.0135+.0075*cos(an*5.);c=mix(vec3(.022,.032,.11),vec3(.62,.58,.50),1.-smoothstep(st-.002,st+.002+fwidth(r),r));}diffuseColor.rgb*=c*1.05;}
 else if(k==43){vec2 q=l.xy/.0115;float f=max(fwidth(q.x),fwidth(q.y)),p=sin(q.x*3.1416)*sin(q.y*3.1416)*(1.-smoothstep(.25,.9,f));diffuseColor.rgb*=.62*(1.+.42*p);roughnessFactor=clamp(roughnessFactor+.34-.10*p,.52,1.);metalnessFactor*=.55;}
 else if(k==42){float g=texture2D(uG,l.xz*.37).g,s=texture2D(uG,l.xz*vec2(1.9,.5)).g;roughnessFactor=clamp(roughnessFactor+(g-.5)*.22+(s-.5)*.10,.10,1.);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.42,.34,.25),.16*smoothstep(.45,.75,g)*step(.5,dcn_.y));}
}`;
const DCL=`{// by day the pale ground throws light up under the counter
 bool y_=int(dc_*50.+.5)==41;float b=(1.-uNight)*smoothstep(1.74,1.55,dcl_.y)*(int(dc_*50.+.5)==50?.35:1.)*(1.-.9*max(dcn_.y,0.));reflectedLight.indirectDiffuse*=1.+b*(y_?vec3(4.2,3.7,2.9):vec3(.9,.8,.6));if(y_)reflectedLight.directDiffuse*=1.+.35*b;}
if(uNight>.01){const vec2 DP[8]=vec2[8](LAMPS_);float G=0.;vec3 l=dcl_,n=dcn_,v=dcr(normalize(cameraPosition-vAw)),E=vec3(0.),S=vec3(0.);float a=mix(260.,6.,sqrt(material.roughness)),am=a*.035+.25;
 bool top=(l.y>1.72&&l.y<1.765&&n.y>.8);vec3 rf=reflect(-v,vec3(0.,1.,0.));bool pit=abs(l.x)<1.02&&l.z<2.26&&l.z>-1.9;
 if(l.y<2.75)for(int i=0;i<8;i++){vec3 d=vec3(DP[i].x,2.11,DP[i].y)-l;float q=dot(d,d);if(q>12.)continue;vec3 u=d*inversesqrt(q+1e-5);float s=mix(.26,1.,smoothstep(-.35,.12,u.y));
  // the counter itself is in the way of what is below it
  if(l.y<1.69){vec2 p=DP[i]-d.xz*(-.37/max(d.y,.37))*-1.;if(abs(p.x)<1.25&&p.y<2.5&&p.y>-1.2&&!(abs(p.x)<.58&&p.y<1.72))s*=.05;}
  float nl=dot(n,u),w=s/(q+.035);if(top)w*=clamp(.62/(q+.20),.25,1.9);E+=vec3(.84,.93,1.)*max(nl*.92+.08,0.)*w*(top?.105:.13);if(nl>0.&&!top)S+=vec3(.84,.93,1.)*pow(max(dot(n,normalize(u+v)),0.),a)*am*w*.13;
  // the polished counter shows every lamp as a long soft streak that runs towards you
  if(top){vec2 h=normalize(rf.xz),e=DP[i]-l.xz;float al=dot(e,h),sd=abs(e.x*h.y-e.y*h.x),hi=max(.12,rf.y*al/max(length(rf.xz),.05)),wd=.045+.07*max(al,0.);if(al>.02)G+=exp(-sd*sd/(wd*wd))*smoothstep(1.6,.25,hi)*smoothstep(3.2,.3,al)*(.55+.45*smoothstep(.55,.33,abs(hi-.37)));}}
 if(l.y<1.70&&!pit){// the strip under the edge of the counter
  vec2 b=vec2(1.17,2.41),c=vec2(l.x,l.z),p=clamp(c,vec2(-b.x,-1.8),b);if(abs(c.x)<b.x&&c.y<b.y)p=b.x-abs(c.x)<b.y-c.y?vec2(sign(c.x)*b.x,c.y):vec2(c.x,b.y);vec3 d=vec3(p.x,1.685,p.y)-l;float q=length(d);E+=vec3(1.,.96,.84)*max(dot(n,d/(q+1e-4))*.72+.28,0.)*.62/(q+.20)*smoothstep(3.2,.4,q);}
 if(l.y<3.0&&l.z<1.)for(int i=0;i<3;i++){vec3 d=vec3(float(i-1)*.85,3.0,-1.48)-l;float q=dot(d,d);vec3 u=d*inversesqrt(q+1e-5);float w=smoothstep(.10,.75,u.y)/(q+.06);if(l.y<1.66)w*=.25;E+=vec3(.86,.94,1.)*max(dot(n,u)*.95+.05,0.)*w*.42;S+=vec3(.86,.94,1.)*pow(max(dot(n,normalize(u+v)),0.),a)*am*w*.30*step(0.,dot(n,u));}
 reflectedLight.directDiffuse+=E*uNight*mix(material.diffuseColor,material.diffuseContribution,step(dcH,2.5)*step(1.5,dcH))*1.15;reflectedLight.directSpecular+=min(S*mix(1.,.30,metalnessFactor),vec3(3.))*uNight*material.specularColor+vec3(.84,.93,1.)*min(G,1.1)*uNight*(.13+1.05*pow(1.-max(v.y,0.),4.));}`;
// Close up only: how all of it has aged. Wiped and scratched counter, dust in every corner, worn paint, vinyl, pressed metal, toast, glass
const DCW=`{vec3 l=dcl_,n=dcn_;int k=int(dc_*50.+.5),sb=k==50?int(pv.r*10.+.5):0;vec2 pu=abs(n.y)>.62?l.xz:abs(n.x)>abs(n.z)?l.zy:l.xy;
 vec3 w1=texture2D(uDW,pu*.93).rgb,w2=texture2D(uDW,pu*.31+.37).rgb,w3=texture2D(uDW,pu*3.7+.61).rgb;const vec3 DU=vec3(.43,.345,.25);float near_=1.-smoothstep(5.,13.,dn),occ=clamp(1.-vColor.a*1.25,0.,1.),h=0.,dust=0.;vec3 c=diffuseColor.rgb;
 float upw=smoothstep(.35,.95,n.y);
 if(k==42){// painted wood, wiped ten thousand times: the rag's big arcs of dust, cloudy and scratched, dull where elbows rest, bare at the edge
  float ox=1.25-.019*(2.34-l.z),de=min(ox-abs(l.x),2.49-l.z),top_=step(.5,n.y),hz=smoothstep(.30,.95,w2.g*.75+w1.g*.45),chip=smoothstep(.014,-.006,de-(w3.g*.55+w1.g*.75-.56)*.11)*step(l.y,1.77);
  float wipe=0.;vec2 g0=l.xz/.62;for(int i=0;i<4;i++){vec2 c0=floor(g0-.5)+vec2(i&1,i>>1),h0=fract(sin(vec2(dot(c0,vec2(12.99,78.23)),dot(c0,vec2(39.35,11.14))))*43758.5),q0=(g0-c0-.25-.5*h0)*.62;float r0=length(q0),a0=atan(q0.y,q0.x),on=smoothstep(.46,.20,r0)*smoothstep(.03,.16,r0)*smoothstep(-.35,.55,sin(a0+h0.x*6.28));
   float st=texture2D(uDW,vec2(r0*2.3+h0.x,a0*.035+h0.y)).g*.6+texture2D(uDW,vec2(r0*7.1+h0.y,a0*.05)).g*.6;wipe=max(wipe,on*smoothstep(.34,.86,st)*(.45+.55*h0.y));}
  float elb=smoothstep(.40,.22,de)*smoothstep(.03,.12,de)*(.45+.55*smoothstep(.3,.8,w2.g));
  c=c*(.52+.56*w2.g)*(1.-.20*smoothstep(.55,.95,w1.g));c=mix(c*.80,vec3(.34,.14,.12),.06*hz+.13*w1.r);c=mix(c,vec3(.34,.075,.075),.62*elb*top_);c=mix(c,mix(vec3(.13,.055,.04),vec3(.36,.24,.14),step(.38,w3.b+.25*w1.g)),chip*.92);dust=top_*(.04*hz+.62*wipe+.10*smoothstep(.45,.8,w2.g))+.25*occ+.12*(1.-top_);
  roughnessFactor=clamp(.17+.20*hz+.30*w1.r+.10*w3.g+.4*chip+.22*elb+.30*wipe,.13,.9);h=-.00022*w1.r+.00012*w3.b-.0012*chip;}
 else if(k==41){// yellow plywood: faded, kicked and scuffed below, rubbed through to the wood here and there
  float lo=smoothstep(1.30,.78,l.y),sc=smoothstep(.55,.85,texture2D(uDW,pu*vec2(1.3,.55)+.2).r+.35*lo*w1.g),rb=smoothstep(.80,.93,w1.g*.55+w3.g*.34+.20*lo*w2.g+.10*w3.b);
  c*=.94+.42*w2.g;c=mix(c,c*vec3(.80,.72,.62),.85*smoothstep(.42,.85,texture2D(uDW,vec2(pu.x*1.9,l.y*.16)).g));c=mix(c,vec3(.13,.10,.07),.42*sc*lo);c=mix(c,vec3(.44,.33,.20)*(.7+.5*w3.r),rb*.85);dust=clamp(1.05*smoothstep(1.24,.72,l.y+.16*(w2.g-.5)+.10*(w1.g-.5))*(.55+.6*w1.g),0.,.72)+.30*occ+.05;c=mix(c,vec3(.66,.50,.24),.22*smoothstep(.35,.8,w2.g));
  roughnessFactor=clamp(.44+.22*w1.g+.3*rb,.3,1.);h=.00035*w3.b-.0007*rb;}
 else if(sb==1){// vinyl seats, each worn in its own way: dull and dusty, rubbed shiny where people sit, cracked down to the cloth, some of them split
  const vec2 SP[15]=vec2[15](STOOLS_);vec2 q=vec2(9.);float id=0.;for(int i=0;i<15;i++){vec2 d=l.xz-SP[i];if(dot(d,d)<dot(q,q)){q=d;id=float(i);}}
  vec3 H=fract(sin(id*vec3(12.99,78.23,39.35)+vec3(1.7,4.1,2.3))*43758.5);float r=length(q)/.1945,an=atan(q.y,q.x),up=smoothstep(.15,.6,n.y),g=texture2D(uDW,pu*7.1).b;
  vec2 uq=up>.5?q:vec2(an*.1945,l.y),t0=uq+H.xy*7.;vec3 a1=texture2D(uDW,t0*1.9).rgb,a2=texture2D(uDW,t0*5.3+.3).rgb;
  // where they sit: off the middle, a bit different on every stool
  float sit=smoothstep(.92,.30,length(q/.1945-(H.xy-.5)*.35)+(a1.g-.5)*.5)*up;
  // cracks: a net of cells, open along the rim and the folds
  vec2 cu=(uq+vec2(a2.g,a1.g)*.012)*vec2(78.,up>.5?78.:50.),ci=floor(cu);float m1=9.,m2=9.;for(int i=0;i<9;i++){vec2 c0=vec2(i%3-1,i/3-1),o=c0+fract(sin(vec2(dot(ci+c0,vec2(12.99,78.23)),dot(ci+c0,vec2(39.35,11.14))))*437.58)-fract(cu);float d=dot(o,o);if(d<m1){m2=m1;m1=d;}else m2=min(m2,d);}
  float ed_=sqrt(m2)-sqrt(m1),fc=1.-smoothstep(.25,.9,fwidth(cu.x)),wear=smoothstep(.40,.78,a1.g*.62+.34*smoothstep(.55,.98,r)*up+.22*H.z-.10+.18*(1.-up)),cr=smoothstep(.16,.03,ed_-.05*a2.g)*wear;cr=mix(.35*wear,cr,fc);
  float fl=smoothstep(.72,.90,a2.g*.55+a1.r*.25+.30*wear)*wear;
  // a split seam with the padding showing, on every third one or so
  float sp=0.,se=0.;if(H.x>.55&&up>.3){float b0=H.y*6.28,cs=cos(b0),sn=sin(b0);vec2 w=vec2(cs*q.x+sn*q.y,-sn*q.x+cs*q.y);float x=(w.x-.095)/(.045+.03*H.z),wd=.0075*(1.-x*x)*(.25+1.3*a2.g),d=abs(w.y-.006*x*x-.010*(a1.g-.5)-.006*(a2.g-.5));if(abs(x)<1.){sp=smoothstep(wd,wd*.55,d);se=smoothstep(wd+.007,wd,d)*(1.-sp);}}
  c*=vec3(.66,.60,.66)*(.58+.42*a1.g)*mix(.85,1.15,H.z);c=mix(c,vec3(.34,.095,.075),.30*smoothstep(.35,.85,a1.g*.6+a2.g*.4)*(1.-sit*.7)*up);c=mix(c,c*.62,sit*.45);
  c=mix(c,vec3(.42,.17,.13),.42*a1.r*(1.-.5*up));c=mix(c,vec3(.07,.03,.025),.45*smoothstep(.55,.85,a2.g*.6+a1.b*.4)*(1.-up));c=mix(c,c*.28,cr*.85);c=mix(c,mix(vec3(.56,.44,.33),vec3(.36,.22,.17),a2.g),fl*.85);c=mix(c,c*.5,se);c=mix(c,mix(vec3(.05,.03,.02),vec3(.46,.34,.19),smoothstep(.3,.75,a2.g))*(.6+.6*a1.g),sp);
  float pip=smoothstep(.006,.0,abs(l.y-1.4005))*step(.9,r);c=mix(c,vec3(.38,.16,.12),pip*.5*smoothstep(.4,.7,a2.g));
  float seam=smoothstep(.014,.002,abs(l.y-1.4095))*step(.93,r);dust=.07+up*(1.-sit)*(.05+.55*smoothstep(.48,1.,a1.g*.8+a2.g*.35))+.34*seam*(.5+.7*a2.g)+.20*sit*a2.g*a1.g+(1.-up)*.22*smoothstep(1.40,1.345,l.y)*a1.g+.25*occ;
  roughnessFactor=clamp(.50-.20*sit+.14*(1.-g)+.3*fl+.5*sp,.22,.95);
  h=.00030*g-.0009*cr-.0005*fl-.006*sp+.0016*se+up*.0011*sin(an*(17.+floor(H.y*6.))+a1.g*5.)*smoothstep(.72,.96,r);}
 else if(sb==2){// pressed aluminium band: small diamonds, tarnished, knocked about, rust under the screws
  vec2 q=vec2(vAu.x*92.,vAu.y*78.);float a=abs(fract(q.x+q.y)-.5),b=abs(fract(q.x-q.y)-.5),f=1.-smoothstep(.25,.6,fwidth(q.y)),d=smoothstep(.0,.34,min(a,b));d=mix(.5,d,f);float tn=smoothstep(.40,.80,w1.g*.6+w3.g*.4),fa=fract(vAu.x*6.+.02),ru=smoothstep(.085,.0,abs(fa-.3+.02*w3.g))*smoothstep(.25,.9,w3.g+.3*w1.g);
  float kn=smoothstep(.62,.80,w2.g*.5+w1.g*.5);d=mix(d,.25,kn*.8);c*=.50+.55*d;c*=.70+.40*w1.g;c=mix(c,vec3(.20,.17,.13),.50*tn);c=mix(c,vec3(.17,.065,.022),.55*ru);h=.0010*d-.0035*kn;dust=.20+.30*w1.g+.4*occ;roughnessFactor=.36+.26*w1.g+.2*ru;metalnessFactor=.85*(1.-.6*max(tn*.6,ru));}
 else if(sb==3){// toasted bread and crust: browned in patches, nearly black here and there, pale where the pan didn't reach, full of small holes
  float m=texture2D(uDW,pu*6.3+.1).g,m2=texture2D(uDW,pu*2.7+.43).g,g=texture2D(uDW,pu*11.).b,br=smoothstep(.10,.66,m*.55+m2*.45+(g-.5)*.22);bool ch=c.r>c.b*6.5&&c.r>.45;
  if(ch){c*=.80+.35*m;h=.0003*g;roughnessFactor=.30;}else{vec3 pale=vec3(.62,.37,.13),dark=vec3(.115,.040,.013);c=mix(pale,vec3(.36,.15,.042),smoothstep(0.,.45,br));c=mix(c,dark,smoothstep(.5,1.,br)*.85);c=mix(vec3(.60,.42,.21)*(.6+.5*m),c,.25+.75*upw);c*=.55+.65*g;h=.0019*g+.0012*m;roughnessFactor=.62+.25*(1.-br);}}
 else if(sb==4||sb==6){// glass, full or empty. What is behind it shines through, see below
  dcT=sb==4?.55:0.;dcC=sb==4?c*1.25:vec3(1.);if(sb==4){float nz=abs(dot(normalize(vViewPosition),normal)),og=step(.3,c.r)*step(c.b*8.,c.r);c*=mix(.55,mix(.75,1.75,nz*nz)*(.80+.4*w1.g),og);dcT=mix(dcT,.22,og);c=mix(c,vec3(.80,.52,.20),og*upw*smoothstep(.45,.75,w3.g)*.7);}else{c=vec3(.10,.105,.10);dcH=1.;}float sm=smoothstep(.45,.95,w3.g*.6+w1.g*.5);dust=sb==4?.05:.03;roughnessFactor=.05+.22*sm;c=mix(c,vec3(.5,.45,.38),.07*sm);}
 else if(sb==5){// a printed paper label: border, a badge with a name on it, small print beside it, rubbed at the edges
  vec2 u=clamp(vAu,0.,1.),q=vec2((u.x-.33)*2.5,u.y-.52);bool dk=c.g<.3;vec3 ink=dk?vec3(.70,.66,.55):vec3(.40,.018,.014),pap=c;float bd=max(smoothstep(.10,.08,u.y),smoothstep(.90,.92,u.y)),el=1.-smoothstep(.97,1.0,length(q/vec2(.58,.30))),bar=step(abs(q.y),.085)*step(abs(q.x),.50);
  float cell=floor(u.x*58.),row=floor(u.y*9.),tx=step(.62,u.x)*step(u.x,.94)*step(.16,u.y)*step(u.y,.84)*step(.45,fract(u.y*9.))*step(.28,fract(sin(row*7.1+cell*3.7)*43.7));c=mix(c,ink,clamp(bd+el+tx*.8,0.,1.));
  float lt=bar*step(.22,fract(q.x*7.))*step(abs(abs(q.y)-.05),.028+.05*step(.5,fract(sin(floor(q.x*7.)*9.1)*71.)));c=mix(c,pap,lt*.95);c=mix(c,vec3(.55,.45,.33),.35*smoothstep(.55,.9,w3.g)+.25*(1.-smoothstep(0.,.06,min(u.x,1.-u.x))));c*=.84+.2*w3.g;roughnessFactor=.5;}
 else if(k==46){// clear ribbed glass: bright along the ribs, grey between them
  float f=fwidth(vAu.x),r=mix(.5,.5+.5*cos(vAu.x*6.2832),1.-smoothstep(.25,.7,f)),v=clamp(vAu.y,0.,1.);dcT=.80-.34*r;dcC=vec3(.90,.94,.95)*(.62+.48*r);dcT=0.;c=vec3(.50,.54,.56)*(.14+.55*r*r+.35*smoothstep(.035,.0,v)+.20*smoothstep(.03,.0,min(abs(v-.36),abs(v-.70))))*mix(.62,.20,uNight);h=.0017*r;dcH=1.;roughnessFactor=.07+.13*w1.g;dust=.05+.13*smoothstep(.4,.9,w1.g)*upw;}
 else if(k==43){dust=.10+.30*smoothstep(.5,.95,texture2D(uDW,vec2(l.x*.8,l.y*.20)).g)+.5*occ+.25*smoothstep(2.1,1.7,l.y);c*=.85+.25*w2.g;}
 else if(k==45){dust=.10+.30*smoothstep(.45,.95,texture2D(uDW,vec2(l.x*.9,l.y*.24)).g)*(.4+.6*w1.g);c*=.84+.26*w2.g;roughnessFactor=.55;}
 else if(k==40)dust=.14;
 else if(k<40){// everything else
  float mt=metalnessFactor,cr=ly<0&&mt<.5?smoothstep(.55,.95,w3.g):0.;c*=.86+.24*w1.g;dust=(ly<0&&mt>.5?.05:.13)+upw*(.06+.24*smoothstep(.4,.95,w1.g))*(mt>.5?.45:1.)+(ly<0?.16:.45)*occ*(1.-.5*mt);
  if(l.y<1.3&&abs(l.x)>1.38&&mt<.5){float cp=smoothstep(.60,.74,w3.g*.55+w1.g*.45+.10*smoothstep(.6,.2,abs(l.y-.95)));c=mix(c,mix(vec3(.30,.27,.24),vec3(.20,.075,.028),w3.b),cp*.8);}
  dust+=.42*smoothstep(1.02,.66,l.y+.14*(w2.g-.5))*(.4+.7*w1.g)*step(.45,l.y)*(l.y<1.3&&abs(l.x)>1.38&&l.z<2.4?.45:1.);{float gr=smoothstep(.95,.15,length((l.xyz-vec3(.52,1.86,-1.75))*vec3(1.,1.2,.8)))*smoothstep(.25,.75,w1.g*.6+w3.g*.5);if(l.z<-1.3&&ly>=0){c=mix(c,vec3(.085,.048,.022),.62*gr);roughnessFactor=mix(roughnessFactor,.28,.5*gr);}}
  if(ly<0&&mt>.5){roughnessFactor=clamp(.09+.20*w3.g*w1.g+.16*w3.r,.07,.6);dcH=2.;}else if(ly<0){roughnessFactor=clamp(roughnessFactor+.22*cr-.03,.10,1.);h=.00007*w3.b;}}
 {float fa_=smoothstep(60.,22.,dn);dust=clamp(mix(.12,dust,fa_),0.,.8);}diffuseColor.rgb=mix(c,DU*(.80+.35*w3.g),dust*(k==46||sb==4||sb==6?.6:1.));roughnessFactor=mix(roughnessFactor,.9,dust*.75);metalnessFactor*=1.-.8*dust;
 if(near_>.01&&h!=0.){vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition),r1=cross(sy,normal),r2=cross(normal,sx);float dt_=dot(sx,r1);vec3 g=sign(dt_)*(dFdx(h)*r1+dFdy(h)*r2)*near_;float gl=length(g),mx=abs(dt_)*.9;if(gl>mx)g*=mx/gl;normal=normalize(abs(dt_)*normal-g);}
}`;
// what a shiny or clear thing sees around it: the red counter, the lamps, the sky
const DCZ=`{int k=int(dc_*50.+.5);float nv=saturate(abs(dot(normal,normalize(vViewPosition)))),F=.04+.96*pow(1.-nv,5.),f=fwidth(vAu.x),r=k==46?mix(.5,.5+.5*cos(vAu.x*6.2832),1.-smoothstep(.25,.7,f)):.3;vec3 o=reflectedLight.directSpecular+reflectedLight.indirectSpecular+totalEmissiveRadiance;
 float a=k==46?.20+.42*r*r+.34*pow(1.-nv,2.5)+.30*smoothstep(.05,.0,vAu.y)+.16*smoothstep(.03,.0,min(abs(vAu.y-.36),abs(vAu.y-.70))):.13+.75*pow(1.-nv,1.6);diffuseColor.a=clamp(a+max(o.r,max(o.g,o.b))*.8,0.,1.);}
`;
const DCG=`if(int(dc_*50.+.5)==42)reflectedLight.directSpecular=min(reflectedLight.directSpecular,vec3(mix(1.2,.30,uNight)));
if(dcT>0.||dcH>1.5){vec3 v=normalize(vViewPosition),l=dcl_,E0=vec3(0.),su=vec3(0.);const vec2 DP[8]=vec2[8](LAMPS_);
#if NUM_DIR_LIGHTS>0
 su=directionalLights[0].color*max(dcr(inverseTransformDirection(directionalLights[0].direction,viewMatrix)).y,0.);
#endif
 E0=su+getIBLIrradiance(normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz));
 for(int i=0;i<2;i++){bool tr=i==0;if(tr?dcT<=0.:false)continue;vec3 d=tr?normalize(-v-normal*.22*sign(dot(normal,v))):reflect(-v,normal),dw=inverseTransformDirection(d,viewMatrix),q=dcr(dw),s=vec3(0.);
#ifdef ENVMAP_TYPE_CUBE_UV
  s=textureCubeUV(envMap,envMapRotation*dw,tr?.16:material.roughness).rgb*envMapIntensity;
#endif
  if(!tr)s*=.55+.9*texture2D(uG,vec2(atan(q.x,q.z)*.9,q.y*.35)).g;s=mix(s,vec3(.42,.34,.25)*E0*.26,smoothstep(.03,-.10,q.y));
  float m=0.;if(q.y<-.01&&l.y>1.742){vec3 h=l+q*((l.y-1.74)/-q.y);m=(1.-smoothstep(1.20,1.29,abs(h.x)))*(1.-smoothstep(2.44,2.53,h.z))*smoothstep(-1.3,-1.1,h.z)*(1.-(1.-smoothstep(.56,.62,abs(h.x)))*(1.-smoothstep(1.68,1.76,h.z)));
   float w=0.;for(int j=0;j<8;j++){vec2 e=DP[j]-h.xz;w+=1./(dot(e,e)+.13);}s=mix(s,vec3(.25,.016,.022)*(E0*.318+vec3(.84,.93,1.)*uNight*w*.085),m);}
  float gl=0.;for(int j=0;j<8;j++){vec3 e=vec3(DP[j].x,2.13,DP[j].y)-l;float b=dot(e,q);if(b<.06)continue;float d2=max(dot(e,e)-b*b,0.);gl+=(exp(-d2/.0075)+.16*exp(-d2/.07))*smoothstep(3.5,.5,b);}
  s=mix(s,vec3(.84,.93,1.)*(uNight*1.1+E0*.12),min(gl,1.)*(1.-uNight*.0)*.85);
  float nv=saturate(dot(normal,v)),F=.04+.96*pow(1.-nv,5.);
  if(tr){float a=dcT*(1.-F);reflectedLight.indirectDiffuse=reflectedLight.indirectDiffuse*(1.-.6*a)+s*dcC*a*(dcH>.5?mix(1.,.45,uNight):1.);}
  else if(dcH>1.5){reflectedLight.indirectSpecular=s*material.specularColorBlended*1.05;float k_=1.-.72*smoothstep(.5,.2,material.roughness);reflectedLight.directDiffuse*=mix(1.,k_,uNight);reflectedLight.directSpecular*=mix(1.,k_,uNight);}
  else reflectedLight.indirectSpecular=s*F;}}
`;
