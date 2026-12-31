# The Nautilus (Sean Orlando, Christopher Bently, Five Ton Crane, 2011): a riveted submarine on an airport tug, 25 ft long. +x forward, +y left, +z up, metres, 0 = middle of the hull on the ground.
# Sizes: read off the side view 08 (camera 5.8 m away, eye at the belt line, 0.99 m up), widths from the front view 05, canopy from 17.
from kit import *
random.seed(20)
for n_,kw in dict(nauhull=dict(tex='nauhull_c.jpg',nor='nauhull_n.jpg',rough=.40,metal=.82),nauteal=dict(tex='nauhull_c.jpg',nor='nauhull_n.jpg',rough=.46,metal=.55),nauriv=dict(rough=.34,metal=.85),naudark=dict(rough=.72,metal=.4),naubrass=dict(rough=.34,metal=.75),nauiris=dict(rough=.35,metal=.85),naupane=dict(rough=.08,metal=.1),nauglass=dict(rough=.06,metal=.1),naulens=dict(rough=.2),nauled=dict(rough=.4),naulamp=dict(rough=.3),naucanv=dict(tex='naucanv_c.jpg',rough=.95),nauwood=dict(tex='nauwood_c.jpg',rough=.6),naurub=dict(rough=.85)).items(): M[n_]=mat(n_,(1,1,1),**kw)
D0,F_=5.8,1152.
X=lambda px,y=0:(800-px)*(D0-y)/F_
Z=lambda py,y=0:.99+(600-py)*(D0-y)/F_
_c=cat
cat=lambda P,n:[V(q) for q in _c(P,n)]
pch=lambda xs,ys:(lambda f,a,b:(lambda x:float(f(min(b,max(a,x))))))(PchipInterpolator(*zip(*sorted(zip(xs,ys)))),min(xs),max(xs))
def row(P): # [(px,py,y)] -> y(x), z(x)
    xs=[X(a,y) for a,b,y in P]; return pch(xs,[y for _,_,y in P]),pch(xs,[Z(b,y) for _,b,y in P])
def YB(px): t=(800-px)/622 if px<800 else (px-800)/660; return .085+1.125*(1-t**(1.75 if px<800 else 1.6))
PX=[178,230,285,340,400,460,540,640,720,800,880,950,1040,1125,1200,1300,1380,1455]
Az=pch([178,270,400,540,640,740,830,950,1125,1300,1400,1455],[583,530,468,430,407,400,400,405,430,500,545,574]); Kz=pch([178,230,300,360,430,520,650,930,1100,1200,1300,1400,1455],[655,700,745,790,822,832,834,834,822,785,732,672,645])
A=row([(p,Az(p),.05+YB(p)*.765-.03) for p in PX]); B1=row([(p,600,YB(p)) for p in PX]); B2=row([(p,640,YB(p)-.005) for p in PX]); K=row([(p,Kz(p),.03+YB(p)*.90) for p in PX])
Tz=pch([178,250,330,410,485,600,700,800,900,1000,1170,1300,1400,1455],[574,505,432,378,338,322,318,322,336,352,408,488,546,570]); Ty=pch([178,250,330,410,485,600,700,800,900,1000,1100,1170,1300,1400,1455],[.05,.09,.14,.19,.25,.48,.62,.70,.68,.60,.50,.40,.17,.07,.05])
T=row([(p,Tz(p),Ty(p)) for p in [178,215,250,290,330,370,410,450,485,540,600,650,700,800,900,1000,1100,1170,1300,1400,1455]])
XF,XT=X(178,.06),X(1455,.06)
P3=lambda R,x,s=1:V((x,s*R[0](x),R[1](x)))
def surfY(x,z): # half width of the hull at height z
    q=sorted([(R[1](x),R[0](x)) for R in(K,B2,B1,A,T)]); 
    for (a,ya),(b,yb) in zip(q,q[1:]):
        if a<=z<=b: 
            t=(z-a)/max(1e-6,b-a); bulge=.035*math.sin(pi*t)*(1 if b-a>.3 else 0)*min(1,ya/.6); return ya+(yb-ya)*t+bulge
    return q[-1][1] if z>q[-1][0] else q[0][1]
b=H(); RV=(.47,.42,.36); nr=0
def rivets(P,ref,gap=.074,r=.0098,tint=RV): # a row of round heads along P, standing away from ref(p)
    global nr
    P=[V(p) for p in P]; L=[0]
    for a,c in zip(P,P[1:]): L.append(L[-1]+(c-a).length)
    k=int(L[-1]/gap); t0=b.tint; b.tint=tint
    if k<1: return
    for i in range(k):
        d=(i+.5)/k*L[-1]; j=min(len(P)-2,max(0,int(np.searchsorted(L,d))-1)); p=P[j].lerp(P[j+1],(d-L[j])/max(1e-6,L[j+1]-L[j])); n=ref(p) if callable(ref) else V(ref); b.rivet('nauriv',p,n,r); nr+=1
    b.tint=t0
def hn(p): # outward from the hull at p
    s=1 if p.y>=0 else -1; e=.02; y=lambda x,z:surfY(x,z); return V((-(y(p.x+e,p.z)-y(p.x-e,p.z))/(2*e),s,-(y(p.x,p.z+e)-y(p.x,p.z-e))/(2*e))) 
def plate(G,ref,tint,m='nauhull',riv=(1,1,1,1),ins=.030,n=None,gap=.074,uvs=1/1.6,lift=0): # one sheet G[i][j] with its own bit of the picture and rivets along its edges (i0,i1,j0,j1)
    ou,ov=rr(0,1),rr(0,1); b.tint=tint; U=[]
    for r in G:
        a=0; q=[]
        for i,p in enumerate(r): a+=0 if i==0 else (p-r[i-1]).length; q.append((ou+(p.x+p.y*.3)*uvs,ov-a*uvs))
        U.append(q)
    n0=len(b.t.get(m,[])); b.sh(m,G,ref,uv=U); nf=n or hn; I,J=len(G),len(G[0])
    if len(b.t[m])-n0==I*J and I>2:
        for i in range(I):
            for j in range(J): k=(.62 if i in(0,I-1) else 1)*(.70 if j in(0,J-1) and J>2 else 1); k=max(.52,k)*rr(.94,1.05); b.t[m][n0+i*J+j]=(tint[0]*k,tint[1]*k*(.985 if k<.8 else 1),tint[2]*k*(1.08 if k<.8 else 1))
    def edge(P,Q): L_=[(q-p).length for p,q in zip(P,Q)]; return [p.lerp(q,min(.45,ins/max(l,1e-6))) for p,q,l in zip(P,Q,L_)]
    if riv[0]: rivets(edge(G[0],G[1]),nf,gap)
    if riv[1]: rivets(edge(G[-1],G[-2]),nf,gap)
    if riv[2]: rivets(edge([r[0] for r in G],[r[1] for r in G]),nf,gap)
    if riv[3]: rivets(edge([r[-1] for r in G],[r[-2] for r in G]),nf,gap)
def band(R0,R1,cuts,s,tints,nv=5,riv=(1,1,1,1),lap=.004,**k): # hull sheets between two lines
    c=[XF]+[X(p,1.0 if 300<p<1300 else .5) for p in cuts]+[XT]
    for i,(x0,x1) in enumerate(zip(c,c[1:])):
        n=max(3,int(abs(x0-x1)/.10)); G=[]
        for q in np.linspace(0,1,n+1):
            x=x0+(x1-x0)*q; z0,z1=R0[1](x),R1[1](x); y0,y1=R0[0](x),R1[0](x); bl=.035*min(1,min(y0,y1)/.6)*(1 if abs(z0-z1)>.3 else abs(z0-z1)/.3)
            G.append([V((x,s*(y0+(y1-y0)*t+bl*math.sin(pi*t)+lap*(i%2)),z0+(z1-z0)*t)) for t in np.linspace(0,1,nv+1)])
        plate(G,(0,0,1.0),tints(i),riv=riv if n>3 else (0,0,1,1),**k)
br=lambda a=.08,c=(.80,.66,.52):(lambda i:(lambda g,w:(c[0]*g,c[1]*g*(1-w*.4),c[2]*g*(1-w)))(rr(1-a,1+a),rr(-.05,.18)))
Q0=0;UPC=[(.47,.43,.39),(.54,.48,.40),(.37,.345,.325),(.50,.45,.38),(.52,.41,.31),(.40,.36,.32),(.50,.365,.27),(.36,.29,.245),(.44,.39,.33)]; LOC=[(.22,.155,.08),(.36,.225,.065),(.115,.085,.065),(.20,.155,.105),(.25,.20,.14),(.20,.165,.125),(.17,.14,.115),(.27,.22,.16),(.31,.25,.19),(.28,.23,.18)]
zn=lambda C,k=1:(lambda i:tuple(v*rr(.95,1.05)*k for v in C[i%len(C)]))
for s in(1,-1):
    band(T,A,[330,455,575,700,800,905,1010,1115,1250],s,br(.05,(.84,.81,.76)),nv=4)
    band(A,B1,[285,400,512,638,828,945,1128,1290],s,zn(UPC))
    band(B2,K,[290,425,540,650,790,930,1105,1172,1297],s,zn(LOC))
    # belt: a channel with two bars of light, front and rear
    for x0,x1 in((X(180,.1),X(400,.8)),(X(1145,.9),XT)):
        XX=np.linspace(x0,x1,22); f=lambda x,t,o:V((x,s*(surfY(x,lerp(B2[1](x),B1[1](x),t))+o),lerp(B2[1](x),B1[1](x),t)))
        b.tint=(.34,.28,.23); b.sh('nauhull',[[f(x,0,.0),f(x,.03,-.035),f(x,.97,-.035),f(x,1,.0)] for x in XX],(0,0,.95),uv=[[(x/1.6,t) for t in(0,.02,.12,.14)] for x in XX],smooth=False)
        for q0,q1 in((.12,.44),(.56,.88)): b.tint=(.5,.4,1.); b.sh('nauled',[[f(x,q0,-.030),f(x,(q0+q1)/2,-.018),f(x,q1,-.030)] for x in XX],(0,0,.95),uv=[[(0,t) for t in(0,.5,1)] for x in XX])
        b.tint=(.60,.50,.40); b.rod([f(x,.5,-.012) for x in XX],.010,m='nauhull',n=5); b.rod([f(x,1.,.004) for x in XX],.011,m='nauhull',n=5); b.rod([f(x,0.,.004) for x in XX],.011,m='nauhull',n=5)
    XX=np.linspace(X(395,.8),X(1150,.9),16); b.tint=(.45,.36,.28); b.sh('nauhull',[[V((x,s*B2[0](x),B2[1](x))),V((x,s*B1[0](x),B1[1](x)))] for x in XX],(0,0,.95),uv=[[(x,0),(x,.1)] for x in XX])
    # rolled edge where the light shoulder meets the side
    b.tint=(.72,.62,.50); b.rod([P3(A,x,s)+V((0,s*.004,.002)) for x in np.linspace(XF,XT,70)],.013,m='nauhull',n=6); b.rod([P3(K,x,s) for x in np.linspace(XF,XT,60)],.012,m='nauhull',n=5)
# bottom: folds down from the lower edge to a keel in the middle
KB=lambda x:max(.045,.99-(.99-K[1](x))*5.8/(5.8-K[0](x)*1.0)+.01)
for s in(1,-1):
    c=[XF,1.9,.9,-.2,-1.3,-2.3,XT]
    for x0,x1 in zip(c,c[1:]): plate([[V((x,s*K[0](x)*(1-t),lerp(K[1](x),KB(x),t))) for t in(0,.5,1)] for x in np.linspace(x0,x1,7)],(.0,0,1.6),br(.1,(.34,.28,.21))(0),n=V((0,s*.6,-1)),riv=(1,1,1,0) if abs(x0+x1)>2.4 else (0,0,1,0))
b.tint=(.5,.42,.34)
for R_,x,q in(((T,A,B1,B2,K),XF,1),((T,A,B1,B2,K),XT,-1)): pts=[P3(r,x,1) for r in R_]+[P3(r,x,-1) for r in reversed(R_)]+[V((x,0,KB(x)))]*0; b.fan('nauhull',pts,(0,0,1))
# ================================================================ the eye: a raised frame round the big round door, drawn out along the belt
DC=V((.04,0,.86)); DY=1.255
up_=pch([-1.62,-1.28,-.96,-.74,-.58,-.35,-.1,0,.1,.35,.58,.74,.96,1.28,1.62],[.165,.185,.23,.32,.44,.645,.735,.745,.735,.645,.44,.32,.23,.185,.165]); lo_=pch([-1.62,-1.28,-.96,-.74,-.58,-.35,-.1,0,.1,.35,.58,.74,.96,1.28,1.62],[-.04,.065*-1,-.14,-.29,-.43,-.60,-.675,-.68,-.675,-.60,-.43,-.29,-.14,-.065,-.04])
def ray(a): # distance to the outline
    c,s_=math.cos(a),math.sin(a); lo,hi=.60,2.2
    for _ in range(26):
        m=(lo+hi)/2; x,z=c*m,s_*m; ok=abs(x)<1.62 and lo_(x)<=z<=up_(x)
        if ok: lo=m
        else: hi=m
    return lo
AN=sorted(set([round(a,4) for a in np.linspace(0,2*pi,73)[:-1]]+[round(k+d,4)%(2*pi) for k in(0,pi) for d in(-.13,-.10,-.075,-.05,-.03,.03,.05,.075,.10,.13,.16,.20)])); RY=[ray(a) for a in AN]
def fy(x,z): r=math.hypot(x-DC.x,z-DC.z); k=min(1,max(0,(1.10-r)/.42)); k=k*k*(3-2*k); return lerp(surfY(x,min(max(z,K[1](x)),2))+.022,DY,k)
for s in(1,-1):
    G=[];W_=[]
    for a,R_ in zip(AN+AN[:1],RY+RY[:1]):
        c,sn=math.cos(a),math.sin(a); r_=[]
        for t in(0,.12,.3,.5,.72,.88,1): r=lerp(.625,R_,t); x,z=DC.x+c*r,max(.075,DC.z+sn*r); r_.append(V((x,s*fy(x,z),z)))
        G.append(r_); x,z=r_[-1].x,r_[-1].z; W_.append([r_[-1],V((x,s*(surfY(x,z)-.02),z))])
    b.tint=(.33,.25,.185); ou=rr(0,1); b.sh('nauhull',G,(0,0,.9),uv=[[(ou+p.x/1.6,p.z/1.6) for p in r] for r in G]); b.sh('nauhull',W_,(DC.x,0,DC.z),uv=[[(i*.03,0),(i*.03,.05)] for i in range(len(W_))],smooth=False)
    nn=lambda p:V((p.x*.0,s,0)); rivets([r[-1].lerp(r[-2],min(.4,.028/max(1e-6,(r[-1]-r[-2]).length))) for r in G],hn,.070); 
    # inner wall of the round opening and the door in it
    cy=lambda y:V((DC.x,s*y,DC.z)); ax_=(0,s,0)
    b.tint=(.30,.25,.21); b.lathe('nauhull',cy(DY-.10),ax_,[(0,.60),(.10,.612),(.112,.625),(.10,.640)],56)
    b.tint=(.055,.06,.068); b.lathe('naudark',cy(DY-.03),ax_,[(-.05,.600),(.02,.600),(.034,.588),(.040,.55),(.052,.545),(.060,.50),(.060,.455),(.050,.445),(.045,.40),(.052,.392)],64)
    for i in range(24): a=i*pi/12+.13; b.rivet('nauriv',cy(DY+.012)+V((math.cos(a)*.572,0,math.sin(a)*.572)),ax_,.010)
    b.tint=(.86,.62,.30); b.lathe('naubrass',cy(DY-.03),ax_,[(.045,.402),(.066,.398),(.070,.385),(.062,.374),(.030,.372)],64)
    # port side: twelve brass blades that open and close; starboard: plain glass in a brass ring
    if s>0: b.tint=(.86,.64,.32); b.sh('nauiris',[[cy(DY+.004)+V((x*.374,0,z*.374)) for z in(-1,1)] for x in(-1,1)],(0,0,.86),uv=[[(x,z) for z in(-1,1)] for x in(-1,1)])
    else: b.tint=(.86,.62,.30); b.lathe('naubrass',cy(DY-.01),ax_,[(0,.375),(.014,.36),(.012,.33),(0,.325)],56); b.tint=(.05,.045,.035); b.lathe('naupane',cy(DY-.012),ax_,[(0,.33),(.012,.2),(.016,0)],40)
    # two long hinges forward, lock with its red light aft
    for z in(.20,-.20):
        b.tint=(.17,.15,.13); hx=DC.x+.60; b.box('naudark',(hx+.02,s*(DY+.045),DC.z+z),(.26,.045,.055),bev=.012); b.box('naudark',(hx-.13,s*(DY+.045),DC.z+z*.92),(.10,.04,.09),bev=.012); b.lathe('naudark',(hx+.03,s*(DY+.052),DC.z+z-.06),(0,0,1),[(0,0),(0,.026),(.12,.026),(.12,0)],12); [b.rivet('nauriv',(hx+dx,s*(DY+.068),DC.z+z),ax_,.012) for dx in(.12,-.05,-.13)]
        b.rod([V((hx-.12,s*(DY+.05),DC.z+z)),V((hx-.20,s*(DY+.075),DC.z+z*1.35)),V((hx-.32,s*(DY+.055),DC.z+z*1.75))],[.018,.014,.006],m='naudark',n=7)
    b.tint=(.20,.18,.16); b.box('naudark',(DC.x+.70,s*(DY+.02),DC.z),(.10,.05,.17),bev=.01); lx=DC.x-.74; b.box('naudark',(lx,s*(DY+.012),DC.z-.02),(.25,.05,.15),bev=.012); b.tint=(1.,.05,.03); b.box('nauled',(lx-.03,s*(DY+.034),DC.z-.02),(.07,.02,.07),bev=.004); b.tint=(.55,.50,.44); b.rod([V((lx+.10,s*(DY+.05),DC.z-.02)),V((lx+.22,s*(DY+.06),DC.z-.005)),V((lx+.27,s*(DY+.05),DC.z+.02))],.012,m='nauriv',n=7)
    # portholes fore and aft
    for px,py in((492,503),(1080,495)):
        y0=1.0; x,z=X(px,y0),Z(py,y0); n=hn(V((x,s,z))).normalized(); o=V((x,s*surfY(x,z),z)); b.tint=(.20,.18,.16); b.lathe('naudark',o,n,[(-.02,.118),(.018,.115),(.026,.10),(.024,.086)],28); b.tint=(.80,.62,.36); b.lathe('naubrass',o,n,[(.02,.088),(.036,.080),(.036,.062),(.022,.056)],28); b.tint=(.95,.90,.78); b.lathe('naulens',o,n,[(.020,.058),(.030,.035),(.034,0)],22); b.tint=RV; w=n.orthogonal().normalized(); v_=n.cross(w); [b.rivet('nauriv',o+n*.022+(w*math.cos(a)+v_*math.sin(a))*.102,n,.007) for a in np.linspace(0,2*pi,8,endpoint=False)]
# ================================================================ conning tower: teal upper part over a brown skirt with a scalloped hem and slots of light
wd=pch([X(p,.4) for p in(497,540,600,700,800,900)],[.17,.32,.46,.63,.71,.735]); wt=pch([X(p,.3) for p in(520,590,640,690,800,895)],[.125,.30,.36,.45,.60,.71]); zt=pch([X(p,.3) for p in(520,528,590,640,690,800,898)],[Z(p,.35) for p in(128,127,131,165,200,247,322)]); zd=Z(304,.6); sk=pch([X(p,.6) for p in(478,500,530,570,650,720,800,860,905)],[Z(p,.75) for p in(338,365,384,391,392,388,367,350,338)])
TX0,TX1=X(500,.2),X(895,.6); slope=lambda t:lerp(0,-.13,t) # the front edge leans back
def tw(x,t): z1=zt(x-0); a=V((x,wd(x),zd)); c=V((x,wt(x),z1)); return a.lerp(c,t)
FE=[V((lerp(X(494,.17),X(525,.13),t),lerp(.17,.125,t),lerp(zd,zt(X(525,.13)),t))) for t in np.linspace(0,1,7)] # front edge
TL=(.215,.285,.305)
OV=(X(548,.38),Z(246,.38)); ORX,ORZ=.165,.238
def side_pt(x,z,s=1): z1=zt(x); t=(z-zd)/max(.05,z1-zd); return V((x,s*lerp(wd(x),wt(x),min(1,max(0,t))),z))
tn=lambda p:V((.45 if p.x>.8 else .15,1 if p.y>0 else -1,.35)).normalized()
for s in(1,-1):
    cx=[X(p,.4) for p in(598,680,790,895)]
    # first sheet, with the oval window cut out of it
    x1=cx[0]; pol=[FE[0],V((x1,wd(x1),zd)),V((x1,wt(x1),zt(x1))),FE[-1]]; N_=48; Gr=[]
    o=V((OV[0],0,OV[1])); po=[(p.x-o.x,p.z-o.z) for p in pol]; ang_=sorted([2*pi*i/N_ for i in range(N_)]+[math.atan2(q[1],q[0])%(2*pi) for q in po])
    for a in ang_+ang_[:1]:
        d=(math.cos(a),math.sin(a)); best=9
        for p,q in zip(po,po[1:]+po[:1]):
            e=(q[0]-p[0],q[1]-p[1]); det=d[0]*-e[1]+e[0]*d[1]
            if abs(det)<1e-9: continue
            k=(p[0]*-e[1]+e[0]*p[1])/det; mm=(d[0]*p[1]-d[1]*p[0])/det
            if k>0 and -1e-6<=mm<=1+1e-6: best=min(best,k)
        rin=1/math.sqrt((d[0]/ORX)**2+(d[1]/ORZ)**2); r_=[]
        for t in(0,.35,.7,1):
            r=lerp(min(rin,best),best,t); x,z=o.x+d[0]*r,o.z+d[1]*r; fx=lerp(FE[0].x,FE[-1].x,min(1,max(0,(z-zd)/(FE[-1].z-zd)))); u=min(1,max(0,(fx-x)/max(.01,fx-x1))); tt=min(1,max(0,(z-zd)/(lerp(FE[-1].z,zt(x1),u)-zd))); y=lerp(lerp(.17,.125,tt),lerp(wd(x1),wt(x1),tt),u); r_.append(V((x,s*y,z)))
        Gr.append(r_)
    b.tint=TL; b.sh('nauteal',Gr,(.6,0,2.7),uv=[[(p.x/1.6,p.z/1.6) for p in r] for r in Gr]); rivets([r[-1].lerp(r[-2],.12) for r in Gr],tn,.066); rim=[r[0] for r in Gr]; b.tint=(.16,.16,.16); b.rod(rim,.014,m='naudark',n=6); cW=sum(rim,V())/len(rim)
    b.tint=(.93,.94,.92); b.sh('naulens',[[cW.lerp(p,k)+tn(p)*(.055*(1-k*k)) for k in(0,.3,.6,.85,1)] for p in rim],(.6,0,2.7),uv=[[(0,k) for k in(0,.3,.6,.85,1)] for p in rim])
    for i,(xa,xb) in enumerate(zip(cx,cx[1:])):
        XX=np.linspace(xa,xb,7); g=rr(.92,1.06); plate([[V((p.x,s*p.y,p.z)) for p in(tw(x,t) for t in np.linspace(1,0,5))] for x in XX],(.2,0,2.6),(TL[0]*g,TL[1]*g,TL[2]*g),'nauteal',n=tn,gap=.068)
    b.tint=(.30,.36,.38); TOP=[V((p.x,s*p.y,p.z)) for p in[FE[-1]]+[tw(x,1) for x in np.linspace(X(530,.13),TX1,30)]]; b.rod(TOP,.015,m='nauteal',n=6)
    b.tint=(.20,.22,.23); b.sh('nauteal',[[V((p.x,p.y-s*.03,p.z-.01)),V((p.x,p.y*1.0-s*.03,max(zd-.05,p.z-.55)))] for p in TOP],(.2,s*5,2.6),uv=[[(p.x,0),(p.x,.4)] for p in TOP])
    # skirt
    sx=[X(494,.17),X(545,.4),X(715,.6),X(905,.7)]
    HM,HU=[],[]
    for i,(xa,xb) in enumerate(zip(sx,sx[1:])):
        G=[]
        for x in np.linspace(xa,xb,11):
            z1=max(min(sk(x),zd-.02),A[1](x)); y1=surfY(x,min(z1,T[1](x)))+.03; y0=wd(x) if x<sx[0]-1e-4 else .17; G.append([V((x,s*max(lerp(y0,y1,t**1.1),surfY(x,min(lerp(zd,z1,t),T[1](x)))+.022 if lerp(zd,z1,t)<T[1](x)+.01 else 0),lerp(zd,z1,t))) for t in np.linspace(0,1,7)])
        plate(G,(.3,0,2.0),br(.06,(.42,.335,.25))(0),n=tn,gap=.066,riv=(1,1,1,0))
        HEM=[r[-1] for r in G]
        HM+=HEM if i==0 else HEM[1:]; HU+=[(r[-2]-r[-1]).normalized() for r in(G if i==0 else G[1:])]
    L_=[0]
    for p,q in zip(HM,HM[1:]): L_.append(L_[-1]+(q-p).length)
    at=lambda d:(lambda k,f:(HM[k].lerp(HM[k+1],f),HU[k].lerp(HU[k+1],f)))(*(lambda k:(k,(d-L_[k])/max(1e-6,L_[k+1]-L_[k])))(min(len(HM)-2,max(0,int(np.searchsorted(L_,d))-1))))
    ns=14
    for k in range(ns): # louvres along the hem: a dark frame with the light behind it
        d=(k+.5)/ns*(L_[-1]-.30)+.10; (p,u),(q,w)=at(d-.044),at(d+.044); o_=V((.0,s*.010,.004)); fr=[p+u*.012,q+w*.012,q+w*.058,p+u*.058]; b.tint=(.07,.065,.06); b.fan('naudark',[x+o_ for x in fr],(.3,0,1.9)); c_=sum(fr,V())/4; b.tint=(.8,.86,1.); b.fan('nauled',[c_+(x-c_)*.80+o_*1.35 for x in fr],(.3,0,1.9),uv=[(1,0),(1,0),(1,1),(1,1)])
    # lamp hoods: a five-sided folded hood whose back runs down into the seam of the tower
    o=V((X(604,.45),s*.40,Z(132,.45))); ax_=V((.93,s*.30,.12)).normalized(); w_=V((0,0,1)).cross(ax_).normalized()*s; h_=ax_.cross(w_)*s; h_=V((0,0,1))-ax_*ax_.z; h_.normalize(); w_=h_.cross(ax_).normalized()
    pen=[(0,.155),(.105,.055),(.082,-.085),(-.082,-.085),(-.105,.055)]; r0=[o+ax_*.05+w_*a+h_*c for a,c in pen]; xs=X(603,.4); ys=lambda z:side_pt(xs,z,s); r1=[V((o.x-.17,s*.36,o.z+.03)),V((o.x-.20,s*(.36-.07),o.z-.06)),ys(zt(xs)-.30),ys(zt(xs)-.34),V((o.x-.16,s*(.36+.07),o.z-.05))]
    if s<0: r0=[r0[0],r0[4],r0[3],r0[2],r0[1]]
    b.tint=(.50,.39,.28); G=[r0,[p.lerp(q,.5)+V((0,s*.012,0)) for p,q in zip(r0,r1)],r1]; G=[r+r[:1] for r in G]; b.sh('nauhull',G,sum(r0+r1,V())/10,uv=[[(k*.07,i*.12) for k in range(6)] for i,r in enumerate(G)],smooth=False); b.rod(r0,.008,m='nauhull',n=5,closed=True)
    ci=sum(r0,V())/5; b.tint=(.10,.09,.085); b.sh('naudark',[[r0[k%5],ci.lerp(r0[k%5],.80)-ax_*.035] for k in range(6)],ci+ax_*3,uv=[[(0,0),(0,1)]]*6,smooth=False); b.fan('naudark',[ci.lerp(p,.80)-ax_*.035 for p in r0],ci-ax_*3); b.tint=(1.,.95,.85); b.lathe('naulens',ci-ax_*.032-h_*.012,ax_,[(0,.074),(.022,.05),(.03,0)],20)
# front face of the tower and its cap
b.tint=TL; b.sh('nauteal',[[V((p.x,p.y*k,p.z)) for k in(-1,-.4,.4,1)] for p in FE],(0,0,2.6),uv=[[(k*.1,p.z/1.6) for k in(-1,-.4,.4,1)] for p in FE]); [rivets([V((p.x+.002,s*(p.y-.03),p.z)) for p in FE],(1,0,.1),.066) for s in(1,-1)]
BF=[V((lerp(X(494,.17),X(500,.17),0),0,lerp(zd,T[1](X(494,.17))-.05,t))) for t in(0,.5,1)]; b.tint=(.52,.42,.33); b.sh('nauhull',[[V((p.x,k*.17,p.z)) for k in(-1,0,1)] for p in BF],(0,0,1.8),uv=[[(k*.1,p.z) for k in(-1,0,1)] for p in BF])
XX=np.linspace(XF,XT,48); b.tint=(.40,.34,.28); b.sh('nauhull',[[V((x,T[0](x)*k,T[1](x)-(.035 if x>X(494) else -.012)*(1-abs(k)))) for k in(-1,-.45,0,.45,1)] for x in XX],(0,0,1.),uv=[[(x/1.6,k*.3) for k in(-1,-.45,0,.45,1)] for x in XX])
xe=X(492,.2)
for s in(1,-1):
    XX=np.linspace(XF-.02,xe,13); Q=[]
    for x in XX: t=(XF-.02-x)/(XF-.02-xe); yo=max(T[0](x)*1.03,.055); yi=lerp(.040,.175,t); Q.append((V((x,s*yi,T[1](x)+.012+.050*min(1,t*4))),V((x,s*max(yo,yi+.02),T[1](x)+.014+.012*min(1,t*4)))))
    plate([[p.lerp(q,t) for t in(0,.5,1)] for p,q in Q],(1.5,0,1.0),(.50,.455,.40),n=lambda p:V((.45,.1*s,1))); b.tint=(.45,.38,.31); b.sh('nauhull',[[p,p+V((0,-s*.004,-.085))] for p,q in Q],(1.5,s*9,1.5),uv=[[(p.x,0),(p.x,.05)] for p,q in Q]); b.sh('nauhull',[[q,q+V((0,s*.012,-.05))] for p,q in Q],(1.5,0,1.5),uv=[[(p.x,0),(p.x,.05)] for p,q in Q]); p,q=Q[-1]; b.fan('nauhull',[p,q,q+V((0,0,-.08)),p+V((0,0,-.10))],(xe+3,0,1.8))
# ================================================================ the arch of plates from the bow to the tower, with its six horns; two more under the bow, and the ram
def rs(P,n): # resample a line
    P=[V((X(a),0,Z(c))) for a,c in P]; P=[V(q) for q in cat(P,8)]; L=[0]
    for p,q in zip(P,P[1:]): L.append(L[-1]+(q-p).length)
    return [V([float(it(d,L,[p[i] for p in P])) for i in range(3)]) for d in np.linspace(0,L[-1],n)]
AO=rs([(172,578),(205,508),(240,464),(295,388),(345,302),(420,216),(480,172),(533,136)],37); AI=rs([(200,580),(262,515),(330,452),(395,392),(409,352),(421,298),(462,236),(503,195),(537,176)],37)
wo=lambda i:.040+.022*(i/36); wi=lambda i:lerp(.115,.105,min(1,i/18)); wo=lambda i:.034+.012*(i/36)
for s in(1,-1):
    for i0,i1 in((0,12),(12,24),(24,36)):
        g=br(.08,(.36,.31,.265))(0); plate([[V((p.x,s*lerp(wo(i),wi(i),t),p.z)) for t in(0,.5,1) for p in[AO[i].lerp(AI[i],t)]] for i in range(i0,i1+1)],(AO[18].x-.5,0,AO[18].z-.3),g,n=lambda p:V((0,1 if p.y>0 else -1,.12)),gap=.070)
b.tint=(.50,.42,.34); b.sh('nauhull',[[V((AI[i].x,k*wi(i),AI[i].z)) for k in(-1,0,1)] for i in range(37)],AO[18]+V((3,0,3)),uv=[[(i*.05,k*.08) for k in(-1,0,1)] for i in range(37)]); b.tint=(.40,.34,.28); b.sh('nauhull',[[V((AO[i].x,k*wo(i),AO[i].z)) for k in(-1,0,1)] for i in range(37)],(0,0,1.5),uv=[[(i*.05,k*.05) for k in(-1,0,1)] for i in range(37)])
def horn(p0,p1,tip,w=.072,sag=.10,tint=(.31,.255,.205)): # a folded steel thorn: base from p0 to p1, hollow curved edges running out to the tip
    p0,p1,tip=V(p0),V(p1),V(tip); m=(p0+p1)/2; h=(p1-p0)/2; L=[]; d=(tip-m)
    for t in(0,.12,.26,.42,.60,.78,.92,1):
        k=(1-t)**1.55; c=m+d*t+h*sag*math.sin(pi*t); L.append([c-h*k,c+V((0,w*(1-t)**1.15,0)),c+h*k,c-V((0,w*(1-t)**1.15,0)),c-h*k])
    b.tint=tint; b.sh('nauhull',L,m,uv=[[(j*.05+rr(0,.01),i*.05) for j in range(5)] for i in range(len(L))],smooth=False)
Aq=lambda t:(lambda f:AO[int(f)].lerp(AO[min(36,int(f)+1)],f-int(f)))(max(0,min(35.999,t*36)))
for t0,t1,tp in((.075,.205,(150,527)),(.225,.355,(210,455)),(.375,.505,(262,372)),(.525,.655,(312,277)),(.68,.81,(383,187)),(.855,.975,(475,122))): horn(Aq(t0),Aq(t1),(X(tp[0]),0,Z(tp[1])),sag=-.12)
KL=lambda px:V((X(px),0,KB(X(px))+.03))
horn(KL(196),KL(250),(X(166),0,Z(690)),sag=.12); horn(KL(268),KL(330),(X(243),0,Z(742)),sag=.12)
b.tint=(.42,.34,.26); rz=.955; b.lathe('nauhull',(XF-.02,0,rz),(1,0,0),[(0,.17),(.02,.165),(.05,.12),(.30,.085),(.52,.045),(.71,.004)],14); b.tint=(.42,.35,.29); b.lathe('nauhull',(XF-.03,0,rz),(1,0,0),[(0,.20),(.03,.20),(.035,.16)],14)
def fin4(up): # the four barbs of the ram: up, down and two rounded side plates
    for t0 in(1,):
        P=[(178,18),(135,19),(108,30),(88,44),(75,64),(82,40),(74,22),(60,8),(43,0)]; e=[]
        for px,h in P: e.append(V((X(px),0,rz+up*h*D0/F_)))
        c=[V((X(px),0,rz)) for px,_ in P]
        for s in(1,-1): b.sh('nauhull',[[a+V((0,s*.030*(1-i/9),0)),q+V((0,s*.002,0))] for i,(a,q) in enumerate(zip(c,e))],(3.4,-s*3,rz),uv=[[(i*.06,0),(i*.06,.1)] for i in range(9)],smooth=False)
b.tint=(.42,.35,.28); fin4(1); fin4(-1)
for s in(1,-1):
    P=[(178,.12),(160,.22),(140,.275),(118,.285),(98,.26),(80,.20),(84,.13),(70,.07),(43,0)]
    for o_ in(.012,-.012): b.sh('nauhull',[[V((X(p),0,rz+o_*2)),V((X(p),s*w,rz+o_*.3))] for p,w in P],(3.4,s*.1,rz-o_*200),uv=[[(i*.06,0),(i*.06,.15)] for i in range(9)],smooth=False)
# ================================================================ tail: fin, rudder, lower skeg, propeller in its hoop
def slab(top,bot,w,tint,m='nauhull',riv=True,n=26,gap=.072): # flat double plate between two lines of the side view
    tx=[p[0] for p in top]; U=np.linspace(0,1,n); t_=[V((X(float(it(u,np.linspace(0,1,len(top)),tx))),0,0)) for u in U]; at=lambda P,u:(lambda f:V((X(f[0]),0,Z(f[1]))))([float(PchipInterpolator(np.linspace(0,1,len(P)),[p[k] for p in P])(u)) for k in(0,1)]); A_=[at(top,u) for u in U]; B_=[at(bot,u) for u in U]
    for s in(1,-1): plate([[a.lerp(c,t)+V((0,s*w,0)) for t in(0,.33,.67,1)] for a,c in zip(A_,B_)],(A_[n//2]+B_[n//2])/2,tint,m,n=V((0,s,0)),riv=(1,1,1,1) if riv else (0,0,0,0),gap=gap)
    e=A_+B_[::-1]; b.tint=tuple(k*.9 for k in tint); b.sh(m,[[p+V((0,-w,0)),p+V((0,w,0))] for p in e+e[:1]],sum(e,V())/len(e),uv=[[(i*.04,0),(i*.04,.05)] for i in range(len(e)+1)],smooth=False); return A_,B_
FT=(.42,.35,.29)
slab([(1165,352),(1215,400),(1270,428),(1330,438),(1390,424),(1445,398)],[(1165,425),(1215,452),(1270,484),(1330,518),(1390,550),(1445,572)],.036,FT); slab([(1447,397),(1478,382),(1505,374),(1530,370),(1548,376),(1557,394)],[(1447,508),(1465,508),(1482,508),(1498,508),(1510,508),(1521,508)],.040,(.40,.34,.28),n=16)
b.tint=(.050,.052,.055); FW=[(1468,424),(1490,405),(1516,396),(1534,400),(1532,430),(1520,466),(1510,486),(1470,486)]
for s in(1,-1): cW=sum([V((X(a),s*.052,Z(c))) for a,c in FW],V())/8; Q_=cat([V((X(a),s*.046,Z(c))) for a,c in FW+FW[:1]],4); b.fan('naudark',Q_[:-1],(cW.x,0,cW.z)); rivets([p.lerp(cW,.05) for p in Q_],V((0,s,0)),.055,.009)
slab([(1443,508),(1452,508),(1461,508)],[(1443,690),(1452,690),(1461,690)],.045,(.40,.33,.27),n=4); slab([(1486,508),(1503,508),(1521,508)],[(1484,684),(1500,684),(1515,684)],.046,(.40,.33,.27),n=5)

SB=pch([X(1230),X(1300),X(1345),X(1390),X(1443)],[KB(X(1230))-.004,Z(740),Z(727),Z(733),Z(752)]); XX=np.linspace(X(1230),X(1443),16)
for s in(1,-1): plate([[V((x,s*lerp(.16*min(1,(X(1443)-x)*1.2+.2),.036,min(1,t*1.4)),lerp(KB(x)+.05,SB(x),t))) for t in(0,.4,.7,1)] for x in XX],(-2.6,0,.5),(.34,.28,.22),n=V((0,s,0)))
b.tint=(.4,.33,.26); b.sh('nauhull',[[V((x,-.036,SB(x))),V((x,.036,SB(x)))] for x in XX],(-2.6,0,9),uv=[[(x,0),(x,.04)] for x in XX]); slab([(1443,684),(1470,684),(1495,684),(1517,684)],[(1440,752),(1470,756),(1500,757),(1525,753)],.042,(.38,.32,.26),n=8)
b.tint=(.05,.05,.052)
for s in(1,-1): Q_=[V((X(a),s*.049,Z(c))) for a,c in((1452,699),(1508,699),(1512,740),(1450,740))]; b.fan('naudark',Q_,(Q_[0].x,0,Q_[0].z)); rivets(Q_+Q_[:1],V((0,s,0)),.055,.008)
HPX,HPZ=X(1474),Z(592); b.tint=(.30,.27,.24); b.torus('naudark',(HPX-.02,0,HPZ),(1,0,0),.43,.022,40,8)
for s in(1,-1):
    for py0,py1 in((545,548),(672,640)): q=V((X(1385,.12),s*(surfY(X(1385,.12),Z(py0))+.0),Z(py0))); b.rod([q,V((HPX-.02,s*.40,HPZ+(.16 if py0<600 else -.16)))],.016,m='naudark',n=7); b.lathe('naudark',q,V((-1,s*.6,0)),[(0,0),(0,.035),(.03,.03),(.03,0)],10)
b.tint=(.45,.40,.34); b.lathe('nauhull',(XT+.02,0,HPZ),(-1,0,0),[(0,.075),(.10,.06),(.12,.045),(.20,.045)],16)
pr=H(); pr.tint=(.86,.60,.24)
for k in range(3):
    a0=k*2*pi/3+.3; G=[]
    for r in(.05,.10,.16,.23,.29,.33,.345):
        ch=float(it(r,[.05,.10,.18,.26,.32,.345],[.05,.13,.215,.225,.14,.03])); tw_=float(it(r,[.05,.345],[1.05,.42])); G.append([V((math.sin(tw_)*ch*u+.02*math.sin(3*u)*r,0,0))+Matrix.Rotation(a0+u*ch*math.cos(tw_)/r+.35*r,3,'X')@V((0,0,r)) for u in(-.5,-.25,0,.25,.5)])
    pr.sh('naubrass',G,(-3,0,0)); pr.sh('naubrass',[[p+V((.007,0,0)) for p in q] for q in G],(3,0,0))
pr.lathe('naubrass',(.06,0,0),(-1,0,0),[(0,0),(0,.055),(.10,.055),(.14,.04),(.17,.0)],18); pr.tint=(.3,.28,.25); [pr.rivet('nauriv',(-.045,.036*math.cos(a),.036*math.sin(a)),(-1,0,0),.008) for a in np.linspace(0,2*pi,6,endpoint=False)]
# ================================================================ rear deck, its curved wall, hatch, rails, step
DO=cat([V((X(868,.8),.80,0)),V((-.60,.93,0)),V((-1.05,.95,0)),V((-1.45,.80,0)),V((-1.72,.45,0)),V((-1.80,0,0))],7); ZK=Z(306,.85); DR=DO+[V((p.x,-p.y,0)) for p in DO[::-1][1:]]
b.tint=(.32,.27,.23); b.sh('nauhull',[[V((p.x,p.y*k,ZK)) for k in(0,.5,1)] for p in DR],(-.8,0,-3),uv=[[(p.x/1.6,p.y*k/1.6) for k in(0,.5,1)] for p in DR]); b.tint=(.16,.14,.13); b.sh('nauhull',[[V((p.x,p.y*k,ZK-.045)) for k in(0,.5,1)] for p in DR],(-.8,0,9)); b.tint=(.42,.35,.29); b.sh('nauhull',[[V((p.x,p.y,ZK-.05)),V((p.x,p.y,ZK+.006))] for p in DR],(-.8,0,ZK),uv=[[(i*.05,0),(i*.05,.04)] for i in range(len(DR))],smooth=False); rivets([V((p.x,p.y,ZK-.022))+V((p.x+.8,p.y,0)).normalized()*.002 for p in DR],lambda p:V((p.x+.8,p.y,0)),.085,.010)
b.tint=(.5,.6,1.); b.sh('nauled',[[V((p.x*.985-.012,p.y*.965,ZK-.052)),V((p.x*.98-.016,p.y*.93,ZK-.052))] for p in DR],(-.8,0,9),uv=[[(2,0),(2,1)]]*len(DR))
def wall(p): # foot of the wall under the deck, on the shoulders of the hull
    q=V((-.8+(p.x+.8)*.93,p.y*.66,0)); z=max(A[1](q.x),T[1](q.x)-.0) if abs(q.y)<T[0](q.x) else None
    if z is None: k=(abs(q.y)-T[0](q.x))/max(.02,A[0](q.x)-T[0](q.x)); z=lerp(T[1](q.x),A[1](q.x),min(1,k))
    return V((q.x-.0,q.y,z-.02))
WL=[[V((-.8+(p.x+.8)*.86,p.y*.60,ZK-.045)).lerp(wall(p),t) for t in(0,.33,.67,1)] for p in DR]; ns=len(WL)//6
for i in range(6): j0=i*ns; j1=(i+1)*ns if i<5 else len(WL)-1; plate(WL[j0:j1+1],(-.8,0,2.),br(.08,(.52,.40,.28))(0),n=lambda p:V((p.x+.8,p.y,.1)),riv=(1,1,0,1),gap=.068)
# hatch box in the deck with a pale cushioned rim, lid standing open behind it
HX0,HX1=X(778,.4),X(1010,.4); bt=(.46,.33,.21); hz=lambda x:float(it(x,[X(1130,.4),HX1,HX0],[ZK+.10,Z(232,.4),Z(214,.4)]))
for s in(1,-1): plate([[V((x,s*.44,lerp(hz(x),ZK,t))) for t in(0,.5,1)] for x in np.linspace(HX0,X(1130,.4),12)],(-.3,0,2.5),bt,n=V((0,s,0)),gap=.07)
plate([[V((HX0,y,lerp(hz(HX0),ZK,t))) for t in(0,.5,1)] for y in(-.44,-.15,.15,.44)],(-.5,0,2.5),bt,n=V((1,0,0)),gap=.07); xs_=np.linspace(HX1,X(1130,.4),5); plate([[V((x,y,hz(x))) for x in xs_] for y in(-.44,-.15,.15,.44)],(-.8,0,2.),bt,n=V((-.3,0,1)),gap=.07)
b.tint=(.03,.027,.025); b.fan('naudark',[(HX0-.05,.38,hz(HX0)-.10),(HX0-.05,-.38,hz(HX0)-.10),(HX1+.05,-.38,hz(HX1)-.10),(HX1+.05,.38,hz(HX1)-.10)],(HX0,0,0)); b.tint=(.80,.75,.66)
RM=[V((x,y,hz(x)+.025)) for x,y in((HX0,.42),(HX0,0),(HX0,-.42),((HX0+HX1)/2,-.44),(HX1,-.42),(HX1,0),(HX1,.42),((HX0+HX1)/2,.44))]; b.rod(RM,.045,m='naucanv',n=9,closed=True)
b.tint=(.075,.075,.075); lc=V((X(1138),0,Z(212))); la=V((.93,0,.36)).normalized(); lu=V((0,1,0)); lv=la.cross(lu); LP=[lc+lu*math.cos(a)*.34+lv*math.sin(a)*.47 for a in np.linspace(0,2*pi,30,endpoint=False)]; b.sh('naudark',[[lc.lerp(p,k)+la*(.06*(1-k*k)) for k in(0,.5,.85,1)] for p in LP+LP[:1]],lc-la*2); b.sh('naudark',[[lc.lerp(p,k)+la*(-.03+.05*(1-k*k)) for k in(0,.5,.85,1)] for p in LP+LP[:1]],lc+la*3); b.tint=(.35,.31,.27); b.rod(LP,.020,m='nauhull',n=6,closed=True); b.rod([lc-lv*.3-la*.05,V((lc.x-.02,0,ZK))],.025,m='naudark',n=7)
# rails: one long bow over the deck, a lower one, twisted stanchions
RLc=(.15,.125,.105); b.tint=RLc
TR=[V((X(692,.5),.55,Z(196,.5))),V((X(712,.6),.66,Z(145,.6))),V((X(748,.75),.78,Z(107,.75))),V((X(800,.9),.90,Z(86,.9))),V((X(900,.97),.98,Z(80,.97))),V((X(1060,.98),.98,Z(79,.98))),V((-1.42,.88,Z(80,.9))),V((-1.74,.62,Z(86,.6))),V((-1.92,.28,3.32)),V((-1.96,0,3.32))]; tr=cat(TR,7); b.rod(tr+[mir(p,-1) for p in tr[::-1][1:]],.021,m='naudark',n=8)
MR=cat([V((X(880,.95),.94,Z(183,.95))),V((-.9,.97,Z(182,.95))),V((-1.35,.88,2.78)),V((-1.68,.60,2.80)),V((-1.84,.25,2.82)),V((-1.87,0,2.82))],6); b.rod(MR+[mir(p,-1) for p in MR[::-1][1:]],.013,m='naudark',n=6)
def stan(p,q,out): # stanchion: two strips of steel that part into long eyes and close again, tied with wire, the lower end curling out below the deck
    p,q=V(p),V(q); d=q-p; L=d.length; o=V(out).normalized(); w=d.normalized().cross(o); T_=[-.30,-.16,-.02,.13,.30,.42,.58,.74,.86,1.]; Wd=[.004,.012,.012,.050,.012,.012,.040,.012,.034,.010]; f=PchipInterpolator(T_,Wd)
    for s_ in(1,-1): b.rod([p+d*t+w*s_*float(f(t))+o*(.018+(.10*((-t)/.3)**1.6 if t<0 else 0)) for t in np.linspace(-.27,1,40)],.0095,m='naudark',n=5)
    b.rod([p+d*t+o*(.018+(.10*((-t)/.3)**1.6 if t<0 else 0)) for t in np.linspace(-.2,.98,10)],.006,m='naudark',n=4)
    for t in(-.09,.0,.24,.36,.48,.68,.80,.97): b.torus('naudark',p+d*t+o*(.018+(.10*((-t)/.3)**1.6 if t<0 else 0)),d,.022,.007,8,4)
for s in(1,-1):
    for x in(X(878,.95),X(1068,.95)): stan((x,s*.965,ZK-.02),(x,s*.975,Z(82,.97)),(0,s,0))
    stan((-1.50,s*.80,ZK-.02),(-1.52,s*.84,3.32),(-.5,s,0)); b.rod(cat([V((-1.72,s*.45,ZK)),V((-1.86,s*.50,2.45)),V((-1.90,s*.50,2.8)),V((-1.86,s*.45,3.3))],5),.016,m='naudark',n=6); b.rod(cat([V((-1.78,s*.18,ZK)),V((-1.96,s*.24,2.5)),V((-1.99,s*.22,2.9)),V((-1.95,s*.2,3.3))],5),.016,m='naudark',n=6)
b.tint=(.10,.095,.09); so=V((X(1205),0,Z(344))); b.lathe('naudark',so-V((0,0,.02)),V((-.12,0,1)),[(0,0),(0,.17),(.02,.185),(.04,.17),(.045,0)],26); b.rod([so,V((-1.70,0,ZK-.10))],.025,m='naudark',n=7)
# harpoon gun on the rear rail
g=V((-1.93,0,3.36)); gd=V((-.86,0,.44)).normalized(); gu=V((0,1,0)).cross(gd); b.tint=(.24,.21,.18); b.rod([V((-1.90,0,2.9)),g],.026,m='naudark',n=8); b.torus('naudark',g+gu*.02,(0,1,0),.075,.012,16,6); b.lathe('naudark',g-gd*.42,gd,[(0,0),(0,.03),(.06,.045),(.10,.03),(.30,.032),(.32,.052),(.40,.052),(.42,.034),(.62,.030),(.64,.045),(.68,.045),(.70,.028),(.92,.024),(.95,.05),(1.0,.055),(1.01,.02)],14); b.tint=(.80,.58,.28); b.lathe('naubrass',g-gd*.05,gd,[(0,.056),(.04,.06),(.08,.056)],16); b.lathe('naubrass',g+gu*.06-gd*.1,(0,1,0),[(-.02,0),(-.02,.05),(.02,.05),(.02,0)],16); b.tint=(.40,.36,.32); b.rod([g+gd*.58,g+gd*.98],.010,m='nauriv',n=6); b.lathe('nauriv',g+gd*.96,gd,[(0,0),(.0,.032),(.03,.022),(.16,0)],4); b.tint=(.10,.09,.085); [b.rod(cat([g-gd*.3+V((0,s*.03,-.03)),g-gd*.25+V((0,s*.12,-.22)),V((-1.93,s*.16,3.0)),V((-1.82,s*.10,2.6))],5),.009,m='naurub',n=5) for s in(1,-1)]; b.tint=RLc; b.rod([g-gd*.40,g-gd*.52-gu*.10],.014,m='naudark',n=6); b.rod([g-gd*.40+V((0,-.09,0)),g-gd*.40+V((0,.09,0))],.012,m='naudark',n=6)
# the working parts of the gun: breech block, side plates, pressure gauge, flared muzzle, coiled air hose, grips, chain wheel
gs=gd.cross(gu).normalized(); R3=Matrix((gd,gs,gu)).transposed(); b.tint=(.20,.17,.145); b.box('naudark',g-gd*.16,(.26,.10,.13),R3,bev=.015); b.box('naudark',g+gd*.02+gu*.075,(.20,.05,.05),R3,bev=.01)
for s in(1,-1): b.box('naudark',g-gd*.05+gs*s*.065-gu*.05,(.20,.012,.20),R3,bev=.004); [b.rivet('nauriv',g-gd*(.05+a)+gs*s*.072-gu*c_,gs*s,.011) for a,c_ in((.07,.0),(-.07,.0),(0,.10))]; b.rod(cat([g-gd*.40+gs*s*.02,g-gd*.52+gs*s*.09-gu*.02,g-gd*.60+gs*s*.12-gu*.09],5),.013,m='naudark',n=6)
b.lathe('naudark',g+gd*.26,gd,[(0,.034),(.03,.055),(.06,.036),(.20,.036),(.27,.052),(.32,.088),(.335,.090),(.33,.078),(.27,.03)],18)
q=g+gs*.12-gu*.10+gd*.02; b.tint=(.80,.58,.28); b.lathe('naubrass',q,gs,[(-.02,0),(-.02,.062),(.018,.062),(.022,.052),(.014,.050)],22); b.tint=(.62,.60,.52); b.lathe('naulens',q+gs*.012,gs,[(0,.050),(.002,0)],18)
b.tint=(.24,.21,.18); q=g-gs*.10-gu*.02-gd*.12; b.torus('naudark',q,gs,.085,.010,22,5); [b.box('naudark',q+(gd*math.cos(a)+gu*math.sin(a))*.098,(.018,.014,.018),R3,bev=.002) for a in np.linspace(0,2*pi,14,endpoint=False)]; [b.rod([q+(gd*math.cos(a)+gu*math.sin(a))*.08,q-(gd*math.cos(a)+gu*math.sin(a))*.08],.007,m='naudark',n=4) for a in(0,1.05,2.09)]
hc=cat([g-gd*.10-gu*.06,g-gd*.02-gu*.24,V((-1.99,.10,2.95)),V((-1.92,.16,2.66))],26); T3=[]
for i in range(len(hc)*3-3): k=i/3; j=int(k); p=hc[j].lerp(hc[min(j+1,len(hc)-1)],k-j); d=(hc[min(j+1,len(hc)-1)]-hc[max(j-1,0)]).normalized(); w1=d.orthogonal().normalized(); T3.append(p+(w1*math.cos(i*1.05)+d.cross(w1)*math.sin(i*1.05))*.024)
b.tint=(.62,.58,.52); b.rod(T3,.0055,m='nauriv',n=4)
# ================================================================ canopy: a long leaf of canvas with a pointed, lifted tail
cp=H(); CX0,CX1=1.96,-3.05; cw=pch([1.96,1.90,1.70,1.35,.9,.3,-.5,-1.2,-1.75,-2.15,-2.50,-3.05],[0,.36,.74,1.02,1.19,1.27,1.22,1.08,.86,.55,.17,0]); ce=pch([1.96,1.2,.2,-.8,-1.6,-2.3,-3.05],[4.02,4.10,4.14,4.13,4.10,4.12,4.24]); cr=pch([1.96,1.6,1.0,.2,-.8,-1.6,-2.3,-3.05],[4.02,4.22,4.42,4.53,4.47,4.35,4.25,4.255])
CXs=[1.96,1.945,1.90,1.80]+list(np.linspace(1.65,-2.6,30))+[-2.75,-2.9,-3.05]; pt_=lambda x,k,o=0:V((x,cw(x)*k,lerp(cr(x),ce(x),abs(k)**1.9)+o+ .010*math.cos(x*14)*(abs(k)**6)))
KS=np.linspace(-1,1,13); cp.tint=(1.15,1.12,1.08); cp.sh('naucanv',[[pt_(x,k) for k in KS] for x in CXs],(-.4,0,1),uv=[[(x/.8,k*1.3) for k in KS] for x in CXs]); cp.tint=(.92,.88,.84); cp.sh('naucanv',[[pt_(x,k,-.012) for k in KS] for x in CXs],(-.4,0,12),uv=[[(x/.8,k*1.3) for k in KS] for x in CXs])
cp.tint=(.16,.14,.125); cp.rod([pt_(x,1,-.03) for x in CXs]+[pt_(x,-1,-.03) for x in CXs[::-1][1:-1]],.017,m='naudark',n=6,closed=True); cp.rod([pt_(x,0,-.045) for x in CXs[1:-1]],.022,m='naudark',n=6)
for x in(1.45,.75,0,-.75,-1.4,-1.95):
    for s in(1,-1): cp.rod(cat([pt_(x+.25,0,-.05),pt_(x+.14,s*.45,-.04),pt_(x-.02,s*.99,-.035)],5),.013,m='naudark',n=5)
for i,x in enumerate(np.linspace(1.80,-2.4,44)):
    for s in(1,-1): p=pt_(x,s,-.004); cp.tint=(.13,.115,.10); cp.rod([p+V((0,-s*.012,.012)),p+V((.004,s*.030,-.010)),p+V((0,s*.004,-.045))],.0045,m='naudark',n=4)
def pole(p,q,r=.017):
    p,q=V(p),V(q); d=q-p; o=d.orthogonal().normalized(); w=d.normalized().cross(o); cp.tint=(.17,.145,.12)
    for f in(0,2.09,4.19): cp.rod([p+d*t+(o*math.cos(f+t*20)+w*math.sin(f+t*20))*.021 for t in np.linspace(0,1,34)],.0085,m='naudark',n=5)
    for t in np.linspace(.04,.96,9): cp.torus('naudark',p+d*t,d,.028,.0075,9,4)
for s in(1,-1):
    pole((X(878,.95),s*.975,Z(82,.97)),pt_(X(878,.95),s*.90,-.03)); pole((-1.60,s*.74,3.30),pt_(-1.66,s*.80,-.03)); cp.tint=(.20,.175,.15); cp.rod(cat([V((X(692,.5),s*.52,2.75)),V((.62,s*.46,3.35)),V((.70,s*.40,3.9)),V((1.0,s*.42,4.18)),pt_(1.25,s*.55,-.05)],6),.024,m='naudark',n=7)
cp.tint=(.22,.17,.13); po_=V((.98,-.43,0)); cp.rod([V((po_.x,po_.y,2.75)),V((po_.x,po_.y,3.72))],.024,m='naudark',n=9); cp.rod([V((po_.x+.05,po_.y+.05,2.8)),V((po_.x+.05,po_.y+.05,3.5)),V((po_.x+.02,po_.y+.02,3.74))],.012,m='naudark',n=5); cp.tint=(.42,.27,.17); cp.lathe('naubrass',V((po_.x-.10,po_.y,3.90)),(1,0,0),[(0,0),(.012,.07),(.05,.13),(.11,.165),(.17,.17),(.18,.175),(.185,.165),(.18,.155),(.13,.05),(.12,0)],22); cp.tint=(.03,.03,.035); cp.lathe('nauglass',V((po_.x+.03,po_.y,3.90)),(1,0,0),[(0,.06),(.09,.06),(.10,.05),(.10,0)],16); cp.tint=(.2,.17,.14)
for k in range(5): a=pi/2+(k-2)*.5; cp.rod([V((po_.x-.11,po_.y+math.cos(a)*.03,3.90+math.sin(a)*.03)),V((po_.x-.06,po_.y+math.cos(a)*.16,3.90+math.sin(a)*.16)),V((po_.x+.02,po_.y+math.cos(a)*.215,3.90+math.sin(a)*.215)),V((po_.x+.08,po_.y+math.cos(a)*.18,3.90+math.sin(a)*.18))],.010,m='naudark',n=5)
# ================================================================ cockpit: three-cornered dash with the ship's wheel, board panels, dials, compass, tractor seat
b.tint=(.10,.09,.085); b.fan('naudark',[(1.30,.12,zd-.03),(1.30,-.12,zd-.03),(-.25,-.66,zd-.03),(-.25,.66,zd-.03)],(0,0,0)); dz=2.93; dn=V((-.42,0,1)).normalized(); du=V((1,0,.42)).normalized(); do=V((.78,0,dz)); dp=lambda u,v,o=0:do+du*u+V((0,v,0))+dn*o
b.tint=(.30,.30,.30); FD=[(.50,0),(.38,.17),(.02,.38),(-.16,.42),(-.20,.30),(-.10,.18),(-.07,0)]; b.fan('naudark',[dp(u,v) for u,v in FD]+[dp(u,-v) for u,v in FD[::-1][1:-1]],do-dn*2); b.tint=(.16,.155,.15); b.fan('naudark',[dp(u,v,-.05) for u,v in FD]+[dp(u,-v,-.05) for u,v in FD[::-1][1:-1]],do+dn*2)
for s in(1,-1):
    b.tint=(1.,.92,.84); W__=[(.08,.11),(.10,.22),(.03,.35),(-.10,.375),(-.13,.30),(-.03,.14)]; b.fan('nauwood',[dp(u,s*v,.008) for u,v in W__],do-dn*2,k=2.); b.tint=(1.,.05,.03); b.rod([dp(.135,s*.14,.01),dp(.125,s*.24,.01),dp(.05,s*.365,.01)],.009,m='nauled',n=5); b.tint=RV; [b.rivet('nauriv',dp(u,s*v,.012),dn,.006) for u,v in W__]
    for u,v in((.36,.075),(.25,.155)): b.tint=(.05,.05,.05); b.lathe('naudark',dp(u,s*v),dn,[(0,.042),(.014,.042),(.016,.034),(.010,.032)],18); b.tint=(.75,.72,.62); b.lathe('naulens',dp(u,s*v,.010),dn,[(0,.032),(.001,0)],16); b.tint=(.6,.08,.04); b.rod([dp(u,s*v,.013),dp(u+.018,s*v+.014,.013)],.0016,m='naudark',n=3)
b.tint=(.06,.07,.09); b.box('nauglass',dp(.0,.245,.014),(.12,.15,.012),Matrix((du,V((0,1,0)),dn)).transposed(),bev=.004); b.tint=(.35,.04,.03); b.lathe('naudark',dp(.29,0),dn,[(-.03,.095),(.03,.095),(.035,.085),(.02,.078)],26); b.tint=(.80,.70,.52); b.lathe('naulens',dp(.29,0,.018),dn,[(0,.078),(.012,.04),(.016,0)],22); b.tint=(1.,.06,.04); [b.box('nauled',dp(u,-v,.02),(.022,.018,.014),Matrix((du,V((0,1,0)),dn)).transposed(),bev=.003) for u,v in((.05,.16),(.0,.17),(.0,.21),(-.05,.19),(-.05,.235))]; b.tint=(.72,.70,.66); b.box('nauriv',dp(-.03,-.31,.016),(.13,.055,.012),Matrix((du,V((0,1,0)),dn)).transposed(),bev=.004); b.tint=(.05,.05,.05); b.rod([dp(-.03,-.31,.01),dp(-.01,-.31,.09)],.007,m='naudark',n=5); b.lathe('naurub',dp(-.01,-.31,.085),dn,[(0,.012),(.02,.022),(.04,0)],10)
e=empty('steer',dp(.02,0,.10)); st=H(); st.tint=(.52,.46,.34); st.torus('naubrass',(0,0,0),dn,.155,.0115,30,7); st.lathe('naubrass',(0,0,0),dn,[(-.10,.018),(-.02,.022),(-.01,.034),(.018,.034),(.022,.012),(.030,.012),(.032,0)],16)
for k in range(6):
    a=k*pi/3+pi/6; d=du*math.cos(a)+V((0,math.sin(a),0)); st.tint=(.52,.46,.34); st.rod([d*.025,d*.175],.0085,m='naubrass',n=6); st.tint=(.95,.70,.52); st.lathe('nauwood',d*.17,d,[(0,.008),(.01,.013),(.04,.016),(.08,.014),(.10,.009),(.105,0)],9)
st.make('steer',parent=e)
b.tint=(.45,.38,.28); sc_=V((.22,0,2.72)); b.sh('naubrass',[[sc_+V((.20*math.cos(a)*r,.21*math.sin(a)*r,.05*r*r)) for r in(0,.4,.75,1)] for a in np.linspace(0,2*pi,25)],sc_-V((0,0,3)),mask=lambda i,j:not(j==1 and i%4<2)); b.rod([sc_,V((.20,0,zd))],.03,m='naudark',n=8)
# ================================================================ wheels, hidden under the skirts
for n_,x,y in(('FL',1.05,.62),('FR',1.05,-.62),('RL',-.86,.62),('RR',-.86,-.62)):
    s=1 if y>0 else -1; e=empty('wheel_'+n_,(x,y,.30)); w=H(); w.tint=(.075,.068,.062); w.lathe('naurub',(0,0,0),(0,s,0),[(-.10,.18),(-.105,.27),(-.08,.297),(0,.30),(.08,.297),(.105,.27),(.10,.18)],30); w.tint=(.30,.28,.25); w.lathe('naudark',(0,0,0),(0,s,0),[(.09,.185),(.06,.17),(.05,.08),(.09,.06),(.09,0)],20); w.make('wheel_'+n_,parent=e)
for s in(1,-1): empty('head_'+('L' if s>0 else 'R'),(X(604,.45)+.18,s*.42,Z(128,.45)+.02))
b.make('body'); cp.make('canopy'); ep=empty('prop',(HPX,0,HPZ)); pr.make('prop',parent=ep)
print('TRIS',sum(len(p.vertices)-2 for o in bpy.data.objects if o.type=='MESH' for p in o.data.polygons),'rivets',nr); bpy.ops.wm.save_as_mainfile(filepath='out/nautilus_raw.blend')
