# TITANIC (ti:1): the light show of 2026, worked out from where each lamp stands. Every half is lit in its own frame (break towards -y): hoods wash the hull, stage lamps the seats, six lamps the funnel, small blue ones the doors. Four looks seen on photos, 16 s each. Only its own shader, key 'ti'
TIG=r"""uniform vec4 uTi;
const vec3 TIC[32]=vec3[32](
 vec3(.66,.20,.95),vec3(.50,.28,.25),vec3(1.,.64,.10),vec3(.72,.36,1.), vec3(.66,.20,.95),vec3(.50,.28,.25),vec3(1.,.64,.10),vec3(.72,.36,1.),
 vec3(1.,.16,.015),vec3(1.,.10,.02),vec3(1.,.22,.03),vec3(1.,.05,.015), vec3(1.,.30,.02),vec3(1.,.07,.02),vec3(1.,.22,.03),vec3(1.,.04,.02),
 vec3(.80,.45,.95),vec3(1.,.36,.08),vec3(1.,.66,.10),vec3(.85,.80,.08), vec3(.95,.06,.90),vec3(1.,.09,.05),vec3(1.,.10,.45),vec3(1.,.14,.10),
 vec3(.20,.30,1.),vec3(.75,.12,1.),vec3(.55,.35,1.),vec3(.25,.25,1.), vec3(.30,.22,1.),vec3(.60,.15,1.),vec3(.75,.35,1.),vec3(.45,.15,1.));
float tiJ(float t){float x=fract(t*.127);return smoothstep(0.,.025,x)*smoothstep(.24,.17,x);}
vec3 tiH(vec3 w,bool dir,out float sd){vec2 d=dir?w.xz:w.xz-uTi.xy;vec3 g=vec3(d.x*uTi.z-d.y*uTi.w,-(d.x*uTi.w+d.y*uTi.z),w.y*length(uTi.zw));return g;}
vec3 tiL(vec3 w,vec3 wn,bool gl,vec3 tn,out vec3 ge){float s_;vec3 g=tiH(w,false,s_),m=normalize(tiH(wn,true,s_));bool rt=g.x>0.;vec2 o=rt?vec2(14.1675,1.4882):vec2(-14.1675,2.0385),c=rt?vec2(.58779,-.80902):vec2(.58779,.80902);
 vec3 q=vec3((g.x-o.x)*c.x+(g.y-o.y)*c.y,-(g.x-o.x)*c.y+(g.y-o.y)*c.x,g.z),n=vec3(m.x*c.x+m.y*c.y,-m.x*c.y+m.y*c.x,m.z);
 float k=uTime/16.+(rt?.06:0.),a=mod(floor(k),4.),b=mod(a+1.,4.),f=smoothstep(.80,1.,fract(k));int i=int(a)*8+(rt?4:0),j=int(b)*8+(rt?4:0);vec3 cH=mix(TIC[i],TIC[j],f),cS=mix(TIC[i+1],TIC[j+1],f),cL=mix(TIC[i+2],TIC[j+2],f),cF=mix(TIC[i+3],TIC[j+3],f),L=vec3(0.);float ax=abs(q.x),J=tiJ(uTime);
 const vec3 U=vec3(0.,.5101,.8602);const vec3 BL=vec3(.02,.05,1.);
 // what glows: small blue lamps, the emblem, lamps in the hoods and on the lintel, bulbs on strings and poles
 ge=vec3(0.);if(gl){float lum=dot(tn,vec3(.33));if(tn.b>tn.r*3.)ge=BL*9.;else if(ax<1.9&&q.y<-6.6&&q.z>4.2&&q.z<7.75&&q.y>-6.95){float h=fract(sin(floor(lum*60.)*7.31)*91.7);ge=mix(cL,mix(vec3(1.,.50,.10),clamp(abs(fract(h+uTime*.03+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.),step(1.5,a)*(1.-step(2.5,a))*.75),.6)*(1.2+3.2*h)*(.85+.15*sin(uTime*1.3+h*6.3));}
  else if(ax>5.5)ge=mix(cH,vec3(1.),.35)*3.;else if(lum<.13)ge=mix(cS,vec3(1.),.4)*6.;else{float ch=.72+.28*sin(q.z*2.6-uTime*3.);ge=mix(cL,vec3(1.,.9,.75),.12)*8.*ch;}return L;}
 if(ax>5.2){ // hoods down the hull
  vec2 v=vec2(q.y+7.18,q.z-6.84);float sl=dot(v,vec2(.869,-.4945)),dn=-dot(v,vec2(.4945,.869));if(ax>5.6&&dn>.0){float I=0.,wd=.50+.34*dn;for(int e=0;e<4;e++){float x=max(abs(sl-2.15-2.094*float(e))-.45,0.)/wd;I+=exp(-x*x*1.6);}L+=cH*I*(.30+1.75*exp(-dn*.6))*smoothstep(.0,.14,dn)*(.55+.45*max(n.x*sign(q.x),0.));L+=mix(cH,vec3(1.),.55)*I*2.5*exp(-dn*2.2)*smoothstep(.03,.2,dn);}}
 if(ax<3.5&&q.y<-5.9){ // stage lamps over the steps
  vec3 l=vec3(clamp(q.x,-2.9,2.65),-7.0,8.35)-q;float d2=dot(l,l);l*=inversesqrt(d2);float nl=max(dot(n,l)*.85+.15,0.);L+=cS*(nl*30./(d2+9.)+.30*max(-n.y,0.)*smoothstep(7.,3.,q.z))*smoothstep(8.6,7.4,q.z);
  vec3 e=vec3(0.,-7.1,5.8)-q;d2=dot(e,e);L+=cL*max(dot(n,normalize(e))*.7+.3,0.)*1.6/(d2+.7);}
 vec3 r=q-vec3(0.,-2.43,5.89);float h=dot(r,U);vec3 rd=r-U*h;float rl=length(rd);
 if(h>-.1&&q.y>-7.&&q.y<5.&&ax<3.7){ // lamps round the foot of the funnel, and what falls on the deck
  if(rl<1.6&&h>.1){float an=atan(rd.x,dot(rd,vec3(0.,.8602,-.5101)));float lb=.5+.5*cos(an*6.);L+=cF*(.10+1.25*lb*lb)*exp(-h*.27)*smoothstep(.05,.7,h)*2.0*max(dot(n,rd/rl),0.);L+=vec3(1.,.36,.06)*J*smoothstep(1.5,5.,h)*1.6;}
  else L+=(cF*.55*exp(-max(rl-1.5,0.)*1.1)+cL*.07+vec3(1.,.36,.06)*J*.55)*max(n.z,0.);}
 if(h>-.3&&ax>3.2&&ax<3.8)L+=cL*.35;
 if(ax>3.35&&ax<5.7&&n.x*q.x<.3||ax>3.35&&ax<3.6){ // the passages at the sides
  float y=q.y;L+=BL*(.45+1.9*smoothstep(-5.,0.,y))*smoothstep(9.,2.,q.z)*smoothstep(-9.5,-6.,y);if(y<-6.4)L+=cS*.16*max(n.z,.2);if(y>-4.7)for(int e=0;e<3;e++){float yy=y+1.9-1.55*float(e),zz=2.62-.62*float(e)-q.z;L+=BL*2.2*exp(-yy*yy/(.05+.35*max(zz,0.)))*exp(-max(zz,0.)*1.25)*step(0.,zz);}
  vec2 p=vec2(ax-4.49,2.1-q.z);if(y<-4.&&y>-4.78)L+=BL*1.8*exp(-p.x*p.x/(.05+.35*max(p.y,0.)))*exp(-max(p.y,0.)*1.1)*step(0.,p.y);}
 if(ax<3.3&&q.y>1.4&&q.y<2.6&&q.z<2.6){for(int e=0;e<4;e++){float x=q.x-2.0+1.40*float(e),z=2.58-q.z;L+=BL*2.2*exp(-x*x/(.05+.42*max(z,0.)))*exp(-z*1.05);}}
 if(q.y>9.&&ax<3.2){vec3 p=q-vec3(rt?.9:.2,rt?11.3:11.8,-.1);float t=dot(p,U);L+=BL*(.10+1.9*exp(-max(4.3-t,0.)*1.5));}
 return L;}
"""
LA="""{float nI_=pow(clamp(uNight,0.,1.),.33);vec3 wn_=inverseTransformDirection(normal,viewMatrix),ge_;if(uNight>.003){vec3 tn_=vColor.rgb*vColor.rgb*TWO;vec3 l_=tiL(vAw,wn_,em>.4,tn_,ge_);if(em>.4)totalEmissiveRadiance=ge_*nI_;else{reflectedLight.directDiffuse+=l_*material.diffuseColor*nI_*(2.7-1.25*uNight);}}else if(em>.4)totalEmissiveRadiance=vec3(0.);}"""
rep("const LAMP=`","const TIG=`"+TIG+"`,TIA=`"+LA+"`;\nconst LAMP=`")
rep("U.mo?MOL:","U.ti?TIA.replace('TWO',kind=='hq'?'2.':'1.'):U.mo?MOL:")
rep("dusty(s)","dusty(s);if(U.ti){s.uniforms.uTi=U.ti;s.fragmentShader=s.fragmentShader.replace('void main()',TIG+'void main()')}")
rep("ex.key='art'+kind","ex.key='art'+kind+(U.ti?'ti':'')")
rep("const U=lampU();P.U=U;","const U=lampU();P.U=U;if(P.ti)U.ti={value:new THREE.Vector4(P.x,P.z,Math.cos(P.r)/sz,Math.sin(P.r)/sz)};")
# what a week on the playa does to the boards: runs of dirt, chalk on the dark paint, dust climbing up from the ground
TIW='''{vec2 t_=vec2(-wn_.z,wn_.x);float tl_=length(t_),h_=dot(vAw.xz,t_/max(tl_,.001)),v_=vAw.y;float s1=texture2D(uG,vec2(h_*.83,v_*.045),1.5).g*.5+texture2D(uG,vec2(h_*.31+.4,v_*.021),1.5).g*.5,s2=texture2D(uG,vec2(h_*.11,v_*.07)+.31,3.5).g,s3=texture2D(uG,vec2(h_*2.3,v_*.16)+.57).g,wl=smoothstep(.5,.9,tl_);vec3 c=diffuseColor.rgb;
if(ly==0){c*=mix(vec3(1.),vec3(.60,.55,.50),wl*.50*smoothstep(.50,.72,s1)*(.35+.65*smoothstep(.3,.7,s2)));c*=mix(1.,.90,smoothstep(.55,.75,s3)*wl);c=mix(c,vec3(.72,.70,.68)*ta/vec3(.545,.493,.438),.30*smoothstep(.56,.40,s2));c*=1.10;}
else if(ly==1){float k=.34*smoothstep(.44,.62,s2)+.20*smoothstep(.55,.72,s1);c=mix(c,(c*1.9+vec3(.040,.037,.034)),k);c=mix(c,vec3(.30,.275,.24),.14*smoothstep(.60,.80,s3)*smoothstep(.4,.6,s2));}
else if(ly==2||ly==3){c*=mix(1.04,.80,smoothstep(.45,.62,s2));c=mix(c,vec3(.43,.35,.26),up*.35*smoothstep(.35,.65,g1));}
else if(ly==4)c*=mix(1.08,.90,smoothstep(.42,.6,s2));
float ft=exp(-max(v_,0.)*2.1)*(.35+.55*smoothstep(.3,.7,s1))*wl;c=mix(c,vec3(.45,.365,.265),clamp(ft,0.,ly==1?.42:.7));diffuseColor.rgb=c;}'''
rep("  if(U.ti","  if(U.ti") if False else None
rep("if(U.ti){s.uniforms.uTi=U.ti;","if(U.ti){if(kind=='hq')s.fragmentShader=s.fragmentShader.replace('diffuseColor.rgb=mix(q0,vec3(.40,.325,.235)*(.75+.4*g2),du);',x=>x+`"+TIW+"`);s.uniforms.uTi=U.ti;")
# the pools on the ground follow the same looks: left hull, right hull, steps
rep("  if(P.id=='looners-balloon'){const x=(t*.115)%1,k=x<.27","  if(P.ti&&nt>.01){const A=[[.74,.5,1],[.74,.5,1],[1,.66,.36],[1,.16,.015],[1,.3,.02],[1,.09,.02],[.8,.45,.95],[.95,.06,.9],[1,.22,.06],[.2,.3,1],[.3,.22,1],[.68,.14,1]],k=t/16,a=Math.floor(k)%4,b=(a+1)%4,m=Math.min(1,Math.max(0,(k%1-.8)/.2)),f=m*m*(3-2*m),J=jet(t,0);P.pl.forEach((e,i)=>e[0][4].setRGB(...[0,1,2].map(j=>(A[a*3+i][j]*(1-f)+A[b*3+i][j]*f)*1.25+(i==2?[1.6,.55,.1][j]*J:0))))}\n  if(P.id=='looners-balloon'){const x=(t*.115)%1,k=x<.27")
