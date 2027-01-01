# Puts the banks of portable toilets into a site folder: python3 install.py <site>. After patch-size.py (the places are for the larger playa). Stops with nothing written if a line has changed
import sys,shutil,os
D=sys.argv[1];H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','site')
F={k:open(f'{D}/{k}',encoding='utf8').read() for k in('app.js','world.js')}
if 'portos.js' in F['app.js']:sys.exit('already in')
def r(f,a,b):
    if F[f].count(a)!=1:sys.exit(f'{f}: {F[f].count(a)} times: {a[:70]}')
    F[f]=F[f].replace(a,b)
r('app.js',"import {ground,mountains,build,","import {Portos,bikes as portoBikes} from './portos.js';let portos;\nimport {ground,mountains,build,")
r('app.js',"world=build(w,low,mg,{taken,bikes:campBikes});camps=new Camps(world,low);","world=build(w,low,mg,{taken,bikes:campBikes,more:portoBikes});camps=new Camps(world,low);portos=window.__app.portos=new Portos(world);")
r('app.js',"behind=0})();queue(far);camps.load(","try{await portos.load(R,scene,views,low,root_)}catch(e){console.error(e)}behind=0})();queue(far);camps.load(")
r('app.js',"camps.update(cam.position);","camps.update(cam.position);portos.update(cam.position,L.night);")
r('app.js',"s.big=s.filter(q=>q[2]>2.4&&q[2]<40)}","s.big=s.filter(q=>q[2]>2.4&&q[2]<40).concat(portos.spots)}")
r('world.js',"const nb=G.children.length;inst('bike'","if(camps.more)bikes.push(...camps.more);const nb=G.children.length;inst('bike'")
for k,v in F.items():open(f'{D}/{k}','w',encoding='utf8').write(v)
shutil.copy(H+'/portos.js',D)
for k in('a','b','a_s','b_s'):shutil.copy(f'{H}/tex/portos_{k}.webp',D+'/tex')
print('portos in')
