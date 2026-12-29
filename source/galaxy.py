# Mayan Warrior, the rebuilt car. +x forward (the animal head), the stage faces +y. u runs to the right as the crowd sees it (u = -x)
from vic import *
random.seed(24); b=B2()
M['mled']=mat('mled',(.105,.075,.062),.30,.1,emit=(1,1,1)); M['neo']=mat('neo',(.30,.26,.22),.35,0,emit=(1,1,1)); M['gold']=mat('gold',(.36,.215,.10),.36,.72,nor='alu_n.jpg',ns=.35)
TAN=(.62,.49,.32); DK=(.075,.065,.06); FY=V((0,1,0))
def P(u,z,y): return V((-u,y,z))
def face(m,vs,uv=None,n=FY):
    v=[V(p) for p in vs]; nn=(v[1]-v[0]).cross(v[2]-v[0]); f=tuple(range(len(v))); b.add(m,v,[f if nn.dot(n)>0 else f[::-1]],uv,smooth=False)
def slab(T,B,y,th=.14,led='mled',edge=.035,trim=TAN):
    """a ribbon between two polylines of (u,z): LED face, trim along both edges, dark box behind"""
    for i in range(len(T)-1):
        q=[T[i],T[i+1],B[i+1],B[i]]
        b.tint=(1,1,1); face(led,[P(*p,y) for p in q],[(p[0],p[1]) for p in q])
        b.tint=DK; face('matte',[P(*p,y-th) for p in q],None,-FY)
        for L,sg in((T,1),(B,-1)):
            p,r=L[i],L[i+1]; d=V((r[0]-p[0],0,r[1]-p[1])); nn=V((-(-d.z),0,abs(d.x)+1e-6))*sg; face('matte',[P(*p,y),P(*r,y),P(*r,y-th),P(*p,y-th)],None,nn)
    for q in((T[0],B[0]),(T[-1],B[-1])): b.tint=DK; b.add('matte',[P(*q[0],y),P(*q[1],y),P(*q[1],y-th),P(*q[0],y-th)],[(0,1,2,3),(3,2,1,0)],smooth=False)
    b.tint=trim
    for L in(T,B): 
        for i in range(len(L)-1): beam('matte',P(*L[i],y+.012),P(*L[i+1],y+.012),edge,.03)
    for q in((T[0],B[0]),(T[-1],B[-1])): beam('matte',P(*q[0],y+.012),P(*q[1],y+.012),edge,.03)
    b.tint=(1,1,1)
def beam(m,p,q,w,d,ax=None):
    p,q=V(p),V(q); x=q-p; L=x.length; x=x/L; n=V(ax) if ax else FY; s=n.cross(x)
    if s.length<1e-3: n=V((1,0,0)); s=n.cross(x)
    s.normalize(); n=x.cross(s).normalized(); b.box(m,(p+q)/2,(L,w,d),Matrix((x,s,n)).transposed(),0)
def fret(p0,p1,y,w=.15,both=True): # laser cut border: two rails and a stepped zigzag between them
    a,c=P(*p0,y),P(*p1,y); d=c-a; L=d.length; d/=L; s=FY.cross(d).normalized(); b.tint=DK; mid=(a+c)/2; beam('matte',a,c,w,.02); b.tint=TAN
    for q in(-1,1): beam('matte',a+s*q*w*.46+FY*.018,c+s*q*w*.46+FY*.018,.018,.02)
    n=max(2,round(L/(w*.62)))
    for i in range(n):
        k0,k1=a+d*L*i/n,a+d*L*(i+1)/n; g=1 if i%2 else -1; beam('matte',k0-s*g*w*.42+FY*.018,k1+s*g*w*.42+FY*.018,.016,.018); beam('matte',k0+s*g*w*.12+FY*.018,k1-s*g*w*.12+FY*.018,.011,.016)
    b.tint=(1,1,1)
def diamond(u,z,r,y,big=False):
    # stepped square stood on its corner. LED face, steps at each corner, neon bars on the four edges
    R=lambda a,c:(u+(a-c)*.7071,z+(a+c)*.7071); h=r*.7071*1.0; st=h*.115
    def ring(k): h_=h*k; s=st; return [(h_,h_-2*s),(h_-s,h_-2*s),(h_-s,h_-s),(h_-2*s,h_-s),(h_-2*s,h_)]
    def outl(k):
        o=[]
        for q in range(4):
            for a,c in ring(k):
                for _ in range(q): a,c=-c,a
                o.append(R(a,c))
        return o
    O=outl(1); I=outl(.80); C=(u,z)
    b.tint=(1,1,1)
    for i in range(20): q=[C,I[i],I[(i+1)%20]]; face('mled',[P(*p,y) for p in q],[p for p in q])
    for i in range(20):
        j=(i+1)%20; b.tint=TAN; face('matte',[P(*I[i],y),P(*I[j],y),P(*O[j],y+.03),P(*O[i],y+.03)]); b.tint=DK
        c=V((O[i][0]+O[j][0]-2*u,0,O[i][1]+O[j][1]-2*z)); face('matte',[P(*O[i],y+.03),P(*O[j],y+.03),P(*O[j],y-.22),P(*O[i],y-.22)],None,V((-c.x,0,c.z))); face('matte',[P(*C,y-.22),P(*O[i],y-.22),P(*O[j],y-.22)],None,-FY)
    b.tint=(.30,.24,.17)
    for i in range(20): beam('matte',P(*[(I[i][k]+O[i][k])/2 for k in(0,1)],y+.022),P(*[(I[(i+1)%20][k]+O[(i+1)%20][k])/2 for k in(0,1)],y+.022),.022,.02)
    b.tint=(1,1,1)
    for q in range(4): # blinder bars along the edges
        a0,c0,a1,c1=h+.055,-h*.74,h+.055,h*.74
        for _ in range(q): a0,c0,a1,c1=-c0,a0,-c1,a1
        p,r_=P(*R(a0,c0),y+.0),P(*R(a1,c1),y+.0); b.tint=(.05,.05,.05); beam('dark',p,r_,.10,.10); b.tint=(1,1,1); n=max(4,round((r_-p).length/.115))
        for i in range(n): c=p.lerp(r_,(i+.5)/n); b.lathe('neo',c+FY*.05,FY,[(0,.043),(.014,.034),(.02,0)],8)
    b.tint=TAN
    if big:
        for i in range(8): a=pi*i/4; l=.30 if i%2==0 else .16; beam('matte',P(u,z,y+.012),P(u+math.cos(a)*l,z+math.sin(a)*l,y+.012),.022,.02)
        b.tint=(.03,.03,.03); b.lathe('dark',P(u,z,y+.02),FY,[(0,.055),(.02,.05),(.0,.04),(.0,0)],14)
        b.tint=TAN
        for q in range(4): # fretwork corners
            for k in range(3):
                a0,c0,a1,c1=h*(.80-.13*k),h*(.30+.13*k),h*(.30+.13*k),h*(.80-.13*k)
                for _ in range(q): a0,c0,a1,c1=-c0,a0,-c1,a1
                beam('matte',P(*R(a0,c0),y+.014),P(*R(a1,c1),y+.014),.02 if k else .035,.018)
    else:
        for rr_,cl in((.36,TAN),(.27,DK)):
            b.tint=cl; k=h*rr_; q=[R(k,k),R(-k,k),R(-k,-k),R(k,-k)]; face('matte',[P(*p,y+.012+(rr_<.3)*.008) for p in q])
        b.tint=(.02,.02,.02); b.lathe('dark',P(u,z,y+.022),FY,[(0,h*.17),(.02,h*.17),(.022,h*.10),(-.0,0)],16); b.tint=(1,1,1); b.lathe('glow',P(u,z,y+.030),FY,[(0,h*.09),(.01,0)],12)
    b.tint=(1,1,1)
def mover(p,d,s=1.0): # moving head lamp: base, yoke, head, lens
    p=V(p); d=V(d).normalized(); up=Z_; b.tint=(.045,.045,.05); b.box('dark',p,(.30*s,.26*s,.12*s),bev=.015); side=d.cross(up); side=side.normalized() if side.length>.1 else V((1,0,0)); c=p+up*.33*s
    for q in(-1,1): b.box('dark',p+up*.20*s+side*q*.17*s,(.07*s,.07*s,.34*s),bev=.01)
    x=d; y=side; z=x.cross(y); b.box('dark',c+x*.03*s,(.42*s,.25*s,.25*s),Matrix((x,y,z)).transposed(),.03*s); b.tint=(1,1,1); b.lathe('glow',c+x*.243*s,x,[(0,.095*s),(.006,.08*s),(.012,0)],14)
def lattice(q00,q10,q11,q01,nu,nv,y,t=.018): # tan struts over a dark sheet, between four (u,z) corners
    L=lambda i,j:(V((*q00,0))*(1-i)*(1-j)+V((*q10,0))*i*(1-j)+V((*q11,0))*i*j+V((*q01,0))*(1-i)*j)
    f=lambda i,j,o=0:P(L(i,j).x,L(i,j).y,y+o)
    for i in range(nu):
        for j in range(nv):
            a,c,d,e=f(i/nu,j/nv),f((i+1)/nu,j/nv),f((i+1)/nu,(j+1)/nv),f(i/nu,(j+1)/nv); m=(a+c+d+e)/4
            for p,q in((a,d),(c,e)): beam('matte',p,q,t,t)
            for p,q in(((a+c)/2,(c+d)/2),((c+d)/2,(d+e)/2),((d+e)/2,(e+a)/2),((e+a)/2,(a+c)/2)): beam('matte',p,q,t*.7,t*.7)
    for p,q in((f(0,0),f(1,0)),(f(1,0),f(1,1)),(f(1,1),f(0,1)),(f(0,1),f(0,0))): beam('matte',p,q,t*2.6,t*2.4)
# ---- hull: stepped LED stripe on both long sides, lattice below
for sd in(1,-1):
    y=1.52 if sd>0 else -1.52
    if sd<0: # the far side gets the same stripe, seen from behind
        n0=len(b.p); 
    for s in(-1,1):
        T=[(s*7.95,3.10),(s*3.72,3.10),(s*2.98,2.28),(s*1.85,2.28),(s*1.20,1.45)]; B_=[(s*7.55,2.72),(s*3.90,2.72),(s*3.16,1.90),(s*2.02,1.90),(s*1.66,1.45)]
        if sd>0: slab(T,B_,y,.12)
        if sd>0: b.tint=(.40,.32,.22); lattice((s*4.0,1.45),(s*8.0,1.45),(s*7.6,2.60),(s*3.75,2.60),7,2,y-.10*sd,.016)
        b.tint=(.028,.026,.026); face('matte',[P(s*3.0,.62,y-.2*sd),P(s*8.1,.95,y-.2*sd),P(s*7.6,2.7,y-.2*sd),P(s*3.0,2.7,y-.2*sd)],None,FY*sd); face('matte',[P(0,.55,y-.2*sd),P(s*3.0,.62,y-.2*sd),P(s*3.0,1.95,y-.2*sd),P(0,1.95,y-.2*sd)],None,FY*sd)
        if sd<0: continue
        b.tint=(.34,.27,.19); beam('matte',P(s*1.2,1.42,y-.06*sd),P(s*8.1,1.42,y-.06*sd),.06,.05)
        for i in range(12): a=pi*.5*(i/11); beam('matte',P(0,1.42,y-.08*sd),P(s*math.sin(a)*1.55,1.42-math.cos(a)*.78,y-.08*sd),.014,.014)
        for r in(.45,.8,1.15,1.5): 
            pts=[P(s*math.sin(a)*r,1.42-math.cos(a)*r*.5,y-.08*sd) for a in np.linspace(0,pi/2,9)]
            for i in range(8): beam('matte',pts[i],pts[i+1],.014,.014)
# stepped shoulder ribbon behind the arrays
for s in(-1,1): slab([(s*8.45,3.98),(s*3.05,3.98)],[(s*7.85,3.32),(s*3.05,3.32)],.55,.12); b.tint=TAN; beam('matte',P(s*7.75,3.22,.60),P(s*3.1,3.22,.60),.05,.05)
# decks
b.tint=(.085,.08,.075)
for s in(-1,1): b.box('matte',(-s*5.35,0,2.72),(5.1,2.86,.10)); b.box('matte',(-s*5.55,-.45,3.94),(4.9,1.75,.08)); b.box('dark',(-s*5.2,0,1.75),(5.2,2.3,1.75))
b.box('matte',(0,0,1.86),(6.0,2.86,.10)); b.box('dark',(0,-.1,1.25),(5.6,2.0,1.1)); b.tint=DK
for y in(-.75,.75): b.box('steel',(-.1,y,.80),(15.4,.16,.30))
for x in(-6.5,-3.2,0,3.2,6.5): b.box('steel',(x,0,.80),(.14,2.4,.22))
# ---- DJ booth
slab([(-2.55,3.14),(2.55,3.14)],[(-2.48,2.84),(2.48,2.84)],1.78,.16); b.tint=(.05,.05,.055); b.box('dark',(0,1.40,3.02),(4.5,.66,.08)); b.box('dark',(0,1.35,2.4),(4.3,.5,1.0)); b.tint=(1,1,1)
for i,u in enumerate((-.95,-.42,.42,.95)): b.box('dark',P(u,3.10,1.40),(.46,.48,.10),bev=.012); b.lathe('chrome',P(u,3.155,1.36),Z_,[(0,.15),(.014,.15),(.016,0)],24); b.box('glow',P(u,3.153,1.60),(.16,.04,.01),bev=.002)
b.box('dark',P(0,3.10,1.40),(.34,.46,.12),bev=.012)
for s in(-1,1):
    for k in range(2): b.tint=(.05,.05,.055); b.box('matte',P(s*2.05,2.25+k*.66,.85),(.80,.62,.62),bev=.02); b.lathe('dark',P(s*2.05,2.25+k*.66,1.165),FY,[(0,.27),(.012,.25),(-.05,.10),(-.02,0)],24)
b.tint=(1,1,1)
# ---- tower: two beams splaying into an A, screen, diamonds
YT=.05
for s in(-1,1):
    slab([(s*.98,9.85),(s*1.00,6.30),(s*3.60,3.05)],[(s*.52,10.15),(s*.50,6.02),(s*2.35,3.05)],YT,.22)
    b.tint=DK; beam('steel',P(s*.75,3.0,YT-.45),P(s*.75,9.9,YT-.35),.09,.09); 
    for i in range(9): z=3.2+i*.74; beam('steel',P(s*.75,z,YT-.45),P(s*.75,z+.70,YT-.2),.035,.035)
    for i in range(15): z=6.4+i*.24; b.tint=(.05,.05,.05); b.box('dark',P(s*1.06,z,YT-.05),(.10,.05,.05),bev=.006); b.tint=(1,1,1); b.lathe('glow',P(s*1.115,z,YT-.05),(-s,0,0),[(0,.018),(.012,.012),(.016,0)],6)
    slab([(s*1.0,6.72),(s*1.72,6.72)],[(s*1.0,6.36),(s*1.72,6.36)],YT-.02,.16); slab([(s*2.20,4.90),(s*3.95,4.90)],[(s*2.05,4.58),(s*3.62,4.58)],-.35,.10)
    b.tint=DK; beam('steel',P(s*3.7,4.7,-.45),P(s*4.4,3.98,-.45),.05,.05); beam('steel',P(s*3.3,4.6,-.45),P(s*3.0,3.98,-.45),.05,.05)
    diamond(s*2.28,6.55,.76,YT+.16)
    mover(P(s*2.28,7.36,YT),(0,.35,.9),.95); mover(P(s*3.10,6.42,YT),(-s*.95,.3,.1),.85); mover(P(s*2.28,5.30,YT),(0,.8,-.5),.95)
diamond(0,10.55,.78,YT+.18); diamond(0,7.68,1.48,YT+.26,True); mover(P(0,11.36,YT),(0,.15,1),1.0)
for s in(-1,1): mover(P(s*.95,10.36,YT),(-s*.9,.2,.35),.9)
slab([(-.12,9.42),(0,9.62),(.12,9.42)],[(-.12,9.06),(0,8.94),(.12,9.06)],YT+.16,.06,edge=.03); b.tint=DK; b.tube('steel',[P(0,9.62,YT+.13),P(0,9.85,YT+.13)],.010,5)
for u,z in((0,6.02),(0,6.24),(0,5.80),(-.22,6.02),(.22,6.02)): b.tint=(.05,.05,.05); b.lathe('dark',P(u,z,YT+.10),FY,[(-.12,.05),(0,.095),(.06,.10),(.05,.085)],16); b.tint=(1,1,1); b.lathe('glow',P(u,z,YT+.145),FY,[(0,.082),(.012,.06),(.018,0)],14)
# A-frame screen with its fretwork border and neon edge
b.tint=(1,1,1); face('mled',[P(0,5.45,YT+.10),P(1.95,3.50,YT+.10),P(-1.95,3.50,YT+.10)],[(0,5.45),(1.95,3.5),(-1.95,3.5)]); face('mled',[P(-1.95,3.50,YT+.10),P(1.95,3.50,YT+.10),P(1.10,2.65,YT+.10),P(-1.10,2.65,YT+.10)],[(-1.95,3.5),(1.95,3.5),(1.1,2.65),(-1.1,2.65)])
for s in(-1,1):
    fret((0,5.52),(s*2.05,3.47),YT+.13,.18); fret((s*2.05,3.47),(s*1.15,2.57),YT+.13,.18)
    for p,r in(((s*.06,5.66),(s*2.02,3.70)),((s*2.02,3.24),(s*1.30,2.52))):
        b.tint=(.05,.05,.05); beam('dark',P(*p,YT+.20),P(*r,YT+.20),.09,.08); b.tint=(1,1,1); a,c=P(*p,YT+.245),P(*r,YT+.245); n=round((c-a).length/.115)
        for i in range(n): b.lathe('neo',a.lerp(c,(i+.5)/n),FY,[(0,.043),(.014,.034),(.02,0)],8)
# white flower star floating over the booth
c=P(0,4.12,.62); b.tint=(1.1,1.08,1.02)
for i in range(12):
    a=pi*i/6+pi/2; d=V((math.cos(a),0,math.sin(a))); t=V((-d.z,0,d.x)); L=.92 if i%2==0 else .58; w=.17 if i%2==0 else .13; bow=.14 if i%2==0 else -.05
    for q in(-1,1): b.tube('cloth',[c+d*L*k+t*q*w*math.sin(pi*k**.8)+FY*(bow*math.sin(pi*k)+.03*q) for k in np.linspace(0,1,10)],.017,5)
    b.tube('cloth',[c+d*L*k+FY*(-.05*math.sin(pi*k)) for k in(0,.3,.6)],.010,4)
b.tint=DK; b.tube('steel',[c-FY*.05,P(0,4.12,YT+.12)],.02,6); b.tint=(1,1,1); b.lathe('neo',c+FY*.02,FY,[(0,.06),(.03,.04),(.04,0)],12)
for s in(-1,1): # strings of felt balls
    for i,cl in enumerate(((.05,.05,.05),(.05,.05,.05),(.72,.44,.05),(.70,.26,.03),(.62,.05,.03),(.55,.04,.04))): b.tint=cl; r=.062; b.lathe('cloth',P(s*1.42,7.72-i*.155,YT+.33),Z_,[(-r,0),(-r*.7,r*.72),(0,r),(r*.7,r*.72),(r,0)],12)
b.tint=(1,1,1)
# ---- line arrays on masts, with lamps and a flame jet each
for s in(-1,1):
    X=s*5.72; z=7.05
    for k in range(9):
        a=.02*max(0,k-3)**1.2; b.tint=(.052,.05,.05); b.box('matte',P(X,z-.21,1.02-.02*k-.0),(1.20,.72,.405),Matrix.Rotation(-a,3,'X'),.02); b.tint=(.10,.095,.09); 
        for q in(-.12,-.04,.04,.12): b.box('dark',P(X,z-.21+q,1.385-.02*k),(1.12,.012,.05),Matrix.Rotation(-a,3,'X'),0)
        for q in(-1,1): b.tint=(.16,.16,.16); b.box('steel',P(X+q*.615,z-.21,.95-.02*k),(.03,.12,.30),bev=.004)
        z-=.42
    b.tint=DK; b.box('steel',P(X,7.12,.95),(1.3,.6,.10)); 
    for q in(-1,1):
        for y in(.10,.45): beam('steel',P(X+q*.25,2.8,y),P(X+q*.25,7.2,y),.05,.05)
        for i in range(7): beam('steel',P(X+q*.25,2.9+i*.6,.10),P(X+q*.25,3.45+i*.6,.45),.028,.028); beam('steel',P(X-q*.25,2.9+i*.6,.10),P(X+q*.25,3.45+i*.6,.10),.028,.028)
    mover(P(X-.88,6.75,.75),(.9,.45,.1),1.05); mover(P(X+.88,6.75,.75),(-.9,.45,.1),1.05); b.tint=(.05,.05,.05); b.box('dark',P(X,7.35,.7),(.62,.5,.32),bev=.02); mover(P(X+.10,7.58,.75),(s*.2,.4,.9),1.1)
    b.tint=(.30,.30,.31); b.tube('steel',[P(X-.24,7.4,.55),P(X-.24,8.35,.55)],.035,8); b.lathe('steel',P(X-.24,8.35,.55),Z_,[(0,.05),(.10,.14),(.20,.15),(.19,.13),(.09,.04)],16); empty(f'fire_{0 if s<0 else 1}',P(X-.24,8.58,.55)); b.lathe('steel',P(X-.62,4.3,-.05),Z_,[(0,.0),(0,.16),(.9,.16),(1.0,.05),(1.05,0)],16)
    b.tint=(1,1,1); mover(P(s*4.45,2.86,1.05),(0,.9,.25),1.1)
    b.lathe('glow',P(s*3.3,1.62,1.46),FY,[(0,.075),(.02,.06),(.03,0)],14)
b.lathe('glow',P(0,1.62,1.46),FY,[(0,.075),(.02,.06),(.03,0)],14)
# rails and back of the stage: truss, generator, ladder
for s in(-1,1):
    b.tint=DK; q=[P(s*3.2,4.0,-1.30),P(s*7.9,4.0,-1.30)]
    for z in(.5,1.0): b.tube('steel',[p+Z_*z for p in q],.022,6)
    for i in range(6): p=q[0].lerp(q[1],i/5); b.tube('steel',[p,p+Z_],.022,6)
    b.tube('steel',[P(s*7.9,5.0,-1.30),P(s*7.9,5.0,.40),P(s*7.9,4.0,.40)],.022,6); beam('steel',P(s*.8,8.6,-.3),P(s*2.6,3.98,-1.25),.08,.08); beam('steel',P(s*.8,5.2,-.3),P(s*1.6,2.0,-1.25),.06,.06)
    b.tint=(1,1,1); b.box('red',P(8.05,1.55,s*1.2),(.04,.3,.10),bev=.006)
# ---- the animal's head: flat bronze facets
R_=[(6.9,1.36,.85,3.55),(7.75,1.42,.95,4.05),(8.55,1.30,1.45,4.45),(9.35,1.02,2.0,4.10),(10.15,.66,2.32,3.60),(10.85,.30,2.48,3.12)]
def sect(x,w,zb,zt): h=zt-zb; return [(x,.0,zt+.06*h),(x+.10,.55*w,zt-.03*h),(x-.06,w,zt-.36*h),(x+.08,.86*w,zb+.30*h),(x-.04,.42*w,zb),(x,0,zb-.03*h)]
S=[sect(*r) for r in R_]; tip_=(11.35,0,2.72)
for s in(-1,1):
    G=[[V((p[0]+.05*math.sin(i*3.1+j*2),s*p[1],p[2]+.05*math.sin(i*2.3+j*1.7))) if 0<j<5 else V((p[0],0,p[2])) for j,p in enumerate(r)] for i,r in enumerate(S)]
    def tri(a,c,d,ref):
        n=(c-a).cross(d-a); k=rr(.72,1.25); b.tint=(k,k*rr(.92,1.02),k*rr(.85,1.05)); b.add('gold',[a,c,d],[(0,1,2) if n.dot((a+c+d)/3-ref)>0 else (0,2,1)],smooth=False)
    for i in range(5):
        for j in range(5):
            a,c,d,e=G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]; ref=V((R_[i][0]+.4,0,(R_[i][2]+R_[i][3])/2))
            if (i+j)%2: tri(a,c,d,ref); tri(a,d,e,ref)
            else: tri(a,c,e,ref); tri(c,d,e,ref)
            b.tint=TAN; beam('matte',a,c,.022,.022); beam('matte',c,d,.022,.022); beam('matte',(a if (i+j)%2 else c),(d if (i+j)%2 else e),.016,.016)
    for j in range(5): tri(G[5][j],V(tip_),G[5][j+1],V((10.7,0,2.8)))
    # brow, ear crest swept back, glowing eye
    a,c,d,e=V((9.75,s*.80,3.62)),V((8.75,s*1.42,4.12)),V((7.35,s*1.72,4.72)),V((8.35,s*1.15,4.45)); ref=V((8.6,0,3.4)); tri(a,c,e,ref); tri(c,d,e,ref); tri(a,V((8.7,s*1.30,3.78)),c,ref); tri(c,V((8.7,s*1.30,3.78)),d,ref)
    a,c,d=V((8.3,s*.55,4.45)),V((7.55,s*.95,4.10)),V((6.5,s*1.0,5.15)); tri(a,c,d,V((8,0,3))); tri(V((8.3,s*.25,4.5)),a,d,V((8,s*2,3)))
    b.tint=(1,1,1); q=[V((9.62,s*.93,3.42)),V((9.02,s*1.21,3.62)),V((9.10,s*1.19,3.40))]; n=(q[1]-q[0]).cross(q[2]-q[0]); q=[p+V((.05,s*.05,.01)) for p in q]; b.add('neo',q,[(0,1,2) if n.y*s>0 else (0,2,1)],smooth=False)
# tail: open lattice wing sweeping up on both sides
for y in(-1.15,1.15): b.tint=(.40,.17,.09); lattice((6.9,1.05),(8.05,1.05),(9.85,3.75),(8.75,3.75),3,7,y,.022)
b.tint=(.40,.17,.09)
for i in range(6): t=i/5; [beam('matte',P(u0+(u1-u0)*t,1.05+2.7*t,-1.15),P(u0+(u1-u0)*t,1.05+2.7*t,1.15),.04,.04) for u0,u1 in((6.9,8.75),(8.05,9.85))]
b.tint=DK
for y in(-.9,.9): b.tube('steel',[P(8.6,3.7,y),P(9.6,5.9,y)],.022,6); b.tint=(.02,.02,.02); p=P(9.6,5.9,y); b.add('cloth',[p,p+V((-.75,.05,-.25)),p-V((-.18,0,.60))],[(0,1,2),(2,1,0)]); b.tint=DK
b.tint=(1,1,1)
for y in(-.62,.62): b.lathe('glow',(10.55,y*.75,2.62),(1,0,0),[(0,.07),(.02,.055),(.03,0)],12)
for s in(-1,1): empty('head_'+('L' if s>0 else 'R'),(10.6,s*.47,2.62))
# wireless driving console on the front deck
st=empty('steer',(6.18,-.45,5.0)); w=B2(); w.torus('black',(0,0,0),V((-.6,0,.8)).normalized(),.15,.014,20,6)
q=V((.8,0,.6))
for i in range(3): a=i*2*pi/3; w.tube('black',[(0,0,0),(q*math.cos(a)+V((0,1,0))*math.sin(a))*.15],.010,5)
w=B2(); w.box('dark',(0,0,-.4),(.02,.02,.02)); w.make('steer',parent=st); empty('seat',(5.55,-.45,5.65)); b.make('body')
for n,x in(('F',5.3),('F_',4.25),('R',-4.25),('R_',-5.3)):
    for sd in('L','R'): wheel(n[0]+sd+('2' if '_' in n else ''),x,.98 if sd=='L' else -.98,.47,.34,rim=(.20,.20,.21))
finish_('galaxy')
