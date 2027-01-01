# python3 install.py <site folder> : adds the next wave of cars listed in cars.txt. Try it on a copy first. Cars that are already there are left alone,
# so the same script adds the next ones later. site/nextcars.js is copied over each time.
# Cars without a known source or year are allowed (the rainbow truck): their source link stays hidden.
# Nothing is written unless every line it changes is found exactly once.
import sys,os,re,shutil,json
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1].rstrip('/')+'/'; F={}; bad=[]; C=[json.load(open(f'{H}/cars/{i}.json')) for i in open(H+'/cars.txt').read().split()]
rd=lambda f:F.setdefault(f,open(S+f,encoding='utf8').read())
def R(f,a,b):
    s=rd(f)
    if s.count(a)!=1: bad.append((f,s.count(a),a[:80])); return
    F[f]=s.replace(a,b)
import hashlib # two files are replaced whole: only over the ones they were made from
for f,m in(('models/crowd.json','fb1692a4f71fc9024ed65b14de7dc647'),('nextcars.js','a4c34fb9b1f12fe5b74daae2c1320e05')):
    if hashlib.md5(open(S+f,'rb').read()).hexdigest()!=m: sys.exit('NOTHING WRITTEN: '+f+' has changed since version 36. Run this before walking-pod/v3, or rebuild that file (HOOKUP.md)')
A='app.js'; have=re.findall(r"\{id:'([\w-]+)'",rd('cars.js')); C=[c for c in C if c['id'] not in have]
if not C: sys.exit('all of these cars are already there')
if 'nextcars.js' not in rd(A): # the one hook that serves every car in nextcars.js
    R(A,"import {uLC,LUCY_DEFS","import {N2,N2_DEFS,N2_GLOW,N2_DUST,N2_EMIT,n2Mat,n2Tick} from './nextcars.js';\nimport {uLC,LUCY_DEFS")
    R(A,"Object.assign(EMIT,","Object.assign(EMIT,N2_EMIT,"); R(A,"Object.assign(GLOW,","Object.assign(GLOW,N2_GLOW,"); R(A,"...LUCY_DUST,","...LUCY_DUST,...N2_DUST,")
    R(A,"  if(VAL.test(nm))valMat(m);","  if(N2.test(nm)){n2Mat(m,nm);if(m.userData.noCast)o.castShadow=false}\n  if(VAL.test(nm))valMat(m);")
    R(A,"${VAL.test(nm)?VAL_DEFS:''}","${VAL.test(nm)?VAL_DEFS:''}\n${N2_DEFS(nm)}")
    R(A,"function chase(dt){galaxy();","function chase(dt){galaxy();n2Tick(shared.uTime.value,CARS,rigs,rig,{neck,a:jarA,b:jarB,c:inside,d:cowl});")
if 'n2Shape' not in rd('root.js'): # cars with followers: only the first car's own shape makes its ground shade, the followers bring theirs
    R('root.js',"import {wetU} from './mud.js';","import {wetU} from './mud.js';\nimport {n2Shape} from './nextcars.js';"); R('root.js',"ms.map(m=>[m.geometry,new THREE.Matrix4()])","ms.map(m=>[n2Shape(r.c,m.geometry),new THREE.Matrix4()])")
if 'r.c.plain' not in rd(A): # a car with an action button but its own light colours (Maria del Camino): leaves out the cuttlefish rainbow
    R(A,"const g=cuttle(0,t);r.und=[g[0]*.55+.02","if(!r.c.plain){const g=cuttle(0,t);r.und=[g[0]*.55+.02"); R(A,"l.color.setRGB(q[0],q[1],q[2])})}for(const p of r.parts)","l.color.setRGB(q[0],q[1],q[2])})}}for(const p of r.parts)")
if 'c.dz' not in rd(A): # a start place a little out of the row: the last one faces a bank of toilets
    R(A,"z:ROWZ+(i%2?-1.6:0),","z:ROWZ+(i%2?-1.6:0)+(c.dz||0),")
if 'c.src?' not in rd(A): # a car whose maker isn't known has no source to link to
    R(A,"$('#src').textContent=c.src[0];$('#src').href=c.src[1];","$('#src').hidden=!c.src;$('#src').textContent=c.src?c.src[0]:'';if(c.src)$('#src').href=c.src[1];")
    R(A,"a=el('a','',c.src[0]);a.href=c.src[1];","a=el('a','',c.src?c.src[0]:'');if(c.src)a.href=c.src[1];else a.hidden=true;")
if "'rainbow-truck':[" not in rd('traffic.js'): R('traffic.js',"const HULL={","const HULL={'rainbow-truck':[-4.7,4.4,1.15,1.1],")
if 'rideAlong' not in rd(A): # people who ride on a car: bodies of people.js, seat poses added to lying.js
    R(A,"} from './nextcars.js'",",rideAlong} from './nextcars.js'"); R(A,"life.update(dt,e);","life.o.ride||(life.o.ride=(F,e,dt)=>rideAlong(F,e,CARS,rigs,shared.uTime.value,dt));life.update(dt,e);")
    R('night.js',".tick(F,e,dt,uN.value,wet);F.end()",".tick(F,e,dt,uN.value,wet);this.o.ride?.(F,e,dt);F.end()")
    R('lying.js',"h:[[-.12,.055,.20,[-1,-.6,.2]],[-.12,.055,.22,[-1,-.6,.2]]]}];","""h:[[-.12,.055,.20,[-1,-.6,.2]],[-.12,.055,.22,[-1,-.6,.2]]]},
 // on a seat: the hip is at seat height, the last number of a foot is how far below that the floor is
 {n:'on a bench, hands on the knees',y:.10,t:[6,0,-6,-2],f:[[.44,.07,.13,'flat',,.35],[.38,.07,.15,'flat',,.35]],h:[[.33,.15,.15,[-.8,-.1,1]],[.30,.15,.13,[-.8,-.1,1]]]},
 {n:'on a bench, one hand up',y:.10,t:[14,12,4,0],f:[[.48,.07,.10,'flat',,.35],[.36,.07,.17,'flat',,.35]],h:[[.34,.46,.16,[-.2,-1,.6]],[.26,.15,.14,[-.8,-.1,1]]]},
 {n:'on a high seat',y:.10,t:[4,-4,-4,4],f:[[.38,.07,.12,'flat',,.48],[.34,.07,.14,'flat',,.48]],h:[[.28,.15,.12,[-.8,-.1,1]],[.10,.05,.30,[-.8,.1,.8]]]},
 {n:'on the edge, legs hanging',y:.10,t:[6,2,-4,2],f:[[.50,.07,.10,'flat',,.46],[.44,.07,.12,'flat',,.44]],h:[[.02,.04,.28,[-.9,.1,.7]],[.04,.04,.27,[-.9,.1,.7]]]}];""")
    R('lying.js',"new V(f[0],f[1]*RE[s.fo].y/.07,f[2]*m)","new V(f[0],f[1]*RE[s.fo].y/.07-(f[5]||0),f[2]*m)")
R(A,"const PACK={","const PACK={"+''.join(f"'models/{c['id']}.json':{c['bytes']}," for c in C))
R('load.js',"export const PICS={","export const PICS={"+''.join(f"'{c['id']}':[{','.join(repr(x) for x in c['pics'])}]," for c in C))
R('music.js',"const SONGS={\n","const SONGS={\n"+''.join(open(f"{H}/cars/{c['id']}.song.txt",encoding='utf8').read() for c in C))
def tab(name,add):
    if len(re.findall(name+r"=\{",rd('music.js')))!=1: bad.append(('music.js',0,name)); return
    F['music.js']=re.sub(name+r"=\{",lambda k:k.group(0)+add,rd('music.js'))
tab(r"\bSIZE",''.join(f"{c['song']}:{c['size']}," for c in C)); tab(r"\bSUBS",''.join(f"{c['song']}:{c['subs']}," for c in C))
ids=have; n0=len(ids); im=Image.open(S+'garage.webp').convert('RGBA')
if im.size!=(400*n0,300): bad.append(('garage.webp',im.size,'does not match cars.js'))
m=re.search(r"const CELL=\[8,(\d+)\]",rd('root.js')) # one ground shadow slot per car and art kind: 8 more for every 8 cars
if not m: bad.append(('root.js',0,'CELL'))
else: F['root.js']=rd('root.js').replace(m[0],f"const CELL=[8,{max(int(m[1]),6+-(-(n0+len(C)-20)//8))}]")
c=rd('cars.js'); at=c.find("}];",c.rfind("{id:'"))
if at<0: bad.append(('cars.js',0,'end of list'))
F['cars.js']=c[:at]+"},\n"+'\n'.join(open(f"{H}/cars/{x['id']}.entry.txt",encoding='utf8').read().rstrip() for x in C).rstrip(',')+c[at+1:]
if bad: print('NOTHING WRITTEN. Could not place:'); [print(' ',*b) for b in bad]; sys.exit(1)
for f,s in F.items(): open(S+f,'w',encoding='utf8').write(s)
o=Image.new('RGBA',(im.width+400*len(C),300)); o.paste(im,(0,0))
for i,x in enumerate(C):
    p=f"{H}/cars/{x['id']}.garage.png"
    if os.path.exists(p): o.paste(Image.open(p).convert('RGBA').resize((400,300),Image.LANCZOS).convert('RGBA'),((n0+i)*400,0))
    else: print('no garage picture yet for',x['id'])
o.save(S+'garage.webp',quality=88,method=6); 
X=H+'/site/'; shutil.copy(X+'nextcars.js',S)
if os.path.exists(X+'models/crowd.json'): shutil.copy(X+'models/crowd.json',S+'models/')
for c in C:
    shutil.copy(X+f"models/{c['id']}.json",S+'models/')
    for p in c['pics']:
        if os.path.exists(X+f'tex/cars/{p}.webp'): shutil.copy(X+f'tex/cars/{p}.webp',S+'tex/cars/')
        elif not os.path.exists(S+f'tex/cars/{p}.webp'): print('MISSING PICTURE',p)
print('installed,',n0+len(C),'cars:',*ids,*[x['id'] for x in C])
