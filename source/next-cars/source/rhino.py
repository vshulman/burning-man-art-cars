# Rhino Redemption (Kevin Clark, T.M. Potter and crew, Reared in Steel, Petaluma), silver patchwork look of 2014 and 2015, side lids up.
# Metres, +x forward, +y left, +z up. Shape solved from seven photos together (ba.py); scale from a 1974 Chevrolet pickup's 3.34 m wheelbase. The back is only seen from the side.
from lib2 import *
D=math.radians; W1=(1,1,1); random.seed(5)
t3=lambda n,**k:mat(n,tex=n+'_c.jpg',nor=n+'_n.jpg',orm=n+'_orm.jpg',**k)
M.update(rhihide=t3('rhihide'),rhihead=t3('rhihead'),rhimesh=mat('rhimesh',tex='rhimesh_c.jpg',rough=.5,metal=.7),rhilamp=mat('rhilamp',(.60,.61,.60),.10,.4,emit=(1,1,1)),rhiled=mat('rhiled',(.5,.4,.3),.4,0,emit=(1,.5,.2)),rhiglass=mat('rhiglass',(.05,.06,.07),.06,.3),redp=mat('redp',(.55,.02,.03),.4,0))
M['steel']=mat('rhisteel',tex='rhisteel_c.jpg',rough=.36,metal=.75); b=B2(); A=lambda *p:np.array(p,float)
def res(P,n): # evenly spaced points along a smooth curve through P
    P=np.array([tuple(q) for q in cat([tuple(map(float,p)) for p in P],10)]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=np.linspace(0,L[-1],n); return np.stack([np.interp(t,L,P[:,i]) for i in range(P.shape[1])],1),L[-1]
def half(T,Bt,w,zw,yb,k=.15,n=22,bow=0): # half a hoop, ridge to lower edge, in the leaning plane from T to Bt
    o=[]
    for a in np.linspace(0,pi/2,14): y=w*math.sin(a); z=zw+(T[1]-zw)*(math.cos(a)*(1-k)+(1-a/(pi/2))*k); o.append((y,z))
    for a in np.linspace(0,1,9)[1:]: y=w+(yb-w)*a**2.1; z=zw+(Bt[1]-zw)*(a**.92); o.append((y,z))
    q=[(T[0]+(Bt[0]-T[0])*(T[1]-z)/(T[1]-Bt[1])+bow*math.sin(pi*(T[1]-z)/(T[1]-Bt[1])),y,z) for y,z in o]; r,l=res(q,n); return r
def shell(m,S,nu=None,uo=(0,0),sc=4.0,inner=True,flip=False,nv=None,th=.03):
    # S: stations of half hoops; smooth across them too
    S=np.array(S); k=len(S); nu=nu or 4*k; Q=np.stack([res(S[:,j],nu)[0] for j in range(S.shape[1])],1)
    for sd in(1,-1):
        P=Q*A(1,sd,1); dv=np.linalg.norm(np.diff(Q,axis=1),axis=2).mean(0); v=np.r_[0,np.cumsum(dv)]; mid=int(len(v)*.55); du=np.linalg.norm(np.diff(Q[:,mid],axis=0),axis=1); u=np.r_[0,np.cumsum(du)]
        ox=uo[0]+(0 if sd>0 else 1.63); oy=uo[1]+(0 if sd>0 else .85); UV=[[((u[i]*(1 if sd>0 else -1)+ox)/sc,(-v[j]+oy)/sc) for j in range(len(v))] for i in range(nu)]
        b.grid(m,[[V(p) for p in r] for r in P],UV,flip=(sd<0)!=flip)
        if inner:
            c=P.mean((0,1))*A(1,0,1); keep=b.tint; b.tint=(.32,.30,.29); b.grid('paint',[[V(p+(A(0,0,2.0)-p*A(0,1,1))/np.linalg.norm(A(0,0,2.0)-p*A(0,1,1)+1e-6)*th) for p in r] for r in P],flip=(sd<0)==flip); b.tint=keep
    return Q
def hoop(m,H,r,n=8):
    p=[V(q) for q in H]; b.tube(m,[V((q.x,-q.y,q.z)) for q in p[::-1]]+p[1:],r,n)
# ---------------------------------------------------------------- the three body shells
leg=[half((1.36,3.23),(1.25,1.30),1.23,1.95,1.03),half((1.62,3.32),(1.55,1.25),1.28,1.95,1.02,.2),half((1.84,3.42),(1.88,1.22),1.25,1.95,.98,.5),half((2.02,3.40),(2.22,1.18),1.20,1.92,.90,.46)]
b.tint=W1; shell('rhihide',leg,14,(0,0)); b.tint=(.8,.78,.75); hoop('steel',leg[0],.014); 
sho=[half((2.0,3.37),(2.17,1.13),1.18,1.90,.80,.44),half((2.36,3.15),(2.33,1.00),1.07,1.85,.55,.34),half((2.85,2.90),(2.50,.92),.99,1.76,.22,.22),half((3.20,2.64),(2.66,.86),.90,1.70,0,.15)]
b.tint=(.90,.78,.70); shell('rhihide',sho,16,(1.9,1.1))
col=[half((3.20,2.645),(2.66,.855),.905,1.70,0,.15),half((3.29,2.57),(2.77,.835),.86,1.68,0,.15)]; b.tint=(.80,.80,.79); shell('steel',col,4,(0,0),1,inner=True); hoop('steel',col[1],.016); hoop('steel',col[0],.010)
for H1,H2 in((leg[3],sho[0]),):
    for sd in(1,-1): b.tint=(.9,.82,.76); b.grid('steel',[[V(p*A(1,sd,1)),V(p*A(1,sd,1)).lerp(V(q*A(1,sd,1)),.5)+V((.01,0,0)),V(q*A(1,sd,1))] for p,q in zip(H1,H2)],flip=sd>0)
rmp=[half((-2.80,2.42),(-2.52,1.26),.60,1.9,.50),half((-2.66,2.84),(-2.42,1.25),.96,1.9,.85),half((-2.12,3.07),(-2.08,1.24),1.17,1.92,1.0),half((-1.6,3.2),(-1.62,1.25),1.25,1.94,1.05),half((-1.16,3.27),(-1.24,1.27),1.27,1.95,1.06)]
b.tint=W1; shell('rhihide',rmp,18,(.8,2.3)); hoop('steel',rmp[-1],.014)
for sd in(1,-1): b.tint=(.7,.66,.62); b.grid('steel',[[V(p*A(1,sd,1)),V(p*A(1,sd,1)).lerp(V((p[0],0,1.95)),.09)] for p in rmp[-1]],flip=sd>0)
# back end: closed low, open above under the raised hatch (side photos show the hatch; nobody photographed the back itself)
r0=[V(p) for p in rmp[0]]; lo=[p for p in r0 if p.z<2.02]; full=[V((p.x,-p.y,p.z)) for p in lo]; 
b.tint=(.85,.8,.76); G=[[l_,l_.lerp(r_,.33),l_.lerp(r_,.67),r_] for l_,r_ in zip(full,lo)]; b.grid('rhihide',G,[[(p.y/4,p.z/4) for p in r] for r in G],flip=False); b.tint=(.3,.3,.3); b.grid('paint',[[p+V((.03,0,0)) for p in r] for r in G],flip=True)
b.tint=(.8,.78,.75); hoop('steel',r0,.018); b.tube('steel',[full[0],lo[0]],.02,8)
HX=[(-2.83,2.44),(-3.0,2.72),(-3.2,2.72),(-3.34,2.52),(-3.36,2.22)]; hx,_=res(HX,12)
for o,m,fl in((0,'rhihide',False),(.018,'paint',True)):
    G=[[V((x+o*.3,y,z-o)) for y in np.linspace(-.56,.56,9)] for x,z in hx]; b.tint=(.8,.74,.68) if not o else (.32,.3,.29); b.grid(m,G,[[(p.y/4+.3,i/11*.3) for p in r] for i,r in enumerate(G)],flip=fl)
b.tint=(.6,.58,.55)
for y in(-.55,-.18,.18,.55): b.tube('steel',[V((x+.01,y,z-.025)) for x,z in hx],.014,6)
for s in(1,-1): b.tube('steel',[V((-2.80,s*.5,2.20)),V((-3.22,s*.5,2.62))],.010,6)
# ---------------------------------------------------------------- the middle: side panels, deck, ridge, lids propped up
PN=res([(1.06,1.30),(1.17,1.50),(1.26,1.80),(1.26,2.05),(1.18,2.33)],10)[0]; XM=np.linspace(-1.23,1.28,12)
for sd in(1,-1):
    G=[[V((x,sd*(y-.03*abs(x/1.25)**6),z)) for y,z in PN] for x in XM]; b.tint=(.90,.80,.74); b.grid('rhihide',G,[[((x*sd+2.2+.7*sd)/4,(z*1.05+.6)/4) for y,z in PN] for x in XM],flip=sd>0); b.tint=(.32,.3,.29); b.grid('paint',[[p-V((0,sd*.03,0)) for p in r] for r in G],flip=sd<0)
    b.tint=(.55,.55,.56); b.box('steel',(.025,sd*1.165,2.345),(2.5,.09,.05)); b.tint=(.30,.29,.28); b.box('paint',(0,sd*1.03,1.265),(4.7,.07,.075)); b.box('paint',(-.1,sd*1.02,1.20),(4.4,.05,.05))
    # lid: the upper part of the barrel, swung up about a hinge beside the ridge
    lp=res([(0,0),(.55,-.06),(1.02,-.26),(1.32,-.54)],12)[0]; th=D(19); c,s=math.cos(th),math.sin(th); LP=[(y*c-z*s,y*s+z*c) for y,z in lp]; XL=np.linspace(-1.20,1.45,12)
    ridge=lambda x:float(np.interp(x,[-1.2,-.37,.45,1.11,1.5],[3.25,3.17,3.12,3.20,3.28])); Lp=lambda x,j,o=0:V((x+.14*LP[j][0]*(-1 if x<0 else -.25)*abs(x)/1.2,sd*(.14+LP[j][0]),ridge(x)+LP[j][1]-o))
    G=[[Lp(x,j) for j in range(12)] for x in XL]; b.tint=(.90,.80,.72); b.grid('rhihide',G,[[((x*sd+1.1)/4,(j*.13+1.7)/4) for j in range(12)] for x in XL],flip=sd<0); b.tint=(.34,.29,.26); b.grid('paint',[[Lp(x,j,.02) for j in range(12)] for x in XL],flip=sd>0)
    b.tint=(.5,.46,.43)
    for x in XL[::2]: b.tube('steel',[Lp(x,j,.035) for j in range(12)],.014,6)
    for j in(4,8,11): b.tube('steel',[Lp(x,j,.035) for x in XL],.012,6)
    for x in(-1.0,1.05): b.tube('steel',[V((x,sd*1.15,2.36)),Lp(x,7,.03)],.012,6)
G=[[V((x,y,ridge(x)+.015-.06*abs(y)/.16)) for y in(-.16,-.08,0,.08,.16)] for x in np.linspace(-1.2,1.5,12)]; b.tint=(.85,.78,.72); b.grid('rhihide',G,[[(p.x/4,p.y/4+.4) for p in r] for r in G]); b.tint=(.34,.29,.26); b.grid('paint',[[p-V((0,0,.03)) for p in r] for r in G],flip=True); b.tint=(.4,.38,.36); b.tube('steel',[V((x,0,ridge(x)-.05)) for x in np.linspace(-1.25,1.5,10)],.03,8)
b.tint=(.75,.62,.50); b.box('wood',(-.3,0,1.33),(4.3,2.0,.05))
for s in(1,-1): b.tint=(.6,.45,.35); b.box('wood',(-.1,s*.82,1.76),(2.2,.42,.05)); b.tint=(.20,.05,.05); b.box('leather',(-.1,s*.82,1.82),(2.2,.42,.09),bev=.03); b.tint=(.3,.3,.3); b.box('paint',(-.1,s*.64,1.55),(2.2,.03,.40))
b.tint=(.24,.23,.22); b.box('paint',(1.62,0,2.0),(.04,2.1,1.3)); 
for s in(1,-1): b.tint=(.10,.10,.10); b.box('dark',(1.42,s*.62,2.35),(.34,.42,.60),bev=.02); b.tint=(.2,.2,.2); b.torus('steel',(1.245,s*.62,2.40),(-1,0,0),.14,.012,20,5)
for s in(1,-1): # perforated panel at each rear corner
    b.tint=(1.5,1.46,1.4); G=[[V((x,s*y,z)) for z in np.linspace(1.62,2.72,3)] for x,y in((-2.46,.97),(-2.30,1.12),(-2.10,1.20))]; b.grid('rhimesh',[[p+V((0,s*(.05 if p.z<2.5 else .02),0)) for p in r] for r in G],[[(i*.9,p.z*4.5) for p in r] for i,r in enumerate(G)],flip=s<0); b.grid('rhimesh',[[p+V((0,s*.03,0)) for p in r] for r in G],[[(i*.9,p.z*4.5) for p in r] for i,r in enumerate(G)],flip=s>0)
# ---------------------------------------------------------------- head
from headgeo import HU,RW,UV as HUV,UR as HUR,HM
def mouth(p): # the almond opening round the headlight
    x,z=p[0],p[2]; t=(x-4.44)/.60
    if t<0 or t>1: return False
    m=.835-.075*t+.055*math.sin(pi*t); lo=.80-.115*t-.055*math.sin(pi*t); return lo<z<m
b.tint=W1
for sd in(1,-1):
    b.tint=W1; b.grid('rhihead',[[V(p*A(1,sd,1)) for p in r] for r in HU],[[(p[0]/HM,-p[1]/HM) for p in r] for r in HUV],flip=sd<0)
    # hood from the middle to the edge
    HD=[(3.96,.0,1.66),(4.30,0,1.585),(4.58,0,1.48),(4.82,0,1.375),(4.98,0,1.30),(5.08,0,1.22),(5.14,0,1.125)]; hc=res(HD,24)[0]; ed=np.stack([np.interp(hc[:,0],HU[:,0,0],HU[:,0,i]) for i in range(3)],1); G=[[V(c+(e*A(1,1,1)-c)*t+A(0,0,.022*min(1,(5.14-c[0])*4)*math.sin(pi*t))) for t in np.linspace(0,1,7)] for c,e in zip(hc,ed)]
    b.grid('rhihide',[[V((p.x,sd*p.y,p.z)) for p in r] for r in G],[[(p.x/4+.33,p.y/4*sd+.55) for p in r] for r in G],flip=sd<0)
    # nose end
    b.grid('rhihead',[[V(p*A(1,sd,1)) for p in r] for r in RW],[[(p[0]/HM,-p[1]/HM) for p in r] for r in HUR],flip=sd<0)
    # door gap
    gi=int(np.argmin(abs(HU[:,10,0]-3.70))); b.tint=(.03,.03,.03); b.tube('dark',[V((q[0]+.05*(1.7-q[2]),sd*q[1]*1.0,q[2])) for q in HU[gi][1:15]],.016,6); b.tint=W1
    # mouth: dark almond, rim, lamp
    X=np.linspace(4.36,5.03,16); 
    def ong(x,z): 
        r=np.array([[np.interp(x,HU[:,j,0],HU[:,j,1]),np.interp(x,HU[:,j,0],HU[:,j,2])] for j in range(20)]); o=np.argsort(r[:,1]); return float(np.interp(z,r[o,1],r[o,0]))
    up=[(x,.825+.012*math.sin(pi*t)) for x,t in zip(X,np.linspace(0,1,16))]; lo_=[(x,.640+.180*(1-t)**3.2) for x,t in zip(X,np.linspace(0,1,16))]
    f=lambda x,z,o:V((x+o*.25,sd*(ong(x,z)+o),z)); b.tint=(.05,.045,.04); b.grid('dark',[[f(x,z0+(z1-z0)*k,.006) for k in(0,.5,1)] for (x,z1),(_,z0) in zip(up,lo_)],flip=sd>0); b.tint=(.85,.82,.78)
    ring=[f(x,z,.012) for x,z in up]+[f(x,z,.016) for x,z in lo_[::-1]]; b.tube('steel',ring,.017,7,closed=True)
    n=V((.90,sd*.42,-.02)).normalized(); hl=f(4.90,.735,.0)+n*.02; b.tint=(.9,.9,.9); b.lathe('chrome',hl,n,[(-.09,.03),(-.05,.075),(-.005,.094),(.008,.092),(.006,.082)],26); b.tint=W1; b.lathe('rhilamp',hl,n,[(.004,.083),(.022,.06),(.030,.025),(.031,0)],22); empty('head_'+('L' if sd>0 else 'R'),hl+n*.04)
    b.tint=(.45,.42,.4); b.tube('steel',[f(4.52,.80,-.01),f(4.74,.77,.012)],.010,6)
    # eye: a hooded oval scoop standing off the head beside the windscreen
    ec=V((3.93,sd*.655,1.52)); ex=V((.93,-sd*.25,-.26)).normalized(); ez=V((.10,sd*.35,.93)); ez=(ez-ex*ez.dot(ex)).normalized(); en=ex.cross(ez)*(-sd)
    if en.y*sd<0: en=-en
    E=lambda a,rx,rz,o:ec+ex*math.cos(a)*rx+ez*math.sin(a)*rz+en*o; an=np.linspace(0,2*pi,28,endpoint=False)
    outer=[]
    for a in an: outer.append(E(a,.31+.07*math.cos(a),.17 if math.sin(a)>0 else .19,-.11))
    rim=[E(a,.215,.095+.025*math.cos(a),.045+.02*math.sin(a)) for a in an]; b.tint=(1.15,1.15,1.14); b.grid('steel',[[o,o.lerp(r,.55)+en*.012,r] for o,r in zip(outer,rim)],close_u=True,flip=sd>0); b.grid('steel',[[o,o.lerp(r,.55)+en*.012,r] for o,r in zip(outer,rim)],close_u=True,flip=sd<0); b.tube('steel',rim,.013,7,closed=True)
    b.tint=(.02,.02,.02); c=ec-en*.03; b.add('dark',[c]+[r-en*.05 for r in rim],[((0,i+1,(i+1)%28+1)) for i in range(28)]+[((0,(i+1)%28+1,i+1)) for i in range(28)])
b.tint=(.88,.86,.82); cw=[V((4.02+.02*math.cos(y*2),y,1.655-.10*abs(y)**2)) for y in np.linspace(-.52,.52,11)]; b.grid('steel',[[p+V((.02,0,-.03)),p+V((0,0,.02)),p+V((-.05,0,.06))] for p in cw],flip=True)
b.tint=(.7,.68,.66); b.tube('steel',[V((4.55,.42,.52)),V((4.95,.40,.47)),V((5.15,.22,.455)),V((5.20,0,.45)),V((5.15,-.22,.455)),V((4.95,-.40,.47)),V((4.55,-.42,.52))],.017,8); b.box('dark',(4.95,0,.51),(.22,.30,.08))
# ---- cab: narrow pickup cab with a flat screen
g=lambda sd,x,y,z:V((x,sd*y,z)); ws=[(4.05,.50,1.665),(3.79,.33,2.215)]
b.tint=W1; b.grid('glass',[[V((4.05,y*.50,1.665)),V((3.79,y*.33,2.215))] for y in(-1,-.5,0,.5,1)])
RF=[(3.80,.335,2.21,2.245),(3.62,.375,2.32,2.38),(3.42,.40,2.41,2.48),(3.25,.42,2.47,2.56)]; b.tint=(.62,.58,.55); G=[[V((x,y*w,zc+(ze-zc)*abs(y)**2.4)) for y in np.linspace(-1,1,11)] for x,w,ze,zc in RF]; b.grid('paint',G,flip=False); b.tint=(.15,.14,.13); b.grid('paint',[[p-V((0,0,.03)) for p in r] for r in G],flip=True)
for sd in(1,-1):
    b.tint=(.10,.095,.09); a0,a1=g(sd,4.05,.50,1.665),g(sd,3.79,.33,2.215); b.tube('paint',[a0,a1],.026,8); r1=g(sd,3.35,.405,2.435); r2=g(sd,3.12,.655,2.05); sill=[g(sd,3.12,.655,2.05),g(sd,3.45,.665,1.86),g(sd,3.86,.565,1.66),a0]; b.tube('paint',[a1,g(sd,3.6,.37,2.33),r1,r1.lerp(r2,.5)+V((0,sd*.03,0)),r2],.024,8); b.tint=(.8,.8,.79); b.tube('steel',sill,.018,8); b.tint=(.10,.095,.09); b.tube('paint',[g(sd,3.80,.575,1.70),g(sd,3.72,.36,2.24)],.012,6)
    # skin between the window and the collar
    C=[V(p*A(1,sd,1)) for p in col[1]]; cz=lambda z:min(C,key=lambda p:abs(p.z-z) if True else 0); W=[r1,r1.lerp(r2,.5)+V((0,sd*.03,0)),r2]; G=[[w,w.lerp(cz(z),.5)+V((0,sd*.015,0)),cz(z)] for w,z in zip(W,(2.50,2.32,2.02))]; b.tint=(.80,.76,.72); b.grid('rhihead',G,[[(p.x/2.2,p.z/2.2) for p in r] for r in G],flip=sd<0); b.grid('paint',G,flip=sd>0)
    b.tint=(.9,.9,.9); m=g(sd,3.86,.83,1.79); b.box('chrome',m,(.10,.24,.15),Matrix.Rotation(sd*.25,3,'Z'),.045); b.tint=(.5,.5,.5); b.tube('steel',[g(sd,3.78,.60,1.68),g(sd,3.83,.70,1.74),m],.012,6)
    s=g(sd,3.76,.255,2.375); n=V((1,0,-.03)).normalized(); b.tint=(.9,.9,.9); b.lathe('chrome',s,n,[(-.10,0),(-.08,.05),(-.02,.085),(.012,.090),(.014,.080)],24); b.tint=W1; b.lathe('rhilamp',s,n,[(.010,.08),(.026,.05),(.032,0)],20); b.tint=(.4,.4,.4); b.tube('steel',[s-V((.03,0,.08)),g(sd,3.70,.25,2.27)],.015,6)
    b.tint=(.62,.6,.58); b.tube('steel',[g(sd,3.12,.50,2.62),g(sd,3.35,.50,2.60),g(sd,3.60,.42,2.49),g(sd,3.70,.38,2.41)],.020,8)
b.tint=(.6,.58,.56); b.lathe('steel',(3.52,0,2.42),(.35,0,.94),[(0,.24),(.03,.235),(.045,.19),(.06,.19),(.075,.12),(.08,0)],24)
for a in np.linspace(0,2*pi,4,endpoint=False): b.torus('steel',V((3.55+.17*math.cos(a+.8),.17*math.sin(a+.8),2.515-.06*math.cos(a+.8))),(math.sin(a),math.cos(a),0),.035,.008,12,5)
b.tint=(.25,.24,.23); b.box('paint',(3.98,0,1.60),(.25,.95,.10),bev=.03); b.tint=(.16,.05,.04); b.box('leather',(3.12,0,1.62),(.45,1.2,.14),bev=.04); b.box('leather',(2.88,0,1.93),(.12,1.2,.56),bev=.04); b.tint=(.12,.12,.12); b.box('paint',(3.4,0,1.10),(1.0,1.1,.05))
b.tint=(.06,.06,.06); b.torus('rubber',(3.66,.27,1.80),(-.80,0,.60),.19,.014,26,7); b.tube('steel',[V((3.66,.27,1.80)),V((3.92,.27,1.60))],.02,7)
for a in(0,2.1,4.2): c=V((3.66,.27,1.80)); u=V((.60,0,.80)); b.tube('steel',[c,c+(u*math.sin(a)+V((0,1,0))*math.cos(a))*.19],.010,5)
# ---------------------------------------------------------------- horns: perforated plate on a frame of welded strips
def horn(ax,rad,nr,tw,strip,bandz,seed):
    random.seed(seed); C=res(ax,26)[0]; t=np.linspace(0,1,26); R=np.interp(t,np.linspace(0,1,len(rad)),rad); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; Y=A(0,1,0); N_=np.cross(Y,T); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
    pt=lambda i,a,o=0:V(C[i]+(N_[i]*math.cos(a)+Y*math.sin(a))*(R[i]+o)); k=40; b.tint=(1.7,1.62,1.48); b.grid('rhimesh',[[pt(i,2*pi*j/k,-.006 if j%2 else .003) for i in range(26)] for j in range(k)],[[(j/k*9,L[i]*7) for i in range(26)] for j in range(k)],close_u=True)
    for j in range(nr):
        a0=2*pi*j/nr; dr=rr(-.10,.10); st=rr(0,.06); en=1 if j%3==0 else rr(.55,.98); I_=[i for i in range(26) if st<=t[i]<=en]; b.tint=random.choice(((1.5,1.38,1.18),(1.12,.95,.78),(1.45,1.38,1.26),(1.0,.84,.70))); 
        if len(I_)>2: b.tube('rust' if j%3==1 else 'steel',[pt(i,a0+dr*t[i]+tw*t[i],.006+.004*math.sin(i*2.1+j)) for i in I_],[strip*(1-.45*t[i])*(1+.25*math.sin(i*2.7+j)) for i in I_],5)
    for q,w in bandz:
        i0=int(q*25); i1=min(25,max(i0+1,int((q+w)*25))); b.tint=(.90,.89,.86); b.grid('steel',[[pt(i,2*pi*j/k,o) for i,o in [(i0,.004),(i0,.020)]+[(i,.020) for i in range(i0+1,i1)]+[(i1,.020),(i1,.004)]] for j in range(k)],close_u=True)
    return pt,C,T
pt,C,T=horn([(4.80,0,1.36),(4.86,0,1.60),(4.96,0,1.95),(5.08,0,2.28),(5.205,0,2.66)],[.250,.238,.180,.125,.066],20,.25,.009,[(0,.10),(.50,.03)],3)
for a in(-pi/2,pi/2,0): n=V(np.cross(A(0,1,0),T[1]))*math.cos(a)+V((0,1,0))*math.sin(a); p=pt(1,a,.02); b.tint=(.8,.8,.8); b.lathe('steel',p,n,[(0,.045),(.008,.045),(.01,.03),(.028,.028),(.03,0)],6)
b.tint=(.85,.85,.83); b.tube('steel',[pt(0,x,.028) for x in np.linspace(0,2*pi,30,endpoint=False)],.020,7,closed=True)
top=V(C[-1]); d=V(T[-1]); b.tint=(.75,.74,.72); b.lathe('steel',top,d,[(-.01,.07),(.0,.085),(.03,.085),(.035,.04),(.10,.035),(.11,.05),(.16,.05),(.165,.025),(.14,.0)],18); b.tube('steel',[top+d*.06+V((-.04,0,0)),top+d*.14+V((-.045,0,0)),top+d*.21+V((-.025,0,0)),top+d*.24],[.015,.025,.036,.012],8); empty('fire_H',top+d*.20)
horn([(4.36,0,1.50),(4.40,0,1.66),(4.48,0,1.84),(4.58,0,2.02)],[.180,.165,.095,.012],13,.1,.007,[(0,.14)],7)
# ---------------------------------------------------------------- chassis
for s in(1,-1):
    b.tint=(.10,.09,.085); b.box('paint',(-.05,s*.42,.92),(5.0,.07,.17)); 
    for x in(1.67,-1.67): # leaf springs, shackles
        for k in range(4): b.tint=(.16,.13,.11); b.tube('steel',[V((x-.55+.10*k,s*.50,.80-.02*k)),V((x,s*.50,.66-.02*k)),V((x+.55-.10*k,s*.50,.80-.02*k))],.014,5)
        b.tint=(.35,.33,.31); b.tube('steel',[V((x+.10,s*.62,.60)),V((x+.02,s*.52,1.15))],.030,8)
    for x in(-2.2,-1.1,-.1,.9,1.5): b.tint=(.10,.09,.085); b.box('paint',(x,s*.72,1.11),(.06,.72,.07)); b.box('paint',(x,s*.42,1.06),(.07,.07,.20))
    # fenders: half drums with a rounded outer face
    for x in(1.67,-1.67):
        F=[(.70,.565),(.98,.565),(1.10,.555),(1.19,.50),(1.235,.38),(1.25,.20),(1.252,0)]; F=res(F,14)[0]; G=[[V((x+math.cos(a)*r,s*y,.52+math.sin(a)*r)) for y,r in F] for a in np.linspace(-.03,pi+.03,26)]; b.tint=(.80,.80,.82) if x>0 else (.66,.64,.62); b.grid('steel',G,[[(p.x*.8,p.z*.8+p.y) for p in r] for r in G],flip=s>0); b.tint=(.25,.24,.23); b.grid('paint',[[V((p.x*.985+x*.015,p.y-s*.012,p.z-.012)) for p in r] for r in G],flip=s<0)
        b.tint=(.55,.53,.5); b.tube('steel',[V((x+math.cos(a)*.572,s*1.02,.52+math.sin(a)*.572)) for a in np.linspace(0,pi,22)],.012,6); b.tube('steel',[g_[0] for g_ in G],.010,6); b.tint=(.2,.19,.18); b.tube('steel',[V((x,s*.80,1.08)),V((x,s*.80,1.22))],.022,6)
for x in(1.67,-1.67): b.tint=(.20,.17,.15); b.tube('steel',[V((x,-.80,.49)),V((x,.80,.49))],.048,10); b.lathe('steel',(x,.12,.49),(1,0,0),[(-.20,0),(-.18,.11),(0,.17),(.14,.13),(.17,0)],16)
b.tint=(.55,.53,.5); b.tube('steel',[V((1.92,-.66,.52)),V((1.92,.66,.52))],.028,8); b.lathe('steel',(1.92,.1,.52),(0,1,0),[(-.25,0),(-.25,.045),(.25,.045),(.25,0)],12)
b.tint=(.22,.2,.18); b.tube('steel',[V((1.5,.12,.55)),V((.3,0,.80))],.035,8); b.tube('steel',[V((-1.5,.12,.55)),V((.2,0,.80))],.035,8); b.box('paint',(.35,0,.82),(.7,.42,.36),bev=.05); b.box('paint',(1.7,0,1.02),(.8,.55,.5),bev=.05)
b.tint=(.62,.26,.16); b.lathe('rust',(-.72,.08,.80),(0,1,0),[(-.52,0),(-.51,.14),(-.46,.21),(.46,.21),(.51,.14),(.52,0)],24)
b.tint=W1; b.box('redp',(-.28,.80,.97),(.42,.34,.34),bev=.04); b.tint=(.06,.06,.06); b.box('dark',(-.28,.98,.97),(.30,.02,.22)); b.tint=(.55,.5,.44); b.box('steel',(.52,.78,.99),(.55,.03,.34)); b.box('wood',(.0,-.86,.98),(1.35,.04,.28))
b.tint=(.30,.29,.28); b.box('paint',(-2.62,0,.86),(.10,1.9,.12)); 
for s in(1,-1): b.tint=(.6,.6,.6); b.tube('steel',[V((-2.4,s*.75,.72)),V((-2.82,s*.78,.70))],.035,10); b.tint=W1; b.lathe('red',(-2.675,s*.80,.92),(-1,0,0),[(0,.05),(.02,.045),(.03,0)],14)
b.make('body')
# ---------------------------------------------------------------- soft light under the lids (the makers list LED lights; no night photo found, so only a plain warm strip)
q=B2(); q.tint=W1
for sd in(1,-1): q.tube('rhiled',[V((x,sd*.30,ridge(x)-.02)) for x in np.linspace(-1.1,1.3,8)],.012,6)
q.make('leds')
for n_,x,s in(('FL',1.67,1),('FR',1.67,-1),('RL',-1.67,1),('RR',-1.67,-1)):
    R,W=.49,.36; e=empty('wheel_'+n_,(x,s*.92,R)); w=B2(); a=(0,s,0); h=W/2; w.tint=(1.6,1.5,1.4)
    w.lathe('rubber',(0,0,0),a,[(-h*.8,R*.55),(-h,R*.66),(-h*1.03,R*.80),(-h*.95,R*.92),(-h*.8,R*.957),(h*.8,R*.957),(h*.95,R*.92),(h*1.03,R*.80),(h,R*.66),(h*.8,R*.55)],40); nl=26
    for i in range(nl): # big mud tyre lugs
        for q_ in(-1,1):
            t=2*pi*(i+(.5 if q_>0 else 0))/nl; ro=Matrix.Rotation(-t,3,'Y'); w.box('rubber',(math.cos(t)*R*.965,q_*W*.33,math.sin(t)*R*.965),(.040,W*.34,.070),ro@Matrix.Rotation(q_*.35,3,'X'),.008); w.box('rubber',(math.cos(t+.08)*R*.965,q_*W*.09,math.sin(t+.08)*R*.965),(.036,W*.20,.048),ro@Matrix.Rotation(-q_*.5,3,'X'),.008); w.box('rubber',(math.cos(t)*R*.90,q_*W*.505,math.sin(t)*R*.90),(.06,.022,.045),ro,.006)
    w.tint=(.12,.115,.11); w.lathe('paint',(0,0,0),a,[(h*.80,R*.56),(h*.72,R*.53),(h*.25,R*.49),(h*.15,R*.36),(h*.35,R*.25),(h*.40,R*.15),(h*.80,R*.13),(h*.85,R*.05),(h*.85,0)],28)
    for i in range(8): t=i*pi/4; w.tint=(.6,.6,.6); w.rivet('steel',(math.cos(t)*R*.2,s*h*.40,math.sin(t)*R*.2),a,.014)
    w.make('wheel_'+n_,parent=e)
empty('steer',(3.66,.27,1.80)); t={}
for o in sc.objects:
    if o.type=='MESH': o.data.calc_loop_triangles(); k=o.data.materials[0].name; t[k]=t.get(k,0)+len(o.data.loop_triangles)

for o in sc.objects:
    if o.type=='MESH' and o.data.materials[0].name in('rhihead','rhihide'):
        q={}
        for p in o.data.polygons:
            c=p.center; n=p.normal; k=('R' if c.y<0 else 'L',round(c.x)); out=n.y*c.y+n.z*(c.z-(1.1 if c.x>3 else 1.9)); q.setdefault(k,[0,0])[int(out>0)]+=1
        print('TRIS ORI',o.name,{k:v for k,v in sorted(q.items())})
print('TRIS',sum(t.values()),t); bpy.ops.wm.save_as_mainfile(filepath='out/rhino_raw.blend')
