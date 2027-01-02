# 1000 & 1 (2023): a silver robot with an axe and a wooden one with a wrench point at each other. Measured in the front views of 2022 and 2024, sides in 1928 and 2023
from nwlib import *
from geo2 import *
from shapely.affinity import rotate as srot
import sys
random.seed(1001)
SILV=(.588,.591,.597)
MEAN.update(wood=(.312,.256,.191),silv=SILV,steel=(.47,.437,.393),pine=(.585,.455,.313),glassd=(.79,.79,.79),copper=SILV,chrome=(.79,.79,.79),starglow=(.79,.79,.79),heartglow=(.79,.79,.79),scrglow=(.79,.79,.79),amberglow=(.79,.79,.79),ink=(.79,.79,.79))
for k_ in MEAN:
    if k_ not in M:mm(k_,(1,1,1),.5,0)
b=K();SL=(.40,.405,.415)
W0=b.write
def wr(t,o,x,y,size,depth,m='paint',cx=True):
    if HQ or size>=.07:W0(t,o,x,y,size,depth,m,cx)
b.write=wr
X,Y,Zz=V((1,0,0)),V((0,1,0)),V((0,0,1))
class At:  # a builder that works in the robot's own place
    pass
def setp(M_):
    global MX;MX=M_
def P_(*p):return MX@V(p)
def D_(*d):return MX.to_3x3()@V(d)
def lathe(m,o,ax,prof,n,tint,uvl=1.0):  # turned part: prof is (along, radius); pictures in real size
    b.tint=tint;ax=V(ax).normalized();u=ax.orthogonal().normalized();w=ax.cross(u);o=V(o);R=max(r for h,r in prof);L=[0];[L.append(L[-1]+math.dist(p,q)) for p,q in zip(prof,prof[1:])];k0=rr(0,3)
    q_=[prof[0]]
    for (h0,r0),(h1,r1) in zip(prof,prof[1:]):
        l=abs(h1-h0)
        if l>.13 and not FARL:q_+=[(h0+(h1-h0)*t,r0+(r1-r0)*t) for t in pick((.16,.25,.5,.75,.84),(.22,.78),())]
        q_.append((h1,r1))
    prof=q_;L=[0];[L.append(L[-1]+math.dist(p,q)) for p,q in zip(prof,prof[1:])]
    # split where the outline bends sharply, so edges stay crisp
    run=[0];cut=[]
    for i in range(1,len(prof)-1):
        a=V((prof[i][0]-prof[i-1][0],prof[i][1]-prof[i-1][1],0));c=V((prof[i+1][0]-prof[i][0],prof[i+1][1]-prof[i][1],0))
        if a.length and c.length and a.normalized().dot(c.normalized())<.80:cut.append(i)
    S=[0]+cut+[len(prof)-1]
    for i,j in zip(S,S[1:]):
        G=[[o+ax*h+(u*math.cos(2*pi*q/n)+w*math.sin(2*pi*q/n))*r for h,r in prof[i:j+1]] for q in range(n+1)];b.grid(m,G,[[(k0+q/n*2*pi*R*.7,L[i+e]*.9) for e in range(j+1-i)] for q in range(n+1)],flip=False)
def pipe(p,q,r,n=None,tint=SL,m='silv'):
    p,q=P_(*p),P_(*q);l=(q-p).length;lathe(m,p,q-p,[(0,r),(l,r)],n or pick(28,10,6),vary(tint,.02))
def ringbolts(c,ax,R,n,r,m,tint,glow=None,seat=None):  # round reflectors in a ring
    ax=V(ax).normalized();u=ax.orthogonal().normalized();w=ax.cross(u)
    for i in range(n):
        a=2*pi*(i+.5)/n;stud(V(c)+(u*math.cos(a)+w*math.sin(a))*R,ax,r,m,tint,glow)
def stud(p,n_,r,m,tint,glow):
    if FARL:return
    if NEAR:b.tint=glow;b.lathe('starglow',p,n_,[(-.002,r),(r*.14,0)],5);return
    k=10;b.tint=tint;b.lathe(m,p,n_,[(-.004,r),(r*.12,r*.97),(r*.13,r*.80)],k);b.tint=glow;b.lathe('starglow',p+V(n_).normalized()*r*.10,n_,[(0,r*.80),(r*.05,r*.34)],k);b.tint=(.56,.22,.1);b.lathe('starglow',p+V(n_).normalized()*r*.15,n_,[(0,r*.34),(r*.08,0)],6)
CY=(.56,.42,.4);AM=(.60,.27,.07)
def drumS(c,ax,r,L,dome=(1,1),bolts=12,flr=1.0):  # silver joint: cylinder, flange with reflectors, dome
    c=P_(*c);ax=D_(*ax).normalized();n=pick(44,16,7);f=.035;lathe('silv',c-ax*L/2,ax,[(0,r*.5),(0,r*.99),(0.006,r),(L-.006,r),(L,r*.99),(L,r*.5)],n,vary(SL,.02))
    for s,d in((-1,dome[0]),(1,dome[1])):
        if not d:continue
        o=c+ax*s*L/2;a=ax*s;R=r*1.05
        if FARL:lathe('silv',o,a,[(0,r),(.01,r*.62),(r*.30,r*.45),(r*.42,0)],n,SL);continue
        lathe('silv',o-a*f,a,[(-.0,r),(.0,R),(f*.9,R),(f,R*.985),(f,r*.60)],n,vary(SL,.02));dd=r*.62*d;lathe('silv',o,a,[(0,dd*1.10),(.018,dd*1.08),(.018,dd)]+[(.018+dd*.66*math.sin(t),dd*math.cos(t)) for t in [pi/2*i/pick(9,3,2) for i in range(pick(10,4,3))]],n,vary(SL,.02));ringbolts(o,a,r*.84,bolts,r*.095 if r>.2 else .020,'silv',(.50,.50,.50),CY)
def elbow(P,r,tint=SL,m='silv',n=None):  # pipe fitting that bends
    q=[P_(*p) for p in P];C=[V(p) for p in cat([tuple(p) for p in q],pick(6,3,1))];b.tint=tint;b.tube(m,C,r,n or pick(16,8,5),cap=True)
def collar(p,d,r,l=.03):
    if not FARL:lathe('silv',P_(*p),D_(*d),[(-l/2,r*.9),(-l/2,r*1.16),(l/2,r*1.16),(l/2,r*.9)],pick(20,8,4),vary(SL,.02))
def prism(m,ring0,ring1,z0,z1,tint,smooth=False,top=True,bot=False,nu=1):  # body between two outlines
    b.tint=tint;n=len(ring0);l=0
    for i in range(n):
        j=(i+1)%n;p,q,r,s=P_(*ring0[i],z0),P_(*ring0[j],z0),P_(*ring1[j],z1),P_(*ring1[i],z1);w=(q-p).length;b.add(m,[p,q,r,s],[(0,1,2,3)],[(l,z0),(l+w,z0),(l+w,z1),(l,z1)],False);l+=w
    if top:b.add(m,[P_(*p,z1) for p in ring1],[tuple(range(n))],[(x,y) for x,y in ring1],False)
    if bot:b.add(m,[P_(*p,z0) for p in ring0[::-1]],[tuple(range(n))],[(x,y) for x,y in ring0[::-1]],False)
def rrect(w,d,r,n=4,cy=0):  # rounded outline, counter-clockwise
    o=[]
    for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(n+1):a=math.radians(a0+90*i/n);o.append((sx*(w/2-r)+r*math.cos(a),cy+sy*(d/2-r)+r*math.sin(a)))
    return o
def smoothshell(m,rings,tint,caps=(True,True)):  # rings: (outline, z); shaded softly round the corners
    b.tint=tint;G=[];U=[]
    for o,z in rings:
        l=0;r=[];u=[]
        for i in range(len(o)+1):
            p=o[i%len(o)]
            if i:l+=math.dist(p,o[i-1])
            r.append(P_(*p,z));u.append((l,z))
        G.append(r);U.append(u)
    b.grid(m,G,U,flip=True)
    if caps[1]:o,z=rings[-1];b.add(m,[P_(*p,z) for p in o],[tuple(range(len(o)))],[(x,y) for x,y in o],False)
    if caps[0]:o,z=rings[0];b.add(m,[P_(*p,z) for p in o[::-1]],[tuple(range(len(o)))],[(x,y) for x,y in o[::-1]],False)
def studrow(pts,n_,r,m,tint,glow):
    for p in pts:stud(P_(*p),D_(*n_),r,m,tint,glow)
def heart(s,n=40):  # outline of a heart, s high
    o=[]
    for i in range(n):
        t=2*pi*i/n;x=16*math.sin(t)**3;y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t);o.append((-x/30*s,(y+2.5)/30*s))
    return o
# ---------------------------------------------------------------- the silver robot, front towards -y
def silver():
    global MX
    fl=pick(6,3,2)
    b.tint=(.16,.125,.095);b.bx('steel',P_(0,-.05,.006),(2.55,1.55,.012),MX.to_3x3())
    for sx,hx in((-1,-.56),(1,.53)):   # foot: square heel, round toe
        def foot(w,l,z):  # outline
            o=[(w/2,l*.42),(-w/2,l*.42)]+[(-w/2*math.cos(a),-l*.30-w*.42*math.sin(a)) for a in [pi*i/pick(14,8,4) for i in range(pick(15,9,5))]];return [(hx+x,y) for x,y in o]
        if FARL:prism('silv',foot(.86,1.05,0),foot(.84,1.03,0),0,.33,SL)
        else:
            prism('silv',foot(.93,1.12,0),foot(.93,1.12,0),0,.022,vary(SL,.02));prism('silv',foot(.86,1.05,0),foot(.85,1.04,0),.022,.31,vary(SL,.02),top=False);prism('silv',foot(.85,1.04,0),foot(.80,.99,0),.31,.335,vary(SL,.02))
            o=foot(.865,1.055,0);o=o[1:]+[o[0]];pl=[0];[pl.append(pl[-1]+math.dist(p,q)) for p,q in zip(o,o[1:])];k=pick(21,21,1)
            for i in range(k):
                s=pl[-1]*(i+.5)/k;j=max(q for q in range(len(o)-1) if pl[q]<=s);f=(s-pl[j])/(pl[j+1]-pl[j]);p,q=V((*o[j],0)),V((*o[j+1],0));c=p.lerp(q,f);d=(q-p).normalized();stud(P_(c.x,c.y,.085),D_(d.y,-d.x,0),.031,'silv',(.45,.45,.45),CY)
            b.write('1000',P_(hx,1.05*.42+.012,.17),D_(-1,0,0),D_(0,0,1),.17,.012,'silv')
        drumS((hx,.05,.36),(1,0,0),.185,.38,(1,1),10);pipe((hx,.05,.42),(hx,.05,.95),.108);drumS((hx,.05,1.06),(1,0,0),.175,.36,(1,1),12);pipe((hx,.05,1.17),(hx,.05,1.75),.108);collar((hx,.05,1.70),(0,0,1),.108,.05)
    pipe((-.5,.05,1.925),(.5,.05,1.925),.198);drumS((-.57,.05,1.925),(1,0,0),.248,.44,(1,0),16);drumS((.57,.05,1.925),(1,0,0),.248,.48,(0,1),16)
    lathe('silv',P_(0,.05,2.04),D_(0,0,1),[(0,.15),(.10,.175),(.20,.175),(.20,.225),(.232,.225),(.232,.18),(.250,.18),(.250,.225),(.282,.225),(.282,.18),(.34,.18)],pick(36,18,8),vary(SL,.02))
    if HQ:ringbolts(P_(0,.05,2.322),D_(0,0,1),.205,12,.012,'silv',(.4,.4,.4),(.25,.25,.25));ringbolts(P_(0,.05,2.24),D_(0,0,-1),.205,12,.012,'silv',(.4,.4,.4),(.25,.25,.25))
    # body: low tier, then a tub that widens upwards into the shoulder pipe
    smoothshell('silv',[(rrect(.78,.56,.05,fl),2.285),(rrect(.82,.60,.05,fl),2.30),(rrect(.84,.62,.05,fl),2.42)],vary(SL,.02))
    smoothshell('silv',[(rrect(.96,.70,.06,fl),2.415),(rrect(1.00,.74,.07,fl),2.435),(rrect(1.03,.755,.08,fl),2.60),(rrect(1.14,.77,.10,fl),2.90),(rrect(1.20,.75,.12,fl),3.10)],vary(SL,.02))
    lathe('silv',P_(-.66,.05,3.05),D_(1,0,0),[(0,.272),(1.32,.272)],pick(44,16,7),vary(SL,.02))
    for z,w,d,k,kd in((2.36,.84,.62,9,6),(2.50,1.02,.75,11,7)):
        for i in range(k):
            x=(-.44+.88*i/(k-1))*w
            for s in(-1,1):stud(P_(x,s*(d/2+.006),z),D_(0,s,0),.027,'silv',(.45,.45,.45),CY)
        for i in range(kd):
            y=(-.40+.80*i/(kd-1))*d
            for s in(-1,1):stud(P_(s*(w/2+.006),y,z),D_(s,0,0),.027,'silv',(.45,.45,.45),CY)
    # shoulders
    for s,x0,x1 in((-1,-.58,-.96),(1,.42,.90)):
        c=(x0+x1)/2;L=abs(x1-x0);r=.298;lathe('silv',P_(x0,.05,3.05),D_(s,0,0),[(0,.272),(0,r),(L,r),(L,r*.7)],pick(44,16,7),vary(SL,.02))
        if not FARL:lathe('silv',P_(x0,.05,3.05),D_(s,0,0),[(-.03,.272),(-.03,.325),(.0,.325),(.0,.29)],pick(44,16,7),vary(SL,.02));[stud(P_(x0-s*.03,.05+.308*math.cos(a),3.05+.308*math.sin(a)),D_(-s,0,0),.012,'silv',(.4,.4,.4),(.3,.3,.3)) for a in [2*pi*i/14 for i in range(14)]] if HQ else None
        o=P_(x1,.05,3.05);a=D_(s,0,0);lathe('silv',o-a*.03,a,[(0,r),(0,.325),(.03,.325),(.034,.30),(.034,.20)],pick(44,16,7),vary(SL,.02));ringbolts(o+a*.004,a,.272,16,.026,'silv',(.45,.45,.45),CY)
        R=.215;lathe('silv',o,a,[(0,R*1.05),(.03,R*1.05),(.03,R)]+[(.03+R*.96*math.sin(t),R*math.cos(t)) for t in [pi/2*i/pick(10,5,3) for i in range(pick(11,6,4))]],pick(40,14,6),vary(SL,.02))
    # right arm hangs and holds the axe
    ax=-1.07;pipe((ax,.05,2.98),(ax,.05,2.42),.082);lathe('silv',P_(ax,.05,2.90),D_(0,0,-1),[(0,.13),(.10,.095),(.16,.082)],pick(24,12,6),SL);drumS((ax,.05,2.35),(1,0,0),.145,.34,(1,1),8);pipe((ax,.05,2.25),(ax,.05,1.72),.078);lathe('silv',P_(ax,.05,1.84),D_(0,0,-1),[(0,.078),(.10,.10),(.14,.10)],pick(24,12,6),SL);drumS((ax,.05,1.67),(1,0,0),.085,.24,(1,1),6)
    b.tint=vary(SL,.03);b.box('silv',P_(ax-.07,.05,1.50),(.035,.28,.30),MX.to_3x3(),.01) if not FARL else b.bx('silv',P_(ax,.05,1.50),(.16,.28,.30),MX.to_3x3())
    if not FARL:
        for i in range(4):
            y=-.06+i*.075;elbow([(ax-.07,y,1.62),(ax+.05,y,1.60),(ax+.11,y,1.52),(ax+.10,y,1.40),(ax+.02,y,1.36),(ax-.05,y,1.38)],.032);collar((ax+.112,y,1.50),(0,0,1),.032,.022)
        elbow([(ax-.02,-.12,1.66),(ax-.03,-.20,1.58),(ax-.02,-.20,1.46)],.034);stud(P_(ax-.09,-.03,1.53),D_(-1,0,0),.03,'silv',SL,(.3,.3,.3));stud(P_(ax-.09,.13,1.53),D_(-1,0,0),.03,'silv',SL,(.3,.3,.3))
    # axe: bent handle, red collar, a broad blade
    H=cat([(ax,1.42,1.33,.020,.055),(ax,1.34,1.40,.045,.085),(ax,1.18,1.475,.042,.060),(ax,.80,1.475,.036,.052),(ax,.20,1.46,.036,.055),(ax,-.50,1.46,.042,.068)],pick(6,3,1));G=[];U=[];n=pick(14,8,5)
    for i,(x,y,z,rx,rz) in enumerate(H):G.append([P_(x+rx*math.cos(2*pi*j/n),y,z+rz*math.sin(2*pi*j/n)) for j in range(n+1)]);U.append([(y,j/n*.3) for j in range(n+1)])
    b.tint=(.075,.034,.020);b.grid('wood',G,U,flip=True);b.add('wood',G[0][:n],[tuple(range(n))],None,False)
    G=[[P_(ax+.048*math.cos(2*pi*j/n),y,1.46+.074*math.sin(2*pi*j/n)) for j in range(n+1)] for y in(-.33,-.47)];b.tint=(.20,.018,.014);b.grid('silv',G,flip=False if 0 else True)
    o=[(-.46,1.60),(-.50,1.66),(-.98,1.66),(-1.00,1.60),(-.985,1.35),(-1.02,1.05),(-1.10,.78),(-1.12,.70),(-.95,.665),(-.70,.66),(-.52,.675),(-.42,.70),(-.46,.90),(-.49,1.10),(-.46,1.33)]
    pc=Polygon([(-y,z) for y,z in o]);F=F2(P_(ax,0,0),D_(0,-1,0),D_(0,0,1))   # seen from the robot's right side
    G=[];zz=[1.66,1.35,1.05,.78,.67]
    for side in(1,-1):   # wedge: thick at the top, sharp at the lower edge
        for t in tri(Polygon(dens(pc.exterior,pick(.10,.3,9)))):
            q=[F(c,side*(.058*min(1,max(.03,(c[1]-.66)/.75)))) for c in t];b.tint=vary((.40,.385,.365),.01);b.add('steel',q if side>0 else q[::-1],[(0,1,2)],[(c[1],c[0]) for c in (t if side>0 else t[::-1])],False)
    c=list(pc.exterior.coords)[::1]
    for p,q in zip(c,c[1:]):hp,hq_=[.058*min(1,max(.03,(v[1]-.66)/.75)) for v in(p,q)];b.tint=(.30,.28,.26);ccw=pc.exterior.is_ccw;f=[F(p,-hp),F(q,-hq_),F(q,hq_),F(p,hp)];b.add('steel',f if ccw else f[::-1],[(0,1,2,3)],None,False)
    # left arm points sideways to the other robot
    z=3.05;y0=.05;pipe((1.05,y0,z),(1.38,y0,z),.070);drumS((1.46,y0,z),(0,1,0),.142,.20,(1,1),8);pipe((1.56,y0,z),(2.02,y0,z),.068);collar((1.95,y0,z),(1,0,0),.068,.03);drumS((2.05,y0,z+.005),(0,1,0),.085,.20,(1,1),6)
    b.tint=SL;b.box('silv',P_(2.19,y0,z),(.22,.17,.10),MX.to_3x3(),.02) if not FARL else None
    def finger(P,r=.034):
        elbow(P,r)
        for p,q in zip(P[1:],P[2:]):d=V(q)-V(p);collar(p,tuple(d),r,.026)
        d=(D_(*(V(P[-1])-V(P[-2])))).normalized();lathe('silv',P_(*P[-1]),d,[(0,r*1.1),(.02,r*1.1),(.03,r*.9),(.045,r*.5),(.05,0)],pick(14,8,5),SL)
    finger([(2.22,y0-.05,z+.02),(2.40,y0-.05,z+.02),(2.60,y0-.05,z+.02)],.035)
    if not FARL:finger([(2.18,y0-.09,z+.06),(2.30,y0-.12,z+.10),(2.43,y0-.13,z+.13)],.033);finger([(2.25,y0+.02,z),(2.40,y0+.02,z-.0),(2.44,y0+.02,z-.05),(2.44,y0+.02,z-.13)],.033);finger([(2.25,y0+.09,z),(2.33,y0+.09,z-.0),(2.37,y0+.09,z-.05),(2.37,y0+.09,z-.13)],.033);finger([(2.22,y0-.09,z-.03),(2.30,y0-.09,z-.08),(2.26,y0-.09,z-.15),(2.20,y0-.09,z-.15)],.030)
    # the chest window: a heart over two clock wheels behind glass
    zc,yc=2.84,-.395;F=F2(P_(-.03,yc,zc),D_(1,0,0),D_(0,0,1));o=rrect(.66,.52,.25,pick(10,6,3));FR_=Polygon(rrect(.72,.58,.28,pick(10,6,3)));IN_=Polygon(o)
    b.tint=vary(SL,.02);face(b,'silv',F,FR_.difference(IN_),.05);walls(b,'silv',F,FR_.difference(IN_),-.04,.05,1)
    b.tint=(.56,.30,.1);face(b,'heartglow',F,IN_,.008)
    if not FARL:
        hp=Polygon([(x,y+.03) for x,y in heart(.40,pick(40,20,10))]);hi=hp.buffer(-.030);b.tint=vary(SL,.02);face(b,'silv',F,hp.difference(hi),.034);walls(b,'silv',F,hp.difference(hi),.008,.034,1);b.tint=(.58,.52,.1);face(b,'heartglow',F,hi,.020)
        for s in(-1,1):
            c=V((s*.195,-.125,0));
            for R_,k in((.088,18),(.055,12)):
                for i in range(k if HQ else 0):
                    a=2*pi*i/k;p=(c.x+R_*math.cos(a),c.y+R_*math.sin(a))
                    if not hp.contains(Point(p)) and IN_.contains(Point(p)):b.tint=(.60,.56,.1);b.lathe('heartglow',F(p,.010),F.n,[(0,.0125),(.007,.009),(.010,0)],pick(7,4,3))
        for i in range(pick(46,0,0)):
            a=2*pi*i/46;p=(.292*math.cos(a),.225*math.sin(a));
            if not hp.contains(Point(p)):b.tint=(.60,.56,.1);b.lathe('heartglow',F(p,.010),F.n,[(0,.013),(.007,.009),(.010,0)],pick(7,4,3))
    # hatch on the side, hand loops on the back
    if not FARL:
        b.tint=vary(SL,.03);b.box('silv',P_(.575,-.04,2.72),(.03,.27,.22),MX.to_3x3()@Matrix.Rotation(.12,3,'Y'),.008);b.tint=(.03,.03,.03)
        for t_,z_ in(('CREW',2.755),('HATCH',2.690)):b.write(t_,P_(.594,-.04,z_),D_(0,1,0),D_(.12,0,1),.078,.006,'ink')
        elbow([(.58,.11,2.80),(.64,.115,2.79),(.64,.115,2.66),(.58,.11,2.65)],.009)
        for s in(-1,1):
            for e_ in(0,.085):elbow([(s*(.20+e_),.40,3.02),(s*(.24+e_),.56,3.00),(s*(.25+e_),.60,2.82),(s*(.23+e_),.56,2.66),(s*(.20+e_),.40,2.64)],.026)
        b.tint=vary(SL,.02);b.box('silv',P_(0,.40,2.83),(.72,.06,.46),MX.to_3x3(),.03)
    # neck and head, turned towards the other one
    M0=MX;lathe('silv',P_(0,.05,3.26),D_(0,0,1),[(0,.27),(.06,.215),(.10,.20),(.27,.20)],pick(36,18,8),vary(SL,.02));MX=MX@Matrix.Translation((0,.05,0))@Matrix.Rotation(math.radians(58),4,'Z');n=pick(56,20,8)
    dome=[(.405*math.cos(t),3.84+.345*math.sin(t)) for t in [math.radians(a) for a in range(0,66,pick(5,11,32))]]
    lathe('silv',P_(0,0,0),D_(0,0,1),[(3.455,.20),(3.455,.40),(3.462,.455),(3.485,.468),(3.505,.455),(3.515,.425),(3.56,.408),(3.84,.405)]+[(z,r) for r,z in dome[1:]]+[(4.165,.20),(4.165,.225),(4.195,.225),(4.195,.18),(4.225,.18),(4.235,.16),(4.235,0)],n,vary(SL,.015))
    lathe('silv',P_(0,0,4.23),D_(0,0,1),[(0,.05),(.02,.040),(.10,.032),(.12,.045),(.19,.045),(.20,.03)],pick(18,10,5),SL);b.tint=(.66,.66,.68);b.ball('chrome',P_(0,0,4.515),.095,pick(26,14,7))
    for s in(-1,1):
        o=P_(s*.235,-.22,3.83);a=D_(s*.06,-1,0);R=.162;L=.33
        lathe('silv',o,a,[(0,R),(L-.03,R),(L-.03,R*1.06),(L,R*1.06),(L,R*.86),(L-.05,R*.84)],pick(40,20,8),vary(SL,.02))
        b.tint=(.56,.28,.1);b.lathe('heartglow',o+a.normalized()*(L-.045),a,[(0,R*.86),(.004,0)],pick(32,16,8))
        if HQ:   # cut glass: rings of small lenses
            u=a.orthogonal().normalized();w=a.normalized().cross(u)
            for R_,k,q in((.120,26,.010),(.090,20,.0095),(.060,13,.009),(.030,7,.0085),(0,1,.016)):
                for i in range(k if HQ else (k+1)//2):aa=2*pi*i/(k if HQ else (k+1)//2);b.tint=(.58,.52,.1);b.lathe('starglow',o+a.normalized()*(L-.043)+(u*math.cos(aa)+w*math.sin(aa))*R_,a,[(0,q),(.005,q*.6),(.007,0)],pick(6,4,3))
        lathe('silv',P_(s*.38,-.02,3.86),D_(s,0,0),[(0,.11),(.03,.105),(.07,.085),(.10,.05),(.11,0)],pick(24,12,6),SL)
        elbow([(s*.47,-.02,3.86),(s*.565,-.02,3.86),(s*.58,-.02,3.88),(s*.58,-.02,4.02)],.017);b.tint=(.66,.66,.68);b.ball('chrome',P_(s*.58,-.02,4.085),.070,pick(22,12,6))
        lathe('silv',P_(s*.36,-.06,3.60),D_(s,0,0),[(0,.088),(.115,.088),(.115,.10),(.14,.10),(.14,.07),(.10,.065),(.10,0)],pick(28,14,7),SL)
    MX=M0
# ---------------------------------------------------------------- the wooden robot
WB=(.130,.070,.036);WG=(.125,.092,.062);WO=(.235,.105,.040);WL=(.40,.24,.11);WD=(.062,.036,.022);COP=(.36,.135,.068)
def wt(k=.22,light=0):
    r=rr(0,1);return vary(WB if r<.48 else WG if r<.72 else WO if r<.86 else WD,k)
def knob(p,n_,r,glow=AM):
    if FARL:return
    p,n_=P_(*p),D_(*n_)
    if NEAR:b.tint=vary((.25,.135,.060),.2);b.lathe('wood',p,n_,[(0,r),(r*.25,0)],6);return
    k=12;b.tint=vary((.25,.135,.060),.2);b.lathe('wood',p,n_,[(0,r*.96),(r*.20,r*.95),(r*.24,r*.30)],k);b.tint=glow;b.lathe('amberglow',p+n_*r*.23,n_,[(0,r*.34),(r*.10,0)],max(4,k-4))
def drumW(c,ax,r,L,faces=(1,1),k=10,staves=None,disc=.52):  # joint built of staves, round discs on its ends
    c0=V(c);a=V(ax).normalized();u=a.orthogonal().normalized();w=a.cross(u);n=staves or pick(22,13,9);h=2*r*math.sin(pi/n)
    for i in range(n):
        t=2*pi*i/n;nn=u*math.cos(t)+w*math.sin(t);q=c0+nn*(r*math.cos(pi/n)-.015);b.tint=wt(.25) if not FARL else WB;e=0 if FARL else rr(-.006,.006);b.board('wood',[P_(*(q-a*(L/2+e))),P_(*(q+a*(L/2+e)))],D_(*nn),h*.985,.034) if not FARL else b.add('wood',[P_(*(c0+(u*math.cos(t+s*pi/n)+w*math.sin(t+s*pi/n))*r+a*f*L/2)) for s,f in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],None,False)
    for s,d in((-1,faces[0]),(1,faces[1])):
        o=c0+a*s*(L/2-.02);b.tint=vary(WD if not FARL else WB,.1);b.lathe('wood',P_(*o),D_(*(a*s)),[(0,r*.97),(.001,0)],pick(24,13,9))
        if not d or FARL:continue
        b.tint=vary(WD,.2);b.lathe('wood',P_(*o),D_(*(a*s)),[(0,r*.93),(.012,r*.93),(.012,0)],pick(28,14,8))
        F=F2(P_(*(o+a*s*.012)),D_(*u),D_(*w)) if s>0 else F2(P_(*(o+a*s*.012)),D_(*w),D_(*u));disk=Polygon([(r*disc*math.cos(2*pi*i/pick(28,14,8)),r*disc*math.sin(2*pi*i/pick(28,14,8))) for i in range(pick(28,14,8))]);inlay(F,disk,rr(0,180),r*disc*.72,.032,lambda:vary(rng.choice((WB,WO,WG)),.2))
        for i in range(k):t=2*pi*(i+.5)/k;knob(tuple(o+a*s*.012+(u*math.cos(t)+w*math.sin(t))*r*.755),tuple(a*s),min(.046,r*.155))
rng=random.Random(7)
def inlay(F,P,ang,w,h,tint,gap=.004,off=0,jit=.004):  # boards side by side, cut to an outline; ang: direction of the grain in degrees
    c=P.centroid;Q=srot(P,-ang,origin=(c.x,c.y));x0,y0,x1,y1=Q.bounds;a=math.radians(ang);X_=F.x*math.cos(a)+F.y*math.sin(a);Y_=F.y*math.cos(a)-F.x*math.sin(a);G=F2(F((c.x,c.y)),X_,Y_);y=y0-off*w
    while y<y1:
        ww=w*rng.uniform(.85,1.15)*pick(1,1.0,1);s=Q.intersection(box(x0-1,y+gap/2,x1+1,y+ww-gap/2))
        for g in polys(s):
            if g.area<1e-4:continue
            b.tint=tint();hh=h+rng.uniform(-jit,jit);ox,oy=rng.uniform(0,8),rng.uniform(0,8);g2=affine_transform(g,[1,0,0,1,-c.x,-c.y]);xa,_,xb,_=g2.bounds;cu=[xa-1]+([xa+(xb-xa)*.2,xa+(xb-xa)*.8] if xb-xa>.45 and not FARL else [])+[xb+1];T=[t for u_,v_ in zip(cu,cu[1:]) for q_ in polys(g2.intersection(box(u_,-9,v_,9))) for t in tri(q_)];b.add('wood',[G(p,hh) for t in T for p in t],[(3*i,3*i+1,3*i+2) for i in range(len(T))],[(p[0]+ox,p[1]+oy) for t in T for p in t],False)
            if HQ:walls(b,'wood',G,g2,0,hh,9)
        y+=ww
def timber(c,sz,tint=None,grain=None,m='wood'):  # one squared piece with grain along its longest side
    c=V(c);g=grain if grain is not None else max(range(3),key=lambda i:sz[i]);o=[i for i in range(3) if i!=g];d=V((0,0,0));d[g]=sz[g]/2;n=V((0,0,0));n[o[1]]=1;b.tint=tint or wt();b.board(m,[P_(*(c-d)),P_(*(c+d))],D_(*n),sz[o[0]],sz[o[1]])
    if FARL:b.bx(m,P_(*c),sz,MX.to_3x3())
def boxw(c,sz,cols=3,tint=None):  # box of upright or lying boards
    x,y,z=sz;c=V(c)
    if FARL:b.tint=tint() if tint else WB;b.bx('wood',P_(*c),sz,MX.to_3x3());return
    for s in(-1,1):
        inlay(F2(P_(c.x,c.y+s*(y/2-.02),c.z),D_(-s,0,0),D_(0,0,1)),box(-x/2,-z/2,x/2,z/2),90,x/cols,.02,tint or wt);inlay(F2(P_(c.x+s*(x/2-.02),c.y,c.z),D_(0,s,0),D_(0,0,1)),box(-y/2,-z/2,y/2,z/2),90,y/cols,.02,tint or wt)
def tier(z0,z1,w,d,tint=None,top=True,ch=0):  # a closed row of boards round the body
    if FARL:b.tint=tint or WB;b.bx('wood',P_(0,CYY,(z0+z1)/2),(w,d,z1-z0),MX.to_3x3());return
    t=.05;h=z1-z0;zc=(z0+z1)/2
    for s in(-1,1):timber((0,CYY+s*(d/2-t/2),zc),(w,t,h),tint and vary(tint,.15),0);timber((s*(w/2-t/2),CYY,zc),(t,d-2*t,h),tint and vary(tint,.15),1)
    b.tint=WD;b.bx('wood',P_(0,CYY,zc),(w-.03,d-.03,h*.9),MX.to_3x3())
def knobs(z,w,d,k,kd,r=.030,c=(0,0)):
    for s in(-1,1):
        for i in range(k):knob((c[0]+(-.46+.92*i/(k-1))*w,CYY+c[1]+s*d/2,z),(0,s,0),r)
        for i in range(kd):knob((c[0]+s*w/2,CYY+c[1]+(-.44+.88*i/(kd-1))*d,z),(s,0,0),r)
CYY=.05
def cage(p,s=1.0):  # jar lamp in a wire cage
    b.tint=vary((.30,.17,.07),.1);b.lathe('wood',P_(*p),D_(0,0,1),[(-.03*s,0),(-.03*s,.085*s),(0,.085*s),(0,.05*s)],pick(18,10,5));b.tint=COP;b.lathe('copper',P_(*p),D_(0,0,1),[(0,.055*s),(.05*s,.055*s),(.055*s,.045*s),(.075*s,.045*s)],pick(16,8,5))
    b.tint=(.78,.55,.30);z=p[2];b.lathe('amberglow',P_(p[0],p[1],z+.07*s),D_(0,0,1),[(0,.036*s),(.10*s,.040*s),(.15*s,.030*s),(.17*s,0)],pick(14,8,5))
    if FARL:return
    for i in range(pick(8,5,0)):
        a=2*pi*i/pick(8,5,1);c,q=math.cos(a),math.sin(a);b.tint=COP;b.tube('copper',[P_(p[0]+c*r*s,p[1]+q*r*s,z+h*s) for h,r in((.06,.055),(.19,.057),(.235,.035),(.25,.0))],.0035*s,pick(4,3,3),cap=False)
    for h in(.10,.145,.19):b.ring('copper',P_(p[0],p[1],z+h*s),D_(0,0,1),.057*s,.0035*s,pick(16,8,6),pick(4,3,3))
def wooden():
    global MX
    b.tint=(.16,.125,.095);b.bx('steel',P_(0,0,.005),(2.3,1.5,.010),MX.to_3x3())
    for hx in(-.61,.61):
        def fo(w,l):return [(hx+x,y) for x,y in((w/2,l*.46),(-w/2,l*.46),(-w/2,-l*.38),(-w/2+.17,-l*.54),(w/2-.17,-l*.54),(w/2,-l*.38))]
        for z0,z1,w,l,tn in((0,.035,1.0,1.19,WD),(.035,.135,.95,1.14,WB),(.135,.245,.91,1.10,WG),(.245,.345,.94,1.13,(.42,.235,.085))):
            o=fo(w,l)
            if FARL:prism('wood',o,o,z0,z1,tn);continue
            for p,q in zip(o,o[1:]+o[:1]):
                p,q=V((*p,0)),V((*q,0));d=(q-p).normalized();nn=V((d.y,-d.x,0));m=(z0+z1)/2;b.tint=vary(tn,.14);b.board('wood',[P_(*(p-nn*.02+Zz*m)),P_(*(q-nn*.02+Zz*m))],D_(*nn),z1-z0-.003,.04)
                if z0==.035:
                    k=max(2,int((q-p).length/.105));[knob(tuple(p.lerp(q,(i+.5)/k)+Zz*m),tuple(nn),.036) for i in range(k)]
        if not FARL:inlay(F2(P_(hx,0,.315),D_(1,0,0),D_(0,1,0)),Polygon(fo(.90,1.08)).buffer(-.01).intersection(Polygon([(hx-2,-2),(hx+2,-2),(hx+2,2),(hx-2,2)])) if 0 else affine_transform(Polygon(fo(.90,1.08)),[1,0,0,1,-hx,0]),0,.13,.02,lambda:vary((.36,.21,.085),.2))
        drumW((hx,.05,.36),(1,0,0),.20,.46,(1,1),10);boxw((hx,.05,.74),(.30,.30,.62),2);drumW((hx,.05,1.07),(1,0,0),.188,.44,(1,1),10);boxw((hx,.05,1.40),(.30,.30,.60),2)
        b.tint=COP;b.bx('copper',P_(hx,.05,1.62),(.33,.33,.025),MX.to_3x3()) if not FARL else None
    for s in(-1,1):drumW((s*.60,.05,1.88),(1,0,0),.285,.54,(s<0,s>0) if 1 else 0,14,pick(26,15,9))
    # hip block with a herringbone front
    if FARL:b.tint=WB;b.bx('wood',P_(0,.05,1.88),(.72,.42,.37),MX.to_3x3())
    else:
        for s in(-1,1):
            F=F2(P_(0,.05+s*.20,1.89),D_(-s,0,0),D_(0,0,1));
            for e_ in(-1,1):inlay(F,box(min(0,e_*.38),-.19,max(0,e_*.38),.19),e_*48,.075,.02,lambda:vary(rng.choice((WO,WB,WG,(.30,.16,.07))),.2))
        timber((0,.05,1.70),(.74,.42,.03),WB)
        b.tint=(.46,.24,.17);b.bx('copper',P_(0,-.182,1.755),(.50,.016,.082),MX.to_3x3());b.tint=(.02,.015,.012);b.write('NO CLIMBING',P_(0,-.190,1.755),D_(1,0,0),D_(0,0,1),.072,.006,'ink')
    for i,(w,h) in enumerate(((.50,.05),(.60,.045),(.50,.035),(.60,.045),(.50,.035))):tier(2.08+i*.048,2.08+i*.048+h,w,w*.78)
    tier(2.315,2.345,.92,.68,WD);tier(2.345,2.47,.86,.62,WB);tier(2.47,2.53,.90,.66,WG);tier(2.53,2.575,.86,.62);knobs(2.408,.86,.62,9,6,.034)
    tier(2.575,2.635,1.22,.86,(.20,.13,.075));tier(2.635,2.68,1.12,.78,WD);tier(2.68,2.79,1.17,.82,WB);tier(2.79,2.83,1.20,.85,WD);knobs(2.735,1.17,.82,12,8,.036)
    # chest: a case that widens upwards, boards fanning out from the window
    z0,z1=2.83,3.56
    if FARL:prism('wood',rrect(1.06,.80,.01,1,.05),rrect(1.10,.80,.01,1,.05),z0,z1,WB)
    else:
        b.tint=WD;b.bx('wood',P_(0,.05,(z0+z1)/2),(1.02,.74,z1-z0-.02),MX.to_3x3())
        for s in(-1,1):
            F=F2(P_(0,.05+s*.375,(z0+z1)/2),D_(-s,0,0),D_(0,0,1));H=(z1-z0)/2
            for e_ in(-1,1):inlay(F,Polygon([(0,-H),(e_*.54,-H),(e_*.56,0),(0,0)]),90,.10,.02,wt);inlay(F,Polygon([(0,0),(e_*.56,0),(e_*.56,H),(0,H)]),-e_*52,.085,.02,lambda:vary(rng.choice((WB,WG,WO,(.11,.065,.04))),.22))
            F=F2(P_(s*.53,.05,(z0+z1)/2),D_(0,s,0),D_(0,0,1));inlay(F,box(-.39,-H,.39,-.05),0,.10,.02,wt);inlay(F,box(-.39,-.05,.39,H),s*40,.10,.02,wt)
        inlay(F2(P_(0,.05,z1-.01),D_(1,0,0),D_(0,1,0)),box(-.55,-.39,.55,.39),90,.12,.02,wt)
    # the window: gears and a heart behind glass
    yw=-.46;zc=3.31;F=F2(P_(-.10,yw,zc),D_(1,0,0),D_(0,0,1))
    b.tint=(.19,.085,.070) if not FARL else(.55,.25,.06);face(b,'scrglow',F,box(-.28,-.185,.28,.185),.0)
    if FARL:b.tint=WB;b.bx('wood',P_(-.10,yw+.06,zc),(.64,.10,.44),MX.to_3x3())
    else:
        for c,s in(((-.10,yw+.02,zc+.205),(.66,.13,.05)),((-.10,yw+.02,zc-.205),(.66,.13,.05)),((-.405,yw+.02,zc),(.05,.13,.36)),((.205,yw+.02,zc),(.05,.13,.36))):timber(c,s,(.13,.072,.04))
        h0=Polygon([(x,y) for x,y in heart(.31,pick(40,20,10))]);h1=Polygon([(x,y) for x,y in heart(.155,pick(30,16,8))]);b.tint=(.42,.11,.05);face(b,'scrglow',F,h0.difference(h1),.012);b.tint=(.60,.36,.17);face(b,'scrglow',F,h1,.020)
        for o_,n_,c_,q in((list(h0.exterior.coords),pick(46,20,1),(.60,.05,.03),.0075),(list(h1.exterior.coords),pick(24,10,1),(.60,.04,.03),.0065)):
            L_=LineString(o_)
            for i in range(n_):p=L_.interpolate(i/n_,True);b.tint=c_;b.lathe('scrglow',F((p.x,p.y),.014),F.n,[(0,q),(.006,q*.6),(.008,0)],pick(6,4,3))
        for s in(-1,1):
            for i in range(pick(9,5,0)):
                t=i/pick(8,4,1);a=s*(.235+.022*math.sin(t*9));b.tint=(.62,.33,.10);p=F((a,-.16+.32*t),.004);q=F((s*.222+.02*s*math.sin(t*9+1),-.16+.32*t+.03),.004);b.bx('scrglow',p,(.022,.006,.020),MX.to_3x3()@Matrix.Rotation(rr(0,1.5),3,'Y'))
            b.tint=(.9,.70,.42);b.lathe('scrglow',F((s*.19,-.165),.015),D_(0,0,1),[(0,.008),(.03,.018),(.065,.016),(.08,0)],pick(8,5,4))
        # slots, name plate, copper plumbing, gauge
        for i in range(4):b.tint=(.030,.03,.045);b.bx('copper',P_(-.28+i*.12,yw+.02,3.035),(.065,.05,.085),MX.to_3x3());timber((-.34+i*.12,yw+.01,3.035),(.045,.06,.10),(.25,.14,.06),2)
        timber((.14,yw+.01,3.035),(.045,.06,.10),(.25,.14,.06),2)
        b.tint=(.46,.24,.17);b.bx('copper',P_(-.10,yw-.005,2.925),(.44,.016,.082),MX.to_3x3());b.tint=(.02,.015,.012);b.write('MECHAN 1',P_(-.10,yw-.014,2.925),D_(1,0,0),D_(0,0,1),.082,.006,'ink')
        def cp(P,r=.020):b.tint=vary(COP,.1);b.tube('copper',[P_(*p) for p in cat([tuple(p) for p in P],pick(4,2,1))],r,pick(12,6,4))
        cp([(.30,-.40,3.40),(.34,-.44,3.42),(.35,-.44,3.50),(.35,-.44,3.66)],.026);b.tint=COP;b.lathe('copper',P_(.35,-.44,3.66),D_(0,0,1),[(0,.03),(.0,.062),(.06,.008),(.07,0)],pick(16,8,5));cp([(.30,-.40,3.28),(.34,-.44,3.26),(.35,-.44,3.18),(.35,-.44,3.02),(.33,-.40,2.98)],.018)
        for z in(3.26,3.10,3.02):b.ring('copper',P_(.35,-.44,z),D_(0,0,1),.030,.008)
        b.ring('copper',P_(.35,-.475,3.14),D_(0,1,0),.040,.006);b.tint=COP;b.lathe('copper',P_(-.475,-.40,3.36),D_(0,-1,0),[(0,.045),(.03,.045),(.032,.036)],pick(18,10,6));b.tint=(.60,.58,.52);b.lathe('ink',P_(-.475,-.431,3.36),D_(0,-1,0),[(0,.037),(.001,0)],pick(18,10,6))
        b.tint=COP;b.bx('copper',P_(.575,-.06,3.02),(.02,.30,.20),MX.to_3x3());b.tint=(.02,.015,.012)
        for t_,z_ in(('CREW',3.055),('HATCH',2.985)):b.write(t_,P_(.586,-.06,z_),D_(0,1,0),D_(0,0,1),.080,.005,'ink')
    for s in(-1,1):drumW((s*.735,.05,3.36),(1,0,0),.345,.42,(0,1) if s>0 else (1,0),14,pick(28,16,9),.42)
    # left arm down, with the wrench
    ax=1.08;timber((ax-.03,.05,3.38),(.22,.34,.34),(.19,.115,.065));timber((ax,.05,3.50),(.25,.26,.10),(.34,.19,.085));boxw((ax,.05,3.09),(.19,.19,.72),2);drumW((ax,.05,2.66),(1,0,0),.178,.38,(1,1),9);boxw((ax,.05,2.28),(.19,.19,.68),2);drumW((ax,.05,1.93),(1,0,0),.11,.26,(0,0),6,10)
    for c,s in(((ax,.05,1.82),(.20,.26,.10)),((ax+.10,.05,1.67),(.06,.32,.36)),((ax-.10,.05,1.67),(.06,.32,.36)),((ax,.05,1.50),(.26,.30,.07))):timber(c,s,wt())
    L=1.10;w=.085;jaw=[]
    def jawpts(sg):  # open end, tilted like a real spanner
        c=(sg*(L-.24),0);R=.275;t0=.55*sg if 0 else .26;o=[];aa=math.atan2(0,sg)
        for i in range(pick(20,12,7)):
            a=math.radians(44)+(2*pi-math.radians(88))*i/(pick(20,12,7)-1);o.append((R*math.cos(a),R*.92*math.sin(a)))
        inn=[(R*.80,-.13),(.0,-.125),(-.07,-.06),(-.07,.06),(.0,.125),(R*.80,.13)];q=Polygon(o+inn);q=srot(q,(0 if sg>0 else 180)+17,origin=(0,0));return affine_transform(q,[1,0,0,1,c[0],0])
    W_=shapely.unary_union([box(-L+.42,-w,L-.42,w).buffer(.0),jawpts(1),jawpts(-1),Polygon([(-L+.46,-w),(-L+.33,-.16),(-L+.33,.16),(-L+.46,w)]),Polygon([(L-.46,-w),(L-.33,-.16),(L-.33,.16),(L-.46,w)])])
    a=math.radians(10);F=F2(P_(ax,.05,1.67),D_(math.sin(a),math.cos(a),0),D_(0,0,1))
    for g in polys(W_.buffer(-.012).buffer(.012)):b.tint=(.42,.405,.39);face(b,'steel',F,g,.036);face(b,'steel',F,g,-.036,True);b.tint=(.33,.31,.29);walls(b,'steel',F,g,-.036,.036,1)
    # right arm points at the silver one
    z=3.34;y0=.05;timber((-1.02,y0,z),(.20,.34,.36),(.20,.12,.065));timber((-1.10,y0,z),(.10,.25,.25),(.33,.18,.08));boxw((-1.33,y0,z),(.52,.17,.17),2) if 0 else timber((-1.33,y0,z),(.52,.17,.17),WG);drumW((-1.68,y0,z),(0,1,0),.178,.34,(1,1),9);timber((-2.02,y0,z),(.56,.17,.17),WG);drumW((-2.33,y0,z+.01),(0,1,0),.088,.24,(0,0),6,9);timber((-2.47,y0,z-.01),(.20,.24,.12),(.20,.12,.065))
    for k,(y_,l) in enumerate(((-.07,1),(.02,0),(.10,0))):
        if l:timber((-2.80,y0+y_,z+.02),(.46,.075,.075),(.42,.235,.095));b.tint=WB;b.lathe('wood',P_(-2.60,y0+y_-.05,z+.02),D_(0,1,0),[(0,0),(0,.05),(.10,.05),(.10,0)],pick(14,8,5))
        elif not FARL:
            b.tint=WB;b.lathe('wood',P_(-2.60,y0+y_-.04,z),D_(0,1,0),[(0,0),(0,.055),(.08,.055),(.08,0)],pick(14,8,5))
            for c,d in(((-2.69,z-.03),(-.55,-.30)),((-2.70,z-.14),(.30,-.55))):
                d=V((d[0],0,d[1])).normalized();p=V((c[0],y0+y_,c[1]));b.tint=vary((.36,.20,.085),.15);b.board('wood',[P_(*(p-d*.075)),P_(*(p+d*.075))],D_(0,-1,0),.085,.072)
    if not FARL:p=V((-2.50,y0-.15,z-.10));b.tint=(.36,.20,.085);b.board('wood',[P_(*p),P_(*(p+V((-.12,0,-.10))))],D_(0,-1,0),.08,.07)
    # neck, head turned towards the silver one
    boxw((0,.05,3.65),(.40,.40,.20),3);M0=MX;MX=MX@Matrix.Translation((0,.05,0))@Matrix.Rotation(math.radians(-78),4,'Z')
    w,d,z0,z1=1.02,.84,3.74,4.57;zc=(z0+z1)/2;H=(z1-z0)/2
    if FARL:b.tint=(.20,.115,.055);b.bx('wood',P_(0,0,zc),(w,d,z1-z0),MX.to_3x3())
    else:
        b.tint=WD;b.box('wood',P_(0,0,zc),(w-.02,d-.02,z1-z0-.02),MX.to_3x3(),.05)
        for x in(-1,1):   # dark rounded edges
            for y in(-1,1):b.tint=vary((.085,.05,.032),.1);b.tube('wood',[P_(x*(w/2-.035),y*(d/2-.035),z0+.03),P_(x*(w/2-.035),y*(d/2-.035),z1-.03)],.045,pick(12,7,4))
            for z in(z0,z1):b.tint=vary((.085,.05,.032),.1);b.tube('wood',[P_(x*(w/2-.035),-d/2+.035,z+(.035 if z==z0 else -.035)),P_(x*(w/2-.035),d/2-.035,z+(.035 if z==z0 else -.035))],.045,pick(12,7,4))
        for y in(-1,1):
            for z in(z0,z1):b.tint=vary((.085,.05,.032),.1);b.tube('wood',[P_(-w/2+.035,y*(d/2-.035),z+(.035 if z==z0 else -.035)),P_(w/2-.035,y*(d/2-.035),z+(.035 if z==z0 else -.035))],.045,pick(12,7,4))
        a_,h_=w/2-.055,H-.055
        inlay(F2(P_(0,-d/2+.005,zc),D_(1,0,0),D_(0,0,1)),box(-a_,-h_,a_,h_),0,.115,.012,lambda:vary(rng.choice((WB,WG,WO)),.2))
        F=F2(P_(0,d/2-.005,zc),D_(-1,0,0),D_(0,0,1));B_=box(-a_,-h_,a_,h_);di=LineString([(-a_,-h_),(a_,h_)]).buffer(.085,cap_style=2).intersection(B_);d2=LineString([(-a_,h_),(a_,-h_)]).buffer(.085,cap_style=2).intersection(B_);mid=srot(box(-.075,-.075,.075,.075),45,origin=(0,0));th=math.degrees(math.atan2(h_,a_))
        inlay(F,di.difference(mid),th,.20,.014,lambda:vary(WG,.15));inlay(F,d2.difference(di).difference(mid),-th,.20,.014,lambda:vary(WG,.15));inlay(F,mid,45,.2,.020,lambda:vary((.34,.19,.08),.1))
        for cx,cy,an in((0,1,0),(0,-1,0),(1,0,90),(-1,0,90)):
            R_=B_.difference(di).difference(d2).intersection(Polygon([(0,0),(cx*3-cy*3*a_/h_*1.0 if cy else cx*3,cy*3-(cx*3*h_/a_ if cx else 0)),(cx*3+cy*3*a_/h_ if cy else cx*3,cy*3+(cx*3*h_/a_ if cx else 0))]));t_=.13;q=Polygon([(cx*(a_-.02)-(t_ if cy else .0),cy*(h_-.0)-(t_ if cx else 0)),(cx*(a_-.02)+(t_ if cy else 0),cy*(h_-.0)+(t_ if cx else 0)),(cx*(a_-.155),cy*(h_-.125))]);inlay(F,R_.difference(q),an,.11,.012,lambda:vary(WO,.15));inlay(F,q,an,.3,.013,lambda:vary(WL,.08))
        for s in(-1,1):
            F=F2(P_(s*(w/2-.005),0,zc),D_(0,s,0),D_(0,0,1));q=d/2-.055
            for e_ in(-1,1):inlay(F,box(min(0,e_*h_),-q,max(0,e_*h_),q) if 0 else box(-q,min(0,e_*h_),q,max(0,e_*h_)),e_*48,.085,.012,lambda:vary(rng.choice((WB,WG,WL,WO,(.36,.21,.09))),.18))
            for R_,t,c in((.235,.05,WB),(.15,.05,(.33,.19,.085))):
                o=[(R_*math.cos(pi/8+pi/4*i),R_*math.sin(pi/8+pi/4*i)) for i in range(8)];G=F2(P_(s*(w/2+(.0 if R_>.2 else .05)),0,zc),D_(0,s,0),D_(0,0,1));b.tint=vary(c,.1);face(b,'wood',G,Polygon(o),t);walls(b,'wood',G,Polygon(o),0,t,9)
            timber((s*(w/2+.17),0,zc),(.20,.085,.085),(.34,.20,.09));timber((s*(w/2+.235),0,zc+.06),(.085,.085,.16),(.34,.20,.09))
        tier_=[(.62,.56,.03),(.50,.45,.03),(.34,.32,.025)];zt=z1
        for a_,c_,h_ in tier_:timber((0,0,zt+h_/2),(a_,c_,h_),wt());zt+=h_
        timber((0,0,zt+.13),(.10,.10,.28),(.36,.21,.095),2)
        # mouth
        F=F2(P_(0,-d/2-.008,zc-.245),D_(1,0,0),D_(0,0,1));mo=Polygon(rrect(.58,.15,.03,3));b.tint=(.10,.055,.035);face(b,'copper',F,mo.difference(mo.buffer(-.018)),.022);walls(b,'copper',F,mo.difference(mo.buffer(-.018)),0,.022,9);b.tint=(.010,.009,.009);face(b,'ink',F,mo.buffer(-.01),.004)
        if HQ:
            for i in range(-3,19):
                for s in(-1,1):
                    l=LineString([(-.27+i*.034,-.075),(-.27+i*.034+s*.075*1.3+(.0),.075)]).intersection(mo.buffer(-.016))
                    if l.length>.01:c=list(l.coords);b.tint=(.16,.10,.07);b.bar('copper',F(c[0],.010),F(c[-1],.010),.006,.004)
    for s in(-1,1):cage((s*(w/2+.235),0,zc+.17 if not FARL else zc+.1),1.05)
    cage((0,0,z1+.375),1.15)
    for s in(-1,1):   # eyes: short barrels with a copper lamp inside
        x=s*.265;R=.225;y=-d/2;n=pick(22,12,8);ec=V((x,y,zc+.145))
        if not FARL:
            for i in range(n):
                t=2*pi*i/n;nn=V((math.cos(t),0,math.sin(t)));q=ec+nn*(R-.022);b.tint=wt(.2);b.board('wood',[P_(*(q)),P_(*(q+V((0,-.20,0))))],D_(*nn),2*R*math.sin(pi/n)*.99,.03)
        else:lathe('wood',P_(*ec),D_(0,-1,0),[(0,R),(.20,R)],8,WB)
        b.tint=vary((.20,.085,.05),.1);lathe('wood',P_(x,y-.20,ec.z),D_(0,-1,0),[(0,R*1.02),(.025,R*1.02),(.025,R*.70),(-.04,R*.68)],pick(36,18,9),vary((.20,.085,.05),.1))
        lathe('copper',P_(x,y-.20,ec.z),D_(0,-1,0),[(-.03,R*.68),(-.07,R*.60),(-.07,R*.52),(-.11,R*.44),(-.14,R*.30)],pick(30,14,8),COP);b.tint=(.85,.56,.26);b.lathe('amberglow',P_(x,y-.20,ec.z),D_(0,-1,0),[(-.135,R*.34),(-.06,R*.26),(-.03,0)],pick(20,10,6))
    MX=M0
SEP=3.72
setp(Matrix.Translation((-SEP,0,0)));silver();setp(Matrix.Translation((SEP,0,0)));wooden()
# ---- the crate with spare parts and the folding sign
setp(Matrix.Translation((5.4,-4.6,0))@Matrix.Rotation(-.5,4,'Z'))
def crate():
    w,d,h=1.35,1.20,1.25;PN=(.56,.38,.195)
    for s in(-1,1):
        for F,a in((F2(P_(0,s*(d/2-.03),h/2),D_(-s,0,0),D_(0,0,1)),w/2),(F2(P_(s*(w/2-.03),0,h/2),D_(0,s,0),D_(0,0,1)),d/2)):
            b.tint=vary(PN,.04);H=[Point(-a+.20+(2*a-.40)*i/6,h/2-.20).buffer(.026,4) for i in range(7)] if HQ else [];face(b,'pine',F,box(-a,-h/2,a,h/2).difference(shapely.unary_union(H)) if H else box(-a,-h/2,a,h/2),0)
            if FARL:continue
            for c,e in(((0,h/2-.05),(2*a+.03,.10)),((0,-h/2+.05),(2*a+.03,.10)),((a-.05,0),(.10,h-.2)),((-a+.05,0),(.10,h-.2))):
                p=F(c,.016);b.tint=vary((.60,.42,.22),.08);u=F.x if e[0]>e[1] else F.y;l=max(e);b.board('pine',[p-u*l/2,p+u*l/2],F.n,min(e),.034)
            b.tint=(.030,.022,.016)
            for t_,y_,sz in(('MECHAN INC.',.09,.135),('FOR ALL OF YOUR ROBOT NEEDS!',-.01,.052),('SPARE PARTS',-.11,.105)):
                an=.12;ux=F.x*math.cos(an)+F.y*math.sin(an);uy=F.y*math.cos(an)-F.x*math.sin(an);b.write(t_,F((0,0),.003)+uy*y_,ux,uy,sz,.002,'ink')
            if HQ:b.tint=(.012,.010,.009);[b.lathe('ink',F((-a+.20+(2*a-.40)*i/6,h/2-.20),-.02),F.n,[(0,.03),(.001,0)],8) for i in range(7)]
    b.tint=(.60,.42,.22);b.bx('pine',P_(0,0,h),(w+.02,d+.02,.05),MX.to_3x3())
    if not FARL:
        for x in(-1,1):
            for y in(-1,1):b.tint=(.05,.05,.055);b.box('ink',P_(x*(w/2-.07),y*(d/2-.07),h+.04),(.17,.17,.05),MX.to_3x3(),.015)
crate()
setp(Matrix.Translation((-5.9,-3.4,0))@Matrix.Rotation(.25,4,'Z'))
def sign():
    OR_=(.56,.32,.115);w0,w1,h,sp=.62,.44,1.0,.36
    for s in(-1,1):
        n_=V((0,s,sp/h)).normalized();F=F2(P_(0,s*sp,0),D_(-s,0,0),D_(0,-s*sp,h));L=math.hypot(h,sp);pl=Polygon([(-w0,0),(-w0+.14,0),(-w0+.20,.07),(w0-.20,.07),(w0-.14,0),(w0,0),(w1,L),(-w1,L)]);b.tint=vary(OR_,.05);face(b,'pine',F,pl,.0);face(b,'pine',F,pl,-.018,True);walls(b,'pine',F,pl,-.018,0,9)
        if FARL:continue
        b.tint=(.030,.027,.025);face(b,'ink',F,Polygon([(-.565,.36),(.565,.36),(.53,.58),(-.53,.58)]),.003)
        for t_,y_,sz,c in(('NOT DESIGNED FOR CLIMBING',.635,.060,(.03,.025,.02)),('ABCDEFGHIJKLM',.525,.070,OR_),('NOPQRSTUVWXYZ',.415,.070,OR_),('MECHAN 1 WILL BURN',.285,.070,(.03,.025,.02)),('THURSDAY AT 10:30 PM',.165,.070,(.03,.025,.02))):b.tint=c;b.write(t_,F((0,y_),.004),F.x,F.y,sz,.002,'ink')
        b.tint=(.15,.085,.05);face(b,'pine',F,box(-.25,.69,.25,1.0).difference(box(-.215,.725,.215,.965)),.02);b.tint=(.42,.47,.50);face(b,'ink',F,box(-.215,.84,.215,.965),.006);b.tint=(.45,.27,.13);face(b,'ink',F,box(-.215,.725,.215,.84),.006);b.tint=(.04,.03,.03);b.write('1000 & 1',F((.06,.935),.008),F.x,F.y,.055,.002,'ink')
        for x in(-.16,.16):b.tint=(.03,.03,.03);P=[F((x,L-.02),.0),F((x,L+.16),.02),F((x,L+.22),.10),F((x,L+.20),.17)];b.tube('ink',[V(p) for p in cat([tuple(p) for p in P],pick(4,2,1))],.007,pick(6,4,3));b.lathe('ink',P[-1],(P[-1]-P[-2])+F.y*-.1,[(-.03,0),(-.02,.022),(.05,.036),(.05,.030)],pick(12,7,4));b.tint=(.8,.66,.42);b.lathe('amberglow',P[-1],(P[-1]-P[-2])+F.y*-.1,[(.045,.030),(.046,0)],pick(12,7,4))
sign()
setp(Matrix.Identity(4))
if not FARL:   # small spotlights round the feet
    for x,y in((-5.2,-1.7),(-2.3,-1.8),(2.3,-1.6),(5.1,-1.7),(-3.7,1.7),(3.7,1.6)):
        b.tint=(.06,.05,.045);b.tube('ink',[V((x,y,-.02)),V((x,y,.09))],.008,pick(6,4,3));b.box('ink',V((x,y,.11)),(.12,.07,.045),None,.01)
save('robots',(b,'body'))
