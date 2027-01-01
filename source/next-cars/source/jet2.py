# ================================================================ windscreen
FR=(.30,.30,.29)
def pane(q,both=(1,-1),o=.012,g=.045): # glass a little inside its dark frame
    c=(sum(p[0] for p in q)/4,sum(p[1] for p in q)/4); patch('jetglass',q,.004,FR,5,3,both); qi=[(p[0]+(c[0]-p[0])*g*1.6,p[1]+(c[1]-p[1])*g*2) for p in q]; patch('jetglass',qi,o,(.05,.065,.075),5,3,both)
pane([(-2.56,8.97),(-2.73,9.38),(-3.01,9.38),(-3.13,8.91)][::1]); pane([(-3.19,8.89),(-3.1,9.40),(-3.51,9.41),(-3.72,8.86)])
for sd in(1,-1): # front pane: corners on the hull given by height and distance from the middle
    def fp(y,z): x=onhull(y,z); a=Az(x,z); return x,a
    for m,g,o,t in(('jetglass',0,.004,FR),('jetglass',.05,.016,(.05,.065,.075))):
        G_=[];Nn=[]; nu,nv=12,6
        for i in range(nu+1):
            for j in range(nv+1):
                u,w=g+(1-2*g)*i/nu,g*1.2+(1-2.4*g)*j/nv; y=lerp(.035,lerp(1.62,1.42,w),u); z=lerp(lerp(8.90,8.86,u),lerp(9.53,9.50,u),w); x,a=fp(y,z); n=N(x,a); G_.append(m2(P(x,a)+n*o,sd)); Nn.append(m2(n,sd))
        F=[]
        for i in range(nu):
            for j in range(nv): f=(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1); F.append(f if (V(G_[f[1]])-V(G_[f[0]])).cross(V(G_[f[3]])-V(G_[f[0]])).dot(V(Nn[f[0]]))>0 else f[::-1])
        b.tint=t; b.add(m,G_,F,nor=Nn)
    b.tint=(.05,.05,.05); b.rod([V(m2(P(*fp(.10,8.865))+np.array([.03,0,.01]),sd)),V(m2(P(*fp(.62,9.16))+np.array([.05,0,.035]),sd))],.010,m='jetblk',n=4)
for x in(-7.29,-7.79): # the two upper windows left in front of the open deck
    for sd in(1,-1):
        for m,s_,o,t in(('jetpaint',1.12,.003,(.45,.45,.43)),('jetwin',1,.006,(.05,.06,.07))):
            q=[(lambda a_:m2(P(x+u*s_,a_)+N(x+u*s_,a_)*o,sd))(Az(x+u*s_,8.92+w*s_)) for u,w in rrect(.27,.37,.10)]; b.tint=t; b.fan(m,q,(x,0,8.92),uv=[(x,0)]*len(q))
# lines of light above and below the windows, straight along both sides
for z in(6.405,5.645):
    for sd in(1,-1):
        X=[x for x in np.arange(-38.3,1.4,.62)]+[1.4]; vs=[];nn=[]; uv=[]
        for x in X:
            for d in(-.016,.016): a=Az(x,z+d); vs.append(m2(P(x,a)+N(x,a)*.02,sd)); nn.append(m2(N(x,a),sd)); uv.append((x,.25 if z>6 else .75))
        F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(X)-1) if not(D3[0]<(X[i]+X[i+1])/2<D3[1]) or 1]; q=[V(vs[c]) for c in F[0]]; F=F if (q[1]-q[0]).cross(q[3]-q[0]).dot(V(nn[0]))>0 else [f[::-1] for f in F]; b.tint=(1,1,1); b.add('jetled',vs,F,uv,nor=nn); LED+=[V(vs[2*i]) for i in range(0,len(X),2)]
for sd in(1,-1): # portholes, clips, vents, blades
    for x,z in((-15.2,4.33),(-15.2,3.95)):
        a=Az(x,z); n=V(m2(N(x,a),sd)); p=V(m2(P(x,a),sd)); b.tint=(.3,.3,.3); b.lathe('jetpaint',p+n*.002,n,[(0,.135),(.004,.115),(.004,0)],16); b.tint=(.01,.01,.01); b.lathe('jetblk',p+n*.007,n,[(0,.115),(.001,0)],16)
    for x in np.arange(-33.5,-18,3.1): # lifting eyes along the roof
        a=Az(x,8.15); n=V(m2(N(x,a),sd)); p=V(m2(P(x,a),sd)); b.tint=(.35,.35,.33); b.lathe('jetsteel',p,n,[(.006,.05),(.012,.03),(.012,0)],8)
    for x,z in((-3.6,4.55),(-3.75,4.15),(-4.0,4.35),(-10.2,4.6),(-36.6,4.3)): a=Az(x,z); n=V(m2(N(x,a),sd)); p=V(m2(P(x,a),sd)); b.tint=(.10,.10,.10); b.lathe('jetblk',p,n,[(.004,.045),(.005,0)],8)
b.tint=(.78,.78,.76); b.sh('jetpaint',[[(-28.70+.10*k,y,z) for y,z in((0,9.47),(.03,9.47),(0,9.47))] if 0 else [(-28.6-t*.32,0.035*w*(1-t*.6),9.46+t*.46) for t in(0,.5,1)] for w,k in((1,0),(-1,1))],(-28.3,0,9.6)); b.fan('jetpaint',[(-28.4,.0,9.46),(-28.95,0,9.46),(-29.02,0,9.92),(-28.86,0,9.92)],(-28.6,-5,9.7),two=True)
# ================================================================ doors: panel lines are drawn by the page; the one over the wing stands open on both sides
for sd in(1,-1):
    x0,x1=D3; pts=[P(x0,Az(x0,z)) for z in(4.96,5.65,6.37,7.07)]+[P(x1,Az(x1,z)) for z in(7.07,6.37,5.65,4.96)]; nn=[N(p[0],Az(p[0],p[2])) for p in pts]; c=V((-28.45,sd*3.1,6)); A=[V(m2(p,sd)) for p in pts]; B_=[V(m2(p-n*.16,sd)) for p,n in zip(pts,nn)]; b.tint=(.46,.48,.27)
    for i in range(8): b.fan('jetprim',[A[i],A[(i+1)%8],B_[(i+1)%8],B_[i]],(A[i]+A[(i+1)%8])*1-c)
    b.tint=(.02,.02,.022); b.fan('jetblk',[(D3[0]-.6,sd*2.4,4.9),(D3[1]+.6,sd*2.4,4.9),(D3[1]+.6,sd*2.4,7.3),(D3[0]-.6,sd*2.4,7.3)],(-28.4,-sd*9,6))
    o=V((D3[1]+.10,sd*(Y(-27.8,6)+.30),4.98)); W_d,H_d=1.02,2.05; b.tint=(.42,.45,.24) # door leaf turned inside out, in front of the opening
    b.box('jetprim',o+V((W_d/2,0,H_d/2)),(W_d,.10,H_d),None,.03); fy=sd*.052
    for i in range(6):
        for j in range(11):
            if (i in(2,3) and j in(4,5,6)): continue
            b.tint=(.045,.05,.03); b.lathe('jetblk',o+V((.11+i*.16,fy,.13+j*.178)),(0,sd,0),[(0,.055),(.002,0)],10)
    b.tint=(.36,.38,.22); b.box('jetprim',o+V((.51,fy*1.4,1.02)),(.30,.06,.50),None,.02); b.tint=(.75,.75,.72); b.rod([o+V((.40,fy*2.2,.86)),o+V((.62,fy*2.2,1.16))],.018,m='jetsteel')
# ================================================================ wings, cut short
def wsec(t): # t 0 at the hull, 1 at the cut: points from the rear spar over the top to the leading edge and back below
    c=[0,.012,.05,.12,.24,.42,.62,.82,1]; rx=lambda q:-18.42-10.5*q; tx=lambda q:-25.46-4.47*q
    ru=np.interp(c,[0,.012,.05,.12,.24,.42,.62,.82,1],[4.02,4.38,4.72,4.97,5.13,5.17,5.08,4.87,4.60]); rl=np.interp(c,[0,.012,.05,.12,.24,.42,.62,.82,1],[4.02,3.66,3.36,3.09,2.84,2.70,2.72,2.84,3.02]); tu=[4.44,4.56,4.68,4.78,4.85,4.86,4.77,4.63,4.48]; tl=[4.44,4.36,4.26,4.16,4.05,3.96,3.88,3.81,3.75]
    U=[((1-t)*rx(q)+t*tx(q),(1-t)*a+t*d) for q,a,d in zip(c,ru,tu)]; Lw=[((1-t)*rx(q)+t*tx(q),(1-t)*a+t*d) for q,a,d in zip(c,rl,tl)]; return U,Lw
Y0,Y1=2.9,10.3; yt=lambda t:3.25+(Y1-3.25)*t; TS=[-.05]+list(np.linspace(0,1,9)[1:]); ref=lambda sd:(-25,sd*6,4.1)
wz=lambda x,y:(lambda U:float(np.interp(-x,[-p[0] for p in U],[p[1] for p in U])))(wsec((y-3.25)/(Y1-3.25))[0])
for sd in(1,-1):
    S=[(yt(t),)+wsec(t) for t in TS]
    for m,r,ti in(('jetalu',(0,4),(.62,.64,.66)),('jetpaint',(3,9),(.56,.58,.60))): b.tint=ti; b.sh(m,[[(x,sd*y,z) for x,z in U[r[0]:r[1]]] for y,U,_ in S],ref(sd))
    for m,r,ti in(('jetalu',(0,3),(.56,.58,.60)),('jetgrey',(2,9),(.52,.535,.52))): b.tint=ti; b.sh(m,[[(x,sd*y,z) for x,z in L_[r[0]:r[1]]] for y,_,L_ in S],ref(sd))
    U,L_=wsec(1); b.tint=(.80,.80,.78); b.fan('jetpaint',[(x,sd*Y1,z) for x,z in U]+[(x,sd*Y1,z) for x,z in L_[:0:-1]],(-27,0,4.3)) # white end plate
    for q in np.linspace(.06,.94,12): 
        x=-25.46-4.47*q; zu=float(np.interp(q,[0,.012,.05,.12,.24,.42,.62,.82,1],[p[1] for p in U])); zl=float(np.interp(q,[0,.012,.05,.12,.24,.42,.62,.82,1],[p[1] for p in L_])); b.tint=(.42,.42,.41); [b.rivet('jetsteel',(x,sd*(Y1+.001),z),(0,sd,0),.016) for z in(zu-.05,zl+.05)]
    # rear spar: brown web with uprights, flanges above and below
    A=[];
    for t in np.linspace(-.02,1,3): U,L_=wsec(t); A.append([(U[-1][0]-.01,sd*yt(t),U[-1][1]),(L_[-1][0]-.01,sd*yt(t),L_[-1][1])])
    b.tint=(.30,.18,.11); b.sh('jetpaint',A,(-20,sd*6,4)); BR=(.36,.24,.16)
    a0,a1,b0,b1=[V(p) for p in(A[0][0],A[-1][0],A[0][1],A[-1][1])]; b.tint=(.42,.33,.22); b.bar(a0,a1,.10,.09,'jetpaint'); b.bar(b0,b1,.10,.09,'jetpaint')
    for i in range(15): t=(i+.6)/15.2; p,q=a0.lerp(a1,t),b0.lerp(b1,t); b.tint=tuple(c*rr(.75,1.25) for c in BR); b.bar(p-V((.04,0,.05)),q-V((.04,0,-.05)),.045,.075,'jetpaint',up=(1,0,0))
    b.tint=(.44,.46,.42); b.bar(a0.lerp(a1,.02)-V((.09,0,.16)),a0.lerp(a1,.96)-V((.09,0,.14)),.05,.05,'jetpaint')
    # lamps in the leading edge and the hatch left open below it
    for x,z in((-20.75,4.22),(-21.65,4.30)):
        t=.27 if x>-21 else .40; U,L_=wsec(t); p=V((U[1][0]*.5+U[2][0]*.5+.02,sd*yt(t),(U[1][1]+U[2][1])/2+.02)); n=V((.80,sd*.42,.42)).normalized(); u=n.cross(Z_).normalized(); w=u.cross(n); p=p+n*.045; q=[p+u*(.26*math.cos(k*pi/8))+w*(.15*math.sin(k*pi/8)) for k in range(16)]; b.tint=(.03,.035,.045); b.fan('jetglass',q,p-n); b.tint=(.45,.45,.46); b.tube('jetsteel',q,.016,5,closed=True)
    cs=[0,.012,.05,.12,.24,.42,.62,.82,1]
    def low(t,c,o=.012): L_=wsec(t)[1]; return V((np.interp(c,cs,[p[0] for p in L_]),sd*yt(t),np.interp(c,cs,[p[1] for p in L_])-o))
    b.tint=(.012,.012,.013); b.sh('jetblk',[[low(lerp(.18,.36,i/6),lerp(.13,.30,j/6)) for j in range(7)] for i in range(7)],ref(sd)); b.tint=(.40,.41,.40); b.tube('jetsteel',[low(lerp(.18,.36,i/6),.13) for i in range(7)]+[low(.36,lerp(.13,.30,i/6)) for i in range(1,7)]+[low(lerp(.36,.18,i/6),.30) for i in range(1,7)]+[low(.18,lerp(.30,.13,i/6)) for i in range(1,6)],.018,4,closed=True)
    # the walkway and its railing: curved ribs with holes along the front spar and round the end, dark tubes between
    fx=lambda y:np.interp(y,[3.4,10.0],[-21.15,-26.75]); W_=[(fx(y),y) for y in np.linspace(4.0,9.98,8)]; back=[(-28.0,10.05),(-29.35,10.02)]; side_=[(-29.75,9.2),(-29.6,7.9),(-29.45,6.7)]
    b.tint=(.30,.31,.32); nd=9; b.sh('jetfloor',[[(fx(y)-.06,sd*y,wz(fx(y)-.06,y)+.035),(lerp(fx(y),-29.4,.5),sd*y,wz(lerp(fx(y),-29.4,.5),y)+.035),(-29.0-.8*(y-3.3)/7,sd*y,wz(-29.0-.8*(y-3.3)/7,y)+.03)] for y in np.linspace(3.3,10.1,nd)],(-26,sd*6,0))
    P_=W_+back+side_; tops=[]
    for i,(x,y) in enumerate(P_):
        a,c=P_[max(0,i-1)],P_[min(len(P_)-1,i+1)]; d=V((c[0]-a[0],sd*(c[1]-a[1]),0)).normalized(); o=V((d.y,-d.x,0)); o=o if o.dot(V((x+26.5,sd*(y-6),0)))>0 else -o; tops.append((V((x,sd*y,wz(x,y)+.02)),o)); ribpost(tops[-1][0],1.10,o,W=.17,bend=.07)
    st=V((-20.55,sd*3.38,wz(-21,3.4)+.02)); en=V((-29.55,sd*5.35,5.0))
    for h,q in((1.05,.026),(.55,.017)): b.tint=(.09,.09,.095); b.rod([st+Z_*(h)]+[p+Z_*h+o*(.02+.05*(h<1)) for p,o in tops]+[en+Z_*h],q,m='jetsteel',n=6)
    b.rod([st+Z_*1.05,st+Z_*.3+V((-.5,sd*.35,0))],.02,m='jetsteel',n=5)
    # white landing by the open door
    q=[(-27.0,3.12),(-29.75,3.12),(-29.75,5.35),(-27.0,5.35)]; b.tint=(.42,.42,.41); slab('jetpaint',[(x,sd*y) for x,y in q],4.99,.10,(.60,.60,.58)); b.tint=RAIL
    for x,y in((-29.7,5.3),(-29.7,3.3)): b.bar((x,sd*y,4.9),(x,sd*y,6.05),.06,.06,'jetpaint',up=(1,0,0))
    for h in(5.50,6.05): b.bar((-29.7,sd*3.28,h),(-29.7,sd*5.33,h),.055,.055,'jetpaint'); b.bar((-29.7,sd*5.3,h),(-28.6,sd*5.3,h),.055,.055,'jetpaint')
    b.bar((-28.6,sd*5.3,4.9),(-28.6,sd*5.3,6.05),.055,.055,'jetpaint',up=(1,0,0)); 
    for x in(-29.4,-28.3,-27.2): b.tint=(.30,.18,.11); b.fan('jetpaint',[(x,sd*3.1,4.88),(x,sd*5.2,4.88),(x,sd*5.2,wz(max(x,-28.9),5.2)),(x,sd*3.1,3.6)],(x-3,sd*4,4),two=True)
    # torn patch behind the wing where the rear fairing was
    b.tint=(.10,.11,.12); q=[(-29.2,3.98),(-29.4,4.30),(-31.2,4.12),(-32.5,3.98),(-33.5,3.86),(-33.55,3.62),(-32.3,3.55),(-31.0,3.42),(-30.1,3.62)]; b.fan('jetblk',[m2(P(x,Az(x,z))+N(x,Az(x,z))*.03,sd) for x,z in q],(-31,0,4))
# ================================================================ landing gear. World heights from here on (z on the ground = 0)
b.tilt=False; X=lambda x:x+SH; TYR=(.115,.110,.105); STR=(.42,.42,.41)
def tyre(w,o,sd,R,W,rim=(.40,.40,.39),n=28,gro=4,m='jetrub'):
    a=(0,sd,0); h=W/2; pr=[(-h*.70,R*.52),(-h*.95,R*.62),(-h,R*.76),(-h*.93,R*.89),(-h*.72,R*.965)]
    for i in range(gro+1):
        u=-h*.72+1.44*h*i/gro; v=lambda c:R*(1-.028*(c/h)**2)
        if i: pr+=[(u-.012,v(u)-.013),(u-.008,v(u))] if i<gro else []
        if i<gro: pr+=[(u+.008,v(u)),(u+1.44*h/gro-.016,v(u+1.44*h/gro))]
    pr+=[(h*.72,R*.965),(h*.93,R*.89),(h,R*.76),(h*.95,R*.62),(h*.70,R*.52)]; w.tint=TYR; w.lathe(m,o,a,pr,n)
    w.tint=rim
    for s_,q in((1,sd),(-1,-sd)): w.lathe('jetsteel',o,(0,q,0),[(h*.74,R*.53),(h*.60,R*.50),(h*.38,R*.44),(h*.42,R*.36),(h*.34,R*.22),(h*.78,R*.19),(h*.82,R*.10),(h*.82,0)],18)
    V0=V(o)
    for k in range(8): t=k*pi/4+.2; w.tint=(.03,.03,.03); [w.lathe('jetblk',V0+V((math.cos(t)*R*.40,q*(h*.405),math.sin(t)*R*.40)),(0,q,0),[(.004,R*.045),(.005,0)],6) for q in(1,-1)]
wh={}
def wheelx(name,x,y,sd,R=.62,W=.40,**k):
    e=empty('wheel_'+name,(x,y,R)); key=(R,W,sd,str(k))
    if key in wh:
        for o in wh[key]: c=o.copy(); c.parent=e; c.name=o.name.replace('wheel','wheel'+name); sc.collection.objects.link(c)
    else: w=H(); tyre(w,(0,0,0),sd,R,W,**k); wh[key]=w.make('wheel',parent=e)
def strut(a,c,r,tint=STR,m='jetsteel',n=10): b.tint=tint; b.rod([a,c],r,m=m,n=n)
xn=X(-5.23)
for sd,q in((1,'L'),(-1,'R')): wheelx('F'+q,xn,sd*.45,sd)
strut((xn,-.42,.62),(xn,.42,.62),.075); strut((xn+.02,0,.66),(xn+.16,0,2.95),.12); strut((xn+.02,0,.66),(xn+.10,0,1.65),.085,(.72,.72,.72)); 
for sd in(1,-1): strut((xn+.12,sd*.10,2.1),(xn+1.15,sd*.42,2.85),.055); b.tint=STR; b.bar((xn-.18,sd*.07,.80),(xn-.42,sd*.05,1.22),.05,.09,'jetsteel'); b.bar((xn-.42,sd*.05,1.22),(xn-.10,sd*.07,1.68),.05,.09,'jetsteel'); b.tint=(.50,.51,.50); b.fan('jetgrey',[(xn-1.0,sd*.62,2.62),(xn+.95,sd*.62,2.72),(xn+.85,sd*.74,2.18),(xn-.85,sd*.74,2.10)],(xn,sd*5,2.4),two=True)
b.tint=(.012,.012,.013); b.box('jetblk',(xn,0,2.72),(2.0,1.2,.10),None,.01); b.tint=(.62,.62,.62); b.lathe('jetsteel',(xn+.27,0,1.5),(1,0,0),[(0,.09),(.07,.10),(.075,0)],14)
CG=(.13,.13,.135)
def bogie(name,xc,yc,sd,top,lean=(0,0),brace=()):
    for i,dx in enumerate((.735,-.735)):
        for j,dy in enumerate((.56,-.56)): wheelx('R'+name[1]+(str(i*2+j+(4 if name[0]=='B' else 0)) if i*2+j+(name[0]=='B') else ''),xc+dx,yc+dy,1 if dy>0 else -1,n=24)
        strut((xc+dx,yc-.52,.62),(xc+dx,yc+.52,.62),.07); b.tint=(.30,.30,.30); [b.lathe('jetsteel',(xc+dx,yc+q*.27,.62),(0,q,0),[(-.02,.20),(.10,.20),(.12,.15),(.12,0)],14) for q in(1,-1)]
    b.tint=STR; b.bar((xc-.86,yc,.64),(xc+.86,yc,.64),.17,.24,'jetsteel',bev=.04); T_p=V((xc+lean[0],yc+lean[1],top)); B_p=V((xc,yc,.70)); M_=B_p.lerp(T_p,.40); strut(B_p,M_,.105,(.68,.68,.68),n=14); strut(M_,T_p,.165,n=14); b.tint=(.33,.33,.33); d=(T_p-B_p).normalized(); b.lathe('jetsteel',M_,d,[(-.06,.0),(-.06,.185),(.05,.185),(.07,.165)],14); b.lathe('jetsteel',B_p.lerp(T_p,.72),d,[(-.05,.165),(-.04,.19),(.04,.19),(.05,.165)],14)
    b.tint=STR; k=V((-.42,0,1.18)); [b.bar(B_p+V((-.14,q*.07,.05)),V((xc,yc,0))+k+V((0,q*.05,0)),.05,.10,'jetsteel') for q in(1,-1)]; [b.bar(V((xc,yc,0))+k+V((0,q*.05,0)),M_+V((-.12,q*.07,.05)),.05,.10,'jetsteel') for q in(1,-1)]
    for p,q,r in brace: strut(V((xc,yc,0))+V(p),V((xc,yc,0))+V(q),r)
    b.tint=(.05,.05,.05); b.rod([T_p+V((.18,.05,-.1)),M_+V((.22,.05,.1)),M_+V((.20,.12,-.4)),B_p+V((.4,.10,.18))],.018,m='jetblk',n=5)
    a,c=1.78,1.20 # the cage that keeps people away from the wheels
    cs=[(xc+a,yc+c),(xc-a,yc+c),(xc-a,yc-c),(xc+a,yc-c)]; b.tint=CG
    for z in(.16,.55,.93,1.29):
        for p,q in zip(cs,cs[1:]+cs[:1]): b.bar((p[0],p[1],z),(q[0],q[1],z),.045,.045,'jetsteel')
    for p,q in zip(cs,cs[1:]+cs[:1]):
        for t in(0,.5): b.bar((lerp(p[0],q[0],t),lerp(p[1],q[1],t),.13),(lerp(p[0],q[0],t),lerp(p[1],q[1],t),1.31),.045,.045,'jetsteel',up=(1,0,0))
xw,xb_=X(-30.3),X(-33.37)
for sd,q in((1,'L'),(-1,'R')):
    bogie('R'+q,xw,sd*5.5,sd,4.25,(1.35,sd*-.04),[((.25,-sd*.05,1.9),(1.85,-sd*3.3,3.75),.09),((.85,-sd*.05,3.0),(1.85,-sd*2.6,3.8),.07),((.45,0,2.4),(-.5,-sd*3.6,3.75),.06)])
    bogie('B'+q,xb_,sd*1.92,sd,3.8,(.05,0),[((.0,0,1.6),(1.45,-sd*.3,3.4),.085),((.0,0,1.6),(-1.1,sd*.1,3.5),.07),((.05,0,1.9),(.1,-sd*1.3,2.95),.06)])

# ================================================================ sound: hanging boxes on both sides... the wall under the belly
def tiltz(x,z): return z-TH*x
for sd in(1,-1):
    for x in(-9.2,-18.1):
        zb=tiltz(x,6.96); y0=Y(x,6.96); xc=X(x); b.tint=RAIL; b.box('jetpaint',(xc,sd*(y0+.02),zb),(.22,.10,.42),None,.01); b.bar((xc,sd*(y0),zb+.10),(xc,sd*(y0+1.02),zb+.10),.10,.12,'jetpaint'); b.bar((xc,sd*(y0+.02),zb-.45),(xc,sd*(y0+.62),zb+.06),.06,.06,'jetpaint',up=(1,0,0)); b.tint=(.06,.06,.065); yc=sd*(y0+.94)
        for q in(-.05,.05): b.bar((xc+q,yc,zb+.05),(xc+q,yc,zb-.62),.02,.05,'jetsteel',up=(1,0,0))
        R=Matrix.Rotation(pi if sd>0 else 0,3,'Z')
        for i,(h,t) in enumerate(((.78,.0),(.62,.32))): 
            RR=Matrix.Rotation(sd*0+0,3,'X')@R@Matrix.Rotation(t,3,'X'); cab((xc,yc-sd*.09*i,zb-1.02-.70*i),.92,.62,h,RR,2 if i==0 else 1)
        b.tint=(.05,.05,.05); b.bar((xc-.5,yc,zb-.60),(xc+.5,yc,zb-.60),.10,.04,'jetsteel')
x0,x1=X(-13.9),X(-9.6) # subs: a row of boxes on a frame, two high, facing both sides
for sd in(1,-1):
    for i in range(4):
        for j in range(3): cab((lerp(x0,x1,(i+.5)/4),sd*.62,.62+.545*j),1.05,1.15,.53,Matrix.Rotation(pi if sd>0 else 0,3,'Z'),1)
b.tint=(.16,.16,.165)
for y in(-1.22,0,1.22): b.bar((x0-.1,y,.27),(x1+.1,y,.27),.08,.16,'jetsteel')
for x in np.linspace(x0,x1,5): b.bar((x,-1.25,.20),(x,1.25,.20),.08,.10,'jetsteel')
for x in(x0+.3,x1-.3):
    for sd in(1,-1): b.tint=(.52,.40,.03); b.fan('jetpaint',[(x-.03,sd*1.26,.3),(x+.03,sd*1.26,.3),(x+.33,sd*1.75,2.55),(x+.27,sd*1.75,2.55)],(x,0,1),two=True)
    b.tint=(.14,.14,.145); b.bar((x,-1.2,2.10),(x,1.2,2.10),.08,.08,'jetsteel'); [strut((x,q*.9,2.1),(x,q*.9,2.6),.03,(.2,.2,.2),n=6) for q in(1,-1)]
# ================================================================ stairs at the back (plane level again)
b.tilt=True; WH2=(.80,.80,.785)
def bw(a,c,w=.05,h=None,up=(0,0,1)): b.tint=WH2; b.bar(a,c,w,h or w,'jetpaint',up=up,bev=.004)
def loop(p,d,r=.20,h=.55): # rounded end of a handrail
    p,d=V(p),V(d).normalized(); b.tint=WH2; b.rod([p]+[p+d*(r*1.2*math.sin(t))-Z_*(h/2*(1-math.cos(t))) for t in np.linspace(0,pi,9)[1:]],.024,m='jetpaint',n=6)
RT=ZD+1.13
for sd in(1,-1): # platforms left and right
    y0,y1=1.44,yf-.06; xr=XR+.02; xf=-38.7
    for h in(ZD+.62,RT): bw((xr,sd*y0,h),(xr,sd*y1,h)); bw((xr,sd*y1,h),(xf,sd*(y1+.02),h)); bw((xr if sd>0 else xf-1.0,sd*y0,h),(xf-.15,sd*y0,h))
    for x,y in((xr,y0),(xr,y1),(xf,y1),(xf-.15,y0),(xr,(y0+y1)/2)): bw((x,sd*y,ZD-.1),(x,sd*y,RT),up=(1,0,0))
for h in(ZD+.62,RT): bw((-38.85,-1.44,h),(-38.85,1.44,h))
bw((-38.85,0,ZD),(-38.85,0,RT),up=(1,0,0))
def flight(a,c,wv,n,rail=1.0,sides=(1,-1)): # stairs from a (top) to c (foot); wv = half the width as a vector
    a,c,wv=V(a),V(c),V(wv); d=c-a; f=V((d.x,d.y,0)).normalized()
    for q in(1,-1): b.tint=WH2; b.bar(a+wv*q-Z_*.10,c+wv*q-Z_*.04,.05,.26,'jetpaint')
    for i in range(1,n): p=a.lerp(c,i/n); b.tint=(.62,.62,.61); b.box('jetpaint',p,(.28,2*wv.length-.04,.045),Matrix((f,Z_.cross(f),Z_)).transposed(),.004); b.tint=WH2; b.box('jetpaint',p+f*.13-Z_*.02,(.02,2*wv.length-.04,.07),Matrix((f,Z_.cross(f),Z_)).transposed(),.003)
    for q in sides:
        o=wv*(1.04*q); A,C_=a+o+f*.10,c+o-f*.10; bw(A+Z_*rail,C_+Z_*rail); bw(A+Z_*(rail*.5),C_+Z_*(rail*.5),.04)
        k=max(3,round(d.length/1.15))
        for i in range(k+1): p=A.lerp(C_,i/k); bw(p-Z_*.12,p+Z_*rail,.045,up=tuple(f))
        loop(A+Z_*rail,-f); loop(C_+Z_*rail,f)
flight((-39.95,-1.30,ZD),(-39.95,.95,ZL+.02),(.46,0,0),10)
zg=lambda x:TH*x # the ground in the plane's own level
b.tint=(.60,.60,.59)
flight((XR-.02,1.30,ZL),(-44.15,1.30,zg(-44.15)+.10),(0,.52,0),15)
for sd in(1,-1): # wheels and props of the loose stairs
    for x in(-41.95,-43.05): 
        g=zg(x); y=1.30+sd*.46; bw((x+.12,y,g+.86+(x+43.05)*.95),(x,y,g+.16),.05,up=(1,0,0)); b.tint=(.10,.10,.10); b.lathe('jetrub',(x,y,g+.125),(0,1,0),[(-.035,0),(-.035,.09),(-.025,.125),(.025,.125),(.035,.09),(.035,0)],16); b.tint=(.32,.10,.06); b.lathe('jetpaint',(x,y,g+.125),(0,1,0),[(-.04,0),(-.04,.07),(.04,.07),(.04,0)],12)
    bw((-41.95,1.30+sd*.46,zg(-42)+.35),(-43.05,1.30+sd*.46,zg(-43)+.35),.04)
b.tint=(.50,.03,.02); b.lathe('jetpaint',(-43.0,1.95,zg(-43)+.45),Z_,[(0,0),(0,.07),(.32,.07),(.38,.03),(.42,.03),(.42,0)],12) # fire extinguisher
def text(t,o,u,h,tint,m='jetblk',face=None): # letters cut from Blender's own font
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.align_x='CENTER'; c.align_y='CENTER'; c.size=h; c.resolution_u=2; c.space_line=.95; ob=bpy.data.objects.new('t',c); sc.collection.objects.link(ob); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); o,u=V(o),V(u); vs=[o+u*v.co.x+Z_*v.co.y for v in me.vertices]; F=[tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(ob); b.tint=tint; b.add(m,vs,F,smooth=False)
    q=[vs[i] for i in F[0]]; f=face
    if (q[1]-q[0]).cross(q[2]-q[0]).dot(V(f))<0: b.p[m][1][-len(F):]=[g[::-1] for g in b.p[m][1][-len(F):]]
for y,t in((2.12,'Enter At\nOwn Risk'),(-1.92,'You Will\nBe Filmed')): b.tint=(.78,.55,.05); b.box('jetsign',(XR-.03,y,ZD+.86),(.012,.80,.62),None,.003); text(t,(XR-.0375,y,ZD+.86),(0,-1,0),.17,(.02,.02,.02),'jetsign',(-1,0,0))
# ================================================================ the tow tractor in front: its own object, so it can turn
b2=J(); b2.tilt=False; YEL=(.68,.255,.008); bb=b; b=b2
xt=lambda x:x # own zero: middle of its rear axle... metres forward of the tow point
def yb(c,s,R=None,bev=.02,t=YEL,m='jetyel'): b.tint=t; b.box(m,c,s,R,bev)
L0=1.05 # rear end, forward of the nose gear
FX,RX=L0+4.35,L0+1.35
yb((L0+2.55,0,.82),(5.0,1.05,.42),t=(.10,.10,.10),m='jetsteel'); yb((L0+5.42,0,.86),(.24,2.80,.66),bev=.03) # chassis, front plate
for sd in(1,-1):
    prof=[(FX+1.08,.62),(FX+1.08,1.20),(FX+.62,1.62),(FX-.30,1.66),(FX-.72,1.20),(FX-.66,.62)] # wing over the front wheel
    ins=[(FX+.62,.62),(FX+.60,1.02),(FX+.30,1.28),(FX-.30,1.28),(FX-.55,1.02),(FX-.55,.62)]
    for y in(1.36,.72): 
        for k in range(5): b.tint=YEL; b.fan('jetyel',[(prof[k][0],sd*y,prof[k][1]),(prof[k+1][0],sd*y,prof[k+1][1]),(ins[k+1][0],sd*y,ins[k+1][1]),(ins[k][0],sd*y,ins[k][1])],(FX,sd*(0 if y>1 else 9),1))
    for k in range(5): b.tint=(.60,.33,.07) if k==1 else YEL; b.fan('jetyel',[(prof[k][0],sd*.72,prof[k][1]),(prof[k+1][0],sd*.72,prof[k+1][1]),(prof[k+1][0],sd*1.36,prof[k+1][1]),(prof[k][0],sd*1.36,prof[k][1])],(FX,sd,1.)); b.tint=(.05,.045,.04); b.fan('jetblk',[(ins[k][0],sd*.72,ins[k][1]),(ins[k+1][0],sd*.72,ins[k+1][1]),(ins[k+1][0],sd*1.36,ins[k+1][1]),(ins[k][0],sd*1.36,ins[k][1])],(FX,sd,9.) if k==2 else (FX+(5 if k<2 else -5),sd,1.5) if 0 else (FX,sd,3 if k in(1,2,3) else 1))
    yb((L0+1.35,sd*1.16,1.18),(2.5,.42,.10),t=YEL); yb((L0+.16,sd*1.16,.86),(.12,.42,.60)); yb((L0+2.62,sd*1.10,.86),(.75,.50,.80)) # rear wing, step box
    yb((FX+.86,sd*1.02,1.47),(.10,.22,.20),t=(.045,.045,.045),m='jetblk'); b.tint=(1,1,1); b.box('jetlamp',(FX+.918,sd*1.02,1.47),(.012,.17,.15),None,.004)
    for z in(1.0,1.28): b.tint=(.35,.15,.02); b.box('jetsteel',(L0+2.70,sd*1.37,z-.2),(.30,.05,.04),None,.005)
    for x in(FX+.9,FX+.3): b.tint=(.30,.16,.05); b.lathe('jetsteel',(x,sd*1.05,1.645 if x<FX+.5 else 1.36),Z_,[(0,.03),(.03,.03),(.03,0)],8)
# bonnet and grille
yb((FX+.22,0,1.52),(1.30,1.34,1.12),bev=.05); b.tint=(.030,.027,.022); b.box('jetblk',(FX+.875,0,1.50),(.02,1.12,.92),None,.004)
for i in range(26): b.tint=(.20,.11,.04); b.box('jetsteel',(FX+.893,-.54+i*.0432,1.50),(.022,.012,.90),None,.002)
yb((FX+.89,0,1.99),(.05,1.30,.07)); yb((FX+.89,0,1.01),(.05,1.30,.08)); [yb((FX+.89,q*.62,1.5),(.05,.07,1.0)) for q in(1,-1)]
yb((FX+.18,0,2.085),(1.16,1.16,.02),t=(.52,.40,.24),bev=.005)
b.tint=(.07,.06,.055); b.box('jetsteel',(FX+1.24,0,.74),(.14,.30,.26),None,.04); b.lathe('jetsteel',(FX+1.25,0,.74),(1,0,0),[(0,.09),(.14,.09),(.14,.05),(.0,.05)],14)
for q in(1,-1): b.tint=(.02,.02,.02); b.lathe('jetblk',(FX+1.185,q*.02+.62*q,1.02),(1,0,0),[(0,.035),(.012,.035),(.012,0)],10); b.tint=(.58,.42,.20); b.box('jetyel',(FX+1.187,q*.95,.98),(.004,.42,.10),None,.001)
# cab: posts, roof, glass
cx0,cx1=L0+2.10,FX-.42; zb0,zb1=1.30,2.70; cw=1.16
yb(((cx0+cx1)/2,0,1.32),(cx1-cx0,2*cw,.72),bev=.03); yb(((cx0+cx1)/2-.02,0,2.70),(cx1-cx0+.16,2*cw+.10,.09),bev=.03)
for sd in(1,-1):
    for x,x2 in((cx1-.03,cx1-.16),(cx0+.03,cx0+.03),((cx0+cx1)/2+.42,(cx0+cx1)/2+.36)): b.tint=YEL; b.bar((x,sd*(cw-.04),1.64),(x2,sd*(cw-.07),2.68),.07,.09,'jetyel',up=(1,0,0))
    for (a,c) in((cx0+.08,(cx0+cx1)/2+.36),((cx0+cx1)/2+.46,cx1-.12)): b.tint=(.10,.12,.12); b.fan('jetglass',[(a,sd*(cw-.05),1.74),(c,sd*(cw-.05),1.74),(c-(.08 if c>cx1-.3 else 0),sd*(cw-.08),2.62),(a,sd*(cw-.08),2.62)],((cx0+cx1)/2,0,2.2))
    b.tint=(.42,.20,.015); b.box('jetyel',((cx0+cx1)/2-.1,sd*(cw+.006),1.33),(.92,.012,.60),None,.004); b.tint=(.05,.05,.05); b.box('jetblk',(cx0+.35,sd*(cw+.02),1.50),(.14,.02,.04),None,.004)
for q in(1,-1): b.tint=(.10,.12,.12); b.fan('jetglass',[(cx1-.02,q*.05,1.76),(cx1-.02,q*(cw-.11),1.76),(cx1-.14,q*(cw-.13),2.62),(cx1-.14,q*.05,2.62)],(cx0,0,2.2))
b.tint=YEL; b.bar((cx1-.02,0,1.66),(cx1-.15,0,2.68),.06,.07,'jetyel',up=(1,0,0)); b.tint=(.05,.05,.052); b.box('jetblk',(cx0+.02,0,2.15),(.04,2*cw-.1,1.0),None,.01)
b.tint=(.04,.04,.042); b.torus('jetblk',(cx1-.42,.55,1.98),(.7,0,.7),.20,.016,18,5); b.box('jetblk',(cx0+.50,.55,1.86),(.50,.55,.14),None,.04); b.box('jetblk',(cx0+.28,.55,2.10),(.12,.52,.46),None,.04)
# dark generator box with louvres behind the cab
yb((L0+1.02,0,2.02),(1.72,1.86,1.52),t=(.045,.05,.052),m='jetpaint',bev=.03)
for sd in(1,-1):
    for i in range(9): b.tint=(.09,.095,.10); b.box('jetpaint',(L0+.78,sd*.94,1.62+i*.10),(.62,.03,.05),Matrix.Rotation(sd*.5,3,'X'),.003)
    b.tint=(.6,.6,.6); b.box('jetpaint',(L0+1.45,sd*.935,2.45),(.14,.006,.18),None,.001)
b.tint=(.14,.14,.14); b.bar((0.10,0,.66),(L0+.35,0,.78),.14,.14,'jetsteel'); [b.bar((.05,q*.32,.62),(L0*.75,0,.72),.07,.07,'jetsteel') for q in(1,-1)]
for sd in(1,-1):
    for x in(FX,RX): tyre(b,(x,sd*1.08,.60),sd,.60,.36,rim=(.46,.24,.03),n=24,gro=3)
tug=empty('body_tug',(xn,0,0)); b.make('body_tug',parent=tug); b=bb
empty('steer',(X(-3.3),.55,tiltz(-3.3,8.55)))
for s,q in((1,'L'),(-1,'R')): empty('head_'+q,(xn+FX+.95,1.02*s,1.47))
