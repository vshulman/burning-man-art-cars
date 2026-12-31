# Stone 27 (Benjamin Langholz, 2019): 27 basalt boulders and one on the ground, hung in a rising ring from a mast and three pairs of columns; people climbed it step by step.
# Places are solved from two photos (s27/solve.py), times 1.1 for real metres. x right, y away, z up
from nwlib import *
import json
random.seed(27);rng=np.random.default_rng(27)
NEW=dict(stone=(.41,.408,.406),wire=(.46,.43,.385),lens=(1,1,1),cloth=(.5,.5,.5));MEAN.update(NEW)
for k_ in('stone','wire','lens'):mm(k_,(1,1,1),.6 if k_!='wire' else .4,.8 if k_=='wire' else 0)
S=json.load(open('s27/sol.json'));F=1.1;W=lambda n:V((S[n][0]*F,-S[n][1]*F,max(0,S[n][2])*F));Z=V((0,0,1))
b=K();ST=K();NRM=[]                          # iron and cables; stones, with their own smooth normals
RUST=(.135,.082,.046);DARK=(.060,.043,.035);BLK=(.020,.020,.021);WIRE=(.56,.55,.52);CL=(.30,.295,.285)
def cube(n):  # cube blown up to a ball: six faces of n x n, corners not shared between faces
    vs,fs,ax=[],[],[]
    for a in range(3):
        for s in(-1,1):
            o=len(vs)
            for i in range(n+1):
                for j in range(n+1):
                    p=[0,0,0];p[a]=s;p[(a+1)%3]=math.tan((i/n*2-1)*pi/4);p[(a+2)%3]=math.tan((j/n*2-1)*pi/4);l=math.sqrt(sum(q*q for q in p));vs.append([q/l for q in p]);ax.append((a,s))
            for i in range(n):
                for j in range(n):
                    q=o+i*(n+1)+j;f=(q,q+n+1,q+n+2,q+1);fs.append(f if s>0 else f[::-1])
    return np.array(vs),fs,ax
def wave(q,rg,k,n=5):  # smooth noise in space, about -1 to 1
    o=np.zeros(len(q))
    for i in range(n):
        d=rg.normal(size=3);d/=np.linalg.norm(d);e=np.cross(d,rg.normal(size=3));o+=np.sin((q@d)*k*rg.uniform(.7,1.4)+rg.uniform(0,6.3)+1.3*np.sin((q@e)*k*.8+rg.uniform(0,6.3)))
    return o/n**.5/1.2
CU={}
def rock(c,sz,yaw,seed,n,tint,tilt=(0,0),sharp=11,planes=15,rough=1):
    rg=np.random.default_rng(seed)
    if n not in CU:CU[n]=cube(n)
    D,fs,ax=CU[n]
    # slabs broken from a lava flow: a flat worn top and bottom, five to seven steep broken sides, some corners knocked off
    k=int(rg.integers(5,8));a0=np.arange(k)*2*pi/k+rg.uniform(0,6.3)+rg.normal(size=k)*.24;P=np.c_[np.cos(a0),np.sin(a0),rg.normal(size=k)*.30-.10];h=rg.uniform(.80,1.0,k)
    j=3;Q0=rg.normal(size=(j,3));Q0/=np.linalg.norm(Q0,axis=1)[:,None];P=np.vstack([P,Q0,[[rg.normal()*.12,rg.normal()*.12,1],[rg.normal()*.24,rg.normal()*.24,-1]]]);h=np.r_[h,rg.uniform(.98,1.2,j),rg.uniform(.60,.70),rg.uniform(.64,.80)];P/=np.linalg.norm(P,axis=1)[:,None]
    def surf(D):
        q=np.clip(D@P.T,0,None)/h;r=(np.sum(q**sharp,1)+.03)**(-1/sharp)
        X=D*r[:,None];w=1+rough*(.040*wave(X,rg2(1),3.2)+.026*wave(X,rg2(2),7.5)+.013*wave(X,rg2(3),17)*(1 if n>8 else 0)+.0065*wave(X,rg2(4),38)*(1 if n>14 else 0))
        if n>8:
            q=X[:,2]*3.6+.95*wave(X,rg2(5),2.4)+rg.bit_generator.state['state']['state']%7*.0;st=q-np.floor(q);w=w-rough*.017*(1-np.abs(D[:,2])**2)*np.clip((st-.72)/.28,0,1)**.7*np.clip(.5+wave(X,rg2(6),2.2),0,1);w=w-rough*.022*np.clip(1-np.abs(wave(X,rg2(7),5.0))*4,0,1)
        # chips: shallow bites with a sharp rim
        for i in range(12):
            g=rg2(20+i);d=g.normal(size=3);d/=np.linalg.norm(d);t=(D@d)-g.uniform(.80,.93);w=w-rough*np.clip(t,0,.12)*g.uniform(.35,.95)
        return X*w[:,None]*np.array(sz)/2*np.array([1.0,1.0,1.36])
    rg2=lambda k:np.random.default_rng(seed*100+k)
    X=surf(D);e=2e-3;t1=np.cross(D,[.31,.52,.79]);t1/=np.linalg.norm(t1,axis=1)[:,None];t2=np.cross(D,t1);U=D+t1*e;Q=D+t2*e
    N=np.cross(surf(U/np.linalg.norm(U,axis=1)[:,None])-X,surf(Q/np.linalg.norm(Q,axis=1)[:,None])-X);N*=np.sign((N*D).sum(1))[:,None];N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
    R=np.array(Matrix.Rotation(yaw,3,'Z')@Matrix.Rotation(tilt[0],3,'X')@Matrix.Rotation(tilt[1],3,'Y'));of=rg.uniform(0,9,2)
    uv=[(X[i,(a+1)%3]+of[0]+a*.37,X[i,(a+2)%3]*(1 if s>0 else -1)+of[1]) for i,(a,s) in enumerate(ax)];Xw=X@R.T+np.array(c)
    # sun-bleached and dusty on top, browner below
    up=np.clip((N@R.T)[:,2],-1,1);bl=.5+.5*wave(X/np.array(sz)*2,rg2(9),2.6);T=np.array(tint)[None]*(1+.13*(bl-.5)[:,None]);T=T*(1+.0*bl[:,None]);du=np.clip(up*1.5-.35,0,1)[:,None]*(.38+.30*bl[:,None]);T=T*(1-du)+np.array([.44,.385,.32])*du;T=T*(1-.18*np.clip(-up,0,1))[:,None]
    ST.tint=(1,1,1);o=len(NRM);ST.add('stone',[tuple(v) for v in Xw],fs,uv,True);TI=ST.t['stone'];m=MEAN['stone']
    for i in range(len(Xw)):TI[len(TI)-len(Xw)+i]=tuple(min(2,T[i,k]/m[k]) for k in range(3))
    NRM.extend((N@R.T).tolist())
    return lambda d:V(surf(np.array([(np.array(d)@R)/np.linalg.norm(d)]))[0]@R.T)+V(c)   # where the surface is in that direction
# ---- the pipes
def pipe(a,c,r,t=RUST,n=None):
    b.tint=t;a,c=V(a),V(c);n=n or pick(24,10,5)
    if FARL:b.rope([a,c],r,n=n,m='iron');return
    d=(c-a).normalized();u=d.orthogonal().normalized();w=d.cross(u);L=(c-a).length;k=pick(8,2,1);b.grid('iron',[[a+d*(L*i/k)+(u*math.cos(2*pi*j/n)+w*math.sin(2*pi*j/n))*r for j in range(n+1)] for i in range(k+1)],[[(j/n*.65+a.x,L*i/k) for j in range(n+1)] for i in range(k+1)],flip=True)
def disc(p,ax,r,h,t,m='iron',n=None):b.tint=t;b.lathe(m,p,ax,[(-h/2,0),(-h/2,r*.985),(-h/2+.004,r),(h/2-.004,r),(h/2,r*.985),(h/2,0)] if HQ else [(-h/2,0),(-h/2,r),(h/2,r),(h/2,0)],n or pick(32,12,6))
def bolt(p,ax,r=.013,l=.03):
    b.tint=CL;b.lathe('steel',p,ax,[(0,r*1.7),(r*1.4,r*1.7),(r*1.41,r*.9),(l,r*.9),(l,0)] if HQ else [(0,r*1.7),(l,r*1.4),(l,0)],6 if HQ else 4)
def flange(a,c,k,r):  # two bolted plates, a finger's gap between them
    a,c=V(a),V(c);d=(c-a).normalized();p=a.lerp(c,k)
    if FARL:disc(p,d,r*1.75,.11,DARK);return
    disc(p+d*.034,d,r*1.80,.028,DARK);disc(p-d*.034,d,r*1.80,.028,DARK);b.tint=RUST;b.lathe('iron',p,d,[(-.036,r*1.1),(.036,r*1.1)],pick(20,8,5))
    u=d.orthogonal().normalized();w=d.cross(u);n=pick(10,6,0)
    for i in range(n):
        q=p+(u*math.cos(2*pi*i/n)+w*math.sin(2*pi*i/n))*r*1.48;b.tint=CL;b.tube('steel',[q-d*.085,q+d*.085],.0105,pick(8,3,3));
        if HQ:bolt(q+d*.050,d,.012,.028);bolt(q-d*.050,-d,.012,.028)
    if HQ:
        for i in range(4):  # gussets against the pipe
            g=u*math.cos(i*pi/2+.4)+w*math.sin(i*pi/2+.4)
            for s in(-1,1):b.tint=DARK;q0=p+d*s*.048;b.add('iron',[q0+g*r*.98,q0+g*r*1.6,q0+g*r*.98+d*s*.09],[(0,1,2),(2,1,0)],[(0,0),(.1,0),(0,.1)],False)
def cable(a,c,r=.0055,ea=True,ec=True,m=5,end=1):  # wire rope: at an end it goes round a thimble and back, held by U-bolt clamps
    a,c=V(a),V(c);L=(c-a).length;d=(c-a).normalized();b.tint=WIRE
    if FARL:
        if L>3.2:b.tint=tuple(v*.8 for v in WIRE);B.tube(b,'wire',[a,c],.011,3,cap=False)
        return
    sag=min(.02,L*.0025);n=pick(6,2,1) if L>2 else 1;b.tube('wire',[a.lerp(c,i/n)-Z*sag*4*(i/n)*(1-i/n) for i in range(n+1)],r if HQ else r*1.15,pick(6,3,3),cap=False)
    for on,p,q in((ea,a,d),(ec,c,-d)):
        if not on:continue
        sd=q.cross(Z);sd=sd.normalized() if sd.length>.05 else V((1,0,0));e=sd.cross(q).normalized();G=(.085,.13+.12*m)
        if HQ:b.tint=WIRE;b.tube('wire',[p+q*G[0]+e*.012,p+q*.13+e*.013,p+q*G[1]+e*.013,p+q*(G[1]+.06)+e*.022],r,5,cap=False);b.tint=CL;b.tube('steel',[p+q*(.045+.045*math.cos(t))+e*(.028*math.sin(t)) for t in[i*2*pi/10 for i in range(10)]],.0065,5,closed=True)
        for i in range(m if not NEAR else 4):
            o=p+q*(.15+i*(.10+.02*((i*7)%3)));tw=((i%2)*.9-.45);e2=(e*math.cos(tw)+sd*math.sin(tw))
            if NEAR:b.tint=CL;b.tube('steel',[o,o+q*.036],.021,3,cap=False);continue
            b.tint=CL;R3=frame((0,0,0),q,e2).to_3x3();block(o-e2*.006,(.024,.034,.020),R3);b.tube('steel',[o+sd*.014-e2*.012,o+sd*.014+e2*.030,o-sd*.014+e2*.030,o-sd*.014-e2*.012],.0052,4);block(o+e2*.027+sd*.014,(.016,.016,.011),R3);block(o+e2*.027-sd*.014,(.016,.016,.011),R3)
def block(c,z,R):
    x,y,h=[v/2 for v in z];P=[c+R@V((i*x,j*y,k*h)) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
    for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)):b.add('steel',[P[i] for i in f],[(0,1,2,3)],[(0,0),(.02,0),(.02,.02),(0,.02)],False)
def shackle(p,d,r=.03):
    if not HQ:return
    d=V(d).normalized();u=d.orthogonal().normalized();b.tint=CL;b.tube('steel',[p+u*r*.8,p+u*r*.95+d*r,p+u*r*.5+d*r*2,p-u*r*.5+d*r*2,p-u*r*.95+d*r,p-u*r*.8],r*.24,6);b.tube('steel',[p-u*r*1.2,p+u*r*1.2],r*.26,6)
def pile(c,R,n,seed,big=.30,hole=0):  # heap of stones round a foot
    rg=np.random.default_rng(seed);n=pick(n,int(n*.8),int(n*.36));k=0
    for i in range(n):
        lay=0 if i<n*.52 else 1 if i<n*.82 else 2;a=rg.uniform(0,2*pi);rr_=math.sqrt(rg.uniform(.04,1))*R*(1,.62,.30)[lay];s=big*rg.uniform(.55,1.15)*(1,.9,.8)[lay]*(1 if not FARL else 1.6);rr_=max(rr_,hole)
        t=rg.uniform(.80,1.15);col=(np.array([.30,.245,.195]) if rg.random()<.6 else np.array([.46,.41,.34]))*t
        rock((c[0]+rr_*math.cos(a),c[1]+rr_*math.sin(a),s*.30+lay*big*.60),(s*rg.uniform(1,1.4),s,s*rg.uniform(.6,.85)),rg.uniform(0,6.3),seed*50+i,pick(6,2,1),col,(rg.normal()*.3,rg.normal()*.3),14,11,.55)
m0,m1=W('m0'),W('m1');m0.z=0;MT=8.0*F;R_M=.108
pipe((0,0,0),(0,0,MT-.16),R_M);flange((0,0,0),(0,0,MT),.76,R_M);disc(V((0,0,.02)),Z,.26,.03,DARK)
# the crown: a funnel of plates, a round lid with a ring of holes and a shackle in each
CR=.37
disc(V((0,0,MT)),Z,CR,.022,DARK)
if not FARL:
    b.tint=DARK;b.lathe('iron',(0,0,MT-.30),Z,[(0,R_M*1.12),(.03,R_M*1.25),(.285,CR*.80),(.288,CR*.78),(.03,R_M*1.0)],pick(32,12,6))
    n=pick(16,8,0)
    for i in range(n):
        t=2*pi*i/n;u=V((math.cos(t),math.sin(t),0));b.tint=DARK;s=u.cross(Z)*.006;p=[V((0,0,MT-.36))+u*R_M,V((0,0,MT-.012))+u*CR*.97,V((0,0,MT-.012))+u*R_M]
        b.add('iron',[q+s for q in p]+[q-s for q in p],[(0,1,2),(5,4,3),(0,3,4,1)],[(q.dot(u),q.z) for q in p]*2,False)
else:b.tint=DARK;b.lathe('iron',(0,0,MT-.34),Z,[(0,R_M),(.33,CR*.9)],6)
# ---- the pairs of columns
AP={}
for k,(p,q) in dict(A=('a1','a2'),B=('b1','b2'),C=('c1','c2')).items():
    ap=W(k);f1,f2=W(p),W(q);f1.z=f2.z=0;out=V((ap.x,ap.y,0)).normalized();sd=out.cross(Z);AP[k]=(ap,out,sd)
    for f in(f1,f2):
        s=1 if (f-ap).dot(sd)>0 else -1;t=ap+sd*s*.115;pipe(f,t,.100);flange(f,t,.675,.100);disc(f+Z*.02,Z,.24,.03,DARK);b.tint=DARK;b.lathe('iron',t,(t-f).normalized(),[(0,.100),(.006,.09),(.006,0)],pick(20,8,5))
    d0=(f1+f2)/2;ax=(ap-d0).normalized()
    # plate between the two heads, towards the ring, with a hole for each cable; an ear outside for the guy
    inn=-out;pl=ap-ax*.55
    b.tint=DARK
    if not FARL:
        for s in(-1,1):
            P=[ap+ax*.10-inn*.02,ap+ax*.06+inn*.15,ap-ax*.95+inn*.21,ap-ax*1.12+inn*.02];P=[v+sd*s*.009 for v in P];b.add('iron',P,[(0,1,2,3) if s>0 else (3,2,1,0)],[(v.dot(inn),v.z) for v in P],False)
        b.bx('iron',ap+ax*.03,(.20,.30,.018),frame((0,0,0),sd,ax).to_3x3());b.bx('iron',ap-ax*.10+out*.17,(.20,.02,.16),frame((0,0,0),out,ax).to_3x3())
    # lamp on a goose neck, black, looks down into the ring
    N_=[V(v) for v in cat([ap+ax*.05,ap+Z*.26+out*.05,ap+Z*.47+inn*.08,ap+Z*.54+inn*.30,ap+Z*.46+inn*.50],pick(8,3,1))];b.tint=BLK
    b.tube('frame',N_ if not FARL else [ap,N_[1],N_[-1]] if len(N_)>2 else N_,pick(.026,.038,.05),pick(10,4,3))
    if HQ:b.tube('frame',[v+sd*.03*math.sin(i*.9)+Z*.028 for i,v in enumerate(N_)],.008,5)
    h=N_[-1];look=(V((0,0,2.6))-h).normalized();b.tint=BLK;hr=.135
    b.lathe('frame',h-look*.05,look,[(-.10,0),(-.10,.05),(-.07,.085),(0,.115),(.12,hr),(.20,hr),(.205,hr+.012),(.235,hr+.012),(.235,hr-.012),(.20,hr-.018)] if not FARL else [(-.10,0),(0,.12),(.23,hr),(.22,0)],pick(28,10,6))
    if HQ:
        for i in range(12):t=2*pi*i/12;u=sd*math.cos(t)+sd.cross(look)*math.sin(t);b.bx('frame',h+u*.120+look*.01,(.13,.006,.03),frame((0,0,0),look,u).to_3x3())
    b.tint=(1.0,.80,.52);b.lathe('lens',h-look*.05,look,[(.215,hr-.014),(.225,hr*.5),(.228,0)],pick(24,8,6))
    AP[k]+=(h,look,ax)
# ---- the stones
rad=[(1.05,.80,.44)]*29;C=[W(f's{i}') for i in range(1,29)];G=[V((-.98*F*1.02,.62,.0)),V((-2.6,2.5,0))]
COL=[(.262,.198,.152),(.300,.232,.182),(.235,.190,.152),(.315,.258,.205),(.285,.205,.158),(.255,.208,.172)]
grounds=[V((-1.35*F,.75*F,0)),V((-.55*F,-.10,0))]
wh=lambda px,py:None
use={'A':0,'B':0,'C':0};TOP=[];INN=[];GR=[]
for i,c in enumerate(C):
    prv,nxt=C[max(0,i-1)],C[min(27,i+1)];t=(nxt-prv);t.z=0;t.normalize();o=V((c.x,c.y,0)).normalized();rg=np.random.default_rng(900+i)
    last=i==27;sz=(rg.uniform(.90,1.08),rg.uniform(.72,.87),rg.uniform(.42,.53))
    if last:sz=(1.35,.95,.62)
    yaw=math.atan2(o.y,o.x)+rg.normal()*.35;zc=c.z if not last else .22
    at=rock((c.x,c.y,zc),sz,yaw,1000+i,pick(20,6,2),np.array(COL[rg.integers(0,6)])*rg.uniform(.94,1.08),(rg.normal()*.07,rg.normal()*.07),24+rg.uniform(-8,14))
    if last:continue
    # four eyes: two at the inner side go up to the crown, one or two at the outer side to the nearest pair of columns, the rest down to the ground
    ctr=V((c.x,c.y,zc));eye=lambda s,q,z=.05:at((t*s+o*q+Z*z)*1.0)
    k=max(AP,key=lambda k:V((AP[k][0].x,AP[k][0].y,0)).normalized().dot(o));E=[(eye(-.8,-.6),1),(eye(.8,-.6),1),(eye(-.7,.75),2),(eye(.7,.75),2)]
    if HQ:
        for p,_ in E:
            n=(p-ctr).normalized();b.tint=CL;b.lathe('steel',p-n*.015,n,[(0,.034),(.012,.034),(.0121,.011),(.05,.011),(.05,0)],8);shackle(p+n*.045,n,.022)
    for p,w in E:
        if w==1:TOP.append((p,ctr))
        else:TOP.append((p,ctr)) if False else INN.append((p,k,ctr))
    GR.append((ctr,at,t,o,i))
# up to the crown: neighbours round the lid
TOP.sort(key=lambda e:math.atan2(e[0].y,e[0].x));n=len(TOP)
for i,(p,_) in enumerate(TOP):
    a=2*pi*i/n-pi+math.atan2(TOP[0][0].y,TOP[0][0].x)+pi;q=V((math.cos(a)*CR*.93,math.sin(a)*CR*.93,MT-.02-(i%2)*.05))
    if FARL and i%2:continue
    shackle(q+Z*.02,-Z,.022);cable(p,q)
# out to the pairs of columns: the plate carries them one under the other
for k in AP:
    ap,out,sd,h,look,ax=AP[k];L=sorted([e for e in INN if e[1]==k],key=lambda e:-e[0].z);m_=len(L)
    for i,(p,_,_) in enumerate(L):
        if FARL and i%2:continue
        q=ap-ax*(.02+.98*i/max(1,m_-1))-out*(.16+.05*i/max(1,m_-1))+sd*(.02 if i%2 else -.02);cable(p,q)
    # outer guy, to a buried anchor under its own heap
    e=ap-ax*.10+out*.25;g=V((ap.x,ap.y,0))+out*4.3;cable(e,g,.008,m=6);shackle(e,(g-e),.035);AP[k]+=(g,)
# down to the ground: under each stone to a ring of stakes near the middle, and across
ank=[V((-1.27,.95,0)),V((-.05,-2.35,0)),V((1.75,-1.9,0)),V((-1.9,-1.6,0)),V((1.5,1.5,0)),V((.2,1.9,0))]
for ctr,at,t,o,i in GR:
    d=[a for a in sorted(ank,key=lambda a:(V((ctr.x,ctr.y,0))-a).length)]
    if ctr.z<.75:d=[V((ctr.x,ctr.y,0))+t*.8-o*.35,V((ctr.x,ctr.y,0))+t*.7+o*.45]
    for j,a in enumerate((d[0],d[-2] if ctr.z>1.6 and len(d)>3 else d[1])):
        p=at(((a-ctr).normalized()+(t*(.5 if j else -.5)))*1.0);q=a+V((random.uniform(-.12,.12),random.uniform(-.12,.12),.10))
        if FARL and j:continue
        cable(q,p,m=4)
for a in ank:
    if FARL:continue
    b.tint=DARK;b.tube('iron',[a-Z*.1,a+Z*.13],.028,pick(10,4,3));disc(a+Z*.13,Z,.075,.02,DARK)
    if HQ:b.ring('steel',a+Z*.10,(1,0,0),.045,.009)
# three heavier stays from under the crown to the ground
for a in(.35,2.45,4.55):
    u=V((math.cos(a),math.sin(a),0));p=V((0,0,MT-.52))+u*(R_M+.05);q=u*1.55+Z*.06
    if not FARL:b.tint=DARK;b.bx('iron',V((0,0,MT-.52))+u*(R_M+.03),(.11,.018,.12),frame((0,0,0),u,Z).to_3x3())
    cable(p,q,.0085,m=7);
# ---- heaps of stones
for i,n in enumerate(('a1','a2','b1','b2','c1','c2')):
    f=W(n);f.z=0;pile(f,.66,38,60+i,.30,.17)
pile(V((0,0,0)),.70,26,70,.31,.22);pile(ank[0],.42,12,71,.24,.1)
for i,k in enumerate(AP):pile(AP[k][-1],.50,15,75+i,.30)

print('MAX',max(c.z for c in C),'foot',[tuple(round(v,2) for v in W(n)) for n in('a1','a2','b1','b2','c1','c2')],'lamps',[tuple(round(v,2) for v in AP[k][3]) for k in AP],'guys',[tuple(round(v,2) for v in AP[k][-1]) for k in AP])
e=empty('stone27');o=ST.make('body2',parent=e)[0];o.data.normals_split_custom_set_from_vertices(NRM);b.make('body',parent=e)
t={o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in sc.objects if o.type=='MESH'};print('TRIS stone27',LOD,sum(t.values()),t);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/stone27_{LOD}.blend'))
