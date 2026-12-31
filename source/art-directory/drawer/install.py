# install.py <site folder> [--label]: the menu as a drawer on every screen, on a site that has Find art (version 1798675569-3617 or later)
import sys,os,shutil
d=sys.argv[1];me=os.path.dirname(os.path.abspath(__file__));up=os.path.dirname(me);F={n:open(os.path.join(d,n),encoding='utf8').read() for n in('index.html','share.js')}
def r(f,a,b):
    n=F[f].count(a)
    if n!=1:sys.exit(f'{f}: stopped, nothing written: found {n} times: {a[:90]}')
    F[f]=F[f].replace(a,b)
h=F['index.html'];A='/* phones: icons only, everything else behind the small arrow */';i=h.find(A);j=h.find('</style>',i)
if i<0:sys.exit('stopped, nothing written: the phone menu is not in this site, or the drawer already is')
css=open(os.path.join(up,'phone.css'),encoding='utf8').read()+(open(os.path.join(me,'label.css'),encoding='utf8').read() if '--label' in sys.argv else '')
F['index.html']=h[:i]+css+h[j:]
r('index.html','class="d">Stop driving</button>','class="d" title="Stop driving">Exit</button>')
r('index.html','aria-expanded="false" aria-controls="tools">Menu','aria-expanded="false" aria-controls="pm">Menu')
r('share.js','r=at.getBoundingClientRect()',"r=(at.offsetWidth?at:$('#tools')).getBoundingClientRect()")
for n,t in F.items():open(os.path.join(d,n),'w',encoding='utf8').write(t)
shutil.copy(os.path.join(up,'phone.js'),d);print('The drawer is in')
