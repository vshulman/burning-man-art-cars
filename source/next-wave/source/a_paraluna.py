# Paraluna (Christopher Schardt, 2018): a 28 ft wheel of 48 LED spokes under the tip of a towable boom lift. The lights are drawn by the page (disc.py); here are the wheel itself and the lift.
# Sizes: wheel 8.53 m (artist). Lift from the artist's side view, with the wheel as the ruler, and stretched out as in the night photos. x across, front -y, wheel over the origin
from nwlib import *
random.seed(48);TAU=2*pi;Z=V((0,0,1));X_=V((1,0,0))
NEW=dict(plas=(1,1,1),rubb=(.095,.095,.095),lens=(1,1,1),alu=(.62,.62,.61));MEAN.update(NEW);mm('plas',(1,1,1),.5);mm('rubb',(1,1,1),.85);mm('lens',(1,1,1),.2);mm('alu',(1,1,1),.4,.8)
S0,BO,DI,BA,RO=K(),K(),K(),K(),K()       # stands still, boom, wheel, lift cylinder, its rod
WH=(.60,.585,.54);GR=(.23,.235,.235);DK=(.05,.05,.052);BK=(.022,.022,.023);ST=(.50,.49,.46);CH=(.62,.62,.61);RB=(.030,.029,.027)
P_='paint' if not FARL else 'flat';F_='frame' if not FARL else 'flat'
def bx(b,m,c,s,t,R=None):
    b.tint=t;b.bx(m,c,s,R)
def bar(b,m,a,c,w,h,t,up=(0,0,1)):b.bar(m,V(a),V(c),w,h,t,up)
def cyl(b,m,a,c,r,t,n=None):  # closed round bar
    a,c=V(a),V(c);L=(c-a).length;b.tint=t;b.lathe(m,a,(c-a).normalized(),[(0,0),(0,r*.93),(r*.07,r),(L-r*.07,r),(L,r*.93),(L,0)] if HQ else [(0,0),(0,r),(L,r),(L,0)],n or pick(28,12,6))
def bolt(b,p,n,r=.016,t=ST):
    if not HQ:return
    p=V(p);n=V(n).normalized();b.tint=t;b.lathe('steel',p,n,[(0,r*1.5),(.003,r*1.5),(.0031,r),(.012,r),(.014,r*.8),(.014,0)],6)
def boxbeam(b,a,c,w,h,t,m=None,up=(0,0,1),r=.02,cap=True):  # square tube with rounded corners
    if FARL:bar(b,'flat',a,c,w,h,t,up);return
    a,c=V(a),V(c);d=(c-a).normalized();x=V(up).cross(d).normalized();u=d.cross(x);k=pick(4,2,1);Q=[]
    for sx,sz,a0 in((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,3*pi/2)):
        for i in range(k+1):q=a0+pi/2*i/k;Q.append((sx*(w/2-r)+r*math.cos(q),sz*(h/2-r)+r*math.sin(q)))
    n=len(Q);b.tint=t;L=(c-a).length;U=[0]
    for i in range(n):U.append(U[-1]+math.dist(Q[i],Q[(i+1)%n]))
    pts=[p+x*q[0]+u*q[1] for p in(a,c) for q in Q+[Q[0]]];uv=[(l,U[i]) for l in(0,L) for i in range(n+1)]
    b.add(m or P_,pts,[(i,i+1,n+1+i+1,n+1+i) for i in range(n)],uv,True)
    if cap:
        b.add(m or P_,[a+x*q[0]+u*q[1] for q in Q],[tuple(range(n))[::-1]],[(q[0],q[1]) for q in Q],False);b.add(m or P_,[c+x*q[0]+u*q[1] for q in Q],[tuple(range(n))],[(q[0],q[1]) for q in Q],False)
def plate(b,P,t,th,m=None):  # flat plate in the y-z plane at x, thickness th; P: (x,[(y,z)...])
    x,q=P;area=sum(q[i][0]*q[(i+1)%len(q)][1]-q[(i+1)%len(q)][0]*q[i][1] for i in range(len(q)));q=q if area>0 else q[::-1];n=len(q);b.tint=t;m=m or P_
    A_=[V((x+th/2,*p)) for p in q];B_=[V((x-th/2,*p)) for p in q]
    b.add(m,A_,[tuple(range(n))],list(q),False);b.add(m,B_,[tuple(range(n))[::-1]],list(q),False)
    for i in range(n):j=(i+1)%n;b.add(m,[A_[i],B_[i],B_[j],A_[j]],[(0,1,2,3)],[(0,0),(th,0),(th,.2),(0,.2)],False)
def pin(b,y,z,w,r=.035):  # pivot pin right through, with its retaining plates
    if FARL:return
    cyl(b,'steel',(-w/2,y,z),(w/2,y,z),r,ST,pick(20,8,6))
    for s in(-1,1):bolt(b,(s*w/2,y,z),(s,0,0),.014)
def hose(b,P,r=.011,t=BK):
    if FARL:return
    b.tint=t;b.tube('rubb',cat(P,pick(8,3,1)),r,pick(8,4,3),cap=False)
def sticker(b,x,y,z,w,h,t=(.62,.50,.05)):  # plain warning label, no words
    if not HQ:return
    s=1 if x>0 else -1;b.tint=t;v=[V((x+s*.0015,y-w/2,z-h/2)),V((x+s*.0015,y+w/2,z-h/2)),V((x+s*.0015,y+w/2,z+h/2)),V((x+s*.0015,y-w/2,z+h/2))];b.add('plas',v if s>0 else v[::-1],[(0,1,2,3)],None,False)
# ---- where things are. The lift stands behind (+y), its riser leans away and the boom comes back over the people
BY=7.35                                   # middle of the turntable
R0=V((0,BY-.10,1.42));R1=V((0,BY-.18,1.17))   # two parallel riser arms start here
ra=math.radians(48);RL=2.05;rd=V((0,math.cos(ra),math.sin(ra)))
U0=R0+rd*RL;U1=R1+rd*RL                   # and end on the upright
K0=V((0,U0.y+.10,U0.z+.62))               # boom pivot
T0=V((0,1.62,9.72));bd=(T0-K0).normalized();BL_=(T0-K0).length;bn=X_.cross(bd)*-1;bn=bn if bn.z>0 else -bn
TILT=math.radians(20);HC=V((0,0,8.35));N0=V((0,math.sin(TILT),math.cos(TILT)))   # wheel middle and its axis
H0=HC+N0*1.02                             # where the wheel hangs from the jib
print('PIVOT K',tuple(round(v,3) for v in K0),'H',tuple(round(v,3) for v in H0),'HC',tuple(HC),'boom',round(BL_,2))
# ---- undercarriage: frame on two wheels, drawbar, four legs with round feet
b=S0
boxbeam(b,(-.30,BY-1.15,.60),(-.30,BY+1.0,.60),.10,.16,WH);boxbeam(b,(.30,BY-1.15,.60),(.30,BY+1.0,.60),.10,.16,WH)
for y in(-1.0,-.35,.35,.95):boxbeam(b,(-.30,BY+y,.60),(.30,BY+y,.60),.10,.12,WH)
bx(b,P_,(0,BY,.695),(.86,.95,.03),WH)
boxbeam(b,(-.26,BY-1.15,.60),(-.03,BY-2.35,.56),.08,.10,WH);boxbeam(b,(.26,BY-1.15,.60),(.03,BY-2.35,.56),.08,.10,WH);boxbeam(b,(0,BY-2.2,.56),(0,BY-2.75,.56),.08,.08,WH)
if not FARL:
    cyl(b,'steel',(0,BY-2.75,.60),(0,BY-2.92,.60),.045,DK);b.tint=DK;b.ball('steel',(0,BY-2.95,.60),.06,pick(12,6,4))
    cyl(b,'steel',(.12,BY-2.45,.22),(.12,BY-2.45,.95),.028,ST);cyl(b,'rubb',(.09,BY-2.45,.10),(.15,BY-2.45,.10),.10,RB);b.tint=DK;b.tube('frame',[V((.12,BY-2.45,.95)),V((.12,BY-2.55,.97)),V((.12,BY-2.56,1.05))],.012,pick(8,4,3))
    for s in(-1,1):b.tint=(.42,.42,.41);b.tube('steel',cat([V((s*.10,BY-2.3,.52)),V((s*.05,BY-2.55,.36)),V((s*.02,BY-2.8,.5))],pick(8,3,1)),.008,pick(6,4,3))
# axle, tyres, fenders
cyl(b,'steel' if not FARL else 'flat',(-.78,BY+.15,.36),(.78,BY+.15,.36),.045,DK)
for s in(-1,1):
    o=V((s*.78,BY+.15,.36));b.tint=RB;b.lathe('rubb' if not FARL else 'flat',o,(s,0,0),[(-.085,.20),(-.10,.24),(-.10,.325),(-.075,.355),(-.03,.362),(.03,.362),(.075,.355),(.10,.325),(.10,.24),(.085,.20)] if HQ else [(-.10,.2),(-.10,.34),(-.05,.36),(.05,.36),(.10,.34),(.10,.2)],pick(48,18,10))
    b.tint=WH;b.lathe(P_,o,(s,0,0),[(.086,.205),(.07,.20),(.05,.185),(.045,.12),(.07,.11),(.075,.06),(.09,.055),(.095,0)] if not FARL else [(.08,.2),(.05,.12),(.08,0)],pick(36,14,8))
    b.tint=DK;b.lathe('steel' if not FARL else 'flat',o,(s,0,0),[(-.09,0),(-.09,.12),(-.06,.13),(-.06,.21)],pick(28,12,6))
    if HQ:
        for i in range(5):a=TAU*i/5;bolt(b,o+V((s*.072,.085*math.cos(a),.085*math.sin(a))),(s,0,0),.011)
        for i in range(60):   # tread
            a=TAU*i/60;r=.364;c=o+V((0,r*math.cos(a),r*math.sin(a)));R=Matrix.Rotation(a,3,'X')
            for q in(-.05,0,.05):bx(b,'rubb',c+V((q,0,0)),(.036,.022,.010),RB,R)
    F=[(s*.78,BY+.15+.45*math.cos(t),.36+.45*math.sin(t)) for t in np.linspace(.35,pi-.35,pick(16,8,4))]
    b.tint=WH;b.board(P_ if not FARL else 'flat',F,[V((0,p[1]-BY-.15,p[2]-.36)).normalized() for p in F],.24,.012)
# legs
for sx,sy in((-1,-1),(1,-1),(-1,1),(1,1)):
    a=V((sx*.32,BY+sy*.82,.70));k=V((sx*1.55,BY+sy*1.62,.52));d=(k-a).normalized();side=Z.cross(d).normalized()
    boxbeam(b,a,k,.11,.13,WH);f=V((k.x,k.y,.0))
    for q in(-1,1):boxbeam(b,a+side*q*.0+V((0,0,.02)),a+d*.35+V((0,0,.02)),.15,.17,WH) if q>0 else None
    m1=a+d*.45+V((0,0,.12));m0=a+V((0,0,.32));cyl(b,'steel' if not FARL else 'flat',m0,m0.lerp(a+d*.95+V((0,0,.07)),.55),.045,DK);cyl(b,'steel' if not FARL else 'flat',m0.lerp(a+d*.95+V((0,0,.07)),.5),a+d*.95+V((0,0,.07)),.026,CH)
    if not FARL:
        plate(b,(a.x+sx*.03,[(a.y-.09,.62),(a.y+.09,.62),(a.y+.06,1.10),(a.y-.06,1.10)]),WH,.02)
        cyl(b,'steel',(k.x,k.y,.09),(k.x,k.y,.50),.03,ST);b.tint=DK;b.lathe('steel',(k.x,k.y,.0),(0,0,1),[(0,.15),(.02,.15),(.035,.135),(.05,.06),(.10,.045),(.12,0)],pick(32,14,8))
        for q in(-1,1):hose(b,[a+V((0,0,.38)),a+d*.2+V((0,0,.20))+side*q*.03,a+d*.5+V((0,0,.12))+side*q*.05,a+d*.8+V((0,0,.14))+side*q*.03],.008)
        # a pad of timber under every foot, as on any soft ground
    else:cyl(b,'flat',(k.x,k.y,0),(k.x,k.y,.5),.05,DK);bx(b,'flat',(k.x,k.y,.02),(.28,.28,.04),DK)
# battery and control boxes
for s in(-1,1):
    c=(s*.62,BY-.72,.80);bx(b,P_ if not FARL else 'flat',c,(.42,.62,.34),WH)
    if not FARL:
        bx(b,'plas',(c[0],c[1],c[2]+.18),(.44,.64,.03),GR)
        if HQ:
            for q in(-1,1):bx(b,'steel',(c[0]+s*.215,c[1]+q*.18,c[2]+.13),(.012,.05,.09),ST)
            for i in range(5):bx(b,'frame',(c[0]+s*.211,c[1],c[2]-.10+i*.035),(.004,.34,.012),BK)
if not FARL:
    bx(b,'plas',(.62,BY+.75,.86),(.30,.36,.36),GR);bx(b,'plas',(.775,BY+.75,.90),(.012,.28,.20),BK)
    if HQ:
        for i in range(6):b.tint=[(.5,.03,.02),(.02,.30,.05),(.5,.5,.5)][i%3];b.lathe('plas',(.782,BY+.65+.1*(i%3),.86+.08*(i//3)),(1,0,0),[(0,.018),(.012,.018),(.016,.012),(.016,0)],14)
# turntable
b.tint=DK;b.lathe('steel' if not FARL else 'flat',(0,BY,.71),(0,0,1),[(0,.40),(.05,.40),(.055,.36),(.10,.36),(.105,.40),(.14,.40),(.14,0)],pick(56,20,10))
if HQ:
    for i in range(24):a=TAU*i/24;bolt(b,(.38*math.cos(a),BY+.38*math.sin(a),.85),(0,0,1),.012)
for s in(-1,1):plate(b,(s*.20,[(BY-.38,.85),(BY+.40,.85),(BY+.30,1.10),(BY+.03,1.53),(BY-.24,1.53),(BY-.34,1.25)]),WH,.03)
bx(b,P_ if not FARL else 'flat',(0,BY+.05,.93),(.40,.60,.14),WH)
# riser: two parallel arms, upper one a pair, with the lift cylinder between them
def pair(b,a,c,w,h,off,t):
    for s in(-1,1):boxbeam(b,V(a)+X_*s*off,V(c)+X_*s*off,w,h,t)
boxbeam(b,R0-rd*.06,U0+rd*.06,.17,.17,WH);pair(b,R1-rd*.05,U1+rd*.05,.055,.12,.135,WH)
for p in(R0,R1,U0,U1):pin(b,p.y,p.z,.47)
c0=V((0,BY+.12,.98));c1=R0+rd*1.35+V((0,.05,-.10));cyl(b,'steel' if not FARL else 'flat',c0,c0.lerp(c1,.62),.055,DK);cyl(b,'steel' if not FARL else 'flat',c0.lerp(c1,.6),c1,.033,CH)
if HQ:
    for s in(-1,1):hose(b,[c0+V((s*.05,0,.1)),R0+rd*.35+V((s*.11,-.06,.1)),R0+rd*1.2+V((s*.10,-.10,.12)),U0+V((s*.12,-.14,.2)),K0+V((s*.12,-.16,-.05)),K0+bd*.35+bn*-.16+X_*s*.07],.013)
    sticker(b,.0851,R0.y+rd.y*.9,R0.z+rd.z*.9,.10,.07);sticker(b,.2151,BY,1.05,.12,.08)
# upright: two cheek plates that carry the boom
for s in(-1,1):plate(b,(s*.185,[(U1.y-.14,U1.z-.12),(U1.y+.12,U1.z-.12),(K0.y+.22,U0.z+.10),(K0.y+.18,K0.z+.12),(K0.y-.08,K0.z+.12),(U0.y-.16,U0.z+.18)]),WH,.03)
bx(b,P_ if not FARL else 'flat',(0,K0.y+.185,U0.z+.33),(.36,.03,.50),WH);pin(b,K0.y,K0.z,.46,.05)
C0=V((0,U0.y-.06,U0.z+.10));pin(b,C0.y,C0.z,.42,.03)
# ---- the boom: three square tubes that slide into each other, cable track on top, jib with two parallel arms
b=BO;s1,s2,s3=.40*BL_,.72*BL_,BL_
boxbeam(b,K0-bd*.22,K0+bd*s1,.235,.29,WH,up=bn);boxbeam(b,K0+bd*(s1-.05),K0+bd*s2,.185,.235,WH,up=bn);boxbeam(b,K0+bd*(s2-.05),T0,.135,.18,WH,up=bn)
def at(l,u=0,x=0):return K0+bd*l+bn*u+X_*x
M_=Matrix((-X_,bd,bn)).transposed()
def bb(m,l,u,x,s,t):bx(b,m,at(l,u,x),s,t,M_)
if not FARL:
    for l,w,h in((s1,.235,.29),(s2,.185,.235)):   # collar at each step
        for q in(-1,1):bb('paint',l-.05,q*(h/2+.008),0,(w+.05,.11,.018),WH);bb('paint',l-.05,0,q*(w/2+.012),(.018,.11,h+.03),WH)
        for q in(-1,1):
            for r in(-1,1):bolt(b,at(l-.05,r*h*.28,q*(w/2+.021)),(q,0,0),.012);bolt(b,at(l-.05,r*(h/2+.017),q*w*.28),bn*r,.012)
    # cable track: links lie along the boom and fold back at the end
    c0_,c1_=.55,s2-.25;h0=.29/2+.05;nl=pick(74,1,1)
    if HQ:
        for i in range(nl):l=c0_+(c1_-c0_)*(i+.5)/nl;L=(c1_-c0_)/nl;bb('plas',l,h0+.035,0,(.115,L*.80,.060),BK);bb('plas',l,h0+.035,0,(.098,L*1.01,.044),(.032,.032,.034))
        P=[at(c1_+.09*math.sin(t),h0+.125-.09*math.cos(t)) for t in np.linspace(0,pi,16)];b.tint=BK;b.board('plas',P,[V(p-at(c1_,h0+.125)) for p in P],.115,.055)
        for i in range(30):l=c1_-(c1_-s1)*(i+.5)/30*.9;bb('plas',l,h0+.215,0,(.115,.075,.060),BK)
        bb('steel',(c0_+c1_)/2,h0,0,(.14,c1_-c0_,.006),ST)
        for i in range(7):bb('steel',c0_+(s1-c0_)*(i+.5)/7,.29/2+.024,0,(.10,.03,.05),ST)
    else:bb('plas',(c0_+c1_)/2,h0+.035,0,(.115,c1_-c0_,.062),BK);bb('plas',c1_-(c1_-s1)*.45,h0+.215,0,(.115,(c1_-s1)*.9,.06),BK)
    A1=at(1.75,-.29/2-.07)
    for q in(-1,1):   # ears for the cylinder
        b.tint=WH;bb('paint',1.75,-.29/2-.04,q*.075,(.02,.20,.15),WH)
    cyl(b,'steel',A1-X_*.10,A1+X_*.10,.028,ST)
    for q in(-1,1):hose(b,[at(-.1,.05,q*.135),at(.4,.03,q*.135),at(s1*.6,-.05,q*.13),at(s1-.2,-.08,q*.13)],.012)
    if HQ:
        for q in(-1,1):sticker(b,q*.1176,at(1.1).y,at(1.1).z,.16,.11);sticker(b,q*.1176,at(2.2).y,at(2.2).z,.10,.07,(.45,.05,.03))
else:bar(b,'flat',at(.55,.2),at(s2-.2,.2),.11,.07,BK,bn)
A1=at(1.75,-.29/2-.07)
# jib
jt=H0+V((0,.30,.20));jd=(jt-T0).normalized();ju=X_.cross(jd);ju=ju if ju.z>0 else -ju
if not FARL:
    for s in(-1,1):plate(b,(s*.095,[(T0.y+.16,T0.z-.16),(T0.y+.02,T0.z-.26),(T0.y-.13,T0.z-.16),(T0.y-.13,T0.z+.10),(T0.y+.02,T0.z+.16)]),WH,.02)
boxbeam(b,T0+ju*.08,jt+ju*.08,.08,.09,WH,up=ju);boxbeam(b,T0-ju*.10,jt-ju*.10,.07,.07,WH,up=ju)
cyl(b,'steel' if not FARL else 'flat',T0-ju*.10,T0.lerp(jt,.55)+ju*.03,.032,DK,pick(20,8,4))
for s in(-1,1):plate(b,(s*.075,[(jt.y+.09,jt.z-.20),(jt.y+.09,jt.z+.17),(jt.y-.06,jt.z+.17),(H0.y-.07,H0.z+.10),(H0.y-.07,H0.z-.08),(H0.y+.08,H0.z-.09)]),WH,.02)
for p in(T0+ju*.08,T0-ju*.10,jt+ju*.08,jt-ju*.10):pin(b,p.y,p.z,.24,.022)
# the rotator that tips the wheel
cyl(b,'steel' if not FARL else 'flat',H0-X_*.15,H0+X_*.15,.075,DK)
if HQ:
    for s in(-1,1):
        for i in range(8):a=TAU*i/8;bolt(b,H0+V((s*.15,.05*math.cos(a),.05*math.sin(a))),(s,0,0),.007)
    hose(b,[at(s2+.1,.10,.03),at(BL_-.3,.12,.03),T0+ju*.22,jt+ju*.24+X_*.03,H0+V((0,.02,.2)),H0+V((0,.01,.08))],.010);hose(b,[at(s2+.1,.10,-.03),at(BL_-.3,.12,-.03),T0+ju*.20,jt+ju*.21-X_*.03,H0+V((-.05,.02,.17)),H0+V((-.05,.01,.06))],.008,(.05,.05,.12))
# ---- lift cylinder and rod
cv=(A1-C0).normalized();CL=(A1-C0).length;cyl(BA,'steel' if not FARL else 'flat',C0,C0+cv*CL*.60,.058,DK);cyl(RO,'steel' if not FARL else 'flat',C0+cv*CL*.50,A1,.034,CH)
if not FARL:cyl(BA,'steel',C0+cv*CL*.57,C0+cv*CL*.61,.066,DK);cyl(BA,'steel',C0-X_*.07,C0+X_*.07,.05,DK);cyl(RO,'steel',A1-X_*.045,A1+X_*.045,.045,DK)
# ---- the wheel: stainless hub drum, 48 thin spokes that droop like a parasol, two rings of cord and one at the rim
b=DI;ux=X_;vy=N0.cross(ux);R_=4.267
def W(r,a,h=0):return HC+(ux*math.cos(a)+vy*math.sin(a))*r+N0*(h-.30*(r/R_)**1.6)
def hubp(P,m,t,n=None):b.tint=t;b.lathe(m,HC,N0,P,n or pick(64,24,8))
m='steel' if not FARL else 'flat';SS=(.55,.55,.535)
hubp([(.10,0),(.10,.235),(.115,.25),(.70,.25),(.715,.235),(.715,.0)],m,SS)
if not FARL:
    hubp([(.02,.0),(.02,.30),(.03,.31),(.095,.31),(.105,.30),(.105,.24)],'steel',(.45,.45,.44));hubp([(.715,.10),(.80,.10),(.80,.0)],'steel',DK);hubp([(.80,.0),(.80,.055),(1.0,.055)],'steel',ST)
    hubp([(-.02,0),(-.02,.075),(.02,.085)],'steel',SS)
    if HQ:
        for z in(.16,.42,.66):b.ring('steel',HC+N0*z,N0,.251,.006,72,8)
        for i in range(12):
            a=TAU*i/12
            for z in(.13,.69):q=ux*math.cos(a)+vy*math.sin(a);bolt(b,HC+q*.25+N0*z,q,.010)
        for i in range(3):   # doors to the little computers inside
            a=TAU*(i+.25)/3;P=[[HC+(ux*math.cos(a+s*.42)+vy*math.sin(a+s*.42))*.2535+N0*z for s in np.linspace(-1,1,9)] for z in(.61,.38,.21)];b.tint=(.47,.47,.455);b.grid('steel',P,[[(j*.03,i_*.2) for j in range(9)] for i_ in range(3)])
        for i in range(48):q=ux*math.cos(TAU*(i+.5)/48)+vy*math.sin(TAU*(i+.5)/48);bolt(b,HC+q*.28+N0*.105,N0,.007)
else:hubp([(.0,0),(.0,.3),(.1,.3)],'flat',SS);cyl(b,'flat',HC+N0*.7,H0,.05,ST)
AL=(.44,.44,.43);WD=(.33,.24,.14);k=pick(18,6,2)
for i in range(48):
    a=TAU*i/48;t=-ux*math.sin(a)+vy*math.cos(a);r=[.10+(R_-.10)*j/k for j in range(k+1)]
    if FARL:
        P=[W(q,a) for q in r];b.tint=(.16,.155,.145)
        for j in range(k):b.add('flat',[P[j]-t*.022,P[j]+t*.022,P[j+1]+t*.022,P[j+1]-t*.022],[(0,1,2,3),(3,2,1,0)] if 0 else [(0,1,2,3)],None,False);b.add('flat',[P[j]-t*.022,P[j]+t*.022,P[j+1]+t*.022,P[j+1]-t*.022],[(3,2,1,0)],None,False)
        continue
    b.thin=True;b.tint=vary(AL,.05);b.board('alu',[W(q,a,.013) for q in r],-N0,.036,.012)   # aluminium strip, lights below it
    if HQ:
        b.tint=vary(WD,.1);b.board('wood',[W(q,a,.036) for q in r[1:-1]],N0,.018,.034)       # and a wooden rib along its back
        for j in range(9):q=.35+j*.46;bolt(b,W(q,a,.053),N0,.005)
    b.tint=(.30,.30,.29);b.board('plas',[W(q,a,.0055) for q in r],-N0,.024,.003)              # the strip of lights, switched off
    if HQ:
        b.tint=(.62,.61,.56);n=100
        for j in range(n):q=.22+(R_-.24)*j/(n-1);c=W(q,a,.0028);e=(ux*math.cos(a)+vy*math.sin(a))*.009;b.add('lens',[c-e-t*.006,c+e-t*.006,c+e+t*.006,c-e+t*.006],[(3,2,1,0)],None,False)
for rr_,sg in((1.42,.004),(2.85,.006),(R_-.012,.02)):   # the cords sag a little between spokes
    if FARL and rr_<4:continue
    b.tint=(.42,.41,.38);n=48;P=[]
    for i in range(n):
        a=TAU*i/n
        for j in range(pick(4,1,1)):q=j/pick(4,1,1);P.append(W(rr_*(1-(.0021 if j else 0)*4*q*(1-q)*2),a+TAU/n*q,.02-sg*4*q*(1-q)))
    B.tube(b,'rubb' if not FARL else 'flat',P,.0045 if HQ else .006 if NEAR else .014,pick(6,3,3),closed=True)
if __name__=='__main__':save('paraluna',(S0,'body'),(BO,'mv1'),(DI,'mv2'),(BA,'mv3'),(RO,'mv4'));print('PIN C',tuple(round(v,3) for v in C0),'A',tuple(round(v,3) for v in A1))
