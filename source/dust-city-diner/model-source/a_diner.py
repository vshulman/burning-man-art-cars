# Dust City Diner (David Cole and Michael Brown, since 2008): a diner counter for a dozen guests on a flat trailer. From photos of 2008 to 2018.
# Faces -y (the end of the counter), z up, metres
from nwlib import *
import json
from mathutils.geometry import tessellate_polygon
random.seed(7);b=K();Z=V((0,0,1))
for k_,c_ in dict(pan=(.78,.78,.78),top=(1,1,1),wall=(1,1,1),sgn=(1,1,1),ltr=(1,1,1),shad=(1,1,1),lit=(1,1,1),man=(1,1,1),menu=(1,1,1),flag=(1,1,1),tyre=(.14,.12,.094),vin=(1,1,1),cer=(1,1,1),seat=(1,1,1),band=(1,1,1),tst=(1,1,1),liq=(1,1,1),lab=(1,1,1),clr=(1,1,1)).items():MEAN[k_]=c_;mm(k_,(1,1,1),.4)
YE=(.80,.50,.075);YS=(.86,.47,.06);RT=(.40,.012,.020);RD=(.42,.013,.016);KR=(.34,.015,.018);DECK=(.52,.50,.45);ST=(.55,.54,.52);DK=(.035,.033,.032);WH=(.72,.71,.68)
DZ,TZ=.74,1.74   # deck, counter top
F_,B_=-2.34,1.86 # panels: front and back end
hw=lambda y:1.10-.08*(y-F_)/(B_-F_)  # half width of the panels, a little wider in front
TAU=2*pi
def poly(m,rings,z0,z1,o=(0,0,0),x=(1,0,0),y=(0,1,0),c=None,back=True,sides=True,top=True,uv=1):  # flat shape with holes, lifted from z0 to z1 along x cross y
    if c:b.tint=c
    x,y,o=V(x),V(y),V(o);n=x.cross(y);A=[]
    for i,r in enumerate(rings):
        a=sum(r[j][0]*r[(j+1)%len(r)][1]-r[(j+1)%len(r)][0]*r[j][1] for j in range(len(r)));A.append(r if (a>0)==(i==0) else r[::-1])
    flat=[p for r in A for p in r];T=tessellate_polygon([[V((p[0],p[1],0)) for p in r] for r in A]);tr=[]
    for t in T:
        p=[flat[i] for i in t];s=(p[1][0]-p[0][0])*(p[2][1]-p[0][1])-(p[2][0]-p[0][0])*(p[1][1]-p[0][1])
        if abs(s)>1e-9:tr.append(tuple(t) if s>0 else tuple(t[::-1]))
    at=lambda p,z:o+x*p[0]+y*p[1]+n*z;U=[(p[0]*uv,p[1]*uv) for p in flat]
    if top:b.add(m,[at(p,z1) for p in flat],tr,U,False)
    if back:b.add(m,[at(p,z0) for p in flat],[t[::-1] for t in tr],U,False)
    if sides:
        for r in A:
            k=len(r);q=[];f=[];u=[];l=0
            for j in range(k):
                p0,p1=r[j],r[(j+1)%k];i=len(q);q+=[at(p0,z0),at(p1,z0),at(p1,z1),at(p0,z1)];d=math.dist(p0,p1);u+=[(l,0),(l+d,0),(l+d,z1-z0),(l,z1-z0)];l+=d;f.append((i,i+1,i+2,i+3))
            b.add(m,q,f,u,False)
def thin(r,e):  # fewer corners for the lighter versions
    a=[r[0]]
    for p in r[1:]:
        if math.dist(p,a[-1])>e:a.append(p)
    return a if len(a)>3 else r
def lathe(m,o,prof,n,c,ax=(0,0,1)):b.tint=c;B.lathe(b,m,o,ax,prof,n)
def box(m,c,s,t,R=None):
    b.tint=t
    if HQ and min(s)>.02:B.box(b,m,c,s,R,.006)
    else:b.bx(m,c,s,R)
# ---- trailer: deck, frame, wheels, jack
W=1.42
deck=[(-W,F_-.05),(-.98,F_-.46),(.98,F_-.46),(W,F_-.05),(W,1.15),(1.12,1.15),(1.12,2.02),(-1.12,2.02),(-1.12,1.15),(-W,1.15)]
if HQ:  # planks across, each with its own grey
    y=F_-.46;n=0
    while y<2.0:
        h=.185;y1=min(y+h-.006,2.02);w=lambda q:(.98+(q-(F_-.46))/.41*(W-.98)) if q<F_-.05 else (W if q<1.15 else 1.12);c=vary((.50,.475,.42),.14)
        for a,d in(((-w(y),y),(w(y),y)),):poly('wood',[[(-w(y),y),(w(y),y),(w(y1-.001),y1),(-w(y1-.001),y1)]],DZ-.04,DZ,c=c,uv=.8)
        y+=h
else:poly('wood',[deck],DZ-.04,DZ,c=(.46,.44,.39),back=False)
for s in(-1,1):
    b.tint=(.16,.045,.03)
    for p,q,w,h in(((s*.78,F_-.38,DZ-.12),(s*.78,2.1,DZ-.12),.07,.15),((s*1.10,F_+.1,DZ-.09),(s*1.10,1.98,DZ-.09),.05,.10)):b.bar('iron',p,q,w,h,c if 0 else (.20,.055,.035))
    b.bar('wood',(s*(W+.008),F_-.05,DZ-.03),(s*(W+.008),1.15,DZ-.03),.018,.075,(.40,.37,.32))
b.bar('iron',(-.98,F_-.44,DZ-.09),(.98,F_-.44,DZ-.09),.06,.10,(.20,.055,.035));b.bar('wood',(-.98,F_-.468,DZ-.03),(.98,F_-.468,DZ-.03),.018,.075,(.40,.37,.32))
b.bar('iron',(-1.1,2.0,DZ-.09),(1.1,2.0,DZ-.09),.07,.14,(.26,.07,.03))
if not FARL:
    for y in(F_+.5,F_+1.2,F_+1.9,F_+2.6,F_+3.3):b.bar('iron',(-W+.04,y,DZ-.08),(W-.04,y,DZ-.08),.05,.07,(.17,.05,.035))
    for s in(-1,1):b.bar('wood',(s*.98,F_-.468,DZ-.03),(s*(W+.008),F_-.055,DZ-.03),.018,.075,(.40,.37,.32))
b.bar('iron',(-.55,2.0,DZ-.14),(0,3.15,DZ-.14),.08,.12,(.16,.05,.03));b.bar('iron',(.55,2.0,DZ-.14),(0,3.15,DZ-.14),.08,.12,(.16,.05,.03))   # tongue
b.rod('frame',(0,3.0,0),(0,3.0,DZ-.1),.035,pick(10,6,4),DK);box('frame',(0,3.0,.015),(.16,.16,.03),DK)
if not FARL:b.ball('steel',(0,3.22,DZ-.12),.045)
for s in(-1,1):
    for y in(.42,1.16):
        R=.335;c=V((s*.99,y,R));n=pick(36,16,9);t=.11
        b.tint=(.13,.115,.095);B.lathe(b,'tyre',c,(s,0,0),[(-t,R*.60),(-t*1.05,R*.80),(-t*.86,R*.965),(-t*.4,R),(t*.4,R),(t*.86,R*.965),(t*1.05,R*.80),(t*.9,R*.60)],n)
        b.tint=(.60,.58,.54);B.lathe(b,'paint',c,(s,0,0),[(t*.9,R*.61),(t*.72,R*.57),(t*.25,R*.54),(t*.15,R*.36),(t*.42,R*.30),(t*.42,R*.16),(t*.85,R*.14),(t*.9,.0)],n)
        if HQ:
            for k in range(5):a=k*TAU/5;b.rivet('steel',c+V((s*t*.42,math.cos(a)*R*.23,math.sin(a)*R*.23)),(s,0,0),.012)
            for k in range(30):
                a=k*TAU/30
                for q in(-1,1):b.tint=(.10,.09,.075);b.bx('tyre',c+V((q*t*.46,math.cos(a)*R*.992,math.sin(a)*R*.992)),(t*.72,.012,.024),Matrix.Rotation(a,3,'X')@Matrix.Rotation(q*.4,3,'Z')) if 0 else b.bx('tyre',c+V((q*t*.46,math.cos(a)*R*.992,math.sin(a)*R*.992)),(t*.72,.022,.022),Matrix.Rotation(a,3,'X'))
    if not FARL:b.bar('iron',(s*.86,.42,.50),(s*.86,1.16,.50),.05,.05,(.14,.05,.035))
if not FARL:
    b.rod('iron',(-.95,.42,.335),(.95,.42,.335),.03,8,DK);b.rod('iron',(-.95,1.16,.335),(.95,1.16,.335),.03,8,DK)
JR=(.55,.02,.015)
for x,y in((0,F_-.15),(-.85,-.55),(.85,-.55)):   # red jack stands on a block
    box('wood',(x,y,.045),(.26,.22,.09),(.34,.27,.19))
    for sx in(-1,1):
        for sy in(-1,1):b.bar('paint',(x+sx*.115,y+sy*.10,.09),(x+sx*.03,y+sy*.03,.40),.028,.028,JR)
    if not FARL:b.ring('paint',(x,y,.17),(0,0,1),.125,.009,4,4)
    b.rod('steel',(x,y,.33),(x,y,DZ-.09),.022,pick(8,5,3),(.35,.33,.30))
if not FARL:  # number plate and two tail lamps
    box('paint',(.30,F_-.482,DZ-.17),(.305,.008,.155),(.70,.70,.66));b.write('DUSTCTY' if 0 else 'AS9257',(.30,F_-.487,DZ-.17),(1,0,0),(0,0,1),.095,.002,'ltr') if 0 else None
    for s in(-1,1):box('vin',(s*.72,F_-.485,DZ-.115),(.15,.03,.06),(.45,.01,.008))
# ---- counter: panels between battens, kick strip below
IN=.50  # depth of the counter inside the panels
def panels(P0,P1,n,nrm):
    P0,P1,nrm=V(P0),V(P1),V(nrm).normalized();d=(P1-P0);L=d.length;d.normalize()
    for i in range(n):
        a,c=P0+d*L*i/n,P0+d*L*(i+1)/n;t=vary(YE,.05) if HQ else YE
        k=pick(5,2,1);z0,z1=DZ+.115,TZ-.05
        b.tint=t;v=[];u=[];f=[]
        for j in range(k+1):
            z=z0+(z1-z0)*j/k;v+=[a+Z*z,c+Z*z];u+=[(L*i/n,z),(L*(i+1)/n,z)]
            if j:f.append((2*j-2,2*j-1,2*j+1,2*j) if d.cross(Z).dot(nrm)>0 else (2*j-1,2*j-2,2*j,2*j+1))
        b.add('pan',v,f,u,False)
        b.tint=KR;q=nrm*.012;v=[a+q+Z*DZ,c+q+Z*DZ,c+q+Z*z0,a+q+Z*z0,a+Z*z0,c+Z*z0];f=[(0,1,2,3),(3,2,5,4)];f=f if d.cross(Z).dot(nrm)>0 else [x[::-1] for x in f]
        b.add('pan',v,f,[(p.x+p.y,p.z) for p in v],False)
    for i in range(0,n+1):
        p=P0+d*L*i/n;e=(i in(0,n))
        b.bar('wood',p+nrm*.018+Z*(DZ+.005),p+nrm*.018+Z*(TZ-.05),.034 if not e else .045,.040,vary((.50,.48,.44),.12),up=nrm)
for s in(-1,1):panels((s*hw(F_),F_,0),(s*hw(B_),B_,0),8,(s,.02,0))
panels((-hw(F_),F_,0),(hw(F_),F_,0),3,(0,-1,0))
OV=.15
def rc(x,y,r,a0,n):  # rounded corner
    n=pick(n,3,1)
    return [(x+r*math.cos(a0+pi/2*i/n),y+r*math.sin(a0+pi/2*i/n)) for i in range(n+1)]
wo=hw(F_)+OV;wb=hw(1.2)+OV;fo=F_-OV-.02;ix=hw(F_)-IN;ib=hw(1.2)-IN
top=rc(-wo+.10,fo+.10,.10,pi,8)+rc(wo-.10,fo+.10,.10,1.5*pi,8)+rc(wb-.14+.02,.42,.14,0,8)+rc(ib+.10,.46,.10,pi/2,6)+[(ix,F_+.62),(-ix,F_+.62),(-ib,1.22),(-wb,1.22)]
poly('top',[top],TZ-.022,TZ,c=RT,back=True,sides=False)
poly('vin',[top],TZ-.045,TZ-.001,c=(.30,.010,.014),back=True,top=False) # red edge
if HQ:  # seams of the top
    for p,q in(((-wo+.02,F_+.62),(-ix,F_+.62)),((ix,F_+.62),(wo-.02,F_+.62)),((-wo+.03,-.55),(-ix+.02,-.55)),((ix-.02,-.55),(wo-.04,-.55)),((0,fo+.01),(0,F_+.62))):b.bar('vin',(*p,TZ+.0004),(*q,TZ+.0004),.003,.001,(.10,.005,.006))
# inside: yellow walls and shelf fronts, chequered floor
YI=(.70,.44,.06)
b.bar('pan',(-ix,F_+.62,DZ+.48),(-ib,1.2,DZ+.48),.02,.92,YI);b.bar('pan',(ix,F_+.62,DZ+.48),(ib,.5,DZ+.48),.02,.92,YI);b.bar('pan',(-ix,F_+.62,DZ+.48),(ix,F_+.62,DZ+.48),.02,.92,YI);b.bar('pan',(ib,.55,DZ+.48),(hw(.5),.55,DZ+.48),.02,.92,YI)
if not FARL:
    for s,y1 in((-1,1.1),(1,.4)):   # open shelves
        for y in np.linspace(F_+.9,y1,pick(4,3,2)):b.bar('wood',(s*(ix-.014),y,DZ+.03),(s*(ix-.02-.0),y,DZ+.94),.03,.03,(.55,.50,.42))
    n=pick(.30,.30,1);i=0
    for iy in range(13):
        for jx in range(-2,2):
            x=(jx+.5)*.30;y=F_+.78+iy*.30
            if y>1.2:continue
            b.tint=(.66,.64,.58) if (iy+jx)%2 else (.05,.05,.052);b.add('vin',[(x-.15,y-.15,DZ+.006),(x+.15,y-.15,DZ+.006),(x+.15,y+.15,DZ+.006),(x-.15,y+.15,DZ+.006)],[(0,1,2,3)],None,False)
# ---- kitchen at the back: steel counter, griddle, urn, board; the grey wall; sign box
WY=1.72;BZ=3.00;BH=.345;BW=2.36
box('pan',(0,1.42,DZ+.40),(2.0,.50,.80),YI)
box('steel',(0,1.43,TZ-.085),(2.02,.56,.045),(.50,.49,.46))
b.tint=(.58,.60,.60);k=pick(24,8,2);m_=pick(14,5,1);wx=1.06
P=[[V((-wx+2*wx*j/k,WY,TZ-.06+(BZ-TZ+.06)*i/m_)) for j in range(k+1)] for i in range(m_+1)];b.grid('wall',P,[[(p.x,p.z) for p in r] for r in P],smooth=False,flip=True)
b.tint=(.50,.51,.50)
for s in(-1,1):b.bar('paint',(s*(wx+.035),WY+.10,DZ),(s*(wx+.035),WY+.10,BZ),.07,.24,(.42,.43,.42),up=(0,1,0))
box('paint',(0,WY+.215,(DZ+BZ)/2),(2*wx,.02,BZ-DZ),(.46,.46,.44))
box('pan',(0,WY+.235,DZ+.47),(2*wx+.14,.03,.94),YE)
BY0=WY-.40;BY1=WY+.30
# sign box: front with its picture, sides, bottom, open on top
b.tint=YS;b.add('sgn',[(-BW/2,BY0,BZ),(BW/2,BY0,BZ),(BW/2,BY0,BZ+BH),(-BW/2,BY0,BZ+BH)],[(0,1,2,3)],None,False)
for s in(-1,1):b.bar('pan',(s*(BW/2-.01),BY0+.001,BZ+BH/2),(s*(BW/2-.01),BY1,BZ+BH/2),.02,BH,YS)
b.bar('pan',(-BW/2,BY1-.01,BZ+BH/2),(BW/2,BY1-.01,BZ+BH/2),.02,BH,YS);b.bar('pan',(-BW/2+.02,(BY0+BY1)/2,BZ+.012),(BW/2-.02,(BY0+BY1)/2,BZ+.012),BY1-BY0-.03,.02,(.62,.50,.10))
if not FARL:b.bar('wood',(-BW/2+.02,BY0+.014,BZ+BH/2),(BW/2-.02,BY0+.014,BZ+BH/2),.02,BH-.01,(.5,.47,.40))
S=json.load(open('sign.json'));e=pick(0,.012,.05)
LT=.035   # the letters stand off the board
def letters(L,y,c,d=.030,m='ltr'):
    for p in L:
        r=[thin(q,e) if e else q for q in p if len(q)>3]
        poly(m,r,LT if HQ else .03,LT+d,o=(0,y,BZ),x=(1,0,0),y=(0,0,1),c=c,back=m=='ltr' and y>BY0+.01 and not FARL,sides=not FARL)
letters(S['diner'],BY0,DK);SY=BY0+.05
letters(S['city'],SY,DK)
# x cross y looks to -y: towards the guests
for p in S['cloud']:
    r=[thin(q,pick(0,.03,.08)) if e else q for q in p[:1]]
    poly('sgn',r,0,.0005,o=(0,SY,BZ),y=(0,0,1),c=YS,back=False,sides=False);poly('paint',r,-.02,0,o=(0,SY,BZ),y=(0,0,1),c=(.66,.65,.62),top=False)
if not FARL:
    for p in S['sky']:poly('ltr',[thin(q,e) if e else q for q in p],0,.012,o=(0,SY,BZ),y=(0,0,1),c=(.018,.020,.10),back=False)
# posts and the frame behind the sign
for x in(-1.06,1.10):b.bar('iron',(x,SY+.045,BZ),(x,SY+.045,BZ+(1.35 if x<0 else 1.0)),.045,.045,(.13,.05,.04))
if not FARL:
    for p,q in(((-1.06,.72),(1.10,.72)),((-1.06,1.55),(1.10,.98)),((-1.06,.72),(-1.06,1.55))):b.bar('paint',(p[0],SY+.05,BZ+p[1]),(q[0],SY+.05,BZ+q[1]),.05,.05,(.60,.60,.58))
# the Man in pale neon
sx=lambda u:(u-490)/336.86;sy=lambda v:(632-v)/336.86
for L in([(229,417),(232,338),(231,320)],[(221,344),(232,322),(244,309)],[(244,343),(232,322),(221,309)],[(227,305),(232,311),(238,305),(232,299),(227,305)]):
    b.tint=(.80,.95,1);B.tube(b,'man',[V((sx(u),SY-.03,BZ+sy(v))) for u,v in L],pick(.0075,.009,.013),pick(8,4,3),cap=HQ)
# round lamps under the box, speakers at its ends, hanging rack
for x in(-.85,0,.85):
    lathe('lit',(x,BY0+.16,BZ-.004),[(0,.0),(0,.075)],pick(24,12,6),(1,1,1),(0,0,-1))
    if not FARL:lathe('chrome',(x,BY0+.16,BZ+.002),[(.0,.100),(.012,.096),(.008,.076)],pick(28,12,6),(.6,.6,.6),(0,0,-1))
if not FARL:
    for s in(-1,1):box('frame',(s*(BW/2+.055),BY0+.05,BZ+.20),(.10,.13,.17),DK,Matrix.Rotation(s*-.35,3,'Z'));box('frame',(s*(BW/2+.055)+s*.02,BY0-.018,BZ+.20),(.078,.006,.145),(.02,.02,.02),Matrix.Rotation(s*-.35,3,'Z'))
    c=V((1.28,BY0+.10,BZ-.22))
    b.ring('steel',c,(0,0,1),.24,.012,pick(40,20,8),pick(8,4,3));b.ring('steel',c+Z*.055,(0,0,1),.24,.006,pick(40,16,8),pick(6,3,3))
    b.tint=(.5,.5,.48);k=pick(40,20,8);b.grid('steel',[[c+V((.24*math.cos(TAU*j/k),.24*math.sin(TAU*j/k),h)) for j in range(k)] for h in(0,.05)],close_v=True,flip=True);b.grid('steel',[[c+V((.236*math.cos(TAU*j/k),.236*math.sin(TAU*j/k),h)) for j in range(k)] for h in(0,.05)],close_v=True)
    for a in range(4):b.rod('steel',c+V((.24*math.cos(a*pi/4),.24*math.sin(a*pi/4),.0)),c-V((.24*math.cos(a*pi/4),.24*math.sin(a*pi/4),.0)),.005,pick(6,3,3),(.5,.5,.5))
    b.rod('steel',c+V((-.20,0,.05)),c+V((-.20,0,.25)),.01,6,(.3,.2,.15));b.bar('iron',c+V((-.35,0,.25)),c+V((.02,0,.25)),.03,.03,(.14,.06,.04))
    for a,l in((.4,.0),(1.5,.03),(2.6,.0),(3.6,.02),(5.2,.0)):  # ladles and pans
        p=c+V((.22*math.cos(a),.22*math.sin(a),0));b.rod('steel',p,p-Z*(.22+l),.005,pick(6,3,3),(.55,.54,.52))
        lathe('steel',p-Z*(.25+l),[(-.03,.0),(-.022,.030),(0,.042),(.002,.038),(-.018,.027)],pick(14,7,5),(.55,.54,.52)) if l else lathe('iron',p-Z*.27,[(-.01,0),(-.01,.075),(.02,.095),(.02,.09),(-.004,.07),(-.004,0)],pick(20,8,5),(.06,.06,.06),(math.cos(a),math.sin(a),0))
# coffee urn
U0=V((-.28,1.47,TZ-.06));n=pick(40,18,8);ur=(.60,.59,.57)
lathe('steel',U0,[(.02,.0),(.02,.15),(.04,.165),(.10,.165),(.11,.152),(.12,.160),(.60,.160),(.605,.166),(.62,.166),(.63,.160),(.66,.15),(.70,.115),(.715,.06),(.72,.0)],n,ur)
if not FARL:
    lathe('frame',U0+Z*.72,[(0,.012),(.02,.012),(.025,.026),(.045,.026),(.05,.0)],pick(16,8,5),DK)
    for s in(-1,1):b.tube('steel',[U0+V((s*.158,0,.50)),U0+V((s*.20,0,.50)),U0+V((s*.20,0,.58)),U0+V((s*.158,0,.58))],.009,pick(8,4,3));b.tint=ur
    for x in(-.07,.07):   # taps and sight glasses
        b.rod('steel',U0+V((x,-.15,.17)),U0+V((x,-.215,.17)),.012,pick(10,5,3),ur);b.rod('steel',U0+V((x,-.205,.185)),U0+V((x,-.205,.125)),.009,pick(8,4,3),ur);b.rod('glas',U0+V((x,-.172,.19)),U0+V((x,-.172,.55)),.007,pick(8,4,3),(.25,.12,.05));b.rod('frame',U0+V((x,-.205,.185)),U0+V((x,-.205,.225)),.008,6,DK)
# griddle, kettle top, board with the menu
box('iron',(.42,1.42,TZ-.045),(.78,.48,.035),(.05,.048,.045));box('steel',(.42,1.665,TZ+.01),(.80,.02,.13),(.5,.5,.48))
box('steel',(.42,1.155,TZ-.17),(.80,.03,.15),(.45,.44,.42))
if not FARL:
    for i in range(5):lathe('frame',(.12+i*.15,1.138,TZ-.17),[(0,.022),(.02,.018),(.022,.0)],pick(12,6,5),DK,(0,-1,0))
    box('frame',(-.74,1.625,TZ+.28),(.46,.025,.58),(.012,.012,.012),Matrix.Rotation(-.10,3,'X'))
    R=Matrix.Rotation(-.10,3,'X');q=[V((-.74,1.625,TZ+.28))+R@V((x,-.0135,z)) for x,z in((-.215,-.275),(.215,-.275),(.215,.275),(-.215,.275))];b.tint=(.03,.032,.032);b.add('menu',q,[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],False)
def cyl(m,p,r,h,c,n=None,r2=None):n=n or pick(20,9,5);lathe(m,p,[(0,0),(0,r),(h,r2 or r),(h,0)],n,c)
if not FARL:
    cyl('steel',(-.55,1.34,TZ-.06),.055,.30,(.10,.10,.10));cyl('frame',(-.55,1.34,TZ+.24),.035,.05,DK);cyl('cer',(-.93,1.30,TZ-.06),.06,.11,(.60,.57,.50));cyl('steel',(.02,1.28,TZ-.06),.055,.16,(.42,.41,.40))
# ---- lamps on the counter
LP=[(s*(hw(y)-.19-.0),y) for s in(-1,1) for y in(F_+.22,F_+1.10,F_+1.98,F_+2.86)];LP[7]=(hw(.30)-.20,.22)
json.dump([[round(x,3),round(-y,3)] for x,y in LP],open('out/lamps.json','w'))
for x,y in LP:
    p=V((x,y,TZ));n=pick(10,7,5)
    lathe('chrome',p,[(0,.055),(.008,.055),(.014,.03),(.02,.018)],pick(18,8,5),(.62,.62,.61))
    if HQ:  # twisted stem
        for k in range(5):b.tint=(.66,.66,.65);B.tube(b,'chrome',[p+V((.0105*math.cos(k*TAU/5+t*13),.0105*math.sin(k*TAU/5+t*13),.018+.335*t)) for t in np.linspace(0,1,26)],.0072,6,cap=False)
    else:b.rod('chrome',p+Z*.02,p+Z*.35,.017,pick(8,5,3),(.62,.62,.61))
    n=pick(72,20,10);h0,h1,r0,r1=.335,.462,.172,.048;rb=60
    ring=lambda r,z:[p+V((r*math.cos(TAU*j/n),r*math.sin(TAU*j/n),z)) for j in range(n+1)]
    uvr=lambda v:[(j/n*rb,v) for j in range(n+1)]
    # clear ribbed glass: a rolled lower edge and two rings where it steps in
    pr=[(r0-.006,h0-.003,0),(r0,h0,.02),(r0-.002,h0+.006,.05)]
    for a,c in((.05,.36),(.36,.70),(.70,1.)):
        for t in(.06,1.):q=a+(c-a)*t;pr.append((r0+(r1-r0)*q-(.0028 if t<.5 else -.0005),h0+(h1-h0)*q,q))
    if not HQ:pr=[(r0,h0,0),((r0+r1)/2,(h0+h1)/2,.5),(r1,h1,1)]
    b.tint=(.78,.80,.80);b.grid('shad',[ring(r,z) for r,z,v in pr],[uvr(v) for r,z,v in pr],flip=True)
    b.grid('shad',[ring(r0-.006,h0-.002),ring(r1-.004,h1-.002)],[uvr(0),uvr(1)])
    if not FARL:b.tint=(1,1,1);b.ball('lit',p+Z*.385,.026,pick(12,6,4))
    lathe('chrome',p+Z*(h1-.006),[(0,.050),(.004,.0515),(.016,.0515),(.019,.049),(.021,.046),(.026,.045),(.034,.036),(.041,.022),(.045,.012),(.049,.010),(.052,.013),(.058,.0145),(.064,.011),(.068,.0)],pick(32,8,5),(.66,.66,.65))
    if HQ:
        for k in range(3):a=k*TAU/3+x;b.rivet('chrome',p+Z*(h1+.004)+V((.0515*math.cos(a),.0515*math.sin(a),0)),(math.cos(a),math.sin(a),0),.005)
# ---- what stands on it
def near(x,y):return not any(math.dist((x,y),q)<.13 for q in LP)
PK=random.Random(11);pr_=lambda a,b_:PK.uniform(a,b_)
def cup(p,c,coffee=True,sau=True,a=None):
    n=pick(36,10,6);a=pr_(0,TAU) if a is None else a;d=V((math.cos(a),math.sin(a),0))
    if sau:lathe('cer',p,[(.0,.0),(.0,.044),(.004,.050),(.011,.066),(.0165,.0785),(.0185,.0795),(.0190,.0780),(.013,.062),(.0075,.046),(.0070,.030),(.0085,.028),(.0070,.026),(.007,0)] if HQ else [(0,0),(0,.044),(.017,.079),(.019,.078),(.008,.045),(.007,0)],n,c)
    o=p+Z*(.007 if sau else 0)
    lathe('cer',o,[(0,.0),(0,.024),(.003,.0255),(.005,.0245),(.009,.030),(.016,.0375),(.028,.0430),(.044,.0462),(.0585,.0475),(.0605,.0468),(.0600,.0448),(.050,.0432),(.040,.0415)] if HQ else [(0,0),(0,.025),(.014,.036),(.058,.047),(.060,.045),(.046,.042)],n,c)
    z=.049 if coffee else .012;lathe('liq' if coffee else 'cer',o,[(z-.0004,.0440 if coffee else .034),(z,.0),] if coffee else [(.040,.0415),(.012,.033),(.006,.0)],n,(pr_(.5,1)<.72 and (.022,.008,.003) or (.20,.095,.040)) if coffee else c)
    if HQ:
        w=d.cross(Z);b.tint=c;P=[o+d*(.0455+.022*math.sin(t)*1.0)+Z*(.034+.0155*math.cos(t)) for t in np.linspace(.15,pi-.1,12)];B.tube(b,'cer',P,[.0052,.0046]+[.0042]*8+[.0046,.0054],8)
def spoon(p,a,f=False):
    R=Matrix.Rotation(a,3,'Z')
    if not HQ:return
    b.tint=(.62,.61,.59);P=[p+R@V((x,0,.004+h)) for x,h in((-.085,.0),(-.04,.002),(.02,.006),(.045,.003))]
    for i in range(3):b.bar('chrome',P[i],P[i+1],(.011,.007,.005)[i],.0018,(.62,.61,.59))
    if f:
        b.bar('chrome',p+R@V((.045,0,.006)),p+R@V((.062,0,.004)),.019,.0018,(.62,.61,.59))
        for k in range(4):b.bar('chrome',p+R@V((.060,-.0075+.005*k,.004)),p+R@V((.098,-.0075+.005*k,.008)),.0026,.0016,(.62,.61,.59))
    else:b.grid('chrome',[[p+R@V((.066+.022*math.cos(TAU*j/14)*q,.0145*math.sin(TAU*j/14)*q,.0025+.004*q*q)) for j in range(14)] for q in(.05,.5,.85,1)],close_v=True);b.grid('chrome',[[p+R@V((.066+.022*math.cos(TAU*j/14)*q,.0145*math.sin(TAU*j/14)*q,.0018+.004*q*q)) for j in range(14)] for q in(.05,.5,.85,1)],close_v=True,flip=True)
def plate(p,c,R_=.128):lathe('cer',p,[(0,0),(0,R_*.56),(.004,R_*.60),(.009,R_*.72),(.0165,R_*.98),(.0190,R_),(.0205,R_*.985),(.0195,R_*.94),(.012,R_*.70),(.0085,R_*.60),(.0078,R_*.5),(.0078,0)] if HQ else [(0,0),(0,R_*.56),(.019,R_),(.020,R_*.98),(.008,R_*.6),(.008,0)],pick(48,10,6),c)
def toast(p,a,bite=False):  # half a grilled cheese, cut corner to corner: two browned slices, a soft pale rim, cheese that has run out
    if not HQ:
        if NEAR:box('vin',p+Z*.014,(.10,.06,.024),(.42,.22,.07),Matrix.Rotation(a,3,'Z'))
        return
    R=Matrix.Rotation(a,3,'Z');L=.058;n=9
    def out(k,ins,wob):
        P=[(-L,-.030),(L,-.030),(.010,.030),(-.010,.030)];r=[];c_=(0,-.008)
        for i in range(4):
            q0,q1=P[i],P[(i+1)%4]
            for j in range(n):t=j/n;t=.08+.84*t;r.append((q0[0]+(q1[0]-q0[0])*t,q0[1]+(q1[1]-q0[1])*t))
        r=[(c_[0]+(x-c_[0])*(1-ins),c_[1]+(y-c_[1])*(1-ins)) for x,y in r];return [(x+wob*math.sin(i*1.9+k),y+wob*math.cos(i*2.3+k)) for i,(x,y) in enumerate(r)]
    H=[(0.0,.10,.0010,0),(.0025,.0,.0012,0),(.0095,.0,.0012,0),(.0118,.05,.0012,0),(.0118,-.035,.0026,1),(.0150,-.045,.0030,1),(.0160,.04,.0015,0),(.0180,-.005,.0012,0),(.0250,.0,.0012,0),(.0275,.10,.0010,0)]
    for (z0,i0,w0,m0),(z1,i1,w1,m1) in zip(H,H[1:]):
        A_,B_2=out(1,i0,w0),out(1,i1,w1);ch=m0 or m1;k=len(A_);top_=z1>.026
        b.tint=(.66,.36,.055) if ch else (.50,.31,.13) if (.002<z0<.011 or .017<z0<.0249) else (.30,.13,.035)
        b.grid('liq' if 0 else 'tst',[[p+R@V((x,y,z0)) for x,y in A_],[p+R@V((x,y,z1)) for x,y in B_2]],[[(j*.01,z0) for j in range(k)],[(j*.01,z1) for j in range(k)]],close_v=True,flip=True)
    O=out(1,.10,.001);k=len(O);b.tint=(.33,.15,.04);rs_=[.0,.35,.7,1.];b.grid('tst',[[p+R@V((x*q,-.008*(1-q)+y*q,.0275+.0022*(1-q*q))) for x,y in O] for q in rs_],[[(x*q*4,y*q*4) for x,y in O] for q in rs_],close_v=True)
def napkin(p,a,w=.11):
    if FARL:return
    R=Matrix.Rotation(a,3,'Z');k=pick(9,3,1);b.tint=(.70,.69,.66);P=[[p+R@V(((i/k-.5)*w,(j/k-.5)*w*.95,.003+(.0045*abs(math.sin(i*.8+j*.55+a*7))+.005*max(0,i/k-.6)**2*9+.002 if HQ else .004))) for j in range(k+1)] for i in range(k+1)];b.grid('cer',P,None)
BL=(.17,.215,.46);IV=(.64,.60,.51)
def setting(x,y,a):  # a guest's place
    c=random.choice((BL,BL,IV,IV));f=rr(0,1);d=V((math.cos(a),math.sin(a),0));e=V((-d.y,d.x,0));p=V((x,y,TZ))
    if f<.30:
        plate(p,c);t=pr_(0,TAU);q=V((math.cos(t),math.sin(t),0));toast(p+Z*.0085+q*.030,t+1.57);pr_(0,1)<.6 and toast(p+Z*.0085-q*.034,t-1.50)
        if HQ:
            for k in range(9):b.tint=(.33,.15,.045);u=pr_(0,TAU);r=pr_(.03,.085);b.ball('tst',p+V((r*math.cos(u),r*math.sin(u),.0095+.008*max(0,r-.07)/.05)),pr_(.0009,.0022),4)
        spoon(p+e*-.155+d*.01,math.atan2(d.y,d.x)+pr_(-.2,.2),True);cup(p+e*.20+d*.06,IV);napkin(p-e*.20+d*.03,pr_(0,3))
    elif f<.85:
        q=p+e*rr(-.08,.08);cup(q,c,a=pr_(-.9,.9)+math.atan2(e.y,e.x));spoon(q+e*.005-d*.052+Z*.012,math.atan2(e.y,e.x)+pr_(-.3,.3)) if pr_(0,1)<.5 else spoon(p+e*.15,math.atan2(d.y,d.x)+pr_(-.4,.4));pr_(0,1)<.5 and napkin(p-e*.17+d*.02,pr_(0,3))
if not FARL:
    for s in(-1,1):
        for i,y in enumerate(np.arange(F_+.30,1.1 if s<0 else .35,.58)):
            q=(s*(hw(y)+.02),y)
            setting(*q,pi if s>0 else 0)
    for x in(-.55,.05,.6):setting(x,F_-.02,pi/2)
    def bottle(p,c,cap,h=.19,r=.030,lab=None,sq=False):
        n=pick(26,8,5);P=[(0,0),(0,r*.88),(.004,r),(h*.50,r),(h*.56,r*.95),(h*.64,r*.72),(h*.73,r*.46),(h*.84,r*.38),(h*.86,r*.42),(h*.88,r*.42)] if HQ else [(0,0),(0,r),(h*.5,r),(h*.72,r*.5),(h*.88,r*.40)]
        lathe('liq',p,P,n,c);lathe('vin',p,[(h*.875,r*.50),(h*.985,r*.49),(h,r*.44),(h,0)] if HQ else [(h*.875,r*.5),(h,r*.5),(h,0)],pick(20,7,5),cap)
        if lab and HQ:
            t=pr_(0,TAU);b.tint=lab;k=18;b.grid('lab',[[p+V((r*1.012*math.cos(t+j/k*4.2),r*1.012*math.sin(t+j/k*4.2),h*(.10+.36*i))) for j in range(k+1)] for i in(0,1)],[[(j/k,i) for j in range(k+1)] for i in(0,1)],flip=True)
    def handle(p,r,z0,z1,a,c,w=.0045,m='chrome'):
        d=V((math.cos(a),math.sin(a),0));b.tint=c;B.tube(b,m,[p+d*(r+.030*math.sin(t)**.7)+Z*(z0+(z1-z0)*(.5-.5*math.cos(t))) for t in np.linspace(.0,pi,pick(12,5,3))],w,pick(7,4,3))
    def creamer(p,a):
        if not HQ:cyl('chrome',p,.034,.085,(.6,.6,.58),pick(0,8,5),.029);return
        lathe('chrome',p,[(0,0),(0,.034),(.003,.037),(.070,.0315),(.074,.033),(.077,.033),(.079,.028),(.083,.012),(.085,.0),],30,(.62,.60,.58));lathe('chrome',p+Z*.083,[(0,.004),(.004,.0045),(.009,.006),(.013,.0)],14,(.62,.60,.58));handle(p,.030,.012,.068,a,(.62,.60,.58),.004)
    def shaker(p,c,r=.021,h=.065):
        n=pick(24,7,5);lathe('liq',p,[(0,0),(0,r*.9),(.003,r),(h*.8,r*.96),(h,r*.80)],n,c);lathe('chrome',p+Z*h,[(0,r*.9),(.010,r*.92),(.014,r*.80),(.020,r*.55),(.022,0)],n,(.64,.64,.63))
    def syrup(p,a):
        n=pick(26,8,5);lathe('liq',p,[(0,0),(0,.034),(.004,.038),(.020,.037),(.050,.026),(.066,.020)],n,(.085,.012,.003));lathe('liq',p+Z*.066,[(0,.020),(.014,.021)],n,(.42,.40,.36));lathe('chrome',p+Z*.080,[(0,.0235),(.014,.0235),(.018,.021),(.022,.012),(.027,.0)],n,(.66,.66,.65))
        if HQ:handle(p+Z*.02,.020,.0,.066,a,(.66,.66,.65),.004)
    def juice(p,a):  # clear pitcher, two thirds full
        n=pick(40,10,6);R_=.062;JU=(.88,.34,.008);lv=.128
        lathe('liq',p+Z*.006,[(0,0),(0,R_*.88),(.004,R_*.95),(lv-.006,R_*1.055)],n,JU);lathe('liq',p+Z*lv,[(0,R_*1.055),(.0,0)],n,(.92,.44,.05))
        lathe('clr',p,[(0,0),(0,R_*.92),(.005,R_*1.0),(.150,R_*1.12),(.196,R_*1.18),(.200,R_*1.20),(.202,R_*1.18),(.198,R_*1.14),(.150,R_*1.08),(lv,R_*1.06)],n,(.55,.56,.56))
        handle(p,R_*1.06,.040,.172,a,(.55,.56,.56),.0085,'clr')
    for i,(x,y) in enumerate(LP):  # napkins, ketchup, hot sauce, salt and pepper by each lamp
        s=1 if x>0 else -1;p=V((x-s*.02,y+.16,TZ))
        R=Matrix.Rotation(rr(-.3,.3),3,'Z')
        if HQ:   # bright sheet bent round a stack of paper, open in front and behind
            for k in(-1,1):box('chrome',p+Z*.092+R@V((k*.046,0,0)),(.004,.082,.184),(.66,.66,.65),R);box('cer',p+Z*.090+R@V((0,k*.030,0)),(.084,.004,.165),(.68,.67,.64),R);box('chrome',p+Z*.030+R@V((0,k*.039,0)),(.094,.003,.052),(.66,.66,.65),R);box('chrome',p+Z*.172+R@V((0,k*.039,0)),(.094,.003,.022),(.66,.66,.65),R)
            box('chrome',p+Z*.185,(.096,.082,.004),(.66,.66,.65),R);box('chrome',p+Z*.003,(.104,.088,.006),(.5,.5,.49),R)
        else:box('chrome',p+Z*.095,(.10,.075,.19),(.60,.60,.60),R)
        bottle(p+V((-s*.105,.07,0)),(.20,.010,.006),(.62,.60,.56) if i%2 else (.05,.2,.05),.195,.030,(.62,.58,.50));bottle(p+V((-s*.135,.0,0)),(.26,.030,.006),(.35,.01,.01),.135,.019,(.60,.56,.46))
        if i%3==0:bottle(p+V((-s*.10,-.07,0)),(.56,.34,.018),(.62,.42,.04),.17,.028,(.60,.10,.02))
        for k in(0,1):q=p+V((-s*(.06-.05*k)+.0,.13,0));shaker(q,(.62,.62,.58) if k else (.10,.085,.07))
        if i%2==0:creamer(p+V((s*.095,.10,0)),pr_(0,6))
        else:syrup(p+V((s*.10,.09,0)),pr_(0,6))
        if i%4==1:shaker(p+V((s*.11,-.01,0)),(.66,.65,.62),.034,.105)
    p=V((-.28,F_+.12,TZ));cyl('clr',p,.095,.012,(.5,.52,.52));plate(p+Z*.010,IV,.11);lathe('tst',p+Z*.018,[(0,.072),(.018,.080),(.034,.070),(.046,.040),(.049,.0)],pick(36,9,5),(.36,.17,.05))
    p=V((.33,F_+.20,TZ));n=pick(36,10,6)   # coffee pot: glass globe over a bright foot, black collar and handle
    lathe('chrome',p,[(0,0),(0,.060),(.010,.066),(.020,.074)],n,(.60,.60,.58));lathe('liq',p,[(.020,.074),(.040,.083),(.062,.084),(.070,.082),(.095,.073),(.110,.061)],n,(.030,.011,.004));lathe('clr',p,[(.110,.061),(.118,.055),(.130,.044)],n,(.50,.50,.49));lathe('frame',p,[(.128,.046),(.140,.047),(.152,.053),(.158,.055),(.157,.049),(.145,.040)],n,DK)
    b.tint=DK;b.tube('frame',[p+V((.045,0,.142)),p+V((.095,0,.148)),p+V((.125,0,.135)),p+V((.128,0,.10)),p+V((.118,0,.045))],[.009,.010,.011,.010,.008],pick(8,4,3))
    p=V((-.03,F_+.40,TZ));cyl('chrome',p,.055,.05,(.6,.6,.58),pick(30,9,5),.045);b.tint=(.62,.62,.60);b.tube('chrome',[p+Z*.05,p+Z*.12,p+V((.02,0,.20)),p+V((-.01,-.02,.26)),p+V((.0,-.07,.27)),p+V((.0,-.12,.24))],[.006,.02,.016,.008,.010,.002],pick(12,5,3))   # the bird on its foot
    juice(V((-.66,F_+.55,TZ)),.5);juice(V((.60,F_+1.45,TZ)),2.4)
    for i in range(pick(9,2,0)):plate(V((-.74,.98,TZ+i*.0125*(1 if HQ else 4))),BL,.125)   # clean plates, and the cloth that wipes it all
    napkin(V((-.80,F_+2.25,TZ)),.5,.19);napkin(V((-.79,F_+2.26,TZ+.006)),1.1,.15)
if not FARL:
    for i in range(pick(7,4,1)):x=.20+(i%4)*.13;y=1.34+(i//4)*.14;toast(V((x,y,TZ-.028)),i*.7+.4)   # grilled cheese
# ---- stools: red seat in a pale quilted band, black post down to the playa
SZ=1.44;ST_=[]
for s in(-1,1):
    for i in range(6):y=F_+.38+i*.655;ST_.append((s*(1.60-.012*i),y+rr(-.03,.03)))
for x in(-.62,.02,.66):ST_.append((x,F_-.64+rr(-.02,.02)))
for x,y in ST_:
    n=pick(36,16,8);p=V((x,y,0))
    c_=vary((.33,.011,.017),.14)
    # as in the photo from the side: domed top, piping, an upright red side, then the pressed band
    lathe('seat',p+Z*(SZ-.090),[(0,.185),(.003,.1885),(.012,.190),(.042,.191),(.0455,.1905),(.0475,.1935),(.0505,.1948),(.0535,.1935),(.0555,.1905),(.060,.188),(.070,.179),(.081,.162),(.090,.138),(.097,.108),(.1015,.075),(.104,.04),(.105,.012),(.105,0)] if HQ else [(0,.185),(.044,.191),(.051,.1945),(.058,.188),(.080,.162),(.097,.10),(.104,0)],n,c_)
    q=p+Z*(SZ-.166)
    lathe('band',q,[(0,.0),(0,.180),(.003,.187),(.006,.1885),(.070,.1885),(.074,.187),(.078,.180)] if HQ else [(0,.0),(0,.18),(.006,.1885),(.072,.1885),(.078,.18)],n,(.50,.49,.465))
    if HQ:
        for k in range(6):a=k*TAU/6+.3;b.rivet('chrome',q+Z*.038+V((.1885*math.cos(a),.1885*math.sin(a),0)),(math.cos(a),math.sin(a),0),.005)
    if FARL:b.rod('frame',p+Z*.01,q,.045,4,(.06,.056,.052))
    else:
        for k in range(4):a=k*TAU/4+.6;o=V((.046*math.cos(a),.046*math.sin(a),0));b.rod('frame',p+o+Z*.01,q+o,.0165,pick(10,5,3),(.045,.041,.038))
        for zz in(.42,.95):b.rod('frame',p+Z*zz,p+Z*(zz+.022),.064,pick(20,8,4),(.05,.046,.042))
    box('iron',(x,y,.006),(.16,.16,.012),(.16,.12,.09),Matrix.Rotation(rr(0,1),3,'Z'))
    # arm that ties it to the trailer
    d=V((0,1,0)) if abs(x)<1.2 else V((-1 if x>0 else 1,0,0));b.bar('iron',p+Z*(DZ-.07),p+d*.26+Z*(DZ-.07),.035,.035,(.13,.09,.07))
json.dump([[round(x,3),round(-y,3)] for x,y in ST_],open('out/stools.json','w'))
# white plastic steps
def step(x,y,a):
    R=Matrix.Rotation(a,3,'Z');c=(.68,.67,.63);o=V((x,y,0));box('vin',o+Z*.245,(.34,.25,.03),c,R)
    for sx in(-1,1):
        for sy in(-1,1):b.bar('vin',o+R@V((sx*.19,sy*.135,0)),o+R@V((sx*.15,sy*.10,.235)),.045,.03,c)
        if not FARL:b.bar('vin',o+R@V((sx*.155,-.10,.20)),o+R@V((sx*.155,.10,.20)),.02,.07,c)
    if not FARL:
        for sy in(-1,1):b.bar('vin',o+R@V((-.15,sy*.105,.20)),o+R@V((.15,sy*.105,.20)),.02,.07,c)
for x,y,a in((-1.98,-1.65,1.5),(-2.02,-.35,1.7),(1.99,-1.0,1.55),(2.03,.35,1.4),(.35,F_-1.02,.12)):step(x,y,a)
# ---- behind: old flag, gas bottles, fire extinguisher, washing-up table
b.tint=(1,1,1);k=pick(20,8,3);q=pick(12,5,2);fw,fh=1.30,.74;fy=WY+.262;fz=BZ-.10
P=[[V((.42+fw/2-fw*j/k,fy+.012+.014*math.sin(j/k*17+i*.35)*(i/q),fz-fh+fh*i/q+.02*math.sin(pi*j/k)*(i/q)*0)) for j in range(k+1)] for i in range(q+1)];b.grid('flag',P,[[(j/k,i/q) for j in range(k+1)] for i in range(q+1)],flip=True)
b.rod('iron',(-.27,fy+.04,DZ+.90),(-.27,fy+.04,BZ-.02),.022,pick(8,5,3),(.18,.07,.05))
n=pick(30,14,7)
for x in(-.62,-.24):
    o=V((x,WY+.44,DZ+.0));lathe('paint',o,[(0,.0),(0,.13),(.03,.155),(.06,.158),(.72,.158),(.80,.14),(.86,.085),(.87,.06)],n,vary((.62,.61,.57),.06))
    if not FARL:
        b.tint=(.55,.54,.5);b.ring('paint',o+Z*.95,(0,0,1),.085,.012,pick(20,10,6),pick(6,4,3))
        for a in range(3):b.bar('paint',o+V((.085*math.cos(a*2.1),.085*math.sin(a*2.1),.84)),o+V((.085*math.cos(a*2.1),.085*math.sin(a*2.1),.95)),.03,.008,(.55,.54,.5))
        cyl('steel',o+Z*.86,.02,.07,(.5,.42,.2));
box('wood',(-.43,WY+.44,DZ-.02),(.85,.38,.04),(.40,.36,.30));b.bar('iron',(-.8,WY+.6,DZ-.06),(.0,WY+.6,DZ-.06),.04,.04,(.15,.06,.04))
if not FARL:
    o=V((1.17,WY+.18,DZ+.42));lathe('vin',o,[(0,.0),(0,.052),(.30,.052),(.35,.02),(.36,0)],pick(18,8,5),(.45,.012,.01));b.tint=DK;b.tube('frame',[o+V((.01,0,.36)),o+V((.07,0,.33)),o+V((.07,.01,.12))],.010,pick(6,4,3))
box('vin',(1.5,WY+1.15,.73),(.74,1.55,.04),(.60,.58,.53))
for sx in(-1,1):
    for sy in(-1,1):b.rod('frame',(1.5+sx*.30,WY+1.15+sy*.62,0),(1.5+sx*.30,WY+1.15+sy*.55,.71),.014,pick(8,4,3),(.10,.10,.10))
if not FARL:
    for y,c,h in((.80,(.05,.20,.42),.10),(1.25,(.02,.02,.022),.14),(1.66,(.02,.02,.022),.14)):
        for s in(-1,1):b.bar('vin',(1.5+s*.20,WY+y-.19,.75+h/2),(1.5+s*.20,WY+y+.19,.75+h/2),.012,h,c);b.bar('vin',(1.5-.2,WY+y+s*.19,.75+h/2),(1.5+.2,WY+y+s*.19,.75+h/2),.012,h,c)
        box('vin',(1.5,WY+y,.757),(.40,.38,.012),c)
    for i in range(pick(6,3,0)):lathe('cer',(1.42+.03*i,WY+.80,.77+i*.008),[(0,0),(0,.07),(.016,.11),(.018,.11),(.006,0)],pick(24,8,5),(.62,.61,.58))
    cyl('vin',(.78,WY+1.0,0),.15,.36,(.55,.53,.47),None,.17)
save('diner',(b,'body'))
