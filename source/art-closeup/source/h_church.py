# Church Trap, after the photographs: every board single, the bands of sheet music that burst out of the organ, organ, pulpit, pews
from herolib import *
b=H();L,Wd,HH,RI=10.0,3.0,3.1,1.95;tl=math.radians(17.9);R3=lambda a,ax:Matrix.Rotation(a,3,ax);rr=random.uniform
BK=(L*math.cos(tl)/2,0,.04);X=Matrix.Translation(BK)@Matrix.Rotation(tl,4,'Y')@Matrix.Translation((-L,0,0));XI=X.inverted();b.X=X
WC=[(.205,.158,.112)]*5+[(.155,.120,.088)]*4+[(.27,.225,.175)]*3+[(.215,.112,.048)]*2+[(.185,.088,.040),(.095,.074,.060),(.080,.064,.054),(.34,.305,.26),(.225,.175,.110)]
def wt(g=0,d=1):
    c=random.choice(WC);k=rr(.70,1.25)*d/.68;m=sum(c)/3*1.15;return tuple(min(1.9,(x*(1-g)+m*g*q)*k) for x,q in zip(c,(1.0,.985,.95)))
def plank(c,sz,R=None,t=None):b.rbox('board',c,sz,R,t or wt(),0)
def beam(p,q,w,h,t=(.17,.14,.12),up=(0,0,1)):b.rbar('board',p,q,w,h,t,up,0)
def nail(p,n):
    if LOD==0:b.tint=(.05,.042,.038);b.raw=True;n=V(n).normalized();u=n.orthogonal().normalized();w=n.cross(u);p=V(p)+n*.0012;b.add('flat',[p+u*.0055,p+w*.0055,p-u*.0055,p-w*.0055],[(0,1,2,3)],None,False);b.raw=False
WIN=[1.75+i*2.15 for i in range(4)];WW,W0,W1,WT=.31,.75,1.85,2.38
def cut(a,c,z):
    o=[(a,c)]
    for w in WIN:
        if z<W0-.02 or z>WT+.02:continue
        h=WW if z<W1 else max(0,WW*(WT-z)/(WT-W1));n=[]
        for p,q in o:
            if q<=w-h or p>=w+h:n.append((p,q));continue
            if p<w-h:n.append((p,w-h))
            if q>w+h:n.append((w+h,q))
        o=n
    return o
def row(x0,x1,put,gap):
    x=x0+rr(-1.2,0)
    while x<x1:
        l=rr(.9,2.6)*(1,1.6,2.6)[LOD];a,c=max(x,x0-rr(0,.05)),min(x+l,x1+rr(0,.07));x+=l+rr(.004,.02)
        if c-a>.14 and random.random()>gap:put(a,c)
h=(.142,.19,.45)[LOD]
for s in(-1,1):
    for r in range(int(HH/h)):
        z=(r+.5)*h
        def put(a,c):
            for p,q in cut(a,c,z):
                if q-p<.06:continue
                y=s*(Wd+rr(-.006,.014));hh=h-(rr(.004,.034) if random.random()<.8 else rr(.03,.055));plank(((p+q)/2,y,z+rr(-.008,.008)),(q-p,.024,hh),R3(rr(-.007,.007),'Y')@R3(rr(-.05,.05),'X'))
                for e in(p+.05,q-.05):
                    for k in(-.28,.28):nail((e,y+s*.0125,z+k*h),(0,s,0))
        row(0,L,put,.05)
    sl=math.hypot(Wd,RI);an=math.atan2(RI,Wd);n=int((sl+.38)/h)
    for r in range(n):
        d=r*h+.05;yy=s*d*math.cos(an);zz=HH+RI-d*math.sin(an)+.035
        def put(a,c):plank(((a+c)/2,yy,zz+rr(0,.026)),(c-a,h+rr(-.02,.02),.024),R3(-s*an+rr(-.07,.07),'X')@R3(rr(-.008,.008),'Z'),wt(.62,1.35))
        row(-.30,L+.30,put,.07)
for x,sg_ in((0,-1),(L,1)):
    for r in range(int((HH+RI)/h)):
        z=(r+.5)*h;w=Wd if z<HH else Wd*(HH+RI-z)/RI
        if w<.12:continue
        def put(a,c):
            xx=x+sg_*rr(0,.018);plank((xx,(a+c)/2,z),(.024,c-a,h-(rr(.004,.03) if random.random()<.8 else rr(.03,.05))),R3(rr(-.009,.009),'X')@R3(rr(-.05,.05),'Y'),wt(0,1.12 if x==0 else .8))
            for e in(a+.05,c-.05):
                for k in(-.28,.28):nail((xx+sg_*.0125,e,z+k*h),(sg_,0,0))
        row(-w,w,put,.06)
# ---- the black frame inside
DK=(.085,.070,.062);ns=(17,9,5)[LOD]
for i in range(ns):
    x=.06+i*(L-.12)/(ns-1)
    for s in(-1,1):
        w=min(abs(x-q) for q in WIN)
        if w<WW+.03 and LOD<2:beam((x,s*(Wd-.065),0),(x,s*(Wd-.065),W0-.03),.045,.09,DK,(0,1,0));beam((x,s*(Wd-.065),WT-.05),(x,s*(Wd-.065),HH),.045,.09,DK,(0,1,0))
        else:beam((x,s*(Wd-.065),0),(x,s*(Wd-.065),HH),.045,.09,DK,(0,1,0))
        beam((x,s*(Wd-.03),HH-.06),(x,s*.02,HH+RI-.10),.045,.12,DK)
    if i%2==0:
        beam((x,-Wd+.1,HH+.02),(x,Wd-.1,HH+.02),.045,.12,DK)
        if LOD<2:
            for s in(-1,1):beam((x+.05,s*(Wd-.08),HH-.75),(x+.05,s*(Wd-.85),HH),.045,.09,DK);beam((x+.05,s*1.35,HH+.04),(x+.05,s*.75,HH+RI*.72),.045,.09,DK)
for s in(-1,1):
    beam((0,s*(Wd-.06),.07),(L,s*(Wd-.06),.07),.10,.14,DK);beam((0,s*(Wd-.06),HH-.04),(L,s*(Wd-.06),HH-.04),.10,.08,DK)
    if LOD<2:beam((L-.09,s*2.6,.1),(L-.09,s*.9,HH-.1),.045,.11,DK)
beam((0,0,HH+RI-.06),(L,0,HH+RI-.06),.045,.16,DK)
for x in(-.03,L-.05):beam((x,-Wd,.05),(x,Wd,.05),.16,.17,(.20,.17,.15))
for y in lin(-2.4,2.4,8):
    if LOD<2:beam((L-.07,y,.1),(L-.07,y,HH+max(0,RI*(1-abs(y)/Wd))-.1),.045,.09,DK,(1,0,0));beam((.07,y,.1),(.07,y,HH+max(0,RI*(1-abs(y)/Wd))-.1),.045,.09,DK,(1,0,0))
# ---- windows: grey frame, a sunburst of glass in the point
PT=(.82,.78,.69)
for s in(-1,1):
    for w in WIN:
        y=s*(Wd+.035);P=[(w-WW,W0),(w-WW,W1),(w,WT),(w+WW,W1),(w+WW,W0)]
        for i in range(5):
            p,q=P[i],P[(i+1)%5];d=V((q[0]-p[0],q[1]-p[1])).normalized()*.02;k=rr(.85,1.1);beam((p[0]-d.x,y,p[1]-d.y),(q[0]+d.x,y,q[1]+d.y),.055,.085,tuple(c*k for c in PT),(0,1,0))
        if LOD==2:continue
        y=s*(Wd+.012);C=(w,W1+.21);dr=[(w-WW,W1-.02),(w-WW,W1),(w-WW*.5,(W1+WT)/2),(w,WT),(w+WW*.5,(W1+WT)/2),(w+WW,W1),(w+WW,W1-.02),(w+.13,W1+.05),(w,W1-.02),(w-.13,W1+.05)];CL=[(.10,.28,.62),(.60,.72,.80),(.12,.38,.70),(.55,.16,.12)]
        for i in range(len(dr)):
            p,q=dr[i],dr[(i+1)%len(dr)];b.tint=CL[i%4] if i<6 else(.68,.76,.80)
            for t in(1,-1):b.add('glas',[(C[0],y+t*.002,C[1]),(p[0],y+t*.002,p[1]),(q[0],y+t*.002,q[1])],[(0,1,2) if t>0 else (0,2,1)],None,False)
            b.tint=(.03,.03,.03);b.tube('flat',[(C[0],y,C[1]),(p[0],y,p[1])],.0045,4,cap=False)
        for t in(1,-1):b.tint=(.62,.05,.06);b.lathe('glas',(C[0],y+t*.004,C[1]),(0,t,0),[(0,.062),(.004,.055),(.005,0)],12)
        b.tint=(.03,.03,.03);b.tube('flat',[(C[0]+math.cos(a)*.064,y,C[1]+math.sin(a)*.064) for a in lin(0,2*pi,12)[:-1]],.006,4,closed=True)
# ---- the front: two brown sheets for doors, boards around them, a small gable
for y,t in((-.44,(.50,.36,.29)),(.44,(.46,.33,.27))):b.rbox('ply',(-.045,y,1.18),(.02,.86,2.36),None,t,0)
for y in(-.88,0,.88):b.rbox('ply',(-.066,y,1.18),(.022,.07,2.36),None,(.40,.27,.21),0)
for z in np.arange(.07,3.36,h):
    for s in(-1,1):
        i=.92 if z<2.37 else 0;o=1.55 if z<2.42 else 1.55*(3.42-z)/1.0
        if o-i>.07:plank((-.05+rr(-.008,.008),s*(i+o)/2,z),(.024,o-i,h-rr(.006,.02)),None,wt(0,1.1))
    if LOD==2:break
for s in(-1,1):
    beam((-.16,s*1.86,2.22),(-.16,s*.0,3.47),.30,.028,(.52,.36,.27));beam((-.08,s*1.56,0),(-.08,s*1.56,2.4),.12,.05,(.40,.27,.2),(0,1,0))
# ---- belfry: boarded foot, four posts, four little gables, a spire turned by 45 degrees with its edges on the gable tops
rz=HH+RI;cx=.95;A_=.70;Z1=rz+1.28;AP=.74;TP=3.25
for f in range(4):
    Rf=R3(f*pi/2,'Z');T=lambda x,y,z:V((cx,0,z))+Rf@V((x,y,0))
    for r in range(5):b.rbox('board',T(.68,0,rz-.42+r*.142),(.024,1.38+rr(-.03,.03),.142-rr(.004,.03)),Rf@R3(rr(-.012,.012),'X'),wt(),0)
    p=T(.62,.62,rz+.68);b.rbox('board',p,(.095,.095,1.3),Rf,wt(.3,.7),0)
    n=(6,6,2)[LOD]
    for r in range(n):  # gable boards
        k0=r/n;k1=(r+1)/n;w0=A_*(1-k0)+.03;w1=max(.02,A_*(1-k1)+.03);z0=Z1+AP*k0+.003;z1=Z1+AP*k1;P=[T(A_+q,y,z) for q in(.012,-.012) for y,z in((-w0,z0),(w0,z0),(w1,z1),(-w1,z1))];b.tint=wt();o=rr(0,3);U=[(z*1.0+o,y+o) for q in(0,1) for y,z in((-w0,z0),(w0,z0),(w1,z1),(-w1,z1))];b.add('board',P,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(3,2,6,7),(0,3,7,4)],U,False)
    a1=T(A_,0,Z1+AP);a2=V((cx,0,Z1+AP))+Rf@V((0,A_,0));co=T(A_+.02,A_+.02,Z1-.02);tip=V((cx,0,Z1+AP+TP-.74))
    def strips(p,q,r_,s_,n,inn):  # sheet p q r s cut into n boards that run from pq to sr
        for i in range(n):
            g=.006;t0,t1=i/n+g,(i+1)/n-g;Q=[p.lerp(q,t0),p.lerp(q,t1),s_.lerp(r_,t1),s_.lerp(r_,t0)];nn=(Q[1]-Q[0]).cross(Q[3]-Q[0]).normalized()
            if nn.dot(inn)<0:nn=-nn
            b.tint=wt(.15);o=rr(0,3);j=rr(-.004,.006);lo=(Q[0]+Q[1]).lerp(Q[2]+Q[3],0);ln=((Q[3]+Q[2])/2-(Q[0]+Q[1])/2).length;wd=(Q[1]-Q[0]).length;we=(Q[2]-Q[3]).length;PP=[x+nn*(e+j) for e in(.024,0) for x in Q];UU=[(o,o),(o+wd,o),(o+wd/2+we/2,o+ln),(o+wd/2-we/2,o+ln)]*2;k=(Q[1]-Q[0]).cross(Q[2]-Q[0]).dot(nn)>0;F=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)];b.add('board',PP,F if k else[x[::-1] for x in F],UU,False)
    out=Rf@V((1,1,.4));strips(co.lerp(a1,.02),co.lerp(a2,.02),a2,a1,(5,5,2)[LOD],out) if 0 else None
    k=(5,5,2)[LOD]
    for i in range(k):  # the low corner roof, a fan of boards from the corner up to the spire
        g=.012;t0,t1=i/k+g,(i+1)/k-g;Q=[co,co,a1.lerp(a2,t1),a1.lerp(a2,t0)];e=(Q[2]-Q[3]).normalized()*.012;strips(co-e,co+e,Q[2],Q[3],1,out)
    strips(a1,a2,tip+(a2-a1).normalized()*.03,tip-(a2-a1).normalized()*.03,(5,5,2)[LOD],out)
for s in(-1,1):beam((cx-.66,s*.62,Z1+.02),(cx+.66,s*.62,Z1+.02),.07,.07,DK);beam((cx+s*.62,-.66,Z1+.02),(cx+s*.62,.66,Z1+.02),.07,.07,DK)
tz=Z1+AP+TP-.74;b.tint=(.10,.10,.10);b.rod('flat',(cx,0,tz-.2),(cx,0,tz+.18),.014,6)
q=[(cx,0,tz+.14),(cx,0,tz+.32),(cx+.02,0,tz+.42)]+[(cx-.02+math.cos(a)*.17,0,tz+.60+math.sin(a)*.17) for a in lin(math.radians(-48),math.radians(190),16)];b.tint=(.86,.88,.86)
for e in((0,1.),):b.tube('flat',[V(p)+V((0,e[0],0)) for p in q],.043,10)
# ---- bands of sheet music
def cr(P,n):
    P=[V(p) for p in P];P=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];o=[]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1:i+3]
        for k in range(n):t=k/n;o.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    return o+[P[-2]]
def band(P,w,W,n=6,tw=0.):  # W: direction across the band, one or a list
    n=(n,max(2,n//2),1)[LOD];P=cr(P,n);m=len(P);W=[V(x) for x in(W if isinstance(W,list) else[W])];col=random.randrange(3)/3;o=rr(0,2);l=0;V_=[];N_=[];U_=[];K=(3,1,1)[LOD]
    for i,p in enumerate(P):
        T=(P[min(i+1,m-1)]-P[max(i-1,0)]).normalized();t=i/(m-1)*(len(W)-1);j=min(int(t),len(W)-2) if len(W)>1 else 0;a=W[j].lerp(W[j+1],t-j) if len(W)>1 else W[0];a=Matrix.Rotation(tw*i/(m-1),3,T)@a;a=(a-T*T.dot(a)).normalized();N=T.cross(a);l+=(p-P[i-1]).length if i else 0
        for k in range(K+1):e=k/K-.5;V_.append(p+a*w*e+N*(.016*(4*e*e-.5))*(1 if LOD==0 else 0));N_.append((N-a*e*.5).normalized());U_.append((col+(k/K)/3,l/.80+o))
    F=[(i*(K+1)+k,(i+1)*(K+1)+k,(i+1)*(K+1)+k+1,i*(K+1)+k+1) for i in range(m-1) for k in range(K)];v=rr(.88,1.10);b.tint=(v,v*rr(.97,1.0),v*rr(.92,1.02));b.add('music',V_,F,U_,True,N_)
    if LOD:b.add('music',V_,[f[::-1] for f in F],U_,True,[-x for x in N_])
Yv=(0,1,0);Zv=(0,0,1)
band([(1.15,-.15,rz+.35),(.75,-.55,rz+.55),(.30,-.95,rz+.70),(.02,-1.05,rz+1.05),(.12,-1.0,rz+1.50),(.02,-1.0,rz+1.95),(-.35,-.95,rz+2.12),(-.68,-.90,rz+1.92),(-.72,-.85,rz+1.55)],.27,Yv,7)
band([(1.25,.1,rz+.55),(1.75,-.25,rz+.62),(2.1,-.5,rz+.25),(2.2,-.62,rz-.22)],.27,(.3,1,.2),6)
band([(.5,.3,rz+.2),(.25,.6,rz+.55),(-.15,.85,rz+.50),(-.45,1.0,rz+.15)],.25,Yv,5)
band([(WIN[2]-.05,-Wd+.35,1.95),(WIN[2]-.08,-Wd-.10,2.02),(WIN[2]-.40,-Wd-.38,2.02),(WIN[2]-.82,-Wd-.36,1.98),(WIN[2]-1.12,-Wd-.14,1.95)],.30,Zv,6)
band([(WIN[0]+.05,Wd-.35,1.75),(WIN[0]+.05,Wd+.12,1.72),(WIN[0]-.02,Wd+.38,1.42),(WIN[0]+.02,Wd+.36,1.05),(WIN[0]-.10,Wd+.15,.78)],.28,(1,0,.1),6)
for x,y,q in((3.9,-1.15,.45),(5.6,-1.75,.40),(4.8,1.3,.4)):zr=HH+RI*(1-abs(y)/Wd);band([(x-.35,y,zr-.35),(x-.25,y,zr+.05),(x,y,zr+q*.62),(x+.28,y,zr+q*.45),(x+.40,y,zr+.02)],.22,(.1,1,-.6*(1 if y>0 else -1)),5)
b.X=None;random.seed(12)
ins=lambda p:(lambda q:X@V((min(max(q.x,.35),L-.35),min(max(q.y,-2.62),2.62),min(max(q.z,.25),HH+RI*(1-abs(min(max(q.y,-2.62),2.62))/Wd)-.30))))(XI@V(p))
OT=(3.28,0,1.80);NB=(21,14,6)[LOD]
for i in range(NB):
    f=(i+.5)/NB*2-1;y0=f*.55+rr(-.05,.05);ph=f*1.35+rr(-.15,.15);D=rr(1.5,3.4) if i%3 else rr(3.4,5.6);B_=rr(.16,.34);nn=rr(1.6,2.9);q0=rr(0,1.2);zt=rr(2.5,4.4) if D<3.4 else rr(3.2,5.0);P=[];hd=V((-math.cos(ph),math.sin(ph),0));sd=V((hd.y,-hd.x,0))
    for k in range(15):
        t=k/14;th=2*pi*nn*max(0,t-.16)+q0;e=min(1,max(0,(t-.10)*3));z=1.62+(zt-1.62)*(1-(1-t)**2.0);p=V((OT[0],y0,0))+hd*(D*t**1.35)+V((0,0,z))+(hd*(-math.sin(th))+V((0,0,math.cos(th)*.9)))*B_*e+sd*math.sin(t*4+i)*.22*t;P.append(ins(p) if t>.12 else p)
    band(P,rr(.25,.31),[sd,sd+V((0,0,rr(-.5,.5))),sd+hd*rr(-.6,.6)+V((0,0,rr(-.5,.5)))],(4,4,1)[LOD])
for s,o in((1,0),(-1,.2)):band([(3.2,s*.45,1.72),(3.05,s*.80,2.15),(2.95,s*1.10,1.85),(2.9,s*1.25,1.45),(2.9,s*1.55,1.42+o),(2.85,s*1.72,1.85),(2.8,s*1.95,2.15),(2.7,s*2.2,1.95),(2.7,s*2.12,1.62),(2.75,s*1.9,1.60)],.22,(1,0,.15),(6,4,1)[LOD])
# ---- the pole with its lumpy grey skin, and the rope that would spring the trap
top=X@V((-.05,0,-.05));ft=V((top.x-1.22,0,-.03));ax=(top-ft).normalized();u=ax.orthogonal().normalized();w=ax.cross(u);ln=(top-ft).length;random.seed(5);LP=[(rr(0,2*pi),rr(0,ln),rr(.012,.040),rr(.035,.085)) for _ in range(230)]
def pol(a,l):
    r=.090+.008*math.sin(l*5)+.006*math.sin(a*3+l*9)
    for a0,l0,hh,s_ in LP:
        if abs(l-l0)<.2:
            d=((a-a0+pi)%(2*pi)-pi)*.1;r+=hh*math.exp(-(d*d+((l-l0)*.8)**2)/(s_*s_*.45))*.62
    return ft+ax*l+(u*math.cos(a)+w*math.sin(a))*r
b.tint=(.80,.86,.98);b.surf('bark',pol,lin(0,2*pi,(30,10,5)[LOD]),lin(0,ln,(110,14,1)[LOD]),c=(ft+top)/2)
b.tint=(.10,.10,.10);b.lathe('flat',top-ax*.10,ax,[(0,.10),(.02,.125),(.12,.12),(.14,.08)],12)
b.tint=(.80,.72,.58);zr=.028;RP=[(ft.x+.11,.02,.13),(ft.x+.0,.13,.10),(ft.x-.12,.02,.09),(ft.x+.0,-.12,.10),(ft.x+.11,.02,.07),(ft.x-.05,.30,.04),(ft.x-.45,.62,zr),(ft.x-.80,1.15,zr),(ft.x-.95,1.75,zr),(ft.x-1.45,2.15,zr),(ft.x-2.05,2.20,zr),(ft.x-2.5,2.55,zr)];b.tube('rope',cr(RP,(7,3,1)[LOD]),.028,8,uvs=1)
# ---- stage: dusty pale boards, red-brown skirt
S0,S1,SY,SH=1.0,3.75,2.45,.37
for i in range((19,9,5)[LOD]):
    n=(19,9,5)[LOD];y=-SY+(i+.5)*2*SY/n;x=S0
    while x<S1:l=min(S1-x,rr(1.2,2.4));l=S1-x if S1-x-l<.4 else l;k=rr(.92,1.12);b.rbox('board',(x+l/2,y,SH-.012),(l-.004,2*SY/n-.006,.024),None,(.80*k,.78*k,.73*k),0);x+=l
for z in((.06,.18,.30) if LOD<2 else(.18,)):
    q=.115 if LOD<2 else .35
    b.rbox('board',(S0-.012,0,z),(.024,2*SY+.05,q),None,(.36*rr(.85,1.1),.13,.075),0)
    for s in(-1,1):b.rbox('board',((S0+S1)/2,s*(SY+.012),z),(S1-S0,.024,q),None,(.36*rr(.85,1.1),.13,.075),0)
# ---- pulpit: purple front, red-brown sides, sloping top
px,py,pw,pd,ph_=1.42,1.35,.98,.56,1.22;b.rbox('varn',(px-pd/2,py,SH+ph_/2),(.022,pw,ph_),None,(.34,.07,.62),0)
for s in(-1,1):
    y=py+s*(pw/2-.012);Q=[(px-pd/2+.012,SH),(px+pd/2,SH),(px+pd/2,SH+.86),(px+pd/2-.10,SH+.88),(px-pd/2+.012,SH+ph_)];b.tint=(.46,.135,.09);f=lambda x,z,y=y,s=s:(x,y+s*.012,z);b.panel('varn',f,Q,step=.2,flip=s>0,two=.024)
b.rbar('varn',(px-pd/2,py,SH+ph_+.008),(px+pd/2-.08,py,SH+.89),pw+.03,.022,(.42,.13,.085),(0,0,1),0)
for z in(SH+.02,SH+ph_-.01):b.rbox('varn',(px-pd/2-.012,py,z),(.014,pw+.02,.03),None,(.70,.62,.60),0)
# ---- the reed organ, its keys towards the pews
ox,oz=3.30,SH;OW=1.30;MH=(.40,.165,.085);M2=(.30,.115,.06);vb=lambda c,s,t=MH,bv=.008:b.rbox('varn',(ox+c[0],c[1],oz+c[2]),s,None,tuple(q*rr(.92,1.08) for q in t),bv)
vb((.16,0,.66),(.34,OW,1.32),(.34,.14,.075));vb((-.12,0,.38),(.26,OW-.10,.60),M2);vb((-.22,0,.70),(.50,OW-.02,.05));vb((.16,0,1.345),(.42,OW+.08,.05));vb((-.10,0,.045),(.40,OW,.09))
for s in(-1,1):  # carved cheeks and scrolls
    y=s*(OW/2-.03);b.tint=MH;P=[(-.42,.09),(.02,.09),(.02,1.02),(-.08,1.02),(-.12,.90),(-.24,.86),(-.44,.84),(-.47,.78),(-.42,.70),(-.28,.60),(-.22,.45),(-.25,.28),(-.38,.18)];b.panel('varn',lambda x,z,y=y,s=s:(ox+x,y+s*.03,oz+z),rpoly(P,.03),step=.2,flip=s>0,two=.06);O=rpoly(P,.03);n_=len(O);b.add('varn',[(ox+q[0],y+e*.03,oz+q[1]) for e in(-1,1) for q in O],[(i,(i+1)%n_,n_+(i+1)%n_,n_+i) for i in range(n_)],None,False)
    for c,r in(((-.41,.795),.045),((-.36,.155),.04)):b.tint=(.45,.19,.10);b.lathe('varn',(ox+c[0],y+s*.03,oz+c[1]),(0,s,0),[(0,r),(.012,r),(.018,r*.7),(.010,r*.55),(.018,r*.35),(.02,0)],14)
b.tint=(.80,.77,.68);b.rbox('flat',(ox-.36,0,oz+.738),(.15,OW-.22,.022),None,None,0)
if LOD==0:
    nk=36
    for i in range(nk):
        y=-(OW-.22)/2+(i+.5)*(OW-.22)/nk;b.raw=True;b.rbox('flat',(ox-.362,y-(OW-.22)/nk/2,oz+.7495),(.146,.0018,.001),None,(.12,.10,.08),0)
        if i%7 not in(2,6):b.rbox('flat',(ox-.325,y+(OW-.22)/nk/2,oz+.757),(.085,.013,.014),None,(.022,.02,.02),0)
    b.raw=False
    for i in range(11):y=(i-5)*.095;b.tint=(.10,.07,.05);b.lathe('varn',(ox-.20,y,oz+.86),(-1,0,.15),[(0,.009),(.05,.009),(.052,.02),(.062,.021),(.066,.0)],10);b.tint=(.85,.82,.74);b.lathe('flat',(ox-.268,y,oz+.871),(-1,0,.15),[(0,.016),(.001,0)],10)
vb((-.14,0,.86),(.06,OW-.12,.13),M2);vb((-.12,0,.945),(.14,OW-.12,.025));b.rbar('varn',(ox-.11,0,oz+.97),(ox+.02,0,oz+1.30),.78,.02,(.36,.145,.075),(0,0,1),.004)
for y in(-.52,.52):vb((-.02,y,1.12),(.03,.18,.30),(.42,.18,.09))
for s in(-1,1):
    b.tint=(.62,.40,.14)
    for k in range(3 if LOD==0 else 0):b.tube('brass',[(ox-.253,s*(.10+k*.09)+math.cos(a)*.035,oz+.60+math.sin(a)*.03) for a in lin(-pi*.2,pi*1.4,10)],.0045,4)
for z,hh in((.33,.36),):
    for y in(-.40,0,.40):vb((-.255,y,z),(.012,.34,hh),(.37,.15,.08),.004);vb((-.264,y,z),(.008,.24,hh-.10),(.27,.10,.055),.003)
for s in(-1,1):b.rbar('varn',(ox-.55,s*.17,oz+.04),(ox-.26,s*.17,oz+.15),.24,.02,(.16,.08,.06),(0,0,1),.003)
# bench with its two lyres
bx=ox-1.02;vb((-1.02,0,.56),(.36,1.02,.05),(.30,.11,.06));vb((-1.02,0,.515),(.30,.92,.05),M2)
for s in(-1,1):
    y=s*.38;b.tint=(.27,.105,.06)
    for e in(-1,1):b.tube('varn',cr([(bx+e*.13,y,oz+.50),(bx+e*.165,y,oz+.38),(bx+e*.10,y,oz+.25),(bx+e*.075,y,oz+.17),(bx+e*.17,y,oz+.07),(bx+e*.20,y,oz+.015)],(4,2,1)[LOD]),.021,8)
    b.rbar('varn',(bx-.09,y,oz+.18),(bx+.09,y,oz+.18),.03,.03,(.27,.105,.06),(0,0,1),0);b.tint=(.55,.42,.22)
    for k in range(5 if LOD==0 else 0):b.tube('brass',[(bx+(k-2)*.026,y,oz+.18),(bx+(k-2)*.030,y,oz+.50)],.003,3,cap=False)
b.rbar('varn',(bx,-.38,oz+.18),(bx,.38,oz+.18),.045,.03,(.27,.105,.06),(0,0,1),0)
# ---- pews, a question mark cut out in cream on the outer ends
PW=[(.40,.155,.066),(.35,.13,.055),(.45,.18,.08)]
for x in(-3.55,-2.45,-1.35,-.25):
    for s in(-1,1):
        y=s*1.28;t=random.choice(PW);t2=tuple(q*rr(.85,1.1) for q in t);yaw=R3(rr(-.02,.02),'Z');O=V((x,y,0));T=lambda a,c,z:O+yaw@V((a,c,z));bd=lambda c,sz,Rr=None,t=t:b.rbox('board',T(*c),sz,yaw@(Rr or Matrix.Identity(3)),tuple(q*rr(.9,1.1) for q in t),.004)
        for q,w_ in((-.10,.17),(.09,.17)):bd((q,0,.455),(w_,1.80,.028))
        for z in(.66,.86):bd((-.215-(z-.66)*.12,0,z),(.024,1.80,.125),R3(-.12,'Y'),t2)
        for e in(-1,1):
            c=T(-.05,e*.91,0);b.tint=tuple(q*.82 for q in t);Q=[(-.21,0),(.17,0),(.17,.44),(.12,.52),(-.055,.60)]+[(-.17+math.cos(a)*.115,.93+math.sin(a)*.115) for a in lin(0,pi,(8,3,2)[LOD])]+[(-.285,.60)];f=lambda px_,pz,c=c,e=e:c+yaw@V((px_,e*.016,pz));b.panel('board',f,Q,step=.3,flip=e>0,two=.032,two_tint=b.tint)
            if LOD==0:
                for i in range(len(Q)):p,q=Q[i],Q[(i+1)%len(Q)];P=[c+yaw@V((p[0],.016,p[1])),c+yaw@V((q[0],.016,q[1])),c+yaw@V((q[0],-.016,q[1])),c+yaw@V((p[0],-.016,p[1]))];b.add('board',P,[(0,1,2,3)],[(0,0),(0,.1),(.03,.1),(.03,0)],False)
            if e==s and LOD<2:
                g=[(-.17+math.cos(a)*.052,.80+.03+math.sin(a)*.052) for a in lin(math.radians(170),math.radians(-60),12)]+[(-.17,.745),(-.17,.715)]
                if s>0:g=[(-.34-p,z) for p,z in g]
                b.tint=(.74,.66,.47);f=lambda p,z,c=c,e=e:c+yaw@V((p,e*.0185,z))
                b.tube('flat',[f(p,z) for p,z in g],.0125,5);b.lathe('flat',f(-.17,.672),(0,e,0),[(-.004,.016),(.004,.015),(.007,0)],8)
hdone(b,'church-trap')
