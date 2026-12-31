# Mariposa, close-up. Tower, truss, levers and chains from the picture straight above and the dusk picture (gallery-2024, 0534, 0966), wings traced from the front picture of the workshop (g12)
# parts: 0 stands still, 1 the right wing (hinge at 0), 3 the swing (pivot at 0), 4 the push rods, 5 the turning bar (axis at 0)
from herolib import *
import numpy as np
pi=math.pi;K=.00689;S_=4.2;HX=.17;WZ=4.55;WY=-2.65;TI=math.radians(13);REST=.27;PZ=3.04;TZ=3.42
DK=(.085,.085,.09);AL=(.50,.50,.50);CB=(.34,.34,.33);WH=(.80,.80,.79)
B=[H() for _ in range(6)];b=B[0];L0=LOD==0
class P_:pass
def use(i):
    global b
    b=B[i]
def led(vs,fs,uv,pv,t=(.72,.72,.70),sm=True,nn=None):
    b.raw=True;b.tint=t;b.pv=[tuple(p) for p in pv];b.add('led',[V(v) for v in vs],fs,uv,sm,nn);b.pv=(1,1,1,1);b.raw=False
def strip(a,c,w,dn,pl,mode=0.,ch=True,uvs=None):  # a strip of lamps on an aluminium channel, lamps on the side dn
    a,c,dn=V(a),V(c),V(dn).normalized();d=c-a;L=d.length
    if L<1e-5:return
    d/=L;s=d.cross(dn).normalized();ua,uc=pl(a),pl(c);l=min(1,L/4)
    P=[a-s*w/2,a+s*w/2,c+s*w/2,c-s*w/2];f=(0,1,2,3);n=(P[1]-P[0]).cross(P[2]-P[0]);f=f if n.dot(dn)>0 else f[::-1]
    led([p+dn*.004 for p in P] if L0 else P,[f],[ua,ua,uc,uc],[(0,mode,l,1),(0,mode,l,1),(1,mode,l,1),(1,mode,l,1)],sm=False)
    if not ch:return
    W=w*1.2 if L0 else w;hh=.010;Q=[p for e in(a,c) for p in(e-s*W/2,e+s*W/2,e+s*W/2-dn*hh,e-s*W/2-dn*hh)];b.raw=True;b.tint=(.11,.11,.11)
    F=[(2,3,7,6)] if LOD else [(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)];G=[];mid=(a+c)/2-dn*hh/2
    for q in F:
        n=(Q[q[1]]-Q[q[0]]).cross(Q[q[2]]-Q[q[1]]);m=sum((Q[i] for i in q),V((0,0,0)))/4-mid;G.append(q if n.dot(m)>0 else q[::-1])
    b.add('alu',Q,G,[(0,0),(.02,0),(.02,.02),(0,.02),(0,L),(.02,L),(.02,L),(0,L)],False);b.raw=False
def smooth(P,n):
    P=[np.array(p,float) for p in P];o=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for t in np.linspace(0,1,20)[:-1]:o.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    o.append(P[-1]);o=np.array(o);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];q=np.linspace(0,d[-1],n);return np.stack([np.interp(q,d,o[:,k]) for k in range(o.shape[1])],1)
def beam(p,q,w,h,t=DK,m='leg',up=(0,0,1)):
    (b.rbar(m,p,q,w,h,t,up,.006) if L0 else b.bar(m,p,q,w,h,t,up))
def bolt(p,ax,r=.013):
    if L0:b.tint=(.55,.55,.54);b.raw=True;b.lathe('stl',V(p),ax,[(0,0),(.009,0),(.009,r),(-.004,r)][::-1],6);b.raw=False
def cable(p,q,tb=0,sag=0.,t=CB,r=.0045):  # steel cable, with a turnbuckle near its lower end
    if LOD==2:return
    p,q=V(p),V(q);d=q-p;n=7 if sag else 1;b.tint=t;b.raw=True;b.tube('stl',[p.lerp(q,i/n)-V((0,0,sag*4*(i/n)*(1-i/n))) for i in range(n+1)],r if L0 else .014,5 if L0 else 3)
    if tb and L0:
        x=d.normalized();o=p+x*tb;b.tint=(.62,.62,.60);b.lathe('stl',o-x*.09,x,[(0,.006),(.01,.013),(.05,.015),(.13,.015),(.17,.013),(.18,.006)],8)
        for e,s in((p,1),(q,-1)):b.tube('stl',[e+x*s*(.03+.028*math.cos(a))+x.orthogonal().normalized()*.018*math.sin(a) for a in np.linspace(0,2*pi,9)],.005,4)
    b.raw=False
def chain(p,q):  # links, every second one turned
    p,q=V(p),V(q);d=q-p;x=d.normalized();u=x.orthogonal().normalized();v=x.cross(u);L=d.length
    if not L0:cable(p,q,r=.012);return
    n=int(L/.036);b.tint=(.42,.42,.41);b.raw=True
    for i in range(n):
        c=p+x*(L*(i+.5)/n);w=u if i%2 else v
        b.tube('stl',[c+x*(.024*math.cos(a))+w*(.013*math.sin(a)) for a in np.linspace(0,2*pi,9)],.0045,4,cap=False)
    b.raw=False
# ------------------------------------------------ the right wing
use(1)
FO=[(20,470),(105,388),(210,322),(315,270),(410,231),(495,208),(550,206),(577,226),(571,258),(547,292),(536,325),(537,400),(534,485),(524,538),(505,551)]
HI=[(470,560),(503,566),(535,592),(553,640),(553,700),(535,755),(495,810),(440,855),(370,892),(312,906),(277,898)]
w2=lambda p,z=0:V((p[0]*K-HX,-(558-p[1])*K,z));pl=lambda v:((v.x+HX)/S_,-v.y/S_)
dn=(0,0,-1);fo=smooth(FO,140);hi=smooth(HI,120);W=(.013,.018,.075)[LOD];st=2 if LOD==2 else 1
for o in(fo,hi):
    if LOD<2:b.tint=(.15,.15,.15);b.tube('alu',[w2(p,.012) for p in smooth(o,(52,26)[LOD])],.017,8)
    q=smooth(o,(44,26,16)[LOD])
    for p,r in zip(q[:-1],q[1:]):strip(w2(p,-.009),w2(r,-.009),W*1.15,dn,pl,ch=False)
if LOD<2:
    for p,q in(((22,553),(505,551)),((22,563),(470,560)),((26,650),(277,898))):b.tint=(.15,.15,.15);b.tube('alu',[w2(p,.012),w2(q,.012)],.015,8)
n=33;e=smooth(FO[1:],600);at=lambda o,f:o[min(len(o)-1,max(0,int(round(f*(len(o)-1)))))]
R_=lambda y:22+0*y
for i in range(0,n,st):
    f=(i+.6)/n;q=at(e,f**.86);y=474+f*76;a=w2((R_(y),y));c=w2(q);j=(0,.10,.04,.16)[i%4] if L0 else 0;strip(a.lerp(c,j*.5+.02),a.lerp(c,.992),W,dn,pl)
e=smooth(HI,600)
for i in range(0,n,st):
    f=(i+.4)/n;q=at(e,f);y=566+f*84;a=w2((22,y));c=w2(q);j=(.03,.12,0,.08)[i%4] if L0 else 0;strip(a.lerp(c,j*.5+.02),a.lerp(c,.992),W,dn,pl)
# the dark plate by the hinge, a half oval of 1.55 x .65 m, with the light computers on top
c=w2((6,566),.020);a_=np.linspace(-pi/2,pi/2,(25,13,7)[LOD]);PP=[c+V((math.cos(x)*.63,math.sin(x)*.78,0)) for x in a_]
b.tint=(.035,.035,.04);nP=len(PP);b.raw=True;b.add('leg',PP,[tuple(range(nP))],[(p.x,p.y) for p in PP],False);b.add('leg',[p-V((0,0,.004)) for p in PP],[tuple(range(nP))[::-1]],[(p.x,p.y) for p in PP],False);b.raw=False
beam(w2((10,425),.03),w2((10,690),.03),.045,.05)
beam((.79,-.15,.055),(.79,2.10,.055),.045,.05)      # the lever the push rod works on
if LOD<2:
    for y in(-.12,.55,1.2):bolt((.79,y,.082),(0,0,1))
    for y,x in((-.50,.30),(-.18,.42),(.16,.40),(.48,.28)):
        b.rbox('blk',c+V((x,y,.030)),(.10,.15,.045),None,(.05,.05,.05)) if L0 else b.bx('blk',c+V((x,y,.03)),(.10,.15,.045),None,(.05,.05,.05))
        if L0:b.tint=(.02,.02,.02);b.tube('blk',[c+V((x-.05,y,.03)),c+V((x-.14,y*.8,.05)),c+V((.05,y*.6,.03))],.006,5)
# ------------------------------------------------ the swing
use(3);Z=-2.55;SA=(.60,.60,.60)
for s in(-1,1):
    beam((s*1.10,0,.03),(s*1.245,0,Z-.04),.05,.05,SA,'alu',(0,1,0))
    if LOD<2:
        b.tint=(.5,.5,.5);b.lathe('stl',(s*1.10-.05*s,0,0),(s,0,0),[(0,0),(0,.045),(.10,.045),(.10,0)],14)
        beam((s*1.245,-.26,Z+.0),(s*1.245,.32,Z+.0),.05,.05,SA,'alu');beam((s*1.245,-.23,Z),(s*1.245,-.23,Z+.27),.045,.045,SA,'alu',(0,1,0));beam((s*1.245,-.28,Z+.29),(s*1.245,.32,Z+.29),.055,.04,SA,'alu')
        beam((s*1.235,.27,Z),(s*1.225,.42,Z+.56),.045,.045,SA,'alu',(0,1,0))
beam((-1.13,0,-.17),(1.13,0,-.17),.05,.05,SA,'alu');beam((-1.165,0,-.80),(1.165,0,-.80),.05,.05,SA,'alu')
if L0:
    for s in(-1,1):
        for z in(-.17,-.80):
            for k in(-.014,.014):bolt((s*(1.112+(-z)*.057),-.026,z+k),(0,-1,0),.008)
    cable((-1.10,0,-.22),(1.13,0,-.76),.16,.02);cable((1.10,0,-.22),(-1.13,0,-.76),.16,.02);cable((-1.14,.01,-.83),(1.14,.01,-.83),0,.09,r=.004)
g_=(.47,.47,.46)
if LOD<2:
    for i in range(3):b.tint=g_;y=-.185+i*.185;(b.rbox if L0 else b.bx)('alu',(0,y,Z+.045),(2.44,.178,.022),None,tuple(c*rr(.9,1.08) for c in g_))
    beam((-1.22,-.275,Z+.02),(1.22,-.275,Z+.02),.012,.085,(.66,.66,.65),'alu')
    for i in range(2):(b.rbox if L0 else b.bx)('alu',(0,.325+i*.062,Z+.20+i*.235),(2.44,.018,.222),Matrix.Rotation(-.26,3,'X'),tuple(c*rr(.9,1.08) for c in g_))
    if L0:
        for x in(-1.0,-.35,.35,1.0):
            for i in range(3):bolt((x,-.185+i*.185,Z+.056),(0,0,1),.009)
            for i in range(2):bolt((x,.312+i*.062,Z+.205+i*.235),(0,-1,.26),.009)
        beam((0,-.24,Z),(0,.30,Z),.04,.04,SA,'alu')
else:b.bx('alu',(0,0,Z+.045),(2.44,.55,.03),None,g_);b.bx('alu',(0,.36,Z+.32),(2.44,.03,.46),Matrix.Rotation(-.26,3,'X'),g_)
# ------------------------------------------------ push rods, and the bar that turns with the swing
LV=(.96,WY+2.10*math.cos(TI),WZ-2.10*math.sin(TI)+.79*math.sin(REST));AX=(.05-.055)
if LOD<2:
    use(4)
    for s in(-1,1):
        t_,q=V((s*LV[0],LV[1],LV[2])),V((s*LV[0],LV[1],TZ+.02));b.tint=(.45,.45,.45);b.tube('stl',[t_,q],.009 if L0 else .014,8)
        if L0:b.lathe('stl',q,(0,0,-1),[(-.03,.009),(-.03,.017),(.03,.017),(.03,0)],8);b.lathe('stl',t_,(0,0,1),[(-.05,.009),(-.05,.018),(.02,.018),(.02,0)],8)
    use(5)
    b.tint=(.52,.52,.51);b.tube('alu',[(-1.27,0,0),(1.27,0,0)],.021,14)
    for s in(-1,1):
        beam((s*LV[0],.05,0),(s*LV[0],LV[1]-.03,.02),.028,.045,(.30,.30,.30),'alu')
        if L0:
            for k in range(5):b.tint=(.02,.02,.02);b.raw=True;b.lathe('blk',(s*(LV[0]+.0145),-.12-k*.085,.006),(s,0,0),[(.0005,.011),(.0006,0)],8);b.raw=False
            b.tint=(.4,.4,.4);b.lathe('stl',(s*1.215,0,0),(s,0,0),[(0,0),(0,.038),(.05,.038),(.05,0)],16)
# ------------------------------------------------ the tower
use(0)
F0=[V((s*1.36,.05,0)) for s in(-1,1)];R0=[V((s*1.37,2.42,0)) for s in(-1,1)];RT=[V((s*1.30,.42,5.65)) for s in(-1,1)];TP=[V((s*1.30,-4.30,5.90)) for s in(-1,1)]
rl=lambda i,z:R0[i].lerp(RT[i],z/5.65);LR=[rl(i,4.88) for i in(0,1)];LT=[V((s*1.225,-4.18,5.80)) for s in(-1,1)]
for i,s in enumerate((-1,1)):
    ln=lambda y:LT[i].lerp(LR[i],(y+4.18)/(LR[i].y+4.18));FT=ln(.05);FT.x=s*1.31
    beam(F0[i],FT,.09,.09,DK,up=(0,1,0));beam(R0[i],RT[i],.09,.09,DK,up=(0,1,0));beam(TP[i],RT[i],.075,.10);beam(LT[i],LR[i],.06,.10)
    beam((s*1.37,-1.05,.045),(s*1.37,2.78,.045),.09,.09);beam(F0[i]+V((-s*.06,0,3.15)),rl(i,3.15)+V((-s*.06,0,0)),.05,.08)
    if LOD<2:
        u=lambda y:TP[i].lerp(RT[i],(y+4.30)/4.72)
        beam(ln(-1.12)+V((s*.04,0,0)),u(-1.12),.045,.06,up=(0,1,0));beam(ln(-2.04)+V((s*.04,0,0)),u(-1.18),.04,.05,up=(0,1,0))
        # crossed cables on both sides, a clamp where they meet
        m=V((s*1.36,1.05,1.42))
        for p,q in((F0[i]+V((0,.05,.12)),m),(R0[i]+V((0,-.05,.12)),m),(F0[i]+V((0,.05,3.08)),m),(rl(i,3.08),m)):cable(q,p,.28)
        if L0:b.rbox('blk',m,(.03,.06,.09),None,(.05,.05,.05))
        cable(F0[i]+V((-s*.02,.05,3.22)),rl(i,4.80),.3);cable(rl(i,3.22),V(FT)-V((0,0,.12)),.3)
        # what the butterfly hangs on: chains from the tips to the spine, from the crossbars to the plates
        O=V((0,WY,WZ));M=Matrix.Rotation(-TI,3,'X');nose=O+M@V((s*.10,-.95,.16));tail=O+M@V((s*.12,.72,.14))
        for k in(-.10,.10):chain(LT[i]+V((0,k+.12,-.05)),LT[i]+V((-s*.10,.12,-.42)))
        cable(LT[i]+V((-s*.10,.12,-.42)),nose,.22);cable(V((s*.45,-1.12,ln(-1.12).z-.03)),tail,.22);cable(V((s*.62,-2.04,ln(-2.04).z-.03)),O+M@V((s*.10,-.10,.16)),.2)
        # plates that carry the swing and the turning bar
        beam((s*1.17,.05,3.15),(s*1.17,.05,2.96),.10,.05,up=(0,1,0));bolt((s*1.17,-.02,3.13),(0,-1,0),.02);bolt((s*1.36,0,3.15),(0,-1,0),.02);bolt((s*1.34,0,TZ),(0,-1,0),.02)
        b.tint=(.35,.35,.35);b.lathe('stl',(s*1.25,.05-.055,TZ),(s,0,0),[(0,0),(0,.045),(.07,.045),(.07,0)],14)
        if L0:
            for p in(ln(-1.12),ln(-2.04),V(FT),LR[i]):bolt(p+V((s*.055,0,.02)),(s,0,0),.016);bolt(p+V((s*.055,.03,-.025)),(s,0,0),.016)
            # ratchet straps that hold the feet to the stakes, one bundled up
            c=F0[i]+V((s*.05,0,.92));g=V((s*1.86,-.16,.03));d=(g-c).normalized();y=d.cross(V((0,1,0))).normalized();b.tint=(.62,.50,.33)
            b.rbar('strap',c,g,.028,.003,(.62,.50,.33),(0,1,0),.001);b.rbox('stl',c.lerp(g,.45)+d.cross(V((0,1,0)))*.02,(.05,.045,.11),None,(.5,.5,.5));b.tint=(.62,.50,.33)
            for k in range(5):o=c.lerp(g,.55);a=k*.5-1;b.raw=True;b.tube('strap',[o+V((math.sin(a)*.10*math.sin(t),-.03-.02*k*.3,-.13+.13*math.cos(t)*(.8+.05*k))) for t in np.linspace(0,2*pi,11)],.009,4);b.raw=False
            b.tint=(.35,.30,.28);b.rod('stl',g-V((0,0,.12)),g+V((s*.03,0,.10)),.014,8)
            for t in(-1,1):
                if t*s>0:continue
                c=F0[i]+V((-s*.0,-.055,1.32))  # a coil of blue rope
                for k in range(6):b.tint=(.10,.25,.42);b.raw=True;b.tube('rope',[c+V((math.cos(a)*(.055+k*.004),-.012-k*.007,math.sin(a)*(.19+k*.006)-.16)) for a in np.linspace(pi/2,2.5*pi,17)],.006,5);b.raw=False
beam(RT[0],RT[1],.075,.09);beam((-1.36,.05,3.15),(1.36,.05,3.15),.07,.10);beam(rl(0,3.35),rl(1,3.35),.05,.07);beam(rl(0,4.88),rl(1,4.88),.05,.07);beam((-1.37,2.42,.05),(1.37,2.42,.05),.07,.07)
for y in(-1.12,-2.04):z=LT[0].lerp(LR[0],(y+4.18)/(LR[0].y+4.18)).z;beam((-1.25,y,z),(1.25,y,z),.05,.08)
if LOD<2:
    beam((0,.05,3.18),(0,.05,3.52),.05,.06,up=(0,1,0));bolt((0,-.005,3.24),(0,-1,0),.016)
    for p,q in((R0[0]+V((.05,0,.12)),rl(1,3.28)),(R0[1]+V((-.05,0,.12)),rl(0,3.28)),(rl(0,3.42),rl(1,4.82)),(rl(1,3.42),rl(0,4.82)),(V((-1.22,-1.12,5.24)),V((1.22,-2.04,5.41))),(V((1.22,-1.12,5.24)),V((-1.22,-2.04,5.41)))):cable(p,q,.35)
# ------------------------------------------------ the body: wooden hoops, each with lamps round its outside
O=V((0,WY,WZ));M=Matrix.Rotation(-TI,3,'X');fr=lambda x,f,u:O+M@V((x,-f,u));pb=lambda x,f:(x/S_,f/S_)
r_=lambda f:float(np.interp(f,[-1.42,-1.34,-1.15,-.80,-.45,-.1,.3,.62,.70],[.055,.082,.095,.108,.128,.155,.165,.150,.125]))
nS=(26,16,8)[LOD];hoops=[(f,None) for f in np.arange(-1.41,.70,(.0405,.055,.11)[LOD])]
wl=(.012,.022,.06)[LOD]
for k,f in enumerate(hoops):
    f=f[0]+(rr(-.004,.004) if L0 else 0);r=r_(f);tl=rr(-.05,.05) if L0 else 0;P=[];uv=[];pv=[];N=[]
    for q in range(nS+1):
        a=2*pi*q/nS;n_=M@V((math.cos(a),0,math.sin(a)))
        for d in(-wl/2,wl/2):P.append(fr(math.cos(a)*r,f+d+math.sin(a)*r*tl,math.sin(a)*r-.02));uv.append(pb(math.cos(a)*r,f));pv.append((q/nS,0,min(1,2*pi*r/4),1));N.append(n_)
    led(P,[(2*q,2*q+1,2*q+3,2*q+2) for q in range(nS)],uv,pv,(.60,.58,.54),True,N)
    if L0:
        b.tint=(.30,.19,.10);b.raw=True;Q=[];F=[]
        for q in range(19):
            a=2*pi*q/18
            for d in(-.008,.008):Q.append(fr(math.cos(a)*(r-.006),f+d+math.sin(a)*r*tl,math.sin(a)*(r-.006)-.02))
        F=[(2*q,2*q+2,2*q+3,2*q+1) for q in range(18)];b.add('wdn',Q,F,[(i//2*.05,i%2*.016) for i in range(38)],True);b.raw=False
beam(fr(0,-1.38,.02),fr(0,.80,.10),.05,.05,(.06,.06,.065),up=(0,0,1))
if L0:  # cables inside, from hoop to hoop
    for x,u in((-.05,.05),(.06,.04),(.0,-.02)):b.tint=(.03,.03,.03);b.tube('blk',[fr(x+.02*math.sin(f*9+x*40),f,u*.8+.012*math.sin(f*14+u*50)) for f in np.linspace(-1.2,.75,26)],.007,5)
# the head: hoops that stand across, so they read as stripes from below; the eyes are plasma globes
hc=(.83,-.005)
for k in range((9,7,4)[LOD]):
    x=((k+.5)/((9,7,4)[LOD])-.5)*.27;r=.128*(1-.35*(abs(x)/.135)**2.5);P=[];uv=[];pv=[];N=[]
    for q in range(nS+1):
        a=2*pi*q/nS;n_=M@V((0,-math.cos(a),math.sin(a)))
        for d in(-wl/2,wl/2):P.append(fr(x+d,hc[0]+math.cos(a)*r,hc[1]+math.sin(a)*r));uv.append(pb(x,hc[0]+math.cos(a)*r));pv.append((q/nS,0,min(1,2*pi*r/4),1));N.append(n_)
    led(P,[(2*q,2*q+1,2*q+3,2*q+2) for q in range(nS)],uv,pv,(.60,.58,.54),True,N)
    if L0:
        b.tint=(.30,.19,.10);b.raw=True;Q=[fr(x+d,hc[0]+math.cos(2*pi*q/18)*(r-.006),hc[1]+math.sin(2*pi*q/18)*(r-.006)) for q in range(19) for d in(-.008,.008)];b.add('wdn',Q,[(2*q,2*q+2,2*q+3,2*q+1) for q in range(18)],[(i//2*.05,i%2*.016) for i in range(38)],True);b.raw=False
for s in(-1,1):
    c=fr(s*.225,.815,-.01);R=.098;na,nb=((22,13),(14,9),(7,5))[LOD];ax=(M@V((s,0,0))).normalized();u=ax.orthogonal().normalized();v=ax.cross(u);P=[];uv=[];N=[]
    for i in range(nb):
        t=pi*i/(nb-1)
        for j in range(na+1):a=2*pi*j/na;d=ax*math.cos(t)+(u*math.cos(a)+v*math.sin(a))*math.sin(t);P.append(c+d*R);N.append(d);uv.append((j/na,i/(nb-1)))
    F=[(i*(na+1)+j,(i+1)*(na+1)+j,(i+1)*(na+1)+j+1,i*(na+1)+j+1) for i in range(nb-1) for j in range(na)];F=[f if (P[f[2]]-P[f[0]]).cross(P[f[3]]-P[f[1]]).dot(sum((N[q] for q in f),V((0,0,0))))>0 else f[::-1] for f in F];led(P,F,uv,[(.5,.75,.1,1)]*len(P),(.10,.10,.12),True,N)
    if L0:b.tint=(.04,.04,.04);b.lathe('blk',c-ax*.105,ax,[(0,0),(0,.05),(.03,.045),(.03,.03)],16)
    def line(Q,lift=1):  # feelers and legs: bent rod, a string of lamps on either side, a ball at the end
        Q=[fr(*p) for p in Q]
        if LOD<2:b.tint=(.10,.10,.10);b.tube('blk',Q,.007 if L0 else .013,6)
        ln_=sum((q-p).length for p,q in zip(Q[:-1],Q[1:]));d0=0;l=min(1,ln_/4)
        for sd in((-1,1) if L0 else (1,)):
            P=[];pv=[];uv=[];N=[];d0=0;wd=(.010,.020,.05)[LOD]
            for i,p in enumerate(Q):
                t=(Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]).normalized();n_=V((0,-1,-.35))*sd;n_=(n_-t*n_.dot(t)).normalized();w_=t.cross(n_)
                if i:d0+=(Q[i]-Q[i-1]).length
                for e in(-1,1):P.append(p+n_*.0085+w_*e*wd/2);N.append(n_);pv.append((d0/ln_,0,l,1));uv.append(pb(p.x,-(p.y-O.y)))
            F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(Q)-1)];f=F[0];F=F if (P[f[1]]-P[f[0]]).cross(P[f[2]]-P[f[0]]).dot(N[0])>0 else [f[::-1] for f in F];led(P,F,uv,pv,(.7,.7,.7),True,N)
        if LOD<2:
            c=Q[-1];P=[c+V((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)))*.022 for t in np.linspace(0,pi,6) for a in np.linspace(0,2*pi,9)];led(P,[(i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1) for i in range(5) for j in range(8)],[pb(c.x,-(c.y-O.y))]*len(P),[(.5/ (l*240),0,l,1)]*len(P),(.7,.7,.7))
    n=(18,9,5)[LOD]
    line(smooth([(s*.045,.93,.06),(s*.10,1.16,.20),(s*.22,1.42,.33),(s*.40,1.62,.38)],n))
    line(smooth([(s*.13,.22,-.12),(s*.26,.30,-.20),(s*.40,.42,-.10),(s*.44,.26,-.32),(s*.56,.10,-.52)],n))
    line(smooth([(s*.11,-.10,-.12),(s*.20,-.22,-.30),(s*.36,-.42,-.46),(s*.55,-.66,-.56)],n))
# ------------------------------------------------ four black pots with a loudspeaker inside and three flowers each
PT=[(-5.0,-5.1),(5.0,-5.1),(-5.6,.45),(5.6,.45)]
CO=[(.95,.08,.75),(.10,.32,1.0),(1.0,.30,.06),(.55,.12,1.0),(.95,.10,.35),(.10,.55,.95)]
def head(c,ax,C,kind,R):
    ax=ax.normalized();u=ax.orthogonal().normalized();v=ax.cross(u);nr,na=((8,64),(4,26),(2,9))[LOD];ph=rr(0,6)
    for ly in range(3 if kind==0 and L0 else 2 if kind==0 and LOD==1 else 1):
        k=(1,.72,.45)[ly];P=[];uv=[];pv=[];ph+=1.3
        for i in range(nr+1):
            f=i/nr
            for j in range(na+1):
                a=2*pi*(j%na)/na;ed=1+.07*math.sin(5*a+ph)+.035*math.sin(11*a-ph*2);r=R*k*(.05+.95*f)*(1+(ed-1)*f*f)
                h=R*(.50*f**.85-.16*f**4 if kind else (.30+.34*ly)*f**.7-.10*f**5)+R*(.030*math.sin(23*a+ph)*f+.085*f**3*math.sin(7*a+ph*3)+.05*f**4*math.sin(16*a-ph)*(1 if L0 else 0))
                P.append(c+ax*h+(u*math.cos(a)+v*math.sin(a))*r);uv.append((j/na,f));pv.append((f,1,.75 if kind else .25,1))
        led(P,[(i*(na+1)+j,i*(na+1)+j+1,(i+1)*(na+1)+j+1,(i+1)*(na+1)+j) for i in range(nr) for j in range(na)],uv,pv,C)
    if LOD<2:b.tint=(.03,.03,.035);b.lathe('blk',c-ax*.05,ax,[(0,0),(0,.018),(.06,.022),(.085,.030),(.095,.018),(.095,0)],10)
for k,(px,py) in enumerate(PT):
    c=V((px,py,0));b.tint=(.02,.02,.022);b.lathe('pot',c,(0,0,1),[(0,0),(0,.285),(.04,.29),(.70,.375),(.70,.405),(.715,.415),(.93,.440),(.95,.435),(.95,.405),(.80,.385),(.80,0)],44)
    if L0:
        for a0 in np.linspace(.4,5.6,4):b.tint=(.02,.02,.022);b.raw=True;b.tube('pot',[c+V((math.cos(a0+.02*math.sin(z*9))*(.287+z*.125),math.sin(a0+.02*math.sin(z*9))*(.287+z*.125),z)) for z in np.linspace(.03,.69,6)],[.004,.009,.011,.009,.007,.003],5);b.raw=False
    d=V((-px*.5,-1.0-py*.0,0)).normalized();base=math.atan2(-py-3.2,-px)
    for j in range(3):
        a=base+(j-1)*1.55+rr(-.25,.25)+(pi if j==1 else 0)*0;o=V((math.cos(a),math.sin(a),0));ht=.95+(1.10,.92,.80)[(j+k)%3];out=(.55,.22,.42)[j]
        S=[V(p) for p in smooth([tuple(c+o*.05+V((0,0,.80))),tuple(c+o*(.05+out*.16)+V((0,0,.80+(ht-.8)*.45))),tuple(c+o*(.05+out*.50)+V((0,0,.80+(ht-.8)*.82))),tuple(c+o*(.05+out)+V((0,0,ht)))],(20,10,5)[LOD])]
        if LOD<2:b.tint=(.05,.06,.05);b.tube('blk',S,.010 if L0 else .012,8)
        ln_=sum((q-p).length for p,q in zip(S[:-1],S[1:]))
        for sd in((1,-1) if L0 else (1,)):
            P=[];uv=[];pv=[];N=[];d0=0
            for i,p in enumerate(S):
                t=(S[min(i+1,len(S)-1)]-S[max(i-1,0)]).normalized();n_=(o*sd-t*o.dot(t)*sd).normalized();w_=t.cross(n_)
                if i:d0+=(S[i]-S[i-1]).length
                for e in(-1,1):P.append(p+n_*.011+w_*e*(.007,.014,.03)[LOD]);N.append(n_);uv.append((k*.13+j*.31,d0));pv.append((d0/2.4,.5,.6,1))
            F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(S)-1)];f=F[0];F=F if (P[f[1]]-P[f[0]]).cross(P[f[2]]-P[f[0]]).dot(N[0])>0 else [f[::-1] for f in F];led(P,F,uv,pv,(.62,.66,.62),True,N)
        ax=(S[-1]-S[-2]).normalized()+o*.35-V((0,0,.05));head(S[-1],ax,CO[(k*2+j*2+(j==2))%6],(1,1,0)[(j+k)%3],rr(.25,.29))
        for z,sd in((.36,1),(.62,-1)):  # leaves of film on a wire
            p=S[int(z*(len(S)-1))];t=(o*.35+V((-o.y,o.x,0))*sd+V((0,0,.55))).normalized();n_=t.cross(V((0,0,1))).normalized();u_=n_.cross(t);N=(9,5,3)[LOD];LL=rr(.27,.33);P=[];uv=[];pv=[];E=(-1,-.5,0,.5,1) if L0 else (-1,0,1)
            for i in range(N+1):
                f=i/N;w_=.105*math.sin(pi*min(1,f**.62))**.8*(1-.35*f)+.002
                for e in E:P.append(p+t*LL*f+n_*w_*e+u_*(.05*abs(e)*(w_/.1)-.10*f*f));uv.append((f,e*.5+.5));pv.append((f,.875,.5,1))
            m=len(E);led(P,[(i*m+e,i*m+e+1,i*m+m+e+1,i*m+m+e) for i in range(N) for e in range(m-1)],uv,pv,(.72,.22,.44) if (j+k)%2 else (.20,.55,.20))
            if L0:
                for s in(0,m-1,m//2):b.tint=(.05,.05,.05);b.raw=True;b.tube('blk',[P[i*m+s] for i in range(N+1)],.0028,4);b.raw=False
# ------------------------------------------------ put together
TR={0:Matrix.Identity(4),1:Matrix.Translation(O)@M.to_4x4()@Matrix.Translation((HX,0,0))@Matrix.Rotation(-REST,4,'Y'),3:Matrix.Translation((0,.05,PZ)),4:Matrix.Identity(4),5:Matrix.Translation((0,.05-.055,TZ))}
name='mariposa';t=0
for i,q in enumerate(B):
    if not q.p:continue
    for ob in q.make(f'{name}{i}'):ob.matrix_world=TR[i];ob['part']=i;t+=sum(len(p.vertices)-2 for p in ob.data.polygons)
print('TRIS',name,LOD,t);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/{name}_{LOD}.blend'))
