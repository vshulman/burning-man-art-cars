from lib2 import *
random.seed(11); M['pulpots']=mat('pulpots',tex='pulpots_c.jpg',nor='pulpots_n.jpg',rough=.40,metal=.80); M['pale']=mat('pale',(.55,.54,.50),.5,.2); M['pulpost']=mat('pulpost',tex='pulpost_c.jpg',rough=.6)
RT=[(1.25,1.12,1.02),(.92,.80,.76),(1.55,1.25,1.02),(.74,.68,.68),(1.35,.98,.80),(.95,1.0,1.02)]
GRN=(.10,.32,.14);YEL=(.85,.50,.05);BLU=(.07,.15,.42);GRY=(.62,.62,.6);WHT=(.95,.94,.9);BRN=(.24,.10,.065);ORG=(.75,.25,.06)
H0,H1=4.86,7.30
HP=cat([(0,1.06),(.05,.99),(.13,.84),(.25,.73),(.38,.76),(.52,.90),(.66,.985),(.78,.95),(.88,.78),(.95,.54),(1.0,.26)],12)
def hr(v): return float(np.interp(v,HP[:,0],HP[:,1]))
def hp(u,v,o=0): # u angle, v 0..1 height
    r=hr(v)+o; dv=.01; n=V((H1-H0)*2*dv) if 0 else None
    return V((math.cos(u)*r,math.sin(u)*r,H0+(H1-H0)*v))
def hn(u,v):
    dr=(hr(min(1,v+.01))-hr(max(0,v-.01)))/((min(1,v+.01)-max(0,v-.01))*(H1-H0)); return V((math.cos(u),math.sin(u),-dr)).normalized()
head=B2(); D=math.radians
# dark inner shell so gaps read as holes
head.lathe('dark',(0,0,0),(0,0,1),[(H0+(H1-H0)*v,hr(v)*.80) for v in np.linspace(.12,.98,16)],28)
EYES=[(24,.665),(-24,.665),(76,.63),(-76,.63),(112,.61),(-112,.61),(158,.665),(-158,.665)]
MOUTH=[(0,.36),(92,.27),(-92,.27),(180,.36)]
def blocked(u,v):
    d=math.degrees(u)
    for a,b in EYES:
        if abs((d-a+180)%360-180)*D(1)*hr(b)<.19 and abs(v-b)*2.44<.19: return 1
    for a,b in MOUTH[:1]+MOUTH[3:]:
        if abs((d-a+180)%360-180)<17 and b-.11<v<b+.10: return 1
    return 0
def panel(u0,u1,v0,v1,o,kind='flat',tilt=0,m='rust'):
    nu,nv=(17,7) if kind=='cv' else (7,17) if kind=='ch' else (7,7); P=[];U=[]; ou,ov=random.random(),random.random()
    for i in range(nu):
        a=i/(nu-1); R=[];Q=[]
        for j in range(nv):
            b=j/(nv-1); u=u0+(u1-u0)*a; v=v0+(v1-v0)*b; k=o+tilt*(b-.5)+(.014*math.sin(a*2*pi*4) if kind=='cv' else .014*math.sin(b*2*pi*4) if kind=='ch' else .012*math.sin(a*pi)*math.sin(b*pi))
            R.append(hp(u,v,k)); Q.append((ou+a*(u1-u0)*.9,ov+b*(v1-v0)*2.2))
        P.append(R);U.append(Q)
    head.tint=random.choice(RT); head.grid(m,P,U)
    ed=[P[i][0] for i in range(nu)]+[P[-1][j] for j in range(1,nv)]+[P[i][-1] for i in range(nu-2,-1,-1)]+[P[0][j] for j in range(nv-2,0,-1)]
    c=V((0,0,(ed[0].z+ed[len(ed)//2].z)/2)); inn=[p+(c-p).normalized()*.035 for p in ed]; head.grid(m,[ed,inn],close_v=True,smooth=False)
    if kind=='flat':
        for a,b in((.08,.06),(.92,.06),(.08,.94),(.92,.94),(.5,.05),(.5,.95),(.06,.5),(.94,.5)):
            u=u0+(u1-u0)*a;v=v0+(v1-v0)*b; head.rivet('steel',hp(u,v,o+tilt*(b-.5)+.004),hn(u,v),.013)
v=.13
rows=[(.12,.36,10),(.33,.53,12),(.50,.68,11),(.65,.80,13),(.78,.92,12),(.90,1.0,8)]
for ri,(a,b,n) in enumerate(rows):
    ph=rr(0,1); us=np.cumsum([rr(.6,1.4) for _ in range(n)]); us=us/us[-1]*2*pi+ph
    for i in range(n):
        u0=us[i-1]-(2*pi if i==0 else 0); u1=us[i]; w=.02+.03*random.random(); a2,b2=a+rr(-.02,.01),b+rr(-.01,.025)
        parts=[(u0-w,u1+w,a2,b2)]
        cs=[blocked(u,vv) for u in np.linspace(u0,u1,7) for vv in np.linspace(a2,b2,6)]
        if any(cs): # split into small scraps around the holes
            parts=[]
            for x in range(3):
                for y in range(3):
                    p=(u0+(u1-u0)*x/3,u0+(u1-u0)*(x+1)/3,a2+(b2-a2)*y/3,a2+(b2-a2)*(y+1)/3)
                    if not any(blocked(q,r) for q in(p[0],(p[0]+p[1])/2,p[1]) for r in(p[2],(p[2]+p[3])/2,p[3])): parts.append(p)
        elif random.random()<.045: continue
        for p in parts: panel(*p,.005+random.random()*.035+(ri%2)*.012,random.choice(['flat']*5+['cv','cv','ch']) if len(parts)==1 else 'flat',rr(-.03,.03))
# flared skirt
for i in range(11):
    u=i/11*2*pi; panel(u-.02,u+2*pi/11+.05,0,.155,rr(.01,.05),'flat',rr(-.06,0))
head.tint=(1,1,1); head.torus('steel',(0,0,H0+.01),(0,0,1),1.05,.022,48,6)
# horns, crest, cap and top burner
for i in range(20):
    u=rr(0,2*pi);v=rr(.80,.94)
    if any(abs((math.degrees(u)-a+180)%360-180)<14 for a,_ in EYES[:2]): continue
    p,n=hp(u,v),hn(u,v); n=(n+V((0,0,.25))).normalized(); head.tint=random.choice(RT); head.lathe('rust',p,n,[(-.03,.055),(0,.055),(.13,.032),(.135,.0)],12)
head.tint=(1,1,1)
for i in range(16):
    u=i/16*2*pi; p=hp(u,.965,.03); n=V((math.cos(u)*.35,math.sin(u)*.35,1)); head.lathe('alu',p,n,[(-.02,.0),(-.02,.05),(.01,.045),(.03,.018),(.10,.022),(.13,.045),(.145,.045),(.145,.0)],10)
head.lathe('alu',(0,0,H1-.05),(0,0,1),[(0,.42),(.03,.42),(.05,.34),(.13,.27),(.19,.15),(.22,.05),(.40,.03)],28)
def burner(b,c,R,ax=(0,0,1)):
    b.tint=(1,1,1); b.torus('black',c,ax,R,.017,22,6)
    for i in range(3): t=i*2*pi/3; b.tube('black',[V(c)+V((math.cos(t)*R,math.sin(t)*R,0)),V(c)+V((0,0,-.10))],.009,5)
    for i in range(14): t=i*2*pi/14; b.box('black',V(c)+V((math.cos(t)*R,math.sin(t)*R,.018)),(.02,.02,.022),bev=.004)
burner(head,(0,0,H1+.47),.17); head.torus('black',(0,0,H1+.47),(0,0,1),.10,.012,18,5)
# eyes: polished floats on stems that pop in and out, set in ringed sockets
ex=[]
for k,(a,v) in enumerate(EYES):
    u=D(a); p=hp(u,v); n=V((math.cos(u),math.sin(u),.05)).normalized(); big=k in(0,1,6,7); R=.25 if big else .20
    head.tint=(1,1,1); head.lathe('alu',p,n,[(-.22,R*.92),(.05,R),(.075,R+.03),(.10,R+.015),(.09,R-.015),(-.2,R*.88)],30); head.lathe('dark',p-n*.2,n,[(0,R),(.001,0)],20)
    if big: # green brow
        head.tint=GRN; up=V((0,0,1)); sd=n.cross(up).normalized(); P=[]
        for i in range(13):
            t=pi*(.08+.84*i/12); P.append([p+n*(.17-.10*j/5)+(sd*math.cos(t)*(R+.035)*(1-.02*j)+up*(math.sin(t)*(R+.035)+j*.045)) for j in range(6)])
        head.grid('paint',P); head.grid('paint',[[q*.985 for q in r] for r in P],flip=True)
    e=empty(f'eye_{k}',p,None); b=B2(); b.lathe('chrome',n*.10,n,[(-.17*math.cos(t),.17*math.sin(t)) for t in np.linspace(0,pi,18)],28); b.lathe('dark',n*.272,n,[(-.012,.032),(.004,.03),(.004,0)],14); b.torus('steel',n*.268,n,.045,.007,16,5)
    for i in range(6): t=i*pi/3; q=n.orthogonal().normalized(); w=n.cross(q); b.tube('steel',[n*-.2+(q*math.cos(t)+w*math.sin(t))*.10,n*.0+(q*math.cos(t)+w*math.sin(t))*.13],.008,5)
    b.make(f'eye_{k}',parent=e); ex.append(e)
# nose funnel, side horn
head.tint=(1.5,1.2,.8); head.lathe('rust',hp(0,.80,.0),(1,0,.5),[(0,.15),(.10,.13),(.20,.06),(.21,.045),(.10,.03)],16)
for a in(48,-48,135,-135):
    u=D(a);p=hp(u,.49);n=V((math.cos(u),math.sin(u),-.1)).normalized(); head.tint=RT[3]; head.lathe('rust',p,n,[(-.05,.10),(.12,.10),(.16,.15),(.20,.155),(.20,.13),(.14,.06),(.0,.05)],22); head.torus('steel',p+n*.2,n,.142,.012,20,5)
head.make('body',parent=None)
# mouths: a barrel jaw that chews below a row of sheet metal teeth
for k,(a,v) in enumerate(MOUTH):
    u=D(a); e=empty(f'jaw_{k}',hp(u,v-.065,-.10),None,u); b=B2(); r=.25 if k in(0,3) else .19; L=.30 if k in(0,3) else .42
    P=[[V((x*L+.02,math.cos(t)*r*(1-.12*x),math.sin(t)*r*(.85-.25*x)*1.0)) for t in np.linspace(pi,2*pi,15)] for x in np.linspace(0,1,6)]
    b.tint=RT[3]; b.grid('rust',P); b.grid('rust',[[q+V((0,0,.012)) for q in R] for R in P],flip=True); b.tint=(1.3,.95,.6); 
    DC=[(L+.03,math.cos(t)*r*.86,-.05+math.sin(t)*r*.72) for t in np.linspace(0,2*pi,24,endpoint=False)]; b.add('rust',DC+[(L-.02,y,z) for _,y,z in DC],[tuple(range(24))]+[(i,i+24,(i+1)%24+24,(i+1)%24) for i in range(24)],[(y*1.5+.5,z*1.5+.5) for _,y,z in DC]*2,smooth=False)
    b.tint=(1,1,1)
    for i in range(7):
        y=(i-3)/3*r*.92; h=rr(.20,.30)*(1-.2*abs(i-3)/3); x=L*1.0+.045-abs(i-3)*.02; w=r*.16
        b.add('alu',[(x,y-w,0),(x,y+w,0),(x-.012,y,h),(x-.02,y-w,0),(x-.02,y+w,0)],[(0,1,2),(4,3,2),(1,4,2),(3,0,2)],smooth=False)
    b.make(f'jaw_{k}',parent=e)
# ---------------- eight arms
def arm(k,az):
    e=empty(f'arm_{k}',(math.cos(az)*.62,math.sin(az)*.62,4.72),None,az); b=B2(); lo=k%2; j=lambda s:rr(-s,s)
    # out along x, up along z
    K=[(0,0),(.52,.02),(.92,-.10),(1.20,-.42),(1.30,-.80),(1.36,-1.16),(1.50,-1.48),(1.76,-1.66),(2.04,-1.60),(2.22,-1.34),(2.30,-1.05),(2.34,-.30)] if lo else [(0,.02),(.50,.10),(.90,.04),(1.24,-.22),(1.42,-.58),(1.50,-.92),(1.66,-1.22),(1.94,-1.38),(2.22,-1.28),(2.40,-1.02),(2.47,-.74),(2.52,.02)]
    K=[V((x+(j(.03) if i>2 else 0),(j(.05) if i>3 else 0),z+(j(.05) if i>2 else 0))) for i,(x,z) in enumerate(K)]
    Rr=[.30,.30,.29,.27,.245,.215,.185,.165,.145,.125,.105]
    pal=[('rust',RT[0]),('rust',RT[3]),('rust',random.choice([RT[2],(1.7,1.0,.55),RT[4]])),(('paint',GRY) if lo else ('alu',(1,1,1))),random.choice([('paint',YEL),('rust',RT[1]),('paint',GRN),('rust',RT[4])]),random.choice([('rust',RT[3]),('paint',BRN),('paint',BLU)]),random.choice([('paint',BLU),('alu',(1,1,1)),('paint',GRN),('rust',RT[0])]),random.choice([('paint',YEL),('alu',(.9,.9,.9)),('rust',RT[1])]),random.choice([('alu',(1,1,1)),('paint',BLU),('paint',GRY)]),('rust',RT[3])]
    for i in range(10):
        p,q=K[i],K[i+1]; d=(q-p); L=d.length; d.normalize(); r=Rr[i]; r2=Rr[i+1]*1.02; m,t=pal[i]; b.tint=t; ov=r*.42 if i else .0
        prof=[(-ov,r*.99),(-ov+.012,r*1.035),(-ov+.03,r*1.035),(-ov+.042,r)]
        if i<3: 
            for f in(.33,.66): x=L*f; prof+=[(x-.02,r*(1-.0*f)),(x-.006,r*1.03),(x+.006,r*1.03),(x+.02,r)]
        if m=='alu' and i in(3,): prof+=[(x,r*(1+(.02 if n%2 else -.012))) for n,x in enumerate(np.linspace(.06,L*.9,10))]
        prof+=[(L*.97,(r+r2)/2),(L*.97+.012,(r+r2)/2*1.03),(L+r*.18,(r+r2)/2*1.02),(L+r*.2,(r+r2)/2*.9)]
        b.lathe(m,p,d,prof,22); b.tint=(1,1,1)
        for g in range(8 if i<6 else 0):
            t=g*pi/4; o=d.orthogonal().normalized(); w=d.cross(o); n=o*math.cos(t)+w*math.sin(t); b.rivet('steel',p+d*(-ov+.06)+n*r,n,.011)
        if i in(2,6): # hubcap on the elbow
            n=V((d.z*-1,0,d.x)); n=(V((.3,1 if k%2 else -1,.45))).normalized(); n=(n-d*n.dot(d)).normalized(); s=.13 if i==2 else .08; b.lathe('chrome',p+d*L*.5+n*r*.97,n,[(0,s),(.02,s*.95),(.025,s*.7),(.05,s*.45),(.06,0)],20)
    p,q=K[10],K[11]; d=(q-p); L=d.length; d.normalize(); b.lathe('alu',p,d,[(x,.075-.02*x/L+(.009 if n%2 else -.006)) for n,x in enumerate(np.linspace(-.08,L-.12,44))],14); b.tube('black',[p+d*(L-.14),q],.014,6)
    b.X=None; c=q+V((0,0,.08)); burner(b,c,.125); b.tint=(1,1,1); b.tube('black',[K[6]+V((-.1,.12,.1)),K[8]+V((0,.17,.05)),K[10]+V((-.09,.03,0)),q+V((-.05,0,-.1))],.010,5)
    b.make(f'arm_{k}',parent=e); empty(f'fire_{k}',c+V((0,0,.03)),e)
for k in range(8): arm(k,D(22.5+45*k))
# ---------------- lattice tower
t=B2(); t0_=t.tube; rt_=random.Random(5)
def tt_(m,p,r,n=10,**k):
    if m=='steel':
        u=rt_.random(); m,t.tint=('rust',(1.15,1.0,.92)) if u<.42 else ('alu',(.80,.79,.76)) if u<.80 else ('steel',(1.1,1.1,1.1))
    t0_(m,p,r,n,**k); t.tint=(1,1,1)
t.tube=tt_; P3=lambda u,r,z:V((math.cos(u)*r,math.sin(u)*r,z)); t.tint=(1,1,1)
RG=[(4.80,.80),(4.42,1.02),(4.02,1.40),(3.55,1.46),(3.10,1.34),(2.72,1.08)]; NN=16; TW=[(z,r) for z,r in RG]
for z,r in RG: t.torus('steel',(0,0,z),(0,0,1),r,.021,40,6)
t.torus('steel',(0,0,4.80),(0,0,1),.62,.021,32,6); t.torus('steel',(0,0,3.55),(0,0,1),.7,.018,28,6); t.torus('steel',(0,0,2.72),(0,0,1),.6,.018,28,6)
for i in range(NN):
    u=i/NN*2*pi
    for a in range(len(RG)-1):
        t.tube('steel',[P3(u,RG[a][1],RG[a][0]),P3(u,RG[a+1][1],RG[a+1][0])],.014,6)
        if (i+a)%2==0: t.tube('steel',[P3(u,RG[a][1],RG[a][0]),P3(u+2*pi/NN,RG[a+1][1],RG[a+1][0])],.011,5)
        elif i%2: t.tube('steel',[P3(u+2*pi/NN,RG[a][1],RG[a][0]),P3(u,RG[a+1][1],RG[a+1][0])],.011,5)
    if i%2==0:
        t.tube('steel',[P3(u,.62,4.8),P3(u,.7,3.55),P3(u,.6,2.72)],.013,5); t.tube('steel',[P3(u,.7,3.55),P3(u+.4,1.46,3.55)],.011,5); t.tube('steel',[P3(u,.62,4.8),P3(u+.2,1.40,4.02)],.012,5); t.tube('steel',[P3(u,.6,2.72),P3(u+.3,1.34,3.1)],.011,5)
for sx in(-1,1):
    for sy in(-1,1):
        a=V((sx*.72,sy*.72,.95)); b=V((sx*.76,sy*.76,2.72)); t.tube('steel',[a,b],.032,8); t.tube('steel',[a+V((-sx*.35,0,0)),b+V((-sx*.35,sy*.2,0))],.018,6)
        for z0,z1 in((1.0,1.85),(1.85,2.7)):
            t.tube('steel',[(sx*.72,sy*.73,z0),(-sx*.74,sy*.74,z1)],.014,5); t.tube('steel',[(sx*.73,sy*.72,z0),(sx*.74,-sy*.74,z1)],.014,5)
for z in(1.85,2.3):
    t.tube('steel',[(.74,.74,z),(-.74,.74,z),(-.74,-.74,z),(.74,-.74,z)],.018,6,closed=True)
t.tube('steel',[(0,0,1),(0,0,5.0)],.05,10) # cam shaft
t.tint=(1.2,.9,.6); t.lathe('rust',(0,0,3.3),(0,0,1),[(0,.0),(0,.42),(.05,.42),(.05,.0)],24)
for i in range(20): u=i/20*2*pi; t.box('rust',P3(u,.44,3.325),(.06,.05,.05),Matrix.Rotation(u,3,'Z'),.006)
for i in range(8):
    u=D(22.5+45*i); t.tint=(1,1,1); t.tube('steel',[P3(u,.42,3.32),P3(u,.9,4.0),P3(u,.75,4.7)],.02,6) # push rods to the arms
for i in range(44): # hoses
    u=rr(0,2*pi);r=rr(.2,1.2);z=rr(3.6,4.7);q=rr(0,2*pi); C=cat([P3(u,r,z),P3(u+rr(-.4,.4),r+rr(-.2,.3),z-rr(.5,1.0)),P3(q,rr(.2,.9),rr(2.4,3.1)),P3(q+rr(-.3,.3),rr(.2,.7),rr(1.0,1.9))],5); t.tube('dark' if i%3 else 'pale',[V(x) for x in C],rr(.008,.016),5)
def speaker(p,rz):
    X=T(p,rz); t.X=X; t.tint=(1,1,1); t.box('dark',(0,0,0),(.32,.36,.60),bev=.03); t.lathe('black',(.16,0,-.10),(1,0,0),[(0,.15),(.012,.145),(-.03,.06),(-.02,.0)],22); t.lathe('black',(.16,0,.18),(1,0,0),[(0,.07),(.008,.06),(-.02,.0)],16); t.X=None
for a in(35,-35,-100,100,180): speaker(P3(D(a),1.05,3.72),D(a))
t.make('body_t'.replace('_t','t'))
# ---------------- truck
b=B2()
def lathe_w(m,p,ax,prof,n=18): b.lathe(m,p,ax,prof,n)
b.tint=(1,1,1)
for y in(-.42,.42): b.box('steel',(-.2,y,.62),(6.0,.09,.16))
for x in(-3,-1.7,-.6,.7,2.1): b.box('steel',(x,0,.60),(.10,.9,.12))
for x in(2.1,-1.75): b.tube('steel',[(x,-.9,.42),(x,.9,.42)],.05,10); b.lathe('steel',(x,-.15,.42),(0,1,0),[(0,.05),(.08,.16),(.22,.16),(.3,.05)],16)
# deck
b.box('wood',(-1.05,0,.78),(4.2,1.95,.07)); b.tint=(.9,.9,.9); b.box('alu',(-1.05,0,.735),(4.24,2.0,.05))
# rear service body
b.tint=BRN
for sy in(-1,1):
    b.box('paint',(-2.35,sy*.93,.95),(1.55,.12,.52),bev=.02); b.tint=(1,1,1)
    for i in range(6): b.box('alu',(-2.35,sy*1.0,.52+i*.036),(1.62,.05,.028),bev=.01)
    b.box('alu',(-2.35,sy*.93,1.235),(1.60,.17,.05),bev=.015)
    for x,r in((-3.0,.10),(-2.72,.085),(-1.72,.09)): b.lathe('alu',(x,sy*.99,.98),(0,sy,0),[(0,r),(.02,r*.96),(.03,r*.6),(.055,r*.35),(.06,0)],18)
    b.box('steel',(-2.28,sy*1.0,.96),(.40,.02,.52),bev=.008)
    b.tint=BRN
b.box('paint',(-3.12,0,.95),(.08,1.95,.55),bev=.02); b.tint=(1,1,1); b.box('steel',(-3.2,0,.50),(.10,1.9,.13),bev=.03)
for y in(-.75,.75): b.lathe('red',(-3.17,y,.98),(-1,0,0),[(0,.07),(.02,.065),(.04,0)],16); b.torus('chrome',(-3.17,y,.98),(1,0,0),.075,.012,18,6)
# side steps and diamond plate tanks, open cab
for sy in(-1,1):
    b.tint=(1,1,1); b.box('alu',(-.55,sy*1.03,.50),(1.9,.26,.06),bev=.015); b.lathe('alu',(-1.35,sy*.92,.60),(1,0,0),[(0,0),(0,.16),(.03,.18),(.9,.18),(.93,.16),(.93,0)],20)
    b.box('alu',(1.02,sy*1.03,.50),(1.0,.30,.05),bev=.012)
    # side box by the front wheel
    b.box('alu',(1.33,sy*.99,.90),(.95,.12,.11),bev=.015); b.tint=BRN; b.box('paint',(1.33,sy*.99,.78),(.95,.115,.11),bev=.01); b.tint=(1,1,1); b.box('alu',(1.33,sy*.99,.66),(.95,.12,.11),bev=.015)
    # railings
    for x0,x1 in((-1.45,-.75),(-.35,.35),(.35,.95)):
        p=[(x0,sy*1.0,.8),(x0,sy*1.0,1.55),(x1,sy*1.0,1.55 if x1<.9 else 1.35),(x1,sy*1.0,.8)]; b.tube('black',p,.020,6)
        for z in(1.05,1.3): b.tube('black',[(x0,sy*1.0,z),(x1,sy*1.0,z)],.012,5)
    b.tint=(.75,.75,.72); b.box('alu',(-.02,sy*1.0,1.10),(.40,.03,.40),bev=.05); b.tint=(1,1,1); b.torus('steel',(-.02,sy*1.02,1.10),(0,1,0),.11,.01,4,5)
    # ladder up the tower
    for dy in(-.16,.16): b.tube('alu',[(-.15+dy,sy*1.0,.8),(-.15+dy*.9,sy*.90,2.75)],.018,6)
    for i in range(8): b.tube('alu',[(-.31,sy*(.99-.0125*i),1.0+i*.23),(.01,sy*(.99-.0125*i),1.0+i*.23)],.012,5)
    # chain
    b.tube('steel',[V(x) for x in cat([(-.75,sy*1.0,1.5),(-.65,sy*1.02,1.15),(-.5,sy*1.02,1.12),(-.35,sy*1.0,1.5)],8)],.014,5)
# propane tanks
def tank(x,y,r,h,ti):
    b.tint=ti; b.lathe('paint',(x,y,.82),(0,0,1),[(0,r*.85),(.05,r*.85),(.06,r*.9),(.12,r),(h*.5,r),(h*.5+.008,r*1.015),(h*.5+.016,r),(h*.85,r),(h*.94,r*.8),(h,r*.35),(h+.01,0)],28)
    b.lathe('paint',(x,y,.82+h*.93),(0,0,1),[(0,r*.5),(.16,r*.5),(.16,r*.47),(0,r*.47)],20); b.tint=(1,1,1); b.lathe('brass',(x,y,.82+h),(0,0,1),[(0,.03),(.08,.03),(.09,.05),(.12,.05),(.12,0)],10)
tank(-1.12,-.55,.31,1.05,WHT);tank(-1.12,.55,.31,1.05,WHT);tank(-.45,0,.31,1.05,GRY);tank(-1.80,-.45,.20,.72,(.6,.12,.05));tank(-1.80,.45,.20,.72,YEL);tank(-1.8,0,.20,.72,WHT)
b.tint=(.5,.5,.5); b.box('alu',(-2.6,0,1.32),(.9,1.5,.10)); b.tint=(1,1,1)
for y in(-.5,.5): b.tint=(1.6,1.6,1.6); b.box('dark',(-2.84,y,1.50),(.46,.52,.14),bev=.05); b.box('dark',(-2.62,y,1.80),(.12,.52,.56),bev=.05); b.box('dark',(-2.60,y,2.16),(.10,.28,.20),bev=.045); b.tint=(1,1,1)
# gauges and gears on the rear rail
for sy in(-1,1):
    b.tube('steel',[(-3.0,sy*.93,1.25),(-3.0,sy*.93,1.75),(-1.72,sy*.93,1.75),(-1.72,sy*.93,1.25)],.018,6); b.torus('black',(-2.35,sy*.95,1.72),(0,1,0),.33,.022,30,7)
    for i in range(6): t_=i*pi/6; b.tube('black',[(-2.35+math.cos(t_)*.33,sy*.95,1.72+math.sin(t_)*.33),(-2.35-math.cos(t_)*.33,sy*.95,1.72-math.sin(t_)*.33)],.010,5)
    b.lathe('brass',(-2.35,sy*.97,1.72),(0,sy,0),[(0,.08),(.03,.07),(.04,0)],16)
    for i in range(12): b.tube('steel',[(-3.0+i*.11,sy*.93,1.25),(-3.0+i*.11,sy*.93,1.5)],.010,5)
# driver's bench, wheel, dash
b.tint=(.85,.45,.15)
for y in(-.38,.38): b.box('leather',(.62,y,1.12),(.5,.6,.13),bev=.04); b.box('leather',(.40,y,1.45),(.12,.6,.55),bev=.05)
b.tint=(1,1,1); b.box('dark',(.6,0,.95),(.55,1.5,.22)); b.box('alu',(1.28,0,1.28),(.18,1.55,.24),bev=.05)
for y in(.52,.36,.2): b.lathe('brass',(1.18,y+.02,1.30),(-1,0,0),[(0,.05),(.015,.048),(.012,0)],14)
st=empty('steer',(1.02,.38,1.42)); w=B2(); ax=V((-.75,0,.66)).normalized(); w.torus('black',(0,0,0),ax,.20,.016,28,7); w.lathe('chrome',(0,0,0),ax,[(-.02,.05),(.02,.045),(.03,0)],14)
q=ax.orthogonal().normalized(); z=ax.cross(q)
for i in range(3): a=i*2*pi/3; w.tube('chrome',[(0,0,0),(q*math.cos(a)+z*math.sin(a))*.2],.010,5)
w.make('steer',parent=st); b.tube('black',[(1.02,.38,1.42),(1.3,.38,1.18)],.022,7)
# hood and fenders of the old pickup
HX=[(1.34,.80,1.36),(1.6,.78,1.36),(2.0,.72,1.33),(2.4,.64,1.27),(2.68,.54,1.18),(2.80,.44,1.05)]
def hood(o=0): return [[V((x,math.cos(a)*(w+o)*(1 if abs(math.cos(a))>.0 else 1),.82+max(0,math.sin(a))**.62*(h-.82+o))) for a in np.linspace(0,pi,25)] for x,w,h in cat(HX,4)]
P=hood(); b.tint=BRN; b.grid('paint',P); b.tint=(1,1,1)
for i in(7,17): b.tube('chrome',[R[i]+V((0,0,.006)) for R in P],.012,6)
b.tint=WHT
for sy in(0,1):
    for i in(4,5): ii=i if sy else 24-i; b.tube('paint',[R[ii]+(R[ii]-V((R[ii].x,0,.9))).normalized()*.004 for R in P[3:-3]],.028,6)
b.tint=(1,1,1)
b.box('steel',(2.78,0,.86),(.05,.85,.36),bev=.02)
for i in range(9): b.tube('chrome',[(2.815,-.36+i*.09,.70),(2.83,-.33+i*.0825,1.04)],.012,6)
for sy in(-1,1):
    b.tint=(.22,.21,.21); C=[]
    for i in range(17):
        t_=pi*(-.02+1.0*i/16); xx=2.1-math.cos(t_)*.60; zz=.52+math.sin(t_)*.52
        C.append([V((xx+(.02*j),sy*(.56+.46*j/6),zz-(.10*(max(0,j-3)/3)**2.2)*(1))) for j in range(7)])
    b.grid('paint',C,flip=sy<0); b.grid('dark',[[v-(v-V((2.1,v.y,.42))).normalized()*.02 for v in R] for R in C],flip=sy>0); b.tint=(1,1,1)
    b.tube('chrome',[R[-1] for R in C],.016,6)
    p=V((2.66,sy*.60,1.06)); n=V((1,sy*.12,.03)).normalized(); b.lathe('chrome',p,n,[(-.18,.02),(-.12,.09),(-.02,.125),(.03,.13),(.035,.115),(.0,.10)],22); b.lathe('red',p,n,[(.0,.10),(.012,.10),(.03,.06),(.035,0)],20); b.lathe('glow',p,n,[(.034,.05),(.045,.04),(.05,0)],14); empty(f'head_{"L" if sy>0 else "R"}',p+n*.06)
for z in(.56,.68): b.tube('chrome',[V(x) for x in cat([(2.55,-1.05,z),(2.92,-.9,z),(2.98,-.4,z),(2.98,.4,z),(2.92,.9,z),(2.55,1.05,z)],6)],.045,10)
for y in(-.55,.55): b.box('chrome',(2.98,y,.62),(.09,.07,.30),bev=.025)
# ---------------- the silver creatures, skinned with flattened cookware
_w=0
def cw(b,P,flip=False,k=1.15,off=None,m='pulpots',smooth=True):
    """grid with a picture in real size, whatever the shape"""
    ou,ov=off or (random.random(),random.random()); nu,nv=len(P),len(P[0]); U=[[0]*nv for _ in P]; L=np.array([[tuple(q) for q in r] for r in P],float)
    dv=np.linalg.norm(np.diff(L,axis=1),axis=2).mean(0) if nv>1 else []; du=np.linalg.norm(np.diff(L,axis=0),axis=2).mean(1); cu=np.r_[0,np.cumsum(du)]; cv=np.r_[0,np.cumsum(dv)]
    tt=b.tint; b.tint=(1.28,1.27,1.25) if m=='pulpots' else tt
    b.grid(m,P,[[(ou+cu[i]*k,ov+cv[j]*k) for j in range(nv)] for i in range(nu)],flip=flip,smooth=smooth); b.tint=tt
def fan(b,o,ax,nrm,r0,r1,a0,a1,m,n=9,ribs=True,wav=.012,sq=.0):
    """a fin: sheet metal folded like a fan, with rods along the folds"""
    o,ax,nrm=V(o),V(ax).normalized(),V(nrm).normalized(); sd=nrm.cross(ax).normalized(); R=[]
    for i in range(n*2+1):
        t=a0+(a1-a0)*i/(2*n); d=ax*math.cos(t)+sd*math.sin(t); k=1-sq*abs(i/(2*n)-.5)*2; z=nrm*(wav if i%2 else -wav); R.append([o+d*r0,o+d*(r0+(r1*k-r0)*.5)+z*.5,o+d*r1*k+z])
    cw(b,R,m=m,smooth=False); cw(b,[[q-nrm*.006 for q in r] for r in R],flip=True,m=m,smooth=False)
    if ribs:
        for i in range(0,2*n+1,max(2,n//2)): b.tube('steel',[R[i][0]+nrm*.012,R[i][2]+nrm*.012+(R[i][2]-R[i][0])*.05],.009,5)
def ribrod(b,p,q,r0,r1,n=14,k=8):
    p,q=V(p),V(q); b.tube('alu',[p.lerp(q,i/(n-1)) for i in range(n)],[(r0+(r1-r0)*i/(n-1))*(1+.28*(i%2)) for i in range(n)],k)
def ring(b,c,n,R,r,cup=.06,m='alu'):
    b.lathe(m,c,n,[(-.03,R*1.02),(0,R*1.1),(r,R*1.02),(r*1.1,R*.9),(r*.3,R*.72),(-cup*.4,R*.5),(-cup*.5,R*.42)],22); b.lathe('chrome',V(c)-V(n).normalized()*cup*.5,n,[(0,R*.40),(.03,R*.36),(.05,R*.2),(.055,0)],16)
def fish(b,X):
    b.X=X; b.tint=(1,1,1) # nose towards +x, left side towards +y; about 1.9 m long
    S=cat([(.36,.0,.25,.12),(.10,.0,.27,.145),(-.30,-.01,.235,.13),(-.72,-.02,.16,.09),(-1.02,-.02,.09,.05)],4)
    cw(b,[[V((x,math.cos(a)*w,z+math.sin(a)*h)) for a in np.linspace(0,2*pi,21)] for x,z,h,w in S],k=1.0)
    H=cat([(.34,.03,.25,.135),(.50,.06,.25,.155),(.66,.06,.20,.145),(.80,.03,.125,.11),(.88,-.01,.05,.06)],4) # skull, open below
    cw(b,[[V((x,math.cos(a)*w,z+max(math.sin(a),-.30)*h)) for a in np.linspace(-.3,pi+.3,19)] for x,z,h,w in H],k=1.3)
    J=cat([(.30,-.26,.10,.13),(.50,-.34,.10,.15),(.70,-.36,.07,.13),(.90,-.29,.035,.06)],4); cw(b,[[V((x,math.cos(a)*w,z+math.sin(a)*h)) for a in np.linspace(pi,2*pi,13)] for x,z,h,w in J],k=1.3); cw(b,[[V((x,math.cos(a)*w*.96,z+.01+math.sin(a)*h*.9)) for a in np.linspace(pi,2*pi,13)] for x,z,h,w in J],flip=True)
    b.grid('dark',[[V((x,y,z)) for z in(-.24,.04)] for x,y in((.34,-.10),(.40,0),(.34,.10))])
    for sy in(-1,1):
        ring(b,(.63,sy*.150,.10),(.12,sy,.05),.095,.04); b.lathe('alu',(.40,sy*.10,-.27),(.1,sy,0),[(0,.165),(.03,.17),(.05,.15),(.062,.10),(.07,.04),(.072,0)],22)
        for i in range(7): x=.52+i*.054; ribrod(b,(x,sy*(.125-.008*i),-.02),(x+.02+.01*math.sin(i*2),sy*(.11-.006*i),-.15-.10*abs(math.sin(i*1.7+1))),.014,.004,9,6)
        for i in range(6): x=.55+i*.06; ribrod(b,(x,sy*(.125-.009*i),-.35),(x-.015,sy*(.12-.009*i),-.20-.04*(i%2)),.013,.004,8,6)
        for i in range(5): # gill of a folded grater
            pass
        cw(b,[[V((.34-.16*i/8,sy*(.15+(.016 if i%2 else 0)-.02*abs(j/4-.5)),-.24+.44*j/4)) for j in range(5)] for i in range(9)],flip=sy>0,m='alu',smooth=False)
        b.tint=(1.25,.95,.7); fan(b,(.12,sy*.155,.02),(-.72,0,.50),(-.2,sy,.25),.05,.66,-.34,.30,'rust',5); b.tint=(1,1,1); b.lathe('chrome',(.14,sy*.16,.01),(.1,sy,0),[(0,.09),(.04,.075),(.07,.035),(.075,0)],16)
        b.tint=RT[4]; b.lathe('rust',(.02,sy*.137,-.13),(0,sy,-.15),[(0,.15),(.012,.145),(.014,0)],20); b.tint=(1,1,1)
    fan(b,(.16,0,.10),(-.30,0,1),(0,1,0),.12,.52,-.42,.34,'alu',7,False,.02); fan(b,(-.28,0,.06),(-.55,0,1),(0,1,0),.14,.40,-.5,.35,'pulpots',6,False,.016)
    b.tint=(1.25,.95,.7); fan(b,(-.94,0,-.02),(-1,0,.06),(0,1,0),.04,.52,-.78,.78,'rust',8,True,.016,-.30); b.tint=(1,1,1)
    for i in range(11): x=.70-i*.042; ribrod(b,(x,0,.22+.04*math.sin(i*.3)),(x-.05,0,.36+.06*math.sin(i*.33)),.008,.005,8,5)
    b.X=None
def seahorse(b,X):
    b.X=X; b.tint=(1,1,1) # looks towards +x, feet at 0
    S=cat([(.06,-.02,.12,.12),(.10,.14,.20,.18),(.14,.36,.285,.235),(.08,.62,.265,.215),(.0,.84,.17,.15),(-.02,1.00,.135,.125),(.0,1.13,.145,.13)],4); cw(b,[[V((x+math.cos(a)*r,math.sin(a)*w,z)) for a in np.linspace(0,2*pi,25)] for x,z,r,w in S],k=1.05,off=(.18,.30))
    for z,r,w in((.86,.168,.15),(.52,.285,.232),(.16,.215,.195)): b.tube('alu',[V((.08*(z<.7)+.03*(z<.4)+math.cos(a)*r,math.sin(a)*w,z)) for a in np.linspace(0,2*pi,28,endpoint=False)],.014,6,closed=True)
    H=cat([(-.24,1.27,.07,.06),(-.17,1.30,.17,.13),(-.02,1.32,.215,.165),(.13,1.29,.18,.145),(.25,1.24,.10,.085),(.33,1.21,.072,.068)],4); cw(b,[[V((x,math.cos(a)*w,z+math.sin(a)*h)) for a in np.linspace(0,2*pi,21)] for x,z,h,w in H],k=1.5)
    b.lathe('alu',(.30,0,1.215),(1,0,-.20),[(0,.078),(.05,.072),(.10,.060),(.15,.062),(.16,.078),(.18,.060),(.24,.056),(.25,.074),(.28,.05),(.30,.082),(.315,.082),(.32,.03)],18); b.lathe('dark',(.61,0,1.153),(1,0,-.2),[(0,.03),(.002,0)],12)
    for sy in(-1,1):
        ring(b,(.03,sy*.158,1.37),(.25,sy,.1),.075,.045); fan(b,(-.13,sy*.12,1.36),(-.55,sy*.75,.30),(.6,sy*.55,0),.03,.30,-.62,.62,'alu',6,False,.016); b.lathe('alu',(.20,sy*.10,1.25),(.5,sy,0),[(0,.05),(.015,.045),(.02,0)],14)
        p=V((-.05,sy*.08,1.50)); q=p+V((-.05,sy*.07,.27)); ribrod(b,p,q,.030,.022,18,8); b.tube('black',[q,q+V((0,0,.09))],.010,5); b.torus('black',q+V((0,0,.10)),(0,0,1),.07,.010,16,5)
        for a,z,r,m in((.35,.40,.14,'alu'),(1.15,.66,.085,'chrome'),(1.2,.22,.10,'alu'),(.55,.10,.07,'chrome')):
            c=V((.12+math.cos(a)*.27*(1 if z>.2 else .8),sy*math.sin(a)*.215*(1 if z>.2 else .85),z)); n=V((math.cos(a),sy*math.sin(a)*1.2,0)); b.lathe(m,c,n,[(-.02,r),(.01,r),(.022,r*.9),(.022,r*.72),(.012,r*.62),(.03,r*.42),(.055,r*.22),(.06,0)],20)
        for i in range(9): # quills up the back
            z=.30+i*.072; an=.35+.11*i; ribrod(b,(-.10-.02*math.sin(i*.5),sy*.055,z),(-.10-.42*math.cos(an*.8)-.02*i,sy*(.10+.01*i),z+.16+.34*math.sin(an*.8)),.013,.011,12,6)
    b.lathe('alu',(.415,0,.42),(1,0,.02),[(-.05,.19),(0,.185),(.012,.16),(.014,.10),(.03,.085),(.034,.05),(.06,.03),(.065,0)],24)
    fan(b,(.20,0,.74),(1,0,.42),(0,1,0),.06,.48,-.30,.42,'pulpots',5,True,.01)
    C=cat([(.06,0,.02),(-.06,0,-.10),(-.26,0,-.14),(-.42,0,-.02),(-.40,0,.16),(-.26,0,.18),(-.22,0,.08)],8); n=len(C); b.tube('alu',[V(c) for c in C],[(.10-.07*i/n)*(1+.13*(i%2)) for i in range(n)],10); b.X=None
# ---------------- lobster on the hood, hammered aluminium
A='alu'; b.tint=(1,1,1)
def seg(p,q,ra,rb,n=20,m=A,fl=.0):
    p,q=V(p),V(q); d=q-p; L=d.length; b.lathe(m,p,d,[(-.02,ra*.9),(0,ra*1.04),(.03,ra*1.05),(.05,ra),(L*.6,(ra+rb)/2*1.05),(L-.03,rb),(L,rb*1.04),(L+.02,rb*.9)],n)
for i in range(6): # tail plates up the hood
    x=1.5+i*.24; z=1.36-.012*i-(.0 if i<4 else .04*(i-3)); r=.36-.012*i
    P=[[V((x+dx,math.cos(a)*(r+o),z-.10+math.sin(a)*(.24+o))) for a in np.linspace(0,pi,17)] for dx,o in((0,.03),(.05,.045),(.24,.0),(.28,-.02))]; cw(b,P)
    for sy in(-1,1):
        for g in range(3): b.lathe(A,(x+.1,sy*(r+.05+.06*g),z-.06-.03*g),(0,sy*.4,1),[(0,.045),(.02,.045),(.05,.015),(.055,0)],10)
    b.lathe(A,(x+.12,0,z+.15),(0,0,1),[(0,.035),(.10,.03),(.14,.0)],10)
HB=cat([(2.55,.95,.46,.34),(2.85,1.02,.45,.33),(3.2,.98,.40,.28),(3.55,.93,.32,.21),(3.9,.90,.22,.14),(4.25,.90,.14,.09)],5)
P=[[V((x,math.cos(a)*w,z+max(math.sin(a),-.35)*h)) for a in np.linspace(-.2,pi+.2,25)] for x,z,w,h in HB]; cw(b,P,k=1.0)
for i in(3,8,13): r=P[i]; b.tube(A,[q+(q-V((q.x,0,q.z-.1))).normalized()*.01 for q in r],.022,7)
for sy in(-1,1): # eyes and jaw studs
    b.lathe('chrome',(3.02,sy*.27,1.27),(.4,sy*.5,.9),[(-.10,.05),(0,.05),(.02,.10),(.08,.12),(.15,.08),(.18,0)],18); b.lathe('red',(3.02+.072,sy*(.27+.09),1.27+.16),(.4,sy*.5,.9),[(0,.03),(.012,.028),(.015,0)],10)
    for i in range(9): x=2.7+i*.15; w=np.interp(x,HB[:,0],HB[:,2]); z=np.interp(x,HB[:,0],HB[:,1]); b.rivet('steel',(x,sy*w*.97,z+.03),(0,sy,.2),.022)
J=cat([(3.0,.70,.36),(3.4,.66,.31),(3.85,.68,.22),(4.3,.76,.13)],5) # lower jaw
Q=[[V((x,math.cos(a)*w,z+math.sin(a)*w*.55)) for a in np.linspace(pi,2*pi,17)] for x,z,w in J]; cw(b,Q,m='alu'); b.grid(A,[[q+V((0,0,.02)) for q in r] for r in Q],flip=True)
for sy in(-1,1):
    for i in range(15):
        f=i/14; x=3.1+f*1.15; w=np.interp(x,J[:,0],J[:,2])*.96; z=np.interp(x,J[:,0],J[:,1]); h=.10-.03*f; b.add('alu',[(x-.03,sy*w,z),(x+.03,sy*w,z),(x,sy*w*.97,z+h),(x,sy*(w-.03),z)],[(0,1,2),(1,3,2),(3,0,2)],smooth=False)
        w=np.interp(x,HB[:,0],HB[:,2])*.94; z=np.interp(x,HB[:,0],HB[:,1])-.05; b.add('alu',[(x-.03,sy*w,z),(x+.03,sy*w,z),(x,sy*w*.95,z-h*.9),(x,sy*(w-.03),z)],[(0,2,1),(1,2,3),(3,2,0)],smooth=False)
    # antennae: fat springy ducts sweeping forward, then back overhead
    C=cat([(2.75,sy*.34,1.28),(3.2,sy*.46,1.30),(3.75,sy*.62,1.22),(4.2,sy*.78,1.24),(4.45,sy*.86,1.42),(4.35,sy*.90,1.62),(3.9,sy*.92,1.66),(3.2,sy*.85,1.70),(2.5,sy*.75,1.72)],14); n=len(C)
    b.tube(A,[V(x) for x in C],[((.125 if i%4==0 else .118 if i%4==1 else .062) if i<n*.17 else (.095 if i%2 else .050) if i<n*.40 else .036*(1+.16*(i%2)) if i<n*.62 else .024*(1+.16*(i%2))) for i in range(n)],12)
    for f in(): i=int(f*n); d=V(C[i+1])-V(C[i]); b.lathe(A,C[i],d,[(-.04,.06),(-.04,.105),(-.02,.12),(.02,.12),(.04,.105),(.04,.06)],18)
    # claws, low by the front wheels
    seg((2.62,sy*.80,.52),(2.95,sy*1.02,.46),.13,.14); seg((2.95,sy*1.02,.46),(3.2,sy*1.12,.44),.17,.13)
    for up in(1,0):
        C=cat([(3.12,.47,.12,.10),(3.35,.50 if up else .40,.27,.17),(3.65,.56 if up else .33,.28,.17),(3.98,.55 if up else .36,.18,.11),(4.22,.46 if up else .43,.05,.035)],6); R=[]
        for x,z,h,w in C: R.append([V((x,sy*(1.12-.10*(x-3.1)**2+math.cos(a)*w),z+(.25 if up else -.04)*max(0,x-3.15)+(1 if up else -1)*max(-.12,math.sin(a))*h*.8)) for a in np.linspace(-.35,pi+.35,19)])
        cw(b,R,flip=(not up),k=1.35); b.tube(A,[r[0] for r in R],.014,6); b.tube(A,[r[-1] for r in R],.014,6)
        if up:
            for i in range(4,len(R)-3,2):
                for a in(3,6,9,12,15): p=R[i][a]; b.rivet('steel',p,p-V((p.x,sy*1.1,.5)),.017)
        for i in range(6,len(R)-2):
            for e_ in(0,-1): p=R[i][e_]; h=.055*(-1 if up else 1); b.add('alu',[p+V((-.018,0,0)),p+V((.018,0,0)),p+V((0,0,h)),p+V((0,.012,0))],[(0,1,2),(1,3,2),(3,0,2),(2,1,0)],smooth=False)
# spiny silver fish riding the cowl
for sy in(-1,1):
    C=cat([(1.0,.02,.04),(1.2,.10,.06),(1.5,.15,.08),(1.8,.10,.05),(1.95,.03,.02)],5); cw(b,[[V((x,sy*.62+math.cos(a)*w,1.52+math.sin(a)*h)) for a in np.linspace(0,2*pi,14)] for x,h,w in C])
    for i in range(7): b.tube(A,[(1.15+i*.1,sy*.62,1.62),(1.02+i*.1,sy*.62,1.82-.01*i)],[.012,.003],5)
    b.lathe('chrome',(1.76,sy*.68,1.55),(0,sy,0),[(0,.035),(.02,.03),(.025,0)],10)
b.box('steel',(-2.18,0,1.30),(.5,.5,.06)); seahorse(b,T((-2.18,0,1.42),pi)); fish(b,T((-.15,1.42,2.66),.06,-.05))
for x in(-.5,.15): b.tube('steel',[(x,1.40,2.50),(x,.9,1.9)],.020,6)
b.tube('steel',[(-.15,1.30,2.70),(-.1,1.0,2.75)],.02,6)
# the poster and the name plate of the old truck
for sy in(-1,1):
    b.tint=(1,1,1); x,z=-2.28,.96; w,h=.185,.24; y=sy*1.022; q=[(x-w,y,z-h),(x+w,y,z-h),(x+w,y,z+h),(x-w,y,z+h)]; u=[(0,0),(1,0),(1,1),(0,1)] if sy<0 else [(1,0),(0,0),(0,1),(1,1)]; b.add('pulpost',q,[(0,1,2,3) if sy<0 else (3,2,1,0)],u,smooth=False)
# ---------------- totem figures of hammered cookware on the corners
def armour(x,y,z): # a leg of old armour: boot, greaves, knee, hammered thigh, hip
    b.tint=(1,1,1); sy=1 if y>0 else -1; R=lambda P,k=1.5,m='pulpots':cw(b,[[V((x+ox+math.cos(a)*r,y+math.sin(a)*r*.92,z+h)) for h,r,ox in P] for a in np.linspace(0,2*pi,21)],k=k,m=m)
    R([(0,.155,.03),(.02,.16,.03),(.05,.14,.02),(.12,.125,0),(.20,.13,0),(.235,.115,0)],m='alu'); R([(.235,.10,0),(.24,.135,0),(.33,.118,0),(.335,.126,0),(.42,.112,0),(.425,.120,0),(.50,.125,0),(.51,.10,0)],m='alu')
    R([(.50,.11,0),(.55,.165,.01),(.64,.19,.02),(.70,.17,.01)]); R([(.68,.15,.01),(.70,.195,.02),(.80,.205,.02),(.86,.19,.01),(.87,.15,0)],m='alu'); R([(.85,.15,0),(.87,.185,.0),(1.0,.18,-.01),(1.10,.15,-.02),(1.12,.10,-.02)],1.1)
    for a,h in np.array([(math.pi*t,.19+.0*t) for t in (.1,.4,.6,.9)]): pass
    R([(1.10,.11,-.02),(1.13,.15,-.02),(1.22,.145,-.03),(1.30,.09,-.04),(1.33,.0,-.04)],m='alu')
    for h,r in((.24,.136),(.335,.127),(.425,.121),(.70,.197),(.87,.187),(1.13,.151)): b.tube('alu',[V((x+math.cos(a)*r,y+math.sin(a)*r*.92,z+h)) for a in np.linspace(0,2*pi,22,endpoint=False)],.007,5,closed=True)
    for i in range(6): a=.5+i; b.lathe('chrome' if i%2 else 'alu',(x+math.cos(a)*.17,y+math.sin(a)*.155,z+.60+.09*i),(math.cos(a),math.sin(a),0),[(0,.06),(.015,.055),(.018,.035),(.035,.02),(.04,0)],14)
    C=cat([(x+.10,y+sy*.06,z+1.24),(x+.34,y+sy*.10,z+1.30),(x+.62,y+sy*.06,z+1.24),(x+.95,y,z+1.28)],10); n=len(C); b.tube('alu',[V(c) for c in C],[(.055 if i%5<2 and i<14 else .030)*(1+.14*(i%2)) for i in range(n)],9)
def column(x,y,z): # a leaning pile of hammered dishes, flat towards the front
    b.tint=(1,1,1); sy=1 if y>0 else -1; rt=random.Random(int(90+y*10))
    S=[(0,.06,.05),(.06,.13,.08),(.20,.20,.11),(.42,.23,.13),(.62,.17,.12),(.76,.21,.13),(.95,.20,.12),(1.08,.13,.10),(1.20,.17,.12),(1.34,.15,.10),(1.44,.05,.05)]
    ax=lambda h:(x-.06*h,y+sy*(.02+.10*math.sin(h*2.2)))
    cw(b,[[V((ax(h)[0]+math.cos(a)*d,ax(h)[1]+math.sin(a)*w,z+h)) for h,w,d in cat(S,3)] for a in np.linspace(0,2*pi,23)],k=1.25)
    for i in range(20):
        h=.10+1.28*i/19; w=np.interp(h,[q[0] for q in S],[q[1] for q in S]); d=np.interp(h,[q[0] for q in S],[q[2] for q in S]); a=rt.uniform(-1.3,1.3) if i%4 else rt.uniform(2,4.2); R_=rt.uniform(.055,.125); c=V((ax(h)[0]+math.cos(a)*d,ax(h)[1]+math.sin(a)*w,z+h)); n=V((math.cos(a)*w,math.sin(a)*d,rt.uniform(-.05,.06))); k=i%3
        b.lathe('chrome' if i%5==0 else 'alu',c-n.normalized()*.015,n,[(0,R_),(.012,R_),(.020,R_*.9),(.014,R_*.74),(.016,R_*.5),(.045 if k else .020,R_*.3),(.05 if k else .022,R_*.12),(.048 if k else .02,0)],18)
    b.tube('steel',[(x-.1,y,z-.35),(x-.1,y,z+1.2)],.022,6)
for y in(-.84,.84): column(1.06,y,1.36)
for y in(-.95,.95): armour(-.78,y,.82)
# bells
def bell(x,y,z,s):
    b.tint=(.75,.68,.55); b.lathe('alu',(x,y,z),(0,0,1),[(0,.30*s),(.015*s,.30*s),(.08*s,.25*s),(.20*s,.17*s),(.34*s,.125*s),(.42*s,.09*s),(.46*s,.03*s),(.52*s,.03*s)],26); b.lathe('dark',(x,y,z+.01),(0,0,1),[(0,.285*s),(.3*s,.10*s),(.31*s,0)],20); b.tube('steel',[(x,y,z+.5*s),(x*.8,y*.8,z+.75*s)],.014,5)
bell(-.25,-1.25,2.35,1.05);bell(-.25,1.25,2.35,1.05);bell(1.15,0,2.78,.8);bell(-1.25,.75,2.3,.8);bell(-1.25,-.75,2.3,.8)
# street lanterns
def lantern(i,x,y,z,s=1):
    b.tint=(1,1,1); b.tube('black',[(x,y,1.2),(x,y,z)],.02,7)
    for a in range(6):
        t0=a*pi/3; b.tube('black',[(x+math.cos(t0)*.06*s,y+math.sin(t0)*.06*s,z),(x+math.cos(t0)*.13*s,y+math.sin(t0)*.13*s,z+.26*s)],.009,5)
    b.lathe('glow',(x,y,z+.01),(0,0,1),[(0,0),(0,.045*s),(.22*s,.10*s),(.22*s,0)],6); b.lathe('black',(x,y,z+.26*s),(0,0,1),[(-.01,.16*s),(.02*s,.16*s),(.10*s,.07*s),(.12*s,.09*s),(.18*s,.03*s),(.26*s,.0)],6); empty(f'lamp_{i}',(x,y,z+.12))
for i,(x,y,z) in enumerate(((-1.45,-1.02,2.35),(-1.45,1.02,2.35),(-3.0,-.93,2.05),(-3.0,.93,2.05))): lantern(i,x,y,z)
# name board under an arch of gears
b.tint=(.06,.055,.05); X=1.02; P=[[V((X+.02*j,(.52-.0*j)*(i/12*2-1),2.05+.10*math.cos((i/12*2-1)*1.4)+j*0+(k_*.24))) for k_ in(0,1)] for j in(0,) for i in range(13)]
b.grid('paint',P); b.grid('paint',[[q-V((.03,0,0)) for q in r] for r in P],flip=True); b.tint=(1,1,1)
b.tube('chrome',[r[0] for r in P],.018,6); b.tube('chrome',[r[1] for r in P],.018,6); b.lathe(A,(X,-.5,1.98),(0,1,0),[(x,.06+(.008 if n%2 else 0)) for n,x in enumerate(np.linspace(0,1.0,40))],14)
for i in range(11): t_=pi*i/10; p=V((X,math.cos(t_)*.40,2.42+math.sin(t_)*.22)); b.lathe(A,p,(0,math.cos(t_),math.sin(t_)),[(0,.05),(.05,.05),(.12,.0)],6)
for y in(-.2,0,.2): b.lathe('red',(X+.03,y,2.48),(1,0,0),[(0,.04),(.03,.03),(.04,0)],12)
b.tube('steel',[(X,-.55,2.45),(X,.55,2.45)],.02,6)
for i in range(14): y=-.35+i*.054; b.tube(A,[(X,y,1.93),(X+.05,y*1.1,1.75),(X+.02,y*1.25+.04*(-1)**i,1.58)],.012,5)
f=bpy.data.curves.new('tx','FONT'); f.body='EL PULPO MECANICO'; f.size=.135; f.align_x='CENTER'; f.extrude=.004; f.resolution_u=2; o=bpy.data.objects.new('tx',f); sc.collection.objects.link(o); bpy.context.view_layer.update(); me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
vs=[]; w_=max(abs(v.co.x) for v in me.vertices)
for v in me.vertices: y=v.co.x/w_*.47; vs.append((X+.012+v.co.z,y,2.05+.10*math.cos(y/.52*1.4)+.075+v.co.y))
b.add('sign',vs,[tuple(p.vertices) for p in me.polygons],smooth=False); bpy.data.objects.remove(o)
empty('fire_8',(0,0,H1+.5)); empty('seat',(.55,.38,1.78))
b.make('bodyb')
for n,(x,y) in {'FL':(2.1,.80),'FR':(2.1,-.80),'RL':(-1.75,.78),'RR':(-1.75,-.78)}.items(): wheel(n,x,y,.42,.26,rim=(.75,.72,.68))
bpy.context.view_layer.update()
print('TRIS',sum(len(p.vertices)-2 for o in sc.objects if o.type=='MESH' for p in o.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath=bpy.path.abspath('/root/work/out/pulpo_raw.blend'))
