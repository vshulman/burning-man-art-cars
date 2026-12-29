# Propane burst: a small 3D fire solver (advection, buoyancy, gas expansion, FFT pressure). usage burst.py seed scale frames
import numpy as np,sys,time,os
from numba import njit,prange,set_num_threads
import scipy.fft as sf
seed=int(sys.argv[1]); K=float(sys.argv[2]); FR=int(sys.argv[3]); NT=int(sys.argv[4]) if len(sys.argv)>4 else 4
set_num_threads(NT); rng=np.random.default_rng(seed)
W,H=4.4,7.6; nx=int(160*K)//8*8; nz=int(nx*H/W)//8*8; dx=W/nx; f4=np.float32
print(nx,nz,dx)
@njit(parallel=True,fastmath=True)
def samp(q,bx,by,bz,out,lo,hi):
    nx,ny,nz=q.shape
    for i in prange(nx):
        for j in range(ny):
            for k in range(nz):
                x=min(max(bx[i,j,k],0.),nx-1.001);y=min(max(by[i,j,k],0.),ny-1.001);z=min(max(bz[i,j,k],0.),nz-1.001)
                a=int(x);b=int(y);c=int(z);x-=a;y-=b;z-=c
                q0=q[a,b,c];q1=q[a+1,b,c];q2=q[a,b+1,c];q3=q[a+1,b+1,c];q4=q[a,b,c+1];q5=q[a+1,b,c+1];q6=q[a,b+1,c+1];q7=q[a+1,b+1,c+1]
                out[i,j,k]=((q0*(1-x)+q1*x)*(1-y)+(q2*(1-x)+q3*x)*y)*(1-z)+((q4*(1-x)+q5*x)*(1-y)+(q6*(1-x)+q7*x)*y)*z
                if lo is not None:
                    lo[i,j,k]=min(q0,q1,q2,q3,q4,q5,q6,q7);hi[i,j,k]=max(q0,q1,q2,q3,q4,q5,q6,q7)
@njit(parallel=True,fastmath=True)
def back(u,v,w,s,bx,by,bz):
    nx,ny,nz=u.shape
    for i in prange(nx):
        for j in range(ny):
            for k in range(nz):
                bx[i,j,k]=i-u[i,j,k]*s;by[i,j,k]=j-v[i,j,k]*s;bz[i,j,k]=k-w[i,j,k]*s
@njit(parallel=True,fastmath=True)
def mac(q,a,b,lo,hi):
    n=q.shape
    for i in prange(n[0]):
        for j in range(n[1]):
            for k in range(n[2]): a[i,j,k]=min(max(a[i,j,k]+.5*(q[i,j,k]-b[i,j,k]),lo[i,j,k]),hi[i,j,k])
S=(nx,nx,nz); Z=lambda:np.zeros(S,f4)
u,v,w,F,T,A=Z(),Z(),Z(),Z(),Z(),Z(); bx,by,bz,cx,cy,cz,lo,hi,tb=[Z() for _ in range(9)]
def adv(q):
    a=Z(); samp(q,bx,by,bz,a,lo,hi); samp(a,cx,cy,cz,tb,None,None); mac(q,a,tb,lo,hi); return a
kx=2*np.pi*sf.fftfreq(nx).astype(f4)[:,None,None]; ky=2*np.pi*sf.fftfreq(nx).astype(f4)[None,:,None]; kz=2*np.pi*sf.rfftfreq(nz).astype(f4)[None,None,:]
sx,sy,sz=np.sin(kx),np.sin(ky),np.sin(kz); k2=sx**2+sy**2+sz**2; k2[k2<1e-9]=1e9
def project(u,v,w,div):
    fu,fv,fw=[sf.rfftn(q,workers=NT) for q in(u,v,w)]
    fu*=FL;fv*=FL;fw*=FL
    p=(1j*(sx*fu+sy*fv+sz*fw)-sf.rfftn(div*dx,workers=NT))/(-k2)
    return [sf.irfftn(a,s=S,workers=NT).astype(f4) for a in(fu-1j*sx*p,fv-1j*sy*p,fw-1j*sz*p)]
FL=np.exp(-3.*((np.abs(kx)/np.pi)**6+(np.abs(ky)/np.pi)**6+(np.abs(kz)/np.pi)**6)).astype(f4)
def grad(q,a): return (np.roll(q,-1,a)-np.roll(q,1,a))*.5
X=(np.arange(nx,dtype=f4)-nx/2+.5)*dx; Zc=(np.arange(nz,dtype=f4)+.5)*dx
R=np.hypot(X[:,None],X[None,:])[:,:,None]; ZZ=Zc[None,None,:]
edge=np.minimum(np.minimum(np.arange(nx),nx-1-np.arange(nx))/(nx*.06),1).astype(f4); damp=edge[:,None,None]*edge[None,:,None]*np.minimum((nz-1-np.arange(nz))/(nz*.05),1).astype(f4)[None,None,:]*np.minimum(np.arange(nz)/3.,1).astype(f4)[None,None,:]
def noise(scale):
    n=[max(2,int(s/scale)) for s in S]; g=rng.standard_normal([a+3 for a in n]).astype(f4); o=Z(); 
    I=np.arange(nx,dtype=f4)/scale;J=np.arange(nz,dtype=f4)/scale; G=np.meshgrid(I,I,J,indexing='ij'); samp(g,G[0].astype(f4),G[1].astype(f4),G[2].astype(f4),o,None,None); return o
TU=float(os.environ.get('TU','40'));LO=float(os.environ.get('LO','.30'));CO=float(os.environ.get('CO','.9'));RN=float(os.environ.get('RN','.13'));DV=float(os.environ.get('DV','3'));BU=float(os.environ.get('BU','14'));fps=32.; sub=3; dt=1/fps/sub; on=.30+.12*rng.random(); V0=float(os.environ.get('V0','15')); frames=[]; lum=[]; CN=None; t0=time.time(); t=0.
wob=[rng.standard_normal(4)*.5 for _ in range(2)]
def ramp(a,b,x): q=np.clip((x-a)/(b-a),0,1); return q*q*(3-2*q)
CN=(noise(14.)*.9+noise(6.)*.7+.6).astype(f4)
for fr in range(FR):
    for _ in range(sub):
        s=dt/dx; back(u,v,w,s,bx,by,bz); back(u,v,w,-s,cx,cy,cz)
        u,v,w,F,T,A=[adv(q) for q in(u,v,w,F,T,A)]
        if t<on: # gas leaves the nozzle as a tight, unsteady jet
            j=(R<RN)*(ZZ<.30)*(ZZ>.06); amp=.75+.5*rng.random()
            tilt=[sum(wob[a][i]*np.sin(t*(9+7*i)+i*2) for i in range(4)) for a in range(2)]
            F=np.where(j,1.,F).astype(f4); T=np.where(j,.35,T).astype(f4); A=np.where(j,0,A).astype(f4)
            r1=rng.standard_normal(2)*1.8; w=np.where(j,V0*amp,w).astype(f4); u=np.where(j,tilt[0]*1.5+r1[0],u).astype(f4); v=np.where(j,tilt[1]*1.5+r1[1],v).astype(f4)
        # burning needs air: it runs fastest where fuel is already thinned out
        rate=F*(1.2+9.*np.clip(1-F,0,1)**2)*(T>.05); b=np.minimum(F,rate*dt); F=F-b; T=np.minimum(T+b*2.6,1.9); cool=dt*CO*(.5+.7*T*T*T+1.2*np.clip(1-3*F,0,1)*np.clip(CN,0,2)); T=np.maximum(T-cool*T-dt*.12,0); CN=adv(CN); A=A+dt
        w=w+dt*(T*BU)
        # keep the small curls alive
        wx=grad(w,1)-grad(v,2);wy=grad(u,2)-grad(w,0);wz=grad(v,0)-grad(u,1);m=np.sqrt(wx*wx+wy*wy+wz*wz);gx,gy,gz=grad(m,0),grad(m,1),grad(m,2);l=np.sqrt(gx*gx+gy*gy+gz*gz)+1e-5;gx/=l;gy/=l;gz/=l;e=dt*.55/dx*np.clip(T*2,0,1)
        u=u+e*(gy*wz-gz*wy);v=v+e*(gz*wx-gx*wz);w=w+e*(gx*wy-gy*wx)
        if _==0 and fr<34:
            sc=[3.,6.,11.][fr%3]; q=np.clip(T*1.5,0,1)*dt*TU*(1. if fr*sub*dt<on+.1 else .6); u=u+noise(sc)*q;v=v+noise(sc)*q;w=w+noise(sc)*q
        div=b/dt*DV
        u,v,w=project(u*damp,v*damp,w*damp,div); u*=damp;v*=damp;w*=damp;t+=dt
    # light: sharp-edged soot sheets, seen along y, with a little self-absorption
    d=ramp(LO,LO+.22,T); hot=ramp(.25,1.35,T); den=d*(.25+1.0*np.clip(F*2.5,0,1)+.8*hot)
    ext=np.exp(-np.cumsum(den,axis=1)*dx*1.1); em=den*ext*dx
    I=lambda c0,c1,p:(em*(c0+(c1-c0)*hot**p)).sum(1)
    e0=.10+2.6*hot**1.7+.5*np.clip(F,0,1); L=lambda a,b:((em*e0)*(a+(b-a)*hot)).sum(1)
    blue=(np.clip(F-.55,0,1)*np.exp(-A*14)*ext*dx).sum(1)
    img=np.stack([L(1.,1.),L(.30,.62),L(.035,.26)],-1); img+=blue[...,None]*np.array([.02,.30,1.6])
    frames.append(img.transpose(1,0,2)[::-1].astype(f4)); lum.append(img.sum())
    if fr%8==0: print(fr,'%.0fs'%(time.time()-t0),img.max(),flush=True)
np.save(os.path.expanduser(f'~/work/fire/b{seed}.npy'),np.array(frames)); print('done %.0fs'%(time.time()-t0))
