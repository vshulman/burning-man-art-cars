# Zarvan: cuts the painted flowers to the steel facets (left half). Output: triangles with a paint number, for the close version and the near one
import cv2,numpy as np,shapely,sys
from shapely.geometry import Polygon,MultiPolygon
from shapely.strtree import STRtree
from zvmesh import *
q=np.load('/root/work/zv/seg.npz');fi=q['fi'].astype('int32');kinds=q['kinds'];NS=int(q['ns']);X0,Y0,Z=2995,1400,.5;cp=np.array(D['cam']['49'][4:])
P2=lambda p:(proj('49',p)-[X0,Y0])*Z
def polys(g):
    if g.is_empty:return []
    return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>0]
def cells(tol,w,merge):
    out=[];bg=(kinds[fi]==1).astype('uint8');L=[(bg,1)]
    if merge:L+=[((kinds[fi]==k).astype('uint8'),k) for k in range(2,12)]
    else:L+=[((fi==i).astype('uint8'),kinds[i],i) for i in np.unique(fi) if kinds[i]>1]
    w0,t0=w,tol
    for m,k,*i_ in L:
        w,tol=(1.1,.7) if i_ and i_[0]>=NS else (w0,t0)
        ys,xs=np.nonzero(m)
        if not len(ys):continue
        y0,x0=max(0,ys.min()-2),max(0,xs.min()-2);c,h=cv2.findContours(cv2.copyMakeBorder(m[y0:ys.max()+3,x0:xs.max()+3],1,1,1,1,0),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
        if h is None:continue
        for i,a in enumerate(c):
            if h[0][i][3]!=-1 or len(a)<8:continue
            ho=[];j=h[0][i][2]
            while j!=-1:
                if len(c[j])>=8:ho.append(c[j][:,0]+[x0-1,y0-1])
                j=h[0][j][0]
            def sm(r):
                r=r.astype(float);n=len(r);s=2 if n>30 else 1;K=np.array([1,2,3,2,1.])/9
                return np.stack([np.convolve(np.r_[r[-2:,d],r[:,d],r[:2,d]],K,'valid') for d in (0,1)],1) if s>1 else r
            p=Polygon(sm(a[:,0]+[x0-1,y0-1]),[sm(x) for x in ho]).buffer(0).buffer(-w if k!=1 or w>0 else 0).simplify(tol)
            for p in polys(p.buffer(0)):
                if p.area>(12 if not merge else 130):out.append((p,int(k)))
    return out
def cut(tri2,tree,cs,line):
    T=Polygon(tri2)
    if not T.is_valid or T.area<1e-9:return []
    r=[];rest=T
    for i in tree.query(T):
        p,k=cs[i];g=p.intersection(T)
        if g.is_empty:continue
        for a in polys(g):r.append((a,k))
    u=shapely.union_all([a for a,_ in r]) if r else None
    rest=T.difference(u) if u is not None else T
    if line!=0:
        for a in polys(rest):r.append((a,line))
        return r
    wide=rest.buffer(-WL).buffer(WL*1.02,join_style=2).intersection(rest)          # wider than a drawn line: bare paint
    for a in polys(wide):r.append((a,1))
    for a in polys(rest.difference(wide)):r.append((a,0))
    return r
def tess(a):return [np.array(t.exterior.coords)[:3] for t in shapely.constrained_delaunay_triangles(a).geoms]
def lift(P,tri2,uv):   # projective: solve barycentric on the picture, then correct for depth
    A=np.vstack([np.array(tri2).T,np.ones(3)]);b=np.linalg.solve(A,np.vstack([uv.T,np.ones(len(uv))]))
    return b
WL=7.
def run(tol,w,merge):
    global WL;WL=7.
    cs=cells(tol,w,merge);tree=STRtree([c[0] for c in cs]);line=0 if not merge else 1;V3=[];K=[];F=[];front=[]
    for fi_,t in enumerate(BODY):
        P=np.array([V[n] for n in t]);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);c=P.mean(0)-cp;co=-(n@c)/np.linalg.norm(c)
        if co<.14:front.append((fi_,P));continue
        p2=P2(P);dep=(P-cp)@R_(*D['cam']['49'][:3])[2]
        for a,k in cut(p2,tree,cs,line):
            for tr in tess(a):
                b=lift(P,p2,tr)/dep[:,None];b/=b.sum(0);V3.append((b.T@P));K.append(k);F.append(fi_)
    # facets the camera did not see: the same flowers as at the front, head: the chest medallion larger (as in the one photo from behind)
    A3=np.array(V3);front2=[]
    E=[[],[]]
    for nm,mp in ((0,lambda v:v[:,[0,2]]),(1,lambda v:np.stack([v[:,0]/1.05,(v[:,2]-.80)/1.1+3.78],1))):
        by={}
        for v,k in zip(A3,K):
            if v[:,1].mean()>.3 or (nm==1 and v[:,2].mean()>1.9) or (nm==0 and v[:,2].mean()>2.7):continue
            q_=Polygon(mp(v))
            if q_.area>1e-8:by.setdefault(k,[]).append(q_)
        cc=[]
        for k,l in by.items():
            if k==line:continue
            for p in polys(shapely.union_all(l,grid_size=1e-4).simplify(.0015 if not merge else   .010)):cc.append((p,k))
        E[nm]=(STRtree([c[0] for c in cc]),cc)
    WL=.014
    for fi_,P in front:
        z=P[:,2].mean();y=P[:,1].mean();p2=P[:,[0,2]];n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n)
        side=abs(n[1])<.25
        tr_,cc=E[1 if z>2.75 else 0]
        for a,k in ([(Polygon(p2),1)] if side else cut(p2,tr_,cc,1 if not len(cc) else line)):
            for tr in tess(a):
                b=lift(P,p2,tr);V3.append(b.T@P);K.append(k);F.append(fi_)
    return np.array(V3),np.array(K),np.array(F)
if __name__=='__main__':
    for nm,a in (('hq',(1.0,2.0,0)),('near',(6.0,0,1))):
        v,k,f=run(*a)
        # right winding
        for i,t in enumerate(BODY):
            P=np.array([V[n] for n in t]);n=np.cross(P[1]-P[0],P[2]-P[0]);m=f==i
            if m.any():
                w=(np.cross(v[m][:,1]-v[m][:,0],v[m][:,2]-v[m][:,0])@n)<0;x=v[m];x[w]=x[w][:,::-1];v[m]=x
        print(nm,len(v),np.bincount(k,minlength=12));np.savez_compressed(f'/root/work/zv/paint_{nm}.npz',v=v.astype('float32'),k=k.astype('uint8'),f=f)
