#!/usr/bin/env python3
# python3 realism.py <site folder>  : adds contact shade, light on people/cars/art and fine shade. Checks every spot first, changes nothing if one is missing.
import sys,os,json,shutil
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__))
E=json.load(open(os.path.join(H,'edits.json')))
T={f:open(os.path.join(S,f),encoding='utf8').read() for f in E}
if 'kin.js' in T['app.js']:sys.exit('already in')
for f,L in E.items():
 for a,b in L:
  if T[f].count(a)!=1:sys.exit('%s: found %d times: %r'%(f,T[f].count(a),a[:90]))
  T[f]=T[f].replace(a,b)
for f in T:open(os.path.join(S,f),'w',encoding='utf8').write(T[f])
for f in('kin.js','touch.js'):shutil.copy(os.path.join(H,f),os.path.join(S,f))
print('done')
