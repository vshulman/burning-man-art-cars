import numpy as np
from scipy.spatial import cKDTree
import runpy,sys
z=np.load('sf/a.npz');Q,C=z['Q'],z['C'];m=np.median(Q,0)
q=(Q[:,0]>m[0]-.6)&(Q[:,0]<m[0]+.7)&(Q[:,1]>m[1]-1.0)&(Q[:,1]<m[1]+1.0)&(Q[:,2]<2.2);S=Q[q];SC=C[q];rng=np.random.default_rng(0)
# coarse to fine: mirror about a vertical plane
sub=S[rng.choice(len(S),6000)];T=cKDTree(S[::5]);best=(9,)
def cost(th,d,k=.45):
    n=np.array([np.cos(th),np.sin(th),0]);r=sub-2*((sub@n)-d)[:,None]*n;e=T.query(r)[0];e.sort();return e[:int(len(e)*k)].mean()
for th in np.radians(np.arange(-40,41,4)):
    n=np.array([np.cos(th),np.sin(th),0]);c=(np.array([2.25,2.9,0]))@n
    for d in np.arange(c-.35,c+.36,.03):
        v=cost(th,d)
        if v<best[0]:best=(v,th,d)
print(best);v,th,d=best;s1,s2=np.radians(2),.015
for _ in range(9):
    for a in(-s1,0,s1):
        for b in(-s2,0,s2):
            w=cost(th+a,d+b)
            if w<v:v,t0,d0=w,th+a,d+b
    try:th,d=t0,d0
    except NameError:pass
    s1*=.6;s2*=.6
print(v,np.degrees(th),d)
n=np.array([np.cos(th),np.sin(th),0]);f=np.array([-n[1],n[0],0]);B=np.stack([n,f,[0,0,1]]);P=S@B.T;P[:,0]-=d;print(np.percentile(P,[1,50,99],0));np.savez('sf/b.npz',P=P,C=SC,B=B,d=d)
sys.path.insert(0,'.')
