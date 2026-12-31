# One word per camera view, for a site that already has any earlier side-view.py. Usage: python3 names.py <site folder>
import sys,os
f=os.path.join(sys.argv[1],'app.js');s=open(f,encoding='utf-8').read();new="'Driver','Default']"
if new in s:sys.exit('already done')
for a in ("'Driver’s seat','Behind, to the side']","'Driver','Chase']"):
 if s.count(a)==1:open(f,'w',encoding='utf-8').write(s.replace(a,new).replace('(4, Chase)','(4, Default)'));print('ok');break
else:sys.exit('nothing changed: old names not found')
