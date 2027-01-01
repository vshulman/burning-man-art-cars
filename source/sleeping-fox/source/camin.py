import json,glob,numpy as np,foxgeo as G
for f in sorted(glob.glob('out/cin_*.json')):
    a=np.array(json.load(open(f)));P=a[:,3:6]/G.S;Q=np.c_[a[:,6:8],0*a[:,0]+.5]/G.S;s=G.cut(P)[0];d=G.solid(P)[0]
    dist=np.hypot(*(a[:,3:5]-a[:,6:8]).T)
    for v in np.unique(a[:,0]):
        m=a[:,0]==v;print(f[8:-5],int(v),m.sum(),'in planks',(m&(s<.12)).sum(),'outside',(m&(d>0)).sum(),'nearest',dist[m].min().round(1),'car in wall',(G.cut(Q)[0][m]<0).sum(),[tuple(a[i,[1,3,4,5,6,7]].round(1)) for i in np.where(m&((s<.12)|(d>0)))[0][::40][:5]])
