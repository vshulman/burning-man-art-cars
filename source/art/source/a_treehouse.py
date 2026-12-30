from artlib import *
random.seed(6);b=A();IR=(.40,.37,.33);RU=[(.44,.17,.06),(.50,.21,.075),(.38,.145,.055),(.47,.185,.065)]
def rod(p,q,r,t=IR,m='stl'):
    if FAR and r<.018:return
    b.rod(m,p,q,r if not FAR else r*1.6,3,tint=mul(t,rr(.8,1.2)))
def truss(P,w0,w1,bay=.42,ch=.026,cut=True):  # four corner bars, struts and a zigzag on every side
    P=[V(p) for p in P];L=[0]
    for a,c in zip(P,P[1:]):L.append(L[-1]+(c-a).length)
    n=max(2,int(L[-1]/(bay if not FAR else bay*2.6)));S=[]
    def at(s):
        i=next(k for k in range(1,len(L)) if s<=L[k]+1e-6);t=(s-L[i-1])/max(1e-6,L[i]-L[i-1]);return P[i-1].lerp(P[i],t)
    up=V((0,0,1))
    for i in range(n+1):
        s=L[-1]*i/n;c=at(s);d=(at(min(L[-1],s+.1))-at(max(0,s-.1))).normalized();u=d.cross(V((.2,.1,1)) if abs(d.z)<.9 else V((1,.2,0))).normalized()
        if S and u.dot(S[-1][1])<0:u=-u
        v=d.cross(u);w=w0+(w1-w0)*i/n;S.append(([c+(u*a+v*e)*w/2 for a,e in((-1,-1),(1,-1),(1,1),(-1,1))],u))
    for i in range(n):
        A_,B_=S[i][0],S[i+1][0]
        for j in range(4):
            rod(A_[j],B_[j],ch)
            if i:rod(A_[j],A_[(j+1)%4],ch*.62)
            rod(A_[j] if (i+j)%2 else A_[(j+1)%4],B_[(j+1)%4] if (i+j)%2 else B_[j],ch*.55)
    if cut and not FAR:
        for j in range(4):rod(S[-1][0][j],S[-1][0][(j+1)%4],ch)
    return S
def arc(p,q,bul,n=5):  # bend between two points
    p,q=V(p),V(q);m=(p+q)/2+V(bul);return[p*(1-t)**2+m*2*t*(1-t)+q*t*t for t in np.linspace(0,1,n)]
# trunk: a rusted skin that flares into roots, torn at the top
R=[(0,1.30),(.12,1.18),(.45,1.0),(1.0,.88),(1.8,.82),(2.8,.80),(3.7,.76)];n=28 if not FAR else 12;G=[]
RT=[(.4,1.5),(2.3,.6),(3.9,1.0),(5.3,.55)]
for z,r in R:
    G.append([V((math.cos(t)*q,math.sin(t)*q,z if z<3.7 else z+.30*math.sin(t*2+.5)+.12*math.sin(t*7))) for t in np.linspace(0,2*pi,n+1) for q in [r+sum(a*math.exp(-((t-c+pi)%(2*pi)-pi)**2/.09)*math.exp(-z*2.6) for c,a in RT)]])
b.tint=(.27,.145,.075);b.grid('rust',G);b.grid('rust',[[V((p.x*.97,p.y*.97,p.z)) for p in r] for r in G[-2:]],flip=True)
if not FAR:
    for _ in range(26):  # welded patches
        t,z=rr(0,2*pi),rr(.6,3.3);r=.86+.2*max(0,1-z);c=V((math.cos(t)*r,math.sin(t)*r,z));M_=frame(c,(-math.sin(t),math.cos(t),0),(0,0,1)).to_3x3();b.bx('rust',c,(rr(.25,.6),.03,rr(.25,.7)),M_,tint=mul((.27,.13,.065),rr(.7,1.25)))
# column: bars in a ring, hoops and crossings round a pipe
b.tint=(.24,.21,.18);b.tube('stl',[(0,0,3.2),(0,0,6.2)],.34,12,cap=False);N=8
ra=lambda z:.76+.10*sm(4.6,6.2,z)
for i in range(N):
    a,c=2*pi*i/N,2*pi*(i+1)/N;D=lambda t,z:V((math.cos(t)*ra(z),math.sin(t)*ra(z),z))
    rod(D(a,3.0),D(a,6.2),.032)
    for k in range(6):z0,z1=3.4+k*.46,3.86+k*.46;rod(D(a,z1),D(c,z1),.02);rod(D(a,z0),D(c,z1),.018);rod(D(c,z0),D(a,z1),.018) if k%2 else None
# floor and braces
HX=[V((math.cos(pi/6+i*pi/3)*2.62,math.sin(pi/6+i*pi/3)*2.62,6.25)) for i in range(6)];b.tint=(.22,.13,.075)
b.add('rust',HX+[p+V((0,0,.16)) for p in HX],[tuple(range(5,-1,-1)),tuple(range(6,12))]+[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)],None,False)
for i in range(6):
    p,q=HX[i],HX[(i+1)%6];a=2*pi*i/6+pi/6;rod(V((math.cos(a)*.8,math.sin(a)*.8,4.9)),p*.92+V((0,0,.45)),.05);rod((p+q)/2,V((0,0,6.2)),.045);rod(p,V((0,0,6.2)),.05)
    if not FAR:
        for t in(.33,.66):rod(p.lerp(q,t),V((0,0,6.2)).lerp((p+q)/2,.4),.025)
# the house: six rusted walls with a frame, a door with a cage balcony on one side, a round awning window on the next
Rr=2.32;Z0,Z1=6.42,9.15;W=[V((math.cos(pi/6+i*pi/3)*Rr,math.sin(pi/6+i*pi/3)*Rr,0)) for i in range(6)]
def wall(i,holes=()):  # wall panels laid out in (u: 0..1, z)
    p,q=W[i],W[(i+1)%6];d=(q-p);l=d.length;d/=l;o=V((d.y,-d.x,0));o=o if o.dot((p+q)/2)>0 else -o;F=frame((p+q)/2,d,(0,0,1)).to_3x3();return p,q,d,l,o,F
def pan(i,u0,u1,z0,z1,off=0,t=None,m='rust'):
    p,q,d,l,o,F=wall(i);c=p.lerp(q,(u0+u1)/2)+o*(.02+off)+V((0,0,(z0+z1)/2));b.bx(m,c,((u1-u0)*l,.05,z1-z0),F,tint=t or mul(random.choice(RU),rr(.88,1.12)))
DOOR,WIN,POR,CLK=4,5,3,1
for i in range(6):
    p,q,d,l,o,F=wall(i);md=(Z0+Z1)/2+.25
    if i==DOOR:pan(i,0,.30,Z0,md);pan(i,0,.30,md,Z1);pan(i,.70,1,Z0,md);pan(i,.70,1,md,Z1);pan(i,.30,.70,Z1-.25,Z1);pan(i,.30,.70,Z0,Z1-.25,-.35,(.03,.022,.018),'plain')
    elif i==WIN:
        for u0,u1,z0,z1 in((0,.28,Z0,Z1),(.72,1,Z0,Z1),(.28,.72,Z0,Z0+.9),(.28,.72,Z1-.45,Z1)):pan(i,u0,u1,z0,z1)
        pan(i,.28,.72,Z0+.9,Z1-.45,-.3,(.30,.16,.05),'amb')
    else:pan(i,0,1,Z0,md);pan(i,0,1,md,Z1)
    for u in(0,1):c=p if u==0 else q;b.bar('stl',c*1.012+V((0,0,Z0)),c*1.012+V((0,0,Z1)),.09,.09,tint=(.13,.10,.08))
    for z in(Z0+.03,md,Z1):b.bar('stl',p*1.012+V((0,0,z)),q*1.012+V((0,0,z)),.07,.06,tint=(.13,.10,.08))
    if not FAR:
        for z in(Z0+.03,md,Z1):
            for k in range(9):b.rivet('stl',p.lerp(q,(k+.5)/9)+o*.075+V((0,0,z)),o,.016)
# domed roof with a brim
P_=[(1.10,Z1-.02),(1.10,Z1+.06),(1.0,Z1+.22),(.82,Z1+.50),(.55,Z1+.74),(.25,Z1+.88),(0,Z1+.92)]
for i in range(6):
    for (r0,z0),(r1,z1) in zip(P_,P_[1:]):
        q=[W[i]*r0+V((0,0,z0)),W[(i+1)%6]*r0+V((0,0,z0)),W[(i+1)%6]*r1+V((0,0,z1)),W[i]*r1+V((0,0,z1))];b.tint=(.33,.165,.08);b.add('rust',q if r1 else q[:3],[(0,1,2,3) if r1 else(0,1,2)],None,False)
    b.tube('stl',[W[i]*r*1.006+V((0,0,z+.02)) for r,z in P_[1:]],.03,4,cap=False)
    b.tint=(.06,.04,.03);b.add('plain',[W[(i+1)%6]*1.10+V((0,0,Z1-.02)),W[i]*1.10+V((0,0,Z1-.02)),V((0,0,Z1-.02))],[(0,1,2)],None,False)
# door: bent awning and a birdcage balcony
p,q,d,l,o,F=wall(DOOR);C=(p+q)/2+o*.06
aw=[[C+d*(math.cos(t)*(.62+.06*k))+o*(.62*k)+V((0,0,Z1-.30+math.sin(t)*(.36-.10*k))) for k in(0,1)] for t in np.linspace(0,pi,9)];b.tint=(.33,.15,.07);b.grid('rust',aw);b.grid('rust',aw,flip=True)
CG=[(.30,Z0-.25),(.62,Z0-.05),(.78,Z0+.40),(.74,Z0+.85),(.62,Z0+1.12)]
for i in range(11 if not FAR else 5):
    t=pi*i/(10 if not FAR else 4);pt=[C+d*(math.cos(t)*r)+o*(math.sin(t)*r)+V((0,0,z)) for r,z in CG];b.tint=(.30,.27,.24);b.tube('stl',pt,.016 if not FAR else .032,4,cap=False)
for r,z in(CG[1],CG[-1]):b.tint=(.30,.27,.24);b.tube('stl',[C+d*(math.cos(t)*r)+o*(math.sin(t)*r)+V((0,0,z)) for t in np.linspace(0,pi,11)],.022 if not FAR else .035,4,cap=False)
b.tint=(.18,.11,.07);b.add('rust',[C+V((0,0,Z0))]+[C+d*(math.cos(t)*.66)+o*(math.sin(t)*.66)+V((0,0,Z0)) for t in np.linspace(0,pi,9)],[(0,i+1,i+2) for i in range(8)],None,False)
# window: hood of bars
p,q,d,l,o,F=wall(WIN);C=(p+q)/2+o*.06;zc=Z1-.45
aw=[[C+d*(math.cos(t)*.52)+o*(math.sin(t)*.55*k)+V((0,0,zc+.30*(1-k)+.02)) for k in(0,.5,1)] for t in np.linspace(0,pi,9)];b.tint=(.33,.15,.07);b.grid('rust',aw);b.grid('rust',aw,flip=True)
for i in range(7 if not FAR else 0):t=pi*i/6;b.tint=(.28,.25,.22);b.tube('stl',[C+d*(math.cos(t)*.50*k)+o*(math.sin(t)*.53*k)+V((0,0,z)) for k,z in((1,zc),(1.02,zc-.5),(1,zc-1.0),(.5,zc-1.32))],.014,4,cap=False)
# portholes on one wall, a riveted oval on another, stove pipe, vane
p,q,d,l,o,F=wall(POR)
for u,z,r in((.25,8.2,.17),(.42,8.62,.12),(.52,8.05,.13),(.33,7.7,.10)):c=p.lerp(q,u)+o*.05+V((0,0,z));b.tint=(.02,.016,.013);b.lathe('gls',c,o,[(.012,r),(.013,0)],14);b.tint=(.18,.11,.07);b.lathe('stl',c,o,[(-.01,r+.05),(.03,r+.04),(.03,r),(0,r)],14)
p,q,d,l,o,F=wall(CLK);c=(p+q)/2+o*.05+V((0,0,8.55));b.tint=(.40,.36,.30);b.lathe('stl',c,o,[(-.01,.30),(.03,.28),(.02,.22),(.02,0)],16)
p,q,d,l,o,F=wall(2);c=(p+q)/2+o*.28;b.tint=(.045,.04,.038);b.tube('stl',[c+V((0,0,7.7)),c+V((0,0,10.4))],.11,10);b.lathe('stl',c+V((0,0,10.4)),(0,0,1),[(-.05,.12),(-.05,.19),(.12,.17),(.12,0)],10);b.bx('stl',c-o*.13+V((0,0,8.0)),(.1,.2,.05));
rod(V((.3,.2,10.0)),V((.3,.2,10.75)),.018);rod(V((-.05,.2,10.6)),V((.65,.2,10.6)),.014)
for s in(-1,1):b.tint=(.35,.3,.26);b.lathe('stl',V((.3+s*.35,.2,10.6)),(s,0,0),[(0,.02),(.12,.09)],8)
# steam organ: a fat whistle on a tall mast
m0=V((3.0,-1.0,6.3));b.tint=(.10,.085,.075);b.tube('stl',[m0+V((0,0,-2.0)),m0+V((0,0,4.2))],.045,6);b.tube('stl',[m0+V((0,0,4.2)),m0+V((0,0,4.45))],[.05,.13],10,cap=False);b.tint=(.24,.12,.06);b.tube('rust',[m0+V((0,0,4.45)),m0+V((0,0,5.4))],.15,12);rod(m0+V((0,0,.3)),V((2.2,-.7,6.4)),.03)
for i in range(7 if not FAR else 0):x=m0+V((-.45+.12*i,.35,3.6-.1*abs(i-3)));b.tint=(.55,.40,.20);b.tube('cop',[x,x+V((0,0,.35+.07*i))],.035,6)
# limbs: lattice all the way, each splits into twigs
TW=[]
for a,r,zt,bul in((.15,5.0,10.0,.0),(1.2,4.3,9.0,0),(2.35,4.7,10.6,0),(3.25,5.2,8.7,0),(4.15,4.0,9.6,0),(5.35,4.2,8.6,0)):
    e=V((math.cos(a),math.sin(a),0));P=[e*.75+V((0,0,3.9)),e*1.5+V((0,0,4.7)),e*2.7+V((0,0,5.75)),e*3.5+V((0,0,6.6)),e*(r*.86)+V((0,0,(6.6+zt)/2-.1)),e*(r*.92)+V((0,0,zt))];K_=[V(p) for p in cat([tuple(p) for p in P],4)];truss(K_,.62,.34)
    rod(e*.76+V((0,0,5.5)),K_[8],.03);S_=e.cross(V((0,0,1)))
    k=K_[-1];top=12.3 if a in(2.35,.15) else 11.3
    truss(arc(k,k+V((-e.x*.55+S_.x*.5,-e.y*.55+S_.y*.5,min(1.9,top-k.z))),S_*-.25),.33,.14,.34,.022);truss(arc(k,k+e*.95+S_*-.75+V((0,0,.8)),V((0,0,-.3))),.30,.13,.32,.02)
    k=K_[-7];truss(arc(k,k+e*1.05+S_*.95+V((0,0,1.5)),V((0,0,-.5))),.30,.13,.32,.02);k=K_[-10];truss(arc(k,k+e*.9-S_*1.25+V((0,0,1.2)),V((0,0,-.45))),.28,.12,.32,.02);TW.append(k)
# tyre swing, lamp on a bent arm, switch box, guy wires
t0=V((-3.1,-2.35,0));b.rod('blk',t0+V((0,0,7.1)),t0+V((0,0,2.35)),.012,4,tint=(.12,.12,.12))
for x in(-.25,.25):b.rod('blk',t0+V((x,0,2.0)),t0+V((0,0,2.35)),.012,3)
b.tint=(.05,.048,.045);c=t0+V((0,0,1.35))
for i in range(24 if not FAR else 12):
    n2=24 if not FAR else 12;a,e=2*pi*i/n2,2*pi*(i+1)/n2;pr=[(.40,-.15),(.62,-.19),(.70,-.12),(.70,.12),(.62,.19),(.40,.15)]
    for (r0,y0),(r1,y1) in zip(pr,pr[1:]):b.add('rub',[c+V((math.cos(a)*r0,y0,math.sin(a)*r0)),c+V((math.cos(e)*r0,y0,math.sin(e)*r0)),c+V((math.cos(e)*r1,y1,math.sin(e)*r1)),c+V((math.cos(a)*r1,y1,math.sin(a)*r1))],[(0,1,2,3)],None,False)
    if not FAR:
        for s in(-1,1):b.bx('rub',c+V((math.cos(a)*.71,s*.09,math.sin(a)*.71)),(.05,.17,.06),Matrix.Rotation(-a,3,'Y')@Matrix.Rotation(s*.5,3,'X'),tint=(.05,.048,.045))
b.tint=(.12,.10,.09);b.tube('stl',[(-.8,-.5,1.4),(-1.0,-.7,2.5),(-1.5,-1.05,3.1),(-2.1,-1.45,3.0),(-2.35,-1.6,2.5)],.025 if not FAR else .035,5,cap=False);b.lathe('stl',(-2.35,-1.6,2.5),(0,0,-1),[(0,.05),(.1,.08),(.2,.17)],10);b.tint=(1,.55,.18);b.lathe('sgl',(-2.35,-1.6,2.36),(0,0,-1),[(0,.05),(.09,.05),(.12,0)],8)
b.bx('stl',(.98,-.35,2.6),(.32,.45,.75),tint=(.20,.15,.12))
for k in range(9 if not FAR else 0):rod(V((-.55,-.82,.5+k*.36)),V((-.15,-.95,.5+k*.36)),.016)
# red lamps inside the column (seen at night)
b.tint=(1,.05,.02);b.lathe('neo',(.45,-.1,3.95),(0,0,1),[(0,.05),(.1,.05),(.1,0)],6)
done(b,'steampunk-tree-house')
