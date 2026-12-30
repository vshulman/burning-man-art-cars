from artlib import *
from polys import SH
b=A();EX=[];G=(.62,.43,.19)
PL=[('trunc',0,-1.6,0),('dodeca',-5.0,2.6,0),('icosa',5.2,2.0,0)]
UV={'hex':0,'sq':1,'pent':2,'tri':3}
for name,X,Y,a in PL:
    fs,h=SH(name);o=V((X,Y,h+.03))
    for c,n,u,v,r,k in fs:
        N={'hex':6,'sq':4,'pent':5,'tri':3}[k];c,u,v,n=V(c),V(u),V(v),V(n);p=[c+(u*math.cos(pi/2+2*pi*i/N)+v*math.sin(pi/2+2*pi*i/N))*r for i in range(N)]
        b.tint=G;b.add('cut',[o+c]+[o+q for q in p],[(0,i+1,(i+1)%N+1) for i in range(N)],[(.5,.5)]+[(.5+.5*math.cos(pi/2+2*pi*i/N),.5+.5*math.sin(pi/2+2*pi*i/N)) for i in range(N)],False);EX+=[(UV[k]/3,0,0)]*(N+1)
        if FAR:continue
        for i in range(N):  # each plate is folded along its edge and bolted to the next
            p0,p1=p[i],p[(i+1)%N];m=((p0+p1)/2-c).normalized();q0,q1=p0-(p0-c).normalized()*.05/math.cos(pi/N),p1-(p1-c).normalized()*.05/math.cos(pi/N)
            b.tint=tuple(x*.92 for x in G);w=[p0,p1,q1,q0];b.add('tth',[o+x+n*.004 for x in w],[(0,1,2,3)],None,False);b.add('tth',[o+x-n*.03 for x in w],[(3,2,1,0)],None,False);b.add('tth',[o+x for x in(q0+n*.004,q1+n*.004,q1-n*.03,q0-n*.03)],[(0,1,2,3)],None,False)
            for t in(.14,.38,.62,.86):b.rivet('chr',o+p0.lerp(p1,t)-m*.026+n*.004,n,.011)
    b.tint=(1,.80,.50);b.lathe('sgl',o-V((0,0,.05)),(0,0,1),[(-.09,0),(-.06,.07),(0,.09),(.06,.07),(.09,0)],10)
np.save(f'out/hybycozo{FAR}_ex.npy',np.array(EX));done(b,'hybycozo')
