# Don't Panic / Deep Thought (2026): a box truck with a robot sitting on the cab. +x forward, +y left, metres.
# Scale: rear tire .81 m, which makes the box 16 ft. Right side, front corner and night lights are from photos; left side and back are left plain.
from vic import *
random.seed(42); M['leather']=mat('leather',(.03,.028,.028),.55,0,nor='leather_n.jpg')
def add(n,**k): M[n]=mat(n,**k)
add('dpside',tex='dpside2_c.jpg',rough=.46); add('dpnet',tex='dpnet2_c.png',rough=.95,alpha=True)
add('dpscr',col=(.03,.03,.035),rough=.25,emit=(1,1,1)); add('dpblue',col=(.25,.35,.7),rough=.4,emit=(.02,.10,1)); add('dprope',col=(.8,.8,.8),rough=.4,emit=(1,1,1)); add('dpring',col=(.45,.05,.06),rough=.4,emit=(1,.03,.05))
add('dpwhite',col=(.9,.9,.9),rough=.3,emit=(1,.96,.88)); add('dpfoil',col=(.86,.82,.74),rough=.20,metal=1,nor='dpfoil_n.jpg'); add('dpduct',col=(1,1,1),rough=.72,nor='canvas_n.jpg'); add('dpbody',col=(1,1,1),rough=.42); add('dpdull',col=(1,1,1),rough=.62,metal=.2); add('dpglass',col=(.02,.025,.03),rough=.08,metal=0)
b=B2(); I3=Matrix.Identity(3); WHITE=(.80,.80,.79); BLK=(.035,.035,.04); DK=(.10,.09,.13)
def box(m,x0,x1,y0,y1,z0,z1,col=(1,1,1),bev=.012,R=None): b.tint=col; b.box(m,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(abs(x1-x0),abs(y1-y0),abs(z1-z0)),R,bev); b.tint=(1,1,1)
def prism(m,poly_,y0,y1,col=(1,1,1),smooth=False,caps=(1,1),uv=1): # side outline in x,z pushed across y
    b.tint=col; n=len(poly_); A=sum(poly_[i][0]*poly_[(i+1)%n][1]-poly_[(i+1)%n][0]*poly_[i][1] for i in range(n)); P=poly_ if A>0 else poly_[::-1]; y0,y1=min(y0,y1),max(y0,y1)
    if caps[0]: b.add(m,[(x,y0,z) for x,z in P],[tuple(range(n))],[(x*uv,z*uv) for x,z in P],False)
    if caps[1]: b.add(m,[(x,y1,z) for x,z in P],[tuple(range(n))[::-1]],[(x*uv,z*uv) for x,z in P],False)
    l=0
    for i in range(n):
        p,q=P[i],P[(i+1)%n]; d=math.hypot(q[0]-p[0],q[1]-p[1]); b.add(m,[(p[0],y0,p[1]),(p[0],y1,p[1]),(q[0],y1,q[1]),(q[0],y0,q[1])],[(0,1,2,3)],[(l,y0*uv),(l,y1*uv),(l+d,y1*uv),(l+d,y0*uv)],False); l+=d
    b.tint=(1,1,1)
def ln(p,q,r=.018,m='steel',col=BLK,n=6): b.tint=col; b.tube(m,[p,q],r,n); b.tint=(1,1,1)
def sag(p,q,d,n=14): p,q=V(p),V(q); return [p.lerp(q,t)-Z_*d*4*t*(1-t) for t in np.linspace(0,1,n)]
RX,FX=-2.275,2.275; BF=.755; BR=-4.075; HW=1.18; Z0=.93; Z1=3.25; CB=.84
# ---------------- wheels
for n,x,y in(('FL',FX,.86),('FR',FX,-.86)): wheel(n,x,y,.405,.24,rim=(.45,.45,.46))
for n,y in(('RL',.80),('RR',-.80)):
    e=empty('wheel_'+n,(RX,y,.405)); w=B2(); sd=1 if y>0 else -1; a=(0,sd,0); R=.405
    for o in(.155,-.155): # dual tires
        c=(0,sd*o,0); h=.115; w.tint=(1,1,1); w.lathe('rubber',c,a,[(-h,R*.62),(-h,R*.88),(-h*.8,R*.98),(h*.8,R*.98),(h,R*.88),(h,R*.70),(h*.8,R*.62)],36)
        for i in range(34):
            t=2*pi*i/34
            for q in(-1,1): w.box('rubber',(math.cos(t)*R*.985,sd*o+q*.055,math.sin(t)*R*.985),(.03,.09,.05),Matrix.Rotation(-t,3,'Y')@Matrix.Rotation(q*.3,3,'X'),.004)
    w.tint=(.30,.30,.31); w.lathe('paint',(0,sd*.155,0),a,[(.10,R*.645),(.085,R*.60),(.02,R*.57),(-.03,R*.50),(-.03,R*.36),(.0,R*.30),(.0,R*.17),(.07,R*.15),(.075,0)],30)
    w.tint=(.03,.03,.03)
    for i in range(6): # slots in the disc
        t=i*pi/3; w.box('dark',(math.cos(t)*R*.43,sd*.128,math.sin(t)*R*.43),(.035,.012,.10),Matrix.Rotation(-t,3,'Y'),.004)
    w.tint=(.42,.33,.28)
    for i in range(10): t=i*pi/5; w.rivet('steel',(math.cos(t)*R*.23,sd*.157,math.sin(t)*R*.23),a,.018)
    w.make('wheel_'+n,parent=e)
empty('steer',(1.35,.45,1.25))
# ---------------- frame and running gear
for y in(-.42,.42): box('steel',-4.0,2.95,y-.04,y+.04,.62,.84,(.05,.05,.055))
for x in np.arange(-3.9,.8,.42): box('steel',x-.03,x+.03,-1.12,1.12,.84,Z0,(.05,.05,.055))
b.tint=(.06,.055,.055); b.tube('steel',[(RX,-.62,.405),(RX,.62,.405)],.075,10); b.lathe('steel',(RX,0,.405),(0,1,0),[(-.17,.02),(-.14,.13),(0,.19),(.14,.13),(.17,.02)],16); b.tube('steel',[(RX,0,.42),(-.4,0,.62),(1.4,0,.68)],.045,8); b.tube('steel',[(FX,-.72,.405),(FX,-.4,.36),(FX,.4,.36),(FX,.72,.405)],.05,8)
for y in(-.5,.5):
    for k in range(4): b.box('steel',(RX,y,.50+k*.022),(1.15-k*.22,.07,.018),None,.004)
b.tint=(1,1,1)
box('steel',-1.35,-.75,-.98,-.50,.52,.86,(.10,.10,.10),.03); box('steel',-.98,-.2,.50,.98,.48,.86,(.10,.10,.10),.05)   # fuel and tool boxes
b.tint=(.16,.14,.12); b.tube('steel',[(-1.9,-.62,.52),(-1.0,-.62,.50)],.085,10); b.tint=(1,1,1)
# ---------------- the box, nose rounded at the top like the real one
r=.30; arc=[(BF-r+r*math.sin(t),Z1-r+r*math.cos(t)) for t in np.linspace(0,pi/2,9)]; O=[(BR,Z0),(BR,Z1)]+arc+[(BF,Z0)]
def side(y,m,col):
    P=[(x,y,z) for x,z in O]; f=tuple(range(len(O))); uv=[((x-BR)/(BF-BR),(z-Z0)/(Z1-Z0)) for x,z in O]; n=(V(P[1])-V(P[0])).cross(V(P[2])-V(P[1])); b.tint=col; b.add(m,P,[f if n.y*y>0 else f[::-1]],uv,False); b.tint=(1,1,1)
side(-HW,'dpside',(1,1,1)); side(HW,'dpbody',DK)
b.tint=DK; b.grid('dpbody',[[(x,y,z) for y in(-HW,HW)] for x,z in O[1:]],smooth=True); b.add('dpbody',[(BR,-HW,Z0),(BR,HW,Z0),(BF,HW,Z0),(BF,-HW,Z0)],[(0,1,2,3)],None,False); b.tint=(1,1,1)
for sd in(-1,1):
    y=sd*HW; e=sd*.012
    box('alu',BR,BF-.02,y,y+sd*.022,Z0-.05,Z0+.03,(.14,.13,.16),.004); box('alu',BR,BF-r,y,y+sd*.022,Z1-.07,Z1+.01,(.14,.13,.16),.004)
    b.tint=(.13,.12,.15); b.tube('alu',[(x,y+e,z) for x,z in arc]+[(BF,y+e,Z0)],.020,6); b.tint=(.2,.19,.22)
    for x in np.arange(BR+.08,BF-.05,.085): b.rivet('steel',(x,y+sd*.022,Z0-.01),(0,sd,0),.0075)
    for x in np.arange(BR+.08,BF-r,.085): b.rivet('steel',(x,y+sd*.022,Z1-.03),(0,sd,0),.0075)
    b.tint=(1,1,1)
for x in np.arange(BR+.61,BF-.3,.61): # panel seams and rivets on the plain side
    box('dpbody',x-.02,x+.02,HW,HW+.006,Z0+.03,Z1-.07,(.095,.085,.125),.002); b.tint=(.16,.15,.2)
    for z in np.arange(Z0+.1,Z1-.1,.12): b.rivet('steel',(x,HW+.006,z),(0,1,0),.006)
b.tint=(1,1,1)
box('dark',BR-.004,BR+.02,-HW+.02,HW-.02,Z0,Z1-.02)
# back: a plain roll-up door in its frame (only its slats show in the photo)
box('alu',BR-.05,BR,-HW,HW,Z1-.16,Z1,(.16,.15,.18)); box('alu',BR-.05,BR,-HW,-HW+.10,Z0,Z1,(.16,.15,.18)); box('alu',BR-.05,BR,HW-.10,HW,Z0,Z1,(.16,.15,.18))
for i in range(9): z=Z0+.02+i*.238; box('dpbody',BR-.03,BR-.006,-HW+.10,HW-.10,z,z+.228,(.11,.10,.13),.010)
# folded lift gate standing at the back, seen edge on in the sunset photo
box('dpdull',BR-.17,BR-.10,-.98,.98,.98,2.72,(.07,.065,.075),.01); box('dpdull',BR-.29,BR-.21,-.92,.92,.98,1.98,(.085,.08,.09),.01)
for y in(-.98,-.3,.3,.98): box('dpdull',BR-.20,BR-.165,y-.03,y+.03,.98,2.72,(.05,.05,.055),.006)
for y in(-.75,.75): box('dpdull',BR-.24,BR-.02,y-.05,y+.05,.46,1.05,(.05,.05,.055)); 
box('dpdull',BR-.12,BR,-1.1,1.1,.55,.66,(.05,.05,.055)); ln((BR-.1,-.7,.6),(-3.6,-.4,.8),.03); ln((BR-.1,.7,.6),(-3.6,.4,.8),.03)
b.tint=(.30,.29,.28); b.tube('steel',[(-3.05,-.98,.12),(-3.05,-.98,Z0)],.055,10); b.tint=(1,1,1)   # the leg behind the wheel
# ladder frame, right side at the back
for x in(-4.06,-3.49): box('steel',x-.022,x+.022,-HW-.13,-HW-.085,.46,4.40 if x<-4 else 3.52,(.035,.034,.04),.005)
for z in np.arange(.50,3.45,.302): box('steel',-4.06,-3.49,-HW-.12,-HW-.095,z-.014,z+.014,(.035,.034,.04),.004)
for z in(.95,2.0,3.15):
    for x in(-4.06,-3.49): ln((x,-HW-.1,z),(x,-HW,z),.012)
ln((-4.06,-HW-.1,.50),(-3.49,-HW-.1,.85),.016)
# ---------------- roof deck
ZD=3.40
for y in np.linspace(-1.22,1.22,6): box('steel',-4.1,2.98 if abs(y)<1 else BF+.35,y-.025,y+.025,ZD-.09,ZD-.03,(.05,.05,.055),.004)
for x in np.arange(-4.0,.8,.8): box('steel',x-.025,x+.025,-1.24,1.24,Z1,ZD-.08,(.05,.05,.055),.004)
for i in range(20): # deck boards
    y=-1.25+i*.1316; k=rr(.7,1.1); box('wood',-4.12,BF+.38,y+.003,y+.128,ZD-.03,ZD,(.34*k,.26*k,.21*k),.004)
box('steel',-4.12,BF+.38,-1.275,-1.25,ZD-.10,ZD+.02,(.045,.045,.05),.004); box('steel',-4.12,BF+.38,1.25,1.275,ZD-.10,ZD+.02,(.045,.045,.05),.004)
HX0,HX1,HY=1.12,3.00,.95; HZ0,HZ1=3.40,4.62
for x in np.arange(HX0+.05,HX1,.3): box('steel',x-.02,x+.02,-HY,HY,HZ0-.09,HZ0-.045,(.16,.16,.17),.004)
for y in(-HY,HY): box('steel',BF+.3,HX1,y-.03,y+.03,HZ0-.10,HZ0-.03,(.08,.08,.09),.004)
box('alu',HX0,HX1,-HY,HY,HZ0-.045,HZ0-.02,(.22,.22,.24),.004)
# rails
P=[(-4.06,-1.2),(-2.5,-1.2),(-.9,-1.2),(.70,-1.2)]
for s in(1,-1):
    for x,y in P: ln((x,y*s,ZD),(x,y*s,ZD+1.02),.017)
    for z in(ZD+1.02,ZD+.52): ln((-4.06,-1.2*s,z),(.70,-1.2*s,z),.015)
for z in(ZD+1.02,ZD+.52): ln((-4.06,-1.2,z),(-4.06,.45,z),.015); ln((.70,-1.2,z),(.70,1.2,z),.015)
box('leather',-.75,.35,-.95,-.48,ZD,ZD+.42,(1,1,1),.04); box('leather',-3.3,-1.9,.5,.98,ZD,ZD+.42,(1,1,1),.04)
# rear left corner: two poles leaning together, a pole further forward with a flat lamp, and light ropes between (night photo)
A0=(-3.95,1.12,5.05); ln((-4.02,.62,ZD),(-3.93,1.17,5.12),.024,col=(.28,.27,.27)); ln((-3.55,1.2,ZD),(-3.97,1.09,5.10),.024,col=(.28,.27,.27)); ln((-3.98,.85,4.02),(-3.70,1.17,4.02),.014,col=(.28,.27,.27))
F0=(-.1,1.17,4.62); ln((-.1,1.2,ZD),(-.1,1.17,4.66),.02,col=(.2,.2,.2)); box('steel',-.2,.02,1.10,1.22,4.64,4.80,(.6,.6,.6)); box('dpwhite',-.19,.01,1.222,1.232,4.655,4.785)
for i,(p,q,d) in enumerate([(A0,F0,.42),((-3.94,1.13,4.75),(-.1,1.18,4.42),.55),(A0,(-3.62,1.22,3.44),.0),((-3.95,1.1,5.0),(-3.95,.66,3.5),.0),(F0,(.28,1.23,3.44),.10),(F0,(.9,1.0,4.3),.25)]):
    pts=sag(p,q,d); b.tube('dprope',pts,.013,6)
    q_=b.p['dprope']; n=len(pts)*6; k=len(q_[2])-n-12
    for j in range(k,len(q_[2])): u,v=q_[2][j]; q_[2][j]=(u,i+.5)
# the speaker hung at the back corner, facing out
def cab(c,Rm,w,h,d):
    b.tint=(.035,.035,.038); b.box('matte',c,(d,w,h),Rm,.02); f=V(c)+Rm@V((d/2+.004,0,0)); b.tint=(.02,.02,.022); b.box('dark',f,(.012,w*.9,h*.92),Rm,.004); b.tint=(1,1,1)
cab((-3.55,1.40,2.98),Matrix.Rotation(pi/2,3,'Z')@Matrix.Rotation(.30,3,'Y'),.62,.86,.42); ln((-3.55,1.2,3.42),(-3.55,1.42,3.38),.02)
# LED bars and lamps along the left roof edge
box('dpblue',-3.0,.3,1.285,1.31,ZD-.06,ZD-.035)
def par(x,y,z,dv,m='dpwhite'):
    dv=V(dv).normalized(); b.tint=(.03,.03,.03); b.lathe('steel',(x,y,z),dv,[(-.12,0),(-.12,.05),(-.06,.075),(.05,.085),(.055,.075)],16); b.tint=(1,1,1); b.lathe(m,V((x,y,z))+dv*.045,dv,[(0,.074),(.004,0)],16)
for x in(-2.95,-1.6,-.2): par(x,1.40,3.44,(0,.5,-.85),'dpblue'); ln((x,1.25,3.40),(x,1.38,3.44),.01)
for x in(-3.25,-1.35): par(x,-1.47,3.42,(0,.42,-1)); ln((x,-1.25,3.38),(x,-1.45,3.44),.012)   # the two that light the lettering
# ---------------- canvas skirt under the right side, with the generator behind it and its lit window
def skirt(x0,x1,zb,seed):
    rn=random.Random(seed); nx=int((x1-x0)/.055)+1; G=[];U=[]
    for i in range(nx+1):
        x=x0+(x1-x0)*i/nx; ph=rn.uniform(-.004,.004); w=lambda z:.016*math.sin(x*19+z*1.5)+.010*math.sin(x*43+2)+ph; G.append([(x,-HW-.035-w(z)*min(1,(Z0-z)*5),z+(.012*math.sin(x*9) if k==5 else 0)) for k,z in enumerate(np.linspace(Z0-.02,zb,6))]); U.append([(x*1.3,z*1.3) for z in np.linspace(Z0-.02,zb,6)])
    b.tint=(.24,.235,.24); b.grid('cloth',G,U,flip=True); b.tint=(1,1,1)
skirt(-1.62,BF,.37,1); skirt(-2.95,-1.62,.66,2)
b.tube('dpblue',[(x,-HW-.045-.02*math.sin(x*3)**2,Z0+.015-.045*abs(math.sin(x*1.35))) for x in np.linspace(-4.0,BF+.1,70)],.011,6)
box('steel',-.95,-.40,-1.13,-.62,.30,.88,(.06,.05,.05)); 
for i in range(5): box('steel',-.86,-.50,-HW-.075,-HW-.06,.52+i*.036,.535+i*.036,(.5,.5,.5),.003)
box('steel',-.90,-.46,-HW-.07,-HW-.045,.49,.72,(.16,.16,.17)); box('dpwhite',-.88,-.70,-HW-.076,-HW-.071,.52,.69); ln((-.95,-HW-.08,.46),(-.40,-HW-.08,.46),.012,col=(.5,.5,.5)); ln((-.45,-HW-.08,.46),(-.45,-HW-.1,.26),.010,col=(.5,.5,.5))
# ---------------- cab: a white Ford-style truck
CW=.98; cabp=[(CB,.55),(CB,1.95),(CB+.10,2.08),(1.68,2.10),(1.86,2.05),(2.32,1.42),(2.40,1.38),(2.40,.55)]
prism('dpbody',cabp,-CW,CW,WHITE)
hood=[(2.38,.62),(2.38,1.38),(3.0,1.30),(3.16,1.22),(3.20,1.10),(3.20,.72),(2.74,.66),(2.72,.80),(2.62,.93),(2.45,.98),(2.40,.62)]
prism('dpbody',[(2.38,.98),(2.38,1.38),(3.0,1.30),(3.16,1.22),(3.20,1.10),(3.20,.98)],-.86,.86,WHITE); box('dark',2.4,3.15,-.6,.6,.55,1.0,(1,1,1))
for s in(-1,1): # fenders with a round arch
    a=[(FX+.50*math.cos(t),.42+.50*math.sin(t)) for t in np.linspace(0,pi,13)]; F_=[(3.20,.62)]+[q for q in a if q[1]>.55]+[(FX-.50,.55),(FX-.52,1.36),(2.38,1.38),(3.0,1.24),(3.17,1.14)]
    y0,y1=s*.84,s*1.0; b.tint=WHITE; n=len(F_); k=13
    top=lambda x:float(np.interp(x,[1.7,2.38,3.0,3.20],[1.36,1.37,1.24,1.08])); xs=[FX-.52]+[FX+.50*math.cos(t) for t in np.linspace(pi,0,13)]+[2.98,3.20]
    zs=[.55]+[max(.55,.42+.50*math.sin(t)) for t in np.linspace(pi,0,13)]+[.62,.62]
    b.grid('dpbody',[[(x,y1,z),(x,y1,max(z,top(x)))] for x,z in zip(xs,zs)],flip=s>0,smooth=False); b.grid('dpbody',[[(x,y1,max(z,top(x))),(x,y0*.95,max(z,top(x))+.03)] for x,z in zip(xs,zs)],flip=s>0,smooth=False); b.tint=(.5,.5,.5); b.grid('dpbody',[[(x,y1,z),(x,y0*.6,z)] for x,z in zip(xs,zs)],flip=s<0); b.tint=WHITE
    b.add('dpbody',[(3.20,s*.80,.62),(3.20,s*1.0,.62),(3.20,s*1.0,1.08),(3.20,s*.80,1.11)],[(0,1,2,3) if s>0 else (3,2,1,0)],None,False); b.tint=(1,1,1)
    box('dpwhite',3.20,3.215,s*.62,s*.92,.86,1.04,(1,1,1),.01); empty('head_'+('L' if s>0 else 'R'),(3.24,s*.77,.95))
    # mirrors
    if s>0: ln((1.95,s*.98,1.5),(2.0,s*1.25,1.6),.015); box('dpbody',1.95,2.06,s*1.18,s*1.38,1.42,1.80,BLK,.03)
box('dark',3.18,3.212,-.58,.58,.80,1.12,(1,1,1),.01)
for z in(.86,.95,1.04): box('alu',3.205,3.222,-.57,.57,z-.014,z+.014,(.5,.5,.5),.004)
box('dpbody',3.16,3.36,-1.02,1.02,.42,.70,(.62,.62,.62),.05)
q=[(3.375,y,.63+.035*math.sin(y*5.2)) for y in np.linspace(-1.0,1.0,40)]; b.tube('dpblue',q,.009,5)
# glass
b.add('dpglass',[(1.885,-.86,2.02),(2.315,-.93,1.44),(2.315,.93,1.44),(1.885,.86,2.02)],[(0,1,2,3)],None,False)
for y in(-.80,.80): ln((1.90,y*1.06,2.03),(2.33,y*1.16,1.43),.02,col=(.25,.25,.25))
b.add('dpglass',[(CB+.32,.985,1.44),(2.14,.985,1.44),(1.80,.985,1.98),(CB+.32,.985,1.98)],[(3,2,1,0)],None,False)
for x in(1.02,2.12): box('dark',x-.005,x+.005,.982,.986,.62,1.95,(1,1,1),.001)
box('dark',1.12,1.28,.985,1.0,1.18,1.23,(1,1,1),.005)
for s in(-1,1): box('steel',1.0,2.0,s*.88,s*1.04,.44,.50,(.08,.08,.08))
# right door: thin silver sheets down to the ground, a grey upper panel with a dark triangle
def sheet_(pts,y,col,m='dpfoil2'): f=tuple(range(len(pts))); P_=[(x,y,z) for x,z in pts]; n=(V(P_[1])-V(P_[0])).cross(V(P_[2])-V(P_[1])); b.tint=col; b.add(m,P_,[f if n.y<0 else f[::-1]],[(x*.9,z*.9) for x,z in pts],False); b.add(m,[(x,y+.006,z) for x,z in pts],[f[::-1] if n.y<0 else f],[(x*.9,z*.9) for x,z in pts],False); b.tint=(1,1,1)
add('dpfoil2',col=(.70,.70,.70),rough=.42,metal=.85,nor='steel_n.jpg')
sheet_([(CB-.02,.20),(2.20,.16),(2.20,1.10),(1.98,1.37),(CB-.02,1.40)],-1.075,(1,1,1)); sheet_([(2.20,.16),(3.05,.14),(3.05,.46),(2.20,.95)],-1.085,(.95,.95,.97))
sheet_([(CB-.02,1.41),(1.98,1.38),(1.62,2.02),(CB+.02,2.05)],-1.0,(.42,.41,.40)); b.tint=(1,1,1); b.add('dpglass',[(1.22,-1.004,1.88),(1.42,-1.004,1.74),(1.30,-1.004,1.56)],[(2,1,0)],None,False)
for i in range(5): b.tint=(.3,.3,.3); b.rivet('steel',(CB+.05+i*.31,-1.077,1.33),(0,-1,0),.012)
ln((2.08,-1.02,1.35),(1.70,-1.02,2.02),.018,col=(.6,.6,.6)); b.tint=(1,1,1)
# ---------------- camouflage net over the hood and down the right side
G=[];U=[]; prof=[(.55,1.42),(.2,1.45),(-.3,1.46),(-.75,1.45),(-1.0,1.40),(-1.13,1.25),(-1.19,1.05),(-1.22,.85),(-1.24,.65),(-1.25,.45),(-1.25,.26)]
for i in range(27):
    u=i/26; x=2.02+1.32*u; row=[];ur=[]; dz=float(np.interp(x,[2.0,2.4,3.0,3.34],[0,0,-.09,-.22]))
    for j,(y,z) in enumerate(prof):
        v=j/10; w=max(0,v-.4)/.6; hem=.16*math.sin(pi*u)+.05*math.sin(u*17); row.append((x+w*.07*math.sin(j*1.9+i)*.4,y-w*(.05*math.sin(i*.95)+.03*math.sin(i*2.3+j)),z+dz*(1-w)+(0 if v<1 else -hem+.12)+rr(-.012,.012))); ur.append((u,1-v))
    G.append(row);U.append(ur)
b.grid('dpnet',G,U,flip=True)
# ---------------- the robot. torso on the cab roof, leaning out at the top
prism('dpfoil2',[(CB+.02,2.10),(CB+.02,2.98),(1.98,2.90),(2.02,2.80),(1.50,2.12)],-.78,.78,(1.12,1.12,1.12))
for s in(-1,1):
    for x in(CB+.32,): box('alu',x-.012,x+.012,s*.782,s*.788,2.12,2.95,(.35,.35,.36),.002)
    ln((CB+.02,s*.79,2.11),(CB+.02,s*.79,2.98),.014,col=(.5,.5,.5)); ln((CB+.02,s*.79,2.98),(1.98,s*.79,2.90),.014,col=(.5,.5,.5))
# cloth neck with a wire wound round it
C=V((1.58,0,0)); b.tint=(.62,.60,.56); b.grid('cloth',[[(C.x+R_*math.cos(t),R_*math.sin(t),z) for z,R_ in[(2.90+k*.0233,.165+.018*math.sin(k*1.45+t)+.008*math.sin(t*5+k)) for k in range(20)]] for t in np.linspace(0,2*pi,25)]); b.tint=(1,1,1)
b.tint=BLK; b.tube('steel',[(C.x+.185*math.cos(t),.185*math.sin(t),2.92+.42*t/(8*pi)) for t in np.linspace(0,8*pi,90)],.007,5); b.tint=(1,1,1)
# head: six screens in a black frame, two to a side
box('dark',HX0+.02,HX1-.02,-HY+.02,HY-.02,HZ0,HZ1,(1,1,1),.01)
def scr(p,u,w,h,U0,U1,out): 
    p,u=V(p),V(u); v=[p,p+u*w,p+u*w+Z_*h,p+Z_*h]; f=(0,1,2,3) if u.cross(Z_).dot(V(out))>0 else (3,2,1,0); b.add('dpscr',v,[f],[(U0,0),(U1,0),(U1,1),(U0,1)],False)
g_=.018; h=HZ1-HZ0-2*g_
for i in range(2):
    L=(HX1-HX0)/2-2*g_; W_=HY-2*g_
    scr((HX0+g_+i*(HX1-HX0)/2,-HY-.001,HZ0+g_),(1,0,0),L,h,i*.5,i*.5+.5,(0,-1,0))       # right, u runs forward
    scr((HX1-g_-i*(HX1-HX0)/2,HY+.001,HZ0+g_),(-1,0,0),L,h,i*.5,i*.5+.5,(0,1,0))        # left, u runs back
    scr((HX1+.001,-HY+g_+i*HY,HZ0+g_),(0,1,0),W_,h,i*.5,i*.5+.5,(1,0,0))                  # front
fr=(.05,.05,.055)
for z in(HZ0,HZ1):
    for s in(-1,1): box('alu',HX0,HX1+.012,s*(HY-.012),s*(HY+.012),z-g_,z+g_,fr,.004)
    box('alu',HX1-.012,HX1+.012,-HY,HY,z-g_,z+g_,fr,.004); box('alu',HX0-.01,HX0+.02,-HY,HY,z-g_,z+g_,fr,.004)
for x in(HX0+.01,(HX0+HX1)/2,HX1-.004):
    for s in(-1,1): box('alu',x-.02,x+.02,s*(HY-.01),s*(HY+.012),HZ0,HZ1,fr,.004)
box('alu',HX1-.01,HX1+.012,-.02,.02,HZ0,HZ1,fr,.004)
ln((1.68,-.55,HZ1),(1.68,-.55,HZ1+.10),.02); box('steel',1.52,1.84,-.62,-.48,HZ1+.10,HZ1+.14,(.35,.35,.36))    # the flat fitting on top
for n,y in(('L',.80),('R',-.80)): # searchlights at the top front corners, as in the crew's drawing
    b.tint=(.04,.04,.045); b.lathe('steel',(2.86,y,HZ1+.10),(0,0,1),[(-.09,0),(-.09,.06),(.05,.075),(.055,.06)],14); empty('dpsky_'+n,(2.86,y,HZ1+.17)); b.tint=(1,1,1)
empty('dpsky_B',(-3.4,.9,ZD+.35)); par(-3.4,.9,ZD+.28,(0,0,1)); box('steel',-3.5,-3.3,.8,1.0,ZD,ZD+.17,(.04,.04,.04))
# arms and legs: orange vent hose, a black wire wound round it, crumpled silver blocks for hands and feet
OR=(.80,.36,.055)
def hose(path,R=.165,pitch=.098):
    c=[V(p) for p in cat(path,24)]; L=[0]
    for i in range(1,len(c)): L.append(L[-1]+(c[i]-c[i-1]).length)
    T=L[-1]; n=int(T/pitch)*5; pt=[]
    for i in range(n+1):
        d=T*i/n; j=max(1,min(len(c)-1,int(np.searchsorted(L,d)))); pt.append(c[j-1].lerp(c[j],(d-L[j-1])/max(1e-6,L[j]-L[j-1])))
    up=V((0,1,0)); G=[];U=[];W=[]; K=26
    for i,p in enumerate(pt):
        t=(pt[min(i+1,n)]-pt[max(i-1,0)]).normalized(); up=(up-t*up.dot(t)).normalized(); s=t.cross(up); f=T*i/n/pitch; row=[];ur=[]
        for k in range(K):
            a=2*pi*k/K; ph=(f-k/K)%1; q=R*(1-.115*math.sin(pi*ph)**.8-.016*math.sin(a*7+int(f-k/K)*2.4)*math.sin(pi*ph)); row.append(p+(up*math.cos(a)+s*math.sin(a))*q); ur.append((T*i/n*1.5,k/K*1.6))
        G.append(row);U.append(ur)
        for w in range(4): a=2*pi*((f+w/20)%1); 
        W.append(p+(up*math.cos(2*pi*f)+s*math.sin(2*pi*f))*(R+.002))
    b.tint=OR; b.grid('dpduct',G,U,close_v=True,flip=True); b.tint=(.02,.02,.02)
    W2=[]
    for i in range(int(T/pitch)*16+1):
        d=T*i/(int(T/pitch)*16); j=min(n-1,int(d/T*n)); e=d/T*n-j; p=pt[j].lerp(pt[j+1],e); t=(pt[j+1]-pt[j]).normalized(); g0=(V(G[j][0])-pt[j]); u=(g0-t*g0.dot(t)).normalized(); s=t.cross(u); a=2*pi*(d/pitch); W2.append(p+(u*math.cos(a)+s*math.sin(a))*(R+.003))
    b.tube('rubber',W2,.0075,5); b.tint=(1,1,1)
def block(c,L,W,H,pitch_,col=(1,1,1),lit=True): # sloped toe, flat underside
    c=V(c); R_=Matrix.Rotation(pitch_,3,'Y'); st=b.X; b.X=Matrix.Translation(c)@R_.to_4x4(); P_=[(-L/2,0),(-L/2+.06,H*.95),(L*.12,H),(L/2,H*.30),(L/2-.03,0)]; b.tint=col
    n=9; rn=random.Random(c.x*7+c.y)
    for i in range(5): # each face as a small crumpled sheet
        p,q=P_[i],P_[(i+1)%5]; nx=max(2,int(math.hypot(q[0]-p[0],q[1]-p[1])/.07)); d=V((q[0]-p[0],0,q[1]-p[1])).normalized(); N=V((-d.z,0,d.x))
        g=[[V((p[0]+(q[0]-p[0])*a/nx,-W/2+W*k/n,p[1]+(q[1]-p[1])*a/nx))+N*(rn.uniform(-.012,.012) if 0<a<nx and 0<k<n else 0) for k in range(n+1)] for a in range(nx+1)]
        b.grid('dpfoil',g,[[(a*.075+i*.3,k*.075) for k in range(n+1)] for a in range(nx+1)],smooth=False)
    for s in(-1,1): f=(0,1,2,3,4); b.add('dpfoil',[(x,s*W/2,z) for x,z in P_],[f if s>0 else f[::-1]],[(x*.7,z*.7) for x,z in P_],False)
    b.X=st; b.tint=(1,1,1)
for s in(-1,1):
    hose([(CB+.13,s*.72,2.78),(CB+.20,s*.98,2.74),(1.45,s*1.05,2.60),(2.2,s*1.02,2.53),(3.12,s*.80,2.55)])
    hose([(1.42,s*.70,2.24),(1.62,s*.90,2.20),(2.2,s*.93,2.18),(2.62,s*.88,2.20),(2.98,s*.82,2.02),(3.28,s*.78,1.72),(3.46,s*.76,1.50)],.17)
    b.tint=(.05,.05,.05); b.lathe('steel',(3.10,s*.80,2.55),(1,0,-.02),[(0,.0),(0,.17),(.05,.225),(.09,.225)],24); b.tint=(1,1,1)
    b.lathe('dpring',(3.18,s*.80,2.55),(1,0,-.02),[(-.02,.23),(.02,.235),(.035,.205),(.03,.12),(.028,0)],24)
    if s>0: block((3.62,.80,2.50),.90,.54,.32,.14); ln((3.18,.80,2.55),(3.4,.80,2.60),.03,col=(.2,.2,.2))   # in the photo the right arm ends in the lit red disc and only the far one shows a hand
    block((3.68,s*.76,1.14),.94,.56,.36,.10)
    for dy in(-.2,.2): ln((3.25,s*.76+dy,.66),(3.42,s*.76+dy,1.12),.02,col=(.25,.25,.26))
    b.tint=WHITE; b.add('dpbody',[(3.30,s*.54,.70),(3.30,s*.98,.70),(3.62,s*.98,1.12),(3.62,s*.54,1.12)],[(0,1,2,3),(3,2,1,0)],None,False); b.tint=(1,1,1)
    ln((HX1-.1,s*.70,HZ0-.08),(3.20,s*.74,2.74),.006,'steel',(.4,.4,.4)); ln((HX1-.02,s*.80,HZ0-.08),(3.62 if s>0 else 3.17,s*.80,2.80 if s>0 else 2.76),.006,'steel',(.4,.4,.4))
# the rainbow light rope from the neck up to the chin
b.tube('dprope',[V(p) for p in cat([(1.75,-.40,2.93),(1.90,-.62,2.98),(2.15,-.88,3.15),(2.45,-.97,3.34),(2.62,-.98,3.30),(2.66,-.98,3.14),(2.56,-.97,3.05),(2.46,-.96,3.12),(2.44,-.96,3.36)],8)],.016,7)
b.tube('dprope',sag((.4,-1.2,ZD+.35),(HX0,-.9,HZ0+.5),.15),.013,6)
b.make('body')
finish_('dontpanic')
