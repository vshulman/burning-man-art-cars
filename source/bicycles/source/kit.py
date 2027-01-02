# small building kit shared by the later cars
from lib2 import *
import pickle
from scipy.interpolate import PchipInterpolator
it=np.interp
def lerp(a,b,t): return a+(b-a)*t
def mir(p,s): return V((p[0],p[1]*s,p[2]))
class H(B2):
    def sh(s,m,P,ref,sides=(1,),uv=None,smooth=True,mask=None,close_v=False): # a sheet facing away from ref
        for sd in sides:
            Q=[[mir(p,sd) for p in r] for r in P]; t=0; R=mir(ref,sd)
            for i in range(0,len(Q)-1,max(1,len(Q)//9)):
                for j in range(0,len(Q[0])-1,max(1,len(Q[0])//9)):
                    a,b,d=Q[i][j],Q[i+1][j],Q[i][j+1]; t+=(b-a).cross(d-a).dot((a+b+d)/3-R)
            s.grid(m,Q,uv,flip=t<0,smooth=smooth,mask=mask,close_v=close_v)
    def rod(s,pts,r,sides=(1,),m='nauhull',n=6,closed=False,uvs=1):
        for sd in sides: s.tube(m,[mir(p,sd) for p in pts],r,n,closed=closed,uvs=uvs)
    def fan(s,m,pts,ref=None,uv=None,k=1.,two=False):
        p=[V(q) for q in pts]; c=sum(p,V())/len(p); n=V()
        for a,b in zip(p,p[1:]+p[:1]): n+=(a-c).cross(b-c)
        n.normalize(); f=tuple(range(len(p)))
        if ref is not None and n.dot(c-V(ref))<0: f=f[::-1]
        if uv is None: u=(p[1]-p[0]).normalized(); w=n.cross(u); uv=[((q-p[0]).dot(u)*k,(q-p[0]).dot(w)*k) for q in p]
        s.add(m,p,[f]+([f[::-1]] if two else []),uv,smooth=False)
    def bar(s,a,b,w,h=None,m='nauhull',up=(0,0,1),bev=.004): # square bar from a to b
        a,b=V(a),V(b); d=(b-a); L=d.length; d.normalize(); u=V(up); y=u.cross(d); y=(V((0,1,0)) if y.length<1e-3 else y).normalized(); z=d.cross(y); s.box(m,(a+b)/2,(L,w,h or w),Matrix((d,y,z)).transposed(),bev)
    def bars(s,a,b,w,h=None,m='nauhull',up=(0,0,1),bev=.004): [s.bar(mir(a,q),mir(b,q),w,h,m,up,bev) for q in(1,-1)]
def ribbon(b,P,w,t=.045,m='steel'): # flat steel cut to a curve in a plane x = const: half width w along it, t thick
    P=[V(p) for p in P]; n=len(P); w=[float(it(i/(n-1),np.linspace(0,1,len(w)),w)) for i in range(n)]; vs=[]
    for i,p in enumerate(P):
        T_=(P[min(n-1,i+1)]-P[max(0,i-1)]); T_=V((0,T_.y,T_.z)).normalized(); q=V((0,-T_.z,T_.y)); vs+=[p+V((t/2,0,0))+q*w[i],p+V((t/2,0,0))-q*w[i],p-V((t/2,0,0))-q*w[i],p-V((t/2,0,0))+q*w[i]]
    f=[(4*i+k,4*i+(k+1)%4,4*i+4+(k+1)%4,4*i+4+k) for i in range(n-1) for k in range(4)]
    a,b_,c,d=[vs[k] for k in f[0]]; 
    if (b_-a).cross(d-a).dot((a+c)/2-(P[0]+P[1])/2)<0: f=[q[::-1] for q in f]
    b.add(m,vs,f,[(v.y*3,v.z*3) for v in vs],smooth=False)
def holed(b,poly,c,r,t=.034,n=22,m='steel'): # plate with a round hole
    c=V(c); po=[V(p)-c for p in poly]; ang_=sorted([2*pi*i/n for i in range(n)]+[math.atan2(p.z,p.y)%(2*pi) for p in po]); O=[]
    for a in ang_:
        d=(math.cos(a),math.sin(a)); best=9
        for p,q in zip(po,po[1:]+po[:1]):
            ey,ez=q.y-p.y,q.z-p.z; det=d[0]*-ez+ey*d[1]
            if abs(det)<1e-9: continue
            k=(p.y*-ez+ey*p.z)/det; mm=(d[0]*p.z-d[1]*p.y)/det
            if k>0 and -1e-6<=mm<=1+1e-6: best=min(best,k)
        O.append((best*d[0],best*d[1],d))
    O.append(O[0])
    for q in(-t/2,t/2): b.sh(m,[[c+V((q,u*(r/math.hypot(u,v) if math.hypot(u,v)>r else 1),v*(r/math.hypot(u,v) if math.hypot(u,v)>r else 1))),c+V((q,u,v))] for u,v,_ in O],c+V((-q*300,0,0)),smooth=False)
    Q=[[c+V((q,r*d[0],r*d[1])) for q in(-t/2,t/2)] for _,_,d in O]; b.sh(m,Q,c); b.sh(m,[x[::-1] for x in Q],c) if 0 else None
