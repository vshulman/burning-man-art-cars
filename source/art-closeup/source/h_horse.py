# Trojan Horse, after the photographs. Corners and proportions as in a_horse.py (read off a side view), everything else new
from herolib import *
b=H();K=59.5;W=lambda x,y,w:V((w,-(x-500)/K,(1185-y)/K))
src=open('art/source/a_horse.py').read();P=[];C={}
def c(n,x,y,w):C[n]=W(x,y,w)
def f(*n):
    for i in range(1,len(n)-1):P.append((n[0],n[i],n[i+1]))
exec(src[src.index('# top line'):src.index("MID=[")]);exec(src[src.index('MID=['):src.index('SEG=set()')])
DK=1050;ZD=(1185-DK)/K+.02;ED={}
PALE=(1.30,1.32,1.36)
def inset(p,g):
    n=(p[1]-p[0]).cross(p[2]-p[0]).normalized();o=[];k=len(p)
    for i in range(k):
        a,q,r=p[i-1],p[i],p[(i+1)%k];u=(q-a).normalized();w=(r-q).normalized();nu=n.cross(u);nw=n.cross(w);s=1+nu.dot(nw)
        o.append(q+(nu+nw)*(g/max(s,.25)))
    return o,n
def inr(p):
    ar=(p[1]-p[0]).cross(p[2]-p[0]).length/2+((p[2]-p[0]).cross(p[3]-p[0]).length/2 if len(p)>3 else 0);return 2*ar/sum((p[i]-p[i-1]).length for i in range(len(p)))
def panel(p,ctr):
    p=[V(x) for x in p];q=[]
    for x in p:
        if not q or min((x-y).length for y in q)>.02:q.append(x)
    p=q
    if len(p)<3:return
    n=(p[1]-p[0]).cross(p[2]-p[0])
    if n.length<1e-5:return
    if n.dot(sum(p,V())/len(p)-ctr)<0:p=p[::-1]
    r=inr(p);t=random.uniform(.8,1.3);wt=random.uniform(-.06,.06);tn=(t*(1+wt),t,t*(1-wt));u=(p[1]-p[0]).normalized() if random.random()<.75 else V((0,1,0));n=(p[1]-p[0]).cross(p[2]-p[0]).normalized();u=(V((0,0,1))-n*n.z)
    u=u.normalized() if u.length>.15 else (V((0,1,0))-n*n.y).normalized()
    v=n.cross(u);ou,ov=random.random()*3,random.random()*3;uv=lambda x:((x-p[0]).dot(v)+ou,(x-p[0]).dot(u)+ov)
    for i in range(len(p)):
        a,c_=[tuple(round(z,3) for z in x) for x in(p[i],p[(i+1)%len(p)])];ED.setdefault(tuple(sorted((a,c_))),[]).append(n)
    if LOD==2:b.tint=tuple(x*.9 for x in tn);b.add('scuff',p,[tuple(range(len(p)))],[uv(x) for x in p],False);return
    g=min(.042,r*.28);h=min(.020,r*.12);O,_=inset(p,g);I,_=inset(p,g+h);k=len(p);dn=lambda L,d:[x-n*d for x in L]
    b.tint=tn;b.add('scuff',I,[tuple(range(k))],[uv(x) for x in I],False)
    lo=dn(O,.012)
    for i in range(k):
        j=(i+1)%k;b.tint=tuple(x*random.uniform(.8,1.08) for x in PALE);l=(O[j]-O[i]).length;b.add('edge',[I[j],I[i],lo[i],lo[j]],[(0,1,2,3)],[(l,h),(0,h),(0,0),(l,0)],False)
        if LOD==0:b.tint=(.5,.47,.42);w=dn(O,.055);b.add('edge',[lo[j],lo[i],w[i],w[j]],[(0,1,2,3)],[(l,.05),(0,.05),(0,0),(l,0)],False)
    b.tint=(.10,.095,.09);b.raw=True;b.add('flat',dn(p,.05),[tuple(range(k))],None,False);b.raw=False
mi=lambda v:V((-v.x,v.y,v.z))
for t in P:
    q=[C[k] for k in t];m=sum(q,V())/3;ce=V((0,m.y,W(0,470,0).z if m.y>-3.6 else m.z))
    if m.y<-3.6:ce=V((0,m.y+.4*(m.y<-6),m.z))
    panel(q,ce);panel([mi(a) for a in q],ce)
for a,c_ in MID:q=[C[a],C[c_],mi(C[c_]),mi(C[a])];m=sum(q,V())/4;panel(q,V((0,W(500,0,0).y if -4<m.y<4.5 or a in('ch5','ch4') else m.y+(.5 if m.y<-6 else .2),W(0,500,0).z if m.y>-3.6 else W(0,300,0).z)))
q=[C['ch3'],C['ch2'],mi(C['ch2']),mi(C['ch3'])];panel(q,V((0,0,12)));q=[C['ch2'],C['bel3'],mi(C['bel3']),mi(C['ch2'])];panel(q,V((0,0,12)));q=[C['bt'],C['bel1'],mi(C['bel1']),mi(C['bt'])];panel(q,V((0,W(200,0,0).y,12)))
for a in(('el','bel3','ch2'),('b2','bel3','el'),('st','b0','bel1'),('st','bel1','bt')):
    q=[C[k] for k in a];panel(q,V((0,q[0].y,11)));panel([mi(x) for x in q],V((0,q[0].y,11)))
legs=src[src.index('def leg('):src.index('# tail')];exec(legs)
exec(src[src.index('T0=['):src.index('# the light strips')].replace("panel(q,V((-9,0,9)))","panel(q,V((-9,0,9)))"))
# the light line that lies in every groove: a pale tube by day, red at night
FL=[tuple(round(z,3) for z in x) for x in ()]
for (a,c_),ns in ED.items():
    a,c_=V(a),V(c_)
    if (a-c_).length<.15:continue
    n=sum(ns,V());n=n.normalized() if n.length>.1 else ns[0];cv=len(ns)>1 and ns[0].dot(ns[1])>.05;d=.030 if LOD<2 else -.01
    b.tint=(.62,.52,.46);u=(c_-a).normalized()*.03;b.raw=True;b.rod('lred',a-n*d+u,c_-n*d-u,(.0125,.016,.052)[LOD],(6,4,3)[LOD]);b.raw=False
# ---- cart: a box of plywood with triangular openings, dark board behind them, stairs at both ends, wheels of stacked plywood
PW=(1.06,.93,.84);Z0=.24;L2=7.6;X=2.45;E=10.45
def ptint(k=.10):return tuple(x*random.uniform(1-k,1+k*.5) for x in PW)
def tri(p,g,r=.0):return [tuple(x)[:2] for x in inset([V((*q,0)) for q in p],g)[0]]
for s in(1,-1):
    F=lambda x,y,o=0:V((s*(X+.03-o),x,y))
    cells=[(-7.6,-3.85),(-3.85,0),(0,3.85),(3.85,7.6)]  # four sheets of board a side
    for j,(y0,y1) in enumerate(cells):
        a,c_=y0+.004,y1-.004;zt,zb=ZD-.06,Z0;hz=(zb+.36,zt-.38);HS_=[];n=3;w=(c_-a-.36)/n*1.0
        for i in range(n*2-1):
            x0=a+.18+i*w/2;up=(i+j)%2;T=[(x0,hz[0]),(x0+w,hz[0]),(x0+w/2,hz[1])] if up else [(x0,hz[1]),(x0+w/2,hz[0]),(x0+w,hz[1])];T=tri(T,.085)
            HS_.append(T)
        b.tint=ptint();b.panel('ply',F,[(a,zb),(c_,zb),(c_,zt),(a,zt)],HS_ if LOD<2 else [],step=.35,flip=s<0)
        if LOD<2:
            for T in HS_:  # thickness of the board round each opening, then the dark board behind
                b.tint=(.78,.66,.48)
                for i in range(3):
                    p,q=T[i],T[(i+1)%3];Q=[F(*p),F(*q),F(*q,.05),F(*p,.05)];m=sum(Q,V())/4;cc=F(sum(t[0] for t in T)/3,sum(t[1] for t in T)/3,.02);nn=(Q[1]-Q[0]).cross(Q[2]-Q[0]);Q=Q if nn.dot(cc-m)>0 else Q[::-1];b.add('edge',Q,[(0,1,2,3)],None,False)
            o=.052;b.tint=(1.1,1.05,1.0);q=[F(a,zb,o),F(c_,zb,o),F(c_,zt,o),F(a,zt,o)];q=q if s>0 else q[::-1];b.add('scuff',q,[(0,1,2,3)],[(0,0),(c_-a,0),(c_-a,zt-zb),(0,zt-zb)],False)
    # stairs: the slanted side with its own opening
    for e in(1,-1):
        T=[(e*L2,ZD-.06),(e*L2,Z0),(e*E,Z0),(e*E,Z0+.10)];h=tri([(e*(L2+.12),Z0+.36),(e*(E-1.05),Z0+.36),(e*(L2+.12),ZD-.52)],.05) if LOD<2 else None
        b.tint=ptint();b.panel('ply',F,T if e*1>0 else T[::-1],[h] if h else [],step=.3,flip=s<0,two=.05 if LOD<2 else 0)
        if h:
            b.tint=(1.1,1.05,1);q=[F(*t,.045) for t in h];nn=(q[1]-q[0]).cross(q[2]-q[0]);q=q if nn.x*s>0 else q[::-1];b.add('scuff',q,[(0,1,2)],[(x.y,x.z) for x in q],False)
        b.tint=ptint();b.rbar('ply',F(e*L2,ZD-.02,.03),F(e*(E+.02),Z0+.14,.03),.10,.05,bev=.006)
    b.tint=ptint();b.rbar('ply',(s*(X+.01),-L2,ZD-.035),(s*(X+.01),L2,ZD-.035),.12,.055,bev=.008)
# deck: sheets of 1.2 by 2.4 m with thin joints
nx,ny=4,(6 if LOD<2 else 1)
for i in range(nx if LOD<2 else 1):
    for j in range(ny):
        wx=2*X/(nx if LOD<2 else 1);wy=2*L2/ny;o=(wy/2 if i%2 and LOD<2 else 0)
        y0=-L2+j*wy-o
        for a,c_ in([(y0,y0+wy)] if not o or j else [(-L2,-L2+wy/2),(L2-wy/2,L2)]):b.tint=ptint(.14);b.rbox('ply',(-X+(i+.5)*wx,(a+c_)/2,ZD-.03),(wx-.006,c_-a-.006,.036),bev=.003)
# stairs, nine steps
NS=9
for e in(1,-1):
    for i in range(NS):
        z=ZD-.06-(i+.0)*(ZD-.06-.10)/NS;zn=z-(ZD-.06-.10)/NS;y=L2+(E-L2)*(i/NS);yn=L2+(E-L2)*((i+1)/NS)
        b.tint=ptint(.12);b.rbox('ply',(0,e*((y+yn)/2+.02),zn+.0),(2*X-.06,yn-y+.05,.036),bev=.004);b.tint=tuple(x*.92 for x in ptint(.08));b.rbox('ply',(0,e*(y+.02),(z+zn)/2),(2*X-.08,.02,z-zn-.03),bev=.002)
# blocks and pallets under the frame
if LOD<2:
    for s in(1,-1):
        for y in(-9.3,-7.9,-5.0,-1.2,1.2,3.6,7.9,9.3):b.tint=(.86*random.uniform(.8,1.05),.72,.54);b.rbox('ply',(s*2.2,y,.11),(.55,.38,.25),bev=.012)
b.tint=(.12,.11,.10);b.rbox('flat',(0,0,.62),(2*X-.3,2*L2-.4,.05))
# wheels
R=1.62;NL_=6;HWX=.36
for s in(1,-1):
    for y in(W(92,0,0).y,W(603,0,0).y):
        xc=s*(X+.05+HWX+.02);t=2*HWX/NL_
        def stain(p,y=y):
            u=p.y-y;z=R-p.z;k=0
            if z>.20:k=max(0,1-abs(u+.04*math.sin(z*6))/(.17+.05*z))**.6*min(1,(z-.2)*6)*max(0,1-(z-.25)/1.25)
            g=1+.05*math.sin(p.y*7+s)*math.sin(p.z*5);return tuple(a*g*(1-k)+c*k for a,c in zip((1.08,.93,.80),(.42,.20,.07)))
        if LOD==0:
            for i in range(NL_):
                x0=-HWX+i*t;b.tint=tuple(q*random.uniform(.84,1.06) for q in(.95,.83,.62));o=random.uniform(-.006,.006);r=R+o;b.lathe('edge',(xc,y,R+.012),(s,0,0),[(x0,r-.05),(x0+.003,r-.008),(x0+.011,r),(x0+t-.011,r),(x0+t-.003,r-.008),(x0+t,r-.05)],112)
            for sd in(1,-1):  # both faces, fine enough for the rust that ran down from the hub
                n=36;Rr=[.28,.45,.62,.80,1.0,1.2,1.4,R-.05];ve=[];uv=[];F=[]
                for q in Rr:
                    for k in range(n*2):a=pi*k/n;ve.append(V((xc+s*sd*HWX,y+math.cos(a)*q,R+.012+math.sin(a)*q)));uv.append((ve[-1].y,ve[-1].z))
                for i in range(len(Rr)-1):
                    for k in range(n*2):q=(i*n*2+k,(i+1)*n*2+k,(i+1)*n*2+(k+1)%(n*2),i*n*2+(k+1)%(n*2));F.append(q if s*sd>0 else q[::-1])
                b.tf=stain if sd>0 else None;b.tint=PW;b.add('ply',ve,F,uv,False);b.tf=None
        else:b.tint=(.97,.86,.66);b.lathe('ply',(xc,y,R),(s,0,0),[(-HWX,0),(-HWX,R),(HWX,R),(HWX,0)],72)
        b.tint=(1,1,1);b.lathe('iron',(xc,y,R+.012),(s,0,0),[(HWX,.33),(HWX+.022,.325),(HWX+.024,.10),(HWX+.05,.095),(HWX+.052,0)],48)
        if LOD==0:
            for i in range(8):a=pi/8+i*pi/4;b.bolt('iron',(xc+s*(HWX+.024),y+math.cos(a)*.25,R+.012+math.sin(a)*.25),(s,0,0),.026,.02)
        if LOD<2:  # the cradle it rests in
            b.tint=ptint();
            for e in(1,-1):b.rbox('ply',(xc,y+e*.62,.13),(2*HWX-.1,.5,.26),bev=.01)
hdone(b,'trojan-horse')
