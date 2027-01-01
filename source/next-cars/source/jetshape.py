# shape of the plane, metres, 0 = first cabin window, x forward, y left, z up in the plane's own level (measured from vu2, see ~/work/j)
import numpy as np, math
from scipy.interpolate import PchipInterpolator as PI
SH=19.0; TH=.024  # shift to the middle of the car; the plane stands nose down by this slope
_t=[(2.80,5.72),(2.72,6.03),(2.45,6.42),(1.65,6.98),(1.1,7.36),(.21,7.86),(-.69,8.37),(-1.34,8.78),(-1.65,9.06),(-2.16,9.58),(-2.62,9.95),(-3.28,10.23),(-4.03,10.41),(-5.17,10.51),(-7.5,10.57),(-12.27,10.58),(-15.42,10.56),(-17.46,10.52),(-19.11,10.43),(-20.88,10.3),(-23.16,10.08),(-25.48,9.80),(-26.9,9.60),(-28.0,9.48),(-30,9.48),(-39.8,9.48),(-43,9.46)]
_b=[(2.80,5.72),(2.72,5.42),(2.45,5.05),(1.65,4.50),(.71,4.03),(-.37,3.6),(-1.09,3.28),(-2.19,2.99),(-4.05,2.62),(-5.38,2.4),(-7.4,2.19),(-10.36,2.0),(-13.19,1.93),(-17,1.90),(-34,1.80),(-38,1.84),(-41,1.95),(-43,2.0)]
_w=[(2.80,0),(2.72,.36),(2.45,.76),(1.65,1.26),(1,1.62),(0,2.08),(-1,2.44),(-2,2.71),(-3,2.90),(-4,3.03),(-5.5,3.15),(-7,3.22),(-9,3.25),(-34,3.25),(-43,3.10)]
mk=lambda L:(lambda a:PI(a[:,0],a[:,1]))(np.array(sorted(L)))
T_,B_,W_=mk(_t),mk(_b),mk(_w)
ZC=6.0
def params(x):
    T,B,w=float(T_(x)),float(B_(x)),float(W_(x)); zc=ZC if x<-1 else ZC+(5.72-ZC)*min(1,(x+1)/3.8)
    hu=min(T-zc,3.48 if x<-3 else 3.48); return T,B,w,zc,hu
def section(x,n=720):
    T,B,w,zc,hu=params(x); a=np.linspace(-math.pi/2,math.pi/2,241); P=[]
    lo=a<=0; e=2.12
    y=np.where(lo,w*np.abs(np.cos(a))**(2/e),w*np.cos(a)); z=np.where(lo,zc-(zc-B)*np.abs(np.sin(a))**(2/e),zc+hu*np.sin(a))
    P=np.c_[y,z]
    if T-zc>hu+.02: # upper deck: a second, smaller arc on top, joined by straight sides
        k=min(1,(T-zc-hu)/1.1); ru=1.9+.55*k*(1 if x<-5 else max(.0,min(1,(-1.6-x)/3.4))); ru=min(ru,w*.80); 
        b=np.linspace(0,math.pi/2,80); h=ru*.97; P=np.r_[P,np.c_[ru*np.cos(b),T-h+h*np.sin(b)]]
    from scipy.spatial import ConvexHull
    Q=np.r_[P,P*[-1,1]]; H=Q[ConvexHull(Q).vertices]; f=np.arctan2(H[:,1]-zc,H[:,0]); r=np.hypot(H[:,1]-zc,H[:,0]); i=np.argsort(f); f,r=f[i],r[i]
    return f,r,H[i],zc
import os,pickle,atexit,hashlib
_h=hashlib.md5(open(__file__).read().split('_c={')[0].encode()).hexdigest()[:8]; _f=f'/tmp/jetsec_{_h}.pkl'; _c=pickle.load(open(_f,'rb')) if os.path.exists(_f) else {}; _n0=len(_c)
atexit.register(lambda:pickle.dump(_c,open(_f,'wb')) if len(_c)>_n0 else None)
def sec(x):
    k=round(float(x),3)
    if k not in _c:
        f,r,H,zc=section(k); A=np.linspace(-math.pi/2,math.pi/2,361); R=[]
        H2=np.r_[H,H[:1]]
        for a in A: # ray against the outline
            d=(math.cos(a),math.sin(a)); p=H2[:-1]-[0,zc]; q=H2[1:]-[0,zc]; e=q-p; den=d[0]*e[:,1]-d[1]*e[:,0]; ok=np.abs(den)>1e-12
            t=(p[:,0]*e[:,1]-p[:,1]*e[:,0])[ok]/den[ok]; u=(p[:,0]*d[1]-p[:,1]*d[0])[ok]/den[ok]; m=(t>0)&(u>=-1e-6)&(u<=1+1e-6); R.append(t[m].max())
        R=np.array(R); g=np.exp(-np.linspace(-2,2,17)**2); g/=g.sum(); R=np.convolve(np.r_[R[8:0:-1],R,R[-2:-10:-1]],g,'valid') # soften the joins
        _c[k]=(A,R,zc)
    return _c[k]
def P(x,a,off=0.): # point at ray angle a, on the left side (a from -90 to 90 degrees)
    A,R,zc=sec(x); r=np.interp(a,A,R); return np.array([x,r*math.cos(a),zc+r*math.sin(a)])
def Az(x,z): # ray angle at height z
    A,R,zc=sec(x); Z=zc+R*np.sin(A); return float(np.interp(z,Z,A))
def Y(x,z): return float(P(x,Az(x,z))[1])
def N(x,a): # outside normal
    d=.02; pa=P(x,min(a+.01,math.pi/2))-P(x,max(a-.01,-math.pi/2)); px=P(min(x+d,2.795),a)-P(x-d,a); n=np.cross(px,pa); n/=np.linalg.norm(n)+1e-12
    if abs(a)>math.pi/2-.006: n[1]=0; n/=np.linalg.norm(n)
    return n if n[1]*math.cos(a)+n[2]*math.sin(a)>0 else -n
if __name__=='__main__':
    import time; t=time.time()
    for x in(1.65,0,-2,-5,-10,-20,-26,-35): print(x,[np.round(P(x,Az(x,z))[1:],2).tolist() for z in(4,5,6,7,7.8,8.9,9.4)],params(x))
    print(time.time()-t)
