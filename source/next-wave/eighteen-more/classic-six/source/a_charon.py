# Charon, Peter Hudson, 2011, after photographs: a wheel of twenty rowing skeletons, 8.6 m across, in a cage of four steel arches
from c6lib import *
from shapely.geometry import LineString, Point, box as sbox
from shapely import affinity
MEAN['styx']=(1,1,1);mm('styx',(1,1,1),.5);MEAN['bone']=(.693,.628,.51);mm('bone',(1,1,1),.6);MEAN['dsteel']=MEAN['frame'];mm('dsteel',(1,1,1),.45,.7);MEAN['hemp']=(.42,.314,.166);mm('hemp',(1,1,1),.9)
b=C6();w=C6();c=C6();random.seed(5);H=5.4;N=20;TA=math.tan(pi/N);ST=(.074,.058,.047);DK=(.042,.037,.033);BN=(.93,.89,.80);X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1))
# ---------------- the four arches, each cut from plate like a gothic window with two hanging bows
J=[(0,6.52),(1.0,6.13),(1.87,5.50),(2.72,4.52),(3.72,3.05),(4.18,1.5),(4.36,0)]
def half():
    q=[(x,z) for x,z in cat(J,pick(7,2,1))];return q
q=half();arch=LineString([(-x,z) for x,z in reversed(q)]+q[1:]).buffer(.095,cap_style=2,join_style=2)
def bow(x,z,sag,wd):n=pick(18,6,4);return LineString([(x*(2*i/n-1),z-sag*(1-(2*i/n-1)**2)) for i in range(n+1)]).buffer(wd,cap_style=2)
S_=unary_union([arch,bow(1.87,5.50,.30,.075),bow(2.72,4.52,.47,.085)]);S_=S_.buffer(.16,join_style=2 if FARL else 1,quad_segs=3).buffer(-.16,quad_segs=3,join_style=2)  # welded corners are filled with curved gussets
def spur(x,z,a,l=.34,wd=.17):
    d=math.radians(a);p=Polygon([(-wd,-.02),(-wd*.45,.10),(-.02,l),(.02,l),(wd*.6,.09),(wd*1.1,-.04)]);return affinity.translate(affinity.rotate(p,a-90,origin=(0,0)),x,z)
SP=[spur(s*x,z,90-s*(90-a),.33) for x,z,a in((1.90,5.56,52),(2.78,4.58,48),(3.80,3.10,32)) for s in(1,-1)]+[spur(0,6.56,90,.30)]
S_=unary_union([S_]+SP)
if not HQ:S_=S_.simplify(pick(0,.012,.05))
YS=(-2.75,-.95,.95,2.75)
for y in YS:
    b.tint=vary(ST,.1);F=frame((0,y,0),(1,0,0),(0,0,1))
    b.plate('dsteel',S_,F,.13)
    if FARL:continue
    for s in(-1,1):  # bolted splice plates on both faces, base plates
        for x,z,a in((1.90,5.40,-42),(2.78,4.40,-52),(3.76,2.92,-64),(1.0,6.12,-28)):
            d=math.radians(a);e=V((math.cos(d)*s,0,math.sin(d)));p=V((x*s,y,z))
            for side in(-1,1):
                f=frame(p+Y*side*.071,e,Y.cross(e)*(1));b.tint=vary((.13,.11,.095),.1);b.plate('dsteel',Polygon([(-.24,-.055),(-.17,-.085),(.17,-.085),(.24,-.055),(.24,.055),(.17,.085),(-.17,.085),(-.24,.055)]),f,.010,back=HQ,rim=HQ)
                if HQ:
                    b.tint=(.16,.145,.13)
                    for k in(-.19,-.11,.11,.19):
                        for h in(-.035,.035):b.bolt('dsteel',f(k,h,0)+Y*side*.005,Y*side,.014,.011,6)
        b.tint=DK;b.bx('dsteel',(4.36*s,y,.02),(.34,.30,.035))
# ---------------- ties from arch to arch, and the double girder that carries the axle
def bar(m,a,d,wd,h=None,t=ST):b.tint=vary(t,.08);b.bar(m,a,d,wd,h or wd)
for s in(-1,1):
    for y0,y1 in((-2.75,-.95),(.95,2.75)):
        for x,z,k in((3.72,3.05,.11),(2.72,4.52,.085),(1.87,5.50,.085)):bar('dsteel',(x*s,y0,z),(x*s,y1,z),k)
        if not FARL:
            bar('dsteel',(3.70*s,y0,2.95),(2.70*s,(y0+y1)/2,4.48),.05);bar('dsteel',(3.70*s,y1,2.95),(2.70*s,(y0+y1)/2,4.48),.05)
    for s2 in(-1,1):
        bar('dsteel',(.30*s,2.9*s2,H-.24),(.30*s,.56*s2,H-.24),.10,.24,DK);bar('dsteel',(.30*s,2.85*s2,6.26),(.30*s,.60*s2,6.26),.09,None,DK)
        for y in((2.75,1.85,.95) if not FARL else (2.75,.95)):bar('dsteel',(.30*s,y*s2,H-.2),(.30*s,y*s2,6.3),.07,None,DK)
        if not FARL:
            for y0,y1 in((2.75,1.85),(1.85,.95)):bar('dsteel',(.30*s,y0*s2,H-.15),(.30*s,y1*s2,6.25),.045,None,DK)
        # struts from the lower corner of the inner arch to the ground inside the fence
        bar('dsteel',(3.70*s,.95*s2,2.98),(2.30*s,1.75*s2,0),.085);bar('dsteel',(3.70*s,2.75*s2,2.98),(3.0*s,2.0*s2,0),.06)
for s2 in(-1,1):
    if FARL:break
    for y in(2.8,2.35,1.4,.62):b.tint=DK;b.bx('dsteel',(0,y*s2,H-.24),(.70,.10,.20))
    for y in(2.55,.72):b.tint=(.14,.13,.12);b.bx('dsteel',(0,y*s2,H),(.30,.16,.28))  # bearings
b.tint=(.20,.19,.18);b.tube('dsteel',[(0,-2.85,H),(0,2.85,H)],.085,pick(18,8,4))
# drums the ropes run on, pulleys, ropes that people pull, bells
def sheave(p,ax,r):
    if FARL:return
    b.tint=(.05,.047,.045);ax=V(ax).normalized();b.ring('dsteel',p,ax,r,.022,pick(20,8,6),pick(6,3,3));b.tube('dsteel',[V(p)-ax*.022,V(p)+ax*.022],r*.94,pick(18,8,6));b.tint=(.12,.11,.10);b.tube('dsteel',[V(p)-ax*.045,V(p)+ax*.045],r*.35,pick(10,5,3))
for s2 in(-1,1):
    for y in(1.55,2.15):sheave((0,y*s2,H),Y,.34);b.tint=(.10,.095,.09)
    for s in(-1,1):
        for i,y in enumerate((1.25,1.85,2.45)):
            p=V((3.72*s,y*s2,2.84));sheave(p,Y,.085);hp=V((3.72*s+.085*s,y*s2,2.84))
            if not FARL:b.tint=DK;b.tube('dsteel',[p,p+Z*.17],.014,pick(6,3,3))
            b.tint=(.47,.38,.25);zz=(.95,1.25,.7)[(i+(s>0))%3]
            hang=[hp,hp-Z*.9+X*s*rr(.0,.05),V((hp.x+s*rr(.02,.12),hp.y+rr(-.05,.05),zz))]
            if not FARL:b.rope([V(x) for x in cat(hang,pick(6,2,1))],.014,pick(7,3,3),m='hemp');b.ball('hemp',hang[-1],.034,pick(8,4,4))
            b.rope([(3.64*s,y*s2,2.90),(.33*s*(1 if i%2 else .9),(1.55 if i<2 else 2.15)*s2,H+.05)],.013,sag=.10,n=pick(6,3,3),m='hemp')
    for x,y,z,r in((0,1.2,4.86,.20),(.55,2.3,4.95,.14),(-.6,1.9,4.95,.15)):
        if FARL:continue
        b.tint=(.085,.075,.060);o=V((x,y*s2,z));b.lathe('dsteel',o,Z*-1,[(r*.30,-.02),(r*.52,.01),(r*.60,r*.35),(r*.68,r*.9),(r*.84,r*1.25),(r*1.04,r*1.45),(r*.98,r*1.47),(r*.6,r*.9)][::-1],pick(22,10,5));b.tube('dsteel',[o+Z*.01,o+Z*.22],.016,pick(6,3,3));b.ball('dsteel',o-Z*r*1.42,r*.17,pick(8,4,3))
# ---------------- the iron fence
FX,FY,FH=3.55,2.35,1.22;b.tint=(.060,.055,.052)
def fence(a,d):
    a,d=V(a),V(d);L=(d-a).length;t=(d-a)/L;n=round(L/pick(.12,.12,.45));mr='iron'
    for z in(.20,.98):b.bar(mr,a+Z*z,d+Z*z,pick(.030,.030,.045),.016)
    for i in range(n+1):
        p=a+t*L*i/n;post=i%round(1.2/(L/n))==0 or i==n;h=FH+(.10 if post else 0);r=.017 if post else .0085
        if FARL:b.tube(mr,[p,p+Z*h],.016,3,cap=False);continue
        b.tint=vary((.060,.055,.052),.15);b.tube(mr,[p,p+Z*(h-.10)],r,pick(6,3,3),cap=False)
        k=pick(4,3,3);q=[(r*1.4,h-.10),(r*2.6,h-.075),(r*1.3,h-.06),(r*2.3,h-.035),(.001,h+.02)] if HQ else [(r*2.4,h-.09),(.001,h+.02)]
        b.grid(mr,[[p+V((rr_*math.cos(2*pi*j/k+.78),rr_*math.sin(2*pi*j/k+.78),z)) for j in range(k)] for rr_,z in q],None,close_v=True,flip=True,smooth=False)
for a,d in(((-FX,-FY,0),(FX,-FY,0)),((FX,-FY,0),(FX,FY,0)),((FX,FY,0),(-FX,FY,0)),((-FX,FY,0),(-FX,-FY,0))):fence(a,d)
# floor lights under the wheel
for x,y in((-.45,-1.15),(.45,-1.15),(0,1.2)):
    if FARL:continue
    o=V((x,y,.26));ax=(V((0,0,1.5))-o).normalized();b.tint=(.03,.03,.03);b.tube('dsteel',[o-ax*.13,o-ax*.10,o+ax*.08,o+ax*.12],[.055,.085,.085,.098],pick(16,8,5));b.tube('dsteel',[o-Z*.24-X*.14,o-X*.14,o+X*.14,o-Z*.24+X*.14],.012,pick(6,3,3))
b.tint=(.30,.17,.115);b.bx('wood',(3.0,-2.0,.42),(.62,.5,.84)) if 0 else None
# ---------------- the wheel
RO,RI,RF,HW=4.30,3.66,4.02,.46
def seg(i):a=2*pi*(i+.5)/N;e=V((math.sin(a),0,-math.cos(a)));f=V((math.cos(a),0,math.sin(a)));return e,f
O=V((0,0,H));HP=None
if not HQ:  # the painted hands as cut shapes where the picture is not used
    src=open('c6tex.py').read();ns={'np':np};i0=src.index('HANDS=');exec(src[i0:src.index('def styx')],ns);HP=[]
    for x,y,s,ro,kd in ns['HANDS']:
        g=unary_union([LineString([(a,d),(e,g_)]).buffer((ra+rb)/2*1.1,quad_segs=1) for a,d,e,g_,ra,rb in ns['hand_'](x,y,s,ro,kd)]+[sbox(x-.07*s,y-.065*s,x+.08*s,y-.045*s)]).simplify(pick(0,.012,.03));HP.append(g)
DOVE=Polygon([(-.155,.335),(-.03,.40),(.045,.545),(.115,.55),(.085,.41),(.06,.375),(.19,.29),(.10,.265),(.0,.235),(-.10,.11),(-.085,.25)])
for i in range(N):
    e,f=seg(i);u=-e;P=lambda t,y,r:O+e*r+f*t+Y*y
    for sd in(-1,1):
        y=sd*HW;fl=-1 if i%2 else 1
        cor=[(-RO*TA,RO),(RO*TA,RO),(RI*TA,RI),(-RI*TA,RI)];vs=[P(t,y,r) for t,r in cor];tr=rr(.93,1.07)
        uv=[((t*fl*(1 if sd<0 else -1))/1.4+.5,(0 if sd<0 else .5)+(1-(RO-r+.03)/.68)*.5) for t,r in cor]
        if HQ:w.tint=(tr,tr,tr);w.add('styx',vs,[(0,1,2,3) if sd<0 else (3,2,1,0)],uv,False)
        else:
            w.tint=vary((.335*tr,.15*tr,.070*tr),.05);w.add('wood',vs,[(0,1,2,3) if sd<0 else (3,2,1,0)],[(a*1.4,b_*.7) for a,b_ in uv],False);w.tint=(.66,.68,.66)
            g=[HP,[DOVE]][sd>0]
            if FARL:g=g[:] if sd<0 else g
            F=frame(P(0,y+sd*.006,RO+.03),f*(-sd)*fl if 1 else f,u)
            if sd<0:F=(lambda F0:F0)(lambda a,b_,z=0,i_=i:P(a,-HW-.006,RO+.03-b_))
            else:F=lambda a,b_,z=0:P(-a,HW+.006,RO+.03-b_)
            for h in g:
                h=h.simplify(.045 if FARL else .010);h=affinity.scale(h,fl,1,origin=(0,0));n0=w.p.get('paint');w.plate('paint',h,F,0,back=False,rim=False)
        w.tint=vary((.13,.10,.08),.15);vi=[P(t,y-sd*.018,r) for t,r in cor];w.add('wood',vi,[(3,2,1,0) if sd<0 else (0,1,2,3)],[(t,r) for t,r in cor],False)
        # hardwood cap along the inner edge, seams
        w.tint=vary((.115,.050,.028),.15);a_,d_=P(-RI*TA,y,RI-.012),P(RI*TA,y,RI-.012);w.bar('wood',a_,d_,pick(.060,.060,.06),.045)
        if HQ:
            w.tint=(.06,.03,.02);w.bar('wood',P(-RO*TA,y+sd*.004,RO),P(-RI*TA,y+sd*.004,RI),.012,.006);w.tint=(.45,.42,.37)
            for t in(-.45,-.15,.15,.45):w.bolt('dsteel',P(t,y,RO-.045),Y*sd,.011,.006,8)
        w.tint=(.12,.11,.10);
        if not FARL:w.bar('dsteel',P(-(RO-.05)*TA,y-sd*.05,RO-.05),P((RO-.05)*TA,y-sd*.05,RO-.05),.055,.055)
    # floor: grey boards across, dusty, two battens
    nb=pick(6,2,1);bw=2*RF*TA/nb
    for k in range(nb):
        t=-RF*TA+(k+.5)*bw;w.tint=vary((.135,.125,.115),.25);R=Matrix((f,Y,u)).transposed()
        if not HQ:w.add('wood',[P(t-bw/2,-HW,RF),P(t+bw/2,-HW,RF),P(t+bw/2,HW,RF),P(t-bw/2,HW,RF)],[(0,1,2,3)],None,False);w.add('wood',[P(t-bw/2,-HW,RF+.02),P(t+bw/2,-HW,RF+.02),P(t+bw/2,HW,RF+.02),P(t-bw/2,HW,RF+.02)],[(3,2,1,0)],None,False)
        else:w.bx('wood',P(t,0,RF+.012),(bw-.012,2*HW-.03,.024),R)
    if HQ:
        w.tint=(.075,.07,.066)
        for t in(-.33,.30):w.bx('wood',P(t,rr(-.05,.05),RF-.02),(.09,2*HW-.06,.04),Matrix((f,Y,u)).transposed())
        w.tint=(.11,.10,.09);w.bar('dsteel',P(-RF*TA,-HW+.04,RF+.05),P(-RF*TA,HW-.04,RF+.05),.06,.05)
    # spoke from each corner, forked near the hub
    a=2*pi*i/N;e2=V((math.sin(a),0,-math.cos(a)));cr=RF/math.cos(pi/N);p=O+e2*(cr-.02);k=O+e2*2.05;w.tint=vary((.12,.112,.104),.1);w.bar('dsteel',p,k,pick(.05,.05,.07),None)
    for s in(-1,1):
        for dd in(-1,1):
            if FARL and dd<0:continue
            aa=a+dd*pi/N*1.0;ee=V((math.sin(aa),0,-math.cos(aa)));w.bar('dsteel',k+e2*.04,O+ee*.60+Y*s*.42,pick(.032,.034,.06))
    if HQ:w.bx('dsteel',k,(.10,.07,.16),Matrix((V((math.cos(a),0,math.sin(a))),Y,-e2)).transposed())
for s in(-1,1):
    n=pick(40,20,8);F=frame(O+Y*s*.42,X,Z);w.tint=(.085,.08,.075);d=Point(0,0).buffer(.70,quad_segs=pick(12,5,2));d=d.difference(unary_union([Point(.43*math.cos(t*pi/5),.43*math.sin(t*pi/5)).buffer(.09,quad_segs=pick(5,2,1)) for t in range(10)])) if not FARL else d;w.plate('dsteel',d,F,.02)
    if HQ:
        w.tint=(.15,.14,.13)
        for t in range(N):w.bolt('dsteel',O+Y*s*.43+V((math.cos(pi*(t+.5)*2/N)*.60,0,math.sin(pi*(t+.5)*2/N)*.60)),Y*s,.02,.014,6)
w.tint=(.10,.095,.09);w.tube('dsteel',[O-Y*.52,O+Y*.52],.17,pick(20,8,5))
# ---------------- skeletons: shapes made once, placed by their joints
TP={}
def tpl(n,F,lo,hi,h):TP[n]=mcubes_(F,lo,hi,h)
ell=lambda x,c_,r:(np.sqrt((((x-np.array(c_))/np.array(r))**2).sum(1))-1)*min(r)
def cap(x,a,d,ra,rb=None):
    a,d=np.array(a,float),np.array(d,float);ba=d-a;t=np.clip(((x-a)@ba)/(ba@ba),0,1);return np.linalg.norm(x-a-t[:,None]*ba,axis=1)-(ra+((ra if rb is None else rb)-ra)*t)
def skull(x):  # x forward, y side, z up, from the neck joint. metres
    ys=np.stack([x[:,0],np.abs(x[:,1]),x[:,2]],1);d=ell(ys,(.000,0,.110),(.094,.070,.075));d=smin(d,ell(ys,(.030,0,.088),(.066,.058,.062)),.02)
    d=smin(d,ell(ys,(.066,0,.040),(.028,.033,.032)),.018);d=smin(d,cap(ys,(.070,.044,.058),(.012,.064,.062),.0095,.008),.008);d=smin(d,cap(ys,(.082,.012,.092),(.070,.046,.090),.009),.010)
    d=np.maximum(d,-(ell(ys,(.096,.030,.074),(.034,.0195,.0175))));d=np.maximum(d,-ell(ys,(.108,0,.050),(.030,.0095,.016)))
    j=np.minimum(cap(ys,(.082,.0,-.008),(.066,.026,-.006),.0125),cap(ys,(.066,.026,-.006),(.006,.047,.006),.0125));j=np.minimum(j,cap(ys,(.006,.047,.006),(-.002,.050,.050),.011,.008));j=smin(j,cap(ys,(.084,0,.006),(.070,.022,.008),.009),.006)
    d=np.maximum(d,-(np.maximum(np.abs(x[:,2]-.0165)-.0018,.05-x[:,0])));return np.minimum(d,j)
def pelvis(x):
    ys=np.stack([x[:,0],np.abs(x[:,1]),x[:,2]],1);d=ell(ys@np.array([[.95,-.3,0],[.3,.95,0],[0,0,1.]]).T,(-.005,.085,.045),(.055,.022,.070));inn=ell(ys,(.045,.060,.060),(.055,.040,.050));d=np.maximum(d,-inn*1)
    d=smin(d,cap(ys,(-.055,0,.060),(-.060,0,-.030),.030,.014),.02);d=smin(d,cap(ys,(-.045,.03,.05),(-.02,.075,.02),.018),.02);d=smin(d,ell(ys,(0,.085,-.025),(.032,.024,.032)),.015);d=smin(d,cap(ys,(.01,.07,-.03),(.055,.010,-.055),.012),.012);d=smin(d,cap(ys,(-.01,.075,-.05),(-.015,.055,-.095),.017),.012);return smin(d,cap(ys,(-.015,.055,-.095),(.050,.012,-.065),.010),.01)
if not FARL:tpl('sk',skull,(-.11,-.085,-.035),(.13,.085,.20),pick(.0112,.028,0));tpl('pv',pelvis,(-.11,-.145,-.14),(.095,.145,.14),pick(.0175,.034,0))
for k_,t_ in TP.items():print('TRIS',k_,len(t_[1]))
def put(n,M):
    v,t,g=TP[n];R=np.array(M.to_3x3());p=np.array(M.translation);co=np.tile(np.array(BN)*shade,(len(v),1));addmesh(c,'bone',v@R.T+p,t,g@R.T,co)
def axes(o,x,z):  # x forward, z up
    z=V(z).normalized();x=V(x);x=(x-z*x.dot(z)).normalized();y=z.cross(x);M=Matrix((x,y,z)).transposed().to_4x4();M.translation=V(o);return M
def limb(a,d,r,ends=(1.9,1.9)):  # long bone with its two swollen ends
    a,d=V(a),V(d);r*=1.25;c.tint=tuple(k*shade*rr(.96,1.03) for k in BN)
    if FARL:B.tube(c,'bone',[a,d],r*2.0,3,cap=False);return
    if NEAR:c.tube('bone',[a,a.lerp(d,.12),a.lerp(d,.86),d],[r*1.5,r,r,r*1.45],4);return
    T=(0,.02,.06,.14,.5,.84,.94,.98,1);q=(.7,1.,.93,.56,.46,.56,.92,1.,.7);P=[a.lerp(d,t) for t in T];c.tube('bone',P,[r*(ends[0] if t<.5 else ends[1])*k for t,k in zip(T,q)],6)
def ik(a,d,l1,l2,h):
    a,d=V(a),V(d);v=d-a;L=min(v.length,(l1+l2)*.998);v.normalize();x=(l1*l1-l2*l2+L*L)/(2*L);y=math.sqrt(max(0,l1*l1-x*x));h=V(h);h=(h-v*h.dot(v)).normalized();return a+v*x+h*y,a+v*L
for i in range(N):
    e,f=seg(i);u=-e;G=Matrix((f,Y,u)).transposed().to_4x4();G.translation=O+e*(RF-.03);W_=lambda q:G@V(q);D=lambda q:G.to_3x3()@V(q);shade=rr(.90,1.04)
    ph=2*pi*(-i/N);co_,si=math.cos(ph),math.sin(ph);Ln=math.radians(34+46*co_);hz=.68+.10*co_;hx=-.17-.10*co_;sy=-.17
    hip=V((hx,sy,hz))
    # spine: bends more towards the neck
    sp=[hip+V((-.03,0,.05))];ang=Ln-.38;n=17
    for k in range(n):ang+=(.72/n) if k<n*.75 else -.02;sp.append(sp[-1]+V((math.sin(ang),0,math.cos(ang)))*.033)
    dirs=[(sp[min(k+1,n)]-sp[max(k-1,0)]).normalized() for k in range(n+1)];tw=math.radians(34)
    fw=lambda k:V((dirs[k].z,0,-dirs[k].x))  # towards the chest
    k_=14;up=dirs[k_];F0=fw(k_);S0=V((0,1,0));tf=lambda k:tw*min(1,k/12)
    sf=lambda k:(S0*math.cos(tf(k))+fw(k)*math.sin(tf(k)),fw(k)*math.cos(tf(k))-S0*math.sin(tf(k)))  # side and front after the twist: the far shoulder comes forward
    if FARL:
        limb(W_(sp[0]),W_(sp[-1]),.016);c.tint=BN;ch=sp[11];M=axes(W_(ch+F0*.09),D(F0),D(dirs[11]));c.bx('bone',M.translation,(.17,.24,.30),M.to_3x3())
    elif HQ:
        for k in range(n+1):
            s_,fr=sf(k);r=.017+.008*(1-k/n);c.tint=tuple(q*shade*rr(.92,1.04) for q in BN);o=sp[k];c.tube('bone',[W_(o-dirs[k]*.0125),W_(o-dirs[k]*.006),W_(o+dirs[k]*.006),W_(o+dirs[k]*.0125)],[r,r*.84,r*.84,r],6,cap=False)
            t=o-fr*(.052 if k<13 else .04)-dirs[k]*.014;c.tube('bone',[W_(o-fr*.015),W_(t)],[.009,.005],3);c.tube('bone',[W_(o-s_*.034-fr*.018),W_(o+s_*.034-fr*.018)],.0055,3,cap=False)
    else:c.tube('bone',[W_(sp[k]) for k in(0,6,12,17)],.021,4)
    # ribs, breastbone, shoulder blades, collar bones
    s_,fr=sf(11);br=lambda q:sp[14]+fr*(.085+.045*q)-dirs[12]*(.03+.16*q)+fr*.02
    if not FARL:
        c.tint=tuple(q*shade for q in BN)
        for j,k in enumerate(pick(range(4,16),(5,8,11,14),())):
            s2,f2=sf(k);h=(k-4)/11;wd=.076+.074*math.sin(pi*min(1,(1-h)*.8+.12));fl=k<6;dp=.074+.058*math.sin(pi*min(1,(1-h)*.75+.15))
            for sd in(-1,1):
                P=[];m=pick(7,4,0)
                for a in range(m+1):
                    t=a/m*(1. if not fl else .62);an=pi*t;q=sp[k]+s2*sd*wd*math.sin(an)+f2*(dp*(1-math.cos(an))-.012*math.sin(an))-dirs[k]*(.085*t**1.2+(-.05*max(0,t-.75)*4*.3))
                    if t>.9 and not fl:q=q.lerp(br((1-h)*.95)+s2*sd*.014,.75)
                    P.append(W_(q))
                c.tube('bone',P,pick(.0082,.0125,0),3,cap=False)
        c.tint=tuple(q*shade*.97 for q in BN);M=axes(W_(br(.5)),D(fr),D(br(0)-br(1)));c.bx('bone',M.translation,(.010,.032,.17),M.to_3x3())
        put('pv',axes(W_(hip),D(V((math.cos(Ln*.55),0,-math.sin(Ln*.55)))),D(V((math.sin(Ln*.55),0,math.cos(Ln*.55))))))
    # oar: lies against the near side of the rim, the hands hold it there
    SH=[sp[14]+sf(14)[0]*sd*.155+sf(14)[1]*.02+dirs[14]*.01 for sd in(-1,1)];mid=(SH[0]+SH[1])/2
    q=math.radians(-12-38*co_);rch=.46;ph2=math.radians(28*math.cos(ph+.6)-10*math.sin(ph)-6);od=V((math.sin(ph2),0,math.cos(ph2)));YO=-HW-.045
    while 1:
        oc=V((mid.x+rch*math.cos(q),YO,mid.z+rch*math.sin(q)));hd=[oc-od*.26,oc+od*.26];hd=[hd[0],hd[1]]
        if all((h-s0).length<.585 for h,s0 in zip(hd,SH)) or rch<.06:break
        rch-=.02
    c.tint=vary((.25,.105,.082),.12);a_,d_=oc+od*.66,oc-od*1.62
    if FARL:B.tube(c,'wood',[W_(a_),W_(d_)],.03,3,cap=False)
    else:c.tube('wood',[W_(a_),W_(d_)],pick(.021,.022,.03),pick(12,5,3))
    for sd,s0,h in zip((-1,1),SH,hd):
        el,hh=ik(s0,h,.31,.285,V((-.35,-.15 if sd<0 else .5,-1)));wr=el.lerp(hh,.90);limb(W_(s0),W_(el),.0125)
        if HQ:
            o=(hh-el).cross(od).normalized()*.011;limb(W_(el+o),W_(wr+o*.9),.0075);limb(W_(el-o),W_(wr-o*.9),.0078)
        else:limb(W_(el),W_(wr),.011)
        if not FARL:  # fingers closed round the oar
            c.tint=tuple(q_*shade for q_ in BN);ax=od;n1=(wr-h);n1=(n1-ax*n1.dot(ax)).normalized();n2=ax.cross(n1)
            for g in pick((-1.6,-.55,.5,1.5),(-1,1),()):
                o=h+ax*g*.019;P=[wr+ax*g*.006]+[o+(n1*math.cos(t)+n2*math.sin(t))*.029 for t in pick((.5,1.3,2.2,3.1,4.0),(.8,2.6),())];c.tube('bone',[W_(p) for p in P],pick(.0068,.010,0),pick(5,3,3))
            if HQ:P=[wr+ax*.012]+[h+ax*.045+(n1*math.cos(t)+n2*math.sin(t))*.029 for t in(-.5,-1.4,-2.3)];c.tube('bone',[W_(p) for p in P],.0072,5)
            if HQ:  # blade and collar bone
                s2,f2=sf(14);o=s0-s2*sd*.045-f2*.055;A=[s0-f2*.02,o+dirs[14]*.035-s2*sd*.05,o-dirs[14]*.13-s2*sd*.035,s0-f2*.03-dirs[14]*.03];N_=f2*.006;vs=[W_(p+N_) for p in A]+[W_(p-N_) for p in A];c.add('bone',vs,[q_ if sd>0 else q_[::-1] for q_ in((0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0))],None,False)
                c.tube('bone',[W_(s0+f2*.01),W_(s0.lerp(br(0),.5)+dirs[14]*.02),W_(br(0))],.0075,5)
    # legs
    sp_=.16+.10*(1-co_);
    for sd,fx in((-1,hx+.10+sp_*.9),(1,hx+.02-sp_*.35)):
        h0=hip+V((0,sd*.085,-.025));ft=V((fx,sy+sd*.10,.075));kn,an=ik(h0,ft,.415,.385,V((1,0,.25)));limb(W_(h0),W_(kn),.0165,(1.7,2.1))
        if HQ:limb(W_(kn),W_(an),.0145,(2.1,1.5));limb(W_(kn+V((-.01,sd*.030,-.02))),W_(an+V((-.005,sd*.022,0))),.0062);c.ball('bone',W_(kn+(an-h0).cross(V((0,1,0))).normalized()*.0+V((.032,0,0))),.021,7)
        else:limb(W_(kn),W_(an),.014)
        if not FARL:
            c.tint=tuple(q_*shade for q_ in BN);c.tube('bone',[W_(an+V((-.05,0,-.05))),W_(an+V((-.01,0,-.02))),W_(an+V((.05,0,-.035)))],[.018,.021,.016],pick(6,4,3))
            for g in pick((-2,-1,0,1,2),(0,),()):c.tube('bone',[W_(an+V((.045,g*.007,-.035))),W_(an+V((.11,g*.014,-.050))),W_(an+V((.165-abs(g)*.008,g*.017,-.062)))],pick([.0085,.007,.006],[.03,.03,.016],0),pick(4,3,3))
    # neck and head
    nk=sp[-1];hp=Ln*.42-.05;hz_=V((math.sin(hp),0,math.cos(hp)));hf=V((math.cos(hp),0,-math.sin(hp)))
    nx=nk+(dirs[-1]+hz_).normalized()*.085
    if FARL:c.tint=BN;c.ball('bone',W_(nx+hz_*.09+hf*.02),.095,4)
    else:
        for k in pick(range(5),(0,),()):o=nk.lerp(nx,(k+.5)/5);c.tint=tuple(q_*shade for q_ in BN);c.tube('bone',[W_(nk),W_(nx)] if NEAR else [W_(o-hz_*.007),W_(o+hz_*.007)],pick(.017,.018,0),pick(7,4,3))
        put('sk',axes(W_(nx-hz_*.008+hf*.012),D(hf),D(hz_)))
save('charon',(b,'body'),(w,'mv3'),(c,'head'))
