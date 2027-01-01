from c_ import go
from st import sheet
V='[.4,1.35,2.6,0,1.45,0,38]'
T=(2.5,5.5,10.2,17.5)
S=[]
for n in(18,12,9,7):
    S+=[f"S_.l.fans.steps={n};"+go(t,V) for t in T]
sheet('/root/work/out/cmp.jpg',S,'n=1',w=480,h=480,cols=4,pre="S_.at=[[0,0,-1.57],[40,0,0],[80,0,0]];S_.who=[5,4,2];0")
