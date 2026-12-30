import numpy as np; from PIL import Image
r=np.random.default_rng(4); n=512
def noise(c): # tileable
    f=np.fft.fft2(r.standard_normal((n,n))); k=np.hypot(*np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(n)*n)); a=np.fft.ifft2(f*np.exp(-(k/c)**2)).real; return (a-a.mean())/a.std()
g=.80+.045*noise(6)+.05*noise(28)+.055*noise(110); sp=noise(90); g-=.16*(sp>1.9); g+=.10*(sp<-2.1)
c=np.clip(np.stack([g*1.02,g,g*.97],-1),0,1); Image.fromarray((c*255).astype('u1')).save('tex/stone_c.jpg',quality=90)
h=noise(20)*.8+noise(80)*.5; dx=np.roll(h,-1,1)-np.roll(h,1,1); dy=np.roll(h,-1,0)-np.roll(h,1,0); N=np.stack([-dx*.55,dy*.55,np.ones_like(h)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); Image.fromarray(((N*.5+.5)*255).astype('u1')).save('tex/stone_n.jpg',quality=90)
