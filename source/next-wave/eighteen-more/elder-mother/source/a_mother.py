# Elder Mother (Charles Gadeken, 2023): a weeping willow of steel plate with 3,072 light cubes. Ground plan from drone photo 1450, outline from 1346, limbs from the build photos 2199 and 2200
from nwlib import *
from geo2 import *
random.seed(3072)
MEAN.update(steel=(0.451,0.428,0.415),pine=(.585,.455,.313),paint=(.79,.79,.79),cube=(.79,.79,.79),chrome=(.79,.79,.79),ink=(.79,.79,.79),perf=(.308,.289,.244),silv=(.588,.591,.597))
for k_ in MEAN:
    if k_ not in M:mm(k_,(1,1,1),.5,0)
b=K();Z=V((0,0,1));ST=lambda:vary(rng.choice(((.085,.074,.064),(.105,.092,.080),(.070,.064,.060),(.120,.098,.078))),.12)
rng=random.Random(5);SEAM=[]
def plate(Q,tint=None,d=None,m='steel'):  # flat plate with four corners (counter-clockwise from outside)
    Q=[V(q) for q in Q];b.tint=tint or ST();w=max((Q[1]-Q[0]).length,(Q[2]-Q[3]).length);h=max((Q[3]-Q[0]).length,(Q[2]-Q[1]).length);st=d or pick(.16,.5,9);nu,nv=max(1,min(8,round(w/st))),max(1,min(16,round(h/st)));e=lambda i,n:i/n
    o,p=rng.uniform(0,5),rng.uniform(0,5);b.grid(m,[[Q[0].lerp(Q[1],i/nu).lerp(Q[3].lerp(Q[2],i/nu),j/nv) for j in range(nv+1)] for i in range(nu+1)],[[(o+i/nu*w,p+j/nv*h) for j in range(nv+1)] for i in range(nu+1)],smooth=False)
def seam(a,q,r=.009):  # weld bead with dust in it
    if HQ:
        a,q=V(a),V(q);n=max(2,int((q-a).length/.05));b.tint=vary((.24,.20,.16),.2);b.tube('steel',[a.lerp(q,i/n)+V((rng.uniform(-1,1),rng.uniform(-1,1),rng.uniform(-1,1)))*.002 for i in range(n+1)],[r*rng.uniform(.7,1.25) for i in range(n+1)],4,cap=False)
def loft(R,cap=True,seams=True,skip=()):  # closed body of plates between outlines (counter-clockwise from above)
    n=len(R[0])
    for k in range(len(R)-1):
        for i in range(n):
            if (k,i) in skip:continue
            j=(i+1)%n;plate([R[k][i],R[k][j],R[k+1][j],R[k+1][i]])
            if seams:seam(R[k][i],R[k+1][i]);seam(R[k+1][i],R[k+1][j])
    if cap:b.tint=ST();b.add('steel',[V(p) for p in R[-1]],[tuple(range(n))],None,False)
def hexa(c,rx,ry,z,t=0):return [(c[0]+rx*math.cos(t+pi/3*i),c[1]+ry*math.sin(t+pi/3*i),z) for i in range(6)]
# ---- trunk: a wide foot, a bend to the left, then up to the right
T0=hexa((-.72,-.95),.92,.78,0);T1=hexa((-1.42,-.95),.62,.58,2.15);T2=hexa((-.96,-.95),.31,.30,3.95);loft([T0,T1],cap=False);loft([T1,T2])
if HQ:   # a narrow fold that runs down the front plates
    for a,q in(((-1.15,-1.50,2.16),(-.99,-1.235,3.93)),((-1.42,-1.53,2.14),(-.75,-1.72,.05))):seam(a,q,.014)
def buttress(ang,w0,w1,h,out0,out1,topd=.30):  # plated foot that leans on the trunk
    d=V((math.cos(ang),math.sin(ang),0));s=V((-d.y,d.x,0));c0=V((-.72,-.95,0));t=h/2.15;c1=V((-.72-.70*t,-.95,h))
    f=[c0+d*out0-s*w0/2,c0+d*out0+s*w0/2];g=[c1+d*out1-s*w1/2,c1+d*out1+s*w1/2];r=[c1+d*(out1-topd)-s*w1/2*.8+Z*.07,c1+d*(out1-topd)+s*w1/2*.8+Z*.07];k=[c0+d*.2-s*w0/2,c0+d*.2+s*w0/2]
    plate([f[0],f[1],g[1],g[0]]);plate([k[0],f[0],g[0],r[0]]);plate([f[1],k[1],r[1],g[1]]);plate([g[0],g[1],r[1],r[0]])
    for a,q in((f[0],g[0]),(f[1],g[1]),(g[0],g[1]),(g[0],r[0]),(g[1],r[1]),(f[0],f[1])):seam(a,q)
R_=math.radians
buttress(R_(-88),.62,.44,1.55,1.14,.92);buttress(R_(20),.70,.46,1.86,1.05,1.02);buttress(R_(75),.60,.40,1.30,1.08,.95);buttress(R_(150),.66,.42,1.60,.98,.72);buttress(R_(205),.50,.36,1.15,1.02,.80)
# the long fin, a ramp that runs out into the dust
d=V((.60,-.80,0)).normalized();s=V((-d.y,d.x,0));o=V((-.62,-.95,0));A=[o+d*3.05-s*.44,o+d*3.05+s*.44];B_=[o+d*1.18-s*.33+Z*1.22,o+d*1.18+s*.33+Z*1.22];C_=[o+d*.66-s*.24+Z*1.78,o+d*.66+s*.24+Z*1.78];D0=[o+d*.4-s*.56,o+d*.4+s*.56];E_=[o+d*1.18-s*.50,o+d*1.18+s*.50]
plate([A[0],A[1],B_[1],B_[0]]);plate([B_[0],B_[1],C_[1],C_[0]]);plate([E_[0],A[0],B_[0],B_[0]+V((0,0,.001))]);plate([A[1],E_[1],B_[1],B_[1]+V((0,0,.001))]);plate([D0[0],E_[0],B_[0],C_[0]]);plate([E_[1],D0[1],C_[1],B_[1]]);plate([C_[0],C_[1],C_[1]-d*.5+Z*.1,C_[0]-d*.5+Z*.1])
for a,q in((A[0],B_[0]),(A[1],B_[1]),(B_[0],B_[1]),(B_[0],C_[0]),(B_[1],C_[1]),(C_[0],C_[1]),(E_[0],B_[0]),(E_[1],B_[1])):seam(a,q,.011)
# ---- low roots: channel iron with a board on top to sit on
def root(P,w=.25,h=.42,tip=True):
    P=[V((*p,0)) for p in P];k=len(P)
    for i in range(k-1):
        a,q=P[i],P[i+1];d=(q-a).normalized();s=V((-d.y,d.x,0));ha=h;hq=.03 if tip and i==k-2 else h;a=a-d*(.05 if i else 0)
        for e in(-1,1):
            x=[a+s*e*w*.36,q+s*e*w*.36];b.tint=vary((.060,.050,.044),.15);Q=[x[0],x[1],x[1]+Z*hq,x[0]+Z*ha]
            if e<0:plate(Q,b.tint,.3)
            else:plate([Q[1],Q[0],Q[3],Q[2]],b.tint,.3)
            if HQ and i==0:
                for u in(.25,.75):
                    for v in(.3,.7):b.tint=(.10,.085,.07);b.lathe('steel',x[0]+d*(.12+.12*u)+Z*h*v+s*e*.002,s*e,[(0,.016),(.008,.011),(.010,0)],7)
        b.tint=vary((.40,.30,.225),.12);n=(Z-d*((hq-ha)/(q-a).length)).normalized();b.board('pine',[a+Z*(ha+.022),a.lerp(q,.5)+Z*((ha+hq)/2+.022),q+Z*(hq+.022)],n,w,.045)
root([(-1.25,-1.55),(-1.85,-1.60),(-3.06,-.95),(-3.65,-.50)]);root([(-1.85,-1.60),(-2.35,-2.35),(-2.85,-3.20)]);root([(-.35,-1.7),(-.05,-2.75),(-.42,-4.2)]) if 0 else root([(-.55,-1.9),(-.50,-3.05),(-.62,-4.15)]);root([(.10,-1.75),(1.55,-2.10),(2.60,-2.55)]);root([(-.2,-.55),(.95,-.25),(2.15,-.10),(2.95,.02)]);root([(.95,-.25),(1.5,.55),(1.95,1.30)]);root([(-.9,-.3),(-1.0,.75),(-.55,1.65),(-.20,2.25)]);root([(-1.0,.75),(-1.75,1.35),(-2.35,1.75)])
# ---- limbs: square plated tubes that taper; every branch ends in a bare point
CUB=[];WIR=[]
def limb(P,r0,r1,up=Z,cap=False,tint=None):
    P=[V(p) for p in P];k=len(P);R=[];L=sum((q-p).length for p,q in zip(P,P[1:]));l=0
    for i,p in enumerate(P):
        d=(P[min(i+1,k-1)]-P[max(i-1,0)]).normalized();x=d.cross(up).normalized() if abs(d.dot(up))<.97 else d.cross(V((0,1,0))).normalized();y=x.cross(d)
        if i:l+=(p-P[i-1]).length
        r=r0+(r1-r0)*l/L;R.append([p+x*r+y*r*.85,p-x*r+y*r*.85,p-x*r*.8-y*r,p+x*r*.8-y*r])
    for i in range(k-1):
        for j in range(4):
            q=(j+1)%4
            if FARL and r0<.05 and j%2:continue
            plate([R[i][q],R[i][j],R[i+1][j],R[i+1][q]],tint,d=pick(.35,1.2,9))
    if cap or HQ:b.tint=ST();b.add('steel',R[-1],[(3,2,1,0)],None,False)
def spike(p,d,L,r):  # pointed bare end
    p=V(p);d=d.normalized();x=d.orthogonal().normalized();y=d.cross(x);Q=[p+x*r,p+y*r,p-x*r,p-y*r];b.tint=(.30,.205,.145);b.add('steel',Q+[p+d*L],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],None,False)
def hook(p,out,R,rise,tr):  # bent rod that carries one loop of 32 cubes
    p=V(p);out=V((out[0],out[1],0)).normalized();c=p+Z*rise+out*R;n=pick(11,5,2);P=[p]+[c-out*R*math.cos(pi*.93*i/n)+Z*R*1.15*math.sin(pi*.93*i/n) for i in range(n+1)];b.tint=vary((.125,.105,.085),.15)
    if FARL:b.thin=True;[b.bar('steel',P[i],P[i+1],.03,.03) for i in range(1,len(P)-1)];b.thin=False
    else:b.tube('steel',P,.0155,pick(6,3,3),cap=HQ)
    CUB.append((P[-1],out,tr))
LEAD=[(-.96,-.95,3.9),(-.93,-.95,4.55),(-.78,-.90,5.7),(-.66,-.95,6.9),(-.52,-.92,8.0),(-.44,-.90,8.75)]
limb(LEAD[:2],.24,.20);limb(LEAD[1:],.185,.07)
if not FARL:b.tint=(.10,.088,.076);b.bx('steel',V((-.94,-.95,4.0)),(.62,.60,.04))
def at(z):
    for p,q in zip(LEAD,LEAD[1:]):
        if p[2]<=z<=q[2]:return V(p).lerp(V(q),(z-p[2])/(q[2]-p[2]))
TC=V((-.60,-.95,0))
def bough(z0,az,Rm,zm,tips,r=.11):  # one main limb from the trunk and its branches; tips: (angle, reach, height, hooks)
    o=at(z0);a=R_(az);m=TC+V((math.cos(a)*Rm,math.sin(a)*Rm,zm));k=o.lerp(m,.5)+Z*.22;limb([o,k,m],r,r*.62)
    for t,(aa,rr_,zz,hk) in enumerate(tips):
        a2=R_(aa);e=TC+V((math.cos(a2)*rr_,math.sin(a2)*rr_,zz));s_=(k.lerp(m,.55+.2*(t%3)) if t else m);d=(e-s_);L=d.length;j=s_.lerp(e,.5)+Z*rng.uniform(.04,.14);limb([s_,j,e],.052,.030);dd=(e-j).normalized();spike(e,dd,.20,.030)
        for h in range(hk):
            f=.30+.70*(h+.5)/hk;p=s_.lerp(j,f*2) if f<.5 else j.lerp(e,f*2-1);side=(1 if (h+t)%2 else -1);oa=a2+side*rng.uniform(.5,1.25)*(1-.55*(h==hk-1));hook(p,(math.cos(oa),math.sin(oa)),rng.uniform(.20,.30),rng.uniform(.12,.30),0)
bough(4.15,-12,1.5,5.15,[(-28,3.9,5.75,6),(8,3.9,5.65,6),(-10,2.5,5.35,3)],.13)
bough(4.55,165,1.6,5.4,[(178,4.0,5.65,6),(150,3.8,5.8,5)],.125)
bough(4.6,-95,1.4,5.0,[(-118,3.4,5.25,5),(-72,3.5,5.2,5),(-98,1.9,5.15,3)],.12)
bough(4.9,85,1.5,5.4,[(62,3.5,5.6,5),(112,3.5,5.7,5)],.12)
bough(5.5,-143,1.5,6.3,[(-160,3.2,6.65,5),(-128,2.6,6.7,4)],.105)
bough(5.7,28,1.6,6.3,[(18,3.2,6.85,5),(50,2.8,6.8,4)],.105)
bough(6.1,-52,1.2,6.9,[(-36,2.5,7.3,5),(-76,2.1,7.4,5)],.09)
bough(6.3,146,1.3,7.1,[(168,2.7,7.5,5),(120,2.2,7.6,5)],.09)
bough(7.2,-110,.7,7.8,[(-142,1.7,8.15,6),(-62,1.5,8.2,6)],.07)
bough(7.4,40,.7,7.9,[(20,1.7,8.25,6),(80,1.5,8.3,5)],.07)
# crown
e=V(LEAD[-1]);spike(e,V((.1,0,1)),.25,.05)
for i in range(4):
    a=pi/2*i+.5;q=e-Z*.15*i;p=q+V((math.cos(a)*.45,math.sin(a)*.45,.10));limb([q,p],.030,.020);spike(p,p-q,.12,.020);hook(p-(p-q)*.2,(math.cos(a+.6),math.sin(a+.6)),.20,.12,1)
while len(CUB)>96:CUB.pop(rng.randrange(len(CUB)))
print('hooks',len(CUB),'cubes',len(CUB)*32)
# ---- cubes of milky plastic: two strings of sixteen from every hook
CS=[]
def cubeQ(c,yaw,tx,ty,s,hh):  # softly rounded
    c=V(c);R=Matrix.Rotation(yaw,3,'Z')@Matrix.Rotation(tx,3,'X')@Matrix.Rotation(ty,3,'Y');a,h=s/2,hh/2
    b.tint=(hsh,1,1)
    if HQ:
        e=.011;vs=[];ix={}
        for X in(-1,1):
            for Y in(-1,1):
                for W in(-1,1):
                    for k,v in enumerate(((a,a-e,h-e),(a-e,a,h-e),(a-e,a-e,h))):ix[X,Y,W,k]=len(vs);vs.append(c+R@V((X*v[0],Y*v[1],W*v[2])))
        F=[]
        for k in range(3):
            i,j=(k+1)%3,(k+2)%3
            for g in(-1,1):
                q=[]
                for u,w in((-1,-1),(1,-1),(1,1),(-1,1)):
                    S=[0,0,0];S[k]=g;S[i]=u;S[j]=w;q.append(ix[(*S,k)])
                F.append(tuple(q if g>0 else q[::-1]))
            for u in(-1,1):   # bevel between face i and face j, along k
                for w in(-1,1):
                    S=[0,0,0];S[i]=u;S[j]=w;S[k]=-1;A_=[ix[(*S,i)],ix[(*S,j)]];S[k]=1;A_+=[ix[(*S,j)],ix[(*S,i)]];F.append(tuple(A_ if u*w>0 else A_[::-1]))
        b.add('cube',vs,F,[(0,0)]*len(vs),False)
    else:
        vs=[c+R@V((X*a,Y*a,W*h)) for W in(-1,1) for X,Y in((-1,-1),(1,-1),(1,1),(-1,1))];F=[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)];b.add('cube',vs,F,[(0,0)]*8,False)
for p,o,tr in CUB:
    n1=max(10,min(22,round(rng.gauss(16,3.4))));mx_=max(10,int((p.z-2.15)/.178));n1=min(n1,mx_);n1=max(n1,32-mx_) if 32-mx_<=mx_ else n1;s_=V((-o.y,o.x,0));g0=rng.uniform(.160,.190);z0=rng.uniform(.05,.16)
    if FARL:
        x=p;L=(n1 if rng.random()<.6 else 32-n1)*g0;n=4
        for i in range(n):
            hsh=rng.uniform(.25,1);z=p.z-z0-L*(i+.5)/n;h=L/n*.38;w=.095;yw=rng.uniform(0,1.5);u=V((math.cos(yw),math.sin(yw),0))*w;v=V((-u.y,u.x,0));c=V((p.x,p.y,z));b.tint=(hsh,1,1);vs=[c+a_*1.25+Z*q for q in(-h,h) for a_ in(u+v*.3,v-u*.5,-u-v*.6)];b.add('cube',vs,[(0,1,4,3),(1,2,5,4),(2,0,3,5)],[(0,0)]*6,False)
        continue
    for e in(-1,1):
        q=p+s_*e*.035;dr=V((rng.uniform(-.05,.05),rng.uniform(-.05,.05),0))+s_*e*.045;top=V(q);last=None
        nn_=n1 if e<0 else 32-n1
        for i in range(nn_):
            t=(i+.5)/16;dr=dr if i!=9 else dr+V((rng.uniform(-.04,.04),rng.uniform(-.04,.04),0))*0;hsh=rng.uniform(.2,1);c=q+dr*t*1.3+V((rng.uniform(-.028,.028),rng.uniform(-.028,.028),-z0-g0*(i+.5+(.3 if e>0 else 0)+rng.uniform(-.13,.13))));cubeQ(c,rng.uniform(0,1.57),rng.gauss(0,.16),rng.gauss(0,.16),.150,.112);last=c
        if HQ:b.tint=(.34,.33,.31);b.tube('ink',[top,top.lerp(last,.5),last],.0045,3,cap=False)
        elif NEAR and e>0:b.tint=(.34,.33,.31);b.bar('ink',top,last,.006,.006) if 0 else None
# cables along the limbs are left out of the far and middle versions
# ---- ring of benches
J=[(-5.68,-4.12),(-4.12,-5.85),(-2.31,-6.6),(-.16,-7.04),(1.82,-6.76),(3.76,-5.97),(5.34,-4.65)],[(6.95,-2.2),(6.81,-1.0),(6.37,1.23),(4.9,3.45),(2.56,5.01),(.3,5.45),(-2.0,5.09),(-3.9,4.3),(-5.28,2.74),(-6.39,.64),(-6.67,-1.53),(-5.68,-4.12)]
for L in J:
    L=[V((*p,0)) for p in L]
    for i,(p,q) in enumerate(zip(L,L[1:])):
        d=(q-p).normalized();s=V((-d.y,d.x,0));
        for e in(-1,1) if not FARL else(0,):b.tint=vary((.36,.285,.215),.10);b.board('pine',[p-d*.02+s*e*.083+Z*.45,p.lerp(q,.5)+s*e*.083+Z*(.45-.008),q+d*.02+s*e*.083+Z*.45],Z,.16 if not FARL else .33,.045)
        if not FARL:b.tint=vary((.34,.26,.18),.1);b.board('pine',[p+d*.1+Z*.37-s*.02,q-d*.1+Z*.37-s*.02],s,.10,.04)
    for i,p in enumerate(L):
        d=((L[min(i+1,len(L)-1)]-L[max(i-1,0)])).normalized();s=V((-d.y,d.x,0))
        if FARL:b.tint=(.34,.24,.15);b.bar('pine',p-s*.12+Z*.21,p+s*.12+Z*.21,.28,.42);continue
        for e in(-1,1):
            x=p+d*e*.11
            for f in(-1,1):b.tint=vary((.46,.32,.19),.12);b.board('pine',[x+s*f*.075+Z*0,x+s*f*.075+Z*.425],d,.145,.042)
        b.tint=vary((.46,.32,.19),.12);b.board('pine',[p-d*.09+Z*.14,p+d*.09+Z*.14],s,.09,.04)
# ---- six loudspeakers with mirror domes, and a bottle
WH=(.60,.605,.62)
def octo(c,r,z0,z1,r1=None,tint=WH,cap=True,m='paint'):
    c=V((*c,0));r1=r1 or r;A=[[c+V((math.cos(pi/8+pi/4*i)*q,math.sin(pi/8+pi/4*i)*q,z)) for i in range(8)] for q,z in((r,z0),(r1,z1))]
    for i in range(8):plate([A[0][i],A[0][(i+1)%8],A[1][(i+1)%8],A[1][i]],vary(tint,.02),pick(.25,9,9),m)
    if cap:b.tint=tint;b.add(m,A[1],[tuple(range(8))],None,False)
for n_,c in enumerate([(-2.53,1.52),(1.59,2.09),(4.0,-.52),(2.9,-4.17),(-.96,-4.84),(-3.7,-2.72)]):
    octo(c,.30,0,.76);o=V((*c,0))
    if not FARL:octo(c,.325,.76,.785)
    b.tint=(.62,.63,.65);k=pick(8,4,3);b.lathe('chrome',o+Z*.785,Z,[(.235*math.sin(pi/2*i/k)*1.0,.25*math.cos(pi/2*i/k)) for i in range(k+1)],pick(28,14,8))
    if not FARL:
        for i in range(0,8,2):
            a=pi/4*i;u=V((math.cos(a),math.sin(a),0));f=.30*math.cos(pi/8);b.tint=(.66,.665,.68);b.lathe('paint',o+u*f+Z*.47,u,[(0,.066),(.007,.064),(.009,.056)],pick(18,8,5));b.tint=(.42,.425,.44);b.lathe('perf',o+u*(f+.006)+Z*.47,u,[(0,.056),(.004,.03),(.006,0)],pick(18,8,5))
        if HQ:
            for i in range(8):
                a=pi/4*i;u=V((math.cos(a),math.sin(a),0));s=V((-u.y,u.x,0));f=.30*math.cos(pi/8)+.0015
                for g in range(9):
                    x,z=rng.uniform(-.10,.10),.012+abs(rng.gauss(0,.028));q=rng.uniform(.005,.011);b.tint=(.02,.02,.022);b.add('ink',[o+u*f+s*(x+e*q)+Z*(z+w*q) for e,w in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],None,False)
c=(5.46,-2.72);octo(c,.27,0,1.05,cap=False);octo(c,.27,1.05,1.32,.15,cap=False);octo(c,.15,1.32,1.78,.13);octo(c,.17,1.74,1.90)
if not FARL:
    o=V((*c,1.19));a=-pi/2;u=V((0,-1,.43)).normalized();y=V((0,.43,1)).normalized();b.tint=(.55,.03,.03)
    for e in(-1,1):b.bar('ink',o+u*.205-V((1,0,0))*.045*e-y*.06,o+u*.205+V((1,0,0))*.045*e+y*.06,.022,.006)
save('mother',(b,'body'))
