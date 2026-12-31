# Sepia Lux's pictures, drawn from noise: sewn white ripstop (one tube: along x, around y, seams at the top and the middle) and striped cloth
import numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter as G
r=np.random.default_rng(3); W,H=1024,512; y,x=np.mgrid[0:H,0:W]
def noi(sx,sy,n=(H,W)): a=G(r.standard_normal(n),(sy,sx),mode='wrap'); return (a-a.mean())/a.std()
c2=lambda v:np.where(v<=.0031308,v*12.92,1.055*np.clip(v,1e-6,1)**(1/2.4)-.055)
h=np.zeros((H,W)); lin=np.zeros((H,W)); shade=np.zeros((H,W))
for y0,k in((0,1),(H/2,1),(H*.25,.45),(H*.75,.45)):
    d=(y-y0+H/2)%H-H/2; a=np.abs(d); line=d-1.2*np.sin(x/90+y0)
    p=np.roll(noi(3.2,1),0,0)[7][None]; p2=noi(9,1)[3][None]; gate=np.clip(  .70+.3*noi(70,1)[5][None],.1,1.3); L=16+14*np.clip(noi(12,1)[9][None],-1,2)
    h+=k*gate*(1.15*p*np.exp(-a/L)+.9*p2*np.exp(-a/(L*2.2)))*(1-np.exp(-a/2)); h-=k*2.2*np.exp(-(line/3.)**2); h+=k*1.0*np.exp(-((a-7)/3.)**2)
    lin=np.maximum(lin,(.9 if k==1 else .32)*np.exp(-(line/1.45)**2)); shade+=k*.16*np.exp(-a/16)*(1+.25*p)
h+=.55*noi(26,40)+.10*noi(5,8)
gx=(np.roll(h,-1,1)-np.roll(h,1,1))*.85; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*.6; v=np.dstack([-gx,gy,np.ones_like(h)]); v/=np.linalg.norm(v,axis=2,keepdims=True); Image.fromarray(((v*.5+.5)*255).round().astype('uint8')).save('tex/sepsk_n.jpg',quality=92)
base=np.array((.60,.59,.575)); dust=np.clip(.10+.10*noi(60,40)+.07*noi(10,14)+.05*noi(1.5,1.5),0,.5)+.10*np.clip(noi(5,45)-1,0,2); c=base*(1-dust[...,None])+np.array((.40,.33,.25))*dust[...,None]; c=c*(1-np.clip(shade,0,.35))[...,None]*(1-.78*lin)[...,None]
Image.fromarray((c2(np.clip(c,0,1))*255).astype('uint8')).save('tex/sepsk_c.jpg',quality=92)
# striped cloth: wavy black stripes that fork, on silver, folded in chevrons
n=512; y,x=np.mgrid[0:n,0:n]; w1=noi(26,26,(n,n)); w2=noi(9,14,(n,n)); tri=np.abs(((x/n*8)%1)*2-1); ph=y/n*22+tri*1.1+.32*w1+.12*w2; s=np.sin(2*np.pi*ph)+.35*noi(4,2.5,(n,n)); m=1/(1+np.exp(-(s-.22)*6))
c=np.array((.012,.011,.012))*(1-m[...,None])+np.array((.17,.165,.14))*m[...,None]; Image.fromarray((c2(np.clip(c,0,1))*255).astype('uint8')).save('tex/sepzeb_c.jpg',quality=90)
