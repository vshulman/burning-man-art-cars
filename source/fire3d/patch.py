import re,sys
p=sys.argv[1]+'/app.js';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,('missing',a[:80]);s=s.replace(a,b) if n==0 else s.replace(a,b,n)
r("import {VFire,STYLES,noise3} from './vfire.js';","import {noise3} from './noise3.js';\nimport {Flames,FIRE_LAYER,NS,H as FH,W as FW} from './flame.js';")
r("import {Bursts} from './fire.js';\nimport FM from './firemeta.js';\n","")
# depth for the fire pass
r("{type:THREE.HalfFloatType,samples:4});const comp","{type:THREE.HalfFloatType,samples:4,depthTexture:new THREE.DepthTexture(4,4,THREE.UnsignedIntType)});const comp")
r("bursts,vf,n3t","fl,n3t")
r(",tex('tex/fire0.jpg'),tex('tex/fire1.jpg')]);","]);");r("const[a,b,c1,c2,pf,f0,f1]=","const[a,b,c1,c2,pf]=")
r(" for(const t of[f0,f1]){t.colorSpace=THREE.NoColorSpace;t.generateMipmaps=false;t.minFilter=THREE.LinearFilter}uFT.value=f0;\n","")
i=s.index("bursts=new Bursts(");j=s.index("drift=new Drift(",i)
s=s[:i]+"fl=new Flames(R,low,n3t);uFT.value=fl.sheet;fl.load('models/flame.json').then(()=>uFT.value=fl.sheet).catch(console.error);scene.add(fl.mesh);comp.insertPass(fl.pass.bind(scene,cam),1);cube.children.forEach(c=>c.layers.enable(FIRE_LAYER));mir.fire=1<<FIRE_LAYER;"+s[j:]
r("dustP.mesh,bursts.mesh,drift.mesh","dustP.mesh,drift.mesh")
# the look of flames on the cars: light from where each one is, and its picture in the metal
i=s.index("  // flames mirrored in the metal");j=s.index("reflectedLight.directSpecular+=col*mix(material.specularColor,vec3(1.),.04);}}`)",i)
s=s[:i]+"""  // every flame lights the metal from where it burns, and shows up in it: follow the reflected ray to the plane of the flame and read the same frame there
  if(uFN>0){vec3 wn=inverseTransformDirection(normal,viewMatrix),wv=normalize(vFW-cameraPosition),rr=reflect(wv,wn);float ro=material.roughness;for(int i=0;i<uFN;i++){vec4 b=uFB[i],p=uFP[i];vec3 bp=b.xyz-vFW;vec3 hc=bp+vec3(0.,p.z*b.w*${(FH*.55).toFixed(2)},0.);float d2=dot(hc,hc);
    reflectedLight.directDiffuse+=material.diffuseColor*vec3(1.,.40,.10)*uFG*p.y*max(0.,dot(wn,hc)/sqrt(d2)*.8+.2)/(d2+1.5*b.w*b.w);
    float along=max(0.,dot(hc,rr)),rad=b.w*(.45+p.z*.8)+ro*sqrt(d2)*.55,dd=length(hc-rr*along),sz=b.w*(.45+p.z*.8),gl=exp(-dd*dd/(rad*rad)*1.6)*step(.001,along);vec3 col=vec3(1.,.44,.12)*gl*min(1.5,p.y/(b.w*b.w))*2.6*(sz*sz)/(rad*rad);
    vec2 nn=bp.xz;float ln=length(nn);if(ln>.02&&ro<.62){vec3 pn=vec3(nn.x/ln,0.,nn.y/ln);float dn=dot(rr,pn);if(dn>.02){vec3 h=rr*(ln/dn);float u=dot(h-bp,vec3(pn.z,0.,-pn.x))/(b.w*${FW.toFixed(2)})+.5,v=(h.y-bp.y)/(b.w*${FH.toFixed(2)});if(u>.01&&u<.99&&v>.01&&v<.99){float f=floor(p.x);float a=textureLod(uFT,vec2((mod(f,12.)+u)/12.,(floor(f/12.)+v)/8.),0.).r;if(p.w>=0.)a*=smoothstep(p.w*1.5-.15,p.w*1.5+.1,v);a*=a;col=mix(col,mix(vec3(1.,.16,.015),vec3(1.,.42,.10),a)*a*6.,smoothstep(.62,.28,ro));}else col*=smoothstep(.2,.62,ro);}}
    """+s[j:]
r("uFT={value:null};","uFT={value:null},uFG={value:0};")
r("uFB,uFP,uFN,uFT,uPac0","uFB,uFP,uFN,uFT,uFG,uPac0")
r("uniform float uDustA,uTime,uBeat;","uniform float uDustA,uTime,uBeat,uFG;")
# firing
i=s.index("let beat=0,kickAt=0,shk=0,salvo=0;const dirF=new V3(),nz_=[];");j=s.index("let whistled=0;function smoke(dt)",i)
s=s[:i]+"""let beat=0,kickAt=0,shk=0;const dirF=new V3(),nz_=[];
// valves: a car with many burners opens each one in its own rhythm while the button is held; a car with one or two keeps them open
function fire(dt){const t=shared.uTime.value,on=(keys.fire||inp.fire)&&document.activeElement?.type!='range',nF=rig.fire.length,many=nF>3;
 for(let i=queueF.length;i--;)if((queueF[i][0]-=dt)<=0){const q=queueF.splice(i,1)[0];(nz_[q[1]]||(nz_[q[1]]={o:0,s:0})).o=.32+.3*q[2]}
 for(let j=0;j<nF;j++){const z=nz_[j]||(nz_[j]={o:0,s:0});if(on&&z.o<=0&&(z.s-=dt)<=0){z.o=many?.55+Math.random()*1.3:.25;z.s=many?.12+Math.random()*.6:0;if(many&&!z.w){z.w=1;z.o=0;z.s=Math.random()*.3}}if(!on){z.w=0;z.s=0;if(z.o>.35&&!z.q)z.o=.35}
  if(z.o>0){z.o-=dt;rig.fire[j].getWorldPosition(tmp);let tx,tz;if(many){dirF.set(tmp.x-S.pos.x,0,tmp.z-S.pos.z);dirF.setLength(Math.min(.16,dirF.length()*.1));tx=dirF.x;tz=dirF.z}else{tx=Math.cos(S.h)*.42*(C.jet?1:.9);tz=-Math.sin(S.h)*.42*(C.jet?1:.9)}
   if(fl.hold(C.id+j,{x:tmp.x,y:tmp.y,z:tmp.z,s:(many?.98:.52)*C.fk,tx,tz,vx:S.vx,vz:S.vz}))snd.whoomp(many?.5:.3)}}
 if(nF&&C.fk>1.3&&on&&cam.position.distanceTo(S.pos)<40&&Math.random()<dt*26){const e=rig.fire[Math.floor(Math.random()*nF)];e.getWorldPosition(tmp);fireP.emit({x:tmp.x+(Math.random()-.5)*.2,y:tmp.y+.03,z:tmp.z+(Math.random()-.5)*.2,vx:S.vx+state.wind*.5,vy:.7,vz:S.vz,s:.07,g:.2+Math.random()*.2,l:.22+Math.random()*.2,d:1,u:2,w:0})}
 fl.update(dt,cam.position,[state.wind*.9+state.dust*5,state.wind*.3+state.dust]);fl.pass.enabled=fl.mesh.visible;
 const l=fl.lum;if(l>.001){flame.position.copy(fl.at);const mx=lerp(300,190,L.night);flame.intensity=mx*(1-Math.exp(-l*40/mx));flame.distance=70}else flame.intensity=0;
 uFN.value=low?0:fl.lights(uFB.value,uFP.value,NF);uFG.value=lerp(1.7,1.6,L.night);return l*.35}
"""+s[j:]
# styles are gone
s=re.sub(r"document\.querySelectorAll\('\.fst'\)\.forEach\(b=>b\.hidden=!C\.fire\.length\);","",s)
s=re.sub(r"if\(e\.code=='KeyF'&&C\.fire\.length\)setFst\(state\.fst\+1\);","",s)
s=re.sub(r"const setFst=i=>\{.*\n","",s);s=s.replace("{setFst,thump","{thump").replace(",fst:1,",",")
r("vf.m.uniforms.uSt.value=qv('fireq')","fl.m.uniforms.uSt.value=qv('fireq');fl.scale=qv('fireq')>20?.6:qv('fireq')>14?.5:.36;fl.pass.setSize(innerWidth*dpr,innerHeight*dpr)")
r("if(!vf)return","if(!fl)return")
r("[['Low',10],['Medium',24],['High',34]]","[['Low',12],['Medium',18],['High',26]]")
r("Object.defineProperties(window.__app,{","Object.defineProperties(window.__app,{fl:{get:()=>fl},")
a="document.querySelectorAll('.fst').forEach(b=>b.onclick=()=>setFst(state.fst+1));setFst(state.fst);";r(a,"")
r("resize()}applyQ();try","resize()}applyQ();try")
open(p,'w').write(s)
import os
h=sys.argv[1]+'/index.html';t=open(h).read();t=re.sub(r'<button[^>]*fst[^>]*>.*?</button>','',t);t=re.sub(r', F [a-z ]*fire[a-z ]*','',t);open(h,'w').write(t)
g=sys.argv[1]+'/glow.js';t=open(g).read();a="c.layers.mask=all?3:2";assert a in t;t=t.replace(a,"c.layers.mask=(all?3:2)|(this.fire||0)");open(g,'w').write(t)
v=open(sys.argv[1]+'/vfire.js').read();i=v.index('// tiling noise volume');j=v.index('export class VFire');open(sys.argv[1]+'/noise3.js','w').write("import * as THREE from 'three';\n"+v[i:j])
for m in re.findall(r".{60}(?:\bvf\b|bursts|setFst|fst\b|STYLES|\bFM\b).{60}",s): print('LEFT',m)

for f in('vfire.js','fire.js','firemeta.js','tex/fire0.jpg','tex/fire1.jpg'):os.remove(sys.argv[1]+'/'+f)
