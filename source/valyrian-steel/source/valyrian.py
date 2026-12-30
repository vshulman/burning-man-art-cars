# Valyrian Steel, Henry Chang's stainless dragster as it looks in the owner's two photos. +x forward, +y left
# Positions come from camfit.py and tri.py, which turn points seen in both photos into metres
from vic import *
import shapely.geometry as sg, shapely.ops as so
random.seed(5)
class B3(B2):
    mode=None
    def add(s,m,verts,faces,uv=None,smooth=True):
        if s.mode is not None:
            v=np.array([tuple(p) for p in verts],float); ax=s.mode if isinstance(s.mode,V) else None; c=v.mean(0); t=0
            for f in faces:
                p=v[list(f)]; n=sum(np.cross(p[i]-p[0],p[i+1]-p[0]) for i in range(1,len(p)-1)); t+=float(n@np.array(ax)) if ax is not None else float(n@(p.mean(0)-c))
            if t<0: faces=[tuple(f[::-1]) for f in faces]
        super().add(m,verts,faces,uv,smooth)
    def lathe(s,m,o,ax,prof,n=24,ref=None): q=s.mode; s.mode='vol'; super().lathe(m,o,ax,prof,n,ref); s.mode=q
    def face(s,m,P,want,uv=None,close_u=False,smooth=True): q=s.mode; s.mode=V(want); s.grid(m,P,uv,close_u=close_u,smooth=smooth); s.mode=q
    def disc(s,m,c,ax,R,n=20):
        ax=V(ax).normalized(); u=ax.orthogonal().normalized(); w=ax.cross(u); s.add(m,[V(c)+(u*math.cos(2*pi*i/n)+w*math.sin(2*pi*i/n))*R for i in range(n)],[tuple(range(n))],smooth=False)
b=B3()
C='vsteel'; HS='vhose'; PL='vplate'; DK='vdark'
M[C]=mat(C,(.66,.645,.62),.2,1); M[HS]=mat(HS,(.52,.505,.48),.32,1,nor='hose_n.png'); M[PL]=mat(PL,(.56,.55,.535),.36,1,nor='steel_n.jpg',ns=.6); M[DK]=mat(DK,(.022,.022,.023),.45,.3)
M['pod']=mat('pod',(.012,.012,.014),.10,.6); M['lamp']=mat('lamp',(.9,.45,.12),.3,0,emit=(1,.36,.03)); M['skinw']=mat('skinw',(.33,.27,.20),.85,0,nor='leather_n.jpg'); M['rope']=mat('rope',(.05,.045,.04),.85,0); M['leather']=mat('leather',(.022,.021,.021),.6,0,nor='leather_n.jpg')
S=(1,1,1); DS=(.62,.61,.59)
def tb(p,r=.013,n=6,k=4,m=C,o=None): (o or b).tube(m,[tuple(q) for q in (cat(p,k) if len(p)>2 else p)],r,n)
def ln(p,q,r=.011,n=5,m=C,o=None):
    w=o or b; t=w.tint; g=rr(.72,1.04) if m==C else 1; w.tint=tuple(c*g for c in t); w.tube(m,[tuple(p),tuple(q)],r,n,cap=False); w.tint=t
def at(P,t):
    f=max(0,min(1,t))*(len(P)-1); i=min(int(f),len(P)-2); return V(P[i]).lerp(V(P[i+1]),f-i)
def rs(P,n): # resample evenly by length
    P=[V(p) for p in P]; L=[0]
    for a,c in zip(P,P[1:]): L.append(L[-1]+(c-a).length)
    out=[]
    for t in np.linspace(0,L[-1],n):
        i=min(max(0,int(np.searchsorted(L,t))-1),len(P)-2); out.append(P[i].lerp(P[i+1],(t-L[i])/max(1e-6,L[i+1]-L[i])))
    return out
def rail(p,r,n=7,k=5): Q=[V(q) for q in cat(p,k)]; b.tube(C,Q,r,n); return Q
def zig(A,Bs,n,r=.012,post=True,m=5):
    A,Bs=rs(A,n),rs(Bs,n)
    for i in range(n):
        if post and i%2==0: ln(A[i],Bs[i],r,m)
        if i<n-1: ln(*((A[i],Bs[i+1]) if i%2==0 else (Bs[i],A[i+1])),r,m)
mir=lambda P,s:[(p[0],s*p[1],p[2]) for p in P]
# ================= hull: boat-shaped rings of truss
for s in(-1,1):
    BT=rail(mir([(2.02,.16,.21),(1.90,.46,.18),(1.77,.78,.16),(1.50,1.00,.15),(1.05,1.08,.14),(.4,1.0,.15),(-.2,.84,.19),(-.67,.70,.24)],s),.024)
    LO=rail(mir([(1.98,.24,.30),(1.80,.80,.25),(1.5,1.06,.19),(1.0,1.15,.158),(.5,1.10,.17),(.2,1.03,.22),(-.16,.96,.36),(-.4,.92,.32),(-.7,.90,.28),(-1.13,.90,.35),(-1.56,.88,.48),(-1.92,.78,.65)],s),.026)
    MD=rail(mir([(2.05,.36,.60),(1.85,.74,.57),(1.5,1.08,.47),(1.09,1.2,.42),(.67,1.15,.50),(.35,1.06,.63),(-.1,.97,.75),(-.55,.94,.65),(-.91,.95,.56),(-1.34,.93,.67),(-1.68,.88,.85),(-1.98,.72,.90)],s),.029)
    IN=rail(mir([(.62,1.0,.60),(.25,.86,.80),(0,.74,.93),(-.3,.62,.80),(-.6,.58,.69),(-1.1,.58,.68),(-1.5,.60,.82),(-2.0,.52,.93)],s),.022)
    FL=[V(p) for p in cat(mir([(1.9,.3,.17),(1.5,.72,.16),(1.0,.82,.15),(.4,.76,.16),(-.2,.62,.22),(-.67,.55,.26),(-1.3,.55,.40),(-1.95,.5,.6)],s),6)]; b.tube(C,FL,.018,6)
    zig(LO,MD,27,.0135); zig(IN,MD[22:],15,.0125); zig(FL,LO[4:],24,.010,False); zig(FL,MD,22,.010,False)
    # the open side wing with its pointed end
    U1=rail(mir([(2.10,.38,.80),(1.86,.58,.775),(1.55,.77,.745),(1.05,.98,.715),(.52,1.06,.692)],s),.029); U2=rail(mir([(2.10,.40,.56),(1.80,.62,.59),(1.45,.82,.605),(1.0,.98,.615),(.72,1.04,.655),(.52,1.06,.690)],s),.024)
    U3=rail(mir([(2.02,.24,.70),(1.55,.55,.68),(1.05,.79,.665),(.52,1.05,.688)],s),.019)
    zig(U1,U2,11,.0125); zig(U1,U3,10,.010,False); zig(U3,U2,10,.010,False)
    # neck out to the front wheels
    NT=rail(mir([(2.10,.38,.80),(2.45,.33,.875),(2.85,.27,.86),(3.25,.22,.80)],s),.024); NM=rail(mir([(2.10,.40,.56),(2.6,.31,.585),(3.25,.22,.52)],s),.020); NL=rail(mir([(1.90,.46,.18),(2.12,.36,.17),(2.30,.33,.22),(2.75,.27,.40),(3.25,.20,.38)],s),.019)
    zig(NT,NM,10,.012); zig(NM,NL,9,.011,False); ln((2.70,s*.30,.58),(2.28,s*.34,.21),.017,6); ln((2.55,s*.31,.60),(2.20,s*.36,.20),.013,6)
    # tail
    RT=rail(mir([(-1.98,.60,.92),(-2.5,.42,.80),(-3.0,.34,.92),(-3.42,.30,1.0)],s),.024); RL=rail(mir([(-1.75,.80,.55),(-2.1,.66,.44),(-2.6,.42,.38),(-3.1,.32,.40),(-3.55,.24,.44)],s),.024); RM=rail(mir([(-1.92,.78,.65),(-2.4,.50,.52),(-3.0,.36,.62),(-3.45,.30,.72)],s),.019)
    zig(RT,RM,11,.012); zig(RM,RL,10,.011,False); zig(RT,RL,8,.010,False)
    # loose lines run through the hull
    for i in range(9):
        o=rr(.05,.42); z=rr(-.02,.12); tb([(p.x,p.y*(1-o*.55),p.z+.05+z+rr(-.02,.02)) for p in [at(LO,t) for t in np.linspace(.12+rr(0,.1),.97,8)]],rr(.007,.013),5,3,random.choice([C,HS,DK]))
b.tint=DS
hw=lambda x:float(np.interp(x,[-.6,-.2,.4,1.05,1.5,1.77,1.95],[.66,.8,.94,1.02,.95,.74,.30]))
for i in range(35): # slatted floor
    y=-1.0+i*2/34; X=[x for x in np.linspace(-.6,1.93,40) if hw(x)>abs(y)]
    if len(X)>2: ln((X[0],y,.155+.05*sm(0,-.6,X[0])),(X[-1],y,.165),.012,5)
b.tint=S
for x,z,w in((1.6,.15,.9),(.9,.14,1.05),(.2,.17,.95),(-.5,.22,.72),(-1.3,.36,.60),(-1.9,.55,.55)): ln((x,-w,z),(x,w,z),.018,7)
for x,w,z in((2.45,.33,.875),(2.85,.27,.86),(3.25,.22,.80),(3.25,.22,.52),(3.25,.20,.38),(2.6,.31,.585),(2.75,.27,.40),(-2.5,.42,.80),(-3.0,.34,.92),(-3.42,.30,1.0),(-3.55,.24,.44),(-3.0,.36,.62),(-2.6,.42,.38)): ln((x,-w,z),(x,w,z),.018,7)
# ================= front axle: ring-truss arms, coils, steering rack
FX=3.59
def coil(p,q,R,r,turns,m=C,n=9,o=None):
    p,q=V(p),V(q); d=(q-p); u=d.normalized().orthogonal().normalized(); w=d.normalized().cross(u); k=int(turns*n)
    (o or b).tube(m,[p+d*(i/k)+(u*math.cos(2*pi*i/n)+w*math.sin(2*pi*i/n))*R for i in range(k+1)],r,5)
def shock(p,q,m,R=.05,turns=9):
    p,q=V(p),V(q); d=q-p; ln(p,p+d*.55,R*.55,8,PL); ln(p,q,R*.28,8,C); ln(q,q-d*.28,R*.62,8,PL); coil(p+d*.10,p+d*.80,R,R*.17,turns,m); d.normalize(); b.lathe(C,p+d*.03,d,[(0,0),(0,R*1.2),(.02,R*1.2),(.02,0)],12); b.lathe(C,q-d*.18,d,[(0,0),(0,R*1.2),(.02,R*1.2),(.02,0)],12)
for s in(-1,1):
    for z0,z1,xs in((.80,.68,1),(.40,.33,1)):
        for R,cy in((.20,.66),(.155,.36)):
            for q in(R,R-.05): b.tube(C,[(FX-.02+math.cos(a)*q*1.15,s*(cy+math.sin(a)*q),z0+(z1-z0)*(cy+math.sin(a)*q-.2)/.65) for a in np.linspace(0,2*pi,26)[:-1]],.0085,4,closed=True)
            for i in range(24): a,e=2*pi*i/24,2*pi*(i+1)/24; q0,q1=(R,R-.05) if i%2 else (R-.05,R); f=lambda a,q:(FX-.02+math.cos(a)*q*1.15,s*(cy+math.sin(a)*q),z0+(z1-z0)*(cy+math.sin(a)*q-.2)/.65); ln(f(a,q0),f(e,q1),.005,4)
        for x in(-.16,.12): tb([(FX+x,s*.20,z0),(FX-.02+x*1.3,s*.50,z0+(z1-z0)*.4),(FX,s*.90,z1)],.013,6)
        b.lathe(C,(FX,s*.86,z1-.045),(0,0,1),[(0,0),(0,.034),(.09,.034),(.09,0)],10)
    shock((FX+.10,s*.70,.40),(FX-.10,s*.30,.93),C); b.tint=DS; b.box(PL,(FX,s*.86,.50),(.10,.06,.38),bev=.012); b.box(PL,(FX,s*.90,.475),(.20,.05,.12),bev=.01); b.tint=S
    ln((FX,s*.80,.475),(FX,s*1.1,.475),.045,12,PL)
    ln((FX+.30,s*.30,.56),(FX+.18,s*.88,.52),.020,8); ln((FX+.18,s*.88,.52),(FX,s*.88,.50),.016,6)
    # bundles of bright wire arching over the front, like tendons
    for i in range(17):
        g=rr(.30,.62); b.tint=(g,g*.97,g*.93)
        t=i/16+rr(-.03,.03); y=s*(.05+.27*t); x0=3.32+rr(-.05,.10); tb([(x0+rr(-.02,.02)+.28,y*rr(.5,1.0),.50+rr(-.05,.1)),(x0+.22,y*1.2,.80+.10*math.sin(pi*t)+rr(-.02,.02)),(x0+.02,y*1.15,.93+.07*math.sin(pi*t)),(x0-.24,y*.9,.90+rr(-.02,.03)),(x0-.55,y*.7+s*.05,.72+rr(-.06,.06))],rr(.0055,.009),5,3,C if i%5 else DK)
    b.tint=(.6,.59,.57)
    for x,y in((3.42,.30),(3.30,.10),(3.18,.24)): b.lathe(PL,(x,s*y,.97),(.2,s*.5,.8),[(0,0),(0,.032),(.035,.032),(.035,0)],12)
    ln((3.42,s*.30,.98),(3.62,s*.26,.70),.026,8); b.tint=S
b.tint=DS; ln((FX+.30,-.30,.56),(FX+.30,.30,.56),.035,12,PL); 
for y in(-.27,-.09,.09,.27): b.lathe(PL,(FX+.30,y-.02,.56),(0,1,0),[(0,0),(0,.052),(.04,.052),(.04,0)],12)
b.tint=S; b.box(PL,(FX+.24,0,.46),(.12,.44,.07),bev=.01); ln((3.25,-.2,.52),(FX+.24,-.18,.46),.016,6); ln((3.25,.2,.52),(FX+.24,.18,.46),.016,6)
for i in range(7): tb([(3.2,.18-.06*i,.42),(3.5,.20-.066*i,.40+.03*(i%2)),(FX+.26,.20-.066*i,.50)],.009,5)
# spear-tipped bar across the front
f=lambda y:4.17-.14*(abs(y)/1.10)**2
T1=[(f(y),y,.72+.018*(1-(y/1.1)**2)) for y in np.linspace(-1.07,1.07,29)]; T2=[(f(y)-.02,y,.72-.075*(1-(abs(y)/1.07)**1.5)) for y in np.linspace(-1.07,1.07,29)]; T3=[(f(y)-.16*(1-(abs(y)/1.07)**1.6),y,.70) for y in np.linspace(-1.07,1.07,29)]
b.tube(C,T1,.012,6); b.tube(C,T2,.012,6); b.tube(C,T3,.010,6); zig(T1,T2,43,.0055,False,4); zig(T2,T3,37,.0055,False,4)
for s in(-1,1):
    b.lathe(C,(f(1.07),s*1.07,.72),(-.25,s,0),[(-.1,.014),(.06,.009),(.10,0)],8); ln((FX+.24,s*.2,.48),(4.03,s*.22,.70),.013,6); ln((FX+.2,s*.12,.58),(4.03,s*.12,.70),.011,6)
    c=V((4.09,s*.52,.635)); b.lathe(PL,c+V((-.09,0,0)),(1,0,0),[(0,0),(0,.03),(.03,.048),(.10,.048),(.10,.040)],16); b.disc('lamp',c+V((.006,0,0)),(1,0,0),.042,16)
# ================= pods, dash, wheel
for s in(-1,1):
    b.lathe('pod',(2.42,s*.33,1.0),(1,0,.04),[(0,0),(0,.088),(.03,.104),(.20,.102),(.31,.088),(.385,.055),(.40,0)],22); b.lathe(C,(2.415,s*.33,1.0),(-1,0,0),[(0,.092),(.012,.092),(.012,.080),(0,.080)],22); b.disc(DK,(2.410,s*.33,1.0),(-1,0,0),.080,20)
    for i in range(6): a=i*pi/3; ln((2.404,s*.33,1.0),(2.404,s*.33+math.cos(a)*.082,1.0+math.sin(a)*.082),.008,4)
    b.lathe(C,(2.402,s*.33,1.0),(-1,0,0),[(0,.022),(.012,.016),(.014,0)],10); ln((2.55,s*.33,.92),(2.52,s*.32,.86),.036,10)
ln((3.25,0,.80),(2.35,0,.90),.026,8); ln((2.35,0,.90),(2.05,0,.72),.02,7)
b.lathe(C,(2.18,.12,1.0),(-1,0,.05),[(0,0),(.01,.04),(.06,.085),(.14,.115),(.24,.118),(.32,.095),(.34,0)],20)
for x,y in((1.93,.30),(1.90,.10),(1.93,-.28)): b.tint=DS; b.lathe(PL,(x,y,.94),(-1,0,.35),[(0,0),(0,.055),(.05,.06),(.055,0)],16); b.disc(DK,(x-.057,y,.96),(-1,0,.35),.045,14); b.tint=S
b.tube(C,cat([(1.95,-.42,.76),(1.98,-.25,.90),(1.98,0,.93),(1.98,.25,.90),(1.95,.42,.76)],5),.018,7)
sc_=V((1.62,0,1.0)); ax=V((-.86,0,.50)).normalized(); st=empty('steer',tuple(sc_)); w=B3(); w.torus('leather',(0,0,0),ax,.165,.016,26,7); q=ax.orthogonal().normalized(); z_=ax.cross(q)
for i in range(3): a=i*2*pi/3+pi/2; w.tube(C,[(0,0,0),(q*math.cos(a)+z_*math.sin(a))*.16],.010,5)
w.make('steer',parent=st); ln(sc_,sc_-ax*.24,.040,12); ln(sc_-ax*.24,sc_-ax*.62,.024,8); empty('seat',(1.30,0,1.28))
# ================= five seats: cushions, rope-wrapped spines with rib tubes, a sword in each
def seat(x,y,z,lean,H,yl,kind):
    n=22; pr=[(-.06,0),(-.06,.86),(-.035,.98),(.0,1.0),(.035,.95),(.050,.74),(.046,0)]
    P=[[V((x+math.copysign(abs(math.cos(t))**.6,math.cos(t))*r*.215,y+math.copysign(abs(math.sin(t))**.6,math.sin(t))*r*.235,z+h)) for h,r in pr] for t in np.linspace(0,2*pi,n,False)]; b.mode='vol'; b.grid('leather',P,close_u=True); b.mode=None
    bx=x-.24; sp=lambda t:V((bx-lean*t+.05*math.sin(pi*t),y+yl*t,z-.10+H*t))
    b.tube('rope',[sp(t) for t in np.linspace(0,1,10)],.026,7); coil(sp(.02),sp(.98),.029,.007,15,'rope',5)
    for i in range(18):
        t=.10+.88*i/17; w=.25*(1-.35*sm(.6,1,t))*(.72+.28*sm(0,.3,t)); p=sp(t)+V((-.012,0,0)); b.tube(C,[p+V((.07*abs(u)**2,u*w,.01*abs(u))) for u in np.linspace(-1,1,6)],.0062,5)
    b.tint=(1,1,1)
    for q in(-1,1): ln(sp(.12)+V((.035,q*.10,0)),sp(.90)+V((.035,q*.085,0)),.004,4,'rope'); b.box('leather',sp(.5)+V((.045,q*.10,0)),(.010,.05,H*.72),Matrix.Rotation(-math.atan2(lean,H),3,'Y'),.003)
    d=(sp(1)-sp(.9)).normalized(); p=sp(1); side=V((0,1,0))
    if kind==0: # straight cross guard, round pommel
        b.box(PL,p+d*.03,(.022,.17,.022),bev=.004); b.tube('rope',[p+d*.04,p+d*.20],.014,7); b.lathe(PL,p+d*.20,d,[(0,.01),(.012,.024),(.035,.024),(.05,0)],10)
    elif kind==1: # curved guard
        b.tube(PL,[p+side*(u*.10)+d*(.02+.04*u*u) for u in np.linspace(-1,1,7)],.010,6); b.tube('rope',[p+d*.02,p+d*.19],.015,7); b.lathe(PL,p+d*.19,d,[(0,.012),(.015,.028),(.04,.022),(.06,.010),(.075,0)],8)
    else: # pale carved grip, the wolf-headed one
        M_='bone'; b.tube(PL,[p+side*(u*.095)+d*(.03-.025*abs(u)) for u in np.linspace(-1,1,5)],.011,6); b.tube(M_,[p+d*.03,p+d*.12,p+d*.20],[.015,.013,.017],7); b.lathe(M_,p+d*.20,d+V((.5,0,0)),[(0,.012),(.02,.030),(.05,.026),(.085,.012),(.09,0)],8)
M['bone']=mat('bone',(.52,.44,.32),.6,0)
seat(1.25,0,.50,.10,.86,0,2); 
for s in(-1,1): seat(1.0,s*.58,.46,.20,.86,s*.12,0 if s>0 else 1); seat(.42,s*.36,.56,.30,.80,s*.03,1 if s>0 else 0)
for x,y,z in((1.25,0,.44),(1.0,.58,.40),(1.0,-.58,.40),(.42,.36,.50),(.42,-.36,.50)):
    for q in(-1,1): ln((x-.15,y+q*.12,z),(x-.22,y+q*.14,.17),.013,6); ln((x+.12,y+q*.12,z),(x+.16,y+q*.14,.17),.013,6)
# ================= engine: Coyote V8, black covers, radiator behind it
b.tint=(2.0,2.0,2.05); b.box(DK,(-.92,0,.62),(.66,.42,.44),bev=.03); b.tint=(1.5,1.5,1.55)
for s in(-1,1):
    Rm=Matrix.Rotation(-s*.75,3,'X'); b.box(DK,(-.92,s*.26,.90),(.68,.22,.16),Rm,.035); b.tint=(4,4,4)
    for i in range(4): b.lathe(DK,(-.68-.16*i,s*.30,.945),(0,s*.7,.72),[(0,0),(0,.034),(.03,.034),(.035,.02),(.035,0)],10)
    b.tint=(1.5,1.5,1.55); b.tint=(.55,.42,.34)
    for i in range(4): x=-.66-.17*i; tb([(x,s*.30,.74),(x-.03,s*.46,.70),(x-.08,s*.50,.52),(x-.18,s*.52,.38),(-1.45,s*.60,.30)],.021,7,4)
    b.tint=(1.5,1.5,1.55)
b.tint=DS
for i in range(4):
    for s in(-1,1): tb([(-.68-.16*i,s*.04,1.0),(-.68-.16*i,s*.10,1.07),(-.68-.16*i,s*.17,1.0)],.032,8,3,PL)
b.tint=(1.6,1.6,1.7); b.lathe(DK,(-.55,0,.62),(1,0,0),[(0,0),(0,.13),(.03,.13),(.03,.10),(.05,.10),(.05,0)],22); b.lathe(DK,(-.55,.16,.86),(1,0,0),[(0,0),(0,.06),(.03,.06),(.03,0)],16); b.lathe(DK,(-.55,-.17,.84),(1,0,0),[(0,0),(0,.05),(.03,.05),(.03,0)],16)
b.tint=(.8,.8,.82); Rr=Matrix.Rotation(-.55,3,'Y'); b.box(PL,(-1.50,0,.96),(.07,.62,.46),Rr,.012)
b.tint=(1,1,1); b.box(DK,Rr@V((.038,0,0))+V((-1.50,0,.96)),(.004,.54,.38),Rr,.001); b.tint=S
for y in(-.24,.24): b.torus(DK,(-1.42,y*.6,.98),(1,0,.55),.13,.02,22,6)
tb([(-1.45,.26,1.12),(-1.30,.36,1.10),(-1.10,.34,.98),(-.75,.24,.98)],.024,8,5,DK); tb([(-1.48,-.26,.78),(-1.35,-.40,.66),(-1.0,-.40,.56),(-.6,-.22,.6)],.024,8,5,DK)
for s in(-1,1):
    ln((-.45,s*.62,.74),(-.62,s*.40,.98),.016,6); ln((-1.05,s*.58,.68),(-.80,s*.42,1.0),.014,6); ln((-.62,s*.58,.69),(-.80,s*.42,1.0),.014,6)
    b.lathe(PL,(-1.62,s*.34,.95),(0,0,1),[(0,0),(0,.045),(.02,.055),(.16,.055),(.17,.035),(.21,.035),(.21,0)],14)
    for i in range(6): tb([(-.45-.05*i,s*rr(.2,.4),.95),(-.40-.1*i,s*rr(.45,.62),1.05+rr(-.05,.1)),(-.9-.05*i,s*rr(.5,.6),.86+rr(-.05,.1)),(-1.5,s*rr(.4,.6),.75+rr(-.1,.1))],rr(.006,.012),5,4,random.choice([DK,DK,HS,C]))
# ================= intakes: 25 pointed pods in a heart-shaped hood, each on a ribbed pipe back to the engine
hf=[(-.56,.93,1.10),(-.49,1.02,1.21),(-.40,1.10,1.33),(-.30,1.16,1.47),(-.18,1.15,1.61),(-.08,1.09,1.75),(.04,.97,1.86),(.15,.85,1.94),(.27,.72,1.985),(.34,.55,2.0),(.39,.38,1.985),(.42,.20,1.95)]
allp=[(p,1) for p in hf]+[(p,-1) for p in hf]+[((.43,0,1.92),0)]
def pod(p,d):
    p,d=V(p),V(d).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); r=.061
    b.lathe(C,p,-d,[(0,0),(.004,.010),(.012,.010),(.016,.005),(.15,r*.98),(.165,r*1.06),(.18,r*1.06),(.18,r*.8)],14)
    for k,(h,rad,nn) in enumerate(((.055,.0075,7),(.085,.0095,8),(.118,.0115,8))):
        rr_=.005+(r*.98-.005)*(h-.016)/.134; sl=V(d)*(r*.95)+V((0,0,0))
        for i in range(nn):
            a=2*pi*(i+.5*k)/nn; e=u*math.cos(a)+w*math.sin(a); n=(e*.134+d*.046).normalized(); c=p-d*h+e*rr_+n*.0012; t=(d*.134-e*.046).normalized(); v=n.cross(t); q=[c+t*rad*1.5*math.cos(g)+v*rad*math.sin(g) for g in np.linspace(0,2*pi,6,False)]; b.mode=n; b.add(DK,q,[tuple(range(6))],smooth=False); b.mode=None
    b.lathe(DK,p-d*.18,-d,[(0,r*.62),(.27,r*.62)],10)
    for i in range(12): a=2*pi*i/12; e=(u*math.cos(a)+w*math.sin(a))*r*.90; ln(p-d*.175+e,p-d*.445+e,.0068,4)
    b.lathe(C,p-d*.44,-d,[(0,r*.7),(0,r*1.05),(.02,r*1.05),(.03,r*.92),(.07,r*.92),(.075,r*1.0),(.09,r*1.0),(.095,r*.8),(.095,0)],12); return p-d*.52
def hose(P,r,n=8,k=6,tint=S): b.tint=tint; Q=cat([tuple(p) for p in P],k); b.tube(HS,[tuple(q) for q in Q],r,n,uvs=9); b.tint=S
for i,(p,s) in enumerate(allp):
    y=p[1]*(s or 1); d=V((1,(s*.10 if p[2]<1.7 else s*.04),-.05 if p[2]>1.8 else .0)); e=pod((p[0],y,p[2]),d); m=(-.62,(s*.30 if s else 0)*(1 if p[2]<1.9 else .75),1.39); q=min(1,(p[2]-1.05)/.9); up=.03*q
    a=V((e.x-.22,e.y*1.0,e.z-.01+up)); c=V((lerp:=-1.12+.02*(i%3),e.y*.72+s*.02,e.z*.62+1.33*.38-.02)); g=V((-.92,e.y*.42+m[1]*.5,e.z*.40+1.39*.60)); hose([e,a,V(((a.x+c.x)/2-.03,(a.y+c.y)/2+s*.03,(a.z+c.z)/2+.05*q)),c,g,m],.041,7,5)
for s in(-1,0,1): # collectors and the elbows down to the engine
    c=V((-.62,s*.30,1.39)); b.lathe(C,c+V((.09,0,0)),(-1,0,0),[(0,0),(.0,.06),(.03,.10),(.14,.115),(.22,.09),(.24,0)],16); b.tint=(.9,.86,.8); tb([c+V((.0,0,-.02)),c+V((.13,0,-.06)),c+V((.14,0,-.20)),(-.62,s*.20,1.06)],.058,12,5); b.tint=(2,2,2); b.lathe(DK,c+V((.145,0,-.17)),(0,0,-1),[(0,.05),(0,.066),(.07,.066),(.07,.05)],14); b.tint=S
# truss arch that carries the pods, and its legs
def arch(o,r,sh=0): 
    H=[(q[0]-.30+sh,q[1]-o*(.5+.5*(q[2]<1.8)),q[2]-.055-o*(.9 if q[2]>1.7 else .15)) for q in hf]; return [(x,y,z) for x,y,z in H]+[(.13+sh,0,1.865-o)]+[(x,-y,z) for x,y,z in H[::-1]]
A1=[V(q) for q in cat(arch(.01,0),3)]; A2=[V(q) for q in cat(arch(.075,0,.02),3)]; b.tube(C,A1,.011,6); b.tube(C,A2,.011,6); zig(A1,A2,59,.006,False,4)
for s in(-1,1):
    tb([(-.86,s*.90,1.06),(-.80,s*.86,.92),(-.62,s*.80,.80),(-.5,s*.76,.76)],.014,6); tb([(-.38,s*1.05,1.42),(-.30,s*.96,1.10),(-.22,s*.86,.86)],.012,6)
    for o in(0,.05): tb([(-.2+o,s*(.99-o),1.72),(.02+o,s*(1.00-o),1.45),(.08+o,s*(.94-o),1.12),(-.05+o,s*(.80-o),.84)],.0085,5,6)
# ================= exhausts: 31 polished mufflers fanned over the back, hoses gathered low on each side
ml=[(-2.22,1.28,.81),(-2.26,1.29,.92),(-2.30,1.32,1.04),(-2.37,1.32,1.17),(-2.47,1.30,1.30),(-2.55,1.23,1.41),(-2.64,1.15,1.50),(-2.74,1.04,1.575),(-2.81,.91,1.62),(-2.86,.78,1.645),(-2.90,.65,1.66),(-2.93,.52,1.668),(-2.95,.39,1.67),(-2.96,.26,1.67),(-2.97,.13,1.67)]
mm=[(p,1) for p in ml]+[(p,-1) for p in ml]+[((-2.975,0,1.67),1)]; bun={1:0,-1:0}
for p,s in mm:
    y=p[1]*s; k=bun[s]; bun[s]+=1; c=V((p[0],y,p[2])); d=V((-1,0,.025)).normalized(); R=.058
    b.lathe(C,c,d,[(-.05,.030),(-.045,.034),(-.02,.034),(0,.030),(.05,R*.97),(.07,R),(.66,R),(.70,R*1.02),(.71,R*1.02),(.71,R*.90),(.60,R*.80)],14); b.disc(DK,c+d*.62,-d*-1,R*.82,12)
    t=k/15; row,col=k%4,k//4; gy=s*(.94-.055*col); G=V((-1.92-.035*col-.02*row,gy,.52+.055*row-.02*col)); H_=V((-1.62-.02*row,s*(.90-.055*col),.265+.036*row)); E=V((-1.10-.05*row,s*(.80-.05*col),.30+.03*row))
    up=c+V((.20,s*.01,-.035)); mid=V((lerp2:=(c.x*.45+G.x*.55)+.10+.10*t,y*.62+gy*.38,c.z*.55+G.z*.45+.02)); hose([c+V((.05,0,0)),up,mid,G,H_,E],.030,6,5)
def ar(r,x,drop=0): return [(x-.0,y*r,z-(1-r)*1.0-drop) for x_,y,z in ml]+[(x,0,1.67-(1-r)-drop)]+[(x,-y*r,z-(1-r)*1.0-drop) for x_,y,z in ml[::-1]]
for x in(-3.02,-3.42):
    A=[V(q) for q in ar(.93,x)[4:-4]]; Bq=[V(q) for q in ar(.86,x)[4:-4]]; b.tube(C,A,.012,6); b.tube(C,Bq,.012,6); zig(A,Bq,41,.0065,False,4)
    for s in(-1,1): ln((x,s*.62,1.50),(x+.05,s*.32,.96),.018,7); ln((x,s*1.05,1.20),(x+.05,s*.32,.90),.015,6)
for s in(-1,1): ln((-3.02,s*.78,1.43),(-3.42,s*.78,1.43),.013,6); b.box('red',(-3.58,s*.55,1.50),(.05,.035,.05),bev=.004); b.box(DK,(-3.55,s*.55,1.50),(.04,.05,.065),bev=.004); ln((-3.42,s*.55,1.50),(-3.56,s*.55,1.50),.008,5)
# ================= back axle: finned quick-change, brakes, rockers, crossed coils (2015 photos)
RX=-3.59; b.tint=(.95,.95,.95); b.box(PL,(RX-.02,0,.60),(.30,.24,.36),bev=.05); b.box(PL,(RX-.24,0,.56),(.16,.22,.42),bev=.04)
for i in range(7): b.box(PL,(RX-.33,-.084+.028*i,.56),(.03,.010,.38),bev=.003)
for a in range(8): t=a*pi/4; b.rivet(PL,(RX-.325,.105*math.copysign(min(1,abs(math.cos(t))*1.3),math.cos(t)) if abs(math.cos(t))>.1 else 0,.56+.20*math.sin(t)),(-1,0,0),.012)
b.tint=S
for s in(-1,1):
    b.lathe(C,(RX,s*.14,.62),(0,s,0),[(0,.0),(0,.16),(.025,.16),(.025,.05)],24); b.tint=(.8,.78,.74); b.box(PL,(RX-.12,s*.155,.64),(.10,.09,.24),bev=.02); b.tint=S
    ln((RX,s*.16,.63),(RX,s*.72,.665),.040,10); ln((RX,s*.42,.645),(RX,s*.72,.665),.062,12); b.tint=(1.4,1.4,1.4); b.lathe(DK,(RX,s*.30,.64),(0,s,0),[(0,.045),(.02,.06),(.03,.048),(.05,.06),(.06,.048),(.08,.06),(.09,.048),(.12,.055),(.12,.04)],12); b.tint=S
    for z0,z1,yi in((.36,.33,.18),(.98,.98,.30)):
        for x in(-.02,.45): ln((RX+x,s*yi,z0),(RX,s*.74,z1),.021,8)
    tb([(RX,s*.74,.33),(RX-.02,s*.80,.5),(RX,s*.80,.8),(RX,s*.74,.98)],.024,7); b.lathe(PL,(RX,s*.70,.665),(0,s,0),[(0,0),(0,.13),(.05,.13),(.07,.09),(.16,.09),(.16,0)],20)
    for q in(-.24,.0,.24): ln((RX-.02*0,s*.30,1.0),(RX-.10,s*(.12+abs(q)*.2),.80),.014,6)
    # rocker plate, pierced
    v=[(RX+.05,s*.30,1.02),(RX+.05,s*.72,1.10),(RX+.05,s*.34,1.34)]; P=sg.Polygon([(p[1],p[2]) for p in v]).buffer(.035); cen=P.centroid; H=P.buffer(-.055); hol=[sg.Point(cen.x+s*.05,cen.y-.02).buffer(.075),sg.Point(s*.60,1.105).buffer(.030),sg.Point(s*.36,1.27).buffer(.026),sg.Point(s*.36,1.06).buffer(.032)]
    P=P.difference(so.unary_union(hol)); cur=bpy.data.curves.new('p','CURVE')
    PLATE=[(P,RX+.05)]
    for poly_,x in PLATE:
        cur.dimensions='2D'; cur.fill_mode='BOTH'; cur.extrude=.008
        for ring in [poly_.exterior,*poly_.interiors]:
            cs=list(ring.coords)[:-1]; sp=cur.splines.new('POLY'); sp.points.add(len(cs)-1); sp.use_cyclic_u=True
            for q,(a,c) in zip(sp.points,cs): q.co=(a,c,0,1)
        o=bpy.data.objects.new('p',cur); sc.collection.objects.link(o); bpy.context.view_layer.update(); me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); b.tint=(.62,.61,.60); b.add(PL,[(x+q.co.z,q.co.x,q.co.y) for q in me.vertices],[tuple(p.vertices) for p in me.polygons],smooth=False); bpy.data.objects.remove(o)
    b.tint=S; shock((RX+.0+s*.05,s*.34,1.33),(RX+.0+s*.05,-s*.20,.98),DK,.062,9); ln((RX+.02,s*.72,1.10),(RX,s*.76,.96),.016,8,DK)
    ln((RX-.10,s*.20,.40),(RX,s*.74,.33),.030,8); tb([(-3.42,s*.30,1.0),(RX-.16,s*.26,.86),(RX-.18,s*.20,.80),(RX-.2,0,.78)],.020,7,4); ln((RX-.18,s*.20,.80),(RX-.12,s*.20,.38),.018,7); ln((RX-.16,s*.26,.86),(-3.42,s*.3,1.0),.018,7)
tb([(RX-.12,-.22,.38),(RX-.26,-.14,.33),(RX-.26,.14,.33),(RX-.12,.22,.38)],.028,8,4)
# ================= drum of flanged ports, cone of struts, stacked rings, crown gear
TX=-2.11; c=V((TX,0,0)); b.lathe(C,(TX,0,.80),(0,0,1),[(0,0),(0,.20),(.03,.20),(.03,.165),(.12,.165),(.12,.205),(.36,.205),(.36,.245),(.40,.245),(.40,.10),(.62,.10),(.62,.14),(.655,.14),(.655,0)],32)
for i in range(8):
    a=2*pi*i/8+.2; n=V((math.cos(a),math.sin(a),0)); q=c+V((0,0,1.04)); r=.075 if i%2==0 else .045; b.lathe(C,q+n*.195,n,[(0,r*.7),(.05,r*.7),(.05,r),(.075,r),(.075,r*.62),(.03,r*.6)],16); b.disc(DK,q+n*.24,n,r*.62,14)
    for j in range(8): t=2*pi*j/8; u=n.cross(V((0,0,1))); b.rivet(C,q+n*.270+(u*math.cos(t)+V((0,0,1))*math.sin(t))*r*.82,n,r*.10)
for i in range(16): a=2*pi*i/16; b.rivet(C,(TX+math.cos(a)*.225,math.sin(a)*.225,1.20),(0,0,1),.013)
for i in range(8): a=2*pi*(i+.5)/8; e=V((math.cos(a),math.sin(a),0)); ln(c+e*.22+V((0,0,1.19)),c+e.lerp(V((math.cos(a+.3),math.sin(a+.3),0)),1)*.78+V((0,0,1.50)),.021,7); ln(c+e*.22+V((0,0,1.19)),c+V((math.cos(a-.3),math.sin(a-.3),0))*.78+V((0,0,1.50)),.021,7)
b.lathe(PL,(-1.62,.28,1.40),(.9,.45,0),[(-.20,0),(-.20,.065),(-.17,.065),(-.17,.045),(.05,.045),(.05,.075),(.10,.075),(.10,.05),(.04,.045)],16); b.disc(DK,V((-1.62,.28,1.40))+V((.9,.45,0)).normalized()*.05,(.9,.45,0),.046,14)
for i in range(8): b.torus(C,(TX,0,1.485+i*.029),(0,0,1),.85-(.012 if i%2 else 0),.0115,54,5)
for i in range(12): a=2*pi*i/12; e=V((math.cos(a),math.sin(a),0)); ln(c+e*.835+V((0,0,1.475)),c+e*.835+V((0,0,1.73)),.009,5)
b.torus(C,(TX,0,1.505),(0,0,1),.70,.016,44,6)
for i in range(16): a=2*pi*i/16; e=V((math.cos(a),math.sin(a),0)); ln(c+e*.70+V((0,0,1.505)),c+e*.84+V((0,0,1.5)),.009,5)
n=104; Rc=.868 # crown gear, teeth up
for i in range(n):
    a0,a1,a2,a3=[2*pi*(i+k)/n for k in(0,.28,.55,.83)]; a4=2*pi*(i+1)/n; pr=[(a0,1.752),(a1,1.795),(a2,1.795),(a3,1.752),(a4,1.752)]
    for R,sg_ in((Rc,1),(Rc-.022,-1)):
        v=[c+V((math.cos(a)*R,math.sin(a)*R,z)) for a,z in pr]+[c+V((math.cos(a)*R,math.sin(a)*R,1.715)) for a in(a0,a4)]; m_=V((math.cos(a1),math.sin(a1),0))*sg_; b.mode=m_; b.add(PL,v,[(0,1,2,3),(5,0,3),(5,3,4,6)],smooth=False); b.mode=None
    v=[c+V((math.cos(a)*R,math.sin(a)*R,z)) for a,z in pr for R in(Rc,Rc-.022)]; b.mode=V((0,0,1)); b.add(PL,v,[(2*k,2*k+1,2*k+3,2*k+2) for k in range(4)],smooth=False); b.mode=None
b.mode=V((0,0,1)); b.grid(PL,[[c+V((math.cos(a)*r,math.sin(a)*r,1.722)) for r in(.78,Rc-.01)] for a in np.linspace(0,2*pi,49)],smooth=False); b.mode=V((0,0,-1)); b.grid(PL,[[c+V((math.cos(a)*r,math.sin(a)*r,1.716)) for r in(.78,Rc)] for a in np.linspace(0,2*pi,49)],smooth=False); b.mode=None
b.make('body')
# ================= the tourbillon: a cage that turns on the crown gear, two rolling wheels, gimbals inside
cage=empty('tb_cage',(TX,0,2.18),rz=math.radians(57)); k=B3()
def ring(o,m,c,ax,R0,R1,th,teeth=0,n=48,h=.03,ref=None):
    ax=V(ax).normalized(); u=V(ref) if ref else ax.orthogonal().normalized(); w=ax.cross(u); c=V(c); pr=[]
    if teeth:
        for i in range(teeth): pr+=[((i+f)/teeth,R1+(h if g else 0)) for f,g in((0,0),(.30,0),(.42,1),(.62,1),(.74,0))]
    else: pr=[(i/n,R1) for i in range(n)]
    N=len(pr); P=lambda t,r,z:c+ax*z+(u*math.cos(2*pi*t)+w*math.sin(2*pi*t))*r; v=[]
    for t,r in pr: v+=[P(t,R0,th/2),P(t,r,th/2),P(t,r,-th/2),P(t,R0,-th/2)]
    f=[]
    for i in range(N):
        j=(i+1)%N
        for q in range(4): p=(q+1)%4; f.append((i*4+q,i*4+p,j*4+p,j*4+q))
    # orientation check on one front face
    n_=(v[1]-v[0]).cross(v[4]-v[0]); 
    if n_.dot(ax)<0: f=[t[::-1] for t in f]
    o.add(m,v,f,smooth=False)
def plate(o,m,poly_,X,th):
    for g in (poly_.geoms if hasattr(poly_,'geoms') else [poly_]):
        cur=bpy.data.curves.new('p','CURVE'); cur.dimensions='2D'; cur.fill_mode='BOTH'; cur.extrude=th/2
        for r_ in [g.exterior,*g.interiors]:
            cs=list(r_.coords)[:-1]; sp=cur.splines.new('POLY'); sp.points.add(len(cs)-1); sp.use_cyclic_u=True
            for q,(a,e) in zip(sp.points,cs): q.co=(a,e,0,1)
        ob=bpy.data.objects.new('p',cur); sc.collection.objects.link(ob); bpy.context.view_layer.update(); me=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); o.add(m,[X@q.co for q in me.vertices],[tuple(p.vertices) for p in me.polygons],smooth=False); bpy.data.objects.remove(ob)
# four pierced arches from the hub plate down to the base ring
for i in range(4):
    a=pi/4+i*pi/2; e=V((math.cos(a),math.sin(a),0)); t=V((-math.sin(a),math.cos(a),0))
    Ps=[V(p) for p in cat([(.10,0,.71),(.34,0,.67),(.58,0,.56),(.76,0,.32),(.83,0,.05),(.84,0,-.22),(.82,0,-.42)],4)]; W=.052
    A,Bq=[[e*p.x+t*(q*W)+V((0,0,p.z)) for p in Ps] for q in(-1,1)]; k.tube(C,A,.0125,5); k.tube(C,Bq,.0125,5)
    A,Bq=rs(A,20),rs(Bq,20)
    for j in range(19): ln(*((A[j],Bq[j+1]) if j%2 else (Bq[j],A[j+1])),.0085,4,C,k)
for q in(-1,1): k.box(PL,(q*.085,0,.715),(.13,.11,.05),bev=.006)
k.box(PL,(0,0,.715),(.05,.07,.035),bev=.004)
for q in(-1,1): # plain hoops front and back
    ring(k,PL,(0,q*.81,.02),(0,1,0),.415,.465,.03,n=48); ln((-.2,q*.81,-.40),(-.3,q*.80,-.42),.014,6,C,k); ln((.2,q*.81,-.40),(.3,q*.80,-.42),.014,6,C,k)
    # name bar over the dragon wheel, plain on the far side
k.box(PL,(.975,0,0),(.030,1.04,.095),bev=.004); k.box(PL,(-.975,0,0),(.030,.80,.07),bev=.004)
for y in(-.515,.515):
    k.box(PL,(.90,y,0),(.16,.022,.09),bev=.004)
    for z in(-.028,-.01,.01,.028): k.rivet(DK,(.992,y*.965,z),(1,0,0),.006)
for word,y in(('YOU  KNOW',-.265),('NOTHING',.265)):
    k.box(DK,(.9905,y,0),(.0015,.385,.056),bev=.0004); v,p=text(word,.066,.0015); wd=max(a[0] for a in v)-min(a[0] for a in v); f_=min(1.15,.36/wd); k.mode=None; k.add(PL,[(.9925+a[2],y+a[0]*f_,a[1]) for a in v],p,smooth=False)
k.lathe(PL,(.985,0,0),(1,0,0),[(0,0),(0,.072),(.016,.072),(.016,.045),(.03,.040),(.03,0)],22); k.tint=(.62,.45,.30); k.lathe(PL,(1.01,0,0),(1,0,0),[(0,.032),(.018,.030),(.024,0)],14); k.tint=S
for i in range(8): a=2*pi*i/8; k.rivet(DK,(1.002,.058*math.cos(a),.058*math.sin(a)),(1,0,0),.007)
for y in(-.24,.24): k.tint=DS; k.box(PL,(0,y*1.9,-.03),(1.1,.05,.05),bev=.006); k.tint=S
ln((-.95,0,0),(-.62,0,0),.024,8,C,k); ln((.62,0,0),(.95,0,0),.024,8,C,k)
k.box(PL,(.45,.50,.10),(.26,.12,.13),bev=.008); k.box(PL,(-.40,-.50,.08),(.30,.12,.13),bev=.008)
ring(k,PL,(0,0,-.44),(0,0,1),.80,.855,.018,n=48)
k.make('tb_cage',parent=cage)
# dragon wheel, cut from plate: traced from the two photos
GS=1.12
px=lambda x,y:((x-440)/865,(462-y)/865)
def st_(P,w): 
    Q=[px(*p[:2]) for p in cat(P,6)]; ws=w if hasattr(w,'__len__') else [w]*len(P); W=np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(ws)),ws)/865/2
    return so.unary_union([sg.MultiPoint([sg.Point(a).buffer(r1,6).exterior.coords[j] for j in range(24)]+[sg.Point(c_).buffer(r2,6).exterior.coords[j] for j in range(24)]).convex_hull for a,c_,r1,r2 in zip(Q,Q[1:],W,W[1:])])
pg=lambda L:sg.Polygon([px(*p) for p in L]).buffer(0)
sun=sg.Polygon([(px(485,222)[0]+(.068+.007*math.cos(11*t))*math.cos(t),px(485,222)[1]+(.068+.007*math.cos(11*t))*math.sin(t)) for t in np.linspace(0,2*pi,67)[:-1]])
parts=[sun,st_([(490,160),(500,135)],[40,40]),st_([(300,430),(325,355),(365,318),(398,300)],[34,34,40,14]),st_([(365,322),(372,285),(360,262)],[26,22,8]),st_([(385,318),(400,290),(388,268)],[16,14,6]),st_([(340,325),(305,312),(275,318)],[20,14,8]),
 st_([(405,410),(425,340),(465,300),(530,300)],[44,40,34,34]),pg([(520,318),(545,262),(590,285),(578,332)]),st_([(430,410),(560,392),(645,345),(688,275),(668,205),(600,168)],[54,58,54,48,40,24]),st_([(690,300),(760,330)],[14,8]),
 st_([(232,440),(245,315),(310,228),(425,172)],[34,32,30,24]),pg([(225,500),(478,500),(470,560),(500,585),(485,625),(430,645),(365,645),(310,628),(318,596),(262,570)]),st_([(590,505),(590,600),(530,680),(440,728),(330,735)],[62,62,58,44,22]),
 st_([(668,505),(690,570),(740,600),(790,590)],[56,52,40,20]),st_([(618,705),(640,665),(690,640),(740,640)],[36,48,42,22]),st_([(450,772),(560,760),(660,720),(735,650)],[34,30,30,24]),st_([(700,560),(745,520),(760,470)],[24,18,10])]
hub=sg.Point(0,0).buffer(.062,10); inner=sg.Point(0,0).buffer(.327,40); rimo=sg.Point(0,0).buffer(.356,40).difference(sg.Point(0,0).buffer(.312,40))
teeth=[]; nT=54
for i in range(nT):
    a=2*pi*i/nT; f_=lambda r,o:(r*math.cos(a+o),r*math.sin(a+o)); teeth.append(sg.Polygon([f_(.350,-.045),f_(.362,-.038),f_(.392,-.016),f_(.392,.016),f_(.362,.038),f_(.350,.045)]))
G=so.unary_union([hub,rimo,*[p.intersection(inner) for p in parts],*teeth]); G=max(G.geoms,key=lambda g:g.area) if hasattr(G,'geoms') else G
G=__import__('shapely.affinity',fromlist=['x']).scale(G,GS,GS,origin=(0,0)); G=G.buffer(.0015,2).simplify(.0014); G=sg.Polygon(G.exterior,[h for h in G.interiors if sg.Polygon(h).area>2e-5])
print('dragon verts',len(G.exterior.coords)+sum(len(h.coords) for h in G.interiors))
# plate x runs towards the back of the car as seen from outside: local -y..+y
X=Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))
d1=empty('tb_dragon',(.915,0,0),parent=cage); w=B3(); w.tint=(1.12,1.12,1.12); plate(w,PL,G,X,.016); w.tint=(.5,.5,.5); ring(w,PL,(.0,0,0),(1,0,0),.318,.345,.024,n=54); 
for P_ in ([(590,520),(590,600),(530,680),(440,728)],[(430,410),(560,392),(645,345),(688,275),(668,205)],[(250,520),(330,600),(420,622),(470,600)],[(290,515),(360,575),(430,585),(462,560)],[(340,515),(390,548),(440,545)]): w.tint=(.45,.44,.43); w.tube(PL,[(.009,px(*q)[0]*GS,px(*q)[1]*GS) for q in cat(P_,5)],.0045,4)
w.tint=S; w.lathe(PL,(-.03,0,0),(1,0,0),[(0,0),(0,.05),(.07,.05),(.07,0)],14); w.make('tb_dragon',parent=d1)
# rosette wheel on the far side: rim, teeth, arcs crossing both ways
d2=empty('tb_rose',(-.915,0,0),parent=cage); w=B3(); ring(w,PL,(0,0,0),(1,0,0),.36,.40,.016,54,h=.038)
for q in(-1,1):
    for i in range(12):
        a0=2*pi*i/12; w.tube(C,[(q*.006,math.cos(a0+q*1.9*t)*(.05+.315*t),math.sin(a0+q*1.9*t)*(.05+.315*t)) for t in np.linspace(0,1,9)],.0085,5)
w.lathe(PL,(-.03,0,0),(1,0,0),[(0,0),(0,.06),(.06,.06),(.06,0)],16); w.make('tb_rose',parent=d2)
# outer gimbal turns on the shaft, inner one across it
md=empty('tb_mid',(0,0,0),parent=cage); w=B3(); tl=V((.55,.25,.80)).normalized()
ring(w,PL,(0,0,0),tl,.55,.62,.018,72,h=.036); ring(w,PL,tl*.055,tl,.55,.60,.014,n=54); 
for i in range(9): a=2*pi*i/9; u=tl.orthogonal().normalized(); v_=tl.cross(u); e=u*math.cos(a)+v_*math.sin(a); ln(e*.575,e*.575+tl*.055,.008,5,C,w)
ring(w,PL,tl*-.10,tl,.44,.505,.016,60,h=.03)
for i in range(3): a=2*pi*i/3; e=u*math.cos(a)+v_*math.sin(a); w.tube(PL,[e*.57,e*.40+tl*-.05,e*.46+tl*-.10],.014,5)
for q in(-1,1): ln((q*.62,0,0),tuple(tl.cross(V((0,1,0))).normalized()*q*.55),.020,7,C,w)
w.make('tb_mid',parent=md)
ic=empty('tb_in',(0,0,0),parent=md); w=B3(); t2=V((-.35,.75,.55)).normalized(); u=t2.orthogonal().normalized(); v_=t2.cross(u)
ring(w,PL,t2*.03,t2,.32,.385,.016,54,h=.028); ring(w,PL,t2*-.06,t2,.235,.29,.014,40,h=.024); ring(w,PL,t2*.10+u*.12,t2,.05,.115,.016,24,h=.022); ring(w,PL,t2*.10-u*.13+v_*.05,t2,.04,.09,.016,20,h=.02)
for i in range(6): a=2*pi*i/6; e=u*math.cos(a)+v_*math.sin(a); f_=u*math.cos(a+.9)+v_*math.sin(a+.9); w.tube(PL,[t2*.03+e*.04,t2*.03+(e*.6+f_*.4)*.20,t2*.03+f_*.33],.011,5)
w.lathe(PL,t2*-.18,t2,[(0,0),(0,.03),(.08,.045),(.30,.045),(.36,.03),(.36,0)],14); w.box(PL,(0,0,0),(.34,.05,.03),bev=.004); w.make('tb_in',parent=ic)
# ================= front fenders: overlapping scales, a ribbed wing on the outside. They steer with the wheel but don't spin
for nm,s in(('L',1),('R',-1)):
    e=empty('fender_'+nm,(FX,s*1.08,.475)); w=B3(); n=9; Y0,Y1=-.25,.26
    for i in range(n):
        a0=math.radians(42+i*(201-42)/n*.985); st=math.radians(159/n*1.75)
        def P(u,v,dr): # v 0..1 inside to outside, u 0 leading edge .. 1
            y=Y0+(Y1-Y0)*v; ld=.26*(1-abs(v-.68)/.68 if v<.68 else 1-(v-.68)/.32*.75); a=a0+(.20-ld)*(1-u)+st*u; r=.575+.042*(1-u)**1.2+.035*math.sin(pi*min(1,max(0,v)))**.7+dr; return V((math.cos(a)*r,s*y,math.sin(a)*r))
        nv,nu=9,4; O=[[P(u/nu,v/nv,0) for v in range(nv+1)] for u in range(nu+1)]; I=[[P(u/nu,v/nv,-.012) for v in range(nv+1)] for u in range(nu+1)]; md_=O[2][5].copy(); md_.y=0
        g=rr(.42,.58); w.tint=(g,g*1.0,g*1.03); w.face(PL,O,md_,[[(u*.2+i*.3,v*.12) for v in range(nv+1)] for u in range(nu+1)]); w.face(PL,I,-md_); w.tint=(.95,.95,.95); T_=V((-math.sin(a0),0,math.cos(a0))); w.face(PL,[O[0],I[0]],-T_,smooth=False)
        w.face(PL,[[O[u][nv],I[u][nv]] for u in range(nu+1)],(0,s,0),smooth=False); w.tint=S
    yo=s*.255; Q=lambda x,z,o=0:V((x,yo+s*o,z))
    A=[Q(*p) for p in cat([(.0,.02),(.01,.15),(.03,.28),(.10,.40),(.21,.50)],5)]; D=[Q(*p) for p in cat([(-.0,.02),(-.14,.0),(-.29,-.04),(-.41,-.12),(-.53,-.22)],5)]
    # membrane from the arc in to the ribs
    N=26; ins=rs(A[::-1],N//2)+rs(D,N-N//2); arc=[Q(math.cos(a)*.575,math.sin(a)*.575) for a in np.radians(np.linspace(67,203,N))]; gr=[[arc[i].lerp(ins[i],t)+V((0,s*.02*math.sin(pi*t),0)) for t in np.linspace(0,1,6)] for i in range(N)]
    uv=[[(p.x*1.4,p.z*1.4) for p in r] for r in gr]; w.face('skinw',gr,(0,s,0),uv); w.face('skinw',[[p-V((0,s*.008,0)) for p in r] for r in gr],(0,-s,0),uv)
    Bb=[Q(*p,.018) for p in cat([(.21,.50),(.06,.485),(-.06,.44),(-.18,.27),(-.36,.03),(-.53,-.22)],5)]; Cc=[Q(*p,.02) for p in cat([(-.01,.05),(-.09,.17),(-.20,.25),(-.32,.31),(-.46,.355)],5)]
    for R_,L_ in((A,15),(D,14),(Bb,24),(Cc,15)):
        w.tint=(.9,.87,.82); w.tube(PL,R_,[.030-.014*i/(len(R_)-1) for i in range(len(R_))] if R_ is not Bb else .024,8); w.tint=S
        for p,q in zip(rs(R_,L_),rs(R_,L_*3)[1::3]): 
            t=(q-p).normalized() if (q-p).length>1e-4 else V((1,0,0)); w.torus(C,p,t,.027,.0045,8,3)
    w.lathe(PL,(0,s*.10,0),(0,s,0),[(0,.0),(0,.05),(.05,.05),(.05,.095),(.075,.095),(.075,.045),(.17,.042),(.19,.03),(.19,0)],20)
    for i in range(7): a=2*pi*i/7; w.rivet(DK,(.075*math.cos(a),s*.176,.075*math.sin(a)),(0,s,0),.008)
    for a in(.5,1.6,2.7): w.tube(C,[(0,-s*.19,.0),(math.cos(a)*.30,-s*.245,math.sin(a)*.30),(math.cos(a)*.56,-s*.22,math.sin(a)*.56)],.013,6)
    w.make('fender_'+nm,parent=e)
# ================= wheels
def tyre(w,s,R,W,n,lug,rr_,skew,rows):
    a=(0,s,0); h=W/2; o=(0,0,0); w.tint=S
    w.lathe('rubber',o,a,[(-h*.75,rr_),(-h*.97,rr_*1.12),(-h,R*.80),(-h*.92,R*.925),(-h*.5,R*.955),(h*.5,R*.955),(h*.92,R*.925),(h,R*.80),(h*.97,rr_*1.12),(h*.75,rr_)],44)
    for i in range(n):
        for q in(-1,1):
            t=2*pi*(i+(.5 if q>0 else 0))/n
            for k_ in range(rows): # angled blocks meeting in the middle
                yy=(k_+.5)/rows; tt=t+skew*yy*2*pi/n; Rt=Matrix.Rotation(-tt,3,'Y'); dr=.03*(yy>.7)
                w.box('rubber',(math.cos(tt)*(R*.968-dr*R*.4),q*h*yy*.96,math.sin(tt)*(R*.968-dr*R*.4)),(R*.066,h/rows*.93,2*pi*R/n*lug),Rt@Matrix.Rotation(q*math.atan2(skew*2*pi*R/n,h)*.9,3,'X'),.006)
            tt=t+skew*2*pi/n; Rt=Matrix.Rotation(-tt,3,'Y'); w.box('rubber',(math.cos(tt)*R*.895,q*h*.985,math.sin(tt)*R*.895),(R*.12,W*.045,2*pi*R/n*lug*.8),Rt,.005)
    K='rimk'; w.lathe(K,o,a,[(h*.76,rr_*1.05),(h*.84,rr_*1.02),(h*.80,rr_*.93),(h*.55,rr_*.90),(-h*.6,rr_*.88),(-h*.6,rr_*.80)],36); w.lathe(K,o,(0,-s,0),[(h*.80,rr_*1.04),(h*.70,rr_*.95),(h*.55,rr_*.88)],24); yf=s*h*.52
    for i in range(8): # split spokes
        t=i*pi/4+.2; f=lambda r,a_,o_=0:V((math.cos(a_)*r,yf+s*o_,math.sin(a_)*r)); 
        for q in(-1,1): w.tube(K,[f(rr_*.30,t+q*.10,.0),f(rr_*.52,t+q*.12,.01),f(rr_*.72,t+q*.24,.005),f(rr_*.92,t+q*.30,.0)],[.022,.020,.017,.020],6)
        w.tube(K,[f(rr_*.52,t+.12,.012),f(rr_*.55,t,.016),f(rr_*.52,t-.12,.012)],.013,5)
    w.lathe(K,(0,yf-s*.03,0),a,[(-.04,0),(-.04,rr_*.36),(.03,rr_*.36),(.05,rr_*.22),(.085,rr_*.20),(.095,0)],22)
    for i in range(28): t=2*pi*i/28; w.rivet(C,(math.cos(t)*rr_*.975,s*h*.825,math.sin(t)*rr_*.975),a,.008)
    for i in range(8): t=i*pi/4; w.rivet(C,(math.cos(t)*rr_*.29,yf+s*.012,math.sin(t)*rr_*.29),a,.013)
M['rimk']=mat('rimk',(.02,.02,.021),.35,.5)
for n,s in(('FL',1),('FR',-1)): R=.475; e=empty('wheel_'+n,(FX,s*1.078,R)); w=B3(); tyre(w,s,R,.34,19,.62,.235,.55,2); w.make('wheel_'+n,parent=e)
for n,s in(('RL',1),('RR',-1)): R=.665; e=empty('wheel_'+n,(RX,s*1.014,R)); w=B3(); tyre(w,s,R,.50,22,.60,.285,.95,3); w.make('wheel_'+n,parent=e)
for s in(-1,1): empty('head_'+('L' if s>0 else 'R'),(4.0,s*.40,.62))
finish_('valyrian')

for o in sorted([o for o in sc.objects if o.type=='MESH'],key=lambda o:-len(o.data.polygons))[:14]: print('  ',o.name,sum(len(p.vertices)-2 for p in o.data.polygons))
