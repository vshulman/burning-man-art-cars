// The next wave of cars. One file for all of them: what glows, how, how dusty, and the colours their lamps follow.
import * as THREE from 'three';
// ---------------------------------------------------------------- Walter the Bus: colour runs through the light lines and over the paint beside them, as in the night photos
const WAL_DEFS=`vec3 wh(float h){return clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);}
vec3 walK(vec3 p){vec3 c=wh(.20+.21*p.y+.068*p.x-uTime*.035);return c*c*.97+.012;}
// how much light the lines throw on the paint: belt and V, arches, sill
float walL(vec3 p){float z=min(abs(p.z)/1.2,1.),v=p.x>4.?1.10+1.46*(1.-pow(1.-z,1.7)):2.57,d=abs(p.y-v)*(p.x>4.?.72:1.);float a=min(abs(length(p.xy-vec2(2.35,.62))-.86),abs(length((p.xy-vec2(-2.47,.55))*vec2(1.,1.35))-.84));
 return p.y>2.75?.30:exp(-d*3.)+.45*exp(-a*5.)+.35*exp(-abs(p.y-.6)*5.)+.035;}`;
const lit=`e=emissiveK>.002?walK(vEP)*walL(vEP)*diffuseColor.rgb*emissiveK*mix(.4,1.,vEC.g):vec3(0.);`;
export const N2=/^(wal(body|blue|alu|led|lamp|amb)|rhi(led|lamp)|mar(hide|face|fib|rust|pan|pod|lamp|red|lug|dust)|cup(wire|fur|pile)|ser(blk|blks|sil|sils|poly|slit|lens|eye|ext|gem|rub)|hev(hide|plate|white|sail|mesh|bus|rod|glass|pane|cloth|led|lamp|ball|wood|sign|chain))$/;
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
vec3 hevL(vec3 p,vec3 n){float s=p.z<0.?-1.:1.,t=uTime*.35,q=.5+.5*sin(t),b=.85+.4*uBeat;vec3 B=vec3(.012,.13,1.),T=vec3(.01,.66,.62),V=vec3(.30,.06,1.),c;
 c=hevP(p,n,vec3(-1.55,.75,s*2.15),.95)*mix(B,T,q)*b;c+=hevP(p,n,vec3(.75,.85,s*2.05),.75)*mix(T,B,q);c+=hevP(p,n,vec3(-4.35,.45,s*1.5),.62)*mix(B,V,.5+.5*sin(t+2.));
 c+=hevP(p,n,vec3(1.35,3.15,s*1.25),.26)*V*b*step(1.2,p.x+p.y*.1);c+=hevP(p,n,vec3(3.7,2.7,s*1.05),.52)*mix(V,vec3(1.,.10,.45),.35+.35*sin(t*1.7));c+=hevP(p,n,vec3(-.9,3.25,0.),.30)*mix(V,B,.5)*step(3.,p.y);
 c+=(hevP(p,n,vec3(2.40,2.12,0.),.40)*vec3(1.,.36,.10)+hevD(p)*max(0.,dot(n,normalize(vec3(2.40,2.12,0.)-p))+.1))*(1.-smoothstep(2.45,2.6,p.y))*smoothstep(.7,1.2,p.x);return c;}
// a direction seen from the camera, turned into the car's own axes
vec3 hevT(vec3 v,vec3 a,vec3 b,vec3 A,vec3 B){vec3 c=cross(a,b);float k=1./max(dot(c,c),1e-30);return dot(v,cross(b,c))*k*A+dot(v,cross(c,a))*k*B+dot(v,c)*k*cross(A,B);}`;
export const N2_DEFS=nm=>/^hev/.test(nm)?HEV_DEFS:/^mar/.test(nm)?MAR_DEFS:/^wal/.test(nm)?WAL_DEFS:/^ser/.test(nm)?SER_DEFS:'';
export const N2_GLOW={walbody:lit,walblue:lit,walalu:lit,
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
const STEEL=`{float sx=max(diffuseColor.r,max(diffuseColor.g,diffuseColor.b)),sn=min(diffuseColor.r,min(diffuseColor.g,diffuseColor.b)),sr=clamp((1.-sn/max(sx,.001))*1.9+smoothstep(.22,.05,sx)*.7,0.,1.);float g=texture2D(uNz,vEU*vec2(1.1,1.3)).r-.5;roughnessFactor=clamp(mix(.33,.72,sr)+g*.22,.24,.9);metalnessFactor=mix(.90,.55,sr);diffuseColor.rgb*=1.10;}`;
N2_GLOW.hevhide=STEEL+HB+HL('1.','1.');N2_GLOW.hevplate=MAR_GRIT('vEU','.20','.0015')+HL('.8');N2_GLOW.hevwhite=HL('.8');N2_GLOW.hevbus=MAR_GRIT('vEP.xy*.9+vEP.z*.7','.5','.002')+HL('1.4');N2_GLOW.hevcloth=`{float k=step(4.4,vEP.y)*step(vEP.x,.6);normal=normalize(mix(normal,normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz),.7*k));vec2 q=vEP.xz;float w=texture2D(uNz,vec2(q.x*.35,q.y*1.7)).r*.6+texture2D(uNz,q*vec2(1.3,3.1)+.4).r*.4,s=min(abs(fract(q.x/.62)-.5)*2.,1.);diffuseColor.rgb*=mix(1.,(.62+.62*w)*(1.-.25*smoothstep(.95,.99,s))*mix(.72,1.,smoothstep(.0,.25,1.-abs(q.y)/1.08)),k);}`+HL('.45');
const HM=(p,r)=>`{vec2 h=marO(vEU,${p},${r},1.);diffuseColor.a=1.-min(1.,h.x+h.y);if(h.x>.96)discard;}`;
N2_GLOW.hevsail=HM('.030','.0098')+HU('.45')+HL('.9');N2_GLOW.hevmesh=HM('.026','.0086')+`{vec3 hn=normalize(vON);float d=length(vEP-vec3(2.35,1.95,0.));e=diffuseColor.rgb*emissiveK*(vec3(1.,.34,.09)*.85/(d*d*1.6+.22)+hevD(vEP)*3.2+hevP(vEP,hn,vec3(3.9,2.3,vEP.z<0.?-.9:.9),.5)*vec3(.34,.07,1.));}`;
Object.assign(N2_GLOW,{hevled:`e=vEC*emissiveK*(.75+.35*sin(vEP.x*2.2+vEP.y*1.7-uTime*1.6)+uBeat*.6);`,hevlamp:`e=vEC*emissiveK*(vEC.b<.2&&vEP.x<-2.?.35:1.);`,
 hevball:`{vec3 n=${HN};float a=fract(sin(dot(floor(n*9.),vec3(12.9,78.2,37.7)))*43758.5),k=pow(max(0.,sin(a*40.+uTime*2.2)),14.);e=mix(vec3(1.,.50,.20),vec3(1.,.85,.6),fract(a*7.))*emissiveK*(.22+2.4*k);}`});
export const N2_EMIT={hevhide:1,hevplate:1,hevwhite:1,hevbus:1,hevcloth:1,hevsail:1,hevmesh:1,hevled:1,hevlamp:1,hevball:1,walbody:1,walblue:1,walalu:1,walled:1,wallamp:1,walamb:1,rhiled:1,rhilamp:1,marhide:1,marface:1,marfib:1,marrust:1,marlamp:1,marred:1,cupwire:1,serpoly:1,serslit:1,serlens:1,serblk:1,serblks:1,sersil:1,sersils:1,sereye:1,serext:1,sergem:1};
export const N2_DUST={hevhide:.16,hevplate:.12,hevwhite:.10,hevsail:.12,hevmesh:.2,hevbus:.34,hevrod:.2,hevglass:.30,hevpane:.2,hevcloth:.2,hevled:0,hevlamp:.08,hevball:.04,hevwood:.5,hevsign:.12,hevchain:.12,walbody:.42,walblue:.42,walalu:.42,walgrey:.5,wallens:.3,walled:0,wallamp:.12,walamb:.1,bam:.45,flag:.3,flagy:.3,flagd:.3,rhihide:.22,rhihead:.22,rhimesh:.4,rhisteel:.4,rhilamp:.12,rhiled:.05,marhide:.30,marface:.30,marfib:.25,marrust:.34,marroof:.3,marpan:.22,marpod:.12,marlug:.26,mardust:.6,marpnt:.4,markit:.3,marlamp:.12,marred:.15,cuptin:.3,cupvin:.09,cuppile:.2,cupfur:.11,cupcloth:.16,cupface:.05,cupwire:0,serblk:.07,serblks:.08,sersil:.13,sersils:.15,serpoly:.14,serslit:0,serlens:.06,sereye:.02,serext:.12,sergem:0,serrub:.17};
export function n2Mat(m,nm){if(/^hev/.test(nm)){if(N2_EMIT[nm])m.color.multiplyScalar(4/3);if(/hide|plate|sail|mesh|cloth/.test(nm)){m.side=THREE.DoubleSide;m.shadowSide=THREE.DoubleSide}if(/sail|mesh/.test(nm)){m.alphaToCoverage=true;m.alphaTest=0;m.transparent=false;m.forceSinglePass=true}if(nm=='hevled')m.userData.noCast=true}if(/^ser(blk|sil)/.test(nm)){m.color.multiplyScalar(4/3);m.emissive.set(nm[3]=='b'?11.32:-9,1,10)}else if(N2_GLOW[nm]&&N2_EMIT[nm])m.emissive.set(1,1,1);if(nm=='walled'||nm=='rhiled'){m.vertexColors=false;m.userData.noCast=true}if(nm=='walbody'||nm=='walblue')m.color.multiplyScalar(1.25);if(nm=='marhide'||nm=='marface'){m.color.multiplyScalar(1.4);m.side=THREE.DoubleSide;m.shadowSide=THREE.BackSide;m.alphaToCoverage=true;m.alphaTest=0;m.transparent=false;m.forceSinglePass=true}}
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
const TICK={'heavy-meta'(t,r,me,L){hevTick(t,r);const x=.5+.5*Math.sin(t*.35),w=mx([.02,.22,1],[.02,.8,.75],x*x);r.und=w.map(c=>c*.24+.01);if(me){L.a.color.setRGB(...w);L.b.color.setRGB(...w);L.c.color.setRGB(1,.62,.30);L.d.color.setRGB(.5,.24,1)}},'serpent-twins'(t,r,me,L){serTick(t,r);const a=hu(.62-t*.03),b=hu(.12-t*.11);r.und=mx(a,[.5,.4,1],.5).map(x=>x*.16+.01);if(me){L.a.color.setRGB(...mx(b,[1,1,1],.2));L.b.color.setRGB(...mx(hu(.45-t*.11),[1,1,1],.2));L.c.color.setRGB(1,.35,.10);L.d.color.setRGB(1,.50,.20);}},'cupcake-cars'(t,r){cupTick(t,r);r.und=[.16,.13,.12]},'maria-del-camino'(t,r,me,L){const B=r.by,W=B.lift_car,A=B.lift_arm;if(!W)return;
 if(!r.mar){r.mar={t,l:0,s:[0,0],w:[null,null],p:[]};B.body?.parent.updateMatrixWorld(true);['L','R'].forEach((k,i)=>{let o=null;r.root.traverse(q=>{if(!o&&q.isMesh&&(q.name.startsWith('trk_'+k)||q.parent.name.startsWith('trk_'+k)))o=q});r.mar.p[i]=o?pads(o):null;r.mar.p[i]?.(0)})}
 const m=r.mar,dt=Math.min(.1,Math.max(0,t-m.t));m.t=t;const up=(r.open||0)>.45?1:0;m.l=Math.min(1,Math.max(0,m.l+(up?dt/6:-dt/4)));const e0=E0+.075,e=e0+(E1-e0)*ez(m.l,0,.62),f=Math.PI/2*ez(m.l,.22,1)-.10*(1-ez(m.l,0,.4));
 A.quaternion.setFromAxisAngle(AX,E0-e);W.position.set(A0[0]-Math.cos(e)*AL,A0[1]+Math.sin(e)*AL,0);W.quaternion.setFromAxisAngle(AX,f);
 ['L','R'].forEach((k,i)=>{if(!m.p[i])return;mp.set(0,0,i?.78:-.78).applyMatrix4(r.root.matrixWorld);const a=r.root.matrixWorld.elements;if(m.w[i]){const d=(mp.x-m.w[i].x)*a[0]+(mp.z-m.w[i].z)*a[2];if(Math.abs(d)>.002&&Math.abs(d)<3){m.s[i]+=d;m.p[i](m.s[i]);m.w[i].copy(mp)}else if(Math.abs(d)>=3)m.w[i].copy(mp)}else m.w[i]=mp.clone()});
 r.und=[.27,.016,.024];r.uKC.value.setRGB(1,.1,.12);if(me){L.a.color.setRGB(1,.08,.10);L.b.color.setRGB(1,.10,.14);L.c.color.setRGB(1,.62,.60);L.d.color.setRGB(1,.72,.68)}},
walter(t,r,me,L){const s=walC(0,.6,t),f=walC(4.8,.8,t),c=walC(2.6,3.4,t),k=walC(-2,3.2,t);r.und=mx(s,f,.35).map(x=>x*.30+.01);r.uKC.value.setRGB(...s);r.tint=s;if(me){L.a.color.setRGB(...s);L.b.color.setRGB(...s);L.c.color.setRGB(...c);L.d.color.setRGB(...k)}}};
export function n2Tick(t,CARS,rigs,rig,L){for(const k in rigs){const f=TICK[CARS[k].id];if(f)f(t,rigs[k],rigs[k]==rig,L)}}
