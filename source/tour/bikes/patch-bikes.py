# python3 patch-bikes.py <site folder>: cars push parked bikes aside instead of driving through them, other cars and the tour steer around them,
# and the tour shows each piece from close by for a while. Needs bikes.js and close-camera.py beside it. Runs once; writes nothing if a piece of text it needs has changed
import sys,os,shutil
H=os.path.dirname(os.path.abspath(__file__));D=sys.argv[1]+'/';F={n:open(D+n,encoding='utf-8').read() for n in('app.js','world.js','night.js','traffic.js','tour.js')}
if 'makeBikes' in F['app.js']:sys.exit('already in')
def r(n,x,y):
    if F[n].count(x)!=1:sys.exit('stopped, nothing written: '+n+' '+str(F[n].count(x))+' '+x[:80])
    F[n]=F[n].replace(x,y)
r('app.js',"import {makeTour} from './tour.js';","import {makeTour} from './tour.js';\nimport {makeBikes} from './bikes.js';")
r('app.js'," if(window.__app.quick){camera(dt,t);return}"," if(dt>0&&state.mode=='drive'&&world){const A=everyCar(),L=[];for(const k in A){const r=A[k],me=r==rig;if(r.c.box)L.push([k,{x:me?S.pos.x:r.x,z:me?S.pos.z:r.z,h:me?S.h:r.h,box:r.c.box}]);if(r.loose&&r.root.visible)r.loose.forEach((o,i)=>{const e=o.matrixWorld.elements;if(o.visible)L.push([k+'_'+i,{x:e[12],z:e[14],h:Math.atan2(-e[2],e[0]),box:[0,1,.8]}])})}(world.bk||=makeBikes(world,root_)).tick(dt,L,cam,life)}\n if(window.__app.quick){camera(dt,t);return}")
r('world.js',"r=p.rad+1.5+rnd()*5;bikes.push","r=p.rad+1.4+rnd()*1.7;bikes.push")
r('night.js',"p.ex&&!this.free(p.x,p.z,e.cars,.5)","p.ex&&!this.free(p.x,p.z,e.cars,-1.5)")
r('traffic.js',"dodge(x,z,q+X.hit,9);","dodge(x,z,q+X.hit,9);if(w.near)for(const b of w.near(r.x,r.z))dodge(b.x,b.z,.6+X.hit,5);")
t='tour.js'
r(t,"W=E.world().solid.filter(s=>hypot(s[0]-mx,s[1]-mz)<l*.75+r*2+20)","W=E.world().solid.concat((E.world().allBikes?.()||[]).map(b=>[b.x,b.z,.55])).filter(s=>hypot(s[0]-mx,s[1]-mz)<l*.75+r*2+20)")
r(t,"for(const o of E.world().solid){if(o[2]>.7)continue;","for(const o of E.world().solid.concat((E.world().near?.(S.pos.x,S.pos.z)||[]).map(b=>[b.x,b.z,.55]))){if(o[2]>.7)continue;")
exec(open(H+'/close-camera.py',encoding='utf-8').read())
for n in F:open(D+n,'w',encoding='utf-8').write(F[n])
shutil.copyfile(H+'/bikes.js',D+'bikes.js');print('done')
