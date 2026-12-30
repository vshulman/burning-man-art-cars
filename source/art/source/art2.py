# makes the 19-piece art.js out of the eight-piece one: art2.py in out
import sys,json
s=open(sys.argv[1]).read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80];s=s.replace(a,b) if n==0 else s.replace(a,b,n)
SH=json.load(open('out/shrumen.json'))
R("eight real Burning Man pieces, modelled from photographs (source/art/). Each one is two meshes at most, near and far,\n// and loads after the first car.","real Burning Man pieces, modelled from photographs (source/art/). Each one has a light version,\n// loaded after the first car, and a detailed one that loads as you come closer and goes again when you leave.")
R("// hit: circles","// s: size, if not 1\n// hit: circles")
NEW=r""",
 {id:'hybycozo',n:'HYBYCOZO',y:2014,by:'Yelena Filipchuk and Serge Beaulieu',d:"Laser-cut steel lanterns that throw their patterns across the ground, named for a bypass in The Hitchhiker’s Guide.",x:-50,z:-64,r:.5,rad:7.5,h:2.4,hit:[[0,1.6,1.15],[-5,-2.6,1.2],[5.2,-2,1.2]],lamps:[[0,1.2,1.6,7,C(1.5,.95,.5)],[-5,1.2,-2.6,6,C(1.4,.9,.48)],[5.2,1.2,-2,6,C(1.4,.9,.48)]],pool:[]},
 {id:'pulse-and-bloom',n:'Pulse & Bloom',y:2014,by:'Shilo Shiv Suleman, Saba Ghole, Rohan Dixit and team',d:"Twenty tall lotuses. Lay your hands on a sensor and a flower glows in time with your heartbeat.",x:58,z:-46,r:.2,rad:9.5,h:6,hit:FL,lamps:[[-3,3.6,1.5,8,C(.10,.34,1.5)],[3.4,3.4,2.6,8,C(.10,.42,1.5)],[1.5,3,-4,8,C(.16,.30,1.5)]],pool:[[-2.5,3.4,1,24,34,'l'],[3.5,3.2,-1,24,30,'l']]},
 {id:'shrumen-lumen',n:'Shrumen Lumen',y:2016,by:'FoldHaus Art Collective',d:"Five origami mushrooms. Stand beneath one and its cap swells and changes color.",x:-142,z:-42,r:.4,rad:7.5,h:6,hit:SHIT,lamps:[[0,3.6,1.6,8,C(1,.3,.5)],[-4.6,3.4,-1,7,C(1,.3,.5)],[4.7,3.2,-.4,7,C(1,.3,.5)]],pool:[[0,2.4,1.6,18,40,'m'],[-4.6,2.2,-1,16,30,'m'],[4.7,2.2,-.4,16,30,'m']]},
 {id:'red-hood',n:'',x:152,z:-46,r:-.9,rad:2.8,h:3.4,hit:[[0,0,1.7]],lamps:[[0,1.9,1.1,3.4,C(.9,.5,.3)]],pool:[]},
 {id:'ursa-mater',n:'Ursa Mater',y:2017,by:'Mr. and Mrs. Ferguson',d:"A mother grizzly and her two cubs, their fur made of about 205,000 pennies.",x:-34,z:-168,r:.35,rad:2.6,h:3.7,hit:[[0,.2,1.6]],lamps:[[-1.8,.3,3.2,8,C(1.5,.95,.5)],[2.4,.3,2.4,8,C(1.4,.85,.45)]],pool:[[0,1.2,3,13,18]]},
 {id:'im-fine',n:'I’m Fine',y:2024,by:'Oleksiy Sai, with Vitaliy Deynega and Anatoliy Tapolskyi',d:"Letters built from Ukrainian road signs, fences and gates, torn by bullets and shrapnel.",x:62,z:-196,r:-.12,rad:15.5,h:8.2,hit:[[-13.6,-.6,1.9],[-10.4,-.6,1.9],[-7,-.6,1.9],[-3.7,-.6,1.9],[-.3,-.6,1.9],[3,-.6,1.9],[6.3,-.6,1.9],[9.6,-.2,1.6],[13.6,-.6,2.1]],lamps:[[-9.5,.3,5,14,C(1.6,1.35,1.05)],[0,.3,5,14,C(1.6,1.35,1.05)],[9.5,.3,5,14,C(1.6,1.35,1.05)]],pool:[[-8,1.4,4.5,18,26],[0,1.4,4.5,18,26],[8,1.4,4.5,18,26]]},
 {id:'trojan-horse',n:'Trojan Horse',y:2011,by:'Douglas Bevans and team',d:"Fifty feet tall. More than 500 people hauled it across the playa before it burned.",x:-236,z:-66,r:1.0,s:.82,rad:9.5,h:15.6,hit:[[-1.6,-6.6,2],[1.6,-6.6,2],[-1.6,-2.5,2],[1.6,-2.5,2],[-1.6,2.5,2],[1.6,2.5,2],[-1.6,6.6,2],[1.6,6.6,2],[0,9.4,1.8],[0,-9.4,1.8]],lamps:[[0,5,0,16,C(1.5,.05,.03)],[0,12,3,14,C(1.5,.05,.03)]],pool:[[0,4,3,34,60,'r'],[0,4,-4,30,50,'r']]},
 {id:'steampunk-tree-house',n:'Steampunk Tree House',y:2007,by:'Sean Orlando and the Five Ton Crane Arts Group',d:"Forty feet of recycled steel and wood to climb up into, with an organ of steam whistles.",x:240,z:-62,r:-.8,rad:5,h:12.4,hit:[[0,0,1.7],[2.9,-1,.7]],lamps:[[2.6,.4,3.4,15,C(1.8,1.05,.45)],[-2.8,.4,2,14,C(1.6,.85,.35)],[0,4,.4,5,C(1.6,.16,.10)]],pool:[[1,1.4,2.6,20,34]]},
 {id:'black-rock-lighthouse',n:'The Black Rock Lighthouse Service',y:2016,by:'Jonny and Max Poynton',d:"Crooked wooden towers joined by rope bridges, built by a father and son. The tallest stood over 60 feet.",x:254,z:-196,r:-.7,rad:13,h:17.6,hit:[[1.7,-2,2.6],[-7.6,-1.2,2.1],[9.1,-1.2,2.1],[-2.7,4.9,1.9],[14.1,5.6,1.5]],lamps:[[-3.4,1,2.6,17,C(1.9,1.2,.55)],[5.6,1,1.8,17,C(1.9,1.2,.55)],[1.7,14.6,-2,8,C(1.9,1.3,.7)]],pool:[[-2,2,2,30,80],[7,2,1,28,60],[1.7,15,-2,46,50]]},
 {id:'rose-wonders',n:'Rose Wonders',y:2025,by:'Thomas Dambo',d:"A 27-foot troll made of old pallets. Hidden stairs climb through her hair up to her open hands.",x:-246,z:-196,r:.75,rad:4.8,h:8.2,hit:[[0,-.4,2.9],[0,2,2.3]],lamps:[[-2.6,.3,6,13,C(1.5,1,.55)],[2.8,.3,5.4,13,C(1.4,.92,.5)]],pool:[[0,1.6,5,20,26]]},
 {id:'looners-balloon',n:'Hot air balloon',y:2023,by:'Looners Camp',d:"A balloon on a tether that took riders 50 feet up at sunrise and sunset, with live DJ sets.",x:86,z:-346,r:.2,rad:9,h:32,hit:TETH,lamps:[[0,11.4,0,9,C(1.8,.9,.35)]],pool:[[0,9,0,44,60,'b2']]}];
"""
import math
bl=json.load(open('out/bloom.json'));FLH='['+','.join(f'[{x},{z},{.8+.16*(.62+.36*h/5.5)+.12:.2f}]' for _,h,_,x,z in bl)+']'
SHIT='['+','.join(f'[{x},{z},{.95*k:.2f}]' for x,z,h,k in SH)+']'
T=[]
for a in(.5,2.4,4.0,5.4):
    for t in(.82,.9,1.0):q=1+29*t;T.append(f'[{math.cos(a)*q:.1f},{-math.sin(a)*q:.1f},.4]')
NEW=NEW.replace('hit:FL','hit:'+FLH).replace('SHIT',SHIT).replace('TETH','['+','.join(T)+']')
i=s.index("pool:[]}];\n");s=s[:i]+"pool:[]}"+NEW+s[i+len("pool:[]}];\n"):]
R("HOLE='#include <common>';","HOLE='#include <common>',SHR="+json.dumps(SH).replace(' ','')+",BEAM=[1.78,15.2,-2.16];")
# ---- materials
R("normalize(mat3(modelMatrix)*objectNormal);')};","normalize(mat3(modelMatrix)*objectNormal);')};\n// what each flower or mushroom shows after dark: one colour per piece of the group, the same for the shader and for the light on the ground\nconst HUE='vec3 hq(float h){return clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);}\\n';")
R("mat(kind,U,far){","mat(kind,U){")
R("uB:{value:this.tB},...U}","uB:{value:this.tB},uSg:this.xS,uCt:this.xC,uSh:this.uSh,uShC:this.uShC,...U}")
R("/leaf|birds/.test(kind)","/leaf|birds|glow|cut/.test(kind)")
R("float em=vPk.a,dn=","float em=vPk.a,ly=vPk.b,dn=")
R("vec4 dt=texture(uD,vec3(vAu*.9,floor(vPk.b*3.+.5)));float em=vPk.a,ly=vPk.b,","float em=vPk.a,ly=abs(vPk.b-.5)<.05?4.:abs(vPk.b-.2)<.05?5.:floor(vPk.b*3.+.5);vec4 dt=texture(uD,vec3(vAu*.9,ly));float ")
R("up*(.22+.35*g));}`)","up*(.22+.35*g)*(ly==4.?.4:1.));if(ly==5.)diffuseColor.rgb*=1.7;if(ly==4.)diffuseColor.rgb*=.35+1.3*dt.r;}`)")
R("k=1.5+.5*sin(uTime*(2.+fract(i*.71)*5.)+i);}else if","k=1.5+.5*sin(uTime*(2.+fract(i*.71)*5.)+i);}else if(em>.89){c=vec3(1.,.022,.012);k=1.25;}else if")
GLOW=r"""
   // lit from inside: lotus petals, folded mushrooms, balloon cloth
   if(kind=='glow'){s.vertexShader=s.vertexShader.replace(HOLE,HOLE+'\nuniform vec4 uSh[5];').replace('#include <begin_vertex>',`#include <begin_vertex>\nif(_pack.g>.3&&_pack.g<.6){vec4 q=uSh[int(_pack.r*255.+.5)];vec3 w=(modelMatrix*vec4(position,1.)).xyz;vec2 e=normalize(w.xz-q.xy+1e-4),dl=(uv-vec2(.5,.5))*8.*q.z;vec3 o=vec3(e.x*dl.x,-dl.y,e.y*dl.x);transformed+=transpose(mat3(modelMatrix))*o/dot(modelMatrix[0].xyz,modelMatrix[0].xyz);}`);
    f=f.replace(HOLE,HOLE+'\nuniform vec3 uShC[5];'+HUE).replace('#include <color_fragment>',`int id=int(vPk.r*255.+.5);float md=vPk.g;vec3 q=vColor.rgb*vColor.rgb;vec4 dt=texture(uD,vec3(vAu*.9,3.));diffuseColor.rgb=md<.2?q*(.55+.9*texture2D(uG,vAu*vec2(.35,.5)).g):md>.65&&md<.85?q:q*(.93+.14*dt.r);`)
     .replace('#include <roughnessmap_fragment>','float roughnessFactor=md>.65&&md<.85?.5:.72;')
     .replace('#include <normal_fragment_begin>',`vec3 fn_=normalize(cross(dFdx(vAw),dFdy(vAw)));fn_*=dot(fn_,cameraPosition-vAw)>0.?1.:-1.;vec3 normal=normalize(vNormal);if(md>.2&&md<.65||md>.85)normal=normalize((viewMatrix*vec4(fn_,0.)).xyz);else if(dot(normal,vViewPosition)<0.)normal=-normal;vec3 nonPerturbedNormal=normal;`)
     .replace('#include <emissivemap_fragment>',`{vec3 e=vec3(0.);float fi=float(id),b=vPk.b;
      if(md<.2){float hz=.85+.5*fract(fi*.618),x=fract(uTime*hz+fi*.37),p=exp(-x*7.)+.55*exp(-fract(x-.24)*8.);float o=fract(fi*.7549+floor(uTime*.05+fi*.13)*.31);vec3 c=mix(vec3(.02,.16,1.),vec3(.05,.62,1.),fract(fi*.33));if(o>.86)c=vec3(1.,.42,.22);else if(o>.76)c=vec3(.35,.95,.35);e=c*(.30+1.1*p)*(1.45-1.05*vAu.y)*(.7+.6*texture2D(uG,vAu*vec2(.35,.5)).g)*(.8+.4*b)*.62;}
      else if(md<.65){e=uShC[id]*(.08+.92*vPk.a*vPk.a)*(.35+.65*abs(dot(normal,normalize(vViewPosition))))*.72;}
      else if(md>.85){float h=smoothstep(.02,.62,b);e=mix(vec3(.62,.60,.80),mix(vec3(.75,.42,.80),uShC[id],.35),h)*(.10+.90*vPk.a*vPk.a)*(.35+.65*abs(dot(normal,normalize(vViewPosition))))*.42;}
      else{float t=fract(uTime*.115),fl=smoothstep(0.,.02,t)*smoothstep(.30,.24,t)*(.85+.15*sin(uTime*31.)*sin(uTime*17.));e=q*vec3(1.,.62,.30)*exp(-b*2.1)*(.35+5.*fl);}
      totalEmissiveRadiance+=e*uNight;diffuseColor.rgb*=mix(1.,md>.65&&md<.85?1.:.45,uNight);
      #if NUM_DIR_LIGHTS>0
      {vec3 sd=directionalLights[0].direction;float th=max(0.,-dot(normal,sd));totalEmissiveRadiance+=q*directionalLights[0].color*(md<.2?vec3(1.,.86,.6)*th*.26:md>.65&&md<.85?q*vec3(1.4,1.2,1.)*th*.42+vec3(.0):vec3(0.));}
      #endif
      }`)}
   // plates cut by laser: real holes from close by, painted ones further away. The lamp inside lights the back of each plate
   if(kind=='cut')f=f.replace(HOLE,HOLE+'\nuniform sampler2D uCt;').replace('#include <color_fragment>',`int pt=int(vPk.r*3.+.5);vec4 ct=texture2D(uCt,vec2(vAu.x,(clamp(vAu.y,.004,.996)+(pt==3?1.:0.))/3.));float dn=length(vAw-cameraPosition),st=pt==1?ct.g:pt==2?ct.b:ct.r;if(st<mix(.5,.0,smoothstep(16.,46.,dn)))discard;st=mix(1.,st,smoothstep(12.,46.,dn));vec4 dt=texture(uD,vec3(vAu*2.,2.));vec3 q=vColor.rgb*vColor.rgb;diffuseColor.rgb=mix(vec3(.10,.075,.05),q*(.75+.5*dt.r),st);`)
     .replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(1.,.42,st);').replace('#include <metalnessmap_fragment>','float metalnessFactor=.55*st;')
     .replace('#include <emissivemap_fragment>',`totalEmissiveRadiance+=uNight*(gl_FrontFacing?vec3(1.,.62,.28)*(.05*st+1.0*(1.-st)):q*vec3(1.6,1.05,.55)*(.85*st+.3*(1.-st)));`);
   if(kind=='sign')f=f.replace(HOLE,HOLE+'\nuniform sampler2D uSg;').replace('#include <color_fragment>',`vec4 dt=texture(uD,vec3(vAu*6.,2.));vec3 tg=texture2D(uSg,vAu).rgb,q=vColor.rgb*vColor.rgb;diffuseColor.rgb=mix(vec3(dot(tg*tg,vec3(.33))),tg*tg,.88)*q*(.98+.60*dt.r);`)
     .replace('#include <roughnessmap_fragment>','float roughnessFactor=.50+.3*dt.r;').replace('#include <metalnessmap_fragment>','float metalnessFactor=.12;');
"""
R("\n   if(kind=='leaf'){",GLOW+"   if(kind=='leaf'){")
# leaf has its own hq; fine
# ---- loading
R("this.near=null;this.group","this.near=null;this.xS={value:null};this.xC={value:null};this.uSh={value:SHR.map(()=>new THREE.Vector4())};this.uShC={value:SHR.map(()=>C(0,0,0))};this.MAX=this.low?2:4;this.LOAD=this.low?80:150;this.DROP=this.low?110:230;this.jobs=Promise.resolve();this.group")
R(" pics(){const load=async u=>{const i=new Image();i.src=u;await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(i,0,0);return g.getImageData(0,0,c.width,c.height)};",
""" // pictures only one piece needs, made when it arrives
 async extra(k){const v=k=='sign'?this.xS:k=='cut'?this.xC:null;if(!v||v.value)return;const i=new Image();i.src='tex/art_'+(k=='sign'?'sg':'cut')+'.webp';await i.decode();const q=this.low?.5:1,c=document.createElement('canvas');c.width=i.width*q;c.height=i.height*q;c.getContext('2d').drawImage(i,0,0,c.width,c.height);const t=new THREE.CanvasTexture(c);t.flipY=false;t.anisotropy=this.low?4:8;t.colorSpace=THREE.NoColorSpace;if(v.value)return;v.value=t;this.R.initTexture(t)}
 pics(){const load=async u=>{const i=new Image();i.src=u;await i.decode();const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(i,0,0);return g.getImageData(0,0,c.width,c.height)};""")
R("load('tex/art_d.webp'),load('tex/art_g.webp')]).then(([d,g])=>{","load('tex/art_d.webp'),load('tex/art_g.webp'),load('tex/art_d2.webp')]).then(([d,g,d2])=>{const all=new Uint8Array(512*512*4*6);all.set(d.data);all.set(d2.data,512*512*16);")
R("new THREE.DataArrayTexture(new Uint8Array(d.data.buffer),512,512,4)","new THREE.DataArrayTexture(all,512,512,6)")
i=s.index(" async one(P){");j=s.index(" // foc: what the camera looks at")
s=s[:i]+r""" // reads one file and hangs its meshes in the piece, out of sight until their shaders and shapes are ready
 async part(P,to,file){const g=await this.parse(await this.model('models/art/'+file+'.json')),L=g.scene.children.slice();for(const o of L){const k=o.name.replace('far_','').replace(/_\d+$/,'');await this.extra(k);o.material=k=='mir'?(this.mm||(this.mm=this.orb(P))):P['m'+k]||(P['m'+k]=this.mat(k,P.U));o.receiveShadow=k!='mir';o.castShadow=!!P.cast;o.geometry.boundingSphere||o.geometry.computeBoundingSphere();if(k=='glow'&&P.id=='shrumen-lumen')o.geometry.boundingSphere.radius*=1.3;to.add(o)}
  to.visible=false;P.G.updateMatrixWorld(true);await prebuild(this.R,this.scene,this.views()[0],to);await next()}
 async one(P){const G=new THREE.Group(),sz=P.s||1;G.position.set(P.x,0,P.z);G.rotation.y=P.r;G.scale.setScalar(sz);const cs=Math.cos(P.r)*sz,sn=Math.sin(P.r)*sz,wx=P.wx=(x,z)=>[P.x+x*cs+z*sn,P.z-x*sn+z*cs];const U=lampU();P.U=U;P.lc=P.lamps.map(l=>l[4].clone());
  P.lamps.forEach((l,i)=>{const[x,z]=wx(l[0],l[2]);U.uAL.value[i].set(x,l[1]*sz,z,l[3]);U.uAC.value[i].copy(l[4])});
  if(P.id=='shrumen-lumen')SHR.forEach((q,i)=>{const[x,z]=wx(q[0],q[1]);this.uSh.value[i].set(x,z,0,0)});
  P.G=G;P.near=new THREE.Group();P.far=new THREE.Group();P.isNear=false;P.has=0;G.add(P.near,P.far);await this.part(P,P.far,P.id+'_far');
  if(P.id=='serpent-mother')await this.fire(P,G);if(P.id=='the-orb')this.ground_();if(P.id=='hybycozo')this.cast(P);if(P.id=='black-rock-lighthouse')this.beam(P);
  P.far.visible=true;P.near.visible=false;this.group.add(G);G.updateMatrixWorld(true);
  for(const h of P.hit){const[x,z]=wx(h[0],h[1]);this.world.solid.push([x,z,h[2]*sz])}
  const PC={v:[.55,.18,1.5],b:[.15,.22,1.6],f:[1.7,.62,.16],l:[.10,.34,1.5],r:[1.5,.05,.03],b2:[1.7,.75,.28]};P.pl=[];for(const l of P.pool){const[x,z]=wx(l[0],l[2]);const c=PC[l[5]]?C(...PC[l[5]]):P.lc[0].clone();const e=[x,l[1]*sz,z,l[3],c,l[4]];P.pl.push([e,c.clone(),l[5]]);this.world.lights.push(e)}
  this.world.places&&this.world.places.push({k:'art',x:P.x,z:P.z,n:P.n||undefined,by:P.by,y:P.y,d:P.d,r:P.rad});this.list.push(P)}
 // the detailed version comes and goes. One at a time, so that a drive never waits for two
 want(P){if(P.has)return;P.has=1;this.jobs=this.jobs.then(async()=>{if(P.dist>this.DROP+P.rad){P.has=0;return}try{await this.part(P,P.near,P.id);P.has=2}catch(e){console.error(P.id,e);P.near.clear();setTimeout(()=>P.has=0,20000)}})}
 drop(P){P.has=0;P.isNear=false;P.near.visible=false;P.far.visible=true;for(const o of P.near.children.slice()){o.geometry.dispose();o.removeFromParent()}}
 // light through the cut steel, drawn on the ground around each lamp
 cast(P){const p=[],u=[],c=[],ix=[];P.lamps.forEach((l,i)=>{const o=p.length/3;for(const[a,b]of[[-1,-1],[1,-1],[1,1],[-1,1]]){p.push(l[0]+a*9,.035+i*.004,l[2]+b*9);u.push((a+1)/2,(b+1)/2);c.push(i==0?1:0,i==1?1:0,i==2?1:0)}ix.push(o,o+2,o+1,o,o+3,o+2)});const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));g.setAttribute('ch',new THREE.Float32BufferAttribute(c,3));g.setIndex(ix);
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,toneMapped:false,uniforms:{uCt:this.xC,uNight:shared.uNight},vertexShader:'attribute vec3 ch;varying vec2 vU;varying vec3 vC,vW;void main(){vU=uv;vC=ch;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',
   fragmentShader:'varying vec2 vU;varying vec3 vC,vW;uniform sampler2D uCt;uniform float uNight;void main(){vec2 q=(vU-.5)*2.;float r=length(q);if(r>1.)discard;vec3 t=texture2D(uCt,vec2(vU.x,(clamp(vU.y,.003,.997)+2.)/3.)).rgb;float a=dot(t,vC),d=r*9.;gl_FragColor=vec4(vec3(1.,.60,.30)*a*uNight*.42/(1.+d*d*.055)*(1.-smoothstep(.55,1.,r))*exp(-length(vW-cameraPosition)*.004),1.);}'});
  const o=new THREE.Mesh(g,m);o.name='fx';o.renderOrder=1;P.G.add(o);P.fx=o}
 // one thin beam that turns with the lamp of the tallest tower
 beam(P){const g=new THREE.PlaneGeometry(1,1,1,1).translate(.5,0,0),m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,toneMapped:false,uniforms:{uNight:shared.uNight,uTime:shared.uTime},vertexShader:`varying vec2 vU;varying float vD;uniform float uTime;void main(){vU=vec2(position.x,position.y*2.);float a=uTime*.32;vec3 d=normalize(vec3(cos(a),.035,sin(a))),o=(modelMatrix*vec4(${BEAM.map(v=>v.toFixed(2)).join(',')},1.)).xyz,p=o+d*(position.x*170.+.5),s=normalize(cross(d,cameraPosition-o));vD=abs(dot(normalize(cameraPosition-o),d));gl_Position=projectionMatrix*viewMatrix*vec4(p+s*position.y*(.7+position.x*9.),1.);}`,
   fragmentShader:'varying vec2 vU;varying float vD;uniform float uNight;void main(){float a=exp(-vU.y*vU.y*5.)*pow(1.-vU.x,2.)*(1.-abs(vU.y));gl_FragColor=vec4(vec3(1.,.90,.72)*a*uNight*(.16+.25*vD*vD),1.);}'});const o=new THREE.Mesh(g,m);o.frustumCulled=false;o.name='fx';P.G.add(o);P.fx=o}
"""+s[j:]
R("let best=null,bd=1e9;\n  for(const P of this.list){const dx=cam.position.x-P.x,dz=cam.position.z-P.z,d=Math.hypot(dx,dz),n=P.isNear?d<this.NEAR+P.rad+6:d<this.NEAR+P.rad;if(n!=P.isNear){",
"let best=null,bd=1e9;\n  // the nearest few show their detailed version\n  for(const P of this.list){P.dist=Math.hypot(cam.position.x-P.x,cam.position.z-P.z);if(!P.has&&P.dist<this.LOAD+P.rad)this.want(P);else if(P.has==2&&P.dist>this.DROP+P.rad)this.drop(P)}\n  const top=this.list.filter(P=>P.has==2&&P.dist<this.NEAR+P.rad+(P.isNear?6:0)).sort((a,b)=>a.dist-(a.isNear?4:0)-b.dist+(b.isNear?4:0)).slice(0,this.MAX);\n  for(const P of this.list){const d=P.dist,n=top.includes(P);if(n!=P.isNear){")
R("if(o.isMesh&&o.name!='flames')","if(o.isMesh&&o.name!='flames'&&o.name!='fx')")
R("   if(P.id=='the-orb'){const s=","""   if(P.fx)P.fx.visible=nt>.02&&(P.id!='hybycozo'||d<170);
   if(P.id=='shrumen-lumen'){// each cap swells and folds in its own time, and changes colour as it does
    const W=[[1,.03,.16],[.06,.85,.10],[1,.52,.05],[1,.10,.04],[.10,.45,1],[.75,.12,.95]];SHR.forEach((q,i)=>{const u=t*.055+i*.37,k=.5-.5*Math.cos(u*6.2832);this.uSh.value[i].z=k*k*(3-2*k);const v=u+.5*(i%2)+i*2,a=W[Math.floor(v)%6],b=W[(Math.floor(v)+1)%6],m=Math.min(1,Math.max(0,(v%1-.75)*4)),c=this.uShC.value[i];c.setRGB(a[0]+(b[0]-a[0])*m,a[1]+(b[1]-a[1])*m,a[2]+(b[2]-a[2])*m);if(i<3){P.U.uAC.value[i].copy(c).multiplyScalar(1.3);P.pl[i][0][4].copy(c).multiplyScalar(1.1)}})}
   if(P.id=='looners-balloon'){const x=(t*.115)%1,k=x<.27?1:.06;P.U.uAC.value[0].copy(P.lc[0]).multiplyScalar(k);for(const e of P.pl)e[0][4].copy(e[1]).multiplyScalar(k)}
   if(P.id=='the-orb'){const s=""")
open(sys.argv[2],'w').write(s)
