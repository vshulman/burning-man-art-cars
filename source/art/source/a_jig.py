from artlib import *
b=A();S=.0124
def W(px,py):return V(((px-640)*S,0,(1045-py)*S))
def tire(c,ax,R=.52,w=.27,hub=True,sd=1):
    ax=V(ax);h=w/2;b.tint=(.17,.165,.15);b.lathe('rub',c,ax,[(-h*.75,R*.60),(-h,R*.70),(-h,R*.86),(-h*.8,R*.97),(-h*.25,R),(h*.25,R),(h*.8,R*.97),(h,R*.86),(h,R*.70),(h*.75,R*.60)],22)
    if hub:b.tint=(.10,.10,.10);b.lathe('blk',c,ax*sd,[(h*.7,R*.61),(h*.5,R*.57),(-h*.2,R*.5),(-h*.1,R*.22),(h*.5,R*.2),(h*.5,0)],16);b.tint=(.8,.8,.8);b.lathe('chr',c,ax*sd,[(h*.5,R*.16),(h*1.0,R*.14),(h*1.25,.02),(h*1.25,0)],12)
def bogie(c,x,z,fend,tr=.62):  # two axles with double wheels. x: along the frame, z: away from the frame towards the wheels
    b.X=frame(c,x,z);b.tint=(.10,.095,.09)
    for y in(-.42,.42):b.bx('blk',(0,y,-.30),(2.5,.10,.24));b.bx('blk',(0,y,-.05),(1.5,.09,.10))
    for x_ in(-1.05,0,1.05):b.bx('blk',(x_,0,-.30),(.1,.84,.18))
    for x_ in(-tr,tr):
        b.rod('blk',(x_,-.95,0),(x_,.95,0),.075,10);b.lathe('blk',(x_-.16,0,0),(1,0,0),[(0,0),(0,.17),(.1,.25),(.24,.25),(.4,.12),(.42,0)],14)
        for s in(-1,1):b.bx('blk',(x_*.55,s*.42,-.12),(.75,.07,.07));tire((x_,s*.72,0),(0,1,0),hub=False);tire((x_,s*1.02,0),(0,1,0),sd=s)
    if fend:
        for s in(-1,1):
            G=[];n=12
            for i in range(n+1):
                a=(i/n-.5)*2;px=a*1.32;pz=-.56-.0*a+(.42*max(0,abs(a)-.72)/.28);G.append([V((px,s*.62,pz)),V((px,s*1.18,pz)),V((px,s*1.18,pz-.05))])
            b.tint=(.75,.76,.77);b.grid('alu',G,smooth=False);b.grid('alu',G,flip=True,smooth=False)
    b.X=None
def tank(pts,R,ends):
    b.tint=(.86,.87,.88);p=[V((q[0],0,q[1])) for q in pts];n=26;k=len(p);rings=[]
    for i in range(k):  # mitred joints between straight pieces, like stove pipe
        a=(p[i]-p[i-1]).normalized() if i else None;c=(p[i+1]-p[i]).normalized() if i<k-1 else None
        t=((a or c)+(c or a)).normalized();d=(c or a);y=V((0,1,0));u=y.cross(t).normalized();cs=max(.7,t.dot(d));rings.append([p[i]+(u*math.cos(2*pi*j/n)/cs+y*math.sin(2*pi*j/n))*R for j in range(n)])
    for i in range(k-1):
        L=(p[i+1]-p[i]).length;b.grid('alu',[rings[i],rings[i+1]],[[(j/n*3.4,o) for j in range(n)] for o in(0,L*.8)],close_v=True,flip=False)
    b.tint=(.72,.73,.74)
    for i in range(1,k-1):b.tube('alu',[q+(q-p[i]).normalized()*.02 for q in rings[i]],.035,6,closed=True)
    for i in range(k-1):  # weld seams halfway
        if (p[i+1]-p[i]).length>1:b.tube('alu',[(q+r)/2 for q,r in zip(rings[i],rings[i+1])],.012,4,closed=True)
    e,d=p[ends],(p[ends]-p[ends-1 if ends else 1]).normalized();b.tint=(.86,.87,.88);b.lathe('alu',e,d,[(0,R),(.12,R*.97),(.24,R*.82),(.32,R*.5),(.35,0)],n);b.tube('alu',[e+d*.01+(q-e)*1.03 for q in rings[ends]],.03,6,closed=True);return e,d
def cab(o,fwd,up,main,stripe):
    b.X=frame(o,fwd,up);z0=.42  # local: front wheel in the origin, x forward, z up
    dk=(.09,.085,.08)
    for y in(-.42,.42):b.bx('blk',(-1.9,y,.28),(5.6,.09,.24),tint=dk)
    for x in(.6,-1,-2.4,-3.6,-4.4):b.bx('blk',(x,0,.28),(.12,.84,.2),tint=dk)
    b.rod('blk',(0,-.9,0),(0,.9,0),.06,8,tint=dk)
    for s in(-1,1):tire((0,s*1.0,0),(0,1,0),.52,.30,False);b.tint=(.62,.62,.62);b.lathe('chr',(0,s*1.0,0),(0,s,0),[(.12,.32),(.09,.29),(.06,.26),(.10,.19),(.17,.18),(.19,.10),(.26,.09),(.27,0)],16)
    # hood, open grille, cab with sloping screen, sleeper
    def hull(sec,col,m='pnt'):
        b.tint=col;b.grid(m,sec,close_v=True,flip=False,smooth=False)
        for r,f in((sec[0],1),(sec[-1],0)):b.add(m,r,[tuple(range(len(r)))[::-1] if f else tuple(range(len(r)))],smooth=False)
    def sec(x,w,z1,z2,ch=.10,x2=None):x2=x if x2 is None else x2;return[V((x,-w,z1)),V((x,w,z1)),V((x+(x2-x)*.85,w,z2-ch)),V((x2,w-ch,z2)),V((x2,-w+ch,z2)),V((x+(x2-x)*.85,-w,z2-ch))]
    hull([sec(-1.05,.92,.42,1.62),sec(.2,.80,.42,1.50),sec(1.12,.72,.42,1.36)],main)
    hull([sec(-2.45,1.02,.42,2.62,.14),sec(-1.45,1.02,.42,2.62,.14,-1.55),sec(-1.05,1.0,.42,1.62,.05)],main)
    hull([sec(-3.75,1.05,.42,2.74,.16),sec(-2.50,1.05,.42,2.74,.16)],main)
    b.bx('blk',(1.125,0,.92),(.03,1.18,.80),tint=(.05,.05,.05))
    for i in range(17):b.bx('chr',(1.15,-.56+i*.07,.92),(.03,.022,.80),tint=(.7,.7,.7))
    for z in(.51,1.33):b.bx('chr',(1.15,0,z),(.06,1.26,.07),tint=(.75,.75,.75))
    for s in(-1,1):b.bx('chr',(1.15,s*.62,.92),(.06,.07,.88),tint=(.75,.75,.75))
    b.bx('chr',(1.28,0,.14),(.12,2.2,.34),tint=(.55,.56,.57))
    for s in(-1,1):  # fenders, lamps, side gear
        G=[[V((math.cos(a)*.66,s*(.70),math.sin(a)*.66+.02)),V((math.cos(a)*.66,s*1.17,math.sin(a)*.66+.02)),V((math.cos(a)*.60,s*1.18,math.sin(a)*.60+.02))] for a in np.linspace(.25,pi-.05,14)]
        b.tint=stripe;b.grid('pnt',G,flip=s<0);b.grid('pnt',G,flip=s>0)
        b.bx('pnt',(.80,s*.96,.42),(.55,.40,.30),tint=stripe);b.bx('port' if 0 else 'chr',(1.09,s*.96,.45),(.05,.36,.16),tint=(.8,.8,.8))
        b.bx('pnt',(-2.35,s*1.035,1.32),(2.75,.045,.075),tint=stripe);b.bx('pnt',(-2.35,s*1.035,1.45),(2.75,.045,.075),tint=stripe)
        a,c=V((-1.0,s*.955,1.32)),V((1.08,s*.735,1.0))
        for dz in(0,.12):b.bar('pnt',a+V((0,0,dz)),c+V((0,0,dz*.8)),.035,.065,tint=stripe)
        b.bx('gls',(-1.87,s*1.02,1.98),(.82,.03,.62),tint=(1,1,1));b.bx('gls',(-3.1,s*1.05,2.2),(.34,.03,.26),tint=(1,1,1))
        for x in(-1.38,-2.40):b.bx('blk',(x,s*1.022,1.45),(.014,.012,1.75),tint=dk)
        b.bx('chr',(-2.25,s*1.05,1.60),(.16,.03,.05),tint=(.7,.7,.7))
        b.tint=(.80,.80,.80);b.rod('chr',(-2.47,s*1.22,.75),(-2.47,s*1.22,1.25),.05,8);b.lathe('chr',(-2.47,s*1.22,1.25),(0,0,1),[(0,.05),(.05,.11),(1.1,.11),(1.15,.06),(1.55,.06)],12);b.tube('chr',[(-2.47,s*1.22,2.75),(-2.47,s*1.22,2.95),(-2.53,s*1.24,3.10),(-2.66,s*1.26,3.2)],.058,8,cap=False)
        b.lathe('chr',(-.55,s*1.04,1.05),(0,0,1),[(0,0),(0,.13),(.62,.13),(.64,.17),(.78,.17),(.80,0)],14)
        b.tint=(.62,.63,.64);b.lathe('alu',(-3.35,s*.98,.12),(1,0,0),[(0,0),(.03,.24),(.07,.31),(1.6,.31),(1.64,.24),(1.67,0)],18)
        for x in(-3.0,-2.1):b.tube('chr',[(x,s*.98+math.cos(a)*.32,.12+math.sin(a)*.32) for a in np.linspace(0,2*pi,14)[:-1]],.02,4,closed=True)
        b.tint=(.7,.7,.7);b.rod('chr',(-1.30,s*1.0,1.75),(-1.05,s*1.42,1.85),.014,4);b.rod('chr',(-1.30,s*1.0,2.2),(-1.05,s*1.42,2.15),.014,4);b.bx('chr',(-1.05,s*1.44,2.0),(.05,.18,.42))
    for s in(-1,1):  # split windscreen
        p=lambda x,y,z:V((x,y,z));q=[p(-1.075,s*.06,1.70),p(-1.075,s*.90,1.70),p(-1.485,s*.86,2.46),p(-1.485,s*.06,2.46)];q=[v+V((.02,0,.01)) for v in q];b.tint=(1,1,1);b.add('gls',q,[(0,1,2,3) if s>0 else (3,2,1,0)],smooth=False)
    b.bx('chr',(-1.42,0,2.56),(.42,2.02,.03),Matrix.Rotation(.25,3,'Y'),tint=(.7,.7,.7))
    for i in range(5):b.bx('amb',(-1.75,-.6+i*.3,2.67),(.14,.07,.07),tint=(1,1,1))
    b.tint=(.75,.75,.75)
    for s in(-1,1):b.lathe('chr',(-2.3,s*.45,2.75),(1,0,0),[(0,0),(0,.03),(.5,.035),(.6,.08),(.6,0)],8)
    b.X=None
mm('amb',(1,.35,.05),.3,emit=(1,.35,.05))
BL=(.012,.075,.42);LB=(.36,.62,.72);LB2=(.42,.62,.76);B3=(.012,.09,.46)
f1=V((.545,0,-.839));u1=V((.839,0,.545));f2=V((-.43,0,-.90));u2=V((-.90,0,.43))
cab(W(628,968),f1,u1,BL,LB);cab(W(897,600),f2,u2,LB2,B3)
q=lambda l:[(W(*p).x,W(*p).z) for p in l]
lo=q([(520,668),(503,590),(505,500),(548,418),(620,368),(700,352),(868,350)]);up=q([(912,392),(925,325),(906,262),(850,208),(780,190),(628,192)])
R=.70;tank(lo,R,-1);e,d=tank(up,R,-1)
b.X=None;b.bx('pnt',e+d*.32+V((0,0,-.1)),(.05,.34,.12),tint=(.6,.6,.6))
for y in(-.1,0,.1):b.bx('red',e+d*.36+V((0,y,-.1)),(.03,.06,.05),tint=(1,1,1))
bogie(W(711,43),(1,0,0),(0,0,1),1);bogie(W(739,208),(1,0,0),(0,0,1),1)
bogie(W(1042,294),(0,0,-1),(1,0,0),1);bogie(W(352,580),(-.26,0,.965),(-.965,0,-.26),1)
dk=(.09,.085,.08)
# frames that tie the rear axles to the trucks, and the posts that carry the trailers' own axles
for y in(-.42,.42):
    b.bar('blk',W(455,690)+V((0,y,0)),W(404,645)+V((0,y,0)),.10,.24,tint=dk);b.bar('blk',W(1000,360)+V((0,y,0)),W(960,440)+V((0,y,0)),.10,.24,tint=dk)
    for x in(668,760):b.bar('blk',W(x,66)+V((0,y,0)),W(x,150)+V((0,y,0)),.09,.12,tint=dk)
    for x in(690,785):b.bar('blk',W(x,230)+V((0,y,0)),W(x,312)+V((0,y,0)),.09,.12,tint=dk)
    for yy in(300,372):b.bar('blk',W(1008,yy)+V((0,y,0)),W(950,yy)+V((0,y,0)),.09,.12,tint=dk)
    for p in((400,560),(415,640)):b.bar('blk',W(*p)+V((0,y,0)),W(470,p[1]-15)+V((0,y,0)),.09,.12,tint=dk)
# steel base on the playa, with the posts that hold the lower truck up from inside
b.bx('stl',(0,0,.17),(2.9,2.2,.06),tint=(.35,.33,.31))
for x in(-1.4,1.4):b.bx('stl',(x,0,.17),(.12,2.2,.34),tint=(.28,.26,.25))
for y in(-1.05,1.05):b.bx('stl',(0,y,.17),(2.9,.12,.34),tint=(.28,.26,.25))
for y in(-.40,.40):
    b.bar('blk',(-.55,y,.3),W(560,860)+V((0,y,0)),.16,.16,tint=dk);b.bar('blk',(-1.1,y,.3),W(505,800)+V((0,y,0)),.14,.14,tint=dk);b.bar('blk',(.35,y,.3),W(650,930)+V((0,y,0)),.14,.14,tint=dk)
done(b,'big-rig-jig')
