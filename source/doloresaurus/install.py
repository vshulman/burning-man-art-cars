# python3 install.py <site folder> : adds Doloresaurus. Checks everything first and writes nothing if a line is not as expected. Run once.
import sys,os,shutil
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
a=open(S+'/app.js').read();m=open(S+'/map.js').read();hook=open(H+'/hook.js').read()
if 'doloresaurus.js' in a:sys.exit('already installed')
def r(s,x,y,n):
    if s.count(x)!=1:sys.exit(f'{n}: expected once, found {s.count(x)}: {x}')
    return s.replace(x,y)
for w in('dinoShow','dinoE','abs_','dn_','dnW'):
    if w in a:sys.exit('name already used in app.js: '+w)
if 'dusty' not in a.split('\n')[0]:a=r(a,"import {Root} from './root.js';","import {Root,dusty} from './root.js';",'app.js')
a=r(a,"droneShow(dt);carGlow();","droneShow(dt);dinoShow(dt);carGlow();",'app.js')
i=m.find('const COL=');m2=r(m,"art:'#7fd6ff'","art:'#7fd6ff',dino:'#35f5d8'",'map.js')
a=a.rstrip('\n')+'\n'+hook
shutil.copy(H+'/doloresaurus.js',S+'/doloresaurus.js');open(S+'/app.js','w').write(a);open(S+'/map.js','w').write(m2);print('installed: doloresaurus.js, app.js, map.js')
