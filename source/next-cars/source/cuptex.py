# pictures for the cupcakes: galvanized sheet, stitched vinyl, plush. All drawn here.
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
rg=np.random.default_rng(3); n=512
def N(sy,sx=None): m=gaussian_filter(rg.standard_normal((n,n)),(sy,sx or sy),mode='wrap'); return m/m.std()
def save(q,nm,ql=86): Image.fromarray((np.clip(q,0,1)*255+.5).astype('uint8')).save('tex/'+nm,quality=ql)
def nor(h,k): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; z=1/np.sqrt(dx*dx+dy*dy+1); return np.dstack([-dx*z,dy*z,z])*.5+.5
# galvanized: crystal flakes, long vertical stains, scratches
p=rg.random((420,2))*n; y,x=np.mgrid[0:n,0:n]; best=np.full((n,n),1e9); idx=np.zeros((n,n),int)
for i,(a,b) in enumerate(p):
    dx=np.abs(x-a); dx=np.minimum(dx,n-dx); dy=np.abs(y-b); dy=np.minimum(dy,n-dy); d=dx*dx+dy*dy; m=d<best; best[m]=d[m]; idx[m]=i
v=rg.random(420)[idx]; g=.82+.07*(v-.5)+.035*N(60,3)+.02*N(12,2)-.05*(N(20,4)>1.9); save(np.dstack([g*1.0,g*1.005,g*.985]),'cuptin_c.jpg')
# vinyl: soft puckers and fine grain
h=N(14)*1.2+N(40,9)*1.6+N(5)*.25; g=1+.05*N(30)+.02*N(3); save(np.dstack([g*.86]*3),'cupvin_c.jpg',80); save(nor(h,.55),'cupvin_n.jpg',84)
# plush: short curly pile
h=N(2.2)*1.0+N(5)*.8+N(12)*.5; g=.90+.022*N(3)+.02*N(10)+.03*np.clip(h,-2,2)/2; save(np.dstack([g]*3),'cuppile_c.jpg',84); save(nor(h,.9),'cuppile_n.jpg',84)
