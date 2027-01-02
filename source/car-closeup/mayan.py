from lib2 import *
random.seed(9)
def EM(n,c): M[n]=mat(n,(.85,.83,.8),.4,0,emit=c)
EM('mayto',(1,.24,.014));EM('maytb',(.045,.055,1));EM('maytr',(1,.065,.014));EM('ew',(1,.95,.85));EM('mane',(1,1,1));EM('hex',(1,.12,.38))
def AT(n,ns=1): M[n]=mat(n,tex='maywood_c.png',nor='maywood_n.png',rough=.62,ns=ns)
for n in('mayface','maydisc','maywin','mayhex'): AT(n)
M['maycloth']=mat('maycloth',(1,1,1),.95,0,nor='canvas_n.jpg'); M['mayscr']=mat('mayscr',(.05,.045,.042),.6,.3)
X=lambda p:(870-p)/108; Z=lambda p:(862-p)/108
BR=(1,1,1);BD=(.60,.55,.52);RB=(1,1,1);DK=(.06,.06,.065)
b=B2(); ALB=2048.
HW=1.42;CR=.75;FX=6.95
def S(u,z,o=0): # face shell: u is distance back from the nose line, signed by side
    s=1 if u>=0 else -1; a=abs(u); F=FX+.12*sm(1.0,3.6,z)-.10*sm(2.2,1.2,z); fl=HW-CR; L=CR*pi/2
    if a<fl: p=(F,a);n=(1,0)
    elif a<fl+L: t=(a-fl)/CR; p=(F-CR+CR*math.cos(t),fl+CR*math.sin(t)); n=(math.cos(t),math.sin(t))
    else: p=(F-CR-(a-fl-L),HW); n=(0,1)
    return V((p[0]+n[0]*o,s*(p[1]+n[1]*o),z))
UB=HW-CR+CR*pi/2
U=lambda x:UB+(FX+.05-CR-x) # side position x to u
XU=lambda u:FX+.05-CR-(u-UB)
fu=lambda x:float(np.interp(x,[300,370,600,700,1000,1240,1330,1475,1640,1870,1930],[.05,.30,.62,.98,2.15,2.95,3.25,3.85,4.45,5.02,5.12])); bu=lambda x:float(np.interp(x,[280,440,480,1340,1470,1560],[0,.34,.46,3.05,3.45,3.75])); fz=lambda y:1.25+(1130-y)/390
fuv=lambda u,z:(abs(u)*400/ALB,1-(3.99-z)*400/ALB)
juv=lambda y0,h,z0,z1:(lambda u,z:(abs(u)*400/ALB,1-(y0+(z1-z)/(z1-z0)*h)/ALB))
PW=(560,1500,1100,2040);PR=(1108,1500,1648,2040);PP=(1656,1500,2044,2044)
def wbox(c,sz,R=None,P=PW,bev=.012,m='mayface'): # a board: its picture is a piece of the carved wood, grain along its length
    n0=len(b.p[m][0]) if m in b.p else 0; b.box(m,c,sz,R,bev); q=b.p[m]; Ri=(R or Matrix.Identity(3)).transposed(); k=max(range(3),key=lambda i:sz[i]); o=[i for i in range(3) if i!=k]; W=P[2]-P[0]; H=P[3]-P[1]; l=min(1,sz[k]*400/W); h=min(1,(sz[o[0]]+sz[o[1]])*400/H); ou=random.random()*(1-l); ov=random.random()*(1-h)
    for i in range(n0,len(q[0])):
        d=Ri@(V(q[0][i])-V(c)); u=d[k]/sz[k]+.5; v=(d[o[0]]+d[o[1]])/(sz[o[0]]+sz[o[1]])+.5; q[2][i]=((P[0]+4+(ou+u*l)*(W-8))/ALB,1-(P[1]+4+(ov+v*h)*(H-8))/ALB)
def rope(pts,r,n=7,ch=.5): # rail wrapped in rope: a new round of the picture every half metre, where its turns meet
    pts=[V(p) for p in pts]; 
    for a,c in zip(pts,pts[1:]):
        L=(c-a).length; k=max(1,round(L/ch)); d=(c-a)/L; u=d.orthogonal().normalized(); w=d.cross(u)
        for i in range(k):
            G=[];Q=[]
            for j in range(n+1):
                t=2*pi*j/n; G.append([a+d*L*(i+f)/k+(u*math.cos(t)+w*math.sin(t))*r for f in(0,1)]); Q.append([((PP[0]+4+(j/n)*380)/ALB,1-(PP[1]+f*542)/ALB) for f in(0,1)])
            b.grid('mayface',G,Q)
LED={'mayto':[],'maytb':[],'maytr':[]}
def led(m,P,r,n=6,closed=False): LED[m]+=[tuple(p) for p in P]; b.tube(m,P,r,n,closed=closed)
wp_=lambda i,k:((600+abs((i*9)%920-460))/ALB,1-(1560+k*60)/ALB)
def shell(m,u0,u1,z0,z1,o,nu=40,nz=14,uv=fuv,edge=.12,ends=True):
    P=[];Q=[]
    for i in range(nu):
        u=u0+(u1-u0)*i/(nu-1); P.append([S(u,z0+(z1-z0)*j/(nz-1),o(u,z0+(z1-z0)*j/(nz-1)) if callable(o) else o) for j in range(nz)]); Q.append([uv(u,z0+(z1-z0)*j/(nz-1)) for j in range(nz)])
    b.grid(m,P,Q)
    if edge:
        for j,fl in((0,1),(nz-1,0)): b.grid(m,[[r[j],r[j]+(V((3.9,0,r[j].z))-r[j]).normalized()*edge] for r in P],[[wp_(i,0),wp_(i,1)] for i in range(len(Q))],flip=not fl,smooth=False)
        if ends:
            for r,q,fl in((P[0],Q[0],0),(P[-1],Q[-1],1)): b.grid(m,[[p_,p_+V((0,-math.copysign(edge,p_.y) if abs(p_.y)>.1 else 0,0))] for p_ in r],[[w,w] for w in q],flip=bool(fl),smooth=False)
ue=U(2.9); st=lambda a,c,x:sm(a,c,x)
def face_o(u,z): # nose flank, nostrils and the open mouth
    a=abs(u); n=max(0,1-a/(.40+.22*st(3.0,1.8,z)))**.75*(.40+.22*st(2.9,1.75,z))*st(1.64,1.72,z)*st(3.3,3.05,z); mo=-.30*st(.86,.74,a)*st(1.66,1.60,z)*st(1.22,1.30,z); ch=.05*math.exp(-((a-1.7)/.7)**2)*math.exp(-((z-1.75)/.45)**2); return -.02+n+mo+ch
b.tint=(1,1,1); shell('mayface',-ue,ue,1.18,3.25,face_o,151,38)
b.tint=(.02,.02,.02); shell('dark',-.80,.80,1.26,1.64,-.30,24,3,edge=0)
# the mouth: drilled sheet with an orange tube along its top and sides (night photos)
b.tint=(1,1,1); shell('mayscr',-.79,.79,1.25,1.63,-.265,24,4,uv=lambda u,z:(u,z),edge=0)
MO=[(-.77,1.25),(-.76,1.42),(-.745,1.56),(-.70,1.605)]+[(x,1.612) for x in np.linspace(-.6,.6,13)]+[(.70,1.605),(.745,1.56),(.76,1.42),(.77,1.25)]
led('mayto',[S(u,z,-.235) for u,z in MO],.016,7)
# brow: two soft rolls along the top, the sun's panel stands proud in the middle
def brow_o(u,z): a=abs(u); return .24+.16*st(1.9,.6,a)+.05*math.sin(pi*min(1,max(0,(z-3.06)/.66)))+.060*(abs(math.sin(pi*(z-3.72)/.13))**.6 if z>3.72 else 0)+.10*st(.37,.33,a)
b.tint=(1,1,1); shell('mayface',-U(4.35),U(4.35),3.06,3.98,brow_o,141,22,edge=.34)
def line_(P,f,o,m,r,n=10,closed=True): # a light tube along places read off the picture, corners rounded
    Q=np.array([(f(x),fz(y)) for x,y in P]); k=len(Q); R=[]
    for i in range(k if closed else k-1):
        a,c=Q[i],Q[(i+1)%k]; 
        for t in np.linspace(0,1,n,endpoint=False): R.append(a+(c-a)*t)
    R=np.array(R); 
    for _ in range(3): R=(np.roll(R,1,0)+R*2+np.roll(R,-1,0))/4 if closed else R
    for sy in(-1,1): led(m,[S(sy*u,z,o(u,z) if callable(o) else o) for u,z in R],r,6,closed)
line_([(497,150),(800,165),(1215,190),(1462,238),(1500,300),(1525,362),(1350,408),(1262,302),(930,297),(560,325),(492,262)],bu,lambda u,z:brow_o(u,z)+.012,'maytb',.018)
line_([(560,392),(700,372),(1000,368),(1190,385),(1232,430),(1196,560),(1176,780),(1205,900),(1240,1055),(1100,1082),(950,1105),(790,1128),(660,1120),(640,980),(615,800),(612,560)],fu,lambda u,z:face_o(u,z)+.016,'mayto',.016)
SCR=[(.70,2.545),(2.53,2.885),(2.64,2.755),(.80,2.145)]
def scr(o,n=14,k=5): return [[((SCR[0][0]*(1-a)+SCR[1][0]*a)*(1-c)+(SCR[3][0]*(1-a)+SCR[2][0]*a)*c,(SCR[0][1]*(1-a)+SCR[1][1]*a)*(1-c)+(SCR[3][1]*(1-a)+SCR[2][1]*a)*c) for c in np.linspace(0,1,k)] for a in np.linspace(0,1,n)]
for sy in(-1,1):
    G=scr(0); b.tint=(1,1,1); b.grid('mayscr',[[S(sy*u,z,face_o(u,z)-.035) for u,z in r] for r in G],[[(u,z) for u,z in r] for r in G],flip=sy>0)
    ed=[r[0] for r in G]+G[-1][1:]+[r[-1] for r in G[::-1]][1:]+G[0][::-1][1:-1]; R=np.array(ed); R=(np.roll(R,1,0)+R*2+np.roll(R,-1,0))/4; led('mayto',[S(sy*u,z,face_o(u,z)+.012) for u,z in R],.024,7,True)
    def strip(pts,o,bul=.04,m='mayface',n=6,base=.05,rim=0,fl_=False): # pts: (x,z_low,z_high) plates on the flat side
        P=[]
        for x,x2,z,z2 in pts: P.append([V((x+(x2-x)*k/n,sy*(HW+o+bul*math.sin(k/n*pi)),z+(z2-z)*k/n)) for k in range(n+1)])
        uv=lambda p:fuv(U(p.x),p.z); b.grid(m,P,[[uv(q) for q in r] for r in P],flip=(sy<0)!=fl_)
        for k,f in((0,0),(n,1)): b.grid(m,[[r[k],V((r[k].x,sy*(HW-base),r[k].z))] for r in P],[[uv(r[k])]*2 for r in P],flip=(bool(f)==(sy>0))!=fl_,smooth=False)
        for r,f in((P[0],1),(P[-1],0)): b.grid(m,[[q,V((q.x,sy*(HW-base),q.z))] for q in r],[[uv(q)]*2 for q in r],flip=(bool(f)==(sy>0))!=fl_,smooth=False)
        if rim:
            for k in(0,n): b.tint=BD; q=[r[k] for r in P]; b.tube(m,q,rim,6); nn=len(q)*6+12; L_=b.p[m][2]; L_[-nn:]=[((700+(i//6)%40*6)/ALB,1-(1700+i%6*6)/ALB) for i in range(nn)]; b.tint=(1,1,1)
        return P
    sx=lambda x:XU(fu(x))
    strip(cat([(sx(1290),sx(1310),fz(520),fz(470)),(sx(1400),sx(1400),fz(502),fz(400)),(sx(1530),sx(1530),fz(490),fz(366)),(sx(1700),sx(1700),fz(500),fz(364)),(XU(5.14),XU(5.14),fz(528),fz(374))],6),.30,.02,rim=.028)
    # the cheek's rim sweeps from under the flap down to the jaw, frets cut into it
    O_=[(1905,535),(1888,700),(1822,880),(1715,1045),(1575,1195),(1370,1300)]; I_=[(1735,545),(1700,720),(1610,880),(1510,985),(1410,1060),(1300,1120)]
    strip(cat([(sx(o[0]),sx(i[0]),fz(o[1]),fz(i[1])) for o,i in zip(O_,I_)],6),.17,.10,n=8,fl_=True)
    # the ear: painted ring, dark groove, glyph on milky glass
    e=V((XU(3.85),sy*(HW-.02),2.34)); n_=(0,sy,0); b.tint=(1,1,1); PR_=[(.50,0),(.50,.09),(.46,.125),(.38,.14),(.29,.125),(.262,.09),(.255,.04),(.235,.04),(.23,.10),(.16,.125),(.08,.135),(.0,.137)]
    b.grid('mayface',[[e+V((-math.cos(t)*r,sy*h,-math.sin(t)*r)) for r,h in PR_] for t in np.linspace(0,2*pi,49)],[[fuv(3.85+math.cos(t)*r*.995,2.34-math.sin(t)*r*.995) for r,h in PR_] for t in np.linspace(0,2*pi,49)],flip=sy>0)
    led('mayto',[e+V((math.cos(t)*.475,sy*.135,math.sin(t)*.475)) for t in np.linspace(0,2*pi,48,endpoint=False)],.012,6,True)
    for r_ in(.24,): b.tube('ew',[e+V((math.cos(t)*r_,sy*.075,math.sin(t)*r_)) for t in np.linspace(0,2*pi,40,endpoint=False)],.010,5,closed=True)
# jaw: a row of teeth over a row of blocks, flame eyes and carved mazes in turn
y1_=1216;h1=112;y2_=1336;h2=150
def blk(E,w,d): return lambda u,z:sum(d*st(ww/2+w,ww/2,abs(abs(u)-c)) for c,ww in E)
T1=[(.12,.20),(.36,.20),(.64,.26),(1.0,.24),(1.42,.28),(1.85,.25),(2.29,.28),(2.74,.25),(3.2,.30),(3.64,.24),(4.1,.28)]; T2=[(0,.50),(.50,.42),(.98,.44),(1.50,.50),(2.05,.46),(2.62,.50),(3.2,.48),(3.75,.48)]
k1=blk(T1,.02,.035); k2=blk(T2,.03,.045); ujm=4.35
b.tint=(1,1,1); o1=lambda u,z:.13+k1(u,z)*(1 if z>1.2 else 0)+.02*math.sin(pi*(z-1.165)/.28); o2=lambda u,z:.31+k2(u,z)
shell('mayface',-ujm,ujm,1.165,1.445,o1,341,4,juv(y1_,h1,1.165,1.445),edge=.16); shell('mayface',-ujm,ujm,.80,1.175,o2,301,4,juv(y2_,h2,.80,1.175),edge=.22)
b.tint=BD; shell('mayface',-4.2,4.2,.64,.81,.20,100,3,lambda u,z:((560+(abs(u)*400)%530)/ALB,1-(1560-z*60)/ALB),edge=.3)
def win(u,w,z0,z1,o,uv,sy): b.grid('maywin',[[S(sy*(u-w/2+w*i/4),z,o(u,1.3)+.006) for z in(z0,z1)] for i in range(5)],[[uv(u-w/2+w*i/4,z) for z in(z0,z1)] for i in range(5)],flip=sy<0)
b.tint=(1,1,1)
for sy in(-1,1):
    for u,w in((.12,.17),(.36,.17),(1.0,.19),(1.85,.2),(2.74,.2),(3.64,.2)): win(u,w,1.195,1.375,lambda a,z:o1(a,1.3)+.02,juv(y1_,h1,1.165,1.445),sy)
    for u,w in((.50,.36),(1.50,.42),(2.62,.42),(3.75,.40)): win(u,w*.9,.845,1.125,o2,juv(y2_,h2,.80,1.175),sy)
def dface(m,c,r,y,sy,px,pr,n,k=1): # a round or six-sided face with its picture from the sheet
    A=[2*pi*i/n+(pi/6 if n==6 else 0) for i in range(n)]; vs=[c+V((math.cos(t)*r,y,math.sin(t)*r)) for t in A]; f=tuple(range(n)); b.add(m,vs,[f[::-1] if sy>0 else f],[((px[0]+math.cos(t)*pr)/ALB,1-(px[1]-math.sin(t)*pr)/ALB) for t in A],smooth=False)
WD=lambda i,j:((600+(i*23)%480)/ALB,1-(1540+j*9)/ALB)
def disc(x,z,r,sy,y=None,th=.14,glow=True):
    y=HW+.02 if y is None else y; c=V((x,sy*y,z)); n=(0,sy,0); b.tint=(.82,.74,.70); g=.8+.2*random.random(); N=36 if r>.2 else 22; pr=[(-.1,r),(th*.8,r),(th,r*.975),(th,r*.94),(th-.02,r*.93)]; ax=V(n); u=ax.orthogonal().normalized(); w=ax.cross(u)
    b.grid('maydisc',[[c+ax*h+(u*math.cos(2*pi*j/N)+w*math.sin(2*pi*j/N))*q for h,q in pr] for j in range(N+1)],[[WD(j,k) for k in range(5)] for j in range(N+1)]); b.tint=(1,1,1); dface('maydisc',c,r*.95,sy*(th-.018),sy,(272,1772),(.95*268 if r>.24 else .62*268),N)
for sy in(-1,1):
    for px,py,r in((185,848,.235),(243,846,.25),(305,842,.255),(367,835,.27),(432,820,.29),(490,778,.29),(538,726,.27)): xx=min(X(px),6.25); disc(xx,Z(py)+.20,r,sy,abs(S(U(xx),1.0,.12).y))
    for i,(px,py,r) in enumerate(((632,648,.83),(630,485,.50),(727,528,.50),(765,643,.47),(686,424,.28),(787,485,.28),(826,594,.27),(732,404,.16),(832,482,.15),(868,590,.14),(884,597,.09))): disc(X(px),Z(py),r,sy,HW+.05+.03*(i%3))
# feather fan at the temple: broad carved feathers, painted slats lying on them
RD=(.80,.17,.075);YL=(.86,.50,.05)
for sy in(-1,1):
    o_=V((XU(3.42),sy*(HW+.30),3.60))
    for i in range(8):
        a=math.radians(64-i*11.5); L=[.80,.98,1.10,1.16,1.18,1.14,1.02,.95][i]; d=V((-math.cos(a),0,math.sin(a))); R=Matrix.Rotation(a+pi,3,'Y'); b.tint=(1.05-.05*(i%2),)*3; wbox(o_+d*(L*.5+.04)+V((0,-sy*.018*i,0)),(L,.045,.21),R,PW,.01)
    for i in range(7):
        a=math.radians(60-i*9.2); L=[.98,1.05,.86,1.20,1.24,1.12,1.14][i]; d=V((-math.cos(a),0,math.sin(a))); R=Matrix.Rotation(a+pi,3,'Y'); b.tint=(RD,YL,YL,RD,RD,YL,YL)[i]; b.box('paint',o_+d*(L*.5+.06)+V((0,sy*(.040-.016*i),0)),(L,.03,.062),R,.006)
b.tint=(1,1,1)
# crest: padded panels, scarlet at the front, plum behind
def quilt(u0,u1,v0,v1,lean,t,i):
    # u along shell, taper wider at top
    z0,zt=3.97,v1; P=[];w=(u1-u0)
    for a in np.linspace(0,1,9):
        R=[]
        for c in np.linspace(0,1,8):
            uu=(u0+w*a)+(a-.5)*w*.16*c; o=.10+lean*c; R.append(S(uu,3.97,o+.09*(1-(2*a-1)**4)*(1-(2*c-1)**4))+V((0,0,(zt-z0)*c)))
        P.append(R)
    b.tint=t; b.grid('maycloth',P); b.grid('maycloth',[[q+(V((4.0,0,q.z))-q).normalized()*.12 for q in r] for r in P],flip=True); b.tint=(1,1,1)
    ed=[r[0] for r in P]+P[-1][1:]+[r[-1] for r in P[::-1]][1:]+P[0][::-1][1:-1]; led('maytr',ed,.022,7,True)
tops=[4.95,5.12,4.98,5.28,5.0,5.35,4.95,5.05]; ed=[0,.62,1.25,1.95,2.85,3.75,4.55,5.2]
CL=[(.52,.02,.05),(.46,.02,.05),(.40,.022,.055),(.38,.025,.06),(.26,.03,.07),(.24,.035,.09),(.16,.035,.09)]
quilt(-.45,.45,0,5.3,.30,CL[0],0)
E_=[.47,1.2,2.0,3.0,3.75,4.55,5.25]
for sy in(-1,1):
    for i in range(len(E_)-1): a,c=E_[i]*sy,E_[i+1]*sy; quilt(min(a,c)+.02,max(a,c)-.02,0,[5.05,5.0,5.32,5.02,5.34,4.95][i],[.30,.32,.36,.28,.32,.2][i]*(1 if i<5 else 1),CL[min(6,i+1)],i)
b.tint=(.7,.66,.6); wbox((5.0,0,3.98),(4.0,2.7,.05)); b.tint=(1,1,1)
# mane: long light tubes that sweep back over the deck
MC=[(.04,.16,1),(.34,.03,1),(.05,.40,1),(.72,.04,.95),(.03,.10,1),(.18,.05,1)]
for i in range(26):
    y=(i/25*2-1)*1.15; x0=rr(2.6,5.4); b.tint=MC[i%6]; h=rr(5.6,6.6); xe=rr(.0,1.0)
    C=cat([(x0,y,4.6),(x0-.25,y*1.02,5.2),(x0-1.1,y*1.0,h),(x0*.45+xe*.5-.2,y*.95,h+.45),(xe,y*.9,6.95+rr(-.35,.25))],10); b.tube('mane',[V(q) for q in C],.021,6)
b.tint=(1,1,1)
FP=[(5.3,.75),(5.3,-.75),(4.4,1.0),(4.4,-1.0),(3.5,1.05),(3.5,-1.05),(2.7,1.0),(2.7,-1.0)]
for i,(x,y) in enumerate(FP):
    zt=6.35; b.tube('black',[(x,y,4.0),(x-.12,y,zt-.1)],.022,6); c=V((x-.12,y,zt)); b.torus('black',c,(0,0,1),.10,.016,18,6); b.tube('black',[c+V((-.1,0,0)),c+V((.1,0,0))],.01,5); b.tube('black',[c+V((0,0,-.1)),c],.012,5); empty(f'fire_{i}',c+V((0,0,.03)))
# ---------------- body
b.tint=RB
x0,x1=2.95,-6.55
for sy in(-1,1):
    for k in range(7):
        w_=(x0-x1)/7; xk=x0-w_*(k+.5); wbox((xk,sy*1.30,3.16),(w_-.006,.14,.62),None,PR,.006); wbox((xk,sy*1.32,1.06),(w_-.006,.12,.62),None,PR,.006)
    wbox((-6.3,sy*1.30,2.1),(.55,.14,1.6),None,PR); wbox((1.7,sy*1.28,2.1),(2.4,.12,1.6),None,PR)
b.tint=DK; b.box('matte',(-2.7,0,2.1),(7.3,2.2,1.7))
for i in range(7): 
    for sy in(-1,1): b.tint=(.09,.09,.095); x=.62-i*1.08; b.box('matte',(x,sy*1.20,2.12),(.17,.24,1.5),bev=.03)
for i in range(6):
    for sy in(-1,1):
        for d in(-.23,.23):
            x=.08-i*1.08+d; b.tint=(.055,.055,.06); b.box('matte',(x,sy*1.10,2.12),(.43,.10,1.42),bev=.02); b.tint=(1,1,1); b.box('dark',(x,sy*1.156,2.12),(.36,.01,1.32),bev=.003)
            for z in(1.6,2.1,2.6): b.lathe('rubber',(x,sy*1.158,z),(0,sy,0),[(0,.17),(.012,.165),(.004,.13),(-.0,.05),(.01,0)],20)
b.tint=(.62,.58,.52); wbox((-1.9,0,3.48),(9.6,2.74,.06)); b.tint=(1,1,1)
b.tint=(.2,.2,.2); 
for y in(-.45,.45): b.box('steel',(-.4,y,.72),(12.6,.12,.24))
b.box('steel',(-2.0,0,.62),(2.2,1.7,.10))
# rear cage
b.tint=(1.15,1.05,.95)
for i in range(9): z=1.2+i*.27; wbox((-6.95,0,z),(.75-.05*abs(i-4),2.5,.05),bev=.01)
for y in np.linspace(-1.2,1.2,9): b.tube('steel',[(-6.62,y,1.1),(-7.28,y,1.9),(-7.30,y,2.7),(-6.62,y,3.5)],.022,6)
b.tint=(1,1,1)
for y in(-.9,.9): b.lathe('mayto',(-7.3,y,1.05),(-1,0,0),[(0,.09),(.02,.08),(.03,0)],16); empty('tail_'+('L' if y>0 else 'R'),(-7.35,y,1.05))
# hexagon tiles that thin out toward the edges
hr_=.172; dx=hr_*math.sqrt(3); dz=hr_*1.5
def hexes(x0,x1,z0,z1,p,sy):
    nz=int((z1-z0)/dz)+1; nx=int((x0-x1)/dx)+1
    for j in range(nz):
        for i in range(nx):
            x=x0-(i+.5*(j%2))*dx; z=z0+j*dz; q=.5+.5*math.sin(x*1.9+sy*.3+z*1.3)*math.sin(x*.77+1.2)+rr(-.12,.12)
            if q<p:
                if q>p-.16: b.tint=(.95,.96,.95); C=[(x+math.cos(k*pi/3+pi/6)*hr_*.93,sy*1.405,z+math.sin(k*pi/3+pi/6)*hr_*.93) for k in range(6)]; b.tube('paint',C,.013,4,closed=True)
                continue
            c=V((x,sy*(1.415+rr(0,.012)),z)); O=[c+V((math.cos(k*pi/3+pi/6)*hr_*.97,-sy*.045,math.sin(k*pi/3+pi/6)*hr_*.97)) for k in range(6)]; I=[c+V((math.cos(k*pi/3+pi/6)*hr_*.95,0,math.sin(k*pi/3+pi/6)*hr_*.95)) for k in range(6)]; g=rr(.82,1.1); b.tint=(g,g,g)
            b.add('mayhex',O+I,[((k+1)%6,k,k+6,(k+1)%6+6) if sy>0 else (k,(k+1)%6,(k+1)%6+6,k+6) for k in range(6)],[(1888/ALB,1-(1356+60)/ALB)]*12,smooth=False); dface('mayhex',c,hr_*.95,0,sy,(1888,1356),126,6)
for sy in(-1,1): hexes(-.9,-6.5,3.0,3.42,.42,sy); hexes(2.7,-6.5,.60,1.32,.40,sy); hexes(-5.95,-6.55,1.55,2.8,.30,sy); hexes(.45,.1,3.0,3.42,.2,sy)
b.tint=(1,1,1)
# ---------------- deck: rails wrapped in rope, struts leaning out, small bulbs, god's eyes, booth, arrays, wheel
def blob(m,c,r,n=5): b.lathe(m,c,(0,0,1),[(-r,0),(-r*.6,r*.8),(r*.2,r),(r*.8,r*.6),(r,0)] if n>5 else [(-r,0),(-r*.3,r*.95),(r*.5,r*.85),(r,0)],n)
YC=[(.012,.035,.30),(.02,.16,.60),(.03,.42,.52),(.90,.52,.03),(.86,.20,.02),(.62,.03,.03),(.22,.03,.25)]
def god(c,r,ax,sy=1): # yarn wound round a cross: one flat band of colour after the other
    up=V((0,0,1)); rs=[0,.16,.34,.48,.64,.80,.90,1.]
    for k in range(7):
        b.tint=YC[k]; a,o=rs[k]*r,rs[k+1]*r; h=.018*(1-k/7); D=[ax,up*1.18,-ax,-up*1.18]; nrm=ax.cross(up)
        b.grid('maycloth',[[c+d*a+nrm*h*(1+.0),c+d*(o-.004)+nrm*(h-.003)] for d in D+D[:1]],smooth=False)
    b.tint=(.90,.17,.015)
    for d in D: blob('maycloth',c+d*(r+.045),.055,7)
    b.tint=(.4,.28,.16); b.tube('matte',[c-up*(r*1.18+.5),c+up*r*1.2],.011,5)
b.tint=(1,1,1)
for sy in(-1,1):
    b.tint=(1,.98,.94); rope([(1.6,sy*1.34,4.42),(-6.5,sy*1.34,4.42)],.036); rope([(1.6,sy*1.30,4.0),(-6.5,sy*1.30,4.0)],.028)
    for i in range(14): x=1.5-i*.6; q=1 if i%2 else -1; rope([(x,sy*1.30,3.5),(x-.22*q,sy*1.37,4.42)],.030,7,.46)
    for i in range(8): x=.5-i*.72; rope([(x,sy*1.33,3.6),(x-.26,sy*1.60,4.52)],.032,7,.48)
    rope([(-.2,sy*1.60,4.52),(-5.3,sy*1.60,4.52)],.034)
    b.tint=(1,1,1)
    for i in range(20): blob('ew',V((1.5-i*.41,sy*1.385,4.45)),.022,5)
    for i,(x,z,r) in enumerate(((-.75,5.02,.20),(-1.15,4.86,.15),(-4.35,4.90,.15),(-4.75,5.06,.20),(-5.15,4.84,.15),(-.38,4.80,.14))): god(V((x,sy*1.60,z)),r,V((sy,0,0)))
b.tint=(1,1,1)
for sy in(-1,1):
    # line arrays
    for cx,z0,n in((-.42,3.35,10),(-6.12,3.35,9)):
        b.tint=(.09,.09,.10)
        for i in range(n):
            t=.02*(n-i-2); b.X=T((cx,sy*1.42,z0+.17+i*.345),rx=sy*t*.7); b.tint=(.10,.10,.105); b.box('matte',(0,0,0),(.86,.52,.325),bev=.03); b.tint=(.15,.145,.135); b.box('matte',(0,sy*.265,0),(.80,.02,.30),bev=.012); b.tint=(1,1,1)
            for q in(-1,1): b.box('steel',(q*.44,0,0),(.02,.30,.06),bev=.006)
            b.X=None
        b.tint=(.15,.15,.16); H=z0+n*.345
        for x in(cx-.52,cx+.52):
            for y in(1.0,1.25): b.tube('steel',[(x,sy*y,3.5),(x,sy*y,H+.35)],.025,6)
            for i in range(8): z=3.6+i*(H-3.4)/8; b.tube('steel',[(x,sy*1.0,z),(x,sy*1.25,z+(H-3.4)/8)],.012,5)
        b.box('steel',(cx,sy*1.25,H+.12),(1.15,.6,.06)); b.box('dark',(cx,sy*1.2,H+.38),(.8,.4,.34),bev=.04)
        for q in(-.25,.05,.3): b.X=T((cx+q,sy*1.45,H+.62),rx=-sy*.5); b.tint=(1,1,1); b.lathe('black',(0,0,0),(0,sy,0),[(-.16,.05),(-.14,.10),(.12,.11),(.13,.09),(.08,.0)],14); b.lathe('ew',(0,0,0),(0,sy,0),[(.085,.085),(.10,.05),(.11,0)],14); b.X=None
b.tint=(.10,.10,.11); b.box('matte',(-2.6,0,4.0),(2.6,1.0,.95),bev=.04)
for sy in(-1,1): b.box('matte',(-2.6,sy*.42,4.5),(2.6,.5,.06)); b.tint=(1,1,1); [b.box('dark',(-3.5+i*.45,sy*.45,4.57),(.38,.36,.08),bev=.012) for i in range(5)]; b.tint=(.10,.10,.11)
for x in(-.95,-4.3):
    for z in(3.85,4.45): b.box('matte',(x,0,z),(.6,1.1,.55),bev=.04)

wx,wz=-1.75,6.55; n=(0,1,0); RO=1.50
# the ring: dusty grey panels with gaps between them
for i in range(36):
    t0,t1=(i+.04)*2*pi/36,(i+.96)*2*pi/36; b.tint=tuple(rr(.34,.50)*k for k in(1.,.96,.88)); G=[]
    for t in(t0,(t0+t1)/2,t1): d=V((math.cos(t),0,math.sin(t))); G.append([V((wx,0,wz))+d*r+V((0,y,0)) for r,y in((1.13,-.06),(1.13,.06),(RO,.06),(RO,-.06),(1.13,-.06))])
    b.grid('matte',G,[[(wx+t*1.3,r_*.37) for r_ in range(5)] for t in(t0,(t0+t1)/2,t1)],flip=True,smooth=False)
    for g,f in((G[0],0),(G[2],1)): b.add('matte',g[:4],[(0,1,2,3)[::1 if f else -1]],smooth=False)
b.tint=(.08,.075,.07)
for r in(1.12,1.505): b.torus('steel',(wx,0,wz),n,r,.018,56,5)
b.torus('steel',(wx,0,wz),n,1.315,.066,48,4) if False else None
def beam(a,c,w=.115,bulbs=True): # a long square beam with a row of bulbs on both faces
    a,c=V(a),V(c); d=(c-a).normalized(); L=(c-a).length; R=Matrix.Rotation(-math.atan2(d.z,d.x),3,'Y'); g=rr(.34,.48); b.tint=(g,g*.95,g*.86); b.box('matte',(a+c)/2,(L,w,w),R,.008)
    b.tint=(.07,.065,.06); 
    for sy in(-1,1): b.box('steel',(a+c)/2+V((0,sy*(w/2+.006),0)),(L*.985,.012,w*.62),R,.002)
    b.tint=(1,1,1)
    for sy in(-1,1):
        for k in range(int(L/.19)): blob('ew',a+d*(.1+k*.19)+V((0,sy*(w/2+.026),0)),.021,5)
P_=lambda r,deg:(wx+r*math.cos(math.radians(deg)),0,wz+r*math.sin(math.radians(deg)))
for deg,r in((0,3.35),(180,3.35),(30,2.9),(150,2.9),(60,4.0),(120,4.0),(90,2.95),(-28,2.75),(208,2.75),(-58,2.9),(238,2.9)): beam(P_(.86,deg),P_(r,deg))
ap=(wx,.0,wz+2.95)
for sx in(-1,1): beam((wx+.03*sx,.13*sx,wz+2.95),(wx+sx*2.15,.13*sx,wz-1.75))
b.tint=(.72,.50,.28)
for k in range(12): b.tube('matte',[P_(.74,k*30),P_(1.13,k*30)],.028,6)
# the yarn picture in the middle, wound strand by strand, with air between the outer ones
def ring_(N,rot,r0,r1,ns,cols,w=.013,y=0,dep=.0):
    for i in range(ns):
        f=i/max(1,ns-1); r=r0+(r1-r0)*f; c=cols[min(len(cols)-1,int(f*len(cols)))]; g=rr(.85,1.12); b.tint=tuple(k*g for k in c); G=[]
        for k in range(N+1):
            t=rot+2*pi*k/N; d=V((math.cos(t),0,math.sin(t))); yy=y+.010*((k+i)%2)+dep*f; G.append([V((wx,yy,wz))+d*(r-w/2),V((wx,yy,wz))+d*(r+w/2)])
        b.grid('maycloth',G,smooth=False)
BL=[(.010,.045,.34),(.012,.10,.52),(.015,.22,.66)];TQ=[(.02,.36,.62),(.03,.50,.60)];YE=[(.92,.58,.03),(.92,.46,.02)];OR=[(.90,.30,.015),(.86,.17,.012)];RE=[(.70,.045,.03),(.62,.02,.07)];PK=[(.60,.015,.14),(.50,.02,.24),(.34,.03,.30)]
for sd in(-1,1):
    for i,(q,r0,r1,ns,cs) in enumerate(((0,.05,.225,9,BL),(pi/4,.15,.315,9,TQ),(0,.215,.40,10,BL[1:]),(pi/4,.285,.475,10,YE),(0,.37,.545,9,YE[1:]+OR[:1]))): ring_(4,q+pi/2,r0,r1,ns,cs,.0195,sd*(.062-.011*i))
ring_(12,0,.475,.575,7,OR,.016,-.01); ring_(12,pi/12,.50,.60,6,YE,.014,.015); ring_(12,0,.60,.70,7,RE,.014,0); ring_(12,pi/12,.68,.78,5,PK,.011,.02); ring_(12,0,.76,.88,6,PK,.010,-.015)
b.tint=(.005,.005,.006); b.lathe('black',(wx,0,wz),n,[(-.03,0),(-.03,.075),(.05,.075),(.05,0)],16)
# white flower in front of it, both sides
b.tint=(.92,.91,.88)
for sy in(-1,1):
    c=V((wx,sy*.22,wz-.92))
    for k in range(7):
        a=pi/2+k*2*pi/7; d=V((math.cos(a),0,math.sin(a))); e_=V((-d.z,0,d.x)); L=.62
        for s_ in(-1,1): b.tube('paint',[c+d*L*f+e_*s_*.155*math.sin(pi*f)**.9 for f in np.linspace(0,1,9)],.013,5)
    b.tube('paint',[c+V((math.cos(t)*.37,0,math.sin(t)*.37)) for t in np.linspace(0,2*pi,28,endpoint=False)],.011,5,closed=True)
b.tint=(.10,.09,.085)
for sx in(-1,1):
    for y in(-.55,.55): b.tube('steel',[(wx+sx*2.1,y,3.5),(wx+sx*1.38,0,wz+.75)],.045,7); b.tube('steel',[(wx+sx*.9,y,3.5),(wx+sx*1.0,0,wz-1.2)],.045,7)
    b.tube('steel',[(wx+sx*1.35,-.4,4.7),(wx+sx*1.35,.4,4.7)],.03,6)
# flag, railing at the back
b.tint=(1,1,1); b.tube('black',[(-6.6,1.2,3.5),(-6.9,1.2,7.0)],.016,5); b.tint=(.04,.04,.05); P=[[V((-6.88-.5*i/8,1.2+.06*math.sin(i*.9),6.95-.28*j-.12*i/8)) for j in(0,1)] for i in range(9)]; b.grid('maycloth',P); b.grid('maycloth',P,flip=True)
empty('seat',(5.95,.55,2.92)); empty('head_L',(7.25,1.0,.9)); empty('head_R',(7.25,-1.0,.9)); empty('steer',(5.6,.55,2.3))
obs=b.make('body')
# how much light the tubes throw on the painting and the padded panels, kept beside the paint colour
for ob in obs:
    nm=ob.data.materials[0].name; src=LED['mayto']+LED['maytb'] if nm=='mayface' else LED['maytr'] if nm=='maycloth' else None
    if not src: continue
    L_=np.array(src,np.float32); q=np.empty(len(ob.data.vertices)*3,np.float32); ob.data.vertices.foreach_get('co',q); q=q.reshape(-1,3); E=np.zeros(len(q)); big=.035 if nm=='mayface' else .05
    for i in range(0,len(q),2000): r2=((q[i:i+2000,None]-L_[None])**2).sum(-1); E[i:i+2000]=(1/(r2+.012)*np.exp(-r2*2.2)).sum(1)
    E=E*big*.06; a=ob.data.color_attributes['tint']; c=np.empty(len(q)*4,np.float32); a.data.foreach_get('color',c); c=c.reshape(-1,4); c[:,3]=np.clip(E/(1+E),0,1); a.data.foreach_set('color',c.ravel()); print('LIGHT',nm,np.percentile(c[:,3],[10,50,90]).round(2))
for n,(x,y) in {'FL':(3.45,1.12),'FR':(3.45,-1.12),'RL':(-3.65,1.10),'RR':(-3.65,-1.10),'RL2':(-2.25,1.10),'RR2':(-2.25,-1.10),'RL3':(-4.75,1.10),'RR3':(-4.75,-1.10)}.items(): wheel(n,x,y,.53,.34,rim=(.55,.52,.48))
bpy.context.view_layer.update()
print('TRIS',sum(len(p.vertices)-2 for o in sc.objects if o.type=='MESH' for p in o.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath='/root/work/out/mayan_raw.blend')

