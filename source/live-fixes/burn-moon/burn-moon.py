"""burn-moon.py <site>, after burn-switch.py: a step of Auto (applyQ) put the moon back to the visitor's setting in the middle of the burn night tour, which keeps a half moon. The tour puts the moon back itself when it ends. One line in app.js."""
import sys
p=sys.argv[1].rstrip('/')+'/app.js';s=open(p,encoding='utf8').read()
a="function moonQ(){const f=qv('moon');";assert s.count(a)==1 and '__burn' in s
open(p,'w',encoding='utf8').write(s.replace(a,"function moonQ(){if(window.__burn?.on)return;const f=qv('moon');"));print('half moon stays')
