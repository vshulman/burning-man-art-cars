import numpy as np
from PIL import Image, ImageDraw, ImageFilter
rng=np.random.default_rng(4); N=1024
def noise(n,c):
    s=np.zeros((n,n))
    a=1
    while c<n//3:
        g=rng.random((c+1,c+1)); s+=a*np.asarray(Image.fromarray((g*255).astype('uint8')).resize((n,n),3),float)/255; a*=.55; c*=2
    s-=s.min(); return s/s.max()
out=np.zeros((N*2,N*2,4),np.uint8); yy,xx=np.mgrid[0:N,0:N]/N
for q in range(4):
    warp=noise(N,10); w2=noise(N,16); a=np.ones((N,N)); X=xx+(warp-.5)*.10; Y=yy+(w2-.5)*.10
    n=0; pts=[]
    while n<(30 if q!=3 else 22):
        c=rng.random(2)*[.86,.72]+[.07,.12]; r=rng.uniform(.018,.075)
        if any(np.hypot(*(c-p))<r+s+.018 for p,s in pts): 
            if rng.random()<.98: continue
        pts.append((c,r)); n+=1; e=rng.uniform(.6,1.5); t=rng.random()*3; dx,dy=X-c[0],Y-c[1]; u=dx*np.cos(t)+dy*np.sin(t); v=-dx*np.sin(t)+dy*np.cos(t); a[(u/r)**2+(v/(r*e))**2<1]=0
    k=[1,2,1,2][q]; edge=.99-.20*np.abs(np.sin(np.pi*xx*k))**.8*(1 if k==1 else 1.35); edge=edge+(noise(N,24)-.55)*.10
    a[yy>edge]=0; a[(xx<.006+.03*np.sin(np.pi*yy)*1)|(xx>.994-.03*np.sin(np.pi*yy))]=0
    st=noise(N,5); f=noise(N,90); col=np.stack([.80-.20*st+.10*(f-.5),.75-.22*st+.10*(f-.5),.64-.24*st+.09*(f-.5)],-1)
    for i in range(1,7): col[np.abs(xx-i/7)<.0022]*=.72; col[(np.abs(xx-i/7)<.007)]*=.94
    col[yy<.025]*=.75
    A=np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)),float); fr=np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(9)),float)/255; col*=(.72+.28*np.clip((fr-.5)*2.2,0,1))[...,None]
    j,i=divmod(q,2); out[j*N:j*N+N,i*N:i*N+N,:3]=np.clip(col,0,1)*255; out[j*N:j*N+N,i*N:i*N+N,3]=A
Image.fromarray(out).resize((1024,1024),1).save('tex/sail_c.png')
