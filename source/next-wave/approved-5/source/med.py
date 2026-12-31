# med.py: gives art.js what Medusa Madness needs: a mirror that traces the snakes, the ground and their shadows, and lamp light stored in the model (glow .265/.285, lighter .32/.335). med(s, need) -> new text
import json,os,re
def med(s,need):
    if '/*MEDUSA*/' in s:return s
    M=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mirror.json')));T,N=M['T'],M['N']
    need(s.count('export class Art{')==1,'class Art')
    s=s.replace('export class Art{',"""/*MEDUSA*/// what the mirror face of Medusa Madness sees: her own snakes as short tubes (from, radius, to, kind, colour after dark), x to the right, y up, z towards the visitor
const MED=['"""+T+"""'],MEDN="""+str(N)+""";
const medU=()=>{if(!MED.t){const a=new Float32Array(MED[0].split(',').map(Number)),t=MED.t=new THREE.DataTexture(a,3,MEDN,THREE.RGBAFormat,THREE.FloatType);t.needsUpdate=true}const P=PIECES.find(p=>p.id=='medusa');return{uMC:{value:MED.t},uMP:{value:new THREE.Vector4(P.x,P.z,Math.cos(P.r),Math.sin(P.r))}}};
const MEDF=`uniform highp sampler2D uMC;uniform vec4 uMP;
 vec3 toL(vec3 v){return vec3(v.x*uMP.z-v.z*uMP.w,v.y,v.x*uMP.w+v.z*uMP.z);}vec3 toW(vec3 v){return vec3(v.x*uMP.z+v.z*uMP.w,v.y,-v.x*uMP.w+v.z*uMP.z);}
 float tube(vec3 ro,vec3 rd,vec3 pa,vec3 pb,float r){vec3 ba=pb-pa,oa=ro-pa;float bb=dot(ba,ba),bd=dot(ba,rd),bo=dot(ba,oa),rp=dot(rd,oa),oo=dot(oa,oa),a=bb-bd*bd,b=bb*rp-bo*bd,c=bb*oo-bo*bo-r*r*bb,h=b*b-a*c;if(h<0.)return -1.;float t=(-b-sqrt(h))/a,y=bo+t*bd;if(y>0.&&y<bb)return t;vec3 oc=y<=0.?oa:ro-pb;b=dot(rd,oc);c=dot(oc,oc)-r*r;h=b*b-c;return h>0.?-b-sqrt(h):-1.;}
 const vec4 GS[8]=vec4[8]("""+M['GS']+""");const vec3 GP[8]=vec3[8]("""+M['GP']+"""),GL[8]=vec3[8]("""+M['GL']+""");
 bool gh(int g,vec3 o,vec3 d,float m){vec3 c=GS[g].xyz-o;float b=dot(c,d),r=GS[g].w,k=dot(c,c)-r*r;return k<0.||b>0.&&b*b>k&&b-r<m;}
 float lit(vec3 p,vec3 l){for(int g=0;g<8;g++)if(gh(g,p,l,1e4))for(int i=g*7;i<g*7+7;i++){vec4 a=texelFetch(uMC,ivec2(0,i),0),b=texelFetch(uMC,ivec2(1,i),0);if(tube(p,l,a.xyz,b.xyz,a.w)>.05)return 0.;}vec3 q=(p-vec3(0.,1.75,.8))/vec3(1.45,1.8,.85),d=l/vec3(1.45,1.8,.85);float b=dot(q,d),c=dot(q,q)-1.,h=b*b-c*dot(d,d);return h>0.&&b<0.?0.:1.;}`;
export class Art{""",1)
    a="if(kind=='stain')f=f.replace("
    need(s.count(a)==1,'stain')
    s=s.replace(a,"""if(kind=='mir')f=f.replace(HOLE,HOLE+'\\n'+MEDF).replace('#include <normal_fragment_begin>',`vec3 lo=toL(vAw-vec3(uMP.x,0.,uMP.y)),nw=normalize(vAn),vw=normalize(vAw-cameraPosition);float am=fract(vAu.y)*2.,mk=vAu.y<2.?1.:0.;bool ey=vAu.y>4.;
     {vec2 q=vec2(lo.x+lo.z*.8,lo.y);float ph=floor(vAu.y*2000.)*.37;vec2 g=vec2(sin(q.y*4.3+1.7*sin(q.x*2.9+ph)+ph*3.),sin(q.x*3.9+1.6*sin(q.y*3.3+ph*2.)+ph))*.034+vec2(sin(q.y*13.+2.2*sin(q.x*7.+ph)+ph),sin(q.x*11.+2.1*sin(q.y*9.-ph)+ph*2.))*.016*am;
      vec3 tx=normalize(cross(vec3(0.,1.,0.),nw)),ty=cross(nw,tx);nw=normalize(nw-(tx*g.x+ty*g.y)*(.15+am)*mk);}
     if(dot(nw,vw)>-.02)nw=normalize(nw-vw*(dot(nw,vw)+.02));vec3 normal=normalize((viewMatrix*vec4(nw,0.)).xyz);vec3 nonPerturbedNormal=normal;`)
     .replace('#include <color_fragment>','diffuseColor.rgb=vec3(.02);').replace('#include <roughnessmap_fragment>','float roughnessFactor=.25;').replace('#include <metalnessmap_fragment>','float metalnessFactor=0.;')
     .replace('#include <opaque_fragment>',`{vec3 rw=reflect(vw,nw),rd=toL(rw),ro=lo+toL(nw)*.02,sl=vec3(0.,1.,0.),sc=vec3(0.),col;
#if NUM_DIR_LIGHTS>0
      sl=toL(inverseTransformDirection(directionalLights[0].direction,viewMatrix));sc=directionalLights[0].color;
#endif
      float t=1e4;int id=-1;for(int g=0;g<8;g++)if(gh(g,ro,rd,t))for(int i=g*7;i<g*7+7;i++){vec4 a=texelFetch(uMC,ivec2(0,i),0),b=texelFetch(uMC,ivec2(1,i),0);float h=tube(ro,rd,a.xyz,b.xyz,a.w);if(h>.0&&h<t){t=h;id=i;}}
      float tg=rd.y<-.001?-ro.y/rd.y:1e4;vec3 up=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz);
      if(tg<t){// the playa, with the shadows of the snakes lying on it
       vec3 p=ro+rd*tg;vec2 g=toW(p).xz;float n1=texture2D(uG,g*.045).g,n2=texture2D(uG,g*.31).g,n3=texture2D(uG,g*1.3).g,v=uNight>.98||sl.y<.02?1.:lit(p+vec3(0.,.02,0.),sl);
       col=vec3(.44,.37,.29)*(.72+.22*n1+.30*n2+.18*n3)*.318*(sc*max(sl.y,0.)*v+getIBLIrradiance(up)*mix(.75,1.,v)*(1.-.55*exp(-dot(p.xz,p.xz)*.10)));
       vec3 nl=vec3(0.);if(uNight>.01)for(int i=0;i<8;i++){vec3 d=GP[i]-p;nl+=GL[i]/(1.+dot(d,d));}col+=nl*uNight*.55*vec3(.44,.37,.29);
       vec3 fv=rw*tg;col=mix(col,fogCol(fv),fogAmt(fv));}
      else if(id>=0){vec4 a=texelFetch(uMC,ivec2(0,id),0),b=texelFetch(uMC,ivec2(1,id),0),c=texelFetch(uMC,ivec2(2,id),0);vec3 p=ro+rd*t,ba=b.xyz-a.xyz;float bl=length(ba),h=clamp(dot(p-a.xyz,ba)/(bl*bl),0.,1.);vec3 n=normalize(p-a.xyz-ba*h);
       vec3 wn=toW(n);float ax=h*bl/.336,ln=smoothstep(.10,.02,abs(fract(ax)-.5)),st=texture2D(uG,vec2(ax*.05,atan(n.y,n.x)*1.3)+float(id)*.13).g;
       vec3 al=b.w>.5?vec3(.50,.49,.47):vec3(.27,.33,.245)*(.65+.7*st)*(1.-.3*ln);
       col=al*.318*(sc*max(dot(n,sl),0.)*(uNight>.98||dot(n,sl)<=0.?0.:lit(p+n*.05,sl))+getIBLIrradiance(normalize((viewMatrix*vec4(wn,0.)).xyz))*.9);if(b.w>.5)col=col*.5+.4*skyAt(reflect(rw,wn)*vec3(1.,sign(reflect(rw,wn).y),1.));
       col*=mix(1.,.28,uNight);col+=al*c.rgb*uNight*8.*(.6+.4*n.z);}
      else{col=skyAt(rw);float s=dot(rd,sl);col+=sc*(smoothstep(.99955,.99985,s)*18.+pow(max(s,0.),1800.)*.8);}
      vec3 tn=vColor.rgb*vColor.rgb;float fr=pow(1.-clamp(-dot(vw,nw),0.,1.),5.);col*=mix(tn,vec3(1.),fr*.6);
      float d=vAu.x,fw=max(fwidth(d),1e-4),se=(1.-smoothstep(.0022,.0022+fw*1.2+.0012,d))*min(1.,.0045/fw+.15);col*=1.-(vAu.y<2.?.78:.86)*se;
      // the thinnest film of dust, a little more low down
      float du=(.020+.05*exp(-lo.y*1.6)+.03*max(nw.y,0.))*(.4+1.2*texture2D(uG,vec2(lo.x+lo.z,lo.y)*.6).g);col=mix(col,vec3(.42,.35,.27)*.318*(sc*max(dot(toL(nw),sl),0.)+getIBLIrradiance(normal)),du*(1.-.8*uNight));
      // after dark: a blue lamp on her chin and what the eyes throw on lids and cheeks
      {vec3 ln=toL(nw),a=vec3(.664,2.40,1.62)-lo,b=vec3(-.664,2.40,1.62)-lo,g=vec3(0.,-.2,2.6)-lo;float fa=1.-.7*se,ea=max(dot(ln,normalize(a)),0.)/(.06+dot(a,a)),eb=max(dot(ln,normalize(b)),0.)/(.06+dot(b,b)),gd=pow(max(dot(ln,normalize(g)),0.),2.);
       col=mix(col,col*(id>=0&&t<1e3?vec3(1.15):vec3(.34,.36,.50)),uNight);col+=(vec3(.03,.06,.62)*gd*.30+vec3(.30,.16,.80)*(ea+eb)*.055)*tn*uNight*fa;}
      if(ey){// the eyes: a red sheet full of small holes, white hot from behind at night
       vec2 q=lo.xy/vec2(.0190,.0165);float ro_=floor(q.y);q.x+=mod(ro_,2.)*.5;vec2 f=fract(q)-.5;float r=length(f),w=fwidth(q.y),ho=mix(1.-smoothstep(.27-w,.27+w,r),.28,smoothstep(.35,.9,w));
       vec3 sh=tn*.318*(sc*max(dot(toL(nw),sl),0.)*lit(ro,sl)+getIBLIrradiance(normal));vec3 g=mix(vec3(1.),clamp(abs(fract(.45+.12*sin(uTime*.09)+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.),.16);
       col=mix(sh*1.15,sh*vec3(.75,.18,.18),ho)*(1.-.6*uNight)+g*uNight*mix(.9,3.6,ho);}
      outgoingLight=col;}
#include <opaque_fragment>`);
   """+a,1)
    # each kind of surface reads its packed numbers through pv, so that lamp light can travel in them
    i=s.index("if(kind=='solid'){f=f.replace");j=s.index("// the close-up version",i);b=s[i:j];need(b.count('float em=vPk.a')==1,'solid');b=b.replace('vPk','pv').replace('float em=pv.a','bool wz=vPk.a>.31&&vPk.a<.345;vec4 pv=wz?vec4(vPk.a>.328?.34:.66,vPk.a>.328?.85:.10,vPk.a>.328?.667:.0,vPk.a):vPk;float em=pv.a')
    k="else if(em>.3)k=1.1;";need(b.count(k)==1,'glow, lighter');b=b.replace(k,"else if(wz){c*=pow(vPk.rgb,vec3(2.5))*4.0;k=1.;}"+k);s=s[:i]+b+s[j:]
    i=s.index("if(kind=='hq')f=f.replace(HOLE");j=s.index("if(kind=='mir')",i);b=s[i:j];need(b.count('int ly=int(vPk.b')==1,'hq');b=b.replace('vPk','pv').replace('int ly=int(pv.b','bool wz=vPk.a>.255&&vPk.a<.30;vec4 pv=wz?vec4(.5,vPk.a>.275?.92:.10,vPk.a>.275?.1334:.0667,vPk.a):vPk;int ly=int(pv.b')
    k="totalEmissiveRadiance+=c*(uNight*2.2+.05);if(em>.22)diffuseColor.rgb=vec3(q.g*.85);diffuseColor.rgb*=mix(1.,.3,uNight);";need(b.count(k)==1,'glow, close-up');b=b.replace(k,"if(wz){vec3 L=pow(vPk.rgb,vec3(3.));float hd=step(.275,vPk.a),sh=dot(normal,normalize(vec3(.25,.45,.8)));totalEmissiveRadiance+=mix(q0,vec3(dot(q0,vec3(.33))),.5)*L*mix(1.,.28+1.9*pow(clamp(sh,0.,1.),9.),hd)*uNight*8.6;}else{"+k+"}");k='if(em>.01&&em<.28&&!cl_)';need(b.count(k)==1,'glow range');b=b.replace(k,'if(em>.01&&em<.30&&!cl_)');need(b.count('(em>.01?.3:1.)')==1,'dust');b=b.replace('(em>.01?.3:1.)','(em>.01&&!wz?.3:1.)')
    s=s[:i]+b+s[j:]
    k='P.fl.material.uniforms.uK.value=2.2+1.4*nt;';need(s.count(k)==1,'flames');s=s.replace(k,"P.fl.material.uniforms.uK.value=(2.2+1.4*nt)*(P.id=='medusa'?.55:1);")
    k="uCl:{value:new THREE.Vector2(0,1)},...U};";need(s.count(k)==1,'mat');s=s.replace(k,k+"if(kind=='mir')Object.assign(u,medU());")
    need(s.count('const SURF={')==1,'SURF');s=s.replace('const SURF={','const SURF={snake:[0,.14,.12,3.7],sheet:[0,.10,.12,2.9],',1);return s
