# Puts the light show on the new Mayan Warrior. Run: python3 patch.py <site folder>. Works before or after the beats patch, stops if a line has changed.
import sys,os,shutil,re
d=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));A=os.path.join(d,'app.js');K=os.path.join(d,'cars.js');a=open(A).read();c=open(K).read()
def rep(s,o,n):
    assert s.count(o)==1,(s.count(o),o[:90]);return s.replace(o,n)
a=rep(a,"import {CARS} from './cars.js';","import {CARS} from './cars.js';\nimport {Show,uSh,uNe,MLED,NEO,songAt} from './galaxyshow.js';")
a=rep(a,"GLOW.axo=GLOW.axn=GLOW.axw=AXO;","GLOW.axo=GLOW.axn=GLOW.axw=AXO;GLOW.mled=MLED;GLOW.neo=NEO;")
a=rep(a,"uPM,uG0,uG1,uDustA","uPM,uG0,uG1,uSh,uNe,uDustA")
a=rep(a,"uniform vec3 uG0,uG1;","uniform vec3 uG0,uG1;uniform vec4 uSh,uNe;")
a=rep(a," if(c.lasers)for(let i=0;i<44;i++){"," if(c.show){const o=g.scene.getObjectByProperty('isMesh',true);let dk=null;r.body.traverse(o=>{if(o.isMesh&&o.material.name=='dark')dk=o});const mid=new THREE.Mesh(beamGeo,midMat());mid.frustumCulled=false;mid.layers.set(1);mid.visible=false;r.show=new Show(mid,gr.u.uNz,shared.uWind,dk&&{m:dk.material,size:dk.geometry.attributes.color?.itemSize});scene.add(r.show.group);r.lasers.push(r.show.group);if(r.show.heads)r.body.add(r.show.heads)}\n else if(c.lasers)for(let i=0;i<44;i++){".replace("const o=g.scene.getObjectByProperty('isMesh',true);",""))
# the palette now comes from the show
i=a.index("const GPAL=");j=a.index("function chase(dt){")
a=a[:i]+"function galaxy(){for(const k in rigs){const r=rigs[k];if(!r.show)continue;const a=r.show.col.a,b=r.show.col.b;uG0.value.setRGB(...a);uG1.value.setRGB(...b);r.tint=a.map((x,q)=>x*.7+b[q]*.3);r.und=r.tint.map(x=>x*.22);r.uKC.value.setRGB(...r.tint);if(r==rig)for(const l of[jarA,jarB,neck,inside,cowl])l.color.setRGB(...r.tint)}}\n"+a[j:]
a=rep(a,"vis=Math.max(L.night,big*.42);for(let i=0;i<r.lasers.length;i++){","""vis=Math.max(L.night,big*.42);if(r.show){const M=snd.music,s=r.show,lt=!me||state.lights,m=s.mid,px=2*Math.tan(cam.fov*Math.PI/360)/innerHeight,hl=[1,1.9,3.6][hlv],bt=r.uBeat?r.uBeat.value:beat;
   s.tick({dt,steps:songAt(M,k,r.c.song,typeof tempo=='function'?tempo(r.c.song,(state.to??state.t)<11):120,t,snd.on&&M&&M.c.state=='running'),beat:calm?0:bt,big,calm,body:r.body,cam,gl:r==lsr?GL_:null,px:px*innerHeight/R.domElement.height,hl,root:r.root.visible,show:r.root.visible&&(lt||big>0),on:Math.max(L.night,.34*ss(sunAt(state.t).el,6,-3),big*.42)});
   m.visible=vis>.3&&r.root.visible&&(lt||big>0);if(m.visible){tmp.set(...r.c.mid).applyMatrix4(r.body.matrixWorld);dirF.set(0,1,0).transformDirection(r.body.matrixWorld);const D=Math.hypot(cam.position.x-tmp.x,cam.position.z-tmp.z),u=m.material.uniforms,q=r.body.matrixWorld.elements;aim(m,dirF,tmp,cam.position,2.4+D*.012,420);const e=m.matrix.compose(m.position,m.quaternion,m.scale).elements,w=m.scale.x;u.uP.value.set(D,(e[0]*q[0]+e[1]*q[1]+e[2]*q[2])/w,(e[0]*q[8]+e[1]*q[9]+e[2]*q[10])/w,px);u.uNight.value=hl*vis*(1.5+.35*bt);if(r==lsr)GL_.beam(tmp,dirF,120,u.uC.value,vis*GB*1.6,0)}}
  else for(let i=0;i<r.lasers.length;i++){""")
c=rep(c,"flameI:3,lasers:1,sf:-1,lz:","flameI:3,lasers:1,show:1,sf:-1,lz:")
# the model without its fixed lamps goes in together with this code
a,n=re.subn(r"('models/mayan-warrior-galaxyer\.json':)\d+",r"\g<1>2472506",a);assert n==1
m=os.path.join(H,'mayan-warrior-galaxyer.json')
if os.path.exists(m): shutil.copyfile(m,os.path.join(d,'models/mayan-warrior-galaxyer.json'))
shutil.copy(os.path.join(H,'galaxyshow.js'),os.path.join(d,'galaxyshow.js'));open(A,'w').write(a);open(K,'w').write(c);print('ok')
