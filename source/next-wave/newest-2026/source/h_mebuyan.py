# Mebuyan Pulse (2026): five woven spheres on legs of blue water bottles, a tower, tubes of bottles and a sphere of cut steel mazes. Places of everything solved from seven photos (mbfit.py, mbt.py). Faces -y
from kit import *
random.seed(11);b=K();R=random;U_=R.uniform;G_=R.gauss;O=V((0,1.2,0));W=(1,1,1);LITE=__import__('os').environ.get('LITE');QL=lambda a,b_,c:(a if not LITE else type(a)((a+b_)/2),b_,c)[LOD]
sp=lambda x,y,z,r:(V((x,y,z))-O,r)
S0=sp(0,-2.64,1.36,1.58);S1=sp(-6.39,.32,4.17,1.13);S2=sp(-3.63,3.72,4.42,1.68);S3=sp(.25,3.07,3.55,1.35);S4=sp(4.67,.76,5.01,.98);S5=sp(5.19,3.48,4.08,.60)
rd=lambda:V((G_(0,1),G_(0,1),G_(0,1))).normalized()
TAN=[(1,.97,.9),(.9,.86,.8),(1.12,1.08,1),(.78,.72,.66),(1.05,.95,.82),(.66,.60,.55)]
# ---------------------------------------------------------------- bamboo slats
THIN=[0]
def strip(pts,nrm,w,t=.010,m='bam',tint=None,ends=True):  # flat slat along pts, its wide face looks along nrm
    b.tint=tint or tuple(c*U_(.85,1.15) for c in R.choice(TAN));pts=[V(p) for p in pts];n=len(pts);P=[];l=0;o=R.random()*4;ov=R.random()*2
    if LOD==2:w*=1.5;t=.02
    elif THIN[0] or LOD:t=.003
    rows=[]
    for i,p in enumerate(pts):
        d=(pts[min(i+1,n-1)]-pts[max(i-1,0)]).normalized();q=V(nrm[i]);q=(q-d*q.dot(d)).normalized();v=d.cross(q)
        if i:l+=(p-pts[i-1]).length
        rows.append((p,q,v,l))
    if LOD==2:  # two faces only
        for s_ in(1,-1):
            P=[x for p,q,v,l in rows for x in(p+q*t*.5*s_-v*w/2,p+q*t*.5*s_+v*w/2)];F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)];F=F if s_<0 else [f[::-1] for f in F]
            if (P[1]-P[0]).cross(P[2]-P[0]).dot(rows[0][1]*s_)<0:F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)] if F[0]==(0,1,3,2) else [(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)]
            b.add(m,P,F,[(l,k*w) for *_,l in rows for k in(0,1)],False)
        return
    for a,c,fw in(((-1,1),(1,1),1),((1,-1),(-1,-1),1),((1,1),(1,-1),0),((-1,-1),(-1,1),0)):
        if (LOD or THIN[0]) and not fw:continue
        P=[];UU=[];N=[]
        for p,q,v,l in rows:
            for e in(a,c):P.append(p+v*w/2*e[0]+q*t/2*e[1]);UU.append((l/.8+o,(e[0]*w/2+(0 if fw else e[1]*.01))/.8+ov));N.append(q*a[1] if fw else v*a[0])
        F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)];f=F[0];nf=(P[f[1]]-P[f[0]]).cross(P[f[2]]-P[f[0]]);F=F if nf.dot(N[0])>0 else [x[::-1] for x in F];b.add(m,P,F,UU,True,N)
def arc(c,r,a,ax,l,w,step=.2,wob=.0):  # slat on a sphere: starts at direction a, turns around ax, length l
    a=V(a);ax=V(ax);ax=(ax-a*0).normalized();n=max(2,int(l/r/QL(.27,.36,.62)));P=[];N=[];ph=R.random()*6;k=U_(-1,1)*wob
    for i in range(n+1):
        t=i/n;d=(Matrix.Rotation(l/r*(t-.5),3,ax)@a).normalized();d=(d+ax*k*math.sin(t*3+ph)).normalized();P.append(c+d*(r+.012*math.sin(t*9+ph)));N.append(d)
    return P,N
def ball(S,n,wmin=.035,wmax=.06,skip=None,lat=.35,ribs=True):
    c,r=S
    for i in range(int(n*QL(.82,.5,.17))):
        for _ in range(9):
            a=rd()
            if U_(0,1)<lat:ax=(Z+rd()*.28).normalized()
            elif U_(0,1)<.5:ax=a.cross(Z+rd()*.35).normalized()
            else:ax=a.cross(rd()).normalized()
            if not(skip and skip(a)):break
        P,N=arc(c,r+U_(-.035,.035),a,ax,min(r*U_(1.2,4.6),5.5),U_(wmin,wmax),wob=.12);strip(P,N,U_(wmin,wmax)*QL(1,1.35,1.5))
    if ribs and LOD<2:  # the steel frame inside
        for k in range(3):
            P,N=arc(c,r-.06,pol(1,60*k+10),Z.cross(pol(1,60*k+10)),2*pi*(r-.06),.03);b.tint=(.8,.8,.85);b.tube('blk',P,.016,(4,4)[LOD])
        for z in(-.02,-.55):
            rr=math.sqrt(1-z*z)*(r-.07);b.tint=(.8,.8,.85);b.tube('blk',[c+pol(rr,i*20,z*r) for i in range(18)],.018,(5,4)[LOD],closed=True)
        if LOD==0:
            for i in range(int(n*.35)):  # sticks that run inside, straight
                a=rd();d=(a+rd()*.8).normalized();strip([c+a*(r-.05),c+(a*.5+d*.5)*(r-.06),c+d*(r-.05)],[a,a,d],.035)
            for i in range(int(n*.10)):  # loose ends that stick out
                a=rd();a.z=abs(a.z)*.7-.1;t=a.cross(rd()).normalized();p=c+a*r;strip([p-t*.4,p+a*.02,p+t*U_(.4,.75)+a*U_(.05,.16)],[a,a,a],.03)
def deck(c,wx,wy,z,ang,n=None,t=.035):  # boards on a black frame
    X=pol(1,ang);Y=Z.cross(X);o=V((c.x,c.y,z));n=n or int(wx/.14)
    if LOD==2:b.tint=(.8,.74,.66);b.rbox('pin',o,(wx,wy,.08),Matrix((X,Y,Z)).transposed());return
    for i in range(n):
        x=(i+.5)/n*wx-wx/2;k=U_(.7,1.1);b.rbox('pin',o+X*x+Y*G_(0,.015),(wx/n-.008,wy*U_(.97,1.02),t),Matrix((X,Y,Z)).transposed(),(k,k*.95,k*.88))
    for s_ in(-1,1):b.rbar('blk',o-X*wx/2+Y*s_*wy*.42-Z*.06,o+X*wx/2+Y*s_*wy*.42-Z*.06,.05,.08,(.9,.9,.95));b.rbar('blk',o-Y*wy/2+X*s_*wx*.45-Z*.06,o+Y*wy/2+X*s_*wx*.45-Z*.06,.05,.08,(.9,.9,.95))
# ---------------------------------------------------------------- tubes of blue water bottles
PET=[(.95,.97,1.10),(1.05,1.10,1.22),(.80,.86,1.12),(1.12,1.18,1.18),(.88,.84,1.08),(.78,.95,1.05),(1.2,1.2,1.25),(.66,.72,1.05)];GL=[]
def crom(P,step):
    P=[V(p) for p in P];P=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];o=[]
    for i in range(1,len(P)-2):
        a,c,d,e=P[i-1:i+3];n=max(2,int((d-c).length/.02))
        for k in range(n):u=k/n;o.append((c*2+(d-a)*u+(a*2-c*5+d*4-e)*u*u+(c*3-a-d*3+e)*u**3)*.5)
    o.append(P[-2]);L=[0]
    for p,q in zip(o,o[1:]):L.append(L[-1]+(q-p).length)
    def at(l):
        l=max(0,min(L[-1],l));i=next((i for i in range(1,len(L)) if L[i]>=l),len(L)-1);t=(l-L[i-1])/(L[i]-L[i-1]+1e-9);return o[i-1].lerp(o[i],t)
    return at,L[-1]
def bottles(P,r=.135,foot=False,cuffs=()):  # the tube: bottle bodies pushed into each other, every one a little crooked, with two ribs and the hole of a handle
    at,L=crom(P,0)
    if LOD==2:b.tint=(.95,1,1.12);n=max(3,int(L/.8));b.tube('pet',[at(L*i/n) for i in range(n+1)],r,5 if 0 else 14,cap=False);return
    l=0;last=None
    while l<L-.06:
        h=min(U_(.20,.27)*QL(1,1.9,1),L-l);h=h if L-l-h>.08 else L-l;a,c=at(l-.015),at(l+h+.02);d=(c-a).normalized();d=(d+rd()*.085).normalized();u=d.orthogonal().normalized();q=Matrix.Rotation(U_(0,6.28),3,d);u=q@u;w=d.cross(u);rr=r*U_(.92,1.06);tt=b.tint=tuple(t*U_(.92,1.08) for t in R.choice(PET));n=(8 if not LITE else 7,6)[LOD];H=(c-a).length;o1,o2=R.random(),R.random()
        pr=[(0,.93),(.02,1.0),(.10,1.0),(.125,.94),(.15,1.0),(H,.93)] if LOD==0 else [(0,.93),(.05,1.0),(H,.90)]
        PP=[];UU=[];hole=R.random()<.55
        for x,k in pr:
            for j in range(n+1):
                an=2*pi*j/n;k2=k-(.13 if hole and LOD==0 and j in(0,1,n) and .13<x<H-.03 else 0);PP.append(a+d*x+(u*math.cos(an)+w*math.sin(an))*rr*k2);UU.append((j/n+o1,(x+o2)/.85))
        F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(len(pr)-1) for j in range(n)];b.add('pet',PP,F,UU,True)
        if hole:  # the handle, a dark slot with a bar
            e=u;m=a+d*(H*.56);b.tint=(.5,.5,.9);x=.045;P4=[m+e*rr*1.012+w*s1*.022+d*s2*x for s1,s2 in((-1,-1),(1,-1),(1,1),(-1,1))];f=(0,1,2,3);nf=(P4[1]-P4[0]).cross(P4[2]-P4[0]);b.add('dark',P4,[f if nf.dot(e)>0 else f[::-1]],None,False)
        elif LOD==0 and R.random()<.3:  # what is left of a label
            b.tint=R.choice([(.25,1.25,1.3),(1.5,1.5,1.5),(.3,.9,1.3)]);m0=U_(0,6);N=[];P4=[];
            for x in(H*.42,H*.72):
                for g in range(4):e=u*math.cos(m0+g*.3)+w*math.sin(m0+g*.3);P4.append(a+d*x+e*rr*1.015);N.append(e)
            F=[(g,g+1,g+5,g+4) for g in range(3)];nf=(P4[1]-P4[0]).cross(P4[4]-P4[0]);F=F if nf.dot(N[0])>0 else [f[::-1] for f in F];b.add('lab',P4,F,None,True,N)
        if LOD==0 and R.random()<.8:  # yellow cable tie
            e=(u*math.cos(q.to_euler().x*3)+w*math.sin(q.to_euler().x*3));p=a+d*U_(.05,.15)+e*rr*.98;tie(p,(e+d*G_(0,.35)+rd()*.3))
        l+=h
    for k in cuffs:  # wide collar of bottle bottoms where the tube meets the sphere
        m=8
        for i in range(QL(m,4,0)):
            p=at(k*L+(i*.075 if k<.5 else -i*.075));d=(at(k*L+(i*.075 if k<.5 else -i*.075)+.03)-at(k*L+(i*.075 if k<.5 else -i*.075)-.03)).normalized();b.tint=tuple(t*U_(.85,1.05) for t in R.choice(PET));rr=.215-.007*i;b.lathe('pet',p+rd()*.01,d+rd()*.08,[(-.022,rr*.72),(-.018,rr),(.018,rr),(.022,rr*.72)],(12,7)[LOD])
    if foot and LOD<2:
        p=V(P[-1]);b.tint=(.7,.7,.75);b.lathe('blk',V((p.x,p.y,.0)),Z,[(0,.17),(.05,.16),(.055,.04),(.14,.03),(.14,0)],12)
        if LOD==0:
            for k in range(7):a=k*51+9;b.rbar('blk',p*1+pol(.145,a,-p.z+.05),p+pol(.15,a,-p.z+.14),.02,.008,(.6,.6,.6))
def tie(p,d,l=None):
    if LOD:return
    b.tint=(1.15,.98,.16);d=V(d).normalized();p=V(p);b.tube('tie',[p-d*.01,p+d*(l or U_(.09,.22))],.0026,3,cap=False)
def dish(p,n,r=.135,cap=True):  # half a bottle: the shoulder looks outwards, its neck in the middle
    b.tint=tt=tuple(t*U_(.72,1.0) for t in R.choice(PET+[(1.25,1.28,1.25)]*2));k=r/.135
    if LOD==2:b.lathe('pet',p,n,[(0,r*1.15),(.06,.02),(.061,0)],20);return
    pr=[(-.04,.131),(0,.135),(.018,.104),(.046,.068),(.066,.032)] if LOD==0 else [(-.04,.13),(0,.135),(.06,.035)]
    b.lathe('pet',p,n,[(x*k,q*k) for x,q in pr],(10,6)[LOD],sharp=50)
    if cap:b.tint=R.choice([(.18,.30,1.05),(.12,.2,.8),(.5,.7,1.2),(.25,.4,1.1)]);b.lathe('pet',p+V(n)*.06*k,n,[(0,.033*k),(.055*k,.029*k),(.055*k,0)],(6,4)[LOD])
    else:b.tint=(.06,.07,.2);b.lathe('pet',p+V(n)*.071*k,n,[(0,.030*k),(.0005,0)],8)
CC={'r':(1.35,.10,.035),'o':(1.5,.33,.03),'y':(1.45,.80,.04),'g':(.22,1.05,.06),'b':(.03,.22,.95),'p':(1.4,.06,.52)}
def cone(p,d,c,l=.40,r=.098):  # traffic cone with its square foot against the slats
    p=V(p);d=V(d).normalized();cc=b.tint=tuple(t*U_(.85,1.08) for t in CC[c]);
    if LOD==2:b.lathe('con',p,d,[(0,r*1.25),(l,0)],18);return
    b.lathe('con',p,d,[(0,r),(.02,r*.93),(l*.97,.018),(l,.012),(l,0)],(14,6)[LOD]);u=d.orthogonal().normalized();u=Matrix.Rotation(U_(0,6),3,d)@u;w=d.cross(u);a=r*1.28
    b.rbox('con',p-d*.004,(a*2,a*2,.016),Matrix((u,w,d)).transposed(),cc,.006)
def burst(p,n,k=1):  # lime green spiky rubber flower between the bottles
    b.tint=(.72,1.35,.10)
    if LOD==2:return
    for i in range(QL(7,4,0)):
        d=(V(n)*U_(.1,1)+rd()).normalized();u=d.orthogonal().normalized()*.007;w=d.cross(u.normalized())*.007;t=p+d*U_(.06,.10)*k;b.add('con',[p+u,p-u*.5+w,p-u*.5-w,t],[(0,1,3),(1,2,3),(2,0,3)],None,False)
def cones(S,L,avoid=()):
    c,r=S
    for az,el,cc in L:d=(pol(math.cos(R2(el)),az)+Z*math.sin(R2(el))).normalized();cone(c+d*(r+.02),(d+rd()*.28).normalized(),cc,U_(.32,.44))
def scatter(S,n,mn,ok,f):  # places on the sphere at least mn apart
    c,r=S;D=[]
    for _ in range(n*60):
        a=rd()
        if ok(a) and all((a-q).length*r>mn for q in D):D.append(a);f(c+a*(r+.03),a)
        if len(D)>=n:break
    return len(D)
# ---------------------------------------------------------------- the five woven spheres
ball(S1,80,lat=.42);THIN[0]=1;ball(S2,120,.035,.055);ball(S3,96);THIN[0]=0;ball(S4,74,lat=.38);ball(S5,46,.022,.036,lat=.3)
vec=lambda *a:V(a).normalized()
c2=lambda a:(a.dot(vec(.0,-.45,.9))>.28 and not(a.z<.25 and a.x<-.45)) or (a.dot(vec(-.62,.35,-.55))>.78) or a.dot(vec(.35,.9,.15))>.62 or a.dot(vec(.15,-1,-.1))>.9
c3=lambda a:a.dot(vec(.45,-.75,.55))>.62 or a.dot(vec(.9,.1,-.2))>.80 or a.dot(vec(-.35,.85,-.25))>.66 or a.dot(vec(-.55,-.8,-.2))>.9
BN=[]
def dd(p,a):
    if R.random()<.84 or LOD==2:BN.append(a);dish(p,(a+rd()*.16).normalized(),U_(.115,.142),R.random()<.8)
    else:burst(p,a)
m2=QL(.235,.27,.52)
if LOD<2:print('dishes',scatter(S2,QL(300,210,50),m2,c2,dd),scatter(S3,QL(130,90,22),m2,c3,dd))
else:  # from far away: a patchwork of blue
    for (c,r),ok,nu,nv in((S2,c2,8,15),(S3,c3,7,12)):
        g=lambda i,j:(pol(math.cos(-pi/2+pi*i/nu),360*(j+.5*(i%2))/nv)+Z*math.sin(-pi/2+pi*i/nu))*(r+.05)
        for i in range(nu):
            for j in range(nv):
                for t in((g(i,j),g(i,j+1),g(i+1,j+(i%2))),(g(i+1,j+(i%2)),g(i,j+1),g(i+1,j+1+(i%2)))) :
                    m=(t[0]+t[1]+t[2])/3
                    if m.length<.1 or not ok(m.normalized()):continue
                    b.tint=tuple(x*U_(.55,1.15) for x in R.choice(PET));nf=(t[1]-t[0]).cross(t[2]-t[0]);b.add('pet',[c+x for x in t],[(0,1,2) if nf.dot(m)>0 else (2,1,0)],None,False)
if LOD==0:
    for S,ok in((S2,c2),(S3,c3)):scatter(S,34,.3,lambda a:ok(a),lambda p,a:burst(p+a*.02,a,1.15))
cones(S1,[(200,38,'p'),(215,62,'r'),(235,72,'g'),(290,66,'b'),(320,52,'y'),(335,45,'g'),(190,8,'y'),(182,-10,'r'),(262,-4,'r'),(235,-33,'r'),(300,-30,'p'),(318,8,'b'),(345,-38,'y'),(160,30,'o'),(140,5,'o'),(120,45,'r'),(95,15,'y'),(150,-25,'b'),(70,40,'g'),(110,-20,'p'),(40,25,'r'),(60,-10,'b'),(170,55,'g')])
cones(S4,[(262,74,'y'),(290,52,'g'),(275,80,'b'),(330,68,'r'),(318,38,'y'),(345,30,'r'),(352,6,'y'),(192,8,'g'),(200,-12,'b'),(190,-16,'y'),(235,-10,'b'),(262,8,'b'),(283,4,'g'),(247,-20,'g'),(300,-36,'y'),(225,-32,'g'),(212,-50,'g'),(330,-14,'b'),(110,12,'o'),(95,40,'y'),(75,20,'y'),(60,0,'o'),(45,35,'g'),(85,-10,'y'),(70,-32,'o'),(40,-15,'b'),(120,-25,'b'),(20,12,'g'),(100,62,'o'),(20,-30,'y'),(150,30,'g')])
cones(S5,[(90,70,'p'),(80,48,'r'),(120,30,'y'),(60,22,'o'),(100,5,'o'),(75,-8,'y'),(40,-5,'y'),(20,10,'o'),(10,-30,'y'),(150,-5,'r'),(330,30,'r'),(300,10,'p'),(345,-12,'y'),(270,0,'r'),(310,50,'g'),(95,-30,'y')])
for p,d,c in((S2[0]+vec(-.55,-.75,-.3)*1.7,(-.4,-.9,.1),'b'),(S2[0]+vec(.1,-.8,-.62)*1.7,(-.2,-1,-.3),'p'),(S2[0]+vec(.75,-.6,-.45)*1.7,(.3,-.9,.6),'o'),(S3[0]+vec(-.7,-.75,.1)*1.4,(-.5,-.8,.3),'b'),(S2[0]+vec(.85,.3,.3)*1.7,(1,.4,.3),'r')):cone(p,d,c)
# necks between the spheres: bundles of slats that swing from one to the next, over a walkway
def neck(A,B,ra,rb,mid,n,za,zb):
    (ca,a_),(cb,b_)=A,B;x=(cb-ca);x.z=0;x=x.normalized();y=Z.cross(x);pa=ca+Z*za;pb=cb+Z*zb
    for i in range(int(n*QL(1.0,.5,.22))):
        t0=U_(0,6.28);t1=t0+G_(0,.9);P=[];N=[];m=QL(8,5,3);k0=U_(.5,1.0);k1=U_(.5,1.0)
        for j in range(m+1):
            s=j/m;t=t0+(t1-t0)*s;q=(1-s)**2*ra+2*s*(1-s)*(mid*2-ra/2-rb/2)+s*s*rb;dr=y*math.cos(t)+Z*math.sin(t)*.75;P.append(pa.lerp(pb,s)+dr*q+x*(-k0*.4*(1-s)+k1*.4*s)-Z*.16*math.sin(pi*s));N.append(dr)
        strip(P,N,U_(.035,.055))
    L=(pb-pa).length;c=(pa+pb)/2
neck(S1,S2,.85,1.25,.52,46,-.50,-.95);neck(S2,S3,1.2,.95,.55,46,-.75,-.2)
AN=14.
deck(S1[0],1.75,1.75,3.43,14);deck(S2[0],2.45,2.3,3.13,-18);deck(S3[0],2.1,2.0,2.97,16);deck(S4[0],1.45,1.4,4.55,AN)
for A,B,za,zb in((S1,S2,3.30,3.05),(S2,S3,3.08,2.95)):
    x=B[0]-A[0];x.z=0;L=x.length;x=x.normalized();y=Z.cross(x);p,q=A[0]+x*A[1]*.7,B[0]-x*B[1]*.7;p.z,q.z=za,zb
    for s_ in((-.22,0,.22) if LOD<2 else (0,)):b.rbar('pin',p+y*s_,q+y*s_,QL(.18,.2,.6),.04,(.8*U_(.8,1.1),.72,.62))
    for s_ in(-1,1):b.rbar('blk',p+y*s_*.3-Z*.06,q+y*s_*.3-Z*.06,.05,.07,(.9,.9,.95))
# ---------------------------------------------------------------- legs: foot on the ground, top under the deck
def leg(f,t,z,bend):
    f=V((*f,0))-V((O.x,O.y,0));t=V((*t,0))-V((O.x,O.y,0));t.z=z;f.z=.10;d=t-f;h=V((d.x,d.y,0));h=h.normalized() if h.length>.05 else V((1,0,0));P=[t,f.lerp(t,.72)-h*bend*.6+rd()*.06,f.lerp(t,.45)-h*bend+rd()*.09,f.lerp(t,.2)+h*bend*.35+rd()*.09,f];bottles(P,.132,True)
    b.tint=(.8,.8,.85)
    if LOD<2:b.tube('blk',[V((t.x,t.y,z-.1)),V((t.x,t.y,z+.25))],.03,8);b.rbox('blk',V((t.x,t.y,z+.2)),(.16,.16,.14),None,(.8,.8,.85))
def four(c,F,k,z,bend):
    for f in F:t=(c[0]+(f[0]-c[0])*k,c[1]+(f[1]-c[1])*k);leg(f,t,z,bend*U_(.7,1.3))
F1=[(-7.82,1.25),(-7.29,-1.0),(-4.95,-.52),(-5.48,1.73)];F2=[(-4.58,1.92),(-5.54,4.79),(-2.46,5.9),(-1.5,3.0)];F3=[(-.64,1.43),(2.32,2.26),(1.36,4.94),(-1.05,4.1)]
four((-6.39,.37),F1,.66,3.30,.14);four((-3.52,3.9),F2,.62,2.98,.16);four((.5,3.18),F3,.56,2.70,.16)
for F in(F1,F2,F3):  # the steel frames that hold the feet, flat on the ground
    for i in range(4):
        p,q=V((*F[i],.03))-O,V((*F[(i+1)%4],.03))-O
        if LOD<2:b.rbar('blk',p,q,.05,.05,(1.1,1.05,1))
# ---------------------------------------------------------------- the five tubes
Tb=dict(a=[(-5.55,-.45,4.0),(-5.28,-.95,4.62),(-4.72,-1.22,4.88),(-3.75,-1.3,4.58),(-2.75,-1.5,3.82),(-1.75,-2.05,3.1),(-.85,-2.75,2.72)],b=[(-6.2,.55,5.22),(-6.1,.62,5.72),(-5.65,1.05,6.0),(-5.1,1.75,5.9),(-4.75,2.45,5.62)],c=[(-2.55,2.45,4.55),(-2.1,1.85,4.45),(-1.72,1.05,4.33),(-1.3,.2,4.16),(-.75,-.85,3.72),(-.38,-1.45,3.2),(-.2,-1.9,2.72)],
 d=[(4.15,.1,5.12),(3.55,-.22,5.42),(2.65,-.43,5.2),(1.92,-.71,4.76),(1.22,-1.17,4.11),(.9,-1.67,3.39),(.9,-2.2,2.62)],e=[(4.0,1.15,5.3),(3.88,1.41,5.69),(3.66,1.86,6.14),(2.95,2.76,5.86),(1.6,3.5,5.32),(.75,3.5,5.02),(.25,3.1,4.88)])
for k,S in (('a',S0),('b',S2),('c',S0),('d',S0)):  # run the ends into the spheres
    e=V(Tb[k][-1])-O-S[0];Tb[k].append(tuple(S[0]+e.normalized()*(S[1]-.10)+O))
for k,P in Tb.items():bottles([V(p)-O for p in P],.142,cuffs=dict(a=(0,),c=(0,)).get(k,()))
# ---------------------------------------------------------------- the tower: legs of two or three bamboo poles tied around black steel
def pole(p,q,r=.045,n=3):
    p,q=V(p),V(q);d=(q-p).normalized();u=d.orthogonal().normalized();w=d.cross(u);b.tint=(.8,.8,.85)
    if LOD<2:b.rbar('blk',p,q,.045,.045,(.8,.8,.85),up=u)
    for k in range(n if LOD<2 else 1):
        a=k*2.2+1;o=(u*math.cos(a)+w*math.sin(a))*(r+.018 if LOD<2 else 0);t=b.tint=tuple(c*U_(.85,1.1) for c in R.choice(TAN[:3]));e0,e1=U_(0,.02),U_(.97,1.0);m=QL(9,3,1);P=[p.lerp(q,e0+(e1-e0)*i/m)+o+rd()*.006*(i not in(0,m)) for i in range(m+1)]
        if LOD==0:b.tube('bam',P,r,9,uvs=1/.8);[b.lathe('bam',P[i]*.6+P[i+1]*.4,d,[(-.012,r),(0,r*1.12),(.012,r)],9) for i in range(m)]
        else:b.tube('bam',P,r if LOD<2 else .09,(11,18)[LOD-1],uvs=1/.8)
    for i in range(6):tie(p.lerp(q,U_(.1,.9))+rd()*.06,rd(),.2)
TF=[(3.75,-.52),(5.75,-.02),(5.12,2.13),(3.12,1.63)];tc=V((4.52,.82,0));TP=[]
for f in TF:
    f=V((*f,0));t=tc+(f-tc)*.52;t.z=4.55;TP.append(t-O);pole(f-O,t-O)
    b.rbox('blk',V((f.x,f.y,.015))-V((O.x,O.y,0)),(.22,.22,.03),None,(.8,.8,.85))
for i in range(4):
    b.rbar('blk',TP[i]-Z*.05,TP[(i+1)%4]-Z*.05,.06,.09,(.8,.8,.85));p,q=V((*TF[i],.03))-O,V((*TF[(i+1)%4],.03))-O
    if LOD<2:b.rbar('blk',p,q,.05,.05,(1.1,1.05,1))
# lower stand with the small sphere, its woven waist and the stairs
X5=pol(1,AN);Y5=Z.cross(X5);c5=V((5.19,3.48,0))-V((O.x,O.y,0));ZP5=2.33
for i,j in((-1,-1),(1,-1),(1,1),(-1,1)):pole(c5+X5*i*.86+Y5*j*.86,c5+X5*i*.56+Y5*j*.56+Z*ZP5,.042,2)
deck(c5,1.35,1.3,ZP5,AN)
for i,j in((-1,-1),(1,-1),(1,1),(-1,1)):  # steel posts up to the sphere
    b.tint=(.8,.8,.85);b.tube('blk',[c5+X5*i*.5+Y5*j*.5+Z*ZP5,c5+X5*i*.36+Y5*j*.36+Z*3.9],.02,(8,5,3)[LOD])
for k in range(QL(26,14,7)):  # the waist
    for s_ in(-1,1):
        t0=k/QL(26,14,7)*2*pi+.1;P=[];N=[];m=QL(9,5,3)
        for i in range(m+1):
            s=i/m;z=ZP5+.05+(4.0-ZP5)*s;r_=.74-.52*math.sin(min(1,s*1.25)*pi/2)*.72+.18*s**4;t=t0+s_*s*1.5;dr=pol(1,math.degrees(t));P.append(c5+dr*(r_+s_*.006)+Z*z);N.append(dr)
        strip(P,N,.034)
def stairs(p,q,w,n,rail=1,hr=.95):  # p: foot, q: top
    p,q=V(p),V(q);x=(q-p);x.z=0;x=x.normalized();y=Z.cross(x)
    for s_ in(-1,1):
        o=y*s_*w*.42;b.rbar('pin' if rail==2 else 'blk',p+o-Z*.03,q+o-Z*.03,.045,.12,(.5,.42,.36) if rail==2 else (.8,.8,.85),up=Z)
        if rail:
            r0,r1=p+y*s_*w*.52+Z*hr,q+y*s_*w*.52+Z*hr;b.tint=(.8,.8,.85);b.tube('blk',[p+y*s_*w*.52+x*.12,r0-x*.15-Z*.12,r0,r0.lerp(r1,.5),r1],.020,(8,5,3)[LOD])
            if LOD<2:b.tube('blk',[p+y*s_*w*.52+(q-p)*.55,r0.lerp(r1,.55)],.016,6)
    for i in range(n):
        if LOD==2 and i%2:continue
        c=p.lerp(q,(i+.5)/n);k=U_(.75,1.15);b.rbox('pin',c+Z*.04,(w*1.04,.235,.035),Matrix((y,-x,Z)).transposed(),(k,k*.94,k*.86))
        if LOD<2:
            for s_ in(-1,1):b.rbar('blk',c+y*s_*w*.40-Z*.11,c+y*s_*w*.40+Z*.02,.03,.03,(.8,.8,.85));b.rbar('blk',c+y*s_*w*.40-Z*.0-x*.11,c+y*s_*w*.40+x*.11,.03,.025,(.8,.8,.85))
stairs(V((7.72,2.72,.05))-O,c5+O*0+vec(2.5,-.7,0)*.72+Z*(ZP5-.05),.62,12)
stairs(c5-Y5*.45+Z*(ZP5+.15),tc-O+Y5*.75+Z*4.5,.60,11,0)
sd=vec(-.36,.93,0);stairs(S2[0]*1+sd*3.35-Z*(S2[0].z-.05),S2[0]+sd*1.25-Z*(S2[0].z-3.05),.66,14,2,1.0)
b.tint=(1.0,.95,.85);pole(V((8.35,3.1,0))-O,V((8.35,3.1,1.25))-O,.035,1)
# ---------------------------------------------------------------- what hangs at the front of the tower: orange baskets with cones, ribbons of pale tin plates, green net
def basket(p,d,r=.16):
    d=V(d).normalized();p=V(p);b.tint=(1.35,.42,.20)
    if LOD==2:b.lathe('con',p,d,[(0,r),(.10,0)],20);return
    b.tint=(1.5,.35,.10);u=d.orthogonal().normalized();w=d.cross(u);b.tube('con',[p+(u*math.cos(t*pi/8)+w*math.sin(t*pi/8))*r for t in range(16)],.012,5,closed=True)
    n,mm=(12,8)[LOD],(3,2)[LOD];PP=[];g=lambda i,j:p+(u*math.cos(2*pi*(j+i*.5)/n)+w*math.sin(2*pi*(j+i*.5)/n))*r*math.sqrt(max(0,1-(i/mm)**2*.9))-d*r*.75*(i/mm)
    b.tint=(1.35,.42,.22)   # the net: crossing thin bands
    for s_ in(0,1):
        for j in range(n):
            q=[g(i,j+(-i if s_ else 0)) for i in range(mm+1)];e=.0065*(1,1.8)[LOD];P=[];F=[]
            for i,x in enumerate(q):t=(q[min(i+1,mm)]-q[max(i-1,0)]).normalized();v=(x-(p-d*r*.3)).normalized().cross(t)*e;P+=[x-v,x+v]
            F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(mm)];b.add('con',P,F+[f[::-1] for f in F],None,False)
    b.tint=(.35,.09,.05);b.lathe('con',p-d*r*.70,d,[(0,r*.5),(.001,0)],10);cone(p-d*r*.5,d,'o',.20,.06)
c4=S4[0];fr=-Y5
for x,y,z in((4.25,.10,3.72),(4.50,.18,3.72),(4.45,.05,3.47),(4.72,.3,3.60),(4.78,.25,3.33),(4.52,.02,3.18),(4.70,.05,2.90),(4.55,.10,2.60),(4.66,.20,2.02),(4.52,.15,1.77)):basket(V((x,y+.15,z))-O,fr+rd()*.35-Z*.2,U_(.14,.18))
b.tint=(.9,.55,.75);b.lathe('con',c4+fr*.93+Z*-.55+X5*-.15,fr,[(0,.19),(.05,.18),(.09,.10),(.10,0)],(20,8,4)[LOD]);[cone(c4+fr*1.0+Z*(-.57+dz)+X5*(-.15+dx),fr+X5*dx*2+Z*dz*2,'o',.15,.05) for dx,dz in((0,0),(-.12,-.08),(.12,-.08),(0,.1))]
TIN=[(1.25,1.05,.62),(1.2,.80,.62),(.72,.86,.80),(1.1,1.0,.70),(.85,.95,.62)]
def ribbon(P,w=.085):  # small plates of old tin, one under the other, with an orange hose beside them
    at,L=crom(P,0);l=0
    if LOD==2:b.tint=(1.1,.95,.65);n=4;strip([at(L*i/n) for i in range(n+1)],[fr]*(n+1),.11,tint=(1.1,.95,.68));return
    st=(.10,.2)[LOD]
    while l<L:
        a,c=at(l),at(l+st*1.15);d=(c-a).normalized();n=(fr+rd()*.22);n=(n-d*n.dot(d)).normalized();v=d.cross(n);b.tint=tuple(t*U_(.85,1.1) for t in R.choice(TIN));q=[a-v*w/2,a+v*w/2,c+v*w/2,c-v*w/2]
        for s_ in(1,-1):
            f=(0,1,2,3);nf=(q[1]-q[0]).cross(q[2]-q[0]);b.add('tin',[x+n*.002*s_ for x in q],[f if nf.dot(n)*s_>0 else f[::-1]],[(0,0),(w,0),(w,st),(0,st)],False)
        l+=st
for i in range(5):  # the long ones
    x0=4.12+i*.095;ribbon([V((x0+.05,-.12,3.55))-O,V((x0,-.10,3.1))-O,V((x0+.03,-.05,2.6))-O,V((x0+.10+.03*i,-.02,2.15))-O,V((x0+.02,-.03,1.62+.05*(i%3)))-O])
    if LOD<2:b.tint=(1.45,.28,.05);b.tube('con',[V((x0+.05+.03*math.sin(t*.9+i),-.16,3.5-t*.18))-O for t in range(10)],.011,(5,3)[LOD])
for i in range(6):  # the fan over the belly of the sphere
    a=250+i*9;P=[]
    for e in(-22,-36,-50,-64,-80):d=pol(math.cos(R2(e)),a+(-80-e)*-.35)+Z*math.sin(R2(e));P.append(c4+d*1.03)
    ribbon(P,.095)
    if LOD<2 and i%2:b.tint=(1.45,.28,.05);b.tube('con',[p+fr*.03+X5*.05 for p in P],.012,(5,3)[LOD])
for i in range(QL(7,3,0)):  # grey green net rags
    x=c4+X5*(.35+.05*i)+fr*(.85-.03*i)-Z*.55;b.tint=(.62,.86,.72);b.tube('con',[x+X5*.05*math.sin(t*1.3+i)+fr*.03*math.cos(t*1.7+i)-Z*.11*t for t in range(5+i%4)],.018,5)
b.tint=(.35,1.1,.45)   # green spring between the two spheres
if LOD<2:
    p,q=S4[0]+vec(.35,.9,-.45)*.95,S5[0]+vec(-.3,-.9,.35)*.58;at,L=crom([p,p.lerp(q,.35)-Z*.16,p.lerp(q,.7)-Z*.12,q],0);x=(q-p).normalized();y=x.cross(Z).normalized();z=x.cross(y);n=QL(110,40,0);b.tube('con',[at(L*i/n)+(y*math.cos(i*(.75,1.6)[LOD])+z*math.sin(i*(.75,1.6)[LOD]))*.085 for i in range(n+1)],.009,4)
# inside the big ones: red and orange nets in the middle sphere, a knot of green bottles in the big one
for i in range(QL(9,5,2)):
    p=S3[0]+V((U_(-.45,.35),U_(-.5,.3),U_(-.55,.55)));basket(p,V((U_(-.5,.5),-1,U_(-.4,.4))),U_(.15,.24))
for i in range(QL(7,4,1)):basket(S2[0]+V((U_(-.5,.3),-.7+U_(-.2,.2),-1.0+U_(-.1,.25))),V((U_(-.5,.5),-1,.2)),.17)
for i in range(QL(14,7,2)):
    p=S2[0]+V((.35,.45,-.25))+rd()*.34;b.tint=(.10,.85,.22);b.lathe('pet',p,rd(),[(-.12,0),(-.12,.05),(.05,.05),(.09,.018),(.14,.016),(.14,0)],(10,5,5)[LOD])
for i in range(QL(16,7,0)):  # red fringe hanging under the walkway
    p=S1[0].lerp(S2[0],.35+.03*i);p.z=3.08;b.tint=(1.4,.3,.15);b.tube('con',[p,p+V((.03,-.05,-.10)),p+V((.08,-.08,-.17))],.009,4)
# pink baskets lie in front of the big sphere
for i in range(QL(5,3,0)):b.tint=(1.1,.5,.75);p=V((-4.15+i*.28,.75+.15*(i%2),.14))-O;b.lathe('con',p,V((U_(-.6,.6),-1,.4)),[(0,.02),(.02,.14),(.12,.17),(.125,.16),(.03,.12),(.025,0)],(18,8)[LOD])
# ---------------------------------------------------------------- the sphere of steel: sheets with mazes cut by laser, over a cage of poles
c0,r0=S0;SQ=V((1,1,.94));R.seed(5)
gate=vec(-.80,-.62,-.28)
def onball(d,l):q=c0+V((d.x*SQ.x,d.y*SQ.y,d.z*SQ.z))*(r0+l);q.z=max(.012,q.z);return q
def maze(a,rad,l,tt,seed,twist=0,cell=None):  # one sheet: rings with slots, little bridges and radial cuts. Every slot is a real hole
    rg=R.Random(seed);a=V(a).normalized();u=a.cross(rd()).normalized();w=a.cross(u);n=max(2,int(round(rad/(.058 if not LITE else .078,.11,.2)[LOD])));S=((26 if rad>.3 else 20 if rad>.2 else 16) if not LITE else 16,10,8)[LOD];ge=(.32,.34,.0)[LOD];ecc=rg.uniform(1.0,1.28)
    tl=(rd()*.0);P=[];F=[];idx={}
    rings=[];r_=0;hub=rad*rg.uniform(.16,.28);step=(rad*.97-hub)/n
    edges=[hub*.25,hub]
    for i in range(n):edges+=[hub+step*(i+ge),hub+step*(i+1)]
    edges[-1]=rad
    def pt(i,j):
        k=(i,j%S)
        if k not in idx:
            t=2*pi*k[1]/S;q=edges[i];x,y=math.cos(t)*q*ecc,math.sin(t)*q;d=(a+(u*x+w*y)/r0);ln=d.length;idx[k]=len(P);P.append(onball(d/ln,l+(ln-1)*r0*.45))
        return idx[k]
    for i in range(len(edges)-1):
        solid=i%2==0;cut=rg.uniform(.10,.25)
        if not solid:
            br=set(rg.sample(range(S),max(2,int(S*rg.uniform(.14,.26)))))
        for j in range(S):
            if (solid and not(0<i<len(edges)-2 and rg.random()<(.045,.0,0)[LOD])) or (not solid and (j in br or LOD==2)):F.append((pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)))
    nf=sum(((P[f[1]]-P[f[0]]).cross(P[f[2]]-P[f[0]]) for f in F),V((0,0,0)));F=F if nf.dot(a)>0 else [x[::-1] for x in F];UV_=[((p-c0).dot(u),(p-c0).dot(w)) for p in P];b.tint=tt;b.add('ste',P,F,UV_,True,[(p-c0).normalized() for p in P])
    if LOD<2:b.tint=tuple(t*.55 for t in tt);b.add('ste',[p-(p-c0).normalized()*.004 for p in P],[x[::-1] for x in F],UV_,True,[-(p-c0).normalized() for p in P])
b.tint=(.035,.035,.04)
DS=[];n0=QL(128,100,46)
for _ in range(30000):
    a=rd();rad=R.choice([.16,.2,.24,.28,.33,.38,.42]) if LOD<2 else .42
    if a.z*SQ.z*r0<-c0.z+.02 or (a-gate).length<.36:continue
    if all((a-q).length*r0>(rad+p)*(.77,.77,.62)[LOD] for q,p in DS):DS.append((a,rad))
    if len(DS)>=n0:break
if LOD==2:
    for i in range(9):
        for j in range(16):
            g=lambda i,j:c0+V((math.cos(j*pi/8)*math.cos(-1.03+2.6*i/9),math.sin(j*pi/8)*math.cos(-1.03+2.6*i/9),math.sin(-1.03+2.6*i/9)*.94))*r0;q=[g(i,j),g(i,j+1),g(i+1,j+1),g(i+1,j)];k=R.choice([.74,.82,.9,.96,.78,.88]);b.tint=(k,k,k*1.03);nf=(q[1]-q[0]).cross(q[2]-q[0]);b.add('ste',q,[(0,1,2,3) if nf.dot(q[0]-c0)>0 else (3,2,1,0)],None,True,[(t-c0).normalized() for t in q])
    DS=[]
for i,(a,rad) in enumerate(DS):
    k=U_(.82,1.12) if a.z>-.15 else U_(.62,.9);tt=R.choice([(k,k*1.01,k*1.03)]*4+[(k*.84,k*.81,k*.75)]);maze(a,rad*1.16,U_(0,.03),tt,i)
print('sheets',len(DS))
for k in range(QL(9,7,0)):P,N=arc(c0,r0-.07,pol(1,20*k+U_(-5,5)),Z.cross(pol(1,20*k)),2*pi*(r0-.07)*.99,.03);P=[V((p.x,p.y,max(.03,c0.z+(p.z-c0.z)*.94))) for p in P];b.tint=(1,.9,.75);b.tube('bam',P,.022,(6,4)[LOD],uvs=1.2)
for z in(-.5,0,.5):
    rr=math.sqrt(1-z*z)*(r0-.10);b.tint=(1,.9,.75)
    if LOD<2:b.tube('bam',[c0+pol(rr,i*18,z*r0*.94) for i in range(20)],.024,(6,4)[LOD],closed=True,uvs=1.2)
if LOD<2:b.tint=(.45,.36,.28);b.lathe('bam',V((c0.x,c0.y,.01)),Z,[(0,r0*.8),(.006,0)],20)
for i in range(QL(9,4,0)):  # yellow cushions inside
    b.tint=(1.35,.85,.08);b.rbox('con',V((c0.x-.2,c0.y,.10))+V((U_(-.40,.55),U_(-.42,.42),0)),(.5,.4,.14),Matrix.Rotation(U_(0,3),3,'Z'),None,.05)
# thin lines of light that wander over the steel
R.seed(3);LC=[(.05,.75,1),(.35,.30,1),(.10,.9,.95),(.45,.15,1)]
for i,(az,el) in enumerate(((200,25),(228,-5),(262,30),(296,-8),(325,28),(20,20),(70,0),(120,25),(160,-5))):
    d=(pol(math.cos(R2(el)),az)+Z*math.sin(R2(el))).normalized();t=d.cross(rd()).normalized();P=[]
    for k in range(26):
        P.append(d.copy());t=(t+rd()*.16+ (d.cross(t))*.55*math.sin(k*.75+i));t=(t-d*t.dot(d)).normalized();d=(d+t*.055).normalized()
        if d.z<-.66 or d.z>.93:t=-t;d=(d+t*.11).normalized()
    b.tint=LC[i%4]
    if LOD==2:P=P[::5]
    b.tube('led',[onball(p,.042) for p in (crom(P,0) and [crom(P,0)[0](crom(P,0)[1]*i/QL(44,26,5)) for i in range(QL(44,26,5)+1)])],(.0055,.011,.03)[LOD],(4,4,9)[LOD],cap=False) if LOD<2 else strip([onball(p,.05) for p in P],P,.04,m='led',tint=LC[i%4])
# ---------------------------------------------------------------- lamps (night photos): violet in the left sphere, blue in the big one, magenta tower, blue and cyan legs
NL=[];L_=lambda p,e,c,r=.08,**k:NL.append(dict(p=list(V(p)),e=e,c=list(c),r=r,**k))
VI,BL,CY,MA,PU,RE,GR,AQ=(.30,.06,1),(.04,.16,1),(.03,.55,1),(1,.03,.55),(.62,.05,1),(1,.04,.10),(.1,1,.25),(.2,.42,1)
L_(S1[0]+Z*.1,150,VI);L_(S1[0]-Z*.55,70,(.10,.10,1));L_(S2[0]+Z*.5,330,(.05,.22,1));L_(S2[0]+V((.3,-.6,-.2)),90,(.15,.9,.9));L_(S2[0]+V((-.3,0,-.9)),130,MA);L_(S3[0]+Z*.35,170,(.22,.12,1));L_(S3[0]+V((0,-.3,-.45)),80,(1,.16,.30));L_(S4[0]+Z*.35,120,(.22,.10,1));L_(S4[0]+V((0,0,-.45)),130,MA);L_(S5[0]-Z*.1,40,PU)
L_(c0+Z*.3,150,(.28,.16,1));L_(c0+V((.5,-.4,-.6)),70,CY);L_(c0+V((-.5,.2,-.4)),60,PU)
for x,y in((3.2,-1.3),(6.2,-.9),(6.9,1.2)):L_(V((x,y,.15))-O,300,MA,d=[(4.6-x)*.25,(1-y)*.25,1],a=110,b=1)
for F,c in((F1,AQ),(F2,PU),(F3,(.25,.5,1))):
    for i,f in enumerate(F):f=V((*f,0))-V((O.x,O.y,0));L_(f+Z*.35,26,c if i%2 else CY,tube=1);m=sum((V((*q,0)) for q in F),V((0,0,0)))/4-V((O.x,O.y,0));L_(f.lerp(m,.3)+Z*2.7,34,BL if i%2 else c,tube=1)
for k,c in dict(a=CY,b=RE,c=BL,d=(.26,.14,1),e=(.03,.40,1)).items():
    at,L=crom([V(p)-O for p in Tb[k]],0)
    for i in range(int(L/.75)):L_(at((i+.5)*.75),15,c,tube=1)
__import__('json').dump(NL,open('mebuyan_night.json','w'))
json_={"mul":{"pet":[.74,.86,1.08],"ste":[.80,.80,.82]},"surfaces":["bamb","pet","alum","lacq","frame","pine"],"reach":1.6,"night":"mebuyan_night.json","night_max":30,"night_gain":{"bam":2.4,"pin":2.0,"blk":2.0,"ste":1.5},"thru":{"pet":1.0,"con":.5},"materials":{"bam":["bamb",1,0,0,0,[.33,.235,.14],.78,1],"pet":["pet",1,0,0,0,[.40,.47,.60],.28,0],"ste":["alum",1.6,.14,.66,0,[.60,.61,.62],.38,2],"con":["lacq",1,.12,0,0,[.62,.62,.62],.42,0],"tin":["lacq",1,.2,.2,0,[.48,.48,.46],.5,0],"tie":["lacq",1,.2,0,0,[.7,.7,.7],.5,0],"lab":["lacq",1,.2,0,0,[.5,.5,.5],.5,0],"blk":["frame",1.1,0,.35,0,[.095,.097,.10],.6,0],"dark":["frame",1,.2,0,0,[.03,.03,.05],.7,0],"pin":["pine",1.6,0,0,0,[.40,.30,.19],.8,1],"led":[None,1,.25,0,.16,[1,1,1],.3,.36]}}
__import__('json').dump(json_,open('mebuyal.hq.json' if LITE else 'mebuyan.hq.json','w'));hdone(b,'mebuyal' if LITE else 'mebuyan')
