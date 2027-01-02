# statues as one blended volume: primitives are joined softly on a grid, turned into a mesh (PyMCubes), normals from the volume itself
import numpy as np,mcubes
class Vol:
    def __init__(s,lo,hi,h):
        s.lo=np.array(lo,np.float32);s.h=h;s.n=np.ceil((np.array(hi)-s.lo)/h).astype(int)+1;s.d=np.full(s.n,9.,np.float32)
    def box(s,lo,hi):
        a=np.clip(np.floor((np.array(lo)-s.lo)/s.h).astype(int),0,s.n-1);b=np.clip(np.ceil((np.array(hi)-s.lo)/s.h).astype(int)+1,1,s.n);sl=tuple(slice(i,j) for i,j in zip(a,b));X=np.meshgrid(*[s.lo[i]+np.arange(a[i],b[i],dtype=np.float32)*s.h for i in range(3)],indexing='ij',sparse=True);return sl,X
    def join(s,sl,d,k):
        o=s.d[sl]
        if k<=0:s.d[sl]=np.minimum(o,d);return
        e=np.clip(.5+.5*(o-d)/k,0,1);s.d[sl]=o*(1-e)+d*e-k*e*(1-e)
    def cut(s,sl,d,k):  # take away
        o=s.d[sl];e=np.clip(.5-.5*(o+d)/k,0,1);s.d[sl]=o*(1-e)-d*e+k*e*(1-e)
    def ell(s,c,r,k=.06,R=None,cut=False,m=.12):  # ellipsoid
        c=np.array(c,float);r=np.array(r,float);q=max(r)+m+k;sl,X=s.box(c-q,c+q);P=[x-v for x,v in zip(X,c)]
        if R is not None:R=np.array(R);P=[R[0][i]*P[0]+R[1][i]*P[1]+R[2][i]*P[2] for i in range(3)]
        a=np.sqrt(sum((p/v)**2 for p,v in zip(P,r)))+1e-6;g=np.sqrt(sum((p/v**2)**2 for p,v in zip(P,r)))+1e-6;d=(a*(a-1)/g).astype(np.float32);(s.cut if cut else s.join)(sl,d,k)
    def cap(s,a,b,ra,rb,k=.05,sq=1,m=.1):  # tapered rod
        a,b=np.array(a,float),np.array(b,float);q=max(ra,rb)+m+k;sl,X=s.box(np.minimum(a,b)-q,np.maximum(a,b)+q);v=b-a;L=v@v;P=[x-w for x,w in zip(X,a)];t=np.clip((P[0]*v[0]+P[1]*v[1]+P[2]*v[2])/L,0,1);d=np.sqrt((P[0]-t*v[0])**2+((P[1]-t*v[1])/sq)**2+(P[2]-t*v[2])**2)-(ra+(rb-ra)*t);s.join(sl,d.astype(np.float32),k)
    def chain(s,P,k=.05,sub=1):  # [(x,y,z,r)...]
        for a,b in zip(P,P[1:]):s.cap(a[:3],b[:3],a[3],b[3],k)
    def bump(s,lo,hi,f):
        sl,X=s.box(lo,hi);s.d[sl]+=f(*X).astype(np.float32)
    def at(s,p):  # value at points (n,3)
        from scipy.ndimage import map_coordinates as mc
        return mc(s.d,((np.asarray(p)-s.lo)/s.h).T,order=1,mode='nearest')
    def grad(s,p):
        e=s.h*1.2;g=np.stack([s.at(p+np.eye(3)[i]*e)-s.at(p-np.eye(3)[i]*e) for i in range(3)],1);return g/(np.linalg.norm(g,axis=1)[:,None]+1e-9)
    def mesh(s):
        v,f=mcubes.marching_cubes(s.d,0);v=v*s.h+s.lo;n=s.grad(v)
        c=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);
        if (c*n[f[:,0]]).sum()<0:f=f[:,::-1]
        return v,f.astype(int),n
def noise3(P,f,rg,n=7):  # soft lumps in space
    o=0
    for _ in range(n):
        d=rg.normal(size=3);d/=np.linalg.norm(d);e=np.cross(d,rg.normal(size=3));o=o+np.sin((P@d)*f*rg.uniform(.7,1.4)+rg.uniform(0,6.3)+1.2*np.sin((P@e)*f*.7+rg.uniform(0,6.3)))
    return o/n**.5
def dec(v,f,target):  # fewer triangles, shape kept
    import fast_simplification as fs
    a,b=fs.simplify(v.astype(np.float32),f.astype(np.int32),target_count=int(target));return a.astype(float),b.astype(int)
def boxuv(v,f,n):  # flat pictures from the side that faces most; corners doubled where the side changes
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);ax=np.abs(fn).argmax(1);ids={};F=[];V=[];N=[];U=[];S=[]
    key=f*3+ax[:,None];u,inv=np.unique(key.ravel(),return_inverse=True);vi=u//3;a=u%3;P=v[vi];uv=np.where(a[:,None]==0,P[:,[1,2]],np.where(a[:,None]==1,P[:,[0,2]],P[:,[0,1]]));return vi,inv.reshape(-1,3),uv
