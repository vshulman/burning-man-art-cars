# LOOKOUT! (2026): a fire watch tower shaped like a giant fire extinguisher. Sizes from three photo cameras solved together (lo_fit.py). Faces -y; corner k stands at -90+45k degrees
from kit import *
random.seed(7);b=K();W=(1,1,1);A_=lambda k:-90+45*k
RT,ZB,ZT=2.61,5.23,9.37;RF=2.94;RL,ZL=2.47,5.0;RP,ZP=3.6,9.62;ZR=10.64;RE,ZE,ZA=3.13,11.96,12.95
RED='red';EDG='edg';DK='dkw';ST='stl';RAW='raw';WH='wht';HZ='haz'
er=(.92,.20,.27)   # the red glaze over sawn board edges
inr=lambda R:R*math.cos(pi/8)
def face(k):  # middle direction, along (to the right as seen from outside), of the side between corner k and k+1
    a=A_(k)+22.5;n=pol(1,a);return n,Z.cross(n)
# galvanized parts (bolts, straps, chains, ropes of steel, plates with a tint past 2.4) get their own bright metal
_ad=b.add;_bo=b.bolt
def add(m,*a,**k):
    if m==ST and max(b.tint)>2.4:
        s=b.tint;v=rr(.85,1.12);b.tint=tuple(x/3*v for x in s);o=_ad('glv',*a,**k);b.tint=s;return o
    return _ad(m,*a,**k)
def bolt(m,*a,**k):
    s=b.tint;b.tint=(3,3,3);_bo(m,*a,**k);b.tint=s
rr_=random.Random(5);rr=lambda a,c:rr_.uniform(a,c);b.add=add;b.bolt=bolt;b.dome=(lambda d:lambda m,*a,**k:(lambda s:(setattr(b,'tint',(3,3,3)),d(m,*a,**k),setattr(b,'tint',s)))(b.tint))(b.dome)
PINK=(.94,1.55,1.65)   # legs and beams are more faded than the tank
# ---- legs: glued beams, the board edges look outwards
for k in(0,2,4,6):
    r=pol(1,A_(k));t=Z.cross(r);f,tp=pol(RF-.05,A_(k),.05),pol(RL-.08,A_(k),ZL+.05);d=(tp-f).normalized();q=(r-d*r.dot(d)).normalized()
    b.lamb(RED,EDG,f+d*.28,tp-d*.33,.34,.46,t,PINK,er)
    # two flat boards stand a little proud on the sides
    for s_ in(-1,1):b.lamb(RED,EDG,f+d*.30+t*s_*.185,tp-d*.35+t*s_*.185,.035,.40,t,PINK,er)
    for a,c,w,h in((f,f+d*.30,.42,.52),(tp-d*.36,tp+d*.02,.42,.54)):
        b.rbar(ST,a,c,w,h,(1.0,1,1.05),up=q)
        for s_ in(-1,1):
            for u in(-.16,.16):
                for v in(.08,.22):b.bolt(ST,a+d*v+t*s_*.21+q*u,t*s_,.018,.014)
    b.rbox(ST,pol(RF-.02,A_(k),.03),(.95,.75,.03),Matrix((r,t,Z)).transposed(),(1.5,1.45,1.4))
    # steel straps with a thimble near the foot, chain down to the anchors
    for s_ in(-1,1):
        p=f+d*.95+t*s_*.20;b.rbar(ST,p-d*.16,p+d*.16,.07,.02,(3.2,3.2,3.2),up=t*s_)
        for v in(-.10,0,.10):b.bolt(ST,p+d*v+t*s_*.01,t*s_,.014)
        p=p-d*.16+t*s_*.03;e=pol(RF+.95,A_(k)+s_*13,.02)
        if LOD==0:
            n=26
            for i in range(n):
                c=p.lerp(e,(i+.5)/n);x=(e-p).normalized();y=(x.cross(r).normalized() if i%2 else x.cross(x.cross(r)).normalized());o=[c+x*(math.cos(j*pi/4)*.042)+y*(math.sin(j*pi/4)*.018) for j in range(8)];s0=b.tint;b.tint=(3.4,3.4,3.3);b.tube(ST,o,.006,5,closed=True);b.tint=s0
        else:b.tint=(3,3,3);b.tube(ST,[p,e],.012,4)
        b.tint=(1,1,1);b.tube(ST,[e+Z*.14,e-Z*.02],.022,8)
# ---- the two rings of beams and the steel crosses between the legs
def legp(k,z,r=0):
    t=(z-.05)/(ZL);return pol(RF-.05+(RL-.03-RF)*t+r,A_(k),z)
for k in(0,2,4,6):
    k2=(k+2)%8;n=pol(1,A_(k)+45)
    for z,h in((2.42,.40),(4.78,.44)):
        a,c=legp(k,z),legp(k2,z);x=(c-a).normalized();a+=x*.20;c-=x*.20;b.lamb(RED,EDG,a,c,.24,h,n,PINK,er)
        for e,s_ in((a,1),(c,-1)):
            m=e+x*s_*.07;b.rbox(ST,m+n*.13,(.30,.34,.018),Matrix((x,Z,x.cross(Z))).transposed(),(1,1,1));b.rbox(ST,m-n*.13,(.30,.34,.018),Matrix((x,Z,x.cross(Z))).transposed())
            for u in(-.02,.09):
                for v in(-.10,.10):b.bolt(ST,m+n*.14+x*s_*u+Z*v,n,.022,.022)
    a,c=legp(k,2.42),legp(k2,2.42);x=(c-a).normalized();m=(a+c)/2
    for s_ in(-1,1):
        b.rbox(ST,m+n*s_*.135,(.44,.60,.022),Matrix((x,Z,x.cross(Z))).transposed(),(.9,.9,.95))
        for u in(-.17,.17):
            for v in(-.25,.25,-.08,.08):
                b.bolt(ST,m+n*s_*.146+x*u*(1 if abs(v)>.1 else .6)+Z*v,n*s_,.026 if abs(v)>.1 else .016,.05 if abs(v)>.1 else .015)
    if 1:
        mm_=m;b.rbox(ST,mm_+Z*1.0*0+Z*2.36+n*.13,(.30,.26,.02),Matrix((x,Z,x.cross(Z))).transposed(),(2.6,2.6,2.6))
        for u in(-.11,.11):
            for v in(-.08,.08):b.bolt(ST,m+Z*(2.36+v)+x*u+n*.14,n,.016)
    for s_,e in((-1,k),(1,k2)):
        for zz,v,dr in((4.42,.25,-.13),(.42,-.25,-.03)):
            p=legp(e,zz,0)-x*s_*.26+n*.03;q=m+x*s_*.17+Z*v*1.05;b.tint=(1.0,1.0,1.05);b.tube(ST,[p,p.lerp(q,.5),q],.034,10)
            d=(q-p).normalized()
            for c_ in(p,q-d*.10):b.rbar(ST,c_-d*.02,c_+d*.12,.075,.018,(1.3,1.3,1.35),up=n);b.bolt(ST,c_+d*.05+n*.01,n,.022,.04);b.bolt(ST,c_+d*.05-n*.01,-n,.022,.03)
# ---- underside of the tank: red boards on black ribs, a hole for the stairs
RS=1.02
for k in range(8):
    n,t=face(k);h=inr(RT)-.05;g=inr(RS);w=math.tan(pi/8)
    b.tint=(.85,.8,.8);b.panel(RED,lambda x,y:t*x+n*y+Z*(ZB+.02),[(-g*w,g),(g*w,g),(h*w,h),(-h*w,h)],step=.2,flip=False)
    a=pol(1,A_(k));b.rbar(ST,a*RS+Z*(ZB-.05),a*(RT-.04)+Z*(ZB-.05),.05,.10,(.8,.8,.85))
    for r_ in(RS,1.72):b.rbar(ST,a*r_+Z*(ZB-.05),pol(r_,A_(k+1),ZB-.05),.05,.10)
    b.rbar(ST,pol(RT+.01,A_(k),ZB-.03),pol(RT+.01,A_(k+1),ZB-.03),.10,.10,(1,1,1.05))
    for f_ in(.12,.3,.5,.7,.88):b.bolt(ST,pol(RT+.01,A_(k),ZB-.02).lerp(pol(RT+.01,A_(k+1),ZB-.02),f_)+n*.05,n,.014)
    b.rbar(ST,n*g+Z*(ZB-.035),n*h+Z*(ZB-.035),.04,.07)
    b.tint=(.5,.45,.4);b.panel(DK,lambda x,y:t*x+n*y+Z*(ZB+.06),[(-g*w,g),(g*w,g),(h*w,h),(-h*w,h)],step=.5,flip=True)
# ---- the tank: eight big sheets, a seam across, pale wood shows at the edges. On the right of the word is a small door
DX0,DX1,DZ0,DZ1=.16,.62,ZB+.10,ZB+1.78
wl=b.tint
for k in range(8):
    n,t=face(k);h=inr(RT);hw=h*math.tan(pi/8)-.006;tn=[(.70,1.05,1.25),(.66,1.30,1.50),(.78,1.05,1.15),(.95,1,1),(.72,1.25,1.4),(.86,1.05,1.1),(.68,1.15,1.3),(1.10,.92,.80)][k];zs=ZB+2.02;f=lambda x,z:t*x+n*h+Z*z
    lo=[(-hw,ZB+.01),(hw,ZB+.01),(hw,zs-.004),(-hw,zs-.004)];up_=[(-hw,zs+.004),(hw,zs+.004),(hw,ZT),(-hw,ZT)];b.tint=tn
    b.panel(RED,f,lo,[[(DX0,DZ0),(DX1,DZ0),(DX1,DZ1),(DX0,DZ1)]] if k==0 else [],step=.13);b.tint=mul(tn,.96);b.panel(RED,f,up_,step=.13)
    if LOD<2:
        b.tint=(.9,.55,.45);e=.014
        for q in([(-hw,ZB-.005),(hw,ZB-.005),(hw,ZB+.012),(-hw,ZB+.012)],[(-hw,zs-.05),(hw,zs-.05),(hw,zs+.05),(-hw,zs+.05)]):b.add(RAW,[t*x+n*(h-.010 if q[0][1]>ZB else h+.002)+Z*z for x,z in q],[(0,1,2,3)],q,False)
        c=pol(RT-.012,A_(k));b.tint=(.35,.1,.08);b.rbar(RED,c*.995+Z*ZB,c*.995+Z*ZT,.10,.02,(.3,.3,.3),up=c.normalized())
        for z in np.arange(ZB+.12,ZT,.30):
            for x in(-hw+.035,hw-.035):b.bolt(ST,f(x,float(z))+n*.0005,n,.008,.003)
        for x in np.arange(-hw+.2,hw,.3):
            for z in(zs-.04,zs+.04):b.bolt(ST,f(float(x),z),n,.008,.003)
    b.tint=(.10,.06,.05);b.panel(RED,lambda x,z:t*x+n*(h-.09)+Z*z,[(-hw+.03,ZB+.02),(hw-.03,ZB+.02),(hw-.03,ZT),(-hw+.03,ZT)],[[(DX0,DZ0),(DX1,DZ0),(DX1,DZ1),(DX0,DZ1)]] if k==0 else [],step=.4,flip=True)
    if k==0:  # door frame of raw wood, three boards nailed across
        for a,c in(((DX0,DZ0),(DX0,DZ1)),((DX1,DZ0),(DX1,DZ1)),((DX0,DZ1),(DX1,DZ1)),((DX0,DZ0),(DX1,DZ0))):b.rbar(RAW,f(*a)-n*.045,f(*c)-n*.045,.03,.10,(1,.95,.9),up=n)
        for z,ro in((DZ0+.42,.05),(DZ0+.83,-.07),(DZ0+1.24,.03)):
            p=f((DX0+DX1)/2,z)+n*.02;d=(t*math.cos(ro)+Z*math.sin(ro));b.rbar(RAW,p-d*.34,p+d*.34,.10,.022,(.75,.72,.68),up=n)
            for s_ in(-.28,.28):b.bolt(ST,p+d*s_+n*.011,n,.007,.004)
# ---- words
FN='BebasNeue-Regular.ttf'
def word(t_,k,z,size,x0=0,back=True,sx=1):
    n,t=face(k);o=n*inr(RT)+Z*z+t*x0;m,g,px=words(t_,FN,size,.022,.024,.095);m,g=[cv2.resize(q.astype(np.float32),None,fx=sx,fy=1) for q in(m,g)]
    if back:
        for L in contours(g,px,1.0):b.slab(HZ,o+n*.0,t,Z,L,.085,DK,(1,1,1),(.9,.9,.9),step=.25)
    for L in contours(m,px,.6):b.slab(WH,o+n*(.085 if back else 0),t,Z,L,.05 if back else .035,WH,(.86,.84,.81),(.6,.58,.55),step=.25)
word('LOOK',7,7.74,1.06,.0,sx=1.2);word('OUT!',0,7.76,1.06,-.0,sx=1.2);word('FIRE',3,7.9,1.0,0,False,1.12)
# ---- the gallery round the tank
b.tint=W
for k in range(8):
    n,t=face(k);h0,h1=inr(RT),inr(RP);w=math.tan(pi/8);c0,c1=pol(RP,A_(k)),pol(RP,A_(k+1))
    nb=6
    for i in range(nb):  # deck boards
        r0=h0+(h1-h0)*i/nb+.005;r1=h0+(h1-h0)*(i+1)/nb-.005;v=rr(.75,1.15);b.tint=(v,v,v*.97);P=[(-r0*w,r0),(r0*w,r0),(r1*w,r1),(-r1*w,r1)]
        b.panel(DK,lambda x,y:t*x+n*y+Z*ZP,P,step=.6,uv=None) if 0 else b.slab(DK,Z*(ZP-.035),-t,n,[[(-x,y) for x,y in P[::-1]]],.035,step=.5,back=LOD<2)
    b.rbar(DK,c0*.995+Z*(ZP-.125),c1*.995+Z*(ZP-.125),.05,.25,(1.15,1.15,1.15))
    for s_ in(.25,.5,.75,0):
        a=c0.lerp(c1,s_);q=a.normalized();l=h0/(q.dot(n)) if s_ else RT;b.rbar(DK,q*l+Z*(ZP-.10),a*.985+Z*(ZP-.10),.045,.15,(.9,.9,.9))
    if LOD<2:
        b.rbar(DK,pol(RT,A_(k),ZT-.55)+n*.02,pol(RP*.93,A_(k),ZP-.2),.07,.07,(.9,.9,.9))
    # posts, hand rail, wires
    q=c0.normalized();b.rbar(DK,c0*1.0+q*.03+Z*(ZP-.27),c0+q*.03+Z*(ZR-.03),.20,.09,(1.2,1.2,1.2),up=q)
    for v in(.07,.17):
        for u in(-.06,.06):b.bolt(ST,c0+q*.075+q.cross(Z)*u+Z*(ZP-.26+v),q,.016)
    b.rbar(DK,c0*1.012+Z*(ZR-.015),c1*1.012+Z*(ZR-.015),.15,.045,(1.25,1.25,1.25))
    for s_ in(1/3,2/3):
        p=c0.lerp(c1,s_);b.rbar(DK,p+n*.035+Z*(ZP-.24),p+n*.035+Z*(ZR-.03),.06,.045,(1.2,1.2,1.2),up=n)
    for z in(.17,.34,.51,.68,.85):
        b.tint=(3,3,3);P=[c0.lerp(c1,i/6)+Z*(ZP+z-.02*math.sin(i/6*pi)*rr(.3,1.3)) for i in range(7)];b.tube(ST,P,.006,5)
# ---- the lookout room: red wall to lean on, black posts with braces, open rafters
ZW=ZP+.86;HD=ZP+.03
b.tint=(.55,.5,.45);b.panel(DK,lambda x,y:V((x,y,ZP-.01)),[tuple(pol(RT,A_(k)))[:2] for k in range(8)],[[tuple(pol(.95,i*30))[:2] for i in range(12)]] if LOD<2 else [],step=.35)
b.panel(DK,lambda x,y:V((x,y,ZP-.06)),[tuple(pol(RT,A_(k)))[:2] for k in range(8)],[[tuple(pol(.95,i*30))[:2] for i in range(12)]] if LOD<2 else [],step=.8,flip=True)
for k in range(8):
    n,t=face(k);h=inr(RT);hw=h*math.tan(pi/8);op=k==5
    L=[(-hw,ZP),(hw,ZP),(hw,ZW),(-hw,ZW)] if not op else [(-hw,ZP),(-.42,ZP),(-.42,ZW),(-hw,ZW)]
    for L in([L] if not op else [L,[(.42,ZP),(hw,ZP),(hw,ZW),(.42,ZW)]]):
        b.tint=(1.0,.98,.98);b.panel(RED,lambda x,z:t*x+n*h+Z*z,L,step=.14);b.tint=(.8,.8,.8);b.panel(RED,lambda x,z:t*x+n*(h-.07)+Z*z,L,step=.25,flip=True)
        b.rbar(RED,t*L[0][0]+n*(h-.035)+Z*(ZW+.008),t*L[1][0]+n*(h-.035)+Z*(ZW+.008),.10,.022,(.9,.9,.9))
    c=pol(RT-.05,A_(k));q=c.normalized();c2=pol(RT-.05,A_(k+1));m=(c+c2)/2
    b.rbar(DK,c+Z*(ZP-.02),c+Z*(ZE-.16),.14,.14,(1,1,1),up=q);b.rbar(DK,m+Z*(ZP),m+Z*(ZE-.16),.09,.09,(1,1,1),up=n)
    b.rbar(DK,c*1.0+Z*(ZE-.16),c2+Z*(ZE-.16),.13,.24,(1,1,1))
    for e,dr in((c,1),(c2,-1)):
        x=(c2-c).normalized()*dr;b.rbar(DK,e+x*.05+Z*(ZE-.78),e+x*.55+Z*(ZE-.26),.08,.09,(1,1,1),up=n)
    if LOD<2:
        for v in(.15,.3):b.bolt(ST,c+q*.07+Z*(ZP+v+.9),q,.016)
# rafters: pale wood inside, painted black past the wall
rz=lambda r:ZA-(ZA-ZE)*r/RE-.07
for j in range(24):
    a=-90+15*j;R=RE*math.cos(pi/8)/math.cos(R2(((a+90)%45)-22.5));q=pol(1,a);hh=.15;zz=lambda r:ZA-(ZA-ZE)*(r*(RE/R))/RE-.05-hh/2
    st=.16 if j%3==0 else .55
    b.rbar(RAW,q*st+Z*zz(st),q*(R*.80)+Z*zz(R*.80),.045,hh,(rr(.85,1.15),)*3);b.rbar(DK,q*(R*.80)+Z*zz(R*.80),q*(R*.965)+Z*zz(R*.965),.046,hh,(1,1,1))
    if j%3==0:b.rbar(RAW,q*.12+Z*(ZE-.1),q*(R*.80)+Z*(ZE-.1),.045,.14,(rr(.85,1.1),)*3);b.rbar(RAW,q*1.15+Z*(ZE-.05),q*.55+Z*zz(.55),.045,.10,(.95,)*3) if LOD<2 else 0
    elif LOD<2:b.rbar(RAW,q*(.55)+Z*zz(.55),pol(.62,a+15*(1 if j%3==1 else -1))+Z*zz(.6),.045,.13)
for k in range(8):
    n,t=face(k);h=inr(RE);w=math.tan(pi/8);f=lambda x,y:t*x+n*y+Z*(ZA-(ZA-ZE)*y/h)
    b.tint=[(1.1,1,1),(1.02,1,1),(.95,.97,1)][k%3];b.panel(RED,lambda x,y:f(x,y)+Z*.02,[(-.02,.05),(.02,.05),(h*w-.004,h),(-h*w+.004,h)],step=.18,flip=True)
    b.tint=(.95,.9,.85);b.panel(RAW,lambda x,y:f(x,y)-Z*.02,[(-.02,.05),(.02,.05),(h*w*.82,h*.82),(-h*w*.82,h*.82)],step=.25);b.tint=(1,1,1);b.panel(DK,lambda x,y:f(x,y)-Z*.02,[(-h*w*.82,h*.82),(h*w*.82,h*.82),(h*w,h),(-h*w,h)],step=.25)
    b.tint=(1.3,1.3,1.3);b.add(DK,[f(-h*w,h)-Z*.022,f(h*w,h)-Z*.022,f(h*w,h)+Z*.022,f(-h*w,h)+Z*.022],[(0,1,2,3)],[(0,0),(2.4,0),(2.4,.04),(0,.04)],False)
# the vent drum that hangs under the roof
b.tint=(.5,.5,.5);b.lathe(ST,(0,0,ZE-.45),Z,[(0,0),(0,.26),(.10,.26),(.10,.20),(.9,.20)],20)
# ---- valve, handles, gauge and hose
HA=157.5;hx=pol(1,HA);hy=Z.cross(hx);ZJ=13.42
b.rbar(ST,Z*(ZA-.15),Z*(ZJ+.62),.40,.34,(1.15,1.15,1.2),up=hx)
b.tint=(1,1,1);b.lathe(ST,(0,0,ZA-.12),Z,[(0,.42),(.10,.42),(.16,.30),(.26,.30)],24)
def chan(a,c,w,h,open_,t=.035,flare=0):  # U-shaped channel, open towards open_
    a,c=V(a),V(c);x=(c-a).normalized();o=V(open_);o=(o-x*o.dot(x)).normalized();y=x.cross(o)
    b.rbar(ST,a-o*(h/2-t/2),c-o*(h/2-t/2),w,t,(1.25,1.25,1.3),up=o)
    for s_ in(-1,1):b.rbar(ST,a+y*s_*(w/2-t/2),c+y*s_*(w/2-t/2),t,h,(1.15,1.15,1.2),up=o)
    for i in(.35,.68):p=a.lerp(c,i);b.rbar(ST,p-y*w*.48,p+y*w*.48,.05,.05)
    for i in np.linspace(.03,.97,15):
        for s_ in(-1,1):b.dome(ST,a.lerp(c,float(i))-o*(h/2)+y*s_*(w/2-.05),-o,.014)
chan(hx*-.12+Z*(ZJ+.42),hx*2.62+Z*(ZJ+1.56),.46,.36,-Z)
chan(hx*.05+Z*(ZJ+.02),hx*2.50+Z*(ZJ-.52),.46,.36,Z)
b.lathe(ST,hx*2.50+Z*(ZJ-.56)-hy*.23,hy,[(0,0),(0,.17),(.46,.17),(.46,0)],18)
# hinge frame round the stem and its pin
for s_ in(-1,1):b.rbar(ST,hx*-.30+hy*s_*.22+Z*(ZJ+.30),hx*.30+hy*s_*.22+Z*(ZJ+.30),.05,.07);b.rbar(ST,hx*-.30+hy*s_*.22+Z*(ZJ-.05),hx*-.30+hy*s_*.22+Z*(ZJ+.33),.05,.05)
b.rbar(ST,hx*-.30-hy*.24+Z*(ZJ+.30),hx*-.30+hy*.24+Z*(ZJ+.30),.05,.07);b.rbar(ST,hx*-.30-hy*.24+Z*(ZJ-.05),hx*-.30+hy*.24+Z*(ZJ-.05),.05,.05)
b.tint=(1.6,1.6,1.6);b.tube(ST,[hy*-.36+Z*(ZJ+.22),hy*.36+Z*(ZJ+.22)],.035,12)
# gauge: white face, red wedge, black needle; it looks to the front left
gd=-hy if (-hy).y<0 else hy;go=gd*.34+Z*(ZJ+.12);gx=Z.cross(gd)
b.tint=(.9,.9,.95);b.lathe(ST,go-gd*.14,gd,[(0,0),(0,.50),(.16,.50),(.16,.44),(.12,.43)],40)
def arc(r0,r1,a0,a1,z,m,tint):
    n=max(2,int(abs(a1-a0)/8));b.tint=tint;P=[];F=[];U=[]
    for i in range(n+1):
        a=R2(a0+(a1-a0)*i/n)
        for r in(r0,r1):P.append(go+gd*z+gx*math.cos(a)*r+Z*math.sin(a)*r);U.append((math.cos(a)*r,math.sin(a)*r))
    for i in range(n):f=(2*i,2*i+1,2*i+3,2*i+2);nn=(P[f[1]]-P[f[0]]).cross(P[f[2]]-P[f[0]]);F.append(f if nn.dot(gd)>0 else f[::-1])
    b.add(m,P,F,U,False)
arc(0,.435,0,360,-.022,'gau',(1,.98,.94));arc(.16,.40,48,92,-.016,RED,(1.1,1,1));arc(.125,.14,0,360,-.014,DK,(.4,.4,.4))
for a in(-28,145):
    q=gx*math.cos(R2(a))+Z*math.sin(R2(a));b.rbar(DK,go+q*.14-gd*.012,go+q*.40-gd*.012,.012,.006,(.3,.3,.3),up=gd);b.rbar(DK,go+q*.40-gd*.012,go+q*.34+q.cross(gd)*.03-gd*.012,.012,.006,(.3,.3,.3),up=gd);b.rbar(DK,go+q*.40-gd*.012,go+q*.34-q.cross(gd)*.03-gd*.012,.012,.006,(.3,.3,.3),up=gd)
q=gx*math.cos(R2(68))+Z*math.sin(R2(68));b.add(DK,[go-q*.05+q.cross(gd)*.03-gd*.006,go-q*.05-q.cross(gd)*.03-gd*.006,go+q*.27-gd*.006],[(0,2,1)] if 1 else [],None,False);b.add(DK,[go-q*.05+q.cross(gd)*.03-gd*.006,go-q*.05-q.cross(gd)*.03-gd*.006,go+q*.27-gd*.006],[(0,1,2)],None,False)
# the hose: ribbed stove pipe along the roof, a crinkled elbow, down through the gallery, a flared nozzle
PX=pol(1,-22.5);rp=.165;X1=3.06;ZH=13.22;ZN=8.25
def pipe(a,c,r=rp,ribs=True):
    a,c=V(a),V(c);L=(c-a).length;P=[(0,r)];z=0
    if ribs and LOD==0:
        k=int(L/.9)+1
        for i in range(1,k):q=L*i/k;P+=[(q-.02,r),(q-.012,r+.012),(q+.012,r+.012),(q+.02,r)]
    b.lathe(ST,a,c-a,P+[(L,r)],26)
b.tint=(.62,.62,.66);pipe(PX*.12+Z*(ZH+.02),PX*(X1-.36)+Z*(ZH-.10))
n=12;C=PX*(X1-.36)+Z*(ZH-.10-.36)
for i in range(n):  # folded elbow
    a0,a1=pi/2*i/n,pi/2*(i+1)/n;p=C+(PX*math.sin(a0)+Z*math.cos(a0))*.36;q=C+(PX*math.sin(a1)+Z*math.cos(a1))*.36;L=(q-p).length;b.lathe(ST,p,q-p,[(-.008,rp+.012),(L*.5,rp-.006),(L+.008,rp+.012)] if LOD==0 else [(-.01,rp),(L+.01,rp)],26)
pipe(PX*X1+Z*(ZH-.46),PX*X1+Z*(ZN+.62));b.lathe(ST,PX*X1+Z*(ZN+.62),-Z,[(0,rp+.01),(.06,rp+.01),(.44,.31),(.46,.325),(.60,.325),(.60,.30),(.46,.29),(.1,.15)],30)
b.rbar(ST,PX*(inr(RT)-.02)+Z*(ZT-.35),PX*X1+Z*(ZT-.35),.05,.02);b.rbar(ST,PX*(inr(RE)-.1)+Z*(ZE+.02),PX*X1+Z*(ZE+.02),.05,.02)
b.tint=(3,3,3)
for e in(pol(2.6,60,ZE+.18),pol(2.6,-75,ZE+.18),pol(2.5,210,ZE+.2)):b.tube(ST,[Z*(ZJ+.3)-hx*.2,e],.009,5)
# ---- spiral stairs round a black pole
b.tint=(.8,.8,.85);b.lathe(ST,(0,0,0),Z,[(.03,.35),(.05,.35),(.05,.13),(9.6,.13)],20)
N=24;LED=[]
for i in range(N):
    z=.22*(i+1);a=150+i*26;z*=(ZB+.08)/(.22*N);p,q=pol(.13,a,z),pol(.92,a,z);t=Z.cross(pol(1,a));P=[p-t*.07,p+t*.07,q+t*.17,q-t*.17];b.tint=(.9,.9,.9);b.add(ST,P+[v-Z*.045 for v in P],[(0,1,2,3)[::-1] if (P[1]-P[0]).cross(P[2]-P[0]).z<0 else (0,1,2,3),(7,6,5,4)[::-1] if (P[1]-P[0]).cross(P[2]-P[0]).z<0 else (7,6,5,4),(0,4,5,1)[::-1],(1,5,6,2)[::-1],(2,6,7,3)[::-1],(3,7,4,0)[::-1]],None,False) if 0 else b.slab(DK,Z*(z-.045),pol(1,a),t,[[(.12,-.07),(.92,-.17),(.92,.17),(.12,.07)]],.045,step=.3,back=True)
    b.rbar(ST,p-Z*.07,q-Z*.07-pol(.05,a),.035,.05,(.8,.8,.85))
    e=pol(.89,a+5,0);b.rbar(ST,e+Z*(z-.06),e+Z*(z+.92),.042,.042,(1,1,1),up=pol(1,a))
    LED.append((e*.93+Z*(z-.075)))
    if LOD<2:b.tint=(.9,.08,.05);b.lathe('led',e*.93+Z*(z-.055),-Z,[(0,.028),(.016,.028),(.02,.018),(.02,0)],10)
b.tint=(2.6,2.3,1.7)
for h in(.45,.90):b.tube('rop',[pol(.89,155+i*6.5,.22*(ZB+.08)/(.22*N)*(i/4+1)+h-.03*math.sin((i%4)/4*pi)) for i in range((N-1)*4+1)],.011,6)
# ---- lamps: four red ones on thin arms below the tank, small amber ones on the corner posts
NL=[]
for k in(0,2,4,6):
    r=pol(1,A_(k));t=Z.cross(r);p=pol(RL+.24,A_(k),4.45);q=p+r*.42+Z*.10;b.tint=(1.5,1.5,1.5);b.tube(ST,[p,q],.010,6);b.tint=(.9,.07,.05);b.lathe('lmp',q-Z*.05,Z,[(0,0),(.01,.028),(.06,.034),(.09,.022),(.10,0)],12)
    if LOD==0:b.tint=(2,1.9,1.7);b.tube('rop',[q-Z*.05,q-Z*.3+r*.03,q-Z*.55-r*.1,p-Z*.55+r*.05,p-Z*.25-r*.02],.006,5)
    NL.append(dict(p=list(q+Z*.03),e=420,c=[1,.035,.045],r=.06))
for i,p in enumerate(LED):
    if i%2==0:NL.append(dict(p=list(p-Z*.03),e=2.2,c=[1,.07,.03],r=.03))
for k in range(8):
    c=pol(RP+.02,A_(k),ZR+.04);b.tint=(1.9,1.9,1.9);b.lathe('amb_',c,Z,[(0,.03),(.05,.03),(.07,.018),(.075,0)],10) if k%2 else 0
    if k%2:NL.append(dict(p=list(c+Z*.06),e=5,c=[1,.45,.12],r=.03))
NL.append(dict(p=[0,0,11.3],e=14,c=[1,.25,.12],r=.1))
json_=__import__('json');json_.dump(NL,open('lookout_night.json','w'));hdone(b,'lookout')
