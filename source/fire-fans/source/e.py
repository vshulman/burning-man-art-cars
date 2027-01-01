from c_ import *
V='[.4,1.35,3.3,0,1.3,0,38]'
import sys
n=sys.argv[1]
if n=='1': sheet('/root/work/out/e1.jpg',[go(t,V) for t in(2.5,5.5,10.2,13.5)]+[go(5.5,h(0,.1,-.2,1.3,34)),go(17.5,h(1,.3,0,1.3,38)),go(22.5,V),go(27.5,V)],'n=1',pre=pre)
else: sheet('/root/work/out/e2.jpg',[go(t,V) for t in(2.5,5.7,10.2,13.5,17.5,19.8,27.5,36.5)],'n=0.15',pre=pre)
