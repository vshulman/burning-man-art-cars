import json,sys
def pose(x,y,z,tx,ty,tz,f=42): # camera in the world, by replacing the page's own camera
    return f"window.__fix=[{x},{y},{z},{tx},{ty},{tz},{f}];"
base="if(!window.__hk){window.__hk=1;const r=cam.updateProjectionMatrix.bind(cam);cam.updateProjectionMatrix=()=>{const f=window.__fix;if(f){cam.position.set(f[0],f[1],f[2]);cam.fov=f[6];cam.lookAt(f[3],f[4],f[5]);cam.clearViewOffset&&(cam.view=null)}r()}}window.__app.traffic.tick=()=>{};window.__app.life&&(life.off=1);fl.pass.enabled=false;"
def scene(car,x,z,h,t): return base+f"select(CARS.findIndex(c=>c.id=='{car}'));await new Promise(r=>setTimeout(r,60));setMode('drive');setAir(0);S.pos.x={x};S.pos.z={z};S.h={h};S.v=S.vx=S.vz=0;state.t={t};state.to=null;state.wind=state.windTo=0;dirty=1;"

SUN="{const q=sunAt(state.t),d=dir(q.el,q.az),l=Math.hypot(d.x,d.z),x=d.x/l,z=d.z/l;window.__fix=[-x*46+z*9,8.5,-z*46-x*9,-z*5,3.4,x*5,42];S.pos.x=-x*34+z*4;S.pos.z=-z*34-x*4;S.h=Math.atan2(-z,x)}"
LINE="{const q={'robot-heart':[2,168,2.6],'la-contessa':[24,160,.4],'baaahs':[43,166,2.9],'el-pulpo-magnifico':[62,158,2.2]};let n=0;CARS.forEach((c,i)=>{const r=rigs[i],p=q[c.id]||[-300-40*n++,260,0];for(const o of[r,gh[i]])if(o&&r!=rig){o.x=p[0];o.z=p[1];o.h=p[2];if(o.root.position){o.root.position.x=p[0];o.root.position.z=p[1];o.root.rotation.y=p[2]}}})}"
P={
 'man':('el-pulpo-mecanico',22,30,2.2,19.35,(1,1,1,1,1,1,42),SUN),
 'cars':('golden-mean',22,226,1.57,18.4,(26,3.4,236,30,2.2,160,38),LINE),
 'day':('golden-mean',-60,30,2.4,9.2,(-66,2.6,58,-83,2.6,42,46),''),
 'rig':('robot-heart',-84,-70,2.4,8.2,(-88,2.3,-86,-104,3.4,-104,50),''),
 'whale':('golden-mean',30,60,2.4,17.6,(62,2.6,64,84,3.5,45,46),''),
 'art':('golden-mean',150,0,2.4,18.0,(166,2.2,48,178,4,74,48),''),
 'night':('golden-mean',-60,62,2.4,22,(20,3,238,30,2.2,160,38),LINE),
}
if __name__=='__main__':
  js=[]
  for n,(c,x,z,h,t,cm,ex) in P.items():
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    for l in range(4): js.append(dict(n=f'{n}{l}',js=scene(c,x,z,h,t)+pose(*cm)+ex+f"root_.set({l});",frames=60))
  json.dump(js,open('shots.json','w'))
