exec(open('lib.py').read())
M['black']=mat('black',tex='steel_c.jpg',orm='steel_orm.jpg',nor='steel_n.jpg')
M['rivet']=mat('rivet',(.36,.34,.31),.34,.95); M['paint']=mat('paint',(.012,.012,.013),.22,.2); M['soot']=mat('soot',(.008,.008,.008),.8,.2)
for n_ in('glass',): M[n_].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.12
M['tank']=mat('tank',(.55,.50,.43),.5,.3); M['rim']=mat('rim',(.10,.095,.09),.5,.6); M['jar']=mat('jar',(.9,.86,.78),.25,0,emit=(1,.55,.12)); M['cone']=mat('cone',(.6,.02,.01),.3,0,emit=(1,.04,.01)); M['wood']=mat('wood',(.17,.075,.035),.4,0); M['bulb']=mat('bulb',(.86,.82,.76),.25,0,emit=(1,.6,.42)); M['reflect']=mat('reflect',(.85,.85,.83),.06,1)
def fc(p): return ((p[0]-926)/280,(1085-p[1])/280)   # photo 01 pixels to metres
C=V((-1.175,0,1.09)); A0=math.radians(26); TW=360
ST=np.array([0,49,107,146,181,244,289,334,360,414,503,601,698,772,854,957,1054,1134,1224,1310,1400,1800]); RT=np.array([1.735,1.446,1.205,1.125,1.11,1.10,1.10,1.075,1.02,.84,.65,.525,.495,.455,.357,.225,.193,.165,.115,.07,.03,.004])
# monotone smooth radius
xs=np.arange(0,1801); ys=np.interp(xs,ST,RT); kk=np.exp(-np.linspace(-2.5,2.5,71)**2); kk/=kk.sum(); ys=np.convolve(np.pad(ys,35,mode='reflect',reflect_type='odd'),kk,'valid')
rad=lambda s:float(np.interp(s,xs,ys)); SMAX=1330
def Fl(r): return float(np.interp(r,[0,.05,.19,.36,.5,.8,1.05,1.3],[1.0,.985,.95,.905,.875,.81,.77,.75]))
BOT=.25
def H(s,t):
    ro=rad(s);ri=rad(s+TW);r=ri+(ro-ri)*t
    if s<TW:
        fi=Fl(ri); W=max(.875,fi+.035); t0=.42; e=Fl(ro)*sm(262,302,s)
        if t<t0: return fi+(W-fi)*math.sin(pi/2*t/t0)**.8
        q=(t-t0)/(1-t0); return e+(W-e)*max(0,1-q**2.35)**(1/2.1)
    return Fl(r)+min(.062,(ro-ri)*.22)*max(0,math.sin(pi*t))**.65
def P(s,t,sd,off=0,cut=True):
    ro=rad(s);ri=rad(s+TW);r=ri+(ro-ri)*t; a=A0+math.radians(s)
    p=C+V((r*math.cos(a),sd*H(s,t),r*math.sin(a)))
    if off: p+=N(s,t,sd)*off
    if cut and p.z<BOT: p.z=BOT-off*.2
    return p
def N(s,t,sd):
    e=.12; t1=min(max(t,.002),1-3e-3); s1=max(s,e)
    ds=P(s1+e,t1,sd,0,0)-P(s1-e,t1,sd,0,0); dt=P(s1,min(t1+.002,1),sd,0,0)-P(s1,max(t1-.002,0),sd,0,0); n=ds.cross(dt)
    if t>.997 and s<262: a=A0+math.radians(s); return V((math.cos(a),0,math.sin(a)))
    a=A0+math.radians(s); ref=V((0,sd*(1-.6*t),0))+V((math.cos(a),0,math.sin(a)))*t*.6
    n.normalize(); return n if n.dot(ref)>0 else -n
W1=[0,25,50,77,105,141,177,210,244,289,319,359.99]
W2=[360,406,452,505,556,600,647,718]; W3=[720,770,833,894,960,1019,1078]; W4=[1080,1150,1235,1330]
sh=B()
def panel(m,s0,s1,t0,t1,ns,nt,sd,mode):
    ou,ov=random.random(),random.random(); G=[];U=[]; k=2.3 if m=='perf' else .62
    for i in range(ns):
        s=s0+(s1-s0)*i/(ns-1); row=[];ur=[];l=0;pv=None
        for j in range(nt):
            u=j/(nt-1); t=t0+(t1-t0)*(math.sin(u*pi/2) if t1==1 and s0<360 else u)
            p=P(s,t,sd,.008*max(0,math.sin(pi*i/(ns-1)))**.7*min(1,rad(s))); 
            if pv is not None:l+=(p-pv).length
            pv=p; row.append(p); ur.append(((math.radians(s-s0)*rad(s)*.75)*k+ou,l*k+ov) if mode else (p.x*k+ou,p.z*k+ov))
        G.append(row);U.append(ur)
    sh.grid(m,G,U,flip=sd>0)
for sd in(1,-1):
    for a,c in zip(W1,W1[1:]):
        n=max(6,int((c-a)/3.2)); up=a<141
        if a>=319: panel('perf',a,c,0,1,n,14,sd,False)
        else: panel('copper',a,c,0,1,n,30,sd,up)
    for L_ in(W2,W3,W4):
        for a,c in zip(L_,L_[1:]): panel('copper' if L_ is W2 and 556<=a<647 else 'perf',a,c,0,1,max(5,int((c-a)/5)),12 if L_ is W2 else 9,sd,False)
    for a,c in((718,720),(1078,1080)): panel('perf',a,c,0,1,2,8,sd,False)
G=[[P(s,1,sd_) for sd_ in np.linspace(1,-1,2)] for s in np.linspace(262,300,12)]; sh.grid('copper',G)
def strap(f,n,w,th,sd,rvs,rr,m='black',B_=None):
    Q=B_ or sh; pts=[f(i/(n-1)) for i in range(n)]; Ps=[P(s,t,sd) for s,t in pts]; Ns=[N(s,t,sd) for s,t in pts]; G=[];cum=[0]
    for i in range(n):
        T=(Ps[min(i+1,n-1)]-Ps[max(i-1,0)]); T=T.normalized() if T.length>1e-6 else V((1,0,0)); S=T.cross(Ns[i]).normalized(); p=Ps[i];nn=Ns[i]
        if i:cum.append(cum[-1]+(p-Ps[i-1]).length)
        G.append([p-S*w/2-nn*.004,p-S*w/2+nn*th*.7,p-S*(w/2-.004)+nn*th,p+S*(w/2-.004)+nn*th,p+S*w/2+nn*th*.7,p+S*w/2-nn*.004])
    Q.grid(m,G,[[(c*1.3,j*.02) for j in range(6)] for c in cum],flip=True)
    for q in rvs(cum[-1]) if callable(rvs) else []:
        i=min(n-2,max(0,int(np.searchsorted(cum,q))-1)); f_=(q-cum[i])/max(1e-6,cum[i+1]-cum[i]); 
        if Ps[i].z>BOT+.02: Q.rivet('rivet',Ps[i].lerp(Ps[i+1],f_)+Ns[i].normalized()*th*.9,Ns[i].lerp(Ns[i+1],f_),rr)
ev=lambda gap,mg:(lambda L_:np.linspace(mg,L_-mg,max(2,int(round((L_-2*mg)/gap))+1)))
for sd in(1,-1):
    for s in W1[1:-1]: strap(lambda q:(s,math.sin(q*pi/2)),40,.070,.010,sd,ev(.165,.05),.0165)
    strap(lambda q:(359.5,q),12,.062,.010,sd,ev(.13,.05),.015)
    for s in W2[1:]: strap(lambda q:(s,q),12,.058,.010,sd,ev(.11,.045),.015)
    for s in W3[1:]: strap(lambda q:(s,q),8,.044,.009,sd,ev(.09,.035),.012)
    for s in W4[1:-1]: strap(lambda q:(s,q),5,.028,.007,sd,ev(.05,.02),.008)
    strap(lambda q:(1.2,math.sin(q*pi/2)),44,.062,.011,sd,ev(.13,.05),.015) # hood edge
    q=np.linspace(0,970,230); sh.tube('black',[P(s,0,sd,.010) for s in q],[.0215*(1-.45*s/970) for s in q],8,uvs=1.3)
    cu=[C+V((0,sd*(1.0+.02),0))+V((math.cos(a)*r,0,math.sin(a)*r)) for a,r in zip(np.linspace(0,-3.6*pi,60),np.linspace(.085,.012,60))]; sh.tube('black',cu,.008,6)
    sh.tube('black',[P(s,.66,sd,.003) for s in np.linspace(2,250,100)],.0045,4) # weld seam
sh.tube('black',[P(s,1,1,.004) for s in np.linspace(0,262,130)],.0075,6)
# rolled hood lip
ts=np.sin(np.linspace(0,pi/2,30)); lip=[P(0,t,1) for t in ts]+[P(0,t,-1) for t in ts[::-1][1:]]; sh.tube('black',lip,.012,8)
# ---------- cowl: sheet wrapped round the front of the cab
def cowl(ph,v):  # ph -1..1 around, v 0 bottom..1 top
    a=ph*pi/2; xf=.865-.15*v; xb=-.42; e=2/2.7
    x=xb+(xf-xb)*abs(math.cos(a))**e; y=math.copysign(abs(math.sin(a))**e,a)*(.735+.03*sm(-.35,.15,x)-.035*sm(.2,.7,x))
    zt=1.125+(x+.09)*.30; zb=.24+(x+.34)*.385; return V((x,y,zb+(zt-zb)*v))
def cn(ph,v):
    d=1e-3; n=(cowl(min(1,ph+d),v)-cowl(max(-1,ph-d),v)).cross(cowl(ph,min(1,v+d))-cowl(ph,max(0,v-d))).normalized(); return n if n.dot(V((.4,ph,0)))>0 else -n
_sh=sh; sh=B()
cb=[-1,-.62,-.30,.02,.36,.62,1]
for a,c in zip(cb,cb[1:]):
    ou=random.random(); G=[[cowl(a+(c-a)*i/11,v/12) for v in range(13)] for i in range(12)]; U=[];l=0
    for i,r in enumerate(G):
        if i:l+=(r[6]-G[i-1][6]).length
        U.append([(l*.62+ou,p.z*.62+ou*2) for p in r])
    sh.grid('copper',G,U,flip=False)
def cstrap(f,n,w,th,gap,rr,mg=.05):
    pts=[f(i/(n-1)) for i in range(n)]; Ps=[cowl(*p) for p in pts];Ns=[cn(*p) for p in pts];cum=[0];G=[]
    for i in range(n):
        T=(Ps[min(i+1,n-1)]-Ps[max(i-1,0)]).normalized();S=T.cross(Ns[i]).normalized();p=Ps[i];nn=Ns[i]
        if i:cum.append(cum[-1]+(p-Ps[i-1]).length)
        G.append([p-S*w/2-nn*.004,p-S*w/2+nn*th,p+S*w/2+nn*th,p+S*w/2-nn*.004])
    sh.grid('black',G,[[(c*1.3,j*.03) for j in range(4)] for c in cum],flip=True)
    if gap:
        for q in np.linspace(mg,cum[-1]-mg,int((cum[-1]-2*mg)/gap)+1): i=min(n-2,int(np.searchsorted(cum,q))-1 if q>0 else 0); sh.rivet('rivet',Ps[i].lerp(Ps[i+1],(q-cum[i])/(cum[i+1]-cum[i]))+Ns[i]*th,Ns[i],rr)
cstrap(lambda q:(-1+2*q,.965),90,.070,.010,.15,.0165); cstrap(lambda q:(-.30,q*.93),20,.066,.010,.16,.0165); cstrap(lambda q:(.36,q*.93),20,.066,.010,.16,.0165)
sh.tube('black',[cowl(-1+2*q,1) for q in np.linspace(0,1,90)],.013,8); sh.tube('black',[cowl(-1+2*q,0) for q in np.linspace(0,1,90)],.016,8)
sh.tube('black',[cowl(-.62,v)+cn(-.62,v)*.003 for v in np.linspace(0,1,14)],.005,5)
sh.tube('black',cat([tuple(cowl(-.86+.0*q,0)*1) for q in(0,)]+[tuple(cowl(-.80,.22)),tuple(cowl(-.70,.30)),tuple(cowl(-.60,.18)),tuple(cowl(-.52,.0))],8),.007,5)
# arched brake-lever pocket on the cowl front
q=[(.10,.04),(.10,.20),(.115,.29),(.16,.335),(.205,.29),(.22,.20),(.22,.04)]; sh.tube('black',[cowl(*p)+cn(*p)*.006 for p in cat(q,6)],.009,6); sh.tube('soot',[cowl(.16,.02)+cn(.16,.02)*.035,cowl(.16,.28)+cn(.16,.28)*.02],.022,8)
# ---------- cut openings: door (left), gear windows, rear porthole
def clipout(bd,poly,ax,pred,mats=('copper','perf','black','rivet')):
    # polygon CCW in (ax0,ax1)
    for m in mats:
        if m not in bd.p: continue
        vs,fs,uv,sm_=bd.p[m]; nf=[];ns=[]
        E=[(poly[i],poly[(i+1)%len(poly)]) for i in range(len(poly))]; D=[lambda p,a=a,c=c:(c[0]-a[0])*(p[ax[1]]-a[1])-(c[1]-a[1])*(p[ax[0]]-a[0]) for a,c in E]
        lo=[min(q[k] for q in poly) for k in(0,1)];hi=[max(q[k] for q in poly) for k in(0,1)]
        for f,sf in zip(fs,sm_):
            pv=[vs[i] for i in f]; c=[sum(p[k] for p in pv)/len(pv) for k in range(3)]
            if not pred(c) or max(p[ax[0]] for p in pv)<lo[0] or min(p[ax[0]] for p in pv)>hi[0] or max(p[ax[1]] for p in pv)<lo[1] or min(p[ax[1]] for p in pv)>hi[1]: nf.append(f);ns.append(sf);continue
            if m=='rivet':
                if all(d(c)>0 for d in D): continue
                nf.append(f);ns.append(sf);continue
            cur=[(p,uv[i]) for p,i in zip(pv,f)]; out=[]
            for d in D:
                ins=[];ou=[]
                for i in range(len(cur)):
                    a,b_=cur[i],cur[(i+1)%len(cur)]; da,db=d(a[0]),d(b_[0])
                    (ins if da>=0 else ou).append(a)
                    if (da>=0)!=(db>=0):
                        t=da/(da-db); x=(tuple(a[0][k]+(b_[0][k]-a[0][k])*t for k in range(3)),tuple(a[1][k]+(b_[1][k]-a[1][k])*t for k in range(2))); ins.append(x);ou.append(x)
                if len(ou)>=3: out.append(ou)
                cur=ins
                if len(cur)<3: break
            if len(cur)<3: nf.append(f);ns.append(sf);continue
            for o in out:
                k=len(vs); 
                for p,u in o: vs.append(p);uv.append(u)
                nf.append(tuple(range(k,k+len(o))));ns.append(sf)
        bd.p[m][1]=nf;bd.p[m][3]=ns
_c=sh; sh=_sh
OL=[(C.x+.99*rad(q)*math.cos(A0+math.radians(q)),C.z+.99*rad(q)*math.sin(A0+math.radians(q))) for q in np.linspace(236,360,26)]+[(C.x-.3,C.z+.42)]
clipout(_c,OL,(0,2),lambda c:True)
for m_,(v_,f_,u_,s_) in _c.p.items():
    q=sh.p.setdefault(m_,[[],[],[],[]]); o=len(q[0]); q[0]+=v_; q[2]+=u_; q[1]+=[tuple(i+o for i in f) for f in f_]; q[3]+=s_
for sd in(1,-1): sh.tube('black',[P(q,1,sd,.010) for q in np.linspace(284,360,44)],.0215,8,uvs=1.3)
DX0,DX1,DZ0,DZ1=-.60,-.06,.34,1.86; dr=(DX1-DX0)/2; dcx=(DX0+DX1)/2
arch=lambda g=0,n=16:[(DX0-g,DZ0-g),(DX1+g,DZ0-g)]+[(dcx+(dr+g)*math.cos(pi*i/n),DZ1-dr+(dr+g)*math.sin(pi*i/n)) for i in range(n+1)]
clipout(sh,arch(),(0,2),lambda c:c[1]>.35)
GW=[(-2.09,.92),(-1.90,.96),(-1.90,1.22),(-2.10,1.235)]
clipout(sh,GW,(0,2),lambda c:abs(c[1])>.2)
pz,pr=1.78,.235; circ=[(math.cos(2*pi*i/28)*pr,pz+math.sin(2*pi*i/28)*pr*1.05) for i in range(28)]
clipout(sh,circ,(1,2),lambda c:c[0]<-1.6 and c[2]>1.2)
b=sh
# door leaf, frame, porthole, strap hinges, lever
DY=.865
def dp(x,z,o=0): return V((x,DY+o+.02*math.cos((x-dcx)/dr*1.2),z))
A_=arch(-.028,20); ch=lambda n:[[None]*2]
def leaf(o,flip):
    nx,nz=14,26; G=[];U=[]
    for i in range(nx+1):
        x=dcx+(dr-.028)*(-math.cos(pi*i/nx)); zt=DZ1-dr+math.sqrt(max(0,(dr-.028)**2-(x-dcx)**2)); G.append([dp(x,DZ0+.03+(zt-DZ0-.03)*j/nz,o) for j in range(nz+1)]); U.append([(p.x*.62+.3,p.z*.62+.1) for p in G[-1]])
    q=B(); q.grid('copper',G,U,flip=flip); hc=[(dcx+.135*math.cos(2*pi*i/28),1.50+.135*math.sin(2*pi*i/28)) for i in range(28)]; clipout(q,hc,(0,2),lambda c:True); vs,fs,uv,_=q.p['copper']; b.add('copper',vs,fs,uv)
leaf(0,True); leaf(-.03,False)
F_=arch(.004,22); 
for g,r,o in((.0,.022,.005),(-.030,.013,.008)): 
    f=arch(g,22); b.tube('black',[dp(x,z,o) for x,z in f],r,8,closed=True,uvs=1.3)
# jamb returns that carry the frame back to the shell and cowl
f=arch(0,22); b.grid('black',[[dp(x,z,0),V((x,.62,z))] for x,z in f],close_u=True); b.grid('black',[[V((x,.62,z)),dp(x,z,0)] for x,z in f],close_u=True)
a_=[dcx+0]; 
b.torus('black',dp(dcx,1.50,.012),(0,1,0),.152,.006,32,6)
b.grid('black',[[V((dcx+r*math.cos(t),DY+.034,1.50+r*math.sin(t))) for r in(.133,.182)] for t in np.linspace(0,2*pi,33)],flip=False); b.grid('black',[[V((dcx+r*math.cos(t),DY+y,1.50+r*math.sin(t))) for y in(.0,.034)] for r in(.182,) for t in np.linspace(0,2*pi,33)],flip=True)
for i in range(12): t=2*pi*i/12; b.rivet('rivet',(dcx+.158*math.cos(t),DY+.036,1.50+.158*math.sin(t)),(0,1,0),.010)
for z in(1.20,.42):
    G=[[dp(x,z-.03,.0),dp(x,z-.03,.012),dp(x,z+.03,.012),dp(x,z+.03,.0)] for x in np.linspace(DX0+.035,DX1-.035,10)]; b.grid('black',G,flip=True); 
    for x in np.linspace(DX0+.07,DX1-.07,5): b.rivet('rivet',dp(x,z,.013),(0,1,0),.013)
hx=DX1-.10; b.lathe('black',dp(hx,1.06,0),(0,1,0),[(0,.045),(.014,.045),(.018,.04),(.03,.014),(.045,.012),(.046,.0005)],16); b.tube('black',[dp(hx,1.06,.045),dp(hx+.05,.93,.05)],.010,6)
b.tube('black',[(DX0-.03,DY+.025,DZ0),(DX0-.03,DY+.025,1.62)],.011,6)
for z in(.45,.75,1.05,1.35): b.box('black',(DX0-.02,DY+.02,z),(.06,.03,.04))
# gears behind the side windows, red lamp inside
for sd in(1,-1):
    for cx,cz,r,n in((-1.99,1.00,.085,11),(-1.90,1.04,.06,9)):
        pts=[]; 
        for i in range(n*4): a=2*pi*i/(n*4); q=r*(1.0 if i%4 in(0,1) else .82); pts.append((cx+q*math.cos(a),cz+q*math.sin(a)))
        y=sd*(.42 if r>.07 else .45); O=[V((x,y,z)) for x,z in pts]; I=[V((cx+(x-cx)*.5,y,cz+(z-cz)*.5)) for x,z in pts]
        for q in(-.008,.008): b.grid('rivet',[[o+V((0,q,0)),i+V((0,q,0))] for o,i in zip(O,I)],close_u=True,smooth=False); 
        b.grid('rivet',[[o-V((0,.008,0)),o+V((0,.008,0))] for o in O],close_u=True,smooth=False)
        for a in(0,pi/2,pi,3*pi/2): b.tube('rivet',[(cx,y,cz),(cx+r*.55*math.cos(a),y,cz+r*.55*math.sin(a))],.008,5)
    b.lathe('cone',(-1.93,sd*.34,1.13),(-.55,sd*.83,0),[(0,.045),(.02,.04),(.03,.0005)],16); 
    fr=[(-2.09,.92),(-1.90,.96),(-1.90,1.22),(-2.10,1.235)]; 
# rear porthole ring sits on the shell surface
def rearp(y,z,o=0): # find shell x at y,z on the back
    best=None
    for s in np.linspace(95,200,520):
        lo,hi=0,1
        a=A0+math.radians(s)
        for _ in range(16):
            m_=(lo+hi)/2
            if H(s,m_)>abs(y) or m_<.42: lo=m_
            else: hi=m_
        p=P(s,lo,1 if y>=0 else -1); d=abs(p.z-z)
        if best is None or d<best[0]: best=(d,p,s,lo)
    return best[1]+N(best[2],best[3],1 if y>=0 else -1)*o
RG=[]
for t in np.linspace(0,2*pi,37)[:-1]: RG.append([rearp(math.cos(t)*r,pz+math.sin(t)*r*1.05,o) for r,o in((pr-.004,.0),(pr-.004,.014),(pr+.06,.014),(pr+.06,.0))])
b.grid('black',RG,close_u=True,flip=True)
for i in range(0,36,3): b.rivet('rivet',(RG[i][1]+RG[i][2])/2,(-1,0,.4),.012)
b.box('black',(-2.265,0,1.44),(.04,.30,.05)); 
for y,m in((.10,'cone'),(-.10,'cone')): b.lathe(m,(-2.285,y,1.44),(-1,0,0),[(0,.022),(.015,.02),(.022,.0005)],12)
b.lathe('cone',(-2.27,0,1.50),(-.94,0,.3),[(0,.055),(.03,.045),(.05,.0005)],14)
# bottom rim, tail bar
rim=[]
for sd in(1,-1):
    R_=[]
    for s in np.linspace(196,300,40):
        a=A0+math.radians(s); r=(C.z-BOT)/max(.05,-math.sin(a)); ro,ri=rad(s),rad(s+TW)
        if r<ro: R_.append(V((C.x+r*math.cos(a),sd*H(s,(r-ri)/(ro-ri)),BOT)))
    rim.append(R_)
loop=rim[0]+rim[1][::-1]; b.tube('black',loop,.017,8,closed=True,uvs=1.3); b.grid('floor',[[p,V((p.x,0,BOT+.002))] for p in loop],close_u=True); b.grid('floor',[[V((p.x,0,BOT-.004)),V((p.x,p.y,BOT-.004))] for p in loop],close_u=True)
b.tube('black',[(-2.06,-.72,.30),(-2.06,.72,.30)],.02,6); b.box('dark' if 'dark' in M else 'paint',(-2.09,0,.27),(.012,.31,.155))
for y in(-.70,.70,.30,-.30): b.box('cone',(-2.09,y,.31),(.04,.10,.07),bev=.01)
for sd in(1,-1): ex=cat([(-1.7,sd*.2,.22),(-1.95,sd*.2,.20),(-2.12,sd*.2,.19)],5); b.tube('chrome',ex,.022,10)
# ---------- neck and head cage: upper contour, lower contour, half width
HP=cat([(.86,.70,.80,.22,.60),(1.06,.80,1.10,.21,.48),(1.26,.93,1.42,.23,.37),(1.325,1.12,1.62,.36,.315),(1.36,1.28,1.72,.60,.29),(1.46,1.42,1.79,.83,.285),(1.63,1.49,1.86,1.02,.285),(1.80,1.475,1.94,1.085,.265),(1.94,1.41,2.01,1.11,.225),(2.03,1.29,2.06,1.125,.155),(2.066,1.18,2.08,1.13,.06)],10)
acc=[0]
for i in range(1,len(HP)): acc.append(acc[-1]+max(.0,math.hypot(*(HP[i][:2]-HP[i-1][:2]))*.75+math.hypot(*(HP[i][2:4]-HP[i-1][2:4]))*.35))
def hoop(l): 
    ux,uz,lx,lz,w=[np.interp(l,acc,HP[:,k]) for k in range(5)]; return V((ux,0,uz)),V((lx,0,lz)),w
def hp(l,a,off=0):
    u,d,w=hoop(l); c=(u+d)/2; h=(u-d)/2; k=2/2.35; ca,sa=math.cos(a),math.sin(a)
    y=math.copysign(abs(sa)**k,sa)*w*(1-.10*max(0,-ca)); z=math.copysign(abs(ca)**k,ca); p=c+h*z+V((0,y,0)); n=(h.normalized()*ca/max(.05,h.length)+V((0,sa/w,0))).normalized(); return p+n*off,n
NH=47
for i in range(NH):
    l=acc[-1]*(i+.35)/NH; u,d,w=hoop(l); u2,d2,_=hoop(min(acc[-1],l+.01)); T=((u2+d2)-(u+d)).normalized(); n=36; G=[]
    skirt=u.x<1.24
    for j in range(n+1):
        a=2*pi*j/n; 
        p,nn=hp(l,a); hw=.0060; G.append([p-T*hw,p-T*hw+nn*.0035,p+T*hw+nn*.0035,p+T*hw])
    ms=(lambda i_,j_:True)
    b.grid('black',G,[[(j*.06,k*.02) for k in range(4)] for j in range(n+1)],close_v=True,flip=True)
# skirt ribs under the cowl
for sd in(1,-1):
    for i in range(38):
        ph=None; x=-.30+1.10*i/37
        lo,hi=0,1
        for _ in range(18):
            m_=(lo+hi)/2
            if cowl(m_,0).x>x: lo=m_
            else: hi=m_
        t=cowl(sd*lo,0); 
        if sd>0 and -.62<x<-.04: continue
        yb=abs(t.y)*.93; p=[(t.x,sd*(abs(t.y)-.01),t.z),(t.x+.012,sd*(abs(t.y)+.012),t.z-(t.z-.22)*.4),(t.x+.02,sd*(abs(t.y)-.0),.24),(t.x+.02,sd*(abs(t.y)-.09),.215)]
        q=cat(p,5); T=V((1,0,0)); b.grid('black',[[V(v)-T*.0065,V(v)-T*.0065+V((0,sd*.004,0)),V(v)+T*.0065+V((0,sd*.004,0)),V(v)+T*.0065] for v in q],[[(k*.05,j*.02) for j in range(4)] for k in range(len(q))],close_v=True,flip=sd<0)
    # jaw pipe: snout, back under the chin, down the neck front to the frame
    jaw=[hp(l,sd*a,.004)[0] for l,a in zip(np.linspace(acc[-1]*.995,acc[-1]*.30,40),np.concatenate([np.linspace(pi*.62,pi*.70,14),np.linspace(pi*.70,pi*.80,26)]))]; b.tube('black',jaw,.0145,8,uvs=1.3)
    b.tube('black',cat([tuple(jaw[-1]),(1.52,sd*.24,.27),(1.40,sd*.28,.23),(1.2,sd*.30,.24)],6),.016,8)
    b.tube('black',[hp(l,sd*.35,-.010)[0] for l in np.linspace(acc[-1]*.08,acc[-1]*.97,50)],.009,6)
b.tube('black',[hp(acc[-1]*.992,a,.006)[0] for a in np.linspace(-pi*.62,pi*.62,24)][::1],.014,8)
b.tube('black',[hp(l,0,-.004)[0] for l in np.linspace(acc[-1]*.12,acc[-1]*.98,60)],.013,8,uvs=1.3)
for k,h in enumerate((.72,.60,.47,.35)): # nested arches on the neck front
    w=.215-.035*k; x0=1.60-.012*k; b.tube('black',cat([(x0,-w,.25),(x0+.07,-w*.96,h*.62),(x0+.115,-w*.62,h*.92),(x0+.13,0,h),(x0+.115,w*.62,h*.92),(x0+.07,w*.96,h*.62),(x0,w,.25)],7),.011 if k==0 else .006,6)
# propane tank and plenum in the neck
tx=V((.22,0,.95)).normalized(); b.lathe('tank',(1.30,0,.36),tx,[(0,.0005),(.0,.09),(.015,.125),(.05,.148),(.47,.148),(.52,.135),(.55,.09),(.565,.03),(.60,.028),(.61,.0005)],28,ref=(0,1,0)); b.torus('tank',V((1.30,0,.36))+tx*.60,tx,.075,.008,20,6)
b.lathe('pipe',(1.62,0,1.22),(0,1,0),[(-.10,.0005),(-.09,.03),(-.07,.045),(.07,.045),(.09,.03),(.10,.0005)],16)
# eye stalks
EY={}
for sd in(1,-1):
    e=cat([(1.85,sd*.085,1.45),(1.875,sd*.115,1.62),(1.915,sd*.17,1.80),(1.965,sd*.235,1.98),(2.03,sd*.30,2.14),(2.10,sd*.355,2.265)],9); n=len(e)
    r=[.036-.017*i/(n-1)+.0012*math.sin(i*1.9+sd) for i in range(n)]; b.tube('black',e,r,14,uvs=1.3)
    b.lathe('black',(1.85,sd*.085,1.465),(.1,sd*.12,1),[(-.012,.055),(.0,.062),(.01,.058),(.018,.045),(.03,.037)],20)
    ax=(V((.78,sd*.12,.62))).normalized(); c=V(e[-1])+ax*.012
    b.lathe('soot',c,ax,[(-.035,.012),(-.02,.032),(.005,.052),(.03,.062),(.055,.065),(.062,.062),(.060,.050),(.045,.044),(.02,.030),(.008,.0005)],24)
    up=V((-.4,0,1)).normalized(); b.box('soot',c+ax*.045+up*.075,(.022,.022,.03)); EY[sd]=c+ax*.07
    cl=cat([tuple(c+ax*.045+up*.095),tuple(c+V((-.05,-sd*.02,.05))),(1.96,sd*.255,2.09),(1.88,sd*.17,1.84),(1.80,sd*.10,1.60),(1.77,sd*.08,1.49),(1.68,sd*.05,1.44)],7); b.tube('pipe',cl,.0042,5)
    rn=cat([(1.72,sd*.07,1.45),(1.45,sd*.13,1.24),(1.15,sd*.18,1.18),(.88,sd*.20,1.26),(.68,sd*.20,1.385),(.45,sd*.20,1.30)],8); b.tube('strap',rn,.0055,5)
b.tube('strap',[tuple(cowl(-.55+1.1*q,.99)+V((.05+.35*math.sin(pi*q),0,-.18*math.sin(pi*q)))) for q in np.linspace(0,1,30)],.004,4)
# ---------- running gear
WR=.33; WY=.68; WH={'FL':(1.2,WY),'FR':(1.2,-WY),'RL':(-1.2,WY-.04),'RR':(-1.2,-WY+.04)}
for sd in(1,-1):
    x,y=1.2,sd*WY; arc=np.radians(np.linspace(8,186,40)); prof=[(-.135,-.03),(-.13,.0),(-.11,.018),(-.02,.030),(.05,.026),(.115,.006),(.145,-.030),(.150,-.055)]; r0=.385
    def fp(a,o,d): 
        k=1+.10*sm(1.9,3.3,a)+.05*sm(.6,.1,a); return V((x+math.cos(a)*(r0+d)*k,y+sd*o,WR+math.sin(a)*(r0+d)*1.0+.0))
    b.grid('paint',[[fp(a,o,d) for o,d in prof] for a in arc],flip=sd<0); b.grid('paint',[[fp(a,o*.97,d-.008) for o,d in prof] for a in arc],flip=sd>0)
    for o,d,r in((.150,-.055,.010),(-.135,-.03,.008)): b.tube('paint',[fp(a,o,d) for a in arc],r,8)
    G=[[fp(a,-.022,.030),fp(a,-.022,.036),fp(a,.022,.036),fp(a,.022,.028)] for a in arc]; b.grid('black',G,flip=sd<0)
    for a in arc[2::5]: b.rivet('rivet',fp(a,0,.037),(math.cos(a),0,math.sin(a)),.010)
    for a in(1.2,2.3): b.tube('black',[fp(a,-.10,-.02),V((x-.02,sd*.42,.42))],.012,6)
    c=V((1.235,sd*.60,.862)); hl=b # bullet headlight
    b.lathe('paint',c,(1,0,0),[(-.155,.0005),(-.148,.03),(-.12,.068),(-.07,.102),(-.01,.120),(.045,.122)],32); b.lathe('chrome',c,(1,0,0),[(.040,.124),(.055,.130),(.075,.127),(.085,.116),(.082,.108)],32); b.lathe('reflect',c,(1,0,0),[(.080,.108),(.03,.075),(.0,.03),(-.005,.0005)],28); b.lathe('lamp',c,(1,0,0),[(.0,.02),(.03,.022),(.045,.012),(.047,.0005)],14); b.lathe('glass',c,(1,0,0),[(.080,.110),(.098,.075),(.106,.035),(.108,.0005)],28)
    b.lathe('chrome',c-V((.0,0,.115)),(0,0,-1),[(0,.03),(.03,.022),(.05,.035),(.055,.0005)],14)
for z in(.25,.375): b.tube('black',[(1.32,-.42,z),(1.32,.42,z)],.030,12)
for sd in(1,-1):
    b.box('black',(1.32,sd*.40,.32),(.05,.05,.24)); 
    for z in(.25,.375): b.box('rivet',(1.26,sd*.47,z),(.14,.045,.05),bev=.01); b.lathe('rivet',(1.32,sd*.44,z),(0,sd,0),[(0,.026),(.04,.024),(.05,.0005)],12)
    b.tube('black',[(1.2,sd*.50,.24),(1.2,sd*.50,.44)],.022,8); b.tube('black',[(1.2,sd*.5,.33),(1.2,sd*.62,.33)],.03,10)
    b.tube('black',[(-1.0,sd*.28,.27),(1.35,sd*.24,.27)],.03,8)
b.box('black',(-.05,0,.30),(1.9,.9,.025)); b.tube('rivet',[(1.36,-.36,.31),(1.36,.36,.31)],.012,6); b.tube('black',[(1.56,-.26,.24),(1.56,.26,.24)],.018,8)
b.tube('black',[(-1.2,-.6,.33),(-1.2,.6,.33)],.045,10)
# ---------- cab: posts, mirror, lamp, seats, dash
for sd in(1,-1): b.tube('black',[P(3,.60,sd,-.012),cowl(sd*.50,.97)+V((-.01,0,0))],.016,8)
m0=P(4,1,1)+V((-.05,0,-.02)); b.tube('chrome',[m0,m0+V((-.02,0,-.13))],.006,6); b.box('chrome',m0+V((-.03,0,-.16)),(.022,.20,.055),bev=.010); b.box('reflect',m0+V((-.044,0,-.16)),(.004,.18,.042),bev=.002)
l0=P(2,.52,-1,-.02); b.lathe('rivet',l0+V((0,.06,-.09)),(.5,.2,-.6),[(-.05,.012),(-.02,.018),(.03,.042),(.035,.04)],14); b.lathe('lamp',l0+V((0,.06,-.09)),(.5,.2,-.6),[(.028,.036),(.036,.0005)],12)
def cushion(c,sz,rot=0,m='leather'):
    X,Y,Z=sz; Rm=Matrix.Rotation(rot,3,'Y'); G=[]
    for i in range(15):
        u=i/14*2-1; row=[]
        for j in range(25):
            v=j/24*2-1; e=(max(0,1-abs(u)**6)*max(0,1-abs(v)**10))**.35; row.append(V(c)+Rm@V((u*X/2,v*Y/2,Z*(-.5+e*(.8+.2*abs(math.sin((j/24)*4*pi))**.4)))))
        G.append(row)
    b.grid(m,G,[[(q.y*2.5,(q.x+q.z)*2.5) for q in r] for r in G]); b.box('floor',V(c)-Rm@V((0,0,Z*.5+.02)),(X*.98,Y*.98,.05),Rm)
b.box('wood',(-.45,0,.47),(2.3,1.15,.03))
for y in(.30,-.30): cushion((-.02,y,.86),(.42,.46,.13)); cushion((-.27,y,1.12),(.50,.44,.11),-1.32); b.box('wood',(-.02,y,.64),(.34,.38,.30))
cushion((-1.25,-.40,.86),(1.1,.42,.15)); cushion((-1.80,0,.88),(.42,1.0,.15)); cushion((-1.95,0,1.16),(.44,1.0,.12),-1.3); b.box('wood',(-1.35,-.38,.64),(1.2,.42,.32))
b.box('wood',(.50,0,1.22),(.045,1.10,.17),Matrix.Rotation(-.25,3,'Y'),.02)
for y in(.38,.28,.18,-.1,-.25): b.lathe('brass',(.475,y,1.22),(-1,0,.25),[(0,.036),(.016,.038),(.02,.03)],18); b.lathe('glass',(.475,y,1.22),(-1,0,.25),[(.012,.031),(.016,.0005)],14)
b.tube('black',[(.56,.28,1.10),(.36,.28,1.28)],.02,8); b.tube('chrome',[(.22,.02,.50),(.20,.02,.80),(.14,.02,.98)],.009,8); b.lathe('rivet',(.14,.02,.98),(0,0,1),[(-.025,.002),(-.015,.02),(0,.027),(.015,.02),(.025,.0005)],12)
LN=[(-.55,-.1,2.0),(-1.55,.1,1.85)]
for x,y,z in LN: b.tube('black',[(x,y,z+.3),(x,y,z+.09)],.006,5); b.lathe('jar',(x,y,z),(0,0,1),[(-.08,.028),(-.04,.046),(.02,.046),(.06,.026),(.065,.0005)],14); b.lathe('black',(x,y,z),(0,0,1),[(.05,.05),(.075,.052),(.10,.012),(.11,.0005)],14)
# ---------- roof platform
X0,X1,Y0,Z0=-1.45,-.25,.52,2.60; px=(X0+X1)/2
b.box('black',(px,0,Z0),(X1-X0,2*Y0,.028)); b.box('floor',(px,0,Z0-.03),(X1-X0-.06,2*Y0-.06,.03))
for i in range(9): b.box('wood',(X0+.03+(X1-X0-.06)*(i+.5)/9,0,Z0+.02),((X1-X0-.06)/9-.01,2*Y0-.05,.014),bev=.003)
def rect(z,e,x0=X0,x1=X1): return [(x1+e,Y0+e,z),(x0-e,Y0+e,z),(x0-e,-Y0-e,z),(x1+e,-Y0-e,z)]
ZT=3.10
for q,r,m in((rect(Z0,.0),.016,'black'),(rect(ZT,.035),.017,'black')):
    for i in range(4): b.tube(m,[q[i],q[(i+1)%4]],r,8)
    for p in q: b.lathe(m,p,(0,0,1),[(-r,.001),(0,r*1.05),(r,.001)],8)
def bstrap(x,y,nx,ny,w=.030):
    G=[];S=V((-ny,nx,0)).normalized();n=V((nx,ny,0)).normalized()
    for k in np.linspace(0,1,14): z=Z0+(ZT-Z0)*k; o=.035*k+.075*max(0,math.sin(pi*k))**1.1; p=V((x,y,z))+n*o; G.append([p-S*w/2,p-S*w/2+n*.006,p+S*w/2+n*.006,p+S*w/2])
    b.grid('black',G,close_v=True,flip=True); b.rivet('rivet',V((x,y,Z0+.03))+n*.02,n,.009)
for k in range(5):
    x=X0+.10+(X1-X0-.2)*k/4
    for sd in(1,-1): 
        if not(sd>0 and k==3 and False): bstrap(x,sd*Y0,0,sd)
for k in range(4):
    y=-Y0+.12+(2*Y0-.24)*k/3
    for sx,x in((1,X1),(-1,X0)): bstrap(x,y,sx,0)
for sx,x in((1,X1),(-1,X0)):
    for sd in(1,-1): bstrap(x,sd*Y0,sx*.7,sd*.7,.024)
q=rect(Z0+.10,.055); [b.tube('black',[q[i],q[(i+1)%4]],.0045,5) for i in range(4)]
LAMPS=[]
for sx,x in((1,X1),(-1,X0)):
    for sd in(1,-1):
        z=Z0
        def surf(x,y):
            for zz in np.arange(Z0,1.6,-.02):
                d=V((x,0,zz))-C; r=math.hypot(d.x,d.z); s=(math.degrees(math.atan2(d.z,d.x)-A0))%360
                if r<rad(s) and r>rad(s+360) and abs(y)<H(s,(r-rad(s+360))/(rad(s)-rad(s+360))): return zz
            return 1.6
        yy=sd*(Y0-.03); b.tube('black',[(x-sx*.03,yy,Z0),(x-sx*.03,yy,surf(x-sx*.03,yy)-.02)],.013,8)
        o=V((x,sd*Y0,Z0+.01)); d=V((sx*.8,sd*.6,0)).normalized(); sc_=cat([tuple(o),tuple(o+d*.05+V((0,0,.05))),tuple(o+d*.12+V((0,0,.085))),tuple(o+d*.17+V((0,0,.05))),tuple(o+d*.165+V((0,0,.02)))],7); b.tube('black',sc_,.0065,6)
        cu=[o+d*(.055+.022*math.cos(a)*(1-a/9))+V((0,0,.028+.022*math.sin(a)*(1-a/9))) for a in np.linspace(0,7,22)]; b.tube('black',cu,.0045,5)
        c=o+d*.165+V((0,0,-.015)); LAMPS.append(c-V((0,0,.05))); b.lathe('black',c,(0,0,1),[(-.012,.046),(.0,.048),(.018,.042),(.03,.018),(.036,.0005)],16); b.lathe('jar',c,(0,0,-1),[(.010,.036),(.03,.038),(.085,.036),(.108,.024),(.115,.0005)],16)
        for a in range(4): t=a*pi/2+.4; b.tube('black',[c+V((.041*math.cos(t),.041*math.sin(t),-.01)),c+V((.041*math.cos(t),.041*math.sin(t),-.09))],.002,3)
        b.torus('black',c-V((0,0,.055)),(0,0,1),.041,.0022,16,4)
# searchlight on the rear right corner
c=V((X0+.03,-Y0-.0,3.46)); ax=V((.93,-.36,.08)).normalized(); ax2=ax.cross(V((0,0,1))).normalized()
b.lathe('tank',c,ax,[(-.20,.0005),(-.195,.04),(-.17,.095),(-.11,.150),(-.03,.180),(.06,.188),(.09,.192)],32); b.lathe('rivet',c,ax,[(.085,.194),(.095,.202),(.115,.202),(.125,.192),(.122,.182)],32); b.lathe('reflect',c,ax,[(.118,.182),(.06,.13),(.02,.06),(.012,.0005)],28); b.lathe('glass',c,ax,[(.118,.183),(.135,.10),(.140,.0005)],28)
for q in(1,-1): b.tube('black',cat([tuple(c+ax2*q*.205),tuple(c+ax2*q*.215-V((0,0,.12))),tuple(c+ax2*q*.14-V((0,0,.24))),tuple(V((c.x,c.y,ZT+.05)))],6),.013,6); b.lathe('rivet',c+ax2*q*.19,ax2*q,[(0,.02),(.03,.018),(.035,.0005)],10)
b.tube('black',[(c.x,c.y,ZT-.02),(c.x,c.y,ZT+.07)],.022,8)
b.tube('soot',cat([tuple(c-ax*.14-V((0,0,.12))),(X0-.12,-Y0-.10,3.05),(X0-.06,-Y0-.12,2.7),(X0+.10,-Y0-.22,2.35),(X0+.18,-.86,1.95)],8),.007,5)
# ladder on the left
def side(x,z): # shell y at x,z
    d=V((x,0,z))-C; r=math.hypot(d.x,d.z); s=(math.degrees(math.atan2(d.z,d.x)-A0))%360; 
    if r>=rad(s): return 0
    return H(s,max(0,(r-rad(s+360))/(rad(s)-rad(s+360))))
rl=[]
for x in(-.52,-.24): p=cat([(x,Y0+.02,Z0+.02),(x,Y0+.13,Z0-.05),(x,.82,2.32),(x,.96,2.05)],8); b.tube('black',p,.012,8); rl.append(p)
for i in(12,18,-1): b.tube('black',[rl[0][i],rl[1][i]],.011,8)
body_obs=b.make('body')
k=B(); KN=[]
for i in range(8):
    for sd in(1,-1): KN.append(V((X0+.09+(X1-X0-.18)*i/7,sd*(Y0-.035),Z0-.05)))
for i in range(6):
    for x in(X0+.035,X1-.035): KN.append(V((x,-Y0+.14+(2*Y0-.28)*i/5,Z0-.05)))
for p in KN: k.lathe('bulb',p,(0,0,-1),[(-.018,.012),(-.008,.013),(.004,.018),(.020,.027),(.036,.027),(.048,.016),(.052,.0005)],10)
n=len(k.p['bulb'][0])//len(KN); k.p['bulb'][2]=[((i//n+.5)/len(KN),.5) for i in range(len(k.p['bulb'][0]))]; k.make('knobs')
def wheel(name,x,y):
    e=bpy.data.objects.new('wheel_'+name,None); sc.collection.objects.link(e); e.location=(x,y,WR); sd=1 if y>0 else -1; w=B(); a=(0,sd,0)
    w.lathe('rubber',(0,0,0),a,[(-.055,.200),(-.078,.218),(-.086,.250),(-.084,.280),(-.074,.306),(-.060,.318),(-.050,.321),(.050,.321),(.060,.318),(.074,.306),(.084,.280),(.086,.250),(.082,.236),(.080,.222),(.066,.200)],56)
    for i in range(60):
        t=2*pi*i/60
        for o,ph,sk in((-.056,0,.25),(-.019,.5,0),(.019,0,0),(.056,.5,-.25)): t2=t+ph*2*pi/60; w.box('rubber',(math.cos(t2)*.324,o,math.sin(t2)*.324),(.013,.031,.026),Matrix.Rotation(-t2,3,'Y')@Matrix.Rotation(sk,3,'X'),.002)
    w.lathe('rim',(0,0,0),a,[(-.06,.205),(-.045,.188),(.0,.180),(.050,.188),(.062,.206),(.070,.208),(.070,.200),(.050,.178),(.022,.168),(.014,.150),(.030,.118),(.040,.098),(.036,.080),(.036,.036)],44)
    for i in range(16): # slots around the disc
        t=2*pi*i/16; w.box('soot',(math.cos(t)*.150,sd*.021,math.sin(t)*.150),(.012,.010,.034),Matrix.Rotation(-t,3,'Y'),.003)
    w.lathe('rim',(0,0,0),a,[(.034,.050),(.060,.045),(.072,.034),(.076,.0005)],20)
    for i in range(5): t=2*pi*i/5; w.lathe('rivet',(math.cos(t)*.078,sd*.036,math.sin(t)*.078),a,[(0,.013),(.016,.011),(.020,.0005)],6)
    w.tube('rivet',[(.17,sd*.03,.05),(.185,sd*.075,.055)],.004,5)
    w.make('wheel_'+name,parent=e)
for nme,(x,y) in WH.items(): wheel(nme,x,y)
st=bpy.data.objects.new('steer',None); sc.collection.objects.link(st); st.location=(.34,.28,1.30); w=B(); w.torus('paint',(0,0,0),(0,0,1),.19,.013,36,8); w.lathe('paint',(0,0,0),(0,0,1),[(-.02,.03),(.015,.035),(.022,.0005)],14)
for i in range(3): t=2*pi*i/3+.5; w.tube('paint',[(0,0,0),(math.cos(t)*.19,math.sin(t)*.19,0)],.008,6)
st.rotation_mode='QUATERNION'; st.rotation_quaternion=V((0,0,1)).rotation_difference(V((-.75,0,.66)).normalized()); w.make('steer',parent=st)
def emp(n,p): e=bpy.data.objects.new(n,None); sc.collection.objects.link(e); e.location=p
emp('eye_L',EY[1]);emp('eye_R',EY[-1]);emp('head_L',(1.34,.60,.862));emp('head_R',(1.34,-.60,.862));emp('neck_light',(1.63,0,1.28));emp('spot',c+ax*.16)
for i,p in enumerate(LAMPS): emp(f'jar_{i}',p)
allm=[o for o in sc.objects if o.type=='MESH']
for o in allm:
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(50),keep_sharp_edges=True)
bpy.context.view_layer.update(); mn=V((9,9,9));mx=-mn;tri=0
for o in allm:
    for v in o.data.vertices: q=o.matrix_world@v.co; mn=V(map(min,mn,q));mx=V(map(max,mx,q))
    tri+=sum(len(p.vertices)-2 for p in o.data.polygons)
print('SIZE L %.2f W %.2f H %.2f minz %.3f tris %d'%(mx.x-mn.x,mx.y-mn.y,mx.z-mn.z,mn.z,tri))
bpy.ops.wm.save_as_mainfile(filepath=__import__('os').path.abspath('out/snail_raw.blend'))
