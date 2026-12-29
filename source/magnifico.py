# El Pulpo Magnifico (2022). +x forward, +y left, +z up, metres. Sizes read off photos 04, 06, 34 and 36 against the truck's wheelbase.
from lib2 import *
random.seed(22); D=math.radians
M.update(aluham=mat('aluham',tex='aluham_c.jpg',orm='aluham_orm.jpg',nor='aluham_n.jpg'),gold=mat('gold',(.80,.56,.22),.34,1,nor='aluham_n.jpg'),ball=mat('ball',(.62,.40,.16),.38,.9))
M['alu']=mat('alu',tex='alumag_c.jpg',orm='alumag_orm.jpg',nor='alumag_n.jpg'); M['steel']=mat('steel',(.62,.62,.60),.48,.7); M['paint']=M['matte']
def tube(s,m,pts,r,n=10,closed=False,cap=True,uvs=1): # lib.tube winds its faces inwards, which bakes dark
    pts=[V(p) for p in pts]; k=len(pts); rs=r if hasattr(r,'__len__') else [r]*k; up=None; P=[];UV=[];l=0
    for i,p in enumerate(pts):
        t=(pts[(i+1)%k]-pts[i-1]) if closed else (pts[min(i+1,k-1)]-pts[max(i-1,0)]); t.normalize()
        if up is None: up=t.orthogonal().normalized()
        up=(up-t*up.dot(t)).normalized(); sd=t.cross(up)
        if i:l+=(p-pts[i-1]).length
        P.append([p+(up*math.cos(2*pi*j/n)+sd*math.sin(2*pi*j/n))*rs[i] for j in range(n)]); UV.append([(l*uvs,j/n*.2) for j in range(n)])
    s.grid(m,P,UV,close_u=closed,close_v=True,flip=True)
    if cap and not closed: s.add(m,P[0],[tuple(reversed(range(n)))],smooth=False); s.add(m,P[-1],[tuple(range(n))],smooth=False)
def rivet(s,m,p,n,r=.011):
    n=V(n).normalized(); u=n.orthogonal().normalized(); w=n.cross(u); p=V(p); s.add(m,[p+n*r*.8]+[p+(u*math.cos(j*2*pi/5)+w*math.sin(j*2*pi/5))*r*1.1 for j in range(5)],[(0,1+j,1+(j+1)%5) for j in range(5)])
B2.tube=tube; B2.rivet=rivet
SIL=[(1,1,1),(.93,.93,.92),(.98,.98,.98),(.86,.86,.86),(1,.97,.91)]; WHT=(.95,.94,.9); BRN=(.24,.12,.08); COP=(.85,.42,.24)
lerp=lambda a,b,t:a+(b-a)*t
# ---------- cookware cladding: S(u,v) in metres -> (point, outward normal)
def surf(f,flip=1,out=None):
    def g(u,v):
        e=.004; p=V(f(u,v)); n=(V(f(u+e,v))-V(f(u-e,v))).cross(V(f(u,v+e))-V(f(u,v-e)))
        n=n.normalized()*flip if n.length>1e-12 else V((0,0,1)); return p,(-n if out is not None and n.dot(out)<0 else n)
    return g
def patch(b,m,S,u0,u1,v0,v1,o,nu=None,nv=None,wave=None,lip=.02,uvs=1.5):
    nu=nu or max(2,int((u1-u0)/.11)+1); nv=nv or max(2,int((v1-v0)/.11)+1); P=[];U=[]; a,c=random.random(),random.random()
    for i in range(nu+1):
        R=[];Q=[]
        for j in range(nv+1):
            u=lerp(u0,u1,i/nu); v=lerp(v0,v1,j/nv); p,n=S(u,v); R.append(p+n*(o+(wave(u-u0,v-v0,i,j) if wave else 0))); Q.append((a+u*uvs,c+v*uvs))
        P.append(R);U.append(Q)
    p,n=S((u0+u1)/2,(v0+v1)/2); i,j=nu//2,nv//2; i=min(i,nu-1); j=min(j,nv-1); fl=(P[i+1][j]-P[i][j]).cross(P[i][j+1]-P[i][j]).dot(n)<0
    b.grid(m,P,U,flip=fl)
    if lip:
        E=[(i,0) for i in range(nu)]+[(nu,j) for j in range(nv)]+[(i,nv) for i in range(nu,0,-1)]+[(0,j) for j in range(nv,0,-1)]
        A=[P[i][j] for i,j in E]; B_=[P[i][j]-S(lerp(u0,u1,i/nu),lerp(v0,v1,j/nv))[1]*lip for i,j in E]; b.grid(m,[A,B_],close_v=True,smooth=False,flip=not fl)
def pan(b,S,u,v,r,o=.02,kind=None,tint=None,m='alu',n=None):
    p,nn=S(u,v); p=p+nn*o; k=kind or random.choice(['plate','plate','bundt','flute','dome','colander','tart']); n=n or (16 if r>.12 else 11); b.tint=tint or random.choice(SIL)
    if k=='plate': b.lathe(m,p,nn,[(-.02,r*.99),(.006,r),(.012,r*.96),(.004,r*.76),(-.004,r*.70),(-.004,r*.3),(.004,r*.26),(.006,0)],n)
    elif k=='tart':
        b.lathe(m,p,nn,[(-.02,r*.99),(.012,r),(.02,r*.93),(.006,r*.84),(.018,r*.66),(.004,r*.5),(.02,r*.32),(.026,r*.16),(.024,0)],n)
    elif k=='dome': b.lathe(m,p,nn,[(-.02,r),(.004,r),(.006,r*.90),(r*.22,r*.78),(r*.38,r*.52),(r*.46,r*.24),(r*.48,0)],n)
    elif k=='colander':
        b.lathe(m,p,nn,[(-.02,r),(.012,r),(.014,r*.90),(.004,r*.80),(r*.10,r*.5),(r*.12,0)],n); t=b.tint; q=nn.orthogonal().normalized(); w=nn.cross(q)
        for ring,c in((.24,6),(.46,11),(.66,16)):
            for i in range(c): a=i*2*pi/c; c_=p+(q*math.cos(a)+w*math.sin(a))*r*ring+nn*(r*np.interp(ring,[0,.5,.8],[.12,.10,.0])+.004); b.add('dark',[c_+(q*math.cos(z)+w*math.sin(z))*r*.05 for z in(0,1.257,2.513,3.77,5.027)],[(0,1,2,3,4)])
    else: # bundt / fluted mould: rippled ring with a chimney
        q=nn.orthogonal().normalized(); w=nn.cross(q); N=24; h=r*(.42 if k=='bundt' else .30); fl=[]
        pr=[(-.02,1,0),(.004,1,0),(.006,.94,0),(h*.6,.84,1),(h,.64,1),(h*.9,.42,1),(h*.35,.28,0),(h*.30,.16,0),(-.01,.14,0)] if k=='bundt' else [(-.02,1,0),(.004,1,1),(h*.5,.80,1),(h*.8,.45,1),(h,.2,0),(h,0,0)]
        P=[[p+nn*(x+(0 if not f else .0))+(q*math.cos(i*2*pi/N)+w*math.sin(i*2*pi/N))*r*(y*(1+f*(.06 if i%2 else -.06))) for x,y,f in pr] for i in range(N)]
        b.grid(m,P,[[(i/N,x) for x,y,f in pr] for i in range(N)],close_u=True)
def cups(b,S,u0,u1,v0,v1,o,sp,m='alu',star=0):
    nu,nv=max(1,round((u1-u0-.03)/sp)),max(1,round((v1-v0-.03)/sp)); r=min((u1-u0)/nu,(v1-v0)/nv)*.42; h=r*(.9 if not star else .4)
    for i in range(nu):
        for j in range(nv):
            p,n=S(u0+.015+(u1-u0-.03)*(i+.5)/nu,v0+.015+(v1-v0-.03)*(j+.5)/nv); p=p+n*o
            if star: # star or heart moulds read as small raised lobes
                q=n.orthogonal().normalized(); w=n.cross(q); N=10; P=[[p+(q*math.cos(a)+w*math.sin(a))*r*1.15*(1 if k%2 else .55)*s+n*z for z,s in((0,1),(h*.8,.72),(h,0))] for k in range(N) for a in[k*2*pi/N]]; b.grid(m,P,close_u=True,smooth=False)
            else:
                q=n.orthogonal().normalized(); w=n.cross(q); N=8; d=[q*math.cos(k*2*pi/N)+w*math.sin(k*2*pi/N) for k in range(N)]
                b.add(m,[p+x*r for x in d]+[p+x*r*.80+n*h*.9 for x in d],[(k,(k+1)%N,(k+1)%N+N,k+N) for k in range(N)]); b.add(m,[p+x*r*.80+n*h*.9 for x in d],[tuple(range(N))],smooth=False)
def tile(b,S,u0,u1,v0,v1,o,kinds=None):
    b.tint=random.choice(SIL); w,h=u1-u0,v1-v0; k=random.choice(kinds or ['cup']*5+['ham']*5+['mini']*2+['cor','cor','flat','flat','pan','pan','pan','star','slot'])
    if k=='ham': patch(b,'aluham',S,u0,u1,v0,v1,o)
    elif k=='flat': patch(b,'alu',S,u0,u1,v0,v1,o)
    elif k in('cor','slot'):
        A=w>h; L=h if A else w; n=max(4,int(L/.035)//2*2)
        f=(lambda u,v,i,j:.016*(1 if j%2 else -1)) if A else (lambda u,v,i,j:.016*(1 if i%2 else -1))
        if k=='slot': patch(b,'dark',S,u0,u1,v0,v1,o-.012,lip=0);
        if k=='slot':
            c=max(3,int(L/.07))
            for q in range(c):
                a=(q+.16)/c; z=(q+.80)/c
                if A: patch(b,'alu',S,u0,u1,lerp(v0,v1,a),lerp(v0,v1,z),o+.012,nv=1,lip=.03)
                else: patch(b,'alu',S,lerp(u0,u1,a),lerp(u0,u1,z),v0,v1,o+.012,nu=1,lip=.03)
        else: patch(b,'alu',S,u0,u1,v0,v1,o+.01,nu=None if A else n,nv=n if A else None,wave=f)
    else:
        patch(b,'aluham' if k=='pan' else 'alu',S,u0,u1,v0,v1,o); t=b.tint
        if k=='pan': pan(b,S,(u0+u1)/2,(v0+v1)/2,min(w,h)*.46,o+.012);
        else: b.tint=t; cups(b,S,u0,u1,v0,v1,o,{'cup':.115,'mini':.075,'star':.15}[k],star=k=='star')
    if min(w,h)>.15:
        b.tint=(1,1,1)
        for a in(.05,.95):
            for c in(.05,.95): p,n=S(lerp(u0,u1,a),lerp(v0,v1,c)); b.rivet('steel',p+n*(o+.002),n,.009)
def clad(b,S,u0,u1,v0,v1,mx=.52,mn=.24,o=.012,kinds=None,skip=None):
    w,h=u1-u0,v1-v0
    if (w>mx or h>mx) and max(w,h)>mn*1.6:
        t=rr(.36,.64)
        if w>=h: m=u0+w*t; clad(b,S,u0,m,v0,v1,mx,mn,o,kinds,skip); clad(b,S,m,u1,v0,v1,mx,mn,o,kinds,skip)
        else: m=v0+h*t; clad(b,S,u0,u1,v0,m,mx,mn,o,kinds,skip); clad(b,S,u0,u1,m,v1,mx,mn,o,kinds,skip)
        return
    if skip and skip((u0+u1)/2,(v0+v1)/2): return
    tile(b,S,u0,u1,v0,v1,o+random.random()*.014,kinds)
def hose(b,pts,r,m='alu',pitch=.032,n=10,amp=.13): # corrugated metal hose
    q=[V(p) for p in pts]; L=[0]
    for i in range(1,len(q)): L.append(L[-1]+(q[i]-q[i-1]).length)
    k=max(4,int(L[-1]/pitch)*2); A=np.array([tuple(p) for p in q]); s=np.linspace(0,L[-1],k); P=[V([np.interp(x,L,A[:,c]) for c in range(3)]) for x in s]
    R=[(np.interp(x/L[-1],np.linspace(0,1,len(r)),r) if hasattr(r,'__len__') else r)*(1+(amp if i%2 else -amp)) for i,x in enumerate(s)]; b.tube(m,P,R,n)
def spike(b,p,d,w,h,side,m='alu',th=.012): # flat sheet tooth
    p,d,s=V(p),V(d).normalized(),V(side).normalized(); n=s.cross(d)*th
    a,c,t=p-s*w,p+s*w,p+d*h; b.add(m,[a+n,c+n,t,a-n,c-n],[(0,1,2),(4,3,2),(1,4,2),(3,0,2),(0,3,4,1)],smooth=False)
def burner(b,c,R,ax=(0,0,1)):
    b.tint=(1,1,1); b.torus('black',c,ax,R,.022,22,6); b.tube('black',[V(c)-V((R,0,0)),V(c)+V((R,0,0))],.012,5); b.tube('black',[V(c)-V((0,R,0)),V(c)+V((0,R,0))],.012,5)

# ================= the octopus stands a little ahead of the middle
X0=.40; oc=empty('octo',(X0,0,0))
H0,H1,RM=5.84,8.20,1.32; H=H1-H0
HP=cat([(0,.80),(.10,.90),(.22,1.03),(.36,1.17),(.50,1.28),(.62,1.32),(.74,1.27),(.85,1.10),(.94,.80),(1.0,.44)],12)
hr=lambda v:float(np.interp(v,HP[:,0],HP[:,1]))
EV,ER,MV,MR=.665,.285,.24,.43
EYA=[22.5+45*k for k in range(8)]
wrap=lambda a:(a+pi)%(2*pi)-pi
def snap(u,z): # pull vertices onto the rim of the eye holes and mouths; returns u,z,hole
    cell=.042
    for k in range(8):
        r=hr(EV); x=wrap(u-D(EYA[k]))*r; y=z-(H0+EV*H); d=math.hypot(x,y)
        if d<ER+cell and d>1e-6:
            s=max(ER,d) if d>ER-cell else 0
            if d<=ER-cell: return u,z,1
            return u+(ER/d-1)*x/r,z+(ER/d-1)*y,0
    for k in range(4):
        r=hr(MV); a=k*pi/2; x=wrap(u-a)*r; y=z-(H0+MV*H); y_=max(0,y); d=math.hypot(x,y_)
        if d<MR+cell and d>1e-6:
            if d<=MR-cell: return u,z,1
            return a+x*MR/d/r,(z+(MR/d-1)*y_ if y>0 else z),0
    return u,z,0
head=B2(); NU,NV=192,50; P=[];Q=[];HO=[]
for i in range(NU):
    R=[];q=[];ho=[]
    for j in range(NV+1):
        u,z,h=snap(2*pi*i/NU,H0+H*j/NV); v=(z-H0)/H; r=hr(v); R.append(V((math.cos(u)*r,math.sin(u)*r,z))); q.append((i/NU*12,j/NV*3.6)); ho.append(h)
    P.append(R);Q.append(q);HO.append(ho)
ok=lambda i,j:not(HO[i][j]or HO[(i+1)%NU][j]or HO[(i+1)%NU][j+1]or HO[i][j+1])
Q.append([(12,q[1]) for q in Q[0]]); P.append(P[0]); HO.append(HO[0])
ok=lambda i,j:not(HO[i][j]or HO[i+1][j]or HO[i+1][j+1]or HO[i][j+1])
head.grid('aluham',P,Q,mask=ok); head.tint=(.55,.55,.55); head.grid('alu',[[p-V((p.x,p.y,0)).normalized()*.03 for p in R] for R in P],Q,flip=True,mask=ok); head.tint=(1,1,1)
hs=surf(lambda u,v:(math.cos(u)*hr(v),math.sin(u)*hr(v),H0+H*v)) # u in radians here
def HS(u,v):
    dv=.01; r=hr(v); d=(hr(min(1,v+dv))-hr(max(0,v-dv)))/((min(1,v+dv)-max(0,v-dv))*H); return V((math.cos(u)*r,math.sin(u)*r,H0+H*v)),V((math.cos(u),math.sin(u),-d)).normalized()
# frame seen through the holes
for k in range(16): u=k*pi/8; head.tube('steel',[V((math.cos(u)*(hr(v)-.07),math.sin(u)*(hr(v)-.07),H0+H*v)) for v in np.linspace(0,1,14)],.013,5)
for v in(0,.44,.88): head.torus('steel',(0,0,H0+H*v),(0,0,1),hr(v)-.06,.016,44,5)
# seams and rivets of the hammered sheets
for k in range(8):
    u=k*pi/4
    for v in np.linspace(.50 if k%2==0 else .04,.86,16 if k%2==0 else 26):
        p,n=HS(u,v)
        if not snap(u,p.z)[2]: head.rivet('steel',p+n*.004,n,.010)
# rims: hose over the top of every eye, flat rim round the mouths
for a in EYA:
    u0=D(a); r=hr(EV); C=[]
    for t in np.linspace(D(-12),D(192),30): u=u0+math.cos(t)*(ER+.025)/r; v=EV+math.sin(t)*(ER+.025)/H; p,n=HS(u,v); C.append(p+n*.035)
    hose(head,C,.030,pitch=.036,n=8)
    C=[HS(u0+math.cos(t)*ER/r,EV+math.sin(t)*ER/H)[0] for t in np.linspace(0,2*pi,36,endpoint=False)]; head.tube('alu',C,.012,5,closed=True)
for k in range(4):
    a=k*pi/2; r=hr(MV); C=[HS(a-MR/r,v)[0] for v in np.linspace(.0,MV,6)]+[HS(a-math.cos(t)*MR/r,MV+math.sin(t)*MR/H)[0] for t in np.linspace(0,pi,24)][1:]+[HS(a+MR/r,v)[0] for v in np.linspace(MV,0,6)][1:]; head.tube('alu',C,.014,6)
# brass platters over the crown, longer points between the eyes, bundt pans and moulds on top
for ring,(v,n,r) in enumerate(((.985,7,.21),(.93,13,.20),(.875,18,.165))):
    for i in range(n):
        u=2*pi*(i+.5*(ring%2))/n+rr(-.03,.03); p,nn=HS(u,v); head.tint=random.choice([(1,1,1),(1.1,1.05,.95),(.85,.8,.7)]); q=r*rr(.92,1.1)
        head.lathe('gold',p+nn*(.03-.007*ring+rr(0,.008)),nn,[(-.03,q),(.0,q),(.006,q*.95),(-.004,q*.88),(.004,q*.80),(-.002,q*.60),(.006,q*.52),(.014,q*.28),(.016,0)],22)
for k in range(8):
    u=k*pi/4
    for v,r,m,kd in((.825,.135,'gold','tart'),(.775,.085,'gold','tart'))+(((.742,.05,'gold','tart'),) if k%2==0 else ()): pan(head,HS,u,v,r,.024,kd,(1,1,1),m,20)
head.tint=(1,1,1); head.lathe('gold',(0,0,H1-.05),(0,0,1),[(0,.50),(.05,.50),(.06,.46),(.05,.0)],36)
Z=H1+.0
for i in range(8):
    u=i*pi/4+.2; c=V((math.cos(u)*.42,math.sin(u)*.42,Z))
    if i%2: # honeycomb brass moulds
        head.tint=(1,1,1); head.lathe('gold',c,(math.cos(u)*.25,math.sin(u)*.25,1),[(0,.105),(.05,.125),(.11,.11),(.17,.065),(.20,.035),(.26,.035),(.26,.0)],9)
    else: pan(head,lambda a,b_,c=c,u=u:(c,V((math.cos(u)*.5,math.sin(u)*.5,1)).normalized()),0,0,.115,.05,'bundt',COP if i%4==0 else (1,1,1),'alu' if i%4 else 'gold')
head.tint=(1,1,1); head.lathe('gold',(0,0,Z),(0,0,1),[(0,.15),(.08,.17),(.16,.13),(.22,.05),(.24,.045),(.24,0)],10); head.tube('black',[(0,0,Z+.2),(0,0,8.50)],.022,7); burner(head,(0,0,8.52),.12)
head.make('body',parent=oc); empty('fire_8',(0,0,8.55),oc)
# eyes: gold balls with a bundt pan iris on six bent rods
for k,a in enumerate(EYA):
    u=D(a); r=hr(EV); n=V((math.cos(u),math.sin(u),0)); e=empty(f'eye_{k}',(n.x*(r+.02),n.y*(r+.02),H0+EV*H-.01),oc); b=B2(); R=.235
    b.lathe('ball',n*.03,n,[(-R*math.cos(t),R*math.sin(t)) for t in np.linspace(.0,pi*.90,20)],30); b.lathe('ball',n*.03,V((0,0,1)),[(-.004,R*1.004),(.004,R*1.004)],36)
    pan(b,lambda q,w,n=n:(n*(.03+R*.83),n),0,0,.115,.012,'bundt',(1,1,1)); b.tint=(1,1,1); b.lathe('dark',n*(.03+R*.96),n,[(.006,.034),(.007,0)],14)
    q=V((0,0,1)); w=n.cross(q)
    for i in range(6): t=i*pi/3+.3; o=q*math.cos(t)+w*math.sin(t); b.tube('steel',[n*-.62+o*.10+q*.06,n*-.35+o*.13+q*.05,n*-.13+o*.13],.010,5)
    b.make(f'eye_{k}',parent=e)
# four jaws: a boat shaped tray with tall sheet teeth
for k in range(4):
    a=k*pi/2; r=hr(.12); e=empty(f'jaw_{k}',(math.cos(a)*(r-.15),math.sin(a)*(r-.15),H0+.30),oc,a); b=B2(); W=.44
    rim=[V((.02+math.cos(t)*.62,math.sin(t)*W,.05*math.cos(t))) for t in np.linspace(-pi/2,pi/2,21)]; c=V((.16,0,-.24)); P=[[rim[i].lerp(c,s)+V((0,0,-.10*math.sin(s*pi))) for s in np.linspace(0,1,8)] for i in range(21)]
    U=[[(i/20*2,s*.8) for s in np.linspace(0,1,8)] for i in range(21)]; b.tint=(.96,.96,.95); b.grid('aluham',P,U,flip=True); b.tint=(.6,.6,.6); b.grid('alu',[[p+V((0,0,.014)) for p in R] for R in P],U); b.tint=(1,1,1); hose(b,rim,.020,pitch=.03,n=7)
    for i in range(7):
        t=D(-66+22*i); p=V((.02+math.cos(t)*.59,math.sin(t)*W*.95,.01)); spike(b,p,(math.cos(t)*.10,math.sin(t)*.10,1),.068,.40-.035*abs(i-3)+rr(-.02,.02),(-math.sin(t)*.62,math.cos(t)*W,0))
    b.tube('steel',[(.1,-.2,-.16),(-.35,-.12,-.26)],.018,6); b.tube('steel',[(.1,.2,-.16),(-.35,.12,-.26)],.018,6); b.make(f'jaw_{k}',parent=e)
# ================= eight arms (counted from 01, 34 and 36)
Rr=[(0,.36),(.7,.345),(1.5,.31),(2.3,.265),(3.0,.225),(3.7,.195),(4.3,.165),(5.0,.12),(5.8,.078),(6.4,.055)]
for k in range(8):
    az=D(22.5+45*k); lo=k%2; j=lambda s:rr(-s,s); e=empty(f'arm_{k}',(math.cos(az)*.62,math.sin(az)*.62,5.10),oc,az); b=B2()
    K=[(0,0,-.02),(.42,0,.06),(.86,0,.08),(1.26,j(.03),-.07),(1.52,j(.05),-.40),(1.62,j(.06),-.84),(1.70,j(.06),-1.32),(1.86,j(.06),-1.74),(2.16,j(.05),-1.98),(2.50,j(.05),-1.92),(2.72,j(.05),-1.60),(2.80,j(.04),-1.12),(2.83,j(.04),-.62)]
    if lo: K=[(x*(1 if i<4 else 1.05),y,z-(.0 if i<5 else .20)+(.0 if i<11 else -.12)) for i,(x,y,z) in enumerate(K)]
    C=[V(p) for p in cat(K,8)]; L=[0]
    for i in range(1,len(C)): L.append(L[-1]+(C[i]-C[i-1]).length)
    LT=L[-1]; A=np.array([tuple(p) for p in C]); sc_=LT/6.4; rad=lambda s:float(np.interp(s/sc_,[a for a,_ in Rr],[a for _,a in Rr])); at=lambda s:V([np.interp(s,L,A[:,c]) for c in range(3)])
    def fr(s): t=(at(min(LT,s+.06))-at(max(0,s-.06))).normalized(); y=V((0,1,0)); y=(y-t*y.dot(t)).normalized(); return at(s),t,y,t.cross(y)
    def arm(s,w,o=0,fr=fr,rad=rad,LT=LT):
        s=max(0,min(LT,s)); p,t,y,z=fr(s); r=rad(s); a=w; n=y*math.cos(a)+z*math.sin(a); return p+n*r
    # black pipe stub at the shoulder and a smooth steel collar
    p,t,y,z=fr(0); b.tint=(1,1,1); b.lathe('black',(-.16,0,-.02),(1,0,.1),[(0,.33),(0,.375),(.34,.375),(.34,.33)],30); b.lathe('dark',(-.15,0,-.02),(1,0,.1),[(.02,.30),(.20,.30),(.20,0)],24,)
    b.tint=(1,1,1); b.lathe('alu',(.20,0,.02),(1,0,.12),[(0,.36),(0,.405),(.03,.415),(.05,.405),(.26,.40),(.28,.41),(.30,.40),(.30,.35)],34)
    s=.50
    while s<LT*.985:
        r=rad(s); ln=min(LT-s,(rr(.34,.52) if s<3.9 else rr(.40,.7))*(1 if s<3.4 else .9)); s1=s+ln; cir=2*pi*rad((s+s1)/2)
        n=3 if r>.27 else 2 if r>.15 else 1; ph=rr(0,2*pi); fine=s>LT*.62
        S=lambda u,v,arm=arm:( (lambda p,q:(p,(p-q).normalized()))(arm(u,v/RR),fr(max(0,min(LT,u)))[0]) )
        RR=rad((s+s1)/2)
        for i in range(n):
            kd=['ham']*7+['flat','cor'] if fine else ['cup']*4+['ham']*6+['mini','cor','star','pan','pan','flat','slot']
            a0,a1=(ph+2*pi*i/n)*RR,(ph+2*pi*(i+1)/n)*RR; nv=None; o=.010+.008*i
            tile(b,S,s-.02,s1+.015,a0-(.01 if n>1 else 0),a1+(.01 if n>1 else 0),o,kd)
        if random.random()<.55: pan(b,S,s1,rr(0,2*pi)*RR,min(.13,r*.55),.035)
        b.tint=(1,1,1)
        if random.random()<.45: # clamp band
            q,t,_,_=fr(s1); b.lathe('alu',q,t,[(-.025,rad(s1)+.01),(-.022,rad(s1)+.034),(.022,rad(s1)+.034),(.025,rad(s1)+.01)],26)
        s=s1
    q,t,_,_=fr(LT); b.lathe('alu',q-t*.02,t,[(-.1,.06),(0,.062),(.01,.045),(.10,.042),(.10,.0)],14); tip=q+t*.22; b.tube('black',[q,tip],.014,6); burner(b,tip,.125,t); empty(f'fire_{k}',tip+V((0,0,.03)),e)
    b.make(f'arm_{k}',parent=e)
# ================= neck and lattice tower
t=B2(); P3=lambda u,r,z:V((math.cos(u)*r,math.sin(u)*r,z)); t.tint=(1,1,1)
t.torus('steel',(0,0,5.93),(0,0,1),.80,.03,44,8); t.torus('steel',(0,0,5.45),(0,0,1),.98,.022,40,6)
for i in range(16):
    u=(i+.5)*pi/8; t.tint=(.9,.9,.9); hose(t,[P3(u,.76,5.95),P3(u,1.0,5.18)],.055,pitch=.05,n=9); t.tint=(1,1,1)
    if i%2==0: t.tube('steel',[P3(u,.86,5.93),P3(u+.0,1.52,5.42)],.013,5) # stay rods to the shoulders
for i in range(8): # upturned scoops on the collar (34)
    u=i*pi/4; t.tint=(1,1,1); t.lathe('alu',P3(u,1.02,5.52),(math.cos(u),math.sin(u),.15),[(-.08,.05),(.0,.06),(.07,.095),(.08,.085),(.0,.045),(-.02,0)],16); spike(t,P3(u+.2,.92,5.62),(math.cos(u)*.3,math.sin(u)*.3,1),.05,.24,(-math.sin(u),math.cos(u),0))
t.tint=(1,1,1); RG=[(5.20,1.12),(4.80,1.42),(4.35,1.55),(3.90,1.52),(3.48,1.30)]; NN=16
for z,r in RG:
    C=[P3(i*2*pi/NN,r,z) for i in range(NN)]; t.tube('steel',C,.024,6,closed=True)
for i in range(NN):
    u=i/NN*2*pi; w=2*pi/NN
    for a in range(len(RG)-1):
        p,q,p2,q2=P3(u,RG[a][1],RG[a][0]),P3(u,RG[a+1][1],RG[a+1][0]),P3(u+w,RG[a][1],RG[a][0]),P3(u+w,RG[a+1][1],RG[a+1][0]); t.tube('steel',[p,q],.017,6)
        t.tube('steel',[p,q2] if (i+a)%2 else [p2,q],.014,5)
        if i%4==1: t.tube('steel',[p,P3(u,.45,RG[a+1][0])],.012,5)
    if i%2==0: t.tube('steel',[P3(u,.42,5.95),P3(u,.46,4.6),P3(u,.42,3.45)],.017,5)
for z in(5.6,4.9,4.2): t.torus('steel',(0,0,z),(0,0,1),.45,.016,26,5)
for z in(4.80,4.35):
    for i in range(8): u=(i+.5)*pi/4; t.tube('steel',[P3(u,.45,z),P3(u,1.44,z)],.014,5)
t.tint=(1,1,1); t.tube('dark',[(0,0,3.4),(0,0,5.9)],.10,12); t.lathe('dark',(0,0,4.0),(0,0,1),[(0,0),(0,.30),(.55,.30),(.55,0)],20)
for i in range(9): # gas hose to every burner
    u=D(22.5+45*i); r=.55 if i<8 else 0; t.tube('dark',[V(x) for x in cat([P3(u,.25,3.3),P3(u+.1,.5,3.9),P3(u,.62,4.6),P3(u,r,5.1)],6)],.016,5)
def speaker(p,rz):
    t.X=T(p,rz); t.tint=(1,1,1); t.box('dark',(0,0,0),(.42,.44,.72),bev=.04); t.tint=(.42,.42,.42); t.box('steel',(.212,0,0),(.01,.38,.64),bev=.004); t.X=None
for x in(1.22,-1.22):
    for y in(.92,-.92): speaker((x,y,3.82),0 if x>0 else pi)
t.make('t',parent=oc)
# ================= truck, platform, pillars
b=B2(); b.tint=(1,1,1); FX0,FX1,ZP=-2.52,1.92,3.36
for y in(-.42,.42): b.box('dark',(-.3,y,.72),(6.8,.09,.20))
for x in(-3.2,-2.6,-1.2,0,1.0,2.4): b.box('dark',(x,0,.70),(.10,.9,.14))
for x in(1.94,-1.94): b.tube('dark',[(x,-.85,.39),(x,.85,.39)],.055,10)
b.lathe('dark',(-1.94,-.16,.39),(0,1,0),[(0,.06),(.06,.17),(.26,.17),(.32,.06)],16); b.lathe('dark',(-.2,-.75,.62),(1,0,0),[(0,0),(0,.2),(.7,.2),(.7,0)],18); b.box('dark',(-.75,0,.66),(1.6,.5,.25))
b.tint=(.8,.8,.8); b.box('alu',(-1.1,0,1.075),(4.6,2.06,.07)); b.tint=(1,1,1); b.box('dark',(-1.1,0,.99),(4.6,2.0,.12)); b.box('dark',(-3.2,0,1.05),(1.2,1.9,.06)) # low black tail deck
# platform frame that carries the octopus
b.tint=(.55,.55,.55)
for y in(-1.08,0,1.08): b.box('steel',((FX0+FX1)/2,y,ZP),(FX1-FX0,.07,.09))
for x in(FX0,-1.45,-.3,.75,FX1): b.box('steel',(x,0,ZP),(.07,2.2,.09))
for i in range(12): x=lerp(FX0,FX1,(i+.5)/12); b.tube('steel',[(x,-1.06,ZP+.02),(x+.18,1.06,ZP+.02)],.012,5)
for sy in(-1,1):
    for x in(-2.42,-1.85,.72,1.18): b.box('steel',(x,sy*1.0,2.22),(.06,.06,2.24))
    b.tube('steel',[(1.2,sy*1.0,2.4),(1.9,sy*1.0,3.34)],.028,7)
# side walls: two clad pillars whose tops spread into arches (04, 06, 36)
def wall(sy):
    y=sy*1.09
    def edge(z,x0,x1,l,r,zt=3.36,h=.72): # pillar spreading left by l and right by r near the top
        k=max(0,(z-(zt-h))/h); f=1-math.sqrt(max(0,1-min(1,k)**2)); return x0-l*f,x1+r*f
    for x0,x1,l,r in((-2.50,-1.78,.0,.62),(.66,1.26,.52,.66)):
        S=surf(lambda u,v,x0=x0,x1=x1,l=l,r=r:(lambda e:(lerp(e[0],e[1],u),y,v))(edge(min(v,3.359),x0,x1,l,r)))
        SS=lambda u,v,S=S:(S(u,v)[0]+V((0,0,0)),V((0,sy,0)))
        zs=[1.12]
        while zs[-1]<3.0: zs.append(min(3.36,zs[-1]+rr(.26,.42)))
        zs[-1]=3.36
        for i in range(len(zs)-1):
            a,c=zs[i],zs[i+1]; e=edge((a+c)/2,x0,x1,l,r); w=e[1]-e[0]; wv=lambda u,v:0
            n=max(1,round(w/.42)); cut=[0]+sorted(q/n+rr(-.05,.05) for q in range(1,n))+[1]
            for q in range(n):
                u0,u1=cut[q],cut[q+1]; o=.02+rr(0,.014); km=random.choice(['ham','ham','cupm','cupm','pan','pan','cor'])
                # u is a fraction of the width here, so scale the pieces by hand
                Sw=(lambda S,w:lambda u,v:(S(u/w,v)[0],V((0,sy,0))))(S,w)
                b.tint=random.choice(SIL); patch(b,'aluham' if km in('ham','pan') else 'alu',Sw,u0*w,u1*w,a,c,o,nu=5,nv=5,lip=.04)
                if km=='cupm': cups(b,Sw,u0*w,u1*w,a,c,o,.11)
                if km=='pan': pan(b,Sw,(u0+u1)/2*w,(a+c)/2,min((u1-u0)*w,c-a)*.48,o+.015)
        for _ in range(7): # loose moulds and lids layered on top
            z=rr(1.3,3.2); e=edge(z,x0,x1,l,r); w=e[1]-e[0]; Sw=lambda u,v,S=S:(S(u,v)[0],V((0,sy,0))); pan(b,Sw,rr(.12,.88),z,rr(.07,.14),.055)
        b.tint=(.9,.9,.9)
        for s_ in(0,1): # edge trim gives the wall depth
            E=[V((edge(z,x0,x1,l,r)[s_],y,z)) for z in np.linspace(1.12,3.35,24)]; b.grid('alu',[[p+V((0,sy*.02,0)) for p in E],[p-V((0,sy*.20,0)) for p in E]],flip=(s_==0)==(sy>0)); b.tube('alu',[p+V((0,sy*.02,0)) for p in E],.016,6)
        E=[[V((lerp(*edge(z,x0,x1,l,r),q),y-sy*.20,z)) for q in np.linspace(0,1,6)] for z in np.linspace(1.12,3.35,18)]; b.tint=(.6,.6,.6); b.grid('alu',E,flip=sy<0)
    # hanging hook of moulds in the middle of the arch
    b.tint=(1,1,1); C=cat([(-.42,y,3.30),(-.50,y,3.05),(-.38,y,2.84),(-.22,y,2.92),(-.24,y,3.06)],6); hose(b,C,[.10,.11,.10,.08,.05],pitch=.05); Sm=lambda u,v:(V((-.30,y,v)),V((0,sy,0)))
    for z,r in((2.62,.12),(2.42,.10),(2.24,.12)): pan(b,Sm,0,z,r,.03,'dome')
    b.tint=(1,1,1); b.tube('steel',[(-.30,y,2.9),(-.30,y,1.12)],.018,6)
    # low band of muffin tins with brass and copper moulds under a black hoop (11)
    Sb=lambda u,v:(V((-1.72+u,y,1.12+v)),V((0,sy,0)))
    for i in range(3): b.tint=SIL[i]; patch(b,'alu',Sb,i*.46,i*.46+.45,.02,.34,.02,nu=1,nv=1,lip=.05); cups(b,Sb,i*.46,i*.46+.45,.02,.34,.02,.09)
    for u in(.32,1.06): pan(b,Sb,u,.40,.20,.035,'plate',(1,1,1)); pan(b,Sb,u,.38,.105,.055,'bundt',(1,.95,.9),'gold')
    pan(b,Sb,.69,.50,.13,.05,'flute',(1,.62,.45),'gold')
    b.tint=(1,1,1); b.tube('black',[V((-1.03+math.cos(a)*.70,y+sy*.03,1.14+math.sin(a)*1.02)) for a in np.linspace(0,pi,26)],.022,8)
    for x in(-1.4,-1.03,-.66): b.tube('steel',[(x,y,1.5),(x,y,1.14+math.sqrt(1-((x+1.03)/.70)**2)*1.0)],.008,5)
    b.tube('steel',[(-1.66,y,1.72),(-.42,y,1.72)],.010,5)
    # rear rail
    for z in(1.35,1.6,1.9): b.tube('black',[(-2.55,sy*1.0,z),(-3.05,sy*1.0,z)],.014,5)
    for x in(-2.62,-2.8,-3.05): b.tube('black',[(x,sy*1.0,1.1),(x,sy*1.0,1.9)],.016,5)
for sy in(-1,1): wall(sy)
# canopy brow, copper lamp mould and the name board over the driver
b.tint=(1,1,1); BR=[[V((lerp(1.72,2.34,f)+.10*math.cos(g*pi/2),g*1.06,2.80-.34*abs(g)**2.6-.12*f**2+.05*math.sin(f*pi))) for f in np.linspace(0,1,7)] for g in np.linspace(-1,1,29)]
UV=[[(g*1.6,f*.9) for f in np.linspace(0,1,7)] for g in np.linspace(-1,1,29)]; b.grid('aluham',BR,UV,flip=True); b.tint=(.6,.6,.6); b.grid('alu',[[p-V((0,0,.02)) for p in R] for R in BR],UV); b.tint=(1,1,1); hose(b,[R[-1] for R in BR],.028,pitch=.04,n=8)
SB=lambda u,v:(V((2.02+.10*math.cos(u*pi/2.1),u,2.84-.34*abs(u/1.06)**2.6)),V((.45,.35*u,1)).normalized())
for u in(-.82,-.58,-.33,.33,.58,.82): pan(b,SB,u,0,.14,.02)
for sy in(-1,1):
    for f in range(3): hose(b,cat([(2.36,sy*(.55+.14*f),2.60-.03*f),(2.40,sy*(.80+.10*f),2.52-.07*f),(2.30,sy*(1.02+.05*f),2.30-.12*f)],5),[.04,.045,.02],pitch=.035,n=7)
pan(b,lambda u,v:(V((2.24,0,2.86)),V((1,0,.12)).normalized()),0,0,.17,.02,'flute',COP,'gold')
SX,SW=2.10,.64; zc=lambda y:3.02+.12*(1-(y/SW)**2)
def board(x,o,h0,h1,m,tint):
    b.tint=tint; P=[[V((x,y*(1+.10*(h-h0)/(h1-h0)),zc(y)+h)) for h in(h0,h1)] for y in np.linspace(-SW-o,SW+o,25)]; b.grid(m,P); return P
P=board(SX,.045,-.035,.345,'alu',(1,1,1)); b.grid('alu',[[p-V((.16,0,0)) for p in R] for R in P],flip=True)
for E in([R[0] for R in P],[R[1] for R in P]): b.grid('alu',[[p,p-V((.16,0,0))] for p in E]); b.tube('alu',E,.016,6)
for R in(P[0],P[-1]): b.tube('alu',R,.016,6); b.grid('alu',[[p,p-V((.16,0,0))] for p in R])
board(SX+.004,0,0,.31,'matte',(.035,.032,.03)); b.tint=(1,1,1)
f=bpy.data.curves.new('tx','FONT'); f.body='EL PULPO MAGNIFICO'; f.size=.2; f.align_x='CENTER'; f.extrude=.0; f.offset=.010; f.resolution_u=2; o=bpy.data.objects.new('tx',f); sc.collection.objects.link(o); bpy.context.view_layer.update(); me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
w_=max(abs(v.co.x) for v in me.vertices); h_=max(v.co.y for v in me.vertices); vs=[]
for v in me.vertices: y=v.co.x/w_*SW*.94; g=v.co.y/h_; vs.append((SX+.012,y*(1+.10*(.1+.8*g)),zc(y)+.04+.23*g))
b.tint=(1.25,1.1,1.1); M['redp']=mat('redp',(.80,.03,.02),.5,0); fs=[tuple(p.vertices) for p in me.polygons]; q=[V(vs[i]) for i in fs[0]]; fs=fs if (q[1]-q[0]).cross(q[2]-q[0]).x>0 else [f_[::-1] for f_ in fs]; b.add('redp',vs,fs,smooth=False); bpy.data.objects.remove(o); b.tint=(1,1,1)
# white headboard with mesh, behind the seats (08, 27)
b.tint=WHT
for y in(-1.0,-.34,.34,1.0): b.box('matte',(1.36,y,1.72),(.07,.09,1.24),bev=.01)
for z in(1.14,2.30): b.box('matte',(1.36,0,z),(.075,2.09,.10),bev=.01)
b.box('matte',(1.36,0,1.32),(.05,2.0,.34),bev=.005); b.tint=(1,1,1)
for i in range(40): y=-.98+i*.05; b.tube('steel',[(1.36,y,1.5),(1.36,min(.98,y+.26),2.26)],.004,3,cap=False); b.tube('steel',[(1.36,y,2.26),(1.36,min(.98,y+.26),1.5)],.004,3,cap=False)
# propane: white tanks, black manifold with one valve per burner (25)
def tank(x,y,r,h):
    b.tint=WHT; b.lathe('matte',(x,y,1.12),(0,0,1),[(0,r*.86),(.06,r*.86),(.07,r*.93),(.14,r),(h*.80,r),(h*.90,r*.88),(h*.97,r*.55),(h,.05),(h,0)],30)
    P=[[V((x+math.cos(a)*r*.52,y+math.sin(a)*r*.52,1.12+h*z)) for z in(.95,1.10)] for a in np.linspace(.5,2*pi-.5,20)]; b.grid('matte',P); b.grid('matte',[[V((x,y,p.z)).lerp(p,.96) for p in R] for R in P],flip=True); b.tint=(1,1,1); b.lathe('brass',(x,y,1.10+h),(0,0,1),[(0,.03),(.07,.03),(.08,.045),(.11,.045),(.11,0)],10); b.tube('black',[(x,y,1.2+h),(x,0,2.58)],.018,6)
for x,y in((-.10,-.62),(-.10,.62),(-.88,-.60),(-.88,.60),(-1.55,0)): tank(x,y,.33,1.12)
b.tube('black',[(-1.9,0,2.58),(.45,0,2.58)],.034,8)
for i in range(9): x=-1.75+i*.26; b.tube('black',[(x,0,2.58),(x,0,3.30)],.022,7); b.box('dark',(x,.05,2.86),(.10,.13,.12),bev=.01); b.box('brass',(x,0,2.76),(.07,.07,.07),bev=.01); b.lathe('brass',(x,0,2.98),(0,0,1),[(-.03,.03),(0,.04),(.03,.03)],8)
b.tint=(1.1,1.1,1.1); b.box('alu',(-2.05,-.55,1.62),(.5,.8,.95),bev=.02); b.box('alu',(-2.75,.45,1.42),(.42,.5,.60),bev=.02); b.tint=(.85,.04,.03)
for sy in(-1,1): b.lathe('matte',(-2.72,sy*.86,1.12),(0,0,1),[(0,.085),(.42,.085),(.47,.04),(.52,.03),(.52,0)],16)
# driver's open cab: two grey seats, black dash, steering wheel
for y in(-.52,.52):
    b.tint=(.36,.36,.39); b.box('cloth_' if 0 else 'matte',(1.90,y,1.20),(.54,.52,.15),bev=.05); b.box('matte',(1.62,y,1.62),(.15,.50,.74),Matrix.Rotation(-.16,3,'Y'),.05); b.tint=(.07,.07,.07); b.box('matte',(1.565,y,1.62),(.10,.54,.70),Matrix.Rotation(-.16,3,'Y'),.04)
    b.box('matte',(1.88,y,1.05),(.5,.44,.16),bev=.03); b.tint=(.33,.33,.36); b.box('matte',(1.555,y,2.10),(.11,.28,.2),Matrix.Rotation(-.16,3,'Y'),.04)
b.tint=(1,1,1); b.box('dark',(1.98,0,.99),(1.3,1.9,.06)); b.tint=(.10,.10,.10); b.box('matte',(2.82,0,1.40),(.36,1.76,.30),bev=.07); b.box('matte',(2.70,.52,1.60),(.24,.46,.16),bev=.05); b.box('matte',(1.95,0,1.16),(.5,.30,.24),bev=.04)
b.tint=(1,1,1); st=empty('steer',(2.44,.52,1.56)); w=B2(); ax=V((-.72,0,.70)).normalized(); w.torus('black',(0,0,0),ax,.215,.018,28,7); w.lathe('black',(0,0,0),ax,[(-.03,.07),(.01,.06),(.02,0)],14); q=ax.orthogonal().normalized(); z=ax.cross(q)
for i in range(3): a=i*2*pi/3+pi/2; w.tube('black',[(0,0,0),(q*math.cos(a)+z*math.sin(a))*.21],.014,5)
w.make('steer',parent=st); b.tube('black',[(2.44,.52,1.56),(2.72,.52,1.30)],.03,8)
# ================= side pods: half barrels of bakeware, a nose cone in front, swept up at the back
def bracket(sy): # curved post from the canopy down to the deck beside the seat (01, 09)
    C=cat([(2.16,sy*1.03,2.52),(1.90,sy*1.07,2.42),(1.66,sy*1.07,2.14),(1.56,sy*1.05,1.72),(1.54,sy*1.05,1.10)],8); b.tint=(1,1,1); hose(b,C,[.05,.10,.12,.085,.07],pitch=.05,n=11)
    for i in(8,12,16,20): p=V(C[i]); pan(b,lambda u,v,p=p:(p+V((0,sy*.09,0)),V((.2,sy,0)).normalized()),0,0,.105-.002*i,.02,'dome')
for sy in(-1,1): bracket(sy)
def pod(sy):
    XA,XB=2.42,-3.08
    def sh(x,a): # a 0 bottom inner .. 1 top inner
        lo=lerp(.17,.86,max(0,(-1.7-x)/1.38)**1.7) if x<-1.7 else .17; hi=1.11; k=1
        if x>1.55: k=math.sqrt(max(0,1-((x-1.55)/.87)**2)); m=.56; lo=lerp(m,lo,k); hi=lerp(m,hi,k)
        t=pi*(a-.5); zc_=(lo+hi)/2; return V((x,sy*(1.03+.40*(.25+.75*k)*k**.3*max(0,math.cos(t))**.75),zc_+math.sin(t)*(hi-lo)/2))
    AL=1.30; S0=surf(lambda u,v:sh(XA-u,min(1,max(0,v/AL))),1,V((0,sy,0)))
    c0=lambda x:XA-x
    b.tint=(1,1,1)
    segs=[(2.30,1.42),(1.42,.42),(-.32,-1.24),(-1.24,-2.10),(-2.10,-2.98)]
    for x0,x1 in segs:
        clad(b,S0,c0(x0),c0(x1),.03,AL-.02,.44,.22,.010,['cup']*5+['ham']*4+['mini']*2+['cor','pan','pan','slot','star','flat'] if x0<2 else ['ham','ham','flat','pan','cor'])
        for x in(x0,x1): b.tube('alu',[S0(c0(x),v)[0] for v in np.linspace(.01,AL-.01,16)],.022,6)
    # inside skin so you cannot see through the pod
    for x0,x1 in((2.40,.42),(-.32,-3.06)): b.tint=(.35,.35,.35); G=[[S0(c0(x),v)[0]-S0(c0(x),v)[1]*.012 for v in np.linspace(0,AL,14)] for x in np.linspace(x0,x1,24)]; b.grid('alu',G,flip=sy>0); b.tint=(1,1,1)
    pan(b,lambda u,v:(V((2.40,sy*1.10,.56)),V((1,sy*.25,0)).normalized()),0,0,.13,-.02,'dome'); pan(b,S0,c0(1.62),.62,.20,.03,'tart')
    # studded bumper skirt from the pod to the fish
    P=[[V((x,sy*(1.02+.10*math.sin((x-2.2)/1.35*pi)),z)) for z in(.20,.52)] for x in np.linspace(1.6,3.62,14)]; b.tint=(.95,.93,.9); b.grid('alu',P,flip=sy>0); b.tint=(1,1,1)
    for q in(0,1): b.tube('alu',[R[q] for R in P],.022,7)
    for i in range(6): p=P[2+2*i][0].lerp(P[2+2*i][1],.5); pan(b,lambda u,v,p=p:(p,V((0,sy,0))),0,0,.075,.012,'dome')
    b.grid('alu',[[R[1],R[1]-V((0,sy*.35,0))] for R in P],flip=sy<0)
    # boarding steps in the gap, inside a tube cage (10)
    for z,d in((.42,.26),(.74,.18)): b.tint=(.9,.9,.9); b.box('alu',(.05,sy*(1.02+d/2),z),(.70,d,.04),bev=.01)
    b.box('alu',(.05,sy*1.04,.58),(.70,.03,.30),bev=.005); b.tint=(1,1,1)
    for v in(.14,.62,1.16): b.tube('steel',[S0(c0(.42),v)[0],S0(c0(-.32),v)[0]],.018,6)
    # white grab rails
    b.tint=(1,1,1)
    for x in(.42,-.32): b.tube('alu',[V(p) for p in cat([(x,sy*1.16,1.1),(x*.9,sy*1.20,1.45),(x*1.1,sy*1.12,1.9),(x,sy*1.08,2.25)],6)],.018,7)
    for i in range(7): b.tube('steel',[(2.35-i*.11,sy*1.0,.62),(2.35-i*.11,sy*1.0,1.08)],.014,5)
    b.tube('steel',[(2.4,sy*1.0,1.08),(1.6,sy*1.0,1.08)],.018,6)
for sy in(-1,1): pod(sy)
# ================= anglerfish nose
FS=cat([(4.80,.90,.98,1.10,1.0),(4.62,1.0,.92,1.36,1.0),(4.35,1.05,.82,1.60,1.0),(4.0,1.07,.68,1.80,1.0),(3.6,1.06,.60,1.92,1.0),(3.2,1.03,.70,1.93,1.0),(2.85,.99,1.0,1.84,1.0),(2.66,.97,1.16,1.76,1.0)],8)
sx=lambda s,c:float(np.interp(s*(len(FS)-1),range(len(FS)),FS[:,c])); FL=2.6; FW=3.0
def fish(u,v): # u along from lip (0) to back, v across 0..FW from the left lip over the top to the right
    s=min(1,max(0,u/FL)); a=pi*min(1,max(0,v/FW)); c=math.cos(a); w,z0,z1=sx(s,1),sx(s,2),sx(s,3); y=w*(1 if c>0 else -1)*abs(c)**.72
    return V((sx(s,0)+.16*(1-(y/w)**2)*(1-s)**2,y,z0+(z1-z0)*math.sin(a)**.62))
F0=surf(fish)
F=lambda u,v:F0(min(FL-.01,max(.01,u)),min(FW-.02,max(.02,v)))
p,n=F(1.2,1.5);
if n.z<0: G=F0; F=lambda u,v:(lambda q:(q[0],-q[1]))(G(min(FL-.01,max(.01,u)),min(FW-.02,max(.02,v))))
b.tint=(.8,.8,.8); P=[[F(u,v)[0] for v in np.linspace(0,FW,41)] for u in np.linspace(0,FL,30)]; U=[[(v*1.2,u*1.2) for v in np.linspace(0,FW,41)] for u in np.linspace(0,FL,30)]
nn=(P[11][20]-P[10][20]).cross(P[10][21]-P[10][20]).z<0; b.grid('aluham',P,U,flip=nn); b.tint=(.12,.12,.12); b.grid('alu',[[p*.985+V((.06,0,-.01)) for p in R] for R in P],U,flip=not nn)
clad(b,F,.08,FL-.05,.10,FW-.10,.50,.24,.006,['ham']*4+['cup','cup','flat','pan','pan','cor','mini'])
# overlapping lids and pans, mirrored left and right
mir=lambda v:FW-v
for u,v,r,k in((.36,.62,.21,'colander'),(.30,1.08,.17,'colander'),(.62,.24,.17,'plate'),(.95,.16,.21,'colander'),(1.0,.52,.20,'tart'),(1.35,.20,.18,'plate'),(1.42,.62,.17,'dome'),(1.75,.34,.19,'tart'),(1.78,.76,.15,'plate'),(2.1,.55,.17,'colander'),(2.15,1.0,.15,'dome'),(.70,.92,.17,'plate'),(1.25,1.18,.14,'tart'),(2.35,.24,.13,'dome')):
    for q in(v,mir(v)): pan(b,F,u,q,r,.045,k)
pan(b,F,.50,1.5,.17,.04,'tart'); pan(b,F,.78,1.5,.15,.07,'bundt')
for sy,v in((1,.86),(-1,mir(.86))): # eyes: fluted cones with a red lamp, and a bent duct behind them
    p,n=F(1.05,v); b.tint=(1,1,1); q=n.orthogonal().normalized(); w=n.cross(q); N=40
    P=[[p+n*h+(q*math.cos(i*2*pi/N)+w*math.sin(i*2*pi/N))*r*(1+f*(.03 if i%2 else -.03)) for h,r,f in((.0,.27,0),(.05,.27,1),(.16,.17,1),(.20,.13,0),(.23,.13,0),(.24,.075,0),(.22,.05,0))] for i in range(N)]; b.grid('alu',P,close_u=True); b.lathe('red',p+n*.21,n,[(0,.052),(.03,.05),(.055,.03),(.062,0)],14)
    a,na=F(1.42,v+(-.10 if sy>0 else .10)); c,nc=F(1.95,v+(-.30 if sy>0 else .30)); hose(b,cat([a+na*.03,a+na*.16+(c-a)*.12,(a+c)/2+(na+nc)*.12,c+nc*.12,c+nc*.0],7),.072,'steel' if 0 else 'alu',pitch=.05,n=12); pan(b,F,1.95,v+(-.30 if sy>0 else .30),.17,.03,'dome')
    d=[F(u,v+(.30 if sy>0 else -.30)) for u in np.linspace(1.25,2.2,7)]; b.tube('alu',[p_+n_*.05 for p_,n_ in d],.085,14) # ribbed cans along the brow
    for p_,n_ in d[1:-1]: b.torus('alu',p_+n_*.05,(d[-1][0]-d[0][0]),.09,.012,16,5)
# spine: cone and steel bowls, then the lure
b.tint=(1.05,1.05,1.05); prev=None
for i,(x,z,r) in enumerate(((3.98,2.00,.145),(3.68,2.08,.165),(3.36,2.10,.165))): b.lathe('alu',(x,0,z),(1,0,-.12),[(-.17,.0),(-.17,r*.55),(-.12,r*.86),(-.03,r),(.05,r*.98),(.13,r*.80),(.17,r*.55),(.18,0)],24)
b.lathe('alu',(4.13,0,1.975),(1,0,-.22),[(-.02,.15),(.0,.155),(.32,.03),(.34,0)],24)
for x,y in((3.0,.0),(3.15,.24),(3.15,-.24),(4.42,.30),(4.42,-.30)): p=V((x,y,1.86 if x<4 else 1.62)); b.lathe('alu',p,(0,y*.4,1),[(0,.05),(.14,.035),(.17,0)] if x<4 else [(0,.05),(.20,.0)],10)
LU=cat([(3.12,0,1.92),(3.20,0,2.30),(3.55,0,2.62),(4.05,0,2.66),(4.50,0,2.42),(4.72,0,2.10)],8); hose(b,LU,[.050,.046,.042,.038,.034,.030],pitch=.045,n=10,amp=.16)
p=V(LU[-1]); d=(p-V(LU[-3])).normalized(); b.lathe('alu',p,d,[(-.03,.03),(.04,.045),(.13,.11),(.15,.12),(.145,.11),(.05,.035),(.04,0)],20); b.lathe('red',p,d,[(.045,.0),(.05,.032),(.09,.03),(.115,0)][::1],12)
# lips of flexible duct and the teeth
UL=[F(.02,v)[0] for v in np.linspace(.30,FW-.30,40)]; bk=lambda sy:[(3.55,sy*1.03,.42),(3.85,sy*1.10,.56),(4.25,sy*1.12,.76),(4.55,sy*1.10,.93)]
UPL=[V(p) for p in cat(bk(1)+[(4.86,.92,1.03),(5.0,.45,1.08),(5.02,0,1.09),(5.0,-.45,1.08),(4.86,-.92,1.03)]+bk(-1)[::-1],8)]; b.tint=(1,1,1); hose(b,UPL,.062,pitch=.044,n=12,amp=.10)
n_=len(UPL)
for i in range(46):
    f=.10+.80*i/45; q=f*(n_-1); a=int(q); p=UPL[a].lerp(UPL[min(n_-1,a+1)],q-a); tg=(UPL[min(n_-1,a+1)]-UPL[max(0,a-1)]).normalized(); h=.20*(.65+.35*math.sin(i*2.4)**2)*(.55+.45*math.sin(pi*f)); spike(b,p-V((.03,0,.03)),(-.18,0,-1),.028,h,tg,th=.005)
LW=[V(p) for p in cat([(3.75,1.02,.42),(4.3,1.12,.47),(4.9,1.13,.50),(5.4,.98,.54),(5.66,.62,.57),(5.75,0,.58),(5.66,-.62,.57),(5.4,-.98,.54),(4.9,-1.13,.50),(4.3,-1.12,.47),(3.75,-1.02,.42)],7)]; hose(b,LW,.058,pitch=.044,n=12,amp=.10); n_=len(LW)
for i in range(25):
    f=.13+.74*i/24; q=f*(n_-1); a=int(q); p=LW[a].lerp(LW[min(n_-1,a+1)],q-a); tg=(LW[min(n_-1,a+1)]-LW[max(0,a-1)]).normalized(); inn=V((-p.x+4.6,-p.y,0)).normalized(); spike(b,p+inn*.05+V((0,0,.035)),inn*.05+V((0,0,1)),.062,(.38 if i%2 else .30)*(.75+.25*math.sin(pi*f)),tg,th=.008)
JB=[[p.lerp(V((4.35,p.y*.30,.07)),s)+V((0,0,-.14*math.sin(s*pi)*(1-s*.5))) for s in np.linspace(0,1,9)] for p in LW]; U=[[(i*.06,s) for s in np.linspace(0,1,9)] for i in range(len(LW))]; b.tint=(.92,.92,.92); q=JB[len(LW)//2]; fl=(JB[len(LW)//2+1][3]-q[3]).cross(q[4]-q[3]).x<0; b.grid('alu',JB,U,flip=fl); b.tint=(.16,.16,.16); b.grid('matte',[[p+V((-.01,0,.02)) for p in R] for R in JB],U,flip=not fl)
b.tint=(1,1,1); b.box('dark',(3.66,0,.95),(.06,1.96,1.35),bev=.01)
# pectoral fins: hose leading edge, tube ribs, dark brown membrane
for sy in(-1,1):
    O=V((3.86,sy*1.13,.50)); T_=[V(p) for p in((2.72,sy*1.30,1.50),(2.62,sy*1.30,1.26),(2.62,sy*1.28,1.02),(2.70,sy*1.24,.80),(2.92,sy*1.18,.60))]; rb=[]
    for i,p in enumerate(T_): m=O.lerp(p,.5)+V((0,sy*.12,.16-.05*i)); rb.append([V(x) for x in cat([O,m,p],9)])
    b.tint=(1,1,1); hose(b,rb[0],.034,pitch=.04,n=9)
    for r in rb[1:]: b.tube('alu',r,[.016]*(len(r)-3)+[.013,.009,.004],7)
    for i in range(4):
        P=[[rb[i][q].lerp(rb[i+1][q],s)-(rb[i][q]-O)*.16*math.sin(s*pi)*(q/18)**3+V((0,-sy*.03*math.sin(s*pi),0)) for s in np.linspace(0,1,7)] for q in range(len(rb[i]))]; nz=(P[10][3]-P[9][3]).cross(P[9][4]-P[9][3]).y*sy<0; b.tint=(.42,.24,.17); b.grid('matte',P,flip=nz); b.tint=(.3,.2,.15); b.grid('matte',[[p-V((0,sy*.008,0)) for p in R] for R in P],flip=not nz)
b.tint=(1,1,1)
# ================= tail: black rack, box, amber lamps, two bat wings
b.box('dark',(-3.62,0,1.92),(.55,1.90,.72),bev=.03); b.tint=(.5,.5,.48); b.box('matte',(-3.905,0,2.02),(.03,1.12,.36),bev=.006); b.tint=(1,1,1) # the printed panel is left blank: it cannot be read in the photos
for sy in(-1,1):
    for dy,dz in((-.10,.07),(.10,.07),(0,-.10)): p=(-3.92,sy*.74+dy,1.50+dz); b.lathe('dark',p,(-1,0,0),[(-.06,.0),(-.06,.088),(.012,.088),(.014,.07)],16); b.lathe('glow',p,(-1,0,0),[(.0,.074),(.02,.066),(.03,0)],16)
    b.box('dark',(-3.80,sy*.74,1.50),(.2,.44,.42),bev=.02); b.tube('black',[(-3.0,sy*.92,1.05),(-3.95,sy*.92,1.05),(-3.95,sy*.92,1.62)],.028,7); b.tube('black',[(-3.2,sy*.80,.72),(-4.0,sy*.74,.62),(-4.0,sy*.74,1.05)],.026,7); b.tube('black',[(-3.92,sy*.9,1.05),(-3.92,0,1.42)],.018,6); b.tube('black',[(-3.92,sy*.35,1.05),(-3.92,sy*.35,1.56)],.018,6)
    b.box('dark',(-3.72,sy*.80,.50),(.04,.34,.44),bev=.004)
for z in(1.05,1.36,.64): b.tube('black',[(-3.96,-.92,z),(-3.96,.92,z)],.026,7)
for sy in(-1,1):
    O=V((-3.22,sy*1.06,1.24)); T_=[V(p) for p in((-4.55,sy*1.42,2.52),(-4.98,sy*1.52,2.05),(-4.92,sy*1.50,1.42),(-4.42,sy*1.36,.80))]; rb=[]
    for i,p in enumerate(T_): m=O.lerp(p,.5)+V((0,sy*.05,(.24,.12,.02,-.04)[i])); rb.append([V(x) for x in cat([O,m,p],10)])
    for r in rb:
        b.tube('alu',r,[lerp(.030,.018,i/(len(r)-1)) for i in range(len(r))],8); d=(r[-1]-r[-3]).normalized(); hose(b,[r[-1]-d*.24,r[-1]+d*.02],.040,pitch=.045,n=9,amp=.25); b.tube('alu',[r[-1],r[-1]+d*.10],.018,6)
    q0=len(rb[0]); extra=[V(x) for x in cat([O,O.lerp(V((-3.75,sy*1.14,.58)),.5),V((-3.75,sy*1.14,.58))],10)]; R5=rb+[extra]
    for i in range(4):
        P=[[R5[i][q].lerp(R5[i+1][q],s)-(R5[i][q].lerp(R5[i+1][q],s)-O)*.26*math.sin(s*pi)*(q/(q0-1))**3+V((0,sy*.05*math.sin(s*pi)*(q/(q0-1)),0)) for s in np.linspace(0,1,9)] for q in range(int(q0*.90))]; nz=(P[8][4]-P[7][4]).cross(P[7][5]-P[7][4]).y*sy<0; b.tint=(.50,.47,.43); U=[[(q*.09,s*.7) for s in np.linspace(0,1,9)] for q in range(len(P))]; b.grid('alu',P,U,flip=nz); b.grid('alu',[[p-V((0,sy*.008,0)) for p in R] for R in P],U,flip=not nz)
    b.tint=(1,1,1); b.tube('black',[(-3.0,sy*1.0,1.05),O],.03,7)
empty('seat',(1.86,.52,1.98)); b.make('bodyb')
for n,(x,y,w_) in {'FL':(1.94,.84,.24),'FR':(1.94,-.84,.24),'RL':(-1.94,.87,.22),'RR':(-1.94,-.87,.22),'RL2':(-1.94,.60,.22),'RR2':(-1.94,-.60,.22)}.items(): wheel(n,x,y,.385,w_,rim=(.95,.93,.88))
for o in list(sc.objects): # hidden inner tyres need no tread, and untextured parts need no UVs
    if o.type!='MESH': continue
    if o.name in('wheel_RL2_rubber','wheel_RR2_rubber'):
        import bmesh; q=bmesh.new(); q.from_mesh(o.data); q.verts.ensure_lookup_table(); bmesh.ops.delete(q,geom=[v for v in q.verts if v.index>=360],context='VERTS'); q.to_mesh(o.data); q.free()
    if not any(n.type=='TEX_IMAGE' for n in o.data.materials[0].node_tree.nodes):
        while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
bpy.context.view_layer.update()
from collections import Counter
C=Counter()
for o in sc.objects:
    if o.type=='MESH': C[o.name.split('_')[0]]+=sum(len(p.vertices)-2 for p in o.data.polygons)
print('TRIS',sum(C.values()),dict(C)); bpy.ops.wm.save_as_mainfile(filepath=__import__('os').path.realpath('out')+'/magnifico_raw.blend',relative_remap=False)
