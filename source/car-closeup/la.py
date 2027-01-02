# La Contessa, 2002 to 2003 look with the holed sails. +x forward, +y port, metres
from vic import *
random.seed(21); b=B2()
M['sail']=mat('sail',tex='sail_c.png',rough=.95,alpha=True); M['contim']=mat('contim',tex='contim_c.png',nor='contim_n.png',rough=.86); M['confg']=mat('confg',tex='matte_c.jpg',orm='matte_orm.jpg',nor='matte_n.jpg'); M['conwd']=mat('conwd',tex='wood_c.jpg',nor='wood_n.jpg',rough=.85); M['conpt']=mat('conpt',tex='paint_c.jpg',orm='paint_orm.jpg',nor='paint_n.jpg')
TW,TH=2048.,1024.
def tu(x,y): return (x/TW,1-y/TH)
def plk(r,u,w): return tu(u*409.6,r*64+2+60*w)          # plank r, u metres along it, w 0 at its top edge
OAK=(.72,.58,.42); NAVY=(.085,.10,.125); RED=(.26,.055,.04); GOLD=(.62,.48,.20); IRON=(.10,.09,.085); ROPE=(.52,.44,.33); PALE=(.72,.66,.50)
XB,XS=5.35,-5.35; ZW=2.70 # ZW: height of the waist, where the upper stern steps out over the lower one (photo 18)
def lerpt(x,T):
    for (a,p),(c,q) in zip(T,T[1:]):
        if x<=c: return p+(q-p)*sm(a,c,x)
    return T[-1][1]
GP=[(XS,5.32),(-4.9,4.97),(-4.4,4.64),(-3.7,4.36),(-2.5,4.12),(-1.0,3.98),(.5,3.93),(1.6,3.99),(3.2,4.27),(XB,4.68)]; GT=[(GP[min(i+1,9)][1]-GP[max(i-1,0)][1])/(GP[min(i+1,9)][0]-GP[max(i-1,0)][0]) for i in range(10)]
def gun(x):
    i=max(0,min(8,sum(x>g[0] for g in GP)-1)); (a,p),(c,q)=GP[i],GP[i+1]; h=c-a; t=(x-a)/h; return p*(1+2*t)*(1-t)**2+GT[i]*h*t*(1-t)**2+q*t*t*(3-2*t)+GT[i+1]*h*t*t*(t-1)
MID=[(.10,1.60),(.6,2.02),(1.3,2.32),(2.0,2.36),(2.8,2.18),(3.6,1.98),(5.3,1.90)]; STN=[(.10,1.62),(.7,1.98),(1.25,2.08),(1.8,2.02),(2.3,1.80),(2.60,1.50),(ZW,1.60),(3.4,1.46),(4.4,1.29),(5.3,1.14)]
def hw(x,z):
    m,s=lerpt(z,MID),lerpt(z,STN); t=sm(XS,-1.4,x); w=s+(m-s)*t
    if x>1.6: u=min(1,(x-1.6)/(XB-1.6)); w*=max(0,1-u**2.7)**.52*(1-.10*u*(1-min(z,4)/4))
    return w
def pt(x,v,sd,o=0):
    z=.10+(gun(x)-.10)*v; w=hw(x,z); rk=sm(2.5,XB,x)*(.10+.62*min(1,z/4.0)**1.3-.45*(1-min(1,z/1.0)))
    e=.02; n=V((-(hw(min(XB,x+e),z)-hw(x-e,z))/(min(XB,x+e)-x+e),1,-(hw(x,z+e)-hw(x,z-e))/(2*e)*1)); n.normalize(); 
    p=V((x+rk,w,z))+n*o; return V((p.x,p.y*sd,p.z))
xs=list(np.linspace(XS,1.6,22))+[1.6+(XB-1.6)*(1-(1-t)**1.9) for t in np.linspace(0,1,19)[1:]]
NS=17
WT=lambda x: 3.05+(.30*((x+.2)/5.15)**2 if x<-.2 else .80*((x+.2)/5.55)**2.1)
def pz(x,z,sd,o=0):
    w=hw(x,z); rk=sm(2.5,XB,x)*(.10+.62*min(1,z/4.0)**1.3-.45*(1-min(1,z/1.0))); e=.02; x1=min(XB,x+e); n=V((-(hw(x1,z)-hw(x-e,z))/(x1-x+e),1,-(hw(x,z+e)-hw(x,z-e))/(2*e))); n.normalize(); p=V((x+rk,w,z))+n*o; return V((p.x,p.y*sd,p.z))
def solve(X,z): # station whose raked point lies at X
    x=X
    for _ in range(12): x=min(XB,x+(X-pz(x,z,1).x)*.7)
    return x
for sd in(-1,1):
    for i in range(NS):
        v0,v1=i/NS,(i+1)/NS; k=0; zz=lambda x,v:.10+2.98*v+(WT(x)-3.05)*v**1.7
        while k<len(xs)-1:
            n=min(len(xs)-1-k,random.choice((5,6,7,8,9,11))) if k else random.randint(3,9); L=xs[k+n]-xs[k]; r=random.randrange(10); o=rr(0,.016); u0=rr(.02,max(.03,4.95-L)) if L<4.9 else 0; us=min(1,4.95/L); kk=rr(.86,1.12); g=rr(-.035,.035); aft=1-sm(-5.2,-2.2,xs[k]); bow=sm(3.9,4.9,xs[k]); lowk=1-sm(0,.35,v0)
            if rr(0,1)<.06: kk*=.70
            c_=V((1.0+g,.985,.96-g))*kk; c_=V((c_.x*(1-.30*aft)*(1-.34*bow),c_.y*(1-.35*aft)*(1-.47*bow),c_.z*(1-.37*aft)*(1-.52*bow)))*(1-.14*lowk); b.tint=tuple(c_); flipu=random.random()<.5
            dz=rr(-.05,.02) if i==0 else 0; G=[];UV=[]; AL=[0]
            for q in range(k,k+n): AL.append(AL[-1]+(pz(xs[q+1],zz(xs[q+1],v0),sd)-pz(xs[q],zz(xs[q],v0),sd)).length)
            L=AL[-1]; us=min(1,4.95/L); u0=rr(.02,max(.03,4.95-L)) if L<4.9 else 0
            for q in range(k,k+n+1):
                x=xs[q]; z0,z1=zz(x,v0)+dz,zz(x,v1); G.append([pz(x,z0,sd,o+.016),pz(x,z1-.002,sd,o+.002)]); u=us*(AL[q-k] if not flipu else L-AL[q-k]); UV.append([plk(r,u0+u,1),plk(r,u0+u,0)])
            b.grid('contim',G,UV,flip=sd<0,smooth=True); b.tint=(.05,.035,.025); b.grid('dark',[[g_[0],g_[0]-(g_[0]-pz(xs[k+j],zz(xs[k+j],v0)+dz,sd,-.02))*1.0] for j,g_ in enumerate(G)],flip=sd>0,smooth=False)
            a_=pz(xs[k],zz(xs[k],v0),sd,o+.0175); d_=pz(xs[k],zz(xs[k],v1),sd,o+.005); t_=(pz(xs[k]+.1,zz(xs[k],v0),sd)-pz(xs[k],zz(xs[k],v0),sd)).normalized()*.008; b.add('dark',[a_,a_+t_,d_+t_,d_],[(0,1,2,3),(3,2,1,0)],smooth=False); k+=n
    # the blue-black plywood band: sheets with straight lower edges that step where two meet, the painted vine along the top
    BX=[XS,-3.3,-1.45,.35,2.1,3.75,4.9,XB]; VX0,VX1=-1.05,3.92
    for q_,(xa,xb) in enumerate(zip(BX,BX[1:])):
        X=sorted({xa,xb,*[x for x in xs if xa+.05<x<xb-.05],*[v for v in(VX0,VX1) if xa<v<xb]}); d=(.02,.10,.03,.0,.07,.02,.02)[q_]; za,zb=WT(xa)-d,WT(xb)-d; ob=.030+.006*(q_%2); kk=rr(.82,1.12); lo=lambda x: za+(zb-za)*(x-xa)/(xb-xa); hi=lambda x: gun(x)-.005
        vine=lambda a,c: a>=VX0-1e-6 and c<=VX1+1e-6
        for a,c in zip(X,X[1:]):
            b.tint=(kk*.76,kk*.76,kk*.79)
            def part(f0,f1,uvf,m=1): b.grid('contim',[[pz(x,f0(x)+(f1(x)-f0(x))*t,sd,ob) for t in np.linspace(0,1,m+1)] for x in(a,c)],[[uvf(x,t) for t in np.linspace(0,1,m+1)] for x in(a,c)],flip=sd<0,smooth=True)
            top=(lambda x: hi(x)-.44) if vine(a,c) else hi; f=lambda x:(x-xa)/(xb-xa)*480+14+512*(q_%2)
            hgt=max(top(a)-lo(a),top(c)-lo(c)); part(lo,top,lambda x,t:tu(f(x),1018-214*min(1,t*hgt/.9) if hgt<.95 else 1018-214*abs(1-2*abs(t-.5))*1.0 if False else 1018-214*(t if hgt<1.3 else t)),2)
            if vine(a,c): part(top,hi,lambda x,t:tu(8+2030*(x-VX0)/(VX1-VX0),797-154*t))
            b.tint=(.03,.03,.035); b.grid('dark',[[pz(x,lo(x),sd,ob),pz(x,lo(x),sd,-.01)] for x in(a,c)],flip=sd>0,smooth=False)
        x=xa+.004
        if q_: b.add('dark',[pz(x,lo(x),sd,ob+.007),pz(x+.012,lo(x),sd,ob+.007),pz(x+.012,hi(x),sd,ob+.007),pz(x,hi(x),sd,ob+.007)],[(0,1,2,3),(3,2,1,0)],smooth=False)
    # tarred upright boards below the rail (photos 01 and 05)
    X=[2.30]+[x for x in xs if 2.4<x<4.98]+[5.02]; z0=lambda x:1.98+.10*sm(2.3,5,x); z1=lambda x:2.40+.33*sm(2.3,5,x); b.tint=(1,1,1); tl=lambda x:(x-X[0])/(X[-1]-X[0]); b.grid('contim',[[pz(x,z0(x),sd,.056),pz(x,z1(x),sd,.050)] for x in X],[[tu(1346+698*tl(x),957),tu(1346+698*tl(x),882)] for x in X],flip=sd<0)
    for f in(z0,z1): b.tint=(.10,.08,.07); b.grid('dark',[[pz(x,f(x),sd,.055),pz(x,f(x),sd,-.01)] for x in X],flip=(sd>0)==(f is z0),smooth=False)
    b.grid('dark',[[pz(X[0],z0(X[0])+t*(z1(X[0])-z0(X[0])),sd,o_) for o_ in(.055,-.01)] for t in(0,1)],flip=sd<0,smooth=False); b.grid('dark',[[pz(X[0],z0(X[0])+t*(z1(X[0])-z0(X[0])),sd,o_) for o_ in(.055,-.01)] for t in(0,1)],flip=sd>0,smooth=False)
    # inside of the bulwark and cap rail
    b.tint=(.34,.30,.26); b.grid('conwd',[[pt(x,.70,sd,-.05),pt(x,1,sd,-.05)] for x in xs],[[(x*.45,0),(x*.45,.5)] for x in xs],flip=sd>0,smooth=True)
    b.tint=(.16,.075,.065); G=[]
    for x in xs: p=pt(x,1,sd,0); n_=(pt(x,1,sd,.1)-p); n_.z=0; n_.normalize(); G.append([p+n_*.075-Z_*.012,p+n_*.08+Z_*.022,p+n_*.06+Z_*.04,p-n_*.07+Z_*.04,p-n_*.085+Z_*.02,p-n_*.08-Z_*.012])
    b.grid('conpt',G,[[(x*.5,j*.05) for j in range(6)] for x in xs],close_v=True,flip=sd<0,smooth=False)
    # gun ports aft with lids
    for x in(-3.05,-3.95):
        c=pt(x,.735,sd,.03); t=(pt(x+.05,.735,sd)-pt(x-.05,.735,sd)).normalized(); u=(pt(x,.78,sd)-pt(x,.69,sd)).normalized(); n=t.cross(u); R=Matrix((t,n,u)).transposed(); b.tint=(.66,.60,.50); b.box('conpt',c,(.46,.06,.38),R); b.tint=(.30,.27,.24); b.box('conpt',c+(n if n.y*sd>0 else -n)*.012,(.34,.05,.27),R); b.tint=(1,1,1); b.box('dark',c+n*sd*-.0+(n if n.y*sd>0 else -n)*.03,(.30,.02,.22),R,.004); m_=(n if n.y*sd>0 else -n); m_=(m_+V((0,0,-.10))).normalized(); b.tint=(.42,.39,.36); b.lathe('steel',c+m_*.02,m_,[(-.02,.085),(.20,.085),(.21,.105),(.29,.105),(.295,.066),(.06,.06),(.05,0)],16); b.tint=(1,1,1)
# stern, after photos 18 and 02: lower face with a cut-out for the door, upper face stepping out over it at the waist
XU=XS-.26; b.tint=(1,1,1); zs=sorted({*np.linspace(.10,ZW,19),*np.linspace(ZW,5.30,19)}); DY0,DY1,DZ0,DZ1=-.44,.44,.62,2.0
for i in range(len(zs)-1):
    z0,z1=zs[i],zs[i+1]; up=z0>=ZW-1e-6; xf=XU if up else XS; w0,w1=hw(XS,z0+.001)+.012,hw(XS,z1-.001)+.012; e=max(w0,w1); a=-e; ed=lambda y,w_:max(-w_,min(w_,y))
    while a<e-.02:
        c=min(e,a+rr(1.1,2.6)); k=rr(.62,1.10); g=rr(0,.09); lowk=1-sm(.1,1.5,z0); col=(.66,.58,.53); b.tint=tuple(q*k+g*.5+lowk*q2 for q,q2 in zip(col,(.10,.11,.11))); rw=random.randrange(10); uo=rr(0,2.2); o=rr(0,.014); x=xf-.02-o
        P_=[(a,c)]
        if not up and z1>.10 and z0<DZ1-.02: P_=[(a,min(c,DY0)),(max(a,DY1),c)] # door and the open gap under it
        for a_,c_ in P_:
            if c_-a_<.02: continue
            b.add('contim',[(x,ed(a_+.004,w0),z0+.004),(x,ed(c_-.004,w0),z0+.004),(x+.008,ed(c_-.004,w1),z1-.002),(x+.008,ed(a_+.004,w1),z1-.002)],[(3,2,1,0)],[plk(rw,uo+a_-a,1),plk(rw,uo+c_-a,1),plk(rw,uo+c_-a,0),plk(rw,uo+a_-a,0)],smooth=False)
        a=c
b.tint=(.05,.035,.03)
for lo,hi,xf in((.10,ZW,XS+.005),(ZW,5.30,XU+.005)): # dark sheet behind the planks, leaving the doorway open
    q=[z for z in zs if lo-1e-6<=z<=hi+1e-6]
    for z0,z1 in zip(q,q[1:]):
        for y0_,y1_ in (((-9,DY0),(DY1,9)) if xf>XU+.1 and z0<DZ1-.02 else ((-9,9),)): b.add('dark',[(xf,max(-hw(XS,z0),y0_),z0),(xf,min(hw(XS,z0),y1_),z0),(xf,min(hw(XS,z1),y1_),z1),(xf,max(-hw(XS,z1),y0_),z1)],[(3,2,1,0)],smooth=False)
for s in(-1,1): # cheeks and underside of the overhang
    q=[z for z in zs if z>=ZW-1e-6]
    for z0,z1 in zip(q,q[1:]):
        k=rr(.6,1.1); band=z0>3.33; b.tint=(.8*k,.8*k,.83*k) if band else (.72*k,.64*k,.58*k); rw=random.randrange(10); v=[(XU-.015,s*(hw(XS,z0)+.012),z0+.003),(XS+.02,s*(hw(XS,z0)+.012),z0+.003),(XS+.02,s*(hw(XS,z1)+.012),z1),(XU-.015,s*(hw(XS,z1)+.012),z1)]; b.add('contim',v,[(3,2,1,0) if s>0 else (0,1,2,3)],[tu(500+(p[0]-XS)*256,1018-214*(p[2]-3.3)/2.0) if band else plk(rw,1+p[0]-XU,0 if p[2]>z0+.05 else 1) for p in v],smooth=False)
wz=hw(XS,ZW)+.012; b.tint=(.10,.07,.05); b.add('conwd',[(XU-.015,-wz,ZW),(XU-.015,wz,ZW),(XS+.05,wz,ZW),(XS+.05,-wz,ZW)],[(0,3,2,1)],smooth=False)
w0=hw(XS,5.3)+.012; b.tint=(.16,.11,.08); b.box('conwd',((XU+XS)/2,0,5.31),(.34,2*w0+.02,.05),bev=.01)
# doorway: dark inside, left leaf shut, right leaf ajar, plank step under it
b.tint=(.02,.016,.013); b.box('dark',(XS+.62,0,1.31),(.03,1.0,1.5),bev=.002); 
for y in(DY0-.01,DY1+.01): b.box('dark',(XS+.31,y,1.05),(.62,.02,1.95),bev=.002)
b.box('dark',(XS+.31,0,2.03),(.62,.92,.03),bev=.002); b.box('dark',(XS+.31,0,.60),(.62,.92,.03),bev=.002)
def leaf(hy,dirn,ang): # hinge at y=hy, leaf runs in y direction dirn, swung open by ang about the hinge
    R=Matrix.Rotation(ang,3,'Z'); W_=.425
    def at(a,z,o): return V((XS-.03,hy,z))+R@V((-o,dirn*a,0))
    for i in range(3): k=rr(.7,1.15); b.tint=(.30*k,.19*k,.125*k); b.box('conwd',at((i+.5)*W_/3,1.31,0),(.035,W_/3-.006,1.34),R,.004)
    b.tint=(.24,.15,.10)
    for z in(.76,1.31,1.86): b.box('conwd',at(W_/2,z,.026),(.02,W_-.02,.10),R,.004)
    b.tint=IRON
    for z in(.86,1.76): b.box('steel',at(.13,z,.040),(.012,.25,.035),R,.003)
b.tint=(.20,.13,.09); b.box('conwd',(XS-.03,0,2.03),(.05,.96,.11),bev=.006); leaf(DY1,-1,0); leaf(DY0,1,-1.05)
b.tint=(.34,.26,.19)
for i in range(2): b.box('conwd',(XS-.10-.17*i,.03,.55),(.15,.98,.045),bev=.006)
for y in(-.38,.42): b.box('conwd',(XS-.08,y,.47),(.34,.05,.10),bev=.006)
b.tint=(.40,.32,.24); b.box('conwd',(XS-.02,0,.60),(.08,.94,.05),bev=.006)
# carved name board: weathered silver-grey frame, dark field, LA CONTESSA
NX=XU-.05; NZ=3.42; SIL=(.36,.335,.30); b.tint=(.10,.075,.06); b.box('conwd',(NX,0,NZ),(.05,1.42,.46),bev=.01); b.tint=SIL
for z in(-.17,.17): b.box('conpt',(NX-.03,0,NZ+z),(.03,1.36,.022),bev=.006)
Y_=V((0,1,0))
for z,s_ in((.245,1),(-.245,-1)):
    for i in range(9): y=-.60+i*.15; h_=.055+.030*math.cos((i-4)/4*pi/2); scroll(b,V((NX-.03,y,NZ+z*(.93+.0*i))),Y_*(1 if i%2 else -1),Z_*s_,h_,'conpt',.013,1.4)
    b.tube('conpt',[V((NX-.02,-.70+1.40*t,NZ+z*1.0+s_*.055*math.sin(pi*t))) for t in np.linspace(0,1,13)],.018,6)
for s_ in(-1,1): scroll(b,V((NX-.03,s_*.735,NZ+.10)),Y_*s_,Z_,.10,'conpt',.018,1.5); scroll(b,V((NX-.03,s_*.735,NZ-.10)),Y_*s_,-Z_,.10,'conpt',.018,1.5); b.tint=(.36,.19,.15); b.tube('conpt',[(NX-.03,s_*.71,NZ+.27),(NX-.04,s_*.78,NZ),(NX-.03,s_*.71,NZ-.27)],.022,6); b.tint=SIL
v_,p_=text('LA CONTESSA',.215,.012); b.tint=(.40,.37,.32); b.add('conpt',[(NX-.028-q[2],-q[0]*.93,NZ+q[1]) for q in v_],p_,smooth=False)
# boom over the name board, its ropes run down to the lower stern
BT=V((XU-.95,-.12,4.62)); BB=V((XU,.12,4.02)); b.tint=(.34,.26,.20); b.tube('conwd',[BB,BT],[.055,.040],9); b.tint=(.46,.42,.36); b.lathe('cloth',BT,(BT-BB),[(-.10,.05),(-.08,.062),(.02,.06),(.04,.03)],9)
b.tint=(1,1,1); STERN_ROPES=[(BT,V((XS-.10,1.28,1.12))),(BT,V((XS-.06,-.92,1.55)))]
# decks
def deck(x0,x1,z,o=.10):
    n=28; X=np.linspace(x0,x1,9); m=max(hw(x,z) for x in X)
    for i in range(n):
        y0,y1=-m+2*m*i/n,-m+2*m*(i+1)/n; k=rr(.7,1.1); b.tint=(.40*k,.345*k,.29*k); u=rr(0,3)
        for a,c in zip(X,X[1:]):
            wa,wc=hw(a,z)-o*0,hw(c,z)-o*0; cl=lambda y,w_:max(-w_,min(w_,y)); q=[(a,cl(y0+.004,wa),z),(c,cl(y0+.004,wc),z),(c,cl(y1-.004,wc),z),(a,cl(y1-.004,wa),z)]
            if abs(q[0][1]-q[3][1])+abs(q[1][1]-q[2][1])>.01: b.add('conwd',q,[(0,1,2,3)],[(a*.45+u,i*.14),(c*.45+u,i*.14),(c*.45+u,i*.14+.12),(a*.45+u,i*.14+.12)],smooth=False)
deck(-3.4,2.3,3.30); deck(2.3,5.2,3.95); deck(XS,-3.4,4.25); b.tint=(.30,.20,.14); b.box('conwd',(2.3,0,3.62),(.06,3.7,.68)); b.box('conwd',(-3.4,0,3.76),(.06,3.0,.98)); 
for i in range(4): b.box('conwd',(-3.2+i*.18,.9,4.05-i*.2),(.22,.7,.04)); b.box('conwd',(2.15-i*.18,-.9,3.75-i*.16),(.22,.7,.04))
b.tint=(.32,.22,.15); b.box('conwd',(-.2,0,3.48),(1.5,1.2,.34),bev=.02); 
for i in range(6): b.box('conwd',(-.8+i*.24,0,3.66),(.06,1.1,.03))
# balustrades
def balus(P,h=.58,step=.52):
    P=[V(p) for p in P]; b.tint=(.20,.060,.052); G=[]
    for i,p in enumerate(P): t=P[min(i+1,len(P)-1)]-P[max(i-1,0)]; t.z=0; t.normalize(); n=V((-t.y,t.x,0)); q=p+Z_*h; G.append([q+n*.065-Z_*.02,q+n*.065+Z_*.02,q+n*.05+Z_*.032,q-n*.05+Z_*.032,q-n*.065+Z_*.02,q-n*.065-Z_*.02])
    b.grid('conpt',G,[[(i*.3,j*.05) for j in range(6)] for i in range(len(P))],close_v=True,smooth=False); b.grid('conpt',G,[[(i*.3,j*.05) for j in range(6)] for i in range(len(P))],close_v=True,flip=True,smooth=False)
    LL=[0]
    for p,q in zip(P,P[1:]): LL.append(LL[-1]+(q-p).length)
    n=max(1,round(LL[-1]/step))
    for i in range(n+1):
        l=LL[-1]*i/n; j=max(0,min(len(P)-2,int(np.searchsorted(LL,l,side='right'))-1)); c=P[j].lerp(P[j+1],(l-LL[j])/(LL[j+1]-LL[j])); k=rr(.8,1.25); b.tint=(.085*k,.10*k,.125*k); e=.045
        b.box('conpt',c+Z_*.06,(2*e,2*e,.13),bev=.008); b.box('conpt',c+Z_*(h-.07),(2*e,2*e,.11),bev=.008)
        b.lathe('conpt',c,(0,0,1),[(.12,.040),(.14,.046),(.155,.030),(.20,.047),(.255,.052),(.31,.040),(.40,.024),(.425,.030),(.44,.042),(h-.12,.034)],12)
    b.tint=(1,1,1)
fc=[pt(x,1,1,-.05)+Z_*.03 for x in np.linspace(2.35,5.25,9)]; balus(fc+[V((p.x,-p.y,p.z)) for p in fc[::-1]]); balus([V((2.35,-1.8,4.28)),V((2.35,1.8,4.28))])
for sd in(-1,1): balus([pt(x,1,sd,-.04)+Z_*.03 for x in np.linspace(-3.6,-1.0,7)],.50,.55)
# ---------- masts, yards, sails, rigging
IR2=(.10,.09,.085)
def rope(p,q,r=.012,sag=0):
    p,q=V(p),V(q); b.tint=ROPE; b.tube('cloth',[p.lerp(q,t)-Z_*sag*4*t*(1-t) for t in (np.linspace(0,1,7) if sag else (0,1))],r,4,cap=False)
for p,q in STERN_ROPES: rope(p,q,.014); b.tint=IR2; b.lathe('steel',q,(-1,0,0),[(-.06,.03),(.0,.05),(.03,.05),(.04,0)],8)
def yard(x,z,L,r=.075,yaw=0):
    d=V((math.sin(yaw),math.cos(yaw),0)); c=V((x+.22,0,z)); b.tint=(.36,.30,.25); b.tube('conwd',[c-d*L,c-d*L*.5,c,c+d*L*.5,c+d*L],[r*.55,r*.9,r,r*.9,r*.55],8)
    b.tint=ROPE; b.torus('cloth',c-V((.1,0,0)),(0,0,1),.17,.02,14,5); 
    for i in range(11): b.torus('cloth',c+d*L*(i-5)/5.4,d,r*.95,.013,8,4)
    return c,d
def sail(x,zt,zb,L0,L1,q,yaw,belly=.42):
    c,d=yard(x,zt,L0+.18,yaw=yaw); f=V((d.y,-d.x,0)); nu,nv=22,18; P=[];UV=[]; j,i_=divmod(q,2)
    for i in range(nu+1):
        u=i/nu; r=[];t=[]
        for k in range(nv+1):
            v=k/nv; L=L0+(L1-L0)*v; bl=belly*math.sin(pi*min(1,v*.92+.04))*(1-(2*u-1)**2*.75)+.05*math.sin(u*17+v*5)*v; r.append(c+d*(2*u-1)*L+f*(.04+bl)+Z_*(-(zt-zb)*v-.07)); t.append(((u*.984+.008+i_)/2,1-(v*.984+.008+j)/2))
        P.append(r);UV.append(t)
    b.tint=(1,1,1); b.grid('sail',P,UV); 
    for s in(0,-1): rope(P[s][-1],V((x,(1.9 if s else -1.9),4.0 if x>1 else 4.1)),.012,.05)
    for s in(-1,1): rope(c+d*L0*s,V((x,0,zt+1.2)),.011)
FM,MM=2.75,-1.55
def mast(x,z0,H,top): 
    b.tint=(.42,.34,.28); b.tube('conwd',[(x,0,z0),(x-.02,0,z0+3),(x-.05,0,H)],[.19,.165,.12],14); b.tint=(.60,.55,.46); b.tube('conwd',[(x-.05,0,H-.5),(x-.08,0,top)],[.055,.025],8)
    for z in np.arange(z0+.6,H,.95): b.tint=ROPE if int(z*3)%2 else IRON; b.torus('cloth',(x-.02,0,z),(0,0,1),.17,.03,14,6)
    b.tint=(.45,.33,.2); b.lathe('conwd',(x-.08,0,top),(0,0,1),[(-.02,.02),(.0,.06),(.05,.06),(.08,0)],10)
mast(FM,3.9,10.3,13.6); mast(MM,3.3,11.9,15.6)
sail(FM,7.0,4.95,1.95,1.80,0,.12); sail(FM,10.0,7.5,1.05,1.55,1,.12,.34); sail(MM,7.75,5.1,2.25,2.05,2,.08); sail(MM,11.3,9.35,1.15,1.45,3,.08,.30); yard(MM,13.7,.62,.045); yard(FM,12.0,.55,.04)
# crow's nest barrel and the fore platform
def barrel(x,z,r0,r1,h):
    for i in range(20):
        a0,a1=2*pi*i/20+.012,2*pi*(i+1)/20-.012; k=rr(.7,1.1); b.tint=(.46*k,.37*k,.29*k); q=[(math.cos(a)*r,math.sin(a)*r) for r in(r0,r1) for a in(a0,a1)]; v=[V((x+q[0][0],q[0][1],z)),V((x+q[1][0],q[1][1],z)),V((x+q[3][0],q[3][1],z+h)),V((x+q[2][0],q[2][1],z+h))]
        b.add('conwd',v,[(0,1,2,3),(3,2,1,0)],[(i*.13,0),(i*.13+.12,0),(i*.13+.12,h*.6),(i*.13,h*.6)],smooth=False)
    b.tint=IRON
    for t in(.12,.85): b.torus('steel',(x,0,z+h*t),(0,0,1),r0+(r1-r0)*t+.012,.02,26,5)
    b.tint=(.4,.28,.18); b.lathe('conwd',(x,0,z),(0,0,1),[(-.03,0),(-.03,r0),(.02,r0),(.02,0)],20)
barrel(MM-.02,8.35,.50,.66,.72); b.tint=(.45,.32,.21); b.lathe('conwd',(FM-.02,0,7.25),(0,0,1),[(-.05,.1),(-.05,.62),(.0,.66),(.0,.1)],22); b.tint=IRON
for i in range(8): t=i*pi/4; b.tube('steel',[(FM-.02+.6*math.cos(t),.6*math.sin(t),7.2),(FM-.02+.15*math.cos(t),.15*math.sin(t),6.75)],.018,5); t=i*pi/4; b.tube('steel',[(MM-.02+.48*math.cos(t),.48*math.sin(t),8.33),(MM-.02+.16*math.cos(t),.16*math.sin(t),7.85)],.018,5)
# shrouds with ratlines
for x,zt in((FM,7.2),(MM,8.3)):
    for s in(-1,1):
        F=[pt(x+dx,.99,s,.08) for dx in(-.75,-.30,.15,.55)]; T_=V((x-.02,s*.14,zt)); 
        for f in F: rope(f,T_,.014); b.tint=IRON; b.lathe('conwd',f+Z_*.04,(0,0,1),[(0,.0),(.0,.05),(.09,.05),(.09,0)],8)
        for k in range(1,14): t=k/15; b.tint=ROPE; b.tube('cloth',[f.lerp(T_,t) for f in F],.008,3,cap=False)
        rope(pt(x-1.1,.99,s,.05),(x-.06,0,zt+3.0),.011); rope(T_+V((0,s*.45,.05)),(x-.06,0,zt+2.9),.010)
tip=V((8.95,0,5.35)); rope(tip,(FM,0,7.2),.014); rope(tip,(FM-.05,0,10.2),.013); rope((FM-.05,0,10.2),(MM-.03,0,8.9),.012,.1); rope((FM-.05,0,10.1),(MM-.05,0,11.8),.011,.05); rope((MM-.05,0,11.8),(XU,.9,5.3),.012); rope((MM-.05,0,11.8),(XU,-.9,5.3),.012); rope((MM,0,8.2),BT,.013)
# flags
for x,z,s in((FM-.08,13.45,.9),(MM-.08,15.45,1.15)):
    for q,(c,v0,v1) in enumerate((((.05,.06,.10),0,.42),((.42,.05,.05),.42,.58),((.05,.06,.10),.58,1))):
        b.tint=c; b.grid('cloth',[[V((x-.02-u*1.5*s,.16*math.sin(u*6+v)*u,z-(v*.62*(1-.45*u)+.22*u+.55*u*u)*s-.12*s*abs(v-.5)*0)) for v in np.linspace(v0,v1,3)] for u in np.linspace(0,1,14)])
# ---------- bowsprit, beakhead, figurehead
b.tint=(.52,.43,.34); b.tube('conwd',[(3.6,0,4.32),(6,0,4.78),tip],[.17,.15,.085],12); b.tint=ROPE
for t in(.1,.35,.6,.9): c=V((3.6,0,4.32)).lerp(tip,.3+.65*t); [b.torus('cloth',c+V((k*.035,0,k*.007)),(1,0,.2),.14-.05*t,.02,12,5) for k in range(4)]
def chain(p,q,r=.03,lk=None): # links turned by a quarter each
    p,q=V(p),V(q); L=(q-p).length; lk=lk or r*3.2; n=max(1,round(L/lk)); u=(q-p)/L; a=u.orthogonal().normalized(); c=u.cross(a); b.tint=(.20,.15,.125)
    for i in range(n):
        m=p+u*((i+.5)*L/n); w=a if i%2 else c; b.tube('steel',[m+u*(lk*.62*math.cos(t))+w*(r*.62*math.sin(t)) for t in np.linspace(0,2*pi,9)[:-1]],r*.20,4,closed=True)
# red beak timber: from under her feet back along the hull, a dark stem below, the carved panel above
RT=[(7.02,2.86),(6.62,2.54),(6.15,2.27),(5.70,2.08),(5.2,1.95),(4.72,1.84)]; RT=[tuple(p) for p in cat(RT,4)]
def beak_y(X,z): # half width of the beak at X, flowing into the hull side
    t=max(0,min(1,(7.02-X)/1.35)); y=.075+.30*t**1.3
    if X<6.05: x=solve(X,z); y=max(y,(pz(x,z,1,.07).y if x<XB-1e-3 else 0))
    return y
for s in(-1,1):
    G=[];UV=[];l=0
    for i,(x,z) in enumerate(RT):
        h=.20+.10*min(1,i/8); y=beak_y(x,z); l+=0 if i==0 else math.hypot(x-RT[i-1][0],z-RT[i-1][1]); G.append([V((x,s*(y-.07),z)),V((x,s*(y+.03),z)),V((x,s*(y+.045),z-.03)),V((x,s*(y+.03),z-h)),V((x,s*(y-.07),z-h))]); UV.append([tu(1346+l*240,y_) for y_ in(1020,962,966,1018,1022)])
    b.tint=(.44,.34,.35); b.grid('contim',G,UV,flip=s>0,smooth=False); b.grid('contim',G[-1:]+[[g+V((-.012,0,0)) for g in G[-1]]],None,flip=s>0,smooth=False); x,z=RT[-1]; y=beak_y(x,z); b.tint=(.30,.16,.14); b.box('conpt',(x-.01,s*(y-.01),z-.13),(.10,.11,.40),bev=.01)
    # carved panel between the timber and the rail
    G=[];UV=[]; N=12
    for i in range(N+1):
        t=i/N; x=6.86-1.16*t; z0=float(np.interp(x,[p[0] for p in RT[::-1]],[p[1] for p in RT[::-1]]))-.02; z1=3.40-.52*math.sin(pi*min(1,t*1.05)*.62)**1.2+.14*t*t; y0,y1=beak_y(x,z0),beak_y(x,z1)*(.92 if x>6.05 else 1); G.append([V((x,s*(y0+(y1-y0)*k),z0+(z1-z0)*k)) for k in(0,.5,1)]); UV.append([tu(1028+312*(1-t),1020-216*k) for k in(0,.5,1)])
    b.tint=(.76,.76,.76); b.grid('contim',G,UV,flip=s>0,smooth=True); b.grid('contim',G,UV,flip=s<0,smooth=True); b.tint=(.11,.12,.14); b.tube('conpt',[g[2] for g in G],.03,6)
b.tint=(.10,.085,.08); b.grid('conwd',[[V((x,s_*max(0,beak_y(x,z)-.03),z-.03)) for s_ in(-1,1)] for x,z in RT if x>5.5],flip=True,smooth=False); b.grid('conwd',[[V((x,s_*max(0,beak_y(x,z)-.03),z-.24)) for s_ in(-1,1)] for x,z in RT if x>5.5],smooth=False)
b.tint=(.095,.105,.125); ST=[(pz(XB,z,1).x,z) for z in np.linspace(.06,1.95,9)]; b.grid('conpt',[[V((x-.10,-.13,z)),V((x+.16,-.10,z)),V((x+.16,.10,z)),V((x-.10,.13,z))] for x,z in ST],[[(z,j*.1) for j in range(4)] for x,z in ST],smooth=False)
b.grid('conpt',[[V((x-.10,-.13,z)),V((x+.16,-.10,z)),V((x+.16,.10,z)),V((x-.10,.13,z))] for x,z in ST],[[(z,j*.1) for j in range(4)] for x,z in ST],flip=True,smooth=False)
b.tint=PALE
for s in(-1,1): scroll(b,V((ST[6][0]+.02,s*.145,1.52)),V((1,0,0)),Z_,.10,'conpt',.012,1.5,s)
# dull gold rail: a wide sawn board, high and hooked behind her shoulder, low across the bow, up again to the forecastle (photos 01, 05, 19)
for s in(-1,1):
    C=[(7.10,.33,4.60),(6.98,.34,4.60),(6.86,.36,4.42),(6.74,.40,4.05),(6.50,.52,3.62),(6.05,.85,3.26),(5.45,1.22,3.06),(4.90,1.6,3.05),(4.42,1.9,3.28),(4.14,2.0,3.70),(4.05,2.05,4.15),(4.02,2.05,4.58),(3.96,2.05,4.76),(3.84,2.05,4.80)]
    P=[]
    for c in cat(C,5):
        x,y,z=c; st_=solve(x,min(z,gun(3.9))); y=max(y,pz(st_,min(z,4.6),1,.10).y) if st_<XB-1e-3 else y; P.append(V((x,y,z)))
    for _ in range(4): P=[P[0]]+[V((p.x,(a.y+p.y*2+c.y)/4,p.z)) for a,p,c in zip(P,P[1:],P[2:])]+[P[-1]]
    n=len(P); L=[0]
    for p,q in zip(P,P[1:]): L.append(L[-1]+(q-p).length)
    G=[];UV=[]
    for i,p in enumerate(P):
        t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized(); f=i/(n-1); o=V((.45,.89,0)).lerp(V((.80,.60,0)),sm(.15,.5,f)).lerp(V((.22,.97,0)),sm(.5,.85,f)).normalized(); u=o.cross(t); u=(u-o*u.dot(o)).normalized(); e=min(L[i],L[-1]-L[i]); h=(.105+.045*math.sin(pi*f))*min(1,(.30+.70*sm(0,.16,e))); w=.035
        q=[p+u*h-o*w,p+u*h+o*w,p+u*h*.66+o*(w+.006),p-u*h*.66+o*(w+.006),p-u*h+o*w,p-u*h-o*w]; G.append([V((v.x,v.y*s,v.z)) for v in q]); uu=1348+(L[i]*190)%0x7fffffff; uu=1348+abs(((L[i]*190)+690)%1380-690); UV.append([tu(uu,y_) for y_ in(802,805,818,861,875,878)])
    b.tint=(.92,.90,.86); b.grid('contim',G,UV,flip=s<0,smooth=False); b.tint=(.42,.34,.24); b.grid('contim',[[g[0],g[5]] for g in G],[[(q[0][0],q[2][1]),(q[0][0],q[3][1])] for q in UV],flip=s>0,smooth=False)
    for k in(0,-1): b.tint=(.8,.78,.7); b.add('contim',G[k],[tuple(range(6)),tuple(range(5,-1,-1))],[UV[k][2]]*6,smooth=False)
    for i in(int(n*.33),int(n*.48)): p=V((P[i].x,P[i].y*s,P[i].z)); b.tint=(.16,.13,.12); b.tube('conwd',[p-Z_*.02,V((p.x-.28,p.y*.72,p.z-.10))],.04,6)
# ---------- figurehead, modelled as soft solids: seated, leaning out, one arm holding the lantern out on a chain
from skimage.measure import marching_cubes
HAND=V((7.66,-.27,4.50))
def sdf_mesh(f,lo,hi,h,tris,m,colf,smooth_=2):
    X=[np.arange(a,c,h,dtype=np.float32) for a,c in zip(lo,hi)]; P=np.stack(np.meshgrid(*X,indexing='ij'),-1); D=f(P); v,t,_,_=marching_cubes(D,0,spacing=(h,)*3); v+=np.array(lo); me=bpy.data.meshes.new('q'); me.from_pydata(v.tolist(),[],t[:,::-1].tolist()); o=bpy.data.objects.new('q',me); sc.collection.objects.link(o)
    d=o.modifiers.new('s','SMOOTH'); d.iterations=smooth_; d.factor=.5; d=o.modifiers.new('d','DECIMATE'); d.ratio=min(1,tris/len(t)); bpy.context.view_layer.update(); e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); V_=np.array([q.co for q in e.vertices]); F=np.array([tuple(q.vertices) for q in e.polygons]); bpy.data.objects.remove(o)
    c=V_[F]; vol=(c[:,0]*np.cross(c[:,1],c[:,2])).sum(); F=F if vol>0 else F[:,::-1]; col=colf(V_); k0=len(b.t.get(m,[])); b.tint=(1,1,1); b.add(m,[tuple(q) for q in V_],[tuple(q) for q in F],[((q[1]+q[0]*.4)*.9,q[2]*.9) for q in V_],smooth=True); b.t[m][k0:]=[tuple(q) for q in col]
A3=lambda *q: np.array(q,np.float32)
def cap_(P,a,c,ra,rb): a,c=A3(*a),A3(*c); pa=P-a; ba=c-a; h=np.clip((pa@ba)/(ba@ba),0,1); return np.linalg.norm(pa-h[...,None]*ba,axis=-1)-(ra+(rb-ra)*h)
def ell(P,c,r,rot=0.): # rot: pitch about y
    q=P-A3(*c); cs,sn=math.cos(rot),math.sin(rot); q=np.stack([q[...,0]*cs+q[...,2]*sn,q[...,1],-q[...,0]*sn+q[...,2]*cs],-1); r=A3(*r); k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/(r*r),axis=-1); return k0*(k0-1)/np.maximum(k1,1e-6)
def un(a,c,k): h=np.clip(.5+.5*(c-a)/k,0,1); return c+(a-c)*h-k*h*(1-h)
def sub(a,c,k): return -un(-a,c,k)
HC=(7.205,0,4.285) # head
def head(P):
    Q=(P-A3(*HC))/1.12; d=ell(Q,(-.012,0,.030),(.098,.078,.100)); d=un(d,ell(Q,(.030,0,-.045),(.055,.052,.070)),.035); d=un(d,ell(Q,(.060,0,-.088),(.022,.022,.020)),.022)
    for y in(-1,1): d=sub(d,ell(Q,(.098,y*.031,.008),(.020,.021,.014)),.014); d=un(d,ell(Q,(.070,y*.031,.006),(.017,.019,.010)),.005); d=un(d,ell(Q,(.055,y*.040,-.030),(.026,.022,.022)),.022)
    d=un(d,cap_(Q,(.088,0,.022),(.110,0,-.022),.0075,.012),.012); d=un(d,ell(Q,(.092,0,-.049),(.011,.021,.0058)),.004); d=un(d,ell(Q,(.090,0,-.060),(.011,.017,.0060)),.004); d=sub(d,ell(Q,(.102,0,-.0545),(.008,.022,.0018)),.003)
    return d*1.12
def neck(P): return un(cap_(P,(7.155,0,4.20),(7.10,0,4.06),.050,.056),un(cap_(P,(7.085,-.155,4.02),(7.085,.155,4.02),.052,.052),ell(P,(7.095,0,3.985),(.085,.15,.075)),.05),.05)
def arms(P):
    d=un(cap_(P,(7.085,-.165,4.015),(7.34,-.255,4.23),.056,.042),cap_(P,(7.34,-.255,4.23),(7.61,-.27,4.455),.042,.027),.03); d=un(d,ell(P,(7.64,-.27,4.495),(.038,.036,.042),.5),.02)
    for i in range(4): d=un(d,cap_(P,(7.675,-.302+i*.021,4.505),(7.655,-.300+i*.021,4.470),.0125,.011),.006)
    e=un(cap_(P,(7.085,.165,4.01),(6.985,.325,3.765),.054,.041),cap_(P,(6.985,.325,3.765),(7.15,.205,3.600),.040,.027),.03); e=un(e,ell(P,(7.178,.18,3.578),(.045,.040,.020),.5),.018)
    for i in range(4): e=un(e,cap_(P,(7.195,.195-i*.021,3.585-i*.002),(7.225,.165-i*.021,3.545),.0115,.009),.006)
    return np.minimum(d,e)
def feet(P):
    d=None
    for y in(-.125,.115): z=2.50 if y<0 else 2.44; x=7.16 if y<0 else 7.13; f=un(cap_(P,(x-.03,y,z+.20),(x-.01,y,z+.04),.040,.036),un(cap_(P,(x,y,z+.02),(x+.12,y*1.1,z-.055),.036,.030),ell(P,(x+.15,y*1.12,z-.065),(.045,.042,.022),.4),.02),.03); d=f if d is None else np.minimum(d,f)
    return d
def torso(P): # laced bodice, closed up to the collar bones
    d=un(ell(P,(7.07,0,3.90),(.118,.165,.16),-.10),cap_(P,(7.045,-.03,3.74),(7.045,.03,3.74),.112,.112),.07); d=un(d,cap_(P,(7.02,-.07,3.60),(7.02,.07,3.60),.125,.125),.07); d=un(d,ell(P,(7.125,0,3.905),(.088,.135,.085)),.05); g=np.exp(-(P[...,1]/.006)**2)*(P[...,0]>7.05)*.005; return d+g+.0022*np.sin(P[...,1]*95)
def skirt(P):
    x,y,z=P[...,0],P[...,1],P[...,2]; d=cap_(P,(7.02,-.06,3.50),(7.02,.06,3.50),.150,.150)
    L=[un(cap_(P,(7.03,s*.10,3.42),(7.25,s*.135,3.10 if s<0 else 3.02),.145,.118),cap_(P,(7.25,s*.135,3.10 if s<0 else 3.02),(7.12,s*.13,2.66 if s<0 else 2.60),.118,.128),.05) for s in(-1,1)]; d=un(d,un(L[0],L[1],.045),.06); d=un(d,cap_(P,(6.98,0,3.35),(6.94,0,2.85),.14,.12),.10)
    w=np.sin(5*z+3*y); a=np.arctan2(y-np.sign(y)*.13,x-7.12); leg=np.clip((3.35-z)/.35,0,1); d=d-.016*leg*np.sin(a*8+w*1.3+z*2)-.006*leg*np.sin(a*17+z*11+w); hip=np.clip((z-3.05)/.25,0,1)*np.clip((3.60-z)/.1,0,1); d=d-.014*hip*np.sin((z*1.0+.55*y*np.sign(y)-.35*x)*46+1.5*np.sin(y*9)); d=np.minimum(d,np.maximum(d-.022,np.abs(z-2.60-.03*np.sin(a*3))-.030)); d=np.maximum(d,2.565+.02*np.sin(a*5)-z); d=un(d,np.maximum(ell(P,(7.03,0,3.60),(.170,.205,.045),.12),-d-9),.02); return d
def hair(P):
    Q=P-A3(*HC); d=ell(Q,(-.032,0,.048),(.118,.104,.108)); d=np.maximum(d,-ell(Q,(.088,0,-.030),(.095,.074,.125)))
    for s in(-1,1): w=.018*np.sin(P[...,2]*34+s); R_=P.copy(); R_[...,1]+=w; R_[...,0]+=.012*np.cos(P[...,2]*29); d=un(d,un(cap_(R_,(HC[0]-.03,s*.098,HC[2]+.02),(HC[0]-.03,s*.135,HC[2]-.20),.040,.050),cap_(R_,(HC[0]-.03,s*.135,HC[2]-.20),(HC[0]+.01,s*.125,HC[2]-.40),.048,.018),.03),.04)
    d=un(d,cap_(P,(HC[0]-.10,0,HC[2]-.02),(6.96,0,3.86),.085,.045),.05); a=np.arctan2(Q[...,1],Q[...,0]+.03); return d-.0055*np.sin(a*24+Q[...,2]*16)
SKIN=A3(.80,.68,.54); rough_=lambda v,k: (.90+.10*np.sin(v[:,0]*31+v[:,2]*23)*np.sin(v[:,1]*37))[:,None]*k
def chead(v):
    Q=(v-A3(*HC))/1.12; c=np.tile(SKIN,(len(v),1)); m=lambda p,r: np.exp(-(((Q-A3(*p))/A3(*r))**2).sum(1)*1.2)[:,None]
    for y in(-1,1): c=c*(1-.62*m((.088,y*.031,.006),(.03,.016,.0075)))+A3(.10,.07,.05)*.62*m((.088,y*.031,.006),(.03,.016,.0075)); k=m((.095,y*.033,.030),(.03,.019,.0048)); c=c*(1-.7*k)+A3(.16,.10,.07)*.7*k; k=m((.075,y*.045,-.030),(.04,.02,.018)); c=c*(1-.22*k)+A3(.78,.40,.30)*.22*k
    k=m((.10,0,-.0545),(.03,.021,.010)); return rough_(v,c*(1-.8*k)+A3(.50,.13,.10)*.8*k)
sdf_mesh(head,(7.02,-.13,4.10),(7.36,.13,4.48),.0058,2600,'confg',chead,1)
sdf_mesh(neck,(6.95,-.25,3.86),(7.25,.25,4.26),.012,420,'confg',lambda v:rough_(v,np.tile(SKIN,(len(v),1))))
sdf_mesh(arms,(6.90,-.37,3.45),(7.74,.40,4.58),.0085,2100,'confg',lambda v:rough_(v,np.tile(SKIN,(len(v),1))),1)
sdf_mesh(feet,(7.02,-.22,2.32),(7.40,.22,2.76),.010,640,'confg',lambda v:rough_(v,np.tile(SKIN*.93,(len(v),1))))
sdf_mesh(torso,(6.85,-.25,3.42),(7.30,.25,4.10),.009,1100,'confg',lambda v:rough_(v,np.tile(A3(.76,.70,.56),(len(v),1))*(1-.55*np.exp(-(v[:,1]/.010)**2)*(v[:,0]>7.08))[:,None]))
sdf_mesh(skirt,(6.72,-.36,2.50),(7.48,.36,3.70),.0115,3800,'confg',lambda v:np.clip(.80+.35*np.sin(v[:,2]*9+v[:,1]*7)*.3,.5,1.2)[:,None]*A3(.34,.335,.275))
sdf_mesh(hair,(6.84,-.24,3.78),(7.40,.24,4.48),.0095,2000,'confg',lambda v:np.tile(A3(.13,.085,.060),(len(v),1))*(.85+.3*np.sin(v[:,1]*80+v[:,2]*20))[:,None])
# lanterns
def lantern(c,s=1,hang=False):
    c=V(c); b.tint=IRON; n=6
    b.lathe('steel',c,(0,0,1),[(-.02*s,.03*s),(0,.12*s),(.03*s,.13*s)],n); b.lathe('steel',c+Z_*.62*s,(0,0,1),[(0,.26*s),(.03*s,.27*s),(.12*s,.15*s),(.18*s,.05*s),(.26*s,.05*s),(.30*s,0)],n)
    for i in range(n): t=2*pi*i/n; d=V((math.cos(t),math.sin(t),0)); b.tube('steel',[c+d*.12*s,c+d*.25*s+Z_*.62*s],.013*s,5)
    for k in(.2,.42): b.torus('steel',c+Z_*k*s,(0,0,1),(.12+.13*k/.62)*s,.010*s,n,4)
    b.tint=(1,1,1); b.lathe('glow',c,(0,0,1),[(.03*s,.03*s),(.04*s,.105*s),(.58*s,.225*s),(.60*s,0)],n)
def cage(c,s):
    c=V(c); n=8; prof=lambda k:(.085+.135*k**.9)*s; H=.92*s; ring=lambda z,r_,t: b.tube('steel',[c+V((math.cos(2*pi*i/n)*r_,math.sin(2*pi*i/n)*r_,z)) for i in range(n)],t*s,4,closed=True); b.tint=(.17,.155,.145)
    for i in range(n):
        d=V((math.cos(2*pi*i/n),math.sin(2*pi*i/n),0)); d2=V((math.cos(2*pi*(i+1)/n),math.sin(2*pi*(i+1)/n),0)); b.tube('steel',[c+d*prof(0),c+d*prof(1)+Z_*H],.014*s,4); b.lathe('steel',c+d*prof(1)+Z_*H,d+Z_*1.6,[(0,.022*s),(.05*s,.028*s),(.13*s,.0)],5)
        for k in range(5):
            a,e=k/5,(k+1)/5; p,q=c+d*prof(a)+Z_*H*a,c+d2*prof(e)+Z_*H*e; p2,q2=c+d2*prof(a)+Z_*H*a,c+d*prof(e)+Z_*H*e; b.tube('steel',[p,q],.0075*s,3,cap=False); b.tube('steel',[p2,q2],.0075*s,3,cap=False)
        m_=c+(d+d2)*.5*prof(1)*.98+Z_*(H+.05*s); b.torus('steel',m_,d+d2,.052*s,.008*s,8,3)
    for z in(0,.5,1): ring(H*z,prof(z),.015)
    b.lathe('steel',c,(0,0,1),[(-.16*s,.030*s),(-.05*s,.045*s),(-.03*s,.10*s),(.0,.10*s),(.01*s,0)],n)
    for i in range(4): d=V((math.cos(i*pi/2+.4),math.sin(i*pi/2+.4),0)); b.tube('steel',[c+d*prof(1)+Z_*H,c+d*.06*s+Z_*(H+.17*s),c+Z_*(H+.24*s)],.011*s,4)
    b.lathe('steel',c+Z_*(H+.20*s),(0,0,1),[(0,.03*s),(.05*s,.045*s),(.09*s,.02*s),(.16*s,0)],6)
    b.tint=(1,1,1); b.lathe('glow',c+Z_*.10*s,(0,0,1),[(0,.03*s),(.02*s,.05*s),(.20*s,.05*s),(.26*s,0)],8) # lamp inside: no photo shows the lanterns lit
for y,s in((0,1.22),(-.93,.92),(.93,.92)):
    c=V((XU-.52*s,y*1.04,5.30+.42*s)); b.tint=(.13,.12,.115)
    for q in(-.045,.045): b.tube('steel',[(XU-.02,y+q*1.3,4.98),(c.x,c.y+q*.5,c.z-.13*s)],.021*s,6)
    b.box('steel',(XU-.03,y,4.98),(.03,.17,.24),bev=.006); b.box('steel',(XU-.03,y,5.22),(.03,.15,.06),bev=.006); cage(c,s)
chain(HAND+V((.02,0,-.02)),HAND+V((.02,0,-.34)),.030); cage(HAND+V((.02,0,-1.02)),.66)
for sd in(-1,1): rope(tip-V((.15,-sd*.10,.05)),pz(5.15,2.5,sd,.05),.010)
# folded side platforms
for sd in(-1,1):
    for x0,x1,v in((-.2,1.5,.76),(-3.4,-1.9,.70)):
        A=pt(x0,v,sd,.03);B_=pt(x1,v,sd,.03); out=V((0,sd,0)); b.tint=(.30,.26,.23); W_=.62
        for q in(.05,W_): a,c=A+out*q,B_+out*q; b.box('conwd',(a+c)/2,((c-a).length+.06,.075,.055),bev=.006)
        for t in(.0,.36,.68,1.): a=A.lerp(B_,t); b.box('conwd',a+out*(W_/2)+Z_*.01,(.075,W_,.05),bev=.006)
        for p in(A,B_): chain(p+out*W_,pt(p.x,.995,sd,.05),.022,.11); chain(p+out*W_,pt(p.x,v-.24,sd,.03),.022,.11); b.tint=IRON; b.lathe('steel',pt(p.x,v-.24,sd,.02),out,[(0,.05),(.03,.05),(.04,0)],8)
    # chain plates, a hanging buoy lamp
    b.tint=(1,1,1); c=pt(4.4,.86,sd,.05); n=V((.5,sd,.1)).normalized(); b.lathe('brass',c,n,[(0,.12),(.05,.12),(.06,.09)],18); b.lathe('glow',c,n,[(.03,.09),(.055,.05),(.06,0)],16)
# helm on the stern deck, headlights low in the stem
b.tint=(.42,.28,.17); b.box('conwd',(-3.95,0,4.62),(.18,.22,.75),bev=.02); b.tint=(1,1,1)
st=empty('steer',(-4.08,0,5.0)); w=B2(); ax=V((-1,0,0)); w.tint=(.45,.28,.15); w.torus('conwd',(0,0,0),ax,.36,.03,28,7); w.torus('brass',(0,0,0),ax,.11,.03,18,7); q=ax.orthogonal().normalized(); z=ax.cross(q)
for i in range(8): t=i*pi/4; k=q*math.cos(t)+z*math.sin(t); w.tube('conwd',[k*.05,k*.26,k*.40,k*.47,k*.53],[.017,.022,.015,.026,.014],7)
w.make('steer',parent=st); empty('seat',(-4.55,0,5.95))
for s in(-1,1): c=pt(4.75,.27,s,.03); n=V((1,s*.35,0)).normalized(); b.lathe('chrome',c,n,[(0,.15),(.05,.15),(.06,.12)],20); b.lathe('glow',c,n,[(.03,.12),(.05,.08),(.06,0)],18); empty('head_'+('L' if s>0 else 'R'),c+n*.08)
b.tint=(.03,.028,.027); b.box('dark',(0,0,.55),(7.5,2.2,.5))
b.make('body')
for n,(x,y) in {'FL':(3.0,.95),'FR':(3.0,-.95),'RL':(-2.6,1.05),'RR':(-2.6,-1.05)}.items(): wheel(n,x,y,.48,.30)
finish_('la')
