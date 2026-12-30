# the three HYBYCOZO shapes: faces as (centre, normal, u, v, radius, pattern), standing on a face. SH gives them about their middle, and how high the middle is
import numpy as np,itertools
R9=9.0;ph=(1+5**.5)/2
def hull(vs,k):  # faces of a convex solid with equal corners
    from scipy.spatial import ConvexHull
    h=ConvexHull(vs);F={}
    for e in h.equations:F.setdefault(tuple(np.round(e,4)),None)
    return[(np.array(e[:3])/np.linalg.norm(e[:3]),[i for i,v in enumerate(vs) if abs(v@np.array(e[:3])+e[3])<1e-3]) for e in F]
def SH(name):
    if name=='trunc':vs=np.array(sorted({p for a in itertools.product((-1,1),(-2,2)) for p in itertools.permutations((0,a[0],a[1]))}),float);H=2.15;down=np.array((0,0,-1.))
    if name=='dodeca':vs=np.array([p for p in itertools.product((-1,1),repeat=3)]+[q for a in(-1,1) for c in(-1,1) for q in((0,a/ph,c*ph),(a/ph,c*ph,0),(c*ph,0,a/ph))],float);H=2.15;down=None
    if name=='icosa':vs=np.array([q for a in(-1,1) for c in(-1,1) for q in((0,a,c*ph),(a,c*ph,0),(c*ph,0,a))],float);H=2.25;down=None
    F=hull(vs,0)
    if down is None:down=F[0][0]
    z=-down;x=np.cross((.3,.9,.1),z);x/=np.linalg.norm(x);y=np.cross(z,x);M=np.array((x,y,z));vs=vs@M.T;F=[(M@n,i) for n,i in F]
    if name!='trunc':  # a corner of the bottom face towards the viewer
        f=min(F,key=lambda f:f[0][2]);q=vs[f[1][0]];a=np.arctan2(q[1],q[0])+np.pi/2;c,s=np.cos(-a),np.sin(-a);R=np.array(((c,-s,0),(s,c,0),(0,0,1)));vs=vs@R.T;F=[(R@n,i) for n,i in F]
    else:c=s=.5**.5;R=np.array(((c,-s,0),(s,c,0),(0,0,1)));vs=vs@R.T;F=[(R@n,i) for n,i in F]
    k=H/2/abs(vs[:,2]).max();vs=vs*k;out=[]
    for n,i in F:
        c=vs[i].mean(0);v=vs[i[0]]-c;r=np.linalg.norm(v);v/=r;u=np.cross(v,n);out.append((c,n,u,v,r,{6:'hex',4:'sq',5:'pent',3:'tri'}[len(i)]))
    return out,H/2
