# abx_n: stretched cloth: long soft pull wrinkles plus a fine weave (tiles)
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
r=np.random.default_rng(4); n=512; w=lambda sx,sy:(lambda a:(a-a.mean())/a.std())(G(r.standard_normal((n,n)),(sy,sx),mode='wrap'))
h=w(60,7)*.9+w(14,40)*.7+w(25,3)*.35+w(5,5)*.12
y,x=np.mgrid[0:n,0:n]; h=h+.05*np.sin(x*2*np.pi/4)*np.sin(y*2*np.pi/4)
gx=(np.roll(h,-1,1)-np.roll(h,1,1))*1.5; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*1.5
v=np.dstack([-gx,gy,np.ones_like(h)]); v/=np.linalg.norm(v,axis=2,keepdims=True); Image.fromarray(((v*.5+.5)*255).astype('uint8')).save('tex/abx_n.jpg',quality=90)
