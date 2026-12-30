import json
s=json.load(open('j3.json'))['setup'].replace("await ST(120);","for(let i=0;i<60;i++)tick(1/30);")
B=s+"S.pos.set(-60,0,-90);S.h+=.25;dpr=5;resize();for(let i=0;i<20;i++)tick(1/30);window.__n=60;"
abl=[[f'st{i}{r}',f'drift.set({i})','drift.set(0)'] for r in'ab' for i in(0,1,2,3)]+[['nodrift','drift.off=1','drift.off=0']]
low=[["low"+a[0],a[1],a[2]] for a in abl[:4]]
json.dump([dict(name='sunset',setup=B,warm=30,abl=abl),
 dict(name='ground',setup="window.__app.freecam=[-26,1.7,4,4,50];",warm=20,abl=low)],open('b1.json','w'))
c=json.load(open('j3.json'))['setup']+"S.pos.set(60,0,-60);await ST(20);S.pos.set(-30,0,-78);S.h+=.32;await ST(20);"
json.dump(dict(w=1280,h=720,setup=c,cmp=210),open('j5.json','w'))
