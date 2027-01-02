# Mayan Warrior, the rebuilt car. Measured from three photos at once (builder's site lmd.art, Dec 29): y=0 is the centre line, z=0 the ground. +x forward (the animal head), the stage faces +y. u runs to the right as the crowd sees it (u = -x)
from vic import *
random.seed(24); b=B2()
_ad=b.add
def _add(m,*a,**k): # day shade: painted steel is dusty dark grey, not black
    t=b.tint
    if m in('matte','steel') and max(t)<.13: b.tint=tuple(x*1.9+.018 for x in t)
    _ad({'matte':'gxs','steel':'gxs','gold':'gxg'}.get(m,m),*a,**k); b.tint=t
b.add=_add
M['gxs']=mat('gxs',(1,1,1),.55,.35,nor='alu_n.jpg',ns=.2); M['gxg']=mat('gxg',(.90,.66,.385),.46,.22,nor='alu_n.jpg',ns=.30); M['mled']=mat('mled',(.235,.175,.145),.34,.08,emit=(1,1,1)); M['neo']=mat('neo',(.30,.26,.22),.35,0,emit=(1,1,1)); M['gold']=mat('gold',(.90,.66,.385),.46,.22,nor='alu_n.jpg',ns=.30)
TAN=(.62,.49,.32); DK=(.16,.143,.13); FY=V((0,1,0))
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
    a,c=P(*p0,y),P(*p1,y); d=c-a; L=d.length; d/=L; s=FY.cross(d).normalized(); b.tint=(.20,.125,.07); mid=(a+c)/2; beam('matte',a,c,w,.02); b.tint=(.84,.56,.27)
    for q in(-1,1): beam('matte',a+s*q*w*.46+FY*.018,c+s*q*w*.46+FY*.018,.018,.02)
    n=max(2,round(L/(w*.62)))
    for i in range(n):
        k0,k1=a+d*L*i/n,a+d*L*(i+1)/n; g=1 if i%2 else -1; beam('matte',k0-s*g*w*.42+FY*.018,k1+s*g*w*.42+FY*.018,.016,.018); beam('matte',k0+s*g*w*.12+FY*.018,k1-s*g*w*.12+FY*.018,.011,.016)
    b.tint=(1,1,1)
def backstar(u,z,y,r=.33): # steel star on the back of a diamond, with the lens hole beside it (a sunset photo)
    b.tint=(.72,.74,.77)
    for i in range(8):
        a=pi*i/4; l=r if i%2==0 else r*.5; d,t=V((-math.cos(a),0,math.sin(a))),V((math.sin(a),0,math.cos(a))); c=P(u,z,y); face('matte',[c-t*.028,c+d*l,c+t*.028],None,-FY)
    b.tint=(.02,.02,.02); b.lathe('dark',P(u+.07,z-.10,y),-FY,[(0,.085),(.012,.075),(.004,.06)],16); b.tint=(1,1,1); b.lathe('chrome',P(u+.07,z-.10,y),-FY,[(.003,.06),(.012,0)],14)
def diamond(u,z,r,y,big=False):
    # stepped square stood on its corner. LED face, steps at each corner, neon bars on the four edges
    R=lambda a,c:(u+(a-c)*.7071,z+(a+c)*.7071); h=r*.7071*1.0; st=h*(.115 if big else .165)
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
        j=(i+1)%20; b.tint=(.80,.52,.24); face('matte',[P(*I[i],y),P(*I[j],y),P(*O[j],y+.03),P(*O[i],y+.03)]); b.tint=DK
        c=V((O[i][0]+O[j][0]-2*u,0,O[i][1]+O[j][1]-2*z)); face('matte',[P(*O[i],y+.03),P(*O[j],y+.03),P(*O[j],y-.22),P(*O[i],y-.22)],None,V((-c.x,0,c.z))); face('matte',[P(*C,y-.22),P(*O[i],y-.22),P(*O[j],y-.22)],None,-FY)
    backstar(u,z,y-.232)
    b.tint=(.30,.24,.17)
    for i in range(20): beam('matte',P(*[(I[i][k]+O[i][k])/2 for k in(0,1)],y+.022),P(*[(I[(i+1)%20][k]+O[(i+1)%20][k])/2 for k in(0,1)],y+.022),.022,.02)
    b.tint=(1,1,1)
    for q in range(4): # blinder bars along the edges
        a0,c0,a1,c1=h+.05,-h*.56,h+.05,h*.56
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
        for rr_,cl in((.36,(.55,.36,.20)),):
            b.tint=cl; k=h*rr_; q=[R(k,k),R(-k,k),R(-k,-k),R(k,-k)]; face('matte',[P(*p,y+.012+(rr_<.3)*.008) for p in q])
        b.tint=(.02,.02,.02); b.lathe('dark',P(u,z,y+.022),FY,[(0,h*.17),(.02,h*.17),(.022,h*.10),(-.0,0)],16); b.tint=(1,1,1); b.lathe('glow',P(u,z,y+.030),FY,[(0,h*.09),(.01,0)],12)
    b.tint=(1,1,1)
import os,json
MV=[]; HEADS=os.environ.get('HEADS')=='1'
def mover(p,d,s=1.0,up=(0,0,1)): # moving head lamp: base, yoke, head, lens; up = the way it is mounted
    p=V(p); d=V(d).normalized(); up=V(up).normalized(); side=d.cross(up); side=side.normalized() if side.length>.1 else (V((0,1,0)) if abs(up.x)>.5 else V((1,0,0))); fw=up.cross(side); B=Matrix((side,fw,up)).transposed(); b.tint=(.045,.045,.05); b.box('dark',p,(.30*s,.26*s,.12*s),B,.015*s); c=p+up*.37*s
    MV.append([round(x,3) for x in (p.x,p.z,-p.y,d.x,d.z,-d.y,up.x,up.z,-up.y,s)])
    if not HEADS: b.tint=(1,1,1); return
    for q in(-1,1): b.box('dark',p+up*.22*s+side*q*.17*s,(.07*s,.07*s,.38*s),B,.01)
    x=d; y=side; z=x.cross(y); b.box('dark',c+x*.03*s,(.42*s,.25*s,.25*s),Matrix((x,y,z)).transposed(),.03*s); b.tint=(1,1,1); b.lathe('glow',c+x*.243*s,x,[(0,.095*s),(.006,.08*s),(.012,0)],14)
def strip(p,q,w,d,m='matte'): # a bar with no back, for lattice in front of a wall
    x=(q-p).normalized(); t=FY.cross(x).normalized()*w/2; o=FY*d/2; v=[p+t-o,p+t+o,p-t+o,p-t-o,q+t-o,q+t+o,q-t+o,q-t-o]; F=[]
    for a,c,n in((0,1,t),(1,2,o),(2,3,-t)): f=(a,c,c+4,a+4); F.append(f if (v[c]-v[a]).cross(v[c+4]-v[a]).dot(n)>0 else f[::-1])
    b.add(m,v,F,smooth=False)
def lattice(q00,q10,q11,q01,nu,nv,y,t=.018): # tan struts over a dark sheet, between four (u,z) corners
    L=lambda i,j:(V((*q00,0))*(1-i)*(1-j)+V((*q10,0))*i*(1-j)+V((*q11,0))*i*j+V((*q01,0))*(1-i)*j)
    f=lambda i,j,o=0:P(L(i,j).x,L(i,j).y,y+o)
    for i in range(nu):
        for j in range(nv):
            a,c,d,e=f(i/nu,j/nv),f((i+1)/nu,j/nv),f((i+1)/nu,(j+1)/nv),f(i/nu,(j+1)/nv); m=(a+c+d+e)/4
            for p,q in((a,d),(c,e)): strip(p,q,t,t)
            for p,q in(((a+c)/2,(c+d)/2),((c+d)/2,(d+e)/2),((d+e)/2,(e+a)/2),((e+a)/2,(a+c)/2)): strip(p,q,t*.7,t*.7)
    for p,q in((f(0,0),f(1,0)),(f(1,0),f(1,1)),(f(1,1),f(0,1)),(f(0,1),f(0,0))): beam('matte',p,q,t*2.6,t*2.4)

def lines(L): return [P(*p) if len(p)==3 else V(p) for p in L]
def plate(m,pts,y,n=FY,uv=None): face(m,[P(u,z,y) for u,z in pts],uv,n)
def inside(p,Q):
    r=False
    for i in range(len(Q)):
        a,c=Q[i],Q[i-1]
        if (a[1]>p[1])!=(c[1]>p[1]) and p[0]<(c[0]-a[0])*(p[1]-a[1])/(c[1]-a[1])+a[0]: r=not r
    return r
def edge(pts,y,m='matte',w=.04,d=.03):
    for i in range(len(pts)): beam(m,P(*pts[i],y),P(*pts[(i+1)%len(pts)],y),w,d)
def relief(Q,y,sg=1,c=.20,t=(.62,.45,.50)): # copper plate cut and folded into small pyramids
    b.tint=t; 
    for q in Q[1]: plate('gold',q,y,FY*sg)
    b.tint=tuple(k*1.2 for k in t); edge(Q[0],y+.012*sg,'gold',.05,.025)
    us=[p[0] for p in Q[0]]; zs=[p[1] for p in Q[0]]; u=min(us)+c/2
    while u<max(us):
        z=min(zs)+c/2
        while z<max(zs):
            if all(inside((u+a*c*.42,z+e*c*.42),Q[0]) for a in(-1,1) for e in(-1,1)):
                r=c*.68; T=P(u,z,y+.06*sg)
                for k in range(4):
                    a=pi/2*k+pi/4; p,q=P(u+r*math.cos(a),z+r*math.sin(a),y+.006*sg),P(u+r*math.cos(a+pi/2),z+r*math.sin(a+pi/2),y+.006*sg); h=(1.35,.75,.5,1.0)[k]; b.tint=tuple(x*h for x in t); face('gold',[p,q,T],None,FY*sg)
            z+=c
        u+=c
    b.tint=(1,1,1)
def slots(Q,y,sg=1): # black plate with rows of slots
    b.tint=(.05,.047,.045); plate('matte',Q,y,FY*sg); b.tint=(.012,.012,.012); z=min(p[1] for p in Q)+.09
    while z<max(p[1] for p in Q)-.03:
        X=[]
        for i in range(len(Q)):
            a,c=Q[i],Q[i-1]
            if (a[1]>z)!=(c[1]>z): X.append(a[0]+(c[0]-a[0])*(z-a[1])/(c[1]-a[1]))
        X.sort()
        for i in range(0,len(X)-1,2):
            if X[i+1]-X[i]>.18: beam('dark',P(X[i]+.07,z,y+.006*sg),P(X[i+1]-.07,z,y+.006*sg),.022,.008)
        z+=.115
    b.tint=(1,1,1)
# ---- the crowd side: a stepped LED stripe that drops to a deep V almost at the ground, held out in front of the deck
YS=2.80; T=[(7.90,3.55),(3.70,3.55),(2.95,2.80),(1.88,2.80),(0,.95)]; B_=[(7.50,3.20),(3.84,3.20),(3.10,2.46),(2.03,2.46),(0,.43)]
for s in(-1,1):
    slab([(s*u,z) for u,z in T],[(s*u,z) for u,z in B_],YS,.14,edge=.045)
    b.tint=DK
    for u,z in((7.2,3.3),(5.6,3.3),(4.2,3.3),(2.5,2.6)): beam('steel',P(s*u,z,YS-.12),P(s*u,z-.75,1.62),.07,.07); beam('steel',P(s*u,z,YS-.12),P(s*u,z,1.62),.07,.07)
    beam('steel',P(s*.5,1.25,YS-.12),P(s*.5,1.25,1.62),.07,.07)
b.tint=(.72,.68,.66); H=(0,1.90); yf=YS-.10 # sunburst inside the V
beam('gold',P(-1.9,2.76,yf),P(1.9,2.76,yf),.035,.035)
for i in range(32):
    a=2*pi*i/32+.05; dx,dz=math.cos(a),math.sin(a); L=9
    if dz>.01: L=min(L,(2.76-H[1])/dz)
    q=(abs(dx)-dz); L=min(L,(H[1]-.95)/q) if q>.01 else L # stop at the inner edge of the V: z = .95 + |u|
    beam('gold',P(H[0]+dx*.10,H[1]+dz*.10,yf),P(H[0]+dx*L,H[1]+dz*L,yf),.026,.026)
b.lathe('gold',P(0,1.90,yf),FY,[(0,.14),(.03,.13),(.05,.05),(.05,0)],16)
def lamp(p,d=FY,r=.085): b.tint=(.05,.05,.05); b.lathe('dark',p,d,[(-.10,.05),(0,r*1.15),(.05,r*1.2),(.04,r)],14); b.tint=(1,1,1); b.lathe('glow',V(p)+V(d)*.04,d,[(0,r),(.012,r*.7),(.018,0)],14)
for u in(-4.45,0,4.45): lamp(P(u,2.55,2.62 if u else yf+.06))
# ---- body: lower lattice on the crowd side over a dark wall, a ledge at deck height; the far side has no photo and stays plain
YB=1.62
b.tint=(.022,.021,.021); plate('matte',[(-7.4,.16),(6.7,.16),(5.75,2.36),(-7.4,2.36)],YB-.14); plate('matte',[(-7.4,.30),(9.2,.30),(9.2,2.36),(-7.4,2.36)],-YB,-FY)
b.tint=(.40,.335,.26); lattice((-6.4,.18),(-.3,.18),(-.3,2.30),(-6.4,2.30),13,4,YB,.024); lattice((.3,.18),(6.75,.18),(5.75,2.30),(.3,2.30),12,4,YB,.024); beam('matte',P(-.3,.18,YB),P(.3,.18,YB),.05,.05)
b.tint=DK; b.box('steel',(-.9,1.60,2.40),(17.0,.34,.10)); b.tint=(.07,.066,.062); b.box('matte',(-.9,0,2.40),(17.0,3.2,.09)); b.tint=DK
b.box('dark',(-.9,0,1.55),(16.2,2.6,1.5))
for y in(-.62,.62): b.box('steel',(-.2,y,.82),(17.6,.18,.34))
for x in(-7.2,-4,0,4,7.2): b.box('steel',(x,0,.78),(.14,2.7,.2))
relief(([(-7.6,2.32),(-5.70,2.32),(-6.02,1.95),(-7.6,1.95)],[[(-7.6,2.32),(-5.70,2.32),(-6.02,1.95),(-7.6,1.95)]]),YB+.07)
# rooms under the two upper decks, set back behind the stripe, with lattice at their outer ends
for s,u1 in((-1,7.5),(1,8.6)):
    c=(4.2+u1)/2; b.tint=(.08,.075,.07); b.box('matte',(-s*c,0,4.17),(u1-4.2,3.7,.10))
    b.tint=(.36,.30,.23); e=6.9 if s<0 else 7.1; lattice((s*4.95,2.48),(s*e,2.48),(s*e,3.45),(s*4.95,3.45),4,2,1.30,.016)
    slab([(s*(7.55 if s<0 else 8.45),4.22),(s*4.0,4.22)],[(s*(7.55 if s<0 else 7.75),3.52),(s*4.0,3.52)],1.92,.12)
    b.tint=(.16,.155,.15); a=V((-s*.25,.2,1)).normalized(); b.box('matte',P(s*5.65,2.95,2.25),(.36,.34,.95),Matrix((V((1,0,0)),a.cross(V((1,0,0))).normalized(),a)).transposed(),.03) # slanted grey side speaker
    b.tint=DK
    for u in(4.35,u1-.2):
        for y in(-1.45,1.3): beam('steel',P(s*u,2.4,y),P(s*u,4.2,y),.09,.09)
# ---- the far side, from a sunset photo: open under the upper decks, star panels cut out of steel at the ends
def clipseg(p,q,Q): # the parts of a line that lie inside a polygon
    T=[0,1]
    for i in range(len(Q)):
        a,c=Q[i],Q[i-1]; d=(q[0]-p[0],q[1]-p[1]); e=(c[0]-a[0],c[1]-a[1]); k=d[0]*e[1]-d[1]*e[0]
        if abs(k)>1e-9:
            t=((a[0]-p[0])*e[1]-(a[1]-p[1])*e[0])/k; w=((a[0]-p[0])*d[1]-(a[1]-p[1])*d[0])/k
            if 0<t<1 and -1e-6<=w<=1+1e-6: T.append(t)
    T=sorted(T); L=lambda t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
    return [(L(a),L(c)) for a,c in zip(T,T[1:]) if c-a>.02 and inside(L((a+c)/2),Q)]
STP=(.86,.80,.71)
def starpanel(Q,y,c=.40,u0=0,z0=0,w=.024,back=None): # squares with their diagonals and both middle lines: an eight-point star in every square
    us=[p[0] for p in Q]; zs=[p[1] for p in Q]; b.tint=STP; i0,i1=math.floor((min(us)-u0)/c),math.ceil((max(us)-u0)/c); j0,j1=math.floor((min(zs)-z0)/c),math.ceil((max(zs)-z0)/c); G=[]
    for i in range(2*i0,2*i1+1): u=u0+i*c/2; G.append(((u,min(zs)),(u,max(zs)),w))
    for j in range(2*j0,2*j1+1): z=z0+j*c/2; G.append(((min(us),z),(max(us),z),w))
    for i in range(i0,i1):
        for j in range(j0,j1): u,z=u0+i*c,z0+j*c; G+=[((u,z),(u+c,z+c),w),((u+c,z),(u,z+c),w)]
    for p,q,w_ in G:
        for a,e in clipseg(p,q,Q):
            A,E_=P(*a,y),P(*e,y); t=FY.cross((E_-A).normalized())*w_/2; face('matte',[A-t,E_-t,E_+t,A+t],None,-FY); face('matte',[A-t+FY*.006,E_-t+FY*.006,E_+t+FY*.006,A+t+FY*.006],None,FY)
    edge(Q,y+.004,'matte',.055,.035)
    if back is not None: b.tint=(.035,.033,.032); plate('matte',Q,y+back,-FY); plate('matte',Q,y+back+.006,FY)
YP=-1.64
for s in(-1,1):
    e=6.45 if s>0 else 5.75; tip,low=(8.50,7.66) if s>0 else (7.98,7.50)
    starpanel([(s*e,4.10),(s*tip,4.10 if s>0 else 4.05),(s*low,3.36),(s*e,3.36)],YP,.37,s*e,3.36,back=.10)
    if s>0: starpanel([(e,4.46),(7.05,4.46),(7.05,4.10),(e,4.10)],YP,.36,e,4.10,back=.10)
    m=6.52 if s>0 else 7.16; lo=7.30 if s>0 else 7.55
    starpanel([(s*4.42,3.26),(s*m,3.26),(s*lo,2.44),(s*5.22,2.44)],YP-.02,.41,s*4.42,2.44,back=.12)
    starpanel([(s*4.05,3.22),(s*4.36,3.22),(s*5.12,2.44),(s*4.92,2.10),(s*4.10,2.44)],YP,.62,s*4.12,2.14)
    b.tint=(.055,.052,.05); c=(3.2+7.5)/2; b.box('matte',(-s*c,YP+.10,4.36),(4.3,.12,.44)); b.box('matte',(-s*c,YP+.55,4.17),(4.3,1.0,.08)) # edge beam of the upper deck
    b.tint=(.20,.19,.175); g=5.85 if s>0 else 7.45; b.box('matte',(-s*(4.55+g)/2,YP-.02,1.80),(g-4.55,.05,.16)); starpanel([(s*4.6,1.70),(s*(g-.1),1.70),(s*(g-.1),.95),(s*4.6,.95)],YP-.02,.40,s*4.6,.90)
    b.tint=DK; b.box('dark',(-s*6.34,.75,3.28),(1.15,1.2,1.70),bev=.02) # the foot of the speaker column goes down through the room
for u in(-7.1,7.1): b.tint=(.045,.045,.05); b.box('dark',P(u,3.67,2.62),(.34,.34,.18),bev=.015); b.tint=(1,1,1) # laser units at the two ends (light sources in photos 06, 16, 27 and in a private night video)
# ---- DJ booth
b.tint=(.06,.057,.055); b.box('matte',(0,.85,2.86),(6.0,3.5,.09)); b.box('dark',(0,1.0,2.63),(5.8,3.0,.40))
slab([(-2.60,3.34),(2.60,3.34)],[(-2.33,3.09),(2.33,3.09)],3.20,.16); b.tint=(.05,.05,.055); b.box('dark',(0,2.70,3.40),(4.9,.75,.08)); b.box('dark',(0,2.55,3.12),(4.7,.5,.5)); b.tint=(.35,.35,.36); b.tube('steel',[P(-2.5,3.50,3.12),P(2.5,3.50,3.12)],.022,8); b.tint=DK
for u in(-2.4,-.8,.8,2.4): beam('steel',P(u,3.34,3.10),P(u,3.50,3.12),.03,.03)
for s in(-1,1): b.tint=(.11,.10,.095); b.box('matte',P(s*2.05,2.92,2.75),(.8,.5,.36),bev=.02)
b.tint=(1,1,1)
for i,u in enumerate((-.95,-.42,.42,.95)): b.box('dark',P(u,3.49,2.70),(.46,.48,.10),bev=.012); b.lathe('chrome',P(u,3.545,2.66),Z_,[(0,.15),(.014,.15),(.016,0)],24); b.box('glow',P(u,3.543,2.90),(.16,.04,.01),bev=.002)
b.box('dark',P(0,3.49,2.70),(.34,.46,.12),bev=.012)
for s in(-1,1):
    for k in range(2): # DJ monitors: two wide cabinets a side
        b.tint=(.06,.058,.056); R_=Matrix.Rotation(s*.35,3,'Z'); c=P(s*2.65,3.78+k*.43,1.35); b.box('matte',c,(1.25,.70,.41),R_,.02); b.tint=(.13,.125,.12); b.box('dark',c+R_@V((0,.356,0)),(1.15,.012,.33),R_,.0)
        for q in(-1,1): b.box('steel',c+R_@V((q*.632,.1,0)),(.02,.16,.10),R_,.004)
    mover(P(s*1.95,3.42,3.02),(-s*.2,.9,.5),.55)
b.tint=(1,1,1)
# ---- tower: two LED planks splaying into an A, and right behind them two box trusses with bulbs (a photo from behind, and photo 19)
YT=-1.0; YK=YT-.80; STL=(.33,.345,.365); BY=-FY

def rib(p,r,w=.05,y=YK,d=.022): beam('matte',P(p[0],p[1],y),P(r[0],r[1],y),w,d,(0,-1,0))
def web(q00,q10,q11,q01,y=YK): # one cut-out module between four corners: solid border, crossed ribs, a small diamond of ribs in the middle
    L=lambda i,j:tuple((q00[k]*(1-i)+q10[k]*i)*(1-j)+(q01[k]*(1-i)+q11[k]*i)*j for k in(0,1)); b.tint=STL; I=[L(.17,.07),L(.83,.07),L(.83,.93),L(.17,.93)]; O=[q00,q10,q11,q01]
    b.tint=(.25,.25,.25); face('dark',[P(*c,y+.010) for c in O],None,BY); b.tint=STL
    for k in range(4): face('matte',[P(*O[k],y),P(*O[(k+1)%4],y),P(*I[(k+1)%4],y),P(*I[k],y)],None,BY)
    for a,c in((0,2),(1,3)): rib(I[a],I[c],.026,y)
    m=[L(.5,.07),L(.83,.5),L(.5,.93),L(.17,.5)]
    for k in range(4): rib(m[k],m[(k+1)%4],.022,y)
    rib(m[1],m[3],.024,y); rib(m[0],m[2],.018,y)
def bulb(p,d): # frosted bulb on a short holder
    p=V(p); d=V(d).normalized(); b.tint=(.07,.07,.075); b.lathe('dark',p,d,[(0,.02),(.05,.022),(.055,.032),(.075,.032)],8); b.tint=(1,1,1); b.lathe('glow',p+d*.075,d,[(0,.026),(.03,.040),(.06,.036),(.085,.0)],8)
def backpost(s):
    To=[(s*.62,11.70),(s*.92,10.60),(s*.92,6.72),(s*3.95,3.64)]; Ti=[(s*.50,11.70),(s*.50,10.60),(s*.50,6.16),(s*3.95,2.60)]; mix=lambda p,q,t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
    for k,n in((0,2),(1,8),(2,9)):
        for i in range(n):
            a,c=i/n+.004,(i+1)/n-.004; web(mix(Ti[k],Ti[k+1],a),mix(To[k],To[k+1],a),mix(To[k],To[k+1],c),mix(Ti[k],Ti[k+1],c))
            for L in(To,Ti): # the sides of the box: crossed bars you can see through
                p,q=mix(L[k],L[k+1],i/n),mix(L[k],L[k+1],(i+1)/n); b.tint=(.10,.10,.105); beam('steel',P(*p,YK),P(*q,YT-.27),.026,.02,(1,0,0)); beam('steel',P(*p,YT-.27),P(*q,YK),.026,.02,(1,0,0)); beam('steel',P(*p,YK),P(*p,YT-.27),.03,.03,(1,0,0))
    b.tint=(.10,.10,.105)
    for L in(To,Ti):
        for k in range(3): beam('steel',P(*L[k],YT-.27),P(*L[k+1],YT-.27),.05,.05); beam('steel',P(*L[k],YK+.03),P(*L[k+1],YK+.03),.05,.05)
    for i in range(13):
        z=11.62-i*.35; x=.92 if z<10.6 else .62+.30*(11.7-z)/1.1; (z<8 or z>9.3) and bulb(P(s*x,z,YK+.05),(-s,0,0)); (z>10.0 or z<7.1) and bulb(P(s*.50,z-.12,YK+.05),(s,0,0))
    n_=V((-s,0,1)).normalized()
    for i in range(9): p=mix(To[2],To[3],(i+.5)/9.2); bulb(P(p[0],p[1],YK+.05),n_)
    for i in range(4): p=mix(Ti[2],Ti[3],.56+i*.115); bulb(P(p[0],p[1],YK+.05),-n_)
for s in(-1,1):
    slab([(s*.62,11.70),(s*.92,10.60),(s*.92,6.72),(s*4.70,2.90)],[(s*.50,11.70),(s*.50,10.60),(s*.50,6.16),(s*3.76,2.90)],YT,.22)
    backpost(s)
    slab([(s*.92,7.57),(s*1.80,7.57)],[(s*.92,7.20),(s*1.80,7.20)],YT-.02,.16); slab([(s*1.90,5.70),(s*3.86,5.70)],[(s*2.28,5.32),(s*3.50,5.32)],YT-.35,.10); slab([(s*3.0,4.66),(s*4.10,4.66)],[(s*3.3,4.32),(s*4.10,4.32)],YT-.35,.10)
    diamond(s*2.43,7.36,.87,YT+.02)
    mover(P(s*2.45,8.20,YT-.12),(0,.35,.9),1.2); mover(P(s*3.24,7.33,YT-.12),(-s*(.42 if s<0 else 0),.25,.95),1.1,(-s,0,0)); mover(P(s*2.43,6.55,YT-.12),((.35 if s>0 else 0),.25,-.93),1.15,(0,0,-1))
diamond(0,12.15,.87,YT+.04); mover(P(0,12.98,YT-.12),(0,.15,1),1.25)
for s in(-1,1): mover(P(s*.84,12.05,YT-.12),(-s*.72,.15,.70),1.1,(-s,0,0))
# the big diamond: a plain square on its corner with a cut-out border, widened in the four corners, and one long lamp bar per edge
U0,Z0,HD,yb=0,8.62,1.46,YT+.12; Rz=lambda a,c:(U0+(a-c)*.7071,Z0+(a+c)*.7071); h=HD*.7071*1.4142*.7071*1.0; h=HD*.7071
def q4(f):
    for q in range(4):
        def r(a,c,q=q):
            for _ in range(q): a,c=-c,a
            return Rz(a,c)
        f(r)
IN=[]
def _in(r):
    for a,c in((h*.86,h*.50),(h*.66,h*.50),(h*.66,h*.66),(h*.50,h*.66),(h*.50,h*.86)): IN.append(r(a,c))
q4(_in); OU=[]; q4(lambda r:OU.append(r(h,h)))
b.tint=(1,1,1)
for i in range(20): q=[(U0,Z0),IN[i],IN[(i+1)%20]]; face('mled',[P(*p,yb) for p in q],[p for p in q])
b.tint=(.035,.03,.026); plate('dark',OU,yb-.012); b.tint=DK
for i in range(4): p,q=OU[i],OU[(i+1)%4]; face('matte',[P(*p,yb+.03),P(*q,yb+.03),P(*q,yb-.22),P(*p,yb-.22)],None,P((p[0]+q[0])/2-U0,(p[1]+q[1])/2-Z0,0))
plate('matte',OU,yb-.22,-FY)
TB=(.86,.78,.76); b.tint=TB; edge(OU,yb+.02,'gold',.045,.03); edge(IN,yb+.02,'gold',.03,.03)
def _fr(r):
    n=11
    for i in range(n):
        a0,a1=-h*.94+1.88*h*i/n,-h*.94+1.88*h*(i+1)/n
        for p,q in(((h*.97,a0),(h*.88,a1)),((h*.88,a0),(h*.97,a1))): beam('gold',P(*r(*p),yb+.014),P(*r(*q),yb+.014),.017,.02)
        beam('gold',P(*r(h*.88,a0),yb+.014),P(*r(h*.97,a0),yb+.014),.015,.02)
    for a,c in(((.86,.52),(.68,.66)),((.86,.66),(.68,.52)),((.66,.68),(.52,.86)),((.66,.86),(.52,.68)),((.86,.86),(.68,.68))): beam('gold',P(*r(h*a[0],h*a[1]),yb+.014),P(*r(h*c[0],h*c[1]),yb+.014),.022,.02)
    p,q=P(*r(h+.075,-h*.90),yb-.02),P(*r(h+.075,h*.90),yb-.02); b.tint=(.05,.05,.05); beam('dark',p,q,.11,.12); b.tint=(1,1,1); n=22
    for i in range(n): b.lathe('neo',p.lerp(q,(i+.5)/n)+FY*.06,FY,[(0,.043),(.014,.034),(.02,0)],6)
    b.tint=TB
q4(_fr)
for i in range(8): a=pi*i/4; l=.30 if i%2==0 else .14; beam('gold',P(U0,Z0,yb+.012),P(U0+math.cos(a)*l,Z0+math.sin(a)*l,yb+.012),.018,.02)
b.tint=(.02,.02,.02); b.lathe('dark',P(U0,Z0,yb+.02),FY,[(0,.055),(.02,.05),(.0,.04),(.0,0)],14); b.tint=(1,1,1)
slab([(-.12,10.86),(0,11.02),(.12,10.86)],[(-.12,10.50),(0,10.36),(.12,10.50)],YT+.06,.06,edge=.035); b.tint=DK; b.tube('steel',[P(0,11.02,YT+.03),P(0,11.40,YT+.03)],.018,6); b.tube('steel',[P(0,10.36,YT+.03),P(0,10.05,YT+.03)],.008,5)
for u,z in((0,6.78),(0,7.03),(0,6.53),(-.25,6.78),(.25,6.78)): lamp(P(u,z,YT-.05),FY,.082)
b.tint=DK; beam('steel',P(0,7.3,YT-.15),P(0,6.3,YT-.15),.05,.05); beam('steel',P(-.5,6.78,YT-.15),P(.5,6.78,YT-.15),.05,.05)
# A-frame screen with its cut-out border and lamp bars
b.tint=(1,1,1); ys=YT+.10; W_=(1.95,4.30); lo=(.80,3.15); A0=(0,6.22)
S_=[A0,W_,lo,(-lo[0],lo[1]),(-W_[0],W_[1])]; b.tint=(1,1,1)
for i in range(1,4): q=[S_[0],S_[i],S_[i+1]]; face('mled',[P(*p,ys) for p in q],[p for p in q])
b.tint=DK; plate('matte',S_,ys-.13,-FY)
for s in(-1,1):
    fret((0,6.24),(s*(W_[0]+.03),W_[1]),ys+.03,.20); fret((s*(W_[0]+.03),W_[1]),(s*lo[0],lo[1]),ys+.03,.18)
    p,r=(s*.10,6.36),(s*(W_[0]+.07),4.42); b.tint=(.05,.05,.05); beam('dark',P(*p,ys+.06),P(*r,ys+.06),.10,.10); b.tint=(1,1,1); a,c=P(*p,ys+.115),P(*r,ys+.115); n=20
    for i in range(n): b.lathe('neo',a.lerp(c,(i+.5)/n),FY,[(0,.043),(.014,.034),(.02,0)],6)
# the tower from behind: cut-out steel triangle behind the screen, cross bars, box, cables
b.tint=(.4,.4,.4); plate('dark',S_,YT-.28,BY)
for s in(-1,1):
    b.tint=STL; yk=YT-.31; rib((0,6.18),(s*1.93,4.28),.20,yk); rib((s*1.93,4.32),(s*.80,3.17),.10,yk)
for i in range(16): # big thin star on the back of the screen
    a=pi*i/8; l=(1.55,.62,1.0,.62)[i%4]; d,t=V((-math.cos(a),0,math.sin(a))),V((math.sin(a),0,math.cos(a))); c=P(0,4.50,yk-.012-.002*(i%4)); b.tint=(.62,.64,.67); face('matte',[c-t*.028,c+d*l-t*.006,c+d*l+t*.006,c+t*.028],None,BY)
for z,w,h_ in((11.74,.52,.07),(9.50,.52,.06),(7.75,.54,.17)): b.tint=(.34,.37,.41); b.box('steel',P(0,z,YK+.05),(2*w,.10,h_),bev=.012)
b.tint=(.17,.20,.23); b.box('steel',P(-.18,9.20,YT-.48),(.52,.30,.36),bev=.02); b.box('dark',P(-.18,9.20,YT-.635),(.42,.012,.26),bev=.004); b.box('steel',P(.02,10.9,YT-.45),(.38,.08,.12),bev=.01)
b.tint=(.30,.33,.37)
for i in range(16): # loose cables
    z=(11.0,9.5,7.7,6.8)[i%4]+rr(-.1,.1); u=rr(-.34,.34); y0=YK+.10; q=[(u,z,y0),(u+rr(-.2,.2),z+rr(.0,.18),y0-.06-rr(0,.08)),(u+rr(-.28,.28),z-rr(.15,.40),y0-.03),(rr(-.42,.42),z-rr(.35,.75),y0)]; b.tube('black',[P(*c_) for c_ in cat(q,4)],.009,4,cap=False)
b.tint=(1,1,1)
# white flower star over the booth: six long petals and six short ones
c=P(0,4.68,.56); b.tint=(1.1,1.08,1.02)
for i in range(12):
    a=pi*i/6+pi/2; d=V((math.cos(a),0,math.sin(a))); t=V((-d.z,0,d.x)); L=.78 if i%2==0 else .50; w=.16 if i%2==0 else .13; bow=.10 if i%2==0 else -.04
    for q in(-1,1): b.tube('cloth',[c+d*L*k+t*q*w*math.sin(pi*k**.8)+FY*(bow*math.sin(pi*k)+.03*q) for k in np.linspace(0,1,10)],.024,5)
    b.tube('cloth',[c+d*L*k+FY*(-.05*math.sin(pi*k)) for k in(0,.3,.6)],.010,4)
    if i%2==0: b.lathe('cloth',c+d*(L+.03),FY,[(-.04,0),(-.02,.045),(.02,.045),(.04,0)],8)
b.tint=DK; b.tube('steel',[c-FY*.05,P(0,4.4,.45),P(0,2.9,.45)],.022,6); b.tint=(1,1,1); b.lathe('neo',c+FY*.02,FY,[(0,.05),(.03,.035),(.04,0)],12)
for s in(-1,1): # strings of felt balls, colours from photo 19
    for i,cl in enumerate(((.015,.035,.09),(.02,.06,.12),(.02,.12,.12),(.80,.55,.05),(.75,.27,.03),(.55,.03,.03),(.10,.03,.17),(.03,.03,.04))): b.tint=cl; r=.075; b.lathe('cloth',P(s*1.50,8.62-i*.185,YT+.16),Z_,[(-r,0),(-r*.7,r*.72),(0,r),(r*.7,r*.72),(r,0)],12)
b.tint=(1,1,1)
# ---- speaker columns: ten cabinets, straight at the top, curling back at the bottom, hung in front of a mast on the upper deck
for s in(-1,1):
    X=s*6.34; z=7.65; y=2.80; an=0
    for k in range(10):
        an=max(0,k-3)*.035; hh=.402; c0=V((0,-math.sin(an),-math.cos(an))); m_=P(X,z,y)+c0*hh/2; R_=Matrix.Rotation(-an,3,'X'); n_=R_@FY
        b.tint=(.15,.14,.125); b.box('matte',m_-n_*.36,(1.20,.72,hh-.012),R_,.018); b.tint=(.20,.185,.165); b.box('matte',m_+n_*.004,(1.14,.012,hh-.05),R_,0)
        for q in(-1,1): b.tint=(.15,.14,.13); b.box('steel',m_-n_*.40+V((q*.606,0,0)),(.02,.34,.13),R_,.004); b.tint=(.02,.02,.02); b.box('dark',m_-n_*.30+V((q*.612,0,0)),(.02,.10,.09),R_,0)
        z+=c0.z*hh; y+=c0.y*hh
    b.tint=DK; b.box('steel',P(X,7.74,2.30),(1.2,1.1,.12)); M_=P(X-s*0,0,1.38)
    b.box('steel',P(X,6.1,1.38),(.30,.26,3.9),bev=.01); b.box('steel',P(X,7.95,1.75),(.62,.9,.30),bev=.02); beam('steel',P(X,5.2,1.38),P(X,5.2,2.0),.10,.10); beam('steel',P(X,7.0,1.38),P(X,7.6,2.0),.08,.08)
    beam('steel',P(X-.80,7.42,1.42),P(X+.80,7.42,1.42),.09,.09); b.tube('black',[P(*c_) for c_ in cat([(X-.2,7.3,1.15),(X-.32,6.2,1.10),(X-.22,5.2,1.14),(X-.3,4.25,1.12)],4)],.022,5,cap=False)
    [(b.box('dark',P(X+q*.68,7.42,1.42),(.10,.22,.34),bev=.02),mover(P(X+q*.80,7.42,1.42),(0,.22,.97),1.2,(-q,0,0))) for q in(-1,1)]; mover(P(X+.10,8.15,1.75),(s*.62,.25,.75),1.25)
    b.tint=(.30,.30,.31); b.tube('steel',[P(X-.02,8.0,1.45),P(X-.02,9.42,1.45)],.024,8); b.lathe('steel',P(X-.02,9.32,1.45),Z_,[(-.02,.024),(0,.06),(.15,.06),(.16,.13),(.19,.13),(.20,.05),(.17,.04)],14); empty(f'fire_{0 if s<0 else 1}',P(X-.02,9.60,1.45)); b.tint=(1,1,1)
    b.tint=DK; b.tube('steel',[P(s*u,z,-1.60) for u,z in((3.05,4.50),(3.93,5.42),(4.02,5.47),(5.30,5.47),(5.38,5.42),(5.38,5.32),(4.70,4.50))],.026,7); b.tint=(1,1,1) # bent rail
# ---- the head: a face with a brim, an eye, a mouth and a jaw close to the ground, corners measured from photos 19, 20 and 23.
# The far half is a mirror of it (the crest and brow are measured symmetric); the round grille is only on the photographed side
GOLDS=(1.0,.88,1.12,.80,1.02,.93); gi=[0]; ref=V((9.0,0,2.3))
def tri(*v,ref=ref,dk=1):
    v=[V(p) for p in v]; n=(v[1]-v[0]).cross(v[2]-v[0]); c=sum(v,V())/len(v); gi[0]+=1; k=GOLDS[gi[0]*7%6]*dk; b.tint=(k,k*.97,k*.93); f=tuple(range(len(v))); b.add('gold',v,[f if n.dot(c-ref)>0 else f[::-1]],smooth=False)
def seam(*v):
    b.tint=(.06,.05,.045); v=[V(p) for p in v]
    for p,q in zip(v,v[1:]+v[:1]): b.tube('steel',[p,q],.011,4,cap=False)
def fac(*v,**k): tri(*v,**k); seam(*v)

GOLDS=(.88,.80,1.0,.74,.94,.84)
def fc(*v,m='gold',t=None):
    v=[V(p) for p in v]; n=(v[1]-v[0]).cross(v[2]-v[0]); c=sum(v,V())/len(v); f=tuple(range(len(v)))
    if t: b.tint=t
    else: gi[0]+=1; k=GOLDS[gi[0]*7%6]; b.tint=(k,k*.97,k*.93)
    return v,(f if n.dot(c-ref)>0 else f[::-1])
SE=set()
def F(*v,m='gold',t=None,n=None):
    v,f=fc(*v,m=m,t=t); 
    if n is not None and (v[1]-v[0]).cross(v[2]-v[0]).dot(V(n))*(1 if f[0]==0 else -1)<0: f=f[::-1]
    b.add(m,v,[f],smooth=False)
    if m!='gold': return
    b.tint=(.05,.042,.034)
    for p,q in zip(v,v[1:]+v[:1]):
        k=tuple(sorted((tuple(round(x,2) for x in p),tuple(round(x,2) for x in q))))
        if k not in SE: SE.add(k); b.tube('steel',[p,q],.010,4,cap=False)
for s in(1,-1):
    Q=lambda x,y,z:(x,y*s,z)
    t0=(12.59,0,3.85); t2=Q(12.18,.82,3.92); u0=(11.95,0,4.18); u1=Q(11.85,.75,4.16); u2=Q(11.32,1.16,4.09); e1=Q(11.10,1.41,3.68); top=Q(9.98,1.61,4.28); e2=Q(10.13,1.98,3.90); e3=Q(10.09,2.01,3.60)
    br=(11.33,0,3.12); br2=Q(10.72,1.06,3.23); y0=Q(11.03,.45,2.61); y1=Q(11.11,.55,1.94); y2=Q(10.08,1.69,3.06); ym=Q(10.69,1.11,2.78); k0=Q(9.89,1.92,3.36); k1=Q(9.52,1.92,2.81); n1=Q(10.66,1.23,2.41)
    dl=Q(10.07,1.95,2.22); dt=Q(8.89,2.08,3.43); dr=Q(7.65,2.05,2.25); db=Q(8.80,2.08,1.02); ear=Q(7.86,2.64,4.53); q1=Q(8.33,2.33,4.01); q2=Q(8.18,1.99,3.65); q3=Q(7.40,2.03,3.18); q4_=Q(7.95,2.44,4.27)
    c1=Q(10.58,.80,4.67); c1b=Q(10.61,.66,4.33); c2=Q(9.71,1.40,4.85); c3=Q(9.65,1.45,4.53); c4=Q(8.86,1.74,4.47); N=(11.60,0,1.50); mu=Q(11.29,.75,1.36); mt=(11.57,0,1.36); ml=Q(11.40,.80,.88); mb=(11.63,0,.89); ck=Q(10.74,1.35,1.70); lc=Q(10.31,1.75,.91)
    li=(11.80,0,.80); l1=Q(11.76,.17,.75); l2=Q(10.78,1.45,.84); l3=Q(10.28,1.85,.88); l4=Q(8.83,2.05,1.02); hm=(11.82,0,.22); h0=Q(11.79,.17,.22); h1=Q(11.22,.70,.20); h2=Q(10.91,1.35,.21); h3=Q(9.88,1.8,.20); h4=Q(9.62,1.9,.22); h5=Q(8.51,2.0,.24); h6=Q(8.14,2.05,.65); h7=Q(8.65,2.05,.78)
    f0=Q(10.30,1.88,1.64); f1=Q(9.81,2.05,1.95); f2=Q(9.31,2.05,1.52); f3=Q(9.89,1.88,1.21)
    for t in((t0,t2,u1),(t0,u1,u0),(t2,u2,u1),(t2,e1,u2),(u2,e1,e2),(u2,e2,top),(u1,u2,top),(u1,top,c1b),(e1,e3,e2),(e2,ear,top),(top,ear,c4),(c1b,top,c1),(c1,top,c3),(c1,c3,c2),(c2,c3,c4),(c3,top,c4)): F(*t)
    F(u0,u1,c1b,(10.61,0,4.33),n=(0,0,1)); F((10.61,0,4.33),c1b,c1,(10.58,0,4.67),n=(1,0,0)); F((10.58,0,4.67),c1,c2,(9.71,0,4.85),n=(0,0,1)); F((9.71,0,4.85),c2,c4,(8.86,0,4.50),n=(0,0,1)); F(c4,ear,q4_,(7.5,1.9*s,4.3),n=(0,0,1)); F((8.86,0,4.50),c4,(7.5,1.9*s,4.3),(7.5,0,4.3),n=(0,0,1))
    for t in((t0,br,t2),(t2,br,br2),(t2,br2,e1),(e1,br2,e3),(e3,br2,k0),(e3,k0,q1),(e2,e3,ear),(e3,q1,ear),(ear,q1,q4_)): F(*t,n=(.2,.5*s,-1) if t[0]!=e2 and t[0]!=ear and t[1]!=q1 else (0,s,.2))
    for t in((q1,k0,q2),(q4_,q1,q2),(q4_,q2,q3),(br,y0,br2),(br2,y0,ym),(br2,ym,y2),(br2,y2,k0),(br,y1,y0),(br,N,y1),(y2,n1,dl),(y2,dl,k1),(y2,k1,k0),(n1,ck,dl),(y1,ck,n1),(k0,k1,dt),(k1,dl,dt),(k0,dt,q2),(q2,dt,dr),(q2,dr,q3),(N,mu,y1),(N,mt,mu),(y1,mu,ck),(mu,ml,ck),(ck,ml,lc),(ck,lc,f3,f0),(ck,f0,f1,dl),(lc,l3,l4,f2,f3),(f2,l4,db),(dl,f1,f2,db),(l1,h0,h1),(l1,h1,l2),(l2,h1,h2),(l2,h2,h3),(l2,h3,l3),(l3,h3,l4),(l4,h3,h4),(l4,h4,h5,h7),(h7,h5,h6),(li,hm,h0,l1),(l4,h7,db)): F(*t)
    F(li,l1,l2,ml,mb,n=(0,0,1)); F(l2,l3,lc,ml,n=(0,0,1)); 
    # raised cheek plate, eye and mouth
    r_=lambda p,o:Q(p[0]+.02,abs(p[1])+o,p[2]); G=[r_(p,.09) for p in(f0,f1,f2,f3)]; F(*G)
    for a,c,d,e in((f0,f1,G[1],G[0]),(f1,f2,G[2],G[1]),(f2,f3,G[3],G[2]),(f3,f0,G[0],G[3])): F(a,c,d,e)
    F(y0,ym,y2,n1,y1,m='matte',t=(.105,.105,.10)); F(mt,mu,ml,mb,m='matte',t=(.06,.06,.058)); 
    # ear plate: a thick square on its corner
    o=.12; D_=[r_(p,o) for p in(dt,dl,db,dr)]; F(*D_); 
    for a,c,d,e in((dt,dl,D_[1],D_[0]),(dl,db,D_[2],D_[1]),(db,dr,D_[3],D_[2]),(dr,dt,D_[0],D_[3])): F(a,c,d,e)
    if s>0:
        gc=V((8.85,2.08+o,2.24)); Rg=.63; pts=[gc+V((Rg*math.cos(2*pi*i/40),.012,Rg*math.sin(2*pi*i/40))) for i in range(40)]; b.tint=(.05,.04,.03); b.add('dark',pts,[tuple(reversed(range(40)))],smooth=False); b.tint=(.40,.36,.32); b.tube('gold',[p+FY*.012 for p in pts],.014,5,closed=True)
        a1=V((-1,0,1)).normalized(); a2=V((1,0,1)).normalized()
        for i in range(-4,5):
            d_=i*.132; h_=math.sqrt(max(0,Rg*Rg-d_*d_))*.985; c0=gc+a2*d_+FY*.05; w=.105; b.tint=(1,1,1); b.box('gold',c0-FY*.012,(2*h_,.082,.035),Matrix((a1,a2,FY)).transposed() if a1.cross(a2).dot(FY)>0 else Matrix((a1,-a2,FY)).transposed(),.008)
    # the cheek wing sweeping back below the ear
    w0=Q(7.58,2.05,2.18); w1=Q(8.11,2.05,.66); w2=Q(7.69,2.05,.28); w3=Q(7.37,2.12,.25); w4=Q(6.53,2.12,1.22); w5=Q(6.13,2.22,.95); w6=Q(6.63,2.22,.28)
    for t in((dr,db,h7,h6,w1,w0),(w0,w1,w2),(w0,w2,w4),(w4,w2,w3),(w4,w3,w6,w5)): F(*t,n=(0,s,0))
    b.tint=(.03,.027,.024)
    for t in((w0,w1,w2,w4),(w4,w3,w6,w5)): b.add('dark',[V(p)-V((0,.03*s,0)) for p in t],[(0,1,2,3),(3,2,1,0)],smooth=False)
b.tint=(.02,.018,.017); b.box('dark',(8.65,0,2.2),(2.3,3.4,2.6)); b.box('dark',(10.0,0,1.9),(1.0,1.6,2.2)); b.box('dark',(9.2,0,4.1),(2.2,2.2,.5)); b.box('dark',(9.2,0,.36),(2.4,2.2,.2))
for s in(-1,1): empty('head_'+('L' if s>0 else 'R'),(11.75,s*.40,1.12))
# ---- the tail: on each side one plate leans out upwards and one downwards from a pinched waist (photos 19, 20). Copper relief stripe, black slotted plates
UP=[(8.50,4.22),(10.92,4.26),(9.15,2.25),(6.95,2.25),(7.55,2.86),(7.62,3.40)]; UC=[(9.20,4.13),(10.12,4.13),(8.80,2.43),(7.32,2.43),(7.64,2.78),(8.19,2.78)]
LP=[(5.65,2.17),(9.05,2.17),(10.98,.15),(7.35,.12)]; LC=[(5.68,2.15),(8.52,2.16),(10.35,.13),(8.42,.13),(7.00,1.68),(6.10,1.68)]
for s in(1,-1):
    y=1.70*s; o=.02*s
    slots(UP,y,s); slots(LP,y-.02*s,s)
    if s>0: relief((UC,[[UC[0],UC[1],UC[2],UC[5]],[UC[2],UC[3],UC[4],UC[5]]]),y+o,s); relief((LC,[[LC[0],LC[1],LC[4],LC[5]],[LC[1],LC[2],LC[3],LC[4]]]),y+o-.02*s,s); b.tint=DK; beam('matte',P(7.68,1.07,y+o),P(9.48,1.07,y+o),.02,.02)
    b.tint=(.045,.042,.04); 
    for q in(UP,LP):
        plate('matte',q,y-.10*s,-FY*s)
        for i in range(len(q)): p,r=q[i],q[(i+1)%len(q)]; b.add('matte',[P(*p,y),P(*r,y),P(*r,y-.10*s),P(*p,y-.10*s)],[(0,1,2,3),(3,2,1,0)],smooth=False)
        edge(q,y,'steel',.05,.05)
# black flags on leaning poles, standing on the tail deck
for u,y,L in((8.75,.95,1.65),(9.75,.35,1.85)):
    p,q=P(u,4.22,y),P(u+L*.62,4.22+L*1.05,y); b.tint=DK; b.tube('steel',[p,q],.018,6); d=(q-p).normalized(); G_=[]
    for i in range(9): k=i/8; G_.append([q-d*(.06+1.45*j/4*(1-.80*k))+V((-(.74*k),.09*math.sin(k*7+j),-.95*k)) for j in range(5)])
    b.tint=(.022,.02,.02); b.grid('cloth',G_)
# ---- the tail end: a rosette with a twelve sided cone, petals and an LED disc, four long speakers, four lamp boxes, four small cones (photos 20, 21)
XT=-9.35; ZC=2.30; NX=V((-1,0,0)); G1=(.92,.88,.86); G2=(.74,.68,.64)
def E(a,c,o=0): return V((XT-o,a,ZC+c))
def ef(m,pts,o=0): v=[E(p[0],p[1],p[2] if len(p)>2 else o) for p in pts]; n=(v[1]-v[0]).cross(v[2]-v[0]); f=tuple(range(len(v))); b.add(m,v,[f if n.dot(NX)>0 else f[::-1]],smooth=False)
def eb(m,p,q,w,d,o): beam(m,E(*p,o),E(*q,o),w,d,(-1,0,0))
def dbl(m,v): # a thin plate: two faces a few millimetres apart
    n=(v[1]-v[0]).cross(v[2]-v[0]).normalized()*.004; f=tuple(range(len(v))); b.add(m,[p+n for p in v],[f],smooth=False); b.add(m,[p-n for p in v],[f[::-1]],smooth=False)
b.tint=(.03,.029,.028); ef('matte',[(-1.55,-.95),(-.9,-1.75),(.9,-1.75),(1.55,-.95),(1.55,1.1),(.9,1.85),(-.9,1.85),(-1.55,1.1)],-.02); b.box('dark',(XT+.30,0,ZC),(.5,3.0,3.3)); b.box('dark',(-8.9,0,3.2),(.8,3.0,1.8))
for s in(-1,1): # the frame above with its rail, and the bumper lamps
    b.tint=DK; beam('steel',E(s*1.35,1.6,-.1),E(s*1.35,2.0,-.1),.07,.07)
b.tint=(.30,.30,.30); beam('steel',E(-1.35,2.0,-.1),E(1.35,2.0,-.1),.09,.09); b.tint=DK; beam('steel',E(-1.35,1.7,-.1),E(1.35,1.7,-.1),.07,.07)
for y in(-1.15,1.15): b.tint=(1,1,1); b.box('red',E(y,-1.62,.02),(.03,.28,.09),bev=.006)
def wheelrib(c,r,o,m='gold'): # one spoked cut-out: hub and eight spokes
    b.lathe(m,E(*c,o),NX,[(0,r*.24),(.012,r*.24),(.012,0)],10)
def lat(Q0,hubs,o): # flat cut-out panel: border and spokes from each hub to its share of the border
    b.tint=G1; n=len(Q0)
    for i in range(n): eb('gold',Q0[i],Q0[(i+1)%n],.045,.022,o)
    for h_ in hubs:
        b.lathe('gold',E(*h_,o),NX,[(0,.055),(.014,.055),(.014,0)],10)
        for k in range(8):
            a=pi*k/4; d=(math.cos(a),math.sin(a)); t=1e9
            for i in range(n):
                p,q=Q0[i],Q0[(i+1)%n]; ex,ez=q[0]-p[0],q[1]-p[1]; D=d[0]*ez-d[1]*ex
                if abs(D)>1e-6:
                    u=((p[0]-h_[0])*ez-(p[1]-h_[1])*ex)/D; w=((p[0]-h_[0])*d[1]-(p[1]-h_[1])*d[0])/D
                    if u>0 and -.001<=w<=1.001: t=min(t,u)
            eb('gold',h_,(h_[0]+d[0]*min(t,.42),h_[1]+d[1]*min(t,.42)),.022,.018,o)
for a in(-1,1):
    for c in(-1,1):
        m_=lambda L:[(a*p,c*q) for p,q in L]
        lat(m_([(.13,.98),(.30,1.05),(.74,.52),(.74,.28),(.53,.28),(.13,.72)]),m_([(.56,.42),(.40,.62),(.25,.82)]),.03) # diagonal panel
        lat(m_([(.78,.24),(1.42,.28),(1.30,.52),(.78,.50)]),m_([(.92,.37),(1.14,.38)]),.04) # side panel
        b.tint=G2 # slotted fin above it
        for i in range(12): p=.80+i*.052; eb('gold',(a*p,c*.55),(a*(p+.10),c*.78),.026,.018,.05)
        eb('gold',(a*.78,c*.54),(a*1.40,c*.54),.03,.02,.05); eb('gold',(a*.86,c*.79),(a*1.50,c*.79),.03,.02,.05)
        # long speaker: a gold racetrack box with black mesh, set at 45 degrees
        cc=(a*.60,c*1.02); dx=V((0,-a*.7071*1.0,c*.7071)); sd=dx.cross(NX); C_=E(*cc,.10); L=.33; r=.215; pts=[]
        for i in range(24): t=2*pi*i/24; pts.append(C_+dx*((L if math.cos(t)>0 else -L)+r*math.cos(t))+sd*r*math.sin(t))
        for i in range(24): b.tint=G2; dbl('gold',[pts[i],pts[(i+1)%24],pts[(i+1)%24]+NX*.24,pts[i]+NX*.24])
        b.tint=G1; b.tube('gold',[p+NX*.24 for p in pts],.030,6,closed=True); b.tint=(.025,.025,.025); v=[p+NX*.22 for p in pts]; dbl('dark',v)
        # lamp box behind it: irregular six sided box with three round lamps
        O_=[(.72,1.30),(.95,1.62),(1.36,1.62),(1.48,1.45),(1.48,.98),(1.22,.92)]; O_=[(a*p,c*q) for p,q in O_]; b.tint=G2
        for i in range(6): p,q=O_[i],O_[(i+1)%6]; dbl('gold',[E(*p,-.02),E(*q,-.02),E(*q,.20),E(*p,.20)]); 
        b.tint=G1; [eb('gold',O_[i],O_[(i+1)%6],.05,.03,.20) for i in range(6)]; b.tint=(.02,.02,.02); ef('dark',O_,.17)
        for t,r in((-.28,.075),(0,.11),(.28,.075)): p=E(a*(1.16+t*.62),c*(1.28-t*.62),.19); b.tint=(.6,.5,.35); b.lathe('steel',p,NX,[(0,r*1.15),(.02,r*1.1),(.02,r)],14); b.tint=(1,1,1); b.lathe('glow',p+NX*.02,NX,[(0,r),(.015,r*.6),(.02,0)],14)
def cone(cy,cz,r0,r1,o0,o1,n,det=True): # drum of n slats with diamond cut-outs, dark posts between, petals and a disc in its mouth
    ang=[2*pi*(i+.5)/n for i in range(n)]; p0=[E(cy+r0*math.cos(a),cz+r0*math.sin(a),o0) for a in ang]; p1=[E(cy+r1*math.cos(a),cz+r1*math.sin(a),o1) for a in ang]
    for i in range(n):
        j=(i+1)%n; b.tint=G1 if i%2 else G2; q=[p0[i],p0[j],p1[j],p1[i]]; m_=sum(q,V())/4; out=(m_-E(cy,cz,(o0+o1)/2)); out.x=0; nn=(q[1]-q[0]).cross(q[2]-q[0]); f=(0,1,2,3); b.add('gold',q,[f if nn.dot(out)>0 else f[::-1]],smooth=False)
        out.normalize(); al=(p1[i]+p1[j]-p0[i]-p0[j])/2; tv=(q[1]-q[0]).normalized()
        if det:
            b.tint=(.02,.017,.015)
            for k,sc in((.28,.8),(.5,1.25),(.72,.8)): c=m_+al*(k-.5)+out*.012; w=(p0[j]-p0[i]).length*.13*sc; dbl('dark',[c-al*.085*sc,c+tv*w,c+al*.085*sc,c-tv*w])
        b.tint=(.035,.035,.037); b.tube('steel',[p0[i]+out*.0,p1[i]],r0*.055,6)
    for i in range(n): b.tint=(.035,.035,.037); beam('steel',p1[i],p1[(i+1)%n],r1*.17,.035,(-1,0,0))
    C_=E(cy,cz,o1-.03); b.tint=(.16,.16,.18); b.lathe('matte',E(cy,cz,o1-.12),NX,[(0,r1*.92),(.0,0)],24)
    for i in range(12): # petals, each a rounded flap overlapping the next
        a=2*pi*i/12; d=V((0,math.cos(a),math.sin(a))); t=V((0,-math.sin(a),math.cos(a))); R1,R2=r1*.90,r1*.40; v=[C_+d*R1+t*r1*-.24,C_+d*R1+t*r1*.24+NX*.012,C_+d*(R1*.72)+t*r1*.30+NX*.012,C_+d*(R2*1.12)+t*r1*.20+NX*.008,C_+d*R2+t*r1*.02,C_+d*(R1*.62)-t*r1*.16-NX*.01]; b.tint=G1 if i%2 else tuple(k*.86 for k in G1); dbl('gold',v)
    b.tint=(1,1,1); q=[E(cy+r1*.235*math.cos(2*pi*i/20),cz+r1*.235*math.sin(2*pi*i/20),o1-.05) for i in range(20)]; n_=(q[1]-q[0]).cross(q[2]-q[0]); f=tuple(range(20)); b.add('mled',q,[f if n_.dot(NX)>0 else f[::-1]],[(math.cos(2*pi*i/20)*.2,math.sin(2*pi*i/20)*.2) for i in range(20)],smooth=False)
cone(0,0,.56,.47,.0,.62,12)
for a,c in((1,0),(-1,0),(0,1),(0,-1)): # small cones in diamond frames, chevrons and slotted arrowheads pointing at the middle
    k=1.26 if a else 1.42; cone(a*k,c*k,.15,.115,.02,.30,10,False); W=.34; q=[(a*k+W,c*k),(a*k,c*k+W),(a*k-W,c*k),(a*k,c*k-W)]; b.tint=G1
    for i in range(4): eb('gold',q[i],q[(i+1)%4],.085,.07,.10)
    b.tint=(.03,.03,.03); ef('dark',q,.03)
    rot=lambda p,q_:(a*p-c*q_,c*p+a*q_)
    for z_,cl in((-1,1),(1,1)): b.tint=(.55,.58,.75); ef('gold',[(*rot(.94,0),.13),(*rot(.80,z_*.14),.07),(*rot(.62,z_*.14),.07),(*rot(.70,0),.13)]); b.tint=(.95,.78,.5); ef('gold',[(*rot(.88,0),.142),(*rot(.79,z_*.075),.105),(*rot(.69,z_*.075),.105),(*rot(.75,0),.142)])
    b.tint=(.06,.055,.05); ef('matte',[(*rot(.80,0),.17),(*rot(.60,.19),.10),(*rot(.60,-.19),.10)]); b.tint=(.015,.015,.015)
    for i in range(-4,5): p=i*.036; eb('dark',rot(.61,p),rot(.79-abs(p)*1.05,p),.012,.012,.13+(.04-abs(i)*.008))
b.tint=(1,1,1)
for a in(-1,1): # red light behind the cut-out stars beside the ring
    for u,z in((.70,.18),(.70,-.18),(1.0,.12),(1.0,-.12)):
        for k in range(4): t=pi*k/4; eb('red',(a*u-.05*math.cos(t),z-.05*math.sin(t)),(a*u+.05*math.cos(t),z+.05*math.sin(t)),.008,.006,.0)
# wireless driving console on the front deck
st=empty('steer',(7.25,-.70,5.28)); w=B2(); w.torus('black',(0,0,0),V((-.6,0,.8)).normalized(),.15,.014,20,6)
q=V((.8,0,.6))
for i in range(3): a=i*2*pi/3; w.tube('black',[(0,0,0),(q*math.cos(a)+V((0,1,0))*math.sin(a))*.15],.010,5)
w.make('steer',parent=st); b.tint=DK; beam('steel',V((7.32,-.70,4.2)),V((7.28,-.70,5.22)),.05,.05); empty('seat',(6.65,-.70,5.92)); b.make('body')
for n,x in(('F',8.0),('F_',6.65),('R',-6.15),('R_',-7.55)):
    for sd in('L','R'): wheel(n[0]+sd+('2' if '_' in n else ''),x,1.12 if sd=='L' else -1.12,.52,.36,rim=(.20,.20,.21))
finish_('galaxy')
json.dump(MV,open('/root/work/out/movers.json','w'))
