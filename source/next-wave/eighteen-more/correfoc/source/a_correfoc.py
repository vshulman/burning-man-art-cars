# CORREFOC, Daniel Nebot and Miguel Arraiz, 2026. Outlines measured from the makers' published assembly drawing (cfplan.py), depths, ladder, lamps and blocks from two solved aerial photos (cfsolve.py)
# LOD=0,1,2 python3 a_correfoc.py. Front faces -y
import os;LOD=int(os.environ.get('LOD','0'));os.environ['FAR']='far' if LOD==2 else ''
from artlib import *
import json
from mathutils.geometry import delaunay_2d_cdt
from mathutils import Vector
from shapely.geometry import Polygon,box,LineString,Point
from shapely.ops import unary_union
from shapely.affinity import translate,scale as sscale
HQ=LOD==0;NEAR=LOD==1;FARV=LOD==2;pick=lambda h,n,f:(h,n,f)[LOD];random.seed(5)
MEAN=dict(cfpink=(.953,.112,.296),cforg=(.988,.371,.105),cfbeam=(.772,.614,.418),dark=(1,1,1),lens=(1,1,1),zinc=(1,1,1))
for k in MEAN:mm(k,(1,1,1),.5,0)
class E_(A):
    def add(s,m,*a,**k):
        t=s.tint;s.tint=tuple(min(2,x/y) for x,y in zip(t,MEAN[m]));super().add(m,*a,**k);s.tint=t
    def tube(s,m,pts,r,n=10,closed=False,cap=True,uvs=1):B2.tube(s,m,[V(p) for p in pts],r,n,closed,cap,uvs)
b=E_()
PINK=(.92,.016,.165);ORG=(.93,.125,.016);WOOD=(.56,.395,.225)
R={int(k):Polygon(v).buffer(0) for k,v in json.load(open('out/cfraw.json')).items()}
def big(g):return max(g.geoms,key=lambda p:p.area) if hasattr(g,'geoms') else g
def smooth(p,corner=38,sg=.030):           # the drawing was read from pixels: keep the corners, smooth the curves between them
    def ring(c):
        L=LineString(c);n=max(12,int(L.length/.010));q=np.array([L.interpolate(i/n,normalized=True).coords[0] for i in range(n)]);w=4
        d1=q-np.roll(q,w,0);d2=np.roll(q,-w,0)-q;an=np.degrees(np.abs(np.arctan2(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0],(d1*d2).sum(1))))
        cs=[i for i in range(n) if an[i]>corner and an[i]==max(an[(i+j)%n] for j in range(-7,8))]
        cs=[i for k,i in enumerate(cs) if k==0 or i-cs[k-1]>6]
        if not cs:return q,[]
        V0=[min(c[:-1],key=lambda v:(v[0]-q[i][0])**2+(v[1]-q[i][1])**2) for i in cs];out=[];co=[]
        for k,i in enumerate(cs):
            j=cs[(k+1)%len(cs)];m=(j-i)%n or n;s=np.array([q[(i+t)%n] for t in range(m+1)]);s[0]=V0[k];s[-1]=V0[(k+1)%len(cs)]
            base=s[0]+(s[-1]-s[0])*np.linspace(0,1,m+1)[:,None]
            if np.abs(s-base).max()<.012:s=s[[0,-1]]
            else:
                from scipy.ndimage import gaussian_filter1d as g1;a=s-base;a=np.concatenate([-a[1:][::-1],a,-a[:-1][::-1]]);s=base+g1(a,sg/.010,axis=0)[m:2*m+1]
            co.append(len(out));out+=s[:-1].tolist()
        return np.array(out),co
    return ring(list(p.exterior.coords))
def thin(q,co,tol):                        # fewer points where the line is nearly straight; returns runs between corners
    q=[tuple(a) for a in q];n=len(q);co=co or [0];runs=[]
    for k,i in enumerate(co):
        j=co[(k+1)%len(co)];m=(j-i)%n or n;s=LineString([q[(i+t)%n] for t in range(m+1)])
        runs.append(list(s.simplify(tol).coords) if m>1 else list(s.coords))
    return runs
TOL=pick(.0016,.006,.022);BV=pick(.006,.008,0)
def solid(m,p,y0,y1,tint,holes=(),sm=True,uvf=None,facegrid=None,groove=False,caps=(1,1)):   # a board or box cut to an outline, edges broken
    def runs_of(pp):
        if sm:q,co=smooth(pp)
        else:q=np.array(pp.exterior.coords[:-1]);co=list(range(len(q)))
        if Polygon(q).exterior.is_ccw is False:q=q[::-1];co=sorted((len(q)-1-c) for c in co) if co else co
        return thin(q,co,TOL)
    loops=[(runs_of(p),1)]+[(runs_of(h),-1) for h in holes];b.tint=tint;insets=[]
    for runs,sg in loops:
        P=[];
        for r in runs:P+=r[:-1]
        n=len(P);nor_=[]                     # inward offset of each corner point for the broken edge
        for i in range(n):
            a,c,e=np.array(P[i-1]),np.array(P[i]),np.array(P[(i+1)%n]);u=(c-a)/(np.linalg.norm(c-a)+1e-9);v=(e-c)/(np.linalg.norm(e-c)+1e-9);n1=np.array([-u[1],u[0]]);n2=np.array([-v[1],v[0]]);k=n1+n2;k=k/max(.35,(k@k)/2);nor_.append(k*sg)
        ins=[tuple(np.array(P[i])+nor_[i]*BV) for i in range(n)];insets.append(ins);idx=0;run0=0.
        for r in runs:
            k=len(r);at=[(idx+t)%n for t in range(k)];idx+=k-1;s=[0.]
            for t in range(1,k):s.append(s[-1]+math.dist(r[t],r[t-1]))
            rows=[(y0,1),(y0+BV,0)]+([(y0+.045,0),(y0+.0475,2),(y0+.05,0)] if groove and HQ else [])+[(y0+(y1-y0)*q/pick(3,1,1),0) for q in range(1,pick(3,1,1))]+([(y1-.05,0),(y1-.0475,2),(y1-.045,0)] if groove and HQ else [])+[(y1-BV,0),(y1,1)]
            if FARV:rows=[(y0,0),(y1,0)]
            vs=[];uv=[];fs=[]
            for y,f in rows:
                for t in range(k):
                    x,z=(ins[at[t]] if f==1 else P[at[t]] if f==0 else tuple(np.array(P[at[t]])+nor_[at[t]]*.0035));vs.append(V((x,y,z)));uv.append((run0+s[t],y+.3) if not uvf else uvf(run0+s[t],y))
            for a in range(len(rows)-1):
                for t in range(k-1):q=a*k+t;f=(q,q+1,q+k+1,q+k);fs.append(f[::-1] if sg>0 else f)
            run0+=s[-1]+.37;b.add(m,vs,fs,uv,k>2)
    pts=[];edges=[]
    for ins in insets:o=len(pts);pts+=ins;edges+=[(o+i,o+(i+1)%len(ins)) for i in range(len(ins))]
    F=Polygon(insets[0],insets[1:]).buffer(0)
    if facegrid and not FARV:
        x0,z0,x1,z1=F.bounds;g=facegrid
        for i in range(int((x1-x0)/g)+1):
            for j in range(int((z1-z0)/g)+1):
                q=(x0+g*(i+.5+.2*(j%2)),z0+g*(j+.5))
                if F.buffer(-.05).contains(Point(q)):pts.append(q)
    v2,_,f2,*_=delaunay_2d_cdt([Vector(q) for q in pts],edges,[],0,1e-6)
    f2=[t for t in f2 if F.contains(Point(sum(v2[i].x for i in t)/3,sum(v2[i].y for i in t)/3))]
    for y,sg,c in((y0,1,caps[0]),(y1,-1,caps[1])):
        if c:
            fs=[]
            for t in f2:
                a=(v2[t[1]]-v2[t[0]]).cross(v2[t[2]]-v2[t[0]]);fs.append(tuple(t) if (a>0)==(sg>0) else tuple(t[::-1]))
            b.add(m,[V((q.x,y,q.y)) for q in v2],fs,[(q.x+y*.7,q.y) if not uvf else uvf(q.x,q.y) for q in v2],False)
# ---- the head: a hollow ring one metre deep, horns and scales a little narrower, sunk into it
inner=Polygon(smooth(R[6])[0]);inner=Polygon([((x-X_)/2,z) for (x,z),(X_,_) in zip(inner.exterior.coords,inner.exterior.coords)]) if False else inner
outer=Polygon(inner.exterior.coords).buffer(.268,quad_segs=32);outer=Polygon(outer.exterior.coords)
D=.50;d=.375
def ringsolid():
    solid('cfpink',outer.simplify(.0008),-D,D,PINK,holes=[inner.simplify(.0008)],facegrid=pick(.16,.5,9),groove=True)
ringsolid()
if not FARV:
    for y in(-D-.0006,D+.0006):b.tint=mul(PINK,.35);b.bx('cfpink',V((0,y,outer.bounds[3]-.134)),(.005,.0015,.262));b.bx('cfpink',V((-.35 if y<0 else .575,y,outer.bounds[1]+.16)),(.0045,.0015,.0)) if False else None
    b.tint=mul(PINK,.35);b.bx('cfpink',V((.0,0,inner.bounds[1]+.0008)),(.005,2*D-.02,.002))
horn=translate(big(R[2]),.712,-.556).difference(outer.buffer(-.02));horn=big(horn)
solid('cfpink',horn.simplify(.002),-d,d,mul(PINK,.985),facegrid=pick(.2,.6,9))
horn2=translate(big(R[3]),-.632,-.466).difference(outer.buffer(-.02));horn2=big(horn2)
solid('cfpink',horn2.simplify(.002),-d,d,PINK,facegrid=pick(.2,.6,9))
# ---- neck and bent leg
nk=box(-.578,2.190,.586,3.60).difference(outer.buffer(-.004).union(inner));nk=big(nk);solid('cfpink',nk.simplify(.002),-D,D,mul(PINK,.99),facegrid=pick(.2,.5,9),sm=False)
LEG=[(-.21,2.20),(-.545,1.478),(-.065,.805),(-.540,.632),(-.540,.566),(.525,.566),(.064,1.478),(.53,2.20)]
solid('cfpink',Polygon(LEG),-d,d,PINK,sm=False,facegrid=pick(.18,.5,9))
if not FARV:
    for s in(-1,1):b.tint=(.02,.02,.021);b.bx('dark',V((s*.62,-.28 if s<0 else -.28,.44)),(.012,.15,.26))
# ---- flames: flat boards bolted to the back of the rear beam
F0,F1=.505,.625
def foot(p):
    x0,_,x1,_=p.intersection(box(-4,.55,4,.60)).bounds;return unary_union([p.buffer(.002),box(x0,.245,x1,.60)]).buffer(-.002)
def mir(p):return sscale(p,-1,1,origin=(0,0))
def about(p,c):return sscale(p,-1,1,origin=(c,0))
def deseam(p):return p.buffer(-.0015)
low=about(R[17],1.2).difference(unary_union([R[10].buffer(.004)]));low=big(low.intersection(box(-.2,.5,1.0,1.36)))
arm=unary_union([R[9].buffer(.003),Polygon([(.60,3.152),(.60,2.800),(.50,2.862),(.40,2.895),(.30,2.905),(.30,3.235),(.42,3.222),(.52,3.19)])]).buffer(-.003)
W_=[(R[10],0),(foot(low),1),(R[15],0),(foot(R[17]),1),(foot(R[23]),1),(arm,0)]
feet=[]
for mi in(0,1):
    for k,(p,ft) in enumerate(W_):
        q=mir(p) if mi else p;q=big(deseam(q));solid('cforg',q.simplify(.0025),F0,F1,mul(ORG,rr(.95,1.03)),facegrid=pick(.14,.6,9))
        if ft:
            x0,_,x1,_=q.intersection(box(-4,.3,4,.5)).bounds;feet.append((x0,x1))
def bolt(p,n,r=.016):
    b.tint=(.40,.40,.39);b.lathe('zinc',p,n,[(0,r*1.7),(.003,r*1.7),(.004,r),(.011,r*.9),(.012,0)],pick(10,6,3))
if not FARV:
    for x0,x1 in feet:
        for x in(x0+.055,x1-.055):
            for z in(.305,.47):bolt(V((x,F1,z)),V((0,1,0)))
# ---- the plank across the neck and the wavy ladder
b.tint=mul(ORG,1.0);solid('cforg',box(-.36,2.80,.36,3.115),F1,F1+.045,mul(ORG,.97),sm=False,facegrid=pick(.14,.5,9))
if HQ:
    for s in(-1,1):
        for z in(2.87,2.96,3.05):bolt(V((s*.325,F1+.045,z)),V((0,1,0)),.009)
def lad(z):                                 # the middle of a side of the ladder, height to depth, through the six rungs measured in the photo
    return 2.485-(z-.30)*.603+.055+.085*math.cos(2*pi*(z-.72)/1.16)
def side(z):e=.01;dy=(lad(z+e)-lad(z-e))/(2*e);l=math.hypot(1,dy);return V((0,1/l,-dy/l))
zs=[.262+(3.20-.262)*i/pick(60,22,9) for i in range(pick(60,22,9)+1)]
for sx in(-1,1):
    for s_ in(0,):
        X=(.262,.355) if sx>0 else (-.355,-.262);H=.098;vs=[];uv=[];pr=[(X[0],-H),(X[1],-H),(X[1],H),(X[0],H)];bv=BV
        sec=[(X[0]+bv,-H),(X[1]-bv,-H),(X[1],-H+bv),(X[1],H-bv),(X[1]-bv,H),(X[0]+bv,H),(X[0],H-bv),(X[0],-H+bv)] if not FARV else pr
        b.tint=mul(ORG,1.01);n=len(sec)
        for j in range(n):
            a,c=sec[j],sec[(j+1)%n];vs=[];uv=[];fs=[];l=0
            for i,z in enumerate(zs):
                o=V((0,lad(z),z));t=side(z)
                if i:l+=math.hypot(z-zs[i-1],lad(z)-lad(zs[i-1]))
                for q,w in((a,0),(c,math.dist(a,c))):
                    v=o+t*q[1];v.x=q[0]
                    if i==0:v.z=.262
                    vs.append(v);uv.append((l,w+j*.13))
            for i in range(len(zs)-1):k=2*i;fs.append((k,k+1,k+3,k+2))
            b.add('cforg',vs,fs,uv,True)
        for i,z in((0,zs[0]),(-1,zs[-1])):
            o=V((0,lad(z),z));t=side(z);vs=[]
            for q in sec:v=o+t*q[1];v.x=q[0];vs.append(v)
            b.add('cforg',vs,[tuple(range(n)) if i==-1 else tuple(range(n))[::-1]],[(q[0],q[1]) for q in sec],False)
for z in(.65,1.10,1.58,2.05,2.50,2.98):
    b.tint=mul(ORG,1.04);b.tube('cforg',[(-.27,lad(z),z),(.27,lad(z),z)],pick(.0175,.019,.028),pick(12,6,3),cap=False)
# ---- two pairs of glued spruce beams, crossed
def timber(c,sz,ax,jit=1):                 # box with the grain along its length, sawn ends
    c=V(c);h=[q/2 for q in sz];o=[i for i in range(3) if i!=ax];bv=pick(.006,0,0);L_=h[ax];ou,ov=rr(0,3),rr(0,9);n=pick(max(2,int(L_*2/.3)),max(1,int(L_*2/1.2)),1);t=mul(WOOD,rr(.93,1.06) if jit else 1)
    sec=[(-h[o[0]]+bv,-h[o[1]]),(h[o[0]]-bv,-h[o[1]]),(h[o[0]],-h[o[1]]+bv),(h[o[0]],h[o[1]]-bv),(h[o[0]]-bv,h[o[1]]),(-h[o[0]]+bv,h[o[1]]),(-h[o[0]],h[o[1]]-bv),(-h[o[0]],-h[o[1]]+bv)] if bv else [(-h[o[0]],-h[o[1]]),(h[o[0]],-h[o[1]]),(h[o[0]],h[o[1]]),(-h[o[0]],h[o[1]])]
    k=len(sec);u=0;flip=(ax!=1)
    def pt(s,q):v=[0,0,0];v[ax]=s;v[o[0]]=q[0];v[o[1]]=q[1];return c+V(v)
    for j in range(k):
        a,e=sec[j],sec[(j+1)%k];w=math.dist(a,e);vs=[];uv=[];fs=[]
        for i in range(n+1):
            s=-L_+2*L_*i/n
            for q,uu in((a,u),(e,u+w)):vs.append(pt(s,q));uv.append((uu+ou,s+ov))
        for i in range(n):q=2*i;f=(q,q+1,q+3,q+2);fs.append(f)
        m_=vs[1]-vs[0];nn=m_.cross(vs[2]-vs[0]);out=pt(0,((a[0]+e[0])/2,(a[1]+e[1])/2))-c;fs=fs if nn.dot(out)>0 else [f[::-1] for f in fs]
        b.tint=t if w>.02 else mul(t,.92);b.add('cfbeam',vs,fs,uv,False);u+=w
    for s in(-L_,L_):
        vs=[pt(s,q) for q in sec];f=tuple(range(k));nn=(vs[1]-vs[0]).cross(vs[2]-vs[0]);f=f if nn.dot(vs[0]-c-(pt(0,sec[0])-c))*1>0 else f[::-1];b.tint=mul(t,.80);b.add('cfbeam',vs,[f],[(q[0]+ou,q[1]*.12+ov) for q in sec],False)
for y in(-.40,.40):timber((0,y,.403),(6.0,.20,.313),0)
for s in(-1,1):
    timber((s*2.805,0,.162),(.19,1.36,.325),1);timber((s*2.78,0,.403),(.20,.596,.300),1)
    timber((s*.472,-1.752,.158),(.198,2.50,.316),1);timber((s*.472,1.752,.158),(.198,2.50,.316),1);timber((0,s*2.74,.158),(.742,.20,.300),0)
    if not FARV:
        timber((s*.625,s*0-2.74,.158),(.10,.20,.30),0);timber((s*.625,2.74,.158),(.10,.20,.30),0);timber((s*.472,0,.10),(.198,1.0,.19),1)
        for y in(-2.74,2.74):bolt(V((s*.472,y+.05,.316)),V((0,0,1)),.012);bolt(V((s*.472,y-.05,.316)),V((0,0,1)),.012)
        for y in(-.40,.40):bolt(V((s*2.78,y+.045,.56)),V((0,0,1)),.012);bolt(V((s*2.78,y-.045,.56)),V((0,0,1)),.012)
# ---- floodlights, and the blocks they stand on, buried in the dust all round
AIM=V((0,0,4.6))
def flood(x,y,z,r=.072):
    o=V((x,y,z+.155));dd=(AIM-o).normalized();u=dd.cross(V((0,0,1))).normalized();b.tint=(.022,.022,.024);b.lathe('dark',o-dd*.10,dd,[(0,0),(0,r*.62),(.02,r*.80),(.12,r*.92),(.135,r*1.06),(.20,r*1.06),(.20,r*.93),(.185,r*.90)] if HQ else [(0,r*.6),(.13,r),(.2,r)],pick(20,8,5))
    b.tint=(1,.62,.20);b.lathe('lens',o+dd*.086,dd,[(0,r*.92),(0,0)],pick(20,8,5))
    if not FARV:
        b.tint=(.03,.03,.032)
        for s in(-1,1):b.bar('dark',V((x,y,z))+u*s*r*1.15,o+u*s*r*1.15,.022,.005)
        b.bar('dark',V((x,y,z+.004))-u*r*1.18,V((x,y,z+.004))+u*r*1.18,.03,.006)
        if HQ:
            for i in range(5):b.lathe('dark',o-dd*(.085-.018*i),dd,[(0,r*.6),(0,r*.96),(.005,r*.96),(.005,r*.6)],16)
            b.tint=(.02,.02,.02);q=o-dd*.09;b.tube('dark',[q,q+V((.03,.05,-.07)),V((x+.05,y+.02,z+.006)),V((x+.10*(1 if x>0 else -1),y-.05,z+.004)),V((x+.115*(1 if x>0 else -1),y-.05,z-.16)),V((x+.16*(1 if x>0 else -1),y-.02,.006))],.0045,5)
for s in(-1,1):flood(s*.47,2.93,.316)
TWO=[(-1.68,-5.18,.10),(1.28,-4.80,.22)];ONE=[(-6.72,-1.45),(6.30,-1.80),(5.85,2.55),(-5.9,2.4)]
def turned(x,y,a):b.X=Matrix.Translation(V((x,y,0)))@Matrix.Rotation(a,4,'Z')
for x,y,a in TWO:
    turned(x,y,a);timber((0,0,.06),(1.02,.26,.22),0);timber((.10,.02,.285),(.56,.36,.235),0)
    b.X=None
for x,y in ONE:
    a=math.atan2(y,x);turned(x,y,a);timber((0,0,.14),(.36,.38,.40),0);b.X=None;flood(x,y,.34)
done(b,f'correfoc_{LOD}');bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/correfoc_{LOD}.blend'))
