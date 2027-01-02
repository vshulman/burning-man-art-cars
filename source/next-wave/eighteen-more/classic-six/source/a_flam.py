# Phoenicopterus Rex, Josh Zubkoff, 2017, after photographs (sizes solved from five of them, 12.2 m high)
from c6lib import *
for n_,m_ in(('stucco',(.785,.779,.778)),('turf',(.052,.137,.061)),('picket',(.757,.72,.637))):MEAN[n_]=m_;mm(n_,(1,1,1),.6)
b=C6();PINK=np.array([.93,.013,.165]);PALE=np.array([.93,.11,.21])
H=pick(.04,.085,.19)
# ---- body: breast, trunk, tail. x forward, y sideways, z up
hs=[hull([(3.70,.40,8.02),(3.90,.44,7.45),(3.86,.42,6.90),(2.44,.52,7.62),(1.95,.93,7.25),(1.9,.90,6.25),(2.5,.45,6.20),(2.1,.70,7.50),(1.7,.5,7.3),(1.8,.55,5.95)],k=.022),
 hull([(1.72,.52,8.0),(2.32,.62,7.28),(.55,.40,8.30),(-1.45,.46,7.58),(1.0,.98,7.45),(-1.4,.90,6.98),(2.05,.88,6.15),(1.0,.97,5.90),(.12,.94,5.84),(-1.45,.84,6.24),(1.9,.45,5.88),(1.0,.5,5.68),(0,.48,5.68),(-.9,.5,5.96),(2.2,.86,7.0)],k=.022),
 hull([(-1.3,.44,7.50),(-2.1,.42,7.14),(-2.88,.26,6.25),(-2.98,.50,5.93),(-1.35,.83,6.20),(-2.0,.74,6.02),(-1.3,.86,6.95),(-2.2,.66,6.82),(-2.0,.35,5.96)],k=.022)]
oct_=lambda c,a,w,t:[(c[0]+t[0]*a*x,w*y,c[1]+t[1]*a*x) for x,y in((1,.52),(.55,1),(-.55,1),(-1,.52))]
S=[((3.02,7.35),.80,.45,(1,.02)),((3.04,8.02),.66,.46,(1,.10)),((2.36,9.22),.47,.40,(.93,.33)),((1.84,10.10),.37,.345,(.98,.17)),((1.86,10.72),.32,.33,(1,-.05)),((2.12,11.33),.30,.33,(.78,-.62)),((2.44,11.66),.36,.37,(.3,-.95))]
S2=np.array(cat([(x,z,a,w,*t) for (x,z),a,w,t in S],16));S2[:,4:]/=np.linalg.norm(S2[:,4:],axis=1,keepdims=True)
from scipy.spatial import cKDTree
def neck(x):  # eight-sided neck swept along its curve, one even skin
    o=np.full(len(x),9.);m=(x[:,0]>1.)&(x[:,0]<4)&(x[:,2]>7.0)&(x[:,2]<12.4);q=x[m]
    if not len(q):return o
    N_=len(S2)-1;q2=q[:,[0,2]];t=cKDTree(S2[:,:2]).query(q2)[1].astype(float);st=np.linalg.norm(np.diff(S2[:,:2],axis=0),axis=1)
    def at(t):k=np.minimum(t.astype(int),N_-1);f=(t-k)[:,None];return S2[k]*(1-f)+S2[k+1]*f,st[k]
    for _ in range(14):
        p,l=at(t);e=q2-p[:,:2];al=-e[:,0]*p[:,5]+e[:,1]*p[:,4];t=np.clip(t+np.clip(.6*al/l,-3,3),0,N_)
    p,l=at(t);e=q2-p[:,:2];al=np.abs(-e[:,0]*p[:,5]+e[:,1]*p[:,4]);u=np.abs((e*p[:,4:]).sum(1))/p[:,2];v=np.abs(q[:,1])/p[:,3];F=np.stack([u,v,(u+v)*.66],1);k=.05;r=(k*np.log(np.exp(np.minimum(F,8)/k).sum(1))-1-.01)*np.minimum(p[:,2],p[:,3]);r=np.maximum(r,al-.05);o[m]=r;return o
nk=[neck]
def ell(c,r,rot=0):
    cs,sn=math.cos(rot),math.sin(rot);c=np.array(c);r=np.array(r)
    def f(x):d=x-c;a=d[:,0]*cs+d[:,2]*sn;e=-d[:,0]*sn+d[:,2]*cs;q=np.stack([a,d[:,1],e],1)/r;l=np.linalg.norm(q,axis=1);return (l-1)*r.min()
    return f
hd=[ell((2.80,0,11.72),(.62,.40,.47),-.15),ell((3.13,0,11.47),(.36,.30,.28),-.5)]
def arc(P,k=.2,n=6):  # scalloped line: every piece bulges outwards
    o=[]
    for p,q in zip(P,P[1:]):
        p,q=np.array(p),np.array(q);d=q-p;nn=np.array([-d[1],d[0]])
        for i in range(n):t=i/n;o.append(tuple(p+d*t-nn*k*4*t*(1-t)*(1 if nn[1]>0 or 1 else -1)))
    return o+[tuple(P[-1])]
W1=[(2.05,7.12),(2.06,6.62)]+arc([(2.02,6.25),(1.66,6.12),(1.26,6.17),(.92,6.27),(.72,6.47),(.55,6.68),(.38,6.90),(.22,7.06),(-.12,6.93),(-.47,6.96),(-.80,6.98),(-1.12,7.02),(-1.42,7.12)],-.22)+[(-1.62,7.3),(-1.50,7.75),(.5,8.6),(1.75,8.3),(2.0,7.6)]
W2=[(2.07,7.5),(2.07,6.96)]+arc([(1.98,6.80),(1.62,6.78),(1.24,6.94),(.96,7.14),(.84,7.42),(.60,7.60),(.36,7.84)],-.22)+[(.20,8.4),(1.0,8.6),(1.75,8.3)]
def poly(P):
    P=np.array(P)
    def f(x):
        q=x[:,[0,2]];d=np.full(len(q),1e9);s=np.ones(len(q));n=len(P)
        for i in range(n):
            a,c=P[i],P[i-1];e=c-a;w=q-a;t=np.clip((w@e)/(e@e),0,1);r=w-e*t[:,None];d=np.minimum(d,(r*r).sum(1));A=q[:,1]>=a[1];B_=q[:,1]<c[1];C_=e[0]*w[:,1]>e[1]*w[:,0];fl=(A&B_&C_)|(~A&~B_&~C_);s[fl]*=-1
        return s*np.sqrt(d)
    return f
p1,p2=poly(W1),poly(W2);cu=lambda a,b_,k=.018:np.maximum(a,b_)+k*np.log1p(np.exp(-np.abs(a-b_)/k))
def body(x):
    d=np.minimum(np.minimum(hs[0](x),hs[1](x)),hs[2](x));t=hs[1](x);tt=np.minimum(t,hs[2](x))
    if not FARL:
        m=(d<.3);y=x[m];e=d[m]
        # the wing only lies on the sides, it runs out on the back
        side=np.clip((np.abs(y[:,1])-.30)/.18,0,1)*.10
        if len(y):e=np.minimum(e,cu(tt[m]-.075*np.clip(side*10,0,1),p1(y)));e=np.minimum(e,cu(tt[m]-.135*np.clip(side*10,0,1),p2(y)));d[m]=e
    k=nk[0](x)
    for q in nk[1:]:k=smin(k,q(x),.05)
    h=smin(hd[0](x),hd[1](x),.16);k=smin(k,h,.16);d=smin(d,k,.06)
    return d
rough=lambda x:.006*np.sin(x[:,0]*9+2*np.sin(x[:,2]*5))*np.sin(x[:,2]*8+1.5*np.sin(x[:,1]*7)) if HQ else 0
def paint(v,g,seed=0):
    f=np.array([fbm(p,.9,3) for p in v]) if not FARL else np.zeros(len(v));f2=np.array([fbm((p[0]*1.2,p[1]*1.2,p[2]*6),1.3,3) for p in v]) if not FARL else 0
    tail=np.clip((-1.5-v[:,0])/.8,0,1);up=np.clip(g[:,2],0,1);k=np.clip(.05+.07*f+.15*up+tail*(.10+.30*np.clip(f2,0,1)),0,.85)[:,None];c=PINK*(1-k)+PALE*k;c=c*(1+.07*f)[:,None] if not FARL else c
    if not FARL:  # worn pale edges, dust in every step, dark streaks down the tail, the joint at the foot of the neck
        vx=np.clip((body(v-g*.11)+.11)/.045-.15,0,1);cv=np.clip((.07-body(v+g*.07))/.045-.2,0,1);n1=np.array([fbm(p,2.3,3) for p in v]);n2=np.array([fbm((p[0]*9,p[1]*9,p[2]*.7),1,3) for p in v]);n3=np.array([fbm(p,5.5,2) for p in v])
        w=np.clip(vx*(.40+1.1*n3),0,.60)[:,None];c=c*(1-w)+np.array([.86,.33,.33])*w
        st=(np.clip((-1.0-v[:,0])/.9,0,1)*np.clip(n2*2.4,0,1)*np.clip(1.2-abs(g[:,2]),0,1)*.55)[:,None];c=c*(1-st)+np.array([.62,.006,.055])*st
        du=np.clip(up*(.14+.34*np.clip(n1+.10,0,1))+.05+.16*np.clip(n1,0,1)+cv*(.30+.5*np.clip(n3+.2,0,1)),0,.62)[:,None];c=c*(1-du)+np.array([.62,.40,.31])*du
        jn=np.clip(1-abs(v[:,2]-8.06-.05*(v[:,0]-3))/.030,0,1)*(v[:,0]>2.1)*.62;c=c*(1-jn[:,None])
    dn=np.clip(-g[:,2]-.3,0,1)[:,None]*.14;c=c*(1-dn)+np.array([.45,.16,.13])*dn*.5;return np.clip(c,.02,1)
EDG=dict(d=0)
v,t,g=mcubes_(lambda x:body(x)+rough(x),(-3.2,-1.35,5.5),(4.1,1.35,12.4),H)
# hatch in the belly, open and dark
cen=v[t].mean(1);addmesh(b,'stucco',v,t,g,paint(v,g))
if not FARL:
    b.tint=(.035,.03,.03);zz=5.655
    f=frame((-.28,0,5.84),(1,0,-.17),(0,-1,0));b.plate('stucco',Polygon([(-.58,-.44),(.50,-.44),(.50,.44),(-.58,.44)]),f,.05)
    b.plate('stucco',Polygon([(.28,-.45),(1.42,-.45),(1.42,.45),(.28,.45)]),frame((0,0,5.668),(1,0,0),(0,-1,0)),.03)
    for p,q in(((.3,0),(1.4,0)),((.85,-.45),(.85,.45)),((.3,-.43),(.85,0)),((.3,.43),(.85,0))):b.tint=(.20,.19,.175);b.bar('frame',V((*p,5.62)),V((*q,5.62)),.06,.06)
    b.tint=(.55,.06,.10)
    for p,q in(((-.60,-.46),(.52,-.46)),((.52,-.46),(.52,.46)),((.52,.46),(-.60,.46)),((-.60,.46),(-.60,-.46))):b.bar('stucco',f(*p,.02),f(*q,.02),.05,.04)
# ---- beak: amber root, black hooked tip, a dark line where the halves meet
BK=[((3.18,11.50),.25,.25,(.42,.90)),((3.36,11.43),.235,.235,(.42,.90)),((3.54,11.33),.225,.215,(.52,.85)),((3.71,11.20),.215,.195,(.66,.75)),((3.84,11.02),.19,.17,(.85,.52)),((3.91,10.83),.15,.135,(.95,.28)),((3.91,10.66),.09,.085,(1,.05)),((3.875,10.55),.035,.03,(1,0))]
Q=cat([(*c,a,w,*t_) for c,a,w,t_ in BK],pick(6,3,1));n=pick(32,16,6);P=[];U=[];C=[];l=0
for i,(x,z,a,w,tx,tz) in enumerate(Q):
    k=math.hypot(tx,tz);tx,tz=tx/k,tz/k
    if i:l+=math.hypot(x-Q[i-1][0],z-Q[i-1][1])
    r=[];c=[];u=[]
    for j in range(n+1):
        t_=2*pi*j/n;ct,st=math.cos(t_),math.sin(t_);gr=0
        ln=abs(ct+.30);s_=1-.05*max(0,1-ln/.10) if HQ or NEAR else 1
        q=V((x+tx*a*ct*s_,w*st*s_,z+tz*a*ct*s_));r.append(q);bl=l+.10*ct
        K_=min(1,max(0,(bl-.50)/.025));am=np.array([.93,.40,.035])*(1-.25*max(0,-ct))*(1+.10*fbm(q,4,3));dk=np.array([.020,.019,.020]);cc=am*(1-K_)+dk*K_
        if ln<.055 and not FARL:cc=cc*.25
        c.append(tuple(cc));u.append((l,t_*.25))
    P.append(r);C.append(c);U.append(u)
b.cgrid('paint',P,U,C)
for sd in(-1,1):  # eye: a steel half ball in a ring of plaster
    o=V((2.97,sd*.392,11.76));nr=V((.10,sd,.10)).normalized()
    if FARL:b.tint=(.45,.45,.45);b.ball('paint',o,.075,6);continue
    b.tint=(.62,.05,.10);b.ring('stucco',o,nr,.105,.028,pick(26,12,6),pick(8,5,3));b.tint=(.60,.60,.60);b.ball('chrome',o-nr*.02,.095,pick(20,10,6));b.tint=(.01,.01,.01);b.ball('paint',o+nr*.05,.042,pick(12,7,4))
# ---- belly frame and the four legs of square steel tube
ST=(.40,.395,.38)
def leg(a,c,w):
    a,c=V(a),V(c);d=(c-a).normalized();u=V((0,0,1)).cross(d).normalized();w_=d.cross(u);b.X=None
    n=pick(14,5,1);P=[];U=[];C=[]
    for e in range(4):
        p0,p1_=[(u*x+w_*y)*w/2 for x,y in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1)))[e]];G=[];g_=[];uv=[]
        for i in range(n+1):
            p=a.lerp(c,i/n);z=p.z;f=fbm((p.x*2,p.y*2+e*3,p.z*.8),1,3);k=min(1,max(0,f*1.6+.12))*.75;cc=tuple(np.array(ST)*(1-k)+np.array([.17,.165,.155])*k);G.append([p+p0,p+p1_]);g_.append([cc,cc]);uv.append([(i/n*(c-a).length,e*w),(i/n*(c-a).length,e*w+w)])
        b.cgrid('paint',G,uv,g_,flip=True,smooth=False)
cx=.85;tops=[(cx+x*.62,y*.48,5.70) for x in(-1,1) for y in(-1,1)];feet=[(cx+x*2.75,y*2.75,.0) for x in(-1,1) for y in(-1,1)]
for a,c in zip(tops,feet):
    leg(a,c,.155);c=V(c)
    if FARL:continue
    b.tint=(.09,.085,.08);b.bx('frame',c+V((0,0,.075)),(.34,.34,.022));d=(V(a)-c).normalized()
    for x in(-1,1):
        for y in(-1,1):b.tint=(.35,.33,.30);b.bolt('frame',c+V((x*.13,y*.13,.086)),(0,0,1),.018,.016,6,.03)
    for q in(.10,.26):b.tint=(.4,.39,.37);b.bolt('frame',c+d*(q+.15)+V((0,-.08 if c.y<0 else .08,0)),(0,-1 if c.y<0 else 1,0),.022,.018)
b.tint=ST
fr=[V(tops[0]),V(tops[2]),V(tops[3]),V(tops[1])]
for p,q in zip(fr,fr[1:]+fr[:1]):
    b.bar('frame',p,q,.10,.12)
if not FARL:
    b.bar('frame',(fr[0]+fr[1])/2,(fr[2]+fr[3])/2,.08,.08);b.bar('frame',(fr[1]+fr[2])/2,(fr[0]+fr[3])/2,.08,.08)
    # rope ladder up to the hatch
    b.tint=(.30,.27,.22);lx=-.28
    for y in(-.16,.16):b.rope([(lx,y,5.8),(lx+.01,y,3),(lx,y,.15)],.011)
    for k in range(18):b.tint=vary((.30,.20,.12));b.rod('wood',(lx,-.2,.35+k*.3),(lx,.2,.35+k*.3+rr(-.015,.015)),.016,pick(8,4,3)) if hasattr(b,'rod') else B.tube(b,'wood',[(lx,-.2,.35+k*.3),(lx,.2,.35+k*.3+rr(-.015,.015))],.016,pick(8,4,3))
# ---- lawn and picket fence, 15 x 13 m, open at one corner behind
X0,X1,Y0,Y1=-6.9,8.4,-6.6,6.6;b.tint=(.060,.155,.075);n=pick(16,8,1)
b.cgrid('turf',[[V((X0+.25+(X1-X0-.5)*i/n,Y0+.25+(Y1-Y0-.5)*j/n,.075+(.014*fbm((i*.7,j*.7,0),1,2) if 0<i<n and 0<j<n else 0))) for j in range(n+1)] for i in range(n+1)],[[((X1-X0)*i/n,(Y1-Y0)*j/n) for j in range(n+1)] for i in range(n+1)],[[tuple(np.array([.055,.145,.064])*(1+.25*fbm((i*.5,j*.5,3),1,2))) for j in range(n+1)] for i in range(n+1)])
if not FARL:
    b.tint=(.03,.07,.035)
    for p,q in(((X0+.25,Y0+.25),(X1-.25,Y0+.25)),((X1-.25,Y0+.25),(X1-.25,Y1-.25)),((X1-.25,Y1-.25),(X0+.25,Y1-.25)),((X0+.25,Y1-.25),(X0+.25,Y0+.25))):b.bar('turf',(*p,.035),(*q,.035),.05,.075)
CW=(.72,.685,.60)
def fence(a,c,skip=(9,9)):
    a,c=V((*a,0)),V((*c,0));d=c-a;L=d.length;d.normalize();o=V((d.y,-d.x,0));f0=frame(a,d,(0,0,1));n=round(L/.152)
    for k in range(n):
        s=(k+.5)*L/n
        if skip[0]<s<skip[1] or s<.12 or s>L-.12:continue
        h=1.06+rr(-.015,.015);z=.05+rr(-.02,.02);w=.072;lean=rr(-.02,.02);b.tint=vary(CW,.07)
        if FARL:
            if k%2:continue
            q=[f0(s-.07,z+.0,.02),f0(s+.07,z,.02),f0(s+.07,z+h*.93,.02),f0(s,z+h,.02),f0(s-.07,z+h*.93,.02)];b.add('picket',q,[(0,1,2,3,4),(4,3,2,1,0)],None,False);continue
        Lx=[(-w/2,0),(w/2,0),(w/2,h-.13),(w/2-.016,h-.105),(w/2-.004,h-.075),(.012,h-.012),(0,h),(-.012,h-.012),(-w/2+.004,h-.075),(-w/2+.016,h-.105),(-w/2,h-.13)] if HQ else [(-w/2,0),(w/2,0),(w/2,h-.10),(0,h),(-w/2,h-.10)]
        F=lambda x,y,t,s=s,z=z,lean=lean:f0(s+x+lean*y,y+z,t+.028)
        # grain along the picket
        if HQ:
            i0=len(b.p.get('picket',[[],[],[]])[2]);b.plate('picket',Polygon(Lx),F,.018);u_=b.p['picket'][2];r1=random.random()*3
            for i in range(i0,len(u_)):u_[i]=(u_[i][1]+r1,u_[i][0]+r1*1.7)
        else:
            P=[F(x,y,.009) for x,y in Lx]+[F(x,y,-.009) for x,y in Lx];m=len(Lx);b.add('picket',P,[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(1,m+1,m+2,2),(0,4,m+4,m)],[(y*1.,x) for x,y in Lx]*2,False)
    segs=[(0,L)] if skip[0]>L else [(0,skip[0]),(skip[1],L)]
    for s0,s1 in segs:
        if s1-s0<.3:continue
        for z in(.30,.84):b.tint=CW;b.bar('picket',f0(s0,z,-.0),f0(s1,z,-.0),.038,.08) if not FARL else b.add('picket',[f0(s0,z-.045,.0),f0(s1,z-.045,0),f0(s1,z+.045,0),f0(s0,z+.045,0)],[(0,1,2,3),(3,2,1,0)],None,False)
        if FARL:continue
        m=max(1,int((s1-s0)/2.4))
        for k in range(1,m):b.tint=(.05,.05,.05);b.bar('frame',f0(s0+(s1-s0)*k/m,.0,.055),f0(s0+(s1-s0)*k/m,.82,.055),.03,.02)
    return f0
fence((X0,Y0),(X1,Y0));fence((X1,Y0),(X1,Y1));fence((X1,Y1),(X0,Y1));fence((X0,Y1),(X0,Y0),(8.4,11.2))
for x,y in((X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1)):  # corner posts
    b.tint=CW;b.bx('picket',(x,y,.74),(.105,.105,1.48))
    if FARL:continue
    b.bx('picket',(x,y,1.495),(.15,.15,.03));b.tube('picket',[(x,y,1.51),(x,y,1.55),(x,y,1.60),(x,y,1.645)],[.066,.058,.03,.006],pick(8,4,4))
# flood lamps in the corners of the lawn, turned up to the bird
LP=[]
for x,y in((7.5,-5.6),(7.5,5.6),(-6.0,-5.6),(-6.0,5.6)):
    o=V((x,y,.30));d=(V((.6,0,7.5))-o).normalized();u=V((0,0,1)).cross(d).normalized();w=d.cross(u);M3=Matrix((u,w,d)).transposed();LP.append((x,y))
    b.tint=(.05,.05,.052);b.bx('frame',o,(.46,.32,.11),M3)
    b.tint=(1,.95,.85);b.bx('lhed',o+d*.06,(.40,.26,.01),M3)
    if FARL:continue
    b.tint=(.05,.05,.05)
    for k in(-1,1):b.bar('frame',o+u*(.25*k),V((x,y,.06))+u*(.25*k),.03,.012)
    b.bar('frame',V((x,y,.066))-u*.27,V((x,y,.066))+u*.27,.05,.012)
    for k in range(6):b.bar('frame',o-d*.055+u*(-.18+k*.072)-w*.14,o-d*.055+u*(-.18+k*.072)+w*.14,.03,.01)
if not FARL:
    for k in range(pick(22,12,0)):b.tint=(.52,.66,.06);x,y=rr(X0+.6,X1-.6),rr(Y0+.6,Y1-.6);b.ball('cloth',(x,y,.09),.033,pick(10,6,4))
import json
if LOD==0:
    L=[]
    for x,y in LP:
        o=np.array([x,y,.35]);d=np.array([.7,0,8.])-o;d/=np.linalg.norm(d);L.append([*o,*d,*(np.array([1.,.95,.95])*1.5)])
    for y in(-2.2,2.2):d=np.array([2.6,0,11.])-[4.2,y,7.6];d/=np.linalg.norm(d);L.append([4.2,y,7.6,*d,.27,.26,.255])
    for y in(-2.6,2.6):
        for o,t_ in(([5.2,y,9.4],[2.6,0,11.5]),([.6,y,9.6],[2.0,0,10.9])):d=np.array(t_)-o;d/=np.linalg.norm(d);L.append([*o,*d,.105,.10,.095])
    json.dump(L,open('out/phoenicopterus-rex_lights.json','w'))
save('phoenicopterus-rex',(b,'body'))
