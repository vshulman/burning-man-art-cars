# The Serpent Mother, after photographs: polished split shells with horns, fire trays, hoses, skull, egg
from herolib import *
import json
b=H();random.seed(5);rr=random.uniform;UZ=V((0,0,1))
P=[(3.4,-5.6,4.5),(1.7,-5.4,4.0),(-.2,-5,3.65),(-2.3,-4.3,3.45),(-4.7,-3.5,3.1),(-7.3,-2.2,2.75),(-9.1,.3,2.4),(-8.5,2.8,2.7),(-6,4,3.9),(-3,4.2,5.0),(0,4,4.9),(3,3.8,3.7),(5.8,4.1,2.6),(8.7,3.8,2.35),(11.1,2.0,2.0),(12.0,-.9,1.15),(10.9,-3.4,.50),(7.9,-4.5,.36),(4.8,-3.5,.34),(3.4,-.6,.32),(4.1,1.3,.31),(5.7,2.4,.28),(7.6,2.2,.22)]
def cat(P,n):
    P=[np.array(p,float) for p in P];P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];o=[]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1:i+3]
        for k in range(n):t=k/n;o.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    return np.array(o+[P[-2]])
vv=lambda A:[V(tuple(p)) for p in A]
c=cat(P,30);L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]);LT=float(L[-1])
at=lambda s:V([float(np.interp(s,L,c[:,k])) for k in range(3)]);tg=lambda s:(at(min(LT,s+.25))-at(max(0,s-.25))).normalized()
def near(x,y,z=None):d=[(math.hypot(q[0]-x,q[1]-y)+(abs(q[2]-z) if z else 0)) for q in c];return float(L[int(np.argmin(d))])
def fr(s):
    x=-tg(s);y=UZ.cross(x).normalized();z=x.cross(y);M=Matrix((x,y,z)).transposed().to_4x4();M.translation=at(s);return M
sm=lambda a,d,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(d-a))))
DK=(.75,.72,.70);tn=lambda lo,hi,c=(1,1,1):(lambda k:(c[0]*k,c[1]*k,c[2]*k))(rr(lo,hi))
S0=4.75;N=41;D_=(LT-.25-S0)/N;zs=lambda s:1-.60*max(0,s/LT-.45)/.55;BEND=near(-9.1,.3)
def curl(m,pts,w,t,n=8):  # a flat blade swept along pts: w its width along the bend, t its thickness; both may be lists
    pts=[V(p) for p in pts];k=len(pts);w=w if isinstance(w,(list,tuple,np.ndarray)) else [w]*k;t=t if isinstance(t,(list,tuple,np.ndarray)) else [t]*k;n=(n,6,4)[LOD];o=[];pv=None
    pn=V((0,0,0))
    for i in range(1,k-1):pn+=(pts[i]-pts[i-1]).cross(pts[i+1]-pts[i])
    pn=pn.normalized() if pn.length>1e-6 else V((0,1,0))
    for i,p in enumerate(pts):
        d=(pts[min(k-1,i+1)]-pts[max(0,i-1)]).normalized();u=pn.cross(d).normalized();h=d.cross(u);o+=[p+u*math.cos(a)*w[i]/2+h*math.sin(a)*t[i]/2 for a in (2*pi*j/n for j in range(n))]
    b.add(m,o,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((k-1)*n+j for j in range(n))],[(j/n*w[i//1 if i<k else 0],i*.08) for i in range(k) for j in range(n)],True)
def claw(m,p,d,cv,l,w,t=.45,n=8):
    p,d,cv=V(p),V(d).normalized(),V(cv);f=lin(0,1,(n,5,3)[LOD]);curl(m,[p+d*l*x+cv*l*x*x for x in f],[w*(1-x)**.65*(1+.35*math.sin(x*pi))+.006 for x in f],[w*t*(1-x)**.7+.005 for x in f],7)
# ---- spine pipe, the bundle of hoses under it
n=(170,70,40)[LOD];b.tint=(.55,.53,.52);b.tube('frame',[at(s) for s in lin(0,LT,n)],[.10*zs(s) for s in lin(0,LT,n)],(8,5,4)[LOD])
for i in range((9,2,0)[LOD]):
    a=(i-4)*.36;rn=.022 if LOD==0 else .06;b.tint=tn(.10,.16);ph=rr(0,6);b.tube('flat',[(lambda M,z:M@V((0,(.125*math.sin(a+.12*math.sin(s*1.7+ph)))*z,(-.125*math.cos(a)-.02*math.sin(s*2.3+ph))*z)))(fr(s),zs(s)) for s in lin(.9,LT-1,(150,60,1)[LOD])],rn,4,cap=False)
# ---- one vertebra
Sb=.90
def sh(M,l,z,q,H_,ln):  # place on a shell: u along (1 = its length), s down from the top edge, below 0 = horn
    def f(u,s):
        w=.40*(1+.11*(2*u)**2*(1 if s>0 else .3))
        if s<=0:y,zz=w+.75*s*s*H_,.27-s*(1-.18*min(1,-s))
        elif s<.36:y,zz=w-.05*(s/.36)**2,.27-s
        else:a=min(1.0,(s-.36)/(Sb-.36))*pi/2;y,zz=.035+(w-.085)*math.cos(a)**.85 if a<pi/2-1e-3 else .035,-.09-.36*math.sin(a)
        return M@V((u*l,q*y*z,zz*z))
    return f
def outline(H_,ln):
    F=.5;T=[(-F,Sb),(-F*.96,.45),(-F,.05)]
    if H_<.05:T+=[(-F*1.0,-.07),(-F*.80,-.03),(-.2,.02),(.2,.02),(F*.80,-.03),(F,-.07)]
    else:  # low corner, deep scoop, then the horn that sweeps up and over
        h=H_;m=lambda P:[tuple(p) for p in cat([(*p,0) for p in P],(4,2,1)[LOD])[:,:2]]
        T+=m([(-F,-.10*h),(-F*.86,-.17*h),(-F*.66,-.06*h),(-.20,.20*h),(.0,.23*h),(.13,.08*h),(.17,-.14*h),(.25,-.36*h),(.40,-.54*h),(.63,-.64*h),(.83,-.62*h),(.82,-.56*h),(.66,-.50*h),(.545,-.36*h),(.50,-.16*h),(F,.05)])
    T+=[(F*.96,.45),(F,Sb)];return [(x*ln,y) for x,y in T]
FL=[];b.pv=(1,1,1,1)
for i in range(N):
    s=S0+(i+.5)*D_;M=fr(s);z=zs(s);l=D_*.925;k=s/LT;H_=1.0*sm(.12,.18,k)*(1-sm(.37,.44,k));ln=1 if s>BEND else -1;O=outline(H_,ln);tone=tn(.78,1.06,(1,.985,.96))
    if ln<0:O=O[::-1]
    for q in(-1,1):
        f=sh(M,l,z,q,H_,ln)
        if LOD==2:
            us=[-.5,.5];ss=[0,.36,.65,.9];b.tint=tone;b.add('shell',[f(u,t) for t in ss for u in us],[(j*2,j*2+1,j*2+3,j*2+2) if q<0 else (j*2+2,j*2+3,j*2+1,j*2) for j in range(3)],None,True)
            if H_>.05:
                a,d,e_,g=f(.05*ln,.1),f(.5*ln,.0),f(.8*ln,-.62*H_),f(.3*ln,-.42*H_);b.add('shell',[a,d,e_,g],[(0,1,2,3),(3,2,1,0)],None,False)
            continue
        b.tint=tone;b.panel('shell',f,O,step=.13,flip=q<0,two=.014,two_tint=tuple(x*.55 for x in tone))
        if LOD==0:  # a bead of weld along the edges
            b.tint=tuple(x*.8 for x in tone);b.tube('alum',[f(*p) for p in O],.0085*z**.5,3,closed=True)
            j_=.45*z;b.tint=tuple(x*.9 for x in tone)
        for u in(-.27,.27):  # the round riveted discs over the slot, and on the flank
            p=M@V((u*l,q*.0,-.462*z));dn=(M.to_3x3()@V((0,0,-1)))
            if q>0:b.tint=(.95,.80,.72);b.lathe('rust',p,dn,[(-.01,.075*z),(.012,.072*z),(.014,0)],(14,7,5)[LOD])
            if LOD==0:
                e1,e2=f(u,.44),f(u+.03,.44);nn=(M.to_3x3()@V((0,q,-.12))).normalized();b.tint=(.62,.55,.50);b.lathe('steel',e1,nn,[(0,.040),(.010,.038),(.012,.028),(.009,0)],10);b.raw=True
                for a in range(3):a_=a*2*pi/3+rr(0,1);t_=M.to_3x3()@V((math.cos(a_),0,math.sin(a_)));b.tint=(.75,.72,.68);b.dome('steel',e1+t_*.033+nn*.010,nn,.006,.004,4)
                b.raw=False
    # the fire tray between the shells: flared walls with folded lips, sooty inside
    h=(.60 if H_<.05 else .60-.24*H_);pr=[(-.325,h),(-.30,h),(-.185,.18),(-.14,.11),(.14,.11),(.185,.18),(.30,h),(.325,h)];x0,x1=-.42*l,.40*l;xs=lin(x0,x1,(4,2,2)[LOD]);tw=tn(.5,.85,(1,.95,.88))
    if LOD==2:pr=[pr[1],pr[3],pr[4],pr[6]]
    G=lambda e,fl:[M@V((x*(1+.06*(max(0,zz-.3))),(y+(e if y>0 else -e))*z,(zz-abs(e))*z)) for x in xs for y,zz in pr];m=len(pr);F_=[(a*m+j,a*m+j+1,(a+1)*m+j+1,(a+1)*m+j) for a in range(len(xs)-1) for j in range(m-1)]
    b.tint=(.10,.085,.075);b.add('steel',G(0,0),[g[::-1] for g in F_],None,LOD<2);b.tint=tw;b.add('steel',G(.012,0),F_,None,LOD<2)
    if LOD==0:
        for q in(-1,1):
            for x in(x0,x1):b.tube('steel',[M@V((x*(1+.06*max(0,zz-.3)),q*abs(y)*z,(zz-.006)*z)) for y,zz in pr[:4]],.008,4)
        b.tint=(.60,.42,.16);b.tube('iron',[M@V((x,0,.17*z)) for x in(x0*.8,0,x1*.8)],.014*z,6);b.rod('iron',M@V((0,0,.0)),M@V((0,0,.17*z)),.016*z,6)
    if LOD<2:  # the red bottle with its valve
        p=M@V((-.30*l,.17*z,-.14*z));d=(M.to_3x3()@V((1,0,0)));b.tint=(.46,.022,.030);b.lathe('flat',p,d,[(0,0),(.0,.03*z),(.05*z,.075*z),(.44*z,.075*z),(.50*z,.03*z),(.53*z,.028*z)],(14,6,4)[LOD]);b.tint=(.62,.45,.18);b.lathe('iron',p+d*.52*z,d,[(0,.024*z),(.05*z,.03*z),(.10*z,.02*z),(.11*z,0)],8) if LOD==0 else None
    if LOD==0:  # hose loops at the joint between two vertebrae
        for _ in range(3 if s<LT*.62 else 1):
            w=rr(-.2,.2);d0=rr(.12,.30)*z;b.tint=tn(.10,.20) if rr(0,1)<.7 else (.62,.60,.56);b.tube('flat',[M@V((-l*.5-.10+.20*(t-.5)*2,w*z+.06*math.sin(t*5),-.05*z-d0*math.sin(t*pi))) for t in lin(0,1,9)],.010,4,cap=False)
        J=fr(s+D_*.5);b.tint=(.62,.60,.57);b.lathe('steel',J@V((-.035,0,0)),J.to_3x3()@V((1,0,0)),[(0,.10*z),(0,.17*z),(.03,.17*z),(.032,.10*z),(.040,.10*z),(.040,.17*z),(.07,.17*z),(.07,.10*z)],16)
    q=M@V((0,0,(.30)*z));FL.append([round(v,3) for v in q]+[round(.55*z,3)])
# ---- neck: black beam, two long open troughs, hydraulics, spilling hoses
for s0,s1 in((1.15,2.68),(2.85,4.45)):
    M=fr((s0+s1)/2);l=s1-s0;pr=[(-.40,.50),(-.36,.52),(-.27,.16),(-.23,.06),(.23,.06),(.27,.16),(.36,.52),(.40,.50)];xs=lin(-.5,.5,(9,3,2)[LOD]);m=len(pr);w=lambda u:1+.22*(2*abs(u))**5
    Q=lambda e:[M@V((u*l,(y*w(u)+(e if y>0 else -e)),zz*(1+.10*(2*abs(u))**5)-e*.7)) for u in xs for y,zz in pr];F_=[(a*m+j,a*m+j+1,(a+1)*m+j+1,(a+1)*m+j) for a in range(len(xs)-1) for j in range(m-1)]
    b.tint=(.16,.14,.12);b.add('steel',Q(0),[g[::-1] for g in F_],None,LOD<2);b.tint=(1.05,1.0,.90);b.add('steel',Q(.014),F_,None,LOD<2)
    if LOD<2:
        for u in(-.5,.5):b.tint=(.9,.86,.78);b.tube('steel',[M@V((u*l,y*w(u),zz*1.10)) for y,zz in pr],.012,5)
        for q in(-1,1):b.tint=(.9,.86,.78);b.tube('steel',[M@V((u*l,q*.40*w(u),(.50-.0)*(1+.10*(2*abs(u))**5))) for u in lin(-.5,.5,9)],.012,5)
    b.tint=(.5,.48,.46)
    for q in(-1,1):b.rod('frame',fr(s0-.25)@V((0,q*.13,-.10)),fr(s1+.10)@V((0,q*.13,-.10)),.055,(10,5,3)[LOD])
    FL.append([round(v,3) for v in M@V((0,0,.25))]+[.468])
for s,q in((.55,1),(.55,-1),(4.62,1),(4.62,-1)):b.tint=(.62,.60,.58);M=fr(s);b.lathe('chrome',M@V((-.35,q*.16,.02)),M.to_3x3()@V((1,0,0)),[(0,.028),(.9,.028)],10);b.tint=(.5,.48,.46);b.lathe('frame',M@V((-.75,q*.16,.02)),M.to_3x3()@V((1,0,0)),[(0,0),(0,.05),(.5,.05),(.52,.03)],12)
for i in range((44,8,0)[LOD]):
    if i%3==0:s0,s1=rr(.1,.9),rr(1.2,2.4)
    else:s0=rr(3.4,5.4);s1=s0+rr(.5,1.7)
    p,q=at(s0),at(s1);d=rr(.35,1.15);y=rr(-.35,.35);e_=V((-(q-p).y,(q-p).x,0)).normalized();b.tint=tn(.09,.20) if rr(0,1)<.75 else (.45,.43,.40);b.tube('flat',[p.lerp(q,t)+e_*(y*math.sin(t*pi)+.10*math.sin(t*7+i))-UZ*(.12+d*math.sin(t*pi)**.8) for t in lin(0,1,(14,6,2)[LOD])],.012 if LOD==0 else .02,5 if LOD==0 else 3,cap=False)
# ---- arched pipe legs, bolted to flanges on the spine
def leg(s,sd,sp,fw=0,r=.055):
    M=fr(s);p=at(s)-UZ*.42*zs(s);t=tg(s);t.z=0;t.normalize();n=V((-t.y,t.x,0))*sd;g=V((p.x,p.y,0))+n*sp+t*fw;o=(g-V((p.x,p.y,0)));od=o.normalized();b.tint=(.62,.58,.54);A_=[p+od*.10+V((o.x*math.sin(f*pi/2)**.8*.94,o.y*math.sin(f*pi/2)**.8*.94,-p.z*(1-math.cos(f*pi/2)))) for f in lin(0,1,(18,8,5)[LOD])];b.tube('iron',A_,r,(12,6,4)[LOD])
    if LOD<2:
        b.tint=(1.15,1.12,1.05);b.lathe('steel',p+od*.05,od,[(0,0),(0,.125),(.022,.125),(.024,.07),(.06,.062)],20)
        if LOD==0:
            for a in range(6):a_=a*pi/3+.3;u=UZ*math.cos(a_)+od.cross(UZ)*math.sin(a_);b.bolt('steel',p+od*.073+u*.098,od,.014,.014)
        b.rbox('frame',p+UZ*.06,(.09,.09,.26),None,(.9,.88,.86),.006)
    e=A_[-1];b.rbox('iron',(e.x,e.y,.018),(.34,.34,.035),Matrix.Rotation(math.atan2(od.y,od.x),3,'Z'),(.72,.68,.64),.004)
    if LOD==0:
        for a,d in((-1,-1),(1,-1),(1,1),(-1,1)):b.bolt('iron',V((e.x,e.y,.036))+od*a*.12+od.cross(UZ)*d*.12,UZ,.018,.018)
for x,y,z in((-4.7,-3.5,3.1),(-7.3,-2.2,2.7),(-9.1,.6,2.4),(3,3.8,3.7),(8.7,3.8,2.35)):
    for sd in(-1,1):leg(near(x,y,z),sd,1.35,.35*sd,.055)
for x,y,z in((-6.0,4.0,3.9),(11.1,2,2.0)):
    for sd in(-1,1):leg(near(x,y,z),sd,1.1)
sM=near(-.2,-5,3.6);p=at(sM);t=tg(sM);t.z=0;t.normalize();n=V((-t.y,t.x,0))  # the four straight legs under the neck, on their skid
for a in(-1,1):
    for d in(-1,1):b.tint=(.62,.58,.54);b.rod('iron',p+n*a*.20+t*d*.12-UZ*.12,V((p.x,p.y,.05))+n*a*.72+t*d*.55,.06,(12,6,4)[LOD])
    b.rbar('frame',V((p.x,p.y,.05))+n*a*.72-t*1.3,V((p.x,p.y,.05))+n*a*.72+t*1.6,.13,.09,(.95,.9,.86));b.rod('frame',V((p.x,p.y,1.5))+n*a*.50-t*.32,V((p.x,p.y,1.5))+n*a*.50+t*.32,.03,8) if LOD<2 else None
for d in(-1.2,-.55,.55,1.5):b.rbar('frame',V((p.x,p.y,.05))-n*.72+t*d,V((p.x,p.y,.05))+n*.72+t*d,.11,.08,(.95,.9,.86))
hq_=near(1.7,-5.4,4.0);b.tint=(1,1,1);b.rod('chrome',p-UZ*2.0-t*.1,at(hq_)-UZ*.12,.04,(12,6,4)[LOD]);b.tint=(.5,.48,.46);b.rod('frame',p-UZ*2.6-t*.05,(p-UZ*2.0-t*.1).lerp(at(hq_)-UZ*.12,.5),.075,(14,6,4)[LOD]);b.rbox('frame',p-UZ*2.65,(.5,.5,.16),None,(.8,.78,.75),.01)
# ---- the skull. Local: x forward along the jaw, y left, z up
J=at(0);yaw=-.18
def jaw(pitch):return Matrix.Translation(J)@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(-pitch,4,'Y')
X=jaw(.95);X3=X.to_3x3();x_=lambda P:[X@V(tuple(p)) for p in P];BR=(.62,.60,.62)
def rods(m,P,r,n=8,k=4):b.tube(m,vv(cat([tuple(X@V(p)) for p in P],(k,2,1)[LOD])),r,(n,5,3)[LOD])
def bl(m,P,w,t,k=5):
    C=cat([tuple(X@V(p)) for p in P],(k,2,1)[LOD]);u=np.linspace(0,len(P)-1,len(C));curl(m,vv(C),list(np.interp(u,range(len(P)),w)),list(np.interp(u,range(len(P)),t)),10)
def sheet(m,f,O,holes=(),t=(1,1,1),st=.10,in_=None,flip=False):b.tint=t;b.panel(m,lambda u,v:X@V(f(u,v)),O,holes,step=st,flip=flip,two=.014,two_tint=in_ or tuple(x*.6 for x in t))
def cv(O,k=4):return [tuple(p) for p in cat([(*p,0) for p in O]+[(*O[0],0)],(k,2,1)[LOD])[:-1,:2]]
wd=lambda x:float(np.interp(x,[0,.5,1.2,1.9,2.6,3.2,3.6],[.34,.50,.60,.57,.43,.27,.12]));tp_=lambda x:float(np.interp(x,[0,.5,1.2,1.9,2.6,3.2,3.6],[.50,.68,.76,.68,.52,.38,.24]))
sk=lambda q:(lambda u,v_:(lambda v:(u,q*wd(u)*1.03*math.sin(v*pi/2)**.9,.10+(tp_(u)-.10)*max(0,math.cos(v*pi/2))**.75))(max(0,min(1,v_))))  # v: 0 = ridge, 1 = down at the cheek
for q in(-1,1):
    f=sk(q)
    # cheek bone that carries the teeth
    b.tint=BR;bl('bone',[(-.10,q*.32,.06),(.45,q*.50,-.02),(1.2,q*.61,-.03),(1.9,q*.57,0),(2.6,q*.43,.03),(3.15,q*.27,.08),(3.5,q*.12,.14)],[.17,.20,.17,.16,.15,.13,.09],[.12,.15,.13,.12,.11,.10,.08])
    for j in range((15,15,8)[LOD]):
        x=.42+j*2.85/((15,15,8)[LOD]-1);y=wd(x);lg=(.30,.40,.36)[j%3]*(1 if x<2.4 else 1.12);b.tint=tn(.55,1.0,(1.25,1.15,1.05));B0=X@V((x,q*y,-.05));claw('iron',B0,X3@V((.16,q*.10,-1)),X3@V((-.50,-q*.12,.06)),lg,.075)
        if LOD==0:b.tint=(.8,.76,.72);b.lathe('iron',B0-(X3@V((0,0,-1)))*.02,X3@V((.05,0,-1)),[(-.02,.030),(.05,.030),(.055,.02)],8)
    # pale long top plate, with the slit beside it
    sheet('steel',f,cv([(.35,.06),(1.2,.04),(2.2,.04),(3.05,.08),(3.18,.25),(2.6,.42),(1.9,.40),(1.1,.46),(.45,.50),(.28,.25)]),t=(1.10,1.04,.92),flip=q<0)
    # bronze cheek plate with the eye
    ex,ev=2.05,.72;E_=[(ex+.31*math.cos(a)*1.0,ev+.21*math.sin(a)) for a in lin(0,2*pi,(29,13,7)[LOD])[:-1]]
    g=(lambda f_:lambda u,v:(lambda p:(p[0],p[1]*1.05,p[2]+.02))(f_(u,v)))(f)
    sheet('bone',g,cv([(1.35,.72),(1.55,.52),(2.05,.44),(2.65,.48),(3.05,.60),(2.95,.80),(2.5,.98),(1.9,1.0),(1.5,.92)]),[E_[::-1]] if LOD<2 else [],t=(1.0,.92,.88),flip=q<0)
    sheet('steel',f,cv([(.30,.60),(.8,.56),(1.25,.60),(1.32,.80),(1.0,.94),(.5,.92),(.25,.80)]),t=(.80,.72,.62),flip=q<0)
    ec=X@V(g(ex,ev));eu=(X@V(g(ex+.05,ev))-X@V(g(ex-.05,ev))).normalized();ew=(X@V(g(ex,ev-.05))-X@V(g(ex,ev+.05))).normalized();en=eu.cross(ew)
    if en.dot(X3@V((0,q,.3)))<0:en=-en
    W_=(X@V(g(ex,ev-.21))-X@V(g(ex,ev+.21))).length/2;ring=[X@V(g(*p))+en*.012 for p in E_];b.tint=(.55,.48,.44);b.tube('bone',ring,.026,(8,5,3)[LOD],closed=True)
    m=len(ring);dm=[(ring[i].lerp(ec,k)+en*(.10*(1-(1-k)**2)-.02)) for k in(0,.35,.7) for i in range(m)]+[ec+en*.08];ff=[(k*m+i,k*m+(i+1)%m,(k+1)*m+(i+1)%m,(k+1)*m+i) for k in range(2) for i in range(m)]+[(2*m+i,2*m+(i+1)%m,3*m) for i in range(m)]
    s_=(dm[1]-dm[0]).cross(dm[m]-dm[0]).dot(en)>0;b.tint=(1,.72,.06);b.add('lamb',dm,ff if s_ else [x[::-1] for x in ff],None,True)
    if LOD<2:
        for j in range(5):  # black slats across the eye
            u=(j-2)*.105;hh=W_*math.sqrt(max(.05,1-(u/.31)**2))*.97;b.tint=(.10,.09,.08);b.tube('flat',[ec+eu*(u+.03*math.sin((t+1)*pi/2))+ew*hh*t+en*(.095*(1-(u/.36)**2)*(1-t*t*.8)+.005) for t in lin(-1,1,(9,4)[LOD])],.017,5)
    # crest: strut up from the hinge to a spur, then the long blade forward
    b.tint=BR;bl('bone',[(-.18,q*.20,.10),(-.20,q*.21,.55),(-.12,q*.20,.95),(-.16,q*.18,1.24)],[.30,.17,.20,.05],[.10,.07,.06,.03]);bl('bone',[(-.20,q*.19,1.16),(.15,q*.19,1.18),(.8,q*.20,1.12),(1.5,q*.19,1.0),(2.15,q*.16,.82),(2.75,q*.12,.60)],[.10,.24,.13,.10,.12,.05],[.04,.07,.06,.05,.05,.03])
    if LOD==0:
        for x in(.7,1.5):b.tint=(.6,.56,.52);rods('iron',[(x,q*.19,1.08 if x<1 else .98),(x+.04,q*.16,tp_(x)-.02)],.014,6)
    b.tint=(.72,.66,.60);bl('bone',[(-.30,q*.34,.30),(-.42,q*.42,-.05),(-.58,q*.46,-.36)],[.20,.16,.03],[.05,.04,.02])
    # snout: tubes that carry the big black fang
    for j in range((4,2,1)[LOD]):o=(j-1.5)*.05;b.tint=(.62,.55,.48);rods('iron',[(2.95,q*.20+o*.4,.30+o*.3),(3.45,q*.20+o*.6,.46+o*.4),(3.85,q*.21+o*.7,.40+o*.8),(4.06,q*.215+o*.4,.16+o*.3)],.018,7)
    b.tint=(.42,.40,.40);B0=X@V((3.98,q*.215,.30));claw('bone',B0,X3@V((.62,q*.06,-.78)),X3@V((-.62,0,-.26)),1.12,.20,.5,16);b.tint=(.5,.45,.42);b.lathe('iron',B0,X3@V((.62,q*.06,-.78)),[(-.10,.05),(-.08,.085),(.06,.09),(.07,.07)],(16,7,4)[LOD])
    # raised plate on the nose
    sheet('steel',lambda u,v:(3.0+u-.30*v*v,q*(.03+.17*(1-v)),.36+v*.62-.14*u),cv([(-.10,.0),(.34,.0),(.36,.35),(.16,.70),(.02,.98),(-.02,.6)]),t=(.95,.88,.78),flip=q>0)
if LOD<2:
    for x in(.7,1.4,2.1,2.8):  # ribs across the palate
        w=wd(x);b.tint=(.55,.5,.46);rods('iron',[(x,-w,.02),(x+.03,-w*.5,.24),(x+.04,0,.32),(x+.03,w*.5,.24),(x,w,.02)],.018,6,3)
    for y in(-.18,.18):b.tint=(.6,.55,.5);rods('iron',[(0,y,.2),(1,y,.30),(2.2,y,.28),(3.2,y*.6,.22)],.020,6)
U=[list(X@V((4.42,q*.24,-.72))) for q in(-1,1)]
X=jaw(.12);X3=X.to_3x3();low=cat([(0,.34,0),(.6,.50,-.05),(1.4,.54,-.10),(2.2,.42,-.06),(2.9,.24,.06),(3.35,.07,.20)],6);lw=lambda x:float(np.interp(x,low[:,0],low[:,1]));lz=lambda x:float(np.interp(x,low[:,0],low[:,2]))
for q in(-1,1):
    b.tint=BR;K=[(x,q*lw(x),lz(x)) for x in(-.05,.5,1.1,1.7,2.3,2.85,3.35)];bl('bone',K,[.20,.24,.21,.20,.19,.17,.12],[.14,.13,.11,.10,.10,.09,.08])
    b.tint=(.85,.80,.72);bl('steel',[(x*.98,y*.90,z_-.17-.03*math.sin(x)) for x,y,z_ in K],[.05,.10,.12,.12,.11,.09,.05],[.03]*7)
    for a,d in((.72,.30),(.45,.38),(.18,.42)):
        if LOD<2:b.tint=(.66,.60,.54);rods('iron',[(x*.98,q*lw(x)*a,lz(x)-d*(math.sin(min(1,x/3.35)*pi)**.6)*.9-.02) for x in(.05,.6,1.2,1.8,2.4,2.9,3.3)],.020,7,3)
    for j in range((13,13,7)[LOD]):
        x=.45+j*2.75/((13,13,7)[LOD]-1);lg=(.30,.40)[j%2]*(1 if x<2.3 else 1.25);b.tint=tn(.55,1.0,(1.25,1.15,1.05));B0=X@V((x,q*lw(x),lz(x)+.08));claw('iron',B0,X3@V((.14,q*.10,1)),X3@V((-.45,-q*.15,0)),lg,.075)
        if LOD==0:b.tint=(.8,.76,.72);b.lathe('iron',B0,X3@V((.05,0,1)),[(-.05,.030),(.03,.030),(.035,.02)],8)
    b.tint=(.55,.5,.46);b.lathe('iron',X@V((-.02,q*.18,.02)),X3@V((0,q,0)),[(0,.15),(.06,.15),(.07,.10),(.20,.10),(.21,.13),(.26,.13),(.265,.05),(.29,.05),(.29,0)],(20,8,5)[LOD])
if LOD<2:
    for x in(.6,1.2,1.8,2.4,2.9):w=lw(x);h=.40*(math.sin(x/3.35*pi)**.6);b.tint=(.66,.60,.54);rods('iron',[(x,-w,lz(x)-.06),(x,-w*.6,lz(x)-h*.82),(x,0,lz(x)-h),(x,w*.6,lz(x)-h*.82),(x,w,lz(x)-.06)],.018,6,4)
b.tint=(.80,.74,.68);b.lathe('steel',X@V((3.25,0,.17)),X3@V((1,0,.2)),[(0,.10),(.10,.105),(.17,.075),(.20,0)],(16,7,5)[LOD]);b.tint=(.5,.45,.4);b.rod('iron',X@V((3.3,0,.2)),X@V((3.68,0,.40)),.018,6)
b.tint=(.42,.40,.38);b.lathe('frame',J-(jaw(.5).to_3x3()@V((.35,0,0))),jaw(.5).to_3x3()@V((1,0,0)),[(0,.10),(.05,.17),(.30,.17),(.38,.10)],(18,8,5)[LOD])
for q in U:FL.append([round(v,3) for v in q]+[.42])
# ---- the egg: four hammered copper petals, closed, dark with fire
E=V((6.7,-.35,0));C_=cat([(0,0),(.02,.55),(.25,.86),(.7,1.10),(1.15,1.17),(1.7,1.06),(2.25,.80),(2.7,.45),(2.95,.16),(3.02,0)],(5,2,1)[LOD])
for q in range(4):
    a0=q*pi/2+.3;m=(22,8,3)[LOD];g=rr(.85,1.1);b.tint=(.62*g,.46*g,.50*g);sw=lambda h:-.25*math.sin(h*1.05)-.05*math.sin(h*5+q);R=[[E+V((math.cos(a)*r*(1+.05*u**2+.012*math.sin(a*9+h*6)*min(1,r)),math.sin(a)*r*(1+.05*u**2+.012*math.sin(a*9+h*6)*min(1,r)),h)) for u,a in((j/m,a0-.10+sw(h)+(pi/2+.17)*j/m) for j in range(m+1))] for h,r in C_]
    k=m+1;b.add('cop',[p for r in R for p in r],[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(len(R)-1) for j in range(m)],[(a*1.1*pi/2/m,h) for h,_ in C_ for a in range(k)],True)
    if LOD<2:b.tint=(.34,.22,.22);b.tube('cop',[r[-1] for r in R],.022,(8,4)[LOD]);b.tube('cop',[E+(r[m//2]-E)*1.0+V((0,0,0)) for r in R[len(R)//5:-len(R)//5]],.012,5)
b.tint=(.5,.42,.40);b.lathe('iron',E,UZ,[(0,.95),(.05,.95),(.08,.80),(.08,0)],(32,14,8)[LOD])
if LOD==1:json.dump(FL,open('out/serpent_fire.json','w'));print('TRIS flames',len(FL),'LT',LT)
hdone(b,'serpent-mother')
