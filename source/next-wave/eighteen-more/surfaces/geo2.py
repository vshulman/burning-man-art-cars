# flat drawings (shapely) to meshes, for the 2022 to 2024 pieces
from nwlib import *
import shapely,shapely.geometry as sg_,shapely.ops as so_
from shapely.geometry import Polygon,LineString,Point,MultiPolygon,box
from shapely.affinity import affine_transform
def polys(g):
    if g.is_empty:return []
    if g.geom_type=='Polygon':return [g]
    return [p for q in getattr(g,'geoms',[]) for p in polys(q)]
def tri(P):  # triangles of a polygon with holes, counter-clockwise
    o=[]
    for t in shapely.constrained_delaunay_triangles(P).geoms:
        c=list(t.exterior.coords)[:3];a=(c[1][0]-c[0][0])*(c[2][1]-c[0][1])-(c[1][1]-c[0][1])*(c[2][0]-c[0][0]);o.append(c if a>0 else c[::-1])
    return o
def dens(ring,st):  # more points along long edges
    c=list(ring.coords);o=[]
    for a,b in zip(c,c[1:]):
        n=max(1,int(math.dist(a,b)/st))
        for i in range(n):o.append((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n))
    return o
class F2:  # a flat frame: o + x*u + y*v, n towards the viewer
    def __init__(s,o,x,y):s.o,s.x,s.y=V(o),V(x).normalized(),V(y).normalized();s.n=s.x.cross(s.y)
    def __call__(s,p,h=0):return s.o+s.x*p[0]+s.y*p[1]+s.n*h
def face(b,m,f,P,h=0,back=False,uvs=1,st=0):  # flat sheet
    for p in polys(P):
        if st:p=Polygon(dens(p.exterior,st),[dens(r,st) for r in p.interiors])
        T=tri(p);ix={};vs=[];fs=[]
        for t in T:
            q=[]
            for c in t:
                k=(round(c[0],5),round(c[1],5))
                if k not in ix:ix[k]=len(vs);vs.append(c)
                q.append(ix[k])
            fs.append(tuple(q[::-1] if back else q))
        b.add(m,[f(c,h) for c in vs],fs,[(c[0]*uvs,c[1]*uvs) for c in vs],False)
def walls(b,m,f,P,h0,h1,st=.25,smooth=True):  # the sides of a plate, from height h0 (behind) to h1
    for p in polys(P):
        for ri_,r in enumerate([p.exterior]+list(p.interiors)):
            c=dens(r,st);ccw=r.is_ccw;out=ri_==0
            if ccw!=out:c=c[::-1]
            n=len(c);L=[0]
            for i in range(n):L.append(L[-1]+math.dist(c[i],c[(i+1)%n]))
            # split at sharp corners so that the shading stays crisp there
            vs=[];uv=[];fs=[]
            def ang(i):
                a,p_,q=c[i-1],c[i%n],c[(i+1)%n];u=math.atan2(p_[1]-a[1],p_[0]-a[0]);w=math.atan2(q[1]-p_[1],q[0]-p_[0]);return abs((w-u+pi)%(2*pi)-pi)
            last=None
            for i in range(n):
                j=(i+1)%n
                if last is None or ang(i)>.6:vs+=[f(c[i],h0),f(c[i],h1)];uv+=[(L[i],h0),(L[i],h1)];last=len(vs)-2
                vs+=[f(c[j],h0),f(c[j],h1)];uv+=[(L[i+1],h0),(L[i+1],h1)];k=len(vs)-2;fs.append((last,k,k+1,last+1));last=k
            b.add(m,vs,fs,uv,smooth)
