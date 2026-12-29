# Mister Fusion (listed as "Steel Lattice"): Henry Chang's stainless tube six-wheeler, 2022 look. +x forward, +y left
# Side-view positions are read off the profile still: X(px),Z(py)
from vic import *
random.seed(12)
# lib.tube winds its faces inward, and lathe follows its profile's direction: turn both outward so the baked shading and metal come out right
class B3(B2):
    mode=None
    def add(s,m,verts,faces,uv=None,smooth=True):
        if s.mode=='tube': faces=[tuple(f[::-1]) for f in faces]
        elif s.mode:
            v=np.array([tuple(p) for p in verts],float); ax=s.mode if isinstance(s.mode,V) else None; c=v.mean(0); t=0
            for f in faces:
                p=v[list(f)]; n=sum(np.cross(p[i]-p[0],p[i+1]-p[0]) for i in range(1,len(p)-1)); t+=float(n@np.array(ax)) if ax is not None else float(n@(p.mean(0)-c))
            if t<0: faces=[tuple(f[::-1]) for f in faces]
        super().add(m,verts,faces,uv,smooth)
    def tube(s,*a,**k): o=s.mode; s.mode='tube'; super().tube(*a,**k); s.mode=o
    def lathe(s,m,o,ax,prof,n=24,ref=None): q=s.mode; s.mode=V(ax).normalized() if m in('lamp','glow','paint') else 'vol'; super().lathe(m,o,ax,prof,n,ref); s.mode=q
    def shell(s,*a,**k): q=s.mode; s.mode='vol'; s.grid(*a,**k); s.mode=q
b=B3()
X=lambda p:(1010-p)*.004; Z=lambda q:(495-q)*.004
M['chrome']=mat('chrome',(.80,.79,.77),.22,1); M['pod']=mat('pod',(.035,.04,.055),.12,.9)
M['lamp']=mat('lamp',(.20,.30,.27),.2,0,emit=(.32,1,.72)); M['glow']=mat('glow',(.9,.9,.88),.2,0,emit=(1,.95,.86))
M['leather']=mat('leather',(.022,.021,.021),.5,0,nor='leather_n.jpg'); S=(1,1,1); DS=(.62,.61,.59); BK=(.07,.07,.075); C='chrome'
def tb(p,r=.013,n=6,k=4,m=C): b.tube(m,[tuple(q) for q in (cat(p,k) if len(p)>2 else p)],r,n)
def ln(p,q,r=.011,n=5,m=C): b.tube(m,[tuple(p),tuple(q)],r,n,cap=False)
def truss(A,Bs,r=.008): # zigzag between two sampled rails
    for i in range(len(A)-1): ln(A[i],Bs[i],r,5); ln(Bs[i],A[i+1],r,5)
def disc(m,c,ax,R,t,n=20): b.lathe(m,c,ax,[(-t/2,0),(-t/2,R),(t/2,R),(t/2,0)],n)
def flange(c,ax,R,L,lens=True,n=16,bolts=8):
    ax=V(ax).normalized(); c=V(c); b.lathe(C,c,ax,[(0,R*.74),(L*.8,R*.74),(L*.8,R),(L,R),(L,R*.62),(L*.6,R*.60)],n)
    e=c+ax*L*.62; u=ax.orthogonal().normalized(); w=ax.cross(u); b.lathe('lamp' if lens else 'dark',e,ax,[(0,R*.61),(.002,0)],n)
    for i in range(bolts): t=2*pi*i/bolts; b.rivet(C,c+ax*L+(u*math.cos(t)+w*math.sin(t))*R*.83,ax,R*.08)
def rib(p,q,bow,r=.0088,k=7):
    p,q,w=V(p),V(q),V(bow); b.tube(C,[p.lerp(q,t)+w*4*t*(1-t) for t in np.linspace(0,1,k)],r,5,cap=False)
def at(P,t):
    f=max(0,min(1,t))*(len(P)-1); i=min(int(f),len(P)-2); return V(P[i]).lerp(V(P[i+1]),f-i)
# ---- nose: hoops round a central prow, long ribs over the top
prow=cat([(.27,3.80),(.30,3.97),(.40,4.03),(.60,3.94),(.80,3.80),(.90,3.68)],8)
xr=lambda z:float(np.interp(z,prow[:,0],prow[:,1])); XB=2.98
wz=lambda z:.33+.13*sm(.28,.68,z)
for i in range(25):
    z=.30+i*.0235; x1=xr(z); w=wz(z); b.tube(C,[(XB+(x1-XB)*math.sin(a),w*(1 if a<=pi/2 else -1)*(1-math.sin(a)**2.3)**.72,z) for a in np.linspace(0,pi,21)],.0068,5,cap=False)
b.tube(C,[(x,0,z) for z,x in prow],.017,8)
ztop=lambda x:float(np.interp(x,[2.25,2.7,3.2,3.5,3.68,3.80],[1.03,1.02,.985,.95,.90,.86]))
wt=lambda x:.46*(1-max(0,(x-2.7)/1.12)**2.2)**.6 if x>2.7 else .46
for j in range(-8,9):
    f=j/8.3; b.tube(C,[(x,f*wt(x),ztop(x)-.13*f*f*min(1,wt(x)/.4)) for x in np.linspace(2.3,3.79,11)],.0068,5,cap=False)
for x in(2.3,2.75,3.2,3.55): b.tube(C,[(x,f*wt(x),ztop(x)-.13*f*f+.008) for f in np.linspace(-1.02,1.02,13)],.012,6)
for s in(-1,1):
    tb([(XB,s*.33,.29),(XB+.02,s*.44,.5),(XB,s*.46,.72),(XB-.1,s*.46,.90)],.013)
    for q in(.33,.72): b.tube(C,[(XB+(xr(.3+.56*t)-XB)*q,s*wz(.3+.56*t)*(1-q**2.3)**.72,.30+.56*t) for t in np.linspace(0,1,9)],.010,6)
    b.tube(C,[(XB+(xr(.285)-XB)*math.sin(a),s*wz(.285)*(1-math.sin(a)**2.3)**.72,.285) for a in np.linspace(0,pi/2,13)],.013,6)
    # side fins behind the nose
    A=[V((x,s*.47,.79)) for x in np.linspace(X(292),X(445),24)]; D=[V((x-.05,s*.55,1.05+.02*math.sin(i/7))) for i,x in enumerate(np.linspace(X(292),X(445),24))]
    for p,q in zip(A,D): rib(p,q,(0,s*.03,0),.0075,5)
    tb(A[::6]+[A[-1]],.011); tb(D[::6]+[D[-1]],.011); ln((2.3,s*.46,.9),D[-1],.011)
    # three small lamps a side
    for x,y,z in((3.74,.31,.69),(3.52,.45,.70),(3.24,.51,.71)):
        ax=V((1,s*.18,0)).normalized(); c=V((x,s*y,z)); b.lathe(C,c,ax,[(-.05,0),(-.05,.034),(.03,.042),(.036,.042),(.036,.034)],14); b.lathe('glow',c+ax*.030,ax,[(0,.035),(.006,0)],14)
    empty('head_'+('L' if s>0 else 'R'),(3.80,s*.34,.69))
# spool on the nose, microphone-like pair of discs on a post
ln((1.95,-.16,.98),(1.95,-.16,1.10),.012); disc(C,(1.985,-.16,1.15),(1,.2,0),.075,.022); disc(C,(1.915,-.16,1.15),(1,.2,0),.075,.022); disc(C,(1.95,-.16,1.15),(1,.2,0),.04,.08,14)
# ---- front bulkhead and suspension
for x in(2.86,3.30): b.torus(C,(x,0,.56),(1,0,0),.24,.013,20,6)
for i in range(10): a=2*pi*i/10; e=2*pi*(i+.5)/10; ln((2.86,.24*math.cos(a),.56+.24*math.sin(a)),(3.30,.24*math.cos(e),.56+.24*math.sin(e)),.008); ln((3.30,.24*math.cos(e),.56+.24*math.sin(e)),(2.86,.24*math.cos(a+2*pi/10),.56+.24*math.sin(a+2*pi/10)),.008)
for s in(-1,1):
    for z0,z1 in((.40,.40),(.66,.60)):
        for x in(2.92,3.26):
            U=[V((x,s*.24,z0+.02)).lerp(V((3.11,s*.70,z1+.02)),t) for t in np.linspace(0,1,6)]; L_=[V((x,s*.24,z0-.035)).lerp(V((3.11,s*.70,z1-.01)),t)+V((0,0,-.02*math.sin(pi*t))) for t in np.linspace(0,1,6)]
            b.tube(C,U,.010,6); b.tube(C,L_,.010,6); truss(U,L_,.006)
    p,q=V((3.06,s*.60,.44)),V((3.0,s*.27,.86)); ln(p,q,.017,8); b.tint=DS
    b.tube(C,[p.lerp(q,.25+.55*i/54)+((q-p).orthogonal().normalized()*math.cos(i*.785)+(q-p).normalized().cross((q-p).orthogonal().normalized())*math.sin(i*.785))*.034 for i in range(55)],.006,4); b.tint=S
    ln((2.80,s*.20,.50),(2.90,s*.70,.50),.011)
# ---- chassis: two bottom rails, two sweeping upper rails, laced together
xs=np.linspace(2.85,-2.95,24)
for s in(-1,1):
    lo=[V((x,s*np.interp(x,[-3,-2,0,2,2.9],[.36,.42,.42,.36,.24]),np.interp(x,[-3,-2.4,-1.8,2,2.9],[.62,.42,.33,.31,.36]))) for x in xs]
    up=[V((x,s*np.interp(x,[-3,-1.6,-.6,.6,1.5,2.4,2.9],[.36,.40,.36,.30,.28,.36,.24]),np.interp(x,[-3,-2.2,-1.5,-.7,.2,.9,2.4,2.9],[.90,.98,.88,.70,.66,.72,.80,.76]))) for x in xs]
    b.tube(C,lo,.021,7); b.tube(C,up,.018,7); truss(lo,up,.010)
    # cockpit hoop rails, nose to chamber
    T1=[tuple(p) for p in cat([(2.3,s*.44,1.02),(1.75,s*.34,1.07),(1.15,s*.24,1.10),(.60,s*.20,1.12),(.25,s*.20,1.16)],4)]; b.tube(C,T1,.015,7)
    T2=[at([(2.3,s*.36,.82),(1.4,s*.28,.80),(.25,s*.22,.80)],t) for t in np.linspace(0,1,9)]; T1s=[at(T1,t) for t in np.linspace(0,1,9)]; truss(T1s,T2,.009)
for x,z in((2.2,.31),(1.3,.31),(.4,.32),(-.5,.33),(-1.5,.33),(-2.3,.41)): ln((x,-.42,z),(x,.42,z),.018,7)
b.tint=DS
for i in range(13): y=-.33+i*.055; ln((2.1,y,.335),(.45,y,.335),.012,5)
b.tint=S
# ---- running boards: slatted steps, front ones low, back ones a step up
for s in(-1,1):
    for x0,x1,z,y0,y1 in((X(540),X(862),.335,.50,1.02),(X(862),X(1022),.545,.50,1.02)):
        b.tint=DS
        for i in range(10): y=s*(y0+.03+i*(y1-y0-.06)/9); ln((x0,y,z),(x1,y,z),.013,5)
        b.tint=S; y0_,y1_=s*(y0-.08),s*y1
        for x in(x0,x1): ln((x,y0_,z-.018),(x,y1_,z-.018),.017,7)
        ln((x0,y1_,z-.004),(x1,y1_,z-.004),.021,8)
    ln((X(500),s*.36,.74),(X(540),s*1.02,.33),.018,7); ln((X(862),s*1.02,.33),(X(862),s*1.02,.55),.018,7); ln((X(780),s*1.02,.33),(X(862),s*1.02,.55),.016,7); ln((X(862),s*.42,.70),(X(862),s*1.02,.55),.014,6); ln((X(600),s*.42,.33),(X(540),s*1.0,.33),.016,7)
    # bolted port ring below each front seat
    c=V((X(760),s*.64,.455)); a=(0,s,0); b.lathe(C,c,a,[(-.015,.10),(-.015,.155),(.015,.155),(.015,.10),(-.015,.10)],24)
    for i in range(12): t=2*pi*i/12; b.rivet('dark',c+V((math.cos(t)*.128,s*.015,math.sin(t)*.128)),a,.012)
# ---- seats: saddle, spine and ribs, shield headrest
def seat(x,y,z,lean,H,hz):
    b.tint=S; n=22; pr=[(-.03,.0),(-.03,.80),(-.012,.97),(.012,1.0),(.034,.93),(.044,.70),(.040,0)]
    b.shell('leather',[[V((x+math.cos(t)*r*.225,y+math.sin(t)*r*(.215-.05*math.cos(t)),z+h)) for h,r in pr] for t in np.linspace(0,2*pi,n,False)],close_u=True); b.tint=S
    bx=x-.21; sp=lambda t:V((bx-lean*t+.03*math.sin(pi*t),y,z-.02+H*t))
    for q in(-1,1): b.tube(C,[sp(t)+V((-.012,q*.014,0)) for t in np.linspace(0,1.0,9)],.010,6)
    for i in range(17):
        t=.05+.93*i/16; w=.12+.09*sm(.1,.75,t)-.025*sm(.85,1,t); p=sp(t); b.tube(C,[p+V((.085*abs(u)**2.2,u*w,.012*abs(u))) for u in np.linspace(-1,1,9)],.0085,5)
    p=sp(1); b.tube(C,[p,p+V((-.015,0,hz))],.012,6)
    b.tint=S; c=p+V((-.01,0,hz+.02)); O=[(-.045,-.12),(.045,-.12),(.088,.02),(.080,.10),(.03,.125),(-.03,.125),(-.080,.10),(-.088,.02)]
    b.shell('leather',[[c+V((h,u*k,v*k)) for h,k in((-.03,0),(-.03,.85),(-.018,1),(.018,1),(.034,.85),(.036,0))] for u,v in O],close_u=True); b.tint=S
    for q in(-1,1): ln((x+.10,y+q*.09,z-.03),(x+.16,y+q*.13,z-.27),.013); ln((x-.12,y+q*.09,z-.03),(x-.02,y+q*.13,z-.27),.013)
for s in(-1,1): seat(X(765),s*.52,Z(335),.16,.62,.05); seat(X(1040),s*.56,Z(250),.17,.62,.05); ln((X(1040),s*.50,.68),(X(1040),s*.36,.70),.02,7)
# ---- dash box, teardrop pod, steering
b.tint=(.55,.54,.52); b.box('alu',(2.08,.16,.86),(.26,.62,.15),bev=.015); b.tint=S
b.lathe(C,(2.08,.47,.86),(0,1,0),[(0,.05),(.02,.05),(.02,.03),(.01,0)],14)
c=V((1.78,.20,1.13)); b.lathe(C,c+V((0,-.22,0)),(0,1,0),[(.44*t,.115*math.sin(pi*t**.8)**.8) for t in np.linspace(0,1,15)],18); ln(c+V((.05,0,-.09)),(2.0,.18,.92),.022,8)
sc_=V((1.44,.50,1.06)); ax=V((-.80,0,.60)).normalized(); st=empty('steer',tuple(sc_)); w=B3(); w.torus('black',(0,0,0),ax,.175,.015,24,6); q=ax.orthogonal().normalized(); z_=ax.cross(q)
for i in range(3): a=i*2*pi/3; w.tube(C,[(0,0,0),(q*math.cos(a)+z_*math.sin(a))*.17],.010,5)
w.make('steer',parent=st); ln(sc_,sc_-ax*.20,.042,10); ln(sc_-ax*.20,sc_-ax*.62,.024,8); empty('seat',(1.0,.52,1.28))
# ---- the chamber: a ported ball on a column, with a second flanged body behind
cc=V((0,0,1.22)); b.lathe(C,cc,(0,0,1),[(-.27*math.cos(t),.27*math.sin(t)) for t in np.linspace(0,pi,15)],28)
flange(cc+V((0,0,.25)),(0,0,1),.125,.10,False,18,10)
for i in range(8): a=2*pi*i/8; n=V((math.cos(a),math.sin(a),-.05)); flange(cc+n*.245,n,.105 if i%2==0 else .078,.10)
for i in range(8): a=2*pi*(i+.5)/8; n=V((math.cos(a)*.78,math.sin(a)*.78,.62)); flange(cc+n*.245,n,.058,.09,True,12,6)
for i in range(6): a=2*pi*(i+.5)/6; n=V((math.cos(a)*.75,math.sin(a)*.75,-.66)); flange(cc+n*.245,n,.055,.07,False,12,6)
b.lathe(C,(0,0,.62),(0,0,1),[(0,.17),(.03,.17),(.03,.11),(.34,.11),(.34,.16),(.37,.16)],20); ln((0,-.36,.62),(0,.36,.62),.022,8)
b.lathe(C,(-.30,0,1.18),(-1,0,0),[(0,.15),(.06,.15),(.06,.20),(.09,.20),(.09,.165),(.42,.165),(.42,.20),(.45,.20),(.45,0)],24)
for s in(-1,1): flange((-.52,s*.15,1.18),(0,s,0),.095,.11)
# ---- engine: a V8 seen only through the ribs, kept plain
b.tint=(.34,.34,.34); b.box('steel',(-1.45,0,.68),(.74,.40,.42),bev=.03); b.box('steel',(-2.10,0,.60),(.62,.30,.30),bev=.05)
for s in(-1,1): b.box('steel',(-1.45,s*.19,.95),(.68,.20,.17),Matrix.Rotation(-s*.7,3,'X'),.03); b.tint=(.5,.5,.5); b.box('alu',(-1.45,s*.27,1.04),(.64,.13,.07),Matrix.Rotation(-s*.7,3,'X'),.02); b.tint=(.16,.16,.165)
b.tint=S; b.box('alu',(-1.45,0,1.05),(.5,.22,.14),bev=.03)
# header pipes, chrome cans and hoses that show between the ribs
for s in(-1,1):
    for i in range(4): x=-1.18-.18*i; tb([(x,s*.26,.92),(x-.03,s*.46,.90),(x-.10,s*.50,.68),(x-.30,s*.44,.50),(-2.15,s*.40,.47)],.021,7,5)
    b.lathe(C,(-2.10,s*.40,.47),(-1,0,0),[(0,.03),(.03,.075),(.55,.075),(.58,.03),(.70,.03)],16)
    b.lathe(C,(-1.0,s*.33,1.14),(-1,0,0),[(0,0),(.0,.06),(.04,.095),(.40,.095),(.45,.05),(.46,0)],18)
    b.lathe(C,(-.62,s*.40,.84),(0,s,0),[(0,.0),(0,.10),(.05,.10),(.05,.065),(.12,.065),(.12,0)],18)
    for q in(0,1,2): tb([(-.72,s*(.12+.09*q),.72),(-.86,s*(.30+.06*q),.98),(-1.05,s*(.38+.05*q),1.12-.05*q),(-1.5,s*(.42+.04*q),1.20-.04*q),(-1.95,s*(.36+.04*q),1.02)],.013,6,4)
for y in(-.30,-.05): b.lathe(C,(1.90,y,.46),(0,0,1),[(0,0),(0,.055),(.03,.062),(.20,.062),(.23,.05),(.24,.02),(.27,.02),(.27,0)],16)
b.lathe(C,(1.62,-.32,.52),(1,0,0),[(0,0),(0,.05),(.03,.085),(.26,.085),(.29,.05),(.29,0)],18)
tb([(2.7,.12,.55),(2.3,.20,.66),(1.9,.24,.52),(1.4,.18,.45)],.014,6); tb([(2.7,-.12,.60),(2.35,-.22,.72),(2.0,-.30,.62),(1.5,-.20,.48)],.014,6)
# row of four pods on a cross rail
RX,RZ=-1.36,1.78; ln((RX,-.84,RZ),(RX,.84,RZ),.032,12)
for s in(-1,1): b.tint=(.30,.12,.09); b.lathe('matte',(RX,s*.86,RZ),(0,s,0),[(-.03,0),(-.03,.125),(-.02,.135),(.02,.135),(.03,.125),(.03,0)],22); b.tint=S
for y in(-.57,-.19,.19,.57):
    b.lathe('pod',(RX+.16,y,RZ-.18),(-1,0,0),[(0,.075),(.02,.118),(.05,.125),(.26,.125),(.33,.10),(.37,.05),(.38,0)],18); b.lathe(C,(RX,y,RZ-.07),(0,0,1),[(0,.05),(.07,.05),(.075,.062),(.115,.05),(.125,0)],12)
    for i in range(4): a=pi/4+i*pi/2; b.lathe('pod',(RX+.155,y+.066*math.cos(a),RZ-.18+.066*math.sin(a)),(1,0,0),[(0,.05),(.04,.042),(.056,0)],10)
    b.lathe(C,(RX+.15,y,RZ-.18),(1,0,0),[(0,.036),(.085,.036),(.085,.022),(.05,0)],12)
    tb([(RX-.20,y,RZ-.20),(RX-.34,y*.9,RZ-.32),(RX-.25,y*.6,1.22),(RX-.12,y*.35,1.10)],.026,8)
# overhead tubes from the chamber to the back
for s in(-1,1):
    for y,h in((.30,0),(.44,-.06)): tb([(X(1150),s*y*.7,1.20),(X(1200),s*y,1.40+h),(X(1320),s*y*1.1,1.50+h),(X(1450),s*y*1.1,1.40+h),(X(1540),s*y,1.12)],.017,7,6)
    ln((RX,s*.40,1.50),(RX,s*.50,RZ),.018,7); ln((X(1200),s*.42,1.36),(-.9,s*.38,.72),.014); ln((X(1450),s*.46,1.36),(X(1480),s*.40,.92),.014)
# ---- 16 pea-shooter mufflers in two banks, each fed by its own kinked pipe
for s in(-1,1):
    for i in range(4):
        for j in range(2):
            z=1.44+i*.092; y=s*(.40+j*.115+.02*(i%2)); x=-3.02-.05*(i%2)
            b.lathe(C,(x,y,z),(-1,0,0),[(-.05,.018),(0,.040),(.03,.044),(.44,.044),(.50,.030),(.55,.026),(.55,.018),(.50,.012),(.50,0)],12)
            k=i*2+j; o=(k-3.5); tb([(-1.75-.05*k,s*(.30+.012*k),1.02),(-1.95-.03*k,s*(.44+.02*j),1.18+.02*i),(-2.20-.04*k,s*(.36+.03*j+.02*(k%3)),1.38+.03*i),(-2.42,s*(.42+.05*j),1.34+.07*i+.02*(k%2)),(-2.72,s*(.38+.10*j),z+.03*(1 if k%2 else -1)),(x+.05,y,z)],.0185,7,4)
    for x in(-3.10,-3.38): b.tube(C,[(x,s*.34,1.38),(x,s*.34,1.77),(x,s*.58,1.77),(x,s*.58,1.38)],.012,5,closed=True)
    ln((-3.10,s*.40,1.38),(-2.80,s*.36,.92),.018,7); ln((-3.38,s*.40,1.38),(-2.95,s*.36,.92),.018,7)
    # nameplate behind each coil
    b.tint=BK; b.box('steel',(X(1690),s*.62,1.43),(.36,.012,.19),bev=.003); b.tint=S; ln((X(1690),s*.62,1.36),(X(1690),s*.36,1.0),.012)
# ---- ring coils over the back tires
for s in(-1,1):
    ax=V((-.36,s*1.0,-.04)).normalized(); c0=V((X(1575)+.16,s*.60,Z(212)))
    for i in range(19): b.torus(C,c0+ax*(.028*i),ax,.225,.0088,26,5)
    for i in range(7): b.torus(C,c0+ax*(.33+.030*i),ax,.165,.0088,22,5)
    u=ax.orthogonal().normalized(); w_=ax.cross(u)
    for i in range(4): a=i*pi/2+.5; o=u*math.cos(a)+w_*math.sin(a); ln(c0+o*.213,c0+ax*.51+o*.213,.009)
    ln(c0-ax*.02,c0+V((.15,-s*.25,-.35)),.017,7)
# ---- scalloped rib panels round the engine bay
def panel(top,bot,n,bow,r=.0088,shift=0,er=.0145,ends=True):
    T_=[tuple(p) for p in cat(top,7)]; B_=[tuple(p) for p in cat(bot,7)] if len(bot)>2 else [tuple(at(bot,t)) for t in np.linspace(0,1,12)]
    b.tube(C,T_,er,7); b.tube(C,B_,er,7)
    for i in range(n): t=(i+.6)/(n+.2); u=min(1,t+shift*(1-t)); rib(at(B_,t),at(T_,u),bow(t),r)
def P(px,py,y): return (X(px),y,Z(py))
for s in(-1,1):
    # low front scallop, ribs sweeping back over the arch
    panel([P(1024,446,s*1.06),P(1055,372,s*1.05),P(1110,325,s*1.02),P(1190,304,s*.98),P(1290,320,s*.95),P(1385,352,s*.93)],[P(1024,446,s*1.06),P(1110,420,s*1.07),P(1210,409,s*1.06),P(1300,418,s*1.04),P(1392,428,s*1.02)],27,lambda t:(.10*(1-t)+.01,s*.035,.05*(1-t)),shift=.24)
    tb([P(1075,428,s*1.08),P(1120,370,s*1.08),P(1180,338,s*1.05),P(1250,345,s*1.02),P(1330,425,s*1.05)],.011,6)
    # low rear scallop, upright ribs
    panel([P(1385,352,s*.93),P(1435,318,s*.96),P(1500,303,s*.98),P(1555,312,s*.98),P(1583,340,s*.97)],[P(1392,428,s*1.02),P(1480,431,s*1.03),P(1583,431,s*1.0)],15,lambda t:(-.012,s*.05,0)); ln(P(1583,340,s*.97),P(1583,431,s*1.0),.0145,7)
    # middle fan and its neighbour
    panel([P(1100,322,s*.98),P(1125,268,s*.92),P(1180,234,s*.86),P(1250,246,s*.82),P(1310,290,s*.80),P(1335,322,s*.80)],[P(1190,318,s*.90),P(1250,322,s*.87),P(1300,326,s*.85)],20,lambda t:(0,s*.03,.01))
    panel([P(1300,322,s*.80),P(1330,250,s*.80),P(1395,206,s*.76),P(1470,226,s*.74),P(1530,272,s*.78),P(1575,335,s*.86)],[P(1375,330,s*.88),P(1440,322,s*.86),P(1510,322,s*.88)],20,lambda t:(0,s*.045,.01))
    # big shell hood: hoops rolling off a ridge
    R_=cat([P(1150,232,s*.42),P(1215,175,s*.40),P(1300,140,s*.38),P(1385,143,s*.38),P(1455,192,s*.42),P(1515,268,s*.52)],7); E_=cat([P(1165,285,s*.76),P(1235,232,s*.74),P(1310,205,s*.72),P(1390,200,s*.70),P(1450,240,s*.70),P(1505,300,s*.74)],7)
    b.tube(C,[tuple(p) for p in R_],.0145,7); b.tube(C,[tuple(p) for p in E_],.0145,7)
    for i in range(34): t=(i+.5)/34; rib(at(R_,t),at(E_,t),(.0,s*.09,.055),.0088,8)
    # brace tubes the panels hang from
    tb([P(1024,440,s*1.05),P(1055,330,s*.98),P(1085,300,s*.94),P(1090,215,s*.80),P(1120,196,s*.66),P(1210,190,s*.46)],.017,7)
    for p,q in((P(1190,304,s*.98),P(1190,318,s*.42)),(P(1385,352,s*.93),P(1385,330,s*.40)),(P(1555,312,s*.98),P(1530,300,s*.40)),(P(1392,428,s*1.02),P(1392,412,s*.42)),(P(1210,409,s*1.06),P(1210,412,s*.42))): ln(p,q,.014,6)
# ---- back axle, plain: no photo from behind
b.tint=(.20,.20,.205); b.lathe('steel',(X(1802),-.80,.655),(0,1,0),[(0,.05),(.62,.07),(.68,.15),(.80,.18),(.92,.15),(.98,.07),(1.6,.05)],16); b.tint=S
for s in(-1,1): ln((X(1802),s*.62,.60),(-1.9,s*.40,.42),.022,8); ln((X(1802),s*.62,.72),(-2.1,s*.40,.94),.02,8); ln((X(1802),s*.52,.68),(-2.85,s*.36,1.15),.024,8)
ln((-2.95,-.36,.62),(-2.95,.36,.62),.02,7); ln((-2.95,-.36,.90),(-2.95,.36,.90),.02,7); ln((-3.1,-.58,1.38),(-3.1,.58,1.38),.014,7)
b.make('body')
# ---- wheels: doubled mud tires in front, one huge swamper each side behind
def tyre(w,s,y,R,W,n,lug,rr_,rim):
    a=(0,s,0); h=W/2; o=(0,y,0); w.tint=S
    w.lathe('rubber',o,a,[(-h*.75,rr_),(-h,rr_*1.12),(-h,R*.80),(-h*.90,R*.955),(-h*.5,R*.975),(h*.5,R*.975),(h*.90,R*.955),(h,R*.80),(h,rr_*1.12),(h*.75,rr_)],36)
    for i in range(n):
        for q in(-1,1):
            t=2*pi*(i+(.5 if q>0 else 0))/n; Rt=Matrix.Rotation(-t,3,'Y')
            w.box('rubber',(math.cos(t)*R*.975,y+q*W*.27,math.sin(t)*R*.975),(R*.055,W*.40,2*pi*R/n*lug),Rt@Matrix.Rotation(q*.42,3,'X'),.004)
            w.box('rubber',(math.cos(t)*R*.915,y+q*W*.49,math.sin(t)*R*.915),(R*.13,W*.05,2*pi*R/n*lug*.85),Rt,.004)
    w.tint=rim; w.lathe('paint',o,a,[(h*.80,rr_*1.04),(h*.86,rr_),(h*.70,rr_*.95),(-h*.35,rr_*.90),(-h*.40,rr_*.42),(-h*.10,rr_*.36),(h*.02,rr_*.30),(h*.02,0)],28); w.lathe('paint',o,(0,-s,0),[(h*.80,rr_*1.04),(h*.70,rr_*.95),(h*.40,rr_*.90),(h*.38,0)],24)
    w.tint=DS
    for i in range(8): t=i*pi/4; w.rivet(C,(math.cos(t)*rr_*.62,y-s*h*.375,math.sin(t)*rr_*.62),a,.016)
for n,s in(('FL',1),('FR',-1)):
    R=.49; e=empty('wheel_'+n,(X(220),s*1.03,R)); w=B3()
    for y in(-.165,.165): tyre(w,s,y,R,.31,18,.60,.235,(.20,.20,.21))
    w.make('wheel_'+n,parent=e)
for n,s in(('RL',1),('RR',-1)):
    R=.655; e=empty('wheel_'+n,(X(1802),s*1.0,R)); w=B3(); tyre(w,s,0,R,.50,22,.58,.27,(.16,.16,.17)); w.make('wheel_'+n,parent=e)
finish_('fusion')
