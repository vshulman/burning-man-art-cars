# jump.py : how much neighbouring frames differ, per shot. A jump is a difference far above those around it
import numpy as np,cv2,sys,collections
def series(fr):
    o=[];p=None
    for g in fr:
        g=cv2.resize(g,(400,225),interpolation=cv2.INTER_AREA).astype(float);f=g[...,2]*.3+g[...,1]*.6;m=f>110
        d=0 if p is None else np.abs(f-p)[m|(p>110)].mean();o.append((d,m.mean()*100,f.mean(),(np.argmax(m.any(1)) if m.any() else 225)));p=f
    return np.array(o)
def rep(n,o):
    d=o[1:,0];med=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))]);r=d/np.maximum(med,.5);j=np.where(r>1.5)[0]+1
    print(f'{n}: diff median {np.median(d):.1f} max/median {r.max():.2f}, repeats {(d<.25*med).sum()}, jumps {len(j)} at {j[:14].tolist()}')
    return r
if __name__=='__main__':
    if sys.argv[1]=='film':
        L=[x.strip() for x in open(sys.argv[2]+'/l.txt')];S=collections.OrderedDict()
        for x in L:S.setdefault(x[0],[]).append(x)
        for s,l in S.items():rep(s,series([cv2.imread(sys.argv[2]+'/a/'+x) for x in l]))
    else:
        v=cv2.VideoCapture(sys.argv[1]);fps=v.get(5);print('fps',fps)
        for a in sys.argv[2:]:
            a,b=map(float,a.split('-'));v.set(1,int(a*fps));F=[v.read()[1] for _ in range(int((b-a)*fps))];rep(f'{a}-{b}',series([f for f in F if f is not None]))
