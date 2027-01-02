# sepsk2_n / sepsk2_c: white ripstop nylon over air. u root to tip, v around; two dark stitched seams (v 0, .5) and two faint ones, cloth gathered along them in short fine puckers
# sepzeb2_c: black stretch cloth with short white feather strokes in zigzag rows
import numpy as np
from PIL import Image
W,H=1024,512; rs=np.random.RandomState(8); u=np.arange(W)/W; v=(np.arange(H)+.5)/H
def line(seed,lo,hi,p=1.):
    r=np.random.RandomState(seed); s=np.zeros(W)
    for k in range(lo,hi): s+=r.normal()*np.cos(2*np.pi*(k*u+r.rand()))/k**p
    return s/s.std()
h=np.zeros((H,W)); dark=np.zeros((H,W)); thin=np.zeros((H,W))
for i,(c,st) in enumerate(((0,1.),(.25,.45),(.5,1.),(.75,.45))):
    d=(v[:,None]-c-.0016*line(40+i,1,7)[None]+.5)%1-.5; a=np.abs(d); h-=6.5*st*np.exp(-(a/.0045)**2); h-=5.*st*np.exp(-a/.020)
    for s in(0,1): # creases run out from the seam, each to its own length
        L=.018+.030*np.abs(line(60+i*2+s,3,90,.35)); L=np.clip(L,.008,.12); w=line(80+i*2+s,60,210,.1)*.55+line(90+i*2+s,22,70,.1)*.75; m=(d>0) if s else (d<=0); h+=m*st*2.1*w[None]*np.exp(-(a/L[None])**1.3)*np.clip(a/.003,0,1)
    dark=np.maximum(dark,(.80 if st==1 else .30)*np.exp(-(a/.0028)**4)*(.80+.20*np.sign(np.sin(2*np.pi*150*u))[None]))
    thin=np.maximum(thin,st*np.exp(-a/.012))
def blur(seed,a,b):
    r=np.random.RandomState(seed); fx=np.fft.fftfreq(W)*W; fy=np.fft.fftfreq(H)*H; K=np.hypot(fx[None]/a,fy[:,None]/b); q=np.real(np.fft.ifft2(np.fft.fft2(r.normal(size=(H,W)))*np.exp(-K**2)*(K>0))); return q/q.std()
h+=blur(3,5,3)*3.0+blur(4,26,10)*.35; yy,xx=np.mgrid[0:H,0:W]; h+=.05*((xx%8==0)|(yy%8==0))
gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2; N=np.stack([-gx*.42,gy*.42,np.ones_like(h)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); print('tilt',np.degrees(np.arccos(N[...,2])).mean()); Image.fromarray(((N*.5+.5)*255).astype('uint8')).save('tex/sepsk2_n.jpg',quality=93)
t=np.clip(blur(5,7,4)*.5+blur(6,40,24)*.3,-1,1.5); col=np.array((.885,.885,.89))[None,None]*(1-.10*thin[...,None])*(1+.012*blur(7,90,60)[...,None]); k=np.clip(t*.10,0,.16)[...,None]; col=col*(1-k)+np.array((.74,.69,.62))*k; col=col*(1-dark[...,None])+np.array((.13,.13,.15))*dark[...,None]
Image.fromarray((np.clip(col,0,1)*255).astype('uint8')).save('tex/sepsk2_c.jpg',quality=93)
from PIL import ImageDraw
n=1024; im=Image.new('L',(n,n),0); d=ImageDraw.Draw(im); rows,cols=26,16
for r in range(rows+1):
    for c in range(cols):
        for q in range(4):
            s=1 if c%2 else -1; x=(c+(q+.5)/4)*n/cols+rs.uniform(-3,3); y=(r+.5*((q+.5)/4-.5)*s*1.3)*n/rows+rs.uniform(-4,4); L=n/cols*.19*rs.uniform(.7,1.15); dy=L*s*.85; w=rs.randint(4,8)
            for ox in(-n,0,n):
                for oy in(-n,0,n): d.line([(x-L+ox,y-dy+oy),(x+L+ox,y+dy+oy)],fill=int(rs.uniform(120,205)),width=w)
im=im.resize((512,512),Image.LANCZOS); a=np.asarray(im)/255.; c=np.array((.022,.022,.025))+a[...,None]*np.array((.62,.62,.60)); Image.fromarray((np.clip(c,0,1)**.8*255).astype('uint8')).save('tex/sepzeb2_c.jpg',quality=90)
