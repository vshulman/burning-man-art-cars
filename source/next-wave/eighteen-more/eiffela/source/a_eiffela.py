# Eiffela Broken Dream, Philippe Maindron, 2026. The Eiffel Tower at one tenth, broken in two and lying on the playa. Lattice from eif_geo.py, lean and place of both parts solved from four photos
# LOD=0,1,2 python3 a_eiffela.py
import os;LOD=int(os.environ.get('LOD','0'));os.environ['FAR']='far' if LOD==2 else ''
from artlib import *
import eif_geo as g,json
BT=B;HQ=LOD==0;NEAR=LOD==1;FARV=LOD==2;pick=lambda h,n,f:(h,n,f)[LOD];random.seed(5)
MEAN=dict(eifsteel=(.235,.167,.111),eifplate=(.227,.132,.070),eifdeck=(.142,.118,.097),blackp=(.5,.5,.5),lamg=(1,1,1),lamr=(1,1,1),webb=(1,1,1))
for k in MEAN:mm(k,(1,1,1),.6,0)
FR=[[[14.7865,2.3927,6.5907],[-.21889,-.81663,.53404],[-.69396,.51504,.50314],[-.68594,-.26047,-.67944]],[[6.4913,.1362,-7.7038],[.78054,-.47965,.40087],[.28862,.84536,.44952],[-.55449,-.23517,.79827]]]
OX,OY=3.0,0.0                       # the middle of the whole piece goes to the origin
def TM(i):
    o,x,y,z=[V(v) for v in FR[i]];x=x.normalized();z=(z-x*z.dot(x)).normalized();y=z.cross(x);m=Matrix((x,y,z)).transposed().to_4x4();m.translation=V((o.x-OX,o.y-OY,o.z));return m
TMX=[TM(0),TM(1)]
class E_(A):
    def add(s,m,*a,**k):
        t=s.tint;s.tint=tuple(min(2,x/y) for x,y in zip(t,MEAN[m]));super().add(m,*a,**k);s.tint=t
b=E_();GZ=.27
def tone(r=.16,d=0):  # bars differ: dusty tan, brown, a few darker or more orange
    k=rr(1-r,1+r);w=rr(-.10,.10);c=(.190*(1+w*.8),.136,.100*(1-w*1.2));c=(c[0]*k,c[1]*k,c[2]*k);return tuple(x*(1-d)+y*d for x,y in zip(c,(.31,.265,.21)))
def strip(m,A,B,n,w,t,v0=None,sides=4):  # bar from A to B, flat side facing n, w wide, t thick. Runs the picture along its length
    x=B-A;L=x.length
    if L<.02:return
    x/=L;n=(n-x*n.dot(x)).normalized();y=n.cross(x);h=y*w/2;k=n*t/2;u=rr(0,1)
    if sides==2:b.add(m,[A-h+k,B-h+k,B+h+k,A+h+k,A-h-k,B-h-k,B+h-k,A+h-k],[(0,1,2,3),(7,6,5,4)],[(.5,.5)]*8 if FARV else [(u,.5),(u+L,.5),(u+L,.5+w),(u,.5+w)]*2,False);return
    if sides==3:
        P=[h+k,-h+k,-k*1.6]
    else:P=[h+k,-h+k,-h-k,h-k]
    vs=[];uv=[];fs=[];q=len(P)
    for i in range(q):
        p,r=P[i],P[(i+1)%q];wd=(p-r).length;j=len(vs)
        v=(v0 if v0 is not None and i%2==0 else rr(.35,.93-wd));vw=.0625 if v0 is not None and i%2==0 else wd
        vs+=[A+p,A+r,B+r,B+p];uv+=[(u,v),(u,v+vw),(u+L,v+vw),(u+L,v)];f=(j,j+1,j+2,j+3);nn=(vs[j+1]-vs[j]).cross(vs[j+3]-vs[j]);fs.append(f if nn.dot(p+r)>0 else f[::-1])
    b.add(m,vs,fs,[(.5,.5)]*len(uv) if FARV else uv,False)
def clip(A,B,z=GZ):
    if A.z<z and B.z<z:return None
    if A.z<z:A=A+(B-A)*((z-A.z)/(B.z-A.z))
    elif B.z<z:B=B+(A-B)*((z-B.z)/(A.z-B.z))
    return A,B
LED=[]
for P,p,q,w,t,kind,n in g.M:
    T=TMX[P];R=T.to_3x3();A,B=T@V(p),T@V(q);N=(R@V(n)).normalized()
    c=clip(A,B)
    if c is None:continue
    A,B=c;up=max(0,N.z)
    if FARV:
        if kind=='thin' or (kind=='inner' and (P==1 or random.random()<.0)):continue
        b.tint=tuple(x*y for x,y in zip(tone(.06,up*.2),(.80,.74,.70)));strip('eifsteel',A,B,N,w*(1.25 if kind=='chord' else 1.5),t,None,3 if kind=='chord' else 2);continue
    b.tint=tone(.17,up*.35)
    if NEAR:
        if kind=='inner' and random.random()<.0:continue
        b.tint=tuple(x*y for x,y in zip(b.tint,(.84,.78,.74)));strip('eifsteel',A,B,N,w*1.05,t,None,4 if kind=='chord' else 3 if kind in('bar','arch') else 2);continue
    strip('eifsteel',A,B,N,w,t,0. if kind in('chord','arch') else None)
    if kind=='chord':  # the second leg of the angle iron, standing inwards
        x=(B-A).normalized();y=N.cross(x);b.tint=mul(b.tint,.85)
        for s in(-1,1):strip('eifsteel',A+y*s*w*.38-N*w*.42,B+y*s*w*.38-N*w*.42,y,w*.8,w*.11)
    elif kind=='bar' and w>.04:x=(B-A).normalized();y=N.cross(x);b.tint=mul(b.tint,.85);strip('eifsteel',A-N*w*.35,B-N*w*.35,y,w*.62,w*.13)
# gussets: bolted plates on every joint
for P,c,n,u,r,kind in g.G:
    if FARV or (NEAR and kind in('edge','dot')):continue
    T=TMX[P];R=T.to_3x3();C=T@V(c)
    if C.z<GZ+.03:continue
    N=(R@V(n)).normalized();U=R@V(u);U=(U-N*U.dot(N)).normalized();W=N.cross(U);b.tint=mul(tone(.15,max(0,N.z)*.3),.92)
    if NEAR:
        o=C+N*.016;b.add('eifsteel',[o+U*r,o+W*r,o-U*r,o-W*r],[(0,1,2,3)],[(.25,.195),(.125,.07),(0,.195),(.125,.32)],False);continue
    k=6 if kind=='dot' else 8;rad=[r*(1 if i%2==0 or kind in('dot','plate') else .74) for i in range(k)];an=[2*pi*(i+(.5 if kind=='plate' else 0))/k for i in range(k)]
    for s in((1,-1) if kind in('star','dot') else (1,)):
        o=C+N*s*.022;e=[o+(U*math.cos(a)+W*math.sin(a))*q for a,q in zip(an,rad)];uv=[(.125+.118*math.cos(a)*q/r,.195+.118*math.sin(a)*q/r) for a,q in zip(an,rad)]
        b.add('eifsteel',e,[tuple(range(k)) if s>0 else tuple(range(k))[::-1]],uv,False)
        if s>0:
            lo=[v-N*.014 for v in e];vs=[];fs=[];uq=[]
            for i in range(k):j=(i+1)%k;z=len(vs);vs+=[e[i],lo[i],lo[j],e[j]];fs.append((z,z+1,z+2,z+3));uq+=[(.5,.5),(.5,.51),(.54,.51),(.54,.5)]
            b.add('eifsteel',vs,fs,uq,False)
# the scalloped plate between the ring of the arch and the trellis: round windows cut into sheet steel
for k,bd,an,zc,R2 in g.BAND:
    T=TMX[0];N_=V(g.nrm(k));bl=lambda x:np.interp(x,[p[0] for p in bd],[p[1] for p in bd]);F_=lambda x,z:V(g.face(k,x,z,g.wo(z)));nb=26;XL=bd[-1][0]
    th=[math.asin(max(-1,min(1,x/ (R2)))) for x in(-XL*.985,XL*.985)];TH=np.linspace(th[0],th[1],nb+1)
    P_=lambda a,h:(lambda r:(r*math.sin(a),zc+r*math.cos(a)))(R2+h)
    def H_(a):
        h=0
        for _ in range(60):
            x,z=P_(a,h)
            if z>=bl(x):break
            h+=.02
        return h
    for a,c in zip(TH,TH[1:]):
        m=(a+c)/2;hw=(c-a)*R2/2;h0=min(H_(a),H_(c),H_(m));
        if h0<.05:continue
        n_=pick(8,3,1);r=hw*.84;top=h0-.035;rr_=min(r,top*.9);Q=[]
        U=[(-r,0),(-r,max(0,top-rr_))]+[(-r*math.cos(pi*i/n_),top-rr_+rr_*math.sin(pi*i/n_)) for i in range(1,n_)]+[(r,max(0,top-rr_)),(r,0)]
        Ht=lambda s_:H_(m+s_/R2)
        O=[(-hw,0),(-hw,max(0,top-rr_))]+[(max(-hw,min(hw,-hw*1.35*math.cos(pi*i/n_))),None) for i in range(1,n_)]+[(hw,max(0,top-rr_)),(hw,0)]
        O=[(s_,Ht(s_) if h is None else h) for s_,h in O];W_=lambda s_,h:F_(*P_(m+s_/R2,h))
        b.tint=mul(tone(.10,.15),.95)
        for sd in((1,-1) if HQ else (1,-1)):
            vs=[T@(W_(*p)+N_*.008*sd) for p in U]+[T@(W_(*p)+N_*.008*sd) for p in O];kk=len(U)
            fs=[(i,i+1,kk+i+1,kk+i) for i in range(kk-1)];e=(vs[1]-vs[0]).cross(vs[kk]-vs[0]);nn=T.to_3x3()@N_*sd
            if (vs[1]-vs[kk]).cross(vs[kk+1]-vs[kk]).dot(nn)<0:fs=[f for f in fs]
            else:fs=[f[::-1] for f in fs]
            b.add('eifsteel',vs,fs,[(s_+.5,.5+h) for s_,h in U+O],False)
# ---- plates: in the frame of a part
def sheet(P,prof,half0,nseg,m='eifplate',fins=0,fin=.0,two=.008,tint=(.25,.145,.075),skip=()):
    """a skirt round the four sides. prof: list of (out, z); out is measured from the axis"""
    b.X=TMX[P]
    for k in range(4):
        if k in skip:continue
        b.tint=mul(tint,rr(.9,1.1));G=[];U=[]
        for i in range(nseg+1):
            t=2*i/nseg-1;G.append([V(g.face(k,t*o,z,o)) for o,z in prof]);l=0;U.append([])
            for j,(o,z) in enumerate(prof):
                if j:l+=math.hypot(o-prof[j-1][0],z-prof[j-1][1])
                U[-1].append((t*prof[-1][0],l))
        b.grid(m,G,U,flip=True);b.tint=mul(tint,.6)
        if two and not FARV:b.grid(m,[[v+V(g.nrm(k))*-two for v in r] for r in G],U,flip=False)
        if fins and not FARV:
            for i in range(fins+1):
                t=2*i/fins-1;e=V(g.nrm(k));b.tint=mul(tint,rr(.8,1.15));r0=[V(g.face(k,t*o,z,o)) for o,z in prof];top=prof[-1];r1=[V(g.face(k,t*top[0],z,min(top[0],o+fin*min(1,.25+j/(len(prof)-1))))) for j,(o,z) in enumerate(prof)]
                tg=V(g.face(k,1,0,0))-V(g.face(k,0,0,0))
                for s in((-1,1) if HQ else (1,-1)):b.grid(m,[[p+tg*s*.006,q+tg*s*.006] for p,q in zip(r0,r1)],[[(0,j*.06),(.1,j*.06)] for j in range(len(r0))],flip=s>0)
    b.X=None
cav=lambda o0,z0,o1,z1,n:[(o0+(o1-o0)*(1-math.cos(t*pi/2)),z0+(z1-z0)*math.sin(t*pi/2)) for t in[i/n for i in range(n+1)]]
def ring(P,h,z,w,t,m='eifsteel',ch=0,tint=None):  # a flat frame: outer half h, width w, height t
    b.X=TMX[P]
    for k in range(4):
        b.tint=tint or tone(.1,.1);e=ch;
        q=[g.face(k,-h,z-t/2,h),g.face(k,h,z-t/2,h),g.face(k,h-w,z-t/2,h-w),g.face(k,-h+w,z-t/2,h-w)];q=[V(v) for v in q];n=V((0,0,t));Q=[v+n for v in q]
        for F,uvv in(((q[0],q[1],Q[1],Q[0]),t),((Q[0],Q[1],Q[2],Q[3]),w),((q[3],q[2],q[1],q[0]),w),((q[2],q[3],Q[3],Q[2]),t)):b.add(m,list(F),[(0,1,2,3)],[(0,.4),(2*h,.4),(2*h,.4+uvv),(0,.4+uvv)],False)
    b.X=None
# first floor: a gallery of concave coffers between ribs, a heavy rail on its edge, deep beams inside
G1=3.47
sheet(0,cav(3.24,5.36,G1-.03,5.86,pick(7,4,1)),3.3,pick(24,12,1),fins=12,fin=.10)
ring(0,G1+.05,6.00,.05,.27,tint=(.175,.105,.072));ring(0,G1+.06,5.865,.20,.03,tint=(.235,.17,.115));ring(0,G1+.06,6.135,.14,.03,tint=(.24,.175,.12));ring(0,3.30,5.36,.10,.06)
if not FARV:
    b.X=TMX[0]
    for s in(-1,1):
        for v in(1.78,2.95) if NEAR else (1.2,1.78,2.35,2.95):
            for ax in(0,1):
                for dz,w_,h_ in((0,.02,.34),(.17,.11,.02),(-.17,.11,.02)) if HQ else ((0,.05,.34),):
                    b.tint=mul(tone(.1),.55);L_=6.5 if abs(v)>1.7 else 6.5;b.bx('eifsteel',((0,s*v,5.60+dz) if ax==0 else (s*v,0,5.60+dz)),((L_,w_,h_) if ax==0 else (w_,L_,h_)))
    if HQ:
        for i in range(-5,6):b.tint=mul(tone(.1),.5);b.bx('eifsteel',(i*.58,0,5.80),(.06,3.4,.05));b.bx('eifsteel',(0,i*.58,5.81),(3.4,.06,.05))
    b.X=None
# second floor, on the upper part
G2=1.86
sheet(1,cav(1.66,11.56,G2-.02,11.90,pick(6,3,1)),1.7,pick(14,8,1),fins=8,fin=.07)
ring(1,G2+.04,11.95,.14,.10,tint=(.24,.185,.13));ring(1,1.72,11.56,.09,.05)
# ---- crown: coffers, a slab with cut corners, four fins along the diagonals, the mast
Z3=25.3;HS=1.05;b.X=TMX[1]
P3=cav(.60,Z3,.93,Z3+.60,pick(8,4,1));b.X=None;sheet(1,P3,.6,pick(10,6,1),fins=2,fin=.05,tint=(.24,.16,.095));b.X=TMX[1]
def slab(h,c,z0,z1,tint,bev=.03):
    o=[(-h+c,-h),(h-c,-h),(h,-h+c),(h,h-c),(h-c,h),(-h+c,h),(-h,h-c),(-h,-h+c)];k=1-bev/h;L=[[V((x*a,y*a,z)) for x,y in o] for a,z in((.86,z0),(1,z0+.02),(1,z1-bev),(k,z1))];b.tint=tint
    b.grid('eifplate',[[L[i][j] for j in range(8)] for i in range(4)],[[(j*.5,i*.06) for j in range(8)] for i in range(4)],close_v=True,flip=False) if 0 else None
    for i in range(3):
        for j in range(8):q=(j+1)%8;b.add('eifplate',[L[i][j],L[i][q],L[i+1][q],L[i+1][j]],[(0,1,2,3)],[(j*.4,i*.1),(j*.4+.4,i*.1),(j*.4+.4,i*.1+.1),(j*.4,i*.1+.1)],False)
    b.add('eifplate',L[3],[tuple(range(8))],[(v.x,v.y) for v in L[3]],False);b.add('eifplate',L[0],[tuple(range(8))[::-1]],[(v.x,v.y) for v in L[0]],False)
slab(HS,.16,Z3+.58,Z3+.69,(.27,.20,.135))
ZT=Z3+.69
fo=[(.05,0),(.80,0),(1.06,.62),(1.085,.72),(1.085,.80),(1.05,.90),(.98,.98),(.16,1.72),(.05,1.72)] if not FARV else [(.05,0),(.80,0),(1.07,.72),(1.0,.97),(.1,1.72)]
for i in range(4):
    a=pi/4+i*pi/2;d=V((math.cos(a),math.sin(a),0));s_=V((-d.y,d.x,0))
    for s in(1,-1):b.tint=mul((.25,.155,.075),rr(.9,1.1));P_=[d*r+V((0,0,ZT+z))+s_*s*.012 for r,z in fo];b.add('eifplate',P_,[tuple(range(len(P_)))[::-1] if s>0 else tuple(range(len(P_)))],[(r,z) for r,z in fo],False)
    if not FARV:
        for j in range(1,len(fo)-1):
            p,q=fo[j],fo[j+1];A_=d*p[0]+V((0,0,ZT+p[1]));B_=d*q[0]+V((0,0,ZT+q[1]));b.tint=(.33,.25,.17);n_=V((0,0,1)).cross(s_) if 0 else (B_-A_).cross(s_);n_=n_ if n_.dot((A_+B_)/2-V((0,0,ZT+.5)))>0 else -n_;strip('eifsteel',A_,B_,n_.normalized(),.045,.02)
def box(c,sz,m='eifsteel',t=None,R=None):
    if t:b.tint=t
    b.bx(m,c,sz,R)
M_=[(ZT+1.35,.05),(ZT+1.72,.12),(ZT+2.0,.125),(ZT+2.55,.135)]
for (z0,a),(z1,c) in zip(M_,M_[1:]):
    b.tint=(.30,.235,.17);lo=[V((x*a,y*a,z0)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];hi=[V((x*c,y*c,z1)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]
    for j in range(4):q=(j+1)%4;b.add('eifsteel',[lo[j],lo[q],hi[q],hi[j]],[(0,1,2,3)],[(j*.2,.4),(j*.2+.2,.4),(j*.2+.2,.9),(j*.2,.9)],False)
MT_=ZT+2.55;TIP=TMX[1]@V((0,0,MT_+.42))
for s in(-1,1):box((s*.17,0,MT_+.14),(.03,.40,.34),t=(.32,.29,.25));box((0,s*.19,MT_+.10),(.36,.02,.26),t=(.30,.27,.23))
if not FARV:b.tint=(.10,.10,.10);b.lathe('blackp',(0,.02,MT_+.02),(0,0,1),[(0,.10),(.36,.10),(.36,.085),(.1,.07),(.1,0)],pick(14,8,4))
b.X=None
# ---- lamps that stood on the feet, the gallery and the crown
def head(p,up,aim,s=1.,par=False):
    p,up,aim=V(p),V(up).normalized(),V(aim).normalized()
    if FARV:b.tint=(.03,.03,.033);b.bx('blackp',p+up*.2*s,(.22*s,.22*s,.38*s));return
    f=V((1,0,0)) if abs(up.x)<.8 else V((0,1,0));y=up.cross(aim);y=(y if y.length>.1 else up.cross(f)).normalized();x=y.cross(up);R=Matrix((x,y,up)).transposed();b.tint=(.045,.046,.05)
    if par:
        c=p+up*.17*s;b.bar('blackp',p+y*.15*s,c+y*.15*s,.03,.01);b.bar('blackp',p-y*.15*s,c-y*.15*s,.03,.01);b.bar('blackp',p-y*.15*s,p+y*.15*s,.04,.012)
        b.lathe('blackp',c-aim*.14*s,aim,[(0,0),(0,.10*s),(.06*s,.125*s),(.24*s,.135*s),(.26*s,.13*s),(.245*s,.115*s)],pick(18,8,4));b.tint=(.9,.10,.03);b.lathe('lamr',c-aim*.14*s,aim,[(.245*s,.115*s),(.246*s,0)],pick(12,6,4))
        return
    b.bx('blackp',p+up*.07*s,(.34*s,.40*s,.13*s),R);b.bx('blackp',p+up*.15*s,(.16*s,.34*s,.05*s),R)
    for q in(-1,1):b.bx('blackp',p+up*.30*s+y*q*.165*s,(.15*s,.045*s,.32*s),R)
    c=p+up*.38*s;b.tint=(.06,.061,.065);b.lathe('blackp',c-aim*.19*s,aim,[(0,0),(0,.09*s),(.05*s,.125*s),(.20*s,.135*s),(.24*s,.12*s),(.42*s,.135*s),(.44*s,.13*s),(.425*s,.112*s)],pick(20,9,4));b.tint=(.55,.62,.75);b.lathe('lamg',c-aim*.19*s,aim,[(.42*s,.113*s),(.423*s,0)],pick(14,7,4))
BEAMS=[]
def onp(P,pt,lift=0):return TMX[P]@V(pt)
UPB=V((0,0,1))
feet=[]
for sx in(-1,1):
    for sy in(-1,1):
        o,i=6.25,4.51;c=onp(0,(sx*o,sy*o,0));feet.append(c)
        if c.z>1:
            head(c+V((0,0,.02)),UPB,(sx*.2-.5,.3*sy,.9));BEAMS.append((c+UPB*.4))
            q=onp(0,(sx*o,sy*i,0));
            if q.z>1:head(q,UPB,(.3,-.4,.8))
        else:head(c+V((-.3,-.3,.05)),UPB,(-.6,-.5,.5))
for t in(-2.2,0,2.2):
    for k in(0,3):
        p=onp(0,g.face(k,t,5.98,G1-.12))
        if p.z>.6:head(p,(TMX[0].to_3x3()@V((0,0,1))).normalized()*.3+UPB,(-.5,-.6,.5),.8,True)
Rt=TMX[1].to_3x3()
for xy in((.78,-.18),(-.2,.78)):head(onp(1,(*xy,ZT)),UPB+Rt@V((0,0,1))*.4,(-.1,.1,1),1.05);BEAMS.append(onp(1,(*xy,ZT))+UPB*.4)
if not FARV:
    for xy in((.45,0),(0,.45),(-.45,0),(0,-.45)):head(onp(1,(*xy,ZT)),Rt@V((0,0,1)),Rt@V((-xy[0]*.3,-xy[1]*.3,1)),.9,True)
# ---- base: I-beams on the dust, two decks, low floor plates
def ibeam(p,q,z=.15,h=.26,w=.26):
    A_,B_=V((p[0]-OX,p[1]-OY,z)),V((q[0]-OX,q[1]-OY,z));b.tint=mul((.235,.185,.135),rr(.9,1.08))
    if FARV:strip('eifsteel',A_,B_,UPB,w,h,None,4);return
    d=(B_-A_).normalized();y=UPB.cross(d)
    for o,ww,t in((UPB*(h/2-.01),w,.022),(UPB*(-h/2+.01),w,.022),(V((0,0,0)),.02,h)):strip('eifsteel',A_+o,B_+o,UPB,ww,t,None,4)
    if HQ:
        n=int((B_-A_).length/.8)
        for i in range(1,n):
            c=A_.lerp(B_,i/n)
            for s in(-1,1):b.tint=(.24,.18,.125);strip('eifsteel',c+y*s*.065-UPB*(h/2-.02),c+y*s*.065+UPB*(h/2-.02),d,.11,.012)
    for c,s in((A_,-1),(B_,1)):b.tint=(.27,.20,.14);b.bar('eifsteel',c,c+d*s*.014,w,h)
BM=[((.05,-.25),(-1.54,-3.47)),((-1.54,-3.47),(-3.05,-4.25)),((.05,-.25),(4.78,-.9)),((4.78,-.9),(6.9,3.1)),((6.9,3.1),(12.0,3.35)),((4.78,-.9),(9.3,-2.9)),((7.3,2.5),(8.7,-2.3)),((4.78,-.9),(3.4,-4.4)),((-1.54,-3.47),(3.4,-4.4)),((12.0,3.35),(13.6,-3.9)),((9.3,-2.9),(13.6,-3.9))]
for p,q in BM:ibeam(p,q)
def deck(Q,z,nb,t=.03):
    Q=[V((x-OX,y-OY,z)) for x,y in Q];n=(Q[1]-Q[0]).cross(Q[3]-Q[0]);Q=Q if n.z>0 else Q[::-1]
    a,bb,c,d=Q;L=(bb-a).length
    for i in range(nb):
        u,v=i/nb,(i+1)/nb;e=.004/L;p=[a.lerp(bb,u+e),a.lerp(bb,v-e),d.lerp(c,v-e),d.lerp(c,u+e)];dz=rr(-.002,.003) if HQ else 0;b.tint=mul((.105,.099,.097),rr(.88,1.12));o=random.randint(0,3)*.25
        w=(p[1]-p[0]).length;h=(p[3]-p[0]).length;b.add('eifdeck',[q+V((0,0,dz)) for q in p],[(0,1,2,3)],[(o,0),(o+w,0),(o+w,h),(o,h)],False)
    for i in range(4):b.tint=(.22,.17,.12);b.bar('eifsteel',Q[i]-UPB*(t+.005),Q[(i+1)%4]-UPB*(t+.005),.03,t*2)
D1=[(-1.3,2.8),(5.87,5.65),(6.85,3.0),(.04,.1)];D2=[(2.05,-5.6),(2.95,-8.3),(10.15,-5.58),(9.24,-2.87)]
deck(D1,.335,pick(6,6,1));deck(D2,.335,pick(6,6,1))
inset=lambda D,k:[tuple(sum(p[i] for p in D)/4+(q[i]-sum(p[i] for p in D)/4)*k for i in(0,1)) for q in D]
for D in(D1,D2):
    Q=inset(D,.965)
    for i in range(4):ibeam(Q[i],Q[(i+1)%4],z=.145,h=.25,w=.18)
for tri in([(.05,-.25),(4.78,-.9),(6.9,3.1)],[(4.78,-.9),(3.4,-4.4),(9.3,-2.9)],[(6.9,3.1),(4.78,-.9),(9.3,-2.9),(12,3.3)]):
    P_=[V((x-OX,y-OY,.10)) for x,y in tri];n=(P_[1]-P_[0]).cross(P_[2]-P_[0]);P_=P_ if n.z>0 else P_[::-1];b.tint=(.07,.063,.06);b.add('eifdeck',P_,[tuple(range(len(P_)))],[(v.x,v.y) for v in P_],False)
# flight cases on the far deck
def case(x,y,rz,sz,z0=.337):
    R=Matrix.Rotation(rz,3,'Z');c=V((x-OX,y-OY,z0+.10+sz[2]/2));b.tint=(.095,.088,.082)
    if FARV:b.bx('eifdeck',c,sz,R);return
    b.bx('eifdeck',c,sz,R);e=.022
    for a in range(3):
        o=[k for k in range(3) if k!=a]
        for s in(-1,1):
            for t in(-1,1):
                d=[0,0,0];d[o[0]]=s*(sz[o[0]]/2-e*.35);d[o[1]]=t*(sz[o[1]]/2-e*.35);q=[e]*3;q[a]=sz[a]+.006;b.tint=(.34,.345,.35);b.bx('blackp',c+R@V(d),q,R)
    for s in(-1,1):
        for t in(-1,1):b.tint=(.07,.07,.07);b.lathe('blackp',c+R@V((s*(sz[0]/2-.1),t*(sz[1]/2-.1)-.015,-sz[2]/2-.055)),R@V((0,1,0)),[(0,.01),(0,.045),(.03,.045),(.03,.01)],pick(12,6,4))
    if HQ:
        for s in(-1,1):b.tint=(.02,.02,.021);b.bx('blackp',c+R@V((0,s*(sz[1]/2+.004),.02)),(.17,.01,.10),R)
a0=math.atan2(2.71,7.2)
case(4.3,-7.05,a0,(1.15,.75,.75));case(5.2,-6.75,a0+.03,(1.15,.75,.75));case(5.5,-5.95,a0-.05,(.95,.65,.60));case(4.5,-6.2,a0+.4,(.75,.6,.55));case(5.18,-6.72,a0+.1,(.8,.6,.35),z0=1.10)
# yellow warning plates on the legs
if not FARV:
    for sx,sy,z in((-1,-1,7.3),(1,-1,7.3),(1,1,7.5),(-1,1,7.5)):
        k=0 if sy<0 else 2;x_=sx*(g.wo(z)+g.wi(z))/2*(1 if k==0 else -1);T=TMX[0];c=T@V(g.face(k,x_,z,g.wo(z)+.05));n_=(T.to_3x3()@V(g.nrm(k))).normalized()
        if c.z>.6:
            x1=(T.to_3x3()@V((1,0,.3))).normalized()
            b.tint=(.62,.40,.03);strip('blackp',c-x1*.24,c+x1*.24,n_,.10,.006)
            for i in range(7):b.tint=(.03,.028,.025);q=c+x1*(-.18+i*.06)+n_*.0045;strip('blackp',q-x1*.016,q+x1*.016,n_,.055,.002,None,2)
# ---- the slackline from the highest foot to just under the crown, with its sagging backup line
if not FARV:
    A_=max(feet,key=lambda v:v.z);B_=onp(1,(.55,.2,24.75));n=pick(40,16,6);b.tint=(.16,.085,.10);BT.tube(b,'webb',[A_.lerp(B_,i/n)-UPB*.35*math.sin(pi*i/n) for i in range(n+1)],.014,4,cap=False)
    if HQ:
        for s0,s1,m_ in((.06,.30,.35),(.30,.52,.25),(.52,.70,.45),(.70,.82,.55),(.82,.94,.6)):b.tint=(.16,.03,.035);f=lambda t:A_.lerp(B_,t)-UPB*.35*math.sin(pi*t);BT.tube(b,'webb',[f(s0+(s1-s0)*i/14)-UPB*m_*math.sin(pi*i/14) for i in range(15)],.008,3,cap=False)
# ---- rows of light along the chords
if not FARV:
    def led(P,pts,col=(.30,.012,.008),off=.05,step=None):
        for a,c in zip(pts,pts[1:]):
            q=clip(TMX[P]@V(a),TMX[P]@V(c),.5)
            if not q:continue
            A_,B_=q;L=(B_-A_).length;ax=(B_-A_)/max(L,1e-4);cen=TMX[P]@V((0,0,(a[2]+c[2])/2));n=((A_+B_)/2-cen);n=(n-ax*n.dot(ax)).normalized()
            b.tint=col;nd=max(1,int(L/.09)) if HQ else 1
            for i in range(nd):p_=A_.lerp(B_,(i+.25)/nd) if HQ else A_;r_=A_.lerp(B_,(i+.55)/nd) if HQ else B_;strip('lamr',p_+n*off,r_+n*off,n,.012,.010,None,2 if HQ else 3)
    for sx in(-1,1):
        for sy in(-1,1):
            led(0,[(sx*g.wo(z),sy*g.wo(z),z) for z in(0,2.9,5.3)]);led(1,[(sx*g.so(z),sy*g.so(z),z) for z in(12.05,13.5,15,17,19,21,23,25.2)])
            led(0,[(sx*g.wi(z),sy*g.wo(z),z) for z in(0,2.0)]);led(0,[(sx*g.wo(z),sy*g.wi(z),z) for z in(0,2.0)])
    for k in range(4):
        N_=pick(28,12,6);a0_=math.atan2(.428,.904);led(0,[tuple(g.face(k,3.86*math.cos(a),.40+3.86*math.sin(a),g.wo(.40+3.86*math.sin(a)))) for a in[a0_+(pi-2*a0_)*i/N_ for i in range(N_+1)]],off=.0)
L=lambda v:[round(v.x,2),round(v.z,2),round(-v.y,2)]
print('INFO tip',L(TIP),'feet',[L(f) for f in feet],'beams',[L(v) for v in BEAMS],'shaft mid',L(onp(1,(0,0,18))),L(onp(1,(0,0,12))),L(onp(1,(0,0,25))),'base',L(onp(0,(0,0,5.5))),'feet blender',[tuple(round(x,2) for x in f) for f in feet])
done(b,f'eiffela_{LOD}')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/eiffela_{LOD}.blend'))
