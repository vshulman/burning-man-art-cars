import numpy as np
from PIL import Image
N=1024; rng=np.random.default_rng(7)
fx=np.fft.fftfreq(N)[:,None]*N; fy=np.fft.fftfreq(N)[None,:]*N
def noise(beta,lo=1,hi=512,ax=1,ay=1,seed=0):
    r=np.random.default_rng(seed); f=np.hypot(fx*ax,fy*ay); f[0,0]=1
    a=np.where((f>=lo)&(f<=hi),f**-beta,0)
    n=np.fft.ifft2(np.fft.fft2(r.normal(size=(N,N)))*a).real
    n-=n.mean(); return n/n.std()
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def mix(a,b,t): return a*(1-t[...,None])+np.array(b)*t[...,None]
def save(n,a,q=None):
    a=np.clip(a,0,1); im=Image.fromarray((a*255+.5).astype(np.uint8))
    im.save('tex/'+n, **({'quality':q} if q else {}))
def nrm(h,s):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s
    v=np.stack([-dx,dy,np.ones_like(h)],-1); v/=np.linalg.norm(v,axis=-1,keepdims=True); return v*.5+.5
def orm(r,m): return np.stack([np.ones_like(r),r,m],-1)
def lin(h): return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)])
def worley(n,seed,k=2):
    r=np.random.default_rng(seed); p=r.random((n,2))*N
    from numpy import full
    d=np.full((N,N,2),1e9); idx=np.zeros((N,N),int)
    Y,X=np.mgrid[:N,:N]
    for i,(y,x) in enumerate(p):
        dy=np.abs(Y-y);dy=np.minimum(dy,N-dy);dx=np.abs(X-x);dx=np.minimum(dx,N-dx);q=np.hypot(dx,dy)
        m1=q<d[...,0]; d[...,1]=np.where(m1,d[...,0],np.minimum(d[...,1],q)); idx=np.where(m1,i,idx); d[...,0]=np.where(m1,q,d[...,0])
    return d,idx
# copper patina: sprayed, streaked, sealed
b=noise(1.5,1,60,seed=1); m=noise(1.1,4,200,seed=2); s=noise(1.2,2,300,ax=.25,ay=2.2,seed=3); g=noise(.4,60,512,seed=4)
c=np.ones((N,N,3))*lin('a8562c')
c=mix(c,lin('d08a4a'),ss(-.1,1.7,b+.4*m)*.8)
c=mix(c,lin('5b2a1a'),ss(.2,1.8,-b+.6*s)*.85)
c=mix(c,lin('2c2322'),ss(1.0,2.3,m*.8+s*.7-b*.3)*.8)
v=ss(1.5,2.7,noise(1.3,3,180,seed=5)+.5*s); c=mix(c,lin('4f8f7c'),v*.65)
c*=(1+.035*g)[...,None]
save('copper_c.jpg',c,88)
rough=.36+.07*m+.05*s+.25*v+.02*g
save('copper_orm.jpg',orm(np.clip(rough,.2,.9),.95-.6*v),88)
h=noise(1.6,2,90,seed=6)*2.2+.35*g+.8*m
save('copper_n.jpg',nrm(h,.055),90)
# galvanised scrap with spangle, warmed by the same patina
d,i=worley(420,3); tone=np.random.default_rng(1).random(420)[i]
z=np.ones((N,N,3))*lin('8d8370'); z=mix(z,lin('c9b98f'),tone*.75); z=mix(z,lin('6d4a2c'),ss(-.2,1.8,b+.5*s)*.75); z=mix(z,lin('2f2a28'),ss(1.2,2.5,s+.4*m)*.7)
z*=(1+.03*g)[...,None]; save('scale_c.jpg',z,88)
save('scale_orm.jpg',orm(np.clip(.34+.16*tone+.06*s,.2,.9),np.full((N,N),.95)),88)
save('scale_n.jpg',nrm(noise(1.4,3,120,seed=8)*1.4+.3*g,.06),90)
# perforated sheet: same copper with staggered holes (16 x ~18 rows per tile)
Y,X=np.mgrid[:N,:N]/N; n=20; ry=24
row=np.floor(Y*ry); u=(X*n+.5*(row%2))%1-.5; w=(Y*ry)%1-.5
dist=np.hypot(u/n,w/ry)*n
al=ss(.27,.33,dist)
save('perf_c.png',np.dstack([c*.9,al]))
# leather / rubber detail
d2,_=worley(1500,9); e=d2[...,1]-d2[...,0]
save('leather_n.jpg',nrm(ss(0,9,e)*4+noise(1.3,3,60,seed=11),.12),88)
