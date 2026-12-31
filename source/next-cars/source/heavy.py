# Heavy Meta (Toronto, 2017; Marie Poliak, Kevin Bracken, Matt Von Wilde): a fire-breathing steel dragon on a GMC school bus, as it was in 2018. +x forward, +y left, +z up, metres, 0 = middle of the wheelbase on the ground.
# Sizes: cameras of eight photos solved together (hfit.py), edges read off with htrace.py. Head shape: straight side view and the close-up 007.
from lib2 import *
random.seed(7); it=np.interp; W1=(1,1,1)
M.update(hevhide=mat('hevhide',tex='hevhide_c.jpg',nor='hevhide_n.jpg',rough=.36,metal=.88),hevplate=mat('hevplate',tex='hevplate_c.jpg',rough=.40,metal=.8),hevwhite=mat('hevwhite',tex='hevwhite_c.jpg',rough=.55,metal=.05),hevsail=mat('hevsail',(1,1,1),.7,0),hevmesh=mat('hevmesh',(1,1,1),.55,.5),
 hevbus=mat('hevbus',(1,1,1),.42,.2),hevrod=mat('hevrod',(1,1,1),.5,.6),hevglass=mat('hevglass',(1,1,1),.08,.1),hevpane=mat('hevpane',(1,1,1),.08,.1),hevcloth=mat('hevcloth',(1,1,1),.85,0),hevled=mat('hevled',(1,1,1),.4,0),hevlamp=mat('hevlamp',(1,1,1),.2,0),hevball=mat('hevball',(1,1,1),.08,1),hevwood=mat('hevwood',tex='wood_c.jpg',nor='wood_n.jpg',rough=.8),hevsign=mat('hevsign',tex='hevsign_c.png',rough=.6),hevchain=mat('hevchain',(1,1,1),.45,.8))
DUST=(.62,.55,.46); K=.25
def lerp(a,b,t): return a+(b-a)*t
def mir(p,s): return V((p[0],p[1]*s,p[2]))
def bi(T,nu,nv): # smooth surface through a table of points
    A=np.array([cat(r,nv) for r in T]); return [[V(p) for p in r] for r in np.array([cat(A[:,j],nu) for j in range(A.shape[1])]).transpose(1,0,2)]
def arc(P,k=K,o=(0,0)): # picture laid on by real distances
    m=len(P[0])//2; A=[0]; U=[]
    for a,b in zip(P,P[1:]): A.append(A[-1]+(V(b[m])-V(a[m])).length)
    for r,a in zip(P,A):
        v=[0]
        for p,q in zip(r,r[1:]): v.append(v[-1]+(V(q)-V(p)).length)
        U.append([(o[0]+a*k,o[1]-(x-v[m])*k) for x in v])
    return U
class H(B2):
    def sh(s,m,P,ref,sides=(1,),uv=None,smooth=True,mask=None,close_v=False,o=None): # a sheet facing away from ref
        for sd in sides:
            Q=[[mir(p,sd) for p in r] for r in P]; t=0; R=mir(ref,sd)
            for i in range(0,len(Q)-1,max(1,len(Q)//9)):
                for j in range(0,len(Q[0])-1,max(1,len(Q[0])//9)):
                    a,b,d=Q[i][j],Q[i+1][j],Q[i][j+1]; t+=(b-a).cross(d-a).dot((a+b+d)/3-R)
            s.grid(m,Q,uv or arc(P,o=o or (rr(0,1),rr(0,1))),flip=t<0,smooth=smooth,mask=mask,close_v=close_v)
    def rod(s,pts,r,sides=(1,),m='hevrod',n=6,closed=False):
        for sd in sides: s.tube(m,[mir(p,sd) for p in pts],r,n,closed=closed)
    def fan(s,m,pts,ref=None,uv=None,k=.8,two=False,o=(0,0)): # flat plate
        p=[V(q) for q in pts]; c=sum(p,V())/len(p); n=V()
        for a,b in zip(p,p[1:]+p[:1]): n+=(a-c).cross(b-c)
        n.normalize(); f=tuple(range(len(p)))
        if ref is not None and n.dot(c-V(ref))<0: f=f[::-1]
        if uv is None: u=(p[1]-p[0]).normalized(); w=n.cross(u); uv=[(o[0]+(q-p[0]).dot(u)*k,o[1]+(q-p[0]).dot(w)*k) for q in p]
        s.add(m,p,[f]+([f[::-1]] if two else []),uv,smooth=False)
    def beads(s,a,b,r=.007,step=.06,m='hevrod',n=(0,0,1)): # tacks along an edge
        a,b=V(a),V(b); L=(b-a).length; k=max(1,int(L/step))
        for i in range(k): s.rivet(m,a.lerp(b,(i+.5)/k),n,r)
def chain(b,pts,link=.055,r=.0045,m='hevchain'): # real links, every second one turned
    q=[V(p) for p in pts]; L=[0]
    for a,c in zip(q,q[1:]): L.append(L[-1]+(c-a).length)
    k=int(L[-1]/link); at=lambda s:V([float(it(s,L,[p[i] for p in q])) for i in range(3)])
    for i in range(k):
        a,c=at(i*link-link*.12),at((i+1)*link+link*.12); d=(c-a).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); w=u if i%2 else w; h=(c-a)/2; mid=(a+c)/2; b.tube(m,[mid+h*math.cos(t)+w*math.sin(t)*link*.32 for t in np.linspace(0,2*pi,6,endpoint=False)],r,3,closed=True)
body=H(); TE=(.20,.16,.13); BLK=(.030,.031,.034)
# ------------------------------------------------ outline of the dragon's body
YP=[(.26,1.28),(.60,1.33),(1.2,1.41),(1.8,1.45),(2.2,1.43),(2.5,1.36),(2.75,1.24),(3.0,1.07),(3.15,.93),(3.30,.74)]
XF=[(.30,2.90),(.68,2.97),(1.22,3.05),(1.77,3.10),(2.22,3.10),(2.62,3.05)]
yp=lambda z:float(it(z,*zip(*YP))); xf=lambda z:float(it(z,*zip(*XF)))
def Y(x,z): # half width of the body
    k=max(0,(x-.9)/(xf(z)-.9)); b=max(0,(-2.4-x)/3.2); return yp(z)*math.sqrt(max(0,1-k**2.2))*(1-b*b)
def panel(top,bot,sides,nu=14,nv=12,off=0,wob=.0,edge=True,gx=None): # sheet between two edges given as lists of (x,z), laid on the body
    A,B_=cat(top,8),cat(bot,8); al=lambda A,t:[float(it(t,np.linspace(0,1,len(A)),A[:,i])) for i in(0,1)]; P=[]
    for i in range(nu+1):
        a,b=al(A,i/nu),al(B_,i/nu); r=[]
        for j in range(nv+1): t=j/nv; x,z=lerp(a[0],b[0],t),lerp(a[1],b[1],t); r.append(V((x,Y(x,z)+off+wob*math.sin(t*pi),z)))
        P.append(r)
    body.sh('hevhide',P,(0,0,1.5),sides)
    if edge:
        body.tint=TE
        for E in([r[0] for r in P],[r[-1] for r in P],P[0],P[-1]): body.rod(E,.0085,sides,n=5)
        body.tint=(.12,.10,.09)
        for E in([r[0] for r in P],[r[-1] for r in P]): # little hinges the sheets are bolted on with
            L=0
            for a,b in zip(E,E[1:]):
                L+=(b-a).length
                if L>.34:
                    L=0
                    for sd in sides: p=mir(b,sd); d=(b-a).normalized(); body.box('hevrod',p+V((0,sd*.012,.0)),(.055,.02,.03),Matrix.Rotation(-math.atan2(d.z,d.x),3,'Y'),.004)
        body.tint=W1
    return P
R,L=(-1,),(1,)
topz=lambda x:float(it(x,[-3.13,-2.75,-2.27,-1.64,-.8,-.38,-.09,.35,.83,1.31,1.6],[2.14,2.49,2.88,3.17,3.25,3.25,3.21,3.07,2.86,2.72,2.52]))
arch=lambda x:float(it(x,[-2.66,-2.44,-2.09,-1.58,-1.18,-.82,-.44,-.12],[.92,1.17,1.37,1.49,1.48,1.40,1.23,.98]))
edgeT=lambda a,b,n=5:[(x,topz(x)) for x in np.linspace(a,b,n)]; edgeB=lambda a,b,n=5:[(x,arch(x)) for x in np.linspace(a,b,n)]
g=.035
panel([(-3.13,2.14),(-2.75,2.49),(-2.45,2.74),(-2.16-g,topz(-2.18))],[(-2.66,.92),(-2.58,1.02),(-2.50,1.11),(-2.40-g,1.20)],R,8,14,.03)
panel(edgeT(-2.16+g,-1.60-g),edgeB(-2.40+g,-1.68-g),R,8,16)
panel(edgeT(-1.60+g,-.94-g),edgeB(-1.68+g,-1.0-g),R,8,16,.025)
panel(edgeT(-.94+g,-.07-g),edgeB(-1.0+g,-.13),R,10,16,.01)
panel(edgeT(-.05,.82),[(-.05,2.37),(.2,2.37),(.5,2.36),(.82,2.35)],R,9,8,.03)
RIM=[(1.31,2.70),(1.60,2.50),(1.89,2.22),(2.07,1.91),(2.19,1.47),(2.24,1.13),(2.22,.80),(2.14,.50)] # front edge of the body, where the mesh chest begins
rx=lambda z:float(it(-z,[-p[1] for p in RIM],[p[0] for p in RIM])); rxs=lambda z,d:rx(z)-d
# right front sheet: goes over the cab window with a strip along the rim
panel([(.86,topz(.86)),(1.05,2.79),(1.31,2.70),(1.60,2.50)],[(.85,2.24),(1.05,2.24),(1.35,2.23),(1.86,2.24)],R,10,6)
panel([(.85,2.24),(1.05,2.24),(1.35,2.23),(1.59,2.22)],[(.75,.54),(1.0,.62),(1.25,.72),(1.51,.80)],R,8,14,edge=False)
panel([(.865,2.80),(.86,2.2),(.80,1.3),(.755,.54)],[(.885,2.80),(.88,2.2),(.82,1.3),(.775,.54)],R,14,1,.012)
# left: front sheet, then the wall over and under the windows
panel([(.88,2.86),(1.05,2.79),(1.31,2.70),(1.50,2.55)],[(.92,.52),(1.2,.55),(1.5,.58),(1.72,.62)],L,10,22)
P=[]; 
panel([(.02,3.19),(.30,3.08),(.60,2.96),(.82,2.88)],[(.02,.96),(.30,.84),(.62,.62),(.84,.46)],L,9,22,.02)
panel(edgeT(-1.45,-.02),[(-1.45,2.30),(-1.0,2.30),(-.5,2.30),(-.02,2.30)],L,13,10,.0)
panel([(-2.92,2.52),(-2.4,2.82),(-1.9,3.08),(-1.48,3.20)],[(-2.92,2.30),(-2.4,2.30),(-1.9,2.30),(-1.48,2.30)],L,13,9,.02)
ALF=lambda x:float(it(x,[-2.94,-2.51,-2.11,-1.58,-1.02,-.31,.02],[.58,.87,1.08,1.26,1.34,1.22,1.05]))
panel([(-2.92,1.44),(-2.0,1.44),(-1.0,1.44),(-.02,1.44)],[(x,ALF(x)) for x in np.linspace(-2.92,-.02,9)],L,18,4)
# windows on the left: four frames with a blind box behind each
body.tint=(.42,.39,.36)
for z in(1.46,2.27): body.rod([(x,Y(x,z)+.015,z) for x in np.linspace(-2.92,.0,9)],.022,L,n=4)
for i in range(5):
    x=lerp(-2.90,-.02,i/4); body.tint=(.42,.39,.36); body.rod([(x,Y(x,z)+.015,z) for z in(1.46,1.85,2.27)],.024,L,n=4)
for i in range(4):
    a,b=lerp(-2.90,-.02,i/4),lerp(-2.90,-.02,(i+1)/4); c=(a+b)/2; body.tint=(.018,.017,.017); body.fan('hevbus',[(x,Y(x,z)-.09,z) for x,z in((a,1.46),(b,1.46),(b,2.27),(a,2.27))],(c,0,1.8))
    body.tint=(.07,.065,.06); body.rod([(c+dx,Y(c,1.8)-.03,1.84+dz) for dx,dz in((-.235,-.27),(.235,-.27),(.235,.23),(-.235,.23))],.024,L,n=4,closed=True); body.tint=(.36,.335,.30); body.box('hevplate',(c,Y(c,1.8)-.045,1.82),(.42,.03,.45))
# ------------------------------------------------ the bus itself, black under the steel
def slab(x0,x1,prof,sides=(1,-1),m='hevbus',tint=BLK,uvk=1):
    body.tint=tint; body.sh(m,[[V((x,y,z)) for y,z in prof] for x in np.linspace(x0,x1,9)],(0,0,1.4),sides)
slab(-2.92,.92,[(0,2.98),(.55,2.95),(.88,2.82),(1.06,2.60),(1.13,2.25),(1.15,1.4),(1.15,.50),(1.10,.42)])
body.tint=(.05,.05,.052)
for z in(.78,1.02,1.12,1.22): body.rod([(-2.9,1.155,z),(-.1,1.155,z)],.012,(1,-1),n=4,m='hevbus')
body.tint=(.55,.09,.03)
for s in(1,-1): body.box('hevlamp',(-1.05,s*1.16,1.33),(.11,.02,.04))
bk=[(0,2.98),(.55,2.95),(.88,2.82),(1.06,2.60),(1.13,2.25),(1.15,1.4),(1.15,.50)]; body.tint=BLK
body.sh('hevbus',[[V((-2.92-.14*(1-t*t),y*t,.5+(z-.5)*(1 if t>.99 else lerp(.97,1,t)))) for y,z in bk] for t in(0,.5,.85,1)],(0,0,1.5),(1,-1))
for y in(-.62,0,.62): # back windows and emergency door
    body.tint=(.10,.11,.12); body.box('hevglass',(-3.06+.03*abs(y),y,2.05),(.02,.48,.55),Matrix.Rotation(-y*.12,3,'Z'),.01); body.tint=(.02,.02,.02); body.box('hevbus',(-3.05+.03*abs(y),y,2.05),(.02,.56,.63),Matrix.Rotation(-y*.12,3,'Z'),.01)
body.tint=(.8,.08,.04)
for y in(-.95,-.70,.70,.95): body.lathe('hevlamp',(-2.98,y,2.62),(-1,0,.1),[(0,.07),(.04,.065),(.055,0)],14)
# back door stands open to the right, as in the photo
body.tint=BLK; D0=V((-3.10,-.55,0)); 
for q,w in(((-3.10,-.62,1.55),(-3.95,-1.02,1.55)),): 
    a,b=V(q),V(w); z=V((0,0,.92)); e=(b-a).normalized(); body.fan('hevbus',[a-V((0,0,.55)),b-V((0,0,.55)),b,a],None,two=True); body.tint=(.03,.03,.032); body.rod([a,b,b+z,a+z],.04,m='hevbus',n=6,closed=True); body.tint=(.30,.36,.42); body.fan('hevglass',[a+e*.05,b-e*.05,b-e*.05+z,a+e*.05+z],None,two=True)
# floor frame, axles, exhaust, tow hitch
body.tint=(.045,.04,.036)
for s in(1,-1): body.box('hevrod',(-.6,s*.42,.50),(6.0,.07,.16))
for x in(-1.765,1.765): body.box('hevrod',(x,0,.37),(.12,1.7,.12)); body.lathe('hevrod',(x,-.02,.37),(1,0,0),[(-.18,0),(-.14,.13),(.14,.13),(.18,0)],14)
body.box('hevrod',(-.2,0,.48),(1.4,.62,.24)); body.box('hevrod',(-3.0,0,.46),(.5,1.9,.12)); body.tint=(.09,.07,.055); body.rod([(1.2,-.62,.42),(-.8,-.66,.40),(-2.9,-.66,.38),(-3.3,-.68,.40)],.04,n=8); body.lathe('hevrod',(-2.1,-.66,.40),(1,0,0),[(-.35,.04),(-.33,.10),(.33,.10),(.35,.04)],12)
# ------------------------------------------------ door on the right: open folding glass door, dark stairwell, steps
dx0,dx1=-.04,.80; yd=lambda z:-(Y(.38,z)+.0)
body.tint=(.012,.012,.012); body.fan('hevbus',[(dx0,-.62,.3),(dx1,-.62,.3),(dx1,-.62,2.4),(dx0,-.62,2.4)],(.4,1,1.3))
for x in(dx0,dx1): body.tint=(.03,.03,.03); body.fan('hevbus',[(x,-.62,.3),(x,-1.36,.3),(x,-1.42,1.6),(x,-1.38,2.38),(x,-.62,2.4)],(x-.1 if x<.3 else x+.1,-1,1.3),two=True)
body.tint=(.02,.02,.02); body.fan('hevbus',[(dx0,-.62,2.38),(dx1,-.62,2.38),(dx1,-1.40,2.38),(dx0,-1.40,2.38)],(.4,-1,3),two=True)
for i,(z,y) in enumerate(((.40,-1.27),(.66,-1.03),(.92,-.80))):
    body.tint=(.20,.19,.175); body.box('hevplate',(.38,y+.0,z),(.80,.30,.03)); body.tint=(.10,.095,.09); body.box('hevplate',(.38,y-.13,z-.11),(.80,.02,.20))
body.tint=(.46,.445,.41)
for x in(dx0+.015,dx1-.015): body.rod([(x,-(Y(x,z)+.0),z) for z in(.30,.8,1.4,2.0,2.38)],.026,n=4)
def leaf(x0,y0,x1,y1): # one door leaf
    a,b=V((x0,y0,.42)),V((x1,y1,.42)); z=V((0,-.02,1.92)); body.tint=(.50,.485,.45); body.rod([a,b,b+z,a+z],.024,n=4,closed=True); body.rod([a+z*.18,b+z*.18],.02,n=4); body.tint=(.16,.18,.19); body.fan('hevglass',[a+z*.18,b+z*.18,b+z,a+z],None,two=True); body.tint=(.30,.29,.27); body.fan('hevplate',[a,b,b+z*.18,a+z*.18],None,two=True)
leaf(.03,-1.40,.20,-1.74); leaf(.20,-1.74,.32,-1.45); leaf(.77,-1.40,.67,-1.72); 
# ------------------------------------------------ cab of the GMC Savana inside the chest
cab=[(.9,2.62,1.02),(1.05,2.02,1.02),(1.72,1.36,1.0),(2.40,1.25,.86),(2.64,1.14,.66),(2.68,.62,.66),(2.62,.42,.66)]
body.tint=(.05,.052,.056); body.sh('hevbus',[[V((x,y*w,z)) for y in(-1,-.8,-.4,0,.4,.8,1)] for x,z,w in cab[2:]],(1.5,0,.5)); body.tint=(.028,.028,.03); body.sh('hevbus',[[V((x,w,z)),V((x,w+.02,(z+.42)/2)),V((x,w,.42))] for x,z,w in [cab[0],cab[1],cab[2],cab[3],cab[4]]],(1.5,0,.8),(1,-1))
pane=H(); pane.tint=(.13,.16,.18); pane.fan('hevpane',[(1.70,-.92,1.38),(1.70,.92,1.38),(1.07,.90,2.02),(1.07,-.90,2.02)],(0,0,1)); 
for s in(1,-1): body.tint=(.12,.15,.17); body.fan('hevglass',[(1.62,s*1.03,1.40),(1.06,s*1.03,1.98),(.92,s*1.03,1.98),(.92,s*1.03,1.40)],(1.2,0,1.6))
body.tint=(.02,.02,.02); body.rod([(1.70,-.92,1.38),(1.07,-.90,2.02),(1.07,.90,2.02),(1.70,.92,1.38)],.028,m='hevbus',closed=True,n=5)
body.tint=(.02,.02,.022); pane.make('pane'); body.fan('hevbus',[(1.72,-1.0,.42),(1.72,1.0,.42),(1.72,1.0,1.36),(1.72,-1.0,1.36)],None,two=True); body.fan('hevbus',[(.9,-1.0,.44),(1.72,-1.0,.44),(1.72,1.0,.44),(.9,1.0,.44)],None,two=True); body.box('hevbus',(2.685,0,.93),(.05,1.30,.36)); body.tint=(.30,.30,.30)
for z in(.80,.90,1.0): body.box('hevrod',(2.735,0,z),(.02,.72,.022))
body.box('hevrod',(2.70,0,.60),(.13,1.36,.17),None,.03)
for s in(1,-1): body.tint=(.95,.88,.72); body.box('hevlamp',(2.715,s*.51,.97),(.03,.24,.15)); body.tint=(1.,.42,.06); body.box('hevlamp',(2.713,s*.51,.83),(.03,.24,.07))
# the heart: a mirror ball hangs in the chest
hb=H(); hb.tint=(.62,.64,.68); C=V((2.40,0,2.12)); r_=.20; ns=14
for i in range(ns): # flat facets
    a0,a1=pi*i/ns-pi/2,pi*(i+1)/ns-pi/2; k=26
    for j in range(k):
        t0,t1=2*pi*j/k,2*pi*(j+1)/k; q=[V((math.cos(a)*math.cos(t),math.cos(a)*math.sin(t),math.sin(a)))*r_ for a,t in((a0,t0),(a0,t1),(a1,t1),(a1,t0))]; n_=sum(q,V()).normalized()
        if i in(0,ns-1): q=[x for u,x in enumerate(q) if u!=(0 if i==0 else 2)]
        hb.fan('hevball',q,(0,0,0),k=1)
heart=empty('heart',C); hb.make('heart',parent=heart)
body.tint=(.06,.055,.05); body.rod([(2.40,0,2.30),(2.40,0,2.72)],.006,n=4)
# ------------------------------------------------ chest: perforated metal between ribs
def chest(th,z): # th: 0 in front, 1 at the rim of the body
    x0,x1=rx(z),xf(z); a=th*pi/2
    xs=x0+(x1-x0)*math.cos(a)**.9 if th<1 else x0; return V((xs,Y(xs,z),z))
ZS=np.linspace(2.62,.34,15); P=[[chest(t,z) if s>0 else mir(chest(t,z),-1) for z in ZS] for s,t in [(1,t) for t in np.linspace(1,0,13)]+[(-1,t) for t in np.linspace(0,1,13)[1:]]]
body.tint=(.19,.155,.12); U=arc(P,1.0); body.sh('hevmesh',P,(1.5,0,1.5),uv=U)
body.tint=(.17,.135,.105)
for t in(1,.52,.18): body.rod([chest(t,z)+V((.004,.004,0)) for z in ZS],.016 if t<1 else .022,(1,-1),n=5)
for z in(2.62,1.45,.36): body.rod([p+V((.004,0,0)) for p in [chest(t,z) for t in np.linspace(1,0,12)]+[mir(chest(t,z),-1) for t in np.linspace(0,1,12)[1:]]],.013,n=5)
# ------------------------------------------------ collar and neck
RG=[ # back x,z ; front x,z ; half width
 ((1.52,3.86),(2.58,3.74),.50),((1.52,3.97),(2.57,4.00),.485),((1.60,4.33),(2.60,4.22),.465),((1.73,4.52),(2.68,4.38),.445),((1.93,4.79),(2.82,4.54),.415),((2.14,5.04),(2.98,4.66),.39),((2.38,5.29),(3.16,4.76),.365),((2.66,5.47),(3.36,4.83),.345),((2.98,5.57),(3.56,4.88),.33),((3.28,5.58),(3.70,4.93),.31)]
nk=cat([(a[0]+.10*sm(1.5,2.6,a[0]),a[1]-.05*sm(4.6,5.4,a[1]),*b,w) for a,b,w in RG],5); NV=30
def ring(i,k=1,j0=0): # points round the neck, from the back over the left side
    a=nk[i]; B_,F=V((a[0],0,a[1])),V((a[2],0,a[3])); c=(B_+F)/2; h=(B_-F)/2; return [c+h*math.cos(t)*k+V((0,a[4]*math.sin(t)*k,0)) for t in np.linspace(0,2*pi,NV+1)]
SEG=[(0,13),(12,28),(27,len(nk)-1)] # three sleeves, each over the next
for q,(i0,i1) in enumerate(SEG):
    n=i1-i0; P=[ring(i,1.045-.055*(i-i0)/n+(.0)) for i in range(i0,i1+1)]; body.tint=W1; body.sh('hevhide',P,nk[(i0+i1)//2][0:1].tolist()*0 or ((nk[(i0+i1)//2][0]+nk[(i0+i1)//2][2])/2,0,(nk[(i0+i1)//2][1]+nk[(i0+i1)//2][3])/2))
    body.tint=TE; body.rod(P[0][:-1],.010,closed=True,n=5)
    for j in range(0,NV,5): p=P[1][j]; c=(P[1][0]+P[1][NV//2])/2; body.rivet('hevrod',p,(p-c),.016)
# collar: shoulders that sweep up from the top of the chest to the neck
body.tint=W1; P=[]; ths=np.linspace(-1.0,1.0,41)
rim=[]
for s in ths:
    t=abs(s); 
    if t<=.62: p=chest(t/.62,2.62)
    else: x=lerp(1.40,.98,(t-.62)/.38); z=lerp(2.65,2.76,(t-.62)/.38); p=V((x,Y(x,z)+.015,z))
    if t<=.62 and t>.5: p.z=lerp(2.62,2.65,(t-.5)/.12)
    rim.append(mir(p,1 if s>=0 else -1))
T0=ring(0,.985)
for s,p in zip(ths,rim):
    a=pi-abs(s)*pi*.60; B_=nk[0]; c=V(((B_[0]+B_[2])/2,0,(B_[1]+B_[3])/2)); h=(V((B_[0],0,B_[1]))-V((B_[2],0,B_[3])))/2; q=c+h*math.cos(a)*.985+V((0,B_[4]*math.sin(a)*.985*(1 if s>=0 else -1),0)); 
    top=1-.80*sm(.55,1.,abs(s)); r=[]
    for k in np.linspace(0,1,13):
        k*=top; e=k; d=p.lerp(q,k); out=V((d.x-1.9,d.y,0)); out.normalize(); d+=out*(.13*math.sin(pi*min(1,k*1.25)) if k<.8 else 0)*(1-k*.3); d+=out*(-.05*math.sin(pi*k)) if k>.8 else V(); d.z=lerp(p.z,q.z,k**.93); r.append(d)
    P.append(r)
body.sh('hevhide',P,(1.9,0,2.9)); body.tint=TE; body.rod(rim,.016,n=5); body.rod([r[-1] for r in P],.011,n=5); COL=P
# cage of hoops in the gap behind the neck, gas bottles, hoses
body.tint=(.10,.095,.09)
for z,w in((3.30,.62),(3.52,.56),(3.72,.50)): body.rod([(2.0-.62*math.cos(t),w*math.sin(t),z) for t in np.linspace(-1.9,1.9,17)],.011,n=5)
for t in np.linspace(-1.5,1.5,7): body.rod([(2.0-.66*math.cos(t),.66*math.sin(t),3.05),(2.0-.56*math.cos(t),.50*math.sin(t),3.86)],.010,n=4)
for i,(x,y) in enumerate(((1.24,-.50),(1.22,.10),(1.26,.56))):
    body.tint=(.78,.77,.73); body.lathe('hevwhite',(x,y,2.92),(0,0,1),[(0,.13),(.02,.155),(.34,.155),(.40,.12),(.43,.05),(.47,.05),(.47,0)],20); body.torus('hevwhite',(x,y,3.46),(0,0,1),.10,.012,18,5); body.tint=(.35,.33,.30); body.lathe('hevrod',(x,y,3.38),(0,0,1),[(0,.02),(.07,.02),(.07,.035),(.09,.035),(.09,0)],10); body.tint=(.45,.04,.03) if i<1 else (.03,.03,.03); body.rod(cat([(x,y,3.44),(x+.15,y*.9,3.52),(x+.35,y*.6,3.48),(x+.55,y*.35,3.80)],5),.014,n=5)
# floodlights on the collar
for s in(1,-1):
    p=V((2.42,s*.98,2.84)); body.tint=(.10,.10,.10); body.box('hevrod',p,(.10,.20,.15),Matrix.Rotation(s*.5,3,'Z')@Matrix.Rotation(-.5,3,'Y'),.012); body.rod([(2.36,s*.90,2.66),p],.012,n=4); body.tint=(1,.86,.62); d=Matrix.Rotation(s*.5,3,'Z')@Matrix.Rotation(-.5,3,'Y'); body.box('hevlamp',p+d@V((.052,0,0)),(.008,.17,.12),d,.003)
# ------------------------------------------------ scales down the back of the neck
sc_=[(1.95,-.02),(2.17,0),(2.42,0),(2.68,0),(2.98,0)]
bx=[r[0] for r in nk]; 
for q,(x,_) in enumerate(sc_[:]):
    i=int(np.argmin(abs(np.array(bx)-x-.20))); j=int(np.argmin(abs(np.array(bx)-x+.10))); A0,A1=ring(i,1.02),ring(j,1.02); c0=(A0[0]+A0[NV//2])/2; c1=(A1[0]+A1[NV//2])/2; f0=(A0[0]-c0); f1=(A1[0]-c1); al=(A1[0]-A0[0]).normalized(); w0,w1=.33-.02*q,.36-.02*q; P=[]
    out=(f0+f1).normalized()
    for t in np.linspace(0,1,8): # from under the scale before it to the lifted edge
        r=[]
        for u in np.linspace(-1,1,13):
            a=u*1.15; w=lerp(w0,w1,t); base=c0.lerp(c1,t)+(f0.lerp(f1,t))*math.cos(a)*1.02+V((0,w*1.10*math.sin(a),0)); tip=(1-abs(u))**1.7; p=base+out*(.035*t+.075*t**2.2*(.25+.75*(1-u*u))+.09*t**5*tip)+al*(.24*t**2.5*tip-.06*(u*u)*t); r.append(p)
        P.append(r)
    body.tint=(.95,.95,.95); body.sh('hevwhite',P,c0-out*.6,uv=arc(P,.9)); body.tint=(.55,.52,.48); body.rod(P[-1],.0055,n=4)
# ------------------------------------------------ tail: an open trough that curls up into a cone
TL=[((-2.46,.64),(-3.30,2.02),1.27),((-3.22,.50),(-3.62,1.76),1.20),((-3.80,.46),(-4.02,1.50),1.08),((-4.40,.50),(-4.38,1.43),.96),((-4.98,.68),(-4.70,1.50),.83),((-5.40,1.00),(-4.86,1.72),.71),((-5.66,1.45),(-4.95,1.95),.61),((-5.78,1.95),(-5.00,2.06),.53),((-5.80,2.30),(-5.02,2.12),.47),((-5.74,2.62),(-5.13,2.50),.37),((-5.66,2.92),(-5.21,2.86),.27),((-5.55,3.20),(-5.27,3.18),.17),((-5.48,3.32),(-5.31,3.31),.12)]
tl=cat([(*a,*b,w) for a,b,w in TL],4); TLl=[((-2.93,.56),(-2.95,2.42),1.27),((-3.22,.50),(-3.36,1.96),1.22),((-3.80,.46),(-3.96,1.56),1.08)]+TL[3:]; tll=cat([(*a,*b,w) for a,b,w in TLl],4); prof=[(1,.88),(.86,.985),(.68,1.04),(.48,1.03),(.30,.96),(.15,.84),(.05,.68),(0,.50),(-.02,.25),(-.02,0)]
def tsec(i,sgn=1): a=(tll if sgn>0 else tl)[i]; O,I=V((a[0],0,a[1])),V((a[2],0,a[3])); return [O.lerp(I,h)+V((0,a[4]*w*sgn,0)) for h,w in prof]
nT=len(tl); iC=32; body.tint=W1
for i0,i1,gr in((0,13,1.0),(13,29,.985),(28,nT-1,1.03)):
    for s in(1,-1):
        P=[[p if gr==1 else V((p.x,p.y*gr,p.z)) for p in tsec(i,s)] for i in range(i0,i1+1)]; 
        if gr==1.0 and s>0: # on the left the first sheet reaches the window wall and ends in a horn
            for r in P[:1]: pass
        c=tl[(i0+i1)//2]; body.tint=W1; body.sh('hevhide',P,((c[0]*.4+c[2]*.6),0,(c[1]*.4+c[3]*.6)))
        body.tint=TE; body.rod([r[0] for r in P],.012,n=5); body.rod(P[0],.012,n=5); body.rod(P[-1],.010,n=5)
        for r in P[2::3]: body.tint=(.10,.085,.075); body.rivet('hevrod',r[0].lerp(r[1],.35),(0,s,.2),.013); body.rivet('hevrod',r[6],(0,s,-.5),.013)
# the cone is closed in front, with a lip at its foot
P=[]
for i in range(29,nT): a=tl[i]; I=V((a[2],0,a[3])); O=V((a[0],0,a[1])); w=a[4]*1.03*.88; d=(I-O).normalized(); P.append([I+V((0,w*u,0))+d*(.09*a[4]/.5*(1-u*u)) for u in np.linspace(-1,1,9)])
P=[[p+V((.05,0,-.03)) for p in P[0]]]+P; body.tint=W1; body.sh('hevhide',P,(-5.5,0,2.6)); body.tint=TE; body.rod(P[0],.012,n=5)
# white fins on the tail, traced in the 2018 side view
def onT(i,h,s,o=.02): a=(tll if s>0 else tl)[min(i,nT-1)]; O,I=V((a[0],0,a[1])),V((a[2],0,a[3])); hs=[p[0] for p in prof][::-1]; ws=[p[1] for p in prof][::-1]; return O.lerp(I,h)+V((0,(a[4]*float(it(h,hs,ws))+o)*s,0))
for s in(1,-1):
    for A,B_ in (([(2,.97),(4,.985),(6,.99),(8,.99),(9.5,.985)],[(2.2,.80),(4.2,.84),(6.2,.88),(8,.93),(9.6,.975)]),([(19.5,.42),(21,.30),(23,.24),(25,.28),(26.5,.33)],[(19.4,.30),(20.5,.15),(23,.08),(25.4,.14),(27,.24)]),([(32,.52),(35,.50),(38,.50),(41,.50),(43.5,.49)],[(32,.28),(35,.25),(38,.25),(41,.30),(43.8,.44)])):
        P=[[onT(int(round(a[0])),a[1],s,.030),onT(int(round(b[0])),b[1],s,.115)] for a,b in zip(cat(A,2),cat(B_,2))]; body.tint=(1,1,1); body.sh('hevwhite',P,(-4.8,0,1.5),uv=arc(P,.7),smooth=False); body.tint=(.5,.47,.43); body.rod([r[0] for r in P]+[r[-1] for r in P][::-1],.005,n=4,closed=True)
# loudspeaker hole in the tail's side
for s in(-1,):
    c=onT(1,.36,s,.012); c.x=-2.98; n_=V((-.1,s,-.05)).normalized(); u=n_.cross(V((0,0,1))).normalized(); w=u.cross(n_); body.tint=(.015,.013,.012); body.fan('hevbus',[c+n_*.012+(u*math.cos(t)+w*math.sin(t))*.165 for t in np.linspace(0,2*pi,20,endpoint=False)],c-n_); body.tint=(.26,.21,.17); body.fan('hevmesh',[c+n_*.024+(u*math.cos(t)+w*math.sin(t))*.17 for t in np.linspace(0,2*pi,20,endpoint=False)],c-n_,k=.42,two=True); body.torus('hevrod',c+n_*.02,n_,.17,.009,22,5)
body.tint=(.20,.18,.16); body.rod([(-5.39,0,3.0),(-5.39,0,3.42),(-5.42,0,3.56)],.022,n=8); body.rod([(-5.36,.05,3.2),(-5.35,.05,3.62)],.006,n=4); body.tint=(.10,.09,.08); body.rod([(-3.0,0,.42),(-4.6,0,.42)],.03,n=6)
for i in range(3,40,6): a=tl[i]; O=V((a[0],0,a[1])); I=V((a[2],0,a[3])); q=O.lerp(I,.94); body.rod([q+V((0,a[4]*.9*u,-.10*(1-u*u))) for u in np.linspace(-1,1,7)] if i<28 else [q,q+V((.01,0,.01))],.012,n=5)
# ------------------------------------------------ mudguards like shells, with claws in front
def guard(top,claw,s,yi,yo,zb,plate):
    A=cat(top,4); P=[]; zb_=lambda x:zb
    for x,z in A: h=max(0,z-zb); k=min(1,h/.30); P.append([V((x,s*yi,z+.02)),V((x,s*lerp(yi,yo,.55),z)),V((x,s*lerp(yi,yo,.85),z-.18*h)),V((x,s*yo,z-.48*h)),V((x,s*(yo+.015),z-.78*h)),V((x,s*(yo-.01),min(z,zb)))])
    body.tint=W1; body.sh('hevhide',P,(A[len(A)//2][0],0,.3),(1,)); body.tint=TE; body.rod([r[-1] for r in P],.011,n=5); body.rod([r[0] for r in P],.009,n=5); 
    for r in P[2::3]: body.tint=(.10,.085,.075); body.rivet('hevrod',r[1],(0,s*.4,1),.012); body.rivet('hevrod',r[4]+V((0,0,-.02)),(0,s,0),.012)
    for tri in claw: # folded blades: ridge, upper edge, lower edge
        a,b,c,d=[V((x,s*y,z)) for x,y,z in tri]; body.tint=W1; body.fan('hevhide',[a,b,d],(a.x-.3,0,.2),k=K,o=(rr(0,1),rr(0,1))); body.fan('hevhide',[b,c,d],(a.x-.3,0,.2),k=K,o=(rr(0,1),rr(0,1))); body.tint=TE; body.rod([a,d,c],.008,n=4); body.rod([b,d],.007,n=4)
    a,b=plate; q=[V((a[0],s*(yo+.03),a[1])),V((b[0],s*(yo+.03),b[1]-.02)),V((b[0]-.06,s*(yo+.13),b[1]-.085)),V((a[0]+.02,s*(yo+.13),a[1]-.115))]; body.tint=(.97,.97,.96); body.fan('hevwhite',q,(a[0],0,-1),two=True); body.tint=(.5,.47,.43); body.rod(q,.005,n=4,closed=True)
for s in(1,-1):
    guard([(-2.53,.54),(-2.42,.77),(-2.31,.91),(-2.03,1.12),(-1.63,1.19),(-1.23,1.08),(-.99,.95),(-.84,.88)],[((-.98,1.30,.99),(-.90,1.52,.80),(-.92,1.56,.52),(-.36,1.52,.42)),((-1.12,1.28,1.05),(-1.02,1.46,.93),(-.96,1.55,.72),(-.52,1.50,.60))],s,1.17,1.58,.53,((-1.35,.72),(-.66,.70)))
    guard([(.72,.52),(.86,.68),(1.02,.78),(1.31,.86),(1.60,.86),(1.85,.80),(2.02,.75)],[((1.92,1.10,.80),(2.00,1.24,.68),(1.98,1.32,.52),(2.56,1.12,.44)),((1.80,1.02,.84),(1.90,1.16,.78),(1.95,1.26,.64),(2.36,1.16,.62))],s,1.02,1.36,.52,((1.05,.70),(1.72,.70)))
# ------------------------------------------------ deck: planks, rails, awning, DJ desk, loudspeakers
body.tint=(.52,.47,.41); 
def Yd(x): return min(1.02,Y(x,topz(max(-2.6,x)))-.02)
for i in range(14): y=lerp(-.93,.93,i/13); xa=-2.85; xb=1.02 if abs(y)<.8 else .82; body.box('hevwood',((xa+xb)/2,y,2.985+0*y),(xb-xa,.128,.03),None,.004)
RL=(.055,.05,.047); body.tint=RL
def post(x,y,z0,z1,r=.017): body.rod([(x,y,z0),(x,y,z1)],r,n=6)
hs=[(-2.86,1.0),(-2.55,1.0),(-2.0,1.02),(-1.35,1.02),(-.75,1.02),(-.1,1.0),(.60,.96)]
for s in(1,-1):
    for x,y in hs: post(x,s*y,2.9,3.97)
    for z in(3.97,3.48): body.rod([(x,s*y,z) for x,y in hs]+([(1.22,s*.80,z-.02)] if z>4 else []),.017,n=6)
    post(1.22,s*.80,2.8,3.96); body.rod([(1.22,s*.80,3.96),(.60,s*.96,3.42)],.017,n=6)
for z in(3.97,3.48): body.rod([(-2.86,-1.,z),(-2.86,1.,z)],.017,n=6)
for y in(-.6,-.2,.2,.6): post(-2.86,y,2.85,3.97,.012)
for s in(1,-1): # ladder cage at the back corners
    body.rod([(-2.86,s*.45,2.85),(-3.12,s*.45,2.6),(-3.12,s*.45,1.1)],.016,n=5)
for z in np.arange(1.25,2.8,.3): body.rod([(-3.12,-.45,z),(-3.12,.45,z)],.012,n=5) if 0 else None
# awning on four poles: sun-bleached cloth, sagging, with a scalloped edge
cx0,cx1,cy,cz=-1.98,.52,1.08,4.92; PO=[(cx0,-cy),(cx0,cy),(cx1,-cy),(cx1,cy),(-.75,-cy),(-.75,cy)]
body.tint=(.07,.065,.06)
for x,y in PO: post(x,y*.94,2.9,cz+.02 if x>-.7 else cz-.03,.021)
body.rod([(cx1,-cy-.12,cz),(cx1,cy+.12,cz)],.018); body.rod([(cx0-.1,-cy,cz-.05),(cx0-.1,cy,cz-.05)],.018); body.rod([(cx0-.1,-cy*.94,cz-.05),(cx1+.25,-cy*.94,cz+.01)],.014); body.rod([(cx0-.1,cy*.94,cz-.05),(cx1+.25,cy*.94,cz+.01)],.014)
P=[]
for i in range(25):
    u=i/24; r=[]
    for j in range(17):
        v=j/16; sag=.10*(math.sin(pi*v)*.6+.4*abs(math.sin(2*pi*u)))*math.sin(pi*min(1,max(0,v))); e=.045*(abs(math.sin(pi*u*4))**.7)*(1 if j in(0,16) else 0); w=.022*math.sin(u*31+v*9)*math.sin(pi*v)
        r.append(V((lerp(cx0-.1,cx1,u)-(.0),lerp(-cy,cy,v)*(1-.05*math.sin(pi*u*2)**2),lerp(cz-.05,cz,u)-sag+w-(.07-e if j in(0,16) else 0))))
    P.append(r)
body.tint=(.80,.72,.58); U=[[(i/24*2,j/16*1.6) for j in range(17)] for i in range(25)]; body.sh('hevcloth',P,(-1,0,0),uv=U); 
# DJ desk with the name on both sides
body.tint=(.045,.043,.04); body.box('hevbus',(-.14,0,3.74),(1.36,.80,.34),None,.02); body.box('hevbus',(-.14,0,3.92),(1.46,.90,.04))
for x in(-.78,.50):
    for y in(-.36,.36): body.rod([(x,y,2.98),(x,y,3.6)],.02,n=4)
body.tint=(.12,.12,.12); body.box('hevbus',(-.35,.12,3.97),(.42,.32,.08)); body.box('hevbus',(.20,.12,3.97),(.42,.32,.08)); body.box('hevbus',(-.07,-.2,3.98),(.28,.34,.09))
for x in(-.35,.20): # two players, a mixer with knobs, headphones on a hook
    body.tint=(.20,.20,.21); body.lathe('hevrod',(x,.10,4.01),(0,0,1),[(0,.13),(.018,.13),(.022,.12),(.022,0)],22); body.tint=(.55,.55,.56); body.lathe('hevrod',(x,.10,4.03),(0,0,1),[(0,.05),(.006,.05),(.006,0)],14); body.tint=(.1,.5,1.); body.box('hevled',(x,.235,4.02),(.16,.05,.008))
for i in range(4):
    for j in range(5): body.tint=(.5,.5,.5); body.rivet('hevrod',(-.16+i*.06,-.32+j*.055,4.025),(0,0,1),.012)

for s in(1,):
    body.tint=W1; a,b=(-.89,.61) if s<0 else (.61,-.89); y=s*1.045; q=[(a,y,3.52),(b,y,3.52),(b,y,3.90),(a,y,3.90)]; body.fan('hevsign',q,(0,0,3.7),uv=[(0,0),(1,0),(1,1),(0,1)]); body.tint=(.03,.03,.03); body.fan('hevbus',[V(p)-V((0,s*.01,0)) for p in q],(0,s*3,3.7))
def speaker(c,sz,s,rz=0): # a box with a dusty grille
    R_=Matrix.Rotation(rz,3,'Z'); body.tint=(.05,.048,.046); body.box('hevbus',c,sz,R_,.02); body.tint=(.21,.185,.155) if s>0 else (.045,.043,.042); body.box('hevcloth',V(c)+R_@V((0,s*(sz[1]/2+.004),0)),(sz[0]*.92,.02,sz[2]*.92),R_,.012)
for x,z in((.22,2.46),(.22,2.91),(-2.80,2.52),(-2.80,2.97)): speaker((x,1.40 if x>0 else 1.22,z),(.46,.36,.43),1)
body.tint=(.06,.055,.05)
for x,z in((.22,2.23),(-2.80,2.29)): body.box('hevrod',(x,1.25,z),(.44,.5,.03))
# black stack behind on the deck and two pennants
speaker((-3.28,-.80,2.44),(.46,.50,.74),-1); body.box('hevrod',(-3.15,-.80,2.05),(.5,.5,.04)); 
body.tint=(.30,.24,.16); post(1.12,.76,2.9,5.05,.013); body.tint=(.022,.022,.024)
P=[[V((1.12-.72*u*(1-.30*(1-abs(2*v-1)))-.03*math.sin(u*7),.76+.06*math.sin(u*8+v),5.02-.46*v*(1-.25*u)-.10*u)) for v in np.linspace(0,1,7)] for u in np.linspace(0,1,10)]; body.sh('hevcloth',P,(1,5,4.8)); body.sh('hevcloth',[[p+V((0,.003,0)) for p in r] for r in P],(1,-5,4.8))
# ------------------------------------------------ wing masts and winches
PV={}
for s in(1,-1):
    y=1.60*s; PV[s]=V((-.86,y,3.70)); body.tint=(.55,.55,.54); body.rod([(-.86,y,3.80),(-.86,y,2.30),(-.20,y,2.04),(-.20,y,.62)],.032,n=4,m='hevplate'); body.tint=(.42,.41,.40)
    body.rod(cat([(-.86,y,3.0),(-.74,y,2.55),(-.45,y,2.28),(-.28,y,1.95),(-.20,y,1.5)],4),.013,n=5); body.rod(cat([(-.86,y,2.75),(-.62,y,2.45),(-.40,y,2.0),(-.24,y,1.65)],4),.011,n=5)
    for q in((-.86,3.05),(-.86,2.45),(-.20,1.3),(-.20,.75)): body.rod([(q[0],y,q[1]),(q[0],s*(Y(q[0],min(q[1],2.6))-.05 if q[1]<2.9 else 1.0),q[1] if q[1]<2.9 else 2.95)],.018,n=5)
    body.tint=(.75,.75,.73); body.lathe('hevrod',(-.05,y,1.10),(0,s,0),[(-.05,0),(-.05,.10),(-.035,.10),(-.03,.05),(.03,.05),(.035,.10),(.05,.10),(.05,0)],16); body.rod([(-.05,y+s*.05,1.10),(.05,y+s*.07,.92),(.05,y+s*.14,.92)],.009,n=5)
# ------------------------------------------------ neon-like light lines, and chains that hang from the jaw to the chest
for s in(1,-1):
    N_=[ring(i,1.05)[int(NV*.30)] if s>0 else mir(ring(i,1.05)[int(NV*.30)],-1) for i in range(0,len(nk)-6,2)]; body.tint=(.55,.35,1.); body.rod(N_,.0085,m='hevled',n=5)
    E=[COL[20+s*14][k]+V((.01,s*.012,.01)) for k in range(0,11)]; body.tint=(.55,.35,1.); body.rod(E,.0085,m='hevled',n=5)
    body.tint=(.10,.45,1.); body.rod([p+V((0,s*.02,.01)) for p in [tsec(i,s)[0] for i in range(1,28)]],.009,m='hevled',n=5); body.rod([(x,s*(Y(x,topz(x))+.02),topz(x)+.012) for x in np.linspace(-2.3,.8,20)],.009,m='hevled',n=5)
    body.rod([chest(1,z)+V((-.03,.02,0)) if s>0 else mir(chest(1,z)+V((-.03,.02,0)),-1) for z in ZS],.009,m='hevled',n=5)
# ------------------------------------------------ wings: three steel bones a side, each with a sail of perforated cloth, hung in chains
BL=[dict(bone=[(-3.18,5.49),(-1.01,4.27),(-1.07,3.97),(-.81,3.86),(-.37,3.53),(-.43,3.44),(-.84,3.67),(-1.28,3.96),(-3.15,5.41)],hole=(-1.16,4.17),sail=[(-3.16,5.41),(-3.05,5.18),(-3.06,4.90),(-3.15,4.60),(-2.79,4.45),(-2.14,4.23),(-1.46,4.01),(-1.27,3.96)],dy=.06),
 dict(bone=[(-3.23,3.41),(-2.78,3.53),(-1.14,3.86),(-1.08,3.72),(-.87,3.72),(-.87,3.60),(-1.98,3.50),(-3.18,3.36)],hole=(-1.28,3.75),sail=[(-3.12,3.37),(-2.80,3.16),(-2.72,2.94),(-2.68,2.70),(-1.98,2.95),(-.97,3.35),(-.92,3.60)],dy=.10),
 dict(bone=[(-2.14,1.73),(-1.42,3.12),(-1.28,3.11),(-.96,3.29),(-.92,3.19),(-1.20,2.88),(-1.57,2.37)],hole=(-1.38,3.0),sail=[(-2.14,1.73),(-1.92,1.77),(-1.70,1.87),(-1.48,1.82),(-1.22,1.66),(-1.05,2.39),(-.93,3.15)],dy=.14)]
from mathutils.geometry import tessellate_polygon as tess
WG={}
for s in(1,-1):
    w=H(); e=empty('wing_'+('L' if s>0 else 'R'),PV[s]); WG[s]=e; TP=[]
    for i,q in enumerate(BL):
        f=lambda p,o=0:V((p[0],s*(1.64+q['dy']+max(0,(-.9-p[0]))*(.02-.13)+o),p[1])); bn=q['bone']; hl=[(q['hole'][0]+.038*math.cos(t),q['hole'][1]+.038*math.sin(t)) for t in np.linspace(0,2*pi,12,endpoint=False)]
        tr=tess([[V((x,z,0)) for x,z in bn],[V((x,z,0)) for x,z in hl]]); pts=bn+hl
        for o in(.011,-.011): # both faces of the bone, with its round hole
            w.tint=(.97,.97,.96); vs=[f(p,o) for p in pts]; fs=[]
            for t in tr: n_=(vs[t[1]]-vs[t[0]]).cross(vs[t[2]]-vs[t[0]]); fs.append(t if n_.y*s*o>0 else t[::-1])
            w.add('hevwhite',vs,fs,[(p[0]*.9,p[1]*.9) for p in pts],smooth=False)
        w.tint=(.62,.60,.57)
        for ring_ in(bn,hl): m_=len(ring_); w.grid('hevplate',[[f(p,.011*s*1),f(p,-.011*s*1)] for p in ring_],[[(a*.1,0),(a*.1,.03)] for a in range(m_)],close_u=True,flip=(ring_ is bn)==(True),smooth=False); w.grid('hevplate',[[f(p,.011*s*1),f(p,-.011*s*1)] for p in ring_],[[(a*.1,0),(a*.1,.03)] for a in range(m_)],close_u=True,flip=(ring_ is bn)!=(True),smooth=False)
        sl=q['sail']; ln=[f(p) for p in cat(sl[:4] if i<2 else sl[:5],4)]; tip=f(bn[0]); c_=[(p[0],p[1]) for p in (cat(sl[:4] if i<2 else sl[:5],4))]+list(sl[4 if i<2 else 5:]); pl=c_
        bb=[p for p in bn]; # the cloth reaches in behind the bone
        ext={0:[(-1.10,4.16)],1:[(-1.2,3.66)],2:[(-1.02,3.2),(-1.45,2.75)]}[i]; pl=pl+ext; tr=tess([[V((x,z,0)) for x,z in pl]])
        vs=[f(p,-.016) for p in pl]; w.tint=(.90,.885,.85); fs=[]
        for t in tr: n_=(vs[t[1]]-vs[t[0]]).cross(vs[t[2]]-vs[t[0]]); fs.append(t if n_.y*s>0 else t[::-1])
        w.add('hevsail',vs,fs,[(p[0],p[1]) for p in pl],smooth=False)
        w.tint=(.80,.78,.73); w.rod([f(p,-.016) for p in c_],.008,n=4,m='hevcloth'); TP.append(tip)
        w.tint=(.3,.29,.28); w.rivet('hevrod',f((-.90,3.70) if i<2 else (-.96,3.24),.02),(0,s,0),.035)
    w.tint=(.36,.35,.33); w.rod([TP[0]+V((0,-s*.03,-.02)),TP[0]+V((-.02,s*.05,.03))],.016,n=5)
    chain(w,[TP[0],TP[1]]); chain(w,cat([TP[1],V((-3.08,TP[1].y,3.12)),V((-2.68,s*1.62,2.42)),V((-2.35,s*1.64,1.98)),TP[2]],5))
    w.make(e.name,parent=e,origin=PV[s])
# ------------------------------------------------ head: folded plates of burnt steel
hd=H(); HP=V((3.40,0,5.16)); DK=(0.295,0.282,0.272); RF=V((3.7,0,5.25)); FT=(.13,.115,.10)
def P3(pts,ref=None,edge=True,tint=DK,m='hevplate',k=1.1): # one plate a side (y>0 given), edges tacked
    for s in(1,-1):
        q=[mir(p,s) for p in pts]; hd.tint=tuple(x*rr(.86,1.14) for x in tint) if s>0 else hd.tint; hd.fan(m,q,mir(ref,s) if ref is not None else RF,k=k,o=(rr(0,1),rr(0,1)))
        if edge:
            t0=hd.tint; hd.tint=FT; hd.rod(q,.0052,n=4,closed=True); n=(q[1]-q[0]).cross(q[2]-q[0]).normalized()
            for a,b in zip(q,q[1:]+q[:1]): hd.beads(a,b,.0085,.052,n=n)
            hd.tint=t0
# beak: crest, cheeks, hook, tooth
b0=V((4.305,.030,5.475)); b1=V((4.445,.022,5.355)); b2=V((4.525,.016,5.225)); b3=V((4.605,.008,5.085)); b4=V((4.600,.006,4.925)); ck1=V((4.245,.112,5.265)); ck2=V((4.395,.076,5.190)); ck3=V((4.455,.052,5.075)); t1=V((4.375,.068,4.935)); t2=V((4.285,.092,4.985)); bk=V((4.215,.118,5.165)); br=V((4.255,.055,5.345))
c4=V((3.9,0,5.1))
for q in((b0,b1,ck2,ck1),(b0,ck1,br),(b1,b2,ck2),(b2,b3,ck3,ck2),(b3,b4,ck3),(ck2,ck3,t1,bk),(ck1,ck2,bk),(bk,t1,t2)): P3(q,c4)
hd.tint=DK
for a,b in((b0,b1),(b1,b2),(b2,b3),(b3,b4)): hd.fan('hevplate',[a,b,mir(b,-1),mir(a,-1)],c4)
for s in(1,-1): # the slit behind the beak's ridge
    q=[mir(p,s) for p in(b1.lerp(ck2,.32),b2.lerp(ck2,.50),b1.lerp(ck2,.62).lerp(b2,.12))]; n_=(q[1]-q[0]).cross(q[2]-q[0]).normalized()*(.006); n_=n_ if n_.y*s>0 else -n_; hd.tint=(.008,.007,.007); hd.fan('hevbus',[p+n_ for p in q],c4)
hd.tint=(.02,.018,.017); hd.fan('hevbus',[ck3,mir(ck3,-1),mir(t1,-1),t1],(4.3,0,6)); hd.fan('hevbus',[b4,mir(b4,-1),mir(ck3,-1),ck3],(4.3,0,6))
# muzzle: from the beak back between the brows
m0=V((4.24,.062,5.325)); m1=V((3.93,.115,5.49)); m2=V((3.62,.17,5.60)); m3=V((3.40,.15,5.60)); e0=V((4.10,.175,5.22)); 
P3([m0,m1,V((3.93,0,5.52)),V((4.25,0,5.345))]); P3([m1,m2,V((3.62,0,5.66)),V((3.93,0,5.52))]); P3([m2,m3,V((3.38,0,5.64)),V((3.62,0,5.66))])
# brow: a long folded strip that widens towards the horn, with a spike on it
r0=V((4.2,.11,5.33)); r1=V((3.97,.190,5.53)); r2=V((3.60,.33,5.83)); r3=V((3.66,.43,5.66)); r4=V((3.90,.285,5.455)); r5=V((4.20,.122,5.255))
P3([m0,r1,r5]); P3([r1,r2,r3,r4]); P3([r1,r4,r5]); P3([m1,r1,m0]); P3([m1,m2,r2,r1])
sp=V((3.72,.235,5.97)); P3([r1,sp,r2],V((3.8,.6,5.6)),tint=(.22,.20,.185)); P3([r1,sp,r2],V((3.8,-.6,5.6)),tint=(.22,.20,.185)) if 0 else None
hd.tint=(.20,.185,.17)
for s in(1,-1): a,b,c=[mir(p,s) for p in(r1,sp,r2)]; o=V((0,-s*.03,0)); hd.fan('hevplate',[a+o,b,c+o],mir(V((3.8,.6,5.6)),s) if 0 else a+V((0,s*9,0)),two=True)
# horns: hollow, three-sided, bent back and out
hu=cat([(3.60,.33,5.83),(3.42,.42,5.985),(3.20,.53,6.115),(2.97,.66,6.175),(2.78,.79,6.17),(2.58,.95,6.08)],5); hlw=cat([(3.50,.40,5.555),(3.38,.485,5.76),(3.21,.60,5.925),(3.00,.715,6.045),(2.79,.83,6.10),(2.58,.95,6.08)],5)
for s in(1,-1):
    Pa=[];Pb=[]
    for a,b in zip(hu,hlw):
        a,b=mir(a,s),mir(b,s); L_=(a-b).length; mid=a.lerp(b,.45)+V((.05,s*.55,.12)).normalized()*L_*.26; mi=a.lerp(b,.5)+V((0,-s*.6,-.1)).normalized()*L_*.12; Pa.append([a,mid,b]); Pb.append([a,mi,b])
    c=V((3.05,s*.62,5.98)); hd.tint=DK; hd.sh('hevplate',[[r[0],r[1]] for r in Pa],c+V((0,-s*.25,-.25)),uv=arc([[r[0],r[1]] for r in Pa],1.1)); hd.tint=tuple(x*.8 for x in DK); hd.sh('hevplate',[[r[1],r[2]] for r in Pa],c+V((0,-s*.12,.3)),uv=arc([[r[1],r[2]] for r in Pa],1.1)); hd.sh('hevplate',Pb,c+V((0,s*.5,.1)),uv=arc(Pb,1.1)); hd.tint=FT
    for k in(0,2): E=[r[k] for r in Pa]; hd.rod(E,.006,n=4); [hd.beads(a,b,.0085,.045,n=(0,s,.3)) for a,b in zip(E[::3],E[3::3])]
P3([r2,r3,V((3.50,.40,5.555))],V((3.4,.1,5.6))); P3([r3,V((3.50,.40,5.555)),V((3.74,.33,5.52))],tint=(.45,.41,.37)) 
# side fins: two folded blades that point back
fa=V((4.24,.120,5.215)); u1=V((3.52,.40,5.555)); u2=V((3.25,.60,5.585)); u3=V((3.43,.43,5.335)); um=V((3.60,.47,5.44))
P3([fa,u1,u2,um]); P3([fa,um,u2,u3]); P3([fa,u3,V((3.5,.30,5.40)),u1],V((3.6,.9,5.45)),False,(.12,.11,.10))
l0=V((4.225,.114,5.165)); l2=V((3.25,.56,5.235)); l3=V((3.54,.30,5.065)); lm=V((3.58,.435,5.235)); l1=V((3.45,.42,5.335))
P3([l0,l1,l2,lm]); P3([l0,lm,l2,l3]); P3([l0,l3,V((3.5,.25,5.2)),l1],V((3.6,.9,5.25)),False,(.12,.11,.10))
# inside: dark throat, burner, frame
hd.tint=(.035,.03,.028); hd.lathe('hevbus',(3.48,0,5.20),(1,0,.05),[(-.12,.27),(.0,.27),(.02,.22),(-.02,.10),(-.02,0)],18); 
for s in(1,-1): hd.rod([(3.45,s*.24,5.42),(3.85,s*.20,5.36),(4.14,s*.12,5.24)],.013,n=5); hd.rod([(3.45,s*.24,5.02),(3.8,s*.18,5.06),(4.16,s*.10,5.10)],.013,n=5); hd.rod([(3.85,s*.20,5.36),(3.8,s*.18,5.06)],.011,n=5); hd.fan('hevbus',[(3.44,s*.26,5.55),(3.44,s*.26,5.0),(3.70,s*.17,5.02),(3.80,s*.17,5.46)],None,two=True)
hd.tint=(.20,.12,.08); hd.rod([(3.42,.03,5.14),(3.98,.03,5.13)],.035,n=10); hd.rod([(3.42,-.05,5.06),(3.86,-.05,5.06)],.014,n=6); hd.tint=(.02,.02,.02); hd.lathe('hevbus',(3.985,.03,5.13),(1,0,0),[(-.02,.030),(-.02,0)],10)
hd.tint=(1,.36,.08)
for s in(1,-1): hd.fan('hevlamp',[(3.90,s*.186,5.36),(3.62,s*.27,5.44),(3.60,s*.27,5.52),(3.72,s*.26,5.52)],(3.7,0,5.4),two=True) if 0 else None
hd.tint=W1
# ruff of plate where the head meets the neck
hh=[(3.70,.30),(3.42,.335)]; P=[[V((x+.0*math.cos(t),w*math.sin(t),5.245+.335*math.cos(t)*(w/.33)+(3.70-x)*.05)) for t in np.linspace(0,2*pi,25)] for x,w in hh]; hd.tint=tuple(x*.7 for x in DK); hd.sh('hevplate',P,(3.48,0,5.25),uv=arc(P,1.1))
head=empty('head',HP); hd.make('head',parent=head,origin=HP)
JP=V((3.60,0,5.05)); jw=H(); jaw=empty('jaw',JP-HP,head); hd_=hd; hd=jw
j0,j1=V((3.60,.215,5.11)),V((3.90,.075,4.40)); d0,d1=V((3.75,.205,5.03)),V((4.02,.07,4.44)); 
P3([j0,d0,d1,j1],V((3.75,0,4.75))); P3([j0+V((0,-.012,0)),d0+V((0,-.012,0)),d1+V((0,-.012,0)),j1+V((0,-.012,0))],V((3.75,.5,4.75)),False,(.20,.17,.15)); P3([j0,j1,V((3.90,0,4.41)),V((3.60,0,5.10))],V((3.9,0,4.8)),tint=(.27,.245,.225)) if 0 else None
sp1,sp2=V((4.05,.115,4.47)),V((3.90,.05,4.285)); P3([d1,sp1,sp2,j1],V((3.9,0,4.4)),tint=(.42,.385,.35)); P3([sp1,V((4.02,0,4.36)),sp2],V((3.9,0,4.45)),tint=(.40,.365,.335)); P3([d1,V((3.98,0,4.42)),V((4.02,0,4.36)),sp1],V((3.95,0,4.2)),tint=(.36,.33,.30))
jw.tint=(.10,.08,.07); jw.rod([(3.64,.19,5.06),(3.93,.06,4.44),(3.93,-.06,4.44),(3.64,-.19,5.06)],.013,n=5); jw.rod([(3.74,.15,4.84),(3.74,-.15,4.84)],.012,n=5); jw.make('jaw',parent=jaw,origin=JP)
hd=hd_
body.tint=(.30,.28,.26)
for s in(1,-1): chain(body,cat([(3.58,s*.10,4.90),(3.34,s*.24,3.70),(3.20,s*.50,2.70),(3.06,s*.74,2.10),(2.72,s*1.02,1.95),(2.36,s*1.20,2.40)],8),.062,.0052)
# ------------------------------------------------ wheels, lamps, fires
def tyre(b,o,s,R=.372,W=.235,dual=False):
    a=(0,s,0); h=W/2; b.tint=(.052,.049,.045); q=V(o); b.lathe('hevbus',q,a,[(-h*.8,R*.60),(-h,R*.72),(-h,R*.88),(-h*.80,R*.975),(-h*.3,R),(h*.3,R),(h*.80,R*.975),(h,R*.88),(h,R*.72),(h*.8,R*.60)],36)
    for i in range(34):
        t=2*pi*i/34
        for k in(-1,1): b.box('hevbus',q+V((math.cos(t)*R*.996,k*W*.24,math.sin(t)*R*.996)),(.018,W*.40,.030),Matrix.Rotation(-t,3,'Y')@Matrix.Rotation(k*.3,3,'X'),.003)
    b.tint=(.10,.085,.07); b.lathe('hevrod',q,a,[(h*.78,R*.615),(h*.66,R*.59),(h*.2,R*.55),(h*.0,R*.47),(h*.05,R*.34),(h*.5,R*.27),(h*.55,R*.20),(h*.56,0)],30)
    for i in range(8): t=i*pi/4+.2; b.tint=(.02,.02,.02); b.lathe('hevbus',q+V((math.cos(t)*R*.41,s*h*.10,math.sin(t)*R*.41)),a,[(0,.026),(.004,.026),(.004,0)],8); b.tint=(.30,.27,.23); b.rivet('hevrod',q+V((math.cos(t+.39)*R*.235,s*h*.52,math.sin(t+.39)*R*.235)),a,.013)
    b.tint=(.34,.31,.27); b.lathe('hevrod',q,a,[(h*.5,.055),(h*.95,.052),(h*1.02,.040),(h*1.03,0)],16)
for n_,x,y in(('FL',1.765,.87),('FR',1.765,-.87),('RL',-1.765,.95),('RR',-1.765,-.95)):
    s=1 if y>0 else -1; e=empty('wheel_'+n_,(x,y,.372)); w=H(); tyre(w,(0,0,0),s)
    if n_[0]=='R': tyre(w,(0,-s*.27,0),s)
    w.make('wheel_'+n_,parent=e)
for s in(1,-1): empty('head_'+('L' if s>0 else 'R'),(2.76,s*.51,.97))
empty('steer',(1.02,.45,1.72)); st=H(); st.tint=(.03,.03,.03); ax=V((-.80,0,.55)).normalized(); st.torus('hevbus',(0,0,0),ax,.20,.016,24,6); [st.rod([ax*-.04,Matrix.Rotation(t,3,ax)@ax.orthogonal().normalized()*.195],.012,m='hevbus',n=5) for t in(0,2.1,4.2)]; st.make('steer_',parent=bpy.data.objects['steer'])
e=empty('fire_M',V((4.12,0,5.12))-HP,head); empty('fire_T',(-5.36,0,3.66))
if __name__=='__main__':
    body.make('body'); t={}
    for o in sc.objects:
        if o.type=='MESH': o.data.calc_loop_triangles(); k=o.name.split('_')[0]+':'+o.data.materials[0].name; t[k]=t.get(k,0)+len(o.data.loop_triangles)
    print('TRIS',sum(t.values()),sorted(t.items(),key=lambda a:-a[1])[:30]); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('out/heavy_raw.blend') if 0 else 'out/heavy_raw.blend')
