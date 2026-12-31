# all.py <copy of the site> [ids]: puts the new cars and the reworked cars on the page, all eight or only the ids named. Then rebuild crowd.json (crowd.sh)
import sys,subprocess,os
H=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1]; NEW=open(H+'/cars.txt').read().split(); RE=['abraxas','sepia-lux','neverwas-haul']; I=sys.argv[2:] or NEW+RE
bad=[i for i in I if i not in NEW+RE]; assert not bad,bad
run=lambda f,*a:subprocess.run([sys.executable,f'{H}/{f}',S,*a],check=True)
n=[i for i in NEW if i in I]; r=[i for i in RE if i in I]
if n: run('install.py',*n)
c=open(S+'/cars.js',encoding='utf8').read(); f=open(S+'/flame.js').read()
if 'haze:' in c and 'uFat' not in f: run('fire2.py')
if "id:'titanics-end'" in c:
    if 'r.c.sfa' not in open(S+'/app.js',encoding='utf8').read(): run('lazers.py')
    if 'c.cr' not in open(S+'/app.js',encoding='utf8').read(): run('credit.py')
elif 'titFx' in open(S+'/nextcars.js',encoding='utf8').read(): run('strip.py')
if 'titanics-end' in I: import shutil; shutil.copy(H+'/../site/models/titanics-end.LICENSE.txt',S+'/models/')
if r: run('rework.py',*r)
