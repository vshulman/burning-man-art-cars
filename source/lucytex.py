# soft creased film: warped ridged noise, tiles
import numpy as np
from PIL import Image
n=512; rng=np.random.default_rng(5); f=np.fft.fftfreq(n)*n; K=np.hypot(f[:,None],f[None])
def band(lo,hi,ax=1.,ay=1.):
    k=np.hypot(f[:,None]*ay,f[None]*ax); a=np.real(np.fft.ifft2(np.fft.fft2(rng.normal(size=(n,n)))*np.exp(-((k-(lo+hi)/2)/((hi-lo)/2))**2)*(K>0))); return a/a.std()
y,x=np.mgrid[0:n,0:n]; wx,wy=band(1,5)*9,band(1,5)*9
def warp(a): return a[((y+wy).astype(int))%n,((x+wx).astype(int))%n]
h=.9*band(1,5,1,.6)+.55*-np.abs(warp(band(3,9,1,.5)))+.12*-np.abs(warp(band(8,20)))
h=np.real(np.fft.ifft2(np.fft.fft2(h)*np.exp(-(K/70)**2)))
gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2; s=2.2
N=np.stack([-gx*s,gy*s,np.ones_like(h)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); print(np.degrees(np.arccos(N[...,2])).mean()); Image.fromarray(((N*.5+.5)*255).astype('uint8')).save('tex/crinkle_n.jpg',quality=92)
