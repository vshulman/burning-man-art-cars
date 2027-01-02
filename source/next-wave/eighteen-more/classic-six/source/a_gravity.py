# Temple of Gravity, Zachary Coffin, 2003, after photographs
from c6lib import *
MEAN['granite']=(.493,.466,.419);mm('granite',(1,1,1),.85)
MEAN['dsteel']=MEAN['frame'];mm('dsteel',(1,1,1),.45,.7)
b=C6();ST=(.048,.047,.047);DK=(.085,.082,.078)
ARC=cat([(.45,5.72),(.75,5.69),(2.35,5.28),(4.0,4.43),(5.4,3.2),(6.4,2.0),(7.05,1.05)],pick(7,4,2));ARC=[tuple(p) for p in ARC]
FL=[]
def arcz(r):
    for p,q in zip(ARC,ARC[1:]):
        if p[0]<=r<=q[0]:return p[1]+(q[1]-p[1])*(r-p[0])/(q[0]-p[0])
for i in range(5):
    a=math.radians(-90+72*i);R=V((math.cos(a),math.sin(a),0));T=V((-R.y,R.x,0));Z=V((0,0,1));at=lambda r,t,z:R*r+T*t+Z*z
    # arch
    b.tint=ST;n=pick(28,14,6);b.pipe('dsteel',[at(r,0,z) for r,z in ARC],.136,n)
    # collar where the arch is welded to the hub and a few shop welds along it
    if not FARL:
        for k in(pick(7,4,2)*2,pick(7,4,2)*4):
            p=at(ARC[k][0],0,ARC[k][1]);d=at(ARC[k+1][0],0,ARC[k+1][1])-p;b.tint=(.10,.095,.09);b.ring('dsteel',p,d,.137,.008,pick(28,14,7),pick(6,3,3))
    # gussets: two upright fins and two flat wings from the hub along the pipe
    b.tint=DK
    for s,(n0,n1) in((1,(.20,.03)),(-1,(.20,.03))):
        for e in(-1,1):
            P=[(.30,.13*e),(.34,.33*e),(.50,.32*e),(1.02,.145*e),(1.02,.12*e)] if s>0 else [(.30,.10*e),(.30,.30*e),(.48,.31*e),(1.0,.15*e),(1.0,.10*e)]
            f=frame(at(0,0,5.70),R-Z*.13,Z) if s>0 else frame(at(0,0,5.70),R-Z*.13,T)
            b.plate('dsteel',Polygon(P).buffer(0),f,.022,back=not FARL,rim=not FARL)
    # ---- hanging slab
    In=at(1.28,0,3.28);Ou=at(4.90,0,1.02);X=(Ou-In).normalized();Y=T;N=X.cross(Y);N=N if N.z>0 else -N;L=(Ou-In).length;th=.40+rr(-.03,.03);w0=1.28+rr(-.08,.08);w1=2.30+rr(-.1,.1);yaw=rr(-.03,.03)
    Xy=(X+Y*yaw).normalized();Yy=N.cross(Xy)
    f=lambda x,y,z,In=In,X=Xy,Y=Yy,N=N:In+X*x+Y*y+N*z
    rock(b,'granite',f,L,w0,w1,th,rr(.20,.24),seed=i+1,col=(.56,.545,.505),stain=(.45,.9,.25,.6,.5)[i],under=.60,amp=1.25,gtop=(.9,.35,1.,.25,.7)[i],gbot=(1.,1.1,.9,1.2,1.)[i])
    # ---- two spreaders with their chains
    for r,half in((2.35,.42),(3.97,.55)):
        s=(r-1.28)/R.dot(X);g=lambda x,y,z:f(s+x,y,th/2+z);b.tint=(.085,.082,.08);zt=.17
        B.tube(b,'dsteel',[g(0,-half-.10,zt),g(0,half+.10,zt)],.040,pick(16,8,4),cap=not FARL)
        b.plate('dsteel',Polygon([(-half+.06,.02),(half-.06,.02),(half-.06,.055),(.085,.235),(.06,.275),(-.06,.275),(-.085,.235),(-half+.06,.055)]),frame(g(0,0,zt),Y,Z),.028,back=True,rim=not FARL)
        for e in(-1,1):  # cast feet, each a base, two cheeks and two studs
            c=e*(half+.03);b.tint=(.16,.15,.135)
            if FARL:b.bx('dsteel',g(0,c+e*.03,.06),(.2,.2,.14),Matrix((X,Yy,N)).transposed());continue
            M3=Matrix((Xy,Yy,N)).transposed();b.bx('dsteel',g(0,c+e*.06,.035),(.20,.30,.03),M3)
            b.plate('dsteel',Polygon([(-.095,.0),(.095,0),(.085,.09),(.058,.155),(.0,.175),(-.058,.155),(-.085,.09)]),frame(g(0,c-e*.05,.05),Xy,N),.028)
            b.plate('dsteel',Polygon([(0,0),(.15,0),(.13,.035),(.02,.12),(0,.12)]),frame(g(.0,c-e*.035,.05),Yy*e,N),.022)
            for q in(-1,1):b.tint=(.42,.37,.24) if q>0 else (.3,.29,.27);b.bolt('dsteel',g(q*.06,c+e*.14,.05),N,.026,.024,6,.10)
        if not FARL:
            for e in(-1,1):  # the studs come out below: a washer and a nut in a round hollow
                q=g(.06,e*(half+.17),-th+.030);b.tint=(.10,.085,.07);B.tube(b,'dsteel',[q+N*.02,q-N*.008],.062,pick(20,10,4));b.tint=(.13,.105,.085);b.bolt('dsteel',q-N*.006,-N,.038,.030,6,.012)
        # shackle: blue bow, yellow pin
        ap=g(0,0,zt)+Z*.245;top=at(r,0,arcz(r)-.13)
        ap=V((ap.x,ap.y,ap.z));
        if not FARL:
            b.tint=(.05,.10,.30);P=[ap+X*(.030*q_)+Z*z for q_,z in((-1,-.005),(-1.15,.05),(-1.1,.09),(-.6,.13),(0,.145),(.6,.13),(1.1,.09),(1.15,.05),(1,-.005))];B.tube(b,'paint',P,.014,pick(8,4,3))
            b.tint=(.52,.48,.10);B.tube(b,'paint',[ap-X*.065,ap+X*.065],.017,pick(8,5,3))
        b.tint=(.15,.145,.14);b.chain('dsteel',ap+Z*.13,V((top.x,top.y,top.z))-Z*.13,.135,.0125,.05)
        # clevis on the pipe
        b.tint=DK
        if FARL:continue
        b.plate('dsteel',Polygon([(-.06,.05),(.06,.05),(.05,-.06),(.03,-.10),(-.03,-.10),(-.05,-.06)]),frame(top,X,Z),.03)
        b.tint=(.30,.29,.26);P=[top+T*(.028*q_)+Z*z for q_,z in((-1,-.06),(-1.1,-.11),(-.6,-.15),(0,-.165),(.6,-.15),(1.1,-.11),(1,-.06))];B.tube(b,'dsteel',P,.012,pick(8,4,3));B.tube(b,'dsteel',[top-Z*.065-T*.05,top-Z*.065+T*.05],.014,pick(8,5,3))
    # ---- foot: pipe end with fins, hinge box, two curved side plates, step, base plate on studs
    e0,e1=ARC[-2],ARC[-1];D=(at(e1[0],0,e1[1])-at(e0[0],0,e0[1])).normalized();E=at(e1[0],0,e1[1]);S_=D.cross(T).normalized();b.tint=DK
    if not FARL:
        b.bx('dsteel',E+D*.02,(.36,.46,.045),Matrix((S_,T,D)).transposed());b.bx('dsteel',E+D*.10,(.045,.46,.15),Matrix((S_,T,D)).transposed())
        for q in(-1,1):
            b.plate('dsteel',Polygon([(.12,0),(.235,0),(.225,.05),(.15,.30),(.13,.33),(.12,.33)]),frame(E,T*q,-D),.018)
            b.plate('dsteel',Polygon([(.12,0),(.18,0),(.15,.22),(.12,.24)]),frame(E,S_*q,-D),.018)
    BZ=.52;bx_=7.22;hx=E+D*.11;h=hx.dot(Z)-BZ;dx=hx.dot(R)-bx_
    for q in(-1,1):  # side plates: narrow at the pin, flared and hollow at the bottom, with an oval bite out of the lower edge
        t=q*.245;n=pick(12,6,3)
        L1=[(dx-.10-.0*k/n-(.20)*(k/n)**2.2,h*(1-k/n)) for k in range(n+1)];L2=[(dx+.11+.24*(k/n)**.75,h*(1-k/n)) for k in range(n+1)]
        cap=[(dx+.105*math.cos(u),h+.105*math.sin(u)) for u in np.linspace(0,pi,pick(9,5,3))][::-1]
        po=Polygon(L1[::-1]+cap+L2).buffer(0)
        if not FARL:po=po.difference(Polygon([(-.02+.15*math.cos(u),.0+.14*math.sin(u)) for u in np.linspace(0,2*pi,pick(28,12,6),endpoint=False)]))
        b.tint=DK;b.plate('dsteel',po,frame(at(bx_,t,BZ+.02),R,Z),.026,rim=not FARL)
        if not FARL:b.tint=(.17,.16,.145);b.bolt('dsteel',hx+T*q*.258,T*q,.052,.05,6);b.ring('dsteel',hx+T*q*.262,T,.062,.012,pick(20,10,6),pick(6,4,3))
    b.tint=DK
    if not FARL:B.tube(b,'dsteel',[hx-T*.25,hx+T*.25],.05,pick(16,8,4));b.bx('dsteel',at(bx_+.05,0,BZ+h*.50),(.22,.47,.02),Matrix((R,T,Z)).transposed())
    b.tint=(.12,.113,.105);b.bx('dsteel',at(bx_,0,BZ),(.72,.72,.028),Matrix((R,T,Z)).transposed())
    for u in(-1,1):
        for v in(-1,1):
            if FARL:continue
            c=at(bx_+u*.30,v*.30,0);b.tint=(.44,.42,.36);B.tube(b,'dsteel',[c+Z*.36,c+Z*(.68)],.019,pick(10,5,3))
            for z in(.43,.49,.514,.55):b.bolt('dsteel',c+Z*z,Z,.036,.024,6)
    # ---- granite base slab, long side across
    W0,W1=2.75+rr(-.15,.2),1.45+rr(-.08,.1);o=at(bx_-.02,-W0/2,.20);f2=lambda x,y,z,o=o:o+T*x-R*y+Z*z
    rock(b,'granite',f2,W0,W1,W1+rr(-.12,.12),.44,rr(.20,.24),seed=i+11,col=(.52,.50,.455),amp=1.1,groove=.013,gtop=.8)
# ---- hub: five sided box, lids, and the pole on top
b.tint=DK;n=5;q=[(.40*math.cos(2*pi*k/5-pi/2+pi/5),.40*math.sin(2*pi*k/5-pi/2+pi/5)) for k in range(5)];F=lambda z:frame((0,0,z),(1,0,0),(0,1,0))
b.plate('dsteel',Polygon(q),F(5.70),.52)
for z in(5.975,5.425):b.plate('dsteel',Polygon(q).buffer(.05,join_style=2),F(z),.03)
if not FARL:
    b.tint=(.16,.15,.14)
    for k in range(10):
        a=2*pi*k/10+.2;b.bolt('dsteel',(.30*math.cos(a),.30*math.sin(a),5.99),(0,0,1),.03,.02)
    b.tint=(.82,.81,.78);B.tube(b,'paint',[(0,0,5.98),(0,0,7.22)],.045,pick(16,8,4));b.tint=(.10,.10,.10)
    for k in range(5):b.ring('paint',(0,0,6.2+k*.2),(0,0,1),.046,.004,pick(16,8,4),3)
    b.tint=(.7,.69,.66);b.ball('paint',(0,0,7.23),.06,pick(12,6,4),(1,1,.5))
else:b.tint=(.82,.81,.78);B.tube(b,'paint',[(0,0,5.98),(0,0,7.22)],.05,3,cap=False)
b.tint=(.13,.125,.12);b.chain('dsteel',(0,0,1.15),(0,0,5.42),.13,.011,.045)
# ---- fire dish: shallow eight sided steel pan on blocks, with logs
Ro=.95;m=8;ang=lambda k:2*pi*(k+.5)/m
b.tint=(.07,.06,.055)
pr=[(.16,.36),(.40,.37),(Ro,.66)];
for sgn in(1,-1):
    P=[[V((r*math.cos(ang(k)),r*math.sin(ang(k)),z-(.0 if sgn>0 else .02))) for r,z in [(0,.36)]+pr[1:]] for k in range(m+1)];b.grid('iron',P,flip=sgn>0,smooth=False)
if not FARL:
    for k in range(m):b.tint=(.09,.075,.065);b.bar('iron',(Ro*math.cos(ang(k)),Ro*math.sin(ang(k)),.66),(Ro*math.cos(ang(k+1)),Ro*math.sin(ang(k+1)),.66),.03,.03)
b.tint=(.33,.29,.24)
for k in range(3):a=k*2.1+.3;b.bx('wood' if k else 'granite',(.27*math.cos(a),.27*math.sin(a),.17),(.42,.26,.34),Matrix.Rotation(a+.4,3,'Z'))
for k in range(pick(9,7,3)):
    a=rr(0,pi);d=V((math.cos(a),math.sin(a),rr(-.15,.25)));c=V((rr(-.25,.25),rr(-.25,.25),.50+.045*k));l=rr(.35,.55);c=C=V(c);b.tint=(.07,.055,.045) if k%3 else (.20,.15,.11)
    P=[c+d*(x*l)+V((0,0,.02*math.sin(x*5+k))) for x in(-1,-.3,.4,1)];B.tube(b,'bark' if 'bark' in MEAN else 'wood',P,[.07,.075,.065,.05],pick(10,6,4))
for k in range(3 if FARL else 9):
    a=k*2.4;r=.12+.05*k;FL.append([round(r*math.cos(a),3),round(r*math.sin(a),3),.52,round(rr(.16,.24),3),0,0,1,3])
if LOD==0:import json;json.dump(FL,open('out/temple-of-gravity_fire.json','w'))
save('temple-of-gravity',(b,'body'))
