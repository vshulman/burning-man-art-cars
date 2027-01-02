# The Gothic Folly, Alex Noerpel and Hunter Keene, 2026. Scaffold grid, arches and rose solved from two photos (gfsolve.py), sizes and lamp counts from the makers' own wiki, petals from their published drawing (gfpetal.py)
# LOD=0,1,2 python3 a_folly.py. Front faces -y, origin in the middle of the whole footprint
import os;LOD=int(os.environ.get('LOD','0'));os.environ['FAR']='far' if LOD==2 else ''
from artlib import *
import json
from mathutils.geometry import delaunay_2d_cdt
from mathutils import Vector
HQ=LOD==0;NEAR=LOD==1;FARV=LOD==2;pick=lambda h,n,f:(h,n,f)[LOD];random.seed(11)
MEAN=dict(gfmesh=(.641,.536,.406),gfalu=(.667,.662,.664),gfgalv=(.532,.544,.545),pvc=(1,1,1),strip=(1,1,1),bulb=(1,1,1),dark=(1,1,1),cone=(.641,.536,.406),pmesh=(.641,.536,.406))
for k in MEAN:mm(k,(1,1,1),.6,0)
class E_(A):
    def add(s,m,*a,**k):
        t=s.tint;s.tint=tuple(min(2,x/y) for x,y in zip(t,MEAN[m]));super().add(m,*a,**k);s.tint=t
    def tube(s,m,pts,r,n=10,closed=False,cap=True,uvs=1):B2.tube(s,m,[V(p) for p in pts],r,n,closed,cap,uvs)
b=E_();YC=11.8
B=2.438;L=2.0104;X0=3.624;ZB=.213;XB=5.97;YB=22.48;HM=18.44
P=lambda x,y,z:V((x,y-YC,z))
GAL=(.335,.355,.365);DUSTY=(.30,.255,.20);SAND=(.43,.325,.205);PVC=(.52,.485,.43);ALU=(.63,.635,.655)
R=.0242                                  # tube 48.3 mm
def pipe(a,c,r=R,col=GAL,n=None,m='gfgalv',k=None):
    a,c=P(*a),P(*c);b.tint=tuple(x*y for x,y in zip(mul(col,rr(.72,1.25)),random.choice(((1,1,1),(1,1,1),(1.02,1,.95),(1.06,.98,.86)))))
    if FARV:r=max(r*1.5,.034)
    b.tube(m,[a,c],r,n or pick(8,5,3),cap=False)
def zl(k):return ZB+L*k
def rosettes(x,y,z0,z1):                 # the discs every half metre that the ledgers hook into
    if FARV:return
    z=z0+.06
    while z<z1:
        b.tint=mul(GAL,rr(.8,1.05));b.lathe('gfgalv',P(x,y,z),V((0,0,1)),[(-.004,R),(-.004,.061),(.004,.061),(.004,R)] if HQ else [(0,.058),(.002,.02)],pick(10,5,3));z+=L/4
def post(x,y,z1,top=.0):
    pipe((x,y,.12),(x,y,z1+top));rosettes(x,y,ZB-.02,z1)
    if not FARV:
        b.tint=mul(GAL,.8);b.bx('gfgalv',P(x,y,.008),(.15,.15,.010));b.tube('gfgalv',[P(x,y,.01),P(x,y,.20)],.018,pick(6,4,3),cap=False);b.lathe('gfgalv',P(x,y,.12),V((0,0,1)),[(0,.045),(.03,.045),(.03,.02)],pick(8,4,3))
        k=1
        while ZB+L*k<z1-.1:b.tint=mul(GAL,.92);b.lathe('gfgalv',P(x,y,ZB+L*k-.30),V((0,0,1)),[(0,R),(0,R+.006),(.13,R+.006),(.13,R)],pick(8,5,3));k+=1     # sleeves where the posts join
def ledger(a,c):
    a_,c_=V(a),V(c);d=(c_-a_).normalized();pipe(a_+d*.05,c_-d*.05,.0215)
    if HQ:
        for p,s in((a_,1),(c_,-1)):b.tint=mul(GAL,rr(.75,.95));b.bar('gfgalv',P(*(p+d*.028*s)),P(*(p+d*.105*s)),.030,.062)                   # cast wedge heads
def brace(a,c):
    a_,c_=V(a),V(c);d=(c_-a_).normalized();n=V((d.y,-d.x,0)).normalized()*.045;pipe(a_+d*.07+n,c_-d*.07+n,.0205,mul(GAL,.94))
    if HQ:
        for p,s in((a_,1),(c_,-1)):b.tint=mul(GAL,.8);b.bar('gfgalv',P(*(p+n*.5+d*.03*s)),P(*(p+n+d*.10*s)),.022,.05)
def block(xs,ys,lv,skip=lambda i,j,k:False,flip=0):   # posts, ledgers and braces of one block of bays. lv(i,j): top level of the post
    for i,x in enumerate(xs):
        for j,y in enumerate(ys):post(x,y,zl(lv(i,j)),.03)
    for i in range(len(xs)):
        for j in range(len(ys)):
            for di,dj in((1,0),(0,1)):
                if i+di>=len(xs) or j+dj>=len(ys):continue
                t=min(lv(i,j),lv(i+di,j+dj))
                for k in range(t+1):
                    ledger((xs[i],ys[j],zl(k)),(xs[i+di],ys[j+dj],zl(k)))
                    if k<t:
                        s=(i+j+k+flip+di)%2;brace((xs[i+(di if s else 0)],ys[j+(dj if s else 0)],zl(k)),(xs[i+(0 if s else di)],ys[j+(0 if s else dj)],zl(k+1)))
                        if FARV and False:pass
PROF=[(1,0),(.985,.12),(.955,.235),(.90,.355),(.81,.50),(.693,.625),(.55,.735),(.40,.825),(.25,.895),(.12,.95),(0,1)]
def arc(w,z0,zs,z1,n=None):               # pointed arch: half width, foot, where it starts to bend, apex; left foot to right foot
    q=PROF if not FARV else [PROF[i] for i in(0,3,5,7,10)];h=[(-w,z0),(-w,(z0+zs)/2)]+[(-w*a,zs+(z1-zs)*c) for a,c in q]
    if FARV:h.pop(1)
    return h+[(-x,z) for x,z in h[::-1][1:]]
def boxarch(w,z1,zs,y,i):                 # mesh sewn over a frame, 33 cm square in section, with a line of lamps on the inner face
    T=.33;o=arc(w,.02,zs,z1);k=len(o)//2;inn=[];
    for q,(x,z) in enumerate(o):
        a=V((o[max(q-1,0)][0],0,o[max(q-1,0)][1]));c=V((o[min(q+1,len(o)-1)][0],0,o[min(q+1,len(o)-1)][1]));d=(c-a).normalized();n=V((d.z,0,-d.x));
        if q==k:n=V((0,0,-1.16))
        inn.append((x+n.x*T,z+n.z*T))
    def strip(A_,B_,ya,yb,flip,m='gfmesh',col=SAND,nn=1):
        sA=0
        for q in range(len(A_)-1):
            p=[P(A_[q][0],ya,A_[q][1]),P(A_[q+1][0],ya,A_[q+1][1]),P(B_[q+1][0],yb,B_[q+1][1]),P(B_[q][0],yb,B_[q][1])];l=(p[1]-p[0]).length;nn=1 if FARV else max(1,round(l/pick(.40,.9,9)))
            for s in range(nn):
                t0,t1=s/nn,(s+1)/nn;v=[p[0].lerp(p[1],t0),p[0].lerp(p[1],t1),p[3].lerp(p[2],t1),p[3].lerp(p[2],t0)];b.tint=mul(col,rr(.95,1.05));f=(0,1,2,3)
                b.add(m,v,[f if flip else f[::-1]],[(.1,(sA+l*t0)),(.1,(sA+l*t1)),(.43,(sA+l*t1)),(.43,(sA+l*t0))] if not FARV else [(.5,.5)]*4,False)
            sA+=l
    y0,y1=y-T/2,y+T/2;strip(o,inn,y0,y0,False);strip(o,inn,y1,y1,True);strip(o,o,y0,y1,True);strip(inn,inn,y0,y1,False)
    if not FARV:   # ribs pushing through the cloth, piping on the edges
        for A_,yy in((o,y0),(inn,y0),(o,y1),(inn,y1)):b.tint=mul(SAND,.86);b.tube('gfmesh',[P(x,yy,z) for x,z in A_],.011,pick(5,3,3),cap=False)
        for q in range(0,len(o)):
            z=(o[q][1]+o[q-1][1])/2 if q else .5
            for t in((0,.5) if HQ else (0,)):
                if q==len(o)-1 and t:continue
                e=min(q+1,len(o)-1);a=V((o[q][0],0,o[q][1])).lerp(V((o[e][0],0,o[e][1])),t);c=V((inn[q][0],0,inn[q][1])).lerp(V((inn[e][0],0,inn[e][1])),t)
                for yy in(y0-.002,y1+.002):b.tint=mul(SAND,.72);b.bar('gfmesh',P(a.x,yy,a.z),P(c.x,yy,c.z),.016,.006)
    c=[(x+ (0 if abs(x)<.01 else -.014*(1 if x>0 else -1)),z-.012) for x,z in inn]
    b.tint=(.22,.28,.335)
    for q in range(len(c)-1):
        a,d=V((c[q][0],0,c[q][1])),V((c[q+1][0],0,c[q+1][1]));w_=pick(.022,.03,.06);b.add('strip',[P(a.x,y-w_,a.z),P(a.x,y+w_,a.z),P(d.x,y+w_,d.z),P(d.x,y-w_,d.z)],[(0,1,2,3)],[(0,0)]*4,False)
    for s in(-1,1):b.tint=mul(SAND,.5);b.bx('gfmesh',P(s*(w-T/2),y,.012),(T*.98,T*.98,.02))
def tubearch(at,w,z0,zs,z1,r=.043,both=1):  # bent white pipe with a thin one beside it, a line of lamps in front of it
    o=arc(w,z0,zs,z1);b.tint=mul(PVC,rr(.93,1.05))
    if HQ:  # rounder
        o=sum([[o[i],((o[i][0]+o[i+1][0])/2,(o[i][1]+o[i+1][1])/2)] for i in range(len(o)-1)],[])+[o[-1]]
    b.tube('pvc',[at(x,z) for x,z in o],r if not FARV else .06,pick(8,5,3),cap=False)
    if FARV or not both:return
    k=len(o)//2;i2=arc(w-.13,z0,zs,z1-.17);b.tint=mul(GAL,1.05);b.tube('gfgalv',[at(x,z) for x,z in i2],.011,pick(5,3,3),cap=False)
    if HQ:
        for q in range(len(i2)):
            for t in(0,.5):
                e=min(q+1,len(i2)-1);f=min(2*q,len(o)-1);g=min(2*q+2,len(o)-1);x,z=i2[q][0]*(1-t)+i2[e][0]*t,i2[q][1]*(1-t)+i2[e][1]*t;u,v=o[f][0]*(1-t)+o[g][0]*t,o[f][1]*(1-t)+o[g][1]*t
                if abs(u-x)+abs(v-z)<.4:b.tint=GAL;b.tube('gfgalv',[at(x,z),at(u,v)],.008,4,cap=False)
def quad(x0,y0,z0,zs,z1):                  # the four faces of a tower bay
    c=B/2;w=.72
    for a in range(4):
        R_=Matrix.Rotation(a*pi/2,3,'Z');o=V((x0+c,y0+c,0))
        tubearch(lambda x,z,R_=R_,o=o:P(*(o+R_@V((x,-c-.075 if a in(0,2) else -c+.10,0))+V((0,0,z)))),w,z0,zs,z1,.040)
def cone(x,y,z):                           # mesh cap over a wire cone, a lamp inside
    K=pick(18,9,5);a=rr(0,6);pr=[(0,.245),(.02,.250),(.07,.222),(.16,.196),(.34,.176),(.60,.158),(.64,.155),(.80,.136),(.98,.124),(1.02,.121),(1.20,.098),(1.40,.084),(1.44,.081),(1.60,.060),(1.74,.050),(1.78,.040)] if HQ else [(0,.245),(.10,.212),(.34,.176),(.64,.155),(1.0,.122),(1.42,.082),(1.78,.040)] if not FARV else [(0,.235),(.3,.185),(1.78,.04)]
    vs=[];uv=[];fs=[]
    for h,r in pr:
        for i in range(K+1):
            q=a+2*pi*i/K;f=1+(.085*math.sin(q*5+h*2+x)+.05*math.sin(q*9-h*4+y))*(1 if h<1.6 else .2)*(0 if FARV else 1);vs.append(P(x+math.cos(q)*r*f,y+math.sin(q)*r*f,z+.06+h-(.018*math.sin(q*3) if h==0 else 0)));uv.append((i/K*1.2,h))
    for j in range(len(pr)-1):
        for i in range(K):t=j*(K+1)+i;fs.append((t,t+1,t+K+2,t+K+1))
    b.tint=mul(SAND,rr(.98,1.14));b.add('cone',vs,fs,uv if not FARV else [(.5,.5)]*len(uv),True)
    if FARV:return
    b.tint=(.62,.58,.52);b.torus('pvc',P(x,y,z+.065),V((0,0,1)),.235,.009,pick(20,9,6),pick(5,3,3));b.tint=mul(SAND,.35);b.lathe('cone',P(x,y,z+.075),V((0,0,-1)),[(0,.225),(.001,0)],K)
    for h,r in((.62,.158),(1.0,.123),(1.42,.083)):b.tint=mul(SAND,.72);b.torus('cone',P(x,y,z+.06+h),V((0,0,1)),r,.005,pick(16,8,6),3)
    b.tint=GAL;b.tube('gfgalv',[P(x,y,z-.05),P(x,y,z+2.10)],.021,pick(8,4,3));b.tint=(.03,.03,.032);b.bx('dark',P(x,y,z+.09),(.11,.11,.07))
def globe(p,r=.026,col=(.66,.62,.58)):
    b.tint=(.03,.03,.03)
    if HQ:b.lathe('dark',p+V((0,0,.018)),V((0,0,1)),[(0,.013),(.035,.011)],6)
    b.tint=col;b.lathe('bulb',p,V((0,0,-1)),[(-r,.0),(-r*.6,r*.8),(0,r),(r*.7,r*.72),(r,0)] if HQ else [(-r*1.3,0),(0,r*1.3),(r*1.3,0)],pick(7,3,3))
def spire(x,y,zt,top):
    b.tint=mul(GAL,.72);b.bar('gfgalv',P(x,y,zt-1.15),P(x+.02,y,top),.105,.105)
    for s in(-1,1):   # planks of the platform and the collar that holds the mast
        b.tint=mul(GAL,.55);b.bx('gfgalv',P(x,y+s*.33,zt-.22),(B-.06,.32,.055) if not FARV else (B-.1,.3,.08))
        if HQ:
            for e in(-1,1):b.bar('gfgalv',P(x+e*(B/2-.10),y+s*.33-.15,zt-.22),P(x+e*(B/2-.10),y+s*.33+.15,zt-.22),.05,.07)
    if not FARV:
        for s in(-1,1):b.tint=GAL;b.rod('gfgalv',P(x-B/2,y+s*.62,zt-.19),P(x+B/2,y+s*.62,zt-.19),.021,pick(6,4,3))
        b.lathe('gfgalv',P(x+.02,y,top-.09),V((0,0,1)),[(0,.05),(0,.085),(.09,.085),(.09,.05)],8)
    for i in range(8):
        a=2*pi*(i+.5)/8;lo=V((x+.93*math.cos(a),y+.93*math.sin(a),zt+.03));hi=V((x+.02+.075*math.cos(a),y+.075*math.sin(a),top-.05));n=12
        if FARV:
            if i%2==0:b.tint=(.62,.58,.54);b.tube('bulb',[P(*lo),P(*hi)],.02,3,cap=False)
            continue
        b.tint=(.30,.29,.27);b.tube('dark',[P(*lo),P(*hi)],pick(.0035,.006,.01),3,cap=False)
        for k in range(13):
            p=lo.lerp(hi,k/12.15);globe(P(*p)+V((rr(-.012,.012),rr(-.012,.012),-.02)))
def sag(a,c,s,n,every):
    a,c=V(a),V(c);f=lambda t:a.lerp(c,t)-V((0,0,4*s*t*(1-t)));b.tint=(.10,.10,.10) if not FARV else (.5,.47,.43);b.tube('dark' if not FARV else 'bulb',[P(*f(i/pick(28,14,5))) for i in range(pick(28,14,5)+1)],pick(.006,.010,.022),3,cap=False)
    if not FARV:
        for i in range(1,n,every):globe(P(*f(i/n))-V((0,0,.05)),.027)
def wire(a,c):
    if not FARV:b.tint=(.34,.33,.31);b.tube('gfgalv',[P(*a),P(*c)],pick(.004,.007,.01),3,cap=False)
def stake(a,c):
    wire(a,c)
    if not FARV:b.tint=(.20,.12,.07);b.rod('gfgalv',P(c[0],c[1],0),P(c[0]+(.04 if c[0]>0 else -.04),c[1],.22),.014,5)
def flood(x,y,z,s=1):
    if HQ:b.tint=(.035,.035,.038);b.bx('dark',P(x,y,z-.09),(.16,.09,.11));b.tint=(.10,.10,.11);b.bar('dark',P(x-.09,y,z-.02),P(x+.09,y,z-.02),.012,.02)
# ---- the rose: sixteen plates of cut aluminium with mesh behind them, in a frame of sixteen struts
RC=V((0,2.23,5.91));HUB=.30
def rose():
    Q=json.load(open('out/gfpetal.json'))[('hq','near','far')[LOD]];n=len(Q[0]);pts=[Vector(p) for l in Q for p in l];ed=[];fc=[];k=0
    for l in Q:fc.append(list(range(k,k+len(l))));ed+=[(k+i,k+(i+1)%len(l)) for i in range(len(l))];k+=len(l)
    v,e,f,ov,oe,of=delaunay_2d_cdt(pts,ed,fc[:1],0,1e-6)
    def inside(p,l):
        c=False
        for a,d in zip(l,l[1:]+l[:1]):
            if (a[1]>p[1])!=(d[1]>p[1]) and p[0]<(d[0]-a[0])*(p[1]-a[1])/(d[1]-a[1])+a[0]:c=not c
        return c
    F=[]
    for t in f:
        c=sum((Vector(v[i]) for i in t),Vector((0,0)))/len(t)
        if inside(c,Q[0]) and not any(inside(c,l) for l in Q[1:]):F.append(t)
    o=Q[0];fo=[i for i in range(len(o))]
    for s in range(16):
        a=pi/2-2*pi*s/16;u=V((math.cos(a),0,math.sin(a)));w=V((math.sin(a),0,-math.cos(a)));at=lambda p,y:P(*(RC+u*(HUB+p[1])+w*p[0]+V((0,y,0))));ou,ov_=rr(0,2),rr(0,2);col=mul(ALU,rr(.92,1.06))
        for y,sg in((-.014,1),(.006,-1)):
            if FARV and y>0:continue
            b.tint=col;vs=[at(p,y) for p in v];g=F[0];nn=(vs[g[1]]-vs[g[0]]).cross(vs[g[2]]-vs[g[0]]).y;b.add('gfalu',vs,[tuple(t) if (nn<0)==(sg>0) else tuple(t[::-1]) for t in F],[(p[0]+ou,p[1]+ov_) for p in v] if not FARV else [(.5,.5)]*len(v),False)
        if HQ:
            for l in Q:
                vs=[at(p,-.014) for p in l]+[at(p,.006) for p in l];m=len(l);b.tint=mul(ALU,.9);fs=[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)];b.add('gfalu',vs,fs,[(0,0)]*len(vs),False)
                if l is Q[0]:continue
        vs=[at(p,.03) for p in o];nn=(vs[1]-vs[0]).cross(vs[len(o)//2]-vs[0]).y
        for sg in((1,-1) if not FARV else (1,)):   # the mesh, lit from behind by one long strip per petal
            b.tint=mul(SAND,rr(.96,1.06));vv=[p+V((0,.004*(0 if sg>0 else 1),0)) for p in vs];b.add('pmesh',vv,[tuple(fo) if (nn<0)==(sg>0) else tuple(fo[::-1])],[(p[0],p[1]) for p in o] if not FARV else [(.5,.5)]*len(o),False)
        if HQ:
            for px,py in((-.06,.06),(.06,.06),(-.30,1.55),(.30,1.55),(0,1.985)):b.tint=(.30,.30,.31);b.lathe('gfalu',at((px,py),-.014),V((0,-1,0)),[(0,.012),(.006,.010),(.008,0)],6)
        aa=a+pi/16;u2=V((math.cos(aa),0,math.sin(aa)));RF=2.40
        b.tint=mul(ALU,.84);b.bar('gfalu',P(*(RC+u2*.36+V((0,-.034,0)))),P(*(RC+u2*(RF-.03)+V((0,-.034,0)))),.036,.045,up=(0,1,0))
        u3=V((math.cos(aa+pi/8),0,math.sin(aa+pi/8)));b.tint=mul(ALU,.86);b.bar('gfalu',P(*(RC+u2*RF)),P(*(RC+u3*RF)),.045,.05,up=(0,1,0))
        if HQ:b.tint=(.10,.10,.10);b.lathe('gfalu',P(*(RC+u2*RF+V((0,-.03,0)))),V((0,-1,0)),[(0,.028),(.012,.028),(.014,0)],6)
    if not FARV:b.tint=mul(ALU,.9);b.lathe('gfalu',P(*(RC+V((0,-.03,0)))),V((0,1,0)),[(0,.375),(.06,.375),(.06,.335),(0,.335),(0,.375)],32 if HQ else 16)
    t=RC+V((0,0,2.40));b.tint=(.10,.10,.10);wire(t,(0,2.3,9.25));wire((0,2.3,9.25),(-X0,1.9,8.3));wire((0,2.3,9.25),(X0,1.9,8.3))
    if not FARV:
        b.tint=(.09,.09,.085);b.lathe('dark',P(0,2.23,8.30),V((0,0,1)),[(0,.10),(.15,.09),(.24,.02)],6)
        for s in(-1,1):
            for z0,z1 in((6.8,7.9),(4.55,4.4)):wire((s*2.25*math.cos(.4),2.23,z0),(s*X0,2.3,z1))
# ---- build
for s in(-1,1):
    xs=[s*X0,s*(X0+B),s*(X0+2*B)];ys=[0,B,2*B];tw=lambda i,j:6 if i<2 and j<2 else 4
    block(xs,ys,tw,flip=0 if s>0 else 1)
    cx=s*(X0+B/2);spire(cx,B/2,zl(6),HM)
    for i in(0,1):
        for j in(0,1):cone(xs[i],ys[j],zl(6))
    cone(xs[2],0,zl(4));cone(xs[2],2*B,zl(4))
    quad(min(xs[0],xs[1]),0,zl(6)-4.12,zl(6)-2.35,zl(6)-.03)
    for i,(sp,h) in enumerate(((2.02,5.84),(1.69,5.48),(1.36,5.05),(1.03,4.62),(.70,4.16))):
        y=-.10+i*B*.497;tubearch(lambda x,z,y=y:P(s*(X0+B*.995)+x,y,z),sp,.03,h*.43,h,.045)
    bx=[s*XB,s*(XB+B)];by=[YB,YB+B];block(bx,by,lambda i,j:4,flip=1);spire(s*(XB+B/2),YB+B/2,zl(4),HM-2*L)
    for x in bx:
        for y in by:cone(x,y,zl(4))
    quad(min(bx),YB,.05,1.9,3.72);quad(min(bx),YB,zl(4)-2.08,zl(4)-1.25,zl(4)-.03)
    # wires to stakes, lamps on the ledgers, strings of bulbs to the back towers
    for p,q in(((xs[2],0,zl(4)),(s*10.4,-1.6,0)),((xs[2],2*B,zl(4)),(s*10.6,6.4,0)),((xs[2],0,zl(2)),(s*9.9,-1.3,0)),((bx[1],by[1],zl(4)),(s*10.6,by[1]+2.2,0)),((bx[1],by[0],zl(4)),(s*10.7,by[0]-2.0,0)),((bx[0],by[1],zl(4)),(s*4.0,by[1]+2.4,0))):stake(p,q)
    sag((bx[1],by[0],zl(4)-.1),(xs[2],ys[2],zl(4)-.1),1.25,38,1);sag((bx[0],by[0],zl(4)-.1),(-s*X0,ys[2],zl(4)-.2),1.7,44,1);sag((bx[0],by[0],zl(3)),(xs[1],ys[2],zl(3)+.5),1.3,40,1)
    for x,y,z in((xs[2]-s*.9,0,zl(4)),(xs[1]+s*.4,0,zl(4)),(xs[1]-s*1.1,2*B,zl(4)),(xs[2]-s*.5,2*B,zl(4)),(xs[0]+s*.7,B,zl(5)),(xs[1]-s*.5,B,zl(4)),(xs[2],B*.5,zl(4)),(xs[0]+s*.5,0,zl(5))):flood(x,y,z)
    if not FARV:   # boxes with the electronics, and cardboard signs
        b.tint=(.16,.165,.17);b.bx('dark',P(s*(X0+.75),B-.12,zl(4)-.28),(.30,.16,.42));b.tint=(.045,.045,.05);b.bx('dark',P(s*(X0+1.6),B+.1,zl(2)-.35),(.36,.20,.44));b.bx('dark',P(s*(X0+1.1),.6,.22),(.42,.30,.40))
        for x,z,a in((xs[1]-s*.9,zl(1)-.42,.05),(xs[2]-s*1.0,zl(1)-.25,-.3)):b.tint=(.34,.215,.12);b.bx('dark',P(x,-.05,z),(.28,.010,.25),Matrix.Rotation(a,3,'Y'))
for i in range(5):boxarch(3.55-.135*i,10.53-.195*i,5.98-.012*i,-1.25+1.215*i,i)
if not FARV:   # dark ties that hold the five arches together
    for s in(-1,1):
        for w,z in((1.28,9.86),(2.75,8.35)):b.tint=(.09,.09,.09);b.rod('dark',P(s*w,-1.25,z-.02),P(s*w*.845,3.61,z-.66),.018,pick(6,4,3))
rose();b.X=None;done(b,f'gothic-folly_{LOD}');bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/gothic-folly_{LOD}.blend'))
