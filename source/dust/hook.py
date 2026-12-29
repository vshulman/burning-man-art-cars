# patches a copy of the site: hook.py <site folder>. Put kickup.js in that folder too. Every replacement must match exactly once
import sys,re
d=sys.argv[1];s=open(d+'/app.js').read()
def rp(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rp("import {Puffs,Drift,Sound} from './fx.js';","import {Puffs,Drift,Sound} from './fx.js';\nimport {KickUp,DUSTS,LAY,layU} from './kickup.js';")
rp("const rt=new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,samples:4});","const rt=new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,samples:4});rt.depthTexture=new THREE.DepthTexture(4,4,THREE.UnsignedIntType);")
rp("comp.addPass(new RenderPass(scene,cam));","comp.addPass(new RenderPass(scene,cam));const dustPass={enabled:true,needsSwap:false,setSize(){},dispose(){},render(r,w,rd){const u=grade.uniforms,on=kd&&kd.render(cam,rd.depthTexture,key,neck);u.uDustOn.value=on?1:0;if(on){u.tDust.value=kd.out.texture;u.tDepthD.value=rd.depthTexture;u.uDustPx.value.set(1/kd.out.width,1/kd.out.height);u.uNF.value.set(cam.near,cam.far)}}};comp.addPass(dustPass);")
rp("uSunC:{value:new THREE.Color()},uHdr:{value:0},tBloom","uSunC:{value:new THREE.Color()},uHdr:{value:0},...layU(),tBloom")
rp("${FIN}float hh(","${FIN}${LAY}float hh(")
rp("vec3 c=fin(texture2D(tDiffuse,vUv).rgb+texture2D(tBloom,vUv).rgb*uBl);vec2 q=vUv-.5;","vec3 c=layDust(fin(texture2D(tDiffuse,vUv).rgb),vUv)+fin(texture2D(tBloom,vUv).rgb*uBl);vec2 q=vUv-.5;")
rp("let mud,GL_,","let kd,mud,GL_,")
rp("dustP.m.uniforms.uGC.value=gr.u.uGC.value;","dustP.m.uniforms.uGC.value=gr.u.uGC.value;{const u=dustP.m.uniforms;kd=new KickUp(R,{low,noise:n3t,noise2:nzT,amb:u.uAmb,keyC:u.uKey,gl:u.uGL,gc:u.uGC,ug:u.uGl,ugC:u.uGlC});scene.add(kd.grain)}")
rp("function resize(){","function resize(){if(kd)kd.size(innerWidth*dpr,innerHeight*dpr);")
# wheels of the car being driven
a=s.index("if(v>.8&&Math.random()<mud.dry)for(const i of[0,1,2,3])");b=s.index("d:1.1})}}",a)+len("d:1.1})}}")
s=s[:a]+"}\n// dust from the wheels, and a burst wherever a bounce scrapes the body on the ground\nlet dug=0;function wheelDust(dt){if(state.mode!='drive'||mud.dry<.02||dt<=0){kd.lw=null;dug=0;return}const W=['FL','FR','RL','RR'].map(n=>rig.wheels[n].getWorldPosition(new V3())),v=Math.abs(S.v)+Math.abs(S.slip||0)*2.5,hit=S.rat;if(kd.lw&&v>.8)W.forEach((w,i)=>{const o=kd.lw[i];if(Math.hypot(w.x-o.x,w.z-o.z)<4)kd.wheel(o.x,o.z,w.x,w.z,S.vx,S.vz,clamp(.05+v*.040+hit*.35+(i>1?S.load*.10:0),0,1)*(i>1?1:.55)*mud.dry,C.k,dt)});kd.lw=W;const g=rig.dig||0;if(g>.004&&rig.digAt){tmp.copy(rig.digAt).applyMatrix4(car.matrixWorld);if(!dug)kd.hit(tmp.x,tmp.z,S.vx,S.vz,clamp(g*9+Math.abs(S.vy)*.5,.12,1)*mud.dry,C.k);else if(v>1)kd.wheel(tmp.x-S.vx*dt,tmp.z-S.vz*dt,tmp.x,tmp.z,S.vx,S.vz,clamp(.25+g*6,0,1)*mud.dry,C.k,dt)}dug=g>.004?1:0}"+s[b:]
# the car that chases or flees
rp("if(Math.random()<.5*mud.dry)dustP.emit({x:w.x,y:.1,z:w.z,vx:state.wind*1.2,vy:.5,vz:state.wind*.4,s:.35,g:1.6+pg.v*.2,l:2+Math.random()*2,o:clamp(.03+pg.v*.012,.03,.18),d:1.1})","kd.wheel(pg.tr[i].x,pg.tr[i].z,w.x,w.z,Math.cos(b.h)*pg.v,-Math.sin(b.h)*pg.v,clamp(.05+pg.v*.05,0,1)*mud.dry,.9,mv/Math.max(1,pg.v))")
# the bass
a=s.index("function thump(r,d){")+len("function thump(r,d){");b=s.index("const c=r.c,near=",a);s=s[:a]+s[b:]
a=s.index("if(d<90&&mud.wet<.5)for(let i=0;i<(low?12:30);i++){",);b=s.index("d:4.2})}",a)+len("d:4.2})}")
s=s[:a]+"if(d<90&&mud.wet<.5)for(const sd of c.sf?[c.sf]:[1,-1]){const l=c.w*.31,z=sd*(c.box[2]+.35);tmp.set(-l,0,z).applyMatrix4(r.root.matrixWorld);tmp2.set(l,0,z).applyMatrix4(r.root.matrixWorld);dirF.set(0,0,sd).transformDirection(r.root.matrixWorld);kd.thump(tmp,tmp2,dirF,1)}"+s[b:]
rp("dustP.update(dt);if(","dustP.update(dt);wheelDust(dt);kd.update(dt,(state.mode=='row'?foc:S.pos).x-Math.cos(S.h)*clamp(S.v,-8,14),(state.mode=='row'?foc:S.pos).z+Math.sin(S.h)*clamp(S.v,-8,14),state.wind*.75+state.dust*3,state.wind*.25+state.dust);kd.px(cam);if(")
rp("dustP.off=!qv('dst');","dustP.off=!qv('dst');kd.q=qv('dst');")
rp("dustP:{get:()=>dustP}","dustP:{get:()=>dustP},kd:{get:()=>kd}")
rp("['dst','Dust',[['Off',0],['On',1]]]","['dst','Dust',[['Off',0],['On',1]]],['dsty','Dust style',[['Cloud',1],['Skim',2],['Grit',3],['Both',4]]]")
rp("dst:1,","dst:1,dsty:3,")
rp("kd.q=qv('dst');","kd.q=qv('dst');if(kd.st!=qv('dsty'))kd.set(qv('dsty'));")
open(d+'/app.js','w').write(s)
