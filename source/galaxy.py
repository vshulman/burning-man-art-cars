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
    y=1.52 if sd>0 else -1.52; hc_=lambda s,v:(6.85 if s<0 else v) # the head covers this end
    if sd<0: # the far side gets the same stripe, seen from behind
        n0=len(b.p); 
    for s in(-1,1):
        T=[(s*(7.20 if s<0 else 7.95),3.10),(s*3.72,3.10),(s*2.98,2.28),(s*1.85,2.28),(s*1.20,1.45)]; B_=[(s*(6.90 if s<0 else 7.55),2.72),(s*3.90,2.72),(s*3.16,1.90),(s*2.02,1.90),(s*1.66,1.45)]
        if sd>0: slab(T,B_,y,.12)
        if sd>0: b.tint=(.40,.32,.22); lattice((s*4.0,1.45),(s*hc_(s,8.0),1.45),(s*hc_(s,7.6),2.60),(s*3.75,2.60),7,2,y-.10*sd,.016)
        b.tint=(.028,.026,.026); face('matte',[P(s*3.0,.62,y-.2*sd),P(s*hc_(s,7.5),.95,y-.2*sd),P(s*hc_(s,7.6),2.7,y-.2*sd),P(s*3.0,2.7,y-.2*sd)],None,FY*sd); face('matte',[P(0,.55,y-.2*sd),P(s*3.0,.62,y-.2*sd),P(s*3.0,1.95,y-.2*sd),P(0,1.95,y-.2*sd)],None,FY*sd)
        if sd<0: continue
        b.tint=(.34,.27,.19); beam('matte',P(s*1.2,1.42,y-.06*sd),P(s*hc_(s,8.1),1.42,y-.06*sd),.06,.05)
        for i in range(12): a=pi*.5*(i/11); beam('matte',P(0,1.42,y-.08*sd),P(s*math.sin(a)*1.55,1.42-math.cos(a)*.78,y-.08*sd),.014,.014)
        for r in(.45,.8,1.15,1.5): 
            pts=[P(s*math.sin(a)*r,1.42-math.cos(a)*r*.5,y-.08*sd) for a in np.linspace(0,pi/2,9)]
            for i in range(8): beam('matte',pts[i],pts[i+1],.014,.014)
# stepped shoulder ribbon behind the arrays
for s in(-1,1): slab([(s*(7.10 if s<0 else 8.0),3.98),(s*3.05,3.98)],[(s*(6.9 if s<0 else 7.5),3.32),(s*3.05,3.32)],.55,.12); b.tint=TAN; beam('matte',P(s*(6.9 if s<0 else 7.5),3.22,.60),P(s*3.1,3.22,.60),.05,.05)
# decks
b.tint=(.085,.08,.075)
for s in(-1,1): b.box('matte',((5.0 if s<0 else -5.35),0,2.72),((4.4 if s<0 else 5.1),2.86,.10)); b.box('matte',(-s*5.55,-.45,3.94),(4.9,1.75,.08)); b.box('dark',(-s*5.2,0,1.75),(5.2,2.3,1.75))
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
# ---- tower: two beams splaying into an A, screen, diamonds. Its back follows Vlad's own photo from behind (Dec 29): cut-out steel posts,
# bulbs down both edges, cross bars, an equipment box and cables
YT=.05; YK=YT-.235; STL=(.68,.72,.77); BY=-FY
def rib(p,r,w=.05,y=YK,d=.022): beam('steel',P(p[0],p[1],y),P(r[0],r[1],y),w,d,(0,-1,0))
def web(q00,q10,q11,q01,y=YK): # one cut-out module between four corners: solid border, crossed ribs, a small diamond of ribs in the middle
    L=lambda i,j:tuple((q00[k]*(1-i)+q10[k]*i)*(1-j)+(q01[k]*(1-i)+q11[k]*i)*j for k in(0,1)); b.tint=STL; I=[L(.17,.07),L(.83,.07),L(.83,.93),L(.17,.93)]; O=[q00,q10,q11,q01]
    b.tint=(.4,.4,.4); face('dark',[P(*c,y+.010) for c in O],None,BY); b.tint=STL
    for k in range(4): face('steel',[P(*O[k],y),P(*O[(k+1)%4],y),P(*I[(k+1)%4],y),P(*I[k],y)],None,BY)
    for a,c in((0,2),(1,3)): rib(I[a],I[c],.026,y)
    m=[L(.5,.07),L(.83,.5),L(.5,.93),L(.17,.5)]
    for k in range(4): rib(m[k],m[(k+1)%4],.022,y)
    rib(m[1],m[3],.024,y); rib(m[0],m[2],.018,y)
def bulb(p,d): # frosted bulb on a short holder
    p=V(p); d=V(d).normalized(); b.tint=(.07,.07,.075); b.lathe('dark',p,d,[(0,.02),(.05,.022),(.055,.032),(.075,.032)],8); b.tint=(1,1,1); b.lathe('glow',p+d*.075,d,[(0,.026),(.03,.040),(.06,.036),(.085,.0)],8)
def backpost(s):
    To=[(s*.98,9.85),(s*1.0,6.30),(s*3.6,3.05)]; Ti=[(s*.52,10.15),(s*.50,6.02),(s*2.35,3.05)]; mix=lambda p,q,t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
    for k,n in((0,8),(1,7)):
        for i in range(n): a,c=i/n+.004,(i+1)/n-.004; web(mix(Ti[k],Ti[k+1],a),mix(To[k],To[k+1],a),mix(To[k],To[k+1],c),mix(Ti[k],Ti[k+1],c))
    for i in range(14): z=6.45+i*.25; bulb(P(s*1.0,z,YT-.12),(-s,0,0)); (z<9.4) and bulb(P(s*.50,z,YT-.12),(s,0,0))
    n_=V((-s*3.25,0,2.6)).normalized()
    for i in range(6): p=mix(To[1],To[2],(i+.6)/6.4); bulb(P(p[0],p[1],YT-.12),n_)
for s in(-1,1):
    slab([(s*.98,9.85),(s*1.00,6.30),(s*3.60,3.05)],[(s*.52,10.15),(s*.50,6.02),(s*2.35,3.05)],YT,.22)
    backpost(s)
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
# the tower from behind: cut-out steel triangle behind the screen, cross bars, box, cables
b.tint=(.4,.4,.4); face('dark',[P(0,5.45,YT-.03),P(1.95,3.50,YT-.03),P(1.10,2.65,YT-.03),P(-1.10,2.65,YT-.03),P(-1.95,3.50,YT-.03)],None,BY)
for s in(-1,1):
    b.tint=STL; rib((0,5.42),(s*1.98,3.44),.20,YT-.06); rib((s*1.98,3.50),(s*1.10,2.62),.14,YT-.06)
    for a,c in(((0,4.98),(s*.85,3.5)),((s*.45,4.72),(0,3.5)),((s*.85,3.5),(s*.98,4.2)),((s*.85,3.5),(s*1.55,3.62)),((0,3.5),(s*.62,2.68)),((s*.85,3.5),(s*.62,2.68)),((s*1.6,3.5),(s*.9,2.72))): rib(a,c,.05,YT-.055)
b.tint=STL; rib((-1.65,3.5),(1.65,3.5),.08,YT-.06); rib((0,5.2),(0,2.7),.05,YT-.055)
for z,w,h in((9.72,.62,.09),(8.42,.54,.06),(7.02,.56,.17)): b.tint=(.34,.37,.41); b.box('steel',P(0,z,YT-.18),(2*w,.10,h),bev=.012)
b.tint=(.17,.20,.23); b.box('steel',P(-.18,8.20,YT-.30),(.52,.24,.36),bev=.02); b.box('dark',P(-.18,8.20,YT-.425),(.42,.012,.26),bev=.004); b.box('steel',P(.02,9.62,YT-.26),(.38,.08,.12),bev=.01)
b.tint=(.30,.33,.37)
for i in range(16): # loose cables
    z=(9.6,8.45,6.95,6.1)[i%4]+rr(-.1,.1); u=rr(-.34,.34); q=[(u,z,YT-.22),(u+rr(-.2,.2),z+rr(.0,.18),YT-.30-rr(0,.08)),(u+rr(-.28,.28),z-rr(.15,.40),YT-.28),(rr(-.42,.42),z-rr(.35,.75),YT-.20)]; b.tube('black',[P(*c_) for c_ in cat(q,4)],.009,4,cap=False)
b.tint=(1,1,1)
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
    b.tint=(.30,.30,.31); b.tube('steel',[P(X-.24,7.4,.55),P(X-.24,8.36,.55)],.024,8); b.lathe('steel',P(X-.24,8.32,.55),Z_,[(-.02,.024),(0,.06),(.15,.06),(.16,.115),(.19,.115),(.20,.05),(.17,.04)],14); empty(f'fire_{0 if s<0 else 1}',P(X-.24,8.58,.55));
    b.tint=(1,1,1); mover(P(s*4.45,2.86,1.05),(0,.9,.25),1.1)
    b.lathe('glow',P(s*3.3,1.62,1.46),FY,[(0,.075),(.02,.06),(.03,0)],14)
b.lathe('glow',P(0,1.62,1.46),FY,[(0,.075),(.02,.06),(.03,0)],14)
# deck rails: only the bent loops that show in photos 02 and 11. The back itself has no photo and stays plain
for s in(-1,1):
    b.tint=DK; b.tube('steel',[P(s*4.30,3.98,-.95),P(s*4.30,4.92,-.95),P(s*3.20,4.86,-.95),P(s*2.72,3.98,-.95)],.026,7); b.tube('steel',[P(s*7.75,3.98,-1.10),P(s*7.75,4.85,-1.10),P(s*7.55,4.98,-.95),P(s*7.55,4.98,-.25),P(s*7.75,4.70,-.15),P(s*7.75,3.98,-.15)],.026,7)
    beam('steel',P(s*.8,5.2,-.3),P(s*1.6,2.0,-1.25),.06,.06)
# ---- the animal's head, traced in side view from photos 15 and 03: snout, crest, brow and a chest with a round slatted grille.
# Its front and width have no clear photo (widths are a guess); the side away from the crowd keeps the same plain facets without the grille
GOLDS=(1.0,.88,1.12,.80,1.02,.93); gi=[0]; ref=V((7.9,0,3.0))
def tri(*v,ref=ref,dk=1):
    v=[V(p) for p in v]; n=(v[1]-v[0]).cross(v[2]-v[0]); c=sum(v,V())/len(v); gi[0]+=1; k=GOLDS[gi[0]*7%6]*dk; b.tint=(k,k*.97,k*.93); f=tuple(range(len(v))); b.add('gold',v,[f if n.dot(c-ref)>0 else f[::-1]],smooth=False)
def seam(*v):
    b.tint=(.06,.05,.045); v=[V(p) for p in v]
    for p,q in zip(v,v[1:]+v[:1]): b.tube('steel',[p,q],.011,4,cap=False)
def fac(*v,**k): tri(*v,**k); seam(*v)
for s in(-1,1):
    Q=lambda x,y,z:(x,y*s,z)
    A=Q(10.21,.07,3.62); R1=Q(9.72,0,3.86); R2=Q(8.86,0,4.02); R4=Q(8.47,0,4.45); R5=Q(7.73,0,4.36); R6=Q(6.95,0,4.10)
    S1=Q(9.62,.40,3.70); S2=Q(9.28,.66,3.44); S3=Q(8.80,.66,3.94); J1=Q(9.33,.46,2.92); J2=Q(8.67,.92,3.17); J3=Q(7.88,1.28,3.23); K1=Q(8.28,1.04,3.86); K2=Q(7.18,1.40,4.20); K3=Q(7.50,1.46,3.78); K4=Q(6.73,1.52,3.62); C=Q(8.24,.52,4.05); CB=Q(8.82,.10,4.23); J4=Q(6.95,1.50,3.16)
    for t in((A,R1,S1),(A,S1,J1),(S1,S2,J1),(R1,S3,S1),(R1,R2,S3),(S1,S3,S2),(S2,S3,K1),(S2,K1,J2),(S2,J2,J1),(K1,J3,J2),(K1,K3,J3),(K1,K2,K3),(K3,K4,J3),(K2,K4,K3),(S3,C,K1),(C,K2,K1),(J3,K4,J4),(S3,R2,CB),(S3,CB,C),(CB,R4,C),(C,R4,R5),(C,R5,K2),(R5,R6,K2)): fac(*t)
    if s>0: CM=(CB[0],-CB[1],CB[2]); fac(R2,CB,CM); fac(CB,R4,CM); b.tint=(.02,.018,.016); b.box('dark',(8.35,0,2.95),(1.5,1.3,.5),bev=.02)
    mj=Q(9.33,0,2.90); mk=Q(8.67,0,3.05); ml=Q(7.88,0,3.05); fac(A,J1,mj,dk=.8); fac(J1,J2,mk,mj,dk=.8); fac(J2,J3,ml,mk,dk=.8)
    # chest
    cr=V((7.9,0,2.2)); N0=Q(9.14,.52,3.00); N1=Q(9.49,.58,1.98); N2=Q(9.17,.80,2.33); N3=Q(8.82,.92,2.88); N4=Q(8.47,1.18,2.78); N5=Q(8.62,1.12,1.98); N6=Q(7.10,1.50,3.20); N7=Q(6.63,1.52,3.00); N8=Q(6.87,1.50,2.06); B0=Q(9.36,.60,1.15); B1=Q(8.50,1.14,1.15); B2_=Q(7.0,1.50,1.15); M0=Q(9.22,0,3.0); M1=Q(9.56,0,1.98); M2=Q(9.42,0,1.15); J5=Q(7.88,1.30,3.20)
    for t in((N0,N1,N2),(N0,N2,N3),(N3,N4,N5),(N3,N5,N2),(N2,N5,N1),(N4,J5,N5),(N6,N7,N8),(N1,N5,B1,B0),(M0,N0,N1,M1),(M1,N1,B0,M2)): fac(*t,ref=cr)
    fac(J5,N6,N8,B2_,B1,N5,ref=cr); fac(N0,N3,J2,ref=V((9,0,2))); fac(N3,N4,J5,ref=V((8.4,0,2)))
    if s>0: # crowd side: the narrow dark slit and the round grille with slanted slats
        o_=V((.03,.03,0)); b.tint=(.02,.018,.016); p=[V(N2)*.86+V(N3)*.14+o_,V(N3)*.80+V(N2)*.20+o_,V(N3)*.62+V(N5)*.30+V(N2)*.08+o_]; b.add('dark',p,[(0,1,2),(2,1,0)],smooth=False)
        gc=V((7.86,0,2.30)); a_,b_,c_=V(J5),V(N8),V(B1); pn=(b_-a_).cross(c_-a_).normalized(); pn=pn if pn.y>0 else -pn
        def on(x,z,o=.0): y=a_.y-(pn.x*(x-a_.x)+pn.z*(z-a_.z))/pn.y; return V((x,y,z))+pn*o
        Rg=.50; pts=[on(gc.x+Rg*math.cos(2*pi*i/36),gc.z+Rg*math.sin(2*pi*i/36),.018) for i in range(36)]; b.tint=(.03,.026,.022); b.add('dark',pts,[tuple(range(36)),tuple(reversed(range(36)))],smooth=False); b.tint=(.80,.76,.70); b.tube('gold',[p+pn*.01 for p in pts],.022,6,closed=True)
        e1=(on(gc.x-1,gc.z+1)-on(gc.x,gc.z)).normalized(); e2=pn.cross(e1)
        for i in range(-4,5):
            d_=i*.108; h_=math.sqrt(max(0,Rg*Rg-d_*d_))*.97; c0=on(gc.x,gc.z,.040)+e2*d_; k=.9+.1*(i%2); b.tint=(k,k*.97,k*.93); b.box('gold',c0,(2*h_,.052,.03),Matrix((e1,e2,pn)).transposed(),.006)
b.tint=(.03,.028,.026); b.box('dark',(7.45,0,2.1),(1.0,2.4,1.9),bev=.02)
# ---- tail: a solid dark wing leaning out at about 45 degrees with one patterned stripe (photo 15); flags stand on top
YF,YB=1.60,-1.40; WT,WB=3.86,1.35; sl=lambda u,z:u-(WT-z)*.93
def wing(u0,u1,z0,z1,y,m,t,n=FY): b.tint=t; face(m,[P(sl(u0,z1),z1,y),P(sl(u1,z1),z1,y),P(sl(u1,z0),z0,y),P(sl(u0,z0),z0,y)],None,n)
BR=(.085,.066,.058); wing(7.97,10.04,WB,WT,YF,'matte',BR); wing(7.97,10.04,WB,WT,YB,'matte',(.05,.045,.042),-FY)
b.tint=(.055,.05,.046); e_=[P(10.04,WT,YF),P(10.04,WT,YB),P(sl(10.04,WB),WB,YB),P(sl(10.04,WB),WB,YF)]; face('matte',e_,None,V((-1,0,-.8))); face('matte',[P(7.97,WT,YF),P(10.04,WT,YF),P(10.04,WT,YB),P(7.97,WT,YB)],None,Z_); face('matte',[P(sl(7.97,WB),WB,YF),P(sl(10.04,WB),WB,YF),P(sl(10.04,WB),WB,YB),P(sl(7.97,WB),WB,YB)],None,-Z_); face('matte',[P(7.97,WT,YF),P(7.97,WT,YB),P(sl(7.97,WB),WB,YB),P(sl(7.97,WB),WB,YF)],None,V((1,0,0)))
b.tint=(.30,.235,.17)
for u in(7.97,10.04): beam('matte',P(u,WT,YF+.012),P(sl(u,WB),WB,YF+.012),.035,.03)
for z in(WT,WB): beam('matte',P(sl(7.97,z),z,YF+.012),P(sl(10.04,z),z,YF+.012),.035,.03)
ZP=3.78; pa=lambda u,z,o=.016:P(sl(u+.075,z),z,YF+o); wing(8.33,9.42,WB+.10,ZP,YF+.010,'matte',(.27,.125,.085)); b.tint=(.52,.38,.25)
for u in(8.36,9.40): beam('matte',pa(u-.075,ZP),pa(u-.075,WB+.1),.035,.02)
b.tint=(.12,.055,.042); nz=18; nu=8 # small repeated fret pattern on the stripe
for i in range(nz):
    for j in range(nu):
        z=WB+.17+(ZP-WB-.22)*(i+.5)/nz; u=8.36+1.0*(j+.5)/nu-.03; q=.045; c0=pa(u,z,.020)
        if (i+j)%2: beam('matte',c0+V((-q,0,-q)),c0+V((q,0,q)),.016,.008); beam('matte',c0+V((-q,0,q)),c0+V((q,0,-q)),.016,.008)
        else:
            for a,c in(((-q,-q),(q,-q)),((q,-q),(q,q)),((q,q),(-q,q))): beam('matte',c0+V((a[0],0,a[1])),c0+V((c[0],0,c[1])),.013,.008)
for u,y,L in((8.45,.95,1.35),(8.95,.35,1.6)): # black flags on leaning poles
    p,q=P(u,WT,y),P(u+L*.55,WT+L*1.0,y); b.tint=DK; b.tube('steel',[p,q],.018,6); d=(q-p).normalized(); G_=[]
    for i in range(9): k=i/8; G_.append([q-d*(.06+.95*j/4*(1-.80*k))+V((-(.50*k),.07*math.sin(k*7+j),-.62*k)) for j in range(5)])
    b.tint=(.022,.02,.02); b.grid('cloth',G_); 
b.tint=(1,1,1)
for y in(-1.0,1.2): p=P(sl(10.04,2.1),2.1,y); b.box('red',p+V((-.03,0,0)),(.04,.28,.09),bev=.006)
for s in(-1,1): empty('head_'+('L' if s>0 else 'R'),(9.62,s*.40,1.60))
# wireless driving console on the front deck
st=empty('steer',(6.18,-.45,5.0)); w=B2(); w.torus('black',(0,0,0),V((-.6,0,.8)).normalized(),.15,.014,20,6)
q=V((.8,0,.6))
for i in range(3): a=i*2*pi/3; w.tube('black',[(0,0,0),(q*math.cos(a)+V((0,1,0))*math.sin(a))*.15],.010,5)
w=B2(); w.box('dark',(0,0,-.4),(.02,.02,.02)); w.make('steer',parent=st); empty('seat',(5.55,-.45,5.65)); b.make('body')
for n,x in(('F',5.3),('F_',4.25),('R',-4.25),('R_',-5.3)):
    for sd in('L','R'): wheel(n[0]+sd+('2' if '_' in n else ''),x,.98 if sd=='L' else -.98,.47,.34,rim=(.20,.20,.21))
finish_('galaxy')
