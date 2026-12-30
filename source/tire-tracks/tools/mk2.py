import json
exec(open('mk.py').read().split("drive=")[0])
def sc2(car,t,l,x,z,h): return sc(car,t,l).replace("S.pos.x=-70;S.pos.z=40;S.h=.6;",f"S.pos.x={x};S.pos.z={z};S.h={h};")
drive="for(let i=0;i<330;i++){keys.up=S.v<7&&i<250;keys.hb=i>250;keys.l=i>120&&i<200;keys.r=i>30&&i<=120;tick(1/30);if(i%6==5)await new Promise(r=>setTimeout(r,0))}keys.up=keys.l=keys.r=keys.hb=0;S.vx=S.vz=0;"
cam="{const c=Math.cos(S.h),s=-Math.sin(S.h);window.__fix=[S.pos.x-c*17+s*5,3.3,S.pos.z-s*17-c*5,S.pos.x-c*2,.6,S.pos.z-s*2,44]};"
PL="for(let i=0;i<40;i++){tick(1/30);if(i%6==5)await new Promise(r=>setTimeout(r,0))}{const P=[...world.places.map(p=>[p.x,p.z]),...Object.values(everyCar()).filter(r=>r!=rig).map(r=>[r.x,r.z]),[0,0]].filter(p=>isFinite(p[0]));let b=0,bx=0,bz=0;for(let x=-300;x<=300;x+=15)for(let z=-250;z<=250;z+=15){const m=Math.min(...P.map(p=>Math.hypot(p[0]-x,p[1]-z)),160-Math.abs(Math.hypot(x,z)-190)/2);if(m>b){b=m;bx=x;bz=z}}S.pos.x=bx;S.pos.z=bz;window.__spot=[bx,bz,b]}S.h=2;S.v=S.vx=S.vz=S.st=S.yaw=S.slip=0;last=null;"+clear
for name,L in (('A',(0,)),('B',(1,)),('C',(2,)),('D',(3,))):
  js=[]
  for l in L:
    for w,(c,t) in dict(low=('golden-mean',18.0),day=('el-pulpo-mecanico',10)).items():
      js.append(dict(n=f'{w}_a{l}',js=sc2(c,t,l,0,0,2.0)+PL+drive+cam+'return window.__spot.concat(S.pos.x,S.pos.z,S.h)',frames=20))
      js.append(dict(n=f'{w}_b{l}',js="",frames=20*30))
      if w=='low': js.append(dict(n=f'{w}_c{l}',js="setAir(2)",frames=30*10));js.append(dict(n=f'{w}_d{l}',js="setAir(1)",frames=30*6))
  json.dump(js,open(name+'.json','w'))
