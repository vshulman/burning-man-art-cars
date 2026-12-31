# python3 art4.py in.js out.js : adds the close-up level to art.js. Small replacements, stops without writing if one doesn't fit
import sys,re
s=open(sys.argv[1]).read()
if 'hqPics' in s:sys.exit('already has the close-up level')
def r(a,b,n=1):
    global s
    if s.count(a)!=n:sys.exit(f'does not fit ({s.count(a)}x): {a[:90]}')
    s=s.replace(a,b)
# ---- Big Rig Jig: lamps and lights as in the night photograph, its own list of surfaces
i=s.index("{id:'big-rig-jig'");j=s.index('\n',i);L=s[i:j];k=L.index('lamps:');s=s[:i]+L[:k]+"hq:['steel','paint','tyre','frame','iron','shield'],lamps:[[1.9,.5,2.7,14,C(1.25,.92,.58)],[-1.6,.5,-2.6,14,C(.85,.60,.36)],[.7,10.3,0,7,C(.6,.035,.012)]],pool:[[1.6,1.4,2.8,20,42],[-1.4,1.4,-2.8,18,30]]},"+s[j:]
# the balloon: cloth that lets light through, by day the sun, at night the burner
r("{id:'looners-balloon',","{id:'looners-balloon',hq:['cloth','wicker','ply','leather','rope'],cl:[12.2,20],")
DONE=['big-rig-jig','looners-balloon']  #. The rest only goes in with "all" as third word
ALL=len(sys.argv)>3 and sys.argv[3]=='all'
if ALL:
    r("{id:'raygun-gothic-rocketship',","{id:'raygun-gothic-rocketship',hq:['alum','steel','ply','cloth','iron'],")
    r("{id:'red-hood',","{id:'red-hood',hq:['knit','fur','rope'],");r("rad:2.8,h:3.4,hit:[[0,0,1.7]]","rad:2.4,h:2.8,hit:[[0,0,1.55]]")
    r("{id:'black-rock-lighthouse',","{id:'black-rock-lighthouse',hq:['plank','rope','frame'],")
    r("{id:'shrumen-lumen',","{id:'shrumen-lumen',or:'or',hq:['ply','frame'],")
    r("{id:'church-trap',","{id:'church-trap',hq:['board','music','ply','bark','rope'],")
    r("lamps:[[-1,2.8,0,8,C(3.4,1.8,.65)],[2.4,2.6,0,7,C(3.2,1.5,.55)]","lamps:[[-1.6,2.3,0,9,C(2.1,1.12,.42)],[1.7,1.3,1.8,7,C(.85,.46,.18)]")
    r('lamps:[[2.6,.4,3.4,15,C(1.8,1.05,.45)],[-2.8,.4,2,14,C(1.6,.85,.35)],[0,4,.4,5,C(1.6,.16,.10)]]','lamps:[[1.2,5.6,3.6,11,C(1.25,.86,.50)],[-2.6,5.4,-2.2,11,C(1.1,.76,.44)],[0,4,.4,5,C(1.6,.16,.10)]]')  # steamp lamps: warm floods up in the limbs as in the 2007 night photo
    r("{id:'steampunk-tree-house',","{id:'steampunk-tree-house',hq:['rust','iron','steel','board'],")
    r("{id:'serpent-mother',","{id:'serpent-mother',hq:['alum','steel','rust','frame','iron'],")
    r("{id:'ursa-mater',","{id:'ursa-mater',hq:['penny'],");r("lamps:[[-1.8,.3,3.2,8,C(1.5,.95,.5)],[2.4,.3,2.4,8,C(1.4,.85,.45)]]","lamps:[[-1.8,.3,3.2,8,C(.80,.62,.42)],[2.4,.3,2.4,8,C(.72,.55,.36)]]")  # ursa lamps, paler and weaker as in the makers' night photographs
    r("{id:'pulse-and-bloom',","{id:'pulse-and-bloom',hq:['lace','wrap','sari','cloth','ply','rope'],")
    r("hit:[[0,0,1.08],[-5.06","hit:[[-1.35,-1.75,.55],[0,0,1.08],[-5.06")
    r("ex.key='art'+kind;","ex.key='art'+kind+(U.lc||'');")
    # the petals of the lotuses: patterns cut out of crinkled film
    r("}`)}\n   // plates cut by laser","""}`);
    if(U.lc)f=f.replace(HOLE,HOLE+'\\nuniform highp sampler2DArray uQA,uQB;').replace('#include <color_fragment>','#include <color_fragment>').replace('int id=int(vPk.r*255.+.5);',`vec3 lq=vec3(vAu.x,1.-vAu.y,0.),lA=texture(uQA,lq).rgb,lB=texture(uQB,lq).rgb;float ln_=length(vAw-cameraPosition),lm=smoothstep(.02,.10,lA.g);if(lA.g<mix(.045,.0,smoothstep(14.,30.,ln_)))discard;int id=int(vPk.r*255.+.5);`)
     .replace('md<.2?q*(.55+.9*texture2D(uG,vAu*vec2(.35,.5)).g)','md<.2?q*lA*1.18*(.86+.28*texture2D(uG,vAu*vec2(.35,.5)).g)')
     .replace('vec3 nonPerturbedNormal=normal;','vec3 nonPerturbedNormal=normal;{vec2 c2=lB.rg-.5;normal=normalize(normal+(viewMatrix*vec4(c2.x,c2.y,c2.x-c2.y,0.)).xyz*.75);}').replace('totalEmissiveRadiance+=e*uNight;','{float mx=max(e.r,max(e.g,e.b))+1e-4;e*=mix(vec3(1.),e/mx,.75)*.72*(.45+.75*lA.g);}totalEmissiveRadiance+=e*uNight;').replace('md>.65&&md<.85?.5:.72','lB.b');}
   // plates cut by laser""")
    r("{id:'tree-of-tenere',","{id:'tree-of-tenere',hq:['bark','ply'],")
    r("diffuseColor.rgb=vColor.rgb*vColor.rgb*vec3(.62,.60,.62)*(gl_FrontFacing?1.:1.25);","float dl=length(vAw-cameraPosition),lk=1.-smoothstep(7.,22.,dl),lv=vAu.y-.5,sv=abs(fract((vAu.x-abs(lv)*.55)*7.)-.5),rib=smoothstep(.045,.012,abs(lv)*(1.2-.6*vAu.x)),ven=smoothstep(.40,.48,sv)*smoothstep(.03,.10,abs(lv))*.6;vec3 lg=texture2D(uG,vAu*vec2(.12,.10)+vPk.r*7.).rgb;diffuseColor.rgb=vColor.rgb*vColor.rgb*(gl_FrontFacing?vec3(.86,.84,.84):vec3(1.10,1.09,1.12))*(1.+(lg.g-.5)*.22*lk);diffuseColor.rgb*=1.+lk*(.42*rib-.17*ven);")
    r("'float roughnessFactor=.62;')\n      .replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')","'float roughnessFactor=.52+.25*lg.g;')\n      .replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;if(lk>0.){vec3 tx=dFdx(-vViewPosition),ty=dFdy(-vViewPosition);float hh=(ven*.0022+rib*.003+lg.g*.0004)*lk;vec3 r1=cross(ty,normal),r2=cross(normal,tx);float de=dot(tx,r1);normal=normalize(abs(de)*normal-sign(de)*(dFdx(hh)*r1+dFdy(hh)*r2));}')")
if ALL:r("{id:'trojan-horse',","{id:'trojan-horse',hq:['scuff','ply','edge','iron'],")
r("// ---- materials. Paint","""// ---- the close-up version, for the nearest piece only. hq: the surfaces it is made of, pictures of 1024 pixels in tex/hq (512 on phones): <name>_a colour, <name>_b dents and roughness
// how each surface behaves: [shine of a clear coat, how much dust lies on it, rain streaks, size of the fine detail]
const SURF={steel:[0,.34,1,3.1],paint:[1,.45,.25,3.7],tyre:[0,.24,0,0],frame:[0,.34,.3,2.7],iron:[0,.7,.4,2.9],shield:[0,.25,0,0],cloth:[.10,.04,0,0],wicker:[0,.22,0,0],ply:[0,.25,0,0],leather:[0,.18,0,2.3],rope:[0,.12,0,0],penny:[0,.20,.22,0],knit:[0,.05,.05,2.7],fur:[0,.03,0,-1],alum:[0,.16,.18,3.1],board:[0,.17,.14,0],rust:[0,.20,.16,2.9],music:[0,.05,0,-2],corten:[0,.34,.20,2.7],plank:[0,.20,.12,3.3],scuff:[.10,.24,.35,2.7],edge:[0,.22,0,0],lace:[0,.1,0,0],wrap:[0,.14,0,0],sari:[0,.10,0,0],bark:[0,.22,.5,3.3]};
// ---- materials. Paint""")
r("this.group=new THREE.Group();this.scene.add(this.group);","this.HL=this.low?42:62;this.HN=this.low?20:34;this.HD=this.low?58:84;this.HS=this.low?512:1024;this.hq=null;this.group=new THREE.Group();this.scene.add(this.group);")
r(" mat(kind,U){",""" // the pictures of one piece, stacked into two textures and sent to the graphics card one per frame
 async hqPics(P){const S=this.HS,n=P.hq.length,R=this.R,gl=R.getContext(),mk=c=>{const t=new THREE.DataArrayTexture(null,S,S,n);t.colorSpace=c;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.generateMipmaps=true;t.anisotropy=this.low?4:8;t.source.dataReady=false;t.needsUpdate=true;R.initTexture(t);return t},T=[mk(THREE.SRGBColorSpace),mk(THREE.NoColorSpace)];
  const put=(t,f)=>{R.state.activeTexture(gl.TEXTURE0);R.state.bindTexture(gl.TEXTURE_2D_ARRAY,R.properties.get(t).__webglTexture);for(const[k,v]of[[gl.UNPACK_FLIP_Y_WEBGL,false],[gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false],[gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE],[gl.UNPACK_ALIGNMENT,4],[gl.UNPACK_ROW_LENGTH,0]])R.state.pixelStorei(k,v);f();R.state.unbindTexture()};
  try{for(let j=0;j<2;j++){for(let i=0;i<n;i++){const b=await again(async()=>{const r=await fetch('tex/hq/'+P.hq[i]+(j?'_b':'_a')+'.webp');if(!r.ok)throw Error(P.hq[i]+' '+r.status);return createImageBitmap(await r.blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none',...(S<1024?{resizeWidth:S,resizeHeight:S,resizeQuality:'high'}:{})})});await next();put(T[j],()=>gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,i,S,S,1,gl.RGBA,gl.UNSIGNED_BYTE,b));b.close()}await next();put(T[j],()=>gl.generateMipmap(gl.TEXTURE_2D_ARRAY))}}catch(e){T.forEach(t=>t.dispose());throw e}return T}
 // the nearest piece only: its close-up version comes when you are near and goes again when you leave
 wantHq(P){if(this.hqBusy)return;this.hqBusy=P;this.jobs=this.jobs.then(async()=>{const off=()=>P.dist>this.HD+P.rad;try{if(off())return;const U=P.hU||(P.hU={...P.U,uQA:{value:null},uQB:{value:null},uKd:{value:Array.from({length:8},(_,i)=>new THREE.Vector4(...(SURF[P.hq[i]]||[0,.5,0,0])))}}),T=await this.hqPics(P);U.uQA.value=T[0];U.uQB.value=T[1];P.hT=T;
   const g=await this.parse(await this.model('models/art/'+P.id+'_hq.json')),L=g.scene.children.slice();for(const o of L){const k=o.name.replace(/_\\d+$/,'');o.material=k=='glow'&&P.hq[0]=='lace'?P.mlace||(P.mlace=this.mat('glow',{...U,lc:1})):k=='hq'?P.mhq||(P.mhq=this.mat('hq',U)):P['m'+k]||(P['m'+k]=this.mat(k,P.U));o.receiveShadow=true;o.castShadow=!!P.cast;P.hi.add(o)}P.hi.visible=false;P.G.updateMatrixWorld(true);await prebuild(this.R,this.scene,this.views()[0],P.hi);
   // sends the shapes over without drawing them: a frame with nothing of them to draw
   for(const o of L){const f=o.frustumCulled;o.frustumCulled=false;o.geometry.setDrawRange(0,0);P.hi.visible=true;await next();await next();P.hi.visible=false;o.geometry.setDrawRange(0,Infinity);o.frustumCulled=f}P.hOk=1;this.hq=P}
   catch(e){console.error(P.id,'close-up',e);this.dropHq(P);P.hNo=performance.now()+20000}finally{this.hqBusy=null}})}
 dropHq(P){P.hOk=0;P.hOn=false;P.hi.visible=false;for(const o of P.hi.children.slice()){o.geometry.dispose();o.removeFromParent()}if(P.hT){P.hT.forEach(t=>t.dispose());P.hT=null}if(this.hq==P)this.hq=null}
 mat(kind,U){""")
k=re.search(r"side:/(leaf\|birds\|glow\|cut[a-z|]*)/\.test\(kind\)",s)
if not k:sys.exit('does not fit: side')
r(k[0],"side:/"+k[1]+"|hq/.test(kind)||U.two")
r("   if(kind=='stain')f=","""   // the close-up version: real surfaces, soft shading kept apart from the paint so that only sky light is held back in corners
   if(kind=='hq')f=f.replace(HOLE,HOLE+'\\nuniform highp sampler2DArray uQA,uQB;uniform vec4 uKd[8];').replace('#include <color_fragment>',`int ly=int(vPk.b*15.+.5)-1;float em=vPk.a,dn=length(vAw-cameraPosition),ao=vColor.a*(gl_FrontFacing?1.:.35),far_=smoothstep(14.,34.,dn);vec4 kd=ly<0?vec4(0.,.3,0.,0.):uKd[ly];if(kd.w<0.)ao=vColor.a;vec2 gx=dFdx(vAu),gy=dFdy(vAu);
     vec3 ta=vec3(1.),tb=vec3(.5,.5,0.);if(ly>=0){vec3 q=vec3(vAu,float(ly));ta=textureGrad(uQA,q,gx,gy).rgb;tb=textureGrad(uQB,q,gx,gy).rgb;if(kd.w>0.&&dn<16.){float k=(1.-smoothstep(5.,16.,dn));q.xy=q.xy*kd.w+.37;vec3 t2=textureGrad(uQB,q,gx*kd.w,gy*kd.w).rgb,c2=textureGrad(uQA,q,gx*kd.w,gy*kd.w).rgb;tb.rg+=(t2.rg-.5)*.45*k;tb.b+=(t2.b-.45)*.22*k;float l=dot(c2,vec3(.33)),m=dot(textureLod(uQA,vec3(.5,.5,float(ly)),9.).rgb,vec3(.33));ta*=mix(1.,clamp(l/m,.6,1.4),.35*k);}}
     vec3 wn_=normalize(vAn)*(gl_FrontFacing?1.:-1.);float g1=texture2D(uG,vAw.xz*.21+vAw.y*vec2(.13,.17)).g,g2=texture2D(uG,vAw.zy*vec2(.9,.055)+vAw.x*vec2(.8,.02)).g,up=smoothstep(.05,.95,wn_.y);
     vec3 q0=vColor.rgb*vColor.rgb*2.*ta;q0*=1.+(g1-.5)*.35*kd.z+(g2-.5)*.55*kd.z*(1.-up*.6);{float g3=texture2D(uG,vAw.xz*.047+vAw.y*vec2(.061,.039)).g;q0*=1.-.42*kd.z*smoothstep(.5,.72,g3);}
     float du=kd.y*(up*(.25+.75*smoothstep(.25,.75,g1))*.75+.10*g1+.35*exp(-max(vAw.y,0.)*.9)*(.4+g2))*(ly<0?.6:1.);du=clamp(du*(em>.01?.3:1.),0.,.85);
     diffuseColor.rgb=mix(q0,vec3(.40,.325,.235)*(.75+.4*g2),du);`)
    .replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp((ly<0?vPk.r+(g1-.5)*.05:tb.b+(vPk.r-.5)*2.)+du*.5+(g1-.5)*.12*kd.z,.04,1.);')
    .replace('#include <metalnessmap_fragment>','float metalnessFactor=vPk.g*(1.-du)*(1.-.6*smoothstep(.62,.85,tb.b));')
    .replace('#include <normal_fragment_maps>',`if(kd.w<0.&&kd.w>-1.5&&!gl_FrontFacing)normal=-normal;if(ly>=0){vec3 dpx=dFdx(-vViewPosition),dpy=dFdy(-vViewPosition);vec3 a=cross(dpy,normal),b=cross(normal,dpx);vec3 T=a*gx.x+b*gy.x,B=a*gx.y+b*gy.y;float k=max(dot(T,T),dot(B,B));if(k>0.){k=inversesqrt(k)*sign(dot(dpx,a));vec2 nn=(tb.rg-.5)*2.*(1.-.7*far_)*(1.-du*.6);normal=normalize(normal+(T*nn.x+B*nn.y)*k);}}`)
    .replace('#include <emissivemap_fragment>',`CLOTH if(em>.01&&!cl_){vec3 c=em>.77?vec3(.10,1.,.80)*1.6:em>.6?vec3(1.,.86,.62)*7.:em>.47?vec3(1.,.022,.010)*9.:em>.41?vec3(1.,.075,.045)*1.4:vec3(1.,.27,.02)*7.;totalEmissiveRadiance+=c*(uNight*2.2+(em>.41&&em<.47||em>.77?0.:.05));diffuseColor.rgb*=mix(1.,.3,uNight);}`);
   if(kind=='stain')f=""")
r("min(reflectedLight.directSpecular,vec3(12.));// a glint smaller than a pixel must not blind the light glow\\n'+LAMP);","min(reflectedLight.directSpecular,vec3(12.));// a glint smaller than a pixel must not blind the light glow\\n'+LAMP+(kind!='hq'?'':`{float nv=saturate(dot(normal,normalize(vViewPosition))),sa=clamp(pow(nv+ao,exp2(-16.*material.roughness-1.))-1.+ao,0.,1.),a1=ao;\n#ifdef USE_ENVMAP\nif(kd.x>0.){vec3 n0=normalize(mix(normalize(vNormal)*(gl_FrontFacing?1.:-1.),normal,.35));float f_=.04+.96*pow(1.-saturate(dot(n0,normalize(vViewPosition))),5.);reflectedLight.indirectSpecular+=getIBLRadiance(normalize(vViewPosition),n0,.10+.5*du)*f_*kd.x*(1.-du);}\n#endif\nreflectedLight.indirectDiffuse*=a1;reflectedLight.indirectSpecular*=mix(sa,a1,.5);reflectedLight.directDiffuse*=.35+.65*smoothstep(0.,.5,ao);reflectedLight.directSpecular*=smoothstep(0.,.35,ao);}`));")
# thin cloth, shared by all three levels
r("totalEmissiveRadiance+=vec3(1.,.55,.22)*gnt*uNight*.9;if(em>.01){","totalEmissiveRadiance+=vec3(1.,.55,.22)*gnt*uNight*.9;bool cl_=abs(em-.15)<.03&&uCl.y>1.5;if(cl_)${CLOTH('vColor.rgb*vColor.rgb')}else if(em>.01){")
s=s.replace('CLOTH if(em>.01&&!cl_)',"bool cl_=abs(em-.15)<.03&&uCl.y>1.5;if(cl_)${CLOTH('q0')} if(em>.01&&!cl_)")
r("// ---- materials. Paint","const CLOTH=q=>`{vec3 q_=${q};float b=clamp((vAw.y-uCl.x)/uCl.y,0.,1.),t=fract(uTime*.115),fl=smoothstep(0.,.02,t)*smoothstep(.30,.24,t)*(.85+.15*sin(uTime*31.)*sin(uTime*17.));totalEmissiveRadiance+=q_*vec3(1.,.62,.30)*exp(-b*2.1)*(.45+4.6*fl)*uNight;diffuseColor.rgb*=mix(1.,.6,uNight);\\n#if NUM_DIR_LIGHTS>0\\n{vec3 sd=directionalLights[0].direction;float th=dot(-normal,sd);totalEmissiveRadiance+=q_*(q_+.06)*directionalLights[0].color*(smoothstep(-.25,1.,th)*.36*(1.-uNight));}\\n#endif\\n}`;\n// ---- materials. Paint")
r("uShC:this.uShC,...U}","uShC:this.uShC,uCl:{value:new THREE.Vector2(0,1)},...U}")
r("uniform sampler2D uG,uB;'+HEAD","uniform sampler2D uG,uB;uniform vec2 uCl;'+HEAD")
# the burner's flame
r("if(P.id=='the-orb')this.ground_();","if(P.id=='looners-balloon')await this.fire(P,G,'models/art/looners_fire.json');if(P.id=='the-orb')this.ground_();")
r("P.lc.forEach((c,i)=>P.U.uAC.value[i].copy(c).multiplyScalar(J?","P.id!='looners-balloon'&&P.lc.forEach((c,i)=>P.U.uAC.value[i].copy(c).multiplyScalar(J?")
r("P.fl.material.uniforms.uK.value=2.2+1.4*nt}","P.fl.material.uniforms.uK.value=2.2+1.4*nt;if(P.id=='looners-balloon'){const x=(t*.115)%1,k=Math.min(1,x*40)*Math.min(1,Math.max(0,(.28-x)*25));P.fl.visible=P.fl.visible&&k>.01&&d<200;P.fl.material.uniforms.uK.value*=k}}")
r("P.near=new THREE.Group();P.far=new THREE.Group();","P.near=new THREE.Group();P.far=new THREE.Group();P.hi=new THREE.Group();if(P.hq)P.U={...U,two:1,...(P.or?{or:P.or}:{}),...(P.cl?{uCl:{value:new THREE.Vector2(...P.cl)}}:{})};")
r("G.add(P.near,P.far);await","G.add(P.near,P.far,P.hi);await")
r("P.near.visible=n;P.far.visible=!n}","P.near.visible=n&&!P.hOn;P.far.visible=!n}\n   {const h=P==hP&&n;if(h!=!!P.hOn){P.hOn=h;P.hi.visible=h;P.near.visible=n&&!h}}")
r("  for(const P of this.list){const d=P.dist,n=top.includes(P);","""  let hN=null,hd=1e9;for(const P of this.list)if(P.hq){const d=P.dist-P.rad;if(P.hOk&&d>this.HD)this.dropHq(P);if(d-(P==this.hq?6:0)<hd&&d<this.HL){hd=d-(P==this.hq?6:0);hN=P}}
  if(hN&&!hN.hOk&&hN.isNear&&!(hN.hNo>performance.now())){if(this.hq&&this.hq!=hN)this.dropHq(this.hq);this.wantHq(hN)}const hP=this.hq&&this.hq.hOk&&this.hq.dist-this.hq.rad<this.HN+(this.hq.hOn?3:0)?this.hq:null;
  for(const P of this.list){const d=P.dist,n=top.includes(P);""")
r("const q=P.near.visible,f=P.far.visible,m=[]","const m=[]") if s.count("const q=P.near.visible,f=P.far.visible,m=[]")==1 else None
r("import {next,prebuild,bite} from './load.js';","import {next,prebuild,bite,again} from './load.js';")
import re as _re
r("if(em>.01&&!cl_){vec3 c=em>.77?","if(em>.01&&em<.28&&!cl_){vec3 q=vColor.rgb*vColor.rgb*2.,c=em<.13?q*vec3(1.,.64,.12)*.85:em<.18?q*q*.55+q*.35:em<.22?q0*.5:mix(vec3(1.),clamp(abs(fract(q.r+uTime*.05+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.),.97)*q.g*q.g*3.4;totalEmissiveRadiance+=c*(uNight*2.2+.05);if(em>.22)diffuseColor.rgb=vec3(q.g*.85);diffuseColor.rgb*=mix(1.,.3,uNight);}else if(em>.01&&!cl_){vec3 c=em>.77?")
r("else if(em>.01&&!cl_){vec3 c=em>.77?","else if(em>.305&&em<.32){totalEmissiveRadiance+=vColor.rgb*vColor.rgb*vec3(1.,.60,.17)*2.*uNight;diffuseColor.rgb*=.07;}else if(em>.32&&em<.35){float k=sin(vAw.x*.16+vAw.z*.13+uTime*.17)*.5+.5;vec3 c=mix(vec3(.045,.07,1.),vec3(.26,.05,1.),k);if(!gl_FrontFacing){diffuseColor.rgb*=.28;totalEmissiveRadiance+=c*(.25+1.1*g1*g1)*(.8+2.4*exp(-vAw.y*.7))*uNight*1.8;}else if(em>.34)totalEmissiveRadiance+=c*(q0.g*1.0+.008)*(.25+.75*exp(-vAw.y*.45))*uNight;}else if(em>.01&&!cl_){vec3 c=em>.77?")
r("lamps:[[-7,.2,3.6,8,C(1.7,.85,.25)],[1,.2,3.6,8,C(1.7,.75,.22)],[8,.2,3.6,8,C(1.7,.6,.3)]]","lamps:[[-7,.2,3.6,8,C(.95,.44,.14)],[1,.2,3.6,8,C(.95,.40,.13)],[8,.2,3.6,8,C(.95,.36,.15)]]")
r("pool:[[-7.5,1.6,0,20,46,'v'],[-.5,1.6,0,20,46,'v'],[7.5,1.6,0,20,46,'v'],[-4,1.2,4.5,14,16],[5,1.2,4.5,14,16]]","pool:[[-.5,1.6,0,20,46,'l'],[-7.5,1.6,0,20,46,'l'],[7.5,1.6,0,20,46,'l'],[-4,1.2,4.5,14,16],[5,1.2,4.5,14,16]]")
r("ex.key='art'+kind+(U.lc||'')","ex.key='art'+kind+(U.lc||'')+(U.or||'')")
# folded panels: the corner colours say where in its panel a point lies (r, g: along the ridge, b: towards the notch), so folds, edges and the light behind them are worked out here
r("    if(U.lc)f=f.replace(","""    if(U.or)f=f.replace(HOLE,HOLE+'\\nuniform vec4 uSh[5];').replace('vec3 q=vColor.rgb*vColor.rgb;vec4 dt=',`vec3 bc=vColor.rgb;float su=bc.r+bc.g+bc.b,bolt=1.-step(.25,su),ring=step(.25,su)*(1.-step(.86,su)),dn_=length(vAw-cameraPosition);
      vec3 px_=dFdx(vAw),py_=dFdy(vAw),gn_=cross(px_,py_);float gd_=max(dot(gn_,gn_),1e-12);vec3 ax_=cross(py_,gn_)/gd_,ay_=cross(gn_,px_)/gd_,bx_=dFdx(bc),by_=dFdy(bc);vec3 gw_=vec3(length(ax_*bx_.r+ay_*by_.r),length(ax_*bx_.g+ay_*by_.g),length(ax_*bx_.b+ay_*by_.b)),di_=bc/max(gw_,vec3(1e-3));float pw_=sqrt(length(gn_))*.9+1e-4;
      float fold=1.-smoothstep(.004,.013+pw_,di_.b),cre=1.-smoothstep(.0015,.005+pw_,min(di_.r,di_.g));fold*=min(1.,.022/(pw_+.012));cre*=min(1.,.007/(pw_+.004));
      vec2 cq=vAw.xz-uSh[id].xy;float an_=atan(cq.y,cq.x);vec2 su_=vec2(an_*1.1,vPk.b*2.6)+float(id)*.37;vec4 sg_=texture2D(uG,su_*.55,3.),sf_=texture2D(uG,su_*2.3+.3);float flu=sin(di_.b*420.)*(1.-smoothstep(.0016,.0045,pw_));
      float dirt=clamp(.14+.28*(sg_.g-.42)+.35*exp(-max(vAw.y,0.)*1.3)+.30*fold+.12*cre,0.,.75);
      vec3 q=mix(vec3(.80,.765,.685),vec3(.54,.43,.30),dirt)*(1.+.05*flu)*(1.-.50*fold)*(1.-.14*cre)*(.93+.14*sf_.g)*(.62+.38*vPk.a);if(bolt>.5)q=vec3(.55,.54,.50);if(ring>.5)q=vec3(.62,.66,.58);vec4 dt=`)
      .replace('diffuseColor.rgb=md<.2?','diffuseColor.rgb=true?q:md<.2?').replace('float roughnessFactor=md>.65&&md<.85?.5:.72;','float roughnessFactor=bolt>.5?.2:.80;')
      .replace('else if(md<.65){e=','else if(ring>.5)e=vec3(.62,1.,.58)*2.6;else if(md<.65||md>.85){float hot=.95+.42*sin(an_*2.3+float(id)*2.+sin(vPk.b*7.)*1.4)*sin(vPk.b*9.+an_*1.3+float(id)),bk=(.12+1.15*pow(clamp(bc.b,0.,1.),.95))*hot*(.55+.45*abs(dot(normal,normalize(vViewPosition))))*(1.-.80*fold)*(1.-.30*cre)*(1.+.10*flu)*(1.-.35*dirt);vec3 cc=uShC[id];if(md>.85){float h=vPk.b,rb=smoothstep(-.25,.25,sin(uTime*.045+fi*.35+1.));vec3 ra=mix(mix(vec3(.03,.22,1.),vec3(.02,.85,.42),smoothstep(.12,.48,h)),vec3(1.,.42,.05),smoothstep(.55,.80,h));ra=mix(ra,cc,smoothstep(.78,1.,h));cc=mix(mix(vec3(.80,.78,1.),mix(vec3(.80,.60,.95),cc,.45),smoothstep(.35,1.,h))*.62,ra,rb);}else cc=mix(cc,uShC[(id+2)%5],.22*smoothstep(.45,1.,vPk.b));if(bolt>.5)bk=1.7;cc=max(mix(vec3(dot(cc,vec3(.3,.5,.2))),cc,1.12),0.);e=cc*bk*1.0;}else if(md<.65){e=')
      .replace('md>.65&&md<.85?q*vec3(1.4,1.2,1.)*th*.42+vec3(.0):vec3(0.)','q*vec3(1.,.9,.72)*(.3+.7*bc.b)*(1.-.6*fold)*th*.55');
    if(U.lc)f=f.replace(""")
# I'm Fine: signs with real holes. 'sign' for the light versions, 'signq' from close by with a picture twice as fine
r("async extra(k){const v=k=='sign'?this.xS:k=='cut'?this.xC:null;","async extra(k){if(k=='sign'||k=='signq'){const v=k=='sign'?this.xS:this.xQ;if(v.value)return;const S=(k=='sign'?1024:2048)*(this.low?.5:1),b=await again(async()=>{const r=await fetch(k=='sign'?'tex/art_signs.webp':'tex/hq/signs.webp');if(!r.ok)throw Error('signs '+r.status);return createImageBitmap(await r.blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none',resizeWidth:S,resizeHeight:S,resizeQuality:'high'})});if(v.value)return;const t=new THREE.Texture(b);t.flipY=false;t.anisotropy=this.low?4:8;t.colorSpace=THREE.NoColorSpace;t.needsUpdate=true;v.value=t;this.R.initTexture(t);return}\n  const v=k=='cut'?this.xC:null;")
r("this.xS={value:null};","this.xS={value:null};this.xQ={value:null};")
r("uSg:this.xS,","uSg:kind=='signq'?this.xQ:this.xS,")
r("/leaf|birds|glow|cut|hq/.test(kind)","/leaf|birds|glow|cut|hq|sign/.test(kind)")
r("P['m'+k]||(P['m'+k]=this.mat(k,P.U));o.receiveShadow=true;","P['m'+k]||(P['m'+k]=this.mat(k,k=='signq'?U:P.U));o.receiveShadow=true;")
r("for(const o of L){const k=o.name.replace(/_\\d+$/,'');o.material=k=='glow'","for(const o of L){const k=o.name.replace(/_\\d+$/,'');if(k=='signq')await this.extra(k);o.material=k=='glow'")
r("if(this.hq==P)this.hq=null}","if(this.hq==P)this.hq=null;if(P.msignq&&this.xQ.value){this.xQ.value.dispose();this.xQ.value=null}}")
a_=s.index("   if(kind=='sign')f=f.replace(HOLE");b_=s.index("\n",s.index("metalnessFactor=.12;');",a_))
s=s[:a_]+"""   if(kind=='sign'||kind=='signq')f=f.replace(HOLE,HOLE+'\\nuniform sampler2D uSg;'+(kind=='signq'?'uniform highp sampler2DArray uQA,uQB;':'')).replace('#include <color_fragment>',`vec4 tg=texture2D(uSg,vAu);if(tg.a<.5)discard;vec3 q=vColor.rgb*vColor.rgb,sg=tg.rgb*tg.rgb;`+(kind=='signq'?`float dn=length(vAw-cameraPosition),nk=1.-smoothstep(6.,15.,dn),bk=gl_FrontFacing?0.:1.,al_=step(vPk.r,.5)*step(vPk.g,.3);vec2 su_=vAu*9.;vec3 sa=texture(uQA,vec3(su_,1.)).rgb,sb=texture(uQB,vec3(su_,1.)).rgb,sc_=texture(uQB,vec3(su_*3.7+.3,1.)).rgb;
      vec2 hx=vAu*8.9/.011,h1=mod(hx,vec2(1.,1.732))-vec2(.5,.866),h2=mod(hx-vec2(.5,.866),vec2(1.,1.732))-vec2(.5,.866),hq=abs(dot(h1,h1)<dot(h2,h2)?h1:h2);float he=max(hq.x,dot(hq,vec2(.5,.866))),lu=dot(sg,vec3(.33)),hk=al_*(1.-bk)*(1.-smoothstep(1.2,3.2,dn));
      sg*=mix(1.,.74+.62*sa.g,.55*nk);sg*=1.-smoothstep(.45,.9,lu)*.16*al_;sg*=1.-hk*.13*smoothstep(.40,.47,he);diffuseColor.rgb=mix(sg*1.08,vec3(.27,.265,.245)*(.6+.8*sa.g)*mix(vec3(.75,.55,.42),vec3(1.),al_),bk)*q;`:`diffuseColor.rgb=(gl_FrontFacing?sg*1.08:vec3(.20,.19,.175))*q;`))
     .replace('#include <roughnessmap_fragment>',kind=='signq'?'float roughnessFactor=clamp(vPk.r+(sb.b-.5)*.5+(sc_.b-.5)*.25*nk+.12*bk,.12,1.);':'float roughnessFactor=.52;').replace('#include <metalnessmap_fragment>',kind=='signq'?'float metalnessFactor=mix(vPk.g,.6*al_+.2,bk);':'float metalnessFactor=.12;');
   if(kind=='signq')f=f.replace('#include <normal_fragment_maps>',`{vec3 dpx=dFdx(-vViewPosition),dpy=dFdy(-vViewPosition);vec2 gx=dFdx(vAu),gy=dFdy(vAu);vec3 a=cross(dpy,normal),b=cross(normal,dpx);vec3 T=a*gx.x+b*gy.x,B=a*gx.y+b*gy.y;float k=max(dot(T,T),dot(B,B));if(k>0.){k=inversesqrt(k)*sign(dot(dpx,a));vec2 nn=(sb.rg-.5)*.9+(sc_.rg-.5)*.5*nk;normal=normalize(normal+(T*nn.x+B*nn.y)*k);}}`);"""+s[b_:]
r("im-fine',n:","im-fine',hq:['steel','scuff','frame'],n:")
r("rad:15.5,h:8.2,hit:[[-13.6,-.6,1.9],[-10.4,-.6,1.9],[-7,-.6,1.9],[-3.7,-.6,1.9],[-.3,-.6,1.9],[3,-.6,1.9],[6.3,-.6,1.9],[9.6,-.2,1.6],[13.6,-.6,2.1]]","rad:16.5,h:8,hit:[[-14.5,-.8,1.9],[-11.8,-.8,1.9],[-7.9,-.8,1.9],[-4,-.8,1.9],[-.7,-.8,1.9],[2.1,-.8,1.9],[5,-.8,1.9],[7.5,-.8,1.9],[13.3,-.8,2.2],[-17.2,2.6,.5]]")
open(sys.argv[2],'w').write(s);print('ok')
