# install.py <site folder>: the Man's new night neon. Works on a before-size folder and on a finished one. Every place is checked before anything is written.
import sys,os,re,shutil
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));F={n:open(f'{S}/{n}',encoding='utf8').read() for n in('man.js','world.js','app.js')}
def sub(n,a,b):
    assert F[n].count(a)==1,(n,F[n].count(a),a[:80]);F[n]=F[n].replace(a,b)
sub('man.js',"neon:C('#2f7bff'),hit:7.6,lights:[[0,9,0,60,C(.45,.7,1.6),120],","neon:C('#ffffff'),tubes:true,hit:7.6,lights:[[0,9,0,60,C(1.15,.86,.62),120],")
sub('man.js',"export function manWood(m){",open(H+'/tubes.js.txt',encoding='utf8').read()+"export function manWood(m){")
sub('world.js',"import {man,manWood} from './man.js';","import {man,manWood,manTubes,manBoards,manHalo} from './man.js';")
sub('world.js',"if(man.glow)own.manwood=manWood(own.wood);","if(man.glow)own.manwood=manWood(own.wood);if(man.tubes){own.manwood=manBoards(own.wood);own.mantube=manTubes(own.neon)}")
sub('world.js',"m=name=='man'&&man.glow&&o.material.name=='wood'?own.manwood:","m=name=='man'&&(man.glow||man.tubes)&&o.material.name=='wood'?own.manwood:name=='man'&&man.tubes&&o.material.name=='neon'?own.mantube:")
sub('world.js',"c:man.neon}]);","c:man.neon}]);if(man.tubes)G.add(manHalo());")
n=int(open(H+'/size.txt').read());a=re.findall(r"'models/man-classic\.json':\d+",F['app.js']);assert len(a)==1;sub('app.js',a[0],"'models/man-classic.json':%d"%n)
for k,v in F.items():open(f'{S}/{k}','w',encoding='utf8').write(v)
shutil.copy(H+'/models/man-classic.json',S+'/models/man-classic.json');print('installed')
