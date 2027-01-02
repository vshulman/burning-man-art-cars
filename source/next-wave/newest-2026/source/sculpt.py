# sculpted shapes: signed distances with numpy, marching cubes, lighter copies, colours per corner
from kit import *
import mcubes
L2=lambda *a:np.sqrt(sum(x*x for x in a))
smin=lambda a,b,k:np.minimum(a,b)-np.maximum(k-np.abs(a-b),0)**2/(4*k)
smax=lambda a,b,k:-smin(-a,-b,k)
def cap(P,a,b,ra,rb=None):  # cone with round ends
    a,b=np.array(a,float),np.array(b,float);rb=ra if rb is None else rb;d=b-a;t=np.clip(sum((P[i]-a[i])*d[i] for i in range(3))/(d@d),0,1);return L2(*[P[i]-a[i]-d[i]*t for i in range(3)])-(ra+(rb-ra)*t)
def ell(P,c,r,R=None):  # ellipsoid, distance close enough
    q=[P[i]-c[i] for i in range(3)]
    if R is not None:R=np.array(R);q=[sum(R[j][i]*q[j] for j in range(3)) for i in range(3)]
    k=L2(*[q[i]/r[i] for i in range(3)]);k2=L2(*[q[i]/r[i]**2 for i in range(3)])+1e-9;return k*(k-1)/k2
def mc(f,lo,hi,h):  # -> verts, faces, looking outwards
    lo=np.array(lo,float);n=np.ceil((np.array(hi)-lo)/h).astype(int)+1;ax=[lo[i]+np.arange(n[i])*h for i in range(3)];D=np.empty(n,np.float32)
    for a in range(0,n[0],24):  # in slices, so that memory stays small
        G=np.meshgrid(ax[0][a:a+24],ax[1],ax[2],indexing='ij');D[a:a+24]=f(G)
    v,t=mcubes.marching_cubes(D,0);v=v*h+lo;p=v[t]-v.mean(0);g=(p[:,0]*np.cross(p[:,1],p[:,2])).sum()  # volume: positive when it looks outwards
    return v,(t if g>0 else t[:,::-1]).astype(int)
def grad(f,v,e=.004):  # directions from the shape itself: smooth even on few triangles
    g=np.stack([f([v[:,j]+(e if j==i else 0) for j in range(3)])-f([v[:,j]-(e if j==i else 0) for j in range(3)]) for i in range(3)],1);return g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-9)
def _me(v,f):
    me=bpy.data.meshes.new('x');me.from_pydata([tuple(p) for p in v],[],[tuple(int(i) for i in t) for t in f]);return me
def _run(me,mods):
    ob=bpy.data.objects.new('x',me);sc.collection.objects.link(ob)
    for ty,kw in mods:
        m=ob.modifiers.new('m',ty)
        for k,a in kw.items():setattr(m,k,a)
    e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();e.calc_loop_triangles();v=np.empty(len(e.vertices)*3);e.vertices.foreach_get('co',v);t=np.empty(len(e.loop_triangles)*3,int);e.loop_triangles.foreach_get('vertices',t);n=np.empty(len(e.vertices)*3);e.vertices.foreach_get('normal',n)
    r=v.reshape(-1,3).copy(),t.reshape(-1,3).copy(),n.reshape(-1,3).copy();bpy.data.objects.remove(ob);return r
def deci(v,f,n):
    if len(f)<=n:return v,f
    return _run(_me(v,f),[('DECIMATE',dict(ratio=n/len(f)))])[:2]
def vnorm(v,f):
    n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);o=np.zeros_like(v)
    for i in range(3):np.add.at(o,f[:,i],n)
    return o/(np.linalg.norm(o,axis=1,keepdims=True)+1e-12)
def cutline(v,f,g):  # cuts the triangles along g=0 -> v, faces where g<0, faces where g>0
    v=list(map(tuple,v));g=list(g);ed={};A=[];B=[]
    def mid(i,j):
        k=(min(i,j),max(i,j))
        if k not in ed:t=g[i]/(g[i]-g[j]);p=tuple(v[i][q]+(v[j][q]-v[i][q])*t for q in range(3));ed[k]=len(v);v.append(p);g.append(0.)
        return ed[k]
    for t in f:
        s=[g[i]<0 for i in t]
        if all(s):A.append(tuple(t));continue
        if not any(s):B.append(tuple(t));continue
        k=next(i for i in range(3) if s[i]!=s[(i+1)%3] and s[i]!=s[(i+2)%3]);a,b,c=t[k],t[(k+1)%3],t[(k+2)%3];p,q=mid(a,b),mid(a,c);X,Y=(A,B) if s[k] else (B,A);X.append((a,p,q));Y+=[(p,b,c),(p,c,q)]
    return np.array(v),np.array(A,int).reshape(-1,3),np.array(B,int).reshape(-1,3)
def put(b,m,v,f,n,col,uv=None,X=None,nrm=None):  # col: n x 3 tints. X: 4x4 place
    f=np.asarray(f)
    if not len(f):return
    u,ix=np.unique(f.ravel(),return_inverse=True);v=v[u];n=n[u];col=np.clip(col[u],0,2) if hasattr(col,'shape') and col.ndim==2 else np.tile(np.array(col,float),(len(u),1));f=ix.reshape(-1,3);uv=uv[u] if uv is not None else None
    if uv is None:uv=np.stack([v[:,0]*.8+v[:,1]*.8,v[:,2]],1)
    if X is not None:b.X=X
    o=len(b.p[m][0]) if m in b.p else 0;t0=b.tint;b.add(m,[V(p) for p in v],[tuple(int(i) for i in t) for t in f],[tuple(q) for q in uv],True,[V(q) for q in n]);b.t[m][o:]=[tuple(c) for c in col];b.X=None;b.tint=t0
def wrapuv(v,axis_y=0.,r=.25,x0=0.):  # round the upright axis, seam at the back: corner pairs over the seam are kept apart by the caller
    a=np.arctan2(v[:,0]-x0,-(v[:,1]-axis_y));return np.stack([a*r,v[:,2]],1)
class N3:  # cheap smooth noise in space
    def __init__(s,seed=1):s.R=np.random.default_rng(seed)
    def __call__(s,P,sc,oct=1):
        o=0
        for k in range(oct):
            for i in range(5):d=s.R2(k*10+i);o=o+np.sin((P[0]*d[0]+P[1]*d[1]+P[2]*d[2])*6.283/sc*2**k+d[3])/(5*1.7**k)
        return o*1.6
    def R2(s,i):
        r=np.random.default_rng(i*77+5);d=r.normal(size=3);d=d/np.linalg.norm(d)*r.uniform(.6,1.4);return [*d,r.uniform(0,6.28)]
