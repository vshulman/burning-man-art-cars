# lucyfilm_n: stretched vinyl film. Crisp folds that hang in swags, short creases between them, a fine crumple. One tile is about 1.1 m
import numpy as np
from PIL import Image
n=1024; rs=np.random.RandomState(21); h=np.zeros((n,n),np.float32); yy,xx=np.mgrid[0:n,0:n].astype(np.float32)
def stroke(p0,p1,p2,w,a,sharp):
    global h
    T=np.linspace(0,1,40); P=((1-T)**2)[:,None]*p0+(2*T*(1-T))[:,None]*p1+(T**2)[:,None]*p2; lo=np.floor(P.min(0)-w*4).astype(int); hi=np.ceil(P.max(0)+w*4).astype(int); X,Y=np.meshgrid(np.arange(lo[0],hi[0]),np.arange(lo[1],hi[1])); best=np.full(X.shape,1e9,np.float32); sg=np.zeros(X.shape,np.float32); tt=np.zeros(X.shape,np.float32)
    for i in range(39):
        a_,b_=P[i],P[i+1]; d=b_-a_; L=d@d+1e-6; t=np.clip(((X-a_[0])*d[0]+(Y-a_[1])*d[1])/L,0,1); qx=X-a_[0]-d[0]*t; qy=Y-a_[1]-d[1]*t; r=np.hypot(qx,qy); m=r<best; best=np.where(m,r,best); sg=np.where(m,np.sign(d[0]*qy-d[1]*qx),sg); tt=np.where(m,(i+t)/39,tt)
    s=best*sg/w; prof=np.where(s>0,np.exp(-s*sharp),np.exp(s*.9)); env=np.sin(np.pi*np.clip(tt,0,1))**.7; np.add.at(h,(Y%n,X%n),prof*env*a*w)
for i in range(8): # swags
    x,y=rs.rand(2)*n; L=rs.uniform(260,620); s=rs.uniform(.10,.42)*L; k=rs.choice([-1,1])*rs.uniform(.05,.45)*L; stroke(np.array([x,y]),np.array([x+L*.5,y+s+k*.5]),np.array([x+L,y+k]),rs.uniform(26,56),rs.uniform(.35,.7),rs.uniform(1.6,3.2))
for i in range(7): # long pulls, near vertical
    x,y=rs.rand(2)*n; L=rs.uniform(300,700); k=rs.uniform(-.25,.25)*L; stroke(np.array([x,y]),np.array([x+k*.2+rs.uniform(-30,30),y+L*.5]),np.array([x+k,y+L]),rs.uniform(16,40),rs.uniform(.2,.45),rs.uniform(1.6,3.5))
for i in range(60):
    x,y=rs.rand(2)*n; L=rs.uniform(60,260); a=rs.uniform(0,np.pi); d=np.array([np.cos(a),np.sin(a)])*L; stroke(np.array([x,y]),np.array([x,y])+d*.5+rs.uniform(-.12,.12,2)*L,np.array([x,y])+d,rs.uniform(4,10),rs.uniform(.25,.6)*rs.choice([-1,1]),rs.uniform(1.4,3))
f=np.fft.fftfreq(n)*n; K=np.hypot(f[:,None],f[None]); q=np.real(np.fft.ifft2(np.fft.fft2(rs.normal(size=(n,n)))*np.exp(-((K-14)/12)**2)*(K>0))); h+=-np.abs(q/q.std())*.4; q=np.real(np.fft.ifft2(np.fft.fft2(rs.normal(size=(n,n)))*np.exp(-((K-3)/2)**2)*(K>0))); h+=q/q.std()*6
h=np.real(np.fft.ifft2(np.fft.fft2(h)*np.exp(-(K/260)**2))); gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2; N=np.stack([-gx,gy,np.ones_like(h)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); print('mean tilt',np.degrees(np.arccos(N[...,2])).mean()); Image.fromarray(((N*.5+.5)*255).astype('uint8')).save('tex/lucyfilm_n.jpg',quality=92)
