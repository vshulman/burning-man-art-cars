# Above and Below (2026): a crooked little house high up in a bent steel trunk, porch and balconies below, a ring fence of old beds. Sizes from the photos r109, d1502, d1501, d537. The bough points to -x, the front faces -y
from kit import *
random.seed(21);b=K();R=random;U_=R.uniform;G_=R.gauss;QL=lambda a,c,d:(a,c,d)[LOD];W=(1,1,1)
COP='cop';BL='blk';BN='brn';PN='pin';PT='pai';AL='alu';WN='win'
def q4(m,P,out,uv=None,two=False,tint=None):  # one flat face that looks towards out
    if tint:b.tint=tint
    P=[V(p) for p in P];nf=(P[1]-P[0]).cross(P[2]-P[0]);X=(P[1]-P[0]).normalized();Y=nf.normalized().cross(X);f=tuple(range(len(P)));f=f if nf.dot(V(out))>0 else f[::-1];uv=uv or [((p-P[0]).dot(X)+P[0].x,(p-P[0]).dot(Y)+P[0].z) for p in P];b.add(m,P,[f],uv,False)
    if two:b.add(m,P,[f[::-1]],uv,False)
def wire(pts,r,m=BL,tint=(.8,.8,.85),n=5,far=0):
    if LOD==2:
        if far:
            for p,q in zip(pts,pts[1:]):b.tint=tint;b.rbar(m,V(p),V(q),far,far,tint)
        return
    b.tint=tint;b.tube(m,[V(p) for p in pts],max(r,(0,.0125)[LOD]),n if LOD==0 else 7,cap=LOD==0)
# ================================================================= the trunk: cone pieces of oxidised steel, welded ring to ring, riveted along
TR=[(0,0,1.02),(.02,1.55,.97),(0,2.85,.91),(0,4.25,.86),(-.30,5.95,.85),(-.06,7.55,.76),(.52,8.62,.66),(1.36,9.36,.57),(1.78,10.25,.52)]
def frames(T):
    P=[V((x,0,z)) for x,z,_ in T];N=[]
    for i in range(len(P)):d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();N.append(Z if i==0 else d)
    return P,N
def shell(m,T,n,tint,rivets=2,bead=True,ph=0):
    P,N=frames(T);n=QL(n,20,9);D=[]
    def pt(i,a,k=1.0):y=V((0,1,0));x=y.cross(N[i]).normalized();return P[i]+(x*math.cos(a)+y*math.sin(a))*T[i][2]*k
    for i in range(len(T)-1):
        t=tuple(c*U_(.90,1.08) for c in tint);b.tint=t;L=(P[i+1]-P[i]).length;m_=QL(6,2,1);PP=[];UU=[];NN=[];ou=R.random()*3;r=(T[i][2]+T[i+1][2])/2
        for j in range(m_+1):
            s=j/m_
            for k in range(n+1):a=2*pi*k/n;p=pt(i,a).lerp(pt(i+1,a),s);c=P[i].lerp(P[i+1],s);PP.append(p);NN.append((p-c).normalized());UU.append((a*r+ou,s*L+i*.37))
        F=[(j*(n+1)+k,j*(n+1)+k+1,(j+1)*(n+1)+k+1,(j+1)*(n+1)+k) for j in range(m_) for k in range(n)];f=F[0];nf=(PP[f[1]]-PP[f[0]]).cross(PP[f[2]]-PP[f[0]]);F=F if nf.dot(NN[0])>0 else [x[::-1] for x in F];b.add(m,PP,F,UU,True,NN)
        if LOD<2 and bead:  # weld bead, pale with dust
            b.tint=tuple(c*1.35 for c in tint);b.tube(m,[pt(i+1,2*pi*k/QL(30,16,0),1.004) for k in range(QL(30,16,0))],.013,(5,7)[LOD],closed=True)
        if LOD==0:
            for s_ in range(rivets):
                a=ph+s_*2*pi/rivets+.35*(i%2);b.tint=tuple(c*1.25 for c in tint);b.tube(m,[pt(i,a,1.001).lerp(pt(i+1,a,1.001),t) for t in(0,.5,1)],.006,4,cap=False)
                k=int(L/.085)
                for j in range(k):s=(j+.5)/k;p=pt(i,a+.055).lerp(pt(i+1,a+.055),s);b.tint=tuple(c*1.25 for c in tint);b.dome(m,p,(p-P[i].lerp(P[i+1],s)),.011,.007,5)
    return pt
CT=(1,1,1);pt=shell(COP,TR,44,CT,3,ph=.9)
b.tint=(.35,.3,.3);b.lathe(COP,V((1.78,0,10.245)),(frames(TR)[1][-1]),[(0,.53),(.03,.55),(.035,.45),(.0,.44),(-.25,.40),(-.26,0)],30)
# the bough: bare steel, thinner pieces with bolted collars
BR=[(1.50,10.45,.40),(1.36,10.85,.375),(1.02,11.18,.35),(.48,11.42,.325),(-.42,11.56,.28),(-1.42,11.66,.235),(-2.0,11.72,.205),(-2.85,11.80,.165),(-3.72,12.02,.115)]
shell(AL,BR,30,(.52,.44,.37),1,ph=2.2);PB,NB=frames(BR)
for i in(4,6,7):
    b.tint=(.45,.42,.4);b.lathe(AL,PB[i]-NB[i]*.03,NB[i],[(0,BR[i][2]+.0),(0,BR[i][2]+.035),(.05,BR[i][2]+.035),(.05,BR[i][2])],26)
    for k in range(QL(10,0,0)):u=NB[i].orthogonal().normalized();w=NB[i].cross(u);a=k*pi/5;b.bolt(AL,PB[i]+(u*math.cos(a)+w*math.sin(a))*(BR[i][2]+.018)+NB[i]*.02,NB[i],.011,.014)
def coil(s0,s1,turns,r=.016,tint=(1.0,.82,.42)):  # old rope around the bough
    if LOD==2:return
    L=[0]
    for p,q in zip(PB,PB[1:]):L.append(L[-1]+(q-p).length)
    def at(l):
        i=next((i for i in range(1,len(L)) if L[i]>=l),len(L)-1);t=(l-L[i-1])/(L[i]-L[i-1]);d=NB[i-1].lerp(NB[i],t).normalized();return PB[i-1].lerp(PB[i],t),d,BR[i-1][2]*(1-t)+BR[i][2]*t
    n=int(turns*QL(13,8,0));P=[]
    for k in range(n+1):
        t=k/n;l=s0+(s1-s0)*(.5-.5*math.cos(pi*t))+.05*math.sin(k*.9);p,d,rr=at(l*L[-1]);u=V((0,1,0));w=d.cross(u).normalized();a=2*pi*turns*t;P.append(p+(u*math.cos(a)+w*math.sin(a))*(rr+r*1.1+.012*math.sin(k*2.1)))
    b.tint=tint;b.tube('rop',P,r,(6,9)[LOD],uvs=8)
coil(.14,.33,12);coil(.31,.19,7,.014,(1.1,.95,.6));coil(.47,.54,6,.014,(.8,.85,.55));coil(.06,.17,2.3,.012)
for s in(-1,1):wire([(1.1,.36*s,11.25),(1.45,.42*s,10.95),(1.9,.3*s,10.75),(2.1,.25*s,10.9)],.012,'rop',(1,.82,.42))
# branches with leaves of steel and little lamps
TIPS=[];tip=PB[-1]
def leaf(p,d,s=.11):
    d=V(d).normalized();n=d.cross(rdv()).normalized();w=d.cross(n);k=U_(.7,1.2);b.tint=(.27*k,.25*k,.24*k);a=p;e=p+d*s*1.5-Z*s*.2
    L=[a,a+d*s*.45+w*s*.42+n*s*.12,a+d*s*.95+w*s*.30+n*s*.10,e,a+d*s*.95-w*s*.30+n*s*.10,a+d*s*.45-w*s*.42+n*s*.12]
    F=[(0,1,2,3),(0,3,4,5)];b.add(AL,L,F+[f[::-1] for f in F],None,False)
rdv=lambda:V((G_(0,1),G_(0,1),G_(0,1))).normalized()
def limb(p,q,r0,r1,dep,bow):
    p,q=V(p),V(q);d=q-p;L=d.length;n=max(3,int(L/QL(.24,.45,.9)));o=(d.cross(rdv())).normalized();P=[]
    for i in range(n+1):t=i/n;P.append(p+d*t+Z*bow*math.sin(pi*t)*L+(rdv()*.035*min(1,L)+o*.05*math.sin(t*7)*L*.4)*(0 if i in(0,n) else 1))
    b.tint=(.34,.30,.265)
    if LOD==2:b.tint=(.28,.25,.22);[b.rbar(AL,a,c,max(.05,r0*1.2),max(.05,r0*1.2),(.28,.25,.22)) for a,c in zip(P,P[1:])]
    else:b.tube(AL,P,[max(.008,r0+(r1-r0)*i/n) for i in range(n+1)],QL(7,8,0) if dep else QL(9,11,0))
    if LOD==0 and dep<2:
        for i in range(1,n):b.tint=(.45,.40,.35);b.dome(AL,P[i],(0,0,1),(r0+(r1-r0)*i/n)*1.25,.012,6)
    if dep<2:
        for k in range(QL((5,3)[dep],(4,2)[dep],(1,0)[dep])):
            i=R.randint(1,n-1);t=i/n;e=(d.normalized()+rdv()*.9+Z*.25).normalized();limb(P[i],P[i]+e*L*U_(.22,.42)*(1.1-.4*t),(r0+(r1-r0)*t)*.62,.008,dep+1,U_(-.05,.12))
    if LOD<2:
        for i in range(1,n):
            if R.random()<(.35,.6,.8)[dep]*QL(1,.6,0):leaf(P[i],d.normalized()+rdv()*.9)
        leaf(q,d)
    if dep<1 or dep==1 and R.random()<.28:TIPS.append(q)
for e,r in(((-6.9,-.35,13.95),.062),((-5.95,.5,14.45),.060),((-4.55,-.7,14.35),.055),((-3.45,.25,14.1),.045),((-6.2,.75,12.8),.055),((-4.9,-.9,12.25),.045)):limb(tip-V((-.05,0,.02)),e,r,.014,0,U_(.06,.14))
b.tint=(.5,.47,.45);b.lathe(AL,tip-NB[-1]*.12,NB[-1],[(0,.12),(.02,.135),(.10,.135),(.16,.07),(.16,0)],18)
def bulb(p,r=.028,m='amb',t=(1,.72,.34)):
    b.tint=t
    if LOD==2:b.lathe(m,V(p)-Z*r*1.3,Z,[(0,.0),(r*1.3,r*1.5),(r*2.6,0)],14);return
    b.lathe(m,V(p)-Z*r,Z,[(0,0),(r*.3,r*.7),(r,r),(r*1.7,r*.7),(r*2,0)],(10,5)[LOD],sharp=70)
for p in TIPS:bulb(p,.032)
# ================================================================= scrolls of wrought iron
IR=(.95,.88,.82)
def spir(c,X,Y,r,a0,turns,rad=.009,tint=IR,n0=None):
    if LOD==2:return
    n=max(5,int(turns*QL(11,6,0)));P=[]
    for i in range(n+1):t=i/n;a=a0+2*pi*turns*t;q=r*(1-.80*t);P.append(c+X*math.cos(a)*q+Y*math.sin(a)*q)
    b.tint=tint;b.tube(BL,P,rad if LOD==0 else .013,(4,7)[LOD],cap=False)
def grille(o,X,Y,w,h,kind=0,tint=IR,rail=True):  # panel: o lower left corner, X along, Y up (may lean)
    o,X,Y=V(o),V(X),V(Y);p=lambda x,y:o+X*x*w+Y*y*h
    if LOD==2:
        for a,c in((p(0,0),p(0,1)),(p(0,1),p(1,1))):b.rbar(BL,a,c,.045,.045,tint)
        return
    b.rbar(BL,p(0,0)-Y*.05,p(0,1),.034,.034,tint);b.rbar(BL,p(0,.07),p(1,.07),.022,.022,tint);b.rbar(BL,p(0,.94),p(1,.94),.022,.022,tint)
    if kind==0:  # round shield in the middle, big C scrolls around it
        c=p(.5,.5);s=min(w*.24,h*.24);wire([c+X*math.cos(a*pi/8)*s*.8+Y*math.sin(a*pi/8)*s*1.15 for a in range(17)],.010,tint=tint)
        b.tint=tint;b.lathe(BL,c-X.cross(Y).normalized()*.008,X.cross(Y),[(0,0),(0,s*.45),(.016,s*.35),(.016,0)],12)
        for sx in(-1,1):
            for sy in(-1,1):spir(c+X*sx*w*.30+Y*sy*h*.20,X*sx,Y*sy,min(w*.17,h*.20),-2.4,1.5,tint=tint);spir(c+X*sx*w*.13+Y*sy*h*.33,X*-sx,Y*sy,min(w*.09,h*.10),-2.,1.2,tint=tint)
    elif kind==1:  # upright bars with an arch and scrolls on top
        k=max(3,int(w/.13))
        for i in range(1,k):x=i/k;wire([p(x,.07),p(x,.5+.34*math.sin(pi*x)),p(x+.03*(1 if x<.5 else -1),.62+.32*math.sin(pi*x))],.008,tint=tint,n=4)
        wire([p(t/12,.55+.37*math.sin(pi*t/12)) for t in range(13)],.011,tint=tint)
        for sx in(-1,1):spir(p(.5+.22*sx,.52),X*sx,Y,min(w*.15,.16),1.2,1.5,tint=tint)
    elif kind==2:  # oval hoops side by side
        k=max(2,int(w/.34))
        for i in range(k):
            c=p((i+.5)/k,.5);wire([c+X*math.cos(a*pi/7)*w/k*.42+Y*math.sin(a*pi/7)*h*.40 for a in range(15)],.009,tint=tint);spir(c+Y*h*.14,X,Y,w/k*.24,-1.6,1.4,tint=tint);spir(c-Y*h*.16,X*-1,Y*-1,w/k*.24,-1.6,1.4,tint=tint)
            wire([p(i/k,.07),p(i/k,.94)],.008,tint=tint,n=4)
    else:  # scattered curls, sunrise of bars
        for i in range(int(w/.16)+1):
            a=pi*(i+.5)/(int(w/.16)+1);wire([p(.5,.07),p(.5+.46*math.cos(a),.07+.84*math.sin(a))],.008,tint=tint,n=4)
        wire([p(.5+.48*math.cos(pi*t/12),.07+.86*math.sin(pi*t/12)) for t in range(13)],.010,tint=tint)
        for sx in(-1,1):spir(p(.5+.38*sx,.80),X*-sx,Y,min(w*.11,.12),0,1.5,tint=tint)
    if LOD==0:
        for k in range(2):leaf(p(U_(.15,.85),U_(.25,.8)),rdv(),.07)
def railing(P,h,lean=0,top=True,c=None,kinds=(0,3,1,2)):  # grilles along a line of corners, each side leans outward a little
    P=[V(p) for p in P];k=0
    for p,q in zip(P,P[1:]):
        L=(q-p).length;X=(q-p)/L;n=max(1,round(L/1.15));out=Z.cross(X);Y=(Z+out*lean).normalized()
        if c is not None and (p-V(c)).dot(out)<0:Y=(Z-out*lean).normalized()
        for i in range(n):grille(p+X*(L*i/n+.02),X,Y,L/n-.04,h,kinds[k%len(kinds)]);k+=1
        if top:b.rbar(PN if top==2 else BL,p+Y*(h+.03)-X*.05,q+Y*(h+.03)+X*.05,.085,.035,(.55,.42,.36))
def floor(poly,z,t=.035,w=.14,m=PN,tint=(.8,.76,.72),rim=.14,ax=0):  # boards cut to an outline, with a black steel rim
    poly=[V((*p,0)) for p in poly];y0,y1=min(p[1-ax] for p in poly),max(p[1-ax] for p in poly)
    def cut(c):
        xs=[]
        for p,q in zip(poly,poly[1:]+poly[:1]):
            a,d=p[1-ax],q[1-ax]
            if (a>c)!=(d>c):xs.append(p[ax]+(q[ax]-p[ax])*(c-a)/(d-a))
        return (min(xs),max(xs)) if len(xs)>1 else None
    n=int((y1-y0)/w) if LOD<2 else 0
    if n:
        for i in range(n):
            c=y0+(i+.5)*(y1-y0)/n;r=cut(c)
            if not r:continue
            k=U_(.72,1.1);mid=(r[0]+r[1])/2;sz=(r[1]-r[0],(y1-y0)/n-.008,t);o=(mid,c,z)
            if ax:sz=(sz[1],sz[0],t);o=(c,mid,z)
            b.rbox(m,V(o),sz,None,tuple(k*a for a in tint),.004)
    q4(m if LOD==2 else BL,[p+Z*(z-.03 if LOD<2 else z+.02) for p in poly],(0,0,-1) if LOD<2 else (0,0,1),tint=(.5,.5,.5) if LOD<2 else tint)
    for p,q in zip(poly,poly[1:]+poly[:1]):b.rbar(BL,p+Z*(z-rim/2+.01),q+Z*(z-rim/2+.01),.05,rim,(.9,.9,.95))
    return poly
# ================================================================= the deck up in the tree and its bracket
ZD=12.12;DK=[(-1.60,-1.42),(2.55,-1.42),(3.42,-.72),(3.42,.72),(2.55,1.42),(-1.60,1.42)];floor(DK,ZD)
if LOD<2:
    for x in(-1.0,0,.9,1.8,2.7):b.rbar(BL,V((x,-1.38,ZD-.13)),V((x,1.38,ZD-.13)),.05,.10,(.9,.9,.95))
    for y in(-.6,.6):b.rbar(BL,V((-1.55,y,ZD-.16)),V((3.38,y,ZD-.16)),.05,.10,(.9,.9,.95))
railing([(*DK[0],ZD),(*DK[1],ZD),(*DK[2],ZD),(*DK[3],ZD),(*DK[4],ZD),(*DK[5],ZD)],1.0,.09,2,(1,0,ZD),(2,0,1,3,1,2,3,0,1,3))
# struts from the rim of the trunk, with crossing bars and curls between them
rg=[V((1.78+.50*math.cos(a),.50*math.sin(a),10.28-.22*math.cos(a)*.4)) for a in(-2.2,-1.1,-.4,.4,1.1,2.2)];tp=[V(p) for p in((1.45,-1.0,ZD-.18),(2.35,-1.15,ZD-.18),(3.25,-.55,ZD-.18),(3.25,.55,ZD-.18),(2.35,1.15,ZD-.18),(1.45,1.0,ZD-.18))]
for p,q in zip(rg,tp):b.rbar(BL,p,q,QL(.075,.075,.09),QL(.06,.06,.09),(.9,.9,.95))
if LOD<2:
    for i in range(5):
        for s,e in((.25,.45),(.5,.7),(.75,.95)):
            wire([rg[i].lerp(tp[i],s),rg[i+1].lerp(tp[i+1],e)],.013,BL,(.8,.8,.85),4);wire([rg[i+1].lerp(tp[i+1],s),rg[i].lerp(tp[i],e-.05)],.013,BL,(.8,.8,.85),4)
        c=(rg[i].lerp(tp[i],.6)+rg[i+1].lerp(tp[i+1],.6))/2;X=(tp[i+1]-tp[i]).normalized();spir(c,X,Z,.16,0,1.6);spir(c+Z*.35,X*-1,Z,.12,0,1.5)
    for s in(-.16,.16):wire([(2.05,s,10.3),(2.5,s,ZD)],.016)
    for i in range(6):t=(i+.5)/6;wire([(2.05+.45*t,-.16,10.3+1.8*t),(2.05+.45*t,.16,10.3+1.8*t)],.011)
# ================================================================= the little house
HX0,HX1,HY=-1.50,1.22,.98;HW=1.50;RZ=2.92;SKY=(1.0,1.30,1.36);SAND=(1.28,.94,.70);lean=lambda p:V((p[0]+.035*(p[2]-ZD),p[1]*(1+.03*(p[2]-ZD)),p[2]))
def hw(m,P,out,tint,uv=None):q4(m,[lean(p) for p in P],out,uv,tint=tint)
def wallrect(x0,x1,z0,z1,hole,side,fixed,tint_at):  # wall with a hole, split in lying bands that change colour from sand to sky
    zs=sorted({z0,z1,*[z for h in hole for z in(h[2],h[3])],*np.linspace(z0,z1,QL(9,6,3)).tolist()});
    for za,zc in zip(zs,zs[1:]):
        if zc-za<1e-4:continue
        xs=[x0]+[v for h in hole if h[2]<=za+1e-6 and h[3]>=zc-1e-6 for v in h[:2]]+[x1]
        for a,c in zip(xs[::2],xs[1::2]):
            f=(lambda u,z:(u,fixed,z)) if side=='y' else (lambda u,z:(fixed,u,z));out=(0,fixed,0) if side=='y' else (fixed-(-.14),0,0);hw(PT,[f(a,za),f(c,za),f(c,zc),f(a,zc)],out,tint_at((za+zc)/2-ZD),[(a,za),(c,za),(c,zc),(a,zc)])
mixc=lambda a,c,t:tuple(x*(1-t)+y*t for x,y in zip(a,c))
ROSE=(1.12,.78,.62);BRW=(1.15,.95,.82)   # a close photo: dusty rose at the foot, a brown shade above it, then soft blue green
skyt=lambda h:mixc(mixc(ROSE,BRW,sstep(.28,.55,h)),SKY,sstep(.58,1.30,h))
WY=[(-1.10,-.48,ZD+.10,ZD+1.36),(.02,.64,ZD+.10,ZD+1.36)];LT=(.95,.80,.58)
def window(f,x0,x1,z0,z1,n,style):  # f(x,z,out) -> place. frame, glowing panes, bars
    q4(WN,[f(x0,z0,-.05),f(x1,z0,-.05),f(x1,z1,-.05),f(x0,z1,-.05)],n,tint=(.95,.66,.36))
    w=.06
    for a,c in((( x0-.02,z0),(x0-.02,z1)),((x1+.02,z0),(x1+.02,z1)),((x0-.05,z1+.02),(x1+.05,z1+.02)),((x0-.05,z0-.02),(x1+.05,z0-.02))):b.rbar(PT,f(*a,.01),f(*c,.01),.07,.05,LT,up=n)
    if LOD==2:return
    if style=='door':
        for x in((x0+x1)/2,):b.rbar(PT,f(x,z0,0),f(x,z1,0),.05,.04,LT,up=n)
        for z in(z0+.28,z1-.30):b.rbar(PT,f(x0,z,0),f(x1,z,0),.045,.04,LT,up=n)
        k=4;h=.27
        for i in range(k):  # small crossed panes on top
            a=x0+(x1-x0)*i/k;c=x0+(x1-x0)*(i+1)/k;b.rbar(PT,f(a,z1-h,0),f(c,z1-.02,0),.014,.02,LT,up=n,bev=.003);b.rbar(PT,f(c,z1-h,0),f(a,z1-.02,0),.014,.02,LT,up=n,bev=.003)
        for x in((x0*3+x1)/4,(x0+x1*3)/4):b.rbar(PT,f(x,z0+.28,0),f(x,z1-h,0),.016,.02,LT,up=n,bev=.003)
    else:  # arches that cross each other
        for i in range(-1,4):
            c=x0+(x1-x0)*(i+.5)/3;r=(x1-x0)/3
            if 0<=i<3:P=[(c+math.cos(t*pi/10)*r*.98,(z0+z1)/2+math.sin(t*pi/10)*(z1-z0)*.47) for t in range(21)];P=[(min(x1,max(x0,x)),z) for x,z in P];b.tint=LT;b.tube(PT,[f(x,z,0) for x,z in P],.016,(6,7)[LOD],closed=False)
for s in(-1,1):
    y=s*HY;wallrect(HX0,HX1,ZD+.02,ZD+HW,WY,'y',y,skyt)
    f=lambda x,z,o,y=y,s=s:lean((x,y+s*o,z))
    for w in WY:window(f,*w,V((0,s,0)),'door')
gz=lambda y:ZD+RZ-.10-(RZ-.10-HW)*abs(y)/HY
DO=(-.36,.36,ZD+.04,ZD+1.72);GW=(-.56,.46,ZD+.52,ZD+1.38)
for x,hole,sg_ in((HX0,[GW],-1),(HX1,[DO],1)):
    wallrect(-HY,HY,ZD+.02,ZD+HW,[(h[0],h[1],h[2],min(h[3],ZD+HW)) for h in hole],'x',x,skyt)
    if sg_<0:hw(PT,[(x,-HY,ZD+HW),(x,HY,ZD+HW),(x,0,ZD+RZ-.1)],(-1,0,0),SKY,[(0,0),(2,0),(1,1.4)])
    else:
        for P in([(x,-HY,ZD+HW),(x,DO[0],ZD+HW),(x,DO[0],gz(DO[0]))],[(x,HY,ZD+HW),(x,DO[1],ZD+HW),(x,DO[1],gz(DO[1]))],[(x,DO[0],DO[3]),(x,DO[1],DO[3]),(x,DO[1],gz(DO[1])),(x,0,ZD+RZ-.1),(x,DO[0],gz(DO[0]))]):hw(PT,P,(1,0,0),SKY,[(p[1],p[2]) for p in P])
window(lambda y,z,o:lean((HX0-o,y,z)),*GW,V((-1,0,0)),'arch')
if LOD<2:  # broad board frame with ears
    for a,c,d in(((GW[0]-.10,GW[2]-.09),(GW[1]+.10,GW[2]-.09),.14),((GW[0]-.10,GW[3]+.09),(GW[1]+.10,GW[3]+.09),.14),((GW[0]-.09,GW[2]-.1),(GW[0]-.09,GW[3]+.1),.14),((GW[1]+.09,GW[2]-.1),(GW[1]+.09,GW[3]+.1),.14)):b.rbar(PT,lean((HX0-.02,*a)),lean((HX0-.02,*c)),d,.045,SAND,up=(-1,0,0))
    for y in(GW[0]-.12,GW[1]+.12):
        for z in(GW[2]-.12,GW[3]+.12):b.tint=SAND;b.lathe(PT,lean((HX0-.045,y,z)),(-1,0,0),[(0,.06),(.012,.055),(.012,0)],12)
# door: dark opening with warm light, open leaf of glass, striped post
q4(WN,[lean((HX1-.06,y,z)) for y,z in((DO[0],DO[2]),(DO[1],DO[2]),(DO[1],DO[3]),(DO[0],DO[3]))],(1,0,0),tint=(.8,.45,.16))
for a,c in(((DO[0],DO[2]),(DO[0],DO[3])),((DO[1],DO[2]),(DO[1],DO[3])),((DO[0],DO[3]),(DO[1],DO[3]))):b.rbar(PT,lean((HX1+.01,*a)),lean((HX1+.01,*c)),.08,.06,LT,up=(1,0,0))
h0=lean((HX1+.04,DO[1],DO[2]));dr=V((.80,.55,0)).normalized()
for a,c in((0,0),(.66,.66)):b.rbar(PT,h0+dr*a,h0+dr*a+Z*1.62,.07,.035,LT,up=(0,0,1))
for z in(.05,.55,1.6):b.rbar(PT,h0+Z*z,h0+dr*.66+Z*z,.07,.035,LT)
# painted vines and the little flower border
def vine(f,h,tint,k=1):
    if LOD==2:return
    P=[(.02*math.sin(i*1.1),h*i/7) for i in range(8)];n=(f(1,0)-f(0,0)).cross(f(0,1)-f(0,0))
    for s in(-1,1):
        pass
    for i in range(7):
        (x,z),(x2,z2)=P[i],P[i+1];q=[f(x-.006,z),f(x+.006,z),f(x2+.006,z2),f(x2-.006,z2)];q4(PT,q,VO[0],tint=tint)
        for s in(-1,1):
            l=.095*(1.15-i/9)*k;q4(PT,[f(x,z+.03),f(x+s*l*.55,z+.03+l*.28),f(x+s*l,z+.03+l*.95),f(x+s*l*.35,z+.03+l*.75)],VO[0],tint=tuple(c*U_(.85,1.1) for c in tint))
VO=[V((0,-1,0))];GO=(1.25,1.02,.55);CR=(1.5,1.5,1.4);DB=(.25,.50,.62)
for s in(-1,1):
    VO[0]=V((0,s,0))
    for x,h,t in((-1.34,.95,GO),(-.30,.9,DB),(-.16,.75,CR),(.80,1.0,GO),(.98,.85,DB),(1.10,.65,CR)):vine(lambda u,z,x=x,s=s:lean((x+u,s*(HY+.006),ZD+.36+z)),h,t)
VO[0]=V((-1,0,0))
for y,h,t in((-.86,1.0,GO),(-.76,.6,CR),(.70,.95,GO),(.84,.7,DB),(.60,.4,CR)):vine(lambda u,z,y=y:lean((HX0-.006,y+u,ZD+.40+z)),h,t)
VO[0]=V((1,0,0))
for y,h,t in((-.80,1.0,DB),(-.62,.7,CR),(.62,.7,CR),(.84,1.0,DB)):vine(lambda u,z,y=y:lean((HX1+.006,y+u,ZD+.3+z)),h,t)
if LOD==0:
    for i in range(15):
        y=-.92+i*.131
        for k in range(4):a=k*pi/2+.4;q4(PT,[lean((HX0-.006,y+math.cos(a+e)*.035*r,ZD+.31+math.sin(a+e)*.035*r)) for e,r in((0,.2),(-.4,.7),(0,1.1),(.4,.7))],(-1,0,0),tint=CR)
# the roof: every shingle its own, colours faded from rose, teal, grey and bare wood
RX0,RX1=-1.72,1.52;EY=1.34;EZ=1.36
def prof(t):return EY*(.86*t+.14*t**4),RZ-(RZ-EZ)*(1.13*t-.13*t**4)
SAT_=lambda c,k=.72:tuple(max(.05,sum(c)/3+(x-sum(c)/3)*k)for x in c)
SH=[(1.05,.78,.52),(.95,.66,.45),(1.15,.90,.66),(.72,.52,.40),(.62,.50,.45),(1.10,.50,.42),(1.22,.34,.38),(.42,.62,.60),(.52,.70,.66),(.82,.72,.62),(.9,.6,.38),(.60,.42,.35),(1.2,.85,.55)]
rows=QL(13,9,4)
for s in(-1,1):
    V_=[lean((x,s*(prof(t)[0]-.03),ZD+prof(t)[1]-.03)) for t in(0,.35,.7,1.045) for x in(RX0-.10,RX1+.04)];
    for i in range(3):
        for sd in(1,-1):q4(PN,[V_[2*i],V_[2*i+1],V_[2*i+3],V_[2*i+2]],(0,s*sd,sd*1.0),tint=(.5,.4,.33) if LOD<2 else (.80,.60,.48))
    if LOD==2:
        for i in range(3):q4(PN,[p+V((0,s*.03,.03)) for p in(V_[2*i],V_[2*i+1],V_[2*i+3],V_[2*i+2])],(0,s,1),tint=R.choice([(.95,.68,.52),(.85,.62,.52),(.75,.66,.58)]))
        continue
    for i in range(rows):
        t0,t1=i/rows,(i+1.45)/rows;t1=min(t1,1.02);x=RX0-U_(0,.1);wv=(.0,.03)
        while x<RX1:
            w=U_(.13,.21)*QL(1,1.5,1);x2=min(x+w,RX1+.03);rn=R.random()<.4;t1_=t1+U_(-.10,.06)/rows*2;g=lambda u,t,l:lean((u,s*(prof(t)[0]+l*.72),ZD+prof(t)[1]+l*.72));l0,l1=.004,.034+U_(0,.012);tt=R.choice(SH) if i else R.choice([(1.1,.55,.58),(1.0,.48,.55),(1.05,.62,.6)]);k=U_(.8,1.12);tt=SAT_(tuple(c*k for c in tt))
            a,c=x+.006,x2-.006
            if rn and LOD==0:B_=[(a,t1_-.28/rows),(a+(c-a)*.2,t1_),(c-(c-a)*.2,t1_),(c,t1_-.28/rows)]
            else:B_=[(a,t1_),(c,t1_)]
            T_=[g(a,t0,l0)]+[g(u,t,l1) for u,t in B_]+[g(c,t0,l0)];lo=[g(a,t0,l0-.012)]+[g(u,t,l1-.022) for u,t in B_]+[g(c,t0,l0-.012)];o_=R.random();q4(PN,T_,(0,s,1),[((p.z+o_)*1.,p.x+o_*3) for p in T_],tint=tt)
            for e in range(len(T_)-1):
                if LOD and e!=1:continue
                q4(PN,[T_[e],T_[e+1],lo[e+1],lo[e]],((T_[e]+T_[e+1])/2-sum(T_,V((0,0,0)))/len(T_)),tint=tuple(c*.6 for c in tt))
            x=x2
# ridge caps, barge boards with teal diamonds, brackets, dormers, lantern, steeple
for i in range(QL(18,9,0)):
    x=RX0+(RX1-RX0)*(i+.5)/QL(18,9,1);k=U_(.85,1.1)
    for s in(-1,1):b.rbox(PN,lean((x,s*.055,ZD+RZ+.01)),((RX1-RX0)/QL(18,9,1)*.97,.15,.02),Matrix.Rotation(-s*.85,3,'X'),(1.1*k,.56*k,.58*k),.004)
for x in(RX0+.05,RX1-.05):
    for s in(-1,1):
        for i in range(QL(6,3,1)):
            n=QL(6,3,1);p,q=prof(i/n),prof((i+1)/n);b.rbar(PT,lean((x,s*(p[0]-.03),ZD+p[1]-.10)),lean((x,s*(q[0]-.03),ZD+q[1]-.10)),.05,.13,SAND,up=(0,0,1))
    o=-1 if x<0 else 1;b.tint=(.10,1.15,1.05);q4(PT,[lean((x+o*.04,y,ZD+RZ+z)) for y,z in((0,.03),(-.12,-.20),(0,-.46),(.12,-.20))],(o,0,0),tint=(.10,1.0,.92))
if LOD<2:
    for s in(-1,1):
        for x in(-1.42,-.34,.80,1.14):
            b.rbar(PT,lean((x,s*(HY+.01),ZD+1.05)),lean((x,s*(HY+.28),ZD+1.36)),.05,.05,SAND);b.rbar(PT,lean((x,s*(HY+.02),ZD+1.02)),lean((x,s*(HY+.02),ZD+1.42)),.05,.04,SAND)
        for x in(HX0,HX1):b.rbar(PT,lean((x,s*HY,ZD)),lean((x,s*HY,ZD+HW)),.07,.07,mixc(SAND,SKY,.5))
        b.tint=(.12,.9,.85);b.lathe(PT,lean((HX0-.05,s*.95,ZD+HW-.06)),(-1,0,0),[(0,.07),(.03,.07),(.03,.035),(.045,.03),(.045,0)],12)
for s in(-1,1):  # dormers with a round eye
    x=-.05;t=.34;y,z=prof(t);c=lean((x,s*(y+.20),ZD+z+.02));f=lambda u,v,o=0:c+V((u,s*o,v));ap=.42;w_=.25
    q4(PT,[f(-w_,-.14),f(w_,-.14),f(0,ap)],(0,s,0),tint=(.95,.72,.52));bk=V((0,-s*.42,.06))
    for sd in(-1,1):
        P=[f(sd*(w_+.07),-.17,.05),f(0,ap+.05,.05),f(0,ap+.05)+bk,f(sd*(w_+.05),-.14)+bk*.35]
        for l,o,t_ in((0,1,(.62,.45,.36)),(-.03,-1,(.5,.4,.3))):n=V((sd*.85,0,.5))*o;q4(PN,[p+V((0,0,l)) for p in P],n,tint=t_)
    if LOD<2:b.tint=(1.2,.82,.42);b.tube(PT,[f(math.cos(a*pi/8)*.085,.06+math.sin(a*pi/8)*.11,.015) for a in range(16)],.022,(6,7)[LOD],closed=True);q4(WN,[f(math.cos(a*pi/5)*.08,.06+math.sin(a*pi/5)*.10,.006) for a in range(10)],(0,s,0),tint=(1,.55,.2))
# steeple: stands on the far slope near the bough, pale blue with two collars
sc_=lean((-.98,.52,ZD+1.72));SB=(.60,.74,.76)
def ob(z0,z1,a0,a1,t):  # four sided piece
    P=[sc_+V((x*a,y*a,z)) for z,a in((z0,a0),(z1,a1)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]
    for i in range(4):j=(i+1)%4;q4(PT,[P[i],P[j],P[j+4],P[i+4]][:4 if a1>.003 else 3],P[i]+P[j]-sc_*2+V((0,0,-sc_.z*0)),tint=t)
    if a1>.003:q4(PT,P[4:],(0,0,1),tint=t);q4(PT,P[:4],(0,0,-1),tint=t)
ob(0,.72,.155,.15,(.42,.62,.70));ob(.70,.80,.19,.17,(1.0,.82,.66));ob(.80,1.55,.145,.095,SB);ob(1.53,1.62,.16,.12,(1.05,.88,.7));ob(1.62,2.35,.10,.002,SB)
def lantern(p,hook=None,k=1,tint=(.7,.6,.45)):
    p=V(p);
    if LOD==2:bulb(p,.06*k);return
    b.tint=tint;b.lathe(BL,p-Z*.12*k,Z,[(0,0),(0,.05*k),(.02*k,.055*k),(.03*k,.045*k),(.03*k,0)],8);b.lathe(BL,p+Z*.09*k,Z,[(0,0),(0,.062*k),(.03*k,.05*k),(.07*k,.012*k),(.10*k,.010*k),(.10*k,0)],8)
    b.tint=(1,.66,.26);b.lathe('amb',p-Z*.09*k,Z,[(0,.04*k),(.18*k,.045*k)],8)
    for a in range(QL(6,4,0)):q=pol(.049*k,a*360/QL(6,4,1));wire([p+q-Z*.10*k,p+q+Z*.10*k],.004*k,tint=tint,n=3)
    if hook:wire([p+Z*.19*k,p+Z*.24*k+(V(hook)-p)*.3,V(hook)],.007,tint=tint)
lantern(lean((HX1+.16,-.0,ZD+2.02)),lean((HX1,0,ZD+2.16)))
# green pea pods on ropes: they glow at night
PEA=(.16,1.0,.13)
def pod(p,l=.30,tint=PEA):
    p=V(p);wire([p,p-Z*l],.011,'rop',(1,.72,.5));q=p-Z*l
    if LOD==2:b.tint=tuple(c*.5 for c in tint);b.lathe('pea',q,-Z,[(0,.02),(.2,.085),(.5,0)],16);return
    for k in range(5):a=k*72;d=pol(1,a);b.tint=(.62,.36,.24);P=[q+Z*.03,q-Z*.06+d*.055+pol(.03,a+90),q-Z*.16+d*.075,q-Z*.06+d*.055-pol(.03,a+90)];b.add(PT,P,[(0,1,2,3),(3,2,1,0)],None,False)
    b.tint=tuple(c*.42 for c in tint);a0=U_(0,6.28);u=V((math.cos(a0),math.sin(a0),0));w=Z.cross(u);H_=.50;n=QL(9,5,0)
    for s in(-1,1):  # the two halves of the hull, open at the front
        P=[];F=[]
        for i in range(n+1):
            t=i/n;r=.072*math.sin(pi*min(1,t*.94+.05))**.6
            for a in(0,.5,1.1,1.7,2.3):P.append(q-Z*(.05+H_*t)+u*math.cos(pi-a)*r*1.0+w*s*math.sin(pi-a)*r*.85+u*.01)
        F=[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(n) for j in range(4)];b.add('pea',P,F+[f[::-1] for f in F],None,True)
    b.tint=tuple(c*.62 for c in tint)
    for i in range(4):c=q-Z*(.14+i*.095)+u*.022;r=(.046,.052,.050,.040)[i];b.lathe('pea',c-Z*r,Z,[(0,0),(r*.4,r*.8),(r,r),(r*1.6,r*.8),(r*2,0)],(9,5)[LOD],sharp=80)
for p in((-.55,0,11.28),(1.0,-1.44,ZD-.1),(-1.5,1.44,ZD-.1),(2.6,1.44,ZD-.1)):pod(p)
# ================================================================= cage balcony half way up, its door of crate wood and a torn metal awning
ca=V((-1.22,0,6.05));CG=(1.0,.82,.62);dv=pol(1,180)
b.tint=(.7,.5,.4);b.lathe(COP,ca,Z,[(-.05,.0),(-.05,.50),(0,.56),(.02,.56),(.02,0)],24)
cr=lambda z:.56+.26*math.sin(pi*min(1,max(0,z/1.05)))**.8
for k in range(QL(19,13,6)):
    a=180+(k-(QL(19,13,6)-1)/2)*QL(13,19,38);wire([ca+pol(cr(z),a,z) for z in(0,.18,.4,.65,.88,1.08)],.010,tint=CG,far=.03)
for z in(.33,.70):wire([ca+pol(cr(z),180+a,z) for a in range(-125,126,QL(14,25,50))],.008,tint=CG)
wire([ca+pol(cr(1.08),180+a,1.08) for a in range(-130,131,QL(10,20,43))],.022,tint=(.7,.5,.42),far=.05)
for k in range(QL(9,4,0)):
    a=110+k*(140/QL(9,4,1));P=[ca+pol(cr(z)+.01,a+14*math.sin(z*7+k),z) for z in(.05,.2,.35,.5,.65,.8)];wire(P,.007,tint=CG);[leaf(p,pol(1,a)+rdv()*.7,.075) for p in P[1::2]]
def onT(a,z,o=0):  # place on the skin of the trunk at angle a (degrees) and height z
    i=next(i for i in range(len(TR)-1) if TR[i+1][1]>=z);t=(z-TR[i][1])/(TR[i+1][1]-TR[i][1]);return V((TR[i][0]*(1-t)+TR[i+1][0]*t,0,z))+pol(TR[i][2]*(1-t)+TR[i+1][2]*t+o,a)
if LOD<2:q4(BL,[onT(a,z,.01) for a,z in((157,6.05),(203,6.05),(201,7.88),(159,7.88))],(-1,0,0),tint=(.2,.2,.2))
for i in range(QL(11,6,1)):
    n=QL(11,6,1);z0,z1=6.08+1.78*i/n,6.08+1.78*(i+1)/n-.008;k=U_(.9,1.15);o=.045;w=.34-.03*i/n;c0,c1=onT(180,z0,o),onT(180,z1,o);b.rbar(PN,c0+V((0,-w+U_(0,.02),(z1-z0)/2)),c0+V((c1.x-c0.x,w-U_(0,.02),(z1-z0)/2)),z1-z0,.03,(1.35*k,1.12*k,.78*k),up=(1,0,-.1),bev=.004)
def sheets(f,us,vs,cols,t=.014,jag=.05,two=True):  # patched roof of old sheet metal. f(u,v) place
    for i in range(len(us)-1):
        for j in range(len(vs)-1):
            c=R.choice(cols);k=U_(.8,1.15);l=U_(0,.018);ex=lambda:U_(-jag,jag)*(LOD==0)
            P=[f(us[i]-.01+ex()*.3,vs[j]-.02+(ex() if j==0 else 0)),f(us[i+1]+.015+ex()*.3,vs[j]-.02+(ex() if j==0 else 0)),f(us[i+1]+.015+ex()*.3,vs[j+1]+.02+(ex() if j==len(vs)-2 else 0)),f(us[i]-.01+ex()*.3,vs[j+1]+.02+(ex() if j==len(vs)-2 else 0))];P=[p+Z*(l+.006*q) for q,p in enumerate(P)];n=(P[1]-P[0]).cross(P[2]-P[0]);n=n if n.z>0 else -n;q4(COP,P,n,tint=tuple(a*k for a in c));q4(COP,[p-Z*t for p in P],-n,tint=(.55,.5,.48))
GREY=[(1.5,1.55,1.75),(1.25,1.25,1.35),(1.7,1.65,1.75),(1.2,1.0,.9)];RUST=[(1.5,1.2,1.05),(1.25,.95,.8),(1.75,1.5,1.35),(1.1,.8,.68),(1.4,1.25,1.2)]
af=lambda u,v:V((-.72-1.05*v,u*(.45+.25*v),8.02-.16*v+.05*math.sin(u*9+v*5)-.10*(1-v)*u*u))
sheets(af,[-1,-.45,.1,.6,1],[0,.4,.75,1],GREY,jag=.14)
if LOD<2:
    for s in(-1,1):b.rbar(BL,V((-.7,s*.3,7.96)),V((-1.6,s*.42,7.84)),.035,.035,(.8,.8,.85));wire([onT(180-s*18,9.0,.02),V((-1.35,s*.34,7.95))],.011);b.rbox(BL,onT(180-s*18,9.0,.02),(.06,.04,.09),None,(.5,.5,.5))
lantern(onT(180,7.72+.0,.16)+Z*.02,onT(180,8.0,.02),.95,(1.1,.85,.4));pod(V((-1.60,-.25,7.84)),.14,(1.1,.45,.05));pod(V((-1.66,.28,7.84)),.14)
# ================================================================= porch on the hut (-x side)
ZP=2.72;HT=[(-3.05,-1.12),(-2.35,-1.72),(-.55,-1.72),(-.55,1.72),(-2.35,1.72),(-3.05,1.12)];PD=[(-3.14,-1.16),(-2.38,-1.80),(-.4,-1.80),(-.4,1.80),(-2.38,1.80),(-3.14,1.16)];floor(PD,ZP,rim=.22,ax=1)
railing([(-1.78,1.74,ZP),(-2.36,1.74,ZP),(-3.08,1.13,ZP),(-3.08,-1.13,ZP),(-2.36,-1.74,ZP),(-1.78,-1.74,ZP)],.98,.02,1,(-1.5,0,ZP),(0,0,2,0,0,0))
# roof over it: a fan from the trunk, patched
ang=[-100,-62,-28,0,28,62,100]
def pr(u,v):  # u 0..6 along the fan, v 0 trunk .. 1 eave
    i=min(5,max(0,int(u)));t=u-i;a=180+ang[i]*(1-t)+ang[i+1]*t;e=[1.75,2.42,2.35,2.40,2.35,2.42,1.75];r1=e[i]*(1-t)+e[i+1]*t;p0=onT(a,5.35,.0);p1=V((-.95,0,0))+pol(r1,a)*V((1,.92,0)) if 0 else V((-.95+r1*math.cos(R2(a)),r1*.90*math.sin(R2(a)),4.72+.07*math.sin(u*2.3)));return p0.lerp(p1,v)
sheets(pr,[i*(.5,1,1)[LOD] for i in range(QL(13,7,7))],[0,.36,.7,1],RUST,jag=.07)
if LOD<2:
    for u in range(7):p,q=pr(u,0)-Z*.05,pr(u,.97)-Z*.05;b.rbar(BL,p,q,.05,.06,(.9,.9,.95))
    for u in range(6):b.rbar(BL,pr(u,.90)-Z*.06,pr(u+1,.90)-Z*.06,.05,.08,(.9,.9,.95));b.rbar(BL,pr(u,.5)-Z*.05,pr(u+1,.5)-Z*.05,.04,.05,(.9,.9,.95))
def post(p,h,tint=(1.35,1.22,.98)):  # turned wood, thick with old cream paint
    p=V(p);b.tint=tint
    if LOD==2:b.rbar(PN,p,p+Z*h,.11,.11,tint);return
    b.rbox(PN,p+Z*.22,(.12,.12,.44),None,tint);b.rbox(PN,p+Z*(h-.15),(.12,.12,.30),None,tuple(c*.8 for c in tint));b.tint=tint;s=h-.74
    b.lathe(PN,p+Z*.44,Z,[(x*s,r) for x,r in((0,.050),(.02,.062),(.04,.048),(.07,.044),(.10,.060),(.16,.056),(.24,.036),(.27,.050),(.30,.050),(.33,.038),(.62,.055),(.80,.046),(.84,.060),(.88,.044),(.93,.060),(.97,.048),(1,.055))],14)
for x,y in((-3.0,1.05),(-3.0,-1.05),(-2.32,-1.66),(-2.32,1.66)):post((x,y,ZP),1.90)
# the door of the trunk: wood frame, light inside, one leaf swung open with small panes
def doorway(a,z0,h,w,leafs,wood,panes,tl):
    o=onT(a,z0,.05);X=pol(1,a+90);N_=pol(1,a);f=lambda x,z,d=0:o+X*x+Z*z+N_*d
    q4(WN,[f(-w/2,.0,.02),f(w/2,0,.02),f(w/2,h,.02),f(-w/2,h,.02)],N_,tint=(.95,.55,.20))
    for x in(-1,1):b.rbar(PN,f(x*(w/2+.03),0,-.02),f(x*(w/2+.03),h,-.02),.10,.24,wood,up=X)
    b.rbar(PN,f(-w/2-.10,h+.04,0),f(w/2+.10,h+.04,0),.30,.09,wood)
    for side,op in leafs:
        h0=f(side*w/2,0,.10);d=(X*-side*math.cos(R2(op))+N_*math.sin(R2(op)));nx,nz=panes;up=Z;n=d.cross(Z)
        for t in range(nx+1):b.rbar(PN,h0+d*w*t/nx,h0+d*w*t/nx+Z*h,.045 if t in(0,nx) else .02,.04,tl,up=n)
        for t in range(nz+1):b.rbar(PN,h0+d*0+Z*h*t/nz*.999,h0+d*w+Z*h*t/nz*.999,.045 if t in(0,nz) else .02,.04,tl,up=n)
        if LOD<2 or 1:
            for s in(1,-1):q4('gls',[h0+Z*.02+n*.004*s,h0+d*w+Z*.02+n*.004*s,h0+d*w+Z*h+n*.004*s,h0+Z*h+n*.004*s],n*s,tint=(.9,.7,.42))
doorway(180,ZP+.02,1.95,.74,[(-1,105)],(1.1,.62,.28),QL((3,5),(3,5),(1,1)),(1.15,.62,.25))
# east side: balcony, french door in white, steel awning on rods
ZE=2.70;ED=[(.55,-1.12),(1.95,-1.12),(2.42,-.55),(2.42,.55),(1.95,1.12),(.55,1.12)];floor(ED,ZE,rim=.10,ax=1,tint=(.95,.85,.68))
b.rbar(PN,V((.6,-1.16,ZE-.05)),V((1.97,-1.16,ZE-.05)),.05,.12,(1.5,1.1,.6));b.rbar(PN,V((1.97,-1.16,ZE-.05)),V((2.46,-.56,ZE-.05)),.05,.12,(1.5,1.1,.6));b.rbar(PN,V((2.46,-.56,ZE-.05)),V((2.46,.56,ZE-.05)),.05,.12,(1.5,1.1,.6));b.rbar(PN,V((2.46,.56,ZE-.05)),V((1.97,1.16,ZE-.05)),.05,.12,(1.5,1.1,.6));b.rbar(PN,V((.6,1.16,ZE-.05)),V((1.97,1.16,ZE-.05)),.05,.12,(1.5,1.1,.6))
railing([(.72,-1.08,ZE),(1.93,-1.08,ZE),(2.38,-.54,ZE),(2.38,.54,ZE),(1.93,1.08,ZE),(.72,1.08,ZE)],.95,.06,1,(1.2,0,ZE),(3,1,0,1,3))
for y in(-.8,.8):b.rbar(BL,V((.90,y*.4,1.55)),V((1.95,y,ZE-.12)),.06,.05,(.9,.9,.95));b.rbar(BL,V((.95,y*.4,1.5)),V((.85,y,ZE-.1)),.05,.05,(.9,.9,.95))
doorway(0,ZE+.02,1.95,.78,[(1,120),(-1,60)],(.9,.6,.34),QL((3,7),(3,7),(1,1)),(1.7,1.66,1.5))
ea=lambda u,v:V((.60+(1.95-.28*abs(u))*v,u*(.75+.62*v),5.18-.50*v+.05*math.sin(u*8+v*4)))
sheets(ea,[-1,-.62,-.2,.2,.65,1],[0,.3,.62,1],RUST+GREY[:2],jag=.10)
if LOD<2:
    for s in(-1,-.33,.33,1):b.rbar(BL,ea(s,.02)-Z*.05,ea(s,.97)-Z*.05,.05,.05,(.9,.9,.95))
    for v in(.35,.92):b.rbar(BL,ea(-1,v)-Z*.06,ea(1,v)-Z*.06,.05,.06,(.9,.9,.95))
for s in(-1,1):
    for a,z,v in((s*20,6.75,.9),(s*32,6.45,.55)):
        p,q=onT(a,z,.03),ea(s*.55,v)+Z*.05;wire([p,q],.014,far=.03)
        if LOD<2:
            for e in(p,q):b.rbox(BL,e,(.07,.05,.10),None,(.6,.6,.62))
def globe(p,r=.085):  # pierced brass ball lamp
    p=V(p);wire([p+Z*(r+.12),p+Z*r],.006);b.tint=(1,.62,.22);b.lathe('amb',p-Z*r*.8,Z,[(0,0),(r*.3,r*.55),(r*.8,r*.8),(r*1.3,r*.55),(r*1.6,0)],(10,6,4)[LOD],sharp=80)
    if LOD==0:
        for k in range(8):a=k*22.5;wire([p+pol(math.cos(t*pi/6)*r,a,math.sin(t*pi/6)*r) for t in range(13)],.005,tint=(1.3,.85,.3),n=3)
globe((-2.35,-.45,4.52));globe((-2.0,.75,4.55));globe((1.75,.1,4.55));globe((1.6,0,2.30),.08);globe((-3.25,1.35,2.3),.07)
for p in((-3.24,-.95,4.66),(-3.1,1.2,4.66),(-1.4,-1.98,4.66),(2.45,-.9,4.62),(2.45,1.0,4.62),(1.2,-1.28,4.9)):pod(p,.22)
# ================================================================= the hut under the porch: old boards of many barns, big window to -x, door with an oval glass
def boards(p,q,z0,z1,holes=(),out=None):  # lying boards between p and q. holes: (s0,s1,z0,z1)
    p,q=V((*p,0)),V((*q,0));L=(q-p).length;X=(q-p)/L;n=out or (V((X.y,-X.x,0)));z=z0
    if n.dot((p+q)/2-V((-1.2,0,0)))<0:n=-n
    while z<z1-.02:
        h=min(U_(.10,.17)*QL(1,1.9,4.5),z1-z);zc=z+h/2;cuts=[0]+[v for a,c,e,g in holes if e-.03<zc<g+.03 for v in(a,c)]+[L]
        for a,c in zip(cuts[::2],cuts[1::2]):
            s=a
            while s<c-.02:
                w=min(U_(.7,1.9)*QL(1,1.6,9),c-s);w=w if c-s-w>.25 else c-s;k=U_(.62,1.25);tt=R.choice([(k,k,k),(k,k*.94,k*.86),(k*.85,k*.9,k*.95),(k*1.1,k*.9,k*.72)]);o=p+X*(s+w/2)+Z*zc+n*U_(0,.012)
                if LOD<2:b.rbox(BN,o,(w-.006,.03,h-.007),Matrix((X,-n,Z)).transposed() if X.cross(-n).dot(Z)>0 else Matrix((-X,-n,Z)).transposed(),tt,.004)
                else:q4(BN,[o+X*i*w/2+Z*j*h/2 for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],n,tint=tt)
                s+=w
        z+=h
    if LOD<2:q4(BL,[p-n*.03+Z*z0,q-n*.03+Z*z0,q-n*.03+Z*z1,p-n*.03+Z*z1],n,tint=(.3,.3,.3))
    return p,X,n,L
ZT_=ZP-.20
p,X,n,L=boards(HT[0],HT[5],0,ZT_,[(.42,1.86,.28,2.22)])
f=lambda x,z,o=0:p+X*x+Z*z+n*o
q4(WN,[f(.42,.28,-.0),f(1.86,.28,0),f(1.86,2.22,0),f(.42,2.22,0)],n,tint=(.85,.50,.20))
GRN=(.62,.80,.52);BRN=(.55,.26,.13)
for a,c,w in(((.36,.2),(.36,2.28),.13),((1.92,.2),(1.92,2.28),.13),((.24,2.33),(2.04,2.33),.13),((.3,.20),(1.98,.20),.11)):b.rbar(PT,f(*a,.03),f(*c,.03),w,.05,GRN,up=n)
for a,c in(((.47,.28),(.47,2.22)),((1.81,.28),(1.81,2.22)),((.42,2.18),(1.86,2.18)),((.42,.33),(1.86,.33))):b.rbar(PN,f(*a,.02),f(*c,.02),.10,.05,BRN,up=n)
if LOD<2:
    for i in range(1,5):x=.47+1.34*i/5;b.rbar(PN,f(x,.33,.015),f(x,2.18,.015),.028,.03,BRN,up=n,bev=.004)
    for i in range(1,5):z=.33+1.85*i/5;b.rbar(PN,f(.47,z,.015),f(1.81,z,.015),.028,.03,BRN,up=n,bev=.004)
p,X,n,L=boards(HT[0],HT[1],0,ZT_)
p,X,n,L=boards(HT[5],HT[4],0,ZT_,[(.10,.84,.06,2.1)])
f=lambda x,z,o=0:p+X*x+Z*z+n*o
OR=(1.45,.72,.22);b.rbar(PN,f(.47,.06,.02),f(.47,2.1,.02),.74,.05,OR,up=n)
b.tint=tuple(c*.7 for c in OR)
if LOD<2:wire([f(.47+.15*math.cos(a*pi/10),1.28+.42*math.sin(a*pi/10),.05) for a in range(21)],.016,PN,(1.1,.5,.14))
q4(WN,[f(.47+.145*math.cos(a*pi/8),1.28+.41*math.sin(a*pi/8),.048) for a in range(16)],n,tint=(.9,.55,.22))
boards(HT[1],HT[2],0,ZT_);boards(HT[4],HT[3],0,ZT_)
for s in(-1,1):boards((-.55,s*1.72),(.10,s*.84),0,ZT_,out=V((.8,s*.6,0)).normalized())
if LOD==0:  # household things nailed to the walls
    for y_,x_,z_ in((-1.72,-1.0,1.5),(1.72,-1.1,1.6)):
        s=1 if y_>0 else -1;b.tint=(.9,.7,.5);b.lathe(BL,V((x_,y_+s*.03,z_)),(0,s,0),[(0,.14),(.02,.14),(.03,.10),(.01,.09),(.01,0)],16);b.rbar(PN,V((x_+.45,y_+s*.03,z_-.4)),V((x_+.5,y_+s*.03,z_+.3)),.05,.02,(1,.8,.5),up=(0,s,0))
lantern((-3.22,-1.30,2.15),(-3.0,-1.2,2.35),1.1,(.8,.5,.3))
# ================================================================= two stairs, along +y and -y, a little curved, pierced steel at the sides
def stairs(s):
    top=V((-1.42,s*1.80,ZP));n=13;C_=[];a=0
    for i in range(n+1):t=i/n;C_.append(V((-1.42-.95*t*t,s*(1.80+3.35*t-.1*t*t),ZP*(1-t)+.02*t)))
    w=.92
    for i in range(n):
        c=(C_[i]+C_[i+1])/2;d=(C_[i+1]-C_[i]);d.z=0;d=d.normalized();y=Z.cross(d);k=U_(.75,1.1);zt=ZP-(i+1)*ZP/(n+0)+ZP/n*.0+.02
        if i<n-1 or 1:
            b.rbox(PN,V((c.x,c.y,zt+.10)),(.28,w,.035),Matrix((d,y,Z)).transposed(),(k*.9,k*.84,k*.78),.004)
        for q in(-1,1):
            p0,p1=C_[i]+y*q*w*.52,C_[i+1]+y*q*w*.52;b.rbar(AL if LOD<2 else BL,p0-Z*.02,p1-Z*.02,.02,.24,(.95,.92,.9),up=Z)
            if LOD==0 and i%1==0:
                m=(p0+p1)/2-Z*.02+y*q*.0115
                for e in(-.06,.06):b.tint=(.06,.06,.07);b.lathe(BL,m+(p1-p0)*e*3.3,y*q,[(0,.032),(.0005,0)],8)
    for q in(-1,1):
        m=4;Q=[]
        for i in range(0,n+1,1):d=(C_[min(i+1,n)]-C_[max(i-1,0)]);d.z=0;y=Z.cross(d.normalized());Q.append(C_[i]+y*q*w*.56)
        for h in(.98,.84):wire([x+Z*h for x in Q]+([Q[-1]+V((-.05,s*.22,.80)),Q[-1]+V((-.05,s*.26,.45)),Q[-1]+V((0,s*.02,.12))] if h>.9 else []),.019 if h>.9 else .012,tint=(.8,.68,.6),n=7,far=.05 if h>.9 else 0)
        for i in range(0,n-1,3):
            p0,p1=Q[i]+Z*.10,Q[min(i+3,n)]+Z*.10;L=(p1-p0).length;grille(p0,(p1-p0)/L,Z,L,.74,(0,3,0,2)[i//3%4],(1.0,.85,.72)) if LOD<2 else b.rbar(BL,p0-Z*.1,p0+Z*.9,.04,.04,(.8,.7,.6))
    for i in(5,9):
        for q in(-1,1):p_=C_[i]+V((q*w*.45,0,-.1));b.rbar(BL,p_,V((p_.x,p_.y,0)),.045,.045,(.8,.8,.85))
def steplamp(i,q,s):  # a small warm lamp at the end of every other step
    n=13;t=(i+.5)/n;c=V((-1.42-.95*t*t,s*(1.80+3.35*t-.1*t*t),ZP-(i+1)*ZP/n+.02+.118));d=V((-1.9*t,s*(3.35-.2*t),0)).normalized();return c+Z.cross(d)*q*.40+d*.10
STEP=[steplamp(i,q,s) for s in(-1,1) for i in range(1,13,2) for q in(-1,1)]
for p in STEP:b.tint=(1,.66,.28);b.lathe('amb',p,Z,[(0,.022),(.03,.030),(.055,.022),(.07,0)],(8,5,3)[LOD],sharp=80)
stairs(-1);stairs(1)
# ================================================================= ground: slab and bench on the east side
SL=[V((.3,-1.5,0)),V((2.2,-1.75,0)),V((3.3,-.9,0)),V((3.3,.9,0)),V((2.2,1.75,0)),V((.3,1.5,0))];q4(BN,[p+Z*.16 for p in SL],(0,0,1),tint=(1.35,1.3,1.25))
for p,q in zip(SL,SL[1:]+SL[:1]):q4(COP,[p,q,q+Z*.16,p+Z*.16],(p+q)/2-V((1.8,0,0)),tint=(1.0,.8,.7))
def bench(o,X,N_,w,tint):
    o,X,N_=V(o),V(X),V(N_)
    for d in(.0,.13,.26):b.rbar(PN,o+N_*d+Z*.42-X*w/2,o+N_*d+Z*.42+X*w/2,.11,.03,tint)
    for k in range(QL(11,7,2)):x=-w/2+.05+(w-.1)*k/QL(10,6,1);b.rbar(PN,o-N_*.06+X*x+Z*.45,o-N_*.16+X*x+Z*(.92+.10*math.sin(pi*(x/w+.5))),.07,.02,tint,up=N_)
    b.rbar(PN,o-N_*.16-X*w/2+Z*.93,o-N_*.16+X*w/2+Z*.93,.05,.05,tint)
    for s in(-1,1):b.rbar(PN,o+X*s*w*.46-N_*.05,o+X*s*w*.46-N_*.13+Z*.9,.06,.05,tint);b.rbar(PN,o+X*s*w*.46+N_*.30,o+X*s*w*.46+N_*.30+Z*.62,.06,.05,tint);b.rbar(PN,o+X*s*w*.46-N_*.1+Z*.62,o+X*s*w*.46+N_*.36+Z*.62,.07,.03,tint)
bench((1.45,0,.16),(0,1,0),(1,0,0),1.25,(.45,.28,.22));bench((2.35,-1.25,.16),pol(1,35),pol(1,125),.62,(.95,.55,.25))
# ================================================================= the fence: twenty-eight beds, gates, headboards and frames between weathered posts
FR=9.4;NF=27;GAP=(2,9,15,22);HIT=[];GREY_=(.88,.80,.72)
def fpost(p,h,a,arm=False):
    p=V(p);k=U_(.75,1.05);b.rbar(PN,p-Z*.02,p+Z*h+pol(.03,a*3),.12,.12,tuple(c*k for c in GREY_),up=pol(1,a),bev=.014)
    if LOD<2:b.rbox(PN,p+Z*.05,(.16,.5,.10),Matrix.Rotation(R2(a),3,'Z'),(.7,.64,.58))
    if arm:
        X=pol(1,a+90);q=p+Z*(h-.18);b.tint=(1.05,.52,.20);b.tube(PN,[q-X*.55+Z*.05,q-X*.42-Z*.02,q-X*.1+Z*.03,q+X*.25+Z*.02,q+X*.5+Z*.10],[.035,.055,.045,.05,.03] if LOD<2 else .06,(9,8,14)[LOD]);pod(q-X*.5,.10);lantern(q+X*.32-Z*.2,q+X*.32,1.0)
def iron(p,X,w,kind):  # bed heads of iron tube
    h=U_(.95,1.35);t=R.choice([(.95,.88,.82),(1.9,1.85,1.75),(.8,.7,.62),(2.3,2.2,2.0)]);P=lambda x,z:p+X*(x*w)+Z*z
    if LOD==2:
        for a,c in((P(.04,.1),P(.04,h*.8)),(P(.96,.1),P(.96,h*.8)),(P(.04,h*.8),P(.96,h*.8))):b.rbar(BL,a,c,.05,.05,t)
        return
    for x in(.03,.97):
        wire([P(x,0),P(x,h*.80)],.021,tint=t,n=8);b.tint=t
        if LOD==0:b.lathe(BL,P(x,h*.8),Z,[(0,.02),(.02,.035),(.05,.035),(.07,0)],8,sharp=80)
    ar=lambda x:h*.72+h*.26*math.sin(pi*x)**(1,.6)[kind%2]
    wire([P(x/12*.94+.03,ar(x/12)) for x in range(13)],.018,tint=t,n=7);wire([P(.03,.34),P(.97,.34)],.014,tint=t,n=6)
    if kind%3!=1:wire([P(.03,h*.66),P(.97,h*.66)],.012,tint=t,n=6)
    k=QL(8,6,0)
    for i in range(1,k):
        x=i/k*.94+.03;wire([P(x,.34),P(x,ar(i/k))],.009,tint=t,n=5)
        if LOD==0:b.tint=t;b.lathe(BL,P(x,.62 if i%2 else .52),Z,[(-.025,.01),(0,.022),(.025,.01)],6,sharp=80)
    if kind%3==0:spir(P(.5,h*.55),X,Z,.15,0,1.6,.010,t);spir(P(.28,h*.5),X,Z,.11,2,1.5,.010,t);spir(P(.72,h*.5),X*-1,Z,.11,2,1.5,.010,t)
def wooden(p,X,w,kind):
    h=U_(1.0,1.3);n=X.cross(Z);t=R.choice([(1.0,.42,.16),(.75,.33,.15),(1.3,.72,.30),(1.55,1.42,1.15)]);P=lambda x,z,o=0:p+X*x*w+Z*z+n*o
    for x in(.04,.96):b.rbar(PN,P(x,0),P(x,h),.085,.085,t,up=n)
    b.rbar(PN,P(.04,h*.93),P(.96,h*.93),.06,.13,t,up=Z);b.rbar(PN,P(.04,.30),P(.96,.30),.05,.14,t,up=Z)
    if kind%2:
        for i in range(QL(9,7,3)):x=.10+.8*i/QL(8,6,2);b.rbar(PN,P(x,.34),P(x,h*.9),.06,.022,t,up=n)
    else:
        for a,c in((.08,.48),(.52,.92)):b.rbar(PN,P((a+c)/2,.36),P((a+c)/2,h*.84),w*(c-a),.025,tuple(q*.9 for q in t),up=n,bev=.006);b.rbar(PN,P((a+c)/2,.46),P((a+c)/2,h*.76),w*(c-a)*.7,.04,tuple(q*1.1 for q in t),up=n,bev=.012)
        b.tint=t;b.tube(PN,[P(.06+.88*i/8,h*.98+.14*math.sin(pi*i/8)) for i in range(9)],.035,(7,8,16)[LOD])
def frame_(p,X,w,z,ro,t=(.95,.45,.18)):
    n=X.cross(Z);c=p+X*w/2+Z*z;u=X*math.cos(ro)+Z*math.sin(ro);v=Z*math.cos(ro)-X*math.sin(ro);a,d=w*.34,w*.44;q=[c-u*a-v*d,c+u*a-v*d,c+u*a+v*d,c-u*a+v*d]
    for i in range(4):b.rbar(PN,q[i],q[(i+1)%4],.07,.04,t,up=n)
for i in range(NF):
    a0=-90+360*(i+.0)/NF+3;a1=a0+360/NF;rr=FR+.5*math.sin(i*1.7);r2=FR+.5*math.sin(i*1.7+1.7);p,q=pol(rr,a0),pol(r2,a1);tall=(i in GAP or i-1 in GAP);fpost(p,2.45 if tall else U_(1.25,1.75),a0,i in GAP);HIT.append((round(p.x,2),round(-p.y,2)))
    if i in GAP:
        if i==9:b.rbar(BL,p+Z*2.45,q+Z*2.45,.05,.05);X=(q-p).normalized();[grille(p+X*.1+Z*2.5+X*k*.95,X,Z,.92,.45,1,GREY_) for k in(0,1)] if LOD<2 else 0
        continue
    X=(q-p);L=X.length;X=X/L;o=p+X*.14;w=L-.28;b.rbar(PN,p+Z*.28,q+Z*.28,.05,.10,(.8,.72,.64))
    k=i%7
    if k in(0,3,5):iron(o,X,w*.94,i)
    elif k in(1,4):wooden(o,X,w*.94,i//3)
    elif k==2:grille(o+Z*.15,X,Z,w,1.05,i%4,(1.1,.9,.75))
    else:iron(o,X,w*.5,1);wooden(o+X*w*.52,X,w*.46,1)
    if i in(5,11,12,19,24):frame_(o,X,w*.9,1.55,(.35,-.25,.6,-.5,.2)[(5,11,12,19,24).index(i)],R.choice([(.95,.42,.15),(.7,.5,.4),(.5,.4,.36)]))
    if LOD<2:  # string of little lamps
        zz=1.25;P=[p.lerp(q,t/6)+Z*(zz-.22*math.sin(pi*t/6))+X.cross(Z)*-.08 for t in range(7)];wire(P,.006,tint=(.3,.3,.3),n=3)
    for t in((1,3,5) if LOD<2 else (3,)):bulb(p.lerp(q,t/6)+Z*(zz-.22*math.sin(pi*t/6)-.05 if LOD<2 else 1.05)+X.cross(Z)*-.08,.026)
# washing line with black shirts
cp=[pol(FR-.5,-186),pol(FR-.5,-186+19)]
for p in cp:fpost(p,2.5,-176,True)
P=[cp[0].lerp(cp[1],t/8)+Z*(2.18-.16*math.sin(pi*t/8)) for t in range(9)];wire(P,.007,'rop',(1,.9,.7),4);X=(cp[1]-cp[0]).normalized();n=X.cross(Z)
for i in range(7):
    c=cp[0].lerp(cp[1],(i+.9)/7.8)+Z*(2.16-.16*math.sin(pi*(i+.9)/7.8));k=U_(.9,1.3);h=U_(.62,.75);O_=[(-.17,0),(-.30,-.10),(-.28,-.38),(-.19,-.36),(-.19,-h),(.19,-h),(.19,-.36),(.29,-.37),(.30,-.10),(.17,0),(0,-.05)];wob=U_(0,6)
    for s in(1,-1):
        Pp=[c+X*x+Z*z+n*(.025*math.sin(z*9+x*7+wob)+s*.018) for x,z in O_];f=[(0,1,2,3),(0,3,4,10),(10,4,5),(10,5,6,9),(9,6,7,8)];nf=(Pp[1]-Pp[0]).cross(Pp[2]-Pp[0]);b.tint=(.05*k,.048*k,.045*k);b.add(PT,Pp,f if nf.dot(n*s)>0 else [x[::-1] for x in f],None,True)
    if LOD<2 and i%2==0:
        m=c-Z*.24-n*.0;
        for s in(1,-1):b.tint=(1.3,1.25,1.1);b.lathe(PT,m+n*s*.045,n*s,[(0,.085),(.001,.06)],14)
# small tent of white gauze inside the ring
tc=pol(7.4,-97);Xt=pol(1,-7);Yt=pol(1,83);cn=[tc+Xt*i*1.1+Yt*j*1.0 for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]
for p in cn:b.rbar(BL,p,p+Z*2.1,.045,.045,(.8,.8,.85))
tf=lambda u,v:tc+Xt*u*1.14+Yt*v*1.04+Z*(2.05+.42*(1-max(abs(u),abs(v))**1.5)+.03*math.sin(u*6+v*9))
b.tint=(.98,.90,.78);b.surf('gau',tf,lin(-1,1,QL(10,6,2)),lin(-1,1,QL(10,6,2)),c=tc);b.surf('gau',lambda u,v:tf(u,v)-Z*.035,lin(-1,1,QL(10,6,2)),lin(-1,1,QL(10,6,2)),c=tc+Z*9)
for (u0,v0,u1,v1,w_) in((-1,-1,-1,1,1),(-1,-1,1,-1,.35),(1,1,-1,1,.4)):  # curtains
    e0=tf(u0,v0);e1=tf(u1,v1);d=(e1-e0);ou=(e0+e1)/2-tc;ou.z=0;ou=ou.normalized()
    for s in(1,-1):b.surf('gau',lambda u,v:e0+d*u*w_*(1-.35*v)+ou*(.06*math.sin(u*22*w_)*(.3+v)+.007*s)-Z*(v*1.9),lin(0,1,QL(int(18*w_)+2,int(9*w_)+2,1)),lin(0,1,QL(4,2,1)),c=(e0+e1)/2-Z-ou*9*s)
# ================================================================= lamps
NL=[];AM=(1,.46,.13)
def L_(p,e,r=.06,c=AM,**k):NL.append(dict(p=list(V(p)),e=e,c=list(c),r=r,**k))
L_((-2.35,-.45,4.42),60);L_((-2.0,.75,4.45),50);L_((1.75,.1,4.42),55);L_((1.6,0,2.2),16);L_((-3.35,-1.5,2.15),22);L_((-3.4,1.6,2.2),22);L_((-3.7,0,1.2),12);L_(onT(180,7.72,.34),30)
L_(lean((HX1+.34,0,ZD+1.95)),14);L_((1.7,0,ZD+.9),12);L_((-.9,-1.28,ZD+.8),9);L_((.5,-1.28,ZD+.8),9);L_((-.9,1.28,ZD+.8),9);L_((.5,1.28,ZD+.8),9);L_((-1.9,0,ZD+.9),10)
for a in(-115,-60,35,115):L_(pol(2.6 if abs(a)<90 else 3.6,a,.25),260,.05,(1,.50,.17),d=list((V((.2,0,6.5))-pol(3,a)).normalized()),a=70,b=1)
L_((.2,-.9,10.6),40,.1,(1,.52,.2));L_((-1.6,.5,11.0),14)
for p in TIPS[:14]:L_(p+Z*.05,2.4,.02)
for s in(-1,1):
    for t in(.25,.6,.95):L_((-1.5-.95*t*t,s*(1.8+3.3*t),ZP*(1-t)+.35),3,.04)
for p in STEP:L_(p+Z*.05,2.6,.03)
for p in((-.55,0,10.80),(1.0,-1.44,ZD-.6),(-1.5,1.44,ZD-.6)):L_(p,11,.06,(.05,1,.10))   # the pods tint the bough green
for i in range(NF):
    a=-90+360*(i+.5)/NF+3
    if i not in GAP:L_(pol(FR-.45,a,1.05),11,.05)
    elif i%2:L_(pol(FR-.3,a-5,2.0),16,.05)
L_(tc+Z*1.7,26)
if LOD==0:__import__('json').dump(NL,open('above_night.json','w'))
__import__('json').dump(HIT,open('above_hit.json','w'));print('tips',len(TIPS),'lamps',len(NL))
__import__('json').dump({"surfaces":["copp","barn","alum","pskin","frame","pine"],"reach":1.8,"sat":{"pai":1.12},"mul":{"pai":1.4,"cop":[1.36,1.14,.86],"win":0.7,"gau":[1.75,1.68,1.55]},"night":"above_night.json","night_max":26,"night_gain":{"blk":1.6,"cop":1.2,"brn":1.2,"alu":1.3},"materials":{"cop":["copp",1.5,0,.34,0,[.235,.145,.108],.52,3],"alu":["alum",1.3,.08,.62,0,[.50,.49,.48],.42,2],"blk":["frame",1.1,0,.35,0,[.095,.097,.10],.6,0],"brn":["barn",1.3,0,0,0,[.24,.19,.145],.85,1],"pin":["pine",1.6,0,0,0,[.40,.30,.19],.8,1],"pai":["pskin",1,.12,0,0,[.62,.62,.62],.6,0],"rop":["pine",1,.1,0,0,[.40,.30,.19],.9,0],"win":[None,1,.10,0,.06,[.34,.30,.25],.2,.5],"gls":[None,1,.06,0,0,[.30,.33,.34],.1,0],"amb":[None,1,.15,0,.06,[1,.9,.7],.3,.5],"gau":["pskin",4.5,.2,0,0,[.80,.77,.70],.85,0],"pea":[None,1,.18,0,.15,[.62,.62,.62],.25,.36]}},open('above.hq.json','w'));hdone(b,'above')
