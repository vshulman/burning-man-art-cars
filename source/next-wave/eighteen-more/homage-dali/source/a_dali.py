# Homage au Dali (2022): two elephants on legs of stork length face each other, an obelisk with gold balls on each back.
# Legs and heights solved from three photos (dl/solve.py, 9 m tall), body and head measured in the side view of 240 and the front view of 144.
from nwlib import *
import json,sdfl
from sdfl import *
random.seed(48);rng=np.random.default_rng(48)
MEAN.update(hide=(0.255,0.127,0.06),limb=(0.208,0.106,0.059),suzani=(.302,.163,.073),alu=(.79,.79,.79),gold=(.544,.531,.506),ivory=(.79,.79,.79),black=(.5,.5,.5),pale=(.5,.5,.5))
for k_ in MEAN:
    if k_ not in M:mm(k_,(1,1,1),.5,.8 if k_=='gold' else 0)
S=json.load(open('dl/sol.json'))['P'];a_=math.radians(28.5);hx,lf=(math.cos(a_),-math.sin(a_)),(math.sin(a_),math.cos(a_))
Pt={k:V((v[0]*hx[0]+v[1]*hx[1],v[0]*lf[0]+v[1]*lf[1],max(0,v[2]))) for k,v in S.items()}
X=lambda px:(px-365)/423;Z=lambda py:9-(py-150)/423
b=K();SK=K();NR=[]
HIDE=(.215,.088,.026)
# ---- the body
h=pick(.0125,.024,.05);v_=Vol((-1.45,-1.05,5.55),(1.80,1.05,8.0),h)
e=v_.ell;c=v_.cap
e((-.52,0,7.10),(.46,.335,.44),.10);e((-.05,0,7.08),(.55,.345,.43),.12);e((.38,0,7.13),(.42,.335,.47),.12);e((.60,0,7.30),(.30,.25,.36),.12)     # rump, barrel, shoulders, root of the neck
e((-.72,.16,7.10),(.26,.20,.36),.10);e((-.72,-.16,7.10),(.26,.20,.36),.10);e((.45,.19,6.98),(.24,.17,.38),.10);e((.40,-.19,6.98),(.24,.17,.38),.10)
c((.55,0,7.40),(.95,0,7.47),.245,.20,.10);e((.60,0,7.02),(.14,.16,.16),.10)
c((-.95,0,7.45),(.55,0,7.58),.03,.035,.10)                          # the line of the spine
e((.98,0,7.45),(.17,.19,.22),.06);e((1.07,.085,7.57),(.13,.105,.115),.07);e((1.07,-.085,7.57),(.13,.105,.115),.07);e((1.12,0,7.43),(.14,.15,.17),.06)   # skull with its two domes, brow
e((1.05,.13,7.27),(.115,.075,.12),.05);e((1.05,-.13,7.27),(.115,.075,.12),.05);e((1.00,0,7.16),(.13,.07,.09),.05)        # cheeks, lower lip
for s in(-1,1):
    e((1.118,s*.165,7.50),(.055,.030,.045),.02);e((1.125,s*.180,7.487),(.034,.022,.024),.008,cut=True);e((1.118,s*.172,7.487),(.022,.018,.020),0);c((1.07,s*.172,7.530),(1.165,s*.160,7.528),.014,.010,.018);c((1.08,s*.176,7.455),(1.155,s*.166,7.455),.010,.008,.016)
    c((1.075,s*.115,7.235),(1.095,s*.135,7.165),.062,.050,.03)      # sockets of the tusks
tr=[(1.13,0,7.36,.125),(1.165,0,7.22,.112),(1.172,0,7.08,.094),(1.170,0,6.96,.078),(1.195,0,6.865,.066),(1.27,0,6.810,.056),(1.37,0,6.790,.051),(1.46,0,6.812,.046),(1.54,0,6.865,.041),(1.63,0,6.905,.036)]
v_.chain([tuple(p) for p in cat(tr,4)],.03);e((1.655,0,6.915),(.03,.034,.026),.01)
e((1.675,.012,6.918),(.02,.007,.007),.004,cut=True);e((1.675,-.012,6.918),(.02,.007,.007),.004,cut=True)
# upper legs down to the first joint
hip={'HR':(-.70,-.17,6.95,.21),'HL':(-.66,.17,6.95,.21),'FR':(.38,-.20,6.95,.19),'FL':(.50,.19,6.95,.19)}
LR=.088
for k,q in hip.items():
    u=Pt[k+'u'];m1=[q[i]+(u[i]-q[i])*.45 for i in range(3)];m2=[q[i]+(u[i]-q[i])*.8 for i in range(3)]
    v_.chain([tuple(p) for p in cat([q,(*m1,.142),(*m2,.098),(*u,.086)],4)],.06);d=(u-V(q[:3])).normalized();w=u-d*.03
    e(tuple(w),(.105,.105,.085),.05);o=V((-d.z,0,d.x)).normalized() if abs(d.y)<.9 else V((1,0,0));e(tuple(w+o*.05),(.065,.07,.075),.04)
if LOD<2:   # folds of the skin: rings round the trunk, slanting folds on shoulder, neck, flank and legs
    amp=.0105 if HQ else .007
    def folds(x,y,z):
        wz=.022*np.sin(x*11+2.1*np.sin(y*9+z*4))+.013*np.sin(x*23-y*17+z*6);z=z+wz;q_=.55+.45*np.sin(x*13+y*8+z*9)*np.sin(z*17-y*11)
        o=0*(x+y+z);g=np.clip((1.34-x)/.05,0,1)*np.clip((x-.98)/.06,0,1)*np.clip((7.34-z)/.05,0,1);ph=(z+.25*np.abs(y))*2*pi/.036;o=o+g*np.sin(ph+.8*np.sin(y*30))*amp*.75
        w=.5+.5*np.sin(x*4.1+1.3)*np.sin(z*3.3+y*2.);ph2=(z*.35-x*.9+.12*np.sin(z*7+y*5))*2*pi/.052;nk=np.clip((.86-x)/.1,0,1)*np.clip((x-.25)/.15,0,1)*np.clip((z-6.85)/.12,0,1);o=o+nk*np.sin(ph2)*amp*.9*w*q_
        ph3=(z*.95+x*.30+.10*np.sin(x*9+y*6))*2*pi/.060;lg=np.clip((6.95-z)/.15,0,1)*np.clip((z-6.0)/.2,0,1);o=o+lg*np.sin(ph3)*amp*.8*(.4+.6*w)*q_
        ph4=(z*.6+np.abs(x+.7)*.8+.13*np.sin(x*6-z*5))*2*pi/.066;rm=np.clip((-.25-x)/.2,0,1)*np.clip((z-6.9)/.1,0,1);o=o+rm*np.sin(ph4)*amp*.7*w*q_
        hd=np.clip((x-.95)/.1,0,1)*np.clip((z-7.15)/.1,0,1)*np.clip((1.3-x)/.1,0,1);re=np.sqrt((x-1.118)**2+(z-7.487)**2);o=o+hd*np.sin(re*2*pi/.030+2*np.sin(np.arctan2(z-7.487,x-1.118)*3))*.004*np.clip((re-.045)/.03,0,1)*np.clip((.20-re)/.1,0,1)
        return o+.006*np.sin(x*9+1.7*np.sin(y*8))*np.sin(z*11+y*4)
    v_.bump((-1.45,-1.05,5.6),(1.8,1.05,8.),folds)
vv,ff,nn=v_.mesh()
vv_,ff_=dec(vv,ff,pick(34000,5200,520));nn_=v_.grad(vv_)
def skin(M_,P,F,N,tintf,m='hide'):   # puts a statue into the piece, in its own pose
    vi,F2,uv=boxuv(P,F,N);Q=P[vi];Nn=N[vi];T=tintf(Q,Nn);SK.tint=(1,1,1);SK.add(m,[tuple(M_@V(q)) for q in Q],[tuple(f) for f in F2],[tuple(u) for u in uv],True);R=M_.to_3x3();TI=SK.t[m];me=MEAN[m]
    for i in range(len(Q)):TI[len(TI)-len(Q)+i]=tuple(min(2,T[i,k]/me[k]) for k in range(3))
    NR.extend([tuple(R@V(n)) for n in Nn])
g1=np.random.default_rng(1)
def body_tint(P,N):  # orange-brown where hands and weather polished it, grey chalk on the back, dark below and in the folds
    l=noise3(P,3.2,np.random.default_rng(5));l2=noise3(P,9,np.random.default_rng(6));up=np.clip(N[:,2],0,1);T=np.array(HIDE)[None]*(1+.16*l+.08*l2)[:,None]
    bk=np.clip((.55-P[:,0])/.5,0,1)*np.clip((P[:,2]-6.9)/.4,0,1);gr=np.clip(bk*(.40+.3*l)+.15*up,0,.65)[:,None];T=T*(1-gr)+np.array([.170,.105,.070])*gr
    hd=np.clip((P[:,0]-.85)/.2,0,1)[:,None]*np.clip((P[:,2]-7.0)/.2,0,1)[:,None];T=T*(1-hd)+np.array([.300,.135,.060])*hd*(1+.15*l)[:,None]
    cv=sum(v0.at(P+N*q)-q for q in(.022,.045))/.02;dk=np.clip(-cv*1.1,0,.8)[:,None];T=T*(1-dk)+np.array([.035,.016,.009])*dk;T=T*(1+np.clip(cv,0,.5)*.5)[:,None];l3=noise3(P,1.9,np.random.default_rng(9));st=np.clip(l3*.8-.25+np.clip(.2-P[:,0],0,1)*.35,0,.62)[:,None];T=T*(1-st)+np.array([.075,.040,.024])*st
    be=np.clip(-N[:,2]-.3,0,1)[:,None]*.45;T=T*(1-be)
    ey=(np.abs(P[:,0]-1.118)<.022)&(np.abs(P[:,2]-7.487)<.017)&(np.abs(P[:,1])>.155);T[ey]=(.012,.008,.006);tk=np.clip((P[:,0]-1.22)/.15,0,1)[:,None]*np.clip((6.98-P[:,2])/.06,0,1)[:,None]*.8;T=T*(1-tk)+np.array([.03,.02,.015])*tk;return np.clip(T,.004,1)
# ---- an ear: a wide leaf with a rolled edge and folds that fan out below
OUT=[(.10,.25),(.02,.27),(.14,.262),(.25,.245),(.38,.225),(.50,.175),(.585,.095),(.605,.015),(.56,-.06),(.50,-.11),(.45,-.17),(.405,-.25),(.375,-.34),(.345,-.44),(.30,-.525),(.23,-.565),(.15,-.575),(.07,-.535),(.01,-.45),(-.02,-.34),(-.03,-.22),(-.03,-.08),(-.02,.10)][1:]
def ear(s):
    C=np.array((.20,-.10));O=np.array(cat([*OUT,OUT[0]],pick(6,2,1)))[:-1] if LOD<2 else np.array(OUT[::2]);n=len(O);rs=pick([0,.15,.3,.45,.6,.74,.85,.93,.975,1],[0,.4,.75,.95,1],[0,1]);hu=V((-.34,s*.94,0)).normalized();hv=V((-.235,s*.10,.97)).normalized();hn=hu.cross(hv)*s;base=V((.985,s*.155,7.43))
    def at(u,v,side):
        r=math.hypot(u-.05,v-.05);w=.055*math.sin(min(1,max(0,u/.6))*pi*.9)-.10*max(0,u)**1.5;q=math.atan2(u-.06,-(v-.12));fo=max(0,min(1,(-v-.02)/.35))
        w+=.017*fo*math.sin(q*17+1.5*math.sin(v*9))+.008*math.sin(u*19+v*13)+.010*math.sin(v*23-u*6);k=1
        return base+hu*u+hv*v+hn*(w)
    for side in(1,-1):
        G=[];U=[]
        for r in rs:
            row=[];ur=[]
            for i in range(n+1):
                q=C+(O[i%n]-C)*r;t=.015*(1-r**7)+.006*math.exp(-((r-.93)/.05)**2)-(.015 if r>=1 else 0)*0;p=at(q[0],q[1],side)+hn*side*max(0,t) ;row.append(p);ur.append((q[0]+2*s,q[1]))
            G.append(row);U.append(ur)
        P=np.array([[tuple(p) for p in r] for r in G]);N=np.zeros_like(P);du=np.gradient(P,axis=0);dv=np.stack([np.roll(P[:,:-1],-1,1)-np.roll(P[:,:-1],1,1)],0)[0];dv=np.concatenate([dv,dv[:,:1]],1);N=np.cross(du,dv);N[0]=N[1].mean(0);N/=np.linalg.norm(N,axis=2)[...,None]+1e-9;tgt=np.array(hn)*side;N*=np.sign((N@tgt))[...,None]
        m=len(rs);Q=P.reshape(-1,3);NQ=N.reshape(-1,3);F=[]
        for i in range(m-1):
            for j in range(n):
                a,b_,c_,d=i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j
                for t in((a,b_,c_),(a,c_,d)):
                    nf=np.cross(Q[t[1]]-Q[t[0]],Q[t[2]]-Q[t[0]]);
                    if np.linalg.norm(nf)>1e-9:F.append(t if nf@tgt>0 else t[::-1])
        Q=np.array(base)+(Q-np.array(base))*1.13;yield Q,np.array(F),NQ,np.array([u for r in U for u in r])
EARS=[q for s in(-1,1) for q in ear(s)]
def ear_tint(P,N):l=noise3(P,7,np.random.default_rng(7));return np.clip(np.array([.27,.125,.055])[None]*(1+.16*l)[:,None],.01,1)
# ---- leg below the first joint: bowed bones with a knuckle in the middle, long sinews, a joint with a dark bolt hole
def limb(b,M_,k):
    u,l,f=Pt[k+'u'],Pt[k+'l'],Pt[k+'f'];f=V((f.x,f.y,-.04));rg=np.random.default_rng(hash(k)%99+3 if 0 else {'HR':3,'HL':4,'FR':5,'FL':6}[k]);n=pick(18,9,4)
    for a,c_,r0,r1 in((u,l,.084,.080),(l,f,.084,.060)):
        d=(c_-a).normalized();L=(c_-a).length;x=d.orthogonal().normalized();y=d.cross(x);bow=V((rg.normal()*.03,rg.normal()*.03,0));m=pick(40,12,2);G=[];U=[];ph=rg.uniform(0,6.3,6);o=rg.uniform(0,9)
        for i in range(m+1):
            t=i/m;s=t*L;r=r0+(r1-r0)*t;r*=1-.13*math.sin(pi*t)**1.0;r+=.020*math.exp(-(s/.075)**2)+.022*math.exp(-((L-s)/.085)**2)*(1 if c_ is l else .0);r+=.012*math.exp(-((s-.30)/.10)**2)*(1 if a is u else .5)
            if c_ is f:r+=.018*math.exp(-((L-s)/.10)**2)
            r*=1+.035*math.sin(s*3.1+ph[0])+.022*math.sin(s*7.7+ph[1]);p=a+d*s+bow*math.sin(pi*t)+x*.010*math.sin(s*4.3+ph[2])+y*.010*math.sin(s*3.7+ph[3]);R_=[];W=[]
            for j in range(n+1):
                h_=2*pi*j/n;q=1+(.055*math.sin(3*h_+s*1.1+ph[4])+.035*math.sin(5*h_-s*1.7+ph[5])+.03*math.cos(2*h_+s*.6) if LOD<2 else 0);R_.append(M_@(p+(x*math.cos(h_)+y*math.sin(h_))*r*q));W.append((s+o,j/n*.52))
            G.append(R_);U.append(W)
        b.tint=vary((.165,.080,.042),.16);b.grid('limb',G,U,flip=True)
        if LOD<2:  # the collar where two castings meet
            for s,rr_ in((.0,.101),):
                b.tint=(.085,.040,.022);b.lathe('limb',M_@(a+d*s),M_.to_3x3()@d,[(-.016,rr_*.86),(-.012,rr_),(.012,rr_),(.020,rr_*.90)],n)
            w=(x*.6+y*.8).normalized()
            for sg in(1,-1):b.tint=(.008,.007,.006);b.lathe('limb',M_@(a-d*.045+w*sg*.082),M_.to_3x3()@(w*sg),[(0,.030),(.019,.026),(.0191,0)],pick(10,5,3))
    # a flat steel foot plate, mostly under the dust
    if LOD<2:b.tint=(.20,.165,.125);b.bx('iron',M_@V((f.x,f.y,.008)),(.24,.20,.02),Matrix.Rotation(rg.uniform(0,3),3,'Z'));b.tint=(.11,.06,.035);b.lathe('limb',M_@V((f.x,f.y,-.01)),(0,0,1),[(0,.12),(.02,.118),(.05,.088),(.10,.075)],pick(16,8,4))
def drape(x,a,off):  # where a cloth over the back lies at place x, angle a from straight up
    o=np.array((x,0,7.16));d=np.array((0,math.sin(a),math.cos(a)));t=np.linspace(.1,.62,80);q=v0.at(o+d*t[:,None]);k=np.argmax(q>off) or 79;t0=t[k];return V(o+d*t0)
v0=v_
def cloth(b,M_,s0):
    nx,na=pick((34,64,),(14,22),(3,8))[0:2];x0,x1=X(165),X(492);A=1.98;off=.022 if LOD<2 else .05;G=[];U=[];D=[]
    for i in range(nx+1):
        x=x0+(x1-x0)*i/nx;row=[];D.append([drape(x,a,off) for a in lin_(-A,A,na)])
    P=np.array([[tuple(p) for p in r] for r in D])
    from scipy.ndimage import gaussian_filter as gf
    P=gf(P,(1.2 if LOD<2 else .1,1.5 if LOD<2 else .1,0),mode='nearest')
    # below the widest part the cloth hangs straight down
    half=na//2
    for i in range(nx+1):
        for s in(-1,1):
            w=0
            for j in range(half,-1,-1) if s<0 else range(half,na+1):
                w=max(w,abs(P[i,j,1]));P[i,j,1]=s*w if abs(j-half)>1 else P[i,j,1]
    # lower edge: rounded towards the front
    ln=np.zeros(P.shape[:2])
    for i in range(nx+1):
        for s in(-1,1):
            J=list(range(half,-1,-1)) if s<0 else list(range(half,na+1));acc=[0]
            for a_i,b_i in zip(J,J[1:]):acc.append(acc[-1]+np.linalg.norm(P[i,a_i]-P[i,b_i]))
            tot=.79-.05*max(0,(i/nx-.6)/.4)**2*1.5;Q=P[i,J].copy();tg=np.linspace(0,tot,len(J))
            for c_ in range(3):P[i,J,c_]=np.interp(tg,acc,Q[:,c_]) if tot<=acc[-1] else np.interp(tg,acc+[tot],list(Q[:,c_])+[Q[-1,c_]-(tot-acc[-1])*(c_==2)])
            P[i,J,0]+=.0;P[i,J,1]+=s*.006*np.sin(tg*14+i*.7)*np.clip(tg/.5,0,1);ln[i,J]=tg/tot
    b.tint=MEAN['suzani'] if LOD<2 else(.20,.11,.05)
    for s in(-1,1):
        J=list(range(half,-1,-1)) if s<0 else list(range(half,na+1));G=[[M_@V(P[i,j]) for j in J] for i in range(nx+1)];U=[[(i/nx*.995+.0025,(1-ln[i,j])*.995+.0025) for j in J] for i in range(nx+1)]
        b.grid('suzani',G,U,flip=s<0)
        if LOD<2:b.grid('black',[[M_@V(P[i,j])-(M_.to_3x3()@V((0,s*.006,.004))) for j in J] for i in range(nx+1)],[[(i*.1,j*.1) for j in J] for i in range(nx+1)],flip=s>0) if 0 else None
        # fringe: lace loops with drops, pale
        if HQ:
            E_=[V(P[i,J[-1]]) for i in range(nx+1)]
            for i in range(nx):
                for t in(.25,.75):
                    p=E_[i].lerp(E_[i+1],t);L=.030+.045*abs(math.sin((i+t)*.9))**.7;b.tint=vary((.52,.45,.33),.15);q=p+V((rr(-.004,.004),s*.003,-L));b.tube('pale',[M_@p,M_@q],.0028,3,cap=False);b.lathe('pale',M_@(q-V((0,0,.014))),(0,0,1),[(0,0),(.006,.006),(.014,.0045),(.019,0)],5)
            for ed,x_ in((0,-1),(nx,1)):   # knotted border along the front and back edge
                for k in range(2,len(J)-1):
                    for t in(0,.5):p=V(P[ed,J[k]]).lerp(V(P[ed,J[min(len(J)-1,k+1)]]),t);b.tint=vary((.50,.43,.32),.15);b.ball('pale',M_@(p+V((x_*.010,s*.004,.002))),.0085,5)
        elif NEAR:
            b.tint=(.45,.38,.28);b.tube('pale',[M_@(V(P[i,J[-1]])-V((0,0,.02))) for i in range(nx+1)],.018,3,cap=False)
lin_=lambda a,b_,n:[a+(b_-a)*i/n for i in range(n+1)]
def dark(b,M_,P,r,n=8):b.tint=(.016,.015,.016);b.tube('black',[M_@V(p) for p in P],r,pick(n,5,3),cap=LOD<2)
def obelisk(b,M_):
    zb=Z(698);zs=Z(212);zt=9.0;w0,w1=.305,.155;c_=lambda w,z:[V((x,y,z)) for x,y in((-w,-w),(w,-w),(w,w),(-w,w))];A_,B_=c_(w0,zb),c_(w1,zs);T_=V((0,0,zt));R=M_
    for i in range(4):
        j=(i+1)%4;p,q,r,s=A_[i],A_[j],B_[j],B_[i];m=pick(10,3,1);b.tint=vary((.40,.43,.48),.03)
        G=[[R@(p.lerp(s,t/m).lerp(q.lerp(r,t/m),u/2)) for u in range(3)] for t in range(m+1)] if LOD<2 else [[R@p,R@q],[R@s,R@r]];U=[[(u*.12+i*.37,t/m*.45+i*.31) for u in range(len(G[0]))] for t in range(len(G))];b.grid('alu',G,U,flip=True,smooth=False)
        b.tint=(.46,.46,.47);b.add('alu',[R@s,R@r,R@T_],[(0,1,2)],[(0,0),(.3,0),(.15,.2)],False)
    b.tint=(.085,.085,.09);b.add('alu',[R@p for p in A_[::-1]],[(0,1,2,3)],[(0,0),(.6,0),(.6,.6),(0,.6)],False)
    b.tint=(.10,.095,.09);b.tube('iron',[R@V((0,0,7.50)),R@V((0,0,zb))],.030,pick(10,5,3))
    if LOD<2:
        for s in(-1,1):b.tint=(.08,.075,.07);b.bar('iron',R@V((-.22*s,-.22,zb-.02)),R@V((.22*s,.22,zb-.02)),.04,.02)
    GO=lambda:vary((.56,.335,.085),.07)
    for s in(-1,1):   # five balls on the right and on the left side, larger towards the foot
        for py,r in((245,.041),(307,.053),(385,.080),(483,.103),(612,.153)):
            z=Z(py);w=w0+(w1-w0)*(z-zb)/(zs-zb);b.tint=GO();b.ball('gold',R@V((-.01,s*(w+r*.12),z)),r,pick(24 if r>.07 else 16,10,5))
    for x,y in((-1,-1),(1,-1),(1,1),(-1,1)):
        d=V((x,y,0)).normalized();p=V((x*w0,y*w0,zb+.02));q=p+d*.055+V((0,0,.02));b.tint=(.30,.24,.14);b.tube('gold',[R@(p-d*.05),R@q],.008,pick(6,4,3));b.tint=GO();b.ball('gold',R@(q+d*.04),.062,pick(18,8,5))
def brow(b,M_):  # embroidered triangle on the forehead with lace around it
    n=pick(12,5,1);P=[];U=[];F=[];o=np.array((1.02,0,7.42))
    def on(y,z):  # on the skin, looked for from the front
        t=np.linspace(.0,.40,90);q=v0.at(np.stack([1.0+t,0*t+y,0*t+z],1));k=89-np.argmax(q[::-1]<.006);return V((1.0+t[min(89,k+1)]+.006,y,z))
    top,bot=7.615,7.33;W=.135;ix={}
    for i in range(n+1):
        z=top+(bot-top)*i/n;w=W*(1-i/n)
        for j in range(n-i+1):
            y=-w+2*w*j/max(1,n-i) if n>i else 0;ix[i,j]=len(P);P.append(M_@on(y,z));U.append((.5+y*1.9,.5+(z-7.47)*1.9))
    for i in range(n):
        for j in range(n-i):
            F.append((ix[i,j],ix[i+1,j],ix[i,j+1]))
            if j<n-i-1:F.append((ix[i,j+1],ix[i+1,j],ix[i+1,j+1]))
    b.tint=(.40,.22,.07);b.add('suzani',P,F,U,True)
    if HQ:
        E_=[(-W+2*W*t/16,top) for t in range(17)]+[(W*(1-t/16),top+(bot-top)*t/16) for t in range(1,17)]+[(-W*t/16,bot+(top-bot)*t/16) for t in range(1,16)]
        for k,(y,z) in enumerate(E_):
            p=on(y,z);b.tint=vary((.60,.50,.32),.12);b.ball('pale',M_@p,.011,6)
            L=.03+.03*(k%2)+(.05 if abs(y)<.012 and z<7.4 else 0);q=V((p.x+.008,p.y,p.z-L));b.tube('pale',[M_@p,M_@q],.003,3,cap=False);b.lathe('pale',M_@(q-V((0,0,.012))),(0,0,1),[(0,0),(.006,.0065),(.013,.005),(.018,0)],5)
def elephant(M_):
    skin(M_,vv_,ff_,nn_,body_tint)
    for Q,F,N,uv in EARS:
        T=ear_tint(Q,N);SK.tint=(1,1,1);R=M_.to_3x3();SK.add('hide',[tuple(M_@V(q)) for q in Q],[tuple(int(i) for i in f) for f in F],[tuple(u) for u in uv],True);TI=SK.t['hide'];NR.extend([tuple(R@V(n)) for n in N])
        for i in range(len(Q)):TI[len(TI)-len(Q)+i]=tuple(min(2,T[i,k]/MEAN['hide'][k]) for k in range(3))
    for k in hip:limb(b,M_,k)
    cloth(b,M_,0);obelisk(b,M_)
    for s in(-1,1):   # tusks
        P=cat([(1.085,s*.128,7.20,.033),(1.115,s*.150,7.11,.031),(1.155,s*.160,7.03,.026),(1.21,s*.155,6.985,.018),(1.255,s*.146,6.980,.006)],pick(4,2,1));b.tint=(.66,.60,.47);b.tube('ivory',[M_@V(p[:3]) for p in P],[float(p[3]) for p in P],pick(12,6,4))
    if LOD<2:
        brow(b,M_)
        for x in(-.36,.10):   # girths, buckles, loose ends
            A_=[x]+[0];P=[]
            for a in lin_(1.75,2*pi-1.75,pick(18,8,2)):P.append(drape(x,a,.014))
            b.tint=(.018,.017,.018);b.board('black',[M_@p for p in P],[M_.to_3x3()@((p-V((x,0,7.1))).normalized()) for p in P],.045,.006) if hasattr(b,'board') else None
            p=drape(x,pi-.35,.02);b.tint=(.22,.20,.17);b.lathe('iron',M_@p,M_.to_3x3()@V((0,.3,-1)),[(0,.032),(.010,.03),(.012,0)],pick(12,6,4));dark(b,M_,[p,p+V((.02,.02,-.10)),p+V((.05,.03,-.19))],.010,5)
        rg=random.Random(4)   # black cloth wound round the bend of the trunk, with torn ends
        T_=[V(p[:3]) for p in cat(tr,6)];R_=[p[3] for p in cat(tr,6)]
        for w in range(pick(7,4,1)):
            i0=rg.uniform(26,46);P=[];sl=rg.uniform(.15,.75)*rg.choice([-1,1]);ro=rg.uniform(.010,.026)
            for k in range(pick(14,7,4)):
                i=i0+k*sl;j=max(0,min(len(T_)-2,int(i)));c_=T_[j].lerp(T_[j+1],min(1,max(0,i-j)));d=(T_[j+1]-T_[j]).normalized();u=V((0,1,0));v=d.cross(u);a=k*.72+w*1.7;r=R_[j]+.004+rg.uniform(0,.012);P.append(c_+(u*math.cos(a)+v*math.sin(a))*r)
            dark(b,M_,P,[ro*rg.uniform(.6,1.25) for _ in P],6)
        for w in range(pick(16,7,0)):   # rags
            i=rg.uniform(26,50);j=min(len(T_)-2,int(i));p=T_[j]+V((0,rg.uniform(-1,1)*R_[j],-R_[j]*.6));L=rg.uniform(.07,.20);W=rg.uniform(.012,.035);o=V((rg.uniform(-.06,.05),rg.uniform(-.05,.05),-L));x=V((rg.uniform(-1,1),rg.uniform(-1,1),.2)).normalized();m=4;G=[]
            for k in range(m+1):
                t=k/m;q=p+o*t+V((math.sin(t*5+w)*.012,math.cos(t*4+w)*.012,0));ww=W*(1-t**2*.9);G.append([M_@(q-x*ww),M_@(q+V((.006,.006,0))),M_@(q+x*ww)])
            b.tint=(.018,.017,.018);U=[[(u*.03,k*.03) for u in range(3)] for k in range(m+1)];b.grid('black',G,U);b.grid('black',G,U,flip=True)
        kn=V((1.50,0,6.80))
        for w in range(pick(6,3,0)):dark(b,M_,[kn+V((rg.uniform(-.05,.03),rg.uniform(-.05,.05),rg.uniform(-.03,.05))) for _ in range(6)],rg.uniform(.012,.022),6)
        for w in range(pick(5,2,0)):
            p=kn+V((rg.uniform(-.30,.03),rg.uniform(-.05,.05),-.02));dark(b,M_,[p,p+V((rg.uniform(-.03,.03),rg.uniform(-.04,.04),-rg.uniform(.05,.09))),p+V((rg.uniform(-.04,.05),rg.uniform(-.06,.06),-rg.uniform(.09,.15)))],[.013,.008,.002],4)
        tp=cat([(-.95,0,7.38,.030),(-1.06,0,7.26,.024),(-1.13,0,7.08,.019),(-1.155,0,6.85,.015),(-1.13,0,6.68,.013)],pick(6,2,1));b.tint=(.15,.085,.05);b.tube('limb',[M_@V(p[:3]) for p in tp],[float(p[3]) for p in tp],pick(8,4,3))
        for w in range(pick(16,5,0)):o=V((-1.13,0,6.70));dark(b,M_,[o,o+V((rg.uniform(-.03,.04),rg.uniform(-.03,.03),-.10)),o+V((rg.uniform(-.03,.10),rg.uniform(-.05,.05),-rg.uniform(.16,.27)))],[.008,.006,.0015],3)
SEP=10.6
for s in(-1,1):elephant(Matrix.Translation((s*SEP,0,0))@Matrix.Rotation(0 if s<0 else pi,4,'Z'))
print({k:tuple(round(x,2) for x in v) for k,v in Pt.items() if k[-1] in'fl' and len(k)==3})
e=empty('dali');o=SK.make('body2',parent=e)[0];o.data.normals_split_custom_set_from_vertices(NR);b.make('body',parent=e)
KS=1.083
for o in sc.objects:
    if o.type=='MESH':o.data.transform(Matrix.Scale(KS,4))   # the maker says 32 feet
t={o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in sc.objects if o.type=='MESH'};print('TRIS dali',LOD,sum(t.values()),t);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/dali_{LOD}.blend'))
