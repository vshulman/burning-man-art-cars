# The red hooded figure with the fur sofa in its lap, after one photo (seen from the front; the back is plain cloth, guessed)
from herolib import *
from mathutils import noise as mn_
b=H();sin,cos=math.sin,math.cos;random.seed(6);RED=(.40,.006,.034)
Hh=2.76;px=lambda x,y:((x-722)/1230*Hh,(1300-y)/1230*Hh)  # photo pixels -> metres, seen from the front
K=[(0,1.12,.80,.45),(.22,1.29,.94,.45),(.45,1.40,1.00,.45),(.62,1.385,1.0,.45),(1.0,1.20,.86,.43),(1.3,1.02,.72,.42),(1.54,.84,.58,.41),(1.66,.64,.50,.39),(1.75,.445,.43,.36),(1.95,.41,.42,.34),(2.2,.415,.44,.31),(2.42,.395,.42,.30),(2.58,.32,.34,.31),(2.69,.20,.22,.32),(2.745,.09,.10,.33),(2.76,.004,.004,.33)]
kz=[k[0] for k in K];kv=lambda z,i:float(np.interp(z,ZF,CF[:,i]));CF=np.array(cat(K,12));ZF=CF[:,0]
HW=[(1.16,0),(1.22,.014),(1.35,.045),(1.5,.115),(1.7,.215),(1.9,.295),(2.1,.312),(2.25,.30),(2.36,.255),(2.42,.19),(2.45,.12),(2.462,0)];hw=lambda z:float(np.interp(z,[h[0] for h in HW],[h[1] for h in HW]))
xm=lambda z:.02+.03*max(0,1.7-z)  # middle of the opening, a little to the right lower down
# folds: lines in the photo, width, height
FO=[]
def fo(w,a,*p):FO.append((max(w,.0185),a*.95,np.array([px(*q) for q in p])))
for i in range(5):fo(.016,.017,(552+i*13,400),(556+i*13,560),(598+i*17,700),(690+i*22,812-i*4),(770+i*12,880-i*18))
for i in range(4):fo(.020,.020,(556-i*9,500),(522-i*20,660),(492-i*22,820),(486-i*26,1050))
fo(.03,.012,(500,560),(330,760),(235,950),(262,1050));fo(.022,.012,(540,520),(430,570),(350,620));fo(.022,.010,(540,535),(420,620),(340,720));fo(.03,.014,(660,900),(570,840),(500,740));fo(.025,.012,(690,980),(560,900),(480,800))
for i in range(4):fo(.013,.020,(862+i*11,270),(870+i*10,430),(866+i*11,600),(846+i*13,725),(822+i*15,860),(800+i*20,980))
for i in range(8):q=i/7;fo(.013+.006*q,.017,(852,742+i*3),(930+10*q,668+44*q),(1010+20*q,612+70*q),(1078+30*q,600+110*q))
fo(.03,.012,(880,760),(1040,820),(1180,960));fo(.025,.010,(870,780),(980,880),(1050,1000))
for i in range(4):fo(.018,.010,(590+i*70,150+8*abs(i-1.5)),(620+i*55,185),(655+i*45,215))
def disp(x,z):
    s=0
    for w,a,L in FO:
        best=9;tb=0;n=len(L)-1
        for i in range(n):
            q,d=L[i],L[i+1]-L[i];t=max(0,min(1,((x-q[0])*d[0]+(z-q[1])*d[1])/(d@d)));e=math.hypot(x-q[0]-d[0]*t,z-q[1]-d[1]*t)
            if e<best:best=e;tb=(i+t)/n
        if best<w*3.2:s+=a*(math.exp(-(best/w)**2)*1.25-.35*math.exp(-((best-w*1.5)/w)**2))*min(1,tb*6+.15,(1-tb)*4)
    return .034*math.tanh(s/.034)*(1 if x<.25 or z>1.45 else .75)
def shape(t,z,k=1.):
    w,d,y=kv(z,1),kv(z,2),kv(z,3);x=sin(t)*w;fr=cos(t);p=V((x,y-fr*d,z));n=V((sin(t)/w,-fr/d,0)).normalized();o=0
    # the cloth hangs on a frame of straight rods: slightly flat between them
    o+=.016*sm(.3,1.0,w)*(abs(sin(t*4.5+z*1.7))-.6)+.012*mn_.noise(V((x*2.2,z*1.6,fr*2)))
    if fr>-.1:o+=disp(x,z)*sm(-.1,.35,fr)
    else:o+=.010*sin(t*23+2*sin(z*3))*sm(.2,1.4,z)*(1-sm(1.9,2.3,z))
    if z<.12:o+=.02*sin(t*31)*(1-z/.12)
    return p+n*o*k
rows=(list(np.linspace(0,1.1,26))+list(np.linspace(1.14,2.30,58))+list(np.linspace(2.32,2.47,16))+list(np.linspace(2.49,2.755,15)),list(np.linspace(0,1.1,7))+list(np.linspace(1.2,2.30,13))+[2.36,2.41,2.44,2.462,2.5,2.58,2.66,2.72,2.755],[0,.4,.8,1.2,1.55,1.75,2.1,2.40,2.46,2.62,2.755])[LOD];n=(280,52,16)[LOD]
def row(z):
    o=hw(z);w=kv(z,1);x0=xm(z);tr=math.asin(min(.97,(x0+o)/w));tl=math.asin(max(-.97,(x0-o)/w))+2*pi;r=[]
    for i in range(n+1):
        u=i/n;q=.5-.5*cos(pi*u);q=.5+math.copysign(abs(2*u-1)**.62,2*u-1)/2;u=u*.35+q*.65;t=tr+(tl-tr)*u;p=shape(t,z)
        if o>0:e=min(u,1-u);p.y-=.045*math.exp(-(e*30)**2)*min(1,o/.08)  # the rim stands forward
        r.append(p)
    return r
G=[row(z) for z in rows];P=[p for r in G for p in r];U=[]
for r in G:
    l=0
    for i,p in enumerate(r):l+=(p-r[i-1]).length if i else 0;U.append((l,p.z*1.08+.2*sin(p.x*2)))
F_=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(len(G)-1) for j in range(n)]
b.tf=lambda p:tuple(c*(.92+.16*mn_.noise(p*1.3)+.10*mn_.noise(p*5)) for c in RED);b.raw=True;b.add('knit',P,F_,U,True)
if LOD<2:  # the hem round the face
    A_=[r[0] for r,z in zip(G,rows) if 1.2<z<2.462];B_=[r[-1] for r,z in zip(G,rows) if 1.2<z<2.462];L=A_+B_[::-1];b.tf=None;b.tint=tuple(c*.8 for c in RED);b.tube('knit',L,.011,(8,4)[LOD])
b.raw=False;b.tf=None
# inside of the hood: the same cloth from behind, in shade
IC=V((0,.33,0));inr=lambda p,k:p.lerp(V((0,.33,p.z)),k)
rin=[r for r,z in zip(G,rows) if 1.1<z<2.75][::(2,1,1)[LOD]];st=(4,2,2)[LOD];Pi=[inr(r[j],.10) for r in rin for j in range(0,n+1,st)];m_=n//st+1;b.raw=True;b.tint=(.16,.004,.014);b.add('knit',Pi,[(i*m_+j,(i+1)*m_+j,(i+1)*m_+j+1,i*m_+j+1) for i in range(len(rin)-1) for j in range(m_-1)],[(p.x,p.z) for p in Pi],True);b.raw=False
b.tint=(.10,.008,.012);b.raw=True;q=[inr(p,.11) for p in rin[0][::st]];b.add('knit',q,[tuple(range(len(q)))],None,False);b.raw=False
if LOD<2:
    # triangles of dark rods
    def ip(t,z):w,d,y=kv(z,1)*.86,kv(z,2)*.86,kv(z,3);return V((sin(t)*w,y-cos(t)*d,z))
    LV=[1.35,1.72,2.05,2.36,2.60];N_=9;pt=[[ip(.75+(2*pi-1.5)*((j+.5*(i%2))/N_),z) for j in range(N_+1) if .5*(i%2)+j<=N_] for i,z in enumerate(LV)];b.tint=(.030,.022,.020)
    for i,r in enumerate(pt):
        for a_,c_ in zip(r,r[1:]):b.tube('strut',[a_,c_],.0085,6)
        if i+1<len(pt):
            for a_ in r:
                for c_ in sorted(pt[i+1],key=lambda q:(q-a_).length)[:2]:b.tube('strut',[a_,c_],.0085,6)
    # an old fishing net that hangs in the opening
    def net(u,v):  # u across, v down
        x=.02+(u-.5)*(.60-.20*v);z=2.12-.72*v-.16*(1-(2*u-1)**2)*(1-v)**1.5;y=kv(max(1.45,z),3)-kv(max(1.45,z),2)*.80+.10*sin(u*pi)+.07*sin(u*7+v*5)+.05*v;return V((x+.012*sin(v*23+u*9),y,z+.010*sin(u*31)))
    NU,NV=(13,7)[LOD],(19,9)[LOD];b.raw=True
    for i in range(NU):
        for s in(1,-1):
            L=[]
            for j in range(NV+1):
                u=(i+.5*(j%2)*s+.25)/NU
                if 0<=u<=1:L.append(net(u,j/NV))
            v=random.uniform(.55,.95);b.tint=(.42*v,.34*v,.23*v)
            if len(L)>2:b.tube('rope',L,.0036 if not LOD else .012,3)
    b.tint=(.40,.32,.22);b.tube('rope',[net(u,0) for u in np.linspace(0,1,14)],.010,6);b.raw=False
# ---- the sofa: velvet body, long pink fur on the seat and on the big arm that comes out towards you
s_=.82
def pil(x0,x1,y0,y1,z0,z1,r,m,nz=6,wob=0.):
    c=V(((x0+x1)/2,(y0+y1)/2));a,d=(x1-x0)/2,(y1-y0)/2;N_=(72,30,12)[LOD];pr=[(0,z) for z in np.linspace(z0,z1-r,(nz,2,2)[LOD])]+[(r*(1-cos(t)),z1-r+r*sin(t)) for t in np.linspace(0,pi/2,(7,3,2)[LOD])[1:]]+[(q,z1+.006) for q in np.linspace(r,min(a,d),(5,2,2)[LOD])[1:]];P_=[];U_=[]
    for k,z in pr:
        for i in range(N_+1):
            t=2*pi*i/N_;cx,sx=math.copysign(abs(cos(t))**.42,cos(t)),math.copysign(abs(sin(t))**.42,sin(t));p=V((c.x+cx*(a-k),c.y+sx*(d-k),z));g=wob*mn_.noise(p*4);p+=V((cx,sx,.6 if k else 0))*g;P_.append(p);U_.append((t*(a+d)/2*1.15,z-k*1.0))
    b.raw=True;b.add(m,P_,[(i*(N_+1)+j,i*(N_+1)+j+1,(i+1)*(N_+1)+j+1,(i+1)*(N_+1)+j) for i in range(len(pr)-1) for j in range(N_)],U_,True);b.raw=False
b.tint=(.40,.05,.028);pil(-1.42*s_,1.1*s_,-1.35*s_,.2,0,.43*s_,.05,'knit',10,.022)
if LOD==0:
    for x in(-.62,.02):b.tint=(.40,.09,.05);b.tube('knit',[(x+.004*sin(i),-1.352*s_-.004+.0*i,.02+.031*i) for i in range(11)],.005,5)
b_=[(-1.5*s_,.55*s_,-1.42*s_,.15,.37*s_,.62*s_,.10),(.35*s_,1.34*s_,-2.12*s_,.15,.05,.92*s_,.23)]
b.tint=(.9,.9,.9)
for x0,x1,y0,y1,z0,z1,r in b_:pil(x0,x1,y0,y1,z0,z1,r,'fur',8,.03)
def tuft(p,nn,l,down):
    d=(nn*(random.uniform(.25,.6) if nn.z<.8 else random.uniform(.06,.26))+down+V((random.uniform(-.28,.28),random.uniform(-.28,.28),0))).normalized();top=nn.z>.8;s=d.cross(nn+V((random.uniform(-.5,.5),random.uniform(-.5,.5),0))).normalized();w=random.uniform(.004,.0095);g_=0 if top else 1;q=[p-nn*.018,p+d*l*.40+nn*.006,p+d*l*.78-V((0,0,l*.09*g_)),p+d*l-V((0,0,l*.22*g_))];ou,ov=.5*round(p.x*9)/9*2.3+p.y*1.1+random.uniform(-.03,.03),p.z*1.6+random.uniform(-.05,.05);v=random.uniform(.80,1.25)
    P_=[q[0]-s*w*.4,q[0]+s*w*.4,q[1]-s*w*.95,q[1]+s*w*.95,q[2]-s*w*.6,q[2]+s*w*.6,q[3]];U_=[(ou-w,ov),(ou+w,ov),(ou-w,ov-l*.45),(ou+w,ov-l*.45),(ou-w*.5,ov-l*.8),(ou+w*.5,ov-l*.8),(ou,ov-l)];nm=(nn+s*random.uniform(-.55,.55)+V((0,0,.2))).normalized();F__=[(0,1,3,2),(2,3,5,4),(4,5,6)];w0=(P_[1]-P_[0]).cross(P_[3]-P_[0]);F__=F__ if w0.dot(nn)>0 else [f[::-1] for f in F__];b.tint=(v*.95,v*.95,v*.95);o=len(b.t['fur']);b.add('fur',P_,F__,U_,True,[nm]*7);b.t['fur'][o]=b.t['fur'][o+1]=(v*.42,v*.30,v*.35) if not top else (v*.65,v*.55,v*.6);b.t['fur'][o+6]=(v*1.12,v*1.2,v*1.15)
PER={}
def per(a,d):  # even along the outline
    k_=(round(a,3),round(d,3))
    if k_ not in PER:
        T=np.linspace(-pi,pi,721);X_=np.sign(np.cos(T))*abs(np.cos(T))**.42*a;Y_=np.sign(np.sin(T))*abs(np.sin(T))**.42*d;L=np.concatenate([[0],np.cumsum(np.hypot(np.diff(X_),np.diff(Y_)))]);PER[k_]=(T,L/L[-1])
    T,L=PER[k_];return float(np.interp(random.random(),L,T))
b.raw=True
for i in range((15500,900,0)[LOD]):
    k=1 if random.random()<.56 else 0;x0,x1,y0,y1,z0,z1,r=b_[k];a,d=(x1-x0)/2,(y1-y0)/2;c=V(((x0+x1)/2,(y0+y1)/2));l=random.uniform(.07,.125)
    if random.random()<.36:p=V((random.uniform(x0+r*.6,x1-r*.6),random.uniform(y0+r*.6,y1-.12),z1));nn=V((0,0,1));dn=V((random.uniform(-.5,.5)+(p.x-c.x)*.9,-.8*(1 if k==0 else .8),0))
    else:
        t=per(a,d) ;cx,sx=math.copysign(abs(cos(t))**.42,cos(t)),math.copysign(abs(sin(t))**.42,sin(t));z=random.uniform(z0+.0,z1);g=max(0,z-(z1-r));k_=r-math.sqrt(max(0,r*r-g*g));p=V((c.x+cx*(a-k_),c.y+sx*(d-k_),z));nn=V((math.copysign(abs(cx)**4,cx),math.copysign(abs(sx)**4,sx),g/r)).normalized();dn=V((0,0,-1.1))
        if p.y>.0 or(k==0 and p.x>x1-.05):continue
    if k==0 and p.x>b_[1][0] :continue
    tuft(p+nn*random.uniform(0,.02),nn,l if LOD==0 else l*1.4,dn)
b.raw=False
hdone(b,'red-hood')
