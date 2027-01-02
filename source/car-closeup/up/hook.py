# hook.py <site folder> [car ids] : joins the reworked cars (all, or only the ones named) to the page. Run once on a copy
import sys,re,json,os,shutil
W=sys.argv[1].rstrip('/')+'/'; here=os.path.dirname(os.path.abspath(__file__))+'/'
def put(f,t):
    p=W+f; os.path.exists(p) and os.remove(p); open(p,'w').write(t)
def one(t,a,b,n=1): assert t.count(a)==n,(a[:70],t.count(a)); return t.replace(a,b)
shutil.copyfile(here+'site/upclose.js',W+'upclose.js.tmp'); os.replace(W+'upclose.js.tmp',W+'upclose.js')
a=open(W+'app.js').read()
if 'upclose.js' not in a:
    a=one(a,"import {WPD,","import {UPC,UPB_DEFS,uWh,upLucy,UPC_DEFS,UPC_GLOW,UPC_DUST,UPC_EMIT,upcMat} from './upclose.js';\nimport {WPD,")
    a=one(a,"Object.assign(EMIT,N2_EMIT,","Object.assign(EMIT,UPC_EMIT,N2_EMIT,"); a=one(a,"Object.assign(GLOW,N2_GLOW,","Object.assign(GLOW,UPC_GLOW,N2_GLOW,"); a=one(a,"...WPD_DUST,","...WPD_DUST,...UPC_DUST,"); a=one(a,"Object.assign(s.uniforms,{uAmt:{value:amt},","Object.assign(s.uniforms,{uWh,uAmt:{value:amt},")
    a=one(a,"  if(WPD.test(nm))wpdMat(m,nm);","  if(WPD.test(nm))wpdMat(m,nm);\n  if(UPC.test(nm))upcMat(m,nm);"); a=one(a,"${N2_DEFS(nm)}","${N2_DEFS(nm)}\n${UPC.test(nm)?UPC_DEFS:''}${/^(baapanel|gx[sg]|pac|gho|dpduct|lucyskin|eyed)$/.test(nm)?UPB_DEFS:''}")
cars=json.load(open(here+'cars.json')); only=sys.argv[2:]; cars={k:v for k,v in cars.items() if not only or k in only}
if 'lucy-escargo' in cars: a=a.replace('f=lucySkin(f)','f=upLucy(f)'); assert 'f=upLucy(f)' in a
l=open(W+'load.js').read(); c=open(W+'cars.js').read()
for id,v in cars.items():
    a,n=re.subn(r"('models/%s\.json':)\d+"%id,lambda m:m[1]+str(v['bytes']),a); assert n>=1,id
    if 'pics' in v: l,n=re.subn(r"(['\"]?%s['\"]?:)\[[^\]]*\]"%re.escape(id),lambda m:m[1]+json.dumps(v['pics']).replace('"',"'").replace(' ',''),l,1); assert n==1,id
    for x,y in v.get('cars',[]):
        if y not in c: c=one(c,x,y)
    for f in v.get('pics',[]):
        if os.path.exists(here+'site/tex/cars/'+f+'.webp'): q=W+'tex/cars/'+f+'.webp'; os.path.exists(q) and os.remove(q); shutil.copyfile(here+'site/tex/cars/'+f+'.webp',q)
    q=W+'models/'+id+'.json'; os.path.exists(q) and os.remove(q); shutil.copyfile(here+'site/models/'+id+'.json',q)
# far versions of all cars (made for the 32 cars of versions 43 to 47: rebuild with up/far.mjs when a package changes another car)
q=W+'models/crowd.json'; os.path.exists(q) and os.remove(q); shutil.copyfile(here+'site/models/crowd.json',q)
# garage picture: only the cells of these cars are replaced (one strip, 400x300 each, order of cars.js)
from PIL import Image
ids=re.findall(r"\bid:'([^']+)'",c); g=Image.open(W+'garage.webp').convert('RGBA'); assert g.width==400*len(ids),(g.width,len(ids))
for f in sorted(x for x in os.listdir(here+'site/garage') if x[:-5] in cars): g.paste(Image.open(here+'site/garage/'+f).convert('RGBA'),(400*ids.index(f[:-5]),0))
os.remove(W+'garage.webp'); g.save(W+'garage.webp',quality=88,method=6)
# Robot Heart's front horns reach further forward now (collisions)
t=open(W+'traffic.js').read(); h="'robot-heart':[-8.1,6.2,1.7,1.8]"
if h in t: put('traffic.js',t.replace(h,"'robot-heart':[-8.1,6.9,1.7,1.8]"))
put('app.js',a); put('load.js',l); put('cars.js',c); print('ok',list(cars))
