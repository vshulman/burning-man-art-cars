# helpers shared by the six classics: cut plates with holes, chains, bolts, per-corner colours, rock slabs
from nwlib import *
import numpy as np, mapbox_earcut as ec
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
from mathutils import noise as mnoise
def frame(O,X,Y):  # returns f(x,y,z) in world from a plane with origin O
    O=V(O);X=V(X).normalized();Y=V(Y);Y=(Y-X*Y.dot(X)).normalized();Z=X.cross(Y);return lambda x,y,z=0:O+X*x+Y*y+Z*z
class C6(K):
    def paintlast(s,m,n,cols):  # colours as seen for the last n corners added in material m
        q=s.t[m];k=MEAN[m];q[-n:]=[tuple(min(2,c/k_) for c,k_ in zip(col,k)) for col in cols]
    def cgrid(s,m,P,uv,cols,**k):
        s.grid(m,P,uv,**k);s.paintlast(m,len(P)*len(P[0]),[c for r in cols for c in r])
    def plate(s,m,poly,f,t,back=True,rim=True,uvk=1,col=None):  # poly: shapely polygon(s) in the plane of f, thickness t centred
        G=poly.geoms if hasattr(poly,'geoms') else [poly]
        for p in G:
            if p.is_empty or p.area<1e-6 or not hasattr(p,'exterior'):continue
            from shapely.geometry.polygon import orient;p=orient(p,1.)
            R=[np.array(p.exterior.coords)[:-1]]+[np.array(h.coords)[:-1] for h in p.interiors];vs=np.concatenate(R);I=ec.triangulate_float64(vs,np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1,3)
            a,b,c=vs[I[:,0]],vs[I[:,1]],vs[I[:,2]];fl=((b-a)[:,0]*(c-a)[:,1]-(b-a)[:,1]*(c-a)[:,0])<0;I[fl]=I[fl][:,::-1]
            uv=[(x*uvk+.37,y*uvk+.11) for x,y in vs]
            s.add(m,[f(x,y,t/2) for x,y in vs],[tuple(i) for i in I],uv,False)
            if back:s.add(m,[f(x,y,-t/2) for x,y in vs],[tuple(i[::-1]) for i in I],uv,False)
            if rim:
                for r in R:
                    n=len(r);l=0;Vt=[];U=[];F=[]
                    for i in range(n+1):
                        x,y=r[i%n]
                        if i:l+=math.hypot(x-r[i-1][0],y-r[i-1][1])
                        Vt+=[f(x,y,t/2),f(x,y,-t/2)];U+=[(l*uvk,.0),(l*uvk,t*uvk)]
                        if i:F.append((2*i-2,2*i-1,2*i+1,2*i))
                    s.add(m,Vt,F,U,False)
    def pipe(s,m,pts,r,n=12,cap=False):  # tube whose picture is not stretched round it
        pts=[V(p) for p in pts];rs=r if hasattr(r,'__len__') else [r]*len(pts);up=None;P=[];U=[];l=0;k=len(pts);o=random.random()*5
        for i,p in enumerate(pts):
            t=(pts[min(i+1,k-1)]-pts[max(i-1,0)]).normalized()
            if up is None:up=t.orthogonal().normalized()
            up=(up-t*up.dot(t)).normalized();sd=t.cross(up)
            if i:l+=(p-pts[i-1]).length
            P.append([p+(up*math.cos(2*pi*j/n)+sd*math.sin(2*pi*j/n))*rs[i] for j in range(n+1)]);U.append([(l+o,j/n*2*pi*max(rs)+o) for j in range(n+1)])
        s.grid(m,P,U,flip=True)
        if cap and not FARL:
            c=P[0][:-1];s.add(m,c,[tuple(reversed(range(n)))],[(j*.03,0) for j in range(n)],False);c=P[-1][:-1];s.add(m,c,[tuple(range(n))],[(j*.03,0) for j in range(n)],False)
    def bolt(s,m,p,n,r=.02,h=.016,sides=6,stud=0):
        if FARL:return
        n=V(n).normalized();u=n.orthogonal().normalized();w=n.cross(u);p=V(p);c=[(u*math.cos(2*pi*j/sides)+w*math.sin(2*pi*j/sides))*r for j in range(sides)]
        v=[p+q for q in c]+[p+q+n*h for q in c];s.add(m,v,[(j,(j+1)%sides,sides+(j+1)%sides,sides+j) for j in range(sides)]+[tuple(range(sides,2*sides))],None,False)
        if stud:B.tube(s,m,[p,p+n*(h+stud)],r*.55,pick(8,5,3),cap=True)
    def chain(s,m,a,b,link=.13,r=.011,w=.042):
        a,b=V(a),V(b);d=b-a;L=d.length;d.normalize()
        if FARL:
            B.tube(s,m,[a,b],.028,3,cap=False);return
        pitch=link-2*r*1.05;n=max(1,round(L/pitch));pitch=L/n;u=d.orthogonal().normalized();x=d.cross(u);k=pick(12,6,0);q=pick(6,3,3)
        for i in range(n):
            c=a+d*(i+.5)*pitch;y=u if i%2 else x;h=link/2-w/2-r;P=[]
            for j in range(k):
                t=2*pi*(j+.5)/k;P.append(c+y*math.cos(t)*w*.62+d*(math.sin(t)*w*.62+(h if math.sin(t)>0 else -h)))
            B.tube(s,m,P,r,q,closed=True)
def fbm(p,sc,o=4):return mnoise.fractal(V(p)*sc,.9,2.1,o)
def rock(b,m,f,L,w0,w1,th,pitch,groove=.012,seed=0,col=(.5,.47,.42),stain=.0,amp=1.,gtop=1.,gbot=1.,under=.52):
    rng=random.Random(seed*17+3)
    """split granite block with saw lines across it. f(s,t,n): place of a point s along, t across, n up"""
    o=V((seed*7.3,seed*3.1,seed*1.7));W=lambda s:w0+(w1-w0)*s/L
    ng=int(L/pitch);off=(L-ng*pitch)/2+pitch*.3;S=[];gs=[];x_=rng.uniform(.05,.20)
    while x_<L-.05:gs.append(x_);x_+=pitch*rng.choice((.72,.85,1.,1.,1.18,1.45,1.9))+rng.uniform(-.015,.015)
    ng=len(gs);ST_=[rng.uniform(-1,1) for _ in range(ng+1)];FD=[rng.choice((.25,.5,1.,1.,1.1)) for _ in gs]
    if HQ:
        S=[0]
        for i,g in enumerate(gs):S+=[g-.016,g-.004,g+.004,g+.016];nx=gs[i+1] if i+1<ng else L;S+=[g+(nx-g)*.36,g+(nx-g)*.68]
        S.append(L)
    elif NEAR:
        S=[0]
        for g in gs:S+=[g-.014,g,g+.014]
        S.append(L)
    else:S=[0,L]
    S=sorted(x for x in S if 0<=x<=L);nt=pick(22,5,1);nh=pick(5,2,1);hw=lambda s:W(s)/2
    def gr(s,n=1,sd=0):
        i=min(range(len(gs)),key=lambda i:abs(s-gs[i]));d=abs(s-gs[i]);k=FD[i]*(gtop if n>0 else gbot)*(1-sd)+1.25*sd
        return k*(max(0,1-max(0,d-.0045)/.0112) if HQ else max(0,1-d/.0135))
    BR=[(rng.uniform(-1.6,-.7),rng.uniform(.7,1.6)) if rng.random()<.6 else ((-2,rng.uniform(-.2,.6)) if rng.random()<.5 else (rng.uniform(-.6,.2),2)) for _ in gs]
    def bore(s,t):  # underneath: half of every drill hole is still there, straight and pale, some only part of the way
        i=min(range(len(gs)),key=lambda i:abs(s-gs[i]));d=abs(s-gs[i]);w=.0285;a,c=BR[i];k=min(1,max(0,min(t-a,c-t)*7))
        return k*(max(0,1-(d/w)**2)**.5 if d<w else 0),k
    def strip(s):  # height of the split face: every strip sits a little higher or lower and slopes its own way
        i=sum(g<s for g in gs);a=gs[i-1] if i else 0;c=gs[i] if i<ng else L;t=(s-a)/max(.01,c-a);return ST_[i]*.007+(ST_[i]*.5+.35)*(t-.5)*.020
    def P(s,t,n):  # t,n in -1..1
        x,y,z=s,t*hw(s),n*th/2;p=V((x,y,z))
        if FARL:return f(x,y,z)
        e=V((((x/L*2-1))**15,t**13,n**13));e=e.normalized() if e.length>1e-6 else V((0,0,0))
        side=min(1,abs(t)**13+abs(x/L*2-1)**15);big=mnoise.noise(p*.62+o*1.3);q_=p*1.0;r1=fbm(p+o,1.4,3);r2=fbm(p+o*2,4.6,4);rg=abs(mnoise.noise(p*2.1+o*2.2))
        h=(big*.050+r1*.028+r2*.020-rg*.022)*amp+(r1*.045+r2*.030-.02)*side*amp
        if abs(t)<.999 and side<.5:h+=strip(s)*(gtop if n>0 else gbot)
        g=gr(s,n,1 if side>.5 else 0)*groove if n>0 or side>.5 or not HQ else bore(s,t)[0]*.006
        if n<0 and side<.5:h*=.55
        # chipped edges
        ed=max(0,abs(t)-.86)/.14*max(0,abs(n)-.5)/.5;h-=ed*(.012+.10*max(0,mnoise.noise(p*1.9+o)+.05)+.03*max(0,mnoise.noise(p*6.1+o)))*amp
        q=p+e*(h-g);return f(q.x,q.y,q.z)
    def co(s,t,n,out,on=0):
        p=V((s,t*hw(s),n*th/2));v=(1+.10*fbm(p+o,1.1,3)+.05*fbm(p+o,7,2)) if out<0 else .93+.30*max(-.6,fbm(p+o,.9,4))+.14*fbm(p+o,4.5,3);g=min(1.2,gr(s,n,1 if out==0 else 0)) if not FARL and not(out<0 and HQ) else 0;v*=1-.24*g;v*=under if out<0 else 1
        c=[x*v for x in col]
        if out<0 and stain:  # split grey stone, with a breath of rust here and there
            k=max(0,min(1,(fbm(p*1+o*5,1.1,3)-.10)*2.6))*stain*.55;c=[a*(1-k)+b_*k for a,b_ in zip(c,(.30,.215,.14))]
            if on:q=.80+.35*fbm(p+o*3,3,2);c=[a*(1-q*.8)+b_*q*.8 for a,b_ in zip(c,(.70,.665,.59))]
        if out>=0 and not FARL:  # buff dust that lies in the hollows, grey where feet and hands rubbed it clean, rusty runs
            k=min(.6,max(0,(fbm(p+o*2,1.7,3)+.02)*1.9));c=[a*(1-k)+b_*k for a,b_ in zip(c,(.50,.425,.32))]
            k=min(.45,max(0,(fbm(V((p.x*.9,p.y*6,p.z))+o*4,1,3)-.22)*2.2));c=[a*(1-k)+b_*k for a,b_ in zip(c,(.34,.235,.15))]
        return tuple(max(.02,x) for x in c)
    T=[-1+2*i/nt for i in range(nt+1)];H=[-1+2*i/nh for i in range(nh+1)]
    if FARL:SG=[S]
    else:  # every face between two saw lines is its own sheet, so its edges stay sharp
        e=.006 if HQ else 0;cut=[];SG=[];cur=[]
        for x in S:
            d=min((x-g for g in gs),key=abs)
            cur.append(x)
            if HQ and abs(abs(d)-.016)<1e-4 or NEAR and abs(abs(d)-.014)<1e-4:SG.append(cur);cur=[x]
        SG.append(cur);SG=[q for q in SG if len(q)>1]
    for S in SG:
        b.cgrid(m,[[P(s,t,1) for t in T] for s in S],[[(s,t*hw(s)+seed) for t in T] for s in S],[[co(s,t,1,1) for t in T] for s in S])
        if not HQ:b.cgrid(m,[[P(s,t,-1) for t in T] for s in S],[[(s,t*hw(s)+seed+.4) for t in T] for s in S],[[co(s,t,-1,-1) for t in T] for s in S],flip=True)
        for q in(-1,1):b.cgrid(m,[[P(s,q,n) for n in H] for s in S],[[(s,n*th/2+seed*.3+q) for n in H] for s in S],[[co(s,q,n,0) for n in H] for s in S],flip=q>0)
    if HQ:  # underneath every half drill hole is a sheet of its own, so its edges stay sharp when the mesh is thinned
        def low(S,T_,on):b.cgrid(m,[[P(s,t,-1) for t in T_] for s in S],[[(s,t*hw(s)+seed+.4) for t in T_] for s in S],[[co(s,t,-1,-1,on) for t in T_] for s in S],flip=True)
        w=.0285;last=0
        for i,g in enumerate(gs):
            if g-w>last+.004:low([last+(g-w-last)*k/4 for k in range(5)],T,0)
            a,c=max(-1,BR[i][0]),min(1,BR[i][1]);SS=[max(0,min(L,g+x*w)) for x in(-1,-.55,0,.55,1)]
            for x0,x1,on in((-1,a,0),(a,c,1),(c,1,0)):
                if x1-x0>.02:k=max(2,int((x1-x0)*11));low(SS,[x0+(x1-x0)*j/k for j in range(k+1)],on)
            last=min(L,g+w)
        if L-last>.004:low([last+(L-last)*k/3 for k in range(4)],T,0)
    for q,x in((-1,0),(1,L)):b.cgrid(m,[[P(x,t,n) for n in H] for t in T],[[(t*hw(x)+seed,n*th/2+q) for n in H] for t in T],[[co(x,t,n,0) for n in H] for t in T],flip=q<0)
_bx=A.bx
def bx_(s,m,c,sz,R=None,tint=None):
    if R is not None and R.determinant()<0:R=Matrix([[-r[0],r[1],r[2]] for r in R])
    _bx(s,m,c,sz,R,tint)
C6.bx=bx_
_save=save
def save(name,*p):
    import json;json.dump(MEAN,open('out/mean.json','w'));_save(name,*p)
# ---- solids described by distance: convex hulls with soft edges, joined, cut into triangles with marching cubes
def hull(P,mir=True,k=.05,off=0):
    from scipy.spatial import ConvexHull
    P=np.array(P,float);P=np.concatenate([P,P*[1,-1,1]]) if mir else P;E=np.unique(np.round(ConvexHull(P).equations,4),axis=0)
    lo,hi=P.min(0)-.4,P.max(0)+.4
    def f(x):
        o=np.full(len(x),9.,np.float32);m=((x>lo)&(x<hi)).all(1);d=x[m]@E[:,:3].T+E[:,3];mx=d.max(1);o[m]=mx+k*np.log(np.exp((d-mx[:,None])/k).sum(1))-off-k*.55;return o
    return f
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def mcubes_(F,lo,hi,h):
    import mcubes
    n=[int((b-a)/h)+2 for a,b in zip(lo,hi)];ax=[np.linspace(a,a+h*(m-1),m) for a,m in zip(lo,n)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1).reshape(-1,3);D=np.concatenate([F(G[i:i+400000]) for i in range(0,len(G),400000)]).reshape(n);v,t=mcubes.marching_cubes(D,0.);v=v*h+np.array(lo);e=h*.35;g=np.stack([F(v+d)-F(v-d) for d in np.eye(3)*e],1);g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9
    a,b_,c=v[t[:,0]],v[t[:,1]],v[t[:,2]];fn=np.cross(b_-a,c-a)
    if (fn*g[t[:,0]]).sum()<0:t=t[:,::-1]
    return v,t,g
def addmesh(b,m,v,t,g,cols,uvr=1.):  # picture laid on from the side each triangle looks at
    fn=g[t].mean(1);ax=np.abs(fn).argmax(1)
    for a in range(3):
        for sg in(-1,1):
            q=t[(ax==a)&(fn[:,a]*sg>0)]
            if not len(q):continue
            u,i=np.unique(q,return_inverse=True);i=i.reshape(-1,3);o=[k for k in range(3) if k!=a];P=v[u];uv=P[:,o]*[sg if a!=1 else -sg,1]
            n0=len(b.p.get(m,[[]])[0]);b.add(m,P.tolist(),[tuple(x) for x in i.tolist()],uv.tolist());b.paintlast(m,len(P),cols[u].tolist());b.__dict__.setdefault('gn',{}).setdefault(m,[]).append((n0,g[u]))
def setnormals(ob,parts):  # smooth across the seams between the pictures
    me=ob.data;n=np.zeros((len(me.vertices),3),np.float32);me.vertices.foreach_get('normal',n.ravel()) if 0 else None
    N=[tuple(v.normal) for v in me.vertices];N=np.array(N)
    for o,g in parts:N[o:o+len(g)]=g
    me.normals_split_custom_set_from_vertices(N.tolist())
_make=C6.make
def make_(s,name,parent=None,origin=(0,0,0)):
    obs=_make(s,name,parent,origin)
    for ob,m in zip(obs,s.p):
        if m in s.__dict__.get('gn',{}):setnormals(ob,s.gn[m])
    return obs
C6.make=make_
