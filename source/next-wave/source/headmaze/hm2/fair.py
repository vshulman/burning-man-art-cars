# the face as one smooth stretched surface over the front plane, held by curves measured in the photos -> face.npz (height field), dense.npz (whole head, fine grid)
import numpy as np,json,sys
import scipy.sparse as sp,scipy.sparse.linalg as sl
from scipy.interpolate import RectBivariateSpline,RegularGridInterpolator
from scipy.ndimage import gaussian_filter,distance_transform_edt
from lids import spline
D=np.load('head2.npz');nr,nt=map(int,D['sh']);B0=D['P'].reshape(nr,nt,3).copy();cam=json.loads(str(D['cam']))
# the sides stand nearly upright on the ground, they do not curl in like a real jaw
cx=np.array([-1.0,0])
for j in range(nt):
    z=B0[:,j,2];k=int(np.argmax(z>2.6));d=B0[k,j,:2]-cx;R0=np.linalg.norm(d);d/=R0;a=abs(np.degrees(np.arctan2(d[1],d[0])));tp=np.interp(a,[0,25,60,100,180],[.03,.05,.05,.05,.03])
    for i in range(k):
        t=1-z[i]/2.6;q=cx+d*R0*(1-tp*t*t);w=1;B0[i,j,:2]=B0[i,j,:2]*(1-w)+q*w
X={k:np.array(v) for k,v in json.load(open('feat.json')).items()}
try:X.update({k:np.array(v) for k,v in json.load(open('feat_fix.json')).items()})
except FileNotFoundError:pass
if '-t' in sys.argv:
    z_=np.load('tie.npz')
    for n_,p_ in zip(z_['mkn'],z_['mk']):
        n_=str(n_)
        if n_[-1]!='_':
            if n_+'_' in X:X[n_+'_']=X[n_+'_']+(p_-X[n_])*[1,-1,1]*.8
            X[n_]=p_
TL=np.radians(12);CT,ST=np.cos(TL),np.sin(TL)
def to(p):p=np.asarray(p,float);return p[...,1],p[...,2]*CT+p[...,0]*ST,p[...,0]*CT-p[...,2]*ST
def fro(y,s,h):return np.stack([h*CT+s*ST,y,s*CT-h*ST],-1)
dx=.04;Y=np.arange(-5.2,5.2001,dx);Sx=np.arange(-.2,10.6,dx);ny,ns=len(Y),len(Sx);n=ny*ns;ID=np.arange(n).reshape(ns,ny)
# --- the smooth head seen along the same direction: highest point per place
from rend import M
def gridF(a,b):
    i,j=np.mgrid[:a-1,:b];i,j=i.ravel(),j.ravel();A=i*b+j;Bq=i*b+(j+1)%b;return np.r_[np.c_[A,Bq,Bq+b],np.c_[A,Bq+b,A+b]]
def hmap(P,F):
    m=M(P,F);yy,ss=np.meshgrid(Y,Sx);o=fro(yy.ravel(),ss.ravel(),np.full(n,20.));d=np.repeat([[-CT,0,ST]],n,0);p,t,u,v=m.cast(o,d);h=np.where(p>=0,20-t,np.nan);return h.reshape(ns,ny)
def pull(B0,q,reach=(1.3,.9,.7)):   # the whole smooth head moved softly onto the measured spots, the unseen side alike
    from scipy.spatial import cKDTree
    for r_ in reach:
        P=B0.reshape(-1,3);m=M(P,gridF(nr,nt));t=cKDTree(P);d,i=t.query(q);of=np.einsum('ij,ij->i',q-P[i],m.N[i]);g=np.abs(of)<1.3;Q=q[g];of=of[g]
        # a spot that disagrees with its neighbours is dropped
        dd=np.linalg.norm(Q[:,None]-Q[None],axis=2);med=np.array([np.median(of[np.argsort(x)[:9]]) for x in dd]);g=np.abs(of-med)<.3;Q,of=Q[g],of[g]
        q2=np.r_[Q,Q*[1,-1,1]];o2=np.r_[of,of];w2=np.r_[np.ones(len(Q)),np.full(len(Q),.6)*(Q[:,1]>1.2)]
        K=np.exp(-((P[:,None]-q2[None])**2).sum(2)/(2*r_*r_))*w2;s=K.sum(1);P=P+m.N*((K@o2)/(s+.5))[:,None];B0=P.reshape(B0.shape);print('base moved, left over m',np.median(np.abs(of)).round(3),len(Q))
    return B0
# the step where the upright foot begins, rounded
for _ in range(30):
    a=B0[2:44];B0[2:44]=a+.25*(B0[1:43]+B0[3:45]-2*a)*(np.arange(2,44)>8)[:,None,None]*(np.arange(2,44)<40)[:,None,None]
if '-t' in sys.argv:
    q_=np.load('tie.npz');TX=q_['X'];TX=TX[(TX[:,2]>1.7)|(q_['n']>2)&(TX[:,2]>.8)];HO=[X[f'h{i}'] for i in range(1,26)]
    # glass lies behind the skin: not part of it
    from rend import proj
    hp=proj(cam['A'],np.array(HO),(0,0)).astype(np.float32);import cv2 as _c;tp=proj(cam['A'],TX,(0,0)).astype(np.float32);TX=TX[np.array([_c.pointPolygonTest(hp.reshape(-1,1,2),(float(a),float(b)),True)<4 for a,b in tp])]
    print('spots on the skin',len(TX));B0=pull(B0,TX)
# the old eyes, nose and mouth are ironed out: only the marks shape them
for _ in range(160):
    f_=(np.clip((B0[...,0]-.4)/1.0,0,1)*np.clip((8.8-B0[...,2])/.6,0,1)*np.clip((B0[...,2]-.25)/.6,0,1)*np.clip((4.6-np.abs(B0[...,1]))/1,0,1))[...,None]
    a=np.roll(B0,1,1)+np.roll(B0,-1,1);b=np.concatenate([B0[:1],B0[:-1]])+np.concatenate([B0[1:],B0[-1:]]);B0=B0+f_*.45*((a+b)/4-B0)
low=B0[:1]-[0,0,4.];HB=hmap(np.r_[low.reshape(-1,3),B0.reshape(-1,3)],gridF(nr+1,nt));HB[HB<-7]=np.nan;ok=np.isfinite(HB)
# --- curves
def c(names,m=6,s=''):
    return spline([X[a+s] for a in names.split()],m*8)
CUR=[]  # (points, how firmly, crease 0..1)
def add(names,w=1,cr=0,s=''):
    if len(names.split())>1:CUR.append((c(names,6,s),w,cr))
def both(names,w=1,cr=0):add(names,w,cr);add(names,w,cr,'_')
def across(names,mid,w=1,cr=0):  # over the middle of the face
    k=names.split();CUR.append((spline([X[a+'_'] for a in k[::-1]]+[X[mid]]+[X[a] for a in k],96),w,cr))
exec(open('marks.py').read())
try:
    zc,dc=np.load('prof.npy')
    for c_ in CUR:
        p=c_[0];p[:,0]+=np.interp(p[:,2],zc,dc)*np.exp(-(p[:,1]/1.3)**2)
except FileNotFoundError:pass
TIE=None
if '-t' in sys.argv:
    cam=json.load(open('cam2.json'));z_=np.load('tie.npz');TIE=TX;CUR.append((TIE,1.5,0));MM=TIE*[1,-1,1];CUR.append((MM[(MM[:,0]>1)&((TIE[:,2]>8.7)|(TIE[:,2]<5.3))],.35,0))
def solve(extra=None,ten=.10,data=1.):
    I=[];J=[];Q=[];b=[];q=0
    W=np.ones((ns,ny))          # bending
    for p,w,cr in CUR:
        if cr:
            y,s,h=to(p);d=np.ones((ns,ny));jj=np.clip(((y-Y[0])/dx).round().astype(int),0,ny-1);ii=np.clip(((s-Sx[0])/dx).round().astype(int),0,ns-1);d[ii,jj]=0;W[distance_transform_edt(d)<1.01]*=1-cr
    rows=[]
    def stencil(off,co,w):
        i,j=np.mgrid[:ns,:ny];m=np.ones((ns,ny),bool)
        for a,b_ in off:m&=(i+a>=0)&(i+a<ns)&(j+b_>=0)&(j+b_<ny)
        i,j=i[m],j[m];r=np.arange(len(i));ww=w[m] if np.ndim(w) else np.full(len(i),w);return sp.csr_matrix((np.concatenate([ww*k for k in co]),(np.tile(r,len(off)),np.concatenate([ID[i+a,j+b_] for a,b_ in off]))),(len(i),n))
    k=.04/dx
    rows=[stencil([(0,-1),(0,0),(0,1)],[1,-2,1],W),stencil([(-1,0),(0,0),(1,0)],[1,-2,1],W),stencil([(0,0),(0,1),(1,0),(1,1)],[1,-1,-1,1],W*1.41),stencil([(0,0),(0,1)],[-1,1],ten*dx),stencil([(0,0),(1,0)],[-1,1],ten*dx)]
    A=sum((r.T@r for r in rows));rhs=np.zeros(n)
    # soft hold on the smooth head
    A=A+sp.diags((WB**2).ravel());rhs+=((WB**2)*np.nan_to_num(HT)).ravel()
    for p,w,cr in CUR:
        y,s,h=to(p);fy=(y-Y[0])/dx;fs=(s-Sx[0])/dx;g=(fy>0)&(fy<ny-1.01)&(fs>0)&(fs<ns-1.01);fy,fs,h=fy[g],fs[g],h[g];j=fy.astype(int);i=fs.astype(int);a=fy-j;e=fs-i;r=np.arange(len(j))
        m=sp.csr_matrix((np.r_[(1-a)*(1-e),a*(1-e),(1-a)*e,a*e],(np.tile(r,4),np.r_[ID[i,j],ID[i,j+1],ID[i+1,j],ID[i+1,j+1]])),(len(r),n));k_=(.10*w)**2;A=A+m.T@m*k_;rhs+=m.T@h*k_
    if extra is not None:
        w2,h2=extra;A=A+sp.diags((w2**2).ravel());rhs+=(w2**2*np.nan_to_num(h2)).ravel()
    return sl.spsolve(A.tocsc(),rhs).reshape(ns,ny)
# where the smooth head still counts: strongly outside the face, weakly on it
yy,ss=np.meshgrid(Y,Sx);HT=np.where(ok,HB,0);HB_s=gaussian_filter(np.where(ok,HB,-3.),3)
X3=fro(yy,ss,np.where(ok,HB,-3));gy,gx=np.gradient(np.where(ok,HB,np.nan),dx);st=np.nan_to_num(np.hypot(gx,gy),nan=9)
edge=np.clip((X3[...,0]-.6)/1.2,0,1)*np.clip((8.9-X3[...,2])/.7,0,1)*np.clip((4.9-np.abs(yy))/.9,0,1)   # 1 on the face
WB=np.where(ok,.05*(1-edge)**2+FACEW,0)
if __name__=='__main__':
    ex=None
    if '-s' in sys.argv:z=np.load('stereo.npz');ex=(z['w'],z['h'])
    H=solve(ex);np.savez('face.npz',H=H,Y=Y,S=Sx,edge=edge,ok=ok)
    # back on the head: the smooth grid made finer, its face pulled onto the new surface
    K=6;nr2=(nr-1)*K+1;nt2=nt*K;Bp=np.concatenate([B0[:,-4:],B0,B0[:,:5]],1);iv=np.arange(nr);jv=np.arange(-4,nt+5);i2=np.linspace(0,nr-1,nr2);j2=np.arange(nt2)/K
    P=np.stack([RectBivariateSpline(iv,jv,Bp[...,a],s=0)(i2,j2) for a in range(3)],-1)
    fH=RegularGridInterpolator((Sx,Y),H,bounds_error=False,fill_value=None);fE=RegularGridInterpolator((Sx,Y),edge*ok,bounds_error=False,fill_value=0)
    y,s,h=to(P);e0=fE(np.stack([s,y],-1));SL=[]
    for nm,dep,wid in SLIT:   # rows of the net gather along the slits
        q=nm;yq,sq,_=to(q);o_=np.argsort(yq);yq,sq=yq[o_],sq[o_];w_=np.clip(np.minimum(y-yq[0],yq[-1]-y)/.25+.0,0,1)*(e0>.3)*(h>0);sb=np.interp(y,yq,sq);d_=s-sb;g=(np.abs(d_)<.3)&(w_>0);dn=np.sign(d_)*np.abs(d_)**1.7/.3**.7;s=np.where(g,sb+d_*(1-w_)+dn*w_,s);SL.append((yq,sq,dep,wid))
    h2=fH(np.stack([s,y],-1));e=fE(np.stack([s,y],-1));hb=RegularGridInterpolator((Sx,Y),np.where(ok,HB,-9),bounds_error=False,fill_value=-9)(np.stack([s,y],-1));front=(h>hb-3)&(P[...,0]>-1);e=np.where(front,np.clip(e*2.5,0,1),0)
    for yq,sq,dep,wid in SL:
        w_=np.clip(np.minimum(y-yq[0],yq[-1]-y)/.45,0,1)**.6;d_=s-np.interp(y,yq,sq);h2=h2-dep*w_*np.exp(-(d_/wid)**2)
    P=np.where(e[...,None]>0,fro(y,s,h*(1-e)+h2*e),P)
    np.savez('dense.npz',P=P.reshape(-1,3),sh=(nr2,nt2),cam=np.array(json.dumps(cam)),e=e);print('grid',P.shape)
