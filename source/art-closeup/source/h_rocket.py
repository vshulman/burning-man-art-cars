# Raygun Gothic Rocketship as it stood on the playa in 2009, after the makers' photographs
from herolib import *
b=H();cos,sin=math.cos,math.sin
P=[(12.2,0),(12.12,.25),(11.95,.46),(11.65,.68),(11.25,.88),(10.7,1.07),(10.05,1.23),(9.3,1.33),(8.6,1.36),(7.9,1.33),(7.1,1.25),(6.3,1.11),(5.5,.93),(4.7,.72),(4.0,.53),(3.4,.38),(2.9,.27)]
C=cat(P,6);HH=[c[0] for c in C][::-1];RR=[c[1] for c in C][::-1]
rad=lambda h:float(np.interp(h,HH,RR));hp=lambda t,h,o=0:V((cos(t)*(rad(h)+o),sin(t)*(rad(h)+o),h))
def hn(t,h):s=(rad(h-.05)-rad(h+.05))/.1;return V((cos(t),sin(t),s)).normalized()
td=-pi/2-.62;G0=td+.045;GA=pi/3;TT=lambda k=.10:(lambda t,w:(t*(1+w),t,t*(1-w)))(random.uniform(1-k,1+k),random.uniform(-.02,.03))
# ---- the hull: six sheets round, one row above the other. Hatch and doorway are real holes
JN=[2.92,4.45,5.55,7.98,10.35,11.62]
tear=lambda k=1.:[(.46*k*sin(a)*(1-.30*(1-cos(a))/2*1.2),6.95+.92*k*cos(a)) for a in[2*pi*i/(40,16,10)[LOD] for i in range((40,16,10)[LOD])]][::-1]
door=rrect(-.42,8.12,.42,9.92,.24,6)
for r,(z0,z1) in enumerate(zip(JN,JN[1:])):
    for g in range(6):
        tc=G0+g*GA;zz=np.linspace(z0,z1,(14,6,3)[LOD]);out=[(-GA/2*rad(z),z) for z in zz]+[(GA/2*rad(z),z) for z in zz[::-1]];hl=[]
        f=lambda x,y,tc=tc:hp(tc+x/max(rad(y),.05),y)
        if r==2 and g==0:hl=[[(x+(td-tc)*rad(y),y) for x,y in tear()]]
        if r==3 and g==2:e=((0-tc+pi)%(2*pi)-pi);hl=[[(x+e*rad(y),y) for x,y in door]]
        b.tint=TT();b.panel('alum',f,out[::-1],hl,step=.20)
b.tint=TT(.03);b.lathe('alum',(0,0,0),(0,0,1),[(h,rad(h)) for h in np.linspace(11.62,12.12,8)]+[(12.18,.13),(12.2,0)],48,ref=(1,0,0))
def rib(line,nrm,w,m='alum',o=.004,k=1):  # a flat strip that lies on the sheets, line: centre, nrm: outward
    n=len(line);P_=[];U=[];l=0;N_=[]
    for i in range(n):
        d=(line[min(i+1,n-1)]-line[max(i-1,0)]).normalized();s=nrm[i].cross(d).normalized();l+=(line[i]-line[i-1]).length if i else 0
        for q,h_ in((-.5,0),(-.46,o),(.46,o),(.5,0)):P_.append(line[i]+s*w*q+nrm[i]*(h_+.0005));U.append((w*q+.3,l));N_.append(nrm[i])
    b.add(m,P_,[q if (P_[q[1]]-P_[q[0]]).cross(P_[q[2]]-P_[q[0]]).dot(nrm[q[0]//4])>0 else q[::-1] for q in[(i*4+j,i*4+j+1,i*4+j+5,i*4+j+4) for i in range(n-1) for j in range(3)]],U,False)
def rivets(line,nrm,gap,r=.011,m='alum'):
    if LOD:return
    L=[0]
    for i in range(1,len(line)):L.append(L[-1]+(line[i]-line[i-1]).length)
    n=max(1,int(L[-1]/gap));t0=b.tint;b.raw=True
    for i in range(n):
        d=(i+.5)/n*L[-1];j=max(0,min(len(L)-2,int(np.searchsorted(L,d))-1));k=(d-L[j])/max(1e-6,L[j+1]-L[j]);v=random.uniform(.70,1.0);b.tint=(v,v,v*.98);b.dome(m,line[j].lerp(line[j+1],k),nrm[j].lerp(nrm[j+1],k),r,r*.55,5)
    b.raw=False;b.tint=t0
for z in JN[1:]:  # ring joints
    n=(72,30,12)[LOD];b.tint=TT(.06)
    if LOD<2:
        L=[hp(2*pi*i/n,z) for i in range(n+1)];N_=[hn(2*pi*i/n,z) for i in range(n+1)];rib(L,[x for x in N_],.15,o=.005);b.tint=(.10,.10,.10);b.tube('flat',[hp(2*pi*i/n,z,.0055) for i in range(n)],.0035,4,closed=True)
    for q in(-.05,.05):rivets([hp(2*pi*i/n,z+q,.005) for i in range(n+1)],[hn(2*pi*i/n,z) for i in range(n+1)],.105)
if LOD<2:
    for g in range(6):
        t=G0+(g+.5)*GA;hs=np.linspace(2.98,11.9,(40,14)[LOD]);b.tint=TT(.05);rib([hp(t,h) for h in hs],[hn(t,h) for h in hs],.10,o=.0035)
        for q in(-.032,.032):rivets([hp(t+q/max(rad(h),.1),h,.0035) for h in hs],[hn(t,h) for h in hs],.115)
# ---- windows: glass behind a riveted ring
def win(t,h,rx,rz,fr=.055,bo=8,pw=.6):
    c=hp(t,h);n=hn(t,h);u=V((-sin(t),cos(t),0));v=n.cross(u);N=(28,14,7)[LOD];sh=lambda k,e,q=0:[c+n*(e-(rx*k*cos(a))**2/(2*max(rad(h),.3)))+u*(rx*math.copysign(abs(cos(a))**pw,cos(a))+q*cos(a))+v*(rz*math.copysign(abs(sin(a))**pw,sin(a))+q*sin(a)) for a in[2*pi*i/N for i in range(N)]]
    b.raw=True;b.tint=(.012,.016,.022);b.add('glas',sh(1,.006),[tuple(range(N))],None,False);b.raw=False
    if LOD==2:return
    R_=[sh(1,.004),sh(1,.020),sh(1,.022,fr*.3),sh(1,.018,fr),sh(1,.0,fr*1.04)];b.tint=(.95,.96,.97);P_=[p for r in R_ for p in r];b.add('alum',P_,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j)[::-1] for i in range(4) for j in range(N)],[(p.z,(p-c).dot(u)) for p in P_],True);b.tint=(.03,.03,.03);b.tube('flat',sh(1,.012),.006,5,closed=True)
    if LOD==0:
        e=sh(1,.020,fr*.62)
        for i in range(bo):b.tint=(.55,.55,.55);b.raw=True;b.dome('alum',e[int(i*N/bo)],n,.0085,.006,5);b.raw=False
f=-pi/2
for dt in(0,2.1,4.2):win(f+dt+.05,11.0,.13,.17,bo=14)
for dt,h,r in((-.55,9.75,.085),(.0,9.45,.11),(.75,8.35,.05),(1.05,9.6,.11),(2.4,9.75,.085),(3.2,9.45,.11),(4.0,7.6,.07),(-.9,5.05,.05),(3.6,5.2,.05)):win(f+dt,h,r,r,fr=.035,pw=1.)
# ---- the hatch: rim, the door swung up like a canopy, the room behind with its round red ceiling
def on(L,t,o):return[hp(t+x/max(rad(y),.3),y,o) for x,y in L]
e=on(tear(),td,.004);b.tint=(.8,.8,.8);b.tube('alum',e,.018,8,closed=True);b.tint=(.02,.02,.02);b.tube('flat',on(tear(.955),td,-.02),.014,6,closed=True)
n=V((cos(td),sin(td),0));hg=hp(td,7.85);sd=V((-sin(td),cos(td),0));Rm=Matrix.Rotation(-1.75,3,sd);mv=lambda p:hg+Rm@(p-hg)
for k,(o,fl) in enumerate(((.028,False),(-.010,True))):
    rg=[on(tear(q),td,o) for q in(.975,.8,.6,.4,.2,.02)];m_=len(rg[0]);P_=[mv(p) for r in rg for p in r];ctr=mv(hp(td,6.95,-1));F_=[]
    for i in range(5):
        for j in range(m_):
            q=(i*m_+j,i*m_+(j+1)%m_,(i+1)*m_+(j+1)%m_,(i+1)*m_+j);w=(P_[q[1]]-P_[q[0]]).cross(P_[q[2]]-P_[q[0]]);F_.append(q if (w.dot(P_[q[0]]-ctr)>0)!=fl else q[::-1])
    b.tint=(.95,.96,.97) if not k else (.45,.45,.47);b.add('alum',P_,F_,[(q*.46*sin(2*pi*j/m_)+.8,q*.92*cos(2*pi*j/m_)) for q in(.975,.8,.6,.4,.2,.02) for j in range(m_)],True)
b.tint=(.85,.86,.87);b.tube('alum',[mv(p) for p in on(tear(.975),td,.009)],.020,6,closed=True)
if LOD==0:
    L=[mv(p) for p in on(tear(.90),td,.029)];nw=[(Rm@hn(td,6.95)) for _ in L];rivets(L+L[:1],nw+nw[:1],.10,.009)
    for x in(-.16,.16):b.tint=(.1,.1,.1);b.rod('dark',hp(td+x,7.80,.02),mv(hp(td+x*.8,7.2,-.02)),.011,8)  # gas struts
if LOD<2:
    # inside: ribbed dark skin, floor grating, red rings in the ceiling with spokes, a board of instruments
    ins=lambda t,h:hp(t,h,-.07);nt=(40,16)[LOD];b.tint=(.30,.31,.34);b.surf('alum',lambda u,v:ins(u,v),lin(td+.43,td+2*pi-.43,nt),lin(5.75,8.0,5),flip=True)
    for h in(6.1,6.7,7.3,7.8):b.tint=(.05,.05,.055);b.tube('dark',[hp(2*pi*i/nt,h,-.09) for i in range(nt)],.018,5,closed=True)
    for i in range(12):b.tint=(.06,.06,.065);b.tube('dark',[hp(2*pi*i/12,h,-.10) for h in(5.8,6.5,7.2,7.95)],.020,5)
    b.tint=(.05,.03,.03);b.lathe('flat',(0,0,8.02),(0,0,-1),[(0,0),(0.0,1.24)],32)
    b.raw=True;b.tint=(.9,.12,.08)
    for i in range((13,6)[LOD]):r=.16+i*(.083,.18)[LOD];b.tube('rglow',[(cos(a)*r,sin(a)*r,7.95) for a in[2*pi*j/(30,14)[LOD] for j in range((30,14)[LOD])]],.013,4,closed=True)
    b.raw=False;b.tint=(.05,.05,.055)
    for i in range(10):a=2*pi*i/10;b.bar('dark',(cos(a)*.08,sin(a)*.08,7.91),(cos(a)*1.2,sin(a)*1.2,7.91),.035,.05)
    b.lathe('dark',(0,0,7.95),(0,0,-1),[(0,.15),(.07,.15),(.09,.05),(.09,0)],20);b.lathe('dark',(0,0,5.86),(0,0,1),[(0,1.0),(.03,1.0),(.03,0)],24)
    q=td+pi;c_=hp(q,6.75,-.30);nn=V((-cos(q),-sin(q),0));u=V((-sin(q),cos(q),0));b.tint=(.32,.34,.38);b.rbox('alum',c_,(.14,.9,.75),Matrix((nn,u,(0,0,1))).transposed(),bev=.02)
    for i in range(5):
        for j in range(3):p=c_+nn*.075+u*(-.32+.16*i)+V((0,0,-.22+.2*j));b.tint=[(.55,.30,.08),(.10,.30,.45),(.5,.5,.48)][(i*2+j)%3];b.lathe('flat',p,nn,[(0,.045),(.02,.045),(.025,.03),(.022,0)],12)
    # the doorway at the end of the bridge: dark room, rim, the two leaves of light behind
    b.tint=(.04,.042,.05);b.surf('alum',lambda u,v:hp(u,v,-.08),lin(pi*.2,pi*1.8,nt),lin(8.05,10.3,4),flip=True);b.lathe('flat',(0,0,8.06),(0,0,1),[(0,1.28),(0,0)],24)
    b.tint=(.06,.10,.20);b.lathe('flat',(0,0,10.3),(0,0,-1),[(0,1.12),(0,0)],24)
else:
    b.raw=True;b.tint=(.02,.02,.022);b.add('flat',on(tear(),td,.004),[tuple(range(len(tear())))],None,False);b.raw=False;b.tint=(.02,.02,.022);b.add('flat',on(door,0,.004),[tuple(range(len(door)))],None,False)
b.tint=(.8,.8,.8);b.tube('alum',on(door,0,.004),.016,6,closed=True)
if LOD==0:
    dq=rrect(-.50,8.06,.50,10.0,.28,8);L=on(dq,0,.002);L+=L[:1];rivets(L,[hn(0,9)]*len(L),.10,.010)
# the black eye under the hatch and its little neighbour
def eye(t,h,r):
    c=hp(t,h);n_=hn(t,h);b.tint=(.10,.10,.105);b.lathe('dark',c,n_,[(-.02,r*1.35),(.02,r*1.35),(.035,r*1.15),(.10,r*1.1),(.12,r*.95),(.12,r*.72),(.05,r*.62)],24);b.tint=(.01,.012,.016);b.lathe('glas',c,n_,[(.05,r*.62),(.075,r*.35),(.08,0)],16)
    if LOD==0:
        u=V((-sin(t),cos(t),0));v=n_.cross(u)
        for i in range(12):a=2*pi*i/12;b.tint=(.09,.09,.095);b.rbox('dark',c+(u*cos(a)+v*sin(a))*r*1.15+n_*.07,(.035,.022,.06),Matrix((u*cos(a)+v*sin(a),v*cos(a)-u*sin(a),n_)).transposed(),bev=.003)
eye(td+.05,5.22,.115);eye(td-.10,5.72,.045)
if LOD<2:  # lifting plates near the legs
    for k in range(3):t=2*pi*k/3+pi/2+.35+pi/3;c=hp(t,4.95);b.tint=(.55,.55,.55);b.rbox('dark',c+hn(t,4.95)*.03,(.06,.10,.16),Matrix((hn(t,4.95),V((-sin(t),cos(t),0)),hn(t,4.95).cross(V((-sin(t),cos(t),0))))).transposed(),bev=.008)
# ---- the engine: three pipes, a black collar with teeth, thin rods, the bell
for k in range(3):
    t=2*pi*k/3+pi/2+.35+pi/3;p=hp(t,3.42,-.05);d=(V((cos(t),sin(t),0))*.72+V((0,0,-.62))).normalized();b.tint=(.75,.74,.72);b.lathe('alum',p,d,[(0,.085),(.22,.085),(.225,.095),(.25,.095),(.25,.078)],20);b.tint=(.02,.02,.02);b.lathe('flat',p,d,[(.25,.078),(.06,.075),(.06,0)],16)
    b.tint=(.10,.095,.09);b.tube('dark',[hp(t+.55,3.75,.012),hp(t+.62,3.55,.05),hp(t+.75,3.35,.035),hp(t+.80,3.15,.055),hp(t+.78,2.98,.03)],.015,8)
b.tint=(.10,.095,.095);b.lathe('dark',(0,0,0),(0,0,1),[(2.66,.10),(2.66,.21),(2.72,.25),(2.84,.27),(2.90,.33),(2.96,.33),(3.02,.300)],28)
if LOD==0:
    for i in range(18):a=2*pi*i/18;u=V((cos(a),sin(a),0));b.tint=(.085,.08,.08);b.rbox('dark',u*.325+V((0,0,2.86)),(.075,.018,.22),Matrix((u,V((-sin(a),cos(a),0)),V((0,0,1)))).transposed(),bev=.004)
for i in range(8):a=2*pi*i/8;u=V((cos(a),sin(a),0));b.tint=(.38,.37,.35);b.rod('dark',u*.12+V((0,0,2.70)),u*.14+V((0,0,2.28)),.011,8)
b.tint=(.09,.085,.085);b.lathe('dark',(0,0,0),(0,0,1),[(2.26,0),(2.24,.12),(2.17,.18),(2.16,.225),(2.20,.25),(2.27,.245),(2.32,.20),(2.31,.12)],28)
# ---- three hollow legs: two flat sides that meet in a ridge on the outside
O=cat([(.90,6.05),(1.16,6.08),(1.42,5.85),(1.63,5.35),(1.75,4.6),(1.78,3.7),(1.73,2.5),(1.62,1.2),(1.5,0.02)],(5,4,2)[LOD])
I=cat([(.93,5.75),(.86,5.35),(.76,4.95),(.66,4.5),(.70,4.12),(.93,3.75),(1.04,3.1),(1.06,1.5),(1.02,0.02)],(5,4,2)[LOD])
def strip(A_,B_,c,m='alum',seg=None):  # sheet between two lines, faces away from c(i)
    n_=len(A_);seg=seg or [0,n_-1];l=[0]
    for i in range(1,n_):l.append(l[-1]+(A_[i]-A_[i-1]).length)
    for a0,a1 in zip(seg,seg[1:]):
        b.tint=TT();P_=[];U=[];nw=(5,2,1)[LOD];ou=random.random()*2
        for i in range(a0,a1+1):
            A0,B0=A_[i],B_[i]
            if LOD<2 and i in(a0,a1) and 0<i<n_-1:o_=i+(1 if i==a0 else -1);d1=(A_[o_]-A0);A0=A0+d1.normalized()*.0035;B0=B0+(B_[o_]-B0).normalized()*.0035  # a hair's breadth between two sheets
            for j in range(nw+1):k=j/nw;P_.append(A0.lerp(B0,k));U.append(((A_[i]-B_[i]).length*k+ou,l[i]))
        w=nw+1;F_=[];mid=(a1-a0)//2;q=[mid*w,mid*w+1,(mid+1)*w+1,(mid+1)*w] if a1-a0>1 else [0,1,w+1,w];nr=(P_[q[1]]-P_[q[0]]).cross(P_[q[2]]-P_[q[0]]);fl=nr.dot(P_[q[0]]-c(a0+mid))<0
        for i in range(a1-a0):
            for j in range(nw):t=(i*w+j,i*w+j+1,(i+1)*w+j+1,(i+1)*w+j);F_.append(t[::-1] if fl else t)
        b.add(m,P_,F_,U,False)
nO=len(O);SG=[0,int(nO*.27),int(nO*.52),int(nO*.78),nO-1]
for k in range(3):
    t=2*pi*k/3+pi/2+.35;u=V((cos(t),sin(t),0));w=V((-sin(t),cos(t),0));z=V((0,0,1));R_=[];M_={1:[],-1:[]};Q_={1:[],-1:[]};mid=[]
    for o,i in zip(O,I):
        p=u*o[0]+z*o[1];q=u*i[0]+z*i[1];m=q+(p-q)*.45;R_.append(p);mid.append((p+q)/2)
        for s in(1,-1):M_[s].append(m+w*s*.215);Q_[s].append(q+w*s*.25)
    c=lambda i:mid[i]
    for s in(1,-1):
        strip(R_,M_[s],c,seg=SG);strip(M_[s],Q_[s],c,seg=SG)
        if LOD<2:
            nA=[((R_[min(i+1,nO-1)]-R_[max(i-1,0)]).cross(M_[s][i]-R_[i])).normalized() for i in range(nO)];nA=[x if x.dot(w)*s>0 else -x for x in nA];nB=[((Q_[s][min(i+1,nO-1)]-Q_[s][max(i-1,0)]).cross(M_[s][i]-Q_[s][i])).normalized() for i in range(nO)];nB=[x if x.dot(w)*s>0 else -x for x in nB]
            b.tint=TT(.05);A1=[R_[i]+(M_[s][i]-R_[i]).normalized()*.040 for i in range(nO)];B1=[Q_[s][i]+(M_[s][i]-Q_[s][i]).normalized()*.040 for i in range(nO)]
            rib(A1[::s],[x for x in nA][::s],.075,o=.004);rib(B1[::s],nB[::s],.07,o=.004)
            rivets([x+y*.004 for x,y in zip(A1,nA)],nA,.13);rivets([x+y*.004 for x,y in zip(B1,nB)],nB,.13)
            for j in SG[1:-1]:
                L=[R_[j].lerp(M_[s][j],q) for q in(0.05,.5,1)]+[M_[s][j].lerp(Q_[s][j],q) for q in(.5,.95)];N_=[nA[j]]*3+[nB[j]]*2;dn=(R_[j+1]-R_[j-1]).normalized();pass
                for q in(-.035,.035):rivets([x+y*.001+dn*q for x,y in zip(L,N_)],N_,.10,.009)
    strip(Q_[1],Q_[-1],c,seg=SG);b.tint=(.35,.34,.32);b.rbox('dark',u*1.26+z*.012,(.62,.60,.024),Matrix((u,w,z)).transposed(),bev=.005)
    if LOD==0:
        for a_ in(-.24,.24):
            for d_ in(1.0,1.52):b.tint=(.4,.4,.38);b.bolt('dark',u*d_+w*a_+z*.024,z,.018,.014)
# ---- aluminium ladder up to the hatch
foot=n*2.75;top=n*(rad(6.1)+.08)+V((0,0,6.35));LT=(.92,.92,.92);b.tint=LT
for s in(-.21,.21):
    b.bar('alum',foot+sd*s,top+sd*s,.032,.075)
    if LOD<2:b.tint=(.03,.03,.03);b.rbox('flat',foot+sd*s+V((0,0,.03)),(.09,.05,.07));b.tint=LT
for i in range(20):p=foot.lerp(top,(i+.6)/20.5);b.rod('alum',p-sd*.21,p+sd*.21,.015,8)
# ---- the scaffold tower with its stairs, to the right of the rocket
ZS=8.0/7.55;zz=lambda p:V((p[0],p[1],p[2]*ZS));X=[4.4,5.85,8.6];Y=[-.75,.85]
def pole(a,c,r=.024,n=9):v=random.uniform(.80,1.05);v*=1.35;b.tint=(v*1.02,v*.98,v*.90);b.rod('galv',zz(a),zz(c),r,n)
def clamp(p):
    if LOD==0:b.tint=(.62,.58,.50);b.rbox('galv',zz(p),(.075,.075,.055),bev=.012);b.bolt('dark',zz(p)+V((0,-.04,0)),(0,-1,0),.010,.02)
def bx(m,c,s,tint):b.tint=tint;b.rbox(m,zz(c),s)
HR=(.45,1.43,2.41,3.4,4.38,5.36,6.34,7.32,8.3)
for x in X:
    Ht=8.65 if x<8 else 6.95
    for y in Y:
        pole((x,y,0.05),(x,y,Ht));b.tint=(.5,.48,.44);b.rbox('galv',(x,y,.012),(.16,.16,.02));b.rod('galv',(x,y,.02),(x,y,.30),.019,8);b.tint=(.6,.58,.5);b.lathe('galv',(x,y,.22),(0,0,1),[(0,.03),(0,.05),(.03,.05),(.03,.03)],8)
        for h in HR:
            if h<Ht:clamp((x,y,h))
for h in HR:
    for y in Y:
        pole((X[0],y,h),(X[1],y,h))
        if h<6.7:pole((X[1],y,h),(X[2],y,h))
    for x in X:
        if h<6.7 or x<8:pole((x,Y[0],h),(x,Y[1],h))
for i in range(4):
    for y in Y:
        a=(X[0],y,.45+i*1.96);c_=(X[1],y,.45+(i+1)*1.96);pole(a,c_,.020) if i%2 else pole((a[0],y,c_[2]),(c_[0],y,a[2]),.020)
    if i<3:pole((X[2],Y[1],.45+i*1.96),(X[1],Y[1],.45+(i+1)*1.96),.020)
def stairs(x0,h0,x1,h1,y):
    n_=9
    for s in(-.33,.33):b.tint=(.85,.84,.80);b.bar('galv',zz((x0,y+s,h0)),zz((x1,y+s,h1)),.04,.14);pole((x0,y+s,h0+1),(x1,y+s,h1+1),.02)
    for i in range(n_):
        k=(i+.5)/n_;c=zz((x0+(x1-x0)*k,y,h0+(h1-h0)*k+.05));b.tint=(.80,.79,.75);b.rbox('galv',c,(.24,.62,.030))
        if LOD==0:
            for q in(-.10,-.05,0,.05,.10):b.tint=(.30,.29,.27);b.rbox('dark',c+V((q,0,.016)),(.012,.56,.005))
stairs(8.3,.1,6.1,1.95,-.35);stairs(6.1,1.95,8.3,3.9,.45);stairs(8.3,3.9,6.1,5.85,-.35);stairs(6.1,5.85,5.0,7.45,.45)
def deck(x,h,w):
    k=max(1,round(w/.27))
    for i in range(k):v=random.uniform(.75,1.05);b.tint=(v,v*.95,v*.88);b.rbox('ply',zz((x-w/2+(i+.5)*w/k,.05,h)),(w/k-.012,1.6,.042),bev=.005)
for x,h,w in((5.9,1.95,.8),(8.45,3.9,.5),(5.9,5.85,.8),(5.1,7.55,1.4)):deck(x,h,w)
b.tint=(.045,.045,.05);sh=lambda u_,v_:V((4.60+.98*u_,-.83+.035*sin(u_*9+v_*3)+.02*sin(u_*21-v_*7),(1.1+7.3*v_)*ZS));b.surf('cloth',sh,lin(0,1,(14,6,2)[LOD]),lin(0,1,(24,8,2)[LOD]),flip=True,two=.004)
# ---- the bridge to the upper door
b.tint=(.95,.95,.93);hx=rad(8.05)+.02
for y in(-.36,.36):
    b.tint=(.95,.95,.93);b.bar('alum',zz((hx,y,7.5)),zz((4.4,y,7.5)),.05,.14);pole((hx+.35,y,8.45),(4.4,y,8.45),.018)
    for i in range(6):
        x=hx+.35+(4.05-hx)*i/5;pole((x,y,7.5),(x,y,8.45),.014)
        if i<5:pole((x,y,7.5),(min(4.4,x+.55),y,8.45),.010)
for i in range(11):x=hx+.02+(4.4-hx)*(i+.5)/11;v=random.uniform(.8,1);b.tint=(v,v,v);b.rbox('alum',zz((x,0,7.555)),((4.4-hx)/11-.01,.68,.03),bev=.004)
pole((5.3,-.6,7.6),(5.3,-.6,11.6),.028);b.tint=(.55,.03,.02);b.lathe('flat',zz((5.3,-.6,11.6)),(0,0,1),[(0,0),(0,.05),(.14,.05),(.2,.02),(.2,0)],14)
for k,(y,col) in enumerate(((-.42,(.42,.035,.02)),(-.38,(.38,.05,.02)),(.1,(.02,.02,.02)),(.42,(.40,.04,.02)))):b.tint=col;b.tube('flat',[zz((hx+.05+(4.3-hx)*i/16,y,7.42-(.5+.42*k)*4*(i/16)*(1-i/16))) for i in range(17)],.016,8)
b.tint=(.30,.30,.30)
for y0,y1 in((-.75,-1.6),(.85,1.8)):b.rod('dark',zz((8.6,y0,5.9)),(12.6,y1,0),.006,5);b.tint=(.5,.4,.1);b.rod('dark',(12.6,y1,-.05),(12.72,y1,.22),.018,6);b.tint=(.62,.03,.02);b.rbox('flat',(11.7,y1*.93,1.42),(.30,.012,.34))
bx('ply',(-1.9,-1.9,.23),(1.0,.35,.46),(1.35,1.05,.10));bx('ply',(1.7,-2.1,.23),(1.6,.35,.46),(1.35,1.05,.10))
hdone(b,'raygun-gothic-rocketship')
