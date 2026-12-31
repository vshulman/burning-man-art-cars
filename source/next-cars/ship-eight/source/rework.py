# rework.py <site> <abraxas|sepia-lux|neverwas-haul ...>: new surfaces of cars that are already on the page
import sys,re,json,os,shutil
H=os.path.dirname(os.path.abspath(__file__)); X=H+'/../site/'; S=sys.argv[1].rstrip('/')+'/'; ids=sys.argv[2:]; F={}; G=[]
rd=lambda f:F.setdefault(f,open(S+f,encoding='utf8').read())
def R(f,x,y): assert rd(f).count(x)==1,(f,rd(f).count(x),x[:80]); F[f]=F[f].replace(x,y)
def RX(f,p,y): assert len(re.findall(p,rd(f)))==1,(f,p); F[f]=re.sub(p,lambda m:y,F[f])
DUST={'sepia-lux':'skin:.16,eyed:.06,holo:.62,sepzeb:.08,sepwht:.14,','neverwas-haul':'nevcream:.26,nevplank:.30,nevroof:.26,nevzinc:.26,nevband:.16,nevtrim:.26,nevcrest:.10,nevflag:.14,nevglob:.2,win:.12,'}
for i in ids:
    c=json.load(open(f'{H}/cars/rework-{i}.json')); have=json.loads('['+re.search(rf"'{i}':\[([^\]]*)\]",rd('load.js'))[1].replace("'",'"')+']')
    if set(have)==set(c['pics']): print('rework: already in',i); continue
    RX('app.js',rf"'models/{i}\.json':\d+",f"'models/{i}.json':{c['bytes']}"); RX('load.js',rf"'{i}':\[[^\]]*\]",f"'{i}':[{','.join(repr(p) for p in c['pics'])}]")
    if i in DUST: R('nextcars.js','export const N2_DUST={','export const N2_DUST={'+DUST[i])
    if i=='sepia-lux': R('app.js','diffuseColor.rgb*=mix(1.,.22,smoothstep(0.,.25,emissiveK));e=c*emissiveK*','float fs=mix(.45,1.,smoothstep(.10,.40,diffuseColor.g));diffuseColor.rgb*=mix(1.,.30,smoothstep(0.,.25,emissiveK));e=c*fs*emissiveK*')
    if i=='neverwas-haul':
        s=rd('cars.js'); k=s.index("{id:'neverwas-haul'"); e=s.index("{id:'",k+5); p=s[k:e]; assert p.count('win:2.6')==1; F['cars.js']=s[:k]+p.replace('win:2.6','win:1.35')+s[e:]
    if i=='abraxas': shutil.copy(X+'abraxas.js',S)
    shutil.copy(X+f'models/{i}.json',S+'models/')
    for p in c['pics']:
        if os.path.exists(X+f'tex/cars/{p}.webp'): shutil.copy(X+f'tex/cars/{p}.webp',S+'tex/cars/')
        assert os.path.exists(S+f'tex/cars/{p}.webp'),p
    G.append(i); print('rework: in',i)
for f,s in F.items(): open(S+f,'w',encoding='utf8').write(s)
if G: # their pictures in the garage strip, one 400x300 cell per car in the order of cars.js
    from PIL import Image
    order=re.findall(r"\{id:'([\w-]+)'",open(S+'cars.js',encoding='utf8').read()); im=Image.open(S+'garage.webp').convert('RGBA'); assert im.size==(400*len(order),300),im.size
    for i in G: im.paste(Image.open(f'{H}/cars/rework-{i}.garage.png').convert('RGBA'),(400*order.index(i),0))
    im.save(S+'garage.webp',quality=88,method=6)
