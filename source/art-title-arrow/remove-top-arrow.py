# remove-top-arrow.py <site folder>: takes out the arrow at the top and its caption; the white arrow by the current piece's title stays. After install.py, install-nearest.py and install-better.py, before playa-size/patch-size.py. Writes nothing if a spot has changed
import sys,os,re
d=sys.argv[1];F={n:open(os.path.join(d,n),encoding='utf8').read() for n in('index.html','app.js')}
def r(f,a,b):
    n=F[f].count(a)
    if n!=1:sys.exit(f'{f}: stopped, nothing written: found {n} times: {a[:90]}')
    F[f]=F[f].replace(a,b)
def one(f,pat):
    m=re.findall(pat,F[f],re.S)
    if len(m)!=1:sys.exit(f'{f}: stopped, nothing written: found {len(m)} times: {pat[:90]}')
    return m[0]
r('index.html',one('index.html',r'<div id="near".*?</div>'),'')
r('index.html',one('index.html',r'<style>#near\{.*?</style>'),'<style>.touring #art svg{display:none}</style>')
r('app.js',",nrEl=$('#near'),nrAr=nrEl.querySelector('svg');let nr=null;",';')
s=F['app.js'];i=s.find('// no title on screen: the arrow at the top leads on');j=s.find('function artAim(dt){',i)
if i<0 or j<0:sys.exit('app.js: stopped, nothing written: nearest() is not there')
F['app.js']=s[:i]+s[j:]
r('app.js','function artAim(dt){const q=blb||nr,','function artAim(dt){const q=blb,')
r('app.js','artAr.style.transform=nrAr.style.transform=','artAr.style.transform=')
r('app.js','if(blb||nr)artAim(dt);','if(blb)artAim(dt);')
r('app.js',"artEl.classList.add('on')}nearest()}","artEl.classList.add('on')}}")
r('app.js',"import {makeDirectory,feet} from './directory.js';","import {makeDirectory} from './directory.js';")
for w in('nrEl','nrAr','nrB','nearest()','glide(','went.','feet('):
    if w in F['app.js']:sys.exit('app.js: stopped, nothing written: still has '+w)
if '#near' in F['index.html'] or 'id="near"' in F['index.html']:sys.exit('index.html: stopped, nothing written: still has #near')
for n,t in F.items():open(os.path.join(d,n),'w',encoding='utf8').write(t)
print('The top arrow is out')
