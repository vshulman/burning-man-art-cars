from artlib import *
b=A();S=.0160
W=lambda x,y,yy=0:V(((x-800)*S,yy,(960-y)*S))
FA,FB=[],[]   # second glass colour per vertex of the stain part, in the same order as its vertices
def secs(K,n,wide=1.0,rs=None,sq=None):  # K: (px,py,half height px, width factor); rings of points around the centre line
    c=np.array([(k[0],k[1],k[2],k[3]) for k in K],float);C=[W(a[0],a[1]) for a in c];out=[]
    for i,p in enumerate(C):
        t=(C[min(i+1,len(C)-1)]-C[max(i-1,0)]).normalized();y=V((0,1,0));u=-y.cross(t).normalized() # u points to the back of the whale when it swims left
        r=c[i][2]*S;out.append([p+u*(math.cos(2*pi*(j+.5*(i%2))/n)*r)+y*(math.sin(2*pi*(j+.5*(i%2))/n)*r*c[i][3]) for j in range(n)])
    return out
def rs(K,k):return[tuple(x) for x in cat(K,k)]
def tris(G,n):
    F=[]
    for i in range(len(G)-1):
        for j in range(n):
            a,c=(i,j),(i,(j+1)%n);d,e=(i+1,j),(i+1,(j+1)%n)
            F+=[(a,c,d),(c,e,d)] if i%2==0 else [(a,e,d),(a,c,e)]
    return F
def lattice(G,F,r,m='stl',tint=(.40,.39,.37),nn=4):
    E={tuple(sorted((f[i],f[(i+1)%3]))) for f in F for i in range(3)};b.tint=tint
    for a,c in E:
        p,q=G[a[0]][a[1]],G[c[0]][c[1]]
        if (p-q).length>.06:b.rod(m,p,q,r*rr(.9,1.1),nn)
G2=[]
def glass(G,F,col):  # flat panes, each with its own bit of the pattern
    for f in F:
        P=[G[i][j] for i,j in f];n=(P[1]-P[0]).cross(P[2]-P[0])
        if n.length<1e-5:continue
        mid=sum(P,V())/3;A_,B_=col(mid,f);b.tint=A_;ou,ov=rr(0,1),rr(0,1);u=(P[1]-P[0]).normalized();v=n.normalized().cross(u);b.add('stain',P,[(0,1,2)],[((p-P[0]).dot(u)*.42+ou,(p-P[0]).dot(v)*.42+ov) for p in P],False);G2.extend([B_]*3)
def orient(G,F,Cn):
    o=[]
    for f in F:
        P=[G[i][j] for i,j in f];n=(P[1]-P[0]).cross(P[2]-P[0]);o.append(f if n.dot(sum(P,V())/3-Cn(f))>0 else f[::-1])
    return o
BODY=[(433,654,.5,1),(436,654,14,1.2),(452,655,29,1.25),(500,657,43,1.2),(560,661,62,1.12),(630,662,79,1.05),(705,660,90,1.02),(780,645,93,1.02),(845,607,99,1.0),(898,556,100,1.0),(932,495,93,1.0),(953,430,76,.98),(967,365,60,.95),(979,300,45,.92),(990,245,33,.9),(999,200,23,.9),(1007,168,14,1.1)]
K=rs(BODY,2);n=16;G=secs(K,n);Cs=[W(k[0],k[1]) for k in K];F=orient(G,tris(G,n),lambda f:sum((Cs[i] for i,j in f),V())/3)
PAL=[(.02,.30,.62),(.0,.45,.55),(.02,.38,.16),(.75,.78,.86),(.05,.10,.55)]
def bc(m,f):
    i=sum(a for a,_ in f)/3/(len(K)-1);j=(sum(c for _,c in f)/3)/n
    ang=math.cos(2*pi*f[0][1]/n);r=random.random()
    if i<.38:  # head: pale panes with teal rows
        A_=(.70,.72,.80) if r<.62 else(.05,.55,.75) if r<.86 else(.04,.35,.14);B_=(.80,.74,.82) if r<.62 else(.02,.25,.60)
        if ang>.8:A_,B_=(.28,.42,.52),(.55,.60,.70)
    elif ang>.72:A_,B_=(.045,.05,.06),(.10,.13,.16)    # the back: dark
    elif ang<.35 and i>.45 and i<.80:  # belly: warm
        A_=random.choice([(.80,.16,.02),(.75,.42,.03),(.10,.45,.14),(.02,.28,.60),(.55,.70,.35),(.65,.05,.02)]);B_=random.choice([(.85,.30,.03),(.05,.38,.55),(.10,.40,.12),(.75,.70,.50)])
    elif i>=.80:A_=random.choice([(.75,.78,.85),(.03,.35,.70),(.05,.08,.45),(.70,.30,.05)]);B_=random.choice([(.60,.70,.85),(.02,.10,.50),(.05,.45,.55)])
    else:A_=random.choice(PAL);B_=random.choice(PAL)
    return A_,B_
glass(G,F,bc);lattice(G,F,.028) if not FAR else None
# small dorsal fin
i=[k for k in range(len(K)) if abs(K[k][0]-932)<30][0];t=(Cs[i+1]-Cs[i-1]).normalized();u=(G[i][0]-Cs[i]).normalized();p=Cs[i]+u*K[i][2]*S*.97
fin=[p-t*.55,p+t*.25,p+u*.55+t*.40];b.tint=(.07,.08,.10)
for s in(1,-1):
    o=[q+V((0,s*.03,0)) for q in fin];b.add('stain',o,[(0,1,2) if s>0 else(2,1,0)],None,False);G2.extend([(.10,.13,.16)]*3)
for a,c in((0,1),(1,2),(2,0)):b.rod('stl',fin[a],fin[c],.03,4,(.4,.39,.37))
# flukes: two thin blades swept back from the stem of the tail
def blade(pts,th,cols,r=.024):  # pts: rows of (leading, trailing) points; builds two skins and a lattice
    up=[];lo=[]
    for a,c,nrm in pts:
        up.append([a,a.lerp(c,.35)+nrm*th,a.lerp(c,.7)+nrm*th*.7,c]);lo.append([a,a.lerp(c,.35)-nrm*th,a.lerp(c,.7)-nrm*th*.7,c])
    for Q,sg in((up,1),(lo,-1)):
        F=[]
        for i in range(len(Q)-1):
            for j in range(3):F+=[((i,j),(i,j+1),(i+1,j)),((i,j+1),(i+1,j+1),(i+1,j))]
        o=[]
        for f in F:
            P=[Q[i][j] for i,j in f];nn=(P[1]-P[0]).cross(P[2]-P[0]);o.append(f if nn.dot(pts[0][2])*sg>0 else f[::-1])
        if cols:glass(Q,o,cols)
        lattice(Q,o,r) if not (FAR and cols) else None
ro=W(1004,172);af=V((.94,0,.34)).normalized();nr=V((-.34,0,.94)).normalized()
def flc(m,f):r=random.random();return ((.05,.05,.40),(.03,.30,.65)) if r<.45 else((.65,.70,.82),(.05,.45,.60)) if r<.7 else((.05,.42,.45),(.03,.10,.50)) if r<.9 else((.55,.35,.08),(.05,.10,.35))
for s in(-1,1):
    y=V((0,s,0));L_=[(0,-.25,1.35),(.55,.25,1.75),(1.15,.85,2.35),(1.75,1.55,2.75),(2.30,2.45,3.15),(2.55,3.25,3.45)]
    blade([(ro+y*(a+.03)+af*l,ro+y*(a+.03)+af*tr,nr) for a,l,tr in L_],.10,flc)
# free flipper on one side, reaching back; the other side stands on a steel leg
a0=W(842,618,-1.15);a1=W(1232,692,-3.9);d=(a1-a0);ch=V((0,0,1)).cross(d).normalized();nn=d.normalized().cross(ch)
rows=[]
for k,w,o in((0,.50,0),(.18,.62,.05),(.38,.60,.10),(.58,.50,.10),(.78,.38,.05),(.92,.24,0),(1.0,.05,-.05)):p=a0+d*k+V((0,0,o+.25*math.sin(k*pi)));rows.append((p+ch*w,p-ch*w,nn))
blade(rows,.13,lambda m,f:random.choice([((.10,.12,.14),(.03,.35,.45)),((.55,.62,.70),(.05,.40,.50)),((.60,.12,.04),(.05,.25,.40))]))
def bundle(P,w,seed=0,m=6):
    if FAR:m=3  # a leg made of many steel tubes
    c=[V(p) for p in P];R=[]
    for i,p in enumerate(c):
        k=w[i];R.append([p+V((math.cos(2*pi*j/m+i*.4)*k,math.sin(2*pi*j/m+i*.4)*k,0)) for j in range(m)])
    lattice(R,tris(R,m),.05 if FAR else .034,tint=(.34,.33,.32),nn=5)
bundle([W(775,700,1.0),W(765,760,1.5),W(752,830,1.95),W(742,900,2.3),W(735,957,2.6)],[.62,.44,.36,.36,.46])
# the calf: open steel in 2016, its glass came later
CK=[(690,628,12,1),(708,650,30,1),(745,705,46,1),(795,765,58,1),(860,825,64,1),(930,868,60,1),(1000,890,50,1),(1065,890,37,.95),(1115,870,25,.9),(1155,843,14,.9),(1180,822,8,1)]
KK=rs(CK,1);m=6 if FAR else 11;Gc=secs(KK,m)
off=V((0,-.75,.0));Gc=[[p+off for p in r] for r in Gc];lattice(Gc,tris(Gc,m),.045 if FAR else .030,tint=(.33,.32,.31))
ro=W(1176,826)+off;af=V((.83,0,.56)).normalized();nr=V((-.56,0,.83)).normalized()
for s in(-1,1):blade([(ro+V((0,s*a,0))+af*l,ro+V((0,s*a,0))+af*tr,nr) for a,l,tr in((0,-.05,.9),(.5,.45,1.35),(1.0,1.05,1.75),(1.25,1.8,2.1))],.05,None,.022)
bundle([W(765,735)+off+V((0,-.4,0)),W(748,830,-1.7),W(738,900,-1.9),W(728,957,-2.1)],[.38,.30,.28,.38]);bundle([W(800,770)+off+V((0,.3,0)),W(806,850,-.1),W(812,955,.1)],[.36,.27,.33])
bundle([W(930,900)+off,W(960,955)+off],[.5,.42])
np.save('out/whale_b'+FAR+'.npy',np.array(G2,np.float32));done(b,'space-whale')
