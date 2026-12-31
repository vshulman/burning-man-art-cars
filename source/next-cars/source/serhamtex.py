# planished steel: every hammer blow leaves a shallow round facet with a crisp edge to its neighbours
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
rng=np.random.default_rng(3); N=512; H=np.full((N,N),1e9); y,x=np.mgrid[0:N,0:N]; n=640
g=int(n**.5); S=[((i+rng.uniform(-.1,1.1))*N/g,(j+rng.uniform(-.1,1.1))*N/g) for i in range(g) for j in range(g)]
for cx,cy in S:
    dx=(x-cx+N/2)%N-N/2; dy=(y-cy+N/2)%N-N/2; t=rng.uniform(0,3.14); u=dx*np.cos(t)+dy*np.sin(t); v=dy*np.cos(t)-dx*np.sin(t); H=np.minimum(H,(u*u*rng.uniform(.8,1.15)+v*v*rng.uniform(.8,1.15))/(2*95)+rng.uniform(0,.5))
def low(k,a): q=rng.normal(size=(N,N)); q=gaussian_filter(q,k,mode='wrap'); return q/q.std()*a
H=gaussian_filter(H,1.0,mode='wrap')+low(26,1.1)
gx=(np.roll(H,-1,1)-np.roll(H,1,1))/2; gy=(np.roll(H,-1,0)-np.roll(H,1,0))/2; n=np.stack([-gx,gy,np.ones_like(H)],2); n/=np.linalg.norm(n,axis=2,keepdims=True); print(np.abs(gx).mean(),gx.max())
Image.fromarray(np.uint8((n*.5+.5)*255+.5)).save('tex/serham_n.jpg',quality=94,subsampling=0)
