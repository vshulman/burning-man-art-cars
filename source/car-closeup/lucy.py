# Lucy EsCarGo as photographed in 2023. +x forward, +y left, metres. Shell centre at x=XC
from vic import *
random.seed(9); np.random.seed(9)
M['lucyskin']=mat('lucyskin',(.55,.62,.70),.30,.9,nor='lucyfilm_n.jpg',ns=.9)
M['lucytube']=mat('lucytube',(.80,.80,.78),.42,.0)
M['lucyled']=mat('lucyled',(.85,.85,.83),.35,0,emit=(1,1,1))
M['lucynet']=mat('lucynet',(.75,.76,.78),.5,0,emit=(1,1,1))
M['bead']=mat('glow',(1,.8,.5),.3,0,emit=(1,.62,.25)); M['bead'].name='glow'
M['blue']=mat('blue',(.03,.10,.26),.45,.2)
B3=B2 # lib.py's tube faces outwards since 2026-12-29
XC,ZC=-3.9,3.25; b=B3(); g=B3()   # g: everything that shines (kept out of the shading bake)
RED=(.62,.045,.03); BK=(.05,.05,.055)
# ================= shell. One spiral R(t), t in turns: 0 front, .25 top, .5 rear, .75 bottom, then on inwards
def interp(tab):
    X=np.array([a for a,_ in tab]); Y=np.array([c for _,c in tab]); d=np.diff(Y)/np.diff(X); m=np.concatenate([[d[0]],(d[1:]+d[:-1])/2,[d[-1]]])
    def f(t):
        t=min(max(t,X[0]),X[-1]); i=min(int(np.searchsorted(X,t,'right'))-1,len(X)-2); h=X[i+1]-X[i]; u=(t-X[i])/h
        return (2*u**3-3*u*u+1)*Y[i]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*Y[i+1]+(u**3-u*u)*h*m[i+1]
    return f
R=interp([(-.11,3.30),(-.042,3.57),(0,3.46),(.032,3.50),(.10,3.18),(.18,2.76),(.25,2.60),(.37,2.60),(.5,2.68),(.62,2.70),(.75,2.63),(.88,2.62),(1,2.38),(1.12,1.92),(1.25,1.66),(1.5,1.38),(1.75,1.55),(1.88,1.46),(2,1.15),(2.12,.82),(2.25,.66),(2.5,.58),(2.75,.68),(2.88,.62),(3,.44),(3.25,.27),(3.5,.23),(3.75,.21),(4,.12),(4.2,.05)])
YS=interp([(-.11,-1.62),(.9,-1.62),(1,-1.63),(1.5,-1.72),(2,-1.98),(2.5,-2.08),(3,-2.28),(3.5,-2.36),(4,-2.46),(4.2,-2.50)])      # where a whorl meets the next one in
YC=interp([(-.11,-1.50),(0,-1.42),(.05,-1.1),(.12,-.62),(.25,-.5),(.54,-.5),(.60,-.85),(.66,-1.36),(.75,-1.46),(1,-1.56)])      # how far across the crown sits
def pol(t,r,y): a=2*pi*t; return V((XC+r*math.cos(a),y,ZC+r*math.sin(a)))
HUB=V((XC-.05,1.52,2.62))
def cr(P,s):
    n=len(P)-1; s=min(max(s,0),1)*n; i=min(int(s),n-1); t=s-i; Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; a,c,d,e=Q[i:i+4]
    return .5*(2*c+(d-a)*t+(2*a-5*c+4*d-e)*t*t+(3*c-a-3*d+e)*t**3)
def right(t,s): # body whorl, from the seam (s=0) out over the shoulder to the crown (s=1)
    A,C=R(t+1),R(t); y0,yc=YS(t+1),YC(t); k=max(0,min(1,(yc+1.5)/1.0)); return cr([pol(t,A,y0),pol(t,A+(C-A)*.40,-1.66-.03*k),pol(t,A+(C-A)*.78,-1.60+.06*k),pol(t,C*(1-.012*k),(-1.56+yc)/2 if k<.05 else -1.56+.45*(yc+1.56)),pol(t,C,yc)],s)
def left(t,s): # crown down to the point low on the left where the ribs meet
    C=R(t); yc=YC(t); return cr([pol(t,C,yc),pol(t,C*.965,.55),pol(t,C*.80,1.28)+V((0,0,-.05)),pol(t,C*.42,1.60)+V((0,0,-.35)),HUB],s)
def inner(t,s): # whorls 2, 3, 4: each steps out from the one before
    A,C=R(t),R(min(4.2,t+1)); y0,y1=YS(t),YS(min(4.2,t+1)); w=A-C; return cr([pol(t,A,y0),pol(t,A-w*.10,y0-.10*min(1,w)),pol(t,A-w*.45,min(y0,y1)-.10*min(1,w)+.0),pol(t,A-w*.8,y1-.03),pol(t,C,y1)],s)
T0r=lambda s:-.105+.063*sm(0,.55,s)+.0*s+(.127)*sm(.62,1,s)        # front edge of the shell: low lip on the right, arching back over the deck
T0l=lambda s:.085-.045*sm(.3,1,s)
def patch(F,t0,t1,nu,ns,uvb,um=lambda t:t):
    G=[];UV=[]
    for i in range(nu+1):
        row=[];uv=[]
        for j in range(ns+1): s=j/ns; a=t0(s) if callable(t0) else t0; t=a+(t1-a)*i/nu; row.append(F(t,s)); uv.append(((t+.2)/4.6,uvb[0]+(uvb[1]-uvb[0])*s))
        G.append(row);UV.append(uv)
    return G,UV
SURF=[(right,T0r,1.0,(0,.5)),(left,T0l,.56,(.5,1)),(inner,1.0,4.0,(.5,0))]
for F,a,c,uvb in SURF:
    G,UV=patch(F,a,c,96 if F is not left else 50,14,uvb); g.grid('lucynet',G,UV)
NL=0
def led(p,uv,r=.024):
    global NL; NL+=1; o=[V((1,0,0)),V((-1,0,0)),V((0,1,0)),V((0,-1,0)),V((0,0,1)),V((0,0,-1))]; vs=[p+q*r for q in o]
    # subdivided a little so it reads as a round bulb
    f0=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]; ix={}; F=[]
    def mid(a,c):
        k=(min(a,c),max(a,c))
        if k not in ix: ix[k]=len(vs); vs.append(p+(o[a]+o[c]).normalized()*r)
        return ix[k]
    for a,c,d in f0: x,y,z=mid(a,c),mid(c,d),mid(d,a); F+=[(a,x,z),(x,c,y),(z,y,d),(x,y,z)]
    g.add('lucyled',vs,F,[uv]*len(vs))
def norm(F,t,s,sg):
    e=1e-3; n=(F(t+e,s)-F(t-e,s)).cross(F(t,min(1,s+e))-F(t,max(0,s-e))); 
    if n.length<1e-9: return V((0,sg,0))
    n.normalize(); q=F(t,s)-V((XC,0,ZC)); return n if n.dot(q)>0 else -n
def strings(F,t0,t1,uvb,gap,pitch,s0=.03,s1=.97,ref=.5):
    # light strings run along the whorl, evenly spaced across it
    L=sum((F(ref,s0+(s1-s0)*(k+1)/40)-F(ref,s0+(s1-s0)*k/40)).length for k in range(40)); n=max(2,round(L/gap))
    for j in range(n):
        s=s0+(s1-s0)*(j+.5)/n; a=(t0(s) if callable(t0) else t0)+.004; m=600; pts=[F(a+(t1-a)*i/m,s) for i in range(m+1)]; d=0; nx=pitch*.5; W=[]
        for i in range(1,m+1):
            d+=(pts[i]-pts[i-1]).length
            if d>=nx:
                t=a+(t1-a)*i/m; r=(F(t,min(1,s+.02))-F(t,max(0,s-.02))).length
                p=pts[i]+norm(F,t,s,-1)*.012+V((rr(-.008,.008),rr(-.008,.008),rr(-.008,.008))); led(p,((t+.2)/4.6,uvb[0]+(uvb[1]-uvb[0])*s)); W.append(p); nx+=pitch
        if len(W)>1: b.tint=(.45,.45,.45); b.tube('dark',W,.0035,3,cap=False); b.tint=(1,1,1)
strings(right,T0r,1.0,(0,.5),.165,.155,ref=.3)
for lo,hi,n in((.02,.52,5),(.52,.86,3)): # ribs converge on the left, so fewer strings near the point
    strings(left,T0l,.56,(.5,1),.20 if n==5 else .24,.155 if n==5 else .17,lo,hi,ref=.3)
strings(inner,1.0,2.0,(.5,0),.155,.145,ref=1.5); strings(inner,2.0,3.0,(.5,0),.13,.12,.06,.94,ref=2.5); strings(inner,3.0,3.95,(.5,0),.09,.10,.1,.9,ref=3.2)
print('LEDS',NL)
# white tube frame: the spiral itself, the crown line, the front edge, paired ribs, the flared lip
def tb(P,r=.017,n=6): b.tint=(1,1,1); b.tube('lucytube',P,r,n)
sp=[pol(t,R(t),YS(t)-.005) for t in np.linspace(.896,4.12,150)]; tb(sp,.021)
tb([inner(t,.07) for t in np.linspace(1,3.6,120)],.013,5)
tb([right(t,1) for t in np.linspace(T0r(1),1,90)],.020)
tb([right(t,.72) for t in np.linspace(T0r(.72),.56,44)],.014,5)
tb([left(t,.45) for t in np.linspace(T0l(.45),.56,40)],.014,5)
tb([right(T0r(s),s) for s in np.linspace(0,1,26)],.021); tb([left(T0l(s),s) for s in np.linspace(0,1,26)],.021); tb([left(.56,s) for s in np.linspace(0,1,18)],.018)
for t in(.055,.115,.18,.245,.31,.38,.45,.53,.615,.70,.785,.87,.95):
    for o in(-.006,.006): tb([right(t+o,s) for s in np.linspace(0,1,15)],.013,5)
for t in(.13,.19,.25,.31,.37,.43,.50): tb([left(t,s) for s in np.linspace(0,1,16)],.015,5)
for t in(1.06,1.17,1.29,1.42,1.56,1.70,1.84,1.95):
    for o in(-.008,.008): tb([inner(t+o,s) for s in np.linspace(0,1,9)],.012,5)
for t in(2.12,2.38,2.62,2.88):
    for o in(-.018,.018): tb([inner(t+o,s) for s in np.linspace(0,1,7)],.011,5)
for t in(3.2,3.6): tb([inner(t,s) for s in np.linspace(0,1,5)],.010,5)
tb([HUB,HUB+V((0,-.28,-.05))],.03); 
top=right(T0r(.55)+.074,.62); LP=[(3.44,.70),(3.44,.36),(3.44,0),(3.44,-.45),(3.44,-.93)]; yl=-1.60; P=lambda q,y=yl:V((XC+q[0],y,ZC+q[1])); tb([P(q) for q in LP],.021)
FL=[(3.44,.70),(3.56,.42),(3.78,.20),(4.05,.10),(4.26,.02),(4.30,-.12),(4.18,-.26),(3.92,-.42),(3.66,-.68),(3.44,-.93)]; fl=cat(FL,5); yy=lambda q:yl-.10*sm(3.44,4.3,q[0]); tb([P(q,yy(q)) for q in fl],.020); tb([P((3.44,-.12)),P((4.30,-.12),yy((4.3,0)))],.014)
cen=V((XC+3.75,yl-.04,ZC-.12)); q=[P(q,yy(q)) for q in fl]; g.add('lucynet',[cen]+q,[(0,i+1,i+2) for i in range(len(q)-1)],[(.2/4.6,.25)]*(len(q)+1))
from bisect import bisect
for i in range(6):
    x=3.52+i*.145; zs=[p[1] for a,c in zip(fl[:-1],fl[1:]) if (a[0]-x)*(c[0]-x)<=0 and a[0]!=c[0] for p in[a+(c-a)*(x-a[0])/(c[0]-a[0])]]
    if len(zs)>1:
        lo,hi=min(zs),max(zs); n=max(1,round((hi-lo)/.15)); W=[]
        for k in range(n): p=P((x,lo+(hi-lo)*(k+.5)/n),yy((x,0))-.012); led(p,(.2/4.6+i*.004,.25)); W.append(p)
        if len(W)>1: b.tube('dark',W,.0035,3,cap=False)
# ================= the bus under it all
X0,X1=-5.85,2.55; W2=1.17; ZF,ZR=.92,2.98
def pn(m,P,tint=(1,1,1),uv=None): b.tint=tint; b.add(m,P,[tuple(range(len(P)))],uv,smooth=False); b.tint=(1,1,1)
def wallbox(x0,x1,z0,z1,y,m='paint',tint=RED,t=.05): b.tint=tint; b.box(m,((x0+x1)/2,y,(z0+z1)/2),(x1-x0,t,z1-z0),bev=.008); b.tint=(1,1,1)
D0,D1=1.62,2.36   # doorway
wallbox(X0,D0-.06,.62,ZR,-W2); wallbox(D1+.06,X1,.62,1.72,-W2); wallbox(D0-.06,X1,2.52,ZR,-W2)
for x in(D0-.03,D1+.03): wallbox(x-.045,x+.045,.55,2.55,-W2-.02)
wallbox(X0,1.05,.62,ZR,W2); wallbox(1.05,X1,.62,1.78,W2); wallbox(1.05,X1,2.50,ZR,W2)
for x in(1.08,1.78,2.50): wallbox(x-.035,x+.035,1.75,2.55,W2+.012)
b.tint=(.02,.02,.022); b.box('glass',(1.78,W2,2.14),(1.4,.01,.72)); b.tint=(1,1,1)
wallbox(X0,X0+.01,.62,ZR,0,t=2*W2,tint=(.16,.03,.025))                       # back wall: no photo, left plain
b.tint=(.10,.09,.085); b.box('dark',((X0+D0)/2,0,ZF),(D0-X0,2.3,.08)); b.box('dark',((D0+X1)/2,.35,ZF),(X1-D0,1.6,.08)); b.box('dark',((X0+X1)/2,0,2.93),(X1-X0,2.3,.06)); b.tint=(1,1,1)
b.tint=(.045,.04,.04); b.box('dark',(.55,0,1.95),(.04,2.25,1.95)); b.tint=(1,1,1)  # curtain behind the driver
for i in range(3): b.tint=(.42,.40,.36); b.box('alu',((D0+D1)/2,-W2+.12+i*.24,.42+i*.18),(D1-D0-.06,.26,.035)); b.tint=(.26,.25,.23); b.box('alu',((D0+D1)/2,-W2+.24+i*.24,.51+i*.18),(D1-D0-.06,.02,.18)); b.tint=(1,1,1)
v,f=text('WATCH YOUR STEP',.055,.001); b.tint=(.02,.02,.02); b.box('dark',((D0+D1)/2,-W2+.465,.87),(.56,.01,.09),bev=.002); b.tint=(1,1,1); b.add('lucytube',[V(((D0+D1)/2+p[0],-W2+.455-p[2],.87+p[1])) for p in v],f,smooth=False)
for k,(x,y) in enumerate(((D1-.06,-W2-.02),(D1-.13,-W2+.10))):  # folded door leaves
    b.tint=(.16,.16,.16); 
    for dz,h in((.62,.06),(1.45,.05),(2.48,.06)): b.box('steel',(x,y+.17,dz),(.03,.34,h),bev=.004)
    for q in(0,.34): b.box('steel',(x,y+q,1.55),(.035,.035,1.9),bev=.004)
    b.tint=(1,1,1); b.box('glass',(x,y+.17,1.98),(.008,.30,1.0),bev=.001); b.tint=(.10,.10,.10); b.box('dark',(x,y+.17,1.04),(.012,.30,.78),bev=.002); b.tint=(1,1,1)
# cab: seat, wheel, dash
b.tint=(.5,.5,.5); b.box('leather',(1.62,.55,1.42),(.5,.5,.14),bev=.05); b.box('leather',(1.36,.55,1.80),(.12,.48,.72),bev=.05); b.tint=BK; b.box('dark',(1.62,.55,1.16),(.36,.36,.42)); b.box('dark',(2.38,0,1.52),(.30,2.2,.42),bev=.05); b.tint=(1,1,1)
st=empty('steer',(2.02,.55,1.80)); w=B2(); ax=V((-.62,0,.78)).normalized(); w.torus('black',(0,0,0),ax,.235,.016,28,7); qx=ax.orthogonal().normalized(); qz=ax.cross(qx)
for i in range(3): a=i*2*pi/3; w.tube('black',[(0,0,0),(qx*math.cos(a)+qz*math.sin(a))*.23],.012,5)
w.make('steer',parent=st); b.tube('black',[(2.02,.55,1.80),(2.32,.55,1.42)],.03,7); empty('seat',(1.55,.55,2.22))
# windshield, cowl, chassis, bumper
b.tint=RED
for y in(-1.12,0,1.12): b.box('paint',(2.62,y,2.12),(.06,.07,.90),Matrix.Rotation(-.12,3,'Y'),.01)
b.box('paint',(2.60,0,1.70),(.16,2.30,.10)); b.box('paint',(2.58,0,2.55),(.12,2.30,.10)); b.box('paint',(2.70,0,1.25),(.30,2.2,.85),bev=.04); b.tint=(1,1,1)
b.add('glass',[(2.67,-1.1,1.74),(2.67,1.1,1.74),(2.57,1.1,2.52),(2.57,-1.1,2.52)],[(0,1,2,3)],smooth=False)
b.tint=BK
for y in(-.42,.42): b.box('steel',(-1.2,y,.72),(9.4,.09,.20),bev=.01)
for x in(-2.97,3.0): b.tube('steel',[(x,-.95,.5),(x,.95,.5)],.07,10)
b.tint=(1,1,1)
for y in(-1.0,1.0): b.tint=(.30,.05,.04); b.box('matte',(-3.62,y,.55),(.02,.55,.50),bev=.004); b.tint=(1,1,1) # mud flaps
# mirrors on their arms
for s in(-1,1): b.tint=BK; b.tube('steel',[(2.60,s*1.15,2.48),(2.86,s*1.42,2.45),(2.88,s*1.44,1.80),(2.62,s*1.18,1.72)],.013,6); b.box('steel',(2.86,s*1.45,2.12),(.05,.17,.40),bev=.015); b.tint=(1,1,1); b.box('chrome',(2.832,s*1.45,2.12),(.004,.145,.36),bev=.002)
# generator on its shelf, left side ahead of the rear wheels
b.tint=(.07,.07,.075); b.box('matte',(-1.5,1.46,.92),(1.05,.56,.52),bev=.03); b.tint=BK; b.box('steel',(-1.5,1.44,.62),(1.25,.62,.05))
for x in(-2.06,-.94): b.tube('steel',[(x,1.72,.64),(x,1.15,1.35)],.013,5)
b.tint=(1,1,1)
# ================= roof deck
ZD=3.10; b.tint=(.16,.16,.165); b.box('matte',(1.02,0,ZD-.03),(2.86,2.52,.06)); b.tint=(.62,.60,.55); b.box('matte',(-3.13,0,ZD-.03),(5.42,2.52,.06)); b.tint=(1,1,1)
def post(x,y,h=1.05): b.tube('blue',[(x,y,ZD),(x,y,ZD+h)],.021,7)
XR=[-5.78,-4.45,-3.1,-1.75,-.40,.95,2.38]
for s in(-1,1):
    for x in XR: post(x,s*1.21)
    for h,r in((1.05,.021),(.70,.006),(.35,.006)): b.tube('blue',[(XR[0],s*1.21,ZD+h),(XR[-1],s*1.21,ZD+h)],r,6)
for x in(XR[0],XR[-1]):
    for h,r in((1.05,.021),(.70,.006),(.35,.006)): b.tube('blue',[(x,-1.21,ZD+h),(x,1.21,ZD+h)],r,6)
for y in(-.4,.4): post(XR[-1],y)
def spk(x,y,z,w,d,h,rz):
    X=T((x,y,z),rz); b.X=X; b.tint=(.045,.045,.05); b.box('matte',(0,0,h/2),(d,w,h),bev=.02); b.tint=(.02,.02,.022); b.box('dark',(d/2,0,h/2),(.02,w*.92,h*.94),bev=.004); b.tint=(.09,.09,.095)
    b.lathe('steel',(d/2+.012,0,h*.32),(1,0,0),[(0,.0),(-.004,w*.12),(.004,w*.34),(.010,w*.36),(.008,w*.39),(0,w*.39)],24)
    b.box('steel',(d/2+.012,0,h*.78),(.012,w*.62,h*.22),bev=.003); b.tint=(1,1,1); b.X=None
spk(2.02,-.86,ZD,.62,.55,1.12,-pi/2); spk(2.02,.86,ZD,.62,.55,1.12,pi/2); spk(.10,-.92,ZD,.58,.50,1.18,-pi/2); spk(2.0,-.55,ZD+1.12,.36,.34,.48,-pi/2)
# DJ table faces the right-hand rail
b.tint=(.05,.05,.055); b.box('matte',(1.05,-.72,ZD+.80),(1.35,.62,.05)); 
for x in(.45,1.65):
    for y in(-.98,-.46): b.tube('steel',[(x,y,ZD),(x,y,ZD+.78)],.016,6)
for i,x in enumerate((.62,1.05,1.48)): b.tint=(.06,.06,.065); b.box('dark',(x,-.72,ZD+.87),(.34 if i!=1 else .30,.42,.09),bev=.012); b.tint=(1,1,1)
for x in(.62,1.48): b.lathe('chrome',(x,-.78,ZD+.916),(0,0,1),[(0,.13),(.010,.13),(.012,0)],24)
for i in range(12): b.tint=(.3,.3,.3); b.lathe('steel',(.95+(i%4)*.065,-.84+(i//4)*.09,ZD+.916),(0,0,1),[(0,.012),(.018,.011),(.018,0)],8)
b.tint=BK; b.box('matte',(1.05,-.70,ZD+.22),(.95,.50,.42),bev=.02); b.box('matte',(.2,.75,ZD+.17),(.7,.5,.34),bev=.02); b.tint=(1,1,1)
# long eye stalks, wrapped pipe, the left one longer and higher
def stalk(P,s):
    C=[V(p) for p in cat(P,9)]; n=len(C); b.tint=(1,1,1); b.tube('blue',C,[.062-.026*i/(n-1)+.004*math.sin(i*2.7) for i in range(n)],10)
    for i in range(2,n-2,4): d=(C[i+1]-C[i-1]).normalized(); b.torus('blue',C[i],d,.066-.026*i/n,.008,10,4)
    e=C[-1]; d=(C[-1]-C[-2]).normalized(); b.tint=(.4,.4,.4); b.lathe('steel',e-d*.03,d,[(0,.03),(.0,.045),(.07,.05),(.08,0)],12); b.tint=(1,1,1); c=e+d*.16
    g.lathe('glow',c,d,[(-.115*math.cos(k*pi/10),.115*math.sin(k*pi/10)) for k in range(11)],20); return c
SL=stalk([(2.12,.98,ZD),(2.45,1.0,4.05),(3.05,1.08,4.82),(3.95,1.18,5.36),(4.95,1.26,5.62)],1); SR=stalk([(2.12,-.98,ZD),(2.38,-1.02,3.90),(2.86,-1.08,4.48),(3.50,-1.15,4.86),(4.30,-1.22,4.98)],-1); print('LAMPS',SL,SR)
# ================= the low tail frame with its hoops
b.tint=BK
for s in(-1,1): b.tube('steel',[(-5.9,s*.42,.66),(-6.6,s*.42,.50),(-7.75,s*.42,.34)],.030,6)
for x,z in((-6.2,.59),(-6.6,.50),(-7.2,.42),(-7.72,.345)): b.tube('steel',[(x,-.55,z),(x,.55,z)],.025,6)
b.tint=(.10,.10,.105); b.box('matte',(-7.0,0,.44),(1.4,.80,.02),Matrix.Rotation(-.12,3,'Y')); b.tint=(1,1,1)
for x in(-6.62,-7.72):
    for s in(-1,1): b.lathe('rubber',(x,s*.55,.13),(0,1,0),[(-.03,0),(-.03,.10),(-.02,.13),(.02,.13),(.03,.10),(.03,0)],18); b.tint=BK; b.tube('steel',[(x,s*.55,.13),(x,s*.55,.34)],.016,5); b.tint=(1,1,1)
for x,r in((-6.45,.66),(-6.95,.74),(-7.55,.78)):
    z=.5-.13*(-6.45-x); H=[V((x+.62*r*math.sin(a)*1.15,r*.78*math.cos(a),z+r*1.05*math.sin(a))) for a in np.linspace(0,pi,19)]; tb(H,.018)
    for p in H[1:-1]: g.lathe('glow',p+V((-.02,0,.02)),(0,0,1),[(-.012,0),(0,.012),(.012,0)],6)
# ================= fabric: simulated sheets, each a bit too big for its place, pinned like the real ones and left to sag
sc.gravity=(0,0,-9.8); SH=[]
def collider(n,verts,faces):
    me=bpy.data.meshes.new(n); me.from_pydata([V(v) for v in verts],[],faces); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); o.modifiers.new('c','COLLISION'); o.collision.thickness_outer=.012; o.collision.cloth_friction=20; return o
def sheet_(F,nu,nv,pin,slack=.07,uv=None,vs_=.03,bend=1.2,film=None):
    vs=[F(i/nu,j/nv) for i in range(nu+1) for j in range(nv+1)]; vs=[v+V((rr(-1,1),rr(-1,1),rr(-1,1)))*.006 for v in vs]; I=lambda i,j:i*(nv+1)+j
    fs=[(I(i,j),I(i+1,j),I(i+1,j+1),I(i,j+1)) for i in range(nu) for j in range(nv)]; me=bpy.data.meshes.new('sheet'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('sheet',me); sc.collection.objects.link(o)
    vg=o.vertex_groups.new(name='pin'); vg.add([I(i,j) for i in range(nu+1) for j in range(nv+1) if pin(i,j,nu,nv)],1,'REPLACE')
    c=o.modifiers.new('cl','CLOTH'); s=c.settings; s.quality=7; s.mass=.25; s.tension_stiffness=25; s.compression_stiffness=25; s.shear_stiffness=8; s.bending_stiffness=bend; s.air_damping=2; s.vertex_group_mass='pin'; s.pin_stiffness=1; s.shrink_min=-slack; s.shrink_max=-slack; c.collision_settings.distance_min=.012; c.collision_settings.use_self_collision=False; c.point_cache.frame_end=60
    SH.append((o,fs,uv,nu,nv,len(SH),film)); return o
YB=1.215; BEND=float(__import__('os').environ.get('BEND','6'))
def boxv(x0,x1,y0,y1,z0,z1): return [(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
COL=[collider('col1',*boxv(X0-.02,X1,-YB,YB,.45,3.09))]
def side(x0,x1,z0,z1,s,slack=.075,res=.045,skew=0,vs_=.06):
    nu,nv=max(6,round((x1-x0)/res)),max(6,round((z1-z0)/res)); F=lambda u,v:V((x0+(x1-x0)*u,s*(YB+.035+min(1,v*6)*(.030*math.sin(u*(x1-x0)*(8+3*math.sin(x0*7))+x0*5+v*(z1-z0)*1.3*math.sin(x0*3+u*2))+.028*max(0,math.sin((v*(z1-z0)-abs(u-.5)*1.5)*5+x0))*math.sin(pi*u))),z1+(z0-z1)*v))
    ph=random.randrange(5); PL,PR=[set(random.sample(range(4,nv-3),max(1,round((z1-z0)*.9)))) for _ in(0,1)]
    pin=lambda i,j,a,c:j==0 or (i==0 and (j in PL or j==c)) or (i==a and (j in PR or j==c)) or (j==c and i%11==ph)
    sheet_(F,nu,nv,pin,slack,lambda i,j,u,v:(u*(x1-x0)*.9,v*(z1-z0)*.9),vs_,BEND)
xs=[-5.86,-5.36,-4.62,-4.05,-3.70,-2.80,-2.1,-1.50,-.80,-.10]
for a,c in zip(xs[:-1],xs[1:]): side(a-.02,c+.02,.62 if not -3.6<(a+c)/2<-2.3 else 1.02,3.08,-1,rr(.022,.045),.05)
side(-.12,.78,.52,3.08,-1,.055,.04); side(.76,1.58,.52,3.08,-1,.055,.04); side(1.56,2.62,2.48,3.08,-1,.07,.045)
for a,c in zip((-5.86,-4.9,-3.9,-2.95,-2.05,-.95,.05),(-4.9,-3.9,-2.95,-2.05,-.95,.05,1.06)): m=(a+c)/2; side(a-.02,c+.02,1.02 if -3.6<m<-2.3 else 1.30 if -2.1<m<-.9 else .60,3.08,1,rr(.022,.045),.05)
side(1.04,2.62,2.46,3.08,1,.06,.05); side(1.04,2.62,.58,1.84,1,.075,.05)
# visor bulge over the windscreen
def vis(u,v,k=1): a=(u-.5)*pi; e=v*pi*.56; return V((2.36+k*(.50*math.cos(a)**.55*math.sin(min(e,pi/2)*1.0)**.8 if math.cos(a)>1e-6 else 0),k*1.24*math.sin(a),2.52+k*.60*math.cos(e)))
def gridv(F,a,c): return [F(i/a,j/c) for i in range(a+1) for j in range(c+1)],[(i*(c+1)+j,(i+1)*(c+1)+j,(i+1)*(c+1)+j+1,i*(c+1)+j+1) for i in range(a) for j in range(c)]
COL.append(collider('col2',*gridv(lambda u,v:vis(u,v,.965),24,10)))
sheet_(vis,48,20,lambda i,j,a,c:j in(0,c) or i in(0,a) or (j==10 and i%8==3),.05,lambda i,j,u,v:(u*2.6,v*.9),film=lambda u,v:.75)
# nose: a loose mound over the hood and front wheels
def nose(u,v,k=1): # u over the top from left to right, v from the windscreen to the ground at the front
    q=v*pi/2; a=(1-u)*pi; c,z=math.cos(a),math.sin(a); e=2/3.0; w=(1.27-.10*v)*(.62+.38*max(0,math.cos(q))**.6); H=(1.50-.28*v)*max(0,math.cos(q))**.42
    return V((2.62+1.55*math.sin(q)*(1-.10*c*c),-w*k*math.copysign(abs(c)**e,c),.40+H*k*max(0,z)**e))
COL.append(collider('col3',*gridv(lambda u,v:nose(u,v,.96)+V((-.03,0,0)),40,20)))
sheet_(nose,84,44,lambda i,j,a,c:j in(0,c) or i in(0,a) or (i in(21,63) and j in(16,30)),.05,lambda i,j,u,v:(u*3.4,v*2.0),.05,.8,film=lambda u,v:(1-sm(.16,.30,abs(u-.5+.05*math.sin(v*9))))*(1-sm(.62,.85,v)))
import time; t0=time.time()
for f in range(1,46): sc.frame_set(f)
print('cloth %.0fs'%(time.time()-t0)); dg=bpy.context.evaluated_depsgraph_get()
for o,fs,uv,nu,nv,k,film in SH:
    me=o.evaluated_get(dg).to_mesh(); vs=[v.co.copy() for v in me.vertices]; mx=max((v-o.data.vertices[i].co).length for i,v in enumerate(vs)); 
    if film: # worn cloth over the hood and the visor: pinched creases and hollows that the soft cloth run leaves out
        from mathutils import noise as NZ
        W=nv+1; N_=[((vs[min(nu,i+1)*W+j]-vs[max(0,i-1)*W+j]).cross(vs[i*W+min(nv,j+1)]-vs[i*W+max(0,j-1)])).normalized() for i in range(nu+1) for j in range(nv+1)]; cc=sum(vs,V())/len(vs); sg=1 if sum((n_.dot(v-cc) for n_,v in zip(N_,vs)))>0 else -1
        for q_,(v,n_) in enumerate(zip(list(vs),N_)):
            i,j=divmod(q_,W); ed=min(1,min(i,nu-i,j,nv-j)/4); r1=1-abs(NZ.noise(V((v.x*2.1+4,v.y*2.6,v.z*2.3))))*2; r2=1-abs(NZ.noise(V((v.x*4.7+v.y*2,v.y*4.1+9,v.z*5.2))))*2
            vs[q_]=v+n_*sg*ed*(.034*max(0,r1)**6+.013*max(0,r2)**5-.012)
    # outward faces
    c=sum(vs,V())/len(vs); n=sum(((vs[q[1]]-vs[q[0]]).cross(vs[q[3]]-vs[q[0]]) for q in fs),V()); out=n.dot(c-V((min(1.5,max(-5,c.x*.9)) if abs(c.y)>.5 else 1.0,0,1.5)))>0
    U=[(4*k+.05+k*.61%1*.9+min(2.9,uv(0,0,i/nu,j/nv)[0]*.72),uv(0,0,i/nu,j/nv)[1]*.72+k*.37%1) for i in range(nu+1) for j in range(nv+1)]; 
    b.add('lucyskin',vs,fs if out else [q[::-1] for q in fs],U)
    if film: T_=b.t['lucyskin']; T_[-len(vs):]=[(1,1-.5*film(i/nu,j/nv),1) for i in range(nu+1) for j in range(nv+1)]
for o,*_ in SH: bpy.data.objects.remove(o)
for o in COL: bpy.data.objects.remove(o)
# warm fairy lights along the hem, the doorway and the nose
def fairy(P,gap=.24):
    P=[V(p) for p in P]; d=0; nx=0
    for a,c in zip(P[:-1],P[1:]):
        L=(c-a).length
        while nx<=d+L: q=a.lerp(c,(nx-d)/L); q.z-=.02*abs(math.sin(nx*3)); g.lathe('glow',q,(0,0,1),[(-.019,0),(-.008,.017),(.008,.017),(.019,0)],7); nx+=gap
        d+=L
    b.tint=(.2,.2,.2); b.tube('dark',P,.004,4,cap=False); b.tint=(1,1,1)
fairy([(-2.1,-1.30,.53),(D0-.08,-1.30,.50),(D0-.10,-1.30,3.09),(X1,-1.30,3.10)]); fairy([(2.60,-1.30,.50),(2.60,-1.29,1.3),(2.60,-1.12,1.80),(2.62,-.5,1.95),(2.62,.3,1.95)],.11); fairy([(-.9,1.30,.56),(1.0,1.30,.56),(2.6,1.30,.54)])
for s in(-1,1): empty('head_'+('L' if s>0 else 'R'),(4.20,s*.80,.95)); g.box('red',(X0-.03,s*.95,.80),(.02,.12,.08),bev=.003)
b.make('body'); gl=g.make('glowA')
for o in gl: o.hide_render=True
for n,(x,y) in {'FL':(3.0,1.0),'FR':(3.0,-1.0),'RL':(-2.97,1.05),'RR':(-2.97,-1.05),'RL2':(-2.97,.72),'RR2':(-2.97,-.72)}.items(): wheel(n,x,y,.50,.27,rim=(.55,.52,.46))
finish_('lucy')
