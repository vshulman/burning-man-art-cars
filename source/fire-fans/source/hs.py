from c_ import go
from st import sheet
import sys
V='[.4,1.35,3.3,0,1.3,0,34]'
# quick changes: every 0.13 s around them
T=[float(x) for x in sys.argv[2].split(',')]
sheet('/root/work/out/%s.jpg'%sys.argv[1],[go(t+k*.14,V) for t in T for k in range(6)],'n=1',w=330,h=400,cols=6,pre="S_.at=[[0,0,-1.57],[40,0,0],[80,0,0]];S_.who=[5,4,2];0")
