# The Gothic Folly (gf:1): the light show. Every lamp is known by where it stands: five mesh arches, pipe arches, bulbs on the spires and overhead, mesh cones, the rose with its 224 cells. Six looks from photos of 2026, 18 s each. Own shader, key 'gf'
GFG=r"""uniform vec4 uGf;
const vec3 GFC[42]=vec3[42](
 vec3(.03,.62,1.),vec3(.04,.60,1.),vec3(.75,.55,1.),vec3(.03,.80,.95),vec3(1.,.20,.55),vec3(.55,.80,1.),vec3(.05,.45,.9),
 vec3(1.,.12,.02),vec3(1.,.17,.02),vec3(1.,.24,.03),vec3(1.,.15,.06),vec3(1.,.14,.05),vec3(1.,.50,.35),vec3(.9,.08,.10),
 vec3(.36,.14,1.),vec3(.22,.10,1.),vec3(.12,.12,1.),vec3(.42,.20,1.),vec3(.70,.12,.95),vec3(.45,.30,1.),vec3(.20,.10,.9),
 vec3(.80,.16,1.),vec3(.62,.12,1.),vec3(.50,.22,1.),vec3(.60,.18,1.),vec3(.62,.10,1.),vec3(.85,.45,1.),vec3(.6,.08,.7),
 vec3(1.,.45,.09),vec3(1.,.40,.07),vec3(1.,.55,.14),vec3(1.,.36,.06),vec3(1.,.62,.16),vec3(1.,.90,.60),vec3(.9,.28,.05),
 vec3(1.,.20,.07),vec3(.06,.30,1.),vec3(.75,.16,.85),vec3(.10,.38,1.),vec3(1.,.55,.28),vec3(.35,.55,1.),vec3(.12,.20,.9));
vec3 gfH(float n){return fract(sin(n*vec3(12.99,78.23,37.72))*43758.5);}
vec3 gfR(vec2 p,vec3 ra,vec3 rb,float a){float r=length(p),an=atan(p.x,p.y),pe=floor(an*2.54648+.5),sp=mod(floor(uTime*.9)+.5*step(8.,mod(floor(uTime*.1),16.)),8.),sec=step(abs(mod(pe-sp+4.,8.)-4.),.6);float cell=floor(r*3.1);vec3 h=gfH(pe*3.1+cell*7.7);
 float w=.5+.5*sin(r*3.6-uTime*1.7+pe*(a<.5?2.5:.785));vec3 c=mix(ra,rb,smoothstep(.25,.85,w+(h.x-.5)*.5));sec*=step(.5,mod(a,3.));c=mix(c,vec3(1.,.90,.95),sec*.85);c=mix(c,vec3(1.),.30*h.z*h.z);return c*(.28+1.25*h.y)*(.55+.75*w)*(1.+.9*sec);}
vec3 gfL(vec3 w,vec3 wn,bool gl,vec3 tn,float tx,vec2 uv,out vec3 ge){vec2 d=w.xz-uGf.xy;float sz=length(uGf.zw);vec3 q=vec3(d.x*uGf.z-d.y*uGf.w,-(d.x*uGf.w+d.y*uGf.z)+YC_,w.y*sz);
 float k=uTime/18.,a=mod(floor(k),6.),b=mod(a+1.,6.),f=smoothstep(.86,1.,fract(k));int i=int(a)*7,j=int(b)*7;
 #define GC(n) pow(mix(GFC[i+n],GFC[j+n],f),vec3(1.55))
 vec3 A=GC(0),T=GC(1),S=GC(2),K=GC(3),Ra=GC(4),Rb=GC(5),W=GC(6),L=vec3(0.);ge=vec3(0.);float ax=abs(q.x);bool nave=ax<3.60&&q.y<4.1;vec2 rp=vec2(q.x,q.z-5.91);bool rose=nave&&abs(q.y-2.23)<.10&&dot(rp,rp)<6.4;
 float wave=.5+.5*sin(q.z*.85-uTime*2.1+q.y*.9);
 if(gl){if(rose){ge=gfR(rp,Ra,Rb,a)*1.25*tx*tx;}
  else if(nave){bool st=tn.b>tn.r*1.12;vec3 c=mix(A,vec3(1.),st?.25:.0);if(a>2.5&&a<3.5)c=mix(c,vec3(1.,.42,.25),smoothstep(3.2,.2,q.z)*.75);float fr=abs(dot(wn,normalize(vec3(uGf.w,0.,uGf.z))));ge=c*(st?1.9+1.8*wave:(.60+.80*wave)*mix(.55,1.35,smoothstep(.5,.9,fr))*tx*tx);if(gfHQ>.5&&!st){float t=clamp((uv.x-.1)/.33,0.,1.),e=min(t,1.-t);ge*=(.66+.50*t*t+1.15*exp(-e*13.))*mix(.30,1.,smoothstep(.012,.05,abs(fract(uv.y/1.42+.5)-.5)))*(.72+.5*sin(uv.y*2.2+q.y*3.)*sin(uv.y*.9));}ge=mix(ge,vec3(dot(ge,vec3(.5)))*vec3(1.,.82,.97),.34*smoothstep(4.2,.2,q.z));}
  else{bool bk=q.y>15.;float top=bk?8.35:12.35;vec2 s=vec2(ax-(bk?7.189:4.843),q.y-(bk?23.699:1.219));bool mesh=gfHQ>.5?tn.b<tn.r*.795:tn.g<tn.r*.90;
   if(q.z>top+.0&&length(s)<1.1&&!mesh){float n=floor((q.z-top)*2.1);vec3 h=gfH(n+floor(atan(s.x,s.y)*1.2733)*13.);vec3 c=mix(S,h.x<.5?vec3(1.,.9,.95):Ra,a<.5?.75:.22*step(.72,h.y));ge=c*(4.+8.*pow(.5+.5*sin(q.z*1.6-uTime*3.1+h.z*1.2),2.));}
   else if(mesh){float cz=q.z-(q.z>12.2?12.34:8.31);ge=K*(2.1+.6*sin(uTime*.9+q.x+q.y*.3))*tx*tx*mix(1.15,.24,smoothstep(-.05,1.45,cz))*(!bk&&ax>7.3?.42:1.);}
   else if(q.y>3.&&q.y<22.3&&q.z>3.&&q.z<8.3&&!(ax>3.5&&q.y<5.05&&tn.b<.55))ge=mix(S,vec3(1.,.72,.38),.35)*(4.+2.*sin(uTime*1.3+q.y*2.));
   else {float co=pow(abs(dot(wn,normalize(cameraPosition-w))),5.);ge=mix(T*.38,mix(T,vec3(1.),.42)*1.55,co)*(.45+.85*wave);}}
  return L;}
 // what the lamps do to tubes, plates and boards near them
 if(rose){L+=gfR(rp,Ra,Rb,a)*.05+A*.05;}
 else{bool bk=q.y>15.;float g=.16+.30*exp(-abs(q.z-3.2)*.45)+.30*exp(-abs(q.z-(bk?6.9:10.6))*.9)+.20*exp(-abs(q.z-7.8)*1.1);L+=mix(W,T,.45)*g*(.75+.5*wave);if(!bk)L+=A*.75*exp(-max(ax-3.6,0.)*1.3)*smoothstep(11.5,7.,q.z);L+=K*.35*exp(-abs(q.z-(bk?8.25:12.27))*2.2);}
 return L;}
"""
LB="""{bool cloth_=em>.4&&CL_;float nI_=pow(clamp(uNight,0.,1.),.45);vec3 wn_=inverseTransformDirection(normal,viewMatrix),ge_;if(uNight>.003){vec3 tn_=vColor.rgb*vColor.rgb*TWO;float tx_=clamp(dot(diffuseColor.rgb,vec3(.33))/.255,.35,1.5);vec3 l_=gfL(vAw,wn_,em>.4,tn_,tx_,UV_,ge_);if(em>.4)totalEmissiveRadiance=ge_*nI_*FK;else{reflectedLight.directDiffuse+=l_*material.diffuseColor*nI_*1.5;}}else if(em>.4)totalEmissiveRadiance=vec3(0.);if(em>.4)reflectedLight.indirectDiffuse*=1.25;\n#if NUM_DIR_LIGHTS>0\nif(cloth_)reflectedLight.directDiffuse+=directionalLights[0].color*max(-dot(normal,directionalLights[0].direction),0.)*material.diffuseColor*.16;\n#endif\n}"""
if 'const TIG=`' in art:pass
rep("const LAMP=`","const GFG=`"+GFG.replace('YC_','11.8')+"`,GFB=`"+LB+"`;\nconst LAMP=`")
rep("U.mo?MOL:","U.gf?GFB.replace('TWO',kind=='hq'?'2.':'1.').replace('FK',kind=='far'?'.42':'1.').replace('UV_',kind=='hq'?'vAu*.9':'vec2(0.)').replace('CL_',kind=='hq'?'ly==0':'false'):U.mo?MOL:")
import re as _r
m_=_r.search(r"dusty\(s\)",art);n_=art.count("dusty(s)");assert n_==1,n_
art=art.replace("dusty(s)","dusty(s);if(U.gf){if(kind=='hq'){m.alphaToCoverage=true;s.fragmentShader=s.fragmentShader.replace('diffuseColor.rgb=mix(q0,vec3(.40,.325,.235)*(.75+.4*g2),du);',x=>x+`if(ly==0){vec2 d_=vAw.xz-uGf.xy;float ax_=abs(d_.x*uGf.z-d_.y*uGf.w)*1.,yy_=-(d_.x*uGf.w+d_.y*uGf.z)+11.8;vec2 u_=vAu*.9;if(ax_<3.6&&yy_<4.1&&(ax_*ax_+(vAw.y-5.91)*(vAw.y-5.91)>6.4||abs(yy_-2.23)>.12)){float t_=clamp((u_.x-.1)/.33,0.,1.),e_=min(t_,1.-t_),s_=fract(u_.y/1.42),w_=.012+fwidth(u_.y)*.5,z_=abs(s_-t_*.5-.25*(0.)),z2_=abs(s_-1.+t_*.5);float l_=max(smoothstep(w_+.022,w_,z_),smoothstep(w_+.022,w_,z2_));l_=max(l_,smoothstep(w_+.03,w_+.01,min(s_,1.-s_)));diffuseColor.rgb*=mix(1.,.66,l_)*mix(1.,.70,exp(-e_*26.));}float nv_=abs(dot(wn_,normalize(vAw-cameraPosition))),o_=mix(smoothstep(.10,.34,dot(ta,vec3(.33))),.74,smoothstep(2.5,8.,dn));diffuseColor.a=clamp(1.-(1.-o_)*smoothstep(.05,.65,nv_)*(1.-.45*uNight),.25,1.);}`)}s.uniforms.uGf=U.gf;s.fragmentShader=s.fragmentShader.replace('void main()','\\n#define gfHQ '+(kind=='hq'?'1.':'0.')+'\\n'+GFG+'void main()')}",1)
rep("ex.key='art'+kind","ex.key='art'+kind+(U.gf?'gf':'')")
rep("const U=lampU();P.U=U;","const U=lampU();P.U=U;if(P.gf)U.gf={value:new THREE.Vector4(P.x,P.z,Math.cos(P.r)/sz,Math.sin(P.r)/sz)};")
rep("  if(P.id=='looners-balloon'){const x=(t*.115)%1,k=x<.27","  if(P.gf&&nt>.01){const A=[[.04,.55,1],[.05,.45,.9],[1,.14,.03],[.9,.10,.08],[.34,.14,1],[.2,.1,.95],[.72,.15,1],[.6,.1,.8],[1,.42,.08],[.95,.32,.06],[1,.24,.09],[.1,.28,1]],k=t/18,a=Math.floor(k)%6,b=(a+1)%6,m=Math.min(1,Math.max(0,(k%1-.86)/.14)),f=m*m*(3-2*m);P.pl.forEach((e,i)=>{const z=i?1:0;e[0][4].setRGB(...[0,1,2].map(j=>A[a*2+z][j]*(1-f)+A[b*2+z][j]*f))})}\n  if(P.id=='looners-balloon'){const x=(t*.115)%1,k=x<.27")
