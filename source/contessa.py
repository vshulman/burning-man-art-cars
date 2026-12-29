# La Contessa, 2002 to 2003 look with the holed sails. +x forward, +y port, metres
from vic import *
random.seed(21); b=B2()
M['sail']=mat('sail',tex='sail_c.png',rough=.95,alpha=True)
OAK=(.72,.58,.42); NAVY=(.085,.10,.125); RED=(.26,.055,.04); GOLD=(.62,.48,.20); IRON=(.10,.09,.085); ROPE=(.52,.44,.33); PALE=(.72,.66,.50)
XB,XS=5.35,-5.35; ZW=2.70 # ZW: height of the waist, where the upper stern steps out over the lower one (photo 18)
def lerpt(x,T):
    for (a,p),(c,q) in zip(T,T[1:]):
        if x<=c: return p+(q-p)*sm(a,c,x)
    return T[-1][1]
gun=lambda x: lerpt(x,[(XS,5.30),(-4.0,4.85),(-2.4,4.12),(-1.2,3.88),(1.6,3.90),(2.3,4.25),(3.2,4.42),(XB,4.62)])
MID=[(.10,1.60),(.6,2.02),(1.3,2.32),(2.0,2.36),(2.8,2.18),(3.6,1.98),(5.3,1.90)]; STN=[(.10,1.62),(.7,1.98),(1.25,2.08),(1.8,2.02),(2.3,1.80),(2.60,1.50),(ZW,1.60),(3.4,1.46),(4.4,1.29),(5.3,1.14)]
def hw(x,z):
    m,s=lerpt(z,MID),lerpt(z,STN); t=sm(XS,-1.4,x); w=s+(m-s)*t
    if x>1.6: u=min(1,(x-1.6)/(XB-1.6)); w*=max(0,1-u**2.7)**.52*(1-.10*u*(1-min(z,4)/4))
    return w
def pt(x,v,sd,o=0):
    z=.10+(gun(x)-.10)*v; w=hw(x,z); rk=sm(2.5,XB,x)*(.10+.62*min(1,z/4.0)**1.3-.45*(1-min(1,z/1.0)))
    e=.02; n=V((-(hw(min(XB,x+e),z)-hw(x-e,z))/(min(XB,x+e)-x+e),1,-(hw(x,z+e)-hw(x,z-e))/(2*e)*1)); n.normalize(); 
    p=V((x+rk,w,z))+n*o; return V((p.x,p.y*sd,p.z))
xs=list(np.linspace(XS,1.6,22))+[1.6+(XB-1.6)*(1-(1-t)**1.9) for t in np.linspace(0,1,19)[1:]]
NS=30
for sd in(-1,1):
    for i in range(NS):
        v0,v1=i/NS,(i+1)/NS; band_=v0>.775 ; k=0
        while k<len(xs)-1:
            n=min(len(xs)-1-k,random.randint(3,6)) if k else random.randint(1,5); sh=rr(.62,1.12); g=rr(0,.12); o=rr(.0,.013); band_=v0>.775-.10*(1-sm(-4.2,-2.6,xs[k])); 
            col=NAVY if band_ else OAK; wear=(rr(.85,1.25) if band_ else sh)
            if not band_ and rr(0,1)<.10: col=(.42,.36,.30)
            b.tint=tuple(c*wear+(0 if band_ else (g-.04)*(.5)) for c in col); u=rr(0,5); G=[]
            for q in range(k,k+n+1): G.append([pt(xs[q],v0+.001,sd,o+.012),pt(xs[q],v1-.002,sd,o+.002)])
            UV=[[(xs[q]*.45+u,i*.17),(xs[q]*.45+u,i*.17+.14)] for q in range(k,k+n+1)]
            b.grid('wood' if not band_ else 'paint',G,UV,flip=sd<0,smooth=False); b.tint=(.05,.035,.025); b.grid('dark',[[pt(xs[q],v0+.001,sd,o+.012),pt(xs[q],v0-.003,sd,-.01)] for q in range(k,k+n+1)],flip=sd>0,smooth=False)
            b.add('dark',[pt(xs[k],v0,sd,o+.013),pt(xs[k]+.012,v0,sd,o+.013),pt(xs[k]+.012,v1,sd,o+.005),pt(xs[k],v1,sd,o+.005)],[(0,1,2,3),(3,2,1,0)],smooth=False); k+=n
    # inside of the bulwark, wales and cap rail
    b.tint=(.30,.22,.15); b.grid('wood',[[pt(x,.70,sd,-.05),pt(x,1,sd,-.05)] for x in xs],flip=sd>0,smooth=False)
    for v,r,c in((1.0,.045,(.10,.085,.08)),): b.tint=c; b.tube('wood' if v<.7 else 'paint',[pt(x,v,sd,.02) for x in xs],r,7)
    # carved scroll painted along the dark band
    b.tint=PALE
    for x in np.arange(-.6,3.4,.44):
        c=pt(x,.885,sd,.022); t=(pt(x+.05,.885,sd,.022)-pt(x-.05,.885,sd,.022)).normalized(); u=(pt(x,.93,sd,.022)-pt(x,.84,sd,.022)).normalized(); s=1 if int(round(x/.44))%2 else -1
        scroll(b,c+t*.08,t,u*s,.12,'paint',.013,1.5); scroll(b,c-t*.10,-t,u*s,.085,'paint',.011,1.3)
    # gun ports aft with lids
    for x in(-3.05,-3.95):
        c=pt(x,.735,sd,.03); t=(pt(x+.05,.735,sd)-pt(x-.05,.735,sd)).normalized(); u=(pt(x,.78,sd)-pt(x,.69,sd)).normalized(); n=t.cross(u); R=Matrix((t,n,u)).transposed(); b.tint=PALE; b.box('paint',c,(.44,.05,.36),R); b.tint=(1,1,1); b.box('dark',c+n*sd*-.0+(n if n.y*sd>0 else -n)*.03,(.30,.02,.22),R,.004); m_=(n if n.y*sd>0 else -n); m_=(m_+V((0,0,-.10))).normalized(); b.tint=(.42,.39,.36); b.lathe('steel',c+m_*.02,m_,[(-.02,.085),(.20,.085),(.21,.105),(.29,.105),(.295,.066),(.06,.06),(.05,0)],16); b.tint=(1,1,1)
# stern, after photos 18 and 02: lower face with a cut-out for the door, upper face stepping out over it at the waist
XU=XS-.26; b.tint=(1,1,1); zs=sorted({*np.linspace(.10,ZW,19),*np.linspace(ZW,5.30,19)}); DY0,DY1,DZ0,DZ1=-.44,.44,.62,2.0
for i in range(len(zs)-1):
    z0,z1=zs[i],zs[i+1]; up=z0>=ZW-1e-6; xf=XU if up else XS; w0,w1=hw(XS,z0+.001)+.012,hw(XS,z1-.001)+.012; e=max(w0,w1); a=-e; ed=lambda y,w_:max(-w_,min(w_,y))
    while a<e-.02:
        c=min(e,a+rr(1.1,2.6)); k=rr(.62,1.10); g=rr(0,.09); lowk=1-sm(.1,1.5,z0); col=(.255,.168,.118); b.tint=tuple(q*k+g*.35+lowk*q2 for q,q2 in zip(col,(.05,.055,.055))); o=rr(0,.014); x=xf-.02-o
        P_=[(a,c)]
        if not up and z1>.10 and z0<DZ1-.02: P_=[(a,min(c,DY0)),(max(a,DY1),c)] # door and the open gap under it
        for a_,c_ in P_:
            if c_-a_<.02: continue
            b.add('wood',[(x,ed(a_+.004,w0),z0+.004),(x,ed(c_-.004,w0),z0+.004),(x+.008,ed(c_-.004,w1),z1-.002),(x+.008,ed(a_+.004,w1),z1-.002)],[(3,2,1,0)],[(a*.5+i,i*.15),(c*.5+i,i*.15),(c*.5+i,i*.15+.13),(a*.5+i,i*.15+.13)],smooth=False)
        a=c
b.tint=(.05,.035,.03)
for lo,hi,xf in((.10,ZW,XS+.005),(ZW,5.30,XU+.005)): # dark sheet behind the planks, leaving the doorway open
    q=[z for z in zs if lo-1e-6<=z<=hi+1e-6]
    for z0,z1 in zip(q,q[1:]):
        for y0_,y1_ in (((-9,DY0),(DY1,9)) if xf>XU+.1 and z0<DZ1-.02 else ((-9,9),)): b.add('dark',[(xf,max(-hw(XS,z0),y0_),z0),(xf,min(hw(XS,z0),y1_),z0),(xf,min(hw(XS,z1),y1_),z1),(xf,max(-hw(XS,z1),y0_),z1)],[(3,2,1,0)],smooth=False)
for s in(-1,1): # cheeks and underside of the overhang
    q=[z for z in zs if z>=ZW-1e-6]
    for z0,z1 in zip(q,q[1:]):
        k=rr(.6,1.1); band=z0>.10+5.2*.675; b.tint=tuple(c*k for c in(NAVY if band else (.40,.27,.18))); v=[(XU-.015,s*(hw(XS,z0)+.012),z0+.003),(XS+.02,s*(hw(XS,z0)+.012),z0+.003),(XS+.02,s*(hw(XS,z1)+.012),z1),(XU-.015,s*(hw(XS,z1)+.012),z1)]; b.add('paint' if band else 'wood',v,[(3,2,1,0) if s>0 else (0,1,2,3)],[(p[0]*.45,z0*1.2+(p[2]-z0)) for p in v],smooth=False)
wz=hw(XS,ZW)+.012; b.tint=(.10,.07,.05); b.add('wood',[(XU-.015,-wz,ZW),(XU-.015,wz,ZW),(XS+.05,wz,ZW),(XS+.05,-wz,ZW)],[(0,3,2,1)],smooth=False)
w0=hw(XS,5.3)+.012; b.tint=(.16,.11,.08); b.box('wood',((XU+XS)/2,0,5.31),(.34,2*w0+.02,.05),bev=.01)
# doorway: dark inside, left leaf shut, right leaf ajar, plank step under it
b.tint=(.02,.016,.013); b.box('dark',(XS+.62,0,1.31),(.03,1.0,1.5),bev=.002); 
for y in(DY0-.01,DY1+.01): b.box('dark',(XS+.31,y,1.05),(.62,.02,1.95),bev=.002)
b.box('dark',(XS+.31,0,2.03),(.62,.92,.03),bev=.002); b.box('dark',(XS+.31,0,.60),(.62,.92,.03),bev=.002)
def leaf(hy,dirn,ang): # hinge at y=hy, leaf runs in y direction dirn, swung open by ang about the hinge
    R=Matrix.Rotation(ang,3,'Z'); W_=.425
    def at(a,z,o): return V((XS-.03,hy,z))+R@V((-o,dirn*a,0))
    for i in range(3): k=rr(.7,1.15); b.tint=(.30*k,.19*k,.125*k); b.box('wood',at((i+.5)*W_/3,1.31,0),(.035,W_/3-.006,1.34),R,.004)
    b.tint=(.24,.15,.10)
    for z in(.76,1.31,1.86): b.box('wood',at(W_/2,z,.026),(.02,W_-.02,.10),R,.004)
    b.tint=IRON
    for z in(.86,1.76): b.box('steel',at(.13,z,.040),(.012,.25,.035),R,.003)
b.tint=(.20,.13,.09); b.box('wood',(XS-.03,0,2.03),(.05,.96,.11),bev=.006); leaf(DY1,-1,0); leaf(DY0,1,-1.05)
b.tint=(.34,.26,.19)
for i in range(2): b.box('wood',(XS-.10-.17*i,.03,.55),(.15,.98,.045),bev=.006)
for y in(-.38,.42): b.box('wood',(XS-.08,y,.47),(.34,.05,.10),bev=.006)
b.tint=(.40,.32,.24); b.box('wood',(XS-.02,0,.60),(.08,.94,.05),bev=.006)
# carved name board: weathered silver-grey frame, dark field, LA CONTESSA
NX=XU-.05; NZ=3.42; SIL=(.36,.335,.30); b.tint=(.10,.075,.06); b.box('wood',(NX,0,NZ),(.05,1.42,.46),bev=.01); b.tint=SIL
for z in(-.17,.17): b.box('paint',(NX-.03,0,NZ+z),(.03,1.36,.022),bev=.006)
Y_=V((0,1,0))
for z,s_ in((.245,1),(-.245,-1)):
    for i in range(9): y=-.60+i*.15; h_=.055+.030*math.cos((i-4)/4*pi/2); scroll(b,V((NX-.03,y,NZ+z*(.93+.0*i))),Y_*(1 if i%2 else -1),Z_*s_,h_,'paint',.013,1.4)
    b.tube('paint',[V((NX-.02,-.70+1.40*t,NZ+z*1.0+s_*.055*math.sin(pi*t))) for t in np.linspace(0,1,13)],.018,6)
for s_ in(-1,1): scroll(b,V((NX-.03,s_*.735,NZ+.10)),Y_*s_,Z_,.10,'paint',.018,1.5); scroll(b,V((NX-.03,s_*.735,NZ-.10)),Y_*s_,-Z_,.10,'paint',.018,1.5); b.tint=(.36,.19,.15); b.tube('paint',[(NX-.03,s_*.71,NZ+.27),(NX-.04,s_*.78,NZ),(NX-.03,s_*.71,NZ-.27)],.022,6); b.tint=SIL
v_,p_=text('LA CONTESSA',.215,.012); b.tint=(.40,.37,.32); b.add('paint',[(NX-.028-q[2],-q[0]*.93,NZ+q[1]) for q in v_],p_,smooth=False)
# boom over the name board, its ropes run down to the lower stern
BT=V((XU-.95,-.12,4.62)); BB=V((XU,.12,4.02)); b.tint=(.34,.26,.20); b.tube('wood',[BB,BT],[.055,.040],9); b.tint=(.46,.42,.36); b.lathe('cloth',BT,(BT-BB),[(-.10,.05),(-.08,.062),(.02,.06),(.04,.03)],9)
b.tint=(1,1,1); STERN_ROPES=[(BT,V((XS-.10,1.28,1.12))),(BT,V((XS-.06,-.92,1.55)))]
# decks
def deck(x0,x1,z,o=.10):
    n=28; X=np.linspace(x0,x1,9); m=max(hw(x,z) for x in X)
    for i in range(n):
        y0,y1=-m+2*m*i/n,-m+2*m*(i+1)/n; k=rr(.7,1.1); b.tint=(.50*k,.38*k,.26*k); u=rr(0,3)
        for a,c in zip(X,X[1:]):
            wa,wc=hw(a,z)-o*0,hw(c,z)-o*0; cl=lambda y,w_:max(-w_,min(w_,y)); q=[(a,cl(y0+.004,wa),z),(c,cl(y0+.004,wc),z),(c,cl(y1-.004,wc),z),(a,cl(y1-.004,wa),z)]
            if abs(q[0][1]-q[3][1])+abs(q[1][1]-q[2][1])>.01: b.add('wood',q,[(0,1,2,3)],[(a*.45+u,i*.14),(c*.45+u,i*.14),(c*.45+u,i*.14+.12),(a*.45+u,i*.14+.12)],smooth=False)
deck(-3.4,2.3,3.30); deck(2.3,5.2,3.95); deck(XS,-3.4,4.25); b.tint=(.30,.20,.14); b.box('wood',(2.3,0,3.62),(.06,3.7,.68)); b.box('wood',(-3.4,0,3.76),(.06,3.0,.98)); 
for i in range(4): b.box('wood',(-3.2+i*.18,.9,4.05-i*.2),(.22,.7,.04)); b.box('wood',(2.15-i*.18,-.9,3.75-i*.16),(.22,.7,.04))
b.tint=(.32,.22,.15); b.box('wood',(-.2,0,3.48),(1.5,1.2,.34),bev=.02); 
for i in range(6): b.box('wood',(-.8+i*.24,0,3.66),(.06,1.1,.03))
# balustrades
def balus(P,h=.55,step=.24):
    b.tint=(.24,.10,.07); P=[V(p) for p in P]; b.tube('paint',[p+Z_*h for p in P],.05,7); L=0
    for p,q in zip(P,P[1:]):
        n=max(1,round((q-p).length/step))
        for i in range(n): c=p.lerp(q,(i+.5)/n); b.tint=(.24,.10,.07); b.lathe('paint',c,(0,0,1),[(0,.045),(.06,.045),(.09,.025),(.20,.05),(.30,.025),(h-.10,.022),(h-.06,.042),(h,.042)],8)
    b.tint=(1,1,1)
fc=[pt(x,1,1,-.05)+Z_*.03 for x in np.linspace(2.35,5.25,9)]; balus(fc+[V((p.x,-p.y,p.z)) for p in fc[::-1]]); balus([V((2.35,-1.8,4.28)),V((2.35,1.8,4.28))])
for sd in(-1,1): balus([pt(x,1,sd,-.04)+Z_*.03 for x in np.linspace(-3.6,-1.0,7)],.50)
# ---------- masts, yards, sails, rigging
IR2=(.10,.09,.085)
def rope(p,q,r=.012,sag=0):
    p,q=V(p),V(q); b.tint=ROPE; b.tube('cloth',[p.lerp(q,t)-Z_*sag*4*t*(1-t) for t in (np.linspace(0,1,7) if sag else (0,1))],r,4,cap=False)
for p,q in STERN_ROPES: rope(p,q,.014); b.tint=IR2; b.lathe('steel',q,(-1,0,0),[(-.06,.03),(.0,.05),(.03,.05),(.04,0)],8)
def yard(x,z,L,r=.075,yaw=0):
    d=V((math.sin(yaw),math.cos(yaw),0)); c=V((x+.22,0,z)); b.tint=(.42,.30,.20); b.tube('wood',[c-d*L,c-d*L*.5,c,c+d*L*.5,c+d*L],[r*.55,r*.9,r,r*.9,r*.55],8)
    b.tint=ROPE; b.torus('cloth',c-V((.1,0,0)),(0,0,1),.17,.02,14,5); 
    for i in range(11): b.torus('cloth',c+d*L*(i-5)/5.4,d,r*.95,.013,8,4)
    return c,d
def sail(x,zt,zb,L0,L1,q,yaw,belly=.42):
    c,d=yard(x,zt,L0+.18,yaw=yaw); f=V((d.y,-d.x,0)); nu,nv=22,18; P=[];UV=[]; j,i_=divmod(q,2)
    for i in range(nu+1):
        u=i/nu; r=[];t=[]
        for k in range(nv+1):
            v=k/nv; L=L0+(L1-L0)*v; bl=belly*math.sin(pi*min(1,v*.92+.04))*(1-(2*u-1)**2*.75)+.05*math.sin(u*17+v*5)*v; r.append(c+d*(2*u-1)*L+f*(.04+bl)+Z_*(-(zt-zb)*v-.07)); t.append(((u*.984+.008+i_)/2,1-(v*.984+.008+j)/2))
        P.append(r);UV.append(t)
    b.tint=(1,1,1); b.grid('sail',P,UV); 
    for s in(0,-1): rope(P[s][-1],V((x,(1.9 if s else -1.9),4.0 if x>1 else 4.1)),.012,.05)
    for s in(-1,1): rope(c+d*L0*s,V((x,0,zt+1.2)),.011)
FM,MM=2.75,-1.55
def mast(x,z0,H,top): 
    b.tint=(.52,.37,.24); b.tube('wood',[(x,0,z0),(x-.02,0,z0+3),(x-.05,0,H)],[.19,.165,.12],14); b.tint=(.60,.55,.46); b.tube('wood',[(x-.05,0,H-.5),(x-.08,0,top)],[.055,.025],8)
    for z in np.arange(z0+.6,H,.95): b.tint=ROPE if int(z*3)%2 else IRON; b.torus('cloth',(x-.02,0,z),(0,0,1),.17,.03,14,6)
    b.tint=(.45,.33,.2); b.lathe('wood',(x-.08,0,top),(0,0,1),[(-.02,.02),(.0,.06),(.05,.06),(.08,0)],10)
mast(FM,3.9,10.3,13.6); mast(MM,3.3,11.9,15.6)
sail(FM,7.0,4.95,1.95,1.80,0,.12); sail(FM,10.0,7.5,1.05,1.55,1,.12,.34); sail(MM,7.75,5.1,2.25,2.05,2,.08); sail(MM,11.3,9.35,1.15,1.45,3,.08,.30); yard(MM,13.7,.62,.045); yard(FM,12.0,.55,.04)
# crow's nest barrel and the fore platform
def barrel(x,z,r0,r1,h):
    for i in range(20):
        a0,a1=2*pi*i/20+.012,2*pi*(i+1)/20-.012; k=rr(.7,1.1); b.tint=(.52*k,.35*k,.21*k); q=[(math.cos(a)*r,math.sin(a)*r) for r in(r0,r1) for a in(a0,a1)]; v=[V((x+q[0][0],q[0][1],z)),V((x+q[1][0],q[1][1],z)),V((x+q[3][0],q[3][1],z+h)),V((x+q[2][0],q[2][1],z+h))]
        b.add('wood',v,[(0,1,2,3),(3,2,1,0)],[(i*.13,0),(i*.13+.12,0),(i*.13+.12,h*.6),(i*.13,h*.6)],smooth=False)
    b.tint=IRON
    for t in(.12,.85): b.torus('steel',(x,0,z+h*t),(0,0,1),r0+(r1-r0)*t+.012,.02,26,5)
    b.tint=(.4,.28,.18); b.lathe('wood',(x,0,z),(0,0,1),[(-.03,0),(-.03,r0),(.02,r0),(.02,0)],20)
barrel(MM-.02,8.35,.50,.66,.72); b.tint=(.45,.32,.21); b.lathe('wood',(FM-.02,0,7.25),(0,0,1),[(-.05,.1),(-.05,.62),(.0,.66),(.0,.1)],22); b.tint=IRON
for i in range(8): t=i*pi/4; b.tube('steel',[(FM-.02+.6*math.cos(t),.6*math.sin(t),7.2),(FM-.02+.15*math.cos(t),.15*math.sin(t),6.75)],.018,5); t=i*pi/4; b.tube('steel',[(MM-.02+.48*math.cos(t),.48*math.sin(t),8.33),(MM-.02+.16*math.cos(t),.16*math.sin(t),7.85)],.018,5)
# shrouds with ratlines
for x,zt in((FM,7.2),(MM,8.3)):
    for s in(-1,1):
        F=[pt(x+dx,.99,s,.08) for dx in(-.75,-.30,.15,.55)]; T_=V((x-.02,s*.14,zt)); 
        for f in F: rope(f,T_,.014); b.tint=IRON; b.lathe('wood',f+Z_*.04,(0,0,1),[(0,.0),(.0,.05),(.09,.05),(.09,0)],8)
        for k in range(1,14): t=k/15; b.tint=ROPE; b.tube('cloth',[f.lerp(T_,t) for f in F],.008,3,cap=False)
        rope(pt(x-1.1,.99,s,.05),(x-.06,0,zt+3.0),.011); rope(T_+V((0,s*.45,.05)),(x-.06,0,zt+2.9),.010)
tip=V((8.95,0,5.35)); rope(tip,(FM,0,7.2),.014); rope(tip,(FM-.05,0,10.2),.013); rope((FM-.05,0,10.2),(MM-.03,0,8.9),.012,.1); rope((FM-.05,0,10.1),(MM-.05,0,11.8),.011,.05); rope((MM-.05,0,11.8),(XU,.9,5.3),.012); rope((MM-.05,0,11.8),(XU,-.9,5.3),.012); rope((MM,0,8.2),BT,.013)
# flags
for x,z,s in((FM-.08,13.45,.9),(MM-.08,15.45,1.15)):
    for q,(c,v0,v1) in enumerate((((.05,.06,.10),0,.42),((.42,.05,.05),.42,.58),((.05,.06,.10),.58,1))):
        b.tint=c; b.grid('cloth',[[V((x-.02-u*1.5*s,.16*math.sin(u*6+v)*u,z-(v*.62*(1-.45*u)+.22*u+.55*u*u)*s-.12*s*abs(v-.5)*0)) for v in np.linspace(v0,v1,3)] for u in np.linspace(0,1,14)])
# ---------- bowsprit, beakhead, figurehead
b.tint=(.55,.40,.25); b.tube('wood',[(3.6,0,4.32),(6,0,4.78),tip],[.17,.15,.085],12); b.tint=ROPE
for t in(.1,.35,.6,.9): c=V((3.6,0,4.32)).lerp(tip,.3+.65*t); [b.torus('cloth',c+V((k*.035,0,k*.007)),(1,0,.2),.14-.05*t,.02,12,5) for k in range(4)]
BK=[(5.55,1.9),(6.15,2.25),(6.65,2.75),(6.98,3.35)]; BT=[(5.70,2.75),(6.05,2.95),(6.45,3.25),(6.80,3.62)]; b.tint=(.24,.06,.045)
G0=[]; 
for (x0,z0),(x1,z1) in zip([tuple(p) for p in cat(BK,5)],[tuple(p) for p in cat(BT,5)]): t=(x0-5.55)/1.43; wd=.42*(1-t)**1.1+.07; G0.append([V((x0,wd*.6,z0)),V((x1,wd,z1)),V((x1,-wd,z1)),V((x0,-wd*.6,z0))])
b.grid('paint',G0,close_v=True,flip=True,smooth=False); b.grid('paint',G0,close_v=True,smooth=False)
for s in(-1,1):
    b.tint=(.35,.24,.15)
    for k in(0,1): b.tube('wood',[g[(k if s>0 else 3-k)]+V((0,s*.02,0)) for g in G0],.04,6)
    # gilded head rail: a flat band dipping from the figurehead and sweeping back up to the forecastle
    C=[V(c) for c in cat([(6.62,s*.10,4.72),(6.52,s*.22,4.30),(6.28,s*.45,3.70),(5.90,s*.95,3.30),(5.30,s*1.42,3.22),(4.70,s*1.86,3.45),(4.30,s*2.08,3.95),(4.22,s*2.12,4.45)],7)]; b.tint=GOLD; G=[]
    for i,c in enumerate(C): t=(C[min(i+1,len(C)-1)]-C[max(i-1,0)]).normalized(); o=V((.35,s,0)).normalized(); u=t.cross(o).normalized(); u=u if u.z>0 or abs(u.z)<.3 and u.x<0 else -u; h=.11+.05*math.sin(pi*i/len(C)); G.append([c+u*h+o*.03,c-u*h+o*.03,c-u*h-o*.03,c+u*h-o*.03])
    for i in range(1,len(G)):
        if (G[i][0]-G[i][1]).dot(G[i-1][0]-G[i-1][1])<0: G[i]=[G[i][1],G[i][0],G[i][3],G[i][2]]
    b.grid('brass',G,close_v=True,smooth=False); b.grid('brass',G,close_v=True,flip=True,smooth=False)
    for t in(.25,.6): c=C[int(len(C)*t)]; b.tint=(.4,.28,.17); b.tube('wood',[c-Z_*.05,(c.x-.25,c.y*.75,2.8)],.05,6)
    b.tint=PALE; c=V((5.95,s*.52,2.72)); scroll(b,c,V((.8,-.25*s,.35)).normalized(),V((-.3,0,.9)).normalized(),.26,'paint',.02,1.6); scroll(b,c+V((.42,-.16*s,.30)),V((.8,-.2*s,.4)).normalized(),V((.3,0,-.9)).normalized(),.17,'paint',.016,1.5)
def limb(P,r,m='paint',n=12): b.tube(m,[V(c) for c in cat(P,5)],[float(q[0]) for q in cat([(k,0) for k in r],5)],n)
SK=(.86,.76,.58); b.tint=SK # figurehead: a carved woman leaning forward, one arm raised to the lantern
limb([(6.82,0,3.52),(6.93,0,3.72),(6.98,0,3.92),(7.03,0,4.10)],[.16,.135,.175,.10]); limb([(7.03,0,4.08),(7.07,0,4.22)],[.055,.05]); b.lathe('paint',(7.09,0,4.20),(.12,0,1),[(-.02,.02),(.02,.07),(.09,.098),(.17,.10),(.23,.07),(.26,0)],16)
b.lathe('paint',(7.17,0,4.29),(1,0,0),[(0,.03),(.02,.018),(.03,0)],8)
for s in(-1,1): b.lathe('paint',(7.08,s*.07,3.95),(1,0,-.1),[(0,.075),(.05,.06),(.08,.0)],12); limb([(7.0,s*.13,4.08),(6.98,s*.19,4.04)],[.06,.055])
limb([(6.98,.19,4.04),(7.06,.26,4.28),(7.16,.24,4.52),(7.22,.20,4.62)],[.055,.045,.035,.04]); limb([(6.98,-.19,4.04),(6.95,-.30,3.80),(7.05,-.20,3.62)],[.055,.045,.035])
b.tint=(.40,.24,.13); limb([(7.03,0,4.42),(6.94,0,4.38),(6.86,0,4.18),(6.82,0,3.92)],[.09,.12,.11,.03])
b.tint=(.62,.60,.52); G=[]
for i in range(15):
    t=i/14; c=V((6.86-.42*t**1.4+.10*math.sin(pi*t),0,3.68-1.10*t)); r=.17+.20*t**.8; G.append([c+V((math.cos(a)*r*(1+.16*t*math.sin(a*9+t*3))*.85,math.sin(a)*r*(1+.16*t*math.sin(a*9+t*3)),.05*t*math.sin(a*5))) for a in np.linspace(0,2*pi,41)[:-1]])
b.grid('paint',G,close_v=True); b.tint=SK; limb([(6.55,.08,2.68),(6.62,.09,2.52),(6.72,.09,2.46)],[.05,.04,.03]); limb([(6.5,-.07,2.7),(6.56,-.08,2.56),(6.66,-.08,2.50)],[.05,.04,.03])
# lanterns
def lantern(c,s=1,hang=False):
    c=V(c); b.tint=IRON; n=6
    b.lathe('steel',c,(0,0,1),[(-.02*s,.03*s),(0,.12*s),(.03*s,.13*s)],n); b.lathe('steel',c+Z_*.62*s,(0,0,1),[(0,.26*s),(.03*s,.27*s),(.12*s,.15*s),(.18*s,.05*s),(.26*s,.05*s),(.30*s,0)],n)
    for i in range(n): t=2*pi*i/n; d=V((math.cos(t),math.sin(t),0)); b.tube('steel',[c+d*.12*s,c+d*.25*s+Z_*.62*s],.013*s,5)
    for k in(.2,.42): b.torus('steel',c+Z_*k*s,(0,0,1),(.12+.13*k/.62)*s,.010*s,n,4)
    b.tint=(1,1,1); b.lathe('glow',c,(0,0,1),[(.03*s,.03*s),(.04*s,.105*s),(.58*s,.225*s),(.60*s,0)],n)
def cage(c,s):
    c=V(c); n=8; prof=lambda k:(.085+.135*k**.9)*s; H=.92*s; ring=lambda z,r_,t: b.tube('steel',[c+V((math.cos(2*pi*i/n)*r_,math.sin(2*pi*i/n)*r_,z)) for i in range(n)],t*s,4,closed=True); b.tint=(.17,.155,.145)
    for i in range(n):
        d=V((math.cos(2*pi*i/n),math.sin(2*pi*i/n),0)); d2=V((math.cos(2*pi*(i+1)/n),math.sin(2*pi*(i+1)/n),0)); b.tube('steel',[c+d*prof(0),c+d*prof(1)+Z_*H],.014*s,4); b.lathe('steel',c+d*prof(1)+Z_*H,d+Z_*1.6,[(0,.022*s),(.05*s,.028*s),(.13*s,.0)],5)
        for k in range(5):
            a,e=k/5,(k+1)/5; p,q=c+d*prof(a)+Z_*H*a,c+d2*prof(e)+Z_*H*e; p2,q2=c+d2*prof(a)+Z_*H*a,c+d*prof(e)+Z_*H*e; b.tube('steel',[p,q],.0075*s,3,cap=False); b.tube('steel',[p2,q2],.0075*s,3,cap=False)
        m_=c+(d+d2)*.5*prof(1)*.98+Z_*(H+.05*s); b.torus('steel',m_,d+d2,.052*s,.008*s,8,3)
    for z in(0,.5,1): ring(H*z,prof(z),.015)
    b.lathe('steel',c,(0,0,1),[(-.16*s,.030*s),(-.05*s,.045*s),(-.03*s,.10*s),(.0,.10*s),(.01*s,0)],n)
    for i in range(4): d=V((math.cos(i*pi/2+.4),math.sin(i*pi/2+.4),0)); b.tube('steel',[c+d*prof(1)+Z_*H,c+d*.06*s+Z_*(H+.17*s),c+Z_*(H+.24*s)],.011*s,4)
    b.lathe('steel',c+Z_*(H+.20*s),(0,0,1),[(0,.03*s),(.05*s,.045*s),(.09*s,.02*s),(.16*s,0)],6)
    b.tint=(1,1,1); b.lathe('glow',c+Z_*.10*s,(0,0,1),[(0,.03*s),(.02*s,.05*s),(.20*s,.05*s),(.26*s,0)],8) # lamp inside: no photo shows the lanterns lit
for y,s in((0,1.22),(-.93,.92),(.93,.92)):
    c=V((XU-.52*s,y*1.04,5.30+.42*s)); b.tint=(.13,.12,.115)
    for q in(-.045,.045): b.tube('steel',[(XU-.02,y+q*1.3,4.98),(c.x,c.y+q*.5,c.z-.13*s)],.021*s,6)
    b.box('steel',(XU-.03,y,4.98),(.03,.17,.24),bev=.006); b.box('steel',(XU-.03,y,5.22),(.03,.15,.06),bev=.006); cage(c,s)
rope(tip-V((.12,0,.05)),(8.75,0,4.55),.014); lantern((8.75,0,3.95),.85)
# folded side platforms
for sd in(-1,1):
    for x0,x1,v in((-.2,1.5,.76),(-3.4,-1.9,.70)):
        A=pt(x0,v,sd,.02);B_=pt(x1,v,sd,.02); 
        for k in range(4):
            q=k*.17+.08; b.tint=tuple(c*rr(.7,1) for c in (.45,.33,.22)); a,c=A+V((0,sd*q,0)),B_+V((0,sd*q,0)); b.box('wood',(a+c)/2,((c-a).length,.155,.035),bev=.005)
        for p in(A,B_): rope(p+V((0,sd*.68,0)),pt(p.x,.995,sd,.04),.013); b.tint=IRON; b.tube('steel',[p+V((0,sd*.66,-.03)),pt(p.x,v-.14,sd,.02)],.02,5)
    # chain plates, a hanging buoy lamp
    b.tint=(1,1,1); c=pt(4.4,.86,sd,.05); n=V((.5,sd,.1)).normalized(); b.lathe('brass',c,n,[(0,.12),(.05,.12),(.06,.09)],18); b.lathe('glow',c,n,[(.03,.09),(.055,.05),(.06,0)],16)
# helm on the stern deck, headlights low in the stem
b.tint=(.42,.28,.17); b.box('wood',(-3.95,0,4.62),(.18,.22,.75),bev=.02); b.tint=(1,1,1)
st=empty('steer',(-4.08,0,5.0)); w=B2(); ax=V((-1,0,0)); w.tint=(.45,.28,.15); w.torus('wood',(0,0,0),ax,.36,.03,28,7); w.torus('brass',(0,0,0),ax,.11,.03,18,7); q=ax.orthogonal().normalized(); z=ax.cross(q)
for i in range(8): t=i*pi/4; k=q*math.cos(t)+z*math.sin(t); w.tube('wood',[k*.05,k*.26,k*.40,k*.47,k*.53],[.017,.022,.015,.026,.014],7)
w.make('steer',parent=st); empty('seat',(-4.55,0,5.95))
for s in(-1,1): c=pt(4.75,.34,s,.02); n=V((1,s*.35,0)).normalized(); b.lathe('chrome',c,n,[(0,.15),(.05,.15),(.06,.12)],20); b.lathe('glow',c,n,[(.03,.12),(.05,.08),(.06,0)],18); empty('head_'+('L' if s>0 else 'R'),c+n*.08)
b.tint=(.03,.028,.027); b.box('dark',(0,0,.55),(7.5,2.2,.5))
b.make('body')
for n,(x,y) in {'FL':(3.0,.95),'FR':(3.0,-.95),'RL':(-2.6,1.05),'RR':(-2.6,-1.05)}.items(): wheel(n,x,y,.48,.30)
finish_('contessa')
