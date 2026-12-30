from artlib import *
b=A();L,Wd,H,RI=10.0,3.0,3.1,1.95;tl=math.radians(17.9)
WC=[(.42,.30,.17),(.50,.40,.26),(.36,.29,.22),(.55,.50,.43),(.62,.42,.24),(.30,.24,.18),(.46,.44,.41)]
def wt(g=0):c=random.choice(WC);k=rr(.55,1.15);m=sum(c)/3;return tuple((x*(1-g)+m*g)*k for x in c)
# church space: x along the nave (0 is the front gable), y across, z up. It pivots on the bottom edge of its back wall
BK=(L*math.cos(tl)/2,0,.04);X=Matrix.Translation(BK)@Matrix.Rotation(tl,4,'Y')@Matrix.Translation((-L,0,0))
b.X=X
WIN=[1.75+i*2.15 for i in range(4)];WW,W0,W1,WT=.29,.75,1.85,2.35
def cut(a,c,z):  # keep planks out of the windows
    out=[(a,c)]
    for w in WIN:
        if z<W0 or z>WT:continue
        h=WW if z<W1 else WW*(WT-z)/(WT-W1);n=[]
        for p,q in out:
            if q<=w-h or p>=w+h:n.append((p,q));continue
            if p<w-h:n.append((p,w-h))
            if q>w+h:n.append((w+h,q))
        out=n
    return out
def rowp(x0,x1,put,gap=.05):
    x=x0+rr(-.5,0)
    while x<x1:
        l=rr(1.0,2.7)*(2.5 if FAR else 1);a,c=max(x,x0-rr(0,.05)),min(x+l,x1+rr(0,.06));x+=l+.008
        if c-a>.12 and random.random()>gap:put(a,c)
h=.45 if FAR else .142
for s in(-1,1):
    for r in range(int(H/h)):
        z=(r+.5)*h
        def put(a,c):
            for p,q in cut(a,c,z):
                if q-p>.05:b.bx('plk',((p+q)/2,s*(Wd+rr(-.012,.018)),z+rr(-.008,.008)),(q-p,.026,h-rr(.004,.03)),Matrix.Rotation(rr(-.006,.006),3,'Y'),wt())
        rowp(0,L,put,.035)
    sl=math.hypot(Wd,RI);an=math.atan2(RI,Wd);n=int((sl+.38)/h)
    for r in range(n):
        d=r*h+.05;y,z=Wd*(1-0)-0,0;yy=s*(d*math.cos(an));zz=H+RI-d*math.sin(an)+.03
        def put(a,c):b.bx('plk',((a+c)/2,yy,zz+rr(0,.02)),(c-a,h+.012,.024),Matrix.Rotation(-s*an+rr(-.05,.05),3,'X')@Matrix.Rotation(rr(-.006,.006),3,'Z'),wt(.55))
        rowp(-.28,L+.28,put,.05)
for x,sg in((0,-1),(L,1)):
    for r in range(int((H+RI)/h)):
        z=(r+.5)*h;w=Wd if z<H else Wd*(H+RI-z)/RI
        if w<.15:continue
        def put(a,c):b.bx('plk',(x+sg*rr(0,.02),(a+c)/2,z),(.026,c-a,h-rr(.004,.03)),Matrix.Rotation(rr(-.007,.007),3,'X'),wt())
        rowp(-w,w,put,.05)
# frame inside
for i in range(9):
    x=.08+i*(L-.16)/8
    for s in(-1,1):b.bar('plk',(x,s*(Wd-.06),0),(x,s*(Wd-.06),H),.09,.05,tint=(.4,.32,.24));b.bar('plk',(x,s*(Wd-.02),H-.03),(x,0,H+RI-.08),.05,.12,tint=(.4,.32,.24))
    b.bar('plk',(x,-Wd,H),(x,Wd,H),.05,.12,tint=(.36,.29,.22))
for s in(-1,1):b.bx('plk',(L/2,s*(Wd-.02),.05),(L,.10,.12),tint=(.42,.33,.24))
# trim around the pointed windows, coloured glass in the points
for s in(-1,1):
    for w in WIN:
        y=s*(Wd+.045);P=[(w-WW,W0),(w-WW,W1),(w,WT),(w+WW,W1),(w+WW,W0)]
        for i in range(5):p,q=P[i],P[(i+1)%5];b.bar('plk',(p[0],y,p[1]),(q[0],y,q[1]),.05,.075,tint=(.72,.68,.58))
        G=[V((w-WW,s*(Wd+.03),W1)),V((w,s*(Wd+.03),WT)),V((w+WW,s*(Wd+.03),W1)),V((w,s*(Wd+.03),W1+.02))]
        for t,c in(((0,1,3),(.35,.75,.95)),((1,2,3),(.95,.35,.25))):b.tint=c;b.add('sgl',[G[i] for i in t],[(0,1,2)],smooth=False)
mm('sgl',(1,1,1),.2,emit=(1,1,1))
# doors and the little porch gable on the front
b.bx('plk',(-.06,-.42,1.12),(.05,.80,2.2),tint=(.42,.28,.19));b.bx('plk',(-.06,.42,1.12),(.05,.80,2.2),tint=(.40,.27,.18))
for y in(-.86,0,.86):b.bx('plk',(-.09,y,1.12),(.05,.10,2.25),tint=(.35,.23,.16))
b.bx('plk',(-.09,0,2.27),(.05,1.82,.10),tint=(.35,.23,.16))
for z in np.arange(.08,3.3,h):
    for s in(-1,1):
        i=.93 if z<2.3 else 0;o=1.55 if z<2.45 else 1.55*(3.32-z)/.87
        if o-i>.06:b.bx('plk',(-.05+rr(-.01,.01),s*(i+o)/2,z),(.04,o-i,h-.012),tint=wt())
for s in(-1,1):b.bar('plk',(-.12,s*1.78,2.30),(-.12,0,3.42),.26,.05,tint=(.33,.22,.15))
# belfry and spire
rz=H+RI;cx=.95
for f in range(4):
    a=f*pi/2
    for r in range(6):b.bx('plk',(cx+math.cos(a)*.62,math.sin(a)*.62,rz-.50+r*.14),(.03 if f%2==0 else 1.27,1.27 if f%2==0 else .03,.13),tint=wt())
    p=a+pi/4;b.bx('plk',(cx+math.cos(p)*.72,math.sin(p)*.72,rz+.72),(.11,.11,1.0),tint=wt())
b.bx('plk',(cx,0,rz+1.24),(1.45,1.45,.07),tint=(.36,.28,.2));b.bx('plk',(cx,0,rz+.34),(1.3,1.3,.05),tint=(.36,.28,.2))
for f in range(4):  # clapboards on the four sides, closing in towards the tip
    a=f*pi/2;R=Matrix.Rotation(a,3,'Z')
    for z0,z1,r0,r1,n in((rz+1.26,rz+1.75,.82,.46,4),(rz+1.75,rz+4.35,.46,.03,18)):
        if FAR:n=n//4
        for i in range(n):
            k=(i+.5)/n;rad_=r0+(r1-r0)*k;dz=(z1-z0)/n;v=R@V((rad_,0,0));b.bx('plk',(cx+v.x,v.y,z0+(z1-z0)*k),(.026,2*rad_+.03,dz*1.08),R@Matrix.Rotation(-math.atan2(r0-r1,z1-z0),3,'Y'),wt())
for i in range(16):a=2*pi*i/16;b.rod('blk',(cx,-.25,rz+.5),(cx,.25,rz+.5),.02,5) if i==0 else None
# the question mark on the tip, and the white ribbons that curl out of the building
q=[(cx,0,rz+4.30),(cx,0,rz+4.60),(cx+.03,0,rz+4.68)]+[(cx+math.cos(a)*.18,0,rz+4.90+math.sin(a)*.18) for a in np.linspace(math.radians(-50),math.radians(200),11)];b.tint=(.85,.84,.80);b.tube('plain',q,.045,7)
def ribbon(P,w,ax=(0,1,0)):
    c=cat(P,6);G=[[V(p)-V(ax)*w/2,V(p)+V(ax)*w/2] for p in c];b.tint=(.80,.77,.68);b.grid('plain',G,smooth=True);b.grid('plain',G,flip=True,smooth=True)
ribbon([(1.1,.1,rz+.55),(.45,.35,rz+.40),(.05,.7,rz+.75),(.25,.95,rz+1.35),(-.2,1.0,rz+1.85),(-.75,.9,rz+1.75),(-.85,.7,rz+1.35)],.24)
ribbon([(1.3,-.2,rz+.5),(1.9,-.6,rz+.35),(2.6,-.7,rz-.15),(3.0,-.5,rz-.6)],.2)
ribbon([(WIN[2]-.05,-Wd+.2,1.7),(WIN[2]-.2,-Wd-.35,1.75),(WIN[2]-.75,-Wd-.5,1.6),(WIN[2]-1.0,-Wd-.25,1.95)],.24,(0,0,1))
ribbon([(WIN[0]+.05,Wd-.2,1.6),(WIN[0]+.1,Wd+.45,1.5),(WIN[0]-.3,Wd+.75,1.1),(WIN[0]-.6,Wd+.4,.8)],.24,(0,0,1))
random.seed(9)
for i in range(2 if FAR else 7):  # and hang inside, over the benches
    x,y=rr(1,7),rr(-1.8,1.8);ribbon([(x,y,rr(1.5,2.6)),(x+rr(.4,.8),y+rr(-.6,.6),rr(.9,1.9)),(x+rr(1,1.6),y+rr(-.9,.9),rr(1.6,2.7)),(x+rr(1.8,2.4),y+rr(-.9,.9),rr(.8,1.8))],.22)
b.X=None
# prop pole, wrapped in rope
top=X@V((-.02,0,0));ft=V((top.x-1.15,0,0));b.tint=(.52,.48,.42);b.rod('plain',ft,top,.095,10)
for i in range(0 if FAR else 46):p=ft.lerp(top,(i+.5)/46);b.tint=(.42,.38,.32) if i%2 else (.6,.55,.47);b.torus('plain',p,(top-ft),.10,.022,8,4)
# stage under the low end, pulpit and organ block, benches with their question marks
b.bx('plk',(2.55,0,.18),(3.6,3.6,.36),tint=(.45,.18,.10));b.bx('plk',(2.55,0,.37),(3.7,3.7,.03),tint=(.45,.36,.27));b.bx('plk',(1.05,-.9,.92),(.45,.5,1.1),tint=(.24,.07,.06))
for x in(-3.6,-2.5,-1.4,-.3):
    for s in(-1,1):
        y=s*1.25;b.bx('plk',(x,y,.45),(.38,1.7,.05),tint=(.48,.19,.11))
        for z in(.68,.86):b.bx('plk',(x-.2,y,z),(.04,1.7,.12),tint=(.46,.18,.10))
        for q in(-1,1):b.bx('plk',(x-.02,y+q*.87,.52),(.48,.05,1.04),tint=(.42,.16,.09))
        o=V((x,y+s*.90,.62));b.tint=(.80,.66,.42);b.tube('plain',[o+V((-s*math.cos(a)*.10,0,.15+math.sin(a)*.10)) for a in np.linspace(math.radians(170),math.radians(-55),9)]+[o+V((0,0,.03)),o+V((0,0,-.04))],.018,5);b.bx('plain',o+V((0,0,-.12)),(.05,.04,.05))
done(b,'church-trap')
