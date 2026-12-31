import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from scipy.interpolate import griddata
z=np.load('sf/cyl.npz');ph,zz,r=z['ph'],z['z'],z['r'];a0,a1,z0,z1=-120,30,.9,1.58;G=.25;kz=.0025
nx=int((a1-a0)/G);nz=int((z1-z0)/kz);ix=((ph-a0)/G).astype(int);iz=((zz-z0)/kz).astype(int);ok=(ix>=0)&(ix<nx)&(iz>=0)&(iz<nz)
# outermost surface, median of nearby
R=np.full((nz,nx),np.nan);o=np.argsort(r[ok]);R[iz[ok][o],ix[ok][o]]=r[ok][o]
m=np.isfinite(R);d,(a,b)=nd.distance_transform_edt(~m,return_indices=True);F=R[a,b];F[d>9]=np.nan;F2=np.where(np.isnan(F),np.nanmedian(F),F);F2=nd.median_filter(F2,7);np.savez('sf/R.npz',F=np.where(d>9,np.nan,F2),a0=a0,G=G,z0=z0,kz=kz)
S=nd.gaussian_filter(F2,1.2);t=np.radians(a0+(np.arange(nx)+.5)*G)[None];zc=(z0+(np.arange(nz)+.5)*kz)[:,None]*np.ones((1,nx));X=np.stack([S*np.sin(t),-S*np.cos(t),zc],-1);n=np.cross(np.gradient(X,axis=1),np.gradient(X,axis=0));n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
# in the local frame, so facets show the same way all round
rad=np.stack([np.sin(t),-np.cos(t),0*t],-1);tan=np.stack([np.cos(t),np.sin(t),0*t],-1);im=np.stack([(n*tan).sum(-1)*.5+.5,n[...,2]*.5+.5,np.abs((n*rad).sum(-1))],-1);im[d>9]=0
I=Image.fromarray((im[::-1]*255).clip(0,255).astype(np.uint8)).resize((1950,1688),0);D=ImageDraw.Draw(I);k=1950/(np.radians(150)*.30)
for g in range(a0,a1,10):D.line([((g-a0)*13,0),((g-a0)*13,1688)],fill=(60,60,60));D.text(((g-a0)*13+2,2),str(g),fill=(255,255,0))
for g in np.arange(.9,1.58,.05):yy=1687-(g-z0)*k;D.line([(0,yy),(1950,yy)],fill=(60,60,60));D.text((2,yy-11),f'{g:.2f}',fill=(255,255,255))
I.save('/tmp/o.png')
