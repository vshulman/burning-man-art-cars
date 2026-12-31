# Steampunk Tree House as it stood in 2007, after the makers' photographs
from herolib import *
b=H();rr=random.uniform;R3=lambda a,ax:Matrix.Rotation(a,3,ax);UZ=V((0,0,1))
def e(a):a=math.radians(a);return V((math.cos(a),math.sin(a),0))
def tn(lo=.8,hi=1.2,c=(1,1,1)):k=rr(lo,hi);w=rr(-.05,.05);return(c[0]*k*(1+w),c[1]*k,c[2]*k*(1-w))
def cr(P,n):
    P=[V(p) for p in P];P=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];o=[]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1:i+3]
        for k in range(n):t=k/n;o.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    return o+[P[-2]]
GR=(.92,.96,1.0) # dusty grey steel on top of the rust
def rod(p,q,r,t=None,m=None,n=4):
    if LOD==2 and r<.018:return
    b.tint=t or tn(.65,1.0,GR);m=m or('iron' if t else 'limb');b.raw=True;B=super(H,b);A.tube(b,m,[V(p),V(q)],r*(1,1.15,1.7)[LOD],(n,3,3)[LOD],False,False,1);b.raw=False
def truss(P,w0,w1,bay=.40,ch=.024,tip=0,sm=0):  # a square lattice arm along the kinked line P. tip: length of the bars that stick out at the end
    P=[V(p) for p in P];P=cr(P,3) if sm else P;L=[0];bay*=(1,1.45,3.2)[LOD]
    for a,c in zip(P,P[1:]):L.append(L[-1]+(c-a).length)
    def at(s):
        i=next(k for k in range(1,len(L)) if s<=L[k]+1e-6);t=(s-L[i-1])/max(1e-6,L[i]-L[i-1]);return P[i-1].lerp(P[i],t)
    n=max(2,int(L[-1]/bay));S=[]
    for i in range(n+1):
        s=L[-1]*i/n;c=at(s);d=(at(min(L[-1],s+.12))-at(max(0,s-.12))).normalized();u=d.cross(V((.2,.1,1)) if abs(d.z)<.9 else V((1,.2,0))).normalized()
        if S:
            u=(S[-1][1]-d*d.dot(S[-1][1])).normalized()
        v=d.cross(u);w=w0+(w1-w0)*i/n;S.append(([c+(u*a+v*g)*w/2 for a,g in((-1,-1),(1,-1),(1,1),(-1,1))],u,d))
    for i in range(n):
        A_,B_=S[i][0],S[i+1][0]
        for j in range(4):
            rod(A_[j],B_[j],ch)
            if i:rod(A_[j],A_[(j+1)%4],ch*.72)
            f=(i+j)%2;rod(A_[j] if f else A_[(j+1)%4],B_[(j+1)%4] if f else B_[j],ch*.66)
    for j in range(4):
        rod(S[-1][0][j],S[-1][0][(j+1)%4],ch*.8)
    if tip:
        for j in range(4):
            p=S[-1][0][j];c=sum(S[-1][0],V((0,0,0)))/4;rod(p,p+S[-1][2]*tip*(1 if j%3==0 else .72)+(p-c)*-.25,ch*.8)
        q=[S[-1][0][j]+S[-1][2]*tip*.7+(S[-1][0][j]-sum(S[-1][0],V((0,0,0)))/4)*-.2 for j in range(4)]
        for j in(0,2):rod(q[j],q[(j+1)%4],ch*.7)
    return P
def rivs(P,n,gap=.085,r=.0095,m='rust',t=(.8,.7,.62)):
    if LOD:return
    b.raw=True;b.tint=t;l=0
    for a,c in zip(P,P[1:]):
        a,c=V(a),V(c);L=(c-a).length;k=max(1,int(L/gap))
        for i in range(k):b.dome(m,a.lerp(c,(i+.5)/k),n,r,r*.6,5)
    b.raw=False
# ---- trunk: riveted plates that run out into roots
RT=[(20,1.55,.10),(75,1.0,.07),(130,1.35,.085),(196,1.65,.10),(262,1.15,.08),(318,1.45,.09)]
def tr(t,z):
    q=.80+.05*math.exp(-abs(z-2.9)*1.2)-.045*max(0,z-3)+.22*math.exp(-z*1.9);k=max(0,1-z/1.55)
    for a,h,w in RT:d=(t-math.radians(a)+pi)%(2*pi)-pi;q+=h*(k**2.7)*math.exp(-d*d/(w*(.55+1.6*k**.5)))+.14*max(0,1-z/2.6)**1.5*math.exp(-d*d/.10)
    return q
def tp(t,z):return V((math.cos(t)*tr(t,z),math.sin(t)*tr(t,z),z-.03-.13*max(0,1-z/.12)))
top=lambda t:3.62+.24*math.sin(t*2+.5)+.10*math.sin(t*5+1)+.42*math.exp(-((t-math.radians(135)+pi)%(2*pi)-pi)**2/.05)
if LOD==2:
    b.tint=(.8,.8,.8);b.surf('rust',lambda t,v:tp(t,v*top(t)),lin(0,2*pi,12),[0,.05,.13,.26,.45,1],c=(0,0,2))
else:
    NC,rows=(9,[0,.62,1.35,2.15,2.95,9]);J={}
    def cn(i,j):
        k=(i%NC,j)
        if k not in J:J[k]=((i%NC)*2*pi/NC+(rr(-.16,.16) if 0<j<5 else 0)+(j%2)*.32,rows[j]+(rr(-.17,.17) if 0<j<5 else 0))
        t,z=J[k];return t+(i//NC)*2*pi,z
    for j in range(5):
        for i in range(NC):
            Q=[cn(i,j),cn(i+1,j),cn(i+1,j+1),cn(i,j+1)];o=rr(.0,.012);tc=sum(q[0] for q in Q)/4;q_=[]
            for a,c in zip(Q,Q[1:]+Q[:1]):
                for k in range(8):t=a[0]+(c[0]-a[0])*k/8;z=a[1]+(min(c[1],9)-a[1])*k/8;q_.append((t,min(z,top(t))))
            f=lambda x,z,tc=tc,o=o:(lambda t:tp(t,z)+e(math.degrees(t))*o)(tc+x/.95)
            P_=[((t-tc)*.95,z) for t,z in q_];b.tint=tn(.55,.95,(1,.98,.96));b.panel('rust',f,P_,step=.135 if j<2 else .19)
            c=V((sum(p[0] for p in P_)/len(P_),sum(p[1] for p in P_)/len(P_)))
            if LOD==0:
                ins=[V(p).lerp(c,min(.4,.034/max(.05,(V(p)-c).length))) for p in P_];pts=[f(p.x,p.y) for p in ins];b.raw=True;b.tint=(.85,.62,.5);acc=0
                for a,d in zip(range(len(pts)),list(range(1,len(pts)))+[0]):
                    A_,D_=pts[a],pts[d];L=(D_-A_).length
                    while acc<L:
                        p=A_.lerp(D_,acc/L) if L else A_;n=V((p.x,p.y,.25 if p.z<1 else 0)).normalized()
                        if p.z>.05:b.dome('rust',p,n,.0095,.006,5)
                        acc+=.085
                    acc-=L
                b.raw=False
    b.tint=(.22,.19,.18);b.surf('rust',lambda t,z:V((math.cos(t)*(tr(t,z)-.05),math.sin(t)*(tr(t,z)-.05),z-.035)),lin(0,2*pi,(40,14,8)[LOD]),[.35,.6,1,1.6,2.4,3.3],c=(0,0,2)) if LOD==0 else None
    b.tint=(.35,.3,.28);b.surf('rust',lambda t,v:(lambda p:V((p.x*.965,p.y*.965,p.z)))(tp(t,2.7+v*(top(t)-2.7))),lin(0,2*pi,(28,12,8)[LOD]),[0,.5,1],flip=False,c=(8,0,0)) if 0 else None
    b.add('rust',[(lambda p:V((p.x*.975,p.y*.975,p.z)))(tp(t,z if k else top(t))) for t in lin(0,2*pi,(36,14,8)[LOD]) for k,z in((0,0),(1,2.6))],[(i*2+2,i*2,i*2+1,i*2+3) for i in range((36,14,8)[LOD])],None,True)
# hatch on the side: a boxy frame, a closed plate door
ha=math.radians(47);hn=e(47);hd=e(137);HC=hn*1.02
b.tint=(.62,.60,.58);Q=rrect(-.44,.12,.44,1.78,.20,6);f=lambda x,z:HC+hd*x+UZ*z;b.panel('rust',lambda x,z:f(x,z)+hn*.10,rrect(-.385,.16,.385,1.735,.17,6),step=.22)
for o,w in((.13,.0),):
    P=[f(x,z) for x,z in Q];b.tint=(1.1,1.05,1.0);n=len(P);b.add('iron',[p-hn*.5 for p in P]+[p+hn*.12 for p in P]+[f(x*.86,.95+(z-.95)*.925)+hn*.12 for x,z in Q]+[f(x*.86,.95+(z-.95)*.925)+hn*.08 for x,z in Q],[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(3) for i in range(n)],None,False)
rivs([f(x*.93,.95+(z-.95)*.962)+hn*.121 for x,z in Q+Q[:1]],hn,.10,.012,'iron',(1.2,1.1,1.0));b.tint=(.8,.75,.7);b.rod('iron',f(.26,.98)+hn*.10,f(.26,.98)+hn*.17,.02,8);b.torus('iron',f(.26,.98)+hn*.17,hn,.075,.010,14,6) if LOD<2 else None
for z in(.55,1.35):b.rbox('iron',f(-.36,z)+hn*.125,(.16,.05,.02),Matrix((hd,UZ,hn)).transposed(),(1.0,.95,.9),.004)
# portholes in the trunk, the lamp on its bent arm, the caged box
for a,z,r in((112,2.95,.085),(75,1.95,.10),(290,2.2,.07)):
    n=e(a);c=n*(tr(math.radians(a),z)+.012)+UZ*(z-.03);b.tint=(1.0,.95,.9);b.lathe('iron',c,n,[(-.02,r+.045),(.018,r+.04),(.018,r),(0,r)],16);b.tint=(.02,.03,.035);b.lathe('glas',c,n,[(.002,r),(.004,0)],16)
n=e(38);b.tint=(.75,.72,.70);AR=[n*.95+UZ*1.95,n*1.10+UZ*2.65,n*1.42+UZ*3.12,n*1.95+UZ*3.22,n*2.40+UZ*2.98,n*2.62+UZ*2.55];b.tube('iron',cr(AR,(6,2,1)[LOD]),.021,8);b.tint=(.6,.55,.5);LC=AR[-1];b.lathe('iron',LC+UZ*.02,-UZ,[(0,.03),(.06,.05),(.10,.055),(.16,.10),(.17,.10),(.155,.09),(.10,.045)],16);b.tint=(1,1,1);b.lathe('lamb',LC-UZ*.08,-UZ,[(0,.028),(.05,.045),(.10,.030),(.115,0)],12)
n=e(205);d=e(295);c=n*1.12+UZ*3.02;g=[c+d*x+n*y+UZ*z for z in(-.42,.42) for x,y in((-.27,-.25),(.27,-.25),(.27,.25),(-.27,.25))]
for i in range(4):
    for p,q in((i,(i+1)%4),(i+4,(i+1)%4+4),(i,i+4)):rod(g[p],g[q],.018)
b.rbox('rust',c-UZ*.40,(.5,.54,.02),Matrix((n,d,UZ)).transposed(),(.8,.8,.8),0);b.rbox('rust',c+UZ*.41,(.5,.54,.02),Matrix((n,d,UZ)).transposed(),(.8,.8,.8),0)
if LOD==0:
    for k in range(1,9):
        for s in((2,3),(1,2),(3,0)):
            a_,c_=g[s[0]],g[s[1]];t=k/9;rod(a_.lerp(c_,t),a_.lerp(c_,t)+UZ*.84,.0035,(1.1,1.1,1.1),n=3);rod(a_.lerp(a_+UZ*.84,t),c_.lerp(c_+UZ*.84,t),.0035,(1.1,1.1,1.1),n=3)
b.tint=(.5,.45,.4);b.lathe('iron',c-UZ*.38,UZ,[(0,.13),(.42,.13),(.50,.05),(.55,.05),(.56,0)],14)
# ---- the pipe in the middle and the lattice around it
b.tint=(.62,.66,.58);b.lathe('steel',(0,0,2.6),UZ,[(0,.36),(1.7,.36),(1.7,.43),(1.78,.43),(1.78,.36),(3.42,.36),(3.42,.50),(3.52,.50)],24)
if LOD==0:
    for i in range(16):b.bolt('iron',V((math.cos(i*pi/8)*.395,math.sin(i*pi/8)*.395,4.38)),UZ,.018,.016)
N=8;ra=lambda z:.78+.16*max(0,(z-4.9)/1.3)**1.5;D=lambda t,z:V((math.cos(t)*ra(z),math.sin(t)*ra(z),z));lv=[2.95,3.45,3.95,4.4,4.85,5.35,5.80,6.16]
for i in range(N):
    a,c=2*pi*(i+.5)/N,2*pi*(i+1.5)/N
    for k in range(len(lv)-1):
        z0,z1=lv[k],lv[k+1];rod(D(a,z0),D(a,z1),.030);rod(D(a,z1),D(c,z1),.022);rod(D(a,z0) if (i+k)%2 else D(c,z0),D(c,z1) if (i+k)%2 else D(a,z1),.019)
        if k%2 and LOD==0:rod(D(a,z1),V((math.cos(a)*.36,math.sin(a)*.36,z1)),.015)
# red lamps between pipe and lattice
for i in range((6,3,2)[LOD]):a=60*i*(1 if LOD==0 else 2)+15;b.tint=(1,.05,.03);b.lathe('lred',e(a)*.56+UZ*(3.75 if i%2 else 4.7),UZ,[(0,.0),(.01,.035),(.07,.04),(.10,.02),(.11,0)],8)
# ---- the house: three long walls, three short ones
SW,LW=1.12,3.05;dS=(LW+2*SW)/math.sqrt(3)-SW*math.sqrt(3)/2;Z0,Z1=6.44,9.02;C=[];K=['x','win','door']
for a in(60,180,300):C+=[e(a)*dS-e(a+90)*SW/2,e(a)*dS+e(a+90)*SW/2]
WL=[('x',C[0],C[1],60),('clock',C[1],C[2],120),('win',C[2],C[3],180),('port',C[3],C[4],240),('door',C[4],C[5],300),('plain',C[5],C[0],0)];W={k:(p,q,(q-p).normalized(),(q-p).length,e(a)) for k,p,q,a in WL}
def on(k,x,z,o=0):p,q,d,l,n=W[k];return p+d*x+n*o+UZ*z
MZ=Z0+1.42;circ=lambda x,z,r,n=18:[(x+math.cos(a)*r,z+math.sin(a)*r) for a in lin(0,2*pi,(n,8,5)[LOD])[:-1]]
def wall(k,x0,x1,z0,z1,holes=(),t=None):
    b.tint=t or tn(.70,.98,(1,.90,.86));p,q,d,l,n=W[k];b.panel('rust',lambda x,z:on(k,x,z,0),[(x0,z0),(x1,z0),(x1,z1),(x0,z1)],holes,step=.24,two=.045,two_tint=(.42,.36,.33))
def ring(k,x,z,r,w=.035):
    c=on(k,x,z,0);n=W[k][4];b.tint=(.95,.9,.85);b.lathe('iron',c,n,[(0,r+w*1.15),(.022,r+w),(.022,r),(-.05,r)],20)
    if LOD==0 and r>.08:
        for i in range(8):a=i*pi/4+.2;b.dome('iron',c+n*.022+(W[k][2]*math.cos(a)+UZ*math.sin(a))*(r+w*.55),n,.007,.005,5)
for k,p,q,a in WL:
    l=(q-p).length;n=e(a);d=(q-p).normalized()
    if k in('door','x'):
        for x0,x1 in((0,.10),(l-.10,l)):wall(k,x0,x1,Z0,Z1)
        wall(k,.10,l-.10,Z1-.16,Z1)
    elif k=='win':
        arch=[(.16,Z0+.74),(l-.16,Z0+.74),(l-.16,Z1-.62)]+[(l/2+(l/2-.16)*math.cos(t),Z1-.62+.34*math.sin(t)) for t in lin(0,pi,(12,6,3)[LOD])[1:]];wall(k,0,l,Z0,Z1,[arch[:-1]] if LOD<2 else [])
    elif k=='port':
        H1=[(l*.40,Z0+1.72,.19),(l*.72,Z0+1.95,.095),(l*.66,Z0+2.24,.105),(l*.86,Z0+2.30,.045)];wall(k,0,l,Z0,MZ,[circ(l*.33,Z0+1.22,.04,8)] if LOD<2 else []);wall(k,0,l,MZ,Z1,[circ(*h_) for h_ in H1] if LOD<2 else [])
        for h_ in H1[:3]:ring(k,*h_)
        for x,z,r in H1[:3]:b.tint=(.10,.12,.12);b.lathe('glas',on(k,x,z,-.02),n,[(0,r),(.004,r*.5),(.005,0)],16) if LOD<2 else None
        if LOD==2:
            for x,z,r in H1:b.tint=(.02,.02,.02);b.lathe('flat',on(k,x,z,.01),n,[(0,r),(.001,0)],10)
    else:
        for z0,z1 in((Z0,MZ),(MZ,Z1)):
            wall(k,0,l/2,z0,z1) if LOD<2 else None;wall(k,l/2,l,z0,z1) if LOD<2 else wall(k,0,l,z0,z1)
    # seams, corner angles, rows of rivets
    if k not in('door','x'):
        if LOD<2:b.rbox('iron',on(k,l/2,MZ,.006),(l,.012,.07),Matrix((d,n,-UZ)).transposed(),(.75,.72,.70),0)
        for z in(MZ-.02,MZ+.02,Z0+.05,Z1-.05):rivs([on(k,.05,z,.012 if abs(z-MZ)<.1 else .0),on(k,l-.05,z,.012 if abs(z-MZ)<.1 else 0)],n,.13,.010,'iron',(1.0,.9,.8))
    for x in(.035,l-.035):
        if LOD<2:b.rbox('iron',on(k,x,(Z0+Z1)/2,.006),(.075,.012,Z1-Z0),Matrix((d,n,-UZ)).transposed(),(.70,.66,.64),0)
        rivs([on(k,x,Z0+.08,.012),on(k,x,Z1-.05,.012)],n,.17,.010,'iron',(1.0,.9,.8))
    if k in('port','clock','plain'):  # grey gussets at the feet of the walls
        for x,s in((0,1),(l,-1)):b.tint=(1.35,1.4,1.45);b.add('iron',[on(k,x,Z0-.02,.014),on(k,x+s*.30,Z0-.02,.014),on(k,x+s*.10,Z0+.26,.014),on(k,x,Z0+.34,.014)],[(0,1,2,3) if s>0 else (3,2,1,0)],None,False) if LOD<2 else None
# floor with its deep edge, beams below
SK=[c+c.normalized()*.07 for c in C];b.tint=(.95,.95,.92)
for i in range(6):
    p,q=SK[i],SK[(i+1)%6];n=(q-p).cross(UZ).normalized();b.rbar('iron',p+UZ*(Z0-.13),q+UZ*(Z0-.13),.05,.24,(1.15,1.12,1.05),UZ,.004);b.rbar('iron',p+UZ*(Z0-.25)-n*.05,q+UZ*(Z0-.25)-n*.05,.14,.016,(1.0,.97,.9),UZ,0) if LOD<2 else None
    rivs([p.lerp(q,.03)+UZ*(Z0-.13)+n*.026,p.lerp(q,.97)+UZ*(Z0-.13)+n*.026],n,.22,.013,'iron',(1.4,1.3,1.2))
    b.rbar('iron',p*.98+UZ*(Z0-.20),p.normalized()*.5+UZ*(Z0-.20),.09,.12,(.95,.92,.88),UZ,.004);m=(p+q)/2
    b.rbar('iron',m*.98+UZ*(Z0-.20),m.normalized()*.5+UZ*(Z0-.20),.08,.12,(.95,.92,.88),UZ,.004) if LOD<2 else None
    rod(m*.96+UZ*(Z0-.28),m.normalized()*.84+UZ*4.95,.030);rod(p*.96+UZ*(Z0-.28),p.normalized()*.86+UZ*5.2,.034)
b.tint=(.55,.5,.46);b.add('rust',[c+UZ*(Z0-.10) for c in C],[(5,4,3,2,1,0)],None,False)
for i in range((22,9,0)[LOD]):  # floor boards inside
    n=(22,9,1)[LOD];y=-3.0+(i+.5)*6/n;L_,R_=[],[]
    for yy in(y-3/n+.02,y+3/n-.02):
        xs=[p.x+(q.x-p.x)*(yy-p.y)/(q.y-p.y) for p,q in((C[j],C[(j+1)%6]) for j in range(6)) if (p.y-yy)*(q.y-yy)<0]
        if len(xs)==2:L_.append(min(xs));R_.append(max(xs))
    if len(L_)==2:x0,x1=max(L_),min(R_);b.rbox('board',((x0+x1)/2,y,Z0+.0),(x1-x0,6/n-.008,.03),None,tn(.22,.34),0)
if LOD==2:b.tint=(.1,.09,.08);b.add('flat',[c+UZ*Z0 for c in C],[(0,1,2,3,4,5)],None,False)
# roof: a low dome over the six corners, plates with raised seams
RH=.86;prof=[(1.055,-.03),(1.05,.05),(.985,.24),(.86,.45),(.68,.62),(.47,.745),(.24,.825),(.06,RH)];prof=prof if LOD<2 else prof[::2]+[prof[-1]]
RP=lambda P,r,z:V((P.x*r,P.y*r,Z1+z))
for i in range(6):
    p,q=C[i],C[(i+1)%6];l=(q-p).length;m=max(1,round(l/.80)) if LOD<2 else 1
    for j in range(m):
        a_,c_=p.lerp(q,j/m),p.lerp(q,(j+1)/m);us=lin(0,1,(3,1,1)[LOD]);PP=[RP(a_.lerp(c_,u),r,z) for r,z in prof for u in us];k=len(us);N_=[];U_=[]
        for y_,(r,z) in enumerate(prof):
            r0,z0=prof[max(0,y_-1)];r1,z1=prof[min(len(prof)-1,y_+1)];mm_=((a_+c_)/2);oo=(q-p).cross(UZ).normalized();dd=mm_.dot(oo);nv=(oo*(z1-z0)+UZ*(r0-r1)*dd).normalized()
            for u in us:N_.append(nv);U_.append(((j+u)*l/m,2.5-y_*.33))
        b.tint=tn(.85,1.2,(1.05,.97,.92));b.add('rust',PP,[(y_*k+u,y_*k+u+1,(y_+1)*k+u+1,(y_+1)*k+u) for y_ in range(len(prof)-1) for u in range(k-1)],U_,True,N_)
        s=[RP(a_,r,z) for r,z in prof];b.tint=(.85,.80,.76) if j else (.65,.6,.58)
        if LOD<2:b.tube('iron',s,.017 if j else .028,5,cap=False)
b.tint=(.2,.17,.15);b.add('rust',[RP(c,1.05,-.03) for c in C]+[RP(c,.9,-.03) for c in C],[(i,i+6,(i+1)%6+6,(i+1)%6) for i in range(6)],None,False);b.tint=(.16,.13,.11);b.add('rust',[RP(c,1.0,.0) for c in C]+[V((0,0,Z1+.72))],[(i,6,(i+1)%6) for i in range(6)],None,False)
b.tint=(.7,.65,.6);b.lathe('iron',(0,0,Z1+RH-.02),UZ,[(0,.24),(.03,.24),(.05,.10),(.10,.08),(.12,0)],14)
# weather vane: a cross with cups
vn=V((.25,.15,Z1+RH-.05));rod(vn,vn+UZ*.72,.014);rod(vn+UZ*.55-e(20)*.30,vn+UZ*.55+e(20)*.30,.011);rod(vn+UZ*.68-e(110)*.28,vn+UZ*.68+e(110)*.28,.009)
for s in(-1,1):b.tint=(1.2,1.1,1.0);b.lathe('iron',vn+UZ*.55+e(20)*.30*s,e(110)*s,[(0,.02),(.06,.055),(.09,.06),(.085,.05)],10)
# ---- hoods, balconies, cages
def spiral(c,x,y,r0,turn,s=1,a0=0,r=.007,m='iron'):
    if LOD:return
    b.tube(m,[c+(x*math.cos(a0+s*t)+y*math.sin(a0+s*t))*r0*(1-t/(turn*2*pi)*.86) for t in lin(0,turn*2*pi,int(turn*14))],r,5,cap=False)
def hood(k,zb,hw,out,hh,back,t,m='rust'):
    p,q,d,l,n=W[k];c=(p+q)/2+UZ*zb;f=lambda u,v:c+d*math.cos(u)*hw*math.cos(v)+n*(math.sin(u)*out*math.cos(v)-back*math.sin(v)*.6)+UZ*hh*math.sin(v);g=(7,4,3)[LOD]
    for i in range(g):
        b.tint=tn(.85,1.15,t);b.surf(m,f,lin(-.25+i*(pi+.5)/g,-.25+(i+1)*(pi+.5)/g,(3,1,1)[LOD]),lin(0,pi/2-.03,(7,4,2)[LOD]),c=c-n*.2,two=.012)
    for i in range(g+1 if LOD<2 else 0):b.tint=(.62,.58,.55);b.tube('iron',[f(-.25+i*(pi+.5)/g,v)+(f(-.25+i*(pi+.5)/g,v)-c)*.012 for v in lin(0,pi/2-.05,(8,4,2)[LOD])],.011,5,cap=False)
    b.tint=(.62,.58,.55);b.tube('iron',[f(u,0) for u in lin(-.25,pi+.25,(18,8,4)[LOD])],.018,6)
def balcony(k,zf,hw,out,h_,nb,top_=1.0):
    p,q,d,l,n=W[k];c=(p+q)/2;E=lambda u,z,s:c+d*math.cos(u)*hw*s+n*math.sin(u)*out*s+UZ*z
    m=(20,10,6)[LOD];U=lin(0,pi,m);b.tint=(.50,.45,.42);b.add('rust',[c+UZ*zf]+[E(u,zf,1) for u in U],[(0,i+1,i+2) for i in range(m)],None,False);b.add('rust',[c+UZ*(zf-.05)]+[E(u,zf-.05,1) for u in U],[(0,i+2,i+1) for i in range(m)],None,False)
    b.tint=(.9,.86,.82);b.add('iron',[E(u,z,s) for u in U for z,s in((zf-.075,1.015),(zf+.03,1.015))],[(i*2+1,i*2+3,i*2+2,i*2) for i in range(m)],None,True);b.tube('iron',[E(u,zf+.035,1.01) for u in U],.012,5)
    pr=[(.90,0),(1.06,.14),(1.17,.36),(1.16,.60),(1.07,.84),(top_,1.0)]
    for i in range(nb):
        u=pi*(i+.0)/(nb-1);b.tint=tn(.8,1.1,(1.1,1.0,.95));b.tube('iron',cr([E(u,zf+z*h_,s) for s,z in pr],(3,1,1)[LOD]),.0095 if LOD<2 else .02,6,cap=False)
    for s,z,r in((top_,1.0,.016),(1.165,.5,.008)):b.tint=(1.0,.92,.88);b.tube('iron',[E(u,zf+z*h_,s) for u in U],r,6)
    fc=E(pi/2,zf+.42*h_,1.19)
    for s in(-1,1):b.tint=(1.0,.92,.88);spiral(fc+d*s*.11+UZ*.09,d*s,UZ,.085,1.6,1,-pi/2);spiral(fc+d*s*.11-UZ*.10,d*s,-UZ,.080,1.6,1,-pi/2);b.tube('iron',cr([fc+UZ*.30,fc+d*s*.05+UZ*.18,fc+d*s*.02,fc+d*s*.05-UZ*.19,fc-UZ*.32],4),.0065,5) if LOD==0 else None
    return E
for k in('door','x'):
    E=balcony(k,Z0-.05,.66,.70,1.08,11 if LOD<2 else 5);p,q,d,l,n=W[k];c=(p+q)/2;hood(k,Z1-.24,.68,.66,.60,.35,(1.05,1.0,.95))
    for s in(-1,0,1):b.rbar('iron',c+d*s*.34+n*.06+UZ*(Z0-.42),c+d*s*.34+n*(.62 if s==0 else .50)+UZ*(Z0-.12),.05,.09,(1.2,1.12,1.0),UZ,.004)
    for s in(-1,1):b.rbox('iron',c+d*s*(l/2-.10)-n*.02+UZ*(Z0+1.2),(.05,.09,2.36),Matrix((d,n,-UZ)).transposed(),(.62,.58,.56),.003)
    y=Z1-.42;b.tint=(.55,.5,.47);fc=c+n*.01+UZ*y
    if LOD==0:
        for s in(-1,1):spiral(fc+d*s*.13,d*s,UZ,.10,1.7,1,0);spiral(fc+d*s*.31+UZ*.05,d*s,-UZ,.09,1.7,1,0);b.tube('iron',cr([fc+d*s*.02-UZ*.14,fc+d*s*.16-UZ*.13,fc+d*s*.30-UZ*.09,fc+d*s*.43-UZ*.10],4),.007,5)
        b.tube('iron',[fc-d*.46-UZ*.15,fc+d*.46-UZ*.15],.010,6)
    if k=='x':  # shut double door behind the second balcony
        for s in(-1,1):b.rbox('board',c+d*s*.22-n*.06+UZ*(Z0+1.02),(.43,.03,2.0),Matrix((d,n,-UZ)).transposed(),(.30,.17,.10),0)
        b.tint=(.02,.02,.02);b.add('flat',[c-d*.46-n*.075+UZ*Z0,c+d*.46-n*.075+UZ*Z0,c+d*.46-n*.075+UZ*(Z1-.1),c-d*.46-n*.075+UZ*(Z1-.1)],[(0,1,2,3)],None,False)
if LOD==0:  # loose wire loops at the front balcony
    p,q,d,l,n=W['door'];c=(p+q)/2+n*.70+UZ*(Z0+.45);b.tint=(.9,.8,.75);random.seed(3)
    for s in(-1,1):b.tube('iron',cr([c+d*s*(.45+rr(0,.22))+n*rr(-.25,.0)+UZ*rr(-.45,.55) for _ in range(9)],5),.004,4)
E=balcony('win',Z0+.62,.52,.46,.92,9 if LOD<2 else 4,1.02);p,q,d,l,n=W['win'];c=(p+q)/2;hood('win',Z1-.66,.54,.48,.40,.16,(2.0,1.9,1.75),'steel')
for i in range((7,4,2)[LOD]):  # the scalloped foot under the bay
    g=(7,4,2)[LOD];z0,z1=Z0+.60-i*.80/g,Z0+.60-(i+1)*.80/g;r0,r1=[(1-(j/g)**1.5)*.9+.06 for j in(i,i+1)];b.tint=tn(.55,.8);b.surf('rust',lambda u,v:c+d*math.cos(u)*.50*(r0+(r1-r0)*v)+n*math.sin(u)*.42*(r0+(r1-r0)*v)+UZ*(z0+(z1-z0)*v),lin(0,pi,(14,7,4)[LOD]),[0,1],c=c+UZ*(z0-.3)-n*.3)
# stove pipe and round dial on the same wall
p,q,d,l,n=W['clock'];x=l*.66;c=on('clock',x,0,.26);b.tint=(.30,.30,.32);b.lathe('iron',c+UZ*(Z0+1.45),UZ,[(-.16,.0),(-.14,.06),(0,.13),(.02,.105),(1.9,.105),(1.9,.12),(1.96,.12),(1.96,.105),(2.75,.105),(2.78,.115),(2.82,.105)],18);b.lathe('iron',c+UZ*(Z0+4.32),UZ,[(-.06,.10),(-.05,.17),(-.02,.175),(.02,.12),(.05,0)],18)
for z in(Z0+1.75,Z0+2.4):b.rbar('iron',on('clock',x,z,.0),c+UZ*z,.05,.03,(.5,.48,.46),UZ,0)
c=on('clock',l*.33,Z0+1.95,.0);b.tint=(1.05,1.0,.95);el=lambda r,h:[c+d*math.cos(a)*r*1.35+UZ*math.sin(a)*r+n*h for a in lin(0,2*pi,(28,14,8)[LOD])[:-1]]
nn=(28,14,8)[LOD];R_=[el(.19,.0),el(.185,.035),el(.150,.035),el(.145,.012)];b.add('iron',[v for r in R_ for v in r],[(k*nn+i,k*nn+(i+1)%nn,(k+1)*nn+(i+1)%nn,(k+1)*nn+i) for k in range(3) for i in range(nn)],None,True);b.tint=(.42,.46,.45);b.add('glas',el(.146,.013),[tuple(range(nn))],None,False)
if LOD==0:
    for i in range(14):a=2*pi*i/14;b.dome('iron',c+d*math.cos(a)*.168*1.35+UZ*math.sin(a)*.168+n*.035,n,.009,.006,5)
# lamp on a scrolled bracket beside the door
if LOD<2:
    c=on('plain',.42,Z0+2.02,0);n=W['plain'][4];d=W['plain'][2];b.tint=(.6,.56,.54);b.tube('iron',cr([c-UZ*.12,c+n*.10+UZ*.02,c+n*.26+UZ*.12,c+n*.40+UZ*.06],4),.010,6);spiral(c+n*.16-UZ*.02,n,UZ,.07,1.4,1,1.2);b.lathe('iron',c+n*.40+UZ*.05,-UZ,[(0,.012),(.05,.03),(.08,.085),(.12,.10),(.115,.09)],14);b.tint=(1,1,1);b.lathe('lred',c+n*.40-UZ*.03,-UZ,[(0,.03),(.05,.05),(.09,.03),(.10,0)],10)
    if LOD==0:b.tint=(.6,.52,.42);b.tube('iron',cr([c+n*.05+UZ*.18,c+n*.09+d*.10-UZ*.25,c+n*.07+d*.16-UZ*.62,c+n*.09+d*.04-UZ*.82,c+n*.06-d*.05-UZ*.60,c+n*.08+d*.02-UZ*.20],5),.006,4)
# inside: lamps, and the pipes of the calliope against the porthole wall
b.tint=(1,1,1)
for a,r,z in((300,.5,8.55),(200,1.0,8.35),(100,.9,8.4)):b.lathe('lamb',e(a)*r+UZ*z,-UZ,[(0,.0),(.01,.03),(.05,.052),(.10,.03),(.11,0)],10)
if LOD==0:
    k='port';c=on(k,1.05,Z0+.95,-.42);d=W[k][2];n=W[k][4];b.tint=(.35,.35,.37);b.lathe('iron',c-d*.62,d,[(0,0),(.0,.10),(1.24,.10),(1.24,0)],16)
    for i in range(11):x=(i-5)*.105;b.tint=(.62,.36,.12);b.lathe('copper',c+d*x+UZ*.09,UZ,[(0,.018),(.09+.03*abs(math.sin(i)),.018),(.13,.026),(.24,.026),(.25,0)],8)
    for s in(-1,1):b.rbox('board',c+d*s*.42-UZ*.48,(.05,.30,.80),Matrix((d,n,-UZ)).transposed(),(.32,.17,.10),.004)
    b.tint=(.45,.22,.12);b.lathe('board',c-n*.62-UZ*.42,UZ,[(0,.17),(.04,.17),(.045,0)],16);b.rod('iron',c-n*.62-UZ*.92,c-n*.62-UZ*.42,.03,8)
# ---- limbs
ar=lambda a,r,z:e(a)*r+UZ*z
def limb(P,w0,w1,**k):return truss([ar(*p) for p in P],w0,w1,**k)
A1=[(228,.80,4.15),(227,1.55,5.05),(226,2.6,5.85),(225,3.55,6.55),(224,4.25,7.5),(223,4.55,8.6),(222,4.35,9.75),(221,3.75,10.65),(222,3.15,11.25)]
limb(A1,.60,.36);limb([A1[-1],(226,2.95,12.0),(230,2.85,12.55)],.32,.16,ch=.020,bay=.32,tip=.75);limb([(221,3.75,10.65),(213,3.55,11.4),(208,3.45,11.9)],.28,.14,ch=.018,bay=.30,tip=.55)
A2=[(196,.80,4.3),(197,1.7,5.2),(199,2.8,6.05),(201,3.7,7.0),(202,4.05,8.2),(203,3.95,9.3),(204,3.55,10.2)]
limb(A2,.52,.30);limb([A2[-1],(206,3.0,10.75),(212,2.6,10.9)],.28,.15,ch=.018,bay=.30,tip=.5)
limb([(225,3.55,6.55),(219,4.6,6.75),(216,5.35,7.25),(214,5.5,7.95)],.36,.18,ch=.019,bay=.32,tip=.5);limb([(219,4.6,6.75),(226,5.0,6.4),(230,5.35,6.5)],.26,.14,ch=.017,bay=.30,tip=.4)
limb([(201,3.7,7.0),(190,3.5,7.9),(186,3.35,8.8)],.30,.15,ch=.018,bay=.32,tip=.5)
B1=[(2,.80,4.15),(4,1.6,5.0),(7,2.7,5.75),(10,3.7,6.35),(13,4.65,7.15),(15,5.35,8.1),(16,5.85,9.0)]
limb(B1,.60,.26);limb([(16,5.85,9.0),(17,6.15,9.6)],.25,.13,ch=.018,bay=.28,tip=.55)
limb([(10,3.7,6.35),(22,3.75,7.5),(26,3.65,8.7),(22,3.45,9.7)],.38,.24,bay=.36,ch=.020);limb([(22,3.45,9.7),(17,3.3,10.6)],.22,.12,ch=.017,bay=.28,tip=.8);limb([(22,3.45,9.7),(33,3.7,10.15),(36,3.9,10.8)],.20,.11,ch=.016,bay=.26,tip=.5);limb([(26,3.65,8.7),(38,3.6,8.95)],.20,.12,ch=.016,bay=.26,tip=.45)
limb([(13,4.65,7.15),(5,4.85,8.2),(3,4.8,9.2),(7,4.95,10.0)],.32,.16,ch=.019,bay=.32,tip=.6)
C1=[(74,.80,4.2),(74,1.7,5.1),(75,2.75,6.0),(76,3.45,7.1),(76,3.55,8.5),(75,3.45,9.9),(74,3.4,11.0)]
limb(C1,.60,.42);limb([C1[-1],(62,3.75,11.55),(52,4.2,12.0)],.36,.17,ch=.020,bay=.32,tip=.35);limb([C1[-1],(90,3.4,11.6),(102,3.3,11.75)],.34,.16,ch=.020,bay=.32,tip=.4);limb([(75,3.45,9.9),(92,3.6,10.05),(104,3.9,10.4),(110,4.2,11.2)],.34,.17,ch=.020,bay=.32,tip=.45);limb([(104,3.9,10.4),(114,4.3,10.0)],.24,.14,ch=.018,bay=.28,tip=.35)
limb([(75,2.75,6.0),(62,3.6,6.9),(56,4.4,7.7),(52,5.0,8.2)],.42,.24);limb([(52,5.0,8.2),(46,5.2,8.9)],.24,.14,ch=.018,bay=.28,tip=.4);limb([(52,5.0,8.2),(56,5.7,8.0)],.24,.14,ch=.018,bay=.28,tip=.4)
limb([(135,.80,4.4),(138,1.8,5.3),(142,3.0,6.1),(146,3.9,7.0),(148,4.3,8.0)],.46,.22);limb([(148,4.3,8.0),(156,4.5,8.9)],.22,.12,ch=.017,bay=.28,tip=.55);limb([(146,3.9,7.0),(136,4.6,7.4)],.22,.13,ch=.017,bay=.28,tip=.45)
limb([(300,.80,4.6),(302,1.5,5.35),(303,2.3,5.95)],.40,.30)
# white floodlights and small plates clipped to the branches
for a,r,z in((223,4.45,9.0),(201,3.85,7.7),(10,3.8,6.75),(75,3.6,8.0)):
    c=ar(a,r-.28,z);b.rbox('steel',c,(.12,.26,.16),R3(math.radians(a),'Z'),(1.6,1.6,1.55),.008)
# orange hoses up the left limb, with their valve box below the floor
if LOD<2:
    for i in range((7,3)[LOD]):
        o=lambda s:e(135)*(i*.035-.10+.05*math.sin(i*2+s))+UZ*(.05*math.cos(i*1.7+s));b.tint=tn(.9,1.2,(.46,.17,.075));b.tube('flat',cr([ar(252,1.35,5.75)+o(0),ar(245,1.9,5.78)+o(1)-UZ*.1,ar(235,2.7,6.15)+o(2),ar(227,3.4,6.8)+o(3)*1.4,ar(224,4.15,7.8)+o(4),ar(223,4.3,8.8)+o(5)*1.3,ar(222,4.1,9.8)+o(6)],(5,2)[LOD]),.0125,6)
    b.rbox('iron',ar(253,1.3,5.78),(.36,.30,.30),R3(math.radians(253),'Z'),(.8,.7,.62),.01)
    for i in range(3):b.tint=(.62,.10,.05);b.lathe('flat',ar(249+i*5,1.52,5.98),UZ,[(0,.0),(0,.05),(.02,.05),(.02,0)],10)
# the tall steam whistle beside the house, stayed with wires
m0=ar(214,3.02,0);b.tint=(.40,.37,.35);b.lathe('iron',m0+UZ*5.9,UZ,[(0,.026),(2.75,.026)],8);b.tint=(.85,.78,.72);b.lathe('iron',m0+UZ*8.62,UZ,[(0,.03),(.05,.07),(.16,.085),(.24,.05),(.30,.05),(.36,.10),(.46,.10),(.50,.05),(.56,.05)],16);b.tint=(1.25,1.1,.95);b.lathe('rust',m0+UZ*9.18,UZ,[(0,.05),(.02,.135),(1.02,.135),(1.04,.12),(1.06,0)],20);b.rbar('iron',m0+UZ*6.2,ar(214,2.0,6.2),.05,.05,(.9,.85,.8))
for q in(ar(280,1.9,Z1+.3),ar(160,1.9,Z1+.3),V((.1,.1,Z1+RH))):
    P=[(m0+UZ*10.2).lerp(q,t)-UZ*.35*math.sin(pi*t) for t in lin(0,1,(10,3,1)[LOD])];b.tint=(.10,.09,.09);b.tube('flat',P,.007 if LOD<2 else .012,4,cap=False)
# tyre swing on the right-hand limb
tc=ar(6,3.35,0);hz=1.42;b.tint=(.10,.095,.09);b.tube('flat',[tc+UZ*5.85,tc+UZ*2.45],.007 if LOD==0 else .02,4,cap=False)
for s in(-1,1):b.tube('flat',[tc+UZ*2.45,tc+e(6)*s*.22+UZ*(hz+.62)],.006 if LOD==0 else .02,4,cap=False)
b.tint=(.085,.078,.070);ax=e(96);b.lathe('flat',tc+UZ*hz,ax,[(-.10,.40),(-.165,.44),(-.18,.56),(-.15,.655),(-.05,.675),(.05,.675),(.15,.655),(.18,.56),(.165,.44),(.10,.40),(.06,.44),(-.06,.44),(-.10,.40)],32)
for i in range((26,0,0)[LOD]):  # tractor lugs
    a=2*pi*i/26;ra_=e(6)*math.cos(a)+UZ*math.sin(a);ta=e(6)*-math.sin(a)+UZ*math.cos(a)
    for s in(-1,1):w_=(ax*s+ta*.55*1).normalized();b.rbox('flat',tc+UZ*hz+ra_*.692+ax*s*.085+ta*(.03*s),(.19,.045,.045),Matrix((w_,ra_.cross(w_),ra_)).transposed(),(.10,.092,.082),.006)
hdone(b,'steampunk-tree-house')
