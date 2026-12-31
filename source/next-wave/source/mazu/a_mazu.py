# The temple of Mazu, Goddess of the Empty Sea (Dream Community and The Department of Public Arts, 2015).
# Sizes from two photos solved together (mz/fit2.py): columns 5.47, eaves 6.85 and petals from the middle, eaves 4.41 up, tip of the lotus 11.4. Front -y, z up
from nwlib import *
import json
random.seed(108);TAU=2*pi;Z=V((0,0,1))
NEW=dict(wav=(1,1,1),perf=(.30,.28,.235),pA=(1,1,1),pB=(1,1,1),pC=(1,1,1),lan=(1,1,1),box=(1,1,1),led=(1,1,1),stl=(.46,.43,.385),dst=(.46,.43,.385),pnt=(.78,.78,.78));MEAN.update(NEW)
for k_ in NEW:mm(k_,(1,1,1),.5)
B0=K()
RED=(.37,.205,.140);RD2=(.42,.265,.190);GRN=(.45,.52,.34);DRK=(.075,.066,.052);PLY=(.24,.215,.165);DUST=(.43,.345,.24);ROP=(.42,.29,.12);PLK=(.36,.30,.23)
RC,RE,ZE,D0=5.47,6.85,4.41,1.22;RD=6.92;ZR=6.86;RR=.98
cs=lambda a:V((math.cos(a),math.sin(a),0))
CA=lambda k:math.radians(-90+22.5+45*k)      # corner k, 0 = front right, going round to the right
SA=lambda k:math.radians(-90+45*k)           # side k, 0 = front (stairs), 2 = right (pier), 6 = left (pier)
co=lambda R,k,z:V((R*math.cos(CA(k)),R*math.sin(CA(k)),z))
def q4(m,a,b,c,d,uv,t=(1,1,1),up=None):  # one flat sheet, corners in turn; up: a direction it must look towards
    n=(b-a).cross(c-a);P=[a,b,c,d]
    if up is not None and n.dot(up)<0:P=P[::-1];uv=uv[::-1]
    B0.tint=t;B0.add(m,P,[(0,1,2,3)],uv,False)
def tb(a,b,w,h=None,t=RED,up=(0,0,1),m='wood',f=.12):  # timber
    B0.tint=vary(t,f);a,b=V(a),V(b);up=V(up)
    if FARL:B0.bar(m,a,b,w,h or w,up=up);return
    d=(b-a).normalized();up=up if abs(up.dot(d))<.95 else V((1,0,0));B0.board(m,[a,b],up,w,h or w)
def poly(m,P,t,n):  # flat many-sided sheet looking along n
    P=[V(p) for p in P];a=sum(((P[i]-P[0]).cross(P[(i+1)%len(P)]-P[0]) for i in range(len(P))),V((0,0,0)));P=P if a.dot(V(n))>0 else P[::-1];x=(P[1]-P[0]).normalized();y=V(n).normalized().cross(x);B0.tint=t;B0.add(m,P,[tuple(range(len(P)))],[((p-P[0]).dot(x),(p-P[0]).dot(y)) for p in P],False)
def slab(m,P,t,n,th):  # sheet with thickness
    n=V(n).normalized();P=[V(p) for p in P];poly(m,[p+n*th/2 for p in P],t,n)
    if FARL:poly(m,[p-n*th/2 for p in P],t,-n);return
    poly(m,[p-n*th/2 for p in P],t,-n);c=sum(P,V((0,0,0)))/len(P)
    if HQ:
        for i in range(len(P)):
            a,b=P[i],P[(i+1)%len(P)];q4(m,a+n*th/2,b+n*th/2,b-n*th/2,a-n*th/2,[(0,0),((b-a).length,0),((b-a).length,th),(0,th)],t,(a+b)/2-c)
# ---- platform: planks on posts, dark netting round the foot
ap=RD*math.cos(pi/8)
def octx(y):  # half width of the eight-sided floor at y
    s=RD*math.sin(pi/8);y=abs(y);return ap if y<=s else max(0,ap-(y-s))
if FARL:poly('wood',[co(RD,k,D0) for k in range(8)],PLK,Z)
else:
    w=pick(.145,.58,1);n=int(2*ap/w);w=2*ap/n
    for i in range(n):
        a=-ap+i*w;b=a+w-pick(.007,.0,0);t=vary(PLK,.10);ha,hb=octx(a),octx(b);q4('wood',V((-ha,a,D0)),V((ha,a,D0)),V((hb,b,D0)),V((-hb,b,D0)),[(-ha+i,0),(ha+i,0),(hb+i,w),(-hb+i,w)],t,Z)
for k in range(8):
    a,b=co(RD,k-1,D0-.125),co(RD,k,D0-.125);tb(a,b,.25,.05,RD2,cs(SA(k)))
    o=cs(SA(k))*-.30;q4('perf',co(RD-.32,k-1,0),co(RD-.32,k,0),co(RD-.32,k,D0-.1),co(RD-.32,k-1,D0-.1),[(0,0),(5.2,0),(5.2,1.1),(0,1.1)],(.105,.088,.062),cs(SA(k)))
    if not FARL:
        for u in(0,.5) if k%2 or k==4 else(0,):p=a.lerp(b,u)*.985;tb((p.x,p.y,0),(p.x,p.y,D0-.02),.13,.13,RED,cs(SA(k)))
# ---- columns: two timbers side by side in each corner, a gilded band of fish scales on the front of each
def post(p,n,z0,z1,w=.17,d=.15,band=True,t=RED):
    p=V(p);n=V(n).normalized();x=Z.cross(n);tb(p+Z*z0,p+Z*z1,w,d,t,n)
    if band and not FARL:
        L=z1-z0;o=n*(d/2+.008);h=w*.31;u0=random.random();v0,v1=(.822,.908) if random.random()<.5 else(.912,.998)
        q4('wav',p+o+x*-h+Z*z0,p+o+x*h+Z*z0,p+o+x*h+Z*z1,p+o-x*h+Z*z1,[(u0,v0),(u0,v1),(u0+L/1.15,v1),(u0+L/1.15,v0)],(1,1,1),n)
        if HQ:
            for s in(-1,1):tb(p+o+x*s*(h+.016)+Z*z0,p+o+x*s*(h+.016)+Z*z1,.032,.03,RD2,n)
ZT=4.20
for k in range(8):
    c=co(RC,k,0)
    for s in(k,k+1):  # one timber along each of the two sides that meet here
        n=cs(SA(s));al=Z.cross(n)*(1 if s==k+1 else -1);al=al if al.dot(cs(CA(k)))<0 else -al;post(c+al*.11-n*.09,n,D0,ZT)
    i=co(3.35,k,0);r=cs(CA(k));t_=Z.cross(r)
    post(i,-r,D0,4.75,.16,.16);post(i+r*.12,r,D0,4.75,.14,.10,not FARL)
    if not FARL:tb(co(RC-.1,k,4.02),co(1.0,k,4.02+1.35*pick(1,1,1)*.72),.10,.19,RED,Z);tb(co(3.35,k-1,3.98),co(3.35,k,3.98),.08,.16,RED)
# ---- upper beams, the cut-out friezes and the wave panels between the columns
for k in range(8):
    n=cs(SA(k));a,b=co(RC,k-1,0),co(RC,k,0);x=(b-a).normalized();a=a+x*.21;b=b-x*.21;m=(a+b)/2;o=n*-.09
    tb(co(RC,k-1,4.29),co(RC,k,4.29),.19,.12,RED,n)
    if FARL:q4('flat',a+o+Z*3.62,b+o+Z*3.62,b+o+Z*4.2,a+o+Z*4.2,[(0,0)]*4,(.20,.15,.09),n);q4('flat',b+o*1.1+Z*3.62,a+o*1.1+Z*3.62,a+o*1.1+Z*4.2,b+o*1.1+Z*4.2,[(0,0)]*4,(.10,.075,.05),-n)
    else:
        for z,h in((4.17,.05),(3.61,.075)):tb(a+o+Z*z,b+o+Z*z,h,.075,RD2,n)
        tb(m+o+Z*3.62,m+o+Z*4.17,.05,.07,RD2,n)
        for p,q in((a,m),(m,b)):
            p=p+x*.02;q=q-x*.02;f=random.random()<.5
            for e,s in((.014,1),(-.014,-1)):
                uv=[(0,.572),(1,.572),(1,.798),(0,.798)]
                if HQ:q4('wav',p+o+n*e+Z*3.64,q+o+n*e+Z*3.64,q+o+n*e+Z*4.15,p+o+n*e+Z*4.15,uv,(1,1,1) if s>0 else(.62,.6,.58),n*s)
                else:q4('wav',p+o+n*e+Z*3.64,q+o+n*e+Z*3.64,q+o+n*e+Z*4.15,p+o+n*e+Z*4.15,uv,(.185,.135,.075),n*s)
            if NEAR:  # a few ribs so that it still reads as a lattice from further off
                for r in range(4):
                    for i in range(6):
                        c=p.lerp(q,(i+.5+.5*(r%2))/6.5)+o+n*.03+Z*(3.63+r*.125);R=.155;P=[c+x*(math.cos(j*pi/4)*R*g)+Z*(math.sin(j*pi/4)*R*g*.95) for g in(1,.78) for j in range(5)];B0.tint=(.44,.32,.17);B0.add('flat',P,[(j,j+1,6+j,5+j) for j in range(4)],None,False)
    if k in(0,2,6):continue
    zb,zt=D0+.10,D0+1.02;p0=n*-.06
    tb(a+p0+Z*(zt+.02),b+p0+Z*(zt+.02),.11,.06,RD2,Z);tb(a+p0+Z*zb,b+p0+Z*zb,.05,.07,RD2,n)
    if not FARL:
        for u in(0,.5,1):p=a.lerp(b,u)+p0;tb(p+Z*zb,p+Z*zt,.05,.075,RD2,n)
        if HQ:
            for j in range(5):p=a.lerp(b,(j+.5)/5)+p0;tb(p+Z*D0,p+Z*zb,.05,.05,RD2,n)
        o2=-n;tb(a-n*.42+Z*(D0+.44),b-n*.42+Z*(D0+.44),.38,.05,RED,Z);tb(a-n*.30+Z*(D0+.21),b-n*.30+Z*(D0+.21),.30,.04,DRK,n)  # bench inside
    f=random.random()
    for i,(p,q) in enumerate(((a,m),(m,b))):
        for e,s in((.012,1),(-.012,-1)):
            u=f+i*.5;q4('wav',p+p0+n*e+Z*zb,q+p0+n*e+Z*zb,q+p0+n*e+Z*zt,p+p0+n*e+Z*zt,[(u,.003),(u+1,.003),(u+1,.547),(u,.547)],((1,1,1) if s>0 else(.7,.7,.7)) if HQ else(.36,.27,.155),n*s)
# ---- eight-sided windows: frames between the outer and the inner columns, closed in the corners with dark board
if not FARL:
  for k in range(8):
    r=cs(CA(k));n=Z.cross(r);o=co(3.47,k,D0+.24);W,H=RC-3.47-.18,2.16;P=lambda u,v:o+r*(u*W)+Z*(v*H)
    X=[0,.075,.29,.71,.925,1];Y=[0,.075,.29,.68,.90,1]
    O=[(X[2],Y[1]),(X[3],Y[1]),(X[4],Y[2]),(X[4],Y[3]),(X[3],Y[4]),(X[2],Y[4]),(X[1],Y[3]),(X[1],Y[2])]
    for i in range(8):a,b=P(*O[i]),P(*O[(i+1)%8]);tb(a,b,.045,.065,RD2,n)
    for a,b in(((0,0),(1,0)),((0,1),(1,1)),((0,0),(0,1)),((1,0),(1,1)),((X[2],Y[4]),(X[2],1)),((X[3],Y[4]),(X[3],1)),((0,Y[3]),(X[1],Y[3])),((1,Y[3]),(X[4],Y[3])),((0,Y[2]),(X[1],Y[2])),((1,Y[2]),(X[4],Y[2]))):tb(P(*a),P(*b),.045,.055,RD2,n)
    for q in([(0,1),(X[2],1),(X[2],Y[4]),(X[1],Y[3]),(0,Y[3])],[(1,1),(X[3],1),(X[3],Y[4]),(X[4],Y[3]),(1,Y[3])],[(0,0),(X[2],0),(X[2],Y[1]),(X[1],Y[2]),(0,Y[2])],[(1,0),(X[3],0),(X[3],Y[1]),(X[4],Y[2]),(1,Y[2])]):slab('wood',[P(*p) for p in q],vary(PLY,.12),n,.018)
# ---- the shaft in the middle: dark boards, niches of light, a shelf with incense
for k in range(8):
    n=cs(SA(k));a,b=co(.98,k-1,0),co(.98,k,0);x=(b-a).normalized();m=(a+b)/2;q4('wood',a+Z*D0,b+Z*D0,b+Z*6.2,a+Z*6.2,[(0,0),(0,.75),(5,.75),(5,0)],vary((.062,.058,.047),.15),n)
    if FARL:continue
    tb(a+Z*D0,a+Z*5.3,.10,.05,RED,cs(CA(k-1)));tb(m+n*.012+Z*(D0+2.35),m+n*.012+Z*(D0+2.45),.70,.025,RED,n)
    if k%2==0:
        c=m+n*.02
        slab('wood',[c+x*sx*.31+Z*(D0+z) for sx,z in((-1,1.12),(1,1.12),(1,2.28),(-1,2.28))],(.12,.115,.095),n,.02)
        for i in range(5):
            for j in range(6):
                w,h=.044,.066;p=c+n*.013+x*((i-2)*.115)+Z*(D0+1.22+j*.18);A_=[(-w,-h+.02)]+[(w,-h+.02)]+([(w,h*.6),(w*.6,h),(-w*.6,h),(-w,h*.6)] if HQ else [(w,h),(-w,h)]);poly('led',[p+x*u+Z*(v+.03) for u,v in A_],(.55,.50,.62),n)
        tb(m+n*.19-x*.44+Z*(D0+.96),m+n*.19+x*.44+Z*(D0+.96),.36,.05,RED,Z)
        if HQ:
            tb(m+n*.03-x*.3+Z*(D0+.1),m+n*.30-x*.30+Z*(D0+.94),.05,.05,RED,x);tb(m+n*.03+x*.3+Z*(D0+.1),m+n*.30+x*.30+Z*(D0+.94),.05,.05,RED,x)
            B0.tint=(.30,.19,.06);B0.lathe('stl',m+n*.2+Z*(D0+.985),Z,[(0,.05),(.02,.075),(.08,.085),(.10,.095),(.105,.08)],14)
            for i in range(5):B0.tint=(.33,.10,.05);B0.tube('wood',[m+n*(.2+rr(-.04,.04))+x*rr(-.04,.04)+Z*(D0+1.06),m+n*(.2+rr(-.06,.06))+x*rr(-.06,.06)+Z*(D0+1.34)],.003,3)
# ---- roof: courses of sage green shingles, brown boards along the eaves, rafters under them
sl=math.hypot(RE-RR,ZR-ZE);NC=pick(30,30,1)
RP=lambda k,u,v,l=0:(co(RE,k-1,ZE).lerp(co(RR,k-1,ZR),v)).lerp(co(RE,k,ZE).lerp(co(RR,k,ZR),v),u)+RN(k)*l
def RN(k):a,b,c=co(RE,k-1,ZE),co(RE,k,ZE),co(RR,k,ZR);n=(b-a).cross(c-a).normalized();return n if n.z>0 else -n
for k in range(8):
    N=RN(k)
    if FARL:q4('flat',RP(k,0,0,.05),RP(k,1,0,.05),RP(k,1,1,.05),RP(k,0,1,.05),[(0,0)]*4,tuple(v*.92 for v in(.31,.335,.22)),N)
    else:
        for i in range(NC):
            v0,v1=i/NC,(i+1)/NC+.02;wd=(RP(k,1,v0)-RP(k,0,v0)).length;m=max(1,round(wd/.33)) if HQ else 1;off=.5*(i%2)
            for j in range(m+(1 if HQ and off else 0)):
                u0=max(0,(j-off)/m);u1=min(1,(j+1-off)/m)
                if u1<=u0:continue
                e=random.random();t=vary(GRN,.13);w=min(1,max(0,.18+.25*random.random()+(.25 if random.random()<.12 else 0)));t=tuple(a*(1-w)+b*w for a,b in zip(t,DUST));g=pick(.004,0,0)/max(wd,.1);ov=.012 if v0==0 else 0
                l0=.062+(rr(-.006,.008) if HQ else 0);l1=.022;a,b,c,d=RP(k,u0+g,v0-ov,l0),RP(k,u1-g,v0-ov,l0+(rr(-.006,.006) if HQ else 0)),RP(k,min(1,u1-g),min(1,v1),l1),RP(k,u0+g,min(1,v1),l1);q4('wood',a,b,c,d,[(e*3,0),(e*3,wd/m),(e*3+.24,wd/m),(e*3+.24,0)],t,N)
                q4('wood',a,b,b-N*.034,a-N*.034,[(e*3,0),(e*3+wd/m,0),(e*3+wd/m,.034),(e*3,.034)],tuple(x*.72 for x in t),cs(SA(k)))
        a,b=RP(k,0,0,0),RP(k,1,0,0)
    q4('wood' if not FARL else 'flat',RP(k,0,0,0),RP(k,1,0,0),RP(k,1,1,0),RP(k,0,1,0),[(0,0),(5.2,0),(3,6),(2,6)],(.13,.075,.05),-N)   # boards seen from below
    x=(RP(k,1,0)-RP(k,0,0)).normalized();tb(RP(k,0,0,-.075)+cs(SA(k))*.02,RP(k,1,0,-.075)+cs(SA(k))*.02,.17,.045,RD2,cs(SA(k))*.92+Z*-.38)
    if not FARL:
        for i in range(pick(8,4,0)):   # rafters
            u=(i+.5)/pick(8,4,1);p=RP(k,u,0,-.09);q=p+(RP(k,.5,1)-RP(k,.5,0))*.985
            t_=min(1,.02+min(u,1-u)/.5*1.0);q=p+(q-p)*min(.97,min(u,1-u)*2*1.17+.0)
            if (q-p).length>.4:tb(p,q,.14,.045,RED,Z.cross(cs(SA(k))))
        tb(co(RE-.05,k,ZE-.12),co(1.0,k,ZR-.12),.07,.17,RED,Z)
B0.tint=(.10,.072,.052);B0.lathe('wood',V((0,0,ZR-.12)),Z,[(0,RR*.94),(.02,RR*.98),(.30,RR*.98),(.34,RR*.9),(.36,0)],pick(8,8,8))
# ---- the lotus: three rings of eight petals, hulls of cloth on ribs with pink veins
PET=[('pA',0,2.61,11.37,.62,1.66,.44,2.35),('pB',.5,3.55,9.96,.70,1.66,.46,1.55),('pC',0,4.02,8.29,.74,1.74,.44,.62)]
def petal(m,az,rt,zt,r0,w,dep,lift):
    ax=cs(az);sd=Z.cross(ax);z0=7.02;p0=V((r0,z0));p3=V((rt,zt));d=p3-p0;L=d.length;nn=V((d.y,-d.x)).normalized()   # nn: outwards
    p1=p0+V((1,.55 if m!='pC' else .12)).normalized()*L*.40+nn*L*.12;p2=p3-(d.normalized()*.86+V((-.30,.75))*.5).normalized()*L*.34+nn*L*.075
    nu,nv=pick(16,18,4),pick(18,8,4);C=lambda t:p0*(1-t)**3+p1*3*t*(1-t)**2+p2*3*t*t*(1-t)+p3*t**3
    prof=lambda t:float(np.interp(t,[0,.08,.2,.35,.5,.65,.8,.9,.96,1],[.36,.58,.86,1,1,.90,.68,.44,.25,.015]))
    us=[i/nu for i in range(nu+1)]
    if NEAR:us=[0,.045,.115,.15,.21,.245,.305,.34,.40,.43,.485,.515,.57,.60,.66,.695,.755,.79,.85,.885,.955,1]
    vs=[(j/nv)**.92 for j in range(nv+1)];G=[]
    for v in vs:
        c=C(v);t=(C(min(1,v+.01))-C(max(0,v-.01))).normalized();on=V((t.y,-t.x));W=w*prof(v)/2;R=[]
        for u in us:
            s=(u-.5)*2;q=c-on*(dep*prof(v)*abs(s)**2.1*(1-.25*v));R.append(ax*q.x+Z*q.y+sd*(s*W*(1-.06*abs(s)**4)))
        G.append(R)
    n=len(us)
    if HQ:
        B0.tint=(1,1,1);B0.add(m,[p for R in G for p in R],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(nv) for i in range(n-1)],[(u,v) for v in vs for u in us],True)
        for i in(0,n-1):   # a thick rim
            for j in range(nv):
                a,b=G[j][i],G[j+1][i];o=(G[j][n//2]-a).normalized()*0+ax*-.0;h=(ax*.35-Z*.9)*.035;q4(m,a,b,b-h,a-h,[(.01,vs[j]),(.01,vs[j+1]),(.02,vs[j+1]),(.02,vs[j])],(1,1,1))
    else:
        cr=(.735,.685,.58);pk=(.60,.16,.17)
        for i in range(n-1):
            strip=NEAR and i%2==1 and 0<i<n-2;edge=i in(0,n-2)
            for j in range(nv):
                v=(vs[j]+vs[j+1])/2;f=(1 if v>.9 else min(1,max(0,(v-.42)/.18))*.8 if strip else min(1,max(0,(v-.12)/.4))*.9 if edge and NEAR else .25*max(0,v-.55)*2 if FARL else 0);dk=1-.25*max(0,1-v/.2)
                B0.tint=tuple((a*(1-f)+b*f)*dk for a,b in zip(cr,pk));B0.add(m,[G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]],[(0,1,2,3)],[(us[i],vs[j]),(us[i+1],vs[j]),(us[i+1],vs[j+1]),(us[i],vs[j+1])],True)
for m,ph,rt,zt,r0,w,dep,lift in PET:
    for i in range(8):petal(m,math.radians(-90+45*(i+ph)),rt+rr(-.06,.06),zt+rr(-.05,.05),r0,w,dep,lift)
if not FARL:B0.tint=(.10,.08,.06);B0.tube('wood',[V((0,0,7)),V((0,0,8.6))],.14,8)
# ---- rope rails. Posts with a chamfered head, the rope runs through them
PST0={}
def rpost(p,h=1.07,w=.095,big=False):
    p=V(p);key=(round(p.x*4),round(p.y*4),round(p.z*4))
    if key in PST0:return PST0[key]
    PST0[key]=p+Z*(h-.10);t=vary(RD2,.14);tb(p-Z*.18,p+Z*h,w,w,t,(0,1,0))
    if HQ:B0.tint=t;B0.lathe('wood',p+Z*h,Z,[(0,w*.70),(.022,w*.45),(.022,0)],4,(1,1,0));B0.tint=DRK;B0.ball('wood',p+Z*(h-.10),w*.24,5)
    return p+Z*(h-.10)
def rail(P,h=1.07,w=.095,sag=.05):
    Q=[rpost(p,h,w) for p in P]
    for a,b in zip(Q,Q[1:]):B0.tint=vary(ROP,.1);B0.rope([a,b],.0135 if not NEAR else .017,sag)
    return Q
HW=1.86;PW=.92   # half width of the stairs, of the piers
ed=RD-.10
for k in range(8):
    a,b=co(ed,k-1,D0),co(ed,k,D0);L=(b-a).length;x=(b-a)/L;m=(a+b)/2
    g=HW if k==0 else PW if k in(2,6) else 0
    if g:rail([a,m-x*(g+.03)] if k else [a.lerp(m-x*(g+.02),.0),m-x*(g+.02)]);rail([m+x*(g+.03),b])
    else:rail([a.lerp(b,i/3) for i in range(4)])
# ---- stairs with the ramp in the middle
SN=9;SL=3.55;y1=-ap;RW=.62
for i in range(SN):
    z=D0*(SN-i-1)/SN;zt=D0*(SN-i)/SN-.0;y=y1-SL*(i)/SN;yb=y-SL/SN
    if i==0:continue
    for s in(-1,1):
        if FARL:continue
        t=vary(PLK,.10);a,b=s*RW,s*HW;tb((a,(y+yb)/2-.0,zt-.02),(b,(y+yb)/2,zt-.02),SL/SN+.03,.04,t,Z);q4('wood',V((a,yb+.01,z)),V((b,yb+.01,z)),V((b,yb+.01,zt-.03)),V((a,yb+.01,zt-.03)),[(0,0),(1.2,0),(1.2,.13),(0,.13)],vary((.20,.13,.085),.1),(0,-1,0))
q4('wood',V((-RW,y1,D0+.012)),V((RW,y1,D0+.012)),V((RW,y1-SL-.12,.012)),V((-RW,y1-SL-.12,.012)),[(0,0),(0,1.2),(3.7,1.2),(3.7,0)],(.40,.34,.26),Z)
for s in(-1,1):
    if FARL:q4('flat',V((s*RW,y1,D0)),V((s*HW,y1,D0)),V((s*HW,y1-SL,.0)),V((s*RW,y1-SL,.0)),[(0,0)]*4,(.28,.22,.16),Z)
    n=V((s,0,0));poly('wood',[(s*HW,y1,0),(s*HW,y1,D0-.02),(s*HW,y1-SL,0)],RED,n);tb((s*(HW+.03),y1,D0-.05),(s*(HW+.03),y1-SL,-.02),.12,.05,RD2,n)
    P=[V((s*(HW+.10),y1-SL*u,D0*(1-u))) for u in(.10,.42,.74,1.04)]
    Q=[rpost(p,1.07 if i<3 else 1.14,.10 if i<3 else .15) for i,p in enumerate(P)]
    for a,b in zip(Q,Q[1:]):B0.tint=ROP;B0.rope([a,b],.016,.10)
    if HQ:  # a fat knot on the last post
        c=Q[-1]+V((0,-.085,.02));B0.tint=ROP
        B0.tube('rope',cat([c+V((.0,.03,.02)),c+V((.05,-.02,-.05)),c+V((-.03,-.05,-.12)),c+V((-.06,0,-.05)),c+V((.02,-.05,.0)),c+V((.06,-.03,-.12)),c+V((0,-.02,-.20)),c+V((.01,0,-.36)),c+V((-.03,-.03,-.44)),c+V((.04,-.05,-.50)),c+V((.02,0,-.58)),c+V((.03,0,-.70))],4),.019,7)
# ---- two piers, each to a small island
IX=ap+6.1+1.75;IR=1.98
for s in(-1,1):
    x0,x1=s*ap,s*(ap+6.12);nb=pick(42,14,1)
    for i in range(nb):
        a=x0+(x1-x0)*i/nb;b=x0+(x1-x0)*(i+pick(.95,1,1))/nb;t=vary(PLK,.12);q4('wood',V((a,-PW,D0+.004)),V((b,-PW,D0+.004)),V((b,PW,D0+.004)),V((a,PW,D0+.004)),[(i,0),(i,.14),(i+1.84,.14),(i+1.84,0)],t,Z)
    for y in(-PW,PW):tb((x0,y,D0-.09),(x1,y,D0-.09),.19,.05,RD2,(0,1,0))
    if not FARL:
        for i in range(4):
            x=x0+(x1-x0)*(i+.35)/3.7;A,B_=V((x,-PW+.07,0)),V((x,PW-.07,0))
            for p in(A,B_):tb(p,p+Z*(D0-.02),.10,.10,RED,(1,0,0))
            tb(A+Z*.18,B_+Z*1.02,.09,.035,RED,(1,0,0));tb(A+Z*1.02,B_+Z*.18,.09,.035,RED,(1,0,0))
    for y in(-PW,PW):rail([(x0+(x1-x0)*u,y,D0) for u in(.10,.40,.70,.985)])
    c=V((s*IX,0,D0));io=lambda k,R,z=0:c+V((R*math.cos(CA(k)),R*math.sin(CA(k)),z))
    if FARL:poly('wood',[io(k,IR) for k in range(8)],PLK,Z)
    else:
        ia=IR*math.cos(pi/8);w=pick(.14,.46,1);n=int(2*ia/w);w=2*ia/n
        for i in range(n):
            a=-ia+i*w;b=a+w-pick(.006,0,0);sg=IR*math.sin(pi/8);hx=lambda q:ia if abs(q)<=sg else ia-(abs(q)-sg);q4('wood',c+V((a,-hx(a),0)),c+V((b,-hx(b),0)),c+V((b,hx(b),0)),c+V((a,hx(a),0)),[(i,0),(i,w),(i+3,w),(i+3,0)],vary(PLK,.1),Z)
    for k in range(8):
        a,b=io(k-1,IR,-.10),io(k,IR,-.10);tb(a,b,.20,.05,RD2,cs(SA(k)))
        if not FARL:p=io(k,IR-.12);tb((p.x,p.y,0),(p.x,p.y,D0-.02),.10,.10,RED,(1,0,0))
        if NEAR or HQ:a,b=io(k-1,IR-.12),io(k,IR-.12);tb((a.x,a.y,.18),(b.x,b.y,1.0),.08,.03,RED,cs(SA(k)))
    go=6 if s>0 else 2;P=[io(k,IR-.09) for k in range(8)];ex=(2 if s>0 else 6)
    R=[k for k in range(8)]
    for k in range(8):
        if k==go or (s<0 and k==ex):continue
        B0.tint=ROP
        if not(FARL):B0.rope([P[k-1]+Z*.97,P[k]+Z*.97],.0135 if HQ else .017,.05)
    for p in P:rpost(p)
    if s<0:   # a short stair at the end of the left pier
        for i in range(5):z=D0*(5-i)/6;tb((c.x-IR*.92-.16-.27*i,-.62,z),(c.x-IR*.92-.16-.27*i,.62,z),.29,.045,PLK,Z)
        for y in(-.64,.64):tb((c.x-IR*.9,y,D0-.12),(c.x-IR*.92-1.62,y,-.02),.20,.05,RED,(0,1,0))
# ---- the gate: two pairs of tall posts under a hipped roof, lower wings to both sides, plank doors standing open
GY=-18.4
def hip(cx,cy,z,hx,hy,rise,rx,cr):  # small hipped roof, courses of the same shingles
    P=[V((cx+sx*hx,cy+sy*hy,z)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))];T=[V((cx+sx*rx,cy,z+rise)) for sx in(-1,1,1,-1)]
    for i in range(4):
        a,b,c,d=P[i],P[(i+1)%4],T[(i+1)%4],T[i];n=(b-a).cross(((c+d)/2)-a).normalized();n=n if n.z>0 else -n;m=pick(cr,cr//2,1)
        for j in range(m):
            v0,v1=j/m,(j+1)/m;e=random.random();A_,B_,C_,D_=a.lerp(d,v0)+n*.05,b.lerp(c,v0)+n*.05,b.lerp(c,min(1,v1+.02))+n*.02,a.lerp(d,min(1,v1+.02))+n*.02;wd=(B_-A_).length;w=.25+.25*random.random();t=tuple(x*(1-w)+y*w for x,y in zip(vary(GRN,.1),DUST))
            q4('wood',A_,B_,C_,D_,[(e,0),(e+wd,0),(e+wd,.2),(e,.2)],t,n);FARL or q4('wood',A_,B_,B_-Z*.035,A_-Z*.035,[(e,0),(e+wd,0),(e+wd,.03),(e,.03)],tuple(x*.7 for x in t),(a+b)/2-V((cx,cy,z)))
        q4('wood',a,b,c,d,[(0,0),(3,0),(2,1),(1,1)],(.13,.08,.055),-n);tb(a-Z*.06,b-Z*.06,.15,.045,RD2,((a+b)/2-V((cx,cy,z)))*V((1,1,0)) if 0 else ((a+b)/2-V((cx,cy,z))))
hip(0,GY,3.98,3.05,1.55,.52,1.9,9)
GX=1.92
for s in(-1,1):
    for y in(-.62,.62):
        post((s*GX,GY+y,0),(0,-1 if y<0 else 1,0),0,3.98,.24,.22)
        post((s*(GX+.235),GY+y,0),(0,-1 if y<0 else 1,0),0,3.25,.16,.16)
        tb((s*4.55,GY+y,0),(s*4.55,GY+y,3.2),.20,.20,RED,(0,1,0))
    hip(s*3.72,GY,3.14,1.72,1.25,.40,.85,7)
    for y in(-.62,.62):tb((s*GX,GY+y,3.10),(s*4.9,GY+y,3.10),.16,.10,RED,Z)
    for x in(GX,4.55):tb((s*x,GY-.9,3.02 if x>2 else 3.86),(s*x,GY+.9,3.02 if x>2 else 3.86),.15,.10,RED,Z)
    if not FARL:  # one leaf of the door, swung out
        h=V((s*(GX-.12),GY-.72,0));d=V((s*-.16,-1,0)).normalized();n=Z.cross(d);nb=pick(12,6,1)
        for i in range(nb):
            a=h+d*(1.72*(i+.02)/nb);b=h+d*(1.72*(i+.98)/nb);t=vary((.13,.092,.068),.22);top=1.98+.20*(i/nb);slab('wood',[a+Z*.07,b+Z*.07,b+Z*top,a+Z*top],t,n,.035)
        for z in(.42,1.62):tb(h+n*.04*s+Z*z,h+n*.04*s+d*1.7+Z*z,.13,.045,(.10,.075,.055),n)
        tb(h+n*.04*s+Z*.45,h+n*.04*s+d*1.66+Z*1.58,.11,.04,(.10,.075,.055),n)
for y in(-.62,.62):tb((-2.7,GY+y,3.86),(2.7,GY+y,3.86),.22,.12,RED,Z)
# ---- five strings of red lanterns from the gate to the eaves
def lantern(c,r,az):
    nu,nv=pick(20,9,5),pick(9,5,3)
    if FARL:B0.tint=(.44,.045,.03);B0.ball('lan',c,r,5,(1,1,.95));return
    G=[];U=[];q=0
    for j in range(nv+1):
        t=j/nv;ph=math.radians(-66+132*t);rad=r*1.02*math.cos(ph);z=r*1.0*math.sin(ph)
        G.append([c+V((rad*math.cos(TAU*i/nu+az),rad*math.sin(TAU*i/nu+az),z)) for i in range(nu+1)]);U.append([(i/nu,.70*t) for i in range(nu+1)])
    B0.tint=(1,1,1) if HQ else(.42,.055,.036);B0.add('lan',[p for g in G for p in g],[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)],[p for u in U for p in u],True)
    zt=r*.915;R=r*.415
    B0.tint=(.40,.02,.02);B0.lathe('pnt',c+Z*(zt-.004),Z,[(0,R*1.04),(.035,R*1.04),(.036,0)] if HQ else [(0,R),(.035,R),(.036,0)],pick(14,6,4))
    B0.tint=(.62,.36,.05)
    if HQ:
        B0.lathe('pnt',c-Z*(zt+.026),Z,[(0,R*1.0),(.03,R*1.04),(.03,R*.4)],14);k=22
        for i in range(k):  # fringe
            a=TAU*i/k+rr(-.05,.05);w=.014;p=c-Z*(zt+.02)+V((R*.98*math.cos(a),R*.98*math.sin(a),0));x=V((-math.sin(a),math.cos(a),0));l=rr(.045,.08);o=V((math.cos(a),math.sin(a),0))*rr(-.012,.02);uu=.31+.24*random.random();q4('lan',p-x*w/2,p+x*w/2,p+x*w/3+o-Z*l,p-x*w/3+o-Z*l,[(uu,.74),(uu+.02,.74),(uu+.02,.97),(uu,.97)],vary((1,1,1),.2))
        B0.tint=(.10,.22,.12);B0.ball('pnt',c-Z*(zt+.115),.012,5);B0.tint=(.60,.32,.05);B0.lathe('pnt',c-Z*(zt+.185),Z,[(0,.003),(.01,.012),(.045,.010),(.06,.002)],6);B0.tint=(.33,.02,.05);B0.lathe('pnt',c-Z*(zt+.33),Z,[(0,.017),(.10,.008),(.145,.004)],6);B0.tint=(.1,.02,.02);B0.tube('pnt',[c-Z*(zt+.02),c-Z*(zt+.13)],.002,3);B0.tint=(.03,.03,.03);B0.lathe('pnt',c+Z*(zt+.03),Z,[(0,.028),(.05,.024),(.052,0)],8)
    else:B0.lathe('pnt',c-Z*(zt+.09),Z,[(0,R*.9),(.09,R)],6)
LN=13;LP=[]
for i in range(5):
    a=V(((i-2)*.98,-RE*math.cos(pi/8)+.05,4.36));b=V(((i-2)*.80,GY+.62,4.30));sg=.30;f=lambda t:a.lerp(b,t)-Z*(sg*4*t*(1-t))
    B0.tint=(.045,.040,.038)
    if not FARL:B0.tube('pnt',[f(t/18) for t in range(19)],.007,4,cap=False);HQ and B0.tube('pnt',[f(t/18)+V((.012*math.sin(t*1.7),0,-.02-.02*abs(math.sin(t*pi*.72)))) for t in range(19)],.004,3,cap=False)
    for j in range(LN):
        t=(j+.6)/(LN+.2);p=f(t);r=.172;c=p-Z*(r*.915+.085);LP.append(tuple(c));lantern(c,r,pi/2+pi/2*((i+j)%2)+rr(-.25,.25)-pi/4*1)
        if HQ:B0.tint=(.5,.48,.44);B0.tube('stl',cat([p+Z*.01,p+V((.03,0,-.04)),p+V((.0,0,-.09))],3),.0025,3)
# ---- the ring: square lanterns on posts
RG=22.9;gap=.21
for i in range(108):
    az=-pi/2+gap+(TAU-2*gap)*(i+.5)/108;p=cs(az)*RG;ln=V((rr(-.05,.05),rr(-.05,.05),1)).normalized();h=1.72+rr(-.04,.04);t=p+ln*h;tb(p-Z*.05,t,.062,.045,(.27,.20,.14),cs(az+rr(-.2,.2)))
    a=az+rr(-.12,.12);w=.135;H=.31
    for j in range(4):
        n=cs(a+j*pi/2);x=Z.cross(n);c=t+n*w
        q4('box',c-x*w,c+x*w,c+x*w+Z*H,c-x*w+Z*H,[(.004,.725),(.276,.725),(.276,.996),(.004,.996)],(1,1,1) if HQ else(.50,.45,.37),n)
        if HQ:tb(c-x*w-Z*.012,c-x*w+Z*(H+.015),.022,.022,(.17,.115,.075),n)
    if not FARL:poly('wood',[t+cs(a+j*pi/2+pi/4)*w*1.42+Z*.004 for j in range(4)],(.15,.10,.07),-Z)
    if HQ:poly('wood',[t+cs(a+j*pi/2+pi/4)*w*1.42+Z*H*.99 for j in range(4)],(.45,.40,.32),Z)
# ---- small blue-green lamps under the floor
if not FARL:
    for k in range(8):
        for u in(.3,.7):
            p=co(RD-.24,k-1,.62).lerp(co(RD-.24,k,.62),u);n=cs(SA(k));B0.tint=(.05,.05,.05);B0.lathe('pnt',p,n,[(0,.05),(.07,.055),(.075,.045)],pick(10,6,4));B0.tint=(.10,.85,.80);poly('led',[p+n*.078+Z*(.044*math.sin(j*pi/4))+Z.cross(n)*(.044*math.cos(j*pi/4)) for j in range(8)],(.10,.80,.85),n)
exec(open('mz/dragon.py').read())
if 1:   # the green guardian on his plank, at the edge of the right island, looking out over the entrance
    g=np.load(f'mz/guard_{LOD}.npz');ga=math.radians(18);gp=V((IX+.25,-1.05,D0+.47));tr_=lambda v:gp+V((v[0]*math.cos(ga)-v[1]*math.sin(ga),v[0]*math.sin(ga)+v[1]*math.cos(ga),v[2]));vs=g['v']
    B0.tint=(1,1,1);B0.add('pnt',[tr_(v) for v in vs],[tuple(int(q) for q in r) for r in g['f']],[(float(v[0]+v[1]*.7),float(v[2])) for v in vs],True);B0.t['pnt'][-len(vs):]=[tuple(min(2,x/y) for x,y in zip(c,MEAN['pnt'])) for c in g['t']]
    xa=lambda x,y,z:tr_((x,y,z-.0))
    for y in(-.13,.08):tb(xa(-.72,y,-.03),xa(.74,y,-.03),.20,.05,(.36,.27,.20),Z)
    for x in(-.52,.54):tb(xa(x,-.24,-.13),xa(x,.19,-.13),.10,.14,(.33,.24,.17),Z);[tb(xa(x,y,-.47),xa(x,y,-.2),.09,.09,RED,(1,0,0)) for y in(-.17,.12)]
    HQ and [B0.tube('stl',[xa(sx*.23,.02,1.66),V((gp.x+sx*1.2,gp.y+.9,D0+.02))],.0035,3,cap=False) for sx in(-1,1)]
json.dump(dict(mouth=MOUTH,lan=LP),open('mz/out.json','w')) if HQ else None
save('mazu',(B0,'body'))
