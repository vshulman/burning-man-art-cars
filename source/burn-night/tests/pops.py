# pops.py dir : looks at every frame for something that appears or vanishes from one frame to the next (people at the lower half)
import cv2,numpy as np,sys,collections
D=sys.argv[1];S=collections.OrderedDict()
for x in open(D+'/l.txt'):S.setdefault(x[0],[]).append(x.strip())
for s,l in S.items():
    F=np.array([cv2.resize(cv2.imread(f'{D}/a/{x}',0),(320,180),interpolation=cv2.INTER_AREA)[90:] for x in l]).astype(np.float32);n=len(F);hit=[]
    F=np.log1p(F)*40
    B=F.reshape(n,9,10,32,10)
    for i in range(3,n-3):
        st=np.abs(F[i]-F[i-1]);ar=(np.abs(F[i-1]-F[i-3])+np.abs(F[i+2]-F[i]))*.5
        e=np.clip(st-2.2*ar-10,0,None).reshape(9,10,32,10).mean((1,3))
        if e.max()>4:y,x=np.unravel_index(e.argmax(),e.shape);hit.append((i,round(float(e.max()),1),int(x*50),int(450+y*50)))
    print(s,n,'pops',len(hit),hit[:10])
