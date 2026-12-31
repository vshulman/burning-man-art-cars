# Airpusher (Airpusher Collective, Richmond, California): a wooden ship on an old Dodge road crew truck, held up by a 55 foot balloon. As it was from 2016 on. +x forward, +y left, +z up, metres, 0 = middle of the wheelbase on the ground.
# Sizes: cameras of seven photos solved together (afit.py), balloon outline fitted in the same photos (aball.py).
from lib2 import *
import pickle
from scipy.interpolate import PchipInterpolator
random.seed(9); it=np.interp; W1=(1,1,1)
for n_,kw in dict(airwood=dict(tex='airwood_c.jpg',nor='airwood_n.jpg',rough=.72),airrope=dict(tex='airrope_c.jpg',nor='airrope_n.jpg',rough=.95),airpnt=dict(tex='airpnt_c.jpg',rough=.55),airside=dict(tex='airside_c.jpg',rough=.55),airart=dict(tex='airart_c.jpg',rough=.6),airfab=dict(tex='airlogo_c.jpg',rough=.5),
  airumb=dict(rough=.6),airsteel=dict(rough=.62,metal=.35),airblk=dict(rough=.7),airbox=dict(rough=.6),airgril=dict(rough=.55,metal=.3),airtread=dict(rough=.6,metal=.5),airbrass=dict(rough=.42,metal=.85),airalu=dict(rough=.4,metal=.85),airglass=dict(rough=.08,metal=.1),airpane=dict(rough=.08,metal=.1),aircloth=dict(rough=.9),airlamp=dict(rough=.3),airled=dict(rough=.4),airbulb=dict(rough=.3)).items():
    M[n_]=mat(n_,(1,1,1),**kw)
def lerp(a,b,t): return a+(b-a)*t
def mir(p,s): return V((p[0],p[1]*s,p[2]))
class H(B2):
    def sh(s,m,P,ref,sides=(1,),uv=None,smooth=True,mask=None,close_v=False): # a sheet facing away from ref
        for sd in sides:
            Q=[[mir(p,sd) for p in r] for r in P]; t=0; R=mir(ref,sd)
            for i in range(0,len(Q)-1,max(1,len(Q)//9)):
                for j in range(0,len(Q[0])-1,max(1,len(Q[0])//9)):
                    a,b,d=Q[i][j],Q[i+1][j],Q[i][j+1]; t+=(b-a).cross(d-a).dot((a+b+d)/3-R)
            s.grid(m,Q,uv,flip=t<0,smooth=smooth,mask=mask,close_v=close_v)
    def rod(s,pts,r,sides=(1,),m='airsteel',n=6,closed=False,uvs=1):
        for sd in sides: s.tube(m,[mir(p,sd) for p in pts],r,n,closed=closed,uvs=uvs)
    def fan(s,m,pts,ref=None,uv=None,k=1.,two=False):
        p=[V(q) for q in pts]; c=sum(p,V())/len(p); n=V()
        for a,b in zip(p,p[1:]+p[:1]): n+=(a-c).cross(b-c)
        n.normalize(); f=tuple(range(len(p)))
        if ref is not None and n.dot(c-V(ref))<0: f=f[::-1]
        if uv is None: u=(p[1]-p[0]).normalized(); w=n.cross(u); uv=[((q-p[0]).dot(u)*k,(q-p[0]).dot(w)*k) for q in p]
        s.add(m,p,[f]+([f[::-1]] if two else []),uv,smooth=False)
    def bar(s,a,b,w,h=None,m='airsteel',up=(0,0,1),bev=.004): # square bar from a to b
        a,b=V(a),V(b); d=(b-a); L=d.length; d.normalize(); u=V(up); y=u.cross(d); y=(V((0,1,0)) if y.length<1e-3 else y).normalized(); z=d.cross(y); s.box(m,(a+b)/2,(L,w,h or w),Matrix((d,y,z)).transposed(),bev)
    def bars(s,a,b,w,h=None,m='airsteel',up=(0,0,1),bev=.004): [s.bar(mir(a,q),mir(b,q),w,h,m,up,bev) for q in(1,-1)]
    def plank(s,a,b,w,h,row=None,up=(0,0,1),t=None): # one board of wood, picture laid along it
        a,b=V(a),V(b); d=(b-a); L=d.length; d.normalize(); u=V(up); y=u.cross(d).normalized(); z=d.cross(y); r=random.randint(0,6) if row is None else row; o=rr(0,1); c=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]
        for i in range(4):
            p,q=c[i],c[(i+1)%4]; W_=math.dist(p,q)/.18; f0=.08 if W_>.6 else rr(.1,.6); f1=min(.92,f0+W_*.84); P=[[a+y*g[0]+z*g[1],b+y*g[0]+z*g[1]] for g in(p,q)]; s.sh('airwood',P,(a+b)/2,uv=[[(o,1-(r+f)/8),(o+L/4,1-(r+f)/8)] for f in(f0,f1)],smooth=False)
        for e in(a,b): s.fan('airwood',[e+y*g[0]+z*g[1] for g in c],(a+b)/2,uv=[(o+g[0]/4,1-(r+.5+g[1])/8) for g in c])
def chain(b,pts,link=.075,r=.0065,m='airsteel'):
    q=[V(p) for p in pts]; L=[0]
    for a,c in zip(q,q[1:]): L.append(L[-1]+(c-a).length)
    k=int(L[-1]/link); at=lambda s:V([float(it(s,L,[p[i] for p in q])) for i in range(3)])
    for i in range(k):
        a,c=at(i*link-link*.12),at((i+1)*link+link*.12); d=(c-a).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); w=u if i%2 else w; h=(c-a)/2; mid=(a+c)/2; b.tube(m,[mid+h*math.cos(t)+w*math.sin(t)*link*.32 for t in np.linspace(0,2*pi,6,endpoint=False)],r,4,closed=True)
BR=(.235,.125,.085); DK=(.11,.075,.06); BLK=(.035,.034,.033)  # brown painted steel, darker, black
body=H()
# ================================================================ the ship
RO=[(-3.55,0),(-3.55,.48),(-3.40,.93),(-2.95,1.27),(-2.2,1.42),(-.9,1.38),(.3,1.17),(1.4,1.00),(2.4,.86),(3.4,.69),(4.4,.44),(5.40,.15)]
BO=[(-3.50,0),(-3.50,.53),(-3.34,1.0),(-2.92,1.33),(-2.2,1.47),(-.9,1.45),(.3,1.33),(1.4,1.15),(2.4,.98),(3.3,.80),(4.35,.50),(5.40,.15)]
Rc,Bc=cat(RO,10),cat(BO,10); UU=np.linspace(0,11,len(Rc)); ZB,ZR=2.72,3.95; KX,KZ,TX,TZ=3.05,2.60,5.36,3.96
def hp(u,z,off=0): # point on the ship's side: u along the outline, z height
    t=(z-ZB)/(ZR-ZB); a=np.array([it(u,UU,Bc[:,k]) for k in(0,1)]); b=np.array([it(u,UU,Rc[:,k]) for k in(0,1)]); p=a+(b-a)*t
    if off:
        d=.05; A=hp(min(11,u+d),z); B_=hp(max(0,u-d),z); q=np.array([A.x-B_.x,A.y-B_.y]); q/=np.hypot(*q); p=p+np.array([-q[1],q[0]])*off
        if u<=0: p[1]=max(p[1],0)
    return V((p[0],p[1],z))
def ux(x,z): # u where the side reaches x
    u=np.linspace(3,11,200); return float(it(x,[hp(a,z).x for a in u],u))
rampz=lambda x:KZ+(TZ-KZ)*(x-KX)/(TX-KX); rampx=lambda z:KX+(TX-KX)*(z-KZ)/(TZ-KZ)
Zs=[2.72,2.885,3.06,3.24,3.42,3.60,3.785,3.95]
def strake(z0,z1,r,s,tint):
    n=46; e0,e1=ux(rampx(z0),z0),ux(rampx(z1),z1); lo=[];up=[];lip=[];U=[]; L=0; last=None
    for i in range(n+1):
        k=(i/n)**.92; a,b=hp(e0*k,z0-.012,.018),hp(e1*k,z1,.003); L+=0 if last is None else (a-last).length; last=a; lo.append(a); up.append(b); lip.append(hp(e0*k,z0-.012,.001)); U.append(L)
    o=rr(0,1); f=lambda q:[(o+(x*s if 0 else x)/4,1-(r+q)/8) for x in U]; body.tint=tint; body.sh('airwood',[lo,up],(-1,0,3.3),(s,),uv=[f(.985),f(.03)]); body.sh('airwood',[lip,lo],(-1,0,5.5),(s,),uv=[f(.99),f(.96)],smooth=False)
for s in(1,-1):
    for k in range(7): g=rr(.86,1.04); strake(Zs[k],Zs[k+1],(k*3+(2 if s>0 else 0))%7,s,(g*rr(.97,1.03),g,g*rr(.97,1.06)))
# inside of the bulwark, cap rail, deck, benches
u_=[i/40*11 for i in range(41)]
for s in(1,-1):
    P=[[(lambda x0:hp(u,max(z,min(3.93,rampz(x0)+.05)),-.045))(hp(u,3.4).x) for z in(2.86,3.4,3.94)] for u in u_ if u<10.6]; body.tint=(.62,.58,.56); body.sh('airwood',P,(-1,3.2,3.4),(s,),uv=[[(i*.075,1-v) for v in(.86,.45,.02)] for i in range(len(P))])
    body.tint=(.80,.74,.70); C=[[hp(u,3.945,.026),hp(u,3.972,.026),hp(u,3.972,-.055),hp(u,3.93,-.055)] for u in u_]; body.sh('airwood',C,(-1,1.2,3.9) if 0 else (0,0,3.0),(s,),uv=[[(i*.075,1-(2+f)/8) for f in(.1,.3,.7,.9)] for i in range(41)],smooth=False)
    body.tint=(.50,.38,.31); C=[[hp(u,2.725,.045),hp(u,2.70,.045),hp(u,2.70,-.02)] for u in u_ if hp(u,2.72).x<3.0]; body.sh('airsteel',C,(-1,0,3.2),(s,),smooth=False); C=[[hp(u,2.725,-.0),hp(u,2.725,.045)] for u in u_ if hp(u,2.72).x<3.0]; body.sh('airsteel',C,(-1,0,1.),(s,),smooth=False)
DX=np.linspace(-3.5,3.42,26); wy=lambda x,z:0 if x<-3.52 else float(it(x,[hp(u,z).x for u in np.linspace(0,11,120)],[hp(u,z).y for u in np.linspace(0,11,120)]))
body.tint=(.55,.50,.46); wd={x:max(.02,wy(x,2.86)) for x in DX}; body.sh('airwood',[[V((x,wd[x]*j/6,2.86)) for j in range(-6,7)] for x in DX],(0,0,0),uv=[[(x/4,j*.12) for j in range(-6,7)] for x in DX])
for s in(1,-1): # benches with faded pads
    X_=[x for x in np.linspace(-2.8,3.1,14)]; o=lambda x:wy(x,3.2)-.06; body.tint=(.55,.48,.44); body.sh('airwood',[[V((x,max(.05,o(x)-.40),2.86)),V((x,max(.05,o(x)-.40),3.24)),V((x,o(x),3.24))] for x in X_],(0,1.3,2.8),(s,),uv=[[(x/4,1-.76),(x/4,1-.86),(x/4,1-.98)] for x in X_],smooth=False)
    for i in range(6): a,b=-2.7+i*.93,-2.7+i*.93+.90; body.tint=random.choice([(.30,.12,.10),(.20,.17,.24),(.36,.27,.17),(.16,.21,.20)]); body.sh('aircloth',[[V((x,max(.06,o(x)-q),z)) for q,z in((.41,3.245),(.41,3.29),(.37,3.31),(.05,3.31),(.02,3.25))] for x in(a,(a+b)/2,b)],(0,.6*0+.9,3.2),(s,))
# the hatch the ladder comes up through
body.tint=BLK; body.fan('airblk',[(-2.95,-.70,2.866),(-1.75,-.70,2.866),(-1.75,-1.22,2.866),(-2.95,-1.22,2.866)],(0,0,0)); body.tint=BR; [body.bar(a,b,.05) for a,b in(((-2.95,-.70,2.88),(-1.75,-.70,2.88)),((-1.75,-.70,2.88),(-1.75,-1.22,2.88)))]
# ---- the flat bow ramp: long boards under the ship's nose
q0,q1,q2=V((.90,.83,1.79)),V((KX,.875,KZ)),V((TX,.135,TZ)); ST=[(0,0),(.25,0),(.5,0),(.75,0),(1,0),(1,.25),(1,.5),(1,.75),(1,1)]
def edge(k): return q0.lerp(q1,min(1,k)) if k<=1 else q1.lerp(q2,k-1)
KS=[0,.25,.5,.75,1,1.2,1.4,1.6,1.8,2]; NB=9; nr=V((1.36,0,-2.31)).normalized()
for j in range(NB):
    a,b=-1+2*j/NB,-1+2*(j+1)/NB; o=rr(0,1); r=j*3%7; off=.010*(j%2); g=rr(.82,1.05); body.tint=(g,g*.99,g*.98); P=[[V((edge(k).x,edge(k).y*lerp(a,b,t),edge(k).z))+nr*off for t in(.015,.985)] for k in KS]
    body.sh('airwood',P,(2.,0,4.),uv=[[(o+k*.68,1-(r+f)/8) for f in(.06,.96)] for k in KS],smooth=False)
body.tint=(.25,.2,.18); body.sh('airwood',[[V((edge(k).x,edge(k).y*t,edge(k).z))-nr*.012 for t in(-1,0,1)] for k in KS],(2.,0,4.),uv=[[(k,.05),(k,.07),(k,.09)] for k in KS])
for s in(1,-1): # trim along its edges
    for a,b in((0,1),(1,2)):
        A,B_=mir(edge(a),s)+V((0,s*.012,0)),mir(edge(b),s)+V((0,s*.012,0)); body.tint=(.98,.90,.84); body.plank(A+nr*.02,B_+nr*.02,.055,.085,up=nr)
body.tint=(.95,.88,.80); body.box('airwood',(5.41,0,3.955),(.10,.40,.13),bev=.01); body.tint=(.5,.45,.4); body.fan('airwood',[(5.36,.15,3.93),(5.36,-.15,3.93),(4.5,-.42,3.93),(4.5,.42,3.93)],(5,0,0),k=.2)
# ---- lower hull, from the ledge down to the cab roof
LT,LB=V((-.17,1.43,2.71)),V((-.20,.80,1.84)); LF=V((.90,.83,1.79)); LK=V((3.21,.828,2.705))
for s in(1,-1):
    for k in range(5):
        t0,t1=k/5,(k+1)/5; L=[];U=[];Lp=[]; n=14
        top=lambda x:float(it(x,[-.17,.3,1.4,2.4,3.21],[1.43,1.335,1.155,.985,.828]))
        def P_(t,q):
            a=LB.lerp(LT,t); b=LF.lerp(LK,t); p=a.lerp(b,q); y0=lerp(.80,.83,q); g=t**.82; return V((p.x,lerp(y0,top(p.x) if p.x>-.17 else 1.43,g if q<.999 else 1 if t>=1 else g),p.z))
        for i in range(n+1):
            q=i/n; a,b=P_(t0,q),P_(t1,q); 
            if i==n: a,b=LF.lerp(LK,t0),LF.lerp(LK,t1)
            Lp.append(V(a)); L.append(a+V((0,.014,-.006))); U.append(b+V((0,.002,0)))
        r=(k*2+3+(s>0))%7; o=rr(0,1); g=rr(.88,1.06); body.tint=(g*1.03,g,g*.96); uv=lambda f:[(o+p.x/4,1-(r+f)/8) for p in L]; body.sh('airwood',[L,U],(1,0,2.2),(s,),uv=[uv(.985),uv(.03)]); body.sh('airwood',[Lp,L],(1,0,3.5),(s,),uv=[uv(.99),uv(.96)],smooth=False)
body.tint=(.52,.46,.42); body.sh('airwood',[[V((lerp(LB.x,LT.x,t),lerp(.80,1.43,t**.82)*k,lerp(LB.z,LT.z,t))) for k in(-1,-.5,0,.5,1)] for t in(0,.25,.5,.75,1)],(1,0,2.2),uv=[[(k*.25,1-t*.84) for k in(-1,-.5,0,.5,1)] for t in(0,.25,.5,.75,1)])
body.tint=BR; body.bars((-.19,.82,1.84),(-.16,1.44,2.70),.05,.07)
# plywood collar on the cab roof
body.tint=(.80,.66,.56)
for a,b in((( -.22,.80,1.735),(.93,.80,1.71)),): body.plank(a,b,.025,.20,row=2); body.plank(mir(a,-1),mir(b,-1),.025,.20,row=5)
body.plank((.955,-.80,1.70),(.955,.80,1.70),.03,.19,row=4)
# underside: boards on a steel frame, pressed tin over the lounge
body.tint=(.30,.24,.20); xs=np.linspace(-3.46,-.17,16); body.sh('airwood',[[V((x,max(.02,wy(x,2.73))*k,2.69)) for k in(-1,-.5,0,.5,1)] for x in xs],(-1,0,4),uv=[[(x/4,.5+k*.4) for k in(-1,-.5,0,.5,1)] for x in xs])
body.tint=(.85,.80,.68); body.fan('airart',[(-3.05,-.66,2.655),(-.22,-.66,2.655),(-.22,1.18,2.655),(-3.05,1.18,2.655)],(-1,0,4),uv=[(.5,1),(.5,1),(.5,1),(.5,1)]) if 0 else None
nx,ny=5,3
for i in range(nx):
    for j in range(ny): x0,x1=-3.0+i*.55,-3.0+i*.55+.55; y0,y1=-.64+j*.6,-.64+j*.6+.6; body.tint=(.80,.76,.66); body.fan('airart',[(x0,y0,2.655),(x1,y0,2.655),(x1,y1,2.655),(x0,y1,2.655)],(-1,0,4),uv=[(.505,.505),(.995,.505),(.995,.995),(.505,.995)])
body.tint=DK
for x in(-3.05,-2.35,-1.65,-.95,-.24): h_=wy(max(x,-3.3),2.72)-.03; body.bar((x,-h_,2.635),(x,h_,2.635),.05)
for y in(-.66,.0,.62,1.2): body.bar((-3.2 if y<1.2 else -2.8,y,2.60),(-.2,y,2.60),.05)
body.tint=BR; body.bars((-3.42,.95,2.66),(-3.42,-.0,2.66),.06,.08)
# ================================================================ house on the bed, ladder, lounge
WY=-.68
def wall(x0,x1,z0,z1,y,ref,row0=0,tint=W1,h=.18,sl=0):
    n=max(1,round((z1-z0)/h)); 
    for k in range(n): a,b=z0+(z1-z0)*k/n,z0+(z1-z0)*(k+1)/n; r=(k*3+row0)%7; o=rr(0,1); g=rr(.88,1.05); body.tint=tuple(t*g for t in tint); d=.010*(1 if ref[1]<y else -1); body.sh('airwood',[[V((x0,y+d,a)),V((x1,y+d,a))],[V((x0,y,b)),V((x1,y,b))]],ref,uv=[[(o,1-(r+.97)/8),(o+(x1-x0)/4,1-(r+.97)/8)],[(o,1-(r+.03)/8),(o+(x1-x0)/4,1-(r+.03)/8)]],smooth=False)
wall(-2.56,-.77,1.03,2.63,WY,(-1.6,0,1.8),1,(1.0,.93,.88))
body.tint=(.95,.9,.85)
for i in range(3): # wallpaper inside
    for j in range(3): x0,z0=-2.56+i*.6,1.05+j*.53; body.fan('airart',[(x0,WY+.03,z0),(x0+.6,WY+.03,z0),(x0+.6,WY+.03,z0+.53),(x0,WY+.03,z0+.53)],(-1.6,-1.5,1.8),uv=[(.003,.503),(.497,.503),(.497,.997),(.003,.997)])
body.tint=BR; body.bar((-2.58,WY,1.0),(-2.58,WY,2.64),.07); body.bar((-.76,WY,.62),(-.76,WY,2.64),.06); body.bar((-.25,WY-.05,.62),(-.25,WY-.05,2.0),.05); body.tint=(.8,.7,.62); body.plank((-.78,WY-.02,2.58),(-.2,WY-.02,2.58),.03,.12,row=3)
wall(-2.60,-2.58+.62,1.03,2.63,-1.17,(-2,0,1.8),4,(1.02,.95,.88)) if 0 else None
# framed things on the wall
def frame(x,z,w,h,uv,y=WY-.014): a,b,c,d=uv; body.tint=(1.1,1.05,1.); body.fan('airart',[(x-w/2,y-.02,z-h/2),(x+w/2,y-.02,z-h/2),(x+w/2,y-.02,z+h/2),(x-w/2,y-.02,z+h/2)],(x,0,z),uv=[(a,b),(c,b),(c,d),(a,d)]); body.tint=(.35,.24,.10); body.box('airbrass',(x,y-.004,z),(w,.024,h),bev=.004)
frame(-1.01,2.33,.36,.34,(.002,.002,.498,.498)); frame(-1.45,2.36,.27,.12,(.51,.26,.99,.49)); frame(-1.38,2.10,.27,.12,(.51,.01,.99,.24)); frame(-1.06,2.00,.24,.11,(.51,.26,.99,.49)); frame(-.98,1.84,.20,.08,(.51,.01,.85,.24))
# small barred window low at the back
body.tint=(.95,.80,.55); body.fan('airlamp',[(-2.34,WY-.018,1.18),(-2.10,WY-.018,1.18),(-2.10,WY-.018,1.44),(-2.34,WY-.018,1.44)],(-2.2,0,1.3)); body.tint=(.6,.5,.42); [body.bar((-2.36,WY-.02,z),(-2.08,WY-.02,z),.04) for z in(1.16,1.46)]; [body.bar((x,WY-.02,1.16),(x,WY-.02,1.46),w) for x,w in((-2.36,.04),(-2.08,.04),(-2.29,.012),(-2.22,.012),(-2.15,.012))]
# ladder: two steel strings, drilled treads, bent handrail
a0,a1=V((-1.10,0,.62)),V((-2.36,0,2.72)); y0,y1=-.76,-1.27; ld=(a1-a0).normalized()
body.tint=BR
for y in(y0,y1): body.bar(a0+V((0,y,0)),a1+V((0,y,0)),.022,.14,up=(0,1,0) if 0 else (0,0,1))
for i in range(8):
    p=a0.lerp(a1,(i+.7)/8.4); body.tint=(.42,.38,.35); body.sh('airtread',[[V((p.x-.11,y,p.z)),V((p.x+.12,y,p.z))] for y in(y1+.015,y0-.015)],(p.x,-1,p.z-1),uv=[[(y,0),(y,.23)] for y in(0,.5)],smooth=False); body.sh('airtread',[[V((p.x+.12,y,p.z)),V((p.x+.12,y,p.z-.045))] for y in(y1+.015,y0-.015)],(p.x,-1,p.z),uv=[[(y,.24),(y,.30)] for y in(0,.5)],smooth=False)
    body.tint=BR; body.bar((p.x-.11,y1+.01,p.z-.012),(p.x-.11,y0-.01,p.z-.012),.02)
body.tint=(.27,.14,.09)
for y in(y1,): body.rod([(-1.13,y,.92),(-1.02,y,1.20),(-.94,y,1.32),(-.95,y,1.48),(-1.10,y,1.75),(-1.72,y,2.80)],.017,n=7); body.rod([(-1.55,y,1.37),(-1.02,y,1.20)],.013,n=6); body.rod([(-1.95,y,2.02),(-1.38,y,2.22)],.013,n=6)
body.tint=(1.,.42,.06)
for y in(y0-.013,y1-.013):
    for i in range(34): p=a0.lerp(a1,(i+.5)/34)+V((.075,y,0)); body.box('airled',p,(.030,.012,.030),Matrix.Rotation(math.atan2(-ld.z,ld.x),3,'Y'),.003)
# doorway floor and fold-out step
body.tint=(.75,.62,.54); body.plank((-.76,-.86,.60),(-.24,-.86,.60),.34,.04,row=1); body.plank((-1.22,-.92,.80),(-.74,-.92,.80) if 0 else (-.76,-.92,.56),.02,.26,row=6) if 0 else None; body.tint=(.50,.32,.24); body.box('airwood',(-.50,-.72,.80),(.52,.03,.40)); body.tint=(.24,.20,.18); body.box('airtread',(-.72,-1.17,.40),(.78,.26,.035)); body.tint=DK; body.bar((-1.05,-1.17,.38),(-1.05,-.7,.45),.03); body.bar((-.4,-1.17,.38),(-.4,-.7,.45),.03)
# left side: open lounge with posts, a sofa, a fringed lamp, bulbs
body.tint=BR
for x,y in((-2.98,1.16),(-1.62,1.20),(-.24,.98),(-2.98,-.74)): body.bar((x,y,1.0),(x,y,2.62),.07); body.bar((x,y,2.30),(x+(.30 if x<-2 else -.30),y,2.60),.035)
body.tint=(.62,.5,.42); body.sh('airwood',[[V((x,y,1.03)) for y in(-.68,.2,1.0)] for x in(-3.0,-1.6,-.22)],(0,0,0),uv=[[(x/4,.3),(x/4,.52),(x/4,.74)] for x in(-3,-1.6,-.22)])
body.tint=(.30,.055,.05); body.box('aircloth',(-1.35,-.30,1.24),(1.5,.60,.34),bev=.07); body.box('aircloth',(-1.35,-.57,1.55),(1.5,.17,.55),bev=.07); [body.box('aircloth',(x,-.30,1.42),(.16,.60,.30),bev=.06) for x in(-2.14,-.56)]
body.tint=(.9,.8,.6); body.lathe('airbrass',(-2.55,-.42,1.45),(0,0,1),[(0,.0),(0,.11),(.03,.10),(.06,.04),(.18,.05),(.26,.025),(.40,.03),(.45,.02)],14); body.tint=(1.,.62,.28); body.lathe('airlamp',(-2.55,-.42,1.86),(0,0,1),[(.0,.26),(.10,.19),(.24,.10),(.25,.0)],16); body.tint=(.85,.74,.55); body.lathe('aircloth',(-2.55,-.42,1.86),(0,0,1),[(-.10,.262),(.0,.262)],20)
body.tint=(1.,.50,.16); [body.lathe('airbulb',(x,y,2.50),(0,0,1),[(-.045,0),(-.03,.026),(0,.032),(.03,.018),(.05,.012)],8) for x,y in((-.5,.8),(-1.1,.95),(-1.7,.75),(-2.3,.95),(-2.8,.7),(-1.2,.1),(-2.2,.1))]
body.tint=(.95,.88,.80); [body.fan('airart',[(-.23,.98-.05*0,1.05),(-.23,.98,2.58),(-.23,.98+(1.32-.98)*1,2.58)],(0,0,2),uv=[(.01,.51),(.01,.99),(.2,.99)],two=True)]
P=[(-.22,.86),(-.22,-.62)]; body.tint=(.9,.85,.78)
for j in range(2):
    for i in range(2): y_,z_=.86-j*.74,1.05+i*.78; body.fan('airart',[(-.235,y_,z_),(-.235,y_-.74,z_),(-.235,y_-.74,z_+.78),(-.235,y_,z_+.78)],(1,0,2),uv=[(.003,.503),(.497,.503),(.497,.997),(.003,.997)])
# DJ desk at the open back: bench, three flight cases, laptop, a monitor hanging from the roof
body.tint=(.7,.55,.46); body.plank((-2.98,-.72,1.42),(-2.98,1.14,1.42),.10,.10,row=2); body.plank((-2.72,-.66,1.42),(-2.72,1.1,1.42),.50,.03,row=5)
for y in(-.36,.22,.80): body.tint=(.10,.10,.105); body.box('airbox',(-2.74,y,1.535),(.44,.52,.20),bev=.008); body.tint=(.62,.62,.62); [body.box('airalu',(-2.74+a*.215,y+b*.255,z),(.022,.022,.02) if 0 else (.03,.03,.03),bev=.006) for a in(-1,1) for b in(-1,1) for z in(1.44,1.63)]; [body.bar((-2.74+a*.22,y-.25,z),(-2.74+a*.22,y+.25,z),.012,m='airalu') for a in(-1,1) for z in(1.44,1.63)]
body.tint=(.10,.10,.11); body.box('airbox',(-2.66,.22,1.66),(.24,.34,.012)); body.tint=(.05,.10,1.); body.fan('airled',[(-2.80,.05,1.67),(-2.80,.39,1.67),(-2.86,.39,1.89),(-2.86,.05,1.89)],(-2.0,.2,1.7)) if 0 else None; body.tint=(.10,.10,.11); body.box('airbox',(-2.55,.22,1.77),(.012,.34,.22)); 
def cab(b,c,sz,rz=0,face=(-1,0),cone=0,tilt=0): # speaker: black box, dusty grille on the face
    R_=Matrix.Rotation(rz,3,'Z')@Matrix.Rotation(tilt,3,'Y'); b.tint=(.050,.048,.045); b.box('airbox',c,sz,R_,.012); x=-sz[0]/2-.006; y,z=sz[1]/2-.025,sz[2]/2-.025; q=[V(c)+R_@V((x,a*y,d*z)) for a,d in((-1,-1),(1,-1),(1,1),(-1,1))]; b.tint=(.24,.20,.13) if not cone else (.10,.095,.085); b.fan('airgril',q,V(c),uv=[(-y,-z),(y,-z),(y,z),(-y,z)])
    b.tint=(.30,.29,.27); [b.box('airalu',V(c)+R_@V((sx*sz[0]/2,sy*sz[1]/2,sz_*sz[2]/2)),(.035,.035,.035),R_,.008) for sx in(-1,1) for sy in(-1,1) for sz_ in(-1,1)]
cab(body,(-2.98,-.42,2.28),(.30,.30,.52),tilt=.12); 
# ================================================================ the back: spar, four hanging speakers, four sub boxes, light truss
body.tint=(.30,.17,.11); body.rod([(-3.92,-2.05,2.72),(-3.92,2.0,2.72)],.030,n=8); [body.bar((-3.30,y,2.66),(-3.95,y,2.68),.05) for y in(-.62,.62)]
for y in(.70,1.13,-.70,-1.13):
    cab(body,(-3.92,y,1.95),(.44,.40,1.14),rz=(.10 if y>0 else -.10)*(1 if abs(y)>1 else .3)); body.tint=(.36,.24,.17); [chain(body,[(-3.92+a,y+b,2.53),(-3.92+a*.2,y+b,2.71)],.05,.005) for a in(-.12,.12) for b in(-.12,.12)]
for z,x in((.885,-3.42),(.40,-3.48)):
    for y in(.59,-.59): cab(body,(x,y,z),(.62,1.14,.44),cone=0)
body.tint=(.50,.40,.33); body.box('airsteel',(-3.45,0,.642),(.74,2.42,.05)); body.tint=(.75,.10,.04); [body.box('airlamp',(-3.825,y,.642),(.01,.16,.035)) for y in(-.85,.85)]; body.tint=(1.,.22,.04); [body.box('aircloth',(-3.80,y,.55),(.02,.04,.20)) for y in(-.95,-.30,.38)]
body.tint=(.36,.24,.17); [chain(body,[(-3.60,s*.36,2.66),(-3.80,s*.36,1.6),(-3.80,s*.72,.68)],.085,.008) for s in(1,-1)]; [chain(body,[(-3.80,s*.36,1.35),(-3.80,s*.12,.68)],.085,.008) for s in(1,-1)]
body.tint=(.60,.61,.62); tr=[(-4.02,3.02),(-3.80,3.02),(-3.91,3.20)]
for x,z in tr: body.rod([(x,-.15,z),(x,1.62,z)],.018,n=6,m='airalu')
for i in range(9):
    y=-.12+i*.215
    for (a,b),(c,d) in zip(tr,tr[1:]+tr[:1]): body.rod([(a,y,b),(c,y+.107,d)],.008,n=4,m='airalu'); body.rod([(c,y+.107,d),(a,y+.215 if i<8 else 1.61,b)],.008,n=4,m='airalu')
body.tint=DK; body.bar((-3.45,.1,3.02),(-4.0,.1,3.02),.04); body.bar((-3.45,1.0*.6,3.02),(-4.0,.6,3.02),.04)
for y in(.25,.75,1.25): body.tint=(.04,.04,.04); body.lathe('airbox',(-3.93,y,2.94),V((-.8,0,-.6)),[(-.10,0),(-.10,.05),(.05,.075),(.05,.065),(.0,.06)],12); body.tint=(1.,.45,.12); body.lathe('airlamp',(-3.93,y,2.94),V((-.8,0,-.6)),[(.02,.062),(.022,0)],12)
body.tint=(1.,.30,.06); body.lathe('airlamp',(-3.92,2.04,2.75),(0,0,1),[(-.06,0),(-.05,.04),(0,.055),(.05,.035),(.07,0)],12); body.lathe('airlamp',(-3.92,-2.09,2.75),(0,0,1),[(-.06,0),(-.05,.04),(0,.055),(.05,.035),(.07,0)],12)
cab(body,(-3.30,.60,4.28),(.30,.34,.56),rz=0); body.tint=DK; body.bar((-3.22,.6,3.5),(-3.22,.6,4.1),.05)
# ================================================================ the truck: Dodge one-ton, once the road crew's, white over rust with rows of welds
SU=lambda x,z:((x+3.1)/5.8,(z-.30)/1.45)
def arch(x,cx,r,z0): d=abs(x-cx); return max(z0,.40+math.sqrt(max(0,r*r-d*d))) if d<r else z0
def side(x0,x1,ztop,zbot,yt,cx=None,r=.47,n=26): # flank with a wheel arch
    X=sorted(set(np.linspace(x0,x1,n))|({cx-r*math.cos(a) for a in np.linspace(0,pi,17)} if cx else set())); X=[x for x in X if x0-1e-6<=x<=x1+1e-6]; P=[]
    for x in X: b=arch(x,cx,r,zbot(x)) if cx else zbot(x); t=ztop(x); P.append([V((x,yt(x,lerp(b,t,k)),lerp(b,t,k))) for k in(0,.33,.66,1)])
    body.tint=W1; body.sh('airside',P,(x0,0,.8),(1,-1),uv=[[SU(p.x,p.z) for p in r_] for r_ in P])
    if cx: # lip and dark inner arch
        A=[(cx-r*math.cos(a),.40+r*math.sin(a)) for a in np.linspace(.0,pi,19)]; A=[a for a in A if a[1]>=zbot(cx)-.0]
        body.tint=(.55,.42,.34); body.sh('airpnt',[[V((x,yt(x,z)+.012,z)),V((x,yt(x,z)-.05,z+.0))] for x,z in A],(cx,.9,.9 if 0 else 2.5),(1,-1)); body.tint=BLK; body.sh('airblk',[[V((x,yt(x,z)-.04,z)),V((x,.45,z))] for x,z in A],(cx,.7,2.0),(1,-1)) 
side(-3.05,-1.20,lambda x:1.02,lambda x:.44,lambda x,z:1.0,-1.715,.475)
side(-1.20,-.24,lambda x:.50,lambda x:.31,lambda x,z:.985)
cy=lambda x,z:.93+.022*math.sin(max(0,min(1,(z-.35)/.95))*pi)
side(0,1.03,lambda x:1.27,lambda x:.43,cy)
zt=lambda x:float(it(x,[1.03,1.6,2.2,2.42,2.50],[1.255,1.20,1.115,1.07,1.02])); fy_=lambda x,z:cy(x,z)-.10*max(0,(x-2.25)/.27)**2
side(1.03,2.52,lambda x:zt(x)-.035,lambda x:float(it(x,[1.03,1.3,2.2,2.52],[.43,.43,.46,.54])),fy_,1.715,.475)
body.tint=W1; HX=np.linspace(1.03,2.52,12); HYs=[-1,-.985,-.95,-.88,-.80,-.4,0,.4,.80,.88,.95,.985,1]; hz=lambda x,k:zt(x)-.035*max(0,(abs(k)-.80)/.2)**2.2+(.018 if abs(k)<.8 else 0)*math.cos(k*1.4)
body.sh('airpnt',[[V((x,fy_(x,1.0)*k,hz(x,k))) for k in HYs] for x in HX],(1.7,0,.5),uv=[[(x*.9,k*.9) for k in HYs] for x in HX]); body.tint=(.12,.09,.08); [body.bar((1.05,s*.735,1.268 if 0 else hz(1.05,.79)+.004),(2.48,s*.735,hz(2.48,.79)+.004),.008,.004) for s in(1,-1)]
# brown strip behind the doors, bed floor, step sides
body.tint=(.62,.42,.33); body.sh('airpnt',[[V((x,cy(x,z)+.002,z)) for z in(.36,.8,1.27)] for x in(-.24,0)],(0,0,.8),(1,-1)); body.tint=(.55,.36,.28); body.fan('airpnt',[(-.24,.93,.36),(-.24,-.93,.36),(-.24,-.93,1.27),(-.24,.93,1.27)],(1,0,.8))
body.tint=(.8,.78,.74); body.sh('airpnt',[[V((x,y,1.022)) for y in(-1,0,1)] for x in(-3.05,-1.20)],(0,0,0)); body.tint=(.52,.34,.26); body.fan('airpnt',[(-1.20,-1,.44),(-1.20,1,.44),(-1.20,1,1.02),(-1.20,-1,1.02)],(-2,0,.7)); body.tint=(.5,.46,.42); body.fan('airpnt',[(-3.05,-1,.44),(-3.05,1,.44),(-3.05,1,1.02),(-3.05,-1,1.02)],(-2,0,.7)); body.sh('airpnt',[[V((x,y,.502)) for y in(-.98,0,.98)] for x in(-1.2,-.24)],(0,0,0))
for x in(-2.93,-2.76,-2.58): body.tint=(.45,.33,.26); [body.box('airsteel',(x,s*1.004,.99),(.07,.012,.03)) for s in(1,-1)]
# cab: pillars, roof, glass, inside
c0,c1=(1.05,.86,1.265),(.72,.70,1.63); rb0,rb1=(-.10,.90,1.27),(-.12,.72,1.63); body.tint=(.90,.88,.84)
body.bars(c0,c1,.055,.05,'airpnt'); body.bars((.03,.90,1.27),(-.02,.72,1.62),.10,.05,'airpnt'); body.bars((-.02,.715,1.635),(.72,.695,1.635),.05,.05,'airpnt'); body.tint=(.62,.42,.33); body.bars((-.20,.89,1.25),(-.20,.73,1.64),.05,.10,'airpnt')
body.tint=(.86,.84,.80); body.sh('airpnt',[[V((x,.74*k,1.665+.02*(1-k*k)-.03*(abs(k)>.95))) for k in(-1,-.9,-.5,0,.5,.9,1)] for x in(-.22,.2,.5,.73)],(0,0,1)); body.tint=(1.,.65,.015); body.sh('airpnt',[[V((x,.72*k,1.645)) for k in(-1,0,1)] for x in(-.22,.73)],(0,0,2.5)); body.tint=(.62,.42,.33); body.sh('airpnt',[[V((-.225,y*lerp(.90,.73,t),lerp(1.27,1.64,t))) for y in(-1,-.62,.62,1)] for t in(0,.25,.8,1)],(1,0,1.4),mask=lambda i,j:not(i==1 and j==1))
body.bar(V(c1)*1,mir(c1,-1),.05,.05,'airpnt'); body.tint=(.86,.84,.80); body.bar(V(c0)+V((-.0,0,-.01)),mir(c0,-1)+V((0,0,-.01)),.06,.05,'airpnt')
body.tint=(.022,.026,.028); body.sh('airpane',[[V((lerp(1.045,.725,t),.84*k*lerp(1,.82,t),lerp(1.285,1.615,t))) for k in(-1,-.5,0,.5,1)] for t in(0,.5,1)],(0,0,1.3)); body.sh('airpane',[[V((1.043,.84*k,1.285)) for k in(-1,1)],[V((.723,.69*k,1.615)) for k in(-1,1)]],(2,0,1.6))
body.tint=(.03,.035,.036); body.sh('airpane',[[V((x0,lerp(.885,.712,t),lerp(1.275,1.615,t))) for x0 in(lerp(.07,.02,t),lerp(1.0,.70,t))] for t in(0,1)],(0,0,1.3),(1,-1)); body.tint=(.75,.72,.68); body.bars((.66,.882,1.28),(.60,.715,1.61),.02,.02,'airpnt')
body.tint=(.55,.38,.30); [body.bar((.80,s*.93,1.22),(.80,s*1.12,1.30),.02) for s in(1,-1)]; [body.box('airsteel',(.82,s*1.15,1.40),(.03,.17,.27)) for s in(1,-1)]; body.tint=(.10,.09,.08); [body.bar((.12,s*.955,1.17),(.25,s*.955,1.17),.02) for s in(1,-1)]
YL=(1.,.65,.015); body.tint=YL; # the dash as in the photo of the driver: yellow steel, bare gauges, an open hole where the radio was
P=[(1.00,1.235),(.90,1.243),(.845,1.232),(.822,1.205),(.818,1.175)]; body.sh('airpnt',[[V((x,y,z)) for y in(-.80,-.4,0,.4,.80)] for x,z in P],(1.0,0,1.0)); body.box('airpnt',(.835,0,1.000),(.05,1.60,.035),bev=.012); body.box('airpnt',(.835,.745,1.09),(.05,.11,.17),bev=.01); body.box('airpnt',(.835,-.735,1.09),(.05,.13,.17),bev=.01); body.box('airpnt',(.835,.10,1.03),(.045,.05,.05),bev=.01)
body.tint=(.030,.026,.022); body.fan('airblk',[(.93,-.68,1.0),(.93,.69,1.0),(.93,.69,1.2),(.93,-.68,1.2)],(2,0,1.1)); body.tint=(.23,.13,.085); body.bar((.86,-.66,1.045),(.86,.10,1.045),.012,.03); body.bar((.875,-.30,1.13),(.865,.12,1.125),.012,.02); body.box('airsteel',(.862,-.02,1.075),(.012,.16,.045))
body.tint=(.44,.43,.40); body.box('airalu',(.852,.44,1.125),(.05,.46,.135),bev=.012)
for y,z,R_ in((.60,1.13,.050),(.445,1.13,.058),(.29,1.125,.052),(.055,1.075,.026),(-.02,1.075,.026),(-.095,1.075,.026)):
    x_=.826 if z>1.1 else .853; body.tint=(.55,.54,.51); body.torus('airalu',(x_,y,z),(-1,0,0),R_,.0055,18,5); body.tint=(.035,.034,.033) if z>1.1 else (.70,.68,.62); body.lathe('airblk',(x_+.002,y,z),(-1,0,0),[(0,R_),(.001,0)],18); body.tint=(.80,.76,.66) if z>1.1 else (.05,.05,.05)
    for k in range(9): a=-2.2+k*.55; u=V((0,math.sin(a),math.cos(a))); body.rod([V((x_-.001,y,z))+u*R_*.74,V((x_-.001,y,z))+u*R_*.90],.0016,m='airblk',n=3)
    body.tint=(.75,.16,.04); body.rod([(x_-.004,y,z),V((x_-.004,y,z))+V((0,math.sin(-1.1+y*3),math.cos(-1.1+y*3)))*R_*.72],.0018,m='airblk',n=3)
body.tint=(.10,.095,.09)
for k in range(6): y=-.15-.08*k; body.rod([(.90,y,1.17),(.875,y+.03*math.sin(k*2.1),1.10),(.89,y-.05,1.05),(.86,y-.03,.96-.03*(k%3))],.0045,m='airblk',n=4)
body.tint=(.42,.41,.38); body.lathe('airbox',(.74,.42,1.17),V((.80,0,-.55)),[(-.01,.045),(0,.075),(.08,.072),(.16,.05),(.17,0)],14); body.tint=(.07,.065,.06); body.rod([(.76,.42,1.15),(.70,.56,1.19)],.007,m='airblk',n=5)
body.tint=YL; body.bar((1.0,.80,1.26),(.73,.68,1.60),.03,.03,'airpnt'); body.bar((1.0,-.80,1.26),(.73,-.68,1.60),.03,.03,'airpnt'); body.box('airpnt',(.70,0,1.61),(.04,1.34,.035),bev=.01)
body.tint=(.05,.05,.05); body.rod([(.71,-.02,1.60),(.69,-.02,1.565)],.006,m='airblk',n=5); body.box('airbox',(.685,-.02,1.545),(.018,.22,.055),bev=.01); body.tint=(.55,.60,.66); body.fan('airalu',[(.674,-.12,1.523),(.674,.08,1.523),(.674,.08,1.567),(.674,-.12,1.567)],(1,0,1.545)); body.tint=(.62,.60,.56)
for k in range(15): body.lathe('airbox',(.665,-.055+.02*math.sin(k*.5),1.515-.016*k),(0,0,1),[(-.006,0),(0,.006),(.006,0)],6)
body.tint=(.03,.03,.03); [body.rod([(1.075,y,1.292),(1.03,y-.30,1.325)],.006,m='airblk',n=4) for y in(.60,-.10)]
body.tint=(.20,.16,.13); body.box('aircloth',(.22,0,.80),(.52,1.50,.18),bev=.05); body.box('aircloth',(-.06,0,1.10),(.16,1.50,.56),bev=.05); body.tint=(.10,.09,.08); body.fan('airblk',[(-.2,-.9,.45),(1.2,-.9,.45),(1.2,.9,.45),(-.2,.9,.45)],(0,0,0)); body.fan('airblk',[(1.10,-.85,.45),(1.10,.85,.45),(1.10,.85,1.22),(1.10,-.85,1.22)],(3,0,.8))
# nose: round lamps in square rims, dark grille with bars
body.tint=(.62,.54,.44)
for s in(1,-1): body.box('airpnt',(2.500,s*.655,.79),(.04,.34,.50),bev=.02); body.tint=(.30,.20,.13); body.box('airpnt',(2.515,s*.655,.80),(.03,.285,.40),bev=.02); body.tint=(.62,.54,.44)
body.box('airpnt',(2.50,0,1.00),(.05,1.62,.07),bev=.02); body.box('airpnt',(2.49,0,.55),(.05,1.60,.10),bev=.02); body.tint=(.03,.026,.023); body.box('airblk',(2.20,0,.79),(.03,1.0,.44)); body.sh('airblk',[[V((x,y,.985)) for y in(-.49,.49)] for x in(2.20,2.48)],(2.3,0,2)); body.bars((2.21,.485,.79),(2.47,.485,.79),.012,.40,'airblk')
body.tint=(.17,.105,.07); body.box('airsteel',(2.33,-.06,.80),(.05,.62,.34),bev=.01); body.tint=(.10,.065,.045); [body.box('airsteel',(2.362,-.34+i*.0295,.80),(.014,.010,.29),bev=.001) for i in range(20)]; body.tint=(.32,.20,.13); [body.bar((2.46,y,.60),(2.46,y,.97),.022) for y in(-.47,.30,.47)]; body.bar((2.45,-.48,.70),(2.45,-.02,.92),.018); body.tint=(.05,.045,.04); body.rod([(2.36,.24,.93),(2.42,.33,.90),(2.40,.38,.74),(2.34,.36,.62)],.024,m='airblk',n=7); body.rod([(2.34,-.42,.92),(2.44,-.41,.85),(2.42,-.38,.66)],.017,m='airblk',n=6)
for s in(1,-1): body.tint=(.50,.46,.40); body.lathe('airalu',(2.528,s*.655,.83),(1,0,0),[(0,.115),(.02,.110),(.022,.092),(.0,.088)],22); body.tint=(1.,.86,.62); body.lathe('airlamp',(2.532,s*.655,.83),(1,0,0),[(0,.090),(.012,.06),(.016,0)],18); body.tint=(.42,.075,.03); body.box('airglass',(2.535,s*.655,.645),(.012,.20,.055))
# frame underneath
body.tint=DK; [body.box('airsteel',(-.3,s*.42,.47),(5.4,.08,.16)) for s in(1,-1)]; body.box('airsteel',(1.715,0,.40),(.12,1.5,.12)); body.lathe('airsteel',(-1.715,-.75,.40),(0,1,0),[(0,0),(0,.05),(.60,.06),(.62,.17),(.88,.17),(.90,.06),(1.5,.05),(1.5,0)],12); body.rod([(1.0,0,.45),(-1.5,0,.42)],.04,n=8); body.box('airsteel',(1.6,0,.65),(.8,.6,.5)); body.box('airsteel',(-.5,.60,.42),(.7,.30,.24)); body.rod([(1.2,-.5,.32),(-.4,-.55,.30),(-2.9,-.55,.36)],.03,n=6)
# ---- front: long beam with end posts, props under the bow, tray with generator, white board
FB=(.46,.30,.22); body.tint=FB; body.bar((2.80,-1.68,.40),(2.80,1.68,.40),.085,.075); body.bars((2.45,.62,.42),(2.84,.62,.40),.07); body.tint=(.40,.24,.17)
for s in(1,-1):
    body.tint=(.62,.52,.44); body.bar((2.80,s*1.62,.10),(2.80,s*1.62,.86),.055); body.tint=(.45,.22,.14); body.box('airsteel',(2.80,s*1.62,.90),(.13,.10,.17)); body.box('airsteel',(2.86,s*1.62,.96),(.10,.07,.05)); body.tint=FB; body.lathe('airsteel',(2.80,s*1.62,.02),(0,0,1),[(0,0),(0,.05),(.02,.05),(.03,.02),(.10,.02)],10)
    body.tint=(.55,.38,.29); body.bar((2.70,s*.67,.40),(2.66,s*.69,2.42),.068); body.tint=(.45,.28,.20); body.bar((2.45,s*.69,2.385),(2.87,s*.69,2.54),.05,.06); body.bar((2.665,s*.69,2.18),(2.86,s*.69,2.50),.03); body.bar((2.665,s*.69,2.20),(2.48,s*.69,2.38),.03); body.bar((2.70,s*.67,1.05),(2.52,s*.60,.95),.035)
body.tint=FB; body.box('airsteel',(2.98,.18,.36),(.34,1.86,.025)); body.bar((3.14,-.75,.375),(3.14,1.12,.375),.04)
body.tint=(.42,.025,.02); g=V((2.98,-.30,.56)); [body.rod([g+V((x,-.24,-.18)),g+V((x,-.24,.19)),g+V((x,.24,.19)),g+V((x,.24,-.18))],.016,n=6) for x in(-.14,.14)]; [body.rod([g+V((-.14,y,z)),g+V((.14,y,z))],.014,n=6) for y in(-.24,.24) for z in(-.17,.19)]; body.box('airbox',g+V((0,.02,.10)),(.24,.34,.15),bev=.03); body.tint=(.09,.085,.08); body.box('airbox',g+V((0,.06,-.07)),(.24,.26,.18),bev=.02); body.tint=(.30,.28,.26); body.lathe('airalu',g+V((0,-.08,-.06)),(0,-1,0),[(0,.09),(.10,.09),(.11,.0)],14)
body.tint=(.60,.55,.48); [body.box('airwood',(3.02,.30+i*.11,.50),(.10,.05,.24+.04*(i%2)),bev=.004) for i in range(6)]; body.tint=(.5,.42,.36); body.bar((3.0,.22,.60),(3.0,1.0,.60),.05)
P=[[V((3.17,lerp(.02,1.20,i/6),lerp(.62,1.14,j/4)+.02*math.sin(i*.9))) for j in range(5)] for i in range(7)]; body.tint=(1.02,1.,.97); body.sh('airpnt',P,(2,.6,.9),uv=[[(i*.2+.3,j*.14) for j in range(5)] for i in range(7)]); body.tint=(.75,.68,.6); body.sh('airpnt',[[p-V((.018,0,0)) for p in r] for r in P],(5,.6,.9)); body.tint=(.45,.30,.22); [body.bar((3.15,y,.38),(3.15,y,1.12),.03) for y in(.12,1.10)]
o=V((3.16,1.02,.47)); body.tint=(.06,.055,.05); body.torus('airblk',o,(1,0,0),.115,.038,18,7); body.tint=(.70,.66,.58); body.lathe('airpnt',o,(1,0,0),[(-.02,.09),(.02,.085),(.01,.04),(.03,.03),(.03,0)],14)
for y in(-1.15,-.95,1.40): body.tint=(.05,.045,.04); body.lathe('airbox',(2.86,y,.50),V((.25,0,1)),[(-.05,0),(-.05,.06),(.04,.085),(.04,.075),(.01,.07)],12); body.tint=(1.,.50,.14); body.lathe('airlamp',(2.86,y,.50),V((.25,0,1)),[(.025,.072),(.027,0)],12)
# ================================================================ rope swags and lanterns
def swag(us,ue,s,sag,skew=0,n=22,z0=3.955,z1=3.955,zm=None):
    P=[]
    for i in range(n+1):
        t=i/n; u=lerp(us,ue,t+skew*t*(1-t)); d=sag*(1-(2*t-1)**2)**.92; z=lerp(z0,z1,t)-d; q=hp(u,max(2.76,z),.078+.012*(1-abs(2*t-1))); P.append(mir(V((q.x,q.y,z)),s))
    return P
AT=[ux(x,3.9) for x in(3.70,2.55,1.45,.35,-.75,-1.80)]+[2.75,1.25]
AS={-1:AT,1:[AT[0],ux(1.55,3.9),ux(-.35,3.9),ux(-1.55,3.9),2.6,1.25]}
for s in(1,-1):
    body.tint=W1; L=[]
    bow=[V((5.44,s*.02,4.07)),V((5.36,s*.17,4.06)),V((5.22,s*.27,3.98))]; first=[]
    for i in range(25):
        t=i/24; x=lerp(5.12,3.70,t**.9); d=.74*(1-(2*t**.75-1)**2); z=lerp(3.93,3.90,t)-d; z=max(z,rampz(x)+.02); q=hp(ux(x,max(z,2.8)),z,.080); first.append(V((q.x,s*q.y,z)))
    L=bow+first
    for a,b in zip(AS[s],AS[s][1:]): L+=swag(a,b,s,min(.95,.40+.17*abs(b-a))*rr(.95,1.05) if s<0 else min(.98,.42+.16*abs(b-a)),rr(-.12,.12))[1:]
    L+=swag(AS[s][-1],.03 if s>0 else 0,s,.50)[1:]
    LL=[L[0]]; 
    for p in L[1:]:
        if (p-LL[-1]).length>.045: LL.append(p)
    n0=len(body.p.get('airrope',[0,0,[]])[2]); body.tube('airrope',LL,[.050+.004*math.sin(i*1.7) for i in range(len(LL))],9,uvs=1/.30); body.p['airrope'][2][n0:]=[(u,v*5) for u,v in body.p['airrope'][2][n0:]]
    # tied to iron hooks
    for u in AS[s]: q=mir(hp(u,3.93,.02),s); body.tint=(.05,.045,.04); nn=(mir(hp(u,3.93,.2),s)-q).normalized(); body.rod([q-nn*.05+V((0,0,.06)),q+nn*.02+V((0,0,.055)),q+nn*.14+V((0,0,.02)),q+nn*.17+V((0,0,.08))],.010,n=5,m='airblk'); body.lathe('airblk',q+nn*.17+V((0,0,.08)),(0,0,1),[(0,.0),(0,.022),(.03,.014),(.034,0)],8)
def lantern(b,p): # hurricane lantern hanging at p, 0.36 m
    p=V(p); T1=(.13,.115,.095); b.tint=T1; b.lathe('airsteel',p-V((0,0,.36)),(0,0,1),[(0,0),(0,.068),(.012,.074),(.045,.066),(.055,.045),(.07,.048),(.075,.0)],12); b.lathe('airsteel',p-V((0,0,.155)),(0,0,1),[(0,.0),(0,.046),(.015,.052),(.03,.040),(.05,.040),(.055,.050),(.065,.046),(.085,.022),(.09,0)],12); b.tint=(1.,.62,.24); b.lathe('airlamp',p-V((0,0,.285)),(0,0,1),[(0,.030),(.035,.045),(.075,.045),(.13,.032)],12)
    b.tint=T1; [b.rod([p-V((0,q*.055,.325)),p-V((0,q*.085,.30)),p-V((0,q*.080,.16)),p-V((0,q*.045,.115))],.0065,n=5) for q in(1,-1)]; b.rod([p-V((0,.07,.16)),p-V((0,.04,.02)),p,p-V((0,-.04,.02)),p-V((0,-.07,.16))],.0035,n=4)
LANT=[]
for s in(1,-1):
    for x in(4.45,3.10,2.0,.90,-.20,-1.28,-2.35): 
        u=ux(x,3.8); q=mir(hp(u,3.84,.095),s); LANT.append(q); lantern(body,q); a=mir(hp(u,3.93,.0),s); body.tint=(.05,.045,.04); body.rod([a+V((0,0,.02)),q+V((0,0,.03)),q],.008,n=5,m='airblk')
# ================================================================ umbrellas over the wheels and flanks
def umb(b,c,R,d,k,roll=0,dep=.37): # c: middle of the canopy, d: where its point looks, k: number of its colour
    d=V(d).normalized(); e=V((0,0,1)) if abs(d.z)<.9 else V((1,0,0)); u=d.cross(e).normalized(); w=u.cross(d); c=V(c); uo=(k+.5)/32; D_=dep*R
    pt=lambda r,a,o=0:c+(u*math.cos(a)+w*math.sin(a))*r*R+d*(D_*(1-r**1.75)+o)
    for i in range(8):
        a0,a1=roll+i*pi/4,roll+(i+1)*pi/4; P=[]
        for r in(0.02,.28,.55,.80,1.): P.append([pt(r*(1-(.075*(1-(2*t-1)**2))*r),lerp(a0,a1,t),-.045*R*(1-(2*t-1)**2)*r) for t in(0,.25,.5,.75,1)])
        g=.97; b.tint=(.93*g,.925*g,.90*g); b.sh('airumb',P,c-d*R,uv=[[((k+.1+.1*(i+t))/32,r) for t in(0,.25,.5,.75,1)] for r in(0,.28,.55,.8,1)]); b.sh('airumb',[[p-d*.004 for p in q] for q in P],c+d*R*3,uv=[[((k+.1+.1*(i+t))/32,r) for t in(0,.25,.5,.75,1)] for r in(0,.28,.55,.8,1)])
        b.tint=(.20,.195,.19); b.rod([pt(r,a0,.001) for r in(0,.3,.55,.8,1.02)],.0032,m='airblk',n=3)
    b.tint=(.30,.29,.27); b.lathe('airblk',pt(0,0),d,[(-.004,.016),(.008,.014),(.02,.006),(.065,.004),(.066,0)],7); b.rod([pt(0,0),c-d*R*.55],.006,m='airblk',n=5)
UR=[(-2.55,1.14,.36,(-.25,-1,.15)),(-2.66,.62,.35,(-.35,-1,-.1)),(-1.72,.86,.56,(.0,-1,.05)),(.04,1.02,.36,(-.25,-1,.25)),(.33,.42,.36,(.1,-1,-.25)),(.52,.84,.36,(.15,-1,.1)),(1.02,.98,.38,(-.1,-1,.30)),(.98,.45,.35,(.1,-1,-.2)),(1.80,.78,.62,(.12,-1,.08)),(2.38,1.18,.36,(.55,-1,.45)),(2.55,.72,.33,(.7,-1,-.05))]
UL=[(-2.45,.86,.46,(-.3,1,.05)),(-1.76,1.10,.56,(-.05,1,.12)),(-1.10,1.14,.38,(.1,1,.2)),(-1.02,.58,.37,(-.1,1,-.2)),(-.52,.66,.42,(.05,1,-.1)),(-.06,1.04,.38,(-.1,1,.25)),(.10,.62,.34,(.1,1,-.2)),(.60,1.06,.36,(0,1,.3)),(1.18,.82,.64,(-.05,1,.06)),(1.86,1.14,.40,(.2,1,.35)),(2.10,.66,.42,(.35,1,-.1)),(2.52,1.06,.34,(.8,1,.2))]
for q,(x,z,R,d) in enumerate(UR): umb(body,(x,-(1.08+.10*(q%3)+.04),z),R,d,q,rr(0,1))
for q,(x,z,R,d) in enumerate(UL): umb(body,(x,1.08+.10*(q%3)+.04,z),R,d,12+q,rr(0,1))
for x,y,z,R,k in((1.55,-.45,1.24,.34,24),(1.95,.30,1.20,.36,25),(1.45,.52,1.26,.33,26)): umb(body,(x,y,z),R,(.35,.25*(1 if y>0 else -1),1),k,rr(0,1),.26) # resting on the hood
# ================================================================ what sways: cradles, balloon, mast, guy ropes
sw=H(); PIV=V((-.2,0,2.9)); BC=pickle.load(open('aball.pkl','rb'))
TL,NS=np.array([-10.22,6.96]),np.array([6.54,7.42]); ax=NS-TL; BL=float(np.hypot(*ax)); ax/=BL; ang=math.atan2(ax[1],ax[0])
pr=[(0,0),(.012,.10),(.06,.353),(.15,.974),(.27,1.625),(.40,2.047),(.52,2.282),(.64,2.357),(.76,2.137),(.86,1.792),(.93,1.334),(.975,.774),(1,0)]; pr[8]=(.76,2.20)
_f=PchipInterpolator([a for a,_ in pr],[b*b for _,b in pr]); rad=lambda t:math.sqrt(max(0,float(_f(min(1,max(0,t))))))
_c=PchipInterpolator([0,.06,.15,.27,.40,.52,.64,.76,.86,.93,.975],[b for a,b in pr if a in(0,.06,.15,.27,.40,.52,.64,.76,.86,.93,.975)]); rad=lambda t:float(_c(t)) if t<.86 else math.sqrt(max(0,float(_f(min(1,t)))))
def bp(t,a,o=0): # balloon point: t from tail to nose, a round it (0 = left side, pi/2 = top)
    r=rad(t)+o; p=TL+ax*BL*t; return V((p[0]-ax[1]*r*math.sin(a),r*math.cos(a),p[1]+ax[0]*r*math.sin(a)))
bx=lambda x:(x-TL[0])/(ax[0]*BL)
TT=[0,.004,.012,.03]+list(np.linspace(.055,.86,34))+[.885,.905,.925,.942,.957,.970,.980,.988,.994,.998,1]; NA=56
bal=H(); bal.tint=(.90,.895,.875); bal.sh('airfab',[[bp(t,2*pi*j/NA) for j in range(NA+1)] for t in TT],(-1,0,7.2),uv=[[(t,j/NA) for j in range(NA+1)] for t in TT])
# lacing tabs and the two little boxes seen on its side
bal.tint=(.55,.53,.50)
for t in(.30,.52,.74): [bal.box('aircloth',bp(t,a,.008),(.07,.05,.03)) for a in(.45,2.69,-.35,3.49)]
bal.tint=(.35,.34,.33); bal.box('airbox',bp(.27,pi-.05,.02),(.10,.03,.13)); bal.tint=(.20,.19,.18); [bal.lathe('airblk',bp(1,0)-V((.02,0,0)),V((ax[0],0,ax[1])),[(0,.04),(.025,.03),(.03,0)],10)]
tb=bx(-.55); hz_=bp(tb,-pi/2).z; bal.tint=(.62,.60,.56); bal.box('aircloth',(-.62,0,hz_-.005),(.95,.62,.03),Matrix.Rotation(-ang,3,'Y'),.01); bal.tint=(.30,.30,.29); bal.box('airgril',(-.90,0,hz_-.015),(.38,.42,.03)); bal.tint=(.05,.05,.05); bal.box('airbox',(-.42,0,hz_-.05),(.30,.26,.10),bev=.03)
sw.tint=(.35,.24,.18); sw.bar((-.23,0,2.86),(-.23,0,hz_-.02),.06); sw.tint=BLK; sw.rod([(-.27,.03,2.9),(-.28,.04,3.6),(-.27,.03,hz_-.04)],.014,m='airblk',n=5)
RUST=(.25,.115,.075)
def ribbon(b,P,w,t=.045): # flat steel cut to a curve in a plane x = const: half width w along it, t thick
    P=[V(p) for p in P]; n=len(P); w=[float(it(i/(n-1),np.linspace(0,1,len(w)),w)) for i in range(n)]; vs=[]
    for i,p in enumerate(P):
        T_=(P[min(n-1,i+1)]-P[max(0,i-1)]); T_=V((0,T_.y,T_.z)).normalized(); q=V((0,-T_.z,T_.y)); vs+=[p+V((t/2,0,0))+q*w[i],p+V((t/2,0,0))-q*w[i],p-V((t/2,0,0))-q*w[i],p-V((t/2,0,0))+q*w[i]]
    f=[(4*i+k,4*i+(k+1)%4,4*i+4+(k+1)%4,4*i+4+k) for i in range(n-1) for k in range(4)]
    a,b_,c,d=[vs[k] for k in f[0]]; 
    if (b_-a).cross(d-a).dot((a+c)/2-(P[0]+P[1])/2)<0: f=[q[::-1] for q in f]
    b.add('airsteel',vs,f,[(v.y*3,v.z*3) for v in vs],smooth=False)
def holed(b,poly,c,r,t=.034,n=22): # plate with a round hole
    c=V(c); po=[V(p)-c for p in poly]; ang_=sorted([2*pi*i/n for i in range(n)]+[math.atan2(p.z,p.y)%(2*pi) for p in po]); O=[]
    for a in ang_:
        d=(math.cos(a),math.sin(a)); best=9
        for p,q in zip(po,po[1:]+po[:1]):
            ey,ez=q.y-p.y,q.z-p.z; det=d[0]*-ez+ey*d[1]
            if abs(det)<1e-9: continue
            k=(p.y*-ez+ey*p.z)/det; m=(d[0]*p.z-d[1]*p.y)/det
            if k>0 and -1e-6<=m<=1+1e-6: best=min(best,k)
        O.append((best*d[0],best*d[1],d))
    O.append(O[0])
    for q in(-t/2,t/2): b.sh('airsteel',[[c+V((q,u*(r/math.hypot(u,v) if math.hypot(u,v)>r else 1),v*(r/math.hypot(u,v) if math.hypot(u,v)>r else 1))),c+V((q,u,v))] for u,v,_ in O],c+V((-q*300,0,0)),smooth=False)
    Q=[[c+V((q,r*d[0],r*d[1])) for q in(-t/2,t/2)] for _,_,d in O]; b.sh('airsteel',Q,c); b.sh('airsteel',[x[::-1] for x in Q],c) if 0 else None
def cradle(xp,yp_,zp,yb,zb0,xb,zs): # xp,yp,zp: pad; yb: post, zs: where the post forks
    t=bx(xp); b=sw; zc=bp(t,-pi/2,.09).z; r=rad(t)
    aa=lambda a:(lambda q:V((xp,q.y,q.z)))(bp(t,a,.075))
    ap=-math.asin(min(1,max(-1,(TL[1]+ax[1]*BL*t-zp)/r))) # angle of the pad
    for s in(1,-1):
        S_=lambda y,z,x=xp:V((x,s*y,z)); f=S_(yb,zs); F=lambda y,z:f+V((0,s*y,z)); at=lambda k,o=0:(lambda q:S_(q.y,q.z+o))(aa(lerp(ap,-pi/2,k)))
        pad=at(0); m=S_(0,zc-.10); dz=m.z-f.z
        b.tint=RUST; b.bar(S_(yb,zb0,xb),F(0,-.44),.045,.075,up=(0,1,0)); ribbon(b,[F(0,-.52),F(0,-.42)],[.038,.052])
        holed(b,[F(.052,-.43),F(-.052,-.43),F(-.070,-.25),F(.070,-.25)],F(0,-.335),.034); holed(b,[F(.070,-.25),F(-.070,-.25),F(-.105,.04),F(.105,.04)],F(0,-.125),.058)
        b.fan('airsteel',[F(.105,.04),F(.03,.04),F(0,.0),F(-.03,.04),F(-.105,.04),F(-.09,-.04),F(.09,-.04)],F(0,0)+V((-3,0,0)),two=True)
        # outer arm, nearly straight from the fork to the big gusset, then tapering up along the balloon to the pad
        e0,e1,e2=at(.17),at(.45),at(.40)+V((0,s*.085,-.20)); ribbon(b,cat([F(.066,-.03),F(.085,.10),lerp(F(.085,.10),e2,.5)+V((0,s*.006,-.02)),e2,at(.24)+V((0,s*.075,-.085)),at(.12)+V((0,s*.03,-.03)),pad],7),[.034,.028,.024,.026,.028,.028,.027,.024,.020])
        # along the balloon from the gusset to the middle, and the inner arch
        ribbon(b,[at(k) for k in np.linspace(.10,1,16)],[.022,.024,.021,.019,.019])
        ribbon(b,cat([F(-.066,-.03),F(-.088,.12),S_(yb*.70,f.z+dz*.50),S_(yb*.40,f.z+dz*.86),m+V((0,s*.06,0)),m],7),[.034,.026,.021,.020,.021])
        # gusset between them: rounded lower edge, solid top, a lace of thin steel in the opening
        lo=cat([e1,at(.43)+V((0,s*.03,-.10)),e2+V((0,s*-.015,-.05))],7); ribbon(b,lo,[.018,.024,.020]); T3=[at(.16),e1,e2]; cc=T3[0]*.22+T3[1]*.36+T3[2]*.42; holed(b,T3,cc,.072); h2=T3[0]*.62+T3[1]*.16+T3[2]*.22
        for i in range(5): a=i*pi/2.5; b.torus('airsteel',cc+V((0,.030*math.cos(a),.030*math.sin(a))),(1,.25*math.cos(a),.25*math.sin(a)),.036,.0055,8,3)
        # pad: black leather and a pulley wheel
        n_=(V((0,pad.y,pad.z-(TL[1]+ax[1]*BL*t)))).normalized(); b.tint=(.045,.042,.040); b.lathe('airblk',pad+n_*.03,V((0,n_.y,n_.z)),[(-.03,0),(-.03,.115),(.0,.135),(.035,.125),(.045,.085),(.03,.05),(.03,0)],18); b.rod([at(k) for k in(0,.05,.10)],.058,m='airblk',n=8)
    b.tint=(.05,.047,.045); b.rod([V((xp,-.20,zc+.03)),V((xp,-.07,zc-.03)),V((xp,.07,zc-.03)),V((xp,.20,zc+.03))],.066,m='airblk',n=9); [b.torus('airblk',(xp,y,zc-.012),(0,1,0),.069,.008,14,5) for y in(-.15,-.05,.05,.15)]
    # band over the top
    b.tint=(.055,.052,.05); A_=np.linspace(ap,pi-ap,46); b.sh('airblk',[[bp(t-.0021,a,.008),bp(t+.0021,a,.008)] for a in A_],(xp,0,TL[1]+ax[1]*BL*t)); b.rod([bp(t,a,.012) for a in np.linspace(ap,-pi-ap,30)],.012,m='airblk',n=4)
    return t,ap
cradle(2.86,2.11,6.64,.66,3.0,2.86,4.62); cradle(-3.66,2.15,6.50,.72,2.9,-3.50,4.40)
# guy ropes
sw.tint=(.52,.46,.37)
def guy(a,b,sg=.03): a,b=V(a),V(b); sw.rod([a.lerp(b,k)-V((0,0,sg*4*k*(1-k))) for k in(0,.25,.5,.75,1)],.0085,m='aircloth',n=5)
for s in(1,-1): guy((2.90,s*2.16,6.60),(2.80,s*1.55,.50)); guy((2.80,s*2.14,6.55),(2.0,s*.92,3.98)); guy((-3.70,s*2.20,6.46),(-3.92,s*1.95,2.74)); guy((-3.62,s*2.17,6.42),(-2.9,s*1.27,3.97))
# ================================================================ chandelier on the bow tip
ch=H(); CP=V((5.33,0,3.90)); ch.tint=(.40,.28,.13); chain(ch,[CP,CP-V((0,0,.36))],.05,.005,'airbrass')
c0_=CP-V((0,0,.36)); ch.lathe('airbrass',c0_-V((0,0,.52)),(0,0,1),[(-.045,0),(-.04,.02),(-.015,.028),(0,.018),(.02,.045),(.05,.075),(.08,.080),(.10,.05),(.13,.035),(.17,.05),(.20,.055),(.23,.032),(.30,.024),(.38,.034),(.42,.038),(.45,.02),(.48,.012),(.52,.010)],16)
for i in range(8):
    a=i*pi/4+.2; e=V((math.cos(a),math.sin(a),0)); q=c0_-V((0,0,.38)); P=[(.04,0),(.09,-.07),(.17,-.13),(.26,-.12),(.325,-.05),(.335,.02),(.33,.06)]; ch.rod([q+e*r+V((0,0,z)) for r,z in cat(P,4)],.0105,m='airbrass',n=6)
    ch.rod([q+e*(.115+.045*math.cos(t)*(1-t/9))+V((0,0,.0+.045*math.sin(t)*(1-t/9))) for t in np.linspace(-2.2,3.6,11)],.0075,m='airbrass',n=5); ch.rod([q+e*(.255+.040*math.cos(t)*(1-t/9))+V((0,0,-.062+.040*math.sin(t)*(1-t/9))) for t in np.linspace(-1.2,4.8,11)],.0065,m='airbrass',n=5)
    p=q+e*.33+V((0,0,.06)); ch.lathe('airbrass',p,(0,0,1),[(0,0),(0,.015),(.008,.045),(.016,.045),(.018,.018),(.035,.018),(.036,0)],12); ch.tint=(.82,.76,.62); ch.lathe('aircloth',p+V((0,0,.034)),(0,0,1),[(0,.0125),(.075,.0125),(.076,0)],8); ch.tint=(1.,.60,.20); ch.lathe('airbulb',p+V((0,0,.110)),(0,0,1),[(0,.006),(.012,.013),(.026,.0135),(.045,.007),(.065,.0)],8); ch.tint=(.40,.28,.13)
# ================================================================ wheels
def tyre(b,o,s,R=.396,W=.215,dual=False):
    a=(0,s,0); h=W/2; b.tint=(.13,.115,.10); q=V(o); b.lathe('airblk',q,a,[(-h*.8,R*.60),(-h,R*.72),(-h,R*.88),(-h*.80,R*.975),(-h*.3,R),(h*.3,R),(h*.80,R*.975),(h,R*.88),(h,R*.72),(h*.8,R*.60)],36); b.tint=(.085,.075,.066)
    for i in range(36):
        t=2*pi*i/36
        for k in(-1,1): b.box('airblk',q+V((math.cos(t)*R*.996,k*W*.24,math.sin(t)*R*.996)),(.016,W*.40,.032),Matrix.Rotation(-t,3,'Y')@Matrix.Rotation(k*.3,3,'X'),.003)
    if dual: return
    b.tint=(.86,.83,.77); rear=b.rear; pf=[(h*.80,R*.615),(h*.70,R*.59),(h*.25,R*.55),(h*(-.35 if rear else .10),R*.50),(h*(-.45 if rear else .20),R*.36),(h*(-.40 if rear else .45),R*.26),(h*(-.1 if rear else .62),R*.20),(h*(.35 if rear else .64),R*.19),(h*(.40 if rear else .95),R*.13),(h*(.42 if rear else 1.),0)]; b.lathe('airpnt',q,a,pf,30)
    z=h*(-.41 if rear else .17); b.tint=(.02,.02,.02)
    for i in range(4): t=i*pi/2+.5; u=V((math.cos(t),0,math.sin(t))); w=V((-math.sin(t),0,math.cos(t))); b.fan('airblk',[q+V((0,s*(z+.006),0))+u*(R*.435+.022*math.cos(k*pi/5))+w*.055*math.sin(k*pi/5) for k in range(10)],q-V((0,s*2,0)))
    b.tint=(.36,.28,.22)
    for i in range(8): t=i*pi/4+.1; b.rivet('airsteel',q+V((math.cos(t)*R*.29,s*(h*(-.42 if rear else .42)),math.sin(t)*R*.29)),a,.015)
for n_,x,y in(('FL',1.715,.86),('FR',1.715,-.86),('RL',-1.715,.86),('RR',-1.715,-.86)):
    s=1 if y>0 else -1; e=empty('wheel_'+n_,(x,y,.396)); w=H(); w.rear=n_[0]=='R'; tyre(w,(0,0,0),s)
    if w.rear: tyre(w,(0,-s*.26,0),s,dual=True)
    w.make('wheel_'+n_,parent=e)
for s in(1,-1): empty('head_'+('L' if s>0 else 'R'),(2.56,s*.655,.83))
e=empty('steer',(.72,.42,1.20)); st=H(); st.tint=(.03,.03,.03); axx=V((-.80,0,.55)).normalized(); st.torus('airblk',(0,0,0),axx,.20,.014,24,6); [st.rod([axx*-.04,Matrix.Rotation(t,3,axx)@axx.orthogonal().normalized()*.195],.011,m='airblk',n=5) for t in(.5,2.6,4.7)]; st.tint=(.18,.175,.17); st.lathe('airbox',(0,0,0),axx,[(-.06,.03),(-.03,.055),(.015,.045),(.016,0)],10); st.make('steer',parent=e)
if __name__=='__main__':
    body.make('body'); es=empty('sway',PIV); sw.make('sway',parent=es,origin=PIV); eb=empty('balloon',(0,0,0),es); bal.make('balloon',parent=eb,origin=PIV); ec=empty('chandelier',CP); ch.make('chandelier',parent=ec,origin=CP); t={}
    for o in sc.objects:
        if o.type=='MESH': o.data.calc_loop_triangles(); k=o.name.split('_')[0]+':'+o.data.materials[0].name; t[k]=t.get(k,0)+len(o.data.loop_triangles)
    print('TRIS',sum(t.values()),sorted(t.items(),key=lambda a:-a[1])[:30]); print('LANT',[tuple(round(v,2) for v in p) for p in LANT[:7]]); bpy.ops.wm.save_as_mainfile(filepath='out/airpusher_raw.blend')
