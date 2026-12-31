# Big Rig Jig, Mike Ross 2007, as it stood on the playa: bare weathered tanks, no fenders over the rear wheels. Measured from photographs
from herolib import *
b=H();S=.0124
W=lambda px,py:V(((px-640)*S,0,(1045-py)*S))
DK=(1,1,1);WH=(1,1,1)
BL=(.008,.062,.235);LB=(.50,.74,.80);B3=(.010,.055,.25)
# ---- wheels
def tyre(c,ax,R=.52,w=.275):
    ax=V(ax).normalized();h=w/2;pr=[(-h*.62,.575),(-h*.84,.60),(-h*.98,.68),(-h*1.0,.78),(-h*.95,.88),(-h*.86,.955),(-h*.72,.988),(-h*.4,.998),(0,1),(h*.4,.998),(h*.72,.988),(h*.86,.955),(h*.95,.88),(h*1.0,.78),(h*.98,.68),(h*.84,.60),(h*.62,.575)]
    vv=[0,.05,.12,.19,.26,.315,.35,.42,.5,.58,.65,.685,.74,.81,.88,.95,1]
    if LOD==2:pr=pr[1::7]+[pr[-2]];vv=vv[1::7]+[vv[-2]]
    n=sg(48);u=ax.orthogonal().normalized();w_=ax.cross(u);k=len(pr);P=[];U=[];a0=random.random()
    for j in range(n+1):
        a=2*pi*(j/n+a0);r=u*math.cos(a)+w_*math.sin(a)
        for (x,q),v in zip(pr,vv):P.append(V(c)+ax*x+r*q*R);U.append((j/n*16*T_TY,v*T_TY))
    N=[]
    for j in range(n+1):
        a=2*pi*(j/n+a0);r=u*math.cos(a)+w_*math.sin(a)
        for i in range(k):
            d=V(pr[min(k-1,i+1)])-V(pr[max(0,i-1)]);d=V((d[0],d[1]*R));N.append((ax*-d[1]+r*d[0]).normalized())
    b.tint=(1,1,1);b.add('tyre',P,[(j*k+i,(j+1)*k+i,(j+1)*k+i+1,j*k+i+1) for j in range(n) for i in range(k-1)],U,True,N)
T_TY=1.
FLP={1:False,-1:True}
def rim(c,ax,R=.52,w=.275,front=False,inner=False):
    ax=V(ax).normalized();h=w/2;c=V(c);b.tint=(.36,.36,.38);u=ax.orthogonal().normalized();v=ax.cross(u);D=lambda a:u*math.cos(a)+v*math.sin(a)
    if front:
        b.lathe('frame',c,ax,[(-h*.6,R*.57),(h*.62,R*.585),(h*.74,R*.60),(h*.80,R*.585),(h*.70,R*.55),(h*.25,R*.525),(h*.05,R*.47),(h*.12,R*.40),(h*.42,R*.30),(h*.48,R*.24),(h*.48,0)],40)
        for i in range(10):a=2*pi*i/10;b.tint=(1,1,1);b.lathe('chrome',c+ax*h*.46+D(a)*R*.262,ax,[(0,.017),(.030,.017),(.040,.010),(.042,0)],6)
        for i in range(5):a=2*pi*(i+.5)/5;b.tint=(.05,.05,.05);b.lathe('flat',c+ax*h*.18+D(a)*R*.405,(ax+D(a)*-.45),[(.006,.036),(.008,.030),(.008,0)],10)
        b.tint=(1,1,1);b.lathe('chrome',c,ax,[(h*.45,R*.185),(h*.95,R*.180),(h*1.12,R*.150),(h*1.22,R*.09),(h*1.25,0)],24)
        return
    b.lathe('frame',c,ax,[(-h*.6,R*.57),(h*.62,R*.585),(h*.76,R*.60),(h*.80,R*.58),(h*.68,R*.555),(-h*.2,R*.53),(-h*.55,R*.47),(-h*.6,R*.36),(-h*.6,R*.25)]+([(-h*.6,.0)] if inner else [(-h*.3,R*.235),(h*.35,R*.205),(h*.42,R*.18),(h*.42,0)]),36)
    if inner:return
    for i in range(5):a=2*pi*i/5;b.tint=(.015,.015,.015);b.lathe('flat',c-ax*h*.52+D(a)*R*.42,ax-D(a)*.2,[(0,.046),(.004,.042),(.004,0)],10)
    for i in range(10):a=2*pi*i/10;b.tint=(1.6,1.5,1.4);b.bolt('frame',c-ax*h*.58+D(a)*R*.30,ax,.015,.026)
    b.tint=(1,1,1);b.lathe('chrome',c,ax,[(h*.40,R*.135),(h*.80,R*.130),(h*1.05,R*.085),(h*1.15,0)],22)
def dual(c,ax,s):  # two tyres on one hub, s: which way is out
    ax=V(ax)*s;tyre(V(c)-ax*.165,ax);tyre(V(c)+ax*.165,ax);rim(V(c)+ax*.165,ax);rim(V(c)-ax*.165,-ax,inner=True)
    b.tint=(.8,.75,.7);b.lathe('frame',V(c)-ax*.33,-ax,[(-.05,.21),(.06,.215),(.10,.20),(.10,.09),(.14,.08),(.14,0)],24)
# ---- axles
def springs(x,y,L=1.05,up=-.20,n=5):
    for k in range(n):
        l=L*(1-k*.16)/2;b.tint=(1,.95,.9);b.tube('frame',[(x+l*t,y,up+.10*t*t-.02*k) for t in lin(-1,1,6)],.012,4) if 0 else None
        pts=[(x+l*t,y,up+.10*t*t*(1-k*.16)**2-.016*k) for t in lin(-1,1,(8,3,1)[LOD])]
        for p,q in zip(pts,pts[1:]):b.bar('frame',p,q,.075,.013)
    for dx in(-.05,.05):b.rod('frame',(x+dx,y-.05,up-.12),(x+dx,y-.05,.09),.009,6);b.rod('frame',(x+dx,y+.05,up-.12),(x+dx,y+.05,.09),.009,6);b.bolt('frame',(x+dx,y-.05,.09),(0,0,1),.014,.02);b.bolt('frame',(x+dx,y+.05,.09),(0,0,1),.014,.02)
def bogie(c,x,z,drive,rails,tr=.62,ext=(1.35,1.35)):
    b.X=frame(c,x,z);b.tint=DK
    for x_ in(-tr,tr):
        if drive:  # driven axle: a banjo housing with the round gear case
            b.lathe('frame',(x_,-.66,0),(0,1,0),[(0,.075),(.30,.082),(.42,.13),(.50,.20),(.60,.225),(.72,.225),(.82,.20),(.90,.13),(1.02,.082),(1.32,.075)],18)
            b.lathe('frame',(x_,0,0),(0,0,1),[(-.02,.225),(.10,.215),(.17,.17),(.205,.09),(.21,0)],20)
            for i in range(10):a=2*pi*i/10;b.bolt('frame',(x_+math.cos(a)*.205,math.sin(a)*.205,.10),(0,0,1),.012,.014)
            b.lathe('frame',(x_-.10,.06,-.05),(-1,0,-.15),[(0,.16),(.10,.13),(.24,.085),(.30,.085),(.31,.05),(.36,.05),(.36,0)],14)
        else:
            b.tint=(1,1,1);b.rod('frame',(x_,-.70,0),(x_,.70,0),.066,16);b.tint=(4,3.9,3.7);b.bx('frame',(x_+.066,.18,.0),(.004,.16,.05))
        b.tint=DK
        for s in(-1,1):
            dual((x_,s*.94,0),(0,1,0),s)
            # brake chamber and its lever
            b.lathe('frame',(x_-.24,s*.36,.05),(1,0,0),[(0,0),(0,.075),(.05,.085),(.055,.092),(.075,.092),(.08,.085),(.13,.07),(.15,.02),(.22,.015),(.22,0)],14);b.rbar('frame',(x_-.03,s*.36,.05),(x_-.02,s*.42,-.06),.03,.05);b.rod('frame',(x_-.02,s*.42,-.06),(x_-.02,s*.60,-.06),.02,8)
            b.rbox('frame',(x_,s*.50,-.10),(.17,.11,.09));springs(x_,s*.50)
    for s in(-1,1):
        b.rbox('frame',(0,s*.50,-.22),(.20,.09,.22));b.rbar('frame',(-tr+.05,s*.50,-.05),(tr-.25,s*.50,-.20),.045,.06)
        b.lathe('frame',(0,s*.56,-.17),(0,s,0),[(0,.05),(.04,.05),(.05,.03),(.05,0)],12)
    for s in(-1,1):
        channel((-ext[0],s*.46,-.36),(ext[1],s*.46,-.36),s)
        for x_ in(-1.12,-.35,.35,1.12):
            for dz in(-.06,.06):b.bolt('frame',(x_,s*.505,-.36+dz),(0,s,0),.013,.012)
    for x_ in(-1.2,-.3,.3,1.2):b.rbox('frame',(x_,0,-.36),(.10,.88,.16))
    if rails:
        for s in(-1,1):b.tube('frame',[(-.9,s*.30,-.28),(-.3,s*.27,-.20),(.3,s*.31,-.24),(.9,s*.30,-.28)],.014,6)
    b.X=None
def channel(a,c,s,h=.25,w=.085,m='frame'):  # a steel channel, open side inwards
    a,c=V(a),V(c);y=V((0,1,0));d=(c-a).normalized();z=d.cross(y).normalized();z=z if z[2]>0 else -z
    b.rbar(m,a,c,.012,h,up=z,bev=.003)
    for q in(-1,1):b.rbar(m,a+z*q*(h/2-.006)-y*s*w/2,c+z*q*(h/2-.006)-y*s*w/2,w,.012,up=z,bev=.003)
# ---- tanks
R=.78
def tank(pts,end_red):
    p=[V((q[0],0,q[1])) for q in pts];n=sg(64);k=len(p);y=V((0,1,0));rings=[];b.tint=WH
    for i in range(k):
        a=(p[i]-p[i-1]).normalized() if i else None;c=(p[i+1]-p[i]).normalized() if i<k-1 else None;t=((a or c)+(c or a)).normalized();d=(c or a);u=y.cross(t).normalized();cs=max(.7,t.dot(d));rings.append((p[i],u,cs,t))
    RP=lambda r,j,rr=R:r[0]+(r[1]*math.cos(2*pi*j/n)/r[2]+y*math.sin(2*pi*j/n))*rr
    v0=0
    for i in range(k-1):
        r0,r1=rings[i],rings[i+1];d=(p[i+1]-p[i]).normalized();L=(p[i+1]-p[i]).length;u=y.cross(d).normalized();m=(1,1,1)[LOD]*max(1,int(L/(.16,.5,9)[LOD]));P=[];N=[];U=[];sh=.86+.24*((i*37)%7)/7;b.tint=(sh,sh*.985,sh*.96);ou=i*.37
        for q in range(m+1):
            for j in range(n+1):
                a=RP(r0,j).lerp(RP(r1,j),q/m);P.append(a);N.append(u*math.cos(2*pi*j/n)+y*math.sin(2*pi*j/n));U.append((j/n*2*pi*R+ou,v0+(a-p[i]).dot(d)))
        b.add('steel',P,[(q*(n+1)+j,q*(n+1)+j+1,(q+1)*(n+1)+j+1,(q+1)*(n+1)+j) for q in range(m) for j in range(n)],U,True,N);v0+=L
        # inside of the shell, where it can be seen
        if i==0:b.tint=(.35,.33,.30);b.add('steel',[RP(r0,j,R*.985) for j in range(n+1)]+[RP(r1,j,R*.985) for j in range(n+1)],[(j,n+1+j,n+2+j,j+1) for j in range(n)],None,True,[-(u*math.cos(2*pi*j/n)+y*math.sin(2*pi*j/n)) for _ in(0,1) for j in range(n+1)])
    # weld where two pieces meet
    for r in rings[1:-1]:b.tint=(.42,.36,.30);b.tube('steel',[RP(r,j,R+.001) for j in range(n)],.0085,5,closed=True)
    b.tint=(.5,.47,.43);b.tube('steel',[RP(rings[0],j,R*.993) for j in range(n)],.009,6,closed=True)
    def ring(i,f):  # rolled stiffening ring, a hat shape
        d=(p[i+1]-p[i]).normalized();o=p[i].lerp(p[i+1],f);b.tint=(.80,.77,.72);b.lathe('steel',o,d,[(-.062,R),(-.060,R+.006),(-.030,R+.008),(-.026,R+.052),(-.020,R+.058),(.020,R+.058),(.026,R+.052),(.030,R+.008),(.060,R+.006),(.062,R)],64,ref=y.cross(d).normalized());return o,d
    e=p[-1];d=(p[-1]-p[-2]).normalized();b.tint=(1.05,1.04,1.02);dp=[(0,R),(.02,R)]+[(.02+.33*math.sin(a),R*math.cos(a)**.8) for a in lin(.10,pi/2,(14,6,3)[LOD])];b.lathe('steel',e,d,dp,64,ref=y.cross(d).normalized(),sharp=60)
    b.tint=(.85,.82,.78);b.lathe('steel',e,d,[(-.05,R),(-.05,R+.045),(-.01,R+.05),(.0,R+.03),(.03,R+.03),(.04,R-.005)],64)
    return ring,e,d
def marker(p,n,al,red=True,L=.12,w=.045):  # oval truck light on its base
    p=V(p);n=V(n).normalized();al=V(al).normalized();s_=n.cross(al);b.tint=(.55,.55,.53)
    if LOD==2:return
    R3=Matrix((al,s_,n)).transposed();b.rbox('chrome',p+n*.008,(L*1.25,w*1.35,.016),R3,bev=.006);m='lred' if red else 'lamb';b.tint=(.62,.02,.012) if red else (.85,.26,.02);b.rbox(m,p+n*.028,(L,w,.030),R3,bev=.012)
# ---- the trucks
def truck(o,fwd,up,main,trim,dx,lower):
    """o: middle of the front axle. dx: how far the body sits forward of where the lower truck has it"""
    b.X=frame(o,fwd,up);X=lambda x:x+dx;paint='paint'
    ZB=.50;ZS=1.98;zr=2.17;XR=-2.22 if lower else -3.02;stripe=lambda z:1.150<z<1.235 or 1.270<z<1.355
    yw=lambda z:.985-.055*max(0,(z-1.45)/.53)**1.3
    for s in(-1,1):
        side=lambda x,z:(X(x),s*yw(z),z)
        # side of the cab: door, window opening, painted stripes
        slope=lambda z:-1.10-.27*(z-1.56)/.50 if z>1.56 else -1.10
        out=[(XR,ZB),(-1.22,ZB),(-1.10,ZB),(-1.10,1.56),(slope(ZS),ZS),(XR,ZS)]
        win=rpoly([(-1.92,1.60),(-1.24,1.56),(-1.42,1.955),(-1.92,1.955)],[.05,.05,.05,.06])
        ln=[((XR+.0005,z),(-1.1005,z)) for z in(1.150,1.235,1.270,1.355)]
        b.tint=main;b.panel(paint,side,out,[win],[(trim,lambda x,z:stripe(z)),(main,lambda x,z:True)],ln,.15,flip=s>0,two=.02,two_m='rubb',two_tint=(.9,.85,.8))
        def seam(L,r=.0075,off=.001,col=(.05,.05,.055),m='flat'):b.tint=col;b.tube(m,[V(side(*q))+V((0,s*off,0)) for q in L],r,5,closed=True)
        door=rpoly([(-1.985,.66),(-1.30,.66),(-1.145,.86),(-1.145,1.52),(-1.375,2.005 if 0 else 1.972),(-1.985,1.972)],[.09,.12,.10,.06,.05,.05]);seam(door)
        seam(win,.013,.0,(.02,.02,.02));b.tint=(.72,.72,.70);b.rod('chrome',side(-1.50,1.575),side(-1.53,1.955),.010,6)
        # quarter window: a real pane, the big one is wound down on the lower truck
        gl=rpoly([(-1.51,1.585),(-1.26,1.578),(-1.43,1.945),(-1.535,1.945)],.02) if lower else win
        b.tint=(.035,.055,.05);b.panel('glas',lambda x,z:(X(x),s*(yw(z)-.012),z),gl,flip=s>0,step=.3)
        h=V(side(-1.84,.93));b.tint=(.9,.9,.88);b.rbox('chrome',h,(.105,.022,.135),bev=.008);b.tint=(.08,.08,.08);b.rbox('flat',h+V((0,s*.011,.012)),(.07,.006,.07),bev=.002);b.tint=(1,1,1);b.rbox('chrome',h+V((0,s*.017,-.036)),(.075,.010,.028),bev=.004)
        for x in lin(XR+.06,-1.16,18 if lower else 30):b.tint=main;b.dome(paint,side(x,.545),(0,s,0),.0085)
        for z in lin(.60,1.92,20):
            for x in((-2.05,XR+.025) if lower else (-2.05,-2.12,XR+.03)):b.tint=trim if stripe(z) else main;b.dome(paint,side(x,z),(0,s,0),.0085)
        # roof: from the top of the door round the corner to the middle
        q=.17;yt=yw(ZS)
        def roof(x,t):
            if t<1:a=t*pi/2;y=yt-q+q*math.cos(a);z=ZS+q*math.sin(a)
            else:y=(yt-q)*(2-t);z=ZS+q+.045*(1-(2-t)**2)
            return(X(x),s*y,z-.05*max(0,(x+1.62)/.27)**2*.6)
        b.tint=trim;b.surf(paint,roof,lin(XR,-1.365,(12,5,1)[LOD]),lin(0,1,(8,3,1)[LOD])+lin(1.2,2,(5,2,1)[LOD]),c=(X(-2),0,1))
        b.tint=trim
        for x in lin(XR+.05,-1.45,(16 if lower else 26)):b.dome(paint,V(roof(x,.12))+V((0,s*.001,0)),(0,s,.2),.008)
        # windscreen, two panes that meet in a slight point
        A=lambda u,v:(X(-1.075-.285*v+.045*(1-u)+.0),s*(.04+u*(.885-.03*v)),1.60+.40*v)
        fr=rrect(.02,.0,.985,1,.10);b.tint=(.030,.050,.046);b.panel('glas',lambda u,v:A(u,v),fr,flip=s<0,step=.5);b.tint=(.02,.02,.02);b.tube('flat',[V(A(*q))+V((.004,0,.003)) for q in fr],.014,6,closed=True)
        b.tint=main;b.panel(paint,lambda u,v:V(A(u,v))-V((.012,0,.008)),[(-.045,-.16),(1.06,-.16),(1.06,1.10),(-.045,1.10)],[fr],step=.25,flip=s<0)
        a0=V(A(.42,-.05))+V((.02,0,.01));a1=V(A(.60,.62))+V((.022,0,.012));b.tint=(.25,.25,.25);b.rod('flat',a0,a1,.007,5);b.tint=(.03,.03,.03);b.bar('flat',V(A(.36,.35))+V((.018,0,.01)),V(A(.72,.80))+V((.018,0,.01)),.012,.016);b.tint=(.3,.3,.3);b.lathe('flat',a0,(1,0,.6),[(0,.028),(.03,.024),(.035,0)],10)
        # cowl and hood: wide at the cab, narrow at the grille
        def hw(x):t=max(0,min(1,(x+1.10)/1.72));return .985-.405*(t**.72)
        def zt(x):t=max(0,min(1,(x+1.10)/1.72));return 1.565-.13*t
        GX=.62
        def zb(x):
            if x<-.98:return .50-.40*max(0,(x+1.10)/.12)
            if x<-.70:return .10+.16*(x+.98)/.28
            return min(.62,.26+1.2*(x+.70)) if x<-.35 else max(.36,.62-.3*(x+.35))
        r=.085;fh=lambda x,z:(X(x),s*hw(x),z)
        ot=[(x,zb(x)) for x in lin(-1.0995,-.98,3)+lin(-.95,GX,16)]+[(x,zt(x)-r) for x in lin(GX,-1.0995,12)]
        b.tint=main;b.panel(paint,fh,ot,[],[(trim,lambda x,z:stripe(z)),(main,lambda x,z:True)],[((-1.099,z),(GX-.0005,z)) for z in(1.150,1.235,1.270,1.355)],.13,flip=s>0,two=.012,two_m='frame',two_tint=(1.5,.9,.6))
        def top(x,t):
            w,z=hw(x),zt(x)
            if t<1:a=t*pi/2;return(X(x),s*(w-r+r*math.cos(a)),z-r+r*math.sin(a))
            return(X(x),s*(w-r)*(2-t),z+.02*(1-(2-t)**2))
        b.tint=main;b.surf(paint,top,lin(-1.0995,GX,(14,6,2)[LOD]),lin(0,1,(6,2,1)[LOD])+lin(1.15,2,(6,2,1)[LOD]),c=(X(-.3),0,.6))
        hs=[(-.70,z) for z in lin(.30,zt(-.70)-r,8)];b.tint=(.03,.035,.05);b.tube('flat',[V(fh(*q))+V((0,s*.001,0)) for q in hs]+[V(top(-.70,t))+V((0,0,.001)) for t in lin(0,2,12)],.005,4)
        for z in lin(.16,.46,7):b.tint=main;b.dome(paint,fh(-1.06,z),(0,s,0),.010)
        for x in lin(-1.05,-.76,9):b.dome(paint,fh(x,.62-.05*(x+1.05)),(.2,s,0),.010)
        for q in((-1.02,.13),(-.80,.24)):b.dome(paint,fh(*q),(0,s,0),.012)
        b.tint=(.10,.08,.07);b.rbar('flat',V(fh(-.86,1.31))+V((0,s*.012,0)),V(fh(-.60,1.36))+V((0,s*.03,0)),.02,.035) # rubber hood latch
        # the name on the hood
        x0,x1=-.12,.34;xm=(x0+x1)/2;d=V(fh(x1,1))-V(fh(x0,1));d.normalize();zz=V((0,0,1));nn=V((-d.y*s,d.x*s,0))*1;nn=V((abs(d.y),s*abs(d.x),0)).normalized();c=V(fh(xm,1.252))+nn*.004
        b.tint=(.02,.02,.022);b.rbox('flat',c+nn*.003,(.50,.010,.125),Matrix((d,nn if s>0 else -nn,zz)).transposed() if 0 else Matrix((d,zz.cross(d),zz)).transposed(),bev=.004)
        rd=-d if s>0 else d;b.text('flat','BIG RIG JIG',c+nn*.009,rd,zz,.112,.012,(.72,.70,.60),ex=.0065,sx=.70)
        # air cleaner with its row of amber lights
        ax=-.56 if lower else -.66;p=V((X(ax),s*(hw(ax)+.155),.78));b.tint=(1,1,1);b.lathe('chrome',p,(0,0,1),[(0,0),(0,.07),(.015,.118),(.05,.125),(.06,.132),(.075,.132),(.085,.125),(.56,.125),(.57,.132),(.585,.132),(.595,.125),(.63,.118),(.645,.075),(.69,.075)]+([(.69,.13),(.70,.138),(.74,.138),(.75,.13),(.755,.09),(.80,.085),(.81,0)] if lower else [(.70,.10),(.74,.10),(.75,0)]),28)
        b.tint=(.75,.75,.73)
        for z in(.16,.50):b.lathe('chrome',p+V((0,0,z)),(0,0,1),[(-.018,.126),(-.018,.131),(.018,.131),(.018,.126)],28);b.rbar('frame',p+V((0,-s*.12,z)),p+V((0,-s*.20,z)),.05,.04)
        q_=V((.25,s*.97,0)).normalized();b.tint=(.02,.02,.02);b.rbox('flat',p+q_*.130+V((0,0,.33)),(.045,.018,.34),Matrix((V((q_.y,-q_.x,0)),q_,zz)).transposed(),bev=.004)
        for i in range(8):b.tint=(.85,.26,.02);b.rbox('lamb',p+q_*.143+V((0,0,.19+.04*i)),(.030,.014,.032),Matrix((V((q_.y,-q_.x,0)),q_,zz)).transposed(),bev=.005)
        # exhaust behind the cab: pressed guard, straps, curved tip
        ex=V((X(-2.335 if lower else -2.40),s*(1.06 if lower else 1.115),0));b.tint=(1,.98,.95);n=sg(36);P=[];N=[];U=[];F=[]
        for zi in lin(.80,2.05,(12,4,1)[LOD]):
            for j in range(n+1):a=2*pi*j/n;d_=V((math.cos(a),math.sin(a),0));P.append(ex+d_*.128+V((0,0,zi)));N.append(d_);U.append((j/n*.80,zi*1.0))
        rows=len(P)//(n+1);b.add('shield',P,[(q*(n+1)+j,q*(n+1)+j+1,(q+1)*(n+1)+j+1,(q+1)*(n+1)+j) for q in range(rows-1) for j in range(n)],U,True,N)
        b.tint=(.85,.84,.82);b.lathe('chrome',ex+V((0,0,.80)),(0,0,-1),[(0,.131),(.02,.131),(.03,.115),(.03,.075),(.10,.07),(.13,.07),(.13,.05)],28);b.lathe('chrome',ex+V((0,0,2.05)),(0,0,1),[(-.02,.131),(.01,.131),(.02,.115),(.02,.07)],28)
        b.tube('chrome',[ex+V(q) for q in((0,0,.60),(0,0,.48),(.05,-s*.06,.36),(.14,-s*.16,.30))],.062,16)
        bk=-1 if 1 else 1;tp=[ex+V((0,0,2.02)),ex+V((0,0,2.20)),ex+V((bk*.015,0,2.30)),ex+V((bk*.055,0,2.40)),ex+V((bk*.12,0,2.49)),ex+V((bk*.19,0,2.56))];cp=[V(q) for q in cat([tuple(q) for q in tp],(4,2,1)[LOD])];b.tint=(1,1,1);b.tube('chrome',cp,.066,20,cap=False);b.tint=(.05,.045,.04);b.tube('flat',[cp[-1],cp[-2],cp[-3]],.060,16,cap=False);b.lathe('flat',cp[-2],cp[-1]-cp[-2],[(0,.06),(0.001,0)],16)
        for z in(.92,1.42,1.92):b.tint=(.6,.6,.58);b.rbar('frame',ex+V((0,-s*.12,z)),ex+V((.02,-s*.24,z)),.05,.03);b.lathe('chrome',ex+V((0,0,z)),(0,0,1),[(-.014,.129),(-.014,.134),(.014,.134),(.014,.129)],28)
        g=ex+V((.17,s*.06,0));b.tint=(.95,.95,.93);b.tube('chrome',[g+V((-.05,-s*.03,1.02)),g+V((0,0,1.05)),g+V((0,0,1.78)),g+V((-.05,-s*.03,1.81))],.013,8)
        # mirrors on their tube arms
        m0=V((X(-.98),s*1.36,1.80));b.tint=(.9,.9,.88);b.rbox('chrome',m0,(.055,.20,.44),Matrix.Rotation(s*.35,3,'Z'),bev=.012);b.tint=(.55,.60,.65);b.rbox('mirr',m0+Matrix.Rotation(s*.35,3,'Z')@V((-.029,0,0)),(.004,.175,.41),Matrix.Rotation(s*.35,3,'Z'),bev=.001)
        b.tint=(.9,.9,.88)
        for a,c_ in(((-1.13,.985,1.50),(-.98,1.36,1.56)),((-1.30,.95,1.93),(-.98,1.36,2.04)),((-1.13,.985,1.30),(-.98,1.36,1.56)),((-1.16,.985,1.52),(-.98,1.36,2.04))):b.rod('chrome',(X(a[0]),s*a[1],a[2]),(X(c_[0]),s*c_[1],c_[2]),.0085,6)
        mv=V((X(-.97),s*1.36,2.13 if not lower else 1.46));b.lathe('chrome',mv+V((.03,0,0)),(-1,s*.25,0),[(0,0),(.012,.06),(.03,.085),(.04,.088),(.046,.08)],18);b.tint=(.55,.60,.65);b.lathe('mirr',mv+V((-.013,0,0)),(-1,s*.25,0),[(0,.08),(.012,.05),(.016,0)],16);b.tint=(.9,.9,.88);b.rod('chrome',(X(-.98),s*1.36,2.02 if not lower else 1.58),mv,.008,6)
        # fuel tank
        L,rr,xc=(1.52,.335,-2.12) if lower else (1.34,.36,-2.0);zc=.12 if lower else .22;yc=s*.88
        T0=V((X(xc)-L/2,yc,zc));b.tint=(.98,.95,.90);b.lathe('steel',T0,(1,0,0),[(0,0),(-.012,rr*.55),(0,rr*.86),(.02,rr*.955),(.055,rr),(.10,rr)]+[(q,rr) for q in lin(.22,L-.22,(6,2,1)[LOD])]+[(L-.10,rr),(L-.055,rr),(L-.02,rr*.955),(L,rr*.86),(L+.012,rr*.55),(L,0)],40)
        for q in((.22,L-.24) if lower else (L*.5,)):
            b.tint=(1.1,1.08,1.02) if lower else (.35,.33,.31);b.lathe('steel',T0+V((q,0,0)),(1,0,0),[(-.045,rr),(-.045,rr+.007),(.045,rr+.007),(.045,rr)],40);b.tint=DK;b.rbar('frame',T0+V((q,-s*(rr-.05),.12)),T0+V((q,-s*.46,.18)),.08,.16);b.rbar('frame',T0+V((q,-s*(rr-.05),-.12)),T0+V((q,-s*.46,-.02)),.08,.10);b.tint=(.8,.8,.8);b.rbox('frame',T0+V((q,s*(rr*.68),-rr*.76)),(.10,.05,.05))
        b.tint=(.9,.9,.88);b.lathe('chrome',T0+V((L*.72,s*rr*.34,rr*.92)),(0,s*.36,.93),[(0,.05),(.05,.05),(.055,.062),(.085,.062),(.09,.05),(.09,0)],16)
        # front fender: the arch over the wheel, then a sheet that runs forward to the hood
        fr_=.665;y0,y1=.70,1.165;a0,a1=(math.radians(-14 if lower else 4),math.radians(163));b.tint=trim
        def arch(a,t):  # t 0..1 across the top, 1..2 the rolled lip
            rr=fr_+.018*math.sin(pi*min(1,t))
            if t<=1:return(math.cos(a)*rr,s*(y0+(y1-.05-y0)*t),math.sin(a)*rr+.02)
            q=(t-1)*pi/2;return(math.cos(a)*(fr_-.05+.05*math.cos(q)),s*(y1-.05+.05*math.sin(q)),math.sin(a)*(fr_-.05+.05*math.cos(q))+.02)
        b.surf(paint,arch,lin(a0,a1,(30,10,4)[LOD]),lin(0,1,(4,2,1)[LOD])+lin(1.2,2,(5,2,1)[LOD]),c=(0,s*.9,0));b.tint=(.55,.33,.20);b.surf('frame',lambda a,t:V(arch(a,t))*1-V((math.cos(a),0,math.sin(a)))*.012,lin(a0,a1,(24,8,3)[LOD]),lin(0,.95,2),c=(0,s*.9,3) if 0 else None,flip=FLP[s])
        b.tint=trim;fx=.62 if lower else 1.30-.0
        J=lambda t:V((X(-.55)+(X(GX)-X(-.55))*t,s*(hw(-.55+(GX+.55)*t)-.004),.70-.36*t if lower else .80-.42*t))
        def sheet(t,u):  # from the arch to the side of the hood
            a=math.radians(112)*(1-t)+a0*t;p=V((math.cos(a)*(fr_+.018),s*y0,math.sin(a)*(fr_+.018)+.02));fw=V((max(0,t-.25)*(.10 if lower else .75),0,-max(0,t-.4)*(.02 if lower else .22)));p=p+fw;j=J(t*.98);v=p.lerp(j,u);v.z+=.05*math.sin(pi*u)*(1-t);return v
        b.surf(paint,sheet,lin(0,1,(14,6,2)[LOD]),lin(0,1,(6,2,1)[LOD]),c=(X(-.3),0,-.4),two=.008)
        def cheek(t,u):  # front of the fender outside the arch
            a=math.radians(52)*(1-t)+a0*t;pi_=V((math.cos(a)*(fr_+.018),0,math.sin(a)*(fr_+.018)+.02))+V((max(0,(math.radians(112)-a)/(math.radians(112)-a0)-.25)*(.10 if lower else .75),0,-max(0,(math.radians(112)-a)/(math.radians(112)-a0)-.4)*(.02 if lower else .22)));po=V((math.cos(a)*fr_,s*(y1-.02),math.sin(a)*fr_+.02));pi_.y=s*y0;k=math.sin(u*pi/2);q=V((pi_.x+(po.x-pi_.x)*(1-math.cos(u*pi/2)),pi_.y+(po.y-pi_.y)*k,pi_.z+(po.z-pi_.z)*(1-math.cos(u*pi/2))));return q
        b.surf(paint,cheek,lin(0,1,(12,5,2)[LOD]),lin(0,1,(8,3,1)[LOD]),c=(0,s*.8,-.2),two=.008)
        # lamps: two square ones in a bright case
        hc=V((.66,s*.86,.30)) if lower else V((1.0,s*.86,.52));b.tint=(.85,.85,.83);b.rbox('chrome',hc,(.22,.42,.20),bev=.02);b.tint=(.03,.03,.03);b.rbox('flat',hc+V((.106,0,0)),(.012,.385,.165),bev=.003)
        for q in(-.095,.095):b.tint=(.85,.86,.84);b.rbox('lhed',hc+V((.112,q,0)),(.016,.165,.135),bev=.012)
        marker((.30,s*1.02,.70) if lower else (.50,s*1.0,.60),(.4,s*.3,.8),(1,0,-.4),True,.09,.04);marker(V(fh(GX-.10,.98 if not lower else .55))+V((0,s*.002,0)),(.15,s,0),(1,0,0),True,.075,.035)
        # step rails, small lights and rail at the rear of the upper cab
        if not lower:
            for z in(.70,.88):marker(side(-2.90,z),(0,s,0),(0,0,1),False,.12,.05)
            b.tint=(.95,.95,.93);b.rod('chrome',(X(-2.96),s*1.035,.92),(X(-2.96),s*1.0,2.06),.013,8)
            for z in(.94,1.50,2.04):b.lathe('chrome',(X(-2.96),s*.97,z),(0,s,0),[(0,.026),(.02,.026),(.03,.016),(.07,.016)],10)
    # grille: a bright frame, thin level bars, the name in its corner
    GX=.62;w=.58;z0,z1=.36,1.435;gx=X(GX);b.tint=(.98,.97,.94);o_=rrect(-w,z0,w,z1,[.03,.10,.10,.03]);i_=rrect(-w+.055,z0+.05,w-.055,z1-.065,[.02,.05,.05,.02])
    b.panel('chrome',lambda y,z:(gx+.075,y,z),o_,[i_],step=.2);k=len(o_);b.surf('chrome',lambda u,v:V((gx+v*.075,)+tuple(V(o_[int(u)%k]).lerp(V(o_[(int(u)+1)%k]),u-int(u)))),range(k+1),(0,1),c=(gx,0,.9))
    k2=len(i_);b.surf('chrome',lambda u,v:V((gx+v*.075,)+tuple(V(i_[int(u)%k2]).lerp(V(i_[(int(u)+1)%k2]),u-int(u)))),range(k2+1),(0,1),flip=True)
    b.tint=(.012,.012,.012);b.bx('flat',(gx+.005,0,(z0+z1)/2),(.01,2*w-.08,z1-z0-.06))
    if LOD<2:
        nb=30 if LOD==0 else 12
        for i in range(nb):z=z0+.075+(z1-z0-.18)*i/(nb-1);b.tint=(.92,.90,.85);b.rbox('chrome',(gx+.046,0,z),(.040,2*w-.112,.0085 if LOD==0 else .02),Matrix.Rotation(.45,3,'Y'),bev=.002)
        for y in(-.26,0,.26):b.tint=(.5,.5,.48);b.rbox('chrome',(gx+.028,y,(z0+z1)/2),(.008,.014,z1-z0-.14),bev=.002)
    b.tint=(.02,.02,.02);b.rbox('flat',(gx+.074,.34,z1-.112),(.012,.29,.07),bev=.003);b.text('flat','BIG RIG JIG',(gx+.081,.34,z1-.112),(0,1,0),(0,0,1),.066,.008,(.70,.68,.60),ex=.004,sx=.68)
    # sun visor of folded sheet
    for s in(-1,1):
        def vis(u,v):x=-1.385+.36*v+.03*(1-u);return(X(x),s*u*1.0,2.150-.215*v-.045*u*u-.10*max(0,u-.86)/.14*v)
        b.tint=(.93,.92,.88) if not lower else (.80,.79,.76);b.surf('steel',vis,lin(0,1,(10,4,1)[LOD]),lin(0,1,(4,2,1)[LOD]),c=(X(-1.4),0,1.5),two=.006)
    # lights and horns on the roof
    for i in range(5):
        p=V((X(-1.60),-.52+.26*i,2.185));b.tint=(.9,.9,.88);b.lathe('chrome',p,(1,0,.05),[(-.10,0),(-.08,.03),(0,.042),(.05,.044),(.055,.038)],14);b.tint=(.85,.26,.02);b.lathe('lamb',p+V((.05,0,0)),(1,0,.05),[(0,.038),(.012,.030),(.018,0)],14)
    for s in(-1,1):p=V((X(-2.05),s*.70,2.23));b.tint=(.95,.95,.93);b.lathe('chrome',p,(1,0,0),[(-.05,0),(-.05,.035),(.0,.035),(.03,.018),(.35,.026),(.45,.042),(.50,.075),(.495,.07),(.42,.03),(.42,0)],18);b.rod('chrome',p+V((.05,0,0)),p+V((.05,0,-.08)),.012,6);b.rod('chrome',p+V((.35,0,0)),p+V((.35,0,-.08)),.012,6)
    # walls behind and below, dark and dusty inside
    b.tint=(.35,.33,.31);yb=.965
    b.tint=main if lower else (.9,.86,.8)
    def wall(x,face,m,t,zt_=2.17,hw_=.95,zb_=.50):b.tint=t;b.panel(m,lambda y,z:(X(x),y,z),rrect(-hw_,zb_,hw_,zt_,[.02,.17,.17,.02]),step=.25,flip=face<0)
    wall(XR,-1,'paint' if lower else 'steel',tuple(q*.6 for q in main) if lower else (.55,.52,.48),2.16,.97);wall(XR+.03,1,'rubb',(1,.95,.9),2.12)
    b.tint=(.9,.85,.8);b.bx('rubb',(X((XR-1.1)/2),0,ZB+.02),(-1.1-XR,1.94,.03));b.bx('frame',(X(-1.09),0,1.0),(.02,1.9,1.05),tint=(1.5,1.0,.7))
    if lower:  # the separate sleeper box
        a,c=-3.40,-2.47;zs=2.05;q=.15;yo=1.0
        for s in(-1,1):
            sd=lambda x,z:(x,s*yo,z);hatch=rrect(-3.24,.60,-2.72,1.05,.07)
            b.tint=main;b.panel(paint,sd,rrect(a+.05,.46,c-.05,zs-q,.0001),[],[(trim,lambda x,z:stripe(z)),(main,lambda x,z:True)],[((a+.0505,z),(c-.0505,z)) for z in(1.150,1.235,1.270,1.355)],.15,flip=s>0)
            for e_,sn in((a,-1),(c,1)):  # rounded upright edges
                for (lo,hi) in((.46,1.150),(1.150,1.235),(1.235,1.270),(1.270,1.355),(1.355,zs-q)):b.tint=trim if stripe((lo+hi)/2) else main;b.surf(paint,lambda t,z:(e_-sn*.05+sn*.05*math.sin(t),s*(yo-.05+.05*math.cos(t)),z),lin(0,pi/2,(5,2,1)[LOD]),lin(lo,hi,max(1,int((hi-lo)/.2))),c=(-2.93,0,1.2))
            def rf(x,t):
                if t<1:g=t*pi/2;return(x,s*(yo-q+q*math.cos(g)),zs-q+q*math.sin(g))
                return(x,s*(yo-q)*(2-t),zs+.035*(1-(2-t)**2))
            b.tint=trim;b.surf(paint,rf,lin(a+.0,c-.0,(8,3,1)[LOD]),lin(0,1,(8,3,1)[LOD])+lin(1.2,2,(4,2,1)[LOD]),c=(-3,0,1))
            b.tint=(.05,.05,.055);b.tube('flat',[V(sd(*p))+V((0,s*.001,0)) for p in hatch],.0085,5,closed=True);b.tint=(.8,.8,.78);b.rbox('chrome',(-2.99,s*(yo+.006),.90),(.028,.014,.12),Matrix.Rotation(.5,3,'Y'),bev=.004)
            b.tint=(.85,.85,.82);b.rbox('chrome',(-3.0,s*(yo+.004),1.74),(.105,.014,.20),bev=.012);b.tint=(.55,.55,.53);b.rbox('chrome',(-3.0,s*(yo+.012),1.74),(.075,.004,.165),bev=.002)
            for z in lin(.52,1.86,18):
                for x in(a+.075,c-.075):b.tint=trim if stripe(z) else main;b.dome(paint,sd(x,z),(0,s,0),.0085)
            for x in lin(a+.10,c-.10,12):
                for z in(.50,1.885):b.tint=main;b.dome(paint,sd(x,z),(0,s,0),.0085)
            marker((a-.002,s*.82,1.86),(-1,0,0),(0,1,0),True,.12,.05);marker((a-.002,s*.82,1.45),(-1,0,0),(0,1,0),True,.10,.045)
        for x,f_ in((a,-1),(c,1)):b.tint=tuple(q*.8 for q in main);b.panel(paint,lambda y,z:(x,y,z),rrect(-yo+.05,.46,yo-.05,zs+.02,[.001,.12,.12,.001]),step=.25,flip=f_<0)
        b.tint=(.8,.75,.7);b.bx('frame',((a+c)/2,0,.45),(c-a,1.94,.03))
    # frame rails, cross pieces, front axle on its springs
    b.tint=DK;xe=-4.05 if lower else -3.05
    for s in(-1,1):
        channel((xe,s*.42,.30),(X(GX)-.05,s*.42,.30),s)
        for x in lin(xe+.2,-.7,12):b.bolt('frame',(x,s*.428,.36),(0,s,0),.013,.012);b.bolt('frame',(x+.05,s*.428,.24),(0,s,0),.013,.012)
        for k in range(5):
            l=.62*(1-k*.17);pts=[(l*t,s*.42,.055+.08*t*t*(1-k*.17)**2-.014*k+.03) for t in lin(-1,1,(8,3,1)[LOD])]
            for p,q in zip(pts,pts[1:]):b.tint=(1.6,1.1,.8);b.bar('frame',p,q,.075,.012)
        tyre((0,s*1.0,0),(0,s,0));rim((0,s*1.0,0),(0,s,0),front=True);b.tint=(1.3,1,.8);b.lathe('frame',(0,s*.88,0),(0,-s,0),[(-.05,.20),(.05,.205),(.08,.19),(.08,.07),(.16,.06),(.16,0)],20);b.rbar('frame',(-.02,s*.80,-.02),(-.20,s*.74,-.03),.04,.05)
    b.tint=(1.5,1.05,.75);ax_=[(0,-.80,0),(0,-.55,-.05),(0,-.40,-.07),(0,.40,-.07),(0,.55,-.05),(0,.80,0)]
    for p,q in zip(ax_,ax_[1:]):b.bar('frame',p,q,.075,.10)
    b.rod('frame',(-.20,-.74,-.03),(-.20,.74,-.03),.02,8)
    for x in(-.75,-1.7,-2.6,-3.4)+((-3.95,) if lower else ()):b.rbox('frame',(x,0,.30),(.10,.80,.20),tint=DK)
    b.tint=(1.3,1.2,1.1)
    if not lower:  # bumper: a deep worn plate with swept ends, tow holes and marker lights
        x=X(GX)+.115;pr=[(-1.16,-.24),(-.92,-.03),(-.60,.0),(.60,.0),(.92,-.03),(1.16,-.24)];z0,z1=-.13,.27
        fb=lambda y,z:(x+np.interp(y,[q[0] for q in pr],[q[1] for q in pr]),y,z);b.tint=(.86,.84,.80);ho=[rrect(s_*.36-.10,.02,s_*.36+.10,.12,.02) for s_ in(-1,1)]
        b.panel('steel',fb,rrect(-1.16,z0,1.16,z1,.03),ho,step=.16,two=.02,lines=[((y_,z0+.0005),(y_,z1-.0005)) for y_ in(-.92,-.60,.60,.92)]);b.tint=(.7,.68,.64);b.surf('steel',lambda u,v:V(fb(u,z1))+V((-v*.09,0,0)),lin(-1.16,1.16,12),(0,1),c=(x,0,z0));b.surf('steel',lambda u,v:V(fb(u,z0))+V((-v*.12,0,0)),lin(-1.16,1.16,12),(0,1),c=(x,0,z1))
        for y_ in(-.80,-.68,.68,.80):
            for z in(.02,.16):b.tint=(.5,.48,.45);b.dome('steel',fb(y_,z),(1,0,0),.018)
        for s in(-1,1):
            marker(V(fb(s*.30,z0+.03)),(1,0,0),(0,1,0),False,.14,.03)
            for i in range(4):marker(V(fb(s*(.99+.045*i),z0+.03)),(.7,s*.7,0),(-.7,s*.7,0),False,.035,.03)
        for s in(-1,1):b.tint=DK;b.rbar('frame',(X(GX)-.1,s*.42,.22),(x-.02,s*.42,.10),.08,.16)
    b.X=None
f1=V((.643,0,-.766));u1=V((.766,0,.643));f2=V((-.588,0,-.809));u2=V((-.809,0,.588))
o1=W(628,968);o2=W(897,600)
truck(o1,f1,u1,BL,LB,0,True);truck(o2,f2,u2,LB,B3,.70,False)
q=lambda l:[(W(*p).x,W(*p).z) for p in l]
ring,e1,d1=tank(q([(520,668),(501,586),(507,500),(549,420),(618,368),(700,350),(829,349)]),0)
for i,f in((0,.52),(1,.5),(2,.52),(3,.5),(4,.52),(5,.30),(5,.80)):ring(i,f)
y=V((0,1,0))
L=lambda px,py,a,r=R:(W(px,py),a)
def on(px,py,d,a,red):  # a light on a tank: a is the angle round it, 90 faces the visitor
    d=V((d[0],0,d[1])).normalized();u=y.cross(d).normalized();n=u*math.cos(a)-y*math.sin(a);p=W(px,py);marker(p+n*R,n,d,red)
for s in(1,-1):
    a=1.25
    on(512,636,(0,1),s*1.9,False);on(585,392,(.8,.6),s*(pi-a),False);on(815,349,(1,0),s*(pi-1.0),True)
ring2,e2,d2=tank(q([(912,392),(926,325),(908,262),(853,209),(780,191),(628,192)]),1)
for i,f in((0,.45),(1,.5),(2,.55),(3,.5),(4,.18),(4,.62)):ring2(i,f)
for s in(1,-1):on(905,378,(.2,1),s*1.3,False);on(880,234,(-.7,.7),s*1.15,False);on(645,192,(-1,0),s*1.0,True)
# the plate with three red lamps on the round end
c=e2+d2*.30+V((0,0,-.34));b.tint=(.85,.84,.80);b.rbox('steel',c+d2*.02,(.10,.40,.15),bev=.01)
for y_ in(-.12,0,.12):b.tint=(.62,.02,.012);b.lathe('lred',c+d2*.072+V((0,y_,0)),d2,[(0,.040),(.014,.034),(.020,0)],16)
# outlets with bolted flanges under both tanks
for (e,d,sg_) in((e2,d2,1),(e1,d1,1)):
    for k,(t,y_) in enumerate(((.16,-.18),(.30,.10),(.48,-.10),(.62,.22))):
        p=e-d*t+V((0,y_,-math.sqrt(R*R-y_*y_)));b.tint=(.8,.77,.72);b.lathe('steel',p+V((0,0,.02)),(0,0,-1),[(0,.045),(.09,.045),(.09,.085),(.115,.085),(.115,.05),(.14,.045),(.145,0)] if k!=1 else [(0,.075),(.07,.075),(.07,.125),(.10,.125),(.10,.03),(.13,.03),(.13,0)],18)
        for i in range(6):a=i*pi/3;b.bolt('frame',p+V((math.cos(a)*(.066 if k!=1 else .10),math.sin(a)*(.066 if k!=1 else .10),-.095)),(0,0,-1),.009,.012)
p=W(800,349)+V((0,.1,R));b.tint=(.5,.48,.45);b.lathe('frame',p,(0,0,1),[(0,.10),(.05,.10),(.05,.14),(.08,.14),(.08,.10),(.12,.10),(.12,0)],18)  # lid on top of the lower tank
# ---- axles: two sets carry the trailers' own wheels, two belong to the trucks
top=W(720,63);mid=W(739,268)
bogie(top,(1,0,0),(0,0,1),0,1);bogie(mid,(1,0,0),(0,0,-1),0,1)
f3=V((-.24,0,.971));g3=V((-.971,0,-.24));B3c=W(350,582);bogie(B3c,f3,g3,1,1,ext=(1.15,1.65))
f4=V((.03,0,1));g4=V((1,0,-.03));B4c=W(1050,296);bogie(B4c,f4,g4,1,1,ext=(1.15,1.55))
b.tint=DK
for s in(-1,1):
    yv=V((0,s*.46,0));lo=lambda o,f,u,x,z:o+f*x+u*z
    a=lo(o1,f1,u1,-4.0,.30)+yv;channel(a,B3c-g3*.36-f3*1.10+yv,s);b.rbox('frame',a,(.35,.02,.34),Matrix.Rotation(.9,3,'Y'))
    a=lo(o2,f2,u2,-3.0,.30)+yv;channel(a,B4c-g4*.36-f4*1.10+yv,s);b.rbox('frame',a,(.35,.02,.34),Matrix.Rotation(-.9,3,'Y'))
    # posts and struts between axles and tanks
    zt=W(0,191).z+R
    for px in(655,785):x=W(px,0).x;b.rbar('frame',(x,s*.42,zt-.12),(x,s*.42,top.z-.40),.085,.085);b.rbox('frame',(x,s*.42,zt-.06),(.20,.16,.03));b.rbar('frame',(x,s*.44,zt-.05),(x+(.42 if px<700 else -.42),s*.44,top.z-.44),.05,.05)
    zl=W(0,349).z+R
    for px in(690,790):x=W(px,0).x;b.rod('frame',(x,s*.36,zl-.16),(x,s*.36,mid.z+.42),.048,12);b.lathe('frame',(x,s*.36,zl-.13),(0,0,1),[(0,.09),(.03,.09),(.03,.05)],12)
    zu=W(0,191).z-R
    for px in(670,800):x=W(px,0).x;b.rbar('frame',(x,s*.46,zu+.14),(x,s*.46,mid.z+.30),.07,.07)
    for t in(-.65,.55):
        p=B3c-g3*.36+f3*t+yv;b.rbar('frame',p,p-g3*.62-yv*.35,.09,.12);p=B4c-g4*.36+f4*t+yv;b.rbar('frame',p,p-g4*.60-yv*.35,.09,.12)
    p=lo(o1,f1,u1,-3.62,.42)+yv*.8;b.rbar('frame',p,W(515,640)+V((-.45,s*.38,0)),.09,.09);b.rbar('frame',lo(o1,f1,u1,-3.0,.40)+yv*.8,W(535,650)+V((.25,s*.40,0)),.09,.09);b.rbar('frame',lo(o1,f1,u1,-3.95,.42)+yv*.7,W(505,600)+V((-.62,s*.30,0)),.05,.05)
# ---- the base on the playa: wide flange beams, posts up into the lower truck
H0=.44
def ibeam(a,c,h=H0,w=.30):
    a,c=V(a),V(c);d=(c-a);L=d.length;d.normalize();n=V((-d.y,d.x,0));t=(.95+.2*random.random());b.tint=(t,t*.97,t*.94);b.rbar('iron',a+V((0,0,h/2)),c+V((0,0,h/2)),.016,h-.03,bev=.002)
    for z in(.012,h-.012):b.rbar('iron',a+V((0,0,z)),c+V((0,0,z)),w,.024,bev=.004)
    for k in lin(.12,L-.12,max(1,int(L/.9))):
        p=a+d*k
        for s in(-1,1):b.rbox('iron',p+n*s*w*.24+V((0,0,h/2)),(.014,w*.46,h-.05) ,Matrix((d,n,V((0,0,1)))).transposed(),bev=.002)
    for k in lin(.10,L-.10,max(2,int(L/.32))):
        for s in(-1,1):b.tint=(.8,.7,.6);b.bolt('iron',a+d*k+n*s*w*.34+V((0,0,h)),(0,0,1),.018,.018)
for y_ in(-.72,.72):ibeam((-1.85,y_,0),(1.35,y_,0))
for x in(-1.30,-.15,.85):
    for a,c in((-1.42,-.90),(-.56,.56),(.90,1.42)):ibeam((x,a,0),(x,c,0))
b.tint=(.8,.78,.75);b.rbox('iron',(-.15,0,H0+.012),(1.5,2.55,.022),bev=.004)
for s in(-1,1):
    lo=lambda x,z:o1+f1*x+u1*z+V((0,s*.42,0));b.tint=(1.5,1.35,1.2)
    p=lo(-1.25,.18);b.rbar('frame',(p.x-.02,s*.42,H0),(p.x-.02,s*.42,p.z+.05),.17,.17);b.rbox('frame',(p.x-.02,s*.42,H0+.03),(.34,.34,.03))
    p2=lo(-2.35,.18);b.rbar('frame',(p2.x+.30,s*.44,H0),p2,.13,.13);b.rbox('frame',(p2.x+.30,s*.44,H0+.03),(.28,.28,.03));b.rbar('frame',(p.x-.02,s*.42,H0+.55),(p2.x+.34,s*.44,H0+1.25),.07,.07)
    p3=lo(.52,.20);b.rod('frame',(p3.x+.02,s*.30,H0),(p3.x,s*.42,p3.z),.075,16);b.lathe('frame',(p3.x+.02,s*.30,H0+.012),(0,0,1),[(0,.15),(.025,.15),(.025,.075)],16);b.tint=(.45,.42,.40);b.rod('frame',(p.x+.05,s*.42,H0+.12),lo(-.25,.20),.035,10)
b.rbar('frame',(-.97,-.42,H0+.9),(-.97,.42,H0+.9),.09,.09,tint=(1.4,1.3,1.2))
hdone(b,'big-rig-jig')
