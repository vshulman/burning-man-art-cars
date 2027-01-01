import json,sys,numpy as np,foxgeo as G
for c in sys.argv[1:]:
    a=np.array(json.load(open(f'out/cam_{c}.json')));P=a[:,3:6]/G.S;Q=np.c_[a[:,6:8],0*a[:,0]+.5]/G.S;s=G.cut(P)[0];d=G.solid(P)[0];cd=G.solid(Q)[0]
    wall=s<.12;thru=(d<0)&(cd>0)
    print('last car depth',cd[np.r_[69:len(cd):70]].max().round(1),cd.min().round(1))
    for v in np.unique(a[:,0]):
        m=a[:,0]==v;ix=np.where(m&(wall|thru))[0];print(c,'view',int(v),'samples',m.sum(),'camera in planks',(m&wall).sum(),'camera inside, car outside',(m&thru).sum(),'car ends inside',int((cd[m]<-.6).sum()),[(float(a[i,1]),int(a[i,2])) for i in ix[:12]])
