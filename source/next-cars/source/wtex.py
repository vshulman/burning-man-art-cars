# Walter's paint: stained wood grain running down, red through orange and olive to purple, with furry yellow-green bands. Positions of the bands traced on the photos (wbands.json).
import json,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,gaussian_filter1d,map_coordinates
W,H=3072,640; S1,Z0,Z1=10.24,.56,2.76   # one side: 300 px a metre; two sides stacked
rg=np.random.default_rng(4); B=json.load(open('wbands.json'))
def noise(h,w,sy,sx): n=gaussian_filter(rg.standard_normal((h,w)),(sy,sx),mode='wrap');return n/n.std()
lin=lambda c:np.where(np.array(c)/255<=.04045,np.array(c)/255/12.92,((np.array(c)/255+.055)/1.055)**2.4)
def ramp(s,ks): x=[k[0] for k in ks];c=np.array([lin(k[1]) for k in ks]);return np.stack([np.interp(s,x,c[:,i]) for i in range(3)],-1)
s=(np.arange(W)+.5)/W*S1; z=Z1-(np.arange(H)+.5)/H*(Z1-Z0); X,Z=np.meshgrid(s,z)
RL=[(0,(122,50,34)),(1.2,(126,52,36)),(2.6,(122,56,38)),(3.6,(128,78,38)),(4.8,(124,88,36)),(5.6,(116,94,36)),(6.6,(104,102,36)),(7.8,(98,96,42)),(8.4,(92,80,72)),(8.9,(88,72,96)),(10.2,(82,66,94))]
RR=[(0,(128,48,32)),(1.2,(138,50,31)),(3.0,(146,62,35)),(3.7,(156,88,40)),(4.6,(154,114,46)),(5.4,(150,132,48)),(6.6,(118,128,50)),(7.6,(104,112,58)),(8.3,(94,78,84)),(8.9,(84,66,96)),(10.2,(78,62,92))]
out=[]
for sd,RM in(('L',RL),('R',RR)):
    wob=noise(H,W,40,60)*.22+noise(H,W,14,8)*.10
    c=ramp((X+wob).clip(0,10.2),RM)
    g=noise(H,W,38,1.0)*.10+noise(H,W,16,.7)*.07+noise(H,W,70,5)*.09+noise(H,W,36,26)*.08+noise(H,W,1.2,.7)*.025
    red=noise(H,W,60,7)*.05
    c=c*np.exp(g)[...,None]*np.stack([1+red,1-red*.4,1-red*.6],-1)
    # upper front is browner and darker, runs of stain
    k=np.clip((Z-2.0)/.7,0,1)*np.clip((3.2-X)/2,0,1); c=c*(1-.22*k)[...,None]
    dist=np.full((H,W),9.);wd=np.ones((H,W))*.2;al=np.zeros((H,W))
    for b in B[sd]:
        b=np.array(b); t=np.linspace(0,len(b)-1,len(b)*10); 
        from scipy.interpolate import PchipInterpolator as PI
        P=np.stack([PI(np.arange(len(b)),gaussian_filter1d(b[:,i],.35,mode='nearest'))(t) for i in range(3)],1); P[:,2]=np.clip(P[:,2]*(1.2 if sd=='L' else 1.48),.2,.50); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))]
        for i in range(len(P)-1):
            a,d=P[i,:2],P[i+1,:2]-P[i,:2]; m=(X>min(a[0],a[0]+d[0])-.5)&(X<max(a[0],a[0]+d[0])+.5)
            q=np.clip(((X[m]-a[0])*d[0]+(Z[m]-a[1])*d[1])/(d@d+1e-9),0,1); D=np.hypot(X[m]-a[0]-q*d[0],Z[m]-a[1]-q*d[1])/(P[i,2]/2); o=dist[m]; u=D<o; o[u]=D[u]; dist[m]=o; v=al[m]; v[u]=(L[i]+q*(L[i+1]-L[i]))[u]; al[m]=v
    fr=noise(H,W,1.1,1.1)*.05+noise(H,W,5,2)*.09+noise(H,W,2,5)*.05+noise(H,W,16,16)*.10       # a furry edge
    e=dist+fr; A=1/(1+np.exp((e-1.0)/.06)); sh=np.exp(-((e-1.10)/.10)**2)*.22
    c=c*(1-sh)[...,None]
    y=lin((166,162,72))*np.exp(noise(H,W,5,5)*.13+noise(H,W,2.2,2.2)*.13+noise(H,W,18,18)*.12)[...,None]
    wh=np.clip(noise(H,W,6,6)*.5+noise(H,W,2,2)*.45-.5,0,1)*np.clip(1.15-e,0,1); y=y+(lin((214,216,120))-y)*np.clip(wh*1.3,0,.85)[...,None]
    ol=np.clip(noise(H,W,9,12)*.6-.5,0,1)[...,None]; y=y+(lin((124,136,46))-y)*np.clip(ol,0,.6)
    y=y*np.exp(noise(H,W,10,1)*.06)[...,None]
    c=c*(1-A[...,None])+y*A[...,None]
    # blue inside the V
    V=np.array([(0,1.12),(.13,1.32),(.28,1.61),(.5,1.92),(.75,2.20),(1.0,2.43),(1.2,2.56),(1.45,2.63),(1.75,2.655)]); vz=np.interp(X,V[:,0],V[:,1],right=9)
    bl=ramp(X*0+.5,[(0,(26,62,132)),(1,(26,62,132))])*np.exp(noise(H,W,40,2)*.13+noise(H,W,20,30)*.20+noise(H,W,3,1)*.07)[...,None]*(1+.25*np.clip((Z-1.8)/1,0,1))[...,None]
    c=np.where((Z>vz)[...,None],bl,c)
    # panel joints and doors: thin dark lines
    def line(m,a=.55): c[m]*=1-a
    hw=.0045
    line((abs(Z-(1.535))<hw)&(Z<vz)&(X<9.4),.35)
    if sd=='L':
        for q,z0,z1 in((4.27,.6,2.57),(5.01,.6,2.57),(5.75,.6,2.57)): line((abs(X-q)<hw)&(Z>z0)&(Z<z1),.75)
        line((abs(Z-2.57)<hw)&(X>4.27)&(X<5.75),.7)
        for a,b_,z0,z1 in((5.82,7.0,.68,1.18),(8.92,9.47,1.12,2.0),(8.88,9.5,.62,1.10)): m=((abs(X-a)<hw)|(abs(X-b_)<hw))&(Z>z0)&(Z<z1)|((abs(Z-z0)<hw)|(abs(Z-z1)<hw))&(X>a)&(X<b_); line(m,.55)
    else:
        for q in(3.64,4.34,5.04,5.79): line((abs(X-q)<hw)&(Z>.6)&(Z<2.57),.75)
        line((abs(Z-2.57)<hw)&(X>3.64)&(X<5.79),.7); line((abs(X-8.62)<hw)&(Z<2.57),.7); line((abs(X-9.42)<hw)&(Z<2.57),.7); line((abs(Z-2.57)<hw)&(X>8.62)&(X<9.42),.6)
        for a,b_,z0,z1 in((6.0,6.28,1.02,1.32),): m=((abs(X-a)<hw)|(abs(X-b_)<hw))&(Z>z0)&(Z<z1)|((abs(Z-z0)<hw)|(abs(Z-z1)<hw))&(X>a)&(X<b_); line(m,.5)
    out.append(c)
def save(c,n,q=93): c=np.clip(c,0,1); s_=np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055); Image.fromarray((s_*255).astype('uint8')).save('tex/'+n,quality=q)
save(np.concatenate(out),'walbody_c.jpg')
n=512; bl=lin((44,70,118))*np.exp(noise(n,n,30,2)*.12+noise(n,n,26,26)*.22+noise(n,n,3,1)*.07)[...,None]; pale=np.clip(noise(n,n,22,5)*.35+noise(n,n,6,20)*.25-.25,0,1)[...,None]; bl=bl+(lin((120,140,176))-bl)*pale*.42; save(bl,'walblue_c.jpg')

n=512; g=.80*np.exp(noise(n,n,1.0,60)*.05+noise(n,n,.7,14)*.035+noise(n,n,40,40)*.05); save(np.stack([g,g,g*.985],-1),'walalu_c.jpg')
