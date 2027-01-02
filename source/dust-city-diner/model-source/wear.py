# tex/diner_wear.webp, repeats: R scratches and wipe marks, G stains, rings and blotches, B grain (fine cells)
import numpy as np,cv2
from PIL import Image
N=1024;rs=np.random.RandomState(5)
def wrap(f):  # draw on 3x3, fold back
    m=np.zeros((N*3,N*3),np.float32);f(m);return sum(m[i*N:(i+1)*N,j*N:(j+1)*N] for i in range(3) for j in range(3))
def noise(c,o=5,p=.55):
    s=np.zeros((N,N),np.float32);a=1;t=0
    for k in range(o):
        g=rs.rand(c<<k,c<<k).astype(np.float32);g=np.pad(g,2,mode='wrap');S=N//(c<<k);b=cv2.resize(g,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)[2*S:2*S+N,2*S:2*S+N];s+=b*a;t+=a;a*=p
    return s/t
def norm(a,lo=2,hi=98):p,q=np.percentile(a,[lo,hi]);return np.clip((a-p)/(q-p),0,1)
L=lambda im,p,q,v,w:cv2.line(im,tuple(int(x*8) for x in p),tuple(int(x*8) for x in q),v,w,cv2.LINE_AA,3)
acc=np.zeros((N,N),np.float32)
for k in range(34):   # wiping cloth: bundles of parallel arcs
    c=rs.rand(2)*N+N;r=rs.uniform(60,330);a0=rs.uniform(0,360);da=rs.uniform(40,130);v=rs.uniform(.10,.34)
    def f(m):
        for i in range(rs.randint(9,26)):cv2.ellipse(m,(int(c[0]),int(c[1])),(int(r+i*rs.uniform(2,4.5)),int((r+i*3)*.72)),a0*.3,a0+rs.uniform(-9,9),a0+da+rs.uniform(-12,12),float(v*rs.uniform(.3,1)),1,cv2.LINE_AA)
    acc=np.maximum(acc,wrap(f))
acc=cv2.GaussianBlur(acc,(0,0),.9)*.9
def sc(m):
    for i in range(520):
        p=rs.rand(2)*N+N;a=rs.rand()*6.28;l=rs.exponential(38)+6;b=rs.uniform(-.25,.25);v=float(rs.uniform(.15,1)**1.6);q=p
        for s in range(6):n=q+np.array([np.cos(a),np.sin(a)])*l/6;L(m,q,n,v,1);q=n;a+=b/3
R=np.clip(acc*.75+wrap(sc)*.8,0,1)
g=norm(noise(4,6,.6));G=.62*g+.0
def rings(m):
    for i in range(17):
        c=(rs.rand(2)*N+N).astype(int);r=rs.randint(27,40);a=rs.uniform(0,360)
        for w,v in((3,.25),(1,.5)):cv2.ellipse(m,tuple(int(x) for x in c),(r,r),a,0,rs.uniform(150,350),v*float(rs.uniform(.5,1)),w,cv2.LINE_AA)
def spots(m):
    for i in range(330):
        c=(rs.rand(2)*N+N).astype(int);cv2.circle(m,tuple(int(x) for x in c),int(1+rs.exponential(2.2)),float(rs.uniform(.15,.6)),-1,cv2.LINE_AA)
G=np.clip(G+cv2.GaussianBlur(wrap(rings),(0,0),.8)*.7+cv2.GaussianBlur(wrap(spots),(0,0),.7)*.45,0,1)
# cells
P=rs.rand(5200,2)*N;P=np.concatenate([P+np.array([i,j])*N for i in(-1,0,1) for j in(-1,0,1)])
from scipy.spatial import cKDTree
yy,xx=np.mgrid[0:N,0:N];d,_=cKDTree(P).query(np.stack([xx.ravel(),yy.ravel()],1),k=2,workers=-1);e=(d[:,1]-d[:,0]).reshape(N,N)
B=np.clip(norm(e)**.5*.72+norm(noise(32,4,.7))*.28,0,1)
im=np.stack([R,G,B],2);im=(im*255).astype(np.uint8);Image.fromarray(im).save('out/diner_wear.webp',quality=82,method=6);Image.fromarray(im).save('/tmp/k/wear.png')
import os;print(os.path.getsize('out/diner_wear.webp'))
