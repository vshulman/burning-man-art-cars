import sys,os
S=sys.argv[1]
def ed(f,pairs):
    p=os.path.join(S,f);t=open(p).read()
    for a,b in pairs:
        assert t.count(a)==1,(f,t.count(a),a[:90]); t=t.replace(a,b)
    open(p,'w').write(t)
ed('world.js',[("import {haze,shared} from './sky.js';","import {haze,shared} from './sky.js';\nimport {wetGround} from './mud.js';"),
 ("ex.key='ground';","{const o=ex;ex=s=>{o(s);wetGround(s)}}ex.key='ground';"),(" const ex=s=>{Object.assign(s.uniforms,u,"," let ex=s=>{Object.assign(s.uniforms,u,"),(",uWet:{value:0}};","};")])
ed('app.js',[
 ("import {Tracks} from './tracks.js';","import {Tracks} from './tracks.js';\nimport {Mud,wetSky,wetU} from './mud.js';"),
 ("const sky=new Sky(R);","const sky=new Sky(R);wetSky(sky);"),
 ("let GL_,mir,gr,","let mud,GL_,mir,gr,"),
 ("GL_=new GroundLight(R,low?128:256);mir=","GL_=new GroundLight(R,low?128:256);dustP.m.uniforms.uGL.value=GL_.rt.texture;mud=new Mud(nzT,dustP,low);scene.add(mud.mesh);mir="),
 # light: damp ground bounces less, washed air carries no dust
 ("f.z=lerp(13,60,state.dust);","f.z=lerp(13,60,state.dust);if(mud){f.y*=1-.75*mud.wet;gcol.multiplyScalar(1-.45*mud.wet)}"),
 # driving
 ("f+=acc*dt;","f+=acc*mud.push*dt;"),
 ("Math.min(Math.abs(f),1.1*dt):0);","Math.min(Math.abs(f),1.1*dt):0);f-=f*mud.drag*Math.min(1,Math.abs(f)/C.top)*dt;"),
 ("s*=Math.exp(-grip*dt);","s*=Math.exp(-grip*mud.grip*dt);"),
 ("hit=S.rat;if(v>.8)for(","hit=S.rat;if(mud.wet>.3)W.forEach((w,i)=>mud.fling(w,S.vx,S.vz,i>1?v+S.load*2.5:v*.6,dt,C.k));if(v>.8&&Math.random()<mud.dry)for("),
 ("tracks.seg(4+i,pg.tr[i],w,.20,.8);if(Math.random()<.5)","tracks.seg(4+i,pg.tr[i],w,.20,.8);if(mud.wet>.3)mud.fling(w,Math.cos(b.h)*pg.v,-Math.sin(b.h)*pg.v,pg.v,.05);if(Math.random()<.5*mud.dry)"),
 ("shk=Math.max(shk,.05*near);if(d<90)","shk=Math.max(shk,.05*near);if(mud.wet>.3&&!calm)mud.kick(r.root.position.x,r.root.position.z,near);if(d<90&&mud.wet<.5)"),
 ("if(Math.random()<dt*v*4)dustP","if(Math.random()<dt*v*4*mud.dry)dustP"),
 # frame
 ("if(dirty){applyTime();","if(mud.update(dt,R.domElement.height))dirty=1;if(dirty){applyTime();"),
 ("m.uMirK.value=k;if(k>.01){mir.draw(scene,cam,false,[dustP.mesh,fireP.mesh,drift.mesh]);","m.uMirK.value=k*(1-mud.wet);const wm=mud.wet>.01&&state.sheen;wetU.uWetK.value=wm?1:0;if(wm||k>.01){mir.draw(scene,cam,!!wm,wm?[gr.mesh,dustP.mesh,drift.mesh]:[dustP.mesh,fireP.mesh,drift.mesh]);"),
 ("if(state.mode=='drive'){const m=Math.round(","mud.sound(snd,state.mode=='drive'?Math.abs(S.v)+Math.abs(S.slip||0):0,mud.pool(S.pos.x,S.pos.z));if(state.mode=='drive'){const m=Math.round("),
 # the air button gains a fourth setting
 ("['Dust storm',1,1]]","['Dust storm',1,1],['After rain',0,0,1]]"),("const[n,w,d]=AIR[air];","const[n,w,d,r]=AIR[air];mud.to=r||0;"),
 ("Object.defineProperties(window.__app,{","Object.defineProperties(window.__app,{mud:{get:()=>mud},"),
])

ed('glow.js',[("c.projectionMatrix.copy(cam.projectionMatrix);c.projectionMatrixInverse.copy(cam.projectionMatrixInverse);",
 "c.projectionMatrix.copy(cam.projectionMatrix);c.projectionMatrix.elements[9]*=-1;c.projectionMatrixInverse.copy(c.projectionMatrix).invert();")])
